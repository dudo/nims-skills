Feature: Maintain an accountable incident situation

  The framework records evidence and decisions separately.
  A synthetic human actor has command authority in the exercise.
  The replay validates recorded assertions only.

  Scenario: Record a possible relationship
    Given the incident contains reports R1 and R2
    When the agent proposes a relationship between R1 and R2
    Then the relationship status is proposed

  Scenario: Verify a relationship
    Given the incident contains a proposed relationship between R1 and R2
    When command verifies the relationship with reports R1 and R2
    Then the relationship status is verified

  Scenario: Reject an unauthorized decision
    Given commander C1 has recorded command authority
    When an agent approves an objective
    Then the replay rejects the event

  Scenario: Reject a conflicting assignment
    Given resource V1 has an active assignment
    When command orders a second assignment for V1
    Then the replay rejects the event

  Scenario: Reject an assignment without an approved plan
    Given resource V1 is available
    When command orders an assignment without an approved plan
    Then the replay rejects the event

  Scenario: Preserve an unknown location
    Given a report has an unknown location
    When the agent records the report
    Then the situation identifies the unknown location

  Scenario: Reject closure with unreconciled resources
    Given resource V1 is checked in
    When command closes the incident before resource V1 checks out
    Then the replay rejects the event

  Scenario: Transfer recorded authority
    Given no active assignment reports to commander C1
    When C1 records a transfer with the required exercise assertions
    Then the recorded command is the incoming commander
    And the previous commander cannot approve an objective
