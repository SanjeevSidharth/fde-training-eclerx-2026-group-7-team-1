# Token and cost model (increment 1.7)

> Written by `scripts/cost_model.py`. Do not edit by hand; run the script again.

## Inputs

| Input | Value | Tag and source |
|---|---|---|
| Breaks per day | 1,448 | MEASURED, `results/baseline.json` |
| Questions per break (option A) | 2.96 | MEASURED: times an analyst opens an SOP per break |
| Breaks that need a message | 44.2% | MEASURED, `results/baseline.json` |
| Breaks that rules cannot settle | 12.0% | MEASURED, `results/rule_baseline.json` |
| Tokens per call | see steps | MEASURED on **one** break per call type, `results/model_tests.json` |
| Average SOP section | 57 tokens | MEASURED length of `data/sops/`, at an ASSUMED 4 characters per token |
| Extra SOP text per call | 106 tokens | ASSUMED: 3 sections retrieved, minus the short test SOP already in the measured call |
| Price per million tokens | $2.20 in, $11.00 out | Claude Sonnet 5, `us.` profile. AWS price list, us-east-1 |
| Price per million tokens | $0.035 in, $0.14 out | Nova Micro. AWS price list, us-east-1 |
| Working days per month | 22 | ASSUMED (course value) |
| Fixed cost per month | $500 | ASSUMED (course value), same for all three |
| Rupees per dollar | 95 | ASSUMED |

## Tokens per break, by step

| Option | Step | Model | Tokens in | Tokens out | Times per break |
|---|---|---|---|---|---|
| A | Answer a question from the SOPs | large | 291 | 278 | 2.96 |
| B | Classify what rules cannot settle | large | 123 | 4 | 0.12 |
| B | Give the SOP step with its source | large | 361 | 197 | 1.00 |
| B | Draft the message, when needed | large | 158 | 405 | 0.44 |
| C | Agent run, 3 calls | large | 3,953 | 867 | 1.00 |

The large model also classifies, because the small model gave the wrong label in both test runs.

## Result

| Per month | A | B | C |
|---|---|---|---|
| Model tokens | $349 | $163 | $581 |
| **Total with fixed cost** | **$849** | **$663** | **$1,081** |
| Model cost per break | $0.0109 | $0.0051 | $0.0182 |
| Total per break | $0.027 | $0.021 | $0.034 |
| Total per break in rupees | ₹2.5 | ₹2.0 | ₹3.2 |

Volume: 31,856 breaks per month.

## What moves the total (dollars per month)

| Change one input | A | B | C |
|---|---|---|---|
| Base case | 849 | 663 | 1,081 |
| Analysts ask only 1 question per break | 618 | 663 | 1,081 |
| SOP text is 3,000 tokens per call, as the course assumes | 1,449 | 866 | 1,486 |
| Answers are 50% longer | 993 | 729 | 1,233 |
| Every break needs a draft | 849 | 749 | 1,081 |
| Model classifies every break, no rules first | 849 | 672 | 1,081 |
| Small model does the classifying | 849 | 662 | 1,081 |
| Every day is as busy as the peak day | 970 | 720 | 1,282 |
| Fixed cost is $1,000, not $500 | 1,349 | 1,163 | 1,581 |

## Reading

- **A costs more to run than B** ($849 against $663), because analysts ask several questions per break. At one question per break, A becomes the cheapest to run.
- Running cost is small beside analyst time in all three options. It should not decide the choice.

## Next step: AWS Pricing Calculator

The costs above use AWS list prices and our own script. **We have not saved estimates in the AWS Pricing Calculator yet.** These are the monthly quantities for [calculator.aws](https://calculator.aws), us-east-1.

| Estimate | Input tokens, large model | Output tokens, large model |
|---|---|---|
| A. Knowledge-base copilot | 27.4 million | 26.2 million |
| B. Fixed workflow | 14.2 million | 12.0 million |

The vector store, workflow steps, logs and storage must be priced there too. Until then we use $500.

## Limits

- Token counts come from one break per call type, so they show size, not an average.
- The `us.` profile processes data in the United States. If the client needs India only, the price must be checked again for an India profile.
- Our SOPs are short. Real ones are longer, so look at the 3,000-token line above.
- Retries, evaluation runs, monitoring and support time are not included.
