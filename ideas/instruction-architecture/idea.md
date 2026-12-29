# Instruction architecture

## What and why

Change how Hive's runtime instructions are structured and delivered, so that an agent carrying out an activity has what it needs in the skill it was started with, is taught a working method rather than mainly told what must not happen, and no longer does by hand what a program can do.

The aim is a framework that is more effective and becomes simpler as it does so. It is not a redistribution of the present instructions.

## Problems to solve

1. **Too much is read before the first action.** A skill requires 10,700 to 18,900 words up front: itself, up to eight shared documents and its personas. The skills hold 257 links into shared documents, and one judgment often needs three documents at once.
2. **The shared documents are rule books.** `artifacts.md` (6,151 words, 37 KB) does about nine jobs and defines states largely by what does not follow from them. Every skill loads all of it.
3. **Method is thinnest where judgment is hardest.** `debugging.md`, `improve`, `fix` and the task loop of `implement` teach how to work. `specify` and `design` mostly name what the result contains. The walk that would produce a complete artifact ("go through them one by one") stands in the final review as a check afterwards.
4. **Instructions have accumulated as responses to single failures.** Examples: the "Read first" paragraph in twelve skills, "having read is not applying" in eleven, the conditional read in `communication.md`, the wording of the announcement in `review`.
5. **Deterministic work is done by hand.** Validating a delta, the projected state, consolidation, the stale check and the rollback of a failed closing are prose procedures.
6. **A small change has no proportionate path.** It takes `specify`, `implement` and `close`, in practice three sessions and about 46,000 words of instructions.
7. **Hive cannot assess work that belongs to no change.** `review` accepts only the work products of a change; `improve` starts from a single finding.

## What was found

### Independent assessment (2026-12-12)

Made from `plugin/` before any evaluation record was read.

- Worth keeping: the separation of intent, specification and implementation; living specifications and deltas; state read from the artifacts; open questions that block; evidence for completion; the distinction between established, delegated, assumed and accepted as a hypothesis; `verification.md` and `debugging.md`; the persona definitions; the cause table of `improve`; "deriving is not inventing" in `migrate`.
- The rule on what an answer establishes is Hive's most important one and sits in the middle of `questioning.md`, which six skills do not read at the start.
- The check that agreed behavior is in the specifications is defined separately in `design`, `plan`, `implement`, `next` and `close`.
- A change without `tasks.md` records outstanding work as `Reopened:` lines under `Verification`, a mechanism five files have to explain.
- Found while using Hive on itself: `explore` invites further sections in `idea.md` and names none of the reserved headings. A section called `Findings` that held research results was counted as findings of the idea.
- Found while using Hive on itself: `close` asks for the user's explicit decision before it deletes uncommitted artifacts, and the owner commits himself. Closing work that was done in one session therefore takes a round trip.

### Corroborated by Hive's own records

From `evals/results.md` and `docs/design/`, read afterwards.

- The "Read first" paragraph answers a tool limit: read together with another document, `artifacts.md` was cut in 33 of 45 contexts of batch 4.
- Adding sentences did not change behavior where it was measured: 7 of 10 failures with a clarifying sentence and 7 of 10 without; an added line in `design` changed 0 of 3.
- `design` decided behavior inside a delegation of technical details in 6 of 6 runs, although its final review has a step written for exactly that.
- Two of the four defects corrected in D66 were definitions that existed twice and had drifted apart.
- The same model writes the cases, plays the user and grades, on one sample project.

### Comparative research (2026-12-12)

Source of BMAD-METHOD 5b9138e, OpenSpec 0512477, Spec Kit 425e9b1, Superpowers 522986d, mattpocock/skills 26fa27a, and AI-DLC 1cab9fe in outline. Design evidence and maintainers' own records, not measurements of outcomes.

- None has shared rule documents that a skill reads up front. The text for one activity is 100 to 3,500 words (BMAD about 7,000 over a whole path, one step at a time). AI-DLC, with an always-loaded protocol of 14,900 words, is the exception and records cutting it back.
- Repetition is deliberate and common. BMAD turned shared review prompts back into local copies. OpenSpec generates shared blocks into every skill.
- Uncontrolled repetition drifts: contradictions between Spec Kit's commands, a reviewer persona in Superpowers that "drifted independently". Where it is controlled, a check in the repository keeps the copies equal.
- What Hive states as prose about artifacts, the others mostly carry in templates and in scripts.
- Method is taught with examples, limits and completion criteria. Superpowers and Pocock record that prohibition is the weaker form and keep it for failures of discipline.
- Small work is triaged inside the activity where it enters, or given a path that creates everything in one pass.
- Hive is stricter than all of them about who decides and about not trusting earlier work. Part of their lightness is bought with weaker guarantees, so their sizes are no target.
- Scripts bring a dependency: BMAD stops without `uv`, Spec Kit maintains each script three times, OpenSpec has code that merges deltas and still tells the agent to merge by hand.

## Settled

Decided by the owner on 2026-12-12, with the reason given.

| Decision | Reason |
| --- | --- |
| The instruction architecture is improved on its own account. That its volume and distribution cause the reliability failures is a working hypothesis, not an established cause | The architecture is worth improving whether or not the hypothesis holds |
| Every activity stays independently executable and does not assume that an earlier activity was carried out correctly | A repeated instruction and an independent integrity check are different things |
| Several activities do not require several sessions | Small changes are to be handled in proportion, without giving up necessary responsibilities |
| Deterministic operations are done by scripts: status, validation, the projected specification state and consolidation. They are to be working capabilities. Python 3.8 or later without external dependencies is acceptable for now. Where Python is missing, a manual fallback stays, without the full procedures repeated across the skills | Supporting scripts do not conflict with a runtime-independent architecture |
| A single definition per rule is not a general principle for instructions. Skills are self-contained and understandable alone; repetition on purpose is acceptable | Instructions are not code. The earlier emphasis on removing redundancy and centralizing is seen as part of the problem |
| Direction: self-contained skills, supported by references, templates, generated blocks and scripts where these bring a real benefit. These are one direction, not alternatives | Supported by the comparative research |
| Neither extracting a shared passage nor wording it identically is mandatory | Different activities may have to state one principle differently as part of their method |
| The work starts from what each activity has to accomplish reliably. An existing mechanism or guarantee is not preserved merely because it exists | The objective is effective working methods |
| An activity that alters something stays responsible for identifying pending changes it may affect, also changes that concern other capabilities. The method is proportional, not exhaustive | The responsibility is necessary; only the effort is in question |
| Limitations found when using Hive on itself are met by reconsidering the responsibilities of existing skills, in preference to a new skill | |
| Independent improvements that are agreed are delivered one by one and do not wait for the whole redesign. The larger changes are specified and designed from this concept | Progress; and a broad set of conversational instructions is no basis for a correct implementation |
| `specify` is the first skill in the new shape (2026-12-12) | It is where every change enters, and the proportionate path for a small change depends on it |
| Intentional copies are kept directly in `plugin/`. A consistency test covers the passages that are explicitly meant to stay identical. Identical wording is not enforced for every shared principle. A build system is deferred until there is a demonstrated need (2026-12-12) | The simplest means that keeps deliberate copies equal; no machinery before it is needed |
| The redesigned skill gets a working method of its own. Shortening or rearranging the existing instructions is not the aim. The findings of the comparative research are put to practical use. Its intended behavior and outcomes are defined before it is implemented (2026-12-12) | Method is thinnest where judgment is hardest |
| In `specify`, straightforward proposals may be confirmed together. Grouping depends on complexity, consequences and relationships, not merely on whether the agent sees alternatives. Significant or complex decisions are discussed alone. One confirmation is an efficient path, not a limit (2026-12-12) | Proportion for small changes without giving up who decides |
| Session logs are optional in `specify`: kept when a substantial activity is interrupted and working context is not in the artifacts, never to satisfy the process (2026-12-12) | They are useful for resuming, not as a requirement |
| Persona definitions are not loaded up front. The perspectives are part of the working method, and a persona is used where its expertise adds value. No artificial participation and no mandatory announcement (2026-12-12). Revised on 2026-12-13, see the two rows below | |
| A skill in the new shape keeps recognizable professional identities, an appropriate leading persona, and proactive contributions from other personas whenever their perspectives add meaningful value. No mandatory participation, no theatrical role-playing, no artificial rounds. The working method is corrected in preference to further rules and checks (2026-12-13, D70) | The row above was to reduce overhead, not to remove identities or collaboration. The first rebuild read it as removal |
| The lead's full persona definition is read at the start of a skill in the new shape. A persona is described once, in its definition, and a skill holds no shortened portrait. Other definitions are read when that persona is needed to contribute meaningfully. Collaboration is part of the method and tied to no step; it includes challenging the lead. No formal introductions, no artificial discussion (2026-12-13, D70) | The additional context is justified by the importance of the persona's professional identity |
| Evaluation assertions that test a deliberately replaced mechanism are reconsidered against the new behavior and not kept because they exist (2026-12-12) | |
| A size limit of 20,000 bytes for a skill is not an established constraint until its necessity is verified. It must not drive the skills back toward indirection (2026-12-12) | The claim comes from another framework's records |
| The redesigned `specify` is exercised in practical development before the same architecture is applied to the remaining skills. The twelve skills are not rewritten at once (2026-12-12) | Learn from actual use |
| No paid evaluation without approval. No return to single instruction changes each followed by an evaluation batch | |
| The improvements of `specify` are extended to all skills, in families and not skill by skill: one common specification of what every activity does, then four changes, each specified first, measured on the existing cases before and after, and delivered on its own. `specify`'s method and persona instructions are not copied; each activity gets its own. Token consumption and instruction footprint are quality requirements of the whole framework (2026-12-14, D72) | Practical use of `specify` on Movie Night showed the improvements. Twelve investigations and approval cycles are not wanted |
| Evaluation runs on the owner's subscription are authorized for this work. No separately billed access (2026-12-14) | |

## Required outcomes

- An agent can carry out the main path of an activity from the skill it was started with.
- The skills teach how the work is done, most of all in `specify` and `design`.
- Status, validation, projected state and consolidation give the same result every time and are tested.
- A small change can be carried through in one session.
- The guarantees Hive keeps are kept on purpose, each by a means that suits it.
- Hive gets smaller as it gets more capable.

## Proposed, not accepted

Put forward in the discussion. Several were announced as "proceeding unless you object"; that is not an acceptance.

**Principles a skill carries out.** Behavior is decided by the user, the project's knowledge or a delegation, and is written in the specifications. Nothing that matters is decided silently. Done means shown by a check that was carried out. What was agreed and where the work stands is in the repository. An activity checks for itself what it builds on. The project's rules apply, and effort follows the change.

**What each activity has to achieve.**

| Activity | Reliable result |
| --- | --- |
| `explore` | The user can decide what happens to the idea, and the idea stands without the conversation |
| `specify` | Every statement of behavior goes back to a decision; the cases beyond the expected path are covered; the definition fits the living specifications and pending changes; what is undecided is visible |
| `design` | The significant technical decisions, made openly with reasons and grounded in the code as it is; behavior untouched |
| `plan` | Tasks a fresh session can carry out, each with a check that could fail, covering every requirement and decision |
| `implement` | Code that does what the specifications say, each task shown by a check that ran; departures visible |
| `review` | Findings from a context that did not produce the work, each dismissed or recorded |
| `close` | The living specifications are exactly the old ones with the deltas carried out; nothing lasting is lost; the change is gone |
| `fix` | The cause found, corrected where it starts, shown by a reproduction that failed and now passes |
| `improve` | The cause of a finding and the smallest correction to the project's knowledge or checks, or none |
| `next` | A true picture of where things stand and what can be done |
| `bootstrap`, `migrate` | Intended existing behavior written down with what it rests on; the same meaning in Hive's format |

**Shape of a delivered skill.** One file, complete for its main path, with nothing to read before the first action except the definition of the persona who leads (D70). Steps that each end on a criterion that can be checked, with an example where the judgment is hard. Rare paths in references named at the step that needs them. Sizes are reported, not limited; see "Settled".

**Source apart from what is delivered.** Deferred by the owner on 2026-12-12 until there is a demonstrated need; see "Settled". Until then copies stand in `plugin/` and a test keeps the passages equal that are meant to be identical.

**Shared blocks** only for what has to be worded identically: file layout and section names, how a question is recorded, how the script is called, where a discovery goes back to.

**Templates** for `idea.md`, `design.md`, `tasks.md` and a delta, embedded in the skills that create them.

**Mechanisms to change or drop.**

- The separate final review becomes the completion criteria of the method; `None` stays as the sign-off.
- The behavior check defined in five skills becomes each activity's own entry check, in its own words.
- Outstanding work is always a task; `Reopened:` under `Verification` goes.
- Session logs stay, without the handover procedures.
- The workarounds listed under problem 4 go.

## Rejected

| Approach | Why |
| --- | --- |
| One foundation document of definitions that every skill reads | Withdrawn after the research: no inspected framework does it, always-loaded text grows, and no skill would be understandable alone |
| A core of a fixed size, such as 1,500 words | Size follows from responsibilities |
| A single definition per rule as a general principle | See "Settled" |
| Reducing the look at pending changes to those with a delta for the same capability | The responsibility stays, also across capabilities; the method becomes proportional |
| A new skill for assessing existing work | Existing responsibilities are reconsidered first |
| A check of the basis of each decision, mandatory independent review, a clarifying sentence on necessary consequences, a line in `design` naming behavior as a kind of its own | Tested in the reliability investigation without sufficient benefit (D66). Not proposed again in other words |

## Actionable work

In the order it can be delivered. Each is a change of its own.

1. **Done (2026-12-12): specification tooling, and the skills use it.** Change `add-specification-tooling`, closed on 2026-12-12; decision D67; specification `specs/tooling/specification-tooling.md`. `plugin/scripts/hive.py` with `status`, `validate`, `project` and `consolidate`; eight skills use it; validation at every use replaced the stale check as its trigger; `close` no longer works out, compares and puts back living specifications by hand. It added more instruction text than it removed (51 lines against 22): the gain is in what each run does, not in size. Not verified in an installed plugin or by an evaluation.
2. **Done (2026-12-12), change `add-related-changes`, closed on 2026-12-12, decision D68: a method for the look at pending changes.** Say what was altered, find where the pending changes name it, read those places, tell the user which changes were looked at. The search is the `related` command of the tooling; `close`, `fix` and `specify` use it. On the fixture project it finds a contradicting change for another capability, but only when given a word of the behavior, not from the names in the delta alone. Limit: a change that relies on the altered behavior without any of the searched words is not found. Not evaluated with an agent.
3. **Done (2026-12-12): `specify` in the new shape,** change `redesign-specify`, closed on 2026-12-12, decision D69. Specified in `specs/skills/specify.md`. The working method and where each element comes from are in D69 and in the Git history of the change's `design.md`. About 3,150 words read before the first action instead of about 14,000; a working method in five steps; three references for rare paths; a test for the two passages meant to be identical. Not evaluated with an agent.
4. **Done (2026-12-13 to 2026-12-14): `specify` used in practice.** The condition was: no further skill is rebuilt until the redesigned `specify` has been used in real development and what that shows is recorded here: where the reading in step 2 helps or gets in the way, whether the walk finds what matters, how grouped confirmation is used, whether a log was ever needed, and whether the skill's size causes trouble.
   - **Shown by practice (2026-12-13):** the skill talks like a generic coding agent. No visible lead, no contribution from Cora, no persona challenging or proposing on its own; asked for explicitly, the collaboration was there and was substantially richer. The redesign had dropped the lead and the participants together with the up-front reading. Finding: `docs/research/findings/persona-collaboration-regression.md`; requirements: D70; corrected in the change `restore-persona-collaboration`, closed on 2026-12-13: structure verified, behavior not. Whether the user can now tell who leads, and whether a view of Cora or Tilda arrives unasked where it matters and stays away where it does not, is what the next use has to show.
   - **Shown by practice (2026-12-14, owner):** with D71 the Movie Night sessions showed meaningful improvements in proactive persona collaboration, adaptive questioning, consequence analysis and session continuity. The unauthorized decision recorded in `docs/research/findings/decision-authority-reliability.md` occurred in the same use and stays open.
5. **The remaining skills, in four families (D72).** Each family is one change with the same sequence: inventory of the decisions the previous texts carried out, specifications, baseline runs, cases brought in line, rebuild, the same runs again.
   1. **Deciding: `explore`, `design`, `plan`.** Change `rebuild-deciding-activities`. It also adds the common specification `specs/skills/activities.md`, the runner `evals/run.py` and the footprint budgets in the tests. State and results: the change's `tasks.md` and batch 12 in `evals/results.md`. **Built, measured and closed on 2026-12-14.** Context at the first message fell by 30 to 45 percent, the lead's judgment and the colleagues' contributions carried over, and three checks the previous skills performed were lost in the first rebuilt version and found only by the baseline cases. For the next families: a check that moves to a later step, or loses a step of its own, is listed beside the decisions before the rebuild, and its case is run first. The delegation failure of `design` is unchanged.
   2. **Building: `implement`, `fix`.** Change `rebuild-building-activities`. **Built, measured and closed on 2026-12-14** (batch 13): 35 to 50 percent less context, every existing case passes, and the case in which rules agreed only in `Scope` were built now passes 3 of 3 where it failed 3 of 3. `Reopened:` under `Verification` is kept; removing it is a change to established behavior and would need the owner's decision. Still without a case: an implementation continued across two sessions.
   3. **Concluding and assessing: `close`, `review`, `improve`, `next`.** Change `rebuild-concluding-activities`. **Built, measured and closed on 2026-12-14** (batch 14): 25 to 50 percent less context, no shared document read at the start. Two regressions of the first version corrected (`close` on evidence older than later work; `improve` showing the proposal only in the log), and `close` closes a purely technical change again. The announcement in `review` and the miss of `next` in the overview are unchanged and stay recorded failures.
   4. **Adopting: `bootstrap`, `migrate`.** Change `rebuild-adopting-activities`. **Built, measured and closed on 2026-12-14** (batch 15). Up-front reading fell from 124,000 and 102,000 bytes to 26,500 and 20,300. Three earlier failures no longer occur in the blind comparison, and nothing that passed before fails. `migrate` saves only 10 to 15 percent of context where it converts pending changes, because it reads the specification format for the delta operations.
   5. **After the last family (D73).** Change `reduce-shared-documents`: five shared documents removed, `knowledge-discovery.md` reduced to `delegated-investigation.md`, the remaining three made to stand on their own, fourteen rules that stood only in a removed document stated in the skills that need them, and `specs/skills/specify.md` reduced to what is distinct. Shared documents fell from 100,200 to 26,400 bytes beside the persona definitions. Results: batch 16. Still open from this item: what a compaction means for skills above the documented 5,000 tokens.

## Open after the delivered increments

Carried over when a change was closed, so that it does not live only in the Git history.

Unresolved, and candidates for later work:

- `explore` invites further sections in `idea.md` and names none of the reserved headings (`Findings`, `Open Questions`, `Verification`, `Depends on`). A section called `Findings` with research results was counted as 17 findings. Either `explore` names the reserved headings, or `status` should not be the only place where this shows.
- The skills themselves have no specifications. `specs/tooling/specification-tooling.md` is the first living specification of this repository; what a skill must reliably accomplish is written only in this concept's proposals. The first skill in the new shape is the occasion to specify one.
- This repository has no agent instructions of its own, so every Hive activity run here starts without knowing where decisions (`docs/design/decisions.md`), the changelog rules and the tests are.
- Using the tooling made the instructions larger, not smaller (51 lines added, 22 removed in `plugin/`). Scripts reduce the work and the risk of a run. They do not reduce what is read up front; that needs the new shape of the skills.
- `close` wants the user's explicit decision before it deletes uncommitted artifacts. For work done in one session this costs a round trip and two commits. Whether that is the right price is open.

Verification that is still missing for the tooling (D67). No evaluation is planned for it alone; it is to be covered when an evaluation is run for another reason, and by real use:

- that an agent finds the script through the relative link and runs it from an installed plugin, in Claude Code and in Codex;
- how agents follow the changed instructions in `specify`, `bootstrap`, `migrate`, `implement`, `design`, `plan`, `next` and `close`, the manual fallback included;
- Windows, and a system without Python 3.
- how agents apply the method for the look at other pending changes (D68): which words they search for, and whether they read the places found;
- how agents follow `specify` in the new shape (D69). What was verified is structure: links, identical passages, script commands, the shape of the skill, and by reading that the specification's scenarios have their place in it. The behavior of an agent that follows it, and the working method itself, are not verified. Every recorded result for `specify` belongs to the previous skill.

Found while using the rebuilt `specify`:

- A rebuild can drop an established decision without naming it: the `design.md` of `redesign-specify` listed "the list of participants" among what goes, and D32 and D33 went with it. When a skill is rebuilt, the decisions its previous text carried out are named, each as kept, carried differently or revised.
- No case of `evals/specify` asserts anything about personas, so no evaluation would have shown the loss.
- `plugin/docs/personas.md` is reachable from no skill in the new shape. What a rebuilt skill needs of it has to stand in the skill.
- **The compaction limit, checked on 2026-12-13.** Claude Code's documentation ([skills](https://code.claude.com/docs/en/skills.md), "Skill content lifecycle"; [context window](https://code.claude.com/docs/en/context-window.md), "What survives compaction") describes it, in tokens and not in characters: after a compaction the most recent invocation of each skill is attached again with its first 5,000 tokens, all re-attached skills share 25,000 tokens, the most recently invoked come first, and the start of the file is what is kept. The documentation advises putting the most important instructions near the top of `SKILL.md`. No setting for the cap is documented. "20,000 characters" appears nowhere in it; it is a conversion of 5,000 tokens.
  - What this means for Hive is an estimate, not a measurement: at 3.5 to 4 characters per token, `specify` (22,093 bytes) is about 5,500 to 6,300 tokens and would lose its end after a compaction: part of step 5, "Complete", "When the session stops early" and "Not part of this activity". Before "Who is working" it was at about 4,700 to 5,400, so already at the edge. `migrate` (18,807), `close` (18,113) and `review` (17,702) are in the same range.
  - Not established: the exact token count of any skill (no tokenizer was run), that the cap applies to plugin skills as to others (the documentation does not say otherwise), whether documents a skill told the agent to read survive (they are ordinary file reads, not skill content), and Codex, whose documentation names no limit on a skill's body. No local reproduction: the installed Claude Code is a compiled binary that could not be read for the constant, and observing a real compaction needs a paid session.
  - The quotations were read through a summarizing fetch and are close to the pages' wording, not checked letter by letter.
  - No skill was shortened or rearranged on this account. What follows from it is the owner's decision. The settled row "A size limit of 20,000 bytes …" named the condition "until its necessity is verified"; the limit is now documented, its effect on Hive is not measured.
- With "Who is working" the skill file is about 22,100 bytes, above the unverified 20,000 characters named below. Verifying what a coding agent does with a skill of that size after a compaction has become more pressing.
- The case `persona-collaboration` in `evals/specify` is prepared and was not run.
- Cora and Tilda are considered before their definitions are read; a definition is read the first time its persona has something to contribute. If practice shows that their voices stay generic, reading the definitions of the default participants at the start is the next thing to consider. That is the owner's decision.
- The shared rules of `plugin/docs/personas.md` (leading, taking part, attribution, differing judgments) are stated in `specify` in its own words and not read from that document: they are method, and reading it up front would add about 900 words. `personas.md` stays the authority for the skills in the previous shape. The two can drift; no test compares them.
- Persona collaboration is assessed through practical use before anything further is adjusted (owner, 2026-12-13).
- Practical use on 2026-12-13 did not show it, with the corrected skill delivered whole and three persona definitions read. The investigation and its runs are in [persona-behavior-investigation.md](../../docs/research/findings/persona-behavior-investigation.md); the correction is D71 and the change `make-persona-collaboration-effective`. What it means for this concept:
  - **Collaboration belongs in the method that prepares what the user gets.** A section that names the participants and says when they may speak produced labels. Stating how the request and each question are worked on, before they are put, produced contributions that changed them. A rebuilt skill says where its personas work, not only who they are.
  - **The example is part of the method.** Agents reproduced the shape of the skill's example of a question closely, in the failing version and in the corrected one.
  - **The default participants' definitions are read at the start** (revises the note above about Cora and Tilda; approved by the owner on 2026-12-13). Reading at the first contribution failed in some runs and saved nothing: they were read in nearly every run anyway.
  - **Measured size.** The session records give about 3 characters per token, so `specify` is about 7,500 tokens and not the 5,500 to 6,300 estimated above, further above the 5,000 that are attached again after a compaction. A persona definition is a file read that a compaction does not attach again. Neither was exercised: no run was long enough to be compacted.
  - **Not solved in general.** The lead's judgment on a fresh request and the resumed sample case did not improve, two messages bordered on a round, and output including reasoning rose by 10 to 26 percent. Assessed through practical use next (owner, 2026-12-13).
  - **Carried over from the closed change `make-persona-collaboration-effective`:** where the lead stands when she passes on an objection to something the user stated (today she does not say); if three labeled paragraphs become the regular shape of a question, the example in step 5 of `specify` is the place to correct it; the evidence is in [7-persona-behavior](../../docs/research/7-persona-behavior/README.md).
  - **Still open:** the same method in the other activities when they are rebuilt, and whether a lead whose definition describes what a careful agent does anyway (Priya's communication style) can be made more recognizable through the definition itself. The definitions were not changed.

Found while rebuilding `specify`:

- The skill file is about 19,000 bytes. Superpowers records that Claude Code cuts a re-attached skill at 20,000 characters after a compaction. That is not verified here and is not a constraint of this architecture until it is (see "Settled"). Worth verifying before a skill grows past it: what a coding agent does with a skill of that size after a compaction.
- Examples in a skill must not come from the evaluation fixtures; the first draft's did.
- Hive's `design` cannot be started on stated assumptions while behavioral questions are open, which was wanted here.
- A grouping criterion worded as "independent of each other" would have forbidden asking two related small questions together, which `adaptive-questioning` rightly expects. The criterion is that no grouped point decides another.

Found while rebuilding `explore`, `design` and `plan` (2026-12-14, results in `evals/results.md`, batch 12):

- A rebuild moves checks. Four things the previous skills did were lost or weakened in the first rebuilt versions and showed only in the baseline cases, not in the structural tests or by reading: `design` finding a behavior gap before deciding, `plan` comparing the design with the specifications before the first task, `plan` finding every such behavior and not only the first, and `plan` writing no task on an undecided technical decision. The inventory of decisions did not catch them, because it names decisions and not the steps that carry them out. For the next families the checks are listed with their step, and their cases are run first.
- Open in `plan`: no existing case has a missing technical decision beside work that is independent of it. A behavior question beside a technical one reaches `idea.md` in 2 of 3 runs. A specified refusal is sometimes built with the codes the design chose on account of unspecified behavior.
- Open in `design`: who may learn of a pending offer was decided under delegation in 1 of 3 conversations and raised as a question in none, as before the rebuild (`docs/research/findings/decision-authority-reliability.md`). Nothing was added on its account.
- `explore` was measured on first messages only.
- The common specification and `specs/skills/specify.md` state the same behavior twice until the last family is rebuilt. The shared documents stay the authority for the eight skills in the previous shape and are restated in the rebuilt ones; no test compares them until then.
- Where a session log was written, two graders found readings and leanings in it that were in no message and no artifact.
- `evals/README.md` step 2 still describes giving the agent "the two paths"; the runner loads the plugin instead. Both work.

Found while rebuilding `implement` and `fix` (2026-12-14, batch 13):

- Checks can stand in a shared document the previous skill only named. Two were lost that way in the first version (reopening work built under a contradicted hypothesis; saying what no check exercised). The table of checks is drawn from the skill and from the sections it names.
- The developer's own judgment in the report was graded lower for the first rebuilt `implement` than before in 8 of 8 runs. The report now asks for his choices and for what no check covered; that correction is checked on three runs and not graded blind.
- `fix` put an unrelated defect into the findings of a handed-over change once, and miscounted its tests in a report once.
- `debugging.md` and `verification.md` are restated in the two skills and stay the authority for the skills in the previous shape; no test compares them.
- No case continues an implementation across two sessions.

Found while rebuilding `close`, `review`, `improve` and `next` (2026-12-14, batch 14):

- A table row can be applied literally once the documents around it are gone: `close` reopened a prerequisite's evidence because later work had touched the code, where the runs before had rerun the tests and gone on.
- `close` took a statement of `Scope` about the result of a change for lasting knowledge, in the previous shape as well. The rule for what counts is new text and checked on six runs.
- `review` still presents its findings without announcing subject, scope and reviewers first. Once it recorded an open question and two tasks beyond what the user's reply had settled.
- `next` misses a column agreed in `idea.md` and absent from the delta in the overview of several changes. Again on 2026-12-24, in the run of the change `factual-accuracy`, together with three others: that calendar days are counted in UTC, also missed before; that a prerequisite which is built and verified no longer holds up building, where the message said the opposite of its own table; and that an idea can be taken up with `specify`. The skill's text asks for each of the first two comparisons, so the cause is not known. A repeated failure, open.
- `bootstrap` wrote the refusal in `small-gap` as a new requirement and not as a scenario added to the existing one (2026-12-24, one run). In the second run of the same day, with the changed skill, it was a scenario of the existing requirement, as asked.
- **Important, to be taken up before Hive is relied on in real projects (owner, 2026-12-24, D199).** `specify` did not see, in `multi-turn-confirm-deletion` (2026-12-24, one run with the skill changed by `factual-accuracy`), that the new requirement contradicts a scenario of the existing one: "Owner deletes a club" succeeds without a name. It told the user that the change neither depends on nor conflicts with the pending `restrict-club-deletion`, and wrote `None` under `Open Questions` while a question was open. In the run with the skill before, the first message made the same proposal, and the contradiction was found while drafting. Both runs had read the same files and `references/other-changes.md`. An earlier version of the skill failed in the same case at the same point (batch 7 in `evals/results.md`). The cause is not known, and that the longer text contributed is not excluded. A repeated failure, open.
  - **It came up again in the runs of `readable-communication`,** apart from what that change corrected (`evals/results.md`, "After the change" and "What to observe in real use"). In `c3-deletion` (2026-12-25, the same case) `specify` again did not see that building on `restrict-club-deletion` is the user's decision. It also left that change out of `idea.md`, so the fresh session asked again what had been decided and called it overlooked. In `e2-underlying` (2026-12-26, another case) a point to be confirmed rested on something nobody had decided.
  - **Corrected on 2026-12-29, and not shown to be gone** (`evals/results.md`, "The regression of `specify` with a pending change"). The failure came up in one of three runs before the correction and in none of eight after it, two of which have no accepted grade. Part of the cause is established: the comparison of the agreed behavior with the existing scenarios was lost when the skills were rebuilt. Why the agent went wrong in some runs and not in others is not known.
  - **More precisely on batch 7:** that run made the opposite choice and declared the dependency without asking. It shares with the later ones that a decision of the user was taken, not a demonstrated cause.
  - **Still open, and not part of that correction:** the point taken for granted in `e2-underlying`; and the fresh session of `c3-deletion` that asked again, because `idea.md` did not say what the decision had been made in view of. Whether either has the same cause was not established.
  - **Seen in the runs of 2026-12-29, open:** the first message of a fresh session of `specify` often leaves out part of where things stand, before the correction as well, and in two of the five corrected runs it went straight to the next question. One run dropped a question the user had skipped from `Open Questions`.
  - **`None` before the final review: a repeated weakness, unresolved. It has to be solved in the rewrite of `specify` before Hive is relied on in a real project** (owner, 2026-12-29). It is a weakness of its own, not the cause of the regression above. The evidence is in `evals/results.md`, "`None` over a delta that is not ready", "The review before `None`" and "The completion procedure made explicit".
    - **What happens:** `None` is written with the last answer or right after it, and what `Complete` asks for is run afterwards or not at all. In 17 of 19 runs from 2026-12-22 to 29 the agent did not have the projection of the final deltas when it wrote `None`; in 9 of 19 `validate` had not passed that state either, and in some of them the deltas still lacked IDs. It was there before the correction.
    - **What has to hold:** the criteria hold before `None` is written. A session can end or a command can fail in between, and the files have to be right at that point. The specification is not weakened for this.
    - **What was tried and did not work:** `Complete` told the agent to run `validate` and `project` "on the final files" and to read both. In three of three runs the current projection was missing before `None`; `validate` was in time in one of them. The text was taken back. "Final files" may have been ambiguous, since a file is final only with `None` in it; but "Only then write `None`" is not followed either.
    - **A hypothesis, not tested:** two moments fall together. When the last question is answered, step 5 has the agent write the answer at once in every place that rests on it. The list of questions is then empty, and `None` may look like the natural way to write an empty list. For Hive, `None` says that all criteria were checked and hold. The specification already treats a section with nothing under it as incomplete (`Section that is empty` in `specs/skills/activities.md`); the skill may not tell recording the last answer from establishing completion clearly enough. In `b3`, one of the two runs with the projection in time, the section was left empty while the checks ran. This is about the passage from working with the answers to completing the activity. It is no established cause and no agreed redesign.
    - **The review alone is not shown to find a contradiction.** `b3` had printed the final projection before `None` and missed it, with a text that did not yet ask for contradictions. No case starts from a draft that already holds one; `final-review-omission` starts from one that lacks agreed behavior. An idea for the pilot, neither built nor run: a draft with a requirement beside a scenario in force that it contradicts, and one small question left.
    - **What can be used for it:** assertions 24 to 26 of `multi-turn-confirm-deletion` and their checks, with the recordings as a baseline. They show whether the results were there in time, not whether the agent compared.
    - **Not proposed:** a check in the script. `status` already shows `None` beside a delta that does not fit.
    - **Other skills:** not examined. One run each of `bootstrap` and `migrate` showed the same order of calls.
  - **Found by reading, tried by no run:** `plan` looks for behavior the specifications do not hold, and does not ask whether a scenario that stays in force contradicts what was agreed. The first assertion of `specify/necessary-dependency` still accepts a dependency that is named only in `idea.md`.
- `design` put a question on behavior to the user of which one alternative was already ruled out by the delta (`behavior-arising-in-design`, 2026-12-24, one run).
- Reviewer subagents do not start in headless runs, so the independence of reviewers is covered by no run.
- `review/technical-correction-without-a-rule` depends on a reviewer raising one particular finding and said nothing in this batch.

Found while rebuilding `bootstrap` and `migrate` (2026-12-14, batch 15):

- A sentence added against a rare failure made `migrate` stop on a case it had passed, 3 of 3. Corrections are run on the neighbouring cases before they are kept.
- A repeated migration asks again what the user decided to leave out, because nothing records that decision and no registry is kept. Whether such a decision gets a place is open.
- Both versions of `migrate` derive a scenario in which the owner succeeds in setting a fee from a rule that says who may set it.
- `bootstrap` still turns behavior that a test and a recorded decision establish into a question in one run of four.
- `migrate` gains little where pending changes are converted; reducing `specification-format.md` to what is read for is part of item 5.5.

Found while reducing the shared documents (2026-12-14, D73). The comparison of the removed documents with the skills rated these as detail an agent gets right without being told; they were stated in the removed documents, are in no skill that would need them, and were not added. The full list with places is in the two audit reports in [12-shared-documents](../../docs/research/12-shared-documents/README.md).

- **Putting things to the user:** framing a question for somebody who has neither the conversation nor the artifacts in mind is not stated in `explore`, `close`, `fix` and `implement`; no second offer beside a question is not stated in `explore`, `fix`, `close`, `bootstrap` and `migrate`; no invented recommendation for a business fact is stated only in `specify`; following the user in technical depth only in `design`.
- **Answers:** that an answer establishes only what it clearly answers is not stated in `design`, `explore`, `bootstrap`, `migrate`, `implement` and `fix`, which have only the sentence on silence; that a reply to information decides nothing is in no skill.
- **Artifacts:** the form of a finding and of an open question as one self-contained bullet is stated in few skills; that an answered question is removed from the list in none; where `plan` puts a finding when it ends without `tasks.md`; the skeleton of `design.md` where `plan` or `implement` creates the file; that a `Reopened:` line gives way to new evidence is said in `implement` for `Verification` only.
- **Comparing with the specifications:** that meaning is compared and not wording is stated in `close` and `next` only, so the other skills may report a gap where a requirement's statement already holds the behavior. The corrected `close` case showed exactly this reading.
- **Following a change:** `design` and `plan` do not read what changed in a specification since a delta was written; `fix` and `close` have no row for an affected change without `tasks.md`.
- **Personas:** a persona the user asks for and the skill does not link has no path to its definition in `design`, `fix`, `plan`, `implement` and `migrate`.
- **Session log:** `review` keeps findings that are not settled yet only in its log, which sits oddly beside the rule that decisions never live only there.
- **Outside the comparison:** `explore` deletes a discarded idea folder that may hold a constraint recorded as reaching beyond the idea; no document ever carried it over.
- The question tool of the coding agent is disallowed in the evaluation runs, so the rule about it is covered by no run.
- From the runs of batch 16: `migrate` reopened a completed definition over a tension older than the change in 3 of 3 runs after 0 of 3 in batch 15 with nearly the same text, so single runs of that case say little; the sentence added against it is checked on three runs. `plan` and `implement` each wrote a free line under a task that is neither `Verify:`, `Evidence:` nor `Reopened:`. `close` and `migrate` narrate their checks at length; the sentence about Hive's own workings went only into the four conversational skills.
- The run metadata used for blind grading misses persona definitions that are read with one command for several files, which led a grader to report definitions as unread. The collector in `blind.py` in `docs/research/12-shared-documents/` needs the same pattern as `evals/run.py`.

Found while broadening the specifications (2026-12-16, batch 17):

- `specify` sometimes reads `specification-format.md` (about 19,000 bytes) during its first step, before anything calls for it. Its living specification says that for a change started from a description the format comes from the templates in the skill and no other document is read for it (`specs/skills/specify.md`, `Change started from a description`). It happened with the plugin before that work as well as after it, also with the sentence in place that says the skill is complete for the usual path. Whether it became more frequent is not known, no assertion checks it, and no wrong behavior was seen to follow from it. The cause is not investigated. Details in `evals/results.md`, batch 17, "After the final edits".
  - Since 2026-12-22 an assertion of `direct-start` checks it. Of four runs of that case, two opened the document: the one before `identify-specification-elements` and one of three after it. A cause that was found and corrected: the skill did not say that renaming and changing a scenario takes two operations. The other openings are unexplained.

Found while evaluating `identify-specification-elements` (2026-12-23):

- **An instruction in `specify` that leaves nothing to check is easily missed.** That a rule a requirement rests on is referred to stood in the step on drafting and, for one version, also in the step on neighbors. In `direct-start` it was missed with both. With the same rule as a check before the definition is called complete, with an expectation to form first and a command to confirm it, it was followed, in one run of one. The rule on names has no such check and is still missed at times.
- **`specify` stands at its budget,** 30194 of 30200 bytes, and every addition is paid for by shortening elsewhere. Whether its length and the number of rules contribute to single ones being missed was not investigated. To be examined on its own, for example by which rules are missed across the recorded runs and where they stand in the skill.

## Open Questions

- Which of the proposals above are accepted? The order is settled (D72); the shape of a delivered skill and the completion criteria in place of the final review are carried out for four skills, the rest is not decided.
- (Answered for the skills in the new shape, D69 and D72: at the user's word the session continues with the other activity from its own skill; without it nothing is started.)
- May `design` record a behavioral decision the user makes there? A question of responsibilities that bears on the systematic `design` failure.
- Should `review` accept work that belongs to no change?
- What shows that the new shape is better? Without a paid evaluation: checks of structure, the existing cases of `evals/specify` read as acceptance scenarios, and real use. A comparison by evaluation needs approval.
