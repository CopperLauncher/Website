---
title: Renderers, ANGLE and drivers
section: Copper features
order: 5
desc: Every renderer in Copper, ANGLE options, renderer plugins, MobileGlues settings and Vulkan drivers.
---
Minecraft needs desktop OpenGL and phones speak OpenGL ES or Vulkan, so a renderer sits in the middle. Pick one under **Settings** and then **Video and renderer**. For a plain-language comparison see [Renderers](faq/renderers.html).

## Built-in renderers

| Renderer | Notes |
|---|---|
| GL4ES (OpenGL ES 2) | Holy GL4ES. Lightweight and fast, limited mod and shader compatibility. |
| LTW (OpenGL ES 3) | 1.17 and newer. Close to GL4ES in speed with much better compatibility. |
| Zink (Vulkan) | All versions. Wide compatibility, slow. |
| Legacy Zink (Vulkan) | All versions, low performance. |
| Freedreno (KGSL) | All versions. KGSL is the Qualcomm Adreno kernel interface, so this only makes sense on Adreno GPUs. |
| Mesa (DRM) and Mesa (DRM, external) | All versions. Advanced, leave them alone unless you know why you need them. |
| MobileGlues (OpenGL ES) | 1.17 and newer. Close to GL4ES in speed, works with Sodium and some shaders. |
| SFPEW/MobileGlues (OpenGL ES) | All versions. SimpleFPEWrapper on top of MobileGlues. It is skipped when the Angelica mod is installed. |

## Renderer plugins

Copper can load renderers from separately installed plugin APKs, using the ZalithLauncher and FCL renderer plugin format. Installed plugins that work on your device show up in the renderer list as **Plugin: name**.

## ANGLE

Under video settings there are two exclusive options:

- **Use ANGLE** uses the ANGLE build that ships with Copper.
- **Use system ANGLE** uses the one your phone provides. It needs Android 15 or newer.

ANGLE is used by the GL4ES, LTW and MobileGlues families when turned on.

## MobileGlues settings

The MobileGlues options are part of Copper and open from the video settings:

- **Renderer settings**: rendering, shader cache size, extensions and advanced options, including ANGLE-only fixes.
- **Multidraw**: choose the emulation mode globally or per function, reorder with drag handles and run the benchmark.
- **GL info**: shows what the renderer reports and uses Copper's bundled ANGLE.
- **About**: developers, license and source links.

## Vulkan drivers

Video settings has a **Vulkan driver manager** (AdrenoTools) where you can import a custom Vulkan driver. The system driver is preferred on non-Adreno devices, and the built-in driver is not used if your device does not support it. Custom drivers also work on devices that are not ARM64.

Advanced users can override `qgl_config.txt` by placing it in the root launcher folder. This only applies to custom drivers imported from the video settings.

## Other display settings

- **Alternate Surface Renderer** is explained in the [FAQ](index.html#faq).
- **Ignore notch** extends the game under the cut-out.
- **Resolution Scaler** lowers the game resolution for better performance.
