---
title: In-game file dialogs
section: Copper features
order: 8
desc: Mods that open LWJGL file pickers get the Android file manager.
---
Some mods open a native file picker to import or export files. On Android there is no desktop file dialog, so Copper bridges two LWJGL dialog libraries to the Android file manager (Storage Access Framework):

- **tinyfd** (`TinyFileDialogs`)
- **NFD** (Native File Dialog), both the classic 3.2.x to 3.3.1 line and the extended 3.3.2 and newer line, with open, save and folder pickers and multi-select

Files you pick are copied into the app cache and handed to the game as plain paths. Save dialogs give the game a scratch file that is written back when the dialog closes.

SDL file dialogs are not bridged and keep their stock behaviour.

Mods that use their own custom window or ImGui interface may still not work. See [unsupported mods](about/unsupported-mods.html).
