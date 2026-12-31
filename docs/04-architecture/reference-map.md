# Reference map for option B

```mermaid
flowchart LR
  U[Analyst screen] --> G[API Gateway]
  E[EventBridge: morning run] --> Q[SQS queue and dead-letter queue]
  G --> S
  Q --> S[Step Functions]
  S --> L[Lambda: compare records]
  L --> T[(Trade and SSI lookups, read-only)]
  S --> K[Bedrock Knowledge Base: SOPs in S3]
  S --> M[Bedrock model: explain and draft]
  S --> P{{Wait for a person to approve}}
  P --> O[Approved message goes to the desk to send]
  S --> D[(Audit record in S3)]
```

| Part | Service | Why this one | Person approves here? |
|---|---|---|---|
| Front door | API Gateway | One address, with sign-in and limits | |
| Code that runs | Lambda | Short, single tasks such as comparing two records | |
| Ordered steps | Step Functions, standard type | Every step and retry is recorded | |
| Approval | Step Functions waiting for a task token | The run stops until a person answers | **Yes** |
| SOP answers | Bedrock Knowledge Base | Returns the passage and its source | |
| Explain and draft | Bedrock model through Converse | Language work only | |
| Files | S3 | SOPs in, audit records out, private and encrypted | |
| Waiting work | SQS with a dead-letter queue | A failed break is kept, not lost | |
| Morning run | EventBridge | Starts at a set time | |
| Permissions | IAM roles | One narrow role for each part, no keys | |

Not in the map: Settlement Core. The pilot does not write to it.

## When something fails

| Failure | What happens |
|---|---|
| The model is slow or down | Retry twice, then the analyst works by hand |
| The model's reply breaks the contract | One retry with the error, then a person |
| No SOP passage is found | Say so. Do not answer without a source |
| Nobody approves in time | The draft expires and nothing is sent |

## The narrow policy

The course example allowed `bedrock:*` on everything. [iam-policy.json](iam-policy.json) allows two things only:

1. Call **one** model. A `us.` profile can run in several US regions, so the policy names the profile and the model in
   each of them. Check the region list for your profile in the Bedrock console before use.
2. Read files in **one** S3 folder, `sops/`.

`123456789012` is the example account number from the AWS documentation. A test in this repo checks
that the policy has no wildcards. It has not been run in AWS Access Analyzer.
