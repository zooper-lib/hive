# Audit: rules in the five removal candidates versus the twelve skills

Read-only; nothing was modified. Doc line numbers are the document's own; skill references are `skill Lnn` in `plugin/skills/<skill>/SKILL.md`. Severity: (A) behavior would plausibly change, (B) detail or edge case, (C) rationale only.

Three gaps are rated A:
1. **Question tool** (`questioning.md` L68): no skill limits how the coding agent's question tool is used.
2. **Answer that contradicts an earlier decision** (`questioning.md` L35): `specify`, `design` and `bootstrap` correct silently instead of saying so.
3. **Leaving out Hive's own workings** (`communication.md` L54): no skill carries it.

One structural point is A-leaning: "Delegating an investigation" makes the subagent read `knowledge-discovery.md`, so trimming that document removes what the subagent was meant to get from it. Everything else is B or C.

## 1. `plugin/docs/communication.md`

**The user does not have the project in mind (L9-17)**
- L13 "Read a consequential question or result … as somebody who has seen neither the conversation nor the artifacts". Carried by `specify` L256, `design` L153, `bootstrap` L40, `migrate` L18, `improve` L69, `review` L125. Missing:
  - `explore`: only the example at L81-85 and the final decision at L121.
  - `close`: has several user decisions; only L74 "Tell the user what each one is" for lasting knowledge.
  - `fix`: L88 and hand-over step 8 put questions with no framing rule.
  - `implement`: L63 "Say what is open".
  - (B)
- L14 "Naming a requirement, a decision or a file does not tell the user what it says". Stated in no skill; `specify` and `design` show it only through their examples. Most relevant for `plan`, `implement`, `close` and `next`, whose reports point at artifacts (`next` L70 "Name the question"). (B)
- L15 "A simple question stays a simple question": no skill. (C)

**Putting a decision to the user (L19-36)**
- L21-28, what a decision needs: covered in `specify`, `design`, `bootstrap`, `migrate`, `improve`, `review`. `plan` L48 has only "what depends on it and your recommendation". `explore` and `close` have no list. (B)
- L36 "Do not attach an independent offer or decision to a question". Carried by `specify` L268, `design` L165, `plan` L189, `implement` L152, `next` L135, `review` L133-134, `improve` L69. Missing:
  - `explore`: L79 only allows small related questions together.
  - `fix`: L141, and hand-over step 6 has a decision.
  - `close`: L23 covers only the answer side, although it has four to six independent decisions.
  - `bootstrap`: L199 "Name the next step and stop there", without the no-second-offer clause.
  - `migrate`.
  - (B)

**What an answer allows (L38-40)**: only a pointer to "Answers" in `questioning.md`, with the instruction to read it before taking a reply as a decision, "also after one has finished". That safety net disappears; see section 2, "Answers".

**Recommendations (L42-46)**
- L46 "Do not invent a recommendation" for business facts or preferences. Carried by `specify` L258. Missing:
  - `design`: L155 always gives "Anders's recommendation", also for a fact question such as expected load (L147).
  - `plan`: L48 "your recommendation", unconditional.
  - `bootstrap`: its questions are almost all business facts; L28 has a recommendation only for persona differences, with no prohibition.
  - (B)

**Presentation (L48-57)**
- L54 "Leave out Hive's own workings: which documents were read, which section was updated, which tool ran". In no skill. Agents narrate process by default, most visibly in the conversational skills `specify`, `explore`, `design`, `bootstrap`. `review`, `close` and `improve` deliberately report what was recorded where, so the rule would need that carve-out ("Mention an artifact when the user needs it"). (A, mild)
- L51 "Follow the user in technical depth". Only `design` L157. Missing in `plan`, `implement`, `fix`, `bootstrap`, `improve`; the document's intro (L3) says it applies to "technical ones included". (B)
- L50 "Begin with the main point": only `next` L133. (B)
- L52 (choose the form; depend on no display feature) and L53 (refer to a file so the user can open it): in no skill. (B)
- L57 "During longer work, say briefly what is being done and what was found that changes the course": in no skill; relevant for `implement`, `bootstrap`, `migrate`, `fix`. (B)
- L55 (never leave out a failure, uncertainty or thing not done): covered, except that `plan` L175-177 has no "what remains uncertain". (B)

**Opening an activity (L59-67)**: fully covered. The row on interrupted work is reached through the skills' own "read the log" steps.

**Completing an activity (L69-79)**
- L75 delegated decisions "as such and with their reasons". Carried by `specify` L296, `design` L216, `implement` L140. Missing in `explore` (L98 allows delegating the choice, L121 does not report it) and `bootstrap` L187-190. (B)
- L79 "The summary asks for no approval. A decision within a valid delegation took effect when it was made." Only `migrate` L204 and `bootstrap` L116 say something similar. `specify`, `design` and `plan` could end with a request for sign-off. (B)

**Recommending what comes next (L81-86)**
- L84 "the skill and the change" so that it works in a new session. Carried by `specify`, `design`, `plan`, `implement`, `explore`, `next`. `bootstrap` L190, `fix` L137-139, `close` L179, `review` L167, `migrate` L204 name only the skill. (B)
- L85 "Say whether an unfinished activity is resumed or another one begins": only `next` L131. (B)
- L86: covered everywhere.

## 2. `plugin/docs/questioning.md`

**Investigate before asking (L9-14)**: covered. L13 (present contradicting authoritative sources) is carried per case in `specify` L99, `design` L49/L96, `bootstrap` L117, `fix` L66, `implement` L31/L109, `improve` L54. `explore` L60 covers only idea versus established rule. (B)

**The discussion follows the answers; What an answer changes (L16-41)**
- L35 answer "Contradicts an earlier decision … Say so, with what both say … neither overwritten silently nor left standing". Not carried:
  - `design` L181 says "look at what the decision changes in the ones already made, and correct them in the same pass", which is a silent correction.
  - `specify` L272 "written down … in every place that rests on it".
  - `bootstrap` L40 "bring every place up to date".
  - (A for `specify` and `design`; B for `bootstrap` and `explore`)
- L36 "Changes the scope, or needs another change: a decision of its own". `specify/SKILL.md` has no such sentence. The rule stands in `specify/references/ideas.md` L14-22 ("The scope is never widened silently"), but `SKILL.md` L75 sends the agent there only for a partial idea or an exploration log, not when the change needs something outside its scope. Priya's definition (L15) only worries about scope growth. (B)
- L29 "Put the agreed rule into ordinary situations": covered in `specify` L272 ("walk again") and `design` step 4. `explore` has nothing comparable. (B)
- L53 "Before asking a recorded question, check whether it still matters now, and whether … already settles it". `specify` L252 and `design` L149 say only that recorded questions are worked on again; only `explore` L54 has the check. (B)

**The underlying decision first (L43-45)**: covered.

**One question at a time (L47-58)**
- Carried by `specify`, `design`, `explore`, `plan`, `bootstrap`, `migrate`, `improve`, `review`. `close` has no rule on how its decisions are put (L23 is about answers only). `fix` has none. (B)
- L56 "Follow the pace and depth the user prefers": only `explore` L47. (B)

**The form of a question (L60-68)**
- L68 question tool: "That it is available is no reason to ask several questions at once, to invent alternatives, or to turn an open discussion into a questionnaire". In no skill. The tool's fixed-options form works against the prose questions that `specify` L256-266, `design` L153-163 and `explore` L79 describe. (A for `specify`, `design`, `explore`, `bootstrap`; B for `close`, `improve`, `migrate`, `review`, `plan`)
- L62-66 keep fact, assumption, recommendation and user's decision apart "and say which is which": only `explore` L39. `specify` and `design` do it through structure, not as a rule. (B)
- L67 "leave room for another answer" / ask openly about needs: only `explore` L79. `specify` L257 and `design` L154 present "the alternatives that are left". (B)

**How deep to go (L70-90)**: mostly covered through `design` L124, `explore` L47/L121, Tilda's definition L19/L27 and Priya's L26. Not stated: "widen the scope of the activity through the questions asked" (L87) and "ask questions to appear thorough" (L88) for `specify`, whose L58 pushes only towards thoroughness. (B)

**Working with an answer (L92-101)**
- L97 "Where a word can be read in ways that lead to different results, ask which is meant": `specify` L123 covers only ambiguous short answers. (B)
- L99 "Change your own recommendation when the answer gives cause, and say that you do": only between personas ("whoever is convinced says what convinced them"). (B)
- L100 attack or defend a proposal on request: no skill. (B)
- L101 "No praise, no empty agreement, no repeating": only `explore` L97, partially. (B)

**Answers (L103-117)**
- L107 silence, skipped or ambiguous reply: carried everywhere except `implement` and `fix`, which have no sentence on it. `fix` has user decisions at L88 and hand-over step 6. (B)
- L110 "it establishes only what it clearly answers. Ask about the rest". Carried by `specify` L123, `plan` L48, `improve` L20, `close` L23, `review` L20/L134. Missing in `design`, `explore`, `bootstrap`, `migrate` (they have only the silence sentence), `implement`, `fix`. (B)
- L111 "In reply to information, a result or a summary it acknowledges, and decides nothing": in no skill. The main consequence is caught by "Without that word, start nothing" in all skills. (B)
- L105 rules hold "also after an activity has finished": only `plan` L48. (B)
- L113 delegation is recorded like any other decision: `explore` L98 allows delegation without it. (B)
- L115 and L117: covered.

**Established, still to be decided, assumed (L119-149)**
- L133 "A preference the user has not settled on is recorded as a preference": `explore` L39 is close; `specify` has nothing. (B)
- L134 an activity that finds an established constraint cannot be met "records that as an open question in the artifact that holds the constraint". Carried by `design` L57. Missing in `plan` and `implement`: their routing tables (`plan` L41-44, `implement` L29-33) have no row for a constraint in `idea.md` `Scope` that proves unmeetable. Also missing in `specify` L54 and `explore` L41. (B)
- L148 a hypothesis that matters beyond the change is marked as lasting: `specify` L275 and `design` L184 record it without a "holds beyond the change" remark. `close` L70 relies on that remark to detect it, though L68 does list the kind. (B)
- L149 "When later evidence contradicts it, the decision that rests on it is open again": only `implement` L32, for technical decisions. A behavioral decision resting on a refuted hypothesis has no row in `implement` or `specify`. (B)
- Rest (L121-131, L135, L143-147): covered.

**Keep the artifact current (L151-154)**: covered.

## 3. `plugin/docs/verification.md`

- **A claim needs evidence (L7-20)**: covered. The table row "build succeeds, not a clean linter run" is in no skill. (C)
- **Obtaining evidence (L22-27)**: covered, except that `close` L105 says "the check passes now: run it" without "completely, and read the result". (B)
- **Checks that did not succeed (L29-33)**: covered. The reviewer instructions in `review` (L99-111) do not say that a check that could not be run is reported as not run; L111 only has "what you did not look at". (B)
- **Choosing the method (L35-41)**: L40 (a fail-before/pass-after test is not required for everything; measurement, inspection, comparison) is not in `plan` L137, which writes the `Verify:` lines. (B)
- **Evidence obtained earlier (L43-48)**: covered. L48 "Say which evidence was obtained in the current activity and which was recorded earlier" is missing in `close`'s report (L175), though `close` both reruns checks and relies on recorded ones. (B)
- **Reporting (L50-54)**: covered, except that `close` L175 does not say what was and was not verified. (B)

## 4. `plugin/docs/personas.md`

- **Loading (L7-11)**: covered for the personas each skill names. When the user asks for a persona the skill does not link, there is no path and no "read it then": Cora in `design` and `fix`; Priya and Cora in `plan` and `implement`; everyone but Priya in `migrate`. (B)
- **A perspective is a starting angle (L13-20)**: L20 "What a persona knows about the project comes from the project and its artifacts, not from other projects" is in no skill and no persona definition. L15-17 are only implied. (B/C)
- **Three ways of working (L22-28)** and **Leading (L30-35)**: covered.
- **Taking part (L37-43)**: covered.
- **When judgments differ (L45-56)**
  - `fix` L25: nothing on a difference between Diego and Tilda. (B)
  - `plan` L32: no "check the facts first". (B)
  - `improve` L16: nothing. (B)
  - `design` L34 and `explore` L33 lack L54 "What established knowledge or a valid delegation already settles is not put to the user"; `specify` L32 has it. (B)
- **Attribution (L58-62)**: `Name (Role)` is covered. L61 (the lead is introduced by name and role where useful) is not carried: the skills say "nobody is introduced". That looks deliberate, but the user is never told who leads. (C)
- **What the user can always do (L64-69)**: `plan` L33, `fix` L25 and `bootstrap` L28 lack "ask for a broader discussion"; `migrate` has nothing. (B)
- **Independent review (L71-80)**: fully covered by `review` L12-14, L79-90, L113-116.

## 5. `plugin/docs/knowledge-discovery.md`

**Intro (L5)**: covered where relevant.

**Finding what is relevant (L7-14)**
- L11 pending changes "that touch the same capabilities". `specify` L88 and `fix` L64 have it; `design` L82, `plan` L73 and `implement` L66 look only at `Depends on` changes. (B; conflicts are `specify`'s job)
- L9 start with the agent instructions: `migrate` L18 says only "other authoritative knowledge of the project". (B)

**Weighing what is found (L38-44)**
- L41 and L42: covered in `design` L47, `plan` L46, `bootstrap` L34-39, `fix` L63, Priya's definition L28. `implement` L14/L77 follows conventions and patterns without the weighting. (B)
- L43 "A convention is never invented and then treated as the project's own": in no skill. `design` L94 and `plan` L41 come close through "point to what settles it … or say there is none". (B)

**When knowledge is missing (L46-52)**: covered.

**Referring to sources (L54-58)**: L56 covered. L57-58 (references are not tracked; a missing reference proves nothing) is in no skill; it matters slightly for `review`. (C)

**Lasting knowledge (L60-82)**: covered by `close` L62-79, `design` L183, `explore` L41, `improve` L114.
- L73 "right away when the user wants that": `specify` L54 only says "say so there". (B)
- Outside the audit's scope, and not caused by the removal: `explore` L134 deletes a discarded idea folder that may hold constraints recorded as reaching "beyond this idea" (L41). Neither the old document nor any skill carries them over.

**Problems with the knowledge itself (L84-90)**: covered. `explore` has no "tell the user and record under `Findings`" step (L114 only defines the section). `plan` L94 records the finding but lacks "not repaired here". (B)

**Does "Delegating an investigation" (L16-37) depend on the other sections?** It has no links or anchors into them, but three dependencies:
1. L24 "which documents have to be read first … This document is one of them". The subagent is told to read `knowledge-discovery.md` in full. Today that gives it "Finding what is relevant" (where to start) and "Weighing what is found" (authority versus evidence). After trimming, it would read only a section addressed to the delegating agent. Either drop the sentence or keep the subagent-facing rules. (A-leaning)
2. The report categories at L29-31 ("what was observed", "what is established as a requirement or constraint, and by what", "where sources contradict") and L35 "no more authority than its source" rest on "Weighing what is found" (L40-43).
3. L35 "What was found goes where any discovery goes" points loosely at the removed "Problems with the knowledge itself" and "Lasting knowledge". The skills carry those destinations themselves (`specify` L99, `design` L96/L183), so only the phrase dangles.

The title and intro (L1-5) would also need rewriting. L37 is fine.

**Other skills using read-only subagents**: `grep -i subagent` over the skills finds only `specify` L91 and `design` L92 (both link the section) and `implement` L41/L114, which hands a task to a writing subagent with its own briefing. `review` briefs its reviewer agents completely (L83-111). `improve` L61/L71 uses a "fresh agent context" as a test, not an investigation. No skill tells the agent to use read-only subagents without the briefing rules. `bootstrap`, `migrate`, `fix` and `explore` do large investigations and never mention subagents, so an agent that delegates there on its own has no briefing rules. (B)

## 6. References that would break

**`plugin/docs/session-log.md`**
- L5 → `artifacts.md`: "The artifacts stay the only authority".
- L35 → `questioning.md`: the definition of an accepted hypothesis.
- L62 → `communication.md`, "Opening an activity": step 3 of Resuming, how to tell the user where things stand.

**`plugin/docs/debugging.md`**
- L5 → `verification.md`: "How a correction is shown to work". Only `implement` L104 reads `debugging.md`, and it carries the evidence rules itself (L39-43).

**`plugin/docs/specification-format.md`** (no reference to the five; four to `artifacts.md`)
- L10: where an unresolved behavioral question belongs.
- L197: how dependencies between changes are declared.
- L213: "When an artifact changes after work was built on it", how `related` output is used.
- L214: "Progress is read from the artifacts", for `status`.

**Also relevant**
- `plugin/skills/specify/references/reopened.md` L25 links `artifacts.md` for the method on other pending changes; this is a live dependency from a skill.
- `plugin/scripts/hive.py` L12 references only `specification-format.md`.
- `plugin/docs/personas/*.md` contain no links.
- Inside `knowledge-discovery.md`, the links to `questioning.md` (L64) and `artifacts.md` (L71) sit in sections that would be removed.

## 7. `session-log.md` versus what the skills now say about the log

Consistent: when a log exists at all (L3, L23, L43, L68), the naming (L13-14), "missing log shows nothing" (`next` L78), reviewers never receive a log (`review` L34), `close` L47, the `fix` hand-over (L79).

Contradictions or tensions:
- **Timing.** L44 "It is written as the conversation goes, not at the end" versus the skills' "only when a substantial … is interrupted" (`specify` L315, `design` L235, `plan` L195, `explore` L142), which describes creating it at the interruption.
- **Who reads a log.** L18 "A skill reads, writes and deletes only the log of its own activity", with exploration hand-over as the one exception. But `close` L105 compares "a session log that is still there" with the specifications, and `next` L131 reads where a log says to resume. L98 exempts closing only for writing and deleting.
- **Log needed to check the work.** L39 "The log must never be needed to understand or check the resulting work" versus `close` L105 treating a remaining log as a possible holder of agreed behavior. (Tension only.)
- **Partial take-up of an idea.** L92-96: the exploration log stays in `ideas/` and gets an appended entry. `specify/references/ideas.md` L26-29 knows only "Delete the exploration log" and has no partial case.
- **Hand-over step 2.** L89 moves working context into `hive-specify.log.md`; `ideas.md` L28-29 has no such step.
- **Scope of the pointer.** The skills point to `session-log.md` only for "how it is written". "Resuming" (L58-63) and "Ending" (L72-80) are reached only if the agent opens it; the skills carry their own read and delete instructions, so nothing is lost.
- **Review's log.** L34 "Decisions and open questions … never only into the log" versus `review` L171 keeping unsettled findings only in `hive-review.log.md`. Defensible, since they are not yet decisions, but it sits oddly beside L22-30.
