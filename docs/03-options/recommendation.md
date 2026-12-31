# Recommendation (increment 1.8)

**Choose option B, the fixed workflow, and prove it in a pilot on SSI and allocation breaks.**

| | A | B | C |
|---|---|---|---|
| Weighted total | 3.5<!--n:options.totals.A--> | **3.55<!--n:options.totals.B-->** | 2.8<!--n:options.totals.C--> |
| Minutes saved per break (from assumed cuts) | 1.1<!--n:value.options.A.saved_minutes--> | **7.1<!--n:value.options.B.saved_minutes-->** | 8.9<!--n:value.options.C.saved_minutes--> |
| Running cost per month, $ | 849<!--n:cost.options.A.total_usd_per_month--> | **663<!--n:cost.options.B.total_usd_per_month-->** | 1,081<!--n:cost.options.C.total_usd_per_month--> |
| First-year cost, ₹ million (build cost assumed) | 7.9<!--n:value.options.A.first_year_cost_inr_m--> | **14.6<!--n:value.options.B.first_year_cost_inr_m-->** | 21.9<!--n:value.options.C.first_year_cost_inr_m--> |

## A and B are almost tied on points

B leads A by only 0.05<!--n:options.gap-->. So the total does not decide it. This does:

- **A does not solve the problem.** It helps with reading SOPs, and that is 3.7<!--n:baseline.effort.steps.read_sop--> of 24.1<!--n:baseline.effort.mean--> minutes. It leaves
  the largest step, looking up records, as it is. A is safe because it does little.
- A would be the right choice if the client cares more about risk or cost than about time.

## Why B

1. **It removes work where the work is.** Gathering facts takes 51.0<!--n:baseline.effort.gathering_pct-->% of the effort (MEASURED).
2. **Rules already do much of it.** They find the right type for 84.9<!--n:rules.combined.right_of_all_pct-->% of breaks (MEASURED on generated tickets).
3. **It can be explained.** The steps are the same every time, and nothing leaves without approval.

## Why not C now

C shows the highest net value in our model: ₹64.4<!--n:value.options.C.net_inr_m--> million a year against ₹51.8<!--n:value.options.B.net_inr_m--> million for B. But that extra
rests on two guesses: that an agent solves half of the breaks rules cannot, and that it saves more time on each. It also
costs the most and has the largest open security risk. B is the first part of C, so choosing B now does not close the door.

## What is still open

| Risk | How we check |
|---|---|
| The time cuts are assumed | Time 50 breaks a week in the pilot |
| Rules were tested on tickets we made | Run the same script on real tickets |
| Approval step is not built | Sprint 2, increment 2.8 |
| Data may have to stay in India | Ask information security. Price an India profile |

## When we would choose differently

| What changes | Then |
|---|---|
| **A priority.** The client puts security at 45 or cost at 40 out of 100 | Choose **A** |
| **A fact.** The pilot shows B saves less than 20<!--n:options.B_minimum_saved_pct-->%, or 4.8<!--n:options.B_minimum_saved_minutes--> minutes, per break | Choose **A**. It then leads on points |
| **A constraint.** Settlement Core gets an API, and most breaks turn out to need several systems and a changing path | Test **C** again |

## Three-minute pitch

1. **Answer.** Start with a fixed workflow that gathers facts and drafts messages, with a person approving.
2. **Why.** Half of the effort is gathering. Rules handle most of that. It is easy to audit.
3. **Evidence.** 24.1<!--n:baseline.effort.mean--> minutes per break today. Rules are right on 84.9<!--n:rules.combined.right_of_all_pct-->%. We estimate 7.1<!--n:value.options.B.saved_minutes--> minutes saved.
4. **Risks.** Time saved is an estimate, and the data is generated. The pilot tests both.
5. **What changes our mind.** Under 4.8<!--n:options.B_minimum_saved_minutes--> minutes saved, we would go back to option A.
