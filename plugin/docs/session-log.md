# Session log

A session log keeps the working context of one unfinished activity, so that a later session can continue it. It is temporary.

It is not project memory, not documentation, not a decision record and not a status. The artifacts stay the only authority; see [artifacts.md](artifacts.md).

## One log per activity

A log belongs to one activity, not to the idea or change as a whole. Several activities on the same change can be unfinished at the same time, and each has its own log.

| The activity works on | The log is |
| --- | --- |
| An idea or a change | `hive-<skill-name>.log.md` inside that folder, for example `changes/add-club-archiving/hive-design.log.md` |
| Nothing that has a folder | `changes/<name>.hive-<skill-name>.log.md`, for example `changes/archive-hang.hive-fix.log.md` |

- `<name>` says what the activity is about, clearly enough to tell it from another unfinished activity of the same skill.
- A log directly in `changes/` is not a change. It marks an activity with kept working context, not something that needs product definition, design or consolidation.
- A skill reads, writes and deletes only the log of its own activity. Completing one activity never touches the log of another. The one exception is the [handover from unfinished exploration](#handover-from-unfinished-exploration).
- An independent reviewer never receives a session log.

## What goes into it

Only what the artifact does not hold and a later session needs:

- reasons behind a decision, where the artifact does not carry them;
- alternatives that were rejected, with the reason;
- working assumptions the discussion is temporarily continuing under, and why;
- what was already tried or ruled out;
- verification already carried out, as long as its result has not reached an artifact or a report;
- where the discussion stands and where to resume.

What does not go into it:

- Decisions and open questions. They go into the responsible artifact as they emerge, never only into the log.
- An assumption that materially affects the outcome. Unless it is confirmed or accepted as a hypothesis, it is an open question in the responsible artifact from the moment it is made, not only at the final review. The log may say why the discussion went on under it. An accepted hypothesis ([questioning.md](questioning.md)) is recorded in the artifact as well.
- Anything the artifact already holds.
- A transcript, or every intermediate step of reasoning.

The log must never be needed to understand or check the resulting work. Whoever reads only the artifacts must find everything that was decided and everything that is open.

## Writing it

- The log is created when there is something worth keeping, never as an empty file.
- It is written as the conversation goes, not at the end.
- Entries are dated, in chronological order, and appended. An earlier entry is not rewritten; a correction is a new entry.
- When a session stops before the activity is complete, its last entry says where to resume.

```markdown
# Session log: hive-design, add-club-archiving

## 2026-12-09

- Rejected a soft-delete flag: archived clubs must disappear from search, and a flag would have to be respected by every query.
- Continuing under the assumption that archiving is synchronous. Recorded as an open question in `design.md`.
- Resume at: naming of the archive event.
```

## Resuming

1. Look for the log of this activity. When several logs of the same skill exist, pick the one whose name and content match; when that is unclear, ask.
2. Read the artifacts and the log.
3. Tell the user where things stand, as "Opening an activity" in [communication.md](communication.md) describes.
4. Continue, appending to the same log. Never start a second log for the same activity and never overwrite an unrelated one.

## What a log tells about progress

- An existing log shows that an activity was started and may need to be continued.
- A missing log shows nothing. Logs are created only when needed, so an unfinished activity may have none.
- Whether an activity is complete, and what is blocked, is read from the artifacts alone.

## Ending

When the activity is complete:

1. Move what has lasting value to where it belongs: a decision's rationale into the artifact, a finding for the closing review into the `Findings` section of the artifact the activity works on. What was only useful during the discussion is dropped.
2. Delete the log. Nothing is archived.

The same holds when the activity ends by handing its work to another activity, for example a defect that becomes a regular change. Everything the receiving activity needs is first written into the artifacts of the receiving change: reproduction steps, observed behavior, evidence, established findings and unresolved questions. The work must not have to be repeated because the activity changed. Only when the handover is complete is the log deleted.

No later activity depends on a log.

### Handover from unfinished exploration

An idea can be taken up for product definition while its exploration is unfinished, that is, while its folder still holds `hive-explore.log.md`. The user decides how the exploration ends:

- **Finish exploring first.** Hive's `explore` skill completes and ends its log in the normal way.
- **Proceed with product definition.** The user says so explicitly. Hive's `specify` skill then concludes the exploration by taking over its context, before it moves the idea:
  1. Write what the exploration log holds and the artifacts do not into the responsible artifacts: decisions with their reasons, findings, context the product definition needs, and every unresolved question and unconfirmed assumption, as open questions in `idea.md`.
  2. What is only working context for the product definition goes into `hive-specify.log.md`.
  3. Delete the exploration log. It never moves into `changes/`.

When only part of the idea is taken up, the exploration of the rest is still unfinished, and its log stays with the idea in `ideas/`:

- What concerns the part taken up is carried over as above, into the artifacts of the change.
- What concerns the remaining idea stays where it is.
- A new entry is appended to the exploration log. It says which part was taken up and into which change, and gives a `Resume at:` that fits what remains. Earlier entries are not rewritten.

Apart from closing a change, this is the only case in which a skill writes to or deletes the log of another activity. Nothing is dropped silently: whatever is not carried over is either already in an artifact or was only useful during the exploration.

### Closing a change

When a change is consolidated or discarded, its folder is deleted with everything in it, the logs included. A log that is still in the folder shows an activity that may be unfinished. Hive's `close` skill says so before anything is deleted, and the user decides whether that activity is finished first.
