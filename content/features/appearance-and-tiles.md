---
title: Appearance and home tiles
section: Copper features
order: 1
desc: Themes, custom wallpaper, animation styles, force landscape and the movable home screen tiles.
---
Open **Settings** and then **Launcher appearance** to change how Copper looks. Copper is built on Material 3, and the next release moves it to Material 3 Expressive shapes.

## Theme and colours

- **Theme** follows the system, or forces light or dark.
- **Color source** lets you use your own colour. Pick any colour or type a hex value and Copper builds the whole theme from it. This works on every supported Android version.

## Custom background

Set an image, an animated GIF or an MP4 video as the wallpaper of the whole launcher. Videos are muted and looped. Once a wallpaper is set, more options appear:

- **Background blur** controls how blurred the wallpaper is on the home screen. Every other screen blurs it on its own.
- **Fullscreen wallpaper** fills the whole launcher. Off keeps it behind the right side of the home screen only.
- **Wallpaper on other screens** shows the blurred wallpaper behind settings, accounts and the other screens.
- **Cover on other screens** adds a solid colour over the wallpaper when text is hard to read.

## Orientation

**Force landscape** keeps the launcher in landscape. It is on by default, and landscape gives you the two-pane layout with the menu on the left and the active screen on the right.

## Animations

**Animation types** picks which parts of the launcher animate. **Animation style** picks how. The next release ships 20 styles: fade, bounce, zoom, rise, drop, pop, vertical, slide from right, slide from left, elastic, spin, flip, swing, corner grow, squash, slam, unfold, drift, wobble and tilt. The style applies to screen and activity transitions, dialogs, lists, content entering and the button press effect.

## Home tiles

In landscape the right side of the home screen is a tile board, and so is the left sidebar.

- **Long press** a tile or the empty space for about a second to start editing.
- **Drag** a tile to move it. Tiles you drag over push the others out of the way.
- Drag the **corner handle** to resize, and tap the **badge** to remove a tile.
- Tap **Add left** or **Add right** to add tiles.

Available tiles: Wiki, Discord, Controller settings, Custom controls, Browse content, Manage content, Open game directory, Execute a .jar, Share log file, Instance, Text and Separator.

An **instance tile** lists the instance with a play button. Its pencil opens Edit instance, Manage content or Browse content. Separator and text tiles can carry your own text.

Sidebar buttons and titles can be reordered with a long press and drag, and tiles move freely between the two sides.

Under **Home tiles** in the appearance settings you can set the tile opacity, turn on **Frosted tiles** and turn on **Infinite tiles**, which keeps an empty row at the bottom so you can keep adding.

### Share your layout

Open **More** while editing to **Share layout (.json)**, **Import layout (.json)** or **Reset layout**. The file includes the tiles on both sides and the sidebar order.

!!! note "Next release"
    Tiles, the new animation styles and Material 3 Expressive are in the 1.0.3 development builds. Get them from the [nightly builds](getting-started/install.html).
