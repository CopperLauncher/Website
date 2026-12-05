---
title: Building from source
section: Getting started
order: 2
desc: Clone Copper-Android with its submodules and build the APK with Gradle.
---
Building takes time, a good connection and some patience. Building on a phone with [Termux](https://termux.dev) can work, but we cannot help with it.

## Get the code

```
git clone --recursive https://github.com/CopperLauncher/Copper-Android
cd Copper-Android
```

The `glfw`, `mojoexec`, `sdl` and `NoBlocklist` folders are git submodules, so `--recursive` matters. If you already cloned without it, run `git submodule update --init --recursive`.

## Build the launcher

The Gradle build downloads the components it needs.

```
./gradlew :app_mojo:assembleDebug
```

On Windows use `.\gradlew.bat` instead of `./gradlew`.

!!! warning "Windows symlinks"
    Make sure `mojoexec`, `sdl` and `glfw` are symlinked into `app_mojo/src/main/jni/` before building on Windows.

## CI builds

The repository has an **Android CI** workflow that builds the debug, no-runtime and release APKs on every push. Read `.github/workflows/android.yml` if you want to reproduce the exact steps. The LTW and Mesa libraries are pulled in as prebuilt artifacts during that workflow.

## Java runtimes

The full debug build bundles the Java runtimes. The `noruntime` flavour does not, and then you install a runtime from the in-app Runtime Manager, see [Installing Java runtimes](faq/java-runtimes.html).

## Contributing a change

Fork the repository, create a branch, and open a pull request that explains what the change does and how to test it. More in [Contributing code](contribute/code.html).
