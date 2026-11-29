#!/usr/bin/env python3
"""Make every example the session decks mention clickable.

Usage: python3 tools/link_slides.py IDS_FILE [NN ...]   (default: every deck)
       IDS_FILE: one BENTO IDE example id per line (the ids the live IDE can open,
       the same file tools/link_examples.py takes)

In slides/esi-sNN.md, outside fenced code:
  - an example id from IDS_FILE, written as `id`, <code>id</code> or plain text
    (a photo credit, for one), links to https://ide.bentoedge.com/?example=<id>
  - a course example file (sessions/<s>/examples/<f>.py, examples/<f>.py or a bare
    <f>.py that exists under sessions/*/examples/, or the examples/ folder itself)
    links to the file on GitHub
Markdown text gets [text](url). Raw HTML gets <a href=... target="_blank">, because
markdown does not render inside an HTML block. Text inside <svg>, comments, <style>,
tag attributes (alt, title, aria-*, src) and existing links is never touched.
Safe to rerun: what is already a link stays as it is.
"""
import collections
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
IDE = "https://ide.bentoedge.com/?example="
GITHUB = "https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/"

# markdown-it raw HTML block starts (CommonMark types 1, 2, 6, 7)
HTML_TYPE1 = re.compile(r"^ {0,3}<(script|pre|style|textarea)(\s|>|$)", re.I)
HTML_TYPE2 = re.compile(r"^ {0,3}<!--")
HTML_TYPE6 = re.compile(
    r"^ {0,3}</?(address|article|aside|base|basefont|blockquote|body|caption|center|col|colgroup|dd|details|"
    r"dialog|dir|div|dl|dt|fieldset|figcaption|figure|footer|form|frame|frameset|h[1-6]|head|header|hr|html|"
    r"iframe|legend|li|link|main|menu|menuitem|nav|noframes|ol|optgroup|option|p|param|search|section|summary|"
    r"table|tbody|td|tfoot|th|thead|title|tr|track|ul)(\s|/?>|$)", re.I)
TAG = r"""</?[A-Za-z][\w-]*(?:\s+[^\s"'=<>`/]+(?:\s*=\s*(?:"[^"]*"|'[^']*'|[^\s"'=<>`]+))?)*\s*/?>"""
HTML_TYPE7 = re.compile(r"^ {0,3}" + TAG + r"\s*$")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")

TOKEN = re.compile(r"""
  (?P<frozen> <svg\b.*?</svg> | <!--.*?--> | <style\b.*?</style> | <a\b[^>]*>.*?</a>
            | !?\[[^\]\n]*\]\([^)\n]*\) | https?://[^\s<>"'`)\]]+ )
| <code>(?P<code>[^<\n]+)</code>
| `(?P<tick>[^`\n]+)`
| (?P<tag> """ + TAG + r""" )
| (?<![\w/.-])(?P<path>sessions/[\w.-]+/examples/(?:[\w.-]+\.py)?|(?:examples/)?[\w-]+\.py)(?![\w/-])
| (?<![\w/.-])(?P<word>[a-z][a-z0-9]*(?:-[a-z0-9]+)+)(?![\w/-]|\.\w)
""", re.S | re.X)


def line_kinds(lines):
    """Per line: 'front', 'fence', 'html' (raw HTML block) or 'md'."""
    kinds, i = [], 0
    if lines and lines[0].strip() == "---":
        end = next(j for j in range(1, len(lines)) if lines[j].strip() == "---")
        kinds, i = ["front"] * (end + 1), end + 1
    fence = html_end = None
    para = False
    for ln in lines[i:]:
        if fence:
            kinds.append("fence")
            if ln.strip().startswith(fence) and not ln.strip().strip(fence[0]):
                fence = None
            continue
        if html_end:
            if html_end == "blank" and not ln.strip():
                html_end = None
                kinds.append("md")
                para = False
                continue
            kinds.append("html")
            if html_end != "blank" and re.search(html_end, ln, re.I):
                html_end = None
            continue
        m = FENCE.match(ln)
        if m:
            fence, para = m.group(1), False
            kinds.append("fence")
            continue
        start = None
        if m := HTML_TYPE1.match(ln):
            start = rf"</{m.group(1)}>"
        elif HTML_TYPE2.match(ln):
            start = "-->"
        elif HTML_TYPE6.match(ln) or (HTML_TYPE7.match(ln) and not para):
            start = "blank"
        if start:
            kinds.append("html")
            html_end = None if start != "blank" and re.search(start, ln, re.I) else start
            para = False
            continue
        kinds.append("md")
        para = bool(ln.strip()) and not ln.lstrip().startswith("#")
    return kinds


class Linker:
    def __init__(self, ids):
        self.ids = ids
        self.by_name = collections.defaultdict(list)
        for f in sorted(ROOT.glob("sessions/*/examples/*")):
            if f.is_file():
                self.by_name[f.name].append(f.relative_to(ROOT).as_posix())

    def path_url(self, token, session):
        if token.startswith("sessions/"):
            if token.endswith("/"):
                return GITHUB + "tree/main/" + token.rstrip("/") if (ROOT / token).is_dir() else None
            return GITHUB + "blob/main/" + token if (ROOT / token).is_file() else None
        found = self.by_name.get(token.rsplit("/", 1)[-1], [])
        own = [p for p in found if p.startswith(f"sessions/{session}-")]
        pick = own if len(found) > 1 else found
        return GITHUB + "blob/main/" + pick[0] if len(pick) == 1 else None

    def url(self, text, session):
        return IDE + text if text in self.ids else self.path_url(text, session)

    def link_deck(self, path):
        session = "s" + path.stem[-2:]
        lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
        kinds = line_kinds(lines)
        counts = collections.Counter()
        out, i = [], 0
        while i < len(lines):
            if kinds[i] in ("front", "fence"):
                out.append(lines[i])
                i += 1
                continue
            j = i
            while j < len(lines) and kinds[j] not in ("front", "fence"):
                j += 1
            chunk = "".join(lines[i:j])
            starts = [0]
            for ln in lines[i:j]:
                starts.append(starts[-1] + len(ln))

            def is_html(pos, i=i, starts=starts):
                k = next(n for n in range(len(starts) - 1) if starts[n] <= pos < starts[n + 1])
                return kinds[i + k] == "html"

            def sub(m, session=session, is_html=is_html):
                if m.group("code"):
                    text, html, shape = m.group("code"), True, "<code>{}</code>"
                elif m.group("tick"):
                    if is_html(m.start()):
                        return m.group(0)
                    text, html, shape = m.group("tick"), False, "`{}`"
                elif m.group("path") or m.group("word") in self.ids:
                    text, html, shape = m.group("path") or m.group("word"), is_html(m.start()), "{}"
                else:
                    return m.group(0)
                url = self.url(text, session)
                if not url:
                    return m.group(0)
                counts["ide" if url.startswith(IDE) else "github"] += 1
                label = shape.format(text)
                return f'<a href="{url}" target="_blank">{label}</a>' if html else f"[{label}]({url})"

            out.append(TOKEN.sub(sub, chunk))
            i = j
        text = "".join(out)
        if counts:
            path.write_text(text, encoding="utf-8")
        return counts


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    ids = {ln.strip() for ln in open(sys.argv[1], encoding="utf-8") if ln.strip()}
    only = set(sys.argv[2:])
    linker = Linker(ids)
    total = collections.Counter()
    for deck in sorted((ROOT / "slides").glob("esi-s*.md")):
        if only and deck.stem[-2:] not in only:
            continue
        c = linker.link_deck(deck)
        total += c
        print(f"{deck.name}  ide={c['ide']:>3}  github={c['github']:>3}")
    print(f"linked ide={total['ide']} github={total['github']}")


if __name__ == "__main__":
    main()
