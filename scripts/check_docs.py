#!/usr/bin/env python3
"""Validate data, RU/EN parity, coverage, links, search, language switcher and site output."""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.parse
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DOCS = ROOT / "docs"
SITE = ROOT / "site"
SHA = "ba1f722587e57ba08f922dfe9ca119b9345beaa9"
BASE = "/KubeJS-Documentation/"
UPSTREAM_CHECKOUT = Path("/tmp/opencode/kubejs-2101")

errors: list[str] = []


def err(msg: str):
    errors.append(msg)


def load_json(path: Path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def slug_id(entry_id: str) -> str:
    s = re.sub(r"[^A-Za-z0-9_.-]+", "-", entry_id)
    return s.strip("-") or "entry"


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.hrefs: list[str] = []
        self.ids: set[str] = set()
        self.lang_links: dict[str, str] = {}

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if "id" in d:
            self.ids.add(d["id"])
        if tag == "a" and "name" in d:
            self.ids.add(d["name"])
        if tag == "a" and "href" in d:
            self.hrefs.append(d["href"])
            if d.get("data-lang"):
                self.lang_links[d["data-lang"]] = d["href"]


def check_data(registry, examples, internal):
    ex_ids = {e["id"] for e in examples}
    if len(ex_ids) != len(examples):
        err("duplicate example ids")
    # examples
    for ex in examples:
        eid = ex.get("id", "?")
        for field in ("title", "what", "reload", "expected", "notes", "verification"):
            if field not in ex:
                err(f"{eid}: missing {field}")
        for field in ("title", "what", "reload", "expected", "notes"):
            for lang in ("ru", "en"):
                if not (ex.get(field, {}).get(lang) or "").strip():
                    err(f"{eid}: empty {field}.{lang}")
        ver = ex.get("verification", {})
        if ver.get("status") != "source-verified":
            err(f"{eid}: verification.status must be source-verified, got {ver.get('status')!r}")
        if ver.get("runtime_tested") is not False:
            err(f"{eid}: runtime_tested must be false")
        for lang in ("ru", "en"):
            if not (ver.get("note", {}).get(lang) or "").strip():
                err(f"{eid}: empty verification.note.{lang}")
        if not ex.get("path"):
            err(f"{eid}: empty path")
        if ex.get("script_type") not in ("startup", "server", "client", "command"):
            err(f"{eid}: unexpected script_type {ex.get('script_type')!r}")
        script_type = ex.get("script_type")
        if script_type != "command":
            p = ex.get("path", "")
            if not p.startswith("kubejs/"):
                err(f"{eid}: script path must start with kubejs/: {p}")
            expected_dir = {"startup": "startup_scripts", "server": "server_scripts", "client": "client_scripts"}[script_type]
            if expected_dir not in p and not (ex.get("category") == "server" and "recipe_schema" in p):
                err(f"{eid}: path {p} does not look like {expected_dir}")
        blocks = [(ex.get("path", ""), ex.get("lang", "js"), ex.get("code", ""), ex.get("comments_ru", {}))]
        for f in ex.get("extra_files", []):
            if not f.get("path", "").startswith("kubejs/"):
                err(f"{eid}: extra file path must start with kubejs/: {f.get('path')}")
            blocks.append((f.get("path", ""), f.get("lang", "js"), f.get("code", ""), f.get("comments_ru", {})))
        with tempfile.TemporaryDirectory() as td:
            for path, lang, code, comments_ru in blocks:
                if not code.strip():
                    err(f"{eid}: empty code for {path}")
                # every leading comment must have an RU translation
                for line in code.splitlines():
                    st = line.strip()
                    if st.startswith("//") and st not in {k.strip(): v for k, v in comments_ru.items()}:
                        err(f"{eid}: untranslated comment in {path}: {st[:80]}")
                if lang == "js":
                    fn = Path(td) / "check.js"
                    fn.write_text(code, encoding="utf-8")
                    try:
                        p = subprocess.run(["node", "--check", str(fn)], capture_output=True, text=True)
                        if p.returncode != 0:
                            err(f"{eid}: node --check failed for {path}: {p.stderr.strip()[:300]}")
                    except FileNotFoundError:
                        err("node is required for JS syntax checks")
                elif lang == "json":
                    try:
                        json.loads(code)
                    except Exception as ex:
                        err(f"{eid}: invalid JSON in {path}: {ex}")
    # registry
    if not registry:
        err("registry.json is empty")
    for e in registry:
        eid = e.get("id", "?")
        for field in ("id", "js_name", "kind", "signature", "context", "source", "pages", "summary", "why", "where", "how", "result", "verification", "status", "availability"):
            if field not in e:
                err(f"registry {eid}: missing field {field}")
        src = e.get("source", {})
        if src.get("sha") != SHA:
            err(f"registry {eid}: wrong source sha {src.get('sha')!r}")
        if not src.get("url", "").startswith(f"https://github.com/kube-mods/kubejs/blob/{SHA}/"):
            err(f"registry {eid}: source url must contain pinned SHA")
        if not (src.get("file", "").startswith("src/main/java/") or src.get("file", "").startswith("src/main/resources/")):
            err(f"registry {eid}: unexpected source file {src.get('file')!r}")
        if not isinstance(src.get("line"), int) or src["line"] < 1:
            err(f"registry {eid}: bad source line")
        if src.get("line_end", 0) < src.get("line", 0):
            err(f"registry {eid}: line_end < line")
        for lang in ("ru", "en"):
            page = e.get("pages", {}).get(lang)
            if not page or not (DOCS / lang / page).exists():
                err(f"registry {eid}: missing {lang} page {page!r}")
            for fld in ("summary", "why", "result"):
                if not (e.get(fld, {}).get(lang) or "").strip():
                    err(f"registry {eid}: empty {fld}.{lang}")
        if not isinstance(e.get("dependencies"), list) or not e["dependencies"]:
            err(f"registry {eid}: dependencies must be a non-empty list")
        non_js_statuses = {"ambiguous", "unavailable", "addon_api", "internal", "not_script_api"}
        if e["status"] in non_js_statuses and e.get("examples"):
            err(f"registry {eid}: non-JS/unavailable entry must not have JS examples")
        if e["status"] == "confirmed":
            if not e.get("examples"):
                err(f"registry {eid}: confirmed entry has no example")
            for x in e.get("examples", []):
                if x not in ex_ids:
                    err(f"registry {eid}: unknown example {x}")
        for x in e.get("examples", []):
            if x not in ex_ids:
                err(f"registry {eid}: unknown example {x}")
        if e["status"] == "confirmed" and e["kind"] in ("event_member", "object_method", "global_method", "builder_method", "recipe_method"):
            if "() ->" not in e["signature"] and "(" not in e["signature"]:
                err(f"registry {eid}: malformed method signature {e['signature']!r}")
        # optional local upstream range validation
        if UPSTREAM_CHECKOUT.exists():
            f = UPSTREAM_CHECKOUT / src.get("file", "")
            if not f.exists():
                err(f"registry {eid}: upstream file missing: {src.get('file')}")
            else:
                lines = len(f.read_text(encoding="utf-8", errors="replace").splitlines())
                if src.get("line_end", 0) > lines:
                    err(f"registry {eid}: line_end {src.get('line_end')} > file lines {lines}")
        # residual Cyrillic in English-facing signature/params
        if re.search(r"[А-Яа-я]", e.get("signature", "")):
            err(f"registry {eid}: Cyrillic in signature: {e['signature'][:80]}")
        for p in e.get("params", []):
            if re.search(r"[А-Яа-я]", p.get("type", "") or "") or re.search(r"[А-Яа-я]", p.get("en", "") or ""):
                err(f"registry {eid}: Cyrillic in English param metadata")
    # internal calls
    for c in internal:
        for f in ("id", "method", "source", "purpose", "why_not_js", "public_js_api"):
            if f not in c:
                err(f"internal call {c.get('id')}: missing {f}")
        if c.get("public_js_api") is not False:
            err(f"internal call {c.get('id')}: public_js_api must be false")
        if not isinstance(c.get("dependencies"), list) or not c["dependencies"]:
            err(f"internal call {c.get('id')}: dependencies must be a non-empty list")
        src = c.get("source", {})
        if src.get("sha") != SHA or not src.get("url", "").startswith(f"https://github.com/kube-mods/kubejs/blob/{SHA}/"):
            err(f"internal call {c.get('id')}: source must contain pinned SHA")
        for lang in ("ru", "en"):
            if not (c.get("purpose", {}).get(lang) or "").strip() or not (c.get("why_not_js", {}).get(lang) or "").strip():
                err(f"internal call {c.get('id')}: empty {lang} purpose/why")
        if UPSTREAM_CHECKOUT.exists():
            f = UPSTREAM_CHECKOUT / src.get("file", "")
            if not f.exists():
                err(f"internal call {c.get('id')}: upstream file missing: {src.get('file')}")
            else:
                lines = len(f.read_text(encoding="utf-8", errors="replace").splitlines())
                if src.get("line", 0) < 1 or src.get("line_end", 0) > lines or src.get("line", 0) > src.get("line_end", 0):
                    err(f"internal call {c.get('id')}: source range {src.get('line')}-{src.get('line_end')} outside 1..{lines}")


def check_docs_pairs_and_content(registry, examples):
    ru_files = {p.relative_to(DOCS / "ru").as_posix() for p in (DOCS / "ru").rglob("*.md")}
    en_files = {p.relative_to(DOCS / "en").as_posix() for p in (DOCS / "en").rglob("*.md")}
    if ru_files != en_files:
        err(f"RU/EN page sets differ: ru-only={sorted(ru_files-en_files)[:10]} en-only={sorted(en_files-ru_files)[:10]}")
    # required pages
    for p in ("index.md", "tasks/remove-recipe.md", "getting-started/installation.md", "reference/index.md",
              "reference/examples.md", "reference/coverage.md", "reference/addons.md", "reference/internal.md"):
        for lang in ("ru", "en"):
            if not (DOCS / lang / p).exists():
                err(f"missing required page {lang}/{p}")
    # no local paths / forbidden publication hints
    forbidden = ["/tmp/opencode", "/home/sergey", "kubejs-2101/src", "kubejs-2101/build", "Recoil", "recoil"]
    for lang in ("ru", "en"):
        for f in (DOCS / lang).rglob("*.md"):
            t = f.read_text(encoding="utf-8")
            for bad in forbidden:
                if bad in t:
                    err(f"{lang}/{f.relative_to(DOCS/lang)}: forbidden text {bad!r}")
    # reference anchors and status parity
    for e in registry:
        anchor = f'<a id="api-{slug_id(e["id"])}"></a>'
        for lang in ("ru", "en"):
            t = (DOCS / lang / e["pages"][lang]).read_text(encoding="utf-8")
            if anchor not in t:
                err(f"{lang} page {e['pages'][lang]} missing anchor for {e['id']}")
            if f"`{e['status']}`" not in t:
                err(f"{lang} page {e['pages'][lang]} missing status {e['status']} for {e['id']}")
    # catalog: anchors, full code, status literal in both languages
    for lang in ("ru", "en"):
        cat = (DOCS / lang / "reference/examples.md").read_text(encoding="utf-8")
        for ex in examples:
            if f'<a id="{ex["id"]}"></a>' not in cat:
                err(f"{lang} catalog missing anchor {ex['id']}")
            for line in ex["code"].splitlines():
                st = line.strip()
                if not st or st.startswith("//"):
                    continue
                if lang == "ru":
                    # RU may translate comments only; code lines are identical
                    pass
                if line not in cat:
                    err(f"{lang} catalog missing code line of {ex['id']}: {st[:60]}")
                    break
            if "`source-verified`" not in cat or "`runtime_tested: false`" not in cat:
                err(f"{lang} catalog missing status labels")
    # docs links to example anchors exist
    for e in registry:
        for exid in e.get("examples", []):
            if f'<a id="{exid}"></a>' not in (DOCS / "ru" / "reference/examples.md").read_text(encoding="utf-8"):
                err(f"registry {e['id']}: example anchor {exid} missing in catalog")
                break


def check_site(registry, examples):
    if not (SITE / "index.html").exists():
        err("site/index.html missing (run build_site.py)")
        return
    if (SITE / "index.html").read_text(encoding="utf-8").find("ru/") < 0:
        err("site/index.html does not redirect to ru/")
    for name in ("registry.json", "internal_calls.json", "examples.json"):
        p = SITE / "api" / name
        if not p.exists():
            err(f"site/api/{name} missing")
        else:
            try:
                load_json(p)
            except Exception as ex:
                err(f"site/api/{name}: invalid JSON {ex}")
    html_files = [p for p in SITE.rglob("*.html") if "assets" not in p.parts]
    pages: dict[Path, PageParser] = {}
    for p in html_files:
        parser = PageParser()
        try:
            parser.feed(p.read_text(encoding="utf-8", errors="replace"))
        except Exception as ex:
            err(f"HTML parse error {p}: {ex}")
        pages[p] = parser
    # language switcher on every content page
    for p, parser in pages.items():
        rel = p.relative_to(SITE)
        if len(rel.parts) < 2 or rel.parts[0] not in ("ru", "en"):
            continue
        if len(rel.parts) > 1 and rel.parts[1] == "404.html":
            continue
        lang = rel.parts[0]
        other = "en" if lang == "ru" else "ru"
        page_url = "/".join(rel.parts[1:])
        page_url = re.sub(r"index\.html$", "", page_url)
        expected = {lang: f"{BASE}{lang}/{page_url}", other: f"{BASE}{other}/{page_url}"}
        for l, href in expected.items():
            if parser.lang_links.get(l) != href:
                err(f"{p.relative_to(SITE)}: language link {l} is {parser.lang_links.get(l)!r}, expected {href!r}")
    # internal links
    def resolve(target: Path, href: str) -> tuple[Path | None, str]:
        href = href.strip()
        if not href or href.startswith(("#", "http://", "https://", "mailto:", "javascript:", "data:")):
            return target, href[1:] if href.startswith("#") else ""
        parsed = urllib.parse.urlsplit(href)
        path = urllib.parse.unquote(parsed.path)
        frag = urllib.parse.unquote(parsed.fragment)
        if path.startswith("/"):
            if not path.startswith(BASE):
                return None, frag
            rel = path[len(BASE):]
            cand = SITE / rel
        else:
            cand = (target.parent / path).resolve()
            try:
                cand.relative_to(SITE.resolve())
            except ValueError:
                return None, frag
        candidates = []
        if path.endswith("/") or cand.is_dir():
            candidates.append(cand / "index.html")
        else:
            candidates.append(cand)
            if not cand.suffix:
                candidates.append(cand / "index.html")
        for c in candidates:
            if c.exists() and c.is_file():
                return c, frag
        return None, frag

    for p, parser in pages.items():
        if p.parts[-2] == "assets" if len(p.parts) > 1 else False:
            continue
        for href in parser.hrefs:
            target, frag = resolve(p, href)
            if target is None:
                # allow external-looking unknown only if starts with protocol (already skipped)
                if not href.startswith(("#", "http://", "https://", "mailto:", "javascript:", "data:")):
                    err(f"broken link in {p.relative_to(SITE)}: {href}")
                continue
            if frag:
                if target.suffix == ".html":
                    tp = pages.get(target)
                    if tp is None:
                        parser2 = PageParser()
                        parser2.feed(target.read_text(encoding="utf-8", errors="replace"))
                        tp = parser2
                    if frag not in tp.ids:
                        # Material TOC/generated ids may be URL-encoded differently; check decoded/encoded variants
                        opts = {urllib.parse.quote(frag), urllib.parse.unquote(frag), frag.replace(" ", "-")}
                        if not (opts & tp.ids):
                            err(f"broken anchor in {p.relative_to(SITE)}: {href}")
    # search indexes
    for lang in ("ru", "en"):
        sp = SITE / lang / "search" / "search_index.json"
        if not sp.exists():
            err(f"missing search index {sp.relative_to(SITE)}")
            continue
        try:
            idx = load_json(sp)
        except Exception as ex:
            err(f"search index {lang}: invalid JSON {ex}")
            continue
        if not idx.get("docs"):
            err(f"search index {lang}: no docs")
        locations = [d.get("location", "") for d in idx.get("docs", [])]
        if not any("tasks/remove-recipe" in loc for loc in locations):
            err(f"search index {lang}: example task page missing")
        if any(loc.startswith("/") for loc in locations):
            err(f"search index {lang}: absolute location may break subpath: {next(l for l in locations if l.startswith('/'))}")
    # pages that refer to upstream URL as site base (must use docs repo base)
    for p in html_files:
        t = p.read_text(encoding="utf-8", errors="replace")
        if "recoil" in t.lower():
            err(f"site page {p.relative_to(SITE)} mentions recoil")
        if "/tmp/opencode" in t or "/home/sergey" in t:
            err(f"site page {p.relative_to(SITE)} leaks local path")


def check_workflows():
    wf = ROOT / ".github" / "workflows"
    if not wf.exists():
        return
    for f in wf.glob("*.yml"):
        t = f.read_text(encoding="utf-8")
        if "pull_request_target" in t:
            err(f"{f.name}: pull_request_target is forbidden")
        if re.search(r"\bsecrets\.[A-Za-z_]", t):
            err(f"{f.name}: workflow must not reference secrets")
        if re.search(r"\bPAT\b|PERSONAL_ACCESS_TOKEN|GH_TOKEN", t):
            err(f"{f.name}: workflow must not rely on PAT tokens")
    ci = wf / "ci.yml"
    if not ci.exists():
        err("missing .github/workflows/ci.yml")
    else:
        t = ci.read_text(encoding="utf-8")
        if "pull_request:" not in t:
            err("ci.yml must run on pull_request")
        if "contents: read" not in t:
            err("ci.yml must set permissions: contents: read")
        for bad in ("deploy-pages", "upload-pages-artifact", "pages: write", "id-token: write", "environment:"):
            if bad in t:
                err(f"ci.yml must not contain deploy/permission item: {bad}")
        for need in ("build_site.py", "check_docs.py", "scan_secrets.py", "requirements.txt"):
            if need not in t:
                err(f"ci.yml must run/reference {need}")
    pages = wf / "pages.yml"
    if not pages.exists():
        err("missing .github/workflows/pages.yml")
    else:
        t = pages.read_text(encoding="utf-8")
        if "branches:" not in t or "main" not in t or "workflow_dispatch" not in t:
            err("pages.yml must publish only from main or manual workflow_dispatch")
        if "pull_request:" in t:
            err("pages.yml must not run on pull_request")
        if "github-pages" not in t or "environment:" not in t:
            err("pages.yml must set environment: github-pages")
        if "pages: write" not in t or "id-token: write" not in t:
            err("pages.yml deploy job must request pages: write and id-token: write")
        if "actions/upload-pages-artifact" not in t or "path: site" not in t:
            err("pages.yml must upload only site/ via actions/upload-pages-artifact")
        if "actions/deploy-pages" not in t:
            err("pages.yml must deploy with actions/deploy-pages")
        if "build_site.py" not in t or "check_docs.py" not in t or "scan_secrets.py" not in t:
            err("pages.yml must run build and checks before deploy")
        # deploy permissions must not be top-level
        top = t.split("jobs:", 1)[0]
        if "pages: write" in top or "id-token: write" in top:
            err("pages.yml: pages/id-token permissions must be scoped to the deploy job, not top-level")
        # ensure only deploy job has pages write
        jobs = t.split("jobs:", 1)[1]
        if jobs.count("pages: write") != 1 or jobs.count("id-token: write") != 1:
            err("pages.yml: pages/id-token permissions must appear exactly once (deploy job)")


def main():
    registry = load_json(DATA / "registry.json")
    examples = load_json(DATA / "examples.json")
    internal = load_json(DATA / "internal_calls.json")
    check_data(registry, examples, internal)
    check_docs_pairs_and_content(registry, examples)
    check_site(registry, examples)
    check_workflows()
    status = Counter(e["status"] for e in registry)
    kinds = Counter(e["kind"] for e in registry)
    confirmed = [e for e in registry if e["status"] == "confirmed"]
    with_ex = [e for e in confirmed if e["examples"]]
    print(f"Registry entries: {len(registry)} | statuses: {dict(status)}")
    print(f"Kinds: {dict(kinds)}")
    print(f"Confirmed with examples: {len(with_ex)}/{len(confirmed)}; examples: {len(examples)} (all source-verified, runtime_tested false); internal calls: {len(internal)}")
    print(f"Docs pages: RU={len(list((DOCS/'ru').rglob('*.md')))}, EN={len(list((DOCS/'en').rglob('*.md')))}")
    if errors:
        print(f"FAILED: {len(errors)} issue(s)")
        for e in errors[:200]:
            print(" -", e)
        sys.exit(1)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
