---
title: Shaders
section: FAQ (Android)
order: 12
desc: Shader packs that work with LTW and MobileGlues, and the setup you need.
---
Shaders need a renderer with enough OpenGL support. Use **LTW** or **MobileGlues**, on Minecraft 1.17 or newer, with [Sodium](https://modrinth.com/mod/sodium) and [Iris](https://modrinth.com/mod/iris) in your `mods` folder. Download shader packs from **Browse Content**, then **Shader Packs**. Manage them in **Manage Content**.

Support depends heavily on your GPU. Mali GPUs have more bugs than Adreno.

## Tested shader packs

This list is inherited from the PojavLauncher project and was tested with LTW. Please report what works on Copper in our [bug tracker](https://github.com/CopperLauncher/Copper-Android/issues) or on [Discord](https://dsc.gg/CopperLauncher).

| Status | Shader | Notes | Last checked | Tested on |
|---|---|---|---|---|
| Minor bugs | [BSL Original](https://modrinth.com/shader/bsl-shaders) | No water reflection, AO shadow line bug (Mali) | 2025-01-20 | Poco X6 Pro |
| Minor bugs | [BSL Classic](https://modrinth.com/shader/bsl-shaders-classic) | No water reflection, AO shadow line bug (Mali) | 2025-01-20 | Poco X6 Pro |
| Works | [MakeUp - UltraFast](https://modrinth.com/shader/makeup-ultra-fast-shaders) | None | 2025-01-20 | Poco X6 Pro |

## Open4ES

Famous shader packs such as SEUS, converted to work with GL4ES. See the [Open4ES repository](https://github.com/Open4Es/Open4Es-Shader-Android).
