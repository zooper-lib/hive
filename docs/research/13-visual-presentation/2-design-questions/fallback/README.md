# Rendering fallback (D75 open requirement, D81), 2026-12-15

Does a failure in the module's `AssistantMessage` hook ever lose conversational content? One variant of `../hive-look` per failure mode (`make_variants.py`), each replayed (captures of `baseline`, `f3` and `m0` are in `captures/`) against a fresh copy of the hand-written session (`../make_replay.py`, no model request) at 110 columns; `check.py` looks for one phrase from every passage of the four replies. Claude Code 2.1.346.

## Replays (observed)

| Variant | Failure mode | Content |
| --- | --- | --- |
| baseline | none | all passages |
| f1 | module throws before any call into the engine | all passages: the engine drew the reply |
| f5 | module hands the engine invalid props (`text` a number) | all: the call throws inside the hook ("next() passed an argument with a props.text that is a number"), which is case f1 |
| f2 | module throws after handing the engine the shortened text | **lost**: asides and later lead text of replies 1 and 2 |
| f3 | tree refused after the hook returned, shortened text handed over (the case first observed) | **lost**, same passages |
| f4 | tree refused after the hook returned, original props handed over | all passages |
| f6 | original props handed over, then the shortened text, then a refused tree | **lost**: the last hand-over stands |
| m0 | no hand-over: the module draws the whole reply | all passages |
| m1 | m0, module throws after building its tree | all passages |
| m2 | m0, tree refused after return (Markdown inside Text) | all passages |

Every failure printed a notice (`hive-look: ui.render hook skipped: …`). Notices appear in the transcript because `--plugin-dir` folders hot-reload; an installed plugin's go to the debug log alone (documented).

Mechanism (documented, reference.md of the plugin-authoring skill, and consistent with every replay): a failed `ui.render` hook "is skipped alone … what it had from `next(e)` stands". The module's design handed the engine only the reply's leading text to keep the engine's bullet; after any failure, that shortened text is all that is drawn.

## Test kit (`claude plugin test`, `kit/surfaces.test.tsx`)

Validation of the returned tree on `terminal`, `desktop`, `vscode`, `mobile`; the kit does not paint.

- m0 (no hand-over): every passage present and three asides found, on all four surfaces.
- hive-look (hand-over): the tree validates on all four; the leading text is inside an opaque engine node (`{"type":"engine"}`), so the kit cannot show it.
- f3: the refused tree is caught on all four surfaces ("hive-look drew nothing on the … surface").
- Without stubs for `$.fs`, the module's persona loading fails in the kit and the hook is skipped: the test stubs `fs.exists`, `fs.list`, `fs.read`.

## Not covered

- A tree that validates and then throws while a surface paints it. Documented: "the engine draws its own there, from the props as handed down above what threw". Not constructed.
- Actual painting in VS Code and the desktop app.
- A future Claude Code version refusing a tree shape accepted today: with no hand-over, the documented and observed outcome is the engine's full drawing; with a hand-over, partial loss.

## Consequence

Content is preserved in every tested failure mode if the module never hands the engine altered props for a reply it takes over: it either leaves the reply to the engine (`next(e)`) or draws the reply wholly itself. The cost: a reply the module draws loses the engine's own bullet (`⏺`); no `AssistantMessage` prop controls it (only `isFirstOfReply`, which says where it goes). Blocks with `isSummary` lose their native "· summary" mark when a module draws them, so they are left to the engine.
