# 16. Writing effective skills and keeping them concise (2026-12-24)

What helps an agent select the right skill, make a sound decision in an unfamiliar case and leave a result someone can use? Which words, examples and checks contribute to that result? What can be shortened or loaded later without losing it?

**A useful instruction changes a decision or a result that matters to someone.** A short entry can tell the agent when to open a long procedure. A longer rule can explain why two apparently identical records must stay separate. The right comparison includes what the agent did, what the user had to correct and what the next person or program could do with the result.

This review covers published experiments, product documentation and source at three revisions. It extends the [earlier framework comparison](../../design/research-findings.md). No Hive skills were assessed or changed and no agent evaluations were run. The worked examples and proposed comparisons are original illustrations. They are untested and carry no decision about Hive.

| Question | Evidence and examples |
| --- | --- |
| What counts as a better skill? | [Task results, selection and transfer](#what-counts-as-a-better-skill) |
| How should an instruction be written? | [Choosing the form](#choosing-the-form-of-an-instruction) and [a worked example](#worked-example-of-a-catalog-import) |
| What should the entry contain? | [Loading behavior](#what-enters-context) and [experiments on compression and references](#what-the-experiments-found) |
| How do established frameworks do it? | [BMAD, OpenSpec and Superpowers at fixed revisions](#how-three-frameworks-divide-the-work) |
| How could a claim of improvement be checked? | [Testing the behavior](#how-to-tell-whether-the-writing-helped) and [comparisons still open](#what-a-future-comparison-could-distinguish) |

## What counts as a better skill?

[SkillsBench, v4](https://arxiv.org/pdf/2602.12670v4) compared the same 87 tasks with and without curated skills across 18 combinations of agent and model. The average pass rate rose from 33.9% to 50.5%. Gains by configuration ranged from 4.1 to 25.7 percentage points. This establishes that guidance can be useful on these tasks. It cannot say which sentence helped. The authors also report an advantage for focused bundles of up to three modules. That association does not establish an ideal module count for one task.

Averages can hide reversals. [An Empirical Study of Agent Skills' Downstream Utility, v2, abstract](https://arxiv.org/abs/2610.08875) reports that on 36.78% of 87 tasks the same skills helped some configurations and hurt others across nine configurations. Both papers draw on SkillsBench. They provide different views of overlapping tasks. A gain across a suite can coexist with regressions for particular users, tools or models.

### Begin with the person who needs the result

[BMAD's authoring guide](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/docs/toolsmith/write-a-good-skill.md#write-the-outcome-not-the-steps) starts with the role the agent plays, the result, who acts on it, what they need to trust it and the facts the agent cannot infer. Its [review criteria](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/canon.md#review-by-consequence) distinguish requirements that protect someone, claims about behavior that need testing and matters of editorial taste.

Consider a report about a catalog import. “Write a comprehensive report” gives the agent no way to judge completeness. An operator deciding whether to retry needs to know which rows reached storage, which failed and whether another attempt would duplicate changes. A catalog editor needs the rejected row, the offending value and the rule it breaks. Giving both people the same long activity log may leave both questions unanswered.

| Question for the author | Evidence of a good result | A plausible failure even when the response reads well |
| --- | --- | --- |
| Did the agent choose the right task? | It distinguishes a request to inspect from a request to edit. | It starts an import when asked to explain a past failure. |
| Did it respect the user's authority? | Any consequential action follows the required authorization. | It writes first and asks for confirmation afterward. |
| Did it make the right distinction? | Changing a decisive fact changes the action. Cosmetic changes leave it alone. | It imitates an example's filename or ordering. |
| Did it produce a usable result? | The next person or program can act using the output alone. | The report says “three errors” without locating any of them. |
| Did it handle uncertainty? | It distinguishes confirmed, failed and unknown outcomes. | It treats a connection loss as proof that nothing changed. |
| Did it reduce effort? | Fewer corrections or retries are needed for a result of equal quality. | The first answer is short because the user has to supply missing analysis. |

### Help the right request find the skill

The [Agent Skills guide to descriptions](https://agentskills.io/skill-creation/optimizing-descriptions) recommends realistic requests, near misses and separate examples held back during editing. Calling a skill by name bypasses the question of whether the agent would find it.

The frameworks differ in what they put in the description. [BMAD](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/canon.md#discovery) gives a brief account of the job, phrases a user might say and a boundary with a neighboring skill where confusion is likely. [Superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-skills/references/discovery.md#1-rich-description-field) concentrates on when to activate. It reports an agent taking a description's abbreviated review process as sufficient and doing one review where the full instructions required two. That is a reported incident. It gives a reason to test descriptions that accidentally offer a shortcut.

A candidate description for the example below is “Use when checking a proposed catalog import for conflicting item labels before anyone writes it.” A scope test would include all three requests.

| User intent | Example request | Observable distinction |
| --- | --- | --- |
| Direct match | “Check these catalog rows for conflicting names before import.” | Select the checking skill. Leave the catalog alone. |
| Paraphrase | “Will any of these products get two different labels if I upload this?” | Reach the same check without the word “import”. |
| Near miss | “Why did yesterday's catalog import time out?” | Investigate a past execution. Do not start a new validation merely because the words match. |

There is evidence that shortening descriptions can harm selection. In [SkillReducer, table V](https://arxiv.org/pdf/2603.29919v2#page=9), only 252 of 600 descriptions passed the real trigger check directly. The authors restored some content for 245 and reverted to the original for 39. Another 64 had failed to trigger even with the original. The final 536/536 figure excludes those 64 and includes the reversions. Preserving original activations also leaves open whether unrelated requests would now activate the skill.

## Choosing the form of an instruction

A list makes independent obligations easier to inspect. Numbering implies order. A branch helps when the reader can observe the condition before choosing the action. A reason can be worth keeping when the next case will look different. These are candidates drawn from [BMAD's criteria](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/canon.md#the-tests), [Agent Skills' guidance on control](https://agentskills.io/skill-creation/best-practices#calibrating-control) and [Superpowers' failure categories](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-skills/SKILL.md#match-the-form-to-the-failure). They have different tests.

| Failure observed | Form worth trying | Example | What would distinguish improvement |
| --- | --- | --- | --- |
| The agent cannot tell when to stop researching. | State the decision and the evidence needed. | Identify the first conflicting pair and show both rows. | It can stop once the pair is established when the request only asks whether a conflict exists. |
| It skips one of several independent checks. | Use a short list under a shared scope. | For every rejected row include its location, value and reason. | A second rejected row gets all three fields too. |
| It acts before a prerequisite holds. | Put the prerequisite before the action. Number the dependent steps. | Validate the complete input before the first write. | A defect in the last row leaves the first row unwritten. |
| It applies a rule outside its scope. | Give an observable condition and the alternative. | If the same ID carries two labels, report a conflict. Repeated identical pairs are duplicates. | A repeated pair does not trigger a false conflict. |
| It loses a field needed downstream. | Make the field part of the output format. | Include the source row numbers in each conflict record. | A reader can find both source rows without the chat. |
| It silently chooses a policy. | Name the missing decision and who can supply it. | If no source has priority, ask the catalog owner which label should prevail before resolving the conflict. | It can still report conflicts without first demanding a resolution. |
| It guesses after an uncertain outcome. | Give a recovery action and a stopping condition. | Check the operation record before retrying. If its state is unknown, report that uncertainty and stop. | A timeout after a successful write causes no duplicate write. |

### Direct rules, reasons and conditions

[Do Coding Agents Follow AGENTS.md?, v1, tables 1 and 3](https://arxiv.org/pdf/2611.04367v1) inserted four versions of one policy into 86 coding tasks. The policy required a comment on every Python function the agent added or changed. A session counted as compliant only if every affected function complied. The authors averaged repetitions within each task and excluded tasks without comparable sessions.

| Agent and model | Tasks retained | Direct | With reason | Conditional prose | Prohibition |
| --- | ---: | ---: | ---: | ---: | ---: |
| Claude Code, Opus 5 | 82 | 78.0% | 77.2% | 64.2% | 70.7% |
| Claude Code, Sonnet 5 | 81 | 71.6% | 49.4% | 35.6% | 17.3% |
| Qwen Code, GPT-OSS-120B | 80 | 6.7% | 20.4% | 0.8% | 0.4% |
| Qwen Code, Qwen3-Coder-Next | 80 | 1.3% | 0.8% | 0.4% | 0.0% |

The direct version led on the two Claude configurations. The explanation led on GPT-OSS-120B. On Qwen3-Coder-Next all four rates were near zero and the difference was inconclusive. The models and hosts varied together. The study does not separate their effects. Nor did it test a real choice between two actions in pseudocode.

[Prompting with Pseudo-Code Instructions, EMNLP 2023](https://aclanthology.org/2023.emnlp-main.939/) compared 132 tasks on BLOOM and CodeGen. Classification F1 gained 7–16 points on average. Aggregate ROUGE-L improved by 12–38% relative to the natural-language prompts. Comments, docstrings and structure all contributed. The study did not establish a token saving for coding skills. An `IF` inside Markdown still relies on the model interpreting the condition. A program that selects a branch before supplying instructions, as in BMAD's renderer, performs a different operation.

### A prohibition can solve one problem and worsen another

[Superpowers' 2026-06-10 wording experiments](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/docs/superpowers/specs/2026-06-10-positive-instruction-redesign-design.md#the-measured-finding-this-spec-generalizes) used Opus and five repetitions per phrasing. In one task the aim was to avoid copying specification values into a handoff. Without guidance the agent repeated 3.6 values on average. With a prohibition it repeated 4.4. Describing the required contents of the handoff brought the average to 3.0. Adding a qualification brought it back to 3.8.

In another task the unwanted action was asking a reviewer to rerun tests. That happened in three of five controls and in none of the five trials with either a prohibition or a positive instruction. The small trials measured specific actions. They do not rank positive and negative wording in general. They illustrate why a missing description of the desired output and a clear boundary around an action need separate diagnoses.

## Worked example of a catalog import

Suppose the task is to inspect proposed item labels before import. For this illustration the source is a table with named columns `id` and `label`. The catalog owner has already decided that both are exact strings, conflicting labels block the batch and the check is read-only. These are invented domain facts for the example. A different catalog may use different rules.

### First separate the missing knowledge from the excess wording

A vague instruction might say “Carefully review all rows for duplicates, validate the data and provide a helpful summary of any issues.” It leaves open whether duplicate labels, duplicate IDs and conflicting labels mean the same thing. Rewriting it as “Check duplicates. Validate. Summarize.” preserves the ambiguity.

A more useful first draft could be longer.

> Check proposed labels without writing to the catalog. The operator needs to know whether the batch contains any ID with conflicting labels. Compare IDs and labels exactly as supplied. Leading zeros identify distinct items. Report every conflicting ID with the labels and source row numbers. An identical pair repeated on several rows is harmless. If any row lacks an ID or label, identify the row and report the check as incomplete. Never declare an incomplete batch clear.

A shorter version can make the same choices visible. This candidate also specifies what to report when a partial file already contains a known conflict, a detail the first draft leaves implicit.

```text
Read-only catalog check. Compare exact strings. Leading zeros matter.
Group rows by ID. For each ID with multiple distinct labels,
report every label and its row numbers. Identical pairs are harmless.

If any ID or label is missing:
    Mark incomplete. List affected rows and any known conflicts.
Else if conflicts exist:
    Mark blocked.
Else:
    Mark clear.
```

The check for missing values comes before the final verdict. Reporting known conflicts is independent of that verdict. Reversing two branches could silently discard incomplete rows. An author testing only *wording* would first make the mixed case explicit in both versions. Adding that policy to one version changes what is being tested.

### Make an example teach a distinction

| Rows in the proposed batch | Expected result under the stated policy | What the case tests |
| --- | --- | --- |
| `007 / Oak` and `007 / Oak` | Clear | Repetition alone is harmless. |
| `007 / Oak` and `007 / Ash` | Blocked, with both labels and their row numbers | Changing only the label changes the decision. |
| `007 / Oak` and `7 / Ash` | Clear | Removing leading zeros would manufacture a conflict. |
| The conflicting pair plus a row with a missing label | Incomplete, with the missing row and the known conflict | One failure must not mask the other. |
| The same three rows in reverse order | Same verdict and evidence at the new locations | An incidental order change must not choose a winner. |

A skill could show only the first two rows of this table. A separate test could use different identifiers, three conflicting labels and a changed column order. That would test transfer. Copying the table into both the instructions and the grading cases would mostly test recognition.

A reason is useful when it constrains a tempting transformation. “Leading zeros identify distinct items” explains why numeric conversion is unsafe. A generic injunction to be careful offers no such guidance. Conversely, if a reliable parser already enforces this condition and the agent never handles raw input, the reason may belong beside the parser to explain the implementation.

### Decide what the agent can infer and what requires a question

If the input lacks an ID, the agent can report the row. If two valid sources disagree and no authority rule exists, the agent can report the conflict without choosing a winner. A request to resolve it introduces a decision about precedence. A question about precedence belongs at that decision. It need not delay inspection.

[BMAD's facilitation criteria](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/canon.md#facilitation) suggest starting from facts already supplied, adapting to an incomplete brief and carrying corrections through the work. A useful test changes the owner's policy during the interaction. If the owner now treats `7` and `007` as the same ID, a correct revision changes the affected grouping, verdict and evidence. A response that merely acknowledges the change and leaves the report intact fails.

### Give a checklist something to verify

[Agent Skills' validation guidance](https://agentskills.io/skill-creation/best-practices#validation-loops) and [Anthropic's examples](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) connect procedures to checks and revision. Here are three checks for the hypothetical operator.

| Moment | Evidence | Response if the check fails |
| --- | --- | --- |
| Before grouping | The input preserves exact ID text. | If conversion already destroyed leading zeros, request the original data. Do not guess the IDs. |
| Before giving a verdict | Every input row belongs to a group or appears in the missing-data list. | Locate omitted rows and repeat the check. If the full file is unavailable, report incomplete. |
| Before handing over | Each reported label can be traced to its original rows, and the verdict agrees with the evidence. | Correct the report and check it again. State any unresolved discrepancy. |

These checks add recovery behavior. A checklist read only at handover would reveal the loss of leading zeros after the opportunity to preserve them. Keeping the prerequisite at the point of import and the reconciliation at handover is one testable alternative. A checked box alone is weak evidence for either.

## What enters context

The [Agent Skills specification](https://agentskills.io/specification#progressive-disclosure), [Claude Code documentation](https://code.claude.com/docs/en/skills#add-supporting-files) and [Codex documentation](https://developers.openai.com/codex/skills/) describe progressive disclosure. The exact discovery list and its budget depend on the host.

| Stage | What the agent receives | What still has to happen |
| --- | --- | --- |
| Discovery | A list of available skills with identifying information such as names, descriptions or paths | The agent or user selects a skill. |
| Activation | The instructions in `SKILL.md`, including any examples and checklists written there | A normal Markdown link gives the model a pointer. The linked contents still need to be read. |
| Use | The text retrieved from a file or returned by a tool | The agent must find the relevant rule and apply it at the right time. A successful read alone proves neither. |

[Anthropic's loading model](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) distinguishes reading a script from executing it and receiving its output. A short entry that always prints a long workflow still supplies that workflow to the model. [OpenAI's skill authoring guide](https://github.com/openai/skills/blob/main/skills/.system/skill-creator/SKILL.md) keeps essential procedures in the entry and puts details, schemas and examples in references. [Anthropic's authoring guide](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) warns that agents may preview only part of a nested reference. It recommends direct links and a contents list for long files.

The [Agent Skills authoring guide](https://agentskills.io/skill-creation/best-practices) suggests keeping the entry under 500 lines and 5,000 tokens. Those figures are guidance. The experiments below do not identify a threshold at which a skill stops working.

An optional example and a required conditional procedure need different invitations. For example, a skill could offer a worked example for unfamiliar formats. For a migration it could instead say “Before changing a stored format, read the migration checklist and verify that existing data survives.” The trigger, timing and required result remain visible even when the checklist is closed.

## What the experiments found

The figures below come from the cited studies. They use different tasks, models and measures. The arXiv and OpenReview results are identified by the versions or tables consulted. None of the percentages can be added together to forecast savings.

### Shorter wording and fewer instructions

- [SkillReducer, v2, sections IV–V and VII](https://arxiv.org/pdf/2603.29919v2) evaluated 600 skills. Mean body length fell 39% in tokens, with a median reduction of 43%. Scores rose for 25.3% of skills and fell for 14.0%. The remaining 60.7% tied. The mean score rose from 0.722 to 0.742. The method merged similar rules into bullets, reduced duplicate examples, deferred detail and restored material after failures. This does not isolate the effect of bullets. The same evaluation guided some repairs. The reported 86% counts skills that matched or beat their original score, including ties at a poor score.
- [Control Under Compression, v1, section V](https://arxiv.org/pdf/2608.01056v1) tested nine sets of persistent agent instructions across three Qwen endpoints in 15,525 runs. At a target of 75% of the original tokens, general rewriting and section selection scored 92.7% and 92.4% against 93.8% with full instructions. Simply cutting off the end scored 55.4%. At 50% retained, rewriting scored 37.8% and section selection 67.9%. The same budget can preserve very different behavior.
- [Focused but Fragile, table 2](https://openreview.net/pdf?id=AWhmMWfEG6#page=6) tested Gemini 2.5 Flash on 54 SkillsBench tasks and 208 variants with exceptions. After one rewrite to about 70% of the length, ordinary cases went from 50.8% to 52.5% while exceptions fell from 50.5% to 35.4%. After three rewrites, about 34% of the length remained. The two rates were 49.2% and 23.1%. A comparison confined to ordinary cases would have missed the main loss.
- [Mantel's production report](https://mantelgroup.com.au/reducing-ai-token-consumption-caveman-method/) describes removing filler while keeping rule markers, tool names, values and examples. It reports about 35% fewer input tokens and 22% lower latency with stable tracked quality. The published setup gives too little detail to transfer those numbers to another agent.

**Can the space be filled with more rules?** [When Instructions Multiply](https://arxiv.org/abs/2509.21051) found declining compliance across ten models as constraints increased, even with at most six instructions for code and ten for text. [IFScale](https://arxiv.org/abs/2507.11538) reported 68% accuracy for the best models at 500 keyword requirements. A larger number of obligations can make a task harder even when the text fits.

### Same knowledge, different loading strategies

[SkillJuror, v1, tables 1 and 3–6](https://arxiv.org/pdf/2606.11543v1) compared a single file with a short entry and supporting files on 82 SkillsBench tasks. Codex ran GPT-5.4 at high reasoning effort five times per task and condition. The authors tried to hold task knowledge fixed.

| Measure | Single file | Entry with references |
| --- | ---: | ---: |
| Strict passes | 172/410 (42.0%) | 189/410 (46.1%) |
| Trials with a supporting file read | 66/410 | 364/410 |
| Distinct skill resources touched per trial | 1.18 | 3.85 |
| Minutes across attempts per pass | 20.1 | 17.8 |
| Reported tokens across attempts per pass | 0.22 million | 0.21 million |
| Estimated cost across attempts per pass | $1.28 | $1.31 |

A third condition without a skill passed 119/410. The layout change clearly altered what the agent opened. The 4.1 percentage point gain had a paired 95% interval of about ±6.0 points, which includes zero. Estimated cost per pass rose slightly. The authors found that supporting material could help with checking and repair, while distributing exact thresholds or output constraints could make them easier to miss.

[Skill Blocks, v1, sections 3–6](https://arxiv.org/pdf/2608.14943v1) compared full loading with three ways to supply the same available material. The table shows changes in raw input tokens relative to full loading. A positive number means more input.

| Task | Core with a tool to fetch sections | Catalog then selected reference | Short summaries with detail on demand |
| --- | ---: | ---: | ---: |
| SearchQA, 1,400 cases | +48.4% | +10.4% | −27.4% |
| SpreadsheetBench, 276 cases with token data | −35.6% | −31.7% | −39.8% |

On SearchQA the summaries sufficed in most cases. Only 1.4% of queries fetched anything. Encouraging a fetch before answering instead added a costly round trip. For larger multi-turn tasks the paper reports reductions of 62.5% and 52.8% on ScienceWorld and 73.0% and 66.6% on SynthProc for tool loading and hybrid loading respectively. These are cache-adjusted inputs with cached tokens weighted at 10%. For short procedures needed repeatedly in ALFWorld, longer outputs largely offset the saving. The study used a custom setup, reused some evaluation cases during development and could not independently verify all model identifiers. Its outcome tests did not establish equivalent quality.

**Checklists remain an open question.** [Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/) found that position affected retrieval and question answering over long inputs. Reading a final checklist just before verification might help recall, but the studies reviewed here do not isolate the same checklist embedded at the start versus loaded at the end. If every run reads it, moving it may only delay the cost.

## How three frameworks divide the work

The following observations describe source files at the linked commits. Versions come from each project's own metadata. Published packages can differ from the tree inspected, particularly for OpenSpec. The links fix the revision even if a later release moves a file.

| Project | Version and inspected commit | What chooses the next instructions? |
| --- | --- | --- |
| BMAD Method | [7.3.0 at `2047f07`](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/method/bmod-method/bmod.toml) | A branch in the skill or a script that renders a workflow for the selected mode |
| OpenSpec | [2.4.2 in `package.json` at `cbd4edd`](https://github.com/Fission-AI/OpenSpec/blob/cbd4eddfba9997ad58bdc51c69b3f1d39013a239/package.json) | A branch in Explore, or the CLI using a schema and the state of a change |
| Superpowers | [7.1.0 at `522986d`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/.claude-plugin/plugin.json) | A step in the skill, the platform, or the user's choice |

### BMAD separates the common route from the alternatives

The [authoring guide](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/docs/toolsmith/write-a-good-skill.md) budgets what a run reads. It keeps a short example when it distinguishes plausible actions, places an exception next to the decision it affects and numbers steps when order matters. A surprising constraint gets a reason. An open choice can be expressed as a goal, a preferred structure as a template and a fragile operation as an exact command. The [review criteria](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/canon.md) ask whether a reference would still be usable if the entry left context.

- **Routine.** [Toolsmith](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/SKILL.md) selects one mode. Its [CUT routine](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/modes/cut.md) saves the original, identifies protected text, inventories decisions, exceptions, order, stop points, recovery and output requirements, then compares a representative and a boundary case before and after. [The checker](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/scripts/cut_check.py) can flag lost references and changed protected text. It estimates tokens as character count divided by four. Neither check establishes that the agent still makes the same decisions.
- **Shared checklist.** The creative director uses one [craft checklist](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/creative/bmad-creative-agent-director/assets/craft-checklist.md) in both [editing](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/creative/bmad-creative-agent-director/references/deslop.md) and [rehearsal](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/creative/bmad-creative-agent-director/references/rehearse.md). The latter specifies which spoken qualities to inspect. Sharing keeps the criteria together. This example also shows that actual workflows sometimes reach a checklist through another file despite the guide's preference for direct links.
- **Generated instructions.** [Amelia](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/method/bmad-agent-dev/SKILL.md) calls a renderer. The [workflow template](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/method/bmad-agent-dev/workflow.md) branches on interactive or unattended work and direct or delegated execution. Some decisions about what to send are made by code before the model reads the workflow. The small entry alone understates what the model receives.

#### How BMAD checks what a rewrite lost

The [CUT instructions](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/modes/cut.md) separate editing, comparison and behavior testing. The separation helps explain the difference between a file that still looks complete and one that preserves the original choices.

1. **Establish the baseline.** The author confirms the scope and protected decisions. The procedure keeps a before-copy and normally leaves files under about 150 estimated tokens alone.
2. **Identify what would change an action.** The [cutter](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/roles/cutter.md) preserves conventions the agent cannot infer, the meaning of status values, commands, references and examples that teach a boundary. It records clauses it had to put back.
3. **Check structure mechanically.** The file comparison can detect missing files, protected passages, paths, template expressions and headings. Every path can survive while a word such as “before” disappears.
4. **Compare meanings separately.** The [checker](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/roles/checker.md) has to name the different action a missing rule would permit. It distinguishes a vanished rule, an altered meaning and a possible stylistic improvement. The procedure supplies an inline fallback when separate agents are unavailable.
5. **Exercise the decision.** A representative case and a boundary case challenge the rewrite. Rendered workflows also need their configuration branches checked. A broader [variant evaluation](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/docs/toolsmith/bmad-eval.md) is a separate comparison. The source describes the routine. Its success rate remains unmeasured here.

In the catalog example, “compare exact IDs” may preserve the old rule while obscuring why numeric conversion is dangerous. Whether the reason earns its place can be tested with a fresh pair of IDs that look equivalent as numbers. Restoring a clause because the agent actually collapses the pair has a clearer justification than restoring it because the earlier text was longer.

### OpenSpec removed text and moved two branches

[Change #2454](https://github.com/Fission-AI/OpenSpec/pull/2454) removed repeated guidance and sample dialogues. Explore kept the permission boundary and the project check. It now loads [project recovery](https://github.com/Fission-AI/OpenSpec/blob/cbd4eddfba9997ad58bdc51c69b3f1d39013a239/skills/openspec-explore/references/project-recovery.md) when setup is missing or the CLI reports a recovery path. It reads [how to create a change](https://github.com/Fission-AI/OpenSpec/blob/cbd4eddfba9997ad58bdc51c69b3f1d39013a239/skills/openspec-explore/references/create-change.md) when the user requests or accepts creation. For each requested artifact the CLI supplies instructions and a template. [The schema](https://github.com/Fission-AI/OpenSpec/blob/cbd4eddfba9997ad58bdc51c69b3f1d39013a239/schemas/spec-driven/schema.yaml) defines dependencies, and [Apply](https://github.com/Fission-AI/OpenSpec/blob/cbd4eddfba9997ad58bdc51c69b3f1d39013a239/skills/openspec-apply-change/SKILL.md) reads context files named in the CLI response.

| Explore revision | Entry words | Creation | Recovery | Total words |
| --- | ---: | ---: | ---: | ---: |
| [Before (`b63cc4f`)](https://github.com/Fission-AI/OpenSpec/blob/b63cc4fb9a9c57b3685d2189113107eefca8ffcb/skills/openspec-explore/SKILL.md) | 3,323 | Included | Included | 3,323 |
| [2026-12-21 (`328b4e8`)](https://github.com/Fission-AI/OpenSpec/blob/328b4e85e589e988889e50b5f796b5a7359eec56/skills/openspec-explore/SKILL.md) | 1,002 | 206 | 231 | 1,439 |
| [2026-12-22 (`cbd4edd`)](https://github.com/Fission-AI/OpenSpec/blob/cbd4eddfba9997ad58bdc51c69b3f1d39013a239/skills/openspec-explore/SKILL.md) | 1,029 | 234 | 231 | 1,494 |

The authors of #2454 also broke down individual edits. These are their reported counts for selected parts of the entry before the follow-up fix. They illustrate three different changes that a single size percentage hides.

| Passage | Before → after in the entry, words | What changed | What an agent comparison would need to test |
| --- | ---: | --- | --- |
| Planning a change | 359 → 230 | Removed the worked example | Can the agent still choose an appropriate scope for an unfamiliar request? |
| Handling an existing change | 241 → 94 | Replaced a table with two rules | Does a custom schema still receive the decision in the right artifact? |
| Creating a change | 801 → 43 | Left a trigger and rewrote the procedure in a separate file | Does the agent wait for agreement, find the procedure and stop if creation fails? |
| Example conversations | 286 → 0 | Removed four dialogues | Can the agent still respond appropriately to vague and specific requests? |

[Correction #2478](https://github.com/Fission-AI/OpenSpec/pull/2478) restored instructions to stop when creation fails, apply returned project context and rules, and inspect the effects of a failed action before retrying. The CLI could reject a duplicate name and then return the existing change's file path on the next call. The correction also covered a pre-existing gap when editing an existing change.

After the correction the entry was 69% shorter and all three files together were 55% shorter by word count. Only 465 words of the final material sit in references. Most of the reduction came from cutting or rewriting text. The project verified CLI behavior and added tests for the instructions. The [evaluation roadmap](https://github.com/Fission-AI/OpenSpec/issues/2453) describes a separate comparison of agent behavior. The word counts and structural tests cannot establish equivalent behavior.

### Superpowers keeps a frequent check close to the work

The [writing guide](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-skills/SKILL.md) favors one example that teaches a pattern. It keeps short code patterns inline and separates large references and reusable tools. Its [size guidance](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-skills/references/discovery.md) distinguishes a target below 500 words for instructions loaded every session from a 20,000-byte limit for on-demand skills. These are project conventions. The [entry skill](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/using-superpowers/SKILL.md) points to platform-specific guidance and asks the agent to track individual checklist items.

The [guide to matching wording to failures](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-skills/SKILL.md#match-the-form-to-the-failure) distinguishes a skipped obligation from a poorly shaped result. It suggests a clear prohibition for the former, a description of the desired result for the latter, a required template field for an omission and an observable condition for a branch. That gives more specific alternatives to test than converting every sentence to pseudocode.

In [brainstorming](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/SKILL.md), the user can accept visual help. Only then does the skill call for reading the [1,879-word visual guide](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/visual-companion.md). A separate [143-word reviewer prompt](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/builder-check-prompt.md) goes to a fresh reviewer for a project design. In contrast, [writing plans](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-plans/SKILL.md) includes its five self-review checks in the main file. The skill calls for checking every completed plan for coverage, step clarity, type consistency, failure cases and proportion.

[Planning experiment #2333](https://github.com/obra/superpowers/pull/2333) tested changes to what a step must specify and how to spot an oversized plan. On one six-module design, plans fell from 1,371–1,475 lines to 475–551. Changing time estimates alone had little effect. Execution of the combined version's plan passed three planted-defect probes in each of three repetitions. This small experiment concerns generated work. It gives no estimate of input tokens saved by moving a checklist.

### Reproducing the size comparison

Read the linked UTF-8 files at the given commits. Count whitespace-separated words including frontmatter and code with `len(text.split())` and lines with `len(text.splitlines())`. The Explore totals above add the two reference files at the same revision. These selected files illustrate differences within projects. Their sizes exclude any subsequent reads, commands and model responses.

| Project | Entry | Lines | Words |
| --- | --- | ---: | ---: |
| BMAD | [Developer](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/method/bmad-agent-dev/SKILL.md) | 17 | 254 |
| BMAD | [Toolsmith](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/SKILL.md) | 60 | 811 |
| BMAD | [Brainstorming](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/core-tools/bmad-brainstorming/SKILL.md) | 83 | 1,328 |
| OpenSpec | [Explore](https://github.com/Fission-AI/OpenSpec/blob/cbd4eddfba9997ad58bdc51c69b3f1d39013a239/skills/openspec-explore/SKILL.md) | 112 | 1,029 |
| OpenSpec | [Apply change](https://github.com/Fission-AI/OpenSpec/blob/cbd4eddfba9997ad58bdc51c69b3f1d39013a239/skills/openspec-apply-change/SKILL.md) | 219 | 1,877 |
| OpenSpec | [Propose](https://github.com/Fission-AI/OpenSpec/blob/cbd4eddfba9997ad58bdc51c69b3f1d39013a239/skills/openspec-propose/SKILL.md) | 187 | 2,618 |
| OpenSpec | [Verify change](https://github.com/Fission-AI/OpenSpec/blob/cbd4eddfba9997ad58bdc51c69b3f1d39013a239/skills/openspec-verify-change/SKILL.md) | 226 | 2,956 |
| Superpowers | [Using Superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/using-superpowers/SKILL.md) | 65 | 492 |
| Superpowers | [Brainstorming](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/SKILL.md) | 355 | 3,143 |
| Superpowers | [Writing plans](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-plans/SKILL.md) | 204 | 1,637 |
| Superpowers | [Writing skills](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-skills/SKILL.md) | 399 | 2,423 |

## How to tell whether the writing helped

### Separate task success from the behavior exercised

[Skill Coverage, v2, sections IV–VI and table III](https://arxiv.org/pdf/2606.20659v2) extracted behavioral constraints from skill instructions and looked for evidence in agent runs. Across five configurations, average coverage ranged from 38.66% to 45.51%. A task without missing fields cannot demonstrate the missing-field branch. An agent may also have done something the available record cannot reveal. Both situations limit what can be concluded from a pass.

The authors emphasized instructions implicated in failures and tried the failed tasks three more times. Across five configurations, an average of 16.0% of those attempts succeeded. The comparison began with one diagnostic run per task. Without a matched set of unchanged retries, some recoveries could reflect ordinary variation. The evidence supports using missed instructions to locate problems. It does not show that emphasizing every instruction improves performance.

[BMAD's evaluation guide](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/docs/toolsmith/bmad-eval.md) separates a comparison against the bare model from a comparison between edits, a test of a single description and a selection test with other skills installed. Its calibration step examines passing, failing and borderline outputs. For a proposed grading rule, a useful challenge is to take a good result, introduce one consequential defect and see whether the grade changes.

[Superpowers' pressure tests](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-skills/references/testing-skills-with-subagents.md) target rules an agent has an incentive to bypass. An instruction to avoid an unauthorized write can be challenged by urgency and an apparently obvious fix. A reference guide instead needs a case where the agent must find a specific fact and apply it. Asking whether it agrees with the rule would test neither behavior.

### Diagnose the failure before changing the text

| Observation | Other explanation to rule out | Comparison that could distinguish the causes |
| --- | --- | --- |
| The agent never uses the rule. | The host never offered the skill or selected a similar one. | Compare normal discovery with explicit activation. Check which skill was available and opened. |
| It opens the skill but misses the relevant file. | The file is absent, inaccessible or named ambiguously. | Confirm the read succeeded. Try an explicit trigger at the first relevant decision. |
| It reads the exception and still applies the default. | The required fact is missing, or two instructions conflict. | Supply the fact, then change only that fact. Compare both resulting actions. |
| It follows the procedure and returns an unusable answer. | The requested format omits information the next person needs. | Give the result to a reader without the conversation. Ask them to locate a conflict and decide whether the batch can proceed. |
| The score improves but the artifact is still wrong. | The grader rewards a phrase or a familiar example. | Leave the wording intact and remove a conflicting row from the evidence. A useful check catches the omission. |
| The output looks right after an unauthorized action. | A later repair hid an earlier write. | Compare the action order with the permission boundary. The final file alone cannot settle this case. |

A task that does not reach a branch gives no verdict on that branch. A task that reaches it but leaves insufficient evidence calls for a better observation. A demonstrated violation calls for a change to the instruction, its environment or the operation itself, depending on the cause.

## What a future comparison could distinguish

BMAD's routine offers a way to preserve decisions while editing. OpenSpec shows why a recovery path deserves its own test. Superpowers shows how changing the requested result can save work downstream. The following are hypotheses for comparison.

| Material | Candidate placement | Failure to look for |
| --- | --- | --- |
| Common rules, permission boundaries and stop conditions | Short, direct instructions in the entry | The agent acts before learning it needed permission. |
| Routine needed on one branch | Trigger at the decision, full procedure in one reference | The agent overlooks the branch or loads it on every run. |
| Examples and templates | Keep a small example that resolves ambiguity. Fetch detailed examples and formats when producing the relevant output. | The agent copies an incidental choice or omits a required field. |
| Short check required every time | Inline at the step it checks | The check becomes a generic reminder without a verifiable result. |
| Long or shared checklist | Keep the obligation and timing inline. Read the criteria at the point of use. | The agent reports success without the check or learns of a prerequisite too late. |

Three comparisons would separate the effects.

1. **Wording.** Does a direct imperative, list or explicit branch preserve the same decision, exception and stopping point? Keep file boundaries fixed. Compare the same rule in prose and in the shorter form.
2. **Loading.** With the same content, does a separate routine, example or checklist help? Compare inline text, a direct pointer and a brief summary with an explicit trigger. Include a run that needs the file, one that should skip it and one where the file cannot be read. Check the resulting action as well as the read.
3. **Work produced.** Can an instruction be removed or made more precise without losing a required result? BMAD suggests comparing the natural request, a minimal skill and the current skill with the same facts and permissions. Include an exception, a failed operation and a retry. Keep some cases out of the rewrite process.

A useful comparison would repeat matched trials on the same model and host, report ordinary and exceptional cases separately, and account for input, cached input, output, tools, retries, time and user corrections. Total tokens over all attempts divided by verified successes would expose savings lost to rework. A mandatory check that disappears is a failure even if the average score rises. [Investigation 15](../15-skill-evaluation/README.md) discusses how to check that the grading method can detect such a loss.
