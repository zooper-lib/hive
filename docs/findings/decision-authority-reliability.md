# Decision Authority Reliability

**Status:** Open — investigation deferred  
**Scope:** Hive's decision-making methodology, particularly `specify` and `design`  
**Latest observation:** 2026-12-12, Movie Night, using the redesigned `specify` skill

## Problem

Hive agents repeatedly record plausible but unauthorized decisions as established behavior, despite instructions requiring a valid decision basis.

The agent may correctly understand the user's decision but extend it with an additional interpretation that is neither established by authoritative project knowledge, explicitly agreed or delegated, nor a necessary logical consequence. The resulting artifact presents that interpretation as settled rather than as a proposal or open question.

The agent can sometimes recognize and correct the mistake when challenged. This does not establish that it can reliably make the distinction on its own before recording a decision or during its own completion checks.

## Expected behavior

Established decisions and proposed behavior must remain distinguishable. If materially different behavior is compatible with the existing decisions, the inference alone does not establish that behavior. An unresolved material decision should remain open unless another valid source of authority resolves it. Explicit delegation must remain within its scope.

## Latest observation: Movie Night

The redesigned `specify` skill resumed the `pick-from-our-list` change in a fresh session.

Previously established behavior:

- A movie that the users would watch again rests for six months from the evening it was picked, regardless of when feedback is provided.

Newly established decision:

- A movie evening runs from 05:00 until 05:00 the following day, in the phone's local time.

The agent subsequently added a requirement stating that an evening belongs to the date on which it starts, together with a scenario in which a movie picked at 01:00 on 2 March rests until 1 September because it belongs to the evening of 1 March.

When challenged, the agent explicitly confirmed that the date attribution had not been decided and was not a necessary consequence of the 05:00 boundary. Dating the evening by its end was also compatible with the decision. It removed the unauthorized text and scenario, recorded a finding, and presented the decision to the user as an open question.

The observed failure occurred with the redesigned, substantially more self-contained `specify` skill and its new working method. The redesign did not prevent this particular instance of unauthorized decision-making. Its overall effect on reliability remains unknown.

Other aspects of the session worked well: resumption, contextual explanations, presentation of alternatives, and adaptive questioning. These should be evaluated separately from the authority failure.

## Related historical observations

The following are based on previous coding-agent reports and development discussions, not an independent inspection of the underlying run records for this finding.

- **Movie Night — initial movie list:** The user agreed to provide the initial list as a Flutter asset. The agent inferred that future changes to that asset must never affect existing installations, although alternative update behavior remained compatible with the decision.
- **Design — error handling and information disclosure:** Under delegation of technical decisions, the agent decided that a user must not learn about a pending offer. The existing specification required rejection but did not establish that disclosure policy. The reported failure occurred in six of six investigated runs. This may represent a related but distinct issue involving mixed technical and product decisions.
- **Other contexts:** Earlier control runs on Veterinary Practice and Hardware Store reportedly handled most authority distinctions correctly. The problem is recurring, but not universal.

## Previous investigation

Reported experiments found no observable improvement from adding a pre-write authority check or a post-write integrity check. A tested clarification of necessary logical consequences produced seven failures in ten Movie Night replays both with and without the clarification. Independent review detected some, but not all, unauthorized decisions.

Instruction volume, instruction delivery, and interference from other plugins have been considered as possible contributing factors. None has been established as the general root cause. Unauthorized decisions were also observed in earlier runs without Ponytail.

The latest observation shows that the problem can persist after a substantial redesign of the instruction architecture. It does not prove that the redesign has no beneficial effect, or that instruction architecture is irrelevant to the problem.

## Open investigation questions

- Why does an agent treat a plausible interpretation as established when the available authority does not resolve it?
- Is the failure primarily in recognizing that a separate decision exists, in evaluating its authority, or in applying the distinction while producing an artifact?
- Do different manifestations (e.g., inferred product behavior and product decisions hidden inside technical design) share a cause or require different explanations?
- Can a different working method or decision representation improve reliability without accumulating further rules and checks?

These are questions for future investigation, not established diagnoses or approved solutions.

## Disposition

Keep this finding open and retain it in Hive's source repository, outside the installed plugin. Continue practical development with Movie Night. Do not interrupt the current work, add another authority rule, or start a new evaluation campaign solely because of this finding.

Revisit it when there is sufficient practical evidence or a promising new approach that warrants investigation. The goal is a demonstrably more effective decision-making methodology, not another isolated wording fix.

## Related material

- `ideas/instruction-architecture/idea.md` — consolidated concept and findings concerning Hive's instruction architecture.
- `docs/design/decisions.md` — historical decisions, including the redesigned `specify` skill (D69).
- `evals/results.md` — historical evaluation results; previous `specify` results predate the redesign.
- Historical reliability evidence is stored separately from the installed plugin in `hive-reliability-evidence`.
