---
title: Supported Minecraft versions
section: About
order: 3
desc: Which Minecraft versions and loaders run in Copper, and known exceptions.
---
With every new Minecraft release comes the question: will it work in Copper?

Copper can run almost every version, from `rd-132211` to the 26.x snapshots, including Combat Test versions. Use **Old-alpha**, **Old-beta**, **Snapshot** and **Release** in the version picker to find what you need.

## Mod loaders

Fabric, Quilt, Legacy Fabric, Forge, NeoForge and OptiFine install from inside the launcher. BTA (Better than Adventure!) has its own installer too, and uses LTW by default from 8.0 on. See [Instances and mod loaders](features/instances-and-loaders.html).

## Java

Old versions use Java 8 and new ones need a newer runtime. See [Which Java version to use?](faq/java-version.html).

## 32-bit devices

32-bit devices cannot run Minecraft 1.20.5 or newer, see [32-bit devices](faq/32-bit.html).

## Known issues

- The 3D Shareware build is broken with GL4ES because of shader compilation errors.
- Holy GL4ES does not support Minecraft 1.21.6 or newer. Use LTW or MobileGlues.
- The full list is on the [bug tracker](https://github.com/CopperLauncher/Copper-Android/issues).
