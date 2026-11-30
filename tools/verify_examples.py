#!/usr/bin/env python3
"""Check every BENTO IDE example id that the worksheets and slides cite.

Usage: python3 tools/verify_examples.py OUT_DIR [--refresh]

Reads sessions/sNN-*/README.md and slides/esi-sNN.md. The live facts come from
OUT_DIR/offers.json, written by `node tools/emu_run.mjs offers` (run here when
the file is missing or --refresh is given): every id in the live Explorer
database, the server's hidden/archived/unlisted lists, and which ids the
Explorer shows after picking Eva Kit, Dev Kit or reTerminal.

Writes
  OUT_DIR/verify_examples.tsv  session, id, where cited, eva, devkit, reterminal, note
  OUT_DIR/verify_summary.tsv   per session counts
  OUT_DIR/emu_plan.tsv         what tools/emu_run.mjs runs: the first thing each
                               quest (1-4, boss) opens, plus every course file
and prints the summary and every WRONG-BOARD place.

Board context of a citation, first match wins: a board named right after the
id (up to the next id or table cell), the table column header, the quest
heading and its goal line, the session's "ใช้:" line. WRONG-BOARD means the
Explorer offers the id on none of the boards in that context.
"""
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOARDS = ("eva", "devkit", "reterminal")
BOARD_RE = re.compile(r"\bEva\b|Dev ?Kit|reTerminal", re.I)
BOARD_OF = {"eva": "eva", "devkit": "devkit", "dev kit": "devkit", "reterminal": "reterminal"}
ID_RE = r"[a-z0-9]+(?:-[a-z0-9]+)+"
SPAN_RE = re.compile(
    rf"`(?P<code>{ID_RE})`|<code>(?P<code2>{ID_RE})</code>"
    rf"|img/[a-z]+/(?P<img>{ID_RE})\.(?:webp|png|jpe?g)"
    r"|(?P<file>(?:examples/)?[a-z0-9_]+\.py)\b"
    rf"|(?<![\w/.-])(?P<text>{ID_RE})(?![\w-])"
)
QUEST_RE = re.compile(r"^###\s+กิจกรรม\s*(?:(?P<n>[1-4])\b|(?P<boss>งานรวม))")
# A board named in the parenthesis right after an id, or "ลง/บน <board>" right after it.
AFTER_RE = re.compile(r"^[`\s]*(?:\]\([^)]*\))?\s*(?:\(([^)]*)\)|((?:ลง|บน)\s*\S+(?: Kit)?))")
# Text that tells the student NOT to use the id that follows.
AVOID_LINE_RE = re.compile(r"ไม่ใช้ทำกิจกรรม|อย่าใช้ทำกิจกรรม")
AVOID_NEAR_RE = re.compile(r"ไม่ใช่|ไม่ใช้|อย่าใช้")
# Rows that run but must not carry a quest. Source: TESAIoT_PLAN/2026-11-29-esi-v1/FACTS.md §3-§4 (rc.129).
KNOWN_BUGS = {
    "hmi-industry-scene-mid": "sends nothing until every topic has arrived (incl. industry/ai/last)",
    "hmi-weather-scene-basic": "reports a fixed board name",
    "hmi-building-scene-mid": "Scene mission co2_dcv cannot pass as written",
    "hmi-energy-scene-mid": "Scene mission tou_dispatch cannot pass as written",
    "hmi-pet-scene-basic": "Scene mission room_too_hot cannot pass as written",
    "hmi-home-ui-scene-pro": "Scene mission away_check cannot pass as written",
    "hmi-ai-fall-watch": "model unverified; its header says treat as screen only",
}


def boards_in(text):
    return list(dict.fromkeys(BOARD_OF[m.lower()] for m in BOARD_RE.findall(text)))


def load_offers(out_dir, refresh):
    path = out_dir / "offers.json"
    if refresh or not path.exists():
        subprocess.run(["node", str(ROOT / "tools/emu_run.mjs"), "offers", str(path)],
                       check=True, stdin=subprocess.DEVNULL)
    return json.loads(path.read_text())


def sections(lines):
    """Yield (heading, context boards, quest key, [(lineno, line)]) per heading."""
    blocks, cur = [], ("", [])
    for no, line in enumerate(lines, 1):
        if line.startswith("#"):
            blocks.append(cur)
            cur = (line, [])
        else:
            cur[1].append((no, line))
    blocks.append(cur)
    for head, body in blocks:
        goal = next((l for _, l in body if "**เป้า:**" in l), "")
        m = QUEST_RE.match(head)
        quest = (f"q{m['n']}" if m["n"] else "boss") if m else ""
        yield head, boards_in(head + " " + goal), quest, body


def citations(path, db_ids, strong, session_boards):
    """Every example id (and course file) a file cites, with its board context."""
    out, header = [], None
    lines = path.read_text(encoding="utf-8").splitlines()
    for head, head_boards, quest, body in sections(lines):
        for no, line in body:
            cells = line.strip().startswith("|")
            if cells and re.match(r"^\s*\|[\s:|-]+\|\s*$", line):
                continue
            if cells and header is None:
                header = [c.strip() for c in line.strip().strip("|").split("|")]
                continue
            if not cells:
                header = None
            spans = []
            for m in SPAN_RE.finditer(line):
                kind = next(k for k in ("code", "code2", "img", "file", "text") if m[k])
                tok = m[kind]
                kind = "code" if kind == "code2" else kind
                if kind == "file" or tok in db_ids or (kind == "code" and tok.split("-")[0] in strong):
                    spans.append((m.start(), m.end(), kind, tok))
            for i, (start, end, kind, tok) in enumerate(spans):
                stop = spans[i + 1][0] if i + 1 < len(spans) else len(line)
                prev = spans[i - 1][1] if i else 0
                after = AFTER_RE.match(line[end:stop].split("|")[0])
                cell_before = line[:start].split("|")[-1]
                col = line[:start].count("|") - 1 if cells else -1
                col_head = header[col] if header and 0 <= col < len(header) else ""
                avoid = ("อย่าใช้" in col_head and "→" in line[start:].split("|")[0]) \
                    or AVOID_LINE_RE.search(cell_before) or AVOID_NEAR_RE.search(line[prev:start].split("|")[-1])
                role = "avoid" if avoid else "use"
                for src, found in (("after", boards_in((after[1] or after[2]) if after else "")[:1]), ("column", boards_in(col_head)),
                                   ("quest", head_boards), ("session", session_boards)):
                    if found:
                        break
                out.append(dict(file=path, line=no, kind=kind, id=tok, role=role, quest=quest,
                                goal_line="เปิดตัวอย่าง" in line, ctx=found, src=src))
    return out


def board_of_file(path):
    text = path.read_text(encoding="utf-8")
    used = re.search(r"^#\s*ใช้กับ\s*:(.*)$", text, re.M)
    return (boards_in(used[1]) if used else []) or boards_in(path.stem.replace("_", " ")) \
        or boards_in("\n".join(text.splitlines()[:15])) or ["eva"]


def main():
    out_dir = pathlib.Path(sys.argv[1])
    out_dir.mkdir(parents=True, exist_ok=True)
    offers = load_offers(out_dir, "--refresh" in sys.argv)
    shown = {b: offers["boards"][b]["shown"] for b in BOARDS}
    db_ids = set(shown["eva"])
    vis = {k: set(v) for k, v in offers["visibility"].items()}
    first = {}
    for i in db_ids:
        first[i.split("-")[0]] = first.get(i.split("-")[0], 0) + 1
    strong = {p for p, n in first.items() if n >= 4}

    rows, summary, wrong, plan, files_run = [], [], [], [], set()
    for readme in sorted(ROOT.glob("sessions/s[0-9][0-9]-*/README.md")):
        sess = readme.parent.name[:3]
        text = readme.read_text(encoding="utf-8")
        used = re.search(r"^\*\*ใช้:\*\*(.*)$", text, re.M)
        sboards = boards_in(used[1]) if used else []
        cites = citations(readme, db_ids, strong, sboards)
        deck = ROOT / f"slides/esi-{sess}.md"
        if deck.exists():
            cites += citations(deck, db_ids, strong, sboards)

        def course_file(c):
            name = pathlib.Path(c["id"]).name
            return next(iter(sorted(ROOT.glob(f"sessions/*/examples/{name}"))), None) if c["kind"] == "file" else None

        for q in ("q1", "q2", "q3", "q4", "boss"):
            qc = [c for c in cites if c["file"] == readme and c["quest"] == q and c["kind"] != "img"
                  and c["role"] == "use" and (c["kind"] != "file" or course_file(c))]
            pick = next((c for c in qc if c["goal_line"]), None) or next(iter(qc), None)
            if pick is None:
                plan.append((sess, q, "none", "", ""))
                continue
            board = (pick["ctx"] or sboards or ["eva"])[0]
            if pick["kind"] == "file":
                target = course_file(pick)
                files_run.add(target)
                plan.append((sess, q, "file", str(target), board_of_file(target)[0]))
            else:
                plan.append((sess, q, "id", pick["id"], board))

        ids = [c for c in cites if c["kind"] != "file"]
        flagged = {"missing": set(), "unlisted": set(), "wrong": set(), "bug": set()}
        for c in ids:
            i, notes = c["id"], []
            yn = {b: ("Y" if shown[b].get(i) else "N") if i in db_ids else "-" for b in BOARDS}
            longer = sorted(d for d in db_ids if d.startswith(i + "-"))
            if i not in db_ids and len(longer) == 1:
                notes.append(f"SHORT-ID: only the start of {longer[0]} (Explorer search still finds it when that row is listed)")
            elif i not in db_ids:
                notes.append("MISSING from live database")
                flagged["missing"].add(i)
            elif i in vis["hidden"] or i in vis["archived"]:
                notes.append("HIDDEN by the server (no search, no link)")
                flagged["missing"].add(i)
            elif i in vis["unlisted"]:
                notes.append("UNLISTED: Explorer search finds nothing; opens only by link ?example=" + i)
                flagged["unlisted"].add(i)
            if c["role"] == "use" and c["kind"] != "img" and c["ctx"] and "Y" in yn.values() \
                    and not any(yn[b] == "Y" for b in c["ctx"]):
                notes.append("WRONG-BOARD: not offered on " + "/".join(c["ctx"]))
                flagged["wrong"].add(i)
                wrong.append(f"{sess} {c['file'].relative_to(ROOT)}:{c['line']} {i} -> {'/'.join(c['ctx'])} ({c['src']})")
            if i in KNOWN_BUGS:
                notes.append(("known bug, cited to avoid: " if c["role"] == "avoid" else "KNOWN-BUG: ") + KNOWN_BUGS[i])
                if c["role"] == "use" and c["kind"] != "img":
                    flagged["bug"].add(i)
            where = f"{c['file'].relative_to(ROOT)}:{c['line']} {c['kind']} {c['role']} ctx={'/'.join(c['ctx']) or '-'}({c['src']})"
            rows.append((sess, i, where, yn["eva"], yn["devkit"], yn["reterminal"], "; ".join(notes)))
        uniq = {c["id"] for c in ids}
        summary.append((sess, len(uniq), len(flagged["missing"]), len(flagged["unlisted"]),
                        len(flagged["wrong"]), len(flagged["bug"])))

    for f in sorted(ROOT.glob("sessions/s[0-9][0-9]-*/examples/*.py")):
        if f not in files_run:
            plan.append((f.parent.parent.name[:3], f.stem, "file", str(f), board_of_file(f)[0]))

    def write(name, head, body):
        (out_dir / name).write_text("\n".join("\t".join(map(str, r)) for r in [head, *body]) + "\n", encoding="utf-8")

    write("verify_examples.tsv", ("session", "id", "where cited", "eva", "devkit", "reterminal", "note"), rows)
    write("verify_summary.tsv", ("session", "ids", "missing", "unlisted", "wrong_board", "known_bug_used"), summary)
    write("emu_plan.tsv", ("session", "item", "kind", "target", "board"), plan)
    print(f"IDE {offers.get('version')} · {len(db_ids)} ids in live database")
    print("session  ids  missing  unlisted  wrong-board  known-bug-used")
    for s in summary:
        print(f"{s[0]:7}{s[1]:5}{s[2]:9}{s[3]:10}{s[4]:13}{s[5]:16}")
    all_ids = {r[1] for r in rows}
    print(f"total unique ids {len(all_ids)} · citations {len(rows)}")
    print("WRONG-BOARD places:" if wrong else "WRONG-BOARD places: none")
    for w in wrong:
        print("  " + w)


if __name__ == "__main__":
    main()
