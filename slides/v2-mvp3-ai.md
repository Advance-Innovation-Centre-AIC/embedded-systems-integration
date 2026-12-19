---
marp: true
theme: default
paginate: true
header: "[หน้าหลักคอร์ส](../index.html#s10)"
title: "MVP 3 เครื่องจักรโรงงาน · AI อ่าน Scene และส่งข้อความเตือน · Embedded Systems Integration"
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

<span class="when">คาบ 9 · ช่วง AI อ่าน Scene (15 นาที)</span>

# MVP 3 เครื่องจักร: ถาม agent ในเครื่องว่าเครื่องอัดเป็นอะไร

<div class="lead">ทางเลือกสำหรับคนที่ไม่มีบัญชี AI · ระบบนี้ไม่มีข้อมูลคน จึงกดอนุญาตครั้งเดียว</div>

<div class="tip">ใช้ <b>Codex</b> ต่อผ่าน MCP ต้องใช้ Scene <b>0.8.4</b> ขึ้นไป</div>

---

## ทำให้น้ำมันใกล้ร้อน แล้วถาม

<div class="cols"><div>

1. **Scene** เปิด **ส่วนเครื่องจักรโรงงาน** ตัวทางการ (สำเนาที่บันทึกเองจะถามเรื่องข้อมูลคนอีกชั้น)
2. **ตั้งค่า** › **การเชื่อมต่อ** › **ความปลอดภัย** › **เปิดเซิร์ฟเวอร์ Modbus ของระบบนี้**
3. รีจิสเตอร์ PLC › สวิตช์ 0 (ปั๊ม) **เปิด** · ปล่อย E-stop
4. **เหตุขัดข้อง** › **น้ำมันไฮดรอลิกใกล้ร้อนเกิน** › ความเร็ว **×60**
5. เปิด **ให้ AI อ่านข้อมูลจาก Scene** › หน้าต่าง **เปิดผู้ช่วย AI (MCP)** กด **อนุญาต** (ปุ่มที่เลือกไว้คือ **ไม่อนุญาต**) แล้วรัน agent

```text
เครื่องอัดมีเตือนอะไรอยู่ตอนนี้
```

<div class="tip">รัน agent <span class="os win">Windows PowerShell</span> <code>python local_agent.py --chat</code><br><span class="os">macOS · Linux</span> <code>python3 local_agent.py --chat</code></div>

</div><div>
<img src="img/v2/ai/scene_mvp3.webp" alt="Scene ส่วนเครื่องจักรโรงงาน เครื่องอัดไฮดรอลิกมีกรอบเตือน">
<div class="tip">ใช้ <b>ใกล้ร้อนเกิน</b> ไม่ใช่ "ร้อนเกิน" ซึ่งใช้เวลาราว 92 นาทีในฟาร์มจำลอง</div>
</div></div>

---

## คำตอบจริงจากการซ้อม

```text
AI: มีเตือน: เครื่องอัดไฮดรอลิก 100 ตัน (ระดับความสำคัญ: ปานกลาง)
มีเหตุขัดข้อง: น้ำมันไฮดรอลิกใกล้ร้อนเกิน (เป็นสถานะที่เปิดอยู่)
เตือนตาม Scene (1): เครื่องอัดไฮดรอลิก 100 ตัน (PR-1)
เหตุขัดข้องที่เปิดอยู่ตาม Scene (1): น้ำมันไฮดรอลิกใกล้ร้อนเกิน
```

<div class="goal">เทียบกับแถบเตือนของ Scene · ถ้าเปิดปั๊มจนน้ำมันร้อนต่อ จะมีเตือน<b>ชุดต้นกำลังไฮดรอลิก</b>เพิ่มอีกรายการ</div>
<div class="think"><b>คิด:</b> AI อ่าน "เตือน" และ "เหตุขัดข้อง" คนละชุด สองอย่างต่างกันอย่างไร</div>

---

## ทางเลือก: ต่อ AI ตัวอื่นผ่าน MCP (ต้องมีบัญชีของบริการนั้น)

ขั้นต่อทั้งหมดอยู่ใน <a href="v2-mvp1-ai.html#7">สไลด์ AI ของ MVP 1 หน้า 7</a> · ภาพทีละขั้น: <a href="v2-prep-ai.html">สไลด์เตรียมเครื่อง</a> ส่วน ข

**ตัวอย่าง Codex:** ต่อท้ายไฟล์ `config.toml` ของ Codex (Mac: `~/.codex/config.toml`) ด้วยข้อความจากปุ่ม**คัดลอก** แล้วเปิด `codex` จากโฟลเดอร์ว่าง

<img src="img/v2/ai/prep_mcp_codex_file.webp" alt="ไฟล์ config.toml มีบล็อก mcp_servers.bento-scene" style="max-height:105px">

ต่อแล้วเปิดระบบของวันนี้ ถาม **1 คำถาม** และตรวจคำตอบกับจอ Scene:

```text
เครื่องอัดมีเตือนอะไรอยู่ตอนนี้
```

<div class="think">ระบบทางการนี้ไม่มีข้อมูลคน เปิดสวิตช์ให้อ่านอย่างเดียวพอ</div>
<div class="warn">สิ่งที่ AI อ่านจะถูกส่งไปยังบริการนั้น (นอกประเทศ) ใช้กับระบบจำลองเท่านั้น · Claude Code และ Codex: เปิดจาก<b>โฟลเดอร์ว่าง</b> ใน terminal ที่<b>ไม่มี token</b></div>

---

<!-- _class: sec -->

<div class="phone">ดูบนมือถือ: หมุนจอแนวนอน หรือเปิดบนโน้ตบุ๊ก</div>

<span class="when">คาบ 10 · 1:55–2:15 (20 นาที)</span>

# น้ำมันเกิน 63 °C ส่งข้อความหาช่างซ่อม

<div class="lead">สูตร <code>r3-press-oil-hot</code> เป็นสคริปต์ 33 บรรทัด อ่านค่าอุณหภูมิเองจาก Local API · ระดับ 2 ของ cookbook</div>

---

## ให้สคริปต์อ่าน Scene ได้

<style scoped>section{font-size:23px} pre{font-size:.66em}</style>

1. **Scene** › **ตั้งค่า** › **AI และ API** › **API ในเครื่อง** เปิด › โทเคน**อ่าน** › **บันทึกลงไฟล์** นอกโฟลเดอร์ cookbook-kit (Windows พิมพ์ <code>%APPDATA%\bento-scene\token.txt</code> ลงช่องชื่อไฟล์ · Mac/Linux <code>~/.config/bento-scene/token.txt</code>) ใช้ต่อจาก MVP ก่อนได้)
2. terminal ที่โฟลเดอร์ cookbook-kit · Scene ต้องเปิดระบบโรงงานอยู่ (ระบบอื่นจะหยุดด้วย `404`)

<div class="os win">Windows PowerShell</div>

```powershell
New-Item -ItemType Directory -Force "$env:APPDATA\bento-scene" | Out-Null
# บันทึกโทเคนในโฟลเดอร์นี้ ชื่อ token.txt
$env:BENTO_SCENE_TOKEN_FILE = "$env:APPDATA\bento-scene\token.txt"
python -m bento_cookbook doctor
python -m bento_cookbook run r3-press-oil-hot --dry-run
```

<div class="os">macOS · Linux</div>

```bash
export BENTO_SCENE_TOKEN_FILE=~/.config/bento-scene/token.txt
python3 -m bento_cookbook doctor
python3 -m bento_cookbook run r3-press-oil-hot --dry-run
```


3. ทำให้น้ำมันร้อนเกิน 63 °C: **ตั้งค่า** › **การเชื่อมต่อ** › **ความปลอดภัย** เปิดเซิร์ฟเวอร์ Modbus › **แผงช่าง** › **รีจิสเตอร์ PLC** › **สวิตช์** › **ปั๊มเปิด** (Coil 0) = 1 › **×60** › **เหตุขัดข้อง** › **น้ำมันไฮดรอลิกร้อนเกิน** (ไม่ใช่ "ใกล้ร้อนเกิน") › รอราว 1.5 นาที
4. เห็นข้อความที่<i>จะ</i>ส่ง · ทำหน้าถัดไป แล้วรันใหม่<b>ไม่ใส่</b> <code>--dry-run</code>

<div class="warn">ใช้เฉพาะโทเคน<b>อ่าน</b> (<code>bsr_</code>) ห้ามใช้โทเคนเขียน · ห้ามเปิดไฟล์โทเคนให้คนอื่นเห็น</div>

---

## เลือกช่องทาง และใส่ค่าลงข้อความ

<style scoped>section{font-size:22px} pre{font-size:.66em} .tip,.think{font-size:.85em;margin:4px 0}</style>

<div class="cols"><div>

`routes.yaml` ของสูตรส่งไป **LINE** และ **Google Sheets** · ลบกติกา `sheets` ถ้าไม่มี แล้วเติม `({value} °C)` ท้ายข้อความ

```yaml
- when:
    type: alarm
    reason: oil_temp
  send: line
  to: env:LINE_TO_MAINTENANCE_GROUP
  text:
    th: "น้ำมันไฮดรอลิกเครื่องอัดร้อนเกิน 63 °C ตรวจสอบด่วน ({value} °C)"
    en: "Press hydraulic oil above 63 C, please check now ({value} C)"
```

</div><div>
<div class="tip"><b>ทางผ่าน: LINE จำลอง</b> ตั้งเหมือนคาบ 5 แล้วเพิ่ม<br><span class="os win">Windows PowerShell</span> <code>$env:LINE_TO_MAINTENANCE_GROUP = 'test'</code><br><span class="os">macOS · Linux</span> <code>export LINE_TO_MAINTENANCE_GROUP=test</code></div>
<div class="tip"><b>LINE จริง (ไม่บังคับ):</b> token ตามคาบ 5 และใส่ ID ผู้รับใน <code>LINE_TO_MAINTENANCE_GROUP</code> · <code>cookbook-kit/docs/line-setup</code></div>
<div class="tip"><b>ใช้ Telegram:</b> <code>send: telegram</code> ลบบรรทัด <code>to:</code> และตั้ง token ตามคาบ 5 (ของจริง ไม่บังคับ)</div>
<div class="think"><b>งาน:</b> เปลี่ยนเกณฑ์ <code>limit</code> หรือ <code>cooldown_s</code> ใน <code>scene.json</code> แล้วอธิบายว่าข้อความเปลี่ยนอย่างไร</div>
<div class="think"><b>คิด:</b> ทำไมเรื่องนี้ใช้ relay แบบคาบ 5 ไม่ได้ ต้องใช้สคริปต์</div>
</div></div>

---

## ผ่านเมื่อ

```text
น้ำมันไฮดรอลิกเครื่องอัดร้อนเกิน 63 °C ตรวจสอบด่วน (63.1 °C)
Press hydraulic oil above 63 C, please check now (63.1 C)
```

<div class="credit">ข้อความจากการซ้อมกับ LINE จำลอง · ส่งเข้า LINE จำลองก็ผ่าน</div>
<div class="goal">ได้ข้อความที่มี<b>ค่าอุณหภูมิ</b> 1 ครั้ง · อธิบายได้ว่าทำไมต้องมีช่วงพักก่อนส่งซ้ำ (<code>cooldown</code>)</div>
<div class="tip">เลิกคาบ: หยุดสคริปต์ · ปิด API ในเครื่อง · ออกโทเคนใหม่ (โทเคนเก่าใช้ไม่ได้ทันที)</div>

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
3. มุมมอง: **โรงงาน / Factory** › เลือกไฟล์โทเคน › **เชื่อมต่อ**

<div class="think"><b>คิด:</b> รายการไหนช่างต้องไปก่อน จอบอกแค่รหัสอุปกรณ์ จะทำให้คนอ่านเข้าใจกว่านี้ได้อย่างไร</div>
<div class="tip">หน้านี้อ่านอย่างเดียว · ปิดแท็บหรือกด <i>Forget token</i> แล้วโทเคนหาย</div>
</div><div>
<img src="img/v2/ai/dashboard_mvp3.webp" alt="หน้าจอสัญญาณเตือนมุมมอง โรงงาน / Factory" style="max-height:440px">
<div class="credit">ภาพจาก Scene จริง เปิดเหตุ ไส้กรองไฮดรอลิกตัน และ สัญญาณ OSSD สองช่องไม่ตรงกัน</div>
</div></div>

