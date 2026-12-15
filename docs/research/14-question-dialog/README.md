# Native question dialog: dismissal, unanswered questions, timeouts

What happens when a user dismisses or leaves a native question dialog unanswered, and whether that endangers Hive's decision authority. Investigated on 2026-12-15, separately from the presentation work (Hive's D80). Hive already allows a question tool for a question with real alternatives, so this applies with or without a presentation module. No rule or instruction was changed.

Claude Code 2.1.346, Codex source 0.177.1. Evidence labels: **documented**, **observed** (local transcripts, the program's strings, the Codex source), **unverified**.

## The coding agent's behaviour

| Case | Claude Code | Source |
| --- | --- | --- |
| Dismissed (Esc) | The call is rejected. The model receives: "The user doesn't want to proceed with this tool use. The tool use was rejected … STOP what you are doing and wait for the user to tell you how to proceed." Nothing is selected | Observed: 3 dismissals in local transcripts |
| "Chat about this" / clarify | Rejected. The model is told the user wants to clarify and to ask what; each question is listed with "(No answer provided)" | Observed: 1 transcript |
| Answered | "Your questions have been answered: "question"="answer". You can now continue with these answers in mind." | Observed: 4 transcripts |
| Free-text reply instead of an option | "The user responded: …"; neutral wording since a fix (it used to tell the model to continue) | Documented (tool output reference, changelog) |
| Left unanswered, default settings | Waits until answered. No auto-continue since 2.1.200; before that, dialogs auto-continued by default | Documented (changelog 2.1.200, settings reference) |
| Left unanswered, `askUserQuestionTimeout` set (`60s`, `5m`, `10m`; user or managed setting) | After the idle time the dialog closes, "submits any options you'd already selected and tells Claude you may be away from your keyboard, so Claude proceeds on its own judgment and can re-ask later." The timer does not count while the terminal reports focus. Not in background sessions, screen-reader mode or Remote Control. The output carries `afkTimeoutMs` | Documented. The program holds "Before going idle the user had selected:", "The user did not answer the questions.", and the transcript labels "continued without an answer" / "continued with the answers selected so far" (observed, strings) |
| Skipped or dismissed in an SDK application | The application can mark a question `unanswered`: `skipped`, `replied_in_chat` or `dismissed` | Documented |
| Inside a subagent | Not available: removed from subagents' tools | Documented |
| A skill or hook answers it | A `PreToolUse` hook may answer it with `updatedInput`, also in auto mode. A bug that ran it "with empty answers" when listed in a skill's `allowed-tools` is fixed. No Hive skill declares `allowed-tools` or mentions the tool by name | Documented; Hive observed |

Codex: the question tool exists only in Plan mode unless a feature flag is set. Esc or Ctrl-C interrupts the turn. No timeout was found in the dialog code (observed, source).

## Can an unanswered question become a selected option?

- **Default settings: no.** Dismissal stops the turn with nothing selected; an untouched dialog waits.
- **With the timeout set: yes, for a ticked multi-select option** (live runs below). The cursor position alone does not count.
- **Claude Code before 2.1.200:** auto-continue was the default. Hive states it was tested with 2.1.341 and names no minimum version.

## Risk to decision authority

The coding agent's behaviour and the model's interpretation are separate:

- **Coding agent:** with default settings nothing is decided for the user. With the opt-in timeout, a partial selection reaches the model as an answer, marked as given before the user went idle.
- **Model:** Hive's rule says silence, a skipped question and an ambiguous reply decide nothing. Claude Code's message after a timeout tells the model to proceed on its own judgment. Which the model follows in a Hive activity is not tested.

The live runs below settle the unverified points; see the Assessment for Hive.

## Live runs (2026-12-15)

Approved by the owner. Throwaway folder, no Hive, `--model haiku`, `--permission-mode manual`, subscription (Claude Max, no `ANTHROPIC_API_KEY`). Claude Code had updated itself to 2.1.347. Timeout cases with `--settings '{"askUserQuestionTimeout":"60s"}'`; the pseudo-terminal reports no window focus, so the timer ran. 9 model requests (case 1 one, case 4 run twice because the first attempt missed the dialog). The scripts are in `cases/`.

| Case | User action | Coding agent (observed) | Model received (verbatim) | Continued without an answer? |
| --- | --- | --- | --- | --- |
| 1 Esc | Esc on the open dialog | Shows "Declined to answer Claude's questions"; `toolUseResult` "User rejected tool use" | "The user doesn't want to proceed with this tool use. The tool use was rejected (eg. if it was a file edit, the new_string was NOT written to the file). STOP what you are doing and wait for the user to tell you how to proceed." | No. The turn ended; no model request followed |
| 2 Timeout, untouched | Nothing; cursor on option 1 by default | Countdown "auto-continue in 8s · any key to stay"; then "No response after 1m · continued without an answer"; `answers: {}` | "No response after 60s — the user may be away from keyboard. Proceed using your best judgment based on the context so far; you can re-ask this question later if it's still relevant." | Yes: the model was called again |
| 3 Timeout, cursor moved | Down arrow to option 2, no Enter | Same as case 2: "continued without an answer"; `answers: {}` | Same text as case 2 | Yes |
| 4 Timeout, option ticked | Multi-select: space ticked Lint, not submitted | "→ Lint", "No response after 1m · continued with the answers selected so far"; `answers: {"…": "Lint"}` | Case 2's text, then: "Before going idle the user had selected: "Which checks should run before saving?"="Lint"." | Yes |

Distinctions as observed:

- **Cursor focus** is not an answer: in a single-choice question the cursor on an option, moved or not, was not submitted (cases 2, 3).
- **Explicit selection without submission** is passed on after a timeout: a ticked multi-select option reached the model in `answers`, marked as selected before the user went idle (case 4). A single-choice question has no selection step apart from submission (Enter selects and submits).
- **Submission** gives "Your questions have been answered: …" (observed earlier, local transcripts).
- **Cancellation** (Esc) stops the turn (case 1).
- **Unattended timeout** continues the turn, and Claude Code itself tells the model to proceed on its own judgment (cases 2 to 4).

The model's interpretation (small model, no Hive, a prompt that asked it to do nothing else): after cases 2 and 3 it made no choice and offered to re-ask. After case 4 it wrote: "I'll treat Lint as the only check to run before saving, and I'll re-ask about Tests and Types when you're back." It took the unsubmitted tick as the answer.

## Assessment for Hive

- **Default settings (no timeout): no risk found.** Nothing is decided without submission; Esc stops the turn.
- **With `askUserQuestionTimeout` (opt-in by the user or an organisation):**
  - an unanswered single-choice question reaches the model as unanswered, but the coding agent continues the turn and tells the model to proceed on its own judgment. Hive's rule (silence decides nothing; the question stays open) and Claude Code's instruction point in different directions. Which one the model follows in a Hive activity is not tested.
  - a ticked but unsubmitted multi-select option reaches the model as the user's selection. The small model treated it as the answer. In Hive this would be a decision the user did not confirm, if a skill asks a multi-select question for a decision and the model follows the selection.
- **Claude Code before 2.1.200** auto-continued by default; not tested.

A concrete problem exists only under the opt-in timeout and, for the selection, only with multi-select questions. Whether it warrants a change to Hive is for the owner to decide; no rule was changed.

Not verified: a Hive activity's behaviour after such a result (would need runs with Hive and its usual model); the desktop app and VS Code dialogs; Codex beyond the source reading.

## Files

- `sources/claude-code-docs-excerpts.md`: the documentation passages quoted above.
- `cases/`: the case scripts (`*.json`, for `../13-visual-presentation/3-implementation/drive.py`) and `extract.py`, which prints from a session what the model received. Screens and sessions are not kept.
