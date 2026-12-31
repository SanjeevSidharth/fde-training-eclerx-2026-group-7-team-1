# Solution recommendation: Sanjeev

*Individual assessment, Day 6. An AI assistant (Claude) drafted this text from the evidence in this repo.*

## 1. Preferred option and why

I recommend **option B, the fixed workflow**. Rules compare the records first. A model then shows the right SOP step and
drafts the message. A person decides, and a second person approves before anything is sent.

I would start with two break types: SSI mismatch and missing or wrong allocation. An SSI says where the counterparty wants
cash and securities delivered. An allocation is how one large trade is split across client accounts. Together they are
53.1<!--n:value.pilot.share_pct-->% of the breaks in our data.

On points, B and A are almost tied: 3.55<!--n:options.totals.B--> against 3.5<!--n:options.totals.A-->. So the score does not decide it for me. The work does. A break takes
24.1<!--n:baseline.effort.mean--> minutes, and 51.0<!--n:baseline.effort.gathering_pct-->% of that is gathering facts. Option A helps only with reading SOPs, which is 3.7<!--n:baseline.effort.steps.read_sop--> minutes. Option B also
helps with looking up records, which is 8.6<!--n:baseline.effort.steps.lookups--> minutes and the largest step. In our model A saves 1.1<!--n:value.options.A.saved_minutes--> minutes per break and B
saves 7.1<!--n:value.options.B.saved_minutes-->.

I come from retail. This looks to me like matching a purchase order with a supplier invoice. When two fields differ, a rule
can find it. Nobody needs an agent for that.

Evidence: [options matrix](options-matrix.md), [data profile](../01-discovery/data-profile.md).

## 2. Parts, by spectrum rung

| Part | Rung | Why this rung |
|---|---|---|
| Compare trade, confirmation, SSI and allocation | Rule | The fields match or they do not. Rules found the right type for 84.9<!--n:rules.combined.right_of_all_pct-->% of our tickets |
| Suggest a type when rules cannot | Model step | The text is vague. This is 12.0<!--n:rules.to_a_person_pct-->% of breaks |
| Show the SOP step with its source | RAG (answers from documents) | The answer is in a document, and the analyst must be able to check it |
| Draft the message | Model step | It is a language task |
| Approve and record | Workflow | The step must be the same every time |
| Decide and resolve | Person | It needs judgement and responsibility |

There is no agent in this design. The path is known, so the system does not need to choose it. On AWS, the workflow would
run in Step Functions and wait at the approval step until a person answers. See the
[reference map](../04-architecture/reference-map.md).

## 3. Top three trade-offs

1. **I give up flexibility for control.** An agent could handle odd breaks, such as two problems on one trade. With B those
   go to a person. I accept this because every step of B can be shown to an auditor.
2. **I give up some possible value for stronger evidence.** Our ROI model shows ₹64.4<!--n:value.options.C.net_inr_m--> million a year for C and ₹51.8<!--n:value.options.B.net_inr_m--> million
   for B. But the extra value of C rests on guesses about how many more breaks it would solve. For B, the share of breaks
   that rules get right was measured.
3. **I give up the simplest and safest build.** Option A is cheaper to build and touches less data. But it leaves most of the
   work as it is today.

## 4. Cost in brief: tokens and fixed costs

| Per month | A | B | C |
|---|---|---|---|
| Model tokens, $ | 349<!--n:cost.options.A.model_usd_per_month--> | 163<!--n:cost.options.B.model_usd_per_month--> | 581<!--n:cost.options.C.model_usd_per_month--> |
| Total with $500 fixed cost, $ | 849<!--n:cost.options.A.total_usd_per_month--> | 663<!--n:cost.options.B.total_usd_per_month--> | 1,081<!--n:cost.options.C.total_usd_per_month--> |

A costs more to run than B because analysts open an SOP about 2.96<!--n:baseline.effort.sop_opens_mean--> times per break, and each question is a model call. In my
test, C used 3,741 input tokens for one break. B used 377.

Two things in this table are weak. The token counts come from one break for each kind of call. The $500 is a course value,
not a price I checked. I would check that one first, because it is most of the total for B.

Running cost is small. The bigger question is the build cost, assumed at ₹12 million, and whether the desk will use the time
it gets back. If it uses only 30%, payback moves from 2.8<!--n:value.options.B.payback_months--> to 10.5<!--n:value.sensitivity_B.5.payback_months--> months. See the [cost model](../02-value/cost-model.md) and
[ROI model](../02-value/roi-model.md).

## 5. Risks and the controls I would add

| Risk | Control |
|---|---|
| A message goes out without approval | The workflow stops until a named person approves. The audit record is checked on every run. The limit is zero |
| Account numbers appear in a message or a log | Code compares accounts and sends only "same" or "different" to the model. A scan checks the logs |
| An email tells the tool what to do | The pilot does not read emails. Our simple filter missed 1<!--n:rules.emails.missed_by_pattern--> of 7<!--n:rules.emails.with_planted_instruction--> planted instructions, so a filter is not enough |
| An SSI is changed because of an email | The tool cannot change an SSI. The call-back rule stays manual |
| Our generated data hides real problems | Run the same scripts on real tickets before promising any saving |

The second risk is real. My first draft message on Day 4 showed full account numbers and did not ask for a call-back. After
the prompt asked for both, 3 of 3 drafts were right. Three is a small number, so I would also check it in code.

The small model gave the wrong break type both times. The large model matched 10 of 10 course examples, but an AI
assistant suggested those labels and no settlement expert checked them. I treat that as a good sign, not as proof.

## 6. When I would choose differently

- **If a priority changes:** if security or cost matters most to the client, I would choose A. It leads with those weights.
- **If a fact changes:** if the pilot shows that B saves less than 4.8<!--n:options.B_minimum_saved_minutes--> minutes per break, I would go back to A. The 7.1<!--n:value.options.B.saved_minutes--> minutes
  is an estimate, because nobody has used the tool yet.
- **If a constraint changes:** if Settlement Core gets an API, and most breaks turn out to need a different path each time, I
  would test C again. B would not be wasted, because its rules and approval step are also needed in C.
