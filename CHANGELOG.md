# Changelog

All notable changes to Hive, and what they mean for projects that use it.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html). Until 1.0.0, a minor version may contain incompatible changes; they are always named here.

## [Unreleased]

Hive has not been released yet. This is what the first release will contain.

### Added

**Skills**

- `next` shows where your ideas and changes stand, what is blocked, and what you can do next. Before it suggests going on with a change, it checks that what you agreed on is in the change's specifications. A task that was reopened counts as unfinished until it is verified again, even if its box is still ticked.
- `explore` helps you think an idea through until you can decide whether to pursue it. You can brainstorm together, or let Hive come up with approaches on its own.
- `specify` defines what a change is for, what it covers, and how the software should behave. When your request can be meant in two very different ways, it asks you which one before anything else. When you continue a change, it first tells you where it stands. It calls the definition complete only after a final review of everything you agreed on against your specifications, also for a change that alters no behavior. When what you agree on makes an existing rule or example in your specifications untrue, it changes that one too instead of leaving both in place. If another unfinished change alters the same rule and you could go either way, it asks you whether to build on that change.
- `design` settles significant technical decisions and records their reasons. Many changes need no separate design. Questions about behavior go back to `specify`. Before finishing, Hive checks that no question remains open and that it knows how to verify the behavior. If a decision changes, Hive reopens affected work and evidence even without a task list.
- `plan` breaks a change into ordered tasks, each with a way to check that it is done.
- `implement` builds a change and records the evidence that it works. When the check your plan names for a task would pass even without the work, Hive can add a stricter one beside it and finish the task instead of sending it back to planning. The planned check stays as it is, both have to pass, and Hive tells you what it added and why. When it turns out that the checks of a finished task do not show something you agreed on, Hive reopens the task before it goes on. Once a reopened task is verified again, its new evidence also says why it had been reopened. When something keeps a task from being finished, the change's files say what it is and what is still unknown.
- `review` has independent reviewers look at a piece of work or a whole change. The findings that matter most come first, each with what shows it, what it means in practice, and who raised it.
- `fix` finds the root cause of a defect, corrects it, and shows that it is corrected.
- `improve` finds out why something went wrong and proposes how to improve your project's documentation or checks. Nothing is applied without your approval.
- `close` merges a finished change into your specifications, or discards a change that will not be built. Knowledge worth keeping is first written into your project's documentation, with your approval. A change with a reopened task that was not verified again is not closed, even if the task's box is ticked.
- `bootstrap` writes specifications for software that already exists, without changing the software.
- `migrate` converts existing specifications from another format. If a migration is interrupted, Hive finds out what was already written, and you decide whether it is finished or taken out again. The [guide to migration](docs/user-guide/skills/migrate.md) explains how it works.
- `upgrade` brings the specifications and unfinished changes your project already has into the format your installed version of Hive works with. It adds the IDs that are missing, also where one part of your specifications refers to another, and changes no wording. You see what will change before anything is written, and nothing is committed. Where a sentence leaves open what it refers to, you are asked.

**Working with Hive**

- Hive explains a decision so that you can follow it without remembering earlier sessions: what is already settled, why the question comes up, and what your answer changes in practice. Where the alternatives need explaining, each one can be read by itself, with what it means for the people affected. The recommendation says in one place which one it favors, why, what it gives up, and what would change it. The [guide to decisions](docs/communication.md) shows what this looks like.
- When you come back to unfinished work, Hive tells you what it is for, what is decided, what has been built and checked, and what is open. How much it says depends on the work: a sentence or two for something simple, more when much is open.
- When Hive mentions a rule or a file of your project, it says in plain words what matters about it and where it stands, so that you can look it up. Whether you can click the place depends on your coding agent and the program you use it in.
- Hive discusses with you one question at a time by default, and each answer shapes the next question. Only small, simple questions are asked together. After each answer Hive checks what else it affects, so that gaps and contradictions come up early. It asks what you actually need before it compares ways to solve it.
- Hive's skills now ask the agent to tell you what it knows and what it does not. What it states as fact is to rest on something it looked at, with the place named where your decision depends on it. A guess, an expectation or something it only remembers about a library is to be said as that. When something inexpensive can settle a question that matters, it looks first; when it would take too much, you are to hear what it would show and what follows if it stays open. When something said earlier turns out not to hold, you are told whether it was wrong, unfounded or has become outdated. This does not hold every time yet: in our tests a sentence sometimes said more than the source it named, so check the source when much depends on it.
- You can delegate decisions, one at a time or a whole kind of them. Hive then decides, records what it decided, and tells you the important ones when the activity ends.
- A short "ok" is enough when it is clear what you agree to. Hive asks again only about what is unclear. This also holds after an activity has finished.
- Technical constraints you mention early, while exploring or specifying, are recorded and respected in later steps.
- You can knowingly accept an assumption and carry on. It is recorded as unconfirmed and does not hold up the work.
- Several changes can be in progress at the same time. When one needs another to be finished first, Hive records that and tells you why. When building on another unfinished change is optional, the decision is yours unless you have delegated it.
- Five personas (product owner, customer, architect, developer and tester) look at your work from different professional angles. Where their judgment differs in a way that matters, you hear the reasons on each side. When a change is defined, the product owner leads and tells you what she thinks and what her recommendation gives up. The customer's and the tester's view work on your request and on each question before it reaches you, so a question can arrive reframed or with a better alternative, and you are told whose point that was, by name and role. They also say so when they see a reason against something you asked for, and leave the decision with you. The same way of working holds when an idea is explored (product owner and customer), when a change is designed (the architect leads; the developer checks a proposal against your code and the tester against how it can fail) and when it is planned (the developer leads; the tester examines the checks).
- When an activity ends, Hive sums up the outcome, says what is still uncertain, and tells you how to continue, also in a new session.
- Specifications can be about more than what your software offers. A business concept, a process, a rule that several areas share, or something that holds everywhere, such as accessibility, gets a specification of its own instead of being squeezed in somewhere.
- Your specifications grow with your project without any setup. Hive adds a rule where its subject already is, starts a new file when the subject is new, and leaves existing files where they are. If your project has its own conventions for names and folders, Hive follows them.
- Your specifications are kept in `specs/product/`: what your software provides, does and guarantees. A second folder, `specs/technical/`, is set aside for lasting technical requirements. Hive checks specifications there like the others, but none of its skills writes or uses them yet. A specification that stands anywhere else in `specs/` is reported to you and not moved.
- When you define a change, Hive tells apart what your software has to do and how people work on it. A rule such as "ask before you merge" does not end up in a specification. Hive tells you that it belongs in your project's instructions. A rule that holds for only a part of its subject says so.
- A rule that several parts of your software rely on is written down once, and the others refer to it.
- A requirement can carry a rationale: the reason it exists, for whoever changes it later. Hive writes one only when the reason is known, never makes one up, and tells you when a change goes against it. The [README](README.md#why-a-requirement-exists) explains what it is good for.
- Checking a change's specifications, showing how they will read once the change is done, and merging them when a change is closed is done by a small script that comes with Hive. It needs Python 3.8 or later and nothing else. Where Python is missing, Hive tells you at the start: you can still explore, discuss and draft, but a change to your specifications can be finished only once the script runs.
- Every specification, requirement and scenario has a permanent ID in its heading. You can rename a requirement or move a file, and everything that refers to it still finds it. Hive gives the IDs itself and calls things by their name when it talks to you.
- A change to your specifications shows the present text beside the new one. If somebody changes the same rule before your change is finished, Hive notices, shows you what was expected and what holds now, and asks what you want. It does not adjust the change on its own.
- When a change builds on one particular part of another unfinished change, it says which one. `implement` and `close` wait for that change without anything else having to be written down.
- Hive can check all your specifications and unfinished changes at once, for example after branches were merged: whether an ID is missing or used twice, and whether something refers to a requirement that is gone. If specifications have no IDs yet, or refer to each other by name and file only, the activity you are in tells you so and names `upgrade`. It converts nothing on the way. An unfinished change whose specifications were written in an older format, and that alters or removes something, is defined again with `specify`: nobody can tell from the file which version its author started from.
- When a change is closed or a defect is corrected, Hive searches the other changes in progress for the places that mention what was altered, also in changes about a different area, reads those places, and tells you which changes it looked at.
- Defining a change starts faster. Hive first tells you how it understood your request and what it would add, then works through each rule for the cases nobody mentioned. Simple points can be confirmed together in one answer; anything significant is still discussed on its own. A small change can be defined in one pass.
- After exploring, defining, designing or planning, you can tell Hive to carry on with the next step in the same session. The same holds when a question has to go back, for example from design to the definition of the change.
- Every skill starts faster and uses less of the conversation's context: each carries what it needs itself and no longer reads Hive's general rule documents first.
- Hive ships fewer shared rule documents. What remains beside the skills are the persona definitions, the specification format, the session log, debugging, and how an investigation is handed to subagents. Nothing changes in how you work with Hive.
- `bootstrap` examines each behavior from the product owner's, the developer's and the tester's side before it is written down, and tells you what one of them changed. For a defect you leave out, it names how to get it fixed.
- `migrate` converts what a source says in the source's own words and reports what the source leaves open, instead of stopping to ask. It still asks when a rule cannot be written down without choosing a reading. Run a second time, it does not ask again about source files you decided to keep. When you have the source removed, a file that also holds something not migrated is to stay until you decide about that file itself.
- `close` reruns a change's checks when code changed after its evidence was recorded, instead of sending the change back. It no longer treats the description of what a change did as a project rule that needs your decision. When a closing fails after the specifications were merged, Hive's script now puts them back exactly as they were, with your uncommitted edits. It does so only while nobody changed them in between, and otherwise tells you what was not put back and where the earlier contents are kept.
- `implement` compares the rules agreed in a change's scope with its specifications before it writes code, and builds none that the specifications lack. Its report starts with what the software now does for the people who use it, says beside each result what no check exercised, and names the choices it made that others will run into.
- `fix` also tests just beside the limit that failed, and tells you what the tester's view added.
- `design` first tells you what is already settled by your project, which decisions really have to be made, and what it would leave to implementation. You can correct that list or hand decisions over before the first one is discussed.
- `plan` examines each task's check for whether it would also pass if the task had not been done, and tells you where that changed the plan. When a question is still open, it plans the work that does not depend on it and says which parts wait and for what.
- For larger investigations, Hive can let several agents read your project in parallel. They only read, and Hive checks what matters in the sources itself.

**In Claude Code**

- A quiet line above the prompt shows which Hive activity was started last and which persona leads it.
- What a persona contributes to a reply is set apart with a coloured bar and the persona's name when it stands as a paragraph of its own, so you see at a glance who says what. Everything else in the reply looks as before.
- While a review runs, you see which persona each running reviewer is, in the terminal and in VS Code's focus view.
- The first two appear in the terminal, the desktop app and the VS Code extension. All of this needs Claude Code 2.1.287 or later and no setup. See the [installation guide](docs/installation.md#what-hive-shows-in-claude-code).

**Installation**

- Hive installs as a native plugin for Claude Code and Codex. See the [installation guide](docs/installation.md).

### Known problems

Hive is not released, and these are being worked on:

- `specify` can call a definition complete although a case is still undecided, most often how large a number may be. It can also take a short answer such as "ok" for more than you meant, or tell you that something is written down when it is not yet. Read the summary at the end, and check `idea.md` and the specifications of the change before you go on.
- When you leave the remaining technical details to `design`, it can also decide something about how the software behaves, for example what a refused request may reveal to others. That is not a technical detail and is not covered by your delegation. `plan` and `close` usually notice it later. Check what `design` reports as decided on your behalf.
- `next` sometimes misses a rule you agreed on that is missing from the specifications, or does not mention the order in which changes have to be closed.
- After closing a change, `close` can say that a change which waited for it can now be built, even if that change still lacks something you agreed on. `implement` checks this before it builds.
