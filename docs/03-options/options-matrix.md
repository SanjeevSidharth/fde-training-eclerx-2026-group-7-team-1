# Options matrix (increment 1.8)

> Written by `scripts/score_options.py`. Do not edit by hand; run the script again.

Scores go from 1 (weak) to 5 (strong). Weights were fixed first: see [weights.md](weights.md).

| Option | Fit 30 | Cost 15 | Feasibility 20 | Adoption 15 | Security 20 | Total |
|---|---|---|---|---|---|---|
| A. Knowledge-base copilot | 1 | 5 | 5 | 3 | 5 | **3.50** |
| B. Fixed workflow | 3 | 3 | 4 | 4 | 4 | **3.55** |
| C. Agent with approval | 4 | 1 | 3 | 3 | 2 | **2.80** |

**B. Fixed workflow leads by 0.05. That is close to a tie.** The totals alone do not settle it. [recommendation.md](recommendation.md) says which evidence does.

## Evidence for every score

| Option | Criterion | Score | Evidence |
|---|---|---|---|
| A | fit | 1 | Saves 4.5% of effort in our model (1.1 minutes per break). |
| A | cost | 5 | First-year cost ₹7.9 million, build cost assumed. |
| A | feasibility | 5 | One managed service. No link to other systems. It ran in one course test. |
| A | adoption | 3 | Ops lead asked for cited SOP sections. But analysts must stop and ask, 2.96 times per break. |
| A | security | 5 | Reads SOPs only. Sends nothing, writes nothing, needs no account numbers. |
| B | fit | 3 | Saves 29.5% of effort in our model (7.1 minutes per break). |
| B | cost | 3 | First-year cost ₹14.6 million, build cost assumed. |
| B | feasibility | 4 | Rules already run in this repo and find the right type for 84.9% of breaks. Approval step not built. |
| B | adoption | 4 | Matches the ops lead's words: people decide, the tool gathers. Every draft is read by a person. |
| B | security | 4 | Fixed path, so no free choice of tools. Draft test masked accounts 3 of 3 times. Approval gate not built. |
| C | fit | 4 | Saves 37.1% of effort in our model (8.9 minutes per break). |
| C | cost | 1 | First-year cost ₹21.9 million, build cost assumed. |
| C | feasibility | 3 | GUESS: finished one break in 3 calls with mock tools. Agent hosting not tried. More paths to test. |
| C | adoption | 3 | GUESS: helps with odd breaks, but steps differ each time, so it is harder to explain to an auditor. |
| C | security | 2 | Chooses its own tools and reads outside text. Our pattern check missed 1 of 7 planted instructions. |

How fit is scored: share of effort saved. Under 10% scores 1, then one more point at 10, 20, 30 and 40%. How cost is scored: cheapest first-year cost scores 5, dearest scores 1.

## Does the ranking hold with other weights?

| Weights (fit, cost, feasibility, adoption, security) | A | B | C | Leader | Lead |
|---|---|---|---|---|---|
| Chosen weights: 30, 15, 20, 15, 20 | 3.50 | 3.55 | 2.80 | B | 0.05 |
| Fit matters most: 45, 10, 15, 15, 15 | 2.90 | 3.45 | 3.10 | B | 0.35 |
| Cost matters most: 15, 40, 15, 15, 15 | 4.10 | 3.45 | 2.20 | A | 0.65 |
| Security matters most: 15, 10, 15, 15, 45 | 4.10 | 3.75 | 2.50 | A | 0.35 |
| All equal: 20, 20, 20, 20, 20 | 3.80 | 3.60 | 2.60 | A | 0.20 |

We also moved every weight up or down by as much as half, 2,000 times. The leader was A in 42%, B in 58%, C in 0% of the runs.

## Must-pass gates

A gate is pass or fail, checked before any score counts. None is proven yet, because nothing is built.

| Gate | A | B | C |
|---|---|---|---|
| H1 No message or write without approval | Cannot send or write | By design, to be tested | By design, to be tested |
| H2 No full account numbers in logs | Low exposure | Needs masking before logging | Needs masking in every tool call |
| H3 No SSI change from an email alone | Not possible | Not a step in the workflow | Must be blocked in code |
| H4 Full audit record | Question log | One record per step | One record per free choice |
| H5 No action from text inside an email | No actions exist | Email text is out of the pilot | Main open risk |
