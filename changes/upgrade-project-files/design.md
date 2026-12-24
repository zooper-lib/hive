# Upgrading Hive project files: design

## Decisions

### One command, a temporary request file, and a fingerprint that binds the write

Confirmed by the owner on 2026-12-23, with the qualifications that follow the first paragraph.

`hive.py upgrade` has three uses. Without an option it reports, and changes nothing: what establishes a need, what cannot be resolved, and what is left out and why. `upgrade --prepare FILE` creates the request file, and run again on a filled-in file it prepares the whole conversion in memory, verifies it, prints the summary and prints a fingerprint. `upgrade --write FILE --prepared <fingerprint>` reads everything again, prepares the conversion again, and writes only when the result has that fingerprint. The places that may be references and the links that may be affected are part of `--prepare`, so nothing lists them when no conversion is needed.

- **The request file is JSON, named by the skill, outside the project, and deleted after the write.** Nothing reads it in a later session. Losing it costs a new preparation and nothing else. It is no registry, journal or record of an upgrade.
- **The script writes the places, the agent only answers them.** Each place that may be a reference has a key of file, line and column, so that two places in one line are told apart, with the text of the line and the elements it could mean. The agent sets each to one of the listed elements or to "leave as written".
- **Every place is accounted for exactly once.** At `--prepare` and at `--write` the script lists the places again from the files and compares them with the request by key. A place without an answer, a place that is there twice, and an entry for a place the files do not hold each prevent the preparation. "Leave as written" is an answer; a missing entry is none.
- **An element that gets its ID in this conversion has that ID from the first `--prepare`.** The script draws it then, as `Random and unique` says, and records it in the request file beside the heading. Every element a place could mean is therefore listed with an ID, the agent selects by ID in every case and never makes one up, the summary can show it, and the write uses exactly the recorded IDs after checking again that nothing else in `specs/`, `changes/` and `ideas/` uses them.
- **The fingerprint is a hash over what was read and what would be written:** the path and content of every file the script reads for a conversion (the Markdown files of `specs/`, the delta specifications of every folder in `changes/`, staging directories included, and `idea.md` of every pending change, which declares prerequisites), and the path and prepared content of every file to be replaced. Because the IDs are recorded, the prepared content is the same at every run on the same inputs. A changed answer in the request, a changed file, and a file that was added or removed all give another fingerprint.
- **The skill passes the fingerprint of the conversion it presented, apart from the request file.** A request edited after the approval cannot be written under the approved fingerprint. The go-ahead of the user covers the conversion with that fingerprint.
- **Where the fingerprint does not match, nothing is written.** The request file also records a hash per file that was read, so that the script names each file that changed, appeared or is gone. The skill then runs `--prepare` again on the same request: answers are kept for places whose line is unchanged, a place that is new or whose line changed is unanswered, and the script says whether the files to be replaced and what is put into them are the same as before. Where they are, the go-ahead still covers it and the new fingerprint is written. Where they are not, the skill returns to the user as `Files that changed in the meantime` says.
- **Hashes are used for this and nothing else.** They exist in the request file and in one argument, and no file of the project holds one.

Left out: places given as arguments with nothing recorded, which cannot refuse a changed file; and a fingerprint without a request file, with which the script cannot name the file that changed and the agent writes every place by hand.

The decisions below were made by the designing agent under the delegation of D188, on 2026-12-23.

### The conversion is prepared as texts in memory, and the existing checks run over them

Everything the conversion changes is an insertion inside a line: an ID at the end of a heading, an ID behind a title or a path, and the same in the quotation of a `Before`. The script builds the new text of each file from the lines it read and a list of such insertions, as `assign --living` and `Edits` do today, and never renders a specification anew.

- **`Project` can be given texts that stand in place of files.** A second `Project` over the same root with the prepared texts is the prepared state. `living()`, `deltas()`, `base()` and `carry_out()` work on it unchanged. No file is written to look at the result.
- **What is verified before the write, all by existing means:**
  - taking the listed insertions out of each prepared text gives back the bytes that were read;
  - every heading that lacked an ID holds the recorded one, and every reference that was put in is found by `references()` at its place and names exactly one element of the specification, the kind and, for a scenario, the requirement that the place was listed with;
  - the number of insertions equals the headings that lacked an ID, the resolved references by title and path, the places answered with an element, and the lines of `Before` that follow them;
  - every `Before` that matched in the files matches in the prepared state, compared with `present_content` and `content` on both;
  - the validation of every pending change in the files and in the prepared state, which gives the four cases of `Validation before and after` before anything is written;
  - what the report of the need says about the prepared state: nothing that can be converted is left.
- **A fault in any of these writes nothing.**

Left out: checks written for the conversion alone, which would be a second statement of what a valid specification and a matching `Before` are.

### What the conversion makes resolvable is taken in before the verification

Carries out D195. After the references, the places and the `Before` were put in, the prepared state is asked once more which references by title and path it resolves. Those not yet part of the conversion are added, with their column counted back to the file as it was read, and `Before` is followed again. This repeats until none is added.

- **It ends,** because every pass but the last adds at least one reference, and the files hold a limited number of them.
- **An answer somebody gave is not overridden** (D196). A place whose entry lists at least one element was decided. If it was left as written and is resolved now, the preparation ends with a fault that names the element. Its ID is then accepted as the answer for that place, and is refused where nothing is resolved there. A place without a listed element was left by the script alone and is taken in. The entry in the request file already tells the two apart.
- **Only a title can be in this conflict.** Where a reference is resolved only through the conversion, the specification at its path offered no element that can be used before, so the path was never a choice.
- **The verification stays apart from it.** It asks the prepared state itself, and any reference that can still be converted is a fault.

### One place knows what inline code is, and one function finds earlier references

- `without_code` already decides where inline code begins and ends, in order to blank it. That part becomes a helper that returns the spans with their line and column, and `without_code` uses it.
- `Spec.texts()` and `Operation.texts()` already give every text outside headings, with `Before` left out. They additionally say at which line of the file each text begins.
- One function lists, for the living specifications and for what the pending deltas add or rewrite, each reference by title and path with its state (resolved to an element, or not resolved with the reason), and each place that may be a reference. `status` counts the first list, the check of the whole collection prints it, `upgrade` uses both.
- **A reference in a pending delta is resolved** against the state of `carry_out` where there is one; otherwise by the rule of D188, which needs only the verbs of the operations in the change's delta for the specification named.
- **A living specification at the path of a staged delta** (D184) is skipped by this function's lists of what can be converted and of places, and named apart. `units()` already knows these paths.
- **A pending delta in the earlier format** is listed apart, with its change, as something no conversion changes. `d.earlier()` already finds it.
- **A living specification without a title** cannot get IDs, as `assign --living` reports today. It is reported as a form that is not recognized and establishes no need, so that it does not ask for a conversion at every run.

### `Before` follows by lines

Where an operation's `Before` matched in the files, each of its lines corresponds to one line of what the specification holds. After the conversion the lines that differ are replaced by the converted ones, inside the quotation as it stands. A `Before` that did not match, or whose change has no state to compare with, is not touched. The check above shows that it matches afterwards. Where it did not match and matches in the prepared state, the report names the operation (D171).

### `assign --living` stays, and shares the function that gives headings their IDs

The loop of `assign_living` becomes a function that returns, per file, the headings to change, and takes the source of IDs and the paths to skip. `assign --living` calls it with nothing skipped and writes, as specified. `upgrade` calls it with the specifications of staged units skipped and with the recorded IDs, and adds the references.

The source of IDs for `upgrade` is `Ids` with a recorded sequence: at the first `--prepare` each ID is drawn as today and appended to the request file; later runs take them in the same order, and a run that needs one more than was recorded at `--write` is refused as a conversion that is not the prepared one.

### Where the recommendation of the upgrade stands

In the reports of the script, once. Where `status`, `validate` and the other commands report specifications without IDs, a delta in the earlier format or references by title and path, the lines that today name `assign --living` say what is affected, what goes on, and that Hive's `upgrade` skill converts it. For a delta in the earlier format that modifies, renames or removes something they name Hive's `specify` skill instead, as they do today, and `upgrade` itself reports such a delta the same way (D190). Each skill keeps the sentence it has at "Tell the user at the start" and names the `upgrade` skill there in place of `assign --living`; `specify`'s `not-fitting.md` and `next` likewise. No skill gets a further check or a further paragraph. Several skills are within a few bytes of their budget, so the sentences are exchanged, not extended.

### The order in which files are replaced

`write_files` puts files in place in the order of its plan. `upgrade` orders the plan: first the living specifications that get IDs in headings, then every other file, and among those the files that hold a reference by title and path last.

- **What this gives after a killed process:** a file that only refers to elements is replaced after the specifications that hold them, so a reference from a pending delta, or from a specification that got no heading IDs, to an ID that no file holds yet is not left behind. And where the conversion held a reference by title and path outside the specifications that got heading IDs, one such reference is still there until the last file is replaced, so the next run establishes the need again and lists the places that were not converted.
- **What it does not give:** two specifications that get their IDs in the same conversion can refer to each other, and whichever is replaced first then holds, for a moment, a reference to an ID that the other does not hold yet. A process killed in that moment leaves it, and the check of the whole collection reports it as a reference that leads to nothing. And where missing IDs were the only thing that established the need, a process killed after the last heading was written can leave a file that held only settled places unconverted without a trace, which is the limit D169 accepted. Nothing is added to remove either (D190). The limits of D133 hold.
- It costs a sort key. No journal, and nothing is read back after a failure.

### Links that may be affected

At `--prepare`, where headings get IDs: every `.md` file below the root, except in folders whose name begins with a dot, is searched line by line for inline links `](path.md#anchor)` whose path, taken from the file's folder, is a living specification that gets heading IDs. The summary gives the number per file and says exactly this scope. Reference-style links, HTML and other roots are not searched, and the summary says so in one sentence.

### Uncommitted work is shown by the skill

The script does not call Git (D170 makes no version control system a requirement). The summary of `--prepare` names the files to be replaced, and the skill asks the project's version control which of them hold uncommitted work, with `git status` where the project uses Git, and says so where it cannot be established. The work is preserved by construction: the conversion inserts into the file as it is at the write, and the fingerprint refuses a file that changed after it was shown.

### Nobody leads the skill

As in `migrate`: the work is exact, the script decides what it can, and the agent reads sentences. Priya (Product Owner) is read and brought in only where a conversion would need a decision about behavior, to put the question that then goes to `specify`. The skill is one file, `plugin/skills/upgrade/SKILL.md`, about the ordinary path: report, prepare, read the places, ask what the evidence leaves open, prepare again, summary, go-ahead, write, report. It gets a budget of its own in `tests/instructions/test_plugin.py`, which the plan proposes and the owner is told.

## Findings

- **No comparable framework converts the content of existing specifications after a format change** (looked up 2026-12-23). OpenSpec's `update` regenerates tool files and never reads `specs/` or `changes/`; its `--dry-run` computes the same result again and persists no plan. spec-kit never modifies `specs/` on an upgrade and overwrites a managed file only while it still matches a recorded hash. BMAD's migration from v6 to v7 shows a plan, changes nothing until it is approved, and keeps backups and a written record, which D165 and D168 rule out here. For "prepare, show, then apply only that": Terraform applies a saved plan and refuses it when the state it was made from has changed; `git apply --check` tests against the present content and writes nothing. What can be reused is the pattern, not a mechanism: a prepared conversion that is refused when its inputs changed.
- **`ideas/specification-model/handover.md` (section 11.6) left content hashes out of the specification model,** as a way to version requirements. A hash that only tells whether a file is still the one a conversion was prepared from is a different use, and is named here so that it is not taken for the mechanism that was left out.
- **`HIVE-ROADMAP.md` still says that nothing about the skill is decided.** D165, D166 and D168 to D178 decided it. Not corrected here.
- **`--living` already has two meanings** (`ideas/specification-tooling-follow-up/`). A conversion command of its own adds no third.
- **A reference by title and path in a pending delta whose change cannot be carried out** was first read here as resolved against what the change starts from together with what it adds. The owner did not confirm that reading (2026-12-23): it would convert a reference to a title the change renames or removes. It is a question in `idea.md`.

## Open Questions

None
