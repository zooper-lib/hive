# Third-party notices

What Hive took over from other projects, and the license notices that go with it. The two parts serve different purposes: the notices meet what a license requires, and the origin record helps to maintain adapted material and to compare it with later versions of its source. An entry in the origin record does not say that a notice was required for it.

## License notices

### BMAD-METHOD

From [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD), the [license](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/LICENSE) at revision `2047f07bc848a1f92fa28790237092cf3d260427`, unchanged. The two documents it refers to, at the same revision: [CONTRIBUTORS.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/CONTRIBUTORS.md) and [TRADEMARK.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/TRADEMARK.md).

```text
MIT License

Copyright (c) 2025 BMad Code, LLC

This project incorporates contributions from the open source community.
See [CONTRIBUTORS.md](CONTRIBUTORS.md) for contributor attribution.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

TRADEMARK NOTICE:
BMad™, BMad Method™, and BMad Core™ are trademarks of BMad Code, LLC, covering all
casings and variations (including BMAD, bmad, BMadMethod, BMAD-METHOD, etc.). The use of
these trademarks in this software does not grant any rights to use the trademarks
for any other purpose. See [TRADEMARK.md](TRADEMARK.md) for detailed guidelines.
```

## Origin record

An entry stands here for a passage taken over closely, and for an identifiable concept, procedure or component that Hive adopts in substance or adapts in its own words. General inspiration and incidental similarity get none. Whoever adopts or adapts such material adds the entry in the same piece of work. Material adopted before 2026-12-29 is recorded in [docs/design/research-findings.md](docs/design/research-findings.md), which is no longer written.

### BMAD-METHOD, BMAD Toolsmith 7.3.0

Revision `2047f07bc848a1f92fa28790237092cf3d260427`, folder `skills/toolsmith/bmad-toolsmith/`, MIT.

| Hive file | Source | What was taken, and how it was changed |
| --- | --- | --- |
| [docs/authoring-standard.md](docs/authoring-standard.md) | [roles/checker.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/roles/checker.md), [canon.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/canon.md) | Under "When you word it": the list of what plainer words replace, from `shorter_wordings` of the checker, and "Prefer literal actions, domain terms and stable names", from test 10 of the canon. Joined into one instruction; the limit to five passages and the canon's remark on voice are left out |
| [.agents/skills/skill-authoring/references/first-read.md](.agents/skills/skill-authoring/references/first-read.md) | [lenses/lens-cold-consumer.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/lenses/lens-cold-consumer.md) | Taken closely: the reading as an agent on a cold session, the situations, following only what the skill says to load, the six things to catch, quoting the line and naming the failure, the list of files read. Changed: situations of Hive, their number not fixed; names and placeholders in place of `{variable}`; what is withheld is described by its kind. Added: the read-only boundary, prior knowledge. Left out: reading every reachable file, the return format |
| [.agents/skills/skill-authoring/references/comparison.md](.agents/skills/skill-authoring/references/comparison.md) | [roles/checker.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/roles/checker.md), [modes/cut.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/modes/cut.md) | Taken closely: assuming a loss, walking the old text sentence by sentence, a loss only where a different action can be named, dropped reasons, changed meaning apart, testing a long list again, editing nothing; two situations replayed against both copies, reading the old version again without a separate reader, restoring as the shortest literal sentence. Narrowed: restatements and illustrations are judged by what they contribute. Added: new obligations and restrictions, strength, who decides, how conditions combine, moved prerequisites, differences nobody agreed. Left out: the return format, the threshold of five |
| [.agents/skills/skill-authoring/SKILL.md](.agents/skills/skill-authoring/SKILL.md) | [modes/edit.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/modes/edit.md), [lenses/lens-craft.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/lenses/lens-craft.md), [modes/review.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/modes/review.md), [lenses/review-triage.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/lenses/review-triage.md), [roles/cutter.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/roles/cutter.md), [modes/cut.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/modes/cut.md), [ship.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/2047f07bc848a1f92fa28790237092cf3d260427/skills/toolsmith/bmad-toolsmith/ship.md) | Taken closely or in substance: respecting the scope, following the affected paths, reconsidering how the outcome is achieved, checking what relies on a part, asking for the concrete failure; tracing the decision each step serves, length and repetition as clues, the simplest alternative and its effect; tracing a request through to the result; each candidate as an unverified claim, grouping by cause, leading with a removal; what to preserve, leaving a lean text unchanged, no added behavior; the baseline before the first edit, what to list before cutting, nothing committed; an evaluation offered and not run unasked; a check in proportion. Changed: consumers, exact forms and checks are Hive's; three outcomes in Hive's words; its kinds of edit in place of the routes; the baseline is a commit or a copy. Left out: levels, lenses, scripts, severity, return formats, the approval of a plan before writing |
