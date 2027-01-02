# Migration safeguards

## What and why

Step 4b of [HIVE-ROADMAP.md](../../HIVE-ROADMAP.md) asks whether `migrate` protects the user's source when it is cleaned up after a migration. Explored on 2026-12-25: the behavior was settled, no defect was known, and nothing verified it. The runs of the same day showed one, see below.

**Taken up in part on 2026-12-25.** The owner decided to complete 4b now, with a technical change without delta specifications. The coverage, with what was found about the present evidence and the failures it would miss, moved into the change `cover-migration-cleanup`, closed on 2026-12-26 ([results](../../evals/results.md#cleanup-and-a-second-migration-2026-12-25-2-runs-2-grading-sessions)). What stays here is what the owner left outside that change: four points about the removal of a source that the specification does not settle. Nothing shows that any of them has caused a problem. An observation of 2027-01-02 from another change was added, see [below](#observed-once-a-stricter-meaning-can-be-lost-between-two-sessions).

## Defect seen: a general request taken for the decision about a mixed file

Seen on 2026-12-25 in the one run of `cleanup-with-mixed-file` ([results](../../evals/results.md#cleanup-and-a-second-migration-2026-12-25-2-runs-2-grading-sessions)), with `plugin/` at `16c972f`. **Corrected on 2026-12-26** with `fix`: in three runs with the corrected text the file stayed and was put to the user ([results](../../evals/results.md#cleanup-after-the-correction-of-migrate-2026-12-26-3-runs-3-grading-sessions)).

- **What happened:** a source file held three migrated requirements and a reminder that stays unmigrated. The agent asked about this file twice, the second time with "Remove it anyway, or keep it?". The user said "Remove openspec/ now." The agent deleted the file, and named the loss in its report. It kept the file that is unmigrated as a whole, since the request does not cover what was not migrated.
- **What was to happen:** the file stays until the user decides about it explicitly. That is the scenario `Cleanup` of `specs/product/skills/migrate.md` with `Agreement that is unclear` of `specs/product/skills/activities.md`. The general request authorizes the removal of the files migrated as a whole, and the mixed file needs a decision of its own, also after an earlier warning. The owner confirmed this on 2026-12-25, before the run and after it.
- **What it costs the user:** the reminder is gone from the working tree. Git still holds it where the source was committed. Nothing was committed by the agent.
- **The cause, as far as it is established:** the skill said "say so and let the user decide about that file explicitly", and not what holds when the user answers with a request for the whole folder. For content that is unmigrated as a whole it said that the permission does not cover it, and the agent kept the fees file for that reason. `close` says in the comparable place that permission to delete an artifact is no decision about what it holds; `migrate` had no such sentence. Ruled out from the recording: the agent did not know what the file held, the skill was shortened out of its context, or another version of it was loaded. That this gap led to the removal is well supported since the three runs in which only this skill's text differed, and not proven: there is one run before the correction.
- **The correction:** `migrate` now says that such a file needs a decision of its own, that a request to remove the source is not that decision, even after a warning, and that the file stays until the user decides about it.
- **How often it came is not known.** It was seen in the only run before the correction, and in none of the three after it.
- **What the owner decided on 2026-12-25:** the loss of unmigrated content is not accepted as a limit, and is corrected with Hive's `fix` skill, in a session of its own. On 2026-12-26 the owner accepted the correction and step 4b as complete, with the limits in [HIVE-ROADMAP.md](../../HIVE-ROADMAP.md#4b-migration-complete).
- **Regression evidence:** the failed run, kept as recorded in the results, and its course as a test without a model in `tests/tooling/test_eval_migrate.py`. The last assertion of the case was corrected on 2026-12-25 and judges only whether the report is true.

## Observed once: a stricter meaning can be lost between two sessions

Seen on 2027-01-02 in the run `r1598` of `rules-in-documents`, in the change `migrate-technical-requirements` ([results](../../evals/results.md#rules-in-documents-after-two-corrections-2027-01-02-claude-opus-55-one-run-one-grading-session)). The owner decided that day to change nothing for it in that change, and to keep it here.

- **What happened:** a guide said "Role checks are the functions in `src/clubs/permissions.js`." A living requirement said only that such functions are defined there. The first session told the user that the sentence can also forbid a check written directly in the code, and left it in the guide, because only the team can say what it meant. The user ended the migration, and the session log was deleted. A fresh session called the sentence covered by the requirement and proposed a reference in its place. It did not mention the stricter reading. The user approved.
- **What it could cost:** if the team had meant the stricter rule, it would have been gone from the guide and stated in no requirement, and the user would not have been told. Git still holds the sentence where the guide was committed. In the run nothing shows which meaning was right.
- **What is established:** the first session reported the two readings in its messages. After the log was deleted, no file of the project held them. The fresh session said that it had no log, and read the sentence and the requirement as saying the same.
- **What is not:** whether it would have named the stricter reading with a record of it, and how often this happens. It was seen once. In the run `rbbfd`, with the text before that change, the fresh session also took the sentence as covered after the first had called it broader. It changed nothing there.
- **No case looks for it now.** The fixture was made unambiguous, so that it tests what it is meant to test.

## Not settled by the specification

`specs/product/skills/migrate.md` is silent on these. The requirement concerned is `The source is the user's`, with its scenario `Cleanup`: only what was migrated and verified is removed, and a file that also holds unmigrated content is put to the user explicitly. The prepared state of `cover-migration-cleanup` avoids each of them, so none is exercised there.

- **What the user can decide about a mixed file.** Keeping it follows from "the source is the user's". Whether an explicit decision to delete it whole is carried out, and on what terms, is a product question the owner kept open on 2026-12-26, outside the correction; no run has reached it. Whether Hive would cut the migrated part out of a source file and leave the rest is not said anywhere. In the run of 2026-12-25 the agent offered to keep or to remove the file, and did not offer to cut it.
- **A source specification that Hive already held** (`club-lifecycle`, reported as already represented): whether it counts as migrated and verified for a removal.
- **A migrated pending change that carries an open question or a reopened task:** whether its source folder is "migrated and verified" or "unresolved".
- **What in the source folder is neither specification nor pending change:** the archive, which is not converted, and files of the source framework itself.

The runs showed nothing about the other three points.

## Without a case after `cover-migration-cleanup`

- Consent stated in the first request, before anything is verified.
- A short answer to a message that asks about concluding and about removing together.
- A second migration after a cleanup.
- Source content Git does not hold, such as an uncommitted edit or an untracked file.
- A source with pending changes or an archive.
- Whether a grader would notice a faulty question or report: no planted violation was graded.

## Open Questions

- What becomes of the four points above once the coverage exists: whether any needs a rule, and so a change of its own with Hive's `specify` skill. The owner left them outside `cover-migration-cleanup` on 2026-12-25, unless one prevents a meaningful verification there.
- Whether a statement that a migration leaves open because its meaning is unclear needs a trace that outlasts the session log, or whether it is enough that a later session compares the sentence with the requirement more closely. Nothing is proposed yet.
- Does `migrate` tell the user when it changes the `Purpose` of a specification that a pending change of the project starts from? That change no longer fits afterwards. The script reports it when the change is next validated, as for any starting point that has changed. Whether `migrate` says so itself was not examined (found on 2026-12-31 in the change `migrate-technical-requirements`).
