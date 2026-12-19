# Example event contract

This contract covers the executable exercise only. It is not an official ICS form or a production authorization system.

Each JSON Lines record includes:

- `id`: unique event identifier
- `type`: event type
- `time`: ISO 8601 record time with UTC offset
- `incident`: incident identifier
- `actor`: synthetic actor identifier
- `data`: event-specific fields

The replay accepts one fictional incident. It requires events in nondecreasing record-time order. It retains source reports and proposed relationships. It validates the listed assertions, not their real-world truth.

| Event type | Required data | Exercise actor |
| --- | --- | --- |
| incident-opened | mode (`exercise`), command | facilitator |
| report-received | source, observation_time (offset or `unknown`), location, condition, original | any recorded actor |
| relationship-proposed | from_report, to_report, relation, reason | any recorded actor |
| relationship-verified | proposal, evidence (report IDs) | command |
| objective-approved | objective, result, measure | command |
| plan-approved | plan, objectives (objective event IDs), period | command |
| resource-registered | resource, capabilities, qualification_evidence | command |
| resource-checked-in | resource | command or resource |
| assignment-ordered | resource, objective, plan, capability, supervisor | command |
| assignment-completed | assignment | command or assigned resource |
| resource-checked-out | resource | command or resource |
| command-transferred | incoming, briefing, incoming_confirmed, notified | command |
| incident-closed | disposition | command |

The event identifier is the identifier of a report, objective, plan, proposed relationship, or assignment when the event creates that record. The resource identifier is separate because it identifies a resource across events.

A relationship verification refers to a proposal and one or more received reports. A verified relationship is still a human exercise assertion. A report may subsequently contradict it. The validator does not automatically infer a causal link.

The prototype checks command actor, qualification assertions, active supervisor, availability, approved objectives, and plan association. It does not implement identity authentication, real-time operational period enforcement, amendments, external dispatch, or full incident closure criteria.

The snapshot includes unknown locations, unverified relationships, available and assigned resources, and incident state. Further hazard assessment, stale-report detection, cross-incident links, and geographic projection require additional implementations.
