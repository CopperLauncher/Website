---
title: Custom Minecraft versions
section: Going further
order: 2
desc: Make a modified copy of an old Minecraft version, for mods and modpacks that need it.
---
This guide is for old mods and modpacks that need Minecraft 1.2.4 or older. It is not for newcomers.

!!! warning "Not for Babric or Cursed Fabric"
    This guide does not apply to Babric or Cursed Fabric. Copper has built-in support for BTA (Better than Adventure!) and Legacy Fabric instead, see [Instances and mod loaders](features/instances-and-loaders.html).

## Steps

1. Install a file manager that can edit text and open archives, for example [MiXplorer](https://forum.xda-developers.com/showpost.php?p=23109280&postcount=2) with the [MiX Archive](https://play.google.com/store/apps/details?id=com.mixplorer.addon.archive) add-on.
2. Make a copy of the Minecraft version you want to modify, in `.minecraft/versions`.
3. Rename the copied **folder**, **.jar** and **.json** to your custom name, for example `foo`, `foo.jar` and `foo.json`.
4. Open the custom `.json` in a text editor.
5. Remove the `"downloads": { "client": ... }` entry.
6. Change `"id": "1.2.4"` to `"id": "foo"` (your custom name).
7. Change `"mainClass": "net.minecraft.launchwrapper.Launch"` to `"mainClass": "net.minecraft.client.Minecraft"`.
8. Save the `.json`.
9. Modify the `.jar` as you like. Delete the `META-INF` folder afterwards.
10. Start your custom version from the instance list.

## Notes

- If the game gets stuck on the Mojang screen, delete `options.txt`.
- To find the `versions` folder see [Finding your files](faq/find-minecraft.html).
