#!/usr/bin/env python3
"""Draw the concept-clip subtopic for every learner of one session, the same way every time.

Usage: python3 -I tools/draw_clips.py ROSTER NN [--seed SEED] [--check]
       ROSTER  private text file, one learner code per line (blank lines and lines
               starting with # are skipped). Keep it outside this public repo.
               clips/roster*.txt is gitignored in case one lands here by mistake.
       NN      session number of a session whose clip type is A in
               tools/data/clip_topics.json
       --seed  default "ESI-sNN", for example ESI-s04
       --check print only how many learners each subtopic gets

How the draw works:
  1. Each code gets the score sha256("<seed>\\n<code>"), written in hex.
  2. Codes are sorted by that score. The order of lines in ROSTER does not matter.
  3. The first code gets subtopic 1, the second subtopic 2, and so on round the list,
     so group sizes differ by at most one (13 learners and 4 subtopics give 4, 3, 3, 3).
The seed and the subtopics are public, so anyone holding the posted list of codes can
rerun the draw and get the same table.
"""
import argparse
import collections
import hashlib
import json
import pathlib
import sys

TOPICS = pathlib.Path(__file__).resolve().parent / "data" / "clip_topics.json"


def read_roster(path):
    codes = [ln.strip() for ln in pathlib.Path(path).read_text(encoding="utf-8").splitlines()]
    codes = [c for c in codes if c and not c.startswith("#")]
    dup = sorted(c for c, n in collections.Counter(codes).items() if n > 1)
    if dup:
        sys.exit(f"roster has duplicate codes: {', '.join(dup)}")
    if not codes:
        sys.exit("roster is empty")
    return codes


def session_topics(nn):
    data = json.loads(TOPICS.read_text(encoding="utf-8"))
    if nn not in data:
        sys.exit(f"no session {nn} in {TOPICS.name}")
    entry = data[nn]
    if entry["type"] == "B":
        sys.exit(f"session {nn} has a practice clip (type B): no draw, every learner tells their own work")
    if entry["type"] != "A":
        sys.exit(f"session {nn} has no clip: nothing to draw")
    return entry["topics"]


def draw(codes, topics, seed):
    """Return [(code, topic)] in draw order."""
    ranked = sorted(codes, key=lambda c: hashlib.sha256(f"{seed}\n{c}".encode("utf-8")).hexdigest())
    return [(code, topics[i % len(topics)]) for i, code in enumerate(ranked)]


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("roster")
    ap.add_argument("nn")
    ap.add_argument("--seed")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    nn = a.nn.zfill(2)
    seed = a.seed or f"ESI-s{nn}"
    topics = session_topics(nn)
    result = draw(read_roster(a.roster), topics, seed)
    sizes = collections.Counter(t["key"] for _, t in result)

    print(f"คาบ {nn} · seed {seed} · ผู้เรียน {len(result)} คน · {len(topics)} หัวข้อ")
    if a.check:
        for t in topics:
            print(f"{t['key']} {sizes[t['key']]}")
        return
    print()
    print("| รหัส | หัวข้อ |")
    print("|---|---|")
    for code, t in sorted(result):
        print(f"| {code} | {t['key']} {t['title_th']} |")


if __name__ == "__main__":
    main()
