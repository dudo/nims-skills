# Operating model

## Select a mode

- Exercise: use fictional data and simulated authority. Do not transmit messages or dispatch resources.
- Advisory: analyze supplied real incident information. Prepare drafts and recommendations only.
- Operational integration: not implemented. Require local policy, authenticated human authority, access controls, and independent safety review before you design the integration.

Do not silently change the mode.

## Workflow

1. Establish the scope and the responsible authority.
2. Record the source reports.
3. Maintain the situation picture.
4. Prepare objectives and an action plan for approval.
5. Prepare resource assignments. Check qualifications, availability, and authorization.
6. Communicate the approved plan and confirm receipt.
7. Compare observed results with objectives. Repeat steps 2 through 6 as necessary.
8. Prepare a briefing for a transfer of command when necessary.
9. Reconcile resources and prepare closure for authorization.

A small incident can use a verbal plan. The workflow is iterative, not a mandatory sequence of forms. Use the necessary ICS functions only.

## Gates

| Transition | Required evidence |
| --- | --- |
| Proposed relationship to verified relationship | Source report identifiers and confirmation by an authorized reviewer |
| Proposed objective to approved objective | Authorized command decision |
| Proposed plan to approved plan | Authorized command decision and referenced objectives |
| Proposed resource assignment to ordered assignment | Authority, current qualification, availability, objective, and supervisor |
| Transfer of command | Applicable authority, briefing, effective time, and notification |
| Closure | Authorized decision, resource reconciliation, unresolved items transferred or recorded |

In this prototype the gates are instructions and selected event-log checks. The replay tool verifies logged assertions only. It does not independently verify credentials, authorization, evidence, or qualifications.

## Situation picture

Maintain three independent projections from the records:

- Geographic: locations, areas, and last reported positions.
- Relationship: observed associations, dependency hypotheses, objectives, assignments, and reporting relationships.
- Temporal: report time, observation time, decision time, and status.

Display the time and source of each report. A common picture is not a guarantee of correctness. Retain contradictions. Identify stale data and missing information.

## Agent recommendations

Identify conflicting resource assignments, incomplete reports, stale status, possible duplicates, and unresolved dependencies. Include source identifiers, uncertainty, and the requested human decision. Do not treat a similarity score as proof of causation.

## Communication

Use the applicable communications plan. Use plain language and established names. Record message delivery separately from acknowledgement. Restrict information according to local policy. Do not send a message merely because the agent drafted it.
