"""Measure the desk's baseline from the generated tickets and compare it with the client brief.

    uv run python scripts/profile_data.py

Reads data/ only. It must never read data/_answer_key/ or import generate_data (tests check this).
Writes results/baseline.json, docs/01-discovery/data-profile.md and frontend/src/baseline.json.
"""

import random
from collections import Counter
from datetime import datetime, timedelta
from statistics import mean, median

from common import BREAK_TYPES, DATA, RESULTS, ROOT, read_csv, write_json, write_text

STEPS = ["read_sop", "lookups", "message", "resolve"]
STEP_NAMES = {
    "read_sop": "Find and read the SOP",
    "lookups": "Look up trade, SSI and confirmation",
    "message": "Write to the counterparty",
    "resolve": "Decide and resolve",
}
REASON_NAMES = {
    "sop_uncertainty": "Not sure which SOP applies",
    "complex_break": "Complex break",
    "compliance_required": "Compliance must see it",
    "high_value": "High value",
}
CLAIM = {
    "breaks_per_day": 1200,
    "effort_mean": 22,
    "escalation_pct": 35,
    "late_pct": 6,
    "mix": dict(zip(BREAK_TYPES, [28, 20, 17, 15, 11, 9], strict=True)),
}
MAX_STEP_MINUTES = 480  # a single step longer than a full shift is a typing error


def pct(part, whole):
    return round(100 * part / whole, 1)


def interval(values, stat=mean, rounds=2000):
    """95% range from resampling the tickets. Small samples give wide ranges, and we want that to be visible."""
    rng = random.Random(7)
    draws = sorted(stat(rng.choices(values, k=len(values))) for _ in range(rounds))
    return [round(draws[int(rounds * 0.025)], 1), round(draws[int(rounds * 0.975)], 1)]


def percentile(values, p):
    return sorted(values)[min(len(values) - 1, int(p * len(values)))]


def end_of_t2(trade_date):
    d, n = datetime.fromisoformat(trade_date), 2
    while n:
        d += timedelta(days=1)
        n -= d.weekday() < 5
    return d.replace(hour=18)


def clean(rows):
    """Drop tickets logged twice; list the other problems instead of hiding them."""
    seen, kept, duplicates = set(), [], 0
    for r in rows:
        key = (r["trade_id"], r["opened_at"], r["description"])
        if key in seen:
            duplicates += 1
        else:
            seen.add(key)
            kept.append(r)
    issues = {
        "rows_in_file": len(rows),
        "duplicates_removed": duplicates,
        "tickets_used": len(kept),
        "missing_step_time": sum(any(r[f"min_{s}"] == "" for s in STEPS) for r in kept),
        "impossible_step_time": sum(any(float(r[f"min_{s}"] or 0) > MAX_STEP_MINUTES for s in STEPS) for r in kept),
        "missing_break_type": sum(r["desk_break_type"] == "" for r in kept),
        "escalated_without_reason": sum(r["escalated"] == "Y" and not r["escalation_reason"] for r in kept),
        "never_closed": sum(r["closed_at"] == "" for r in kept),
    }
    return kept, issues


def profile():
    tickets, issues = clean(read_csv(DATA / "tickets.csv"))
    trades = {t["trade_id"]: t for t in read_csv(DATA / "trades.csv")}
    volume = [int(r["breaks_opened"]) for r in read_csv(DATA / "daily_volume.csv")]

    timed = [r for r in tickets if all(r[f"min_{s}"] != "" and float(r[f"min_{s}"]) <= MAX_STEP_MINUTES for s in STEPS)]
    effort = {r["ticket_id"]: sum(float(r[f"min_{s}"]) for s in STEPS) for r in timed}
    minutes = list(effort.values())
    issues["tickets_with_full_times"] = len(timed)

    tagged = [r for r in tickets if r["desk_break_type"]]
    mix = Counter(r["desk_break_type"] for r in tagged)
    by_type = {}
    for t in BREAK_TYPES:
        own = [effort[r["ticket_id"]] for r in tagged if r["desk_break_type"] == t and r["ticket_id"] in effort]
        by_type[t] = {
            "tickets": mix[t],
            "share_pct": pct(mix[t], len(tagged)),
            "effort_mean": round(mean(own), 1),
            "effort_share_pct": round(
                100 * sum(own) / sum(effort[r["ticket_id"]] for r in tagged if r["ticket_id"] in effort), 1
            ),
        }

    escalated = [r for r in tickets if r["escalated"] == "Y"]
    with_reason = [r for r in escalated if r["escalation_reason"]]
    reasons = Counter(r["escalation_reason"] for r in with_reason)
    late = [
        not r["closed_at"] or datetime.fromisoformat(r["closed_at"]) > end_of_t2(trades[r["trade_id"]]["trade_date"])
        for r in tickets
    ]
    waits = [float(r["wait_hours"]) for r in tickets]
    late_waits = [w for w, is_late in zip(waits, late, strict=True) if is_late]
    elapsed_hours = [
        (datetime.fromisoformat(r["closed_at"]) - datetime.fromisoformat(r["opened_at"])).total_seconds() / 3600
        for r in tickets
        if r["closed_at"]
    ]
    opens = [int(r["sop_opens"]) for r in tickets]
    esc_flags, late_flags = [100 * (r["escalated"] == "Y") for r in tickets], [100 * x for x in late]
    step_mean = {s: round(mean(float(r[f"min_{s}"]) for r in timed), 1) for s in STEPS}

    return {
        "data_quality": issues,
        "volume": {
            "days": len(volume),
            "mean": round(mean(volume)),
            "median": round(median(volume)),
            "low": min(volume),
            "peak": max(volume),
        },
        "effort": {
            "mean": round(mean(minutes), 1),
            "ci": interval(minutes),
            "median": round(median(minutes), 1),
            "p90": round(percentile(minutes, 0.9), 1),
            "steps": step_mean,
            "gathering_pct": pct(step_mean["read_sop"] + step_mean["lookups"], sum(step_mean.values())),
            "message_share_pct": pct(sum(float(r["min_message"]) > 0 for r in timed), len(timed)),
            "sop_opens_mean": round(mean(opens), 2),
        },
        "waiting": {
            "median_desk_hours": round(median(waits), 1),
            "median_elapsed_hours": round(median(elapsed_hours), 1),
            "late_median_desk_hours": round(median(late_waits), 1),
            "share_of_desk_time_pct": round(100 * sum(waits) * 60 / (sum(waits) * 60 + mean(minutes) * len(waits)), 1),
        },
        "mix": by_type,
        "escalation": {
            "count": len(escalated),
            "pct": pct(len(escalated), len(tickets)),
            "ci": interval(esc_flags),
            "reasons_pct": {k: pct(v, len(with_reason)) for k, v in reasons.most_common()},
            "sop_points": round(pct(len(escalated), len(tickets)) * reasons["sop_uncertainty"] / len(with_reason), 1),
        },
        "late": {"count": sum(late), "pct": pct(sum(late), len(tickets)), "ci": interval(late_flags)},
    }


def verdict(claim, ci):
    return "Fits the claim" if ci[0] <= claim <= ci[1] else "Does not fit the claim"


def report(b):
    v, e, x, late, q, w = b["volume"], b["effort"], b["escalation"], b["late"], b["data_quality"], b["waiting"]

    def diff(measured, claim):
        return f"{100 * (measured - claim) / claim:+.0f}%"

    lines = [
        "# Data profile: what the tickets say",
        "",
        "> Written by `scripts/profile_data.py`. Do not edit by hand; run the script again.",
        "> **All data is synthetic and was generated by us.** It proves that our method works. It does not prove",
        "> how a real desk performs. See [data/README.md](../../data/README.md).",
        "",
        "## Claim and measurement side by side",
        "",
        "CLAIM is the client brief. MEASURED is this script on `data/tickets.csv` and `data/daily_volume.csv`.",
        "The 95% range shows how far the figure could move with a different sample of tickets.",
        "",
        "| Measure | CLAIM | MEASURED | Difference | 95% range | Reading |",
        "|---|---|---|---|---|---|",
        f"| Breaks per day | 1,200 | {v['mean']:,} | {diff(v['mean'], 1200)} | {v['low']:,} to {v['peak']:,}"
        f" (lowest and highest day) | Mean of {v['days']} working days |",
        f"| Effort per break, minutes | 22 | {e['mean']} | {diff(e['mean'], 22)} | {e['ci'][0]} to {e['ci'][1]}"
        f" | {verdict(22, e['ci'])} |",
        f"| Escalated | 35% | {x['pct']}% | {diff(x['pct'], 35)} | {x['ci'][0]}% to {x['ci'][1]}%"
        f" | {verdict(35, x['ci'])} |",
        f"| Still open after T+2 | 6% | {late['pct']}% | {diff(late['pct'], 6)} | {late['ci'][0]}% to {late['ci'][1]}%"
        f" | {verdict(6, late['ci'])}. Only {late['count']} tickets, so treat with care |",
        "",
        "## Break types",
        "",
        "Shares use the desk's own tag, which can be wrong. See the tag check in [rule-baseline.md](rule-baseline.md).",
        "",
        "| Break type | CLAIM share | MEASURED share | Tickets | Mean effort, minutes | Share of all effort |",
        "|---|---|---|---|---|---|",
    ]
    for t, name in BREAK_TYPES.items():
        m = b["mix"][t]
        lines.append(
            f"| {name} | {CLAIM['mix'][t]}% | {m['share_pct']}% | {m['tickets']} | {m['effort_mean']}"
            f" | {m['effort_share_pct']}% |"
        )
    lines += [
        "",
        "## Where the minutes go",
        "",
        "| Step | Mean minutes | Share |",
        "|---|---|---|",
        *[f"| {STEP_NAMES[s]} | {m} | {pct(m, sum(e['steps'].values()))}% |" for s, m in e["steps"].items()],
        "",
        f"- Gathering (the first two steps) is **{e['gathering_pct']}%** of the effort.",
        f"- Half of the breaks take less than {e['median']} minutes. One in ten takes more than {e['p90']}.",
        f"- {e['message_share_pct']}% of breaks need a message to the counterparty.",
        f"- Analysts open an SOP {e['sop_opens_mean']} times per break on average.",
        "",
        "## Effort is not elapsed time",
        "",
        f"- The middle ticket stays open for **{w['median_elapsed_hours']} hours** on the clock, but the work takes"
        f" {e['median']} minutes.",
        f"- Waiting is {w['share_of_desk_time_pct']}% of the desk hours a ticket is open.",
        f"- Late tickets waited {w['late_median_desk_hours']} desk hours (middle value), against"
        f" {w['median_desk_hours']} for all tickets.",
        "- So faster work alone will not move the T+2 figure much. Waiting on the counterparty drives it.",
        "",
        "## Why breaks are escalated",
        "",
        "| Reason | Share of escalations with a reason |",
        "|---|---|",
        *[f"| {REASON_NAMES[k]} | {p}% |" for k, p in x["reasons_pct"].items()],
        "",
        f"Doubt about the SOP explains about **{x['sop_points']} points** of the {x['pct']}% escalation rate."
        " That is the part better guidance could reduce.",
        "",
        "## Problems found in the data",
        "",
        "| Problem | Count | What we did |",
        "|---|---|---|",
        f"| Rows in the file | {q['rows_in_file']} | |",
        f"| Same break logged twice | {q['duplicates_removed']} | Removed, {q['tickets_used']} tickets left |",
        f"| A step time is missing | {q['missing_step_time']} | Left out of effort figures only |",
        f"| A step time is impossible (999) | {q['impossible_step_time']} | Left out of effort figures only |",
        f"| No break type | {q['missing_break_type']} | Left out of the type table only |",
        f"| Escalated with no reason | {q['escalated_without_reason']} | Counted in the rate, not in the reasons |",
        f"| Never closed | {q['never_closed']} | Counted as late |",
        "",
        f"Effort figures use {q['tickets_with_full_times']} tickets. Very long but possible cases stay in.",
        "",
    ]
    return "\n".join(lines)


def main():
    b = profile()
    write_json(RESULTS / "baseline.json", b)
    write_text(ROOT / "docs/01-discovery/data-profile.md", report(b))
    rows = [
        ["Breaks per day", "1,200", f"{b['volume']['mean']:,}"],
        ["Effort per break", "22 min", f"{b['effort']['mean']} min"],
        ["Escalated", "35%", f"{b['escalation']['pct']}%"],
        ["Open after T+2", "6%", f"{b['late']['pct']}%"],
    ]
    write_json(
        ROOT / "frontend/src/baseline.json", [dict(zip(["measure", "claim", "measured"], r, strict=True)) for r in rows]
    )
    print("Wrote results/baseline.json and docs/01-discovery/data-profile.md")


if __name__ == "__main__":
    main()
