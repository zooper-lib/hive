Welcome back to watch-mode. Here is how we got to where we are.

We started two weeks ago from the three issues, #41, #57 and #63, and the discussion that asks for the same thing. I read all four and the replies under them, and we noticed that every one of them comes from somebody who copies photos from a camera card onto a desktop computer; two of them are on Windows. Then we turned to how shoebox could notice new files at all. I went through what Python's standard library offers for this and found nothing that reports a new file in a folder, so without a dependency watch mode would have to poll the folder every few seconds. We looked at `watchdog`, which would report new files properly, and set it aside, because the README and CONTRIBUTING.md both say shoebox has no dependencies. After that we talked about the moment a photo is still being copied from the card, which led to the finding that any automatic run has to wait until a file has stopped growing. Next we considered doing much less: running `shoebox sort` from cron or the Task Scheduler every few minutes. I went back to the issues and found the comment in #57 that a documented cron line "would be fine"; the two people on Windows had not answered by then. Finally you estimated the effort with the other maintainer: about two weeks of evenings for watch mode, including testing on Windows by hand, and two or three evenings for a documented scheduler recipe, both with the check for files still being copied. All of that is in `ideas/watch-mode/idea.md`.

So what is left is to decide what happens to the idea.

**The idea now:** shoebox sorts new photos without anybody having to remember to run it.

**For it:** the problem is real and simple, and the people who asked describe the same situation. **Against it:** a real `shoebox watch` costs about two weeks of evenings and has to poll; the evenings compete with HEIC support, which 11 issues ask for and which is planned for March. **Uncertain:** whether a scheduled run would be enough. One person said yes; the two on Windows, where the Task Scheduler is the harder setup, have not said.

Say Ana copies 300 photos from her card on a Sunday evening and forgets about them. With a scheduled run, they are sorted within a few minutes, except the one still being copied, which waits for the next run. With watch mode, the same happens within seconds, with a process that keeps running.

Your choices:

- **Pursue watch mode:** what was asked for; two weeks of evenings, which in practice means after HEIC.
- **Pursue the smaller version,** the check for files still being copied and a documented recipe: two or three evenings; it may not be enough for the people on Windows.
- **Park it:** the idea stays as it is and is taken up after the March release, when it is clearer how much time there is.
- **Discard it:** the people who asked keep running shoebox by hand.

I'd park it. With two maintainers in their spare time, HEIC is the bigger request and is already under way, and a few months' wait costs the four people who asked little more than running shoebox by hand a while longer. It gives up a quick answer to them, which the smaller version could have given by March.

What would you like to do with the idea?
