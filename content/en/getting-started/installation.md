# Installation and versions

These docs target the **2101** branch (Minecraft **1.21.1**). Do not mix API from other KubeJS branches or old wiki examples: some methods were renamed, hidden or removed in 2101.

## Verified versions

| Component | Version | Required |
| --- | --- | --- |
| Minecraft | 1.21.1 | base |
| NeoForge | 21.1.199 | required |
| Java | 21 | required |
| KubeJS | 2101.7.2 | required |
| Rhino | 2101.2.7-build.81 | required (KubeJS dependency) |
| Architectury | 13.0.8 | optional (fluid integration) |
| JEI | 19.25.0.322 | optional (recipe viewer; disabled when EMI is installed) |
| REI | 16.0.799 | optional (recipe viewer) |
| EMI | 1.1.22 | optional (recipe viewer) |
| Better Advanced Tooltips (BAT) | 2101.1.0-build.1 | optional (`TextIcons` glyphs; bundled via jarJar) |

KubeJS internal libraries (`tiny-server`, `gif-lib`, BAT) ship in the mod through jarJar; you do not install them separately. Use **one** recipe viewer (JEI, REI or EMI), or a combination your modpack supports.

## Installing the mod

1. Install NeoForge 21.1.199 for Minecraft 1.21.1 (client and/or server).
2. Put the KubeJS 2101.7.2 jar and its required dependencies into the client/server `mods/` folder.
3. Start the game/server once — KubeJS creates the `kubejs/` folder in the game directory (or server root).
4. Put scripts into `kubejs/startup_scripts`, `kubejs/server_scripts`, `kubejs/client_scripts` (see [Folders and script types](folders.md)).
5. After editing code read [Errors, logs and reload](errors-reload.md).

## Different version?

Behaviour and method names are checked against commit `ba1f7225` from 2026-11-15. On other KubeJS versions compare with the [registry](/KubeJS-Documentation/api/registry.json) and the source of your version; discrepancies with the old wiki are resolved in favour of the 2101 source.

Next: [Folders and script types](folders.md).
