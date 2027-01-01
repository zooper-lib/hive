# The change does not validate

Use when `validate <name>` reports a problem. Build no decision on what it affects, and never repair it silently. The file a report names does not say by itself who has to resolve it.

## Tell product and technical problems apart

Go through every reported problem and ask what has to be settled to resolve it.

| What has to be settled | Action |
| --- | --- |
| What the product does, or it is unclear which of the two it is | Record the question under `Open Questions` in `idea.md` and recommend `specify`. Leave the product delta alone |
| Whether the product result is complete, because it was never checked whole or something it rests on has changed since | The same |
| Only technical requirements, for example a technical requirement that still cites a product requirement this change removes | Resolve it here, as below. Do not reopen the product definition for it |
| A specification without IDs, an unfinished migration or a prerequisite that does not fit | Follow the skill's table for it. For a prerequisite, name the change and what is wrong with it |

## Resolve the technical part

1. **Check the product basis again.** Read the whole `project <name>` output. While a problem remains, it shows the product specifications for inspection only, and only where none can bear on them. Compare them with `idea.md`. A mismatch or a withheld result is a product question, as above.
2. **Take what is shown for what it is.** It tells you what the product is to do. It is no valid state of the change, and nothing that depends on the open problem goes ahead.
3. **Settle the technical requirement** under step 3 of the skill. If the user has already authorized a change to it, carry that through without asking again.
4. **Run `validate <name>` again.** The design is complete only when the whole change validates.

## A technical delta that no longer matches

- **Stale `Before`:** the requirement changed since the delta was written. Explain to the user what the delta expected, what holds now and what this change wants, even if they are compatible. Keep it under `Open Questions` in `design.md` until it is settled. Then revise `After` so that it keeps what should stand, and run `assign <name> --renew <DELTA-…>` for that operation alone. Never renew merely to clear the report.
- **Damaged or unknown ID:** report the element and the value. Never replace or guess an ID. Other files may cite it.
- **Wrong place:** the first directory below `specs/` says the kind. Tell the user which file stands where and let them settle where it belongs. Move nothing to clear the report.
- **Earlier format:** its starting point is unknown. Never fill it in from today's text. Settle with the user what is to change and write the operation anew.
