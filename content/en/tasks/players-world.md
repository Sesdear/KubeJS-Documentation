# Players, world, entities, network and data persistence

In `server_scripts` you get `player`, `level`, `server`, entities and their KubeJS extensions. Always null-check the player (e.g. a console command has no player).

## Player and stages

- `player.tell(text)` sends a chat message; `player.getUsername()`, `player.getProfile()`.
- `player.stages` (`Stages`) — player stages: `has`, `add`, `remove`, `toggle`, `set`, `clear`, `getAll`; stages are stored as player tags. In 2101 the GameStages integration is disabled (commented out); use `player.stages`.
- `player.getStats()` — statistics (`getDeaths`, `getMobKills`, `getBlocksMined(block)`, etc.).
- Inventory: `player.getInventory()`, `player.getCraftingGrid()`, `player.give(...)`, `player.giveInHand(...)`, `player.selectedSlot`, `player.getMouseItem()`.
- Food/XP: `addFood`, `setFoodLevel`, `addXP`, `addXPLevels`, `setXpLevel`, `getXpLevel`.
- Advancements: `isAdvancementDone(id)`, `unlockAdvancement(id)`, `revokeAdvancement(id)`.
- `player.persistentData` — NBT storage on the player (CompoundTag, saved with the player).

## World, time and entities

- `level.getBlock(x, y, z)` / `level.getBlock(pos)` returns `LevelBlock` with `getId()`, `getBlockState()`, `set(...)`, `getDrops()`, `getInventory()`, `getEntityData()`, `getUp()/getDown()/...`, `popItem`, `spawnFireworks`, etc.
- `level.getEntitiesWithin(aabb)` / `level.getPlayers()` return `EntityArrayList` with `filter`, `filterPlayers`, `filterItems`, `filterType`, `filterSelector`, `tell`, `runCommand`, `kill`, etc.
- `level.createEntity('minecraft:pig')` creates an entity without spawning; `pig.spawn()` adds it to the world.
- `level.explode(x, y, z, properties)` and `properties.explode(level, x, y, z)` — explosion with `ExplosionProperties` (a Java record; see the tour).
- `level.getGameRules()` — game rules: `getBoolean`, `getInt`, `getString`, `set`, `get`.
- `level.setTime(time)`, `level.spawnLightning(...)`, `level.spawnParticles(...)`, `level.spawnFireworks(...)`.

## Server, scheduler and network

- `server.getPlayers()` / `server.getEntities()`, `server.getEntityByUUID(uuid)`, `server.getLevel('minecraft:overworld')`, `server.getPersistentData()`.
- Scheduler: global `setTimeout(fn, time)`, `setInterval(fn, time)`, `clearTimeout(id)`, `clearInterval(id)` (time: ms, `'5s'`, `'20t'`), plus `server.schedule(...)`, `server.scheduleInTicks(...)`, `server.scheduleRepeating(...)`, `server.getScheduledEvents()`. Do not use them in `startup_scripts`.
- Network: `player.sendData(channel, nbt)` and `NetworkEvents.dataReceived(channel, event => ...)` on the other side; data is `CompoundTag` (`NBT.wrapCompound({...})`).
- Sharing between scripts: `global` (writable in startup only), `level.getData()`/`player.getData()`/`server.getData()` (AttachedData added by Java plugins), `persistentData` on server/level/entity/player.

## Example: player events

{{ example:EX-SERVER-10 }}

## Example: timers, persistentData and network channels

{{ example:EX-SERVER-12 }}

## Method tours

- [`EX-TOUR-PLAYER-API`](../reference/examples.md#EX-TOUR-PLAYER-API) — Entity, LivingEntity, Player, ServerPlayer, Stages, PlayerStatsJS, AdvancementNode, MinecraftServer, scheduler, EntityArrayList.
- [`EX-TOUR-ENTITY`](../reference/examples.md#EX-TOUR-ENTITY) — spawning an entity, potion effects, entity lookups.
- [`EX-TOUR-WORLD`](../reference/examples.md#EX-TOUR-WORLD) and [`EX-TOUR-WORLD-API`](../reference/examples.md#EX-TOUR-WORLD-API) — Level, GameRules, LevelBlock, ExplosionProperties.
- [`EX-TOUR-CLIENT-API`](../reference/examples.md#EX-TOUR-CLIENT-API) — `Client`, local player, input and client scheduler.

Reference: [Objects: entities, player, level](../reference/objects-entities-world.md), [Player and entity events](../reference/events-players.md).

## Reload and verify

Save the file into `kubejs/server_scripts/`, run `/kubejs reload server-scripts`, then `/reload`. Tour commands in examples are run from chat (e.g. `/rubytour`); watch `logs/kubejs/server.log`.

## Next

[Data and asset generation](data-assets.md).
