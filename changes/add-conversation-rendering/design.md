# Add conversation rendering: design

## Decisions

### A block scanner, not paragraph splitting

The prototype split replies at empty lines, which would cut a code block or a list item with empty lines in it. `conversation.tsx` reads a reply as Markdown blocks: fenced code (backticks or tildes), headings, tables, quotes, lists and their items, paragraphs. An attribution is looked for only at the start of a paragraph, a quote or a list item, never inside code. The recognised forms are those of the prototype in `13-visual-presentation/2-design-questions/hive-look`, without the kind suffix of round 1: optional quote marker, optional list marker, optional bold, `Name (Role)`, colon. Name and role must match a persona definition.

### The parts cover the reply exactly

The scanner yields parts whose source text, put back together with the attribution prefixes, is the reply byte for byte. Plain parts are drawn from their source, changed only in the numbers and the indentation the next section names, so a run of them is drawn by one `Markdown` element from the original text, which keeps lists, numbering, tables, code and links as Claude Code's own Markdown element draws them. A list is split into items only around an attributed item.

The test corpus is the 77 reply blocks of the recorded persona runs (`hive-reliability-evidence/7-persona-behavior/runs`), copied into `tests/presentation` as a fixture, together with constructed cases for each block kind.

### What stays native, and why

Preservation comes first, and a fallback is as narrow as its established reason (D84). What Claude Code's terminal draws natively was observed for this (2.1.347, `3-implementation/conversation/native-markdown.txt` in the evidence folder):

| Claude Code draws | So |
| --- | --- |
| A list numbered on from its first number, whatever the other items say (1. 1. 1. is shown as 1, 2, 3) | Items after a division are drawn with the number they would have had; an attributed item keeps its number beside the aside |
| Reference links as written, target and all, in a reply as in a part of it | Nothing is lost by dividing; no fallback. The desktop app and VS Code do resolve them (observed by the owner). There each part is given the targets its links name, because it is drawn by itself, and a part of nothing but targets is left out |
| Further paragraphs of an item indented under its text | A contribution inside an item is drawn at that indentation, and so is what follows it in the item |
| Numbered lists inside an item with letters (a, b), one level deeper with roman numerals | Drawn apart from their item they would show other markers. An item stays whole when a numbered list in it would be separated from it |

An item also stays whole when the contribution in it stands inside a quote, because what follows would lose its place behind the quote's bar, and when the item's own first line is already a quote or another item that holds the contribution, because its marker would be lost. In each case the one item is left as written and the other contributions of the reply are still asides.

### Drawing a reply

A reply block with at least one aside is drawn wholly by the module (D82): plain runs as `Markdown`, indented as Claude Code indents a reply; an aside as a row of a filled column in the persona's colour, one cell wide (Findings in `tasks.md`), and the contribution, the name in bold in the normal text colour, the role with `dimColor` from 30 columns up (D86), the contribution as `Markdown`. One empty line stands between any two parts, also between two asides (D85).

A block without an aside, and a block with `isSummary`, is answered with `next(e)` unchanged. No hook call ever hands Claude Code altered props, so every failure leaves the whole reply drawn natively (fallback findings, D82).

### While a reply is written

Claude Code offers no hook for a block still being written (investigation, prior art). A reply streams as Claude Code draws it and is redrawn once its block is complete. The acceptance check observes that nothing is lost or repeated at the switch.

### Surfaces

As for the band: drawn only on surfaces where it was established, held as a list in the module: the terminal, the desktop app and the VS Code extension.

## Findings

## Open Questions

None
