# Конфигурация

KubeJS читает JSON-конфиги из `kubejs/config/` (и `local/kubejs/` для dev-настроек). После правки конфигов выполните `/kubejs reload config` или перезапустите игру: часть настроек применяется только при старте.

## `common.json`

| Ключ | По умолчанию | Назначение |
| --- | --- | --- |
| `hide_server_script_errors` | `false` | скрывать ошибки серверных скриптов от игроков (подробности остаются в логе сервера) |
| `server_only` | `false` | режим только серверных скриптов; для рецептов используются ванильные схемы вместо `kubejs:shaped`/`kubejs:shapeless` |
| `announce_reload` | `true` | объявлять о перезагрузке скриптов в чате |
| `packmode` | `""` | текущий packmode; меняется командой `/kubejs packmode <name>` |
| `save_dev_properties_in_config` | `false` | хранить dev-настройки в `config` вместо `local/kubejs` |
| `allow_async_streams` | `true` | разрешить асинхронные потоки в скриптах |
| `match_json_recipes` | `true` | сопоставлять рецепты с исходным JSON при изменении |
| `ignore_custom_unique_recipe_ids` | `false` | игнорировать ошибки уникальности id пользовательских рецептов |
| `startup_error_gui` | `true` | показывать экран ошибок startup-скриптов в singleplayer |
| `startup_error_report_url` | `""` | URL для кнопки отправки отчёта на экране ошибок |
| `remove_slot_limit` | `false` | снять ограничение размера стака в слотах |
| `default_max_stack_size` | `0` | размер стака по умолчанию для новых предметов (0 — ванильный) |
| `creative_mode_tab_icon`, `creative_mode_tab_name` | — | иконка и имя вкладки KubeJS в creative (JSON-компонент) |

## `client.json`

| Ключ | По умолчанию | Назначение |
| --- | --- | --- |
| `window_title` | `""` | заголовок окна (пусто — стандартный) |
| `disable_recipe_book` | `false` | отключить книгу рецептов |
| `export_atlases` | `false` | экспортировать атласы для отладки |
| `blur_scaled_pack_icon` | `true` | размывать увеличенную иконку пака |
| `custom_stack_size_text` | `true` | кастомный текст количества предметов |
| `shrink_stack_size_text` | `true` | уменьшать текст количества |

## `web_server.json`

Локальный веб-сервер KubeJS для инструментов (Explorer, редактор):

| Ключ | По умолчанию | Назначение |
| --- | --- | --- |
| `enabled` | `true` | включён ли локальный веб-сервер |
| `port` | `61423` | порт HTTP/WebSocket |
| `public_address` | `""` | публичный адрес (для ссылок) |
| `auth` | случайная строка | токен авторизации; не публикуйте его |

Это сервис для инструментов, а не JS API: эндпоинты вроде `/api/mods`, `/api/registries`, `/api/tags`, `/api/assets.zip`, `/api/console/<script>/stream` (а с авторизацией — `/api/browse`) не вызываются из скриптов напрямую.

## `dev.json`

Dev-настройки лежат в `local/kubejs/dev.json` (или в `config`, если включён `save_dev_properties_in_config`). Полезные ключи: `log_added_recipes`, `log_removed_recipes`, `log_modified_recipes`, `log_skipped_recipes`, `log_recipe_debug`, `log_skipped_tags`, `log_erroring_recipes`, `log_erroring_parsed_recipes`, `log_invalid_recipe_handlers`, `log_skipped_plugins`, `log_generated_data`, `log_event_error_stack_trace`, `log_changes_in_chat`, `strict_tags`, `always_capture_errors`, `reload_on_file_save`, `virtual_pack_output`, `kubedex_sound`, `open_uri_format` (`vscode`, `vscodium`, `vscode-oss` или шаблон URI).

## Просмотр и перезагрузка

{{ example:EX-CMD-02 }}

Дальше: [Java из JS и ClassFilter](java-interop.md).
