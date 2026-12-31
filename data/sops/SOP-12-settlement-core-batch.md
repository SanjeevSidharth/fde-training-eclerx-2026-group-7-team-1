# SOP-12: Sending instructions to Settlement Core

Version 1.8 · Effective 2025-12-01 · Owner: Settlement Operations · Synthetic document

## 12.1 Purpose and scope

Settlement Core is the legacy system that holds the final settlement instructions. It has no API and no screen for the desk. It takes one batch file a day and returns one response file.

## 12.2 What may go in the file

Only instructions that are complete, checked and approved by a second person. Each line needs the trade reference, the action, the approver and the approval time. A line without an approver is rejected by the desk check before the file is sent.

## 12.3 Preparing the file

The file is prepared from approved tickets only. The preparer may not be the approver. Compare the number of lines and the total quantity with the approved ticket list. Keep a copy of the file as sent.

## 12.4 Cut-off

The file must be in the drop folder before the daily cut-off. The cut-off time is published by the core system owner. Lines that miss it wait for the next day, so work the trades that settle first.

## 12.5 Response file

Read the response file as soon as it arrives. Each line is accepted or rejected with a code. A rejected line reopens the ticket. No response file within two hours of the expected time is an incident for the core system owner.

## 12.6 Corrections

A sent file cannot be recalled. A wrong line is corrected by a new, approved line in the next file. Tell the ops team lead about every wrong line that was accepted.
