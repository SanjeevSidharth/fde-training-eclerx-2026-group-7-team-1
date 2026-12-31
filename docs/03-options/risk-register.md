# Risk register, first version

L is likelihood and I is impact: low, medium or high.

| No. | Risk | L | I | Evidence so far | Control | Owner | Status |
|---|---|---|---|---|---|---|---|
| R1 | A message goes out without approval | L | H | Not built | Approval step in code. Audit check on every run | Platform | Open |
| R2 | An email changes an SSI | M | H | Fake change requests are in our emails | SOP-03 stays manual. The tool cannot change an SSI | Trust and Eval | Open |
| R3 | Text in an email steers the model | M | H | 7<!--n:rules.emails.with_planted_instruction--> of 120<!--n:rules.emails.total--> emails carry a planted instruction. A pattern check missed 1<!--n:rules.emails.missed_by_pattern--> | Emails are out of the first pilot. No tool can act | Trust and Eval | Open |
| R4 | Account numbers reach a log | M | H | 18<!--n:rules.emails.with_account_number--> emails contain one. The first draft test showed full numbers | Compare in code, send only "same" or "different". Scan logs | Platform | Open |
| R5 | Data leaves the approved region | M | H | Our tests used a United States profile | Use an India profile if required | Architect | Open |
| R6 | Two SOPs disagree and the tool picks one | H | M | SOP-04 and SOP-05 | Show both. The SOP owner fixes the text | Client Lead | Open |
| R7 | Rules give a wrong type with confidence | M | M | Right in 96.5<!--n:rules.combined.right_when_answered_pct-->% of the cases they answer | The analyst sees the fields compared | AI Builder | Open |
| R8 | People approve without reading | M | H | Not tested | Watch how often drafts are changed. Near zero is a warning | Ops team lead | Open |
| R9 | Generated data hides real problems | H | H | We wrote both tickets and rules | Repeat on real tickets before any promise | AI Builder | Open |
| R10 | Freed time is not used | M | M | Net value falls to ₹13.8<!--n:value.sensitivity_B.5.net_inr_m--> million if only 30% is used | Agree the use with the sponsor first | Client Lead | Open |
| R11 | Running cost grows | L | L | About $663<!--n:cost.options.B.total_usd_per_month--> a month | Budget alarm, tags, output limits | Platform | Open |
