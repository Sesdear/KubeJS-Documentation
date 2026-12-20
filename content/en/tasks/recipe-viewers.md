# Recipe viewers: JEI, REI, EMI

KubeJS provides unified `RecipeViewerEvents` for JEI, REI and EMI. Handlers can be registered on the server (`server_scripts`) and on the client (`client_scripts`); server data syncs to clients.

## 2101 specifics

- **JEI disables itself when EMI is installed** (the JEI plugin checks for EMI). In an EMI pack the events go through the EMI plugin.
- `RecipeViewerEvents.registerSubtypes(...)` on the server supports only `event.useComponents(...)`; full subtype interpreter registration `event.register(filter, interpreter)` is client-only (`client_scripts`). Calling `register(...)` on the server throws `UnsupportedOperationException`.
- A viewer mod (JEI/REI/EMI) must be installed; otherwise events have no viewer to render entries.

## Server events

{{ example:EX-VIEWER-01 }}

## Client subtype interpreters and tooltips

{{ example:EX-VIEWER-02 }}

Tooltip action add/remove/clear tour: [`EX-CLIENT-TOUR-TOOLTIPS-CLEAR`](../reference/examples.md#EX-CLIENT-TOUR-TOOLTIPS-CLEAR).

## Event methods

Methods are identical across JEI/REI/EMI implementations: `addEntries`, `removeEntries`, `removeEntriesCompletely`, `groupEntries`, `addInformation`, `registerSubtypes`, `removeCategories`, `removeRecipes`, `addRecipes`, `addRecipesCatalyst`, etc. See [Integrations reference](../reference/integrations.md) for signatures and sources; events are listed under [Client events](../reference/events-client.md).

## Verify

- Server handlers: save into `server_scripts`, run `/kubejs reload server-scripts` and `/reload`.
- Client handlers: save into `client_scripts`, press F3+T or run `/kubejs reload client-scripts`.
- Open JEI/REI/EMI and check added/hidden entries; errors go to `logs/kubejs/server.log` and `client.log`.

## Next

[Integrations: Architectury, ExtendedCrafting, DankStorage, GameStages and the web server](integrations.md).
