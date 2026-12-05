---
title: Custom Java arguments
section: Going further
order: 4
desc: Where to add JVM arguments in Copper and a few common ones.
---
## Add arguments to one instance

1. Open the instance editor with the pencil next to the instance.
2. Tap **JVM Launch arguments**.
3. Type the arguments you want.
4. Tap **Save**.

## Add arguments to every instance

Open **Settings**, then **Java Tweaks**, then **JVM Launch arguments**.

!!! warning
    Wrong arguments can stop the game from starting. Change one thing at a time.

## Common arguments

| Argument | What it does |
|---|---|
| `-XX:ActiveProcessorCount=8` | Helps if Minecraft reports your CPU wrongly, for example as "5x null" or "9x null". Set the number to your core count. |
| `-Dsodium.checks.issue2561=false` | Avoids some common crashes when Sodium runs with the LTW renderer. |

Memory is set separately under **Java Tweaks**, **Memory allocation**, see [Logs, RAM and sharing](features/logs-and-sharing.html).
