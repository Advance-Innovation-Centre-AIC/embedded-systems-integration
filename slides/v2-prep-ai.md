---
marp: true
theme: default
paginate: true
header: "[หน้าหลักคอร์ส](../index.html#s04)"
title: "เตรียมเครื่องก่อนคาบ AI และข้อความ · Embedded Systems Integration"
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
.fig{text-align:center;margin-top:.3em} .fig img{width:1120px;max-width:100%;height:500px;object-fit:contain;filter:none}
.side{display:flex;gap:22px;align-items:flex-start} .side>div:first-child{flex:1;min-width:0} .side>div:last-child{flex:0 0 46%;text-align:center}
.side img{max-height:540px;max-width:100%;filter:none;border-radius:8px}
</style>
<style>
.os{display:table;font-size:13px;line-height:1.3;font-weight:700;color:#fff;background:#546e7a;border-radius:6px 6px 0 0;padding:2px 10px;margin:6px 0 0}
span.os{display:inline-block;border-radius:6px;margin:0 3px;padding:0 8px}
.os.win{background:#0067b8} .os.all{background:#2e7d32}
.os + pre{margin-top:0;border-top-left-radius:0}
</style>

<!-- _class: sec -->

<span class="when">ทำที่บ้านก่อนคาบ 4 · ราว 1 ชั่วโมง (โหลดโมเดลราว 2.5 GB)</span>

# เตรียมเครื่อง: AI อ่าน Scene และส่งข้อความเตือน

<div class="lead">ทำครั้งเดียว ใช้ได้ทุก MVP · LINE/Telegram จริง<b>ไม่บังคับ</b> ในห้องมี LINE จำลองให้ใช้</div>

---

## ของที่ต้องมีก่อนมา

| ต้องมี | ใช้ทำอะไร |
|---|---|
| BENTO Scene ที่โค้ชแจก | ระบบจำลองและ API ในเครื่อง |
| โฟลเดอร์ `cookbook-kit` จากไฟล์ดาวน์โหลด (หน้า 4) | สคริปต์ส่งข้อความ และ LINE จำลอง |
| Python 3 | รันสคริปต์ |
| Ollama + โมเดล `qwen3:4b-instruct` (RAM ว่างราว 4 GB) | AI ในเครื่อง ไม่ส่งข้อมูลออกนอกเครื่อง |
| Codex หรือ Claude (ถ้ามีบัญชี) | AI อีกเส้นทาง · สิ่งที่ AI อ่านถูกส่งไปยังบริการนั้น |

---

<!-- _class: sec -->

<span class="when">ส่วน ก</span>

# cookbook-kit และโมเดลในเครื่อง

<div class="lead">ดาวน์โหลด cookbook-kit → PowerShell (Mac: Terminal) → Python → Ollama</div>

---

## ดาวน์โหลด cookbook-kit แล้วแตกไฟล์

1. ดาวน์โหลด [**cookbook-kit.zip**](https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/releases/download/cookbook-kit/cookbook-kit.zip)
2. **Windows:** ในโฟลเดอร์ **Downloads** คลิกขวาไฟล์ zip › **Extract All…** › **Extract** · macOS/Linux: ดับเบิลคลิกแตกไฟล์
3. เปิดโฟลเดอร์ `cookbook-kit` ที่แตกออกมา จะเห็นโฟลเดอร์ `apps`, `course`, `tools` ทันที

<div class="see"><b>ควรเห็น</b> <code>apps</code> <code>course</code> <code>tools</code> ในโฟลเดอร์ <code>cookbook-kit</code> · คำสั่งทุกข้อของ AI และข้อความเริ่มจากที่นี่</div>

---

## เปิด PowerShell ในโฟลเดอร์ cookbook-kit

<div class="play"><div style="font-size:.82em">

1. ดาวน์โหลดและแตกไฟล์ `cookbook-kit` แล้ว (หน้าก่อน)
2. เปิด **PowerShell** (Windows) หรือ **Terminal** (macOS/Linux)
3. พิมพ์ `cd ` (มีเว้นวรรค) แล้วลากโฟลเดอร์ `cookbook-kit` มาวาง กด Enter · PowerShell: ที่อยู่มีเว้นวรรคต้องอยู่ใน `"..."`
4. เช็ก Python · ยังไม่มี: [python.org/downloads](https://www.python.org/downloads/) · **Windows** (ภาพขวา): อย่ากดปุ่มใหญ่ **install manager** ให้กดลิงก์เล็กหลังคำว่า *standalone installer* · หน้าแรกของตัวติดตั้ง **ติ๊กเอง** ช่องล่างสุด **Add python.exe to PATH** ก่อนติดตั้ง (ไม่ได้ติ๊กมาให้)

<div class="os win">Windows PowerShell</div>

```powershell
python --version
# ให้ Python ตรวจใบรับรองแบบเดียวกับเบราว์เซอร์ (LINE/Telegram)
python -m pip install truststore
```

<div class="os">macOS · Linux</div>

```bash
python3 --version
```

<div class="see"><b>ควรเห็น</b> <code>Python 3.</code> ตามด้วยเลขรุ่น · Windows: <code>Successfully installed truststore</code></div>
<div class="tip">ข้อความไทยอาจมีช่องว่างแทรกระหว่างพยางค์ เป็นการแสดงผลของ Windows Terminal ข้อมูลไม่ผิด</div>

</div><div>
<div class="shot"><img src="img/v2/ai/prep_win_python_page.webp" alt="หน้า python.org/downloads บน Windows ปุ่มใหญ่ Download Python install manager และใต้ปุ่มมีลิงก์เล็ก Or get the standalone installer for Python"></div>
<div class="credit">1 · กดลิงก์เล็กใต้ปุ่มเหลือง</div>
<div class="shot" style="position:relative;display:table;margin:8px auto 0"><img src="img/v2/ai/prep_win_python_setup.webp" alt="หน้าต่างติดตั้ง Python ช่องล่างสุด Add python.exe to PATH ยังไม่ได้ติ๊ก"><span style="position:absolute;left:27.8%;top:88.2%;width:27%;height:6.8%;border:3px solid #d32f2f;border-radius:4px"></span></div>
<div class="credit">2 · ติ๊กช่องในกรอบแดง</div>
</div></div>

---

## ติดตั้ง Ollama แล้วดึงโมเดล

1. ดาวน์โหลดจาก [ollama.com/download](https://ollama.com/download) (กด **Download manually**) แล้วติดตั้ง
2. ใน PowerShell พิมพ์ (Mac/Linux: Terminal)

<div class="os all">ทุกระบบพิมพ์เหมือนกัน (Windows PowerShell · macOS · Linux)</div>

```bash
ollama pull qwen3:4b-instruct
```

3. ต้องใช้ `qwen3:4b-instruct` เท่านั้น (`qwen3:4b` เฉยๆ ช้ากว่า)

<div class="goal">ขั้นเปิดโมเดลและเช็กว่าตอบได้ อยู่ใน <a href="v2-mvp1-ai.html">สไลด์ AI ของ MVP 1</a></div>

---

## Ollama: ดาวน์โหลด

เปิด [ollama.com/download](https://ollama.com/download) เลือกระบบของคุณ · **Windows** และ Mac: กด **Download manually** (ไม่ต้องใช้คำสั่งที่หน้าเว็บขึ้นให้ก่อน)

<div class="fig"><img src="img/v2/ai/prep_ol_download.webp" alt="Ollama: ดาวน์โหลด"></div>

---

## Ollama บน Mac: ลากไปที่ Applications

**เฉพาะ Mac** (Windows ข้ามหน้านี้) · เปิดไฟล์ `Ollama.dmg` ที่ดาวน์โหลด แล้วลาก **Ollama** ไปที่ **Applications**

<div class="fig"><img src="img/v2/ai/prep_ol_drag.webp" alt="Ollama บน Mac: ลากไปที่ Applications"></div>

---

## ดึงโมเดล: รอจนขึ้น success

`ollama pull qwen3:4b-instruct` · ดาวน์โหลดราว 2.5 GB

<div class="fig"><img src="img/v2/ai/prep_ol_pull.webp" alt="ดึงโมเดล: รอจนขึ้น success"></div>

---

## เช็กว่าโมเดลตอบได้

เปิดแอป Ollama ค้างไว้ แล้วพิมพ์ตามภาพในโฟลเดอร์ `cookbook-kit` · <b>ควรเห็น</b> <code>model says:</code> ตามด้วยคำตอบ · คำสั่งของ Windows อยู่ใน <a href="v2-mvp1-ai.html#2">สไลด์ AI ของ MVP 1 หน้า 2</a>

<div class="fig"><img src="img/v2/ai/prep_ol_check.webp" alt="เช็กว่าโมเดลตอบได้"></div>

---

<!-- _class: sec -->

<span class="when">ส่วน ข</span>

# BENTO Scene: เปิดช่องให้ AI และสคริปต์

<div class="lead">ภาพจาก BENTO Scene 0.8.4 บน Linux · บน Windows และ Mac ชื่อปุ่มเหมือนกัน</div>

---

## เปิดให้ AI อ่านข้อมูลจาก Scene

**ตั้งค่า** › **AI และ API** › **ผู้ช่วย AI** › เปิดสวิตช์ **ให้ AI อ่านข้อมูลจาก Scene** · สวิตช์นี้ปิดเองทุกครั้งที่เปิด Scene ใหม่

<div class="fig"><img src="img/v2/ai/prep_scene_ai.webp" alt="เปิดให้ AI อ่านข้อมูลจาก Scene"></div>

---

## กด อนุญาต ในหน้าต่างที่เด้งขึ้น

<div class="side"><div>

Scene ถามยืนยันทุกครั้ง

กด **อนุญาต** ภายใน 2 นาที

<div class="think"><b>คิด:</b> ทำไมปุ่มที่ Scene เลือกไว้ให้คือ <b>ไม่อนุญาต</b></div>

</div><div><img src="img/v2/ai/prep_scene_allow.webp" alt="กด อนุญาต ในหน้าต่างที่เด้งขึ้น"></div></div>

---

## เปิด API ในเครื่อง

**ตั้งค่า** › **AI และ API** › **API ในเครื่อง** › เปิด **เปิด API ในเครื่อง** · สถานะขึ้น `เปิดอยู่ที่ http://127.0.0.1:…` (จดเลขพอร์ตที่ Scene ของคุณแสดง ปกติ 8090–8099)

<div class="fig"><img src="img/v2/ai/prep_scene_api.webp" alt="เปิด API ในเครื่อง"></div>

---

## บันทึกโทเคนอ่านลงไฟล์

เลื่อนลงที่ **โทเคนอ่าน** › **บันทึกลงไฟล์** · ลบชื่อเดิมในช่องชื่อไฟล์ให้หมด (Windows พิมพ์ที่อยู่เต็มตามบรรทัดล่าง · macOS/Linux พิมพ์ `token.txt`) · เก็บไว้**นอก**โฟลเดอร์ `cookbook-kit` และนอก Dropbox/OneDrive · ห้ามส่งไฟล์นี้ให้ใคร

**Windows:** ใน PowerShell พิมพ์ `New-Item -ItemType Directory -Force $env:APPDATA\bento-scene` ก่อน · หน้าต่างบันทึกอาจเปิดที่ `OneDrive\เอกสาร`: **พิมพ์ `%APPDATA%\bento-scene\token.txt` ทั้งบรรทัดลงช่องชื่อไฟล์ แล้วกด Save** · macOS/Linux: บันทึกใน `~/.config/bento-scene`

<div class="fig"><img src="img/v2/ai/prep_scene_token.webp" alt="บันทึกโทเคนอ่านลงไฟล์"></div>

---

## ต่อ AI: เลือกโปรแกรมของคุณ

หน้า **ผู้ช่วย AI** เลื่อนลงที่ **ต่อ AI กับ Scene** กดชื่อโปรแกรมที่คุณใช้

<div class="fig"><img src="img/v2/ai/prep_scene_mcp_list.webp" alt="ต่อ AI: เลือกโปรแกรมของคุณ"></div>

---

## ติดตั้ง Codex บน Windows (ถ้าจะใช้ Codex)

ไม่ต้องมี Node.js ไม่ต้องเป็นผู้ดูแล · คำสั่งนี้โหลดตัวติดตั้งจากเว็บของ OpenAI มารัน ให้คัดลอกจาก[หน้าทางการของ Codex](https://github.com/openai/codex)เท่านั้น · `ByPass` มีผลกับคำสั่งนี้คำสั่งเดียว

<div class="os win">Windows PowerShell</div>

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://chatgpt.com/codex/install.ps1 | iex"
```

1. ถาม **Start Codex now?** พิมพ์ `n` กด Enter

<div class="shot"><img src="img/v2/ai/prep_win_codex_install.webp" alt="PowerShell รันคำสั่งติดตั้ง Codex จนขึ้นว่าติดตั้งสำเร็จ และถาม Start Codex now ตอบ n" style="width:880px;max-width:100%"></div>

2. **ปิดหน้าต่าง แล้วเปิด PowerShell ใหม่** แล้วพิมพ์ `codex --version` (หน้าต่างเดิมจะขึ้น `not recognized`)

<div class="shot"><img src="img/v2/ai/prep_win_codex_version.webp" alt="PowerShell หน้าต่างใหม่ พิมพ์ codex --version แล้วขึ้นเลขรุ่น codex-cli" style="width:400px"></div>

<div class="tip">macOS/Linux: ดูคำสั่งในหน้าทางการเดียวกัน · บน Windows ขั้นหลังล็อกอินยังไม่ได้ทดสอบ</div>

---

## ต่อ Codex

กด **คัดลอก** ใต้กล่องข้อความ แล้ว<b>ต่อท้าย</b>ไฟล์ `config.toml` ของ Codex (Windows: `%USERPROFILE%\.codex\config.toml` · Mac: `~/.codex/config.toml` · ห้ามทับของเดิม) · คัดลอกจาก Scene ของคุณเอง เพราะที่อยู่โปรแกรมต่างกันในแต่ละเครื่อง · ต้องใช้ Scene 0.8.4 ขึ้นไป

<div class="fig"><img src="img/v2/ai/prep_scene_codex.webp" alt="ต่อ Codex"></div>

---

## Codex: ต่อท้ายไฟล์ config.toml

ภาพตัวอย่างบน Mac: สามบรรทัดนี้ต่อท้าย `~/.codex/config.toml` · ที่อยู่โปรแกรมของคุณมาจากปุ่ม**คัดลอก**ของ Scene

<div class="fig"><img src="img/v2/ai/prep_mcp_codex_file.webp" alt="Codex: ต่อท้ายไฟล์ config.toml"></div>

---

## ต่อ Claude Desktop

**Windows รุ่น Microsoft Store:** Settings › ค้น <code>MCP</code> › <b>Local MCP servers</b> › <b>Edit config</b> › File Explorer เลือก <code>claude_desktop_config.json</code> ไว้ › คลิกขวาไฟล์ › <b>Edit in Notepad</b><br>**macOS / รุ่นอื่น:** Settings › Developer › Edit Config<br>แล้ววางข้อความที่**คัดลอก**ไว้ข้างใน `mcpServers` (ห้ามวางทับทั้งไฟล์) แล้วเปิดแอปใหม่

<div style="display:flex;gap:14px;align-items:flex-start;justify-content:center"><img src="img/v2/ai/prep_scene_claude_desktop.webp" alt="ต่อ Claude Desktop" style="max-height:300px;max-width:34%"><img src="img/v2/ai/prep_win_claude_local_mcp.webp" alt="Claude Desktop บน Windows หน้า Local MCP servers ปุ่ม Edit config" style="max-height:300px;max-width:25%"><img src="img/v2/ai/prep_win_claude_config_file.webp" alt="File Explorer เปิดขึ้นมาโดยเลือกไฟล์ claude_desktop_config.json ไว้" style="max-height:300px;max-width:28%"><img src="img/v2/ai/prep_win_config_context_menu.webp" alt="เมนูคลิกขวาของไฟล์บน Windows มีรายการ Edit in Notepad" style="max-height:300px;max-width:17%"></div>

---

## Claude Desktop: ไฟล์หลังวางแล้ว

ภาพตัวอย่างบน Mac: <code>"bento-scene"</code> อยู่ใน <code>"mcpServers"</code> · มีตัวอื่นอยู่แล้วให้เพิ่มต่อ ห้ามลบ · บันทึก แล้วปิดเปิดโปรแกรม

<div class="fig"><img src="img/v2/ai/prep_mcp_desktop_file.webp" alt="Claude Desktop: ไฟล์หลังวางแล้ว"></div>

---

## ต่อ Claude Code

กด **คัดลอก** แล้ววางคำสั่งใน PowerShell (Mac/Linux: Terminal) · เปิด Claude Code จาก**โฟลเดอร์ว่าง** ใน terminal ที่**ไม่มี token**

<div class="fig"><img src="img/v2/ai/prep_scene_claude_code.webp" alt="ต่อ Claude Code"></div>

---

## Claude Code: ควรเห็น Added

วางคำสั่งแล้วกด Enter ควรขึ้น `Added stdio MCP server bento-scene` แล้วพิมพ์ `claude`

<div class="fig"><img src="img/v2/ai/prep_mcp_code_run.webp" alt="Claude Code: ควรเห็น Added"></div>

---

## เพิ่ม webhook: Scene ส่งเตือนมาที่เครื่องคุณ

**API ในเครื่อง** › **เว็บฮุก** › ชื่อ · ที่อยู่ `http://127.0.0.1:8765/hook` · เปิด **อนุญาต http ไปยังเครื่องนี้** › **เพิ่ม webhook** · อุปกรณ์ที่เลือกดูในสไลด์ของแต่ละ MVP

<div class="fig"><img src="img/v2/ai/prep_scene_webhook.webp" alt="เพิ่ม webhook: Scene ส่งเตือนมาที่เครื่องคุณ"></div>

---

## บันทึกความลับของ webhook

ในแถวที่เพิ่มแล้ว กด **บันทึกความลับ** · **Windows:** ลบชื่อเดิมในช่องชื่อไฟล์ให้หมด พิมพ์ `%USERPROFILE%\bento-scene-webhook-secret.txt` แล้วกด Save · macOS/Linux: บันทึกชื่อ `bento-scene-webhook-secret.txt` ไว้ที่โฟลเดอร์ home

<div class="fig"><img src="img/v2/ai/prep_scene_secret.webp" alt="บันทึกความลับของ webhook"></div>

<div class="tip">ลองเสร็จแล้ว ลบแถวที่เพิ่ม: กด <b>ลบ</b> แล้วกด <b>กดอีกครั้งเพื่อลบ</b> · แต่ละ MVP เพิ่ม webhook ของตัวเอง แถวเก่าที่ค้างทำให้ relay ขึ้น <code>rejected: bad_signature</code></div>

---

<!-- _class: sec -->

<span class="when">ส่วน ค · ไม่บังคับ</span>

# LINE จริง

<div class="lead">ต้องมี: บัญชี LINE บนมือถือ เบอร์ที่รับ SMS และอีเมล · หน้าจอของ LINE อาจเปลี่ยนได้ · ป้ายสีเหลืองคือข้อมูลของคุณเอง</div>

---

## 1 · เข้า LINE Developers Console

เปิด `https://developers.line.biz/console/` แล้ว login · ยังไม่มี provider ให้กด **Create** แล้วตั้งชื่อ

<div class="fig"><img src="img/v2/ai/prep_line_01.webp" alt="1 · เข้า LINE Developers Console"></div>

---

## 2 · สร้าง channel

กด provider ของคุณ แล้วกด **Create a new channel**

<div class="fig"><img src="img/v2/ai/prep_line_02.webp" alt="2 · สร้าง channel"></div>

---

## 3 · เลือก Messaging API

กด **Messaging API**

<div class="fig"><img src="img/v2/ai/prep_line_03.webp" alt="3 · เลือก Messaging API"></div>

---

## 4 · ไปสร้าง LINE Official Account

กด **Create a LINE Official Account** · ถ้าถูกให้ยืนยันด้วย SMS ให้ทำเอง ห้ามส่งรหัสให้ใคร

<div class="fig"><img src="img/v2/ai/prep_line_04.webp" alt="4 · ไปสร้าง LINE Official Account"></div>

---

## 5 · กรอกข้อมูลบัญชี

ชื่อบัญชี (เพื่อนจะเห็นชื่อนี้) อีเมล ประเทศ ประเภทธุรกิจ

<div class="fig"><img src="img/v2/ai/prep_line_05.webp" alt="5 · กรอกข้อมูลบัญชี"></div>

---

## 6 · อ่านข้อกำหนด แล้วกด ตกลง

หน้าตรวจสอบถัดไป ถ้ามีช่องรับข่าวสารติ๊กไว้ เอาออกได้ แล้วกดยืนยันท้ายหน้า

<div class="fig"><img src="img/v2/ai/prep_line_06.webp" alt="6 · อ่านข้อกำหนด แล้วกด ตกลง"></div>

---

## 7 · เปิด Messaging API

OA Manager › **Settings** › **Messaging API** › **Enable Messaging API** · อ่านข้อตกลงก่อนกดยอมรับ · ต้องเห็น `Status: Enabled`

<div class="fig"><img src="img/v2/ai/prep_line_07.webp" alt="7 · เปิด Messaging API"></div>

---

## 8 · กลับไปเปิด channel

กลับ Developers Console › เข้า provider › กด channel ชื่อเดียวกับบัญชี › แท็บ **Messaging API**

<div class="fig"><img src="img/v2/ai/prep_line_08.webp" alt="8 · กลับไปเปิด channel"></div>

---

## 9 · ออก token

เลื่อนลงล่างสุด **Channel access token** › **Issue** (ครั้งต่อไปชื่อ Reissue) › คัดลอก · ห้ามวางในไฟล์ แชต ภาพหน้าจอ

<div class="fig"><img src="img/v2/ai/prep_line_09.webp" alt="9 · ออก token"></div>

---

## 10 · คัดลอก Your user ID

แท็บ **Basic settings** เลื่อนลงล่างสุด คัดลอก **Your user ID** (ขึ้นต้น `U`) คือ "ส่งถึงใคร"

<div class="fig"><img src="img/v2/ai/prep_line_10.webp" alt="10 · คัดลอก Your user ID"></div>

---

## 11 · เพิ่มบัญชีของคุณเป็นเพื่อน

แท็บ **Messaging API** ใช้ LINE บนมือถือสแกน QR · ไม่เพิ่มเพื่อน ข้อความจะไม่ถึง

<div class="fig"><img src="img/v2/ai/prep_line_11.webp" alt="11 · เพิ่มบัญชีของคุณเป็นเพื่อน"></div>

---

## 12 · ใส่ค่าใน terminal (ไม่แสดงบนจอ)

ใส่ใน PowerShell (Mac/Linux: Terminal) หน้าต่างที่จะรันสคริปต์ ค่าหายเมื่อปิดหน้าต่าง

<style scoped>pre{font-size:.62em}</style>

<div class="os win">Windows PowerShell</div>

```powershell
$s = Read-Host -AsSecureString 'LINE token'
$env:LINE_CHANNEL_TOKEN = [System.Net.NetworkCredential]::new('', $s).Password
$s = Read-Host -AsSecureString 'Your user ID'
$env:LINE_TO = [System.Net.NetworkCredential]::new('', $s).Password
```

<div class="os">macOS · Linux</div>

```bash
printf 'LINE token: '; read -rs LINE_CHANNEL_TOKEN; echo; export LINE_CHANNEL_TOKEN
printf 'Your user ID: '; read -rs LINE_TO; echo; export LINE_TO
```

<div class="tip">Windows: ถ้าขึ้นคำเตือนวางหลายบรรทัด กด <b>Paste anyway</b> · วางแล้ว<b>อย่าเพิ่งกด Enter</b> พิมพ์ค่าตรงที่ถามแล้วกด <span class="kbd">Enter</span> ทีละค่า · หลังค่าสุดท้ายกด <span class="kbd">Enter</span> อีกครั้ง</div>

<div class="warn">terminal ที่มี token ห้ามรัน AI agent · token หลุด: ดูวิธีเพิกถอนใน <code>cookbook-kit/docs/line-setup/README_th.md</code></div>


---

## ได้ข้อความใน LINE แบบนี้

<div class="side"><div>

ภาพจากการทดสอบสูตรสายดึงห้องน้ำ (บ้านพักผู้สูงอายุ)

ข้อความแรกคือข้อความต้อนรับอัตโนมัติของ LINE

</div><div><img src="img/v2/ai/prep_line_12.webp" alt="ได้ข้อความใน LINE แบบนี้"></div></div>

---

<!-- _class: sec -->

<span class="when">ส่วน ง · ไม่บังคับ</span>

# Telegram จริง

<div class="lead">ทำได้บน Telegram Desktop หรือมือถือ · ป้ายสีเหลืองคือข้อมูลของคุณเอง</div>

---

## 1 · เปิดแชต @BotFather

<div class="side"><div>

ค้นหา `@BotFather` เลือกตัวที่มีเครื่องหมายถูกสีฟ้า แล้วกด **Start**

</div><div><img src="img/v2/ai/prep_tg_01.webp" alt="1 · เปิดแชต @BotFather"></div></div>

---

## 2 · สร้างบอท

<div class="side"><div>

พิมพ์ `/newbot`

</div><div><img src="img/v2/ai/prep_tg_02.webp" alt="2 · สร้างบอท"></div></div>

---

## 3 · ตั้งชื่อ แล้วรับ token

<div class="side"><div>

พิมพ์ชื่อที่แสดง แล้ว username ที่ลงท้าย `bot` · คลิก token หนึ่งครั้งคือคัดลอก

<div class="warn">ห้ามวาง token ในไฟล์ แชต ภาพหน้าจอ หรือ git</div>

</div><div><img src="img/v2/ai/prep_tg_03.webp" alt="3 · ตั้งชื่อ แล้วรับ token"></div></div>

---

## 4 · เปิดบอทของคุณ แล้วกด Start

<div class="side"><div>

กดลิงก์ `t.me/...` ที่ BotFather ส่งมา

</div><div><img src="img/v2/ai/prep_tg_04.webp" alt="4 · เปิดบอทของคุณ แล้วกด Start"></div></div>

---

## 5 · ส่งข้อความหาบอท 1 ข้อความ

<div class="side"><div>

บอททักคุณก่อนไม่ได้

</div><div><img src="img/v2/ai/prep_tg_05.webp" alt="5 · ส่งข้อความหาบอท 1 ข้อความ"></div></div>

---

## 6 · หา chat id (โฟลเดอร์ cookbook-kit)

<div class="os win">Windows PowerShell</div>

```powershell
python -m pip install truststore
$s = Read-Host -AsSecureString 'Telegram token'
$env:TELEGRAM_BOT_TOKEN = [System.Net.NetworkCredential]::new('', $s).Password
python tools/whoami_telegram.py
```

<div class="os">macOS · Linux</div>

```bash
printf 'Telegram token: '; read -rs TELEGRAM_BOT_TOKEN; echo; export TELEGRAM_BOT_TOKEN
python3 tools/whoami_telegram.py
```

<div class="tip">Windows: ถ้าขึ้นคำเตือนวางหลายบรรทัด กด <b>Paste anyway</b> · วางแล้ว<b>อย่าเพิ่งกด Enter</b> พิมพ์ค่าตรงที่ถามแล้วกด <span class="kbd">Enter</span> ทีละค่า · หลังค่าสุดท้ายกด <span class="kbd">Enter</span> อีกครั้ง</div>


<div class="see"><b>ควรเห็น</b> <code>chat id 123456789 (private)</code> แล้วตั้ง <code>TELEGRAM_CHAT_ID</code> เป็นเลขนั้น</div>

---

## ได้ข้อความใน Telegram แบบนี้

<div class="side"><div>

ในไฟล์กติกา เปลี่ยนเป็น `send: telegram` และ `to: env:TELEGRAM_CHAT_ID`

</div><div><img src="img/v2/ai/prep_tg_06.webp" alt="ได้ข้อความใน Telegram แบบนี้"></div></div>

---

## token หลุด: ออกใหม่ด้วย /revoke

<div class="side"><div>

ใน BotFather พิมพ์ `/revoke` แล้วเลือกบอท ตัวเก่าใช้ไม่ได้อีก

</div><div><img src="img/v2/ai/prep_tg_07.webp" alt="token หลุด: ออกใหม่ด้วย /revoke"></div></div>
