# Rules for AI assistants and people in this repo

1. **Tag every number**: CLAIM (brief or decks), MEASURED (our data or our test, with the source), or ASSUMED.
2. **Never present a CLAIM as our result.** If they differ, show both.
3. **A MEASURED number must come from a script here.** In documents, link it: `1,448<!--n:baseline.volume.mean-->`, then
   run `scripts/sync_numbers.py`. Model tests are typed in once, in `results/model_tests.json`.
4. **All data is synthetic, and we say so.** No secrets, no real names, no client data.
5. **Never invent a model result.** If it was not run, write "not tested".
6. `scripts/profile_data.py` must not read `data/_answer_key/`.
7. Do not edit files marked "Do not edit by hand". Change the script and run it.
8. `src/sdc/` stays empty until Sprint 2.
9. Use simple words. Explain a settlement term the first time.
10. Course material stays in `docs/training/`, which Git ignores. Do not quote the facilitator appendix.

Before a commit: `uv run ruff check .`, `uv run pytest -q`, `uv run python scripts/secret_scan.py`.
