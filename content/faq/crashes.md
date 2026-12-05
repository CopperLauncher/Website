---
title: Random crashes during gameplay
section: FAQ
order: 2
desc: Memory allocation is the most common cause of random crashes.
---
Check that you are not getting the memory warning at launch. If you are close to the limit but not over it, the allocation can still be the cause. Try 100 to 250 MB less than the maximum, depending on your device.

If you use a big modpack and see `java.lang.OutOfMemoryError` in the log, you might be crashing because you gave the game too little memory instead.

The highest allocation is not the fastest. You can often gain tens of FPS by finding the value that runs best on your device.

Change the allocation under **Settings**, **Java Tweaks**, **Memory allocation**. You can tap the number and type it. See [Logs, RAM and sharing](features/logs-and-sharing.html).

Still crashing? Share your log, see [Logs, RAM and sharing](features/logs-and-sharing.html), and ask on [Discord](https://dsc.gg/CopperLauncher).
