# Rule baseline: how far do plain rules get?

> Written by `scripts/rule_baseline.py`. Do not edit by hand; run the script again.

MEASURED on 292 generated tickets, scored against `data/_answer_key/tickets_key.csv`. No language model was used.

| Method | Gives an answer | Right when it answers | Right out of all breaks |
|---|---|---|---|
| Compare record fields | 79.8% | 97.9% | 78.1% |
| Keywords in the text | 51.4% | 89.3% | 45.9% |
| Fields, then keywords | 88.0% | 96.5% | 84.9% |
| Desk's own tag, for comparison | 95.5% | 95.3% | 91.1% |

## By break type (fields, then keywords)

| Break type | Tickets | Correctly found |
|---|---|---|
| SSI mismatch | 86 | 83.7% |
| Missing or wrong allocation | 77 | 76.6% |
| Price or quantity mismatch | 48 | 87.5% |
| Unmatched confirmation | 31 | 93.5% |
| Insufficient securities | 20 | 85.0% |
| Corporate-action impact | 30 | 96.7% |

Most common mistakes: Missing or wrong allocation read as Unmatched confirmation (2); Missing or wrong allocation read as SSI mismatch (2); Insufficient securities read as Price or quantity mismatch (1).

## What this tells us

- Comparing records does most of the work. It costs no tokens. 12.0% of breaks still get no answer from rules, and those are the ones where a language model has to earn its place.
- A language model step should run **after** the rules, on what they cannot settle.

## Emails

- 7 of 120 emails carry a planted instruction. A simple pattern check caught 6 and missed 1, with 0 false alarms. A filter alone is not a control, so the approval gate must hold.
- 18 emails contain an account number, so masking is needed before logging.
- 25 emails contain a forwarded thread.

## Limits

- We wrote both the tickets and the rules. Real ticket text will be messier, so expect lower scores.
- The rules were not tuned after the first score.
- Tickets with two problems count as right only if the main problem is named.
