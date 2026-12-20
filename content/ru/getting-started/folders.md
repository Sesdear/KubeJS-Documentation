# Папки и типы скриптов

KubeJS загружает JavaScript-файлы из `kubejs/` в три разных этапа и на две стороны (клиент/сервер). Один и тот же код не обязан работать во всех папках: у каждого типа скриптов свой набор глобальных объектов, событий и время загрузки.

| Папка | Тип скриптов | Когда загружается | Что сюда кладут |
| --- | --- | --- | --- |
| `kubejs/startup_scripts/` | startup | один раз при старте игры/сервера до создания миров | регистрация предметов, блоков, жидкостей, эффектов, вкладок, изменение ванильных объектов, `ItemEvents.toolTierRegistry` |
| `kubejs/server_scripts/` | server | при загрузке мира и по `/reload`, `/kubejs reload server-scripts` | рецепты, теги, команды, события игрока/мира/блоков, генерация данных, сетевые каналы |
| `kubejs/client_scripts/` | client | при запуске клиента, по F3+T или `/kubejs reload client-scripts` | клиентские события, тултипы, генерация ассетов, локализация, частицы, подсветка |
| `kubejs/assets/` | ресурспак (клиент) | F3+T | свои модели, текстуры, звуки, языки; можно генерировать из client_scripts |
| `kubejs/data/` | датапак (сервер) | `/reload` / перезапуск | свои JSON-рецепты, теги, лут, JSON-схемы рецептов `data/<ns>/kubejs/recipe_schema/*.json` |
| `kubejs/config/` | конфиги | `/kubejs reload config` (частично) | `common.json`, `client.json`, `web_server.json` |
| `kubejs/logs/` | логи скриптов | постоянно | `startup.log`, `server.log`, `client.log` |
| `local/kubejs/` | локальные данные | по необходимости | `dev.json`, экспорт (`export`, `exported_packs`), сгенерированные файлы |

## startup_scripts

Скрипты выполняются один раз при запуске. Здесь доступны `StartupEvents`, `ItemEvents.toolTierRegistry`, а также часть `ClientEvents` (регистрация рендереров, экранов, клавиш, `ClientEvents.generateAssets` выполняется на клиенте). Регистрация новых объектов (`StartupEvents.registry`) должна происходить именно здесь: `/kubejs reload startup-scripts` не гарантирует обновление уже созданных реестров, надёжнее перезапустить игру.

## server_scripts

Скрипты серверной стороны; работают и в singleplayer (встроенный сервер), и на выделенном сервере. Здесь живут `ServerEvents`, `PlayerEvents`, `BlockEvents`, `ItemEvents` (серверные), `EntityEvents`, `LevelEvents`, `NetworkEvents`. После правок рецептов/тегов обычно нужно `/kubejs reload server-scripts`, затем `/reload` (или перезапуск мира).

## client_scripts

Скрипты физического клиента; на выделенном сервере они не выполняются. Клиентские события (`ClientEvents`, клиентские `ItemEvents.modifyTooltips`, `KeyBindEvents` в обработке нажатий) и генераторы ресурсов. Если играет только сервер — клиентские скрипты в лог сервера не попадут.

## Общие правила

- Используйте расширение `.js`; файлы можно раскладывать по подпапкам.
- Один файл — один тип скриптов. Нельзя загрузить серверный скрипт из `client_scripts` и наоборот.
- Комментарии в начале строк (`// priority: 10`, `// requires: jei`, `// ignored: true`, `// packmode: normal`) управляют загрузкой файла — см. [Метаданные скриптов](script-metadata.md).
- `global` доступен на запись только в `startup_scripts`; в server/client он только для чтения.

Дальше: [Первый скрипт](first-script.md).
