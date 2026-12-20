# Commands: built-in and custom

## Built-in `/kubejs` and `/kjs`

`/kjs` aliases `/kubejs`. Permission commands require permission level 2 or singleplayer (`sp || hasPermission(2)`).

{{ example:EX-CMD-01 }}

## Reload and export

{{ example:EX-CMD-02 }}

## Stages, packmode, persistentData and dev-eval

{{ example:EX-CMD-03 }}

Important: `/kubejs generate-typings` replies `WIP!` in 2101 (client implementation is a stub); `/kubejs eval` is registered only outside production (dev). `/kubejs export recipe-schema-json` writes JSON to the server log and may be inaccurate. Full list and limitations: [Commands reference](../reference/commands.md).

## Custom commands: basicCommand

The simplest way to add a command is `ServerEvents.basicCommand('name', event => ...)` (permission-gated) or `ServerEvents.basicPublicCommand('name', event => ...)` (public). The event provides `event.respond(...)`, `event.respondLazily(...)`, `event.getPlayer()`, `event.getLevel()`, `event.getBlock()`, `event.getInput()`.

{{ example:EX-SERVER-07 }}

## Custom commands: Brigadier (commandRegistry)

For arguments, subcommands, suggestions and complex logic use `ServerEvents.commandRegistry(event => ...)` and Minecraft's Brigadier API.

{{ example:EX-SERVER-08 }}

## Verify

Commands work after `/kubejs reload server-scripts` (or restart). Run `/kubejs help` and your command in chat; check `logs/kubejs/server.log` and `/kubejs errors server`.

## Next

[Players, world, entities and network](players-world.md).
