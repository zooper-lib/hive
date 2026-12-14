# Rebuild the concluding and assessing activities: design

## Decisions

### The methods stay, the reading goes

These four texts already are methods: tables of checks, numbered procedures, the reviewer's instructions. They are not rewritten. Each keeps its sections in their order and wording. What changes:

- "Read first" is removed. `Who is working` and `What holds throughout` stand first and state, in the skill's own words, what the skill relied on the shared documents for.
- Every "as … in `<document>` describes" on the usual path is replaced by what that passage says, at the place where it is used. A document stays named only for a path that is rarely needed: `specification-format.md` (reading a delta, the script not runnable) and `session-log.md` (writing a log).
- `Finishing` becomes `Complete`, and `When the session stops early` is added.
- The steps are not renumbered into `## 1.` sections: the texts have two outcomes (`close`), a per-finding procedure (`improve`) or no sequence (`next`). The structural test accepts that, as it does for `explore`.

### No lead

None of the four has a lead (D32). `Who is working` says so. The test for the shape reads no persona at the start and expects no table of sides for a skill without one. `improve` keeps bringing in the persona the cause needs; `review` keeps its reviewers.

### What a reviewer reads

A reviewer was told to read `artifacts.md`, `knowledge-discovery.md` and `verification.md` first, in full: about 50,000 bytes per reviewer, most of it about how activities write artifacts. The reviewer's instructions now state what a reviewer needs of them: what the files of a change are and that behavior stands in the specifications only, how the project's knowledge is found, and what counts as evidence. `specification-format.md` is still read when specifications are involved, because a delta cannot be read without it.

### What becomes of the decisions and checks

| Skill | Decisions and checks of the previous text | Now |
| --- | --- | --- |
| `close` | Outcome settled; logs and uncommitted work; findings; lasting knowledge; one operation; the six checks of consolidation; other pending changes; verification of the result; code of a discarded change; dependents of a discarded change; the three reports | All kept in their sections. From the shared documents, stated in the skill: when a change is built and verified, when evidence still holds, what counts as behavior, the three kinds of lasting knowledge with what the user can decide for each, how affected changes are found and what is recorded in them |
| `review` | Subject; logs never read or handed on; subjects and reviewers; what belongs to the change; announcement; fresh contexts; what a reviewer gets; the reviewer's instructions; no second agent; bringing together; settling with the two tables; only an established reason; change without `tasks.md`; no second round | All kept. Stated in the skill: who decides what about a finding, what makes a rule established, how a task or an entry under `Verification` is reopened, what follows a correction through the change |
| `improve` | Sources; per finding: what happened, what the project knows, cause table, proposal, decision, apply, verify, the entry in `Findings`; boundaries; report | All kept. Stated in the skill: how the project's knowledge is found, how a proposal is put and what an answer covers, what shows that an improvement works |
| `next` | Scope; the table of what is found; the comparison of agreed behavior; relations between changes; request without artifacts; answering | All kept. Stated in the skill: what an open question blocks, what `None` shows, when a change is built and verified, which specifications apply to a change |

Decisions of the record that these skills carry out (D32 no lead, D43 final review in the producing skills, D49 changed artifact, D52 blocks, D54 and D66 agreed behavior, D55 unrelated defect, D63 unreadable document, D64 lasting knowledge, D67 script, D69 same session) are kept; D5 is revised as for the other families, D9 and D37 as D72 says.

### One addition in `close`

The report of a consolidation names what can come next "only where something follows from the closing". Runs have called a dependent change ready to be built when only its dependency was resolved. The sentence now says that a resolved dependency does not make the dependent change ready, and that what it needs is read from its files.

### Evaluation

Baseline at the commit before this change; the same cases after. Cases with a brief for the user are run for the first turn in both arms and continued where the first turn ends in a question, with the same answers on both sides. The recorded failures of `review` (announcement) and `next` (overview) are reported, not tuned.

## Findings

## Open Questions

None
