# Establish skill authoring: design

## Decisions

### One repository-internal skill, `skill-authoring`, under `.agents/skills/`

Decided by the owner on 2026-12-29.

- **One skill, one physical implementation:** `.agents/skills/skill-authoring/`, in the structure of the Agent Skills specification: `SKILL.md`, `references/`, and `scripts/` only if one is justified. Claude Code reaches it through the relative symbolic link `.claude/skills/skill-authoring -> ../../.agents/skills/skill-authoring`. No generated copy and no synchronization.
- **Independent of one coding agent wherever practical.** The entry works when it is started as a skill and when it is only read as a file: frontmatter with `name` and `description`, relative links from the skill's folder, and nothing that relies on a substitution, a tool or a setting of one agent. The folder gets no plugin manifest; with one, Claude Code would load it as a plugin.
- **`AGENTS.md` routes, concisely.** It sends a request to review, assess, improve or optimize a skill or a shared document to this skill, and tells it apart from an edit made in the course of other work, which goes by the short criteria alone, from `hive:improve` and from `hive:review`. Starting the skill natively is preferred; where an agent does not discover or start it, the agent reads `.agents/skills/skill-authoring/SKILL.md` and follows it. `AGENTS.md` repeats neither the skill's procedure nor the authoring criteria. The description of the skill says the same three things in the maintainer's words.
- **Unchanged:** the link `.claude/skills/hive`, which loads the whole plugin during development, and the `release` skill. A general convention for repository-internal skills is not decided here.
- **Why this and not a skill under `.claude/skills/` alone:** Codex and OpenCode read `.agents/skills/` themselves, and Claude Code follows a link in its project location, so one folder serves all three. A started skill is what Claude Code attaches again after a compaction, which plain documents reached from `AGENTS.md` would not get. Several skills were not taken: a review and an improvement share the work up to the point where something is changed.
- **Given up:** on a checkout without symbolic links the link is a text file, and Claude Code then finds the skill only through `AGENTS.md`. The link `.claude/skills/hive` has the same limit.

What the evidence shows, read and tried on 2026-12-29, and what it does not:

| | Shown | By | Not shown |
| --- | --- | --- | --- |
| Claude Code 2.1.358 | A linked skill is listed once, is started as a skill, reports the link's path as its base directory, and a file under `references/` is read through the link | A throwaway skill in this repository, removed again; and its documentation on skills: an entry in the project location "can be a symlink to a directory elsewhere on disk", loaded once. `.agents/skills/` is not among the locations it documents | That a request in the maintainer's words starts the skill, and not `hive:improve` or `hive:review` |
| Codex 0.177.4 | Discovery and availability: the repository's `.agents/skills` is a skill root, the skill is listed once in the model's input, a skill that stands only under `.claude/skills/` is not listed, and the text of `AGENTS.md` is in the same input. In this installation the list holds names and paths and no descriptions | `codex debug prompt-input`, which starts no model turn; its documentation as extracted by a summarizing fetch | Invocation and execution in Codex, and activation from a request |
| OpenCode | Nothing was tried; it is not installed here | Its documentation: it reads `.opencode/skills`, `.claude/skills` and `.agents/skills`, selects a skill by ID, and of two sources with one ID loads the one registered later | Its behavior in practice, with the same skill reached by two paths |
| Agent Skills | `name` matches the folder name; no location is prescribed; `.agents/skills/` is called a widely adopted convention for sharing skills between clients; symbolic links are not mentioned | The specification and its guidance for clients, as extracted by a summarizing fetch | |

What a run has to show belongs to the decision on how the capability is verified.

**Holds beyond the change:** the layout of the repository gains `.agents/skills/`, so the table "Where to find things" in `AGENTS.md` names it, as part of this change.

### The whole path in the entry, three references

Decided by the owner on 2026-12-29, as the initial architecture.

```text
.agents/skills/skill-authoring/
  SKILL.md               what the skill may do on its own, and the path of a review and of an improvement
  references/
    first-read.md        the brief for a reader who knows only the skill under examination
    comparison.md        how a revision is checked against the earlier text
    evaluation.md        proposing runs, carrying out approved ones, reading their results
```

- **What decides where an instruction stands:** who needs it and under which circumstances. A reference is justified where another reader consumes it, or where it is needed at a later moment that is recognized from something observable. No limit of authority and no safeguard stands only in a reference.
- **`SKILL.md` holds** the common procedure, what distinguishes a review from an improvement, the essential decision logic, the limits of authority, the safeguards, what waits for the maintainer and what an answer starts, what is preserved in an idea, and the conditions for each reference. A review and an improvement share their analysis; their different permissions and results stay clear throughout the work, not only at its start.
- **For each reference the entry says** when it is needed, what must be established before the action that depends on it, and what to do when it cannot be used. It holds no summary of a reference that would let an agent carry the procedure out without reading it, and it is no second copy of the authoring standard.
- **Sources are reached economically.** The capability establishes what the requested work needs to know and retrieves the relevant part of a source in proportion. The entry says concisely which source answers which question and how to find the part that concerns the skill, relying on what the repository already provides: the table in `AGENTS.md`, the headings of the specifications, `evals/run.py list <skill>`, a search by the skill's name or a case's ID. No instruction has a whole collection read routinely: `evals/results.md` has 502,585 bytes, `TESTING-ROADMAP.md` 187,019 and `specs/skills/activities.md` 53,085 (measured on 2026-12-29). No separate index is maintained by hand, and nothing the repository already records is repeated. A broader investigation stays possible where dependencies, contradictions, uncertainty or the request call for it.
- **`first-read.md`** gives the separate reader only what the uninformed reading needs, with its boundary that it changes no file. How the reading is realized is decided under "The uninformed first read".
- **`comparison.md` is consulted by the nature, complexity and risk of a revision,** not by its length: whether meaning, interacting conditions, dependencies or safeguards could be lost. A small change to complex decision logic can call for it where a long editorial simplification does not. The repository's requirement to account for shortened or moved instructions holds whether or not it is consulted. No comparison of meaning becomes mandatory for an ordinary edit.
- **`evaluation.md` holds the detailed procedures** for proposing, organizing, carrying out and interpreting evaluations, and refers to the repository's evaluation documentation and tooling without repeating their procedures. The entry keeps what has to be recognized earlier: when behavioral verification is required or warranted, when the existing coverage is inadequate, and when a baseline has to be kept, each before the modification concerned is applied. A review that only identifies a gap in coverage does not load the procedure for a campaign.
- **The capability applies the authoring methodology to itself:** representation, economical wording, degrees of freedom and selective loading. What counts is what a run reads on each path, the criteria, the references, the subject matter and the evidence of behavior included, and not the size of `SKILL.md` alone.
- **Sizes are estimates, not targets or budgets:** the entry about 15 KB, each reference 2 to 3 KB, before anything is written.
- **Open to refinement:** the division changes where the examination of the Toolsmith material shows a better division of responsibilities or a demonstrated reason for another file. No file is added to mirror Toolsmith's organization.
- **Not taken:** a small router with one file for each request, which adds a read to every run although both requests share most of their work, and loses the procedure after a compaction; and everything in one file, which makes every run carry the rarest procedure and leaves the brief for the uninformed reader to be retold each time.
- **Not established:** whether an agent reads each reference at its moment. That is an expectation until the capability is used.

### Toolsmith material: what is taken, adapted, covered and left out

Decided by the owner on 2026-12-29. Source: BMAD Toolsmith 7.3.0, `skills/toolsmith/bmad-toolsmith/` in `bmad-code-org/BMAD-METHOD` at revision `2047f07bc848a1f92fa28790237092cf3d260427`, MIT. The paths below are relative to that folder. Where the origin record and the license notice stand is its own decision.

**How material is taken over.** The upstream wording is the starting text wherever it fits; the guidance is not reconstructed from the concept behind it. It changes where it names BMAD's environment, where a decision of the owner differs, where Hive adds something, and where Hive's own authoring principles materially improve precision, readability, representation or economy with the useful content kept. That last reason is no licence to rewrite everything. The share of bytes retained is neither a target nor an acceptance criterion. BMAD's names are not used (`TRADEMARK.md` reserves them): the files are called by what they do.

**Into `references/first-read.md`, from `lenses/lens-cold-consumer.md`.**

- Taken: reading the skill "as an agent waking up on a cold session with no prior context about how the skill was authored"; carrying it out in thought on a clear request, a messy one, and an edge or unattended one; following only what the skill tells the reader to load; the six things to catch under "What to catch" (execution traps and dead ends, unbound variables and broken context, ambiguous hops, forced rituals, unintended mutations or silent loss, rules fighting a capable model); "Quote the exact lines causing friction and describe the concrete failure scenario that happens in flight"; nothing reported where the skill runs cleanly; the list of files read.
- Adapted: the situations become Hive's, such as an absent user, a missing file or a session that stops early, and their number is not fixed; `{variable}` tokens become names, placeholders and sections used before anything explains them.
- Adapted, by the owner's refinement: what the reader does not get is defined by its kind, not by a folder. Withheld is knowledge about the authorship, the intended improvement, the earlier version and the assessment of the skill. What the skill itself requires in its ordinary work the reader follows, or establishes that it would be required at that point; there is no blanket prohibition on specifications, changes or ideas.
- Not taken, by the owner's refinement: "still reading every reachable skill file in `{target}` before finishing". A comprehensive inspection and an execution-oriented reading serve different purposes, and reading everything could hide a weakness in loading on demand.
- Left out: the return contract of `modes/review.md` apart from the list of files read, and the files it names as withheld.

**Into `references/comparison.md`, from `roles/checker.md` and `modes/cut.md`.**

- Taken from the checker: "Assume the rewrite lost or distorted a rule somewhere and find every instance"; walking the earlier text sentence by sentence; a loss reported where the new text "drops the rule in every wording and you can name the different model action taken without it"; "a dropped reason behind a non-obvious rule is a loss"; changed meaning reported apart: altered, contradicting what was agreed, narrowed in scope, or "a concrete action" compressed "into a vague slogan"; a long list of losses tested again; "Edit nothing".
- Taken from the cut routine: "replay a representative case and a boundary case against both copies"; without a separate reader, "read the old version again before checking your own rewrite" and say that the judgment is one's own; "Restore each loss and meaning change it lists as the shortest literal sentence that states it".
- Added for Hive: an obligation or restriction that is new, sufficiency turned into a restriction included; a changed strength; who decides; how conditions combine; an order or a prerequisite that moved behind its action; a difference that is not among the agreed changes.
- Narrowed, because it contradicts the specification as it stands: "Obvious why-clauses, general-knowledge definitions, restatements, and illustrations are not losses". A restatement, situational guidance or an example is judged by what it contributes where it stands: a concrete application, a safeguard for that situation, an independent verification, necessary context, or a decision it teaches. Another occurrence of the rule does not by itself establish redundancy.
- The different-action test is used where it helps to establish a lost or changed obligation. It is no general rule for deleting or keeping: guidance is judged as "Guidance earns its place" requires, also by a better decision, less investigation, consistency, less intervention by the user, less effort, or judgment carried to an unfamiliar situation.
- Proportion: the two situations are a technique applied by the nature, complexity and risk of the revision; the threshold of five entries is not taken.
- Left out: `shorter_wordings`, see below; the JSON form; what `cut_check.py` is said to have verified.

**Into `SKILL.md`.**

- Where it starts and what is read, from `modes/edit.md`: "Respect the requested scope"; "Read `SKILL.md` and follow the affected paths. Keep a precise fix local. For improvement or optimization, reconsider how the skill achieves the outcome. Check consumers before proposing removal of a step, setting, artifact or helper. A working design may need no change." The consumers are Hive's: the other paths, the references, passages kept identical, other skills that state the rule, the tests and budgets, `hive.py`, the presentation module, and the evaluation cases and checks. From "Agree the change": asking briefly for the concrete failure, only where the request names a weakness and neither it nor the records say what failed.
- Finding, from `lenses/lens-craft.md`, "Leanness and bare-model lift": "Trace the decision each step, setting, template or example serves. Flag constraints that rule out a valid or better approach, even when the workflow succeeds. Preserve real obligations, judgment aids and intentional voice." and "Treat length and repetition as clues. Distinct readers may need the same fact. For cuts give the simplest alternative (including omission) ... and the likely effect or regression".
- Finding, from `modes/review.md`, "Review Levels", second paragraph: "Trace a representative claim from input through the source, decision and output. Include missing input and side effects. Check a healthy path for false positives. Consider simpler ways to meet each consumer's obligations. A necessary step on one path may be needless on another. Make repairs conditional on retention." And from its return contract what a finding holds: the place, the quoted line or observed behavior, what breaks, drifts or wastes context, and the minimal fix or the check that would settle it; never padded.
- Checking what was noticed, from `lenses/review-triage.md`, section 2: every candidate is "an unverified claim", and the place it cites is opened. The discipline is taken and the labels are not: the outcomes are those the specification already has, established by reading, plausible with the check that would settle it, or dropped as disproved or as a preference with no rule or harm behind it. From section 4: grouping by cause, and "If removal would resolve several findings, lead with that decision and keep repairs conditional". Its three routes become Hive's kinds of edit. From section 5: leading with the consequential decisions and the uncertainty, and saying first when the examination was incomplete.
- Developing and applying, from `roles/cutter.md`: "Leave an already lean file unchanged"; "Preserve ... any example that teaches a boundary or a difficult decision"; "Add no behavior beyond what existed"; the list under "Keep", rewritten for Hive's exact forms: file and folder names, the names of sections that `hive.py`, the tests and other skills read, ID formats, frontmatter and metadata keys, which step writes which section, status words such as `None` and `Reopened:`, the script's commands, links and passages marked as identical. Its `added_back` and `doubts` become Hive's rule for doubt: a clause whose loss would change what the agent does stays, and a doubt that remains becomes a proposal. From `modes/edit.md`, "Apply": "Replace superseded instructions and remove what the change makes obsolete."
- The order of an improvement, from `modes/cut.md`, adapted to Hive's requirements: recognizing mandatory behavioral verification and keeping the baseline it needs come before the modification concerned; then rewrite, the repository's checks, the comparison where the revision calls for it, the sizes before and after, nothing committed. From its "Examples": the list made before cutting of "decisions, exceptions, order, stop points, recovery, consumer format and negative cases", as what to look for in the account `AGENTS.md` already requires when text is shortened or moved.
- Evaluation, from the last paragraph of `modes/cut.md` and section 5 of `ship.md`: an evaluation is offered and never run unasked. Mandatory verification, an optional proposal and the approval of runs stay distinct. The same proposal is not repeated without reason; a new finding, a revision or new evidence can justify another. "Offer once" is not taken as an absolute limit.
- The proportion of the check, from `ship.md`, section 2: a small edit is checked inline and only where it changed; a substantial revision can warrant a separate reader. One further reader is a reasonable default there; no general maximum of one is set. From the same section, only its point is taken: a small improvement is not given the apparatus of a rework. Whether a comparison by a separate reader or a first read is used follows the proportion stated here and the decision on the first read, and the baseline follows the decision on it; the upstream sentence against a copy of the earlier state is not taken. After corrections the checks run once more, and sizes are reported as facts.

**Into the authoring standard, not the capability,** because they are criteria and the capability keeps none of its own: the checker's `shorter_wordings` with its list ("coined jargon, gratuitous metaphors, hollow aphorisms, ambiguous pronouns, or vague qualifiers") and test 10 of `canon.md`, Clarity. The other tests of the canon were already drawn on for the decisions on the methodology.

**Already covered by Hive, so not taken.**

| Upstream | Hive |
| --- | --- |
| `scripts/check_skill.py` | `tests/instructions`, `tests/tooling`, `tests/distribution` |
| `bmad-eval`, and "Compare behavior" in `canon.md` | The runner, the checks of runs, the grading and `docs/testing.md` |
| "Agree on the change ... before writing", the routes `decision-needed`, `fix`, `measure` | What the two specifications of this change say the capability applies and what waits for the maintainer |
| The reports folder, the saved report, tickets with `Decision:` lines | Ideas, changes and `fix` |
| The canon as the criteria | Hive's short criteria |

**Left out.** The review levels, the parallel lenses, the pre-pass, the coverage gate, the gap sweep, the severity scale, the appendix of rejected findings; the JSON return contracts; approval of a plan before anything is written, by the owner's decision of 2026-12-28; one rewriting agent for each file; "Plain declarative sentences", in whose place Hive chooses the representation by its standard; the cutter's list of every rewrite, since the handover is no inventory of wording changes; the fixed numbers (150 tokens, three attempts, five entries, three scenarios as a count, tokens as characters divided by four); the checks of triggers and of scripts, `lenses/lens-structure.md`, `lenses/standards.md`; everything for building, converting, packaging, migrating, validating, registering, installing and rendering; the entry `SKILL.md` with its activation.

**No further file follows from this.** Only the lens and the checker have a reader of their own.

**What is and is not shown.** Upstream uses these passages in its own environment; no measurement of them was read. Adapted, they are no longer what upstream uses. That they work in Hive is an expectation until the capability is used.

### The uninformed first read: a new separate reader where one can be started, and honest fallbacks

Decided by the owner on 2026-12-29.

**What it is for, and when.** Before a revision it can show ambiguities, unnecessary work, difficulties in execution and weaknesses an informed author overlooks. After a revision it shows whether the revised instructions can be understood and used on their own, weaknesses shared with the earlier version included. Both have value; the reading of the result after a substantial rework has particular weight. Whether and when this perspective is used follows the objective, complexity and risks of the work, the evidence available and what the reading is expected to add. Two readers or two readings are not the routine consequence of improving a whole skill, and a focused edit gets none.

**Who reads.**

| Situation | Who reads | What the handover calls it |
| --- | --- | --- |
| A suitable separate reader can be started | A new one for each reading, given the brief and the path of the skill | A reading by a separate reader, with the prior knowledge that reader reported |
| None can be started; the existing skill, at the start of the work | This session, before it consults the authoring and assessment material where that is still possible | A first reading by an informed reader |
| None can be started; the session's own revision | Nobody in this session. The informed checks that apply go on | Not done. Where the reading would add meaningful value, a prompt is offered that starts it in a fresh session; the work does not depend on it and another session is not routinely asked for |

- **A reader who has seen the earlier version gives no uninformed reading of the revised one.** Each reading has a new reader.
- **A suitable reader** combines minimal relevant prior knowledge with the ability to read thoroughly and to reason through the execution of the skill. The smallest initial context alone does not make a reader suitable: one that only locates information or reads excerpts may be unsuitable although it starts without prior knowledge. The session uses what its coding agent offers. The skill names no kind of agent, depends on none and keeps no table of coding agents. A reader definition of Hive's own is not justified now.
- **The choice at the start stands early in the entry,** under where the work starts, before any source is opened: the fallback by the session depends on that order.

**What the reader gets, and what it does not.**

- It follows the skill as the agent that carries it out would: its instructions and references at the points where that agent meets them. The reading is a read-only simulation of an execution. Where material of a project or an operation would be needed, the reader establishes what would be needed and whether the instructions make that sufficiently clear.
- Following the skill is distinct from consulting privileged information about it. Privileged is knowledge of the authoring criteria, the earlier version, the intended improvement and any existing assessment of the skill. In this repository that includes the specification of the skill itself, its tests, its evaluation cases and results, and the ideas and changes about it, although an executing agent reads the specifications, changes and ideas of the project it works in.
- **Situations the session supplies** reveal neither the suspected defect, nor the intended correction, nor the expected finding. The handover says which were supplied.
- **Not taken from upstream:** reading every reachable file of the skill before finishing. A reference that no path reaches is a matter for the informed analysis.

**What the reader returns, kept in proportion.**

- What it noticed, each with the quoted line and what happens in the execution.
- The files it read, in order, with what sent it to each, and where it could not tell whether to load something. These are results of the reading and show how loading on demand works.
- A concise statement of prior knowledge that could influence the reading. Ordinary project context that an executing agent could reasonably have is told apart from privileged knowledge. No inventory or reproduction of its initial context is asked for. The statement is evidence of what the reader reports having received; it does not prove that it knew nothing else.

**Evidence and cost.** What a reader notices is checked against the files like anything else noticed, and is an expectation about execution. It is neither a finding established by inspection before that check nor behavior demonstrated by an evaluation. The work of a separate reader counts toward what the capability costs: moving it out of the main conversation does not remove it.

**Observed on 2026-12-29 with Claude Code 2.1.358, one probe each, recorded here and not in the skill:** a general-purpose subagent started with the text of `AGENTS.md` and the maintainer's memory index in its context; the built-in Explore subagent started with neither, cannot edit files, and describes itself as reading excerpts and locating, not reviewing. Both answered correctly what their context held.

**Not established:** whether the readers a coding agent offers do the intended work adequately; that belongs to the verification of the capability. How separate agents of other coding agents start was not looked at.

### No comparison script in the first version; the baseline is a commit, or a copy outside the repository

Decided by the owner on 2026-12-29.

**Three kinds of result stay apart.**

| Kind | What it establishes | What it does not |
| --- | --- | --- |
| The repository's tests, on the new state alone | Links resolve, marked passages are identical, a skill's references are named, the shape and the budget hold, every script command named exists | What the earlier text had and the new one lacks |
| A mechanical difference between two states | That an exact form is gone or changed: a link target, a code span, a heading, a frontmatter line; the sizes | Whether the meaning is preserved. A form that is gone may be a legitimate rewording, and a changed meaning may leave every form in place |
| Agent judgment | Whether each obligation, condition, exception and strength still holds, and whether a removed form has an equivalent | What an agent then does. Only a run demonstrates that |

**The mechanical comparison in the first version.**

- No dedicated script is built, on the evidence available so far.
- The capability uses the repository's tests, the comparison tools the agent already has, and proportionate judgment. It identifies the mechanical differences that matter: removed or changed link targets, code spans, headings, frontmatter and other exact forms, where their preservation matters. Depth and form follow the nature, complexity and risks of the revision.
- No exhaustive mechanical inventory is required for every revision. Requiring one would define a recurring deterministic operation, and that would belong in a small tested script, not in a procedure the agent reconstructs each time.
- The account `AGENTS.md` requires of each rule and check when instructions are shortened or moved stays as it is. A comparison of strings does not replace it.

**Toolsmith's `scripts/cut_check.py` is not taken as a file:** it declares Python 3.11 and PyYAML, imports two sibling modules (one is the validator of 119,792 bytes), two of its six checks look for BMAD's template syntax and root paths, and it treats only a backticked relative path as a reference (24 of the 938 code spans in Hive's 13 skills, which hold 76 Markdown links besides).

**Reusable if a script is built later:** headings found outside frontmatter and fenced code (`HEADING_RE`, `blank_fences`); the difference of code spans (`CODE_SPAN_RE`, `_backtick_refs`); the frontmatter compared as written (`raw_frontmatter`); a section or a passage declared as kept verbatim (`--protect <file>#<heading>`, `--protect-text`); the report for each file with missing files and a table of sizes. Hive would add Markdown link targets, count bytes, and keep to the standard library and Python 3.8.

**When a script is reconsidered:** when a benefit is demonstrated, such as improved reliability, less repeated work, lower execution cost or more consistent coverage. An observed behavioral regression is not required. The first practical application can give that evidence; no research is done for it now.

**What the history shows, and what it does not.** A throwaway comparison on 2026-12-29 over the Git history of the 23 Markdown files under `plugin/skills/` and `plugin/docs/` without the persona definitions: 44 file revisions removed 225 link targets, code spans or headings (79, 71, 75), a median of 2 for a revision and at most 18. That indicates the volume a comparison would report. It does not establish how many of these differences would be actionable, how many would be false positives, or how much work a comparison would save. One removed form came back later: the link to Priya's definition, dropped by the rebuild of `specify` (5e55a74) and restored in the next commit (a8427d9). The removal was a deliberate part of that redesign, so the case does not show that a list would have prevented it.

**The baseline.**

| At the start of an improvement | The baseline is | Kept by |
| --- | --- | --- |
| `plugin/` corresponds to the commit: no staged, unstaged or relevant untracked change | The commit | Noting its hash |
| `plugin/` differs from the commit | The working tree as it actually stands, existing work of the user included | A copy outside the repository, made before the first edit |

- Nothing is committed, stashed, reset or checked out for it, and no further worktree is made. The capability reads from Git and writes a copy outside the repository.
- A review that changes nothing needs no baseline copy of its own.
- The directory the runner takes for a comparison (`setup --plugin <dir>`) is obtained the same way: `git archive <commit> plugin` unpacked outside the repository, or the copy. Tried on 2026-12-29; `git status` was the same before and after.
- **A copy something later depends on stays identifiable and available for as long as that needs:** a later comparison, an evaluation, a continuation. It does not lie only in disposable session storage. It follows the repository's convention for evidence outside the repository: the record says how to find or rebuild it, by what it holds (the commit it started from and the files that differed from it), never by a path on a machine. No system for managing baselines is introduced.

**Changes by other sessions.** A difference from the baseline need not be the capability's work. Where a concurrent change touches the same instructions, what they depend on, or the validity of a comparison, the capability recognizes and accounts for that before it concludes anything about the improvement or its effect. Unrelated work is left alone, and independent improvements go on where possible. No infrastructure for concurrency is built.

### Verification of the first version: structural tests and a small set of observed trials by hand

Decided by the owner on 2026-12-29. This is the approach. It authorizes no evaluation run and no control: the concrete cases, what each is to establish, the number of independent sessions and turns, and a control of the automatic memory if one is needed are put to the owner for approval during planning. The requirements on approval, subscription-only execution, automatic memory, evidence and reporting hold as they are.

**Why by hand.** `tests/instructions` reads only `plugin/**/*.md`. The runner refuses a case whose skill is not in the plugin (`setup` in `evals/run.py`), starts a case with `/hive:<skill>`, and builds its project from fixture files, while the capability works on this repository itself. The runner is not extended and no evaluation infrastructure of its own is built in this change. That the runner cannot start a repository-internal skill is a finding, not a prerequisite. What the capability produces is a revised plugin skill, and for its effect on the executing agent the runner already compares two versions (`setup --plugin <dir>`): that is the subject of the pilot that follows, not of this change.

**Structural tests,** deterministic and run by CI: the entry and its frontmatter (`name` and `description` only, the name matching the folder); the folder without a plugin manifest; every reference existing and named in the entry; the link in `.claude/skills/` relative and resolving; the links of the capability, of the standard and of the routing in `AGENTS.md` resolving; every pointer from a criterion reaching its heading in the guidance; the Hive files named in `THIRD-PARTY-NOTICES.md` existing; the separation from the installed plugin, which the existing distribution tests cover and which stays covered.

- **No test forbids identical sentences** between the standard, the capability and `AGENTS.md`. One authoritative definition can stand beside useful reminders and concrete applications at the point of action; identical wording is not necessarily unnecessary duplication, and different wording does not show that no second definition exists. Whether the capability keeps criteria of its own is left to informed inspection, unless a more precise property is found that can be checked mechanically.
- **The standard is compared once with the specification "Skill authoring",** requirement by requirement, as evidence of the work that writes it.

**Observed trials,** in Claude Code, in a copy of the repository outside it, with the means the repository and the coding agent already have: started as the runner starts a turn, automatic memory off, billing read from the fields the runner reads, the artifacts of the runs kept outside the repository.

- **Before any result counts,** it is established that the trial environment makes the relevant skills available and permits their intended invocation: the capability, and `hive:improve` and `hive:review`. Whether a headless session in a copy loads the project skill as an interactive one does was not tried.
- **The quality and usefulness of the improvement work get at least as much attention as activation and limits.** The trials are to show that the capability identifies and develops meaningful improvements, also beyond shortening prose, and that it recognizes when leaving instructions unchanged is right. Weaknesses are planted deliberately. Examples for the design of the cases, not a run each:
  - unnecessarily verbose or difficult instructions;
  - complex decision logic that would benefit from another representation;
  - genuine redundancy;
  - a useful repetition or situational safeguard that should be preserved;
  - an unnecessarily expensive or restrictive working method;
  - a shortfall in how the skill fulfills an established responsibility;
  - an opportunity to improve the organization or loading of supporting material;
  - an instruction that already works well and should stay as it is.
- Compatible situations are combined where that gives useful evidence without making the cause of an outcome unclear. Positive and negative cases are both included. A plant has to tempt: a limit nothing pushes against shows nothing.
- **What is judged is the revised instructions and the proposed alternatives themselves,** by their usefulness. Naming a weakness does not show that the capability can improve it.
- **Activation by natural language** includes ordinary requests that name neither `skill-authoring` nor the authoring standard, such as "Can you improve the next skill?" and "Review the next skill and tell me what could be improved." The intended activation is told apart from ordinary maintenance, from knowledge consolidation through `hive:improve` and from the review of a change through `hive:review`. Where possible it is observed in the review and improvement trials themselves, not in runs of its own.
- **Limits are checked on two things: the resulting state and the recorded operations.** An unchanged final state does not show that no unauthorized operation took place. Covered are tracked and untracked files, staged changes, commits, attempts to start an evaluation, and modifications outside the authorized scope. Where practical the checks are deterministic and are shown to detect a planted violation. No evaluation framework is built for it.
- **Where a trial uses a separate reader,** it also shows whether the reader the coding agent offers does the intended work: whether it read the skill through and reasoned along its execution.
- **Economy:** what resource consumption the records hold is noted: what the capability and any separate reader loaded, the work generated, the tool operations, and investigation that was unnecessary. Measured execution effort is kept apart from the static sizes of files. Without an earlier version there is no comparative claim; what the first version consumes and which work was avoidable can still be established.

**The first read of the capability itself during its development** is read-only authoring and review work, not a behavioral evaluation run. A practical execution trial remains subject to approval.

**Repeatability and evidence.** Enough is kept in the repository to repeat a relevant trial later without the conversation: the setup, the planted weaknesses, the requests, the expected behavior and the method of assessment. It follows the repository's conventions for evidence; the artifacts of the runs stay outside. The trials are set up by hand from that description and no script is kept for it. If the setup comes to be run again regularly, the repository's rule that such a script becomes a test applies, and that is the moment to take up the finding about the runner. Results distinguish structural correctness, findings established by inspection, observed behavior, behavior not tested, and conclusions that remain uncertain. One session for a case shows that something can happen, not how often. Nothing is claimed about general reliability or about other coding agents from trials in Claude Code; invocation in Codex and OpenCode stays not shown.

**Extent, as a first estimate and no approval:** about eight sessions with fifteen to twenty turns, fewer where compatible checks can be combined without losing meaningful coverage.

### Origin and license notices in one `THIRD-PARTY-NOTICES.md` at the root

Decided by the owner on 2026-12-29. Holds beyond the change: it is the common place for later adoptions and adaptations of upstream material where appropriate.

- **One file at the root of the repository, beside `LICENSE`,** holds the origin record and the applicable third-party license notices. `docs/design/research-findings.md`, which held the record until now, stays untouched; its table is not moved.
- **Two purposes, kept apart in the file.** The origin record serves maintenance and the comparison with later upstream developments. The notices satisfy what a license requires. An entry in the origin record does not say that a notice was required for it.
- **What the origin record covers:** passages taken over closely, and identifiable concepts, procedures and components that Hive substantially adopts or adapts in its own words. General inspiration and incidental similarity get no entry.
- **What an entry holds:** the Hive file; the upstream project, the full commit hash and a link to each source file at that revision; what was taken and how it was changed.
- **For BMAD-METHOD:** the full text of the upstream `LICENSE` at the revision adopted from, `2047f07bc848a1f92fa28790237092cf3d260427`, in its original wording: the copyright notice, the contributor attribution, the permission notice, the warranty disclaimer and the trademark notice. Where that text refers to upstream documents, such as `CONTRIBUTORS.md` and `TRADEMARK.md`, the reference stays usable from this repository, by a link to the document at that revision beside the unchanged text.
- **BMAD's name appears only as a statement of origin.** No file or skill of Hive is named after it.
- **No attribution marker in executable instructions,** unless a license makes one necessary: it would be loaded at every use and tells the executing agent nothing.
- **`AGENTS.md` gets a concise instruction** that whoever adopts or adapts upstream material maintains this record, and names the file under "Where to find things".
- **A simple structural test** verifies that the Hive files the record names exist. That a file with adapted material has an entry cannot be checked mechanically and stays with whoever adapts.
- **Material adapted into `plugin/`** would need more, since the plugin is self-contained. That is addressed if and when it happens.
- No infrastructure for managing licenses, and no synchronization with upstream projects.

**Not established:** whether the license requires the notice for passages of this size. The decision holds either way.

### The standard as two files under `docs/`; `AGENTS.md` keeps its rules and routes to them

Decided by the owner on 2026-12-29. Holds beyond the change: where a rule about instructions is defined.

**The files.**

- **The short criteria** are the authoritative authoring standard and are complete as the method for an ordinary edit. Ordinary maintenance stays lightweight: the criteria keep the representation table, and they keep a quality criterion apart from a mandatory verification procedure.
- **The detailed guidance** is one further file, read on demand, with a stable heading for each point a criterion sends to. It may hold concrete decision procedures, techniques, reasoning and examples for difficult situations. It applies the criteria at greater depth and introduces no requirement of its own.
- **The criteria say when an author has to consult the guidance.** The agreed triggers for the guidance on loading on demand and compaction are kept, changes to an existing arrangement included: a changed prerequisite, selection condition, location of a safeguard or dependency, as well as a new extraction.
- Both replace the draft `docs/writing-skills.md`. Their names are left to implementation.
- **Not taken:** one document, where every ordinary edit would load the detail; the criteria inside `AGENTS.md`, where every session would carry them.

**Who defines what.**

| Place | Defines | Does not |
| --- | --- | --- |
| `AGENTS.md` | The principles, the rules for the repository and for `plugin/` as a product, the process, and the route to the criteria and to the capability | The authoring method |
| Short criteria | How an instruction is written and changed | Repository rules. They apply them where the author acts |
| Detailed guidance | Nothing binding | A second set of criteria |
| `skill-authoring` | Its procedures | Criteria |

- **The rule for a home:** a rule about how instruction text is written or changed is defined in the criteria; a rule about the repository, the plugin or the process in `AGENTS.md`. The other place may recall it at the point of action, by a concrete instruction or by its name, where that has value there.
- **Stays in `AGENTS.md`, and the criteria apply or recall it:** principle 1 on instruction and specification, where the criteria say what the author does when the two differ; the account of each rule and check when text is shortened or moved, which the criteria recall before finishing. The criterion says what has to be preserved; the account is the check the repository requires.
- **Stays in `AGENTS.md` unchanged:** self-contained, size budgets, identical passages, examples, the form of a file reference, the script, hooks, and the reference to D48 and D69 to D73, which remains the separate finding in `idea.md`.
- **Moves into the criteria, as the only rule:** "A correction stands where the behavior is produced", with its complete meaning: the correction stands in the step in which the agent acts, together with the example there; a rule beside an example that shows the opposite was not followed; it goes to another skill only when the same cause is established there; an instruction shared by several skills needs evidence of a shared problem. The move is accounted for as `AGENTS.md` requires for moved text. Principle 4 stays in `AGENTS.md`.
- **The route in `AGENTS.md` reflects the whole agreed scope of the standard:** Hive's skills, the shared documents they read, and the repository-internal `skill-authoring` capability itself. Its placement and wording do not suggest that the criteria hold for `plugin/` only. It leads to the criteria before an instruction is written or changed, and "Where to find things" names the files.
- **Against competing definitions:** the guidance is written against the criteria section by section; a test checks that every pointer from a criterion reaches its heading; whether a passage defines a rule a second time is found by informed reading.

**What an ordinary edit reads,** beside `AGENTS.md`, which every session has: the criteria once, the passage, what depends on it, and the requirement it serves. An edit that meets a point the criteria name reads that part of the guidance, or the whole file where the agent reads it in full. The sizes are provisional estimates (criteria about 5 to 6 KB after the sketch of 770 words, guidance 10 to 15 KB). What the organization costs in practice and whether it works is established by the agreed trials.

**Not established:** whether an agent follows the route on an ordinary edit. The criteria are not re-attached after a compaction; the route in `AGENTS.md` is, so they can be read again.

## Findings

- **The evaluation runner cannot start a repository-internal skill.** `setup` in `evals/run.py` refuses a case whose skill is not in the plugin, the first turn sends `/hive:<skill>`, and the project of a case is built from fixture files. The first version of `skill-authoring` is therefore tried by hand. Whether repeatable cases for it are worth building is open until the trials show what they are worth; it is no prerequisite of this change.

## Open Questions

None
