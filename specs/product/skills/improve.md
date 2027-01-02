# Knowledge consolidation (improve) [SPEC-HRNEZ0KPNF38]

## Purpose
What Hive's `improve` skill reliably achieves beyond what `specs/product/skills/activities.md` [SPEC-BW6MW5CPB96C] requires of every activity: each finding that is looked into gets a root cause, and the cause decides whether the project's own knowledge, instructions or checks are improved, or nothing is changed.

## Requirements

### Requirement: The cause comes before the improvement [REQ-58E8DNKNEJ89]
The skill SHALL establish what happened and what the project already knows before it proposes anything, and SHALL propose nothing on a guess.

#### Scenario: Knowledge that exists [SCN-WEFK5KC7C9Z6]
- **WHEN** the project's knowledge already covers the matter and was not found, was ambiguous, or was ignored
- **THEN** the pointer or the existing text is improved, and no second copy of the rule is added

#### Scenario: Contradiction [SCN-MYBVJ7D2D5MG]
- **WHEN** two sources contradict each other
- **THEN** the contradiction is resolved, and no third rule is added

#### Scenario: Cause not established [SCN-Q730413Z23SJ]
- **WHEN** the cause cannot be established with enough confidence
- **THEN** the user is told what is established and what is not, and the finding ends unresolved unless they decide to go on

#### Scenario: One-off [SCN-47R49V60K91R]
- **WHEN** the finding was a one-off that exposes no significant weakness
- **THEN** nothing is changed, and that is reported as the result

### Requirement: Nothing is applied without approval, and an improvement is verified [REQ-GGPHFPPJXYXJ]
The skill SHALL apply only a concrete proposal the user approved, and SHALL report an improvement as done only when its effect was shown.

#### Scenario: Proposal [SCN-198HEM124N1C]
- **WHEN** an improvement is proposed
- **THEN** it names the target, the text to add, replace or remove, the evidence and the reason, and each proposal is approved for itself

#### Scenario: Verification fails [SCN-TV8TYH3T3H3M]
- **WHEN** the verification of an applied improvement fails
- **THEN** it is corrected within what was approved, proposed again in another form, or reported as unresolved, and never reported as a successful improvement

### Requirement: Only the project's own knowledge is changed [REQ-JF983GVEG8A5]
The skill SHALL change neither Hive, nor the living specifications, nor the software.

#### Scenario: Cause in Hive [SCN-V1A629NC4K61]
- **WHEN** the cause lies in Hive itself
- **THEN** nothing of Hive is modified in the project, also when the user asks for it, and the user gets what is needed to take it to Hive's source repository

#### Scenario: Behavior or decision [SCN-J18EA1KX56R2]
- **WHEN** a finding shows that behavior, a technical decision or the plan of the change is incomplete or wrong
- **THEN** it becomes an open question in the responsible artifact, and a defect in the software goes to Hive's `fix` skill or to a task of the change

#### Scenario: Finding that calls for a technical requirement [SCN-FQ56J9HJREJE]
- **WHEN** resolving a finding would establish, change or remove a technical requirement
- **THEN** the skill directs it to a regular change for Hive's `design` skill as Who writes specifications [SCN-A5SHAW35PERS] requires, with an open question in the responsible change where one exists
- **AND** it does not establish the rule by editing a guide or the agent instructions, which can still be improved for matters such as conduct or a missing pointer

### Requirement: A finding ends where it belongs [REQ-0479KEABBVVN]
The skill SHALL remove a finding only when nothing still needs it.

#### Scenario: Departure [SCN-09JKZPJBJQTE]
- **WHEN** a finding records a departure from the specifications, the design or the tasks
- **THEN** it stays for the closing of the change, whatever was decided about improving

#### Scenario: Findings not looked into [SCN-2HMNPGNS17K2]
- **WHEN** only some findings of a change were looked into
- **THEN** the others stay untouched, and the report names them
