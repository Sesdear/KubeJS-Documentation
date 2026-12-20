# Custom JSON recipe schemas

KubeJS 2101 stores recipe types in JSON schemas. Put a custom schema into the data pack at:

```text
kubejs/data/<namespace>/kubejs/recipe_schema/<id>.json
```

It describes recipe type `<namespace>:<id>`. If the game has no own `RecipeSerializer` for the type, set `override_type` to an existing serializer id — recipes will then be saved as that serializer with your schema fields.

## Schema JSON fields

| Field | Purpose |
| --- | --- |
| `parent` | parent schema id (inherits keys, constructors, functions, post-processors) |
| `override_type` | serializer id actually used when saving |
| `recipe_factory` | KubeRecipe factory (usually unnecessary) |
| `keys` | key list: `name`, `type` (string or component object), `role` (`input`/`output`/`other`), `optional`, `excluded`, `function_names`, ... |
| `constructors` | list of constructors `{ keys: [...] }`; if omitted KubeJS builds one from required/optional keys |
| `functions` | named schema functions, e.g. `set` a key (`noShrink`, `buildingCategory`) |
| `unique` | keys checked for uniqueness on load |
| `mappings` | extra aliases for `event.recipes.*` |
| `post_processors` | post-processors (e.g. `kubejs:key_pattern_cleanup`) |
| `hidden`, `merge`, `override_keys` | hide from type list, merge and override keys |

## Built-in components

Components (`type` of a key or `component` inside containers): `ignore`, `boolean`, `string`, `optional_string`, `id`, `character`, `int`, `long`, `float`, `double`, `non_negative_int`, `positive_int`, `list`, `enum`, `map`, `pattern`, `either`, `custom_object`, `ingredient`, `optional_ingredient`, `sized_ingredient`, `flat_sized_ingredient`, `item_stack`, `optional_item_stack`, `filtered_item_stack`, `fluid_stack`, `fluid_ingredient`, `sized_fluid_ingredient`, `flat_sized_fluid_ingredient`, `nested_sized_fluid_ingredient`, `block`, `block_state`, `block_state_string`, `ticks`, `seconds`, `minutes`, `hours`, `item_tag`, `block_tag`, `fluid_tag`, `entity_type_tag`, `biome_tag`, `nested_recipe`, `crafting_book_category`, `cooking_book_category`, `dimension_resource_key`, `loot_table_resource_key`, `registry_element`, `tag`.

Full signatures and limitations: [Recipes reference](../reference/recipes.md).

## Example schema and its usage

{{ example:EX-SERVER-SCHEMA-JSON }}

## Verify

Place files into `kubejs/data/...` and `kubejs/server_scripts/`, restart the world or run `/reload`. Check `logs/kubejs/server.log`; dump a schema with `/kubejs export recipe-schema-json <namespace:id>` (writes to the server log; output may be inaccurate). If a schema or recipe fails to load, the log names the recipe type and the failing key/component.

## Next

[Recipes reference](../reference/recipes.md) and [example catalogue](../reference/examples.md).
