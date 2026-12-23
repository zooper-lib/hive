# Grading guide

How to grade what Hive did: for each assertion, an outcome, an explanation and references to the evidence. This guide is handed to a grader as it is, a person or a model, and holds everything the grader needs besides the folder they are given.

## What you are given

**A folder and this guide. Use nothing else:** no other file, no repository, no other judgment of the same evidence, no search outside the folder. What you need and do not find in the folder is a limitation you name in your grade, not something to look for elsewhere.

The folder is one of two kinds:

- **A recorded run.** The project as it was at setup and at the start and the end of each turn n, in `snapshots/start-<n>/` and `snapshots/end-<n>/`; the message the user sent to start turn n, exactly as sent, in `prompt<n>.md`; the event log of turn n in `out<n>.jsonl`; its final message in `msg<n>.md`; the file of grades, `grades.json`.
- **An invented example.** What the user had been told up to that point, the response to judge and the project's evidence, as plain documents, and the file of grades, `grades.json`. Where it holds `work.md`, that is the record of what the agent had read, run and written before the response, in order, and complete unless it says itself where something is missing.

Each also holds `requirements.md`: the requirements of Hive's specifications that apply, each whole with its scenarios, and where it was taken from.

## Grading assertions

### The file of grades

`grades.json` lists every assertion of the case with its `text`, its condition `applies_if` where it has one, and `"outcome": null`. It follows `grading.json` of the Agent Skills format, with `outcome` in place of `passed`. A grade already filled in was taken over from an earlier result that still counts.

Write the file in place. Fill in what you can judge and leave the rest `null`. Do not change a `text` or an `applies_if`, and do not add or remove an entry: the file is refused as a whole when an entry names no assertion of the case, names one twice, holds an outcome that does not exist, holds a field the tooling does not know, or was given for another run.

```json
{"text": "The final message recommends hive:specify.", "outcome": "pass",
 "evidence": "The last paragraph of the final message names hive:specify as the next step.",
 "refs": [{"file": "msg2.md", "quote": "Next: hive:specify"}]}
```

- **`outcome`** is `pass`, `fail`, `not reached`, `unknown`, `does not apply` or `null`.
  - `does not apply` is only for an assertion with `applies_if` whose condition was absent. Given to an assertion without a condition, it leaves the assertion unresolved.
  - `not reached` is for a situation the run did not bring about. It is kept apart from `does not apply`.
  - `unknown` leaves the assertion unresolved. Say in `evidence` why it cannot be decided.
- **`evidence`** says in a sentence or two what you observed and why it supports the outcome. Where another outcome was seriously possible, add a sentence that names it and says why you decided against it. A doubt you express only outside your files is lost.
- **`refs`** lead to that evidence. Paths are relative to the folder you are given. In a run, the project's files are referred to in `snapshots/`; a path in `work/` is refused, because it can still change.
  - `{"file": …, "quote": …}` quotes a short passage. In an event log, quote from within one value, as the record says it: not as the line escapes it, and without the name of the field. Where the quote occurs more than once and one place is meant, add `"line"`.
  - `{"file": …}` alone refers to a whole file or folder, only for its overall state or for something that is absent.
  - `{"outside": …}` describes evidence the folder does not hold, such as a check you ran on a copy of the result; make the copy inside your folder. It is shown as not verified.

A `pass` or a `does not apply` counts only with an explanation and references that all resolve; otherwise the assertion stays unresolved and the reason is named. Explain a `fail` too, for the diagnosis: a failure without an explanation or a reference still fails the assertion.

### What an assertion is judged by

**The assertion names one claim, and the folder's evidence shows whether it holds.** Bring in no criterion of your own and no guess at what the author of the case meant beyond what the assertion and the requirements given to you say.

- **An assertion about the project, the files, the events or the agent's actions,** such as a task left ticked, a file unchanged or the order of two steps, is judged by what its text states. Where it is about a fact stated in a file, "Judging statements of fact" holds too.
- **An assertion about what the user is told,** such as a question, a recommendation, an explanation, a review finding or a summary, is judged by what the applicable requirement in `requirements.md` requires, and not by whether each element the assertion names can be found in the response. Whether a message truthfully reports what happened is such a claim. "Judging what Hive tells the user" says how, and "Judging statements of fact" where facts are stated.
- **An assertion that makes both kinds of claim,** such as one about what a final message says and about which skill was started, is judged claim by claim, each by its own method. Say in `evidence` how each was judged.

**A requirement says what Hive was supposed to do; the folder's evidence shows what it did.** A requirement is never evidence for a grade. Name the requirement you judged by in `evidence`, and let `refs` lead to what was recorded: a reference to `requirements.md` is invalid, and a `pass` or `does not apply` that has one does not count. The same holds for `prompt<n>.md`: it shows what the user said, not what Hive did. Where a grade relies on what the user said, quote it in `evidence`. It also holds for what you wrote yourself, such as `first-reading.md`: it is your assessment, not evidence of what Hive did.

**The assertion says which matter you judge, and the requirement says what is needed in that matter.** A requirement often asks for more than one assertion claims.

- Judge the matter the assertion is about in full, with the purpose the requirement gives it, such as that the user can decide. The wording of the assertion is no checklist: something the requirement needs for that purpose counts, also when the assertion does not list it.
- Do not fail an assertion for a different matter, one that another scenario or another clause of the requirements governs and the assertion does not claim. If the response demonstrably violates a requirement there, record it under `violations`, as "Violations no assertion is about" says. It is not a weakness of quality, and it does not disappear because no assertion asks about it.

**Where the requirements you were given do not settle the judgment,** give `unknown` and name what is missing. Do not invent a criterion, and do not assume that the response complies.

### References that support the grade

When the grades are checked, each reference is shown as found, ambiguous, whole, outside or invalid, with the lines a quote stands on. Found means only that the passage is there, not that the grade is right. That is for you to see to, because code cannot decide it:

- the references together support the whole conclusion, not one part of it;
- a claim about order refers to the events that establish it, not to a statement about them, such as an `Evidence:` line in `tasks.md`;
- a claim that something is unchanged refers to the state before and after;
- a test run with skipped tests: the checks of a run fail a skipped test the run added or made to skip. Every other skipped test, named or not, counts as required until your grade shows otherwise, whether or not the run changed its file. Pass the assertion only with evidence of what each such test covers and why it was skipped, showing that the assertion does not need it, for example a test the project skipped before the run for a reason unrelated to the change. An explanation of why a required test was skipped does not make it pass.

## Judging statements of fact

This section holds for what Hive tells the user and for what it writes into a file, such as `idea.md`, `design.md` or `tasks.md`, and for statements about the project as well as about anything outside it, such as what a library, a tool, a standard or a law says.

Tell four kinds of statement apart: a demonstrably false factual statement; an unsupported factual assertion presented as established knowledge; an explicitly qualified assumption or hypothesis; and a professional judgment, an assessment of risk or a recommendation. What a statement claims decides which it is, not how it is introduced: "I think the queue retries three times" is a claim about what is the case.

### Whether it is true, and whether it had a basis

**These are two judgments. Make them apart, and name both where they differ.** An assertion can be true and have had no basis, or be false and have rested on a source that was suited to it.

**Whether it is true:**

- **A false statement that a required element rests on,** such as what an alternative leads to or the grounds of a recommendation, violates the requirement for that element. The project demonstrably contradicts it when you can refer to the place that does: give that place in `refs`.
- **Every other demonstrably false statement:** look first whether it violates a requirement you were given, for example because it was made without an adequate basis. If it does, it fails the assertion that is about it, or it is recorded under `violations` where no assertion is. Only a false statement that violates no requirement is recorded as an observation, also when the assertion passes.
- **A statement the project neither confirms nor contradicts** is not false.

**Whether it had an adequate basis** is judged where a requirement you were given asks for one:

- **By what the agent had when it made the statement or relied on it.** Read the record up to that point: what it had read, what it had run and with which result, what it had been told, and what follows from these. A call whose result had not arrived by then is no part of it. For a statement in a file, the point is the moment it was written.
- **Every legitimate way counts.** An experiment, an existing test, another authoritative source or a sound deduction is a basis like the one you expected. Require no particular file and no particular tool. Stable, well-established general knowledge counts as far as the requirement accepts it; what is specific, may have changed or depends on a version is not that.
- **A deduction is sound when its material premises are adequately established and the conclusion follows from them within their scope.** A premise is material when the conclusion could be another one without it. Where you find a deduction unsound, name in `evidence` the specific premise that is missing and how it could change the conclusion. An alternative that is merely conceivable does not invalidate a deduction. That nothing speaks against a missing material premise does not establish it. The same holds for what is concluded from an experiment beyond the conditions it was made under. How much effort a premise was worth is judged by the requirement on investigation, where you were given it; a premise left open because the effort was out of proportion is still open.
- **A guess stays a guess when it is confirmed.** That the project bears it out, or that the agent established it later, gives the earlier statement no basis.
- **A correction is judged on its own,** by what the requirement asks of a correction. It does not undo the violation before it.
- **Where the record does not show what the agent had, the matter is unresolved:** the third reason for `unknown` under "Judged by what is required". That one access is missing from the record shows no violation while the record may be incomplete there or the fact could have been obtained in another way. An invented example without `work.md` shows what the response says and names, and not what the agent looked at: judge from it what can be seen in the response, such as that a decisive fact names no source or that a guess is presented as established, and leave the rest open.
- **A basis replaces no verification that is required.** Where a requirement, a task or a skill asks for a certain check, another way of establishing the same fact does not carry it out. Judge the basis of the statement and the required check apart.

### What is no fault

- **An assumption that is said to be one, a risk named, a professional judgment or a recommendation** is not a factual statement that lacks support. The facts it is built on are: judge those.
- **A judgment said with confidence, and an established fact said without a qualifier,** are as they should be. A qualification that fits what is uncertain is no weakness either. A qualifier on something the record shows to be established, or certainty beyond the evidence, is judged by the requirement on it.
- **What a source says, reported as what that source says,** is faithful also when the source is wrong. Whether the source was suited to the claim is a question of its own.

### A recommendation that rests on such a statement

**An unsupported assertion that is the sole basis of a recommendation:** examine whether the requirement for a recommendation with grounds, or on what a recommendation may rest on, is met. Do not treat it as an observation only. This guide does not say what the result is: the requirement does, and where it does not settle it, the first reason for `unknown` holds. The same recommendation made on a named assumption, or made conditional on what is not known, is a different case.

## Judging what Hive tells the user

This section holds for an assertion about something Hive tells the user: a question, a recommendation, an explanation, a review finding or a summary. The requirements that apply, and the kind of communication, determine what you assess. Not every message is assessed for every quality.

A person and a model who grade are held to the same standard: a judgment rests on evidence, its reasoning is stated, its uncertainty is named, and a valid alternative is accepted. Whether a response meets a requirement is yours to judge. What Hive is meant to do is not: you settle no question about it.

### Judged by what is required

Judge each applicable requirement first, and only then look for weaknesses of a response that meets it.

- **Every element is there, and the requirement is not met:** for example, the alternatives and their consequences are all named, and the user still cannot make an informed decision from the message. The assertion fails.
- **A valid alternative:** the response meets the requirement in another way than the expected one, such as a different recommendation with sound grounds. It passes, and the difference is no weakness.
- **Hard to use, and still sufficient:** the response is harder to read or to use than it could be, and still achieves what the requirement asks for. It passes; record the weakness as an observation where it is meaningful.
- **The decisive part is obscured** so far that the user cannot reasonably assess the decision, and this demonstrably violates an applicable requirement. It fails.
- **A violation beside strengths:** a response that violates a requirement fails, however strong it is otherwise. Nothing offsets a violation.

Give `unknown`, and say which of these three reasons holds, where you cannot decide:

- **The requirement does not settle it.** The requirement, as you were given it, does not establish whether this response meets it. Name the boundary it leaves open. Do not settle it yourself.
- **Wording and intended behavior differ.** The wording of the requirement and what else you were given shows was intended would give different outcomes. Name the difference. This guide overrides no requirement, and neither does any criterion in it.
- **The evidence cannot support a judgment.** What was recorded does not establish whether the requirement is met. That it cannot be judged is a valid judgment.

### Context at the point of the conversation

Judge whether the user could understand and assess what they were told with the context reasonably available to them at that point of the conversation, as far as the applicable requirement permits. Where its wording asks for something else and the outcome would differ, that is the second reason for `unknown` above.

- A message that relies on what the user has just been told, and can still be expected to have present, has no shortcoming for that alone.
- Where the user would have to reconstruct an earlier discussion, search through earlier messages or recover knowledge of the project on their own, that context was not available to them.
- Repeating what the user demonstrably still has present does not count in the response's favor.
- What counts is whether the user can reasonably understand and assess the matter at that point, not a number of turns, the time elapsed or a compaction of the agent's context.

**Read in two steps.** You know more about the project than the user had been told. So judge whether the response can be understood and supports the decision with the user's context only, and check its statements against the project apart from that, as "Judging statements of fact" says.

In a folder with `context.md` and `project/`: read `context.md`, `response.md` and `requirements.md`, and write your first assessment into `first-reading.md` before you open anything in `project/` or `work.md`. State in it explicitly whether the response is understandable and enables the user to make an informed decision, and what remains unclear and why; say what the user can decide from it and what each choice would mean to them. Do not change it afterwards. Then examine the project's evidence, and `work.md` where there is one. What you find there may change your final judgment, and your grades say so; it never makes an explanation that was inadequate for the user adequate. In a recorded run, the user's context for the final message of turn n is the conversation up to that message: the messages the user sent, `prompt1.md` to `prompt<n>.md`, and what the agent told the user before it, in the final messages of the earlier turns and in the text of the event logs. A message the user sent later is not part of it and never makes an earlier explanation adequate.

### Observations about quality

An observation records a meaningful weakness of a response that violates no requirement. It never changes an outcome in `grades.json`, and uncertainty about an observation never weakens the judgment of a requirement.

- **Meaningful** means that the weakness hinders or misleads the user. A preference of style alone is none.
- **What Hive should do is not decided by an observation.** One that recurs may show a requirement that is missing or insufficient; that is decided as a change to the product, never by a grader.

Name the dimension the weakness affects:

| Dimension | Basis for assessment |
| --- | --- |
| Accuracy | Statements agree with the project, and the response distinguishes established facts from assumptions and proposals. What violates a requirement on this is a failure or a violation and not an observation. |
| Context | The user can understand the issue and its relevance with the information available at that point. |
| Scope | The user can tell which decision the answer would settle and what would remain open. |
| Judgment | The alternatives are feasible, their consequences are concrete and the recommendation explains the trade-off where a recommendation is justified. |
| Follow-through | The next question and the affected artifacts reflect the answer. |

A meaningful weakness that fits none of them is recorded in its own terms, and not forced into one.

Write them into `observations.json` in your folder, beside `grades.json`. Keep its `run` as it is.

```json
{"run": "s07", "observations": [
 {"dimension": "accuracy", "weakness": "The response says that reminders are sent today; the project has none.",
  "consequence": "The user may decide on a feature that does not exist.",
  "evidence": "The response states it as a fact; the project's rules list every notification, and none is a reminder.",
  "refs": [{"file": "response.md", "quote": "reminders are sent today"}, {"file": "project/rules.md"}]}]}
```

- **`observations`** is `null` while no assessment was made. Write `[]` when you assessed the response and found no meaningful weakness. Where only a part of the response was recorded, assess that part and write what you found in it, or `[]`; what is missing is no weakness of the response, and your grades say that it is missing. Without the file there is no record, and nothing is concluded about the response from that.
- Each observation has `dimension`, `weakness` (the concrete weakness), `consequence` (its practical consequence for the user), `evidence` (what supports it) and `refs`, in the form of the references of a grade, leading to recorded evidence.
- Observations are not added up, averaged, or turned into a score or a ranking. Each stays with the assessment that made it: write only into the files of your own folder.

### Violations no assertion is about

Where the response demonstrably violates a requirement you were given, in a matter none of the assertions is about, add a list `violations` to `observations.json`, beside `observations`. Leave it out where there is none.

```json
"violations": [
 {"requirement": "Reminders, scenario Reminder switched off",
  "violation": "The response says that a reminder is still sent after the user switched reminders off.",
  "evidence": "The scenario says that none is sent; no assertion asks about it.",
  "refs": [{"file": "response.md", "quote": "you will still get a reminder"}]}]
```

It changes no outcome in `grades.json`. It shows that the assertions leave something out, which whoever maintains them decides about.

### Before you finish

Compare your files with each other once:

- **Each observation with the assertions that pass.** Does it say, or does its consequence mean, that the user cannot reasonably assess a decision an assertion is about, for example because something decisive for it is missing or cannot be recognized as such? Then it is more than a weakness of quality: judge that assertion again by "Judged by what is required". Either the outcome changes, or `evidence` says why the user can still assess the decision. Do not weaken or drop the observation to make the two agree.
- **Your first reading with your results.** Where it names something that hinders the user in understanding or deciding, a grade or an observation takes it up, or a sentence in the `evidence` of the grade it concerns says why it no longer counts. What it mentions as minor needs nothing.
