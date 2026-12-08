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

<div class="shot" style="text-align:center"><img src="img/dots/s02/chain-in-scene.webp" alt="Emulator Eva Kit ① Pot 50 % และ BENTO Scene ② Knob (%) 50 ของชิ้น Your Eva Kit" style="max-height:190px"></div>

<div class="credit">Emulator + BENTO Scene 0.7.3 บนเครื่องเดียวกัน (โหมด 1) ภาพเดียวกัน ① Pot 50 % ② Knob (%) 50 ค่าเดียวกันไปถึง Scene · ใบงาน sessions/s02-kickoff/README.md</div>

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
<div class="shot"><img src="img/dots/s02/gauge-dots.webp" alt="เกจวงโค้ง ① วงโค้งสีฟ้า ② เลขเปอร์เซ็นต์กลางวง" style="max-height:150px"></div>
<div class="credit">ภาพจาก BENTO Emulator, ตัวอย่าง aiot-lvgl-sec3-eva-ex02-arc-gauge</div>

<div class="dots">

① `arc.value(p)` → วงโค้งสีฟ้ายาวตามค่า p จากลูกบิด (ภาพ ①)
② `val_l.text(str(p) + "%")` → เลขเปอร์เซ็นต์กลางวง (ภาพ ②)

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

## เตรียมสนาม: ทำให้ครบก่อนเริ่มกิจกรรม

<div class="play">
<div>
<div class="shot"><img src="img/dots/s02/welcome-eva-pick.webp" alt="การ์ดเลือกบอร์ดของ BENTO IDE เลข ① อยู่ที่การ์ด PSoC Edge Eval Kit ถัดจากการ์ด TESAIoT Dev Kit ซ้ายสุด" style="max-height:300px"></div>
<div class="credit">ภาพจาก BENTO IDE ใน Chrome ที่เพิ่งเปิดครั้งแรก ตัดเหลือแถวการ์ดบอร์ด · ① การ์ด PSoC Edge Eval Kit คือขั้น 2</div>
</div>
<div>
<ol class="steps">
<li><span>เปิด <code>https://ide.bentoedge.com/</code> ด้วย <b>Chrome หรือ Edge</b></span></li>
<li><span>กด <b>Welcome</b> (แถบบนสุด) คลิกการ์ด <b>PSoC Edge Eval Kit</b> (คือ Eva Kit) ไม่ใช่การ์ด TESAIoT Dev Kit ซ้ายสุด แล้วกด <b>×</b> ปิดหน้า Welcome</span></li>
<li><span>ถ้าโค้ชบอก: กด <b>Flash this board →</b> ทำตามหน้าต่าง Remote Flash (ขั้นละเอียดในใบงาน) รอ <b>Flash complete</b> แล้วถอดสายทุกเส้น 10 วินาที</span></li>
<li><span>Eva Kit: เสียบสาย USB-C เข้าช่อง KitProg3 กด <b>Connect</b> (ขวาบน) เลือก <b>KitProg3 CMSIS-DAP</b></span></li>
<li><span>reTerminal: เสียบไฟ รอหน้า BENTO ขึ้น เปิดครั้งแรกให้ทำตามหน้าตั้งค่า (Wi-Fi วันเวลา)</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ป้ายข้างปุ่ม Connect ขึ้น <b>Connected · PSoC Edge Eval Kit</b> (บอร์ดมีปัญหา: Run on Emulator ปุ่มต้องพร้อมกด)</div>
</div>
</div>

---

## เตรียมสนาม: ทำให้ครบก่อนเริ่มกิจกรรม (ต่อ)

<div class="shot" style="text-align:center"><img src="img/dots/s02/eva-card.webp" alt="การ์ด PSoC Edge Eval Kit ในหน้า Welcome คือ Eva Kit บอร์ดที่เราเสียบสาย USB-C" style="max-height:300px"></div>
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
<div class="shot tall"><img src="img/course/s00-auto-eva.webp" alt="จอ Eva Kit ถังน้ำ ป้าย SIM"></div>
<div class="credit">ภาพจากคาบ 1 โปรแกรมถังน้ำตัวเดียวกันบนจอ Eva Kit</div>
</div>
<div>
<p style="font-size:.82em">คาบ 1 ถังน้ำใน Scene ต่อกับโปรแกรมใน Emulator ขึ้น <b>LIVE</b> แต่ส่งโปรแกรมเดียวกันลง Eva Kit ป้ายเป็น <b>SIM</b></p>
<ol class="steps">
<li><span>เปิดไฟล์ถังน้ำของคาบ 1 หาบรรทัด <code>SCENE_IP</code></span></li>
<li><span><b>ทาย</b> <code>127.0.0.1</code> คือเครื่องไหน เมื่อรันบน Emulator และเมื่อรันบน Eva Kit จดคำตอบไว้</span></li>
<li><span>เก็บคำตอบไว้ เฉลยด้วยตัวเองในกิจกรรม 2 จากตัวช่วยตั้งค่าของ Scene</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> บรรทัด <code>SCENE_IP</code> และคำทายของเราสองข้อ</div>
</div>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ไม่มีไฟล์ถังน้ำของคาบ 1 ขอไฟล์เฉลยจากโค้ช นิสัยเดิม: ไม่ใส่รหัส Wi-Fi หรือรหัสผ่านจริงในไฟล์ที่จะแชร์ ในคลิป หรือในแชตกลุ่ม</div>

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
<div class="shot"><img src="img/dots/s02/chain-board.webp" alt="BENTO Emulator ① ลูกบิด POTEN อ่าน 49310 ② เกจบนจอ Eva ขึ้น 75%" style="max-height:230px"></div>
<div class="credit">① ลูกบิด POTEN = กล่อง 1 ② เกจบนจอ Eva = กล่อง 3 · สองส่วนตัดจากภาพเดียวกันของ BENTO Emulator ลูกบิดอ่าน 49310 (ราว 75%) เกจบนจอขึ้น 75% ตรงกัน</div>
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
<div class="shot"><img src="img/ex/hmi-ambient-evening.webp" alt="จอหน้าต่างยามเย็น นาฬิกา คำบรรยาย และปุ่มโคมไฟ" style="max-height:250px"></div>
<div class="credit">ภาพจาก BENTO Emulator, ตัวอย่าง <a href="https://ide.bentoedge.com/?example=hmi-ambient-evening" target="_blank">hmi-ambient-evening</a></div>
</div>
<div>
<ol class="steps">
<li><span><b>เลือกบอร์ดในหน้า Welcome ก่อน</b> แล้วเปิด <a href="https://ide.bentoedge.com/?example=hmi-ambient-evening" target="_blank"><code>hmi-ambient-evening</code></a> กด <b>Open in Python</b> บรรทัด 1 <code>SCENE_IP = ""</code> ปล่อยว่าง กด <b>Program to Device</b> (ถามแทนที่ กด <b>Replace</b>)</span></li>
<li><span>แตะไอคอนโคมไฟบนจอบอร์ด ดูโคมไฟเปลี่ยนเป็นเปิด</span></li>
<li><span>หา <code>while True:</code> แล้วชี้ <code>ui.poll()</code> <code>knob()</code> <code>set_lamp()</code> <code>put()</code></span></li>
<li><span>จับคู่สี่บรรทัดนี้กับ วัด ตัดสิน ทำ โชว์</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ทั้งสี่อย่างอยู่ในลูปเดียว แตะหรือหมุนเมื่อไร รอบถัดไปก็เห็นผล</div>
<div class="hasb"><b>บอร์ดมีปัญหา:</b> Run on Emulator แล้วแตะโคมไฟบนจอจำลอง</div>
</div>
</div>

---

## จอคือต้นไม้ของ object (LVGL ขั้น 1)

<div class="cols">
<div class="c45">
<div class="shot"><img src="img/dots/s02/gauge-dots.webp" alt="จอ Eva Kit ① เกจวงโค้ง ② เลขเปอร์เซ็นต์กลางวง" style="max-height:200px"></div>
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

① `arc.value(p)` → วงโค้งสีฟ้ายาวตามค่า p จากลูกบิด (ภาพ ①)
② `val_l.text(str(p) + "%")` → เลขเปอร์เซ็นต์กลางวง (ภาพ ②)

</div>

</div>
</div>

<div class="no">โมดูล <code>ui</code> ที่เราใช้สร้าง widget และเปลี่ยนค่าได้ ส่วน style, flex/grid, timer และการเลือกฟอนต์ของ LVGL ตัวเต็ม ไม่มีใน <code>ui</code> เราเรียนเป็นแนวคิดในคาบหลัง</div>

---

## LVGL ต่อจอ: จอคือต้นไม้ของ object ที่เห็นบนบอร์ดจริง

<style scoped>.think,.see,.warn{font-size:.68em}</style>

![bg right:34% contain](img/dots/s02/hello-dots.webp)

<div class="play" style="display:block">
<ol class="steps" style="font-size:.74em">
<li><span><b>เลือกบอร์ด PSoC Edge Eval Kit ในหน้า Welcome ก่อน</b> แล้วเปิด <a href="https://ide.bentoedge.com/?example=aiot-lvgl-sec2-ex01-hello-world" target="_blank"><code>aiot-lvgl-sec2-ex01-hello-world</code></a> กด <b>Open in Python</b></span></li>
<li><span>ต่อ Eva Kit ทาง USB กด <b>Connect</b> เลือก <b>KitProg3</b> แล้วกด <b>Program to Device</b> (บอร์ดมีปัญหา: Run on Emulator)</span></li>
<li><span>มองจอ Eva Kit แล้วนับว่ามีกี่ชิ้นซ้อนกัน: พื้นหลังเต็มจอ ป้ายหัวเรื่อง ป้ายใหญ่กลางจอ ป้ายคำอธิบาย และป้ายท้ายจอ (ภาพ ① ป้ายใหญ่ ② หัวเรื่อง ③ พื้นหลัง)</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ป้ายแต่ละชิ้นวางทับพื้นหลังที่ตำแหน่งของตัวเอง ตัวอย่างรันครบเวลาแล้วขึ้นข้อความว่ากดปุ่มไม่ได้</div>
<div class="think"><b>เทคนิค LVGL</b> <code>ui.screen()</code> เป็นราก พื้นหลัง <code>ui.Panel</code> เต็มจอเป็นชิ้นแรก แล้ว <code>ui.Label</code> ซ้อนทีละชิ้น ตำแหน่ง <code>x y</code> สี <code>color=</code> และขนาด <code>value=</code> คือ style ของแต่ละชิ้น</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> จอว่างหรือค้างตั้งแต่ต้น กด <b>Program to Device</b> ใหม่ จอรันครบเวลาแล้วจะกดไม่ได้ ให้กดใหม่เพื่อดูซ้ำ</div>

---

<!-- _class: sec -->
<!-- nopic-ok: หน้าคั่นตอน กิจกรรมของวันนี้ -->

<div class="when">0:45 – 2:45 ลงมือ</div>

# กิจกรรมของวันนี้

<div class="flow"><b>กิจกรรม 1<br>จอคือต้นไม้ของ object</b><i>→</i><b>กิจกรรม 2<br>ตัวช่วยตั้งค่าของ Scene</b><i>→</i><b>กิจกรรม 3<br>จอ reTerminal</b><i>→</i><b>กิจกรรม 4<br>ภารกิจของ Scene</b></div>

<div class="lead">ทางหลักคือบอร์ดของเรา Eva Kit กด Program to Device และ reTerminal ใส่ BENTO PIN บอร์ดมีปัญหา: Run on Emulator ทำคนเดียวได้ทุกข้อ</div>

<div class="tip"><b>เปิดตัวอย่างทุกครั้ง</b> กด <b>Examples</b> พิมพ์ชื่อใน <b>Search examples...</b> คลิกการ์ด แล้วกด <b>Open in Python</b> หรือเปิดจากลิงก์ในสไลด์ ห้ามวางโค้ดลงช่องแก้โค้ดตรง ๆ (จะขึ้น <code>KeyError: picture 'mci_d0'</code>)<br>หน้าต่าง "รูปยังไม่ได้เก็บ" ที่ให้เลือก Continue แปลว่าเปิดผิดทาง กด Cancel แล้วเปิดใหม่ ถ้าขึ้น "No examples match" รอ 2 ถึง 7 วินาทีแล้วดูอีกครั้ง<br>ลิงก์ในสไลด์เปิดแท็บใหม่ที่ยังไม่ Connect งานบนบอร์ดทำในแท็บที่ขึ้น Connected สาย USB ใช้ได้ทีละแท็บ <b>Program to Device</b> ถามว่าแทนที่โปรแกรมเดิมไหม กด <b>Replace</b></div>

<div class="chal"><b>ชื่อบอร์ด</b> eva-&lt;เลขโต๊ะ&gt; <b>พัก</b> 2:00 <b>ติดขัด</b> ใบงานข้อ 8</div>

---

## กิจกรรม 1 ขั้น 1: ทายก่อนรัน Hello World แล้วนับชิ้นบนจอ

<div class="play">
<div>
<div class="shot"><img src="img/dots/s02/hello-dots.webp" alt="จอ Hello World ① ข้อความกลางจอ ② หัวเรื่อง ③ พื้นน้ำเงิน" style="max-height:220px"></div>
<div class="credit">ภาพจาก BENTO Emulator, ตัวอย่าง <a href="https://ide.bentoedge.com/?example=aiot-lvgl-sec2-ex01-hello-world" target="_blank">aiot-lvgl-sec2-ex01-hello-world</a></div>

<div class="dots">

① `t = "Hello BUU!"` → ข้อความกลางจอ แก้ในขั้น 4 (ภาพ ①)
② `ui.Label(t, x=cx(t, 14), y=17, ...)` → หัวเรื่องบนสุด (ภาพ ②)
③ `ui.Panel(x=0, y=0, w=W, h=H, color=0x003A57, ...)` → พื้นน้ำเงินเต็มจอ (ภาพ ③)

</div>
</div>
<div>
<ol class="steps">
<li><span>เปิด <a href="https://ide.bentoedge.com/?example=aiot-lvgl-sec2-ex01-hello-world" target="_blank"><code>aiot-lvgl-sec2-ex01-hello-world</code></a> กด <b>Open in Python</b></span></li>
<li><span><b>ทาย</b> นับ <code>ui.Label(</code> ในโค้ด จดว่าจอจะมีข้อความกี่บรรทัด</span></li>
<li><span><b>รัน</b> กด <b>Program to Device</b> (ถามแทนที่ กด <b>Replace</b>) นับบนจอ เทียบกับที่ทาย</span></li>
<li><span><b>แก้ 1 จุด</b> เปลี่ยน <code>"Hello BUU!"</code> เป็น <code>"Hello Table 07"</code> (เลขโต๊ะเรา) กด <b>Program to Device</b> อีกครั้ง</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> พื้นสีน้ำเงิน ข้อความหลายบรรทัด (ในโค้ดมี 6 ป้าย แต่แถบส้มท้ายตัวอย่างทับบรรทัดที่ 4 จอจึงเห็น 5 ข้อความ ให้นับเฉพาะป้ายก่อนลูป <code>ui.poll</code>) ข้อความกลางจอเปลี่ยนตามที่แก้ TERMINAL ขึ้น <code>ex01_hello_world: done - widgets stay on screen</code></div>
<div class="hasb"><b>บอร์ดมีปัญหา:</b> Run on Emulator นับบนจอจำลอง</div>
</div>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ตัวอย่างจบใน 2 วินาทีแต่ภาพยังค้างบนจอ คือปกติ ถ้าขึ้น <code>SyntaxError</code> ดูว่าเครื่องหมายคำพูดครบสองข้าง</div>

---

## กิจกรรม 1 ขั้น 2: หมุนลูกบิดให้เกจบนจอขยับตาม

<div class="play">
<div>
<div class="shot"><img src="img/steps/s02/s02-04-emulator-after.webp" alt="BENTO Emulator: ① ลูกบิด POTEN ในแผง HW หมุนไปทางขวา ② เกจบนจอขึ้นเป็น 75%" style="max-height:370px"></div>
<div class="credit">ภาพจาก BENTO Emulator, ตัวอย่าง <a href="https://ide.bentoedge.com/?example=aiot-lvgl-sec3-eva-ex02-arc-gauge" target="_blank">aiot-lvgl-sec3-eva-ex02-arc-gauge</a> · ① ลูกบิด POTEN (ขั้น 2) ② เกจ (ภาพนี้หลังหมุนแล้ว เกจขึ้นเป็น 75%)</div>
</div>
<div>
<ol class="steps">
<li><span><b>เลือกบอร์ดในหน้า Welcome ก่อน</b> แล้วเปิด <a href="https://ide.bentoedge.com/?example=aiot-lvgl-sec3-eva-ex02-arc-gauge" target="_blank"><code>aiot-lvgl-sec3-eva-ex02-arc-gauge</code></a> กด <b>Open in Python</b> แล้วกด <b>Program to Device</b> (ถามแทนที่ กด <b>Replace</b>)</span></li>
<li><span>หมุนลูกบิด <b>POTEN</b> บนบอร์ดจากซ้ายสุดไปขวาสุด</span></li>
<li><span><b>อ่าน</b> ในแผง <b>OUTLINE</b> คลิก <code>read_raw()</code> แล้ว <code>show_percent()</code> ค่าดิบ 0–4095 ถูกแปลงเป็น 0–100 ก่อนส่งให้ <code>arc.value(p)</code></span></li>
<li><span><b>แก้ 1 จุด</b> ทายก่อนว่าอะไรจะเปลี่ยน แล้วแก้ <code>COL_ARC = 0x00BCD4</code> เป็น <code>0x9E9E9E</code> (สีเทา) กด Program to Device อีกครั้ง</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> เกจและเลขเปอร์เซ็นต์กลางวงขยับตามลูกบิด หลังแก้ เกจเป็นสีเทา ตัวอย่างเดิน 2 นาทีแล้วจบ</div>
<div class="hasb"><b>บอร์ดมีปัญหา:</b> Run on Emulator กด <b>HW</b> หมุน <b>POTEN</b></div>
</div>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> เกจไม่ขยับ ดูว่าหมุน POTEN (บน Emulator เปิดแผง HW ก่อน) ไม่ใช่แถบอื่น บนบอร์ด ข้อความแรกใน TERMINAL อาจหายหลังส่งโปรแกรม ให้ดูที่จอบอร์ด</div>

---

## กิจกรรม 1 ขั้น 3: แตะแผ่นสัมผัส แล้วจดว่าตัวเลขไหนเปลี่ยน

<div class="play">
<div>
<div class="shot"><img src="img/dots/s02/capsense-dots.webp" alt="จอ CapSense Card ① ป้าย BTN 0 ② แถบและเลข SLIDER POSITION ③ ตัวนับ Touch Events" style="max-height:190px"></div>
<div class="credit">ภาพจาก BENTO Emulator, ตัวอย่าง <a href="https://ide.bentoedge.com/?example=dash-capsense" target="_blank">dash-capsense</a></div>

```python
b0, b1 = sensors.capsense.buttons()   # บรรทัด 74
btn0_label.text("  BTN 0: TOUCHED  ")  # บรรทัด 79
slider_bar.value(slider)              # บรรทัด 102
touch_count += 1                      # บรรทัด 94
```

<div class="dots">

① `btn0_label.text(...)` → ป้าย BTN 0 เปลี่ยนเป็น TOUCHED ตอนแตะ
② `slider_bar.value(slider)` → แถบและเลข % ตามนิ้ว
③ `touch_count += 1` → ตัวนับ Touch Events เพิ่มหนึ่งทุกครั้งที่เริ่มแตะ

</div>
</div>
<div>
<ol class="steps">
<li><span><b>เลือกบอร์ดในหน้า Welcome ก่อน</b> แล้วเปิด <a href="https://ide.bentoedge.com/?example=dash-capsense" target="_blank"><code>dash-capsense</code></a> กด <b>Program to Device</b> (ถามแทนที่ กด <b>Replace</b>)</span></li>
<li><span>แตะแผ่นสัมผัสบนบอร์ดทีละปุ่ม แล้วเลื่อนนิ้วบนแถบจากซ้ายไปขวา</span></li>
<li><span><b>ทำเอง</b> ดูที่จอบอร์ด จดว่าแตะอะไรแล้วตัวเลขไหนเปลี่ยน TERMINAL ขึ้น <code>Source: CapSense</code> คงที่ โปรแกรมนี้ไม่หยุดเอง</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> CapSense Card มีป้าย BTN 0 BTN 1 แถบ SLIDER POSITION และตัวนับ Touch Events ที่ตอบเมื่อแตะ</div>
<div class="hasb"><b>บอร์ดมีปัญหา:</b> Run on Emulator แตะในแผง HW ดูบรรทัดล่างสุด <code>B0=… B1=… Slider=…%</code></div>
</div>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ตัวเลขไม่ขยับ ดูว่าแตะที่แผ่นสัมผัสของบอร์ด (บน Emulator แตะในแผง HW ไม่ใช่บนจอจำลอง) เก็บคำตอบไว้ หน้าถัดไปถามว่าคนหน้างานอ่านตัวเลขนี้แล้วรู้ไหมว่าปกติหรือไม่</div>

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

<div class="shot"><img src="img/steps/s02/s02-06-scene-3modes.webp" alt="หน้าต่าง ตัวช่วยตั้งค่า ถาม จะใช้แบบไหน มีการ์ดสามใบ หมายเลข 1 2 3" style="max-height:250px"></div>
<div class="credit">ภาพจาก BENTO Scene หน้าต่างตัวช่วยตั้งค่า เลข ①②③ บนภาพคือการ์ดสามใบ</div>

<div class="cols">
<div>
<ol class="steps" style="font-size:.78em">
<li><span>ใน BENTO Scene กด <b>ตั้งค่า</b> › <b>การเชื่อมต่อ</b> › <b>เครือข่าย</b> แล้วกดปุ่ม <b>เปิดตัวช่วยตั้งค่า</b></span></li>
<li><span>หน้าต่าง <b>ตัวช่วยตั้งค่า</b> ถาม <b>จะใช้แบบไหน?</b> อ่านการ์ด ① <b>Emulator บนเครื่องเดียวกัน</b></span></li>
<li><span>ดูเส้นในการ์ด ① Scene กับ Emulator คุยกันผ่าน <code>127.0.0.1</code> บนเครื่องเดียวกัน นี่คือ <b>โหมด 1</b> ที่คาบ 1 ใช้</span></li>
<li><span>วาดเส้นทางโหมด 1 ลงกระดาษ แล้วตอบคำทายจากหน้า "ต่อจากคาบ 1" ปิดหน้าต่างโดยยังไม่กด <b>เลือก</b></span></li>
</ol>
</div>
<div class="c40">
<div class="goal" style="font-size:.74em"><b>ควรเห็น</b> การ์ด ① เขียน Scene กับ Emulator อยู่ในเครื่องเดียวกัน จึงตอบได้ว่าบน Eva Kit <code>127.0.0.1</code> คือตัวบอร์ดเอง ที่นั่นไม่มี Scene จอจึงขึ้น SIM</div>
<div class="no" style="font-size:.72em">การ์ด ② <b>บอร์ดจริงใน Wi-Fi เดียวกัน</b> และ ③ <b>ห้องร่วม</b> วันนี้จำแค่ชื่อ ใช้จริงในคาบ 5 และคาบ 9</div>
</div>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ไม่เจอปุ่ม ดูว่าอยู่ที่แท็บ <b>เครือข่าย</b> ใต้ <b>การเชื่อมต่อ</b> แล้ว ยังไม่เจอ ให้อ่านการ์ด ① จากภาพนี้แล้วเรียกโค้ช</div>

---

## กิจกรรม 3 (1/2) จับคู่ reTerminal กับ BENTO IDE

<div class="play">
<div>
<div class="duo">
<figure><img src="img/course/rt_step2_ide_pin_card_masked.webp" alt="การ์ด Program your BENTO RPi ใน IDE ช่อง PIN ถูกปิดไว้" style="max-height:160px"><figcaption style="font-size:.6em">ภาพ A IDE ขึ้น PIN</figcaption></figure>
<figure><img src="img/course/rt_step1_settings_bento_ide.webp" alt="จอ reTerminal หน้า Settings BENTO IDE ช่อง PIN from BENTO IDE ว่าง" style="max-height:160px"><figcaption style="font-size:.6em">ภาพ B reTerminal Settings › BENTO IDE</figcaption></figure>
</div>
<div class="duo">
<figure><img src="img/course/rt_step3_board_pin_pad_empty.webp" alt="จอ reTerminal หน้าต่าง Enter your BENTO PIN ช่องยังว่าง" style="max-height:160px"><figcaption style="font-size:.6em">ภาพ C reTerminal ถาม BENTO PIN</figcaption></figure>
<figure><img src="img/course/rt_step4_is_this_your_board_masked.webp" alt="การ์ด Is this your board? ใน IDE ปุ่ม No และ Yes" style="max-height:160px"><figcaption style="font-size:.6em">ภาพ D IDE ถาม Is this your board?</figcaption></figure>
</div>
<div class="credit">ภาพจาก BENTO IDE และจอ reTerminal ปิด PIN และชื่ออุปกรณ์ด้วยกล่องทึบแล้ว</div>
</div>
<div>
<ol class="steps">
<li><span>ต่อ reTerminal เข้า Wi-Fi วงเดียวกับโน้ตบุ๊ก ที่ <b>Welcome</b> กด <b>›</b> คลิกการ์ด <b>BENTO RPi (reTerminal)</b></span></li>
<li><span><b>เลือกบอร์ดในหน้า Welcome ก่อน</b> แล้วเปิด <a href="https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic" target="_blank"><code>hmi-elder-care-scene-basic</code></a> ด้วย <b>Open in Python</b></span></li>
<li><span>กด <b>Program to Device</b> การ์ด <b>Program your BENTO RPi</b> ขึ้น PIN หมดอายุใน 2 นาที (ภาพ A)</span></li>
<li><span>ที่ reTerminal เปิด <b>Settings › BENTO IDE</b> พิมพ์ PIN ลงช่อง <b>PIN from BENTO IDE</b> (ภาพ B)</span></li>
<li><span><b>Enter your BENTO PIN</b> (ภาพ C) ใส่ BENTO PIN ที่โค้ชแจ้ง ไม่จดลงใบงานหรือคลิป</span></li>
<li><span>ที่ IDE การ์ด <b>Is this your board?</b> กด <b>Yes</b> (ภาพ D)</span></li>
</ol>
<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> PIN หมดอายุ กด <b>Program to Device</b> ใหม่เพื่อขอ PIN ใหม่ บอร์ดมีปัญหา: ข้ามไปหน้าถัดไปแล้วใช้ Run on Emulator</div>
</div>
</div>

---

## กิจกรรม 3 (2/2) ดูจอบ้านพักผู้สูงอายุ แล้วหาป้าย SIM

<div class="play">
<div>
<div class="shot"><img src="img/course/rt_board_hmi-elder-care-scene-basic.webp" alt="จอ reTerminal บ้านพักผู้สูงอายุ 20 เตียง ป้าย SIM Set SCENE_IP first มุมล่างซ้าย" style="max-height:320px"></div>
<div class="credit">ภาพจากจอ reTerminal จริง ตัวอย่าง <a href="https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic" target="_blank">hmi-elder-care-scene-basic</a> ปิดข้อมูลส่วนตัวแล้ว</div>
</div>
<div>
<ol class="steps">
<li><span>หลังกด <b>Yes</b> ดูช่อง <b>TERMINAL</b> ถ้าโปรแกรมยังไม่ขึ้น กด <b>Program to Device</b> อีกครั้ง แล้วมองจอ reTerminal</span></li>
<li><span>หาป้าย <b>SIM</b> แล้วบอกเพื่อนข้าง ๆ ว่าแปลว่าอะไร</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอบ้านพักผู้สูงอายุ 20 เตียง บน Emulator คำว่า SIM ขึ้น 3 จุด (การ์ดโมเดล บรรทัดล่างซ้าย บรรทัดอุปกรณ์ล่างขวา) บน reTerminal ป้าย <b>SIM Set SCENE_IP first</b> อยู่มุมล่างซ้าย IDE ขึ้น <b>Upload Successful</b> และ <code>Checking the pictures on the board...</code></div>
<div class="hasb"><b>บอร์ดมีปัญหา:</b> เปิด <code>hmi-elder-care-scene-basic</code> กด Run on Emulator</div>
</div>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> <b>SIM</b> ถูกแล้วสำหรับวันนี้ แปลว่ายังไม่ได้ต่อ Scene จอใช้ค่าจำลอง ป้ายประตูทับไอคอนเล็กน้อยบนจอ reTerminal เหมือนในภาพ ไม่ใช่เพราะเราทำผิด</div>

---

## กิจกรรม 4 (1/3) อ่านการ์ดภารกิจของ Scene แล้วแยกผลสามแบบ

<div class="play">
<div>
<div class="shot"><img src="img/dots/s02/mission-card.webp" alt="การ์ดภารกิจของ Scene ① ชื่อภารกิจ ② บรรทัดเริ่มด้วย ③ หมายเหตุก่อนเริ่ม และปุ่มเริ่มทางขวา" style="max-height:290px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 รายการภารกิจของโรงงาน (กิจกรรมนี้ใช้บ้านโซลาร์ รายการต่างกันแต่หน้าตาการ์ดแบบเดียวกัน) · ① ชื่อ ② เริ่มด้วย ③ ก่อนเริ่ม:</div>
</div>
<div>
<p style="font-size:.82em"><b>เป้า</b> อ่านการ์ดภารกิจแล้วบอกได้ว่าผลสามแบบต่างกันอย่างไร</p>
<ol class="steps">
<li><span>แผงล่างขวากดแท็บ <b>ภารกิจ</b> เลือก 1 ข้อ (ภาพข้างๆ ตัดเหลือการ์ด ไม่เห็นแท็บ)</span></li>
<li><span>อ่าน ชื่อ ① บรรทัด <b>เริ่มด้วย …</b> ② และ <b>ก่อนเริ่ม:</b> ③</span></li>
<li><span><b>ผ่าน</b> ทุกข้อที่ตรวจผ่าน <b>ไม่ผ่าน</b> บอร์ดตอบไม่ตรงเกณฑ์บางข้อ</span></li>
<li><span><b>ยังตัดสินไม่ได้</b> การตรวจถูกขัดกลางทาง (รีเซ็ต หยุดเวลา เปลี่ยนความเร็ว) กดเริ่มใหม่</span></li>
</ol>
</div>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ไม่เห็นแท็บภารกิจ ดูแผงล่างขวาของ Scene ภารกิจคือโจทย์ที่หน้างานจำลองตั้งให้บอร์ดตอบ เช่น แรงดันสูงต้องเตือน</div>

---

## กิจกรรม 4 (2/3) ต่อ Emulator เข้ากับ Scene ด้วยบ้านโซลาร์ (ไม่ต้องเขียนโค้ด)

<!-- emu-ok: สอนโหมด 1 ของ Scene ต่อ Emulator เข้ากับ Scene บนเครื่องเดียวกัน -->

<div class="play">
<div>
<div class="shot"><img src="img/ex/hmi-energy-scene-basic.webp" alt="จอบ้านโซลาร์ใน Emulator" style="max-height:270px"></div>
<div class="credit">ภาพจาก BENTO Emulator, ตัวอย่าง <a href="https://ide.bentoedge.com/?example=hmi-energy-scene-basic" target="_blank"><code>hmi-energy-scene-basic</code></a> · ภาพก่อนวาง 5 บรรทัด ป้ายบนจอยังเป็น SIM</div>
</div>
<div>
<p style="font-size:.82em"><b>เป้า</b> ป้ายบนจอจำลองเปลี่ยนจาก SIM เป็น LIVE ด้วยโหมด 1 ที่เห็นในกิจกรรม 2</p>
<ol class="steps">
<li><span>ใน <b>Scene</b> เปิดระบบพลังงาน (บ้านโซลาร์) แผง <b>ต่อบอร์ด</b> กด <b>▸ วิธีต่อบอร์ดใหม่</b> กดไอคอน <b>คัดลอก</b> ที่กล่อง 5 บรรทัด</span></li>
<li><span><b>เลือกบอร์ดในหน้า Welcome ก่อน</b> แล้วเปิด <a href="https://ide.bentoedge.com/?example=hmi-energy-scene-basic" target="_blank"><code>hmi-energy-scene-basic</code></a> ด้วย <b>Open in Python</b></span></li>
<li><span>ใน IDE ลากเลือก <b>บรรทัด 1–6</b> (<code>SCENE_IP = ""</code> ถึง <code>PREFIX = "…"</code>) แล้ววาง 5 บรรทัด<b>ที่คัดลอกในข้อ 1</b> ทับ เช็ก: บรรทัด 1 ขึ้นต้น <code>BROKER =</code> และมี <code>PREFIX</code> บรรทัดเดียว</span></li>
<li><span>กด <b>Run on Emulator</b> Chrome ถาม กด <b>Allow</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ป้าย <b>LIVE</b> และบอร์ดจาก Emulator ขึ้นในแผงต่อบอร์ดของ Scene</div>
</div>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ยังเป็น SIM แปลว่ายังไม่ได้กด Allow หรือเลือกไม่ครบบรรทัด 1–6 ก่อนวาง ขั้นเต็มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/HYBRID_th.md" target="_blank">ผสมจริง + จำลอง</a></div>

---

## กิจกรรม 4 (3/3) ดูว่าตัวเลขมาจากไหน แล้วเริ่มภารกิจบ้านโซลาร์

<div class="play">
<div>
<div class="duo">
<figure><img src="img/dots/s02/src-board.webp" alt="แผงข้อความ MQTT ตัวกรอง บอร์ด ① หัวคอลัมน์ ที่มา ② ค่าในคอลัมน์ขึ้น บอร์ด" style="max-height:170px"><figcaption>ตัวกรอง <b>บอร์ด</b> ① หัวคอลัมน์ ที่มา ② ค่าขึ้น บอร์ด</figcaption></figure>
<figure><img src="img/dots/s02/src-scene.webp" alt="แผงข้อความ MQTT ตัวกรอง ทั้งหมด ① หัวคอลัมน์ ที่มา ② ค่าขึ้น Scene กับป้าย จำลอง" style="max-height:170px"><figcaption>ตัวกรอง <b>ทั้งหมด</b> ① หัวคอลัมน์ ที่มา ② Scene กับป้าย จำลอง</figcaption></figure>
</div>
<div class="credit">ภาพจาก BENTO Scene ระบบพลังงาน ต่อกับ Emulator แล้ว ตัดเหลือตารางข้อความ</div>
</div>
<div>
<p style="font-size:.82em"><b>เป้า</b> ชี้ได้ 1 แถวว่ามาจากบอร์ดหรือ Scene จำลอง แล้วอ่านผลภารกิจเอง</p>
<ol class="steps">
<li><span>เปิดแผง <b>ข้อความ MQTT</b> กดตัวกรอง <b>บอร์ด</b> ดูคอลัมน์ <b>ที่มา</b> ① ขึ้น <b>บอร์ด</b> ② คือข้อความจาก Emulator ที่ต่ออยู่</span></li>
<li><span>กดตัวกรอง <b>ทั้งหมด</b> แถวที่ <b>ที่มา</b> ขึ้น <b>Scene</b> พร้อมป้าย <b>จำลอง</b> คือค่าที่ Scene สร้างเอง</span></li>
<li><span>แท็บ <b>ภารกิจ</b> เลือก <b>แจ้งเตือนอินเวอร์เตอร์ตัดเพราะแรงดันสูง</b> กด <b>เริ่ม</b> ไม่แก้โค้ด ไม่แตะอะไรจนครบเวลา</span></li>
<li><span>อ่านผลและค่าที่ใช้ตัดสิน</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ไม่แก้โค้ด ภารกิจนี้ขึ้น <b>ผ่าน</b> พร้อมค่าที่ใช้ตัดสิน</div>
</div>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ตัวกรอง บอร์ด ว่าง แปลว่า Emulator ยังไม่ได้ต่อ กลับไปหน้า (2/3) ขึ้น ยังตัดสินไม่ได้ แปลว่ามีการแตะหรือรีเซ็ตระหว่างตรวจ กดเริ่มใหม่แล้วปล่อยมือ</div>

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
| ① ลูกบิด POTEN (0–100) | ค่าจากหัววัด เช่น ออกซิเจนในบ่อปลา |
| ② ปุ่มสัมผัส CAPSENSE ซ้าย / ขวา | สวิตช์ ประตูเปิดปิด ปุ่มเรียก |
| ③ เอียงและสั่น (IMU BMI270) | เครื่องจักรสั่นผิดปกติ |
| ④ แถบสัมผัส (slider) | ตัวปรับค่า เช่น ความเร็ว |

</div>

<div class="shot" style="text-align:center"><img src="img/dots/s02/hw-sensors.webp" alt="แผง HW ① POTEN ② CAPSENSE ③ TILT ④ SLIDER" style="max-height:300px"></div>
<div class="credit">เลขในภาพตรงกับแถวในตาราง · บนบอร์ดคือชิ้นจริงชื่อเดียวกัน · ภาพจาก BENTO Emulator (แผง HW)</div>

---

## เพิ่มเติม (ไม่บังคับ) บ่อปลาของตัวเอง: ลูกบิดแทนหัววัดออกซิเจน กฎสูง-ต่ำเดียวกับถังน้ำคาบ 1

<div class="fish4">
<figure><img src="img/course/eva-fish-1-card.webp" alt="① กด Examples พิมพ์ Fish Pond คลิกการ์ด Smart HMI บ่อปลาอัจฉริยะ"><figcaption>① Examples พิมพ์ Fish Pond คลิกการ์ด</figcaption></figure>
<figure><img src="img/course/eva-fish-2-open.webp" alt="② แท็บ Screen คือภาพออกแบบของจอ กด Open in Python"><figcaption>② แท็บ Screen คือภาพออกแบบ กด Open in Python</figcaption></figure>
<figure><img src="img/course/eva-fish-3-code.webp" alt="③ โค้ดขึ้นในตัวแก้โค้ด ป้ายขวาบนเป็น Connected กด Program to Device"><figcaption>③ กด Program to Device</figcaption></figure>
<figure><img src="img/course/eva-fish-4-running.webp" alt="④ ขึ้น Upload Successful และ Your program is running on the board กด OK"><figcaption>④ Upload Successful กด OK</figcaption></figure>
</div>

<ol style="font-size:.74em;margin:.3em 0 .3em 1.3em">
<li><span><b>เลือกบอร์ดในหน้า Welcome ก่อน</b> แล้วเปิด <a href="https://ide.bentoedge.com/?example=hmi-farm-fish-pond" target="_blank"><code>hmi-farm-fish-pond</code></a> (ภาพ ① ②) กด <b>Program to Device</b> (ภาพ ③ ④) รอราว 35 วินาที แล้วหมุน <b>POTEN</b> บนบอร์ด ดูเลขออกซิเจน (บอร์ดมีปัญหา: Run on Emulator แล้วกด <b>HW</b>)</span></li>
<li><span>ทำให้ออกซิเจนต่ำกว่า 4 ดูเครื่องตีน้ำเปิดเอง แล้วหมุนให้สูงเกิน 6 ดูเครื่องตีน้ำปิด</span></li>
<li><span>เทียบไฟล์ถังน้ำคาบ 1 <code>LOW, HIGH = 20, 80</code> กับ <code>LO = 4</code> <code>HI = 6</code> (ไฟล์บ่อปลา บรรทัด 28–29) เปิดตอนต่ำ ปิดตอนสูง</span></li>
<li><span><b>ทาย</b> ถ้าแก้ <code>HI</code> เป็น 8 เครื่องตีน้ำจะปิดที่เท่าไร แล้วแก้ แล้วส่งใหม่ ดูว่าตรงไหม</span></li>
</ol>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> กดปุ่มเครื่องตีน้ำเองแล้วลูกบิดไม่คุมอีก ให้ติ๊ก อัตโนมัติ ใหม่ คำสถานะ ปลอดภัย/ต่ำ ใช้เกณฑ์ตายตัว ไม่ตาม <code>LO</code> ให้ดูที่เครื่องตีน้ำ แถวบ่อปลาไม่มีหัว Scene</div>

---

## เพิ่มเติม 7 (ไม่บังคับ) Smart HMI ตัวแรกของแถวที่ฉันสนใจ: โหมด SIM

<div class="play">
<div>
<div class="shot"><img src="img/ex/hmi-elder-care-scene-basic.webp" alt="จอบ้านพักผู้สูงอายุในโหมด SIM" style="max-height:250px"></div>
<div class="credit">ภาพจาก BENTO Emulator แถวผู้สูงอายุ คำว่า SIM ขึ้น 3 จุด</div>
</div>
<div>
<ol class="steps">
<li><span>เลือก 1 แถวจากรายการข้างล่าง เปิดด้วย <b>Open in Python</b> กด <b>Program to Device</b> (ถาม กด <b>Replace</b>) ดูคำว่า <b>SIM</b> บนจอ (บอร์ดมีปัญหา: Run on Emulator หาคำว่า SIM 3 จุดบนจอ)</span></li>
<li><span>หา <code>CLIENT = "..."</code> ใต้ <code># ===== ตั้งค่า =====</code> แก้ให้ลงท้ายด้วยเลขโต๊ะ เช่น <code>"bento-care-basic-07"</code></span></li>
<li><span>กด <b>Program to Device</b> (ถาม กด <b>Replace</b>) อีกครั้ง</span></li>
<li><span>จด 3 อย่างที่จอให้คนหน้างานเห็น และ 1 ปุ่มที่กดได้</span></li>
</ol>
<div class="see"><b>ผ่านเมื่อ</b> รันแถวที่เลือกได้ เห็น SIM และตอบได้ว่า "ถ้าใส่ SCENE_IP แล้ว จอนี้จะไปฟังข้อมูลจากใคร"</div>
</div>
</div>

<div class="tip" style="font-size:.66em"><b>8 แถวของคอร์ส</b> <a href="https://ide.bentoedge.com/?example=hmi-industry-scene-basic" target="_blank">hmi-industry-scene-basic</a> (Modbus สำหรับ reTerminal ค้นจาก Eva ไม่เจอ ให้เปิดด้วยลิงก์) <a href="https://ide.bentoedge.com/?example=hmi-farm-fish-pond" target="_blank">hmi-farm-fish-pond</a> (ไม่มี <code>CLIENT</code>) <a href="https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic" target="_blank">hmi-elder-care-scene-basic</a> <a href="https://ide.bentoedge.com/?example=hmi-building-scene-basic" target="_blank">hmi-building-scene-basic</a> <a href="https://ide.bentoedge.com/?example=hmi-energy-scene-basic" target="_blank">hmi-energy-scene-basic</a> <a href="https://ide.bentoedge.com/?example=hmi-city-ops-scene-basic" target="_blank">hmi-city-ops-scene-basic</a> <a href="https://ide.bentoedge.com/?example=hmi-pos-scene-basic" target="_blank">hmi-pos-scene-basic</a> <a href="https://ide.bentoedge.com/?example=hmi-logistics-scene-basic" target="_blank">hmi-logistics-scene-basic</a> <a href="https://ide.bentoedge.com/?example=hmi-security-scene-basic" target="_blank">hmi-security-scene-basic</a></div>

---

## เพิ่มเติม 3 (ไม่บังคับ) ส่งไฟกะพริบลงบอร์ด

<div class="play">
<div>
<div class="shot"><img src="img/ex/blink-led.webp" alt="แผงฮาร์ดแวร์จำลอง ไฟ RGB ติด" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO Emulator, ตัวอย่าง <a href="https://ide.bentoedge.com/?example=blink-led" target="_blank">blink-led</a> · ไฟ RGB ในภาพขึ้นสีแดง บน Eva Kit จริงเป็นสีน้ำเงิน</div>
</div>
<div>
<ol class="steps">
<li><span><b>เลือกบอร์ดในหน้า Welcome ก่อน</b> แล้วเปิด <a href="https://ide.bentoedge.com/?example=blink-led" target="_blank"><code>blink-led</code></a> กด <b>Program to Device</b> (ถาม กด <b>Replace</b>) รอแถบความคืบหน้าจบ ดูไฟสีน้ำเงินบนบอร์ดกะพริบ สลับ 10 ครั้งแล้วจบ</span></li>
<li><span>บอร์ดมีปัญหา: Run on Emulator ดูไฟ RGB ในแผง Virtual Hardware Console (ไม่ขึ้นเอง กด <b>HW</b>)</span></li>
</ol>
<div class="see"><b>ผ่านเมื่อ</b> ไฟกะพริบ อยากให้เร็วขึ้น แก้ <code>0.5</code> เป็น <code>0.1</code> ที่บรรทัด 12 แล้วส่งใหม่</div>
</div>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ปุ่ม Program to Device สีเทา แปลว่ายังไม่ Connect กด <b>Connect</b> (ขวาบน) ก่อน</div>

---

## ลองต่อเอง (ไม่บังคับ): จอเนินทราย และข้อเพิ่มเติมอื่น

<div class="cols">
<div class="c40">
<div class="shot"><img src="img/ex/hmi-ambient-dune.webp" alt="จอ Smart HMI นาฬิกาเนินทราย" style="max-height:220px"></div>
<div class="credit">ภาพจาก BENTO Emulator, ตัวอย่างเปิดโลก <a href="https://ide.bentoedge.com/?example=hmi-ambient-dune" target="_blank">hmi-ambient-dune</a></div>
<div class="quest"><b class="lv">ลองต่อเอง</b> เปิด <a href="https://ide.bentoedge.com/?example=hmi-ambient-dune" target="_blank"><code>hmi-ambient-dune</code></a> กด Program to Device (บอร์ดมีปัญหา: Run on Emulator) หา <code>while True:</code> แล้วชี้ วัด ตัดสิน ทำ โชว์ ของจอนี้</div>
</div>
<div>

| เพิ่มเติม | เปิด | ควรเห็น |
|---|---|---|
| 1 | [`aiot-s01-12-every-sense-at-once`](https://ide.bentoedge.com/?example=aiot-s01-12-every-sense-at-once) แก้บรรทัด 24 เป็น `RUN_MS = 120000` | จดตาราง ทำอะไรกับบอร์ด ค่าไหนขยับ ก่อนและหลัง |
| 2 | [`aiot-s01-10-board-knows-itself`](https://ide.bentoedge.com/?example=aiot-s01-10-board-knows-itself) | LED กี่ดวง ปุ่มกี่ปุ่ม |
| 4 | [`aiot-s01-01-first-line`](https://ide.bentoedge.com/?example=aiot-s01-01-first-line) | ข้อความขึ้นสามที่ ป้ายบนจอ ลิ้นชัก Console และ TERMINAL |
| 6 | [`hmi-ambient-evening`](https://ide.bentoedge.com/?example=hmi-ambient-evening) แก้ประโยคใน `LINES` | ประโยคของเราขึ้นจอเมื่อหมุนลูกบิด |
| 8 | ตัวอย่างของกลุ่มจาก [สนามของฉัน](https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/MY_SCENE_th.md) | ชื่อ `on_<id ของภารกิจ>()` ที่ตอบภารกิจ |
| 9 | [`ui-potentiometer-rgb`](https://ide.bentoedge.com/?example=ui-potentiometer-rgb) | สีหมุนตามลูกบิด และ `Hue=… RGB(…)` ใน TERMINAL |

<div class="credit">ขั้นเต็มของทุกข้ออยู่ในใบงาน หัวข้อความสามารถเพิ่มเติม</div>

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

![bg right:34% contain](img/dots/s02/gauge-dots.webp)

<ol class="story" style="font-size:.7em;padding-left:1.1em;margin:.15em 0">
<li><b>คลิปนี้ช่วยให้เข้าใจอะไร</b> บอกตั้งแต่ต้น ชื่อคลิปคือสิ่งที่คนดูจะเข้าใจ เป็นคำง่าย ๆ เช่น "แตะปุ่มบนจอแล้วไฟจริงติดได้อย่างไร" คนดูคือคนทั่วไปที่ไม่มีพื้นฐาน</li>
<li><b>ทำงานอย่างไร</b> สร้างวิดเจ็ต → อัปเดตค่า → รับเหตุการณ์หรืออ่านฮาร์ดแวร์ ชี้บรรทัดโค้ดคู่กับสิ่งที่เปลี่ยนบนจอ อธิบายศัพท์เทคนิคทุกคำให้เข้าใจง่าย</li>
<li><b>เทคนิคและข้อผิดพลาด</b> เขียนอย่างไรให้ทำงานดี และมือใหม่มักพลาดตรงไหน ตามที่การ์ดบอก</li>
<li><b>สรุป</b> ตอนนี้คนดูเข้าใจอะไรแล้ว ใน 1–2 ประโยค</li>
</ol>
<div style="font-size:.66em;margin:.1em 0">ภาพในคลิปคือหน้าจอของตัวอย่างที่กำลังรัน จาก Emulator หรือ Eva Kit ใช้ประกอบคำอธิบาย</div>

<div class="dots">

**วิธีชี้ ตัวอย่างจาก Arc Gauge**

① `arc.value(p)` → วงโค้งบนจอขยับตามลูกบิด (ภาพ ①)
② `val_l.text(str(p) + "%")` → ตัวเลขกลางวงเปลี่ยนตาม (ภาพ ②)

</div>

<div class="tip"><b>ตัดสินโดยให้คนที่ไม่มีพื้นฐานดูแล้วเข้าใจ</b> ☐ บอกตั้งแต่ต้นว่าช่วยให้เข้าใจอะไร ชัดสำหรับคนที่ไม่มีพื้นฐาน · ☐ สามขั้นชี้ทั้งบรรทัดโค้ดและสิ่งที่เปลี่ยนบนจอ ศัพท์ทุกคำมีคำอธิบาย · ☐ เทคนิคและข้อผิดพลาดถูกต้อง · ☐ สรุปได้ว่าคนดูเข้าใจอะไรแล้ว<br>ห้ามมีรหัส Wi-Fi รหัสผ่าน PIN ชื่อจริง หรือ IP ในคลิป <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/clips/README_th.md" target="_blank">อ่านกติกาเต็ม</a></div>

---

<!-- clip:end -->

<!-- nopic-ok: หน้าการบ้าน วิดีโอ -->

## การบ้าน: ดูวิดีโอ 3 เรื่อง แล้วตอบเรื่องละ 1 ข้อ

<div class="hw3">
<!-- video:RfhgL6lJMj0 -->
<div class="vid">
<iframe width="208" height="117" src="https://www.youtube.com/embed/RfhgL6lJMj0" title="IoT- Internet of Things : เรามาถึงจุดนี้ได้ยังไง" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>IoT- Internet of Things : เรามาถึงจุดนี้ได้ยังไง</b> ช่อง กสทช. / NBTC Thailand ราว 5 นาที <a href="https://www.youtube.com/watch?v=RfhgL6lJMj0" target="_blank" rel="noopener">youtube.com/watch?v=RfhgL6lJMj0</a></p>
<p><b>ดูแล้วตอบ:</b> ในระบบของคอร์สนี้ ชิ้นไหนคืออุปกรณ์หน้างาน ชิ้นไหนคือจอ HMI และชิ้นไหนคือแอปมือถือ</p>
</div>
</div>
<!-- /video:RfhgL6lJMj0 -->
<!-- video:ldYzbV0NDp8 -->
<div class="vid">
<iframe width="208" height="117" src="https://www.youtube.com/embed/ldYzbV0NDp8" title="What is Design Thinking? | IDEO U" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>What is Design Thinking? | IDEO U</b> ช่อง IDEO U ราว 2 นาที <a href="https://www.youtube.com/watch?v=ldYzbV0NDp8" target="_blank" rel="noopener">youtube.com/watch?v=ldYzbV0NDp8</a></p>
<p><b>ดูแล้วตอบ:</b> ก่อนเลือกเซนเซอร์หรือบอร์ด เราต้องรู้อะไรเกี่ยวกับผู้ใช้หน้างานบ้าง</p>
</div>
</div>
<!-- /video:ldYzbV0NDp8 -->
<!-- video:l0iJ7P2OtkU -->
<div class="vid">
<iframe width="208" height="117" src="https://www.youtube.com/embed/l0iJ7P2OtkU" title="Empathy" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>Empathy</b> ช่อง IDEO.org ราว 1 นาที <a href="https://www.youtube.com/watch?v=l0iJ7P2OtkU" target="_blank" rel="noopener">youtube.com/watch?v=l0iJ7P2OtkU</a></p>
<p><b>ดูแล้วตอบ:</b> ถ้าได้คุยกับคนคุมเครื่องจักร 5 นาที คำถามแรกที่เราจะถามคืออะไร</p>
</div>
</div>
<!-- /video:l0iJ7P2OtkU -->
</div>

<div class="tip" style="font-size:.7em"><b>คลิปสัปดาห์ที่ 2</b> ดูหัวข้อที่ได้ในหน้าก่อน ส่งก่อนคาบ 3</div>

---

## สรุปท้ายคาบ (5 นาที)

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

<div class="shot"><img src="img/dots/s02/gauge-dots.webp" alt="เกจวงโค้ง ① วงโค้งสีฟ้า ② เลขเปอร์เซ็นต์กลางวง" style="max-height:120px"></div>
<div class="credit">ภาพจาก BENTO Emulator, ตัวอย่าง aiot-lvgl-sec3-eva-ex02-arc-gauge</div>

<div class="dots">

① `arc.value(p)` → วงโค้งสีฟ้ายาวตามค่า p จากลูกบิด (ภาพ ①)
② `val_l.text(str(p) + "%")` → เลขเปอร์เซ็นต์กลางวง (ภาพ ②)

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
