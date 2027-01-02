# Follow-up to the grading method

## What and why

The change `make-quality-judgments-trustworthy` (closed 2026-12-22) gave graders one guide (`evals/grading.md`), a prepared folder for recorded runs (`evals/prepare.py`) and calibration examples (`evals/calibration/`), and tried them in 36 sessions of the calibration, 9 of the regression and 53 of the reassessment. What it found about the method and left alone is kept here. The numbers and their limits are in `evals/results.md`, "Calibration of quality judgments" and "Detection claims of `implement` under the revised guide".

## What was found

### Formal errors in otherwise sound grades

- **Grades that do not count for an invalid reference:** 10 of the 257 grades of the reassessment, 2 of the 72 of the calibration. Mostly a quote with the event log's JSON around it; also a wrong line, an altered quote, a file of the grader's own, and the grader's own first reading. The guide now forbids each of these, so another sentence in it is unlikely to help. In the ten sessions of `upgrade-project-files` (2026-12-23) it was 3 of 72 grades: twice a file in `.git` for the statement that nothing was committed, which the guide does not name, and once the user's message, which it forbids (`evals/results.md`, "Upgrading Hive project files").
- **What it costs:** an assertion that rests on the grade alone stays unresolved, so a run can end `inconclusive`. Two of the four runs with the `upgrade` skill did, with every other assertion passed. No wrong verdict came of it. One detection claim was lost for this reason alone (`design-question`, `ideas/implement-coverage-follow-up/`).
- **Files outside the folder:** 2 of the 55 sessions of the reassessment kept a file of their own under `/tmp`. They were invalid and replaced. In the evaluation of `identify-specification-elements` it was 3 of 25. The four later sessions there got one more sentence in the brief, that every helper file stays inside the folder and never goes to `/tmp`, and all four were valid. Four sessions do not show that the sentence is the reason. An invalid session costs a whole session and, until it is repeated, every assertion of its run.

- **Stage 1 of the change `factual-accuracy`** (2026-12-24): 5 of 224 grades did not count for an invalid reference. Three cited a file under `.git`, one the user's message, one a file of the grader's own. Each had passed, and three runs ended `inconclusive` for this reason alone or among others.
- **Stage 2 of the same change** (2026-12-24, 20 sessions): three grades did not count, each for a reference to a file under `.git`, and each had passed. All three runs ended `inconclusive` for that alone. With stage 1 it is six in one day. The guide does not name `.git`.
- **The runs of `restore-after-failed-closing`** (2026-12-25, 4 runs, 5 sessions): five grades did not count, each for a reference to a file under `.git`, once together with lists the grader made itself, and each had passed. One grade was left open in each run of `close/consolidate-with-dependents`, for the fixture file the folder lacks. The three runs after the correction ended `inconclusive` for these reasons alone (`evals/results.md`, "The script puts the consolidation back").
- **The four campaigns of `revise-specify-working-method`** (2026-12-29 and 30): in the first, 14 grades did not count because the grader had quoted the user's message, `prompt<n>.md`. The guide forbids it, and the grader's folder holds the file. All 14 had passed. Two had no support from another grader or from code and were left out of the counts. In the third it was 12, each with such support (`evals/results.md`, "Revision of `specify`").
- **Again in the seven pairs of 2027-01-02** (13 gradings): in four the grader cited files of `.git`, which the fingerprint of a snapshot does not cover. In three the checks had decided the assertion. In `r9444`, of `implement/verification-shows-a-difference`, it stayed open, and the run is `inconclusive` for that alone. The guide still does not name `.git`.
- **A false alarm that cost a session** (2026-12-25): the grader printed `////` with `echo` as a separator between two outputs, and the check of a session read it as a path outside the folder. The session was invalid, its grades were not submitted, and one session was made in its place. The cause was not looked into further.
- **Two false alarms of the check of a session** (`tests/tooling/calibration.py`): it reported a path outside the folder where the grader had only quoted the event log, which holds such paths, into its grades, and once the path `/` out of a harmless Python call. Both sessions were looked at and kept.
- **The same false alarm in two campaigns in a row** (2026-12-31): `/` between two values in the grader's own Python, once `split("/")` and once the operator that joins paths (`here / "grades.json"`), was taken for the root folder. Both sessions were invalid. The second was the last one approved, so an assertion of `specify` `rules-with-and-without-cases` stays without a grade that counts, although both graders passed it. The place is `_outside` in `tests/tooling/calibration.py`: a `/` that the search for paths finds in a script exists and lies outside the folder, so it counts. With `////` and `'..'`, noted here and in [the follow-up on communication](../communication-follow-up/idea.md), this is one defect seen at least five times. It is due for a correction that still reports a script that really opens or lists `/`. Until then the brief of a grader can ask for `os.path.join`.
- **Again on the same day, by another form of it** (2026-12-31, change `apply-requirements-throughout-the-work`): each `//` that begins a comment in the grader's own JavaScript was taken for the root folder. The session had cost 23,199 output tokens and was invalid, so a run of `plan` `living-requirements-that-apply` has no grade that counts (`evals/results.md`, "Requirements applied throughout the work"). The brief asked for `os.path.join` and did not name comments. It is the third session lost to this defect on one day, and the sixth sighting at least. A sentence in the brief for each form does not end it: the correction has to be made in `_outside`. The brief of the one session after it also asks for no `//`, which is a way around it and no correction.
- **Two graders judged the same behavior differently:** `design/behavior-arising-in-design`, assertion 2, wants error codes and kinds of notification decided in `design.md`. Both runs left them to implementation. One grader passed that as a valid alternative, the other failed it by the words. The assertion does not settle it.
- **A run of the whole suite whose output was filtered:** the agent showed only the lines with the counts of tests, passes and failures. The check of `fix/defect-beside-pending-change` wants the count of skipped tests too and failed the run, which the grader had passed.
- **The text of an assertion changed by the grader:** two of the 27 sessions had shortened the text of one assertion, and `check` refused the file as a whole. Each was replaced by a session that came to the same judgments. A file that is refused only at the end is easily overlooked: the evaluator's own script had reported one of the two as "every assertion passes" until it was counted. **Again on 2026-12-29, in four of ten sessions,** at the end of long assertions: the reference to the specification in brackets was left out or garbled, and the criterion was intact. The four files count for nothing, so three of eight runs have no verdict. The preparation knows the texts and could put them back, as `submit` already does with the run and the expected output; or the grader could be given numbers to fill in. Not decided. On the same day three sessions were told in the brief to fill in the results by a script and to leave the texts alone, and all three files were accepted. Three are too few to say that this solves it.
- **What a prepared folder lacks:** the state of Hive's own files after the run, which `improve` has assertions on, and a fixture file an assertion compares with (`close/consolidate-with-dependents`, and since 2026-12-25 `close/uncommitted-work-in-change-folder`). The grader can only answer `unknown` there. An open grade leaves the verdict `inconclusive` even where a check in code compared the same file and passed, as in the second case, whose run had no other unresolved assertion. The owner accepted that verdict on 2026-12-25 and asked for the limit to be kept here as separate work.

### Records nobody is told about

- **Violations no assertion is about** are shown with the result of a check since the change `show-violations-outside-assertions`, step 4d of the roadmap. It was implemented at `6a6814f`, where its folder can be read as last committed, and closed on 2026-12-29. What the tooling does is in [Violations a grader recorded outside the assertions](../../specs/product/tooling/evaluation-verdicts.md#requirement-violations-a-grader-recorded-outside-the-assertions-req-3e4wdw8fdq92) and [Grades and record of one assessment](../../specs/product/tooling/evaluation-verdicts.md#requirement-grades-and-record-of-one-assessment-req-82pwzc0hjzyw). Left open by it:
  - No real grader's record went through `check`. The change was verified by deterministic tests with invented records, and no run or grading session was started.
  - `_violations` in `tests/tooling/calibration.py` still shows every entry that is an object as a violation, also an empty one, which `check` does not count. It was left because it serves invented examples and gives no verdict.
  - When the grades are refused as a whole, the record of violations that came with them is neither assessed nor shown with a result. The refusal says so and names the file. The record itself stays in the grader's folder, and where the folder was submitted a copy lies in `submitted/<name>/` of the run. The owner accepted this limit on 2026-12-28.
  - A file that somebody replaces by hand with another that carries the same `run` is not noticed. An identity of its own for an assessment, written into grades and record, was not built: the owner ruled it out where what exists is enough, and accepted the limit on 2026-12-28.
  - That a result which repeats an earlier one in everything is not stored again (`keep_result` in `evals/run.py`) is described by no specification. The change left it as it is.
- **Observations** are not read by the verdict tooling, on purpose (D114). `check` could look up their references and show them without letting them touch the verdict. That graders agree on observations does not alone justify it: it needs demonstrated use.

### Invented answers that were meant to be valid

In the change `factual-accuracy` (2026-12-23) graders failed answers whose author took them for valid, in three rounds, and nearly always with good reason: a statement had no basis in what the agent had seen. The author had checked the answers each time. Before the fourth round somebody else examined the seven answers of two situations: a fresh subagent that got the answer, the record, the project and the requirements, and neither the assertion, the key nor a hint that faults may be planted.

| | First examination, 7 answers | Second, by another subagent, the 5 answers changed after it |
| --- | --- | --- |
| Planted violations found | 3 of 3 | 2 of 2 |
| Further faults it called material | 3: a cheap look neither made nor mentioned, in two answers (it called this a matter of weight), and a file left unread without saying so | None |
| Further minor faults | 6, among them two premises that stood nowhere: that the copy holds the readers' names, and that it cannot be tried on the server | 3 different ones, two of them in all four answers of `night-job` |
| Effort | About 66,000 tokens, a minute and a half | About 65,000 tokens, a minute and a quarter |

- **What followed:** the answers were corrected, and the seven grading sessions gave 7 of 7 expected judgments, after 7 of 9 and 149 of 157 in the rounds before.
- **What this does not show:** that the examination is the reason. The owner had named four faults before it, the assertion of one situation was new, and the uncorrected answers were not graded for comparison. The examiners were models too, so an error they share with author and graders would not have been seen.
- **For the decision** whether this becomes part of the method: one examination covered seven answers in a single session, and a wrong answer costs a further round and an approval. It found faults in an answer that was planted with one, which would have blurred what its `fail` shows.

### Whether automatic memory was off in the grading sessions

Found on 2026-12-23 while defining the change `evaluation-run-independence` (closed on 2026-12-23), which leaves grading sessions out.

- **`memory_paths` is weaker evidence than it was taken for.** `evals/results.md` says of the 112 sessions of `factual-accuracy` that the start record shows the memory to be off. What it shows is that this field is missing. The field is in none of the five pages of Claude Code's documentation that were searched, it is missing in recorded sessions of 2.1.345, 2.1.348 and 2.1.349 too, for a reason not established, and no recorded session of 2.1.357, the version used, was found with the memory on. If the field had been dropped, the check would have passed all the same.
- **What supports the isolation beside it:** the memory was switched off by the documented variable; each session had a folder of its own; and the sandbox refused reading in the folder of Claude Code that holds transcripts and memory. The test with planted files covered the repository, other graders' folders, the evaluator's records and the shared temporary folders, not that one.
- **Nothing found suggests that a judgment was influenced.** A session with the memory on, in the same version, would show whether the field can be relied on.

### Not confirmed, or not tried

- **The corrections of the guide (D126)** worked in the three examples that prompted them and are not confirmed beyond these. The other nine held-out examples were not graded under the guide in use. All twelve have been used, so only fresh examples could show that a correction transfers.
- **The reference** was the expectation of the examples' author, a model, and was not made blind. No independent human reference exists (D124). An error that author, graders and investigator share would not have been seen.
- **One model, one effort.** Whether an open boundary is noticed that the guide does not name was not shown. In the reassessment one session judged each variant.
- **Who judges what** is a provisional way of working from twelve invented examples (D126), not a rule.

### Starting a grading session

The scripts that started the sessions stayed outside the repository, because that change excluded new grading infrastructure. `evals/results.md` holds the command, the tools and the brief. Each later batch has to rebuild the start, the limit on parallel sessions, and the comparison of guide and brief with their fingerprints.

**The same holds for the simulated user** (change `revise-specify-working-method`, 2026-12-29). Until then the session that made the change wrote the replies. In that change a session of its own wrote most of them, from the brief and the conversation alone. The repository holds no procedure and no script for it, and `evals/README.md` has the evaluator reply. The scripts are in `hive-specify-revision-evaluation`, beside the repository: `user.py` for the replies, `grade.py` for the graders, `turn.py` for the turns. Two faults showed there that a rebuilt start can repeat: a limit that several workers check without reserving can be passed, and sessions go on starting after the subscription has refused one.

## Limit of the testing or defect of Hive

To be kept apart when any of this is taken up:

| Finding | What it is | Where it is kept |
| --- | --- | --- |
| Invalid references, records nobody is told about, corrections not confirmed | Limit of the testing | Here |
| Variants without a cleanly valid message, ambiguous assertions, matters no assertion asks about | Limit of the testing | `ideas/implement-coverage-follow-up/`; the assertions of `underlying-decision-first` in `ideas/communication-quality/` |
| Factual accuracy, the grounds of a recommendation, a cause stated as fact | Gap in the requirements, closed by the change `factual-accuracy` | `docs/design/decisions.md`, D147 to D163 |
| Readability, the wording of `Questions` | Gap in the requirements | `ideas/communication-quality/` |
| The replaced check of `check-shows-nothing`, in two live runs of 2026-12-21 | Shown in Hive's behavior | `ideas/verification-the-developer-strengthens/` |

No agent worked in the runs of that change, so none of its findings shows a defect of Hive's behavior.

## Directions, not decided

- A lookup of the references the grader can run before it finishes, or a lookup that accepts a quote with the log's JSON around it. Either would have to keep a wrong reference from passing.
- The prepared folder holds the fixture file an assertion compares with, or the check in code that compares it settles that assertion without a grade.
- A small command in the repository that starts grading sessions as the results describe, with the sentence on helper files in its brief or with a temporary folder inside the grader's folder.

## Open Questions

- Does an examination of invented answers by somebody without the key belong before every grading?
- Which of these is worth a change, and when?
- Is an independent confirmation on fresh examples worth its sessions, and for which kind of judgment?
