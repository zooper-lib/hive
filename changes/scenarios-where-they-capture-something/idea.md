# Scenarios where they capture something

## What and why

Hive's format requires at least one scenario for every requirement, and Hive's script enforces it. That fits a requirement that tells situations apart: who may cancel a booking, until when, and what happens afterwards. It does not fit a requirement that holds without a condition across its scope, such as "Customer data are stored only in the EU" or "The mobile application SHALL be built using Flutter". Such a requirement has no situations to tell apart, and the obligation then produces a scenario that repeats the statement, or one that quietly says more than anybody decided.

This change makes the examination mandatory and the scenario not. Every requirement is examined for the situations it tells apart, a scenario is written wherever it captures an established case, condition, boundary or exception, and nothing is invented to have one. It holds for product and technical specifications alike.

Second of the changes of the initiative [technical specifications](../../ideas/technical-specifications/idea.md#division-into-changes). It depends on nothing. It comes after `distinguish-product-and-technical-specifications`, which is closed, only because both edit the same documents. The shape without situations is expected to be more common among technical requirements, which `technical-requirements-in-design` lets `design` write. That is an expectation and was not counted.

## Scope

Decided by the owner on 2026-12-30, while exploring technical specifications, for both kinds of specification:

- **Examining every requirement for relevant scenarios is mandatory.** Having at least one scenario is not. Which situations a requirement tells apart is asked for every requirement, and "none" is an allowed answer.
- **A scenario is included wherever it meaningfully captures an established case, condition, boundary or exception.**
- **Nothing is invented to populate a scenario:** no additional requirement, exception or constraint. Nobody is asked for a scenario merely to fill one in.
- **A requirement without scenarios remains subject to verification.**
- **Existing scenarios are not removed automatically.**
- **The change covers what this alters** in the format, the script, the skills, the meaning of coverage and the evaluation assertions ([division into changes](../../ideas/technical-specifications/idea.md#division-into-changes), row 2).

What it touches. Found on 2026-12-30 by searching for the wording of the present rule, and extended on 2026-12-31 as [Findings](#findings) says. Nothing beyond those searches was examined.

- **Format:** `plugin/docs/specification-format.md` says that every requirement has at least one scenario (`:154`) and that a scenario for every requirement holds in every project (`:116`).
- **Specifications:** `specs/product/specifications.md` names "a scenario for every requirement" as something a project's convention cannot change (`Convention that contradicts the format`, `:98`). `specs/product/tooling/specification-tooling.md` has an added requirement that lacks a scenario among the malformed operations (`Malformed operation`, `:46`). `specs/product/tooling/evaluation-coverage.md` defines coverage for a scenario, so what is covered for a requirement without one has to be said.
- **Script:** `plugin/scripts/hive.py` has three checks, see [Findings](#findings). `tests/tooling/test_hive.py` tests two of them (`:958`, `:1934`).
- **Skills:** `specify` (`plugin/skills/specify/SKILL.md:275`), `bootstrap` (`plugin/skills/bootstrap/SKILL.md:145`) and `migrate` (`plugin/skills/migrate/SKILL.md:47`) state that a requirement has at least one scenario, and `migrate` derives scenarios where a source requirement has none (`:90`). `specify` already walks every requirement and ends each case as a scenario, an exclusion or an answered question, which is the examination the decision makes mandatory. `plan` ties checks to scenarios (`plugin/skills/plan/SKILL.md:27`, `:168`) and has to hold for a requirement without one.
- **Evaluations:** assertions in `evals/specify/skill/evals.json` (`:18`, `:562`) and `evals/migrate/skill/evals.json` (`:69`) expect at least one scenario for every requirement.
- **Existing files:** a specification in which every requirement has a scenario also meets the new rule, so nothing has to be converted. This is an inference from the rule, not a test.

Confirmed by the owner on 2026-12-31, with the reading of the change. Hive proposed each point, and the owner agreed in principle with the clarifications that follow them.

- **A scenario is for a situation the requirement tells apart.** One that would only say the statement again for one instance is not written for a new or changed requirement. This reads "meaningfully captures" by the [trial](#the-trial-that-led-to-it).
- **A delta may remove the last scenario of a requirement, and may change a requirement that has none.** The removal carries its reason and its `Before` as any other. Refusing it would let a requirement be without scenarios only if it was written so, and removing the requirement and adding it again loses its ID.
- **The script reports no fault for a requirement without a scenario,** in none of its three checks. An added requirement still needs its normative statement.
- **Verification rests on the existing rules.** A requirement without a scenario is planned, built and verified against its statement: `plan` already covers every requirement with a task and a check that could fail. No new mechanism of verification is introduced. Which evidence establishes conformance where no automated check exists stays an open question of the idea [technical specifications](../../ideas/technical-specifications/idea.md#open-questions).
- **`migrate` no longer derives a scenario merely because a source requirement has none.** It converts the cases the source states, still derives a scenario where a rule of the source tells situations apart, saying no more than the source, and otherwise converts the requirement without one. `bootstrap` writes the scenarios the evidence establishes, by the same rule.
- **The example in `Convention that contradicts the format` is replaced** by a normative statement with SHALL or MUST for every requirement.

The owner's clarifications of 2026-12-31:

- **Scenarios that this change directly affects are still updated.** Only a general review or cleanup of existing scenarios is excluded.
- **Everything affected is checked for the implicit assumption that every requirement has a scenario:** instructions, specifications, tooling and evaluations. The owner named `plugin/skills/implement/SKILL.md:83` and `:94`, `plugin/skills/plan/SKILL.md:165` and the format's references to the first and the last scenario. What the check found is under [Findings](#findings).
- **The existing safeguards against implementing unspecified behavior are preserved.** An explicit requirement can establish a rule without a scenario. Wording that merely permits an interpretation still cannot.
- **The behavioral strength of the existing evaluation assertions is preserved** wherever the underlying case still warrants scenarios.
- **The owner shares the concern Cora raised:** people with ordinary, behavior-heavy projects lose the one check that prompted for at least one concrete case per requirement, and specifications may get thinner unless requirements without scenarios are made visible. It bears on the first open question.

Decided by the owner on 2026-12-31, on how the examination becomes evident:

- **The user is told when the activity reports its result.** It names every new or changed requirement that has no scenario and says why it tells no situations apart. The report is concise, and requirements to which the same reasoning applies are grouped.
- **No additional persisted record and no format element.** Nothing in `idea.md` keeps the list, and a requirement carries no marker.
- **The report does not substitute for the examination.** The requirements are examined, and material uncertainties are resolved, during the activity itself.
- **Identifying a relevant situation is not establishing behavior for it.** A situation that may be relevant, such as a second export of data while one is running, is a question to investigate. That no scenario names it is not automatically a gap in the specification. The owner corrected Hive's example here, which had called the missing scenario a gap.
- Not taken up: keeping the list in `idea.md` until the change is closed, and a marker in the requirement that the script could demand in place of a scenario. Hive recommended telling the user and storing nothing. Not offered: showing nothing, which the shared concern rules out.

Decided by the owner on 2026-12-31, on whether the script supports that report:

- **No script support for now.** The activity builds the list itself. A requirement without a scenario is a normal, valid state, and it is not highlighted in every validation, least of all in activities that have no responsibility for reporting it.
- **The evaluations verify deterministically, where possible, that the report is complete,** including a case with several requirements with and without scenarios.
- **If evaluations reveal omissions, targeted script support is reconsidered** for the activities that need it. An explicit option of the script stays a candidate for that. Hive had set it aside on the ground that an agent which has to remember to ask for the list can as well build it. The owner did not accept that ground: following a prescribed command is different from independently reconstructing a complete list.
- Not taken up: Hive's recommendation that the script lists these requirements whenever a named change is validated.

Decided by the owner on 2026-12-31, on coverage:

- **Coverage accounts for every binding aspect of a requirement,** including what its statement establishes beyond its scenarios. This holds for every requirement, not only for one without a scenario.
- **Adding the first scenario never causes an existing obligation to disappear from coverage.**
- **The existing scenario assessments and the four states are kept.** Evidence is reused, and identical obligations are not assessed twice.
- **No retrospective reassessment of all existing assessments.**
- **The owner's example:** `Planning does not carry out the work` (`specs/product/skills/plan.md:78`) prohibits changing code, and neither of its two scenarios captures that. Assertions check it (`evals/plan/behavior/evals.json:15`, `evals/plan/skill/evals.json:30`, `evals/shared/behavior/plan/evals.json:16`, `evals/integration/plan/evals.json:37`), yet coverage by scenario has no aspect for it. Hive checked the four places on 2026-12-31.
- Not taken up: Hive's recommendation to assess only a requirement without a scenario by its statement and to state the remaining limit, and leaving coverage defined for scenarios with such requirements named as not assessed.
- **What follows in the repository:** `docs/testing.md:21` to `:27` describes coverage by scenario, and `evals/end-to-end/specify/evals.json:49` has the grader check the code "for every scenario" of the final specification. Both are brought into line. The assessments in `TESTING-ROADMAP.md` stay as they are.

Confirmed by the owner on 2026-12-31, at the end of product definition. Hive proposed the three points, and the owner confirmed them with the clarifications given with each:

- **What a statement requires beyond its scenarios, and was not assessed yet, is not counted as `closed`.** The scenarios of that requirement keep their states. "Not assessed" describes the absence of an assessment. It is no fifth state of coverage and requires no retrospective update of existing assessments.
- **Where a statement requires nothing beyond its scenarios, the assessment says that this was established,** and can say it for several requirements together.
- **No obligation leaves coverage when the binding obligations are distributed differently between the statement and its scenarios.** Hive had proposed this for a scenario that is removed, as the reverse of one that is added. The owner generalized it: modifying an existing scenario can have the same effect as adding or removing one, and an obligation that another scenario still captures is not assessed twice.
- **The existing rules on reassessment and on the reuse of applicable evidence are preserved.**

## Exclusions

- **No general review or cleanup of existing scenarios,** Hive's own 24 specifications included. The owner decided on 2026-12-30 that existing scenarios are not removed automatically, and on 2026-12-31 that the scenarios this change directly affects are updated all the same. Scenarios that only explain or repeat are with the idea [specification curation](../../ideas/specification-curation/idea.md).
- **No upgrade support, and nothing is converted** (owner, 2026-12-31). Every existing specification and delta meets the new rule, so no file becomes incompatible.
- **`design` gets no new responsibility here** (owner, 2026-12-31). The rule holds for technical requirements from the moment somebody writes them, which is `technical-requirements-in-design`.

- **No requirement on how a project that uses Hive manages coverage** (owner, 2026-12-31). The decision on coverage concerns Hive's own evaluation coverage.
- **No reassessment of the existing coverage assessments** (owner, 2026-12-31). What a statement requires beyond its scenarios is assessed as work on coverage reaches a requirement.

## The trial that led to it

Moved from the idea [technical specifications](../../ideas/technical-specifications/idea.md#one-format-and-where-the-kinds-differ) on 2026-12-31.

The owner asked on 2026-12-30 for useful scenarios that do not repeat the statement, for three requirements, without inventing a further requirement, exception or constraint.

| Requirement | The scenario that was offered | What it is |
| --- | --- | --- |
| "The mobile application SHALL be built using Flutter." | WHEN a screen is added to the mobile application, THEN it is built with Flutter | The statement for one instance |
| "`hive.py` SHALL use only the Python standard library." | WHEN `hive.py` is run where Python is installed and no further package is, THEN every command runs | Offered as following from the statement. It does not: using only the standard library does not guarantee that every command runs (owner) |
| "Domain aggregates SHALL NOT expose public setters." | WHEN code outside an aggregate changes its state, THEN it calls a method of the aggregate | Offered as the prohibition in its positive form. It is not: prohibiting public setters does not require that state is changed through methods of the aggregate (owner) |

- A scenario that stays within the statement repeats it. Two of the three offered went beyond their statement without that being noticed, which shows the risk. Every scenario that would tell a reader something new settles where the rule ends: a device capability Flutter does not provide, third-party code copied into the repository, a persistence framework that needs setters. Each of those is a decision nobody has made here.
- This follows the shape of a requirement and not its kind. A requirement that holds without a condition across its scope has no situations to tell apart. "Customer data are stored only in the EU" is a product requirement of that shape.
- An expectation, not counted: this shape is more common among technical requirements. Most of the owner's candidates in that idea have it.

## Findings

Checked on 2026-12-31 at `906403f`.

- **The script has three checks, and the ideas named two.** Tried in a temporary project with one living specification that holds a requirement without a scenario and one with a single scenario. It can be rebuilt from this description.
  - A delta that adds a requirement without a scenario is not completed: `assign` reports "has no scenario" and changes no file (`plugin/scripts/hive.py:982`).
  - A delta that removes the only scenario of a requirement is completed and does not fit: "has no scenario left" (`:1507`).
  - The same check holds for every requirement a delta touches (`:1503` to `:1507`). A delta that only modifies the statement of the living requirement without a scenario is completed and does not fit, with "has no scenario left", although it removes none.
  - The check of the whole collection reports nothing for a living requirement without a scenario: `validate` without a change found no fault.
- **`migrate` derives scenarios to meet the format.** "Where a requirement has no written scenarios, they are derived from what its statement establishes" (`plugin/skills/migrate/SKILL.md:90`). The idea named only the sentence on at least one scenario. Its specification says how a derived scenario has to be (`Derived scenario` in `specs/product/skills/migrate.md:18`), and does not say that one is derived.
- **No requirement of Hive's own specifications lacks a scenario:** 198 requirements and 1124 scenarios in 24 files, counted by their headings. Coverage for a requirement without a scenario therefore has no instance in Hive today.
- **No other change is pending,** by `status`.
- **The specifications of `plan` and `implement` already name the requirement beside the scenario** wherever they say what is planned, built and checked: `The plan covers the change` (`specs/product/skills/plan.md:38`), and "a requirement or scenario of the specifications" in `specs/product/skills/implement.md:92`, `:99` and `:127`. The instructions of `plan` name only the scenario in two places, as under [Scope](#scope).

**Where something assumes that every requirement has a scenario.** Checked on 2026-12-31 at `906403f`, at the owner's request. Read: every line outside a scenario heading that holds the word "scenario" in `specs/product/`, `plugin/skills/`, `plugin/docs/` and all `evals.json`; the two places in `plugin/scripts/hive.py` and their tests; `evals/checks.py` and `evals/prepare.py` where they read a requirement. Not read for it: the fixtures of the evaluation cases, `evals/results.md` and the other records of earlier runs, and `docs/research/`.

| Place | What it assumes | What holds after the change |
| --- | --- | --- |
| `plugin/skills/implement/SKILL.md:83` | "A rule that is agreed there and held by no scenario" has to go back | A rule goes back when no requirement and no scenario holds it. The sentence after it stays: a wording that could be read to include the rule does not hold it. The specification already says both (`Rule agreed in the idea and missing from the delta`, `specs/product/skills/implement.md:43`) |
| `plugin/skills/implement/SKILL.md:94` | Something removed, refused, sent or shown "that no scenario names" | That no requirement states and no scenario names |
| `plugin/skills/plan/SKILL.md:165` | "which check shows exactly this scenario?" | For a requirement without a scenario, the check shows what its statement requires |
| `plugin/skills/plan/SKILL.md:168`, `:27` | "Which scenario holds what it checks?" and a check "that no scenario holds is behavior the specifications lack" | A check of what an explicit statement requires is held by the requirement |
| `plugin/skills/specify/SKILL.md:275`, `plugin/skills/bootstrap/SKILL.md:145`, `plugin/skills/migrate/SKILL.md:47` and `:90` | At least one scenario, and for `migrate` deriving them | As under [Scope](#scope) |
| `plugin/docs/specification-format.md:155` | "The rationale reaches from its label to the first scenario" | To the first scenario, or to the end of the requirement |
| `plugin/docs/specification-format.md:408` | An added scenario stands "after the last scenario of its requirement" | Where there is none, after the statement, the list and the rationale |
| `plugin/docs/specification-format.md:116`, `:154` | The rule itself | As under [Scope](#scope) |
| `specs/product/specifications.md`: `Established reason` (`:119`), `Place of the list` (`:208`) | A rationale stands "before the first scenario", and the order ends with "then the scenarios" | Both are directly affected and are updated |
| `specs/product/tooling/specification-tooling.md`: `Position of what is added` (`:214`) | Added scenarios "follow the last scenario of their requirement" | Directly affected and updated |
| `evals/specify/skill/evals.json:18` (`direct-start`) | The requirement has "at least one scenario with WHEN and THEN" | The case is restoring an archived club, which tells situations apart. Its strength is to be kept |
| `evals/specify/skill/evals.json:562` (`what-becomes-a-requirement`) | The requirement has "at least one scenario" | The assertion is about the rule standing in a delta as a requirement and not in a guide. Whether its statement tells situations apart is settled where the assertion is revised |
| `evals/migrate/skill/evals.json:63` to `:75` (`rules-in-prose`) | "Derived scenarios" as the expected result, at least one scenario for every requirement, a refusal derived from "only an owner sets the fee", and a rationale "before its first scenario" | All four rules of the source tell situations apart. The case and its assertions are revised with the instructions of `migrate` |
| `evals/end-to-end/specify/evals.json:49` | The grader checks the code "for every scenario" of the final specification | A requirement without a scenario would not be checked, nor what a statement requires beyond its scenarios. Brought into line with the decision on coverage under [Scope](#scope) |
| `docs/testing.md:21` to `:27` | Coverage connects "a specification scenario" to a case | Brought into line with the decision on coverage under [Scope](#scope) |

- **Nothing assumes it in:** the specifications of `plan`, `implement`, `design`, `bootstrap`, `migrate`, `close`, `review`, `upgrade` and `activities`, which say "requirement or scenario" or "every requirement and scenario"; `specify`'s own rule that each case ends as a scenario, an exclusion or an open question; `evals/checks.py` and `evals/prepare.py`, which read a requirement whole and take the statement as everything before a scenario heading, if there is one; and the other assertions, which ask for a rule "as statement or scenario" or name the scenarios of their own fixture.
- **The script already reads and writes a requirement without a scenario correctly.** Tried in a temporary project: a rationale of such a requirement reaches to the next requirement, a `**References:**` list is resolved, and a scenario added to it is placed after the rationale. Only the three checks stand in the way.

## Open Questions

None
