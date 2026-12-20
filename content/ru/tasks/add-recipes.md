# Как добавить рецепты

Новые рецепты добавляются в `ServerEvents.recipes` функциями `event.shaped(...)`, `event.shapeless(...)`, `event.smelting(...)` и `event.recipes.<namespace>.<schema>(...)`.

## Основные правила

- **Где файл:** `kubejs/server_scripts/`.
- **Тип скриптов:** `server_scripts`.
- **Что перезагрузить:** `/kubejs reload server-scripts`, затем `/reload`.
- **ID рецепта:** если не задать `.id('namespace:path')`, KubeJS сгенерирует id сам. Явный id полезен, чтобы потом удалять или изменять рецепт.
- **Ингредиенты:** строка `'minecraft:iron_ingot'` — предмет; `'#minecraft:planks'` — тег; `'2x minecraft:stick'` или `Item.of('minecraft:stick', 2)` — количество. В shaped-рецептах ключи паттерна — одиночные символы.
- **Выход:** `Item.of('minecraft:diamond', 2)` для нескольких предметов.

## Пример

{{ example:EX-SERVER-02 }}

## Другие типы рецептов

Типы рецептов берутся из встроенных JSON-схем KubeJS (`data/minecraft/kubejs/recipe_schema/`). Полный тур по всем типам, включая cooking, smithing, stonecutting, special-рецепты и функции схем, смотрите в каталоге: [`EX-TOUR-RECIPES`](../reference/examples.md#EX-TOUR-RECIPES).

Для сторонних схем (ExtendedCrafting, DankStorage) см. [Интеграции](integrations.md) и [Свои JSON-схемы](recipe-schema-json.md).

## Как проверить

1. Перезагрузите серверные скрипты и датапак (`/reload`).
2. Откройте просмотрщик рецептов/книгу рецептов — рецепт должен появиться.
3. Проверьте `logs/kubejs/server.log`: ошибки парсинга рецепта содержат тип и id рецепта.

## Дальше

[Как изменить существующий рецепт и его ингредиенты](modify-recipes.md).
