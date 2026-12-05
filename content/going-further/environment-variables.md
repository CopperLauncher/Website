---
title: Environment variables
section: Going further
order: 5
desc: Add environment variables with custom_env.txt, for example to tune Zink.
---
Copper reads a file called `custom_env.txt` before the game starts and sets every line in it as an environment variable.

## Create the file

1. Open the root launcher folder, see [Finding your files](faq/find-minecraft.html). It is the folder that contains `.minecraft` and `latestlog.txt`.
2. Create a text file called `custom_env.txt` there.
3. Write one `NAME=value` per line.

```
MESA_GL_VERSION_OVERRIDE=4.6
MESA_GLSL_VERSION_OVERRIDE=460
```

Only the first `=` splits the line, so values can contain `=`. A line without `=` is not valid and can break the launch, so do not leave stray text in the file.

## Check that it worked

Each variable is printed to the log as `Added custom env: NAME=value`. See [Logs and sharing](features/logs-and-sharing.html).

## Per version variables

Version JSON files can pass environment variables too (MoJson). That is for advanced users and modpack authors.
