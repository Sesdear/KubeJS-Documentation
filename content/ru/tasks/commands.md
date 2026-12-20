# Команды: встроенные и свои

## Встроенные команды `/kubejs` и `/kjs`

`/kjs` — псевдоним `/kubejs`. Команды с правами требуют permission level 2 или одиночной игры (предикат `sp || hasPermission(2)`).

{{ example:EX-CMD-01 }}

## Перезагрузка и экспорт

{{ example:EX-CMD-02 }}

## Этапы, packmode, persistentData и dev-eval

{{ example:EX-CMD-03 }}

Важно: `/kubejs generate-typings` в 2101 отвечает `WIP!` (клиентская реализация — заглушка); `/kubejs eval` зарегистрирована только вне production-окружения (dev). `/kubejs export recipe-schema-json` пишет JSON в лог сервера и может быть неточным. Полный список и ограничения — в [справочнике команд](../reference/commands.md).

## Свои команды: basicCommand

Самый простой способ добавить команду — `ServerEvents.basicCommand('name', event => ...)` (требует прав) или `ServerEvents.basicPublicCommand('name', event => ...)` (доступна всем). В обработчике доступны `event.respond(...)`, `event.respondLazily(...)`, `event.getPlayer()`, `event.getLevel()`, `event.getBlock()`, `event.getInput()`.

{{ example:EX-SERVER-07 }}

## Свои команды: Brigadier (commandRegistry)

Для аргументов, подкоманд, предложений и сложной логики используйте `ServerEvents.commandRegistry(event => ...)` и Brigadier API из Minecraft.

{{ example:EX-SERVER-08 }}

## Как проверить

Команды работают сразу после `/kubejs reload server-scripts` (или перезапуска). Проверьте в чате `/kubejs help` и выполните свою команду; ошибки смотрите в `logs/kubejs/server.log` и `/kubejs errors server`.

## Дальше

[Игроки, мир, сущности и сеть](players-world.md).
