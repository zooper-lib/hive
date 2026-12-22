# Upgrading Hive project files

## What and why

After installing a new version of Hive, a team may need to bring existing project files into a format that version understands. The first example is permanent IDs in specification headings and a new delta format. The idea is to provide a way to handle this and future format changes without changing any product rule.

The initial proposal for discussion on 2026-12-16 is a user-invoked skill, provisionally `upgrade`. It would recognize formats from the files, show the proposed changes, convert with consent and check what changed. It would ask about ambiguous cases. These are proposals.

## What is established

- Updating the installed plugin is a separate step. Hive has no public release yet. D60 leaves a migration system, project version stamps and checks at skill startup out until there is a demonstrated need.
- The skill is separate from `identify-specification-elements`. That change provides a script operation for missing IDs. Until a skill exists, Hive reports missing IDs and does no conversion along the way.
- This idea is taken up directly after `identify-specification-elements` (owner, 2026-12-22, D128). Nothing of it is designed or built in that change.
- What that change does with older files (owner, 2026-12-22, D128): nothing is converted without being asked. A specification without IDs is reported. A delta in the earlier format that modifies, renames or removes something is reported, and no starting point is made for it from today's text. A delta that only adds counts as a draft, and only the script's `assign` completes a draft. A conversion here starts from those reports.
- Until the conversion has happened, regular work on specifications stops (owner, 2026-12-22, D129): while any living specification lacks IDs, no change with delta specifications can be completed, validated, projected or consolidated. Reading, discussing, drafting, the status and the check of the whole collection go on. So this conversion is the first step in every existing project.
- Adding IDs alone may not complete a conversion (owner, 2026-12-22, D129). Existing references written as a title and a path also have to be considered, together with pending changes and mappings that are ambiguous. How is not decided.
- [migrate](../../specs/skills/migrate.md) leaves existing Hive specifications and changes intact. A conversion in place would also need to address [who writes specifications](../../specs/skills/activities.md). D17 and D28 require an independent outcome and a demonstrated need for a new skill.

## Cases that matter

- Two branches assigning random IDs independently can give the same rule different identities. A shared conversion would let both branches use the same IDs. A pending delta that exists only on one branch would still need attention there.
- An [old delta](../../plugin/docs/specification-format.md) can give a replacement statement without the original text. If another change has since altered the rule, copying today's text into `Before` can make an outdated change look current. The [earlier trial](../specification-model/idea.md) reproduced the overwrite under the old format. Matching a name alone cannot establish what the author started from.

## Open Questions

- Which projects already need the conversion, and would documented steps with the script suffice?
- Should this be an independent skill or part of an existing activity? What name distinguishes it from updating the plugin?
- Where does format conversion end and [curation](../specification-curation/idea.md) begin when a new convention requires judgment about content?
- How should a team share one set of IDs and handle partially implemented changes, including deltas whose starting state is unknown?
- Which activities can safely continue when they encounter older files?
- How long should conversions remain available, and which versions can projects skip?
