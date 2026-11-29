#!/usr/bin/env python3
"""Turn every BENTO IDE example id in the worksheets into a link that opens it directly.

Some examples are kept out of the Example Explorer grid on purpose, so searching for
them finds nothing, but https://ide.bentoedge.com/?example=<id> always opens them.

Usage: python3 tools/link_examples.py IDS_FILE
       IDS_FILE: one example id per line (the ids the live IDE can open)
Rewrites `id` as [`id`](https://ide.bentoedge.com/?example=id) in sessions/*/README.md
and tracks/README_th.md, outside code blocks and existing links. Safe to rerun.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://ide.bentoedge.com/?example="


def main():
    ids = {ln.strip() for ln in open(sys.argv[1], encoding="utf-8") if ln.strip()}
    tick = re.compile(r"(?<!\[)`([a-z][a-z0-9-]+)`(?!\]\()")
    files = sorted(ROOT.glob("sessions/*/README.md")) + [ROOT / "tracks" / "README_th.md"]
    total = 0
    for f in files:
        out, in_code, n = [], False, 0
        for ln in f.read_text(encoding="utf-8").splitlines(keepends=True):
            if ln.lstrip().startswith("```"):
                in_code = not in_code
            if not in_code and not ln.lstrip().startswith("<"):
                def link(m):
                    nonlocal n
                    if m.group(1) not in ids:
                        return m.group(0)
                    n += 1
                    return f"[`{m.group(1)}`]({BASE}{m.group(1)})"
                ln = tick.sub(link, ln)
            out.append(ln)
        if n:
            f.write_text("".join(out), encoding="utf-8")
            print(f"{n:>4} {f.relative_to(ROOT)}")
        total += n
    print("linked", total)


if __name__ == "__main__":
    main()
