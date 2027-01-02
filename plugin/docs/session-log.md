# Session log

A session log keeps the working context of one unfinished activity, so that a later session can continue it. It is temporary.

It is not project memory, not documentation, not a decision record and not a status. The artifacts stay the only authority: progress, decisions and open questions are read from them.

## One log per activity

A log belongs to one activity, not to the idea or change as a whole. Several activities on the same change can be unfinished at the same time, and each has its own log.

| The activity works on | The log is |
| --- | --- |
| An idea or a change | `hive-<skill-name>.log.md` inside that folder, for example `changes/add-club-archiving/hive-design.log.md` |
| Nothing that has a folder | `changes/<name>.hive-<skill-name>.log.md`, for example `changes/archive-hang.hive-fix.log.md` |

- `<name>` says what the activity is about, clearly enough to tell it from another unfinished activity of the same skill.
- A log directly in `changes/` is not a change. It marks an activity with kept working context, not something that needs product definition, design or consolidation.
- A skill writes and deletes only the log of its own activity. Completing one activity never touches the log of another. The exceptions: Hive's `specify` skill takes over the log of an unfinished exploration, as its own reference describes, and closing a change deletes the folder with its logs.
- Two skills read a log that is not theirs: Hive's `next` skill, to say where an unfinished activity would resume, and Hive's `close` skill, to find what an unfinished activity agreed and never wrote into an artifact.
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
- An assumption that materially affects the outcome. Unless it is confirmed or accepted as a hypothesis, it is an open question in the responsible artifact from the moment it is made, not only at the final review. The log may say why the discussion went on under it. An accepted hypothesis, something unconfirmed the user knowingly builds on, is recorded in the artifact as well.
- Anything the artifact already holds.
- A transcript, or every intermediate step of reasoning.

The log must never be needed to understand or check the resulting work. Whoever reads only the artifacts must find everything that was decided and everything that is open.

## Writing it

- The log is created when a later session will need working context that belongs in no artifact, usually when a substantial activity is interrupted. It is never created as a matter of course and never as an empty file. The one exception is a migration, see below.
- Once it exists, it is appended to as the work goes.
- Entries are dated, in chronological order, and appended. An earlier entry is not rewritten; a correction is a new entry.
- When a session stops before the activity is complete, its last entry says where to resume.

```markdown
# Session log: hive-design, add-club-archiving

## 2026-12-09

- Rejected a soft-delete flag: archived clubs must disappear from search, and a flag would have to be respected by every query.
- Continuing under the assumption that archiving is synchronous. Recorded as an open question in `design.md`.
- Resume at: naming of the archive event.
```

## The log of a migration

While Hive's `migrate` skill has specifications staged in `changes/.<name>.hive-migrate/`, its log is mandatory. It is written before that directory is created, and says what the directory cannot show by itself:

- the name of the directory, what the unit is, and the path under `specs/` of every specification of the unit;
- directly after Hive's script reported the unit as written, a dated entry that says so, with the files it created or added to;
- where the user approved a transfer out of a document with other content, each passage of that source that is still to be changed: its file, its heading and text as they were shown, and what becomes of it. A passage that was changed is marked as settled.

Here the log is needed to tell an interrupted migration from a finished one, so it is kept at least until the directory is gone. Where passages are outstanding, it is the only place that says which, so it also stays until all of them are settled, whether or not a directory was needed.

## Resuming

1. Look for the log of this activity. When several logs of the same skill exist, pick the one whose name and content match; when that is unclear, ask.
2. Read the artifacts and the log.
3. Tell the user where the work stands, as the skill says, and ask nothing the files already answer.
4. Continue, appending to the same log. Never start a second log for the same activity and never overwrite an unrelated one.

## What a log tells about progress

- An existing log shows that an activity was started and may need to be continued. In the log of a migration, the entry that a unit was written is evidence of that; a missing entry shows nothing.
- A missing log shows nothing. Logs are created only when needed, so an unfinished activity may have none.
- Whether an activity is complete, and what is blocked, is read from the artifacts alone.

## Ending

When the activity is complete:

1. Move what has lasting value to where it belongs: a decision's rationale into the artifact, a finding for the closing review into the `Findings` section of the artifact the activity works on. What was only useful during the discussion is dropped.
2. Delete the log. Nothing is archived.

The same holds when the activity ends by handing its work to another activity, for example a defect that becomes a regular change. Everything the receiving activity needs is first written into the artifacts of the receiving change: reproduction steps, observed behavior, evidence, established findings and unresolved questions. The work must not have to be repeated because the activity changed. Only when the handover is complete is the log deleted.

No later activity depends on a log.

### Closing a change

When a change is consolidated or discarded, its folder is deleted with everything in it, the logs included. A log that is still in the folder shows an activity that may be unfinished. Hive's `close` skill says so before anything is deleted, and the user decides whether that activity is finished first.
