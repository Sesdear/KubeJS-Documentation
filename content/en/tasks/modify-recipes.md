# How to modify a recipe, its ingredients and result

Inside `ServerEvents.recipes` you can find recipes with filters, change ingredients/result, replace inputs and outputs, and control how ingredients are consumed.

## Capabilities

- `event.replaceInput(filter, from, to)` replaces an ingredient in matching recipes; `event.replaceOutput(filter, from, to)` replaces the result.
- `event.remove(filter)` removes recipes; a filter can be a string (`'minecraft:bread'`, `'/^minecraft:.*_boat$/'`), an array, an object `{ id, type, group, mod, input, output, or, not }` or a JS function.
- `event.forEachRecipe(filter, recipe => { ... })` iterates recipes and lets you modify them.
- A recipe (`KubeRecipe`) exposes chainable methods: `.id(...)`, `.group(...)`, `.set(key, value)`, `.merge({...})`, `.keepIngredient(...)`, `.damageIngredient(...)`, `.replaceIngredient(...)`, `.consumeIngredient(...)`, `.customIngredientAction(...)`, `.modifyResult(...)`.
- `ServerEvents.modifyRecipeResult` and `ServerEvents.modifyRecipeIngredient` compute result/remaining ingredient dynamically by an id referenced in the recipe.
- `ServerEvents.afterRecipes` runs after recipes are loaded (handy for final edits and logging).

## Example: filters and modification

{{ example:EX-SERVER-03 }}

## Example: editing recipes and ingredient actions

{{ example:EX-SERVER-04 }}

## Recipe method tour

All `KubeRecipe` methods, keys, filters and limitations: [`EX-SERVER-TOUR-RECIPE-API`](../reference/examples.md#EX-SERVER-TOUR-RECIPE-API) and [Recipes](../reference/recipes.md). Do not use `recipe.stage(...)`: recipe stages are unsupported in 2101 and the method throws (`unavailable` in the reference).

## After recipe loading

{{ example:EX-SERVER-05 }}

## Reload and verify

- Save the file into `kubejs/server_scripts/`.
- `/kubejs reload server-scripts`, then `/reload`.
- Ensure `logs/kubejs/server.log` has no recipe errors and the change is visible in a recipe viewer or when crafting.

## Next

[Tags](tags.md) and [Recipe viewers](recipe-viewers.md).
