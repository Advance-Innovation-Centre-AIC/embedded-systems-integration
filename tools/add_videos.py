#!/usr/bin/env python3
"""Insert "ดูเพิ่ม" video slides before "## สรุปท้ายคาบ" in every deck, from videos.json.
Idempotent: removes a previous block between the VIDEO markers first.
Usage (repo root): python3 -I tools/add_videos.py tools/data/videos.json  (every id checked with YouTube oEmbed)
"""
import html
import json
import pathlib
import re
import sys

BEGIN, END = "<!-- videos:begin -->", "<!-- videos:end -->"
ANCHOR = re.compile(r"^#{1,2} สรุปท้ายคาบ", re.M)


def card(v):
    vid = v["id"]
    title = html.escape(v["title"])
    author = html.escape(v["author"])
    mins = f" · ราว {v['minutes']} นาที" if v.get("minutes") else ""
    return (
        '<div class="vid">\n'
        f'<iframe width="400" height="225" src="https://www.youtube.com/embed/{vid}" title="{title}" '
        'loading="lazy" frameborder="0" allowfullscreen></iframe>\n'
        "<div>\n"
        f"<p><b>{title}</b><br>ช่อง {author}{mins}<br>"
        f'<a href="https://www.youtube.com/watch?v={vid}" target="_blank" rel="noopener">youtube.com/watch?v={vid}</a></p>\n'
        f"<p><b>ดูอะไร:</b> {html.escape(v['why_th'])}</p>\n"
        f"<p><b>ดูแล้วตอบ:</b> {html.escape(v['ask_th'])}</p>\n"
        "</div>\n</div>\n"
    )


def block(vs):
    pages = [vs[i:i + 2] for i in range(0, len(vs), 2)]
    out = [BEGIN + "\n"]
    for k, page in enumerate(pages, 1):
        head = "## ดูเพิ่ม: วิดีโอสั้นช่วยให้เห็นภาพ" + (f" ({k}/{len(pages)})" if len(pages) > 1 else "")
        out.append(head + "\n\n" + "".join(card(v) for v in page) + "\n---\n\n")
    out.append(END + "\n\n")
    return "".join(out)


def main():
    data = json.load(open(sys.argv[1], encoding="utf-8"))
    for nn, vs in sorted(data.items()):
        p = pathlib.Path(f"slides/esi-s{nn}.md")
        s = p.read_text(encoding="utf-8")
        s = re.sub(re.escape(BEGIN) + r".*?" + re.escape(END) + r"\n*", "", s, flags=re.S)
        m = ANCHOR.search(s)
        if not m:
            print("NO ANCHOR", nn)
            continue
        cut = s.rfind("\n---\n", 0, m.start())
        assert cut > 0, nn
        cut += len("\n---\n")
        # never land inside another generated block (the clip slide ends with its marker just before the recap)
        mark = s.find("<!-- clip:end -->", cut, m.start())
        if mark != -1:
            cut = s.index("\n", mark) + 1
        s = s[:cut] + "\n" + block(vs) + s[cut:].lstrip("\n")
        p.write_text(s, encoding="utf-8")
        print(nn, len(vs), "videos")


if __name__ == "__main__":
    main()
