---
title: Unsupported mods and clients
section: About
order: 4
desc: Mods that may not work on Android, with workarounds, and clients and mods we do not support.
---
Not everything that works on PC works on a phone. This list is not complete. Much of it comes from PojavLauncher's testing, so results on Copper can differ depending on your renderer. Please report corrections on [Discord](https://dsc.gg/CopperLauncher).

A short version of this list is in the [FAQ](index.html#faq).

## Performance mods and shaders

- [Sodium](https://modrinth.com/mod/sodium), [Embeddium](https://modrinth.com/mod/embeddium) and [Rubidium](https://www.curseforge.com/minecraft/mc-mods/rubidium/files): use **LTW** or **MobileGlues** on 1.17 and newer. On GL4ES they need community patches and are usually not faster than vanilla or OptiFine.
- [Chlorine](https://www.curseforge.com/minecraft/mc-mods/chlorine), [ShadersMod](https://www.minecraftforum.net/forums/mapping-and-modding-java-edition/minecraft-mods/1286604-shaders-mod-updated-by-karyonix): may not work.
- [Iris](https://modrinth.com/mod/iris): works with LTW and MobileGlues with limited shader support. See [Shaders](faq/shaders.html).
- [OptiFine](https://optifine.net/home): works. Render Regions do not.
- OptiFine shaders on GL4ES: only [Open4ES](https://github.com/Open4Es/Open4Es-Shader-Android) shader packs are supported. They work best on Adreno and PowerVR, and Mali GPUs are not supported.
- [Distant Horizons](https://modrinth.com/mod/distanthorizons) (2.0 and newer): needs a community-made Android patch.

## Skyblock mods

[Essential](https://essential.gg/), [Skytils](https://github.com/Skytils/SkytilsMod), [Patcher](https://github.com/Sk1erLLC/Patcher), [NotEnoughUpdates](https://github.com/Moulberry/NotEnoughUpdates/releases) and Skyblock Extras may crash or misbehave. Older versions of Skytils (1.3.0-pre5), Patcher (1.6.1) and NotEnoughUpdates (2.1.1-pre-1) are reported to work.

## Input mods

[MidnightControls](https://github.com/TeamMidnightDust/MidnightControls/releases), [Controllable](https://www.curseforge.com/minecraft/mc-mods/controllable) and [MouseTweaks](https://www.curseforge.com/minecraft/mc-mods/mouse-tweaks) almost never work because they are not made for Android input.

## Other mods

- [Mekanism](https://www.curseforge.com/minecraft/mc-mods/mekanism) and [Immersive Portals](https://www.curseforge.com/minecraft/mc-mods/immersive-portals-mod): try the Zink renderer. Immersive Portals also needs the `GL_EXT_clip_cull_distance` extension.
- [Create](https://www.curseforge.com/minecraft/mc-mods/create) and [Flywheel](https://www.curseforge.com/minecraft/mc-mods/flywheel): on GL4ES turn Flywheel off with `/flywheel backend off` (Adreno only), or use Zink. LTW has a known issue with Create on our roadmap.
- [Legacy4J](https://modrinth.com/mod/legacy4j): set `selectedControllerHandler` in `options.txt` to `0`.
- [ReplayMod](https://www.replaymod.com/): needs the FFmpeg plugin, see [Exporting videos with Replay Mod](faq/ffmpeg.html).
- [Dynamic Surroundings](https://www.curseforge.com/minecraft/mc-mods/dynamic-surroundings): white textures on 1.12.
- [Immersive Engineering](https://www.curseforge.com/minecraft/mc-mods/immersive-engineering): works on 1.12.
- [Scannable](https://www.curseforge.com/minecraft/mc-mods/scannable): works on 1.12.
- [ItemPhysic](https://www.curseforge.com/minecraft/mc-mods/itemphysic): the [Lite](https://www.curseforge.com/minecraft/mc-mods/itemphysic-lite) version works.
- [MrCrayfish's Gun Mod](https://www.curseforge.com/minecraft/mc-mods/mrcrayfishs-gun-mod): broken on 1.16.5.
- [Immersive Vehicles](https://www.curseforge.com/minecraft/mc-mods/minecraft-transport-simulator): only broken on Forge.
- WebDisplays, Axiom, Quartz, Physics Mod, Colormatic, RandomPatches, Smooth Font, Applied Energistics, Zombe and Immersive Railroading: known to cause problems.
- [DiscordRPC](https://www.curseforge.com/minecraft/mc-mods/discordrpc): if your client crashes because of it, contact its developers.

## Unsupported clients

Standalone clients cannot run inside another launcher: BatMod, LabyMod, MysteryMod, Lunar Client, Badlion Client, Salwyrr Client, Pizza Client, Cheeto Client, Ares Client, and others. Cheat and hacked clients such as Meteor Client and 3arthh4ck are not supported either, and neither are NSFW mods. See the [FAQ](index.html#faq) for the full list.

## Credits

The original PojavLauncher list was put together with help from [Mathias-Boulay](https://github.com/Mathias-Boulay/), [ZenZenXDz](https://github.com/ZenZenXDz), [revoscode](https://github.com/revoscode) and [GaucovyAero](https://github.com/GaucovyAero).
