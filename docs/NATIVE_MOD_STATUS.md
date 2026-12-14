# Native Quest mod status

## What is in this repository now

The browser preview in `preview/index.html` is a working interaction mockup. It demonstrates the tab layout, toggle states, small sound effect, randomizer, and X/Y keyboard or on-screen toggle controls.

## Native mod status

The native Android library is still a starter and does not register with a Quest modloader or create a Unity world-space menu. A valid `.qmod` must contain a compatible ARM64 shared library and a manifest matching the installed loader's schema.

The publicly documented Gorilla Tag Quest binding project found during research was last updated in February 2024. That is too old to assume it matches the current Gorilla Tag build. The current Gorilla Tag modding guide documents Quest mod installation through QuestPatcher, but individual mods must match the installed game version.

Before native integration can be called complete, this project needs:
1. A verified current Gorilla Tag Quest loader and mod API combination.
2. Bindings generated for the matching Gorilla Tag IL2CPP build.
3. A Unity UI implementation attached to a safe in-game location.
4. An Android ARM64 build and QMOD packaging.
5. A successful load test on the target Quest and game version.

We will not claim an installable release until those checks pass.
