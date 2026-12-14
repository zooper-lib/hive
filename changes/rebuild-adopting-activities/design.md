# Rebuild the adopting activities: design

## Decisions

### The methods stay, the reading goes

As for the third family: both texts are procedures already and keep their sections, tables and numbered steps. "Read first" goes; `Who is working` and `What holds throughout` stand first; each reference to a shared document on the usual path is replaced by what it says; `Finishing` becomes `Complete`, and `When the session stops early` is added.

### `bootstrap` has a lead and gets the sides

Priya leads with Diego and Tilda, as before (D32, D33). The three definitions are read at the start. Their sides are stated once and applied where the judgment of this activity is: when a behavior is sorted into requirement, question, defect or detail (step 3), and when a question is put (step 5). Priya's own judgment is what is a rule and what is only what the code happens to do.

### `migrate` has no lead

Kept. Priya is brought in for a point where the meaning of the domain decides whether a conversion is faithful.

### The format of a specification

Both skills write specifications. Each states the form it writes on its usual path: `bootstrap` a delta that adds requirements, with the example of `specify`; `migrate` a living specification. `specification-format.md` stays the reference for the delta operations: `migrate` reads it in full before a pending change with deltas is converted, `bootstrap` for any operation other than adding requirements.

### What becomes of the checks

| Skill | Checks of the previous text | Now |
| --- | --- | --- |
| `bootstrap` | Look before the scope; not again what is specified; a pending change is not existing behavior; right activity; scope and its division; evidence gathered and weighed; the four kinds of behavior; deltas only, behavior only; clarify; verify with what each requirement rests on; validate; defects with the two options; the two completions with the review list; findings; next step | All kept in place. From the shared documents, stated in the skill: how sources are weighed, how a question is put and what an answer covers, the sections of `idea.md`, the form of a delta, what evidence records, the three general points of the final review, how an overlap with a pending change is treated |
| `migrate` | Source and scope; authority; stock; mapping; what a conversion may do; ambiguity; existing Hive content and collisions; convert, verify, write only when verified; migration units; baseline and order of pending changes; what becomes what; removals; preserving progress and when `None` is written; tasks and evidence; verifying a change; the source; the account | All kept in place. Stated in the skill: the form of a living specification, the files and sections of a change, what `None` states, what a `Verify:`, `Evidence:` and `Reopened:` line holds, what the final review asks of a migrated artifact |

The mapping and the progress of a migration were kept in the session log "as the work goes". The log is optional now (D72): what is migrated is read from `specs/` and `changes/`, and a log is kept when a migration stops with something the files do not hold, which a large migration does.

### Evaluation

Baseline at the commit before the third family; the same cases after. Cases with a brief for the user are continued with the same answers on both sides.

## Findings

## Open Questions

None
