# How to remove an item recipe

This is the first practical task: remove the recipe of a specific item (for example `minecraft:diamond_sword`) without replacing it. In KubeJS this is done in `server_scripts` with a `ServerEvents.recipes` handler and `event.remove(...)`.

## What you need to know

- **File:** `kubejs/server_scripts/remove_recipe.js`.
- **Script type:** `server_scripts` — recipes are loaded by the server (the integrated server in singleplayer).
- **Reload:** `/kubejs reload server-scripts`, then `/reload` (or restart the world).
- **Filter:** `{ output: 'minecraft:diamond_sword' }` matches every recipe whose result is that item. All matching recipes are removed (crafting, smelting, etc.), not just one.

## Example

{{ example:EX-SERVER-01 }}

## Verifying the result

1. Save the file.
2. Run `/kubejs reload server-scripts`, then `/reload`.
3. Open the recipe book or recipe viewer (JEI/REI/EMI): the diamond sword recipe is gone.
4. Check `logs/kubejs/server.log` — there should be no new errors after loading.

If the log says `Unknown event 'ServerEvents.recipe'`, check the event name: in 2101 it is `ServerEvents.recipes`. If the recipe is still there, make sure the file is in `kubejs/server_scripts/` and that you ran `/reload` after reloading scripts.

## Next

- Remove a recipe by id or mod: `event.remove({ id: 'minecraft:bread' })`, `event.remove({ mod: 'some_mod' })` — see [Recipe filters and modification](modify-recipes.md).
- Add your own recipe: [How to add recipes](add-recipes.md).
- Full event API: [`ServerEvents.recipes`](../reference/events-startup-server.md).
