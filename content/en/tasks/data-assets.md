# Data and asset generation

KubeJS can generate data pack and resource pack files from scripts without copying JSON/PNG manually.

## Data pack: `ServerEvents.generateData`

`ServerEvents.generateData('after_mods', event => { ... })` runs in `server_scripts` (usually on start/reload). The `event` (`KubeDataGenerator`) can write JSON/data:

- `event.json('namespace:path.json', object)` — arbitrary data pack JSON.
- `event.dataMap(DataMap.typeOf('minecraft:item', 'neoforge:furnace_fuels'), map => { ... })` — NeoForge data map.
- `event.setCompostable(...)`, `event.removeCompostable(...)`, `event.setFurnaceFuel(...)`, `event.removeFurnaceFuel(...)`, `event.setMonsterRoomMobs(...)`, `event.setOxidizable(...)`, `event.setWaxable(...)`, etc. — ready helpers.
- Recipes are usually created with `ServerEvents.recipes` rather than hand-written JSON.

{{ example:EX-SERVER-09 }}

## Custom JSON recipe schemas

`kubejs/data/<namespace>/kubejs/recipe_schema/<id>.json` describes a new recipe type `<namespace>:<id>` (or overrides an existing one). Details: [Custom JSON recipe schemas](recipe-schema-json.md).

{{ example:EX-SERVER-SCHEMA-JSON }}

## Assets: `ClientEvents.generateAssets`

In `client_scripts`, `ClientEvents.generateAssets('after_mods', event => ...)` (`KubeAssetGenerator`) creates client resources:

- item models (`defaultItemModel`, `defaultHandheldItemModel`, `itemModel`), block models and blockstates (`blockModel`, `blockState`, `multipartState`),
- particles (`particle`), sounds (`sounds`), texts/JSON (`text`, `json`),
- textures: `event.loadTexture(...)`, `event.texture(...)`, `event.stencil(...)`, `event.mask(...)`; `LoadedTexture` fields/methods via `Java.loadClass('dev.latvian.mods.kubejs.client.LoadedTexture')`.

{{ example:EX-CLIENT-05 }}

## Localisation and tooltips

- `ClientEvents.lang('ru_ru', event => { event.add('item.kubejs.ruby', 'Рубин'); ... })` — translation keys; `event.add`/`event.rename`/`event.remove`/`event.addAll`.
- `ItemEvents.modifyTooltips(event => ...)` and `ItemEvents.dynamicTooltips(...)` — modify item tooltips; tooltip actions (`add`, `remove`, `clear`, `insert`, ...) are available on the event.

{{ example:EX-CLIENT-03 }}

{{ example:EX-CLIENT-04 }}

## Particles, atlases and client API

{{ example:EX-CLIENT-06 }}

Tour of `LoadedTexture`, model faces and sound references: [`EX-TOUR-CLIENT-ASSETS`](../reference/examples.md#EX-TOUR-CLIENT-ASSETS). Tour of the client API (`Client`, input, atlases, scheduler): [`EX-TOUR-CLIENT-API`](../reference/examples.md#EX-TOUR-CLIENT-API).

## Reload and verify

- Data pack: `/kubejs reload server-scripts`, then `/reload`; inspect files with `/kubejs export debug` or `/kubejs export pack-folders`.
- Assets: F3+T (or `/kubejs reload client-scripts` / `/kubejs reload textures` / `/kubejs reload lang`); errors go to `logs/kubejs/client.log`.

## Next

[JEI/REI/EMI recipe viewers](recipe-viewers.md).
