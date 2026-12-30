# Taking up an idea

Apply all relevant sections before moving anything.

## Partial adoption

- Agree on the part to take with the user. Create `changes/<name>/`. Move only material for the selected part. Never copy or silently discard it.
- Keep in `ideas/` the information, decisions and research on the rest, and the questions that concern only the rest.
- In the change, distinguish what enters `Scope` from what stays outside under `Exclusions`.

## Unfinished exploration

A `hive-explore.log.md` means exploration stopped early. Tell the user. Ask whether to finish with `explore` or proceed to product definition, unless they have already said which explicitly. Leave the log untouched until they choose to proceed.

Before moving the folder or selected content, recover missing decisions, reasons, findings and needed context in `idea.md`. List unresolved questions and unconfirmed assumptions under `Open Questions`.

| Taking up | Log handling |
| --- | --- |
| Whole idea | Delete the exploration log once its content is in `idea.md`. Never move it into the change |
| Part only | Transfer only relevant content. Leave the log and remaining material with the idea. Append what moved, the change name and an updated `Resume at:`. Preserve earlier entries |

Continue with the selected scope. Resolve outstanding points during definition.

## Need outside the change

Keep scope unchanged and the question open in `idea.md`. Offer these choices to the user.

- Include the needed behavior here.
- Start a separate change and declare the dependency as [other-changes.md](other-changes.md) describes.
- Leave the question open.

Only a change or its operation can be a dependency. Never depend on an idea.
