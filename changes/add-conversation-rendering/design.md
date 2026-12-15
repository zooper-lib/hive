# Add conversation rendering: design

## Decisions

### A block scanner, not paragraph splitting

The prototype split replies at empty lines, which would cut a code block or a list item with empty lines in it. `conversation.tsx` reads a reply as Markdown blocks: fenced code (backticks or tildes), headings, tables, quotes, lists and their items, paragraphs. An attribution is looked for only at the start of a paragraph, a quote or a list item, never inside code. The recognised forms are those of the prototype in `13-visual-presentation/2-design-questions/hive-look`, without the kind suffix of round 1: optional quote marker, optional list marker, optional bold, `Name (Role)`, colon. Name and role must match a persona definition.

### The parts cover the reply exactly

The scanner yields parts whose source text, put back together with the attribution prefixes, is the reply byte for byte. Plain parts keep their source unchanged, so a run of them is drawn by one `Markdown` element from the original text, which keeps lists, numbering, tables, code and links as Claude Code's own Markdown element draws them. A list is split into items only around an attributed item; the items before and after keep their original markers, so a numbered list keeps its numbers.

The test corpus is the 154 reply blocks of the recorded persona runs (`hive-reliability-evidence/7-persona-behavior/runs`), copied into `tests/presentation` as a fixture, together with constructed cases for each block kind.

### Drawing a reply

A reply block with at least one aside is drawn wholly by the module (D82): plain runs as `Markdown`, indented as Claude Code indents a reply; an aside as a box with a `quote` border in the persona's colour, the name in bold in the normal text colour, the role with `dimColor` from 60 columns up, the contribution as `Markdown`. Consecutive asides form one group. One empty line between groups, not two (the prototype doubled it).

A block without an aside, and a block with `isSummary`, is answered with `next(e)` unchanged. No hook call ever hands Claude Code altered props, so every failure leaves the whole reply drawn natively (fallback findings, D82).

### While a reply is written

Claude Code offers no hook for a block still being written (investigation, prior art). A reply streams as Claude Code draws it and is redrawn once its block is complete. The acceptance check observes that nothing is lost or repeated at the switch.

### Surfaces

As for the band: drawn only on surfaces where it was established, held as a list in the module.

## Findings

## Open Questions

None
