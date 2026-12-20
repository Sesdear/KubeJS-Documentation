# Как убрать рецепт предмета

Это первая практическая задача: убрать из игры рецепт конкретного предмета (например, `minecraft:diamond_sword`), не заменяя его крафт другим. В KubeJS это делается в `server_scripts` обработчиком события `ServerEvents.recipes` и фильтром `event.remove(...)`.

## Что нужно знать

- **Где файл:** `kubejs/server_scripts/remove_recipe.js`.
- **Тип скриптов:** `server_scripts` — рецепты загружаются сервером (в singleplayer это встроенный сервер).
- **Что перезагрузить:** `/kubejs reload server-scripts`, затем `/reload` (или перезапустить мир).
- **Фильтр:** `{ output: 'minecraft:diamond_sword' }` означает «все рецепты, результат которых — этот предмет». Удаляются все подходящие рецепты (крафт, плавка и т.п.), а не только один.

## Пример

{{ example:EX-SERVER-01 }}

## Как проверить результат

1. Сохраните файл.
2. Выполните `/kubejs reload server-scripts`, затем `/reload` (в singleplayer можно открыть чат и ввести команду).
3. Откройте книгу рецептов или просмотрщик рецептов (JEI/REI/EMI): рецепт алмазного меча исчез.
4. Проверьте `logs/kubejs/server.log` — после загрузки не должно быть новых ошибок.

Если в логе ошибка `Unknown event 'ServerEvents.recipe'`, проверьте название события: в 2101 оно `ServerEvents.recipes`. Если рецепт не исчез, проверьте, что файл действительно в `kubejs/server_scripts/` и что вы выполнили `/reload` после перезагрузки скриптов.

## Что дальше

- Убрать рецепт по id или по моду: `event.remove({ id: 'minecraft:bread' })`, `event.remove({ mod: 'some_mod' })` — см. [Фильтры и изменение рецептов](modify-recipes.md).
- Добавить свой рецепт: [Как добавить рецепты](add-recipes.md).
- Полный список методов события: [`ServerEvents.recipes`](../reference/events-startup-server.md).
