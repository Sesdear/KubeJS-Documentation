# Folders and script types

KubeJS loads JavaScript files from `kubejs/` in three different phases and on two sides (client/server). The same code does not necessarily work in every folder: each script type has its own globals, events and load time.

| Folder | Script type | When loaded | Typical use |
| --- | --- | --- | --- |
| `kubejs/startup_scripts/` | startup | once on game/server start, before worlds are created | registering items, blocks, fluids, effects, tabs; modifying vanilla objects; `ItemEvents.toolTierRegistry` |
| `kubejs/server_scripts/` | server | on world load and via `/reload`, `/kubejs reload server-scripts` | recipes, tags, commands, player/level/block events, data generation, network channels |
| `kubejs/client_scripts/` | client | on client start, F3+T or `/kubejs reload client-scripts` | client events, tooltips, asset generation, localisation, particles, highlighting |
| `kubejs/assets/` | resource pack (client) | F3+T | models, textures, sounds, language files; can be generated from client_scripts |
| `kubejs/data/` | data pack (server) | `/reload` / restart | JSON recipes, tags, loot, recipe schemas `data/<ns>/kubejs/recipe_schema/*.json` |
| `kubejs/config/` | configs | `/kubejs reload config` (partially) | `common.json`, `client.json`, `web_server.json` |
| `kubejs/logs/` | script logs | continuously | `startup.log`, `server.log`, `client.log` |
| `local/kubejs/` | local data | as needed | `dev.json`, exports (`export`, `exported_packs`), generated files |

## startup_scripts

Run once during startup. `StartupEvents`, `ItemEvents.toolTierRegistry` and some `ClientEvents` (renderers, screens, key binds, `ClientEvents.generateAssets` on the client) are available here. New objects registered through `StartupEvents.registry` must be created here: `/kubejs reload startup-scripts` does not guarantee refreshed registries, so restart the game for reliable results.

## server_scripts

Server-side scripts; they run in singleplayer (integrated server) and on dedicated servers. `ServerEvents`, `PlayerEvents`, `BlockEvents`, server-side `ItemEvents`, `EntityEvents`, `LevelEvents`, `NetworkEvents` live here. After editing recipes/tags run `/kubejs reload server-scripts`, then `/reload` (or restart the world).

## client_scripts

Physical client scripts; they do not run on a dedicated server. Client events (`ClientEvents`, client-side `ItemEvents.modifyTooltips`, key handling) and resource generators live here. Server logs do not contain client script output.

## General rules

- Use the `.js` extension; subfolders are allowed.
- One file belongs to one script type. A server script cannot be loaded from `client_scripts` and vice versa.
- Leading line comments (`// priority: 10`, `// requires: jei`, `// ignored: true`, `// packmode: normal`) control file loading — see [Script metadata](script-metadata.md).
- `global` is writable only in `startup_scripts`; in server/client scripts it is read-only.

Next: [First script](first-script.md).
