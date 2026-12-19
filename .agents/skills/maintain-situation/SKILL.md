---
name: maintain-situation
description: Maintain the current incident situation from reports, evidence, and status changes. Use for live operational graphs, possible dependencies, contradictions, stale reports, geographic views, and timeline reconstruction.
---

# Maintain the situation

Read [domain model](../../../docs/domain.md) and [operating model](../../../docs/operating-model.md).

## Inputs

Source reports, incidents, resources, objectives, assignments, approved decisions, and prior situation records.

## Procedure

1. Identify the incident or incidents that the reports describe.
2. Link the reports to their possible locations and conditions.
3. Identify the incident facilities and the locations that command establishes.
4. Propose typed relationships. Include the evidence identifiers and the reason.
5. Mark inferred relationships as hypotheses.
6. Ask an authorized reviewer to verify material relationships.
7. Retain contradictory reports until evidence resolves them.
8. Identify stale updates, unaccounted personnel, and missing information.
9. Produce geographic, relationship, and temporal views as applicable.

Keep the operational relationships separate from reporting relationships and authority. Show the last known location with its observation time. Do not represent it as a current position without evidence.

## Output

Return a time-bound situation snapshot, observations, disputed claims, proposed relationships, verified relationships, and unresolved questions. Include the next decision that requires attention.

## Gate

Do not treat a possible shared cause as a confirmed cause. Do not mark a hazard safe on the basis of an agent inference. Do not expose protected locations or personal information.
