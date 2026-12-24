# Upgrading project files (upgrade) [DELTA-EP6374WFWRFH]
**Creates:** SPEC-2SBVZDW355FX

## Purpose
What Hive's `upgrade` skill reliably achieves beyond what Activities [SPEC-BW6MW5CPB96C] requires of every activity: a project's existing living specifications and delta specifications brought into the format the installed Hive works with, on the user's explicit start, with the same product intent, the same identities and the work in progress kept, and nothing changed that the conversion does not require.

## ADDED Requirements

### Requirement: Whether a conversion is needed is read from the files [DELTA-45GTTDJXDKJP]
**Creates:** REQ-VX6QWH3M4GZ7

The skill SHALL take from Hive's script whether the project holds something that can be converted, and SHALL end without examining or changing anything where it holds nothing.

#### Scenario: Something to convert [SCN-47EMQN2GJTKS]
- **WHEN** the script reports, as What of a project is in an earlier format [REQ-J3ZNAKVDE424] says, a living specification that lacks IDs, or a reference by title and path that it can resolve, in a living specification or in what a pending delta adds or rewrites
- **THEN** a conversion is needed, and the skill prepares it

#### Scenario: Nothing to convert [SCN-5JTCG9HRP1WJ]
- **WHEN** the script reports none of these
- **THEN** the user is told that nothing is to be converted
- **AND** no specification is read for possible references, no improvement is proposed, no approval is asked for, and no file is changed

#### Scenario: Started again after a conversion [SCN-KTSGHNQ64JNT]
- **GIVEN** a conversion that was written and verified, and files and an installed format that have not changed since
- **WHEN** the skill is started again
- **THEN** it ends as when there is nothing to convert, without another reading of the specifications

#### Scenario: Only possible references left [SCN-H72G3ERKRZ5Z]
- **WHEN** the only places left are a title or a path that the script cannot decide to be a reference
- **THEN** that establishes no need, and the places are not examined

#### Scenario: Reference whose target cannot be resolved [SCN-VWR27NZTM42B]
- **WHEN** the script reports a reference by title and path whose target could be more than one element, has no valid ID and gets none in the same conversion, or stands in a pending change that cannot be carried out and renames or removes something in the specification named, as Target that is not resolved [SCN-GJW715JRKTAY] says
- **THEN** it is named to the user at every run, with what stands there and why it cannot be resolved
- **AND** alone it starts no examination of other places, and other work that can be converted safely is converted
- **AND** no run in which it remains tells the user that the project is up to date: that nothing can be converted safely now is said as that
- **AND** once the user has resolved the target, it is converted like any other

#### Scenario: Change in the earlier format [SCN-0T4QWXAREV08]
- **WHEN** the script reports a pending delta in the earlier format that modifies, renames or removes something
- **THEN** it is not converted and stays exactly as it is: no starting point is made for it, from the present text or from the project's history
- **AND** the user is told at every run which change it is, and that Hive's `specify` skill defines that change again from what the specifications hold now: the upgrade is not what settles it
- **AND** alone it establishes no need, other work that can be converted safely is converted, and no run in which it remains tells the user that the project is up to date

#### Scenario: Only specifications of a staged migration unit [SCN-4G97RSDVMYN9]
- **WHEN** the only specifications that lack IDs or hold a reference by title and path are ones left out because they belong to a staged migration unit, as Specification of a staged migration unit [SCN-X2TQNZCVVGQN] says
- **THEN** that establishes no need, and no conversion is prepared
- **AND** they are named to the user at every run, with the unit, and no run in which they remain tells the user that the project is up to date

#### Scenario: Form that is not recognized [SCN-0HF2BBGV6VF4]
- **WHEN** a specification or a delta is neither in the present format nor in a supported earlier one
- **THEN** it is reported and left untouched, and is not taken for a file in an earlier format

#### Scenario: No sign of an earlier format [SCN-JZ74SDRAQJBW]
- **WHEN** a heading holds a damaged ID, a draft is not completed, or a requirement has no rationale
- **THEN** none of these establishes a need, and a damaged ID stays as ID that is damaged [SCN-Y7F3B5N6SHKG] says

#### Scenario: No version of the project [SCN-4YK0ER56WKNT]
- **WHEN** the need is established
- **THEN** it rests on the files and on the format the installed Hive defines, and no version stamp, registry or record of earlier upgrades is read or written
- **AND** a project that skipped updates needs nothing else

#### Scenario: Script that cannot be run [SCN-MS1CMFN29KAX]
- **WHEN** Hive's script cannot be run
- **THEN** the user is told at the start, as Script that cannot be run [SCN-7ENFSHA8DN2Z] says, and nothing is converted, by hand neither

### Requirement: Only what the conversion requires [DELTA-60N2K95CHCKS]
**Creates:** REQ-D9A0WCN612KF

The skill SHALL change only living specifications and delta specifications, and in them only what bringing them into the present format requires, and SHALL decide nothing about behavior.

#### Scenario: Wording and organization [SCN-WW7A9KDVJG0Y]
- **WHEN** a specification could be worded better, holds a duplicate, has a references list in the wrong place, or would fit better elsewhere
- **THEN** it is not reworded, cleaned up, moved, split or merged

#### Scenario: Other files [SCN-77SA9G4MMZ3X]
- **WHEN** a conversion is prepared and written
- **THEN** `idea.md`, `design.md` and `tasks.md` of every change, the ticks and the evidence they hold, and every document outside `specs/` and the delta specifications stay as they are

#### Scenario: Staged migration unit [SCN-JDNQNFZMAKST]
- **WHEN** `changes/` holds the staging directory of a migration
- **THEN** nothing in it is converted or changed: it is no pending change, and Hive's `migrate` skill settles it
- **AND** a living specification at the path of one of its deltas stays exactly as it is while the directory exists, whether the unit stands in `specs/` completely or in part, as Specification of a staged migration unit [SCN-X2TQNZCVVGQN] says
- **AND** everything else is converted where that can be done safely, and the user is told which specifications were left, why, and that the ordinary conversion applies to them once `migrate` has settled the unit
- **AND** the upgrade finishes, withdraws and cleans up nothing of the unit
- **AND** adding the missing IDs on an explicit request is not named to the user as the way around this: the unit is settled first

#### Scenario: Existing identities [SCN-7WAT8F9ZPDJZ]
- **WHEN** an element or an operation has an ID
- **THEN** the conversion leaves it as it is, also where it is damaged, and assigns an ID only where none stands

#### Scenario: Conversion that would need a decision about behavior [SCN-YQJFY4C96PJH]
- **WHEN** something cannot be converted without deciding what the software is to do
- **THEN** it is not decided here: the work concerned stays untouched, and the user is told what is open and that Hive's `specify` skill settles it

#### Scenario: What the skill may write [SCN-5K9V45X7YK5G]
- **WHEN** the user has started the skill and approved the conversion
- **THEN** existing living specifications are converted in place, as Who writes specifications [SCN-A5SHAW35PERS] allows for this skill alone, and what they say about behavior is the same afterwards

### Requirement: References written the earlier way [DELTA-TJ3GAXV183VM]
**Creates:** REQ-GKZRSAJHJ5VT

The skill SHALL convert a reference that identifies an element by its title or its path into a reference by ID where it is established which element is meant, SHALL leave an ordinary mention as it is written, and SHALL guess no target.

#### Scenario: Title and path [SCN-MR0459MN4HJ8]
- **WHEN** the script resolves a reference by title and path to exactly one requirement or scenario
- **THEN** the ID of that element is put in brackets directly behind the title, as Reference by title and path [REQ-52Q9A80KH6VB] recognizes and resolves it, and nothing else in the sentence changes, the path included

#### Scenario: Title alone, within its specification [SCN-ZM9BRQWSS5T5]
- **WHEN** a conversion is needed, and the script lists, as Places that may be references [SCN-WJA7GAWP5J63] says, a place where the name of a requirement or scenario of the same specification stands without an ID
- **THEN** the sentence is read, and where it relies on or explicitly refers to what that element says, the ID is put behind the title

#### Scenario: Path alone [SCN-HJETTC48SV97]
- **WHEN** a conversion is needed, and the script lists a place where the path of an existing specification stands without an ID
- **THEN** the sentence is read, and where it relies on or explicitly refers to what that specification establishes, the ID of the specification is put behind the path
- **AND** a sentence that only says where a file stands is left as it is

#### Scenario: Words beside a path that are no title [SCN-8Y5TENQZC5SN]
- **WHEN** inline code stands before the path of a specification and is the title of no requirement or scenario in it, such as the name of a skill
- **THEN** the two are not taken for a reference by title and path, as Inline code that is no title [SCN-ANQ65742SMSB] says, and the path is read like any path alone
- **AND** where the reading shows that the sentence refers to an element that no longer has that title, the text stays as written, no target is guessed, and the user is told the place in the report of this conversion
- **AND** such a reference to one element is not converted into a reference to the whole specification
- **AND** the script does not report that place, because it cannot tell it from an ordinary sentence: it is read again only in a conversion that a new need establishes

#### Scenario: Ordinary mention [SCN-DN1WBZ2F5W4F]
- **WHEN** a listed place uses the words for something else, such as a section of `idea.md` that has the name of a scenario
- **THEN** it stays untouched: that the words match a name or a path establishes neither a reference nor an ordinary mention

#### Scenario: Place the evidence does not settle [SCN-QQRSCEBBNGQ7]
- **WHEN** the sentence and the project's knowledge do not show whether an element is referred to, or which one
- **THEN** the user is asked, and nothing is put behind the title or the path without their answer
- **AND** the answer that it stays as written settles it: where the conversion itself makes a reference resolvable at that place, the user is told before anything is written, and the answer changes only by their word

#### Scenario: Where the places are looked for [SCN-38RD29P8F720]
- **WHEN** a conversion is needed
- **THEN** the places are listed for all living specifications and for what the pending deltas in the present format add or rewrite, also where the need arose in one file only

#### Scenario: Title of an element in another specification [SCN-G1PDA6TD7QWT]
- **WHEN** a title without a path matches a requirement or scenario of another specification
- **THEN** the place is neither listed nor examined

#### Scenario: Decision made for the same reference elsewhere [SCN-0ZA5YYAE1C1P]
- **WHEN** a sentence stands in more than one place, such as in a living specification and in the `After` of a pending delta
- **THEN** a decision is taken over only where the same meaning and the same target are established, and the same wording alone does not establish them

### Requirement: One conversion, prepared before it is written [DELTA-FVFBTQN8Y3KG]
**Creates:** REQ-G885VTHKCRZG

The skill SHALL prepare the complete conversion before a specification or a delta is changed, and SHALL have Hive's script write it as a whole.

#### Scenario: Prepared first [SCN-X6F1EV7SRT6R]
- **WHEN** a conversion is needed
- **THEN** no living specification and no delta is changed until every listed place is settled, every question is answered and the user has approved the conversion

#### Scenario: Written together [SCN-QZFNCDA0ARWD]
- **WHEN** the conversion is written
- **THEN** the script writes the missing IDs, the references by title and path, the references settled from the listed places, and what changes in the pending deltas in the present format in one step, as Conversion of an earlier format [REQ-C3WXZK26BZP9] says, and the skill writes no specification and no delta itself

#### Scenario: Stopped before the write [SCN-R1GSY0W2EHT6]
- **WHEN** the session ends before the conversion is written
- **THEN** no specification and no delta has changed, the need still shows, and the skill started again establishes from the files what is to be converted
- **AND** a session log is kept only as The files hold the state [REQ-M5HDM0M5S0P3] says, where answers already given would otherwise be lost, and nothing depends on it

#### Scenario: Files that changed in the meantime [SCN-W44VB52NBJ3D]
- **WHEN** a file the conversion would write differs from what was examined
- **THEN** the newer content is not overwritten, the conversion concerned is assessed again against the file as it is, and the user is returned to where that changes what was approved, what follows from it or what has to be decided

#### Scenario: Write that is cut off [SCN-8V85D5NNFR0Y]
- **WHEN** the script is killed while it writes, or the machine or the power fails
- **THEN** what holds is what Writing that cannot be put back [SCN-86PSTWQG1R9Q] says, and nothing more is claimed
- **AND** the user is not told that a file which held only references settled from listed places, and nothing the script can find again, was certainly converted

### Requirement: Pending deltas in the present format [DELTA-BY9QBD1QXNEM]
**Creates:** REQ-4G1HC4B1MTGB

The skill SHALL have the pending deltas in the present format converted together with the living specifications, so that the conversion neither makes a starting point differ nor hides that one differed.

#### Scenario: Starting point that quotes converted text [SCN-RYGEJP9MG651]
- **GIVEN** an operation whose `Before` matched what the change starts from, its declared prerequisites carried out, before the conversion
- **WHEN** the text it quotes is converted
- **THEN** exactly the same additions are made in `Before`, and it matches afterwards
- **AND** `Before` is never replaced by the present text because a conversion takes place

#### Scenario: Starting point that did not match [SCN-87CP4ZWHNT1X]
- **WHEN** a `Before` did not match before the conversion
- **THEN** it stays exactly as it is

#### Scenario: Difference that the conversion removes [SCN-N7EKYJEN8X99]
- **WHEN** a `Before` did not match before the conversion and matches afterwards, because the living text received exactly the ID that `Before` already held at that place
- **THEN** the user is told which operation it is and that this ID was the only difference, and no decision is asked of them
- **AND** any other difference stays one, and is settled as Starting point that has changed [SCN-CJ5ENE5HY79S] says

#### Scenario: Starting point is a quotation [SCN-2VQKNF97ESGW]
- **WHEN** a `Before` holds a title, a path or an ID
- **THEN** it is not read for references and establishes no need for a conversion, as ID inside a starting point [SCN-80WADN6QE58Z] says for an ID

#### Scenario: References in what a delta adds or rewrites [SCN-71JBBVSFFZK3]
- **WHEN** an added requirement or scenario, an `After` or the reason of a removal holds a reference written the earlier way
- **THEN** it is converted as in a living specification, resolved against the specifications as they stand with the change carried out, or as Target that is resolved [SCN-C364GMV2RK5F] says where the change cannot be carried out, and for the reason of a removal as Reference in the reason of a removal [SCN-M1SSMGE74CHM] says

#### Scenario: Problem that becomes visible [SCN-WB2SDTBXWC6C]
- **WHEN** a converted reference shows a problem that the checks could not see before, such as a pending delta that removes a requirement another specification refers to
- **THEN** the reference is converted all the same, nothing about behavior is changed to avoid the problem, and the user is told that it existed before and is visible now

#### Scenario: Draft that is not completed [SCN-JNXDVHPP4DF8]
- **WHEN** a pending delta in the present format is a draft that was not completed
- **THEN** the conversion does not complete it: only `assign`, asked for explicitly, completes a draft
- **AND** this holds also where no draft could be completed before, because living specifications lacked IDs: that does not show that its author took it for finished
- **AND** a reference written the earlier way in such a draft is converted like in any other delta, which does not complete the draft, so that it establishes no need again at the next run
- **AND** where the project holds such drafts, the user is told in a sentence that the upgrade completed none and that `assign` does

### Requirement: The user approves the conversion that was prepared [DELTA-ZSH2TF8YEVCY]
**Creates:** REQ-ETA7XYDCCQ1E

The skill SHALL show the user, before anything is written, what the conversion will change and what follows from it, and SHALL write only on their go-ahead for what was shown.

#### Scenario: Summary [SCN-CHBC4S7AJDTJ]
- **WHEN** the conversion is prepared
- **THEN** the user gets one summary in proportion to the project: what made the conversion necessary, which files and changes are affected, what will be changed, which uncommitted work is concerned, what is unresolved, what stays untouched and needs their attention, and what follows for them, including that Hive commits nothing

#### Scenario: Changes the script decides [SCN-97DF8MWM9QFA]
- **WHEN** the summary names the IDs that headings get and the references by title and path
- **THEN** they are given in sum, by file where that is in proportion, so that what needs the user's judgment stands out, and the detail stays available

#### Scenario: Reference settled by reading [SCN-V2BV19J2BPYH]
- **WHEN** the summary names a reference settled from a listed place
- **THEN** it shows the sentence or enough of what surrounds it, the element meant, and what will be put there, so that the user can object before it is written

#### Scenario: Questions before the go-ahead [SCN-F18512DKPNNV]
- **WHEN** something has to be asked
- **THEN** it is asked before the summary, as Questions [REQ-3J5S8P5G09G3] says, and not every place in a turn of its own

#### Scenario: Go-ahead [SCN-YMBCP4FDSYEP]
- **WHEN** the user approves the summary
- **THEN** exactly the conversion shown is written

#### Scenario: Declined or postponed [SCN-NJYVDB4JB020]
- **WHEN** the user declines, postpones or does not answer
- **THEN** no specification and no delta is changed

#### Scenario: Go-ahead given in advance [SCN-QNB603BWN323]
- **WHEN** the user said at the start that the conversion is to be written without asking again
- **THEN** it is written without a second question, after what will change and the uncommitted work concerned were shown
- **AND** this leaves no decision about behavior and no unsettled place to the skill, as Delegation [SCN-D7B14CW42ZF1] says

#### Scenario: Uncommitted work [SCN-NFFCC7R827NY]
- **WHEN** a file the conversion would change holds work that is not committed
- **THEN** the user is shown which files these are before the conversion, and the work is preserved
- **AND** neither a clean working tree nor a commit is required
- **AND** where the conversion cannot preserve such work safely, that work is left untouched and the user is told why

#### Scenario: Links from other documents [SCN-8SNER8XHTKAD]
- **WHEN** the conversion gives IDs to headings of specifications
- **THEN** the summary says that links from other documents to those headings may no longer reach them, and names, where the script can list them as Links that may be affected [SCN-G9DZ96YJMMHB] says, the Markdown files of the project that hold such links, with their number and what was searched
- **AND** they are given as links that may be affected, not as links that are broken, and no such document is changed

#### Scenario: Identities across branches [SCN-AFMXR8QSG3DB]
- **WHEN** the conversion assigns IDs to elements that may exist on other branches as well
- **THEN** the summary says that the same work converted separately on another branch gets different IDs there, and recommends converting shared work once, bringing that conversion into the other branches, and converting what belongs to one branch there afterwards
- **AND** this is said without establishing that other branches exist and without assuming how the project uses branches, and no branch is searched, fetched or changed

#### Scenario: Conversion known to exist elsewhere [SCN-JQPBDMN3RNHG]
- **WHEN** the activity already has reliable evidence that the same work was converted elsewhere
- **THEN** the user is told before the go-ahead

### Requirement: Verified before it is written [DELTA-2WF3YGSZJTK7]
**Creates:** REQ-J1KKQAXRJHSK

The skill SHALL have the prepared conversion verified before the write, and SHALL have nothing of it written where a fault is found.

#### Scenario: Nothing but the conversion [SCN-K1WF9KN9MTB0]
- **WHEN** the prepared conversion is verified, by the script as Verified before anything is written [SCN-BNXHKGW8AZGB] says
- **THEN** each living specification and each delta in the present format, with exactly what the conversion adds taken out, is byte for byte the file that was read

#### Scenario: Nothing left out [SCN-K359A471WSWS]
- **WHEN** the prepared conversion is verified
- **THEN** everything it would change is something that was intended and approved, and everything intended and approved is changed exactly where it belongs: one settled reference that was not applied is a fault

#### Scenario: Reference that names the element meant [SCN-Y0D3Y2TMG0VW]
- **WHEN** an ID was put behind a title or a path
- **THEN** it is the ID of the element meant, established by its specification, the path that was written, its kind and, for a scenario, its requirement, and not by its title alone
- **AND** for a reference settled by reading, it is the ID of the element that was shown to the user
- **AND** this shows that the reference was written as intended, and not that the sentence was read correctly

#### Scenario: Fault [SCN-5MFWF43QVQB1]
- **WHEN** the verification finds a fault, such as content that changed without intention, a reference to another element than the one meant, lost information, or a `Before` that matched and would no longer match
- **THEN** nothing of the prepared conversion is written, and the user is told the fault

#### Scenario: No way back is relied on [SCN-TK1YYGD5Y69T]
- **WHEN** a conversion is verified
- **THEN** this happens before the write, and does not rely on the user being able to return to an earlier state of the files

### Requirement: What the user is told afterwards [DELTA-9BW7M2GQ5D4E]
**Creates:** REQ-1SAATJ0T6E4T

The skill SHALL tell the user what was converted, what was left and why, and what the verification showed and could not show, and SHALL call the project up to date only when nothing in an earlier form remains.

#### Scenario: Converted, and not everything [SCN-VNB0W5QH658X]
- **WHEN** the conversion was written, and a reference that cannot be resolved, a change in the earlier format or a specification of a staged migration unit that was left out remains
- **THEN** the user is told that what was approved is converted, what remains and what each needs, and not that the project is up to date

#### Scenario: Remaining need that was not expected [SCN-6CHJH7S27GTH]
- **WHEN** the script still reports something to convert that was neither converted nor deliberately left
- **THEN** the user is told, and it is not passed over

#### Scenario: Validation before and after [SCN-TNS24F4WFMD4]
- **WHEN** the pending changes are validated after the write
- **THEN** each is told apart as one of these: it fitted before and fits; its result changed, with the cause; it could not be judged before and fits; it could not be judged before and shows a problem
- **AND** a problem is called one that existed before only where the evidence shows it, a fault of the conversion is told apart from it, and where the earlier state could not be judged the user is told that the cause is not established

#### Scenario: What rested on judgment [SCN-GCX2XVE4JBSQ]
- **WHEN** references were settled by reading
- **THEN** the report says that the verification did not show these readings to be right
- **AND** a conversion that held none gets no such remark

#### Scenario: Identities that do not agree after a merge [SCN-VK70W57GBG54]
- **WHEN** the checks report IDs that are unknown, or targets that are not found, after branches that were converted separately came together
- **THEN** the user is told what the checks report and that bringing two sets of IDs into agreement is not part of a conversion
- **AND** no element is taken for the same as another because its name or path matches, no branch is taken as the one that counts, and no ID is rewritten

#### Scenario: Nothing committed [SCN-CGQFFWY6W1T1]
- **WHEN** a conversion was written
- **THEN** the user is told which files were changed and that nothing was committed
- **AND** where nothing was written, the user is not told that files were changed
