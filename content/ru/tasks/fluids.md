# Свои жидкости

Жидкости регистрируются в `startup_scripts`: `StartupEvents.registry('fluid', event => event.create('id', 'thin' | 'thick' | 'default'))`. Тип `thin` создаёт текучую жидкость (как вода), `thick` — более вязкую, `default` — базовый билдер.

## Что важно знать

- **Где файл:** `kubejs/startup_scripts/`.
- **Перезапуск:** регистрация жидкости требует перезапуска игры/сервера.
- **Блок и ведро:** по умолчанию билдер создаёт блок жидкости и ведро; `.noBlock()` отключает блок. Для кастомного типа жидкости (путёвые точки мобов, редкость, звуки) используйте `.type(type => { ... })` или отдельный реестр `neoforge:fluid_type`.
- **Текстуры:** `.stillTexture(...)` и `.flowingTexture(...)` задают пути к PNG в `kubejs/assets/<ns>/textures/block/...`; можно генерировать через `ClientEvents.generateAssets`.
- **Тип жидкости:** методы билдера типа (`canSwim`, `canDrown`, `density`, `viscosity`, `temperature`, `fallDistanceModifier`, `motionScale`, `sound`, `addDripstoneDripping` и т.д.) вызываются внутри `.type(type => { ... })` или в `StartupEvents.registry('neoforge:fluid_type', ...)`.
- **Рецепты и теги:** жидкости можно использовать в тегах (`ServerEvents.tags('minecraft:fluid', ...)`) и рецептах; в рецептах — `#tag` или `Fluid.of('kubejs:liquid_ruby', 1000)`.

## Пример

{{ example:EX-START-05 }}

## Тур по API жидкостей и билдеров

- `Fluid`, `FluidStack`, `FluidAmounts`, `FluidIngredient`, `SizedFluidIngredient`: [`EX-GLOBAL-05`](../reference/examples.md#EX-GLOBAL-05) и [Глобальные объекты: игровые](../reference/globals-game.md).
- Все методы `FluidBuilder`/`FluidTypeBuilder`: [`EX-TOUR-BUILDERS`](../reference/examples.md#EX-TOUR-BUILDERS), [Билдеры жидкостей и прочих объектов](../reference/builders-fluids-misc.md).

## Как проверить

Перезапустите игру, проверьте `logs/kubejs/startup.log`. Поставьте блок жидкости ведром или проверьте `/kubejs hand` на ведре; ошибки текстур видны в `logs/kubejs/client.log`.

## Дальше

[Эффекты, зелья, атрибуты, вкладки и прочие регистрации](misc-registries.md).
