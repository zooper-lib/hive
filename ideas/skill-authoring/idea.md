# Authoring and improving skills

## What and why

Make Hive's existing skills more precise, reliable, efficient and economical, and give this repository a reusable way to keep them so. The owner stated the goal on 2026-12-26 and restated its three parts on 2026-12-28:

1. **An authoring standard:** a practical methodology for writing, reviewing, improving and compacting skills. It defines what good skill instructions look like and the criteria they are judged by.
2. **A reusable authoring capability,** inspired by BMAD Toolsmith and reusing its suitable parts. It organizes and performs the work of analyzing, reviewing, improving and checking a skill.
3. **Its application to Hive's existing skills,** with `specify` first.

Deterministic tooling supports what can be done reliably without an agent's judgment. The three responsibilities stay distinct, and nothing is defined twice.

**Why.** The primary objective is the instructions themselves: precise, concise, readable by people and effective across coding agents. Smaller files and removed instructions are not the goal, and the methodology is not to become a large theoretical standard. Quality and reliability come before file size. What counts is the total effort to reach a correct result, including extra reads, generated output, retries, corrections by the user and avoidable returns to an earlier activity. The owner expects substantial room in how necessary information is expressed, structured and placed, and in simplifying working methods that are needlessly complex. The result is not to be a comprehensive document followed by thirteen improvement projects in which an agent reconstructs the procedure each time.

**The first two parts are built** by the change `establish-skill-authoring`, closed on 2026-12-29. The owner accepted the first version with its documented limitations. What holds stands in [the authoring standard](../../docs/authoring-standard.md) with its [guidance](../../docs/authoring-guidance.md), in the [skill-authoring](../../.agents/skills/skill-authoring/SKILL.md) skill, and in the specifications [Skill authoring](../../specs/product/skills/authoring.md) and [Skill improvement](../../specs/product/tooling/skill-improvement.md). This idea keeps the third part, the application to Hive's existing skills, and what the first version left open. **The next milestone is the systematic improvement of `specify`,** as the first full pilot of the methodology (owner, 2026-12-29). Its review was completed on 2026-12-29, and the owner agreed to one coherent revision of the working method. It was carried out in the change `revise-specify-working-method`, closed on 2026-12-30. What it left unresolved in the skill stands in [specify-after-the-revision](../specify-after-the-revision/idea.md). What the evaluation of that revision showed about the methodology, above all what it cost, stands under "What the evaluation of the revision cost".

**How to read this file.** Where a dated assessment and a decision differ, the decision holds. A section named in quotation marks that is not in this file, such as "Decided about the methodology" and "The first version of the capability", stood in the `idea.md` of the change. The reasoning behind the standard, the assessment of Toolsmith by component and the design are there too, readable at commit `4368369`: `git show 4368369:changes/establish-skill-authoring/idea.md`, and `design.md` and `tasks.md` beside it.

| Sections | What they hold | Status |
| --- | --- | --- |
| "`specify` is the first application" | Why `specify` comes first and what its improvement must not give up | Decided by the owner |
| "The pilot on `specify` (moved on 2026-12-29)" | Where the findings for the pilot went: what a run costs, where the opportunities are, what the cases can detect, which investigation is needed for which revision | Moved into the change `revise-specify-working-method`, closed on 2026-12-30 |
| "What the pilot on `specify` showed about the capability" | What the review of `specify` showed about the methodology and the capability, and what it left for the other skills | Open, nothing changed |
| "What the evaluation of the revision cost" | How large the evaluation was, what it brought, and what the methodology did not say about it | Open, nothing changed |
| "What the first trials left open" | Shortcomings and limits of the first version, what to watch in the pilot, where the evidence lies | Open |
| "Gaps found in `next` and `upgrade`" | Shortfalls of today's skills against their specifications, and passages worth considering | Open, nothing corrected |
| "Where the skills stand" | The state of the thirteen skills as looked up on 2026-12-26 | Findings |
| "The trial, assessed", "Proposed experiment with individual instructions" | Earlier assessments | Superseded or deferred, as each says at its top. Kept for their findings |
| "Later investigations and work", "Open Questions" | What is not settled | Open |

## `specify` is the first application (2026-12-28)

Decided by the owner. It stood under "Decided about the direction and the capability" until that section moved into the change.

**`specify` is the first pilot** (owner, 2026-12-28). The recommendation had been `fix`. The owner gives greater weight to the practical importance of the skill and to the value of the improvement to Hive. Improving the existing skills is the primary objective; developing and validating the methodology serves it.

- **Immediate practical value.** `specify` is among the most important and most used skills in the owner's work; `fix` is used considerably less. A product decision found and settled in specification can spare investigation, wrong assumptions, rework and returns in design, planning and implementation.
- **Breadth.** `specify` exercises what the methodology is to address: precise and economical wording; complex, interacting conditions; structural representations; professional judgment and degrees of freedom; Hive's own knowledge apart from what an agent already can; interaction with the user, recommendations and who decides; adaptive questioning and avoiding unnecessary questions; product completeness and the consequences of existing behavior; placement and loading on demand; orientation and continuity in longer sessions. A methodology developed on a simpler procedural skill might leave the problems of conversational, judgment-intensive skills undiscovered, and the owner prefers to meet them early.
- **Coverage.** `specify` has substantially more cases than `fix`. That results vary, graders sometimes differ and the coverage has significant limits is accepted: the trial may need more careful evaluation design and interpretation. `fix` would need investment in coverage first, so less total work with `fix` is not established.
- **Known opportunities.** Examining every requirement for the six aspects is an established responsibility; whether six individual answers per requirement is the most effective and economical way to fulfil it is open. Similar questions concern the order of decisions, adaptive questioning, repeated instructions, examples, references and completion criteria. These are candidates for investigation, not decisions to remove or weaken an instruction.
- **The responsibility of `specify`.** That design can begin is no sufficient evidence of a complete product definition. `specify` identifies and resolves the foreseeable product decisions within the agreed scope, with the relevant exceptions, consequences, dependencies and effects on existing behavior, without widening the scope unnecessarily. An optimization that saves context by silently passing unresolved product decisions or investigation to later activities is a regression.
- **Total effort.** What counts is the whole effort to a satisfactory product definition: the work the instructions cause, interventions by the user, unnecessary questions, repeated investigation and corrections, and where practical the consequences for later activities. What the trial measures is told apart from what stays an expectation. The size of `SKILL.md` is one dimension of the result.
- **Scope.** `specify` is examined as a whole, with its references and the relations between its parts. Not every passage has to be rewritten, and not in one operation. Whether one coherent revision or a sequence of related revisions gives the more useful and trustworthy result is to be determined; in either case the complete skill is the unit for judging its behavior.
- **Decided on 2026-12-29:** one coherent revision of the working method in one change, `revise-specify-working-method`, with completion as the first separately measured stage within it, then the broader revision, then an assessment of the resulting skill as a whole. The existing responsibilities of `specify` stay. That the order of its steps causes the observed weaknesses remains a hypothesis.
- **`fix` remains a candidate for a later application,** as a procedural contrast that could show whether the methodology transfers across families of skills. The sequence of later skills is not decided.
- **Three objectives, in this order:** improve `specify`; learn whether the methodology is practical and effective; gather evidence about the value of a dedicated authoring skill. The first pilot does not have to answer every interesting question.

## The pilot on `specify` (moved on 2026-12-29)

The sections "The pilot on `specify`, assessed" and "Investigations, and what they are a prerequisite for" moved into the change `revise-specify-working-method` when it was established on 2026-12-29. The change was closed on 2026-12-30. They are readable at commit `611007a`, `git show 611007a:changes/revise-specify-working-method/idea.md`, "Carried over from the idea `skill-authoring`". What the change left unresolved stands in [specify-after-the-revision](../specify-after-the-revision/idea.md), and what it showed about the methodology below.

## What the first trials left open (2026-12-29)

The capability was tried in seven sessions by hand, one for each situation. What was expected and observed is in [the report](../../docs/research/17-skill-authoring-trials/README.md). Here stands only what is still open.

**Shortcomings, each seen once, without an established cause.** Nothing was changed for them: the capability already asks for what was missing.

- A review put a correction to the maintainer without a text for it.
- The same review presented a passage as keeping the behavior although one condition had become narrower and another was added.
- An improvement made one passage worse. The session found and reported it itself.
- The text proposed for a missing instruction met the specification in the usual case. It left out where the agent looks, and what it says when it cannot tell.

**To watch in the pilot on `specify`.**

- Does each proposal that waits for a decision have its text, or is it said that the finding is not pursued?
- Does a passage presented as editorial keep every condition, also in a review where nothing is applied? The review that failed here had not opened `comparison.md`.
- Where an instruction is restored from the specification, does it also hold the guidance an agent needs to carry it out?
- Is a correction carried through to its end? The trials could not show it, because Claude Code refused to edit a skill file in a session that cannot ask.
- Is reading the whole guidance, 12 KB, worth it? All three sessions that worked on a skill did.
- Is `tests/tooling` run only where it is required? It took ten minutes of a session that had changed nothing but an idea.
- `specify` stands 2 bytes below its budget. A higher budget is a question for the owner only if what is read before the first action still exceeds it after the other improvements of the same work are counted.

**Not shown by the trials:** how often any of this happens; how a revised skill behaves; a large skill such as `specify`; several skills or a shared document in one request; a conflict with a pending change; a higher budget; an approved evaluation carried out by the capability; the way into a change through `specify`; behavior after a compaction; other coding agents; and whether an ordinary request starts `skill-authoring` in the owner's own sessions, where skills of other plugins are listed that also cover improving skills.

**Where the evidence lies.** Beside the repository, not in it: `hive-skill-authoring-trials-2026-12-29` with the event logs, the messages, and the state of each project after each turn (`runs/<session>/after<turn>`), and `hive-copies-2026-12-29` with the copies the sessions worked in. They are the only record of what the sessions did. Without them the report can no longer be checked, and the texts named below are lost.

**The ideas in those copies record agreements that nobody gave.** The replies in the trials were scripted. Where such an idea says that the owner agreed to or authorized something, that is no decision of the owner.

## What the pilot on `specify` showed about the capability (2026-12-29)

From the review of `specify` on 2026-12-29, the first use of the capability on a large skill. Observations of one session. Nothing in the capability, the standard or the guidance was changed for them (owner, 2026-12-29: kept for a later improvement of the methodology).

**What worked.**

- **The comparison by `comparison.md` paid for itself.** A separate reader compared the first drafts of the proposed texts with the skill and the specifications. It found differences beyond the ones named in all blocks but four, among them blocks presented as keeping the behavior. Without it the review would have repeated the shortcoming of the trials, a passage presented as keeping behavior that does not.
- **A first read found what the informed author had missed,** such as branches without a next move and pointers that do not match their file. The reader was not fully blind: it had the repository's agent instructions, the titles of the session's memory and the list of commits.
- **Reading the whole guidance** was worth it for a review of this size.

**What the capability did not provide.**

- **The recordings as a source.** The decisive findings came from tabulating recorded sessions: what was put to the user when, what was written before it was decided, in which order the checks ran. The capability's table of sources reaches recordings only through `evals/results.md`.
- **A kind for one sort of edit.** A clarification that is meant to change what agents do, where the instruction already complies with the specification and agents still depart from it, is neither editorial nor a defect of the instruction. The review treated it as part of the revision of the working method.
- **Texts for a whole skill in one answer.** The first assessment left texts owed, which is the trials' first shortcoming. A review of a whole skill produced more proposals than one answer could carry with their texts, and the owner had to ask for them.
- **A check of counts from scripts.** Two counts the review reported were wrong: a pattern matched a folder name as a command, and one session was assigned to the wrong case. The owner found both. A count from a script needs a look at one source before it is reported.
- **A warning against inferring reasoning.** The review inferred hidden reasoning from output tokens and visible characters. The owner rejected that. The recordings do hold a figure for thinking tokens for each turn; what they were spent on is not recorded.

**What the editorial stage came to.** For the whole of `specify` the review found three small edits that keep every obligation, and the owner classed one of them as a change of the working method. The value lay in the working method. Whether that holds for other skills is not known.

**Answers to "To watch in the pilot on `specify`",** as far as the review reached:

- Each proposal that waited for a decision had its text only in the second assessment.
- A passage presented as editorial did not keep every condition in the first drafts. The comparison showed it before the owner decided.
- The way into a change through `specify` was taken once, for `revise-specify-working-method`.
- `tests/tooling` was not run by the review, which changed no file.

**For the other skills.** The sentence that tells the user where a continued change stands has the same shape in `bootstrap`, `design`, `explore`, `implement` and `plan`. It names fewer things than What the user can understand [SCN-3YJFQN46WNNK] in `specs/product/skills/activities.md`. `specify` is brought to that requirement within its own change. Consistency across the skills is later work.

**Where the evidence lies.** Beside the repository, not in it: `hive-specify-pilot-assessment-2026-12-29`, with the reports of the two tabulations, the comparison and the first read, the scripts, and the first drafts of the proposed texts.

## What the evaluation of the revision cost (2026-12-30)

**The owner's finding:** the evaluation of the revision of `specify` was disproportionate. It used up almost a whole allowance of the subscription, and no further runs were allowed. It counts for the assessment of the methodology: a way of improving skills that costs this much for one skill cannot be applied to twelve more.

**What it was,** by the recordings of the four campaigns:

- 139 runs in 829 sessions with 5.4 million output tokens, for a revision that changed 5,501 bytes of instructions. The work of the session that ran the campaigns is not included.
- Graders wrote 59 percent of the output, more than the runs they judged.
- The design named 121 runs and about 290 turns. It came to 139 and 420. It also estimated 4.0 to 7.1 million output tokens for all four campaigns, with the grading as the larger part, and the total stayed within that. So the size was foreseeable and stood in the approved design. What was missing is a comparison of that sum with what the answers were worth, and what it means for the owner's allowance: the design says that this was not known.

**What it brought, and with how much of it**

| What was learned | What it took |
| --- | --- |
| The completion review changes the order of the work | Code decided it. In campaign 2 `validate` came first in every run with a delta, so the first few already showed it |
| The user is asked first which reading is meant | Three runs of one turn on each text |
| Examining before the reading does not find the missed points | Nine runs of the longest case. The first three on the revision showed the same points missing |
| Two possible regressions | The sweep of 25 cases, one run each. It could show failures and establish none, and it ended with a request for more runs |

**What the methodology did not say,** read in the authoring standard, its guidance, the `skill-authoring` skill with its reference on evaluation, `docs/testing.md` and `evals/README.md`:

- They ask for the effort to be shown and approved before runs. None asks for a limit on the whole change, or whether the answer is worth the effort.
- `docs/testing.md` says which cases fit which kind of edit, and nothing about how many runs an edit of that size or risk is worth.
- Nothing says which decision a run is to inform, and that a run whose result would change no decision is not made. The owner kept the whole revision with its weaknesses, so many results changed nothing.
- The design of this change said beforehand that small losses stay unsupported with one run for each case. The sweep was planned and carried out all the same, and nothing in the methodology asks to drop what cannot answer its question.

**Directions, not decided:**

- One limit for the whole change, agreed before the first run, in terms the owner can judge, such as hours of the allowance and not only tokens. Every later request names the sum so far.
- Cases that code decides first, and graders only where a decision hangs on their judgment.
- The smallest number of runs that could change the decision, then stop. No sweep by habit; existing recordings are read first.
- For an edit whose effect cannot be told apart from chance at an acceptable cost: decide by reading, say that it was not measured, and watch real use.

**Not known:** how much of it was needed. The baseline and the comparison between texts cannot be judged by what they found alone, and the repeated runs are the reason that anything can be said about the order of `None`.

**What else the pilot showed about the methodology**

- **The independent comparison of the texts paid for itself again.** In the two stages it found four obligations lost and one added that nobody had agreed, each before a run of that text. The runs would hardly have shown them.
- **The first read** of the final text found no dead end, and five points that stood in the text before.
- **The budget held** (39,399 of 39,400 bytes), after it had been raised by 5,500 bytes for this revision. The revision made the skill larger, not smaller.
- **Checks and tooling took their own share.** Checks in every campaign and the runner in the last one had to be corrected after a run had shown a fault.
- Whether the revised skill is better in real use is not known.

## Gaps found in `next` and `upgrade` (2026-12-29)

Found by the trial sessions, planted by nobody, and checked by reading against the skills and specifications as they stand on 2026-12-29. None was observed as a failure of an agent, except where it says so. Each departs from its specification, so it is a matter for `fix`, or for the improvement of that skill when it comes.

| Skill | Gap | Specification |
| --- | --- | --- |
| `next` | "Tell the user first" does not name references by title and path. No other `SKILL.md` than that of `upgrade` names them either; the references of the skills were not searched. The script's own output says part of it | `Files in an earlier format`, `specs/product/skills/activities.md` |
| `next` | Nothing asks for references the user can open | `Reference the user can open`, same file |
| `next` | A delta that does not fit for another reason than the two it names, such as one that was never completed, has no consequence and no skill. A session reproduced it with the script | None names the case. `design`, `plan` and `implement` send it to `specify` |
| `next` | "Who is working" says that it starts no other skill, "Complete" that it goes on with one at the user's word | `Another activity in the same session`, same file |
| `upgrade` | It keeps the user's answers in a log when a session stops early, and nothing tells the next run to look for it | `Log that is found`, same file |
| `upgrade` | Nothing says that uncommitted work which cannot be preserved safely is left untouched and that the user is told why. The skill says only that uncommitted work is kept. The script does not write when a file changed after the preparation; whether that covers what the clause means was not examined | `Uncommitted work`, `specs/product/skills/upgrade.md` |

**Texts worth considering,** in `hive-skill-authoring-trials-2026-12-29`. Most were written from versions with planted weaknesses, so compare them with today's text before anything is taken over.

- **Two passages a blind reader judged better than today's:** "Ticked boxes are not yet a verified change" in `runs/A/after1/plugin/skills/next/SKILL.md` and "Where it starts" in `runs/C/after1/plugin/skills/upgrade/SKILL.md`. The second has no place among its cases for a form the script does not recognize.
- **Proposed corrections for the gaps:** for the first three of `next` in `runs/A/after3/ideas/instruction-architecture/idea.md`, for the log of `upgrade` in `runs/C/after2/ideas/upgrade-instructions-follow-up/idea.md`. The fourth of `next` is corrected in the version of A named above. For the last of `upgrade` there is none.
- **Further proposals that concern passages of today's text:** in `runs/B/after2/ideas/skill-authoring/idea.md`, that the table in `next` names an activity before the comparison with the specifications is made (proposal 2), and that a change left out of the comparison is not reported as such (proposal 6). In the idea of C, two revisions of the working method of `upgrade`: Priya's part, which contradicts another passage, and a second preparation where no place needed an answer.

## The rework of `design` (2026-12-30)

The owner asked twice on this day for a comprehensive editorial rework of `design` with substantial compression, without evaluation runs. The baseline of both is `plugin/skills/design/SKILL.md` at commit `38f5961`. The skill has no references.

**The first rework left the size unchanged: 25,842 to 25,802 bytes.** It kept the tables and the examples word for word and gave chained obligations their own bullets. It was not committed. The second rework replaced it in the working tree.

**The second rework came to 23,156 bytes and 3,959 words, from 25,842 and 4,542:** 10.4% fewer bytes in the skill, and 8.1% fewer in what is read before the first action (33,100 to 30,414, of which 7,258 are the three persona definitions). The owner's aim was 25% to 35%. Four full drafts came to 24,777, 24,006, 23,488 and 22,909 bytes, and restoring what the comparison found cost about 250. What reading showed:

- The prose went from about 19,450 to about 16,500 bytes. The tables, the examples, the template and the frontmatter are about 6,700 bytes and hardly compress: their cells and sentences are conditions, formats or the output the skill teaches.
- Nearly every remaining phrase fails the deletion test of the authoring guidance: without it an agent could act earlier, on less, or on weaker evidence.
- Little belongs to one path only: pieces of 100 to 700 bytes. Moving one out saves about half of it in the skill and adds a file, a read and a case for the read that fails.
- What the usual path needs cannot move out: Usual path [SCN-P3CE0HMZCC62] in `specs/product/skills/activities.md` has it carried out with the skill and the starting personas alone.

**Applied, all in `plugin/skills/design/SKILL.md`:** every section reworded in shorter, direct sentences; "Hive's script" folded into "Where it starts", with its three failure cases as rows of the start table and `status <name>` and `validate <name>` named as the runs of every start; what `project <name>` prints said in step 1, where it is read; a question about behavior defined once, with four numbered actions, and no longer referred to by the heading of its section; the template of `design.md` in step 2, where the file is created, and the `### <Decision>` heading in step 3, where a decision is written; what the user gets for a decision as three numbered parts; what the user's account of today's software leads to as a table; the two things done after each decision as numbered steps; the completion criteria as a checklist inside numbered phases; `None` written "where the change has one"; the overview example now shows the question about behavior that its own rule asks for; the examples shortened.

**Left out as a restatement:** "so that the list does not live in the conversation alone", "Do not create one to have one" of the session log, "He facilitates" beside "The user decides", and what `status <name>` and `validate <name>` show. The comparison judged none of them a loss.

**How it was checked.** A separate agent compared the result with the baseline sentence by sentence and replayed two cases. It reported no lost rule, safeguard, condition, exception or format, and nine differences, all restored or corrected afterwards: three dropped reasons, the operation a design adds, the rule on a decision nothing changed, a numbered list in the overview example, the telling of a contribution, the limit of the orientation, and three phrases that were hard to follow. A second agent made a first read of the result. The corrections after both were not read again by a separate agent. No evaluation was run, so how an agent behaves with the shorter text is an expectation.

**What would shorten it further, not decided.** Each needs the owner's word.

| Proposal | Saves in the skill | What it changes |
| --- | --- | --- |
| Fold step 4 into "Complete": the two passes become the check, and the two criteria that repeat them go | About 700 bytes | The working method, and the number of steps the shape test expects. The walk became a step because the check after it was missed |
| Move the reopening of built work and the dependent change to `references/reopened.md`, as `specify` has it | About 350 bytes | Placement only, once it is settled whether the dependent change is bound to that condition, and what holds when the file cannot be read |
| Drop one example of each pair: the four answers or the overview, and "Enough, nothing changed it" | 400 to 650 bytes each | Guidance is weakened on the assumption that an agent manages without it. Needs a case before and after |
| Read the second half of the skill, from step 3 on, only when a decision is put | About 9,600 bytes before the first action, nothing in total | Agreed behavior: the usual path would no longer be carried out from the skill alone. A change from `specify` on |

**Taken back after the comparison,** because each changed what an agent does and none was agreed: the branch for a change without a significant decision placed before the overview, "of the change" in steps 2 and 4, a stricter wording on the question tool, a separate message for an incomplete design, and `references/reopened.md`.

**Departures from the specifications, found by reading and left as they are.** Each is a matter for `fix`:

| Gap | Specification | Text that would correct it |
| --- | --- | --- |
| The completion criteria name neither that no question is open in `design.md` nor that it is clear how the behavior will be verified | `Complete design`, `specs/product/skills/design.md` | Two more criteria: "`Open Questions` in `design.md` names no decision that is still to be made." and "It is clear how each requirement will be verified." |
| Evidence of a change without `tasks.md` has no form for reopening | `Design changed after work was built on it`, same file | "Without `tasks.md`, replace the entry under `Verification` in `idea.md` by the same `Reopened:` line." `specify` has this row in its reference |
| Nothing asks for a reference the user can open, in the form the agent is told to use for files | `Reference the user can open`, `specs/product/skills/activities.md` | The sentence `specify` has under its rule on references. Other skills were not examined for it |

Already recorded: the overlapping branches of "When the user says how the software works today" (above, decided for `fix`), the orientation on continuing (above, "For the other skills") and the persona the skill does not link (`ideas/instruction-architecture/idea.md`).

**Questions about the working method, not decided.** Both first reads met the first three.

- **Does the overview of step 2 end the turn?** "The user can correct the list" suggests it, and "Done when the user has seen" does not require it.
- **May the design go on with what depends on a question about behavior once the user answered it there?** "Design nothing that depends on it" and "do not ask again" pull apart. It belongs to [decisions across activities](../decisions-across-activities/idea.md).
- **A decision the user makes in the request, or a delegation given at the start,** is listed as open and put again when "`Decisions` stays empty" is read literally.
- **When is a pending change that depends on this one looked at?** The sentence stands inside the bullet on `tasks.md`, built work and evidence, and can be read as bound to that condition or as holding at any decision. The specifications name no dependent change. With that settled, the passage can move to a reference: about 450 bytes less in every first design. The text that was written and taken back:

  > **A decision changes what later work rests on:** `tasks.md`, built work or recorded evidence the change already has, or a pending change that depends on this one, which `related <name>` shows. Read `references/reopened.md` in full, then reopen only what no longer holds and tell the user what is affected. Do not replan.

  The reference held the two actions as a table, an example of a reopened task, and the two sentences on the dependent change. What happens when it cannot be read was not solved: leaving the files as they are keeps evidence that no longer holds.
- **Which requirements step 4 walks.** The skill says "each requirement and scenario of `project <name>`", which prints whole specifications. `Design is complete when the change can be built` says "every requirement of the change".
- **Step 4 asks whether the answers of step 2 still hold,** and step 2 says they are not kept. A later session has none.
- **Step 4 and "Complete" make two of the same checks in a row,** about 350 bytes. Folding them changes the number of steps the shape test expects. Not proposed: the walk became a step of its own because the check afterwards was missed.

**Met by the first reads and left:** what happens when a persona cannot be read; "the file that holds it" for a constraint that stands in a project guide; where a finding of step 1 goes before `design.md` exists; the rule to settle the expected load first beside an example that makes it a condition of the recommendation; that nothing records the conclusion that a change needs no design; that an incomplete design has no report of its own, and the table of what comes next no row for an open technical decision. The first read of the second rework met these in addition, each in the committed text too: a decision that is made is never taken out of `Open Questions` in `design.md`; the row "The code departs from a specified rule" names no action for the defect; the fallback for a script that cannot be run covers the start and not `project <name>` and `related <name>` in the later steps; the session log is deleted by a sentence under "When the session stops early" that "Complete" does not repeat; no row covers a request for a change that has no folder; "finding" has three meanings, so when Priya's definition is read is open.

### Third rewrite of `design`

The owner requested a further rewrite including corrections to the established behavior. The preceding notes describe the first two drafts. The current [skill](../../plugin/skills/design/SKILL.md) keeps the four steps, both review passes and the three starting personas. The owner wants to discuss the role of personas in a main session and possible separate sessions. No change to persona loading was agreed.

The text now distinguishes a change needing no design before creating a file, scopes short answers to what they settle, and keeps product questions open for `specify` even after an answer. It distinguishes conflicting sources, requires usable references and checks both verification and unresolved questions at completion. The [reopening procedure](../../plugin/skills/design/references/reopened.md) covers dependent changes and evidence without a plan. Step 4 reconstructs checks from current sources on resumption. The examples assume decisive prerequisites are known before recommending an alternative.

These are changes to the instructions. Agent behavior remains unverified. Compare with `38f5961`, including a change needing no design, an interrupted design, and invalidated verification without tasks. The earlier discussion of whether an overview requires a separate turn and how far to narrow the projection remains open.

## Where the skills stand (2026-12-26)

Looked up in this repository. The readings of what follows from the numbers are marked as such.

- **Twelve of thirteen skills stand at their budget.** `specify` reads 33,898 of 33,900 bytes before its first action, `design` 33,100 of 33,100, `improve` 13,097 of 13,100. Only `upgrade` has room (11,465 of 13,500). Source: `tests/instructions/test_plugin.py` and its output.
- **The skills grow with every change.** `specify/SKILL.md` had 22,093 bytes on 2026-12-13, after its rebuild, and has 27,095 now. Nine budgets were raised between 2026-12-14 and today, by 5 to 14 percent: `specify` from 30,100 to 33,900, `implement` from 18,800 to 21,500. The additions came with changes that each added rules, such as factual accuracy, element IDs and readable communication.
- **The standard was reachable from no instruction.** `AGENTS.md` did not point to the draft, so a session that edited a skill inside a change met only the rules for `plugin/` in `AGENTS.md`. The change `establish-skill-authoring` replaced the draft by [authoring-standard.md](../../docs/authoring-standard.md) and routes to it from `AGENTS.md`.
- **`specify` read against the draft standard, by reading only:** its exceptional routines already stand in four references, and it holds little that explains tools or general practice. Nearly all of it is Hive's own rules on the ordinary path. The first reading drew from this that the easy gains were taken and that more could only come from leaving rules out. The owner challenged that, and the samples below do not support it: it looked only at moving and cutting, not at how the rules are expressed.
- **The skills are written as dense prose.** Between 19 and 41 percent of each skill's bytes stand in paragraphs or list items longer than 300 characters, outside tables, quotes and code. Such a block usually holds several obligations. `bootstrap` has 20 of them, `specify` 18, `fix` 8. Counted with a script on 2026-12-26.
- **Four passages of `specify` rewritten on 2026-12-26,** in conversation only, with the intention of keeping the obligations. In full sentences with one obligation each, the size changed by −9 to +8 percent: the rule on references (523 to 494 bytes), the user's description of today's behavior as a table (473 to 509), what a question to the user contains (822 to 811), what is said as fact (1,562 to 1,414). Two fragment versions were smaller by 29 and 18 percent (523 to 371, 822 to 676). **These two are not comparisons with equivalent obligations.** The first had compressed qualifying phrases, and a more careful fragment version of 2026-12-27 still turned "is enough" into "only" (see "Expressing instructions"). The second was not examined again, and the same doubt applies to it. No expected saving follows from any of these figures. Four passages of one skill are a small sample.
- **A condition was lost between specification and skill.** `specify` says of a user's description of today's behavior: "The code departs from a specified rule: a defect, and the rule is not asked about again", and then "The specification says otherwise: name the place and ask whether a change is meant." When the user describes what the code does and the specification says otherwise, both apply. The scenario "Specification settles it and the implementation differs" in `specs/product/skills/activities.md` is narrower: the specification states the rule the user named, and the implementation does not follow it. Writing the branch out as conditions showed the difference. Whether an agent ever took the wrong branch is not known. The same two sentences stand in `explore` ("Where it starts") and in `design` ("When the user says how the software works today"). Kept for later work; the owner said on 2026-12-27 not to correct the skills during this exploration. What it illustrates: making the logic of a decision explicit can reveal a defect during authoring, before any evaluation. **Decided on 2026-12-29:** it is corrected as a defect of its own through Hive's `fix` skill, for `specify`, `design` and `explore` together, after the pilot on `specify` unless a concrete dependency needs it earlier. The review of `specify` confirmed by reading that `design` and `explore` hold the same sentence, "The code departs from a specified rule: a defect, and the rule is not asked about again." Proposed for the second branch, with the sentences before it unchanged: "The specification states the rule the user named, and the code does not follow it: a defect of the code, and the rule is not asked about again." The correction must not settle the open product question under "Later investigations and work": what holds when the specification agrees with the user and the implementation was not inspected.
- **What the tests can notice bounds what can safely be cut.** There are 112 evaluation cases. The reassessed coverage in `TESTING-ROADMAP.md`, most rows as of 2026-12-21, lists 68 scenarios in the part counted: 64 partial, 4 missing, none closed, and most without a valid run. Later changes added cases and that count was not redone.
- **Total effort is measured in part.** The evaluation batches record the context at the first message and the output up to it. The runner also reports for each turn of a run the context at its end, the output, the number of tool calls, Hive's files read with their bytes, and the seconds (`evals/run.py`, read on 2026-12-27; an earlier version of this bullet said less). Retries, corrections by the user and returns to an earlier activity are not recorded.

## The trial, assessed (2026-12-27)

**Status.** Superseded in its recommendation: it recommended `fix`, and the owner chose `specify` on 2026-12-28. It also treated a dedicated skill as something to decide after the trial, which sequence B replaced. Its table of what the cases of each skill can detect, the measured effort of three runs and the limits of any candidate stay valid as findings. No run was made for it.

**What the trial is to teach.**

| About | Questions | What would show it |
| --- | --- | --- |
| The skill | Does it reach the required result at least as reliably? With less effort, or with clearer decisions? | Matched runs before and after: verdicts, and context, output, tool calls and questions to the user. Logic and representation by reading |
| The methodology | Do the short criteria suffice for an author who has only them? Which were used, misapplied or missing, and how often was the detail needed? Does the division into kinds of edit hold? How many opportunities for a conscious revision does a real skill hold, and can they be put to the owner so that he can decide? What do the comparison and the first read find that the cases do not, and are their findings real? | Watching the authoring; the findings of the readings set against the runs |
| A dedicated skill | Which work recurred that the criteria do not carry: collecting the specification, the dependents and the cases of a passage, setting up a first read, presenting a revision, reporting the evidence? | The same authoring. Missing knowledge speaks for a document, a procedure repeated each time for a skill |

**Who does the authoring decides what the second and third row can show.** The session that developed the methodology knows its reasons. What it produces shows what the methodology can do, and not that the written criteria suffice. For that, at least part of the authoring is done by an agent with a fresh context that has what a later maintainer has.

**Where a run's effort lies.** Three recorded runs of 2026-12-27, one of each skill, read with the runner's report:

| Run | First request | Context at the end | Tool calls | Seconds |
| --- | --- | --- | --- | --- |
| `implement` | 24,679 tokens | 60,902 | 20 | 106 |
| `close` | 25,334 | 32,067 | 3 | 27 |
| `next` | 22,965 | 38,502 | 5 | 36 |

A skill of 14,000 to 22,000 bytes is, by an estimate from its bytes, about a fifth of the first request. In the `implement` run the context more than doubled through what the agent read and did. So a rework that only makes the file smaller can change little of a run's cost, and the larger part is what the skill makes the agent read, investigate and ask. Nobody has looked through the recordings for work a run did not need; `direct-start` of `specify` reading the format document it does not need, in some runs and not in others, is one recorded instance.

**What the present cases can detect.** Counted in the catalogs on 2026-12-27: own cases, then cases of a shared rule, then integration and end-to-end cases that start with the skill.

| Skill | Cases | Required behavior lost | Behavior wrongly withheld or added | The result | Last baseline |
| --- | --- | --- | --- | --- | --- |
| `implement` | 17, 2, 0 | Broad. A control task in the same run (D105) | By design: a tick wrongly withheld shows on the control | Decided by code for much: files and test runs. One turn, user absent | 2026-12-27, all passed. Being changed by `reopened-task-lifecycle` |
| `close` | 18, 1, 1 | Broad, by the state of the files | In part: a case that goes on beside cases that stop | As `implement`, short runs | 2026-12-25 and 2026-12-27, passed |
| `specify` | 17, 7, 3 | Broad | Several: a pair of clear and ambiguous agreement, nothing asked again, no step recommended that the change does not need | Graded conversation over several turns with a simulated user | 2026-12-25 and 26: `direct-start` passed, then failed; `multi-turn-confirm-deletion` failed both times on different assertions; graders differ on several |
| `fix` | 2, 1, 1 | One rich case: the order of the work, a cause shared by two places, the regression test failing without the correction. One case for the stop when the expected behavior is unclear. Six of fourteen scenarios had no case in the audit | None. Effort measures only | Decided by code for much. One turn, user absent | 2026-12-24: 13 of 13, then one failure put down to the measurement |
| `design` | 2, 4, 0 | Thin | A pair: a cheap lookup made, a costly measurement not made | Graded conversation | `behavior-arising-in-design` failed before and after |
| `next` | 4, 3, 0 | Moderate | Little | Read-only, short | 2026-12-27, passed. Being changed |
| `migrate` | 7, 0, 0 | Good for the cleanup | Met once by accident (D72) | Decided by code for much | 2026-12-26 |
| `explore`, `plan`, `review`, `bootstrap`, `improve`, `upgrade` | 2 to 4 own | Thin | Little | Mixed | Mixed |

**Limits that stay with any candidate.**

- One run of a case shows what happened once. Reliability needs repetitions, and those cost runs.
- Every case uses one small project, one model, one effort and one coding agent.
- The cases are short. Long sessions, compaction and real users are not in them.
- That a grader would notice a planted fault is shown for few assertions; most of the 68 scenarios assessed again in the roadmap are `partial`.
- One skill shows nothing about transfer: a skill that conducts a conversation and one that carries out a procedure put different demands on their instructions.
- Effort is comparable only between runs that reach the same point.

**Candidates, by what each could teach.**

| Candidate | For it | Against it |
| --- | --- | --- |
| `fix`, whole | A result that code decides, in one unattended turn, so effort to a correct result is measurable. Holds every kind of passage the methodology addresses: guidance of a method (reproduce, find the cause, "make it small"), an order, branches, safeguards the specification requires, personas, a report. Its investigation is the example the owner already tested the reasoning on. Changed eight times, the least hardened by evaluation of the central skills, so existing guidance is the most likely to be unexamined. Under no change now | Thin coverage: a rework needs three or four cases first, among them one where little investigation is right. Little conversation with the user |
| `implement`, whole | The best coverage in both directions, a fresh baseline, a result that code decides | Under change now. Most of its text was added for an observed failure and evaluated then, so there is less existing guidance to judge and less for the readings to find. Its tight budget must not be the reason |
| `specify`, whole or one step | Read in most work, the most conversation, causes already diagnosed: examples that show the opposite of their instruction | An unstable baseline and graders who differ: a result would be hard to read, and each run takes several turns. Better as the second application |
| `close` or `next` | Cheap, stable, conditions and exclusive paths | Mostly conditions and safeguards: shows representation and placement, little about how much guidance is needed |
| The branch on the user's description of today's behavior, in three skills | Small, a defect that reading establishes, a rule several skills state | Too small to show effort or a conscious revision. Stays recorded for later work |

**Decided otherwise on 2026-12-28: `specify` is the first pilot,** recorded under "Decided about the methodology". **The recommendation had been `fix` as a whole.** The trial then begins by covering what `fix` must do, which the roadmap lists as missing anyway and which stays useful. `implement` is the alternative where existing coverage is to count for more than the breadth of what is learned; `specify` follows once the method has shown itself where the result is measurable. What is not shown by `fix`: guidance for a conversation with the user, and loading on demand, of which `fix` has none.

## Proposed experiment with individual instructions

**Status.** Deferred by the owner on 2026-12-26 and outside this idea. Kept so that it is not proposed again as new.

Deferred by the owner on 2026-12-26 and outside this exploration. Kept as written.

Use temporary variants when it is unclear which instruction helps. Keep the task, project facts, model, host, permissions and grading fixed. Run each variant in fresh contexts. In the draft standard's example, give every variant a pass followed by a pending retry. Score the verdict and disclosure separately.

| Variant | Instruction added | What to observe |
| --- | --- | --- |
| A | Give the task, records and required report format. | Does the agent already select the pass? Does it mention the retry? |
| A + B | “Use the last completed attempt for the verdict.” | Does the verdict improve? Does the agent now omit the retry? |
| A + B + C | “Report any later pending attempt separately.” | Does the report include the retry while preserving the correct verdict? |

This sequence tests C in the presence of B. If it matters whether C would suffice alone, try A + C. Repeat uncertain results before attributing a difference to a sentence. Check the coherent, complete skill on the same case and a nearby case where a later completed failure must override the pass. Keep the variants in testing. They imply no runtime modules or extra reads.

This experiment has not been run. Whether a dedicated authoring skill helps a maintainer more than the draft standard alone is a separate question.

## Later investigations and work

Each is taken up when the work it belongs to requires it.

- **For the application to `specify`:** done in the change `revise-specify-working-method`, closed on 2026-12-30. Its investigations and their staging are readable as "The pilot on `specify`" above says.
- **How the evaluation of a reworked skill is laid out,** a question for the technical design of that work: which cases, how many repetitions, what counts as a difference. What was laid out for `specify` stands in `design.md` of the closed change `revise-specify-working-method` (`git show 611007a:changes/revise-specify-working-method/design.md`), and what it cost under "What the evaluation of the revision cost".
- **Whether the short criteria and the capability work in an agent's hands.** The first trials show that they can, once each and on small skills with planted weaknesses. The pilot is the first real application. That the adapted Toolsmith passages do in Hive what they do upstream, and that an agent opens each reference at its moment, stay expectations.
- **Whether the capability should write or change evaluation cases and checks.** The owner left this out of the first version, to be reconsidered from practical experience.
- **Repeatable cases for the capability itself.** The evaluation runner cannot start a skill that is not in the plugin: `setup` in `evals/run.py` refuses the case, the first turn sends `/hive:<skill>`, and the project is built from fixtures. The trials were set up by hand. If they come to be repeated regularly, that is the moment to decide whether the runner should support it.
- **A script that compares a skill before and after a revision,** for headings, link targets, code spans, frontmatter and sizes. The owner decided on 2026-12-29 against one in the first version. It is reconsidered when a benefit is demonstrated, such as less repeated work or more consistent coverage; a regression is not required. What could be reused from Toolsmith's `scripts/cut_check.py` is listed in the change's `design.md`, "No comparison script in the first version".
- **`fix` as a later application,** as a procedural contrast that could show whether the methodology transfers. The sequence of later skills is not decided.
- **Creating new skills** with the same principles. Toolsmith's `discover.md` and its approaches are the material to look at then. Material adapted into `plugin/` would raise a question the origin record leaves open: the plugin is self-contained, so its notice would have to stand there too.
- **Compaction in practice:** what an agent still has after one, whether it notices what is missing, what other coding agents do, and whether reliable recovery of instructions is more effective than placing every important instruction near the beginning. Observed once: `explore` came back whole. A focused investigation needs the owner's separate approval. No mechanism is decided.
- **Whether the size budget should follow what a run actually reads,** once procedures can stand in files.
- **The budget test reports only the first skill over its budget** (2026-12-31, change `scenarios-where-they-capture-something`). `test_what_is_read_before_the_first_action_stays_within_its_budget` in `tests/instructions/test_plugin.py` asserts inside its loop, in the order of `NEW_SHAPE`. With four skills over their budgets it named only `plan`, and the others were measured by hand with `wc -c`. Whether it should report all of them was not decided.
- **What holds when the user describes today's behavior, the specifications agree and the code was not inspected.** Neither the skills nor `specs/product/skills/activities.md` say. It is a question about Hive's product behavior, found while a branch of `specify`, `explore` and `design` was examined.
- **Outside this idea by the owner's word:** [generating skill instructions at runtime](../dynamic-skill-generation/idea.md), and experiments that add or remove individual instructions step by step.

## Open Questions

- Are the gaps in `next` and `upgrade` corrected through `fix`, or together with an improvement of each skill?
- For `design`, which remaining questions about its working method warrant a change after the [third rewrite](#third-rewrite-of-design)?
- Which skill follows `specify`? `fix` remains a candidate as a procedural contrast. The sequence of later skills is not decided.
