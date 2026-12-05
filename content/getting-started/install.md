---
title: Installing Copper
section: Getting started
order: 1
desc: Download Copper from GitHub Releases, nightly builds or GitHub Actions.
---
Copper is an Android app. Install it from one of the sources below and nothing else. If a website or app store claims to host Copper, it is not ours.

!!! note "Android only for now"
    There is no iOS or iPadOS version of Copper yet. Everything on this wiki is about the Android app.

## GitHub Releases

This is the recommended way. Open the [latest release](https://github.com/CopperLauncher/Copper-Android/releases/latest), download the `.apk` and install it like any other app.

## Nightly builds

Early builds that follow the `v3_openjdk` branch. They have the newest features and the newest bugs.

1. Open the [nightly.link page](https://nightly.link/CopperLauncher/Copper-Android/workflows/android/v3_openjdk?preview).
2. Download `app-debug` (this is the one most people want).
3. Unzip it and install the `.apk`.

<details markdown="1">
<summary>Download from GitHub Actions (needs a GitHub account)</summary>

1. Open the [Copper-Android](https://github.com/CopperLauncher/Copper-Android) repository and switch to the **Actions** tab.
2. Select **Android CI** in the workflow list.
3. Pick a run with a green checkmark on the branch you want. `v3_openjdk` is the right one for most people.
4. Under **Artifacts**, download one of these:
    - `app-debug` is a full build with the Java runtimes inside. Pick this one if unsure.
    - `app-debug-noruntime` is smaller and has no Java runtime. You have to add one yourself, see [Installing Java runtimes](faq/java-runtimes.html).
    - `app-release` is the signed release build.
5. Unzip the download and install the `.apk`.

</details>

## Build from source

See [Building from source](getting-started/build-from-source.html).

## After installing

1. Open Copper and sign in, see [Signing in](getting-started/sign-in.html).
2. Tap the instance selector at the bottom right and create an instance.
3. Tap **Play**. The first launch downloads the game files, so stay on Wi-Fi.

If Android refuses to install the file, read [Parsing error](faq/parsing-error.html) and [App not installed](faq/app-not-installed.html).
