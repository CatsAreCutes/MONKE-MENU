# MONKE MENU — Quest Mod Project

**Status:** QuestLoader lifecycle starter + interactive browser preview. The in-game menu is not finished yet.

MONKE MENU is being developed as a cosmetic/settings interface for Gorilla Tag on standalone Quest.

## Preview
Open [preview/index.html](preview/index.html) in a browser. Use the tabs, switch toggles, or press **X** or **Y** to show/hide the preview menu.

## Planned sections
- **Visuals:** sparkle trail, glow outline, confetti
- **Cosmetics:** ghost-style look, rainbow tint, party mode
- **Fun:** silly sound, randomizer
- **Settings:** remember preferences

This project intentionally excludes anti-reporting, moderation evasion, collision bypasses, teleport cheats, and gameplay advantages.

## Native Quest status
The native library now exports QuestLoader's `setup`, `init`, and `load` lifecycle functions. The GitHub Actions workflow has been changed to compile an Android ARM64 library and package a QMOD artifact.

**Important:** the native callbacks currently log that the module loaded. They do not yet create an in-game Unity menu, handle controller input, or apply cosmetic effects. See [docs/NATIVE_MOD_STATUS.md](docs/NATIVE_MOD_STATUS.md).

Do not treat the project as an installable, tested release until the Android build succeeds and the mod is verified on the target Quest and Gorilla Tag version.
