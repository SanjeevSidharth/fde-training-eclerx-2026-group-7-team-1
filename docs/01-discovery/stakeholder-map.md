# Stakeholder map (increment 1.1)

All roles are fictional. Concerns come from the client brief and the [interview notes](interview-notes.md).

| Stakeholder | What they care about | Stance | Influence | Interest |
|---|---|---|---|---|
| Head of Settlement Operations (sponsor) | Fewer late settlements, lower cost, no new risk | **Champion**, wants full automation | High | High |
| Compliance officer | Second approval on every message, audit trail | **Gatekeeper** | High | High |
| Information security | Data class, access, instructions hidden in emails | **Sceptic** | High | Medium |
| Enterprise architect | Approved platforms, how systems connect | Neutral | High | Medium |
| Settlement Core owner | Nothing enters the core without control | Protective | High | Medium |
| Finance partner | Real cost of time, penalties and funding | Neutral | Medium | Low |
| Ops team lead | Analysts stay in control, message quality | Cautious | Medium | High |
| Senior analyst (SOP expert) | Correct SOPs, fewer interruptions | Curious | Low | High |
| Internal audit | Evidence that controls ran | Neutral | Medium | Low |
| Counterparty operations (outside) | Clear, correct, polite messages | Not in the room | Low | Medium |

Easily forgotten: **counterparty operations**. They never attend a meeting, but they read what we send.

## Influence and interest grid

| | Low or medium interest | High interest |
|---|---|---|
| **High influence** | *Keep satisfied:* information security, enterprise architect, Settlement Core owner | *Work closely:* sponsor, compliance |
| **Low or medium influence** | *Keep informed when needed:* finance, internal audit, counterparties | *Keep involved:* ops team lead, senior analyst |

## Interview plan

| Person | What we most need to learn | First question | Status |
|---|---|---|---|
| Sponsor | What "full automation" means | What does a normal Tuesday look like if this works? | Synthetic interview done |
| Ops team lead | Where the minutes go | Walk me through the last break you chased | Synthetic interview done |
| Compliance officer | What must never happen | Tell me about the last break that reached you | Synthetic interview done |
| Information security | What they need to see to approve | Which data may never leave the approved region? | Not done |
| Settlement Core owner | Cut-off and response times | What happens when a wrong line is in the file? | Not done |
| Finance partner | Cost per minute, cost of a late settlement | What does one late settlement cost today? | Not done |
| Enterprise architect | Approved services | Which AWS services are already approved? | Not done |
| Senior analyst | Which SOPs are wrong or conflict | Which SOP do people misread most? | Not done |
| Internal audit | What evidence they sample | What did you ask for in the last audit? | Not done |
