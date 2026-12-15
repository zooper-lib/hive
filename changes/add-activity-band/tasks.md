# Add activity band: tasks

## Tasks

- [x] 1. `metadata.hive-lead` in the seven led skills (`explore`, `specify`, `bootstrap`, `design`, `plan`, `implement`, `fix`), and the consistency test in `tests/instructions` ("The lead as skill metadata" in `design.md`)
  - Verify: `python3 -m unittest discover tests/instructions`; the new test fails when one `hive-lead` is changed to another persona and when one is removed (try both, then restore); the size budgets still pass; `claude plugin validate plugin` reports no problem with the skills
  - Evidence: on 2026-12-15, `python3 -m unittest discover tests/instructions`: 14 passed, among them "the metadata names the persona who leads". With `plan`'s `hive-lead` changed to Tilda it failed (`['Tilda'] != ['Diego']`), with the metadata removed it failed (`[] != ['Diego']`); restored. The size budgets pass after two were raised (Findings). `claude plugin validate plugin` (2.1.347): passed, 12 skills, nothing about the skills
- [x] 2. Packaging: `plugin/claude-code/hooks.json`, an entry `register.tsx` that registers nothing yet, the type contract, the manifest entries; `tests/distribution` allows `claude-code` and refuses `plugin/hooks/` ("The module lives in `plugin/claude-code/`")
  - Verify: `python3 -m unittest discover tests/distribution`; it fails when a `plugin/hooks/hooks.json` is added (try, then remove); `claude plugin validate plugin` names `claude-code/register.tsx` as the module; a Codex session with the plugin installed lists no hooks of Hive in `/hooks` and asks for no hook trust
  - Evidence: on 2026-12-15, `tests/distribution`: 21 passed; with a `plugin/hooks/hooks.json` added, "only Claude Code loads the presentation module" failed, then removed. `claude plugin validate plugin` (2.1.347) names `modules: claude-code/register.tsx`. Codex 0.177.4 with the working copy installed into an empty `CODEX_HOME`: the app server's `hooks/list` answers no hooks and no warnings, and lists the 12 skills; a control copy with `plugin/hooks/hooks.json` answers one hook, `untrusted`. The list was read from the app server, not from the `/hooks` screen
- [x] 3. `tests/presentation`: the runner on a temporary copy of `plugin/`, skipped without `claude`; the suite in `docs/releasing.md`, and in the release skill's checks as a step that stops the release when the suite was skipped or failed ("Checks run locally")
  - Verify: `python3 -m unittest discover tests/presentation` runs `validate` and `test` and passes; with `PATH` lacking `claude` it reports a skip with the reason; the temporary copy is gone afterwards and `git status` shows no test file under `plugin/`; the release skill's step, read against a skipped run's output, stops
  - Evidence: on 2026-12-15, `python3 -m unittest discover tests/presentation`: 2 passed (`validate`, and `test` with its kit tests). With `PATH=/usr/bin:/bin`: `OK (skipped=2)`, "claude is not installed; the presentation module was NOT checked". No `hive-presentation-*` folder left in the temporary directory, no test file under `plugin/`. Step 1.5 of the release skill names `skipped` in the output as a reason to stop; that output contains it
- [x] 4. `personas.ts`: names and roles from the definitions, the colour table, the neutral bar; measure candidate theme keys for the neutral bar in both themes and record the choice under `Findings` in `design.md` ("Persona names and roles from the definitions, colours in the module")
  - Verify: kit tests with `$.fs` stubbed: the five personas get their colours; a sixth definition gets the neutral bar; a missing persona folder yields no personas and no failure. Measurement: replays in dark and light theme with the evidence tools of `13-visual-presentation/2-design-questions/` (`make_replay.py`, `drive.py`), contrast of the chosen key at least 3:1 in both
  - Evidence: on 2026-12-15, kit tests (12 passed): the five personas from their real definitions, each with its colour, a sixth definition (Nora) with the neutral bar, an unreadable persona folder without a lead and without a failure. Measured in two sessions without a model request: `inactive` is `#999999` on the dark theme (5.9:1 on `#1e1e1e`) and `#666666` on the light one (5.7:1 on white); see Findings in `design.md`
- [x] 5. `band.tsx`: invocation by the Skill tool and by a typed command in the main session, the stored activity, the band with activity and lead, the surface list ("Invocation in the main session", "Surfaces where the band is drawn", "Failure")
  - Verify: kit tests (`tests/presentation`): a successful Skill call for `hive:specify` without `agentId` shows `specify` and Priya; the same with an `agentId` changes nothing; a failed call changes nothing; another plugin's skill changes nothing; `review` shows no lead; a typed `/hive:plan` shows `plan`; on `desktop`, `vscode` and `mobile` the site is left to Claude Code (`keepsBeneath`); with the persona folder unreadable the band shows the activity without a lead
  - Evidence: on 2026-12-15, `python3 -m unittest discover tests/presentation`: 13 kit tests passed, covering every case named here. Ten deliberate faults in the module (counting subagents, failed calls, read-only loads, dropped prompts or other plugins' skills; drawing on every surface; ignoring surveys; no lead; no neutral bar; a persona error let through) each made the suite fail
- [x] 6. Acceptance in real sessions, terminal (D81; scenarios of `Last invoked activity`, `Skills loaded elsewhere`, `No claimed state`, `Resumption, compaction and clearing`). Small model, a throwaway project with Hive installed from this branch; present the plan and expected usage before the first run (subscription only)
  - Verify: observed and recorded under `Findings`, each as observed: typed `/hive:specify` and a model-invoked skill set the band; a subagent asked to use a Hive skill leaves it unchanged; Esc during a turn leaves it unchanged; `--resume` and `/compact` keep it; `/clear` removes it. Anything that does not hold goes back to the owner before the band is enabled
  - Evidence: observed on 2026-12-15 in four sessions, Claude Code 2.1.347, Haiku on the subscription, see "Acceptance in the terminal" under Findings. Everything named here held. One further case did not, was corrected and was observed again
- [x] 7. Desktop app and VS Code extension: observe the band on each (the owner's screen, or computer use with the owner's approval); add a surface to the list only where the band was observed to work
  - Verify: an observation per surface under `Findings`; the surface list matches what was observed
  - Evidence: observed by the owner on 2026-12-15 with the viewing build, Claude Desktop (engine 2.1.345) and the VS Code extension 2.1.346: the band stands above the input field and shows `Hive · next` on both (Findings). `desktop` and `vscode` were added to the surface list; kit tests expect the band there and not on `mobile`
- [x] 8. `docs/installation.md` (the band, Claude Code 2.1.287 or later for it, nothing to configure, Codex unaffected) and `CHANGELOG.md` under Unreleased, for users
  - Verify: read both; `tests/distribution` passes
  - Evidence: both read on 2026-12-15, they say terminal only, which is what the surface list holds; `tests/distribution`: 21 passed. Adapted on 2026-12-15 after task 7: the band in all three, the other two features in the terminal only
- [x] 9. Whole change
  - Verify: all four suites pass (`tests/instructions`, `tests/tooling`, `tests/distribution`, `tests/presentation`); `claude plugin validate plugin` has no error; `python3 plugin/scripts/hive.py validate add-activity-band` reports that the delta fits
  - Evidence: on 2026-12-15, with the band on all three surfaces, repeated after the specification was completed (idea, Findings): instructions 14, tooling 51, distribution 21 and presentation 2 (71 kit tests) passed; `claude plugin validate plugin` (2.1.347) passed; `validate add-activity-band`: the delta fits. Installation and older versions are not part of this and stay outstanding (`docs/design/presentation.md`)

## Findings

- **Desktop app and VS Code** (observed by the owner on 2026-12-15 with the viewing build, Claude Desktop (engine 2.1.345) and the VS Code extension 2.1.346): passed on both. VS Code adds a label of its own, "From the hive plugin". Only a band without a lead was looked at (`next` has none); the one with a lead is covered by kit tests on both surfaces.
- **`tests/distribution` had not read the module's newest files.** It checks the files git knows, and `band.tsx`, `personas.ts` and the other new files were not on that list when tasks 2 and 8 recorded "21 passed". With all of them on it (2026-12-15) it failed once, on the `hive-lead` key in `band.tsx`, which the module has to name to read it. The test now allows that key and still refuses former skill names. Files that are added later have to be known to git before this suite says anything about them.
- **Acceptance in the terminal** (observed on 2026-12-15; plan and usage approved by the owner beforehand; plugin loaded with `--plugin-dir`, not installed; screens in `hive-reliability-evidence/13-visual-presentation/3-implementation/band/`):

  | Action | Band |
  | --- | --- |
  | `/hive:specify …` typed | `Hive · specify · ▎Priya` while the turn ran |
  | Esc during that turn | unchanged, nothing added |
  | The model invoked `hive:next` | `Hive · next`, no lead |
  | Session ended, `--resume` | `Hive · next` |
  | A subagent loaded `hive:plan` (its record holds the call) | unchanged |
  | `/compact` | unchanged |
  | `/clear` | no band |
  | `/specify` typed, the short name | `Hive · specify · ▎Priya` |
  | The model called `Skill(fix)`, the short name | first **unchanged, which was wrong**; after the correction `Hive · fix · ▎Diego` |

- **Short names.** The model may call a skill by its short name, and Claude Code reports the call as made, so the design's "naming a skill of this plugin" was not enough. The band now resolves a short name through the command list, only where no command has that name itself and one plugin offers it. Where it is ambiguous the band stays as it was. The kit test was written first and failed. The correction came after the sessions for typed skills, Esc, resume, `/compact` and `/clear`; it does not touch what they exercised.
- **Order.** The owner asked on 2026-12-15 for all three presentation changes to be built, and looks at the desktop app and the VS Code extension personally. So that this is needed only once, the other two changes are built while task 7 is open here. They rest on the module and `personas.ts`, which tasks 2 to 6 verified.
- Two size budgets had to be raised for the metadata (29 bytes per led skill): `specify` from 30,100 to 30,200 (it stands at 30,127) and `implement` from 18,800 to 18,900 (18,802). The plan assumed they would hold. No instruction was shortened for it, because the change leaves the instructions alone. In Claude Code the model does not see these bytes, in Codex it does (D78 findings).
- `tests/distribution` refuses `hive-<word>` in the plugin as a skill's former name; the key `hive-lead` in frontmatter is now allowed there, in exactly that form.
- The kit tests read the plugin's real skills and persona definitions: the runner writes them into the temporary copy, since the kit has no file system.
- The band yields to Claude Code's own surveys, which use the same place (`hasSurvey`, required by the API). It comes back when the survey is gone.
- A skill loaded read-only (`readOnly` in the Skill tool's answer) does not change the band: it was read, not invoked (D78).

## Open Questions

None
