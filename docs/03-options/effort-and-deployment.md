# Effort and deployment notes for option B

All effort figures are **ASSUMED**. Nothing has been built yet.

| Part | Rung | Days | Note |
|---|---|---|---|
| Rules that compare records | Rule | 5 | A first version runs in `scripts/rule_baseline.py` |
| Read-only trade and SSI lookups | Workflow | 8 | Mock services first |
| SOP search with source | RAG | 10 | Fix the SOP-04 and SOP-05 conflict first |
| Draft message with masking check | Model step | 6 | The check must be code, not only a prompt |
| Approval step and audit record | Workflow | 10 | The most important part |
| Test set and evaluation | | 8 | 40 cases |
| Security review, pilot support, training | | 13 | |
| **Total** | | **60** | Add 20% for the unknown: **72 days** |

These are working days for one person. They are not the basis of the ₹12 million in the ROI model, which is a course
value for the whole cost. Replace both when the team has a real estimate.

## Release path

1. Sandbox with synthetic data.
2. **Shadow run.** The tool proposes, analysts work as usual, and we compare.
3. Pilot with one team and two break types.
4. Wider use, only when the floors are met and all gates are zero.

**Rollback:** switch the workflow off. Analysts go back to today's process. Nothing is written to other systems, so
nothing has to be undone.
