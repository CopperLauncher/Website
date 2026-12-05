---
title: Instances and mod loaders
section: Copper features
order: 4
desc: Creating vanilla, loader and modpack instances, the instance editor, .mrpack export and shortcuts.
---
Copper uses instances instead of profiles. Each instance keeps its own game data, so different mod setups never interfere with each other.

## Creating an instance

Tap the instance selector at the bottom right and choose **Create new instance**.

- **Create vanilla instance** for plain Minecraft. Tap the version box to pick a version.
- **Create a loader instance** opens the loader screen with Fabric, Quilt, Legacy Fabric, Forge, NeoForge and Better than Adventure! (BTA). Each one has its own installer screen that returns to where you started.
- **Create modpack instance** imports a `.mrpack` or CurseForge `.zip`, or one you find in the modpack browser.

NeoForge on Minecraft 26.1 and newer uses four-part version numbers and Copper shows them correctly.

## The instance editor

Tap the pencil next to the instance to edit it.

- **Icon**: tap the icon to choose from Gallery, Fabric, Forge, Quilt, NeoForge or Default. Instance icons have rounded corners everywhere.
- **JVM launch arguments**, see [Custom Java arguments](going-further/jvm-arguments.html).
- **Shared data** stores the game data in a shared folder instead of the instance folder.
- **Export .mrpack** saves the instance as a Modrinth modpack. The `config`, `mods`, `resourcepacks`, `shaderpacks` and `options.txt` entries are ticked by default and you can change the selection in the file tree.
- **Home screen shortcut** puts a launcher icon for this instance on your Android home screen.

## Loader detection

The loader is stored on the instance, so Legacy Fabric and BTA instances are not mistaken for plain Fabric. Manage Content uses it to filter results, and the Minecraft version is detected even before vanilla has been downloaded.
