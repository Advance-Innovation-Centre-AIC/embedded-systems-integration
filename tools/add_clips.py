#!/usr/bin/env python3
"""Write the weekly clip section of every worksheet and the clip slide of every deck
from tools/data/clip_topics.json, so the three always say the same thing.

Usage (repo root): python3 -I tools/add_clips.py [NN ...]   (default: every session)
  sessions/sNN-*/README.md  replaces the section from "## 6. คลิป" up to "## 7."
  slides/esi-sNN.md         replaces the slide between <!-- clip:begin --> and <!-- clip:end -->
  clips/README_th.md        replaces the table of every session between
                            <!-- clip:table:begin --> and <!-- clip:table:end -->
Then run tools/link_examples.py and tools/link_slides.py so example ids become links,
and rebuild the decks. Safe to rerun.

clip_topics.json, per session "NN":
  type       "A" concept clip: 4-5 subtopics, the coach draws one per learner (tools/draw_clips.py)
             "B" practice clip: every learner tells how they made it run
             "none" no clip this session
  why        one line, why this type fits the session's learning outcomes
  topics     A only: [{key, title_th, scope_th, see}]
  prompt_th  B only: the practice prompt
  label_th   optional heading that replaces "คลิปประจำสัปดาห์"
  img        optional, B only: {src (relative to slides/), alt, cap}, an example screen beside the four cards
"""
import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "tools" / "data" / "clip_topics.json"
BEGIN, END = "<!-- clip:begin -->", "<!-- clip:end -->"
TABLE_BEGIN, TABLE_END = "<!-- clip:table:begin -->", "<!-- clip:table:end -->"
RULES_URL = "https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/clips/README_th.md"
COLORS = ["#124e78", "#6a1b9a", "#00695c", "#bf360c", "#455a64"]
TYPE_TH = {"A": "คลิปความรู้", "B": "คลิปลงมือ"}
LEARNERS = 13               # ผู้เรียนในรุ่น ใช้บอกว่าเพื่อนกี่คนได้หัวข้อเดียวกัน


def share(topics):
    """"3–4" for 4 subtopics, "2–3" for 5: how many learners draw the same one."""
    lo, hi = LEARNERS // len(topics), -(-LEARNERS // len(topics))
    return f"{lo}–{hi}" if lo != hi else str(lo)


CLOSING = '"สิ่งที่ฉันเพิ่งเข้าใจ" หรือ "สิ่งที่ยังสงสัย"'
BEATS = [
    ("ทำอะไรให้รันได้", "บน BENTO Emulator บนบอร์ด หรือใน Scene ให้เพื่อนเห็นผลที่ได้"),
    ("คิดอย่างไร", "ทำไมเลือกทางนี้ และลองอะไรก่อน"),
    ("ติดตรงไหน", "อาการที่เห็นจริง เช่น ข้อความบนจอหรือใน TERMINAL"),
    ("แก้อย่างไร", "ลองอะไรแล้วอะไรได้ผล ครั้งหน้าจะทำอย่างไร"),
]
TYPES_INTRO = [
    ("คลิปความรู้", "คาบที่มีหลักการหรือเทคนิคใหม่ โค้ชสุ่มหัวข้อย่อยให้ เพื่อนหลายคนได้หัวข้อเดียวกัน แต่ละคนยกตัวอย่างจากหน้างานของตัวเอง"),
    ("คลิปลงมือ", "คาบที่ทำให้ของรันบน BENTO Emulator บนบอร์ด หรือใน Scene ทุกคนเล่าของตัวเอง ว่าทำอะไรให้รันได้ คิดอย่างไร ติดตรงไหน และแก้อย่างไร"),
]


def check(data):
    for nn, e in data.items():
        assert re.fullmatch(r"\d\d", nn), nn
        assert e["type"] in {"A", "B", "none"}, (nn, e["type"])
        assert e["why"].strip(), nn
        if e["type"] == "A":
            keys = [t["key"] for t in e["topics"]]
            assert 4 <= len(keys) <= 5 and len(set(keys)) == len(keys), (nn, keys)
            assert all(t["title_th"] and t["scope_th"] and t["see"] for t in e["topics"]), nn
            assert "prompt_th" not in e, nn
        else:
            assert "topics" not in e, nn
            assert (e["type"] == "B") == bool(e.get("prompt_th")), nn
        if "img" in e:
            assert e["type"] == "B" and (ROOT / "slides" / e["img"]["src"]).is_file(), (nn, e["img"])


def due(nn, data):
    """Hand-in time, or None for the last session (no next class)."""
    nxt = f"{int(nn) + 1:02d}"
    return f"ส่งก่อนคาบ {int(nxt)}" if nxt in data else None


def to_html(text):
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", html.escape(text, quote=False))


# ---- worksheet section ----

def readme_section(nn, e, data):
    when = " (ส่งก่อนคาบถัดไป)" if due(nn, data) else ""
    head = f"## 6. {e.get('label_th', 'คลิปประจำสัปดาห์' + when)}\n\n"
    if e["type"] == "none":
        return (head + f"**ยังไม่มีคลิป** {e['why']}\n\n"
                "ตั้งแต่คาบ 1 ทุกสัปดาห์มีคลิป 1 คลิป เป็นคลิปความรู้หรือคลิปลงมือตามเรื่องของคาบนั้น "
                "ดูวิธีทำใน [กติกาคลิป](../../clips/README_th.md)\n\n")
    out = [head, f"**{TYPE_TH[e['type']]}** {e['why']}\n\n"]
    if e["type"] == "A":
        out.append("โค้ชสุ่มหัวข้อให้คุณ 1 ข้อจากตารางนี้ แล้วประกาศผลในพื้นที่ส่วนตัวของรุ่น "
                   f"เพื่อน {share(e['topics'])} คนจะได้หัวข้อเดียวกัน แต่ละคนยกตัวอย่างจากหน้างานของตัวเอง คลิปจึงไม่ซ้ำกัน\n\n")
        out.append("| หัวข้อ | อธิบายอะไร | อ่านที่ |\n|---|---|---|\n")
        for t in e["topics"]:
            out.append(f"| **{t['key']}** {t['title_th']} | {t['scope_th']} | {t['see']} |\n")
        out.append("\n")
    else:
        out.append(f"**โจทย์:** {e['prompt_th']}\n\nเล่าให้เพื่อนที่ยังไม่เคยทำฟัง 4 เรื่อง\n\n")
        out += [f"{i}. **{t}** {d}\n" for i, (t, d) in enumerate(BEATS, 1)]
        out.append("\n")
    out.append("- แนวตั้ง 9:16 ยาว 2–3 นาที\n"
               f"- ทุกคลิปมีสามอย่าง คือ แก่นของเรื่องที่พูดถูก ตัวอย่างจากหน้างานหรือสายที่คุณสนใจ และประโยคปิด {CLOSING}\n"
               "- ใช้เครื่องมือ AI ทำภาพ เสียง หรือบทได้เต็มที่ ขอให้คำอธิบายและตัวอย่างมาจากคุณ\n"
               "- สิ่งที่ห้ามมีในคลิปมีเท่านี้: รหัส Wi-Fi ความลับ (รหัสผ่าน PIN รหัสจับคู่ โทเคน) และข้อมูลส่วนตัวของคนอื่น\n"
               "- กติกาเต็มและวิธีสุ่ม: [clips/README_th.md](../../clips/README_th.md)\n\n")
    return "".join(out)


def put_readme(nn, e, data):
    paths = list(ROOT.glob(f"sessions/s{nn}-*/README.md"))
    assert len(paths) == 1, (nn, paths)
    p = paths[0]
    s = p.read_text(encoding="utf-8")
    m = re.search(r"^## 6\. คลิป.*?(?=^## 7\.)", s, re.S | re.M)
    assert m, f"{p}: no section 6 clip heading"
    s = s[:m.start()] + readme_section(nn, e, data) + s[m.end():]
    p.write_text(s, encoding="utf-8")


# ---- deck slide ----

def cards(items, cols=None):
    cols = cols or len(items)
    style = f' style="grid-template-columns:repeat({cols},1fr)"' if cols != 4 else ""
    rows = [f'<div class="card" style="background:{COLORS[i]}"><b>{b}</b>{body}</div>' for i, (b, body) in enumerate(items)]
    return f'<div class="cards clipcards anim-in"{style}>\n' + "\n".join(rows) + "\n</div>\n"


def slide(nn, e, data):
    kind = TYPE_TH.get(e["type"])
    label = e.get("label_th", f"คลิปประจำสัปดาห์ที่ {int(nn)}")
    head = f"## {label}" + (f" · {kind}" if kind else "") + "\n\n"
    when = f" {due(nn, data)}" if due(nn, data) else ""
    tip = (f'<div class="tip">ทุกคลิปมีแก่นที่พูดถูก ตัวอย่างจากสายของคุณ และประโยคปิด {CLOSING} · '
           "ใช้เครื่องมือ AI ทำภาพ เสียง บทได้ · ห้ามมีรหัส Wi-Fi ความลับ หรือข้อมูลส่วนตัวของคนอื่น · "
           f'<a href="{RULES_URL}" target="_blank">กติกาเต็ม</a></div>\n')
    if e["type"] == "none":
        body = (f'<div class="clip"><b>ยังไม่มีคลิป</b> {to_html(e["why"])}</div>\n\n'
                + cards(TYPES_INTRO))
    elif e["type"] == "A":
        body = (f'<div class="clip"><b>โค้ชสุ่มหัวข้อให้คุณ 1 ข้อ</b> อธิบายให้เพื่อนเข้าใจใน 2–3 นาที แนวตั้ง 9:16{when} · '
                f"เพื่อน {share(e['topics'])} คนได้หัวข้อเดียวกัน ยกตัวอย่างจากหน้างานของคุณเอง คลิปจะได้ไม่ซ้ำกัน</div>\n\n"
                + cards([(f"{t['key']} · {to_html(t['title_th'])}",
                          f"{to_html(t['scope_th'])}<span class=\"where\">อ่านที่ {to_html(t['see'])}</span>")
                         for t in e["topics"]]))
    else:
        beats = [(f"{'①②③④'[i]} {t}", d) for i, (t, d) in enumerate(BEATS)]
        body = f'<div class="clip"><b>โจทย์</b> {to_html(e["prompt_th"])} · 2–3 นาที แนวตั้ง 9:16{when}</div>\n\n'
        if "img" in e:
            im = e["img"]
            body += ('<div class="cols">\n<div>\n\n' + cards(beats, cols=2) + "\n</div>\n<div class=\"c40\">\n"
                     f'<div class="shot"><img src="{im["src"]}" alt="{html.escape(im["alt"])}" style="max-height:250px;background:#fff"></div>\n'
                     f'<div class="credit">{to_html(im["cap"])}</div>\n</div>\n</div>\n')
        else:
            body += cards(beats)
    return head + body + "\n" + tip


def put_slide(nn, e, data):
    p = ROOT / "slides" / f"esi-s{nn}.md"
    s = p.read_text(encoding="utf-8")
    m = re.search(re.escape(BEGIN) + r".*?" + re.escape(END), s, re.S)
    assert m, f"{p}: no {BEGIN} ... {END} block"
    block = f"{BEGIN}\n{slide(nn, e, data)}\n---\n\n{END}"
    p.write_text(s[:m.start()] + block + s[m.end():], encoding="utf-8")


# ---- table of every session in clips/README_th.md ----

def put_table(data):
    p = ROOT / "clips" / "README_th.md"
    rows = ["| คาบ | แบบ | ทำไม |", "|---|---|---|"]
    for nn, e in sorted(data.items()):
        sheet = next(ROOT.glob(f"sessions/s{nn}-*/README.md")).relative_to(ROOT)
        kind = {"A": f"คลิปความรู้ สุ่ม {len(e.get('topics', []))} หัวข้อ", "B": "คลิปลงมือ", "none": "ยังไม่มีคลิป"}[e["type"]]
        rows.append(f"| [{int(nn)}](../{sheet}) | {kind} | {e['why']} |")
    s = p.read_text(encoding="utf-8")
    m = re.search(re.escape(TABLE_BEGIN) + r".*?" + re.escape(TABLE_END), s, re.S)
    assert m, f"{p}: no {TABLE_BEGIN} ... {TABLE_END} block"
    p.write_text(s[:m.start()] + TABLE_BEGIN + "\n" + "\n".join(rows) + "\n" + TABLE_END + s[m.end():], encoding="utf-8")


def main():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    check(data)
    for nn in sys.argv[1:] or sorted(data):
        nn = nn.zfill(2)
        put_readme(nn, data[nn], data)
        put_slide(nn, data[nn], data)
        print(f"s{nn} {data[nn]['type']}")
    put_table(data)


if __name__ == "__main__":
    main()
