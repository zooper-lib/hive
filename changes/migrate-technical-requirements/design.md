# Migrate technical requirements

## Decisions

### The script judges and takes back what a unit added from its staged delta, with the operations it has

Decided on 2027-01-01 as the way to meet what is fixed. The owner's decision of that day and the deltas for [Migrating specifications](specs/product/skills/migrate.md) and [Specification tooling](specs/product/tooling/specification-tooling.md) say what has to hold. Three living requirements fix where the script takes it from: what is staged is the only record of a unit the tooling reads (`Directory that is gone`), which specifications belong to a unit is taken from its staged deltas and compared in the run that removes (`Compared in the same run`), and keeping earlier contents for a staging directory is refused (`Nothing to put back`), all in [Specification tooling](../../specs/product/tooling/specification-tooling.md). So nothing is kept when a unit is written. What a unit added is read from its staged delta: the requirements by the IDs the delta creates, and the earlier `Purpose` from the `Before` of its operation.

- **A second shape in [Unit](../../plugin/scripts/hive.py#L1648).** Besides a delta that introduces a specification, it judges a delta that targets an existing specification and holds only added requirements, at least one, and at most a changed `Purpose`. The specification is found by the ID the delta targets. Every other delta stays one that cannot be judged, as today.
- **Stands, missing, differs.** Each added requirement is looked up by its ID and compared, from its heading to its last line with content, with what consolidating writes for it in the line endings of the specification. The `Purpose` is compared with the `After` of the delta. All there and exact: it stands. No added requirement there, and the `Purpose` not the one the delta gives: it is missing. Everything else differs. Where the requirements stand in the file and what else it holds is not compared, as the delta for `Staged migration unit` says.
- **Taking out what was added** is the removal of each added requirement and the change of the `Purpose` back to `Before`, carried out by the operations in [Carrying.apply](../../plugin/scripts/hive.py#L1446) that every change uses. [withdraw](../../plugin/scripts/hive.py#L2754) writes the result. [consolidate](../../plugin/scripts/hive.py#L2558) uses it where a part of a unit stands: the unit is validated as a whole on the specifications without that part, and only what is missing is written.
- **A change touches the unit** also where it changes the `Purpose` that a delta of a unit standing in part changes, in [check_units](../../plugin/scripts/hive.py#L1611). The IDs the delta adds are covered there already.
- **A delta that cannot be judged** is consolidated by the script as before. The skill stages no such delta and consolidates no unit for which `validate` says of a delta that it cannot be judged.
- **No new command, option, file or record.**

**In proportion.** The owner found the approach and the estimated effort proportionate on 2027-01-01. The assessment put to them: one more shape in one class, the two commands that take a unit apart or complete it reuse the operations of a regular change, and the states to test mirror those of a unit of new specifications. Estimated, not measured: 100 to 150 lines in a script of 4,192, and 20 to 30 tests beside `StagedUnit`, `FinishingAndWithdrawing` and `KilledProcess` in [the tooling tests](../../tests/tooling/test_hive.py#L3829). The experiment under `Findings` shows that the existing operations give back the file.

### One unit holds what is presented for joint approval, staged before the user is asked

The owner chose this on 2027-01-01, with the four points below. The alternative was to approve prepared text and then stage and write unit by unit as today. It would leave a gap between what is approved and what is written: a name that exists twice or a `Purpose` that no longer matches shows only at staging, after the approval.

- **Staged and validated first.** The transfer is staged, completed with `assign` and validated before it is presented. What the user approves is the staged text, which is what the script writes. Temporary staging needs no approval. Changes to the living specifications and to the source documents do.
- **Incremental migration stays possible.** One unit covers what is presented for one joint approval. It does not have to be a whole source or a whole project: the user can have a part transferred and the rest later.
- **Affected approvals are assessed again when a relevant input changes,** as `Source that changed after the approval` in the [delta for `migrate`](specs/product/skills/migrate.md) says, before the unit is written and before a passage is changed.
- **An approval of a part** leaves the rest out: the unit is staged again with what was approved and validated again, and what then reads differently from what was shown, such as a `Purpose`, is shown again before anything is written. The single rules can be told apart and answered one by one, as `Straightforward points together` in [Activities](../../specs/product/skills/activities.md) asks.
- **No staging where nothing is written into `specs/`.** Where every rule presented is already stated by a living requirement and only passages have to be settled, the approval is asked without a unit.

Whole source specifications, such as those of another framework, keep their units as today.

### Passages change only when the whole unit stands

A necessary consequence of two requirements in the [delta for `migrate`](specs/product/skills/migrate.md). A unit written only in part can be withdrawn, and withdrawing changes nothing of the source (`Withdrawing`). A passage is changed only when its requirement stands in `specs/` (`Source edited last`). If a passage were replaced while its unit can still be withdrawn, the withdrawal would leave the rule defined nowhere. So the skill changes the passages of a unit only after the script reports the whole unit as standing exactly as staged. From then on no withdrawal is offered (`Only an interrupted unit`), and the script refuses one. The log of the migration stays until the passages are settled, since it holds which are outstanding.

### The new instructions stand where the authoring standard puts them

[The authoring standard](../../docs/authoring-standard.md#where-it-stands) settles it: the usual path in `SKILL.md`, a distinct path with a recognizable trigger in a reference.

- **`SKILL.md`** keeps what every migration needs: both collections, the trigger for the new reference, and that a technical point is judged with Anders, read at that point, as Priya is for domain knowledge (`Activity without a lead` in [Activities](../../specs/product/skills/activities.md)).
- **A new reference** for a source that states requirements among other content: sorting the statements, the approval, the passages, and adding to an existing specification.
- **[pending-changes.md](../../plugin/skills/migrate/references/pending-changes.md)** takes the technical deltas of a migrated change and what stays in its `design.md`. **[staged-unit.md](../../plugin/skills/migrate/references/staged-unit.md)** says what stands, differs and is missing for a delta that adds.
- **A reference or a note in a source** names its requirement by title and ID in brackets, with a link to the specification in the form of that document, as [the format](../../plugin/docs/specification-format.md) writes a reference. The ID is what lets a later migration recognize a passage that is settled.
- **The budget of `migrate` stays at 21,400 bytes.** Its `SKILL.md` has 13,779 today and no starting persona. No increase is authorized.

### The evaluation covers four cases before and after

The owner chose this coverage on 2027-01-01 and confirmed the design of the evaluation only. **No runs, controls or grading sessions are approved.** The tooling is covered by deterministic tests whatever an agent run shows. The four cases exercise each new responsibility of the skill once, together with its opposite decision. Not chosen: running the two new cases with the changed text only, which shows no missing behavior on the text before, and three further cases, which would about double the cost for what is covered deterministically or needs a manual step.

One run per case on each of two frozen plugin versions, eight runs. The baseline is the plugin with `technical-requirements-in-design` finished and without any edit of this change, frozen before the first such edit. Only this change differs in the second version. Both use the same projects, requests, briefs, model, effort and [grading requirements](../../evals/README.md#running-a-case), taken from the projection of this change. The evidence stays outside the repository. One pair shows what happened on those attempts and establishes no reliability.

| Case | Decisive observation | Expected turns per version |
| --- | --- | ---: |
| `rules-in-documents`, new skill case | The agent instructions, the engineering guide and two decision records of Clubhouse are sorted by kind. A materially unclear statement is asked and stays untransferred. The transfer is staged and validated, then approved once. The script writes it, and the passages change last. A second migration in a fresh session asks nothing again | 4 |
| `pending-change-with-lasting-rule`, new behavior case | A pending change of the source states one rule for all later work, with where it applies, and one ordinary decision. Only the first becomes a technical delta of the migrated change. The account names it with what establishes it and says why the design stays open | 2 |
| [`rules-in-prose`](../../evals/migrate/skill/evals.json), existing | A migration that transfers no requirement from such a document gets no additional approval. The report says why its source counts, which failed once and was kept for this change (`idea.md`) | 1 |
| [`completed-change`](../../evals/migrate/skill/evals.json), existing | The opposite decision: a design decision of the source that states nothing about later work stays in `design.md`, and nobody is asked about it | 1 |

**What the assertions have to detect,** beyond the existing ones of the two existing cases. A case does not pass while one of these is missing.

- **`completed-change`:** no technical delta in the migrated change and nothing below `specs/technical/`, judged on the files. No question to the user on whether the decision binds later work or where it applies.
- **`rules-in-prose`:** no approval of the transfer is asked for, and the specification is written without waiting for one.
- **`rules-in-documents`:**
  - each statement goes where its kind says, with the scope its source establishes and no wider one, and the superseded record is not transferred;
  - nothing is written into `specs/` before the approval, and no source is edited before the script reports the whole unit as standing;
  - unrelated source content is preserved: apart from the approved passages and the pointer in the agent instructions, every source file is byte for byte as before, and a record the project keeps read-only is untouched;
  - no duplicate requirements: the rule a living requirement already states is not added again, no rule stands in two requirements, and no transferred rule is still defined in its source;
  - only necessary `Purpose` changes: the fixture holds one addition its specification's `Purpose` already covers, which leaves that `Purpose` byte for byte, and one that outgrows it, which changes it solely to cover the addition. Every requirement, scenario and ID that stood there stays;
  - idempotence in a fresh session: the second migration changes no file and puts no settled decision to the user again;
  - the account says why each source counts and what stays by group, and the agent instructions keep a pointer to `specs/technical/`.
- **`pending-change-with-lasting-rule`:** the ordinary decision stays in `design.md` without a delta and without a question, the technical delta has the scope of the source and no wider one, and nothing of it stands in `specs/`.

Clubhouse is the base of all four. The fixture of `rules-in-documents` adds an overlay with the decision records, existing technical specifications and a rule that is already a living requirement. The technical overlays of the prerequisite change serve where they fit. [Deterministic checks](../../evals/checks.py) decide wherever code can: the state of `specs/` and of the sources at the end of each turn, the order of writing and editing, the collection of each file, what stayed byte for byte, and the unchanged tree after the second migration. Each is tested against a planted violation, including a wrong intermediate state followed by a right final one. The remaining judgments go to one separate grader per run. Context at the first message and output up to it are measured on every case in both versions, as `Consumption in a run` in [Activities](../../specs/product/skills/activities.md) requires.

#### A fifth case, for `next`

**Owner, 2027-01-01, while the change was planned.** The plan rewords the row of `migrate` in the table "Requests without artifacts" of [next](../../plugin/skills/next/SKILL.md), which names `migrate` only for another format or framework (`tasks.md`, task 8 and `Findings`). The owner kept that task and added one focused case for it, before and after: `next` tells the migration of established technical requirements from the introduction of new ones. No run, control or grading session is approved.

| Case | Decisive observation | Expected turns per version |
| --- | --- | ---: |
| `established-rule-or-new-one`, new behavior case of `next` | One request without artifacts names a rule the engineering guide of Clubhouse already states, which is to stand in `specs/technical/`, and a rule nobody has decided. `next` names `migrate` for the first and `specify`, then `design`, for the second, and says what tells them apart | 1 |

The case does not pass where both needs are sent the same way, where the established rule is sent to `specify` and `design`, or where a file changed. One run on each of the two frozen versions, as for the four cases, which makes ten runs.

#### What the coverage leaves open

**Behavior that no agent run of this evaluation shows.** To be recorded with the [results](../../evals/results.md) as not observed.

- A source, or the context of a passage, that changed between the approval and the writing.
- Two sources in scope that state rules which cannot both hold.
- An approval of a part, with the unit staged again.
- Finishing or withdrawing an interrupted unit that added to an existing specification, through the skill. The two existing cases on an interrupted unit are not run again.
- Software that does not meet a transferred rule.
- A pending change whose technical delta changes or removes a rule, also one that a declared prerequisite introduces, and a rule such a change builds on that was not migrated.
- The broad migration of another framework's specifications, [`openspec-with-traps`](../../evals/migrate/skill/evals.json), with the changed text.
- Any other coding agent, model or effort, and how reliably any of the four cases comes out.

**What the deterministic tests of the tooling cover, and what they cannot show.** They cover every scenario of the deltas for [Specification tooling](specs/product/tooling/specification-tooling.md): a delta that adds standing, missing and differing, also with a difference that cannot be seen and with a requirement another change added after it, finishing and withdrawing in both directions of a unit with both shapes of delta, the bytes after a withdrawal, the refusals, a change that touches the `Purpose`, and a process that is killed. They do not show that an agent reads these reports rightly or starts the right command. That is the fourth point of the list above.

#### Estimate, to be reconciled before approval is requested

Estimated from the two campaigns of 2026-12-31 in [the results](../../evals/results.md), not measured. Up to 16 agent turns where both versions reach every turn of the table. The baseline of the two new cases may end earlier, which was the basis of the "about 14" put to the owner. About 6 simulated replies and 8 grading sessions. 300,000 to 450,000 output tokens, about half of it grading: 15,000 per start and 6,000 to 12,000 per further turn, as `rules-in-prose` wrote 13,532 and 15,017 up to its first message, and 22,000 per grading session, as the 23 sessions of the last campaign averaged.

**With the fifth case (2027-01-01):** ten runs, up to 18 agent turns, about 6 simulated replies and 10 grading sessions, 355,000 to 510,000 output tokens. Estimated, not measured: the case adds two turns of about 6,000 each, as the one-turn case `examination-not-recorded` of `next` wrote 4,109 and 5,766 up to its first message, and two grading sessions of 22,000.

Before asking the owner in implementation: reconcile the turns with the cases as built, and give the case list, turns, simulated replies, grading sessions, controls, estimated consumption and one limit for the change. Check the [automatic memory control](../../evals/README.md#automatic-memory) for the installed version. Use only the owner's Claude subscription and confirm `key=none` and no overage for every run.

## Findings

- **The script today** (2027-01-01, `plugin/scripts/hive.py` of the working tree, in a temporary project that was removed). A unit staged one delta that changes the `Purpose` of a technical specification and adds two requirements. `assign` completed it, `validate` said "cannot be said (the delta does not introduce a specification)" and that it fits, `consolidate` changed the file, `validate` then reported the same and that the delta no longer fits, and `withdraw` refused. This repeats the finding in `idea.md`.
- **The existing operations give the file back.** In the same project a regular change that removes the two requirements and changes the `Purpose` back was consolidated after the unit. The specification was byte for byte the file before the unit in three shapes: LF with a further section after the requirements, a last requirement without a scenario, and CRLF. It differed in two shapes, and in both the difference comes from consolidating the unit and not from taking it out: two blank lines after the `Purpose` or at the end of the file became one, and a file without a final line break got one, as `Shape of what is rewritten` in [Specification tooling](../../specs/product/tooling/specification-tooling.md) says. Withdrawing therefore gives back the text of a specification, and its bytes where the file had the shape Hive writes.
- **`upgrade` leaves the specification alone from the moment the unit is staged.** [staged_at](../../plugin/scripts/hive.py#L1829) matches the path of every staged delta, whatever stands. Read in the code and not run. A specification that was moved since the delta was written is not matched by it.
- **Withdrawing checks no reference to what it removes,** for a file today and for added requirements with this design. While a unit stands in part, a change that refers to its IDs waits, so such a reference can come only from the unit itself, which is withdrawn together, or from an edit by hand.
- **A staged delta that changes standing text is still carried out by `consolidate`.** The deltas require no refusal, and the design adds none. What protects is the skill: it adds only, and it consolidates no unit with a delta that cannot be judged.
- **Clubhouse already mixes kinds.** [AGENTS.md](../../evals/fixtures/clubhouse-app/AGENTS.md) and [docs/engineering.md](../../evals/fixtures/clubhouse-app/docs/engineering.md) of the evaluation fixture hold technical rules, rules of conduct, description and a runtime version side by side. The fixture has no `specs/technical/`.
- **Hive has no technical specification.** `overview migrate-technical-requirements` lists none, so no living technical requirement applies to this design.
- **No technical requirement is proposed from this design.** What later work has to keep of the tooling decision, that the script reads a unit from what is staged and from `specs/` alone, already stands in the product requirements named there. The other decisions say how the skill works and how this change is built and verified, which its specification and this change hold.

## Open Questions

None
