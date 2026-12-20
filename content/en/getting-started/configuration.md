# Configuration

KubeJS reads JSON configs from `kubejs/config/` (and `local/kubejs/` for dev settings). After editing configs run `/kubejs reload config` or restart the game: some settings are applied only on startup.

## `common.json`

| Key | Default | Purpose |
| --- | --- | --- |
| `hide_server_script_errors` | `false` | hide server script errors from players (details stay in the server log) |
| `server_only` | `false` | server-scripts-only mode; recipes use vanilla schemas instead of `kubejs:shaped`/`kubejs:shapeless` |
| `announce_reload` | `true` | announce script reloads in chat |
| `packmode` | `""` | current packmode; changed via `/kubejs packmode <name>` |
| `save_dev_properties_in_config` | `false` | keep dev settings in `config` instead of `local/kubejs` |
| `allow_async_streams` | `true` | allow asynchronous streams in scripts |
| `match_json_recipes` | `true` | match recipes against source JSON when modifying |
| `ignore_custom_unique_recipe_ids` | `false` | ignore custom recipe id uniqueness errors |
| `startup_error_gui` | `true` | show the startup error screen in singleplayer |
| `startup_error_report_url` | `""` | URL for the report button on the error screen |
| `remove_slot_limit` | `false` | remove slot stack-size limits |
| `default_max_stack_size` | `0` | default stack size for new items (0 = vanilla) |
| `creative_mode_tab_icon`, `creative_mode_tab_name` | — | icon and name of the KubeJS creative tab (JSON component) |

## `client.json`

| Key | Default | Purpose |
| --- | --- | --- |
| `window_title` | `""` | window title (empty = standard) |
| `disable_recipe_book` | `false` | disable the recipe book |
| `export_atlases` | `false` | export atlases for debugging |
| `blur_scaled_pack_icon` | `true` | blur the scaled pack icon |
| `custom_stack_size_text` | `true` | custom stack count text |
| `shrink_stack_size_text` | `true` | shrink stack count text |

## `web_server.json`

Local KubeJS web server for tooling (Explorer, editor):

| Key | Default | Purpose |
| --- | --- | --- |
| `enabled` | `true` | enable the local web server |
| `port` | `61423` | HTTP/WebSocket port |
| `public_address` | `""` | public address (for links) |
| `auth` | random string | auth token; do not publish it |

This is a tooling service, not JS API: endpoints such as `/api/mods`, `/api/registries`, `/api/tags`, `/api/assets.zip`, `/api/console/<script>/stream` (and with auth `/api/browse`) are not called from scripts directly.

## `dev.json`

Dev settings live in `local/kubejs/dev.json` (or `config` when `save_dev_properties_in_config` is enabled). Useful keys: `log_added_recipes`, `log_removed_recipes`, `log_modified_recipes`, `log_skipped_recipes`, `log_recipe_debug`, `log_skipped_tags`, `log_erroring_recipes`, `log_erroring_parsed_recipes`, `log_invalid_recipe_handlers`, `log_skipped_plugins`, `log_generated_data`, `log_event_error_stack_trace`, `log_changes_in_chat`, `strict_tags`, `always_capture_errors`, `reload_on_file_save`, `virtual_pack_output`, `kubedex_sound`, `open_uri_format` (`vscode`, `vscodium`, `vscode-oss` or a URI template).

## Inspect and reload

{{ example:EX-CMD-02 }}

Next: [Java from JS and ClassFilter](java-interop.md).
