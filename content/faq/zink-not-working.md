---
title: Zink doesn't work
section: FAQ (Android)
order: 5
desc: Override the OpenGL version Mesa reports with custom_env.txt.
---
This may get Zink running on a device where it used to work before an update. It does not help on devices that do not meet Zink's basic requirements.

Create or edit `custom_env.txt` in the root launcher folder, see [Environment variables](going-further/environment-variables.html), and add:

```
MESA_GL_VERSION_OVERRIDE=4.6
MESA_GLSL_VERSION_OVERRIDE=460
```

Also try a different Vulkan driver in the video settings, see [Renderers, ANGLE and drivers](features/graphics.html).
