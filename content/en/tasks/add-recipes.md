# How to add recipes

New recipes are added inside `ServerEvents.recipes` with `event.shaped(...)`, `event.shapeless(...)`, `event.smelting(...)` and `event.recipes.<namespace>.<schema>(...)`.

## Rules of thumb

- **File:** `kubejs/server_scripts/`.
- **Script type:** `server_scripts`.
- **Reload:** `/kubejs reload server-scripts`, then `/reload`.
- **Recipe id:** without `.id('namespace:path')` KubeJS generates an id. An explicit id is useful if you later want to remove or edit the recipe.
- **Ingredients:** `'minecraft:iron_ingot'` is an item; `'#minecraft:planks'` is a tag; `'2x minecraft:stick'` or `Item.of('minecraft:stick', 2)` sets a count. Shaped pattern keys are single characters.
- **Output:** `Item.of('minecraft:diamond', 2)` for multiple items.

## Example

{{ example:EX-SERVER-02 }}

## Other recipe types

Recipe types come from KubeJS built-in JSON schemas (`data/minecraft/kubejs/recipe_schema/`). For a full tour of all types, including cooking, smithing, stonecutting, special recipes and schema functions, see the catalogue: [`EX-TOUR-RECIPES`](../reference/examples.md#EX-TOUR-RECIPES).

For third-party schemas (ExtendedCrafting, DankStorage) see [Integrations](integrations.md) and [Custom JSON schemas](recipe-schema-json.md).

## Verify

1. Reload server scripts and the data pack (`/reload`).
2. Open the recipe viewer/book — the recipe should appear.
3. Check `logs/kubejs/server.log`: recipe parse errors include type and recipe id.

## Next

[How to modify an existing recipe and its ingredients](modify-recipes.md).
