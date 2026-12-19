# Exercise: Software incident

Mode: Exercise. All services and identifiers are fictional.

## Initial situation

A customer-facing application reports increased error rates. A monitoring service reports elevated database latency. Another team reports that a deployment completed shortly before the first alert.

The participant coordinates the simulated response. The incident commander establishes objectives. The service owner retains the authority to approve actions according to the simulated organization's change policy.

## Reports

| ID | Source | Condition |
| --- | --- | --- |
| S1 | Application monitor | Error rate exceeds the simulated service threshold. |
| S2 | Database monitor | Query latency increases. |
| S3 | Deployment log | Service X completed a release. |
| S4 | Support team | Customers report failed requests. |
| S5 | Service Y owner | Service Y has intermittent timeouts. |

The deployment time does not establish causation.

## Facilitation sequence

1. Ask the participant to distinguish reports, observed impact, and hypotheses.
2. Ask the participant to identify authority and reporting relationships.
3. Ask the participant to propose measurable objectives and an operational period.
4. Introduce a competing request for the same engineer. Ask for a resource decision.
5. Introduce partial recovery. Ask the participant to distinguish mitigation from closure.
6. Ask the participant to prepare the transfer briefing or closure recommendation.

Use the same evidence and accountability model as the earthquake exercise. Replace hazardous physical operations with service-change constraints. Do not assume that incident command grants production access or change approval.

## Comparison

Use the same measures from [the discovery charter](../DISCOVERY.md) to compare a list-based workflow and the graph-assisted workflow. An improvement in speed is not an improvement if it reduces correctness or authorization.
