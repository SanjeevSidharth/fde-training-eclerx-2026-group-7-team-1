# Systems and data sensitivity (increment 1.3)

| System | Holds | Access | API or batch | Owner | Sensitivity |
|---|---|---|---|---|---|
| Trade capture | Booked trades | Read-only lookup | API | Not named by the client | Internal |
| SSI database | Where each counterparty wants cash and securities delivered | Read-only lookup | API | Not named by the client | **Confidential** |
| Confirmation platform | Confirmations, PDFs, emails | Files in S3 | Files | Not named by the client | Internal, may hold personal data |
| Ops wiki | SOPs and guides | Documents in S3 | Files | Not named by the client. The senior analyst knows the content | Internal |
| Shared mailbox | Emails with counterparties | Not known yet | Not known yet | Ops team | **Confidential**, and untrusted: anyone can write in |
| Ticket system | Breaks, times, escalations | Export | Files | Not named by the client | Internal |
| Settlement Core (legacy) | Final instructions | File in, response file out | **Batch, once a day. No API** | Settlement Core owner | **Confidential** |

## Which data goes where

| Data | In our repo | May go to the model? | May go to logs? | Control |
|---|---|---|---|---|
| Ticket text | Synthetic | Yes | Yes, after masking | Mask account numbers |
| Trade fields | Synthetic | Yes, needed fields only | Reference only | Send fields, not whole rows |
| Account numbers | Synthetic, format `000-TEST-…` | **No.** Send "same" or "different" | **No** | Compare in code. `scripts/bedrock_eval.py` already does this |
| SOP text | Synthetic | Yes | Yes | Version and owner on each SOP |
| Inbound emails | Synthetic | **Not in the pilot** | No | 7<!--n:rules.emails.with_planted_instruction--> of 120<!--n:rules.emails.total--> carry a planted instruction |

Region: the measured calls used a United States profile. Information security has not said yet whether SSI data may
leave India (U6). Until then, plan for a model profile that stays in India.
