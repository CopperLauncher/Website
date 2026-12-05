---
title: Changelog
section: Patch notes
order: 1
desc: What changed in every Copper release, from 1.0.0 to the current development builds.
---
Release notes for Copper. The newest builds are always on the [releases page](https://github.com/CopperLauncher/Copper-Android/releases), and early builds are on [nightly.link](https://nightly.link/CopperLauncher/Copper-Android/workflows/android/v3_openjdk?preview).

## 1.0.3 (in development) {: #v1-0-3 }

Available in nightly builds. Not a release yet.

**Look and feel**

- Material 3 Expressive shapes, tonal cards, pill buttons, soft text fields and chips, and thick rounded progress bars. Menu buttons and tab chips square off while pressed and go pill while selected.
- A morphing loading shape replaces every spinner, and linear indicators replace the old horizontal progress bars.
- New **Animation style** setting with 20 styles that drive screen transitions, dialogs, lists and the button press effect.
- Wiki button now opens the new Copper website.

**Home screen**

- Movable and resizable home tiles on an 8-column grid, with edit mode, instance tiles, text tiles and separators. The left sidebar is a tile board too.
- Share or import your whole layout as a `.json` file.
- Fullscreen wallpaper with blur, wallpaper on other screens, tile opacity, frosted tiles and infinite tiles.

**Instances and renderers**

- New loader screen for creating instances: Fabric, Quilt, Legacy Fabric, Forge, NeoForge and BTA.
- Legacy Fabric and BTA chips in the content filters, and the loader is stored on the instance so they are not detected as plain Fabric.
- Renderer plugin support, using the ZalithLauncher and FCL plugin format.
- NeoForge 26.1 and newer show correct four-part versions.
- MobileGlues benchmark and GL info use Copper's bundled ANGLE.

**Downloads and logs**

- Mods, resource packs, shader packs, datapacks and worlds download in parallel, up to four at once. In landscape a loading indicator shows what is running.
- The log screen uses a capped ring buffer (5000 lines, 2000 characters per line), so heavy output no longer runs out of memory.
- New pixel icons for MobileGlues and launcher appearance settings.

## 1.0.2 (2026-11-03) {: #v1-0-2 }

**Highlights**

- Vulkan driver manager (AdrenoTools): import custom Vulkan drivers in the video settings. From MojoLauncher.
- MobileGlues settings are now normal preference fragments inside Copper. No more separate activity or Compose UI.
- Skin manager for local and Ely.by accounts. The cape list is cached for a week and has an offline fallback.
- Browse and manage worlds, datapacks and screenshots. `.mrpack` export.
- Many fixes to the downloader, touch input and cursor, from MojoLauncher.
- Custom cursor from XDAetherium by Promastergame.

**Graphics and Vulkan**

- The system Vulkan driver is preferred on non-Adreno devices, and the built-in driver is not used if your device does not support it.
- Custom drivers also work on non-ARM64 devices.
- Override `qgl_config.txt` by putting it in the root launcher folder (only with custom drivers imported in video settings).

**Accounts and login**

- If Ely.by is down the launcher switches to a local account and warns you (untested).
- The Microsoft login webview keeps focus and DOM storage is on.

**Instances and content**

- `.mrpack` export, instance home screen shortcut and custom cursor.
- Browse and manage worlds, datapacks and screenshots, with pixel icons and a two-column gallery.
- New **Category** filter in the content and modpack browsers.
- Instance icon picker.

**Downloader and assets**

- Partial downloads are stored separately and only resume from part files, with a setting to clear them.
- Fixed asset locations and virtual assets, and hashed assets that were not unique.
- Better support for interrupted downloads, and a proper error when a download has no URL.
- Fixed swapped natives for x86 and x86_64.

**Input and game**

- Fixed touch clicks in the in-game GUI, fixed cursor jumps after SDL warp, better pointer capture focus handling and a fixed server pinger.

**Runtime and JVM**

- Updated MojoExec a few times, including the search path fix. Updated authlib-injector, NoBlocklist and SDL.
- Runtime info is added to the launcher info log.

Contributors: MaxJubayerYT, ImEX21, JustNotJhon, grosioso and Promastergame, plus changes from upstream MojoLauncher.

## 1.0.1 (2026-10-14) {: #v1-0-1 }

**Highlights**

- New MobileGlues settings from Pojav Glow Worm by Vera-Firefly, ported by WOOD6563.
- SFPEW renderer ported from PojavLauncher.
- Content details: tap any content to see its description, gallery, versions and changelog.
- Runtime manager: manual JRE download, one runtime download at a time.
- Native file dialogs (LWJGL tinyfd and NFD) bridged to the Android file manager, so mods can import files in game.
- `minSdk` raised from 21 to 23.

**Renderer and graphics**

- Updated the bundled ANGLE driver, and fixed the system ANGLE library paths.

**UI**

- Show incompatible button on the content detail screen, and landscape is the default.
- Description images, tap-to-browse in the manage pane, download and favorite counts, and avatar refresh.
- Content detail panes, better filter cards and a reworked filter dialog (landscape).
- The account bar opens on tap only, so the notification panel no longer opens it by accident.
- Instance list refresh, and rounded content logos.

**Game launching and compatibility**

- BTA: LTW by default on 8.0 and newer, LWJGL3 on 7.3 and newer, more tested versions, and LWJGL version detection from the client jar.
- MoJson: environment variables can be passed through version JSON.
- Synced with MojoLauncher `v3_openjdk`, including the big renaming of `app_pojavlauncher` to `app_mojo`.

## 1.0.0 (2026-10-07) {: #v1-0-0 }

The first Copper release. What changed from MojoLauncher to Copper:

- MobileGlues renderer, by WOOD6563.
- In-app Minecraft skin and cape manager.
- Content manager and browser, ported from the earlier Copper app.
- Share logs to mclo.gs.
- Tap the RAM value to type the amount.
- The launcher is fully Material 3 with themes.
- Animations, which you can turn off in Launcher appearance.
- Freedreno and Zink renderers, and Ely.by accounts, from MojoLauncher.
- Fullscreen launcher, by WOOD6563.

## Offline mode is now local accounts {: #local-accounts }

Offline mode has been replaced by local accounts. A local account still lets you play Minecraft offline, but it does not let you download Minecraft. To download the game you have to sign in with an online account (Microsoft or Mojang) that owns Minecraft.

Copper does not support piracy and never will. You must buy Minecraft legally and follow Mojang's Terms of Service. You can buy Minecraft on [minecraft.net](https://www.minecraft.net/).

This note is adapted from the PojavLauncher patch notes.
