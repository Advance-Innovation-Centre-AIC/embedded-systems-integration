#!/usr/bin/env python3
"""Gate for the session decks and public pages.

Usage: python3 tools/check_decks.py [NN ...]   (default: all slides/esi-sNN.md)

Per deck it counts local images that exist, animated elements and the Marp
transition, and lists broken image paths. Across public files it looks for text
that must not be published. Exit code 1 when any deck misses the bar or any
public file has a hit.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MIN_IMAGES = 12
IMG_RE = re.compile(r'(?:<img[^>]+src="|!\[[^\]]*\]\()([^")\s]+)')
DEAD_ANIM_RE = re.compile(r"<(?:rect|circle|line|ellipse|polygon|polyline)\b[^>]*>\s*<animate")
ANIM_RE = re.compile(r'class="[^"]*\banim\b|<animate|<animateMotion|\.gif"')
LEAKS = [
    (re.compile(r"ide\.tesaiot\.dev|/simulator/", re.I), "internal IDE link"),
    (re.compile(r"\bSimulator\b"), "say BENTO Emulator (IDE) or ตัวจำลองอุปกรณ์ (Scene)"),
    (re.compile(r"สำหรับโค้ช|COACH_PLAYBOOK|ก่อนสอน|ยังไม่ทดสอบบนบอร์ด|rc\.\d+"), "instructor-only text"),
    (re.compile(r"\b66\d{6}\b"), "student id"),
    (re.compile(r"2/25\d\d|ภาคเรียน|กลางภาค|ปลายภาค|วันพุธ|13:00–16:00|นิสิต|Short Course"), "course is general: no semester, schedule or university-only words"),
    (re.compile(r"BentoClaw|Claude|ChatGPT|Anthropic", re.I), "banned name"),
]


def deck(nn):
    md = ROOT / "slides" / f"esi-s{nn}.md"
    text = md.read_text(encoding="utf-8")
    imgs = [m.group(1) for m in IMG_RE.finditer(text)]
    local = [i for i in imgs if not i.startswith("http")]
    broken = [i for i in local if not (md.parent / i).is_file()]
    ok_imgs = len(set(local) - set(broken))
    anim = len(ANIM_RE.findall(text))
    trans = bool(re.search(r"^transition:\s*\S+", text, re.M))
    dead = len(DEAD_ANIM_RE.findall(text))  # Marp self-closes these tags, so a nested <animate> never runs
    html = md.with_suffix(".html")
    # Esc opens the slide overview only in decks built by marp-cli 4.2 or later
    overview = html.is_file() and "bespoke-marp-overview" in html.read_text(encoding="utf-8")
    videos = len(re.findall(r"youtube\.com/embed/", text))  # "ดูเพิ่ม" slides: at least 2 short videos
    passed = ok_imgs >= MIN_IMAGES and anim >= 1 and trans and not broken and not dead and overview and videos >= 2
    print(f"s{nn} images={ok_imgs:>3} anim={anim:>2} transition={'yes' if trans else 'no '} overview={'yes' if overview else 'no '} videos={videos} broken={len(broken)} {'PASS' if passed else 'FAIL'}")
    if dead:
        print(f"     {dead} <animate> inside rect/circle/line: wrap the shape in <g> and animate the <g>")
    for b in broken:
        print("     broken:", b)
    return passed


def leaks():
    files = [p for p in ROOT.rglob("*") if p.suffix in {".md", ".html", ".py", ".js"}
             and ".git" not in p.parts and "node_modules" not in p.parts and p.parent.name != "tools"
             and p.name not in {"PRODUCT.md", "DESIGN.md"} and ".impeccable" not in p.parts]
    hits = 0
    for p in files:
        t = p.read_text(encoding="utf-8", errors="ignore")
        for rx, why in LEAKS:
            for m in rx.finditer(t):
                hits += 1
                line = t.count("\n", 0, m.start()) + 1
                print(f"LEAK {why}: {p.relative_to(ROOT)}:{line}: {m.group(0)}")
    return hits == 0


def main():
    nns = sys.argv[1:] or sorted(p.stem[-2:] for p in (ROOT / "slides").glob("esi-s*.md"))
    ok = all([deck(n) for n in nns])
    ok = leaks() and ok
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
