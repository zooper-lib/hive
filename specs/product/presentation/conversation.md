# Conversation rendering [SPEC-3NXA8QPG23VV]

## Purpose
In Claude Code, draw the persona contributions the model already writes in Hive's attribution form as asides with the persona's identity, without changing what the model writes and without losing or degrading any part of a reply.

## Requirements

### Requirement: Attributed contributions as asides [REQ-H79H8ASK8PXN]
The system SHALL draw a block of a finished reply that starts with the attribution of a Hive persona, with the persona's name and role as defined, as an aside: a coloured bar, the name in the normal text colour, the role secondary, and the contribution below. A persona without a colour SHALL get a neutral bar. The requirement "Preservation before enhancement" takes precedence.

#### Scenario: Paragraph attribution [SCN-ZDBE82KZZ7T7]
- **WHEN** a reply holds a paragraph that starts with `Cora (Customer):`
- **THEN** that paragraph is drawn as an aside of Cora's, without the attribution text

#### Scenario: Bold attribution in a list item [SCN-5H1BAKW9GJTP]
- **WHEN** a reply holds a list item that starts with `**Diego (Developer):**`
- **THEN** that item is drawn as an aside of Diego's
- **AND** the other items of the list are drawn as a list

#### Scenario: Quoted contribution [SCN-HBW3H57VCF64]
- **WHEN** a reply holds a quoted paragraph that starts with `**Tilda (Tester):**`
- **THEN** it is drawn as an aside of Tilda's

#### Scenario: Consecutive contributions [SCN-N2FXX38ZHCY2]
- **WHEN** two attributed blocks follow each other
- **THEN** they are drawn as two asides, each with its own bar, with one empty line between them

#### Scenario: Two contributions in one paragraph [SCN-1DAMKKVTZ9EZ]
- **WHEN** a later line of an attributed paragraph starts with another persona's attribution
- **THEN** a new aside begins with that line

### Requirement: Preservation before enhancement [REQ-KQG4BH3JARR2]
The system SHALL draw an attributed contribution as an aside wherever the contribution and the rest of the reply keep their content, structure and Markdown formatting. Where that cannot be established, it SHALL leave the contribution as Claude Code draws it, and SHALL leave no more of the reply without asides than that requires.

#### Scenario: An aside would damage the reply [SCN-XZ48JT8PGSA8]
- **WHEN** drawing a contribution as an aside would change the content, the structure or the formatting of the reply
- **THEN** that contribution is drawn as written
- **AND** the other contributions of the reply are drawn as asides

#### Scenario: Contribution inside a list item [SCN-MVRSX8063WCZ]
- **WHEN** a list item holds its own text, then a paragraph that starts with `Cora (Customer):`, then more text
- **THEN** the contribution is drawn as an aside within the item
- **AND** the text before and after it stays part of the item

### Requirement: What is not an attribution [REQ-AF4K2DWAYFGJ]
The system SHALL leave as written an attribution in the middle of a sentence, one inside a code block, one without a colon after the role, and the name of a persona with another role, or of anyone who is not a Hive persona.

#### Scenario: Attribution in the middle of a sentence [SCN-A5F07G0DVZPM]
- **WHEN** a paragraph says `as Tilda (Tester) found last week`
- **THEN** the paragraph is drawn as written

#### Scenario: A sentence about a persona [SCN-R99XZARG3MBN]
- **WHEN** a paragraph starts with `Tilda (Tester) has found a related case`
- **THEN** the paragraph is drawn as written

#### Scenario: Attribution in a code block [SCN-794KQH7183N9]
- **WHEN** a code block holds a line starting with `Cora (Customer):`
- **THEN** the code block is drawn as written

#### Scenario: Wrong role [SCN-SD9HBSZSCVY3]
- **WHEN** a paragraph starts with `Cora (Tester):`
- **THEN** the paragraph is drawn as written

### Requirement: Replies left to Claude Code [REQ-1SPKQ5QNGGBN]
The system SHALL leave a reply block without an attributed contribution, and every block Claude Code marks as a summary, entirely to Claude Code's own drawing.

#### Scenario: A reply without contributions [SCN-613Q2E3XXZ3V]
- **WHEN** a reply holds no attributed block
- **THEN** it is drawn as without Hive

#### Scenario: A summary block [SCN-X14JQXM6ASXQ]
- **WHEN** a summary block holds an attributed paragraph
- **THEN** it is drawn as without Hive, with its summary mark

### Requirement: The reply stays complete [REQ-MEA1KENB01WY]
When the system draws a reply, every passage of it SHALL appear once, in its order, with its Markdown formatting: headings, paragraphs, emphasis, lists and their numbering, tables, code blocks, quotes and links.

#### Scenario: A reply with a table, a code block and a contribution [SCN-9KPPPB89121V]
- **WHEN** a reply holds a heading, a table, a code block and one attributed paragraph
- **THEN** the heading, the table and the code block are drawn as Claude Code would draw them
- **AND** the contribution is drawn as an aside
- **AND** nothing of the reply is missing or repeated

#### Scenario: Numbered list with a contribution [SCN-0WJW7Z02T76P]
- **WHEN** the second item of a numbered list is attributed
- **THEN** every item shows the number it has in Claude Code's own drawing, the attributed one beside its aside

#### Scenario: A link with its target elsewhere [SCN-3EG22VPDPEE4]
- **GIVEN** Claude Code draws a link in a reply whose target stands at the end of it
- **WHEN** the link stands in a contribution
- **THEN** the link in the aside leads to the same target

### Requirement: Narrow width [REQ-CMY8EV55D694]
The system SHALL show the persona's name at every width, and SHALL show the role as well unless the transcript is narrower than 30 columns.

#### Scenario: Side panel [SCN-P28FSPSMG6HK]
- **WHEN** a contribution is drawn 48 columns wide
- **THEN** the aside shows the name and the role

#### Scenario: Very narrow transcript [SCN-QBTAS6Y3DJZQ]
- **WHEN** a contribution is drawn 29 columns wide
- **THEN** the aside shows the name without the role

### Requirement: Content survives failure [REQ-3V14G71JRQY1]
When drawing a reply fails, the system SHALL show the whole reply as Claude Code draws it.

#### Scenario: Drawing fails [SCN-N6VA7ZEEFT54]
- **WHEN** drawing a reply with contributions fails, before or after the module answered
- **THEN** the whole reply is shown as Claude Code draws it

### Requirement: Without the presentation [REQ-FXB9V33Z4HWX]
Asides are established in the terminal, the desktop app and the VS Code extension. Hive SHALL work unchanged where they cannot be drawn: in Codex, without plugin modules, where the persona definitions cannot be read, and on a surface where they are not established.

#### Scenario: Codex [SCN-3WY2AH65K5CF]
- **WHEN** Hive is used in Codex
- **THEN** contributions are shown as the model wrote them
