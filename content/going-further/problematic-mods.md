---
title: Problematic mods and common fixes
section: Going further
order: 6
desc: Workarounds for RLCraft, Better Than Wolves and Valkyrien Skies on Android.
---
## RLCraft

To run RLCraft you have to remove these mods:

- Custom Main Menu
- Fancy Block Particles
- Dynamic Surroundings
- Sound Filters

Credit to [kasrarouhi](https://github.com/kasrarouhi).

## Better Than Wolves (BTW)

This is the short version. The [full guide](https://www.mediafire.com/file/3ex8b12pvwb2g9m/INSTALL_BTW_updated_v1.2.pdf/file) has screenshots and is recommended.

1. Install a text editor, an archive manager and RAR from Google Play if you do not have them.
2. Download the [BTW installer](https://github.com/BTW-Community/legacy-fabric-installer/releases/tag/1.1.1-btw).
3. In Copper, tap **Execute a .jar**, pick the installer and install.
4. Launch the game. It will crash and that is normal.
5. Check the `.jar` in `.minecraft/versions/cursed-fabric-btw-version-name`. If it is not about 5 MB it is corrupted. Replace it with the vanilla 1.5.2 `.jar`, named `cursed-fabric-btw-version-name.jar`.
6. Create a `1.5.2-custom` version by copying vanilla 1.5.2 and renaming its files. Remove the `client` downloads, change the `id` to `1.5.2-custom`, change `mainClass` from `net.minecraft.launchwrapper.Launch` to `net.minecraft.client.Minecraft`, and remove the `asm-all` dependency downloads.
7. To fix your username, add `"minecraftArguments": "--assetsDir ${assets_root} --username ${auth_player_name} --session ${auth_session}",` to your `cursed-fabric-loader-btw-version-name.json`.
8. Download the [BTW mod](https://github.com/BTW-Community/Cursed-BTW/releases/tag/v0.5-beta-v2.1.1) `.jar` and put it in the `mods` folder.
9. Patch the Cursed Fabric `.jar` in `.minecraft/libraries/com/github/minecraft-cursed-legacy/cursed-fabric-loader/btw-version-name/`. Download the [AppletMain patch](https://github.com/ItAnthon/AppletMain-Patch) and copy the patched `AppletMain.class` into `net/fabricmc/loader/entrypoint/applet/AppletMain.class` inside that `.jar`, using RAR.
10. Replace the old `.jar` with the patched one and keep the same file name.
11. Launch the game.

Credit to [GaucovyAero](https://github.com/gaucovyaero/) and [ItAnthon](https://github.com/ItAnthon).

## Valkyrien Skies 2

As of 2024-09-09 there is no known way to run Valkyrien Skies 2 in single player on Android. You can join a server. Hosting a server that can run VS2 inside Termux is possible but hard. [sa1672ndo](https://github.com/sa1672ndo) made a script that automates it: [vs2termux](https://github.com/sa1672ndo/vs2termux).
