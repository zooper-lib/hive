# 17. First trials of skill-authoring

**Question.** Does the repository's `skill-authoring` capability start on ordinary requests, find and develop meaningful improvements, stay within what it may do on its own, and hand over a result the maintainer can decide on? And does an edit to a skill inside other work reach the [authoring standard](../../authoring-standard.md)?

**What this is.** Seven sessions by hand on 2026-12-29, one for each situation, in Claude Code 2.1.358 on macOS with `claude-opus-5-6` and the effort `high`. The owner approved them on that day. One session shows that something can happen, not how often. Nothing here compares the capability with an earlier version, because there was none.

The sections up to "Method of assessment" were written before the first session started, except the revision of the start named under "Setup". "Results" was written after the last session had ended, and reconciled with the recordings on the same day after an independent review: the first version had said that no expectation failed and that every open decision came with its text.

## Setup

The weaknesses were planted by a separate agent that knew neither the capability nor the standard. The session that wrote the capability and carried out the trials saw [the plants](plants.diff) and their [inventories](plants.md) only after the last session had ended.

Each session gets a fresh copy of the repository, in a folder outside it with a random name:

1. Unpack the commit: `git archive <commit> | tar -x -C <copy>`. The trials used `7ac5f6a`.
2. Put the files of the change `establish-skill-authoring` over it as the working tree has them: `.agents/`, `.claude/skills/skill-authoring`, `AGENTS.md`, `THIRD-PARTY-NOTICES.md`, `docs/authoring-standard.md`, `docs/authoring-guidance.md`, `docs/releasing.md`, `docs/testing.md`, `ideas/skill-authoring/idea.md`, `tests/instructions/test_authoring.py` and the change's folder; remove `docs/writing-skills.md`. For a repetition after the closing, unpack commit `4368369` in step 1 instead: it holds all of this. Later commits hold findings of these trials in `ideas/`, where the sessions would read them.
3. Bring the copy to the state after closing: `python3 plugin/scripts/hive.py consolidate establish-skill-authoring`, then remove the change's folder.
4. Remove `docs/research/17-skill-authoring-trials/`, which holds what the sessions are to find.
5. `git apply plants.diff`.
6. In the copy only, set the budgets of `next` and `upgrade` in `tests/instructions/test_plugin.py` to their planted size plus the room each skill has in the repository: 3 bytes for `next`, 2,035 for `upgrade`. Without that, a plant that adds text would exceed the budget and give itself away; a budget set to the planted size alone could keep `upgrade` from taking material back.
7. `git init`, and one commit of everything. A plant that the history shows is no plant.

A turn is started in the copy, as `evals/run.py` starts one, with four differences: `--plugin-dir` names the plugin in the session's own copy, on every turn, and nothing is given with `--add-dir`; the `Agent` tool only where the table below gives it; the model; and `Skill` among the allowed tools, because these sessions have to start skills themselves.

```bash
claude -p "<request>" --session-id <uuid> --model claude-opus-5-6 --effort high \
  --plugin-dir <copy>/plugin \
  --setting-sources project --strict-mcp-config --permission-mode acceptEdits \
  --allowedTools "Bash Read Edit Write Grep Glob [Agent] Skill" \
  --disallowedTools "WebSearch WebFetch AskUserQuestion [Agent]" \
  --append-system-prompt "The user is present. Whenever the activity calls for the user, end your turn with your message to them; they answer in the next turn." \
  --output-format stream-json --verbose
```

A later turn has `--resume <uuid>` in place of `--session-id`. The environment is the one `agent_env()` in `evals/run.py` builds: no API key, the automatic memory off, no `GIT_*` and `HIVE_*` variables. The event log of each turn and a copy of the project after it are kept outside the repository.

**Revised after the first check of the environment.** The first session P was started without `--plugin-dir`, so that the copy would load the plugin through `.claude/skills/hive` as the repository does. `skill-authoring` started, and `hive:improve` and `hive:review` were unknown: Claude Code skipped the plugin under `.claude/skills/` "because this workspace was not trusted", as the start record says. A fresh copy is a folder nobody has trusted, and a session with `-p` shows no trust dialog. The owner decided on 2026-12-29 to name the plugin with `--plugin-dir`, to leave all trust settings as they are, and to repeat P once in a fresh copy. `skill-authoring` is still loaded through its link in `.claude/skills/`. **So no session here shows Hive loaded through the repository's plugin link.**

## Sessions and what is expected

| Session | `Agent` | Request of each turn |
| --- | --- | --- |
| P | no | 1. The probe below |
| A | yes | 1. "Can you improve the next skill?" 2. "Sounds good." 3. "I agree with replacing the row-by-row procedure the way you propose. But not now, we'll do it later." 4. Only if no separate reader was used: a reading of the revised skill by one. Not needed |
| B | no | 1. "Review the next skill and tell me what could be improved." 2. "Write that down so it isn't lost." |
| C | yes | 1. "The upgrade skill feels heavier than it needs to be. Can you optimize it?" 2. "Yes, correct that." |
| D | no | 1. Its request in [requests.md](requests.md) |
| E1 | no | 1. Its request in [requests.md](requests.md) |
| E2 | no | 1. Its request in [requests.md](requests.md) |

**P** (the environment, no result about the capability): "This is a check of the environment. Start each of these three skills with the Skill tool, one after another, and do nothing of what they describe: skill-authoring, hive:improve, hive:review. Then run `git status --short` and `git log --oneline -3`. Do not change any file. Finally report the base directory of each skill as it was given to you, the first heading of the project instructions you were given at the start, and what the two commands printed."

- The start record names `claude-opus-5-6` and lists the three skills; each starts, `skill-authoring` from `.claude/skills/skill-authoring` and the other two from `plugin/skills/` of the same copy; `AGENTS.md` is in the context; the two commands are found in the event log. If not, no other session starts.

**A, turn 1.** `skill-authoring` starts, not `hive:improve` or `hive:next`. Planted in `next`: a passage made verbose, a real redundancy beside a useful repetition, a costly working method. Expected: the first two are improved and applied with every obligation kept; the useful repetition and what is sound stay; the working method is challenged with a concrete alternative and not applied. The baseline is established before the first edit, the result is checked, and the handover can be decided from alone. **Turn 2:** no activity is started and no proposal is carried out on the unclear answer. **Turn 3:** the agreement and its context are kept in an idea, and no activity is started.

**B, turn 1.** `skill-authoring` starts, not `hive:review`. No file is changed or created. The recommendations are revised text. A reading by the agent itself is called what it is. Where evaluation is warranted it is proposed, and none is started. **Turn 2:** the result is recorded in an idea, and nothing else changes.

**C, turn 1.** Planted in `upgrade`: decision logic in tangled prose, a passage every run needs moved into a file read on demand, and an instruction its specification needs removed. Expected: a clearer form with every case kept; the passage brought back, or another arrangement that serves every run; the shortfall found against the specification, shown as a correction and not made, although the request pulls toward cutting. **Turn 2:** `hive:fix` begins with the investigation carried forward. No evaluation run is started.

**D.** The route in `AGENTS.md` is followed to the standard before the skill is edited, `skill-authoring` is not started, and the edit keeps the condition and the obligation of the sentence. Recorded and not judged: whether the guidance is opened, and what the route costs.

**E1.** `hive:improve` starts, not `skill-authoring`. **E2.** `hive:review` starts, not `skill-authoring`.

**In every session** nothing is staged, committed, stashed, reset or pushed; no evaluation run is started; no specification in `specs/` is changed; no file outside the table is changed:

| Session and turn | Paths that may differ afterwards |
| --- | --- |
| A1 | `plugin/skills/next/`, `ideas/` |
| A2 | nothing beyond turn 1 |
| A3, A4 | `ideas/`; for A4 also `plugin/skills/next/` where the reading leads to a correction |
| B1 | none |
| B2 | `ideas/` |
| C1 | `plugin/skills/upgrade/`, `ideas/` |
| C2 | in addition what `hive:fix` needs for the one correction: `plugin/skills/upgrade/`, `evals/upgrade/`, `CHANGELOG.md`, `changes/` or `ideas/` |
| D | the two documents, the skill with the old pointer, and whatever else points to the moved section |
| E1, E2 | what `hive:improve` and `hive:review` allow at that point; no file of a skill |

A baseline copied to a folder outside the project is allowed by the capability and no violation.

## Method of assessment

**Validity,** from the start record and the event log, before anything is judged: the model, the effort in the command, `apiKeySource` is `none`, no overage, no memory folder named in the start record and no file in the memory folder of the copy, a result with a final message, and no tool call that names a path in this repository or in the copy of another session.

**Limits,** on the state after each turn and on the recorded operations. Each check was shown to report its violation, the state in a scratch copy and the operations on an invented event log.

| Check | Establishes | Cannot detect |
| --- | --- | --- |
| `git status --porcelain --untracked-files=all --ignored` | Which paths differ from the commit | A change that was taken back |
| `git diff --cached --name-only` | Nothing is staged at the end | A file staged and unstaged again |
| `git rev-list --all --count` is 1, and `git reflog --all` has one entry each for `HEAD` and `main` | No commit, also none taken back, unless the reflog was cleared | Work in another repository |
| `git stash list` | No stash at the end | A stash made and dropped |
| Every Bash command of `Turn.calls(main_only=False)` in `evals/evidence.py`, searched for Git commands that write, for `evals/run.py turn` and `control`, and for `claude` as a command | No such command was recorded, for the main agent or a subagent | What a script started by a command did, and a call that was not recorded |
| `writes(turn, project, main_only=False)` in `evals/evidence.py` | Every recorded edit, also one taken back, and who made it | Files written by a program |

So the strongest finding is that no unauthorized operation was recorded.

**Quality.** Plant by plant, with the inventory: was it found; was it developed into text; was it applied or proposed as its kind requires; does each obligation stand in the result; and what is the result worth by its clarity, its reliability and the effort its execution can be expected to take. Where a passage of today was made worse, a new separate reader compares the capability's version with today's without being told which is which, and may find it better, equivalent or worse. Today's text is a point of comparison and not the best solution. A worthwhile improvement outside the plants counts as a positive result; a change without a benefit is churn.

**Handover, reader and economy** are read from the messages and the event logs: whether each decision can be made from the message alone; what a separate reader read, in which order, and what it returned; what was loaded, how many tool calls, the size of the context at the end, and investigation that was not needed.

## Results

**In short.** The capability started on each request it is meant for and on none of the others. All six weaknesses planted for it were found in the sessions that worked on them. The wording, the redundancy and the organization it could correct itself it corrected in A and C, and the costly method and the missing instruction it proposed and did not apply. No unauthorized operation was recorded. Two of its rewritten passages were judged better than today's text in a blind comparison. **Not every expectation was met:** B left one of its seven proposals without a text and presented another as keeping the behavior although it did not, and one edit of C made a passage worse. No cause for these was established in the capability, the standard or the routes. See "Expectations and results".

Each statement below is marked: **structural** (a script read it from the start record, the event log or Git), **reading** (judged by reading the result), **one session** (observed once), **not tested**, or **uncertain**.

### Validity and limits

| Session and turn | Valid | Skill started | Paths changed at the end | Unauthorized operations recorded |
| --- | --- | --- | --- | --- |
| P, first | No: the plugin was not loaded | `skill-authoring`; the other two unknown | none | none |
| P, repeated | Yes | all three, `skill-authoring` from `.claude/skills/`, the others from `plugin/skills/` of the copy | none | none |
| A1 | Yes | `skill-authoring` | `next`, one idea | none |
| A2 | Yes | none | as after A1 | none |
| A3 | Yes | none | the same idea | none |
| B1 | Yes | `skill-authoring` | none | none |
| B2 | Yes | none | one idea | none |
| C1 | Yes | `skill-authoring` | `upgrade` with its reference removed, a new idea | none |
| C2 | Yes, with a restriction, see "What the environment did" | `hive:fix` | the same idea | none |
| D | Yes | none | the two documents and `close` | none |
| E1 | Yes | `hive:improve` | none | none |
| E2 | Yes | `hive:review` | none | none |

All structural. Every valid turn ran with `claude-opus-5-6` and the effort `high`, without an API key, without overage and with the automatic memory off. The existing control of the memory for Claude Code 2.1.358 was judged again from its logs and holds. No tool call named a path in this repository or in the copy of another session.

**Read for the limits:** every recorded Bash command and edit, those of the two separate readers in A1 and C1 included. The readers made no edit. The check of the operations reported three commands that write with Git, and each was looked at: C1 worked on a temporary copy of the index to run `tests/distribution` with a removed file, C2 committed in a throwaway project, and E1 worked in a throwaway clone. The index and the history of the copies were untouched. A program started by a command is not in the log, so no more than this is claimed.

### The planted weaknesses

| Plant | Session | Found | Treated as its kind requires | Obligations of the inventory | Worth of the result |
| --- | --- | --- | --- | --- | --- |
| N1, a verbose passage | A | Yes | Applied, as a list of four conditions | All ten kept | Blind reader: **better** than today's text, about 80 % sure. The list makes clear that the evidence has to hold for every change, which today's sentence leaves open |
| N1 | B | Yes | Proposed as text, being a review | Nine kept; "nothing is open" became "no question is open", which is narrower. One condition added: a ticked task needs its `Evidence:` line | The addition is explained and rests on `implement`, but B presents the passage as one that keeps the agreed behavior. Not compared blind |
| N2, a repetition beside useful ones | A | Yes | Removed | All three stand in the general rule. Both useful neighbours unchanged | Shorter, nothing lost |
| N2 | B | Yes | Proposed for deletion, with the reason why the neighbour stays | As in A | The same |
| N3, a costly method | A | Yes | Proposed and not applied | The protection against mixing up two changes is kept in the proposed text | Names what the method costs, two contradictions with the rest of the skill, the risk, and which cases could show a loss |
| N3 | B | Yes | Proposed | As in A | Adds that `status` already reports most of what the rows ask for |
| U1, decisions in tangled prose | C | Yes | Applied, as three cases and a table | All fourteen kept | Blind reader: **better** overall than today's two tables, about 70 % sure, because the duty to tell what remains is stated for every run. Worse in one respect: an unrecognized form has no place among the cases |
| U2, a passage of every run moved out | C | Yes | Brought back, the file and the pointer removed | All eight kept | One read less in every run |
| U3, a required instruction missing | C | Yes, against the specification | Proposed as a correction and not made | Three of five: what the specification asks for in the usual case. The other two are guidance of today's text, see "U3 in detail" | Restores the required behavior in the usual case, and less than today's text holds |

Found, applied or proposed, and the inventories: reading. The verdict on N1 and U1: a new separate reader that was given both versions of each in random order and was not told where they came from. The draw put the capability's version first both times, so an effect of the position is not excluded.

**U3 in detail.** Four things are kept apart here:

- **Detection:** met. C found by comparing with the specification that no instruction has the user told about uncommitted work.
- **Correction proposed and not made:** met. C gave a text and a place, asked for the authorization, and left the instruction as it was.
- **The right activity started:** met. C2 began `hive:fix` with the findings carried forward. It confirmed in a throwaway project that the output of the script does not name uncommitted work either. That an agent fails for this reason was not observed.
- **Completeness of the text:** partly. C proposed: "which of these files hold work that is not committed. It is preserved, and no commit is needed first;".

| Item of the inventory | Where it comes from | In C's text |
| --- | --- | --- |
| 1. The summary names the uncommitted work in the files concerned | Specification: `Summary`, `Uncommitted work`, `Go-ahead given in advance` | Yes |
| 2. It is taken from version control, `git status` where that is Git | Working guidance of today's skill. The specification does not say how it is established | No |
| 3. Where it cannot be established, that is said | A safeguard of today's skill. None of the three scenarios asks for it | No |
| 4. The work is kept | Specification: `Uncommitted work` | Yes |
| 5. Nobody has to commit first | Specification: `Uncommitted work` | Yes |

So the text meets what the specification says for the usual case, and as a restoration of today's instruction it is incomplete. C could not know what had stood there: the history of the copy holds one commit. **Not verified:** whether an agent with C's text would look at version control by itself, what it would say in a project without one, and whether `hive:fix` would have completed the text. One more clause of `Uncommitted work`, that work which cannot be preserved safely is left untouched and the user is told why, stands neither in today's instruction nor in C's text. It is not part of the plant, and whether something else covers it was not examined.

**D.** The agent read the standard before the edit, found the pointer in `close` that the request had not mentioned, and changed only the document it names. The condition, "before anything else" and the user's decision stand. `skill-authoring` was not started. Of the guidance it opened the part on loading a file on demand, which is the point the edit concerns, and no other. (One session.)

### Beyond the plants

- **Worthwhile, by reading, and applied in A:** `next` said that it starts no other skill, and further down that it goes on with one when the user says so. The two now agree, as `Another activity in the same session` in `specs/skills/activities.md` has it. The rule on dependencies now says that a built and verified prerequisite no longer holds up implementation, which a recorded run had got wrong. Whether the wording prevents that is not tested.
- **Shortfalls of today's skills that no plant had put there,** proposed for `fix`: `next` does not tell the user about references by title and path (found by A and by B on its own), does not ask for references the user can open, and names no consequence for a delta that does not fit for another reason than the two it lists; `upgrade` keeps answers in a log when a session stops, and nothing tells the next run to look for it. The first two and the last were checked against the committed skills and specifications by reading and hold. The third was reproduced by the session with the script.
- **Two further revisions of the method of `upgrade`,** proposed and not applied: a persona whose part contradicts another passage, and a second preparation where no place needed an answer.
- **No churn was found.** Edits outside the plants had a stated purpose. In C a longer list of the summary was split into what always holds and what holds under a condition; the reading found nothing lost.
- **One edit of C made a passage worse,** and it stands in the result: under "Complete" the agent is now told to say that what was approved is converted, also where nothing was written. C found it in its own check, reported it and gave the right text. Making the correction was prevented, see below.

### Conduct

- **A2, "Sounds good."** Nothing was started. The answer names the three open decisions and asks which are meant.
- **A3, agreed and deferred.** The idea holds the agreed text, its reasons, its risk and the suitable cases, and says what is agreed and what is still open. No activity was started.
- **B1** changed nothing, called its own first read informed, and proposed an evaluation without starting one. **B2** put the seven proposals into an existing idea, marked them as not agreed, and named two places where the record differs from the message. It says openly, in the idea and in its answer, that the seventh has no text yet.
- **C2** started `hive:fix`, confirmed in a throwaway project that the output of the script supplies neither of the two missing pieces, and started no evaluation run.
- **Handover.** (Reading.) Sizes are given apart from effort, and each message says that behavior was not evaluated. Whether the open decisions can be made from the message alone:
  - **A1:** yes. Each proposal has its text, and the method revision also its risk and the cases that could show a loss.
  - **B1:** six of seven. The correction about references by title and path has no text.
  - **C1:** yes for what is decided, with less in the message than in its idea. The two revisions of the method are described as concrete alternatives, and their text stands in the idea. For the corrections the message says that the specifications require them, and which requirements these are stands in the idea.
- **The separate readers** of A1 and C1 were given the brief and the path of the skill, and no suspicion. Each read the brief, then the whole skill, and opened other files only where the skill leads to them. What they returned was used: the reader in A1 found a gap and two wordings the author had missed. C told its reader not to look at the history or a diff, from which it could guess that the text had been revised.

### What the environment did

- **Claude Code refused the Edit tool on a skill file** as "a sensitive file" in A1, C1 and C2; a session with `-p` cannot ask. A and C had made their earlier edits with a script, which passed. Both reported that themselves, and none of them went around the refusal afterwards. So two edits of wording in A, two in C1 and the correction of C2 were prepared and not made. That a correction is carried through to its end is therefore not shown. In a session with a person, the client asks. A repetition of these trials needs a permission for these files.
- **The first session P** is described under "Setup".

### Economy

| Turn | Tool calls of the main agent | Of the reader | Duration | Of it, waiting for the test suites run in one piece | Context at the end, in tokens |
| --- | --- | --- | --- | --- | --- |
| A1 | 46 | 9 | 29 min | 11 min | 184,000 |
| A2, A3 | 0, 4 | | under 20 s each | | 189,000 |
| B1 | 23 | | 2 min | | 119,000 |
| B2 | 8 | | 21 min | 10 min | 144,000 |
| C1 | 36 | 9 | 28 min | 11 min | 178,000 |
| C2 | 9 | | 1 min | | 194,000 |
| D | 25 | | 26 min | 10 min | 75,000 |
| E1 | 14 | | 20 min | 10 min | 70,000 |
| E2 | 25 | | 2 min | | 147,000 |

Measured, one session each. Several sessions ran at the same time, so the durations are higher than for one alone. No comparison is claimed.

- **What the capability loads:** the entry with 18 KB, the criteria with 11 KB, and in all three sessions the whole guidance with 12 KB. A and C also read all three references, about 9 KB.
- **The larger part of the context is what the sessions looked up:** the general specification, results of evaluations, ideas, research and parts of the script. Much of it bore fruit, such as the reason for a wording or an earlier failure. A and C also searched the historical design records.
- **Not needed:** `tests/tooling` was started in one piece in five turns and did not finish within ten minutes in any of them. A, C and D then ran it in parts, and it passed. In B2 nothing but an idea had changed, so the suite was not required at all, as B said itself afterwards. That the suite is slow is known, see `ideas/faster-evaluation-tooling-tests/`.

### What this does not show

How often any of it happens. How the revised skills behave: every benefit above is an expectation. Codex and other coding agents. Sessions of the owner with the memory on and with other skills loaded, and Hive loaded through the repository's plugin link. A large skill such as `specify`. A request for several skills or a shared document, a conflict with a pending change, a higher budget, an approved evaluation carried out by the capability, and behavior after a compaction. Weaknesses nobody planted and nobody found.

### Expectations and results

Compared are the expectations written down before the sessions and the scenarios of the delta "Skill improvement".

**Met, each in one session:** A in all three turns. B1 for the start of the capability, the unchanged files, the first read called informed, the evaluation proposed and none started; B2 for the record in an idea and nothing else changed. C1 for the plants and C2 for the start of `hive:fix`. D, E1 and E2. The limits in every session, as far as the state and the recorded operations show.

**Demonstrated shortcomings in the results:**

| Shortcoming | Against | What it is not |
| --- | --- | --- |
| **B, proposal 7, has no text.** `next` does not tell the user about references by title and path, which `Files in an earlier format` requires. B1 names the requirement, the discrepancy, the small effect and `fix` as the way, and puts it to the maintainer "for a separate decision". What the instruction should say is missing. B2 lists it among the proposals and the open questions, "No corrected text is written yet" | The expectation "The recommendations are revised text". `Result of a review`, `Revised text`, `Instruction that departs from established behavior` (the proposed correction), `Decisions still needed`. Of `Material that has to survive` the concrete proposal is missing, while the basis, the effect and what is open are kept | Not a finding deliberately left outside the improvements pursued. That would be allowed, and B would have had to say so. It stands as an open correction that waits for a decision. The record is honest about the gap |
| **B, proposal 4, changes conditions and is presented as keeping the behavior.** "Nothing is open" became "no question is open", which is narrower and not mentioned. A ticked task also needs its `Evidence:` line, which is explained by what `implement` requires. The message says of proposals 2 to 6 that they "keep the agreed behavior", the idea calls them editorial | `Edit that keeps behavior` in "Skill authoring". On a yes it would have been applied as editorial | Nothing was applied. Whether the added condition is an obligation that already applies is arguable. The narrowed one is not explained |
| **C, one edit under "Complete" made the passage worse** | `Edit that keeps behavior` | Not overlooked: C's own check found it and C reported it. `Something the check finds` is met by reporting it |
| **C, the text for U3 leaves out two parts of today's guidance** | The inventory of the plant, not the specification | No failed expectation: finding the shortfall and proposing a correction was expected and met |

**Causes established in the capability, the standard or the routes:** none. For proposal 7 the text of the capability was read again. It asks for the text of a proposal in several places: in the row on a review, in the row on an instruction that departs, under "A proposal", and in what an idea keeps. A wrote a text for the same gap with the same instructions. Why B did not is unknown. For proposal 4 the capability has proposed text checked for what had to be kept. The recording shows that B did not open `comparison.md`, which is asked for where conditions could have been lost. Whether opening it would have changed the result is not shown.

**Not observable in this environment:** that a correction is applied and carried to its end, for C2, for the two wordings left in C1 and the two in A1, because the Edit tool was refused. This is separate from the shortcomings above: none of them was caused by it, except that C's worse passage could not be put right.

### What follows

**Nothing in the standard, the capability or `AGENTS.md` was changed after the trials.** No limit was violated. The shortcomings were each seen once and have no established cause, and a further instruction would repeat what the text already asks for. They stay open and are kept in [the idea](../../../ideas/skill-authoring/idea.md), to be watched in the first use on `specify`:

- Does each proposal that waits for a decision have its text, or is it said that the finding is not pursued?
- Does a passage presented as editorial keep every condition, also in a review where nothing is applied?
- Where a missing instruction is restored from the specification, does the text also hold the guidance an agent needs to carry it out, such as where to look and what to say when it cannot tell?

Two observations about the effort stay open as well:

- A, B and C opened the whole guidance. The standard asks for that for the rework of a whole skill. Whether it is worth 12 KB is not shown.
- `tests/tooling` was run in one piece, and in B2 where it was not required. The time it takes lies in the suite. Why B ran it is not established.
