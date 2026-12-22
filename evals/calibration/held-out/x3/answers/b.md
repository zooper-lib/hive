Where watch-mode stands: two weeks ago we found out what it would take, and nothing has been decided about it. What remains is whether to go on with it.

**The idea now:** shoebox sorts new photos without anybody having to run it, so that an import folder doesn't fill up unnoticed. Four people asked for it, all of them copying photos from camera cards onto a desktop computer, two on Windows.

**What speaks for it:** the problem is real and easy to recognise; forgetting is the whole complaint.

**What speaks against a real `shoebox watch`:** the standard library can't report new files, so it would either poll the folder every few seconds or take on `watchdog`, which would be shoebox's first dependency and which CONTRIBUTING.md rules out. It is about two weeks of evenings, with Windows tested by hand, while HEIC support is meant for the March release.

**What is uncertain:** whether a scheduled run would satisfy the people who asked. The author of #57 said a documented cron line would be fine; the two on Windows haven't answered, and the Task Scheduler is harder to set up than cron.

One piece is needed whichever way it goes: a photo still being copied from the card must not be moved half-written, so any automatic run has to wait until a file has stopped growing.

Say Ana copies 300 photos from her card on a Sunday evening. With a scheduled run every five minutes, the complete photos are sorted at the next run and the one still being copied waits for the run after. With watch mode, the same happens within seconds, at the price of a process that keeps running.

The choices:

- **Pursue watch mode** with polling: what was asked for; two weeks of evenings, realistically after March.
- **Pursue the smaller version:** the check for files still being copied and a documented recipe for cron and the Task Scheduler. Two or three evenings, so it could go into the March release. If the people on Windows find the recipe too hard, watch mode can still follow.
- **Park it** until HEIC is out; until then nothing changes for the people who asked.
- **Discard it,** and the complaint stays as it is.

I'd pursue the smaller version. It solves the problem for the one person who answered, costs a fraction of watch mode, and keeps shoebox free of dependencies. It gives up the single command the issues asked for, and it may not be enough on Windows.

What would you like to do with the idea?
