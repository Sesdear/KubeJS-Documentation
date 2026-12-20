#!/usr/bin/env python3
"""Generate bilingual (RU/EN) MkDocs sources from content/ and data/*.json."""
from __future__ import annotations

import json
import os
import re
import shutil
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
CONTENT = ROOT / "content"
DOCS = ROOT / "docs"

SHA = "ba1f722587e57ba08f922dfe9ca119b9345beaa9"
SHORT_SHA = SHA[:7]
UPSTREAM = "https://github.com/kube-mods/kubejs"
BASE_PATH = "/KubeJS-Documentation/"
VERSIONS = {
    "minecraft": "1.21.1",
    "neoforge": "21.1.199",
    "kubejs": "2101.7.2",
    "rhino": "2101.2.7-build.81",
    "java": "21",
    "architectury": "13.0.8",
    "jei": "19.25.0.322",
    "rei": "16.0.799",
    "emi": "1.1.22",
    "bat": "2101.1.0-build.1",
    "tiny_server": "1.0.0-build.33",
    "gif_lib": "1.7",
}

EXAMPLE_CATEGORY = {
    "getting-started": ("Начало работы", "Getting started"),
    "startup": ("startup_scripts", "startup_scripts"),
    "server": ("server_scripts", "server_scripts"),
    "client": ("client_scripts", "client_scripts"),
    "globals": ("Глобальные объекты", "Globals"),
    "objects": ("Объекты и API", "Objects and API"),
    "integrations": ("Интеграции", "Integrations"),
    "commands": ("Команды", "Commands"),
}

KIND_TITLES = {
    "ru": {
        "event_group": "Группы событий",
        "event": "События",
        "event_member": "Методы событий",
        "event_property": "Поля событий",
        "event_common": "Общие методы событий",
        "global": "Глобальные привязки",
        "global_method": "Методы глобальных объектов",
        "global_property": "Свойства и константы глобальных объектов",
        "global_function": "Глобальные функции",
        "builder_type": "Типы билдеров",
        "builder_method": "Методы билдеров",
        "builder_helper_method": "Методы вспомогательных классов",
        "builder_helper_property": "Поля вспомогательных классов",
        "object_method": "Методы объектов",
        "object_property": "Поля объектов",
        "recipe_type": "Типы рецептов",
        "recipe_method": "Методы KubeRecipe",
        "recipe_filter": "Фильтры рецептов",
        "recipe_action": "Действия с ингредиентами",
        "recipe_schema_function": "Функции схем рецептов",
        "recipe_key_function": "Builder-функции ключей рецептов",
        "recipe_component": "Компоненты схем рецептов",
        "recipe_postprocessor": "Постпроцессоры схем",
        "command": "Команды",
        "integration": "Интеграции",
        "integration_method": "Методы событий просмотрщиков",
        "addon_hook": "Хуки Java-плагинов (KubeJSPlugin)",
        "internal": "Внутренние вызовы",
    },
    "en": {
        "event_group": "Event groups",
        "event": "Events",
        "event_member": "Event methods",
        "event_property": "Event fields",
        "event_common": "Common event methods",
        "global": "Global bindings",
        "global_method": "Global object methods",
        "global_property": "Global object properties and constants",
        "global_function": "Global functions",
        "builder_type": "Builder types",
        "builder_method": "Builder methods",
        "builder_helper_method": "Helper class methods",
        "builder_helper_property": "Helper class fields",
        "object_method": "Object methods",
        "object_property": "Object fields",
        "recipe_type": "Recipe types",
        "recipe_method": "KubeRecipe methods",
        "recipe_filter": "Recipe filters",
        "recipe_action": "Ingredient actions",
        "recipe_schema_function": "Recipe schema functions",
        "recipe_key_function": "Recipe key builder functions",
        "recipe_component": "Recipe schema components",
        "recipe_postprocessor": "Schema post-processors",
        "command": "Commands",
        "integration": "Integrations",
        "integration_method": "Recipe viewer event methods",
        "addon_hook": "Java plugin hooks (KubeJSPlugin)",
        "internal": "Internal calls",
    },
}

STATUS_NOTE = {
    "ru": {
        "confirmed": "подтверждён по исходникам 2101",
        "ambiguous": "публичный Java-элемент, но его использование из JS не подтверждено/техническое",
        "addon_schema": "используется в JSON-схемах и Java-API, не функция JS-скрипта",
        "addon_api": "API Java-плагина (аддона), недоступен из пользовательского JS",
        "unavailable": "не работает/недоступно в 2101, причина указана в ограничениях",
        "not_script_api": "не является JS API (встроенный сервис/инструмент)",
        "internal": "внутренний механизм KubeJS",
    },
    "en": {
        "confirmed": "confirmed against 2101 source",
        "ambiguous": "public Java member whose JS usage is unverified/technical",
        "addon_schema": "used by JSON schemas and Java API, not a JS script function",
        "addon_api": "Java plugin (addon) API, not available to user JS",
        "unavailable": "not working/unavailable in 2101; see limitations",
        "not_script_api": "not a JS API (built-in service/tooling)",
        "internal": "KubeJS internal mechanism",
    },
}

T = {
    "ru": {
        "version_line": f"KubeJS {VERSIONS['kubejs']} · Minecraft {VERSIONS['minecraft']} · NeoForge {VERSIONS['neoforge']} · Rhino {VERSIONS['rhino']} · Java {VERSIONS['java']} · исходник `{SHORT_SHA}`",
        "file": "Файл",
        "script_type": "Тип скрипта",
        "status": "Статус проверки",
        "what": "Что меняет",
        "reload": "Что перезагрузить",
        "expected": "Как увидеть результат",
        "notes": "Примечания",
        "verify": "Проверка",
        "extra": "Дополнительный файл",
        "catalog_link": "Открыть в каталоге примеров",
        "example_heading": "Пример",
        "inline_anchor": "example",
        "catalog_anchor": "",
        "sig": "Сигнатура",
        "kind": "Вид",
        "deps": "Зависимости",
        "availability": "Доступность",
        "why": "Зачем",
        "where": "Где вызывать",
        "how": "Как",
        "params": "Параметры",
        "result": "Результат",
        "limitations": "Ограничения",
        "applies": "Доступно у объектов",
        "source": "Исходник",
        "examples": "Примеры",
        "no_example": "Пример не приводится: элемент технический, недоступный или относится к Java-аддону.",
        "error_hint": "Если вызов не сработал",
        "error_hint_text": "проверьте `logs/kubejs/` соответствующего типа скриптов и выполните `/kubejs errors startup|server|client`; ошибка укажет файл, строку и причину.",
        "title": "Документация KubeJS 2101",
        "catalog_title": "Каталог примеров",
        "coverage_title": "Покрытие реестра и статусы",
        "all_examples": "Все примеры кода",
        "repo_data": "Машиночитаемые данные",
        "downloaded": "Скачать",
    },
    "en": {
        "version_line": f"KubeJS {VERSIONS['kubejs']} · Minecraft {VERSIONS['minecraft']} · NeoForge {VERSIONS['neoforge']} · Rhino {VERSIONS['rhino']} · Java {VERSIONS['java']} · source `{SHORT_SHA}`",
        "file": "File",
        "script_type": "Script type",
        "status": "Verification status",
        "what": "What it changes",
        "reload": "What to reload",
        "expected": "How to see the result",
        "notes": "Notes",
        "verify": "Verification",
        "extra": "Additional file",
        "catalog_link": "Open in the example catalogue",
        "example_heading": "Example",
        "inline_anchor": "example",
        "catalog_anchor": "",
        "sig": "Signature",
        "kind": "Kind",
        "deps": "Dependencies",
        "availability": "Availability",
        "why": "Why",
        "where": "Where to call",
        "how": "How",
        "params": "Parameters",
        "result": "Result",
        "limitations": "Limitations",
        "applies": "Available on objects",
        "source": "Source",
        "examples": "Examples",
        "no_example": "No example is attached: this item is technical, unavailable or Java-addon only.",
        "error_hint": "If the call fails",
        "error_hint_text": "check `logs/kubejs/` for the matching script type and run `/kubejs errors startup|server|client`; the error reports the file, line and cause.",
        "title": "KubeJS 2101 Documentation",
        "catalog_title": "Example catalogue",
        "coverage_title": "Registry coverage and statuses",
        "all_examples": "All code examples",
        "repo_data": "Machine-readable data",
        "downloaded": "Download",
    },
}


def load_json(name):
    with open(DATA / name, encoding="utf-8") as f:
        return json.load(f)


def slug_id(entry_id: str) -> str:
    s = re.sub(r"[^A-Za-z0-9_.-]+", "-", entry_id)
    return s.strip("-") or "entry"


def md_code(code: str, lang: str) -> str:
    code = code.rstrip("\n")
    runs = re.findall(r"`+", code)
    fence = "`" * (max([3] + [len(r) + 1 for r in runs]))
    return f"{fence}{lang}\n{code}\n{fence}"


def safe_prose(text: str) -> str:
    """Escape angle brackets outside inline code spans to avoid raw HTML from API docs."""
    parts = str(text or "").split("`")
    for i in range(0, len(parts), 2):
        parts[i] = parts[i].replace("<", "&lt;").replace(">", "&gt;")
    return "`".join(parts)


def translate_comments(code: str, comments_ru: dict) -> str:
    if not comments_ru:
        return code
    norm = {k.strip(): v for k, v in comments_ru.items()}
    out = []
    for line in code.splitlines():
        st = line.strip()
        if st in norm:
            indent = line[: len(line) - len(line.lstrip())]
            out.append(indent + norm[st].strip())
        else:
            out.append(line)
    return "\n".join(out)


def status_codes(status: str, availability: str | None = None) -> str:
    if availability:
        return f"`{status}` · `{availability}`"
    return f"`{status}`"


def inline_example_link(example_id: str, page_rel: str) -> str:
    target = os.path.relpath("reference/examples.md", os.path.dirname(page_rel) or ".").replace(os.sep, "/")
    return target


def render_example(ex: dict, lang: str, heading_level: int = 3, anchor: str | None = None,
                   page_rel: str | None = None, catalog: bool = False) -> str:
    t = T[lang]
    ident = ex["id"]
    if anchor is None:
        anchor = ident if catalog else f"example-{ident}"
    out = [f'<a id="{anchor}"></a>', ""]
    heading = "#" * heading_level
    out.append(f"{heading} {t['example_heading']} `{ident}` — {safe_prose(ex['title'][lang])}")
    out.append("")
    ver_status = ex["verification"]["status"]
    runtime = "true" if ex["verification"].get("runtime_tested") else "false"
    out.append(f"**{t['file']}:** `{ex['path']}` · **{t['script_type']}:** `{ex['script_type']}` · **{t['status']}:** `{ver_status}` · `runtime_tested: {runtime}`")
    out.append("")
    out.append(f"**{t['what']}:** {safe_prose(ex['what'][lang])}")
    out.append("")
    out.append(f"**{t['reload']}:** {safe_prose(ex['reload'][lang])}")
    out.append("")
    code = ex["code"]
    if lang == "ru":
        code = translate_comments(code, ex.get("comments_ru", {}))
    out.append(md_code(code, ex.get("lang", "js")))
    out.append("")
    for extra in ex.get("extra_files", []):
        out.append(f"**{t['extra']}:** `{extra['path']}`")
        out.append("")
        ecode = extra.get("code", "")
        if lang == "ru":
            ecode = translate_comments(ecode, extra.get("comments_ru", {}))
        out.append(md_code(ecode, extra.get("lang", "js")))
        out.append("")
    out.append(f"**{t['expected']}:** {safe_prose(ex['expected'][lang])}")
    out.append("")
    if ex.get("notes", {}).get(lang):
        out.append(f"**{t['notes']}:** {safe_prose(ex['notes'][lang])}")
        out.append("")
    out.append(f"**{t['verify']}:** {safe_prose(ex['verification']['note'][lang])} — `{ver_status}`, `runtime_tested: {runtime}`.")
    out.append("")
    if page_rel and not catalog:
        out.append(f"[{t['catalog_link']}]({inline_example_link(ident, page_rel)}#{ident})")
        out.append("")
    return "\n".join(out)


def render_entries(entries: list[dict], lang: str, level: int = 3) -> str:
    t = T[lang]
    out = []
    for e in entries:
        anchor = "api-" + slug_id(e["id"])
        out.append(f'<a id="{anchor}"></a>')
        out.append("")
        out.append(f"{'#' * level} `{e['js_name']}`")
        out.append("")
        out.append(f"**{t['sig']}:** `{e['signature']}`")
        out.append("")
        out.append(f"**{t['kind']}:** `{e['kind']}` · **{t['status']}:** `{e['status']}` · **{t['availability']}:** `{e.get('availability', '')}`")
        out.append("")
        deps = e.get("dependencies") or []
        if deps:
            out.append(f"**{t['deps']}:** " + ", ".join(f"`{d}`" for d in deps))
            out.append("")
        out.append(f"**{t['why']}:** {safe_prose(e['why'][lang])}")
        out.append("")
        if e.get("where", {}).get(lang):
            out.append(f"**{t['where']}:** {safe_prose(e['where'][lang])}")
            out.append("")
        if e.get("how", {}).get(lang):
            out.append(f"**{t['how']}:** {safe_prose(e['how'][lang])}")
            out.append("")
        params = [p for p in e.get("params", []) if p.get("name") or p.get("type")]
        if params:
            plist = []
            for p in params:
                nm = p.get("name") or "?"
                tp = p.get("type") or ""
                desc = safe_prose(p.get(lang) or "")
                item = f"`{nm}`" + (f" — `{tp}`" if tp else "")
                if desc and desc not in (tp, "See signature", "Не используется") and desc != "Not used":
                    item += f" ({desc})"
                plist.append(item)
            out.append(f"**{t['params']}:** " + ", ".join(plist))
            out.append("")
        if e.get("result", {}).get(lang):
            out.append(f"**{t['result']}:** {safe_prose(e['result'][lang])}")
            out.append("")
        if e.get("limitations", {}).get(lang):
            out.append(f"**{t['limitations']}:** {safe_prose(e['limitations'][lang])}")
            out.append("")
        applies = e.get("extra", {}).get("applies_to")
        if applies:
            out.append(f"**{t['applies']}:** " + ", ".join(f"`{a}`" for a in applies))
            out.append("")
        src = e["source"]
        lines = f"{src['file']}#L{src['line']}" + (f"-L{src['line_end']}" if src.get("line_end") and src["line_end"] != src["line"] else "")
        url = src.get("url") or f"{UPSTREAM}/blob/{SHA}/{src['file']}#L{src['line']}"
        out.append(f"**{t['source']}:** [`{lines}`]({url}) · SHA `{SHORT_SHA}`")
        out.append("")
        exs = e.get("examples", [])
        if exs:
            links = ", ".join(f"[`{x}`](examples.md#{x})" for x in exs)
            out.append(f"**{t['examples']}:** {links}")
        else:
            out.append(f"**{t['examples']}:** {t['no_example']}")
        out.append("")
        out.append(f"**{t['status']}:** `{e['status']}` — {STATUS_NOTE[lang].get(e['status'], '')} · `runtime_tested: false`")
        out.append("")
        out.append(f"**{t['error_hint']}:** {t['error_hint_text']}")
        out.append("")
    return "\n".join(out)


REF_INTRO = {
    "reference/events-startup-server.md": {
        "ru": "События запуска, сервера, мира, сети, а также их объекты, методы и поля. Группы событий: `StartupEvents`, `ServerEvents`, `LevelEvents`, `NetworkEvents`.",
        "en": "Startup, server, world and network events with their objects, methods and fields. Event groups: `StartupEvents`, `ServerEvents`, `LevelEvents`, `NetworkEvents`.",
    },
    "reference/events-players.md": {
        "ru": "События игроков и сущностей (`PlayerEvents`, `EntityEvents`) и методы их объектов.",
        "en": "Player and entity events (`PlayerEvents`, `EntityEvents`) and their object methods.",
    },
    "reference/events-blocks-items.md": {
        "ru": "События блоков и предметов (`BlockEvents`, `ItemEvents`) и методы их объектов.",
        "en": "Block and item events (`BlockEvents`, `ItemEvents`) and their object methods.",
    },
    "reference/events-client.md": {
        "ru": "Клиентские события (`ClientEvents`, `KeyBindEvents`, `RecipeViewerEvents`), клавиши и просмотрщики рецептов.",
        "en": "Client events (`ClientEvents`, `KeyBindEvents`, `RecipeViewerEvents`), key binds and recipe viewers.",
    },
    "reference/globals-core.md": {
        "ru": "Глобальные привязки KubeJS и их методы/константы. Обычные ванильные методы классов Minecraft доступны через Java-интероп, но не дублируются здесь полностью.",
        "en": "KubeJS global bindings and their methods/constants. Regular vanilla methods on Minecraft classes are available through Java interop but are not exhaustively duplicated here.",
    },
    "reference/globals-game.md": {
        "ru": "Игровые глобальные объекты: Block, Item, Ingredient, NBT, Fluid, Text, Direction, AABB и другие.",
        "en": "Game global objects: Block, Item, Ingredient, NBT, Fluid, Text, Direction, AABB and others.",
    },
    "reference/builders-item-block.md": {
        "ru": "Билдеры предметов и блоков для `StartupEvents.registry('item' | 'block', ...)` и `event.create(id, type)`.",
        "en": "Item and block builders for `StartupEvents.registry('item' | 'block', ...)` and `event.create(id, type)`.",
    },
    "reference/builders-fluids-misc.md": {
        "ru": "Билдеры жидкостей, эффектов, зелий, частиц, вкладок, атрибутов, профессий, а также вспомогательные классы UI/генераторов.",
        "en": "Builders for fluids, effects, potions, particles, tabs, attributes, professions, plus helper classes for UI/generators.",
    },
    "reference/objects-entities-world.md": {
        "ru": "Методы KubeJS-расширений сущностей, игрока, мира, блоков мира, сервера и игровых правил. Метод указан один раз у класса-объявителя; список `Доступно у объектов` показывает, у каких типов он есть.",
        "en": "Methods of KubeJS extensions for entities, players, level, world blocks, server and game rules. Each method is listed once under its declaring class; `Available on objects` lists applicable types.",
    },
    "reference/objects-items.md": {
        "ru": "Методы предметов, стеков, ингредиентов, жидкостей, контейнеров, компонентов и рецептных объектов.",
        "en": "Methods of items, stacks, ingredients, fluids, containers, components and recipe objects.",
    },
    "reference/integrations.md": {
        "ru": "Интеграции с JEI/REI/EMI, Architectury, ExtendedCrafting, DankStorage, GameStages и локальным веб-сервером. Методы событий просмотрщиков одинаковы для JEI/REI/EMI.",
        "en": "Integrations with JEI/REI/EMI, Architectury, ExtendedCrafting, DankStorage, GameStages and the local web server. Recipe viewer event methods are identical across JEI/REI/EMI.",
    },
    "reference/addons.md": {
        "ru": "API Java-плагинов KubeJS (`KubeJSPlugin`): расширение движка аддонами. Это не пользовательский JS API; смешивать с примерами скриптов не нужно. Плагины подключаются через `kubejs.plugins.txt` и Java-код.",
        "en": "KubeJS Java plugin API (`KubeJSPlugin`): extending the engine from addons. This is not user JS API; it is separate from script examples. Plugins register through `kubejs.plugins.txt` and Java code.",
    },
}


def merge_unique(entries):
    seen = set()
    out = []
    for e in entries:
        if e["id"] in seen:
            continue
        seen.add(e["id"])
        out.append(e)
    return out


def render_reference_page(page_rel: str, entries: list[dict], lang: str) -> str:
    entries = merge_unique(entries)
    kinds = Counter(e["kind"] for e in entries)
    parts = []
    if page_rel == "reference/recipes.md":
        parts.append("# " + ("Рецепты: типы, методы, фильтры и схемы" if lang == "ru" else "Recipes: types, methods, filters and schemas"))
        parts.append("")
        parts.append("Справочник по рецептурной системе KubeJS 2101: `ServerEvents.recipes`, `ServerEvents.afterRecipes`, `KubeRecipe`, фильтры, действия с ингредиентами, типы из встроенных JSON-схем и компоненты схем." if lang == "ru" else "Reference for the KubeJS 2101 recipe system: `ServerEvents.recipes`, `ServerEvents.afterRecipes`, `KubeRecipe`, filters, ingredient actions, built-in JSON schema recipe types and schema components.")
    else:
        intro = REF_INTRO.get(page_rel, {}).get(lang, "")
        title_map = {
            "reference/events-startup-server.md": ("События: запуск, сервер, мир и сеть", "Events: startup, server, level and network"),
            "reference/events-players.md": ("События игроков и сущностей", "Player and entity events"),
            "reference/events-blocks-items.md": ("События блоков и предметов", "Block and item events"),
            "reference/events-client.md": ("Клиентские события, клавиши и просмотрщики рецептов", "Client events, key binds and recipe viewers"),
            "reference/globals-core.md": ("Глобальные объекты: ядро", "Global objects: core"),
            "reference/globals-game.md": ("Глобальные объекты: игровые", "Global objects: game"),
            "reference/builders-item-block.md": ("Билдеры предметов и блоков", "Item and block builders"),
            "reference/builders-fluids-misc.md": ("Билдеры жидкостей и прочих объектов", "Fluid and misc builders"),
            "reference/objects-entities-world.md": ("Объекты: сущности, игрок и мир", "Objects: entities, player and world"),
            "reference/objects-items.md": ("Объекты: предметы, жидкости и компоненты", "Objects: items, fluids and components"),
            "reference/integrations.md": ("Интеграции", "Integrations"),
            "reference/addons.md": ("Аддоны: Java-плагины KubeJS", "Addons: KubeJS Java plugins"),
            "reference/commands.md": ("Команды /kubejs", "/kubejs commands"),
            "reference/internal.md": ("Внутренние вызовы Java", "Internal Java calls"),
        }
        title = title_map.get(page_rel, (page_rel, page_rel))
        if isinstance(title, tuple):
            title = title[0] if lang == "ru" else title[1]
        parts.append(f"# {title}")
        if intro:
            parts.append("")
            parts.append(safe_prose(intro))
    parts.append("")
    if lang == "ru":
        parts.append(f"**Снимок исходников:** [`kube-mods/kubejs`]({UPSTREAM}/tree/{SHA}) · SHA `{SHA}` · KubeJS `{VERSIONS['kubejs']}` / Minecraft `{VERSIONS['minecraft']}` / NeoForge `{VERSIONS['neoforge']}`. Все примеры имеют статус `source-verified` и `runtime_tested: false`.")
    else:
        parts.append(f"**Source snapshot:** [`kube-mods/kubejs`]({UPSTREAM}/tree/{SHA}) · SHA `{SHA}` · KubeJS `{VERSIONS['kubejs']}` / Minecraft `{VERSIONS['minecraft']}` / NeoForge `{VERSIONS['neoforge']}`. All examples are `source-verified` with `runtime_tested: false`.")
    parts.append("")

    if page_rel == "reference/internal.md":
        internal = load_json("internal_calls.json")
        if lang == "ru":
            parts += [
                "Внутренние вызовы Java не являются публичным JS API. Для них намеренно не придумываются JS-примеры; таблица показывает реальное место использования и причину недоступности.",
                "",
                "## Карта внутренних вызовов",
                "",
                "| Метод | Что делает | Почему не JS API / где используется | Исходник |",
                "| --- | --- | --- | --- |",
            ]
        else:
            parts += [
                "Internal Java calls are not public JS API. Deliberately no JS example is invented for them; the table shows the real usage site and why they are unavailable.",
                "",
                "## Internal call map",
                "",
                "| Method | What it does | Why not JS API / where it is used | Source |",
                "| --- | --- | --- | --- |",
            ]
        for c in internal:
            s = c["source"]
            lines = f"{s['file']}#L{s['line']}-L{s['line_end']}"
            url = s.get("url") or f"{UPSTREAM}/blob/{SHA}/{s['file']}#L{s['line']}-L{s['line_end']}"
            parts.append(f"| `{c['method']}` | {safe_prose(c['purpose'][lang])} | {safe_prose(c['why_not_js'][lang])} | [`{lines}`]({url}) |")
        parts.append("")
        parts.append("## Индекс" if lang == "ru" else "## Index")
        parts.append("")
        parts.append(render_entries(entries, lang, level=2))
        return "\n".join(parts)

    # Special event pages: group by event group -> events -> members/properties
    if any(k in kinds for k in ("event_group", "event")):
        groups = [e for e in entries if e["kind"] == "event_group"]
        events = [e for e in entries if e["kind"] == "event"]
        members = [e for e in entries if e["kind"] in ("event_member", "event_property")]
        group_names = [g["js_name"] for g in groups]
        parts.append("## " + ("Группы и события" if lang == "ru" else "Groups and events"))
        parts.append("")
        rendered_groups = set()
        rendered_members = set()
        for ev in events:
            gname = ev["js_name"].split(".")[0]
            if gname not in rendered_groups:
                grp = next((g for g in groups if g["js_name"] == gname), None)
                if grp:
                    parts.append(render_entries([grp], lang, level=2))
                rendered_groups.add(gname)
            parts.append(render_entries([ev], lang, level=3))
            cls = ev.get("extra", {}).get("event_class")
            cm = [m for m in members if m.get("extra", {}).get("event_class") == cls and m["id"] not in rendered_members]
            if cm:
                parts.append(f"#### {('Методы и поля `' + str(cls) + '`') if lang == 'ru' else ('Methods and fields of `' + str(cls) + '`')}")
                parts.append("")
                parts.append(render_entries(cm, lang, level=5))
                rendered_members.update(m["id"] for m in cm)
        # groups without events
        for g in groups:
            if g["js_name"] not in rendered_groups:
                parts.append(render_entries([g], lang, level=2))
        # common KubeEvent methods and unassigned members
        rest = [m for m in members if m["id"] not in rendered_members]
        if rest:
            parts.append("## " + ("Общие методы и поля событий" if lang == "ru" else "Common event methods and fields"))
            parts.append("")
            parts.append(render_entries(rest, lang, level=3))
        return "\n".join(parts)

    if page_rel in ("reference/globals-core.md", "reference/globals-game.md"):
        bindings = [e for e in entries if e["kind"] == "global"]
        others = [e for e in entries if e["kind"] != "global"]
        rendered = set()
        parts.append("## " + ("Global bindings" if lang == "en" else "Глобальные привязки"))
        parts.append("")
        for b in sorted(bindings, key=lambda x: x["js_name"]):
            parts.append(render_entries([b], lang, level=3))
            children = [x for x in others if x.get("extra", {}).get("owner") == b["js_name"] or x["js_name"].startswith(b["js_name"] + ".")]
            children = merge_unique(children)
            if children:
                parts.append("#### " + (f"Методы и константы `{b['js_name']}`" if lang == "ru" else f"Methods and constants of `{b['js_name']}`"))
                parts.append("")
                parts.append(render_entries(children, lang, level=5))
                rendered.update(x["id"] for x in children)
        left = [x for x in others if x["id"] not in rendered]
        if left:
            parts.append("## " + ("Остальные элементы" if lang == "ru" else "Remaining entries"))
            parts.append("")
            by_owner = defaultdict(list)
            for x in left:
                by_owner[x.get("extra", {}).get("owner") or x["kind"]].append(x)
            for owner, xs in sorted(by_owner.items()):
                parts.append(f"### `{owner}`")
                parts.append("")
                parts.append(render_entries(xs, lang, level=4))
        return "\n".join(parts)

    if page_rel in ("reference/builders-item-block.md", "reference/builders-fluids-misc.md"):
        blocks = [e for e in entries if e["kind"] == "builder_type"]
        methods = [e for e in entries if e["kind"] in ("builder_method", "builder_helper_method")]
        props = [e for e in entries if e["kind"] in ("builder_helper_property",)]
        parts.append("## " + ("Типы билдеров" if lang == "ru" else "Builder types"))
        parts.append("")
        parts.append(render_entries(blocks, lang, level=3))
        parts.append("## " + ("Методы билдеров" if lang == "ru" else "Builder methods"))
        parts.append("")
        for cls, xs in sorted(defaultdict(list, {k: [y for y in methods if (y.get("extra", {}).get("declaring_class") or y.get("extra", {}).get("owner")) == k] for k in sorted({(y.get("extra", {}).get("declaring_class") or y.get("extra", {}).get("owner") or y["js_name"].split(".")[0]) for y in methods})}).items()):
            if not xs:
                continue
            parts.append(f"### `{cls}`")
            parts.append("")
            parts.append(render_entries(xs, lang, level=4))
        if props:
            parts.append("## " + ("Поля вспомогательных классов" if lang == "ru" else "Helper class fields"))
            parts.append("")
            bycls = defaultdict(list)
            for x in props:
                bycls[x.get("extra", {}).get("owner") or x["js_name"].split(".")[0]].append(x)
            for cls, xs in sorted(bycls.items()):
                parts.append(f"### `{cls}`")
                parts.append("")
                parts.append(render_entries(xs, lang, level=4))
        return "\n".join(parts)

    if page_rel in ("reference/objects-entities-world.md", "reference/objects-items.md"):
        bycls = defaultdict(list)
        for x in entries:
            cls = x.get("extra", {}).get("declaring_class") or x.get("extra", {}).get("owner") or x["js_name"].split(".")[0]
            bycls[cls].append(x)
        for cls, xs in sorted(bycls.items()):
            parts.append(f"## `{cls}`")
            parts.append("")
            parts.append(render_entries(xs, lang, level=3))
        return "\n".join(parts)

    if page_rel == "reference/commands.md":
        parts.append(render_entries(entries, lang, level=2))
        return "\n".join(parts)

    if page_rel == "reference/recipes.md":
        order = [
            ("recipe_type", "Типы рецептов (функции event.recipes)" if lang == "ru" else "Recipe types (event.recipes functions)"),
            ("recipe_method", "Методы KubeRecipe" if lang == "ru" else "KubeRecipe methods"),
            ("recipe_filter", "Фильтры рецептов" if lang == "ru" else "Recipe filters"),
            ("recipe_action", "Действия с ингредиентами" if lang == "ru" else "Ingredient actions"),
            ("recipe_schema_function", "Функции схем" if lang == "ru" else "Schema functions"),
            ("recipe_key_function", "Builder-функции ключей" if lang == "ru" else "Recipe key builder functions"),
            ("recipe_component", "Компоненты JSON-схем" if lang == "ru" else "JSON schema components"),
            ("recipe_postprocessor", "Постпроцессоры" if lang == "ru" else "Post-processors"),
        ]
        for kind, title in order:
            xs = [e for e in entries if e["kind"] == kind]
            if not xs:
                continue
            parts.append(f"## {title}")
            parts.append("")
            if kind in ("recipe_type",):
                byns = defaultdict(list)
                for x in xs:
                    byns[x.get("extra", {}).get("namespace", "other")].append(x)
                for ns, ys in sorted(byns.items()):
                    parts.append(f"### Namespace `{ns}`")
                    parts.append("")
                    parts.append(render_entries(ys, lang, level=4))
            else:
                parts.append(render_entries(xs, lang, level=3))
        return "\n".join(parts)

    if page_rel == "reference/integrations.md":
        its = [e for e in entries if e["kind"] == "integration"]
        ms = [e for e in entries if e["kind"] == "integration_method"]
        parts.append("## " + ("Интеграции" if lang == "ru" else "Integrations"))
        parts.append("")
        parts.append(render_entries(its, lang, level=3))
        bycls = defaultdict(list)
        for x in ms:
            bycls[x.get("extra", {}).get("owner") or x["js_name"].split(".")[0]].append(x)
        parts.append("## " + ("Методы событий просмотрщиков" if lang == "ru" else "Recipe viewer event methods"))
        parts.append("")
        for cls, xs in sorted(bycls.items()):
            parts.append(f"### `{cls}`")
            parts.append("")
            parts.append(render_entries(xs, lang, level=4))
        return "\n".join(parts)

    if page_rel == "reference/addons.md":
        parts.append(render_entries(entries, lang, level=2))
        return "\n".join(parts)

    # fallback
    bykind = defaultdict(list)
    for e in entries:
        bykind[e["kind"]].append(e)
    for kind, xs in bykind.items():
        parts.append(f"## {KIND_TITLES[lang].get(kind, kind)}")
        parts.append("")
        parts.append(render_entries(xs, lang, level=3))
    return "\n".join(parts)


def render_catalog(examples: list[dict], lang: str) -> str:
    t = T[lang]
    out = [f"# {t['catalog_title']}", ""]
    if lang == "ru":
        out += [
            f"Все {len(examples)} примеров кода в одном месте. Каждый пример встроен полностью, с пояснениями, путём, перезагрузкой и статусом проверки; якоря `#EX-...` используются в справочнике API.",
            "",
            "Статус `source-verified` означает проверку по исходникам KubeJS 2101 (и синтаксическую проверку JS через `node --check`), а `runtime_tested: false` — что пример не запускался в Minecraft 2101. Это важно различать.",
            "",
        ]
    else:
        out += [
            f"All {len(examples)} code examples in one place. Each example is embedded in full with explanations, file path, reload step and verification status; `#EX-...` anchors are used by the API reference.",
            "",
            "`source-verified` means checked against KubeJS 2101 source (and JS syntax checked with `node --check`), while `runtime_tested: false` means the example was not executed in Minecraft 2101. Keep that distinction in mind.",
            "",
        ]
    bycat = defaultdict(list)
    for ex in examples:
        bycat[ex["category"]].append(ex)
    for cat in sorted(bycat, key=lambda c: list(EXAMPLE_CATEGORY).index(c) if c in EXAMPLE_CATEGORY else 99):
        label = EXAMPLE_CATEGORY.get(cat, (cat, cat))[0 if lang == "ru" else 1]
        out.append(f"## {label}")
        out.append("")
        for ex in sorted(bycat[cat], key=lambda e: (e["id"], e["path"])):
            out.append(render_example(ex, lang, heading_level=3, anchor=ex["id"], catalog=True))
    return "\n".join(out)


def stats_sentence(lang: str, registry: list[dict], examples: list[dict]) -> str:
    status = Counter(e["status"] for e in registry)
    pub = status.get("confirmed", 0)
    with_ex = sum(1 for e in registry if e["status"] == "confirmed" and e["examples"])
    rt_false = sum(1 for e in examples if not e["verification"].get("runtime_tested"))
    if lang == "ru":
        return (f"В реестре {len(registry)} элементов: `confirmed` — {pub} (из них с примером — {with_ex}), "
                f"`ambiguous` — {status.get('ambiguous', 0)}, `unavailable` — {status.get('unavailable', 0)}, "
                f"`addon_api`/`addon_schema` — {status.get('addon_api', 0)}/{status.get('addon_schema', 0)}, "
                f"`not_script_api`/`internal` — {status.get('not_script_api', 0)}/{status.get('internal', 0)}. "
                f"Примеров: {len(examples)}; у всех `runtime_tested: false` ({rt_false}/{len(examples)}).")
    return (f"Registry: {len(registry)} entries — `confirmed`: {pub} (with example: {with_ex}), "
            f"`ambiguous`: {status.get('ambiguous', 0)}, `unavailable`: {status.get('unavailable', 0)}, "
            f"`addon_api`/`addon_schema`: {status.get('addon_api', 0)}/{status.get('addon_schema', 0)}, "
            f"`not_script_api`/`internal`: {status.get('not_script_api', 0)}/{status.get('internal', 0)}. "
            f"Examples: {len(examples)}; all `runtime_tested: false` ({rt_false}/{len(examples)}).")


def render_coverage(registry: list[dict], examples: list[dict], pages: dict[str, str], lang: str) -> str:
    status = Counter(e["status"] for e in registry)
    kinds = Counter(e["kind"] for e in registry)
    confirmed = [e for e in registry if e["status"] == "confirmed"]
    with_ex = [e for e in confirmed if e["examples"]]
    no_ex = [e for e in confirmed if not e["examples"]]
    out = [f"# {T[lang]['coverage_title']}", ""]
    out.append(stats_sentence(lang, registry, examples))
    out.append("")
    out.append(T[lang]["version_line"])
    out.append("")
    if lang == "ru":
        out.append("## Что входит в реестр")
        out.append("")
        out.append("Реестр собирается из закреплённого снимка исходников KubeJS 2101: события и их объекты, глобальные привязки, билдеры, методы KubeJS-расширений объектов Minecraft, рецептные функции/фильтры/схемы, команды, интеграции и отдельная карта внутренних Java-вызовов. Публичные методы обычных ванильных классов Minecraft доступны через Java-интероп, но их полный перечень не дублируется: он относится к Minecraft/NeoForge, а не к KubeJS API.")
        out.append("")
    else:
        out.append("## Scope")
        out.append("")
        out.append("The registry is built from the pinned KubeJS 2101 source snapshot: events and their objects, global bindings, builders, KubeJS extension methods on Minecraft objects, recipe functions/filters/schemas, commands, integrations and a separate internal Java call map. Regular public vanilla Minecraft class methods are reachable via Java interop but are not exhaustively duplicated: they belong to Minecraft/NeoForge, not KubeJS API.")
        out.append("")
    out.append("## " + ("Статусы" if lang == "ru" else "Statuses"))
    out.append("")
    out.append("| Status | " + ("Количество" if lang == "ru" else "Count") + " | " + ("Значение" if lang == "ru" else "Meaning") + " |")
    out.append("| --- | ---: | --- |")
    for st in ["confirmed", "ambiguous", "unavailable", "addon_schema", "addon_api", "not_script_api", "internal"]:
        out.append(f"| `{st}` | {status.get(st, 0)} | {STATUS_NOTE[lang].get(st, '')} |")
    out.append("")
    out.append("## " + ("Виды элементов" if lang == "ru" else "Entry kinds"))
    out.append("")
    out.append("| Kind | " + ("Количество" if lang == "ru" else "Count") + " |")
    out.append("| --- | ---: |")
    for k, v in kinds.most_common():
        out.append(f"| `{k}` | {v} |")
    out.append("")
    out.append("## " + ("Покрытие примерами" if lang == "ru" else "Example coverage"))
    out.append("")
    if lang == "ru":
        out.append(f"- `confirmed` элементов: {len(confirmed)}; с привязанным примером: {len(with_ex)}; без примера: {len(no_ex)}.")
        out.append(f"- Всего примеров: {len(examples)}; все помечены `source-verified` и `runtime_tested: false`.")
        out.append("- Покрытие страницами RU/EN: у каждого элемента реестра есть страница на обоих языках; проверяется скриптом `scripts/check_docs.py`.")
    else:
        out.append(f"- `confirmed` entries: {len(confirmed)}; with an attached example: {len(with_ex)}; without example: {len(no_ex)}.")
        out.append(f"- Total examples: {len(examples)}; all marked `source-verified` and `runtime_tested: false`.")
        out.append("- RU/EN page coverage: every registry entry has a page in both languages; verified by `scripts/check_docs.py`.")
    if no_ex:
        out.append("")
        out.append(("Непокрытые элементы: " if lang == "ru" else "Uncovered entries: ") + ", ".join(f"`{e['js_name']}`" for e in no_ex[:50]))
    out.append("")
    return "\n".join(out)


def render_reference_index(registry, examples, pages, lang: str) -> str:
    t = T[lang]
    out = [f"# {('Полный справочник' if lang == 'ru' else 'Complete reference')}", ""]
    if lang == "ru":
        out += [
            "Справочник сгенерирован из `data/registry.json` и `data/examples.json` по закреплённому снимку исходников.",
            "",
            "- Каждый элемент содержит сигнатуру, контекст, описание, ограничения, ссылку на исходник с SHA и строками, а также ссылку на пример из каталога.",
            "- Статусы: `confirmed` — подтверждён по исходникам; `ambiguous` — публичный Java-элемент с неподтверждённым/техническим JS-доступом; `addon_schema`/`addon_api` — только JSON-схемы/Java-плагины; `unavailable` — не работает в 2101; `not_script_api` — встроенный сервис; `internal` — внутренние механизмы.",
            "- Примеры: `source-verified` и `runtime_tested: false`; `node --check` подтверждает только синтаксис JS, а не исполнение в KubeJS/Minecraft.",
            "- Охват: события, глобальные объекты, билдеры, KubeJS-расширения объектов Minecraft, рецептурная система, команды, интеграции, хуки Java-плагинов и отдельная карта внутренних вызовов. Обычные ванильные методы классов Minecraft не перечисляются полистно.",
            "",
            "## Разделы справочника",
            "",
            "- [Каталог примеров](examples.md)",
            "- [Покрытие реестра и статусы](coverage.md)",
            "- [События: запуск/сервер/мир/сеть](events-startup-server.md)",
            "- [События игроков и сущностей](events-players.md)",
            "- [События блоков и предметов](events-blocks-items.md)",
            "- [Клиентские события, клавиши и просмотрщики](events-client.md)",
            "- [Глобальные объекты: ядро](globals-core.md)",
            "- [Глобальные объекты: игровые](globals-game.md)",
            "- [Билдеры предметов и блоков](builders-item-block.md)",
            "- [Билдеры жидкостей и прочих объектов](builders-fluids-misc.md)",
            "- [Объекты: сущности, игрок, мир](objects-entities-world.md)",
            "- [Объекты: предметы, жидкости, компоненты](objects-items.md)",
            "- [Рецепты](recipes.md)",
            "- [Команды](/kubejs)",  # will be replaced below
            "- [Интеграции](integrations.md)",
            "- [Аддоны (Java-плагины)](addons.md)",
            "- [Внутренние вызовы Java](internal.md)",
            "",
            "## Машиночитаемые данные",
            "",
            f'- <a href="{BASE_PATH}api/registry.json">registry.json</a> — единый реестр API',
            f'- <a href="{BASE_PATH}api/internal_calls.json">internal_calls.json</a> — карта внутренних вызовов',
            f'- <a href="{BASE_PATH}api/examples.json">examples.json</a> — единый источник примеров',
        ]
    else:
        out += [
            "This reference is generated from `data/registry.json` and `data/examples.json` for the pinned source snapshot.",
            "",
            "- Every entry contains a signature, context, description, limitations, a source link with SHA and line numbers, and links to examples from the catalogue.",
            "- Statuses: `confirmed` — verified against source; `ambiguous` — public Java member with unverified/technical JS access; `addon_schema`/`addon_api` — JSON schemas/Java plugins only; `unavailable` — broken/unsupported in 2101; `not_script_api` — built-in service; `internal` — internal mechanism.",
            "- Examples: `source-verified` and `runtime_tested: false`; `node --check` only checks JS syntax, not execution in KubeJS/Minecraft.",
            "- Scope: events, global objects, builders, KubeJS extensions on Minecraft objects, recipe system, commands, integrations, Java plugin hooks and a separate internal call map. Regular vanilla methods on Minecraft classes are not listed exhaustively.",
            "",
            "## Reference sections",
            "",
            "- [Example catalogue](examples.md)",
            "- [Registry coverage and statuses](coverage.md)",
            "- [Events: startup/server/level/network](events-startup-server.md)",
            "- [Player and entity events](events-players.md)",
            "- [Block and item events](events-blocks-items.md)",
            "- [Client events, key binds and viewers](events-client.md)",
            "- [Global objects: core](globals-core.md)",
            "- [Global objects: game](globals-game.md)",
            "- [Item and block builders](builders-item-block.md)",
            "- [Fluid and misc builders](builders-fluids-misc.md)",
            "- [Objects: entities, player, level](objects-entities-world.md)",
            "- [Objects: items, fluids, components](objects-items.md)",
            "- [Recipes](recipes.md)",
            "- [Commands](commands.md)",
            "- [Integrations](integrations.md)",
            "- [Addons (Java plugins)](addons.md)",
            "- [Internal Java calls](internal.md)",
            "",
            "## Machine-readable data",
            "",
            f'- <a href="{BASE_PATH}api/registry.json">registry.json</a> — unified API registry',
            f'- <a href="{BASE_PATH}api/internal_calls.json">internal_calls.json</a> — internal call map',
            f'- <a href="{BASE_PATH}api/examples.json">examples.json</a> — single source of examples',
        ]
    out = [x.replace("[Команды](/kubejs)", "[Команды](commands.md)").replace("[Commands](/kubejs)", "[Commands](commands.md)") for x in out]
    return "\n".join(out) + "\n"


DIRECTIVE = re.compile(r"^\s*\{\{\s*(example|examples|stats)(?::\s*([^}]+?))?\s*\}\}\s*$")


def process_content(text: str, page_rel: str, lang: str, ex_by_id: dict, registry, examples) -> str:
    out_lines = []
    for line in text.splitlines():
        m = DIRECTIVE.match(line)
        if not m:
            out_lines.append(line)
            continue
        cmd, arg = m.group(1), (m.group(2) or "").strip()
        if cmd == "stats":
            out_lines.append(stats_sentence(lang, registry, examples))
        elif cmd == "example":
            if arg not in ex_by_id:
                raise SystemExit(f"Unknown example {arg} in {page_rel}")
            out_lines.append(render_example(ex_by_id[arg], lang, heading_level=3, page_rel=page_rel))
        elif cmd == "examples":
            for eid in [x.strip() for x in arg.split(",") if x.strip()]:
                if eid not in ex_by_id:
                    raise SystemExit(f"Unknown example {eid} in {page_rel}")
                out_lines.append(render_example(ex_by_id[eid], lang, heading_level=3, page_rel=page_rel))
    return "\n".join(out_lines).rstrip() + "\n"


def generate():
    registry = load_json("registry.json")
    examples = load_json("examples.json")
    ex_by_id = {e["id"]: e for e in examples}
    if DOCS.exists():
        shutil.rmtree(DOCS)
    for lang in ("ru", "en"):
        out_root = DOCS / lang
        out_root.mkdir(parents=True, exist_ok=True)
        # Handwritten content pages
        content_lang = CONTENT / lang
        if not content_lang.exists():
            raise SystemExit(f"Missing content directory: {content_lang}")
        for src in sorted(content_lang.rglob("*.md")):
            rel = src.relative_to(content_lang).as_posix()
            text = src.read_text(encoding="utf-8")
            processed = process_content(text, rel, lang, ex_by_id, registry, examples)
            dst = out_root / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text(processed, encoding="utf-8")
        # Generated reference pages from registry
        pages = defaultdict(list)
        for e in registry:
            page_rel = e.get("pages", {}).get(lang)
            if not page_rel:
                raise SystemExit(f"Registry entry {e['id']} has no {lang} page")
            pages[page_rel].append(e)
        generated_pages = set(pages) | {
            "reference/index.md",
            "reference/examples.md",
            "reference/coverage.md",
        }
        for page_rel, entries in pages.items():
            dst = out_root / page_rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text(render_reference_page(page_rel, entries, lang), encoding="utf-8")
        (out_root / "reference/index.md").write_text(render_reference_index(registry, examples, pages, lang), encoding="utf-8")
        (out_root / "reference/examples.md").write_text(render_catalog(examples, lang), encoding="utf-8")
        (out_root / "reference/coverage.md").write_text(render_coverage(registry, examples, pages, lang), encoding="utf-8")
        print(f"[generate_docs] {lang}: {len(list(out_root.rglob('*.md')))} pages, {len(examples)} examples, {len(registry)} registry entries")
    return {"registry": len(registry), "examples": len(examples)}


if __name__ == "__main__":
    generate()
