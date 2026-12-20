# First script

Here is a minimal working script for `startup_scripts`. It registers nothing and only writes log messages so you can confirm that KubeJS loads your files.

## Steps

1. Open the `kubejs/startup_scripts/` folder (create it if it does not exist yet).
2. Create `hello.js` with the code below.
3. Start the game/server (or run `/kubejs reload startup-scripts`; for the first run a restart is safer).
4. Open `logs/kubejs/startup.log` and look for `Hello from KubeJS!` and `StartupEvents.init fired`.

{{ example:EX-FIRST-01 }}

## What happens here

- `console.info(...)` writes to the log of the script type running the file (`startup.log` for startup scripts).
- `StartupEvents.init` and `StartupEvents.postInit` are startup-phase events. The handler is passed as `event => { ... }`.
- Note: there are no Java classes or imports in JS; syntax is ordinary JavaScript. Java classes, when needed, are loaded separately via `Java.loadClass(...)` subject to the ClassFilter (see [Java from JS](java-interop.md)).

## What next

- Learn where log lines go and how to debug errors: [Errors, logs and reload](errors-reload.md).
- Register your own items and blocks: [Items and tools](../tasks/items.md), [Blocks](../tasks/blocks.md).
- Ready for a practical task? Start with [How to remove an item recipe](../tasks/remove-recipe.md).
