# Игроки, мир, сущности, сеть и сохранение данных

В `server_scripts` доступны объекты `player`, `level`, `server`, сущности и их KubeJS-расширения. Для безопасной работы с игроком всегда проверяйте `null` (например, в консольной команде игрока нет).

## Игрок и этапы

- `player.tell(text)` — сообщение в чат; `player.getUsername()`, `player.getProfile()`.
- `player.stages` (`Stages`) — этапы игрока: `has`, `add`, `remove`, `toggle`, `set`, `clear`, `getAll`; этапы хранятся как теги игрока. В 2101 интеграция GameStages отключена (закомментирована), используйте `player.stages`.
- `player.getStats()` — статистика (`getDeaths`, `getMobKills`, `getBlocksMined(block)` и др.).
- Инвентарь: `player.getInventory()`, `player.getCraftingGrid()`, `player.give(...)`, `player.giveInHand(...)`, `player.selectedSlot`, `player.getMouseItem()`.
- Еда/опыт: `addFood`, `setFoodLevel`, `addXP`, `addXPLevels`, `setXpLevel`, `getXpLevel`.
- Достижения: `isAdvancementDone(id)`, `unlockAdvancement(id)`, `revokeAdvancement(id)`.
- `player.persistentData` — NBT-хранилище игрока (CompoundTag, сохраняется с игроком).

## Мир, время и сущности

- `level.getBlock(x, y, z)` / `level.getBlock(pos)` возвращает `LevelBlock` с методами `getId()`, `getBlockState()`, `set(...)`, `getDrops()`, `getInventory()`, `getEntityData()`, `getUp()/getDown()/...`, `popItem`, `spawnFireworks` и др.
- `level.getEntitiesWithin(aabb)` / `level.getPlayers()` возвращают `EntityArrayList` — список с методами `filter`, `filterPlayers`, `filterItems`, `filterType`, `filterSelector`, `tell`, `runCommand`, `kill` и т.д.
- `level.createEntity('minecraft:pig')` создаёт сущность без спавна; `pig.spawn()` добавляет её в мир.
- `level.explode(x, y, z, properties)` и `properties.explode(level, x, y, z)` — взрыв с настройками `ExplosionProperties` (Java record, см. пример тура).
- `level.getGameRules()` — игровые правила: `getBoolean`, `getInt`, `getString`, `set`, `get`.
- `level.setTime(time)`, `level.spawnLightning(...)`, `level.spawnParticles(...)`, `level.spawnFireworks(...)`.

## Сервер, планировщик и сеть

- `server.getPlayers()` / `server.getEntities()`, `server.getEntityByUUID(uuid)`, `server.getLevel('minecraft:overworld')`, `server.getPersistentData()`.
- Планировщик: глобальные `setTimeout(fn, time)`, `setInterval(fn, time)`, `clearTimeout(id)`, `clearInterval(id)` (время: мс, `'5s'`, `'20t'`), а также `server.schedule(...)`, `server.scheduleInTicks(...)`, `server.scheduleRepeating(...)`, `server.getScheduledEvents()`. Не используйте их в `startup_scripts`.
- Сеть: `player.sendData(channel, nbt)` на клиенте/сервере и `NetworkEvents.dataReceived(channel, event => ...)` на другой стороне; данные — `CompoundTag` (`NBT.wrapCompound({...})`).
- Обмен между скриптами: `global` (запись только в startup), `level.getData()`/`player.getData()`/`server.getData()` (AttachedData, объявляется Java-плагинами), `persistentData` у сервера/измерения/сущности/игрока.

## Пример: события игрока

{{ example:EX-SERVER-10 }}

## Пример: таймеры, persistentData и сетевые каналы

{{ example:EX-SERVER-12 }}

## Туры по методам

- [`EX-TOUR-PLAYER-API`](../reference/examples.md#EX-TOUR-PLAYER-API) — Entity, LivingEntity, Player, ServerPlayer, Stages, PlayerStatsJS, AdvancementNode, MinecraftServer, планировщик, EntityArrayList.
- [`EX-TOUR-ENTITY`](../reference/examples.md#EX-TOUR-ENTITY) — создание сущности, эффекты зелий, поиск сущностей.
- [`EX-TOUR-WORLD`](../reference/examples.md#EX-TOUR-WORLD) и [`EX-TOUR-WORLD-API`](../reference/examples.md#EX-TOUR-WORLD-API) — Level, GameRules, LevelBlock, ExplosionProperties.
- [`EX-TOUR-CLIENT-API`](../reference/examples.md#EX-TOUR-CLIENT-API) — `Client`, локальный игрок, ввод и клиентский планировщик.

Справочник: [Объекты: сущности, игрок, мир](../reference/objects-entities-world.md), [События игроков и сущностей](../reference/events-players.md).

## Перезагрузка и проверка

Сохраните файл в `kubejs/server_scripts/`, выполните `/kubejs reload server-scripts`, затем `/reload`. Команды-туры в примерах вызываются из чата (например, `/rubytour`); смотрите `logs/kubejs/server.log`.

## Дальше

[Генерация данных и ресурсов](data-assets.md).
