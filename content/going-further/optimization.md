---
title: Optimizing the game
section: Going further
order: 1
desc: Mods, settings and memory tips for a smoother game on a weak or hot phone.
---
If Minecraft runs badly on your device there are many things you can try, from mods to renderer and memory settings.

## Pick the right renderer

The renderer matters more than anything else. GL4ES is the fastest for old and plain versions, LTW and MobileGlues are nearly as fast and work with far more mods. See [Renderers](faq/renderers.html).

## Optimization mods

- Install [Sodium](https://modrinth.com/mod/sodium) on Fabric with the LTW or MobileGlues renderer, or use a modpack that is built for mobile, see [Modpacks](going-further/modpacks.html).
- Install [OptiFine](https://optifine.net) for old versions. Download the OptiFine version that matches your Minecraft version, then run the installer from the home screen with **Execute a .jar**.

## Resolution and display

- Lower the **Resolution Scaler** in the settings. 75 to 80 percent is hard to notice and saves a lot of GPU time.
- Try **Alternate Surface Renderer**. It can raise FPS numbers or it can stutter, so test both.
- Turn off **Force 4x MSAA** in your phone's developer options, see [the FAQ](index.html#faq).

## Memory

More RAM is not always faster. Try values 100 to 250 MB below your maximum and find what runs best on your device. See [Random crashes](faq/crashes.html).

## Java arguments

Some arguments help specific problems, see [Custom Java arguments](going-further/jvm-arguments.html).

## Keep it cool

Phones throttle when they get hot. Take the case off, avoid charging while playing and close other apps.
