# Process maps (increment 1.6)

Minutes are MEASURED averages over all breaks, from [data-profile.md](../01-discovery/data-profile.md).

## Today

```mermaid
flowchart LR
  subgraph Analyst
    A[Break is flagged] --> B[Find and read the SOP]
    B --> C[Look up trade, SSI, confirmation]
    C --> D[Write to the counterparty]
    F[Decide and resolve]
  end
  subgraph Counterparty
    D --> E[Reply]
  end
  E --> F
  subgraph Senior or compliance
    G[Escalation]
  end
  C -.-> G
  G -.-> F
  F --> H[Close the ticket]
```

| Step | Minutes | Pain |
|---|---|---|
| Find and read the SOP | 3.7<!--n:baseline.effort.steps.read_sop--> | Opened 2.96<!--n:baseline.effort.sop_opens_mean--> times per break. Two SOPs disagree |
| Look up trade, SSI, confirmation | 8.6<!--n:baseline.effort.steps.lookups--> | The largest step, and the same lookups each time |
| Write to the counterparty | 5.5<!--n:baseline.effort.steps.message--> | Needed in 44.2<!--n:baseline.effort.message_share_pct-->% of breaks |
| Wait for the reply | not work time | Middle wait 3.1<!--n:baseline.waiting.median_desk_hours--> desk hours. Late tickets 24.4<!--n:baseline.waiting.late_median_desk_hours--> |
| Decide and resolve | 6.3<!--n:baseline.effort.steps.resolve--> | Needs judgement |
| Escalate | not timed | 31.8<!--n:baseline.escalation.pct-->% of breaks |

## After the change (option B)

```mermaid
flowchart LR
  A[Break is flagged] --> B[Rules compare the records]
  B -->|one clear type| D[Show the SOP step with its source]
  B -->|not clear| C[Model suggests a type]
  C -->|sure| D
  C -->|not sure| P[Analyst works it by hand]
  D --> E[Draft the message, if one is needed]
  E --> R{{Analyst checks. Second person approves}}
  R -->|approved| S[Message is sent]
  R -->|rejected| P
  S --> F[Analyst decides and resolves]
  P --> F
  F --> L[Log who, when, source, approver]
```

| Step | Who | What changes |
|---|---|---|
| Compare records | Rules | No tokens. Right type for 84.9<!--n:rules.combined.right_of_all_pct-->% of breaks (MEASURED, with keywords as backup) |
| Suggest a type | Model | Only for the 12.0<!--n:rules.to_a_person_pct-->% that rules leave open |
| SOP step and draft | Model | The analyst reads, not searches |
| **Approve** | **Two people** | **Nothing leaves without it** |
| Decide and resolve | Analyst | No change |

What does not change: waiting for the counterparty, compliance cases, and the daily batch file.
