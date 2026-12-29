# Authoring and improving skills

## What and why

Make Hive's existing skills more precise, reliable, efficient and economical, and give this repository a reusable way to keep them so. The owner stated the goal on 2026-12-26 and restated its three parts on 2026-12-28:

1. **An authoring standard:** a practical methodology for writing, reviewing, improving and compacting skills. It defines what good skill instructions look like and the criteria they are judged by.
2. **A reusable authoring capability,** inspired by BMAD Toolsmith and reusing its suitable parts. It organizes and performs the work of analyzing, reviewing, improving and checking a skill.
3. **Its application to Hive's existing skills,** with `specify` first.

Deterministic tooling supports what can be done reliably without an agent's judgment. The three responsibilities stay distinct, and nothing is defined twice.

**Why.** The primary objective is the instructions themselves: precise, concise, readable by people and effective across coding agents. Smaller files and removed instructions are not the goal, and the methodology is not to become a large theoretical standard. Quality and reliability come before file size. What counts is the total effort to reach a correct result, including extra reads, generated output, retries, corrections by the user and avoidable returns to an earlier activity. The owner expects substantial room in how necessary information is expressed, structured and placed, and in simplifying working methods that are needlessly complex. The result is not to be a comprehensive document followed by thirteen improvement projects in which an agent reconstructs the procedure each time.

**The first two parts are built** by the change `establish-skill-authoring`, closed on 2026-12-29. The owner accepted the first version with its documented limitations. What holds stands in [the authoring standard](../../docs/authoring-standard.md) with its [guidance](../../docs/authoring-guidance.md), in the [skill-authoring](../../.agents/skills/skill-authoring/SKILL.md) skill, and in the specifications [Skill authoring](../../specs/skills/authoring.md) and [Skill improvement](../../specs/tooling/skill-improvement.md). This idea keeps the third part, the application to Hive's existing skills, and what the first version left open. **The next milestone is the systematic improvement of `specify`,** as the first full pilot of the methodology (owner, 2026-12-29).

**How to read this file.** Where a dated assessment and a decision differ, the decision holds. A section named in quotation marks that is not in this file, such as "Decided about the methodology" and "The first version of the capability", stood in the `idea.md` of the change. The reasoning behind the standard, the assessment of Toolsmith by component and the design are there too, readable at commit `4368369`: `git show 4368369:changes/establish-skill-authoring/idea.md`, and `design.md` and `tasks.md` beside it.

| Sections | What they hold | Status |
| --- | --- | --- |
| "`specify` is the first application" | Why `specify` comes first and what its improvement must not give up | Decided by the owner |
| "The pilot on `specify`, assessed", "Investigations, and what they are a prerequisite for" | What a run costs, where the opportunities are, what the cases can detect, which investigation is needed for which revision | Findings, current. The plan of stages is not decided |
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
- **`fix` remains a candidate for a later application,** as a procedural contrast that could show whether the methodology transfers across families of skills. The sequence of later skills is not decided.
- **Three objectives, in this order:** improve `specify`; learn whether the methodology is practical and effective; gather evidence about the value of a dedicated authoring skill. The first pilot does not have to answer every interesting question.

## The pilot on `specify`, assessed (2026-12-28)

**Status.** `specify` is decided as the first application. The findings here stay current and are for that application: what a run costs, where the opportunities are, what the cases can detect, how an improvement is told from variation. The plan of stages and the division into four changes were proposed before sequence B and are **not decided**; the owner did not settle them. Each investigation named here is undertaken when the improvement it belongs to requires it. No run was made for it; the figures come from recordings of 2026-12-25 and 26 kept beside the repository in `hive-communication-evaluation-2026-12-25`, read with `evals/run.py report`.

**What a run of `specify` costs.** `SKILL.md` has 27,095 bytes, its four references 13,923, the three definitions read at the start 6,803.

| Case | Runs | Turns | Output in the first turn | Output in the whole run | Context at the end |
| --- | --- | --- | --- | --- | --- |
| `direct-start` | 5 | 3 to 4 | 7,962 to 9,748 tokens, 86 to 101 seconds | 18,447 to 20,501 | 56,309 to 60,330 |
| `underlying-decision-first` | 4 | 3 to 6 | 6,887 to 9,300 | 14,714 to 27,899 | 54,202 to 70,022 |

- The first request has about 27,000 tokens; by an estimate from its bytes, the skill is about a quarter of it.
- Before the user sees the first message, the agent writes 7,000 to 10,000 tokens of output and takes a minute and a half. What of that is needed was not read out of the recordings.
- The same case took three turns in one run and six in another, and its output differed by a factor of 1.9, on texts of the skill that differed little. The simulated user is part of that variation.
- So a smaller file changes little of what a run costs, and an effect on effort has to be large, or be seen in what the agent did, to stand out from the variation.

**Where the opportunities are.** Found by reading the skill, its references and its specification. Each is a candidate to examine; none is a decision to remove or weaken anything.

| Kind | Opportunity | Basis |
| --- | --- | --- |
| Wording, representation, placement: behavior kept | An instruction that stands after the action it governs: the work from the three sides after the reading it has to shape (step 2); "first answer what you can from the specifications" after the table and example of the walk (step 4) | Read |
| | Dense passages that carry several conditions: the rule on references under `What holds throughout`, the recommendation in step 5 in six sentences, the third criterion of `Complete`, the orientation in a table cell of `Where it starts` | Read |
| | The branch on the user's description of today's behavior, whose cases overlap | Read, established earlier |
| | Step 3 holds the template, where behavior goes, how a rule is referred to, the form of a requirement and the rules on a rationale in one run of text: 4,200 bytes, of which about 3,200 are templates. The templates are required in the skill (`Formats in the skill`), and the delta template is an identical passage | Read |
| | References by position ("step 2", "as 'Who is working' describes") and working terms never introduced as terms ("the three sides", "the walk") | Read |
| | Step 5 is the largest part, 17 percent, and holds what failed most in the last campaign: the recommendation and the first message | Read, and the results |
| The working method: a conscious revision | The walk: six written answers for every requirement, and again for each requirement an answer touches. The six aspects are required; the written answers are the method (D69) | Read. Cost and benefit not measured |
| | What happens before the first message: the look, the work from the three sides, the reading | Measured as output; its content not read |
| | The same investigation asked for in several places: `project <name>` whole in the walk and at completion, `related` in three steps | Read |
| | The order of the five steps: the draft is written before the questions named in the reading are settled. The specification does not prescribe the order; D69 does | Read |
| | Five examples, 2,500 bytes. Agents reproduce their form closely, so each is an instruction in effect | Read |
| | Recognizing a decision as the user's, and an effect on existing behavior. In `multi-turn-confirm-deletion` the assertion on it failed on 2026-12-11, passed after a correction, and failed again on 2026-12-24 and 25; in the run of 2026-12-24 the agent did not see that the new requirement contradicts an existing scenario. `underlying-decision-first` took an undecided point for granted on 2026-12-26. The results say "the cause is not known". Corrected on 2026-12-29 for the contradicted scenario, with part of the cause established (`evals/results.md`, "The regression of `specify` with a pending change"); `underlying-decision-first` is still open. This is the responsibility the owner named, and the most valuable target for reliability | The results. To be diagnosed from the recordings before anything is changed |
| Established behavior: a delta | What holds when the user describes today's behavior, the specifications agree and the code was not inspected | Read, recorded earlier |

The specification of `specify` fixes outcomes and leaves the method open in most places: it requires the six aspects, the question worked on before it is put, the reading confirmed, the completion criteria and the formats in the skill. The five steps and their order, the written answers and the persona method come from D69 and D70. So most of what could change the working method needs the owner's agreement and no delta.

**To be solved in this pilot** (owner, 2026-12-29): `specify` writes `None` before its completion criteria have been checked, in most of the runs examined. One attempt at the wording did not help and was taken back. The evidence, the attempt, an untested hypothesis and an idea for a case are in [instruction-architecture](../instruction-architecture/idea.md), "`None` before the final review".

**What the cases can detect.** 27 cases start with `specify`, and one handover from `fix` ends in it. Compiled from the catalogs, `evals/checks.py`, [the results](../../evals/results.md) and the roadmap by a separate agent, and checked against the sources at four places.

- **No graded run exists on the present text of the skill.** The last graded runs, of 2026-12-26, came before the last change of wording. Eighteen of the 28 cases have no run since the cases themselves were changed on 2026-12-19, most of them since 2026-12-11 to 16 on an earlier skill.
- **Most assertions rest on a grader.** Code decides 7 of the 21 of `direct-start` and one to three in six other cases. The roadmap records that detection by a grader was shown for no assertion of the `specify` rows.
- **Completeness is asserted through planted gaps, not through the walk.** About twelve cases plant something the agent has to find: a missing rule, an overlapping change, a contradicted rationale, a question an answer creates. For `Cases examined` the roadmap records "no test" for who may, the states, the limits, failure and existing data, and the one assertion on an affected behavior passes on any one case. So a revision of the walk could lose cases and no case would notice.
- **Unnecessary work is asserted where it is a question.** Many assertions fail a question that was already answered or decided, a question an answer made moot, and an artifact or step the change does not need. Nothing counts questions, turns or confirmations, and the only extra read that fails is the format document.
- **Where results varied, by cause as recorded:** what the agent did (the format document read in three of six runs; requirement names; recognizing a decision); how graders judged (they differ on several assertions of `direct-start`, `underlying-decision-first` and `multi-turn-confirm-deletion`, and one recording was graded differently on two days); assertions a grader calls subjective; and the simulated user, who is the same model. "The verdicts alone mislead in both directions."
- **No rule for the number of repetitions** stands in `docs/testing.md`. It says that repetition tells a persistent change from variation and that a result describes the observed sample.

**Telling an improvement from variation.** Proposed, not decided.

| What the pilot claims | How it can be known | What it takes |
| --- | --- | --- |
| The text is clearer: order, logic, representation | By reading | A reader who checks it. No run |
| Behavior is kept | A large loss shows in one run per case; a small one does not | Cases whose assertions code decides or that passed steadily; the present text run first |
| A behavior got better | Only against a known rate of failure on the unchanged skill | A few target behaviors, the same conditions on both sides, several runs each, and the size of effect the number can show said beforehand |
| A run costs less | Up to a fixed point that no simulated user reaches | The first turn: its output lay between 7,962 and 9,748 tokens in five runs of `direct-start`. Turns and whole runs vary too much |

- **A flipped verdict counts only with its mechanism:** the recording shows the changed behavior that the edit was to produce.
- **Variation that is not the skill's is taken out where it can be:** replies of the user fixed in the brief, code in place of a grader for the target assertions, two judgments of one recording where a grader decides.

**One revision or stages.** Assessed; the recommendation is stages by kind of change, with the whole skill as the unit each time it is evaluated.

| Way | For it | Against it |
| --- | --- | --- |
| One coherent revision | Interactions are handled once; fewest runs | Edits that keep behavior and revisions of the method arrive in one difference: a loss or a gain cannot be traced, and the owner agrees to revisions on a text he sees for the first time |
| Stages by kind: first the text with behavior kept, then the working method, then anything that needs a delta | Each stage has one claim and the evidence that fits it. The first shows whether the short criteria serve ordinary maintenance at depth. The method is judged on a text already cleared, against a baseline of that text | More runs. A passage may be reworded and then revised |
| Stages by part of the skill | Small steps | The parts depend on each other, and it comes close to the experiments with single instructions that are deferred |

**Before any stage: a diagnosis from the existing recordings,** without a run. What the first turn's output consists of, what the walk produced and found, and what preceded each failure to recognize a decision. It decides which passages are candidates for the method and keeps the first stage from polishing what the second replaces.

**What each stage gives the three objectives.**

| | The skill | The methodology | A dedicated skill |
| --- | --- | --- | --- |
| Diagnosis | Causes in place of guesses | Whether opportunities found by reading match what runs show | None |
| The text, behavior kept | Clarity; an effect on behavior is an expectation | Whether an author with a fresh context works from the short criteria: which he used, misapplied or missed, how often he needed the detail, what the two readings found | Which work he had to organize himself each time |
| The working method | The valuable part: reliability of the definition, effort of the first turn and the walk | Whether a conscious revision can be put to the owner as the change, its basis, benefit, risk and coverage | Whether presenting and checking a revision is a procedure worth packaging |

**Divided over Hive's own process.** Proposed, not decided. The idea stays in `ideas/` and each change takes its part.

1. **The short criteria and the detail,** written from the decisions here: [authoring-standard.md](../../docs/authoring-standard.md), [authoring-guidance.md](../../docs/authoring-guidance.md) and the pointer in `AGENTS.md`, built by the change `establish-skill-authoring`. Nothing in `plugin/` changes, so no evaluation. They stay provisional until the pilot has used them.
2. **The text of `specify`,** behavior kept. No delta, as for every change that preserves established behavior. Its design holds who authors and the evaluation; the runs need the owner's approval there.
3. **Coverage of what the walk must find,** as cases for `Cases examined`, with a baseline on the unchanged skill. It can run beside the second and has to precede the fourth.
4. **The working method of `specify`.** Each revision agreed with the owner; D69 revised where the steps change; a delta only where a requirement changes.

**What the first pilot is to answer, and what is accepted as open.**

- To answer: whether a rework by the criteria keeps what `specify` does, as far as the cases can tell; whether the known failure and the effort of the first turn can be traced to instructions and improved; whether the criteria and the two readings are usable.
- Accepted as open: a rate of reliability; the effect on design, planning and implementation, which stays an expectation; long sessions and compaction; other models and coding agents; transfer to a procedural skill, for which `fix` remains.

## Investigations, and what they are a prerequisite for (2026-12-28)

From the assessment "The reusable capability, reassessed", whose other parts moved into the change.

**Which investigations are prerequisites, and for what.**

| Investigation | Needed for | When | Risk without it |
| --- | --- | --- | --- |
| The diagnosis of the recordings: the work before the first message, what the walk found, what preceded a decision not recognized | A revision of those parts of the working method of `specify` | When that revision is undertaken | The revision is a guess at a cause the results call unknown |
| Cases for what the walk must find | A revision of the walk | Before it | Lost cases that nothing notices |
| A run of the present text | Any claim from runs that behavior was kept | When a rework is evaluated | The claim rests on reading alone |
| Repetitions and their number | A claim that a behavior got better | With that claim | A difference that cannot be told from variation |

None of them is needed to define or build the capability.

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

## Gaps found in `next` and `upgrade` (2026-12-29)

Found by the trial sessions, planted by nobody, and checked by reading against the skills and specifications as they stand on 2026-12-29. None was observed as a failure of an agent, except where it says so. Each departs from its specification, so it is a matter for `fix`, or for the improvement of that skill when it comes.

| Skill | Gap | Specification |
| --- | --- | --- |
| `next` | "Tell the user first" does not name references by title and path. No other `SKILL.md` than that of `upgrade` names them either; the references of the skills were not searched. The script's own output says part of it | `Files in an earlier format`, `specs/skills/activities.md` |
| `next` | Nothing asks for references the user can open | `Reference the user can open`, same file |
| `next` | A delta that does not fit for another reason than the two it names, such as one that was never completed, has no consequence and no skill. A session reproduced it with the script | None names the case. `design`, `plan` and `implement` send it to `specify` |
| `next` | "Who is working" says that it starts no other skill, "Complete" that it goes on with one at the user's word | `Another activity in the same session`, same file |
| `upgrade` | It keeps the user's answers in a log when a session stops early, and nothing tells the next run to look for it | `Log that is found`, same file |
| `upgrade` | Nothing says that uncommitted work which cannot be preserved safely is left untouched and that the user is told why. The skill says only that uncommitted work is kept. The script does not write when a file changed after the preparation; whether that covers what the clause means was not examined | `Uncommitted work`, `specs/skills/upgrade.md` |

**Texts worth considering,** in `hive-skill-authoring-trials-2026-12-29`. Most were written from versions with planted weaknesses, so compare them with today's text before anything is taken over.

- **Two passages a blind reader judged better than today's:** "Ticked boxes are not yet a verified change" in `runs/A/after1/plugin/skills/next/SKILL.md` and "Where it starts" in `runs/C/after1/plugin/skills/upgrade/SKILL.md`. The second has no place among its cases for a form the script does not recognize.
- **Proposed corrections for the gaps:** for the first three of `next` in `runs/A/after3/ideas/instruction-architecture/idea.md`, for the log of `upgrade` in `runs/C/after2/ideas/upgrade-instructions-follow-up/idea.md`. The fourth of `next` is corrected in the version of A named above. For the last of `upgrade` there is none.
- **Further proposals that concern passages of today's text:** in `runs/B/after2/ideas/skill-authoring/idea.md`, that the table in `next` names an activity before the comparison with the specifications is made (proposal 2), and that a change left out of the comparison is not reported as such (proposal 6). In the idea of C, two revisions of the working method of `upgrade`: Priya's part, which contradicts another passage, and a second preparation where no place needed an answer.

## Where the skills stand (2026-12-26)

Looked up in this repository. The readings of what follows from the numbers are marked as such.

- **Twelve of thirteen skills stand at their budget.** `specify` reads 33,898 of 33,900 bytes before its first action, `design` 33,100 of 33,100, `improve` 13,097 of 13,100. Only `upgrade` has room (11,465 of 13,500). Source: `tests/instructions/test_plugin.py` and its output.
- **The skills grow with every change.** `specify/SKILL.md` had 22,093 bytes on 2026-12-13, after its rebuild, and has 27,095 now. Nine budgets were raised between 2026-12-14 and today, by 5 to 14 percent: `specify` from 30,100 to 33,900, `implement` from 18,800 to 21,500. The additions came with changes that each added rules, such as factual accuracy, element IDs and readable communication.
- **The standard was reachable from no instruction.** `AGENTS.md` did not point to the draft, so a session that edited a skill inside a change met only the rules for `plugin/` in `AGENTS.md`. The change `establish-skill-authoring` replaced the draft by [authoring-standard.md](../../docs/authoring-standard.md) and routes to it from `AGENTS.md`.
- **`specify` read against the draft standard, by reading only:** its exceptional routines already stand in four references, and it holds little that explains tools or general practice. Nearly all of it is Hive's own rules on the ordinary path. The first reading drew from this that the easy gains were taken and that more could only come from leaving rules out. The owner challenged that, and the samples below do not support it: it looked only at moving and cutting, not at how the rules are expressed.
- **The skills are written as dense prose.** Between 19 and 41 percent of each skill's bytes stand in paragraphs or list items longer than 300 characters, outside tables, quotes and code. Such a block usually holds several obligations. `bootstrap` has 20 of them, `specify` 18, `fix` 8. Counted with a script on 2026-12-26.
- **Four passages of `specify` rewritten on 2026-12-26,** in conversation only, with the intention of keeping the obligations. In full sentences with one obligation each, the size changed by −9 to +8 percent: the rule on references (523 to 494 bytes), the user's description of today's behavior as a table (473 to 509), what a question to the user contains (822 to 811), what is said as fact (1,562 to 1,414). Two fragment versions were smaller by 29 and 18 percent (523 to 371, 822 to 676). **These two are not comparisons with equivalent obligations.** The first had compressed qualifying phrases, and a more careful fragment version of 2026-12-27 still turned "is enough" into "only" (see "Expressing instructions"). The second was not examined again, and the same doubt applies to it. No expected saving follows from any of these figures. Four passages of one skill are a small sample.
- **A condition was lost between specification and skill.** `specify` says of a user's description of today's behavior: "The code departs from a specified rule: a defect, and the rule is not asked about again", and then "The specification says otherwise: name the place and ask whether a change is meant." When the user describes what the code does and the specification says otherwise, both apply. The scenario "Specification settles it and the implementation differs" in `specs/skills/activities.md` is narrower: the specification states the rule the user named, and the implementation does not follow it. Writing the branch out as conditions showed the difference. Whether an agent ever took the wrong branch is not known. The same two sentences stand in `explore` ("Where it starts") and in `design` ("When the user says how the software works today"). Kept for later work; the owner said on 2026-12-27 not to correct the skills during this exploration. What it illustrates: making the logic of a decision explicit can reveal a defect during authoring, before any evaluation.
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

- **For the application to `specify`:** the diagnosis of the existing recordings (the work before the first message, what the walk found, what preceded a decision that was not recognized) before those parts of the working method are revised; cases for what the walk must find before the walk is revised; a run of the present text before any claim from runs that behavior was kept; repetitions with a claim that a behavior got better. The staging of that work is not decided. See "The pilot on `specify`, assessed".
- **How the evaluation of a reworked skill is laid out,** a question for the technical design of that work: which cases, how many repetitions, what counts as a difference. "The pilot on `specify`, assessed" holds what is known for `specify`.
- **Whether the short criteria and the capability work in an agent's hands.** The first trials show that they can, once each and on small skills with planted weaknesses. The pilot is the first real application. That the adapted Toolsmith passages do in Hive what they do upstream, and that an agent opens each reference at its moment, stay expectations.
- **Whether the capability should write or change evaluation cases and checks.** The owner left this out of the first version, to be reconsidered from practical experience.
- **Repeatable cases for the capability itself.** The evaluation runner cannot start a skill that is not in the plugin: `setup` in `evals/run.py` refuses the case, the first turn sends `/hive:<skill>`, and the project is built from fixtures. The trials were set up by hand. If they come to be repeated regularly, that is the moment to decide whether the runner should support it.
- **A script that compares a skill before and after a revision,** for headings, link targets, code spans, frontmatter and sizes. The owner decided on 2026-12-29 against one in the first version. It is reconsidered when a benefit is demonstrated, such as less repeated work or more consistent coverage; a regression is not required. What could be reused from Toolsmith's `scripts/cut_check.py` is listed in the change's `design.md`, "No comparison script in the first version".
- **`fix` as a later application,** as a procedural contrast that could show whether the methodology transfers. The sequence of later skills is not decided.
- **Creating new skills** with the same principles. Toolsmith's `discover.md` and its approaches are the material to look at then. Material adapted into `plugin/` would raise a question the origin record leaves open: the plugin is self-contained, so its notice would have to stand there too.
- **Compaction in practice:** what an agent still has after one, whether it notices what is missing, what other coding agents do, and whether reliable recovery of instructions is more effective than placing every important instruction near the beginning. Observed once: `explore` came back whole. A focused investigation needs the owner's separate approval. No mechanism is decided.
- **Whether the size budget should follow what a run actually reads,** once procedures can stand in files.
- **What holds when the user describes today's behavior, the specifications agree and the code was not inspected.** Neither the skills nor `specs/skills/activities.md` say. It is a question about Hive's product behavior, found while a branch of `specify`, `explore` and `design` was examined.
- **Outside this idea by the owner's word:** [generating skill instructions at runtime](../dynamic-skill-generation/idea.md), and experiments that add or remove individual instructions step by step.

## Open Questions

- In which stages is `specify` reworked: one coherent revision, or stages by kind of change with the whole skill as the unit each time it is evaluated? "The pilot on `specify`, assessed" recommends stages by kind and a diagnosis from the existing recordings before any stage. The owner has not decided this, and neither the division into changes proposed there.
- Are the gaps in `next` and `upgrade` corrected through `fix`, or together with an improvement of each skill?
- Which skill follows `specify`? `fix` remains a candidate as a procedural contrast. The sequence of later skills is not decided.
