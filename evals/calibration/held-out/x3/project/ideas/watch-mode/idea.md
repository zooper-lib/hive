# Watch mode

## What and why

People forget to run shoebox after they have copied photos from a camera card, and find a full import folder weeks later. Three issues (#41, #57, #63) and one discussion ask for `shoebox watch`: a command that keeps running and sorts new photos as they arrive.

## What was found

Explored on 2026-12-04.

- **Who asks.** All four requests come from people who copy photos from camera cards onto a desktop computer, two of them on Windows.
- **Noticing new files.** Python's standard library cannot be told when a file appears in a folder. Without a dependency, watch mode has to look at the folder every few seconds (polling). That works on all three systems; on a laptop it keeps waking the process up. The `watchdog` library would report new files as they appear, but it would be shoebox's first dependency.
- **Files still being copied.** A photo that is being copied from the card is in the folder before it is complete. Sorting it at that moment moves a half-written file. Any automatic run, watched or scheduled, has to wait until a file has stopped growing.
- **Doing much less.** Running `shoebox sort` every few minutes from cron (Linux, macOS) or the Task Scheduler (Windows) works today, without new code apart from the check for files still being copied. The author of #57 wrote that a documented cron line "would be fine". The two people on Windows have not answered.
- **Effort,** as the maintainers estimate it. Watch mode with polling and the check for files still being copied: about two weeks of evenings, including testing on Windows by hand. A documented recipe for cron and the Task Scheduler, with the same check: two or three evenings.
- **Configuration.** The two folders are given on the command line today. They could later come from a configuration file; nobody has asked for it.

## Open Questions

- How often would watch mode look at the folder?
- Would a documented Task Scheduler recipe be enough for people on Windows?
