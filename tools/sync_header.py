#!/usr/bin/env python3
"""Copy the front-matter directives and the <style> block of slides/_header.md into every deck.

Usage: python3 tools/sync_header.py [NN ...]   (default: every deck)
Keeps each deck's own title line. Safe to rerun.
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
HEADER = (ROOT / "slides" / "_header.md").read_text(encoding="utf-8")
STYLE = re.search(r"<style>.*?</style>", HEADER, re.S).group(0)
FRONT = re.search(r"^---\n(.*?)\n---", HEADER, re.S).group(1)

import sys
ONLY = set(sys.argv[1:])
for deck in sorted((ROOT / "slides").glob("esi-s*.md")):
    if ONLY and deck.stem[-2:] not in ONLY:
        continue
    text = deck.read_text(encoding="utf-8")
    title = re.search(r"^title:.*$", text, re.M).group(0)
    front = re.sub(r"^title:.*$", title.replace("\\", "\\\\"), FRONT, flags=re.M)
    text = re.sub(r"^---\n.*?\n---", lambda _: f"---\n{front}\n---", text, count=1, flags=re.S)
    text = re.sub(r"<style>.*?</style>", lambda _: STYLE, text, count=1, flags=re.S)
    deck.write_text(encoding="utf-8", data=text)
    print("synced", deck.name)
