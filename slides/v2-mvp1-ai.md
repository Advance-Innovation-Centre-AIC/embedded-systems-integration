---
marp: true
theme: default
paginate: true
header: "[หน้าหลักคอร์ส](../index.html#s05)"
title: "MVP 1 ร้านกาแฟ · AI อ่าน Scene และส่งข้อความเตือน · Embedded Systems Integration"
---

<style>
section { font-size: 24px; padding: 40px 52px; justify-content: flex-start; }
section h1 { font-size: 1.45em; line-height: 1.12; margin: 0 0 .22em; }
section h2 { font-size: 1.12em; margin: .15em 0; }
section h3 { font-size: 1.0em; margin: .12em 0; }
section p, section li { margin: .16em 0; line-height: 1.32; }
section img { max-width: 100%; height: auto; }
section svg { max-height: 330px; width: 100%; }
section table { font-size: .78em; }
section pre { font-size: .70em; line-height: 1.32; background:#0d1117; color:#e6edf3; border:1px solid #30363d; border-radius:8px; padding:12px 16px; box-shadow:0 2px 8px rgba(0,0,0,.25); }
section pre code { white-space: pre-wrap; background:transparent; color:inherit; } section pre .hljs-comment{color:#8b949e;font-style:italic} section pre .hljs-keyword,section pre .hljs-built_in,section pre .hljs-literal{color:#ff7b72} section pre .hljs-string{color:#a5d6ff} section pre .hljs-number{color:#79c0ff} section pre .hljs-title,section pre .hljs-title.function_,section pre .hljs-section{color:#d2a8ff} section pre .hljs-meta{color:#ffa657} section pre .hljs-attr,section pre .hljs-attribute,section pre .hljs-name{color:#7ee787} section pre .hljs-variable,section pre .hljs-template-variable{color:#ffa657} section pre .hljs-subst,section pre .hljs-params,section pre .hljs-operator,section pre .hljs-punctuation,section pre .hljs-property{color:#e6edf3} section pre .hljs-type,section pre .hljs-symbol,section pre .hljs-regexp{color:#79c0ff}
section blockquote { margin: .25em 0; font-size: .92em; }
section p > img + img { margin-left: 10px; }
section { overflow-y: auto; overflow-x: hidden; }
section::-webkit-scrollbar { width: 11px; }
section::-webkit-scrollbar-thumb { background:#4a90d9; border-radius:6px; }
section::-webkit-scrollbar-track { background:rgba(0,0,0,.06); }
section img{filter:drop-shadow(0 3px 12px rgba(0,0,0,.5))}
section.cover{background-color:#0b1426}
section.cover *{color:#fff !important}
section.cover h1,section.cover h2,section.cover h3,section.cover p,section.cover li,section.cover strong,section.cover em,section.cover blockquote,section.cover div{text-shadow:0 2px 9px rgba(0,0,0,.92),0 0 3px rgba(0,0,0,.8)}
section.cover blockquote{border-left:4px solid rgba(120,200,255,.6) !important;background:rgba(13,17,23,.55) !important;border-radius:6px;padding:.3em .6em}
section.cover h1,section.cover h2,section.cover h3,section.cover p,section.cover blockquote{max-width:60%}
section.cover img{filter:none}

/* ---- ESI: สีประจำคอร์ส (หน้างานอุตสาหกรรม) ---- */
section.sec { background: linear-gradient(135deg,#0b1f3a 0%,#124e78 55%,#1aa39a 100%); color:#fff; justify-content:center; }
section.sec h1 { font-size: 2.1em; color:#fff; }
section.sec h2, section.sec p, section.sec li { color:#e3f2fd; }
section.sec .when { display:inline-block; background:rgba(0,0,0,.28); border-radius:999px; padding:.1em .8em; font-size:.9em; margin-bottom:.4em; }
section.sec a { color:#fff; text-decoration:underline; }
section.sec code { background:rgba(0,0,0,.25); color:#fff; }
.chal { margin-top:.7em; background:rgba(255,255,255,.95); color:#bf360c !important; border-radius:14px; padding:.45em .9em; font-size:.95em; box-shadow:0 4px 18px rgba(0,0,0,.25); }
.chal b { color:#bf360c; }
section.brk { background: linear-gradient(135deg,#ff9f1c 0%,#ffbf69 60%,#ffe8c2 100%); justify-content:center; }
.cols { display:flex; gap:20px; align-items:flex-start; }
.cols > div { flex:1; min-width:0; }
.c40 { flex:0 0 40% !important; } .c45 { flex:0 0 45% !important; } .c55 { flex:0 0 55% !important; } .c60 { flex:0 0 60% !important; }
.cap { font-size:.5em; color:#78909c; line-height:1.3; margin-top:.15em; }
.shot img { border-radius:8px; filter:drop-shadow(0 3px 10px rgba(0,0,0,.35)); }
.goal { background:#e8f5e9; border-left:6px solid #2e7d32; border-radius:8px; padding:.25em .7em; margin:.2em 0; font-size:.86em; }
.think { background:#fff8e1; border-left:6px solid #f5a623; border-radius:8px; padding:.25em .7em; margin:.25em 0; font-size:.84em; }
.warn { background:#ffebee; border-left:6px solid #e53935; border-radius:8px; padding:.25em .7em; margin:.25em 0; font-size:.84em; }
section.sec .warn { color:#5d1515; }
.try { font-size:.84em; }
.tiles { display:grid; grid-template-columns:repeat(4,1fr); gap:12px; }
.tile { background:#f6faf5; border:2px solid #cfe3c9; border-radius:12px; padding:8px 10px; font-size:.6em; line-height:1.3; }
.tile img { width:100%; height:128px; object-fit:cover; border-radius:8px; filter:none; }
.tile b.t { display:block; font-size:1.25em; color:#1b5e20; margin:.2em 0; }
.chip { display:inline-block; border-radius:999px; padding:0 8px; margin:2px 2px 0 0; color:#fff; font-size:.92em; }
.chip.s { background:#1e88e5; } .chip.d { background:#8e24aa; } .chip.a { background:#2e7d32; } .chip.r { background:#607d8b; }
.vid { display:flex; gap:14px; align-items:flex-start; background:#f3f6fb; border:1px solid #d6deea; border-radius:10px; padding:8px 10px; margin:.25em 0; }
.vid iframe { flex:0 0 auto; border-radius:6px; }
.vid div { font-size:.64em; line-height:1.35; }
.vid b { font-size:1.08em; }
.timeline { display:flex; gap:4px; margin:.3em 0 .5em; }
.timeline div { border-radius:8px; padding:6px 6px; color:#fff; font-size:.52em; line-height:1.25; text-align:center; }
.timeline div b { display:block; font-size:1.25em; }
.pill { display:inline-block; background:#263238; color:#fff; border-radius:6px; padding:0 7px; font-family:monospace; font-size:.9em; }
.kbd { display:inline-block; border:2px solid #455a64; border-bottom-width:4px; border-radius:6px; padding:0 7px; font-weight:700; }
.big { font-size:1.35em; font-weight:700; }
.src { font-size:.48em; color:#78909c; }

/* ---- Special Session: การ์ดหลักการ ---- */
.rule { background:#fffdf5; border:3px solid #f5a623; border-radius:18px; padding:.5em 1em; margin:.4em 0; font-size:1.25em; font-weight:700; line-height:1.4; color:#5d4037; box-shadow:0 4px 18px rgba(0,0,0,.12); }
.p1 { color:#1565c0; } .p2 { color:#6a1b9a; } .p3 { color:#1b5e20; } .p4 { color:#e65100; }
.cards { display:grid; grid-template-columns:repeat(4,1fr); gap:10px; }
.card { border-radius:12px; padding:10px 12px; font-size:.72em; line-height:1.35; color:#fff; }
.card b { display:block; font-size:1.3em; margin-bottom:.2em; }
.card a { color:#fff; text-decoration:underline; }
.no { background:#eceff1; border-left:6px solid #78909c; border-radius:8px; padding:.25em .7em; margin:.25em 0; font-size:.82em; color:#455a64; }
/* ---- หน้าเปิดส่วน/กิจกรรม: หลักการ · ขั้นตอน · เวลา · ไฟล์ (รูปแบบเดียวกันทุกคาบ) ---- */
section.sec .when { font-weight:700; }
.lead { background:rgba(255,255,255,.15); border-left:6px solid #ffd54f; border-radius:10px; padding:.22em .8em; margin:.15em 0 .5em; font-size:1.02em; font-weight:700; line-height:1.35; color:#fff; }
.flow { display:flex; align-items:center; gap:8px; margin:.15em 0 .5em; }
.flow b { flex:1 1 0; min-width:0; background:#fff; color:#1b5e20; border-radius:10px; padding:.32em .45em; text-align:center; font-size:.68em; line-height:1.25; box-shadow:0 2px 8px rgba(0,0,0,.18); }
.flow i { flex:0 0 auto; font-style:normal; font-weight:700; color:#ffd54f; font-size:.95em; }
.budget { display:flex; flex-wrap:wrap; gap:8px; margin:.1em 0 .45em; }
.budget span { background:rgba(0,0,0,.28); color:#fff; border-radius:999px; padding:.08em .8em; font-size:.66em; white-space:nowrap; }
.budget b { color:#ffd54f; }
.files { display:grid; grid-template-columns:1fr 1fr; gap:4px 28px; background:#fff; color:#263238; border:2px solid #cfe3c9; border-radius:12px; padding:.45em .95em .55em; margin:.3em 0 .2em; font-size:.66em; line-height:1.5; box-shadow:0 3px 12px rgba(0,0,0,.18); }
.files.one { grid-template-columns:1fr; }
.files.page { font-size:.7em; line-height:1.6; padding:.6em 1.1em .7em; }
.files .fh { font-weight:700; color:#1b5e20; border-bottom:2px solid #cfe3c9; margin-bottom:.2em; }
.files .fh.hw { color:#8d6e63; border-color:#eadfd6; }
.files .fh.lap { color:#37474f; border-color:#dfe5e8; margin-top:.45em; }
.files .f span { color:#607d8b; }
section .files a, section.sec .files a { color:#1b5e20; font-family:ui-monospace,SFMono-Regular,Menlo,monospace; font-weight:700; text-decoration:none; }
section .files .hw ~ .f a { color:#6d4c41; }
.tip { background:#f1f8e9; border-left:6px solid #7cb342; border-radius:8px; padding:.25em .7em; margin:.3em 0; font-size:.8em; color:#33691e; }

/* ---- ESI: ด่าน ระดับ โค้ช คลิป ---- */
.quest { border:2px solid #124e78; border-radius:12px; padding:.3em .8em; margin:.25em 0; font-size:.82em; background:#f4f8fc; }
.quest b.lv { display:inline-block; background:#124e78; color:#fff; border-radius:999px; padding:0 .6em; margin-right:.4em; }
.boss { border:3px solid #c62828; background:#fff5f5; border-radius:12px; padding:.3em .8em; margin:.25em 0; font-size:.82em; }
.coach { background:#eef7f6; border-left:6px solid #1aa39a; border-radius:8px; padding:.25em .7em; margin:.25em 0; font-size:.82em; }
.clip { background:#fdf3ff; border-left:6px solid #8e24aa; border-radius:8px; padding:.25em .7em; margin:.25em 0; font-size:.82em; }
.clipcards .where { display:block; margin-top:.5em; font-size:.86em; line-height:1.3; opacity:.92; }
.clipcards code { background:rgba(0,0,0,.28); color:#fff; }
.dt { background:#fff8e1; border-left:6px solid #f9a825; border-radius:8px; padding:.25em .7em; margin:.25em 0; font-size:.82em; }
.dev { display:inline-block; border-radius:6px; padding:0 7px; color:#fff; font-size:.85em; font-weight:700; }
.dev.eva { background:#1e88e5; } .dev.ret { background:#00897b; } .dev.scene { background:#5e35b1; } .dev.app { background:#ef6c00; }
/* ---- v2: ภาพหน้าจอจริง ลองเล่น และแอนิเมชัน ---- */
.shot { margin:.2em 0; } .shot img { display:block; margin:0 auto; border-radius:10px; border:1px solid #cfd8dc; filter:drop-shadow(0 4px 14px rgba(0,0,0,.28)); }
.shot.fit img { max-height:380px; } .shot.tall img { max-height:440px; }
.fig { text-align:center; } .fig img, .fig svg { max-height:360px; filter:none; }
.credit { font-size:.46em; color:#78909c; text-align:right; margin-top:.2em; }
.play { display:grid; grid-template-columns:1.25fr 1fr; gap:22px; align-items:start; }
.play .steps { counter-reset:st; list-style:none; padding:0; margin:0; font-size:.8em; }
.play .steps li { counter-increment:st; display:flex; gap:10px; margin:.32em 0; }
.play .steps li::before { content:counter(st); flex:0 0 1.5em; height:1.5em; border-radius:50%; background:#124e78; color:#fff; font-weight:700; display:flex; align-items:center; justify-content:center; font-size:.85em; }
.play .see { background:#e8f5e9; border-left:6px solid #2e7d32; border-radius:8px; padding:.25em .7em; margin-top:.4em; font-size:.78em; }
.duo { display:grid; grid-template-columns:1fr 1fr; gap:16px; } .trio { display:grid; grid-template-columns:repeat(3,1fr); gap:12px; }
.duo figure, .trio figure { margin:0; } .duo img, .trio img { border-radius:8px; border:1px solid #cfd8dc; filter:none; width:100%; max-height:300px; object-fit:contain; background:#0d1117; }
figcaption { font-size:.52em; color:#546e7a; line-height:1.3; margin-top:.25em; }
.anim-in > * { opacity:1; }
.bespoke-marp-active .anim-in > * { animation:esi-rise .55s cubic-bezier(.2,.7,.2,1) both; }
.bespoke-marp-active .anim-in > *:nth-child(2) { animation-delay:.35s } .bespoke-marp-active .anim-in > *:nth-child(3) { animation-delay:.7s }
.bespoke-marp-active .anim-in > *:nth-child(4) { animation-delay:1.05s } .bespoke-marp-active .anim-in > *:nth-child(5) { animation-delay:1.4s } .bespoke-marp-active .anim-in > *:nth-child(6) { animation-delay:1.75s }
@keyframes esi-rise { from { opacity:0; transform:translateY(14px); } to { opacity:1; transform:none; } }
.anim.pulse { animation:esi-pulse 1.6s ease-in-out infinite; } @keyframes esi-pulse { 50% { box-shadow:0 0 0 8px rgba(26,163,154,.25); } }
.bespoke-marp-active .anim-in > *, .anim.pulse { animation:none !important; } /* no entrance or pulse motion: learners found it distracting (2026-12-10) */
/* ---- ปุ่มกลับหน้าหลัก (มุมบนขวาทุกหน้า) ---- */
section > header { left:auto; right:22px; top:14px; padding:0; z-index:5; }
section > header a { display:inline-flex; align-items:center; gap:.35em; font-size:15px; font-weight:700; text-decoration:none; color:#124e78; background:rgba(255,255,255,.92); border:1px solid #b0c4d8; border-radius:999px; padding:.28em .9em; box-shadow:0 2px 8px rgba(0,0,0,.15); }
section > header a::before { content:"\2190"; font-weight:700; }
section > header a:hover { background:#124e78; color:#fff; }
section.sec > header a, section.cover > header a { color:#0b1f3a !important; }
/* ---- ดูเพิ่ม: วิดีโอสั้น ---- */
.vid{display:flex;gap:14px;align-items:flex-start;background:#f3f6fb;border:1px solid #d6deea;border-radius:10px;padding:8px 10px;margin:.25em 0}
.vid iframe{flex:0 0 auto;border-radius:6px}
.vid div{font-size:.6em;line-height:1.35;min-width:0}
.vid p{margin:.15em 0}
.vid b{font-size:1.05em}
</style>

<style>
section .phone { display: none; }
@media (orientation: portrait) and (max-width: 700px) {
  section .phone { display: block; font-size: 44px; font-weight: 700; background: #ffd54f; color: #111 !important; text-shadow: none !important; padding: 10px 18px; border-radius: 10px; }
}
</style>

<style>section pre .hljs-bullet{color:#ffa657}</style>
<style>
.os{display:table;font-size:13px;line-height:1.3;font-weight:700;color:#fff;background:#546e7a;border-radius:6px 6px 0 0;padding:2px 10px;margin:6px 0 0}
span.os{display:inline-block;border-radius:6px;margin:0 3px;padding:0 8px}
.os.win{background:#0067b8} .os.all{background:#2e7d32}
.os + pre{margin-top:0;border-top-left-radius:0}
</style>

<!-- _class: sec -->

<div class="phone">ดูบนมือถือ: หมุนจอแนวนอน หรือเปิดบนโน้ตบุ๊ก</div>

<span class="when">คาบ 4 · 15 นาที</span>

# MVP 1 ร้านกาแฟ: ให้ AI agent อ่าน Scene

<div class="lead">ต่อ AI ที่รันบนโน้ตบุ๊กของคุณเอง แล้วถามว่า "ตอนนี้ร้านมีอะไรผิดปกติ" · ไม่ต้องมีบัญชีหรือคีย์ · AI อ่านได้อย่างเดียว สั่งอุปกรณ์ไม่ได้</div>

<div class="tip">ใช้ <b>Codex</b> ต่อผ่าน MCP ต้องใช้ Scene <b>0.8.4</b> ขึ้นไป</div>

---

## เตรียมเครื่องจากบ้าน · <a href="v2-prep-ai.html">ภาพทีละขั้น</a> (โมเดลราว 2.5 GB · RAM ว่าง 4 GB)

<style scoped>pre{font-size:.56em} .tip,.warn,.think{font-size:.78em;margin:4px 0}</style>

<div class="cols"><div>

<div class="os win">Windows PowerShell</div>

```powershell
# หน้าต่างที่ 1: ปิดแอป Ollama ก่อน
# (ถาดซ่อน ^ › คลิกขวา › Quit Ollama · ไม่มีก็ข้าม)
$env:OLLAMA_CONTEXT_LENGTH = '8192'
ollama serve
```

<div class="os win">Windows PowerShell</div>

```powershell
# หน้าต่างที่ 2: โฟลเดอร์ cookbook-kit
ollama pull qwen3:4b-instruct
cd apps\local-ai-agent
$env:LLM_URL = 'http://127.0.0.1:11434/v1/chat/completions'
$env:LLM_MODEL = 'qwen3:4b-instruct'
$env:LLM_TIMEOUT = '900'
python local_agent.py --check
```

</div><div>

<div class="os">macOS · Linux</div>

```bash
# หน้าต่างที่ 1
OLLAMA_CONTEXT_LENGTH=8192 ollama serve
```

<div class="os">macOS · Linux</div>

```bash
# หน้าต่างที่ 2: โฟลเดอร์ cookbook-kit
ollama pull qwen3:4b-instruct
cd apps/local-ai-agent
export LLM_URL="http://127.0.0.1:11434/v1/chat/completions"
export LLM_MODEL="qwen3:4b-instruct"
export LLM_TIMEOUT=900
python3 local_agent.py --check
```

</div></div>

<div class="goal">ยังไม่มีโปรแกรม: <a href="https://www.python.org/downloads/">python.org/downloads</a> (Windows: <a href="v2-prep-ai.html#5">สไลด์เตรียมเครื่อง หน้า 5</a>) · <a href="https://ollama.com/download">ollama.com/download</a><br><b>ควรเห็น:</b> <code>model says:</code> ตามด้วยคำตอบสั้นๆ · โฟลเดอร์ <b>cookbook-kit</b> แตกจาก<a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/releases/download/cookbook-kit/cookbook-kit.zip">ไฟล์ดาวน์โหลด</a> (<a href="v2-prep-ai.html#4">วิธี</a>)</div>
<div class="think">address already in use (Windows: <i>Only one usage…</i>): แอป Ollama เปิดอยู่ ปิดแอปก่อน แล้วรันหน้าต่างที่ 1 ใหม่ · ใช้ llama.cpp แทนได้ (<code>apps/local-ai-agent/README.md</code>)</div>


<div class="warn">ต้องใช้ <code>qwen3:4b-instruct</code> · <code>qwen3:4b</code> เฉยๆ ช้ากว่า · โมเดลเล็ก <code>qwen2.5:1.5b</code> ตอบผิด อย่าใช้แทน</div>

---

## เปิดร้านให้มีเรื่อง แล้วเปิดช่องให้ AI อ่าน

<div class="cols"><div>

1. **Scene** เปิดระบบ **ร้านกาแฟสาขา** ตัวทางการ (ไม่ใช่ `my-boards`)
2. **แผงช่าง** › **เหตุขัดข้อง** › **กระดาษใบเสร็จหมด**
3. **ตั้งค่า** › **AI และ API** › **ผู้ช่วย AI** › เปิด **ให้ AI อ่านข้อมูลจาก Scene** › หน้าต่าง **เปิดผู้ช่วย AI (MCP)** กด **อนุญาต** (ปุ่มที่เลือกไว้คือ **ไม่อนุญาต**)
4. รัน agent แล้วพิมพ์คำถาม

<div class="os win">Windows PowerShell</div>

```powershell
python local_agent.py --chat
```

<div class="os">macOS · Linux</div>

```bash
python3 local_agent.py --chat
```

```text
ตอนนี้ร้านกาแฟมีเหตุขัดข้องอะไรเปิดอยู่ และมีเตือนอะไรค้างอยู่
```

</div><div>

<img src="img/v2/s04_K_ai_popup_on.webp" alt="หน้าต่าง เปิดผู้ช่วย AI (MCP) ที่ขึ้นตอนเปิดสวิตช์" style="width:62%;display:block;margin:0 auto;box-shadow:none">
<img src="img/v2/s04_K_ai_popup_on_btn.webp" alt="ปุ่ม อนุญาต และ ไม่อนุญาต โดยปุ่มที่เลือกไว้คือ ไม่อนุญาต" style="width:62%;display:block;margin:0 auto;box-shadow:none">
<div class="credit">ข้อ 3 (ครั้งที่ 1) กด <b>อนุญาต</b> · ด้านล่างคือครั้งที่ 2 ตอนถาม</div>

<img src="img/v2/ai/popup_connect.webp" alt="หน้าต่าง โปรแกรม (ชื่อแอป) ขออ่านข้อมูลจาก Scene ปุ่ม อนุญาต และ ไม่อนุญาต" style="max-height:265px;display:block;margin:0 auto">
<div class="warn">หน้าต่างนี้ขึ้นตอนถามข้อแรก กด <b>อนุญาต</b> ภายใน 2 นาที · ปุ่มที่เลือกไว้คือ <b>ไม่อนุญาต</b> อย่ากด Enter</div>
<div class="credit">ในภาพ โปรแกรมชื่อ mcptee.sh คือตัวบันทึกของผู้ซ้อม เครื่องคุณจะขึ้นชื่ออื่น</div>
</div></div>

---

## ครั้งแรก Scene ยังไม่ให้อ่าน และ agent ต้องบอกตรงๆ

```text
คุณ> ตอนนี้ร้านกาแฟมีเหตุขัดข้องอะไรเปิดอยู่ และมีเตือนอะไรค้างอยู่
  AI ขอใช้เครื่องมือ: get_faults
AI: ยังอ่านค่าจาก Scene ไม่ได้ จึงบอกไม่ได้ว่าปกติหรือไม่
Scene: ระบบนี้อาจมีข้อมูลของคน ต้องเปิด "ให้ AI อ่านระบบนี้ครั้งนี้" ใน Scene ก่อน
```

<div class="think"><b>คิด:</b> ถ้า AI ตอบว่า "ทุกอย่างปกติ" ทั้งที่ยังอ่านอะไรไม่ได้ จะเกิดอะไรกับร้าน · โปรแกรมนี้จึง<b>ไม่ยอมแสดงคำตอบของโมเดล</b>เมื่ออ่าน Scene ไม่ได้</div>

---

## อนุญาตระบบนี้ "ครั้งนี้" แล้วถามข้อเดิม

<div class="fig"><img src="img/v2/ai/warn_abroad.webp" alt="กล่องเตือน ข้อมูลจะถูกส่งไปนอกประเทศ ปุ่ม ยกเลิก และ ต่อไป และขอการยืนยัน" style="max-height:230px"></div>

1. หน้า **ผู้ช่วย AI** › เปิด **ให้ AI อ่านระบบนี้ครั้งนี้**
2. **ต่อไป และขอการยืนยัน** › **อนุญาตเฉพาะครั้งนี้**
3. กลับไปที่ terminal พิมพ์คำถามเดิม

<div class="think">ร้านมีข้อมูลเกี่ยวกับคน Scene จึงถามสองชั้น · กล่องนี้ขึ้นแม้ใช้โมเดลในเครื่อง ซึ่งข้อมูลไม่ออกจากเครื่อง</div>

---

## คำตอบที่ควรได้: ตรวจกับ Scene ก่อนเชื่อ

<div class="cols"><div>

```text
AI: มีเหตุขัดข้อง: กระดาษใบเสร็จหมด (เปิดอยู่)
มีเตือนค้าง: เคาน์เตอร์สั่งและชำระเงิน,
  เครื่องพิมพ์ใบเสร็จ/ฉลากแก้ว, จอคิว
เหตุขัดข้องที่เปิดอยู่ตาม Scene (1):
  กระดาษใบเสร็จหมด
เตือนตาม Scene (3):
  เคาน์เตอร์สั่งและชำระเงิน (CTR),
  เครื่องพิมพ์ใบเสร็จ/ฉลากแก้ว (PR-1), จอคิว (QD-1)
```

<div class="goal">บรรทัด <b>ตาม Scene</b> โปรแกรมพิมพ์จาก Scene เอง ถ้าประโยคของโมเดลไม่ตรง ให้เชื่อบรรทัดนี้</div>
</div><div>
<img src="img/v2/ai/scene_mvp1.webp" alt="Scene ร้านกาแฟ การ์ดเคาน์เตอร์สั่งและชำระเงินเตือน กระดาษหมดหรือเครื่องรับชำระเงินออฟไลน์">
<div class="tip">เครื่องซ้อมที่ยุ่งใช้ 1–4 นาทีต่อคำถาม · ตั้งรอไว้ 900 วินาทีแล้ว (<code>LLM_TIMEOUT</code>) ถ้าขึ้น <b>โมเดลตอบไม่ทัน</b> ให้ถามซ้ำ</div>
</div></div>

---

<style scoped>
section { font-size: 21px; }
section table { font-size: 18px; }
section th, section td { padding: 3px 10px; }
section .warn, section .think { margin: 5px 0; padding: 6px 14px; }
</style>

## ทางเลือก: ต่อ AI ตัวอื่นผ่าน MCP (ต้องมีบัญชีของบริการนั้น)

**Scene** › **ตั้งค่า** › **AI และ API** › **ผู้ช่วย AI** › กลุ่ม **ต่อ AI กับ Scene** › กดปุ่ม **คัดลอก** ของโปรแกรมคุณ <b>ไม่พิมพ์เอง</b> · ภาพทีละขั้น: <a href="v2-prep-ai.html">สไลด์เตรียมเครื่อง</a> ส่วน ข

| โปรแกรม | วางที่ไหน | ข้อความที่คัดลอกได้หน้าตาแบบนี้ |
|---|---|---|
| **Claude Desktop** | <b>Edit config</b> (รุ่น Store: ค้น <code>MCP</code> › คลิกขวาไฟล์ › Edit in Notepad · รุ่นอื่น: Settings › Developer) · <b>เพิ่ม</b> <code>"bento-scene"</code> เข้าใน <code>"mcpServers"</code> เดิม แล้วปิดเปิดโปรแกรม | `{"mcpServers": {"bento-scene": {...}}}` |
| **Claude Code** | วางใน terminal แล้วพิมพ์ `claude` | `claude mcp add ... bento-scene -- "..." --mcp` |
| **Codex** | <b>เพิ่ม</b>ต่อท้ายไฟล์ `config.toml` (Mac: `~/.codex/config.toml`) | `[mcp_servers.bento-scene]` `command = "..."` `args = ["--mcp"]` |

<div class="cols"><div>

ต่อแล้วถาม **1 คำถาม** · Scene เด้งกล่องขออนุญาต<b>ทุกครั้งที่เปิดโปรแกรม AI ใหม่</b> กด **อนุญาต** ภายใน 2 นาที

```text
ตอนนี้ร้านกาแฟมีเหตุขัดข้องอะไรเปิดอยู่ และมีเตือนอะไรค้างอยู่
```

<div class="think">ระบบนี้มีข้อมูลคน ต้องเปิด <b>ให้ AI อ่านระบบนี้ครั้งนี้</b> ด้วย</div>
<div class="think">อย่าเชื่อเวลาที่ AI บอก ให้ดูเวลาบนจอ Scene</div>
</div><div>
<div class="warn"><b>Claude Desktop:</b> ห้ามวาง JSON ทับทั้งไฟล์ ไม่อย่างนั้น MCP ตัวอื่นและค่าตั้งของแอปจะหาย</div>
<div class="warn"><b>Codex</b> ที่มากับแอป ChatGPT รุ่นใหม่ต้องใช้ <b>Scene 0.8.4 ขึ้นไป</b> (0.8.3 ต่อไม่ได้ และไม่มีอะไรเตือน) · Codex CLI รุ่นเก่าใช้ <code>codex mcp add</code> ไม่ได้ จึงให้แก้ไฟล์เป็นหลัก</div>
<div class="warn">สิ่งที่ AI อ่านจะถูกส่งไปยังบริการนั้น (นอกประเทศ) ใช้กับระบบจำลองเท่านั้น</div>
<div class="warn">Claude Code และ Codex สั่งเครื่องได้: เปิดจาก<b>โฟลเดอร์ว่าง</b> ใน terminal ที่<b>ไม่มี token</b> · อย่าใส่ใน <code>.mcp.json</code> ของโปรเจกต์</div>
<div class="credit">ลองแล้ว: Claude Code และ Claude Desktop ตอบตรงกับจอ Scene ทั้งก่อนและหลังอนุญาต</div>
</div></div>

---

<!-- _class: sec -->

<div class="phone">ดูบนมือถือ: หมุนจอแนวนอน หรือเปิดบนโน้ตบุ๊ก</div>

<span class="when">คาบ 5 · 1:40–2:00 (20 นาที) · LINE/Telegram จริงทำเพิ่มที่บ้านได้</span>

# ร้านกาแฟส่งข้อความหาเจ้าของร้านเอง

<div class="lead">ประตูตู้แช่นมเปิดค้าง › Scene ส่ง webhook › โปรแกรม relay บนโน้ตบุ๊ก › ข้อความเข้า <b>LINE จำลอง</b> (ผ่านได้เลย) · LINE หรือ Telegram จริงเป็นทางเลือก · ไม่ต้องเขียนโค้ด แก้แค่ <code>routes.yaml</code></div>

---

## ทางผ่าน: LINE จำลองบนโน้ตบุ๊ก (ไม่ต้องมีบัญชี)

<style scoped>pre{font-size:.56em}</style>

<div class="cols"><div>

**หน้าต่าง LINE จำลอง** (โฟลเดอร์ cookbook-kit)

<div class="os win">Windows PowerShell</div>

```powershell
python -m tests.fakes.fake_line --token any
```

<div class="os">macOS · Linux</div>

```bash
python3 -m tests.fakes.fake_line --token any
```

<div class="see"><b>ควรเห็น</b> <code>fake LINE on http://127.0.0.1:&lt;พอร์ต&gt;</code> จดเลขพอร์ตไว้ · ใช้ <code>cookbook-kit</code> ชุดล่าสุดจากโค้ช ปล่อยหน้าต่างเปิด</div>
</div><div>

**หน้าต่าง relay** (โฟลเดอร์ cookbook-kit) ใส่ค่าจำลอง

<div class="os win">Windows PowerShell</div>

```powershell
$env:LINE_CHANNEL_TOKEN = 'any'; $env:LINE_TO = 'test'
$env:LINE_API_BASE = 'http://127.0.0.1:<พอร์ต>'
```

<div class="os">macOS · Linux</div>

```bash
export LINE_CHANNEL_TOKEN=any LINE_TO=test
export LINE_API_BASE=http://127.0.0.1:<พอร์ต>
```

<div class="tip">โทเคนอ่านของ Scene บันทึกครั้งเดียวที่ <code>%APPDATA%\bento-scene\token.txt</code> (Windows · Mac/Linux <code>~/.config/bento-scene/token.txt</code> · ลบชื่อเดิมในช่องให้หมด แล้วพิมพ์ <code>token.txt</code>) ใช้ต่อได้ทุก MVP</div>
</div></div>


---

## ทาง ก (ไม่บังคับ) · LINE จริง: เก็บ token ไว้ใน terminal เท่านั้น

<style scoped>pre{font-size:.58em}</style>

<div class="cols"><div class="c60">

1. สร้าง **LINE Official Account** และ **Messaging API channel** (ตามหน้าเว็บของ LINE) · เพิ่มบัญชีนั้นเป็นเพื่อน
2. terminal ใหม่ที่โฟลเดอร์ **cookbook-kit**

<div class="os win">Windows PowerShell</div>

```powershell
$s = Read-Host -AsSecureString 'LINE token'
$env:LINE_CHANNEL_TOKEN = [System.Net.NetworkCredential]::new('', $s).Password
$s = Read-Host -AsSecureString 'Your user ID'
$env:LINE_TO = [System.Net.NetworkCredential]::new('', $s).Password
Remove-Item Env:LINE_API_BASE -ErrorAction SilentlyContinue
```

<div class="os">macOS · Linux</div>

```bash
read -s LINE_CHANNEL_TOKEN; export LINE_CHANNEL_TOKEN
read -s LINE_TO; export LINE_TO
unset LINE_API_BASE
```

<div class="tip">Windows: ถ้าขึ้นคำเตือนวางหลายบรรทัด กด <b>Paste anyway</b> · วางแล้ว<b>อย่าเพิ่งกด Enter</b> พิมพ์ค่าตรงที่ถามแล้วกด <span class="kbd">Enter</span> ทีละค่า · หลังค่าสุดท้ายกด <span class="kbd">Enter</span> อีกครั้ง</div>

<div class="tip">ขั้นตอนบนเว็บ LINE พร้อมรูป: <code>cookbook-kit/docs/line-setup/README_th.md</code></div>
</div><div>
<div class="warn"><b>ห้าม</b>วาง token ในโค้ด แชต ไฟล์ หรือภาพหน้าจอ · terminal นี้<b>ห้ามใช้รัน AI agent</b></div>
<div class="tip">เลิกคาบ: กด <b>reissue</b> token · ข้อความที่ส่งนับโควตาของบัญชี</div>
<div class="think">ใช้ Messaging API (LINE Notify ปิดบริการแล้ว)</div>
</div></div>


---

## ทาง ข (ไม่บังคับ) · Telegram จริง: สร้างบอต เก็บ token ไว้ใน terminal

<style scoped>pre{font-size:.58em}</style>

<div class="cols"><div class="c60">

1. Telegram › คุยกับ **BotFather** › `/newbot`
2. terminal ใหม่ที่โฟลเดอร์ **cookbook-kit**

<div class="os win">Windows PowerShell</div>

```powershell
$s = Read-Host -AsSecureString 'Telegram token'
$env:TELEGRAM_BOT_TOKEN = [System.Net.NetworkCredential]::new('', $s).Password
```

<div class="os">macOS · Linux</div>

```bash
read -s TELEGRAM_BOT_TOKEN; export TELEGRAM_BOT_TOKEN
```

<div class="tip">Windows: ถ้าขึ้นคำเตือนวางหลายบรรทัด กด <b>Paste anyway</b> · วางแล้ว<b>อย่าเพิ่งกด Enter</b> พิมพ์ค่าตรงที่ถามแล้วกด <span class="kbd">Enter</span> ทีละค่า · หลังค่าสุดท้ายกด <span class="kbd">Enter</span> อีกครั้ง</div>

3. ทักบอตของคุณ 1 ข้อความ แล้วรัน

<div class="os win">Windows PowerShell</div>

```powershell
python tools/whoami_telegram.py
$env:TELEGRAM_CHAT_ID = '<เลขที่โปรแกรมบอก>'
```

<div class="os">macOS · Linux</div>

```bash
python3 tools/whoami_telegram.py
export TELEGRAM_CHAT_ID=<เลขที่โปรแกรมบอก>
```


</div><div>
<div class="warn"><b>ห้าม</b>วาง token ในโค้ด แชต หรือไฟล์ในโฟลเดอร์ · <b>ห้าม</b>ถ่ายภาพหน้าแชต BotFather</div>
<div class="warn">terminal ที่ถือ token <b>ห้ามใช้รัน AI agent</b> ให้แยกคนละหน้าต่าง</div>
<div class="tip">เลิกคาบ: BotFather › <code>/revoke</code> · พร้อมรูป: <code>cookbook-kit/docs/telegram-setup/README_th.md</code></div>
</div></div>

---

## กติกาของร้าน: ไฟล์ `my-routes.yaml`

<div class="cols"><div>

**LINE**

```yaml
- when:
    type: alarm
    asset: dr1
    priority: [high, medium]
  send: line
  to: env:LINE_TO
  text:
    th: "ร้านกาแฟ: ประตูตู้แช่นมเปิดค้าง ({asset}) ระดับ {priority}"
    en: "Cafe: milk chiller door open ({asset}), priority {priority}"
```

</div><div>

**Telegram** (ไม่มีบรรทัด `to:`)

```yaml
- when:
    type: alarm
    asset: dr1
    priority: [high, medium]
  send: telegram
  text:
    th: "ร้านกาแฟ: ประตูตู้แช่นมเปิดค้าง ({asset}) ระดับ {priority}"
    en: "Cafe: milk chiller door open ({asset}), priority {priority}"
```

</div></div>

<div class="cols"><div>
<div class="think"><b>when</b> เตือนแบบไหนจึงส่ง · <b>send</b> ส่งทางไหน · <b>text</b> ข้อความที่คนอ่าน</div>
</div><div>
<div class="think"><b>คิด:</b> ทำไมเราส่งเฉพาะเตือนของ <code>dr1</code> (ประตูตู้แช่นม) ไม่ส่งทุกเตือนในร้าน</div>
</div></div>

---

## ต่อ Scene เข้ากับ relay: ลองแบบไม่ส่งจริงก่อน

1. **Scene** › **ตั้งค่า** › **AI และ API** › **API ในเครื่อง** เปิด (webhook ส่งเฉพาะตอน API เปิด)
2. **เว็บฮุก (Webhook)** › **ชื่อ** `cafe-line` · **ที่อยู่** `http://127.0.0.1:8765/hook` · เปิด **อนุญาต http ไปยังเครื่องนี้** › **เพิ่ม webhook** (หน้าถัดไป)
3. **บันทึกความลับ** ลงไฟล์ **นอก** โฟลเดอร์ cookbook-kit: ลบชื่อเดิมในช่องชื่อไฟล์ให้หมด · **Windows:** พิมพ์ `%APPDATA%\bento-scene\webhook-secret.txt` ทั้งบรรทัด · Mac/Linux: บันทึกเป็น `~/.config/bento-scene/webhook-secret.txt`

<style scoped>pre{font-size:.56em}</style>

<div class="cols"><div>

<div class="os win">Windows PowerShell</div>

```powershell
New-Item -ItemType Directory -Force "$env:APPDATA\bento-scene" | Out-Null
# บันทึกความลับในโฟลเดอร์นี้ ชื่อ webhook-secret.txt
$env:BENTO_WEBHOOK_SECRET_FILE = "$env:APPDATA\bento-scene\webhook-secret.txt"
python -m bento_cookbook relay --routes my-routes.yaml --dry-run
```

</div><div>

<div class="os">macOS · Linux</div>

```bash
export BENTO_WEBHOOK_SECRET_FILE=~/.config/bento-scene/webhook-secret.txt
python3 -m bento_cookbook relay --routes my-routes.yaml --dry-run
```

</div></div>


4. **รีเซ็ตระบบ** › กด **ลืมปิดประตูตู้แช่นมใต้บาร์** › ควรเห็นข้อความที่<i>จะ</i>ส่ง (token ไม่ถูกพิมพ์ออกมา)

```text
line would send:                      (Telegram ขึ้น telegram would send:)
   POST .../v2/bot/message/push
   Authorization: Bearer <LINE_CHANNEL_TOKEN>
   {"to": "<LINE_TO>", "messages": [{"type": "text", "text": "ร้านกาแฟ: ประตู..."}]}
route 1 -> line: ok
```


---

## เว็บฮุก: ใส่ชื่อก่อนกดเพิ่ม

<div style="text-align:center"><img src="img/v2/mvp1_K_webhook_name.webp" alt="ฟอร์มเว็บฮุกของ BENTO Scene ช่องชื่อ cafe-line ที่อยู่ เมื่อ สัญญาณเตือนทุกระดับ ของอุปกรณ์ ทุกอุปกรณ์ เปิดอนุญาต http ไปยังเครื่องนี้ และปุ่ม เพิ่ม webhook" style="max-height:420px"></div>

<div class="see">ช่อง <b>ที่อยู่</b> แคบ เห็นแค่บางส่วน พิมพ์ให้ครบ <code>http://127.0.0.1:8765/hook</code> · ไม่ใส่ชื่อ จะขึ้นตัวแดง <b>ตั้งชื่อก่อน</b> ใต้ช่องที่อยู่</div>

---

## ส่ง: ดูข้อความที่ปลายทาง

<div class="cols"><div>

1. หยุด relay (Ctrl+C) แล้วรันใหม่ **ไม่ใส่** `--dry-run`
2. **รีเซ็ตระบบ** › กด **ลืมปิดประตูตู้แช่นมใต้บาร์**
3. ดูหน้าต่าง LINE จำลอง (หรือมือถือ ถ้าใช้ของจริง)

```text
received: ร้านกาแฟ: ประตูตู้แช่นมเปิดค้าง (dr1) ระดับ medium
Cafe: milk chiller door open (dr1), priority medium
```

<div class="credit">ข้อความจากการซ้อมกับ LINE จำลอง (Scene 0.8.3)</div>

</div><div>
<div class="goal"><b>ผ่านเมื่อ:</b> ได้ข้อความ <b>1 ครั้ง</b> และอธิบายได้ว่าเตือนชิ้นเดิมภายใน 30 วินาทีทำไมไม่ส่งซ้ำ</div>
<div class="tip">LINE จำลองไม่ต้องมีเน็ต · ถ้าใช้ไม่ได้ ส่งผลของ <code>--dry-run</code></div>
<div class="tip">เลิกคาบ: ปิด relay · <b>เว็บฮุก</b> แถว <code>cafe-line</code> กด <b>ลบ</b> แล้วกด <b>กดอีกครั้งเพื่อลบ</b> · ปิด <b>API ในเครื่อง</b> · reissue token (LINE) หรือ <code>/revoke</code> บอต</div>
</div></div>

---

## ทางเลือก: ดูเตือนบนหน้าจอมือถือ (ไม่ต้องมีบัญชี)

<div class="cols"><div>

<div class="os win">Windows PowerShell</div>

```powershell
python -m bento_cookbook dashboard
```

<div class="os">macOS · Linux</div>

```bash
# โฟลเดอร์ cookbook-kit
python3 -m bento_cookbook dashboard
```

1. เปิด `http://127.0.0.1:8088/` บนเครื่องนี้
2. **Scene** › **API ในเครื่อง** เปิด › โทเคน**อ่าน** › **บันทึกลงไฟล์** นอกโฟลเดอร์ kit
3. มุมมอง: **ร้านกาแฟ / Cafe** › เลือกไฟล์โทเคน › **เชื่อมต่อ**

<div class="think"><b>คิด:</b> กระดาษหมดครั้งเดียว ทำไมขึ้น 3 รายการ (<code>counter</code> <code>pr1</code> <code>qd1</code>)</div>
<div class="tip">หน้านี้อ่านอย่างเดียว · ปิดแท็บหรือกด <i>Forget token</i> แล้วโทเคนหาย</div>
</div><div>
<img src="img/v2/ai/dashboard_mvp1.webp" alt="หน้าจอสัญญาณเตือนมุมมอง ร้านกาแฟ / Cafe" style="max-height:440px">
<div class="credit">ภาพจาก Scene จริงตอนซ้อม เหตุ กระดาษใบเสร็จหมด</div>
</div></div>

