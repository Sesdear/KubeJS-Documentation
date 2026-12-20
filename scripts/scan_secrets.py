#!/usr/bin/env python3
"""Local-only secret and artifact composition scanner for this repository.

Never sends findings anywhere, never reads paths outside the repository (or an explicit
--path target), and never prints raw secret values: only file path, line and kind.
"""
from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
BASE = "/KubeJS-Documentation/"

PRIVATE_KEY = re.compile(r"-----BEGIN (?:RSA |EC |DSA |OPENSSH |PGP )?PRIVATE KEY-----")
TOKEN_PATTERNS = [
    ("github_token", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})\b")),
    ("aws_access_key", re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b")),
    ("slack_token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b")),
    ("openai_style_key", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b")),
    ("discord_webhook", re.compile(r"https://discord(?:app)?\.com/api/webhooks/\d+/[A-Za-z0-9_-]{20,}")),
    ("google_api_key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("jwt_token", re.compile(r"\beyJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b")),
    ("private_key_block", PRIVATE_KEY),
]
GENERIC_SECRET = re.compile(
    r"(?i)\b(?:api[_-]?key|client[_-]?secret|secret[_-]?key|password|passwd|access[_-]?token|auth[_-]?token)\b"
    r"\s*[:=]\s*['\"]([A-Za-z0-9_\-./+]{12,})['\"]"
)

TEXT_EXTENSIONS = {
    ".md", ".txt", ".json", ".yml", ".yaml", ".py", ".js", ".mjs", ".cjs", ".ts", ".html", ".htm",
    ".css", ".xml", ".toml", ".ini", ".cfg", ".conf", ".sh", ".env", "", ".gz", ".map",
}
SENSITIVE_NAMES = {".env", ".env.local", "id_rsa", "id_ed25519", "id_dsa", "credentials", "credentials.json",
                   ".npmrc", ".pypirc", "htpasswd", "known_hosts"}
SENSITIVE_EXTENSIONS = {".pem", ".key", ".p12", ".pfx", ".jks", ".keystore"}
ALLOWED_SITE_EXTENSIONS = {".html", ".css", ".js", ".json", ".xml", ".gz", ".png", ".jpg", ".jpeg", ".svg",
                           ".ico", ".woff", ".woff2", ".ttf", ".eot", ".txt", ".map", ".gif", ".webp", ""}
ALLOWED_SITE_TOP = {"index.html", ".nojekyll", "api", "ru", "en"}
REQUIRED_SITE_FILES = [
    "index.html", ".nojekyll", "api/registry.json", "api/internal_calls.json", "api/examples.json",
    "ru/index.html", "en/index.html", "ru/search/search_index.json", "en/search/search_index.json",
]
LEAK_MARKERS = ["/tmp/opencode", "/home/sergey", "kubejs-2101/src", "kubejs-2101/build.gradle", "BEGIN PRIVATE KEY"]


def is_text_file(path: Path) -> bool:
    if path.suffix.lower() in SENSITIVE_EXTENSIONS:
        return True
    if path.suffix.lower() not in TEXT_EXTENSIONS and path.suffix.lower() != "":
        return False
    try:
        if path.stat().st_size > 20 * 1024 * 1024:
            return False
        with open(path, "rb") as f:
            chunk = f.read(4096)
        return b"\x00" not in chunk
    except OSError:
        return False


def scan_file(path: Path, display: str):
    findings = []
    name = path.name
    if name in SENSITIVE_NAMES or path.suffix.lower() in SENSITIVE_EXTENSIONS:
        findings.append((display, 0, "sensitive_file_name"))
    if not is_text_file(path):
        return findings
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return findings
    for lineno, line in enumerate(text.splitlines(), 1):
        for kind, rx in TOKEN_PATTERNS:
            if rx.search(line):
                findings.append((display, lineno, kind))
                break
        else:
            if GENERIC_SECRET.search(line):
                # ignore obvious documentation placeholders
                if not re.search(r"(?i)(example|placeholder|your[_ -]?token|changeme|xxxx|<.*>)", line):
                    findings.append((display, lineno, "generic_secret_assignment"))
    return findings


def iter_repo_files():
    skip_dirs = {".git", "node_modules", "__pycache__", ".mypy_cache", ".pytest_cache", ".venv", "venv"}
    for base, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in skip_dirs and not d.startswith(".idea")]
        for f in files:
            p = Path(base) / f
            if p.is_symlink():
                continue
            yield p


def check_artifact():
    findings = []
    if not SITE.exists():
        return [("site", 0, "missing_site_dir")]
    for rel in REQUIRED_SITE_FILES:
        if not (SITE / rel).exists():
            findings.append((f"site/{rel}", 0, "missing_required_artifact_file"))
    top = {p.name for p in SITE.iterdir()}
    extra_top = top - ALLOWED_SITE_TOP
    for name in sorted(extra_top):
        findings.append((f"site/{name}", 0, "unexpected_top_level_artifact_entry"))
    total_size = 0
    count = 0
    for base, dirs, files in os.walk(SITE, followlinks=False):
        bpath = Path(base)
        for d in dirs:
            dp = bpath / d
            if dp.is_symlink():
                findings.append((f"site/{dp.relative_to(SITE)}", 0, "symlink_in_artifact"))
            if d in (".git", ".svn", ".hg"):
                findings.append((f"site/{dp.relative_to(SITE)}", 0, "vcs_dir_in_artifact"))
        for f in files:
            p = bpath / f
            rel = p.relative_to(SITE)
            if p.is_symlink():
                findings.append((f"site/{rel}", 0, "symlink_in_artifact"))
                continue
            count += 1
            try:
                total_size += p.stat().st_size
            except OSError:
                pass
            if len(rel.parts) == 1 and rel.name not in {"index.html", ".nojekyll", "404.html", "sitemap.xml", "sitemap.xml.gz"}:
                if rel.name not in ALLOWED_SITE_TOP:
                    findings.append((f"site/{rel}", 0, "unexpected_root_file"))
            if p.suffix.lower() not in ALLOWED_SITE_EXTENSIONS:
                findings.append((f"site/{rel}", 0, "unexpected_artifact_extension"))
            # scan artifact contents too
            for display, line, kind in scan_file(p, f"site/{rel}"):
                findings.append((display, line, kind))
    # scan artifact for local paths / upstream checkout traces
    for base, dirs, files in os.walk(SITE):
        for f in files:
            p = Path(base) / f
            if not is_text_file(p):
                continue
            try:
                text = p.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            for marker in LEAK_MARKERS:
                if marker in text:
                    findings.append((f"site/{p.relative_to(SITE)}", 0, f"leak_marker:{marker}"))
    print(f"Artifact check: {count} files, {total_size / (1024*1024):.2f} MiB in site/")
    return findings


def main():
    ap = argparse.ArgumentParser(description="Local secret and artifact scanner (never prints secret values).")
    ap.add_argument("--path", help="Scan only this file/directory (test mode; no artifact check).")
    ap.add_argument("--no-artifact", action="store_true", help="Skip site/ artifact composition check.")
    args = ap.parse_args()
    findings = []
    if args.path:
        target = Path(args.path).resolve()
        if target.is_file():
            findings.extend(scan_file(target, str(target)))
        elif target.is_dir():
            for base, dirs, files in os.walk(target):
                for f in files:
                    p = Path(base) / f
                    if p.is_symlink():
                        continue
                    findings.extend(scan_file(p, str(p.relative_to(target))))
        else:
            print("Scan target does not exist", file=sys.stderr)
            sys.exit(2)
    else:
        scanned = 0
        for p in iter_repo_files():
            scanned += 1
            findings.extend(scan_file(p, str(p.relative_to(ROOT))))
        print(f"Repository files scanned: {scanned}")
        if not args.no_artifact:
            findings.extend(check_artifact())
    if findings:
        print(f"SECRET/ARTIFACT CHECK FAILED: {len(findings)} finding(s). Publication must be stopped.")
        for path, line, kind in findings[:100]:
            loc = f"{path}:{line}" if line else path
            print(f" - {loc} | type={kind} | value=***masked***")
        if len(findings) > 100:
            print(f" ... and {len(findings) - 100} more")
        sys.exit(1)
    print("Secret and artifact checks passed (no values printed; local-only scan).")


if __name__ == "__main__":
    main()
