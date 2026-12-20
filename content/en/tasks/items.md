# Custom items, food, tools and armor

Items are registered in `startup_scripts` via `StartupEvents.registry('item', event => ...)` and `event.create('id')` (or `event.create('id', 'type')`). A plain item uses type `default` (omitted by default); tools use `sword`, `pickaxe`, `axe`, `shovel`, `hoe`, `shears`; armor uses `helmet`, `chestplate`, `leggings`, `boots`, `animal_armor`; templates use `smithing_template`.

## Key facts

- **File:** `kubejs/startup_scripts/`.
- **Reload:** new object registration requires a game/server restart (or `/kubejs reload startup-scripts`, noting registries may not refresh).
- **Textures and models:** place PNG and JSON model under `kubejs/assets/<namespace>/textures|models/...` or generate the model with `ClientEvents.generateAssets` (see [Data and assets](data-assets.md)). `displayName(...)` sets the display name; `.texture(...)`/`.parentModel(...)` sets the model.
- **Tags:** `.tag([...])` adds item tags needed for recipes and tools (`minecraft:mineable/pickaxe`, etc.).
- **Food:** `.food(food => { food.nutrition(6); food.saturation(0.8); food.alwaysEdible(); food.effect(...); ... })`.
- **Tools:** type `sword` requires `.tier(...)` (a vanilla id or a custom tier from `ItemEvents.toolTierRegistry`, called in `startup_scripts`).
- **Armor:** requires an armor material from `StartupEvents.registry('armor_material', ...)` or a vanilla id.

## Items, food and tools

{{ example:EX-START-01 }}

## Custom tool tier and armor

{{ example:EX-START-07 }}

## Modifying vanilla items and blocks

In `startup_scripts` you can modify existing items and blocks with `ItemEvents.modification` and `BlockEvents.modification`:

{{ example:EX-START-06 }}

## Item API and builder tours

- `ItemStack`, components, ingredients and inventories: [`EX-TOUR-ITEMS-API`](../reference/examples.md#EX-TOUR-ITEMS-API), [`EX-GLOBAL-04`](../reference/examples.md#EX-GLOBAL-04).
- All builder methods: [`EX-TOUR-BUILDERS`](../reference/examples.md#EX-TOUR-BUILDERS) and [Item and block builders](../reference/builders-item-block.md).

## Verify

Restart the game/server and check `logs/kubejs/startup.log`. The item should appear in a creative tab (or your tab, see [Other registries](misc-registries.md)); `/kubejs hand` prints the held item id and tags.

## Next

[Blocks](blocks.md).
