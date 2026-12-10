#!/usr/bin/env python3
"""Segnala nei repo le sigle di stato obsolete rispetto a status-vocabulary.json.

Uso: check_status_vocabulary.py <cartella> [--strict]
Modalità report (default): exit 0. Con --strict: exit 1 se trova sigle obsolete.
Non modifica alcun file.
"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git", "node_modules"}
SKIP_FILES = {"status-vocabulary.md", "status-vocabulary.json"}
EXTS = {".md", ".json", ".py", ".js", ".yml", ".yaml"}


def load_legacy():
    return json.loads((ROOT / "status-vocabulary.json").read_text(encoding="utf-8"))["legacy"]


def scan(folder, legacy):
    pattern = re.compile(r"\b(" + "|".join(sorted(map(re.escape, legacy), key=len, reverse=True)) + r")\b")
    hits = {}
    for p in pathlib.Path(folder).rglob("*"):
        if not p.is_file() or p.suffix not in EXTS or p.name in SKIP_FILES:
            continue
        if SKIP_DIRS & set(p.parts):
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for m in pattern.finditer(text):
            hits.setdefault(m.group(1), {}).setdefault(str(p.relative_to(folder)), 0)
            hits[m.group(1)][str(p.relative_to(folder))] += 1
    return hits


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    strict = "--strict" in argv
    if len(args) != 1:
        print("Uso: check_status_vocabulary.py <cartella> [--strict]"); return 2
    legacy = load_legacy()
    hits = scan(args[0], legacy)
    total = 0
    for token in sorted(hits):
        n = sum(hits[token].values()); total += n
        print(f"{token} -> {legacy[token]['to']} [{legacy[token]['kind']}]: {n} occorrenze in {len(hits[token])} file")
    print(f"{total} occorrenze di sigle obsolete")
    return 1 if (strict and total) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
