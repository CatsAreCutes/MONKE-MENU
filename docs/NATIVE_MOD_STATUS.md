# Native Quest mod status

## Loader connection added

The native library exports the QuestLoader lifecycle functions:
- `setup(ModInfo&)` registers the mod ID and version.
- `init()` runs before IL2CPP initialization.
- `load()` runs after IL2CPP initialization.

The GitHub Actions workflow now attempts an Android ARM64 build and packages the library plus `mod.json` as a QMOD artifact.

## Important limitation

This is a **QuestLoader-connected native starter**, not yet the finished in-game menu. It currently logs lifecycle events; it does not draw a Unity menu, read controller buttons, or apply visual effects in Gorilla Tag.

## Remaining work before the menu appears in-game

1. Verify the loader and bindings against the exact current Gorilla Tag Quest build.
2. Add a compatible Unity world-space UI and safe controller input handling.
3. Implement cosmetic-only effects using supported APIs.
4. Build the QMOD in GitHub Actions and inspect the build result.
5. Test loading and menu behavior on the target Quest and game version.

The publicly documented Gorilla Tag Quest binding project found during research is old, so its APIs are not assumed to match the current game. No installable release should be claimed until the build and on-device test pass.
