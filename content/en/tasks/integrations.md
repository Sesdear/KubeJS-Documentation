# Integrations

## Architectury

`ArchitecturyIntegration` registers a type wrapper for `dev.architectury.fluid.FluidStack` via `FluidWrapper.wrap`. It adds no JS methods, but lets you pass KubeJS fluids to Architectury methods expecting its `FluidStack`. The integration class methods (`wrapArchFluid`, `registerTypeWrappers`) are marked `addon_api` in the reference — they are not user JS API.

## ExtendedCrafting and DankStorage

KubeJS 2101 ships built-in JSON recipe schemas for these mods (they work only when the mod and its serializer are installed):

- `extendedcrafting:shaped_table` (parent `kubejs:shaped`) and alias `event.recipes.extendedCraftingShaped`;
- `extendedcrafting:shapeless_table` (parent `kubejs:shapeless`) and alias `event.recipes.extendedCraftingShapeless`;
- `dankstorage:upgrade` (parent `kubejs:shaped`) and alias `event.recipes.dankStorageUpgrade`.

{{ example:EX-INT-01 }}

Actual mod fields may differ from the bundled schema. Inspect the schema JSON with `/kubejs export recipe-schema-json <type>` (writes to the server log, may be inaccurate).

## GameStages

The GameStages integration is **commented out** in 2101 source (`GameStagesIntegration`, `GameStagesWrapper`, `GameStageEventJS`). Use built-in KubeJS stages: `player.stages.add/has/remove/toggle` and `PlayerEvents.stageAdded`/`stageRemoved`. Reference status: `unavailable`.

## Local web server

`web_server.json` enables the local HTTP/WebSocket server (`enabled`, `port` 61423, `public_address`, `auth`). It is a tooling service, not JS API: endpoints `/api/mods`, `/api/registries`, `/api/tags`, `/api/assets.zip`, `/api/console/<script>/stream`, and with auth `/api/browse`. Do not publish `auth`.

## JEI / REI / EMI

See [Recipe viewers](recipe-viewers.md) and [Integrations reference](../reference/integrations.md).

## Next

[Chest GUI, inventory and notifications](gui.md).
