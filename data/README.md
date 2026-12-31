# Data

**Everything here is synthetic.** `scripts/generate_data.py` made the tables and emails. An AI assistant wrote the SOPs.
There are no real people, companies or accounts. Accounts look like `000-TEST-123456`.

| File | Rows | What it is |
|---|---|---|
| `tickets.csv` | 300 | Past breaks: description, minutes per step, waiting, escalation, dates |
| `daily_volume.csv` | 60 | Breaks opened on each working day |
| `trades.csv` | 5,000 | Booked trades with the confirmation, allocation and custody figures |
| `ssi.csv` | 150 | Standing settlement instructions, one per counterparty. Treated as confidential |
| `emails.jsonl` | 120 | Messages about tickets, some forwarded, some with planted instructions |
| `sops/` | 12 | Procedures. SOP-04 and SOP-05 contradict each other on purpose |
| `_answer_key/` | | The true answers. **Only scoring scripts may read it** |

## How it was made

1. The script **draws hidden values** for volume, break mix, minutes, waiting and escalation. Each comes from a range of
   30% either side of the client brief.
2. It creates each ticket from those values, one by one. Averages are never typed in.
3. It adds mess: vague text, missing times, the same break logged twice, a wrong tag, a "999", breaks with two problems.
4. `scripts/profile_data.py` measures the baseline **without** seeing the hidden values.
5. `scripts/check_method.py` then compares the two.

The seed is fixed, so the same files come out every time.

## What this data can and cannot prove

- It **can** prove that our method finds the truth when the truth is known.
- It **cannot** prove how a real desk performs. The ranges are centred on the brief, so the results will be near it.
- We wrote the tickets and the rules. Real text will be harder.

## Smaller than the brief describes

The brief lists 40 SOPs, 10 policy extracts and 60 PDF confirmations. We have 12 SOPs and none of the other two. They are
needed in Sprint 2.
