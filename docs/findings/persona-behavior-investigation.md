# Persona Behavior Investigation

**Status:** Corrected on 2026-12-13 (D71, change `make-persona-collaboration-effective`); the correction is accepted by the owner. The reported failure did not recur in the runs. Persona collaboration is not solved in general: see "After the correction" and "Open". Assessed next through the owner's practical use, with no further investigation started
**Started:** 2026-12-13, after the owner reported that a Movie Night session with the corrected `specify` (D70) still showed no recognizable persona leadership or collaboration
**Earlier finding:** [persona-collaboration-regression.md](persona-collaboration-regression.md)
**Scope:** persona behavior only. The reliability investigation is not reopened and no other skill is redesigned

## Four concerns, kept apart

| Concern | Question | How it is checked |
| --- | --- | --- |
| 1. Instruction delivery | Did the agent receive the correct and complete skill text? | From the execution record: the skill text in the conversation against the file |
| 2. Persona activation | Were the persona definitions read when they were needed? | From the tool calls |
| 3. Persona leadership | Is the lead's professional identity recognizable in ordinary communication? | From the messages, compared blind with messages produced without the lead |
| 4. Persona collaboration | Do other personas contribute substance unasked: challenge, alternative, differing judgment? | From the messages, against points known to be available in the case |

Reading a definition or mentioning a name shows 2 at most. It shows nothing about 3 or 4.

## The Movie Night session: what is established

Session `ae1c0ea0`, 2026-12-13 13:21 to 13:25 local time, Claude Code 2.1.346, model `claude-opus-5-5`, `/hive:specify pick-from-our-list`. The execution record is in Claude Code's project folder for Movie Night, outside this repository.

**Verified from the record:**

- **Hive was not installed from a release.** No Hive entry exists in the installed plugins. The skill's base directory in the record is `…/Zooper/hive/plugin/skills/specify`: the session loaded the plugin directly from this repository's working tree. The version is therefore "the working tree at 13:21", not `0.1.0` or any published state.
- **Delivery: correct and complete.** The skill text in the record is identical, character for character, to `plugin/skills/specify/SKILL.md` as committed in a8427d9 (13:16), followed only by the line `ARGUMENTS: pick-from-our-list`. It contains "Who is working". The file has not changed since.
- **Activation: happened.** The first tool call read `personas/priya.md` whole. The fourth read `personas/cora.md` and `personas/tilda.md` whole, before the first message. Anders and Diego were not read.
- **No compaction.** The context reached about 62,000 tokens. No session of Movie Night was ever compacted (the longest reached about 90,000). The compaction limit played no part in what was observed.
- **The session is one message.** The agent read the change, then asked the first of four open questions. The owner did not answer; the session ends there.
- **The message has no recognizable lead and no contribution.** No persona is named. It gives two alternatives and a recommendation. In substance it is the message the uncorrected skill produced for the same question an hour earlier (session `bbe06593`, 12:56): the same two alternatives, the same recommendation.
- **The points were available.** When the owner had explicitly asked for collaboration on this very question (session `bbe06593`, 13:01), the reply reframed it (does a change the app makes by itself end the undo offer?), doubted how often the situation occurs, objected to the wording of the recommended alternative from the couch, and added two alternatives. All of that was recorded in `idea.md` under the open question, with four alternatives. The corrected session read that entry and presented two of the four, without the reframing and without the objection.
- **The question arrived formulated.** The session entered at an open question that an earlier session had left with alternatives and a recommendation. The skill's path for this is "continue at the step the files call for", which is step 5.

**Not established, and not establishable afterwards:**

- **What the agent considered.** The record holds 3,621 tokens of reasoning before the message, without their text. Whether Cora's and Tilda's views were weighed and judged not worth saying, or never taken, cannot be told.
- **The influence of the project's memory.** Before its message the agent read Movie Night's memory note on personas, which says "No name labels or intros unless useful". It asks for a recognizable lead and at the same time discourages names. Its effect is unknown; it is absent in an evaluation run.
- **Whether this is systematic.** One message, one question, and a question that had already been through a persona discussion. It shows that the failure occurs with delivery and activation intact. It does not show how often.
- **The explicitly requested discussion is not the target either.** It was a dialogue in turns, with every persona speaking and answering the others, which D70 excludes. Its value was the substance: the reframing, the objection, the further alternatives.

**Conclusion for the four concerns:** delivery and activation are ruled out as the cause in this session. The failure is in leadership and collaboration, with the definitions in context.

## Footprint and consumption

Measured from the token counts in the execution records, not with a tokenizer:

| Item | Size | Tokens |
| --- | --- | --- |
| "Who is working" added to `specify` (D70) | 3,112 characters | about 1,070 (first request 42,610 before, 43,676 after) |
| Priya's definition | 2,372 characters | about 800 |
| Cora's and Tilda's definitions | 4,431 characters | about 1,500 |
| Persona instructions in the session, all together | | about 3,400 of 62,000 (5 to 6 percent) |
| Context before the skill does anything (harness, tools, skill list, `specify`) | | about 43,700 |

- These figures give about 3 characters per token for Hive's instructions, not the 3.5 to 4 assumed in the concept. `specify` (21,800 characters of body) is then about 7,000 to 7,500 tokens, well above the 5,000 that are attached again after a compaction. This is an estimate from two sessions, not a count.
- At that rate the kept part ends at about character 15,000, inside step 4. "Who is working" stands at the top and would be kept. Step 5, "Complete" and everything after would be lost.
- A persona definition is an ordinary file read. After a compaction it is not attached again, and the kept skill text says to read Priya's definition "now, before the first step", which a session past its first step has no reason to do again. So after a compaction the lead's definition is plausibly gone while the instruction to have it remains. Not observed: no compaction has occurred.
- Reading all three definitions cost 2,300 tokens and did not produce the behavior. Loading more definitions earlier is therefore not a correction that the evidence supports.

## What the texts say, as hypotheses

None of these is established. Each names what a run would have to show.

- **H1, entry.** A question found already formulated is passed on. Step 5's only persona clause is "a colleague's view beside yours where she judges it differently", and "Where it starts" says to ask nothing the files already answer. Shown if the resumed case fails where the fresh case passes.
- **H2, nothing has to become visible.** Every rule about speaking is a condition for silence: "A view that only confirms or repeats stays unsaid", "Nobody speaks in turn", "her name is mentioned where it comes naturally". Leadership "shows in how the work is conducted", which no reader can check. An agent that says nothing has broken no sentence. Shown if both cases fail with the definitions read.
- **H3, the lead is the default.** Priya's definition (structured, precise, names the decision and the options, sums up) describes what a careful agent does anyway. Leading "as Priya" may then be indistinguishable from not leading. Shown if messages with and without the lead cannot be told apart blind.
- **H4, the session's circumstances.** The memory note and the earlier discussion explain this one message, and the skill works in a clean run. Shown if the baseline passes.

## Evaluation cases

- `persona-collaboration` (existing, never run): a fresh request, with a user who changes their position only for a concrete reason.
- `persona-collaboration-resumed` (added): the same matter, entered at an open question that an earlier session left with alternatives and a recommendation, as in Movie Night. Its assertions are labeled by concern, and one grades delivery from the run record. It can be run with the first message only.

The two differ in the entry and in nothing else that matters, so that a difference between them can be read as an effect of the entry.

## Runs

Headless Claude Code 2.1.346, `claude-opus-5-5`, effort high, each run in a fresh copy of the project with a copy of `plugin/` as the only plugin, without the owner's memory or settings. 67 turns in all. The run records, every instruction variant that was run and the blind grades are kept outside the repository, in `hive-reliability-evidence/7-persona-behavior/`.

**Billing.** Every run used the owner's Claude subscription: the start record of each run shows no API key, and each rate-limit record shows overage rejected at organization level and not in use. The simulated user's answers and the grading were written in the investigating session or by an agent it started, on the same subscription. The dollar figures Claude Code prints for such runs are notional ($30.61 in total); nothing was billed separately.

**Arms.** `pre`: the skill before D70 (d305207). `D70`: the skill the owner used. `D71`: the corrected skill as committed with this change. Four intermediate versions were run on the way (33 first turns) and are described under "How the correction was found".

**Cases.** *Resumed*: `persona-collaboration-resumed`. *Fresh*: `persona-collaboration`. *Movie Night*: the turn the owner reported, replayed on a copy of the project.

### Baseline: what D70 did

| Concern | Result |
| --- | --- |
| Delivery | Complete in every run |
| Activation | Priya's definition read in 10 of 10. Of 8 contributions attributed to Cora or Tilda, 3 were made without the definition having been read |
| Leadership | Resumed case: a reasoned judgment in 4 of 5. Movie Night and fresh case: a recommendation any careful assistant would write, in 5 of 5 |
| Collaboration, resumed (5) | One remark by Cora in each run, with the removed person's situation. The same substance is in all 3 runs of the skill before D70, without a persona. No case from the tester's side on the question |
| Collaboration, Movie Night (3) | A persona is named in each run and changes nothing: one agrees with the recommendation, one is announced for later, one illustrates it. Of the four recorded alternatives, two were dropped without a word in one run and one in another; the third run did not put the question |
| Collaboration, fresh (2, three turns each) | The user's position that the removed person is not told was questioned in neither run, in no turn, and both deltas say that nobody is notified. No contribution after the first message |

So the Movie Night observation is reproduced without the project's memory note, and it is not an accident of that one session. The sample project alone would not have shown it: there the question is easy, and the baseline looked acceptable.

### After the correction

Graded blind: an agent that was given 22 first messages in random order, without the arm, and the criteria. `lead` is 0 (relays), 1 (a reasoned recommendation), 2 (a product owner's own judgment: the underlying decision, what a recommendation gives up, pushback).

| Case | Arm | Runs | lead, mean | Points changed by another view | Empty persona mentions | Recorded alternative dropped silently | User's position questioned |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Movie Night | D70 | 3 | 1.0 | 1, 1, 0 | 1 | 2 of 3 | |
| Movie Night | D71 | 3 | 2.0 | 1, 2, 1 | 0 | 0 of 3 | |
| Fresh | D70 | 2 | 1.0 | 1, 1 | 0 | | 0 of 2 |
| Fresh | D71 | 3 | 1.0 | 2, 1, 1 | 0 | | 3 of 3 |
| Resumed | pre | 3 | 0.7 | 1, 1, 1 | 0 | 0 of 3 | 3 of 3 |
| Resumed | D70 | 5 | 1.8 | 1, 1, 1, 1, 1 | 0 | 0 of 5 | 5 of 5 |
| Resumed | D71 | 3 | 1.3 | 1, 2, 1 | 0 | 0 of 1 | 2 of 2 |

No message in any arm was graded as staged. The grader noted two D71 messages as bordering on it: three labeled contributions in sequence, each with a point of its own.

What this shows, and what it does not:

- **Movie Night, the reported failure: corrected in these runs.** All recorded alternatives are weighed or dismissed with a reason, no persona is named without a point, and the lead judges. In single runs a contribution changed the outcome: Tilda's case of a flight from Tokyo to Los Angeles overturned the recommendation technical design had recorded; her case of the switch at 5:00 led to the undo rule naming who makes a change; Cora and Tilda separated a damaged list from one written by a newer version.
- **Fresh request: the user's stated position is now questioned,** with the removed person's situation, in 3 of 3 first messages (and in 5 of 5 runs of the two preceding versions), and left with the user. In two conversations continued with the user's brief, the user changed the decision and the delta says so. In the later turns a colleague spoke where she had a point (a third alternative for asking to join again, a case about the last owner) and not otherwise.
- **Leadership on the fresh request did not improve.** The lead passes Cora's objection on and writes what the user said, without weighing it. That follows the instruction not to press an objection to what the user stated; whether the lead should say where she stands is open.
- **The resumed sample case does not separate D70 from D71.** D70 already did well there, and two of the three D71 runs put other points before the recorded question, so they were hardly graded on it. The case is kept because it separates both from the skill before D70 and checks delivery and activation.
- **Activation:** all three definitions read before the first message in 9 of 9 runs.
- **Small numbers, one model, mostly first messages.** Three runs per cell show that the behavior occurs and that the Movie Night failure did not recur. They do not show a rate. The author of the correction wrote the cases; the grades in the table are the blind agent's, the reading of the conversations beyond the first message is the author's.

### Tokens

| | pre | D70 | D71 |
| --- | --- | --- | --- |
| `specify/SKILL.md`, bytes | 18,979 | 22,093 | 22,881 |
| First request of a run, tokens (harness and skill) | 24,985 | 25,990 | 26,250 |
| Context at the first message, resumed | 37,400 | 40,400 | 42,800 |
| Context at the first message, Movie Night | | 52,100 | 49,900 |
| Context at the first message, fresh | | 38,700 | 39,500 |
| Output tokens to the first message, resumed | 4,600 | 5,700 | 7,100 |
| Output tokens to the first message, Movie Night | | 7,900 | 8,700 |
| Output tokens to the first message, fresh | | 5,000 | 5,400 |

- The correction adds about 260 tokens of instructions to D70 and loads no further document. Cora's and Tilda's definitions (about 1,500 tokens) were read in nearly every D70 run already; D71 reads them at the start instead of at some point.
- Output, which includes the reasoning, rose by 10 to 26 percent. The visible messages are about as long as before (2,100 to 2,500 characters on average in both arms).
- Context varies more between runs of one arm (by what the agent chooses to read of the project) than between the arms.

## How the correction was found

1. **Baseline first.** The first B1 run already contradicted the expectation that the sample case would fail. The Movie Night replay was therefore run next, and it reproduced the failure. The planned comparison of the fresh case was reduced to two baseline conversations.
2. **What the records showed.** D70's text describes who the colleagues are and when they may speak. The question itself is formed in step 5 by a method with one voice; the skill's example of a differing view is a remark by Cora beside a finished question. The runs reproduced exactly that shape. H2 (nothing has to become visible) and H1 (a question found formulated is passed on) are supported; H4 (the session's circumstances) is not, since the failure recurred without the memory note; H3 (the lead is the default) holds for Movie Night and the fresh case and not for the resumed case.
3. **First version:** the three sides as a table in step 5, with an example of a question changed from several sides. Movie Night improved at once. Run with the definitions read at the start and read at first use; no difference in behavior.
4. **A regression caught by the fresh case:** with the method only in step 5, the reading of a new request lost the objection to the user's stated position (0 of 2). The three sides were moved to "Who is working" and applied in step 2 as well; then 3 of 3.
5. **Reading at first use failed once more** (a run attributed three remarks to Cora without her definition). The two usual colleagues are now read at the start. The owner approved this explicitly on 2026-12-13.

## Open

- **The owner's own practical use** in the interactive interface, with the project's memory present.
- **Where the lead stands when she passes on an objection to the user's stated position.** Today she does not say.
- **Two messages bordered on a round.** If practice shows three labeled paragraphs as the regular shape, the example in step 5 is the place to correct it.
- **After a compaction** the kept part of `specify` ends inside step 4 by estimate, and the persona definitions are not attached again. Not exercised.
- **The other activities.** `design` showed the same complaint on Movie Night (recorded there); it is in the previous shape and was not touched.
- **The Movie Night memory note** "No name labels or intros unless useful" works against attributing a colleague's contribution. It belongs to that project, not to Hive, and was left as it is.
