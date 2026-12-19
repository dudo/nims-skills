---
name: coordinate-incident
description: Coordinate an incident exercise or advisory workflow using NIMS concepts, ICS functions, evidence, objectives, resource accountability, and authorized human decisions. Use for a new or evolving incident, including software incidents.
---

# Coordinate an incident

Read [operating model](../../../docs/operating-model.md), [domain model](../../../docs/domain.md), and [NIMS coverage](../../../docs/nims-coverage.md).

## Inputs

Incident scope, mode, responsible organization, available reports, and known authority.

## Procedure

1. Identify the mode. Use exercise mode if the mode is unknown.
2. Use `establish-command` to identify command and its authority.
3. Use `record-report` for each new source report.
4. Use `maintain-situation` to update the operational picture.
5. Use `plan-response` when the objectives or conditions change.
6. Use `manage-resources` to reconcile resources and prepare assignments.
7. Use `communicate-status` to prepare a situation report.
8. Use `coordinate-support` if another organization must provide support.
9. Use `transfer-command` or `close-incident` when the authorized human requests that step.

Revisit a step when new evidence changes the result. Do not require every skill for every incident.

## Output

Return the current situation, unresolved risks, approved objectives, resource status, recommendations, and the next required decision. Include evidence identifiers and verification status.

## Gate

Do not execute a recommendation. Ask for the applicable authorization. Do not treat a skill invocation as authority.
