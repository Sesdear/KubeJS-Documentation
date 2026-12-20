# Генерация данных и ресурсов

KubeJS умеет создавать датапак- и ресурспак-файлы из скриптов, не копируя JSON/PNG вручную.

## Датапак: `ServerEvents.generateData`

`ServerEvents.generateData('after_mods', event => { ... })` выполняется в `server_scripts` (обычно при запуске/перезагрузке). Объект `event` (`KubeDataGenerator`) умеет писать JSON/данные:

- `event.json('namespace:path.json', object)` — произвольный JSON в датапак.
- `event.dataMap(DataMap.typeOf('minecraft:item', 'neoforge:furnace_fuels'), map => { ... })` — data map NeoForge.
- `event.setCompostable(...)`, `event.removeCompostable(...)`, `event.setFurnaceFuel(...)`, `event.removeFurnaceFuel(...)`, `event.setMonsterRoomMobs(...)`, `event.setOxidizable(...)`, `event.setWaxable(...)` и др. — готовые хелперы.
- Для рецептов чаще используют `ServerEvents.recipes`, а не ручной JSON.

{{ example:EX-SERVER-09 }}

## Свои JSON-схемы рецептов

Файл `kubejs/data/<namespace>/kubejs/recipe_schema/<id>.json` описывает новый тип рецепта `<namespace>:<id>` (или переопределяет существующий). Подробнее — [Свои JSON-схемы рецептов](recipe-schema-json.md).

{{ example:EX-SERVER-SCHEMA-JSON }}

## Ресурсы: `ClientEvents.generateAssets`

В `client_scripts` событие `ClientEvents.generateAssets('after_mods', event => ...)` (`KubeAssetGenerator`) создаёт клиентские ресурсы:

- модели предметов (`defaultItemModel`, `defaultHandheldItemModel`, `itemModel`), модели и blockstate блоков (`blockModel`, `blockState`, `multipartState`),
- частицы (`particle`), звуки (`sounds`), тексты/JSON (`text`, `json`),
- текстуры: `event.loadTexture(...)`, `event.texture(...)`, `event.stencil(...)`, `event.mask(...)`; `LoadedTexture` поля/методы — через `Java.loadClass('dev.latvian.mods.kubejs.client.LoadedTexture')`.

{{ example:EX-CLIENT-05 }}

## Локализация и тултипы

- `ClientEvents.lang('ru_ru', event => { event.add('item.kubejs.ruby', 'Рубин'); ... })` — ключи локализации; `event.add`/`event.rename`/`event.remove`/`event.addAll`.
- `ItemEvents.modifyTooltips(event => ...)` и `ItemEvents.dynamicTooltips(...)` — изменение подсказок предметов; действия тултипа (`add`, `remove`, `clear`, `insert`, ...) доступны в событии.

{{ example:EX-CLIENT-03 }}

{{ example:EX-CLIENT-04 }}

## Частицы, атласы и клиентские API

{{ example:EX-CLIENT-06 }}

Тур по `LoadedTexture`, граням моделей и звуковым ссылкам: [`EX-TOUR-CLIENT-ASSETS`](../reference/examples.md#EX-TOUR-CLIENT-ASSETS). Тур по клиентскому API (`Client`, ввод, атласы, планировщик): [`EX-TOUR-CLIENT-API`](../reference/examples.md#EX-TOUR-CLIENT-API).

## Перезагрузка и проверка

- Датапак: `/kubejs reload server-scripts`, затем `/reload`; файлы можно посмотреть через `/kubejs export debug` или `/kubejs export pack-folders`.
- Ресурсы: F3+T (или `/kubejs reload client-scripts` / `/kubejs reload textures` / `/kubejs reload lang`); ошибки — в `logs/kubejs/client.log`.

## Дальше

[Просмотрщики рецептов JEI/REI/EMI](recipe-viewers.md).
