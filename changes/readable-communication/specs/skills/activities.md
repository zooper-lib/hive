# Activities [SPEC-BW6MW5CPB96C]

## MODIFIED Purpose [DELTA-VV8TMP1S36X7]
**Target:** SPEC-BW6MW5CPB96C

**Before:** What every Hive skill in the new shape reliably does, whatever its activity: who decides, how the lead and the other personas work, how questions are put, where the state of the work is, how work moves between activities, how completion and correctness are established, what its statements of fact rest on, and what the instructions may cost. The specification of a single skill states only what is distinct to it.

**After:**
What every Hive skill in the new shape reliably does, whatever its activity: who decides, how the lead and the other personas work, how questions are put, how what the user is told is organized so that they can understand and use it, where the state of the work is, how work moves between activities, how completion and correctness are established, what its statements of fact rest on, and what the instructions may cost. The specification of a single skill states only what is distinct to it.

## ADDED Requirements

### Requirement: Related information stands together [DELTA-RZ2GN3XBCEPZ]
**Creates:** REQ-V069MJNEMDRC

An activity SHALL tell the user what belongs together in one place, so that the user can understand and assess a recommendation, an alternative or a finding without searching back and forth through the reply or the conversation. The concrete Markdown syntax, the heading levels, the wording and the visual styling are not prescribed.

#### Scenario: Recommendation as one unit [SCN-ZK0AVA1HSEZF]
- **WHEN** one of several alternatives is recommended
- **THEN** the recommendation says which alternative it favors, by its identifier where it has one and by a description that says what it is
- **AND** its reasons stand with it, together with the advantages, disadvantages, trade-offs, risks and assumptions that matter to it
- **AND** it says how the favored alternative differs from the competing ones, far enough that the user understands the recommendation without reconstructing the comparison
- **AND** the unresolved conditions it depends on, as Conditional recommendation [SCN-QRH9R315AR6J] says, stand with it, each with how it could change the recommendation
- **AND** the user can understand and assess it as one coherent unit

#### Scenario: Where a recommendation stands [SCN-ET31SK1RKEKD]
- **WHEN** a recommendation is given
- **THEN** it can stand within the alternative it favors, after the alternatives, or by itself where nothing competes with it, as long as it is one unit there, and no particular structure, heading, label or rendering convention is prescribed for it

#### Scenario: Recommendation without competing alternatives [SCN-QKSXDQ9MZRAE]
- **WHEN** something is recommended and no alternative competes with it, such as a single proposal or the advice to start another activity first
- **THEN** its reasons stand with it, together with the trade-offs, disadvantages, risks, assumptions and conditions that apply, so that the user can understand and assess it as one coherent unit
- **AND** no alternative, disadvantage, risk or condition is made up for the sake of the presentation: a straightforward recommendation with a sufficient explanation stays straightforward

#### Scenario: Repetition that makes a recommendation understandable [SCN-361QDGE7GG0X]
- **WHEN** a recommendation rests on something the reply says elsewhere
- **THEN** it can repeat what the user needs in order to understand it on its own, and that repetition is no weakness of the reply

#### Scenario: Alternative marked before the recommendation is given [SCN-AGWP722HWPHG]
- **WHEN** an alternative is marked as the recommended one before the recommendation itself is given
- **THEN** the mark conveys no more certainty than the recommendation warrants, and shows that the recommendation is conditional where it is

#### Scenario: Substantial alternatives [SCN-MB06F6HXB462]
- **WHEN** several alternatives are put to the user and they are substantial, which an alternative is when understanding it needs an explanation, consequences, trade-offs or relevant conditions of its own
- **THEN** each has a section of its own that can be understood by itself, with what it is and what it leads to in practice
- **AND** the user can compare them on the same practical consequences, told in a consistent order
- **AND** the user does not have to gather one alternative from a table, a separate description and a recommendation elsewhere

#### Scenario: Table beside the alternatives [SCN-RX1Q6EFEEVHF]
- **WHEN** a table compares substantial alternatives, such as by measurable properties, costs or other directly comparable information
- **THEN** it stands in addition to their sections and does not replace them, and no alternative has to be put together from the table and other parts of the reply

#### Scenario: Alternatives that are not substantial [SCN-MZG0C9MMDFBS]
- **WHEN** the alternatives put to the user are not substantial
- **THEN** a table alone can be sufficient

#### Scenario: Finding with what shows it [SCN-DJ8PG732FEVS]
- **WHEN** a finding is told to the user, such as a defect found in a review
- **THEN** what shows it and what it means in practice stand with it, such as the failed check beside the defect it demonstrates

#### Scenario: Unverified work beside the result [SCN-VMY1ESTP1PPK]
- **WHEN** a report states a result of which a part was not checked or not verified
- **THEN** what is unverified, which Claim and evidence [SCN-MMZQQ5RN9FBF] asks to be said, stands with the result it qualifies and stays visible there

#### Scenario: Follow-up on what was just told [SCN-JAADJD8N4ZYA]
- **WHEN** a reply follows on what the user has just been told
- **THEN** it can rely on that as Follow-up in a running discussion [SCN-AZ8EFG6JFM8D] allows, and does not have to bring it together again

### Requirement: Consequences in plain words [DELTA-YSWB5HMF39JD]
**Creates:** REQ-4JB9ZBF9E62J

An activity SHALL say what an alternative, a recommendation, a finding or a result means in plain words, so that the user could explain what happens to the people affected.

#### Scenario: What happens to the people affected [SCN-0HNRRPPSJ5HJ]
- **WHEN** the user is told what an alternative, a recommendation, a finding or a result leads to
- **THEN** it is said as what happens to the people it affects, in words the user could use to explain it to somebody else

### Requirement: What is asked of the user [DELTA-B269FVH8RD9Z]
**Creates:** REQ-B982TNTSKPFN

An activity SHALL make clear in what it tells the user whether the user needs to act, and exactly what an answer would settle.

#### Scenario: Something is needed from the user [SCN-469BYTC56THN]
- **WHEN** a reply needs a decision, a confirmation or a piece of information from the user
- **THEN** the user can tell that it is needed and what it is

#### Scenario: Nothing is needed [SCN-HGTVNKETZ70V]
- **WHEN** a reply needs nothing from the user
- **THEN** the user can tell that as well

#### Scenario: What an answer settles [SCN-30H3F768G2SS]
- **WHEN** the user is asked to decide or to confirm something
- **THEN** the reply makes clear exactly what an answer would settle and what it leaves as it is, such as that a choice covers who receives a message and not what the message says

### Requirement: Orientation when work is continued [DELTA-WZB29VQTSXNF]
**Creates:** REQ-PKVG3KC8FVDG

An activity that continues existing work SHALL tell the user where the work stands, so that the user understands the current situation from the visible conversation, without reconstructing the history of the project or inspecting the files. How much it tells SHALL follow the state and complexity of the work and the context reasonably available to the user, and SHALL NOT follow a limit of sentences or words or a threshold of elapsed time or of turns.

#### Scenario: What the user can understand [SCN-3YJFQN46WNNK]
- **WHEN** an activity continues existing work
- **THEN** the user can understand, as far as each is relevant to the situation: the purpose and the current scope of the work; the important decisions and constraints that remain relevant; the current state of the work and the activity being continued; what has been completed; what has been verified and what remains unverified; the relevant open questions, risks, dependencies and blockers; and what should happen next and why
- **AND** these are information needs, and neither headings nor a fixed list that every reply repeats

#### Scenario: Simple continuation [SCN-77TBDPRJ7FS0]
- **WHEN** the state of the work is simple
- **THEN** one or two sentences can be sufficient

#### Scenario: Complex change [SCN-HH9CVXK28SB9]
- **WHEN** the change is complex, or much of it is unfinished, unverified or open
- **THEN** the explanation is as detailed as understanding the situation needs, which can be substantially more

#### Scenario: Concise and detailed continuation [SCN-15BKNPKZ5R0T]
- **WHEN** a concise continuation would give sufficient orientation
- **THEN** it is acceptable, and so is a more detailed one that gives useful additional context

#### Scenario: Just told in the same conversation [SCN-E481NK6ZACGV]
- **WHEN** something has just been told to the user and can reasonably be expected to be present to them
- **THEN** it is not repeated merely because another activity starts

#### Scenario: Fresh session [SCN-W2HQEFM55CYP]
- **WHEN** existing work is continued in a fresh session
- **THEN** the orientation is sufficient for the user to understand the relevant state of the work from the visible conversation

#### Scenario: Earlier decision beyond the next step [SCN-CJRGK9XHZF1Y]
- **WHEN** an earlier decision or constraint matters for understanding the purpose, the scope or the current state of the work
- **THEN** it is told, also when the next step does not depend on it

#### Scenario: No chronological recap [SCN-X6BD2TJYXZEQ]
- **WHEN** work is continued
- **THEN** no complete chronological account of what happened is given, unless the user asks for one or the circumstances specifically warrant it

#### Scenario: Performed, verified and recorded [SCN-GEKEWXTRKTPD]
- **WHEN** the orientation says what has been done
- **THEN** it tells apart work that was performed, work that was verified, verification that was recorded earlier, and verification whose continued validity is uncertain
- **AND** a task is not presented as currently verified merely because it is marked as completed
- **AND** the orientation by itself neither requires every check to be run again nor keeps a check from being run again: whether one is repeated, such as where earlier verification has become stale, the implementation has changed, or a small targeted check settles what would otherwise stay uncertain, follows Factual statements rest on an adequate basis [REQ-89M2TRC0TJH3] and Investigation in proportion [REQ-D4C6BAN14WGN], which hold without restriction

#### Scenario: Much that is open [SCN-ERD4FM2P4TPR]
- **WHEN** much remains open, such as a change with fourteen open questions
- **THEN** the remaining work is summarized where that is appropriate, and the relevant unresolved decisions, material risks and blockers stay visible
- **AND** those that need immediate attention or materially affect the user's understanding of the situation are explained

## MODIFIED Requirements

### Requirement: Professional lead and collaboration [REQ-PTGR38RG7M5V]

#### ADDED Scenario: Contribution presented by itself [DELTA-86XFWJ5EDTEE]
**Creates:** SCN-YGDJP52EJ9RV

- **WHEN** a persona's contribution is presented to the user by itself
- **THEN** it names the persona by name and role, so that it can be understood and attributed on its own
- **AND** how a client draws that attribution is a matter of the client and changes nothing in what is written

#### ADDED Scenario: The lead's own words [DELTA-MFT3H9GX2FNH]
**Creates:** SCN-GST1GDJN6YGA

- **WHEN** the lead tells the user something of its own
- **THEN** it does so naturally and does not sign ordinary paragraphs
- **AND** where the lead's contribution is presented by itself alongside the contributions of other personas, it names the lead by name and role as Contribution presented by itself [SCN-YGDJP52EJ9RV] asks of any contribution

#### ADDED Scenario: Persona mentioned again in context [DELTA-8Y5GB24AY0PV]
**Creates:** SCN-QGVHWBEZBWRM

- **WHEN** a persona is referred to within a context that already makes clear who is meant, such as the lead's reasoning that takes up a colleague's objection given just before
- **THEN** the role does not have to be repeated, as long as it stays clear who is meant

#### ADDED Scenario: Where a contribution stands [DELTA-QX8YT6WGHEWT]
**Creates:** SCN-XBV14CNJNBMZ

- **WHEN** a persona's contribution is told to the user
- **THEN** it stands where it matters: a perspective that changes the question before the alternatives, and a risk that concerns one alternative with that alternative

#### ADDED Scenario: Objection that affects the recommendation [DELTA-6PZK2J9HV5BZ]
**Creates:** SCN-1KSDJF67989V

- **WHEN** a material objection of a persona affects the recommendation
- **THEN** the recommendation shows how, and says who raised it

#### ADDED Scenario: Alternative that came from the discussion [DELTA-5QVE2FRE0FNK]
**Creates:** SCN-XT4RCNBN4F58

- **WHEN** a persona's contribution brings up a new alternative
- **THEN** it has a place of its own among the alternatives

### Requirement: What is known, how it is known and what remains uncertain [REQ-5QS9328CZXZ8]

#### MODIFIED Scenario: Kinds of statement [DELTA-G9D2AV6W3B5A]
**Target:** SCN-SSQR9MVYNY68

**Before:**
> - **WHEN** the user is told something they may rely on
> - **THEN** they can tell from its wording what is established, how it is known and what remains uncertain
> - **AND** no label, classification or structure of the response is prescribed, and a statement can be of several kinds at once

**After:**
- **WHEN** the user is told something they may rely on
- **THEN** they can tell from its wording what is established, how it is known and what remains uncertain
- **AND** no label, classification or structure of the response is prescribed for telling kinds of statement apart, and a statement can be of several kinds at once
- **AND** how what the user is told is organized is not its subject: Related information stands together [REQ-V069MJNEMDRC] says that

### Requirement: Questions [DELTA-HYZNDN18NJQF]
**Target:** REQ-3J5S8P5G09G3

**Before:** An activity SHALL ask only what the project's knowledge does not answer, SHALL put a question so that the user can decide it without the earlier conversation, and SHALL follow each answer to what it changes before going on.

**After:**
An activity SHALL ask only what the project's knowledge does not answer, SHALL put a question so that the user can understand and make the decision without reconstructing earlier discussions, searching through earlier messages or recovering knowledge of the project on their own, and SHALL follow each answer to what it changes before going on.

#### ADDED Scenario: Follow-up in a running discussion [DELTA-34QSAW0GB10N]
**Creates:** SCN-AZ8EFG6JFM8D

- **WHEN** a question follows on what the user has just been told and can reasonably be expected to have present
- **THEN** it can rely on that
- **AND** what counts is whether the user can reasonably be expected to have it present, and not a number of turns, the time elapsed or a compaction of the agent's context

#### ADDED Scenario: Decision put without a question [DELTA-1NVWY3SGC5WC]
**Creates:** SCN-DZG6S1BCDDK4

- **WHEN** a reply presents the alternatives of a decision for consideration, recommends one of them or expresses a preference among them
- **THEN** that decision is put to the user, whether or not a question is asked, and what Decision of consequence [SCN-BZ66H3PE2ME2], Underlying decision first [SCN-GG8B6B0B46B3] and No second decision attached [SCN-TVHPGENDEEEK] say of a decision or a question that is put holds for it

#### ADDED Scenario: Consequence that involves a later decision [DELTA-23HBN1S98GXQ]
**Creates:** SCN-HF7BMPEYQXDQ

- **WHEN** a consequence of an alternative involves a decision that would have to be made later, such as that a break which ends automatically needs a time of day and a time zone
- **THEN** it is explained as far as it helps the user understand and evaluate the current decision, also by a concrete example that mentions different possible outcomes

#### ADDED Scenario: Dependent decision weighed too early [DELTA-ZBG5MJNTNNF5]
**Creates:** SCN-QR1EAKECNQ3Y

- **WHEN** a decision depends on one that is not settled, such as the time of day at which a break ends on whether it ends automatically at all
- **THEN** its alternatives are not weighed against each other in order to select one, and none of them is recommended, until the decisions it depends on are settled, which Underlying decision first [SCN-GG8B6B0B46B3] puts first

#### ADDED Scenario: Preview of later decisions [DELTA-ZGGD34KEX7SC]
**Creates:** SCN-NGEAB9X8YT1Y

- **WHEN** a reply looks ahead at decisions that follow
- **THEN** it can identify them, say why they arise, describe what they depend on and say why they are discussed in that order
- **AND** it neither weighs them on their own nor recommends an outcome for them while another decision of consequence is being discussed

#### ADDED Scenario: User settles a later decision on their own initiative [DELTA-XFSB036HCJZD]
**Creates:** SCN-H9D6T20JNPJP

- **WHEN** the user explicitly and unambiguously settles a decision that has not been put to them
- **THEN** it is decided, its consequences are followed through as Answer that changes what is written [SCN-MA870Q32SVB1] says, and it is not asked again
- **AND** Agreement that is unclear [SCN-ZZF4RFTJ11ME], Answer that contradicts an earlier decision [SCN-17RA6M14B0SB] and Each activity decides only what is its own [REQ-GME1ZCJ4RAB1] hold for it as for any other answer
- **AND** discussing one decision at a time never keeps the user from settling several in one reply

#### MODIFIED Scenario: Straightforward points together [DELTA-M0PG15QMZ83N]
**Target:** SCN-QB4YPD2YJMQY

**Before:**
> - **WHEN** several points are straightforward, small in consequence, and none of them decides another
> - **THEN** they can be put together, and the user can confirm all of them or change single ones in one answer

**After:**
- **WHEN** several points are straightforward, small in consequence, and none of them decides another
- **THEN** they can be put together, each of them can be told apart and referred to, and the user can confirm all of them or answer single ones independently in one answer, such as "A yes, B no"

#### MODIFIED Scenario: Element of a specification that is mentioned [DELTA-WXZ2BY1BZTFB]
**Target:** SCN-S2BBXDB8CCVT

**Before:**
> - **WHEN** the user is told or asked something about a specification, a requirement, a scenario or an operation
> - **THEN** it is called by its name with a short explanation of what it says, and its ID can stand beside it for looking it up and never stands alone

**After:**
- **WHEN** the user is told or asked something about a specification, a requirement, a scenario or an operation
- **THEN** the user understands the behavior that matters without opening the specification, can tell unambiguously which element is meant, and can reach its source as Reference the user can open [SCN-31Q3YN73VPTY] says
- **AND** its ID can stand beside its name for looking it up and never stands alone
- **AND** where what is told is a factual assertion relevant to a decision, Assertion relevant to a decision [SCN-ZGM6K9VWTZH8] holds unchanged

#### ADDED Scenario: Element that is the subject [DELTA-00YH561MCD0R]
**Creates:** SCN-XVMFAPTK7E1H

- **WHEN** the user is to assess, change, confirm, verify or decide something about an element, or its official name is needed to avoid ambiguity
- **THEN** it is called by its official name, the relevant behavior is explained in plain language, and a reference that can be opened directly is given wherever the client supports that

#### ADDED Scenario: Element mentioned for context [DELTA-KYY9MC3PR71Q]
**Creates:** SCN-53EBR3AY0FBB

- **WHEN** an existing element is mentioned as supporting information or context
- **THEN** a natural explanation of its relevant behavior is sufficient, as long as the user can tell unambiguously which element is meant and can open its source
- **AND** its official name need not appear as additional visible text: where the client supports it, the meaningful words of the sentence can themselves be the reference
- **AND** where that form is not available, another is used that keeps the element identifiable and its source accessible as far as the client allows

#### ADDED Scenario: Element named as a location [DELTA-VF7TYFXMQHZ7]
**Creates:** SCN-DJWE1F0HVF43

- **WHEN** an element is listed solely to identify a location and what it says does not matter for understanding the message, such as in a report of which requirements were converted to a newer format
- **THEN** its name without an explanation is sufficient, and the reference can be opened directly wherever the client supports that

#### ADDED Scenario: Element mentioned again [DELTA-C7N7RH41F4Y0]
**Creates:** SCN-2HXR9JQ78VGA

- **WHEN** the same element is mentioned again within a coherent passage
- **THEN** neither the reference nor the explanation has to be repeated, as long as it stays unambiguous which element is meant and its source is at hand without searching elsewhere

### Requirement: The files hold the state [REQ-M5HDM0M5S0P3]

#### MODIFIED Scenario: Work that is continued [DELTA-XFK3676HJSJB]
**Target:** SCN-0RTAY4MEQ5A5

**Before:**
> - **WHEN** an activity is started on work that already exists
> - **THEN** it continues from what the files say, tells the user in a sentence or two what matters now, and asks nothing the files already answer

**After:**
- **WHEN** an activity is started on work that already exists
- **THEN** it continues from what the files say, tells the user where the work stands as Orientation when work is continued [REQ-PKVG3KC8FVDG] asks, and asks nothing the files already answer

### Requirement: Sources [DELTA-6TFB4S6WW3KK]
**Target:** REQ-8WXTAG2EZ9Z3

**Before:** An activity SHALL identify the concrete sources of a factual assertion that is relevant to a decision, and SHALL rely on a source only as far as it is suitable for the claim and supports it.

**After:**
An activity SHALL identify the concrete sources of a factual assertion that is relevant to a decision, SHALL rely on a source only as far as it is suitable for the claim and supports it, and SHALL let the user reach a file or a passage that it explicitly identifies as a source, whatever the source is named for.

#### ADDED Scenario: Reference the user can open [DELTA-CTZXWGFK1J0Y]
**Creates:** SCN-31Q3YN73VPTY

- **WHEN** a reply explicitly identifies a file or a passage as a source, whether it supports a decision, as Assertion relevant to a decision [SCN-ZGM6K9VWTZH8] asks, or gives context
- **THEN** the reference stands with the claim it supports and can be opened directly, as a clickable reference, wherever the client supports that, ideally leading to the relevant passage
- **AND** the user understands the point without opening it

