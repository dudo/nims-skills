# Exercise: Neighborhood earthquake

Mode: Exercise. All data is fictional. No real persons, addresses, or emergency resources are represented.

## Initial situation

A neighborhood response organization receives ten reports after an earthquake. Communications are intermittent. The participant is a block coordinator. A designated neighborhood commander has simulated authority over the exercise.

Available personnel: one situation tracker, two welfare-check volunteers, and one communications volunteer. The facilitator establishes their fictional capabilities. Do not presume medical or rescue qualifications.

## Initial reports

| ID | Location | Report |
| --- | --- | --- |
| R1 | Area A, site 1 | A resident reports fallen masonry. |
| R2 | Area A, site 1 | Another resident reports a damaged chimney. |
| R3 | Area A, site 2 | A resident requests a welfare check. |
| R4 | Area B, site 1 | A resident reports a possible gas odor. |
| R5 | Area B, site 2 | A resident reports fallen wires. |
| R6 | Area C, site 1 | A resident reports an unavailable household. |
| R7 | Unknown | A resident requests assistance. |
| R8 | Area C, site 2 | A resident reports loss of water service. |
| R9 | Area A, site 1 | A resident says the home appears intact. |
| R10 | Area C, site 3 | A resident reports a blocked access path. |

The reports are not verified. Do not use the reports to declare any location safe.

## Facilitation sequence

1. Ask the participant to normalize the reports. Ask which information is missing.
2. Ask the participant to propose relationships. Require evidence identifiers and uncertainty.
3. Ask the participant how to improve communications and span of control.
4. Ask the participant to propose one measurable objective within the authorized scope.
5. Present a competing resource request. Ask for a decision and its authority.
6. Ask the participant to prepare a situation report and identify what command must decide.

Use one question at a time. Do not reveal later events until the participant responds. Do not direct volunteers to approach hazards.

## Sample replay

The file `earthquake.jsonl` contains a completed fictional slice of this exercise. It demonstrates ten intake reports, proposed relationships, one verified association, an approved plan, and an assignment. It does not represent the participant's decisions or the full scenario.

Run `python3 tools/replay.py examples/earthquake.jsonl`.
