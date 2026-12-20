# Item, block and fluid tags

Tags (`#minecraft:planks`, `#c:gems`) mark groups of items/blocks/fluids for recipes, loot and mods. In KubeJS 2101 server registry tags are added in `ServerEvents.tags('<registry>', event => ...)`.

## Important 2101 detail: two passes

`ServerEvents.tags` runs in two passes. First your handler records actions (`event.add`, `event.remove`, `event.removeAll`) without seeing tag contents. Then KubeJS applies the actions when tags are built. Therefore inside the handler **do not read tag contents** (`getObjectIds()` etc.) — they are not final yet; use `ServerEvents.afterRecipes` or recipe loading for final tags.

## Example

{{ example:EX-SERVER-06 }}

## Event methods and fields

- `event.add(tag, elements)` / `event.add(tag, elements, replace)` — add elements to a tag.
- `event.remove(tag, elements)` / `event.removeAll(tag)` — remove elements / clear a tag.
- The event is targeted at a registry: `ServerEvents.tags('minecraft:item', ...)`, `'minecraft:block'`, `'minecraft:fluid'`, etc.
- Inspect tags with `/kubejs list-tag <registry> [tag]` and `/kubejs dump registry <registry>`.

## Reload and verify

Save the file into `server_scripts`, run `/kubejs reload server-scripts`, then `/reload`. Check `/kubejs list-tag minecraft:item <tag>` and `server.log`.

## Next

[Your own items, food, tools and armor](items.md).
