# Problem statement (increment 1.5)

**Status: ready to present. The client has not confirmed it yet.** No solution is named on this page on purpose.

| | |
|---|---|
| **For** | Settlement analysts at Northbridge Securities (fictional), who handle about 1,448<!--n:baseline.volume.mean--> breaks a day (MEASURED; client says 1,200) |
| **Who need** | To find out why a trade does not match, and get it fixed before it settles late |
| **Today** | Each break takes 24.1<!--n:baseline.effort.mean--> minutes of work (MEASURED; client says 22). 51.0<!--n:baseline.effort.gathering_pct-->% of that is gathering facts. 31.8<!--n:baseline.escalation.pct-->% of breaks go to a senior or to compliance (MEASURED; client says 35%) |
| **Causing** | 8.9<!--n:baseline.late.pct-->% of breaks are still open after T+2 (MEASURED on 26<!--n:baseline.late.count--> tickets; client says 6%). That brings penalties, funding cost and complaints. The amount is not known |
| **We will** | Cut the time spent on gathering facts and writing, while a person still decides and approves |

## Scope

| In | Out |
|---|---|
| Two break types: **SSI mismatch** and **missing or wrong allocation**. They are 53.1<!--n:value.pilot.share_pct-->% of breaks and 53.1<!--n:value.pilot.effort_share_pct-->% of effort (MEASURED) | The other four types |
| Read-only lookups: trades, SSI, confirmations, SOPs | Any write to Settlement Core |
| A proposed break type, the SOP step with its source, and a draft message | Sending without approval. Full automation |
| One desk team | Changes to a standing instruction (SOP-03 stays manual) |
| | Reading inbound emails in the first pilot |

An SSI tells us where the counterparty wants cash and securities delivered. An allocation is how one large trade is
split across client accounts.

## Assumptions, not yet checked

| Assumption | How we check |
|---|---|
| Generated tickets look enough like real ones | Run `scripts/profile_data.py` on an export of real tickets |
| Freed time will be used | Ask the sponsor what the desk will do with it |
| An analyst minute costs ₹20 | Ask finance |
| Analysts will trust a proposal that shows its source | Watch five analysts use a prototype |

## Constraints, which we cannot change

- A second person approves every message to a counterparty.
- Settlement Core takes one batch file a day and has no API.
- An SSI change is never accepted from an email alone.
- Account numbers stay out of logs.
- Data stays in the approved region. Information security must name it.

## Measured by

| Metric | Baseline | Target |
|---|---|---|
| Minutes of work per break | 24.1<!--n:value.targets.minutes.baseline--> | 17.0<!--n:value.targets.minutes.target--> |
| Breaks escalated | 31.8<!--n:value.targets.escalation_pct.baseline-->% | 27.1<!--n:value.targets.escalation_pct.target-->% |
| Breaks open after T+2 | 8.9<!--n:value.targets.late_pct.baseline-->% | 6.7<!--n:value.targets.late_pct.target-->% |
| Messages or writes without approval | not built | **0, always** |

Full list: [success-criteria.md](success-criteria.md).

## Client confirmation

Not confirmed yet. We ask for it in the sprint readout, from the Head of Settlement Operations. Any change they ask for will
be recorded here with the date.
