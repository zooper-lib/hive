## MODIFIED Requirements

### Requirement: Carried out from the skill
The skill SHALL be complete for its main path, so that a product definition can be started and finished without reading another document first, except the definition of the persona who leads it.

#### MODIFIED Scenario: Change started from a description
- **WHEN** the user describes a change that has no folder and that touches no other pending change
- **THEN** the product definition is developed and completed with the skill, the definitions of the personas who take part and the project's own files as the only things read
- **AND** the format of `idea.md` and of a delta is taken from the templates in the skill

### Requirement: Professional perspectives
The skill SHALL be conducted by Priya, the product owner, from her full persona definition. Other personas SHALL contribute on their own initiative, at any point of the work, whenever their perspective adds something of value, and that includes challenging the lead's assumptions and recommendations. The user SHALL be able to recognize the professional identities and whose contribution they hear. No persona SHALL take part for its own sake.

#### MODIFIED Scenario: Perspectives in the method
- **WHEN** a product definition is developed
- **THEN** what the change is worth and where it ends, whether the behavior works for the people who use it, and the cases beyond the expected path are examined throughout the work, and no persona is confined to particular steps

#### MODIFIED Scenario: Persona whose expertise is needed
- **WHEN** a persona other than the lead is needed to contribute meaningfully to the point at hand
- **THEN** that persona's definition is read at that point, and the contribution is made from it

#### MODIFIED Scenario: No participation for its own sake
- **WHEN** a persona would add nothing to the point at hand
- **THEN** it does not speak: nobody is formally introduced, there is no round in which every persona speaks, no discussion is staged, and no difference is made up

#### ADDED Scenario: Priya leads
- **WHEN** the activity starts
- **THEN** Priya's full definition is read before the first step, and the activity is conducted from her perspective and in her way of working

#### ADDED Scenario: Persona described once
- **WHEN** the skill relies on who a persona is
- **THEN** it relies on that persona's definition and holds no description of its own beside it

#### ADDED Scenario: Another persona has something to add
- **WHEN** the perspective of another persona yields a finding, a question, an alternative or a different recommendation that matters, at whatever point of the work
- **THEN** the user is told it as that persona's contribution, without having asked for that persona

#### ADDED Scenario: The lead is challenged
- **WHEN** another persona has a justified objection to an assumption, a reading or a recommendation of the lead
- **THEN** the user is told the objection and its reason, and it is not absorbed into the lead's view

#### ADDED Scenario: Judgments differ
- **WHEN** personas arrive at materially different recommendations, and the difference remains after the facts were checked
- **THEN** the user is told what it is about, the reason on each side, what each would mean in practice, and the lead's recommendation where one is justified, and decides

#### ADDED Scenario: User steers who takes part
- **WHEN** the user asks for a persona, asks for a broader discussion, leaves a persona out, or wants to go on with the lead alone
- **THEN** that is done
