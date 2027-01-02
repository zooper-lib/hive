# Transfer requirements out of a document with other content

For a document the team works by that states requirements among other content, such as agent instructions, a guide, an architecture document or a decision record. For a requirement from a source that exists to state requirements, and that is to be added by itself to an existing Hive specification, only “Place each requirement” and “Stage what is added” apply: it needs no approval, and the source stays as it is. Run commands from the project root as `python3 <path to hive.py> <command>`.

Work in this order: sort, place, stage, get approval, write into `specs/`, change the passages. Until the approval, change neither `specs/` nor a source. Staging needs no approval.

## Sort every statement

Examine every statement of the document, with the heading and the file it stands in. A requirement is binding, the software can fail to meet it, and the team decided that it lasts. The software includes tests, infrastructure, deployment and build configuration.

| The statement | What becomes of it |
| --- | --- |
| Binding, says how the product is technically realized or which technical property must be preserved | Requirement in `specs/technical/` |
| Binding, says what the product provides, does, guarantees or requires of its surroundings, e.g. a minimum version of a runtime its users install | Requirement in `specs/product/` |
| A rule on how people or agents work, e.g. when to run the checks or whom to ask | Stays. No requirement |
| Description or explanation that binds nothing | Stays. No requirement |
| A recommendation | Stays. Name it in the account |
| A reason for a requirement | `**Rationale:**` of that requirement. Anything binding in it is a requirement if the team already works by it. Otherwise ask |
| A decision record that was superseded or withdrawn | Not transferred. Transfer what holds now, from the record in force |

- **Kind.** Classify it yourself with the table where the sources establish what a binding statement demands. The user sees your choice with the approval. Who imposed a rule doesn't matter: a framework a customer demands is technical. A technology the recipient is handed or works against is product intent. If the kind is not evident, ask yourself whether the requirement can be stated without saying how the software is made. A product requirement can. This helps and is no criterion. Where both kinds stay justified and the choice makes a material difference, discuss it with the user: say what each would mean and recommend one. Where the sources leave open what the statement demands, it is unclear as below.
- **Scope, conditions and exceptions.** State in the requirement what it applies to, as the source establishes it by its words or its context. Never make it wider. If you split, combine or reword statements, each resulting requirement keeps every condition, exception and limit that applies to it, also one that stands in another sentence of the passage.
- **Unclear** whether a statement binds or describes, still holds, what it demands or, materially, what it applies to? Ask. Only the team can say what it established. Until it is clear, transfer nothing from it and leave its passage unchanged. “You decide” doesn't make it clear: it lets you choose e.g. the kind, the place or the wording, never what the team meant. An answer that makes something binding only now is a new decision for a regular change. Transfer nothing from it.
- **Two sources state rules that cannot both hold?** Transfer neither until the user has said which one the team works by.
- **You come across software that doesn't meet a rule?** Transfer the rule as the source states it. It was binding before. Name the departure in the account with Hive's `fix` skill. Don't look for departures, and don't wait for a correction.

> A guide says under “Import worker”: “Read files as streams, never whole. Ask before upgrading the codec. We use a queue.” The first is a technical requirement for the import worker, not for the whole software. The second is conduct and stays. Whether the third binds or describes is unclear: ask.

## Place each requirement

Read the living specifications of its kind that could cover the subject, including what they say about this rule.

| Finding | Action |
| --- | --- |
| A living requirement demonstrably states the same, scope included | Already represented. Add nothing. Settle the passage below |
| A specification of its kind covers the subject | Add the requirement there |
| None covers it | New specification in the collection of its kind |
| It could be added only by changing or removing a requirement or scenario that stands | Don't add it. If both cannot hold, it is a collision the user decides. Otherwise report it as unmigrated, to be settled by a regular change |

- Define a rule once, also when several passages state it. Where a requirement rests on another, say how it applies and cite its ID, as `[REQ-…]`. A technical requirement may cite a product one, never the reverse.
- **Adding changes nothing that stands.** Every requirement, scenario and ID stays as it is. Reword, move, split and merge nothing.
- **Change the `Purpose` only if an added requirement reaches further than it says,** solely to cover that requirement. What it said before keeps its meaning.
- A whole source specification that meets an existing one is never added this way. It is already represented or a collision.

## Stage what is added

One unit holds what you present for one approval. That can be a part of the document, with the rest later. Follow “Living specifications” in the skill up to and including the clean `validate`: log first, stage, `assign`, compare with the source. Stage no unit if every rule is already represented and only passages have to be settled.

A new specification is staged in the draft format of the skill. To add to an existing one, stage this at the path of that specification. It holds nothing else. Leave out the first section where the `Purpose` stays.

```markdown
## MODIFIED Purpose
**After:**
<full new Purpose>

## ADDED Requirements

### Requirement: <name>
The system SHALL <normative statement>.

**Rationale:** <the reason, only where the source gives one>

#### Scenario: <name>
- **GIVEN** <precondition, when needed>
- **WHEN** <trigger>
- **THEN** <outcome>
```

## Get approval

Find every passage in the sources in scope that states a rule you transfer or found already represented. Prepare one of three for each.

| The passage is | Result |
| --- | --- |
| Removed | The rule no longer stands there |
| Replaced by a reference | It names the requirement that defines the rule |
| Kept as a record | It gets a note naming the requirement that defines the rule now. In a source that cannot be edited, e.g. records the project keeps read-only, it stays as it is, without a note |

A reference or note names the requirement by title and ID and links its specification, in the document's own form. If technical requirements leave the agent instructions, these keep a pointer to `specs/technical/` and none of the rules.

> Before: “Write thumbnails to the cache only.”
> Reference: “Thumbnails: see Thumbnail storage [REQ-…]”, with a link to `specs/technical/thumbnails.md`.

**Already settled:** a passage that is a reference to the requirement, carries the note, or stands in a source that cannot be edited. Don't ask about it again.

Compare each requirement as staged with the whole passage it comes from, and correct what doesn't mean the same. Then validate the unit again. The user's approval never replaces this comparison. Show them all of it together, before anything is written:

- each rule's requirement as staged, in full, or the living requirement that already states it;
- the specification it goes to, and whether that is new;
- what becomes of each passage, with the new text, and the pointer;
- each changed `Purpose` as it will stand.

Let them answer the rules one by one. Nothing is written without their approval of what you showed. An earlier “go ahead” is not that.

- **Approved in part, or a passage not settled?** Leave that requirement out of the unit and its passage unchanged. Validate the unit again. Show again what now reads differently, e.g. a `Purpose`. The migration isn't concluded until they decide about what was left out.
- **Nothing approved?** Write nothing. Remove the staging directory only if they explicitly decide to discard what is staged.

Log the approval at once: each passage with its file, heading and text as shown, and what becomes of it. These are outstanding until changed.

## Write, then change the passages

1. **Read the sources again.** Does each passage still read as shown, with the context that gives it meaning or scope, such as the heading above it? If not, neither write its requirement nor change the passage on the earlier approval. Tell the user what changed and what it affects. They decide again where the approval no longer covers what stands.
2. **Write the unit** with `consolidate` and log it, as the skill says.
3. **Run `validate .<name>.hive-migrate`.** Change no passage before it reports all of the unit as standing exactly as staged. A unit written in part can still be withdrawn, and the rule would then be defined nowhere. For a rule already represented, check that the living requirement still states it.
4. **Change the passages** exactly as approved, after checking again that they read as shown. Leave everything else in the files as it is. Log each as settled.
5. **Compare** each changed file with its earlier text: only approved changes, every reference leads to its requirement, and no transferred rule is still defined there.

Remove the staging directory as the skill says. Keep the log until no passage is outstanding.
