---
marp: true
theme: default
paginate: true
transition: fade
header: "[หน้าหลักคอร์ส](../index.html#s02)"
title: "คาบที่ 2 เปิดสนาม: Embedded Systems Integration"

---

<!-- fit-css -->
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
section pre code { white-space: pre-wrap; background:transparent; color:inherit; } section pre .hljs-comment{color:#8b949e;font-style:italic} section pre .hljs-keyword,section pre .hljs-built_in,section pre .hljs-literal{color:#ff7b72} section pre .hljs-string{color:#a5d6ff} section pre .hljs-number{color:#79c0ff} section pre .hljs-title,section pre .hljs-title.function_,section pre .hljs-section{color:#d2a8ff} section pre .hljs-meta{color:#ffa657} section pre .hljs-attr,section pre .hljs-attribute,section pre .hljs-name{color:#7ee787}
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
section.sec table.prep th, section.sec table.prep td { background:rgba(0,0,0,.28); color:#fff; border:1px solid rgba(255,255,255,.4); padding:.3em .5em; text-align:left; vertical-align:top; } section.sec table.prep th { background:rgba(0,0,0,.5); } section.sec table.prep tr { background:none; }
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
/* ---- หน้าเปิดส่วน/กิจกรรม: หลักการ ขั้นตอน เวลา ไฟล์ (รูปแบบเดียวกันทุกคาบ) ---- */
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

/* ---- ESI: กิจกรรม ระดับ โค้ช คลิป ---- */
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
.dots { margin:.35em 0 0; padding:.3em .7em; background:#fff8e1; border-left:6px solid #f9a825; border-radius:8px; font-size:.72em; line-height:1.34; }
.dots p { margin:.22em 0; } .dots code { background:#263238; color:#ffe082; border-radius:4px; padding:0 .3em; font-size:.92em; }
.dots strong { color:#e65100; }
.duo { display:grid; grid-template-columns:1fr 1fr; gap:16px; } .trio { display:grid; grid-template-columns:repeat(3,1fr); gap:12px; }
.duo figure, .trio figure { margin:0; } .duo img, .trio img { border-radius:8px; border:1px solid #cfd8dc; filter:none; width:100%; max-height:300px; object-fit:contain; background:#0d1117; }
figcaption { font-size:.52em; color:#546e7a; line-height:1.3; margin-top:.25em; }
.anim-in > * { opacity:1; }
.bespoke-marp-active .anim-in > * { animation:esi-rise .55s cubic-bezier(.2,.7,.2,1) both; }
.bespoke-marp-active .anim-in > *:nth-child(2) { animation-delay:.35s } .bespoke-marp-active .anim-in > *:nth-child(3) { animation-delay:.7s }
.bespoke-marp-active .anim-in > *:nth-child(4) { animation-delay:1.05s } .bespoke-marp-active .anim-in > *:nth-child(5) { animation-delay:1.4s } .bespoke-marp-active .anim-in > *:nth-child(6) { animation-delay:1.75s }
@keyframes esi-rise { from { opacity:0; transform:translateY(14px); } to { opacity:1; transform:none; } }
.anim.pulse { animation:esi-pulse 1.6s ease-in-out infinite; } @keyframes esi-pulse { 50% { box-shadow:0 0 0 8px rgba(26,163,154,.25); } }
@media (prefers-reduced-motion: reduce) { .bespoke-marp-active .anim-in > *, .anim.pulse { animation:none !important; } }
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
/* ---- รอบเขียนใหม่ 12-07: ด่าน ศัพท์ ถ้าไม่เห็นแบบนี้ ทางสำรอง ---- */
.ifnot { background:#fff3e0; border-left:6px solid #ef6c00; border-radius:8px; padding:.2em .7em; margin:.3em 0; font-size:.74em; color:#5d4037; }
.hasb { background:#f0faf8; border:2px dashed #00897b; border-radius:8px; padding:.2em .7em; margin:.3em 0; font-size:.74em; color:#004d40; }
.gate { list-style:none; padding:0; margin:.3em 0; font-size:.9em; }
.gate li { display:flex; gap:12px; align-items:flex-start; background:#f4f8fc; border:2px solid #124e78; border-radius:12px; padding:.35em .8em; margin:.35em 0; }
.gate li::before { content:"\2610"; font-size:1.5em; line-height:1; color:#124e78; }
.doors { display:grid; grid-template-columns:repeat(3,1fr); gap:10px; margin:.3em 0; }
.doors div { background:#f1f8e9; border-left:6px solid #7cb342; border-radius:8px; padding:.2em .6em; font-size:.66em; line-height:1.3; color:#33691e; }
.vocab { display:grid; grid-template-columns:repeat(5,1fr); gap:12px; }
.vocab .tile img { height:110px; }
.vocab .tile svg { width:100%; height:110px; background:#fff; border-radius:8px; }
.hw3 .vid { padding:6px 8px; margin:.3em 0; }
.hw3 .vid iframe { width:208px; height:117px; }
.hw3 .vid div { font-size:.62em; }
.fish4 { display:grid; grid-template-columns:repeat(4,1fr); gap:8px; }
.fish4 figure { margin:0; } .fish4 img { width:100%; max-height:175px; object-fit:contain; border-radius:6px; border:1px solid #cfd8dc; filter:none; background:#0d1117; }
</style>

<!-- _class: cover -->
<!-- _paginate: false -->

![bg right:42% contain](img/ex/hmi-elder-care-scene-basic.webp)

# คาบ 02 เปิดสนาม

## บอร์ดสองตัวของเรา กับหน้างานจริงหนึ่งที่

> **สายโซ่ของวันนี้:** เซนเซอร์ → Eva Kit → จอ → BENTO Scene

Embedded Systems Integration คาบ 2 จาก 15

---

![bg right:24% contain](img/course/rt_board_hmi-elder-care-scene-basic.webp)

## วันนี้ทำอะไร: เซนเซอร์ของ Eva ขึ้นจอ แล้วต่อเป็นสายโซ่ถึง Scene

<p><b>สายโซ่ของคอร์ส:</b> เซนเซอร์ / I/O → Eva Kit → HMI บนบอร์ด → reTerminal → Scene ของอุตสาหกรรม</p>

<p style="font-size:.86em;margin:.2em 0"><b>ทำไม</b> ตีสามที่บ่อปลา ออกซิเจนตกโดยไม่มีใครรู้จนเช้า จอที่ดีทำให้คนหน้างานรู้ทันทีโดยไม่ต้องเดินไปดู วันนี้เราเริ่มจากจอบน Eva Kit</p>

| | กิจกรรม | ควรเห็นเมื่อเสร็จ |
|---|---|---|
| <img src="img/ex/aiot-lvgl-sec3-eva-ex02-arc-gauge.webp" alt="เกจวงโค้งตามลูกบิด" style="height:40px;filter:none"> | **1 จอคือต้นไม้ของ object** Hello World แล้วให้ลูกบิดขับเกจ และแตะแผ่นสัมผัส | เกจและตัวเลขบนจอขยับตามมือเรา |
| <img src="img/steps/s02/s02-06-scene-3modes.webp" alt="ตัวช่วยตั้งค่าของ Scene การ์ดสามแบบ" style="height:40px;filter:none"> | **2 ตัวช่วยตั้งค่าของ Scene** หาว่าคาบ 1 ใช้แบบไหน | ชี้การ์ด Emulator บนเครื่องเดียวกัน ได้ |
| <img src="img/course/rt_board_hmi-elder-care-scene-basic.webp" alt="จอบ้านพักผู้สูงอายุบน reTerminal" style="height:40px;filter:none"> | **3 จอบ้านพักผู้สูงอายุ** จับคู่ reTerminal แล้วส่งลงจอ (บอร์ดมีปัญหา: Run on Emulator) | เห็นป้าย SIM และบอกได้ว่าแปลว่าอะไร |
| <img src="img/course/myscene-card.webp" alt="แท็บภารกิจของ Scene" style="height:40px;filter:none"> | **4 ภารกิจของ Scene** หลังพัก | อ่านผล ผ่าน ไม่ผ่าน ยังตัดสินไม่ได้ |

---

## วันนี้ทำอะไร: เซนเซอร์ของ Eva ขึ้นจอ แล้วต่อเป็นสายโซ่ถึง Scene (ต่อ)

<div class="timeline">
<div style="flex:10;background:#546e7a"><b>0:00</b>คลิปเพื่อน</div>
<div style="flex:15;background:#1e88e5"><b>0:10</b>เตรียมสนาม</div>
<div style="flex:20;background:#8e24aa"><b>0:25</b>ปูพื้น</div>
<div style="flex:75;background:#2e7d32"><b>0:45</b>กิจกรรม 1 → 3</div>
<div style="flex:10;background:#ff9f1c"><b>2:00</b>พัก</div>
<div style="flex:35;background:#c62828"><b>2:10</b>กิจกรรม 4 + งานรวม</div>
<div style="flex:15;background:#37474f"><b>2:45</b>สรุป</div>
</div>

<div class="doors">
<div><b>ชอบลงมือก่อน</b><br>ไปกิจกรรม 1 ได้เลย</div>
<div><b>ชอบอ่านหลักก่อน</b><br>อ่านหน้า "สี่ชิ้นของระบบ" ก่อน</div>
<div><b>ชอบดูตัวอย่างก่อน</b><br>ดูหน้า "จอแย่ vs จอดี" ก่อน</div>
</div>

<div class="shot" style="text-align:center"><img src="img/dots/s02/chain-in-scene.webp" alt="จอ Eva Kit จริง A Pot 0 % และ BENTO Scene B Knob (%) 0 ของชิ้น Your Eva Kit" style="max-height:190px"></div>

<div class="credit">ภาพจาก Eva Kit จริง (ซ้าย) และ BENTO Scene (ขวา) A Pot 0 % B Knob (%) 0 ค่าเดียวกันไปถึง Scene · ใบงาน sessions/s02-kickoff/README.md</div>

---

## ด่านของคาบ: โค้ชติ๊ก 3 ข้อ

<div class="think"><b>ด่าน 0 (ต้นคาบ)</b> โชว์เพื่อน 1 คนว่าเปิดตัวอย่างแล้วกด Program to Device ส่งลง Eva Kit ได้ (บอร์ดมีปัญหา: Run on Emulator)</div>

<ul class="gate">
<li><span><b>ด่าน 1</b> หมุนลูกบิดแล้วเกจบนจอขยับตาม และชี้บรรทัด <code>arc.value(p)</code> ในโค้ดได้ (กิจกรรม 1)</span></li>
<li><span><b>ด่าน 2</b> ชี้การ์ด <b>Emulator บนเครื่องเดียวกัน</b> ในตัวช่วยตั้งค่า แล้วบอกว่าทำไมคาบ 1 จอ Eva ขึ้น SIM (กิจกรรม 2)</span></li>
<li><span><b>ด่าน 3</b> แผ่นสายโซ่ 4 กล่องของหน้างานฉัน ทุกกล่องเขียนของจริง ไม่ใช่ "วัดค่า" ลอย ๆ (งานรวม)</span></li>
</ul>

<div class="cols">
<div>
<div class="goal"><b>แฟ้มหลักฐาน 3 ชิ้น</b><br>1. ภาพจอที่เกจขยับตามลูกบิด<br>2. บรรทัดที่แก้ใน Hello World<br>3. แผ่นสายโซ่ 4 กล่องของหน้างานฉัน</div>
</div>
<div>
<div class="shot"><img src="img/dots/s02/gauge-dots.webp" alt="เกจวงโค้ง A วงโค้งสีฟ้า B เลขเปอร์เซ็นต์กลางวง" style="max-height:150px"></div>
<div class="credit">ภาพจาก BENTO Emulator, ตัวอย่าง aiot-lvgl-sec3-eva-ex02-arc-gauge</div>

<div class="dots">

A `arc.value(p)` → วงโค้งสีฟ้ายาวตามค่า p จากลูกบิด (ภาพ A)
B `val_l.text(str(p) + "%")` → เลขเปอร์เซ็นต์กลางวง (ภาพ B)

</div>

<div class="coach"><b>ไปต่อ 1 ข้อ</b> โค้ชเขียน 1 บรรทัดในแฟ้มหลักฐาน</div>
</div>
</div>

<div class="coach"><b>ติดเกิน 5 นาที</b> ① อ่านกล่อง "ถ้าไม่เห็นแบบนี้" ท้ายหน้า ② ถามเพื่อนข้าง ๆ ③ ยกมือเรียกโค้ช<br><b>ผ่าน</b> ดูจากสิ่งที่โค้ชเห็นบนจอ คำว่า "เข้าใจแล้ว" ไม่นับ</div>

---

## คำศัพท์ 5 คำของวันนี้

<div class="vocab">
<div class="tile"><img src="img/ex/aiot-lvgl-sec3-eva-ex02-arc-gauge.webp" alt="เกจวงโค้งเป็น widget หนึ่งชิ้น"><b class="t">widget</b>ชิ้นหนึ่งบนจอ เช่น ป้าย เกจ ปุ่ม</div>
<div class="tile"><img src="img/ex/hmi-elder-care-scene-basic.webp" alt="หน้าจอทั้งหน้าของบ้านพักผู้สูงอายุ"><b class="t">screen (หน้าจอ)</b>รากของต้นไม้ ทุก widget อยู่ใต้หน้าจอ</div>
<div class="tile"><svg viewBox="0 0 200 110" role="img" aria-label="กล่องแม่ครอบกล่องลูกสองกล่อง"><rect x="20" y="12" width="160" height="86" rx="10" fill="#e3f2fd" stroke="#1e88e5" stroke-width="3"/><text x="30" y="32" font-size="14" fill="#1565c0">parent</text><rect x="36" y="44" width="56" height="40" rx="6" fill="#fff" stroke="#00897b" stroke-width="3"/><rect x="108" y="44" width="56" height="40" rx="6" fill="#fff" stroke="#00897b" stroke-width="3"/></svg><b class="t">parent (ตัวแม่)</b>ชิ้นที่ครอบชิ้นอื่น ตำแหน่งของลูกนับจากแม่</div>
<div class="tile"><img src="img/ex/dash-capsense.webp" alt="จอ CapSense ที่ตอบเมื่อแตะ"><b class="t">event</b>สิ่งที่เกิดขึ้น เช่น แตะจอ ซึ่ง <code>ui.poll()</code> ส่งให้ลูปของเรา</div>
<div class="tile"><img src="img/course/rt_board_hmi-elder-care-scene-basic.webp" alt="จอ reTerminal มีป้าย SIM มุมล่างซ้าย"><b class="t">SIM</b>ป้ายบอกว่าจอใช้ค่าจำลอง ยังไม่ได้รับค่าจาก Scene</div>
</div>

<div class="credit">ภาพจาก BENTO Emulator และจอ reTerminal จริง</div>

---

## Eva Kit คืออุปกรณ์ภาคสนาม ส่วน reTerminal คือจอหน้างาน

<div class="duo">
<figure><img src="img/guide/board_eva_th.svg" alt="Eva Kit ต่อ BENTO Scene ส่งโปรแกรมทาง USB" style="background:#fff;max-height:250px"><figcaption><b>Eva Kit</b> มีลูกบิด POTEN <code>snapshot()["pot"]</code> แผ่นสัมผัส CapSense 2 ปุ่มกับแถบ <code>snapshot()["capsense"]</code> IMU BMI270 ไมโครโฟน ปุ่ม SW2 ไฟ LED และจอสัมผัส 800x480 (<code>ui.*</code>) ส่งโปรแกรมทางสาย USB</figcaption></figure>
<figure><img src="img/guide/board_reterminal_th.svg" alt="reTerminal ต่อ BENTO Scene มี Modbus ส่งโปรแกรมด้วย PIN" style="background:#fff;max-height:250px"><figcaption><b>reTerminal</b> จอ 853x480 ติดผนังหน้างาน จับคู่กับ IDE ด้วย PIN คุยกับ PLC ด้วย Modbus TCP (คาบ 6 และ 7)</figcaption></figure>
</div>

<div class="warn">Eva Kit ไม่มีเซนเซอร์อุณหภูมิที่ Python อ่านได้ ตัวอย่างที่โชว์อุณหภูมิบน Eva ใช้ค่าจำลอง</div>

<div class="credit">ภาพบอร์ดแต่ละรุ่นจากคู่มือ BENTO Scene</div>

---

## เตรียมสนาม (1/2) เปิด BENTO IDE แล้วเลือกบอร์ด

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/prep.webp" alt="เลข 1 ช่องที่อยู่ของ Chrome เลข 2 ปุ่ม ยอมรับ ในข้อตกลง เลข 3 การ์ด PSoC Edge Eval Kit เลข 4 ปุ่มกากบาทปิดหน้า Welcome" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>Chrome</b> หรือ Edge เปิด <code>https://ide.bentoedge.com/</code></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าต่างข้อตกลง กด <b>ยอมรับ</b> (ขึ้นครั้งแรกครั้งเดียว)</span></li>
<li><span>ใน <b>BENTO IDE</b> หน้า Welcome คลิกการ์ด <b>PSoC Edge Eval Kit</b> (คือ Eva Kit ไม่ใช่การ์ดซ้ายสุด)</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>×</b> มุมขวาบนของหน้า Welcome</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> หน้าเขียนโค้ด แถบล่างซ้ายมีคำว่า <b>PSoC Edge Eval Kit</b></div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> ไม่เห็นหน้า Welcome กดปุ่ม <b>Welcome</b> ที่แถบบนสุด</div>

---

## เตรียมสนาม (2/2) ต่อบอร์ดกับ BENTO IDE

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/connect.webp" alt="เลข 1 ช่อง KitProg3 USB บน Eva Kit (ภาพจากคู่มือ Infineon KIT_PSE84_EVAL) เลข 2 ปุ่ม Connect มุมขวาบน เลข 3 แถว KitProg3 CMSIS-DAP ในหน้าต่างเลือกพอร์ต เลข 4 ปุ่ม Connect ในหน้าต่างเลือกพอร์ต" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ Chrome บน Mac (ชื่อพอร์ตบน Windows อาจต่างกัน)</div>
</div>
<div>
<ol class="steps">
<li><span>ที่บอร์ด <b>Eva Kit</b> เสียบสาย USB-C เข้าช่อง <b>KitProg3 USB</b> (มุมซ้ายบน) อีกด้านเสียบโน้ตบุ๊ก</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Connect</b> มุมขวาบน</span></li>
<li><span>ใน <b>Chrome</b> หน้าต่างเลือกพอร์ต คลิกแถว <b>KitProg3 CMSIS-DAP</b></span></li>
<li><span>ใน <b>Chrome</b> กดปุ่ม <b>Connect</b> ของหน้าต่างนั้น</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ป้ายข้างปุ่ม Connect ขึ้น <b>Connected · PSoC Edge Eval Kit</b></div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> บอร์ดมีปัญหา ใช้ <b>Run on Emulator</b> แทน · reTerminal ไม่ต้องกด Connect เสียบไฟแล้วรอหน้า BENTO · ถ้าโค้ชสั่ง Flash ทำตามขั้น Flash ในใบงาน</div>

---

## เตรียมสนาม: ทำให้ครบก่อนเริ่มกิจกรรม (ต่อ)

<div class="shot" style="text-align:center"><img src="img/steps9/s02/eva-card-clean.webp" alt="การ์ด PSoC Edge Eval Kit ในหน้า Welcome คือ Eva Kit บอร์ดที่เราเสียบสาย USB-C" style="max-height:300px"></div>
<div class="credit">ภาพจาก BENTO IDE ขยายการ์ด PSoC Edge Eval Kit (Eva Kit) จากหน้าก่อน</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> Chrome ไม่เห็นพอร์ต ให้เปลี่ยนเป็นสาย USB-C ที่ส่งข้อมูลได้ (สายชาร์จอย่างเดียวใช้ไม่ได้) จดชื่อบอร์ด <code>eva-&lt;เลขโต๊ะ&gt;</code> และ <code>ret-&lt;เลขโต๊ะ&gt;</code> ใช้เลขโต๊ะ ไม่ใช้ชื่อจริง</div>

---

<!-- _class: sec -->
<!-- nopic-ok: หน้าคั่นตอน ปูพื้นก่อนลงมือ -->

<div class="when">0:25 – 0:45 ปูพื้นก่อนลงมือ</div>

# ปูพื้นก่อนลงมือ: สี่ภาพที่ต้องมีในหัว

<div class="anim-in">
<table class="prep" style="width:100%;table-layout:fixed;border-collapse:collapse;font-size:.74em;line-height:1.3;color:#fff">
<thead><tr><th style="width:19%">ภาพ</th><th style="width:27%">โค้ชทำ (1 นาที)</th><th style="width:29%">ผู้เรียนลอง (3 นาที)</th><th style="width:25%">ได้อะไร</th></tr></thead>
<tbody>
<tr><td><b>1 ต่อจากคาบ 1</b></td><td>ทวนว่าคาบ 1 Emulator ขึ้น LIVE แต่ Eva ขึ้น SIM</td><td>เปิดไฟล์ถังน้ำของคาบ 1 หาบรรทัด <code>SCENE_IP</code> แล้วทายว่า <code>127.0.0.1</code> คือเครื่องไหน</td><td>เฉลยเองในกิจกรรม 2</td></tr>
<tr><td><b>2 สี่ชิ้นของระบบ และสายโซ่</b></td><td>ชี้สายโซ่ เซนเซอร์ → Eva → จอ → Scene</td><td>ชี้ว่าบอร์ดในมือเราอยู่กล่องไหน</td><td>รู้ว่าโปรแกรมรันอยู่ตรงไหนของระบบ</td></tr>
<tr><td><b>3 หัวใจดวงเดียว</b></td><td>รัน <code>hmi-ambient-evening</code> แตะโคมไฟ</td><td>หา วัด ตัดสิน ทำ โชว์ ในลูปเดียว</td><td>อ่านตัวอย่างไหนก็เจอโครงเดียวกัน</td></tr>
<tr><td><b>4 จอคือต้นไม้ของ object</b></td><td>ชี้ต้นไม้ข้างภาพเกจ</td><td>นับ widget บนภาพเกจ</td><td>พร้อมเริ่มกิจกรรม 1</td></tr>
</tbody></table>
<p style="font-size:.8em;margin-top:.5em">วิดีโอ IoT ดูเป็นการบ้าน</p>
</div>

---

## ต่อจากคาบ 1: Emulator ขึ้น LIVE แต่ Eva ขึ้น SIM

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/predict.webp" alt="เลข 1 บรรทัด SCENE_IP ในโปรแกรมถังน้ำ เลข 2 จอ Eva Kit ถังน้ำที่ขึ้น SIM" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO IDE และจอ Eva Kit ในคาบ 1</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> ดูภาพนี้: บรรทัด <code>SCENE_IP</code> ของโปรแกรมถังน้ำคาบ 1 (ไม่ต้องเปิดไฟล์)</span></li>
<li><span><b>จอ</b> Eva Kit ขึ้น <b>SIM</b> แต่ Emulator ขึ้น <b>LIVE</b> ทายว่า <code>127.0.0.1</code> บนบอร์ดคือเครื่องไหน จดไว้</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> บรรทัด <code>SCENE_IP</code> และคำทายที่จดไว้ (เฉลยในกิจกรรม 2)</div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> ไม่มีไฟล์ถังน้ำของคาบ 1 ขอไฟล์เฉลยจากโค้ช · ไม่ใส่รหัส Wi-Fi หรือรหัสผ่านจริงในไฟล์ที่จะแชร์</div>

---

## สี่ชิ้นของระบบ และสายโซ่ 4 ขั้น

<div class="fig">
<svg viewBox="0 0 1000 270" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:230px" role="img" aria-label="สายโซ่ เซนเซอร์ ไป Eva Kit ไป จอ ไป BENTO Scene และ Mobile App ของผู้จัดการ">
<defs><g id="s02-env"><rect x="-18" y="-12" width="36" height="24" rx="4" fill="#fff" stroke="#ef6c00" stroke-width="3"/><path d="M-18 -12 L0 2 L18 -12" fill="none" stroke="#ef6c00" stroke-width="3"/></g></defs>
<g font-size="20" font-weight="700" text-anchor="middle">
<rect x="20" y="50" width="200" height="120" rx="16" fill="#fff8e1" stroke="#f9a825" stroke-width="4"/><text x="120" y="96" fill="#8d6e00">1 เซนเซอร์</text>
<rect x="270" y="50" width="210" height="120" rx="16" fill="#e3f2fd" stroke="#1e88e5" stroke-width="4"/><text x="375" y="96" fill="#1565c0">2 Eva Kit</text>
<rect x="530" y="50" width="210" height="120" rx="16" fill="#e0f2f1" stroke="#00897b" stroke-width="4"/><text x="635" y="96" fill="#00695c">3 จอ</text>
<rect x="790" y="50" width="190" height="120" rx="16" fill="#ede7f6" stroke="#5e35b1" stroke-width="4"/><text x="885" y="96" fill="#4527a0">4 BENTO Scene</text>
</g>
<g font-size="15" fill="#37474f" text-anchor="middle">
<text x="120" y="128">ลูกบิด ปุ่ม</text><text x="120" y="150">CapSense ไมค์</text>
<text x="375" y="128">อุปกรณ์ภาคสนาม</text><text x="375" y="150">วัดและตัดสิน</text>
<text x="635" y="128">จอ Eva (LVGL)</text><text x="635" y="150">จอ reTerminal</text>
<text x="885" y="128">หน้างานจำลอง</text><text x="885" y="150">โรงงาน ฟาร์ม ...</text>
</g>
<g stroke="#90a4ae" stroke-width="4" fill="none"><path d="M222 110 H266"/><path d="M482 110 H526"/><path d="M742 110 H786"/></g>
<g fill="#90a4ae"><path d="M266 102 L278 110 L266 118 Z"/><path d="M526 102 L538 110 L526 118 Z"/><path d="M786 102 L798 110 L786 118 Z"/></g>
<rect x="600" y="205" width="380" height="50" rx="14" fill="#fff3e0" stroke="#ef6c00" stroke-width="3" stroke-dasharray="8 6"/>
<text x="790" y="237" font-size="17" font-weight="700" fill="#e65100" text-anchor="middle">Mobile App ผู้จัดการ (คาบ 12)</text>
<path d="M885 172 V203" stroke="#ef6c00" stroke-width="3" stroke-dasharray="6 5"/>
<g opacity="0"><use href="#s02-env"/><animateMotion dur="7s" repeatCount="indefinite" path="M120 30 H885" calcMode="linear"/><animate attributeName="opacity" dur="7s" repeatCount="indefinite" values="0;1;1;0" keyTimes="0;0.05;0.92;1"/></g>
</svg>
</div>

<div class="cols">
<div>
<div style="font-size:.78em;line-height:1.35">
<p><b>หน้างาน</b> คือ BENTO Scene บนโน้ตบุ๊ก มีเครื่อง ถัง ห้อง ให้บอร์ดตอบ</p>
<p><b>จอหน้างาน</b> คือ reTerminal ที่ติดผนังให้คนดูและกด</p>
<p><b>อุปกรณ์ภาคสนาม</b> คือ Eva Kit ติดใกล้เครื่อง วัดแล้วตัดสินเอง</p>
<p><b>ผู้จัดการ</b> คือ Mobile App ดูและสั่งจากที่ไกล</p>
</div>
</div>
<div class="c40">
<div class="shot"><img src="img/dots/s02/chain-board.webp" alt="BENTO Emulator A ลูกบิด POTEN อ่าน 49310 B เกจบนจอ Eva ขึ้น 75%" style="max-height:230px"></div>
<div class="credit">A ลูกบิด POTEN = กล่อง 1 B เกจบนจอ Eva = กล่อง 3 · สองส่วนตัดจากภาพเดียวกันของ BENTO Emulator ลูกบิดอ่าน 49310 (ราว 75%) เกจบนจอขึ้น 75% ตรงกัน</div>
</div>
</div>

---

## หัวใจดวงเดียว: ทุกระบบวนรอบ วัด → ตัดสิน → ทำ → โชว์

<div class="fig">
<svg viewBox="0 0 1000 120" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:120px" role="img" aria-label="ลูปเดียววนผ่าน วัด ตัดสิน ทำ โชว์">
<path d="M120 50 H885 V108 H120 Z" fill="none" stroke="#b0bec5" stroke-width="3"/>
<g font-size="22" font-weight="700" text-anchor="middle">
<rect x="30" y="10" width="180" height="70" rx="14" fill="#e3f2fd" stroke="#1e88e5" stroke-width="3"/><text x="120" y="54" fill="#1565c0">วัด</text>
<rect x="290" y="10" width="180" height="70" rx="14" fill="#f3e5f5" stroke="#8e24aa" stroke-width="3"/><text x="380" y="54" fill="#6a1b9a">ตัดสิน</text>
<rect x="550" y="10" width="180" height="70" rx="14" fill="#e8f5e9" stroke="#2e7d32" stroke-width="3"/><text x="640" y="54" fill="#1b5e20">ทำ</text>
<rect x="795" y="10" width="180" height="70" rx="14" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/><text x="885" y="54" fill="#e65100">โชว์</text>
</g>
<g><animateMotion dur="6s" repeatCount="indefinite" path="M120 108 H885 V50 H120 Z" calcMode="paced"/><circle cx="0" cy="0" r="9" fill="#124e78"/></g>
</svg>
</div>

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/heart-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง" style="max-height:200px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>หน้าต่างยามเย็น</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>Smart HMI: หน้าต่างยามเย็น</b></span></li>
</ol>
</div>
</div>

---

## หัวใจดวงเดียว: ทุกระบบวนรอบ วัด → ตัดสิน → ทำ → โชว์ (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/heart-2.webp" alt="เลข 4 ปุ่ม Open in Python เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace" style="max-height:200px"></div>
<div class="play" style="display:block"><div class="ifnot" style="font-size:.6em">ถ้าขึ้นกล่อง <b>Replace the code in the editor?</b> กดปุ่มสีม่วง <b>Open …</b> <img src="img/steps9/s02/replace-box.webp" alt="กล่องถามว่าจะแทนโค้ดในช่องไหม ปุ่มสีม่วง Open" style="height:60px;width:auto;vertical-align:middle"></div></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 3">
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
</ol>
</div>
</div>

---

## หัวใจดวงเดียว: ทุกระบบวนรอบ วัด → ตัดสิน → ทำ → โชว์ (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/heart-3.webp" alt="เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 ปุ่มโคมไฟบนจอ เลข 9 ลูป while True ในโค้ด" style="max-height:200px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>

<div class="dots" style="font-size:.6em">

`ui.poll()` → บอกว่าแตะอะไรบนจอ · `knob()` → อ่านลูกบิด · `set_lamp()` → เปลี่ยนโคมไฟบนจอและ LED · `put()` → สั่งจอเมื่อค่าเปลี่ยน

</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 6">
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>ที่<b>จอ</b> Eva Kit แตะไอคอนโคมไฟ ดูคำว่า <b>ไฟ ปิด</b> เปลี่ยน</span></li>
<li><span>ใน <b>BENTO IDE</b> หา <code>while True:</code> ใกล้ท้ายไฟล์ จับคู่ <code>ui.poll()</code> <code>knob()</code> <code>set_lamp()</code> <code>put()</code> กับ วัด ตัดสิน ทำ โชว์</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ทั้งสี่อย่างอยู่ในลูปเดียว แตะหรือหมุนเมื่อไร รอบถัดไปก็เห็นผล</div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> บอร์ดมีปัญหา: <b>Run on Emulator</b> แล้วแตะโคมไฟบนจอจำลอง</div>

---

## จอคือต้นไม้ของ object (LVGL ขั้น 1)

<div class="cols">
<div class="c45">
<div class="shot"><img src="img/dots/s02/gauge-dots.webp" alt="จอ Eva Kit A เกจวงโค้ง B เลขเปอร์เซ็นต์กลางวง" style="max-height:200px"></div>
<div class="credit">ภาพจาก BENTO Emulator, ตัวอย่าง aiot-lvgl-sec3-eva-ex02-arc-gauge</div>
<svg viewBox="0 0 460 120" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:120px" role="img" aria-label="โค้ด Python บนแกน CM33 ฝากคำสั่งให้งานวาดจอบนแกน CM55 ซึ่งแตะ LVGL งานเดียว">
<rect x="4" y="8" width="140" height="62" rx="10" fill="#e3f2fd" stroke="#1e88e5" stroke-width="3"/><text x="74" y="34" font-size="14" font-weight="700" fill="#1565c0" text-anchor="middle">โค้ด Python</text><text x="74" y="56" font-size="13" fill="#37474f" text-anchor="middle">แกน CM33</text>
<rect x="190" y="8" width="150" height="62" rx="10" fill="#e8f5e9" stroke="#2e7d32" stroke-width="3"/><text x="265" y="34" font-size="14" font-weight="700" fill="#1b5e20" text-anchor="middle">งานวาดจอ GFX</text><text x="265" y="56" font-size="13" fill="#37474f" text-anchor="middle">แกน CM55</text>
<rect x="380" y="8" width="76" height="62" rx="10" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/><text x="418" y="44" font-size="14" font-weight="700" fill="#e65100" text-anchor="middle">LVGL</text>
<g stroke="#546e7a" stroke-width="3"><path d="M146 39 H184"/><path d="M342 39 H374"/></g>
<text x="165" y="92" font-size="13" fill="#37474f" text-anchor="middle">ฝากคำสั่ง</text>
<text x="230" y="112" font-size="13" fill="#c62828" text-anchor="middle">LVGL ให้หลายงานแตะพร้อมกันไม่ได้ จึงมีงานเดียวที่แตะ</text>
</svg>
</div>
<div>
<svg viewBox="0 0 460 230" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:230px" role="img" aria-label="ต้นไม้ หน้าจอเป็นราก มีลูกคือ Panel Label Arc Label">
<rect x="150" y="6" width="160" height="44" rx="10" fill="#124e78"/><text x="230" y="34" font-size="17" font-weight="700" fill="#fff" text-anchor="middle">หน้าจอ (screen)</text>
<g stroke="#90a4ae" stroke-width="3" fill="none"><path d="M230 50 V78 H58 V100"/><path d="M230 78 H402 V100"/><path d="M172 78 V100"/><path d="M288 78 V100"/></g>
<g font-size="14" text-anchor="middle">
<rect x="6" y="100" width="104" height="54" rx="8" fill="#eceff1" stroke="#90a4ae" stroke-width="2"/><text x="58" y="124" font-weight="700">Panel</text><text x="58" y="144" fill="#546e7a">พื้นหลัง</text>
<rect x="120" y="100" width="104" height="54" rx="8" fill="#eceff1" stroke="#90a4ae" stroke-width="2"/><text x="172" y="124" font-weight="700">Label ×4</text><text x="172" y="144" fill="#546e7a">หัวเรื่อง ท้ายจอ</text>
<rect x="236" y="100" width="104" height="54" rx="8" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/><text x="288" y="124" font-weight="700">Arc</text><text x="288" y="144" fill="#546e7a">เกจ</text>
<rect x="350" y="100" width="104" height="54" rx="8" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/><text x="402" y="124" font-weight="700">Label</text><text x="402" y="144" fill="#546e7a">"50%"</text>
</g>
<text x="345" y="186" font-size="14" fill="#e65100" text-anchor="middle">กรอบส้ม = สองชิ้นที่ลูปเปลี่ยนค่า</text>
<text x="230" y="214" font-size="14" fill="#37474f" text-anchor="middle">ลูปไม่สร้างชิ้นใหม่ แก้ค่าของชิ้นเดิมเท่านั้น</text>
</svg>

```python
arc = ui.Arc(x=CX - 100, y=99, w=200, h=200, min=0, max=100, value=50,
             color=COL_ARC)          # บรรทัด 61-62: สร้างเกจ
arc.value(p)                 # บรรทัด 49: เกจ
val_l.text(str(p) + "%")     # บรรทัด 50: ป้ายกลางวง
```

<div class="dots">

A `arc.value(p)` → วงโค้งสีฟ้ายาวตามค่า p จากลูกบิด (ภาพ A)
B `val_l.text(str(p) + "%")` → เลขเปอร์เซ็นต์กลางวง (ภาพ B)

</div>

</div>
</div>

<div class="no">โมดูล <code>ui</code> ที่เราใช้สร้าง widget และเปลี่ยนค่าได้ ส่วน style, flex/grid, timer และการเลือกฟอนต์ของ LVGL ตัวเต็ม ไม่มีใน <code>ui</code> เราเรียนเป็นแนวคิดในคาบหลัง</div>

---

## LVGL ต่อจอ: จอคือต้นไม้ของ object ที่เห็นบนบอร์ดจริง

<style scoped>.think,.see,.warn{font-size:.68em}</style>

![bg right:34% contain](img/dots/s02/hello-dots.webp)

<div class="play" style="display:block">
<div class="think"><b>เทคนิค LVGL</b> <code>ui.screen()</code> เป็นราก พื้นหลัง <code>ui.Panel</code> เต็มจอเป็นชิ้นแรก แล้ว <code>ui.Label</code> ซ้อนทีละชิ้น ตำแหน่ง <code>x y</code> สี <code>color=</code> และขนาด <code>value=</code> คือ style ของแต่ละชิ้น</div>
</div>


---

<!-- _class: sec -->
<!-- nopic-ok: หน้าคั่นตอน กิจกรรมของวันนี้ -->

<div class="when">0:45 – 2:45 ลงมือ</div>

# กิจกรรมของวันนี้

<div class="flow"><b>กิจกรรม 1<br>จอคือต้นไม้ของ object</b><i>→</i><b>กิจกรรม 2<br>ตัวช่วยตั้งค่าของ Scene</b><i>→</i><b>กิจกรรม 3<br>จอ reTerminal</b><i>→</i><b>กิจกรรม 4<br>ภารกิจของ Scene</b></div>

<div class="lead">ทางหลักคือบอร์ดของเรา Eva Kit กด Program to Device และ reTerminal ใส่ BENTO PIN บอร์ดมีปัญหา: Run on Emulator ทำคนเดียวได้ทุกข้อ</div>

<div class="tip"><b>เปิดตัวอย่างทุกครั้ง</b> กด <b>Examples</b> พิมพ์ชื่อใน <b>Search examples...</b> คลิกการ์ด แล้วกด <b>Open in Python</b> ห้ามวางโค้ดลงช่องแก้โค้ดตรง ๆ (จะขึ้น <code>KeyError: picture 'mci_d0'</code>)<br>หน้าต่าง "รูปยังไม่ได้เก็บ" ที่ให้เลือก Continue แปลว่าเปิดผิดทาง กด Cancel แล้วเปิดใหม่ ถ้าขึ้น "No examples match" รอ 2 ถึง 7 วินาทีแล้วดูอีกครั้ง<br>ลิงก์ในสไลด์เปิดแท็บใหม่ที่ยังไม่ Connect งานบนบอร์ดทำในแท็บที่ขึ้น Connected สาย USB ใช้ได้ทีละแท็บ <b>Program to Device</b> ถามว่าแทนที่โปรแกรมเดิมไหม กด <b>Replace</b></div>

<div class="chal"><b>ชื่อบอร์ด</b> eva-&lt;เลขโต๊ะ&gt; <b>พัก</b> 2:00 <b>ติดขัด</b> ใบงานข้อ 8</div>

---

## กิจกรรม 1 ขั้น 1: ทายก่อนรัน Hello World แล้วนับชิ้นบนจอ

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/hello-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" style="max-height:360px"></div>
<div class="play" style="display:block"><div class="ifnot" style="font-size:.6em">ถ้าขึ้นกล่อง <b>Replace the code in the editor?</b> กดปุ่มสีม่วง <b>Open …</b> <img src="img/steps9/s02/replace-box.webp" alt="กล่องถามว่าจะแทนโค้ดในช่องไหม ปุ่มสีม่วง Open" style="height:60px;width:auto;vertical-align:middle"></div></div>
<div class="credit">ภาพจาก BENTO IDE</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>Hello World</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>01. Hello World</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 1 ขั้น 1: ทายก่อนรัน Hello World แล้วนับชิ้นบนจอ (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/hello-2.webp" alt="เลข 5 บรรทัด ui.Label ในโค้ด เลข 6 ปุ่ม Program to Device เลข 7 ปุ่ม Replace เลข 8 ปุ่ม OK ใต้ Upload Successful" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE</div>

<div class="dots" style="font-size:.6em">

`ui.Panel(...)` → พื้นน้ำเงินเต็มจอ · `ui.Label(...)` หนึ่งคำสั่ง → ข้อความหนึ่งชิ้น · `t = "Hello BUU!"` → ข้อความกลางจอ

</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> <b>ทาย</b>: นับ <code>ui.Label(</code> ในโค้ด จดว่าจอจะมีข้อความกี่บรรทัด</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
</ol>
</div>
</div>

---

## กิจกรรม 1 ขั้น 1: ทายก่อนรัน Hello World แล้วนับชิ้นบนจอ (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/hello-3.webp" alt="เลข 9 จอ Hello World เลข 10 บรรทัด Hello BUU ในโค้ด เลข 11 พิมพ์ทับคำที่เลือก เลข 12 ปุ่ม Program to Device" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE</div>

<div class="dots" style="font-size:.6em">

`ui.Panel(...)` → พื้นน้ำเงินเต็มจอ · `ui.Label(...)` หนึ่งคำสั่ง → ข้อความหนึ่งชิ้น · `t = "Hello BUU!"` → ข้อความกลางจอ

</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 8">
<li><span>ที่<b>จอ</b> Eva Kit นับข้อความ เทียบกับที่ทาย</span></li>
<li><span>ใน <b>BENTO IDE</b> บรรทัด 28 <code>t = "Hello BUU!"</code> ดับเบิลคลิกคำ <b>BUU</b></span></li>
<li><span>ใน <b>BENTO IDE</b> พิมพ์ <code>Table 07</code> (เลขโต๊ะเรา) บรรทัดต้องเป็น <code>t = "Hello Table 07!"</code></span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 1 ขั้น 1: ทายก่อนรัน Hello World แล้วนับชิ้นบนจอ (ต่อ 3)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/hello-4.webp" alt="เลข 13 ปุ่ม Replace เลข 14 ปุ่ม OK ใต้ Upload Successful" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO IDE</div>

<div class="dots" style="font-size:.6em">

`ui.Panel(...)` → พื้นน้ำเงินเต็มจอ · `ui.Label(...)` หนึ่งคำสั่ง → ข้อความหนึ่งชิ้น · `t = "Hello BUU!"` → ข้อความกลางจอ

</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 12">
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> พื้นสีน้ำเงิน ข้อความหลายบรรทัด (ในโค้ดมี 6 ป้าย แต่แถบส้มท้ายตัวอย่างทับบรรทัดที่ 4 จอจึงเห็น 5 ข้อความ ให้นับเฉพาะป้ายก่อนลูป <code>ui.poll</code>) ข้อความกลางจอเปลี่ยนตามที่แก้ TERMINAL ขึ้น <code>ex01_hello_world: done - widgets stay on screen</code></div>
</div>
</div>

---

## กิจกรรม 1 ขั้น 2: หมุนลูกบิดให้เกจบนจอขยับตาม

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/arc-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" style="max-height:360px"></div>
<div class="play" style="display:block"><div class="ifnot" style="font-size:.6em">ถ้าขึ้นกล่อง <b>Replace the code in the editor?</b> กดปุ่มสีม่วง <b>Open …</b> <img src="img/steps9/s02/replace-box.webp" alt="กล่องถามว่าจะแทนโค้ดในช่องไหม ปุ่มสีม่วง Open" style="height:60px;width:auto;vertical-align:middle"></div></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator (บนบอร์ดคือลูกบิด POTEN)</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>Arc Gauge</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>หน้าปัดวงแหวนตามลูกบิด (Arc Gauge, Eva Kit)</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 1 ขั้น 2: หมุนลูกบิดให้เกจบนจอขยับตาม (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/arc-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 ลูกบิด POTEN บน Eva Kit" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator (บนบอร์ดคือลูกบิด POTEN)</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>ที่<b>บอร์ด</b> หมุนลูกบิด <b>POTEN</b> จากซ้ายสุดไปขวาสุด</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 1 ขั้น 2: หมุนลูกบิดให้เกจบนจอขยับตาม (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/arc-3.webp" alt="เลข 9 read_raw() ในแผง OUTLINE เลข 10 บรรทัด COL_ARC เลข 11 พิมพ์ค่าใหม่ เลข 12 ปุ่ม Program to Device" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator (บนบอร์ดคือลูกบิด POTEN)</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 8">
<li><span>ใน <b>BENTO IDE</b> แผง <b>OUTLINE</b> คลิก <code>read_raw()</code> อ่านว่าค่าดิบ 0–4095 ถูกแปลงเป็น 0–100 อย่างไร</span></li>
<li><span>ใน <b>BENTO IDE</b> บรรทัด 19 <code>COL_ARC</code> ดับเบิลคลิกค่า <code>0x00BCD4</code></span></li>
<li><span>ใน <b>BENTO IDE</b> พิมพ์ <code>0x9E9E9E</code> (สีเทา)</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 1 ขั้น 2: หมุนลูกบิดให้เกจบนจอขยับตาม (ต่อ 3)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/arc-4.webp" alt="เลข 13 ปุ่ม Replace เลข 14 ปุ่ม OK ใต้ Upload Successful" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator (บนบอร์ดคือลูกบิด POTEN)</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 12">
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> เกจและเลขเปอร์เซ็นต์กลางวงขยับตามลูกบิด หลังแก้ เกจเป็นสีเทา ตัวอย่างเดิน 2 นาทีแล้วจบ</div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> บอร์ดมีปัญหา: <b>Run on Emulator</b> กด <b>HW</b> หมุน <b>POTEN</b></div>

---

## กิจกรรม 1 ขั้น 3: แตะแผ่นสัมผัส แล้วจดว่าตัวเลขไหนเปลี่ยน

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/cap-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" style="max-height:360px"></div>
<div class="play" style="display:block"><div class="ifnot" style="font-size:.6em">ถ้าขึ้นกล่อง <b>Replace the code in the editor?</b> กดปุ่มสีม่วง <b>Open …</b> <img src="img/steps9/s02/replace-box.webp" alt="กล่องถามว่าจะแทนโค้ดในช่องไหม ปุ่มสีม่วง Open" style="height:60px;width:auto;vertical-align:middle"></div></div>
<div class="credit">ภาพจาก BENTO IDE</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>Card Dashboard</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>CapSense Card Dashboard</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 1 ขั้น 3: แตะแผ่นสัมผัส แล้วจดว่าตัวเลขไหนเปลี่ยน (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/cap-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 แผ่นสัมผัส CAPSENSE บน Eva Kit" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>ที่<b>บอร์ด</b> แตะแผ่น CAPSENSE ทีละปุ่ม</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 1 ขั้น 3: แตะแผ่นสัมผัส แล้วจดว่าตัวเลขไหนเปลี่ยน (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/cap-3.webp" alt="เลข 9 โซนสัมผัส CAPSENSE บน Eva Kit เลข 10 ตัวนับ Touch Events" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO IDE</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 8">
<li><span>ที่<b>บอร์ด</b> เลื่อนนิ้วบนแถบสัมผัสจากซ้ายไปขวา</span></li>
<li><span>ที่<b>จอ</b>บอร์ด <b>ทำเอง</b>: จดว่าแตะอะไรแล้วตัวเลขไหนเปลี่ยน</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> CapSense Card มีป้าย BTN 0 BTN 1 แถบ SLIDER POSITION และตัวนับ Touch Events ที่ตอบเมื่อแตะ</div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> TERMINAL ควรขึ้น <code>Source: CapSense</code> โปรแกรมนี้ไม่หยุดเอง</div>

---

## จอแย่ vs จอดี: ออกแบบจอต่างกัน อ่านต่างกัน

<div class="duo">
<figure><img src="img/steps/s02/s02-pvg-poor.webp" alt="จอ dash-capsense ขึ้นข้อความสถานะ Released, 0 % และ Events 0 ในกรอบ ① โดยไม่มีคำบอกว่าปกติหรือไม่" style="max-height:230px"><figcaption><b>ก่อน</b> <code>dash-capsense</code> ① ขึ้นแค่สถานะดิบ (<code>Released</code>, <code>0 %</code>, <code>Events: 0</code>) คนมอง ต้องเดาเองว่าแบบนี้ปกติหรือไม่</figcaption></figure>
<figure><img src="img/steps/s02/s02-05-fish-pond.webp" alt="จอ hmi-farm-fish-pond ในกรอบ ① วงแหวนสีเขียว เลข 5.0 mg/L ตัวใหญ่ และคำว่า ปลอดภัย" style="max-height:230px"><figcaption><b>หลัง</b> <code>hmi-farm-fish-pond</code> ① วงแหวนเขียว เลขใหญ่ <code>5.0 mg/L</code> และคำว่า <b>ปลอดภัย</b> อ่านจบในครั้งเดียวโดยไม่ต้องเดา</figcaption></figure>
</div>

<div class="tip"><b>อ่านยังไง</b> สองจอนี้โชว์ค่าคนละชนิด (แผ่นสัมผัส กับออกซิเจน) เทียบกันที่วิธีออกแบบจอ ไม่ใช่ที่ตัวเลข<br><b>มูลค่าของจอ</b> คนเลี้ยงปลาในฟาร์ม SME มองจอบ่อปลาจากริมบ่อ จอที่อ่านออกซิเจนจบในครั้งเดียวทำให้รู้ทันทีว่าต้องเปิดเครื่องตีน้ำไหม ลดเวลาเดินไปอ่านและลดการสั่งผิดตอนตีสาม</div>

---

## จอแย่ vs จอดี: ออกแบบจอต่างกัน อ่านต่างกัน (ต่อ)

![bg right:30% contain](img/dots/s02/pond-color.webp)

<div style="font-size:.74em;line-height:1.35;margin:.3em 0">
<p><b>ใช้สีให้น้อยที่สุดที่ยังบอกสถานะได้</b> หลักของจอระดับ L1–L2 คือสีเด่นไว้บอกสิ่งผิดปกติ ตัวอย่างบ่อปลาข้างบนยังใช้วงสีเขียวตอนปกติ (ภาพ ①) เทียบกับหลักนี้แล้วเห็นอะไร</p>
<p><b>ระดับของจอ (การจัดของคอร์สนี้)</b> Scene ทั้งหน้างาน = L1 จอหลักของ Eva = L2 หน้าค่าเซนเซอร์หนึ่งตัว = L3 ช่อง TERMINAL = L4 ตัวเลขดิบเหมาะกับ L3 และ L4 ของช่าง ไม่ใช่จอที่คนหน้างานมองทั้งวัน</p>
</div>

<div class="think"><b>อันไหนที่โรงงาน/SME ยอมจ่าย เพราะอะไร</b><br>ลองคิดต่อ (ข้อสันนิษฐาน ไม่ใช่ข้อเท็จจริง): มองจากอีกฝั่งบ่อก็รู้ว่าออกซิเจนปกติไหม ไม่ต้องเดินไปอ่าน. เห็นด้วยไหม เพราะอะไร</div>

<div class="credit">ภาพจาก BENTO Emulator<br>ตัวเลขจากผู้ผลิต: ABB (2017) เขียนว่าผู้ควบคุมที่ใช้จอแบบ high-performance HMI มีโอกาสเห็นความผิดปกติก่อนสัญญาณเตือนมากกว่าราว 5 เท่า โดยอ้างงานวิจัยที่ไม่ระบุชื่อ</div>

---

## กิจกรรม 2 เปิดตัวช่วยตั้งค่าของ Scene แล้วหาว่าคาบ 1 ใช้แบบไหน

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/wiz-1.webp" alt="เลข 1 ปุ่ม ตั้งค่า มุมขวาบน เลข 2 เมนู การเชื่อมต่อ เลข 3 เมนู เครือข่าย" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO Scene บน Mac</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO Scene</b> กด <b>ตั้งค่า</b> มุมขวาบน</span></li>
<li><span>ใน <b>BENTO Scene</b> เมนูซ้าย กด <b>การเชื่อมต่อ</b></span></li>
<li><span>ใน <b>BENTO Scene</b> ใต้เมนูนั้น กด <b>เครือข่าย</b></span></li>
</ol>
</div>
</div>

---

## กิจกรรม 2 เปิดตัวช่วยตั้งค่าของ Scene แล้วหาว่าคาบ 1 ใช้แบบไหน (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/wiz-2.webp" alt="เลข 4 ปุ่ม ตัวช่วยตั้งค่า เลข 5 การ์ด Emulator บนเครื่องเดียวกัน" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO Scene บน Mac</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 3">
<li><span>ใน <b>BENTO Scene</b> หัวหน้าต่าง กด <b>ตัวช่วยตั้งค่า</b></span></li>
<li><span>ใน <b>BENTO Scene</b> อ่านการ์ดแรก <b>Emulator บนเครื่องเดียวกัน</b></span></li>
</ol>
</div>
</div>

---

## กิจกรรม 2 เปิดตัวช่วยตั้งค่าของ Scene แล้วหาว่าคาบ 1 ใช้แบบไหน (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/wiz-3.webp" alt="เลข 6 เส้น 127.0.0.1 ในการ์ด เลข 7 ปุ่มกากบาทปิดหน้าต่าง" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO Scene บน Mac</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 5">
<li><span>ใน <b>BENTO Scene</b> ดูเส้น <code>127.0.0.1</code> ในการ์ด: นี่คือ <b>โหมด 1</b> ที่คาบ 1 ใช้ วาดเส้นทางลงกระดาษ</span></li>
<li><span>ใน <b>BENTO Scene</b> กด <b>×</b> ปิดหน้าต่าง โดยยังไม่กด <b>เลือก</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> การ์ด ① เขียน Scene กับ Emulator อยู่ในเครื่องเดียวกัน จึงตอบได้ว่าบน Eva Kit <code>127.0.0.1</code> คือตัวบอร์ดเอง ที่นั่นไม่มี Scene จอจึงขึ้น SIM</div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> การ์ด ② <b>บอร์ดจริงใน Wi-Fi เดียวกัน</b> และ ③ <b>ห้องร่วม</b> วันนี้จำแค่ชื่อ ใช้จริงในคาบ 5 และคาบ 9</div>

---

## กิจกรรม 3 (1/2) จับคู่ reTerminal กับ BENTO IDE

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/rt-1.webp" alt="เลข 1 ปุ่ม Welcome เลข 2 ปุ่มลูกศรเลื่อนการ์ดบอร์ด เลข 3 การ์ด BENTO RPi (reTerminal) เลข 4 ปุ่ม Examples" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และจอ reTerminal ปิด PIN และชื่ออุปกรณ์ด้วยกล่องทึบ</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> กด <b>Welcome</b> ที่แถบบน</span></li>
<li><span>ใน <b>BENTO IDE</b> หน้า Welcome กดลูกศร <b>›</b> ด้านขวาของการ์ดบอร์ด</span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>BENTO RPi (reTerminal)</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b></span></li>
</ol>
</div>
</div>

---

## กิจกรรม 3 (1/2) จับคู่ reTerminal กับ BENTO IDE (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/rt-2.webp" alt="เลข 5 ช่อง Search examples เลข 6 การ์ดของตัวอย่าง เลข 7 ปุ่ม Open in Python เลข 8 ปุ่ม Program to Device" style="max-height:360px"></div>
<div class="play" style="display:block"><div class="ifnot" style="font-size:.6em">ถ้าขึ้นกล่อง <b>Replace the code in the editor?</b> กดปุ่มสีม่วง <b>Open …</b> <img src="img/steps9/s02/replace-box.webp" alt="กล่องถามว่าจะแทนโค้ดในช่องไหม ปุ่มสีม่วง Open" style="height:60px;width:auto;vertical-align:middle"></div></div>
<div class="credit">ภาพจาก BENTO IDE และจอ reTerminal ปิด PIN และชื่ออุปกรณ์ด้วยกล่องทึบ</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>บ้านพักผู้สูงอายุ</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>Smart HMI: บ้านพักผู้สูงอายุ + BENTO Scene แบบพื้นฐาน</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b></span></li>
</ol>
</div>
</div>

---

## กิจกรรม 3 (1/2) จับคู่ reTerminal กับ BENTO IDE (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/rt-3.webp" alt="เลข 9 การ์ด PIN ใน IDE เลข 10 เมนู BENTO IDE ในหน้า Settings เลข 11 ช่อง PIN from BENTO IDE บน reTerminal เลข 12 ช่อง BENTO PIN บน reTerminal" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และจอ reTerminal ปิด PIN และชื่ออุปกรณ์ด้วยกล่องทึบ</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 8">
<li><span>ใน <b>BENTO IDE</b> ดูการ์ด PIN ที่ขึ้น (หมดอายุใน 2 นาที)</span></li>
<li><span>ที่ <b>reTerminal</b> หน้า <b>Settings</b> แตะเมนู <b>BENTO IDE</b></span></li>
<li><span>ที่ <b>reTerminal</b> ใช้แป้นตัวเลขพิมพ์ PIN จากการ์ดในขั้นก่อน</span></li>
<li><span>ที่ <b>reTerminal</b> หน้าต่าง <b>Enter your BENTO PIN</b> ใส่ BENTO PIN ที่โค้ชแจ้ง</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 3 (1/2) จับคู่ reTerminal กับ BENTO IDE (ต่อ 3)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/rt-4.webp" alt="เลข 13 ปุ่ม OK บน reTerminal เลข 14 ปุ่ม Yes ใน IDE" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO IDE และจอ reTerminal ปิด PIN และชื่ออุปกรณ์ด้วยกล่องทึบ</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 12">
<li><span>ที่ <b>reTerminal</b> หน้าต่างเดิม แตะ <b>OK</b></span></li>
<li><span>ใน <b>BENTO IDE</b> การ์ด <b>Is this your board?</b> กด <b>Yes</b></span></li>
</ol>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> ก่อนเริ่ม reTerminal ต้องอยู่ Wi-Fi วงเดียวกับโน้ตบุ๊ก · PIN หมดอายุ กด <b>Program to Device</b> ใหม่ · ไม่จด BENTO PIN ลงใบงานหรือคลิป</div>

---

## กิจกรรม 3 (2/2) ดูจอบ้านพักผู้สูงอายุ แล้วหาป้าย SIM

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/rt-sim.webp" alt="เลข 1 หน้าต่าง Upload Successful เลข 2 ป้าย SIM บนจอ reTerminal" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO IDE และจอ reTerminal จริง</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> หน้าต่าง <b>Upload Successful</b> กด <b>OK</b></span></li>
<li><span>ที่<b>จอ</b> reTerminal หาป้าย <b>SIM</b> แล้วบอกเพื่อนข้าง ๆ ว่าแปลว่าอะไร</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอบ้านพักผู้สูงอายุ 20 เตียง บน Emulator คำว่า SIM ขึ้น 3 จุด (การ์ดโมเดล บรรทัดล่างซ้าย บรรทัดอุปกรณ์ล่างขวา) บน reTerminal ป้าย <b>SIM Set SCENE_IP first</b> อยู่มุมล่างซ้าย IDE ขึ้น <b>Upload Successful</b> และ <code>Checking the pictures on the board...</code></div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> <b>SIM</b> ถูกแล้วสำหรับวันนี้ ยังไม่ได้ต่อ Scene จอใช้ค่าจำลอง · บอร์ดมีปัญหา: <b>Run on Emulator</b></div>

---

## กิจกรรม 3 (2/2) กลับมาที่บอร์ด Eva Kit ก่อนทำต่อ

<!-- emu-ok: บอกล่วงหน้าว่ากิจกรรม 4 สอนโหมด 1 ต่อ Emulator เข้ากับ Scene -->

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/rt-back.webp" alt="เลข 3 ปุ่ม Welcome เลข 4 การ์ด PSoC Edge Eval Kit" style="max-height:220px"></div>
<div class="credit">ภาพจาก BENTO IDE</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 2;font-size:.62em">
<li><span>ใน <b>BENTO IDE</b> กด <b>Welcome</b> ที่แถบบน</span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>PSoC Edge Eval Kit</b> (ไม่เห็นการ์ด กดลูกศร ‹)</span></li>
</ol>
<div class="see" style="font-size:.62em"><b>ควรเห็น</b> IDE กลับเป็น PSoC Edge Eval Kit กิจกรรม 4 กด <b>Run on Emulator</b> จอจำลองจะเป็นจอ Eva Kit</div>
</div>
</div>

---

## กิจกรรม 4 (1/3) ต่อ Emulator เข้ากับบ้านโซลาร์ (วางโค้ดสำเร็จรูป 5 บรรทัด ไม่ต้องเขียนเอง)

<!-- emu-ok: สอนโหมด 1 ของ Scene ต่อ Emulator เข้ากับ Scene บนเครื่องเดียวกัน -->

<div class="tip"><b>กิจกรรมนี้ทำอะไร:</b> Emulator = บอร์ด ส่งค่าเข้า Scene = หน้างาน แล้ว Scene ตรวจว่าบอร์ดตอบถูกไหม (กล่อง 2 → 4 ของสายโซ่)</div>

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/link-1.webp" alt="เลข 1 ปุ่ม เปลี่ยนระบบ เลข 2 รายการ บ้านโซลาร์และแบตเตอรี่ เลข 3 หัวข้อ วิธีต่อบอร์ดใหม่ เลข 4 ไอคอนคัดลอกของกล่อง 5 บรรทัด" style="max-height:300px"></div>
<div class="credit">ภาพจาก BENTO Scene และ BENTO IDE</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO Scene</b> กด <b>เปลี่ยนระบบ</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO Scene</b> คลิก <b>บ้านโซลาร์และแบตเตอรี่</b></span></li>
<li><span>ใน <b>BENTO Scene</b> แผง <b>ต่อบอร์ด</b> ด้านซ้าย กด <b>▸ วิธีต่อบอร์ดใหม่</b></span></li>
<li><span>ใน <b>BENTO Scene</b> กดไอคอน <b>คัดลอก</b> ของกล่อง 5 บรรทัด</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 4 (1/3) ต่อ Emulator เข้ากับบ้านโซลาร์ (วางโค้ดสำเร็จรูป 5 บรรทัด ไม่ต้องเขียนเอง) (ต่อ 1)

<!-- emu-ok: สอนโหมด 1 ของ Scene ต่อ Emulator เข้ากับ Scene บนเครื่องเดียวกัน -->

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/link-2.webp" alt="เลข 5 ปุ่ม Examples เลข 6 ช่อง Search examples เลข 7 การ์ดของตัวอย่าง เลข 8 ปุ่ม Open in Python" style="max-height:360px"></div>
<div class="play" style="display:block"><div class="ifnot" style="font-size:.6em">ถ้าขึ้นกล่อง <b>Replace the code in the editor?</b> กดปุ่มสีม่วง <b>Open …</b> <img src="img/steps9/s02/replace-box.webp" alt="กล่องถามว่าจะแทนโค้ดในช่องไหม ปุ่มสีม่วง Open" style="height:60px;width:auto;vertical-align:middle"></div></div>
<div class="credit">ภาพจาก BENTO Scene และ BENTO IDE</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>บ้านโซลาร์</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>Smart HMI: บ้านโซลาร์ + BENTO Scene แบบพื้นฐาน (Solar home + BENTO Scene, Basic)</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 4 (1/3) ต่อ Emulator เข้ากับบ้านโซลาร์ (วางโค้ดสำเร็จรูป 5 บรรทัด ไม่ต้องเขียนเอง) (ต่อ 2)

<!-- emu-ok: สอนโหมด 1 ของ Scene ต่อ Emulator เข้ากับ Scene บนเครื่องเดียวกัน -->

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/link-3.webp" alt="เลข 9 บรรทัด 1 ถึง 6 ที่ต้องเลือก เลข 10 หลังวาง บรรทัด 1 ถึง 5 ในตัวแก้โค้ด เลข 11 ปุ่ม รันบน Emulator เลข 12 ปุ่ม Allow ในหน้าต่างขออนุญาตของ Chrome" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO Scene และ BENTO IDE</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 8">
<li><span>ใน <b>BENTO IDE</b> ลากเลือก <b>บรรทัด 1–6</b> (<code>SCENE_IP = ""</code> ถึง <code>PREFIX = "…"</code>)</span></li>
<li><span>ใน <b>BENTO IDE</b> วาง 5 บรรทัดที่คัดลอกจาก Scene (ขั้น 4) ทับ ด้วย Ctrl+V หรือ ⌘V แล้วเช็ก: บรรทัด 1 ขึ้นต้น <code>BROKER =</code> และมี <code>PREFIX</code> บรรทัดเดียว</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>▶ Run on Emulator</b></span></li>
<li><span>ใน <b>Chrome</b> หน้าต่าง <b>Access other apps and services on this device</b> กด <b>Allow</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ป้าย <b>LIVE</b> บนจอจำลอง และแผง <b>ต่อบอร์ด</b> ของ Scene ขึ้นบอร์ด <code>bento-energy-basic</code> ว่า <b>ต่ออยู่</b></div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> ยังเป็น <b>SIM</b> แปลว่ายังไม่ได้กด Allow หรือเลือกไม่ครบบรรทัด 1–6 ก่อนวาง ขั้นเต็มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/HYBRID_th.md" target="_blank">ผสมจริง + จำลอง</a> · TERMINAL ขึ้น <code>rc=5</code>: Scene ตั้งรหัสลับไว้ ทำหน้า "ถ้า Scene ไม่รับ Emulator" ถัดจากหน้ากรองหัวข้อ</div>

---


## กิจกรรม 4 (1/3) ดูเฉพาะข้อความของบอร์ด: กรองหัวข้อ

<div class="play" style="grid-template-columns:1fr 1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02a4/f1.webp" alt="เลข 1 ปุ่ม แผงช่าง" style="max-height:130px"></div>
<ol class="steps" style="counter-reset:st 0"><li><span>ใน <b>BENTO Scene</b> แถบบน กด <b>แผงช่าง</b> (แผงล่างขึ้นอยู่แล้ว ข้ามขั้นนี้)</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02a4/f2.webp" alt="เลข 2 แท็บ ค่าล่าสุดต่อหัวข้อ" style="max-height:130px"></div>
<ol class="steps" style="counter-reset:st 1"><li><span>ใน <b>BENTO Scene</b> แผง <b>ข้อความ MQTT</b> กดแท็บ <b>ค่าล่าสุดต่อหัวข้อ</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02a4/f3.webp" alt="เลข 3 ช่อง กรองหัวข้อ" style="max-height:130px"></div>
<ol class="steps" style="counter-reset:st 2"><li><span>ใน <b>BENTO Scene</b> ช่อง <b>กรองหัวข้อ</b> พิมพ์ <code>energy/gateway/status</code> แล้ว Enter</span></li></ol>
</div>
</div>
<div class="shot"><img src="img/steps9/s02a4/f4.webp" alt="A แถวเดียว ที่มา บอร์ด ข้อมูลมี board bento-energy-basic" style="max-height:170px"></div>
<div class="play" style="display:block"><div class="see" style="font-size:.7em"><b>ควรเห็น</b> เหลือแถวเดียว (A) ที่มา = <b>บอร์ด</b> ช่อง <b>ข้อมูล</b> มี <code>"board": "bento-energy-basic"</code> · เอาตัวกรองออก: <b>ล้างทั้งหมด</b></div></div>
<div class="tip" style="font-size:.64em">ไม่เห็นช่อง ข้อมูล: กดปุ่ม <b>−</b> ของรายการ <b>ทั้งหมด</b> ฝั่งซ้าย ช่องที่เน้นดูจะกว้างขึ้น</div>
<div class="credit">ภาพจาก BENTO Scene 0.7.5 ต่อกับ BENTO Emulator</div>

---


## ถ้า Scene ไม่รับ Emulator: จับคู่ BENTO IDE ครั้งเดียว

<div class="ifnot" style="font-size:.66em"><b>ถ้าเห็นแบบนี้:</b> Scene ขึ้น "… (BENTO IDE) เชื่อมต่อไม่ได้: IDE ต้องส่งรหัสเข้าร่วมหรือชื่อผู้ใช้และรหัสผ่านมาด้วย Scene ไม่รับหน้า IDE ที่ไม่มีรหัสเมื่อแชร์ในเครือข่าย" หรือจอ Emulator ค้าง <code>SIM NO BROKER</code> และ TERMINAL ขึ้น <code>CONNACK refused rc=5</code></div>
<div class="tip" style="font-size:.66em">Scene ที่ตั้งรหัสลับแล้วรับเฉพาะ IDE ที่จับคู่ เปลี่ยนกลับเป็น <b>เครื่องนี้เท่านั้น</b> ก็ยังไม่รับ · จับคู่ 1 ครั้งต่อเบราว์เซอร์ (เปลี่ยนระบบใน Scene แล้วถูกปฏิเสธอีก ให้จับคู่ใหม่)</div>

<div class="play" style="grid-template-columns:1fr 1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/pair/p01.webp" alt="เลข 1 ป้าย เครื่องนี้เท่านั้น ตั้งรหัสแล้ว" style="max-height:190px"></div>
<ol class="steps" style="counter-reset:st 0"><li><span>ใน <b>BENTO Scene</b> ใต้แถบบน กดป้าย <b>ตั้งรหัสแล้ว</b> (หรือ <b>แชร์แล้ว</b>)</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/pair/p02.webp" alt="เลข 2 ปุ่ม จับคู่ BENTO IDE" style="max-height:190px"></div>
<ol class="steps" style="counter-reset:st 1"><li><span>ใน <b>BENTO Scene</b> หน้าต่าง <b>แชร์และจับคู่</b> กด <b>จับคู่ BENTO IDE</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/pair/p03.webp" alt="เลข 3 รหัส 9 ตัว ปิดทึบ" style="max-height:190px"></div>
<ol class="steps" style="counter-reset:st 2"><li><span>ใน <b>BENTO Scene</b> ดูรหัส 9 ตัว เปิดหน้าต่างนี้ค้างไว้</span></li></ol>
</div>
</div>
<div class="credit">ภาพจากการลองจริง BENTO Scene 0.7.5 กับ BENTO IDE กล่องเทา = รหัสที่ปิดไว้</div>

---


## ถ้า Scene ไม่รับ Emulator: จับคู่ BENTO IDE ครั้งเดียว (ต่อ)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/pair/p04.webp" alt="เลข 4 ปุ่ม BENTO Scene" style="max-height:150px"></div>
<ol class="steps" style="counter-reset:st 3"><li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>BENTO Scene</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/pair/p05.webp" alt="เลข 5 ปุ่ม ใช้ 127.0.0.1" style="max-height:150px"></div>
<ol class="steps" style="counter-reset:st 4"><li><span>ใน <b>BENTO IDE</b> กด <b>ใช้ 127.0.0.1</b></span></li></ol>
</div>
</div>
<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/pair/p06.webp" alt="เลข 6 ช่องรหัส 9 ตัว" style="max-height:150px"></div>
<ol class="steps" style="counter-reset:st 5"><li><span>ใน <b>BENTO IDE</b> ช่อง <b>รหัส 9 ตัว</b> พิมพ์รหัสจากข้อ 3</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/pair/p07.webp" alt="เลข 7 ปุ่ม จับคู่ Pair" style="max-height:150px"></div>
<ol class="steps" style="counter-reset:st 6"><li><span>ใน <b>BENTO IDE</b> กด <b>จับคู่ · Pair</b></span></li></ol>
</div>
</div>
<div class="tip" style="font-size:.66em">ถ้า Chrome ขึ้นกล่องขอสิทธิ์ต่อกับเครื่องนี้ กด <b>Allow</b> · รหัสใช้ได้ 10 นาที ใช้ครั้งเดียว</div>
<div class="credit">ภาพจากการลองจริง BENTO Scene 0.7.5 กับ BENTO IDE กล่องเทา = รหัสที่ปิดไว้</div>

---


## ถ้า Scene ไม่รับ Emulator: จับคู่ BENTO IDE ครั้งเดียว (ต่อ 2)

<div class="play" style="grid-template-columns:1fr 1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/pair/p08.webp" alt="เลข 8 ปุ่ม ปิด Close" style="max-height:170px"></div>
<ol class="steps" style="counter-reset:st 7"><li><span>ใน <b>BENTO IDE</b> เมื่อขึ้น <b>จับคู่กับ … แล้ว</b> กด <b>ปิด · Close</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/pair/p09.webp" alt="เลข 9 ปุ่ม Stop" style="max-height:170px"></div>
<ol class="steps" style="counter-reset:st 8"><li><span>ใน <b>BENTO IDE</b> หัวแผง Emulator กด <b>■ Stop</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/pair/p10.webp" alt="เลข 10 ปุ่ม Run on Emulator" style="max-height:170px"></div>
<ol class="steps" style="counter-reset:st 9"><li><span>ใน <b>BENTO IDE</b> กด <b>▶ Run on Emulator</b></span></li></ol>
</div>
</div>
<!-- emu-ok: จับคู่ BENTO IDE ใช้กับ Emulator เท่านั้น -->
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> จอ Emulator ขึ้น <b>LIVE</b> และแผง <b>ต่อบอร์ด</b> ของ Scene ขึ้นบอร์ดว่า <b>ต่ออยู่</b></div></div>
<div class="credit">ภาพจากการลองจริง BENTO Scene 0.7.5 กับ BENTO IDE กล่องเทา = รหัสที่ปิดไว้</div>

---

## กิจกรรม 4 (2/3) ตัวเลขบนหน้างานมาจากไหน

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/src-1.webp" alt="เลข 1 ปุ่ม แผงช่าง เลข 2 ตัวกรอง บอร์ด แถวมาจากบอร์ด หัวข้อ energy/gateway/status เลข 3 ตัวกรอง ทั้งหมด แถวจาก Scene มีป้าย จำลอง" style="max-height:400px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.4 ต่อกับ BENTO Emulator</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO Scene</b> แถบบน กด <b>แผงช่าง</b> (แผงล่างขึ้นอยู่แล้ว ข้ามขั้นนี้)</span></li>
<li><span>ใน <b>BENTO Scene</b> แผง <b>ข้อความ MQTT</b> ด้านล่าง กดตัวกรอง <b>บอร์ด</b></span></li>
<li><span>ใน <b>BENTO Scene</b> กดตัวกรอง <b>ทั้งหมด</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> กด <b>บอร์ด</b>: ทุกแถวมาจาก <b>บอร์ด</b> หัวข้อเดียว <code>energy/gateway/status</code> ทุก 10 วินาที คือรายการเตือนและแบต % ที่ Emulator ส่ง<br>กด <b>ทั้งหมด</b>: แถว <b>Scene</b> ป้าย <b>จำลอง</b> เช่น <code>energy/meter/smk1</code> <code>energy/ac/ac4/state</code> คือค่ามิเตอร์และแอร์ที่ Scene สร้างเอง<br>โค้ดที่ส่ง: <code>watch()</code> เรียก <code>status()</code> เมื่อรายการเตือนเปลี่ยนหรือครบ 10 วินาที แล้ว <code>send()</code> ส่งไป <code>energy/gateway/status</code></div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> ตัวกรอง <b>บอร์ด</b> ว่าง รอ 10 วินาที ยังว่าง ดูป้าย <b>LIVE</b> บนจอจำลอง</div>

---

## กิจกรรม 4 (3/3) ภารกิจ: Scene ตรวจว่าบอร์ดตอบถูกไหม

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/src-2.webp" alt="เลข 1 แท็บ ภารกิจ เลข 2 การ์ดแจ้งเตือนอินเวอร์เตอร์ตัดเพราะแรงดันสูง เลข 3 ปุ่ม ▷ เริ่ม ของการ์ดเดียวกัน" style="max-height:300px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.4</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO Scene</b> แผงล่างขวา กดแท็บ <b>ภารกิจ</b></span></li>
<li><span>ใน <b>BENTO Scene</b> อ่านการ์ด <b>แจ้งเตือนอินเวอร์เตอร์ตัดเพราะแรงดันสูง</b>: ชื่อ = สิ่งที่บอร์ดต้องทำ · <b>เริ่มด้วย</b> = เหตุที่ Scene จะทำให้เกิด</span></li>
<li><span>ใน <b>BENTO Scene</b> การ์ดเดียวกัน กด <b>▷ เริ่ม</b> แล้วไม่แตะอะไร</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 4 (3/3) ภารกิจ: Scene ตรวจว่าบอร์ดตอบถูกไหม (ต่อ)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/src-3.webp" alt="อินเวอร์เตอร์ตัดขายไฟ แรงดันที่เสาไฟ 254.0 V และเลข 4 แถบผล ผ่าน" style="max-height:330px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.4 รันจริงกับ BENTO Emulator ไม่แก้โค้ด</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 3">
<li><span>ใน <b>BENTO Scene</b> แผงล่างขวา อ่านแถบผล และบรรทัดใต้แถบ</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> แรงดันกริดสูง อินเวอร์เตอร์ตัดขายไฟ บอร์ดรายงาน <code>grid_overvoltage</code> ภารกิจขึ้น <b>ผ่าน</b> (เวลาที่ใช้อาจต่างจากภาพ)</div>
<div class="tip"><b>ผ่าน</b> = บอร์ดทำครบทุกข้อ<br><b>ไม่ผ่าน</b> = บอร์ดทำไม่ครบหรือตอบผิด<br><b>ยังตัดสินไม่ได้</b> = ถูกขัดกลางทาง</div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> ขึ้น <b>ยังตัดสินไม่ได้</b> มีการแตะหรือรีเซ็ตระหว่างตรวจ กด <b>ตรวจอีกครั้ง</b></div>

---


## กิจกรรม 4 (3/3) โค้ดส่วนไหนทำให้ภารกิจผ่าน

<div class="play" style="grid-template-columns:1fr 1fr;gap:12px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02a4/c1.webp" alt="เลข 1 ช่องโค้ด" style="max-height:120px"></div>
<ol class="steps" style="counter-reset:st 0"><li><span>ใน <b>BENTO IDE</b> คลิกในช่องโค้ด</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02a4/c2.webp" alt="เลข 2 กล่องค้นหาที่เปิดขึ้น" style="max-height:120px"></div>
<ol class="steps" style="counter-reset:st 1"><li><span>ใน <b>BENTO IDE</b> กด ⌘F (Ctrl+F)</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02a4/c3.webp" alt="เลข 3 กล่องค้นหา" style="max-height:120px"></div>
<ol class="steps" style="counter-reset:st 2"><li><span>ใน <b>BENTO IDE</b> กล่องค้นหา พิมพ์ <code>def on_overvoltage</code> แล้ว Enter</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02a4/c4.webp" alt="เลข 4 สองบรรทัดใน on_overvoltage" style="max-height:120px"></div>
<ol class="steps" style="counter-reset:st 3"><li><span>ใน <b>BENTO IDE</b> อ่าน 2 บรรทัดใต้ชื่อฟังก์ชัน (ปิดกล่องค้นหาด้วย Esc)</span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see" style="font-size:.7em"><b>สายโซ่ของภารกิจนี้</b> <code>on_overvoltage()</code> จดว่าอินเวอร์เตอร์ตัด หรือแรงดันเกิน 253 V → <code>alarms()</code> ใส่ชื่อ <code>grid_overvoltage</code> → <code>status()</code> เรียก <code>send()</code> → หัวข้อ <code>energy/gateway/status</code> → ภารกิจใน Scene ขึ้น <b>ผ่าน</b></div></div>
<div class="credit">ภาพจาก BENTO IDE ตัวอย่าง Smart HMI บ้านโซลาร์ เลขบรรทัดของคุณอาจต่างเล็กน้อย</div>

---

## ต่อบอร์ดจริงเข้า Scene (มีบอร์ดในมือ) ก่อนเริ่ม: โหลด 2 อย่าง

<div class="tip" style="font-size:.7em"><b>สำหรับ Eva Kit (ลองแล้วจริง)</b> ภารกิจยังตัดสินบน Emulator ปุ่ม <b>จับคู่ BENTO IDE</b> ช่วยเฉพาะ Emulator ไม่ใช่บอร์ดจริง โน้ตบุ๊กกับบอร์ดอยู่ Wi-Fi เดียวกัน (บอร์ดยังไม่เคยต่อ Wi-Fi ดู <a href="esi-s05.html">คาบ 5</a>) · มี reTerminal ใช้ขั้นใน <a href="esi-s10.html">คาบ 10</a></div>

<div class="play" style="grid-template-columns:1fr 1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/rbp-1.webp" alt="เลข 1 ชื่อไฟล์ esi-board-live.bentoscene บนหน้า GitHub" style="max-height:170px"></div>
<ol class="steps" style="counter-reset:st 0"><li><span>ใน <b>Chrome</b> กดลิงก์ <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/esi-board-live.bentoscene" target="_blank"><b>ไฟล์ Scene</b></a></span></li></ol>
<div style="font-size:.4em;line-height:1.3;word-break:break-all;color:#555;margin:.1em 0">https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/esi-board-live.bentoscene</div>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rbp-2.webp" alt="เลข 2 ใต้ปุ่ม Download raw file" style="max-height:170px"></div>
<ol class="steps" style="counter-reset:st 1"><li><span>ใน <b>Chrome</b> หน้า GitHub กดปุ่ม <b>Download raw file</b> (ลูกศรลง ขวาสุด)</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rbp-3.webp" alt="เลข 3 หน้าต่างตัวอย่าง Eva Kit ส่งค่าจริงขึ้น BENTO Scene" style="max-height:230px"></div>
<ol class="steps" style="counter-reset:st 2"><li><span>ใน <b>Chrome</b> กดลิงก์ <a href="https://ide.bentoedge.com/?example=esi-eva-board-to-scene" target="_blank"><b>โปรแกรม Eva</b></a> (รอโหลดราว 15 วินาที)</span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> ไฟล์ <code>esi-board-live.bentoscene</code> (ราว 17 KB) อยู่ใน Downloads และแท็บ BENTO IDE เปิดหน้าต่างตัวอย่างค้างไว้ (ถ้ามีหน้าข้อตกลง กดยอมรับก่อน)</div></div>
<div class="credit">ภาพจาก BENTO IDE และ GitHub ถ่ายจริง กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene (มีบอร์ดในมือ) ก: เปิดระบบ แล้วแชร์ในเครือข่าย


<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/rb-open.webp" alt="เลข 1 เมนู เปิด… ใต้ปุ่ม ไฟล์" style="max-height:220px"></div>
<ol class="steps" style="counter-reset:st 0"><li><span>ใน <b>BENTO Scene</b> กด <b>⌘O</b> (Windows: <b>Ctrl+O</b>) หรือเมนู <b>ไฟล์</b> › <b>เปิด…</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-02.webp" alt="เลข 2 ปุ่ม Open" style="max-height:220px"></div>
<ol class="steps" style="counter-reset:st 1"><li><span>ใน <b>BENTO Scene</b> หน้าต่างเลือกไฟล์ โฟลเดอร์ <b>Downloads</b> เลือก <code>esi-board-live.bentoscene</code> กด <b>Open</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> ระบบชื่อ บอร์ดจริงในซีน มีชิ้น Eva Kit และ reTerminal</div></div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene (มีบอร์ดในมือ) ก: เปิดระบบ แล้วแชร์ในเครือข่าย (ต่อ)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-03.webp" alt="เลข 3 ลิงก์ ตั้งค่าความปลอดภัย" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 2"><li><span>ใน <b>BENTO Scene</b> แผงซ้าย กล่องเหลือง กด <b>ตั้งค่าความปลอดภัย</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-04.webp" alt="เลข 4 แท็บ เครือข่าย" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 3"><li><span>ใน <b>BENTO Scene</b> หน้าตั้งค่า รายการซ้าย กด <b>เครือข่าย</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> หน้า ความปลอดภัย แล้วหน้า เครือข่าย</div></div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene (มีบอร์ดในมือ) ก: เปิดระบบ แล้วแชร์ในเครือข่าย (ต่อ 2)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-05.webp" alt="เลข 5 ตัวเลือก ทุกเครื่องในเครือข่าย" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 4"><li><span>ใน <b>BENTO Scene</b> หน้าตั้งค่า เลื่อนลง เลือก <b>ทุกเครื่องในเครือข่าย</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-06.webp" alt="เลข 6 ปุ่มบันทึกและเริ่มใหม่" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 5"><li><span>ใน <b>BENTO Scene</b> หน้าตั้งค่า กด <b>บันทึกและเริ่มโบรกเกอร์กับ PLC ใหม่</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> ตัวเลือก ทุกเครื่องในเครือข่าย ถูกเลือก แล้วมีกล่องให้ตั้งรหัสลับ</div></div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene (มีบอร์ดในมือ) ก: เปิดระบบ แล้วแชร์ในเครือข่าย (ต่อ 3)

<div class="play" style="grid-template-columns:1fr 1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-07.webp" alt="เลข 7 ช่องรหัสลับ" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 6"><li><span>ใน <b>BENTO Scene</b> กล่องกลางจอ ช่อง <b>รหัสลับ</b> พิมพ์รหัสลับของเรา (12 ตัวขึ้นไป)</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-08.webp" alt="เลข 8 ช่องพิมพ์ซ้ำ" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 7"><li><span>ใน <b>BENTO Scene</b> ช่อง <b>พิมพ์ซ้ำ</b> พิมพ์รหัสเดิมอีกครั้ง</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-09.webp" alt="เลข 9 ปุ่ม ตั้งรหัสลับและล็อกเลย" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 8"><li><span>ใน <b>BENTO Scene</b> กล่องเดียวกัน กด <b>ตั้งรหัสลับและล็อกเลย</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> กล่อง แชร์ในเครือข่ายนี้เลยไหม</div></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.4 (ภาพ 9 จากการลองจริงบน Eva Kit) กล่องดำ = ข้อมูลที่ปิดไว้</div>

<div class="tip" style="font-size:.64em"><b>จากนี้ Emulator ต้องจับคู่ BENTO IDE ก่อน 1 ครั้งต่อเบราว์เซอร์</b> (เมื่อ Scene ไม่รับ ทำหน้า "ถ้า Scene ไม่รับ Emulator" ในกิจกรรม 4)</div>

---

## ต่อบอร์ดจริงเข้า Scene (มีบอร์ดในมือ) ก: เปิดระบบ แล้วแชร์ในเครือข่าย (ต่อ 4)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-10.webp" alt="เลข 10 ปุ่ม แชร์ตอนนี้" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 9"><li><span>ใน <b>BENTO Scene</b> กล่องกลางจอ กด <b>แชร์ตอนนี้</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-11.webp" alt="เลข 11 ปุ่มปิดหน้าตั้งค่า" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 10"><li><span>ใน <b>BENTO Scene</b> หน้าตั้งค่า มุมขวาบน กด <b>×</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> แถบบนขึ้น แชร์แล้ว · เฉพาะที่จับคู่</div></div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene (มีบอร์ดในมือ) ข: จับคู่บอร์ด

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-12.webp" alt="เลข 12 ป้าย แชร์แล้ว" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 11"><li><span>ใน <b>BENTO Scene</b> แถบบน กด <b>แชร์แล้ว · เฉพาะที่จับคู่</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-13.webp" alt="เลข 13 ปุ่ม จับคู่บอร์ด" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 12"><li><span>ใน <b>BENTO Scene</b> กล่อง แชร์และจับคู่ กด <b>จับคู่บอร์ด</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> กล่อง จับคู่บอร์ด</div></div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene (มีบอร์ดในมือ) ข: จับคู่บอร์ด (ต่อ)

<div class="warn">บทบาท <b>เกตเวย์</b> ใช้ไม่ได้ Scene จะตัดการเชื่อมต่อบอร์ด</div>

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-14.webp" alt="เลข 14 ช่องชื่อบอร์ด" style="max-height:220px"></div>
<ol class="steps" style="counter-reset:st 13"><li><span>ใน <b>BENTO Scene</b> ช่อง <b>ชื่อบอร์ด</b> พิมพ์ <code>bento-eva-board</code> (ต้องตรงกับ <code>CLIENT</code> ในโปรแกรม)</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-15.webp" alt="เลข 15 ช่องบทบาทเลือกผู้ควบคุม" style="max-height:220px"></div>
<ol class="steps" style="counter-reset:st 14"><li><span>ใน <b>BENTO Scene</b> ช่อง <b>บทบาท</b> เลือก <b>ผู้ควบคุม (สั่งงานได้)</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> ชื่อ bento-eva-board บทบาท ผู้ควบคุม</div></div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene (มีบอร์ดในมือ) ข: จับคู่บอร์ด (ต่อ 2)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-16.webp" alt="เลข 16 ช่องติ๊กหัวข้อของบอร์ด" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 15"><li><span>ใน <b>BENTO Scene</b> กรอบหัวข้อ ติ๊ก <code>esi/eva1/state</code></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-17.webp" alt="เลข 17 ปุ่ม สร้างรหัส" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 16"><li><span>ใน <b>BENTO Scene</b> มุมล่างของกล่อง กด <b>สร้างรหัส</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> รหัสใช้ครั้งเดียว กับเวลานับถอยหลัง 10 นาที ห้ามถ่ายหรือส่งต่อรหัส</div></div>
<div class="ifnot" style="font-size:.72em"><b>ถ้าไม่เห็นแบบนี้:</b> หน้าต่างรหัสปิดก่อนพิมพ์รหัสในข้อ 28 เสร็จ (รุ่น 0.7.4 ปิดเมื่อคลิกนอกหน้าต่าง) ให้ทำข้อ 12–17 ใหม่ (กด จับคู่บอร์ด › สร้างรหัส)</div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene (มีบอร์ดในมือ) ค: เปิดโปรแกรมใน BENTO IDE

<div class="tip" style="font-size:.72em">ค้นใน <b>Examples</b> แล้วขึ้น 0 examples แปลว่าเลือกบอร์ดอื่นอยู่ ใช้ลิงก์ในก่อนเริ่มจะเปิดได้เลย</div>

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/rbi-18.webp" alt="เลข 18 ปุ่ม Open in Python" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 17"><li><span>ใน <b>BENTO IDE</b> แท็บจากก่อนเริ่ม ข้อ 3 มุมล่างของกล่องตัวอย่าง กด <b>Open in Python</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rbi-19.webp" alt="เลข 19 ปุ่ม Welcome บนแถบบน" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 18"><li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Welcome</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> โค้ดเปิดแล้ว แล้วหน้าเลือกบอร์ดขึ้นมา</div></div>
<div class="play" style="display:block"><div class="ifnot" style="font-size:.6em">ถ้าขึ้นกล่อง <b>Replace the code in the editor?</b> กดปุ่มสีม่วง <b>Open …</b> <img src="img/steps9/s02/replace-box.webp" alt="กล่องถามว่าจะแทนโค้ดในช่องไหม ปุ่มสีม่วง Open" style="height:60px;width:auto;vertical-align:middle"></div></div>
<div class="credit">ภาพจาก BENTO IDE และ GitHub ถ่ายจริง กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene (มีบอร์ดในมือ) ค: เปิดโปรแกรมใน BENTO IDE (ต่อ)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/rbi-20.webp" alt="เลข 20 การ์ด PSoC Edge Eval Kit" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 19"><li><span>ใน <b>BENTO IDE</b> หน้าเลือกบอร์ด กดการ์ด <b>PSoC Edge Eval Kit</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rbi-21.webp" alt="เลข 21 ปุ่มปิดหน้าเลือกบอร์ด" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 20"><li><span>ใน <b>BENTO IDE</b> หน้าเดียวกัน มุมขวาบน กด <b>×</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> การ์ด Eval Kit มีกรอบม่วง แล้วหน้าเลือกบอร์ดปิด</div></div>
<div class="credit">ภาพจาก BENTO IDE และ GitHub ถ่ายจริง กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene (มีบอร์ดในมือ) ค: เปิดโปรแกรมใน BENTO IDE (ต่อ 2)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/rbi-22.webp" alt="เลข 22 ชื่อบอร์ดมุมล่างซ้าย PSoC Edge Eval Kit" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 21"><li><span>ใน <b>BENTO IDE</b> ดูมุมล่างซ้าย ต้องเป็น <b>PSoC Edge Eval Kit</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rbi-23.webp" alt="เลข 23 บรรทัดแรกของโค้ด SCENE_IP" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 22"><li><span>ใน <b>BENTO IDE</b> ดูช่องโค้ด บรรทัด 1 ต้องเป็น <code>SCENE_IP = ""</code></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> บอร์ดเป็น Eva Kit และโค้ดตัวอย่างยังอยู่ครบ</div></div>
<div class="credit">ภาพจาก BENTO IDE และ GitHub ถ่ายจริง กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene (มีบอร์ดในมือ) ง: บอร์ดใส่รหัส

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-24.webp" alt="เลข 24 ปุ่ม Connect" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 23"><li><span>ใน <b>BENTO IDE</b> เสียบสาย USB แล้วกด <b>Connect</b> มุมขวาบน</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-25.webp" alt="เลข 25 รายการ KitProg3" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 24"><li><span>ใน <b>BENTO IDE</b> หน้าต่างของเบราว์เซอร์ เลือก <b>KitProg3 CMSIS-DAP</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> รายการพอร์ตมี KitProg3 ถูกเลือก</div></div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene (มีบอร์ดในมือ) ง: บอร์ดใส่รหัส (ต่อ)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-26.webp" alt="เลข 26 ปุ่ม Connect ในหน้าต่าง" style="max-height:260px"></div>
<ol class="steps" style="counter-reset:st 25"><li><span>ใน <b>BENTO IDE</b> หน้าต่างเดียวกัน กด <b>Connect</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-27.webp" alt="เลข 27 ช่องพิมพ์คำสั่ง import mqtt" style="max-height:260px"></div>
<ol class="steps" style="counter-reset:st 26"><li><span>ใน <b>BENTO IDE</b> ช่องใต้ TERMINAL พิมพ์บรรทัดในกล่องโค้ด แล้ว Enter</span></li></ol>
<pre style="font-size:1.05em;line-height:1.45;margin:.25em 0;padding:.45em .9em"><code>import mqtt</code></pre>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> TERMINAL ขึ้น <code>Connected to PSoC Edge E84</code> (ยังไม่ขึ้น อย่าเพิ่งทำข้อ 28)</div></div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene (มีบอร์ดในมือ) ง: บอร์ดใส่รหัส (ต่อ 2)

<pre style="font-size:1.05em;line-height:1.45;margin:.25em 0;padding:.45em .9em"><code>mqtt.pair("รหัสจากข้อ 17", "IP เครื่อง Scene")</code></pre>
<div style="display:grid;grid-template-columns:1.2fr 1fr;gap:12px;margin:.15em 0;align-items:start">
<figure style="margin:0;text-align:center"><img src="img/steps9/pair/a-code.webp" alt="A รหัส 9 ตัวในกล่อง จับคู่บอร์ด ของ Scene ปิดทึบ" style="max-height:118px"><figcaption style="font-size:.6em"><b>A</b> = รหัส 9 ตัวนี้ → ใส่แทน <b>รหัสจากข้อ 17</b> (พิมพ์เอง)</figcaption></figure>
<figure style="margin:0;text-align:center"><img src="img/steps9/pair/b-ip.webp" alt="B ช่อง IP เครื่องนี้ ในแผง ต่อบอร์ด ปิดทึบ" style="max-height:118px"><figcaption style="font-size:.6em"><b>B</b> = ใส่แทน <b>IP เครื่อง Scene</b></figcaption></figure>
</div>

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-28.webp" alt="เลข 28 ช่องพิมพ์คำสั่ง mqtt.pair ปิดรหัสและ IP" style="max-height:100px"></div>
<ol class="steps" style="counter-reset:st 27"><li><span>ใน <b>BENTO IDE</b> ช่องเดิม พิมพ์บรรทัดในกล่องโค้ด แล้ว Enter</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-pair-result.webp" alt="TERMINAL ขึ้น PAIR paired as bento-eva-board ปิด IP และรหัส" style="max-height:100px"></div>
<div class="see" style="font-size:.66em"><b>ควรเห็น</b> Scene ขึ้นกล่อง บอร์ดขอเข้าร่วม ภายใน 2 นาที หลังข้อ 29 TERMINAL ขึ้น <code>[PAIR] paired as 'bento-eva-board'</code></div>
</div>
</div>
<div class="ifnot" style="font-size:.64em"><b>ถ้าเห็นแบบนี้:</b> ถ้า TERMINAL ขึ้น <code>[REPL→Emulator] ไม่ได้เชื่อมต่อบอร์ด</code> หรือ <code>no attribute 'pair'</code> = ยังไม่ได้ต่อบอร์ด ทำข้อ 24–26 (Connect → KitProg3) จนเห็น <code>Connected to PSoC Edge E84</code> แล้วทำข้อ 27–28 ใหม่ เกิน 10 นาทีแล้ว ให้สร้างรหัสใหม่ใน Scene ก่อน</div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene (มีบอร์ดในมือ) ง: บอร์ดใส่รหัส (ต่อ 3)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-29.webp" alt="เลข 29 ปุ่ม รับเข้า" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 28"><li><span>ใน <b>BENTO Scene</b> กล่อง บอร์ดขอเข้าร่วม ตรวจชื่อ แล้วกด <b>รับเข้า</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-30.webp" alt="เลข 30 ปุ่ม เสร็จ" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 29"><li><span>ใน <b>BENTO Scene</b> กล่องรหัส กด <b>เสร็จ</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> กล่องปิด บอร์ดอยู่ในรายการบอร์ดของแผง ต่อบอร์ด</div></div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene (มีบอร์ดในมือ) จ: ใส่ 5 บรรทัด แล้วส่งลงบอร์ด

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-31.webp" alt="เลข 31 ไอคอนคัดลอก 5 บรรทัด" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 30"><li><span>ใน <b>BENTO Scene</b> แผง <b>ต่อบอร์ด</b> กดไอคอนคัดลอกของกล่อง 5 บรรทัด (ไม่เห็นกล่อง ให้กาง <b>▸ วิธีต่อบอร์ดใหม่</b>)</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-32.webp" alt="เลข 32 บรรทัด 1 ถึง 6 ที่เลือก" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 31"><li><span>ใน <b>BENTO IDE</b> ช่องโค้ด ลากเลือกบรรทัด 1–6 ตั้งแต่ <code>SCENE_IP = ""</code> ถึง <code>PREFIX = "esi/"</code></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> บรรทัด 1–6 ถูกเลือกครบ</div></div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้ ภาพข้อ 31 ใช้พอร์ต 18830 ของเครื่องทดลอง ของคุณมักเป็น 1883 ใช้ค่าจากเครื่องตัวเอง</div>

---

## ต่อบอร์ดจริงเข้า Scene (มีบอร์ดในมือ) จ: ใส่ 5 บรรทัด แล้วส่งลงบอร์ด (ต่อ)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-33.webp" alt="เลข 33 5 บรรทัดที่วางแล้ว" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 32"><li><span>ใน <b>BENTO IDE</b> วาง 5 บรรทัดที่คัดลอกในข้อ 31 ทับ ตรวจ: บรรทัด 1 ขึ้นต้น <code>BROKER =</code> และมี <code>PREFIX</code> บรรทัดเดียว</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-34.webp" alt="เลข 34 ปุ่ม Program to Device" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 33"><li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>Program to Device</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> IDE ถามเรื่อง Replace หรือเริ่มส่งทันที</div></div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene (มีบอร์ดในมือ) จ: ใส่ 5 บรรทัด แล้วส่งลงบอร์ด (ต่อ 2)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-35.webp" alt="เลข 35 ปุ่ม Replace" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 34"><li><span>ใน <b>BENTO IDE</b> กล่อง <b>Replace … on the board?</b> กด <b>Replace</b> (ขึ้นเมื่อบอร์ดมีโปรแกรมอยู่แล้ว ไม่ขึ้นก็ข้ามไปข้อ 36)</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-36.webp" alt="เลข 36 ปุ่ม OK ของ Upload Successful" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 35"><li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> กล่องปิด โปรแกรมรันบนบอร์ดแล้ว</div></div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene (มีบอร์ดในมือ) จ: ใส่ 5 บรรทัด แล้วส่งลงบอร์ด (ต่อ 3)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-37.webp" alt="เลข 37 ชิ้นบอร์ด Eva Kit ที่ค่าตามบอร์ด" style="max-height:220px"></div>
<ol class="steps" style="counter-reset:st 36"><li><span>ใน <b>BENTO Scene</b> ดูชิ้น <b>บอร์ด Eva Kit ของคุณ</b> แล้วเอียงบอร์ดจริง</span></li></ol>
</div>
<div>
<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> Scene ตัดการเชื่อมต่อ (ภาพล่าง) แปลว่าบทบาทหรือหัวข้อผิด จับคู่ใหม่ตั้งแต่ข้อ 13 โปรแกรมอื่น: ชื่อ = <code>CLIENT</code> และติ๊กหัวข้อที่โปรแกรมนั้นส่ง</div>

<div class="shot"><img src="img/steps/s10/rb-90.webp" alt="ข้อความของ Scene ว่าตัดการเชื่อมต่อบอร์ดเพราะส่งนอกสิทธิ์" style="max-height:90px"></div>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> บอร์ดในรายการมีจุดเขียว ค่าบนชิ้นเปลี่ยนตามบอร์ด (แผงซ้ายอาจยังขึ้น ต่อแล้ว รอค่าแรก ไม่ต้องรอ)</div></div>
<div class="tip" style="font-size:.66em"><b>ปุ่มและสัมผัสบนบอร์ด:</b> กดค้างไว้ 2–3 วินาที (บอร์ดส่งค่าวินาทีละครั้ง กดสั้นการ์ดอาจไม่ทันเห็น)</div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

<div class="tip" style="font-size:.66em">เสร็จแล้วเลิกแชร์ Scene: ขั้นพร้อมภาพอยู่ใน <a href="esi-s09.html">คาบ 9</a></div>

---

## ต่อบอร์ดจริงเข้า Scene: reTerminal: อ่านก่อนเริ่ม

<div class="ifnot"><b>ห้ามพิมพ์ใน TERMINAL — reTerminal ไม่รันบรรทัดที่พิมพ์ขณะโปรแกรมทำงาน และไม่ขึ้นข้อความเตือน</b></div>

<div class="play" style="grid-template-columns:1.15fr .85fr;gap:14px;align-items:start">
<div>
<div class="ifnot" style="font-size:.7em"><b>ถ้าเห็นแบบนี้:</b> พิมพ์หลัง <code>&gt;&gt;&gt;</code> ได้ แต่ไม่มีอะไรเกิดขึ้น = โปรแกรมกำลังรันอยู่</div>
<pre style="font-size:.7em;margin:.3em 0;padding:.5em .9em"><code>Restarted MicroPython to run main.py
&gt;&gt;&gt;</code></pre>

<div class="tip" style="font-size:.75em">ใน <b>BENTO Scene</b> ใช้ข้อ <b>1–17</b> ของบล็อกต่อบอร์ดจริง (Eva Kit) ข้างหน้า เปลี่ยน 2 อย่าง: ชื่อบอร์ด <code>bento-rt-board</code> และติ๊กหัวข้อ <code>esi/rt1/state</code> · บทบาท <b>ผู้ควบคุม</b> เหมือนเดิม · ค้างกล่องรหัสไว้ (รหัสใช้ได้ 10 นาที) แล้วทำข้อ 1–26 ในหน้าถัดไป ไม่ต้องต่อสาย USB</div>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rtn-pair.webp" alt="กล่องจับคู่บอร์ด ชื่อ bento-rt-board บทบาทผู้ควบคุม ติ๊ก esi/rt1/state" style="max-height:340px"></div>
</div>
</div>
<div class="credit">ภาพจาก BENTO Scene 0.7.4</div>

---

## ต่อบอร์ดจริงเข้า Scene: reTerminal ก่อนเริ่ม: โหลดไฟล์ Scene

<div class="tip" style="font-size:.7em">โหลดไฟล์นี้แล้ว (บล็อก Eva Kit) ข้ามหน้านี้ได้</div>

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/rbp-1.webp" alt="เลข 1 ชื่อไฟล์ esi-board-live.bentoscene บนหน้า GitHub" style="max-height:170px"></div>
<ol class="steps" style="counter-reset:st 0"><li><span>ใน <b>Chrome</b> กดลิงก์ <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/esi-board-live.bentoscene" target="_blank"><b>ไฟล์ Scene</b></a></span></li></ol>
<div style="font-size:.4em;line-height:1.3;word-break:break-all;color:#555;margin:.1em 0">https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/esi-board-live.bentoscene</div>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rbp-2.webp" alt="เลข 2 ใต้ปุ่ม Download raw file" style="max-height:170px"></div>
<ol class="steps" style="counter-reset:st 1"><li><span>ใน <b>Chrome</b> หน้า GitHub กดปุ่ม <b>Download raw file</b> (ลูกศรลง ขวาสุด)</span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> ไฟล์ <code>esi-board-live.bentoscene</code> (ราว 17 KB) อยู่ใน Downloads</div></div>
<div class="credit">ภาพจาก GitHub</div>

---

## ต่อบอร์ดจริงเข้า Scene: reTerminal (ต่อ 1)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/rtn-01.webp" alt="เลข 1 ภาพจุดที่ทำในข้อ 1" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 0"><li><span>ใน <b>BENTO IDE</b> หน้า <b>Welcome</b> กดการ์ด <b>BENTO RPi (reTerminal)</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rtn-02.webp" alt="เลข 2 ภาพจุดที่ทำในข้อ 2" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 1"><li><span>ใน <b>BENTO IDE</b> หน้า <b>Welcome</b> มุมขวาบน กด <b>×</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see" style="font-size:.66em"><b>ควรเห็น</b> หน้าเลือกบอร์ดปิดแล้ว IDE ขึ้นหน้า <b>Blocks</b> (ช่องโค้ดตอนนี้ยังพิมพ์ไม่ได้)</div></div>
<div class="play" style="display:block"><div class="ifnot" style="font-size:.62em"><b>ถ้าเห็นแบบนี้:</b> ไม่เห็นหน้า Welcome ตอนเริ่มข้อ 1: กดปุ่ม <b>Welcome</b> บนแถบบน</div></div>
<div class="credit">ภาพจากการลองจริงบน reTerminal กับ BENTO IDE และ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene: reTerminal (ต่อ 2)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/rtn-03.webp" alt="เลข 3 ภาพจุดที่ทำในข้อ 3" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 2"><li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Python</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rtn-04.webp" alt="เลข 4 ภาพจุดที่ทำในข้อ 4" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 3"><li><span>ใน <b>BENTO IDE</b> คลิกในช่องโค้ด (ไม่ใช่ TERMINAL) ใช้คีย์ Cmd+A (Windows: Ctrl+A)</span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see" style="font-size:.66em"><b>ควรเห็น</b> หัวช่องโค้ดขึ้น <b>MICROPYTHON</b> และ <b>Editable</b> โค้ดในช่องถูกเลือกทั้งหมด</div></div>
<div class="credit">ภาพจากการลองจริงบน reTerminal กับ BENTO IDE และ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene: reTerminal (ต่อ 3)

<div class="play" style="display:block"><ol class="steps" style="counter-reset:st 4"><li><span>ใน <b>BENTO IDE</b> ช่องโค้ด พิมพ์ 2 บรรทัดในกล่องโค้ดทับ</span></li></ol></div>
<pre style="font-size:1.05em;line-height:1.5;margin:.25em 0;padding:.5em .9em"><code>import mqtt
print(mqtt.pair("รหัสจากข้อ 17", "IP เครื่อง Scene"))</code></pre>
<div style="display:grid;grid-template-columns:1.2fr 1fr;gap:12px;margin:.15em 0;align-items:start">
<figure style="margin:0;text-align:center"><img src="img/steps9/pair/a-code.webp" alt="A รหัส 9 ตัวในกล่อง จับคู่บอร์ด ของ Scene ปิดทึบ" style="max-height:118px"><figcaption style="font-size:.6em"><b>A</b> = รหัส 9 ตัวนี้ → ใส่แทน <b>รหัสจากข้อ 17</b> (พิมพ์เอง)</figcaption></figure>
<figure style="margin:0;text-align:center"><img src="img/steps9/pair/b-ip.webp" alt="B ช่อง IP เครื่องนี้ ในแผง ต่อบอร์ด ปิดทึบ" style="max-height:118px"><figcaption style="font-size:.6em"><b>B</b> = ใส่แทน <b>IP เครื่อง Scene</b></figcaption></figure>
</div>
<div class="shot"><img src="img/steps9/s02/rtn-05.webp" alt="เลข 5 ภาพจุดที่ทำในข้อ 5" style="max-height:100px"></div>
<div class="play" style="display:block"><div class="see" style="font-size:.66em"><b>ควรเห็น</b> ช่องโค้ดเหลือ 2 บรรทัด มีรหัสและ IP ของคุณแทนข้อความไทย</div></div>
<div class="credit">ภาพจากการลองจริงบน reTerminal กับ BENTO IDE และ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene: reTerminal (ต่อ 4)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/rtn-06.webp" alt="เลข 6 ภาพจุดที่ทำในข้อ 6" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 5"><li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>Program to Device</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rtn-07.webp" alt="เลข 7 ภาพจุดที่ทำในข้อ 7" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 6"><li><span>ใน <b>BENTO IDE</b> กล่อง <b>Program your BENTO RPi</b> อ่านรหัส 6 หลัก (ใช้ในข้อ 8 ภายใน 2 นาที)</span></li></ol>
</div>
</div>
<div class="credit">ภาพจากการลองจริงบน reTerminal กับ BENTO IDE และ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene: reTerminal (ต่อ 5)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/rtn-08.webp" alt="เลข 8 ภาพจุดที่ทำในข้อ 8" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 7"><li><span>ที่จอ <b>reTerminal</b> หน้า <b>Settings › BENTO IDE</b> พิมพ์รหัส 6 หลักจากข้อ 7</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rtn-09.webp" alt="เลข 9 ภาพจุดที่ทำในข้อ 9" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 8"><li><span>ที่จอ <b>reTerminal</b> กล่อง <b>Enter your BENTO PIN</b> พิมพ์ PIN ของเครื่อง แล้วกด <b>OK</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="ifnot" style="font-size:.62em"><b>ถ้าเห็นแบบนี้:</b> เครื่องขึ้น <b>Connected</b> อยู่แล้ว: กด <b>Disconnect</b> ก่อน · ครั้งต่อไปไม่ถามรหัส ข้ามข้อ 7–10</div></div>
<div class="credit">ภาพจากการลองจริงบน reTerminal กับ BENTO IDE และ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene: reTerminal (ต่อ 6)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/rtn-10.webp" alt="เลข 10 ภาพจุดที่ทำในข้อ 10" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 9"><li><span>ใน <b>BENTO IDE</b> กล่อง <b>Is this your board?</b> ตรวจชื่อเครื่อง กด <b>Yes</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rtn-11.webp" alt="เลข 11 ภาพจุดที่ทำในข้อ 11" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 10"><li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b> แล้วไปที่ Scene ทันที</span></li></ol>
</div>
</div>
<div class="credit">ภาพจากการลองจริงบน reTerminal กับ BENTO IDE และ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene: reTerminal (ต่อ 7)

<div class="shot"><img src="img/steps9/s02/rtn-12.webp" alt="เลข 12 ภาพจุดที่ทำในข้อ 12" style="max-height:300px"></div>
<div class="play" style="display:block"><ol class="steps" style="counter-reset:st 11"><li><span>ใน <b>BENTO Scene</b> กล่อง <b>บอร์ดขอเข้าร่วม</b> ตรวจชื่อ <code>bento-rt-board</code> กด <b>รับเข้า</b> ภายใน 2 นาทีหลังข้อ 11</span></li></ol></div>
<div class="credit">ภาพจากการลองจริงบน reTerminal กับ BENTO IDE และ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene: reTerminal (ต่อ 8)

<div class="shot"><img src="img/steps9/s02/rtn-13.webp" alt="เลข 13 ภาพจุดที่ทำในข้อ 13" style="max-height:150px"></div>
<div class="play" style="display:block"><ol class="steps" style="counter-reset:st 12"><li><span>ใน <b>BENTO IDE</b> ช่อง TERMINAL ดูบรรทัดที่มี <code>'device_id': 'bento-rt-board'</code></span></li></ol></div>
<div class="play" style="display:block"><div class="see" style="font-size:.66em"><b>ควรเห็น</b> TERMINAL ขึ้นบรรทัดที่มี <code>device_id</code> = จับคู่สำเร็จ</div></div>
<div class="play" style="display:block"><div class="ifnot" style="font-size:.62em"><b>ถ้าเห็นแบบนี้:</b> ไม่มีบรรทัด <code>device_id</code>: รหัสผิด หมดอายุ ใช้ไปแล้ว หรือไม่ได้กดรับเข้าใน 2 นาที สร้างรหัสใหม่ใน Scene แล้วทำข้อ 4–12 อีกรอบ · ขึ้นชื่ออื่น เช่น <code>rpi-01</code>: ชื่อบอร์ดใน Scene ไม่ใช่ <code>bento-rt-board</code> จับคู่ใหม่</div></div>
<div class="credit">ภาพจากการลองจริงบน reTerminal กับ BENTO IDE และ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene: reTerminal (ต่อ 9)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/rtn-14.webp" alt="เลข 14 ภาพจุดที่ทำในข้อ 14" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 13"><li><span>ใน <b>BENTO Scene</b> กล่องรหัส กด <b>เสร็จ</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rtn-15.webp" alt="เลข 15 ภาพจุดที่ทำในข้อ 15" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 14"><li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>Examples</b> (รอรายการโหลด)</span></li></ol>
</div>
</div>
<div class="credit">ภาพจากการลองจริงบน reTerminal กับ BENTO IDE และ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene: reTerminal (ต่อ 10)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/rtn-16.webp" alt="เลข 16 ภาพจุดที่ทำในข้อ 16" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 15"><li><span>ใน <b>BENTO IDE</b> ช่องค้นหา พิมพ์ <code>esi-reterminal-board-to-scene</code></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rtn-17.webp" alt="เลข 17 ภาพจุดที่ทำในข้อ 17" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 16"><li><span>ใน <b>BENTO IDE</b> กดการ์ดตัวอย่างนั้น</span></li></ol>
</div>
</div>
<div class="credit">ภาพจากการลองจริงบน reTerminal กับ BENTO IDE และ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene: reTerminal (ต่อ 11)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/rtn-18.webp" alt="เลข 18 ภาพจุดที่ทำในข้อ 18" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 17"><li><span>ใน <b>BENTO IDE</b> หน้าต่างตัวอย่าง กด <b>Open in Python</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rtn-19.webp" alt="เลข 19 ภาพจุดที่ทำในข้อ 19" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 18"><li><span>ใน <b>BENTO IDE</b> กล่อง <b>Replace the code in the editor?</b> กดปุ่มสีม่วง <b>Open …</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see" style="font-size:.66em"><b>ควรเห็น</b> โค้ดตัวอย่างขึ้นในช่อง Python</div></div>
<div class="credit">ภาพจากการลองจริงบน reTerminal กับ BENTO IDE และ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene: reTerminal (ต่อ 12)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/rtn-20.webp" alt="เลข 20 ภาพจุดที่ทำในข้อ 20" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 19"><li><span>ใน <b>BENTO Scene</b> แผง <b>ต่อบอร์ด</b> กดไอคอนคัดลอกของกล่อง 5 บรรทัด</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rtn-21.webp" alt="เลข 21 ภาพจุดที่ทำในข้อ 21" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 20"><li><span>ใน <b>BENTO IDE</b> ช่องโค้ด ลากเลือกบรรทัด 1–6 (<code>SCENE_IP</code> ถึง <code>PREFIX</code>)</span></li></ol>
</div>
</div>
<div class="credit">ภาพจากการลองจริงบน reTerminal กับ BENTO IDE และ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene: reTerminal (ต่อ 13)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/rtn-22.webp" alt="เลข 22 ภาพจุดที่ทำในข้อ 22" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 21"><li><span>ใน <b>BENTO IDE</b> ช่องโค้ด วางด้วย Cmd+V (Windows: Ctrl+V)</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rtn-23.webp" alt="เลข 23 ภาพจุดที่ทำในข้อ 23" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 22"><li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>Program to Device</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see" style="font-size:.66em"><b>ควรเห็น</b> บรรทัด 1 ขึ้นต้น <code>BROKER =</code> และ <code>BROKER_PORT</code> ตรงกับกล่อง 5 บรรทัดของ Scene (เลขในภาพเป็นของเครื่องทดสอบ)</div></div>
<div class="credit">ภาพจากการลองจริงบน reTerminal กับ BENTO IDE และ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene: reTerminal (ต่อ 14)

<div class="shot"><img src="img/steps9/s02/rtn-24.webp" alt="เลข 24 ภาพจุดที่ทำในข้อ 24" style="max-height:300px"></div>
<div class="play" style="display:block"><ol class="steps" style="counter-reset:st 23"><li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b></span></li></ol></div>
<div class="credit">ภาพจากการลองจริงบน reTerminal กับ BENTO IDE และ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene: reTerminal (ต่อ 15)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/rtn-25.webp" alt="เลข 25 ภาพจุดที่ทำในข้อ 25" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 24"><li><span>ที่เครื่อง <b>reTerminal</b> กดปุ่ม <b>F1</b> ค้างไว้ ดูจอ</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rtn-26.webp" alt="เลข 26 ภาพจุดที่ทำในข้อ 26" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 25"><li><span>ใน <b>BENTO Scene</b> ดูชิ้น <b>reTerminal ของคุณ</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see" style="font-size:.66em"><b>ควรเห็น</b> จอ reTerminal ขึ้น <b>linked</b> ปุ่ม F1 สีเขียว และชิ้นใน Scene ขึ้น ปุ่ม F1 <b>1</b> ไฟ USR <b>1</b></div></div>
<div class="play" style="display:block"><div class="ifnot" style="font-size:.62em"><b>ถ้าเห็นแบบนี้:</b> จอขึ้น <code>no link, retry</code>: ยังไม่ได้จับคู่ หรือ 5 บรรทัดไม่ตรง ตรวจ <code>BROKER</code> และ <code>BROKER_PORT</code> แล้ว Program to Device ใหม่</div></div>
<div class="credit">ภาพจากการลองจริงบน reTerminal กับ BENTO IDE และ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## สร้างฉากของตัวเอง เลือก 1 ใน 2 ทาง

<div class="play" style="grid-template-columns:1.2fr 1fr;gap:16px;align-items:start">
<div>
<div class="tip" style="font-size:.78em"><b>ทาง A (แนะนำ)</b> เปิดไฟล์วิชา เพิ่มชิ้นของเรา แล้วบันทึกเป็นชื่อใหม่ ได้ครบ 5 ค่า (ลูกบิด สัมผัส เอียง เสียง ปุ่ม)<br><b>ทาง B</b> เริ่มจากฉากเปล่า ลากชิ้นบอร์ดเอง ผูกค่าทีละค่า (รุ่น 0.7.5 ขึ้นไปได้หลายค่า)</div>

<div class="warn" style="font-size:.72em"><b>จุดที่พลาดง่าย</b> ตอนจับคู่: ชื่อ = <code>bento-eva-board</code> บทบาท = <b>ผู้ควบคุม</b> และติ๊กหัวข้อของบอร์ด · อย่าปิดหน้าต่างรหัสจนพิมพ์รหัสลงบอร์ดเสร็จ</div>

<div class="ifnot" style="font-size:.7em"><b>ถ้าเห็นแบบนี้:</b> บอร์ดที่จับคู่เป็น <b>เซนเซอร์</b> หรือใช้ชื่ออื่น จะไม่มีค่าขึ้นบนการ์ด และ Scene ไม่ฟ้อง ให้กด <b>แชร์แล้ว · เฉพาะที่จับคู่</b> › <b>ถอนสิทธิ์</b> (กดสองครั้ง) แล้วจับคู่ใหม่</div>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/own-see.webp" alt="ชิ้นบอร์ด Eva Kit แสดงครบ 5 ค่า" style="max-height:300px"></div>
<div class="see" style="font-size:.7em">ทาง A เมื่อสำเร็จ: ค่าลอยเหนือชิ้น (ภาพจากการทดลองด้วยโปรแกรมจำลองบอร์ด)</div>
</div>
</div>
<div class="credit">ภาพจาก BENTO Scene 0.7.4 กล่องเทา = ข้อมูลที่ปิดไว้</div>

---

## สร้างฉากของตัวเอง ทาง A (แนะนำ): เริ่มจากไฟล์วิชา

<div class="tip" style="font-size:.72em">เริ่ม: ทำข้อ 1–2 ของบล็อกต่อบอร์ดจริง (เปิด <code>esi-board-live.bentoscene</code>) ก่อน ยังไม่มีไฟล์: กดลิงก์ <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/esi-board-live.bentoscene" target="_blank"><b>ไฟล์ Scene</b></a> แล้วกดปุ่ม <b>Download raw file</b><div style="font-size:.6em;line-height:1.3;word-break:break-all;color:#555;margin:.1em 0">https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/esi-board-live.bentoscene</div></div>

<div class="play" style="grid-template-columns:1fr 1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/own-a1.webp" alt="เลข 1 ปุ่ม สร้าง บนแถบบน" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 0"><li><span>ใน <b>BENTO Scene</b> แถบบน กด <b>สร้าง</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/own-a2.webp" alt="เลข 2 ชิ้นในแถบชิ้นส่วนด้านล่าง" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 1"><li><span>ใน <b>BENTO Scene</b> แถบชิ้นส่วนด้านล่าง กดชิ้นที่อยากเพิ่ม (ในภาพ: เซนเซอร์ความเข้มแสง)</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/own-a3.webp" alt="เลข 3 ชิ้นที่วางบนพื้น" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 2"><li><span>ใน <b>BENTO Scene</b> พื้นฉาก กดหนึ่งครั้งเพื่อวาง</span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> โหมดสร้างเปิด ชิ้นใหม่วางอยู่บนพื้น</div></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.4 กล่องเทา = ข้อมูลที่ปิดไว้</div>

---

## สร้างฉากของตัวเอง ทาง A (แนะนำ): เริ่มจากไฟล์วิชา (ต่อ 1)

<div class="play" style="grid-template-columns:1fr 1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/own-a4.webp" alt="เลข 4 ชิ้นที่ยังถูกเลือกในแถบชิ้นส่วน" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 3"><li><span>ใน <b>BENTO Scene</b> ใช้คีย์ <b>Esc</b> ให้ชิ้นหลุดจากเมาส์</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/own-a5.webp" alt="เลข 5 ปุ่ม ไฟล์" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 4"><li><span>ใน <b>BENTO Scene</b> แถบบน กด <b>ไฟล์</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/own-a6.webp" alt="เลข 6 เมนู บันทึกเป็น" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 5"><li><span>ใน <b>BENTO Scene</b> เมนู กด <b>บันทึกเป็น…</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> ชิ้นใหม่วางแล้ว และเมนู ไฟล์ เปิดอยู่</div></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.4 กล่องเทา = ข้อมูลที่ปิดไว้</div>

---

## สร้างฉากของตัวเอง ทาง A (แนะนำ): เริ่มจากไฟล์วิชา (ต่อ 2)

<div class="tip" style="font-size:.72em">จากนั้นทำข้อ 3–37 ของบล็อกต่อบอร์ดจริง (ติ๊ก <code>esi/eva1/state</code>) · reTerminal: ชื่อ <code>bento-rt-board</code> ติ๊ก <code>esi/rt1/state</code><br><b>ปุ่มและสัมผัสบนบอร์ด:</b> กดค้างไว้ 2–3 วินาที (บอร์ดส่งค่าวินาทีละครั้ง กดสั้นการ์ดอาจไม่ทันเห็น)</div>

<div class="play" style="grid-template-columns:1fr 1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/own-a7.webp" alt="เลข 7 ช่องชื่อไฟล์" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 6"><li><span>ใน <b>BENTO Scene</b> หน้าต่างบันทึก ช่อง <b>Name</b> พิมพ์ <code>my-boards</code></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/own-a8.webp" alt="เลข 8 ปุ่ม Save" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 7"><li><span>ใน <b>BENTO Scene</b> หน้าต่างบันทึก กด <b>Save</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/own-a9.webp" alt="เลข 9 ปุ่ม ออกจากโหมดสร้าง" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 8"><li><span>ใน <b>BENTO Scene</b> แถบบน กด <b>ออกจากโหมดสร้าง</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> ข้อความบันทึกแล้ว ชื่อไฟล์ <code>my-boards.bentoscene</code> อยู่ใน เอกสาร › BENTO Scene</div></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.4 กล่องเทา = ข้อมูลที่ปิดไว้</div>

---

## สร้างฉากของตัวเอง ทาง B: เริ่มจากฉากเปล่า

<div class="warn" style="font-size:.72em">รุ่น 0.7.5 ขึ้นไป ชิ้นเดียวแสดงได้ <b>หลายค่า</b> จากหัวข้อเดียวกัน (ผูก ลูกบิด และ เอียง) ถ้าใช้ 0.7.4 อัปเดตเป็น 0.7.5 ก่อน · ชิ้น reTerminal ในฉากเปล่ายังไม่ได้ลอง</div>

<div class="play" style="grid-template-columns:1fr 1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/own-b1.webp" alt="เลข 1 ปุ่ม ไฟล์" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 0"><li><span>ใน <b>BENTO Scene</b> แถบบน กด <b>ไฟล์</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/own-b2.webp" alt="เลข 2 เมนู โปรเจกต์ Scene ใหม่" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 1"><li><span>ใน <b>BENTO Scene</b> เมนู กด <b>โปรเจกต์ Scene ใหม่…</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/own-b3.webp" alt="เลข 3 ตัวเลือก ฉากเปล่า" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 2"><li><span>ใน <b>BENTO Scene</b> หน้าต่างสร้างโปรเจกต์ กด <b>ฉากเปล่า (พร้อมต่อบอร์ด)</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> หน้าต่างสร้างโปรเจกต์ ฉากเปล่าถูกเลือก</div></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.4 กล่องเทา = ข้อมูลที่ปิดไว้</div>

---

## สร้างฉากของตัวเอง ทาง B: เริ่มจากฉากเปล่า (ต่อ 1)

<div class="play" style="grid-template-columns:1fr 1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/own-b4.webp" alt="เลข 4 ช่องชื่อไทย" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 3"><li><span>ใน <b>BENTO Scene</b> เลื่อนลง ช่อง <b>ชื่อไทย</b> พิมพ์ <code>myboards</code></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/own-b5.webp" alt="เลข 5 ช่องชื่ออังกฤษ" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 4"><li><span>ใน <b>BENTO Scene</b> ช่อง <b>ชื่ออังกฤษ</b> พิมพ์ <code>myboards</code></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/own-b6.webp" alt="เลข 6 ช่องคำนำหน้าหัวข้อ" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 5"><li><span>ใน <b>BENTO Scene</b> ช่อง <b>คำนำหน้าหัวข้อ MQTT</b> พิมพ์ <code>mine</code></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> ช่องชื่อและคำนำหน้ากรอกครบ</div></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.4 กล่องเทา = ข้อมูลที่ปิดไว้</div>

---

## สร้างฉากของตัวเอง ทาง B: เริ่มจากฉากเปล่า (ต่อ 2)

<div class="play" style="grid-template-columns:1fr 1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/own-b7.webp" alt="เลข 7 ปุ่ม สร้าง ของหน้าต่าง" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 6"><li><span>ใน <b>BENTO Scene</b> มุมล่างของหน้าต่าง กด <b>สร้าง</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/own-b8.webp" alt="เลข 8 ปุ่ม สร้าง บนแถบบน" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 7"><li><span>ใน <b>BENTO Scene</b> แถบบน กด <b>สร้าง</b> (เข้าโหมดสร้าง)</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/own-b9.webp" alt="เลข 9 ช่องค้นหาชิ้นส่วน" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 8"><li><span>ใน <b>BENTO Scene</b> แถบชิ้นส่วนด้านล่าง ช่องค้นหา พิมพ์ <code>evaluation</code></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> ฉาก myboards ในโหมดสร้าง มีแถบชิ้นส่วนด้านล่าง</div></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.4 กล่องเทา = ข้อมูลที่ปิดไว้</div>

---

## สร้างฉากของตัวเอง ทาง B: เริ่มจากฉากเปล่า (ต่อ 3)

<div class="play" style="grid-template-columns:1fr 1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/own-b10.webp" alt="เลข 10 ลิงก์ ดูทุกอุตสาหกรรม" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 9"><li><span>ใน <b>BENTO Scene</b> ใต้ช่องค้นหา กด <b>ดูทุกอุตสาหกรรม</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/own-b11.webp" alt="เลข 11 ชิ้น บอร์ด PSoC Edge Evaluation Kit" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 10"><li><span>ใน <b>BENTO Scene</b> กดชิ้น <b>บอร์ด PSoC Edge Evaluation Kit</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/own-b12.webp" alt="เลข 12 ชิ้นบอร์ดบนพื้น" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 11"><li><span>ใน <b>BENTO Scene</b> พื้นฉาก กดหนึ่งครั้งเพื่อวาง</span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> พบชิ้นบอร์ด 1 ชิ้น</div></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.4 กล่องเทา = ข้อมูลที่ปิดไว้</div>

---

## สร้างฉากของตัวเอง ทาง B: เริ่มจากฉากเปล่า (ต่อ 4)

<div class="play" style="grid-template-columns:1fr 1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/own-b13.webp" alt="เลข 13 ชิ้นที่ยังถูกเลือกในแถบชิ้นส่วน" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 12"><li><span>ใน <b>BENTO Scene</b> ใช้คีย์ <b>Esc</b> ให้ชิ้นหลุดจากเมาส์</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/own-b14.webp" alt="เลข 14 กล่อง ระบบของคุณเอง" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 13"><li><span>ใน <b>BENTO Scene</b> แผงขวา เลื่อนลงล่างสุด ถึงกล่อง <b>ระบบของคุณเอง</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/own-b15.webp" alt="เลข 15 ตัวเลือก ปุ่มหมุน" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 14"><li><span>ใน <b>BENTO Scene</b> ช่อง <b>จุดของชิ้นนี้</b> เลือก <b>ปุ่มหมุน (%)</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ช่อง จุดของชิ้นนี้ ไม่มี ปุ่มหมุน = Scene เก่ากว่า 0.7.5 ให้อัปเดตก่อน</div></div>
<div class="credit">ภาพข้อ 13 จาก Scene 0.7.4 ข้อ 14–15 จาก 0.7.5</div>

---

## สร้างฉากของตัวเอง ทาง B: เริ่มจากฉากเปล่า (ต่อ 5)

<div class="play" style="grid-template-columns:1fr 1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/own-b16.webp" alt="เลข 16 ช่องหัวข้อ" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 15"><li><span>ใน <b>BENTO Scene</b> ช่องหัวข้อ พิมพ์ <code>eva1/state</code></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/own-b17.webp" alt="เลข 17 ช่องชื่อคีย์" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 16"><li><span>ใน <b>BENTO Scene</b> ช่องชื่อคีย์ พิมพ์ <code>pot</code></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/own-b18.webp" alt="เลข 18 ปุ่ม เชื่อมต่อ" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 17"><li><span>ใน <b>BENTO Scene</b> กล่องเดียวกัน กด <b>เชื่อมต่อ</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> ข้อความ เชื่อมแล้ว: mine/eva1/state</div></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.5</div>

---

## สร้างฉากของตัวเอง ทาง B: เริ่มจากฉากเปล่า (ต่อ 6)

<div class="play" style="grid-template-columns:1fr 1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/own-b19.webp" alt="เลข 19 กล่อง ระบบของคุณเอง อีกครั้ง" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 18"><li><span>ใน <b>BENTO Scene</b> แผงขวา เลื่อนลงล่างสุดอีกครั้ง ถึงกล่องเดิม (ช่องว่างใหม่)</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/own-b20.webp" alt="เลข 20 ตัวเลือก เอียง" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 19"><li><span>ใน <b>BENTO Scene</b> ช่อง <b>จุดของชิ้นนี้</b> เลือก <b>เอียง (องศา)</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/own-b21.webp" alt="เลข 21 ช่องหัวข้อ" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 20"><li><span>ใน <b>BENTO Scene</b> ช่องหัวข้อ พิมพ์ <code>eva1/state</code> เหมือนเดิม</span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> ช่อง จุดของชิ้นนี้ เป็น เอียง (องศา) และหัวข้อเป็น eva1/state</div></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.5</div>

---

## สร้างฉากของตัวเอง ทาง B: เริ่มจากฉากเปล่า (ต่อ 7)

<div class="play" style="grid-template-columns:1fr 1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/own-b22.webp" alt="เลข 22 ช่องชื่อคีย์" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 21"><li><span>ใน <b>BENTO Scene</b> ช่องชื่อคีย์ พิมพ์ <code>tilt</code></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/own-b23.webp" alt="เลข 23 ปุ่ม เชื่อมต่อ" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 22"><li><span>ใน <b>BENTO Scene</b> กล่องเดียวกัน กด <b>เชื่อมต่อ</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/own-b24.webp" alt="เลข 24 ปุ่มบันทึกรูปแผ่นดิสก์" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 23"><li><span>ใน <b>BENTO Scene</b> แถบบน กดรูป<b>แผ่นดิสก์</b> (บันทึก)</span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> แผงขวามีอุปกรณ์ที่ผูก 2 แถว คือ ปุ่มหมุน และ เอียง</div></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.5</div>

---

## สร้างฉากของตัวเอง ทาง B: เริ่มจากฉากเปล่า (ต่อ 8)

<div class="tip" style="font-size:.7em">หลังข้อ 26 ทำข้อ 17–36 ให้เสร็จ · ข้อ 33 ต้องได้ <code>PREFIX = "mine/"</code> · บรรทัด "ต่อแล้ว รอค่าแรก" อาจค้างอยู่ ไม่ต้องรอ<br><b>ปุ่มและสัมผัสบนบอร์ด:</b> กดค้างไว้ 2–3 วินาที (บอร์ดส่งค่าวินาทีละครั้ง กดสั้นการ์ดอาจไม่ทันเห็น)</div>

<div class="ifnot" style="font-size:.66em"><b>ถ้าเห็นแบบนี้:</b> บอร์ดที่จับคู่เป็น <b>เซนเซอร์</b> หรือใช้ชื่ออื่น จะไม่มีค่าขึ้นบนการ์ด และ Scene ไม่ฟ้อง ให้กด <b>แชร์แล้ว · เฉพาะที่จับคู่</b> › <b>ถอนสิทธิ์</b> (กดสองครั้ง) แล้วจับคู่ใหม่</div>

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/own-b25.webp" alt="เลข 25 ปุ่ม ออกจากโหมดสร้าง" style="max-height:180px"></div>
<ol class="steps" style="counter-reset:st 24"><li><span>ใน <b>BENTO Scene</b> แถบบน กด <b>ออกจากโหมดสร้าง</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/own-b26.webp" alt="เลข 26 ช่องติ๊กหัวข้อ mine/eva1/state" style="max-height:180px"></div>
<ol class="steps" style="counter-reset:st 25"><li><span>ใน <b>BENTO Scene</b> ทำข้อ 3–15 ของบล็อกต่อบอร์ดจริงก่อน แล้วติ๊ก <code>mine/eva1/state</code> อย่างเดียว</span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> การ์ดเหนือชิ้นแสดง <b>ปุ่มหมุน (%)</b> และ <b>เอียง (องศา)</b> หมุนลูกบิดหรือเอียงบอร์ดแล้วเลขเปลี่ยน</div></div>
<div style="text-align:center;margin-top:6px"><img src="img/steps9/s02/own-card.webp" alt="การ์ดของชิ้นแสดงปุ่มหมุน 73 และเอียง 12.5" style="height:100px;width:auto"></div>
<div class="credit">ภาพข้อ 25 และการ์ดจาก Scene 0.7.5 (ค่าจากโปรแกรมจำลองบอร์ด) ข้อ 26 จาก 0.7.4</div>

---

## ทำงานรวม: วาดสายโซ่ 4 กล่องของหน้างานฉัน และเลือกเซนเซอร์ Eva ที่แทนค่าจริง

<div class="cols">
<div class="c55">
<div class="boss" style="font-size:.76em">

**ระดับ 5** ทำคนเดียว เล่าให้โค้ชฟัง 60 วินาที

1. เลือกหน้างานจริง 1 ที่
2. วาด 4 กล่องเรียงกัน เซนเซอร์ → Eva Kit → จอ → Scene ใต้กล่องเขียนของจริงของหน้างานนี้
3. เขียนใต้เส้นว่าคาบ 1 ใช้โหมดไหน (โหมด 1 การ์ด Emulator บนเครื่องเดียวกัน)
4. เลือกแถวที่ใกล้หน้างานนี้ที่สุดจากรายการในหน้า "เพิ่มเติม 7" (รันจริงคาบ 9 และ 10)
5. เลือกเซนเซอร์ Eva 1 ตัวที่แทนค่าหลักของหน้างาน

**ผ่านเมื่อ** ครบ 4 กล่อง ทุกกล่องเฉพาะเจาะจง Eva ทำงานที่ทำได้จริงจากกิจกรรม 1 และบอกได้ว่าเซนเซอร์ตัวไหนแทนค่าอะไร (ตารางเซนเซอร์อยู่หน้าถัดไป)

</div>
</div>
<div>
<div class="fig">
<svg viewBox="0 0 460 400" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:215px" role="img" aria-label="แบบร่างสายโซ่ 4 กล่องบนกระดาษ">
<rect x="6" y="6" width="448" height="388" rx="10" fill="#fffdf5" stroke="#bcaaa4" stroke-width="2"/>
<g fill="none" stroke-width="3" stroke-dasharray="8 6"><rect x="40" y="22" width="380" height="66" rx="12" stroke="#f9a825"/><rect x="40" y="114" width="380" height="66" rx="12" stroke="#1e88e5"/><rect x="40" y="206" width="380" height="66" rx="12" stroke="#00897b"/><rect x="40" y="298" width="380" height="66" rx="12" stroke="#5e35b1"/></g>
<g stroke="#90a4ae" stroke-width="3"><path d="M230 90 V112"/><path d="M230 182 V204"/><path d="M230 274 V296"/></g>
<g font-size="18" font-weight="700" text-anchor="middle"><text x="230" y="50" fill="#8d6e00">1 เซนเซอร์: วัดอะไร</text><text x="230" y="142" fill="#1565c0">2 Eva Kit: ติดตรงไหน ตัดสินอะไร</text><text x="230" y="234" fill="#00695c">3 จอ: ใครดู กดอะไร</text><text x="230" y="326" fill="#4527a0">4 Scene: หน้างานมีอะไร</text></g>
<g font-size="14" fill="#546e7a" text-anchor="middle"><text x="230" y="74">ลูกบิดแทนหัววัด ...</text><text x="230" y="166">ข้างบ่อ ตัดสินว่าต่ำไหม</text><text x="230" y="258">คนเลี้ยงปลามองจากไกล</text><text x="230" y="350">บ่อ เครื่องตีน้ำ</text></g>
<text x="450" y="390" font-size="13" fill="#c62828" text-anchor="end">โหมด 1</text>
</svg>
</div>
<div class="shot"><img src="img/dots/s02/pond-chain.webp" alt="จอบ่อปลาบน BENTO Emulator ค่าออกซิเจน เครื่องตีน้ำ และการให้อาหาร" style="max-height:150px"></div>
<div class="credit">กล่อง 3 ของบ่อปลาเป็นจอแบบนี้ · ภาพจาก BENTO Emulator</div>
</div>
</div>

---

## ทำงานรวม: เลือกเซนเซอร์ Eva ที่แทนค่าจริง (ต่อ)

<div style="font-size:.9em">

| เซนเซอร์บน Eva Kit | แทนอะไรในหน้างานของฉัน (ตัวอย่าง) |
|---|---|
| A ลูกบิด POTEN (0–100) | ค่าจากหัววัด เช่น ออกซิเจนในบ่อปลา |
| B ปุ่มสัมผัส CAPSENSE ซ้าย / ขวา | สวิตช์ ประตูเปิดปิด ปุ่มเรียก |
| C เอียงและสั่น (IMU BMI270) | เครื่องจักรสั่นผิดปกติ |
| D แถบสัมผัส (slider) | ตัวปรับค่า เช่น ความเร็ว |

</div>

<div class="shot" style="text-align:center"><img src="img/dots/s02/hw-sensors.webp" alt="แผง HW A POTEN B CAPSENSE C TILT D SLIDER" style="max-height:300px"></div>
<div class="credit">เลขในภาพตรงกับแถวในตาราง · บนบอร์ดคือชิ้นจริงชื่อเดียวกัน · ภาพจาก BENTO Emulator (แผง HW)</div>

---

## เพิ่มเติม (ไม่บังคับ) บ่อปลาของตัวเอง: ลูกบิดแทนหัววัดออกซิเจน กฎสูง-ต่ำเดียวกับถังน้ำคาบ 1

<!-- emu-ok: ทางทำที่บ้านเมื่อไม่มีบอร์ด -->

<div class="tip" style="font-size:.62em"><b>ไม่มีบอร์ด (ทำที่บ้าน):</b> กด <b>Run on Emulator</b> แล้วหมุนลูกบิด <b>POTEN</b> ในแผง <b>HW</b> ลงจนออกซิเจนต่ำกว่า 4 เครื่องตีน้ำเปิดและไฟ <b>RGB</b> ในแผงติด หมุนขึ้นเกิน 6 เครื่องตีน้ำปิด</div>

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/fish-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" style="max-height:360px"></div>
<div class="play" style="display:block"><div class="ifnot" style="font-size:.6em">ถ้าขึ้นกล่อง <b>Replace the code in the editor?</b> กดปุ่มสีม่วง <b>Open …</b> <img src="img/steps9/s02/replace-box.webp" alt="กล่องถามว่าจะแทนโค้ดในช่องไหม ปุ่มสีม่วง Open" style="height:60px;width:auto;vertical-align:middle"></div></div>
<div class="credit">ภาพจาก BENTO IDE และ Infineon (Eva Kit)</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>Fish Pond</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>Smart HMI: บ่อปลาอัจฉริยะ (Fish Pond)</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
</ol>
</div>
</div>

---

## เพิ่มเติม (ไม่บังคับ) บ่อปลาของตัวเอง: ลูกบิดแทนหัววัดออกซิเจน กฎสูง-ต่ำเดียวกับถังน้ำคาบ 1 (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/fish-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 ลูกบิด POTEN บน Eva Kit" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ Infineon (Eva Kit)</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>ที่<b>บอร์ด</b> หมุน <b>POTEN</b> ช้า ๆ ดูเลขออกซิเจนบนจอ</span></li>
</ol>
</div>
</div>

---

## เพิ่มเติม (ไม่บังคับ) บ่อปลาของตัวเอง: ลูกบิดแทนหัววัดออกซิเจน กฎสูง-ต่ำเดียวกับถังน้ำคาบ 1 (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/fish-3.webp" alt="เลข 9 หมุนลูกบิดลง เลข 10 หมุนลูกบิดขึ้น" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO IDE และ Infineon (Eva Kit)</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 8">
<li><span>ที่<b>บอร์ด</b> หมุนให้ออกซิเจนต่ำกว่า <b>4</b> ดูเครื่องตีน้ำเปิดเอง</span></li>
<li><span>ที่<b>บอร์ด</b> หมุนให้สูงเกิน <b>6</b> ดูเครื่องตีน้ำปิด</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> เครื่องตีน้ำเปิดตอนออกซิเจนต่ำ ปิดตอนสูง · เทียบ <code>LO = 4</code> <code>HI = 6</code> (บรรทัด 28–29) กับถังน้ำคาบ 1</div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> กดปุ่มเครื่องตีน้ำเองแล้วลูกบิดไม่คุมอีก ให้ติ๊ก อัตโนมัติ ใหม่ · คำสถานะ ปลอดภัย/ต่ำ ใช้เกณฑ์ตายตัว ไม่ตาม <code>LO</code></div>

---

## เพิ่มเติม 7 (ไม่บังคับ) Smart HMI ตัวแรกของแถวที่ฉันสนใจ: โหมด SIM

<!-- emu-ok: ทางทำที่บ้านเมื่อไม่มีบอร์ด -->

<div class="tip" style="font-size:.62em"><b>ไม่มีบอร์ด (ทำที่บ้าน):</b> กด <b>Run on Emulator</b> แล้วหาคำว่า <b>SIM</b> 3 จุดบนจอ Emulator ไม่ต้องใช้แผง <b>HW</b> ทั้ง 8 แถวขึ้น SIM เหมือนกัน</div>

<div class="tip" style="font-size:.66em"><b>8 แถวของคอร์ส</b> <a href="https://ide.bentoedge.com/?example=hmi-industry-scene-basic" target="_blank">hmi-industry-scene-basic</a> (Modbus สำหรับ reTerminal ค้นจาก Eva ไม่เจอ ให้เปิดด้วยลิงก์) <a href="https://ide.bentoedge.com/?example=hmi-farm-fish-pond" target="_blank">hmi-farm-fish-pond</a> (ไม่มี <code>CLIENT</code>) <a href="https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic" target="_blank">hmi-elder-care-scene-basic</a> <a href="https://ide.bentoedge.com/?example=hmi-building-scene-basic" target="_blank">hmi-building-scene-basic</a> <a href="https://ide.bentoedge.com/?example=hmi-energy-scene-basic" target="_blank">hmi-energy-scene-basic</a> <a href="https://ide.bentoedge.com/?example=hmi-city-ops-scene-basic" target="_blank">hmi-city-ops-scene-basic</a> <a href="https://ide.bentoedge.com/?example=hmi-pos-scene-basic" target="_blank">hmi-pos-scene-basic</a> <a href="https://ide.bentoedge.com/?example=hmi-logistics-scene-basic" target="_blank">hmi-logistics-scene-basic</a> <a href="https://ide.bentoedge.com/?example=hmi-security-scene-basic" target="_blank">hmi-security-scene-basic</a></div>

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/x7-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" style="max-height:360px"></div>
<div class="play" style="display:block"><div class="ifnot" style="font-size:.6em">ถ้าขึ้นกล่อง <b>Replace the code in the editor?</b> กดปุ่มสีม่วง <b>Open …</b> <img src="img/steps9/s02/replace-box.webp" alt="กล่องถามว่าจะแทนโค้ดในช่องไหม ปุ่มสีม่วง Open" style="height:60px;width:auto;vertical-align:middle"></div></div>
<div class="credit">ตัวอย่างในภาพคือแถวผู้สูงอายุ</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ชื่อแถวที่สนใจ เช่น <code>บ้านพักผู้สูงอายุ</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>การ์ดของแถวที่เลือก</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
</ol>
</div>
</div>

---

## เพิ่มเติม 7 (ไม่บังคับ) Smart HMI ตัวแรกของแถวที่ฉันสนใจ: โหมด SIM (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/x7-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 คำว่า SIM บนจอ" style="max-height:360px"></div>
<div class="credit">ตัวอย่างในภาพคือแถวผู้สูงอายุ</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>ที่<b>จอ</b> Eva Kit หาคำว่า <b>SIM</b></span></li>
</ol>
</div>
</div>

---

## เพิ่มเติม 7 (ไม่บังคับ) Smart HMI ตัวแรกของแถวที่ฉันสนใจ: โหมด SIM (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/x7-3.webp" alt="เลข 9 บรรทัด CLIENT ในโค้ด เลข 10 พิมพ์เลขโต๊ะต่อท้าย เลข 11 ปุ่ม Program to Device เลข 12 ปุ่ม Replace" style="max-height:360px"></div>
<div class="credit">ตัวอย่างในภาพคือแถวผู้สูงอายุ</div>

<div class="dots" style="font-size:.6em">

`CLIENT = "..."` → ชื่อบอร์ดบนโบรกเกอร์ ห้ามซ้ำกัน ยังไม่เห็นบนจอตอนเป็น SIM

</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 8">
<li><span>ใน <b>BENTO IDE</b> บรรทัด 72 <code>CLIENT</code> คลิกหน้าเครื่องหมายคำพูดปิดของ <code>bento-care-basic</code></span></li>
<li><span>ใน <b>BENTO IDE</b> พิมพ์ <code>-07</code> (เลขโต๊ะเรา)</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
</ol>
</div>
</div>

---

## เพิ่มเติม 7 (ไม่บังคับ) Smart HMI ตัวแรกของแถวที่ฉันสนใจ: โหมด SIM (ต่อ 3)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/x7-4.webp" alt="เลข 13 ปุ่ม OK ใต้ Upload Successful เลข 14 จอของแถวที่เลือก" style="max-height:260px"></div>
<div class="credit">ตัวอย่างในภาพคือแถวผู้สูงอายุ</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 12">
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>ที่<b>จอ</b> จด 3 อย่างที่คนหน้างานเห็น และ 1 ปุ่มที่กดได้</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> รันแถวที่เลือกได้ เห็น SIM และตอบได้ว่า "ถ้าใส่ SCENE_IP แล้ว จอนี้จะไปฟังข้อมูลจากใคร"</div>
</div>
</div>

---

## เพิ่มเติม 3 (ไม่บังคับ) ส่งไฟกะพริบลงบอร์ด

<!-- emu-ok: ทางทำที่บ้านเมื่อไม่มีบอร์ด -->

<div class="tip" style="font-size:.62em"><b>ไม่มีบอร์ด (ทำที่บ้าน):</b> กด <b>Run on Emulator</b> แล้วดูไฟ <b>RGB</b> ในแผง <b>HW</b> แถว STATUS LEDS ติดดับสลับแล้วจบ (ในแผงเป็นสีแดง บนบอร์ด Eva จริงเป็นสีน้ำเงิน)</div>

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/x3-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" style="max-height:360px"></div>
<div class="play" style="display:block"><div class="ifnot" style="font-size:.6em">ถ้าขึ้นกล่อง <b>Replace the code in the editor?</b> กดปุ่มสีม่วง <b>Open …</b> <img src="img/steps9/s02/replace-box.webp" alt="กล่องถามว่าจะแทนโค้ดในช่องไหม ปุ่มสีม่วง Open" style="height:60px;width:auto;vertical-align:middle"></div></div>
<div class="credit">ภาพสุดท้ายจาก BENTO Emulator ไฟขึ้นสีแดง บน Eva Kit จริงเป็นสีน้ำเงิน</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>Blink LED</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>ไฟกะพริบ (Blink LED)</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
</ol>
</div>
</div>

---

## เพิ่มเติม 3 (ไม่บังคับ) ส่งไฟกะพริบลงบอร์ด (ต่อ)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/x3-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 ไฟ RGB" style="max-height:360px"></div>
<div class="credit">ภาพสุดท้ายจาก BENTO Emulator ไฟขึ้นสีแดง บน Eva Kit จริงเป็นสีน้ำเงิน</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>ที่<b>บอร์ด</b> ดูไฟสีน้ำเงินกะพริบ สลับ 10 ครั้งแล้วจบ</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ไฟกะพริบ อยากให้เร็วขึ้น แก้ <code>0.5</code> เป็น <code>0.1</code> ที่บรรทัด 12 แล้วส่งใหม่</div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> ปุ่มสีจาง แปลว่ายังไม่ <b>Connect</b></div>

---

## ลองต่อเอง (ไม่บังคับ): จอเนินทราย

<!-- emu-ok: ทางทำที่บ้านเมื่อไม่มีบอร์ด -->

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/dune-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดนาฬิกาเนินทราย เลข 4 ปุ่ม Open in Python" style="max-height:340px"></div>
<div class="play" style="display:block"><div class="ifnot" style="font-size:.6em">ถ้าขึ้นกล่อง <b>Replace the code in the editor?</b> กดปุ่มสีม่วง <b>Open …</b> <img src="img/steps9/s02/replace-box.webp" alt="กล่องถามว่าจะแทนโค้ดในช่องไหม ปุ่มสีม่วง Open" style="height:60px;width:auto;vertical-align:middle"></div></div>
<div class="credit">ภาพจาก BENTO IDE</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> แถวปุ่มที่สอง กด <b>Examples</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>hmi-ambient-dune</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>Smart HMI: นาฬิกาเนินทราย (Ambient Dune)</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
</ol>
<div class="tip" style="font-size:.66em"><b>ไม่มีบอร์ด (ทำที่บ้าน):</b> กด <b>Run on Emulator</b> จอเนินทรายขึ้นพร้อมป้าย SIM แล้วชี้ วัด ตัดสิน ทำ โชว์ จาก <code>while True:</code> เหมือนเดิม</div>
</div>
</div>

---

## ลองต่อเอง (ไม่บังคับ): จอเนินทราย (ต่อ)

<!-- emu-ok: ทางทำที่บ้านเมื่อไม่มีบอร์ด -->

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s02/dune-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful" style="max-height:340px"></div>
<div class="credit">ภาพจาก BENTO IDE (หน้าต่างในภาพมาจากโปรแกรมอื่น ตำแหน่งปุ่มเหมือนกัน)</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอเนินทรายบน Eva Kit จากนั้นในช่องโค้ดหา <code>while True:</code> แล้วชี้ วัด ตัดสิน ทำ โชว์ ของจอนี้</div>
</div>
</div>

---

## ข้อเพิ่มเติมอื่น (ไม่บังคับ)

<div class="cols">
<div class="c40">
<div class="shot"><img src="img/ex/aiot-s01-12-every-sense-at-once.webp" alt="จอของตัวอย่างเพิ่มเติม 1" style="max-height:220px"></div>
<div class="credit">ภาพจาก BENTO Emulator</div>
</div>
<div style="font-size:.74em">

| เพิ่มเติม | เปิด (พิมพ์ id ใน Examples) | ควรเห็น |
|---|---|---|
| 1 | `aiot-s01-12-every-sense-at-once` แก้บรรทัด 24 เป็น `RUN_MS = 120000` | จดตาราง ทำอะไรกับบอร์ด ค่าไหนขยับ ก่อนและหลัง |
| 2 | `aiot-s01-10-board-knows-itself` | LED กี่ดวง ปุ่มกี่ปุ่ม |
| 4 | `aiot-s01-01-first-line` | ข้อความขึ้นสามที่ ป้ายบนจอ ลิ้นชัก Console และ TERMINAL |
| 6 | `hmi-ambient-evening` แก้ประโยคใน `LINES` | ประโยคของเราขึ้นจอเมื่อหมุนลูกบิด |
| 8 | ตัวอย่างของกลุ่มจาก [สนามของฉัน](https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/MY_SCENE_th.md) | ชื่อ `on_<id ของภารกิจ>()` ที่ตอบภารกิจ |
| 9 | `ui-potentiometer-rgb` | หมุนลูกบิด สีบนจอเปลี่ยนตาม (หน้าถัดไป) |

</div>
</div>

<div class="credit">ขั้นเต็มของทุกข้ออยู่ในใบงาน หัวข้อความสามารถเพิ่มเติม</div>

---

## เพิ่มเติม 9: ลูกบิดเลือกสี (ทำที่บ้านได้)

<!-- emu-ok: ทางทำที่บ้านเมื่อไม่มีบอร์ด -->

<div class="cols">
<div class="c40">
<div class="shot"><img src="img/steps9/s02/x9-emu.webp" alt="ภาพ A ลูกบิด POTEN ในแผง HW ของ BENTO Emulator" style="max-height:420px"></div>
</div>
<div style="font-size:.74em">

เปิด `ui-potentiometer-rgb` ใน Examples

- **มีบอร์ด:** กด **Program to Device** แล้วหมุนลูกบิดบน Eva Kit
- **ที่บ้าน:** กด **Run on Emulator** แล้วหมุน **POTEN** ในแผง **HW** (ภาพ A)

**ควรเห็น:** `Source: Potentiometer` เลข POT และสีเปลี่ยนตามลูกบิด

<div class="shot"><img src="img/steps9/s02/x9-eva.webp" alt="ภาพ B จอ Eva Kit จริง ลูกบิด 0 เปอร์เซ็นต์ เป็นสีแดง" style="max-height:230px"></div>
<div class="credit">A จาก BENTO Emulator (50 %) · B จาก Eva Kit จริง (0 %)</div>

</div>
</div>

---

## ไม่มีบอร์ด ทำที่บ้านได้: เพิ่มเติม 1, 2, 4

<!-- emu-ok: ทางทำที่บ้านเมื่อไม่มีบอร์ด -->

<div class="cols">
<div class="c40">
<div class="shot"><img src="img/ex/aiot-s01-12-every-sense-at-once.webp" alt="จอของตัวอย่างเพิ่มเติม 1" style="max-height:130px"></div>
<div class="shot"><img src="img/ex/aiot-s01-10-board-knows-itself.webp" alt="จอของตัวอย่างเพิ่มเติม 2" style="max-height:130px"></div>
<div class="shot"><img src="img/ex/aiot-s01-01-first-line.webp" alt="จอของตัวอย่างเพิ่มเติม 4" style="max-height:130px"></div>
<div class="credit">ภาพจาก BENTO Emulator</div>
</div>
<div style="font-size:.7em">

**เพิ่มเติม 1**<br>**ไม่มีบอร์ด (ทำที่บ้าน):** กด **Run on Emulator** แล้วในแผง **HW** ลากลูกบอล **TILT · BMI270** ไปด้านข้าง กดค้าง **CAP1** แล้ว **CAP2** เลื่อน **SLIDER** และหมุน **POTEN** สุดซ้ายไปสุดขวา ทีละอย่าง จดเลขบนจอ Emulator ลงตารางได้ครบ 4 แถว

**เพิ่มเติม 2**<br>**ไม่มีบอร์ด (ทำที่บ้าน):** กด **Run on Emulator** ไม่ต้องใช้แผง **HW** จอ Emulator บอกจำนวน LED ปุ่ม และสิ่งที่ `machine` มี ช่อง **TERMINAL** พิมพ์ชุดเดียวกัน (Emulator ตอบตามบอร์ดจำลอง เทียบกับบอร์ดจริงในคาบ)

**เพิ่มเติม 4**<br>**ไม่มีบอร์ด (ทำที่บ้าน):** กด **Run on Emulator** (Emulator เปิดหน้า Playground ให้เอง ไม่ต้องแตะการ์ด) อ่านป้ายบนจอ Emulator แตะปุ่ม **☰** สีเขียวมุมขวาล่างของจอเพื่อเปิดลิ้นชัก Console แล้วดูช่อง **TERMINAL** ครบสามที่

</div>
</div>

---

## ไม่มีบอร์ด ทำที่บ้านได้: เพิ่มเติม 6, 8, 9

<!-- emu-ok: ทางทำที่บ้านเมื่อไม่มีบอร์ด -->

<div class="cols">
<div class="c40">
<div class="shot"><img src="img/ex/hmi-ambient-evening.webp" alt="จอของตัวอย่างเพิ่มเติม 6" style="max-height:230px"></div>
<div class="credit">ภาพจาก BENTO Emulator</div>
</div>
<div style="font-size:.7em">

**เพิ่มเติม 6**<br>**ไม่มีบอร์ด (ทำที่บ้าน):** กด **Run on Emulator** แล้วคลิกป้าย **ไฟ ปิด** บนจอ Emulator ไฟ **RGB** ในแผง **HW** ติด คลิกอีกครั้งดับ

**เพิ่มเติม 8**<br>**ไม่มีบอร์ด (ทำที่บ้าน):** ขั้นนี้ใช้ Emulator อยู่แล้ว ถ้ายังไม่วาง 5 บรรทัดจาก Scene จอขึ้น SIM ได้เลย

**เพิ่มเติม 9**<br>**ไม่มีบอร์ด (ทำที่บ้าน):** กด **Run on Emulator** แล้วหมุน **POTEN** ในแผง **HW** สีบนจอเปลี่ยนตาม

</div>
</div>

---

<!-- clip:begin -->
<!-- dense-ok: หน้าคลิปสร้างจาก tools/add_clips.py การ์ดหัวข้อชุดเดียว -->
<!-- nopic-ok: หน้ารายการหัวข้อคลิป -->
## คลิปประจำสัปดาห์ที่ 2: ผสมวิดเจ็ตกับฮาร์ดแวร์ (1/3)

<div class="clip"><b>โค้ชสุ่มให้คุณ 1 หัวข้อจากการ์ดข้างล่าง</b> ทำคลิป ยาวไม่เกิน 2:00 นาที · แนะนำแนวตั้ง 9:16 (แนวนอนก็ได้) ส่งที่ space.bentoedge.com ส่งก่อนคาบ 3 หัวข้อหนึ่งมีคนได้ 3–4 คนรวมคุณ เลือกตัวอย่าง 2 ตัวจากหัวข้อที่ได้ คนในหัวข้อเดียวกันต่างกันที่คู่ตัวอย่าง และเทคนิคหรือกับดักที่แต่ละคนอธิบาย คนดูคือคนทั่วไปที่ยังไม่รู้เรื่องนี้ ไม่ใช่เฉพาะเพื่อนในห้อง</div>

<div class="cards clipcards anim-in" style="grid-template-columns:repeat(2,1fr)">
<div class="card" style="background:#124e78"><b>b1 จอสั่งฮาร์ดแวร์ (UI → HW)</b>แตะหรือเลื่อนบนจอ แล้ว Eva Kit ทำงานจริง เหตุการณ์ clicked, toggled, value_changed → gpio.led เปิด ปิด หรือหรี่ และ ui.tone <i>(จอ → บอร์ด สั่งงาน)</i><span class="where">เลือก 2 ตัวอย่าง: <a href="https://ide.bentoedge.com/?example=aiot-lvgl-sec2-eva-ex03-led-control" target="_blank">ตอนที่ 2 · UI→HW · 03. LED Control (Eva Kit)</a> · <a href="https://ide.bentoedge.com/?example=aiot-lvgl-sec2-eva-ex04-switch-toggle" target="_blank">สวิตช์สลับไฟบนจอ (Switch Toggle, Eva Kit)</a> · <a href="https://ide.bentoedge.com/?example=aiot-lvgl-sec2-eva-ex06-hw-led-control" target="_blank">ปุ่มและสไลเดอร์คุมไฟจริง (HW LED Control, Eva Kit)</a> · <a href="https://ide.bentoedge.com/?example=aiot-s04-05-sound-feedback" target="_blank">เสียงตอบรับตอนแตะปุ่ม (Sound feedback)</a></span><span class="where">เทคนิค: เช็ก ev["handle"] ว่าเป็นวิดเจ็ตตัวไหน · แปลง 0–255 เป็น 0–100 %</span><span class="where">กับดัก: ลืมเช็ก ev["handle"] แล้วปุ่มไหนถูกกดก็ทำงานเหมือนกันหมด</span></div>
<div class="card" style="background:#6a1b9a"><b>b2 ฮาร์ดแวร์ขึ้นหน้าปัด (HW → ค่าเดียวบนจอ)</b>เซนเซอร์หรือปุ่มจริงหนึ่งตัวขับวิดเจ็ตหนึ่งตัว ลูกบิด → Arc, เอียงบอร์ด → Arc หรือ Scale, BMM350 → Compass + Seg7, ปุ่มจริง → Led <i>(บอร์ด → จอ แสดงผล)</i><span class="where">เลือก 2 ตัวอย่าง: <a href="https://ide.bentoedge.com/?example=aiot-lvgl-sec3-eva-ex02-arc-gauge" target="_blank">หน้าปัดวงแหวนตามลูกบิด (Arc Gauge, Eva Kit)</a> · <a href="https://ide.bentoedge.com/?example=aiot-lvgl-sec3-ex09-arc-roll" target="_blank">วงแหวนบอกมุมเอียงซ้ายขวา (Arc Roll Indicator)</a> · <a href="https://ide.bentoedge.com/?example=aiot-lvgl-sec3-ex10-scale-pitch" target="_blank">หน้าปัดเข็มบอกมุมก้มเงย (Scale Pitch Indicator)</a> · <a href="https://ide.bentoedge.com/?example=aiot-s08-06-compass-readout" target="_blank">เข็มทิศพร้อมตัวเลของศา (Compass readout)</a> · <a href="https://ide.bentoedge.com/?example=aiot-lvgl-sec2-eva-ex07-hw-button-status" target="_blank">สถานะปุ่มจริงบนจอ (HW Button Status, Eva Kit)</a></span><span class="where">เทคนิค: แปลงช่วงดิบเป็นมุมหรือ 0–100 · อัปเดตเฉพาะตอนค่าเปลี่ยน (เข็มทิศ: เกิน 1 องศา) · Seg7 ใช้ .text() ส่วน .value() เงียบ</span><span class="where">กับดัก: Seg7 ต้องใช้ .text() ถ้าใช้ .value() จะเงียบ ไม่ขึ้นตัวเลขและไม่มี error</span></div>
</div>

---

<!-- dense-ok: หน้าคลิปสร้างจาก tools/add_clips.py การ์ดหัวข้อชุดเดียว -->
<!-- nopic-ok: หน้ารายการหัวข้อคลิป -->
## คลิปประจำสัปดาห์ที่ 2: ผสมวิดเจ็ตกับฮาร์ดแวร์ (2/3)

<div class="cards clipcards anim-in" style="grid-template-columns:repeat(2,1fr)">
<div class="card" style="background:#00695c"><b>b3 ค่าตามเวลา (HW → Chart และ Bar)</b>เก็บค่าจากเซนเซอร์ซ้ำ ๆ แล้ววาดเป็นเส้นหรือแถบ ความเร่ง ไจโร และระดับเสียง <i>(บอร์ด → จอ แสดงผลตามเวลา)</i><span class="where">เลือก 2 ตัวอย่าง: <a href="https://ide.bentoedge.com/?example=aiot-lvgl-sec3-ex03-accel-chart" target="_blank">กราฟความเร่ง XYZ จาก BMI270 (Accelerometer Chart)</a> · <a href="https://ide.bentoedge.com/?example=dash-gyro-chart" target="_blank">Gyroscope 3-Axis Chart</a> · <a href="https://ide.bentoedge.com/?example=aiot-s08-02-mic-sound-level-meter" target="_blank">เครื่องวัดระดับเสียงในห้อง (Sound level meter)</a></span><span class="where">เทคนิค: add_series สร้างเส้นข้อมูล · อัตราเก็บค่ากับความกว้างกราฟ · ปรับสเกลให้พอดี min/max ของกราฟ</span><span class="where">กับดัก: ช่วง min/max ของกราฟต้องครอบช่วงค่าเซนเซอร์ ไม่งั้นเส้นติดขอบกราฟ</span></div>
<div class="card" style="background:#bf360c"><b>b4 วงปิดและหลายหน้าจอ</b>สัมผัสเข้า แล้วจอและ LED ตอบกลับ และเซนเซอร์หลายตัวบนหลายแท็บ แถบสัมผัส CAPSENSE → Seg7 + Bar + LED, Tabview สามแท็บ <i>(สัมผัส → จอ + LED และเซนเซอร์หลายตัว → แท็บ)</i><span class="where">เลือก 2 ตัวอย่าง: <a href="https://ide.bentoedge.com/?example=aiot-s05-01-capsense-dimmer" target="_blank">สไลเดอร์สัมผัสหรี่ไฟ (CapSense dimmer)</a> · <a href="https://ide.bentoedge.com/?example=aiot-lvgl-sec3-eva-ex08-real-dashboard" target="_blank">แดชบอร์ดสามแท็บจากเซนเซอร์จริง (Real Sensor Dashboard, Eva Kit)</a></span><span class="where">เทคนิค: คงค่าล่าสุดไว้เมื่อยกนิ้วออก · จัดหน้าจอด้วยแท็บ</span><span class="where">กับดัก: ตอนยกนิ้วค่าดิบติดลบได้ ถ้าใช้ตรง ๆ จอและ LED จะกระโดด ต้องค้างระดับล่าสุดไว้</span></div>
</div>

---

<!-- dense-ok: หน้าคลิปสร้างจาก tools/add_clips.py โครงคลิปและเกณฑ์ชุดเดียว -->
## คลิปประจำสัปดาห์ที่ 2: ผสมวิดเจ็ตกับฮาร์ดแวร์ (3/3): สิ่งที่คลิปต้องบอก ยาวไม่เกิน 2:00 นาที

![bg right:34% 78%](img/dots/s02/gauge-dots.webp)

<ol class="story" style="font-size:.7em;padding-left:1.1em;margin:.15em 0">
<li><b>คลิปนี้ช่วยให้เข้าใจอะไร</b> บอกตั้งแต่ต้น ชื่อคลิปคือสิ่งที่คนดูจะเข้าใจ เป็นคำง่าย ๆ เช่น "แตะปุ่มบนจอแล้วไฟจริงติดได้อย่างไร" คนดูคือคนทั่วไปที่ไม่มีพื้นฐาน</li>
<li><b>ทำงานอย่างไร</b> สร้างวิดเจ็ต → อัปเดตค่า → รับเหตุการณ์หรืออ่านฮาร์ดแวร์ ชี้บรรทัดโค้ดคู่กับสิ่งที่เปลี่ยนบนจอ อธิบายศัพท์เทคนิคทุกคำให้เข้าใจง่าย</li>
<li><b>เทคนิคและข้อผิดพลาด</b> เขียนอย่างไรให้ทำงานดี และมือใหม่มักพลาดตรงไหน ตามที่การ์ดบอก</li>
<li><b>สรุป</b> ตอนนี้คนดูเข้าใจอะไรแล้ว ใน 1–2 ประโยค</li>
</ol>
<div style="font-size:.66em;margin:.1em 0">ภาพในคลิปคือหน้าจอของตัวอย่างที่กำลังรัน จาก Emulator หรือ Eva Kit ใช้ประกอบคำอธิบาย</div>

<div class="dots">

**วิธีชี้ ตัวอย่างจาก Arc Gauge**

A `arc.value(p)` → วงโค้งบนจอขยับตามลูกบิด (ภาพ A)
B `val_l.text(str(p) + "%")` → ตัวเลขกลางวงเปลี่ยนตาม (ภาพ B)

</div>

<div class="tip"><b>ตัดสินโดยให้คนที่ไม่มีพื้นฐานดูแล้วเข้าใจ</b> ☐ บอกตั้งแต่ต้นว่าช่วยให้เข้าใจอะไร ชัดสำหรับคนที่ไม่มีพื้นฐาน · ☐ สามขั้นชี้ทั้งบรรทัดโค้ดและสิ่งที่เปลี่ยนบนจอ ศัพท์ทุกคำมีคำอธิบาย · ☐ เทคนิคและข้อผิดพลาดถูกต้อง · ☐ สรุปได้ว่าคนดูเข้าใจอะไรแล้ว<br>ห้ามมีรหัส Wi-Fi รหัสผ่าน PIN ชื่อจริง หรือ IP ในคลิป <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/clips/README_th.md" target="_blank">อ่านกติกาเต็ม</a></div>

---

<!-- clip:end -->

<!-- nopic-ok: หน้าการบ้าน วิดีโอ -->

## การบ้าน: ดูวิดีโอ 3 เรื่อง แล้วตอบเรื่องละ 1 ข้อ

<div class="hw3">
<!-- video:RfhgL6lJMj0 -->
<div class="vid">
<iframe width="208" height="117" src="https://www.youtube.com/embed/RfhgL6lJMj0" title="IoT- Internet of Things : เรามาถึงจุดนี้ได้ยังไง" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>IoT- Internet of Things : เรามาถึงจุดนี้ได้ยังไง</b> ช่อง กสทช. / NBTC Thailand ราว 5 นาที <a href="https://www.youtube.com/watch?v=RfhgL6lJMj0" target="_blank" rel="noopener">youtube.com/watch?v=RfhgL6lJMj0</a></p>
<p><b>ดูแล้วตอบ:</b> ในระบบของคอร์สนี้ ชิ้นไหนคืออุปกรณ์หน้างาน ชิ้นไหนคือจอ HMI และชิ้นไหนคือแอปมือถือ</p>
</div>
</div>
<!-- /video:RfhgL6lJMj0 -->
<!-- video:ldYzbV0NDp8 -->
<div class="vid">
<iframe width="208" height="117" src="https://www.youtube.com/embed/ldYzbV0NDp8" title="What is Design Thinking? | IDEO U" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>What is Design Thinking? | IDEO U</b> ช่อง IDEO U ราว 2 นาที <a href="https://www.youtube.com/watch?v=ldYzbV0NDp8" target="_blank" rel="noopener">youtube.com/watch?v=ldYzbV0NDp8</a></p>
<p><b>ดูแล้วตอบ:</b> ก่อนเลือกเซนเซอร์หรือบอร์ด เราต้องรู้อะไรเกี่ยวกับผู้ใช้หน้างานบ้าง</p>
</div>
</div>
<!-- /video:ldYzbV0NDp8 -->
<!-- video:l0iJ7P2OtkU -->
<div class="vid">
<iframe width="208" height="117" src="https://www.youtube.com/embed/l0iJ7P2OtkU" title="Empathy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>Empathy</b> ช่อง IDEO.org ราว 1 นาที <a href="https://www.youtube.com/watch?v=l0iJ7P2OtkU" target="_blank" rel="noopener">youtube.com/watch?v=l0iJ7P2OtkU</a></p>
<p><b>ดูแล้วตอบ:</b> ถ้าได้คุยกับคนคุมเครื่องจักร 5 นาที คำถามแรกที่เราจะถามคืออะไร</p>
</div>
</div>
<!-- /video:l0iJ7P2OtkU -->
</div>

<div class="tip" style="font-size:.7em"><b>คลิปสัปดาห์ที่ 2</b> ดูหัวข้อที่ได้ในหน้าก่อน ส่งก่อนคาบ 3</div>

---

<!-- dense-ok: สรุปท้ายคาบ -->
## สรุปท้ายคาบ (5 นาที)

<style scoped>.c40{font-size:.82em} .c40 img{max-height:84px!important}</style>

<div class="cols">
<div>

```
s02 | กิจกรรม _ | มั่นใจ _/5 | ติด: ___ | ต่อไป: ___
```

**เมื่อจบคาบนี้**

<ol class="anim-in" style="font-size:.86em">
<li>ฉันบอกได้ว่าจอคือต้นไม้ของ widget และลูปแก้ค่าของชิ้นเดิมด้วย <code>arc.value(p)</code></li>
<li>ฉันหมุนลูกบิดหรือแตะแถบสัมผัสแล้วเห็นตัวเลขบนจอเปลี่ยนตามมือ และบอกได้ว่าจอแบบไหนที่ลูกค้ายอมจ่าย</li>
<li>ฉันชี้การ์ด Emulator บนเครื่องเดียวกัน ในตัวช่วยตั้งค่า และบอกได้ว่าทำไม Eva ขึ้น SIM</li>
<li>ฉันอ่านการ์ดภารกิจของ Scene แยกผล ผ่าน ไม่ผ่าน ยังตัดสินไม่ได้ และบอกได้ว่าตัวเลขมาจากบอร์ดหรือ Scene จำลอง</li>
</ol>

</div>
<div class="c40">

<div class="goal">

**ก่อนคาบ 3**
- ส่งคลิปสัปดาห์ที่ 2 ที่ space.bentoedge.com
- สนามของฉัน: Design Thinking ขั้น Empathize นัดคุยคนหน้างานจริง 1 คนก่อนคาบ 5 (ใบงานข้อ 5)
- ลอง [`aiot-s01-11-lights-and-a-button`](https://ide.bentoedge.com/?example=aiot-s01-11-lights-and-a-button) ส่งลง Eva Kit ด้วย Program to Device (บอร์ดมีปัญหา: ใน BENTO Emulator)

</div>

<div class="shot"><img src="img/dots/s02/gauge-dots.webp" alt="เกจวงโค้ง A วงโค้งสีฟ้า B เลขเปอร์เซ็นต์กลางวง" style="max-height:120px"></div>
<div class="credit">ภาพจาก BENTO Emulator, ตัวอย่าง aiot-lvgl-sec3-eva-ex02-arc-gauge</div>

<div class="dots">

A `arc.value(p)` → วงโค้งสีฟ้ายาวตามค่า p จากลูกบิด (ภาพ A)
B `val_l.text(str(p) + "%")` → เลขเปอร์เซ็นต์กลางวง (ภาพ B)

</div>

<div class="coach"><b>เรื่องจากหน้างาน</b> โค้ชเล่า 1 เรื่องจริงที่รู้ช้าแล้วเสียหาย</div>

</div>
</div>

---

<!-- _class: sec -->
<!-- nopic-ok: หน้าปิดคาบ -->

# เจอกันคาบ 3

<div class="lead">คาบหน้า: อ่านปุ่ม สัมผัส ลูกบิด IMU ไมค์ บน Eva Kit และเขียนลูปเดียวที่ทำหลายงานต่างรอบเวลา</div>

<div class="chal"><b>การบ้านท้าทาย:</b> หาให้เจอว่าไฟดวงไหนบน Eva Kit ชื่อที่โปรแกรมเรียกไม่ตรงกับสีจริง</div>
