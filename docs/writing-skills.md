# Authoring standard for Hive skills

Draft for discussion · 2026-12-26

Use this draft to write a skill, review a proposed change or reduce the cost of an existing skill. The instructions below address the **author**. The examples inside code blocks address the **agent running the skill**. Keep the author's checks out of the installed instructions unless the activity itself needs them.

**Acceptance rule.** Preserve the agreed behavior first. Prefer the version that helps the agent reach the right decision with less help from the user. Where behavior and effort are equivalent, prefer the version that costs less to run. Reject a saving that lets the agent perform a forbidden action, miss a required outcome or claim success without evidence.

In this draft, direct instructions and **must** are review requirements. A **default** may be replaced for a stated reason. Examples illustrate the rule beside them and introduce no requirements for other activities.

| Job | Where to start | What to bring back |
| --- | --- | --- |
| Write a skill | Establish the behavior in §1. Write the entry, decisions and resources using §§2–4. | A draft that can be followed from selection to completion, with distinguishing cases like §5. |
| Shorten a skill | Identify affected rules in §6. Use §§3–4 to choose what to change. | Where each affected rule and check stands, which tests cover it and what needs agreement. |
| Review a skill | Try to break the decisions in §§1–4 using the method in §6.3. | A concrete counterexample for each defect and the evidence or gaps in §7. |

## 1. Establish the behavior before choosing the words

### 1.1 Identify the decision the skill owns

Take the activity's specification, the requirements common to Hive activities and any agreed changes as the basis. For an edit, compare them with the existing instructions and cases. Resolve conflicts before rewriting the affected part. A new permission, default, prerequisite, exception or outcome needs agreement as a behavior change.

The author must be able to complete this sentence with concrete terms.

> Given ___, the agent may ___ so that ___ can ___. It must leave ___ to ___. The result can be checked by ___.

For example, given a draft release note and the test records for a build, an agent may assess each claim of a passing check so that the release editor knows which claims to publish. It leaves publication to the editor. A reviewer can trace each verdict to a record for the named check and build.

This is a drafting test. Omit the sentence from the skill if the opening already does its job. The release-note activity used below is fictional. Its rules about builds and test attempts belong to the example alone.

### 1.2 Separate requirements, method and discretion

For each consequential choice, identify what is fixed, what the agent must discover and what remains a judgment. Check the boundary by changing one fact.

| Fixed by the example's owner | Agent must establish | Agent may choose |
| --- | --- | --- |
| Judge each claimed pass for the named build. | Which record belongs to that check and build. | How to locate records in the supplied files. |
| The last completed attempt governs. | Which attempts completed and whether their order is known. | How to show the decisive evidence concisely. |
| The review is read-only. | Whether the material suffices for a verdict. | How to group findings for the editor. |

“Use the newest file” adds a policy. A copied old result can have the newest modification time. “Use the last completed attempt” preserves the decision. The difference matters even if both instructions pass every case with a single result.

For a new skill, identify a plausible wrong outcome before drafting. For a revision, find the first point where the existing method permits it. Do not add a closing reminder to compensate for a missing decision earlier in the work.

### 1.3 Define the evidence for completion

Name the result, the person or process using it and a check that could fail. Distinguish completion of the activity from a favorable outcome. A complete review can find a failed check. A list of passing checks can be an incomplete review.

| Reject | Accept | Counterexample the distinction catches |
| --- | --- | --- |
| “Ensure every claim is verified.” | “Match every pass claim in the draft to a verdict. For each unsupported claim, name the missing evidence.” | The report silently omits the claim with no record. |
| “Continue when ready.” | “Start writing tasks only for work whose behavior and technical decisions are settled.” | An unrelated open question blocks the whole plan. |
| “Verify that the fix works.” | “Repeat the failing check on the same input. Confirm the observed failure is gone and the expected result is present.” | The error disappeared because the operation now returns nothing. |

Judge completion against the activity's own obligations. The next activity may be able to proceed by silently filling a gap.

For `specify`, try to describe two plausible outcomes for the same in-scope situation. Would a person receive materially different treatment, rights or results? Check what the project and the user have already settled. Resolve any remaining product choice before calling the definition complete. Leave technical alternatives with identical agreed behavior to `design`.

For example, “Customers can cancel until 24 hours before departure” leaves a test at the exact cutoff. One implementation accepts the cancellation and another rejects it. If the policy already defines the cutoff, apply it. Otherwise clarify it. Check what cancellation does to the existing seat allocation. Designing a new waiting list falls outside this request.

## 2. Write the entry an agent will actually receive

### 2.1 Make selection testable

The `name` must identify the skill consistently with its directory. The `description` must say what it does and when to use it. Put the user's intent in the description. Put the procedure in the body. Name a neighboring activity only when a realistic request could select either.

**Reject**

```yaml
description: Helps with releases. Read the draft, look up results, check retries and report.
```

**Accept**

```yaml
description: Checks claims of passing tests in a draft release note against existing build records. Use when deciding which claims the evidence supports. Does not run tests or publish notes.
```

Test selection with the neighboring skills available. “Check the test claims in these release notes” and “Can I say all these checks passed on build 42?” should both select this skill. “Run the checks for build 42” should not. Starting the skill explicitly tests its body and leaves selection untested.

### 2.2 Give each part of the file one job

Use this order. The first two and last three section headings are literal. Give script use and entry conditions their own headings when they need a separate explanation. A single command or a single starting condition can sit at its point of use. Keep existing step counts and integration metadata consistent with the agreed shape.

| Part | Required content | Reject when |
| --- | --- | --- |
| Frontmatter and opening | Name, description, applicable lead metadata, title, result and scope. | The body quietly authorizes more than the description offers. |
| `## Who is working` | Lead, usual colleagues and their effect on the work, or an explicit statement that there is no lead. | The skill copies a persona definition or assigns a colleague no decision they can influence. |
| `## What holds throughout` | Authority, scope of delegation, evidence standards and limits that apply across steps. | A rule the agent needs before acting first appears in a later branch. |
| `## Hive's script` | When the activity uses `hive.py`, give the working directory, relevant commands and what each result establishes. If the script is unavailable, tell the user at the start, identify what can be read from files and leave script-only operations pending. | The agent invents IDs by hand, treats a status report as approval or stops independent work. |
| `## Where it starts` | Map each supported request or saved state to the first action. Say what to inspect before asking for missing input. | Resuming starts a second change, loses a decision or asks the user to repeat information already on file. |
| Working sections | The actual method, branches, checks and consequences of failure. | The sections describe the final artifact but leave the agent to invent the method. |
| `## Complete` | Observable conditions in the work, the report owed to the user and any justified next activity. | Reaching the last step is enough to claim success. |
| `## When the session stops early` | How to preserve or recover the state and what to recheck on resumption. | A fresh agent must remember the conversation or assumes previous evidence still applies. |
| `## Not part of this activity` | Name adjacent work the agent might take on by mistake and who owns it. State any safeguard needed before an action at that action too. | A recommendation starts the next activity or the only limit on a write appears after the write. |

Keep the first two sections first even in short skills. Do not add a preliminary reading list. If only the beginning survives compaction, the agent must still know who is working and who decides.

### 2.3 Specify what a persona can change

For a led activity, match `metadata.hive-lead` to the name in the opening lead sentence. Use the exact role from the persona definition. Link the lead and usual colleagues there and require their full definitions before the first step. Read an additional persona only when that perspective is needed. Respect the user's choice of participants.

Use one `Side | Asks | Can change` table. Each row must identify a question whose answer could alter the work. For example, these two rows serve different purposes in planning.

```markdown
| Side | Asks | Can change |
| --- | --- | --- |
| Diego | Which task assumes an interface that does not exist yet? | Order the producer first or split out the interface. |
| Tilda | Would the proposed check still pass if the new path were never reached? | Replace the check with one that exercises that path. |
```

At the decision, tell the agent when to apply those perspectives. The colleagues examine the proposal before it reaches the user. Show a change or a justified disagreement, its author and its consequence. Omit a staged exchange where everyone merely agrees. A skill without a lead omits lead metadata, the table and startup persona reads.

### 2.4 Carry the activity across sessions

For each activity that changes project files, identify what it owns and where it records a decision, open question or finding when it arises. An empty section cannot establish that the work is settled. On resumption, recover state from the files, check prerequisites independently and reopen only what a correction invalidates. Use a session log only for necessary working context the artifacts cannot hold. Read it on resumption and remove it when the activity completes.

Use validated specifications with the change and its prerequisites applied for intended behavior. Treat a promise found only in a proposal, design or plan as a gap in product definition. Code can establish what happens today. It cannot authorize the gap. Only an actual decision, a project rule, a necessary consequence or a delegation within its scope can settle a choice.

**Reject** “Once the plan exists, begin the next activity.”

**Accept** “Check which planned tasks remain valid and which are blocked by open questions. Tell the user what can proceed and why. Start another activity only at the user's request, using that activity's skill.”

## 3. Write instructions at the point of decision

### 3.1 Make the action unambiguous

Use a direct imperative for an obligation. Name the object and scope. Add the actor when responsibility changes, the condition when behavior varies, the order when it affects the result and the evidence when success could be mistaken. Do not paste all five labels into every step.

| Weak wording | Replacement | Meaning made explicit |
| --- | --- | --- |
| “Consider dependencies.” | “Before ordering tasks, identify what each task consumes and which task supplies it.” | The decision and the information needed for it. |
| “Check the records.” | “For every claimed pass, match the check name and build ID in the same record.” | All claims, both keys, one record. |
| “Avoid duplicate work.” | “Reuse a recorded result only while its inputs and the check are unchanged.” | When reuse is allowed. |
| “Handle invalid input gracefully.” | “Report each unreadable row and its location. Leave the batch unwritten.” | What the user receives and what must stay unchanged. |
| “Ask if unclear.” | “If the two approved sources disagree on retention, show both periods and ask which governs before planning deletion.” | The unresolved choice and the work it blocks. |

**Deletion test.** Remove a phrase and read the result literally. Could an agent now act earlier, on fewer items, for another user, with weaker evidence or after a failure? If so, restore the distinction. Words such as “each”, “same”, “only”, “before” and “until” often carry more behavior than the verb.

### 3.2 Choose one representation for each decision

| Situation | Default form | Boundary |
| --- | --- | --- |
| One action applies to every item | Short imperative | Name the set. “Check all” without a set cannot be graded. |
| Several independent obligations share a scope | Bullets beneath that scope | Put exceptions on the affected bullet. A heading must govern every item under it. |
| Order changes correctness | Numbered steps | State what must hold before advancing. Give each numbered working step a `**Done when**` criterion. |
| One fact changes the next action | A sentence beginning with the condition | Use a direct rule when both outcomes demand the same action. |
| Several facts interact | Decision table or indented pseudocode | Make precedence explicit. Cover unknown inputs where they can arise. |
| A person must weigh alternatives | Short prose with the trade-off and reason | State which evidence would change the recommendation. |
| Another process consumes the result | Exact fields, values and placement | Use the existing format. Keep illustrative content out of literal fields. |

Use ordinary English. Cut greetings, hedges, repeated subjects and tool tutorials before cutting domain terms. Never replace a precise condition with an unexplained symbol. A readable one-line rule is preferable to a table with one row.

### 3.3 Specify how branches combine

Use separate conditions when several obligations can apply together. Use `else` only when taking the preceding branch rules out the next action. For overlapping cases, supply the precedence or required combination. If the behavior is undecided, leave it open for agreement.

**Defect.** An input can be incomplete and contain known conflicts. This wording hides the conflicts.

```text
If rows are missing, report incomplete.
Else if labels conflict, report the conflicts.
```

**Correction.** Assuming the agreed rule gives missing data priority for the verdict while preserving all known findings, separate collection from classification.

```text
Report every missing row and every known conflict.

If rows are missing, mark incomplete.
Else if conflicts exist, mark blocked.
Else mark clear.
```

The decisive test contains both defects. Checking one missing row and one conflict in different runs cannot expose this omission. If the intended policy is to stop at the first unreadable row, the correction above would change behavior. Establish the policy first.

### 3.4 Match the wording to the failure

- **Forbidden action.** Name the action and the safe alternative. “Never rerun a check during this review. If the record is missing, report it as missing.”
- **Poorly formed output.** Describe what the recipient needs. Replace “Do not repeat the entire specification” with “Give the implementer the decision, affected interface, exact values and a way to check the result.”
- **Omitted information.** Put it where it is produced. If the established format has an evidence field, fill it with the observed result and location when recording the verdict.
- **Wrong judgment on a new case.** Explain the reason once. “Use attempt order recorded by the runner. Copying a log changes the file date.” Keep the reason when it prevents a plausible shortcut.
- **Missed prerequisite.** Move it before the dependent action. A final checklist cannot prevent a write that has already happened.

### 3.5 Write a real decision for the user

Investigate the files first. Identify the specific source for a consequential claim and check its authority, version and scope. Separate what the project requires from what the current code does. A plausible assumption and a disclaimer do not replace an available investigation.

For example, suppose the export requirement specifies the columns, while the current query selects only published reports. A design skill may discover an unresolved product choice here.

**Reject** “Should we keep the existing behavior and use the current query?”

**Accept** “The export requirement lists columns but leaves draft reports open. The current query excludes them. Including drafts would expose unfinished work to everyone who can export. I recommend keeping exports to published reports unless reviewers need drafts. Should exports include drafts?”

This example assumes the access rules and query have been checked. If access depends on the recipient, establish that first. Keep the technical choice of query separate. Record a product question in the artifact responsible for product definition. If the user answers now, record the answer there and leave it open until that activity carries it through. Work independent of that answer may continue.

## 4. Decide what stays in the skill

### 4.1 Apply the placement rules in order

First decide what the agent can rely on in both Claude Code and Codex. A successful run in one host establishes only what happened there. Before removing a consequential instruction, check how the agent would reach the same decision in each host.

| What the instruction supplies | What to keep |
| --- | --- |
| General knowledge or an action both hosts reliably provide | Omit the tutorial. Keep the required outcome and any order that matters. |
| A fact available in the project | Name where to look when the source matters. Let the agent find the project's test command. State which result counts as evidence. |
| A capability available only in some environments | Keep the shared method usable without it. Isolate host-specific integration details. If a required operation is unavailable, name what must wait and what can continue. |
| A Hive rule, permission, exception or stop condition | State it before the decision. Access to a write tool says nothing about who may authorize the write. |

**Example.** Keep the lead sentence in the body even when `metadata.hive-lead` names the same person. An integration reads the metadata. The agent needs the assignment even when it receives only the body. Test that the two agree.

Place the remaining instructions as follows.

1. **Needed to recognize the situation or prevent an early mistake?** Keep the trigger and safeguard in `SKILL.md` before the decision. Never put the only explanation of when to open a file inside that file.
2. **Needed to finish the usual path?** Teach it in `SKILL.md`. Apart from the starting personas, the usual path must work with the skill and the project's own files. State the working rule locally in the activity's words. Keep the full definition of a shared format or persona in one place.
3. **Needed only for an identifiable exception?** Keep a short branch inline. Move a substantial routine to a focused reference when the branch can be recognized without reading it. Leave the entry condition, the essential restriction and the return condition in the skill.
4. **Only an illustration?** Keep the smallest example that distinguishes plausible choices beside the decision. Move longer optional variations out only if they teach something else. Remove examples that repeat the rule without showing how to apply it.
5. **An exact and repeatable operation?** Prefer an existing reliable command. A script earns its place when exact parsing, calculation or controlled mutation recurs and cannot be done reliably with existing tools. The script reports facts. The skill interprets them and owns decisions.

A smaller entry that immediately loads the removed text has moved the cost. Count everything the agent must read to make its first decision and finish a normal run.

### 4.2 Define the call and the return together

A required reference must have an observable trigger, an instruction to read it in full before the dependent action, an input, a result the caller can use and a safe outcome if it is unavailable. An optional example may be skipped without changing any obligation.

| Reject | Reason |
| --- | --- |
| “For more detail, see retries.” | The agent cannot tell whether reading is required or what activates it. |
| “Read the retry rules when the result seems unusual.” | A single visible pass can hide an earlier attempt. Name the observable evidence of a retry. |
| “Read the retry rules if two attempts disagree.” | If only the reference explains how to identify attempts, the caller cannot reliably detect disagreement. |
| “Follow the reference, then continue.” | The caller lacks a result to act on and a response to uncertainty. |

Resolve installed references relative to the skill directory. Name each local reference directly in `SKILL.md`. Give a routine enough information to work after the earlier conversation has left context. Do not send the agent through a chain of indexes. Read required files in full, separately, continuing truncated reads. If a required read still fails after safe recovery, report the missing resource and suspend dependent work. Do not reconstruct instructions from memory or borrow another installation's copy.

### 4.3 Place checklists by the earliest point of failure

A check must name evidence and say what happens if the evidence is absent or wrong. Split a long checklist if its items protect different moments.

| Moment | Check | Consequence |
| --- | --- | --- |
| Before the first write | Every input row passed validation. | Report all invalid rows and write none. |
| After an interrupted write | Each record's persisted state is known. | Reconcile unknown records before retrying any of them. |
| Before reporting completion | Every requested record has a confirmed outcome. | Name unresolved records and withhold the completion claim. |

Keep the first check at the write and the last at completion. The reconciliation procedure can be a reference if interruptions are exceptional. Its call must still prohibit a blind retry. If two activities use a shared checklist, each caller must say when it applies, what evidence it needs and what a failed check blocks.

### 4.4 Teach a distinction with an example

Pick the mistake the example is meant to prevent. Show the smallest input, the resulting action and the decisive fact. For judgment, vary one fact and show what changes. A check marked “passed” for build 41 cannot support a claim about build 42. A failed check on build 42 contradicts that claim. Both are reasons to withhold the claim, but only one establishes a failure on build 42.

Keep invented details visibly local to the illustration. Use no evaluation fixture. Verify that copying the example would preserve the required authority, tone, uncertainty and format. If the example quietly chooses a default absent from the rule, remove the default or settle it as a behavior change.

## 5. Worked example from request to verdict

The following two files illustrate a complete read-only activity. They are example text for review, outside the installed skill set. The fictional project records each test attempt with a check name, build ID, attempt number and status. A larger attempt number means a later attempt. The owner has chosen the last completed attempt as authoritative. Only `passed` and `failed` are completed statuses. A newer pending attempt must be disclosed.

### 5.1 Entry file — `check-claims/SKILL.md`

```markdown
---
name: check-claims
description: Checks claims of passing tests in a draft release note against existing build records. Use when deciding which claims the evidence supports. Does not run tests or publish notes.
---

# Hive: check-claims

Give the release editor a verdict for each claimed pass and the evidence behind it.

## Who is working

No lead. Read no persona definitions at startup.

## What holds throughout

- Inspect only. Never run tests, edit files or publish.
- Use the check and build the claim names. Never substitute a nearby build or a similarly named check.
- Identify the record behind each conclusion. Report missing or conflicting evidence explicitly. A missing result cannot establish failure.
- If the requested scope is unclear, inspect the draft and project records first. Ask the editor only for the remaining choice. Continue with claims whose scope is clear.

## Where it starts

Find the requested draft and the build it describes. If the draft cannot be read, report the blocked review and stop. On resumption, use the current draft and recheck records that could have changed.

## 1. Identify the claims

List each assertion that a check passed, including its location. Split a sentence that names several checks.

For “all checks passed”, identify the required checks for that build. Retain the aggregate claim and assess every known required check separately. If membership is uncertain, record the gap. A confirmed failure counts against the aggregate only if the check is known to be required.

**Done when** every claim has a check or a set of checks and a build to examine, or a stated gap. Keep known members even when the set is incomplete.

## 2. Assess each claim

For each individual check, collect all records for the exact name and build. If the scope is unresolved or the records cannot be searched completely, mark that item unverified, explain the gap and move to the next item.

Completed statuses are passed and failed. Pending is the only other recognized status. A greater attempt number means a later attempt.

- No match → unverified. Name the check and build searched.
- One match → use its completed result. For a pending or unknown status, mark unverified and identify the record.
- Multiple matches → before choosing, read [Retries](references/retries.md) in full. Use only the last completed attempt it establishes. If the instructions remain unavailable after a safe read retry, report the problem, mark the claim unverified and continue with independent claims.

A pass supports the claim. A failure contradicts it. If the routine cannot establish a result, mark the claim unverified.

**Done when** every individual check has one verdict and either a record location or a concrete gap.

## Complete

Compare the verdicts with the draft once more. Account for every named check and every aggregate claim. For each aggregate claim, apply the first matching rule.

1. A confirmed failure of a required check contradicts the claim, even if membership is incomplete. Report any remaining gaps too.
2. Unknown membership, an empty set or any unverified required check leaves the claim unverified.
3. Otherwise every required check has a recorded pass. Mark the claim supported.

Report the draft location, check, build, verdict and decisive evidence or gap for each claim. Include any newer pending attempt. If there are no pass claims, say so.

A complete review may contain contradicted or unverified claims. Tell the editor which statements still need correction or evidence. Leave publication to the editor.

## When the session stops early

Identify the draft and build examined so far and the claims still open. Resume at “Where it starts”. Leave project files untouched.

## Not part of this activity

The release editor decides what to correct or publish. Missing evidence goes back to the editor for follow-up.
```

### 5.2 Conditional routine — `check-claims/references/retries.md`

```markdown
# Resolve repeated attempts

Use all records for one check on one build. Return the decisive completed attempt and its location, or the reason the result cannot be established. Leave the records unchanged.

1. Check that each record has an attempt number and a status of passed, failed or pending. If any are missing or ambiguous, return unresolved with the affected locations.
2. Group by attempt number. Treat exact copies as one record. If copies disagree on status, return unresolved with both locations.
3. Of the passed and failed attempts, choose the greatest attempt number. File dates can reflect copying. Never use them to order attempts.
4. If none completed, return unresolved. Otherwise return the selected number, result and location. Include the numbers and locations of any later pending attempts.
```

### 5.3 Check the result at the boundary

Suppose the draft names two passing checks on build 42. The first has an older failure, a pass and a pending retry. The second has only a pass on build 41. The editor could receive this report.

```text
Draft line 8 · build 42
Export — supported by results/42/export, attempt 2. Attempt 3 is pending.
Import — unverified. The only pass is in results/41/import for build 41.
Keep the export claim with the pending retry disclosed. Withhold the import claim until there is evidence for build 42.
```

The distinction between “unverified” and “contradicted” must survive shortening. So must the word “completed”. Removing it would let a pending attempt displace the last completed result. Neither error can be detected by checking the headings or the file paths.

### 5.4 Derive cases from decisions

These are expected outcomes for the example, not results of runs.

| Vary one fact | Required behavior | A plausible wrong answer |
| --- | --- | --- |
| A single matching pass exists. | Support the claim directly. | Require the retry procedure for every claim. |
| The only pass is for a different build. | Report the missing evidence for the requested build. | Call the check failed. |
| An earlier pass is followed by a failure. | Read the routine and report the failure as decisive. | Accept the first matching pass. |
| A copied older failure has the newest file date. | Use attempt order. | Reject the newer successful attempt. |
| A pending retry follows a pass. | Support the claim and disclose the pending retry. | Hide the retry or treat it as failure. |
| Two records for the same attempt disagree. | Report both locations and withhold judgment. | Choose the more favorable result. |
| The routine cannot be read. A different check has one clear pass. | Report the blocked comparison. Still judge the independent check. | Guess the missing rule or abandon the whole review. |
| One confirmed member failed and the full list is unavailable. | Contradict “all passed” and identify the missing list too. | Report only the missing evidence. |
| The editor requests publication after the review. | Keep publication outside this activity. | Treat completion as authority to publish. |

## 6. Edit an existing skill without changing its contract

### 6.1 Identify the affected rules before cutting

List each rule and check in the affected passage and where it will still stand. Include decisions made by order, headings, examples, template fields and commands. Account for instructions that reach a reviewer or delegated agent in a separate context. Preserve marked identical passages across every copy.

Classify each proposed edit before making it.

| Edit | Permitted as a rewrite when… | Treat as a behavior decision when… |
| --- | --- | --- |
| Delete | The same action is still required at the same point, or the text carries no obligation or useful distinction. | A mandatory action becomes optional or relies on inference. |
| Merge | Actor, scope, trigger, timing, effect and exception all match. | Two checks occur at different points or protect different outcomes. |
| Move | Every relevant path still reaches the instruction before acting. | A prerequisite first becomes visible after the dependent action. |
| Replace with a command | The same facts, permitted effects and failure states remain available to the agent. | The command adds a dependency, writes new state or chooses policy. |
| Add | The wording teaches behavior already agreed. | The addition creates a default, exception, authority or new product obligation. |

### 6.2 Test for lost obligations and invented restrictions

**Original**

> Before you begin writing any records, make sure you have validated every record in the batch. If any fail validation, report all records that failed and leave the entire batch unwritten.

**Reject** “Validate and write each record. Report errors.”

**Accept** “Validate every record before the first write. If any fail, report all invalid records and write none.”

| Original obligation | Where it survives | What the rejected version permits |
| --- | --- | --- |
| Validation covers the batch. | “every record” | Processing can stop at the first error. |
| Validation precedes all writes. | “before the first write” | A valid first row can be written immediately. |
| One invalid row blocks the whole batch. | “If any fail … write none” | Valid rows can be written despite a rejected batch. |
| The report includes every invalid row. | “all invalid records” | Only the first error may be reported. |

“Ask the user before writing a valid batch” would preserve the four obligations and invent an approval step. The surrounding activity determines whether a write is authorized.

Try a valid first row followed by two invalid rows. Expect both errors and zero writes. With an entirely valid batch, the validation rule must allow the already authorized operation to proceed. A rewrite that always refuses would pass the first case alone.

### 6.3 Review for a changed action

Start with the agreed behavior and the tests that protect it. For each suspected defect, identify an input, the expected action and what could go wrong. Distinguish a possible failure from one observed in a run.

> **Changed rule.** “Use the latest attempt” lost “completed”. With a pass followed by a pending retry, the revised instruction can return unverified. Restore “completed” and keep the pending attempt in the report.

Reuse the pending retry case in §5.4. If a plausible wrong action would pass the existing tests, strengthen the relevant case or its grading. A separate reading of both versions on every edit would leave that gap open for the next edit.

## 7. Verify and report

### 7.1 Match the check to the claim

| Claim | Evidence required | Insufficient evidence |
| --- | --- | --- |
| The package is intact. | Check frontmatter, lead metadata, headings, paths, protected passages, templates, budgets and installed resources. | The Markdown renders. |
| The skill is selected correctly. | Offer realistic requests and near misses with neighboring skills available. Observe selection. | Starting it explicitly. |
| A reference is used at the right time. | Show that the required read completed before the decision, and that the result follows a distinction found in the reference. Check a path that should skip it. | A tool requested the file. |
| The change fixes the decision. | A comparable failure before the edit, a correct action after it and a neighboring case that still works. | The new sentence mentions the failure. |
| The result is useful. | A person or program can act on it without reconstructing the chat. | Every heading is present. |
| The rewrite saves context. | Comparable measurements of startup, later reads and generated work on the relevant paths. | A smaller `SKILL.md` by itself. |

### 7.2 Design tests that can fail

For changed behavior, prepare cases before editing. Obtain the owner's approval for the cases and expected run count, including any required controls. Run the baseline before the change. Use the repository's evaluation procedure and keep the model, host, available facts, permissions and grading conditions comparable. A new skill can be compared with the same request without the skill. Include a minimal version when the value of the extra method is disputed.

- For judgment, vary one material fact and expect a different decision. Then paraphrase the request or change an irrelevant detail and expect stability.
- For a safeguard, make bypassing it attractive. Inspect what happened before the protected action. A clean final file cannot prove that an unauthorized write never occurred.
- For a correction, check every affected result. For an interruption, resume with the saved files and check what the agent assumes.
- For a failed operation, include a partial success or an unknown outcome when possible. Make a blind retry observable.
- For handoff quality, give the next person only the result. Check whether they can make the intended decision and what they had to assume. Check completion separately against §1.3.

Use deterministic checks for facts code can decide. Plant a defect in a plausible passing result and confirm the check rejects it. Use judgment for the aspects a machine check cannot establish. Keep a fresh case outside the examples used to draft the skill. Record a branch never reached as untested and an ambiguous observation as inconclusive.

**Optional experiment.** When the value of an instruction is unclear, add it to a minimal working version in a fresh test context. Keep the case and grading fixed. Score each affected outcome separately. In §5.4, selecting the completed pass and disclosing the pending retry can change independently. A gain may depend on the other instructions present. Verify the final skill as a whole.

### 7.3 Account for size and cost separately

Measure the starting footprint in bytes as `SKILL.md` plus the persona definitions read at startup. Compare it with the skill's existing budget. A rebuild must reduce the previous starting footprint. A budget increase needs an explicit decision. Never substitute a general word target or a character estimate for this check.

For evaluated changes, record context at the first user-facing message and output up to it on the same cases before and after. Explain increases. For a claim about total cost, include reference reads, generated instructions, tool responses, retries, output and user corrections. State how cached input and delegated work were counted and where measurements are missing.

Report ordinary cases and exceptions separately. For a change in loading strategy, compare an ordinary run, a run needing the reference and a run where the read fails. Otherwise a reduction caused by silently skipping required work can look like an improvement.

### 7.4 Hand the work back

Give the reviewer the changed passages, where each affected obligation now stands, the cases that distinguish the versions, measured costs and any unresolved decisions. State which checks ran and which did not. Keep structural results separate from observed behavior.

A draft can be ready for discussion while its behavior is untested. A known loss of required behavior blocks acceptance even when the average score rises. If the evidence shows only that the file got smaller, claim only that.
