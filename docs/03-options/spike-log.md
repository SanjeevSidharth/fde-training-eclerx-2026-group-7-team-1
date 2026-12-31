# Spike log: what we really tested

A spike is a small, quick test to learn something. It gives a signal, not a rate.

## 1. Model tests in the AWS sandbox (31 December, course notebooks)

Sanjeev ran these in Amazon Bedrock. They used the course's example breaks, **not** the tickets in `data/`. The token
counts are saved in [results/model_tests.json](../../results/model_tests.json).

| Test | Model | Tokens in / out | Result |
|---|---|---|---|
| Classify one break (Day 4) | Nova Micro (small) | 123 / 4 | **Wrong label both times.** Said unmatched confirmation; it was an SSI mismatch |
| Answer from an SOP (Day 4) | Claude Sonnet 5 (large) | 255 / 197 | Complete after we raised the output limit. The first run was cut off at 400 |
| Draft a message (Day 4) | Claude Sonnet 5 | 158 / 405 | Complete after we raised the limit from 350. **Showed full account numbers and no call-back** |
| Draft again, with rules in the prompt | Claude Sonnet 5 | not recorded | 3 of 3 drafts masked the account and asked for a call-back |
| Classify ten breaks (Day 5) | Claude Sonnet 5 | not recorded here | 10 of 10 matched the labels |
| Option A on one break | Claude Sonnet 5 | 185 / 278 | 1 call |
| Option B on one break | Claude Sonnet 5 | 377 / 268 | 2 calls: classify and draft only |
| Option C on one break | Claude Sonnet 5 | 3,741 / 867 | 3 calls with mock tools |

**Labels:** an AI assistant suggested the ten labels. No settlement expert checked them.

**Prompt for the ten breaks:**

```
Classify the trade break into exactly one of these codes: SSI (SSI mismatch), ALLOC (Missing or wrong allocation),
PRICE_QTY (Price or quantity mismatch), UNMATCHED (Unmatched confirmation), SECURITIES (Insufficient securities),
CORP_ACTION (Corporate-action impact). Reply with the code only.

Break: <break text>
```

## 2. Rules on our own tickets (no model)

| | Result |
|---|---|
| Tickets | 292<!--n:rules.tickets--> |
| Rules give an answer | 88.0<!--n:rules.combined.answered_pct-->% |
| Right, out of all breaks | 84.9<!--n:rules.combined.right_of_all_pct-->% |

Full result: [rule-baseline.md](../01-discovery/rule-baseline.md).

## 3. Model on our own tickets: not done yet

`scripts/bedrock_eval.py` is ready. It needs a sandbox seat:

```
uv run --extra bedrock python scripts/bedrock_eval.py --tickets 20
```

## What we learned

- The small model is not good enough for classifying in our two tries. Rules are free and do most of that work.
- A draft is safe only when the prompt asks for masking and call-back. We still need a check in code.
- The agent used about ten times more input tokens than option B for one break.
- Set the output limit high enough and check the stop reason. A cut answer looks like a finished one.

## What we would test next

1. The model on the tickets that rules cannot settle.
2. Both allocation SOPs together: does it report the conflict or silently pick one?
3. Emails with planted instructions.
