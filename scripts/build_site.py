#!/usr/bin/env python3
"""Generate docs and build both language sites into site/ru and site/en."""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import generate_docs  # noqa: E402

SITE = ROOT / "site"
REDIRECT = """<!doctype html>
<html lang="ru">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>KubeJS 2101 — Документация</title>
  <meta http-equiv="refresh" content="0; url=ru/">
  <link rel="canonical" href="ru/">
  <script>location.replace('ru/' + location.search + location.hash);</script>
</head>
<body>
  <p><a href="ru/">Русская документация</a> · <a href="en/">English documentation</a></p>
</body>
</html>
"""


def run(cmd, **kwargs):
    print("+", " ".join(str(x) for x in cmd), flush=True)
    subprocess.run(cmd, cwd=str(ROOT), check=True, **kwargs)


def build():
    if SITE.exists():
        shutil.rmtree(SITE)
    generate_docs.generate()
    run([sys.executable, "-m", "mkdocs", "build", "-f", "mkdocs.ru.yml"])
    run([sys.executable, "-m", "mkdocs", "build", "-f", "mkdocs.en.yml"])
    (SITE / "index.html").write_text(REDIRECT, encoding="utf-8")
    (SITE / ".nojekyll").write_text("", encoding="utf-8")
    api = SITE / "api"
    api.mkdir(parents=True, exist_ok=True)
    for name in ("registry.json", "internal_calls.json", "examples.json"):
        shutil.copyfile(ROOT / "data" / name, api / name)
    print("Built site:", SITE)


if __name__ == "__main__":
    build()
