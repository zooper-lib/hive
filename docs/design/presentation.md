# Presentation in the coding agents

Design record of how Hive's interactions are presented visually inside the supported coding agents. The numbering continues from D74. The decisions are made under the identifiers PRES-n, which are kept in the headings.

The investigation, prototypes and research are in [13-visual-presentation](../research/13-visual-presentation/README.md). What was learned from them and is settled stands in [claude-code-presentation.md](../research/findings/claude-code-presentation.md). Decisions are recorded as the owner confirms them; what is not listed under Established is not agreed.

The design phase concluded on 2026-12-15. It was implemented in three independent changes, all complete: the activity band with the module itself ([activity-band.md](../../specs/presentation/activity-band.md), D87), the persona contributions ([conversation.md](../../specs/presentation/conversation.md), D89) and the persona on reviewer rows ([reviewer-rows.md](../../specs/presentation/reviewer-rows.md), D90). Where each is shown is in D88.

Evidence labels: **documented** (official documentation), **observed** (a capture or probe in the investigation), **unverified**.

## Established

### D75 (PRES-1). Presentation consumes existing information (2026-12-15)

- **The model's output stays as it is.** No contribution classifications, no presentation-specific instructions and no additional output conventions are introduced solely to support visual rendering.
- **Presentation consumes information that already exists; it introduces no behavioral responsibility for rendering.** What it may use:
  - what the model already writes, such as the persona attribution of D31;
  - reliable native events and runtime state of the coding agent;
  - existing Hive artifacts, such as the persona definitions and the skills.
- **Not limited to persona attributions.** Notifications, activity information, the presentation of reviewers and other visual enhancements are possible, provided they draw on such information and do not change the model's behavior.

**Why:** the recorded persona runs (77 reply blocks; first counted twice, as 154) show that the existing attribution already opens a paragraph or list item in about 82 % of cases, and a prototype rendered those as asides without any change to what the model writes (observed). Classifications such as "concern" or "perspective" exist nowhere in Hive; asking the model for them would add a responsibility only for the sake of the display. Restricting the presentation to attributions alone would exclude information the coding agent and Hive already provide.

### D76 (PRES-2). Persona identity in attributed contributions (2026-12-15)

- **Form:** a coloured bar, the persona's name in bold in the normal text colour, and the role visually secondary.
- **Colour belongs to the persona, not to the seat.** It is the persona's visual identity, not a statement of its responsibilities. Several personas in one seat (D30) stay distinguishable.
- **Colour assignments are presentation data,** not a second persona definition.
- **Requirements for the implementation:**
  - the name and the contribution stay readable whatever theme is active;
  - colour is supplementary and never needed to identify a persona: the name is always shown;
  - the palette works reasonably well in light and dark themes;
  - an unknown persona or an unavailable colour falls back to a neutral bar, without affecting the displayed content;
  - no presentation-specific model instructions or responsibilities.
- **The palette and its technical implementation** were settled later, in D82 and D87.
- **Scope:** persona identity within attributed contributions. No general restriction on how colour may be used for other visual elements.

**Why:** the name in the normal text colour is readable in every theme, and the bar needs less contrast than text. Observed in the replays: a module cannot read which theme is active; named colours do not adapt (yellow on white 1.4:1); Claude Code's subagent theme keys resolve in a module, but the built-in light theme uses the same values as the dark one (about 2.9 to 3.7:1 on white, 4.5 to 5.7:1 on dark), adequate for a bar and weak for text.

**Palette findings (2026-12-15, not decisions; evidence in `13-visual-presentation/2-design-questions/palette/`):**

- **Fixed values work in both themes.** A mid-luminance value per persona reaches at least 3.8:1 on white, light grey, dark grey and black (computed), and is drawn as given in both themes (observed).
- **Name and role follow the theme.** The name in the default foreground follows the terminal. The dim role is emitted by Claude Code as `#999999` on dark (5.9:1) and `#666666` on light (5.7:1).
- **The neutral fallback bar needs another key.** `subtle` gave `#505050` on dark, 2.1:1.
- **Some colours merge under deuteranopia.** In the hue set closest to the earlier seat colours, Cora and Diego nearly merge. A set optimised for it exists, but drops green.

**Open for the implementation:** whether the subagent theme keys (`<colour>_FOR_SUBAGENTS_ONLY`) are supported outside subagents or merely resolve today. Documented: custom themes define them (terminal configuration). The API declarations shipped with Claude Code 2.1.346 state that any key a theme holds resolves in a module. Not found: any statement that they may be used outside subagents. Their names suggest they are reserved.

### D77 (PRES-3). No heuristic classification of conversational content (2026-12-15)

- **The presentation does not infer from wording** whether a passage is an important concern, a decision requiring the user's input, or another contribution worth attention.
- **Why this is rejected:** such interpretations would put semantic responsibilities into the presentation layer and could misrepresent Hive's actual decision authority.
- **Scope:** this rejects heuristic classification of conversational content, not attention-oriented visual elements. Notifications, callouts, frames and other prominent elements remain possible wherever their meaning rests on reliable existing information, native events or explicit runtime state (D75).
- **Left to later decisions:** native question dialogs and any enhancement of them (decision 6); whether open questions, unchecked tasks or other artifact state belong in the activity band (decision 4).

**Why:** nothing in the model's text marks a decision. In `specify` a question to the user is a decision, in `explore` it opens a discussion, a completion summary asks nothing. The reliability investigation found that Hive can take a suggestive wording for a decision; a frame that wrongly marks or misses a decision would mislead about exactly that boundary.

### D78 (PRES-4). The activity band shows the activity and its lead (2026-12-15)

- **Content:** the activity and its lead, nothing else for now. The band stays minimal and unobtrusive.
- **Neither approved nor rejected:** the change's name, open questions, task progress. They can be considered later, based on actual use.
- **What the band represents:** the most recently invoked Hive activity of the main session, unless a more accurate existing source is available. It does not imply that an activity is running or complete, which cannot be established.
- **Lifecycle requirements:**
  - a skill loaded within a subagent does not replace the main session's displayed activity;
  - loading a skill is not the same as invoking an activity, and neither establishes that an activity is in progress;
  - resumption, interruption, compaction and clearing keep the band's meaning accurate.
- **Source of the lead (confirmed 2026-12-15):** explicit metadata in the officially supported `metadata` frontmatter field of each led skill, together with the existing lead assignment in the skill's instructions.
  - The two serve different consumers: the metadata serves technical integrations, the sentence serves the model. This controlled redundancy is accepted.
  - A consistency test ensures that they cannot diverge unnoticed.
  - The presentation does not depend on the wording of the instruction.
  - No generation mechanism and no restructuring of the skill architecture to remove this redundancy.
- **The metadata schema, the access to it and the lifecycle events** were settled when the band was built (D87).

**Feasibility findings (2026-12-15, not decisions):**

- `metadata` is an official frontmatter field:
  - **Agent Skills specification** (documented): "a map from string keys to string values", for "additional properties not defined by the Agent Skills spec", with key names "reasonably unique".
  - **Claude Code** (documented): "Free-form YAML map for your own key-value data … Claude Code doesn't act on its contents". `claude plugin validate` passes a Hive skill that has it (observed). An unknown top-level key is also ignored by Claude Code, but claude.ai uploads and skill packaging refuse one (documented), so `metadata` is the safe place.
  - **Codex** reads `metadata` for its own `short-description` and ignores other keys (observed, source 0.177.1). Its documentation does not mention the field.
- **The model sees frontmatter in Codex but not in Claude Code.** Codex hands the model the whole `SKILL.md`, frontmatter included (observed, source). Claude Code hands over the body without it (observed in a recorded Hive session). The lead sentence therefore stays the model's only statement of the role in Claude Code. Metadata would be a second runtime statement of the lead. Making it the only one would need generation or a change to how the role is assigned. The persona definitions do not name the activities a persona leads.
- **Main session or subagent:** `skill.prompt` does not say whether a skill was loaded in a subagent. `tool.call` for the Skill tool carries `agentId` in a subagent and none in the main conversation, and a typed `/hive:<skill>` arrives as `prompt.submit` with its `command` (documented in the API declarations of 2.1.346; not exercised).

### D79 (PRES-5). Persona identity on reviewer rows (2026-12-15)

- **Claude Code's native subagent rows for reviewers are enhanced with persona identity,** in the presentation of D76.
- **Everything native is kept:** the description, status, duration, token information and the available interactions. A description that already names the persona is not rewritten, so the name may stand twice (confirmed 2026-12-15). Reviewer lifecycle information Claude Code already shows is not duplicated.
- **Identity is added only when the association is unambiguous.** Unmatched or ambiguous rows stay entirely unchanged.
- **No presentation-specific naming instructions** or other additional responsibilities for the model.
- **Approved as design; subject to verification:** the identification mechanism and the actual rendering. A live review is needed before production integration.
  - One successful live review establishes basic feasibility, not that identification is consistently reliable.
  - It must be verified that a matching persona definition establishes the reviewer's identity, and does not merely appear as context in the prompt.
  - If the existing information proves insufficient for reliable identification, the finding comes back for discussion. Model instructions or a new mechanism are not added to compensate.
- **The rendering fallback requirement applies** (see Open requirements): the enhancement must not hide or damage native information.

**Why:** `review` already hands each reviewing agent the full text of its persona definition. The row and the start of the subagent share one id, and the row already shows its status (documented in the API declarations of 2.1.346). No recorded review run exists to confirm that the definition arrives verbatim.

### D80 (PRES-6). The native question dialog stays as it is (2026-12-15)

- **Hive's existing rule on question tools is unchanged.** It already balances natural conversation and the native question tools: a question tool may carry a question with real alternatives; its availability is no reason to ask several questions at once, to invent alternatives, or to turn a discussion into a questionnaire.
- **The presentation adds nothing to the native question dialog at this stage.** The dialog is already visually distinct, and repeating the activity or the lead there would add little.
- **Not excluded:** a later visual enhancement, if a meaningful use case emerges and reliable information is available (D75).
- **Investigated separately:** what happens when the dialog is dismissed or left unanswered. The uncertainty exists whether or not a presentation module is built. Its findings are recorded apart from this record. It is not a prerequisite for the presentation's implementation.

**Why:** the tools fit Hive's principles only for questions with real alternatives, and the existing rule already limits them to those. Codex offers its question tool only in Plan mode unless a feature flag is set (observed, source 0.177.1). The dialog does not say who asks, and labelling the lead there would add what D31 deliberately leaves out.

### D81 (PRES-7). Verification before and during implementation (2026-12-15)

- **Before the corresponding production implementation:** the rendering fallback and the palette are investigated.
- **Capabilities stay independently assessable.** A limitation that prevents reliable conversation rendering does not by itself prevent the activity band, reviewer rows or another independently viable enhancement.
- **Fallback: the failure modes are distinguished.** Each needs its own result; resolving the previously observed failure does not prove that the others are covered:
  - an exception thrown by the module itself;
  - a rejected or interrupted call into the native rendering engine;
  - a rendering tree rejected by the host after the hook returns;
  - failures specific to one surface.
- **The requirement is preservation** of conversational content and native information, not merely the absence of exceptions or error messages.
- **Host rejection outside the module's control:** if no reliable fallback exists for it, the limitation comes back for discussion before the affected capability proceeds.
- **The remaining verification items are acceptance criteria of the capability they concern:** lifecycle events, the lead metadata, reviewer identification, streaming, the VS Code extension and the desktop app.
  - An enhancement is not enabled in a host or environment where its required behaviour has not been sufficiently established.
  - Wherever an enhancement cannot be applied reliably, the native presentation is preserved.
  - Results distinguish actual observations, documented guarantees, test-kit validation and remaining assumptions.

### D82 (PRES-8). Conversation rendering draws whole replies; palette preference (2026-12-15)

- **A reply with rendered persona contributions is drawn wholly by the module,** with no altered text handed to Claude Code. Losing Claude Code's native bullet on such replies is accepted in exchange for preserving conversational content.
- **The native bullet is not imitated,** and no complexity is added to reproduce that detail.
- **Native rendering stays in charge of:**
  - replies without applicable persona contributions;
  - blocks Claude Code marks as summaries.
- **The rest of the reply is not degraded.** Existing Markdown formatting and content stay intact, including lists, tables, code blocks, headings, links and the other supported elements.
- **Basis:** the fallback experiments are sufficient to proceed. The surface-specific acceptance checks of D81 still apply.
- **Palette:** the colour-blindness-optimised set is preferred, provided it keeps good contrast and a visually coherent identity. Exact assignments are settled during implementation planning. No theme system or extra configuration for this.
- **The question-dialog findings** (selection vs. submission, and Claude Code's instruction to proceed after an unattended timeout) are kept as a separate reliability concern, in [14-question-dialog](../research/14-question-dialog/README.md). They are not investigated further, and Hive's questioning rules are not changed as part of the presentation work.

**Why:** every tested failure mode preserved the content when nothing altered was handed to the engine. Content was lost only when the module handed the engine a shortened text to keep the bullet (findings below).

### D83 (PRES-9). Reviewer rows follow Claude Code's lifecycle (2026-12-15)

- **The enhancement adds persona identity to native reviewer rows that exist.** It manages no reviewer state of its own.
- **A row Claude Code removes is gone.** Hive neither retains nor recreates it.

**Why:** the terminal removes a subagent's row the moment it finishes (observed, 2.1.347). Keeping it would need the lifecycle information D79 leaves to Claude Code.

### D84 (PRES-10). Preservation comes before enhancement (2026-12-15)

- **Content, structure and Markdown formatting take precedence over the visual enhancement.** A contribution may stay in native rendering where setting it apart would compromise them. Where safe rendering cannot be established, the native presentation is the correct fallback.
- **This is a general rule,** not a list of Markdown cases.
- **It does not justify unnecessarily restrictive rendering** or avoidable limitations of the implementation. A fallback therefore needs a reason that was established, and is as narrow as that reason.

**Why:** the first implementation left three cases native. Compared with Claude Code's own drawing, none needed it to that extent (observed; see D89).

### D85 (PRES-11). Consecutive contributions are separated (2026-12-15)

- **A small, consistent vertical space stands between two contributions that follow each other,** so that they are recognizable as independent asides. It is one empty line, the smallest the terminal can draw and the same as between any other two parts of a reply.

**Why:** without it the bars of two personas touch and the contributions look connected (observed by the owner in Claude Desktop and VS Code; the same in the terminal).

### D86 (PRES-12). The role is shown wherever there is room (2026-12-15)

- **The role is an important part of a persona's identity** and stays visible whenever there is enough space. It is left out only where the transcript is narrower than 30 columns, the name never.

**Why:** the prototype's limit of 60 columns hid the role in an ordinary VS Code panel (observed by the owner). The longest line, `10. ▌ Priya Product Owner`, needs fewer than 30.

### D87 (PRES-13). How the presentation module is built (2026-12-15)

Decided in the change `add-activity-band` and kept here because later work builds on it. What was found about Claude Code is in [claude-code-presentation.md](../research/findings/claude-code-presentation.md).

- **The module lives in `plugin/claude-code/`,** named only in Claude Code's manifest. There is never a `plugin/hooks/`: Codex loads `hooks/hooks.json` by default and would pick the module up. A distribution test refuses it.
- **One entry module, one file per capability.** Claude Code accepts one hooks module per plugin. `register.tsx` registers each capability with one line, so that each can be left out by itself (D81).
- **Each capability holds its own list of surfaces** on which it was seen to work. Everywhere else Claude Code draws.
- **Every led skill names its lead as `hive-lead: <Name>` under `metadata`,** beside the unchanged lead sentence (D78). A skill without a lead has no such key. A test in `tests/instructions` keeps the two together.
- **Names and roles are read from the persona definitions at run time.** The module holds only the colours, so that there is no second definition of a persona.

  | Persona | Colour |
  | --- | --- |
  | Priya | `#b84ccf` |
  | Cora | `#cb592f` |
  | Anders | `#516efd` |
  | Diego | `#3a849a` |
  | Tilda | `#cb517e` |

  A persona without a colour gets the theme key `inactive`, the neutral one with enough contrast in both themes. A new persona needs a value that reaches at least 3:1 on light and dark backgrounds and stays apart from the others for people with red-green blindness.
- **An activity counts as invoked** when the Skill tool succeeded in the main session or the user typed the command. Loading a skill's text (`skill.prompt`) does not count, because it does not say where it happens.
- **The module's tests are not distributed and do not run in CI.** They depend on the installed Claude Code, which updates itself. `/release` therefore runs them and stops when they were skipped ([releasing.md](../releasing.md)).

### D88 (PRES-14). Where each enhancement is shown (2026-12-15)

| | Terminal | Desktop app | VS Code extension |
| --- | --- | --- | --- |
| Activity band | Yes | Yes | Yes |
| Persona contributions | Yes | Yes | Yes |
| Persona on a reviewer's row | Yes | **No** | Yes, in focus view |

- **The desktop app does not name reviewers.** This is an accepted limitation. Its session rail has a card that asks plugins for the row, and its engine answers with Hive's, but the identity was not conclusively seen on the screen (D81). Everything native stays as it is.
- **It can be taken up again** when there is a reason. What has to be shown is one look at the rail with the identity in the row. The change itself is one entry in the list of surfaces in `reviewers.tsx`.
- **In VS Code's ordinary view no row exists** that could name a reviewer, only in focus view.

### D89 (PRES-15). How contributions are drawn (2026-12-15)

Decided in the change `add-conversation-rendering` and kept here because later work builds on it. The code is in `reply.ts` (dividing a reply) and `conversation.tsx` (drawing).

- **A reply is read as Markdown blocks,** not split at empty lines, which would cut code blocks and list items. An attribution counts only at the start of a paragraph, a quote or a list item, never in code, and only with its colon: 13 paragraphs of the recorded replies open with a sentence about a persona.
- **The parts put back together are the reply, character for character.** A test holds this for invented replies in the forms the recorded ones had and for more than 1,500 composed ones. Whoever changes the dividing keeps it.
- **The module draws the whole reply or none of it** (D82) and never hands Claude Code a changed text.
- **What dividing would change is restored:** items after a division keep the number they would have had, an attributed item keeps its number beside the aside, and what follows a contribution inside an item keeps its indentation. In the desktop app and VS Code, which resolve reference links, each part is given the targets its links name.
- **One list item stays as written** where an aside would damage it: a numbered list in it would be separated from it and show other markers, the contribution stands inside a quote with more text after it, or the item's first line is itself a quote or another item.
- **The bar is a filled column, one cell wide.** A border brings empty rows of its own.

### D90 (PRES-16). How a reviewer is identified (2026-12-15)

Decided in the change `add-reviewer-identity` and kept here because `review` and the persona definitions bear on it. The code is in `reviewers.tsx`.

- **The prompt identifies the reviewer.** `review` already hands each reviewer the full text of its persona definition. When a subagent starts, its prompt is compared with the definitions: it must hold one of them word for word, and the heading with the role line of no other. White space at line ends does not count.
- **Strict on purpose.** A heading and a role line alone would also match an altered or shortened definition. If `review` ever paraphrases a definition or sends only a part, the row simply stays native.
- **Only who a subagent works as is stored,** never what it is doing. The row is drawn when Claude Code asks for it, as bar and name followed by Claude Code's own row, unchanged (D79, D83).
- **The name is given the theme's text colour explicitly,** because Claude Code dims a row that is not selected.

**Basis:** one live review with Tilda and Cora, terminal, Opus 5.5. Each prompt held its own definition word for word and no other, and the findings were written from each perspective. One run shows that it works, not that it always does.

## Open requirements

### Rendering must never lose conversational content

A visual enhancement must not cause conversational content to disappear, and must not hide or damage native information such as reviewer rows (D79). Observed in the prototype: when the rendering module returned a tree that Claude Code refused, the reply's text was not drawn at all, and the error notice was stored in the session and reappeared on every resume. Claude Code documents that a hook that throws is skipped and the engine draws its own; the observed case is a tree refused after the hook completed. **Met by D82 and D89:** nothing altered is handed to Claude Code, so a failure shows the whole reply as it would be without Hive.

**Findings (2026-12-15, not decisions; evidence in `13-visual-presentation/2-design-questions/fallback/`):**

- In every tested failure mode the engine falls back to what the hook had handed it (documented and observed):
  - a module exception before any call into the engine;
  - an invalid call into the engine, which throws inside the hook;
  - a tree refused after the hook returned;
  - a late exception.
- **Content was lost only when the module had handed the engine an altered text.** The prototype handed over the reply's leading text to keep the engine's bullet.
- **With no hand-over, every passage survived every fault:** the module either leaves a reply to the engine or draws it wholly itself. The test kit validated that tree on all four surfaces and caught a refused tree on all four.
- **The cost:** a reply the module draws has no native bullet. No prop controls the bullet.
- **Not covered:**
  - a tree that fails while a surface paints it (documented: the engine draws its own from the props handed down);
  - painting in the VS Code extension and the desktop app (both were looked at later without a fault, D88).
- Summary blocks (`isSummary`) lose their native mark if a module draws them.

### Outstanding before a release

None of these is covered by the checks of the three changes. They stay open until they were carried out:

- **Installation.** The module was only ever loaded with `--plugin-dir`. The plugin's layout and manifest changed, so Tier 2 of [distribution-verification.md](distribution-verification.md) is due before the next release.
- **Version compatibility.** Everything was observed with Claude Code 2.1.345 to 2.1.347. That the module works from 2.1.287 on, and that Hive works as before in earlier versions, is documented by Claude Code and was not tried.
- **The distribution test's file discovery.** Not about the presentation, but found while building it: [distribution-test-file-discovery](../../ideas/distribution-test-file-discovery/idea.md).
