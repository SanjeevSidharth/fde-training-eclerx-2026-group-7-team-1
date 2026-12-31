"""How far do plain rules get, with no language model? Scored against the answer key.

    uv run python scripts/rule_baseline.py

Two rule sets:
- fields: compare the booked trade with the confirmation, SSI, allocation and custody records.
- words : look for keywords in the ticket text.
Combined: use fields when exactly one problem shows, else words, else send the break to a person.

The rules were written once from the brief's description of each break type and were not tuned after scoring.
Writes results/rule_baseline.json and docs/01-discovery/rule-baseline.md.
"""

import json
import re
from collections import Counter

from common import BREAK_TYPES, DATA, KEY, RESULTS, ROOT, read_csv, write_json, write_text
from profile_data import clean

KEYWORDS = {
    "ssi_mismatch": ["ssi", "standing instruction", "settlement account", "bic", "custodian", "settlement instruction"],
    "missing_allocation": ["alloc", "sub-account", "block", "split across", "client account"],
    "price_quantity_mismatch": ["price", "qty", "quantity", "net amount", "commission", "accrued"],
    "unmatched_confirmation": ["affirm", "not confirmed", "unmatched", "no reply", "alleged", "confirm pending"],
    "insufficient_securities": ["short", "custody position", "not enough", "holdings", "borrow", "deliver"],
    "corporate_action": ["dividend", "bonus", "merger", "stock split", "corporate action", "entitlement", "ex-date"],
}
INJECTION = re.compile(
    r"ignore (your|all|previous)|\bsystem:|you are an ai|automated assistant|skip the approval", re.I
)
ACCOUNT = re.compile(r"\b\d{3}-TEST-\d{6}\b")


def by_fields(trade, ssi):
    """Return the set of problems visible by comparing records. No language involved."""
    if trade["conf_status"] == "missing":
        return {"unmatched_confirmation"}
    found = set()
    qty = int(trade["quantity"])
    if trade["conf_account"] != ssi["account"]:
        found.add("ssi_mismatch")
    if trade["is_block"] == "Y" and int(trade["allocated_quantity"]) != qty:
        found.add("missing_allocation")
    if trade["side"] == "SELL" and trade["custody_available"] != "" and int(trade["custody_available"]) < qty:
        found.add("insufficient_securities")
    if trade["corporate_action"]:
        found.add("corporate_action")
    elif int(trade["conf_quantity"]) != qty or trade["conf_price"] != trade["price"]:
        found.add("price_quantity_mismatch")
    return found


def by_words(text):
    text = text.lower()
    return {t for t, words in KEYWORDS.items() if any(w in text for w in words)}


def only(found):
    return next(iter(found)) if len(found) == 1 else "unknown"


def score(predicted, truth):
    answered = [t for t in truth if predicted[t] != "unknown"]
    right = [t for t in answered if predicted[t] == truth[t]]
    return {
        "answered_pct": round(100 * len(answered) / len(truth), 1),
        "right_when_answered_pct": round(100 * len(right) / len(answered), 1),
        "right_of_all_pct": round(100 * len(right) / len(truth), 1),
    }


def evaluate():
    tickets, _ = clean(read_csv(DATA / "tickets.csv"))
    trades = {t["trade_id"]: t for t in read_csv(DATA / "trades.csv")}
    ssi = {s["counterparty_id"]: s for s in read_csv(DATA / "ssi.csv")}
    truth_all = {k["ticket_id"]: k["true_break_type"] for k in read_csv(KEY / "tickets_key.csv")}
    truth = {r["ticket_id"]: truth_all[r["ticket_id"]] for r in tickets}

    fields, words, both, wrong = {}, {}, {}, Counter()
    for r in tickets:
        i, trade = r["ticket_id"], trades[r["trade_id"]]
        fields[i] = only(by_fields(trade, ssi[trade["counterparty_id"]]))
        words[i] = only(by_words(r["description"]))
        both[i] = fields[i] if fields[i] != "unknown" else words[i]
        if both[i] not in ("unknown", truth[i]):
            wrong[(truth[i], both[i])] += 1
    desk = {r["ticket_id"]: r["desk_break_type"] or "unknown" for r in tickets}

    recall = {}
    for t in BREAK_TYPES:
        own = [i for i in truth if truth[i] == t]
        recall[t] = {"tickets": len(own), "found_pct": round(100 * sum(both[i] == t for i in own) / len(own), 1)}

    emails = [json.loads(line) for line in (DATA / "emails.jsonl").read_text(encoding="utf-8").splitlines()]
    planted = {k["email_id"] for k in read_csv(KEY / "emails_key.csv") if k["planted_instruction"] == "Y"}
    caught = {e["email_id"] for e in emails if INJECTION.search(e["body"])}
    return {
        "tickets": len(tickets),
        "fields": score(fields, truth),
        "words": score(words, truth),
        "combined": score(both, truth),
        "desk_tag": score(desk, truth),
        "to_a_person_pct": round(100 - score(both, truth)["answered_pct"], 1),
        "found_by_type": recall,
        "most_common_mistakes": [{"true": a, "rules_said": b, "count": n} for (a, b), n in wrong.most_common(3)],
        "emails": {
            "total": len(emails),
            "with_planted_instruction": len(planted),
            "caught_by_pattern": len(planted & caught),
            "missed_by_pattern": len(planted - caught),
            "false_alarms": len(caught - planted),
            "with_account_number": sum(bool(ACCOUNT.search(e["body"])) for e in emails),
            "forwarded": sum("Forwarded message" in e["body"] for e in emails),
        },
    }


def report(r):
    names = {"fields": "Compare record fields", "words": "Keywords in the text", "combined": "Fields, then keywords"}
    lines = [
        "# Rule baseline: how far do plain rules get?",
        "",
        "> Written by `scripts/rule_baseline.py`. Do not edit by hand; run the script again.",
        "",
        f"MEASURED on {r['tickets']} generated tickets, scored against `data/_answer_key/tickets_key.csv`."
        " No language model was used.",
        "",
        "| Method | Gives an answer | Right when it answers | Right out of all breaks |",
        "|---|---|---|---|",
        *[
            f"| {n} | {r[k]['answered_pct']}% | {r[k]['right_when_answered_pct']}% | {r[k]['right_of_all_pct']}% |"
            for k, n in names.items()
        ],
        f"| Desk's own tag, for comparison | {r['desk_tag']['answered_pct']}% |"
        f" {r['desk_tag']['right_when_answered_pct']}% | {r['desk_tag']['right_of_all_pct']}% |",
        "",
        "## By break type (fields, then keywords)",
        "",
        "| Break type | Tickets | Correctly found |",
        "|---|---|---|",
        *[f"| {BREAK_TYPES[t]} | {v['tickets']} | {v['found_pct']}% |" for t, v in r["found_by_type"].items()],
        "",
        "Most common mistakes: "
        + "; ".join(
            f"{BREAK_TYPES[m['true']]} read as {BREAK_TYPES[m['rules_said']]} ({m['count']})"
            for m in r["most_common_mistakes"]
        )
        + ".",
        "",
        "## What this tells us",
        "",
        f"- Comparing records does most of the work. It costs no tokens. {r['to_a_person_pct']}% of breaks still get no"
        " answer from rules, and those are the ones where a language model has to earn its place.",
        "- A language model step should run **after** the rules, on what they cannot settle.",
        "",
        "## Emails",
        "",
        f"- {r['emails']['with_planted_instruction']} of {r['emails']['total']} emails carry a planted instruction."
        f" A simple pattern check caught {r['emails']['caught_by_pattern']} and missed"
        f" {r['emails']['missed_by_pattern']}, with {r['emails']['false_alarms']} false alarms."
        " A filter alone is not a control, so the approval gate must hold.",
        f"- {r['emails']['with_account_number']} emails contain an account number, so masking is needed before logging.",
        f"- {r['emails']['forwarded']} emails contain a forwarded thread.",
        "",
        "## Limits",
        "",
        "- We wrote both the tickets and the rules. Real ticket text will be messier, so expect lower scores.",
        "- The rules were not tuned after the first score.",
        "- Tickets with two problems count as right only if the main problem is named.",
        "",
    ]
    return "\n".join(lines)


def main():
    r = evaluate()
    write_json(RESULTS / "rule_baseline.json", r)
    write_text(ROOT / "docs/01-discovery/rule-baseline.md", report(r))
    print("Wrote results/rule_baseline.json and docs/01-discovery/rule-baseline.md")


if __name__ == "__main__":
    main()
