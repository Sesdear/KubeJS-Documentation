#!/usr/bin/env python3
"""Serve site/ under http://127.0.0.1:8000/KubeJS-Documentation/ for local checks."""
from __future__ import annotations

import argparse
import http.server
import os
import socketserver
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
PREFIX = "/KubeJS-Documentation"


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(SITE), **kwargs)

    def translate_path(self, path):
        split = urlsplit(path)
        path = unquote(split.path)
        if path == PREFIX:
            path = PREFIX + "/"
        if path.startswith(PREFIX + "/"):
            path = path[len(PREFIX):]
        else:
            # Anything outside the configured base path is not part of the site.
            return str(SITE / "__not_found__")
        parts = []
        for part in path.split("/"):
            if part in ("", ".", ".."):
                continue
            parts.append(part)
        result = SITE.joinpath(*parts)
        if path.endswith("/"):
            result = result / "index.html"
        return str(result)

    def log_message(self, fmt, *args):
        if args and str(args[1] if len(args) > 1 else "").startswith(("4", "5")):
            super().log_message(fmt, *args)


class Server(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8000)
    args = ap.parse_args()
    if not (SITE / "index.html").exists():
        raise SystemExit("site/ is missing; run python3 scripts/build_site.py first")
    with Server(("127.0.0.1", args.port), Handler) as httpd:
        print(f"Serving {SITE} at http://127.0.0.1:{args.port}{PREFIX}/", flush=True)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
