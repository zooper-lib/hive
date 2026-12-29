# Evaluating an improvement

For preparing a proposal for evaluation runs, carrying out approved runs and reading their results. The conditions stand in [AGENTS.md](../../../../AGENTS.md#checks), the procedure in the [evaluation guide](../../../../evals/README.md), and how a case and a comparison are designed in [Testing Hive](../../../../docs/testing.md). Read there what your step needs. Build no procedure or tool of your own.

**Work inside a change** is evaluated as that change's design, plan and implementation say, and not beside them.

## Propose

1. **Name what is to be shown:** the required behavior the revision could have damaged, and the improvement it was meant to bring.
2. **Find the cases:** `python3 evals/run.py list <skill>`. Read the assertions of those that come near. A case counts only for behavior whose loss it could have detected.
3. **Say what is not covered,** as far as it applies: the behavior or the improvement without coverage; the wrong behavior a case would have to detect; the conditions that distinguish it; whether an existing case could be extended or a new one is needed; which improvements depend on it. You do not write or change cases and checks: this goes into the change or the defect resolution it belongs to.
4. **Show the effort before you ask:** the cases, the runs in total across cases, repetitions and versions, and the control of the automatic memory if the installed Claude Code has none.

An approval covers the runs it names and no others. You may ask for it together with the authorization of a correction, as two decisions that can be answered separately.

## Carry out approved runs

- The earlier version is the baseline you kept, given to the runner with `setup --plugin <dir>`. For a commit, unpack it outside the repository: `git archive <commit> plugin | tar -x -C <folder>`.
- Keep everything but the instructions the same in both versions: case, model, effort, permissions and grading.
- Record the results where the repository records them, failures and invalid runs included.

## Read the results

Answer two questions, each with its evidence:

- **Is the required behavior preserved?**
- **Did the improvement come about?** Compare what it was for: the quality of decisions and results, needless investigation, generated work, tool calls, questions to the user, effort. That the existing cases pass does not answer this.

Keep apart what was measured, what reading shows, what you expect and what stays uncertain.

If a run shows a regression, no effect or a surprise, look for the cause in proportion, reconsider the improvement, and correct what you are authorized to correct. Prepare a proposal for anything beyond that, further runs included, and start none.
