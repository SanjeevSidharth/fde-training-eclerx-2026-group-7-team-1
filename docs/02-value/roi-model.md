# ROI model v1 (increment 1.6)

> Written by `scripts/value_model.py`. Do not edit by hand; run the script again.

ROI means return on investment: what we get back for what we spend.

## Assumptions

The minutes per step are MEASURED. **How much each step shrinks is ASSUMED.** Only a timed pilot can prove it.

| Step | A | B | C |
|---|---|---|---|
| Find and read the SOP | -50% | -60% | -70% |
| Look up records | no change | -70% | -80% |
| Write the message | no change | -50% | -50% |
| Decide and resolve | no change | no change | -15% |
| Added review time, minutes | 0.5 | 2.5 | 3.5 |
| Breaks it helps with | 80.0% ASSUMED | 84.9% MEASURED (rules find the right type) | 92.5% GUESS |
| Build cost, ₹ million | 6 | 12 | 18 |

Also ASSUMED: ₹20 per analyst minute (finance must confirm), 264 working days a year, yearly support at 15% of build cost.

## Result, whole desk

| | A | B | C |
|---|---|---|---|
| Net minutes saved per break | 1.1 | 7.1 | 8.9 |
| Share of effort saved, % | 4.5 | 29.5 | 37.1 |
| Minutes per break after | 23.0 | 17.0 | 15.2 |
| Yearly value of time, ₹ million | 8.3 | 54.4 | 68.3 |
| Yearly running and support cost, ₹ million | 1.9 | 2.6 | 3.9 |
| Yearly net value, ₹ million | 6.4 | 51.8 | 64.4 |
| Payback, months | 11.3 | 2.8 | 3.4 |
| First-year cost, ₹ million | 7.9 | 14.6 | 21.9 |

For B this is about 172 analyst hours a day. It is **capacity released, not cash saved**. It is worth money only if the desk uses the time, for example to absorb growth or to stop overtime.

C shows the highest net value, but its extra part rests on guesses: how many more breaks it solves and how much more time it saves. B rests on a measured share. See [the recommendation](../03-options/recommendation.md).

## Sensitivity for option B

| Change one input | Yearly net value, ₹ million | Payback, months |
|---|---|---|
| Base case | 51.8 | 2.8 |
| Steps shrink 30% less than assumed | 30.4 | 4.7 |
| Review takes 5 minutes, not 2.5 | 35.6 | 4.0 |
| Rules get only 60% of breaks right | 35.7 | 4.0 |
| Analyst minute costs ₹10, not ₹20 | 24.6 | 5.8 |
| Only 30% of freed time is put to use | 13.8 | 10.5 |
| Build costs ₹24M, not ₹12M | 50.0 | 5.8 |
| Client's own 1,200 breaks a day | 42.5 | 3.4 |

The answer depends most on whether the freed time is really used. Ask the sponsor about that first.
If review takes more than about 10.9 minutes per break, B saves nothing.

## Pilot slice

The two types that use the most effort are **Missing or wrong allocation** and **SSI mismatch**.

| | Value |
|---|---|
| Share of breaks | 53.1% (MEASURED), about 769 a day |
| Share of effort | 53.1% (MEASURED) |
| Rules find the right type | 80.3% (MEASURED) |
| Net minutes saved per break | 6.7 (from the ASSUMED cuts above) |
| Hours released per day | about 86 |

## Kinds of benefit

| Benefit | Kind | In the numbers? |
|---|---|---|
| Analyst minutes saved | Capacity released | Yes |
| Fewer escalations caused by SOP doubt | Capacity released | No, listed as extra |
| Fewer late settlements | Loss avoided | No, penalty cost is unknown |
| Overtime that stops | Cash saved | No, the client has not shared a figure |
