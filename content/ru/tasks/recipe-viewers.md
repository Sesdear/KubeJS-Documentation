# Просмотрщики рецептов: JEI, REI, EMI

KubeJS предоставляет единые события `RecipeViewerEvents` для JEI, REI и EMI. Обработчики можно регистрировать на сервере (`server_scripts`) и на клиенте (`client_scripts`); серверные данные синхронизируются на клиент.

## Важно про 2101

- **JEI отключается, если установлен EMI** (плагин JEI проверяет наличие EMI). В сборке с EMI события идут через EMI-плагин.
- `RecipeViewerEvents.registerSubtypes(...)` на сервере умеет только `event.useComponents(...)`; полноценная регистрация интерпретатора `event.register(filter, interpreter)` работает на клиенте (`client_scripts`). На сервере вызов `register(...)` бросает `UnsupportedOperationException`.
- Для просмотрщика нужен установленный JEI/REI/EMI; без него события не отрисуют записи.

## Серверные события

{{ example:EX-VIEWER-01 }}

## Клиентские интерпретаторы подтипов и тултипы

{{ example:EX-VIEWER-02 }}

Тур по очистке/удалению действий тултипов: [`EX-CLIENT-TOUR-TOOLTIPS-CLEAR`](../reference/examples.md#EX-CLIENT-TOUR-TOOLTIPS-CLEAR).

## Методы событий

Методы одинаковы для JEI/REI/EMI-реализаций: `addEntries`, `removeEntries`, `removeEntriesCompletely`, `groupEntries`, `addInformation`, `registerSubtypes`, `removeCategories`, `removeRecipes`, `addRecipes`, `addRecipesCatalyst` и др. Полный список сигнатур с исходниками — в [справочнике интеграций](../reference/integrations.md); события — в [Клиентские события](../reference/events-client.md).

## Как проверить

- Серверные обработчики: сохраните в `server_scripts`, выполните `/kubejs reload server-scripts` и `/reload`.
- Клиентские: сохраните в `client_scripts`, выполните F3+T или `/kubejs reload client-scripts`.
- Откройте JEI/REI/EMI и проверьте добавленные/скрытые записи; ошибки смотрите в `logs/kubejs/server.log` и `client.log`.

## Дальше

[Интеграции: Architectury, ExtendedCrafting, DankStorage, GameStages и веб-сервер](integrations.md).
