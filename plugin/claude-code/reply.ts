import type { Persona } from './personas'

/**
 * A piece of a reply. `source` is what the model wrote: all sources, joined, are the reply. `text` and `body`
 * are what is drawn, `indent` columns in when it stands inside a list item. `number` is the marker of the
 * numbered item a contribution opens.
 */
export type Part =
  | { type: 'text'; source: string; indent: number; text: string }
  | { type: 'aside'; source: string; indent: number; persona: Persona; body: string; number?: string }

type Known = ReadonlyMap<string, Persona>
type Aside = { persona: Persona; body: string; number?: string }
/** The lines `from` up to, not including, `to`, and what is drawn for them. */
type Piece = { from: number; to: number; indent: number; lines: readonly string[]; aside?: Aside }
type Block = { kind: 'paragraph' | 'quote' | 'item' | 'empty' | 'other'; from: number; to: number }

const FENCE = /^ {0,3}(?:(`{3,})[^`]*|(~{3,}).*)$/
const HEADING = /^ {0,3}#{1,6}(?:\s|$)/
const RULE = /^ {0,3}(?:(?:\*[ \t]*){3,}|(?:-[ \t]*){3,}|(?:_[ \t]*){3,})$/
const QUOTE = /^ {0,3}> ?/
const ITEM = /^( {0,3})([-*+]|\d{1,9}[.)])([ \t]+|$)/
// What makes the lines above it a heading or the header of a table.
const UNDERLINE = /^ {0,3}(?:=+|-+)[ \t]*$/
const TABLE = /^ {0,3}\|?[ \t]*:?-+:?[ \t]*(?:\|[ \t]*:?-+:?[ \t]*)*\|?[ \t]*$/
// `[label]: target`, what a link written `[words][label]` or `[label]` leads to.
const TARGET = /^ {0,3}\[([^\]]+)\]:[ \t]*\S/
// A numbered item at any depth, also behind a quote mark.
const NUMBERED = /^[\s>]*\d{1,9}[.)](?:\s|$)/
// `Name (Role):`, `**Name (Role):**` or `**Name (Role)**:`. Without the colon it is a sentence about the persona.
const ATTRIBUTION = /^ {0,3}(\*\*|)([^\s*(][^*(]*) \(([^()]+)\)(?::\1|\1:)[ \t]*/

const isEmpty = (text: string) => /^[>\s]*$/.test(text)

/**
 * A reply as text and asides, or undefined when it holds no contribution of a persona and is left to Claude
 * Code. Read as Markdown blocks, so that nothing inside code is taken for an attribution and no code, table
 * or list item is cut. A contribution ends with its block; what follows is not attributed to anyone.
 */
export function partsOf(reply: string, known: Known): Part[] | undefined {
  const lines = reply.split('\n')
  const parts: Part[] = []
  for (const { from, to, indent, lines: drawn, aside } of piecesOf(lines, known)) {
    const end = to < lines.length ? '\n' : ''
    const source = lines.slice(from, to).join('\n') + end
    const text = drawn.join('\n') + end
    const last = parts.at(-1)
    if (aside) parts.push({ type: 'aside', source, indent, ...aside })
    else if (last?.type === 'text' && (last.indent === indent || isEmpty(text))) {
      last.source += source
      last.text += text
    } else parts.push({ type: 'text', source, indent, text })
  }
  return parts.some(part => part.type === 'aside') ? parts : undefined
}

/** Whether a part shows anything: what stands between two contributions is often only an empty line. */
export const isShown = (part: Part): boolean => part.type === 'aside' || !isEmpty(part.text)

const labelOf = (line: string) => line.match(TARGET)?.[1]?.trim().toLowerCase()

/** The link targets a reply names, by label. The first of a label counts, and none inside code does. */
function targetsIn(lines: readonly string[], found = new Map<string, string>()): Map<string, string> {
  for (const { kind, from, to } of blocksOf(lines, new Map())) {
    const own = lines.slice(from, to)
    if (kind === 'quote') targetsIn(own.map(line => line.replace(QUOTE, '')), found)
    if (kind === 'item') targetsIn(contentOf(own), found)
    if (kind !== 'paragraph') continue
    for (const line of own) {
      const label = labelOf(line)
      if (label === undefined) break
      if (!found.has(label)) found.set(label, line.trim())
    }
  }
  return found
}

/**
 * The parts for a surface that resolves such links: each part is drawn by itself, so it gets the targets its
 * links name and that stand in another part. A part of nothing but targets shows nothing and is left out.
 */
export function withTargets(reply: string, parts: readonly Part[]): Part[] {
  const targets = targetsIn(reply.split('\n'))
  if (targets.size === 0) return [...parts]
  const complete = (text: string) => {
    const own = targetsIn(text.split('\n'))
    const named = new Set([...text.matchAll(/\[([^\]]+)\]/g)].map(([, label = '']) => label.trim().toLowerCase()))
    const missing = [...targets].filter(([label]) => named.has(label) && !own.has(label)).map(([, line]) => line)
    return missing.length > 0 ? `${text.trimEnd()}\n\n${missing.join('\n')}` : text
  }
  const isSeen = (part: Part) => part.type === 'aside' || part.text.split('\n').some(line => !isEmpty(line) && labelOf(line) === undefined)
  return parts.filter(isSeen).map(part => (part.type === 'aside' ? { ...part, body: complete(part.body) } : { ...part, text: complete(part.text) }))
}

function piecesOf(lines: readonly string[], known: Known, isQuoted = false): Piece[] {
  // The numbered list the blocks stand in. Claude Code counts on from its first number, whatever the other
  // items say. Once a list is divided, its items are given the numbers they would have had.
  let list: { sign: string; next: number; isDivided: boolean } | undefined
  return blocksOf(lines, known).flatMap(({ kind, from, to }): Piece[] => {
    const own = lines.slice(from, to)
    const whole = { from, to, indent: 0, lines: own }
    if (kind === 'empty') return [whole]
    if (kind !== 'item') list = undefined
    if (kind === 'quote') return piecesOfQuote(whole, known)
    if (kind === 'paragraph') return [{ ...whole, aside: asideOf(own, known) }]
    if (kind === 'other') return [whole]

    const [, , marker = ''] = own[0]?.match(ITEM) ?? []
    const sign = marker.slice(-1)
    if (list?.sign !== sign) list = { sign, next: Number.parseInt(marker, 10), isDivided: false }
    const number = list.next++
    const item = { ...whole, lines: list.isDivided && number >= 0 ? renumbered(own, number) : own }
    const pieces = piecesOfItem(item, number >= 0 ? `${number}${sign}` : undefined, known, isQuoted)
    if (pieces.some(piece => piece.aside)) list.isDivided = true
    return pieces
  })
}

function piecesOfQuote(quote: Piece, known: Known): Piece[] {
  const inner = piecesOf(quote.lines.map(line => line.replace(QUOTE, '')), known, true)
  if (!inner.some(piece => piece.aside)) return [quote]
  return inner.map(piece => ({ ...piece, from: quote.from + piece.from, to: quote.from + piece.to, lines: piece.lines.map(line => (line === '' ? '>' : `> ${line}`)) }))
}

/** An item that opens with a contribution, or one that holds a contribution further down, or the item whole. */
function piecesOfItem(item: Piece, number: string | undefined, known: Known, isQuoted: boolean): Piece[] {
  const content = contentOf(item.lines)
  const aside = asideOf(content, known)
  if (aside) return [{ ...item, aside: { ...aside, ...(number ? { number } : {}) } }]

  const inner = piecesOf(content, known)
  const at = inner.findIndex(piece => piece.aside)
  const first = inner[at]
  if (!first) return [item]
  const rest = inner.slice(at)
  // What is left as written here could not be drawn apart from its item: a quote's bar would stand elsewhere,
  // an item would lose its marker, and a numbered list inside an item has letters.
  if (isQuoted || first.from === 0 || rest.some(piece => piece.aside?.number ?? (!piece.aside && piece.lines.some(line => NUMBERED.test(line))))) return [item]
  const offset = offsetOf(item.lines[0] ?? '')
  return [
    { ...item, to: item.from + first.from, lines: item.lines.slice(0, first.from) },
    ...rest.map(piece => ({ ...piece, from: item.from + piece.from, to: item.from + piece.to, indent: offset + piece.indent })),
  ]
}

function asideOf(lines: readonly string[], known: Known): Aside | undefined {
  const [first = '', ...rest] = lines
  const found = first.match(ATTRIBUTION)
  const persona = known.get(found?.[2] ?? '')
  if (!found || !persona || persona.role !== found[3]) return undefined
  const body = [first.slice(found[0].length), ...rest].join('\n').trim()
  return body === '' ? undefined : { persona, body }
}

function blocksOf(lines: readonly string[], known: Known): Block[] {
  const blocks: Block[] = []
  for (let from = 0; from < lines.length; from = blocks.at(-1)?.to ?? lines.length) {
    const line = lines[from] ?? ''
    if (FENCE.test(line)) blocks.push({ kind: 'other', from, to: endOfFence(lines, from) })
    else if (line.trim() === '') blocks.push({ kind: 'empty', from, to: from + 1 })
    else if (HEADING.test(line) || RULE.test(line)) blocks.push({ kind: 'other', from, to: from + 1 })
    else if (QUOTE.test(line)) blocks.push({ kind: 'quote', from, to: endOfText(lines, from, next => QUOTE.test(next)) })
    else if (ITEM.test(line)) blocks.push({ kind: 'item', from, to: endOfItem(lines, from) })
    else {
      const isAside = asideOf([line, '.'], known) !== undefined
      // Nobody's words are put under the name of whoever spoke on the line above.
      const to = endOfText(lines, from, () => false, next => isAside && asideOf([next, '.'], known) !== undefined)
      const isMore = UNDERLINE.test(lines[to] ?? '') || lines.slice(from + 1, to).some(next => UNDERLINE.test(next)) || TABLE.test(lines[from + 1] ?? '')
      blocks.push({ kind: isMore ? 'other' : 'paragraph', from, to })
    }
  }
  return blocks
}

const interrupts = (line: string) =>
  FENCE.test(line) || HEADING.test(line) || RULE.test(line) || QUOTE.test(line) || /^ {0,3}(?:[-*+]|1[.)])[ \t]+\S/.test(line)

/** The end of a paragraph or a quote: an empty line, or another block. */
function endOfText(lines: readonly string[], from: number, isPart: (line: string) => boolean, isNext: (line: string) => boolean = () => false): number {
  let to = from + 1
  for (; to < lines.length; to++) {
    const line = lines[to] ?? ''
    if (line.trim() === '' || isNext(line) || (interrupts(line) && !isPart(line))) break
  }
  return to
}

function endOfFence(lines: readonly string[], from: number): number {
  const [, backticks, tildes] = lines[from]?.match(FENCE) ?? []
  const open = backticks ?? tildes ?? ''
  const close = lines.findIndex((line, at) => at > from && line.trim().length >= open.length && /^ {0,3}\S/.test(line) && [...line.trim()].every(sign => sign === open[0]))
  return close === -1 ? lines.length : close + 1
}

/** Where the text of a list item begins, in columns. */
function offsetOf(line: string): number {
  const [, indent = '', marker = '', space = ''] = line.match(ITEM) ?? []
  return indent.length + marker.length + (space.length === 0 || space.length > 4 ? 1 : space.length)
}

/** A line with spaces in place of the tabs it is indented with. */
const spaced = (line: string) => line.replace(/^[ \t]+/, space => [...space].reduce((all, sign) => all + (sign === '\t' ? ' '.repeat(4 - (all.length % 4)) : sign), ''))
const indentOf = (line: string) => spaced(line).length - line.trimStart().length

/** The end of a list item, without the empty lines after it. */
function endOfItem(lines: readonly string[], from: number): number {
  const offset = offsetOf(lines[from] ?? '')
  let to = from + 1
  for (let at = to; at < lines.length; at++) {
    const line = lines[at] ?? ''
    if (line.trim() === '') continue
    const isAfterGap = at > to
    if (indentOf(line) < offset && (isAfterGap || interrupts(line) || ITEM.test(line))) break
    to = at + 1
  }
  return to
}

/** The text of a list item, without its marker and indentation. */
function contentOf(lines: readonly string[]): string[] {
  const [first = '', ...rest] = lines
  const offset = offsetOf(first)
  return [first.slice(offset), ...rest.map(line => spaced(line).slice(Math.min(offset, indentOf(line))))]
}

/** A numbered item with another number, and its other lines as far in as before. */
function renumbered(lines: readonly string[], number: number): string[] {
  const [first = '', ...rest] = lines
  const opening = first.replace(/\d+/, String(number))
  const offset = offsetOf(opening)
  const content = contentOf(lines)
  return opening === first ? [...lines] : [opening, ...rest.map((line, at) => (line.trim() === '' ? line : ' '.repeat(offset) + (content[at + 1] ?? '')))]
}
