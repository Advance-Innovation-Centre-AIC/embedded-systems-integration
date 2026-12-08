---
marp: true
theme: default
paginate: true
transition: fade
header: "[หน้าหลักคอร์ส](../index.html#s11)"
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

<div class="shot"><img src="img/steps/s11/s11-real-eva-pot50.webp" alt="ซ้าย Emulator Eva Kit Pot 50 เปอร์เซ็นต์ เลข 1 ขวา Scene ชิ้น Eva Kit Knob 50 เลข 2" style="max-height:150px"></div>
<div class="credit">ภาพจาก BENTO Emulator (ซ้าย) และ BENTO Scene (ขวา) ①Pot 50 % ②Knob 50</div>


---

<style scoped>section table{font-size:.58em} section td,section th{padding:2px 8px}</style>

<!-- dense-ok: ตารางเดียว 5 แถว แต่ละแถวมีภาพของตัวเอง -->

## วันนี้ทำอะไร: วางบอร์ดใน Scene ดูค่าสด แล้วรวมเป็นต้นแบบ v0 (ต่อ)

| ภาพ | วันนี้ทำอะไร | ใช้จริงที่ไหน |
|---|---|---|
| <img src="img/steps/s11/s11-place-1-palette-eva.webp" alt="ชิ้น Eva Kit และ reTerminal บนพื้นของ Scene" style="height:36px;filter:none"> | **กิจกรรม 1 วางบอร์ดใน Scene แล้วดูค่าสด** ไฟล์ <code>esi-board-live.bentoscene</code> กับตัวอย่าง Eva Kit และ reTerminal บน Emulator | เจ้าของโรงงานเห็นค่าจากเครื่องบนผังหน้างาน ไม่ต้องเดินไปดูที่เครื่อง |
| <img src="img/ex/aiot-s10-08-real-sensor-leaves-the-board.webp" alt="จอค่าจากลูกบิดของ Eva Kit ที่ส่งออกไปหาคนอื่น" style="height:36px;filter:none"> | **กิจกรรม 2 ตรวจ topic แล้วส่งค่าลูกบิดของ Eva Kit** <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/examples/s11_eva_field_node.py" target="_blank"><code>s11_eva_field_node.py</code></a> (ลูกบิดมีบน Eva Kit เท่านั้น) | อุปกรณ์หน้างานส่งค่าไปจอห้องควบคุม เช่น ระดับน้ำในบ่อ |
| <img src="img/course/s10-f1-emu.webp" alt="BENTO Emulator บอร์ด reTerminal ป้าย Eva และปุ่ม F1" style="height:36px;filter:none"> | **กิจกรรม 3 ดูค่าของ Eva Kit บนจอ reTerminal แล้วกด F1 รับทราบ** <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/examples/s11_reterminal_eva_link.py" target="_blank"><code>s11_reterminal_eva_link.py</code></a> บน <code>hmi-machine-control-scene-mid</code> หรือ <code>hmi-elder-care-scene-basic</code> | คนคุมเครื่องเห็นเตือนจากอุปกรณ์หน้างานบนจอเดียว แล้วกดรับทราบ |
| <img src="img/course/s10-pos-door-unchanged.webp" alt="แท็บภารกิจของ Scene ขึ้น Pass ภารกิจประตูตู้แช่เปิดค้าง" style="height:36px;filter:none"> | **กิจกรรม 4 ตรวจซ้ำด้วยภารกิจของ Scene หลังรวมระบบ** ภารกิจ <code>fridge_door</code> ของ <code>hmi-pos-scene-basic</code> (รันเดี่ยวใน Emulator ผ่าน) | เพิ่มโค้ดใหม่แล้วของเดิมต้องไม่พัง |
| <img src="img/course/s06-ret-stale-plain.webp" alt="จอ reTerminal ป้ายขาด ข้อความข้อมูลขาด ไปดูที่หน้างาน (ตัวอย่างจากคาบ 7)" style="height:36px;filter:none"> | **งานรวม ทำให้จอบอกว่า Eva เงียบ ไม่ใช่ปกติ** ภารกิจ <code>stale_gauge</code> (<code>hmi-environment-scene-mid</code>) และ <code>fail_safe_soil</code> (<code>hmi-farm-scene-mid</code>) ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10, <code>stale_not_normal</code> (<code>hmi-healthcare-scene-mid</code>) ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 (ตัว mid อ่านและรันใน Emulator เท่านั้น) | ทุ่นวัดน้ำท่วมหรือตู้เก็บยาที่หยุดส่งค่า ต้องขึ้น "ไม่มีข้อมูล" ห้ามขึ้น 0 หรือปกติ ส่วนดินเงียบต้องหยุดรดน้ำ |

<div class="shot"><img src="img/steps/s11/s11-real-eva-pot50.webp" alt="ซ้าย Emulator Eva Kit Pot 50 เปอร์เซ็นต์ เลข 1 ขวา Scene ชิ้น Eva Kit Knob 50 เลข 2" style="max-height:100px"></div>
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

<div class="tip"><b>แฟ้มหลักฐานของคาบนี้ 3 ชิ้น:</b> ภาพ Scene ที่ชิ้น Eva Kit ขึ้นค่าลูกบิด (ปิดชื่อเครื่องด้วยกล่องทึบ) ตาราง topic ที่ติ๊กครบ และผังเส้นทาง 6 ขั้นของต้นแบบ v0</div>

<div class="shot"><img src="img/steps/s11/s11-real-eva-scene-knob50.webp" alt="ชิ้น Eva Kit ใน Scene Knob 50 เลข 1" style="max-height:150px"></div>
<div class="credit">ภาพจาก BENTO Scene ① Knob 50 บนชิ้น Eva Kit</div>


---

## คำศัพท์ 5 คำของวันนี้

<div class="vocab">
<div class="tile"><img src="img/steps/s11/s11-place-1-palette-eva.webp" alt="ชิ้น Eva Kit บนพื้นของ Scene"><b class="t">ชิ้น</b>ของบนพื้นของ Scene ที่แทนอุปกรณ์จริง ชนิด <code>board.evakit</code> คือ Eva Kit</div>
<div class="tile"><img src="img/guide/fnd_topic_tree_th.svg" alt="แผนผัง topic ของถังน้ำเล็ก" style="background:#fff"><b class="t">topic</b>ชื่อที่อยู่ของข้อความ เช่น <code>esi/eva1/state</code> ตัวพิมพ์ต่างกันก็เป็นคนละ topic</div>
<div class="tile"><img src="img/ex/aiot-s10-07-disconnect-frees-id.webp" alt="จอ aiot-s10-07 ชื่อว่างหลังบอกลา"><b class="t">client id</b>ชื่อของบอร์ดตอนต่อ broker ห้ามซ้ำกับบอร์ดอื่น ยาวไม่เกิน 23 ไบต์</div>
<div class="tile"><img src="img/steps/s11/s11-live-4-mqtt-source-column.webp" alt="แผงข้อความ MQTT ช่องที่มา"><b class="t">ที่มา</b>ช่องในแผงข้อความ MQTT บอกว่าแถวนั้นมาจาก <b>บอร์ด</b> หรือ <b>Scene</b> สร้างเอง</div>
<div class="tile"><img src="img/course/s06-ret-stale-plain.webp" alt="จอ reTerminal ป้ายข้อมูลขาด"><b class="t">ข้อมูลเก่า</b>ค่าที่หยุดอัปเดตแล้ว จอต้องบอกให้รู้ ห้ามแสดงเหมือนค่าปกติ</div>
</div>

<div class="credit">ภาพจาก BENTO Scene และ BENTO Emulator</div>

---

<!-- coach: เส้นทางบอร์ดจริงเข้า Scene มากับ Scene 0.7.4 -->

## กิจกรรม 1 (1/5) เปิดไฟล์ esi-board-live แล้วหาชิ้น Eva Kit

<div class="play" style="grid-template-columns:1.35fr 1fr">
<div>
<div class="shot"><img src="img/steps/s11/s11-open-file.webp" alt="Scene เลข 1 เมนู ไฟล์ › เปิด… เลข 2 ไฟล์ esi-board-live.bentoscene ในกล่องเลือกไฟล์ เลข 3 ปุ่ม Open" style="max-height:150px"></div>
<div class="shot"><img src="img/steps/s11/s11-place-1-palette-eva.webp" alt="Scene เลข 1 ช่องค้นพิมพ์ Evaluation เลข 2 การ์ดบอร์ด PSoC Edge Evaluation Kit เลข 3 ชิ้น Eva Kit บนพื้น เลข 4 ชนิด board.evakit" style="max-height:215px"></div>
<div class="credit">ภาพจาก BENTO Scene บน: เปิดไฟล์ (ถ่ายจากเครื่อง Linux กล่องเลือกไฟล์บน Mac และ Windows หน้าตาต่างกัน) ล่าง: เลข 1–4 ตรงกับขั้นทางขวา</div>
</div>
<div>
<div class="think" style="font-size:.7em"><b>ทาย</b> ก่อนมีโปรแกรมไหนส่งข้อความมา การ์ดค่าของสองชิ้นนี้จะขึ้นเลขอะไร</div>
<p style="font-size:.66em;margin:.2em 0"><b>ก่อนเริ่ม</b> บันทึกงานที่เปิดอยู่ใน Scene ก่อน ดาวน์โหลด <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/raw/main/sessions/s11-scene-integration/esi-board-live.bentoscene" target="_blank"><code>esi-board-live.bentoscene</code></a> แล้วใน Scene กด <b>ไฟล์</b> › <b>เปิด…</b> เลือกไฟล์นี้ กด <b>เปิด</b> (ภาพบน) อย่าดับเบิลคลิกไฟล์จาก Finder หรือ File Explorer</p>
<ol class="steps">
<li><span>ที่แท็บ <b>อุปกรณ์</b> ด้านล่าง พิมพ์ <code>Evaluation</code> ในช่องค้น (ไม่เห็นแถบนี้ กด <b>B</b>)</span></li>
<li><span>การ์ด <b>บอร์ด PSoC Edge Evaluation Kit</b> คือชิ้น Eva Kit</span></li>
<li><span>คลิกชิ้น Eva Kit บนพื้น</span></li>
<li><span>แผงขวา บรรทัด <b>ชนิด</b> เป็น <code>board.evakit</code> และ <b>รหัสในไฟล์</b> เป็น <code>eva1</code></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ชิ้น Eva Kit กับ reTerminal อยู่บนพื้น การ์ดค่าทุกช่องเป็น 0</div>
</div>
</div>

---

## กิจกรรม 1 (1/5) เปิดไฟล์ esi-board-live แล้วหาชิ้น Eva Kit (ต่อ)

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ไม่เจอการ์ด ลบคำในช่องค้นแล้วพิมพ์ใหม่ และดูว่าตัวเลือกข้างช่องค้นเป็น <b>ทุกอุตสาหกรรม</b> อย่าแก้ <b>รหัสในไฟล์</b> เพราะหัวข้อ MQTT จะเปลี่ยนตาม แล้วตัวอย่างจะส่งไม่ตรงชิ้น</div>

<div class="shot"><img src="img/steps/s11/s11-crop-search-eva-card.webp" alt="ช่องค้น Evaluation เลข 1 และการ์ด Eva Kit เลข 2 ในแถบอุปกรณ์" style="max-height:120px"></div>
<div class="credit">ภาพจาก BENTO Scene ช่องค้นและการ์ด Eva Kit</div>


---

## กิจกรรม 1 (2/5) หาชิ้น reTerminal แล้วเลือกโหมด Emulator บนเครื่องเดียวกัน

<div class="play" style="grid-template-columns:1.35fr 1fr">
<div>
<div class="shot"><img src="img/steps/s11/s11-place-2-palette-reterminal.webp" alt="Scene เลข 1 ช่องค้นพิมพ์ reTerminal เลข 2 การ์ดเกตเวย์ BENTO IIoT (reTerminal) เลข 3 ชิ้น reTerminal ป้ายไม่ส่งข้อมูล เลข 4 ชนิด board.reterminal" style="max-height:215px"></div>
<div class="shot"><img src="img/steps/s09/s09-modes-1-emulator.webp" alt="ตัวช่วยตั้งค่า คำถาม จะใช้แบบไหน เลข 1 การ์ด Emulator บนเครื่องเดียวกัน เลือกอยู่ เลข 2 ป้ายผ่าน 127.0.0.1:1883 เลข 3 ข้อ ในโปรแกรม Emulator ใช้ BROKER = 127.0.0.1" style="max-height:150px"></div>
<div class="credit">ภาพจาก BENTO Scene บน: เลข 1–4 ตรงกับขั้นทางขวา ล่าง: ตัวช่วยตั้งค่า ภาพเดียวกับคาบ 9</div>
</div>
<div>
<ol class="steps">
<li><span>พิมพ์ <code>reTerminal</code> ในช่องค้น</span></li>
<li><span>การ์ด <b>เกตเวย์ BENTO IIoT (reTerminal)</b> ที่มีป้าย TESAIoT คือชิ้นนี้ (ไม่ใช่ <b>จอ reTerminal (เกตเวย์ HMI)</b>)</span></li>
<li><span>คลิกชิ้น reTerminal บนพื้น</span></li>
<li><span><b>ชนิด</b> เป็น <code>board.reterminal</code> และ <b>รหัสในไฟล์</b> เป็น <code>rt1</code></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ป้ายข้างชิ้น reTerminal เขียน <b>ไม่ส่งข้อมูล</b></div>
<p style="font-size:.7em;margin:.3em 0"><b>แล้วเตรียมทาง</b> กด <b>ตั้งค่า</b> › <b>การเชื่อมต่อ</b> › <b>เครือข่าย</b> › <b>เปิดตัวช่วยตั้งค่า</b> เลือกการ์ด <b>Emulator บนเครื่องเดียวกัน</b> (ภาพล่าง) จากนั้นที่แผง <b>ต่อบอร์ด</b> กด <b>▸ วิธีต่อบอร์ดใหม่</b> เลื่อนลงถึงกล่องโค้ด 5 บรรทัด แล้วกดไอคอน <b>คัดลอก</b></p>
</div>
</div>

---

## กิจกรรม 1 (2/5) หาชิ้น reTerminal แล้วเลือกโหมด Emulator บนเครื่องเดียวกัน (ต่อ)

<div class="think" style="font-size:.66em;margin:.2em 0"><b>อธิบาย 2 นาที:</b> บอกเพื่อนว่าการ์ด 3 ใบของตัวช่วย (Emulator บนเครื่องเดียวกัน, บอร์ดจริงใน Wi-Fi เดียวกัน, ห้องร่วม) ต่างกันที่ใครต่อกับใคร และทำไมวันนี้ใช้ใบแรกใบเดียว</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> กิจกรรม 1 ใช้โหมด 1 อย่างเดียว ไม่ต้องกด <b>จับคู่ BENTO IDE</b> ในแผง <b>แชร์และจับคู่</b> (ทางจับคู่เป็นทางเลือก ใช้กับ Emulator อยู่หน้าถัดไป)</div>

<div class="shot"><img src="img/steps/s11/s11-crop2-mode1-cards.webp" alt="การ์ดโหมด 1 Emulator บนเครื่องเดียวกัน เลข 1 ที่ถูกเลือก" style="max-height:150px"></div>
<div class="credit">ภาพจาก BENTO Scene การ์ดตัวช่วยต่อบอร์ด การ์ดแรกคือโหมด 1</div>


---

## กิจกรรม 1 ทางเลือก (Scene 0.7.4): จับคู่ Emulator แทนการวาง 5 บรรทัด

<!-- emu-ok: การจับคู่ BENTO IDE ให้ที่อยู่ Scene แก่ Emulator เท่านั้น บอร์ดจริงไม่ได้รับ -->

<ol class="steps" style="font-size:.8em">
<li><span>ใน <b>Scene</b> ที่ตั้งรหัสลับแล้ว (คาบ 9) เปิด <b>แชร์และจับคู่</b> กด <b>จับคู่ BENTO IDE</b> คัดลอกข้อความ QR (ห้ามโพสต์หรือส่งภาพต่อ)</span></li>
<li><span>ใน <b>BENTO IDE</b> กดปุ่ม <b>BENTO Scene</b> วางในช่อง <b>QR text</b> กด <b>Pair</b></span></li>
<li><span>เลือกบอร์ด PSoC Edge Eval Kit เปิด <a href="https://ide.bentoedge.com/?example=esi-eva-board-to-scene" target="_blank"><code>esi-eva-board-to-scene</code></a> กด <b>Open in Python</b> แล้ว <b>Run on Emulator</b> ไม่ต้องวางบรรทัดใด</span></li>
<li><span>ลากลูกบิดใน Emulator ดูชิ้น <b>Eva Kit</b> ใน Scene ขยับตาม</span></li>
</ol>

<div class="shot"><img src="img/steps/s09/s09-p24e-shared-on-0073.webp" alt="หน้าต่าง Sharing and pairing เลข 1 ข้างปุ่ม Pair BENTO IDE" style="max-height:130px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.3 ① ปุ่มของข้อ 1</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ชิ้นค้าง 0 ดูว่า Scene เป็นรุ่น 0.7.4 ขึ้นไป หรือจับคู่ใหม่ที่ข้อ 1–2 บอร์ดจริงใช้ทางนี้ไม่ได้ ให้ทำตามการ์ดจับคู่ของคาบ 9</div>

---
<!-- emu-ok: b โหมด 1 ของ Scene สอนบน Emulator ที่อยู่เครื่องเดียวกับ Scene -->
<!-- coach: เส้นทางบอร์ดจริงเข้า Scene มากับ Scene 0.7.4 -->

## กิจกรรม 1 (3/5) รันตัวอย่าง Eva Kit บน Emulator แล้วหมุนลูกบิด

<div class="play" style="display:block">
<ol class="steps" style="font-size:.9em">
<li><span><b>เลือกบอร์ด PSoC Edge Eval Kit ในหน้า Welcome ก่อน</b> (ถ้ายังไม่เลือก ลิงก์จะขึ้น "Pick your board first") แล้วกด <b>Examples</b> ค้น <a href="https://ide.bentoedge.com/?example=esi-eva-board-to-scene" target="_blank"><code>esi-eva-board-to-scene</code></a> กด <b>Open in Python</b> หาไม่เจอ: เปิด <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/eva-board-to-scene.py" target="_blank"><code>sessions/s11-scene-integration/eva-board-to-scene.py</code></a> ในรีโปคอร์ส คัดลอกทั้งไฟล์วางแทนโค้ดในแท็บ <b>Python</b></span></li>
<li><span>ลากเลือกบรรทัด 1–6 (<code>SCENE_IP = ""</code> ถึง <code>PREFIX = "esi/"</code>) แล้ววาง 5 บรรทัดที่คัดลอกในกิจกรรม 1 (2/5) ทับ (บรรทัด 1 ขึ้นต้น <code>BROKER =</code>)</span></li>
<li><span>เลือกบอร์ด <b>PSoC Edge Eval Kit</b> แล้วกด <b>Run on Emulator</b></span></li>
</ol>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> จอขึ้น <b>NO BROKER</b> แปลว่ายังไม่ได้วาง 5 บรรทัด ชิ้นยังค้าง 0 ดูว่าไม่ได้กด <b>จับคู่ BENTO IDE</b> (จับคู่แล้วค่าไปหัวข้ออื่น) ให้ใช้โหมด 1 แล้ววาง 5 บรรทัดจากแผง <b>ต่อบอร์ด</b> ทับบรรทัดบนของตัวอย่างใหม่</div>

<div class="shot"><img src="img/steps/s11/s11-real-eva-emulator-pot50.webp" alt="Emulator Eva Kit linked Pot 50 เปอร์เซ็นต์ เลข 1" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO Emulator Eva Kit หลังกด Run ① Pot 50 %</div>


---
## กิจกรรม 1 (3/5) รันตัวอย่าง Eva Kit บน Emulator แล้วหมุนลูกบิด (ต่อ)

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div class="stack">
<img src="img/steps/s11/s11-real-eva-pot50.webp" alt="ซ้าย Emulator Eva Kit Pot 50 เปอร์เซ็นต์ เลข 1 ขวา Scene ชิ้น Eva Kit Knob 50 เลข 2">
<img src="img/steps/s11/s11-real-eva-pot91-warning.webp" alt="ซ้าย Emulator Pot 91 เลข 1 และ warning: 1 เลข 2 ขวา Scene Knob 91 กับสามเหลี่ยมเตือน เลข 3">
<div class="credit">ภาพจาก BENTO Emulator (ซ้าย) และ Scene (ขวา) บน: 50 ล่าง: 91 Scene 0.7.3 โหมด 1 Emulator แทนบอร์ด</div>
</div>
<div>
<div class="think" style="font-size:.7em"><b>ทาย</b> หมุนลูกบิดเกิน 70 ชิ้น Eva Kit ใน Scene จะเปลี่ยนอย่างไร</div>
<ol class="steps" style="counter-reset:st 3">
<li><span>หมุน POTEN ที่แผง <b>Virtual Hardware Console</b> ไป 50</span></li>
<li><span>หมุนต่อให้เกิน 70</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ภาพบน ① <b>Pot 50 %</b> บนจอ ② <b>Knob (%) 50</b> บนชิ้น ภาพล่าง ① <b>Pot 91 %</b> ② <b>warning: 1</b> บนจอ ③ <b>Knob 91</b> กับสามเหลี่ยมเตือนสีเหลืองบนชิ้น <b>B0:---</b> คือยังไม่แตะ CapSense (แตะแล้วขึ้น ON) ไมค์บน Emulator ขึ้น <b>--</b> (ไม่มีไมค์) ชิ้นจึงขึ้น <b>Mic (%) 0</b></div>
<p style="font-size:.66em;margin:.2em 0"><b>อ่าน</b> หา <code>contract()</code> ในโค้ด คีย์ <code>pot</code> คือเลขบนการ์ด <b>ปุ่มหมุน</b> ส่งไปที่ <code>esi/eva1/state</code></p>
<p style="font-size:.66em;margin:.2em 0"><b>อ่านป้ายให้ถูก</b> ป้าย <b>Simulated</b> ในแผงซ้ายยังไม่เปลี่ยนตาม ให้ดูคอลัมน์ <b>ที่มา</b> ของแถว <code>esi/eva1/state</code> ในแผงข้อความ MQTT ต้องเป็น <b>บอร์ด</b> และดูค่าบนชิ้น</p>
</div>
</div>

<div class="dots">

① `"pot": v["pot"]` → Pot บนจอ (ภาพบน ①) และ Knob บนชิ้น (ภาพบน ②)
② `v["warning"] = 1 if v["pot"] >= WARN_POT else 0` → warning: 1 (ภาพล่าง ②) และสามเหลี่ยมเตือนบนชิ้น (ภาพล่าง ③)

</div>


---
<!-- emu-ok: b โหมด 1 ของ Scene สอนบน Emulator ที่อยู่เครื่องเดียวกับ Scene -->
<!-- coach: เส้นทางบอร์ดจริงเข้า Scene มากับ Scene 0.7.4 -->

## กิจกรรม 1 (4/5) รันตัวอย่าง reTerminal กด F1 แล้วดูช่อง ที่มา

<div class="play" style="display:block">
<ol class="steps" style="font-size:.9em">
<li><span><b>เลือกบอร์ด BENTO RPi (reTerminal) ในหน้า Welcome ก่อน</b> (ถ้ายังไม่เลือก ลิงก์จะขึ้น "Pick your board first") แล้วกด <b>Examples</b> ค้น <a href="https://ide.bentoedge.com/?example=esi-reterminal-board-to-scene" target="_blank"><code>esi-reterminal-board-to-scene</code></a> กด <b>Open in Python</b> หาไม่เจอ: คัดลอก <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/reterminal-board-to-scene.py" target="_blank"><code>sessions/s11-scene-integration/reterminal-board-to-scene.py</code></a> จากรีโปคอร์สมาวางแทน แล้ววาง 5 บรรทัดที่คัดลอกในกิจกรรม 1 (2/5) ทับบรรทัด 1–6</span></li>
<li><span>เลือกบอร์ด <b>BENTO RPi (reTerminal)</b> แล้วกด <b>Run on Emulator</b></span></li>
</ol>
</div>

<div class="shot"><img src="img/steps/s11/s11-real-rt-idle.webp" alt="ซ้าย Emulator reTerminal linked USR LED off เลข 1 ขวา Scene ชิ้น reTerminal USR LED 0 เลข 2" style="max-height:300px"></div>
<div class="credit">ภาพจาก BENTO Emulator (ซ้าย) และ BENTO Scene (ขวา) ยังไม่กด F1 ①USR LED: off ②USR LED 0 Scene 0.7.3 โหมด 1 Emulator แทนบอร์ด ภาพ Scene ถ่ายหลังภาพ Emulator ครู่เดียว</div>


---
## กิจกรรม 1 (4/5) รันตัวอย่าง reTerminal กด F1 แล้วดูช่อง ที่มา (ต่อ)

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div class="stack">
<img src="img/steps/s11/s11-real-rt-f1-usrled.webp" alt="ซ้าย Emulator reTerminal กด F1 เลข 1 USR LED: on เลข 2 ขวา Scene ชิ้น reTerminal Key F1 1 เลข 3 USR LED 1 เลข 4">
<div class="credit">ภาพจาก BENTO Emulator และ Scene กด F1 ค้าง Scene 0.7.3 โหมด 1 Emulator แทนบอร์ด ภาพ Scene ถ่ายหลังภาพ Emulator ครู่เดียว</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 2">
<li><span>กด <b>F1</b> ค้างไว้ในแผง <b>Virtual Hardware Console</b> (แถว USER BUTTONS)</span></li>
<li><span>ใน Scene กด <b>แผงช่าง</b> (รูปประแจ) แล้วดูแผงข้อความ MQTT</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ภาพบน ① ปุ่ม <b>F1</b> ที่กด ② <b>USR LED: on</b> บนจอ ③ <b>Key F1 1</b> ④ <b>USR LED 1</b> บนชิ้น</div>
<p style="font-size:.66em;margin:.2em 0"><b>แก้ 1 จุด</b> กลับไปตัวอย่าง Eva Kit แก้ <code>WARN_POT = 70</code> เป็น 50 ทายก่อนว่าเตือนจะขึ้นที่เท่าไร แล้วรันใหม่<br><b>ลองแล้วจด</b> กด <b>Stop</b> ที่ตัวอย่าง Eva Kit ชิ้น Eva ใน Scene ขึ้นอะไร ค้างเลขเดิม หรือบอกว่าออฟไลน์ (ตอนผู้สอนลองบน Emulator ชิ้นค้างเลขสุดท้าย ไม่ขึ้นออฟไลน์ ถ้าเห็นต่าง จดบอกโค้ช)</p>
</div>
</div>

---
## กิจกรรม 1 (4/5) รันตัวอย่าง reTerminal กด F1 แล้วดูช่อง ที่มา (ต่อ 2)

<img style="max-height:300px" src="img/steps/s11/s11-live-4-mqtt-source-column.webp" alt="แผงข้อความ MQTT เลข 1 ช่องที่มา เลข 2 แถวบอร์ด esi/rt1/state">
<div class="credit">ภาพจาก BENTO Scene แผงข้อความ MQTT (Scene 0.7.3 โหมด 1)</div>

<div class="see"><b>ควรเห็น</b> ภาพล่าง ① ช่อง <b>ที่มา</b> ② แถว <code>esi/rt1/state</code> มาจาก <b>บอร์ด</b> ③ แถว <code>esi/rt1/seen</code> ที่มาเป็น Scene ป้าย <b>Simulated</b> ในแผงซ้ายยังไม่เปลี่ยนตาม (แก้ใน Scene รุ่นถัดไป) ให้ดูคอลัมน์ <b>ที่มา</b></div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> มีแต่แถว <b>Scene</b> ไม่มีแถว <b>บอร์ด</b> แปลว่าตัวอย่างส่งไปหัวข้ออื่น ดูว่า <code>PREFIX</code> เป็น <code>esi/</code> และไม่ได้จับคู่ BENTO IDE ไว้</div>

---

## กิจกรรม 1 (5/5) ทำเอง: วางชิ้น Eva Kit ในหน้างานของทีม แล้วบันทึก

<div class="play">
<div>
<div class="shot"><img src="img/guide/p7_machine-control_s7.webp" alt="โหมดสร้างของส่วนเครื่องจักรโรงงานของฉัน เลือกปั๊มลม AC-1 แผงเพิ่มอุปกรณ์ขึ้นที่มุมขวาล่าง" style="max-height:250px"></div>
<div style="overflow:hidden;width:330px;height:150px;border-radius:10px;border:1px solid #cfd8dc;margin-top:8px"><img src="img/guide/bs_pjmenu_b20.webp" alt="เมนูไฟล์ มีโปรเจกต์ Scene ใหม่ เปิด และเปิดล่าสุด" style="display:block;max-width:none;max-height:none;width:1800px;height:auto;margin:0 0 0 -690px;border:0;border-radius:0;filter:none"></div>
<div class="credit">ภาพจาก BENTO Scene รุ่นก่อน บน: โหมดสร้างของหน้างานทีม ล่าง: เมนูไฟล์</div>
</div>
<div>
<p style="font-size:.74em;margin:.1em 0"><b>เป้า</b> หน้างานของทีม (คาบ 10) มีชิ้น Eva Kit ชื่อ <code>eva-07</code> อยู่ตรงจุดที่บอร์ดแทน บันทึกแล้วเปิดกลับมายังอยู่ ขั้นนี้ไม่มีค่าสด ชิ้นที่ลากลงเองยังไม่ผูกกับหัวข้อ ค่าจึงไม่ขึ้น เป็นเรื่องปกติ</p>
<ol class="steps">
<li><span><b>ไฟล์</b> › <b>เปิดล่าสุด</b> เลือกหน้างานของทีม (ยังไม่มี ใช้ <b>ถังน้ำของฉัน</b>)</span></li>
<li><span>กด <b>B</b> ค้น <code>Evaluation</code> แล้วลากการ์ด <b>บอร์ด PSoC Edge Evaluation Kit</b> ลงจุดที่ Eva Kit แทน</span></li>
<li><span>กด <b>Enter</b> ตั้งชื่อให้มี <code>eva-07</code> กด <b>B</b> ออก แล้วกด <b>Cmd+S</b> (Windows: Ctrl+S)</span></li>
<li><span>กด <b>เปลี่ยนระบบ</b> เลือก <b>ฟาร์มผัก</b> แล้ว <b>ไฟล์</b> › <b>เปิดล่าสุด</b> กลับมาที่โปรเจกต์เดิม</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ขึ้น <b>บันทึกโปรเจกต์แล้ว</b> หลังเปิดกลับ ชิ้นยังอยู่ และคำนำหน้าหัวข้อยังเป็นค่าเดิม <b>ผ่านเมื่อ</b> ชี้ชิ้นที่มีชื่อบอร์ดของตัวเองแล้วบอกได้ว่าแทนอะไรในหน้างานจริง</div>
</div>
</div>

---

## กิจกรรม 1 (5/5) ทำเอง: วางชิ้น Eva Kit ในหน้างานของทีม แล้วบันทึก (ต่อ)

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> เปิดกลับแล้วชิ้นหาย แปลว่ายังไม่ได้บันทึก ทำข้อ 3 ใหม่ ไฟล์ <code>esi-board-live.bentoscene</code> ใช้ถึงกิจกรรม 1 เท่านั้น กิจกรรม 2 ถึงงานรวมทำบนโปรเจกต์ทีม ต้องจับคู่ใหม่และวาง 5 บรรทัดของโปรเจกต์นี้</div>

<div class="shot"><img src="img/steps/s11/s11-crop-open-dialog.webp" alt="เมนูไฟล์ เปิด เลข 1 และไฟล์ .bentoscene ในกล่องเปิดไฟล์ เลข 2" style="max-height:130px"></div>
<div class="credit">ภาพจาก BENTO Scene เมนูไฟล์และกล่องเปิดไฟล์</div>


---

<!-- _class: sec -->
<!-- dense-ok: ตารางเดียว 4 แถว ปูพื้นก่อนกิจกรรม -->

<div class="when">0:45 – 1:05 ปูพื้นก่อนกิจกรรม 2–4</div>

# ปูพื้นก่อนกิจกรรม 2–4: กติกาของหน้างาน

<div class="anim-in">
<table class="prep" style="width:100%;table-layout:fixed;border-collapse:collapse;font-size:.64em;line-height:1.3;color:#fff">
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
<div class="shot"><img src="img/steps/s11/s11-crop2-client-id.webp" alt="จอ aiot-s10-07 ห้าขั้น เลข 1 ที่ขั้น 4 ต่อกลับด้วยชื่อเดิม" style="max-height:100px"></div>
<div class="credit">ภาพจาก BENTO Emulator ตัวอย่าง aiot-s10-07 (ในตัวอย่างนั้นชื่อมาจาก CLIENT_ID)</div>
</div>
<div class="dots">

① `CLIENT_ID = USERNAME + "-board"` → ขั้น 4 ต่อกลับด้วยชื่อเดิมนี้ (ภาพ ①)

</div>
</div>


---

## ลองเล่น: ชื่อเดิมกลับมาใช้ได้เมื่อบอกลาก่อนออก

<div class="play">
<div>
<div class="shot"><img src="img/steps/s11/s11-crop2-disconnect-dots.webp" alt="จอ aiot-s10-07 ออกกลางคันแล้วกลับมาใหม่ ห้าขั้น เลข 1 กล่องชื่อของคุณตามด้วย -board ว่างทันทีหลังบอกลา เลข 2 ขั้น 3 disconnect()" style="max-height:220px"></div>
<div class="credit">ภาพจาก BENTO Emulator <a href="https://ide.bentoedge.com/?example=aiot-s10-07-disconnect-frees-id" target="_blank">aiot-s10-07-disconnect-frees-id</a> (บรรทัดใน dots มาจากตัวอย่างนี้ ไม่ใช่ CLIENT ของโค้ดข้างล่าง) หลังใส่บัญชีห้องเรียนที่บรรทัด 21–22 ถ้าไม่ใส่ จะหยุดที่ขั้น 1 "ต่อ broker ไม่ได้" ภาพนี้ถ่ายกับ broker แทน ใช้ชื่อ &lt;คุณ&gt;</div>

```python
DEVICE = "eva-07"                     # เลขโต๊ะ ไม่ใช้ชื่อจริงหรือรหัสประจำตัว
CLIENT = PREFIX[:-1] + "-" + DEVICE   # ใช้ตอนยังไม่จับคู่เท่านั้น: "elder-eva-07"
link_id = None if mqtt.paired() else CLIENT   # จับคู่แล้ว None = ใช้ชื่อที่จับคู่ "eva-07"
```

</div>
<div>
<ol class="steps">
<li><span><b>เลือกบอร์ดในหน้า Welcome ก่อน</b> แล้วใน BENTO IDE กด <b>Examples</b> แล้วค้น <a href="https://ide.bentoedge.com/?example=aiot-s10-07-disconnect-frees-id" target="_blank"><code>aiot-s10-07-disconnect-frees-id</code></a> (หรือกดลิงก์นี้) แล้วกด <b>Open in Python</b></span></li>
<li><span>พิมพ์ <code>USERNAME</code> กับ <code>PASSWORD</code> ของบัญชีห้องเรียนที่บรรทัด 21–22 (ชื่อจากหน้า /me รหัสจากบัตร) หลังรันให้คืนเป็นข้อความเดิมก่อนบันทึกหรือส่งงาน</span></li>
<li><span>กด <b>Program to Device</b> ลง Eva Kit แล้วดูผลบนจอบอร์ด (บอร์ดมีปัญหา: กด <b>Run on Emulator</b>)</span></li>
</ol>
</div>
</div>

<div class="dots">

① `CLIENT_ID = USERNAME + "-board"` → กล่องล่าง ชื่อของคุณ-board ว่างทันทีหลังบอกลา (ภาพ ①)
② `result = mqtt.disconnect()` → ขั้น 3 คืน None is_connected False (ภาพ ②) ค่าที่คืนห้ามใช้ใน if

</div>


---

## ลองเล่น: ชื่อเดิมกลับมาใช้ได้เมื่อบอกลาก่อนออก (ต่อ)

<div class="play" style="display:block">
<ol class="steps" style="counter-reset:st 3">
<li><span>อ่านห้าบรรทัดบนจอ: ต่อ ส่ง ตัด ต่อกลับชื่อเดิม ส่งหลังตัด</span></li>
<li><span>อ่านบรรทัดล่าง ชื่อว่างเมื่อไร</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ใส่บัญชีแล้ว: ห้าขั้นเป็นสีเขียว และ "ชื่อ … ว่างทันทีหลังบอกลา" (<code>disconnect()</code>) แล้วต่อกลับด้วยชื่อเดิมได้ ยังไม่ใส่บัญชี: ขั้น 1 ขึ้น "ต่อ broker ไม่ได้" แล้วหยุด (ปกติ ยังไม่ใช่โค้ดพัง)</div>
<p style="font-size:.7em;margin:.3em 0"><b>กติกาข้อ 4</b> client id ไม่เกิน 23 ไบต์ ใช้ได้ A-Z a-z 0-9 <code>_</code> <code>-</code> จับคู่แล้ว <b>client id ต้องเท่ากับชื่อที่จับคู่</b> ไม่อย่างนั้น Scene ไม่ให้เข้า สองตัวใช้ id เดียวกัน ตัวเก่าถูกเตะออก <b>ผลัดกันหลุดทั้งคาบ</b></p>
</div>

<div class="shot"><img src="img/steps/s11/s11-crop2-disconnect-lower.webp" alt="ขั้น 4 และ 5 กับกล่อง ชื่อว่างทันทีหลังบอกลา ของจอ aiot-s10-07" style="max-height:110px"></div>
<div class="credit">ภาพจาก BENTO Emulator ขยายครึ่งล่างของจอ</div>


---

## สิทธิ์ตอนจับคู่ Modbus และ subscribe (ข้อ 5–7)

<div class="cols">
<div class="c55">
<div class="shot"><img src="img/steps/s11/s11-crop2-pair-roles.webp" alt="ฟอร์มจับคู่บอร์ด เลข 1 บทบาท ผู้ควบคุม เลข 2 หัวข้อ weather/gateway/status ที่ติ๊กไว้" style="max-height:260px"></div>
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
T_CMD = PREFIX + "gateway/status"   # ② ติ๊กหัวข้อนี้
PL["c"] = modbus.TCP(PLC_HOST, port=PLC_PORT,
                     unit=PLC_UNIT, timeout=1.0)
# s11_reterminal_eva_link.py
mqtt.subscribe(T_EVA)       # หัวข้อเต็ม ไม่ใช้ elder/#
listen()                    # อ่านก่อน subscribe ถัดไป
mqtt.subscribe(T_EVA_ACK)
mqtt.publish(T_EVA_CMD, json.dumps(cmd))   # ① ส่งคำสั่งได้
```

<p><b>ข้อ 5</b> พอร์ต Modbus ตาม <code>PLC_PORT</code> ในกล่อง 5 บรรทัด ชุดที่ไม่มี PLC ได้ <code>PLC_PORT = 0</code> <b>ข้อ 7</b> ใช้หัวข้อเต็ม และไม่ subscribe หัวข้อที่ตัวเองส่ง</p>
</div>
</div>

<div class="credit">subscribe publish: s11_reterminal_eva_link.py <a href="https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid" target="_blank">hmi-machine-control-scene-mid</a> (ค้นไม่เจอบน Eva Kit เปิดบน reTerminal หรือ Emulator) หัวไฟล์ <a href="https://ide.bentoedge.com/?example=hmi-datacenter-scene-mid" target="_blank">hmi-datacenter-scene-mid</a></div>

<div class="dots">

① `mqtt.publish(T_EVA_CMD, json.dumps(cmd))` → ส่งคำสั่งต้องเป็น ผู้ควบคุม (ภาพ ①)
② `T_CMD = PREFIX + "gateway/status"` → ต้องติ๊กหัวข้อนี้ในรายการ (ภาพ ②)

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

<div class="cols">
<div>

```python
def make_topics(who):        # ① สร้างครั้งเดียว พื้นที่ของบอร์ดเอง
    base = PREFIX + "dev/" + who + "/"
    T["tele"] = base + "telemetry"
    T["cmd"] = base + "cmd"
    T["ack"] = base + "ack"

# link() ใน s11_eva_field_node.py (ย่อ)
p = hasattr(mqtt, "paired") and mqtt.paired()
link_id = None if p else CLIENT
if p and type(p) is dict and p.get("device_id"):
    L["who"] = p["device_id"]     # ② หัวข้อใช้ชื่อที่จับคู่
    make_topics(L["who"])
if type(p) is dict and p.get("tls_port"):   # จับคู่ตอน Scene เปิด TLS
    L["on"] = mqtt.connect(tls=True)       # ห้ามส่งรหัสทางพอร์ตธรรมดา
else:
    L["on"] = mqtt.connect(BROKER, BROKER_PORT, client_id=link_id)
if L["on"]:
    mqtt.subscribe(T["cmd"])      # หัวข้อเดียว ไม่ใช้ wildcard
    listen()

def send(now_too):   # ③ ยังไม่มีค่าแรก = ไม่ส่ง
    if not L["live"] or V["value"] is None:
        return
```

</div>
<div>
<div class="shot"><img src="img/steps/s11/s11-crop2-code-to-screen.webp" alt="Scene ระบบอากาศ เลข 1 แถวหัวข้อในแผงข้อความ MQTT เลข 2 ชื่อบอร์ด eva-weather เลข 3 ต่อแล้ว รอค่าแรก" style="max-height:300px"></div>
<div class="credit">ภาพแทนจาก BENTO Scene ระบบอากาศ (หัวข้อเป็น weather/ ไม่ใช่ dev/&lt;ชื่อ&gt;/telemetry และค่าบนชิ้นมาจากระบบจำลอง ไม่ใช่ Eva Kit)</div>

<div class="dots">

① `def make_topics(who):` → แต่ละแถวในแผงข้อความคือหนึ่งหัวข้อ (ภาพนี้เป็นหัวข้อ weather/) (ภาพ ①)
② `L["who"] = p["device_id"]` → ชื่อบอร์ดที่จับคู่ eva-weather ในรายการ บอร์ด (ภาพ ②)
③ `if not L["live"] or V["value"] is None:` → ต่อแล้ว รอค่าแรก ยังไม่ส่ง (ภาพ ③)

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


<div class="shot"><img src="img/steps/s11/s11-crop-eva-label.webp" alt="จอ reTerminal ป้าย Eva: ข้อมูลขาด เลข 1" style="max-height:150px"></div>
<div class="credit">ภาพจาก BENTO Emulator จอ reTerminal ป้าย Eva ตอนไม่ได้ยิน Eva</div>

<div class="dots">

① `E["at"] = time.ticks_ms()` → ไม่ได้ยิน Eva เกิน 6 วินาที ป้ายขึ้น "Eva: ข้อมูลขาด" (ภาพ ①)

</div>
</div>
<div style="padding-top:.2em">
<div class="anim-in" style="font-size:.74em">
<p>Eva ส่งทุก 5 วินาที <b>และทันทีเมื่อระดับเปลี่ยน</b> ข้อความยาวเกิน 255 B ไม่ส่ง ทุกคำสั่งตอบที่ <code>.../ack</code> พร้อม <code>id</code> เดิม</p>
</div>
<div class="warn">เขียนโค้ด reTerminal <b>นอก</b>บรรทัดเครื่องหมายของ HMI Studio ไม่มี <code>ack</code> ใน 5 วินาที อย่าเชื่อว่าสำเร็จ <code>ok: 0</code> แปลว่า Eva ปฏิเสธ</div>
<div class="tip">ถ้ามีคนหรือเครื่องมือช่วยเขียนโค้ดให้ ก่อนส่ง ชี้ให้เพื่อนดูได้ว่า ① สร้าง topic ② ใช้ชื่อที่จับคู่ ③ ส่ง อยู่ตรงไหน</div>
</div>
</div>

---

<style scoped>section table{font-size:.64em} section td,section th{padding:2px 8px}</style>

## สายของฉัน: Eva วัดอะไร reTerminal แสดงอะไร

| Eva | สาย, <span class="dev eva">Eva Kit</span> วัด (อิงตัวอย่าง) | `VALUE_KEY` | <span class="dev ret">reTerminal</span> จอฐาน | ภารกิจ Scene ที่ตรวจซ้ำ |
|---|---|---|---|---|
| <img src="img/ex/aiot-s07-01-imu-vibration-monitor.webp" alt="จอเฝ้าการสั่นของเครื่องจักร" style="height:40px;filter:none"> | โรงงาน: การสั่น [`aiot-s07-01-imu-vibration-monitor`](https://ide.bentoedge.com/?example=aiot-s07-01-imu-vibration-monitor) | `vib_rms` | [`hmi-machine-control-scene-mid`](https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid) | `air_low` ผ่านแล้ว, `curtain_stop` ดูผลกับโค้ช |
| <img src="img/ex/hmi-farm-fish-pond.webp" alt="จอบ่อปลา" style="height:40px;filter:none"> | ฟาร์ม: ลูกบิดแทนหัววัดออกซิเจน [`hmi-farm-fish-pond`](https://ide.bentoedge.com/?example=hmi-farm-fish-pond) | `soil_pct`, `do_pct` | [`hmi-farm-scene-mid`](https://ide.bentoedge.com/?example=hmi-farm-scene-mid) | `fail_safe_soil` ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 |
| <img src="img/ex/aiot-s06-02-imu-fall-detection.webp" alt="จอตรวจการล้ม" style="height:40px;filter:none"> | ดูแลคน: การล้ม [`aiot-s06-02-imu-fall-detection`](https://ide.bentoedge.com/?example=aiot-s06-02-imu-fall-detection), ไอ [`hmi-ai-cough-monitor`](https://ide.bentoedge.com/?example=hmi-ai-cough-monitor) | `fall`, `tilt_deg` | [`hmi-healthcare-scene-mid`](https://ide.bentoedge.com/?example=hmi-healthcare-scene-mid), [`hmi-medical-devices-scene-basic`](https://ide.bentoedge.com/?example=hmi-medical-devices-scene-basic) | `med_cabinet` ผ่านแล้ว, `ai_cough_trend` กับ `stale_not_normal` (`hmi-healthcare-scene-mid`) ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 |
| <img src="img/ex/aiot-s08-02-mic-sound-level-meter.webp" alt="จอวัดระดับเสียง" style="height:40px;filter:none"> | อาคาร: เสียง [`aiot-s08-02-mic-sound-level-meter`](https://ide.bentoedge.com/?example=aiot-s08-02-mic-sound-level-meter), ลูกบิดแทน CO2 | `noise_db`, `co2_ppm` | [`hmi-environment-scene-mid`](https://ide.bentoedge.com/?example=hmi-environment-scene-mid), [`hmi-building-scene-basic`](https://ide.bentoedge.com/?example=hmi-building-scene-basic) | `server_room_hot` ผ่านแล้ว, `stale_gauge`, `meter_comm` ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 |
| <img src="img/ex/aiot-s10-08-real-sensor-leaves-the-board.webp" alt="จอค่าจากลูกบิดออกจากบอร์ด" style="height:40px;filter:none"> | คลัง/ร้าน: ลูกบิดแทนอุณหภูมิ [`aiot-s10-08-real-sensor-leaves-the-board`](https://ide.bentoedge.com/?example=aiot-s10-08-real-sensor-leaves-the-board) | `temp_c`, `tilt_deg` | [`hmi-logistics-scene-mid`](https://ide.bentoedge.com/?example=hmi-logistics-scene-mid), [`hmi-pos-scene-basic`](https://ide.bentoedge.com/?example=hmi-pos-scene-basic) | `fridge_door` ผ่านแล้ว, `order_fuel` ดูผลกับโค้ช |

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

<div class="play" style="display:block">
<p style="font-size:.7em;margin:.1em 0"><b>ก่อนเริ่ม</b> เปิดโค้ด IoT App คาบ 8 ของตัวเองใน BENTO IDE (ฝั่ง Eva Kit และฝั่ง reTerminal) และใบงาน <code>design-thinking/dt-4-prototype_th.md</code></p>
<ol class="steps" style="font-size:.9em">
<li><span>จดทุกบรรทัดที่มี <code>publish(</code> <code>subscribe(</code> <code>client_id=</code> <code>PLC_PORT</code> ลงตารางข้อ 2 ของใบงาน dt-4</span></li>
<li><span>เทียบกติกา 7 ข้อทีละแถว ติ๊กผ่านหรือไม่ผ่าน</span></li>
<li><span>เขียนชื่อใหม่ทุกตัวที่ไม่ผ่าน ตามหน้า "สัญญาหัวข้อของ v0: ทุกสายรูปเดียวกัน" (ทวนวิธีจาก <code>aiot-s10-01-topic-design</code> และ <code>aiot-s10-02-payload-shape</code> กด <b>Program to Device</b> ลง Eva Kit บอร์ดมีปัญหา: <b>Run on Emulator</b>)</span></li>
<li><span>นับความยาว client id ทีละตัวอักษร</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ตาราง topic ครบทุกหัวข้อที่โค้ดใช้ ทุกแถวติ๊กผ่าน 7 กติกา <b>ผ่านเมื่อ</b> โค้ชสุ่มชี้ 2 แถวแล้วบอกได้ว่าใครส่ง ใครรับ</div>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> topic ที่ต่อสตริงหลายชั้น ให้ <code>print()</code> ออกมาดู <code>PREFIX[:-1]</code> คือคำนำหน้าที่ตัด <code>/</code> ท้ายออก ผล AI อยู่ที่ <code>device/</code> ซึ่ง Scene ฟังที่นั่นที่เดียว</div>

<div class="shot"><img src="img/steps/s11/s11-crop-topic-panel-right.webp" alt="คอลัมน์หัวข้อ esi/rt1/state และ esi/rt1/seen ในแผงข้อความ MQTT" style="max-height:100px"></div>
<div class="credit">ภาพจาก BENTO Scene ช่องหัวข้อให้เทียบกับตาราง</div>


---

## กิจกรรม 2 (2/4) ส่งค่าลูกบิดจาก Eva Kit (ยังไม่ต่อ Scene)

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-s10-08-real-sensor-leaves-the-board.webp" alt="จอ aiot-s10-08 อ่านค่าจากลูกบิดแล้วส่งออก" style="max-height:250px"></div>
<div class="credit">ภาพจาก BENTO Emulator <a href="https://ide.bentoedge.com/?example=aiot-s10-08-real-sensor-leaves-the-board" target="_blank">aiot-s10-08-real-sensor-leaves-the-board</a> ต้นแบบของไฟล์เรา</div>
</div>
<div>
<div class="think" style="font-size:.7em"><b>ทาย</b> หมุนลูกบิดเกิน 85 แล้วแตะรับทราบ สถานะบนจอจะเขียนว่าอะไร</div>
<ol class="steps">
<li><span>เปิด <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/examples/s11_eva_field_node.py" target="_blank"><code>s11_eva_field_node.py</code></a> คัดลอกทั้งไฟล์ไปวางแทนโค้ดในแท็บ <b>Python</b> ของ IDE แล้วแก้ส่วน 1 (<code>DEVICE</code> <code>VALUE_KEY</code> <code>VALUE_TH</code> <code>UNIT</code> และเกณฑ์) ตามสาย</span></li>
<li><span>กด <b>Program to Device</b> ลง Eva Kit ไม่ต้องวาง 5 บรรทัด (บอร์ดมีปัญหา: เลือก <b>PSoC Edge Eval Kit</b> แล้วกด <b>Run on Emulator</b>)</span></li>
<li><span>หมุนลูกบิด POTEN ให้เกิน 70 แล้วเกิน 85 (บอร์ดมีปัญหา: หมุนที่แผง <b>Virtual Hardware Console</b>)</span></li>
<li><span>แตะ <b>รับทราบเตือน</b> บนจอ</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ป้ายมุมขวาบนเป็น <b>SIM</b> (ไม่ต่อ Scene) เลขใหญ่ตามลูกบิด สถานะ <b>ปกติ</b> → <b>เฝ้าระวัง</b> → <b>อันตราย</b> หลังแตะรับทราบขึ้น "อันตราย (รับทราบแล้ว)" <b>ผ่านเมื่อ</b> บอกได้ว่า telemetry ของเราคือ <code>&lt;PREFIX&gt;dev/&lt;ชื่อ&gt;/telemetry</code></div>
</div>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ไม่มีลูกบิด แปลว่าเลือกบอร์ดผิด ต้องเป็น <b>PSoC Edge Eval Kit</b> (reTerminal ไม่มีลูกบิด)</div>

---

## กิจกรรม 2 (3/4) จับคู่ Eva Kit กับ Scene

<p style="font-size:.64em;margin:.1em 0"><b>เปลี่ยนทาง</b> กิจกรรม 1 ใช้โหมด 1 ไม่จับคู่ ตั้งแต่หน้านี้ใช้ <b>แชร์และจับคู่</b> บอร์ดหรือ Emulator ที่จับคู่แล้วส่งใต้ <code>&lt;PREFIX&gt;dev/&lt;ชื่อที่จับคู่&gt;/</code> (ไฟล์กิจกรรม 1 คือ <code>esi/dev/&lt;ชื่อ&gt;/</code>) ชิ้นที่วางใน Scene 0.7.3 จึงค้าง 0 ค่าของหน้านี้ดูที่แผงข้อความ MQTT</p>
<p style="font-size:.66em;margin:.1em 0"><b>ก่อนเริ่ม</b> Eva Kit ต่อ Wi-Fi วงเดียวกับโน้ตบุ๊กแล้ว (การ์ด <b>Wi-Fi Setting</b> บนจอบอร์ด) ป้ายใต้แถบบนของ Scene เขียน <b>แชร์แล้ว</b> บอร์ดมีปัญหา: Run on Emulator ตามหน้า "กิจกรรม 2 (2/4) ส่งค่าลูกบิดจาก Eva Kit" แล้วใช้ผลจากหน้านั้น"</p>

<div class="shot"><img src="img/steps/s11/s11-crop-share-now.webp" alt="กล่อง แชร์ในเครือข่ายนี้เลยไหม เลข 1 ปุ่ม แชร์ตอนนี้" style="max-height:130px"></div>
<div class="credit">ภาพจาก BENTO Scene ขั้นแชร์ก่อนจับคู่</div>


---

## กิจกรรม 2 (3/4) จับคู่ Eva Kit กับ Scene (ต่อ)

<div class="play">
<div>
<div class="shot"><img src="img/steps/s11/s11-crop2-boards-list.webp" alt="รายการบอร์ดของ Scene eva-weather ต่อแล้ว รอค่าแรก เลข 1" style="max-height:200px"></div>
<div class="credit">ภาพจาก BENTO Scene ระบบอากาศ (ตัดจากรายการ บอร์ด ขยายจากภาพเต็ม) ของคุณต้องขึ้นชื่อ eva-&lt;เลขโต๊ะ&gt; แบบนี้</div>
</div>
<div>
<ol class="steps">
<li><span>ใน BENTO IDE กด <b>Connect</b> แล้วเลือกพอร์ต <b>KitProg3</b> (ต่อสาย USB ไว้แล้ว)</span></li>
<li><span>ใน Scene กดป้าย <b>แชร์แล้ว</b> แล้วกด <b>จับคู่บอร์ด</b></span></li>
<li><span>ใส่ <b>ชื่อบอร์ด</b> <code>eva-&lt;เลขโต๊ะ&gt;</code> เลือก <b>บทบาท</b> เป็น <b>เซนเซอร์ (ส่งค่าอย่างเดียว)</b> ไม่ต้องติ๊กหัวข้อ แล้วกด <b>สร้างรหัส</b></span></li>
<li><span>ที่ช่องพิมพ์ <b>TERMINAL</b> ของ IDE พิมพ์ <code>import mqtt</code> แล้วกด Enter (ถ้าไม่เห็น <code>&gt;&gt;&gt;</code> กด <b>Stop</b> ก่อน)</span></li>
<li><span>พิมพ์ <code>mqtt.pair("&lt;รหัสจากแผ่น&gt;", "&lt;IP ของ Scene&gt;", &lt;พอร์ตบนแผ่น&gt;, timeout_ms=120000)</code> แล้วกด Enter</span></li>
<li><span>เมื่อ Scene ถาม กด <b>รับเข้า</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> TERMINAL พิมพ์บรรทัดขึ้นต้น <code>[PAIR] paired as</code> ตามด้วยชื่อบอร์ด ชื่อ Eva Kit ขึ้นในรายการบอร์ดของแผ่น <b>แชร์และจับคู่</b></div>
</div>
</div>

---

## กิจกรรม 2 (3/4) จับคู่ Eva Kit กับ Scene (ต่อ) (ต่อ)

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ① <code>pair: wrong or expired code</code> กด <b>สร้างรหัสใหม่</b> ใน Scene แล้วพิมพ์ใหม่ ② <code>pair: cannot reach the Scene</code> ตรวจว่า IP ถูก Wi-Fi วงเดียวกัน และรหัสยังไม่หมดอายุ (10 นาที) ③ <code>AttributeError</code> คำว่า pair แปลว่าเฟิร์มแวร์ยังเก่า</div>

<div class="shot"><img src="img/steps/s11/s11-crop-pair-buttons.webp" alt="แผง แชร์และจับคู่ เลข 1 ปุ่ม จับคู่ BENTO IDE" style="max-height:110px"></div>
<div class="credit">ภาพจาก BENTO Scene ปุ่มจับคู่ที่รหัสต้องพิมพ์</div>


---
## กิจกรรม 2 (4/4) ส่งค่าของ Eva Kit เข้า Scene

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-s10-08-real-sensor-leaves-the-board.webp" alt="จออ่านค่าจริงจากลูกบิดแล้วส่งออก" style="max-height:180px"></div>
<div class="credit">ภาพจาก BENTO Emulator <a href="https://ide.bentoedge.com/?example=aiot-s10-08-real-sensor-leaves-the-board" target="_blank">aiot-s10-08-real-sensor-leaves-the-board</a> ที่ไฟล์ของเรายืมวิธีอ่านลูกบิด (จอจำลอง ไม่ใช่ Eva Kit จริง)</div>
</div>
</div>
<div>
<ol class="steps">
<li><span>ใช้ไฟล์ <code>s11_eva_field_node.py</code> ที่แก้ส่วน 1 แล้ว ใน Scene แผง <b>ต่อบอร์ด</b> กด <b>▸ วิธีต่อบอร์ดใหม่</b> (ถ้าพับอยู่) แล้วคัดลอกกล่อง 5 บรรทัด</span></li>
<li><span>ใน IDE ลากเลือกบรรทัด 1–6 (<code>SCENE_IP = ""</code> ถึง <code>PREFIX = "…"</code>) แล้ววางทับ</span></li>
<li><span>กด <b>Program to Device</b> รอจอ Eva Kit เปลี่ยนป้ายจาก <b>SIM</b> เป็น <b>LIVE</b></span></li>
<li><span>ใน Scene กด <b>แผงช่าง</b> (รูปประแจ) ถ้าแผงข้อความ MQTT ยังไม่ขึ้น แล้วกดตัวกรอง <b>บอร์ด</b></span></li>
<li><span>หาแถว <code>…/telemetry</code> แล้วหมุนลูกบิดข้ามเกณฑ์ ดู <code>lvl</code> เปลี่ยน</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> telemetry มาจาก<b>บอร์ด</b>ทุกราว 5 วินาที และทันทีเมื่อระดับเปลี่ยน ชื่อ Eva Kit ขึ้นในรายการบอร์ด ป้ายบนจอบอร์ดเป็น <b>LIVE</b></div>
</div>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ① ค้าง SIM แปลว่ายังไม่ได้วาง 5 บรรทัด (หรือไม่ได้เลือกบรรทัด 1–6) หรือ Wi-Fi คนละวง ② หลุดตอนส่งแถวแรก แปลว่าหัวข้ออยู่นอก <code>dev/&lt;ชื่อที่จับคู่&gt;/</code></div>

---

## กิจกรรม 2 (4/4) ส่งค่าของ Eva Kit เข้า Scene (ต่อ)

<div class="shot"><img src="img/steps/s11/s11-eva-emulator-scene-pot50.webp" alt="ซ้าย Emulator จอ Eva Kit to BENTO Scene สถานะ linked ลูกบิด Pot 50 เปอร์เซ็นต์ เลข 1 ขวา Scene ชิ้น Your Eva Kit ป้าย Knob 50 เลข 2 ถ่ายพร้อมกัน" style="max-height:300px"></div>
<div class="credit">ภาพจาก BENTO Emulator (ซ้าย) กับ BENTO Scene 0.7.3 โหมด 1 (ขวา) ถ่ายพร้อมกัน ① Pot 50 % ② Knob (%) 50 ที่ Emulator ส่งแทนบอร์ด ไม่ใช่ Eva Kit จริง</div>

<div class="see"><b>ควรเห็น</b> เลข Pot บนจอ Eva Kit ① กับเลข <b>Knob (%)</b> ในกล่องของชิ้น Eva Kit ใน Scene ② เท่ากัน (ในภาพคือ 50 กับ 50)</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> Knob ค้างที่ 0 แปลว่ายังไม่ได้วาง 5 บรรทัด หรือจอบอร์ดยังเป็น <b>SIM</b> กลับไปทำข้อ 1–3 ของหน้าก่อน</div>

---

## กิจกรรม 3 (1/4) เปิดหน้าแอปส่งต่อ แล้วตรวจการจับคู่ reTerminal

<div class="play">
<div>
<div class="shot"><img src="img/course/s10-relay-pair.webp" alt="ซ้าย แผงต่อบอร์ดของ Scene ที่แชร์แล้ว บรรทัด WebSocket ใต้กล่อง 5 บรรทัด ลงท้ายด้วย 8083/mqtt ขวา แบบฟอร์มจับคู่บอร์ด บทบาทผู้ควบคุม สั่งงานได้ และรายการหัวข้อที่ยังไม่ติ๊ก แถว farm/gateway/status" style="max-height:300px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 ฟาร์มผักที่แชร์แล้ว ① บรรทัด <b>WebSocket:</b> (IP ถูกปิดไว้ พอร์ตเป็นของเครื่องที่ถ่าย) ② ฟอร์มจับคู่บอร์ดแบบผู้ควบคุม <code>gateway/status</code> ติ๊กไว้ให้แล้ว หัวข้อคำสั่งต้องติ๊กเอง</div>
</div>
<div>
<p style="font-size:.68em;margin:.1em 0"><b>ก่อนเริ่ม</b> ทำบนโน้ตบุ๊กเครื่องที่รัน Scene มี Python 3 Scene ขึ้น <b>แชร์แล้ว</b></p>
<ol class="steps" style="font-size:.74em">
<li><span>คัดลอก <code>sessions/s12-mobile-app/app-template/</code> เป็น <code>my-app</code> (macOS: <code>rsync -a sessions/s12-mobile-app/app-template/ my-app/</code> Windows: คัดลอกใน File Explorer แล้วเปลี่ยนชื่อ)</span></li>
<li><span>ใน <code>my-app/app.js</code> แก้ <code>url</code> ของบรรทัด <code>scene:</code> ให้ตรงกับบรรทัด <b>WebSocket:</b> ในแผง <b>ต่อบอร์ด</b> (①) แล้วบันทึก</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 3 (1/4) เปิดหน้าแอปส่งต่อ แล้วตรวจการจับคู่ reTerminal (ต่อ)

<div class="play" style="display:block">
<ol class="steps" style="font-size:.74em;counter-reset:st 2">
<li><span>ใน <code>my-app</code> พิมพ์ <code>python3 -m http.server 8000</code> (Windows PowerShell: <code>py -m http.server 8000</code>) แล้วเปิด Chrome ที่ <code>http://localhost:8000/?mode=scene&amp;prefix=&lt;คำนำหน้า&gt;&amp;device=eva-07&amp;ret=ret-07</code> เปิดค้างไว้จนจบงานรวม</span></li>
<li><span>(โค้ชสาธิต) ② reTerminal ต้องจับคู่เป็น <b>ผู้ควบคุม (สั่งงานได้)</b> ติ๊ก <code>&lt;PREFIX&gt;gateway/status</code> และหัวข้อคำสั่งของตัวอย่างสาย (เช่น <code>elder/alarm/ack</code>) ในกล่อง <b>ให้บอร์ดสั่งงานที่หัวข้อเหล่านี้ได้</b> หัวข้อของ Eva ไม่ต้องติ๊ก</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ป้ายบนหัวแอปเขียน <b>ส่งต่อให้ reTerminal: เปิด</b> (โค้ชสาธิต) ชื่อ reTerminal และ Eva Kit อยู่ในรายการบอร์ดพร้อมกัน</div>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ป้ายเขียน <b>ปิด</b> ตรวจว่า <code>http.server</code> ยังรันอยู่ และ <code>url</code> ตรงกับบรรทัด <b>WebSocket:</b> ติ๊กหัวข้อไม่ครบ reTerminal จะถูกตัดตอนกดสั่ง ให้จับคู่ใหม่ (บอร์ดมีปัญหา: ดูภาพซ้ายแล้วชี้ว่าต้องติ๊กหัวข้อไหน)</div>

<div class="shot"><img src="img/steps/s11/s11-crop-relay-ticks.webp" alt="รายการหัวข้อให้ติ๊ก เลข 2 farm/gateway/status ที่ติ๊กไว้" style="max-height:120px"></div>
<div class="credit">ภาพจาก BENTO Scene (ระบบฟาร์ม) รายการหัวข้อ</div>


---
## กิจกรรม 3 (2/4) ลงจอฐานบน reTerminal ก่อนต่อ Eva

<div class="play" style="grid-template-columns:1.1fr 1fr">
<div>
<div class="shot"><img src="img/course/rt_board_hmi-elder-care-scene-basic.webp" alt="จอ reTerminal ตัวอย่าง hmi-elder-care-scene-basic บ้านพักผู้สูงอายุ 20 เตียง มีปุ่มรับทราบเตือน ป้ายมุมล่างซ้าย SIM Set SCENE_IP first" style="max-height:300px"></div>
<div class="credit">ภาพจากจอ reTerminal จริง ตัวอย่าง hmi-elder-care-scene-basic หลัง Program to Device ป้ายมุมล่างซ้าย SIM = ยังไม่ได้ใส่ที่อยู่ Scene ข้อความบนชิปประตูซ้อนกับไอคอนในจอนี้</div>
</div>
<div>
<ol class="steps">
<li><span>ถ้ายังไม่เคยจับคู่ BENTO IDE กับ reTerminal ในคาบนี้ ทำตามหน้า "จับคู่ reTerminal กับ BENTO IDE ด้วย PIN" (กิจกรรม 1 ขั้น 2) ของคาบ 6 ก่อน (PIN จากการ์ดใน IDE ใส่ที่ <b>Settings</b> › <b>BENTO IDE</b> PIN ของเจ้าของบอร์ดโค้ชบอก ตอบ <b>Yes</b> ที่ <b>Is this your board?</b>)</span></li>
<li><span>ใน BENTO IDE เลือกการ์ด <b>BENTO RPi (reTerminal)</b> กด <b>Examples</b> ค้น <code>hmi-elder-care-scene-basic</code> กด <b>Open in Python</b></span></li>
<li><span>กด <b>Program to Device</b> แล้วดูแผง <b>TERMINAL</b> กับจอ reTerminal</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> TERMINAL ขึ้น <b>Upload Successful</b> และไม่มี <code>Traceback</code> จอ reTerminal ขึ้นบ้านพักผู้สูงอายุ 20 เตียง มีปุ่ม <b>รับทราบเตือน</b> ป้ายมุมล่างซ้ายเป็น <b>SIM  Set SCENE_IP first</b></div>
<div class="hasb"><b>บอร์ดมีปัญหา:</b> กด <b>Run on Emulator</b> กับตัวอย่างเดียวกัน แล้วทำต่อหน้าถัดไปได้</div>
</div>
</div>

---
## กิจกรรม 3 (3/4) วางโค้ดรับค่า Eva Kit เหนือ while True

<div class="play">
<div>
<div class="shot"><img src="img/steps/s11/s11-crop2-link-lines.webp" alt="BENTO IDE บรรทัด 971 ถึง 973 ของไฟล์ link เลข 1 T_EVA เลข 2 T_EVA_ACK เลข 3 T_EVA_CMD" style="max-height:230px"></div>

```python
T_EVA = PREFIX + "dev/ret-07/in/eva"
T_EVA_ACK = PREFIX + "dev/ret-07/in/ack"
T_EVA_CMD = PREFIX + "dev/ret-07/out/cmd"
```

<div class="credit">ภาพจาก BENTO IDE บรรทัด 971 ถึง 973 ของไฟล์ link เลข 1 2 3 คือสามบรรทัดที่ต้องแก้ <code>ret-07</code> (ขั้น 3)</div>
</div>
<div>
<ol class="steps">
<li><span>เปิด <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/examples/s11_reterminal_eva_link.py" target="_blank"><code>s11_reterminal_eva_link.py</code></a> คัดลอกทั้งไฟล์</span></li>
<li><span>ในตัวอย่างที่เปิดค้างไว้จากหน้าที่แล้ว คลิกต้นบรรทัด <code>while True:</code> ของลูปหลัก (ชิดซ้าย ใกล้ท้ายไฟล์ นอกเครื่องหมายของ HMI Studio) กด <b>Enter</b> แล้ววางทั้งไฟล์ในบรรทัดว่างนั้น</span></li>
<li><span>แก้ <code>ret-07</code> ทั้งสามบรรทัดเป็นชื่อที่จับคู่ของ reTerminal ตัวเอง</span></li>
<li><span>ถ้าเปลี่ยน <code>VALUE_KEY</code> ในกิจกรรม 2 ให้แก้ <code>d.get("level")</code> เป็นคีย์เดียวกัน</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> หัวไฟล์ link อยู่เหนือ <code>while True:</code> และไม่มีบรรทัดแดงใน IDE</div>
</div>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> วางผิดที่ (ในช่วงที่ HMI Studio เขียน) โค้ดหายตอนเปิดโปรเจกต์ซ้ำ ให้วางใหม่เหนือ <code>while True:</code> ของลูปหลักเท่านั้น</div>

<div class="dots">

① `T_EVA = PREFIX + "dev/ret-07/in/eva"` → บรรทัด 971 หัวข้อที่รับค่า Eva (ภาพ ①)
② `T_EVA_ACK = PREFIX + "dev/ret-07/in/ack"` → บรรทัด 972 หัวข้อที่รับผลตอบ (ภาพ ②)
③ `T_EVA_CMD = PREFIX + "dev/ret-07/out/cmd"` → บรรทัด 973 หัวข้อคำสั่งถึง Eva (ภาพ ③)

</div>


---
## กิจกรรม 3 (4/4) ลงบอร์ด reTerminal แล้วดูโค้ชสาธิตรับค่าจาก Eva Kit

<div class="play">
<div>
<div class="shot"><img src="img/course/s10-f1-emu.webp" alt="BENTO Emulator บอร์ด BENTO RPi (reTerminal) เลข 1 หัวไฟล์ link เลข 2 ป้าย Eva: ไม่ได้ส่ง ไม่มีลิงก์ ที่ตำแหน่ง EVA_XY เลข 3 ปุ่ม F1 ในแผง Virtual Hardware Console" style="max-height:200px"></div>
<div class="credit">ภาพจาก BENTO IDE ไฟล์ link บน BENTO Emulator เลข 1 หัวไฟล์ link ที่วางไว้ เลข 2 ป้าย Eva "Eva: ไม่ได้ส่ง ไม่มีลิงก์" เลข 3 ปุ่ม F1 ในแผง Virtual Hardware Console</div>
</div>
<div>
<ol class="steps">
<li><span>แก้ <code>EVA_XY</code> ให้ป้าย Eva อยู่ที่ว่างของจอ (เครื่องจักร <code>(640, 130)</code>, บ้านพักผู้สูงอายุ <code>(280, 14)</code>)</span></li>
<li><span>กด <b>Program to Device</b> ลง reTerminal (จับคู่ PIN ไว้แล้วในหน้า "กิจกรรม 3 (2/4)") บอร์ดมีปัญหา: เลือกบอร์ด <b>BENTO RPi (reTerminal)</b> แล้วกด <b>Run on Emulator</b></span></li>
<li><span>กด <b>F1</b> บน reTerminal ป้าย Eva ขึ้น "Eva: ไม่ได้ส่ง ไม่มีลิงก์" แปลว่า F1 ทำงานแล้ว (บอร์ดมีปัญหา: กด <b>F1</b> ในแผง <b>Virtual Hardware Console</b> แถว USER BUTTONS)</span></li>
</ol>
<div class="see"><b>ผ่านเมื่อ</b> ป้ายขึ้นตามภาพและไฟล์ link ไม่มีบรรทัดแดง</div>
</div>
</div>

---
## กิจกรรม 3 (4/4) ลงบอร์ด reTerminal แล้วดูโค้ชสาธิตรับค่าจาก Eva Kit (ต่อ)

<div class="play">
<div>
<div class="shot"><img src="img/steps/s11/s11-coach-eva-missing.webp" alt="จอ reTerminal บน Emulator ตัวอย่าง hmi-elder-care-scene-basic ที่วางไฟล์ link ป้าย Eva: ข้อมูลขาด ใต้เลข 0 ป้ายมุมล่างซ้าย SIM" style="max-height:130px"></div>
<div class="credit">ภาพจาก BENTO Emulator ไม่มี broker: ไม่มี Eva ส่งค่า ป้ายเป็น "Eva: ข้อมูลขาด"</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 3">
<li><span>(โค้ชสาธิต) กด <b>Program to Device</b> ลง reTerminal หมุนลูกบิดบน Eva Kit ถึงอันตราย (85 ขึ้นไป) แล้วกด <b>F1</b> บน reTerminal</span></li>
</ol>
<div class="see"><b>ควรเห็น (โค้ชสาธิต)</b> ป้าย Eva เปลี่ยนตามค่าที่หมุน กด F1 แล้ว Eva ขึ้น "อันตราย (รับทราบแล้ว)" แผงข้อความ MQTT มี <code>out/cmd</code> → <code>cmd</code> → <code>ack</code> → <code>in/ack</code> ที่ <code>id</code> ตรงกัน</div>
</div>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ① ป้าย Eva ไม่ขยับ แปลว่าหน้าแอปส่งต่อปิดอยู่ หรือสะกด topic ไม่ตรงตัวต่อตัว ② หลุดตอนแตะ แปลว่าส่งนอกพื้นที่ตัวเอง ให้ใช้ <code>…/ret-07/out/cmd</code> ③ ดูแบบ <code>ack()</code> ใน <a href="https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic" target="_blank"><code>hmi-elder-care-scene-basic</code></a></div>

---

## กิจกรรม 4 ตรวจซ้ำด้วยภารกิจของ Scene หลังรวมระบบ

<div class="play">
<div>
<div style="overflow:hidden;width:563px;height:178px;border-radius:10px;border:1px solid #cfd8dc"><img src="img/guide/rb_eva_local_08.webp" alt="แท็บภารกิจผ่านครบทุกข้อใน 0.6 วินาที บอร์ดรายงานสัญญาณเตือน storm" style="display:block;max-width:none;width:1560px;margin:-686px 0 0 -982px;filter:none"></div>
<div style="overflow:hidden;width:563px;height:126px;border-radius:10px;border:1px solid #cfd8dc;margin-top:10px"><img src="img/guide/hmi_check_fixed.webp" alt="รายงานตรวจ ข้อ 9 ถึง 13" style="display:block;max-width:none;width:590px;margin:-628px 0 0 -14px;filter:none"></div>
<div class="credit">ภาพจาก BENTO Scene บน: ภารกิจผ่านตอนมีสองบอร์ด (ระบบสภาพอากาศในคู่มือ Scene 0.6.9) ล่าง: รายงานตรวจ 13 ข้อ</div>
</div>
<div>
<p style="font-size:.74em;margin:.1em 0"><b>เป้า</b> รวมระบบแล้วภารกิจของสายยังผ่าน และผลตรวจ 13 ข้อไม่แย่กว่าคาบ 10</p>
<ol class="steps">
<li><span>Eva Kit และ reTerminal LIVE พร้อมกัน แตะ <b>ส่งสถานะ</b> 1 ครั้ง (โรงงาน: เปิด coil 0 แล้ว coil 1 ในแท็บ <b>สวิตช์</b> ก่อน)</span></li>
<li><span>แผง <b>เหตุขัดข้อง</b> แท็บ <b>ภารกิจ</b> (กด <b>ใช้ ×N</b> ถ้าขึ้น) กด <b>เริ่ม</b> ที่ภารกิจของสาย ชุดที่มี PLC ดูการ์ด <b>บอร์ดอ่าน PLC</b> ยังนับเพิ่ม</span></li>
<li><span>ใน IDE กด <b>Download .py</b> ทีละโปรแกรม แล้วใน Scene กด <b>ไฟล์ › ตรวจ BENTO App ตามมาตรฐาน…</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> การ์ดภารกิจขึ้นผลพร้อมเหตุผล "ผ่านแล้ว" ขึ้น <b>ผ่าน</b> เมื่อรันเดี่ยวใน Emulator ส่วนอื่นดูผลกับโค้ช <b>ยังตัดสินไม่ได้</b> ไม่ใช่ ไม่ผ่าน กด <b>เริ่ม</b> ใหม่ <b>ผ่านเมื่อ</b> 13 ข้อของ reTerminal ไม่แย่กว่าคาบ 10 (ยกเว้นข้อ 2) และไฟล์ Eva ผ่านข้อ 1, 6, 7, 8</div>
<div class="hasb"><b>ไม่มีบอร์ด:</b> รัน <code>hmi-pos-scene-basic</code> บน Emulator แบบคาบ 10 แล้วเริ่ม <code>fridge_door</code> ส่วนขั้นตรวจ 13 ข้อทำได้เลย</div>
</div>
</div>

---

## กิจกรรม 4 ตรวจซ้ำด้วยภารกิจของ Scene หลังรวมระบบ (ต่อ)

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ① เคยผ่านแต่ตอนนี้ไม่ผ่าน มักเพราะลูปช้าจนอ่าน MQTT ไม่ทัน เรียก <code>listen()</code> หลัง subscribe ทุกครั้ง ② ข้อ 2 FAIL แปลว่า topic ไม่ได้ขึ้นต้นด้วย <code>PREFIX +</code> ③ ข้อ 5 FAIL แปลว่าป้ายเริ่มต้นไม่มี "ยังไม่มีข้อมูล / No data yet"</div>

<div class="shot"><img src="img/steps/s11/s11-crop-mission-rows.webp" alt="รายงานภารกิจ แถว PASS และ FAIL ของแต่ละข้อ" style="max-height:110px"></div>
<div class="credit">ภาพจากรายงานตรวจ BENTO App (E17) แถว PASS และ FAIL คนละรายงานกับภารกิจของ Scene แต่อ่านแถวแบบเดียวกัน</div>


---

## งานรวม (1/2) สาธิตต้นแบบ v0: เตรียมแล้วทำให้เกิดเหตุ 2 ทาง

<div class="play">
<div>
<div class="shot"><img src="img/steps/s11/s11-p29-gap.webp" alt="Scene แผงช่าง เลข 1 แผงข้อความ MQTT เลข 2 เหตุขัดข้องม่านแสงถูกบังขณะแท่นอัดลงที่กดแล้ว" style="max-height:300px"></div>
<div class="credit">สาธิต 2 นาที เปิดแผงข้อความ MQTT ไว้ตลอด ภาพจาก BENTO Scene ฉากตัวอย่างที่ไม่มีบอร์ดต่อ เลข 1 และ 2 ตรงกับข้อ 1 และ 2 ข้อ 3–4 (ลูกบิด Eva และการรับทราบ) ไม่อยู่ในภาพ เส้นทางทั้งหมดดูผังในหน้า "สัญญาหัวข้อของ v0: ทุกสายรูปเดียวกัน"</div>
</div>
<div>
<p style="font-size:.74em;margin:.1em 0"><b>เป้า</b> ให้โค้ชเห็นภายใน 2 นาทีว่าข้อมูลวิ่งครบวงของหน้างาน</p>
<ol class="steps">
<li><span>ก่อนจับเวลา: Scene เดิน, reTerminal LIVE, Eva LIVE (สองชื่อในรายการบอร์ด), หน้าแอปส่งต่อ <b>เปิด</b>, แผงข้อความ MQTT เปิดไว้</span></li>
<li><span>แผง <b>เหตุขัดข้อง</b> กดเหตุที่เห็นผลเร็ว (เช่น ม่านแสง)</span></li>
<li><span>หมุนลูกบิดบน Eva จนอันตราย</span></li>
<li><span>บนจอ reTerminal แตะรับทราบของ Scene แล้วกด <b>F1</b> รับทราบของ Eva</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> reTerminal แสดงทั้งสองเหตุ แผงข้อความมีแถว <code>ack</code> จาก Eva</div>
<div class="hasb"><b>ไม่มีบอร์ด:</b> ทำเหตุในแผง <b>เหตุขัดข้อง</b> แล้วดูผลบน Scene กับ Emulator (PSoC Edge Eval Kit และ BENTO RPi (reTerminal)) แล้วชี้ 6 ขั้นบนผังว่าวิ่งผ่านหัวข้อไหน</div>
</div>
</div>

---

## งานรวม (1/2) สาธิตต้นแบบ v0: เตรียมแล้วทำให้เกิดเหตุ 2 ทาง (ต่อ)

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ใช้เวลาเกิน 2 นาที ให้ซ้อมคนเดียวอีกรอบแล้วดูว่าขั้นไหนช้า เหตุที่ค่อย ๆ ไต่ขึ้นช้าเกินไป เลือกเหตุที่เห็นผลเร็ว</div>

<div class="shot"><img src="img/steps/s11/s11-crop-scene-center.webp" alt="หน้างานโรงงานใน Scene ชิ้นที่ขึ้นค่าสด" style="max-height:110px"></div>
<div class="credit">ภาพจาก BENTO Scene หน้างานเครื่องจักร (machine_control)</div>


---

## งานรวม (2/2) ต้นแบบ v0: ตัดสาย รีเซ็ต แล้วชี้เส้นทาง

<div class="play">
<div>
<div class="shot"><img src="img/guide/rb_eva_local_03.webp" alt="บอร์ดสองตัวขึ้นในรายการพร้อมกัน" style="max-height:170px"></div>
<div class="credit">สาธิต 2 นาที เปิดแผงข้อความ MQTT ไว้ตลอด ภาพจาก BENTO Scene</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 5">
<li><span>ปิดแท็บหน้าแอปส่งต่อ 10 วินาที ป้าย Eva บน reTerminal ขึ้น <b>Eva: ข้อมูลขาด</b> (ไม่ใช่ปกติ และไม่ใช่ 0 ตรงกับภารกิจ <code>stale_gauge</code> <code>stale_not_normal</code> <code>fail_safe_soil</code>, <code>stale_gauge</code> กับ <code>fail_safe_soil</code> ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10, <code>stale_not_normal</code> ของ <code>hmi-healthcare-scene-mid</code> ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10)</span></li>
<li><span>เปิดแท็บกลับ (Cmd+Shift+T, Windows Ctrl+Shift+T) ป้าย Eva กลับมา</span></li>
<li><span>กด <b>รีเซ็ตระบบ</b> ใน Scene ทุกจอกลับปกติ</span></li>
<li><span>ชี้ในใบงาน dt-4 ว่าแต่ละขั้นวิ่งผ่านหัวข้อไหน</span></li>
</ol>
<div class="boss"><b>ควรเห็น:</b> ป้าย Eva ขึ้น <b>Eva: ข้อมูลขาด</b> แล้วกลับมาเมื่อเปิดแท็บ, <b>ผ่านเมื่อ:</b> ครบทุกขั้นใน 2 นาที (บอร์ดมีปัญหา: ชี้เส้นทางครบบนผัง) และ dt-4 ข้อ 1, 2 และเช็กลิสต์ v0 ข้อ 1, 2, 3, 5</div>
</div>
</div>

---

## งานรวม (2/2) ต้นแบบ v0: ตัดสาย รีเซ็ต แล้วชี้เส้นทาง (ต่อ)

<div class="tip">① ซ้อมคนเดียว 1 รอบพร้อมจับเวลา ② ขั้นไหนพัง บอกได้ว่าพังตรงไหนและเห็นจากแถวไหน ยังนับว่าเข้าใจระบบ ③ ให้เพื่อนสายเดียวกันช่วยดูแผงข้อความระหว่างซ้อม</div>

<div class="shot"><img src="img/steps/s11/s11-crop-mqtt-panel.webp" alt="แผงข้อความ MQTT ที่ใช้ดูว่าข้อความวิ่งแถวไหน" style="max-height:100px"></div>
<div class="credit">ภาพจาก BENTO Scene (เครื่องจักร) แผงข้อความ MQTT</div>


---

## จอแย่ vs จอดี: เลขค้างที่ไม่บอก กับจอที่บอกว่าค่ายังออกไม่ได้ (LVGL ขั้น 9)

<div class="duo">
<figure><img src="img/steps/s11/s11-pvg-poor.webp" alt="จอ Emulator โปรไฟล์ Eva Kit ขึ้น 25 (เลข 1) กับโปรไฟล์ reTerminal ขึ้น 80 (เลข 2) ไม่มีป้ายบอกสถานะสาย" style="max-height:190px"><figcaption><b>ก่อน</b> จอ Eva Kit กับจอ reTerminal ขึ้นเลขไม่ตรงกัน แต่ไม่มีจอไหนบอกว่าเลขไหนเก่า (ภาพประกอบจากการรัน Emulator สองครั้ง ใช้ตัวอย่างที่ตัดป้ายบอกสายออกสี่อย่าง ไม่ใช่ตัวอย่างต้นฉบับ)</figcaption></figure>
<figure><img src="img/steps/s11/s11-pvg-good.webp" alt="จอ aiot-s12-05-hmi-survives-offline บน Emulator เลข 1 ป้าย net: offline และตัวนับ ส่งไม่ออก เลข 2 ป้าย MQTT: ออฟไลน์" style="max-height:190px"><figcaption><b>หลัง</b> <code>aiot-s12-05-hmi-survives-offline</code> จอยังวาดค่าต่อ ป้าย <b>net</b> กับตัวนับ <b>ส่งไม่ออก</b> บอกว่าค่านี้ออกไปแล้วหรือยัง</figcaption></figure>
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

<div class="shot"><img src="img/steps/s11/s11-crop-pvg-good-offline.webp" alt="จอที่บอกว่า net offline และ ส่งไม่ออก 35 เลข 1 และ 2" style="max-height:110px"></div>
<div class="credit">ภาพจาก BENTO Emulator จอดี บอกว่าค่ายังออกไม่ได้</div>


---

## จอแย่ vs จอดี: เลขค้างที่ไม่บอก กับจอที่บอกว่าค่ายังออกไม่ได้ (LVGL ขั้น 9) (ต่อ) (ต่อ)

<div class="think"><b>อันไหนที่โรงงาน/SME ยอมจ่าย เพราะอะไร</b><br>ลองคิดต่อ (ข้อสันนิษฐาน ไม่ใช่ข้อเท็จจริง): ไม่มีใครตัดสินใจจากเลขเก่าโดยไม่รู้ตัว. เห็นด้วยไหม เพราะอะไร</div>

<div class="credit">ภาพจาก BENTO Emulator สีเทาเป็นปกติ สีมีไว้บอกความผิดปกติ ตัวเลขจากผู้ผลิต: ABB (2017) เขียนว่าผู้ควบคุมที่ใช้จอแบบ high-performance HMI มีโอกาสเห็นความผิดปกติก่อนสัญญาณเตือนมากกว่าราว 5 เท่า โดยอ้างงานวิจัยที่ไม่ระบุชื่อ</div>

<div class="shot"><img src="img/steps/s11/s11-crop-pvg-poor-left.webp" alt="จอแย่ ขึ้นเลข 25 โดยไม่บอกว่าค่าเก่า" style="max-height:110px"></div>
<div class="credit">ภาพจาก BENTO Emulator จอแย่ เลขค้างไม่บอกอะไร</div>


---

## ความสามารถเพิ่มเติม (ไม่บังคับ) และลองต่อเอง

<div class="trio">
<figure><img src="img/ex/hmi-ai-machine-vibration.webp" alt="จอสุขภาพเครื่องจักรจากการสั่น"><figcaption><b>เพิ่มเติม 1</b> <span class="dev eva">Eva เท่านั้น</span> ผล AI ขึ้นป้าย: ส่งไป <code>&lt;PREFIX&gt;device/&lt;รหัส&gt;/ai/inference</code> ตาม <code>ai_payload()</code> เปิดสวิตช์ในตัวจำลองอุปกรณ์ อธิบายแท็ก <b>ลิงก์ยังไม่ยืนยัน</b></figcaption></figure>
<figure><img src="img/ex/aiot-s12-04-heartbeat-and-alert.webp" alt="จอ heartbeat และ alert"><figcaption><b>เพิ่มเติม 2</b> <span class="dev ret">reTerminal</span> รู้เมื่อ Eva เงียบ: ไม่มี telemetry เกิน 15 วินาที ขึ้น "Eva Kit ขาดการติดต่อ" (อิง <code>aiot-s12-04</code> และ <code>aiot-s12-05</code>, บอร์ดมีปัญหา: กด Stop ที่แท็บ Emulator ของ Eva) ภารกิจที่ตรงเรื่องนี้: <code>stale_gauge</code> (ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 โดยตัวอย่างคือ <code>hmi-environment-scene-mid</code>) <code>stale_not_normal</code> (ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 โดยตัวอย่างคือ <code>hmi-healthcare-scene-mid</code>)</figcaption></figure>
<figure><img src="img/ex/aiot-s04-13-confirm-before-acting.webp" alt="จอสั่งของจริงต้องยืนยันก่อน"><figcaption><b>เพิ่มเติม 3</b> คำสั่งที่สอง <code>{"cmd":"set","warn":60,"id":n}</code> พร้อมหน้าต่างยืนยันก่อนส่ง แสดงผลจาก <code>…/ack</code></figcaption></figure>
</div>

<div class="credit">ภาพจาก BENTO Emulator, <a href="https://ide.bentoedge.com/?example=hmi-ai-machine-vibration" target="_blank">hmi-ai-machine-vibration</a>, <a href="https://ide.bentoedge.com/?example=aiot-s12-04-heartbeat-and-alert" target="_blank">aiot-s12-04-heartbeat-and-alert</a>, <a href="https://ide.bentoedge.com/?example=aiot-s04-13-confirm-before-acting" target="_blank">aiot-s04-13-confirm-before-acting</a></div>

---

## ความสามารถเพิ่มเติม (ไม่บังคับ) และลองต่อเอง (ต่อ)

<div class="tip"><b>ลองต่อเอง</b> เปิด <a href="https://ide.bentoedge.com/?example=hmi-appliances-scene-basic" target="_blank"><code>hmi-appliances-scene-basic</code></a> กด <b>Program to Device</b> ลง Eva Kit หรือ reTerminal (บอร์ดมีปัญหา: <b>Run on Emulator</b>) แล้วดูว่าหน้างานเครื่องใช้ไฟฟ้าส่งค่าอะไรเข้า Scene และวางชิ้นของ Eva Kit ไว้ตรงไหนได้บ้าง</div>

<div class="shot"><img src="img/steps/s11/s11-crop-appliances-example.webp" alt="จอตัวอย่าง hmi-appliances-scene-basic หอพัก ห้องซักผ้าและห้อง 101 ไฟ 2044 วัตต์ ตู้น้ำดื่ม RO ปุ่มส่งสถานะ" style="max-height:230px"></div>

<div class="credit">ภาพจาก BENTO IDE: จอของตัวอย่าง <a href="https://ide.bentoedge.com/?example=hmi-appliances-scene-basic" target="_blank">hmi-appliances-scene-basic</a> (ที่อยู่เครื่องบนจอถูกปิดด้วยกล่องทึบ)</div>

---

## ผสมจริง + จำลอง ขั้น B และโบรกเกอร์ห้องเรียน broker.bentoedge.com

<div class="quest"><b class="lv">ผสมจริง + จำลอง</b> บอร์ด Eva สั่งอุปกรณ์จำลองของระบบ<br><b>ทำ:</b> ภารกิจกลุ่มเครื่องจักร <code>curtain_stop</code> (ดูผลกับโค้ช) ใช้ Eva Kit สั่งเครื่องจำลองหยุด สายอื่นหาภารกิจที่ Eva สั่งได้ในตารางสนามของฉัน แล้วชี้ว่าอุปกรณ์ไหนในระบบเป็นของจำลอง บอร์ดมีปัญหา: ใช้ Eva Kit ใน Emulator แทน<br><b>ผ่านเมื่อ:</b> ชี้ได้ว่าอุปกรณ์ไหนถูกสั่ง และป้ายอุปกรณ์นั้นยังเป็น <b>จำลอง</b> ขั้นเต็มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/HYBRID_th.md" target="_blank">ผสมจริง + จำลอง</a></div>

<div class="quest"><b class="lv">โบรกเกอร์ห้องเรียน</b> ค่าเริ่มต้นของคาบนี้: Eva Kit และ reTerminal ใช้ broker ของ Scene ที่จับคู่ ไม่ต้องพิมพ์ broker (หน้าแอปคาบ 12 ใช้โหมด <code>class</code> ได้)</div>

<div class="shot"><img src="img/steps/s11/s11-crop-curtain-mission.webp" alt="การ์ดภารกิจ ม่านแสงถูกบัง เครื่องอัดต้องหยุด ขึ้น ผ่าน เลข 2" style="max-height:100px"></div>
<div class="credit">ภาพจาก BENTO Scene ภารกิจ curtain_stop ขึ้นผ่าน</div>


---

## ผสมจริง + จำลอง ขั้น B และโบรกเกอร์ห้องเรียน broker.bentoedge.com (ต่อ)

<div class="quest"><b class="lv">โบรกเกอร์ห้องเรียน</b> <b>ทางเลือก ส่ง Eva Kit เข้า <code>broker.bentoedge.com</code> ด้วย TLS พอร์ต <code>8886</code>:</b> เตรียมชื่อผู้ใช้จากหน้า <code>/me</code> กับรหัสผ่านบนบัตร (รหัสหาย กด <b>ขอรหัสผ่าน MQTT ใหม่</b> ที่ <code>/me</code> รหัสใหม่แสดงครั้งเดียว รหัสเก่าใช้ไม่ได้) Eva Kit ต้องเฟิร์มแวร์ 1.13.4 ขึ้นไป บอร์ดมีปัญหา: ข้ามส่วนนี้ได้
<ol style="margin:.2em 0 .2em 1.2em">
<li>ใน <code>s11_eva_field_node.py</code> เปลี่ยน <code>USE_CLASS_BROKER = False</code> เป็น <code>True</code> แล้วกด <b>Program to Device</b></li>
<li>จอ Eva Kit ขึ้นฟอร์ม <b>บัญชีโบรกเกอร์ห้องเรียน</b> แตะช่อง <b>ชื่อผู้ใช้</b> พิมพ์ชื่อผู้ใช้ แตะช่อง <b>รหัสผ่าน</b> พิมพ์รหัสผ่าน แล้วแตะ <b>เชื่อมต่อ</b></li>
</ol>
<b>ผ่านเมื่อ:</b> บอกได้ว่าข้อมูลของทีมวิ่งผ่าน broker ไหน (ส่งเข้า <code>bento/&lt;ชื่อผู้ใช้&gt;/elder/dev/&lt;ชื่อบอร์ด&gt;/...</code>) รหัสผิด จอขึ้น "ต่อไม่ได้ รหัสผิดหรือไม่มีสิทธิ์ รันใหม่" ลองได้ครั้งเดียวต่อรหัสที่พิมพ์ ให้กด <b>Program to Device</b> ใหม่</div>

<div class="shot"><img src="img/steps/s11/s11-crop-tls-board.webp" alt="จอบอร์ดตัวอย่างส่งแบบเข้ารหัส TLS" style="max-height:100px"></div>
<div class="credit">ภาพแทนจากตัวอย่าง aiot-s11-07-real-reading-over-tls ไม่ใช่ฟอร์มบัญชี</div>


---

## ผสมจริง + จำลอง ขั้น B และโบรกเกอร์ห้องเรียน broker.bentoedge.com (ต่อ 2)

<div class="tip" style="font-size:.66em">ทางหลักคือ TLS พอร์ต <code>8886</code> (ใบรับรองสาธารณะ ไม่ต้องติดตั้งไฟล์) ใช้ได้กับ Eva Kit reTerminal โมดูล MQTT ใช้พอร์ต <code>1884</code> (ไม่เข้ารหัส) โค้ชบอกค่าที่ใช้ Eva Kit เฟิร์มแวร์เก่ากว่า 1.13.4 ใช้ทางสำรอง <code>1884</code> (ไม่เข้ารหัส) <code>mosquitto</code> และ Python (paho 2) ใช้ได้ทั้งสองพอร์ต MQTT Explorer ให้ใช้ทางจับคู่กับ Scene ตามเดิม หน้าเว็บใช้ <code>wss</code> <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/CLASS_BROKER_th.md" target="_blank">ค่าที่ต้องใช้ topic และเมื่อต่อไม่ได้</a></div>

<!-- nopic-ok: ตารางพอร์ตของ broker ห้องเรียน ไม่มีภาพ broker ห้องเรียนในรีโป -->

---

## สนามของฉัน: ทำภารกิจของกลุ่ม

<div class="cols"><div>

<div class="quest"><b class="lv">หน้างานของกลุ่ม</b> รันตัวอย่างของกลุ่มบน Emulator (หรือบนบอร์ดถ้าพร้อม) และให้ภารกิจตัดสิน<br><b>ทำ:</b> กลุ่ม A และ B ใช้ <code>-scene-basic</code> กลุ่ม C และ D ใช้ระดับกลาง กลุ่ม A เปิดสวิตช์ 0 และ 1 ของ PLC ก่อนเริ่ม <code>hmi-machine-control-scene-basic</code> (กลุ่ม A) ค้นไม่เจอบน Eva Kit และ <code>hmi-farm-scene-basic</code> (กลุ่ม B) ถูกซ่อนบน Eva Kit เพราะหน่วยความจำภาพ ให้เปิดด้วยลิงก์ <code>?example=</code> แล้วรันบน Emulator (แท็บลิงก์ไม่ได้ Connected กับบอร์ด)<br><b>ควรเห็น:</b> ชื่อบอร์ดขึ้นในแผงต่อบอร์ด และการ์ดภารกิจขึ้นผลพร้อมเหตุผล (ดูผลของกลุ่มกับโค้ช) <b>ผ่านเมื่อ:</b> มีภาพผลภารกิจพร้อมเหตุผลของกลุ่มตัวเอง</div>

<div class="tip">สี่ขั้นทุกคาบ: ① ทายจากการ์ดภารกิจ ② คลิก <code>on_&lt;id&gt;()</code> ในแผง OUTLINE แล้วรันบนบอร์ดหรือ Emulator ที่ต่อ Scene ③ แก้ให้เป็นของฉัน ④ ให้ภารกิจตัดสิน ตารางกลุ่มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/MY_SCENE_th.md" target="_blank">สนามของฉัน</a></div>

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

<div class="shot"><img src="img/steps/s11/s11-real-eva-scene-knob91-warning.webp" alt="ชิ้น Eva Kit ใน Scene Knob 91 เลข 1 และสามเหลี่ยมเตือนเลข 2" style="max-height:150px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.3 ① Knob 91 ② สามเหลี่ยมเตือน</div>

