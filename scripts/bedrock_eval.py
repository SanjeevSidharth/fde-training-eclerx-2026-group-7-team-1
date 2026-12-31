"""Test a Bedrock model on our own tickets. NOT RUN YET: it needs a sandbox seat.

    uv run --extra bedrock python scripts/bedrock_eval.py --dry-run
    uv run --extra bedrock python scripts/bedrock_eval.py --model us.anthropic.claude-sonnet-5 --tickets 20

It picks tickets evenly across the six types, calls the model, checks every reply against the triage contract and
scores it against the answer key. The model sees only the ticket text and the trade record, never the key.
Writes results/bedrock_eval.json. It uses your AWS role, so no key goes into the code.
"""

import argparse
import random
from collections import Counter

from common import BREAK_TYPES, DATA, KEY, RESULTS, read_csv, read_json, write_json
from profile_data import clean
from triage_contract import build_prompt, triage

MAX_TOKENS = 1000  # 400 cut answers short on Day 4
HIDE = {"conf_account"}  # account numbers stay out of the prompt; we send only "same" or "different"


def pick_tickets(n):
    tickets, _ = clean(read_csv(DATA / "tickets.csv"))
    truth = {k["ticket_id"]: k["true_break_type"] for k in read_csv(KEY / "tickets_key.csv")}
    rng, groups = random.Random(11), {t: [] for t in BREAK_TYPES}
    for t in tickets:
        groups[truth[t["ticket_id"]]].append(t)
    for g in groups.values():
        rng.shuffle(g)
    chosen = [g[i] for i in range(max(map(len, groups.values()))) for g in groups.values() if i < len(g)]
    return chosen[:n], truth


def describe(ticket, trades, ssi):
    trade = trades[ticket["trade_id"]]
    account = "missing"
    if trade["conf_account"]:
        account = "same" if trade["conf_account"] == ssi[trade["counterparty_id"]]["account"] else "different"
    record = "; ".join(f"{k}={v or 'none'}" for k, v in trade.items() if k not in HIDE)
    return f"Ticket: {ticket['description']}\nTrade record: {record}; conf_account_vs_ssi={account}"


def bedrock_caller(model, region, log):
    import boto3

    client = boto3.client("bedrock-runtime", region_name=region)

    def call(system, messages):
        r = client.converse(
            modelId=model,
            system=[{"text": system}],
            messages=[{"role": role, "content": [{"text": text}]} for role, text in messages],
            inferenceConfig={"maxTokens": MAX_TOKENS},
        )
        log.append({"in": r["usage"]["inputTokens"], "out": r["usage"]["outputTokens"], "stop": r["stopReason"]})
        return "".join(part.get("text", "") for part in r["output"]["message"]["content"])

    return call


def run(tickets, truth, call, log):
    trades = {t["trade_id"]: t for t in read_csv(DATA / "trades.csv")}
    ssi = {s["counterparty_id"]: s for s in read_csv(DATA / "ssi.csv")}
    rows = []
    for t in tickets:
        record = triage(describe(t, trades, ssi), call)
        answer = record["break_type"] if record else "invalid"
        rows.append({"ticket_id": t["ticket_id"], "expected": truth[t["ticket_id"]], "answer": answer})
    right = sum(r["expected"] == r["answer"] for r in rows)
    return {
        "tickets": len(rows),
        "right": right,
        "answers": dict(Counter(r["answer"] for r in rows)),
        "calls": len(log),
        "tokens_in_per_ticket": round(sum(c["in"] for c in log) / len(rows), 1),
        "tokens_out_per_ticket": round(sum(c["out"] for c in log) / len(rows), 1),
        "cut_off_calls": sum(c["stop"] == "max_tokens" for c in log),
        "rows": rows,
    }


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--model", default=read_json(RESULTS / "model_tests.json")["large_model"])
    p.add_argument("--region", default="us-east-1")
    p.add_argument("--tickets", type=int, default=20)
    p.add_argument("--dry-run", action="store_true", help="print one prompt and stop; no AWS call")
    a = p.parse_args()
    tickets, truth = pick_tickets(a.tickets)
    if a.dry_run:
        trades = {t["trade_id"]: t for t in read_csv(DATA / "trades.csv")}
        ssi = {s["counterparty_id"]: s for s in read_csv(DATA / "ssi.csv")}
        print("\n\n".join(build_prompt(describe(tickets[0], trades, ssi))))
        print(f"\nDry run: {len(tickets)} tickets chosen, nothing sent.")
        return
    log = []
    result = {"model": a.model, "region": a.region, **run(tickets, truth, bedrock_caller(a.model, a.region, log), log)}
    write_json(RESULTS / "bedrock_eval.json", result)
    print(f"{result['right']} of {result['tickets']} right. Saved results/bedrock_eval.json")


if __name__ == "__main__":
    main()
