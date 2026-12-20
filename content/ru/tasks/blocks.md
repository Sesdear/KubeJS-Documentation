# Свои блоки, культуры и блоки с сущностью

Блоки регистрируются в `startup_scripts` через `StartupEvents.registry('block', event => event.create('id'))`. Вторым аргументом можно указать тип билдера: `slab`, `stairs`, `fence`, `wall`, `fence_gate`, `pressure_plate`, `button`, `falling`, `crop`, `cardinal`, `carpet`, `door`, `trapdoor`, `pillar`, `detector`.

## Основы

- **Где файл:** `kubejs/startup_scripts/`.
- **Перезапуск:** новые блоки появляются только после перезапуска игры/сервера (startup-регистрации).
- **Модели и текстуры:** `.texture('namespace:block/name')` использует текстуру из `kubejs/assets/<ns>/textures/block/name.png`; для сложных форм генерируйте модели через `ClientEvents.generateAssets` или кладите JSON вручную.
- **Теги и инструменты:** `.tagBoth([...])` добавляет тег и блоку, и его предмету; `.requiresTool()` и тег `minecraft:mineable/pickaxe` позволяют добывать киркой.
- **Свойства:** `hardness`, `resistance`, `lightLevel`, `soundType`, `mapColor`, `explosionResistance`, `noCollision`, `randomTick`, `rightClick`, `leftClick`, `placed`, `broken`, `drops`, `entityInfo`/`.blockEntity(...)` и др. — полный список в [билдерах](../reference/builders-item-block.md).

## Базовая семья блоков

{{ example:EX-START-02 }}

## Культура и обратные вызовы блока

{{ example:EX-START-03 }}

## Блок с сущностью: инвентарь, бак и энергия

{{ example:EX-START-04 }}

## Тур по билдерам и объектам блоков

- Все методы билдеров блоков (включая звуки, воду, `dynamicMapColor`, `instrument`, `tagBlock`, `blockEntity`): [`EX-TOUR-BUILDERS`](../reference/examples.md#EX-TOUR-BUILDERS).
- Методы `Block`, `BlockState`, `LevelBlock`, предикаты и `AABB`: [`EX-GLOBAL-06`](../reference/examples.md#EX-GLOBAL-06), [`EX-TOUR-WORLD`](../reference/examples.md#EX-TOUR-WORLD), [`EX-TOUR-WORLD-API`](../reference/examples.md#EX-TOUR-WORLD-API).
- Справочник: [Объекты: сущности и мир](../reference/objects-entities-world.md), [Билдеры предметов и блоков](../reference/builders-item-block.md).

## Как проверить

Перезапустите игру, проверьте `logs/kubejs/startup.log`, затем поставьте блок в мире и проверьте `/kubejs hand` и `/kubejs errors startup`.

## Дальше

[Свои жидкости](fluids.md).
