# Problems requiring the user

Use when `status`, `assign` or `validate` reports any case below. Never repair these silently, even when the answer looks obvious. Where one lies in a technical delta, leave the delta to `design` and hand it over as the skill says.

## Stale starting point

`Before` describes a version that has changed since agreement.

1. Read the whole current requirement and any recorded cause of the change.
2. Explain the expected, current and proposed behavior, even if compatible. For invisible differences such as trailing spaces, name the kind and location in one sentence and ask as usual.
3. Keep the issue under `Open Questions` until settled with the user.
4. Revise `After` to preserve intervening changes that should stand. Run `assign <name> --renew <DELTA-…>` for that operation alone. It updates `Before` to the current text and shows both versions.

> “We agreed on administrator cancellations at any time when the cutoff was the previous day. It's now two hours. Should administrators still be exempt?”

Never renew just to clear a warning.

## Damaged ID

Report the element and actual heading value for malformed or wrong-kind IDs. Never replace or guess an ID. Other files may reference it. History may reveal the original.

- The damaged ID blocks this change only if an operation or reference uses it.
- A name ending in brackets around 12 valid ID characters triggers the same report. If intentional as a name, reword it.

## Wrong place

The first directory under `specs/` says the kind: `specs/product/` or `specs/technical/`, the same inside a change. The script reports a delta or a specification outside both, and a delta in another collection than its specification.

- Tell the user which file stands where and which kind its place gives it, or that it has none. Let them settle where it belongs. If this change depends on it, keep it under `Open Questions` until then.
- Do not move a file, put the delta into the other collection or change an ID to make the report go away.

## Earlier delta format

The starting point is unknown. Never convert the delta or fill `Before` from today's text. That could disguise stale work. Explain this and redefine the intended change with the user from current specifications.

A misplaced colon like `**Reason**:` in this session's draft is a formatting slip. Correct it.

## Partial migration

Tell the user which migration stopped partway. Investigation can continue. Do not assume the unit is complete.

- Wait for `migrate` to resolve it with the user if this change targets or references the unit or uses a missing member's path.
- Continue unrelated changes.

## Living specifications without IDs

Tell the user that `upgrade` adds missing IDs and converts earlier references without other changes. They start it. Never run it as a side effect.

Only one format may be active. Reading, discussion and drafting continue. All changes to specifications wait, even those targeting other files.
