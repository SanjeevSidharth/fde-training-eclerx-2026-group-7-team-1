# Role log: Sanjeev, Sprint 1

Listed role: Platform and DevOps. In this repo I covered all five roles.

*An AI assistant (Claude) drafted this log from the project record.*

## What I owned

- The model tests in the AWS sandbox: token counts for each step, ten sample breaks, options A, B and C on one break, and
  three repeat drafts.
- The repo with its CI, secret scan and the rule that every number needs a source.
- The deliverables of all five roles: discovery, value, options, cost and risks. Claude wrote most of the first drafts.

I come from retail and settlements are new to me. That is why the documents explain each term in simple words.

## What I decided, and why

| Decision | Why |
|---|---|
| Start Sprint 1 again | The first version repeated the numbers from the decks. They did not come from anything we had built or measured |
| Generate our own data | The trainer told us to. The script hides its values, so that the baseline has to be found |
| Raise the output limit | On Day 4 the answers stopped at 400 and 350 tokens. They were cut off, not finished |
| Test the draft message again | The first draft showed full account numbers and no call-back. After the prompt asked for both, 3 of 3 were right |
| Use the large model to classify | The small model gave the wrong label both times |
| Recommend option B | It is almost tied with A on points, but it saves about 7.1<!--n:value.options.B.saved_minutes--> minutes per break and A about 1.1<!--n:value.options.A.saved_minutes--> |

## What I merged into the repo

| Area | Content |
|---|---|
| Data and scripts | 300 tickets, 5,000 trades, 12 SOPs, and the scripts that measure them |
| Discovery | Stakeholders, interview notes, baseline, success criteria, problem statement |
| Value and options | Process maps, ROI, cost model, matrix, recommendation, risks |
| Day 6 | AWS map, narrow IAM policy, triage contract, handover |
| Delivery | Tests, CI, a small React page and the readout deck |

## What I would change next time

- Create the test data on the first day, before writing any document.
- Mark each number as claimed, measured or assumed from the start.
- Test the model on our own tickets, not only on the course examples.
- Get labels checked by someone who knows settlements. This time an AI assistant suggested them.
