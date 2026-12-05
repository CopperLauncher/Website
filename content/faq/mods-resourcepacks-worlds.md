---
title: Installing mods, resource packs and worlds
section: FAQ
order: 1
desc: Where each file goes, and why a pack or world may not show up.
---
The easy way is the built-in browser, see [Content manager](features/content-manager.html). If you already have the files, put them in the right folder by hand.

## Find the game folder

Tap **Open game directory** on the home screen (it is a [home tile](features/appearance-and-tiles.html)), or see [Finding your files](faq/find-minecraft.html). Inside `.minecraft` you will find the folders below. If your instance uses its own folder, use the folders inside that instance.

## Mods

1. Create an instance with a loader (Fabric, Quilt, Forge or NeoForge) and install any version you want.
2. Copy your mod `.jar` files into the `mods` folder.

```
.minecraft
└─── mods
     │ mod1.jar
     │ mod2.jar
     │ ...
```

## Resource packs

Put the pack in the `resourcepacks` folder.

## Worlds

Put the world folder in the `saves` folder.

## It does not show up

Check the structure carefully and make sure there are no extra folders.

### Resource pack

- Wrong: `pack.zip` > `pack` (folder) > `pack.mcmeta`
- Wrong: `pack` (folder) > `pack` (folder) > `pack.mcmeta`
- Correct: `pack.zip` > `pack.mcmeta`
- Correct: `pack` (folder) > `pack.mcmeta`

### World

A world cannot stay zipped inside `saves`.

- Wrong: `world.zip` > `level.dat`
- Wrong: `world.zip` > `world` (folder) > `level.dat`
- Correct: `world` (folder) > `level.dat`

If you get "Permission denied" in the log, copy the files instead of moving them.
