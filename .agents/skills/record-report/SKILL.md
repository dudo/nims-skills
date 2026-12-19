---
name: record-report
description: Record and normalize incoming incident reports from radio, chat, monitoring, or other sources. Use for intake, missing data, duplicate reports, corrections, and preservation of evidence.
---

# Record a report

Read [domain model](../../../docs/domain.md) and [language profile](../../../docs/language.md).

## Inputs

Source report, source identifier, report time, and observation time if available.

## Procedure

1. Preserve the source report without changes.
2. Give the report a unique identifier.
3. Record who reports the condition. Record how the source knows the condition.
4. Record the location and its precision.
5. Record the observation time. Record the receipt time separately.
6. Record the condition, hazards, and requested assistance.
7. Identify the information that is missing or contradictory.
8. Ask a specific question if a missing fact affects a decision.
9. Link possible duplicate reports as hypotheses. Do not merge the original records.
10. Record a correction as new evidence.

Do not convert a reported assessment into an established fact. Keep an AI-generated interpretation separate from the source.

## Output

Return a normalized report with identifiers, times, source, location, condition, requested help, verification status, and open questions.

## Gate

Use unknown values when data is unavailable. A receipt acknowledgement does not verify the reported condition. Restrict personal data to authorized recipients.
