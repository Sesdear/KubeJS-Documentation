# KubeJS 2101 Documentation (RU/EN)

Bilingual static documentation for KubeJS **2101.7.2** (Minecraft **1.21.1**, NeoForge **21.1.199**), pinned to upstream commit `ba1f722587e57ba08f922dfe9ca119b9345beaa9`.

## Local build and checks

```bash
python3 -m pip install -r requirements.txt
python3 scripts/build_site.py        # generate docs/ru + docs/en and build site/ru + site/en
python3 scripts/check_docs.py        # data, RU/EN parity, coverage, examples, links, search, workflows
python3 scripts/scan_secrets.py      # local-only masked secret scan + artifact composition check
python3 scripts/serve_site.py        # http://127.0.0.1:8000/KubeJS-Documentation/
```

Node.js 22+ is required for `node --check` of JS examples (performed by `check_docs.py`).

## Layout

- `data/registry.json` — unified API registry (JS name, kind, signature, context, source with SHA/lines, examples, status).
- `data/internal_calls.json` — separate internal Java call map (not JS API).
- `data/examples.json` — single source of example code, RU/EN descriptions and translated comments.
- `content/{ru,en}/` — handwritten bilingual pages; `{{ example:EX-... }}` directives embed examples.
- `scripts/generate_docs.py` — generates `docs/{ru,en}` (including reference pages and example catalogue).
- `scripts/build_site.py` — builds MkDocs Material sites into `site/ru` and `site/en`, adds root `site/index.html` redirect to `ru/` and copies API JSON files to `site/api/`.
- `mkdocs.ru.yml`, `mkdocs.en.yml`, `overrides/partials/alternate.html` — Material config and same-article language switcher.
- `.github/workflows/ci.yml` — PR/push build and checks only (`contents: read`, no deploy, no secrets).
- `.github/workflows/pages.yml` — manual or trusted `main` deployment via official Pages actions; `pages: write` and `id-token: write` only on the `deploy` job; artifact is `site/`.

All examples are `source-verified` (`runtime_tested: false`): they were checked against the pinned KubeJS 2101 source and JS syntax (`node --check`), but not executed in Minecraft. A Node.js syntax check is not equivalent to running inside KubeJS.

Production URL: `https://sesdear.github.io/KubeJS-Documentation/` (default `/ru/`, `/en/`). Publishing requires GitHub repository Settings → Pages → Source → **GitHub Actions**. The first public deployment must be explicitly confirmed; no PAT is used.
