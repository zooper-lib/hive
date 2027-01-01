# Migrate technical requirements

## What and why

A team's binding technical rules stand today in agent instructions, architecture documents, guides and decision records. `migrate` transfers them into `specs/technical/` with the same meaning, so that each is defined once, where Hive's activities find it and keep to it. Change 5 of [Technical specifications](../../ideas/technical-specifications/idea.md#division-into-changes), taken up on 2026-12-31.

## Scope

Changes 1 to 3 of that division are closed. Change 4, `technical-requirements-in-design`, is being implemented while this change is defined. The decisions that steps 5 to 7 share stay in the idea, under [Beside the project's own documents and agent instructions](../../ideas/technical-specifications/idea.md#beside-the-projects-own-documents-and-agent-instructions): `specs/technical/` as the authoritative home of all binding technical requirements, agent instructions that govern conduct and give orientation, and the table of how `upgrade`, `migrate` and `bootstrap` share the work. Of that table this change takes the row for `migrate`: a technical requirement written down in a source the team works by, for a project that adopts Hive and for one that already uses it.

What follows was decided or agreed by the owner on 2026-12-30 and moved here from the idea on 2026-12-31. `migrate` supports both a project that adopts Hive and one that already uses it (owner, confirmed on 2026-12-31).

### What the transfer does

The owner agreed on 2026-12-30 to what follows on keeping the meaning, on ambiguity, on the passages of the source and on discrepancies during a migration.

**Keeping the meaning.** The rules of `migrate` hold as they are: nothing is introduced, removed or reinterpreted, a recommendation becomes no obligation, and every statement of the source is compared with what is staged before anything is written. What is new is that a source of technical knowledge mixes kinds, so each statement is sorted first:

| The statement is | What happens |
| --- | --- |
| A technical requirement by the agreed definition | Transferred, with the scope the source states and no wider |
| A rule of conduct for agents | Stays in the agent instructions |
| Description or explanation | Stays in the documentation |
| A product requirement, such as what the software requires of its surroundings | Goes to a product specification |
| A recommendation | Stays in the source and is named in the account, as today |
| A reason | Becomes a rationale where the source states it and it has lasting value |
| A decision record that was superseded | Not transferred. What holds now is transferred, not the history |

**Ambiguity.** The existing rule holds: the user is asked, the item stays unmigrated while it is unclear, and the activity is not concluded without the user's decision about it. The ambiguities to expect: whether a sentence binds or describes ("we use X"), whether it still holds, what its scope is where the source names none, whether it is product or technical intent, and two sources that say different things. A scope is not widened to make a sentence fit, by the owner's distinction between permanence and scope.

**No second definition.** Today the source of a migration stays unchanged unless the user decides otherwise, and whole files are removed only when all of their content was migrated. Sources of technical rules are mixed files, so that is not enough. For each transferred rule, what becomes of its passage is prepared with the transfer and approved by the user with it: removed, replaced by a reference, or kept as a record that no longer defines the rule. A transfer is complete only when that is settled. The agent instructions keep a pointer to `specs/technical/` for orientation, not the rules. A source that cannot be edited, such as the read-only records in Hive's `docs/design/`, is the case for the third.

**The software does not meet a transferred rule.** A rule from an authoritative source is not newly introduced. It was binding before, and the transfer changes its home. A discrepancy is a defect and not something that blocks the migration. It is reported, as under [Intent and implementation](../../ideas/technical-specifications/idea.md#intent-and-implementation).

### Decided when the change was taken up

**Owner, 2026-12-31,** on eight additions proposed with the reading. The first seven were confirmed, three of them with a clarification. The eighth was rejected and replaced.

- **Scope from the source's context.** The scope a source establishes is preserved, also where its context gives it and not the sentence: a heading such as "Rules for `plugin/`", or an instructions file that holds for one directory. The requirement states that scope itself. Where the scope is materially unclear, the user is asked.
- **One approval for the transfer.** Before anything is written, the user sees for each rule the requirement as it will stand, where it goes and what becomes of its passage, and approves them together. This holds for these transfers only. A migration case that is otherwise unchanged, such as the specifications of another framework, gets no additional approval.
- **The source is edited last.** A passage changes only after its requirement stands in `specs/` as approved. Where the session stops in between, the log of the migration holds what is outstanding.
- **A kept passage names its requirement.** Where the file can be edited, a passage that is kept gets a note that names the requirement which defines the rule now. A source that cannot be edited stays as it is and is named in the account.
- **A product requirement found in such a source** has its passage settled in the same way as a technical one.
- **Reporting by group.** What is not transferred is accounted for by group: what stays and why, such as rules of conduct, description and superseded records. Recommendations are named one by one, as today. Grouping applies to the report only: every statement is still examined.
- **Why a source counts.** The account says for each source what makes it count as what the team works by, and for a decision record what shows that it is in force.
- **Lasting technical intent of a pending change stays pending and is not lost.** Proposed was that nothing changes for the pending changes of a source and their technical decisions go to `design.md`. The owner rejected that as a blanket rule: a pending change may already contain an authorized change to lasting technical intent, and keeping it only in `design.md` would lose that intent at closing. Such changes are preserved as pending technical deltas, and the decisions that concern only the change stay in `design.md`. Permanence and scope are never inferred, and pending intent is never promoted to living requirements.
- **This makes change 4 a prerequisite,** declared at the requirement `Lasting technical intent of a pending change` in the delta for `migrate`. A migrated change that holds technical deltas needs an activity that completes and revises them, and a rule for what its `design.md` has to hold. Both come with `technical-requirements-in-design`: `design` writes the technical deltas of a regular change, and a change with a technical delta always has a design record. The transfer of rules that are in force needs nothing of change 4.

**Owner, 2026-12-31,** on what follows for pending changes. Three points were confirmed with a clarification each, and one statement was corrected.

- **Permanence or scope that is materially ambiguous.** The user is asked what the team had established, and that is converted. What would be decided only now is no conversion: the decision stays in `design.md` of the migrated change, with the question under its `Open Questions`. That the source says nothing about permanence is alone no ambiguity, and no reason to ask about every ordinary implementation decision.
- **No approval of its own for a converted pending change.** The account names each technical delta of a migrated change, with what in the source establishes that the rule lasts and where it applies. It also explains why a design that was complete in the source stays open after the migration.
- **`Who writes specifications` covers both responsibilities of `migrate`:** transferring established intent into the living specifications, and converting pending intent into deltas. Neither establishes new intent. The scenario is modified on top of change 4's operation.
- **Correction: a pending delta may also target a requirement that a declared prerequisite introduces.** The existing semantics of the projected state are preserved when dependent changes are migrated: a delta starts from the specifications as they stand with the declared prerequisites of the migrated change carried out. An earlier statement of the reading, that the rule in force has to stand in `specs/technical/` first, said too little.

**Owner, 2027-01-01,** on a rule whose subject already has a living specification.

- **Incremental migration works regardless of the order in which authoritative sources are migrated.** An independent requirement of either kind is added to the existing specification that covers its subject. The requirements, scenarios and identities that stand there are preserved.
- **A necessary update of the `Purpose`** is allowed, solely to reflect the added requirements and with its existing meaning preserved. Reliable discovery needs it.
- **The existing collision rules stay for whole source specifications.** No general merging and no curation.
- **All existing safeguards of a migration are preserved,** including those for an interrupted migration and for withdrawing.
- **If `design` reveals disproportionate complexity, the findings come back to the owner before the scope changes.** Recorded for `design` in `design.md`.

What the decision was made against: leaving such a rule to a regular change. That needs no new tooling, but it would handle an established rule as a new obligation and make a rule the team works by a proposal. A new specification beside the existing one was dropped, because it splits one subject over two files.

**Owner, 2027-01-01,** on documentation. The documentation for users explains both the intended authoritative location of technical requirements, `specs/technical/`, and how existing requirements are migrated there.

**Owner, 2027-01-01,** on three further points, confirmed with two clarifications.

- **A rule that a living requirement already states,** and that a source in scope still states as well, has its passage settled like that of a transferred rule, with the same approval. Nothing is written into `specs/` for it. Idempotence is preserved: a passage that was already settled as a reference or as a historical record does not trigger the same decision again on a later migration.
- **A changed `Purpose` is shown to the user.** Where the transfer has the joint approval, the `Purpose` as it will stand is part of what is approved. Where a migration has no such approval, the account shows the `Purpose` as it stood and as it stands.
- **A source that changed after the approval.** A passage is changed only where it still reads as it was shown. Changes to its context count as well where they affect the meaning or the scope of what was approved: a changed heading may alter the scope without changing the passage. The approvals affected are assessed again before they are carried out.

**Owner, 2027-01-01,** while the change was planned, on a unit whose delta adds to a specification that is no longer in `specs/`.

- **The script cannot judge such a delta, and `withdraw` is refused with nothing changed,** also where another part of the unit stands. This is how `Staged delta that cannot be judged` in the [delta for the tooling](specs/product/tooling/specification-tooling.md) is read: a delta that adds to a specification which is not there adds to no existing one. `Delta that adds to an existing specification` defines what stands, differs and is missing only for a living specification. No delta is changed.
- **What it means in practice.** A unit creates one specification and adds a rule to another. The first was written, then somebody deleted the second. The unit can be neither finished nor withdrawn until the deleted specification is there again or the user takes the written one out themselves, and the user is told what stands where, as `State that is not established` says.
- **What it was decided against:** counting the addition as missing, like a lost file of a unit, so that `withdraw` removes the rest. The deltas do not say that, and it would have gone back to product definition.
- What follows from the requirements without a decision stands in `tasks.md` under `Findings`.

### What earlier changes left for this one

- **`migrate` and a source that also states technical intent** (found while change 1 was built, 2026-12-31). Its scope is established business behavior, as before. It says where behavior goes and says nothing about where a technical requirement of a mixed source goes. That is no permission to put one into `specs/product/`. Until this change, such a statement has no place to be converted to.
- **A report of `migrate` that does not say why its source counts.** In the evaluation of `scenarios-where-they-capture-something` (2026-12-31) the report on `rules-in-prose` said why the brainstorm notes decide nothing, and gave no reason why the handbook page counts as the rules. `Suitability` in [activities](../../specs/product/skills/activities.md) asks for it, and the tenth assertion of the case failed. The page itself says that it holds the rules the team works by and that support and finance go by it. The run with the text before that change had passed. With one run each it is open whether the longer report has a part in it. The owner approved no further run and asked for this to be kept for step 5, which changes what `migrate` says about its sources. Nothing was corrected ([results](../../evals/results.md), "Scenarios where they capture something").

## Exclusions

- `bootstrap` establishing technical intent from evidence is change 6. A technical property that only the code, the configuration or a check shows is not transferred here.
- The conversion of Hive's own repository is step 7: its rules in `AGENTS.md` and other resources, and the mixed requirements in its product specifications.
- **`upgrade` stays unchanged (owner, 2026-12-31).** The offer of `upgrade` to continue with `migrate` came to this change with the idea. No conversion of `upgrade` introduces technical specifications, see `Findings`, so the offer has no occasion. The owner decided that the specific offer for introducing technical specifications is no longer needed: every future adopter starts with both collections, and step 7 covers Hive's own repository. Nothing is deferred for this transition. The general principle is kept and stands in the [idea](../../ideas/technical-specifications/idea.md#beside-the-projects-own-documents-and-agent-instructions) again.
- **No proactive reminders to migrate (owner, 2027-01-01).** That an activity which works by a rule not yet transferred says that it belongs in `specs/technical/` is left out of this change. Every activity goes on respecting an established technical requirement until it is transferred, as [Established constraint](../../specs/product/skills/activities.md) says, and its intended authoritative home remains `specs/technical/`. The decision on the reminder stays in the [idea](../../ideas/technical-specifications/idea.md#beside-the-projects-own-documents-and-agent-instructions), to be reconsidered after practical experience in a real project.
- Curation: `migrate` does not reword, move, split or merge existing Hive specifications.

## Findings

Recorded on 2026-12-31, while the change was taken up.

- **Hive's script already stages and writes a unit that holds new specifications of both kinds.** Tried in a temporary project with `plugin/scripts/hive.py` of the working tree: a unit in `changes/.<name>.hive-migrate/` with one draft under `specs/technical/` and one under `specs/product/`, each introducing a specification. `assign` completed both, `validate` reported that nothing stood, `consolidate` created both files, and `validate` then reported each as standing exactly as staged.
- **A staged delta that adds a requirement to a living specification is carried out, and the tooling cannot say afterwards how much of the unit stands.** In the same project a second unit added one requirement to the technical specification written before. `consolidate` changed the file. `validate` of the unit reported "cannot be said (the delta does not introduce a specification)" before and after, so the third check for removing the staging directory cannot hold ([Directory removed](../../specs/product/skills/migrate.md)), and withdrawing such a unit is refused ([Staged delta that cannot be judged](../../specs/product/tooling/specification-tooling.md)). `migrate` never overwrites or merges an existing Hive specification today ([Existing Hive specification or change](../../specs/product/skills/migrate.md)).
- **No conversion of `upgrade` introduces technical specifications.** The owner exempted the transition to the two collections from upgrade support on 2026-12-30, because Hive has not been released and no other project has adopted it (`idea.md` of `distinguish-product-and-technical-specifications` at commit `579e3aa`, "No upgrade support for this transition"). What `upgrade` converts today is a living specification without IDs and a reference by title and path ([Something to convert](../../specs/product/skills/upgrade.md)). The offer of `upgrade` therefore has no conversion it could belong to at present.
- **A pending change of the project that starts from a `Purpose` which a migration changes** no longer fits afterwards. The tooling reports that when the change is next validated, as for any starting point that has changed. Whether `migrate` says so itself was not examined.
- **`upgrade` leaves a specification alone while a staged unit adds to it** (found in the completion check, 2027-01-01). By the rules as they stand, a living specification at the path of a delta of a staged unit is not converted while the staging directory exists ([Staged migration unit](../../specs/product/skills/upgrade.md), [Specification of a staged migration unit](../../specs/product/tooling/specification-tooling.md)). For a delta that adds to an existing specification, that specification stands at the path from the moment the unit is staged, also before anything of the unit is written. This fits the change: the text that the staged delta starts from stays as it is until the unit is settled. How the script behaves there was not examined.
- **`Who writes specifications` in [activities](../../specs/product/skills/activities.md) names closing and the upgrade as the only ways `specs/` changes,** and not `migrate`, which has the script write new specifications there. Change 4 rewrites the scenario and keeps that. This change adds `migrate` to it, on top of change 4's operation, see `Scope`.

## Open Questions

None
