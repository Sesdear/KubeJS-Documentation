# Events: blocks, items, players and world

KubeJS events are calls in the form `Group.event(handler)` or `Group.event(target, handler)`, where `handler` is a function `event => { ... }`. Handlers register while scripts of the matching type load; `event` carries event data, methods and (for result events) `cancel()`, `success()`, `exit()`.

## Event groups

| Group | Script type | Use |
| --- | --- | --- |
| `StartupEvents` | startup_scripts | `init`, `postInit`, `registry`, `modifyCreativeTab` |
| `ServerEvents` | server_scripts | `recipes`, `afterRecipes`, `tags`, `loaded`, `tick`, `basicCommand`, `commandRegistry`, `generateData`, ... |
| `PlayerEvents` | server_scripts | `loggedIn`, `loggedOut`, `tick`, `chat`, `decorateChat`, `respawned`, `cloned`, `advancement`, `inventoryChanged`, `stageAdded`, ... |
| `BlockEvents` | server/client (common) or server | `rightClicked`, `leftClicked`, `placed`, `broken`, `drops`, `randomTick`, `blockEntityTick`, `modification`, ... |
| `ItemEvents` | server/client (common) or startup | `rightClicked`, `pickedUp`, `crafted`, `smelted`, `foodEaten`, `modification`, `toolTierRegistry`, `modifyTooltips` |
| `EntityEvents` | server/client (common) | `death`, `beforeHurt`, `afterHurt`, `checkSpawn`, `spawned`, `drops` |
| `LevelEvents` | server_scripts | `loaded`, `saved`, `unloaded`, `tick`, `beforeExplosion`, `afterExplosion` |
| `NetworkEvents` | server/client | `dataReceived(channel, handler)` |
| `ClientEvents` | client (some — startup) | `loggedIn`, `loggedOut`, `tick`, `highlight`, `lang`, `generateAssets`, `particleProviderRegistry`, ... |
| `KeyBindEvents` | startup/client | `registry`, `pressed`, `released`, `tick` |
| `RecipeViewerEvents` | client/server | adding/hiding entries and recipes in JEI/REI/EMI |

## Player and server events

{{ example:EX-SERVER-10 }}

## Block, item, entity and world events

{{ example:EX-SERVER-11 }}

## Event object tour

Full lists of event methods and fields (including rare events like `command`, `registry`, `recipeSchemaRegistry`, `modifyRecipeResult`) are in [`EX-TOUR-EVENTS`](../reference/examples.md#EX-TOUR-EVENTS) and the reference pages:

- [Events: startup/server/level/network](../reference/events-startup-server.md)
- [Player and entity events](../reference/events-players.md)
- [Block and item events](../reference/events-blocks-items.md)
- [Client events, key binds and viewers](../reference/events-client.md)

## Event results

If an event has a result (e.g. `BlockEvents.rightClicked` or `ItemEvents.rightClicked`), call `event.cancel()` (false result), `event.success()`/`event.success(value)` (true/value) or `event.exit()` inside the handler. These methods abort the handler via `EventExit`, so code after them does not run. Calling them on result-less events logs an error.

## Client events

{{ example:EX-CLIENT-02 }}

Key handling: [EX-CLIENT-01](../reference/examples.md#EX-CLIENT-01) (registration in startup) and client events/highlighting/tooltips in the [catalogue](../reference/examples.md).

## Verify

Save the script to the right folder, reload that script type, trigger the event in game and watch `logs/kubejs/server.log` or `client.log`.

## Next

[Commands](commands.md) and [Players, world and network](players-world.md).
