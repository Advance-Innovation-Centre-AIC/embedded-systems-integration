#!/usr/bin/env python3
"""Download the real screen image of every BENTO IDE example the course cites.

Usage: python3 tools/fetch_example_shots.py            (all ids cited in sessions/ and slides/)
       python3 tools/fetch_example_shots.py ID [ID...]  (only these ids)

Images land in slides/img/ex/<id>.webp (converted with cwebp, quality 82). Files that already exist are kept, so the
script is safe to rerun. Ids with no image on the IDE server are listed at the end.
"""
import pathlib
import re
import shutil
import subprocess
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "slides" / "img" / "ex"
HOST = "https://ide.bentoedge.com"
SOURCES = (
    HOST + "/firmware_examples_and_help_update/code_examples/screenshots/{id}.png",
    HOST + "/assets/flow-shots/{id}.png",
)
ID_RE = re.compile(r"`([a-z][a-z0-9]*(?:-[a-z0-9]+){1,})`")
NOT_IDS = {"bento-esi", "v-ok", "sha256sums", "ret-07", "eva-07"}


def cited_ids():
    ids = set()
    for f in list(ROOT.glob("sessions/*/README.md")) + list(ROOT.glob("slides/esi-s*.md")):
        for m in ID_RE.finditer(f.read_text(encoding="utf-8")):
            i = m.group(1)
            if i not in NOT_IDS and not i.startswith(("bento-esi", "eva-", "ret-")):
                ids.add(i)
    return sorted(ids)


def fetch(i):
    dest = OUT / f"{i}.webp"
    if dest.exists():
        return "kept"
    for src in SOURCES:
        try:
            with urllib.request.urlopen(src.format(id=i), timeout=20) as r:
                data = r.read()
            if data[:8] == b"\x89PNG\r\n\x1a\n":
                tmp = OUT / f"{i}.png"
                tmp.write_bytes(data)
                subprocess.run([shutil.which("cwebp") or "cwebp", "-quiet", "-q", "82", str(tmp), "-o", str(dest)], check=True)
                tmp.unlink()
                return "new"
        except Exception:
            continue
    return "none"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    ids = sys.argv[1:] or cited_ids()
    result = {i: fetch(i) for i in ids}
    for kind in ("new", "kept"):
        print(kind, sum(v == kind for v in result.values()))
    missing = [i for i, v in result.items() if v == "none"]
    print("no image on server:", len(missing))
    for i in missing:
        print("  ", i)


if __name__ == "__main__":
    main()
