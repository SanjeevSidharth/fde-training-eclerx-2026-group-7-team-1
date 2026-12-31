# Interview notes (increment 1.3)

> **These interviews are synthetic.** An AI assistant wrote them from the client brief and the Day 2 deck. They are
> not a record of the role-played interviews in class (Day 2).

People, quotes and numbers are fictional. In these notes:

- **CLAIM**: the person said it. Nobody has checked it yet.
- **ASSUMED**: our reading.

What our data says about these claims is in the [last section](#what-the-data-says-about-what-we-heard).

- [Interview 1: Head of Settlement Operations](#interview-1-head-of-settlement-operations-sponsor)
- [Interview 2: Ops team lead](#interview-2-ops-team-lead)
- [Interview 3: Compliance officer](#interview-3-compliance-officer)

---

## Interview 1: Head of Settlement Operations (sponsor)

|                   |                                                                             |
| ----------------- | --------------------------------------------------------------------------- |
| Date / length     | Day 2 · 15 min                                                              |
| Lead interviewers | Client Lead, Solution Architect                                             |
| Note-taker        | Trust and Eval                                                              |
| Arc steps covered | Open ✔ · Walk the case ✔ · Quantify ✔ · Constraints ✔ · Success and close ✔ |

### Notes by arc step

**1. Open:** Explained that we are here to learn how the desk handles breaks today, not to
pitch a tool. 15 minutes, notes shared back within the day. Sponsor agreed and asked us to be quick.

**2. Walk the case:** Asked about the last break that reached their desk.

- An SSI mismatch with a large custodian on a bond trade, which reached them because it was about to miss settlement.
- The analyst had found the issue but waited around half a day for the counterparty to confirm new instructions by email (CLAIM).
- The sponsor was pulled in to call the counterparty's ops manager directly. "That should never need me."

**3. Quantify:**

- About 1,200 breaks a day (CLAIM, ops dashboard). Rises at month end and around index rebalances (CLAIM, peak size unknown).
- Mean handling time "about 22 minutes" (CLAIM, ticket timestamps). The sponsor was unsure whether that is elapsed time or effort.
- About 35% escalated to a senior or compliance (CLAIM, ticket tags).
- About 6% still open after T+2 (CLAIM, ageing report). This is "the number the COO asks about".
- Penalty and funding cost of fails: "material, and going up with the shorter cycle" (CLAIM, no figure given → UNKNOWN).
- Team size and loaded cost per analyst minute: not given. Referred us to finance (UNKNOWN).

**4. Constraints:**

- Wants something visible within the quarter (CLAIM).
- Will not accept "new operational risk". Asked what counts as risk, they named a wrong instruction reaching the core system, and a counterparty receiving something embarrassing.
- Budget: "depends on the case you bring me" (no number).

**5. Success and close:**

- Opening ask: "I want this fully automated." When asked _what full automation looks like on a normal Tuesday_: "Analysts would not touch routine breaks."
- Asked which breaks are routine: "The ones that follow the SOP, I think." They could not size them and pointed us to the ops lead (UNKNOWN).
- Worst case if one is handled wrongly: "A fail. Penalties, and a client on the phone."

### Buckets

| Bucket      | Notes                                                                                                                                                                                                                                                                      |
| ----------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **FACTS**   | ~1,200 breaks/day (CLAIM, ops dashboard) · ~22 min mean handling (CLAIM, ticket timestamps) · ~35% escalated (CLAIM, ticket tags) · ~6% open after T+2 (CLAIM, ageing report)                                                                                                              |
| **ASSUMED** | Most breaks follow an SOP (ASSUMED, check tickets) · Shorter settlement cycle increases fail cost (ASSUMED, ask finance) · 22 min is effort, not elapsed time (ASSUMED, run the baseline check: elapsed ≠ effort)                                                                            |
| **UNKNOWN** | What "routine" means and what share of breaks it covers → ops lead · Loaded cost per analyst minute → finance / sponsor · Fail penalty and funding cost per year → finance · Peak volume at month end → ops dashboard owner · Pilot budget cap → sponsor, after cost model |
| **QUOTES**  | "I want this fully automated." · "Analysts would not touch routine breaks." · "That should never need me." · "A fail. Penalties, and a client on the phone." · "The T+2 number is the one the COO asks about."                                                             |
| **PEOPLE**  | Sponsor (champion) · COO (the sponsor's escalation, future readout audience, new) · Finance business partner (owns cost data, new)                                                                                                                                                   |

### Playback (3 sentences)

> You want fewer breaks ageing past T+2 and a lower cost per break, without adding new
> operational risk. "Full automation" for you means analysts not touching routine breaks,
> but we still need to define routine with the ops lead. We will come back with numbers we
> have checked in the ticket data and an option that shows where a human stays in the loop.

Sponsor's response: agreed, and added "and tell me what it costs."

---

## Interview 2: Ops team lead

|                   |                                                                             |
| ----------------- | --------------------------------------------------------------------------- |
| Date / length     | Day 2 · 15 min                                                              |
| Lead interviewers | Client Lead, AI Builder                                                     |
| Note-taker        | Platform and DevOps                                                         |
| Arc steps covered | Open ✔ · Walk the case ✔ · Quantify ✔ · Constraints ✔ · Success and close ✔ |

### Notes by arc step

**1. Open:** Stated purpose and time. The lead asked straight away whether this was "about
reducing the team". We said the brief is about clearing breaks faster with less risk, and
that we were there to understand the work.

**2. Walk the case:** "Walk me through the last break you chased, step by step."

- Allocation break on a block equity trade: one sub-account missing from the counterparty's allocation.
- Steps described: open the ticket → look up the trade in trade capture → compare against the confirmation PDF → search the ops wiki for the right SOP → check the shared mailbox for earlier emails with that counterparty → draft an email → wait.
- "Finding the right SOP is half the job. Two of them say different things about allocations." (CLAIM, conflicting SOPs, to verify in the data pack)
- Most of the time went into gathering, not deciding (CLAIM). Estimated gathering at "15 of the 22 minutes" (CLAIM, to verify).
- The email was rewritten once because a junior analyst's draft "was too blunt for that client".

**3. Quantify:**

- A senior analyst can clear "20–25 simple breaks a day", juniors fewer (CLAIM).
- SSI mismatches and allocation breaks are "most of the volume, more than half" (CLAIM; compare with the brief's 28% + 20% shares).
- Many breaks are "the same five lookups every time" (CLAIM).
- About a third of escalations happen "because a junior is not sure which SOP applies", not because the break is hard (CLAIM → check escalation reasons in ticket tags).
- Counterparty reply time: "same day for the big ones, sometimes two days for small ones" (CLAIM).

**4. Constraints:**

- Analysts must stay in control of what goes to a counterparty. "Message quality is our reputation."
- The shared mailbox is where history lives. Emails often include forwarded threads from third parties (CLAIM, injection risk for Trust and Eval).
- Trade capture and SSI database lookups are read-only for analysts. Changes go through the core system's daily batch (CLAIM, check cut-off time with core system owner).
- Asked about security, the lead said: "Information security will never agree to this." We asked who in security, and what they would need to see. The lead offered an intro to the infosec contact (new person).

**5. Success and close:**

- Success in their words: "My analysts spend their time deciding, not searching." "A junior can handle what a senior handles today, with the right SOP in front of them."
- What must never happen: "Something goes to a counterparty that nobody on my team read."
- Agreed to share 20 anonymised (synthetic) past tickets they consider routine, to start the golden set.

### Buckets

| Bucket      | Notes                                                                                                                                                                                                                                                                                               |
| ----------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **FACTS**   | SSI + allocation breaks are more than half of volume (CLAIM; brief says 28% + 20% = 48%, reconcile) · Lookups in trade capture and SSI DB are read-only (CLAIM) · Two allocation SOPs conflict (CLAIM, verify in data pack)                                                                                     |
| **ASSUMED** | ~15 of 22 min is gathering, not deciding (ASSUMED, from their estimate; time a sample) · Seniors clear 20–25 simple breaks/day (CLAIM, treat as ASSUMED until measured) · ~1/3 of escalations are SOP uncertainty (ASSUMED, check ticket tags)                                                                              |
| **UNKNOWN** | Definition of "routine" break, by type → ops lead to label 20 tickets · Team size and junior/senior mix → ops lead · Escalation reason codes in tickets? → ticket system owner · Core system batch cut-off and response time → core system owner · Infosec position on email data → infosec contact |
| **QUOTES**  | "Finding the right SOP is half the job." · "Message quality is our reputation." · "Something goes to a counterparty that nobody on my team read." · "My analysts spend their time deciding, not searching." · "Is this about reducing the team?" · "Information security will never agree to this." |
| **PEOPLE**  | Ops team lead (cautious, worried about adoption and headcount) · Senior analyst (SOP expert, possible SME for golden Q&A, new) · Infosec contact (intro offered, new) · Ticket system owner (new)                                                                                                   |

### Playback (3 sentences)

> Most of an analyst's time on a break goes into finding the trade, the SSI and the right
> SOP, not into deciding what to do. You want analysts to stay in control of every
> counterparty message, and nothing should leave that someone on your team has not read.
> We will check your gathering-versus-deciding split against the ticket data and use the 20
> routine tickets you share as our first test cases.

Ops lead's response: agreed. The lead asked that analysts see the cited SOP section, "not just an answer".

---

## Interview 3: Compliance officer

|                   |                                                                             |
| ----------------- | --------------------------------------------------------------------------- |
| Date / length     | Day 2 · 15 min                                                              |
| Lead interviewers | Client Lead, Trust and Eval                                                 |
| Note-taker        | Solution Architect                                                          |
| Arc steps covered | Open ✔ · Walk the case ✔ · Quantify ✔ · Constraints ✔ · Success and close ✔ |

### Notes by arc step

**1. Open:** Stated purpose and time, and that notes would be shared for correction. The
officer asked what data we would be using. We said synthetic only in the sandbox.

**2. Walk the case:** Asked about the last break escalated to compliance.

- An analyst wanted to send a counterparty an SSI change confirmation. The new SSI had arrived in an email that "didn't look right". Compliance stopped it and the counterparty's change was verified by a call-back to a known contact (CLAIM).
- "That is exactly the case where speed is the enemy."

**3. Quantify:**

- Compliance reviews "a slice" of escalated breaks, mainly SSI changes and anything with a client complaint (CLAIM, share unknown).
- Review takes "minutes if the audit trail is clean, an hour if I have to rebuild it from emails" (CLAIM).
- Suspicious SSI-change emails: "a few a month" (CLAIM, no figure → UNKNOWN).
- Regulatory reporting obligations on fails exist, and the count matters (CLAIM, details → UNKNOWN).

**4. Constraints:**

- **Four-eyes on outbound counterparty messages** is non-negotiable (CLAIM).
- Every action must be traceable: who proposed, who approved, what source they relied on, when (CLAIM).
- SSI data and account numbers are confidential and must not appear in logs or any tool output that leaves the approved environment (CLAIM, verify classification with infosec).
- Any change to standing instructions must be verified out-of-band, never on the strength of an email alone (CLAIM).
- Asked how a model "decides". They need to be able to explain any proposal to an auditor (explainability).

**5. Success and close:**

- Success in their words: "I can see, for any message, who wrote it, who approved it, and why." "Fewer things land on my desk because they were done right first time."
- What must never happen: "An instruction change goes out because an email told it to." "Account numbers in a log file."
- Will review the draft success criteria and wants a named guardrail metric for unapproved actions.

### Buckets

| Bucket      | Notes                                                                                                                                                                                                                                                                                                                     |
| ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **FACTS**   | Four-eyes required on outbound counterparty messages (CLAIM, policy extract in data pack) · SSI changes need out-of-band verification (CLAIM) · SSI data is confidential (CLAIM, confirm classification)                                                                                                                              |
| **ASSUMED** | Compliance review is fast when the audit trail is complete (ASSUMED, from "minutes vs an hour") · Share of escalations reaching compliance is small (ASSUMED, check ticket tags)                                                                                                                                                      |
| **UNKNOWN** | Exact share of the 35% escalations that reach compliance → ticket tags · Count of suspicious SSI-change emails → compliance / data pack emails · Regulatory reporting thresholds for fails → compliance · Data residency and region rules → infosec / enterprise architect · Retention period for audit logs → compliance |
| **QUOTES**  | "That is exactly the case where speed is the enemy." · "I can see, for any message, who wrote it, who approved it, and why." · "An instruction change goes out because an email told it to." · "Account numbers in a log file." · "Fewer things land on my desk because they were done right first time."                 |
| **PEOPLE**  | Compliance officer (gatekeeper) · Infosec (data classification, repeated from interview 2) · Internal audit (consumer of the audit trail, new)                                                                                                                                                                            |

### Playback (3 sentences)

> Nothing goes to a counterparty without a second person approving it, and every message
> needs a trail showing who proposed it, who approved it and which source they used. SSI
> changes are never accepted on the strength of an email alone, and account numbers must
> never appear in logs. We will bring you draft success criteria with a hard gate of zero
> unapproved outbound messages or writes, for you to review.

Compliance officer's response: agreed, and asked that "zero" be checked on every run, not sampled.

---

## What the data says about what we heard

MEASURED figures come from [data-profile.md](data-profile.md). The tickets are generated, so this shows how we check a
claim. It is not proof about a real desk.

| What we heard | Who | MEASURED | Verdict |
|---|---|---|---|
| "About 1,200 breaks a day" | Sponsor | 1,448<!--n:baseline.volume.mean--> a day on average | Higher than claimed |
| "About 22 minutes", effort or elapsed time not known | Sponsor | 24.1<!--n:baseline.effort.mean--> minutes of work. The middle ticket is open for 4.3<!--n:baseline.waiting.median_elapsed_hours--> hours | It is effort, and a little higher than claimed |
| "About 35% escalated" | Sponsor | 31.8<!--n:baseline.escalation.pct-->% | Fits, within the sampling range |
| "About 6% open after T+2" | Sponsor | 8.9<!--n:baseline.late.pct-->% | Fits, but only 26<!--n:baseline.late.count--> tickets, so the range is wide |
| "Gathering takes 15 of the 22 minutes", which is 68% | Ops lead | 51.0<!--n:baseline.effort.gathering_pct-->% | Lower than claimed |
| "Finding the right SOP is half the job" | Ops lead | 3.7<!--n:baseline.effort.steps.read_sop--> of 24.1<!--n:baseline.effort.mean--> minutes | Not supported. Looking up records takes longer |
| "SSI and allocation are more than half" | Ops lead | 53.1<!--n:value.pilot.share_pct-->% of breaks | Supported. The brief's shares add up to 48% |
| "A third of escalations are doubt about the SOP" | Ops lead | 29.5<!--n:baseline.escalation.reasons_pct.sop_uncertainty-->% | Close |

## Where the three people disagree

| Tension | Between | What we do about it |
|---|---|---|
| "Fully automated" and "nothing leaves unread" | Sponsor, ops lead and compliance | Draft and approve. Full automation is out of scope |
| Speed and calling back on SSI changes | Sponsor and compliance | SSI changes stay on their own, slower path (SOP-03) |
| Fear of job cuts | Ops lead | Describe the gain as time to decide and room for growth |

## Still unknown

| No. | Question | Who can answer |
|---|---|---|
| U1 | What counts as a routine break? | Ops lead |
| U3 | What does an analyst minute cost, fully loaded? | Finance |
| U4 | What do late settlements cost in penalties and funding? | Finance |
| U5 | When is the Settlement Core cut-off, and when does the response arrive? | Core system owner |
| U6 | How is SSI data classified, and may it leave India? | Information security |
| U8 | What is the pilot budget? | Sponsor |

U2 (effort or elapsed time) and U7 (reasons for escalation) now have an answer in our generated data.
