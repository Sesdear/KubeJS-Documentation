# Script metadata, packmode and load order

KubeJS reads special comments in a script file (on any line starting with `//`) and uses them as load properties. Syntax: `// key: value` or `// key=value`.

| Property | Example | Effect |
| --- | --- | --- |
| `priority` | `// priority: 100` | load order; a higher number runs earlier (default `0`). Equal priorities are sorted by path |
| `ignored` / `ignore` | `// ignored: true` | the file is not loaded (log says `Ignored`) |
| `packmode` | `// packmode: expert` | the file loads only when `common.json` (`packmode`) or `/kubejs packmode` matches the value; empty means no restriction |
| `requires` | `// requires: jei` | the file loads only if the mod with that id is present. Use several `// requires: <modid>` lines; `// requires: client` means “physical client only” |

Example header:

```js
// priority: 50
// requires: jei
// requires: create
// packmode: normal

ServerEvents.recipes(event => {
  // ...
})
```

Important: metadata comment lines are stripped before evaluation, so do not use this syntax for ordinary notes like `// note: value` — it will be parsed as a `note` property. Regular comments not matching `word: value` stay normal comments.

## Multiple files and order

- `priority` orders files of the same script type. Do not rely on ordering between script types: startup → server/client.
- Share data between scripts through `global` (writable in startup only) or `persistentData`/`DataMap`.
- `packmode` is useful for alternative recipe sets (e.g. `normal` and `expert`). `/kubejs packmode` shows the current mode, `/kubejs packmode <name>` changes it (saved in `common.json`).

{{ example:EX-CMD-03 }}

## Checking metadata changes

After editing `priority`, `requires` or `ignored`, reload the matching script type (`/kubejs reload startup-scripts` or `/kubejs reload server-scripts`). A skipped file reports its reason in the log (`Ignored`, `Client only`, `Pack mode mismatch`, `Mod <id> is not loaded`).

Next: [Configuration](configuration.md).
