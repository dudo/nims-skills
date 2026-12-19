# Technical language profile

This project adopts a practical subset of ASD-STE100 Issue 9 principles. It does not reproduce the standard or its dictionary. It does not claim compliance.

## Rules for this repository

- Use the approved domain terms in [domain.md](domain.md).
- Use one term for one meaning. Do not vary terms for style.
- Use active voice for instructions. Identify the actor in a requirement.
- Use one action in each procedural step.
- Prefer short sentences. Target at most 20 words in procedural sentences and 25 in descriptive sentences. Treat these limits as review targets, not proof of compliance.
- Put necessary conditions before the instruction.
- Use a separate sentence for a warning or a result.
- Expand an abbreviation at first use, except established identifiers and data fields.
- Prefer plain language. Keep established NIMS terms and position titles.
- Use explicit units and dates. Include the time zone when it affects meaning.
- Use `unknown` for an unknown value. Do not infer a value to complete a form.
- Reserve `must` for requirements. Use `can` for permission or capability when the meaning is clear.
- Preserve quoted source reports exactly. Write a separate normalized report.

## Examples

| Ambiguous | Preferred |
| --- | --- |
| Send someone over ASAP. | Ask command to assign a qualified resource. |
| The incident is resolved. | Customer impact ended at 14:20 UTC. The incident remains open. |
| They are on it. | Resource R-12 accepted assignment A-7 at 14:22 UTC. |
| The two reports are obviously related. | Reports R-1 and R-2 describe the same location. The relationship is not verified. |
| Close it if everything looks good. | Ask the authorized commander to approve closure after resource reconciliation. |

## Review

Check the meaning before you check the words. Do not replace a recognized technical noun with an imprecise synonym. Check the official STE rules and dictionary before you claim conformity. This review cannot certify STE compliance.
