#!/usr/bin/env python3
"""Add a copy button to every code block of a built deck.

Usage: python3 tools/inject_copy.py slides/esi-sNN.html [...]
       (tools/build_slides.sh runs it after each Marp build)

Marp renders each slide inside an SVG foreignObject and swaps <pre> for a
<marp-pre> element with its own shadow DOM, so a script written in the slide
markdown is not a reliable place for this. This tool puts one inline style and
script before </body> of the built HTML. At load the script wraps each code
block in a positioned div and docks a small button on the block's top border,
so the button covers no code and changes no layout. Clicking copies the code's
text and leaves the slide where it is. The Esc overview and the presenter's
next-slide preview get no buttons. Safe to rerun: the block between the
markers is replaced, never added twice.
"""
import os
import pathlib
import re
import sys

BEGIN, END = "<!-- esi-copy -->", "<!-- /esi-copy -->"

SNIPPET = BEGIN + r"""
<style>
.esi-code{position:relative;margin-top:8px}
.esi-copy{position:absolute;top:-7px;right:12px;z-index:3;margin:0;padding:1px 9px;border:1px solid #30363d;border-radius:6px;background:#161b22;color:#c9d1d9;font-family:inherit;font-size:11px;font-weight:700;line-height:14px;cursor:pointer;box-shadow:0 1px 4px rgba(0,0,0,.35)}
.esi-copy:hover,.esi-copy:focus-visible{background:#30363d;color:#fff;outline:none}
.esi-copy.done{color:#7ee787;border-color:#2ea043}
@media print{.esi-copy{display:none}}
</style>
<script>
(function () {
  var view = new URLSearchParams(location.search).get('view');
  if (view === 'overview' || view === 'next') return;
  var LABEL = 'คัดลอก', DONE = 'คัดลอกแล้ว';

  function viaTextarea(text) {
    var ta = document.createElement('textarea');
    ta.value = text;
    ta.setAttribute('readonly', '');
    ta.style.cssText = 'position:fixed;top:0;left:0;opacity:0';
    document.body.appendChild(ta);
    ta.select();
    try { document.execCommand('copy'); } catch (e) {}
    ta.remove();
  }

  function copy(text) {
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(text).catch(function () { viaTextarea(text); });
    }
    viaTextarea(text);
    return Promise.resolve();
  }

  function addButton(pre) {
    if (pre.parentNode.classList.contains('esi-code')) return;
    var wrap = document.createElement('div');
    wrap.className = 'esi-code';
    pre.parentNode.insertBefore(wrap, pre);
    wrap.appendChild(pre);
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'esi-copy';
    btn.textContent = LABEL;
    btn.setAttribute('aria-label', 'คัดลอกโค้ด');
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      e.preventDefault();
      var code = wrap.querySelector('code') || wrap.firstElementChild;
      copy(code.textContent.replace(/\n$/, '')).then(function () {
        btn.textContent = DONE;
        btn.classList.add('done');
        clearTimeout(btn.esiTimer);
        btn.esiTimer = setTimeout(function () {
          btn.textContent = LABEL;
          btn.classList.remove('done');
        }, 1500);
      });
      btn.blur();
    });
    btn.addEventListener('keydown', function (e) {
      if (e.key === 'Enter' || e.key === ' ') e.stopPropagation();
    });
    wrap.appendChild(btn);
  }

  document.querySelectorAll('section pre, section marp-pre').forEach(addButton);
})();
</script>
""" + END

BLOCK_RE = re.compile(re.escape(BEGIN) + r".*?" + re.escape(END) + r"\n?", re.S)


def inject(path):
    html = BLOCK_RE.sub("", path.read_text(encoding="utf-8"))
    if html.count("</body>") != 1:
        sys.exit(f"inject_copy: expected one </body> in {path}")
    html = html.replace("</body>", SNIPPET + "\n</body>")
    tmp = path.with_suffix(".html.tmp")
    tmp.write_text(html, encoding="utf-8")
    os.replace(tmp, path)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for arg in sys.argv[1:]:
        inject(pathlib.Path(arg))


if __name__ == "__main__":
    main()
