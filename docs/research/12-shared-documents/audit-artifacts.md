# Audit: can `plugin/docs/artifacts.md` be removed?

Not yet. Nothing was modified. There are seven gaps I rate (A), and the documents that stay link to it in five places. Line references are `file Lnn`; skill references are to `plugin/skills/<name>/SKILL.md`.

## The (A) gaps in short

1. **Empty `Open Questions`** is not handled by `design`, `plan` and `implement`.
2. **`plan` has no `Reopened:` rule** for a ticked task whose basis changed.
3. **`improve` records "a reopened task or `Verification` entry"** without any line form.
4. **Evidence under `Verification` is not moved** when a change later gets a `tasks.md` (`plan`, `review`).
5. **`review` creates `tasks.md`** without a skeleton or task-line form.
6. **`migrate` writes `Depends on` entries** without the `- <folder>: <reason>` form the script parses.
7. **"Hive's own files are never modified"** is carried only by `improve`.

Also (A), narrower: `implement` has no criterion for "significant technical decision", and `design` does not follow a changed decision into dependent changes.

## Gaps by section of artifacts.md

### Where things live (L7-36)

- **L36** "Hive's own files ... No activity modifies them ... also not when the user asks for it ... offer a report for Hive's source repository instead."
  - Only `improve` carries it (L22, L87).
  - `implement`, `fix`, `design` (L183) and `close` (L72-76) write code or project knowledge and have nothing. Their only related text is "do not take it from another copy of Hive", which is about personas.
  - **(A)**, rare: the rule is counter-intuitive, so an agent would follow the user.
- **L35** "`ideas/` holds no priorities, statuses or scheduling." `explore` L149 has only "Ranking or scheduling ideas" under not-part. **(B)**.

### Progress is read from the artifacts (L38-56)

- **L53** "No status field, no status in frontmatter, no status file."
  - Carried by `next` (L16, L149), `improve` (L82, for findings), `bootstrap` (L103) and `migrate` (L190).
  - `specify`, `design`, `plan`, `implement` and `review` have only "The files hold the state". **(B)**.
- Everything else is covered: `next` L16 and L78-82 has the list of what is read, "existence proves nothing", and "not yet / not needed".

### The files of a change (L58-71)

- **L71** "Every skill finds them by these exact headings." Skills that create a file without having its skeleton:
  - `plan` L43 and `implement` L32 create a `design.md` "that holds this question". Neither has the skeleton (`# <Name>: design`, `## Decisions`, `## Findings`, `## Open Questions`). **(B)**: the script only needs `Open Questions`.
  - `review` L152 and L158 adds tasks and creates a `tasks.md`. It has no skeleton and no task-line form. It knows only that a task has a `Verify:` line. **(A)**: `hive.py` parses `^- \[([ xX])\] ` at column 0 with an indented `- Verify:`.
  - `migrate` L47 lists the sections but not the title lines or the `- [ ] 1.` form (L167 has only "needs a `Verify:` line"). **(B)**.
- The rest is covered.

### `idea.md` (L73-107)

Covered. `specify` L138-159 has the template and required-when, `explore` L104-114 the idea form, and `bootstrap` L77-93, `fix` L150-160 and `migrate` L47 their own variants.

### Agreed behavior is in the specifications (L109-121)

- **L116** "The comparison is one of meaning, not of wording ... needs no scenario of its own where a requirement statement or another scenario already says it."
  - Carried by `close` L27 and `next` L89.
  - Missing in `specify` (L286), `design` (L195), `plan` (L85, L157-158), `implement` (L76, L87) and `review`.
  - `implement` L76 has only the opposite guard: "A wording ... that could be read to include it does not hold it".
  - **(B)**: the risk is over-reporting gaps and sending work back to `specify` needlessly.
- **L120** "The behavior may already be agreed. Then nothing is decided again ... `specify` corrects the deltas and performs the final review again."
  - `specify` has only L77 "Ask nothing they already answer" and L80.
  - It is not explicit that such a question is closed by completing the delta without asking the user again. **(B)**.
- The rest is covered in `design` L49-55, `plan` L44 and L85, `implement` L31 and L35, `review` L24, `close` L27, L60 and L105, `next` L84-98, and `improve` L89.

### `design.md` (L123-144)

Covered by `design` L167-179 and L235.

### Significant technical decisions (L146-166)

- **L150-160**, the definition of "significant" ("consequences are material ... The weight of the consequences decides ... That other developers will have to know ... does not make it significant").
  - Defined in `design` L124 and, in one line, `plan` L43.
  - `implement` L30-32 and L67 sorts "ordinary detail" from "significant technical decision nothing records" with no criterion. **(A/B)**: this sort is the core of its table.
  - `fix` L33 uses the term as a hand-over criterion, undefined. **(B)**.
  - `next` L60, `specify` L302, `close` L67 and `bootstrap` L195 use it only for routing. **(B)**.
- **L162** "Code that does something similar elsewhere suggests an approach ..." is in `design` L47 and `plan` L46, not in `implement`. **(B)**.

### `tasks.md` (L168-208)

- **L202** "A ticked task that no longer holds ... the box is unticked. The `Evidence:` line is replaced by a `Reopened:` line ..."
  - `plan` L72 says only "Ticked tasks and their evidence stay as they are unless what they rest on has changed". There is no then-branch and no `Reopened:` form anywhere in `plan`. Replanning that changes or invalidates a ticked task has no rule. **(A)**.
  - `improve` L80 says "recorded where it belongs: a reopened task or `Verification` entry" and has no line form. **(A)**, format undefined.
- **L202, last sentence** "Once the task is done and verified again, the `Reopened:` line gives way to the new `Evidence:` line."
  - `implement` says this only for `Verification` (L98), not for tasks (L90, L108). **(B)**: `status` and `close` L103 would flag a leftover line.
- The rest is covered by `plan` L112-136 and `implement` L85-108.

### Findings (L210-222)

- **L214** "A finding is one bullet: what was done or found, why, and what it affects."
  - Only `implement` L105 has the content.
  - `specify` L99, `design` L96, `plan` L94, `bootstrap` L149, `review` L153, `fix` L165 and `explore` L114 write findings with no form. **(B)**: `hive.py` counts bullets.
- **L215** "When the activity has no artifact of its own ... its findings go into `idea.md`. No file is created merely to hold a finding."
  - Carried by `design` L96 and `implement` L112.
  - `plan` L94 records findings but can end without a `tasks.md` (L92, L106) and does not say where they go then. **(B)**.
- **L216** "recorded once ... never repeated in another artifact" is carried by no skill. **(B/C)**.
- **L219-221**, how long a finding lives: only `improve` L77-82. Skills that resolve what a finding described have nothing (`specify`, `design`, `plan`, `implement`). **(B)**.
- **L222**, the defect found by chance:
  - Full in `implement` L110.
  - `specify` L309, `design` L229, `plan` L189 and `explore` L136 have "mentioned ... neither corrected nor recorded", without what the report says (what, where, how it shows, `fix`). **(B)**.
  - `close`, `improve`, `migrate` and `fix` (for a second, unrelated defect) have nothing. **(B)**.

### Verification evidence (L224-245)

- **L245** "When a change later grows and gets a `tasks.md`, the evidence and findings from implementation that are still relevant move there from `idea.md`."
  - Missing in `plan` (creates `tasks.md`) and `review` L158 (creates it for non-trivial work).
  - Consequence: `implement` L75 and L133 look under `Verification` only "without `tasks.md`". A `Reopened:` line or evidence left there drops out of its view. **(A)**.
- **L236** "An entry under `Verification` that no longer holds is replaced by a `Reopened:` line ..."
  - `design` L186, `fix` L120 and `close` L122 and L161 name only the unticked task. They have no row for an affected change without `tasks.md`. **(B)**.
  - `review` L144, `reopened.md` L13 and `close` L104 do carry it.
- **L244** "Obsolete evidence is not kept, and there is no history or registry of verifications." No skill carries it. **(C)**.
- The rest is covered: `implement` L90 and L98, `bootstrap` L146 and L158, `review` L158, `fix` L131 and `migrate` L196 (report as record), and `session-log.md` L29.

### When a change is built and verified (L247-259)

- `implement` L66, the prerequisite check, has open questions, ticks, and `Verification` without `Reopened:`. It lacks three conditions. **(B)**:
  - "where it has no `design.md` or no `tasks.md`, it needs none" (L253);
  - "the specifications hold the behavior" (L251);
  - "evidence still holds" (L259).
- `close` L103-104 and `next` L71-74 carry all of it.

### Further sections (L261-264)

- "never replaces one of the sections above ... never introduces a convention that other skills cannot interpret."
- `explore` L114 and `specify` L160 carry it. `design`, `plan` and `bootstrap` have nothing. **(C)**.

### Where established knowledge is recorded (L266-281)

- **L279**, the accepted hypothesis.
  - `specify` L275, `design` L184 and `explore` L115 carry it.
  - Missing in `plan`: "one about planning with the tasks it affects in `tasks.md`". **(B)**.
  - "Where validating it matters, the same place says how that is meant to happen" is in no skill. **(B/C)**.
- **L281** "No artifact gets a section of its own for constraints or assumptions" is only in `specify` L160. **(C)** for `design` and `plan`.
- The rest is covered by `specify` L51-55, `explore` L41, `design` L57 and L183, and `close` L62-79.

### Open questions: where a question belongs; recording and resolving (L285-305)

- **L302** "A question is one bullet, written so that it can be understood without the conversation."
  - Carried by `specify` L47, `design` L59 and `explore` L113.
  - `plan`, `implement`, `review`, `close`, `fix`, `improve`, `bootstrap`, `migrate` and `other-changes.md` write questions with no form given. **(B)**: `hive.py` tolerates non-bullets.
- **L303** "An assumption that materially affects the outcome ... is recorded as an open question at once." Missing in `plan` and `implement`. **(B)**.
- **L304** "One that another answer has made pointless is removed", and **L305** "the question is removed from the list": no skill says to remove the bullet. **(B)**.
  - `specify` L272 says "Each answer is written down".
  - `design` L54 says "write the answer with the question in `idea.md`", which keeps the question there by design.
- The table of where a question belongs is covered in every skill that records one.

### What the section says (L307-322)

- **L311-315** absent, lists or `None`; "An artifact without it is incomplete."
  - `design` L79, `plan` L70 and L72, and `implement` L63 test only "missing or lists questions". `review` L33 tests only "lists questions".
  - A heading with nothing under it matches no row. That state is produced by `explore` L113, `fix` L164, `review` L158 and `bootstrap` L166.
  - `close` L25 and `next` L18 and L56-59 do say "absent, empty".
  - **(A)** for `design`, `plan` and `implement`; **(B)** for `review`.

### What an open question blocks (L324-337)

- **L335** "In an artifact that was never completed, nothing counts as settled."
  - Missing in `design` L79, `plan` L70, `implement` L63 and `next` L28. They have only "what demonstrably does not depend on it".
  - **(B)**.
- The rest is covered.

### Reopening (L339-344)

- **L344** "Evidence that contradicts an accepted hypothesis reopens the decision that rests on it ..."
  - Carried only by `implement` L32 and L37, and only for technical decisions.
  - Missing in `design` and `plan` (a product or technical hypothesis shown false while reading the code) and in `review`. **(B)**.

### When an artifact changes after work was built on it (L346-371)

- **L350** "... and the changes that depend on this one."
  - `design` L186 follows a changed decision only into this change's `tasks.md`. Dependent changes build on its decisions (`design` L82) and are not looked at. **(A/B)**, narrow.
  - `review` L159 has the same limit. **(B)**.
- **L359** "No open question is recorded where ... the consequence is only rework or renewed verification." Missing in `design` L186, `fix` L117-121 and `close` L122. **(B)**.
- **L371** "a possible effect that cannot be confirmed is reported to the user and reopens nothing." `fix` L123 has only the first half. **(B)**.
- `plan` has none of this section; see `tasks.md` L202 above.
- `specify` reaches L363-371 only through `reopened.md` L25; see the last section.
- `close` L120-122 and `fix` L115-123 carry the cross-change method themselves.

### Relationships between changes (L373-414)

- **L414** "Where the Git history shows such a change since the delta was written, read what changed before building on the delta."
  - Carried by `implement` L65 and `next` L105.
  - `design` L80 and `plan` L70 only run `validate`. **(B)**.
- **L400**, entry form: see the formats table (`migrate`).
- The rest is covered by `other-changes.md` (whole file), `ideas.md` L22, `implement` L66, `close` L107, L119 and L161, `next` L100-105, `bootstrap` L104, and `specification-format.md` L195-202.

### Developing an artifact / the final review (L416-448)

- **L441** "no assumption that matters remains that is neither confirmed, nor recorded as an open question, nor recorded as an accepted hypothesis."
  - Not in the Complete lists of `specify` L284-289, `design` L205-209 or `plan` L167-169. `specify` and `design` handle it only as it arises (L275, L184).
  - `bootstrap` L171 and `migrate` L158 have it. **(B)**.
- **L442**, no contradiction with other artifacts, living specifications or pending changes: `plan`'s Complete has no such item. **(B)**.
- The rest is covered by each skill's own steps and "Only then write `None`".

## Formats and templates

| Format (artifacts.md) | Defined in | Writers or readers without a definition |
| --- | --- | --- |
| `idea.md` skeleton (L76-92) | `specify` L138-155 (identical block), `explore` L104-110 (idea form), `bootstrap` L77-91, `fix` L150-160, `migrate` L47 (prose) | None |
| `design.md` skeleton (L125-135) | `design` L169-179, `migrate` L47 (sections only) | `plan` L43 and `implement` L32 create the file (B) |
| `tasks.md` skeleton and task line (L170-181, L189) | `plan` L112-124 | `review` L152/L158 creates the file and adds tasks (A); `migrate` has no line form (B); `implement` L106 adds tasks but sees existing ones |
| `Verify:` line | `plan` L136, `implement` L89, `migrate` L167, `review` L96 | `review` as a writer has no quality rule (B) |
| `Evidence:` line (L190-199, L226) | `implement` L90-96, `migrate` L167 and L170 | None |
| `Reopened:` under a task (L202-208) | `reopened.md` L13-20 (with example), `design` L186, `implement` L37 and L108, `review` L144, `close` L122, `fix` L120, `migrate` L171 | `plan` (A), `improve` L80 (A) |
| `Reopened:` under `Verification` (L236-243) | `review` L158, `bootstrap` L158 (full form), `reopened.md` L13, `implement` L75 and L98, `next` L63 | `improve` L80 (A); `design`, `fix`, `close` L122 for affected changes without `tasks.md` (B) |
| Evidence entry under `Verification` | Content only: `implement` L98, `bootstrap` L146 | Its form (a top-level bullet, which `hive.py` counts) is in no skill, and not in artifacts.md either, so removal loses nothing |
| `Depends on` entry `- <folder>: <reason>` (L386-390, L400) | `other-changes.md` L19-25 | `migrate` L130 says "one bullet ... with the migrated name ... and what is needed", without the colon form. `hive.py` takes the name before the first `:` (A/B). Readers need nothing |
| `Findings` entry (L214) | `implement` L105 | All other writers, listed under Findings above (B) |
| `Open Questions` entry (L302) | `specify` L47, `design` L59, `explore` L113 | All other writers, listed above (B) |
| What `None` means (L309-322) | `close` L25, `next` L18, `specify` L291, `design` L211, `plan` L171, `migrate` L47, `review` L96 | `implement` and `bootstrap` only by use; the empty state is missing in `design`, `plan`, `implement` (A, see above) |
| Who writes `None` | `explore` L113 (never), `fix` L164 (never), `bootstrap` L166/L181, `migrate` L154-161, `review` L158 | None |

## Links from documents that stay

- **`specification-format.md`** links artifacts.md four times.
  - L10: where a behavioral question goes.
  - L197: "defines how" a dependency is declared. After removal, no staying document defines the entry form; only `other-changes.md` does.
  - L213: how `related` output is used.
  - L214: `status`.
- **`session-log.md`** L5 links it once.
- **The test** `tests/instructions/test_plugin.py` (`test_marked_passages_are_identical`) counts `<!-- same: idea-template -->` blocks against a fixed `SAME` table. `specify`'s block loses its twin.

## What `reopened.md` needs in order to stand alone

The within-change part is already there: step 1 (L350), the three-row table (L353-357) with the `Reopened:` forms, and L359-361. Only L25 depends on artifacts.md. To replace it, `reopened.md` needs the cross-change part, L363-371:

1. **Apply the same table to each affected change.** "The activity that does this work looks at the pending changes it touches and applies the table above to each of them."
2. **A change can be affected without a delta for the capability** (L365). "it may assume the altered behavior, rest a technical decision on it, or hold work or evidence that was obtained against it. A delta that still validates does not show that what it assumes still holds."
3. **The look is proportional** (L366). "It reads the places where a pending change names what was altered, not every pending change in full", in four steps:
   - "Say what was altered, in the words the project uses for it: the requirements whose behavior changed, the states, rules and terms involved."
   - "Find where the pending changes name it" with `related <change> --term <word>`. Three points belong here:
     - with the change name, the script "searches for the names in the change's deltas by itself", and lists declared dependencies and deltas for the same capability; `specify` L64 only has the form without a change name;
     - "A change for another capability rarely uses those names, so give it the words of the behavior as well, shortened to what their forms have in common";
     - "where it cannot be run, search `changes/` for the same words."
   - "Read those places, and what is needed around them to understand them, and decide for each change whether it is affected."
   - "A change that names none of it is not examined. The user is told which changes were looked at, and which were not because nothing in them names what was altered."
4. **Only confirmed effects reopen anything** (L371). "Only what is demonstrably affected is reopened; a possible effect that cannot be confirmed is reported to the user and reopens nothing."

One thing to decide when rewriting: L363 is worded for "work done outside a pending change" (a correction, a consolidation, a discarding). For `specify` the realistic cases are narrower: changes that declare a dependency on this one (already in step 1 of `reopened.md`), and changes that conflict with the new decision, which `other-changes.md` L14 handles as an open question in both. The replacement for L25 should name those two and give the search method above for finding them.