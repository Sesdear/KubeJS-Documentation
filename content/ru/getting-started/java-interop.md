# Java из JS и ClassFilter

KubeJS позволяет обращаться к Java-классам Minecraft, NeoForge и модов из скриптов через `Java.loadClass` и `Java.tryLoadClass`. Это не делает любой публичный Java-метод частью JS API: доступ ограничен `ClassFilter`, а некоторые методы скрыты `@HideFromJS` или требуют внутренних типов.

## Загрузка классов

```js
const ArrayList = Java.loadClass('java.util.ArrayList')
const loaded = Java.loadClass('java.util.ArrayList')
console.info('same=' + (ArrayList === loaded))
console.info('missing=' + Java.tryLoadClass('no.such.Class'))
```

- `Java.loadClass(name)` загружает класс и кэширует его; при запрете или отсутствии класса — ошибка в лог скрипта.
- `Java.tryLoadClass(name)` возвращает `null`, если класс не найден/не загружен.
- `Java.cast(Class, object)` и `Java.createConsole(name)` — дополнительные помощники (`Java.cast` приводит объект к типу, `createConsole` создаёт отдельный логгер).
- `NativeEvents.onEvent(Class, handler)` / `NativeEvents.onEvent(priority, Class, handler)` подписывают на нативные события NeoForge для текущего типа скриптов.
- `Platform` даёт сведения о версии Minecraft/KubeJS, списке модов и окружении.

{{ example:EX-GLOBAL-07 }}

## ClassFilter: что запрещено

Фильтр классов KubeJS (`kubejs.classfilter.txt`) по умолчанию запрещает целые пакеты и отдельные классы. Запрещены:

- `java.lang` (кроме отдельных разрешённых классов) и `java.io` (кроме `Closeable`, `Serializable`), `java.nio` (кроме `ByteOrder`), `java.net`;
- `sun`, `com.sun`, `io.netty`, ASM, миксины, `nashorn`, `lwjgl.system`;
- `dev.latvian.mods.kubejs.script`, `dev.latvian.mods.kubejs.plugin`, `dev.latvian.mods.kubejs.core`;
- `net.neoforged.fml`, `cpw.mods.modlauncher`, `cpw.mods.gross`, `net.minecraft.Util`;
- доступ к `java.lang.reflect` (Reflection) и `ClassLoader` запрещён отдельно.

При попытке загрузить запрещённый класс KubeJS сообщает об ошибке ClassFilter; это не баг, а защита от небезопасного доступа. Не пытайтесь обходить фильтр: для расширения API используйте Java-плагин (аддон) или штатные события/билдеры KubeJS.

## Важно про типы

- Объекты, возвращаемые событиями KubeJS, уже обёрнуты для JS; у них доступны методы KubeJS (`player.tell(...)`, `block.getId()`) и обычные публичные методы Minecraft.
- Строки вида `'minecraft:stone'` часто автоматически преобразуются в `ResourceLocation`, `ItemStack`, `Holder` и другие типы через type wrappers KubeJS. Это не значит, что строку можно передать куда угодно: сверяйтесь с сигнатурой в справочнике.
- Поля и методы, помеченные в справочнике как `ambiguous`, — публичные Java-элементы, но их вызов из JS не подтверждён или является техническим.

Дальше: [Как убрать рецепт предмета](../tasks/remove-recipe.md).
