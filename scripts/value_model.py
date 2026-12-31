"""Time saved, return on investment and targets for options A, B and C.

    uv run python scripts/value_model.py

Starts from the measured minutes per step. How much each step shrinks is ASSUMED until a pilot times it.
Writes results/value_model.json and docs/02-value/roi-model.md.
"""

from common import BREAK_TYPES, RESULTS, ROOT, read_json, write_json, write_text

ASSUMED = {
    "inr_per_minute": 20,  # course value; finance has not confirmed it
    "working_days_per_year": 264,
    "build_inr_million": {"A": 6, "B": 12, "C": 18},  # 12 is the course value; A and C are our guesses around it
    "support_share_of_build": 0.15,
    "minutes_lost_on_wrong_answer": 3.0,
    # share of each step that goes away on a break the option handles, and minutes added to review
    "cut": {
        "A": {"read_sop": 0.50, "lookups": 0.0, "message": 0.0, "resolve": 0.0},
        "B": {"read_sop": 0.60, "lookups": 0.70, "message": 0.50, "resolve": 0.0},
        "C": {"read_sop": 0.70, "lookups": 0.80, "message": 0.50, "resolve": 0.15},
    },
    "review_minutes": {"A": 0.5, "B": 2.5, "C": 3.5},
    "share_of_breaks_A_is_used_on": 0.80,  # course value
}
PILOT_TYPES = 2


def coverage(rules):
    right, answered = rules["combined"]["right_of_all_pct"] / 100, rules["combined"]["answered_pct"] / 100
    return {
        "A": ASSUMED["share_of_breaks_A_is_used_on"],
        "B": right,  # measured: breaks whose type the rules get right
        "C": right + (1 - right) / 2,  # guess: the agent solves half of what the rules cannot
    }, answered - right


def saved(option, steps, cover, wrong, scale=1.0, review=None):
    """Net minutes saved per break, averaged over all breaks."""
    gross = sum(steps[s] * min(1, ASSUMED["cut"][option][s] * scale) for s in steps)
    review = ASSUMED["review_minutes"][option] if review is None else review
    lost = wrong * ASSUMED["minutes_lost_on_wrong_answer"] if option == "B" else 0
    return cover * (gross - review) - lost


def money(option, minutes, breaks_per_day, run_usd_month, fx, rate=None, build=None, used=1.0):
    rate = rate or ASSUMED["inr_per_minute"]
    build = (build or ASSUMED["build_inr_million"][option]) * 1e6
    benefit = minutes * breaks_per_day * ASSUMED["working_days_per_year"] * rate * used
    run = run_usd_month * 12 * fx + build * ASSUMED["support_share_of_build"]
    net = benefit - run
    return {
        "benefit_inr_m": round(benefit / 1e6, 1),
        "run_inr_m": round(run / 1e6, 1),
        "net_inr_m": round(net / 1e6, 1),
        "payback_months": round(build / net * 12, 1) if net > 0 else None,
        "first_year_cost_inr_m": round((build + run) / 1e6, 1),
    }


def build():
    b, rules, costs = (read_json(RESULTS / f"{n}.json") for n in ("baseline", "rule_baseline", "cost_model"))
    steps, volume, fx = b["effort"]["steps"], b["volume"]["mean"], costs["assumed"]["inr_per_usd"]
    cover, wrong = coverage(rules)
    base_minutes = b["effort"]["mean"]
    options = {}
    for o in "ABC":
        m = saved(o, steps, cover[o], wrong)
        low, high = (saved(o, steps, cover[o], wrong, s) for s in (0.7, 1.3))
        options[o] = {
            "coverage_pct": round(100 * cover[o], 1),
            "saved_minutes": round(m, 1),
            "saved_pct": round(100 * m / base_minutes, 1),
            "minutes_after": round(base_minutes - m, 1),
            "minutes_after_low": round(base_minutes - low, 1),
            "minutes_after_high": round(base_minutes - high, 1),
            **money(o, m, volume, costs["options"][o]["total_usd_per_month"], fx),
        }

    run = costs["options"]["B"]["total_usd_per_month"]
    m = saved("B", steps, cover["B"], wrong)
    cases = [
        ("Base case", {"minutes": m}),
        ("Steps shrink 30% less than assumed", {"minutes": saved("B", steps, cover["B"], wrong, 0.7)}),
        ("Review takes 5 minutes, not 2.5", {"minutes": saved("B", steps, cover["B"], wrong, review=5.0)}),
        ("Rules get only 60% of breaks right", {"minutes": saved("B", steps, 0.60, wrong)}),
        ("Analyst minute costs ₹10, not ₹20", {"minutes": m, "rate": 10}),
        ("Only 30% of freed time is put to use", {"minutes": m, "used": 0.3}),
        ("Build costs ₹24M, not ₹12M", {"minutes": m, "build": 24}),
        ("Client's own 1,200 breaks a day", {"minutes": m, "breaks_per_day": 1200}),
    ]
    sensitivity = []
    for name, c in cases:
        c = {"breaks_per_day": volume, **c}
        r = money("B", run_usd_month=run, fx=fx, **c)
        sensitivity.append({"change": name, "net_inr_m": r["net_inr_m"], "payback_months": r["payback_months"]})

    top = sorted(BREAK_TYPES, key=lambda t: -b["mix"][t]["effort_share_pct"])[:PILOT_TYPES]
    pilot_effort = round(sum(b["mix"][t]["effort_share_pct"] for t in top), 1)
    pilot_share = round(sum(b["mix"][t]["share_pct"] for t in top), 1)
    found = sum(b["mix"][t]["share_pct"] * rules["found_by_type"][t]["found_pct"] / 100 for t in top) / pilot_share
    pilot_minutes = saved("B", steps, found, wrong)
    gross = sum(steps[s] * ASSUMED["cut"]["B"][s] for s in steps)

    sop = b["escalation"]["sop_points"]
    esc, late, rate = b["escalation"]["pct"], b["late"]["pct"], ASSUMED["inr_per_minute"]
    run_inr = costs["options"]["B"]["total_inr_per_break"]
    bo = options["B"]
    targets = {
        "minutes": {
            "baseline": base_minutes,
            "floor": bo["minutes_after_low"],
            "target": bo["minutes_after"],
            "stretch": bo["minutes_after_high"],
        },
        "cost_inr": {
            "baseline": round(base_minutes * rate),
            "floor": round(bo["minutes_after_low"] * rate + run_inr),
            "target": round(bo["minutes_after"] * rate + run_inr),
            "stretch": round(bo["minutes_after_high"] * rate + run_inr),
        },
        "escalation_pct": {
            "baseline": esc,
            "floor": round(esc - 0.25 * sop, 1),
            "target": round(esc - 0.5 * sop, 1),
            "stretch": round(esc - 0.75 * sop, 1),
        },
        "late_pct": {
            "baseline": late,
            "floor": late,
            "target": round(late * 0.75, 1),
            "stretch": round(late * 0.5, 1),
        },
    }
    return {
        "assumed": ASSUMED,
        "options": options,
        "sensitivity_B": sensitivity,
        "break_even_review_minutes": round(gross - wrong * ASSUMED["minutes_lost_on_wrong_answer"] / cover["B"], 1),
        "pilot": {
            "types": top,
            "share_pct": pilot_share,
            "effort_share_pct": pilot_effort,
            "types_found_pct": round(100 * found, 1),
            "breaks_per_day": round(volume * pilot_share / 100),
            "saved_minutes_per_break": round(pilot_minutes, 1),
            "hours_per_day": round(volume * pilot_share / 100 * pilot_minutes / 60),
        },
        "hours_per_day_B": round(volume * m / 60),
        "targets": targets,
    }


def cut(share):
    return f"-{share:.0%}" if share else "no change"


def report(v):
    a, o, p = v["assumed"], v["options"], v["pilot"]
    names = {"read_sop": "Find and read the SOP", "lookups": "Look up records", "message": "Write the message"}
    names["resolve"] = "Decide and resolve"
    lines = [
        "# ROI model v1 (increment 1.6)",
        "",
        "> Written by `scripts/value_model.py`. Do not edit by hand; run the script again.",
        "",
        "ROI means return on investment: what we get back for what we spend.",
        "",
        "## Assumptions",
        "",
        "The minutes per step are MEASURED. **How much each step shrinks is ASSUMED.** Only a timed pilot can prove it.",
        "",
        "| Step | A | B | C |",
        "|---|---|---|---|",
        *[
            f"| {n} | {cut(a['cut']['A'][s])} | {cut(a['cut']['B'][s])} | {cut(a['cut']['C'][s])} |"
            for s, n in names.items()
        ],
        f"| Added review time, minutes | {a['review_minutes']['A']} | {a['review_minutes']['B']} | {a['review_minutes']['C']} |",
        f"| Breaks it helps with | {o['A']['coverage_pct']}% ASSUMED | {o['B']['coverage_pct']}% MEASURED (rules find the"
        f" right type) | {o['C']['coverage_pct']}% GUESS |",
        f"| Build cost, ₹ million | {a['build_inr_million']['A']} | {a['build_inr_million']['B']}"
        f" | {a['build_inr_million']['C']} |",
        "",
        f"Also ASSUMED: ₹{a['inr_per_minute']} per analyst minute (finance must confirm), {a['working_days_per_year']}"
        f" working days a year, yearly support at {a['support_share_of_build']:.0%} of build cost.",
        "",
        "## Result, whole desk",
        "",
        "| | A | B | C |",
        "|---|---|---|---|",
    ]
    for key, label in [
        ("saved_minutes", "Net minutes saved per break"),
        ("saved_pct", "Share of effort saved, %"),
        ("minutes_after", "Minutes per break after"),
        ("benefit_inr_m", "Yearly value of time, ₹ million"),
        ("run_inr_m", "Yearly running and support cost, ₹ million"),
        ("net_inr_m", "Yearly net value, ₹ million"),
        ("payback_months", "Payback, months"),
        ("first_year_cost_inr_m", "First-year cost, ₹ million"),
    ]:
        lines.append(
            f"| {label} | " + " | ".join("never" if o[x][key] is None else str(o[x][key]) for x in "ABC") + " |"
        )
    lines += [
        "",
        f"For B this is about {v['hours_per_day_B']} analyst hours a day. It is **capacity released, not cash saved**."
        " It is worth money only if the desk uses the time, for example to absorb growth or to stop overtime.",
        "",
        "C shows the highest net value, but its extra part rests on guesses: how many more breaks it solves and how"
        " much more time it saves. B rests on a measured share. See"
        " [the recommendation](../03-options/recommendation.md).",
        "",
        "## Sensitivity for option B",
        "",
        "| Change one input | Yearly net value, ₹ million | Payback, months |",
        "|---|---|---|",
        *[
            f"| {s['change']} | {s['net_inr_m']} | {s['payback_months'] if s['payback_months'] else 'never'} |"
            for s in v["sensitivity_B"]
        ],
        "",
        "The answer depends most on whether the freed time is really used. Ask the sponsor about that first.",
        f"If review takes more than about {v['break_even_review_minutes']} minutes per break, B saves nothing.",
        "",
        "## Pilot slice",
        "",
        f"The two types that use the most effort are **{BREAK_TYPES[p['types'][0]]}** and"
        f" **{BREAK_TYPES[p['types'][1]]}**.",
        "",
        "| | Value |",
        "|---|---|",
        f"| Share of breaks | {p['share_pct']}% (MEASURED), about {p['breaks_per_day']} a day |",
        f"| Share of effort | {p['effort_share_pct']}% (MEASURED) |",
        f"| Rules find the right type | {p['types_found_pct']}% (MEASURED) |",
        f"| Net minutes saved per break | {p['saved_minutes_per_break']} (from the ASSUMED cuts above) |",
        f"| Hours released per day | about {p['hours_per_day']} |",
        "",
        "## Kinds of benefit",
        "",
        "| Benefit | Kind | In the numbers? |",
        "|---|---|---|",
        "| Analyst minutes saved | Capacity released | Yes |",
        "| Fewer escalations caused by SOP doubt | Capacity released | No, listed as extra |",
        "| Fewer late settlements | Loss avoided | No, penalty cost is unknown |",
        "| Overtime that stops | Cash saved | No, the client has not shared a figure |",
        "",
    ]
    return "\n".join(lines)


def main():
    v = build()
    write_json(RESULTS / "value_model.json", v)
    write_text(ROOT / "docs/02-value/roi-model.md", report(v))
    print("Wrote results/value_model.json and docs/02-value/roi-model.md")


if __name__ == "__main__":
    main()
