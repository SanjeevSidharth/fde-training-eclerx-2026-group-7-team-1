"""Did our measuring method find the hidden truth? Compares results/baseline.json with the answer key.

    uv run python scripts/check_method.py

Run it after profile_data.py. It is the only script that opens the hidden values.
"""

from common import KEY, RESULTS, ROOT, read_json, write_text


def compare():
    truth = read_json(KEY / "hidden_values.json")["expected"]
    b = read_json(RESULTS / "baseline.json")
    return [
        ("Effort per break, minutes", truth["effort_mean"], b["effort"]["mean"], b["effort"]["ci"]),
        ("Escalated, %", truth["escalation_pct"], b["escalation"]["pct"], b["escalation"]["ci"]),
        ("Open after T+2, %", truth["late_pct"], b["late"]["pct"], b["late"]["ci"]),
    ]


def main():
    lines = [
        "# Method check: did we find the hidden truth?",
        "",
        "> Written by `scripts/check_method.py`. Do not edit by hand; run the script again.",
        "",
        "The generator drew secret values before creating the tickets. The profiler never sees them."
        " If the method is sound, the secret value should fall inside our measured range about 19 times in 20.",
        "",
        "| Measure | Hidden value | MEASURED | 95% range | Inside the range? |",
        "|---|---|---|---|---|",
    ]
    for name, truth, measured, ci in compare():
        inside = "Yes" if ci[0] <= truth <= ci[1] else "**No**"
        lines.append(f"| {name} | {truth} | {measured} | {ci[0]} to {ci[1]} | {inside} |")
    lines += [
        "",
        "This is what generated data can prove: the measuring works. The same script can run on real tickets later.",
        "",
        "One fix was made along the way. The first run measured 13.0% open after T+2, far from the hidden value."
        " The cause was in the generator: it assumed every ticket has 20 desk hours until the end of T+2, but tickets"
        " opened a day later have fewer. We corrected the generator, not the profiler, and kept the same seed.",
        "",
    ]
    write_text(ROOT / "docs/01-discovery/method-check.md", "\n".join(lines))
    print("Wrote docs/01-discovery/method-check.md")


if __name__ == "__main__":
    main()
