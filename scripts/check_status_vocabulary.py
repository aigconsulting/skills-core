#!/usr/bin/env python3
"""Segnala nei repo le sigle di stato obsolete rispetto a status-vocabulary.json.

Uso: check_status_vocabulary.py <cartella> [--strict]
Modalità report (default): exit 0. Con --strict: exit 1 se trova sigle obsolete
non coperte da eccezioni. Non modifica alcun file.

Eccezioni: file `.status-vocabulary-ignore.json` nella radice del repo scansionato:
  {"exceptions": [{"token": "NON_VERIFICATO", "path": "core/*.json", "reason": "..."}]}
`token` è facoltativo (omesso = qualsiasi sigla obsoleta), `path` è un glob relativo
alla radice, `reason` è obbligatorio. Le eccezioni che non corrispondono a nulla
vengono segnalate come inutilizzate (e fanno fallire --strict).
"""
import fnmatch, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git", "node_modules"}
SKIP_FILES = {"status-vocabulary.md", "status-vocabulary.json", ".status-vocabulary-ignore.json"}
EXTS = {".md", ".json", ".py", ".js", ".yml", ".yaml"}
IGNORE_FILE = ".status-vocabulary-ignore.json"


def load_legacy():
    return json.loads((ROOT / "status-vocabulary.json").read_text(encoding="utf-8"))["legacy"]


def load_exceptions(folder):
    """Restituisce (eccezioni, errori di formato)."""
    path = pathlib.Path(folder) / IGNORE_FILE
    if not path.is_file():
        return [], []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        return [], [f"{IGNORE_FILE}: JSON non valido ({e})"]
    errs, exc = [], data.get("exceptions") if isinstance(data, dict) else None
    if not isinstance(exc, list):
        return [], [f"{IGNORE_FILE}: atteso {{\"exceptions\": [...]}}"]
    for i, e in enumerate(exc):
        if not isinstance(e, dict) or not e.get("path") or not str(e.get("reason", "")).strip():
            errs.append(f"{IGNORE_FILE}: eccezione #{i + 1} richiede 'path' e 'reason' non vuoto")
    return ([] if errs else exc), errs


def scan(folder, legacy):
    """Restituisce {token: {percorso_relativo: occorrenze}}."""
    pattern = re.compile(r"\b(" + "|".join(sorted(map(re.escape, legacy), key=len, reverse=True)) + r")\b")
    hits = {}
    base = pathlib.Path(folder)
    for p in base.rglob("*"):
        if not p.is_file() or p.suffix not in EXTS or p.name in SKIP_FILES:
            continue
        if SKIP_DIRS & set(p.relative_to(base).parts):
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for m in pattern.finditer(text):
            rel = p.relative_to(base).as_posix()
            hits.setdefault(m.group(1), {}).setdefault(rel, 0)
            hits[m.group(1)][rel] += 1
    return hits


def apply_exceptions(hits, exceptions):
    """Separa le occorrenze coperte da eccezione. Restituisce (residue, escluse, inutilizzate)."""
    used = [False] * len(exceptions)
    remaining, excluded = {}, 0
    for token, files in hits.items():
        for rel, n in files.items():
            covered = False
            for i, e in enumerate(exceptions):
                if e.get("token") in (None, token) and fnmatch.fnmatch(rel, e["path"]):
                    used[i] = covered = True
            if covered:
                excluded += n
            else:
                remaining.setdefault(token, {})[rel] = n
    unused = [e for e, u in zip(exceptions, used) if not u]
    return remaining, excluded, unused


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    strict = "--strict" in argv
    if len(args) != 1:
        print("Uso: check_status_vocabulary.py <cartella> [--strict]"); return 2
    legacy = load_legacy()
    exceptions, fmt_errs = load_exceptions(args[0])
    remaining, excluded, unused = apply_exceptions(scan(args[0], legacy), exceptions)
    total = 0
    for token in sorted(remaining):
        n = sum(remaining[token].values()); total += n
        print(f"{token} -> {legacy[token]['to']} [{legacy[token]['kind']}]: {n} occorrenze in {len(remaining[token])} file")
    for e in fmt_errs:
        print("ERRORE", e)
    for e in unused:
        print(f"ECCEZIONE INUTILIZZATA: {e.get('token', '*')} in {e['path']} ({e['reason']})")
    print(f"{total} occorrenze di sigle obsolete, {excluded} coperte da eccezioni dichiarate")
    bad = total or fmt_errs or unused
    return 1 if (strict and bad) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
