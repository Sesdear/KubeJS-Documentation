# Custom fluids

Fluids are registered in `startup_scripts`: `StartupEvents.registry('fluid', event => event.create('id', 'thin' | 'thick' | 'default'))`. `thin` creates a flowing fluid like water, `thick` a more viscous one, `default` a base builder.

## Key facts

- **File:** `kubejs/startup_scripts/`.
- **Restart:** fluid registration requires a game/server restart.
- **Block and bucket:** by default the builder creates a fluid block and bucket; `.noBlock()` disables the block. For a custom fluid type (path types, rarity, sounds) use `.type(type => { ... })` or the separate `neoforge:fluid_type` registry.
- **Textures:** `.stillTexture(...)` and `.flowingTexture(...)` point to PNGs in `kubejs/assets/<ns>/textures/block/...`; they can be generated with `ClientEvents.generateAssets`.
- **Fluid type:** builder type methods (`canSwim`, `canDrown`, `density`, `viscosity`, `temperature`, `fallDistanceModifier`, `motionScale`, `sound`, `addDripstoneDripping`, etc.) are called inside `.type(type => { ... })` or `StartupEvents.registry('neoforge:fluid_type', ...)`.
- **Recipes and tags:** use fluids in tags (`ServerEvents.tags('minecraft:fluid', ...)`) and recipes; in recipes pass `#tag` or `Fluid.of('kubejs:liquid_ruby', 1000)`.

## Example

{{ example:EX-START-05 }}

## Fluid API and builder tours

- `Fluid`, `FluidStack`, `FluidAmounts`, `FluidIngredient`, `SizedFluidIngredient`: [`EX-GLOBAL-05`](../reference/examples.md#EX-GLOBAL-05) and [Global objects: game](../reference/globals-game.md).
- All `FluidBuilder`/`FluidTypeBuilder` methods: [`EX-TOUR-BUILDERS`](../reference/examples.md#EX-TOUR-BUILDERS), [Fluid and misc builders](../reference/builders-fluids-misc.md).

## Verify

Restart the game and check `logs/kubejs/startup.log`. Place the fluid block with a bucket or check `/kubejs hand` on the bucket; texture errors appear in `logs/kubejs/client.log`.

## Next

[Effects, potions, attributes, tabs and other registries](misc-registries.md).
