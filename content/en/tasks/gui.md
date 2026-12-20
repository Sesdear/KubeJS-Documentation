# Chest GUI, inventory and notifications

KubeJS can open server-side chest/inventory GUIs and show toast notifications. In 2101 there are **two different APIs** named `openChestGUI`:

1. `player.openChestGUI(Component title, int rows, Consumer<ChestMenuData> gui)` — event menu (`ChestMenuData`): slots, buttons, click handlers, `playerSlots`, `closed`, `mouseItem`, `capturedInventory`, `rows`.
2. `player.openChestGUI(Consumer<KubeJSGUI> gui)` — low-level layout (`KubeJSGUI`): `width`, `height`, `title`, `inventory`, `inventoryWidth`, `inventoryHeight`, `inventoryLabelX/Y`, `playerSlotsX/Y`. `openInventoryGUI(...)` uses it too.

Do not mix fields: `gui.inventoryWidth` belongs to `KubeJSGUI`, not `ChestMenuData`; `gui.slot(...)` belongs to `ChestMenuData`, not `KubeJSGUI`.

## Slots and clicks (`ChestMenuData`)

- `gui.slot(x, y, slot => ...)`, `gui.slot(x0, y0, x1, y1, ...)`, `gui.getSlot(x, y)`, `gui.button(x, y, stack, name, leftClicked)`.
- Slot members: `setItem`, `getItem`, `setLeftClicked`, `setRightClicked`, `setMiddleClicked`, `setShiftLeftClicked`, `setShiftRightClicked`, `setSwapped`, `setThrown`, `setDoubleClicked`, `clicked(type, button, callback, autoHandle)`, `resetClickHandlers`; fields `gui`, `index`, `x`, `y`, `clicked`, `data`, `clickHandlers`, `inventory`, `inventorySlot`.
- Click event (`ChestMenuClickEvent`): fields `slot`, `type`, `button`, `handled` and `setHandled()`.
- Inventory click (`ChestMenuInventoryClickEvent`): `getIndex()`, `getItem()`, `setItem(...)`, fields `type`, `button`.
- `gui.sync()` broadcasts an update; `gui.closed` is the close callback; `gui.handleClick(...)` simulates a click.

## Example

{{ example:EX-SERVER-13 }}

## Notifications

`Notification.ofTitle(title, text)`, `Notification.ofText(text)`, `Notification.of(...)`; fields/constants `DEFAULT_DURATION`, `DEFAULT_OUTLINE_COLOR`, `DEFAULT_BORDER_COLOR`, `DEFAULT_BACKGROUND_COLOR`; pass to `player.notify(notification)` (or `player.notify(title, text)`). The toast is sent to the client via a KubeJS packet; the client needs KubeJS.

## Inventory and capture

- `player.captureInventory(true)` saves the inventory and returns a `Container`; `true` means auto-restore on close/disconnect. To restore manually use `server.restoreInventories()`.
- `player.openInventoryGUI(inventory, title [, columns] [, rows])` opens a KubeJS inventory as a GUI.
- Container methods (`InventoryKJS`, `ContainerKJS`): `getSlots`, `getStackInSlot`, `insertItem`, `extractItem`, `setStackInSlot`, `getSlotLimit`, `isItemValid`, `isMutable`, `setChanged`, `asContainer`, `count*`, `getAllItems`. See [`EX-TOUR-ITEMS-API`](../reference/examples.md#EX-TOUR-ITEMS-API).

## Verify

Save the script into `server_scripts`, run `/kubejs reload server-scripts` and `/reload`; `/rubymenu` and `/rubyinv` from the example open the menus. Errors go to `logs/kubejs/server.log` and `logs/kubejs/client.log`.

## Next

[Custom JSON recipe schemas](recipe-schema-json.md).
