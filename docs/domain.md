# Domain model

## Terms

| Term | Meaning in this framework |
| --- | --- |
| Incident | An occurrence that requires a coordinated response. |
| Situation | The conditions and relationships that affect one or more incidents. |
| Report | A source's communication about an observation or a claim. |
| Observation | A reported measurement, condition, or event. An observation can be incorrect. |
| Evidence | A record that supports or contradicts a claim. |
| Relationship | A typed link between records or entities. |
| Hypothesis | An interpretation that requires verification. |
| Objective | An intended, measurable result for the incident. |
| Operational period | The designated interval for operational activities in an action plan. |
| Assignment | Authorized work for a resource, with a responsible supervisor. |
| Resource | A person, team, equipment item, supply, or facility used for response. |
| Authority | Permission to make a specified decision within a defined scope. |
| Command | The ICS function responsible for directing incident management. |
| Unified Command | An ICS structure for responsible organizations to manage an incident together while retaining their authorities. |
| Division | An ICS organizational element defined by geography. |
| Group | An ICS organizational element defined by function. |
| Situation report | A time-bound account of incident conditions, objectives, resources, and unresolved issues. |
| Recommendation | Proposed action that does not itself authorize work. |

Definitions describe project usage. The [source register](sources.md) identifies official doctrine.

## Graph

Maintain two related graphs.

| Operational graph | Authority graph |
| --- | --- |
| Incident, report, location, hazard, objective, assignment, resource | Organization, position, person, authority grant, reporting relationship |
| report describes incident, resource assigned to objective, incident potentially affects another incident | person occupies position, position reports to supervisor, organization delegates authority |
| Observation and hypothesis can coexist | Effective authority is time-bound and scoped |

An incident can have several reports. A report can describe more than one condition. Do not infer causation from location, timing, or similarity alone. A resource can have different capabilities. A resource must not have incompatible assignments.

## Evidence record

Record the following data when available:

- Unique identifier and source identifier.
- Original text or reference to the original record.
- Observation time and report time.
- Location, including precision when relevant.
- Reported condition, requested help, and possible hazards.
- Verification status and reviewer.
- Corrections, contradictions, and superseding records.

Use `unknown` if data is unavailable. Preserve source text in the applicable protected store. Do not put real incident data in this repository.

## Event contract

The executable example uses JSON Lines. Each event has `id`, `type`, `time` (ISO 8601 with offset), `incident`, `actor`, and `data`. Event IDs are unique. Events are ordered by record time. Observation times can be earlier.

The example uses synthetic actor identifiers. A recorded decision is an exercise assertion, not cryptographic proof of identity.

See [event contract](events.md) for the implemented subset. The rest of the domain is conceptual.
