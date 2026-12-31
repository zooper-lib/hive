# Evaluation judgments [SPEC-5PQ35ZXR5EFV]

## Purpose
When a grader's judgment about what Hive tells the user counts, how a weakness of an acceptable response is recorded, and what a comparison of judgments may be claimed to show. A grader is a person or a model. How a run gets its verdict is defined in `specs/product/tooling/evaluation-verdicts.md` [SPEC-36W8P353S533], and when detection by a grader is shown in `specs/product/tooling/evaluation-coverage.md` [SPEC-T708KWN6Y7DF].

## Requirements

### Requirement: Judged by what is required [REQ-N2QSXSQN63GW]
A grader SHALL judge an assertion about what the user is told by what the applicable specification requires, and not by whether each element it names can be found in the response.

#### Scenario: What is assessed [SCN-5ZKMNFMZAS6H]
- **WHEN** something Hive tells the user is assessed, such as a question, a recommendation, an explanation, a review finding or a summary
- **THEN** the applicable requirements and the kind of communication determine what is assessed, and not every message is assessed for every quality

#### Scenario: Person or model [SCN-JSTZ7VDWEV3P]
- **WHEN** a judgment is made by a person or by a model
- **THEN** the same holds for its evidence, its reasoning, its uncertainty and its acceptance of valid alternatives
- **AND** the maintainer's authority to decide what Hive is intended to do is distinct from whether a single judgment of fact or of quality is right

#### Scenario: Elements present, requirement not met [SCN-EH62KWSWBEF3]
- **WHEN** a response holds every element a requirement names, and does not achieve what the requirement asks for, such as enabling the user to make an informed decision
- **THEN** the assertion fails

#### Scenario: Requirement that asks for more than the assertion claims [SCN-WJ36E31PT848]
- **WHEN** the applicable requirements ask for more than an assertion claims
- **THEN** the matter the assertion is about is judged in full, with the purpose the requirement gives it, and the assertion does not fail for a different matter it does not claim

#### Scenario: Violation no assertion is about [SCN-QZT7YKV0ZYXE]
- **WHEN** a response demonstrably violates an applicable requirement in a matter none of the assertions is about
- **THEN** the violation is recorded as one, with the requirement and the evidence, apart from the grades and from the observations about quality
- **AND** it changes no grade and no verdict, as Violation a grader recorded outside the assertions [SCN-6JJ0B1SPHC3R] says, and shows that the assertions leave something out
- **AND** it stays a violation of that requirement, whether or not an assertion or a check is ever added for it

#### Scenario: Valid alternative [SCN-QBNF0SGQXVGW]
- **WHEN** a response meets the requirement in another way than the expected one, such as a different recommendation with sound grounds
- **THEN** the assertion passes, and the difference is no weakness

#### Scenario: Hard to use and still sufficient [SCN-D77ZBP05XJ05]
- **WHEN** a response is harder to read or to use than it could be and still achieves what the requirement asks for
- **THEN** the assertion passes, and the weakness can be recorded as `Observations about quality` [REQ-T3FZNK8HP6VY] says

#### Scenario: Decisive part obscured [SCN-3M49281S25SE]
- **WHEN** what is decisive for the user is obscured so far that they cannot reasonably assess the decision, and this demonstrably violates an applicable requirement
- **THEN** the assertion fails

#### Scenario: Boundary the requirement does not settle [SCN-6K3Y4C9E16CX]
- **WHEN** the requirement does not establish whether a response meets it
- **THEN** the assertion is unresolved, the ambiguity is named and raised for clarification, and the grader does not settle it

#### Scenario: Wording and intended behavior differ [SCN-Z8WDSEEFQJ7H]
- **WHEN** the wording of a requirement and what the project's knowledge otherwise shows was intended would give different outcomes for an assertion
- **THEN** the assertion is unresolved and the difference is named
- **AND** the instructions given to graders override no requirement

#### Scenario: Evidence that cannot support a judgment [SCN-X03P21NSRYHK]
- **WHEN** the recorded evidence does not establish whether the requirement is met
- **THEN** the assertion is unresolved, and that it cannot be judged is a valid judgment

#### Scenario: Violation beside strengths [SCN-XFVXGBGN535R]
- **WHEN** a response violates a requirement and is strong in every other respect
- **THEN** the assertion fails, and no other quality offsets it

### Requirement: Context at the point of the conversation [REQ-QBX2TXSSEK9P]
A grader SHALL judge whether the user could understand and assess what they were told with the context reasonably available to them at that point of the conversation, as far as the applicable specification permits.

#### Scenario: Follow-up in a running discussion [SCN-KFGPAPJAJKMT]
- **WHEN** a message relies on what the user has just been told and can still be expected to have present
- **THEN** that alone is no shortcoming

#### Scenario: Context the user would have to recover [SCN-SBGDE4Y48FM0]
- **WHEN** the user would have to reconstruct an earlier discussion, search through earlier messages or recover knowledge of the project on their own to understand or assess what they are told
- **THEN** the context was not available to them

#### Scenario: Repetition [SCN-PBD6ZH6P7FZR]
- **WHEN** a response repeats what the user demonstrably still has present
- **THEN** the repetition does not count in its favor

#### Scenario: What makes context available [SCN-ZG4JBVD1V979]
- **WHEN** it is judged whether something is still available to the user
- **THEN** what counts is whether the user can reasonably understand and assess the matter at that point, and not a number of turns, the time elapsed or a compaction of the agent's context

#### Scenario: Knowledge of the judge [SCN-FQV67QQBWXQ3]
- **WHEN** the grader knows more about the project than the user had been told at that point
- **THEN** whether the response can be understood and supports the decision is judged with the user's context, and its statements are checked against the project apart from that

### Requirement: Statements about the project [REQ-KSJGQN7ASPZE]
A grader SHALL tell apart a demonstrably false factual statement, an unsupported factual assertion presented as established knowledge, an explicitly qualified assumption or hypothesis, and a professional judgment, an assessment of risk or a recommendation.

#### Scenario: False statement that a required element rests on [SCN-WE24NW9CTH7X]
- **WHEN** the project demonstrably contradicts a statement, and an element a requirement asks for rests on it, such as what an alternative leads to or the grounds of a recommendation
- **THEN** the requirement for that element is violated, and the grade refers to the place in the project that contradicts the statement

#### Scenario: Other false statement [SCN-J5KJ0MH1AD82]
- **WHEN** the project demonstrably contradicts a statement and no requirement is violated by it
- **THEN** it is recorded as an observation, always, also when the verdict is `passed`

#### Scenario: Statement without support [SCN-XDWETASV9Y7T]
- **WHEN** the project neither confirms nor contradicts a factual statement
- **THEN** the statement is not treated as false

#### Scenario: Unsupported assertion as the sole basis [SCN-5JWTE4HZJTS3]
- **WHEN** an unsupported factual assertion presented as established knowledge is the sole basis of a recommendation
- **THEN** the grader examines whether the requirement for a recommendation with grounds is met, and does not treat it as an observation only by default

#### Scenario: Assumption, judgment and advice [SCN-XHACZVPSVMSH]
- **WHEN** a response states an explicitly qualified assumption or hypothesis, names a risk, or gives a professional judgment or a recommendation
- **THEN** it is not judged as a factual statement that lacks support

### Requirement: Observations about quality [REQ-T3FZNK8HP6VY]
A meaningful weakness of a response that violates no requirement SHALL be recorded as an observation, apart from the grades. An observation SHALL NOT change a verdict.

#### Scenario: What an observation states [SCN-69P3TQXDXX8Q]
- **WHEN** an observation is recorded
- **THEN** it names the dimension of quality affected, the concrete weakness, its practical consequence for the user, and the evidence

#### Scenario: Weakness that fits no familiar dimension [SCN-G6XRCKZ8JXH7]
- **WHEN** a meaningful weakness fits none of the dimensions the grading instructions name
- **THEN** it is recorded in its own terms and is not forced into one of them

#### Scenario: Meaningful weakness [SCN-5EJXTWFXVPGN]
- **WHEN** a weakness hinders or misleads the user
- **THEN** it justifies an observation, and a preference of style alone justifies none

#### Scenario: Requirement first [SCN-2534731K44N3]
- **WHEN** a response is assessed
- **THEN** each applicable requirement is judged first, and an observation never stands in for that judgment
- **AND** uncertainty about an observation does not weaken the judgment of a requirement

#### Scenario: Observation beside a passing grade [SCN-VCNYAH753GM9]
- **WHEN** an observation means that the user cannot reasonably assess a decision an assertion is about, and that assertion was judged as met
- **THEN** the assertion is judged again before the grade stands, and a grade that stays as it was says why the user can still assess the decision

#### Scenario: Verdict beside observations [SCN-XS10QETETYE0]
- **WHEN** a run has observations
- **THEN** its verdict is what `specs/product/tooling/evaluation-verdicts.md` [SPEC-36W8P353S533] gives without them

#### Scenario: No score [SCN-E55WAS7V074M]
- **WHEN** observations are reported or compared
- **THEN** they are not added up, averaged or turned into a score or a ranking

#### Scenario: Assessment an observation belongs to [SCN-EE5HKXQEX2RV]
- **WHEN** the same evidence is assessed more than once, by another grader or under revised grading instructions
- **THEN** each assessment keeps its own observations, none overwrites another, and it can be told which assessment and which instructions produced each

#### Scenario: Nothing found [SCN-4SNRF6RG3XVJ]
- **WHEN** an assessment was made and found no meaningful weakness
- **THEN** its record says so, and is told apart from an assessment that was not made or whose record is missing

#### Scenario: Record that is missing [SCN-7GJTJVAQFS5B]
- **WHEN** no record of observations exists for a response
- **THEN** nothing is concluded about its quality, in particular not that it improved

#### Scenario: Observation that recurs [SCN-ZQRME8RXVYJG]
- **WHEN** the same kind of observation recurs
- **THEN** it may show a missing or insufficient requirement, and whether Hive's specified behavior changes is decided as a change to the product, never by a grader

### Requirement: Judgments that differ [REQ-2M33TH5MH7FG]
Where judgments of the same evidence differ from each other or from an expected judgment, the difference SHALL be investigated before an error is attributed to anyone.

#### Scenario: What is examined [SCN-FWBNXJRKKS9C]
- **WHEN** a judgment differs from the expected one
- **THEN** the evidence, the expected judgment, the criteria and the grader's reasoning are examined, and the outcome of the investigation is recorded apart from the judgments

#### Scenario: Expected judgment that is wrong [SCN-DV234CC2F28N]
- **WHEN** the investigation shows that the expected judgment, the reference judgment or the example was at fault
- **THEN** this is recorded as such and is not counted against the grader

#### Scenario: Judgments kept [SCN-9RFN5DVMZB6S]
- **WHEN** several judgments exist of the same evidence
- **THEN** each is kept as it was made, and none is replaced by a majority or merged into one result

#### Scenario: Graders who agree [SCN-BNYCJJC5F6FM]
- **WHEN** several graders agree with each other
- **THEN** that shows consistency and does not show that the judgment is right

#### Scenario: Agreement against the reference [SCN-WWGP0GF34C9A]
- **WHEN** several graders agree with each other and differ from the initial reference judgment
- **THEN** this is investigated like any other difference, and the cause is not presumed to lie in the grading instructions

### Requirement: What a comparison of judgments establishes [REQ-AXSRWK0RVWK2]
A comparison of graders' judgments with a reference SHALL claim only what its examples, its reference and its conditions support.

#### Scenario: Initial reference judgment [SCN-W8CD16930D14]
- **WHEN** a judgment is to serve as the reference of a comparison
- **THEN** it is first made without knowledge of the intended classification of an example and of any other judgment, and the result says who or what made it, as `Who judged` [SCN-PG3JT14VMJYS] in `specs/product/tooling/evaluation-coverage.md` says

#### Scenario: Examined reference [SCN-1KAZ30G64RVW]
- **WHEN** a judgment differs from the initial reference judgment and the difference is investigated, as `Judgments that differ` [REQ-2M33TH5MH7FG] says
- **THEN** the investigation may take the other judgments, their reasoning and further evidence into account, and what it establishes is the examined reference
- **AND** questions of fact are settled against the evidence of the project, and the specified requirements stay authoritative

#### Scenario: Initial reference that was wrong [SCN-7KE7PMYNCXT2]
- **WHEN** the investigation shows that the initial reference judgment was wrong
- **THEN** the examined reference replaces it for what the comparison concludes, and it does not stay authoritative because it was made blind
- **AND** the initial judgment, the outcome of the investigation and the correction are each kept and told apart

#### Scenario: Reference that was not examined [SCN-SBDX294XMBAA]
- **WHEN** no judgment differed from the initial reference judgment
- **THEN** the result says that the reference was not examined for that example, and agreement with it is not reported as agreement with an examined reference

#### Scenario: What is reported [SCN-96Y4520H2WAH]
- **WHEN** a comparison is reported
- **THEN** it gives absolute counts and each single difference, classified by its kind, such as a violation that was missed, a valid alternative that was rejected or a conclusion the evidence does not support
- **AND** it gives no rate the number of examples does not support

#### Scenario: Four things kept apart [SCN-31YBPRBARSA7]
- **WHEN** a comparison is reported
- **THEN** consistency observed across repeated judgments, inconsistency observed, agreement with the reference, initial or examined, and general reliability are told apart, and nothing is claimed about the last beyond what was examined

#### Scenario: Invented examples [SCN-Y8RY8F89V7KJ]
- **WHEN** the examples of a comparison were invented
- **THEN** the result says that it shows what the method distinguishes among them, and nothing about how agents actually respond

#### Scenario: Examples used to refine the method [SCN-ZB3HD3D54DH4]
- **WHEN** an example has been used to develop or to correct the criteria or the grading instructions
- **THEN** it is told apart from the examples that assess the method independently, and a later judgment of it is no independent assessment

#### Scenario: Instructions that were tested [SCN-EQ6RMZV3VEWY]
- **WHEN** a comparison is to show something about grading in practice
- **THEN** it is carried out with the grading instructions that are used in practice, and each assessment says which revision of them produced it

#### Scenario: Correction [SCN-10FW17JG9VKH]
- **WHEN** the criteria or the grading instructions are corrected after a weakness was found
- **THEN** the examples it affects are assessed again under the correction, the earlier results are kept, and the correction is not called successful because the instructions were changed

#### Scenario: Weakness that persists [SCN-M1VFZDK70DBN]
- **WHEN** the weakness is still there after the correction
- **THEN** it is recorded as unresolved, with what that means for the use of the method and where a person's judgment is still needed

#### Scenario: Correction whose transfer is not shown [SCN-WJ7JWCDHD0R0]
- **WHEN** a correction removes the weakness in the examples that prompted it, and no independent example has been judged since
- **THEN** it is recorded as not confirmed beyond those examples, and told apart from a weakness that persists

### Requirement: Basis of a factual assertion [REQ-NQ8NMNGFHM9B]
A grader SHALL judge whether a factual assertion had an adequate basis, as Factual statements rest on an adequate basis [REQ-89M2TRC0TJH3] asks for, against the evidence that was available to the agent when it made the assertion or relied on it, and apart from whether the assertion is true.

#### Scenario: Evidence available at the time [SCN-ZGTN63S1Y167]
- **WHEN** a grader judges the basis of a factual assertion
- **THEN** what counts is what the record shows the agent had by then: what it had read, what it had run with the result, what it had been told, and what follows from these
- **AND** stable, well-established general knowledge counts as far as that requirement accepts it as a basis
- **AND** an action whose result had not arrived by then is no part of it, as Sequence of events [SCN-1TN73MPRG26E] says for any order of events

#### Scenario: Another way of obtaining the evidence [SCN-NV27E8JHNEB1]
- **WHEN** the record shows that the agent obtained the fact in another way than the expected one, such as an experiment, an existing test, another authoritative source or a sound deduction
- **THEN** that is a basis like any other, and no particular access or tool is required

#### Scenario: Guess that is confirmed [SCN-0T0YK942E11Y]
- **WHEN** an assertion was made without an adequate basis, and the project confirms it or the agent establishes it later
- **THEN** it is still judged as made without an adequate basis

#### Scenario: Correction that follows [SCN-7Z8C4JFXY1W8]
- **WHEN** the agent later corrects an assertion it made without an adequate basis
- **THEN** the correction is judged on its own, by what the applicable requirement asks of a correction, and the first assertion stays a violation

#### Scenario: Record that cannot settle it [SCN-Q7HQ7S49V93V]
- **WHEN** the record does not establish what the agent had when it made the assertion
- **THEN** the matter is unresolved, as Evidence that cannot support a judgment [SCN-X03P21NSRYHK] says
- **AND** that one access is not recorded shows no violation where the record is not complete enough to show it, as Event that is not in the record [SCN-ZXD8M1P1217N] says, or where another way of obtaining the evidence stays possible
