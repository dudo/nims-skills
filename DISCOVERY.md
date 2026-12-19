# Discovery charter

Status: Proposed. Revision: 0.1.

## Problem

During an incident, reports arrive from different sources. Reports can be incomplete, incorrect, or contradictory. Incident personnel must maintain a shared picture of the situation while they coordinate resources and decisions.

Lists of incidents do not always show dependencies or competing resource requests. Command structures do not always show operational relationships.

## Objective

Reduce human effort to establish and maintain an accurate situation picture. Preserve safety, accountability, and human authority. Measure quality before you increase agent autonomy.

## Initial use case

A neighborhood response coordinator receives simulated earthquake reports. The agent records the reports, proposes relationships, identifies discrepancies, and prepares a situation report. An authorized human establishes objectives and approves assignments.

Repeat the exercise with a software incident. Use the same information and authority concepts. Change domain terms and applicable procedures, not the core model.

## Boundaries

- Use NIMS doctrine as the domain reference. Use ICS when ICS applies.
- Keep the agent independent of runtime and model provider.
- Use a controlled language profile based on ASD-STE100. Preserve standard NIMS terms.
- Do not automate life-safety decisions or direct volunteers into hazards.
- Do not assume that one response organization has authority over another.
- Use the minimum process necessary for the incident's complexity and risk.
- Do not require new infrastructure to evaluate the first workflow.

## Initial deliverable

A repository of composable skills, shared definitions, a source register, behavioral specifications, two exercises, and a small event-log validator. This is a vertical slice for evaluation, not a complete operational framework.

The desired long-term capability is a live graph that supports geographic, relationship, and temporal views. No user interface or graph database is part of this increment.

## Evaluation

Compare the same exercise with a list or paper workflow and with the skills. Keep the scenario and review criteria constant.

| Measure | Method |
| --- | --- |
| Situation accuracy | Compare the final picture with scenario ground truth. |
| Provenance | Count claims that lack supporting report identifiers. |
| Accountability | Count missing personnel and conflicting assignments that the process fails to identify. |
| Authority | Count unauthorized changes that the workflow accepts. |
| Effort | Record human minutes necessary to produce an accepted briefing. |
| Time | Record the delay between a report and an accepted situation update. |

Record false positive alerts and missed alerts. Do not set numerical improvement targets before the baseline. Acceptance requires no reduction in safety or information quality.

## Deferred decisions

- Operational deployment, identity, access control, offline synchronization, and integration design.
- Live graph visualization and event-store choice.
- Full coverage of NIMS resource preparation, mutual aid, incident support structures, and public information.
- Strict STE verification against the applicable standard and dictionary.
- License and repository governance.

## Exit criteria

- [x] Initial problem and prototype objectives defined.
- [x] First use cases defined.
- [ ] Review by a qualified incident management practitioner.
- [ ] Baseline exercise and framework-assisted exercise complete.
- [ ] Product owner accepts the next increment.

This charter proposes the first increment. It does not authorize operational deployment.
