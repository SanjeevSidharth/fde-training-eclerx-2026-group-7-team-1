# Pain points: is it an agent? (increment 1.2)

Rule used: pick the lowest rung that works. Rungs from low to high: rule, RPA (software clicking through screens),
workflow, language model step or RAG (answers from documents, with the source), agent.

## The six break types

| Break type | Share, MEASURED | Found by rules, MEASURED | Lowest rung that works | Why |
|---|---|---|---|---|
| SSI mismatch | 28.0<!--n:baseline.mix.ssi_mismatch.share_pct-->% | 83.7<!--n:rules.found_by_type.ssi_mismatch.found_pct-->% | **Rule**, then a drafted message | Two account fields either match or not |
| Missing or wrong allocation | 25.1<!--n:baseline.mix.missing_allocation.share_pct-->% | 76.6<!--n:rules.found_by_type.missing_allocation.found_pct-->% | **Rule**, then a workflow | Splits must add up to the block. It is arithmetic |
| Price or quantity mismatch | 16.8<!--n:baseline.mix.price_quantity_mismatch.share_pct-->% | 87.5<!--n:rules.found_by_type.price_quantity_mismatch.found_pct-->% | **Rule** | Compare numbers with a tolerance |
| Unmatched confirmation | 10.8<!--n:baseline.mix.unmatched_confirmation.share_pct-->% | 93.5<!--n:rules.found_by_type.unmatched_confirmation.found_pct-->% | **Workflow** | Chase at fixed times, then escalate |
| Insufficient securities | 8.2<!--n:baseline.mix.insufficient_securities.share_pct-->% | 85.0<!--n:rules.found_by_type.insufficient_securities.found_pct-->% | **Rule**, then a person | Position is below quantity. The inventory desk decides on cover |
| Corporate-action impact | 11.1<!--n:baseline.mix.corporate_action.share_pct-->% | 96.7<!--n:rules.found_by_type.corporate_action.found_pct-->% | **RAG** and a person | Dates and entitlement need the right SOP section |

**Rejected as agents: SSI mismatch, allocation, price or quantity mismatch, and insufficient securities.** In each the
steps are known and the input is mostly structured fields. An agent would cost more and be harder to audit.

## Other pain points

| Pain point | Evidence | Rung | Why |
|---|---|---|---|
| Analysts look up the same records every time | 8.6<!--n:baseline.effort.steps.lookups--> minutes per break, the largest step | **Rule / workflow** | Fixed lookups in known systems |
| Finding the right SOP | 3.7<!--n:baseline.effort.steps.read_sop--> minutes per break | **RAG** | Question in words, answer in documents, source needed |
| Two allocation SOPs disagree | SOP-04 and SOP-05 on partial allocation | **Not software** | The SOP owner must fix the text. Until then show both |
| Writing messages | 44.2<!--n:baseline.effort.message_share_pct-->% of breaks need one | **Language model step** | Language in, language out, one step, then approval |
| Vague ticket text | Rules leave 12.0<!--n:rules.to_a_person_pct-->% of breaks unanswered | **Language model step** | Needs reading, not steps of its own |
| Odd breaks with two problems | Few cases, path differs each time | **Agent, maybe later** | The only real candidate. Too small to start with |
| One batch file a day to Settlement Core | No API | **Workflow** | Fixed format and cut-off |
| Waiting for the counterparty | Late tickets waited 24.4<!--n:baseline.waiting.late_median_desk_hours--> desk hours | **Workflow** | Timed chases. No model makes a counterparty faster |
