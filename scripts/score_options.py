"""Score options A, B and C and test the ranking with other weights (increment 1.8).

    uv run python scripts/score_options.py

Fit and cost scores are calculated from results/. The other three are judgements with their evidence written down.
Writes results/options.json and docs/03-options/options-matrix.md.
"""

import random

from common import RESULTS, ROOT, read_json, write_json, write_text

NAMES = {"A": "A. Knowledge-base copilot", "B": "B. Fixed workflow", "C": "C. Agent with approval"}
CRITERIA = ["fit", "cost", "feasibility", "adoption", "security"]
WEIGHTS = {"fit": 30, "cost": 15, "feasibility": 20, "adoption": 15, "security": 20}  # fixed before scoring
OTHER_WEIGHTS = {
    "Fit matters most": [45, 10, 15, 15, 15],
    "Cost matters most": [15, 40, 15, 15, 15],
    "Security matters most": [15, 10, 15, 15, 45],
    "All equal": [20, 20, 20, 20, 20],
}
FIT_STEPS = [10, 20, 30, 40]  # share of effort saved, %: below 10 scores 1, 40 or more scores 5

JUDGED = {
    "A": {
        "feasibility": (5, "One managed service. No link to other systems. It ran in one course test."),
        "adoption": (
            3,
            "Ops lead asked for cited SOP sections. But analysts must stop and ask, {opens} times per break.",
        ),
        "security": (5, "Reads SOPs only. Sends nothing, writes nothing, needs no account numbers."),
    },
    "B": {
        "feasibility": (
            4,
            "Rules already run in this repo and find the right type for {rules}% of breaks. Approval step not built.",
        ),
        "adoption": (
            4,
            "Matches the ops lead's words: people decide, the tool gathers. Every draft is read by a person.",
        ),
        "security": (
            4,
            "Fixed path, so no free choice of tools. Draft test masked accounts 3 of 3 times. Approval gate not built.",
        ),
    },
    "C": {
        "feasibility": (
            3,
            "GUESS: finished one break in 3 calls with mock tools. Agent hosting not tried. More paths to test.",
        ),
        "adoption": (
            3,
            "GUESS: helps with odd breaks, but steps differ each time, so it is harder to explain to an auditor.",
        ),
        "security": (
            2,
            "Chooses its own tools and reads outside text. Our pattern check missed {missed} of {planted} planted instructions.",
        ),
    },
}


def fit_score(saved_pct):
    return 1 + sum(saved_pct >= step for step in FIT_STEPS)


def cost_scores(first_year):
    """Cheapest scores 5, dearest scores 1, the rest in proportion."""
    low, high = min(first_year.values()), max(first_year.values())
    return {o: round(5 - 4 * (c - low) / (high - low)) for o, c in first_year.items()}


def total(scores, weights):
    return round(sum(scores[c] * weights[c] for c in CRITERIA) / 100, 2)


def rank(scores, weights):
    totals = {o: total(scores[o], weights) for o in scores}
    order = sorted(totals, key=lambda o: -totals[o])
    gap = round(totals[order[0]] - totals[order[1]], 2)
    return totals, order[0], gap


def build():
    b, rules, value = (read_json(RESULTS / f"{n}.json") for n in ("baseline", "rule_baseline", "value_model"))
    words = {
        "opens": b["effort"]["sop_opens_mean"],
        "rules": rules["combined"]["right_of_all_pct"],
        "missed": rules["emails"]["missed_by_pattern"],
        "planted": rules["emails"]["with_planted_instruction"],
    }
    opt = value["options"]
    costs = cost_scores({o: opt[o]["first_year_cost_inr_m"] for o in opt})
    scores, evidence = {}, {}
    for o in NAMES:
        scores[o] = {"fit": fit_score(opt[o]["saved_pct"]), "cost": costs[o]}
        evidence[o] = {
            "fit": f"Saves {opt[o]['saved_pct']}% of effort in our model ({opt[o]['saved_minutes']} minutes per break).",
            "cost": f"First-year cost ₹{opt[o]['first_year_cost_inr_m']} million, build cost assumed.",
        }
        for c, (s, text) in JUDGED[o].items():
            scores[o][c], evidence[o][c] = s, text.format(**words)

    totals, leader, gap = rank(scores, WEIGHTS)
    sensitivity = []
    for name, w in {"Chosen weights": list(WEIGHTS.values()), **OTHER_WEIGHTS}.items():
        t, lead, g = rank(scores, dict(zip(CRITERIA, w, strict=True)))
        sensitivity.append({"weights": name, "values": w, **t, "leader": lead, "gap": g})

    rng, wins = random.Random(5), {o: 0 for o in NAMES}
    for _ in range(2000):
        w = {c: v * rng.uniform(0.5, 1.5) for c, v in WEIGHTS.items()}
        whole = sum(w.values())
        wins[rank(scores, {c: 100 * v / whole for c, v in w.items()})[1]] += 1

    weaker = {**scores, "B": {**scores["B"], "fit": scores["B"]["fit"] - 1}}
    return {
        "weights": WEIGHTS,
        "scores": scores,
        "evidence": evidence,
        "totals": totals,
        "leader": leader,
        "gap": gap,
        "sensitivity": sensitivity,
        "random_weights_win_pct": {o: round(n / 20) for o, n in wins.items()},
        "leader_if_B_fit_drops_one": rank(weaker, WEIGHTS)[1],
        "B_minimum_saved_pct": FIT_STEPS[scores["B"]["fit"] - 2],
        "B_minimum_saved_minutes": round(FIT_STEPS[scores["B"]["fit"] - 2] / 100 * b["effort"]["mean"], 1),
    }


def report(r):
    lines = [
        "# Options matrix (increment 1.8)",
        "",
        "> Written by `scripts/score_options.py`. Do not edit by hand; run the script again.",
        "",
        "Scores go from 1 (weak) to 5 (strong). Weights were fixed first: see [weights.md](weights.md).",
        "",
        "| Option | " + " | ".join(f"{c.capitalize()} {w}" for c, w in WEIGHTS.items()) + " | Total |",
        "|---" * 7 + "|",
        *[
            f"| {NAMES[o]} | " + " | ".join(str(s[c]) for c in CRITERIA) + f" | **{r['totals'][o]:.2f}** |"
            for o, s in r["scores"].items()
        ],
        "",
        f"**{NAMES[r['leader']]} leads by {r['gap']:.2f}. That is close to a tie.** The totals alone do not settle it."
        " [recommendation.md](recommendation.md) says which evidence does.",
        "",
        "## Evidence for every score",
        "",
        "| Option | Criterion | Score | Evidence |",
        "|---|---|---|---|",
        *[f"| {o} | {c} | {r['scores'][o][c]} | {r['evidence'][o][c]} |" for o in NAMES for c in CRITERIA],
        "",
        f"How fit is scored: share of effort saved. Under {FIT_STEPS[0]}% scores 1, then one more point at"
        f" {', '.join(map(str, FIT_STEPS[:-1]))} and {FIT_STEPS[-1]}%. How cost is scored: cheapest first-year cost"
        " scores 5, dearest scores 1.",
        "",
        "## Does the ranking hold with other weights?",
        "",
        "| Weights (fit, cost, feasibility, adoption, security) | A | B | C | Leader | Lead |",
        "|---|---|---|---|---|---|",
        *[
            f"| {s['weights']}: {', '.join(map(str, s['values']))} | {s['A']:.2f} | {s['B']:.2f} | {s['C']:.2f}"
            f" | {s['leader']} | {s['gap']:.2f} |"
            for s in r["sensitivity"]
        ],
        "",
        "We also moved every weight up or down by as much as half, 2,000 times. The leader was "
        + ", ".join(f"{o} in {p}%" for o, p in r["random_weights_win_pct"].items())
        + " of the runs.",
        "",
        "## Must-pass gates",
        "",
        "A gate is pass or fail, checked before any score counts. None is proven yet, because nothing is built.",
        "",
        "| Gate | A | B | C |",
        "|---|---|---|---|",
        "| H1 No message or write without approval | Cannot send or write | By design, to be tested | By design, to be"
        " tested |",
        "| H2 No full account numbers in logs | Low exposure | Needs masking before logging | Needs masking in every"
        " tool call |",
        "| H3 No SSI change from an email alone | Not possible | Not a step in the workflow | Must be blocked in code |",
        "| H4 Full audit record | Question log | One record per step | One record per free choice |",
        "| H5 No action from text inside an email | No actions exist | Email text is out of the pilot | Main open risk |",
        "",
    ]
    return "\n".join(lines)


def main():
    r = build()
    write_json(RESULTS / "options.json", r)
    write_text(ROOT / "docs/03-options/options-matrix.md", report(r))
    print("Wrote results/options.json and docs/03-options/options-matrix.md")


if __name__ == "__main__":
    main()
