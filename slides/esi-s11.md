---
marp: true
theme: default
paginate: true
transition: fade
header: "ชุดเก่า ไม่ใช้อ้างอิง · [สไลด์ชุดปัจจุบัน](v2-s11.html) · [หน้าหลักคอร์ส](../index.html#s11)"
title: "คาบที่ 11 เอา IoT App เข้า Scene: Embedded Systems Integration"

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
section.sec .dots, section.sec .dots p, section.sec .dots li { color:#263238; }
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
/* ---- รอบเขียนใหม่ 12-07: ด่าน ศัพท์ ถ้าไม่เห็นแบบนี้ กล่องบอร์ด ---- */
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
.stack img { display:block; width:100%; border-radius:8px; border:1px solid #cfd8dc; filter:none; margin:0 0 6px; }
.rules7 table { font-size:.56em; } .rules7 td, .rules7 th { padding:1px 6px; }
.play.sgl{display:block} .sgl .steps{columns:2;column-gap:26px;font-size:.62em;margin:.1em 0} .sgl .steps li{break-inside:avoid;margin:.12em 0}
.sg{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin:.2em 0} .sg figure{margin:0;min-width:0} .sg img{width:100%;height:215px;object-fit:contain;border-radius:8px;filter:none;background:#0d1117;border:1px solid #cfd8dc;margin:0} .sg figcaption{font-size:.48em;line-height:1.25;text-align:center}
.sg.c4 img{height:170px}
</style>

<!-- _class: cover -->
<!-- _paginate: false -->

![bg right:44% vertical contain](img/ex/hmi-datacenter-scene-mid.webp)
![bg contain](img/guide/rb_eva_local_03.webp)

# คาบ 11 รวมทีมในสนาม: IoT App ของฉันเข้า Scene

## วางบอร์ดใน Scene ดูค่าสด แล้วรวม Eva Kit + reTerminal + Scene เป็นต้นแบบ v0

> **ตั้งชื่อ topic ตามกติกาเดียวกันทุกบอร์ด ตั้งผิดตัวเดียว ข้อความหายเงียบ**

<span class="dev eva">Eva Kit</span> <span class="dev ret">reTerminal</span> <span class="dev scene">BENTO Scene</span>

Embedded Systems Integration คาบ 11 / 15

---

<style scoped>section table{font-size:.58em} section td,section th{padding:2px 8px}</style>

## วันนี้ทำอะไร: วางบอร์ดใน Scene ดูค่าสด แล้วรวมเป็นต้นแบบ v0

<p style="font-size:.72em;margin:.1em 0"><b>ทำไม</b> ลูกค้าไม่ได้เปิดดูโค้ด เขาดูหน้างาน วันนี้ค่าลูกบิดของ Eva Kit ต้องไปขึ้นบนชิ้นบอร์ดใน Scene ให้เห็นกับตาก่อน แล้วค่อยรวมสามชิ้นเป็นต้นแบบ v0 ที่ตั้งชื่อ topic ตามกติกาเดียวกัน</p>

<p style="font-size:.72em;margin:.1em 0"><b>สายโซ่ของคอร์ส:</b> เซนเซอร์ / I/O → Eva Kit → HMI บนบอร์ด → reTerminal → Scene ของอุตสาหกรรม</p>

<div class="tip" style="font-size:.7em"><b>มูลค่าของจอ</b> คนที่ดูผังหน้างานใน Scene วันนี้คือหัวหน้ากะและช่างซ่อมบำรุงของโรงงานหรือ SME เมื่อเครื่องเตือน จอที่บอกที่มาของเลข (ช่อง ที่มา ในแผงข้อความ MQTT) และขึ้น "ข้อมูลขาด" แทนเลข 0 ช่วยให้หาจุดเสียได้เร็วขึ้นและสั่งผิดเครื่องน้อยลง</div>

<div class="shot"><img src="img/steps/s11/s11-r5-real-eva-pot50.webp" alt="ซ้าย Emulator Eva Kit Pot 50 เปอร์เซ็นต์ จุด A ขวา Scene ชิ้น Eva Kit Knob 50 จุด B" style="max-height:150px"></div>
<div class="credit">ภาพจาก BENTO Emulator (ซ้าย) และ BENTO Scene (ขวา) A Pot 50 % · B Knob 50</div>


---

<style scoped>section table{font-size:.58em} section td,section th{padding:2px 8px}</style>

<!-- dense-ok: ตารางเดียว 5 แถว แต่ละแถวมีภาพของตัวเอง -->

## วันนี้ทำอะไร: วางบอร์ดใน Scene ดูค่าสด แล้วรวมเป็นต้นแบบ v0 (ต่อ)

| ภาพ | วันนี้ทำอะไร | ใช้จริงที่ไหน |
|---|---|---|
| <img src="img/steps/s11/s11-r8-place-1-lettered.webp" alt="ชิ้น Eva Kit และ reTerminal บนพื้นของ Scene" style="height:36px;filter:none"> | **กิจกรรม 1 วางบอร์ดใน Scene แล้วดูค่าสด** ไฟล์ <code>esi-board-live.bentoscene</code> กับตัวอย่าง Eva Kit และ reTerminal บน Emulator | เจ้าของโรงงานเห็นค่าจากเครื่องบนผังหน้างาน ไม่ต้องเดินไปดูที่เครื่อง |
| <img src="img/ex/aiot-s10-08-real-sensor-leaves-the-board.webp" alt="จอ aiot-s10-08 อ่านอุณหภูมิจากเซนเซอร์แล้วส่งออก" style="height:36px;filter:none"> | **กิจกรรม 2 ตรวจ topic แล้วส่งค่าลูกบิดของ Eva Kit** <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/examples/s11_eva_field_node.py" target="_blank"><code>s11_eva_field_node.py</code></a> (ลูกบิดมีบน Eva Kit เท่านั้น) | อุปกรณ์หน้างานส่งค่าไปจอห้องควบคุม เช่น ระดับน้ำในบ่อ |
| <img src="img/course/s10-f1-emu.webp" alt="BENTO Emulator บอร์ด reTerminal ป้าย Eva และปุ่ม F1" style="height:36px;filter:none"> | **กิจกรรม 3 ดูค่าของ Eva Kit บนจอ reTerminal แล้วกด F1 รับทราบ** <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/examples/s11_reterminal_eva_link.py" target="_blank"><code>s11_reterminal_eva_link.py</code></a> บน <code>hmi-machine-control-scene-mid</code> หรือ <code>hmi-elder-care-scene-basic</code> | คนคุมเครื่องเห็นเตือนจากอุปกรณ์หน้างานบนจอเดียว แล้วกดรับทราบ |
| <img src="img/course/s10-pos-door-unchanged.webp" alt="แท็บภารกิจของ Scene ขึ้น Pass ภารกิจประตูตู้แช่เปิดค้าง" style="height:36px;filter:none"> | **กิจกรรม 4 ตรวจซ้ำด้วยภารกิจของ Scene หลังรวมระบบ** ภารกิจ <code>fridge_door</code> ของ <code>hmi-pos-scene-basic</code> (รันเดี่ยวใน Emulator ผ่าน) | เพิ่มโค้ดใหม่แล้วของเดิมต้องไม่พัง |
| <img src="img/course/s06-ret-stale-plain.webp" alt="จอ reTerminal ป้ายขาด ข้อความข้อมูลขาด ไปดูที่หน้างาน (ตัวอย่างจากคาบ 7)" style="height:36px;filter:none"> | **งานรวม ทำให้จอบอกว่า Eva เงียบ ไม่ใช่ปกติ** ภารกิจ <code>stale_gauge</code> (<code>hmi-environment-scene-mid</code>) และ <code>fail_safe_soil</code> (<code>hmi-farm-scene-mid</code>) ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10, <code>stale_not_normal</code> (<code>hmi-healthcare-scene-mid</code>) ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 (ตัว mid อ่านและรันใน Emulator เท่านั้น) | ทุ่นวัดน้ำท่วมหรือตู้เก็บยาที่หยุดส่งค่า ต้องขึ้น "ไม่มีข้อมูล" ห้ามขึ้น 0 หรือปกติ ส่วนดินเงียบต้องหยุดรดน้ำ |

<div class="shot"><img src="img/steps/s11/s11-r5-real-eva-pot50.webp" alt="ซ้าย Emulator Eva Kit Pot 50 เปอร์เซ็นต์ จุด A ขวา Scene ชิ้น Eva Kit Knob 50 จุด B" style="max-height:100px"></div>
<div class="credit">ภาพจาก BENTO Emulator (ซ้าย) และ BENTO Scene (ขวา) ผลของกิจกรรม 1</div>


---

<style scoped>section table{font-size:.58em} section td,section th{padding:2px 8px}</style>

## วันนี้ทำอะไร: วางบอร์ดใน Scene ดูค่าสด แล้วรวมเป็นต้นแบบ v0 (ต่อ 2)

<div class="timeline">
<div style="flex:10;background:#546e7a"><b>0:00</b>คลิปเพื่อน</div>
<div style="flex:35;background:#1aa39a"><b>0:10</b>กิจกรรม 1<br>บอร์ดใน Scene</div>
<div style="flex:20;background:#5e35b1"><b>0:45</b>ปูพื้น<br>กติกา</div>
<div style="flex:30;background:#1e88e5"><b>1:05</b>กิจกรรม 2<br>Eva</div>
<div style="flex:10;background:#ff9f1c"><b>1:35</b>พัก</div>
<div style="flex:35;background:#00897b"><b>1:45</b>กิจกรรม 3–4<br>reTerminal ภารกิจ</div>
<div style="flex:15;background:#c62828"><b>2:20</b>งานรวม<br>v0</div>
<div style="flex:10;background:#6a1b9a"><b>2:35</b>จอแย่<br>vs จอดี</div>
<div style="flex:15;background:#37474f"><b>2:45</b>สรุป</div>
</div>

<div class="doors">
<div><b>ชอบลงมือก่อน</b><br>ไปหน้า "กิจกรรม 1 (1/5) เปิดไฟล์ esi-board-live แล้วหาชิ้น Eva Kit" ได้เลย</div>
<div><b>ชอบอ่านหลักก่อน</b><br>อ่านหน้า "กิจกรรม 2 (1/4) กติกาชื่อ topic 7 ข้อ: ตรวจ IoT App ของตัวเอง"</div>
<div><b>ชอบดูตัวอย่างก่อน</b><br>ดูหน้า "สัญญาหัวข้อของ v0: ทุกสายรูปเดียวกัน" ก่อน</div>
</div>

<!-- nopic-ok: ตารางเวลาและทางเข้าอ่านของคาบ ไม่มีหน้าจอให้จับ -->

---

<style scoped>section table{font-size:.58em} section td,section th{padding:2px 8px}</style>

## วันนี้ทำอะไร: วางบอร์ดใน Scene ดูค่าสด แล้วรวมเป็นต้นแบบ v0 (ต่อ 2) (ต่อ)

<div class="no" style="font-size:.6em">ทุกคนมี Eva Kit และ reTerminal: กิจกรรม 2 (3/4) และ (4/4) ทำบน Eva Kit ด้วย Program to Device กิจกรรม 1 ทำบน BENTO Emulator ต่อ Scene บนเครื่องเดียวกัน กิจกรรม 2 (2/4) และกิจกรรม 3 (4/4) ลงบอร์ดได้เองด้วย Program to Device บอร์ดมีปัญหา: Run on Emulator ได้ทุกขั้น ขั้นที่รับค่า Eva Kit บน reTerminal จริงโค้ชสาธิตเท่านั้น (ไม่มีภาพสำรอง มีภาพ Emulator ของป้าย "Eva: ข้อมูลขาด" ในกิจกรรม 3 หน้า 4/4) Eva Kit ไม่มี Modbus (ใช้ MQTT) ใบงาน sessions/s11-scene-integration/README.md ติดแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย <b>การบ้าน (ไม่อยู่ในเวลาในห้อง):</b> สนามของฉัน ความสามารถเพิ่มเติม และผสมจริง + จำลอง ขั้น B</div>

<!-- nopic-ok: หน้าประกาศเงื่อนไขเครื่องของคาบ ไม่มีหน้าจอให้จับ -->

---

## ด่านของคาบ: โค้ชติ๊ก 3 ข้อ

<ul class="gate">
<li><span><b>ด่าน 1</b> เปิดไฟล์ <code>esi-board-live.bentoscene</code> ใน Scene แล้วโค้ชเห็นเลข <b>ปุ่มหมุน (%)</b> บนชิ้น Eva Kit เปลี่ยนตามลูกบิดของ Emulator และแถว <code>esi/rt1/state</code> ที่ช่อง <b>ที่มา</b> เป็น <b>บอร์ด</b> (กิจกรรม 1)</span></li>
<li><span><b>ด่าน 2</b> ตาราง topic ในใบงาน dt-4 ข้อ 2 ติ๊กผ่านครบ 7 กติกา และบอกได้ว่า telemetry ของเราคือ <code>&lt;PREFIX&gt;dev/&lt;ชื่อ&gt;/telemetry</code> (กิจกรรม 2)</span></li>
<li><span><b>ด่าน 3</b> ชี้เส้นทาง 6 ขั้นของต้นแบบ v0 บนผังได้ครบ และป้าย Eva ขึ้น <b>Eva: ข้อมูลขาด</b> ตอนปิดหน้าแอปส่งต่อ (งานรวม บอร์ดมีปัญหา: ชี้บนผังพอ)</span></li>
</ul>

<div class="coach"><b>ติดเกิน 5 นาที</b> ① อ่านกล่อง "ถ้าไม่เห็นแบบนี้" ท้ายหน้า ② ถามเพื่อนข้าง ๆ ③ ยกมือเรียกโค้ช ตารางอาการเต็มอยู่ในใบงานข้อ 8 "ติดขัด?"<br>โค้ชติ๊กจากสิ่งที่เห็นบนจอ ข้อไหนยังไม่ได้ โค้ชเขียน "ไปต่อ 1 ข้อ" ให้หนึ่งบรรทัด</div>

<div style="display:flex;gap:.6em;align-items:center"><div class="tip" style="flex:1"><b>แฟ้มหลักฐานของคาบนี้ 3 ชิ้น:</b> ภาพ Scene ที่ชิ้น Eva Kit ขึ้นค่าลูกบิด (ปิดชื่อเครื่องด้วยกล่องทึบ) ตาราง topic ที่ติ๊กครบ และผังเส้นทาง 6 ขั้นของต้นแบบ v0</div><div class="shot" style="flex:0 0 auto;margin:0"><img src="img/steps/s11/s11-r5-real-eva-scene-knob50.webp" alt="ชิ้น Eva Kit ใน Scene Knob 50 จุด A" style="max-height:104px"></div></div>
<div class="credit">ภาพจาก BENTO Emulator A Knob 50 บนชิ้น Eva</div>


---

## คำศัพท์ 5 คำของวันนี้

<div class="vocab">
<div class="tile"><img src="img/steps/s11/s11-r8-place-1-lettered.webp" alt="ชิ้น Eva Kit บนพื้นของ Scene"><b class="t">ชิ้น</b>ของบนพื้นของ Scene ที่แทนอุปกรณ์จริง ชนิด <code>board.evakit</code> คือ Eva Kit</div>
<div class="tile"><img src="img/guide/fnd_topic_tree_th.svg" alt="แผนผัง topic ของถังน้ำเล็ก" style="background:#fff"><b class="t">topic</b>ชื่อที่อยู่ของข้อความ เช่น <code>esi/eva1/state</code> ตัวพิมพ์ต่างกันก็เป็นคนละ topic</div>
<div class="tile"><img src="img/ex/aiot-s10-07-disconnect-frees-id.webp" alt="จอ aiot-s10-07 ชื่อว่างหลังบอกลา"><b class="t">client id</b>ชื่อของบอร์ดตอนต่อ broker ห้ามซ้ำกับบอร์ดอื่น ยาวไม่เกิน 23 ไบต์</div>
<div class="tile"><img src="img/steps/s11/s11-r8-live-4-esi.webp" alt="แผงข้อความ MQTT จุด A ช่องที่มา จุด B แถวที่มาจากบอร์ด จุด C แถวที่ Scene สร้างเอง"><b class="t">ที่มา</b>ช่องในแผงข้อความ MQTT บอกว่าแถวนั้นมาจาก <b>บอร์ด</b> หรือ <b>Scene</b> สร้างเอง</div>
<div class="tile"><img src="img/course/s06-ret-stale-plain.webp" alt="จอ reTerminal ป้ายข้อมูลขาด"><b class="t">ข้อมูลเก่า</b>ค่าที่หยุดอัปเดตแล้ว จอต้องบอกให้รู้ ห้ามแสดงเหมือนค่าปกติ</div>
</div>

<div class="credit">ภาพจาก BENTO Scene และ BENTO Emulator</div>

---

## กิจกรรม 1 ก่อนเริ่ม: โหลดไฟล์ Scene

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

<!-- coach: เส้นทางบอร์ดจริงเข้า Scene มากับ Scene 0.7.4 -->

## กิจกรรม 1 (1/5) เปิดไฟล์ esi-board-live แล้วหาชิ้น Eva Kit

<div class="play" style="grid-template-columns:1.35fr 1fr">
<div>
<div class="shot"><img src="img/steps/s11/s11-r5-open-file.webp" alt="Scene เลข 1 เมนู ไฟล์ › เปิด… เลข 2 ไฟล์ esi-board-live.bentoscene ในกล่องเลือกไฟล์ เลข 3 ปุ่ม Open" style="max-height:150px"></div>
<div class="shot"><img src="img/steps/s11/s11-r5-place-1-palette-eva.webp" alt="Scene เลข 1 ช่องค้นพิมพ์ Evaluation เลข 2 การ์ดบอร์ด PSoC Edge Evaluation Kit เลข 3 ชิ้น Eva Kit บนพื้น เลข 4 ชนิด board.evakit" style="max-height:215px"></div>
<div class="credit">ภาพจาก BENTO Scene บน: เปิดไฟล์ (ถ่ายจากเครื่อง Linux กล่องเลือกไฟล์บน Mac และ Windows หน้าตาต่างกัน) ล่าง: เลข 1–4 ตรงกับขั้นทางขวา</div>
</div>
<div>
<div class="think" style="font-size:.7em"><b>ทาย</b> ก่อนมีโปรแกรมไหนส่งข้อความมา การ์ดค่าของสองชิ้นนี้จะขึ้นเลขอะไร</div>
<p style="font-size:.66em;margin:.2em 0"><b>ก่อนเริ่ม</b> บันทึกงานที่เปิดอยู่ใน Scene ก่อน โหลดไฟล์ <code>esi-board-live.bentoscene</code> ตามหน้าก่อนนี้ แล้วใน Scene กด <b>ไฟล์</b> › <b>เปิด…</b> เลือกไฟล์นี้ กด <b>เปิด</b> (ภาพบน) อย่าดับเบิลคลิกไฟล์จาก Finder หรือ File Explorer</p>
<ol class="steps">
<li><span>ใน <b>Scene</b> ที่แท็บ <b>อุปกรณ์</b> ด้านล่าง พิมพ์ <code>Evaluation</code> ในช่องค้น (ไม่เห็นแถบนี้ กดแป้น <kbd>B</kbd> บนคีย์บอร์ด)</span></li>
<li><span>ใน <b>Scene</b> การ์ด <b>บอร์ด PSoC Edge Evaluation Kit</b> คือชิ้น Eva Kit</span></li>
<li><span>ใน <b>Scene</b> คลิกชิ้น Eva Kit บนพื้น</span></li>
<li><span>ใน <b>Scene</b> แผงขวา บรรทัด <b>ชนิด</b> เป็น <code>board.evakit</code> และ <b>รหัสในไฟล์</b> เป็น <code>eva1</code></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ชิ้น Eva Kit กับ reTerminal อยู่บนพื้น การ์ดค่าทุกช่องเป็น 0 (ยังไม่ได้รับค่า ไม่ใช่ค่าที่วัดได้)</div>
</div>
</div>

---

## กิจกรรม 1 (1/5) เปิดไฟล์ esi-board-live แล้วหาชิ้น Eva Kit (ต่อ)

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ไม่เจอการ์ด ลบคำในช่องค้นแล้วพิมพ์ใหม่ และดูว่าตัวเลือกข้างช่องค้นเป็น <b>ทุกอุตสาหกรรม</b> อย่าแก้ <b>รหัสในไฟล์</b> เพราะหัวข้อ MQTT จะเปลี่ยนตาม แล้วตัวอย่างจะส่งไม่ตรงชิ้น</div>

<div class="shot"><img src="img/steps/s11/s11-r8-crop-search-eva-card.webp" alt="ช่องค้น Evaluation จุด A และการ์ด Eva Kit จุด B ในแถบอุปกรณ์" style="max-height:120px"></div>
<div class="credit">ภาพจาก BENTO Scene ช่องค้นและการ์ด Eva Kit</div>


---

## กิจกรรม 1 (2/5) หาชิ้น reTerminal แล้วเลือกโหมด Emulator บนเครื่องเดียวกัน

<div class="play" style="grid-template-columns:1.35fr 1fr">
<div>
<div class="shot"><img src="img/steps/s11/s11-r5-place-2-palette-reterminal.webp" alt="Scene เลข 1 ช่องค้นพิมพ์ reTerminal เลข 2 การ์ดเกตเวย์ BENTO IIoT (reTerminal) เลข 3 ชิ้น reTerminal ป้ายไม่ส่งข้อมูล เลข 4 ชนิด board.reterminal" style="max-height:215px"></div>
<div class="shot"><img src="img/steps/s11/s11-r8-modes-1-emulator.webp" alt="ตัวช่วยตั้งค่า คำถาม จะใช้แบบไหน จุด A การ์ด Emulator บนเครื่องเดียวกัน เลือกอยู่ จุด B ป้ายผ่าน 127.0.0.1:1883 จุด C ข้อ ในโปรแกรม Emulator ใช้ BROKER = 127.0.0.1" style="max-height:150px"></div>
<div class="credit">ภาพจาก BENTO Scene บน: เลข 1–4 ตรงกับขั้นทางขวา ล่าง: ตัวช่วยตั้งค่า จุด A การ์ดที่เลือกอยู่ B ป้ายผ่าน C ข้อ BROKER = 127.0.0.1 (ขั้น 5–12 อยู่หน้าถัดไป)</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>Scene</b> พิมพ์ <code>reTerminal</code> ในช่องค้น</span></li>
<li><span>ใน <b>Scene</b> การ์ด <b>เกตเวย์ BENTO IIoT (reTerminal)</b> ที่มีป้าย TESAIoT คือชิ้นนี้ (ไม่ใช่ <b>จอ reTerminal (เกตเวย์ HMI)</b>)</span></li>
<li><span>ใน <b>Scene</b> คลิกชิ้น reTerminal บนพื้น</span></li>
<li><span>ใน <b>Scene</b> บรรทัด <b>ชนิด</b> เป็น <code>board.reterminal</code> และ <b>รหัสในไฟล์</b> เป็น <code>rt1</code></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ป้ายข้างชิ้น reTerminal เขียน <b>ไม่ส่งข้อมูล</b></div>
</div>
</div>

---


## กิจกรรม 1 (2/5) หาชิ้น reTerminal แล้วเลือกโหมด Emulator บนเครื่องเดียวกัน (ต่อ)

<p style="font-size:.64em;margin:.1em 0"><b>แล้วเตรียมทาง</b> เลือกโหมด Emulator แล้วจับคู่ BENTO IDE</p>

<div class="play sgl"><ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>Scene</b> แถบบนขวา กด <b>ตั้งค่า</b></span></li>
<li><span>ใน <b>Scene</b> หน้าตั้งค่า แถบซ้าย กด <b>การเชื่อมต่อ</b></span></li>
<li><span>ใน <b>Scene</b> ใต้หัวข้อนั้น กด <b>เครือข่าย</b></span></li>
<li><span>ใน <b>Scene</b> มุมบนของหน้าตั้งค่า กด <b>ตัวช่วยตั้งค่า</b></span></li>
<li><span>ใน <b>Scene</b> กล่องตัวช่วย กดการ์ด <b>Emulator บนเครื่องเดียวกัน</b></span></li>
<li><span>ใน <b>Scene</b> กด <b>✕</b> ปิดกล่องตัวช่วย แล้วปิดหน้าตั้งค่า</span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r5-st-m1-05.webp" alt="เลข 5 ปุ่ม ตั้งค่า"><figcaption>เลข 5: ปุ่ม ตั้งค่า</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-m1-06.webp" alt="เลข 6 เมนู การเชื่อมต่อ"><figcaption>เลข 6: เมนู การเชื่อมต่อ</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-m1-07.webp" alt="เลข 7 เมนู เครือข่าย"><figcaption>เลข 7: เมนู เครือข่าย</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-m1-08.webp" alt="เลข 8 ปุ่ม ตัวช่วยตั้งค่า"><figcaption>เลข 8: ปุ่ม ตัวช่วยตั้งค่า</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-m1-09.webp" alt="เลข 9 การ์ด Emulator บนเครื่องเดียวกัน"><figcaption>เลข 9: การ์ด Emulator บนเครื่องเดียวกัน</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-m1-10.webp" alt="เลข 10 ปุ่มกากบาทของตัวช่วย"><figcaption>เลข 10: ปุ่มกากบาทของตัวช่วย</figcaption></figure>
</div>

---

## กิจกรรม 1 (2/5) หาชิ้น reTerminal แล้วเลือกโหมด Emulator บนเครื่องเดียวกัน (ต่อ)

<div class="play sgl"><ol class="steps" style="counter-reset:st 10">
<li><span>ใน <b>Scene</b> ไม่ต้องเปิด <b>▸ วิธีต่อบอร์ดใหม่</b> และไม่ต้องคัดลอกกล่อง 5 บรรทัด กล่องนี้ใช้กับบอร์ดจริง</span></li>
<li><span>ทำหน้า <b>จับคู่ BENTO IDE</b> ถัดไป (ขั้น 1–6) BENTO IDE จำการจับคู่ครั้งล่าสุดเท่านั้น เปลี่ยนไปใช้อีกระบบ หรือกลับมาจากระบบอื่นที่จับคู่ไว้ ให้จับคู่ใหม่</span></li>
</ol></div>
<div class="sg">
<figure><img src="img/steps/s11/s11-r5-st-m1-11.webp" alt="เลข 11 หัวข้อ วิธีต่อบอร์ดใหม่ (สำหรับบอร์ดจริง ไม่ต้องกด)"><figcaption>เลข 11: หัวข้อ วิธีต่อบอร์ดใหม่</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-st-m1-12.webp" alt="เลข 12 กล่อง 5 บรรทัดสำหรับบอร์ดจริง ไม่ต้องคัดลอก"><figcaption>เลข 12: ไอคอนคัดลอกของกล่อง 5 บรรทัด</figcaption></figure>
</div>

<div class="see"><b>ควรเห็น</b> ป้ายใต้แถบบนของ Scene เป็น <b>เครื่องนี้เท่านั้น</b> (หรือ <b>แชร์แล้ว · เฉพาะที่จับคู่</b> ถ้าคงการแชร์ไว้)</div>

---

## กิจกรรม 1 (2/5) หาชิ้น reTerminal แล้วเลือกโหมด Emulator บนเครื่องเดียวกัน (ต่อ)

<div class="think" style="font-size:.66em;margin:.2em 0"><b>อธิบาย 2 นาที:</b> บอกเพื่อนว่าการ์ด 3 ใบของตัวช่วย (Emulator บนเครื่องเดียวกัน, บอร์ดจริงใน Wi-Fi เดียวกัน, ห้องร่วม) ต่างกันที่ใครต่อกับใคร และทำไม Emulator ใช้ใบแรก ส่วนบอร์ดจริงใช้ใบที่สอง</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ทาง Emulator ของกิจกรรม 1 ใช้โหมด 1 แล้วจับคู่ BENTO IDE ในหน้าถัดไป (บอร์ดจริงมีหน้าของตัวเอง)</div>

<div class="shot"><img src="img/steps/s11/s11-crop2-mode1-cards.webp" alt="การ์ดโหมด 1 Emulator บนเครื่องเดียวกัน เลข 1 ที่ถูกเลือก" style="max-height:150px"></div>
<div class="credit">ภาพจาก BENTO Scene การ์ดตัวช่วยต่อบอร์ด การ์ดแรกคือโหมด 1</div>


---

<!-- emu-ok: การจับคู่ BENTO IDE ให้ที่อยู่ Scene แก่ Emulator เท่านั้น บอร์ดจริงไม่ได้รับ -->

## กิจกรรม 1 จับคู่ BENTO IDE

<p style="font-size:.6em;margin:.1em 0"><b>ทางหลักของ Emulator</b> ไม่ต้องวาง 5 บรรทัด (บอร์ดจริงมีหน้าของตัวเอง) · BENTO IDE จำการจับคู่ครั้งล่าสุดเท่านั้น เปลี่ยนไปใช้อีกระบบ หรือกลับมาจากระบบอื่นที่จับคู่ไว้ ให้จับคู่ใหม่ · ก่อนขั้น 1 ใน <b>Scene</b>: ถ้า Scene แชร์ให้บอร์ดอยู่แล้ว ไม่ต้องเปลี่ยนการเชื่อมต่อ จับคู่ได้เลย (ใช้บอร์ดจริงด้วย ให้คงการแชร์ไว้) ถ้ายังไม่แชร์ ให้ตั้งเป็น <b>เครื่องนี้เท่านั้น</b> ก่อน (ตั้งค่า › การเชื่อมต่อ › เครือข่าย › ใครเชื่อมต่อได้ › <b>เครื่องนี้เท่านั้น</b> › <b>บันทึกและเริ่มโบรกเกอร์กับ PLC ใหม่</b>)</p>

<div class="play sgl"><ol class="steps" style="counter-reset:st 0">
<li><span>ใน <b>Scene</b> ที่ตั้งรหัสลับแล้ว (คาบ 9) ใต้แถบบน กดป้าย (<b>เครื่องนี้เท่านั้น · ตั้งรหัสแล้ว</b> หรือ <b>แชร์แล้ว</b>)</span></li>
<li><span>ใน <b>Scene</b> หน้าต่าง <b>แชร์และจับคู่</b> กด <b>จับคู่ BENTO IDE</b> (ไม่มีปุ่มนี้: กด <b>ตั้งรหัสลับแล้วแชร์ในเครือข่ายนี้</b> › ตั้งรหัสลับ › กด <b>ไว้ทีหลัง</b> แล้วกด <b>จับคู่ BENTO IDE</b>)</span></li>
<li><span>ใน <b>Scene</b> กด <b>คัดลอก</b> ที่แถว <b>IDE บนเครื่องนี้</b> (ห้ามโพสต์หรือส่งภาพต่อ)</span></li>
<li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือบน กดปุ่ม <b>BENTO Scene</b></span></li>
<li><span>ใน <b>BENTO IDE</b> วางข้อความที่คัดลอกในขั้น 3 ลงช่อง <b>ข้อความ QR · QR text</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>จับคู่ · Pair</b></span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r5-st-emp-01.webp" alt="เลข 1 ป้าย แชร์แล้ว"><figcaption>เลข 1: ป้าย แชร์แล้ว</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-emp-02.webp" alt="เลข 2 ปุ่ม จับคู่ BENTO IDE"><figcaption>เลข 2: ปุ่ม จับคู่ BENTO IDE</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-emp-03.webp" alt="เลข 3 ปุ่มคัดลอกข้อความจับคู่ รหัสถูกปิดทึบ"><figcaption>เลข 3: ปุ่มคัดลอกข้อความจับคู่ รหัสถูกปิดทึบ</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-emp-04.webp" alt="เลข 4 ปุ่ม BENTO Scene ใน IDE"><figcaption>เลข 4: ปุ่ม BENTO Scene ใน IDE</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-emp-05.webp" alt="เลข 5 ช่อง ข้อความ QR"><figcaption>เลข 5: ช่อง ข้อความ QR</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-emp-06.webp" alt="เลข 6 ปุ่ม จับคู่ Pair"><figcaption>เลข 6: ปุ่ม จับคู่ Pair</figcaption></figure>
</div>

---

<!-- emu-ok: ทางจับคู่ใช้กับ Emulator เท่านั้น -->
## กิจกรรม 1 จับคู่ BENTO IDE (ต่อ)

<div class="play sgl"><ol class="steps" style="counter-reset:st 6">
<li><span>ใน <b>BENTO IDE</b> เปิด <code>esi-eva-board-to-scene</code> (ใช้ขั้น 1–7 ของกิจกรรม 1 (3/5) ที่อยู่ถัดไป) จบที่ <b>Open in Python</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ไม่ต้องวางบรรทัดใด กด <b>Run on Emulator</b></span></li>
<li><span>ใน <b>Chrome</b> ครั้งแรกถ้าขึ้นกล่องขอสิทธิ์ กด <b>Allow</b></span></li>
<li><span>ใน <b>Emulator</b> แผง <b>Virtual Hardware Console</b> ลากลูกบิด <b>POTEN</b></span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r5-st-emp-07.webp" alt="เลข 7 ปุ่ม Open in Python"><figcaption>เลข 7: ปุ่ม Open in Python</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-emp-08.webp" alt="เลข 8 ปุ่ม Run on Emulator"><figcaption>เลข 8: ปุ่ม Run on Emulator</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-p-emp-09.webp" alt="เลข 9 ปุ่ม Allow ในกล่องของ Chrome"><figcaption>เลข 9: ปุ่ม Allow ในกล่องของ Chrome</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-p-emp-10.webp" alt="เลข 10 ลูกบิด POTEN"><figcaption>เลข 10: ลูกบิด POTEN</figcaption></figure>
</div>

---

## กิจกรรม 1 จับคู่ BENTO IDE (ต่อ)

<div class="shot"><img src="img/steps/s11/s11-r5-real-eva-pot50.webp" alt="จอ Emulator ลูกบิด 50 และชิ้น Eva Kit ใน Scene ขึ้น Knob 50" style="max-height:290px"></div>
<div class="credit">ภาพจาก BENTO Emulator (ซ้าย) และ Scene (ขวา) ลูกบิด 50</div>

<div class="see"><b>ควรเห็น</b> ชิ้น <b>Eva Kit</b> ใน Scene ขยับตามลูกบิด</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ชิ้นค้าง 0 ดูว่า Scene เป็นรุ่น 0.9.5 ขึ้นไป หรือจับคู่ใหม่ที่ข้อ 1–6 บอร์ดจริงใช้ทางนี้ไม่ได้ ให้ทำหน้า "กิจกรรม 1 บอร์ดจริง"</div>

---

<!-- emu-ok: b โหมด 1 ของ Scene สอนบน Emulator ที่อยู่เครื่องเดียวกับ Scene -->

## กิจกรรม 1 (3/5) รันตัวอย่าง Eva Kit บน Emulator แล้วหมุนลูกบิด

<div class="play sgl"><ol class="steps" style="counter-reset:st 0">
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Welcome</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กดการ์ด <b>PSoC Edge Eval Kit</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>✕</b> ปิดหน้าต่าง</span></li>
<li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือบน กด <b>Examples</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ช่องค้น พิมพ์ <a href="https://ide.bentoedge.com/?example=esi-eva-board-to-scene&board=ifx.psoc_edge_e84.eval_epc2" target="_blank"><code>esi-eva-board-to-scene</code></a></span></li>
<li><span>ใน <b>BENTO IDE</b> กดการ์ดตัวอย่าง</span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r5-st-eva-01.webp" alt="เลข 1 ปุ่ม Welcome"><figcaption>เลข 1: ปุ่ม Welcome</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-eva-02.webp" alt="เลข 2 การ์ด PSoC Edge Eval Kit"><figcaption>เลข 2: การ์ด PSoC Edge Eval Kit</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-eva-03.webp" alt="เลข 3 ปุ่มปิดหน้าต่าง"><figcaption>เลข 3: ปุ่มปิดหน้าต่าง</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-eva-04.webp" alt="เลข 4 ปุ่ม Examples"><figcaption>เลข 4: ปุ่ม Examples</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-eva-05.webp" alt="เลข 5 ช่องค้นตัวอย่าง"><figcaption>เลข 5: ช่องค้นตัวอย่าง</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-eva-06.webp" alt="เลข 6 การ์ดตัวอย่าง"><figcaption>เลข 6: การ์ดตัวอย่าง</figcaption></figure>
</div>

---

<!-- emu-ok: กิจกรรม 1 โหมด 1 Emulator แทนบอร์ด -->
## กิจกรรม 1 (3/5) รันตัวอย่าง Eva Kit บน Emulator แล้วหมุนลูกบิด (ต่อ)

<div class="play sgl"><ol class="steps" style="counter-reset:st 6">
<li><span>ใน <b>BENTO IDE</b> กด <b>Open in Python</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ดูบรรทัด 1 ยังเป็น <code>SCENE_IP = ""</code> ไม่ต้องแก้</span></li>
<li><span>ไม่ต้องวาง 5 บรรทัด เบราว์เซอร์นี้จับคู่ BENTO IDE แล้ว IDE ใส่ที่อยู่และพอร์ตให้เองตอนกด <b>Run on Emulator</b></span></li>
<li><span>ใน <b>BENTO IDE</b> เหนือช่องโค้ด กด <b>Run on Emulator</b></span></li>
<li><span>ใน <b>Chrome</b> ครั้งแรกถ้าขึ้นกล่องขอสิทธิ์ กด <b>Allow</b></span></li>
<li><span>ใน <b>Emulator</b> แผง <b>Virtual Hardware Console</b> หมุน <b>POTEN</b> ไป 50</span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r5-st-eva-07.webp" alt="เลข 7 ปุ่ม Open in Python"><figcaption>เลข 7: ปุ่ม Open in Python</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-eva-08.webp" alt="เลข 8 บรรทัด 1–6 เริ่มที่ SCENE_IP (ภาพถ่ายตอนลากเลือกไว้ ไม่ต้องเลือก)"><figcaption>เลข 8: บรรทัด 1–6 ที่เลือก</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-eva-09.webp" alt="เลข 9 บรรทัดบนสุดของโค้ด (ภาพนี้ถ่ายตอนยังวาง 5 บรรทัด ตอนนี้ปล่อย SCENE_IP ว่างไว้)"><figcaption>เลข 9: ภาพถ่ายตอนยังวาง 5 บรรทัด ตอนนี้ปล่อยว่างไว้</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-eva-10.webp" alt="เลข 10 ปุ่ม Run on Emulator"><figcaption>เลข 10: ปุ่ม Run on Emulator</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-p-eva-11.webp" alt="เลข 11 ปุ่ม Allow"><figcaption>เลข 11: ปุ่ม Allow</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-p-eva-12.webp" alt="เลข 12 ลูกบิด POTEN ที่ 50 (ภาพถ่ายก่อนจับคู่ จอจึงขึ้น จับคู่ BENTO IDE ใน Scene ของเราหลังจับคู่ต้องไม่ขึ้นป้ายนี้)"><figcaption>เลข 12: ลูกบิด POTEN ที่ 50 (ภาพถ่ายก่อนจับคู่ จอจึงขึ้น "จับคู่ BENTO IDE ใน Scene" ของเราหลังจับคู่ต้องไม่ขึ้นป้ายนี้)</figcaption></figure>
</div>

---

## กิจกรรม 1 (3/5) รันตัวอย่าง Eva Kit บน Emulator แล้วหมุนลูกบิด (ต่อ 2)

<div class="play sgl"><ol class="steps" style="counter-reset:st 12">
<li><span>ใน <b>Emulator</b> หมุนลูกบิดต่อให้เกิน 70</span></li>
</ol></div>
<div class="sg">
<figure><img src="img/steps/s11/s11-r5-p-eva-13.webp" alt="เลข 13 ลูกบิด POTEN เกิน 70 (ภาพถ่ายก่อนจับคู่ จอจึงขึ้น จับคู่ BENTO IDE ใน Scene ของเราหลังจับคู่ต้องไม่ขึ้นป้ายนี้)"><figcaption>เลข 13: ลูกบิด POTEN เกิน 70 (ภาพถ่ายก่อนจับคู่ จอจึงขึ้น "จับคู่ BENTO IDE ใน Scene" ของเราหลังจับคู่ต้องไม่ขึ้นป้ายนี้)</figcaption></figure>
</div>

---

## กิจกรรม 1 (3/5) รันตัวอย่าง Eva Kit บน Emulator แล้วหมุนลูกบิด (ต่อ)

<div class="shot"><img src="img/steps/s11/s11-r4-eva-nobroker.webp" alt="จอตัวอย่าง Eva Kit บน Emulator ป้าย จับคู่ BENTO IDE ใน Scene" style="max-height:300px"></div>
<div class="credit">ภาพจาก BENTO Emulator: <b>จับคู่ BENTO IDE ใน Scene</b> คือจอทำงาน แต่ยังไม่ได้ต่อ Scene</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> จอขึ้น <b>จับคู่ BENTO IDE ใน Scene</b> แปลว่าเบราว์เซอร์นี้ยังไม่ได้จับคู่ · ขึ้น <b>เปิด Scene หรือจับคู่ใหม่</b> แปลว่า Scene ปิดอยู่ หรือกด <b>Block</b> ที่ Chrome (แก้: ทำ 6 ขั้นในหน้าถัดไป) ชิ้นค้าง 0 ให้จับคู่ BENTO IDE ใหม่ และปล่อย <code>SCENE_IP = ""</code> ว่าง หาตัวอย่างไม่เจอ: คัดลอก <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/eva-board-to-scene.py" target="_blank"><code>eva-board-to-scene.py</code></a> (GitHub ของคอร์ส คาบ 11) วางในแท็บ <b>Python</b></div>

---

## กิจกรรม 1 (3/5) แก้เมื่อกด Block ใน Chrome

<div class="play sgl"><ol class="steps" style="counter-reset:st 0">
<li><span>ใน <b>Chrome</b> กดไอคอนซ้ายช่องที่อยู่</span></li>
<li><span>ใน <b>Chrome</b> ในเมนูที่เปิด กด <b>Site settings</b></span></li>
<li><span>ใน <b>Chrome</b> หน้า Settings ล่างสุด แถว <b>Local network</b> กดช่องข้างแถวนั้น</span></li>
<li><span>ใน <b>Chrome</b> ในรายการที่เปิด กด <b>Allow</b></span></li>
<li><span>ใน <b>Chrome</b> กดแท็บ <b>BENTO AI IDE</b></span></li>
<li><span>ใน <b>Chrome</b> แถบใต้ช่องที่อยู่ กด <b>Reload</b></span></li>
</ol></div>
<div class="sg">
<figure><img src="img/steps/s11/s11-st-net-1.webp" alt="เลข 1 ไอคอนซ้ายช่องที่อยู่"><figcaption>เลข 1</figcaption></figure>
<figure><img src="img/steps/s11/s11-st-net-2.webp" alt="เลข 2 เมนู Site settings"><figcaption>เลข 2</figcaption></figure>
<figure><img src="img/steps/s11/s11-st-net-3.webp" alt="เลข 3 ช่องของแถว Local network"><figcaption>เลข 3</figcaption></figure>
<figure><img src="img/steps/s11/s11-st-net-4.webp" alt="เลข 4 รายการ Allow"><figcaption>เลข 4</figcaption></figure>
<figure><img src="img/steps/s11/s11-st-net-5.webp" alt="เลข 5 แท็บ BENTO AI IDE"><figcaption>เลข 5</figcaption></figure>
<figure><img src="img/steps/s11/s11-st-net-6.webp" alt="เลข 6 ปุ่ม Reload"><figcaption>เลข 6</figcaption></figure>
</div>

<div class="credit">ภาพจาก Chrome ภาษาอังกฤษ ในภาพช่องยังเป็น Ask ของคุณอาจเป็น Block บางรุ่นชื่อแถวว่า Local network access ถ้า Scene อยู่เครื่องเดียวกันและใช้ <code>127.0.0.1</code> ตั้งแถว <b>Apps on device</b> แบบเดียวกัน</div>

---


## ถ้า Scene ไม่รับ Emulator: จับคู่ BENTO IDE

<div class="ifnot" style="font-size:.66em"><b>ถ้าเห็นแบบนี้:</b> Scene ขึ้น "… (BENTO IDE) เชื่อมต่อไม่ได้: IDE ต้องส่งรหัสเข้าร่วมหรือชื่อผู้ใช้และรหัสผ่านมาด้วย Scene ไม่รับหน้า IDE ที่ไม่มีรหัสเมื่อแชร์ในเครือข่าย" หรือจอ Emulator ค้าง <code>เปิด Scene หรือจับคู่</code> (เคยจับคู่แล้ว ข้อความลงท้ายด้วย "ใหม่") และ TERMINAL ขึ้น <code>CONNACK refused rc=5</code></div>
<div class="tip" style="font-size:.66em">Scene ที่ตั้งรหัสลับแล้วรับเฉพาะ IDE ที่จับคู่ เปลี่ยนกลับเป็น <b>เครื่องนี้เท่านั้น</b> ก็ยังไม่รับ · BENTO IDE จำการจับคู่ครั้งล่าสุดเท่านั้น เปลี่ยนไปใช้อีกระบบ หรือกลับมาจากระบบอื่นที่จับคู่ไว้ ให้จับคู่ใหม่ (เปลี่ยนเบราว์เซอร์ก็ต้องจับคู่ใหม่)</div>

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


## ถ้า Scene ไม่รับ Emulator: จับคู่ BENTO IDE (ต่อ)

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


## ถ้า Scene ไม่รับ Emulator: จับคู่ BENTO IDE (ต่อ 2)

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
## กิจกรรม 1 (3/5) รันตัวอย่าง Eva Kit บน Emulator แล้วหมุนลูกบิด (ต่อ)

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div class="stack">
<img src="img/steps/s11/s11-r5-real-eva-pot50.webp" alt="ซ้าย Emulator Eva Kit Pot 50 เปอร์เซ็นต์ จุด A ขวา Scene ชิ้น Eva Kit Knob 50 จุด B">
<img src="img/steps/s11/s11-r5-real-eva-pot91-warning.webp" alt="ซ้าย Emulator Pot 91 จุด A และ warning: 1 จุด B ขวา Scene Knob 91 กับสามเหลี่ยมเตือน จุด C">
<div class="credit">ภาพจาก BENTO Emulator (ซ้าย) และ Scene (ขวา) บน: 50 ล่าง: 91 โหมด 1 Emulator แทนบอร์ด</div>
</div>
<div>
<div class="think" style="font-size:.7em"><b>ทาย</b> หมุนลูกบิดเกิน 70 ชิ้น Eva Kit ใน Scene จะเปลี่ยนอย่างไร</div>
<div class="see"><b>ควรเห็น</b> ภาพบน A <b>Pot 50 %</b> บนจอ B <b>Knob (%) 50</b> บนชิ้น ภาพล่าง A <b>Pot 91 %</b> B <b>warning: 1</b> บนจอ C <b>Knob 91</b> กับสามเหลี่ยมเตือนสีเหลืองบนชิ้น <b>B0:---</b> คือยังไม่แตะ CapSense (แตะแล้วขึ้น ON) ไมค์บน Emulator เป็นค่าจำลอง <b>Mic (%)</b> บนชิ้นจึงขยับเอง</div>
<p style="font-size:.66em;margin:.2em 0"><b>ปุ่มและสัมผัสบนบอร์ด:</b> กดค้างไว้ 2–3 วินาที (บอร์ดส่งค่าวินาทีละครั้ง กดสั้นการ์ดอาจไม่ทันเห็น)</p>
<p style="font-size:.66em;margin:.2em 0"><b>อ่าน</b> หา <code>contract()</code> ในโค้ด คีย์ <code>pot</code> คือเลขบนการ์ด <b>ปุ่มหมุน</b> ส่งไปที่ <code>esi/eva1/state</code></p>
<p style="font-size:.66em;margin:.2em 0"><b>อ่านป้ายให้ถูก</b> ป้าย <b>Simulated</b> ในแผงซ้ายยังไม่เปลี่ยนตาม ให้ดูคอลัมน์ <b>ที่มา</b> ของแถว <code>esi/eva1/state</code> ในแผงข้อความ MQTT ต้องเป็น <b>บอร์ด</b> และดูค่าบนชิ้น</p>
</div>
</div>

<div class="dots">

① `"pot": v["pot"]` → Pot บนจอ (ภาพบน A) และ Knob บนชิ้น (ภาพบน B)
② `1 if v["pot"] >= WARN_POT else 0` → warning: 1 (ภาพล่าง B) และสามเหลี่ยมเตือนบนชิ้น (ภาพล่าง C)

</div>


---

<!-- emu-ok: b โหมด 1 ของ Scene สอนบน Emulator ที่อยู่เครื่องเดียวกับ Scene -->

## กิจกรรม 1 (4/5) รันตัวอย่าง reTerminal กด F1 แล้วดูช่อง ที่มา

<div class="play sgl"><ol class="steps" style="counter-reset:st 0">
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Welcome</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กดการ์ด <b>BENTO RPi (reTerminal)</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>✕</b> ปิดหน้าต่าง</span></li>
<li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือบน กด <b>Examples</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ช่องค้น พิมพ์ <a href="https://ide.bentoedge.com/?example=esi-reterminal-board-to-scene" target="_blank"><code>esi-reterminal-board-to-scene</code></a></span></li>
<li><span>ใน <b>BENTO IDE</b> กดการ์ดตัวอย่าง</span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r5-st-eva-01.webp" alt="เลข 1 ปุ่ม Welcome"><figcaption>เลข 1: ปุ่ม Welcome</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-rt-02.webp" alt="เลข 2 การ์ด BENTO RPi (reTerminal)"><figcaption>เลข 2: การ์ด BENTO RPi (reTerminal)</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-rt-03.webp" alt="เลข 3 ปุ่มปิดหน้าต่าง"><figcaption>เลข 3: ปุ่มปิดหน้าต่าง</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-eva-04.webp" alt="เลข 4 ปุ่ม Examples"><figcaption>เลข 4: ปุ่ม Examples</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-rt-05.webp" alt="เลข 5 ช่องค้นตัวอย่าง"><figcaption>เลข 5: ช่องค้นตัวอย่าง</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-rt-06.webp" alt="เลข 6 การ์ดตัวอย่าง reTerminal"><figcaption>เลข 6: การ์ดตัวอย่าง reTerminal</figcaption></figure>
</div>

---

<!-- emu-ok: กิจกรรม 1 โหมด 1 Emulator แทนบอร์ด -->
## กิจกรรม 1 (4/5) รันตัวอย่าง reTerminal กด F1 แล้วดูช่อง ที่มา (ต่อ)

<div class="play sgl"><ol class="steps" style="counter-reset:st 6">
<li><span>ใน <b>BENTO IDE</b> กด <b>Open in Python</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ดูบรรทัด 1 ยังเป็น <code>SCENE_IP = ""</code> ไม่ต้องแก้</span></li>
<li><span>ไม่ต้องวาง 5 บรรทัด เบราว์เซอร์นี้จับคู่ BENTO IDE แล้ว IDE ใส่ที่อยู่และพอร์ตให้เองตอนกด <b>Run on Emulator</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Run on Emulator</b></span></li>
<li><span>ใน <b>Emulator</b> แผง <b>Virtual Hardware Console</b> กด <b>F1</b> ค้างไว้</span></li>
<li><span>ใน <b>Scene</b> แถบบน กด <b>แผงช่าง</b> แล้วดูแผงข้อความ MQTT</span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r5-st-rt-07.webp" alt="เลข 7 ปุ่ม Open in Python"><figcaption>เลข 7: ปุ่ม Open in Python</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-rt-08.webp" alt="เลข 8 บรรทัด 1–6 ของตัวอย่าง เริ่มที่ SCENE_IP"><figcaption>เลข 8: บรรทัด 1–6 ของตัวอย่าง</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-eva-09.webp" alt="เลข 9 บรรทัดบนสุดของโค้ด (ภาพจากไฟล์ Eva Kit ถ่ายตอนยังวาง 5 บรรทัด ตอนนี้ปล่อย SCENE_IP ว่างไว้)"><figcaption>เลข 9: ภาพจากไฟล์ Eva Kit ถ่ายตอนยังวาง 5 บรรทัด ตอนนี้ปล่อยว่างไว้</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-eva-10.webp" alt="เลข 10 ปุ่ม Run on Emulator (ภาพจากไฟล์ Eva Kit)"><figcaption>เลข 10: ปุ่ม Run on Emulator (ภาพจากไฟล์ Eva Kit)</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-rt-11.webp" alt="เลข 11 ปุ่ม F1 ในแผง Virtual Hardware Console (ภาพถ่ายก่อนจับคู่ จอจึงขึ้น จับคู่ BENTO IDE ใน Scene ของเราหลังจับคู่ต้องไม่ขึ้นป้ายนี้)"><figcaption>เลข 11: ปุ่ม F1 ในแผง Virtual Hardware Console (ภาพถ่ายก่อนจับคู่ จอจึงขึ้น "จับคู่ BENTO IDE ใน Scene" ของเราหลังจับคู่ต้องไม่ขึ้นป้ายนี้)</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-rt-12.webp" alt="เลข 12 ปุ่ม แผงช่าง"><figcaption>เลข 12: ปุ่ม แผงช่าง</figcaption></figure>
</div>

---

## กิจกรรม 1 (4/5) รันตัวอย่าง reTerminal กด F1 แล้วดูช่อง ที่มา (ต่อ)

<div class="shot"><img src="img/steps/s11/s11-r5-real-rt-idle.webp" alt="ซ้าย Emulator reTerminal linked USR LED off ขวา Scene ชิ้น reTerminal USR LED 0 ก่อนกด F1" style="max-height:330px"></div>
<div class="credit">ภาพจาก BENTO Emulator (ซ้าย) และ BENTO Scene (ขวา) ยังไม่กด F1: USR LED off และ USR LED 0 Scene 0.7.3 โหมด 1</div>

<div class="see"><b>ควรเห็น</b> ก่อนกด F1 จอขึ้น <b>USR LED: off</b> ชิ้นใน Scene ขึ้น <b>USR LED 0</b></div>

---
## กิจกรรม 1 (4/5) รันตัวอย่าง reTerminal กด F1 แล้วดูช่อง ที่มา (ต่อ)

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div class="stack">
<img src="img/steps/s11/s11-r5-real-rt-f1-usrled.webp" alt="ซ้าย Emulator reTerminal กด F1 จุด A USR LED: on จุด B ขวา Scene ชิ้น reTerminal Key F1 1 จุด C USR LED 1 จุด D">
<div class="credit">ภาพจาก BENTO Emulator และ Scene กด F1 ค้าง Scene 0.7.3 โหมด 1 Emulator แทนบอร์ด ภาพ Scene ถ่ายหลังภาพ Emulator ครู่เดียว</div>
</div>
<div>
<div class="see"><b>ควรเห็น</b> ภาพบน A ปุ่ม <b>F1</b> ที่กด B <b>USR LED: on</b> บนจอ C <b>Key F1 1</b> D <b>USR LED 1</b> บนชิ้น</div>
<p style="font-size:.66em;margin:.2em 0"><b>แก้ 1 จุด</b> กลับไปตัวอย่าง Eva Kit แก้ <code>WARN_POT = 70</code> เป็น 50 ทายก่อนว่าเตือนจะขึ้นที่เท่าไร แล้วรันใหม่<br><b>ลองแล้วจด</b> กด <b>Stop</b> ที่ตัวอย่าง Eva Kit ชิ้น Eva ใน Scene ขึ้นอะไร ค้างเลขเดิม หรือบอกว่าออฟไลน์ (ตอนผู้สอนลองบน Emulator ชิ้นค้างเลขสุดท้าย ไม่ขึ้นออฟไลน์ ถ้าเห็นต่าง จดบอกโค้ช)</p>
</div>
</div>

---
## กิจกรรม 1 (4/5) รันตัวอย่าง reTerminal กด F1 แล้วดูช่อง ที่มา (ต่อ 2)

<img style="max-height:300px" src="img/steps/s11/s11-r8-live-4-esi.webp" alt="แผงข้อความ MQTT จุด A ช่องที่มา จุด B แถวบอร์ด esi/rt1/state จุด C แถว Scene esi/rt1/seen">
<div class="credit">ภาพจาก BENTO Scene แผงข้อความ MQTT (Scene 0.7.4)</div>

<div class="see"><b>ควรเห็น</b> ภาพล่าง จุด A ช่อง <b>ที่มา</b> จุด B แถว <code>esi/rt1/state</code> มาจาก <b>บอร์ด</b> จุด C แถว <code>esi/rt1/seen</code> ที่มาเป็น Scene ป้าย <b>Simulated</b> ในแผงซ้ายยังไม่เปลี่ยนตาม (แก้ใน Scene รุ่นถัดไป) ให้ดูคอลัมน์ <b>ที่มา</b> · ในแถว Scene <code>cpu_usage</code> และ <code>plc_connections</code> เป็น 0 เพราะบอร์ดไม่ได้ส่ง ไม่ใช่ค่าที่วัดได้</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> มีแต่แถว <b>Scene</b> ไม่มีแถว <b>บอร์ด</b> แปลว่าตัวอย่างส่งไปหัวข้ออื่น ดูว่า <code>PREFIX</code> เป็น <code>esi/</code> และเบราว์เซอร์นี้จับคู่ BENTO IDE แล้ว (Scene รุ่น 0.9.5 ขึ้นไป)</div>

---


## กิจกรรม 1 บอร์ดจริง: Eva Kit ของฉันขยับชิ้นใน Scene

<p style="font-size:.64em;margin:.1em 0"><b>ก่อนเริ่ม</b> เปิด <code>esi-board-live.bentoscene</code> ใน Scene Eva Kit ต่อ Wi-Fi วงเดียวกับโน้ตบุ๊ก (การ์ด <b>Wi-Fi Setting</b> บนจอบอร์ด) เสียบ USB · <b>หลังขั้น 7 (ตั้งรหัสลับ)</b> Emulator ต้องจับคู่ BENTO IDE (กิจกรรม 1 (3/5)) · BENTO IDE จำการจับคู่ครั้งล่าสุดเท่านั้น เปลี่ยนไปใช้อีกระบบ หรือกลับมาจากระบบอื่นที่จับคู่ไว้ ให้จับคู่ใหม่</p>
<!-- dense-ok: 8 คลิกพร้อมภาพ ตรวจแล้วอ่านได้และอยู่เหนือแถบหน้า -->

<div class="play sgl"><ol class="steps" style="counter-reset:st 0">
<li><span>ใน <b>Scene</b> แผงซ้าย กล่องเหลือง กด <b>ตั้งค่าความปลอดภัย</b></span></li>
<li><span>ใน <b>Scene</b> แถบซ้ายของหน้าตั้งค่า กด <b>เครือข่าย</b></span></li>
<li><span>ใน <b>Scene</b> เลื่อนลง เลือก <b>ทุกเครื่องในเครือข่าย</b></span></li>
<li><span>ใน <b>Scene</b> กด <b>บันทึกและเริ่มโบรกเกอร์กับ PLC ใหม่</b></span></li>
<li><span>ใน <b>Scene</b> ช่อง <b>รหัสลับ</b> พิมพ์รหัสของเรา 12 ตัวขึ้นไป</span></li>
<li><span>ใน <b>Scene</b> ช่อง <b>พิมพ์ซ้ำ</b> พิมพ์รหัสเดิม</span></li>
<li><span>ใน <b>Scene</b> กด <b>ตั้งรหัสลับและล็อกเลย</b></span></li>
<li><span>ใน <b>Scene</b> กด <b>แชร์ตอนนี้</b></span></li>
</ol></div>
<style scoped>.sg figure img{max-height:118px !important;height:118px !important;object-fit:contain}</style>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r5-st-rb-01.webp" alt="เลข 1 ลิงก์ ตั้งค่าความปลอดภัย"><figcaption>เลข 1: ลิงก์ ตั้งค่าความปลอดภัย</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-rb-02.webp" alt="เลข 2 เมนู เครือข่าย"><figcaption>เลข 2: เมนู เครือข่าย</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-rb-03.webp" alt="เลข 3 ตัวเลือก ทุกเครื่องในเครือข่าย"><figcaption>เลข 3: ตัวเลือก ทุกเครื่องในเครือข่าย</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-rb-04.webp" alt="เลข 4 ปุ่มบันทึกและเริ่มใหม่"><figcaption>เลข 4: ปุ่มบันทึกและเริ่มใหม่</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-rb-05.webp" alt="เลข 5 เลข 6 เลข 7 ช่องรหัสลับ ช่องพิมพ์ซ้ำ ปุ่มตั้งรหัสลับ"><figcaption>เลข 5 เลข 6 เลข 7: ช่องรหัสลับ ช่องพิมพ์ซ้ำ ปุ่มตั้งรหัสลับ</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-rb-08.webp" alt="เลข 8 ปุ่ม แชร์ตอนนี้"><figcaption>เลข 8: ปุ่ม แชร์ตอนนี้</figcaption></figure>
</div>


---

## กิจกรรม 1 บอร์ดจริง: Eva Kit ของฉันขยับชิ้นใน Scene (ต่อ)

<div class="boardcheck" style="background:#fff3e0;border-left:6px solid #ef6c00;border-radius:6px;padding:.1em .5em;margin:.1em 0;font-size:.6em"><b>เช็กก่อนต่อ:</b> จอบอร์ด › BENTO Playground ยังมีโปรแกรมเก่า? ลบก่อน (ถังขยะ › Tap again)</div>

<div class="play sgl"><ol class="steps" style="counter-reset:st 8">
<li><span>ใน <b>Scene</b> กด <b>✕</b> ปิดหน้าตั้งค่า</span></li>
<li><span>ใน <b>Scene</b> ใต้แถบบน กดป้าย <b>แชร์แล้ว · เฉพาะที่จับคู่</b></span></li>
<li><span>ใน <b>Scene</b> กด <b>จับคู่บอร์ด</b></span></li>
<li><span>ใน <b>Scene</b> ช่อง <b>ชื่อบอร์ด</b> พิมพ์ <code>bento-eva-board</code> (ตรงกับ <code>CLIENT</code> ในโปรแกรม)</span></li>
<li><span>ใน <b>Scene</b> ช่อง <b>บทบาท</b> เลือก <b>ผู้ควบคุม (สั่งงานได้)</b></span></li>
<li><span>ใน <b>Scene</b> ติ๊ก <code>esi/eva1/state</code> ช่องเดียว</span></li>
<li><span>ใน <b>Scene</b> กด <b>สร้างรหัส</b></span></li>
<li><span>ใน <b>BENTO IDE</b> (เสียบสาย USB แล้ว เลือกบอร์ด Eval Kit) กด <b>Connect</b></span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r5-st-rb-09.webp" alt="เลข 9 ปุ่มกากบาทของหน้าตั้งค่า"><figcaption>เลข 9: ปุ่มกากบาทของหน้าตั้งค่า</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-rb-10.webp" alt="เลข 10 ป้าย แชร์แล้ว"><figcaption>เลข 10: ป้าย แชร์แล้ว</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-rb-11.webp" alt="เลข 11 ปุ่ม จับคู่บอร์ด"><figcaption>เลข 11: ปุ่ม จับคู่บอร์ด</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-rb-12.webp" alt="เลข 12 เลข 13 เลข 14 เลข 15 ชื่อบอร์ด บทบาทผู้ควบคุม หัวข้อ esi/eva1/state และปุ่มสร้างรหัส"><figcaption>เลข 12 เลข 13 เลข 14 เลข 15: ชื่อบอร์ด บทบาทผู้ควบคุม หัวข้อ esi/eva1/state และปุ่มสร้างรหัส</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-rb-16.webp" alt="เลข 16 ปุ่ม Connect"><figcaption>เลข 16: ปุ่ม Connect</figcaption></figure>
</div>

---

## กิจกรรม 1 บอร์ดจริง: Eva Kit ของฉันขยับชิ้นใน Scene (ต่อ 2)

<div class="play sgl"><ol class="steps" style="counter-reset:st 16">
<li><span>ใน <b>Chrome</b> กล่องเลือกพอร์ต เลือก <b>KitProg3</b></span></li>
<li><span>ใน <b>Chrome</b> กล่องเดิม กด <b>Connect</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ช่องล่างของ <b>TERMINAL</b> พิมพ์ <code>import mqtt</code> แล้ว Enter</span></li>
<li><span>ใน <b>Scene</b> แผ่นรหัส กดปุ่ม <b>คัดลอกบรรทัด</b> (ได้ 2 บรรทัด) แล้วใน <b>BENTO IDE</b> วาง กด Home (Mac: ⌘+←) ถ้าเห็น <code>import mqtt mqtt.pair</code> ติดกัน พิมพ์ <code>;</code> หลัง <code>import mqtt</code> แล้ว Enter</span></li>
<li><span>ใน <b>Scene</b> การ์ด <b>บอร์ดขอเข้าร่วม</b> ตรวจชื่อ แล้วกด <b>รับบอร์ดนี้</b></span></li>
<li><span>ใน <b>Scene</b> แผ่นรหัส กด <b>เสร็จ</b></span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r5-st-rb-17.webp" alt="เลข 17 พอร์ต KitProg3"><figcaption>เลข 17: พอร์ต KitProg3</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-rb-18.webp" alt="เลข 18 ปุ่ม Connect ในกล่องพอร์ต"><figcaption>เลข 18: ปุ่ม Connect ในกล่องพอร์ต</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-rb-19.webp" alt="เลข 19 พิมพ์ import mqtt ใน TERMINAL"><figcaption>เลข 19: พิมพ์ import mqtt ใน TERMINAL</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-rb-20.webp" alt="เลข 20 บรรทัด mqtt.pair รหัสและ IP ปิดทึบ"><figcaption>เลข 20: บรรทัด mqtt.pair รหัสและ IP ปิดทึบ</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-rb-21.webp" alt="เลข 21 ปุ่ม รับบอร์ดนี้"><figcaption>เลข 21: ปุ่ม รับบอร์ดนี้</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-rb-22.webp" alt="เลข 22 ปุ่ม เสร็จ"><figcaption>เลข 22: ปุ่ม เสร็จ</figcaption></figure>
</div>

---

## กิจกรรม 1 บอร์ดจริง: Eva Kit ของฉันขยับชิ้นใน Scene (ต่อ 3)

<div class="play sgl"><ol class="steps" style="counter-reset:st 22">
<li><span>ใน <b>Scene</b> แผง <b>ต่อบอร์ด</b> กดไอคอน <b>คัดลอก</b> ของกล่อง 5 บรรทัด</span></li>
<li><span>ใน <b>BENTO IDE</b> เปิด <code>esi-eva-board-to-scene</code> ใหม่ (กิจกรรม 1 (3/5) ขั้น 4–7) จบที่ <b>Open in Python</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ลากเลือกบรรทัด 1–6 (<code>SCENE_IP = ""</code> ถึง <code>PREFIX = "esi/"</code>)</span></li>
<li><span>ใน <b>BENTO IDE</b> Cmd+V (Windows: Ctrl+V) วาง 5 บรรทัดจากขั้น 23 ทับ เช็ก: บรรทัด 1 ขึ้นต้น <code>BROKER =</code> และมี <code>PREFIX</code> บรรทัดเดียว</span></li>
<li><span>ใน <b>BENTO IDE</b> บนซ้าย กด <b>Program to Device</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r8-st-rb-23.webp" alt="เลข 23 ไอคอนคัดลอกกล่อง 5 บรรทัด"><figcaption>เลข 23: ไอคอนคัดลอกกล่อง 5 บรรทัด</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-p-rb-24.webp" alt="เลข 24 ปุ่ม Open in Python"><figcaption>เลข 24: ปุ่ม Open in Python</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-p-rb-25.webp" alt="เลข 25 บรรทัด 1–6 ที่เลือก"><figcaption>เลข 25: บรรทัด 1–6 ที่เลือก</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-p-rb-26s.webp" alt="เลข 26 5 บรรทัดที่วางแล้ว"><figcaption>เลข 26: 5 บรรทัดที่วางแล้ว</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-p-rb-27.webp" alt="เลข 27 ปุ่ม Program to Device"><figcaption>เลข 27: ปุ่ม Program to Device</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-p-rb-28.webp" alt="เลข 28 ปุ่ม Replace"><figcaption>เลข 28: ปุ่ม Replace</figcaption></figure>
</div>

---

## กิจกรรม 1 บอร์ดจริง: Eva Kit ของฉันขยับชิ้นใน Scene (ต่อ 4)

<div class="play sgl"><ol class="steps" style="counter-reset:st 28">
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b></span></li>
</ol></div>
<div class="sg">
<figure><img src="img/steps/s11/s11-r5-p-rb-29.webp" alt="เลข 29 ปุ่ม OK"><figcaption>เลข 29: ปุ่ม OK</figcaption></figure>
</div>

---

## กิจกรรม 1 บอร์ดจริง: Eva Kit ของฉันขยับชิ้นใน Scene (ต่อ)

<div class="sg"><figure><img style="max-height:165px;object-fit:contain" src="img/steps/s11/s11-p-rb-pair-result.webp" alt="TERMINAL หลังจับคู่ ขึ้น PAIR paired as bento-eva-board"><figcaption>หลังขั้น 22: <code>[PAIR] paired as 'bento-eva-board'</code></figcaption></figure><figure><img style="max-height:165px;object-fit:contain" src="img/steps/s11/s11-p-rb-live.webp" alt="Scene ชิ้น Eva Kit ขึ้นค่าจากบอร์ดจริง จุดเขียว"><figcaption>หลังขั้น 29: จุดเขียว ค่าบนชิ้นตามบอร์ด</figcaption></figure><figure><img style="max-height:165px;object-fit:contain" src="img/steps/s11/s11-st-rb-90.webp" alt="Scene ปฏิเสธบอร์ดที่จับคู่ด้วยบทบาทผิด"><figcaption>ตัวอย่างที่ผิด: บทบาท <b>เกตเวย์</b> ถูกปฏิเสธ</figcaption></figure></div>

<div class="see"><b>ควรเห็น</b> หมุนลูกบิดบน Eva Kit ค่าบนชิ้นเปลี่ยนตาม แถวซ้ายอาจยังเขียน "ต่อแล้ว รอค่าแรก" ดูที่ชิ้น</div>

<div class="tip" style="font-size:.66em"><b>ปุ่มและสัมผัสบนบอร์ด:</b> กดค้างไว้ 2–3 วินาที (บอร์ดส่งค่าวินาทีละครั้ง กดสั้นการ์ดอาจไม่ทันเห็น)</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ถูกปฏิเสธ: จับคู่ใหม่ บทบาท <b>ผู้ควบคุม</b> และชื่อต้องเป็น <code>bento-eva-board</code> <code>cannot reach</code>: Wi-Fi คนละวง หรือบรรทัดไม่ครบ: กด <b>คัดลอกบรรทัด</b> ใหม่แล้ววางอีกครั้ง · <b>Wi-Fi บล็อก → ใช้โบรกเกอร์ภายนอก (ดูคาบ 3 หน้า 34–37)</b></div>

<div class="play" style="display:block"><div class="tip" style="font-size:.62em">ไฟ LED2 / LED3 เป็น 0 เพราะตัวอย่างนี้สั่งเฉพาะ LED1 ลองเพิ่มบรรทัดในกล่องใต้ <code>led_red = gpio.led(0)</code> ในโปรแกรม รันใหม่ แล้วดูการ์ดเปลี่ยน</div></div>
<pre style="font-size:.78em;margin:.2em 0;padding:.35em .9em"><code>gpio.led(1).on()</code></pre>
<div class="play" style="display:block"><div class="ifnot" style="font-size:.6em"><b>ถ้าเห็นแบบนี้:</b> ชิ้นในฉากขึ้นออฟไลน์หลังราว 30 นาที = โปรแกรมหยุดเองตามที่ออกแบบ กดปุ่ม <b>RESET</b> บนบอร์ด (หรือ <b>Program to Device</b> อีกครั้ง)</div></div>

---


## กิจกรรม 1 บอร์ดจริง: reTerminal ของฉันขยับชิ้นใน Scene

<p style="font-size:.64em;margin:.1em 0"><b>ก่อนเริ่ม</b> ทำขั้นแชร์ (บอร์ดจริง Eva Kit ขั้น 1–9) แล้ว reTerminal ต่อ Wi-Fi วงเดียวกัน ถ้าจับคู่ IDE กับ reTerminal แล้ว (คาบ 6) ข้ามขั้น 7–13 ถ้าขั้น 6 ขึ้นกล่อง <b>แทนที่โค้ดในตัวแก้ไข?</b> กดปุ่มม่วง</p>

<div class="play sgl"><ol class="steps" style="counter-reset:st 0">
<li><span>ใน <b>BENTO IDE</b> หน้า <b>Welcome</b> กดการ์ด <b>BENTO RPi (reTerminal)</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>✕</b> ปิดหน้าต่าง</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ช่องค้น พิมพ์ <a href="https://ide.bentoedge.com/?example=esi-reterminal-board-to-scene" target="_blank"><code>esi-reterminal-board-to-scene</code></a></span></li>
<li><span>ใน <b>BENTO IDE</b> กดการ์ดตัวอย่าง</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Open in Python</b></span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r5-rtr-01.webp" alt="เลข 1 การ์ด BENTO RPi"><figcaption>เลข 1: การ์ด BENTO RPi</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-rtr-02.webp" alt="เลข 2 ปุ่มปิดหน้าต่าง"><figcaption>เลข 2: ปุ่มปิดหน้าต่าง</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-rtr-03.webp" alt="เลข 3 ปุ่ม Examples"><figcaption>เลข 3: ปุ่ม Examples</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-rtr-04.webp" alt="เลข 4 ช่องค้นตัวอย่าง"><figcaption>เลข 4: ช่องค้นตัวอย่าง</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-rtr-05.webp" alt="เลข 5 การ์ดตัวอย่าง"><figcaption>เลข 5: การ์ดตัวอย่าง</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-rtr-06.webp" alt="เลข 6 ปุ่ม Open in Python"><figcaption>เลข 6: ปุ่ม Open in Python</figcaption></figure>
</div>

---

## กิจกรรม 1 บอร์ดจริง: reTerminal ของฉันขยับชิ้นใน Scene (ต่อ)

<div class="play sgl"><ol class="steps" style="counter-reset:st 6">
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b></span></li>
<li><span>ที่จอ <b>reTerminal</b> เปิด <b>Settings</b> › <b>BENTO IDE</b></span></li>
<li><span>ที่จอ <b>reTerminal</b> พิมพ์ PIN จากการ์ดใน IDE ลงช่อง <b>PIN from BENTO IDE</b></span></li>
<li><span>ที่จอ <b>reTerminal</b> ช่อง <b>Enter your BENTO PIN</b> พิมพ์ BENTO PIN ของเครื่อง (โค้ชบอก)</span></li>
<li><span>ที่จอ <b>reTerminal</b> แตะ <b>OK</b></span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r5-rtr-07.webp" alt="เลข 7 ปุ่ม Program to Device"><figcaption>เลข 7: ปุ่ม Program to Device</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-rtr-08.webp" alt="เลข 8 เมนู BENTO IDE บน reTerminal"><figcaption>เลข 8: เมนู BENTO IDE บน reTerminal</figcaption></figure>
<figure><img src="img/steps/s11/s11-r6-rtr-pin-card.webp" alt="จุด A การ์ด PIN ใน IDE (ปิดทึบ)"><figcaption>A: การ์ด PIN ใน IDE (ปิดทึบ)</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-rtr-09b.webp" alt="เลข 9 ช่อง PIN บน reTerminal"><figcaption>เลข 9: ช่อง PIN บน reTerminal</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-rtr-10.webp" alt="เลข 10 ช่อง BENTO PIN"><figcaption>เลข 10: ช่อง BENTO PIN</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-rtr-11.webp" alt="เลข 11 ปุ่ม OK"><figcaption>เลข 11: ปุ่ม OK</figcaption></figure>
</div>

---

## กิจกรรม 1 บอร์ดจริง: reTerminal ของฉันขยับชิ้นใน Scene (ต่อ 2)

<div class="play sgl"><ol class="steps" style="counter-reset:st 11">
<li><span>ใน <b>BENTO IDE</b> การ์ด <b>Is this your board?</b> กด <b>Yes</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b></span></li>
<li><span>ใน <b>Scene</b> ใต้แถบบน กดป้าย <b>แชร์แล้ว · เฉพาะที่จับคู่</b></span></li>
<li><span>ใน <b>Scene</b> กด <b>จับคู่บอร์ด</b></span></li>
<li><span>ใน <b>Scene</b> ช่อง <b>ชื่อบอร์ด</b> พิมพ์ <code>bento-rt-board</code></span></li>
<li><span>ใน <b>Scene</b> ช่อง <b>บทบาท</b> เลือก <b>ผู้ควบคุม (สั่งงานได้)</b></span></li>
<li><span>ใน <b>Scene</b> ถ้าช่อง <code>esi/eva1/state</code> ติ๊กอยู่ (เช่นในภาพ) กดช่องนั้นเอาติ๊กออก</span></li>
<li><span>ใน <b>Scene</b> ติ๊ก <code>esi/rt1/state</code> ให้เหลือติ๊กช่องเดียว</span></li>
<li><span>ใน <b>Scene</b> กด <b>สร้างรหัส</b></span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r5-rtr-12.webp" alt="เลข 12 ปุ่ม Yes"><figcaption>เลข 12: ปุ่ม Yes</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-rtr-13.webp" alt="เลข 13 ปุ่ม OK"><figcaption>เลข 13: ปุ่ม OK</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-rtr-14.webp" alt="เลข 14 ป้าย แชร์แล้ว"><figcaption>เลข 14: ป้าย แชร์แล้ว</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-rtr-15.webp" alt="เลข 15 ปุ่ม จับคู่บอร์ด"><figcaption>เลข 15: ปุ่ม จับคู่บอร์ด</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-rtr-16a.webp" alt="เลข 16 เลข 17 ชื่อกับบทบาท (ภาพของ Eva Kit)"><figcaption>เลข 16 เลข 17: ชื่อกับบทบาท (ภาพของ Eva Kit)</figcaption></figure>
<figure><img src="img/steps/s11/s11-r7-rtr-18b.webp" alt="เลข 18 เลข 19 เลข 20 เอาติ๊ก esi/eva1/state ออก ติ๊ก esi/rt1/state แล้วกดสร้างรหัส"><figcaption>เลข 18 เลข 19 เลข 20: เอาติ๊ก esi/eva1/state ออก ติ๊ก esi/rt1/state แล้วกดสร้างรหัส</figcaption></figure>
</div>

---

## กิจกรรม 1 บอร์ดจริง: reTerminal ของฉันขยับชิ้นใน Scene (ต่อ 3)

<p style="font-size:.64em;margin:.1em 0">reTerminal ที่มีโปรแกรมรันอยู่ พิมพ์ <code>mqtt.pair</code> ใน TERMINAL แล้วไม่เกิดอะไร จึงส่งเป็นโปรแกรม 2 บรรทัด (รหัสใช้ได้ 10 นาที)</p>

<div class="play sgl"><ol class="steps" style="counter-reset:st 20">
<li><span>ใน <b>BENTO IDE</b> คลิกในช่องโค้ด</span></li>
<li><span>ใน <b>BENTO IDE</b> กด Cmd+A (Windows: Ctrl+A) เลือกโค้ดทั้งหมด</span></li>
<li><span>ใน <b>Scene</b> แผ่นรหัส กดปุ่ม <b>คัดลอกบรรทัด</b> (ได้ 2 บรรทัด) แล้ววางใน <b>BENTO IDE</b></span></li>
<li><span>ใน <b>BENTO IDE</b> บรรทัด 2 เติม <code>print(</code> หน้า <code>mqtt.pair</code> และ <code>)</code> ท้ายบรรทัด</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b></span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r7-rtr-21.webp" alt="เลข 21 ช่องโค้ด"><figcaption>เลข 21: ช่องโค้ด</figcaption></figure>
<figure><img src="img/steps/s11/s11-r7-rtr-22.webp" alt="เลข 22 โค้ดถูกเลือกทั้งหมด"><figcaption>เลข 22: โค้ดถูกเลือกทั้งหมด</figcaption></figure>
<figure><img src="img/steps/s11/s11-r7-rtr-23.webp" alt="เลข 23 บรรทัด 1"><figcaption>เลข 23: บรรทัด 1</figcaption></figure>
<figure><img src="img/steps/s11/s11-r7-rtr-24.webp" alt="เลข 24 2 บรรทัด ก่อนเติมรหัสกับ IP"><figcaption>เลข 24: 2 บรรทัด ก่อนเติมรหัสกับ IP</figcaption></figure>
<figure><img src="img/steps/s11/s11-r7-rtr-25.webp" alt="เลข 25 ปุ่ม Program to Device"><figcaption>เลข 25: ปุ่ม Program to Device</figcaption></figure>
<figure><img src="img/steps/s11/s11-r7-rtr-26.webp" alt="เลข 26 ปุ่ม OK"><figcaption>เลข 26: ปุ่ม OK</figcaption></figure>
</div>

---

## กิจกรรม 1 บอร์ดจริง: reTerminal ของฉันขยับชิ้นใน Scene (ต่อ 4)

<div class="play sgl"><ol class="steps" style="counter-reset:st 26">
<li><span>ใน <b>Scene</b> การ์ด <b>บอร์ดขอเข้าร่วม</b> กด <b>รับบอร์ดนี้</b></span></li>
<li><span>ใน <b>Scene</b> แผ่นรหัส กด <b>เสร็จ</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ช่องค้น พิมพ์ <a href="https://ide.bentoedge.com/?example=esi-reterminal-board-to-scene" target="_blank"><code>esi-reterminal-board-to-scene</code></a></span></li>
<li><span>ใน <b>BENTO IDE</b> กดการ์ดตัวอย่าง</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Open in Python</b></span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r7-rtr-27.webp" alt="เลข 27 ปุ่ม รับบอร์ดนี้ (ภาพของ Eva Kit)"><figcaption>เลข 27: ปุ่ม รับบอร์ดนี้ (ภาพของ Eva Kit)</figcaption></figure>
<figure><img src="img/steps/s11/s11-r7-rtr-28.webp" alt="เลข 28 ปุ่ม เสร็จ (ภาพของ Eva Kit)"><figcaption>เลข 28: ปุ่ม เสร็จ (ภาพของ Eva Kit)</figcaption></figure>
<figure><img src="img/steps/s11/s11-r7-rtr-29.webp" alt="เลข 29 ปุ่ม Examples"><figcaption>เลข 29: ปุ่ม Examples</figcaption></figure>
<figure><img src="img/steps/s11/s11-r7-rtr-30.webp" alt="เลข 30 ช่องค้นตัวอย่าง"><figcaption>เลข 30: ช่องค้นตัวอย่าง</figcaption></figure>
<figure><img src="img/steps/s11/s11-r7-rtr-31.webp" alt="เลข 31 การ์ดตัวอย่าง"><figcaption>เลข 31: การ์ดตัวอย่าง</figcaption></figure>
<figure><img src="img/steps/s11/s11-r7-rtr-32.webp" alt="เลข 32 ปุ่ม Open in Python"><figcaption>เลข 32: ปุ่ม Open in Python</figcaption></figure>
</div>

---

## กิจกรรม 1 บอร์ดจริง: reTerminal ของฉันขยับชิ้นใน Scene (ต่อ 5)

<div class="play sgl"><ol class="steps" style="counter-reset:st 32">
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>แทนที่โค้ดในตัวแก้ไข?</b> กดปุ่มม่วง <b>เปิด …</b></span></li>
<li><span>ใน <b>Scene</b> แผง <b>ต่อบอร์ด</b> กดไอคอน <b>คัดลอก</b> ของกล่อง 5 บรรทัด</span></li>
<li><span>ใน <b>BENTO IDE</b> ลากเลือกบรรทัด 1–6 (<code>SCENE_IP = ""</code> ถึง <code>PREFIX = "esi/"</code>)</span></li>
<li><span>ใน <b>BENTO IDE</b> Cmd+V (Windows: Ctrl+V) วาง 5 บรรทัดจากขั้น 34 ทับ เช็ก: บรรทัด 1 ขึ้นต้น <code>BROKER =</code> และมี <code>PREFIX</code> บรรทัดเดียว</span></li>
<li><span>ใน <b>BENTO IDE</b> บนซ้าย กด <b>Program to Device</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b></span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r7-rtr-33.webp" alt="เลข 33 กล่องแทนที่โค้ด ปุ่มม่วง"><figcaption>เลข 33: กล่องแทนที่โค้ด ปุ่มม่วง</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-rtr-34.webp" alt="เลข 34 ไอคอนคัดลอก"><figcaption>เลข 34: ไอคอนคัดลอก</figcaption></figure>
<figure><img src="img/steps/s11/s11-r7-rtr-35.webp" alt="เลข 35 บรรทัด 1–6 ที่เลือก"><figcaption>เลข 35: บรรทัด 1–6 ที่เลือก</figcaption></figure>
<figure><img src="img/steps/s11/s11-r7-rtr-36.webp" alt="เลข 36 5 บรรทัดที่วางแล้ว"><figcaption>เลข 36: 5 บรรทัดที่วางแล้ว</figcaption></figure>
<figure><img src="img/steps/s11/s11-r7-rtr-37.webp" alt="เลข 37 ปุ่ม Program to Device"><figcaption>เลข 37: ปุ่ม Program to Device</figcaption></figure>
<figure><img src="img/steps/s11/s11-r7-rtr-38.webp" alt="เลข 38 ปุ่ม OK"><figcaption>เลข 38: ปุ่ม OK</figcaption></figure>
</div>

---

## กิจกรรม 1 บอร์ดจริง: reTerminal ของฉันขยับชิ้นใน Scene (ต่อ 6)

<div class="sg c4"><figure><img src="img/steps/s11/s11-r2-unit-linked.webp" alt="จอ reTerminal ขึ้น linked และ USR LED off ก่อนกด F1"><figcaption>จอ reTerminal: <b>linked</b></figcaption></figure><figure><img src="img/steps/s11/s11-r2-piece-before.webp" alt="ชิ้น reTerminal ใน Scene ไฟ USR 0 ปุ่ม F1 0"><figcaption>ชิ้นใน Scene ก่อนกด</figcaption></figure><figure><img src="img/steps/s11/s11-r2-unit-f1.webp" alt="จอ reTerminal ขณะกด F1 ช่อง F1 สีเขียว USR LED on"><figcaption>กด F1 ค้าง: <b>USR LED: on</b></figcaption></figure><figure><img src="img/steps/s11/s11-r2-piece-f1.webp" alt="ชิ้น reTerminal ใน Scene ไฟ USR 1 ปุ่ม F1 1"><figcaption>ชิ้น: <b>ปุ่ม F1 1</b> <b>ไฟ USR 1</b></figcaption></figure></div>

<div class="see"><b>ควรเห็น</b> จอ reTerminal ขึ้น <b>linked</b> และชิ้นใน Scene ขึ้น <b>รอบสแกน (ms)</b> กดปุ่ม <b>F1</b> ของ reTerminal ค้าง: จอขึ้น <b>USR LED: on</b> และชิ้นขึ้น <b>ปุ่ม F1 1</b> <b>ไฟ USR 1</b></div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> จอไม่ขึ้น linked: เรียกโค้ช บอร์ดมีปัญหา: ใช้ทาง Emulator ของกิจกรรม 1 (4/5)</div>
<div class="play" style="display:block"><div class="ifnot" style="font-size:.6em"><b>ถ้าเห็นแบบนี้:</b> ชิ้นในฉากขึ้นออฟไลน์หลังราว 30 นาที = โปรแกรมหยุดเองตามที่ออกแบบ กด <b>Program to Device</b> อีกครั้ง</div></div>

---


## กิจกรรม 1 (5/5) ทำเอง: วางชิ้น Eva Kit ในหน้างานของทีม แล้วบันทึก

<p style="font-size:.64em;margin:.1em 0"><b>เป้า</b> หน้างานของทีม (คาบ 10) มีชิ้น Eva Kit ชื่อ <code>eva-07</code> บันทึกแล้วเปิดกลับมายังอยู่ ชิ้นที่วางเองยังไม่ผูกกับหัวข้อ ค่าจึงไม่ขึ้น</p>

<div class="play sgl"><ol class="steps" style="counter-reset:st 0">
<li><span>ใน <b>Scene</b> แถบบน กด <b>ไฟล์</b></span></li>
<li><span>ใน <b>Scene</b> เมนูนั้น เลือก <b>เปิดล่าสุด</b></span></li>
<li><span>ใน <b>Scene</b> หน้าต่าง <b>เปิดล่าสุด</b> เลือกหน้างานของทีม (ยังไม่มี ใช้ <b>ถังน้ำของฉัน</b>)</span></li>
<li><span>ใน <b>Scene</b> แถบบน กด <b>สร้าง</b></span></li>
<li><span>ใน <b>Scene</b> ช่องค้นด้านล่าง พิมพ์ <code>Evaluation</code></span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r8-team-01.webp" alt="เลข 1 ปุ่ม ไฟล์"><figcaption>เลข 1: ปุ่ม ไฟล์</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-team-02.webp" alt="เลข 2 เปิดล่าสุด"><figcaption>เลข 2: เปิดล่าสุด</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-team-03.webp" alt="เลข 3 หน้างานของทีม"><figcaption>เลข 3: หน้างานของทีม</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-team-04.webp" alt="เลข 4 ปุ่ม สร้าง"><figcaption>เลข 4: ปุ่ม สร้าง</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-team-05.webp" alt="เลข 5 ช่องค้น"><figcaption>เลข 5: ช่องค้น</figcaption></figure>
</div>

---

## กิจกรรม 1 (5/5) ทำเอง: วางชิ้น Eva Kit ในหน้างานของทีม แล้วบันทึก (ต่อ)

<div class="play sgl"><ol class="steps" style="counter-reset:st 5">
<li><span>ใน <b>Scene</b> ถ้าขึ้น <b>ไม่พบ</b> กด <b>ดูทุกอุตสาหกรรม</b></span></li>
<li><span>ใน <b>Scene</b> กดการ์ด <b>บอร์ด PSoC Edge Evaluation Kit</b></span></li>
<li><span>ใน <b>Scene</b> เลื่อนเมาส์ไปจุดที่ Eva Kit แทน แล้วคลิกวาง</span></li>
<li><span>ใน <b>Scene</b> แผงขวา ช่อง <b>ชื่อไทย</b> พิมพ์ <code>eva-07</code></span></li>
<li><span>ใน <b>Scene</b> แถบบน (ยังอยู่ในโหมดสร้าง) กดไอคอน <b>บันทึก</b></span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r8-team-06.webp" alt="เลข 6 ดูทุกอุตสาหกรรม"><figcaption>เลข 6: ดูทุกอุตสาหกรรม</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-team-07.webp" alt="เลข 7 การ์ด Eva Kit"><figcaption>เลข 7: การ์ด Eva Kit</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-team-08.webp" alt="เลข 8 จุดวางชิ้น"><figcaption>เลข 8: จุดวางชิ้น</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-team-09.webp" alt="เลข 9 ช่อง ชื่อไทย"><figcaption>เลข 9: ช่อง ชื่อไทย</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-team-10.webp" alt="เลข 10 ไอคอนบันทึก"><figcaption>เลข 10: ไอคอนบันทึก</figcaption></figure>
</div>

---

## กิจกรรม 1 (5/5) ทำเอง: วางชิ้น Eva Kit ในหน้างานของทีม แล้วบันทึก (ต่อ 2)

<div class="play sgl"><ol class="steps" style="counter-reset:st 10">
<li><span>ใน <b>Scene</b> ถ้าขึ้น <b>ยังไม่ได้ตั้งโฟลเดอร์</b> กด <b>เลือกโฟลเดอร์สำหรับสำเนา</b> (ไม่ขึ้น ข้ามไปข้อ 15)</span></li>
<li><span>ใน <b>Scene</b> หน้าต่างเลือกโฟลเดอร์ คลิกโฟลเดอร์ของทีม</span></li>
<li><span>ใน <b>Scene</b> หน้าต่างเลือกโฟลเดอร์ กด <b>Open</b></span></li>
<li><span>ใน <b>Scene</b> ช่องตั้งชื่อสำเนา กด <b>บันทึกเป็นสำเนา</b></span></li>
<li><span>ใน <b>Scene</b> แถบบน กด <b>ออกจากโหมดสร้าง</b></span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r8-team-11.webp" alt="เลข 11 ปุ่ม เลือกโฟลเดอร์สำหรับสำเนา"><figcaption>เลข 11: ปุ่ม เลือกโฟลเดอร์สำหรับสำเนา</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-team-12.webp" alt="เลข 12 โฟลเดอร์ของทีม"><figcaption>เลข 12: โฟลเดอร์ของทีม</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-team-13.webp" alt="เลข 13 ปุ่ม Open"><figcaption>เลข 13: ปุ่ม Open</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-team-14.webp" alt="เลข 14 ปุ่ม บันทึกเป็นสำเนา"><figcaption>เลข 14: ปุ่ม บันทึกเป็นสำเนา</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-team-15.webp" alt="เลข 15 ออกจากโหมดสร้าง"><figcaption>เลข 15: ออกจากโหมดสร้าง</figcaption></figure>
</div>

---

## กิจกรรม 1 (5/5) ทำเอง: วางชิ้น Eva Kit ในหน้างานของทีม แล้วบันทึก (ต่อ 3)

<div class="play sgl"><ol class="steps" style="counter-reset:st 15">
<li><span>ใน <b>Scene</b> แถบบน กด <b>เปลี่ยนระบบ</b></span></li>
<li><span>ใน <b>Scene</b> รายการ เลือกระบบอื่นที่ไม่ใช่ระบบที่เปิดอยู่ (ออกจากงานของทีมก่อนลองเปิดกลับ ถ้าทำข้อ 11–14 รายการมีเฉพาะระบบในโฟลเดอร์ของทีม เช่น <b>ถังน้ำเล็ก (สำเนา)</b> ถ้าไม่ได้ทำ ใช้ <b>ฟาร์มผัก</b>)</span></li>
<li><span>ใน <b>Scene</b> แถบบน กด <b>ไฟล์</b></span></li>
<li><span>ใน <b>Scene</b> เมนูนั้น เลือก <b>เปิดล่าสุด</b></span></li>
<li><span>ใน <b>Scene</b> หน้าต่าง <b>เปิดล่าสุด</b> เลือกโปรเจกต์ของทีม</span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r8-team-16.webp" alt="เลข 16 ปุ่ม เปลี่ยนระบบ"><figcaption>เลข 16: ปุ่ม เปลี่ยนระบบ</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-team-17f.webp" alt="เลข 17 ระบบอื่นในโฟลเดอร์ของทีม (ทำข้อ 11–14 แล้ว)"><figcaption>เลข 17: ระบบอื่นในโฟลเดอร์ของทีม (ทำข้อ 11–14 แล้ว)</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-team-18.webp" alt="เลข 18 ปุ่ม ไฟล์"><figcaption>เลข 18: ปุ่ม ไฟล์</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-team-19.webp" alt="เลข 19 เปิดล่าสุด"><figcaption>เลข 19: เปิดล่าสุด</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-team-20.webp" alt="เลข 20 โปรเจกต์ของทีม"><figcaption>เลข 20: โปรเจกต์ของทีม</figcaption></figure>
</div>

---

## กิจกรรม 1 (5/5) ทำเอง: วางชิ้น Eva Kit ในหน้างานของทีม แล้วบันทึก (ต่อ 4)

<div class="shot"><img src="img/steps/s11/s11-r4-team-piece.webp" alt="Scene มีชิ้นบอร์ด Eva Kit ชื่อ eva-07" style="max-height:300px"></div>
<div class="credit">ภาพจาก BENTO Scene: ชิ้นที่วางและตั้งชื่อ <b>eva-07</b> (ผังในภาพคือถังน้ำ)</div>

<div class="see"><b>ควรเห็น</b> หลังเปิดกลับ ชิ้นยังอยู่ และคำนำหน้าหัวข้อยังเป็นค่าเดิม <b>ผ่านเมื่อ</b> ชี้ชิ้นของตัวเองแล้วบอกได้ว่าแทนอะไรในหน้างานจริง</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> เปิดกลับแล้วชิ้นหาย แปลว่ายังไม่ได้บันทึก ทำข้อ 10–14 ใหม่ ถ้าทำข้อ 11–14 สำเนาจะไม่อยู่ใน <b>เปิดล่าสุด</b> เปิดกลับจาก <b>เปลี่ยนระบบ</b> ที่ชื่อลงท้าย (สำเนา) ถ้ารายการมีระบบเดียว (ของเราเอง) ข้ามข้อ 16–20 ไฟล์ <code>esi-board-live.bentoscene</code> ใช้ถึงกิจกรรม 1 เท่านั้น กิจกรรม 2 ถึงงานรวมทำบนโปรเจกต์ทีม ต้องจับคู่ใหม่และวาง 5 บรรทัดของโปรเจกต์นี้</div>

---

<!-- _class: sec -->
<!-- dense-ok: ตารางเดียว 4 แถว ปูพื้นก่อนกิจกรรม -->

<div class="when">0:45 – 1:05 ปูพื้นก่อนกิจกรรม 2–4</div>

# ปูพื้นก่อนกิจกรรม 2–4: กติกาของหน้างาน

<div class="anim-in">
<table class="prep" style="width:100%;table-layout:fixed;border-collapse:collapse;font-size:.62em;line-height:1.3;color:#fff">
<thead><tr><th style="width:17%">ภาพ</th><th style="width:27%">โค้ชทำ (1 นาที)</th><th style="width:29%">ผู้เรียนลอง (3 นาที)</th><th style="width:27%">ได้อะไร</th></tr></thead>
<tbody>
<tr><td><b>1 client id ห้ามซ้ำ</b></td><td>ชี้บรรทัด <code>CLIENT</code> ใน <code>s11_eva_field_node.py</code> ถามห้องว่าสองบอร์ดใช้ id เดียวกันจะเกิดอะไร</td><td>เปิด <code>aiot-s10-07-disconnect-frees-id</code> รันใน Emulator อ่านห้าบรรทัดบนจอ ดูว่าชื่อว่างเมื่อไร</td><td>ตั้ง client id ไม่ให้ซ้ำ และบอกลาก่อนออก จึงต่อกลับด้วยชื่อเดิมได้</td></tr>
<tr><td><b>2 สิทธิ์ตอนจับคู่ Modbus subscribe</b></td><td>ชี้ฟอร์ม <b>จับคู่บอร์ด</b> ถามห้องว่า reTerminal กับ Eva Kit ส่งได้ที่หัวข้อไหนบ้าง</td><td>ดูภาพฟอร์ม แล้วตอบว่าผู้ควบคุมต้องติ๊กหัวข้อไหน และทำไม Eva Kit อ่าน PLC ไม่ได้</td><td>ตั้งสิทธิ์ให้พอดี ไม่ถูก Scene ตัดการเชื่อมต่อทันที</td></tr>
<tr><td><b>3 สัญญาหัวข้อ v0</b></td><td>ไล่ข้อความบนผังต้นแบบ v0 หนึ่งรอบ จาก Eva ถึง reTerminal แล้วกลับ</td><td>ชี้ว่าทำไม reTerminal ฟัง Eva ตรง ๆ ไม่ได้ ต้องมีแอปส่งต่อ</td><td>รู้ว่าทุกข้อความผ่านหัวข้อไหน</td></tr>
<tr><td><b>4 หัวใจของโค้ด</b></td><td>รัน <code>s11_eva_field_node.py</code> บน Eva Kit คู่ reTerminal หมุนลูกบิดให้เตือน กด F1 รับทราบ ชี้ข้อความวิ่งในแผงข้อความ</td><td>อ่านโค้ด subscribe แล้วตอบว่าทำไมใช้หัวข้อเต็ม ไม่ใช้ wildcard</td><td>เขียนโค้ดรับคำสั่งโดยไม่หลงฟังข้อความที่ตัวเองส่ง</td></tr>
</tbody></table>
<p style="font-size:.74em;margin-top:.4em">รวมราว 16 นาที วิดีโอ MQTT 3 เรื่อง ดูเป็นการบ้าน</p>
</div>

<div class="budget"><span>ชื่อบอร์ด <b>eva-&lt;เลขโต๊ะ&gt;</b> และ <b>ret-&lt;เลขโต๊ะ&gt;</b></span><span>ใบงาน <b>sessions/s11-scene-integration/</b></span><span>บอร์ดมีปัญหา: <b>Run on Emulator</b></span><span>ขั้น reTerminal: <b>โค้ชสาธิต</b></span><span>ติดขัด: ใบงานข้อ 8</span></div>

<div style="display:flex;gap:1em;align-items:center;font-size:inherit">
<div>
<div class="shot"><img src="img/steps/s11/s11-r5-crop2-client-id.webp" alt="จอ aiot-s10-07 ห้าขั้น จุด A ที่ขั้น 4 ต่อกลับด้วยชื่อเดิม" style="max-height:100px"></div>
<div class="credit">ภาพจาก BENTO Emulator ตัวอย่าง aiot-s10-07 (ในตัวอย่างนั้นชื่อมาจาก CLIENT_ID)</div>
</div>
<div class="dots">

A `CLIENT_ID = USERNAME + "-board"` → ขั้น 4 ต่อกลับด้วยชื่อเดิมนี้ (ภาพ A)

</div>
</div>


---


## ลองเล่น: ชื่อเดิมกลับมาใช้ได้เมื่อบอกลาก่อนออก

<div class="play sgl"><ol class="steps" style="counter-reset:st 0">
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Welcome</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กดการ์ด <b>PSoC Edge Eval Kit</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>✕</b> ปิดหน้าต่าง</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ช่องค้น พิมพ์ <a href="https://ide.bentoedge.com/?example=aiot-s10-07-disconnect-frees-id" target="_blank"><code>aiot-s10-07-disconnect-frees-id</code></a></span></li>
<li><span>ใน <b>BENTO IDE</b> กดการ์ดตัวอย่าง</span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r5-st-eva-01.webp" alt="เลข 1 ปุ่ม Welcome"><figcaption>เลข 1: ปุ่ม Welcome</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-eva-02.webp" alt="เลข 2 การ์ด PSoC Edge Eval Kit"><figcaption>เลข 2: การ์ด PSoC Edge Eval Kit</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-eva-03.webp" alt="เลข 3 ปุ่มปิดหน้าต่าง"><figcaption>เลข 3: ปุ่มปิดหน้าต่าง</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-eva-04.webp" alt="เลข 4 ปุ่ม Examples"><figcaption>เลข 4: ปุ่ม Examples</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-p-s10-05.webp" alt="เลข 5 ช่องค้น"><figcaption>เลข 5: ช่องค้น</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-p-s10-06.webp" alt="เลข 6 การ์ดตัวอย่าง"><figcaption>เลข 6: การ์ดตัวอย่าง</figcaption></figure>
</div>

---

## ลองเล่น: ชื่อเดิมกลับมาใช้ได้เมื่อบอกลาก่อนออก (ต่อ)

<div class="play sgl"><ol class="steps" style="counter-reset:st 6">
<li><span>ใน <b>BENTO IDE</b> กด <b>Open in Python</b></span></li>
<li><span>ใน <b>BENTO IDE</b> บรรทัด 21 พิมพ์ชื่อผู้ใช้ห้องเรียน (จากหน้าบัญชีห้องเรียน) แทนค่าใน <code>USERNAME</code></span></li>
<li><span>ใน <b>BENTO IDE</b> บรรทัด 22 พิมพ์รหัสจากบัตรใน <code>PASSWORD</code> (หลังรันคืนข้อความเดิมก่อนบันทึก)</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> (บอร์ดมีปัญหา: <b>Run on Emulator</b>)</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b></span></li>
<li><span>ที่จอ <b>Eva Kit</b> อ่านห้าบรรทัด: ต่อ ส่ง ตัด ต่อกลับชื่อเดิม ส่งหลังตัด</span></li>
<li><span>ที่จอ <b>Eva Kit</b> อ่านกล่องล่าง ชื่อว่างเมื่อไร</span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r5-st-s10-07.webp" alt="เลข 7 ปุ่ม Open in Python"><figcaption>เลข 7: ปุ่ม Open in Python</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-s10-08.webp" alt="เลข 8 เลข 9 บรรทัด USERNAME และ PASSWORD"><figcaption>เลข 8 เลข 9: บรรทัด USERNAME และ PASSWORD</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-s10-10.webp" alt="เลข 10 ปุ่ม Program to Device"><figcaption>เลข 10: ปุ่ม Program to Device</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-p-s10-11.webp" alt="เลข 11 ปุ่ม Replace"><figcaption>เลข 11: ปุ่ม Replace</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-p-s10-12.webp" alt="เลข 12 ปุ่ม OK"><figcaption>เลข 12: ปุ่ม OK</figcaption></figure>
<figure><img src="img/steps/s11/s11-r7-st-s10-13.webp" alt="เลข 13 เลข 14 ห้าบรรทัดและกล่องล่าง"><figcaption>เลข 13 เลข 14: ห้าบรรทัดและกล่องล่าง</figcaption></figure>
</div>

---

## ลองเล่น: ชื่อเดิมกลับมาใช้ได้เมื่อบอกลาก่อนออก (ต่อ)

<div class="play">
<div>
<div class="shot"><img src="img/steps/s11/s11-r5-crop2-disconnect-dots.webp" alt="จอ aiot-s10-07 ออกกลางคันแล้วกลับมาใหม่ ห้าขั้น จุด A กล่องชื่อของคุณตามด้วย -board ว่างทันทีหลังบอกลา จุด B ขั้น 3 disconnect()" style="max-height:220px"></div>
<div class="credit">ภาพจาก BENTO Emulator <a href="https://ide.bentoedge.com/?example=aiot-s10-07-disconnect-frees-id" target="_blank">aiot-s10-07-disconnect-frees-id</a> (บรรทัดใน dots มาจากตัวอย่างนี้ ไม่ใช่ CLIENT ของโค้ดข้างล่าง) หลังใส่บัญชีห้องเรียนที่บรรทัด 21–22 ถ้าไม่ใส่ จะหยุดที่ขั้น 1 "ต่อ broker ไม่ได้" ภาพนี้ถ่ายกับ broker แทน ใช้ชื่อ &lt;คุณ&gt;</div>

```python
DEVICE = "eva-07"                     # เลขโต๊ะ ไม่ใช้ชื่อจริงหรือรหัสประจำตัว
CLIENT = PREFIX[:-1] + "-" + DEVICE   # ใช้ตอนยังไม่จับคู่เท่านั้น: "elder-eva-07"
link_id = None if mqtt.paired() else CLIENT   # จับคู่แล้ว None = ใช้ชื่อที่จับคู่ "eva-07"
```

</div>
<div>
</div>
</div>

<div class="dots">

A `CLIENT_ID = USERNAME + "-board"` → กล่องล่าง ชื่อของคุณ-board ว่างทันทีหลังบอกลา (ภาพ A)
B `result = mqtt.disconnect()` → ขั้น 3 คืน None is_connected False (ภาพ B) ค่าที่คืนห้ามใช้ใน if

</div>


---

## ลองเล่น: ชื่อเดิมกลับมาใช้ได้เมื่อบอกลาก่อนออก (ต่อ)

<div class="play" style="display:block">
<div class="see"><b>ควรเห็น</b> ใส่บัญชีแล้ว: ห้าขั้นเป็นสีเขียว และ "ชื่อ … ว่างทันทีหลังบอกลา" (<code>disconnect()</code>) แล้วต่อกลับด้วยชื่อเดิมได้ ยังไม่ใส่บัญชี: ขั้น 1 ขึ้น "ต่อ broker ไม่ได้" แล้วหยุด (ปกติ ยังไม่ใช่โค้ดพัง)</div>
<p style="font-size:.7em;margin:.3em 0"><b>กติกาข้อ 4</b> client id ไม่เกิน 23 ไบต์ ใช้ได้ A-Z a-z 0-9 <code>_</code> <code>-</code> จับคู่แล้ว <b>client id ต้องเท่ากับชื่อที่จับคู่</b> ไม่อย่างนั้น Scene ไม่ให้เข้า สองตัวใช้ id เดียวกัน ตัวเก่าถูกเตะออก <b>ผลัดกันหลุดทั้งคาบ</b></p>
</div>

<div class="shot"><img src="img/steps/s11/s11-crop2-disconnect-lower.webp" alt="ขั้น 4 และ 5 กับกล่อง ชื่อว่างทันทีหลังบอกลา ของจอ aiot-s10-07" style="max-height:110px"></div>
<div class="credit">ภาพจาก BENTO Emulator ขยายครึ่งล่างของจอ</div>


---

## สิทธิ์ตอนจับคู่ Modbus และ subscribe (ข้อ 5–7)

<div class="cols">
<div class="c55">
<div class="shot"><img src="img/steps/s11/s11-r5-crop2-pair-roles.webp" alt="ฟอร์มจับคู่บอร์ด จุด A บทบาท ผู้ควบคุม จุด B หัวข้อ weather/gateway/status ที่ติ๊กไว้" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO Scene (ขยายจากฟอร์ม จับคู่บอร์ด) หัวข้อในภาพเป็นของระบบสภาพอากาศ</div>
<div class="think"><b>ทายก่อน:</b> reTerminal ส่ง <code>elder/dev/eva-07/cmd</code> ซึ่งเป็นพื้นที่ของ Eva Kit จะเกิดอะไร? <span style="color:#78909c">(ตอบ: ถูกตัดการเชื่อมต่อทันที)</span></div>
</div>
<div style="font-size:.86em">
<p><span class="dev ret">reTerminal</span> <b>ผู้ควบคุม</b> ติ๊ก <code>&lt;PREFIX&gt;gateway/status</code> และคำสั่งของชุด สั่ง Eva ที่ <code>dev/ret-07/out/cmd</code></p>
<p><span class="dev eva">Eva Kit</span> <b>เซนเซอร์</b> ไม่ต้องติ๊ก ส่งใน <code>dev/eva-07/</code></p>
<p><b>ข้อ 6</b> ส่งหรือฟังนอกสิทธิ์ Scene <b>ตัดการเชื่อมต่อ</b> ทันที ฟังพื้นที่ของบอร์ดอื่นไม่ได้ จึงมี <span class="dev app">App</span> ส่งต่อ</p>

```python
# Eva Kit: ไม่มี Modbus อ่าน PLC ไม่ได้ (ไม่ใช้ PLC_PORT)
# reTerminal (ตัวอย่างระดับกลาง)
# hmi-machine-control-scene-mid
T_CMD = PREFIX + "gateway/status"   # B ติ๊กหัวข้อนี้
PL["c"] = modbus.TCP(PLC_HOST, port=PLC_PORT,
                     unit=PLC_UNIT, timeout=1.0)
# s11_reterminal_eva_link.py
mqtt.subscribe(T_EVA)       # หัวข้อเต็ม ไม่ใช้ elder/#
listen()                    # อ่านก่อน subscribe ถัดไป
mqtt.subscribe(T_EVA_ACK)
mqtt.publish(T_EVA_CMD, json.dumps(cmd))   # A ส่งคำสั่งได้
```

<p><b>ข้อ 5</b> พอร์ต Modbus ตาม <code>PLC_PORT</code> ในกล่อง 5 บรรทัด ชุดที่ไม่มี PLC ได้ <code>PLC_PORT = 0</code> <b>ข้อ 7</b> ใช้หัวข้อเต็ม และไม่ subscribe หัวข้อที่ตัวเองส่ง</p>
</div>
</div>

<div class="credit">subscribe publish: s11_reterminal_eva_link.py <a href="https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid" target="_blank">hmi-machine-control-scene-mid</a> (ค้นไม่เจอบน Eva Kit เปิดบน reTerminal หรือ Emulator) หัวไฟล์ <a href="https://ide.bentoedge.com/?example=hmi-datacenter-scene-mid" target="_blank">hmi-datacenter-scene-mid</a></div>

<div class="dots">

A `mqtt.publish(T_EVA_CMD, json.dumps(cmd))` → ส่งคำสั่งต้องเป็น ผู้ควบคุม (ภาพ A)
B `T_CMD = PREFIX + "gateway/status"` → ต้องติ๊กหัวข้อนี้ในรายการ (ภาพ B)

</div>


---

## สัญญาหัวข้อของ v0: ทุกสายรูปเดียวกัน

<!-- dense-ok: แผนภาพเดียวกับตารางหัวข้อของมัน -->

<div class="cols">
<div class="c55">
<div class="fig">
<svg viewBox="0 0 1100 400" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:300px" role="img" aria-label="ต้นแบบ v0: ทุกข้อความผ่านโน้ตบุ๊ก Scene Eva Kit ส่ง telemetry ถึง Mobile App แอปส่งสำเนาต่อให้ reTerminal ที่ in/eva reTerminal ส่งคำสั่งที่ out/cmd แอปส่งต่อเป็น cmd ของ Eva Kit Eva Kit ตอบ ack แอปส่งต่อที่ in/ack reTerminal รายงาน gateway/status ให้ Scene และอ่าน PLC">
<g fill="none" stroke-width="3" stroke-dasharray="7 6"><path d="M418 100 H270" stroke="#90a4ae"/><path d="M270 128 H418" stroke="#90a4ae"/><path d="M418 180 H270" stroke="#ffb74d"/><path d="M418 213 H270" stroke="#ffb74d"/><path d="M270 246 H418" stroke="#ffb74d"/><path d="M270 312 H418" stroke="#b39ddb"/><path d="M830 180 H682" stroke="#90a4ae"/><path d="M682 213 H830" stroke="#90a4ae"/><path d="M830 246 H682" stroke="#90a4ae"/></g>
<rect x="20" y="76" width="250" height="276" rx="16" fill="#e0f2f1" stroke="#00897b" stroke-width="4"/><text x="145" y="180" font-size="22" font-weight="700" fill="#00695c" text-anchor="middle">reTerminal</text><text x="145" y="206" font-size="15" fill="#37474f" text-anchor="middle">จอหน้างาน</text><text x="145" y="250" font-size="15" fill="#37474f" text-anchor="middle">รวมค่า ให้คนสั่ง</text><text x="145" y="274" font-size="15" fill="#37474f" text-anchor="middle">รายงาน Scene</text>
<rect x="400" y="16" width="300" height="372" rx="16" fill="#ede7f6" stroke="#5e35b1" stroke-width="4"/><text x="550" y="46" font-size="20" font-weight="700" fill="#4527a0" text-anchor="middle">โน้ตบุ๊ก BENTO Scene</text><text x="550" y="72" font-size="14" fill="#37474f" text-anchor="middle">หน้างาน + กรรมการ</text>
<rect x="418" y="86" width="264" height="56" rx="10" fill="#fff" stroke="#7e57c2" stroke-width="2"/><text x="550" y="120" font-size="16" font-weight="700" fill="#4527a0" text-anchor="middle">broker และภารกิจ</text>
<rect x="418" y="158" width="264" height="110" rx="10" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/><text x="550" y="194" font-size="17" font-weight="700" fill="#e65100" text-anchor="middle">Mobile App ส่งต่อ</text><text x="550" y="222" font-size="14" fill="#37474f" text-anchor="middle">ค่าและคำตอบของ Eva → reTerminal</text><text x="550" y="246" font-size="14" fill="#37474f" text-anchor="middle">คำสั่งของ reTerminal → Eva</text>
<rect x="418" y="284" width="264" height="56" rx="10" fill="#fff" stroke="#7e57c2" stroke-width="2"/><text x="550" y="318" font-size="16" font-weight="700" fill="#4527a0" text-anchor="middle">PLC Modbus TCP</text><text x="550" y="370" font-size="14" font-weight="700" fill="#e65100" text-anchor="middle">ปิดหน้าแอป = reTerminal ไม่เห็น Eva</text>
<rect x="830" y="120" width="250" height="170" rx="16" fill="#e3f2fd" stroke="#1e88e5" stroke-width="4"/><text x="955" y="160" font-size="22" font-weight="700" fill="#1565c0" text-anchor="middle">Eva Kit</text><text x="955" y="186" font-size="15" fill="#37474f" text-anchor="middle">อุปกรณ์หน้างาน</text><text x="955" y="240" font-size="15" fill="#37474f" text-anchor="middle">วัดค่า ตัดสินเอง</text><text x="955" y="264" font-size="15" fill="#37474f" text-anchor="middle">ตอบทุกคำสั่ง</text>
<g font-size="13" font-family="monospace" text-anchor="middle"><text x="335" y="94" fill="#e65100">หัวข้อของระบบ</text><text x="335" y="122" fill="#e65100">gateway/status</text><text x="335" y="174" fill="#ef6c00">…/in/eva</text><text x="335" y="207" fill="#ef6c00">…/in/ack</text><text x="335" y="240" fill="#ef6c00">…/out/cmd</text><text x="335" y="306" fill="#5e35b1">Modbus</text><text x="756" y="174" fill="#1565c0">…/telemetry</text><text x="756" y="207" fill="#1565c0">…/cmd</text><text x="756" y="240" fill="#1565c0">…/ack</text></g>
<g opacity="0"><animateMotion dur="10s" repeatCount="indefinite" path="M418 100 H270" keyPoints="0;0;1;1" keyTimes="0;0.030;0.120;1" calcMode="linear"/><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.025;0.035;0.120;0.130;1"/><rect x="-20" y="-14" width="40" height="28" rx="4" fill="#fff" stroke="#ef6c00" stroke-width="3"/><path d="M-20 -14 L0 2 L20 -14" fill="none" stroke="#ef6c00" stroke-width="3"/></g>
<g opacity="0"><animateMotion dur="10s" repeatCount="indefinite" path="M830 180 H682" keyPoints="0;0;1;1" keyTimes="0;0.060;0.160;1" calcMode="linear"/><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.055;0.065;0.160;0.170;1"/><rect x="-20" y="-14" width="40" height="28" rx="4" fill="#fff" stroke="#1565c0" stroke-width="3"/><path d="M-20 -14 L0 2 L20 -14" fill="none" stroke="#1565c0" stroke-width="3"/></g>
<g opacity="0"><animateMotion dur="10s" repeatCount="indefinite" path="M418 180 H270" keyPoints="0;0;1;1" keyTimes="0;0.180;0.270;1" calcMode="linear"/><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.175;0.185;0.270;0.280;1"/><rect x="-20" y="-14" width="40" height="28" rx="4" fill="#fff" stroke="#1565c0" stroke-width="3"/><path d="M-20 -14 L0 2 L20 -14" fill="none" stroke="#1565c0" stroke-width="3"/></g>
<g opacity="0"><animateMotion dur="10s" repeatCount="indefinite" path="M270 312 H418" keyPoints="0;0;1;1" keyTimes="0;0.290;0.350;1" calcMode="linear"/><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.285;0.295;0.350;0.360;1"/><circle r="9" fill="#7e57c2"/></g>
<g opacity="0"><animateMotion dur="10s" repeatCount="indefinite" path="M418 312 H270" keyPoints="0;0;1;1" keyTimes="0;0.360;0.420;1" calcMode="linear"/><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.355;0.365;0.420;0.430;1"/><circle r="9" fill="#b39ddb"/></g>
<g opacity="0"><animateMotion dur="10s" repeatCount="indefinite" path="M270 246 H418" keyPoints="0;0;1;1" keyTimes="0;0.450;0.540;1" calcMode="linear"/><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.445;0.455;0.540;0.550;1"/><rect x="-20" y="-14" width="40" height="28" rx="4" fill="#fff" stroke="#1565c0" stroke-width="3"/><path d="M-20 -14 L0 2 L20 -14" fill="none" stroke="#1565c0" stroke-width="3"/></g>
<g opacity="0"><animateMotion dur="10s" repeatCount="indefinite" path="M682 213 H830" keyPoints="0;0;1;1" keyTimes="0;0.560;0.640;1" calcMode="linear"/><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.555;0.565;0.640;0.650;1"/><rect x="-20" y="-14" width="40" height="28" rx="4" fill="#fff" stroke="#1565c0" stroke-width="3"/><path d="M-20 -14 L0 2 L20 -14" fill="none" stroke="#1565c0" stroke-width="3"/><text y="-22" font-size="13" font-family="monospace" fill="#1565c0" text-anchor="middle">{"cmd":"ack","id":5}</text></g>
<g opacity="0"><animateMotion dur="10s" repeatCount="indefinite" path="M830 246 H682" keyPoints="0;0;1;1" keyTimes="0;0.670;0.750;1" calcMode="linear"/><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.665;0.675;0.750;0.760;1"/><rect x="-20" y="-14" width="40" height="28" rx="4" fill="#fff" stroke="#2e7d32" stroke-width="3"/><path d="M-20 -14 L0 2 L20 -14" fill="none" stroke="#2e7d32" stroke-width="3"/><text y="30" font-size="13" font-family="monospace" fill="#2e7d32" text-anchor="middle">{"id":5,"ok":1}</text></g>
<g opacity="0"><animateMotion dur="10s" repeatCount="indefinite" path="M418 213 H270" keyPoints="0;0;1;1" keyTimes="0;0.780;0.860;1" calcMode="linear"/><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.775;0.785;0.860;0.870;1"/><rect x="-20" y="-14" width="40" height="28" rx="4" fill="#fff" stroke="#2e7d32" stroke-width="3"/><path d="M-20 -14 L0 2 L20 -14" fill="none" stroke="#2e7d32" stroke-width="3"/></g>
<g opacity="0"><animateMotion dur="10s" repeatCount="indefinite" path="M270 128 H418" keyPoints="0;0;1;1" keyTimes="0;0.890;0.970;1" calcMode="linear"/><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.885;0.895;0.970;0.980;1"/><rect x="-20" y="-14" width="40" height="28" rx="4" fill="#fff" stroke="#ef6c00" stroke-width="3"/><path d="M-20 -14 L0 2 L20 -14" fill="none" stroke="#ef6c00" stroke-width="3"/></g>
</svg>
</div>
<p style="font-size:.62em;margin:.2em 0"><span class="dev eva">Eva Kit</span> วัดและตัดสินเอง <span class="dev ret">reTerminal</span> รวมค่า ให้คนสั่ง รายงาน Scene <span class="dev scene">Scene</span> เป็นหน้างานและกรรมการ <span class="dev app">App</span> บนโน้ตบุ๊ก Scene ส่งต่อระหว่างสองบอร์ด</p>
</div>
<div style="font-size:.8em">

| หัวข้อ | ใคร → ใคร |
|---|---|
| `<PREFIX>dev/<eva>/telemetry` | Eva → App |
| `<PREFIX>dev/<eva>/cmd` | App → Eva |
| `<PREFIX>dev/<eva>/ack` | Eva → App |
| `<PREFIX>dev/<ret>/in/eva` และ `in/ack` | App → reTerminal สำเนาของ Eva |
| `<PREFIX>dev/<ret>/out/cmd` | reTerminal → App → Eva |
| หัวข้อของระบบ | Scene → reTerminal |
| `<PREFIX>gateway/status` | reTerminal → Scene `alarms` ที่ภารกิจตรวจ |

<div class="tip" style="font-size:.62em">telemetry <code>{"dev":"eva-07","seq":12,"level":73,"lvl":1,"alarms":[]}</code><br>cmd <code>{"cmd":"ack","id":5}</code> ack <code>{"id":5,"ok":1,"why":"acked"}</code></div>

</div>
</div>

<div class="credit">ข้อมูลเป็น JSON ไม่เกิน 255 ไบต์ &lt;eva&gt; &lt;ret&gt; = ชื่อที่จับคู่ (Eva: mqtt.paired()["device_id"], reTerminal: ผลของ mqtt.pair()) App = Mobile App บนโน้ตบุ๊ก Scene ผล AI เท่านั้นที่ใช้ &lt;PREFIX&gt;device/&lt;รหัส&gt;/ai/inference (<a href="https://ide.bentoedge.com/?example=hmi-ai-machine-vibration" target="_blank">hmi-ai-machine-vibration</a>) สัญญาหัวข้อ v0 จากใบงานข้อ 4.1</div>

<div class="shot"><img src="img/steps/s11/s11-crop-topic-panel-left.webp" alt="แผงข้อความ MQTT แถว esi/rt1/state และ esi/rt1/seen เลข 1 ถึง 3" style="max-height:110px"></div>
<div class="credit">ภาพจาก BENTO Scene แผงข้อความ MQTT</div>


---

## หัวใจของโค้ด: Eva Kit ส่ง reTerminal รับ

<style scoped>pre{font-size:.42em;line-height:1.3}</style>

<div class="cols">
<div>

```python
def make_topics(who):        # A สร้างครั้งเดียว พื้นที่ของบอร์ดเอง
    base = PREFIX + "dev/" + who + "/"
    T["tele"] = base + "telemetry"
    T["cmd"] = base + "cmd"
    T["ack"] = base + "ack"

# link() ใน s11_eva_field_node.py (ย่อ)
p = hasattr(mqtt, "paired") and mqtt.paired()
link_id = None if p else CLIENT
if p and type(p) is dict and p.get("device_id"):
    L["who"] = p["device_id"]     # B หัวข้อใช้ชื่อที่จับคู่
    make_topics(L["who"])
if type(p) is dict and p.get("tls_port"):   # จับคู่ตอน Scene เปิด TLS
    L["on"] = mqtt.connect(tls=True)       # ห้ามส่งรหัสทางพอร์ตธรรมดา
else:
    L["on"] = mqtt.connect(BROKER, BROKER_PORT, client_id=link_id)
if L["on"]:
    mqtt.subscribe(T["cmd"])      # หัวข้อเดียว ไม่ใช้ wildcard
    listen()

def send(now_too):   # C ยังไม่มีค่าแรก = ไม่ส่ง
    if not L["live"] or V["value"] is None:
        return
```

</div>
<div>
<div class="shot"><img src="img/steps/s11/s11-r5-crop2-code-to-screen.webp" alt="Scene ระบบอากาศ จุด A แถวหัวข้อในแผงข้อความ MQTT จุด B ชื่อบอร์ด eva-weather จุด C ต่อแล้ว รอค่าแรก" style="max-height:300px"></div>
<div class="credit">ภาพแทนจาก BENTO Scene ระบบอากาศ (หัวข้อเป็น weather/ ไม่ใช่ dev/&lt;ชื่อ&gt;/telemetry และค่าบนชิ้นมาจากระบบจำลอง ไม่ใช่ Eva Kit)</div>

<div class="dots">

A `def make_topics(who):` → แต่ละแถวในแผงข้อความคือหนึ่งหัวข้อ (ภาพนี้เป็นหัวข้อ weather/) (ภาพ A)
B `L["who"] = p["device_id"]` → ชื่อบอร์ดที่จับคู่ eva-weather ในรายการ บอร์ด (ภาพ C · แถว B คือ reTerminal)
C `if not L["live"] or V["value"] is None:` → ต่อแล้ว รอค่าแรก ยังไม่ส่ง (แถว C ขึ้น “ต่อแล้ว ยังไม่ส่งสถานะบอร์ด”)

</div>
</div>
</div>

<div class="credit"><a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/examples/s11_eva_field_node.py" target="_blank">examples/s11_eva_field_node.py</a> ต้นแบบของ link() listen() และปุ่มคือ <a href="https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic" target="_blank">hmi-elder-care-scene-basic</a></div>

---

## หัวใจของโค้ด: Eva Kit ส่ง reTerminal รับ (ต่อ)

<div class="cols">
<div>

```python
# s11_reterminal_eva_link.py: วางเหนือ while True: ของลูปหลัก
T_EVA = PREFIX + "dev/ret-07/in/eva"    # แอปส่งต่อค่า Eva มา
T_EVA_CMD = PREFIX + "dev/ret-07/out/cmd"

_scene_take = take
def take(topic, d):        # ค่า Eva แยกไว้ ไม่แตะ LIVE ของ Scene
    if topic == T_EVA:
        E["v"] = d.get("level")   # คีย์เดียวกับ VALUE_KEY ของ Eva
        E["at"] = time.ticks_ms()
        return
    _scene_take(topic, d)  # ข้อความอื่นให้ตัวอย่างเดิมจัดการ
```


<div class="shot"><img src="img/steps/s11/s11-r5-crop-eva-label.webp" alt="จอ reTerminal ป้าย Eva: ข้อมูลขาด จุด A" style="max-height:150px"></div>
<div class="credit">ภาพจาก BENTO Emulator จอ reTerminal ป้าย Eva ตอนไม่ได้ยิน Eva</div>

<div class="dots">

A `E["at"] = time.ticks_ms()` → ไม่ได้ยิน Eva เกิน 6 วินาที ป้ายขึ้น "Eva: ข้อมูลขาด" (ภาพ A)

</div>
</div>
<div style="padding-top:.2em">
<div class="anim-in" style="font-size:.74em">
<p>Eva ส่งทุก 5 วินาที <b>และทันทีเมื่อระดับเปลี่ยน</b> ข้อความยาวเกิน 255 B ไม่ส่ง ทุกคำสั่งตอบที่ <code>.../ack</code> พร้อม <code>id</code> เดิม</p>
</div>
<div class="warn">เขียนโค้ด reTerminal <b>นอก</b>บรรทัดเครื่องหมายของ HMI Studio ไม่มี <code>ack</code> ใน 5 วินาที อย่าเชื่อว่าสำเร็จ <code>ok: 0</code> แปลว่า Eva ปฏิเสธ</div>
<div class="tip">ถ้ามีคนหรือเครื่องมือช่วยเขียนโค้ดให้ ก่อนส่ง ชี้ให้เพื่อนดูได้ว่า A สร้าง topic B ใช้ชื่อที่จับคู่ C ส่ง อยู่ตรงไหน</div>
</div>
</div>

---

<style scoped>section table{font-size:.64em} section td,section th{padding:2px 8px}</style>

## สายของฉัน: Eva วัดอะไร reTerminal แสดงอะไร

| Eva | สาย, <span class="dev eva">Eva Kit</span> วัด (อิงตัวอย่าง) | `VALUE_KEY` | <span class="dev ret">reTerminal</span> จอฐาน | ภารกิจ Scene ที่ตรวจซ้ำ |
|---|---|---|---|---|
| <img src="img/ex/aiot-s07-01-imu-vibration-monitor.webp" alt="จอเฝ้าการสั่นของเครื่องจักร" style="height:40px;filter:none"> | โรงงาน: การสั่น [`aiot-s07-01-imu-vibration-monitor`](https://ide.bentoedge.com/?example=aiot-s07-01-imu-vibration-monitor&board=ifx.psoc_edge_e84.eval_epc2) | `vib_rms` | [`hmi-machine-control-scene-mid`](https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid) | `air_low` ผ่านแล้ว, `curtain_stop` ดูผลกับโค้ช |
| <img src="img/ex/hmi-farm-fish-pond.webp" alt="จอบ่อปลา" style="height:40px;filter:none"> | ฟาร์ม: ลูกบิดแทนหัววัดออกซิเจน [`hmi-farm-fish-pond`](https://ide.bentoedge.com/?example=hmi-farm-fish-pond) | `soil_pct`, `do_pct` | [`hmi-farm-scene-mid`](https://ide.bentoedge.com/?example=hmi-farm-scene-mid) | `fail_safe_soil` ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 |
| <img src="img/ex/aiot-s06-02-imu-fall-detection.webp" alt="จอตรวจการล้ม" style="height:40px;filter:none"> | ดูแลคน: การล้ม [`aiot-s06-02-imu-fall-detection`](https://ide.bentoedge.com/?example=aiot-s06-02-imu-fall-detection), ไอ [`hmi-ai-cough-monitor`](https://ide.bentoedge.com/?example=hmi-ai-cough-monitor) | `fall`, `tilt_deg` | [`hmi-healthcare-scene-mid`](https://ide.bentoedge.com/?example=hmi-healthcare-scene-mid), [`hmi-medical-devices-scene-basic`](https://ide.bentoedge.com/?example=hmi-medical-devices-scene-basic) | `med_cabinet` ผ่านแล้ว, `ai_cough_trend` กับ `stale_not_normal` (`hmi-healthcare-scene-mid`) ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 |
| <img src="img/ex/aiot-s08-02-mic-sound-level-meter.webp" alt="จอวัดระดับเสียง" style="height:40px;filter:none"> | อาคาร: เสียง [`aiot-s08-02-mic-sound-level-meter`](https://ide.bentoedge.com/?example=aiot-s08-02-mic-sound-level-meter), ลูกบิดแทน CO2 | `noise_db`, `co2_ppm` | [`hmi-environment-scene-mid`](https://ide.bentoedge.com/?example=hmi-environment-scene-mid), [`hmi-building-scene-basic`](https://ide.bentoedge.com/?example=hmi-building-scene-basic) | `server_room_hot` ผ่านแล้ว, `stale_gauge`, `meter_comm` ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 |
| <img src="img/ex/aiot-s10-08-real-sensor-leaves-the-board.webp" alt="จอค่าจากลูกบิดออกจากบอร์ด" style="height:40px;filter:none"> | คลัง/ร้าน: ลูกบิดแทนอุณหภูมิ [`aiot-s10-08-real-sensor-leaves-the-board`](https://ide.bentoedge.com/?example=aiot-s10-08-real-sensor-leaves-the-board&board=ifx.psoc_edge_e84.eval_epc2) | `temp_c`, `tilt_deg` | [`hmi-logistics-scene-mid`](https://ide.bentoedge.com/?example=hmi-logistics-scene-mid), [`hmi-pos-scene-basic`](https://ide.bentoedge.com/?example=hmi-pos-scene-basic) | `fridge_door` ผ่านแล้ว, `order_fuel` ดูผลกับโค้ช |

<div class="shot"><img src="img/ex/aiot-s07-01-imu-vibration-monitor.webp" alt="จอ Eva Kit ตัวอย่างเฝ้าการสั่นของเครื่องจักร" style="max-height:100px"></div>
<div class="credit">ภาพจาก BENTO Emulator ตัวอย่างสายโรงงาน</div>


---

<style scoped>section table{font-size:.64em} section td,section th{padding:2px 8px}</style>

## สายของฉัน: Eva วัดอะไร reTerminal แสดงอะไร (ต่อ)

<div class="no">ตัวอย่างวัดค่าและ <code>hmi-ai-*</code> มีบน <b>Eva Kit เท่านั้น</b> (Eva Kit ไม่มีเซนเซอร์อุณหภูมิ ใช้ลูกบิดแทน), "ผ่านแล้ว" = รันตัวอย่างพื้นฐานเดี่ยว ๆ ใน Emulator การ์ดภารกิจขึ้นผ่าน, <code>-scene-mid</code> ที่ค้นไม่เจอบน Eva Kit เปิดบน reTerminal หรือ Emulator</div>

<div class="tip">สร้างหน้างานของทีมไว้แล้วในคาบ 10: ทำทุกกิจกรรมวันนี้บนหน้างานของทีมได้ ดูหน้า "กิจกรรม 1 (5/5) ทำเอง: วางชิ้น Eva Kit ในหน้างานของทีม แล้วบันทึก"</div>

<div class="shot"><img src="img/steps/s11/s11-crop-mission-pass.webp" alt="การ์ดภารกิจ Chiller door left open ขึ้น Pass ครบทุกข้อ" style="max-height:100px"></div>
<div class="credit">ภาพจาก BENTO Scene การ์ดภารกิจ fridge_door ของ hmi-pos-scene-basic ขึ้น Pass</div>


---
## กิจกรรม 2 (1/4) กติกาชื่อ topic 7 ข้อ: ตรวจ IoT App ของตัวเอง

<div class="rules7">

| # | กติกา | ถูก | ผิด |
|---|---|---|---|
| 1 | ขึ้นต้นด้วย `PREFIX` (มี `/` ปิดท้าย) | `elder/dev/eva-07/telemetry` | `bento/team07/telemetry` |
| 2 | `<PREFIX>sys/` สงวนให้ Scene | `elder/dev/eva-07/ack` | `elder/sys/eva-07/ack` |
| 3 | พิมพ์เล็ก ตัวเลข `_` topic ≤ 127 B ข้อความถึงบอร์ด ≤ 255 B | `do_mgl` | `DO mg/L` |
| 4 | client id ≤ 23 ไบต์ ไม่ซ้ำ จับคู่แล้วใช้ชื่อที่จับคู่ | `eva-07` | `medical_devices-eva-board-07` |
| 5 | Modbus ใช้ `PLC_PORT` ตามกล่อง 5 บรรทัด | `PLC_PORT` ตามกล่อง | `PLC_PORT = 502` |
| 6 | ส่งได้ในพื้นที่ตัวเอง `dev/<ชื่อ>/` | `…/ret-07/out/cmd` | `…/eva-07/cmd` จาก reTerminal |
| 7 | subscribe หัวข้อเต็ม ไม่ฟังที่ตัวเองส่ง | `…/ret-07/in/eva` | `elder/#` |

<div class="warn" style="font-size:.66em"><b>กติกา 4–7 ใช้กับบอร์ดที่จับคู่</b> (<code>&lt;PREFIX&gt;dev/&lt;ชื่อ&gt;/…</code>) ส่วนกิจกรรม 1 ที่เปิด Scene จากไฟล์ใช้ <code>esi/&lt;id&gt;/state</code> เป็นสัญญาของไฟล์นั้น<br><code>tiny/Tank</code> กับ <code>tiny/tank</code> คือคนละ topic (คาบ 1) สะกดผิดในพื้นที่ตัวเอง ต่อได้ปกติแต่<b>ไม่มีใครได้ข้อความ และไม่มีใครเตือน</b> ตอน publish ใช้ wildcard ไม่ได้ (คาบ 5)</div>
</div>

<div class="shot"><img src="img/steps/s11/s11-crop-mqtt-rows.webp" alt="แผงข้อความ MQTT แถวหัวข้อ weather/pws ที่ขึ้นต้นด้วย PREFIX ของระบบ" style="max-height:100px"></div>
<div class="credit">ภาพจาก BENTO Scene (ระบบอากาศ) แถวหัวข้อในแผงข้อความ</div>


---


## กิจกรรม 2 (1/4) กติกาชื่อ topic 7 ข้อ: ตรวจ IoT App ของตัวเอง (ต่อ)

<p style="font-size:.64em;margin:.1em 0"><b>ก่อนเริ่ม</b> เปิดโค้ด IoT App คาบ 8 ของตัวเองใน BENTO IDE (ฝั่ง Eva Kit และฝั่ง reTerminal) และใบงาน <code>design-thinking/dt-4-prototype_th.md</code> (ภาพเป็นไฟล์ตัวอย่างของคาบนี้ ใช้ชี้ว่าหาบรรทัดแบบไหน)</p>

<div class="play sgl"><ol class="steps" style="counter-reset:st 0">
<li><span>ใน <b>BENTO IDE</b> หาบรรทัด <code>publish(</code> จดหัวข้อลงตารางข้อ 2 ของใบงาน dt-4</span></li>
<li><span>ใน <b>BENTO IDE</b> หาบรรทัด <code>subscribe(</code> จดหัวข้อ แล้วติ๊กกติกา 7 ข้อทีละแถว</span></li>
<li><span>ใน <b>BENTO IDE</b> ชื่อที่ไม่ผ่าน แก้ตามหน้า "สัญญาหัวข้อของ v0" (ทวน: <code>aiot-s10-01-topic-design</code> <code>aiot-s10-02-payload-shape</code>)</span></li>
<li><span>ใน <b>BENTO IDE</b> หา <code>client_id=</code> กับ <code>PLC_PORT</code> จดค่า และนับตัวอักษรของ client id</span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r5-st-top-01.webp" alt="เลข 1 บรรทัด publish"><figcaption>เลข 1: บรรทัด publish</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-top-02.webp" alt="เลข 2 บรรทัด subscribe"><figcaption>เลข 2: บรรทัด subscribe</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-p-top-03.webp" alt="เลข 3 บรรทัดที่สร้างชื่อหัวข้อ"><figcaption>เลข 3: บรรทัดที่สร้างชื่อหัวข้อ</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-top-04.webp" alt="เลข 4 บรรทัด client_id"><figcaption>เลข 4: บรรทัด client_id</figcaption></figure>
</div>

---

## กิจกรรม 2 (1/4) กติกาชื่อ topic 7 ข้อ: ตรวจ IoT App ของตัวเอง (ต่อ)

<div class="shot"><img src="img/steps/s11/s11-r8-live-4-esi.webp" alt="แผงข้อความ MQTT จุด A ช่องที่มา จุด B แถวบอร์ด จุด C แถว Scene" style="max-height:300px"></div>
<div class="credit">ภาพจากกิจกรรม 1: แผงข้อความ MQTT คอลัมน์ <b>หัวข้อ</b> คือชื่อที่ต้องอยู่ในตาราง</div>

<div class="see"><b>ควรเห็น</b> ตาราง topic ครบทุกหัวข้อที่โค้ดใช้ ทุกแถวติ๊กผ่าน 7 กติกา <b>ผ่านเมื่อ</b> โค้ชสุ่มชี้ 2 แถวแล้วบอกได้ว่าใครส่ง ใครรับ</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> topic ที่ต่อสตริงหลายชั้น ให้ <code>print()</code> ออกมาดู <code>PREFIX[:-1]</code> คือคำนำหน้าที่ตัด <code>/</code> ท้ายออก ผล AI อยู่ที่ <code>device/</code> ซึ่ง Scene ฟังที่นั่นที่เดียว</div>

---


## กิจกรรม 2 (2/4) ส่งค่าลูกบิดจาก Eva Kit (ยังไม่ต่อ Scene)

<div class="boardcheck" style="background:#fff3e0;border-left:6px solid #ef6c00;border-radius:6px;padding:.1em .5em;margin:.1em 0;font-size:.6em"><b>เช็กก่อนต่อ:</b> จอบอร์ด › BENTO Playground ยังมีโปรแกรมเก่า? ลบก่อน (ถังขยะ › Tap again)</div>

<div class="think" style="font-size:.66em"><b>ทาย</b> หมุนลูกบิดเกิน 85 แล้วแตะรับทราบ สถานะบนจอจะเขียนว่าอะไร</div>

<div class="play sgl"><ol class="steps" style="counter-reset:st 0">
<li><span>ใน <b>เบราว์เซอร์</b> เปิดลิงก์ <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/examples/s11_eva_field_node.py" target="_blank" style="text-decoration:underline"><code>s11_eva_field_node.py</code></a> (GitHub ของคอร์ส คาบ 11 โฟลเดอร์ <b>examples</b>) กดไอคอน <b>Copy raw file</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กดแท็บ <b>Python</b></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกในช่องโค้ด แป้น <b>Cmd+A</b> (Windows: Ctrl+A)</span></li>
<li><span>ใน <b>BENTO IDE</b> Cmd+V (Windows: Ctrl+V) วางไฟล์จากขั้น 1 ทับทั้งหมด (เช็ก: บรรทัด 1 ขึ้นต้น <code>SCENE_IP =</code>)</span></li>
<li><span>ใน <b>BENTO IDE</b> ส่วน 1 แก้ <code>DEVICE = "eva-&lt;เลขโต๊ะ&gt;"</code> <code>VALUE_KEY</code> ตามสายในหน้า <b>สายของฉัน</b> <code>VALUE_TH</code> <code>UNIT</code> เป็นคำของหน้างาน (เกณฑ์ 70 และ 85 ใช้ค่าเดิมได้)</span></li>
<li><span>ใน <b>BENTO IDE</b> (เสียบ USB บอร์ด Eva Kit แล้ว) กด <b>Connect</b></span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r5-st-fld-01.webp" alt="เลข 1 ปุ่มคัดลอกไฟล์"><figcaption>เลข 1: ปุ่มคัดลอกไฟล์</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-fld-02.webp" alt="เลข 2 แท็บ Python"><figcaption>เลข 2: แท็บ Python</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-fld-03.webp" alt="เลข 3 คลิกในช่องโค้ด"><figcaption>เลข 3: คลิกในช่องโค้ด</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-p-fld-04.webp" alt="เลข 4 หัวไฟล์หลังวาง"><figcaption>เลข 4: หัวไฟล์หลังวาง</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-p-fld-05.webp" alt="เลข 5 บรรทัด DEVICE"><figcaption>เลข 5: บรรทัด DEVICE</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-fld-06.webp" alt="เลข 6 ปุ่ม Connect"><figcaption>เลข 6: ปุ่ม Connect</figcaption></figure>
</div>

---

## กิจกรรม 2 (2/4) ส่งค่าลูกบิดจาก Eva Kit (ยังไม่ต่อ Scene) (ต่อ)

<div class="play sgl"><ol class="steps" style="counter-reset:st 6">
<li><span>ใน <b>Chrome</b> กล่องเลือกพอร์ต เลือก <b>KitProg3</b></span></li>
<li><span>ใน <b>Chrome</b> กล่องเดิม กด <b>Connect</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> ยังไม่ต้องวาง 5 บรรทัด (บอร์ดมีปัญหา: <b>Run on Emulator</b>)</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b></span></li>
<li><span>ที่บอร์ด <b>Eva Kit</b> หมุนลูกบิด POTEN ให้เกิน 70</span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r5-st-fld-07.webp" alt="เลข 7 พอร์ต KitProg3"><figcaption>เลข 7: พอร์ต KitProg3</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-fld-08.webp" alt="เลข 8 ปุ่ม Connect ในกล่อง"><figcaption>เลข 8: ปุ่ม Connect ในกล่อง</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-fld-09.webp" alt="เลข 9 ปุ่ม Program to Device (บรรทัด 1 ยังเป็น SCENE_IP =)"><figcaption>เลข 9: ปุ่ม Program to Device (บรรทัด 1 ยังเป็น SCENE_IP =)</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-p-fld-10.webp" alt="เลข 10 ปุ่ม Replace"><figcaption>เลข 10: ปุ่ม Replace</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-p-fld-11.webp" alt="เลข 11 ปุ่ม OK"><figcaption>เลข 11: ปุ่ม OK</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-p-fld-12.webp" alt="เลข 12 ลูกบิดเกิน 70 (ภาพจาก Emulator)"><figcaption>เลข 12: ลูกบิดเกิน 70 (ภาพจาก Emulator)</figcaption></figure>
</div>

---

## กิจกรรม 2 (2/4) ส่งค่าลูกบิดจาก Eva Kit (ยังไม่ต่อ Scene) (ต่อ 2)

<div class="play sgl"><ol class="steps" style="counter-reset:st 12">
<li><span>ที่บอร์ด <b>Eva Kit</b> หมุนต่อให้เกิน 85</span></li>
<li><span>ที่จอ <b>Eva Kit</b> แตะ <b>รับทราบเตือน</b></span></li>
</ol></div>
<div class="sg">
<figure><img src="img/steps/s11/s11-r5-p-fld-13.webp" alt="เลข 13 เลข 14 ลูกบิดเกิน 85 และปุ่มรับทราบเตือน (ภาพจาก Emulator)"><figcaption>เลข 13 เลข 14: ลูกบิดเกิน 85 และปุ่มรับทราบเตือน (ภาพจาก Emulator)</figcaption></figure>
</div>

---

## กิจกรรม 2 (2/4) ส่งค่าลูกบิดจาก Eva Kit (ยังไม่ต่อ Scene) (ต่อ)

<div class="shot" style="display:flex;gap:14px;justify-content:center;align-items:center"><img src="img/steps/s11/s11-r5-field-sim75.webp" alt="จออุปกรณ์หน้างาน eva-07 ค่า 75 เฝ้าระวัง ป้าย SIM มีจุด A B C" style="max-height:230px;max-width:49%"><img src="img/steps/s11/s11-r4-field-sim93.webp" alt="จอเดียวกันค่า 93 อันตราย" style="max-height:230px;max-width:49%"></div>
<div class="dots">

A `DEVICE = "eva-07"` → หัวจอ "อุปกรณ์หน้างาน eva-07" และชื่อในหัวข้อ
B `VALUE_TH` `UNIT` → ชื่อการ์ด "ค่าที่วัด (%)"
C `WARN_AT = 70` `ALARM_AT = 85` → บรรทัดเกณฑ์ และสถานะ เฝ้าระวัง / อันตราย

</div>

<div class="see"><b>ควรเห็น</b> ป้ายมุมขวาบนเป็น <b>SIM</b> (ไม่ต่อ Scene) สถานะ <b>ปกติ</b> → <b>เฝ้าระวัง</b> → <b>อันตราย</b> หลังแตะรับทราบขึ้น "อันตราย (รับทราบแล้ว)" <b>ผ่านเมื่อ</b> บอกได้ว่า telemetry ของเราคือ <code>&lt;PREFIX&gt;dev/&lt;ชื่อ&gt;/telemetry</code></div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ไม่มีลูกบิด แปลว่าเลือกบอร์ดผิด ต้องเป็น <b>PSoC Edge Eval Kit</b> (reTerminal ไม่มีลูกบิด)</div>

---


## กิจกรรม 2 (3/4) จับคู่ Eva Kit กับ Scene

<p style="font-size:.64em;margin:.1em 0"><b>บอกก่อน</b> บทบาท <b>เซนเซอร์</b>: ชิ้นในผังไม่ขยับ ดูค่าในแผง MQTT</p>
<p style="font-size:.64em;margin:.1em 0"><b>ก่อนเริ่ม</b> Eva วง Wi-Fi เดียวกับโน้ตบุ๊ก ยัง <b>Connect</b> อยู่ Scene ขึ้น <b>แชร์แล้ว</b> บอร์ดมีปัญหา: ใช้ผลหน้า (2/4)</p>

<div class="play sgl"><ol class="steps" style="counter-reset:st 0">
<li><span>ใน <b>Scene</b> ใต้แถบบน กดป้าย <b>แชร์แล้ว</b></span></li>
<li><span>ใน <b>Scene</b> กด <b>จับคู่บอร์ด</b></span></li>
<li><span>ใน <b>Scene</b> ช่อง <b>ชื่อบอร์ด</b> พิมพ์ <code>eva-&lt;เลขโต๊ะ&gt;</code></span></li>
<li><span>ใน <b>Scene</b> ช่อง <b>บทบาท</b> เลือก <b>เซนเซอร์ (ส่งค่าอย่างเดียว)</b></span></li>
<li><span>ใน <b>Scene</b> กด <b>สร้างรหัส</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ช่องล่างของ <b>TERMINAL</b> พิมพ์ <code>import mqtt</code> แล้ว Enter (ไม่เห็น <code>&gt;&gt;&gt;</code> ให้ <b>Stop</b> ก่อน)</span></li>
<li><span>ใน <b>Scene</b> แผ่นรหัส กดปุ่ม <b>คัดลอกบรรทัด</b> (ได้ 2 บรรทัด) แล้วใน <b>BENTO IDE</b> วาง กด Home (Mac: ⌘+←) ถ้าเห็น <code>import mqtt mqtt.pair</code> ติดกัน พิมพ์ <code>;</code> หลัง <code>import mqtt</code> แล้ว Enter</span></li>
<li><span>ใน <b>Scene</b> เมื่อ Scene ถาม กด <b>รับบอร์ดนี้</b></span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r5-st-pair-01.webp" alt="เลข 1 ป้าย แชร์แล้ว"><figcaption>เลข 1: ป้าย แชร์แล้ว</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-pair-02.webp" alt="เลข 2 ปุ่ม จับคู่บอร์ด"><figcaption>เลข 2: ปุ่ม จับคู่บอร์ด</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-pair-03.webp" alt="เลข 3 เลข 4 เลข 5 ชื่อบอร์ด บทบาทเซนเซอร์ ปุ่มสร้างรหัส"><figcaption>เลข 3 เลข 4 เลข 5: ชื่อ บทบาท สร้างรหัส (ในภาพชื่อ dk-01)</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-pair-06.webp" alt="เลข 6 พิมพ์ import mqtt"><figcaption>เลข 6: พิมพ์ import mqtt</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-pair-07.webp" alt="เลข 7 บรรทัด mqtt.pair ปิดทึบ (ในภาพพิมพ์สองค่า)"><figcaption>เลข 7: mqtt.pair (ภาพพิมพ์เอง ของเราวาง)</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-pair-08.webp" alt="เลข 8 ปุ่ม รับบอร์ดนี้ (ภาพจากรอบผู้ควบคุม การ์ดของคุณขึ้นเซนเซอร์)"><figcaption>เลข 8: รับบอร์ดนี้ (ภาพรอบผู้ควบคุม ของเราเป็นเซนเซอร์)</figcaption></figure>
</div>

---

## กิจกรรม 2 (3/4) จับคู่ Eva Kit กับ Scene (ต่อ)

<div class="shot"><img src="img/steps/s11/s11-p-rb-pair-result.webp" alt="TERMINAL ขึ้น PAIR paired as ที่อยู่ปิดทึบ" style="max-height:230px"></div>
<div class="credit">ภาพเลข 3–5 ชื่อในภาพ dk-01 ภาพเลข 7 พิมพ์สองค่า ภาพเลข 8 มาจากรอบจับคู่ผู้ควบคุม ชื่อ bento-eva-board ของคุณใช้ชื่อ eva-เลขโต๊ะ พิมพ์ 4 ค่า บทบาท <b>เซนเซอร์</b></div>

<div class="see"><b>ควรเห็น</b> TERMINAL ขึ้นบรรทัด <code>[PAIR] paired as</code> ตามด้วยชื่อบอร์ด ชื่อ Eva Kit ขึ้นในรายการบอร์ด</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ① <code>pair: wrong or expired code</code> กด <b>สร้างรหัสใหม่</b> ใน Scene แล้วพิมพ์ใหม่ ② <code>pair: cannot reach the Scene</code> ตรวจ IP และ Wi-Fi วงเดียวกัน รหัสหมดอายุใน 10 นาที ③ <code>AttributeError</code> คำว่า pair แปลว่าเฟิร์มแวร์ยังเก่า</div>

---


## กิจกรรม 2 (4/4) ส่งค่าของ Eva Kit เข้า Scene

<div class="play sgl"><ol class="steps" style="counter-reset:st 0">
<li><span>ใน <b>Scene</b> แผง <b>ต่อบอร์ด</b> กด <b>▸ วิธีต่อบอร์ดใหม่</b> (ถ้าพับอยู่)</span></li>
<li><span>ใน <b>Scene</b> กดไอคอน <b>คัดลอก</b> ของกล่อง 5 บรรทัด</span></li>
<li><span>ใน <b>BENTO IDE</b> (ไฟล์จากกิจกรรม 2 (2/4)) ลากเลือกบรรทัด 1–6 <code>SCENE_IP = ""</code> ถึง <code>PREFIX = "…"</code></span></li>
<li><span>ใน <b>BENTO IDE</b> Cmd+V (Windows: Ctrl+V) วาง 5 บรรทัดจากขั้น 2 ทับ เช็ก: บรรทัด 1 ขึ้นต้น <code>BROKER =</code> และมี <code>PREFIX</code> บรรทัดเดียว</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> รอจอ Eva Kit เปลี่ยนจาก <b>SIM</b> เป็น <b>LIVE</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r8-send-01.webp" alt="เลข 1 หัวข้อ วิธีต่อบอร์ดใหม่"><figcaption>เลข 1: หัวข้อ วิธีต่อบอร์ดใหม่</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-send-02.webp" alt="เลข 2 ไอคอนคัดลอก ระบบบ้านพักผู้สูงอายุ (elder/) IP ปิดทึบ"><figcaption>เลข 2: ไอคอนคัดลอก ระบบบ้านพักผู้สูงอายุ (elder/) IP ปิดทึบ</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-send-03.webp" alt="เลข 3 บรรทัด 1–6 ที่เลือก ไฟล์ s11_eva_field_node.py"><figcaption>เลข 3: บรรทัด 1–6 ที่เลือก ไฟล์ s11_eva_field_node.py</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-send-04.webp" alt="เลข 4 5 บรรทัดที่วางแล้ว PREFIX elder/ IP ปิดทึบ"><figcaption>เลข 4: 5 บรรทัดที่วางแล้ว PREFIX elder/ IP ปิดทึบ</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-send-05.webp" alt="เลข 5 ปุ่ม Program to Device (PREFIX elder/ IP ปิดทึบ)"><figcaption>เลข 5: ปุ่ม Program to Device (PREFIX elder/ IP ปิดทึบ)</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-p-send-06.webp" alt="เลข 6 ปุ่ม Replace"><figcaption>เลข 6: ปุ่ม Replace</figcaption></figure>
</div>

---

## กิจกรรม 2 (4/4) ส่งค่าของ Eva Kit เข้า Scene (ต่อ)

<div class="play sgl"><ol class="steps" style="counter-reset:st 6">
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b></span></li>
<li><span>ใน <b>Scene</b> แถบบน กด <b>แผงช่าง</b> (ถ้าแผงข้อความ MQTT ยังไม่ขึ้น)</span></li>
<li><span>ใน <b>Scene</b> แผง <b>ข้อความ MQTT</b> กดตัวกรอง <b>บอร์ด</b></span></li>
<li><span>ใน <b>Scene</b> หาแถว <code>…/telemetry</code> แล้วหมุนลูกบิดบน Eva Kit ดู <code>lvl</code> เปลี่ยน</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Download .py</b> (ไอคอนไฟล์ลูกศรลง) เก็บไฟล์ Eva Kit ไว้ตรวจในกิจกรรม 4 (ได้ <code>main.py</code> ในโฟลเดอร์ Downloads)</span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r5-p-send-07.webp" alt="เลข 7 ปุ่ม OK"><figcaption>เลข 7: ปุ่ม OK</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-p-send-08.webp" alt="เลข 8 ปุ่ม แผงช่าง"><figcaption>เลข 8: ปุ่ม แผงช่าง</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-p-send-09.webp" alt="เลข 9 ตัวกรอง บอร์ด"><figcaption>เลข 9: ตัวกรอง บอร์ด</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-p-send-10.webp" alt="เลข 10 แถวข้อความ (ภาพจากระบบถังน้ำ หัวข้อของคุณต่างกัน)"><figcaption>เลข 10: แถวข้อความ (ภาพจากระบบถังน้ำ หัวข้อของคุณต่างกัน)</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-send-11.webp" alt="เลข 11 ปุ่ม Download .py ไฟล์ Eva Kit (elder/)"><figcaption>เลข 11: ปุ่ม Download .py ไฟล์ Eva Kit (elder/)</figcaption></figure>
</div>

---

## กิจกรรม 2 (4/4) ส่งค่าของ Eva Kit เข้า Scene (ต่อ)

<div class="shot" style="display:flex;gap:14px;justify-content:center;align-items:center"><img src="img/steps/s11/s11-r4-field-live.webp" alt="จออุปกรณ์หน้างาน eva-07 ป้าย LIVE" style="max-height:230px;max-width:49%"><img src="img/steps/s11/s11-r5-p-send-10.webp" alt="แผงข้อความมีแถวจากบอร์ด" style="max-height:230px;max-width:49%"></div>
<div class="credit">ซ้าย: จอบอร์ดเมื่อต่อแล้ว (ภาพรอบโบรกเกอร์ห้องเรียน) ขวา: แถวจาก <b>บอร์ด</b> (ภาพจากระบบถังน้ำ) หัวข้อของคุณต่างกัน</div>

<div class="see"><b>ควรเห็น</b> telemetry มาจาก<b>บอร์ด</b>ทุกราว 5 วินาที และทันทีเมื่อระดับเปลี่ยน ป้ายบนจอบอร์ดเป็น <b>LIVE</b> ชิ้นในผังไม่ขยับ (บทบาทเซนเซอร์)</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ① ค้าง SIM แปลว่ายังไม่ได้วาง 5 บรรทัด (หรือไม่ได้เลือกบรรทัด 1–6) หรือ Wi-Fi คนละวง ② หลุดตอนส่งแถวแรก แปลว่าหัวข้ออยู่นอก <code>dev/&lt;ชื่อที่จับคู่&gt;/</code></div>

---


## กิจกรรม 3 ก่อนเริ่ม: ดาวน์โหลดไฟล์ของคอร์ส

<div class="play sgl"><ol class="steps" style="counter-reset:st 0">
<li><span>ใน <b>Chrome</b> เปิด <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration" target="_blank">GitHub ของคอร์ส</a></span></li>
<li><span>ใน <b>Chrome</b> กดปุ่ม <b>Code</b></span></li>
<li><span>ใน <b>Chrome</b> ในเมนูที่เปิด กด <b>Download ZIP</b></span></li>
</ol></div>
<div class="sg">
<figure><img src="img/steps/s11/s11-st-zip-1.webp" alt="เลข 1 ชื่อคลังของคอร์ส"><figcaption>เลข 1</figcaption></figure>
<figure><img src="img/steps/s11/s11-st-zip-23.webp" alt="เลข 2 ปุ่ม Code เลข 3 เมนู Download ZIP"><figcaption>เลข 2 และ 3</figcaption></figure>
</div>

<div class="credit">มีไฟล์คอร์สแล้ว ข้ามหน้านี้ · ดาวน์โหลดเสร็จ แตกไฟล์ ZIP แล้วทำหน้าถัดไป</div>

---

## กิจกรรม 3 (1/4) เปิดแอปส่งต่อ ตรวจคู่ reTerminal

<p style="font-size:.64em;margin:.1em 0"><b>ก่อนเริ่ม</b> ไม่มีไฟล์คอร์ส: ทำหน้าก่อน · เทอร์มินัลในโฟลเดอร์ (Python 3): Mac ใช้เมนูคลิกขวา <b>New Terminal at Folder</b> · Windows พิมพ์ <code>cmd</code> ในช่องที่อยู่</p>

<div class="play sgl"><ol class="steps" style="counter-reset:st 0">
<li><span>ใน <b>Finder</b> หรือ <b>File Explorer</b> คัดลอก <code>sessions/s12-mobile-app/app-template/</code> เป็น <code>my-app</code></span></li>
<li><span>ใน <b>Scene</b> แผง <b>ต่อบอร์ด</b> จดบรรทัด <b>WebSocket:</b> ใต้กล่อง 5 บรรทัด</span></li>
<li><span>ใน <b>แอป VS Code</b> เปิด <code>my-app/app.js</code> แก้ <code>url</code> ของ <code>scene:</code> ตามขั้น 2 แล้วบันทึก</span></li>
<li><span>ใน <b>เทอร์มินัล</b> ที่โฟลเดอร์ <code>my-app</code> พิมพ์ <code>python3 -m http.server 8000</code> (Windows: <code>py -m http.server 8000</code>)</span></li>
<li><span>ใน <b>Chrome</b> เปิด <code>http://localhost:8000/?mode=scene&amp;prefix=&lt;คำนำหน้า&gt;&amp;device=eva-07&amp;ret=ret-07</code> เปิดค้างไว้</span></li>
<li><span>ใน <b>Scene</b> (โค้ชสาธิต) จับคู่ reTerminal ด้วยโปรแกรม 2 บรรทัด บทบาท <b>ผู้ควบคุม</b> ติ๊ก <code>&lt;PREFIX&gt;gateway/status</code> และหัวข้อคำสั่ง</span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r5-st-relay-01.webp" alt="เลข 1 โฟลเดอร์ app-template"><figcaption>เลข 1: app-template (ภาพ: GitHub)</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-relay-02.webp" alt="เลข 2 บรรทัด WebSocket"><figcaption>เลข 2: WebSocket</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-relay-03.webp" alt="เลข 3 ไฟล์ app.js"><figcaption>เลข 3: app.js</figcaption></figure>
<figure><img src="img/steps/s11/s11-r6-term-04.webp" alt="เลข 4 คำสั่ง python3 -m http.server 8000 ในเทอร์มินัล"><figcaption>เลข 4</figcaption></figure>
<figure><img src="img/steps/s11/s11-r6-chrome-addr-05.webp" alt="เลข 5 ช่องที่อยู่ของ Chrome"><figcaption>เลข 5</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-relay-06.webp" alt="เลข 6 บทบาท ผู้ควบคุม (ในภาพติ๊กหัวข้ออื่น ให้ติ๊กตามขั้น 6)"><figcaption>เลข 6: บทบาท</figcaption></figure>
</div>

---

## กิจกรรม 3 (1/4) เปิดหน้าแอปส่งต่อ แล้วตรวจการจับคู่ reTerminal (ต่อ)

<div class="shot"><img src="img/steps/s11/s11-r6-app-header.webp" alt="ป้ายหัวแอป จุด A ส่งต่อให้ reTerminal เปิด" style="max-height:230px"></div>
<div class="credit">ภาพหัวแอปบนโน้ตบุ๊ก A คือป้าย <b>ส่งต่อให้ reTerminal</b> (ภาพจับคู่ขั้น 6 ติ๊กหัวข้ออื่น ให้ติ๊กตามข้อความ)</div>

<div class="see"><b>ควรเห็น</b> ป้ายบนหัวแอปเขียน <b>ส่งต่อให้ reTerminal: เปิด</b> (โค้ชสาธิต) ชื่อ reTerminal และ Eva Kit อยู่ในรายการบอร์ดพร้อมกัน</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ป้ายเขียน <b>ปิด</b> ตรวจว่า <code>http.server</code> ยังรันอยู่ และ <code>url</code> ตรงกับบรรทัด <b>WebSocket:</b> ติ๊กหัวข้อไม่ครบ reTerminal จะถูกตัดตอนกดสั่ง ให้จับคู่ใหม่</div>

---


## กิจกรรม 3 (2/4) ลงจอฐานบน reTerminal ก่อนต่อ Eva

<p style="font-size:.64em;margin:.1em 0">ถ้าจับคู่ IDE กับ reTerminal แล้ว (คาบ 6) ข้ามขั้น 8–12 ถ้าขั้น 6 ขึ้นกล่อง <b>แทนที่โค้ดในตัวแก้ไข?</b> กดปุ่มม่วง</p>

<div class="play sgl"><ol class="steps" style="counter-reset:st 0">
<li><span>ใน <b>BENTO IDE</b> หน้า <b>Welcome</b> กดการ์ด <b>BENTO RPi (reTerminal)</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>✕</b> ปิดหน้าต่าง</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ช่องค้น พิมพ์ <a href="https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic" target="_blank"><code>hmi-elder-care-scene-basic</code></a></span></li>
<li><span>ใน <b>BENTO IDE</b> กดการ์ดตัวอย่าง</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Open in Python</b></span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r5-base-01.webp" alt="เลข 1 การ์ด BENTO RPi"><figcaption>เลข 1: การ์ด BENTO RPi</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-base-02.webp" alt="เลข 2 ปุ่มปิดหน้าต่าง"><figcaption>เลข 2: ปุ่มปิดหน้าต่าง</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-base-03.webp" alt="เลข 3 ปุ่ม Examples"><figcaption>เลข 3: ปุ่ม Examples</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-base-04.webp" alt="เลข 4 ช่องค้นตัวอย่าง"><figcaption>เลข 4: ช่องค้นตัวอย่าง</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-base-05.webp" alt="เลข 5 การ์ดตัวอย่าง"><figcaption>เลข 5: การ์ดตัวอย่าง</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-base-06.webp" alt="เลข 6 ปุ่ม Open in Python"><figcaption>เลข 6: ปุ่ม Open in Python</figcaption></figure>
</div>

---

## กิจกรรม 3 (2/4) ลงจอฐานบน reTerminal ก่อนต่อ Eva (ต่อ)

<div class="play sgl"><ol class="steps" style="counter-reset:st 6">
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b></span></li>
<li><span>ที่จอ <b>reTerminal</b> เปิด <b>Settings</b> › <b>BENTO IDE</b></span></li>
<li><span>ที่จอ <b>reTerminal</b> พิมพ์ PIN จากการ์ดใน IDE ลงช่อง <b>PIN from BENTO IDE</b></span></li>
<li><span>ที่จอ <b>reTerminal</b> ช่อง <b>Enter your BENTO PIN</b> พิมพ์ BENTO PIN ของเครื่อง (โค้ชบอก)</span></li>
<li><span>ที่จอ <b>reTerminal</b> แตะ <b>OK</b></span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r5-base-07.webp" alt="เลข 7 ปุ่ม Program to Device"><figcaption>เลข 7: ปุ่ม Program to Device</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-base-08.webp" alt="เลข 8 เมนู BENTO IDE บน reTerminal"><figcaption>เลข 8: เมนู BENTO IDE บน reTerminal</figcaption></figure>
<figure><img src="img/steps/s11/s11-r6-base-pin-card.webp" alt="จุด A การ์ด PIN ใน IDE (ปิดทึบ)"><figcaption>A: การ์ด PIN ใน IDE (ปิดทึบ)</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-base-09b.webp" alt="เลข 9 ช่อง PIN บน reTerminal"><figcaption>เลข 9: ช่อง PIN บน reTerminal</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-base-10.webp" alt="เลข 10 ช่อง BENTO PIN"><figcaption>เลข 10: ช่อง BENTO PIN</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-base-11.webp" alt="เลข 11 ปุ่ม OK"><figcaption>เลข 11: ปุ่ม OK</figcaption></figure>
</div>

---

## กิจกรรม 3 (2/4) ลงจอฐานบน reTerminal ก่อนต่อ Eva (ต่อ 2)

<div class="play sgl"><ol class="steps" style="counter-reset:st 11">
<li><span>ใน <b>BENTO IDE</b> การ์ด <b>Is this your board?</b> กด <b>Yes</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b></span></li>
</ol></div>
<div class="sg">
<figure><img src="img/steps/s11/s11-r5-base-12.webp" alt="เลข 12 ปุ่ม Yes"><figcaption>เลข 12: ปุ่ม Yes</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-base-13.webp" alt="เลข 13 ปุ่ม OK"><figcaption>เลข 13: ปุ่ม OK</figcaption></figure>
</div>

---

## กิจกรรม 3 (2/4) ลงจอฐานบน reTerminal ก่อนต่อ Eva (ต่อ)

<div class="shot"><img src="img/course/rt_board_hmi-elder-care-scene-basic.webp" alt="จอ reTerminal ตัวอย่างบ้านพักผู้สูงอายุ มีปุ่มรับทราบเตือน ป้าย SIM" style="max-height:270px"></div>

<div class="see"><b>ควรเห็น</b> TERMINAL ไม่มี <code>Traceback</code> จอ reTerminal ขึ้นตามภาพ ป้ายมุมล่างซ้าย <b>SIM  จับคู่ BENTO IDE ใน Scene</b></div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> บอร์ดมีปัญหา: กด <b>Run on Emulator</b> แล้วทำต่อหน้าถัดไปได้</div>

---


## กิจกรรม 3 (3/4) วางโค้ดรับค่า Eva Kit เหนือ while True

<div class="play sgl"><ol class="steps" style="counter-reset:st 0">
<li><span>ใน <b>เบราว์เซอร์</b> เปิดลิงก์ <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/examples/s11_reterminal_eva_link.py" target="_blank" style="text-decoration:underline"><code>s11_reterminal_eva_link.py</code></a> (GitHub ของคอร์ส คาบ 11 โฟลเดอร์ <b>examples</b>) กดไอคอน <b>Copy raw file</b></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกต้นบรรทัด <code>while True:</code> ของลูปหลัก (ใกล้ท้ายไฟล์ นอกส่วนของ HMI Studio)</span></li>
<li><span>ใน <b>BENTO IDE</b> แป้น <b>Enter</b> ให้มีบรรทัดว่างด้านบน แล้ววางเคอร์เซอร์ที่บรรทัดว่างนั้น</span></li>
<li><span>ใน <b>BENTO IDE</b> Cmd+V (Windows: Ctrl+V) วางทั้งไฟล์จากขั้น 1 ในบรรทัดว่าง (แทรก ไม่ทับบรรทัดเดิม) เช็ก: หัวไฟล์ link อยู่เหนือ <code>while True:</code></span></li>
<li><span>ใน <b>BENTO IDE</b> แก้ <code>ret-07</code> สามบรรทัด (บรรทัด 14–16 ของไฟล์ link หลังวางคือ 1279–1281) เป็นชื่อ reTerminal ของเรา</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าเปลี่ยน <code>VALUE_KEY</code> แก้ <code>d.get("level")</code> (บรรทัด 41 ของไฟล์ link) ให้ตรง</span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r5-st-link-01.webp" alt="เลข 1 ปุ่มคัดลอกไฟล์บน GitHub"><figcaption>เลข 1: ปุ่มคัดลอกไฟล์บน GitHub</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-link-02.webp" alt="เลข 2 เลข 3 บรรทัด while True"><figcaption>เลข 2 เลข 3: บรรทัด while True</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-link-04.webp" alt="เลข 4 หัวไฟล์ link ที่วางแล้ว"><figcaption>เลข 4: หัวไฟล์ link ที่วางแล้ว (ในภาพเริ่มที่บรรทัด 1266)</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-link-05.webp" alt="เลข 5 สามบรรทัด T_EVA"><figcaption>เลข 5: สามบรรทัด T_EVA (บรรทัด 1279–1281)</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-link-06.webp" alt="เลข 6 บรรทัด d.get level"><figcaption>เลข 6: บรรทัด d.get level</figcaption></figure>
</div>

---

## กิจกรรม 3 (3/4) วางโค้ดรับค่า Eva Kit เหนือ while True (ต่อ)

<div class="shot"><img src="img/course/s10-f1-emu.webp" alt="IDE และ Emulator เลข 1 หัวไฟล์ link เลข 2 ป้าย Eva เลข 3 ปุ่ม F1" style="max-height:290px"></div>
<div class="dots">

① ไฟล์ link (ขึ้นต้นด้วย `T_EVA = PREFIX + "dev/ret-07/in/eva"`) อยู่ในโค้ดเหนือ `while True:` → รับหัวข้อของ Eva
② `eva_lbl = label(...)` → ป้าย Eva บนจอ (ภาพนี้ยังไม่มีลิงก์ จึงขึ้น "ไม่ได้ส่ง ไม่มีลิงก์")
③ `F1 = gpio.button(0)` → ปุ่ม **F1** ส่งรับทราบ

</div>

<div class="see"><b>ควรเห็น</b> หัวไฟล์ link อยู่เหนือ <code>while True:</code> และไม่มีบรรทัดแดงใน IDE</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> วางผิดที่ (ในช่วงที่ HMI Studio เขียน) โค้ดหายตอนเปิดโปรเจกต์ซ้ำ ให้วางใหม่เหนือ <code>while True:</code> ของลูปหลักเท่านั้น</div>

---


## กิจกรรม 3 (4/4) ลงบอร์ด reTerminal แล้วดูโค้ชสาธิตรับค่าจาก Eva Kit

<div class="play sgl"><ol class="steps" style="counter-reset:st 0">
<li><span>ใน <b>Scene</b> แผง <b>ต่อบอร์ด</b> กดไอคอน <b>คัดลอก</b> ของกล่อง 5 บรรทัด</span></li>
<li><span>ใน <b>BENTO IDE</b> ลากเลือกบรรทัด 1–6 (<code>SCENE_IP = ""</code> ถึง <code>PREFIX = "…"</code>)</span></li>
<li><span>ใน <b>BENTO IDE</b> Cmd+V (Windows: Ctrl+V) วาง 5 บรรทัดจากขั้น 1 ทับ เช็ก: บรรทัด 1 ขึ้นต้น <code>BROKER =</code> และมี <code>PREFIX</code> บรรทัดเดียว</span></li>
<li><span>ใน <b>BENTO IDE</b> แก้ <code>EVA_XY</code> ให้ป้าย Eva อยู่ที่ว่าง (เครื่องจักร <code>(640, 130)</code>, บ้านพักผู้สูงอายุ <code>(280, 14)</code>)</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> ลง reTerminal (บอร์ดมีปัญหา: <b>Run on Emulator</b>)</span></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b></span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r8-xy-01.webp" alt="เลข 1 ไอคอนคัดลอก ระบบบ้านพักผู้สูงอายุ (elder/) IP ปิดทึบ คำนำหน้าของคุณตามโปรเจกต์ทีม"><figcaption>เลข 1: ไอคอนคัดลอก ระบบบ้านพักผู้สูงอายุ (elder/) IP ปิดทึบ คำนำหน้าของคุณตามโปรเจกต์ทีม</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-xy-02.webp" alt="เลข 2 บรรทัด 1–6 ที่เลือก"><figcaption>เลข 2: บรรทัด 1–6 ที่เลือก</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-xy-03.webp" alt="เลข 3 5 บรรทัดที่วางแล้ว PREFIX elder/ IP ปิดทึบ"><figcaption>เลข 3: 5 บรรทัดที่วางแล้ว PREFIX elder/ IP ปิดทึบ</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-xy-04.webp" alt="เลข 4 บรรทัด EVA_XY"><figcaption>เลข 4: บรรทัด EVA_XY</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-xy-05.webp" alt="เลข 5 ปุ่ม Program to Device (PREFIX elder/ IP ปิดทึบ)"><figcaption>เลข 5: ปุ่ม Program to Device (PREFIX elder/ IP ปิดทึบ)</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-xy-06.webp" alt="เลข 6 ปุ่ม OK"><figcaption>เลข 6: ปุ่ม OK</figcaption></figure>
</div>

---

## กิจกรรม 3 (4/4) ลงบอร์ด reTerminal แล้วดูโค้ชสาธิตรับค่าจาก Eva Kit (ต่อ)

<div class="play sgl"><ol class="steps" style="counter-reset:st 6">
<li><span>ที่บอร์ด <b>reTerminal</b> กดปุ่ม <b>F1</b> ป้าย Eva ขึ้น "ส่งรับทราบ Eva #…" (ยังไม่ต่อ Scene หรือใน Emulator ขึ้น "Eva: ไม่ได้ส่ง ไม่มีลิงก์")</span></li>
<li><span>(โค้ชสาธิต) ที่บอร์ด <b>Eva Kit</b> หมุนลูกบิดถึงอันตราย (85 ขึ้นไป)</span></li>
<li><span>(โค้ชสาธิต) ที่บอร์ด <b>reTerminal</b> กดปุ่ม <b>F1</b></span></li>
</ol></div>
<div class="sg">
<figure><img src="img/steps/s11/s11-r5-xy-07.webp" alt="เลข 7 ปุ่ม F1 (ภาพจาก Emulator)"><figcaption>เลข 7: ปุ่ม F1 (ภาพจาก Emulator)</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-xy-08.webp" alt="เลข 8 ลูกบิดเกิน 85 (ภาพจาก Emulator)"><figcaption>เลข 8: ลูกบิดเกิน 85 (ภาพจาก Emulator)</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-xy-09.webp" alt="เลข 9 ปุ่ม F1 (ภาพจาก Emulator)"><figcaption>เลข 9: ปุ่ม F1 (ภาพจาก Emulator)</figcaption></figure>
</div>

---

## กิจกรรม 3 (4/4) ลงบอร์ด reTerminal แล้วดูโค้ชสาธิตรับค่าจาก Eva Kit (ต่อ 2)

<div class="shot"><img src="img/course/s10-f1-emu.webp" alt="BENTO Emulator reTerminal หัวไฟล์ link ป้าย Eva: ไม่ได้ส่ง ไม่มีลิงก์ และปุ่ม F1" style="max-height:230px"></div>

<div class="see"><b>ควรเห็น</b> <b>ผ่านเมื่อ</b> กด F1 แล้วป้ายขึ้น "ส่งรับทราบ Eva #…" (ไม่มีลิงก์: ขึ้นตามภาพ จาก Emulator) และไฟล์ link ไม่มีบรรทัดแดง <b>โค้ชสาธิต:</b> ป้าย Eva เปลี่ยนตามค่า กด F1 แล้ว Eva ขึ้น "อันตราย (รับทราบแล้ว)" แผงข้อความมี <code>out/cmd</code> → <code>cmd</code> → <code>ack</code> → <code>in/ack</code> ที่ <code>id</code> ตรงกัน</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ป้าย Eva ไม่ขยับ: หน้าแอปส่งต่อปิด หรือ topic สะกดไม่ตรง หลุดตอนแตะ: ให้ใช้ <code>…/ret-07/out/cmd</code></div>

---


<!-- emu-ok: ภารกิจของ Scene ตัดสินบน Emulator เท่านั้น -->
## กิจกรรม 4 ตรวจซ้ำด้วยภารกิจของ Scene หลังรวมระบบ

<p style="font-size:.64em;margin:.1em 0"><b>เป้า</b> รวมระบบแล้วภารกิจของสายยังผ่าน และผลตรวจ 13 ข้อไม่แย่กว่าคาบ 10 <b>ภารกิจตัดสินบน Emulator เท่านั้น</b> ไม่ใช้บอร์ดจริง</p>

<div class="play sgl"><ol class="steps" style="counter-reset:st 0">
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Welcome</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กดการ์ด <b>BENTO RPi (reTerminal)</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>✕</b> ปิดหน้าต่าง</span></li>
<li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือบน กด <b>Examples</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ช่องค้น พิมพ์ <a href="https://ide.bentoedge.com/?example=hmi-pos-scene-basic" target="_blank"><code>hmi-pos-scene-basic</code></a> (หรือตัวอย่างภารกิจของสายเรา)</span></li>
<li><span>ใน <b>BENTO IDE</b> กดการ์ดตัวอย่าง <code>hmi-pos-scene-basic</code> (หัวการ์ด <b>Smart HMI: ร้านกาแฟสาขา…</b>)</span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r5-st-eva-01.webp" alt="เลข 1 ปุ่ม Welcome"><figcaption>เลข 1: ปุ่ม Welcome</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-rt-02.webp" alt="เลข 2 การ์ด BENTO RPi (reTerminal)"><figcaption>เลข 2: การ์ด BENTO RPi (reTerminal)</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-rt-03.webp" alt="เลข 3 ปุ่มปิดหน้าต่าง"><figcaption>เลข 3: ปุ่มปิดหน้าต่าง</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-eva-04.webp" alt="เลข 4 ปุ่ม Examples"><figcaption>เลข 4: ปุ่ม Examples</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-mis-05.webp" alt="เลข 5 ช่องค้นตัวอย่าง"><figcaption>เลข 5: ช่องค้นตัวอย่าง</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-mis-06.webp" alt="เลข 6 การ์ดตัวอย่าง ร้านกาแฟสาขา"><figcaption>เลข 6: การ์ดตัวอย่าง ร้านกาแฟสาขา</figcaption></figure>
</div>

---

<!-- emu-ok: ภารกิจของ Scene ตัดสินบน Emulator เท่านั้น -->
## กิจกรรม 4 ตรวจซ้ำด้วยภารกิจของ Scene หลังรวมระบบ (ต่อ)

<div class="play sgl"><ol class="steps" style="counter-reset:st 6">
<li><span>ใน <b>BENTO IDE</b> กด <b>Open in Python</b></span></li>
<li><span>ใน <b>Scene</b> ระบบร้านกาแฟสาขาเปิดอยู่ ถ้า Scene แชร์ให้บอร์ดอยู่แล้ว ไม่ต้องเปลี่ยนการเชื่อมต่อ จับคู่ได้เลย ถ้ายังไม่แชร์ ให้ตั้งเป็น <b>เครื่องนี้เท่านั้น</b> ก่อน › กด <b>จับคู่ BENTO IDE</b> › กด <b>คัดลอก</b> ที่แถว <b>IDE บนเครื่องนี้</b> (BENTO IDE จำการจับคู่ครั้งล่าสุดเท่านั้น เปลี่ยนไปใช้อีกระบบ หรือกลับมาจากระบบอื่นที่จับคู่ไว้ ให้จับคู่ใหม่ · Scene ต้องเปิดระบบตรงกับตัวอย่าง)</span></li>
<li><span>ใน <b>BENTO IDE</b> ปุ่ม <b>BENTO Scene</b> › วางในช่อง <b>ข้อความ QR</b> › <b>จับคู่ · Pair</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ดูบรรทัด 1 ยังเป็น <code>SCENE_IP = ""</code> ไม่ต้องแก้</span></li>
<li><span>ใน <b>BENTO IDE</b> ไม่ต้องวาง 5 บรรทัด IDE ใส่ที่อยู่และพอร์ตให้เองตอนกด <b>Run on Emulator</b></span></li>
<li><span>ใน <b>BENTO IDE</b> เหนือช่องโค้ด กด <b>Run on Emulator</b></span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r8-mis-07.webp" alt="เลข 7 ปุ่ม Open in Python"><figcaption>เลข 7: ปุ่ม Open in Python</figcaption></figure>
<figure><img src="img/course/s01-pair-scene.webp" alt="เลข 8 หน้าต่างจับคู่ BENTO IDE ของ Scene"><figcaption>เลข 8: หน้าต่าง จับคู่ BENTO IDE และปุ่ม คัดลอก</figcaption></figure>
<figure><img src="img/course/s01-pair-ide.webp" alt="เลข 9 การ์ดเชื่อมต่อ BENTO Scene ใน IDE หลังจับคู่แล้ว"><figcaption>เลข 9: การ์ด เชื่อมต่อ BENTO Scene หลังจับคู่</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-mis-10.webp" alt="เลข 10 บรรทัดบนสุดของโค้ด บรรทัด 1 เป็น SCENE_IP ว่าง"><figcaption>เลข 10: บรรทัดบนสุดของโค้ด</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-mis-11.webp" alt="เลข 11 บรรทัดบนสุดของโค้ด (ภาพนี้ถ่ายตอนยังวาง 5 บรรทัด ตอนนี้ปล่อย SCENE_IP ว่างไว้)"><figcaption>เลข 11: ภาพถ่ายตอนยังวาง 5 บรรทัด ตอนนี้ปล่อยว่างไว้</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-mis-12.webp" alt="เลข 12 ปุ่ม Run on Emulator ไฟล์ร้านกาแฟสาขาเปิดอยู่"><figcaption>เลข 12: ปุ่ม Run on Emulator ไฟล์ร้านกาแฟสาขาเปิดอยู่</figcaption></figure>
</div>

---

## กิจกรรม 4 ตรวจซ้ำด้วยภารกิจของ Scene หลังรวมระบบ (ต่อ 2)

<div class="play sgl"><ol class="steps" style="counter-reset:st 12">
<li><span>ใน <b>Scene</b> แผงล่างขวา กดแท็บ <b>ภารกิจ</b></span></li>
<li><span>ใน <b>Scene</b> กด <b>เริ่ม</b> ที่ภารกิจของสาย (ถ้าขึ้น <b>ใช้ ×N</b> ให้กดก่อน)</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Download .py</b> (ไอคอนไฟล์ลูกศรลง) ได้ไฟล์ reTerminal (ไฟล์ Eva Kit ดาวน์โหลดแล้วในกิจกรรม 2 (4/4) ขั้น 11)</span></li>
<li><span>ใน <b>Scene</b> แถบบน กด <b>ไฟล์</b></span></li>
<li><span>ใน <b>Scene</b> เมนู เลือก <b>ตรวจ BENTO App ตามมาตรฐาน…</b></span></li>
<li><span>ใน <b>Scene</b> หน้าต่างเลือกไฟล์ ที่โฟลเดอร์ <b>Downloads</b> คลิกไฟล์ที่ <b>Modified</b> ใหม่สุด (ไฟล์ reTerminal จากขั้น 15 ชื่อ <code>main (1).py</code> เพราะ <code>main.py</code> ที่เก่ากว่าคือไฟล์ Eva Kit)</span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r8-mis-13.webp" alt="เลข 13 แท็บ ภารกิจ"><figcaption>เลข 13: แท็บ ภารกิจ</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-mis-14.webp" alt="เลข 14 ปุ่ม เริ่ม"><figcaption>เลข 14: ปุ่ม เริ่ม</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-mis-15.webp" alt="เลข 15 ปุ่ม Download .py"><figcaption>เลข 15: ปุ่ม Download .py</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-mis-16.webp" alt="เลข 16 ปุ่ม ไฟล์"><figcaption>เลข 16: ปุ่ม ไฟล์</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-mis-17.webp" alt="เลข 17 ตรวจ BENTO App"><figcaption>เลข 17: ตรวจ BENTO App</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-mis2-18.webp" alt="เลข 18 แถวไฟล์ main (1).py ใหม่สุด ในโฟลเดอร์ Downloads"><figcaption>เลข 18: แถวไฟล์ main (1).py ใหม่สุด ในโฟลเดอร์ Downloads</figcaption></figure>
</div>

---

## กิจกรรม 4 ตรวจซ้ำด้วยภารกิจของ Scene หลังรวมระบบ (ต่อ 3)

<div class="play sgl"><ol class="steps" style="counter-reset:st 18">
<li><span>ใน <b>Scene</b> หน้าต่างเลือกไฟล์ มุมขวาล่าง กด <b>Open</b></span></li>
<li><span>ใน <b>Scene</b> อ่านหัวรายงาน ต้องขึ้นชื่อไฟล์จากขั้น 18 (ในภาพ <code>main (1).py</code>) (ไฟล์ Eva Kit: ทำขั้น 16–20 ซ้ำ ขั้น 18 ใช้ <code>main.py</code>) ไฟล์ตัวอย่าง <code>hmi-pos-scene-basic</code> หลังขั้น 11 ขึ้น <b>ยังไม่ผ่าน</b> 3 ข้อ: ข้อ 1 เพราะบรรทัด 2 และ 4 ใส่ตัวแปร <code>SCENE_IP</code> แต่ตัวตรวจต้องการข้อความในเครื่องหมายคำพูด (จับคู่แล้ว IDE ใส่ที่อยู่ให้ตอนรัน จึงไม่ต้องแก้) ข้อ 2 เพราะบรรทัด 832 ต่อชื่อหัวข้อด้วยตัวแปร <code>PREFIX + n</code> ตัวตรวจจึงไม่รู้ชื่อจริง (ข้อนี้ยกเว้นได้ เขียนเหตุผลลงใบงาน) ข้อ 7 เพราะบรรทัด 74 ส่ง <code>username=</code> และ <code>password=</code> แบบระบุชื่อ ซึ่งบางบอร์ดไม่รับ</span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s11/s11-r8-mis2-19.webp" alt="เลข 19 ปุ่ม Open"><figcaption>เลข 19: ปุ่ม Open</figcaption></figure>
<figure style="grid-column:span 2"><img src="img/steps/s11/s11-r8-mis2-20.webp" alt="เลข 20 หัวรายงาน main (1).py ระบบ pos ยังไม่ผ่าน (ภาพจากรุ่นก่อน ขึ้น FAIL เฉพาะข้อ 2 และ 7)" style="height:340px"><figcaption>เลข 20: หัวรายงาน main (1).py ระบบ pos ยังไม่ผ่าน (ภาพจากรุ่นก่อน ขึ้น FAIL เฉพาะข้อ 2 และ 7)</figcaption></figure>
</div>

---

## กิจกรรม 4 ตรวจซ้ำด้วยภารกิจของ Scene หลังรวมระบบ (ต่อ)

<div class="see"><b>ควรเห็น</b> การ์ดภารกิจขึ้นผลพร้อมเหตุผล <b>ยังตัดสินไม่ได้</b> ไม่ใช่ ไม่ผ่าน กด <b>เริ่ม</b> ใหม่ <b>ผ่านเมื่อ</b> สิ่งที่เราแก้ไม่ทำให้มีข้อที่ไม่ผ่านเพิ่ม ไฟล์ที่ยังไม่แก้ก็ไม่ผ่านบางข้ออยู่แล้ว: <b>reTerminal</b> (<code>hmi-pos-scene-basic</code>) ข้อ 1, 2, 7 ตามขั้น 20 · <b>Eva Kit</b> (วาง 5 บรรทัดแล้ว เปิดระบบ <b>บ้านพักผู้สูงอายุ</b>) ข้อ 2 ชื่อ topic เป็นตัวแปร ข้อ 7 ส่ง <code>username=</code> <code>password=</code> แบบระบุชื่อ ข้อ 8 บล็อก <code># SECURITY:</code> ไม่มีข้อความของระบบนี้ ส่วนข้อ 1 และ 6 ต้องผ่าน จดข้อที่ไม่ผ่านและเหตุผลลงใบงาน</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ① เคยผ่านแต่ตอนนี้ไม่ผ่าน มักเพราะลูปช้าจนอ่าน MQTT ไม่ทัน เรียก <code>listen()</code> หลัง subscribe ทุกครั้ง ② ข้อ 2 FAIL แปลว่าตัวตรวจอ่านชื่อ topic ไม่ออก ชื่อต้องเป็น <code>PREFIX + "ข้อความในเครื่องหมายคำพูด"</code> ถ้าต่อด้วยตัวแปร (เช่น <code>PREFIX + n</code>) หรือไม่ขึ้นต้นด้วย <code>PREFIX</code> จะ FAIL ตัวอย่างที่ยังไม่แก้ก็ขึ้นแบบนี้ได้ ③ ข้อ 5 ไม่ผ่าน ให้อ่านเหตุผลใต้ข้อ: ไม่มีข้อความ "ยังไม่มีข้อมูล / No data yet" หรือโค้ดส่ง <code>gateway/status</code> ได้ก่อนได้รับข้อมูลแรก</div>

<div class="shot"><img src="img/guide/hmi_check_fixed.webp" alt="รายงานตรวจ BENTO App ตามมาตรฐาน 13 ข้อ มีแถว PASS และ FAIL" style="max-height:230px"></div>

---

## งานรวม (1/2) สาธิตต้นแบบ v0: เตรียมแล้วทำให้เกิดเหตุ 2 ทาง

<div class="play">
<div>
<div class="shot"><img src="img/steps/s11/s11-r5-p29-gap.webp" alt="Scene แผงช่าง เลข 1 แผงข้อความ MQTT เลข 2 เหตุขัดข้องม่านแสงถูกบังขณะแท่นอัดลงที่กดแล้ว" style="max-height:300px"></div>
<div class="credit">สาธิต 2 นาที เปิดแผงข้อความ MQTT ไว้ตลอด ภาพจาก BENTO Scene ฉากตัวอย่างที่ไม่มีบอร์ดต่อ เลข 1 และ 2 ตรงกับข้อ 1 และ 2 ข้อ 3–4 อยู่หน้าถัดไป เส้นทางทั้งหมดดูผังในหน้า "สัญญาหัวข้อของ v0: ทุกสายรูปเดียวกัน"</div>
</div>
<div>
<p style="font-size:.74em;margin:.1em 0"><b>เป้า</b> ให้โค้ชเห็นภายใน 2 นาทีว่าข้อมูลวิ่งครบวงของหน้างาน</p>
<ol class="steps">
<li><span>ก่อนจับเวลา: Scene เดิน, reTerminal LIVE, Eva LIVE (สองชื่อในรายการบอร์ด), หน้าแอปส่งต่อ <b>เปิด</b>, แผงข้อความ MQTT เปิดไว้</span></li>
<li><span>ใน <b>Scene</b> แผง <b>เหตุขัดข้อง</b> กดเหตุที่เห็นผลเร็ว (เช่น ม่านแสง)</span></li>
<li><span>ที่บอร์ด <b>Eva Kit</b> หมุนลูกบิดจนอันตราย</span></li>
<li><span>บนจอ reTerminal แตะรับทราบของ Scene</span></li>
<li><span>ที่ <b>reTerminal</b> กดปุ่ม <b>F1</b> รับทราบเหตุของ Eva</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> reTerminal แสดงทั้งสองเหตุ แผงข้อความมีแถว <code>ack</code> จาก Eva</div>
<div class="hasb"><b>ไม่มีบอร์ด:</b> ทำเหตุในแผง <b>เหตุขัดข้อง</b> แล้วดูผลบน Scene กับ Emulator (PSoC Edge Eval Kit และ BENTO RPi (reTerminal)) แล้วชี้ 6 ขั้นบนผังว่าวิ่งผ่านหัวข้อไหน</div>
</div>
</div>

---

## งานรวม (1/2) สาธิตต้นแบบ v0: เตรียมแล้วทำให้เกิดเหตุ 2 ทาง (ต่อ)

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ใช้เวลาเกิน 2 นาที ให้ซ้อมคนเดียวอีกรอบแล้วดูว่าขั้นไหนช้า เหตุที่ค่อย ๆ ไต่ขึ้นช้าเกินไป เลือกเหตุที่เห็นผลเร็ว</div>

<div class="sg">
<figure><img src="img/steps/s11/s11-r5-st-demo-03.webp" alt="เลข 3 ลูกบิด Eva (ภาพจาก Emulator)"><figcaption>เลข 3: ลูกบิด Eva (ภาพจาก Emulator)</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-st-demo-04.webp" alt="เลข 4 ปุ่มรับทราบบนจอ reTerminal"><figcaption>เลข 4: ปุ่มรับทราบบนจอ reTerminal</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-st-demo-05.webp" alt="เลข 5 ปุ่ม F1 ของ reTerminal (ภาพจาก Emulator)"><figcaption>เลข 5: ปุ่ม F1 ของ reTerminal (ภาพจาก Emulator)</figcaption></figure>
</div>


---

## งานรวม (2/2) ต้นแบบ v0: ตัดสาย รีเซ็ต แล้วชี้เส้นทาง

<div class="play">
<div>
<div class="shot"><img src="img/guide/rb_eva_local_03.webp" alt="บอร์ดสองตัวขึ้นในรายการพร้อมกัน" style="max-height:170px"></div>
<div class="credit">สาธิต 2 นาที เปิดแผงข้อความ MQTT ไว้ตลอด ภาพจาก BENTO Scene</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 5">
<li><span>ใน <b>Chrome</b> ปิดแท็บหน้าแอปส่งต่อ 10 วินาที ป้าย Eva บน reTerminal ขึ้น <b>Eva: ข้อมูลขาด</b> (ไม่ใช่ปกติ และไม่ใช่ 0)</span></li>
<li><span>ใน <b>Chrome</b> เปิดแท็บกลับ (Cmd+Shift+T, Windows Ctrl+Shift+T) ป้าย Eva กลับมา</span></li>
<li><span>ใน <b>Scene</b> กด <b>รีเซ็ตระบบ</b> ทุกจอกลับปกติ</span></li>
<li><span>ใน <b>Scene</b> แผงข้อความ MQTT ชี้ในใบงาน dt-4 ว่าแต่ละขั้นวิ่งผ่านหัวข้อไหน</span></li>
</ol>
<div class="boss"><b>ควรเห็น:</b> ป้าย Eva ขึ้น <b>Eva: ข้อมูลขาด</b> แล้วกลับมาเมื่อเปิดแท็บ, <b>ผ่านเมื่อ:</b> ครบทุกขั้นใน 2 นาที (บอร์ดมีปัญหา: ชี้เส้นทางครบบนผัง) และ dt-4 ข้อ 1, 2 และเช็กลิสต์ v0 ข้อ 1, 2, 3, 5</div>
</div>
</div>

---

## งานรวม (2/2) ต้นแบบ v0: ตัดสาย รีเซ็ต แล้วชี้เส้นทาง (ต่อ)

<div class="tip">① ซ้อมคนเดียว 1 รอบพร้อมจับเวลา ② ขั้นไหนพัง บอกได้ว่าพังตรงไหนและเห็นจากแถวไหน ยังนับว่าเข้าใจระบบ ③ ให้เพื่อนสายเดียวกันช่วยดูแผงข้อความระหว่างซ้อม</div>

<div class="sg c4">
<figure><img src="img/steps/s11/s11-r8-demo-06b.webp" alt="เลข 6 ปุ่ม ✕ ท้ายแท็บหน้าแอปส่งต่อ"><figcaption>เลข 6: ปุ่ม ✕ ท้ายแท็บหน้าแอปส่งต่อ</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-demo-07.webp" alt="เลข 7 แท็บหน้าแอปส่งต่อที่เปิดกลับมา"><figcaption>เลข 7: แท็บหน้าแอปส่งต่อที่เปิดกลับมา</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-demo-08.webp" alt="เลข 8 ปุ่ม รีเซ็ตระบบ"><figcaption>เลข 8: ปุ่ม รีเซ็ตระบบ</figcaption></figure>
<figure><img src="img/steps/s11/s11-r8-demo-09.webp" alt="เลข 9 แถวข้อความ (ภาพจากระบบบ้านพักผู้สูงอายุ หัวข้อของคุณต่างกัน)"><figcaption>เลข 9: แถวข้อความ (ภาพจากระบบบ้านพักผู้สูงอายุ หัวข้อของคุณต่างกัน)</figcaption></figure>
</div>

<p style="font-size:.6em;margin:.2em 0">ขั้น 6 ตรงกับภารกิจ <code>stale_gauge</code> <code>stale_not_normal</code> <code>fail_safe_soil</code>, <code>stale_gauge</code> กับ <code>fail_safe_soil</code> ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10, <code>stale_not_normal</code> ของ <code>hmi-healthcare-scene-mid</code> ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10</p>

---

## จอแย่ vs จอดี: เลขค้างที่ไม่บอก กับจอที่บอกว่าค่ายังออกไม่ได้ (LVGL ขั้น 9)

<div class="duo">
<figure><img src="img/steps/s11/s11-r8-pvg-poor.webp" alt="จอ Emulator สองโปรไฟล์ จุด A จอ Eva Kit ขึ้น 25 จุด B จอ reTerminal ขึ้น 100 ไม่มีป้ายบอกสถานะสาย" style="max-height:190px"><figcaption><b>ก่อน</b> จุด A จอ Eva Kit กับ จุด B จอ reTerminal ขึ้นเลขไม่ตรงกัน แต่ไม่มีจอไหนบอกว่าเลขไหนเก่า (ภาพประกอบจากการรัน Emulator สองครั้ง ใช้ตัวอย่างที่ตัดป้ายบอกสายออกสี่อย่าง ไม่ใช่ตัวอย่างต้นฉบับ)</figcaption></figure>
<figure><img src="img/steps/s11/s11-r5-pvg-good.webp" alt="จอ aiot-s12-05-hmi-survives-offline บน Emulator จุด A ป้าย net: offline และตัวนับ ส่งไม่ออก จุด B ป้าย MQTT: ออฟไลน์" style="max-height:190px"><figcaption><b>หลัง</b> <code>aiot-s12-05-hmi-survives-offline</code> จอยังวาดค่าต่อ ป้าย <b>net</b> กับตัวนับ <b>ส่งไม่ออก</b> บอกว่าค่านี้ออกไปแล้วหรือยัง</figcaption></figure>
</div>

---

## จอแย่ vs จอดี: เลขค้างที่ไม่บอก กับจอที่บอกว่าค่ายังออกไม่ได้ (LVGL ขั้น 9) (ต่อ)

<div class="cols">
<div class="c45">
<div class="fig">
<svg viewBox="0 0 560 150" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" role="img" aria-label="ค่าเดียวกันผ่าน Eva Kit ไป reTerminal ไป Scene ทุกจอต้องบอกว่าค่านี้เก่าแค่ไหน ค่าปกติเป็นสีเทา ค่าเก่าเป็นสีส้มพร้อมคำ">
<rect x="10" y="20" width="150" height="90" rx="10" fill="#eceff1" stroke="#90a4ae" stroke-width="3"/><text x="85" y="46" font-size="15" font-weight="700" fill="#37474f" text-anchor="middle">Eva Kit</text><text x="85" y="76" font-size="22" font-weight="700" fill="#455a64" text-anchor="middle">73</text><text x="85" y="98" font-size="12" fill="#78909c" text-anchor="middle">ปกติ สีเทา</text>
<rect x="205" y="20" width="150" height="90" rx="10" fill="#eceff1" stroke="#90a4ae" stroke-width="3"/><text x="280" y="46" font-size="15" font-weight="700" fill="#37474f" text-anchor="middle">reTerminal</text><text x="280" y="76" font-size="22" font-weight="700" fill="#455a64" text-anchor="middle">73</text>
<g><rect x="215" y="84" width="130" height="20" rx="4" fill="#ef6c00"/><text x="280" y="99" font-size="12" font-weight="700" fill="#fff" text-anchor="middle">ข้อมูลขาด</text><animate attributeName="opacity" values="1;.4;1" dur="1.8s" repeatCount="indefinite"/></g>
<rect x="400" y="20" width="150" height="90" rx="10" fill="#eceff1" stroke="#90a4ae" stroke-width="3"/><text x="475" y="46" font-size="15" font-weight="700" fill="#37474f" text-anchor="middle">Scene</text><text x="475" y="76" font-size="22" font-weight="700" fill="#455a64" text-anchor="middle">?</text><text x="475" y="98" font-size="12" fill="#78909c" text-anchor="middle">ชิ้นบอกได้ไหม</text>
<path d="M160 65 H203" stroke="#90a4ae" stroke-width="3"/><path d="M195 58 L205 65 L195 72" fill="none" stroke="#90a4ae" stroke-width="3"/>
<path d="M355 65 H398" stroke="#90a4ae" stroke-width="3"/><path d="M390 58 L400 65 L390 72" fill="none" stroke="#90a4ae" stroke-width="3"/>
<text x="280" y="140" font-size="12" fill="#78909c" text-anchor="middle">ภาพวาดแนวคิด สีเทา = ปกติ สีส้มพร้อมคำ = ผิดปกติ</text>
</svg>
</div>
</div>
<div style="font-size:.7em;line-height:1.35">
<p><b>LVGL ขั้น 9</b> ค่าเดินทาง Eva Kit → reTerminal → Scene ทุกจอต้องบอกได้ว่าค่าที่เห็นยังสดอยู่ไหม ใน <code>ui</code> ทำได้ด้วยป้ายข้อความกับ <code>.color()</code> เปลี่ยนเฉพาะตอนค่าเก่า ห้ามขึ้น 0 ให้ขึ้น "ไม่ทราบ" หรือ "ยังไม่มีข้อมูล / No data yet"</p>
<p><b>ลอง</b> เปิด <a href="https://ide.bentoedge.com/?example=aiot-s12-05-hmi-survives-offline" target="_blank"><code>aiot-s12-05-hmi-survives-offline</code></a> กด <b>Program to Device</b> ลง Eva Kit (บอร์ดมีปัญหา: <b>Run on Emulator</b>) ลากแถบ แล้วอ่านหัวไฟล์ว่าเส้นฟ้ากับเส้นเขียวต่างกันอย่างไร เทียบกับสิ่งที่จดตอนกด Stop ในกิจกรรม 1</p>
</div>
</div>

<div class="shot"><img src="img/steps/s11/s11-r8-crop-pvg-good-offline.webp" alt="จอดีบน Emulator จุด A ป้าย net: offline กับตัวนับ ส่งไม่ออก: 16 จุด B ป้าย MQTT: ออฟไลน์" style="max-height:110px"></div>
<div class="credit">ภาพจาก BENTO Emulator จอดี จุด A บอกว่าค่ายังออกไม่ได้ จุด B บอกว่า MQTT ออฟไลน์</div>


---

## จอแย่ vs จอดี: เลขค้างที่ไม่บอก กับจอที่บอกว่าค่ายังออกไม่ได้ (LVGL ขั้น 9) (ต่อ) (ต่อ)

<div class="think"><b>อันไหนที่โรงงาน/SME ยอมจ่าย เพราะอะไร</b><br>ลองคิดต่อ (ข้อสันนิษฐาน ไม่ใช่ข้อเท็จจริง): ไม่มีใครตัดสินใจจากเลขเก่าโดยไม่รู้ตัว. เห็นด้วยไหม เพราะอะไร</div>

<div class="credit">ภาพจาก BENTO Emulator สีเทาเป็นปกติ สีมีไว้บอกความผิดปกติ ตัวเลขจากผู้ผลิต: ABB (2017) เขียนว่าผู้ควบคุมที่ใช้จอแบบ high-performance HMI มีโอกาสเห็นความผิดปกติก่อนสัญญาณเตือนมากกว่าราว 5 เท่า โดยอ้างงานวิจัยที่ไม่ระบุชื่อ</div>

<div class="shot"><img src="img/steps/s11/s11-r8-crop-pvg-poor-left.webp" alt="จอแย่บน Emulator โปรไฟล์ Eva Kit จุด A เลข 25 ไม่มีป้ายบอกว่าค่าเก่าหรือส่งออกไม่ได้" style="max-height:110px"></div>
<div class="credit">ภาพจาก BENTO Emulator จอแย่ จุด A เลขค้างไม่บอกอะไร</div>


---

## ความสามารถเพิ่มเติม (ไม่บังคับ) และลองต่อเอง

<div class="trio">
<figure><img src="img/ex/hmi-ai-machine-vibration.webp" alt="จอสุขภาพเครื่องจักรจากการสั่น"><figcaption><b>เพิ่มเติม 1</b> <span class="dev eva">Eva เท่านั้น</span> ผล AI ขึ้นป้าย: ส่งไป <code>&lt;PREFIX&gt;device/&lt;รหัส&gt;/ai/inference</code> ตาม <code>ai_payload()</code> เปิดสวิตช์ในตัวจำลองอุปกรณ์ อธิบายแท็ก <b>ลิงก์ยังไม่ยืนยัน</b></figcaption></figure>
<figure><img src="img/ex/aiot-s12-04-heartbeat-and-alert.webp" alt="จอ heartbeat และ alert"><figcaption><b>เพิ่มเติม 2</b> <span class="dev ret">reTerminal</span> รู้เมื่อ Eva เงียบ: ไม่มี telemetry เกิน 15 วินาที ขึ้น "Eva Kit ขาดการติดต่อ" (อิง <code>aiot-s12-04-heartbeat-and-alert</code> และ <code>aiot-s12-05-hmi-survives-offline</code>, บอร์ดมีปัญหา: กด Stop ที่แท็บ Emulator ของ Eva) ภารกิจที่ตรงเรื่องนี้: <code>stale_gauge</code> (ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 โดยตัวอย่างคือ <code>hmi-environment-scene-mid</code>) <code>stale_not_normal</code> (ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 โดยตัวอย่างคือ <code>hmi-healthcare-scene-mid</code>)</figcaption></figure>
<figure><img src="img/ex/aiot-s04-13-confirm-before-acting.webp" alt="จอสั่งของจริงต้องยืนยันก่อน"><figcaption><b>เพิ่มเติม 3</b> คำสั่งที่สอง <code>{"cmd":"set","warn":60,"id":n}</code> พร้อมหน้าต่างยืนยันก่อนส่ง แสดงผลจาก <code>…/ack</code></figcaption></figure>
</div>

<div class="credit">ภาพจาก BENTO Emulator, <a href="https://ide.bentoedge.com/?example=hmi-ai-machine-vibration" target="_blank">hmi-ai-machine-vibration</a>, <a href="https://ide.bentoedge.com/?example=aiot-s12-04-heartbeat-and-alert" target="_blank">aiot-s12-04-heartbeat-and-alert</a>, <a href="https://ide.bentoedge.com/?example=aiot-s04-13-confirm-before-acting" target="_blank">aiot-s04-13-confirm-before-acting</a></div>

---

## ความสามารถเพิ่มเติม (ไม่บังคับ) และลองต่อเอง (ต่อ)

<div class="tip"><b>ลองต่อเอง</b> เปิด <a href="https://ide.bentoedge.com/?example=hmi-appliances-scene-basic" target="_blank"><code>hmi-appliances-scene-basic</code></a> กด <b>Program to Device</b> ลง Eva Kit หรือ reTerminal (บอร์ดมีปัญหา: <b>Run on Emulator</b>) แล้วดูว่าหน้างานเครื่องใช้ไฟฟ้าส่งค่าอะไรเข้า Scene และวางชิ้นของ Eva Kit ไว้ตรงไหนได้บ้าง</div>

<div class="shot"><img src="img/steps/s11/s11-crop-appliances-example.webp" alt="จอตัวอย่าง hmi-appliances-scene-basic หอพัก ห้องซักผ้าและห้อง 101 ไฟ 2045 วัตต์ ตู้น้ำดื่ม RO ปุ่มส่งสถานะ" style="max-height:230px"></div>

<div class="credit">ภาพจาก BENTO IDE: จอของตัวอย่าง <a href="https://ide.bentoedge.com/?example=hmi-appliances-scene-basic" target="_blank">hmi-appliances-scene-basic</a></div>

---

## ผสมจริง + จำลอง ขั้น B และโบรกเกอร์ห้องเรียน broker.bentoedge.com

<div class="quest"><b class="lv">ผสมจริง + จำลอง</b> บอร์ด Eva สั่งอุปกรณ์จำลองของระบบ<br><b>ทำ:</b> ภารกิจกลุ่มเครื่องจักร <code>curtain_stop</code> (ดูผลกับโค้ช) ใช้ Eva Kit สั่งเครื่องจำลองหยุด สายอื่นหาภารกิจที่ Eva สั่งได้ในตารางสนามของฉัน แล้วชี้ว่าอุปกรณ์ไหนในระบบเป็นของจำลอง บอร์ดมีปัญหา: ใช้ Eva Kit ใน Emulator แทน<br><b>ผ่านเมื่อ:</b> ชี้ได้ว่าอุปกรณ์ไหนถูกสั่ง และป้ายอุปกรณ์นั้นยังเป็น <b>จำลอง</b> ขั้นเต็มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/HYBRID_th.md" target="_blank">ผสมจริง + จำลอง</a></div>

<div class="quest"><b class="lv">โบรกเกอร์ห้องเรียน</b> ค่าเริ่มต้นของคาบนี้: Eva Kit และ reTerminal ใช้ broker ของ Scene ที่จับคู่ ไม่ต้องพิมพ์ broker (หน้าแอปคาบ 12 ใช้โหมด <code>class</code> ได้)</div>

<div class="shot"><img src="img/steps/s11/s11-crop-curtain-mission.webp" alt="การ์ดภารกิจ ม่านแสงถูกบัง เครื่องอัดต้องหยุด ขึ้น ผ่าน เลข 2" style="max-height:100px"></div>
<div class="credit">ภาพจาก BENTO Scene ภารกิจ curtain_stop ขึ้นผ่าน</div>


---

## ผสมจริง + จำลอง ขั้น B และโบรกเกอร์ห้องเรียน broker.bentoedge.com (ต่อ)

<div class="quest"><b class="lv">โบรกเกอร์ห้องเรียน</b> <b>ทางเลือก ส่ง Eva Kit เข้า <code>broker.bentoedge.com</code> ด้วย TLS พอร์ต <code>8886</code>:</b> เตรียมชื่อผู้ใช้จากหน้าบัญชีห้องเรียนของคุณ กับรหัสผ่านบนบัตร (รหัสหาย กด <b>ขอรหัสผ่าน MQTT ใหม่</b> ที่หน้าบัญชีเดียวกัน รหัสใหม่แสดงครั้งเดียว รหัสเก่าใช้ไม่ได้) Eva Kit ต้องเฟิร์มแวร์ 1.13.4 ขึ้นไป บอร์ดมีปัญหา: ข้ามส่วนนี้ได้
<ol style="margin:.2em 0 .2em 1.2em">
<li>ใน <b>BENTO IDE</b> ไฟล์ <code>s11_eva_field_node.py</code> บรรทัด 54 เปลี่ยน <code>USE_CLASS_BROKER = False</code> เป็น <code>True</code></li>
<li>ใน <b>BENTO IDE</b> กด <b>Program to Device</b></li>
<li>ที่จอ <b>Eva Kit</b> ฟอร์ม <b>บัญชีโบรกเกอร์ห้องเรียน</b> แตะช่อง <b>ชื่อผู้ใช้</b> พิมพ์ชื่อผู้ใช้</li>
<li>ที่จอ <b>Eva Kit</b> แตะช่อง <b>รหัสผ่าน</b> พิมพ์รหัสผ่าน</li>
<li>ที่จอ <b>Eva Kit</b> แตะ <b>เชื่อมต่อ</b></li>
</ol>
<b>ผ่านเมื่อ:</b> บอกได้ว่าข้อมูลของทีมวิ่งผ่าน broker ไหน (ส่งเข้า <code>bento/&lt;ชื่อผู้ใช้&gt;/elder/dev/&lt;ชื่อบอร์ด&gt;/...</code>) รหัสผิด จอขึ้น "ต่อไม่ได้ รหัสผิดหรือไม่มีสิทธิ์ รันใหม่" ลองได้ครั้งเดียวต่อรหัสที่พิมพ์ ให้กด <b>Program to Device</b> ใหม่</div>

<!-- nopic-ok: ไม่มีภาพบอร์ดที่ต่อโบรกเกอร์ห้องเรียนสำเร็จ ภาพเดิมเป็นจอที่ต่อไม่ได้ -->


---

## ผสมจริง + จำลอง ขั้น B และโบรกเกอร์ห้องเรียน broker.bentoedge.com (ต่อ 2)

<div class="tip" style="font-size:.66em">ทางหลักคือ TLS พอร์ต <code>8886</code> (ใบรับรองสาธารณะ ไม่ต้องติดตั้งไฟล์) ใช้ได้กับ Eva Kit reTerminal โมดูล MQTT ใช้พอร์ต <code>1884</code> (ไม่เข้ารหัส) โค้ชบอกค่าที่ใช้ Eva Kit เฟิร์มแวร์เก่ากว่า 1.13.4 ใช้ทางสำรอง <code>1884</code> (ไม่เข้ารหัส) <code>mosquitto</code> และ Python (paho 2) ใช้ได้ทั้งสองพอร์ต MQTT Explorer ให้ใช้ทางจับคู่กับ Scene ตามเดิม หน้าเว็บใช้ <code>wss</code> <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/CLASS_BROKER_th.md" target="_blank">ค่าที่ต้องใช้ topic และเมื่อต่อไม่ได้</a></div>

<!-- nopic-ok: ตารางพอร์ตของ broker ห้องเรียน ไม่มีภาพ broker ห้องเรียนในรีโป -->

---

## สนามของฉัน: ทำภารกิจของกลุ่ม

<div class="cols"><div>

<div class="quest"><b class="lv">หน้างานของกลุ่ม</b> รันตัวอย่างของกลุ่มบน Emulator และให้ภารกิจตัดสิน (ไม่ใช้บอร์ดจริง)<br><b>ทำ:</b> กลุ่ม A และ B ใช้ <code>-scene-basic</code> กลุ่ม C และ D ใช้ระดับกลาง กลุ่ม A เปิดสวิตช์ 0 และ 1 ของ PLC ก่อนเริ่ม <code>hmi-machine-control-scene-basic</code> (กลุ่ม A) ค้นไม่เจอบน Eva Kit และ <code>hmi-farm-scene-basic</code> (กลุ่ม B) ถูกซ่อนบน Eva Kit เพราะหน่วยความจำภาพ ให้เปิดด้วยลิงก์ <code>?example=</code> แล้วรันบน Emulator (แท็บลิงก์ไม่ได้ Connected กับบอร์ด)<br><b>ควรเห็น:</b> ชื่อบอร์ดขึ้นในแผงต่อบอร์ด และการ์ดภารกิจขึ้นผลพร้อมเหตุผล (ดูผลของกลุ่มกับโค้ช) <b>ผ่านเมื่อ:</b> มีภาพผลภารกิจพร้อมเหตุผลของกลุ่มตัวเอง</div>

<div class="tip">สี่ขั้นทุกคาบ: ① ทายจากการ์ดภารกิจ ② คลิก <code>on_&lt;id&gt;()</code> ในแผง OUTLINE แล้วรันบน Emulator ที่ต่อ Scene ③ แก้ให้เป็นของฉัน ④ ให้ภารกิจตัดสิน ตารางกลุ่มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/MY_SCENE_th.md" target="_blank">สนามของฉัน</a></div>

</div><div class="c40">
<div class="shot"><img src="img/course/myscene-s11-eva-mc.webp" alt="bento-mc-basic ภารกิจม่านแสง ผ่าน 1 นาที" style="max-height:200px"></div>
<div class="shot"><img src="img/course/myscene-s11-eva-farm.webp" alt="bento-farm-basic ภารกิจเซนเซอร์ดิน ผ่าน 14.3 วินาที" style="max-height:200px"></div>
<div class="credit">ภาพตัวอย่างหน้าตาผลภารกิจจาก BENTO Scene 0.6.9 (รุ่นเก่ากว่าที่ใช้ในห้อง) บน: กลุ่ม A ล่าง: กลุ่ม B</div>
</div></div>

---

<!-- clip:begin -->
## คลิปประจำสัปดาห์ที่ 11: คลิปลงมือ

<div class="clip"><b>โจทย์</b> ต้นแบบ v0 ของคุณ: ค่าจาก Eva Kit ไปถึงจอ reTerminal ผ่าน Scene และคำสั่ง 1 คำสั่งกลับไปถึงบอร์ดจนได้ ack เล่าว่าคุณตรวจ topic ตามกติกา 7 ข้ออย่างไร และ topic ตัวไหนเคยผิดกติกา ทำคลิป ยาวไม่เกิน 2:00 นาที แนะนำแนวตั้ง 9:16 (แนวนอนก็ได้) ส่งที่ space.bentoedge.com ส่งก่อนคาบ 12</div>

<div class="cols">
<div>

<div class="cards clipcards anim-in" style="grid-template-columns:repeat(2,1fr)">
<div class="card" style="background:#124e78"><b>① ทำอะไรให้รันได้</b>บน BENTO Emulator บนบอร์ด หรือใน Scene ให้เพื่อนเห็นผลที่ได้</div>
<div class="card" style="background:#6a1b9a"><b>② คิดอย่างไร</b>ทำไมเลือกทางนี้ และลองอะไรก่อน</div>
<div class="card" style="background:#00695c"><b>③ ติดตรงไหน</b>อาการที่เห็นจริง เช่น ข้อความบนจอหรือใน TERMINAL</div>
<div class="card" style="background:#bf360c"><b>④ แก้อย่างไร</b>ลองอะไรแล้วอะไรได้ผล ครั้งหน้าจะทำอย่างไร</div>
</div>

</div>
<div class="c40">
<div class="shot"><img src="img/guide/rb_eva_local_03.webp" alt="แผงต่อบอร์ดของ Scene มีบอร์ดสองตัวขึ้นพร้อมกัน" style="max-height:250px;background:#fff"></div>
<div class="credit">ภาพตัวอย่าง: Eva Kit กับ reTerminal ขึ้นในรายการบอร์ดพร้อมกัน</div>
</div>
</div>

<div class="tip"><b>เล่าครบ 4 เรื่องในการ์ดข้างบน</b><br>ห้ามมีรหัส Wi-Fi รหัสผ่าน หรือข้อมูลส่วนตัวของคนอื่น <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/clips/README_th.md" target="_blank">อ่านกติกาเต็ม</a></div>

---

<!-- clip:end -->

## การบ้าน: ดูวิดีโอ 3 เรื่อง แล้วตอบเรื่องละ 1 ข้อ

<div class="hw3">
<!-- video:juq_l70Vg1w -->
<div class="vid">
<iframe width="208" height="117" src="https://www.youtube.com/embed/juq_l70Vg1w" title="MQTT Topic Best Practices | MQTT Essentials Part 6" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>MQTT Topic Best Practices | MQTT Essentials Part 6</b> ช่อง HiveMQ ราว 6 นาที <a href="https://www.youtube.com/watch?v=juq_l70Vg1w" target="_blank" rel="noopener">youtube.com/watch?v=juq_l70Vg1w</a></p>
<p><b>ดูแล้วตอบ:</b> ชื่อ topic ของทีมเราอ่านแล้วรู้ไหมว่ามาจากหน้างานไหน อุปกรณ์ไหน และเป็นค่าอะไร</p>
</div>
</div>
<!-- /video:juq_l70Vg1w -->
<!-- video:2EsrWOFPmc4 -->
<div class="vid">
<iframe width="208" height="117" src="https://www.youtube.com/embed/2EsrWOFPmc4" title="MQTT Keep Alive And Client Takeover | MQTT Essentials Part 11" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>MQTT Keep Alive And Client Takeover | MQTT Essentials Part 11</b> ช่อง HiveMQ ราว 6 นาที <a href="https://www.youtube.com/watch?v=2EsrWOFPmc4" target="_blank" rel="noopener">youtube.com/watch?v=2EsrWOFPmc4</a></p>
<p><b>ดูแล้วตอบ:</b> ถ้าสองบอร์ดในห้องใช้ client id เดียวกัน อาการที่เราจะเห็นในแผงข้อความคืออะไร</p>
</div>
</div>
<!-- /video:2EsrWOFPmc4 -->
<!-- video:mmq4zAJjO-I -->
<div class="vid">
<iframe width="208" height="117" src="https://www.youtube.com/embed/mmq4zAJjO-I" title="MQTT 5: Request Response Pattern | MQTT 5 Essentials part 8" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>MQTT 5: Request Response Pattern | MQTT 5 Essentials part 8</b> ช่อง HiveMQ ราว 5 นาที <a href="https://www.youtube.com/watch?v=mmq4zAJjO-I" target="_blank" rel="noopener">youtube.com/watch?v=mmq4zAJjO-I</a></p>
<p><b>ดูแล้วตอบ:</b> คำสั่งของเราจะรู้ได้อย่างไรว่าปลายทางรับแล้วและทำแล้ว ไม่ใช่แค่ส่งถึง broker</p>
</div>
</div>
<!-- /video:mmq4zAJjO-I -->
</div>

<!-- nopic-ok: หน้าการบ้าน ฝังวิดีโอ ไม่มีภาพจับหน้าจอ -->

---
## การบ้าน: ดูวิดีโอ 3 เรื่อง แล้วตอบเรื่องละ 1 ข้อ (ต่อ)

<div class="dt" style="font-size:.64em"><b>Design Thinking: Prototype</b> ใบงาน <code>design-thinking/dt-4-prototype_th.md</code> ① ผังข้อมูล: เติมชื่อ topic จริง (วันนี้ Mobile App ทำหน้าที่ส่งต่อ จอผู้จัดการไว้คาบ 12) ② ตาราง topic: ใช้ตารางจากกิจกรรม 2 ③ เช็กลิสต์ v0: ติ๊กตามที่สาธิตในงานรวม ④ สิ่งที่ยังปลอมอยู่: ลูกบิดแทนเซนเซอร์ ภารกิจแทนเหตุจริง ผล Edge AI ที่ยืมจากตัวอย่าง (ถ้าใช้) ⑤ 1 ประโยค: "ต้นแบบ v0 ช่วย __(คน)__ ให้รู้ __(อะไร)__ เร็วขึ้นจาก __ เป็น __" ต้นแบบ v0 หยาบได้ ขอให้ข้อมูลผ่านครบ 1 เส้นทาง และรู้ว่าส่วนไหนยังปลอม</div>

<!-- nopic-ok: หน้าการบ้านใบงาน ไม่มีหน้าจอให้จับ -->

---

## สรุปท้ายคาบ (5 นาที)

<p style="font-family:monospace;font-size:.7em">s11 | กิจกรรม _/5 | มั่นใจ _/5 | v0: Eva ☐ reTerminal ☐ Scene ☐ ภารกิจ ☐ | ติด: ________ | คาบหน้าจะลอง: ________</p>

<div class="cols">
<div>

**วันนี้ได้อะไร**

<div class="anim-in">
<p>ชิ้นบอร์ดใน Scene ขึ้นค่าจริงเมื่อโปรแกรมส่งตรงหัวข้อของชิ้น</p>
<p>กติกา 7 ข้อที่ทุกบอร์ดในหน้างานต้องทำตาม</p>
<p>สร้างครั้งเดียว ใช้ซ้ำ: topic วิดเจ็ต และ client id</p>
<p>คำสั่งต้องมี <code>id</code> และ <code>ack</code> รวมระบบแล้วต้องพิสูจน์ว่าของเดิมยังผ่าน</p>
</div>

</div>
<div class="c45">

**คาบหน้า (คาบ 12)**

**Mobile App ฝั่งผู้จัดการ:** เว็บแอปบนมือถือที่รับค่าจริงจากหัวข้อของเรา และสั่งได้ 1 คำสั่งอย่างปลอดภัย

<div class="tip">ก่อนคาบหน้า: เขียนว่าผู้จัดการของหน้างานเราอยากรู้อะไร 3 อย่าง</div>

</div>
</div>

<div class="shot"><img src="img/steps/s11/s11-r5-real-eva-scene-knob91-warning.webp" alt="ชิ้น Eva Kit ใน Scene Knob 91 จุด A และสามเหลี่ยมเตือนจุด B" style="max-height:150px"></div>
<div class="credit">ภาพจาก BENTO Emulator กับ BENTO Scene: A Knob 91 · B สามเหลี่ยมเตือน</div>

