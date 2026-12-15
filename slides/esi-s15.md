---
marp: true
theme: default
paginate: true
transition: fade
header: "[หน้าหลักคอร์ส](../index.html#s15)"
title: "คาบที่ 15 Demo Day: Embedded Systems Integration"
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
section.sec figcaption, section.sec .credit { color:#e3f2fd; }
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
/* ---- รอบเขียนใหม่ 12-08: ด่าน ศัพท์ ถ้าไม่เห็นแบบนี้ ปูพื้น การบ้าน ---- */
section.sec table.prep th, section.sec table.prep td { background:rgba(0,0,0,.28); color:#fff; border:1px solid rgba(255,255,255,.4); padding:.3em .5em; text-align:left; vertical-align:top; } section.sec table.prep th { background:rgba(0,0,0,.5); } section.sec table.prep tr { background:none; }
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
.sbs{display:block} .sbs .steps{font-size:.8em} .sbs .steps li{align-items:center;margin:.2em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:52%;max-height:104px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

<!-- _class: cover -->
<!-- _paginate: false -->

![bg right:44% vertical contain](img/course/s00-thumb.webp)
![bg contain](img/ex/hmi-logistics-scene-basic.webp)

# คาบ 15 Demo Day

## สาธิต MVP 5 นาที ตอบคำถาม แล้วแก้โค้ดสด

> **ของพังกลางทาง บอกว่าพังตรงไหน แล้วสาธิตต่อ**

Embedded Systems Integration คาบ 15 จาก 15

---

## วันนี้จะทำอะไร: ซ้อมสาธิตให้ครบเกณฑ์ 5 นาที

<style scoped>table{font-size:.62em} td,th{padding:1px 8px} td img{height:36px !important}</style>

| ภาพ | วันนี้ทำอะไร | ใช้จริงที่ไหน |
|---|---|---|
| <img src="img/course/s00-thumb.webp" alt="BENTO Scene เปิดชุดระบบ" style="filter:none"> | **กิจกรรม 1 ตั้งโต๊ะ 30 วินาที** ลง <code>hmi-logistics-scene-basic</code> บน Eva Kit ด้วย <b>Program to Device</b> แล้วเปิด Scene | ช่างเปิดเครื่องที่หน้างานให้พร้อมก่อนผู้จัดการมาดู |
| <img src="img/steps/s15/s15-crop-modes.webp" alt="ตัวช่วยตั้งค่าของ Scene การ์ดสามโหมด" style="filter:none"> | **กิจกรรม 2 เล่าปัญหาและทางแก้ 1 นาที** ชี้สายโซ่ I/O → บอร์ด → จอ → Scene แล้วบอกโหมดที่ใช้ | ผู้จัดการคลังต้องรู้ว่าระบบช่วยใคร ก่อนตัดสินใจใช้ |
| <img src="img/steps/s15/s15-cold-pass.webp" alt="การ์ดภารกิจของ Scene ขึ้น ผ่าน ภารกิจคนติดในห้องแช่แข็ง" style="filter:none"> | **กิจกรรม 3 สาธิตสดครบเส้นทาง** ซ้อมกับภารกิจ <code>man_trap</code> ที่ Scene ตัดสินว่าผ่าน | คนติดในห้องแช่แข็ง ระบบต้องเตือนทุกครั้ง |

---

## วันนี้จะทำอะไร: ซ้อมสาธิตให้ครบเกณฑ์ 5 นาที (ต่อ)

<style scoped>table{font-size:.62em} td,th{padding:1px 8px} td img{height:36px !important}</style>

| ภาพ | วันนี้ทำอะไร | ใช้จริงที่ไหน |
|---|---|---|
| <img src="img/steps/s15/s15-tile-offline.webp" alt="จอตัวอย่าง aiot-s12-05 ขณะเน็ตหลุด ขึ้น net offline" style="filter:none"> | **กิจกรรม 4 ของพังแล้วจอบอก** ถอดเน็ตบนบอร์ดจริง <code>aiot-s12-05-hmi-survives-offline</code> | เน็ตโรงงานหลุดตอนดึก จอหน้างานต้องบอกว่าค่าไม่สด |
| <img src="img/course/s15-man-trap-edit.webp" alt="แท็บภารกิจของ Scene ขึ้น Fail เพราะชื่อคำเตือนผิด" style="filter:none"> | **งานรวม ตอบคำถามและแก้สด** ซ้อมแก้ <code>man_trap_FZ2</code> เป็น <code>man_trap_FZ3</code> (หลังวาง 5 บรรทัดคือบรรทัด 553) แล้วแก้กลับ | ชื่อเตือนผิดตัวเดียว ระบบเฝ้าระวังก็มองไม่เห็นเหตุ |
| <img src="img/ex/hmi-ev-scene-pro.webp" alt="จอ hmi-ev-scene-pro ภาพรวมลานจอดรถไฟฟ้า" style="filter:none"> | **ไม่บังคับ ดูหลายไซต์ในภาพเดียว** ลง <code>hmi-ev-scene-pro</code> บน Eva Kit ด้วย Program to Device อีกสองไซต์ดูจากภาพ | สำนักงานใหญ่เห็นสามไซต์ในภาพรวมเดียว |

<div class="hasb"><b>บอร์ดมีปัญหา:</b> ใน <b>BENTO IDE</b> กด <b>Run on Emulator</b> กับไฟล์เดียวกัน แล้วทำกิจกรรมต่อได้</div>

---

## วันนี้จะทำอะไร: ซ้อมสาธิตให้ครบเกณฑ์ 5 นาที (ต่อ 2)

<div class="credit">เวลาในแถบ = นาฬิกาของงาน (ชั่วโมง:นาที) ส่วน 5:00 และ 2:30 = นาที:วินาที</div>
<div class="timeline">
<div style="flex:10;background:#37474f"><b>0:00</b>เปิดงาน</div>
<div style="flex:56;background:#124e78"><b>0:10</b>สาธิต<br>คนที่ 1–7</div>
<div style="flex:10;background:#ff9f1c"><b>1:06</b>พัก</div>
<div style="flex:48;background:#124e78"><b>1:16</b>สาธิต<br>คนที่ 8–13</div>
<div style="flex:16;background:#8e24aa"><b>2:04</b>เดินชม</div>
<div style="flex:20;background:#1aa39a"><b>2:20</b>สะท้อนคิด</div>
<div style="flex:15;background:#ef6c00"><b>2:40</b>ก้าวต่อไป</div>
<div style="flex:5;background:#c62828"><b>2:55</b></div>
</div>

<div class="doors">
<div><b>ชอบลงมือก่อน</b><br>ซ้อมสาธิตกับเพื่อน 1 รอบ จับเวลา 5:00</div>
<div><b>ชอบอ่านหลักก่อน</b><br>อ่านหน้า "ช่องละ 8 นาที: ตัดที่ 5:00 และกรรมการต้องเห็นครบ 5 ขั้น" ก่อน</div>
<div><b>ชอบดูตัวอย่างก่อน</b><br>ดูหน้า "จอแย่ vs จอดี: สไลด์บรรยาย กับภาพก่อนและหลังที่มีตัวเลข"</div>
</div>

<div class="credit">ทุกคนมี Eva Kit และ reTerminal ทำบนบอร์ดของตัวเอง ภาพภารกิจจาก BENTO Scene 0.7.4 ใบงาน sessions/s15-demo-day/README.md</div>

<div class="shot"><img src="img/steps/s15/s15-crop-pvg-pair.webp" alt="ภาพคู่ก่อนและหลังจากหน้า จอแย่ vs จอดี ซ้าย สไลด์ข้อความล้วนที่ทีมผู้สอนทำ ขวา จอ hmi-ev-scene-pro ใน Emulator" style="max-height:130px"></div>
<div class="credit">ภาพคู่จากหน้า "จอแย่ vs จอดี" ซ้ายสไลด์ตัวอย่างที่ทีมผู้สอนทำ ขวาจอ <code>hmi-ev-scene-pro</code> ใน BENTO Emulator</div>

---

## ด่านของคาบ: โค้ชติ๊ก 3 ข้อ และเกณฑ์ 100 คะแนน

<div class="think" style="margin-top:0;font-size:.72em"><b>ด่าน 0 (ก่อนคนแรกขึ้น)</b> ไฟล์ล่าสุดเปิดใน BENTO IDE มีสำเนา <code>v_ok</code> และคลิปสำรองอยู่ในเครื่อง โชว์เพื่อน 1 คน</div>

<ul class="gate" style="font-size:.7em">
<li><span><b>ด่าน 1</b> เริ่มพูดภายใน 30 วินาที และสไลด์ของเราชื่อ "ผังข้อมูล 4 ชิ้น" มีสายโซ่ครบ 4 กล่องพร้อมชื่อโหมดที่ใช้ (กิจกรรม 1–2)</span></li>
<li><span><b>ด่าน 2</b> กรรมการเห็นครบ 5 ขั้น ของพังแล้วจอบอก (บอร์ดจริงถอดเน็ต Emulator ให้ broker ปฏิเสธ) และจบภายใน 5:00 (กิจกรรม 3–4)</span></li>
<li><span><b>ด่าน 3</b> ตอบคำถามโค้ดด้วยคำของตัวเอง แก้ 1 จุดแล้วเห็นผลบนจอภายใน 2 นาที (งานรวม)</span></li>
</ul>

<div class="shot"><img src="img/steps/s15/s15-cold-pass.webp" alt="การ์ดภารกิจของ Scene ขึ้น ผ่าน ครบทุกข้อ ภารกิจคนติดในห้องแช่แข็ง" style="max-height:100px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.4</div>

---

## ด่านของคาบ: โค้ชติ๊ก 3 ข้อ และเกณฑ์ 100 คะแนน (ต่อ)

<div style="font-size:.6em">

| หมวด | เต็ม | กรรมการให้เต็มเมื่อเห็น | คุณทำให้เห็นอย่างไร |
|---|---|---|---|
| อธิบายได้ | 20 | อธิบายเส้นทางข้อมูลและโค้ดที่ถูกถาม ด้วยคำของตัวเอง | ฟังคำถามจบ ชี้บรรทัดในโค้ด ตอบด้วยคำของตัวเอง |
| แก้สดได้ | 20 | แก้ตามที่ขอ รันแล้วเห็นผลภายใน 2 นาที | ซ้อมจากหน้า "ซ้อมแก้สด 2 นาที: ทำให้ภารกิจไม่ผ่าน แล้วแก้กลับ" |
| ของที่ฉันทำเอง 3 อย่าง | 15 | ครบ 3 อย่าง เปลี่ยนพฤติกรรมจริง มาจากผู้ใช้ | ชี้ 3 จุดในโค้ด บอกว่าผู้ใช้คนไหนทำให้แก้ |
| ปัญหาจริงและหลักฐาน DT | 15 | ผู้ใช้ชัด มีบันทึกครบ 5 ขั้น | พูดผู้ใช้ก่อนบอร์ด เปิดบันทึก DT ให้ดูถ้าถาม |

</div>

<div class="dots">

A `if V["mantrap"]:` → เมื่อเกิดเหตุ บอร์ดต้องรายงานคำเตือน แถว **ไม่ผ่าน** บอกว่าไม่รายงานใน 5 วินาที (ภาพ A)
B `a.append("man_trap_FZ2")` → ชื่อในรายการ alarms ที่ Scene อ่าน ค่าตอนตัดสินบอกว่าไม่มีชื่อนี้ (ภาพ B)

</div>


<div class="shot"><img src="img/steps/s15/s15-crop-rubric-fix.webp" alt="การ์ดภารกิจของ Scene ขึ้น ไม่ผ่าน ตัว A อยู่ที่แถว ไม่ผ่าน ตัว B อยู่ที่แถว ค่าตอนตัดสิน" style="max-height:110px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.4</div>

---

## ด่านของคาบ: โค้ชติ๊ก 3 ข้อ และเกณฑ์ 100 คะแนน (ต่อ 2)

<div style="font-size:.6em">

| หมวด | เต็ม | กรรมการให้เต็มเมื่อเห็น | คุณทำให้เห็นอย่างไร |
|---|---|---|---|
| ระบบ 4 ชิ้นทำงานจริง | 15 | สาธิตครบ 5 ขั้น รวม "ไม่ควรเตือน" และคำสั่งกลับ | ทำตามกิจกรรม 3 ใช้คลิปสำรองแล้วบอกว่าช่วงไหน |
| เสถียรและปลอดภัย | 10 | ต่อใหม่เอง จอบอกออฟไลน์ ไม่มีรหัสผ่านบนจอ | ทำกิจกรรม 4 และเช็กจอก่อนฉาย |
| ความเรียบร้อยของจอ | 5 | จออ่านง่ายจากหนึ่งเมตร ตรงเวลา | ตัวอักษรใหญ่ จบที่ 5:00 |

</div>

<div class="shot"><img src="img/steps/s15/s15-crop-stable-net.webp" alt="จอตัวอย่างขึ้น MQTT เชื่อมต่อแล้ว และ net: online" style="max-height:280px"></div>
<div class="credit">ภาพจาก BENTO Emulator</div>

---

## ด่านของคาบ: โค้ชติ๊ก 3 ข้อ และเกณฑ์ 100 คะแนน (ต่อ 3)

<div class="coach" style="font-size:.68em">ของพังแล้วอธิบายได้ว่าระบบรู้ตัวอย่างไร ยังได้คะแนน "อธิบายได้" และ "เสถียร" ความสวยของจอได้แค่ 5 คะแนน เพราะหน้างานจริงต้องการคนที่ซ่อมระบบได้ ท้ายคาบโค้ชเขียน "ไปต่อ 1 ข้อ" ลงแฟ้มหลักฐานของเรา</div>

<div class="credit">เกณฑ์เต็ม: project/MVP_BRIEF_th.md ข้อ 9 ใบให้คะแนน: project/DEMO_DAY_SCORESHEET_th.md</div>

<div class="shot"><img src="img/steps/s15/s15-crop-sim-band.webp" alt="แถบล่างของจอขึ้นป้าย SIM NO BROKER และสรุปอุปกรณ์ OK WARN ALARM" style="max-height:100px"></div>
<div class="credit">ภาพจาก BENTO Emulator</div>

---

## คำศัพท์ 5 คำของวันนี้

<div class="vocab">
<div class="tile"><img src="img/guide/fnd_bigpicture_th.svg" alt="ผังข้อมูล ใครส่งอะไรให้ใคร ระหว่าง Scene บอร์ด และแอป" style="background:#fff;object-fit:contain"><b class="t">สายโซ่</b>ทางที่ค่าเดินจาก I/O เข้าบอร์ด ขึ้นจอ HMI แล้วไปถึงหน้างานใน Scene สไลด์ของเราชื่อ "ผังข้อมูล 4 ชิ้น" วาดสายโซ่นี้</div>
<div class="tile"><img src="img/steps/s15/s15-crop-modes.webp" alt="ตัวช่วยตั้งค่า การ์ดสามโหมด" style="object-fit:contain;background:#1c232c"><b class="t">โหมดที่ใช้</b>การ์ด 1 ใน 3 ใบของตัวช่วยตั้งค่า บอกว่าบอร์ดกับ Scene พบกันทางไหน</div>
<div class="tile"><img src="img/steps/s15/s15-sim-fallback.webp" alt="ป้าย SIM บนจอจำลองที่ยังวิ่ง" style="object-fit:contain;background:#1c232c"><b class="t">โหมด SIM</b>จอวิ่งด้วยค่าจำลองเมื่อไม่มี broker ใช้สาธิตตรรกะต่อตอน Wi-Fi ห้องล่ม</div>
<div class="tile"><img src="img/course/s15-man-trap-edit.webp" alt="การ์ดภารกิจขึ้นไม่ผ่านหลังแก้ชื่อคำเตือน" style="object-fit:contain;background:#1c232c"><b class="t">แก้สด</b>แก้โค้ด 1 จุดต่อหน้ากรรมการ รัน แล้วอ่านผลบนจอให้ฟัง</div>
<div class="tile"><img src="img/steps/s15/s15-myscene-result.webp" alt="ผลภารกิจผ่านพร้อมข้อที่ตรวจ" style="object-fit:contain;background:#1c232c"><b class="t">Portfolio</b>แฟ้มงานที่เปิดให้คนสัมภาษณ์งานดู: รีโป คลิป กรณีศึกษา และผลภารกิจ</div>
</div>

<div class="credit">ภาพจาก BENTO Scene, BENTO IDE, BENTO Emulator และแผนภาพของคอร์ส</div>

---

<!-- _class: sec -->

<div class="when">0:00 – 0:10 เปิดงาน แล้วคนที่ 1 ขึ้นสาธิต</div>

# ปูพื้นก่อนลงมือ: 10 นาทีก่อนคนแรก

<div class="anim-in">
<table class="prep" style="width:100%;table-layout:fixed;border-collapse:collapse;font-size:.6em;line-height:1.3;color:#fff">
<thead><tr><th style="width:17%">ภาพ</th><th style="width:27%">โค้ชทำ (1 นาที)</th><th style="width:29%">ผู้เรียนลอง (3 นาที)</th><th style="width:27%">ได้อะไร</th></tr></thead>
<tbody>
<tr><td><img src="img/ex/hmi-logistics-scene-basic.webp" alt="จอ MVP ห้องเย็น" style="height:46px;filter:none;border-radius:4px"><br><b>1 ช่อง 8 นาที</b></td><td>ชี้ช่อง 8 นาทีและ 5 ขั้น แล้วกดกริ่งให้ฟัง 1 ครั้ง</td><td>จับเวลาให้เพื่อนเล่าช่วง ① กับ ② ต้องจบใน 1:00</td><td>กริ่งที่ 4:00 ดังตอนเรายังสาธิตสดอยู่ ไม่ใช่ยังเล่าสไลด์</td></tr>
<tr><td><img src="img/steps/s15/s15-crop-modes.webp" alt="การ์ดสามโหมด" style="height:46px;filter:none;border-radius:4px"><br><b>2 สายโซ่ + โหมด</b></td><td>ชี้สายโซ่ 4 กล่องในหน้ากิจกรรม 2 และการ์ดโหมดในตัวช่วยตั้งค่า</td><td>เปิดสไลด์ของเราชื่อ "ผังข้อมูล 4 ชิ้น" เขียนชื่อโหมดที่ใช้ใต้สายโซ่</td><td>กรรมการรู้ว่าค่าวิ่งจากไหนไปไหน และต่อกันแบบไหน</td></tr>
</tbody></table>
</div>

<div class="duo" style="gap:10px;margin-top:.3em"><figure><img src="img/steps/s15/s15-crop-demo-live.webp" alt="จอ hmi-logistics-scene-basic ขึ้นห้องเย็น ค่า -23.0 ใน Emulator" style="max-height:120px"><figcaption>แถว 1 จอ MVP ห้องเย็นที่ใช้สาธิต (<code>hmi-logistics-scene-basic</code> ใน BENTO Emulator)</figcaption></figure><figure><img src="img/steps/s15/s15-crop-modes.webp" alt="ตัวช่วยตั้งค่าของ Scene การ์ดสามโหมด" style="max-height:120px"><figcaption>แถว 2 การ์ดโหมดในตัวช่วยตั้งค่าของ BENTO Scene</figcaption></figure></div>

---

<!-- _class: sec -->

<div class="when">0:00 – 0:10 เปิดงาน แล้วคนที่ 1 ขึ้นสาธิต</div>

# ปูพื้นก่อนลงมือ: 10 นาทีก่อนคนแรก (ต่อ แถว 3–4)

<div class="anim-in">
<table class="prep" style="width:100%;table-layout:fixed;border-collapse:collapse;font-size:.6em;line-height:1.3;color:#fff">
<thead><tr><th style="width:17%">ภาพ</th><th style="width:27%">โค้ชทำ (1 นาที)</th><th style="width:29%">ผู้เรียนลอง (3 นาที)</th><th style="width:27%">ได้อะไร</th></tr></thead>
<tbody>
<tr><td><img src="img/ex/hmi-ev-scene-pro.webp" alt="จอ hmi-ev-scene-pro" style="height:46px;filter:none;border-radius:4px"><br><b>3 จอแย่ vs จอดี</b></td><td>วางภาพก่อนกับหลังคู่กัน ชี้ตัวเลขที่เปลี่ยน</td><td>เลือกภาพก่อนและหลังของ MVP ตัวเอง 1 คู่ พร้อมตัวเลข 1 ตัว</td><td>เรื่องในช่วง ④ ที่มีตัวเลข ไม่ใช่แค่ความรู้สึก</td></tr>
<tr><td><img src="img/steps/s15/s15-sim-fallback.webp" alt="ป้าย SIM" style="height:46px;filter:none;border-radius:4px"><br><b>4 ของพัง</b></td><td>ใน <b>BENTO IDE</b> ไฟล์ reTerminal ตั้ง <code>BROKER = ""</code> กด <b>Program to Device</b> ให้ดูป้าย SIM</td><td>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> ลง reTerminal ของตัวเอง 1 ครั้งตอนเน็ตยังดี</td><td>รู้ว่าป้าย SIM ขึ้นเมื่อไร แม้ Wi-Fi ห้องล่มตอนถึงคิว</td></tr>
</tbody></table>
</div>

<div class="budget"><span>สไลด์ไม่เกิน <b>3 หน้า</b></span><span>ไฟล์ล่าสุดเปิดใน <b>BENTO IDE</b> + <b>v_ok</b></span><span>คลิปสำรอง <b>ในเครื่อง</b></span><span>กรรมการติ๊กกิจกรรมที่ผ่าน <b>0–5</b></span></div>

<div class="duo" style="gap:10px;margin-top:.3em"><figure><img src="img/steps/s15/s15-crop-pvg-pair.webp" alt="ภาพคู่ก่อนและหลัง สไลด์ข้อความล้วน กับจอ hmi-ev-scene-pro" style="max-height:120px"><figcaption>แถว 3 คู่ก่อนและหลัง (สไลด์ตัวอย่างที่ทีมผู้สอนทำ กับ <code>hmi-ev-scene-pro</code> ใน BENTO Emulator)</figcaption></figure><figure><img src="img/steps/s15/s15-sim-fallback.webp" alt="ไฟล์ reTerminal A BROKER ว่าง B ปุ่ม Program to Device C ป้าย SIM" style="max-height:120px"><figcaption>แถว 4 <code>hmi-logistics-scene-basic</code>: A <code>BROKER</code> ว่าง B <b>Program to Device</b> C ป้าย SIM (จอ C คือ BENTO Emulator)</figcaption></figure></div>

---

## ช่องละ 8 นาที: ตัดที่ 5:00 และกรรมการต้องเห็นครบ 5 ขั้น

<div class="fig">
<svg viewBox="0 0 1100 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:235px" role="img" aria-label="ช่อง 8 นาที สาธิต 5 นาทีแบ่งเป็น 5 ขั้น กริ่งที่ 4 นาที ตัดที่ 5 นาที ถามตอบและแก้สด 2 นาทีครึ่ง เปลี่ยนคนครึ่งนาที">
<rect x="60" y="70" width="60" height="56" rx="8" fill="#546e7a"/>
<rect x="121" y="70" width="60" height="56" rx="8" fill="#5e35b1"/>
<rect x="182" y="70" width="305" height="56" rx="8" fill="#124e78"/>
<rect x="488" y="70" width="122" height="56" rx="8" fill="#ef6c00"/>
<rect x="611" y="70" width="61" height="56" rx="8" fill="#2e7d32"/>
<rect x="673" y="70" width="306" height="56" rx="10" fill="#c62828"/>
<rect x="980" y="70" width="60" height="56" rx="10" fill="#37474f"/>
<g font-size="19" font-weight="700" fill="#fff" text-anchor="middle"><text x="90" y="105">①</text><text x="151" y="105">②</text><text x="334" y="105">③ สาธิตสด 2:30</text><text x="549" y="105">④ ผู้ใช้</text><text x="641" y="105">⑤</text><text x="826" y="105">ถามตอบ + แก้สด 2:30</text></g>
<text x="1010" y="104" font-size="13" font-weight="700" fill="#fff" text-anchor="middle">เปลี่ยน</text>
<g font-size="15" fill="#546e7a" text-anchor="middle"><text x="60" y="150">0:00</text><text x="550" y="150">4:00</text><text x="673" y="150">5:00</text><text x="979" y="150">7:30</text></g>
<g><path d="M538 52 q12 -22 24 0 v6 h-24z" fill="#f9a825"/><circle cx="550" cy="62" r="3" fill="#f9a825"/><text x="550" y="34" font-size="15" font-weight="700" fill="#e65100" text-anchor="middle">กริ่ง</text></g>
<g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;0;1;0;0" keyTimes="0;0.5;0.51;0.53;0.55;0.57;1"/><circle cx="550" cy="50" r="26" fill="none" stroke="#f9a825" stroke-width="4"/></g>
<path d="M673 40 V136" stroke="#c62828" stroke-width="5"/><text x="690" y="44" font-size="15" font-weight="700" fill="#c62828">ตัด</text>
<g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.625;0.63;0.93;0.9375;1"/><rect x="690" y="166" width="300" height="40" rx="10" fill="#e3f2fd" stroke="#1e88e5" stroke-width="2"/><text x="840" y="192" font-size="15" font-weight="700" fill="#1565c0" text-anchor="middle">คนถัดไปต่อบอร์ดระหว่างนี้</text></g>
<g font-size="20" font-weight="700">
<text x="60" y="236" fill="#124e78">กำลังสาธิต: ปัญหา → สายโซ่ → สาธิตสด → ผู้ใช้ → ของที่ฉันทำเอง<animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="1;1;0;0" keyTimes="0;0.5;0.505;1"/></text>
<text x="60" y="236" fill="#e65100" opacity="0">กริ่ง: เหลือ 1 นาที ข้ามไปสาธิตสดถ้ายังไม่ถึง<animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.5;0.505;0.62;0.625;1"/></text>
<text x="60" y="236" fill="#c62828" opacity="0">ตัด: ฟังคำถามให้จบ ตอบด้วยคำของตัวเอง แก้สด 1 จุด<animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.625;0.63;0.93;0.9375;1"/></text>
<text x="60" y="236" fill="#37474f" opacity="0">เปลี่ยนคน: เริ่มพูดภายใน 30 วินาที<animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.9375;0.94;1"/></text>
</g>
<text x="60" y="284" font-size="17" fill="#37474f">① ปัญหาและผู้ใช้ 0:30   ② ผังข้อมูล 4 ชิ้น 0:30   ③ สาธิตสด 2:30   ④ ผู้ใช้สอนอะไร 1:00   ⑤ ของที่ฉันทำเอง 0:30</text>
<g><animateMotion dur="16s" repeatCount="indefinite" path="M0 0 H980" keyPoints="0;1" keyTimes="0;1" calcMode="linear"/><path d="M60 60 V136" stroke="#ffd54f" stroke-width="4"/><path d="M52 58 h16 l-8 10z" fill="#ffd54f"/></g>
</svg>
</div>

<p style="font-size:.7em;margin:.1em 0"><b>ช่วง ③ สาธิตสด</b> กรรมการต้องเห็นครบ 5 ขั้นตามภาพ (+ ระดับ 2 ถ้าทำได้)</p>

<div class="shot"><img src="img/steps/s15/s15-crop-five-steps.webp" alt="ภาพจริงของขั้น 1 ถึง 5 เรียงตามเลข จอห้องเย็น ภารกิจผ่าน จอยืนยัน มือถือกับจอ HMI และแอปรับทราบ" style="max-height:110px"></div>
<div class="credit">ภาพจริงของขั้น ① ถึง ⑤ ตามลำดับ: จอ <code>hmi-logistics-scene-basic</code>, Scene, <code>aiot-s12-02-confirm-n</code>, ตัวจำลองกับมือถือ, โหมดสาธิตของแอป (ข้อมูลจำลอง)</div>

---

## ช่องละ 8 นาที: ตัดที่ 5:00 และกรรมการต้องเห็นครบ 5 ขั้น (ต่อ)

<div class="trio anim-in" style="grid-template-columns:repeat(6,1fr);gap:8px">
<figure><img src="img/ex/hmi-logistics-scene-basic.webp" alt="จอ hmi-logistics-scene-basic ขึ้น ทุกห้องปกติ" style="max-height:100px"><figcaption style="font-size:.66em"><b>1 ปกติ</b> จอขึ้น "ทุกห้องปกติ"</figcaption></figure>
<figure><img src="img/steps/s15/s15-cold-pass.webp" alt="การ์ดภารกิจของ Scene ขึ้น ผ่าน ภารกิจ man_trap" style="max-height:100px"><figcaption style="font-size:.66em"><b>2 เกิดเหตุ</b> Scene ก่อเหตุ บอร์ดเตือนทัน</figcaption></figure>
<figure><img src="img/ex/aiot-s12-02-confirm-n.webp" alt="จอ aiot-s12-02-confirm-n ท้ายรอบ ป้ายเชื่อทันทีเตือน 6 ครั้ง ป้ายยืนยัน 3 รอบเตือน 1 ครั้ง" style="max-height:100px"><figcaption style="font-size:.66em"><b>3 ยืนยันกันเตือนผิด</b> (เล่าจากภาพ) ท้ายรอบ: เชื่อทันทีเตือน 6 ยืนยัน 3 รอบเตือน 1</figcaption></figure>
<figure><img src="img/steps/s15/s15-phone-live.webp" alt="แอปมือถือกับจอ HMI วางคู่กัน ทั้งสองขึ้น −23.2 °C ตรงกัน ป้าย SIM บนจอ HMI" style="max-height:100px"><figcaption style="font-size:.66em"><b>4 มือถือ</b> ค่าเดียวกับจอบอร์ด (ตัวจำลอง SIM) *</figcaption></figure>
<figure><img src="img/course/app-acked.webp" alt="แอปในโหมดสาธิต ปุ่มรับทราบเตือนและข้อความบอร์ดรับแล้ว" style="max-height:100px"><figcaption style="font-size:.66em"><b>5 สั่งกลับ</b> บอร์ดตอบรับ *</figcaption></figure>
<figure><img src="img/steps/s15/s15-tile-offline.webp" alt="จอ aiot-s12-05 ตอนเน็ตหลุด ป้าย net: offline และ ส่งไม่ออก: 3" style="max-height:100px"><figcaption style="font-size:.66em"><b>ระดับ 2</b> ของพังแล้วจอบอก: <code>net: offline</code></figcaption></figure>
</div>

<div class="no" style="font-size:.66em">* ขั้น 4 ภาพจากตัวจำลองบนเครื่องโค้ช (จอ HMI ยังมีป้าย SIM ไม่ใช่ค่าจาก Eva Kit จริง) ขั้น 5 ภาพจากโหมดสาธิตของแอป (ข้อมูลจำลอง) ภาพระดับ 2 จาก Emulator ที่ตัดการเชื่อมต่อกับโบรกเกอร์ตัวแทน — ของจริงจะขึ้นค่าเดียวกับจอบอร์ด ขั้น 4–5 ต้องให้กรรมการเห็นจอมือถือสดของเราเอง ใช้แอปโหมด class กับ <code>s11_eva_field_node.py</code> ตามกิจกรรม 3 (มือถือทางสะพานอ่านอย่างเดียว) ใช้คลิปสำรองแทนได้บางช่วง แต่ต้องบอกว่าช่วงไหน</div>

<div class="credit">กรรมการ: โค้ช + แขกจากหน้างาน (ถ้ามี) คะแนนใช้ค่าเฉลี่ย ภาพจาก BENTO Emulator, BENTO Scene 0.7.4 และแม่แบบ Mobile App</div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.8em} .sbs .steps li{align-items:center;margin:.2em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:52%;max-height:104px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## กิจกรรม 1 ตั้งโต๊ะใน 30 วินาที

<p style="font-size:.7em">ก่อนจับเวลา: ต่อโปรเจกเตอร์ เปิดแอปของเราใน <b>Chrome</b> บนมือถือวางใต้กล้องเอกสาร วาง 5 บรรทัดจากแผง <b>ต่อบอร์ด</b> ในไฟล์ MVP (หน้า "ซ้อมแก้สด" 2/9–3/9)</p>

<div class="play sbs">
<ol class="steps">
<li><span>ใน <b>BENTO Scene</b> แถบบน กด <b>เปลี่ยนระบบ</b></span><img src="img/steps/s15/s15-a1-1-change.webp" alt="ปุ่ม เปลี่ยนระบบ เลข 1"></li>
<li><span>ใน <b>BENTO Scene</b> กด <b>ศูนย์กระจายสินค้าห้องเย็น</b> (สายอื่นกดระบบของสายตัวเอง)</span><img src="img/steps/s15/s15-a1-2-pick.webp" alt="รายการระบบของ Scene เลข 2"></li>
<li><span>ใน <b>BENTO IDE</b> (ไฟล์ MVP เปิดและต่อบอร์ดไว้แล้ว) กด <b>Program to Device</b></span><img src="img/steps/s15/s15-a1-3-program.webp" alt="ปุ่ม Program to Device เลข 3"></li>
<li><span>ใน <b>BENTO Scene</b> อ่านช่อง <b>คำนำหน้าหัวข้อ</b> แล้วพูดชื่อสายและ PREFIX</span><img src="img/steps/s15/s15-a1-4-prefix.webp" alt="ช่องคำนำหน้าหัวข้อในแผงต่อบอร์ด เลข 4"></li>
</ol>
</div>

<div class="play"><div class="see"><b>ควรเห็น</b> จอ Eva Kit ขึ้นหน้าจอ MVP ของเรา</div>
<div class="credit">ภาพจาก BENTO Scene และ BENTO IDE BENTO Scene 0.7.4 ระบบห้องเย็น สายอื่นชื่อระบบและ PREFIX จะต่างจากภาพ</div></div>

---

## กิจกรรม 1 ตั้งโต๊ะใน 30 วินาที (ต่อ)

<div class="see"><b>ควรเห็น</b> แผง <b>ต่อบอร์ด</b> ขึ้นชื่อบอร์ดของเราในรายการ <b>บอร์ด</b> กับคำว่า <b>ต่ออยู่</b> <b>ผ่านเมื่อ</b> เริ่มพูดประโยคแรกภายใน 30 วินาทีหลังคนก่อนหน้าจบ</div>

<div class="hasb"><b>บอร์ดมีปัญหา:</b> ใน <b>BENTO IDE</b> กด <b>Run on Emulator</b> กับไฟล์เดียวกัน แล้วทำต่อหน้าถัดไปได้</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ไม่ขึ้น <b>ต่ออยู่</b> ใน <b>BENTO Scene</b> คัดลอกกล่อง 5 บรรทัดใหม่ ใน <b>BENTO IDE</b> วางทับบรรทัด <code>BROKER =</code> ถึง <code>PREFIX =</code> (ไฟล์ที่ยังมี <code>SCENE_IP = ""</code> เลือกบรรทัด 1–6) ตรวจว่าบรรทัด 1 ขึ้นต้น <code>BROKER =</code> และมี <code>PREFIX</code> บรรทัดเดียว กด <b>Program to Device</b> ใหม่ (ภาพ: หน้า "ซ้อมแก้สด" 2/9–3/9) reTerminal ไม่ติด ดูหน้า "ของพังตอนถึงคิว ทำอย่างไร"</div>

<div class="shot"><img src="img/steps/s15/s15-cold-board.webp" alt="รายการบอร์ดของ Scene ขึ้นชื่อบอร์ดและคำว่า ต่ออยู่" style="max-height:110px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.4 ชื่อบอร์ดและเลข 127.0.0.1 ของคุณอาจต่างจากนี้</div>

---

## กิจกรรม 2 เล่าปัญหาและทางแก้ใน 1 นาที

<div class="play">
<div>
<img src="img/steps/s15/s15-a2-slides.svg" alt="สไลด์ปัญหาและผู้ใช้ เลข 1 สไลด์ผังข้อมูล 4 ชิ้น เลข 2 และแถบโหมดกับที่มาของค่า เลข 3" style="max-height:340px;filter:none;border:1px solid #cfd8dc;border-radius:8px">
<div class="credit">แผนภาพของคอร์ส ตัวอย่างหน้าสไลด์ของทีม ไม่ใช่หน้าจอแอป</div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทาย:</b> ถ้ากรรมการเห็นแค่หน้าสายโซ่ เขาจะบอกได้ไหมว่าเราใช้บอร์ดจริงหรือ Emulator</div>
<ol class="steps">
<li><span>ที่โน้ตบุ๊ก ใน<b>โปรแกรมสไลด์</b> กดสไลด์ "ปัญหาและผู้ใช้" แล้วพูด 1 ประโยคจากบันทึก Empathize</span></li>
<li><span>ที่โน้ตบุ๊ก ใน<b>โปรแกรมสไลด์</b> กดสไลด์ "ผังข้อมูล 4 ชิ้น" แล้วชี้ทีละกล่อง จาก I/O ถึง Scene</span></li>
<li><span>ที่จอเดิม บอกโหมดที่ใช้ และค่าไหนมาจากบอร์ด ค่าไหน Scene จำลอง</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> กรรมการบอกได้ว่าใครเดือดร้อน และข้อมูลมาจากไหน</div>
</div>
</div>

---

## กิจกรรม 2 เล่าปัญหาและทางแก้ใน 1 นาที (ต่อ ผ่านเมื่อ และมูลค่าของจอ)

<div class="see"><b>ควรเห็น</b> กรรมการตามได้: ผู้ใช้ → ค่าวิ่งทางไหน → ใครเตือน <b>ผ่านเมื่อ</b> จบภายใน 1:00 พูดถึง<b>ผู้ใช้ก่อน</b>พูดถึงบอร์ด และบอกชื่อโหมด</div>

<div class="think"><b>มูลค่าของจอ</b> ผู้อ่านจอคือหัวหน้ากะห้องเย็นของ SME ขนส่งอาหารแช่แข็ง ต้องรู้ให้เร็วว่าห้องไหนผิดปกติและค่าที่เห็นสดหรือค้าง จอที่ดีรวมห้อง ค่า และเวลาไว้หน้าเดียว ช่วยประหยัดเวลาเดินไล่ดูทีละห้อง กันตัดสินใจจากค่าเก่า และสั่งหยุดหรือส่งคนไปทันก่อนของเสีย ตัวอย่าง (สมมติ): ไล่ดู 6 ห้อง ห้องละ 20 วินาที เหลือมองจอเดียว 5 วินาที ต่อรอบตรวจ ตอนเล่าให้บอกว่าใครอ่านจอนี้ และจอช่วยเขาเรื่องอะไร</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> เล่าไม่จบใน 1 นาที ใช้ POV จากใบงาน DT ขั้น 2 และอ่านจากการ์ดได้ ไม่แน่ใจว่าใช้โหมดไหน ทำ 2 ขั้นในหน้าถัดไป</div>

<div class="shot"><img src="img/steps/s15/s15-crop-mode-card.webp" alt="การ์ดโหมดบอร์ดจริงใน Wi-Fi เดียวกัน ในตัวช่วยตั้งค่าของ Scene" style="max-height:110px"></div>
<div class="credit">ภาพจาก BENTO Scene</div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.8em} .sbs .steps li{align-items:center;margin:.2em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:52%;max-height:104px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## กิจกรรม 2 (ต่อ ไม่แน่ใจว่าใช้โหมดไหน)

<div class="play sbs">
<ol class="steps">
<li><span>ใน <b>BENTO Scene</b> แถบบนขวาสุด กด <b>ตั้งค่า</b></span><img src="img/steps/s15/s15-m-1-settings.webp" alt="ปุ่ม ตั้งค่า เลข 1"></li>
<li><span>ใน <b>BENTO Scene</b> หน้าต่างตั้งค่า กด <b>ตัวช่วยตั้งค่า</b></span><img src="img/steps/s15/s15-m-2-helper.webp" alt="ปุ่ม ตัวช่วยตั้งค่า เลข 2"></li>
</ol>
</div>

<div class="shot"><img src="img/steps/s15/s15-crop-modes.webp" alt="การ์ด 3 ใบในตัวช่วยตั้งค่า จุด A Emulator บนเครื่องเดียวกัน จุด B บอร์ดจริงใน Wi-Fi เดียวกัน จุด C ห้องร่วม" style="max-height:210px"></div>

<div class="play"><div class="see"><b>ควรเห็น</b> การ์ด 3 ใบ <b>A B C</b> อ่านชื่อใบที่ตรงกับวิธีที่เราต่อจริง แล้วบอกกรรมการด้วยชื่อนั้น (ยังไม่เคยกดเลือก จะไม่มีใบไหนขึ้น <b>เลือกอยู่</b>)</div><div class="credit">ภาพจาก BENTO Scene 0.7.4</div></div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.8em} .sbs .steps li{align-items:center;margin:.2em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:52%;max-height:104px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## กิจกรรม 3 สาธิตสดครบเส้นทาง

<div class="play sbs">
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> (ไฟล์ที่วาง 5 บรรทัดแล้ว)</span><img src="img/steps/s15/s15-a3-1-program.webp" alt="ปุ่ม Program to Device เลข 1"></li>
<li><span>ใน <b>BENTO Scene</b> แผงล่างขวา กดแท็บ <b>ภารกิจ</b></span><img src="img/steps/s15/s15-a3-2-mission.webp" alt="แท็บภารกิจ เลข 2"></li>
<li><span>ใน <b>BENTO Scene</b> เลื่อนรายการภารกิจลงจนเจอแถว <b>คนติดในห้องแช่แข็ง</b> กด <b>เริ่ม</b></span><img src="img/steps/s15/s15-a3-3-start.webp" alt="ปุ่ม เริ่ม ของแถวคนติดในห้องแช่แข็ง เลข 3"></li>
<li><span>ที่จอ <b>Eva Kit</b> ชี้การ์ดสถานะ ตอนเกิดเหตุจะเปลี่ยนจาก "ทุกห้องปกติ" เป็นคำเตือน</span><img src="img/steps/s15/s15-a3-4-alarm.webp" alt="การ์ดสถานะบนจอ HMI ห้องเย็น ภาพก่อนเกิดเหตุ เลข 4"></li>
</ol>
</div>

<div class="play"><div class="see"><b>ควรเห็น</b> การ์ดภารกิจขึ้น <b>ผ่าน</b> <b>บอร์ดมีปัญหา:</b> ใน <b>BENTO IDE</b> กด <b>Run on Emulator</b> แทนขั้น 1</div>
<div class="credit">ภาพจาก BENTO IDE, BENTO Scene 0.7.4 และ BENTO Emulator ภาพขั้น 4 คือการ์ดตอนปกติ ก่อนเกิดเหตุ</div></div>

---

## กิจกรรม 3 สาธิตสดครบเส้นทาง (ต่อ ทำไมไม่เตือนมั่ว)

<p style="font-size:.8em;margin:.2em 0">เล่าจากภาพ ไม่ต้องรันสด</p>

<div class="shot"><img src="img/steps/s15/s15-story-confirm.webp" alt="จอ aiot-s12-02-confirm-n จุด A ค่ากระโดด จุด B เชื่อทันทีเปลี่ยน 6 ครั้ง จุด C ยืนยัน 3 รอบเปลี่ยน 1 ครั้ง" style="max-height:330px"></div>

<p style="font-size:.76em;margin:.3em 0"><b>A</b> ค่ากระโดดแวบเดียว <b>B</b> เชื่อทันที เปลี่ยน 6 ครั้ง <b>C</b> ยืนยัน 3 รอบ เปลี่ยน 1 ครั้ง</p>

<div class="dots">

`if streak >= CONFIRM_N and pending != state:` → นับให้ครบก่อนจึงเปลี่ยนสถานะ (ฝั่ง C)

</div>
<div class="credit">ภาพจาก BENTO Emulator ตัวอย่าง <code>aiot-s12-02-confirm-n</code> (ไม่มี MQTT ใช้เล่าเรื่องเท่านั้น)</div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.76em} .sbs .steps li{align-items:center;margin:.2em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:52%;max-height:170px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## กิจกรรม 3 สาธิตสดครบเส้นทาง (ต่อ โหลดโค้ดภาคสนาม)

<div class="play sbs">
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>Chrome</b> หน้าไฟล์ <code>s11_eva_field_node.py</code> กดไอคอนคัดลอกข้าง <b>Raw</b></span><img src="img/steps/s15/s15-a3-05-copy.webp" alt="เลข 5 ไอคอนคัดลอกข้างปุ่ม Raw"></li>
<li><span>ใน <b>BENTO IDE</b> คลิกในกล่องโค้ด</span><img src="img/steps/s15/s15-a3-06-click.webp" alt="เลข 6 กล่องโค้ดที่ยังเป็นไฟล์ MVP"></li>
</ol>
</div>

<div class="hasb"><b>ก่อนจับเวลา:</b> แอปมือถือโหมด <b>class</b> ขึ้น <b>ต่อแล้ว</b> (คาบ 12 หน้า "งานรวม" ทาง B ขั้น 1–6 และ 28–30) · เซฟ MVP ด้วย <b>Save Project</b> · เปิดหน้าไฟล์ <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/examples/s11_eva_field_node.py"><code>s11_eva_field_node.py</code></a> ค้างใน Chrome · Eva Kit เฟิร์มแวร์ 1.13.4 ขึ้นไป มี Wi-Fi ออกเน็ตได้</div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.76em} .sbs .steps li{align-items:center;margin:.2em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:52%;max-height:190px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## กิจกรรม 3 สาธิตสดครบเส้นทาง (ต่อ วางโค้ด)

<div class="play sbs">
<ol class="steps" style="counter-reset:st 6">
<li><span>ใน <b>BENTO IDE</b> กด <b>Ctrl+A</b> (Mac <b>⌘A</b>)</span><img src="img/steps/s15/s15-a3-07-selectall.webp" alt="เลข 7 โค้ดถูกเลือกทั้งไฟล์"></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Ctrl+V</b> (Mac <b>⌘V</b>) วางโค้ดจากขั้น 5 ทับทั้งไฟล์</span><img src="img/steps/s15/s15-a3-08-paste.webp" alt="เลข 8 บรรทัด 9 ขึ้นชื่อ s11_eva_field_node.py"></li>
</ol>
</div>

<div class="play"><div class="see"><b>ควรเห็น</b> บรรทัด 9 มีชื่อ <code>s11_eva_field_node.py</code> (โค้ดนี้ส่งค่า เตือน และรับ ack)</div>
<div class="credit">ภาพจาก BENTO IDE</div></div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.76em} .sbs .steps li{align-items:center;margin:.2em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:52%;max-height:140px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## กิจกรรม 3 สาธิตสดครบเส้นทาง (ต่อ ใช้โบรกเกอร์ห้องเรียน)

<div class="play sbs">
<ol class="steps" style="counter-reset:st 8">
<li><span>ใน <b>BENTO IDE</b> บรรทัด 54 ดับเบิลคลิกคำ <code>False</code></span><img src="img/steps/s15/s15-a3-09-false.webp" alt="เลข 9 คำ False ท้ายบรรทัด USE_CLASS_BROKER"></li>
<li><span>ใน <b>BENTO IDE</b> พิมพ์ <code>True</code></span><img src="img/steps/s15/s15-a3-10-true.webp" alt="เลข 10 บรรทัด 54 เป็น USE_CLASS_BROKER = True"></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b></span><img src="img/steps/s15/s15-a3-11-program.webp" alt="เลข 11 ปุ่ม Program to Device"></li>
</ol>
</div>

<div class="tip" style="font-size:.72em">บอร์ดมีปัญหา: ขั้น 11 กด <b>Run on Emulator</b> แทน แล้วข้ามขั้น 12–13</div>

<div class="credit">ภาพจาก BENTO IDE</div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.76em} .sbs .steps li{align-items:center;margin:.2em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:52%;max-height:210px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## กิจกรรม 3 สาธิตสดครบเส้นทาง (ต่อ ลงบอร์ด)

<div class="play sbs">
<ol class="steps" style="counter-reset:st 11">
<li><span>ใน <b>BENTO IDE</b> กล่องถามแทนโปรแกรมบนบอร์ด กด <b>Replace</b></span><img src="img/steps/s15/s15-a3-12-replace.webp" alt="เลข 12 ปุ่ม Replace"></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> กด <b>OK</b></span><img src="img/steps/s15/s15-a3-13-ok.webp" alt="เลข 13 ปุ่ม OK"></li>
</ol>
</div>

<div class="credit">ภาพจาก BENTO IDE ชื่อโปรแกรมในภาพมาจากรอบอื่น</div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.76em} .sbs .steps li{align-items:center;margin:.2em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:52%;max-height:210px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## กิจกรรม 3 สาธิตสดครบเส้นทาง (ต่อ บัญชีบนจอบอร์ด)

<div class="play sbs">
<ol class="steps" style="counter-reset:st 13">
<li><span>ที่จอ <b>Eva Kit</b> แตะช่อง <b>ชื่อผู้ใช้</b></span><img src="img/steps/s15/s15-a3-14-user.webp" alt="เลข 14 ช่องชื่อผู้ใช้"></li>
<li><span>ที่จอ <b>Eva Kit</b> พิมพ์ชื่อผู้ใช้ของเรา (<code>-</code> อยู่หลังปุ่ม <b>?123</b>)</span><img src="img/steps/s15/s15-a3-15-typeuser.webp" alt="เลข 15 แป้นพิมพ์บนจอ ชื่อผู้ใช้ปิดทึบ"></li>
</ol>
</div>

<div class="credit">ภาพจาก BENTO Emulator ชื่อผู้ใช้และรหัสผ่านปิดทึบ</div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.76em} .sbs .steps li{align-items:center;margin:.2em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:52%;max-height:210px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## กิจกรรม 3 สาธิตสดครบเส้นทาง (ต่อ บัญชีบนจอบอร์ด 2)

<div class="play sbs">
<ol class="steps" style="counter-reset:st 15">
<li><span>ที่จอ <b>Eva Kit</b> แตะช่อง <b>รหัสผ่าน</b></span><img src="img/steps/s15/s15-a3-16-pwbox.webp" alt="เลข 16 ช่องรหัสผ่าน"></li>
<li><span>ที่จอ <b>Eva Kit</b> พิมพ์รหัสผ่านจากบัตร</span><img src="img/steps/s15/s15-a3-17-typepw.webp" alt="เลข 17 แป้นพิมพ์บนจอ รหัสผ่านปิดทึบ"></li>
</ol>
</div>

<div class="credit">ภาพจาก BENTO Emulator ชื่อผู้ใช้และรหัสผ่านปิดทึบ Emulator โชว์รหัสเป็นตัวอักษร พักภาพโปรเจกเตอร์ก่อนพิมพ์</div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.76em} .sbs .steps li{align-items:center;margin:.2em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:52%;max-height:210px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## กิจกรรม 3 สาธิตสดครบเส้นทาง (ต่อ ต่อและทำให้เตือน)

<div class="play sbs">
<ol class="steps" style="counter-reset:st 17">
<li><span>ที่จอ <b>Eva Kit</b> กด <b>เชื่อมต่อ</b></span><img src="img/steps/s15/s15-a3-18-connect.webp" alt="เลข 18 ปุ่ม เชื่อมต่อ"></li>
<li><span>ที่บอร์ด <b>Eva Kit</b> หมุนลูกบิด <b>POTEN</b> จนจอขึ้น <b>อันตราย</b></span><img src="img/steps/s15/s15-a3-19-poten.webp" alt="เลข 19 ลูกบิด POTEN บนแผง Virtual Hardware Console ของ Emulator"></li>
</ol>
</div>

<div class="play"><div class="see"><b>ควรเห็น</b> หลังขั้น 18 มุมขวาบนขึ้น <b>LIVE</b> บอร์ดมีปัญหา: ขั้น 19 กด <b>HW</b> แล้วลากลูกบิดในภาพ</div>
<div class="credit">ภาพจาก BENTO Emulator ชื่อผู้ใช้และรหัสผ่านปิดทึบ</div></div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.76em} .sbs .steps li{align-items:center;margin:.2em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:52%;max-height:300px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## กิจกรรม 3 สาธิตสดครบเส้นทาง (ต่อ มือถือ)

<div class="play sbs">
<ol class="steps" style="counter-reset:st 19">
<li><span>ใน <b>Chrome</b> บนมือถือ ชี้ค่าบนการ์ด ว่าตรงกับจอบอร์ด</span><img src="img/steps/s15/s15-a3-20-value.webp" alt="เลข 20 มือถือกับจอบอร์ดขึ้น 94 เท่ากัน"></li>
</ol>
</div>

<div class="credit">ภาพจาก BENTO Emulator และแม่แบบ Mobile App โหมด class (โบรกเกอร์ในภาพเป็นตัวแทนสำหรับถ่ายภาพ)</div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.76em} .sbs .steps li{align-items:center;margin:.2em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:52%;max-height:200px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## กิจกรรม 3 สาธิตสดครบเส้นทาง (ต่อ รับทราบ)

<div class="play sbs">
<ol class="steps" style="counter-reset:st 20">
<li><span>ใน <b>Chrome</b> บนมือถือ กด <b>รับทราบเตือน</b></span><img src="img/steps/s15/s15-a3-21-ack.webp" alt="เลข 21 ปุ่ม รับทราบเตือน"></li>
<li><span>ใน <b>Chrome</b> บนมือถือ กล่องยืนยัน กด <b>OK</b> (บางเครื่องขึ้น <b>ตกลง</b>)</span><img src="img/steps/s15/s15-a3-22-ok.webp" alt="เลข 22 ปุ่ม OK ในกล่องยืนยัน"></li>
</ol>
</div>

<div class="credit">ภาพกล่องยืนยันมาจากโหมดสาธิต ของเราหัวข้อจะขึ้นต้น <code>bento/</code></div>

---

## กิจกรรม 3 สาธิตสดครบเส้นทาง (ต่อ ผล)

<div class="shot"><img src="img/steps/s15/s15-a3-result.webp" alt="จุด A แอปขึ้น บอร์ดรับแล้ว คำสั่ง 1 จุด B จอบอร์ดขึ้น คำสั่ง 1 acked" style="max-height:300px"></div>

<div class="play"><div class="see"><b>ควรเห็น</b> <b>A</b> แอปขึ้น <b>บอร์ดรับแล้ว</b> <b>B</b> จอบอร์ดขึ้น <b>acked</b> <b>ผ่านเมื่อ</b> กรรมการเห็นครบขั้น 1–22 ใช้คลิปสำรองได้บางช่วง แต่ต้องบอกว่าช่วงไหน</div></div>
<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ไม่ขึ้น <b>LIVE</b>: ใน <b>BENTO IDE</b> กด <b>Program to Device</b> ใหม่แล้วพิมพ์บัญชีอีกครั้ง (โปรแกรมลองครั้งเดียว อย่าลองวน) แอปไม่ขึ้นค่า: <code>CLASS_USER</code> ใน <code>app.js</code> ต้องตรงกับชื่อที่พิมพ์บนบอร์ด และ <code>DEVICE</code> กับ <code>PREFIX</code> ต้องตรงกันสองฝั่ง</div>
<div class="credit">ภาพจาก BENTO Emulator และแม่แบบ Mobile App</div>

---

## จอแย่ vs จอดี: สไลด์บรรยาย กับภาพก่อนและหลังที่มีตัวเลข

<div class="duo">
<figure><img src="img/steps/s15/s15-pvg-poor.webp" alt="สไลด์ตัวอย่างข้อความล้วนเต็มหน้า ไม่มีสี ตัวเลข หรือภาพ กรอบ A คลุมทั้งข้อความ" style="height:230px"><figcaption><b>ก่อน</b> สไลด์ตัวอย่างที่ทีมผู้สอนทำขึ้นเพื่อแสดง "ก่อน" ข้อความล้วนเต็มหน้า ไม่มีสี ตัวเลข หรือภาพ (เนื้อหาในภาพสมมติ ไม่ใช่งานของผู้เรียน)</figcaption></figure>
<figure><img src="img/steps/s15/s15-pvg-good.webp" alt="จอ hmi-ev-scene-pro ใน Emulator กรอบ B ครอบทั้งจอ ภาพรวมลานจอดรถ" style="height:230px"><figcaption><b>หลัง</b> จอ <code>hmi-ev-scene-pro</code> ใน Emulator กรอบ B คือทั้งจอ วางคู่ภาพก่อนพร้อมตัวเลข</figcaption></figure>
</div>

<div class="tip" style="font-size:.72em"><b>ทำเอง ในช่วง ④</b> วางภาพจอก่อนแก้และหลังแก้ของ MVP ตัวเองคู่กัน พร้อมตัวเลข 1 ตัวจากการทดสอบกับผู้ใช้ในคาบ 13 เช่น เวลาที่ผู้ทดสอบใช้หาค่าบนจอ</div>

<div class="think" style="font-size:.76em"><b>อันไหนที่โรงงาน/SME ยอมจ่าย เพราะอะไร</b><br><b>ลองคิดต่อ (ข้อสันนิษฐาน ไม่ใช่ข้อเท็จจริง):</b> ผลที่วัดได้บนจอจริง และเรื่องเดียวกันนี้คือสิ่งที่เล่าในการสัมภาษณ์งานได้ เห็นด้วยไหม เพราะอะไร</div>

<div class="credit">ภาพก่อนเป็นตัวอย่างสมมติที่ทีมผู้สอนทำขึ้น ผู้เรียนวางภาพก่อนของตัวเองในช่วง ④ ภาพหลังจาก BENTO Emulator</div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.76em} .sbs .steps li{align-items:center;margin:.2em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:52%;max-height:150px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## กิจกรรม 4 ถอดเน็ตให้เห็นว่าระบบรอด และเล่าสิ่งที่ผู้ใช้สอน

<div class="play sbs">
<ol class="steps" style="counter-reset:st 0">
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Examples</b></span><img src="img/steps/s15/s15-a4-01-examples.webp" alt="เลข 1 ปุ่ม Examples"></li>
</ol>
</div>

<div class="credit">ภาพจาก BENTO IDE</div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.76em} .sbs .steps li{align-items:center;margin:.2em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:52%;max-height:330px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## กิจกรรม 4 ถอดเน็ตให้เห็นว่าระบบรอด และเล่าสิ่งที่ผู้ใช้สอน (ต่อ ค้นหา)

<div class="play sbs">
<ol class="steps" style="counter-reset:st 1">
<li><span>ใน <b>BENTO IDE</b> ช่องค้นหา พิมพ์ <code>aiot-s12-05-hmi-survives-offline</code></span><img src="img/steps/s15/s15-a4-02-search.webp" alt="เลข 2 ช่องค้นหา และเลข 3 การ์ดตัวอย่าง"></li>
<li><span>ใน <b>BENTO IDE</b> กดการ์ด <b>เน็ตหลุดแล้วจอยังทำงาน</b></span></li>
</ol>
</div>

<div class="credit">ภาพจาก BENTO IDE</div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.76em} .sbs .steps li{align-items:center;margin:.2em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:52%;max-height:220px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## กิจกรรม 4 ถอดเน็ตให้เห็นว่าระบบรอด และเล่าสิ่งที่ผู้ใช้สอน (ต่อ เปิดตัวอย่าง)

<div class="play sbs">
<ol class="steps" style="counter-reset:st 3">
<li><span>ใน <b>BENTO IDE</b> กด <b>Open in Python</b></span><img src="img/steps/s15/s15-a4-04-openpy.webp" alt="เลข 4 ปุ่ม Open in Python"></li>
<li><span>ใน <b>BENTO IDE</b> กล่องถามแทนโค้ด กดปุ่มสีม่วง <b>เปิด …</b></span><img src="img/steps/s15/s15-a4-05-replace.webp" alt="เลข 5 ปุ่มเปิดตัวอย่างแทนโค้ดเดิม"></li>
</ol>
</div>

<div class="credit">ภาพจาก BENTO IDE</div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.76em} .sbs .steps li{align-items:center;margin:.2em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:52%;max-height:210px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## กิจกรรม 4 ถอดเน็ตให้เห็นว่าระบบรอด และเล่าสิ่งที่ผู้ใช้สอน (ต่อ ใส่ค่าของเรา)

<div class="play sbs">
<ol class="steps" style="counter-reset:st 5">
<li><span>ใน <b>BENTO IDE</b> บรรทัด 31 พิมพ์ชื่อผู้ใช้ในเครื่องหมายคำพูดของ <code>USERNAME</code></span><img src="img/steps/s15/s15-a4-06-values.webp" alt="เลข 6 USERNAME เลข 7 PASSWORD เลข 8 WIFI_SSID เลข 9 WIFI_PASS"></li>
<li><span>ใน <b>BENTO IDE</b> บรรทัด 32 พิมพ์รหัสผ่านจากบัตรใน <code>PASSWORD</code></span></li>
<li><span>ใน <b>BENTO IDE</b> บรรทัด 34 พิมพ์ชื่อฮอตสปอตใน <code>WIFI_SSID</code></span></li>
<li><span>ใน <b>BENTO IDE</b> บรรทัด 35 พิมพ์รหัสฮอตสปอตใน <code>WIFI_PASS</code></span></li>
</ol>
</div>

<div class="hasb">พักภาพโปรเจกเตอร์ก่อนพิมพ์รหัส และห้ามส่งไฟล์ที่มีรหัสให้ใคร</div>
<div class="credit">ภาพจาก BENTO IDE ก่อนพิมพ์</div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.76em} .sbs .steps li{align-items:center;margin:.2em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:52%;max-height:150px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## กิจกรรม 4 ถอดเน็ตให้เห็นว่าระบบรอด และเล่าสิ่งที่ผู้ใช้สอน (ต่อ ลงบอร์ด)

<div class="play sbs">
<ol class="steps" style="counter-reset:st 9">
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b></span><img src="img/steps/s15/s15-a4-10-program.webp" alt="เลข 10 ปุ่ม Program to Device"></li>
<li><span>ใน <b>BENTO IDE</b> กล่องถามแทนโปรแกรมบนบอร์ด กด <b>Replace</b></span><img src="img/steps/s15/s15-a4-11-replace.webp" alt="เลข 11 ปุ่ม Replace"></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> กด <b>OK</b></span><img src="img/steps/s15/s15-a4-12-ok.webp" alt="เลข 12 ปุ่ม OK"></li>
</ol>
</div>

<div class="credit">ภาพจาก BENTO IDE ชื่อโปรแกรมในภาพมาจากรอบอื่น</div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.76em} .sbs .steps li{align-items:center;margin:.2em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:52%;max-height:200px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## กิจกรรม 4 ถอดเน็ตให้เห็นว่าระบบรอด และเล่าสิ่งที่ผู้ใช้สอน (ต่อ ถอดเน็ต)

<div class="play sbs">
<ol class="steps" style="counter-reset:st 12">
<li><span>ที่จอ <b>Eva Kit</b> รอป้าย <code>net: online</code></span><img src="img/steps/s15/s15-a4-13-online.webp" alt="เลข 13 ป้าย net online และตัวนับ ส่งไม่ออก 0"></li>
<li><span>ที่<b>มือถือ</b> ใน <b>การตั้งค่า</b> ปิดสวิตช์ฮอตสปอต</span><img src="img/steps/s15/s15-a4-14-hotspot.svg" alt="แผนภาพสวิตช์ฮอตสปอตบนมือถือ เลข 14"></li>
</ol>
</div>

<div class="hasb"><b>บอร์ดต่อ Wi-Fi ของห้อง (ห้ามปิดเราเตอร์) หรือบอร์ดมีปัญหา:</b> ใน <b>BENTO IDE</b> เปิด <code>aiot-s10-03-connect-and-publish</code> ปล่อยชื่อผู้ใช้และรหัสผ่านเป็นตัวยึดเดิม กด <b>Run on Emulator</b> ชี้บรรทัด "2) broker ปฏิเสธ"</div>
<div class="credit">ภาพจาก BENTO Emulator และแผนภาพของคอร์ส</div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.76em} .sbs .steps li{align-items:center;margin:.2em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:52%;max-height:280px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## กิจกรรม 4 ถอดเน็ตให้เห็นว่าระบบรอด และเล่าสิ่งที่ผู้ใช้สอน (ต่อ จอบอกว่าพัง)

<div class="play sbs">
<ol class="steps" style="counter-reset:st 14">
<li><span>ที่จอ <b>Eva Kit</b> ชี้ป้าย <code>net:</code> และตัวนับ <code>ส่งไม่ออก:</code></span><img src="img/steps/s15/s15-a4-15-offline.webp" alt="เลข 15 ป้าย net offline และตัวนับ ส่งไม่ออก เพิ่ม"></li>
</ol>
</div>

<div class="dots">

`l_net.text("net: offline")` → ป้าย net · `l_miss.text("ส่งไม่ออก: " + str(missed))` → ตัวนับ

</div>
<div class="play"><div class="see"><b>ควรเห็น</b> ป้าย <code>net: offline</code> และตัวนับเพิ่ม ตัวอย่างนี้ไม่ต่อกลับเอง (ดู <code>aiot-s12-03-reconnect-backoff</code>)</div>
<div class="credit">ภาพจาก BENTO Emulator ตอนโบรกเกอร์หลุด (โบรกเกอร์ในภาพเป็นตัวแทนสำหรับถ่ายภาพ)</div></div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.76em} .sbs .steps li{align-items:center;margin:.2em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:52%;max-height:150px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## กิจกรรม 4 ถอดเน็ตให้เห็นว่าระบบรอด และเล่าสิ่งที่ผู้ใช้สอน (ต่อ เล่าสิ่งที่ผู้ใช้สอน)

<div class="play sbs">
<ol class="steps" style="counter-reset:st 15">
<li><span>ที่โน้ตบุ๊ก ใน<b>โปรแกรมสไลด์</b> ชี้สไลด์ก่อนและหลังของเรา เล่า 1 อย่างที่ผู้ทดสอบทำไม่ได้ และสิ่งที่แก้</span><img src="img/steps/s15/s15-a4-16-after.webp" alt="เลข 16 ตัวอย่างจอหลังแก้"></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Open Project</b> เปิด <code>.zip</code> ของ MVP แล้วชี้ของที่ฉันทำเอง 3 อย่าง</span><img src="img/steps/s15/s15-a4-17-open.webp" alt="เลข 17 ปุ่ม Open Project"></li>
</ol>
</div>

<div class="shot"><img src="img/steps/s15/s15-a4-code.webp" alt="จุด A บรรทัด a.append man_trap_FZ2" style="max-height:80px"></div>
<div class="dots">

A `a.append("man_trap_FZ2")` → ชื่อคำเตือนที่ Scene อ่าน

</div>
<div class="play"><div class="see"><b>ควรเห็น</b> ครบ 17 ขั้น และสาธิตทั้งหมดจบภายใน 5:00</div>
<div class="credit">ภาพจาก BENTO Emulator และ BENTO IDE เป็นตัวอย่าง ของเราใช้ภาพและโค้ดของเราเอง</div></div>

---

## กิจกรรม 4 ถอดเน็ตให้เห็นว่าระบบรอด และเล่าสิ่งที่ผู้ใช้สอน (ต่อ)

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> บอร์ดจริงค้างโดยไม่บอกออฟไลน์ ใน <b>BENTO IDE</b> อ่านบรรทัด 111–113 และ 150–156 ของ <code>aiot-s12-05-hmi-survives-offline</code> ว่าป้ายเปลี่ยนเมื่อไร Emulator ไม่ขึ้น "ปฏิเสธ" ดูคาบ 5 หน้า "กิจกรรม 3 ขั้น 1: ส่งขึ้น broker แก้ค่า รัน และนับ 10 ใบ" ของพังกู้ไม่ทัน เปิดคลิปสำรอง เวลาเหลือน้อย ข้ามไปสาธิตสด สาธิตสำคัญกว่าสไลด์</div>

<div class="shot"><img src="img/steps/s15/s15-crop-broker-refused.webp" alt="จอ Emulator ของ aiot-s10-03 บันไดสามขั้น ขั้น 2 broker ปฏิเสธ" style="max-height:110px"></div>
<div class="credit">ภาพจาก BENTO Emulator</div>

---

## งานรวม (ระดับ 5) ตอบคำถามและแก้สด

<div class="cols">
<div class="c55">
<div class="shot"><img src="img/guide/ide_export_ide_th_03_editor_main_py.webp" alt="BENTO IDE เปิดไฟล์ main.py พร้อม TERMINAL ด้านล่าง" style="max-height:290px"></div>
<div class="credit">ภาพจาก BENTO IDE เป็นไฟล์ตัวอย่างอื่น วันจริงเปิดไฟล์ MVP ล่าสุดของเราไว้ก่อนถึงคิว</div>
</div>
<div style="font-size:.78em">
<p><b>แก้สดที่อาจได้</b> เปลี่ยนเกณฑ์เตือน ข้อความเตือนบนจอ เพิ่ม field ใน payload ให้มือถือแสดง จำนวนรอบยืนยัน</p>
<p><b>คำถามที่อาจได้</b> ข้อความนี้วิ่งผ่าน topic อะไร เน็ตหลุดตรงนี้จะเกิดอะไร client id คืออะไร ทำไมต้องไม่ซ้ำ บรรทัดไหนกันเตือนผิด ผู้ใช้บอกอะไรที่ทำให้แก้</p>
<div class="boss">ฟังคำถามให้จบ แล้วตอบด้วยคำของตัวเอง ถ้าถูกขอให้แก้ ทำตามหน้าถัดไป</div>
</div>
</div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.8em} .sbs .steps li{align-items:center;margin:.2em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:52%;max-height:104px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## งานรวม (ต่อ แก้สด 1 จุด)

<div class="play sbs">
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> แก้ 1 จุดตามที่กรรมการขอ</span><img src="img/steps/s15/s15-q-1-edit.webp" alt="ตัวอย่างบรรทัดที่แก้ในตัวแก้โค้ด เลข 1"></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b></span><img src="img/steps/s15/s15-q-2-program.webp" alt="ปุ่ม Program to Device เลข 2"></li>
<li><span>ที่จอ <b>Eva Kit</b> อ่านผล แล้วบอกว่าตรงกับที่แก้อย่างไร</span><img src="img/steps/s15/s15-q-3-result.webp" alt="จอ HMI ที่อ่านผล เลข 3"></li>
</ol>
</div>
<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> แก้แล้ว error ใน <b>BENTO IDE</b> กด <b>Open Project</b> กลับไปไฟล์ <code>v_ok</code> อ่าน error 1 บรรทัดให้กรรมการฟัง แล้วบอกว่าจะแก้อย่างไร ยังได้คะแนน "อธิบายได้"</div>

<div class="play"><div class="see"><b>ควรเห็น</b> ผลบนจอเปลี่ยนตามที่แก้ <b>บอร์ดมีปัญหา:</b> ใน <b>BENTO IDE</b> กด Run on Emulator <b>ผ่านเมื่อ</b> แก้ รัน และเห็นผลภายใน 2 นาที</div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div></div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.8em} .sbs .steps li{align-items:center;margin:.22em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:54%;max-height:112px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## ซ้อมแก้สด: ทำให้ภารกิจไม่ผ่าน แล้วแก้กลับ (1/9) เปิดตัวอย่าง

<div class="play sbs">
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Examples</b></span><img src="img/steps/s15/s15-lg-01-examples.webp" alt="ปุ่ม Examples บนแถบของ BENTO IDE เลข 1"></li>
<li><span>ใน <b>BENTO IDE</b> ช่องค้นหาซ้ายบน พิมพ์ <code>hmi-logistics-scene-basic</code></span><img src="img/steps/s15/s15-lg-02-search.webp" alt="ช่องค้นหาใน Example Explorer เลข 2"></li>
<li><span>ใน <b>BENTO IDE</b> กดการ์ด <b>Smart HMI: ห้องเย็น + BENTO Scene แบบพื้นฐาน</b></span><img src="img/steps/s15/s15-lg-03-card.webp" alt="ชื่อการ์ดตัวอย่างห้องเย็นแบบพื้นฐาน เลข 3"></li>
<li><span>ใน <b>BENTO IDE</b> มุมล่างขวา กด <b>Open in Python</b></span><img src="img/steps/s15/s15-lg-04-open.webp" alt="ปุ่ม Open in Python ใต้ภาพตัวอย่าง เลข 4"></li>
</ol>
</div>

<div class="play"><div class="see"><b>ควรเห็น</b> โค้ดของตัวอย่างขึ้นในตัวแก้โค้ด</div>
<div class="credit">ภาพจาก BENTO IDE</div></div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.8em} .sbs .steps li{align-items:center;margin:.22em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:54%;max-height:112px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## ซ้อมแก้สด: ทำให้ภารกิจไม่ผ่าน แล้วแก้กลับ (2/9) คัดลอก 5 บรรทัด

<div class="play sbs">
<ol class="steps" style="counter-reset:st 4">
<li><span>สลับไปหน้าต่าง <b>BENTO Scene</b></span><img src="img/steps/s15/s15-lg-05-to-scene.webp" alt="หัวหน้าต่าง BENTO Scene เลข 5"></li>
<li><span>ใน <b>BENTO Scene</b> แถบบน กด <b>เปลี่ยนระบบ</b></span><img src="img/steps/s15/s15-lg-06-change.webp" alt="ปุ่ม เปลี่ยนระบบ เลข 6"></li>
<li><span>ใน <b>BENTO Scene</b> รายการระบบ กด <b>ศูนย์กระจายสินค้าห้องเย็น</b></span><img src="img/steps/s15/s15-lg-07-pick.webp" alt="การ์ดศูนย์กระจายสินค้าห้องเย็นในรายการระบบ เลข 7"></li>
<li><span>ใน <b>BENTO Scene</b> แผง <b>ต่อบอร์ด</b> ซ้ายมือ กดปุ่มคัดลอกข้างกล่อง 5 บรรทัด</span><img src="img/steps/s15/s15-lg-08-copy.webp" alt="ปุ่มคัดลอกข้างกล่อง 5 บรรทัดในแผงต่อบอร์ด เลข 8"></li>
</ol>
</div>

<div class="play"><div class="see"><b>ควรเห็น</b> ระบบเป็นห้องเย็น และ 5 บรรทัดอยู่ในคลิปบอร์ด</div>
<div class="credit">ภาพจาก BENTO Scene 0.7.4 เลขที่อยู่ของเราจะต่างจาก 127.0.0.1</div></div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.8em} .sbs .steps li{align-items:center;margin:.22em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:54%;max-height:112px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## ซ้อมแก้สด: ทำให้ภารกิจไม่ผ่าน แล้วแก้กลับ (3/9) วางทับ

<div class="play sbs">
<ol class="steps" style="counter-reset:st 8">
<li><span>สลับกลับไปหน้าต่าง <b>BENTO IDE</b></span><img src="img/steps/s15/s15-lg-09-to-ide.webp" alt="หัวหน้าต่าง BENTO IDE เลข 9"></li>
<li><span>ใน <b>BENTO IDE</b> ลากเลือกบรรทัด 1–6 ตั้งแต่ <code>SCENE_IP = ""</code> ถึง <code>PREFIX = "…"</code></span><img src="img/steps/s15/s15-lg-10-select.webp" alt="บรรทัด 1 ถึง 6 ถูกเลือกในตัวแก้โค้ด เลข 10"></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Ctrl+V</b> (Mac <b>⌘V</b>) วาง 5 บรรทัดจากขั้น 8 ทับ</span><img src="img/steps/s15/s15-lg-11-pasted.webp" alt="หลังวาง บรรทัด 1 ขึ้นต้น BROKER และมี PREFIX บรรทัดเดียว เลขที่อยู่ปิดด้วยกล่องทึบ เลข 11"></li>
</ol>
</div>

<div class="play"><div class="see"><b>ควรเห็น</b> บรรทัด 1 ขึ้นต้น <code>BROKER =</code> และมี <code>PREFIX</code> บรรทัดเดียว</div>
<div class="credit">ภาพจาก BENTO IDE ช่องทึบคือเลขที่อยู่</div></div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.8em} .sbs .steps li{align-items:center;margin:.22em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:54%;max-height:112px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## ซ้อมแก้สด: ทำให้ภารกิจไม่ผ่าน แล้วแก้กลับ (4/9) ต่อบอร์ดแล้วลงโปรแกรม

<div class="boardcheck" style="background:#fff3e0;border-left:6px solid #ef6c00;border-radius:8px;padding:.2em .6em;margin:.15em 0;font-size:.58em;line-height:1.35"><b>เช็คก่อนต่อบอร์ด:</b> ที่จอบอร์ด หน้า Home › การ์ด <b>BENTO Playground</b> ถ้ายังมีโปรแกรมเก่ารันอยู่ ให้ลบก่อน<br>· กดปุ่มถังขยะที่แถวบนของหน้า (ถ้าขึ้น <b>Tap again</b> ให้กดซ้ำ)<br>· ถ้าโปรแกรมเต็มจอ ให้แตะมุมซ้ายบนของจอ › <b>Delete</b> › <b>Tap again</b><br>บอร์ดจะเริ่มใหม่เอง ถ้าข้ามขั้นนี้ TERMINAL จะขึ้น <code>[MQTT] Connecting to …</code> เองทั้งที่ยังไม่ได้รันอะไร</div>

<div class="play sbs">
<ol class="steps" style="counter-reset:st 11">
<li><span>ใน <b>BENTO IDE</b> มุมบนขวา กด <b>Connect</b></span><img src="img/steps/s15/s15-lg-12-connect.webp" alt="ปุ่ม Connect มุมบนขวา เลข 12"></li>
<li><span>ใน <b>Chrome</b> หน้าต่างเลือกพอร์ต กดแถว <b>KitProg3 CMSIS-DAP</b></span><img src="img/steps/s15/s15-lg-13-port.webp" alt="หน้าต่างเลือกพอร์ตของ Chrome แถว KitProg3 CMSIS-DAP เลข 13"></li>
<li><span>ใน <b>Chrome</b> กดปุ่ม <b>Connect</b></span><img src="img/steps/s15/s15-lg-14-connect.webp" alt="ปุ่ม Connect ในหน้าต่างเลือกพอร์ต เลข 14"></li>
<li><span>ใน <b>BENTO IDE</b> แถบบนซ้าย กด <b>Program to Device</b></span><img src="img/steps/s15/s15-lg-15-program.webp" alt="ปุ่ม Program to Device เลข 15"></li>
</ol>
</div>

<div class="play"><div class="see"><b>ควรเห็น</b> ทำ A และ B ในหน้าถัดไป แล้วจอ Eva Kit ขึ้น "ทุกห้องปกติ" <b>บอร์ดมีปัญหา:</b> ข้ามขั้น 12–14 แล้วกด <b>Run on Emulator</b> แทน <b>Program to Device</b> ทุกครั้ง</div>
<div class="credit">ภาพจาก BENTO IDE และ Chrome บน macOS ชื่อพอร์ตบน Windows ยังไม่ได้ตรวจ</div></div>

---

## ซ้อมแก้สด: ทุกครั้งหลังกด Program to Device

<div class="duo">
<figure><img src="img/steps/s15/s15-rep-a.webp" alt="กล่อง Replace on the board ปุ่ม Replace ตัว A"><figcaption><b>A</b> ใน <b>BENTO IDE</b> ถ้าขึ้นกล่อง <b>Replace … on the board?</b> กด <b>Replace</b></figcaption></figure>
<figure><img src="img/steps/s15/s15-rep-b.webp" alt="กล่อง Upload Successful ปุ่ม OK ตัว B"><figcaption><b>B</b> ใน <b>BENTO IDE</b> รอจนขึ้น <b>Upload Successful</b> แล้วกด <b>OK</b></figcaption></figure>
</div>

<div class="see"><b>ควรเห็น</b> กล่องปิด และจอ Eva Kit เริ่มโปรแกรมใหม่ ไม่ขึ้นกล่อง A ก็ไปข้อ B ได้เลย</div>
<div class="credit">ภาพจาก BENTO IDE ชื่อโปรแกรมในกล่องจะต่างจากภาพ</div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.8em} .sbs .steps li{align-items:center;margin:.22em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:54%;max-height:112px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## ซ้อมแก้สด: ทำให้ภารกิจไม่ผ่าน แล้วแก้กลับ (5/9) รันภารกิจรอบแรก

<div class="play sbs">
<ol class="steps" style="counter-reset:st 15">
<li><span>สลับไปหน้าต่าง <b>BENTO Scene</b></span><img src="img/steps/s15/s15-lg-16-to-scene.webp" alt="หัวหน้าต่าง BENTO Scene เลข 16"></li>
<li><span>ใน <b>BENTO Scene</b> แผงล่างขวา กดแท็บ <b>ภารกิจ</b></span><img src="img/steps/s15/s15-lg-17-mission.webp" alt="แท็บภารกิจ เลข 17"></li>
<li><span>ใน <b>BENTO Scene</b> แถว <b>คนติดในห้องแช่แข็ง</b> กด <b>เริ่ม</b></span><img src="img/steps/s15/s15-lg-18-start.webp" alt="ปุ่ม เริ่ม ของแถวคนติดในห้องแช่แข็ง เลข 18"></li>
</ol>
</div>

<div class="play"><div class="see"><b>ควรเห็น</b> การ์ดภารกิจขึ้น <b>ผ่าน</b> (Scene ก่อเหตุให้เอง)</div>
<div class="credit">ภาพจาก BENTO Scene 0.7.4 เลื่อนรายการภารกิจลงจนเจอแถวนี้</div></div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.8em} .sbs .steps li{align-items:center;margin:.22em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:54%;max-height:112px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## ซ้อมแก้สด: ทำให้ภารกิจไม่ผ่าน แล้วแก้กลับ (6/9) แก้ 1 ตัวอักษร

<div class="play sbs">
<ol class="steps" style="counter-reset:st 18">
<li><span>สลับไปหน้าต่าง <b>BENTO IDE</b></span><img src="img/steps/s15/s15-lg-19-to-ide.webp" alt="หัวหน้าต่าง BENTO IDE เลข 19"></li>
<li><span>ใน <b>BENTO IDE</b> บรรทัด 553 แก้ <code>man_trap_FZ2</code> เป็น <code>man_trap_FZ3</code></span><img src="img/steps/s15/s15-lg-20-line.webp" alt="บรรทัด 553 a.append man_trap_FZ2 เลข 20"></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b></span><img src="img/steps/s15/s15-lg-21-program.webp" alt="ปุ่ม Program to Device เลข 21"></li>
</ol>
</div>

<div class="play"><div class="see"><b>ควรเห็น</b> จอ Eva Kit เริ่มโปรแกรมใหม่</div>
<div class="credit">ภาพจาก BENTO IDE เลขบรรทัดนับหลังวาง 5 บรรทัดแล้ว</div></div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.8em} .sbs .steps li{align-items:center;margin:.22em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:54%;max-height:112px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## ซ้อมแก้สด: ทำให้ภารกิจไม่ผ่าน แล้วแก้กลับ (7/9) ภารกิจต้องไม่ผ่าน

<div class="play sbs">
<ol class="steps" style="counter-reset:st 21">
<li><span>สลับไปหน้าต่าง <b>BENTO Scene</b></span><img src="img/steps/s15/s15-lg-22-to-scene.webp" alt="หัวหน้าต่าง BENTO Scene เลข 22"></li>
<li><span>ใน <b>BENTO Scene</b> การ์ดภารกิจ กด <b>ตรวจอีกครั้ง</b></span><img src="img/steps/s15/s15-lg-23-again.webp" alt="ปุ่ม ตรวจอีกครั้ง บนการ์ดภารกิจ เลข 23"></li>
</ol>
</div>
<div class="shot"><img src="img/steps/s15/s15-cold-fail.webp" alt="การ์ดภารกิจขึ้น ไม่ผ่าน เพราะไม่มี man_trap_FZ2" style="max-height:150px;filter:none"></div>

<div class="play"><div class="see"><b>ควรเห็น</b> การ์ดขึ้น <b>ไม่ผ่าน</b> และบอกว่าไม่มี <code>man_trap_FZ2</code> แบบภาพล่าง</div>
<div class="credit">ภาพจาก BENTO Scene 0.7.4 ก่อนกด การ์ดยังเป็นผลรอบก่อน</div></div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.8em} .sbs .steps li{align-items:center;margin:.22em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:54%;max-height:112px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## ซ้อมแก้สด: ทำให้ภารกิจไม่ผ่าน แล้วแก้กลับ (8/9) แก้กลับ

<div class="play sbs">
<ol class="steps" style="counter-reset:st 23">
<li><span>สลับไปหน้าต่าง <b>BENTO IDE</b></span><img src="img/steps/s15/s15-lg-24-to-ide.webp" alt="หัวหน้าต่าง BENTO IDE เลข 24"></li>
<li><span>ใน <b>BENTO IDE</b> บรรทัด 553 แก้กลับเป็น <code>man_trap_FZ2</code></span><img src="img/steps/s15/s15-lg-25-back.webp" alt="บรรทัด 553 ที่ยังเป็น FZ3 เลข 25"></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b></span><img src="img/steps/s15/s15-lg-26-program.webp" alt="ปุ่ม Program to Device เลข 26"></li>
</ol>
</div>

<div class="play"><div class="see"><b>ควรเห็น</b> จอ Eva Kit เริ่มโปรแกรมใหม่</div>
<div class="credit">ภาพจาก BENTO IDE</div></div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.8em} .sbs .steps li{align-items:center;margin:.22em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:54%;max-height:112px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## ซ้อมแก้สด: ทำให้ภารกิจไม่ผ่าน แล้วแก้กลับ (9/9) ยืนยันว่าผ่าน

<div class="play sbs">
<ol class="steps" style="counter-reset:st 26">
<li><span>สลับไปหน้าต่าง <b>BENTO Scene</b></span><img src="img/steps/s15/s15-lg-27-to-scene.webp" alt="หัวหน้าต่าง BENTO Scene เลข 27"></li>
<li><span>ใน <b>BENTO Scene</b> การ์ดภารกิจ กด <b>ตรวจอีกครั้ง</b></span><img src="img/steps/s15/s15-lg-28-again.webp" alt="ปุ่ม ตรวจอีกครั้ง บนการ์ดภารกิจ เลข 28"></li>
</ol>
</div>
<div class="shot"><img src="img/steps/s15/s15-cold-pass.webp" alt="การ์ดภารกิจขึ้น ผ่าน" style="max-height:150px;filter:none"></div>

<div class="play"><div class="see"><b>ควรเห็น</b> การ์ดขึ้น <b>ผ่าน</b> เหมือนรอบแรก แบบภาพล่าง</div>
<div class="credit">ภาพจาก BENTO Scene 0.7.4 ก่อนกด การ์ดยังเป็นผลรอบก่อน</div></div>

---

## ซ้อมแก้สด: ถ้าไม่เห็นแบบนี้

<div class="tip" style="font-size:.72em">ต่อจากคาบ 10 หน้า "กิจกรรม 1 ขั้น 3: ทำให้ภารกิจไม่ผ่านด้วยการแก้ชื่อคำเตือน 1 ตัวอักษร" ที่เราแก้กับ <code>hmi-pos-scene-basic</code> วันนี้ซ้อมวิธีเดียวกันเป็นแก้สดจับเวลา 2 นาที บนจอของสายเรา</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ถ้าแก้แล้วยังเห็น <b>ผ่าน</b> แบบภาพล่าง แปลว่าบอร์ดยังรันโค้ดเก่า ใน <b>BENTO IDE</b> กด <b>Program to Device</b> ใหม่ก่อนกด <b>ตรวจอีกครั้ง</b></div>

<div class="shot"><img src="img/steps/s15/s15-cold-pass.webp" alt="ถ้าแก้แล้วยังเห็นการ์ดขึ้น ผ่าน แปลว่าบอร์ดรันโค้ดเก่า" style="max-height:100px"></div>
<div class="credit">เห็นแบบนี้หลังแก้เป็น FZ3 = บอร์ดยังรันโค้ดเก่า (BENTO Scene 0.7.4)</div>

---

<style scoped>table{font-size:.72em} td,th{padding:2px 8px}</style>

## เลือกตัวซ้อมของสายเรา (ผลที่โค้ชรันจริงใน Emulator)

| สาย | ตัวอย่าง (basic) | ภารกิจ | ผลที่โค้ชรัน |
|---|---|---|---|
| ห้องเย็น | `hmi-logistics-scene-basic` | `man_trap` | ผ่าน และเมื่อแก้ `man_trap_FZ2`→`man_trap_FZ3` (บรรทัด 554 ก่อนวาง หลังวาง 5 บรรทัดเป็น 553) ไม่ผ่าน |
| ร้านค้า | `hmi-pos-scene-basic` | `fridge_door` | ผ่าน และเมื่อแก้ `fridge_door_open`→`fridge_door_opn` (บรรทัด 394) ไม่ผ่าน |
| โรงงาน | `hmi-industry-scene-basic` (<a href="https://ide.bentoedge.com/?example=hmi-industry-scene-basic" target="_blank">เปิดด้วยลิงก์</a>) | `air_low` | ผ่าน และเมื่อแก้ `air_low`→`air_lo` (บรรทัด 105) ไม่ผ่าน |
| อาคาร | `hmi-building-scene-basic` | `server_room_hot` | ผ่าน และเมื่อแก้ `srv_temp_high`→`srv_temp_hi` (บรรทัด 812) ไม่ผ่าน |
| อาคาร | `hmi-building-scene-basic` | `meter_comm` | ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 |
| พลังงาน | `hmi-energy-scene-basic` | `overvoltage` | ผ่าน และเมื่อแก้ `grid_overvoltage`→`grid_overvolt` (บรรทัด 369) ไม่ผ่าน |
| พลังงาน | `hmi-energy-scene-basic` | `sec_retained` | ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 |
| เมือง | `hmi-city-ops-scene-basic` | `ambulance_route` | ผ่าน และเมื่อแก้ `{"route":`→`{"rte":` (บรรทัด 675) ไม่ผ่าน |
| ความปลอดภัย | `hmi-security-scene-basic` | `supervisory` | ผ่าน (ไม่มีผลแก้ชื่อ) |
| ผู้สูงอายุ | `hmi-elder-care-scene-basic` | `med_cabinet` | ผ่าน (ไม่มีผลแก้ชื่อ) |

<div class="shot"><img src="img/steps/s15/s15-crop-basic-eight.webp" alt="จอจริงของตัวอย่าง basic ทั้ง 8 ตามลำดับแถวในตาราง แต่ละภาพมีชื่อตัวอย่างใต้ภาพ" style="max-height:100px"></div>
<div class="credit">จอของตัวอย่างทั้ง 8 ตามลำดับแถว (BENTO Emulator)</div>

---

<style scoped>table{font-size:.72em} td,th{padding:2px 8px}</style>

## เลือกตัวซ้อมของสายเรา (ผลที่โค้ชรันจริงใน Emulator) (ต่อ)

<div class="tip">ภารกิจอื่นและตัวอย่างระดับ mid และ pro โค้ชเฉลยบนจอ ห้ามบอกว่าผ่านหรือไม่ผ่านล่วงหน้า ชื่อเดียวกันมีหลายที่ในไฟล์ แก้เฉพาะบรรทัดในตาราง</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> แก้แล้วยังผ่าน ตรวจว่าแก้บรรทัดที่บอกในตาราง ไม่ใช่ชื่อเดียวกันที่อื่น แล้วกด <b>Program to Device</b> ใหม่ก่อนกด <b>ตรวจอีกครั้ง</b></div>

<div class="shot"><img src="img/steps/s15/s15-crop-pass-rows.webp" alt="ผลภารกิจของ Scene ขึ้นผ่าน พร้อมข้อที่ตรวจ" style="max-height:230px"></div>
<div class="credit">ภาพจาก BENTO Scene</div>

---

## ของพังตอนถึงคิว ทำอย่างไร

<div class="cols">
<div class="c55">

<div style="font-size:.86em">

| ถ้า… | ทำแบบนี้ |
|---|---|
| Wi-Fi ห้องล่ม | ทำ 3 ขั้นในหน้าถัดไป |
| reTerminal ไม่ติด | บอร์ดมีปัญหา: ใน **BENTO IDE** เลือกบอร์ด **BENTO RPi (reTerminal)** แล้วกด **Run on Emulator** กับไฟล์เดียวกัน |
| Eva Kit ไม่ส่ง | ใช้ลูกบิดหรือค่าจำลอง แล้วบอกกรรมการ |
| แก้สดแล้ว error | กลับ `v_ok` อ่าน error 1 บรรทัด บอกว่าจะแก้อย่างไร |
| ตื่นเต้นจนลืม | ดูการ์ด 5 ช่วง ①–⑤ |
| เวลาเหลือน้อย | ข้ามไปสาธิตสด สาธิตสำคัญกว่าสไลด์ |

</div>

</div>
<div>
<div class="duo" style="gap:8px">
<figure><img src="img/ex/hmi-security-scene-basic.webp" alt="จอขึ้นป้าย SIM NO BROKER" style="max-height:120px"><figcaption>ป้าย SIM สีเหลือง <code>hmi-security-scene-basic</code></figcaption></figure>
<figure><img src="img/ex/aiot-s12-03-reconnect-backoff.webp" alt="ถอยห่างแล้วรีเซ็ต" style="max-height:120px"><figcaption>broker กลับมา ต่อใหม่เอง <code>aiot-s12-03-reconnect-backoff</code></figcaption></figure>
</div>
</div>
</div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.8em} .sbs .steps li{align-items:center;margin:.2em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:52%;max-height:104px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## ของพังตอนถึงคิว: Wi-Fi ห้องล่ม

<div class="play sbs">
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> ไฟล์ reTerminal ตั้ง <code>BROKER = ""</code> (ไฟล์ที่อ่าน PLC ตั้ง <code>PLC_HOST = ""</code> ด้วย)</span><img src="img/steps/s15/s15-w-1-broker.webp" alt="บรรทัด BROKER และ PLC_HOST เป็นค่าว่าง เลข 1"></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> ลง reTerminal</span><img src="img/steps/s15/s15-w-2-program.webp" alt="ปุ่ม Program to Device เลข 2"></li>
<li><span>ที่จอ <b>reTerminal</b> ชี้ป้าย <code>SIM  Set SCENE_IP first</code> แล้วสาธิตตรรกะต่อ จากนั้นเปิดคลิปสำรอง</span><img src="img/steps/s15/s15-w-3-sim.webp" alt="ป้าย SIM Set SCENE_IP first เลข 3"></li>
</ol>
</div>

<div class="play"><div class="see"><b>ควรเห็น</b> จอยังวิ่งด้วยค่าจำลอง และป้ายบอกว่าเป็น SIM</div><div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator ไฟล์สายเครื่องจักร ไม่ใช่สายเรา</div></div>

---

## ของพังตอนถึงคิว ทำอย่างไร (ต่อ)

<div class="tip" style="font-size:.72em"><b>reTerminal ที่ยังไม่เคยจับคู่กับ BENTO IDE</b> ทำ 11 ขั้นใน 3 หน้าถัดไป</div>

<div class="rule" style="font-size:.86em">ของพังกลางทางได้ ขอให้จอบอกได้ว่าพังตรงไหน แล้วสาธิตต่อ ทำตามลำดับที่ซ้อมในคาบ 14</div>

<div class="shot"><img src="img/course/rt_step1_settings_bento_ide.webp" alt="จอ reTerminal หน้า Settings › BENTO IDE ช่องใส่ PIN จาก BENTO IDE ยังว่าง" style="max-height:130px"></div>
<div class="credit">ภาพจากจอ reTerminal</div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.8em} .sbs .steps li{align-items:center;margin:.2em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:52%;max-height:104px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## ของพังตอนถึงคิว: จับคู่ reTerminal ด้วย PIN (1/3: เลือกบอร์ดใน IDE)

<div class="play sbs">
<ol class="steps">
<li><span>IDE: แถบบนสุด กด <b>Welcome</b></span><img src="img/steps/s15/s15-rt-welcome.webp" alt="ปุ่ม Welcome เลข 1"></li>
<li><span>IDE: กด <b>›</b> จนเห็นการ์ด <b>BENTO RPi (reTerminal)</b></span><img src="img/steps/s15/s15-rt-arrow.webp" alt="ปุ่ม › เลข 2"></li>
<li><span>IDE: คลิกการ์ด <b>BENTO RPi (reTerminal)</b></span><img src="img/steps/s15/s15-rt-board.webp" alt="การ์ด BENTO RPi (reTerminal) เลข 3"></li>
<li><span>IDE: กด <b>X</b> ปิดหน้าต่าง Welcome</span><img src="img/steps/s15/s15-rt-close.webp" alt="ปุ่ม X เลข 4"></li>
</ol>
</div>

<div class="play"><div class="see"><b>ควรเห็น</b> หน้าต่าง Welcome ปิด เห็นปุ่ม <b>Program to Device</b></div><div class="credit">ภาพจาก BENTO IDE</div></div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.8em} .sbs .steps li{align-items:center;margin:.2em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:52%;max-height:116px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## ของพังตอนถึงคิว: จับคู่ reTerminal ด้วย PIN (2/3: ส่งโปรแกรมและใส่ PIN)

<div class="play sbs">
<ol class="steps" style="counter-reset:st 4">
<li><span>IDE: กด <b>Program to Device</b></span><img src="img/steps/s15/s15-rt-1-program.webp" alt="ปุ่ม Program to Device เลข 5"></li>
<li><span>IDE: ครั้งแรกขึ้น <b>Program your BENTO RPi</b> อ่าน PIN</span><img src="img/steps/s15/s15-rt-pin-dialog.webp" alt="กล่อง Program your BENTO RPi PIN ปิดด้วยกล่องทึบ เลข 6"></li>
<li><span>reTerminal: ที่ <b>Settings</b> แตะ <b>BENTO IDE</b></span><img src="img/steps/s15/s15-rt-bento-ide.webp" alt="หัวข้อ BENTO IDE ในหน้า Settings เลข 7"></li>
<li><span>reTerminal: พิมพ์ PIN ที่ IDE แสดง</span><img src="img/steps/s15/s15-rt-2-pin.webp" alt="ช่องใส่ PIN บนจอ reTerminal เลข 8"></li>
</ol>
</div>

<div class="play"><div class="see"><b>ควรเห็น</b> reTerminal ขึ้น <b>Enter your BENTO PIN</b></div><div class="credit">ภาพจาก BENTO IDE และจอ reTerminal (ปิดเลข PIN ด้วยกล่องทึบ)</div></div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.8em} .sbs .steps li{align-items:center;margin:.2em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:52%;max-height:140px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## ของพังตอนถึงคิว: จับคู่ reTerminal ด้วย PIN (3/3: ยืนยันบอร์ด)

<div class="play sbs">
<ol class="steps" style="counter-reset:st 8">
<li><span>reTerminal: พิมพ์ <b>BENTO PIN</b> ที่โค้ชบอก (ไม่ใช่ PIN จาก IDE ข้อ 6)</span><img src="img/steps/s15/s15-rt-bento-pin.webp" alt="หน้าต่าง Enter your BENTO PIN เลข 9"></li>
<li><span>IDE: การ์ด <b>Is this your board?</b> กด <b>Yes</b></span><img src="img/steps/s15/s15-rt-3-yes.webp" alt="ปุ่ม Yes เลข 10"></li>
<li><span>IDE: ขึ้น <b>Upload Successful</b> กด <b>OK</b></span><img src="img/steps/s15/s15-rt-4-ok.webp" alt="ปุ่ม OK เลข 11"></li>
</ol>
</div>

<div class="play"><div class="see"><b>ควรเห็น</b> โปรแกรมรันบน reTerminal ครั้งต่อไปไม่ถาม PIN อีก</div><div class="credit">ภาพจาก BENTO IDE และจอ reTerminal (ปิดเลข PIN ด้วยกล่องทึบ)</div></div>

---

<!-- _class: sec -->

<div class="when">นาฬิกางาน 0:10 (ชม.:นาที) ใช้เวลา 56 นาที</div>

# สาธิตชุดที่ 1

<div class="flow anim-in"><b>คนที่ 1<br>0:10</b><b>คนที่ 2<br>0:18</b><b>คนที่ 3<br>0:26</b><b>คนที่ 4<br>0:34</b><b>คนที่ 5<br>0:42</b><b>คนที่ 6<br>0:50</b><b>คนที่ 7<br>0:58</b></div>

<div class="budget"><span>สาธิต <b>5:00</b></span><span>ถามตอบ + แก้สด <b>2:30</b></span><span>เปลี่ยนคน <b>0:30</b></span></div>
<!-- nopic-ok: ป้ายแบ่งช่วงเวลา มีแต่ลำดับคนสาธิต ไม่มีหน้าจอให้จับภาพ -->

---

<!-- _class: brk -->

# พัก 10 นาที

1:06–1:16 คนที่ 8 ตั้งโต๊ะ คนที่สาธิตแล้วเขียนใบความเห็นให้เพื่อนต่อ
<!-- nopic-ok: หน้าพักเบรก ไม่มีหน้าจอให้จับภาพ -->

---

<!-- _class: sec -->

<div class="when">นาฬิกางาน 1:16 (ชม.:นาที) ใช้เวลา 48 นาที</div>

# สาธิตชุดที่ 2

<div class="flow anim-in"><b>คนที่ 8<br>1:16</b><b>คนที่ 9<br>1:24</b><b>คนที่ 10<br>1:32</b><b>คนที่ 11<br>1:40</b><b>คนที่ 12<br>1:48</b><b>คนที่ 13<br>1:56</b></div>

<div class="budget"><span>สาธิต <b>5:00</b></span><span>ถามตอบ + แก้สด <b>2:30</b></span><span>เปลี่ยนคน <b>0:30</b></span></div>
<!-- nopic-ok: ป้ายแบ่งช่วงเวลา มีแต่ลำดับคนสาธิต ไม่มีหน้าจอให้จับภาพ -->

---

## 2:04 เดินชมผลงาน แล้ว 2:20 สะท้อนคิด

<div class="flow" style="background:#8e24aa;border-radius:12px;padding:.4em"><b>ลองใช้<br>MVP ของเพื่อน</b><i>→</i><b>ชอบที่สุด</b><i>→</i><b>ยังไม่เข้าใจ</b><i>→</i><b>ข้อเสนอ 1 อย่าง</b><i>→</i><b>ผู้ใช้จะใช้ไหม 1–5</b></div>

<div class="cols">
<div class="c45">
<div class="duo">
<figure><img src="img/course/app-stale.webp" alt="จอบอกว่าค่าค้างมากี่วินาที" style="max-height:150px"><figcaption>"ชอบที่จอบอกว่าค่าค้างมากี่วินาที"</figcaption></figure>
<figure><img src="img/ex/hmi-elder-care-scene-basic.webp" alt="ปุ่มรับทราบอยู่ใต้กล่องเตือน" style="max-height:150px"><figcaption>"ลองย้ายปุ่มรับทราบไว้ใต้ข้อความเตือน"</figcaption></figure>
</div>
<div class="warn"><b>กว้างเกินไป</b> "ดีมาก" "สวย" "น่าจะทำให้ดีขึ้น"</div>
<div class="no">ใบความเห็นไม่ใส่ชื่อผู้เขียน โค้ชรวบรวมแล้วส่งคืนเจ้าของ</div>
</div>
<div>
<div class="dt" style="font-size:.74em">

**สะท้อนคิด: เขียนคนเดียว 10 นาที แล้วแชร์ 1 ประโยค**

1. ตอนคาบ 2 ฉันคิดว่าระบบสมองกลฝังตัวในหน้างานคือ… **ตอนนี้ฉันคิดว่า…**
2. เรื่องที่ยากที่สุดที่ **ฉันทำได้เองแล้ว** คือ…
3. ถ้าเริ่มใหม่ ฉันจะทำอะไร **ต่างไป 1 อย่าง**
4. ขั้นต่อไปของฉัน (งาน ฝึกงาน หัวข้อโปรเจกต์จบ หรือเรื่องที่อยากเรียนต่อ)

</div>
<div class="budget" style="background:#124e78;border-radius:10px;padding:.3em"><span>กิจกรรมที่ผ่านวันนี้ <b>0–5</b></span><span>ความมั่นใจ <b>1–5</b></span><span>ไม่มีคำตอบผิด</span></div>
</div>
</div>

---

## 2:40 ย้อนดูเส้นทาง 15 คาบ แล้วเลือกเส้นต่อไป

<div class="cols">
<div class="c55">
<svg viewBox="0 0 540 410" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="width:100%;max-height:330px;background:#fff;border-radius:8px;border:1px solid #cfd8dc" role="img" aria-label="บันได LVGL 11 ขั้น จากคาบ 2 ถึงคาบ 14 ขั้นละ 1 แนวคิด">
<g font-size="13" fill="#fff" font-weight="700">
<g><rect x="10" y="374" width="380" height="32" rx="6" fill="#1e88e5"/><text x="20" y="395">ขั้น 1 คาบ 2 จอคือต้นไม้ของ object</text></g>
<g><rect x="24" y="338" width="380" height="32" rx="6" fill="#1e88e5"/><text x="34" y="359">ขั้น 2 คาบ 3 จอสั่งของจริง ของจริงขึ้นจอ</text></g>
<g><rect x="38" y="302" width="380" height="32" rx="6" fill="#1e88e5"/><text x="48" y="323">ขั้น 3 คาบ 4 วาดเป็นรอบ งานเดียวแตะจอ</text></g>
<g><rect x="52" y="266" width="380" height="32" rx="6" fill="#1e88e5"/><text x="62" y="287">ขั้น 4 คาบ 5 จอไม่ค้างระหว่างส่งเน็ต</text></g>
<g><rect x="66" y="230" width="380" height="32" rx="6" fill="#00897b"/><text x="76" y="251">ขั้น 5 คาบ 6 กล่อง แท็บ สี และเสียง</text></g>
<g><rect x="80" y="194" width="380" height="32" rx="6" fill="#00897b"/><text x="90" y="215">ขั้น 6 คาบ 7 ถามก่อนสั่ง อ่านกลับหลังสั่ง</text></g>
<g><rect x="94" y="158" width="380" height="32" rx="6" fill="#1e88e5"/><text x="104" y="179">ขั้น 7 คาบ 8 จอเดียวในงบ widget</text></g>
<g><rect x="108" y="122" width="380" height="32" rx="6" fill="#00897b"/><text x="118" y="143">ขั้น 8 คาบ 9–10 จอ 3 ระดับ เตือนด้วยรูปทรงคู่สี</text></g>
<g><rect x="122" y="86" width="380" height="32" rx="6" fill="#5e35b1"/><text x="132" y="107">ขั้น 9 คาบ 11 ค่าเก่าต้องดูออกว่าเก่า</text></g>
<g><rect x="136" y="50" width="380" height="32" rx="6" fill="#1e88e5"/><text x="146" y="71">ขั้น 10 คาบ 13 บันทึกเหตุการณ์ กันแตะพลาด</text></g>
<g><rect x="150" y="14" width="380" height="32" rx="6" fill="#5e35b1"/><text x="160" y="35">ขั้น 11 คาบ 14 ภาพกับหน่วยความจำ จอรอดเน็ตหลุด</text></g>
</g>
<g font-size="12" fill="#37474f"><rect x="10" y="20" width="12" height="12" fill="#1e88e5"/><text x="27" y="31">Eva Kit</text><rect x="10" y="40" width="12" height="12" fill="#00897b"/><text x="27" y="51">reTerminal</text><rect x="10" y="60" width="12" height="12" fill="#5e35b1"/><text x="27" y="71">ทั้งสาย</text></g>
</svg>
<div class="credit">บันได LVGL ของคอร์ส ทุกขั้นทำด้วยคำสั่ง <code>ui</code> ส่วน style, flex/grid, timer และฟอนต์ เป็นแนวคิดที่ไปต่อในเส้น UI/LVGL</div>
</div>
</div>

<div class="shot"><img src="img/steps/s15/s15-crop-ladder-examples.webp" alt="ตัวอย่างจอบางขั้นของบันได A ถามก่อนสั่ง B จอ 3 ระดับ C จอรอดเน็ตหลุด" style="max-height:140px"></div>
<div class="credit">ตัวอย่างจอจริงเฉพาะบางขั้น (ไม่ใช่ทุกขั้น): A ขั้น 7 <code>aiot-s04-13</code>, B ขั้น 8 logistics basic/mid/pro, C ขั้น 11 <code>aiot-s12-05</code> (BENTO Emulator)</div>

---

## 2:40 ย้อนดูเส้นทาง 15 คาบ แล้วเลือกเส้นต่อไป (ต่อ เส้นทางต่อไปและ Design Thinking)

<div>
<div class="cards anim-in" style="grid-template-columns:repeat(2,1fr);gap:8px">
<div class="card" style="background:#1e88e5"><b>UI/LVGL</b>ต่อจากบันได 11 ขั้น<br>งาน: วิศวกร HMI ผู้ออกแบบจอหน้าเครื่อง</div>
<div class="card" style="background:#8e24aa"><b>Edge AI</b>ต่อจากโมเดลบนบอร์ดคาบ 4<br>งาน: วิศวกร Edge AI และ TinyML</div>
<div class="card" style="background:#00897b"><b>เครือข่าย</b>ต่อจาก MQTT และ Modbus<br>งาน: วิศวกร IIoT และ OT ระบบอัตโนมัติ</div>
<div class="card" style="background:#c62828"><b>ความปลอดภัย</b>ต่อจาก MQTTs สิทธิ์ และ Secure Core<br>งาน: วิศวกรความปลอดภัยระบบ OT</div>
</div>
<div class="think" style="font-size:.7em">เลือก 1 เส้นเป็นขั้นต่อไปของตัวเอง ทุกสายใช้ทักษะชุดเดียวกัน: ต่อหลายชิ้นให้ส่งข้อมูลถึงกัน ต่อกลับเองเมื่อเน็ตหลุด และฟังคนหน้างาน อาชีพของแต่ละสายอุตสาหกรรมอยู่ในใบงาน</div>
<div class="dt" style="font-size:.66em"><b>Design Thinking ทั้งวง:</b> ฟังใคร (Empathize) → ตั้งโจทย์อะไร (Define) → คิดกี่ทาง เลือกทางไหน (Ideate) → v0 หน้าตาอย่างไร (Prototype) → ผู้ใช้สอนอะไร แก้อะไร (Test)</div>
</div>
<!-- nopic-ok: การ์ดเส้นทางอาชีพ เป็นข้อความสรุปของคอร์ส ไม่มีภาพจับหน้าจอที่ตรงกัน -->

---

## ผสมจริง + จำลอง ขั้น E และโบรกเกอร์ห้องเรียน broker.bentoedge.com

<div class="cols">
<div>
<div class="quest"><b class="lv">ผสมจริง + จำลอง</b> กรรมการเข้าใจว่าส่วนไหนของระบบเป็นบอร์ดจริง<br><b>ทำ:</b> เตรียม 1 ประโยคก่อนสาธิต: ค่า … มาจากบอร์ด ที่เหลือ Scene จำลอง แล้วชี้คอลัมน์ <b>ที่มา</b> ในแผงข้อความ MQTT: แถว <b>บอร์ด</b> มาจากบอร์ด แถว <b>Scene</b> ที่มีป้าย <b>จำลอง</b> Scene สร้างเอง<br><b>ผ่านเมื่อ:</b> กรรมการชี้ได้เองว่าค่าไหนมาจากบอร์ด</div>
</div>
<div class="c40">
<div class="shot"><img src="img/steps/s15/s15-source-column.webp" alt="Scene กรอบ A คอลัมน์ที่มาในแผงข้อความ MQTT กรอบ B แถวจากบอร์ด กรอบ C บอร์ดในรายการ" style="max-height:230px"></div>
<div class="credit">A คอลัมน์ที่มา B แถวจากบอร์ด C บอร์ดในรายการ (BENTO Scene 0.7.4)</div>
</div>
</div>

<div class="tip" style="font-size:.7em">Eva Kit (เฟิร์มแวร์ 1.13.4 ขึ้นไป) ใช้ TLS พอร์ต <code>8886</code> reTerminal และเฟิร์มแวร์เก่าใช้ทางสำรอง <code>1884</code> (ไม่เข้ารหัส) ค่าอื่นอยู่ใน <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/CLASS_BROKER_th.md" target="_blank">ค่าที่ต้องใช้ topic และเมื่อต่อไม่ได้</a> ขั้นเต็มของการผสมอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/HYBRID_th.md" target="_blank">ผสมจริง + จำลอง</a> ขั้น D (แทน gateway หรือ PLC) จะมาทีหลัง</div>

---


## ผสมจริง + จำลอง ขั้น E และโบรกเกอร์ห้องเรียน broker.bentoedge.com (ต่อ โบรกเกอร์ห้องเรียน)

<div class="play sbs">
<ol class="steps">
<li><span>รันไฟล์ของเรา แล้วใน <b>BENTO Scene</b> กด <b>แผงช่าง</b> ดูแผง <b>ข้อความ MQTT</b> ขึ้นที่นี่ = broker ของ Scene</span><img src="img/steps/s15/s15-br-1-tech.webp" alt="ปุ่ม แผงช่าง บนแถบบนของ Scene เลข 1"></li>
<li><span>ใน <b>MQTT Explorer</b> ดูใต้ <code>bento/&lt;ชื่อผู้ใช้&gt;/</code> ที่ Subscribe ไว้ตาม<a href="esi-s05.html" target="_blank">สไลด์คาบ 5</a> ขึ้นที่นี่ = โบรกเกอร์ห้องเรียน</span><img src="img/steps/s15/s15-br-2-explorer.webp" alt="ต้นไม้หัวข้อใน MQTT Explorer ใต้ bento เลข 2"></li>
</ol>
</div>

<div class="rule" style="font-size:.7em">ไฟล์ที่มีรหัสผ่าน (เช่นไฟล์ reTerminal ที่ต้องใส่ <code>CLASS_PASSWORD</code>) ห้ามฉายหรือส่ง ส่งสำเนาที่แก้กลับเป็นตัวยึดเดิม <b>ผ่านเมื่อ:</b> ไม่มีรหัสผ่านบนจอหรือในไฟล์ที่ส่งกรรมการ</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ไม่ขึ้นทั้งสองที่ ไฟล์ยังไม่รัน หรือ topic อยู่นอกพื้นที่ของเรา (ดูกล่อง "ถ้าไม่เห็นแบบนี้" ของหน้าคาบ 5 เดียวกัน)</div>

<div class="credit">ภาพจาก BENTO Scene 0.7.4 และ MQTT Explorer (ปิดชื่อด้วยกล่องทึบ) ข้อความในภาพเป็นตัวอย่างทดสอบ</div>

---

## Portfolio จาก MVP และหลักฐานสนามของฉัน

<div class="cols">
<div>
<div class="cards anim-in" style="grid-template-columns:repeat(2,1fr);gap:8px">
<div class="card" style="background:#124e78"><b>① รีโปของ MVP</b>โค้ด 4 ชิ้น README ผังข้อมูล หัวไฟล์ "ของที่ฉันทำเอง" ไม่มีรหัสผ่านหรือข้อมูลส่วนตัว</div>
<div class="card" style="background:#8e24aa"><b>② คลิป 60 วินาที</b>ตัดจากคลิปประจำสัปดาห์ของคุณ: ปัญหา → ระบบรันจริง → ของที่ฉันทำเอง</div>
<div class="card" style="background:#1aa39a"><b>③ กรณีศึกษา 1 หน้า</b>ปัญหา → ผู้ใช้ → ทางแก้ → ผล → สิ่งที่เรียน</div>
<div class="card" style="background:#ef6c00"><b>④ (ถ้ามี) ผลทดสอบ</b>ก่อนแก้ หลังแก้ และเวลาที่ผู้ใช้ใช้ทำงาน</div>
</div>
<div class="quest"><b class="lv">สนามของฉัน</b> รวมงานสนามของฉันตลอดเทอมเป็นหลักฐานของตัวเอง<br><b>ทำ:</b> ใส่ใน Portfolio ภาพแท็บภารกิจที่ดีที่สุด 1 ภาพ โค้ด <code>on_&lt;id&gt;()</code> ที่แก้เอง และ 2–3 ประโยคว่าแก้อะไร<br><b>ผ่านเมื่อ:</b> มีภาพผลภารกิจ โค้ดที่แก้ และคำอธิบายที่เป็นของตัวเอง</div>
</div>
<div class="c40">
<div class="shot"><img src="img/steps/s15/s15-myscene-result.webp" alt="ผลภารกิจ ผ่าน ครบทุกข้อใน 1 นาที 0 วินาที พร้อมข้อที่ตรวจ" style="max-height:290px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 หน้าตาของผลภารกิจที่ใส่ใน Portfolio ตารางกลุ่มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/MY_SCENE_th.md" target="_blank">สนามของฉัน</a></div>
</div>
</div>

<div class="warn" style="font-size:.74em">ไม่ใส่ชื่อ ใบหน้า หรือคำพูดที่ระบุตัวผู้ทดสอบได้ ใน portfolio และคลิป</div>

---

<!-- clip:begin -->
## คลิปหลัง Demo Day (ไม่บังคับ แนะนำ): คลิปลงมือ

<div class="clip"><b>โจทย์</b> MVP ของคุณตั้งแต่ปัญหาจนถึง Demo Day: ผู้ใช้มีปัญหาอะไร ระบบ 4 ชิ้นทำงานอย่างไร จุดที่ติดหนักที่สุดคืออะไร และผู้ใช้หรือกรรมการสอนอะไรคุณ ใช้คลิปนี้ใน portfolio ได้ ทำคลิป ยาวไม่เกิน 2:00 นาที แนะนำแนวตั้ง 9:16 (แนวนอนก็ได้) ส่งที่ space.bentoedge.com </div>

<div class="cols">
<div>

<div class="cards clipcards anim-in" style="grid-template-columns:repeat(2,1fr)">
<div class="card" style="background:#124e78"><b>① ทำอะไรให้รันได้</b>บนบอร์ดของเรา หรือใน Scene ให้เพื่อนเห็นผลที่ได้ (บอร์ดมีปัญหา: BENTO Emulator)</div>
<div class="card" style="background:#6a1b9a"><b>② คิดอย่างไร</b>ทำไมเลือกทางนี้ และลองอะไรก่อน</div>
<div class="card" style="background:#00695c"><b>③ ติดตรงไหน</b>อาการที่เห็นจริง เช่น ข้อความบนจอหรือใน TERMINAL</div>
<div class="card" style="background:#bf360c"><b>④ แก้อย่างไร</b>ลองอะไรแล้วอะไรได้ผล ครั้งหน้าจะทำอย่างไร</div>
</div>

</div>
<div class="c40">
<div class="shot"><img src="img/guide/fnd_bigpicture_th.svg" alt="ผังข้อมูล ใครส่งอะไรให้ใคร ระหว่าง Scene บอร์ด และแอป" style="max-height:250px;background:#fff"></div>
<div class="credit">ภาพตัวอย่าง: ผังใครส่งอะไรให้ใคร ลองวาดของ MVP คุณแบบนี้</div>
</div>
</div>

<div class="tip"><b>เล่าครบ 4 เรื่องในการ์ดข้างบน</b><br>ห้ามมีรหัส Wi-Fi รหัสผ่าน หรือข้อมูลส่วนตัวของคนอื่น <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/clips/README_th.md" target="_blank">อ่านกติกาเต็ม</a></div>

---

<!-- clip:end -->

## ขยาย MVP ต่อ: อยากทำเรื่องไหน

<div class="cols">
<div class="c40">
<div class="shot"><img src="img/guide/w8_platform_ce.webp" alt="Scene ตั้งค่า TESAIoT Platform เลือกเซิร์ฟเวอร์ของคุณเอง Community Edition" style="max-height:200px"></div>
<div class="credit">ภาพจาก BENTO Scene ตั้งค่า › การเชื่อมต่อ › TESAIoT Platform › เซิร์ฟเวอร์ของคุณเอง (Community Edition)</div>
</div>
<div>
<ul class="anim-in" style="font-size:.76em">
<li><b>เก็บข้อมูลบนเซิร์ฟเวอร์ของเราเอง</b> → TESAIoT CE <b>หลายไซต์ แชร์ทีม</b> → TESAIoT Platform</li>
<li><b>ขนาดระบบและต้นทุน</b></li>
<li><b>เฝ้าระวัง ระดับบริการ รับมือเหตุ</b></li>
<li><b>อัปเดต สำรอง กู้คืน</b></li>
</ul>
<div class="quest" style="font-size:.72em"><b class="lv">ความสามารถเพิ่มเติม</b> สไลด์สำรอง "ถ้ามีอีก 3 เดือน": ขยายไปกี่ไซต์ เฝ้าระวังอะไรเพิ่ม ค่าใช้จ่ายประมาณเท่าไร MVP นี้ต่อเป็นหัวข้อโปรเจกต์จบ หรือฝึกงานกับหน้างานที่ไปคุยมาได้</div>
</div>
</div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.8em} .sbs .steps li{align-items:center;margin:.2em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:52%;max-height:104px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## ขยาย MVP ต่อ: อยากทำเรื่องไหน (ต่อ ไม่บังคับ ดูหลายไซต์ในภาพเดียว)

<div class="play sbs">
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> หน้า Welcome กดการ์ด <b>PSoC Edge Eval Kit</b></span><img src="img/steps/s15/s15-x-1-board.webp" alt="การ์ด PSoC Edge Eval Kit เลข 1"></li>
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Examples</b></span><img src="img/steps/s15/s15-x-2-examples.webp" alt="ปุ่ม Examples เลข 2"></li>
<li><span>ใน <b>BENTO IDE</b> ช่องค้นหา พิมพ์ <code>hmi-ev-scene-pro</code></span><img src="img/steps/s15/s15-x-3-search.webp" alt="ช่องค้นหา เลข 3"></li>
<li><span>ใน <b>BENTO IDE</b> กดการ์ด <b>Smart HMI: EV สถานีชาร์จ + BENTO Scene ขั้นสูง</b></span><img src="img/steps/s15/s15-x-4-card.webp" alt="ชื่อการ์ดตัวอย่าง EV ขั้นสูง เลข 4"></li>
</ol>
</div>

<div class="play"><div class="see"><b>ควรเห็น</b> หน้าต่างตัวอย่างเปิดขึ้น ตอนนี้ไม่บังคับ</div>
<div class="credit">ภาพจาก BENTO IDE</div></div>

---

<style scoped>
.sbs{display:block} .sbs .steps{font-size:.8em} .sbs .steps li{align-items:center;margin:.2em 0}
.sbs .steps li span{flex:1} .sbs .steps li img{width:52%;max-height:104px;object-fit:contain;object-position:right center;filter:none;border-radius:6px}
</style>

## ขยาย MVP ต่อ: ดูหลายไซต์ในภาพเดียว (ต่อ)

<div class="play sbs">
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> กด <b>Open in Python</b></span><img src="img/steps/s15/s15-x-5-open.webp" alt="ปุ่ม Open in Python เลข 5"></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b></span><img src="img/steps/s15/s15-x-6-program.webp" alt="ปุ่ม Program to Device เลข 6"></li>
<li><span>ที่จอ <b>Eva Kit</b> ดูแถบปุ่มล่าง บอกว่าแต่ละหน้าตอบคำถามอะไรของหัวหน้า</span><img src="img/steps/s15/s15-x-7-tabs.webp" alt="แถบปุ่มล่างของจอ เลข 7"></li>
</ol>
</div>

<div class="play"><div class="see"><b>ควรเห็น</b> จอไซต์มีแถบปุ่มล่างแบบภาพขั้น 7 (<code>hmi-farm-scene-pro</code> และ <code>hmi-logistics-scene-pro</code> ยังไม่มีสำหรับ Eva Kit ดูภาพในใบงาน) <b>บอร์ดมีปัญหา:</b> Run on Emulator</div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div></div>

---

## การบ้าน: ดูวิดีโอ 2 เรื่อง แล้วตอบเรื่องละ 1 ข้อ

<div class="hw3">
<!-- video:Cxl_3ANnE0A -->
<div class="vid">
<iframe width="208" height="117" src="https://www.youtube.com/embed/Cxl_3ANnE0A" title="Stephen Lead - how to give a kick-ass demo" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>Stephen Lead - how to give a kick-ass demo</b> ช่อง Ignite Sydney ราว 5 นาที <a href="https://www.youtube.com/watch?v=Cxl_3ANnE0A" target="_blank" rel="noopener">youtube.com/watch?v=Cxl_3ANnE0A</a></p>
<p><b>ดูแล้วตอบ:</b> ย้อนดูการสาธิตของเราวันนี้ ภาพแรกที่กรรมการเห็นคืออะไร และมันบอกปัญหาของใครชัดพอไหม</p>
</div>
</div>
<!-- /video:Cxl_3ANnE0A -->
<!-- video:pQnOBHNKlgs -->
<div class="vid">
<iframe width="208" height="117" src="https://www.youtube.com/embed/pQnOBHNKlgs" title="How Pitching Investors is Different Than Pitching Customers - Michael Seibel" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>How Pitching Investors is Different Than Pitching Customers - Michael Seibel</b> ช่อง Y Combinator ราว 6 นาที <a href="https://www.youtube.com/watch?v=pQnOBHNKlgs" target="_blank" rel="noopener">youtube.com/watch?v=pQnOBHNKlgs</a></p>
<p><b>ดูแล้วตอบ:</b> กรรมการ Demo Day อยากรู้อะไรจากเรา ต่างจากผู้ใช้หน้างานอย่างไร</p>
</div>
</div>
<!-- /video:pQnOBHNKlgs -->
</div>

<div class="tip" style="font-size:.7em"><b>คลิปหลัง Demo Day</b> ดูโจทย์ในหน้า "คลิปหลัง Demo Day (ไม่บังคับ แนะนำ): คลิปลงมือ"</div>
<!-- nopic-ok: การบ้านดูวิดีโอ YouTube ที่ฝังในหน้า ไม่มีภาพจับหน้าจอของเรา -->

---

<!-- _class: sec -->

<div class="when">2:55 ปิดงาน</div>

# สรุปท้ายคาบ

<div class="budget"><span>กิจกรรมที่ผ่าน <b>0–5</b></span><span>ความมั่นใจ <b>1–5</b></span><span>ใบสะท้อนคิด <b>4 ข้อ</b></span><span>ใบความเห็นเพื่อน <b>ส่งโค้ช</b></span></div>

<div class="flow"><b>I/O</b><i>→</i><b>บอร์ด</b><i>→</i><b>จอ HMI</b><i>→</i><b>BENTO Scene</b></div>

<div class="budget"><span>สายโซ่ 4 กล่อง + มือถือรับค่าและส่งคำสั่งกลับ</span><span>โหมด: <b>Emulator บนเครื่องเดียวกัน</b> · <b>บอร์ดจริงใน Wi-Fi เดียวกัน</b> · <b>ห้องร่วม</b></span></div>

<div class="lead">ขอบคุณทุกคนที่อยู่ด้วยกันครบ 15 คาบ</div>

**BENTO : : Make Anything.**
<!-- nopic-ok: หน้าสรุปปิดคาบ เป็นป้ายและลูกศรสายโซ่ ไม่มีหน้าจอให้จับภาพ -->
