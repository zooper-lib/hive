# Add activity band: tasks

## Tasks

- [ ] 1. `metadata.hive-lead` in the seven led skills (`explore`, `specify`, `bootstrap`, `design`, `plan`, `implement`, `fix`), and the consistency test in `tests/instructions` ("The lead as skill metadata" in `design.md`)
  - Verify: `python3 -m unittest discover tests/instructions`; the new test fails when one `hive-lead` is changed to another persona and when one is removed (try both, then restore); the size budgets still pass; `claude plugin validate plugin` reports no problem with the skills
- [ ] 2. Packaging: `plugin/claude-code/hooks.json`, an entry `register.tsx` that registers nothing yet, the type contract, the manifest entries; `tests/distribution` allows `claude-code` and refuses `plugin/hooks/` ("The module lives in `plugin/claude-code/`")
  - Verify: `python3 -m unittest discover tests/distribution`; it fails when a `plugin/hooks/hooks.json` is added (try, then remove); `claude plugin validate plugin` names `claude-code/register.tsx` as the module; a Codex session with the plugin installed lists no hooks of Hive in `/hooks` and asks for no hook trust
- [ ] 3. `tests/presentation`: the runner on a temporary copy of `plugin/`, skipped without `claude`; the suite in `docs/releasing.md`, and in the release skill's checks as a step that stops the release when the suite was skipped or failed ("Checks run locally")
  - Verify: `python3 -m unittest discover tests/presentation` runs `validate` and `test` and passes; with `PATH` lacking `claude` it reports a skip with the reason; the temporary copy is gone afterwards and `git status` shows no test file under `plugin/`; the release skill's step, read against a skipped run's output, stops
- [ ] 4. `personas.ts`: names and roles from the definitions, the colour table, the neutral bar; measure candidate theme keys for the neutral bar in both themes and record the choice under `Findings` in `design.md` ("Persona names and roles from the definitions, colours in the module")
  - Verify: kit tests with `$.fs` stubbed: the five personas get their colours; a sixth definition gets the neutral bar; a missing persona folder yields no personas and no failure. Measurement: replays in dark and light theme with the evidence tools of `13-visual-presentation/2-design-questions/` (`make_replay.py`, `drive.py`), contrast of the chosen key at least 3:1 in both
- [ ] 5. `band.tsx`: invocation by the Skill tool and by a typed command in the main session, the stored activity, the band with activity and lead, the surface list ("Invocation in the main session", "Surfaces where the band is drawn", "Failure")
  - Verify: kit tests (`tests/presentation`): a successful Skill call for `hive:specify` without `agentId` shows `specify` and Priya; the same with an `agentId` changes nothing; a failed call changes nothing; another plugin's skill changes nothing; `review` shows no lead; a typed `/hive:plan` shows `plan`; on `desktop`, `vscode` and `mobile` the site is left to Claude Code (`keepsBeneath`); with the persona folder unreadable the band shows the activity without a lead
- [ ] 6. Acceptance in real sessions, terminal (D81; scenarios of `Last invoked activity`, `Skills loaded elsewhere`, `No claimed state`, `Resumption, compaction and clearing`). Small model, a throwaway project with Hive installed from this branch; present the plan and expected usage before the first run (subscription only)
  - Verify: observed and recorded under `Findings`, each as observed: typed `/hive:specify` and a model-invoked skill set the band; a subagent asked to use a Hive skill leaves it unchanged; Esc during a turn leaves it unchanged; `--resume` and `/compact` keep it; `/clear` removes it. Anything that does not hold goes back to the owner before the band is enabled
- [ ] 7. Desktop app and VS Code extension: observe the band on each (the owner's screen, or computer use with the owner's approval); add a surface to the list only where the band was observed to work
  - Verify: an observation per surface under `Findings`; the surface list matches what was observed
- [ ] 8. `docs/installation.md` (the band, Claude Code 2.1.287 or later for it, nothing to configure, Codex unaffected) and `CHANGELOG.md` under Unreleased, for users
  - Verify: read both; `tests/distribution` passes
- [ ] 9. Whole change
  - Verify: all four suites pass (`tests/instructions`, `tests/tooling`, `tests/distribution`, `tests/presentation`); `claude plugin validate plugin` has no error; `python3 plugin/scripts/hive.py validate add-activity-band` reports that the delta fits

## Findings

## Open Questions

None
