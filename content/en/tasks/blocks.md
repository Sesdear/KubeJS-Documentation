# Blocks, crops and block entities

Blocks are registered in `startup_scripts` via `StartupEvents.registry('block', event => event.create('id'))`. The second argument chooses a builder type: `slab`, `stairs`, `fence`, `wall`, `fence_gate`, `pressure_plate`, `button`, `falling`, `crop`, `cardinal`, `carpet`, `door`, `trapdoor`, `pillar`, `detector`.

## Basics

- **File:** `kubejs/startup_scripts/`.
- **Restart:** new blocks appear only after a game/server restart (startup registrations).
- **Models and textures:** `.texture('namespace:block/name')` uses `kubejs/assets/<ns>/textures/block/name.png`; for complex shapes generate models with `ClientEvents.generateAssets` or ship JSON files manually.
- **Tags and tools:** `.tagBoth([...])` adds a tag to both the block and its item; `.requiresTool()` plus `minecraft:mineable/pickaxe` makes it pickaxe-mineable.
- **Properties:** `hardness`, `resistance`, `lightLevel`, `soundType`, `mapColor`, `explosionResistance`, `noCollision`, `randomTick`, `rightClick`, `leftClick`, `placed`, `broken`, `drops`, `blockEntity(...)` etc. Full list in [builders](../reference/builders-item-block.md).

## Basic block family

{{ example:EX-START-02 }}

## Crop and block callbacks

{{ example:EX-START-03 }}

## Block entity: inventory, tank and energy

{{ example:EX-START-04 }}

## Block builder and object tours

- All block builder methods (sounds, waterlogging, `dynamicMapColor`, `instrument`, `tagBlock`, `blockEntity`): [`EX-TOUR-BUILDERS`](../reference/examples.md#EX-TOUR-BUILDERS).
- `Block`, `BlockState`, `LevelBlock`, predicates and `AABB`: [`EX-GLOBAL-06`](../reference/examples.md#EX-GLOBAL-06), [`EX-TOUR-WORLD`](../reference/examples.md#EX-TOUR-WORLD), [`EX-TOUR-WORLD-API`](../reference/examples.md#EX-TOUR-WORLD-API).
- Reference: [Objects: entities and world](../reference/objects-entities-world.md), [Item and block builders](../reference/builders-item-block.md).

## Verify

Restart the game, check `logs/kubejs/startup.log`, place the block and use `/kubejs hand` and `/kubejs errors startup`.

## Next

[Custom fluids](fluids.md).
