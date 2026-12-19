# NIMS skills

Composable agent skills for incident management based on the National Incident Management System (NIMS) and the Incident Command System (ICS).

**Status:** Initial prototype for study, tabletop exercises, and workflow evaluation. Not FEMA training, certification, an official NIMS implementation, or an operational dispatch system.

The revised [discovery charter](DISCOVERY.md) proposes domain-independent coordination for humans and agents. The existing skills and replay tool demonstrate human-led exercises. They do not yet implement all proposed coordination modes.

## Objective

Help people maintain a common operating picture during an incident. Reduce the work necessary to coordinate a response without reducing safety, accountability, or human control.

Use the same coordination concepts for emergency management and software incident response. Preserve the differences in authority, hazards, and qualifications.

## Framework

NIMS covers three components. ICS is one structure in the command-and-coordination component.

| Component | Skills |
| --- | --- |
| Resource Management | [Manage resources](.agents/skills/manage-resources/SKILL.md) |
| Command and Coordination | [Establish command](.agents/skills/establish-command/SKILL.md), [Plan response](.agents/skills/plan-response/SKILL.md), [Transfer command](.agents/skills/transfer-command/SKILL.md), [Coordinate support](.agents/skills/coordinate-support/SKILL.md), [Close incident](.agents/skills/close-incident/SKILL.md) |
| Communications and Information Management | [Record report](.agents/skills/record-report/SKILL.md), [Maintain situation](.agents/skills/maintain-situation/SKILL.md), [Communicate status](.agents/skills/communicate-status/SKILL.md) |
| Cross-cutting | [Coordinate incident](.agents/skills/coordinate-incident/SKILL.md), [Write technical English](.agents/skills/write-technical-english/SKILL.md), [Run tabletop exercise](.agents/skills/run-tabletop-exercise/SKILL.md) |

The skills are composable. Use only the skills that the incident needs. In the current prototype, the agent supports human command. It does not act as the Incident Commander.

## Start

1. Open this repository in an agent runtime that supports project skills.
2. Read [AGENTS.md](AGENTS.md) and [the operating model](docs/operating-model.md).
3. Ask the agent to use the `run-tabletop-exercise` skill.
4. Use the [neighborhood earthquake exercise](examples/earthquake.md) or the [software incident exercise](examples/software.md).
5. Make the decisions in the exercise. Ask the agent to record the evidence.

Each skill uses the Agent Skills `SKILL.md` format. The canonical files are in `.agents/skills/`. Other runtimes can load those files explicitly if they do not discover this directory.

## Execute the example

Requires Python 3.10 or later. No third-party packages.

```sh
python3 -m unittest discover -s tests -v
python3 tools/check_repo.py
python3 tools/replay.py examples/earthquake.jsonl
```

The replay tool validates a small, synthetic event log and produces a situation snapshot. It rejects selected invalid transitions. It does not authenticate decision makers, dispatch resources, or enforce permissions in an external system.

The [behavior specifications](specs/incident.feature) describe expected results in Gherkin. The Python tests verify part of those specifications. The repository does not include a Gherkin runner.

## Design

- Keep the operational graph separate from the authority graph.
- Retain source reports. Record corrections as new information.
- Identify unknown, disputed, and inferred information.
- Separate recommendations from decisions.
- Record measurable objectives, assignments, and results.
- Use established terminology and an [STE-inspired writing profile](docs/language.md).
- Trust the agent's method. Verify the result. Enforce the authority boundary.

See the [discovery charter](DISCOVERY.md), [domain model](docs/domain.md), [NIMS coverage](docs/nims-coverage.md), and [source register](docs/sources.md).

The repository does not claim full NIMS implementation or ASD-STE100 compliance. Review the applicable doctrine, local plans, and policies before operational use. The exercises use fictional information.

## License

A license has not been selected. Public visibility does not grant permission to reuse copyrighted repository content. Select a license before distribution or external contributions.
