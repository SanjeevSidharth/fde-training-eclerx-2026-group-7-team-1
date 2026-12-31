# Handover: Platform and DevOps, Sprint 1 to Sprint 2

## Where things stand

- `uv run python scripts/run_all.py` rebuilds data, results and documents. `uv run pytest` proves that they agree.
- CI runs lint, tests, the secret scan and the frontend build.
- `src/sdc/` is empty on purpose. Sprint 2 code goes there.

## Open issues

| Issue | Why it matters |
|---|---|
| Pricing Calculator links are missing | The $500 fixed cost is a course value, not a real price |
| Budget alarm and tags are not created | Nobody is warned about spending |
| Model not tested on our tickets | We do not know its accuracy |
| Region not agreed | Tests ran on a United States profile |

## Decisions and why

| Decision | Why |
|---|---|
| Option B | It removes work from the largest step and can be audited |
| Rules before the model | Free, and right for 84.9<!--n:rules.combined.right_of_all_pct-->% of our generated breaks |
| Large model for classifying | The small one was wrong in both tries |
| Emails stay out of the first pilot | Planted instructions are the largest open risk |

## What to watch

- Do not tune the rules on the whole ticket file. Keep some tickets aside.
- If you change the data or a script, run `run_all.py` and then update the deck by hand. A test fails if you forget.
- Never read `data/_answer_key/` from product code.
