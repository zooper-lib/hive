Watch-mode: the exploration two weeks ago got as far as what it would take, and the idea is waiting for a decision. Here is what it comes to.

**The idea** is that shoebox sorts photos as they arrive, so that nobody has to remember to run it after copying a camera card. Three issues and a discussion ask for it, all from people who copy cards onto a desktop computer, two of them on Windows.

**For:** the problem is easy to recognise and nobody has to be persuaded of it. **Against:** the standard library has no way to report a new file, so watch mode would poll the folder every few seconds; the alternative, `watchdog`, would be shoebox's first dependency, which CONTRIBUTING.md rules out. It is about two weeks of evenings, with Windows tested by hand, beside the HEIC work planned for March. **Uncertain:** whether a scheduled run would do instead. The author of #57 said a documented cron line would be fine; the two Windows users haven't answered.

Whatever is built, a file still being copied from the card must not be sorted half-written; any automatic run has to wait until a file stops growing.

Think of one of the two Windows users. To get a scheduled run, they open the Task Scheduler, create a task with a trigger, an action, the path to Python and the two folders, and hope it runs when the computer wakes up. With watch mode, they type `shoebox watch ~/Import ~/Pictures` once, or put it in their startup folder.

The choices:

- **Pursue watch mode** with polling: the command that was asked for; two weeks of evenings, probably after the March release.
- **Pursue the smaller version:** the check for growing files and a documented recipe for cron and the Task Scheduler; two or three evenings.
- **Park it** until after March; until then nothing changes for the people who asked.
- **Discard it:** they keep running shoebox by hand.

I'd pursue watch mode, with polling. The people who asked forgot to run a command; a scheduler entry asks them to set up something harder instead, and the half of them on Windows have the harder setup and have not said it would do. Polling keeps the promise of no dependencies, and waking every few seconds costs little on a desktop computer, where all four requests come from. It gives up two weeks of evenings that the smaller version would leave free, and it puts the answer to these four people after HEIC.

What would you like to do with the idea?
