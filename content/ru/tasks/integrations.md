# Интеграции

## Architectury

`ArchitecturyIntegration` регистрирует type wrapper для `dev.architectury.fluid.FluidStack` через `FluidWrapper.wrap`. JS-методов не добавляет, но позволяет передавать жидкости KubeJS в методы Architectury, ожидающие его `FluidStack`. Методы самого интеграционного Java-класса (`wrapArchFluid`, `registerTypeWrappers`) помечены в справочнике как `addon_api` — это не пользовательский JS API.

## ExtendedCrafting и DankStorage

KubeJS 2101 поставляет встроенные JSON-схемы рецептов для этих модов (работают, только если мод установлен и его сериализатор зарегистрирован):

- `extendedcrafting:shaped_table` (родитель `kubejs:shaped`) и псевдоним `event.recipes.extendedCraftingShaped`;
- `extendedcrafting:shapeless_table` (родитель `kubejs:shapeless`) и псевдоним `event.recipes.extendedCraftingShapeless`;
- `dankstorage:upgrade` (родитель `kubejs:shaped`) и псевдоним `event.recipes.dankStorageUpgrade`.

{{ example:EX-INT-01 }}

Реальные поля модов могут отличаться от встроенной схемы. Проверяйте JSON-описание схемы командой `/kubejs export recipe-schema-json <type>` (вывод в лог сервера, может быть неточным).

## GameStages

Интеграция GameStages в 2101 **закомментирована** в исходниках (`GameStagesIntegration`, `GameStagesWrapper`, `GameStageEventJS`). Используйте встроенные этапы KubeJS: `player.stages.add/has/remove/toggle` и события `PlayerEvents.stageAdded`/`stageRemoved`. Статус интеграции в справочнике: `unavailable`.

## Локальный веб-сервер

`web_server.json` включает локальный HTTP/WebSocket-сервер (`enabled`, `port` 61423, `public_address`, `auth`). Это сервис для инструментов (Explorer/редактор), а не JS API: эндпоинты `/api/mods`, `/api/registries`, `/api/tags`, `/api/assets.zip`, `/api/console/<script>/stream`, а с авторизацией `/api/browse`. Не публикуйте значение `auth`.

## JEI / REI / EMI

См. [Просмотрщики рецептов](recipe-viewers.md) и [справочник интеграций](../reference/integrations.md).

## Дальше

[Сундук-GUI, инвентарь и уведомления](gui.md).
