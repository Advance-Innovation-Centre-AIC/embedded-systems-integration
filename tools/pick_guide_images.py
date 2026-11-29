#!/usr/bin/env python3
"""Copy figures from the BENTO Scene Training Guide into the decks, with credit.

Usage: BENTO_GUIDE_IMG=<guide img folder> python3 tools/pick_guide_images.py FILE [FILE...]
       FILE is a name inside that folder, e.g. fnd_pubsub_th.svg or bs_window.jpg

SVG files are copied as they are; JPG/PNG become WebP (cwebp, quality 82).
Each new file gets a row in slides/img/guide/CREDITS.tsv. Safe to rerun.
"""
import os
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "slides" / "img" / "guide"
CREDITS = OUT / "CREDITS.tsv"
SOURCE = "BENTO Scene Training Guide (ฉบับภาษาไทย)"


def main():
    src_dir = os.environ.get("BENTO_GUIDE_IMG")
    if not src_dir or not pathlib.Path(src_dir).is_dir():
        sys.exit("set BENTO_GUIDE_IMG to the guide's img folder")
    OUT.mkdir(parents=True, exist_ok=True)
    known = set()
    if CREDITS.exists():
        known = {ln.split("\t")[0] for ln in CREDITS.read_text(encoding="utf-8").splitlines()[1:]}
    rows = []
    for name in sys.argv[1:]:
        src = pathlib.Path(src_dir) / name
        if not src.is_file():
            print("missing", name)
            continue
        if src.suffix.lower() == ".svg":
            dest = OUT / src.name
            if not dest.exists():
                shutil.copyfile(src, dest)
        else:
            dest = OUT / (src.stem + ".webp")
            if not dest.exists():
                subprocess.run([shutil.which("cwebp") or "cwebp", "-quiet", "-q", "82", str(src), "-o", str(dest)], check=True)
        if dest.name not in known:
            rows.append(f"{dest.name}\t{SOURCE}\t{name}")
            known.add(dest.name)
        print("ok", dest.relative_to(ROOT))
    if rows:
        new = not CREDITS.exists()
        with CREDITS.open("a", encoding="utf-8") as f:
            if new:
                f.write("file\tsource\toriginal\n")
            f.write("\n".join(rows) + "\n")


if __name__ == "__main__":
    main()
