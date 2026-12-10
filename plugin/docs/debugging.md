# Debugging

How an unexpected failure is investigated: a reported defect, a check that fails during implementation, behavior that differs from what was expected.

Read this when a failure needs investigating. How a correction is shown to work is defined in [verification.md](verification.md).

The rule behind every step: no correction before the cause is known. A change made to see whether the symptom goes away is an experiment, not a correction.

## 1. State the failure

- Say exactly what happens and what was expected instead: the error text, the wrong output, the conditions.
- Say where the expectation comes from: a living specification, the change being built, or behavior that is established without being written down.
- Read error messages, warnings and stack traces completely. They often name the cause.
- If the expected behavior itself turns out to be unclear, there is no failure to correct yet. The behavior has to be settled first.

## 2. Reproduce it

- Build a check that fails because of this failure and will pass once it is gone: a test, a script, a command, a request against a running system.
- Run it and see it fail.
- Make sure it shows the failure that was reported, not a different one nearby.
- Make it small. Remove inputs, steps and configuration one at a time for as long as it still fails.
- For a failure that occurs only sometimes, raise how often it occurs until it can be worked with: repeat the trigger, add load, narrow the timing.

If the failure cannot be reproduced, say so, list what was tried, and ask for what is missing: access to the environment where it occurs, logs, captured data. An investigation that goes on without a reproduction says so, and its conclusions are stated as less certain.

## 3. Collect evidence

- Find out what changed recently: code, dependencies, configuration, environment.
- Find something similar that works, and list every difference between the two.
- Where several components are involved, first find the boundary at which things go wrong. Observe what enters and what leaves each component before looking inside any of them.
- Follow a wrong value or state back to where it first appears.
- Mark temporary logging and other instrumentation so that it can be removed completely.
- Use the project's own debugging tools and practices where it has them.

## 4. Form and test hypotheses

- Name several possible causes, not only the first that comes to mind.
- State each as a prediction: "if X is the cause, then changing Y makes the failure disappear." A cause that predicts nothing cannot be tested; sharpen it or drop it.
- Rank them. In a longer investigation, show the list to the user, who may know at once which ones are likely or already ruled out.
- Test one hypothesis at a time with the smallest change that can confirm or refute it. Change one thing only.
- When a hypothesis is refuted, undo the experiment. Do not stack one attempt on another.
- Keep track of what has been ruled out, so that it is not examined again.
- When something is not understood, say so. Do not cover it with a guess.

## 5. Tell the cause from its symptoms

- The cause is found when it explains why the failure happens under exactly these conditions and not under others. Without that explanation the cause is not found.
- The place where a failure shows is often not where it starts. Correct it where it starts. A guard at the point of the crash that hides a wrong value treats the symptom.
- Check whether the same cause is present in other places.

## 6. When corrections keep failing

- A correction that does not work is new evidence. Go back to step 3 with it.
- When several corrections in a row have failed, stop. The failure is probably not understood, or the design itself is the problem. Put this to the user before trying again.

## 7. Once the cause is known

- Remove all temporary instrumentation and throwaway code.
- State the cause plainly when reporting the result.
- A cause that lies in missing or ambiguous behavior, or in a technical decision that does not hold, is never settled silently in code. The skill that started the investigation says where it goes.
