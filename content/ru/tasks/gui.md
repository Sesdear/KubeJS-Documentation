# Сундук-GUI, инвентарь и уведомления

KubeJS умеет открывать серверные GUI на основе сундука/инвентаря и показывать уведомления (toast). В 2101 есть **два разных API** с методом `openChestGUI`:

1. `player.openChestGUI(Component title, int rows, Consumer<ChestMenuData> gui)` — событийное меню (`ChestMenuData`): слоты, кнопки, обработчики кликов, `playerSlots`, `closed`, `mouseItem`, `capturedInventory`, `rows`.
2. `player.openChestGUI(Consumer<KubeJSGUI> gui)` — низкоуровневый макет (`KubeJSGUI`): `width`, `height`, `title`, `inventory`, `inventoryWidth`, `inventoryHeight`, `inventoryLabelX/Y`, `playerSlotsX/Y`. Его же использует `openInventoryGUI(...)`.

Не смешивайте поля этих объектов: например, `gui.inventoryWidth` есть у `KubeJSGUI`, но не у `ChestMenuData`; `gui.slot(...)` — у `ChestMenuData`, но не у `KubeJSGUI`.

## Слоты и клики (`ChestMenuData`)

- `gui.slot(x, y, slot => ...)`, `gui.slot(x0, y0, x1, y1, ...)`, `gui.getSlot(x, y)`, `gui.button(x, y, stack, name, leftClicked)`.
- У слота: `setItem`, `getItem`, `setLeftClicked`, `setRightClicked`, `setMiddleClicked`, `setShiftLeftClicked`, `setShiftRightClicked`, `setSwapped`, `setThrown`, `setDoubleClicked`, `clicked(type, button, callback, autoHandle)`, `resetClickHandlers`, поля `gui`, `index`, `x`, `y`, `clicked`, `data`, `clickHandlers`, `inventory`, `inventorySlot`.
- У события клика (`ChestMenuClickEvent`): поля `slot`, `type`, `button`, `handled` и метод `setHandled()`.
- У клика по инвентарю (`ChestMenuInventoryClickEvent`): `getIndex()`, `getItem()`, `setItem(...)`, поля `type`, `button`.
- `gui.sync()` рассылает обновление; `gui.closed` — callback закрытия; `gui.handleClick(...)` — программный клик.

## Пример

{{ example:EX-SERVER-13 }}

## Уведомления

`Notification.ofTitle(title, text)`, `Notification.ofText(text)`, `Notification.of(...)`; поля/константы `DEFAULT_DURATION`, `DEFAULT_OUTLINE_COLOR`, `DEFAULT_BORDER_COLOR`, `DEFAULT_BACKGROUND_COLOR`; передаётся в `player.notify(notification)` (или `player.notify(title, text)`). Показ уведомления на клиенте выполняется через пакет KubeJS; клиент должен иметь KubeJS.

## Инвентарь и захват предметов

- `player.captureInventory(true)` сохраняет инвентарь и возвращает `Container`; `true` означает авто-восстановление при закрытии/выходе. Для ручного восстановления используйте `server.restoreInventories()`.
- `player.openInventoryGUI(inventory, title [, columns] [, rows])` открывает инвентарь KubeJS как GUI.
- Методы работы с контейнерами (`InventoryKJS`, `ContainerKJS`): `getSlots`, `getStackInSlot`, `insertItem`, `extractItem`, `setStackInSlot`, `getSlotLimit`, `isItemValid`, `isMutable`, `setChanged`, `asContainer`, `count*`, `getAllItems`. См. [`EX-TOUR-ITEMS-API`](../reference/examples.md#EX-TOUR-ITEMS-API).

## Как проверить

Сохраните скрипт в `server_scripts`, выполните `/kubejs reload server-scripts` и `/reload`; команды `/rubymenu` и `/rubyinv` из примера откроют меню. Ошибки — в `logs/kubejs/server.log` и `logs/kubejs/client.log`.

## Дальше

[Свои JSON-схемы рецептов](recipe-schema-json.md).
