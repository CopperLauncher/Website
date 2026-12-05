---
title: Finding the log file
section: FAQ (Android)
order: 3
desc: Where latestlog.txt lives on Android 10 and newer, and on older versions.
---
Pressing **Share log file** on the home screen is usually enough, and **Share to mclo.gs** gives you a link. If you need the file itself:

## Android 10 and newer

`/storage/emulated/0/Android/data/com.maxjubayeryt.copper/files/latestlog.txt`

1. Install a file manager that can see app folders, for example [Files by Marc](https://play.google.com/store/apps/details?id=com.marc.files).
2. Open the menu in the top left, pick Copper, then `latestlog.txt`.

If Copper does not appear in the menu, open or close Copper once. If that does not help, restart your phone. [ZArchiver](https://play.google.com/store/apps/details?id=ru.zdevs.zarchiver) or [MiXplorer](https://mixplorer.com/) with [Shizuku](https://play.google.com/store/apps/details?id=moe.shizuku.privileged.api) also work.

## Android 9 and older

`/storage/emulated/0/games/PojavLauncher/latestlog.txt`

Any file manager can open this folder. The folder name is kept for compatibility with PojavLauncher.
