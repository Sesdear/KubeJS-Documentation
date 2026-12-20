# События: блоки, предметы, игроки и мир

События KubeJS — это функции вида `Группа.событие(handler)` или `Группа.событие(target, handler)`, где `handler` — функция `event => { ... }`. Обработчики регистрируются при загрузке скрипта соответствующего типа; `event` содержит данные события, методы и (у событий с результатом) методы `cancel()`, `success()`, `exit()`.

## Группы событий

| Группа | Тип скриптов | Для чего |
| --- | --- | --- |
| `StartupEvents` | startup_scripts | `init`, `postInit`, `registry`, `modifyCreativeTab` |
| `ServerEvents` | server_scripts | `recipes`, `afterRecipes`, `tags`, `loaded`, `tick`, `basicCommand`, `commandRegistry`, `generateData`, ... |
| `PlayerEvents` | server_scripts | `loggedIn`, `loggedOut`, `tick`, `chat`, `decorateChat`, `respawned`, `cloned`, `advancement`, `inventoryChanged`, `stageAdded`, ... |
| `BlockEvents` | server/client (common) или server | `rightClicked`, `leftClicked`, `placed`, `broken`, `drops`, `randomTick`, `blockEntityTick`, `modification`, ... |
| `ItemEvents` | server/client (common) или startup | `rightClicked`, `pickedUp`, `crafted`, `smelted`, `foodEaten`, `modification`, `toolTierRegistry`, `modifyTooltips` |
| `EntityEvents` | server/client (common) | `death`, `beforeHurt`, `afterHurt`, `checkSpawn`, `spawned`, `drops` |
| `LevelEvents` | server_scripts | `loaded`, `saved`, `unloaded`, `tick`, `beforeExplosion`, `afterExplosion` |
| `NetworkEvents` | server/client | `dataReceived(channel, handler)` |
| `ClientEvents` | client (часть — startup) | `loggedIn`, `loggedOut`, `tick`, `highlight`, `lang`, `generateAssets`, `particleProviderRegistry`, ... |
| `KeyBindEvents` | startup/client | `registry`, `pressed`, `released`, `tick` |
| `RecipeViewerEvents` | client/server | добавление/скрытие записей и рецептов в JEI/REI/EMI |

## События игроков и сервера

{{ example:EX-SERVER-10 }}

## События блоков, предметов, сущностей и мира

{{ example:EX-SERVER-11 }}

## Тур по всем объектам событий

Полный перечень методов и полей событий (включая редкие события вроде `command`, `registry`, `recipeSchemaRegistry`, `modifyRecipeResult`) — в примере [`EX-TOUR-EVENTS`](../reference/examples.md#EX-TOUR-EVENTS) и в разделах справочника:

- [События: запуск/сервер/мир/сеть](../reference/events-startup-server.md)
- [События игроков и сущностей](../reference/events-players.md)
- [События блоков и предметов](../reference/events-blocks-items.md)
- [Клиентские события, клавиши и просмотрщики](../reference/events-client.md)

## Результат события

Если у события есть результат (например, `BlockEvents.rightClicked` или `ItemEvents.rightClicked`), внутри обработчика можно вызвать `event.cancel()` (результат false), `event.success()`/`event.success(value)` (true/значение) или `event.exit()`. Эти методы прерывают обработчик через `EventExit`: код после них не выполняется. У событий без результата вызов даст ошибку в логе.

## Клиентские события

{{ example:EX-CLIENT-02 }}

Обработка клавиш: [EX-CLIENT-01](../reference/examples.md#EX-CLIENT-01) (регистрация в startup) и клиентские события/подсветка/тултипы в [каталоге](../reference/examples.md).

## Как проверить

Сохраните файл в нужную папку и перезагрузите соответствующий тип скриптов, затем воспроизведите событие в игре и смотрите `logs/kubejs/server.log` или `client.log`.

## Дальше

[Команды](commands.md) и [Игроки, мир и сеть](players-world.md).
