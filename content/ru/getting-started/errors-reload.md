# Ошибки, логи и перезагрузка

KubeJS пишет ошибки скриптов в отдельные лог-файлы и умеет показывать их в игре. Главное правило: **сначала прочитайте сообщение в логе**, там указаны файл, строка, тип скриптов и причина.

## Где смотреть ошибки

| Ситуация | Где смотреть |
| --- | --- |
| startup_scripts | `logs/kubejs/startup.log`, команда `/kubejs errors startup` (в singleplayer откроет экран ошибок, в мультиплеере отправит данные клиенту с KubeJS) |
| server_scripts | `logs/kubejs/server.log`, команда `/kubejs errors server`; в singleplayer — экран ошибок, для выделенного сервера смотрите файл лога |
| client_scripts | `logs/kubejs/client.log`, команда `/kubejs errors client` |
| открыть лог в редакторе | `/kubejs logs startup`, `/kubejs logs server`, `/kubejs logs client` (клиентская команда, использует `open_uri_format`, по умолчанию VS Code) |

Старые файлы `kubejs/logs/*.txt` из прежних версий при запуске мигрируют в `.log`. Если лог пуст, проверьте, что скрипт лежит в правильной папке (`startup_scripts` / `server_scripts` / `client_scripts`) и имеет расширение `.js`.

## Как выглядит и читается ошибка

KubeJS выводит сообщение об ошибке скрипта с указанием файла и строки, например:

```text
[server_scripts]: Error in file 'broken_recipe.js' at line 1: Unknown event 'ServerEvents.recipe'!
```

Строка `Unknown event 'ServerEvents.recipe'!` означает, что такого события нет: в 2101 событие называется `ServerEvents.recipes` (с `s`). Ниже — намеренно сломанный пример для тренировки: он **не должен работать** и нужен, чтобы увидеть, как выглядит ошибка в логе и на экране ошибок.

{{ example:EX-FIRST-02 }}

## Как исправить эту учебную ошибку

Замените `ServerEvents.recipe(` на `ServerEvents.recipes(`. После исправления сохраните файл и перезагрузите серверные скрипты.

Другие частые причины:

- **Скрипт не того типа.** `StartupEvents.registry(...)` в `server_scripts` не сработает; `ServerEvents.recipes` в `startup_scripts` тоже.
- **Опечатка в имени события или метода.** Сверяйтесь с [полным справочником](../reference/index.md), а не со старыми примерами.
- **Обращение к объекту, который может быть `null`** (например, `event.getPlayer()` в консольной команде или `event.getEntity()` у не-игрока). Добавьте проверку `if (!player) return`.
- **Использование ванильного Java-класса без `Java.loadClass`** или класса, запрещённого ClassFilter.
- **Ошибка только в рантайме** (например, несуществующий предмет в `Item.of(...)`). Синтаксис при этом верный; сообщение появится в логе при выполнении события.

## Перезагрузка без перезапуска

| Что изменили | Команда / действие |
| --- | --- |
| JSON-конфиги | `/kubejs reload config` (в singleplayer также перечитывает `client.json`) |
| startup_scripts | `/kubejs reload startup-scripts` (регистрации объектов могут не обновиться — перезапустите игру) |
| server_scripts | `/kubejs reload server-scripts`, затем `/reload` для рецептов/тегов/лута |
| client_scripts | `/kubejs reload client-scripts` или F3+T |
| текстуры/модели/язык | `/kubejs reload textures`, `/kubejs reload lang` или F3+T |
| всё сразу | перезапуск мира/игры |

{{ example:EX-CMD-02 }}

## Как убедиться, что ошибок нет

- В логе соответствующего типа нет строк `Error`/`Exception` после загрузки.
- `/kubejs errors startup|server|client` отвечает `No errors found!` (или открывает пустой экран ошибок).
- Для команд и событий: выполните действие в игре и проверьте новые строки в `logs/kubejs/server.log` или `client.log`.

Дальше: [Метаданные скриптов](script-metadata.md) и [Конфигурация](configuration.md).
