# Как изменить рецепт, ингредиенты и результат

Внутри `ServerEvents.recipes` рецепты можно находить фильтрами, менять ингредиенты/результат, заменять входы и выходы, а также менять поведение расходования ингредиентов.

## Возможности

- `event.replaceInput(filter, from, to)` — заменить ингредиент во всех подходящих рецептах; `event.replaceOutput(filter, from, to)` — заменить результат.
- `event.remove(filter)` — удалить рецепты; фильтр может быть строкой (`'minecraft:bread'`, `'/^minecraft:.*_boat$/'`), массивом, объектом `{ id, type, group, mod, input, output, or, not }` или JS-функцией.
- `event.forEachRecipe(filter, recipe => { ... })` — пройтись по рецептам и изменить их.
- У рецепта (объект `KubeRecipe`) есть цепочка методов: `.id(...)`, `.group(...)`, `.set(key, value)`, `.merge({...})`, `.keepIngredient(...)`, `.damageIngredient(...)`, `.replaceIngredient(...)`, `.consumeIngredient(...)`, `.customIngredientAction(...)`, `.modifyResult(...)`.
- `ServerEvents.modifyRecipeResult` и `ServerEvents.modifyRecipeIngredient` — динамически вычислять результат/остаток ингредиента по id, указанному в рецепте.
- `ServerEvents.afterRecipes` вызывается после загрузки рецептов (удобно для финальных правок и логов).

## Пример: фильтры и модификация

{{ example:EX-SERVER-03 }}

## Пример: изменение рецептов и действий с ингредиентами

{{ example:EX-SERVER-04 }}

## Тур по методам рецепта

Все методы `KubeRecipe`, ключи, фильтры и ограничения: [`EX-SERVER-TOUR-RECIPE-API`](../reference/examples.md#EX-SERVER-TOUR-RECIPE-API) и страница [Рецепты](../reference/recipes.md). Не используйте `recipe.stage(...)`: в 2101 стадии рецептов не поддерживаются и метод выбрасывает ошибку (`unavailable` в справочнике).

## После загрузки рецептов

{{ example:EX-SERVER-05 }}

## Что перезагрузить и как проверить

- Сохраните файл в `kubejs/server_scripts/`.
- `/kubejs reload server-scripts`, затем `/reload`.
- Убедитесь, что в `logs/kubejs/server.log` нет ошибок рецептов, а изменения видны в просмотрщике рецептов или при крафте.

## Дальше

[Теги](tags.md) и [Просмотрщики рецептов](recipe-viewers.md).
