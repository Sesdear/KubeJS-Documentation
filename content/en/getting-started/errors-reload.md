# Errors, logs and reload

KubeJS writes script errors to separate log files and can display them in game. First rule: **read the log message first** — it names the file, line, script type and cause.

## Where to look for errors

| Situation | Where to look |
| --- | --- |
| startup_scripts | `logs/kubejs/startup.log`, command `/kubejs errors startup` (singleplayer opens the error screen; multiplayer sends data to a client with KubeJS) |
| server_scripts | `logs/kubejs/server.log`, command `/kubejs errors server`; singleplayer opens the error screen, dedicated servers write the log file only |
| client_scripts | `logs/kubejs/client.log`, command `/kubejs errors client` |
| open log in editor | `/kubejs logs startup`, `/kubejs logs server`, `/kubejs logs client` (client command using `open_uri_format`, VS Code by default) |

Old `kubejs/logs/*.txt` files from earlier versions are migrated to `.log` on startup. If a log is empty, verify that the script is in the right folder (`startup_scripts` / `server_scripts` / `client_scripts`) with the `.js` extension.

## Reading an error

KubeJS prints script errors with file and line information, for example:

```text
[server_scripts]: Error in file 'broken_recipe.js' at line 1: Unknown event 'ServerEvents.recipe'!
```

`Unknown event 'ServerEvents.recipe'!` means the event does not exist: the 2101 event is called `ServerEvents.recipes` (with `s`). The example below is intentionally broken: it **must not work** and exists to show how an error looks in the log and error screen.

{{ example:EX-FIRST-02 }}

## Fixing the tutorial error

Replace `ServerEvents.recipe(` with `ServerEvents.recipes(`. Save the file and reload server scripts.

Other common causes:

- **Wrong script type.** `StartupEvents.registry(...)` in `server_scripts` does nothing; `ServerEvents.recipes` in `startup_scripts` is invalid too.
- **Typo in an event or method name.** Check the [complete reference](../reference/index.md), not old examples.
- **Null objects** (for example `event.getPlayer()` in a console command or `event.getEntity()` for a non-player). Add an `if (!player) return` check.
- **Using a vanilla Java class without `Java.loadClass`** or using a class denied by the ClassFilter.
- **Runtime-only errors** (for example a non-existent item in `Item.of(...)`). Syntax is valid; the message appears in the log when the event fires.

## Reloading without a full restart

| What changed | Command / action |
| --- | --- |
| JSON configs | `/kubejs reload config` (singleplayer also reloads `client.json`) |
| startup_scripts | `/kubejs reload startup-scripts` (object registrations may not refresh — restart the game) |
| server_scripts | `/kubejs reload server-scripts`, then `/reload` for recipes/tags/loot |
| client_scripts | `/kubejs reload client-scripts` or F3+T |
| textures/models/language | `/kubejs reload textures`, `/kubejs reload lang` or F3+T |
| everything | restart the world/game |

{{ example:EX-CMD-02 }}

## Confirming there are no errors

- The matching log has no `Error`/`Exception` lines after loading.
- `/kubejs errors startup|server|client` replies `No errors found!` (or opens an empty error screen).
- For commands/events: trigger the action in game and check new lines in `logs/kubejs/server.log` or `client.log`.

Next: [Script metadata](script-metadata.md) and [Configuration](configuration.md).
