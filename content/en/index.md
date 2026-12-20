# KubeJS 2101 Documentation

Bilingual reference for **KubeJS 2101.7.2** on **Minecraft 1.21.1 / NeoForge 21.1.199** (Rhino 2101.2.7-build.81, Java 21). Source is pinned to commit [`ba1f7225`](https://github.com/kube-mods/kubejs/tree/ba1f722587e57ba08f922dfe9ca119b9345beaa9) (2026-11-15). The language switcher in the header opens the same article in the other language.

{{ stats }}

## How to read the docs

1. **[Getting started](getting-started/installation.md)** — installation, folders, first script, errors, reload, metadata and configuration.
2. **[Practical tasks](tasks/remove-recipe.md)** — beginner-friendly walkthroughs. The section starts with [“How to remove an item recipe”](tasks/remove-recipe.md).
3. **[Complete reference](reference/index.md)** — registry-generated pages for every event, method, builder, command and integration; [example catalogue](reference/examples.md) and [coverage](reference/coverage.md).
4. **Addons and internals** — kept separate from user JS scripts: [Java plugins (addons)](reference/addons.md) and [internal Java call map](reference/internal.md).

## A note on verification

Every example is gathered from the pinned KubeJS 2101 source and syntax-checked with `node --check`. The examples were **not executed in Minecraft 2101**: registry entries and examples carry `source-verified` and `runtime_tested: false`. A Node.js syntax check is not proof of KubeJS runtime behaviour: some calls depend on installed mods, assets, the Minecraft version and event context. `source-verified` means “checked against the source”, not “tested in game”.

## Machine-readable data

- [registry.json](/KubeJS-Documentation/api/registry.json) — unified API registry (JS name, kind, signature, context, source with lines, examples, status).
- [internal_calls.json](/KubeJS-Documentation/api/internal_calls.json) — separate internal Java call map.
- [examples.json](/KubeJS-Documentation/api/examples.json) — single source of example code and descriptions.

## Licences and sources

KubeJS is licensed under LGPLv3; source links point to the pinned `kube-mods/kubejs` commit. This documentation site is not an upstream repository publication and does not use old wiki/documentation URLs as its site address.
