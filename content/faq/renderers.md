---
title: Renderers
section: FAQ (Android)
order: 13
desc: What renderers are, and which one to choose for speed, mods or shaders.
---
Minecraft runs on OpenGL, but phones mostly support OpenGL ES and Vulkan. Renderers translate between them. Which one you pick changes speed, mod support and shader support more than any other setting.

For the full list in the app see [Renderers, ANGLE and drivers](features/graphics.html).

## Holy GL4ES

- Optimized for speed. Use it when you want the most FPS on vanilla and OptiFine.
- Supports OpenGL 2.1 and converts shaders on the fly.
- Limited compatibility with mods and shaders, and it does not support Minecraft 1.21.6 and newer.

## LTW (Large Thin Wrapper)

- About as fast as GL4ES, for Minecraft 1.17 and newer.
- Supports most of OpenGL 3.x on top of OpenGL ES 3.0.
- Good mod compatibility, for example Sodium and its family. Some official shader packs run too, depending on your GPU.
- Known issue: Xaero's map mods can show tinted colours.

## MobileGlues

- About as fast as GL4ES, for Minecraft 1.17 and newer.
- Good compatibility with Sodium and some shader packs.
- Has its own settings screen with shader cache, extensions and multidraw options.

## Zink

- Compatible with almost every mod and shader pack, but very slow.
- Needs Vulkan. Adreno GPUs can use the Turnip driver for best results. Adreno without a working driver will crash.
- If Zink worked and stopped, see [Zink doesn't work](faq/zink-not-working.html).

## Others

SFPEW, Freedreno, Mesa and renderer plugins are described in [Renderers, ANGLE and drivers](features/graphics.html).
