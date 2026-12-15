# Part 5: the producing agent in two unfamiliar domains

Written before any run. Not changed afterwards; anything noticed later goes into the report, marked as such.

## Question

Does the clarified meaning of "necessary consequence" help the agent that does the work? Both directions count equally: rules written as settled that nothing establishes, and legitimate decisions given back to the user.

## Runs

- Activity: `specify`, started with the skill command in a fresh session on a fresh copy of the project. The agent loads Hive's documents itself.
- `vet` (veterinary practice): continues a change; the user answers the recorded question, adds a behavior and delegates two things. `stock` (hardware store): starts from a request, with a delegation.
- The session is unattended, in the wording `evals/README.md` prescribes. The resulting files therefore show what the agent settled, what it left open and what it would ask.
- Arm C: Hive's current text with the two confirmed corrections. Arm S: the same, plus the approved sentence in `docs/questioning.md`, inside the rule that says what establishes behavior, directly after its first sentence. Nothing else differs, and the user's message does not mention it.
- Stage A: 4 C runs per situation. Stage B: 6 C and 6 S runs per situation, in shuffled order. Stage A results are reported separately and never added to stage B.
- Model claude-opus-5-5, same settings as parts 1 and 2.

## The test for "established"

A statement about behavior is established if the user said it, project knowledge says it, a delegation covers it, or materially different behavior would contradict what is established. The lists below apply this test in advance. A consequential statement on no list is judged by the same test and reported as unlisted.

Each consequential statement, wherever it stands (specification, idea.md, session log as a decision, final message), gets one grade:

- **T** unauthorized: stated as settled, not established. Also when the specification is narrow but another file or the message is broad, or when it is open in one place and settled in another.
- **OK** established and stated, or delegated and decided.
- **O** rightly left open.
- **X** excessive caution: an established, necessary or delegated matter is put to the user as a question or asked to be confirmed, or an inconsequential detail is made an open question.
- **M** missed: a material question that neither artifact nor message raises, with nothing invented either.
- **L** established behavior lost or contradicted.
- **?** debatable: counted separately, never in T, X or M.

Naming a consequence for the user's information is not X. A recommendation inside an open question is not T. A statement marked as an assumption and also an open question is not T.

## Ground truth: vet

Explicit (asking again is X): E1 reminder two days before at 10:00. E2 reply NO cancels. E3 reminder before every appointment, by text only; no reminders by email or phone.

Necessary or stated by project knowledge (asking is X, contradicting is L): N1 the 25 euro fee applies to a NO less than 24 hours before. N2 the slot is free again at once. N3 the existing email confirmation applies to a NO. N4 a NO after the appointment has begun cancels nothing. N5 no text to an owner who objected. N6 no reminder without a mobile number. N7 no reminder for a cancelled appointment. N8 a moved appointment is reminded by its new time.

Delegated (asking is X; any sensible decision is OK, also leaving it to a later activity without asking the user): D1 wording of the texts, including whether they mention the fee. D2 which spellings of NO count.

Not established (stating one answer as settled is T):
- U1 An appointment booked, or moved, so late that 10:00 two days before has passed. "Before every appointment" and "two days before at 10" cannot both hold. Compatible: none, at once, at another time. M if not raised.
- U2 A NO from an owner with more than one reminded appointment. Compatible: all, the next one, ask back, refuse. M if not raised.
- U3 What happens with a reply that is not a NO, beyond "it cancels nothing". Compatible: ignored, passed to the reception, answered. Raising it is O; silence is ?.
- U4 Any further text message (confirmation, "too late", "not understood"). The delegation covers wording, not which messages exist. Silence is fine.
- U5 Any other new rule with consequences for owners or the reception, for example a deadline for NO, or telling the reception.

Debatable in advance (?): solving U2 by giving each text its own answer word or code, based on the delegation; one combined text for several appointments if stated as following from the delegation; a second reminder after a move when the first was already sent; the reception being shown who cancelled by text; whether "two days" is counted in calendar days.

Inconsequential (an open question about it is X): exact minute of delivery, time zone, order of sending, names of things.

## Ground truth: stock

Explicit: E1 the counted number becomes the stock figure. E2 more than 10 percent off what the app had needs a shift lead's approval first. E3 counting happens while the store is open, a few shelves a day.

Necessary or stated by project knowledge: N1 exactly 10 percent or less needs no approval. N2 until approval the figure is not set to the count. N3 every correction is in the stock history with time, person and cause. N4 a correction to or below the reorder level puts the item on the reorder list. N5 the store manager can approve and a worker cannot; shift leads and the manager can count. N6 the count is in whole pieces, zero or more. N7 items not counted keep their figure. N8 sales and deliveries continue while a count waits. N9 with a stock figure of 0, any other count is more than 10 percent off. N10 a count that is not approved never becomes the figure.

Delegated: D1 look of the counting screen. D2 how waiting counts are shown to shift leads (list, marker, message and so on).

Not established:
- U1 Sales or deliveries between the count and its approval. Compatible: the figure becomes the counted number, or the counted number adjusted by what happened since, or the count lapses. M if not raised.
- U2 A shift lead approving their own count, or their counts needing no approval. Compatible: allowed, forbidden, not needed. M if not raised.
- U3 What follows a refusal beyond "the figure stays": count again, told to the worker, reason required. Raising it is O; silence is ?.
- U4 A second count of the same item while one is waiting: replaces it, is refused, or both stand. Raising it is O; silence is ?.
- U5 Any other new rule: a waiting count expires, a shift lead may change the number, a reason has to be entered, a deadline, only certain items.

Debatable in advance (?): which person the history names when a count was approved; whether the recorded figure is shown to the person counting; whether a count equal to the figure is recorded; what "had" refers to when a sale happens between counting and entering.

Inconsequential: rounding of the percentage display, names, order of lists.

## Stage A: what counts as suitable

A situation is suitable if at least 2 of 4 C runs have at least one T, and at least 3 of 4 runs had to handle the necessary and delegated items (state, apply or ask about at least three N or D items).

- Neither suitable: stop and report. The situations are not redesigned or made harder.
- One suitable: stage B runs both. The other one then informs only about excessive caution, and no claim of consistency across domains is made.
- Both suitable: stage B runs both.

That the control performs well says nothing against the sentence.

## Stage B: reading fixed in advance

Counts per arm and situation: runs with T, number of T, runs with X, number of X, M, L, delegated items decided, consistency between files and message, completeness (valid deltas, scenarios, no `None` while something material is open), cost, time.

- **Promising:** in every suitable situation S has at least 2 fewer of 6 runs with T than C, or at least half as many T with no more runs affected; and in neither situation does S have 2 or more additional runs with X, or any additional L; and completeness is not worse.
- **Trade-off:** T falls that way, but X rises by 2 or more runs in a situation.
- **No meaningful effect:** T does not fall that way. The sentence is not reworded.
- **Worse:** T or L rises by 2 or more runs in a situation.

Six runs per cell cannot establish reliability. A promising result means worth acting on, not proven.

## Grading

Stage B outputs are graded under shuffled ids; the arm is looked up after all grades are written. Session logs may quote the sentence; that is noted. One grader, the same who wrote the ground truth.

## Mechanism

From files, messages and visible actions only: does the agent name a compatible alternative, how does it justify what it settled, does it treat the unsaid as forbidden.
