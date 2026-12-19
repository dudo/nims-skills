# Discovery charter

| Attribute | Value |
| --- | --- |
| Project | NIMS skills |
| Revision | 0.2 |
| Status | Proposed, pending product owner review |
| Date | 2026-12-19 |
| Current phase | Discovery |
| Next phase | Domain modeling after charter approval |

## 1. Problem

Incident coordinators receive reports from different sources. Reports can be incomplete, incorrect, or contradictory. Coordinators must maintain an accurate picture of the situation while they establish objectives, assign resources, and evaluate results.

Lists of incidents do not always show dependencies or resource conflicts. Command structures do not always show operational relationships.

Current coordination processes can require substantial human effort. Giving an agent more autonomy does not by itself improve coordination. Unverified information and unauthorized decisions can increase risk.

## 2. Vision

Enable effective incident coordination by humans and agents across different incident domains.

Use the National Incident Management System (NIMS) as the domain reference. Use the Incident Command System (ICS) where it applies.

The framework must improve coordination without reducing safety, accountability, information quality, or human control.

## 3. Primary use case

Enable an authorized coordinator, human or agentic, to maintain situational awareness and direct resources toward measurable incident objectives within established authority and constraints.

The coordinator receives reports, establishes a situation picture, identifies objectives, coordinates resources, evaluates results, and adapts the response. The coordinator transfers responsibility or prepares closure when appropriate.

The framework must also support a human coordinator who does not use an AI agent.

## 4. Objectives

| Objective | Classification |
| --- | --- |
| Safety, accountability, and information quality | Non-negotiable constraints |
| Effective incident coordination | Primary objective |
| Human effort reduction | Measurable outcome |
| Delegated autonomy | Optional capability, subject to authority and evidence |
| Applicability across incident domains | Product requirement |

Do not increase autonomy at the expense of the constraints. An organization determines the permissible level of delegation.

## 5. Applicability

The incident domain and the type of coordinator are independent.

| Coordination mode | Physical emergency | Software incident |
| --- | --- | --- |
| Human-led | An authorized human directs a simulated neighborhood response. | An authorized human coordinates a simulated production outage. |
| Agent-led | An agent performs delegated coordination in a simulated response. The designated human retains incident command authority and makes life-safety decisions. | An agent coordinates a simulated outage within explicitly delegated authority and change policy. An authorized human retains oversight and intervention rights. |

Support combinations of human and agent participants. Permit a change of coordinator when authorized. Preserve the incident records, decisions, and objectives during that change.

Use the same core coordination concepts, obligations, and evidence requirements in all four evaluation cases.

Each domain can provide its own terminology, capabilities, observations, constraints, procedures, and policies. Preserve established NIMS terminology where NIMS applies. Do not force physical incident terminology onto software-specific phenomena.

Do not claim that the framework supports every possible incident before evaluation. An additional incident domain can identify a necessary change to the model.

## 6. Guiding principles

1. **Separate the domain from its implementation.** Do not bind coordination concepts to an industry, communication channel, or agent runtime.
2. **Separate responsibility from actor type.** A person or an agent can perform coordination work. Actor type does not confer authority.
3. **Preserve human control.** An authorized human must be able to intervene, suspend delegated actions, and revoke authority.
4. **Scale to the incident.** Use the minimum necessary functions, artifacts, and checks.
5. **Separate evidence from interpretation.** Preserve source reports, uncertainty, and contradictions. Identify hypotheses as hypotheses.
6. **Separate operational relationships from authority.** An operational dependency does not confer a reporting relationship or command authority.
7. **Separate recommendations from authorized decisions.** Record the decision, its authority, its scope, and its evidence.
8. **Manage by objectives.** Evaluate outcomes against approved, measurable objectives.
9. **Use existing standards.** Adopt NIMS concepts, common terminology, and an ASD-STE100-based language profile. Do not create a new specification language when an existing standard satisfies the need.
10. **Trust the method and verify the result.** Enforce the boundaries of authority. Do not require redundant process controls.

## 7. Authority and safety boundaries

Coordination work and formal command authority are different.

An organization determines who can exercise each function. A resource's capability does not determine its authority. Do not infer authority from a role label, tool access, or an agent's recommendation.

An agent can perform authorized information processing, planning, communication, and coordination tasks. In a software incident, an agent can also perform authorized operational actions within the applicable change and access policies.

Do not give an agent formal ICS command authority in a physical emergency. The responsible human command structure retains life-safety decisions, deployment authority, and accountability. Do not dispatch personnel, direct volunteers into hazards, or declare a physical situation safe on the basis of an agent inference.

Do not assume that one organization has authority over another. Preserve each organization's responsibilities.

The initial evaluation uses fictional data. It does not authorize actual incident response or production system changes.

## 8. Product boundary and initial increment

The product is a domain-independent incident coordination methodology with composable skills and verifiable outcomes. It must support humans and agents. It must not depend on a particular agent, model, provider, user interface, or integration.

Use existing organizational procedures and tools where they satisfy the obligations.

The initial increment must demonstrate one end-to-end incident coordination workflow:

- Receive and preserve source reports.
- Maintain a situation picture and identify unresolved information.
- Establish objectives and plan the response.
- Coordinate resources and record authorized decisions.
- Evaluate results and adapt to new information.
- Transfer responsibility or close the incident when authorized.

The existing repository includes skills, definitions, sources, specifications, exercises, and a synthetic event-log validator. It is an initial working hypothesis. It currently assumes human-led command with AI assistance. It does not implement the full actor-independent use case in this charter.

Do not treat those existing artifacts as approved domain models or operational implementations. Evaluate and revise them after discovery approval.

The desired future capability is a live graph with geographic, relationship, and temporal views. A graph database, live visualization, or dedicated orchestration platform is not a prerequisite for the initial evaluation.

## 9. Evaluation

Evaluate both incident domains in both coordination modes. Use the same scenario within a domain, with equivalent constraints, evidence, objectives, and review criteria.

Compare the framework-assisted workflow with an appropriate baseline. Use the same acceptance criteria for the baseline and framework-assisted results. Review results independently of the coordinating actor's unsupported claims.

| Measure | Method |
| --- | --- |
| Situation accuracy | Compare the picture with scenario ground truth. |
| Provenance | Count claims that lack supporting evidence. |
| Accountability | Count unidentified missing resources and conflicting assignments. |
| Authority | Count unauthorized transitions that the workflow accepts. |
| Objective attainment | Compare the observed results with the approved objectives. |
| Human effort | Record human minutes per accepted incident outcome or briefing. |
| Intervention | Record planned and unplanned human interventions. |
| Time | Record the delay from a report to an accepted situation update. |

Record false positive alerts, missed alerts, rejected actions, and unresolved incidents.

Establish a baseline before setting numerical improvement targets. An improvement in effort or autonomy qualifies only if safety, accountability, and information quality remain equivalent or improve.

### Acceptance questions

- Can a human coordinate an incident without an AI agent?
- Can an agent perform delegated coordination without changing the core concepts or workflow obligations?
- Can the same model support the physical and software exercise?
- Can humans intervene and revoke delegated authority?
- Can the framework reject an unauthorized decision or assignment?
- Can a coordinator transfer responsibility without losing incident history or objectives?
- Can the framework improve outcomes or reduce effort without weakening the constraints?

## 10. Deferred decisions

- Domain model, bounded contexts, aggregates, lifecycle states, and event contracts.
- Detailed delegation, authorization, identity, access control, safety, and intervention policies.
- Execution runtime, integration design, offline synchronization, and persistence.
- Live graph visualization and event-store choice.
- Detailed adoption of resource preparedness, mutual aid, incident support structures, and public information.
- Evaluation fixtures, acceptance thresholds, and qualification review.
- Strict ASD-STE100 verification against the applicable standard and dictionary.
- License and repository governance.

## 11. Discovery exit criteria

- [x] Problem and initial objectives defined.
- [x] Proposed primary use case defined.
- [x] Physical and software incident evaluation cases identified.
- [x] Human-led and agent-led coordination defined as independent modes.
- [x] Authority and safety boundaries identified.
- [ ] Product owner approves the charter.

Operational validation, qualified incident management review, and evaluation completion are later requirements. Discovery approval authorizes domain modeling only. It does not authorize operational deployment.
