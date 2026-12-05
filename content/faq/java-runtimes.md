---
title: Installing Java runtimes
section: FAQ (Android)
order: 8
desc: Download a runtime inside Copper, or import one by hand for the no-runtime build.
---
Open **Settings**, then **Java Tweaks**, then **Runtime Manager**.

## Download a runtime inside Copper

Runtimes that are not installed yet (Internal-17, Internal-21 and Internal-25) are listed after the installed ones with a **Download** button. Copper downloads the runtime from the JRE download server, checks it against a signature bundle and installs it. Only one download can run at a time.

Java 8 is not listed because it is bundled in the app. Devices with an x86 processor do not get the Java 21 and newer entries.

## Import a runtime by hand

Use this with the `app-debug-noruntime` build, or to update a runtime yourself.

1. Get a runtime built for Android. [android-openjdk-build-multiarch](https://github.com/MojoLauncher/android-openjdk-build-multiarch) builds Java 8 and [android-openjdk-build-17-25](https://github.com/MojoLauncher/android-openjdk-build-17-25) builds Java 17, 21 and 25.
2. Open the repository's **Actions** (or **Releases**) page and download the packaged runtime. You need a GitHub account to download Actions artifacts.
3. Download the runtime package, not the full JDK. Your game might crash with a JDK.
4. Extract the zip with a file manager such as [ZArchiver](https://play.google.com/store/apps/details?id=ru.zdevs.zarchiver) or [MiXplorer](https://mixplorer.com/) so that you have the `.tar.xz`.
5. In the Runtime Manager tap **Add new** and select the `.tar.xz` you extracted.

## Set the default

Tap **Set default** on the runtime you want to use. You must keep at least one runtime installed.
