# Agent instructions

Read this file before you use a skill in this repository.

## Authority

- An agent is an assistant. An agent is not an Incident Commander.
- Use exercise mode by default. Label all exercise artefacts.
- In a real incident, identify the responsible organization and the authorized human before you prepare decisions.
- Do not dispatch personnel, send operational instructions, change systems, transfer command, or declare an emergency safe without the applicable human authorization and runtime permission.
- Never treat this repository as an emergency response plan or as a substitute for qualified personnel.
- If a real person reports an immediate danger, direct the person to emergency services and applicable local procedures. Do not wait for a framework step.

## Method

1. Read [the operating model](docs/operating-model.md).
2. Select the applicable skill in `.agents/skills/`.
3. Use the [domain model](docs/domain.md) and [language profile](docs/language.md).
4. Keep the source report and its context.
5. Identify missing data. Do not change an unknown value into a fact.
6. Prepare recommendations for review. Record only authorized decisions as decisions.
7. Report the evidence that supports each result.

Do not require a full ICS organization for a small incident. Use the necessary functions. Follow local procedures and the defined authority.

Use one term for one concept. Keep established NIMS terms. Do not claim strict STE compliance without a full check.

## Repository changes

Use the behavioral specifications in `specs/`. Add or update a test when you change an executable rule. Use the standard library unless a requirement justifies a dependency.

Run:

- `python3 tools/check_repo.py`
- `python3 -m unittest discover -s tests -v`

Do not commit real addresses, radio logs, personal information, credentials, or incident records to this public repository.
