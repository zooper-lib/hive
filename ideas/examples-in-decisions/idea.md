# Simple examples when Hive presents a decision

## What and why

The owner wants Hive to include a simple example whenever possible when it asks the user to decide, compares options or recommends a choice. The example should be easy to follow in everyday language. Someone reading it should be able to tell what would happen if they chose one option or another.

Suppose a team can ship a new feature now and update 30 older screens later. Nobody has time to update them this month. What will the team see when it looks at its open changes tomorrow? With one option, the team can keep the update as an idea until it is ready to start. With the other, the update already appears on the list of open changes. The number of screens alone tells the team how much work there is, but leaves that difference unexplained.

## What Hive already says

[Activities](../../specs/product/skills/activities.md#requirement-questions-req-3j5s8p5g09g3) already calls for a concrete situation for consequential decisions, even without an explicit question. It also requires [consequences in plain words](../../specs/product/skills/activities.md#requirement-consequences-in-plain-words-req-4jb9zbf9e62j). [Specify](../../plugin/skills/specify/SKILL.md) asks for a concrete consequence for someone affected. [Design](../../plugin/skills/design/SKILL.md#present-the-choice) asks what the decision means in practice. The [communication guide](../../docs/communication.md#why-examples-change-the-discussion) illustrates how a single example can make a choice clearer.

The owner expects a language model could judge how easy an example is to follow and would prefer to avoid a dedicated test for that judgment. How to implement or assess the idea remains open.

## Open Questions

- Where would an example make a decision clearer beyond what the existing rules already require, and when would it just repeat what the user already understands?
