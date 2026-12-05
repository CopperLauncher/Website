---
title: Content manager and browser
section: Copper features
order: 2
desc: Browse and install mods, modpacks, resource packs, shaders, datapacks and worlds, and manage screenshots.
---
Copper has a content browser and a content manager built in. You never have to copy files by hand unless you want to.

## Browse content

Tap **Browse Content** on the home screen and choose what you are looking for. Results come from [Modrinth](https://modrinth.com) and [CurseForge](https://www.curseforge.com), and you can pick a single source in the filters.

| Type | Where it comes from |
|---|---|
| Mods | Modrinth and CurseForge |
| Modpacks | Modrinth and CurseForge, imported as `.mrpack` or CurseForge `.zip` |
| Resource packs | Modrinth and CurseForge |
| Shader packs | Modrinth and CurseForge |
| Datapacks | Modrinth and CurseForge, installed into a world you choose |
| Worlds | CurseForge, extracted into `saves` |

### Filters

The filter button opens a dialog with the loader (Fabric, Quilt, Forge, NeoForge, Legacy Fabric and BTA), a **Category** section, the Minecraft version and the search source. A category that exists on both sources filters both. A category that only one source has returns nothing from the other.

### Result cards

Cards show the download and favorite counts and an **Install**, **Update** or **Installed** button. The button uses the newest version that fits your filters.

### Content details

Tap a result to see its **Description**, **Gallery**, **Changelog** and **Versions**. In landscape the details sit in the left pane and the versions in the right. Each version has **Install**, **Update**, **Downgrade** or **Installed**. Use **Show incompatible** to list versions that do not match your instance. They are dimmed and labelled.

Descriptions are rendered in the app, including tables, task lists, code blocks, images, SVG badges and video links.

## Manage content

Tap **Manage Content** on the home screen, or the pencil on an instance tile. Pick the instance and the type of content.

- Installed items can be switched, updated and removed.
- The update check runs against Modrinth and CurseForge.
- Use **+** to browse for more or to add a file from your device.
- Worlds and datapacks are managed per instance. Datapacks are managed per world.
- **Screenshots** can be managed here, in a two column gallery that opens the original image.

## Downloads

Mods, resource packs, shader packs, datapacks and worlds download in parallel, up to four at once. Modpacks and the game itself download one at a time. In landscape a loading indicator next to the settings button shows everything the launcher is doing, and tapping it lists what is running with size and speed.

## Your own CurseForge key

Under the miscellaneous settings you can enter your own CurseForge API key, or turn CurseForge off if you only want Modrinth.

!!! tip "If a mod crashes the game"
    Check that the mod version matches your Minecraft version and your loader. See [I have a mod conflict](faq/mod-conflict.html).
