# Свои JSON-схемы рецептов

KubeJS 2101 хранит типы рецептов в JSON-схемах. Свою схему можно положить в датапак по пути:

```text
kubejs/data/<namespace>/kubejs/recipe_schema/<id>.json
```

Она описывает тип рецепта `<namespace>:<id>`. Если у типа нет собственного `RecipeSerializer` в игре, укажите `override_type` (id существующего сериализатора) — тогда рецепт будет сохраняться как рецепт этого типа с полями вашей схемы.

## Ключи JSON-схемы

| Поле | Назначение |
| --- | --- |
| `parent` | id родительской схемы (наследуются ключи, конструкторы, функции, постпроцессоры) |
| `override_type` | id сериализатора, который реально используется при сохранении |
| `recipe_factory` | фабрика KubeRecipe (обычно не нужна) |
| `keys` | список ключей: `name`, `type` (строка или объект компонента), `role` (`input`/`output`/`other`), `optional`, `excluded`, `function_names`, ... |
| `constructors` | список конструкторов: `{ keys: [...] }`; если не заданы, KubeJS строит конструктор из обязательных и необязательных ключей |
| `functions` | именованные функции схемы: `set` ключа, `add`, и т.п. (например `noShrink`, `buildingCategory`) |
| `unique` | ключи, уникальность которых проверяется при загрузке |
| `mappings` | дополнительные псевдонимы для `event.recipes.*` |
| `post_processors` | постпроцессоры (например `kubejs:key_pattern_cleanup`) |
| `hidden`, `merge`, `override_keys` | скрытие из списка типов, слияние и переопределение ключей |

## Встроенные компоненты

Компоненты (`type` ключа или `component` внутри контейнера): `ignore`, `boolean`, `string`, `optional_string`, `id`, `character`, `int`, `long`, `float`, `double`, `non_negative_int`, `positive_int`, `list`, `enum`, `map`, `pattern`, `either`, `custom_object`, `ingredient`, `optional_ingredient`, `sized_ingredient`, `flat_sized_ingredient`, `item_stack`, `optional_item_stack`, `filtered_item_stack`, `fluid_stack`, `fluid_ingredient`, `sized_fluid_ingredient`, `flat_sized_fluid_ingredient`, `nested_sized_fluid_ingredient`, `block`, `block_state`, `block_state_string`, `ticks`, `seconds`, `minutes`, `hours`, `item_tag`, `block_tag`, `fluid_tag`, `entity_type_tag`, `biome_tag`, `nested_recipe`, `crafting_book_category`, `cooking_book_category`, `dimension_resource_key`, `loot_table_resource_key`, `registry_element`, `tag`.

Полные сигнатуры и ограничения — в [справочнике рецептов](../reference/recipes.md).

## Пример своей схемы и её использования

{{ example:EX-SERVER-SCHEMA-JSON }}

## Проверка

Поместите файлы в `kubejs/data/...` и `kubejs/server_scripts/`, перезапустите мир или выполните `/reload`. Проверьте `logs/kubejs/server.log`; описание схемы можно вывести командой `/kubejs export recipe-schema-json <namespace:id>` (в лог сервера; вывод может быть неточным). Если схема или рецепт не загрузились, в логе будет id типа и ключ/компонент с ошибкой.

## Дальше

[Полный справочник рецептов](../reference/recipes.md) и [каталог примеров](../reference/examples.md).
