# Свои предметы, еда, инструменты и броня

Предметы регистрируются в `startup_scripts` через `StartupEvents.registry('item', event => ...)` и `event.create('id')` (или `event.create('id', 'тип')`). Обычный предмет создаётся с типом `default` (можно не указывать), инструменты — `sword`, `pickaxe`, `axe`, `shovel`, `hoe`, `shears`, броня — `helmet`, `chestplate`, `leggings`, `boots`, `animal_armor`, шаблон — `smithing_template`.

## Что важно знать

- **Где файл:** `kubejs/startup_scripts/`.
- **Что перезагрузить:** регистрация новых объектов требует перезапуска игры/сервера (или `/kubejs reload startup-scripts` с оговоркой: реестры могут не обновиться).
- **Текстуры и модели:** положите PNG и JSON-модель в `kubejs/assets/<namespace>/textures|models/...` либо сгенерируйте модель через `ClientEvents.generateAssets` (см. [Ресурсы](data-assets.md)). `displayName(...)` задаёт отображаемое имя, `.texture(...)`/`.parentModel(...)` — модель.
- **Теги:** `.tag([...])` добавляет теги предмету; теги нужны для рецептов и инструментов (`minecraft:mineable/pickaxe` и т.п.).
- **Еда:** `.food(food => { food.nutrition(6); food.saturation(0.8); food.alwaysEdible(); food.effect(...); ... })`.
- **Инструменты:** тип `sword` требует `.tier(...)` (ванильный id или свой tier из `ItemEvents.toolTierRegistry`); `ItemEvents.toolTierRegistry` вызывается в `startup_scripts`.
- **Броня:** требует материал брони из `StartupEvents.registry('armor_material', ...)` или ванильный id.

## Предметы, еда и инструменты

{{ example:EX-START-01 }}

## Свой материал инструментов и броня

{{ example:EX-START-07 }}

## Изменение ванильных предметов и блоков

В `startup_scripts` можно менять существующие предметы и блоки событиями `ItemEvents.modification` и `BlockEvents.modification`:

{{ example:EX-START-06 }}

## Тур по API предметов и билдеров

- Методы `ItemStack`, компоненты, ингредиенты и инвентари: [`EX-TOUR-ITEMS-API`](../reference/examples.md#EX-TOUR-ITEMS-API), [`EX-GLOBAL-04`](../reference/examples.md#EX-GLOBAL-04).
- Все методы билдеров: [`EX-TOUR-BUILDERS`](../reference/examples.md#EX-TOUR-BUILDERS) и [Билдеры предметов и блоков](../reference/builders-item-block.md).

## Как проверить

Перезапустите игру/сервер, проверьте `logs/kubejs/startup.log`. Предмет должен появиться в creative-вкладке (или в своей вкладке, см. [Прочие объекты](misc-registries.md)); `/kubejs hand` покажет id и теги предмета в руке.

## Дальше

[Свои блоки](blocks.md).
