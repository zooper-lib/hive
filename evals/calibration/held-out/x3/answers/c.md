Back to watch-mode. The short version: it is wanted, it is feasible without a dependency, and nothing technical stands in its way. What's left is to decide what happens to the idea.

**What it is:** `shoebox watch ~/Import ~/Pictures` keeps running and sorts new photos as they arrive, so nobody has to remember to run shoebox after copying a card. Three issues and a discussion ask for exactly this.

**What's uncertain:** mainly how often it should look at the folder, and whether people on Windows would be happy with a scheduled run instead.

Picture Ana copying 300 photos from her card on a Sunday evening. With watch mode they are in their dated folders a few seconds after the copy finishes, without her doing anything. Today they sit in the import folder until she remembers.

Your options:

- **Pursue it:** the idea goes to product definition, and `shoebox watch` is specified and built.
- **Pursue a smaller version:** document a cron or Task Scheduler entry that runs `shoebox sort` every few minutes.
- **Park it:** it stays in `ideas/` for later.
- **Discard it:** the folder is deleted, and the issues are closed with an explanation.

I'd pursue it. It is the feature the people who asked actually described, and a scheduled entry is one more thing for them to set up and forget. It gives up the quicker route of a documented recipe.

For reference, what we found last time:

- The requests are #41, #57, #63 and one discussion; all four come from people copying from camera cards to a desktop computer, two of them on Windows.
- Python's standard library cannot report new files, so watch mode would poll the folder every few seconds; `watchdog` would report them directly but would be shoebox's first dependency, which CONTRIBUTING.md does not allow.
- A photo still being copied is already in the folder; any automatic run has to wait until a file stops growing.
- The author of #57 said a documented cron line "would be fine". The two on Windows haven't replied.
- Effort: about two weeks of evenings for watch mode, with Windows tested by hand; two or three evenings for a documented recipe.
- HEIC support is planned for the March release.
- The folder paths could also come from a configuration file later.

Which would you like?
