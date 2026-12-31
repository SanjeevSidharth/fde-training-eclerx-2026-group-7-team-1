"""Token and running cost per break and per month for options A, B and C.

    uv run python scripts/cost_model.py

Inputs: measured volume and habits (results/), real token counts (results/model_tests.json), assumptions below.
Writes results/cost_model.json and docs/02-value/cost-model.md.
"""

from common import DATA, RESULTS, ROOT, read_json, write_json, write_text

ASSUMED = {
    "working_days_per_month": 22,
    "fixed_usd_per_month": 500,  # course value for the vector store and other fixed lines
    "inr_per_usd": 95,
    "characters_per_token": 4,
    "sections_retrieved": 3,
}
NAMES = {"A": "A. Knowledge-base copilot", "B": "B. Fixed workflow", "C": "C. Agent with approval"}


def inputs():
    b, rules, tests = (read_json(RESULTS / f"{n}.json") for n in ("baseline", "rule_baseline", "model_tests"))
    sections = []
    for path in sorted((DATA / "sops").glob("*.md")):
        sections += path.read_text(encoding="utf-8").split("\n## ")[1:]
    section_tokens = sum(map(len, sections)) / len(sections) / ASSUMED["characters_per_token"]
    test_sop_tokens = tests["test_sop_characters"] / ASSUMED["characters_per_token"]
    return {
        "breaks_per_day": b["volume"]["mean"],
        "questions": b["effort"]["sop_opens_mean"],
        "draft_share": b["effort"]["message_share_pct"] / 100,
        "classify_share": rules["to_a_person_pct"] / 100,
        "section_tokens": round(section_tokens),
        "extra_sop_tokens": round(ASSUMED["sections_retrieved"] * section_tokens - test_sop_tokens),
        "tests": tests,
        "fixed": ASSUMED["fixed_usd_per_month"],
        "output_factor": 1.0,
        "classify_model": "large",
    }


def per_break(i):
    """Return {option: [(step, model, tokens in, tokens out, times per break)]}."""
    d4, d5, extra = i["tests"]["day4_one_break"], i["tests"]["day5_one_break_large_model"], i["extra_sop_tokens"]
    c4, a4, dr = d4["classify_small_model"], d4["answer_large_model"], d4["draft_large_model"]
    return {
        "A": [("Answer a question from the SOPs", "large", d5["A"]["in"] + extra, d5["A"]["out"], i["questions"])],
        "B": [
            ("Classify what rules cannot settle", i["classify_model"], c4["in"], c4["out"], i["classify_share"]),
            ("Give the SOP step with its source", "large", a4["in"] + extra, a4["out"], 1.0),
            ("Draft the message, when needed", "large", dr["in"], dr["out"], i["draft_share"]),
        ],
        # the SOP text stays in the conversation, so the two later calls carry it too
        "C": [("Agent run, 3 calls", "large", d5["C"]["in"] + 2 * extra, d5["C"]["out"], 1.0)],
    }


def cost(i):
    price = i["tests"]["price_usd_per_million_tokens"]
    monthly_breaks = i["breaks_per_day"] * ASSUMED["working_days_per_month"]
    out = {}
    for option, steps in per_break(i).items():
        usd = sum(
            n * (tin * price[m]["in"] + tout * i["output_factor"] * price[m]["out"]) / 1e6
            for _, m, tin, tout, n in steps
        )
        month = usd * monthly_breaks + i["fixed"]
        out[option] = {
            "model_usd_per_break": round(usd, 4),
            "model_usd_per_month": round(usd * monthly_breaks),
            "total_usd_per_month": round(month),
            "total_usd_per_break": round(month / monthly_breaks, 3),
            "total_inr_per_break": round(month / monthly_breaks * ASSUMED["inr_per_usd"], 1),
            "million_tokens_in": round(sum(s[2] * s[4] for s in steps) * monthly_breaks / 1e6, 1),
            "million_tokens_out": round(sum(s[3] * s[4] for s in steps) * monthly_breaks / 1e6, 1),
        }
    return out


def build():
    i = inputs()
    base = cost(i)
    changes = [
        ("Base case", {}),
        ("Analysts ask only 1 question per break", {"questions": 1.0}),
        ("SOP text is 3,000 tokens per call, as the course assumes", {"extra_sop_tokens": 3000}),
        ("Answers are 50% longer", {"output_factor": 1.5}),
        ("Every break needs a draft", {"draft_share": 1.0}),
        ("Model classifies every break, no rules first", {"classify_share": 1.0}),
        ("Small model does the classifying", {"classify_model": "small"}),
        (
            "Every day is as busy as the peak day",
            {"breaks_per_day": read_json(RESULTS / "baseline.json")["volume"]["peak"]},
        ),
        ("Fixed cost is $1,000, not $500", {"fixed": 1000}),
    ]
    sensitivity = [
        {"change": name, **{o: c["total_usd_per_month"] for o, c in cost({**i, **ch}).items()}} for name, ch in changes
    ]
    steps = {
        o: [dict(zip(["step", "model", "in", "out", "times"], s, strict=True)) for s in v]
        for o, v in per_break(i).items()
    }
    return {
        "assumed": ASSUMED,
        "inputs": {k: v for k, v in i.items() if k != "tests"},
        "breaks_per_month": i["breaks_per_day"] * ASSUMED["working_days_per_month"],
        "steps": steps,
        "options": base,
        "sensitivity": sensitivity,
    }


def report(m):
    i, a = m["inputs"], m["assumed"]
    lines = [
        "# Token and cost model (increment 1.7)",
        "",
        "> Written by `scripts/cost_model.py`. Do not edit by hand; run the script again.",
        "",
        "## Inputs",
        "",
        "| Input | Value | Tag and source |",
        "|---|---|---|",
        f"| Breaks per day | {i['breaks_per_day']:,} | MEASURED, `results/baseline.json` |",
        f"| Questions per break (option A) | {i['questions']} | MEASURED: times an analyst opens an SOP per break |",
        f"| Breaks that need a message | {i['draft_share'] * 100:.1f}% | MEASURED, `results/baseline.json` |",
        f"| Breaks that rules cannot settle | {i['classify_share'] * 100:.1f}% | MEASURED, `results/rule_baseline.json` |",
        "| Tokens per call | see steps | MEASURED on **one** break per call type, `results/model_tests.json` |",
        f"| Average SOP section | {i['section_tokens']} tokens | MEASURED length of `data/sops/`, at an ASSUMED"
        f" {a['characters_per_token']} characters per token |",
        f"| Extra SOP text per call | {i['extra_sop_tokens']} tokens | ASSUMED: {a['sections_retrieved']} sections"
        " retrieved, minus the short test SOP already in the measured call |",
        "| Price per million tokens | $2.20 in, $11.00 out | Claude Sonnet 5, `us.` profile. AWS price list, us-east-1 |",
        "| Price per million tokens | $0.035 in, $0.14 out | Nova Micro. AWS price list, us-east-1 |",
        f"| Working days per month | {a['working_days_per_month']} | ASSUMED (course value) |",
        f"| Fixed cost per month | ${a['fixed_usd_per_month']} | ASSUMED (course value), same for all three |",
        f"| Rupees per dollar | {a['inr_per_usd']} | ASSUMED |",
        "",
        "## Tokens per break, by step",
        "",
        "| Option | Step | Model | Tokens in | Tokens out | Times per break |",
        "|---|---|---|---|---|---|",
    ]
    for o, steps in m["steps"].items():
        for s in steps:
            lines.append(f"| {o} | {s['step']} | {s['model']} | {s['in']:,} | {s['out']} | {s['times']:.2f} |")
    lines += [
        "",
        "The large model also classifies, because the small model gave the wrong label in both test runs.",
        "",
        "## Result",
        "",
        "| Per month | A | B | C |",
        "|---|---|---|---|",
    ]
    o = m["options"]
    for key, label, fmt in [
        ("model_usd_per_month", "Model tokens", "${:,}"),
        ("total_usd_per_month", "**Total with fixed cost**", "**${:,}**"),
        ("model_usd_per_break", "Model cost per break", "${:.4f}"),
        ("total_usd_per_break", "Total per break", "${:.3f}"),
        ("total_inr_per_break", "Total per break in rupees", "₹{}"),
    ]:
        lines.append(f"| {label} | " + " | ".join(fmt.format(o[x][key]) for x in "ABC") + " |")
    lines += [
        "",
        f"Volume: {m['breaks_per_month']:,} breaks per month.",
        "",
        "## What moves the total (dollars per month)",
        "",
        "| Change one input | A | B | C |",
        "|---|---|---|---|",
        *[f"| {s['change']} | {s['A']:,} | {s['B']:,} | {s['C']:,} |" for s in m["sensitivity"]],
        "",
        "## Reading",
        "",
        f"- **A costs more to run than B** (${o['A']['total_usd_per_month']:,} against ${o['B']['total_usd_per_month']:,}),"
        " because analysts ask several questions per break. At one question per break, A becomes the cheapest to run.",
        "- Running cost is small beside analyst time in all three options. It should not decide the choice.",
        "",
        "## Next step: AWS Pricing Calculator",
        "",
        "The costs above use AWS list prices and our own script. **We have not saved estimates in the AWS Pricing"
        " Calculator yet.** These are the monthly quantities for [calculator.aws](https://calculator.aws), us-east-1.",
        "",
        "| Estimate | Input tokens, large model | Output tokens, large model |",
        "|---|---|---|",
        *[f"| {NAMES[x]} | {o[x]['million_tokens_in']} million | {o[x]['million_tokens_out']} million |" for x in "AB"],
        "",
        "The vector store, workflow steps, logs and storage must be priced there too. Until then we use $500.",
        "",
        "## Limits",
        "",
        "- Token counts come from one break per call type, so they show size, not an average.",
        "- The `us.` profile processes data in the United States. If the client needs India only, the price must be"
        " checked again for an India profile.",
        "- Our SOPs are short. Real ones are longer, so look at the 3,000-token line above.",
        "- Retries, evaluation runs, monitoring and support time are not included.",
        "",
    ]
    return "\n".join(lines)


def main():
    m = build()
    write_json(RESULTS / "cost_model.json", m)
    write_text(ROOT / "docs/02-value/cost-model.md", report(m))
    print("Wrote results/cost_model.json and docs/02-value/cost-model.md")


if __name__ == "__main__":
    main()
