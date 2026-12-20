# Java from JS and ClassFilter

KubeJS lets scripts access Java classes from Minecraft, NeoForge and mods through `Java.loadClass` and `Java.tryLoadClass`. That does not make every public Java method part of the JS API: access is limited by the `ClassFilter`, and some methods are hidden with `@HideFromJS` or require internal types.

## Loading classes

```js
const ArrayList = Java.loadClass('java.util.ArrayList')
const loaded = Java.loadClass('java.util.ArrayList')
console.info('same=' + (ArrayList === loaded))
console.info('missing=' + Java.tryLoadClass('no.such.Class'))
```

- `Java.loadClass(name)` loads and caches a class; a denied or missing class logs an error.
- `Java.tryLoadClass(name)` returns `null` if the class cannot be loaded/found.
- `Java.cast(Class, object)` casts an object; `Java.createConsole(name)` creates a separate logger.
- `NativeEvents.onEvent(Class, handler)` / `NativeEvents.onEvent(priority, Class, handler)` subscribe to native NeoForge events for the current script type.
- `Platform` reports Minecraft/KubeJS versions, the mod list and environment details.

{{ example:EX-GLOBAL-07 }}

## ClassFilter denylist

The KubeJS class filter (`kubejs.classfilter.txt`) denies whole packages and individual classes by default:

- `java.lang` (except selected classes), `java.io` (except `Closeable`, `Serializable`), `java.nio` (except `ByteOrder`), `java.net`;
- `sun`, `com.sun`, `io.netty`, ASM, mixins, `nashorn`, `lwjgl.system`;
- `dev.latvian.mods.kubejs.script`, `dev.latvian.mods.kubejs.plugin`, `dev.latvian.mods.kubejs.core`;
- `net.neoforged.fml`, `cpw.mods.modlauncher`, `cpw.mods.gross`, `net.minecraft.Util`;
- access to `java.lang.reflect` (Reflection) and `ClassLoader` is denied separately.

Attempting to load a denied class reports a ClassFilter error; this is protection against unsafe access, not a bug. Do not bypass the filter: use a Java plugin (addon) or the built-in KubeJS events/builders to extend the API.

## Types matter

- Objects returned by KubeJS events are already wrapped for JS; KubeJS methods (`player.tell(...)`, `block.getId()`) and ordinary public Minecraft methods are available.
- Strings like `'minecraft:stone'` are often converted automatically to `ResourceLocation`, `ItemStack`, `Holder` and other types by KubeJS type wrappers. This does not mean a string works everywhere: check the signature in the reference.
- Entries marked `ambiguous` in the reference are public Java members whose JS use is unverified or technical.

Next: [How to remove an item recipe](../tasks/remove-recipe.md).
