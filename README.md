# Settlement Desk Copilot: Sprint 1

A training project for the FDE program. The client, Northbridge Securities, is fictional. **All data is synthetic.**

**The problem.** When our record of a trade and the counterparty's record do not match, the trade cannot settle. That is
called a break. Analysts have to find out why, one break at a time.

**Our recommendation.** A fixed workflow (option B): rules compare the records, a model explains the SOP step and drafts
the message, and a person approves. Start with SSI and allocation breaks.

## What we found

| | Client's claim | Measured in our generated data |
|---|---|---|
| Breaks per day | 1,200 | **1,448<!--n:baseline.volume.mean-->** |
| Minutes of work per break | 22 | **24.1<!--n:baseline.effort.mean-->** |
| Passed up to a senior or compliance | 35% | **31.8<!--n:baseline.escalation.pct-->%** |
| Still open after T+2 | 6% | **8.9<!--n:baseline.late.pct-->%** |
| Right break type, with rules only | no claim | **84.9<!--n:rules.combined.right_of_all_pct-->%** |

Generated data proves that our method works. It does not prove how a real desk performs. [How the data was made](data/README.md).

## Where to look

| Folder | Content |
|---|---|
| [docs/01-discovery](docs/01-discovery/README.md) | Stakeholders, interviews, measured baseline, success criteria, problem statement |
| [docs/02-value](docs/02-value/README.md) | Process maps, value story, ROI, token and cost model |
| [docs/03-options](docs/03-options/README.md) | Weights, tests, options matrix, recommendation, risks |
| [docs/04-architecture](docs/04-architecture/README.md) | AWS map, narrow IAM policy, triage contract |
| [docs/readout](docs/readout/sprint1-readout.pptx) | Ten-minute deck |
| [docs/exit-gate-checklist.md](docs/exit-gate-checklist.md) | What is done, and what comes next |
| `data/`, `scripts/`, `results/` | Data, the code that measures it, and the saved results |
| `frontend/` | Small React page that shows the baseline |
| `src/sdc/` | Empty until Sprint 2 |

## Run it

Needs [uv](https://docs.astral.sh/uv/). The page also needs Node.js 22 or newer.

```
uv sync
uv run python scripts/run_all.py
uv run pytest -q
```

```
cd frontend
npm ci
npm test
npm run dev
```

## Team and roles, Sprint 1

| Listed role | Team member |
|---|---|
| Client Lead | Assigned to a teammate |
| Solution Architect | Assigned to a teammate |
| Platform and DevOps | Sanjeev |
| Trust and Eval | Assigned to a teammate |
| AI Builder | Not assigned in the team sheet |
| No role assigned yet | Three teammates |

These are the listed roles for Group 7, Team 1. Teammates are not named because this repo is public. **In this repo Sanjeev covered all five roles.**

**Pilot slice:** SSI mismatch and missing or wrong allocation, read-only lookups, drafts that a person approves.
**Problem statement:** ready to present to the client role-player. Not confirmed yet.

## AI help

An AI assistant (Claude) wrote most of the code, data and documents. The AWS model tests were run by Sanjeev. Tests check
that every linked number in the documents matches the results.
