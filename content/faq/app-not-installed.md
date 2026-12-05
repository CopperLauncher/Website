---
title: "App not installed"
section: FAQ (Android)
order: 2
desc: Install the APK with ADB when Android refuses it.
---
This is uncommon. Make sure you do not already have a copy of Copper signed with a different key. Debug builds and release builds are signed differently, so uninstall one before installing the other.

If that is not the cause, install with ADB.

## With a computer

1. Install [ADB](https://developer.android.com/studio/releases/platform-tools) for your operating system and connect your phone.
2. Run `adb install path/to/copper.apk`.
3. If that fails, try `adb shell pm install path/to/copper.apk` after copying the file to the phone.

## Without a computer (Android 11 and newer)

1. Turn on developer options and wireless debugging.
2. Install an ADB app on the phone, for example [LADB](https://play.google.com/store/apps/details?id=com.draco.ladb).
3. Accept the ADB connection, then run `pm install path/to/copper.apk`.

If neither works, open an issue on the [bug tracker](https://github.com/CopperLauncher/Copper-Android/issues) with your device model and Android version.
