# Теги предметов, блоков и жидкостей

Теги (`#minecraft:planks`, `#c:gems`) — способ пометить группу предметов/блоков/жидкостей для рецептов, добычи и модов. В KubeJS 2101 теги серверных реестров добавляются в `ServerEvents.tags('<registry>', event => ...)`.

## Важная особенность 2101: два прохода

`ServerEvents.tags` выполняется в два прохода. Сначала ваш обработчик записывает действия (`event.add`, `event.remove`, `event.removeAll`), не имея перед собой содержимого тегов. Затем KubeJS применяет действия при сборке тегов. Поэтому внутри обработчика **не читайте содержимое тегов** (`getObjectIds()` и т.п.) — оно ещё не итоговое; для получения финальных тегов используйте `ServerEvents.afterRecipes` или загрузку рецептов.

## Пример

{{ example:EX-SERVER-06 }}

## Методы и свойства событий тегов

- `event.add(tag, elements)` / `event.add(tag, elements, replace)` — добавить элементы в тег.
- `event.remove(tag, elements)` / `event.removeAll(tag)` — удалить элементы/очистить тег.
- Событие привязано к реестру-цели: `ServerEvents.tags('minecraft:item', ...)`, `'minecraft:block'`, `'minecraft:fluid'` и т.д.
- Проверить теги: `/kubejs list-tag <registry> [tag]` (список/содержимое тега), `/kubejs dump registry <registry>`.

## Перезагрузка и проверка

Сохраните файл в `server_scripts`, выполните `/kubejs reload server-scripts`, затем `/reload`. Проверьте `/kubejs list-tag minecraft:item <tag>` и лог `server.log`.

## Дальше

[Свои предметы, еда, инструменты и броня](items.md).
