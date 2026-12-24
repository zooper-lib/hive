# Upgrading Hive project files

## What and why

After a plugin update or a branch merge, a team may have Hive files that the installed plugin cannot use. The user starts `hive:upgrade` to bring those files up to date while keeping the same product rules and the work already done.

The owner confirmed on 2026-12-23 that no external project is using Hive yet. Hive's own specifications were converted in `identify-specification-elements`, closed at `b04e7fd`. The first upgrade covers that format change for living specifications and delta specifications. Future incompatible changes carry their own upgrade support.

## Scope

Decided before this definition began:

- [D165](../../docs/design/decisions.md#d165-upgrading-existing-hive-project-files-2026-12-23) settles the independent skill, its scope and the division of work. Use the installed format definitions and the files themselves, without project version stamps. The script handles deterministic work. The agent investigates incompatibilities and resolves what the evidence settles. Product decisions stay with the user.
- Only change what conversion requires. Leave [curation](../../ideas/specification-curation/idea.md) out. A compatible project stays untouched, including on a second run after a successful upgrade.
- [D166](../../docs/design/decisions.md#d166-when-hive-recommends-an-upgrade-2026-12-23) settles when to recommend the skill. Use existing diagnostics such as `status` and `validate`. Explain the effect and what can continue. There is no extra scan on every skill invocation and no automatic conversion.

Confirmed by the owner on 2026-12-23 ([D168](../../docs/design/decisions.md#d168-what-an-upgrade-leaves-alone-asks-and-may-write-2026-12-23)):

- **Reading and scope.** `hive:upgrade` gets a specification of its own, `specs/skills/upgrade.md`. It converts living specifications and delta specifications. `idea.md`, `design.md`, `tasks.md`, the progress of the implementation and the recorded evidence stay untouched.
- **Taking it up again.** The upgrade resumes by examining the files wherever they hold everything needed. The shared rules for a session log apply where essential working context would otherwise be lost between sessions. There is no upgrade journal, no mandatory log and no recovery mechanism of its own.
- **Unfamiliar form.** A file in a form that is neither the present one nor a recognized earlier one is reported and left untouched. It is told apart from a recognized earlier format, a damaged artifact and an ordinary unfinished draft. An unfamiliar form alone does not show that a file is in an earlier Hive format.
- **No retirement rule.** How long a conversion stays available is decided when there is a concrete need. The skill stays applicable to later format changes without infrastructure built for them now.
- **Omitted rationale.** Where an earlier delta replaces a statement and leaves out a rationale the requirement has, the upgrade first establishes whether the project's knowledge settles what was meant, and preserves that. Where it could be a removal or an oversight and the evidence cannot tell them apart, the user is asked. In an unresolved case the rationale is neither removed nor kept silently.
- **Uncommitted work.** Before conversion the user is shown the uncommitted work in every file the upgrade would modify, pending deltas included, and it is preserved. A clean working tree or a commit is no general prerequisite. Where the conversion cannot safely preserve existing work, that work is left untouched and the issue is explained.
- **Recommendation by other activities.** Where an activity's existing diagnostics establish a format incompatibility, it recommends `hive:upgrade`. The script operation underneath stays available. No routine scan is added (D166).
- **Authority over `specs/`.** The upgrade may convert existing specifications in place while preserving their meaning, and nothing beyond that: no editorial improvement, no product decision, no general maintenance.

Earlier references and when an upgrade is complete, confirmed by the owner on 2026-12-23 ([D169](../../docs/design/decisions.md#d169-earlier-references-and-when-an-upgrade-is-complete-2026-12-23)):

- **The script establishes whether a conversion is needed,** from evidence of a supported format incompatibility that it can decide: a missing ID, a delta in a recognized earlier form, a reference by title and path that it can resolve. A project whose only remaining candidates are contextual triggers no investigation. The owner accepts that limit deliberately.
- **A reference by title and path is converted by the script** where the path names a specification and the title exactly one requirement or scenario in it. The ID is put behind the title and nothing else in the sentence changes. A target that is missing or ambiguous is not guessed.
- **Contextual candidates are examined only inside a conversion the script established,** across all living specifications: a title alone that names an element of the same specification, and a path alone that names an existing specification. The script lists them, the agent reads each sentence. A sentence that relies on or explicitly refers to the element is a reference and gets the ID behind the title or the path. An ordinary mention stays untouched. A match alone establishes neither. Where the evidence does not settle it, the user is asked, and "leave it as written" settles it.
- **Not searched:** a title alone that matches an element of another specification. Hive's collection shows no need.
- **The complete conversion is prepared before any living specification is written.** When every candidate is settled, the script applies everything together: the IDs, the references by title and path, and the settled contextual references. The existing writing mechanism is reused where practical.
- **Existing identities, product intent and uncommitted work are preserved.**
- **A reference by title and path whose target cannot be resolved** stays visible to the user at every run. Alone it starts no contextual investigation, and with it no run reports the project as up to date without qualification: "nothing can be converted safely now" is told apart from "fully up to date". Once the user has resolved the target, the ordinary conversion applies.
- **After a successful conversion, with the files and the target format unchanged, the next invocation ends without a contextual investigation and without changing a file.** A later, newly established need may bring candidates that were examined before up again. Accepted.
- **Interrupted writes keep the guarantees and limits of D133.** No mandatory journal and no general recovery mechanism. After a killed process or a failure of the machine, files that held only contextual conversions and no trigger can stay unconverted without notice. Accepted as a limit, with the consideration for `design` under `Findings`.
- **Left to `design`:** the interface of the script and how settled candidates are given to it.

Earlier deltas, confirmed by the owner on 2026-12-23 ([D190](../../docs/design/decisions.md#d190-the-first-upgrade-converts-no-earlier-delta-and-completes-no-draft-2026-12-23), which supersedes what [D170](../../docs/design/decisions.md#d170-the-starting-point-of-an-earlier-delta-2026-12-23) said about converting them):

- **A delta in the earlier format that modifies, renames or removes something is recognized, reported and left untouched.** The user is directed to `specify`, which defines the change again against the present specifications. Nothing is written into the other artifacts of its change.
- **No historical starting state is reconstructed, no earlier operation is converted, and no rule for a left-out rationale is built.** The bullet on an omitted rationale under D168 above no longer applies, and neither do the parts of D173 and D175 above that speak of a converted earlier delta.
- **Such a delta alone establishes no need.** It stays visible at every run, keeps the project from being reported as up to date, and does not prevent other safe conversions. This makes the first bullet under D169 above precise: a missing ID and a reference by title and path that can be resolved establish a need, an earlier delta does not.
- **The script and the skills direct the user to `specify` for it,** and not to `upgrade`.
- **An earlier delta that only adds** has the form of a draft and is completed through the existing `assign`, as before.

Pending deltas in the present format, confirmed by the owner on 2026-12-23 ([D171](../../docs/design/decisions.md#d171-pending-deltas-when-living-specifications-are-converted-2026-12-23)):

- **Affected pending deltas in the present format are converted in the same write as the living specifications,** within the guarantees and limits of D133.
- **`Before` follows the text it quotes, and nothing more.** Where a `Before` matched the applicable starting state before the conversion, prerequisites included, the script applies to it exactly the format transformations applied to the quoted content. This is no general renewal: `Before` is never replaced by present content because a conversion takes place. A `Before` that did not match stays untouched. `Before` stays a quotation (D128): it is not read for references, establishes no dependency and triggers no upgrade.
- **A mismatch that the conversion removes does not disappear silently.** Where a `Before` did not match before, and matches afterwards because the living text received exactly the ID the `Before` already held, the report names the delta and the operation and says that the only difference was that ID. Any other difference stays a mismatch. It needs no further decision by the user, provided the identity and the format-only nature of the difference are established (owner, 2026-12-23).
- **The conversion neither hides an existing conflict nor creates an artificial one, and may reveal one.** A delta that removes a requirement to which another specification referred in the earlier way fitted before, because validation could not see the reference, and does not fit afterwards. That is wanted. The conversion is not suppressed, behavior is not changed and a correct conversion is not undone to keep an earlier verdict. Newly exposed problems are reported, apart from a fault of the conversion itself.
- **A fault of the conversion prevents writing.** A `Before` that matched before and would not match afterwards is one example, not the definition: a wrong mapping of a reference, an unintended change of content and lost information are faults as well (owner, 2026-12-23).
- **Supported earlier references in what a pending delta adds or rewrites** establish the need for a conversion and are converted against the specifications as they stand with the change carried out, by the existing rules for resolving references, with the reason of a removal treated as D130 says.
- **Contextual candidates in that text are examined in a conversion that is needed.** A contextual decision is reused where the same meaning and the same target are established. The same wording alone does not establish it: one sentence can refer to different elements in different specifications.
- **Boundaries kept:** an earlier change that cannot be converted safely stays untouched entirely; an ordinary unfinished draft is not completed because an upgrade runs; a reference whose target cannot be resolved yet stays visible and prevents an unqualified report of success; progress, evidence and unrelated artifacts are not changed.
- **Existing comparison, projection and validation are reused where practical.**

Summary and go-ahead before the write, confirmed by the owner on 2026-12-23 ([D172](../../docs/design/decisions.md#d172-what-the-user-sees-and-approves-before-an-upgrade-writes-2026-12-23)):

- **Starting the skill starts the activity. One go-ahead, given after one proportionate summary, covers the conversion presented.** Where there is nothing to convert, no approval is asked.
- **The summary names** what established the need, the affected files and changes, the planned transformations, the relevant uncommitted work, the unresolved cases, what stays untouched and needs further attention, and what follows for the user, including that Hive commits nothing.
- **Routine mechanical transformations are aggregated,** by count per file where that is proportionate. In a large project the user does not have to read hundreds of lines to find what matters. The details stay accessible, and what the script reports stays as guaranteed.
- **Each contextual decision can be understood on its own:** the sentence or enough of its surroundings, the intended target and the proposed conversion, so that a wrong reading can be challenged before it is written.
- **Real questions are resolved before the go-ahead, by the shared rules for questions.** Significant or dependent ones alone, straightforward independent ones together where that saves interaction. The upgrade adds no rule that every candidate gets a turn of its own.
- **Declined or postponed: specifications and deltas stay unchanged.**
- **A go-ahead delegated in advance is honored without asking again.** The planned changes and the relevant uncommitted work are still shown before the write. It delegates no unresolved product decision.
- **Work that changes during the investigation or the approval is protected.** The conversion does not overwrite newer work that appeared after the files were examined. Where relevant inputs changed before the write, the affected conversion is assessed again against the actual files, and the user is returned to where that materially changes the approved scope, the consequences or the decisions needed. How is for `design`, without unnecessary infrastructure.
- **What needs the user's judgment stands out; routine mechanical changes stay compact.**

Verification, confirmed by the owner on 2026-12-23 ([D173](../../docs/design/decisions.md#d173-what-verifies-an-upgrade-and-what-it-cannot-show-2026-12-23)):

- **Verification of the prepared conversion gates the write.** A fault keeps the entire prepared conversion from being written. Nothing depends on the user having a clean Git state or being able to revert.
- **Preservation:** each living specification and each affected present-format delta, with exactly the insertions of the conversion taken out, is byte for byte the file as it was read.
- **Completeness, in both directions:** every applied transformation corresponds to an intended and authorized one, and every intended and authorized transformation was applied exactly where required. The prepared conversion and the settled decisions are the basis. No persistent registry. Example the owner gave: six contextual conversions approved and five applied would pass every other check, leave no trigger, and the sixth would never be examined again.
- **The complete mapping of each reference:** an inserted reference identifies the intended element in its context: the specification, the original path where relevant, the kind of element, and the parent requirement where necessary. A matching title alone is not enough, because two specifications can hold requirements with the same title and two requirements scenarios with the same title. For a contextual conversion the inserted ID is that of the target established in the investigation and presented for approval. This verifies that the intended mapping was applied, not that the contextual reading was right.
- **`Before` as D171 says,** against the applicable starting state with declared prerequisites: one that matched still matches, one that did not match is untouched, and a mismatch that disappears only through the format-only transformation is reported.
- **An earlier delta is verified by meaning and content.** Every earlier operation has its counterpart, allowing for the agreed format transformations and the handling of rationales. The kind of operation, the intended target, the intended content, the reasons of removals and the existing dependencies are preserved. No operation or intended information is lost, duplicated, redirected or introduced without justification. Word for word allows for authorized changes of format such as the ID insertions of D171.
- **The inputs are still the ones examined** (D172).
- **Validation results are compared where a comparison is possible.** While specifications lack IDs, and for recognized earlier deltas, there may be no verdict before (D129). At least four cases are told apart: valid before and still valid; a changed verdict that needs an explanation; not assessable before and now valid; not assessable before and now showing a problem. A difference is not automatically called a newly exposed existing problem: the cause is established where the evidence permits, a fault of the conversion is told apart from an existing problem of integrity, and uncertainty is reported where the earlier state could not be assessed. A correct conversion is not suppressed because it reveals a problem. A fault that can be established from the prepared result is detected before the write.
- **The remaining need is verified,** accounting for what was identified and deliberately left: unresolved references and earlier changes left untouched (D170). A successful conversion of the agreed scope is told apart from the unqualified conclusion that the whole project is up to date. Unexpected remaining conversion work is not ignored silently.
- **The limits are reported where they mattered.** Deterministic verification cannot establish that a contextual reading or a judgment of historical provenance was right. The final report says so where such judgments were part of the actual conversion, stays proportionate, and carries no generic disclaimer for a purely mechanical upgrade.
- **Reused where practical:** the existing writing, comparison, resolution of references and validation. **Not introduced:** a second, historical Hive installation, a general semantic comparison, a mandatory independent review, further persistent infrastructure.

Links from other documents, confirmed by the owner on 2026-12-23 ([D174](../../docs/design/decisions.md#d174-links-from-other-documents-into-converted-specifications-2026-12-23)):

- **The upgrade reports potentially affected links and repairs none.** It modifies no README, documentation, roadmap, `idea.md`, `design.md`, `tasks.md` or other document outside its conversion scope. The user can ask for a separate repair by their project's actual documentation conventions.
- **Potential impact is told apart from confirmed breakage.** Not every anchored link into an affected specification breaks: `Purpose` and `Requirements` receive no ID, a specification can have IDs on some headings already, an explicitly defined anchor can stay valid, and renderers derive anchors differently. Without the project's rules for anchors, Hive reports candidates and does not claim that each will break.
- **A proportionate assessment before the go-ahead:** where practical, the Markdown files of the project with anchored links into specifications whose headings will change, as a total and per source file where useful, with the scope that was searched, so that the user sees which documents may need attention and roughly how much work follows.
- **Detection is lightweight and deterministic,** supported by the script where practical. The agent does not read the project's documentation for it. It runs only in an actual upgrade that changes headings of specifications, never in `status` or another skill.
- **Not introduced:** a general Markdown parser, renderer-specific infrastructure, searches of wikis, issue trackers or generated sites. Limits of the discovery are described in proportion, and no exhaustive coverage is implied.
- **Potentially affected links are no fault of the conversion** and do not keep the agreed upgrade from completing successfully.

Identities across branches, confirmed by the owner on 2026-12-23 ([D175](../../docs/design/decisions.md#d175-identities-across-branches-2026-12-23)):

- **The risk is explained before the conversion,** whenever the upgrade assigns permanent identities to existing elements that may be shared across branches: converted separately on several branches, the same work gets different IDs. This holds for living specifications and for an earlier change that exists on several branches, whose requirements, scenarios and operations would get different IDs even where the living specifications have theirs.
- **The recommendation:** convert the shared work once, integrate that conversion into the other branches, and convert what is specific to a branch there afterwards. It is conditional guidance for teams that work across branches, does not have to establish that other branches exist, and assumes no branching strategy.
- **No branch investigation.** The upgrade does not search other branches, fetch remote state or carry out any branch operation. Where the activity already has reliable evidence that the same shared work was converted elsewhere, it uses that and tells the user. Automatic discovery can be revisited when real use shows a need.
- **Independently assigned identities are not reconciled.** IDs stay random and permanent (D93). Where converted branches brought in inconsistent identities, the problems the existing checks establish are reported, and the user is told that reconciling them is outside the conversion scope. No equivalence is inferred from matching names or paths, no branch is chosen as authoritative, and no existing ID is rewritten to resolve a merge.
- **Following from the earlier decisions:** a delta specific to a branch is converted there by the ordinary rules once the shared conversion has arrived, and a merge that brings earlier files back can establish a new need.
- **An unresolved earlier reference does not by itself prevent otherwise safe conversion work. It is no exception to anything else:** the existing rules of validation and integrity hold wherever a change depends on an invalid, ambiguous or unresolved identity or reference.

Earlier forms, settled by decisions already made (owner's instruction of 2026-12-23 to resolve what they settle):

- **Which forms are recognized:** the installed format definitions and the files decide (D165). There is one earlier format, the one before IDs, with its three recognizable kinds of evidence (D169). A user who skipped updates needs nothing else.
- **An unfamiliar form** is reported and left untouched (D168).
- **How long a conversion stays available** is not decided now (D168).

Where the behavior is specified:

- `specs/skills/upgrade.md`, new: what the skill achieves.
- `specs/tooling/specification-tooling.md`: what the script recognizes, lists, verifies and writes. Its interface and how settled places are given to it are left to `design`.
- `specs/skills/activities.md`: the exception in `Who writes specifications`, and what every activity tells the user when a check it makes anyway reports an earlier format.
- `specs/specifications.md`: `Specification or delta in an earlier format` names the upgrade as the only way such files are converted.

Pending drafts that only add, confirmed by the owner on 2026-12-23 ([D176](../../docs/design/decisions.md#d176-pending-drafts-that-only-add-in-an-upgrade-2026-12-23), in the simplified direction it had agreed, by [D190](../../docs/design/decisions.md#d190-the-first-upgrade-converts-no-earlier-delta-and-completes-no-draft-2026-12-23)):

- **A draft establishes no need, and an upgrade completes none.** Three changes of the same form can be a finished definition, one still being written and an experiment.
- **No list of eligible changes and no inclusion in the conversion.** Where the project holds drafts, the user is told in a sentence that `assign <change>` completes one.
- **A reference by title and path inside a draft is still converted** (D171), which does not complete the draft.

Smaller points, confirmed by the owner on 2026-12-23 ([D177](../../docs/design/decisions.md#d177-what-the-script-takes-for-an-earlier-reference-and-smaller-points-of-the-upgrade-2026-12-23)):

- **`status` says how many established references by title and path there are.** The check of the whole collection names each with its place and what keeps it from being resolved. Contextual candidates lead to no recommendation.
- **A target that has no ID and gets none in the same conversion cannot be resolved.** One that gets its ID in the conversion is resolved by it.
- **The staging directory of a migration is not converted or changed** (D132).
- **Who leads the skill, and which personas take part,** is for `design`. `migrate` is a reasonable start.
- **A syntactic candidate alone establishes no reference by title and path.**

The boundary of a reference by title and path, confirmed by the owner on 2026-12-23 ([D178](../../docs/design/decisions.md#d178-the-boundary-of-a-reference-by-title-and-path-2026-12-23)):

- **Inline code followed in the same line by the path of a specification is such a reference only where the inline code is exactly the title of a requirement or scenario of that specification.** One element of that title: resolved. Several, or one without an ID that gets none in the conversion: unresolved and visible. None: no reference is established, and the path is read only in a conversion that is needed.
- **Accepted:** a real reference whose title was renamed or removed since is not found by the script. Found by reading, it is reported, kept as written, and not turned into a reference to the whole specification. With unchanged files the next run starts no reading; a new need may bring the place up again.
- **Accepted:** an incidental exact match is possible. No further machinery for it.

Specifications of a staged migration unit, confirmed by the owner on 2026-12-23 ([D184](../../docs/design/decisions.md#d184-an-upgrade-leaves-the-specifications-of-a-staged-migration-unit-alone-2026-12-23)):

- **While the staging directory of a migration exists, the living specifications at the paths of its deltas stay untouched,** whether the unit stands completely or in part.
- **The rest is converted where that can be done safely,** and what was left is reported with the reason.
- **A missing ID or an earlier reference in such a specification alone establishes no need that can be acted on.** It stays visible, and the project is not reported as up to date.
- **Recovery and cleanup stay with `migrate`.** The upgrade finishes, withdraws and cleans up nothing.
- **Validating a staging directory by name reports the comparison of content also while a living specification lacks IDs** ([D186](../../docs/design/decisions.md#d186-the-comparison-of-a-staged-unit-is-reported-also-while-specifications-lack-ids-2026-12-23)). The missing IDs are still reported, and it is said that the fit of the deltas was not assessed. Completion, projection and consolidation stay restricted, and withdrawing, discarding and cleaning up keep their safeguards (D140, D141). No new command.
- **`assign --living` stays available as decided, and is not presented as the way around this protection.**

A reference in a change that cannot be carried out, confirmed by the owner on 2026-12-23 ([D188](../../docs/design/decisions.md#d188-an-earlier-reference-in-a-change-that-cannot-be-carried-out-and-the-proportion-of-the-upgrade-2026-12-23)):

- **Where a pending change is a draft or does not fit, a reference by title and path in it is resolved against what the change starts from together with what it adds, and only where no operation of the change renames or removes anything in the specification named.** Otherwise it is established and not resolved, stays visible, and is not converted. An unrelated rename in the same specification delays the conversion. Accepted.
- **Proportion for the rest of the change:** a safe, visible limitation before machinery for a rare case; no infrastructure for future formats; an optional capability that proves disproportionately expensive is simplified or dropped on a recommendation.

What a conversion makes resolvable, confirmed by the owner on 2026-12-24 ([D195](../../docs/design/decisions.md#d195-a-conversion-takes-in-what-it-makes-resolvable-2026-12-24)):

- **A reference by title and path that is resolved only through the conversion belongs to the same conversion,** so that the next invocation finds nothing to convert, without an exception. One preparation, one summary, one approval and one write.
- **An explicit decision to leave a place as written is respected** ([D196](../../docs/design/decisions.md#d196-a-decision-to-leave-a-place-as-written-is-not-overridden-2026-12-24)): where the conversion makes a reference resolvable there, the conflict is said before anything is written, and nothing is written while the decision stands. A place the script left by itself, because it offered no usable element, is no decision.

Established constraints: `scripts/hive.py` needs only Python 3.8 and the standard library, and it carries out and reports while judgment stays with the skill (D67). IDs are assigned only by the script (D93).

## Exclusions

- Updating the plugin, and importing another framework's files with `migrate` (D165).
- Improving wording, and moving, splitting or merging specifications ([curation](../../ideas/specification-curation/idea.md)).
- Project version stamps, a registry of versions and a history of applied upgrades (D165).
- A compatibility scan at every skill invocation, and conversion on the way (D166).

## Findings

What Hive already does:

- [The tooling](../../specs/tooling/specification-tooling.md) reports missing IDs. On explicit request `assign --living` fills them in and changes nothing else. A damaged ID is preserved and reported. While any living specification lacks IDs, a change with deltas cannot be completed, validated, projected or consolidated. Reading, discussion, drafting, status and collection diagnostics continue. Changes without deltas are unaffected (D129, D131).
- Hive reports earlier deltas that modify, rename or remove. An addition alone can have the form of a current draft. Only `assign` completes drafts. If one delta cannot be completed safely, it changes no file of that change. A completed delta can still fail validation (D128, D129, D164).
- [Migration](../../specs/skills/migrate.md) leaves existing Hive specifications and changes intact. Specify how conversion in place fits [who writes specifications](../../specs/skills/activities.md#scenario-who-writes-specifications-scn-a5shaw35pers).
- Eight skills and `specify`'s reference `not-fitting.md` tell the user to ask for `assign --living`, and send an earlier delta to `specify` to be defined again from what holds now.

Cases that matter:

- A requirement names another by title and path. Adding IDs leaves that reference invisible to ID checks. Even a project whose headings all carry IDs may still have such references. An ordinary mention of a file need not be a reference to a rule.
- Two branches assigning random IDs independently can give the same rule different identities. A shared conversion would let both branches use the same IDs. A pending delta that exists only on one branch would still need attention there.
- An [old delta](../../plugin/docs/specification-format.md) can give a replacement statement without the original text. If another change has since altered the rule, copying today's text into `Before` can make an outdated change look current. The [earlier trial](../../ideas/specification-model/idea.md) reproduced the overwrite under the old format. Matching a name alone cannot establish what the author started from.
- In the earlier format, replacing a statement also replaced its rationale. Today a rationale has operations of its own. An omission in an earlier delta can leave the intended result unclear.
- A damaged ID, an unfinished draft or a valid requirement without an optional rationale can all occur in the current format. None by itself shows that an upgrade is needed.

For the earlier conventions see `plugin/docs/specification-format.md` at `08968a8`. For the comparison before and after Hive's own conversion see tasks 21, 23 and 24 in `changes/identify-specification-elements/tasks.md` at `7b3a662`. Adding IDs also broke Markdown links to headings in other documents. Those links are distinct from references between specification elements.

Found when the definition began, 2026-12-23:

- **Hive's own collection still holds earlier references, and no diagnostic reports them.** Task 23 showed that `specs/` with the IDs taken out is byte for byte what it was, so only headings changed. All 21 specifications have their IDs, and no sentence in them refers to anything by ID. Converting them is a later use of the finished skill, not part of this change (owner, 2026-12-23). A search for text in backticks that equals the name of a requirement or scenario finds 17 places, each read on 2026-12-23:

  | Kind | Places | Example |
  | --- | --- | --- |
  | Title and path, a reference | 2 | `specs/tooling/evaluation-coverage.md` line 87: "a run is valid as `Valid run` in `specs/tooling/evaluation-verdicts.md` says". The other: `Who judged`, `specs/tooling/evaluation-judgments.md` line 184 |
  | Title alone, a reference to an element of the same specification | 6 | `specs/tooling/evaluation-coverage.md` line 18: "detection is shown as `Detection` says, and execution is shown as `Execution` says". The others: `States of coverage` (line 177 there), `Grades` (`evaluation-verdicts.md` line 9), `Observations about quality` and `Judgments that differ` (`evaluation-judgments.md` lines 39 and 187) |
  | Title alone, the name of an element of the same specification, not a reference | 1 | `specs/skills/bootstrap.md` line 66: "`Verification` in `idea.md` names the tests". It means the section of `idea.md`; a scenario of that specification is called `Verification` |
  | Title alone, the name of an element of another specification, not a reference | 8 | `specs/skills/explore.md` line 63: "it does not use `Scope`, `Exclusions`, `Depends on`, `Findings`, `Verification` or `Open Questions`". Sections of `idea.md`; scenarios in `bootstrap.md` and `close.md` have these names |

  No title alone refers to an element of another specification. A path alone stands in 14 places, never as a reference to a rule: the Purpose of each of 12 skill specifications names `specs/skills/activities.md`, and the Purpose of `specs/tooling/evaluation-judgments.md` names two specifications.
- **No delta in the earlier format that modifies something exists anywhere.** Hive's seven were rewritten by hand in task 23. Their starting points were established from the Git history: the targeted specifications had not changed since the deltas were written. The fixture `stale-delta` got the `Before` its author saw (task 21).
- **Hive's conversion was verified by comparison:** the specifications without the IDs equal to the committed ones, the projected state without the IDs equal to the one saved before, each `Before` found word for word in the committed element. The earlier script was at hand in a second worktree. A user's project has only the installed one.
- **297 links to headings in `specs/` broke** when the headings got IDs, in documents outside `specs/`. Each was mapped to the new anchor of the same heading (task 24).
- **For `design`, not an approved mechanism (owner, 2026-12-23):** could the order of writing keep at least one deterministic trigger until the last file is replaced, for example by writing files that hold only contextual conversions before a file that holds a trigger? Assess whether that is practical and safe, in particular where newly assigned IDs are referred to across files: a retry must not give other IDs to targets whose references were already written. Where it brings disproportionate complexity or new risks to integrity, say what is traded. No unconditional recovery after a failure of the power is aimed at.
- **Inline code before the path of a specification stands in 15 lines of Hive's collection** (searched 2026-12-23). In two the inline code is the title of exactly one element of the specification named: the two references `Valid run` and `Who judged`. In twelve it is the name of a skill, in the Purpose of each skill specification before `specs/skills/activities.md`. In one it is another path, in the Purpose of `specs/tooling/evaluation-judgments.md`. No line holds inline code that by chance equals a title of the specification named.
- **Title-and-path references are not reported by any check today.** For other activities to see them as a trigger (D166), the check of the whole collection has to report them.
- The deltas of `factual-accuracy` hold no reference by title, title and path or path (searched 2026-12-23).
- `factual-accuracy` also has a delta for `specs/skills/activities.md`. It modifies the Purpose and adds four requirements. This change modifies one scenario of `Specification integrity` and adds one there. No element is altered by both, and neither needs the other.
- **For `design`:** `assign --living` stays as the tooling specifies it. It gives headings their IDs and converts no reference, so the status goes on reporting references by title and path after it. Whether the conversion builds on it, and what the skills that name it today tell the user, is settled there and in the implementation, by `Files in an earlier format` in `specs/skills/activities.md`.
- **A draft that is not completed and holds a reference by title and path** (examined 2026-12-23 at the owner's request): converting the reference and completing the draft are two things. The reference is converted with every other one, by D171, and the draft stays a draft, by D176. So the same draft establishes no need at the next run. A reference in a draft to an element that only the draft adds stays unresolved and visible, and alone starts nothing (D169, D177).
- **A specification of a staged migration unit that the conversion would change** was recorded here as not specified, with no case known. `design` found the case on 2026-12-23: a unit written completely with its cleanup outstanding, one specification holding a reference by title and path that the migration had written. With the ID behind the title the script reported the unit as holding content that differs, and `consolidate`, `withdraw` and the automatic cleanup no longer applied. Settled by D184 and D186.
- **A staged migration unit and an upgrade: which combinations are possible** (tried on 2026-12-23 in a throwaway project, before D184 and D186 were decided). With D184 the upgrade leaves the specifications of the unit alone and goes on with the rest. With D186 the last column of the third row no longer holds: validating the staging directory reports the comparison also while an ID is missing.

| State | What holds | Mutual waiting |
| --- | --- | --- |
| A specification of the unit stands exactly as staged | It has every ID, because only completed deltas are consolidated. It can hold a reference by title and path, or a place that may be a reference. The upgrade leaves it out; after the cleanup by `migrate` the ordinary upgrade converts it | None |
| Another specification of the project lacks IDs while a unit is staged, as after a merge | `validate` and `consolidate` of the staging directory are refused until every specification has its IDs, so `migrate` can neither finish the unit nor establish that it can be cleaned up. The upgrade converts that other specification and leaves the unit alone | None, because the upgrade goes on with the rest. An upgrade that waited for `migrate` would wait forever here |
| A specification of the unit itself lacks an ID, such as a scenario added by hand | It always differs from what is staged. The upgrade leaves it out, so the project stays held up as a whole (D129). `migrate` has the user resolve the difference (D140, D141), and is told to show it "as the script reports it": `validate` of the staging directory is refused while an ID is missing, and `status` says which specification differs, not where | **Here.** The user can still restore the staged text or discard the staged conversion, so nothing is locked for good, but `migrate` cannot show the difference |
| Nothing of the unit stands | No specification is protected: there is none at those paths | None |

## Open Questions

None
