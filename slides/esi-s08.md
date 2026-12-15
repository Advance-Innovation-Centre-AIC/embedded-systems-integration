---
marp: true
theme: default
paginate: true
transition: fade
header: "[หน้าหลักคอร์ส](../index.html#s08)"
title: "คาบที่ 8 งานรวมใหญ่ IoT App ตัวแรกของฉัน: Embedded Systems Integration"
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
.play.sgl{display:block} .sgl .steps{columns:2;column-gap:26px;font-size:.62em;margin:.1em 0} .sgl .steps li{break-inside:avoid;margin:.12em 0}
.sg{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin:.2em 0} .sg figure{margin:0;min-width:0} .sg img{width:100%;height:215px;object-fit:contain;border-radius:8px;filter:none;background:#0d1117;border:1px solid #cfd8dc;margin:0} .sg figcaption{font-size:.48em;line-height:1.25;text-align:center}
.sg.c4 img{height:170px}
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
</style>

<!-- _class: cover -->
<!-- _paginate: false -->

![bg right:44% vertical contain](img/ex/tiny-tank.webp)
![bg contain](img/guide/hmi-farm-3level-reterminal.webp)

# คาบ 08 งานรวมใหญ่ปิดช่วงที่ 1

## IoT App ตัวแรกของฉัน: Eva Kit + reTerminal

> **ทุกบรรทัดที่ส่ง ต้องอธิบายได้และแก้ได้ต่อหน้าโค้ช**

Embedded Systems Integration คาบ 8 จาก 15

---

## วันนี้ทำอะไร: Eva ส่งค่าถึงจอหน้างาน แล้วสาธิตทั้งห้อง

<p style="font-size:.8em;margin:.1em 0"><b>ทำไม</b> งานรวมใหญ่ปิดช่วงที่ 1 ดูว่าเราต่อของจริงได้ครบสาย และอธิบายทุกบรรทัดที่ส่งได้ ทำให้เล็กพอเสร็จวันนี้: Eva ส่ง <b>ค่าเดียว</b> ขึ้นจอหน้างานจอเดียว แล้วแตะรับทราบกลับได้</p>

<div class="shot fit"><img src="img/steps/s08/s08-p02-eva-field.webp" alt="จอ Eva (จาก Emulator) ค่า 50 ป้าย LIVE ส่งแล้ว 18 ครั้ง" style="max-height:268px"></div>

---

## วันนี้ทำอะไร: Eva ส่งค่าถึงจอหน้างาน แล้วสาธิตทั้งห้อง (ต่อ)

<div style="font-size:.84em">

| | กิจกรรม | ควรเห็นเมื่อเสร็จ |
|---|---|---|
| <img src="img/ex/aiot-s01-12-every-sense-at-once.webp" alt="จอ Eva Kit อ่านทุกเซนเซอร์ในคำสั่งเดียว" style="height:36px;filter:none"> | **1 คิดไอเดีย 8 แบบ แล้วเลือกหนึ่ง** ดูว่า Eva วัดอะไรด้วย `aiot-s01-12-every-sense-at-once` | ประโยคเดียวของไอเดีย ที่ใช้ของที่ Eva วัดได้จริง |
| <img src="img/ex/aiot-s10-08-real-sensor-leaves-the-board.webp" alt="จอ Eva Kit ค่าจริงจากโต๊ะนี้ออกไปหาคนอื่น" style="height:36px;filter:none"> | **2 ส่งค่าจริงของ Eva ขึ้น broker** แก้ `eva_field_node.py` ของคาบ 7 | ค่าบนจอ Eva ขยับตามลูกบิด ป้าย SIM บน Emulator หรือ LIVE บนบอร์ด |
| <img src="img/steps/s07/s07-p30-ret-plain.webp" alt="จอ reTerminal ป้าย LIVE วงโค้ง 50 เปอร์เซ็นต์" style="height:36px;filter:none"> | **3 ต่อจอรับค่า แล้วเปลี่ยนเป็นคำของหน้างาน** แก้ `reterminal_panel.py` (แบบจาก `tiny-tank`) | เพื่อนมองจอ 3 วินาทีแล้วตอบถูกว่าปกติไหม |
| <img src="img/guide/ide_first-project_shots_studio-s9.webp" alt="HMI Studio เขียนโค้ดแล้วรันจอใน Emulator" style="height:36px;filter:none"> | **4 ออกแบบจอใน HMI Studio** ใช้ไฟล์ของกิจกรรม 3 | จอจาก Studio รับค่า และแตะรับทราบได้ |
| <img src="img/steps/s08/s08-p02-eva-field.webp" alt="จอ Eva Kit ป้าย LIVE ส่งแล้ว 18 ครั้ง" style="height:36px;filter:none"> | **งานรวม สาธิตครบสาย 3 นาที ต่อหน้าทั้งห้อง** | ค่าขยับ ข้ามเกณฑ์แล้วเตือน ถอด Eva แล้วขึ้นขาด แตะรับทราบแล้ว Eva ได้รับ |
| <img src="img/ex/tiny-tank.webp" alt="จอถังน้ำ วงโค้งระดับน้ำ ปุ่ม และป้ายสถานะ" style="height:36px;filter:none"> | **สนามของฉัน ให้ Scene ตรวจงานของเรา** `first_fill` (`tiny-tank`) และ `auto_fill` (`hmi-farm-scene-mid` ดูใน Emulator เท่านั้น ไม่มีขา Eva) | ผล `auto_fill` ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 ผล `first_fill` โค้ชเฉลยบนจอ |

</div>

<div class="shot fit"><img src="img/steps/s08/s08-p03-four-jobs.webp" alt="จอ Eva ส่งค่าออกไป (ซ้าย) และจอ reTerminal ป้ายขาด (ขวา)" style="max-height:150px"></div>

---

## วันนี้ทำอะไร: Eva ส่งค่าถึงจอหน้างาน แล้วสาธิตทั้งห้อง (ต่อ)

<div class="timeline">
<div style="flex:10;background:#546e7a"><b>0:00</b>คลิปเพื่อน</div>
<div style="flex:15;background:#8e24aa"><b>0:10</b>กติกา ปูพื้น</div>
<div style="flex:20;background:#f9a825"><b>0:25</b>กิจกรรม 1</div>
<div style="flex:75;background:#1e88e5"><b>0:45</b>สปรินต์สร้าง กิจกรรม 2 → 3 → 4</div>
<div style="flex:52;background:#c62828"><b>2:00</b>รอบสาธิต งานรวม</div>
<div style="flex:8;background:#37474f"><b>2:52</b>สรุป</div>
</div>

<div class="doors">
<div><b>ชอบลงมือก่อน</b><br>เปิดคู่ไฟล์ของคาบ 7 แล้วแก้ทีละจุด</div>
<div><b>ชอบอ่านหลักก่อน</b><br>อ่านหน้า "ทวนก่อนสร้าง: เครื่องสถานะ" และ "ทวนก่อนสร้าง: แผนที่หกคาบ"</div>
<div><b>ชอบดูตัวอย่างก่อน</b><br>ดูหน้า "จอแย่ vs จอดี: 28 ชิ้นบนจอเดียว กับแท็บละเรื่อง"</div>
</div>


<div class="shot fit"><img src="img/steps/s08/s08-p04-tiny-tank.webp" alt="ตัวอย่างจอหน้างาน tiny-tank จาก Emulator (ภาพแทน)" style="max-height:300px"></div>

<div class="credit">ภาพจาก BENTO Emulator ขั้นที่ใช้ reTerminal ทำบนบอร์ดของเรา ใบงาน sessions/s08-boss-first-iot-app/README.md</div>

---

## ด่านของคาบ: โค้ชติ๊ก 3 ข้อ

<div class="think"><b>ด่าน 0 (ต้นคาบ)</b> เอา <code>eva_field_node.py</code> ลง <b>Eva Kit</b> และ <code>reterminal_panel.py</code> ลง <b>reTerminal</b> ตามหน้า "ด่าน 0" (1/9 ถึง 9/9) แล้วโชว์เพื่อน 1 คนว่าทั้งสองจอขึ้นป้าย SIM หรือ LIVE</div>

<div class="shot fit"><img src="img/steps/s08/s08-p05a-two-screens.webp" alt="จอ Eva (ซ้าย) และจอ reTerminal (ขวา) จาก Emulator ทั้งสองจอโต๊ะ eva-00 ป้าย LIVE ค่า 50" style="max-height:300px"></div>

---

## ด่านของคาบ: โค้ชติ๊ก 3 ข้อ (ต่อ)

<ul class="gate">
<li><span><b>ด่าน 1</b> กระดาษ 8 ช่อง ตารางคะแนน 3 ไอเดีย และประโยคเดียวที่ใช้ของที่ Eva วัดได้จริง (กิจกรรม 1)</span></li>
<li><span><b>ด่าน 2</b> จอจาก HMI Studio รับค่าได้ (SIM หรือ LIVE) แตะ <b>รับทราบ</b> แล้วบรรทัดล่างเปลี่ยน (กิจกรรม 3 และ 4)</span></li>
<li><span><b>ด่าน 3</b> สาธิต 3 นาทีต่อหน้าทั้งห้อง ชี้ 3 จุดในโค้ดที่แก้เอง และแก้สด 1 จุดภายใน 2 นาที (งานรวม)</span></li>
</ul>

<div class="coach"><b>ติดเกิน 5 นาที</b> (1) อ่านกล่อง "ถ้าไม่เห็นแบบนี้" ท้ายหน้า (2) ถามเพื่อนข้าง ๆ (3) ยกมือเรียกโค้ช<br><b>ผ่าน</b> ดูจากสิ่งที่โค้ชเห็นบนจอ คำว่า "เข้าใจแล้ว" ไม่นับ ท้ายคาบโค้ชเขียน "ไปต่อ 1 ข้อ" ลงแฟ้มหลักฐานของเรา ติดแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย</div>

<div class="cols"><div class="c45"><img src="img/steps/s08/s08-p05b-ack-line.webp" alt="จอ reTerminal หลังแตะรับทราบ ปุ่มรับทราบ อักษร A บรรทัดล่าง ส่งรับทราบ #1 ไปที่ eva-00 อักษร B" style="max-height:230px"></div><div>

<div class="dots">

**A** `acknowledge()` → แตะปุ่ม **รับทราบ** บนจอ reTerminal แล้วคำรับทราบวิ่งกลับไปถึง Eva (ด่าน 2 และ 3)

**B** `note.text("ส่งรับทราบ #%d ...")` → บรรทัดล่างของจอเปลี่ยนเป็น ส่งรับทราบ #1 ไปที่ eva-00 หลังแตะรับทราบ (ด่าน 2)

</div>

</div></div>

---

## ด่าน 0: เอาคู่ไฟล์คาบ 7 ลงสองบอร์ด (ต่อ 1/9 Eva เลือกบอร์ด คัดลอกไฟล์)

<div class="play" style="grid-template-columns:54% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st7-eva1.webp" alt="ปุ่ม Welcome เลข 1 การ์ด PSoC Edge Eval Kit เลข 2 ปุ่มปิด เลข 3 ชื่อไฟล์ eva_field_node.py เลข 4 ไอคอน Copy raw file เลข 5" style="max-height:500px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ใน <b>BENTO IDE</b> แถบบนสุด กด <b>Welcome</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กดการ์ด <b>PSoC Edge Eval Kit</b></span></li>
<li><span>ใน <b>BENTO IDE</b> มุมขวาบนของกล่อง กด <b>✕</b></span></li>
<li><span>ใน <b>Chrome</b> กดลิงก์ <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s07-modbus-link/examples/eva_field_node.py" target="_blank"><code>eva_field_node.py</code></a> ดูชื่อไฟล์บนหน้า</span></li>
<li><span>ใน <b>Chrome</b> ขวาบนของช่องโค้ด กดไอคอน <b>Copy raw file</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ไอคอนคัดลอกเปลี่ยนเป็นเครื่องหมายถูก</div>
</div>
</div>

---

## ด่าน 0: เอาคู่ไฟล์คาบ 7 ลงสองบอร์ด (ต่อ 2/9 Eva วางไฟล์)

<div class="play" style="grid-template-columns:54% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st7-eva2.webp" alt="โค้ดถูกเลือกทั้งไฟล์ เลข 6 บรรทัดแรกหลังวาง เลข 7 บรรทัด DESK เลข 8" style="max-height:500px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 5;font-size:.78em">
<li><span>ใน <b>BENTO IDE</b> คลิกในช่องโค้ด กด <b>Ctrl+A</b> (Mac ⌘A)</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Ctrl+V</b> (Mac ⌘V) วางไฟล์จากขั้น 5 หน้าก่อน</span></li>
<li><span>ใน <b>BENTO IDE</b> บรรทัด 37 <code>DESK = "00"</code> พิมพ์เลขโต๊ะ 2 หลัก</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> บรรทัด 1 ขึ้นต้น <code># eva_field_node.py</code></div>
</div>
</div>

---

## ด่าน 0: เอาคู่ไฟล์คาบ 7 ลงสองบอร์ด (ต่อ 3/9 Eva ต่อบอร์ดแล้วส่ง)

<div class="boardcheck" style="background:#fff3e0;border-left:6px solid #ef6c00;border-radius:8px;padding:.2em .6em;margin:.15em 0;font-size:.58em;line-height:1.35"><b>เช็คก่อนต่อบอร์ด:</b> ที่จอบอร์ด หน้า Home › การ์ด <b>BENTO Playground</b> ถ้ายังมีโปรแกรมเก่ารันอยู่ ให้ลบก่อน<br>· กดปุ่มถังขยะที่แถวบนของหน้า (ถ้าขึ้น <b>Tap again</b> ให้กดซ้ำ)<br>· ถ้าโปรแกรมเต็มจอ ให้แตะมุมซ้ายบนของจอ › <b>Delete</b> › <b>Tap again</b><br>บอร์ดจะเริ่มใหม่เอง ถ้าข้ามขั้นนี้ TERMINAL จะขึ้น <code>[MQTT] Connecting to …</code> เองทั้งที่ยังไม่ได้รันอะไร</div>

<div class="play" style="grid-template-columns:38% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st7-eva3.webp" alt="ปุ่ม Connect เลข 1 แถว KitProg3 เลข 2 ปุ่ม Connect ของกล่อง เลข 3 ปุ่ม Program to Device เลข 4 ปุ่ม Replace เลข 5 ปุ่ม OK เลข 6" style="max-height:540px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ใน <b>BENTO IDE</b> มุมขวาบน กด <b>Connect</b></span></li>
<li><span>ใน <b>Chrome</b> กล่องเลือกพอร์ต คลิกแถว <b>KitProg3</b></span></li>
<li><span>ใน <b>Chrome</b> กล่องเดียวกัน กด <b>Connect</b></span></li>
<li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>Program to Device</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าขึ้นกล่อง <b>Replace … on the board?</b> กด <b>Replace</b> (ไม่ขึ้นก็ข้าม)</span></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> กล่อง Upload Successful แล้วจอ Eva ขึ้นฟอร์ม <b>บัญชีโบรกเกอร์ห้องเรียน</b></div>
</div>
</div>

---

## ด่าน 0: เอาคู่ไฟล์คาบ 7 ลงสองบอร์ด (ต่อ 4/9 Eva ใส่บัญชีบนจอ)

<div class="play" style="grid-template-columns:54% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st7-eva4.webp" alt="ช่องชื่อผู้ใช้ เลข 1 แป้นพิมพ์ เลข 2 ช่องรหัสผ่าน เลข 3 แป้นพิมพ์ เลข 4 ปุ่มเชื่อมต่อ เลข 5 ป้าย LIVE เลข 6" style="max-height:500px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ที่จอ <b>Eva Kit</b> แตะช่อง <b>ชื่อผู้ใช้</b></span></li>
<li><span>ที่จอ <b>Eva Kit</b> แป้นพิมพ์บนจอ พิมพ์ชื่อผู้ใช้บนบัตร</span></li>
<li><span>ที่จอ <b>Eva Kit</b> แตะช่อง <b>รหัสผ่าน</b></span></li>
<li><span>ที่จอ <b>Eva Kit</b> พิมพ์รหัสผ่านบนบัตร</span></li>
<li><span>ที่จอ <b>Eva Kit</b> แตะ <b>เชื่อมต่อ</b></span></li>
<li><span>ที่จอ <b>Eva Kit</b> ดูป้ายขวาบน</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ป้าย <b>LIVE</b></div>
</div>
</div>

---

## ด่าน 0: เอาคู่ไฟล์คาบ 7 ลงสองบอร์ด (ต่อ 5/9 เปิด IDE อีกแท็บ เลือก reTerminal)

<div class="play" style="grid-template-columns:54% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st7-pickrt.webp" alt="ปุ่ม Welcome เลข 1 ช่องค้นหา เลข 2 การ์ด BENTO RPi เลข 3 ปุ่มปิด เลข 4" style="max-height:500px"></div>
</div>
<div>
<div class="tip" style="font-size:.66em;margin:0 0 .3em"><b>ก่อนขั้น 1</b> ใน <b>Chrome</b> กด <b>Ctrl+T</b> (Mac ⌘T) เปิดแท็บใหม่ พิมพ์ <code>ide.bentoedge.com</code> แล้วกด Enter (แท็บเดิมของ Eva เปิดทิ้งไว้)<img src="img/steps/s08/s08-tx-newtab.webp" alt="แท็บใหม่ A ช่องที่อยู่พิมพ์ ide.bentoedge.com B" style="display:block;width:100%;margin-top:.3em"></div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ใน <b>BENTO IDE</b> (แท็บใหม่) แถบบนสุด กด <b>Welcome</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search boards...</b> พิมพ์ <code>reTerminal</code></span></li>
<li><span>ใน <b>BENTO IDE</b> กดการ์ด <b>BENTO RPi (reTerminal)</b></span></li>
<li><span>ใน <b>BENTO IDE</b> มุมขวาบนของกล่อง กด <b>✕</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> แถบล่างของ IDE ขึ้น <b>BENTO RPi (reTerminal)</b></div>
</div>
</div>

---

## ด่าน 0: เอาคู่ไฟล์คาบ 7 ลงสองบอร์ด (ต่อ 6/9 วางไฟล์ reTerminal)

<div class="play" style="grid-template-columns:56% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st7-ret2.webp" alt="ชื่อไฟล์ เลข 1 ไอคอน Copy raw file เลข 2 ชื่อบอร์ด เลข 3 โค้ดถูกเลือก เลข 4 บรรทัดแรกหลังวาง เลข 5 บรรทัด DESK เลข 6" style="max-height:500px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ใน <b>Chrome</b> กดลิงก์ <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s07-modbus-link/examples/reterminal_panel.py" target="_blank"><code>reterminal_panel.py</code></a> ดูชื่อไฟล์บนหน้า</span></li>
<li><span>ใน <b>Chrome</b> ขวาบนของช่องโค้ด กดไอคอน <b>Copy raw file</b></span></li>
<li><span>ใน <b>BENTO IDE</b> แถบล่าง ตรวจชื่อบอร์ด <b>BENTO RPi (reTerminal)</b></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกในช่องโค้ด กด <b>Ctrl+A</b> (Mac ⌘A)</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Ctrl+V</b> (Mac ⌘V) วางไฟล์จากขั้น 2</span></li>
<li><span>ใน <b>BENTO IDE</b> บรรทัด 30 <code>DESK</code> พิมพ์เลขเดียวกับ Eva</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> บรรทัด 1 ขึ้นต้น <code># reterminal_panel.py</code></div>
</div>
</div>

---

## ด่าน 0: เอาคู่ไฟล์คาบ 7 ลงสองบอร์ด (ต่อ 7/9 ใส่บัญชีในไฟล์ แล้วส่ง)

<div class="play" style="grid-template-columns:50% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st7-ret3.webp" alt="บรรทัด CLASS_USER เลข 1 บรรทัด CLASS_PASSWORD เลข 2 ปุ่ม Program to Device เลข 3 ปุ่ม OK เลข 4" style="max-height:540px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ใน <b>BENTO IDE</b> บรรทัด 40 <code>CLASS_USER</code> พิมพ์ชื่อผู้ใช้บนบัตร</span></li>
<li><span>ใน <b>BENTO IDE</b> บรรทัด 41 <code>CLASS_PASSWORD</code> พิมพ์รหัสผ่านบนบัตร</span></li>
<li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>Program to Device</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b> (ขอ PIN: ทำหน้า 8/9 ก่อน)</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอ reTerminal ป้าย <b>LIVE</b> เมื่อ Eva ส่งอยู่ (จับคู่แล้ว จบด่าน 0)</div>
<div class="tip" style="font-size:.68em">reTerminal พิมพ์ตัวเลขบนจอไม่ได้ จึงใส่บัญชีในไฟล์ <b>ห้ามแชร์ไฟล์</b> เลิกคลาสให้ลบออก</div></div>
</div>

---

## ด่าน 0: เอาคู่ไฟล์คาบ 7 ลงสองบอร์ด (ต่อ 8/9 จับคู่ครั้งแรก: หา PIN)

<div class="play" style="grid-template-columns:54% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st6-pair1.webp" alt="แถว Wi-Fi บนจอ reTerminal เลข 1 ปุ่ม Settings เลข 2 เมนู BENTO IDE เลข 3 เลข PIN บนการ์ดขอ PIN เลข 4" style="max-height:500px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ที่จอ <b>reTerminal</b> หน้าแรก ดูแถว <b>Wi-Fi</b> ต้องวงเดียวกับโน้ตบุ๊ก</span></li>
<li><span>ที่จอ <b>reTerminal</b> หน้าแรก แตะ <b>Settings</b></span></li>
<li><span>ที่จอ <b>reTerminal</b> แถบซ้าย แตะ <b>BENTO IDE</b></span></li>
<li><span>ใน <b>BENTO IDE</b> อ่านเลข PIN บนการ์ด <b>Program your BENTO RPi</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ช่อง <b>PIN from BENTO IDE</b> บนจอ reTerminal</div>
</div>
</div>

---

## ด่าน 0: เอาคู่ไฟล์คาบ 7 ลงสองบอร์ด (ต่อ 9/9 จับคู่: พิมพ์ PIN)

<div class="play" style="grid-template-columns:34% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st6-pair2.webp" alt="ช่อง PIN from BENTO IDE เลข 1 หน้าต่าง BENTO PIN เลข 2 ปุ่ม OK เลข 3 ปุ่ม Yes เลข 4" style="max-height:186px"></div>
<div class="shot"><img src="img/steps/s08/s08-st-pd-5.webp" alt="ปุ่ม Program to Device เลข 5" style="max-height:186px"></div>
<div class="shot"><img src="img/steps/s08/s08-st-upok-6.webp" alt="กล่อง Upload Successful ปุ่ม OK เลข 6" style="max-height:186px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ที่จอ <b>reTerminal</b> พิมพ์ PIN ที่ IDE โชว์ ลงช่อง <b>PIN from BENTO IDE</b></span></li>
<li><span>ที่จอ <b>reTerminal</b> หน้าต่าง <b>Enter your BENTO PIN</b> พิมพ์ BENTO PIN ที่โค้ชบอก</span></li>
<li><span>ที่จอ <b>reTerminal</b> แตะ <b>OK</b></span></li>
<li><span>ใน <b>BENTO IDE</b> การ์ด <b>Is this your board?</b> กด <b>Yes</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> อีกครั้ง</span></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอ reTerminal ป้าย <b>LIVE</b> เมื่อ Eva ส่งอยู่</div>
</div>
</div>

---

## คำศัพท์ 5 คำของวันนี้

<div class="vocab">
<div class="tile"><img src="img/steps/s08/s08-p02-eva-field.webp" alt="จอ Eva Kit ป้าย LIVE ส่งแล้ว 18 ครั้ง"><b class="t">ครบสาย</b>ค่าเดินจากเซนเซอร์ ผ่าน Eva และ broker ไปถึงจอหน้างาน แล้วคำรับทราบเดินกลับมาถึง Eva</div>
<div class="tile"><img src="img/steps/s08/s08-ret-stale-plain.webp" alt="จอ reTerminal ป้ายขาด ข้อความข้อมูลขาด ไปดูที่หน้างาน"><b class="t">ข้อมูลขาด (STALE_MS)</b>ไม่มีค่าใหม่นานเกิน <code>STALE_MS</code> จอต้องบอกว่าขาด ไม่ค้างค่าเก่าไว้</div>
<div class="tile"><img src="img/steps/s07/s07-p30-ret-plain.webp" alt="จอ reTerminal ค่าจาก eva-00 ป้าย LIVE มีปุ่มรับทราบ"><b class="t">รับทราบ (ack)</b>คนหน้างานแตะปุ่ม แล้วข้อความวิ่งกลับไปบอกอุปกรณ์ว่ามีคนเห็นแล้ว</div>
<div class="tile"><svg viewBox="0 0 200 110" role="img" aria-label="แถบนับ widget ใช้ไป 9 จากงบของฉัน 12 งบของคอร์ส 32"><rect x="10" y="44" width="180" height="22" rx="6" fill="#eceff1" stroke="#90a4ae" stroke-width="2"/><rect x="10" y="44" width="135" height="22" rx="6" fill="#90a4ae"/><text x="100" y="30" font-size="15" text-anchor="middle" fill="#37474f">ใช้ไป 9 จากงบของฉัน 12</text><text x="100" y="92" font-size="13" text-anchor="middle" fill="#546e7a">งบของคอร์ส 32</text></svg><b class="t">งบ widget</b>จำนวนชิ้นบนจอเดียวที่เราตั้งเองก่อนวาด ต้องไม่เกินงบของคอร์ส 32 เกินงบให้แยกเป็นแท็บหรือหน้าใหม่</div>
<div class="tile"><svg viewBox="0 0 200 110" role="img" aria-label="Python ฝากคำสั่ง งานวาดจอตัวเดียวเป็นคนวาด"><rect x="6" y="30" width="62" height="44" rx="6" fill="#e3f2fd" stroke="#1e88e5" stroke-width="2"/><text x="37" y="57" font-size="13" text-anchor="middle" fill="#1565c0">Python</text><path d="M70 52 H120" stroke="#90a4ae" stroke-width="3"/><path d="M116 46 l8 6 l-8 6z" fill="#90a4ae"/><text x="96" y="42" font-size="11" text-anchor="middle" fill="#546e7a">คำสั่ง</text><rect x="126" y="30" width="68" height="44" rx="6" fill="#ede7f6" stroke="#5e35b1" stroke-width="2"/><text x="160" y="50" font-size="12" text-anchor="middle" fill="#4527a0">GFX</text><text x="160" y="66" font-size="11" text-anchor="middle" fill="#4527a0">วาดคนเดียว</text></svg><b class="t">งานวาดจอ (GFX)</b>บน Eva มีงานเดียวที่วาดจอ ชื่อ GFX โค้ดของเราแค่ส่งคำสั่งไปให้ ลูปต้องเรียก <code>ui.poll()</code> ทุกรอบ ถ้าลูปค้างรอ broker จอก็ค้างด้วย</div>
</div>

<div class="credit">ภาพจาก BENTO Emulator</div>

---

## IoT App ตัวแรก: ครบสาย 4 ขั้นที่โค้ชจะดู

<div class="think" style="margin:0 0 .2em"><b>สายโซ่ของวันนี้</b> ลูกบิดหรือแผ่นสัมผัส → Eva Kit → broker → จอ reTerminal แล้วคำรับทราบกลับมาที่ Eva (คาบ 9 ต่อเข้า BENTO Scene)</div>

<div class="fig">
<svg viewBox="0 0 1100 400" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:190px" role="img" aria-label="สาธิตสี่ขั้น ค่าขยับตาม Eva ข้ามเกณฑ์แล้วเตือน ถอด Eva แล้วขึ้นข้อมูลขาด แตะรับทราบแล้ว Eva ได้รับ">
<g fill="none" stroke-width="4"><path d="M222 110 H448" stroke="#ffb74d" stroke-dasharray="9 7"/><path d="M652 110 H858" stroke="#ffb74d" stroke-dasharray="9 7"/><path d="M858 160 C 700 230 400 230 222 160" stroke="#ef6c00" stroke-width="2.5" stroke-dasharray="4 5"/></g>
<rect x="20" y="50" width="200" height="130" rx="16" fill="#e3f2fd" stroke="#1e88e5" stroke-width="4"/>
<text x="120" y="92" font-size="22" font-weight="700" fill="#1565c0" text-anchor="middle">Eva Kit</text>
<text x="120" y="120" font-size="14" font-family="monospace" fill="#37474f" text-anchor="middle">bento-esi-eva-07</text>
<g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.5;0.501;0.75;0.751;1"/><path d="M50 60 l140 110 M190 60 l-140 110" stroke="#c62828" stroke-width="8"/></g>
<g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.9;0.901;1"/><rect x="34" y="136" width="172" height="34" rx="8" fill="#2e7d32"/><text x="120" y="159" font-size="15" font-weight="700" fill="#fff" text-anchor="middle">รับทราบแล้ว #1</text></g>
<rect x="450" y="60" width="200" height="100" rx="16" fill="#ede7f6" stroke="#5e35b1" stroke-width="4"/>
<text x="550" y="104" font-size="16" font-weight="700" fill="#4527a0" text-anchor="middle">broker.bentoedge.com</text>
<text x="550" y="130" font-size="15" fill="#37474f" text-anchor="middle">:8886 TLS</text>
<rect x="860" y="30" width="220" height="190" rx="16" fill="#1b232c" stroke="#00897b" stroke-width="4"/>
<text x="880" y="60" font-size="15" fill="#90a4ae">ระดับน้ำบ่อ 2</text>
<g><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="1;1;0;0;1;1" keyTimes="0;0.25;0.251;0.75;0.751;1"/><text x="880" y="122" font-size="48" font-weight="700" fill="#fff">62 %</text><text x="880" y="160" font-size="19" font-weight="700" fill="#b0bec5">ปกติ</text><rect x="1000" y="40" width="66" height="28" rx="6" fill="#3ddc84"/><text x="1033" y="60" font-size="15" font-weight="700" fill="#1b232c" text-anchor="middle">LIVE</text></g>
<g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.25;0.251;0.5;0.501;1"/><text x="880" y="122" font-size="48" font-weight="700" fill="#fff">88 %</text><text x="880" y="160" font-size="19" font-weight="700" fill="#ffb020">สูงเกิน ไปเปิดวาล์ว</text><rect x="1000" y="40" width="66" height="28" rx="6" fill="#3ddc84"/><text x="1033" y="60" font-size="15" font-weight="700" fill="#1b232c" text-anchor="middle">LIVE</text></g>
<g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.5;0.501;0.75;0.751;1"/><text x="880" y="122" font-size="48" font-weight="700" fill="#607d8b">-- %</text><text x="880" y="160" font-size="17" font-weight="700" fill="#ffb020">ข้อมูลขาด ไปดูที่หน้างาน</text><rect x="1000" y="40" width="66" height="28" rx="6" fill="#e53935"/><text x="1033" y="60" font-size="15" font-weight="700" fill="#fff" text-anchor="middle">ขาด</text></g>
<rect x="880" y="176" width="180" height="34" rx="8" fill="#1e88e5"/><text x="970" y="199" font-size="16" font-weight="700" fill="#fff" text-anchor="middle">รับทราบ</text>
<g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.78;0.781;0.82;0.821;1"/><circle cx="970" cy="193" r="22" fill="none" stroke="#ffd54f" stroke-width="6"/></g>
<g opacity="1"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="1;1;0;0;1;1" keyTimes="0;0.5;0.501;0.75;0.751;1"/>
<g><animateMotion dur="2s" repeatCount="indefinite" path="M222 110 H448"/><circle r="8" fill="#ef6c00"/></g>
<g><animateMotion dur="2s" repeatCount="indefinite" path="M652 110 H858"/><circle r="8" fill="#ef6c00"/></g>
</g>
<g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.82;0.821;0.9;0.901;1"/><animateMotion dur="16s" repeatCount="indefinite" path="M858 160 C 700 230 400 230 222 160" keyPoints="0;0;1;1" keyTimes="0;0.82;0.9;1" calcMode="linear"/><rect x="-30" y="-13" width="60" height="26" rx="5" fill="#ef6c00"/><text y="5" font-size="12" font-weight="700" fill="#fff" text-anchor="middle">ack 1</text></g>
<g font-size="17">
<rect x="20" y="262" width="250" height="120" rx="12" fill="#f4f8fc" stroke="#cfd8dc" stroke-width="2"/><g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;1;1;0;0" keyTimes="0;0.001;0.25;0.251;1"/><rect x="20" y="262" width="250" height="120" rx="12" fill="#e3f2fd" stroke="#1e88e5" stroke-width="4"/></g>
<text x="40" y="300" font-weight="700" fill="#1565c0">① ค่าขยับตาม Eva</text><text x="40" y="330" font-size="15" fill="#37474f">หมุนลูกบิดแล้วจอเปลี่ยน</text><text x="40" y="356" font-size="15" fill="#37474f">ป้าย LIVE</text>
<rect x="290" y="262" width="250" height="120" rx="12" fill="#f4f8fc" stroke="#cfd8dc" stroke-width="2"/><g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.25;0.251;0.5;0.501;1"/><rect x="290" y="262" width="250" height="120" rx="12" fill="#fff8e1" stroke="#f9a825" stroke-width="4"/></g>
<text x="310" y="300" font-weight="700" fill="#e65100">② ข้ามเกณฑ์ เตือน</text><text x="310" y="330" font-size="15" fill="#37474f">คำบอกต้องทำอะไร</text><text x="310" y="356" font-size="15" fill="#37474f">ใช้คำของหน้างาน</text>
<rect x="560" y="262" width="250" height="120" rx="12" fill="#f4f8fc" stroke="#cfd8dc" stroke-width="2"/><g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.5;0.501;0.75;0.751;1"/><rect x="560" y="262" width="250" height="120" rx="12" fill="#ffebee" stroke="#c62828" stroke-width="4"/></g>
<text x="580" y="300" font-weight="700" fill="#c62828">③ ถอด Eva = ขาด</text><text x="580" y="330" font-size="15" fill="#37474f">ไม่ค้างค่าเก่า</text><text x="580" y="356" font-size="15" fill="#37474f">ภายใน STALE_MS</text>
<rect x="830" y="262" width="250" height="120" rx="12" fill="#f4f8fc" stroke="#cfd8dc" stroke-width="2"/><g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.75;0.751;1"/><rect x="830" y="262" width="250" height="120" rx="12" fill="#e8f5e9" stroke="#2e7d32" stroke-width="4"/></g>
<text x="850" y="300" font-weight="700" fill="#2e7d32">④ รับทราบกลับ</text><text x="850" y="330" font-size="15" fill="#37474f">แตะจอหรือ F1</text><text x="850" y="356" font-size="15" fill="#37474f">Eva ขึ้น #n ไฟติด</text>
</g>
</svg>
</div>


<div class="shot fit"><img src="img/steps/s08/s08-p07-field-and-panel.webp" alt="จอ Eva (ซ้าย) และจอ reTerminal (ขวา) จาก Emulator โต๊ะ eva-00 ป้าย LIVE ค่า 50 ทั้งคู่" style="max-height:110px"></div>

<p style="font-size:.84em">โค้ชดูสี่ขั้นตามลำดับ หมุนลูกบิดแล้วค่าขยับ ข้ามเกณฑ์แล้วเตือน ถอด Eva แล้วขึ้นข้อมูลขาด และแตะรับทราบแล้ว Eva ได้รับ</p>

<div class="hasb"><b>ถ้า reTerminal ไม่พร้อม</b> โค้ชสาธิตสี่ขั้นนี้ให้ดู ภาพสำรองอยู่หน้ากิจกรรม 3 และเราดูจอเดียวกันบน Emulator (ป้าย SIM ค่าจำลองเดินเอง)</div>

<div class="credit">ทุกขั้นมาจากคู่ไฟล์คาบ 7 เกณฑ์ข้อ 1 "ทำงานครบสาย" ได้เต็มเมื่อครบทั้ง 4</div>

---

<!-- _class: sec -->

<div class="when">0:10 – 0:25 กติกา และปูพื้นก่อนลงมือ</div>

# ปูพื้นก่อนลงมือ: สามภาพที่ใช้ทั้งคาบ

<div class="anim-in">
<table class="prep" style="width:100%;table-layout:fixed;border-collapse:collapse;font-size:.74em;line-height:1.3;color:#fff">
<thead><tr><th style="width:17%">ภาพ</th><th style="width:27%">โค้ชทำ (1 นาที)</th><th style="width:31%">ผู้เรียนลอง (3 นาที)</th><th style="width:25%">ได้อะไร</th></tr></thead>
<tbody>
<tr><td><b>1 ทวนก่อนสร้าง: เครื่องสถานะ</b></td><td>ชี้ป้าย SIM → LIVE → ขาด ของจอ reTerminal คาบ 7 ถามห้องว่า "ป้ายบนจอเราเป็นได้กี่สถานะพร้อมกัน"</td><td>เปิด <code>reterminal_panel.py</code> ของคาบ 7 หา <code>STALE_MS</code> กับ <code>judge()</code> แล้วทายว่าถ้าเช็กระดับก่อนเช็กว่าข้อมูลขาด ตอน Eva เงียบจอจะขึ้นอะไร</td><td>เขียนเงื่อนไขเตือนให้ถูกลำดับ เข้มสุดก่อน</td></tr>
<tr><td><b>2 จอแย่ vs จอดี</b></td><td>เปิดสองจอคู่กัน ถามห้องว่า "ใน 3 วินาที เห็นอะไรก่อน"</td><td>ส่ง <code>dash-ctrl-full</code> ลง Eva Kit ตามหน้า "ลองจอรวม" มอง 3 วินาที หันหนี แล้วตอบว่าลูกบิดอยู่ที่เท่าไร</td><td>รู้ว่าจอรวมทุกชิ้นอ่านยาก ก่อนวาดจอเอง</td></tr>
<tr><td><b>3 LVGL ขั้น 7 งบ widget</b></td><td>นับชิ้นบนจอของคาบ 7 เทียบกับ 28 ชิ้นของ <code>dash-ctrl-full</code></td><td>เขียนงบจอของเราลงใบงาน: จอเดียวกี่ชิ้น ชิ้นไหนตัดได้</td><td>วางจอใน HMI Studio ได้โดยไม่ล้นงบ</td></tr>
</tbody></table>
<p style="font-size:.8em;margin-top:.5em">รวมราว 12 นาที วิดีโอ Crazy 8s และ State Machines ดูเป็นการบ้าน</p>
</div>

<!-- nopic-ok: หน้าเปิดส่วน -->

---

## ทวนก่อนสร้าง: เครื่องสถานะ

<div class="cols">
<div class="c55">
<div class="fig">
<svg viewBox="0 0 1100 380" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:250px" role="img" aria-label="ป้ายของจอหน้างานเป็นเครื่องสถานะ SIM ไป LIVE เมื่อได้ค่าแรก LIVE ไปขาดเมื่อค่าไม่มาเกิน STALE_MS ขาดกลับ LIVE เมื่อค่าใหม่มา">
<g fill="none" stroke="#90a4ae" stroke-width="4"><path d="M262 130 H432"/><path d="M652 120 H822"/><path d="M822 170 C 760 250 690 250 640 180"/></g>
<g fill="#90a4ae"><path d="M424 120 l16 10 l-16 10z"/><path d="M814 110 l16 10 l-16 10z"/><path d="M650 194 l-12 -16 l18 2z"/></g>
<g font-size="16" font-weight="700" fill="#37474f" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="5"><text x="347" y="112">ได้ค่าแรก</text><text x="744" y="96">ไม่มีค่าใหม่เกิน STALE_MS</text><text x="730" y="262">ค่าใหม่มา</text></g>
<g text-anchor="middle">
<circle cx="180" cy="130" r="80" fill="#fff8e1" stroke="#ffb020" stroke-width="5"/><text x="180" y="138" font-size="32" font-weight="700" fill="#b26a00">SIM</text><text x="180" y="166" font-size="14" fill="#37474f">ยังไม่มีค่าจริง</text>
<circle cx="545" cy="130" r="80" fill="#e8f5e9" stroke="#2e7d32" stroke-width="5"/><text x="545" y="138" font-size="32" font-weight="700" fill="#2e7d32">LIVE</text><text x="545" y="166" font-size="14" fill="#37474f">ค่าสด</text>
<circle cx="910" cy="130" r="80" fill="#ffebee" stroke="#c62828" stroke-width="5"/><text x="910" y="138" font-size="32" font-weight="700" fill="#c62828">ขาด</text><text x="910" y="166" font-size="14" fill="#37474f">-- % / ไปดูหน้างาน</text>
</g>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="1;1;0;0" keyTimes="0;0.24;0.25;1"/><circle cx="180" cy="130" r="94" fill="none" stroke="#ffb020" stroke-width="6" stroke-dasharray="10 8"/></g>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1;0;0;1;1" keyTimes="0;0.3;0.31;0.54;0.55;0.84;0.85;1"/><circle cx="545" cy="130" r="94" fill="none" stroke="#2e7d32" stroke-width="6" stroke-dasharray="10 8"/></g>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.6;0.61;0.79;0.8;1"/><circle cx="910" cy="130" r="94" fill="none" stroke="#c62828" stroke-width="6" stroke-dasharray="10 8"/></g>
<g opacity="0"><animateMotion dur="9s" repeatCount="indefinite" path="M262 130 H432" keyPoints="0;0;1;1" keyTimes="0;0.25;0.3;1" calcMode="linear"/><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.249;0.25;0.3;0.301;1"/><circle r="10" fill="#124e78"/></g>
<g opacity="0"><animateMotion dur="9s" repeatCount="indefinite" path="M652 120 H822" keyPoints="0;0;1;1" keyTimes="0;0.55;0.6;1" calcMode="linear"/><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.549;0.55;0.6;0.601;1"/><circle r="10" fill="#124e78"/></g>
<g opacity="0"><animateMotion dur="9s" repeatCount="indefinite" path="M822 170 C 760 250 690 250 640 180" keyPoints="0;0;1;1" keyTimes="0;0.8;0.85;1" calcMode="linear"/><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.799;0.8;0.85;0.851;1"/><circle r="10" fill="#124e78"/></g>
<g font-size="16" fill="#37474f">
<text x="20" y="310" font-weight="700">ที่อื่นก็ใช้หลักเดียวกัน</text>
<rect x="230" y="288" width="250" height="34" rx="17" fill="#eceff1"/><text x="355" y="311" text-anchor="middle">ไฟจราจร เขียว → เหลือง → แดง</text>
<rect x="495" y="288" width="270" height="34" rx="17" fill="#eceff1"/><text x="630" y="311" text-anchor="middle">เกม เริ่ม → เล่น → GAME OVER</text>
<rect x="780" y="288" width="300" height="34" rx="17" fill="#eceff1"/><text x="930" y="311" text-anchor="middle">โซนรถยก NORMAL → … → LOCKOUT</text>
<text x="20" y="360">เขียนเกณฑ์ไว้ที่เดียว ไล่จากเข้มที่สุดลงมา แล้วสั่งจอเฉพาะตอนสถานะเปลี่ยน</text>
</g>
</svg>
</div>
<p style="font-size:.72em">ป้ายมีได้ทีละสถานะเดียว SIM เปลี่ยนเป็น LIVE เมื่อได้ค่าแรก และเปลี่ยนเป็น ขาด เมื่อไม่มีค่าใหม่นานเกิน <code>STALE_MS</code> คาบ 3 เขียน <code>level_of()</code> ไล่จากเข้มที่สุดลงมา คาบ 7 ใช้หลักเดียวกันกับป้ายของจอ</p>
</div>
</div>


<div class="shot fit"><img src="img/steps/s08/s08-p09-live-and-stale.webp" alt="จอ reTerminal เครื่องเดียวกัน ป้าย LIVE ค่า 50 (ซ้าย) และป้ายขาดหลังค่าหยุดมา (ขวา)" style="max-height:200px"></div>

<div class="no" style="font-size:.74em">Eva Kit <b>ไม่มีเซนเซอร์อุณหภูมิที่ Python อ่านได้</b> ไอเดียที่ต้องใช้อุณหภูมิ ก๊าซ หรือน้ำ ใช้ลูกบิดแทน แล้วจดเซนเซอร์จริงไว้ใน "ไว้ทีหลัง"</div>

<div class="credit">ป้าย SIM / LIVE / ขาด ของ <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s07-modbus-link/examples/reterminal_panel.py" target="_blank">reterminal_panel.py</a></div>

---

## ทวนก่อนสร้าง: แผนที่หกคาบ

<div style="font-size:.84em">

| คาบ | วันนี้ใช้ตรงไหน |
|---|---|
| **2** ลูปเดียวหลายงาน `ticks_ms()` | Eva วัดถี่ ส่งห่าง ฟังคำสั่ง |
| **3** วัด `sensors.snapshot()` คีย์ `s["pot"]["percent"]` `["capsense"]["btn0"]` `["btn1"]` `["slider"]` `["bmi270"]["ax"]` `["ay"]` `["az"]` | กิจกรรม 2 แก้ `read_field()` |
| **4** Edge AI ส่งชื่อคลาสกับ % จอต้องกล้าบอก "ไม่แน่ใจ" | เพิ่มเติม A |
| **5** ส่งขึ้น broker | กิจกรรม 2 |
| **6** HUD 4 อย่าง: ป้ายสถานะที่เดิม เลขใหญ่พร้อมหน่วย คำบอกว่าต้องทำอะไร ค่าล่าสุดเมื่อกี่วินาที กับปุ่มรับทราบ | กิจกรรม 3 และ 4 |
| **7** ค่าไม่สด จอต้องบอก | กิจกรรม 3 ตั้ง `STALE_MS` |

</div>

<div class="cols"><div class="c45"><img src="img/steps/s08/s08-p10-snapshot-keys.webp" alt="ค่าจาก snapshot ขึ้นบนจอ Eva (Emulator) อักษร A ถึง D" style="max-height:230px"></div><div>

<div class="dots">

**A** `sensors.snapshot()` → อ่านค่าทุกเซนเซอร์ครั้งเดียว ได้ค่าชุดเดียวกันมาแสดงทุกช่องบนจอ

**B** `s["pot"]["percent"]` → ลูกบิดเป็นเปอร์เซ็นต์ ขึ้นช่อง pot บนจอ (ภาพ: pot 50 %)

**C** `["capsense"]["btn0"]` `["slider"]` → ช่อง CapSense แสดงปุ่มกับแถบเลื่อน

**D** `["bmi270"]["ax"]` → ช่อง IMU แสดงค่า ax ay az

</div>

</div></div>

---

## จอแย่ vs จอดี: 28 ชิ้นบนจอเดียว กับแท็บละเรื่อง

<div class="duo">
<figure><img src="img/steps/s08/s08-pvg-poor.webp" alt="จอ dash-ctrl-full ทุก widget บนจอเดียว กรอบ ① ครอบทั้งจอ" style="height:220px"><figcaption><b>ก่อน</b> <code>dash-ctrl-full</code> การ์ด 4 ใบ (ไฟ ปุ่ม แผ่นสัมผัส ลูกบิด) รวม 28 ชิ้นบนจอเดียว กรอบ ① ในภาพครอบทั้งจอ ตาต้องกวาดทั้งจอก่อนจะเจอค่าที่อยากรู้</figcaption></figure>
<figure><img src="img/steps/s08/s08-pvg-good.webp" alt="จอ aiot-lvgl-sec3-eva-ex08-real-dashboard 3 แท็บ ADC Accel Gyro กรอบ ① ครอบทั้งจอ" style="height:220px"><figcaption><b>หลัง</b> <code>aiot-lvgl-sec3-eva-ex08-real-dashboard</code> 3 แท็บ ADC Accel Gyro แท็บละเรื่อง กรอบ ① ในภาพครอบทั้งจอ แถบแท็บอยู่ด้านบน แท็บ ADC มีแค่หัวข้อ แถบ และตัวเลข</figcaption></figure>
</div>

<div style="font-size:.72em;line-height:1.35;margin:.3em 0">
<p><b>สีเทา = ปกติ</b> สีมีไว้บอกสิ่งที่ผิดปกติเท่านั้น จอที่ทุกชิ้นมีสีของตัวเอง สีเตือนจะจมหายไปกับสีอื่น</p>
<p><b>ระดับของจอ</b> Scene ทั้งหน้างาน = L1 จอหลักของ Eva = L2 หน้าค่าเซนเซอร์หนึ่งตัว = L3 serial ใน TERMINAL = L4 จอที่รวมทุกชิ้นเหมาะกับช่างที่ L3 ไม่ใช่จอที่คนหน้างานมองทั้งวัน</p>
</div>

<div class="think"><b>อันไหนที่โรงงาน/SME ยอมจ่าย เพราะอะไร</b><br>ลองคิดต่อ (ข้อสันนิษฐาน ไม่ใช่ข้อเท็จจริง): จอที่คนหน้างานมองแวบเดียวแล้วรู้ว่าต้องทำอะไร โดยไม่ต้องอบรม เห็นด้วยไหม เพราะอะไร</div>

<div class="credit">ภาพจาก BENTO Emulator</div>

---

## ลองจอรวม: ส่ง dash-ctrl-full ลง Eva Kit (1/3)

<div class="play" style="grid-template-columns:54% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st-pickeva.webp" alt="ปุ่ม Welcome เลข 1 การ์ด PSoC Edge Eval Kit เลข 2 ปุ่มปิด เลข 3" style="max-height:500px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ใน <b>BENTO IDE</b> แถบบนสุด กด <b>Welcome</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กดการ์ด <b>PSoC Edge Eval Kit</b></span></li>
<li><span>ใน <b>BENTO IDE</b> มุมขวาบนของกล่อง กด <b>✕</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> แถบล่างของ IDE ขึ้นชื่อ <b>PSoC Edge Eval Kit</b></div>
</div>
</div>

---

## ลองจอรวม: ส่ง dash-ctrl-full ลง Eva Kit (2/3)

<div class="play" style="grid-template-columns:60% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st-pop-dash.webp" alt="การ์ดตัวอย่าง dash-ctrl-full ที่ขึ้นหลังกดลิงก์ เลข 1 ปุ่ม Open in Python เลข 2" style="max-height:500px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ใน <b>Chrome</b> กดลิงก์ <a href="https://ide.bentoedge.com/?example=dash-ctrl-full" target="_blank"><code>dash-ctrl-full</code></a></span></li>
<li><span>ใน <b>BENTO IDE</b> ด้านล่างของการ์ดตัวอย่าง กด <b>Open in Python</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ตัวแก้ไขมีโค้ดของ <code>dash-ctrl-full</code></div>
</div>
</div>

---

## ลองจอรวม: ส่ง dash-ctrl-full ลง Eva Kit (3/3)

<div class="boardcheck" style="background:#fff3e0;border-left:6px solid #ef6c00;border-radius:8px;padding:.2em .6em;margin:.15em 0;font-size:.58em;line-height:1.35"><b>เช็คก่อนต่อบอร์ด:</b> ที่จอบอร์ด หน้า Home › การ์ด <b>BENTO Playground</b> ถ้ายังมีโปรแกรมเก่ารันอยู่ ให้ลบก่อน<br>· กดปุ่มถังขยะที่แถวบนของหน้า (ถ้าขึ้น <b>Tap again</b> ให้กดซ้ำ)<br>· ถ้าโปรแกรมเต็มจอ ให้แตะมุมซ้ายบนของจอ › <b>Delete</b> › <b>Tap again</b><br>บอร์ดจะเริ่มใหม่เอง ถ้าข้ามขั้นนี้ TERMINAL จะขึ้น <code>[MQTT] Connecting to …</code> เองทั้งที่ยังไม่ได้รันอะไร</div>

<div class="play" style="grid-template-columns:38% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st7-eva3.webp" alt="ปุ่ม Connect เลข 1 แถว KitProg3 เลข 2 ปุ่ม Connect ของกล่อง เลข 3 ปุ่ม Program to Device เลข 4 ปุ่ม Replace เลข 5 ปุ่ม OK เลข 6" style="max-height:540px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ใน <b>BENTO IDE</b> มุมขวาบน กด <b>Connect</b></span></li>
<li><span>ใน <b>Chrome</b> กล่องเลือกพอร์ต คลิกแถว <b>KitProg3</b></span></li>
<li><span>ใน <b>Chrome</b> กล่องเดียวกัน กด <b>Connect</b></span></li>
<li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>Program to Device</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าขึ้นกล่อง <b>Replace … on the board?</b> กด <b>Replace</b> (ไม่ขึ้นก็ข้าม)</span></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอ Eva ขึ้นการ์ด 4 ใบ มอง 3 วินาที หันหนี แล้วตอบว่าลูกบิดอยู่ที่เท่าไร</div>
</div>
</div>

---

## LVGL ขั้น 7: จอเดียวในงบ widget ที่ตั้งเอง

<div class="cols">
<div class="c55">
<div class="fig">
<svg viewBox="0 0 640 250" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:250px" role="img" aria-label="เส้นนับ widget จาก 0 ถึง 64 จอของเรา 9 ชิ้น dash-ctrl-full 28 ชิ้น งบของคอร์ส 32 เพดานเฟิร์มแวร์ของ Eva 64">
<rect x="40" y="110" width="97" height="30" rx="4" fill="#e8f5e9" stroke="#2e7d32" stroke-width="2"/>
<path d="M40 125 H600" stroke="#90a4ae" stroke-width="4"/>
<g font-size="15" text-anchor="middle">
<text x="88" y="168" fill="#2e7d32" font-weight="700">งบของฉัน</text>
<path d="M113 100 V150" stroke="#2e7d32" stroke-width="4"/><text x="113" y="90" fill="#2e7d32" font-weight="700">9</text><text x="113" y="68" fill="#37474f">จอของเรา</text>
<path d="M267 100 V150" stroke="#ef6c00" stroke-width="4"/><text x="267" y="90" fill="#ef6c00" font-weight="700">28</text><text x="267" y="68" fill="#37474f">dash-ctrl-full</text>
<path d="M300 100 V150" stroke="#1e88e5" stroke-width="4" stroke-dasharray="6 4"/><text x="300" y="180" fill="#1e88e5" font-weight="700">32</text><text x="300" y="200" fill="#37474f">งบของคอร์ส</text>
<path d="M560 100 V150" stroke="#c62828" stroke-width="5"/><text x="560" y="90" fill="#c62828" font-weight="700">64</text><text x="560" y="68" fill="#37474f">เพดานเฟิร์มแวร์</text><text x="560" y="180" fill="#c62828">เกินแล้ว RuntimeError</text>
</g>
<g><animate attributeName="opacity" dur="2.4s" repeatCount="indefinite" values="1;.35;1"/><rect x="36" y="106" width="105" height="38" rx="6" fill="none" stroke="#2e7d32" stroke-width="3"/></g>
<text x="40" y="240" font-size="14" fill="#546e7a">ตัวเลข 32 และ 64 มาจากตัวอย่าง aiot-s04-06-layout-budget บน Eva Kit</text>
</svg>
</div>
<ol style="font-size:.74em">
<li><b>ตั้งงบก่อนวาด</b> เขียนลงใบงานว่าจอเดียวกี่ชิ้น ไม่เกินงบของคอร์ส 32 จอของเราในกิจกรรม 4 ใช้ 9 ชิ้น จึงตั้งงบของฉันไว้ 12</li>
<li><b>เกินงบ แยกเรื่อง</b> ย้ายค่าที่ช่างดูไปอีกแท็บหรืออีกหน้า แบบ <code>aiot-lvgl-sec3-eva-ex08-real-dashboard</code> ที่ใช้ <code>ui.Tabview</code> กับ <code>parent=</code></li>
<li><b>สร้างครั้งเดียว แล้วแก้ค่า</b> ใน <code>draw()</code> สั่ง <code>.text()</code> หรือ <code>.value()</code> ไม่สร้างชิ้นใหม่ทุกรอบ</li>
</ol>
</div>
<div>
<div class="shot"><img src="img/steps/s08/s08-ret-stale-plain.webp" alt="จอ reTerminal ของคาบ 7 ป้ายขาด วงโค้ง คำบอกสถานะ และปุ่มรับทราบ" style="max-height:230px"></div>
<div class="credit">จอของคาบ 7 บน BENTO Emulator ป้าย วงโค้ง คำบอก ปุ่ม จอเดียวจบ</div>
<div class="no" style="font-size:.7em">LVGL ตัวเต็มมี style, flex/grid, <code>lv_timer</code> และการเลือกฟอนต์ โมดูล <code>ui</code> ที่เราใช้ไม่มีสิ่งเหล่านี้ เราจัดตำแหน่งด้วย HMI Studio แทน หน้านี้เป็นแนวคิด ไม่มีโค้ดให้พิมพ์</div>
</div>
</div>

---

<style scoped>.think,.see,.warn{font-size:.68em}</style>

## LVGL ต่อจอ: งบการรีเฟรชของแดชบอร์ดจริง

<div class="play" style="grid-template-columns:54% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st-pickeva.webp" alt="ปุ่ม Welcome เลข 1 การ์ด PSoC Edge Eval Kit เลข 2 ปุ่มปิด เลข 3" style="max-height:500px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ใน <b>BENTO IDE</b> แถบบนสุด กด <b>Welcome</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กดการ์ด <b>PSoC Edge Eval Kit</b></span></li>
<li><span>ใน <b>BENTO IDE</b> มุมขวาบนของกล่อง กด <b>✕</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> แถบล่างของ IDE ขึ้นชื่อ <b>PSoC Edge Eval Kit</b></div>
</div>
</div>

---

<style scoped>.think,.see,.warn{font-size:.68em}</style>

## LVGL ต่อจอ: งบการรีเฟรชของแดชบอร์ดจริง (ต่อ 1)

<div class="play" style="grid-template-columns:60% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st-pop-ex08.webp" alt="การ์ดตัวอย่าง aiot-lvgl-sec3-eva-ex08-real-dashboard ที่ขึ้นหลังกดลิงก์ เลข 1 ปุ่ม Open in Python เลข 2" style="max-height:500px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ใน <b>Chrome</b> กดลิงก์ <a href="https://ide.bentoedge.com/?example=aiot-lvgl-sec3-eva-ex08-real-dashboard" target="_blank"><code>aiot-lvgl-sec3-eva-ex08-real-dashboard</code></a></span></li>
<li><span>ใน <b>BENTO IDE</b> ด้านล่างของการ์ดตัวอย่าง กด <b>Open in Python</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ตัวแก้ไขมีโค้ดแดชบอร์ดสามแท็บ</div>
</div>
</div>

---

<style scoped>.think,.see,.warn{font-size:.68em}</style>

## LVGL ต่อจอ: งบการรีเฟรชของแดชบอร์ดจริง (ต่อ 2)

<div class="boardcheck" style="background:#fff3e0;border-left:6px solid #ef6c00;border-radius:8px;padding:.2em .6em;margin:.15em 0;font-size:.58em;line-height:1.35"><b>เช็คก่อนต่อบอร์ด:</b> ที่จอบอร์ด หน้า Home › การ์ด <b>BENTO Playground</b> ถ้ายังมีโปรแกรมเก่ารันอยู่ ให้ลบก่อน<br>· กดปุ่มถังขยะที่แถวบนของหน้า (ถ้าขึ้น <b>Tap again</b> ให้กดซ้ำ)<br>· ถ้าโปรแกรมเต็มจอ ให้แตะมุมซ้ายบนของจอ › <b>Delete</b> › <b>Tap again</b><br>บอร์ดจะเริ่มใหม่เอง ถ้าข้ามขั้นนี้ TERMINAL จะขึ้น <code>[MQTT] Connecting to …</code> เองทั้งที่ยังไม่ได้รันอะไร</div>

<div class="play" style="grid-template-columns:38% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st7-eva3.webp" alt="ปุ่ม Connect เลข 1 แถว KitProg3 เลข 2 ปุ่ม Connect ของกล่อง เลข 3 ปุ่ม Program to Device เลข 4 ปุ่ม Replace เลข 5 ปุ่ม OK เลข 6" style="max-height:540px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ใน <b>BENTO IDE</b> มุมขวาบน กด <b>Connect</b></span></li>
<li><span>ใน <b>Chrome</b> กล่องเลือกพอร์ต คลิกแถว <b>KitProg3</b></span></li>
<li><span>ใน <b>Chrome</b> กล่องเดียวกัน กด <b>Connect</b></span></li>
<li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>Program to Device</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าขึ้นกล่อง <b>Replace … on the board?</b> กด <b>Replace</b> (ไม่ขึ้นก็ข้าม)</span></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอ Eva ขึ้นแท็บ ADC Accel Gyro</div>
</div>
</div>

---

<style scoped>.think,.see,.warn{font-size:.68em}</style>

## LVGL ต่อจอ: งบการรีเฟรชของแดชบอร์ดจริง (ต่อ 3)

<div class="play" style="grid-template-columns:54% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-p13b-tabs-bar-before-after.webp" alt="แท็บ ADC เลข 1 แถบ ADC และตัวเลขโวลต์ก่อนและหลังหมุนลูกบิด เลข 2" style="max-height:500px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ที่จอ <b>Eva Kit</b> แถบบนของจอ แตะแท็บ <b>ADC</b></span></li>
<li><span>ที่บอร์ด <b>Eva Kit</b> หมุนลูกบิด <b>POTEN</b> แล้วดูแถบ ADC บนจอ (เลข 2) ขยับตาม ไม่ต้องลากแถบบนจอ</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> แถบและตัวเลขโวลต์ขยับตามลูกบิดโดยไม่กระตุก</div>
<div class="warn" style="font-size:.68em"><b>จอไม่ขยับ:</b> ตัวอย่างรันครบเวลาแล้วหยุด ทำหน้า (ต่อ 2) ขั้น 4–6 ใหม่</div></div>
</div>

---

## LVGL ต่อจอ: งบการรีเฟรชของแดชบอร์ดจริง (อ่านโค้ด)

<p style="font-size:.74em"><b>อ่าน</b> โค้ดท้ายไฟล์ ในลูปเดียวมีการอ่านลูกบิดและ <code>sensors.bmi270</code> ทุกรอบ นับว่ามี widget กี่ชิ้นที่ถูกอัปเดตต่อรอบ</p>

<div class="think"><b>เทคนิค LVGL</b> <code>ui.Tabview</code> แบ่งจอเป็นแท็บ ทุกรอบลูปอ่านเซนเซอร์แล้วอัปเดตค่า ก่อน <code>time.sleep_ms(LOOP_MS)</code> จังหวะลูปคือเพดานการรีเฟรช ยิ่งอัปเดตชิ้นเยอะต่อรอบ จอยิ่งต้องมีงบ</div>

<div class="dots">

**A** `ui.Tabview` → แบ่งจอเป็นแท็บ ADC Accel Gyro (อักษร A ในภาพล่าง)

**B** อ่านลูกบิดทุกรอบลูป → แถบ ADC และตัวเลขโวลต์เปลี่ยน (อักษร B ในภาพล่าง ซ้ายก่อนหมุน ขวาหลังหมุน)

**C** `time.sleep_ms(LOOP_MS)` → จังหวะลูป ตัวเลขบนจอเขียนใหม่ได้ไม่ถี่กว่าจังหวะนี้ (อยู่ในโค้ดเท่านั้น ไม่มีในภาพ)

</div>

<div class="shot fit"><img src="img/steps/s08/s08-p13b-tabs-bar-ab.webp" alt="แถบแท็บ ADC Accel Gyro อักษร A แถบ ADC และตัวเลขโวลต์หลังหมุนลูกบิด อักษร B" style="max-height:170px"></div>

---

## Crazy 8s: แปดช่อง ช่องละ 1 นาที

<div class="when" style="font-size:.7em;color:#124e78;font-weight:700">0:25 – 0:45 กิจกรรม 1 อ่าน HMW → Crazy 8s → คัดเหลือ 3 → ประโยคเดียว</div>

<div class="cols">
<div class="c55">
<div class="fig">
<svg viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:340px" role="img" aria-label="กระดาษพับแปดช่อง ทีละช่อง ทุกช่องมี Eva วัดอะไร และจอบอกใคร">
<rect x="10" y="10" width="620" height="320" rx="10" fill="#fffdf5" stroke="#8d6e63" stroke-width="3"/>
<g stroke="#bcaaa4" stroke-width="2" stroke-dasharray="6 5"><path d="M165 10 V330 M320 10 V330 M475 10 V330 M10 170 H630"/></g>
<g font-size="15" fill="#5d4037">
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;1;1" keyTimes="0;0.02;1"/><text x="24" y="42" font-weight="700">1</text><text x="24" y="90">Eva: ลูกบิด</text><text x="24" y="118">จอ: คนเลี้ยงปลา</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.1;0.11;1"/><text x="179" y="42" font-weight="700">2</text><text x="179" y="90">Eva: แผ่นสัมผัส</text><text x="179" y="118">จอ: พยาบาลเวร</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.2;0.21;1"/><text x="334" y="42" font-weight="700">3</text><text x="334" y="90">Eva: การสั่น</text><text x="334" y="118">จอ: ช่างซ่อม</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.3;0.31;1"/><text x="489" y="42" font-weight="700">4</text><text x="489" y="90">Eva: เสียงไอ AI</text><text x="489" y="118">จอ: ญาติ</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.4;0.41;1"/><text x="24" y="202" font-weight="700">5</text><text x="24" y="250">Eva: ความเอียง</text><text x="24" y="278">จอ: หัวหน้ากะ</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.5;0.51;1"/><text x="179" y="202" font-weight="700">6</text><text x="179" y="250">Eva: แถบเลื่อน</text><text x="179" y="278">จอ: พนักงานร้าน</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.6;0.61;1"/><text x="334" y="202" font-weight="700">7</text><text x="334" y="250">Eva: ลูกบิด</text><text x="334" y="278">จอ: เจ้าของ</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.7;0.71;1"/><text x="489" y="202" font-weight="700">8</text><text x="489" y="250">Eva: ปุ่ม 2 ปุ่ม</text><text x="489" y="278">จอ: คนเวรดึก</text></g>
</g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.8;0.81;1"/><circle cx="397" cy="95" r="70" fill="none" stroke="#c62828" stroke-width="5"/></g>
</svg>
</div>
</div>
<div>
<ul class="anim-in" style="font-size:.86em">
<li>คิดให้เยอะก่อนตัดสิน ไอเดียแรกมักไม่ใช่ไอเดียที่ดีที่สุด</li>
<li>พับ A4 เป็น 8 ช่อง จับเวลา <b>ช่องละ 1 นาที</b></li>
<li>ทุกช่องต้องมี <b>"Eva วัดอะไร"</b> และ <b>"จอบอกใคร"</b></li>
<li>ติดที่ช่อง 3–4 เป็นเรื่องปกติ เปลี่ยนคนหน้างานแล้วคิดต่อ</li>
<li>วาดแย่ได้ ห้ามหยุดเขียน</li>
</ul>
</div>
</div>


<div class="shot fit"><img src="img/steps/s08/s08-p14-what-eva-measures.webp" alt="ค่าที่ Eva วัดได้จริง IMU CapSense ลูกบิด" style="max-height:160px"></div>

<div class="credit">ใบงาน design-thinking/dt-3-ideate_th.md ขั้น Ideate</div>

---

## กิจกรรม 1 ดูว่า Eva วัดอะไรได้

<div class="play" style="grid-template-columns:54% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st-pickeva.webp" alt="ปุ่ม Welcome เลข 1 การ์ด PSoC Edge Eval Kit เลข 2 ปุ่มปิด เลข 3" style="max-height:500px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ใน <b>BENTO IDE</b> แถบบนสุด กด <b>Welcome</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กดการ์ด <b>PSoC Edge Eval Kit</b></span></li>
<li><span>ใน <b>BENTO IDE</b> มุมขวาบนของกล่อง กด <b>✕</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> แถบล่างของ IDE ขึ้นชื่อ <b>PSoC Edge Eval Kit</b></div>
<div class="think" style="font-size:.74em"><b>ทาย</b> Eva วัดได้กี่อย่างบนจอเดียว จดตัวเลขไว้</div></div>
</div>

---

## กิจกรรม 1 ดูว่า Eva วัดอะไรได้ (ต่อ 1)

<div class="play" style="grid-template-columns:60% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st-pop-s0112.webp" alt="การ์ดตัวอย่าง aiot-s01-12-every-sense-at-once ที่ขึ้นหลังกดลิงก์ เลข 1 ปุ่ม Open in Python เลข 2" style="max-height:500px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ใน <b>Chrome</b> กดลิงก์ <a href="https://ide.bentoedge.com/?example=aiot-s01-12-every-sense-at-once" target="_blank"><code>aiot-s01-12-every-sense-at-once</code></a></span></li>
<li><span>ใน <b>BENTO IDE</b> ด้านล่างของการ์ดตัวอย่าง กด <b>Open in Python</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ตัวแก้ไขมีโค้ดอ่านทุกเซนเซอร์</div>
</div>
</div>

---

## กิจกรรม 1 ดูว่า Eva วัดอะไรได้ (ต่อ 2)

<div class="boardcheck" style="background:#fff3e0;border-left:6px solid #ef6c00;border-radius:8px;padding:.2em .6em;margin:.15em 0;font-size:.58em;line-height:1.35"><b>เช็คก่อนต่อบอร์ด:</b> ที่จอบอร์ด หน้า Home › การ์ด <b>BENTO Playground</b> ถ้ายังมีโปรแกรมเก่ารันอยู่ ให้ลบก่อน<br>· กดปุ่มถังขยะที่แถวบนของหน้า (ถ้าขึ้น <b>Tap again</b> ให้กดซ้ำ)<br>· ถ้าโปรแกรมเต็มจอ ให้แตะมุมซ้ายบนของจอ › <b>Delete</b> › <b>Tap again</b><br>บอร์ดจะเริ่มใหม่เอง ถ้าข้ามขั้นนี้ TERMINAL จะขึ้น <code>[MQTT] Connecting to …</code> เองทั้งที่ยังไม่ได้รันอะไร</div>

<div class="play" style="grid-template-columns:38% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st7-eva3.webp" alt="ปุ่ม Connect เลข 1 แถว KitProg3 เลข 2 ปุ่ม Connect ของกล่อง เลข 3 ปุ่ม Program to Device เลข 4 ปุ่ม Replace เลข 5 ปุ่ม OK เลข 6" style="max-height:540px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ใน <b>BENTO IDE</b> มุมขวาบน กด <b>Connect</b></span></li>
<li><span>ใน <b>Chrome</b> กล่องเลือกพอร์ต คลิกแถว <b>KitProg3</b></span></li>
<li><span>ใน <b>Chrome</b> กล่องเดียวกัน กด <b>Connect</b></span></li>
<li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>Program to Device</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าขึ้นกล่อง <b>Replace … on the board?</b> กด <b>Replace</b> (ไม่ขึ้นก็ข้าม)</span></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอเดียวแสดง IMU แผ่นสัมผัส ลูกบิด นับแล้วเทียบกับที่ทาย</div>
</div>
</div>

---

## กิจกรรม 1 คิดไอเดีย 8 แบบ แล้วเลือกหนึ่ง (ต่อ)

<div class="play" style="grid-template-columns:minmax(0,1.15fr) minmax(0,1fr)">
<div>
<div style="font-size:.7em">

| ไอเดีย | ช่วยผู้ใช้ (1–5) | ทันใน 7 คาบ (1–5) | ใช้ 4 ชิ้นครบ (1–5) | **ทันใน 75 นาทีวันนี้ (1–5)** | รวม |
|---|---|---|---|---|---|
| ก | | | | | |
| ข | | | | | |
| ค | | | | | |

</div>
</div>
<div>
<table style="font-size:.72em"><tbody>
<tr><td><b>อ่าน</b></td><td>คำถาม HMW ข้อที่ชอบที่สุดจากขั้น Define แล้วทำ Crazy 8s บนกระดาษ ทุกช่องมี "Eva วัดอะไร" "จอบอกใคร"</td></tr>
<tr><td><b>คัด</b></td><td>เหลือ 3 ให้คะแนนตามตาราง (ข้อ 4: ทันใน 75 นาทีด้วยคู่ไฟล์คาบ 7)</td></tr>
<tr><td><b>เขียน</b></td><td>"IoT App ของฉันช่วย ___ (ใคร) ให้รู้ ___ (อะไร) ทันที เมื่อ ___ (เหตุการณ์)"</td></tr>
</tbody></table>
<div class="see"><b>ผ่านเมื่อ</b> โค้ชเห็นกระดาษ 8 ช่อง ตารางคะแนน 3 ไอเดีย และประโยคเดียวที่ใช้ของที่ Eva วัดได้จริง</div>
</div>
</div>


<div class="shot fit"><img src="img/steps/s08/s08-p16-real-values.webp" alt="ตัวอย่าง aiot-s10-08 บนจอ Emulator ตัวเลข 30.0 มาจากลูกบิดที่เล่นบทอุณหภูมิ" style="max-height:205px"><div class="cap">เลข 30.0 มาจากลูกบิด POTEN ที่เล่นบทอุณหภูมิ (Eva ไม่มีเซนเซอร์อุณหภูมิที่ Python อ่านได้)</div></div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> คิดไม่ออกเกิน 4 ช่อง เปลี่ยนคนหน้างาน (เวรกลางคืน เจ้าของ ช่างซ่อม) แล้วถามว่า "เขาอยากรู้อะไรเป็นอย่างแรก" ไอเดียต้องใช้เซนเซอร์ที่ Eva ไม่มี ใช้ลูกบิดแทน แล้วบอกบนจอว่าเป็นค่าแทน</div>

---

<!-- _class: sec -->

<div class="when">0:45 – 2:00 75 นาที กิจกรรม 2 → 3 → 4</div>

# สปรินต์สร้าง

<div class="lead">เริ่มจากคู่ไฟล์คาบ 7 ที่รันได้แล้ว แก้ทีละจุด รันดูว่ายังขึ้นป้ายเดิม แล้วค่อยแก้ต่อ</div>

<div class="flow"><b>กิจกรรม 2<br>Eva ส่งค่าของฉัน</b><i>→</i><b>กิจกรรม 3<br>คำของหน้างาน</b><i>→</i><b>ยืดเส้น<br>5 นาที</b><i>→</i><b>กิจกรรม 4<br>จอจาก Studio</b><i>→</i><b>งานรวม<br>สาธิต 3 นาที</b></div>

<div class="budget"><span>broker <b>broker.bentoedge.com</b> : <b>8886</b> TLS (Eva)</span><span>reTerminal พอร์ต <b>1884</b> ไม่เข้ารหัส</span><span>topic <b>bento/&lt;ชื่อผู้ใช้&gt;/…</b></span><span>Eva <b>bento-esi-eva-&lt;โต๊ะ&gt;</b></span><span>reTerminal <b>bento-esi-ret-&lt;โต๊ะ&gt;</b></span><span>ข้อความ <b>&lt; 255 ไบต์</b></span></div>

<div class="tip">บัญชีและรหัสผ่านใช้ตามหน้า "ใช้โบรกเกอร์ห้องเรียน broker.bentoedge.com" ของคาบ 5 บน Eva พิมพ์บนจอ ไม่พิมพ์ลงไฟล์ ทั้ง Eva และ reTerminal ใช้บัญชีเดียวกัน (reTerminal จริงพิมพ์ตัวเลขบนจอไม่ได้ ผู้เรียนใส่ <code>CLASS_USER</code> กับ <code>CLASS_PASSWORD</code> ในไฟล์เองตามหน้า "ด่าน 0" 7/9)</div>

<!-- nopic-ok: หน้าเปิดส่วน -->

---

## กิจกรรม 2 ส่งค่าจริงของ Eva ขึ้น broker

<div class="play" style="grid-template-columns:60% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st-eva-l63.webp" alt="ฟังก์ชัน read_field ในตัวแก้ไข เลข 1" style="max-height:250px"></div>
<div class="shot"><img src="img/steps/s08/s08-st-eva-l248.webp" alt="บรรทัด payload ใน send เลข 2" style="max-height:250px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ใน <b>BENTO IDE</b> (แท็บ Eva) บรรทัด 63–76 <code>read_field()</code> แก้ให้คืนค่าที่ไอเดียต้องใช้</span></li>
<li><span>ใน <b>BENTO IDE</b> บรรทัด 248–249 ใน <code>send()</code> แก้คีย์ JSON ให้สั้น รวมไม่เกิน 255 ไบต์</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ยังไม่ต้องส่ง แก้ป้ายต่อหน้าถัดไป</div>
<div class="think" style="font-size:.72em"><b>ทาย</b> ถ้า <code>read_field()</code> คืนค่าแถบเลื่อนแทนลูกบิด เลขบนจอ Eva จะขยับตามมือตรงไหน</div></div>
</div>

---

## กิจกรรม 2 ส่งค่าจริงของ Eva ขึ้น broker (ต่อ 1)

<div class="play" style="grid-template-columns:60% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st-eva-l157.webp" alt="สองบรรทัดป้าย ui.Label เลข 1" style="max-height:250px"></div>
<div class="shot"><img src="img/steps/s08/s08-st-eva-l47.webp" alt="บรรทัด USE_CLASS_BROKER เลข 2" style="max-height:250px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ใน <b>BENTO IDE</b> บรรทัด 157 และ 161 แก้ข้อความป้ายให้บอกว่าวัดอะไร</span></li>
<li><span>ใน <b>BENTO IDE</b> บรรทัด 47 ตรวจว่าเป็น <code>USE_CLASS_BROKER = True</code></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> สองจุดแก้แล้ว เฟิร์มแวร์ Eva ต้อง 1.13.4 ขึ้นไป (ต่อ TLS พอร์ต 8886)</div>
</div>
</div>

---

## กิจกรรม 2 ส่งค่าจริงของ Eva ขึ้น broker (ต่อ 2 ส่งลง Eva)

<div class="boardcheck" style="background:#fff3e0;border-left:6px solid #ef6c00;border-radius:8px;padding:.2em .6em;margin:.15em 0;font-size:.58em;line-height:1.35"><b>เช็คก่อนต่อบอร์ด:</b> ที่จอบอร์ด หน้า Home › การ์ด <b>BENTO Playground</b> ถ้ายังมีโปรแกรมเก่ารันอยู่ ให้ลบก่อน<br>· กดปุ่มถังขยะที่แถวบนของหน้า (ถ้าขึ้น <b>Tap again</b> ให้กดซ้ำ)<br>· ถ้าโปรแกรมเต็มจอ ให้แตะมุมซ้ายบนของจอ › <b>Delete</b> › <b>Tap again</b><br>บอร์ดจะเริ่มใหม่เอง ถ้าข้ามขั้นนี้ TERMINAL จะขึ้น <code>[MQTT] Connecting to …</code> เองทั้งที่ยังไม่ได้รันอะไร</div>

<div class="play" style="grid-template-columns:38% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st7-eva3.webp" alt="ปุ่ม Connect เลข 1 แถว KitProg3 เลข 2 ปุ่ม Connect ของกล่อง เลข 3 ปุ่ม Program to Device เลข 4 ปุ่ม Replace เลข 5 ปุ่ม OK เลข 6" style="max-height:540px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ใน <b>BENTO IDE</b> มุมขวาบน กด <b>Connect</b></span></li>
<li><span>ใน <b>Chrome</b> กล่องเลือกพอร์ต คลิกแถว <b>KitProg3</b></span></li>
<li><span>ใน <b>Chrome</b> กล่องเดียวกัน กด <b>Connect</b></span></li>
<li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>Program to Device</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าขึ้นกล่อง <b>Replace … on the board?</b> กด <b>Replace</b> (ไม่ขึ้นก็ข้าม)</span></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอ Eva ขึ้นฟอร์ม <b>บัญชีโบรกเกอร์ห้องเรียน</b> ใส่บัญชีตามหน้า "ด่าน 0" (4/9) ขั้น 1–5</div>
</div>
</div>

---

## กิจกรรม 2 ส่งค่าจริงของ Eva ขึ้น broker (ต่อ 3)

<div class="play" style="grid-template-columns:54% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st7-flow.webp" alt="ลูกบิด POTEN (ภาพจากแผงจำลอง) เลข 1 วงโค้งบนจอ reTerminal เลข 2 แผ่นสัมผัส เลข 3 ไฟปุ่มเรียก เลข 4" style="max-height:225px"></div>
<div class="cap" style="font-size:.6em">ในภาพเป็นแผงจำลองบอร์ดใน Emulator บนบอร์ด Eva Kit จริง หมุนลูกบิด POTEN และแตะแผ่นสัมผัสบนบอร์ด</div>
<div class="shot"><img src="img/steps/s08/s08-p02-eva-field.webp" alt="จอ Eva ป้าย LIVE ค่า 50 ส่งแล้ว 18 ครั้ง" style="max-height:250px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ที่บอร์ด <b>Eva Kit</b> หมุนลูกบิด <b>POTEN</b></span></li>
<li><span>ที่จอ <b>reTerminal</b> ดูวงโค้งขยับตาม</span></li>
<li><span>ที่บอร์ด <b>Eva Kit</b> แตะแผ่นสัมผัส</span></li>
<li><span>ที่จอ <b>reTerminal</b> ดูไฟ <b>ปุ่มเรียก</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอ Eva ป้าย <b>LIVE</b> "ส่งแล้ว n ครั้ง" เพิ่มทุก 2 วินาที<br><b>ผ่านเมื่อ</b> อธิบายได้ว่า <code>read_field()</code> อ่านอะไร</div>
<div class="ifnot"><b>ไม่เห็นแบบนี้:</b> กลับไปไฟล์คาบ 7 แก้ทีละบรรทัด ถ้าจำนวนค่าที่คืนเปลี่ยน แก้ <code>level, call = v</code> (บรรทัด 276) ด้วย</div></div>
</div>

---

## กิจกรรม 2 ส่งค่าจริงของ Eva ขึ้น broker (ต่อ 4 บอร์ดมีปัญหา: ใช้ Emulator)

<div class="play" style="grid-template-columns:56% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st-eva-l47-1.webp" alt="บรรทัด USE_CLASS_BROKER เลข 1" style="max-height:166px"></div>
<div class="shot"><img src="img/steps/s08/s08-st-run-2.webp" alt="ปุ่ม ▶ รันบน Emulator เลข 2" style="max-height:166px"></div>
<div class="shot"><img src="img/steps/s08/s08-st-knob-3.webp" alt="ลูกบิด POTEN ในแผง HW เลข 3" style="max-height:166px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ใน <b>BENTO IDE</b> บรรทัด 47 แก้เป็น <code>USE_CLASS_BROKER = False</code></span></li>
<li><span>ใน <b>BENTO IDE</b> บอร์ดมีปัญหา: เหนือช่องโค้ด กด <b>▶ Run on Emulator</b></span></li>
<li><span>ใน <b>Emulator</b> แผง <b>HW</b> หมุนลูกบิด <b>POTEN</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ป้าย <b>SIM</b> เลขขยับตามลูกบิด (เลือก <b>PSoC Edge Eval Kit</b> ไว้แล้วจากด่าน 0)</div>
</div>
</div>

---

## หัวใจของโค้ด กิจกรรม 2: เปลี่ยนค่าที่อ่าน ไม่เปลี่ยนท่อ

<div class="cols">
<div>

```python
# eva_field_node.py (คาบ 7) จุดที่แก้
def read_field():
    try:
        s = sensors.snapshot()   # A ค่าทุกตัวจากเวลาเดียวกัน
    except OSError:
        return None
    if "pot" not in s:
        return None
    level = int(s["pot"]["percent"])  # B เปลี่ยนเป็นค่าของฉัน
    ...
payload = json.dumps({"dev": DEVICE, "n": L["n"] + 1,
                      "level": level, "call": call})  # C
```

</div>
<div>

```python
# ถ้าไอเดียใช้ผล Edge AI (poll_ai ของ hmi-ai-machine-vibration ย่อ)
def poll_ai(now):
    r = edge_ai.result()
    if not r or r["label"] is None or r["seq"] == S["rseq"]:
        return                  # ยังไม่มีผลใหม่
    S["rseq"] = r["seq"]
    ...
# ส่งแค่ชื่อคลาสกับ % เช่น
# {"dev": "eva-07", "n": 5, "label": "cough", "pct": 87}
```


</div>
</div>


<div class="cols"><div class="c45"><img src="img/steps/s08/s08-p20-snapshot-level-send.webp" alt="จอ Eva สองช่องจาก snapshot อักษร A เลขระดับ อักษร B บรรทัดส่งแล้ว อักษร C" style="max-height:230px"></div><div>

<div class="dots">

**A** `sensors.snapshot()` → อ่านเซนเซอร์ครั้งเดียวต่อรอบ ได้ค่าเวลาเดียวกัน ขึ้นสองช่องบนจอ Eva (ระดับ และ ปุ่มเรียก)

**B** `int(s["pot"]["percent"])` → ลูกบิด POTEN เป็นเลขเปอร์เซ็นต์ ปัดทศนิยม คือเลขใหญ่ในช่อง ระดับ

**C** `json.dumps({... "level": level ...})` → ข้อความที่ส่งออก เพิ่มทีละค่า ไม่ลบของเดิม ทุกครั้งที่ส่ง บรรทัด ส่งแล้ว n ครั้ง เพิ่มขึ้น

</div>

</div></div>

<div class="credit">ตัวอย่าง Edge AI บน Eva โมเดลที่ไม่มากับเฟิร์มแวร์ติดตั้งจาก Local Edge AI Store ความมั่นใจต่ำ จอบอก "ไม่แน่ใจ" (ทบทวนคาบ 4)</div>

---

## กิจกรรม 3 ต่อจอรับค่า แล้วเปลี่ยนเป็นคำของหน้างาน

<div class="play" style="grid-template-columns:60% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st-ret-l195.webp" alt="ฟังก์ชัน listen ในตัวแก้ไข เลข 1" style="max-height:250px"></div>
<div class="shot"><img src="img/steps/s08/s08-st-ret-l143.webp" alt="บรรทัดหัวจอ เลข 2" style="max-height:250px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ใน <b>BENTO IDE</b> (แท็บ reTerminal) ฟังก์ชัน <code>listen()</code> บรรทัด 195 ลงมา แก้ให้อ่านคีย์ใหม่จากกิจกรรม 2</span></li>
<li><span>ใน <b>BENTO IDE</b> บรรทัด 143 พิมพ์หัวจอเป็นคำของหน้างาน</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> สองจุดแก้แล้ว</div>
<div class="think" style="font-size:.72em"><b>ทาย</b> ถ้า Eva เงียบนานเกิน <code>STALE_MS</code> บรรทัดคำบอกจะขึ้นอะไร</div></div>
</div>

---

## กิจกรรม 3 ต่อจอรับค่า แล้วเปลี่ยนเป็นคำของหน้างาน (ต่อ 1)

<div class="play" style="grid-template-columns:60% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st-ret-l67.webp" alt="บรรทัด 70 เลข 3 บรรทัด 72 เลข 4 บรรทัด 74 เลข 5" style="max-height:250px"></div>
<div class="shot"><img src="img/steps/s08/s08-st-ret-l31.webp" alt="บรรทัด LOW HIGH เลข 6" style="max-height:250px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 2;font-size:.78em">
<li><span>ใน <b>BENTO IDE</b> บรรทัด 70 พิมพ์คำเมื่อข้อมูลขาด</span></li>
<li><span>ใน <b>BENTO IDE</b> บรรทัด 72 พิมพ์คำเมื่อต่ำเกิน</span></li>
<li><span>ใน <b>BENTO IDE</b> บรรทัด 74 พิมพ์คำเมื่อสูงเกิน</span></li>
<li><span>ใน <b>BENTO IDE</b> ท้ายบรรทัด 31 พิมพ์เหตุผลของตัวเลขเป็นคอมเมนต์</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> คำบอกบนจอเป็นภาษาของคนหน้างาน</div>
</div>
</div>

---

## กิจกรรม 3 ต่อจอรับค่า แล้วเปลี่ยนเป็นคำของหน้างาน (ต่อ 2 เกณฑ์ แล้วส่ง)

<div class="play" style="grid-template-columns:52% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st-ret-710.webp" alt="บรรทัด STALE_MS เลข 7 บรรทัด LOW HIGH เลข 8 ปุ่ม Program to Device เลข 9 ปุ่ม OK เลข 10" style="max-height:540px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 6;font-size:.78em">
<li><span>ใน <b>BENTO IDE</b> บรรทัด 32 แก้ <code>STALE_MS</code></span></li>
<li><span>ใน <b>BENTO IDE</b> บรรทัด 31 แก้ <code>LOW, HIGH</code></span></li>
<li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>Program to Device</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> เกินเกณฑ์แล้วคำเตือนของเราขึ้น ให้เพื่อนมองจอ 3 วินาที ตอบว่าปกติไหม ต้องทำอะไร<br><b>ผ่านเมื่อ</b> เพื่อนตอบถูก</div>
</div>
</div>

---

## กิจกรรม 3 ต่อจอรับค่า แล้วเปลี่ยนเป็นคำของหน้างาน (ต่อ 3 ถอด Eva และรับทราบ)

<div class="play" style="grid-template-columns:54% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st7-act4.webp" alt="สาย USB ช่อง KITPROG3 ของ Eva Kit (ถอด) เลข 1 ป้ายขาด เลข 2 สาย USB ช่อง KITPROG3 (เสียบกลับ) เลข 3 ช่องชื่อผู้ใช้บนจอ Eva เลข 4 ป้าย LIVE เลข 5 ปุ่มรับทราบ เลข 6" style="max-height:470px"></div>
<div class="credit">ภาพจาก BENTO Emulator และภาพบอร์ดจาก KIT_PSE84_EVAL user guide (Infineon)</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ที่บอร์ด <b>Eva Kit</b> ถอดสาย USB ให้ Eva เงียบ</span></li>
<li><span>ที่จอ <b>reTerminal</b> ดูป้ายขวาบนจนขึ้น <b>ขาด</b></span></li>
<li><span>ที่บอร์ด <b>Eva Kit</b> เสียบสาย USB กลับ</span></li>
<li><span>ที่จอ <b>Eva Kit</b> แตะช่อง <b>ชื่อผู้ใช้</b> ใส่บัญชีใหม่ แล้วเชื่อมต่อ</span></li>
<li><span>ที่จอ <b>reTerminal</b> รอป้าย <b>LIVE</b></span></li>
<li><span>ที่จอ <b>reTerminal</b> แตะ <b>รับทราบ</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ถอดแล้วป้าย <b>ขาด</b> แตะแล้วบรรทัดล่างขึ้น <b>ส่งรับทราบ #n</b></div>
<div class="tip" style="font-size:.66em"><b>มูลค่าของจอ</b> เวรกลางคืนหรือช่างในโรงงาน SME รู้ใน 3 วินาทีว่าค่าบนจอยังเชื่อได้ไหม</div></div>
</div>

---

## กิจกรรม 3: จอเมื่อข้อมูลขาด

<div class="shot fit"><img src="img/steps/s08/s08-p22-stale-panel.webp" alt="จอ reTerminal ป้ายขาด ข้อมูลขาด ไปดูที่หน้างาน วงโค้ง -- %" style="max-height:440px"></div>

---

## กิจกรรม 3 ต่อจอรับค่า แล้วเปลี่ยนเป็นคำของหน้างาน (ต่อ 4 บอร์ดมีปัญหา: ใช้ Emulator)

<div class="play" style="grid-template-columns:56% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st-ret-l37.webp" alt="บรรทัด USE_CLASS_BROKER เลข 1" style="max-height:250px"></div>
<div class="shot"><img src="img/steps/s08/s08-st-run-2.webp" alt="ปุ่ม ▶ รันบน Emulator เลข 2" style="max-height:250px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ใน <b>BENTO IDE</b> บรรทัด 37 แก้เป็น <code>USE_CLASS_BROKER = False</code></span></li>
<li><span>ใน <b>BENTO IDE</b> บอร์ดมีปัญหา: เหนือช่องโค้ด กด <b>▶ Run on Emulator</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ป้าย <b>SIM</b> ระดับขยับเอง แตะ <b>รับทราบ</b> ขึ้น "จำลองอยู่ ไม่ได้ส่งจริง"</div>
</div>
</div>

---

## ซ้อมส่งตัวอย่างเล็กลง reTerminal จริง ก่อนส่งงานของเรา

<div class="play" style="grid-template-columns:46% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st6-tank1.webp" alt="ปุ่ม Welcome เลข 1 ลูกศร เลข 2 การ์ด reTerminal เลข 3 ปุ่มปิด เลข 4 การ์ดตัวอย่าง tiny-tank เลข 5 ปุ่ม Open in Python เลข 6" style="max-height:540px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Welcome</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าต่าง Welcome กดลูกศร <b>›</b> จนเห็นการ์ด reTerminal</span></li>
<li><span>ใน <b>BENTO IDE</b> กดการ์ด <b>BENTO RPi (reTerminal)</b></span></li>
<li><span>ใน <b>BENTO IDE</b> มุมขวาบนของหน้าต่าง กด <b>×</b></span></li>
<li><span>ใน <b>Chrome</b> กดลิงก์ <a href="https://ide.bentoedge.com/?example=tiny-tank" target="_blank"><code>tiny-tank</code></a></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าต่างตัวอย่าง กด <b>Open in Python</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ตัวแก้ไขมีโค้ด <code>tiny-tank</code></div>
</div>
</div>

---

## ซ้อมส่งตัวอย่างเล็กลง reTerminal จริง ก่อนส่งงานของเรา (ต่อ)

<div class="play" style="grid-template-columns:54% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st-pd-7.webp" alt="ปุ่ม Program to Device เลข 7" style="max-height:180px"></div>
<div class="shot"><img src="img/steps/s08/s08-st-upok-8.webp" alt="กล่อง Upload Successful ปุ่ม OK เลข 8" style="max-height:180px"></div>
<div class="shot"><img src="img/steps/s08/s08-st-tank-9.webp" alt="จอ tiny-tank บน reTerminal จริง เลข 9" style="max-height:180px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 6;font-size:.78em">
<li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>Program to Device</b> (ถ้าขอ PIN ทำหน้า "ด่าน 0" 8/9)</span></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b></span></li>
<li><span>ที่จอ <b>reTerminal</b> ดูจอ (TERMINAL ไม่มีข้อความของตัวอย่างนี้)</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> วงโค้งระดับน้ำ <b>ปั๊ม P-1: หยุด</b> ปุ่ม <b>เปิด/ปิดปั๊ม</b> ป้าย <b>SIM</b></div>
</div>
</div>

---

## หัวใจของโค้ด กิจกรรม 3: ตัดสินที่เดียว ไล่จากเข้มที่สุด

<div class="cols">
<div>

```python
# reterminal_panel.py (คาบ 7)
LOW, HIGH = 20, 80     # A เกณฑ์ของหน้างานฉัน
STALE_MS = 6000        # B เตือนคนล้มต้องสั้นกว่างานดูระดับน้ำ

def judge(level, fresh):
    if not fresh:                      # C เข้มที่สุดก่อน
        return "ข้อมูลขาด ไปดูที่หน้างาน", WARN
    if level < LOW:
        ...
    if level > HIGH:
        ...
```

```python
fresh = age < STALE_MS
words, colour = judge(V["level"], fresh)
```

</div>
<div class="c40">
<div class="anim-in">
<div class="quest"><b>ก.</b> เปลี่ยนคำเป็นภาษาของคนหน้างาน เช่น "น้ำบ่อ 2 ต่ำ ไปเปิดปั๊ม"</div>
<div class="quest"><b>ข.</b> เขียนเหตุผลของตัวเลขไว้ในคอมเมนต์ โค้ชจะถาม</div>
<div class="quest"><b>ค.</b> <code>judge()</code> คือเครื่องสถานะของจอเรา ลำดับ <code>if</code> สำคัญ</div>
</div>
</div>
</div>

<div style="display:grid;grid-template-columns:60% minmax(0,1fr);gap:14px;align-items:start">
<div class="shot fit"><img src="img/steps/s08/s08-p24-normal-and-stale.webp" alt="จอ reTerminal ขึ้นปกติ อักษร A (ซ้าย) ค่าล่าสุด อักษร B และข้อมูลขาด อักษร C (ขวา)" style="max-height:200px"></div>
<div class="dots" style="font-size:.6em;margin:0">

**A** `LOW, HIGH = 20, 80` → ระดับอยู่ระหว่างสองค่านี้ จอขึ้น ปกติ (ภาพซ้าย)

**B** `STALE_MS = 6000` → ค่าเก่ากว่านี้ถือว่าขาด (ภาพขวา: ค่าล่าสุดเมื่อ 13 วินาทีก่อน)

**C** `if not fresh:` → ตรวจข้อมูลขาดก่อนอย่างอื่น จอจึงขึ้น ข้อมูลขาด ไปดูที่หน้างาน

</div>
</div>

---

<!-- _class: brk -->

# ยืดเส้น 5 นาที

ลุกเดิน ดื่มน้ำ แล้วกลับมาต่อกิจกรรม 4: จอจาก HMI Studio

<!-- nopic-ok: ยืดเส้น -->

---

## กิจกรรม 4 ขั้น 1: เก็บสำเนา เปิด Studio จอว่าง แล้ววางวิดเจ็ต 9 ชื่อ

<div class="play" style="grid-template-columns:56% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st-copyall.webp" alt="ช่องโค้ดของ reterminal_panel.py เลข 1 และกดคัดลอกที่เดิม เลข 2" style="max-height:250px"></div>
<div class="shot"><img src="img/steps/s08/s08-st-textpad.webp" alt="โค้ดที่วางเก็บในโปรแกรมจดข้อความ เลข 3" style="max-height:250px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ใน <b>BENTO IDE</b> คลิกในช่องโค้ด กด <b>Ctrl+A</b> (Mac ⌘A)</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Ctrl+C</b> (Mac ⌘C)</span></li>
<li><span>ในแอป <b>TextEdit</b> หรือ <b>Notepad</b> หน้าว่าง กด <b>Ctrl+V</b> (Mac ⌘V)</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> สำเนาจบที่ <code>time.sleep_ms(50)</code> สำเนานี้ใช้ในขั้น 3</div>
</div>
</div>

---

## กิจกรรม 4 ขั้น 1: เก็บสำเนา เปิด Studio จอว่าง แล้ววางวิดเจ็ต 9 ชื่อ (ต่อ 1)

<div class="play" style="grid-template-columns:56% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st-studio-1.webp" alt="ปุ่ม BENTO HMI Studio เลข 1" style="max-height:250px"></div>
<div class="shot"><img src="img/steps/s08/s08-st-blank-2.webp" alt="การ์ดเริ่มจากจอว่าง เลข 2" style="max-height:250px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>BENTO HMI Studio</b> (บอร์ด reTerminal)</span></li>
<li><span>ใน <b>HMI Studio</b> กล่อง <b>เริ่มจากแม่แบบ</b> กดการ์ด <b>เริ่มจากจอว่าง</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอว่าง แถบบนขึ้น <b>BENTO RPi (reTerminal)</b></div>
</div>
</div>

---

## กิจกรรม 4 ขั้น 1: เก็บสำเนา เปิด Studio จอว่าง แล้ววางวิดเจ็ต 9 ชื่อ (ต่อ 2)

<div class="play" style="grid-template-columns:56% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st-palette.webp" alt="ปุ่มวิดเจ็ต เลข 1 รายการวิดเจ็ต เลข 2" style="max-height:250px"></div>
<div class="shot"><img src="img/steps/s08/s08-st-name-3.webp" alt="ช่องชื่อตัวแปร เลข 3" style="max-height:250px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ใน <b>HMI Studio</b> แถบซ้าย กด <b>วิดเจ็ต</b></span></li>
<li><span>ใน <b>HMI Studio</b> รายการวิดเจ็ต กดชนิดตามตาราง</span></li>
<li><span>ใน <b>HMI Studio</b> แท็บ <b>ออกแบบ</b> ช่อง <b>ชื่อตัวแปร</b> พิมพ์ชื่อ</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ทำขั้น 2–3 ซ้ำจนครบ 9 ชื่อ: <code>tag gauge pct state lamp word btn seen note</code></div>
<table style="font-size:.62em"><thead><tr><th>ชื่อตัวแปร</th><th>ชนิดวิดเจ็ต</th></tr></thead><tbody>
<tr><td><code>tag pct state word seen note</code></td><td>ข้อความ <code>ui.Label</code></td></tr>
<tr><td><code>gauge</code></td><td>วงโค้ง <code>ui.Arc</code></td></tr>
<tr><td><code>lamp</code></td><td>กล่องพื้น <code>ui.Panel</code> (กว้าง สูง 40)</td></tr>
<tr><td><code>btn</code></td><td>ปุ่ม <code>ui.Button</code></td></tr>
</tbody></table></div>
</div>

---

## กิจกรรม 4 ขั้น 1: เก็บสำเนา เปิด Studio จอว่าง แล้ววางวิดเจ็ต 9 ชื่อ (ต่อ 3 ขนาดไฟ lamp)

<div class="play" style="grid-template-columns:56% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st-wh-45.webp" alt="ช่องกว้าง เลข 4 ช่องสูง เลข 5 (ภาพเลือกปุ่มอยู่ ช่องอยู่ตำแหน่งเดียวกัน)" style="max-height:500px"></div>
<div class="cap" style="font-size:.6em">ในภาพเป็นปุ่ม <code>btn</code> ที่เลือกอยู่ (160×56) เมื่อเลือก <code>lamp</code> ช่องกว้างและสูงอยู่ตำแหน่งเดียวกัน</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 3;font-size:.78em">
<li><span>ใน <b>HMI Studio</b> เลือก <code>lamp</code> อยู่ ช่อง <b>กว้าง</b> พิมพ์ <code>40</code></span></li>
<li><span>ใน <b>HMI Studio</b> ช่อง <b>สูง</b> พิมพ์ <code>40</code></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ไฟ <code>lamp</code> เป็นสี่เหลี่ยมเล็กขนาด 40×40</div>
</div>
</div>

---

## กิจกรรม 4 ขั้น 2: ตั้งเหตุการณ์ 4 อย่าง แล้วส่งโค้ดลงตัวแก้ไข

<div class="play" style="grid-template-columns:58% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st-ev-1.webp" alt="ตำแหน่งที่กดหรือพิมพ์ เลข 1 เลข 2 เลข 3 เลข 4" style="max-height:500px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ใน <b>HMI Studio</b> บนจอกลาง คลิกปุ่ม <code>btn</code></span></li>
<li><span>ใน <b>HMI Studio</b> แผงขวา กดแท็บ <b>เหตุการณ์</b></span></li>
<li><span>ใน <b>HMI Studio</b> กด <b>+ เมื่อแตะ</b></span></li>
<li><span>ใน <b>HMI Studio</b> กด <b>+ เรียกฟังก์ชันของฉัน</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> แถว <code>btn</code> มี <b>เรียกฟังก์ชันของฉัน</b></div>
</div>
</div>

---

## กิจกรรม 4 ขั้น 2: ตั้งเหตุการณ์ 4 อย่าง แล้วส่งโค้ดลงตัวแก้ไข (ต่อ 1)

<div class="play" style="grid-template-columns:58% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st-ev-2.webp" alt="ช่อง my_func เลข 5 ที่ว่างบนจอดำ ทางซ้ายของปุ่ม เลข 6 จอที่ถูกเลือกแล้ว เลข 7 ปุ่ม + เมื่อ เริ่ม เลข 8" style="max-height:500px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4;font-size:.78em">
<li><span>ใน <b>HMI Studio</b> ช่อง <code>my_func</code> พิมพ์ <code>on_tap</code></span></li>
<li><span>ใน <b>HMI Studio</b> คลิกที่ว่างบนจอดำ ทางซ้ายของปุ่ม (ไม่โดนปุ่ม <code>btn</code>)</span></li>
<li><span>ใน <b>HMI Studio</b> กดปุ่ม <b>Esc</b> (แผงขวาเป็นของหน้าจอ)</span></li>
<li><span>ใน <b>HMI Studio</b> กด <b>+ เมื่อ เริ่ม</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> หน้าจอมีแถว <b>เมื่อ เริ่ม</b></div>
</div>
</div>

---

## กิจกรรม 4 ขั้น 2: ตั้งเหตุการณ์ 4 อย่าง แล้วส่งโค้ดลงตัวแก้ไข (ต่อ 2)

<div class="play" style="grid-template-columns:58% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st-ev-3.webp" alt="ตำแหน่งที่กดหรือพิมพ์ เลข 9 เลข 10 เลข 11 เลข 12" style="max-height:500px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 8;font-size:.78em">
<li><span>ใน <b>HMI Studio</b> กด <b>+ เรียกฟังก์ชันของฉัน</b></span></li>
<li><span>ใน <b>HMI Studio</b> ช่อง <code>my_func</code> พิมพ์ <code>on_start</code></span></li>
<li><span>ใน <b>HMI Studio</b> ล่างแผง กด <b>+ เมื่อ ทุก 1 วินาที</b></span></li>
<li><span>ใน <b>HMI Studio</b> ช่องวินาที แก้ <code>1</code> เป็น <code>0.1</code></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> <code>on_start</code> ครบ และมีแถว <b>ทุก 0.1 วินาที</b></div>
</div>
</div>

---

## กิจกรรม 4 ขั้น 2: ตั้งเหตุการณ์ 4 อย่าง แล้วส่งโค้ดลงตัวแก้ไข (ต่อ 3)

<div class="play" style="grid-template-columns:58% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st-ev-4.webp" alt="ตำแหน่งที่กดหรือพิมพ์ เลข 13 เลข 14 เลข 15 เลข 16" style="max-height:500px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 12;font-size:.78em">
<li><span>ใน <b>HMI Studio</b> กด <b>+ เรียกฟังก์ชันของฉัน</b></span></li>
<li><span>ใน <b>HMI Studio</b> ช่อง <code>my_func</code> พิมพ์ <code>on_listen</code></span></li>
<li><span>ใน <b>HMI Studio</b> ล่างแผง กด <b>+ เมื่อ ทุก 1 วินาที</b></span></li>
<li><span>ใน <b>HMI Studio</b> กด <b>+ เรียกฟังก์ชันของฉัน</b> (คงเลข 1)</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> <code>on_listen</code> ครบ และมีแถว <b>ทุก 1 วินาที</b></div>
</div>
</div>

---

## กิจกรรม 4 ขั้น 2: ตั้งเหตุการณ์ 4 อย่าง แล้วส่งโค้ดลงตัวแก้ไข (ต่อ 4)

<div class="play" style="grid-template-columns:58% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st-ev-5.webp" alt="ตำแหน่งที่กดหรือพิมพ์ เลข 17 เลข 18 เลข 19 เลข 20" style="max-height:500px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 16;font-size:.78em">
<li><span>ใน <b>HMI Studio</b> ช่อง <code>my_func</code> พิมพ์ <code>on_tick</code></span></li>
<li><span>ใน <b>HMI Studio</b> แถบบน กด <b>Emulator</b></span></li>
<li><span>ใน <b>HMI Studio</b> กล่อง <b>ตัวแก้ไขมีโค้ดอยู่แล้ว</b> กด <b>แทนที่ทั้งโปรแกรม</b></span></li>
<li><span>ใน <b>HMI Studio</b> มุมขวาบนของ Studio กด <b>✕</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ตัวแก้ไขมีบรรทัด <code># &gt;&gt;&gt; HMI Studio: screen start</code></div>
</div>
</div>

---

## กิจกรรม 4 ขั้น 3: วางส่วนของเรา แล้วรันจอจาก Studio

<div class="play" style="grid-template-columns:54% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st-paste.webp" alt="บรรทัด screen start ก่อนวาง เลข 1 เลข 2 เลข 3 เลข 4" style="max-height:500px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ใน <b>BENTO IDE</b> คลิกต้นบรรทัด 1</span></li>
<li><span>ใน <b>BENTO IDE</b> กดปุ่ม <b>Enter</b> 3 ครั้ง</span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกต้นบรรทัด 1 กด <b>Ctrl+V</b> (Mac ⌘V) วาง <b>ก้อน A</b> ที่คัดลอกตามกล่องล่าง</span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกบรรทัดว่างเหนือ <code># &gt;&gt;&gt; HMI Studio: screen start</code> กด <b>Ctrl+V</b> (Mac ⌘V) วาง <b>ก้อน B</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> บรรทัด 1 คือ <code>import time, json, ui</code> และบรรทัดเหนือ <code># &gt;&gt;&gt; HMI Studio: screen start</code> คือท้าย <code>draw()</code></div>
<div class="tip" style="font-size:.62em"><b>คัดลอกก้อนจากสำเนาของขั้น 1</b> (TextEdit หรือ Notepad) (ภาพอยู่หน้าถัดไป) คลิกหน้าบรรทัดแรก เลื่อนลงถึงบรรทัดสุดท้าย กด Shift ค้างแล้วคลิกท้ายบรรทัดนั้น กด <b>Ctrl+C</b> (Mac ⌘C)<br><b>ก้อน A</b> (ก่อนขั้น 3) ราวบรรทัด 16–138: <code>import time, json, ui</code> ถึง <code>BROKER = ""</code> (บรรทัดก่อน <code>ui.screen()</code>)<br><b>ก้อน B</b> (ก่อนขั้น 4) ราวบรรทัด 158–265: <code>V = {"level": 50</code> ถึงท้าย <code>draw()</code> คือ <code>tag.color(ALARM)</code> (บรรทัดก่อน <code>link()</code> ที่ชิดซ้าย)<br>ยึดข้อความต้น–ท้าย ไม่ยึดเลขบรรทัด เพราะไฟล์ที่แก้ในกิจกรรม 3 เลขบรรทัดเลื่อนได้</div></div>
</div>


---

## กิจกรรม 4 ขั้น 3 (ดูประกอบ): เลือกก้อน A และก้อน B ในสำเนา

<div class="play" style="grid-template-columns:1fr 1fr">
<div>
<div class="shot"><img src="img/steps/s08/s08-tx-blockA.webp" alt="ก้อน A บรรทัดแรก เลข 1 บรรทัดสุดท้าย เลข 2" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 0;font-size:.68em">
<li><span>ที่โน้ตบุ๊ก <b>ก้อน A:</b> ใน <b>TextEdit</b> หรือ <b>Notepad</b> (สำเนาของขั้น 1) คลิกหน้า <code>import time, json, ui</code></span></li>
<li><span>ที่โน้ตบุ๊ก ใน <b>TextEdit</b> หรือ <b>Notepad</b> เลื่อนลง <b>Shift</b>+คลิกท้ายบรรทัด <code>BROKER = ""</code> แล้วกด <b>Ctrl+C</b> (Mac ⌘C)</span></li>
</ol>
</div>
<div>
<div class="shot"><img src="img/steps/s08/s08-tx-blockB.webp" alt="ก้อน B บรรทัดแรก เลข 1 บรรทัดสุดท้าย เลข 2" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 0;font-size:.68em">
<li><span>ที่โน้ตบุ๊ก <b>ก้อน B</b> (หลังวางก้อน A แล้ว): ใน <b>TextEdit</b> หรือ <b>Notepad</b> คลิกหน้า <code>V = {"level": 50</code></span></li>
<li><span>ที่โน้ตบุ๊ก ใน <b>TextEdit</b> หรือ <b>Notepad</b> เลื่อนลง <b>Shift</b>+คลิกท้ายบรรทัด <code>tag.color(ALARM)</code> แล้วกด <b>Ctrl+C</b> (Mac ⌘C)</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 4 ขั้น 3: วางส่วนของเรา แล้วรันจอจาก Studio (ต่อ 1 เติม on_start on_listen)

<div class="play" style="grid-template-columns:56% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st-stubs.webp" alt="ฟังก์ชัน on_start เลข 5 on_listen เลข 6 on_tick เลข 7 on_tap เลข 8 ใต้ screen end" style="max-height:250px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4;font-size:.74em">
<li><span>ใน <b>BENTO IDE</b> ใต้ <code>def on_start(e):</code> ลากเลือกบรรทัด <code>pass  # เขียนโค้ดของคุณในฟังก์ชันนี้</code> แล้วพิมพ์ทับด้วยบรรทัดใต้ <code>def</code> ในกล่อง <b>ขั้น 5</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ใต้ <code>def on_listen(e):</code> ลากเลือกบรรทัด <code>pass  # เขียนโค้ดของคุณในฟังก์ชันนี้</code> แล้วพิมพ์ทับด้วยบรรทัดใต้ <code>def</code> ในกล่อง <b>ขั้น 6</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> <code>on_start</code> และ <code>on_listen</code> ไม่เหลือ <code>pass</code> บรรทัดใต้ <code>def</code> ย่อหน้าเข้า 4 ช่อง</div>
</div>
</div>

<div class="cols">
<div>

<p style="font-size:.6em;margin:6px 0 0"><b>ขั้น 5</b> ฟังก์ชันหลังพิมพ์ (บรรทัด <code>def</code> มีอยู่แล้ว)</p>

```python
def on_start(e):
    link()
```

</div>
<div>

<p style="font-size:.6em;margin:6px 0 0"><b>ขั้น 6</b> ฟังก์ชันหลังพิมพ์</p>

```python
def on_listen(e):
    listen()
    if f1_tapped():
        acknowledge()
```

</div>
</div>

<div class="dots">

⑤ `link()` → ต่อ broker ครั้งแรกเมื่อจอเปิด (จอ reTerminal บรรทัดล่างบอกผล)

⑥ `listen()` → ค่าจาก Eva เข้ามา ป้ายมุมจอจึงเป็น **LIVE** ส่วน `f1_tapped()` → กดปุ่ม F1 ที่ reTerminal แทนการแตะ **รับทราบ**

</div>

---

## กิจกรรม 4 ขั้น 3: วางส่วนของเรา แล้วรันจอจาก Studio (ต่อ 2 เติม on_tick on_tap)

<div class="play" style="grid-template-columns:56% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st-stubs.webp" alt="ฟังก์ชัน on_start เลข 5 on_listen เลข 6 on_tick เลข 7 on_tap เลข 8 ใต้ screen end" style="max-height:200px"></div>

<p style="font-size:.6em;margin:6px 0 0"><b>ขั้น 7</b> ฟังก์ชันหลังพิมพ์</p>

```python
def on_tick(e):          # ทุก 1 วินาที
    check_link()
    if mqtt and BROKER and not L["link"]:
        L["retry"] = L.get("retry", 0) + 1
        # ต่อใหม่ทุก 10 วินาที แทนบรรทัด 273–276 ของไฟล์คาบ 7
        if L["retry"] >= RETRY_MS // 1000:
            L["retry"] = 0
            link()
    if not L["live"]:
        simulate()
    draw()
```

</div>
<div>
<ol class="steps" style="counter-reset:st 6;font-size:.74em">
<li><span>ใน <b>BENTO IDE</b> ใต้ <code>def on_tick(e):</code> ลากเลือกบรรทัด <code>pass  # เขียนโค้ดของคุณในฟังก์ชันนี้</code> แล้วพิมพ์ทับด้วยบรรทัดใต้ <code>def</code> ในกล่อง <b>ขั้น 7</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ใต้ <code>def on_tap(e):</code> ลากเลือกบรรทัด <code>pass  # เขียนโค้ดของคุณในฟังก์ชันนี้</code> แล้วพิมพ์ทับด้วยบรรทัดใต้ <code>def</code> ในกล่อง <b>ขั้น 8</b></span></li>
</ol>

<p style="font-size:.6em;margin:6px 0 0"><b>ขั้น 8</b> ฟังก์ชันหลังพิมพ์</p>

```python
def on_tap(e):
    acknowledge()
```

<div class="see"><b>ควรเห็น</b> ฟังก์ชันละชุดเดียวครบ 4 ไม่เหลือ <code>pass</code></div>

<div class="dots">

⑦ `draw()` → เกจ ตัวเลข % และคำบนจอเขียนใหม่ทุก 1 วินาที ส่วน `simulate()` → ยังไม่มีค่าจริง ตัวเลขวิ่งเอง ป้าย **SIM**

⑧ `acknowledge()` → แตะ **รับทราบ** แล้วบรรทัดล่างจอเปลี่ยน

</div>
</div>
</div>

---

## กิจกรรม 4 ขั้น 3: วางส่วนของเรา แล้วรันจอจาก Studio (ต่อ 3 ส่ง และเก็บงาน)

<div class="play" style="grid-template-columns:54% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st-pd-1.webp" alt="ปุ่ม Program to Device เลข 1" style="max-height:250px"></div>
<div class="shot"><img src="img/steps/s08/s08-st-upok-2.webp" alt="กล่อง Upload Successful ปุ่ม OK เลข 2" style="max-height:250px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>Program to Device</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอรับค่า (SIM หรือ LIVE) แตะ <b>รับทราบ</b> แล้วบรรทัดล่างเปลี่ยน (บอร์ดมีปัญหา: ทำหน้า "กิจกรรม 3" ต่อ 4 ขั้น 2)</div>
</div>
</div>

---

## กิจกรรม 4 ขั้น 3: วางส่วนของเรา แล้วรันจอจาก Studio (ต่อ 4 เก็บ .zip)

<div class="play" style="grid-template-columns:54% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st6-a43b.webp" alt="ปุ่ม HMI เลข 1 ปุ่มบันทึก เลข 2 ช่องชื่อไฟล์ (ภาพใช้ชื่อของคาบ 6) เลข 3 ปุ่ม Save เลข 4" style="max-height:470px"></div>
<div class="cap" style="font-size:.6em">ในภาพเป็นชื่อไฟล์ของคาบ 6 คาบนี้พิมพ์ <code>s08_ret-&lt;โต๊ะ&gt;.zip</code></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>HMI</b></span></li>
<li><span>ใน <b>HMI Studio</b> แถบบน กด <b>บันทึก</b></span></li>
<li><span>ใน <b>Chrome</b> หน้าต่างบันทึก พิมพ์ <code>s08_ret-&lt;โต๊ะ&gt;.zip</code></span></li>
<li><span>ใน <b>Chrome</b> หน้าต่างเดียวกัน กด <b>Save</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> มีไฟล์ .zip ในเครื่อง<br><b>ผ่านเมื่อ</b> จอจาก Studio รับค่า แตะรับทราบได้ และมีไฟล์ .zip</div>
<div class="ifnot"><b>จอไม่ขยับ:</b> ชื่อวิดเจ็ตไม่ตรง หรือวางส่วนของเรา <b>ใน</b> เครื่องหมายของ Studio ให้ย้ายขึ้นเหนือ <code>screen start</code> เวลาไม่พอ สาธิตด้วยไฟล์ของกิจกรรม 3 (เกณฑ์ "จอ" ไม่เต็ม)</div></div>
</div>

---

## งานรวม: สาธิต IoT App ตัวแรกของฉัน

<div class="when" style="font-size:.7em;color:#c62828;font-weight:700">2:00 – 2:52 รอบสาธิต (งานรวม ระดับ 5) เรียงตามเลขโต๊ะ คนละ 3 นาที คนที่ยังไม่ถึงคิวขัดเกลางานต่อ</div>

<div class="fig">
<svg viewBox="0 0 1100 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:200px" role="img" aria-label="แถบเวลาสามนาที สี่ช่วง และช่วงแก้สดสองนาทีต่อท้าย">
<rect x="20" y="40" width="150" height="80" rx="10" fill="#546e7a"/><text x="95" y="75" font-size="17" font-weight="700" fill="#fff" text-anchor="middle">0:00–0:30</text><text x="95" y="102" font-size="15" fill="#fff" text-anchor="middle">ปัญหา + คน</text>
<rect x="176" y="40" width="300" height="80" rx="10" fill="#1e88e5"/><text x="326" y="75" font-size="17" font-weight="700" fill="#fff" text-anchor="middle">0:30–1:30 สาธิตสด</text><text x="326" y="102" font-size="15" fill="#fff" text-anchor="middle">4 ขั้นครบสาย</text>
<rect x="482" y="40" width="300" height="80" rx="10" fill="#8e24aa"/><text x="632" y="75" font-size="17" font-weight="700" fill="#fff" text-anchor="middle">1:30–2:30 โค้ดของฉัน</text><text x="632" y="102" font-size="15" fill="#fff" text-anchor="middle">ชี้ 3 จุด Eva ≥1 / reTerminal ≥1</text>
<rect x="788" y="40" width="150" height="80" rx="10" fill="#2e7d32"/><text x="863" y="75" font-size="17" font-weight="700" fill="#fff" text-anchor="middle">2:30–3:00</text><text x="863" y="102" font-size="15" fill="#fff" text-anchor="middle">ต่อยอด MVP</text>
<rect x="950" y="40" width="130" height="80" rx="10" fill="#fff" stroke="#c62828" stroke-width="4" stroke-dasharray="8 6"/><text x="1015" y="75" font-size="17" font-weight="700" fill="#c62828" text-anchor="middle">แก้สด</text><text x="1015" y="102" font-size="15" fill="#c62828" text-anchor="middle">≤ 2 นาที</text>
<g><animateMotion dur="12s" repeatCount="indefinite" path="M20 0 H1080" keyPoints="0;1;1" keyTimes="0;0.9;1" calcMode="linear"/><path d="M0 28 V132" stroke="#ffb020" stroke-width="5"/><path d="M-9 20 h18 l-9 12z" fill="#ffb020"/></g>
<g font-size="16" fill="#37474f">
<text x="20" y="170">• ปัญหา: คำพูดจริงจากการสัมภาษณ์ 1 ประโยค <tspan font-weight="700">ไม่บอกชื่อ</tspan></text>
<text x="20" y="200">• สาธิตสด: ค่าขยับ → ข้ามเกณฑ์เตือน → ถอด Eva ขึ้น "ข้อมูลขาด" → แตะรับทราบ Eva ได้รับ</text>
<text x="20" y="230">• แก้สด เช่น เปลี่ยนเกณฑ์ / เปลี่ยนคำบนจอ / <tspan font-family="monospace">SEND_MS</tspan> แล้วบอกผลต่อ broker / <tspan font-family="monospace">STALE_MS</tspan></text>
<text x="20" y="260" font-weight="700" fill="#c62828">บอกผลที่คาดไว้ก่อนกดส่งลงบอร์ด</text>
</g>
</svg>
</div>

<div class="shot fit"><img src="img/steps/s08/s08-p31-demo-panels.webp" alt="จอ Eva (ซ้าย) และจอ reTerminal หลังแตะรับทราบ (ขวา) บรรทัดล่างขึ้น ส่งรับทราบ #1 ไปที่ eva-00" style="max-height:300px"></div>

---

## งานรวม: สาธิต IoT App ตัวแรกของฉัน (ต่อ)

<div class="cols">
<div>
<div class="boss" style="font-size:.74em">
<b>ทำ:</b> สาธิต 3 นาทีต่อหน้าทั้งห้องตามลำดับ แล้ว <b>แก้สด 1 จุด</b> ที่โค้ชขอภายใน 2 นาที<br>
<b>ผ่านเมื่อ:</b> ครบสายต่อหน้าโค้ช Eva → broker → จอหน้างาน LIVE (reTerminal ที่โค้ชต่อให้ หรือ Emulator) และคำรับทราบกลับ ชี้ 3 จุดที่แก้เองได้ แก้สดสำเร็จภายใน 2 นาที และได้คะแนนอย่างน้อย <b>12 / 20</b>
</div>
</div>
<div class="c45">
<div class="tip" style="font-size:.7em">① ก่อนถึงคิว โชว์เพื่อน 1 คน 60 วินาที ② ตรวจจอตามหน้า "มาตรฐาน Smart HMI 13 ข้อ" ของคาบ 6 ③ เปิดไฟล์ไว้ที่บรรทัดที่จะชี้ ④ ระบบล่ม ดูป้าย SIM/LIVE/ขาด บอกว่าล่มตรงไหน แล้วสาธิตใหม่ได้ 1 ครั้งท้ายรอบ ⑤ reTerminal ไม่พร้อม สาธิตฝั่งจอบน Emulator โค้ชบอกวิธีให้คะแนนข้อ 1 หน้าห้อง ⑥ รอบนี้ทันราว 10 คน (สาธิต 3 นาที แก้สด 2 นาที) คนที่ไม่ทันคิว สาธิตต้นคาบ 9 ด้วยเกณฑ์เดียวกัน</div>
</div>
</div>

<div class="shot fit"><img src="img/steps/s08/s08-p32-field-screen.webp" alt="จอสนามตัวอย่างถังน้ำจาก Emulator (ภาพแทน ไม่ใช่งานของผู้เรียน)" style="max-height:300px"></div>

---

## เกณฑ์งานรวมใหญ่ (20 คะแนน)

| เกณฑ์ | 0 | 2 | 4 |
|---|---|---|---|
| **1. ทำงานครบสาย** | ไม่ต่อ หรือค่าจำลอง | LIVE แต่ขาดบางส่วน | LIVE เตือนเมื่อข้ามเกณฑ์ บอกข้อมูลขาด รับทราบกลับถึง Eva |
| **2. ตอบโจทย์คนหน้างาน** | ไม่เชื่อมกับโจทย์ DT | เชื่อมแต่ใช้คำของตัวอย่าง | คำของหน้างาน ผ่านทดสอบ 3 วินาที |
| **3. จอ Studio + ซื่อสัตย์ + ปลอดภัย** | ไม่มีป้ายสถานะ หรือมีรหัสในโค้ด | มี SIM/LIVE แต่จอไม่ได้มาจาก Studio | จอ Studio ป้ายครบ client id ไม่ซ้ำ ไม่มีรหัส < 255 ไบต์ |
| **4. อธิบายโค้ดได้** | อธิบายบรรทัดที่ส่งไม่ได้ | ชี้จุดที่แก้ได้ ตอบคำถามสุ่มไม่ได้ | ชี้ 3 จุดพร้อมเหตุผล ตอบคำถามสุ่ม 1 ข้อ |
| **5. แก้สดได้** | แก้ไม่ได้ | เกิน 2 นาที หรือต้องมีคนช่วย | แก้เองใน 2 นาที บอกผลก่อนส่ง |

<div class="dots">

**A** `read_field()` → ค่าที่ Eva อ่านขึ้นช่อง ระดับ บนจอ Eva และส่งออกไป (เกณฑ์ 1)

**B** `judge()` → ตัดสินป้ายและคำเตือนบนจอ reTerminal (เกณฑ์ 1 และ 2)

**C** `acknowledge()` → ปุ่ม รับทราบ ส่งคำตอบกลับถึง Eva (เกณฑ์ 1)

</div>

<div class="shot fit"><img src="img/steps/s08/s08-p33-three-points.webp" alt="จอ Eva (ซ้าย) ช่องระดับ อักษร A และจอ reTerminal (ขวา) คำตัดสิน อักษร B ปุ่มรับทราบ อักษร C" style="max-height:120px"></div>

---

## เกณฑ์งานรวมใหญ่ (20 คะแนน) (ต่อ)

<div class="cols" style="margin-top:.3em">
<div>
<div class="warn">ข้อ 4 กับข้อ 5 รวมกัน 8 คะแนน มากกว่าข้อ 1 ที่ดูแค่ว่าระบบทำงาน ทุกบรรทัดที่ส่งต้องอธิบายได้ ถ้าอธิบายบรรทัดที่ส่งไม่ได้ เกณฑ์ข้อ 4 ได้ 0</div>
<p style="font-size:.74em">ผ่านงานรวมใหญ่ ≥ 12 / 20 คิดเป็น 15% ของคะแนนรวม</p>
</div>
<div class="c40">
<div class="duo">
<figure><img src="img/steps/s08/s08-p02-eva-field.webp" alt="จอ Eva Kit อุปกรณ์ภาคสนาม ป้าย LIVE ส่งแล้ว 18 ครั้ง" style="max-height:260px"><figcaption>Eva Kit ของฉัน</figcaption></figure>
<figure><img src="img/steps/s07/s07-p30-ret-plain.webp" alt="จอ reTerminal ค่าจาก eva-00 ป้าย LIVE" style="max-height:260px"><figcaption>จอหน้างานของฉัน</figcaption></figure>
</div>
</div>
</div>

---

## ลองต่อเอง (ไม่บังคับ): งบ widget และความสามารถเพิ่มเติม

<div class="trio">
<figure><img src="img/ex/hmi-ai-machine-vibration.webp" alt="จอสุขภาพเครื่องจักรจาก AI"><figcaption><b>เพิ่มเติม A ผล Edge AI ขึ้นจอหน้างาน</b> Eva ส่งชื่อคลาสกับ % แบบ <code>poll_ai()</code> ของ <code>hmi-ai-machine-vibration</code> (Eva Kit เท่านั้น) ผ่านเมื่อจอหน้างานเปลี่ยนตามผล AI จริงบน Eva และมีสถานะ "ไม่แน่ใจ"</figcaption></figure>
<figure><img src="img/ex/modbus-tank-pump.webp" alt="จอสถานีสูบน้ำ Modbus"><figcaption><b>เพิ่มเติม B PLC บนจอเดียวกัน</b> เพิ่มค่าจาก PLC จำลองแบบ <a href="https://ide.bentoedge.com/?example=modbus-tank-pump" target="_blank"><code>modbus-tank-pump</code></a> 1 ค่า (ไม่มีขา Eva: PLC อ่านบนจอ reTerminal เท่านั้น ดูใน Emulator โปรไฟล์ reTerminal โค้ชสาธิตบนบอร์ด) ผ่านเมื่อจอเดียวมีทั้งค่า MQTT และ Modbus พร้อมป้ายบอกที่มา</figcaption></figure>
<figure><svg viewBox="0 0 300 170" role="img" aria-label="แถบนับ widget ใช้ไปเทียบงบ 32" style="width:100%;max-height:170px;background:#fff;border:1px solid #cfd8dc;border-radius:8px"><text x="150" y="40" font-size="18" text-anchor="middle" fill="#37474f">ใช้ไป n / งบ 32 (เพดาน 64)</text><rect x="20" y="62" width="260" height="26" rx="6" fill="#eceff1" stroke="#90a4ae" stroke-width="2"/><g><animate attributeName="opacity" dur="2.4s" repeatCount="indefinite" values="1;.4;1"/><rect x="20" y="62" width="180" height="26" rx="6" fill="#90a4ae"/></g><rect x="220" y="112" width="60" height="40" rx="6" fill="#ffebee" stroke="#c62828" stroke-width="2" stroke-dasharray="5 4"/><text x="205" y="137" font-size="14" text-anchor="end" fill="#c62828">มุมของปุ่ม Console</text></svg><figcaption><b>ลองต่อเอง งบ widget</b> เปิด <a href="https://ide.bentoedge.com/?example=aiot-s04-06-layout-budget" target="_blank"><code>aiot-s04-06-layout-budget</code></a> ใน Emulator ดูแถบที่นับว่าใช้ไปกี่ชิ้นจากงบ 32 แล้วลองวางชิ้นของเราในมุมขวาล่างที่จองไว้ให้ปุ่ม Console ดูว่าแตะได้ไหม</figcaption></figure>
</div>

<div class="credit">ภาพจาก BENTO Emulator ความสามารถเพิ่มเติมไม่นับระดับ ภาพขวาเป็นแผนภาพ ไม่ใช่ภาพจอ</div>

---

## สนามของฉัน: ทำให้ IoT App ผ่านภารกิจของหน้างาน

<div class="quest" style="font-size:.74em"><b class="lv">หน้างานของกลุ่ม</b> ให้ Scene ตรวจ IoT App ตัวแรกด้วยภารกิจ 1 ข้อ เช่น <code>first_fill</code> (ตัวอย่าง <code>tiny-tank</code>) หรือ <code>auto_fill</code> (ตัวอย่าง <code>hmi-farm-scene-mid</code> อ่านและรันใน Emulator เท่านั้น ผ่านเมื่อรันจาก Explorer ที่ความเร็ว x10)<br><b>ทำ:</b> ทำครบ 4 ขั้นกับ IoT App ของตัวเอง บน BENTO Emulator ที่ต่อ Scene ของกลุ่ม</div>

<div class="shot fit"><img src="img/steps/s08/s08-p35a-mission-header.webp" alt="แท็บภารกิจของ Scene (ภาพจากภารกิจของ tiny-tank)" style="max-height:300px"></div>

---

## สนามของฉัน: ต่อ Emulator เข้ากับ Scene ของกลุ่ม

<div class="play" style="grid-template-columns:54% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st-tech-1.webp" alt="สวิตช์แผงช่างบนแถบบนของ Scene เลข 1" style="max-height:500px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ใน <b>BENTO Scene</b> แถบบน เปิดสวิตช์ <b>แผงช่าง</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> แผง <b>ต่อบอร์ด</b> ขึ้นด้านซ้าย</div>
<!-- emu-ok: ภารกิจสนามของฉันรันบน Emulator ที่ต่อ Scene บนเครื่องเดียวกัน (โหมด 1) -->
<p style="font-size:.72em">โหมด 1: Scene กับ IDE อยู่เครื่องเดียวกัน บอร์ดจริงใช้โหมดนี้ไม่ได้<br>ก่อนเริ่ม: IDE เปิด <code>tiny-tank</code> แล้ว (หน้า "ซ้อมส่ง" ขั้น 5–6)</p></div>
</div>

---

## สนามของฉัน: ต่อ Emulator เข้ากับ Scene ของกลุ่ม (ต่อ 1)

<div class="play" style="grid-template-columns:52% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/course/s01-pair-ide.webp" alt="การ์ดเชื่อมต่อ BENTO Scene ใน IDE หลังจับคู่แล้ว เลข 1 ปุ่มตรวจการเชื่อมต่อ เลข 2 ชื่อ Scene ที่จับคู่และ PREFIX เลข 3 ปุ่มเปิดใน Scene" style="max-height:500px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ใน <b>BENTO Scene</b> และ <b>BENTO IDE</b> จับคู่หลังเปิดระบบนี้: ตั้ง <b>เครื่องนี้เท่านั้น</b> › กด <b>จับคู่ BENTO IDE</b> › ปล่อย <code>SCENE_IP</code> ว่าง (ขั้นเต็มอยู่ในคาบ 1 กิจกรรม 1 · เปิดระบบเดิมที่จับคู่ไว้แล้ว ข้ามได้ เปลี่ยนระบบต้องจับคู่ใหม่)</span></li>
<li><span>สลับไปหน้าต่าง <b>BENTO IDE</b> ที่เปิดตัวอย่างของกลุ่ม</span></li>
<li><span>ใน <b>BENTO IDE</b> ดูบรรทัด 1 ยังเป็น <code>SCENE_IP = ""</code> ไม่ต้องแก้</span></li>
<li><span>ใน <b>BENTO IDE</b> ไม่ต้องวาง 5 บรรทัดจาก Scene (5 บรรทัดใช้กับบอร์ดจริง)</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> การ์ด <b>เชื่อมต่อ BENTO Scene</b> ขึ้น <b>จับคู่กับ … แล้ว</b> และบรรทัด 1 ยังเป็น <code>SCENE_IP = ""</code></div>
</div>
</div>

---

## สนามของฉัน: ต่อ Emulator เข้ากับ Scene ของกลุ่ม (ต่อ 2)

<!-- emu-ok: ภารกิจสนามของฉันรันบน Emulator ที่ต่อ Scene บนเครื่องเดียวกัน (โหมด 1) -->
<div class="play" style="grid-template-columns:40% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st7-conn2.webp" alt="ปุ่ม ▶ รันบน Emulator เลข 5 ปุ่ม Allow เลข 6 รายชื่อบอร์ดใน Scene เลข 7" style="max-height:520px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4;font-size:.78em">
<li><span>ใน <b>BENTO IDE</b> เหนือช่องโค้ด กด <b>▶ Run on Emulator</b></span></li>
<li><span>ใน <b>Chrome</b> ถ้าถาม "Access other apps and services on this device" กด <b>Allow</b></span></li>
<li><span>สลับไป <b>BENTO Scene</b> แผง <b>ต่อบอร์ด</b> ดูหัวข้อ <b>บอร์ด</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ชื่อบอร์ดจาก Emulator ขึ้นใน Scene</div>
</div>
</div>

---

## สนามของฉัน: ให้ภารกิจตัดสิน

<div class="play" style="grid-template-columns:50% minmax(0,1fr)">
<div>
<div class="shot"><img src="img/steps/s08/s08-st-outline-1.webp" alt="แผง OUTLINE ใน IDE แถว on_first_fill เลข 1" style="max-height:250px"></div>
<div class="shot"><img src="img/steps/s08/s08-st-mission-23.webp" alt="แท็บภารกิจ เลข 2 ปุ่มเริ่ม เลข 3" style="max-height:250px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.78em">
<li><span>ใน <b>BENTO IDE</b> แผง <b>OUTLINE</b> ด้านขวา คลิก <code>on_first_fill()</code></span></li>
<li><span>ใน <b>BENTO Scene</b> แผงล่าง กดแท็บ <b>ภารกิจ</b></span></li>
<li><span>ใน <b>BENTO Scene</b> ที่ภารกิจของเรา กด <b>เริ่ม</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ผลตัดสิน (ผ่าน ไม่ผ่าน ยังตัดสินไม่ได้) พร้อมข้อที่ตรวจ ผลของภารกิจที่ยังไม่เคยเห็น โค้ชเฉลยบนจอ<br><b>ผ่านเมื่อ</b> เก็บภาพแท็บภารกิจ บอกเหตุผลได้ 1 บรรทัด และมี <code>on_&lt;id ของภารกิจ&gt;()</code> ที่เป็นของฉัน</div>
</div>
</div>

---

## สนามของฉัน: หน้าตาการ์ดภารกิจและแถวผล

<div class="shot fit"><img src="img/steps/s08/s08-p35b-mission-verdict.webp" alt="การ์ดภารกิจใน Scene อักษร A แถวผลตัดสิน อักษร B (ตัวอย่าง tiny-tank)" style="max-height:400px"></div>

<p style="font-size:.7em"><b>A</b> การ์ดภารกิจ <code>first_fill</code> คือสิ่งที่ Scene จะตรวจ <b>B</b> แถวผลบอกว่าโค้ด <code>on_&lt;id&gt;()</code> ของเราทำได้ไหม เช่น ไม่ผ่าน พร้อมข้อที่ไม่เกิด</p>

---

## สนามของฉัน: ทำให้ IoT App ผ่านภารกิจของหน้างาน (ต่อ)

<div class="cols">
<div style="font-size:.74em">

| เรื่อง | วันนี้ทำอะไร |
|---|---|
| สี่ขั้นทุกคาบ | ① ทายจากการ์ดภารกิจ ② คลิก `on_<id>()` ในแผง OUTLINE แล้วรันบน Emulator ที่ต่อ Scene ③ แก้ให้เป็นของฉัน ④ ให้ภารกิจตัดสิน ([สนามของฉัน](https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/MY_SCENE_th.md)) |
| ผสมจริง + จำลอง ขั้น A และ B | เขียน 2 บรรทัด ค่าที่ Eva ส่งเป็น **จริง** ค่าอื่นของระบบเป็น **จำลอง** ดูคอลัมน์ **ที่มา** ([ผสมจริง + จำลอง](https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/HYBRID_th.md)) |
| Design Thinking ขั้น Ideate | สิ่งที่ "ต้องมี" ใน MVP ไม่เกิน 3 อย่าง กับ "ไว้ทีหลัง" หลังสาธิตเติมคำติ 1 ข้อ และสิ่งที่จะเปลี่ยนก่อนคาบ 11 |
| แฟ้มหลักฐาน | ภาพจอ บรรทัดที่แก้ และคำอธิบาย 2 บรรทัด โค้ชเขียน "ไปต่อ 1 ข้อ" |

</div>
<div class="c40">
<div class="shot"><img src="img/steps/s08/s08-p41-myscene-result.webp" alt="ผลภารกิจ ผ่าน ครบทุกข้อ" style="max-height:150px"></div>
<div class="credit">ภาพจาก BENTO Scene ส่วนเครื่องจักรโรงงาน หน้าตาของผลที่ต้องส่ง</div>
</div>
</div>

---

<!-- clip:begin -->
## คลิปประจำสัปดาห์ที่ 8: คลิปลงมือ

<div class="clip"><b>โจทย์</b> IoT App ตัวแรกของคุณ: Eva Kit ส่งค่าอะไร จอ reTerminal บอกอะไรกับคนหน้างาน คุณเลือกไอเดียนี้จาก Crazy 8s เพราะอะไร และตอนต่อสองบอร์ดเข้าหากันติดตรงไหน ทำคลิป ยาวไม่เกิน 2:00 นาที แนะนำแนวตั้ง 9:16 (แนวนอนก็ได้) ส่งที่ space.bentoedge.com ส่งก่อนคาบ 9</div>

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
<div class="shot"><img src="img/guide/hmi-farm-3level-reterminal.webp" alt="จอ reTerminal ฟาร์ม อุณหภูมิตัวใหญ่ และป้ายสถานะการเชื่อมต่อ" style="max-height:250px;background:#fff"></div>
<div class="credit">ภาพตัวอย่าง: จอ reTerminal ที่แสดงค่าจากภาคสนาม</div>
</div>
</div>

<div class="tip"><b>เล่าครบ 4 เรื่องในการ์ดข้างบน</b><br>ห้ามมีรหัส Wi-Fi รหัสผ่าน หรือข้อมูลส่วนตัวของคนอื่น <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/clips/README_th.md" target="_blank">อ่านกติกาเต็ม</a></div>

---

<!-- clip:end -->

## การบ้าน: ดูวิดีโอ 2 เรื่อง แล้วตอบเรื่องละ 1 ข้อ

<div class="hw3">
<!-- video:yz4g87XapQ0 -->
<div class="vid">
<iframe width="208" height="117" src="https://www.youtube.com/embed/yz4g87XapQ0" title="Design Sprint Crazy 8s - Generate design ideas FAST" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>Design Sprint Crazy 8s - Generate design ideas FAST</b> ช่อง AJ&amp;Smart ราว 2 นาที <a href="https://www.youtube.com/watch?v=yz4g87XapQ0" target="_blank" rel="noopener">youtube.com/watch?v=yz4g87XapQ0</a></p>
<p><b>ดูแล้วตอบ:</b> ทำไมจับเวลาช่องละ 1 นาที แทนที่จะคิดให้ดีทีละไอเดีย และจากแปดไอเดียของเรา ข้อไหนตอบปัญหาผู้ใช้ได้ตรงที่สุด</p>
</div>
</div>
<!-- /video:yz4g87XapQ0 -->
<!-- video:-Yicg2TTMPs -->
<div class="vid">
<iframe width="208" height="117" src="https://www.youtube.com/embed/-Yicg2TTMPs" title="Understanding State Machines, Part 1: What Are They?" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>Understanding State Machines, Part 1: What Are They?</b> ช่อง MATLAB ราว 3 นาที <a href="https://www.youtube.com/watch?v=-Yicg2TTMPs" target="_blank" rel="noopener">youtube.com/watch?v=-Yicg2TTMPs</a></p>
<p><b>ดูแล้วตอบ:</b> จอของเรามีสถานะอะไรบ้าง และเหตุการณ์ไหนพาจากสถานะหนึ่งไปอีกสถานะ</p>
</div>
</div>
<!-- /video:-Yicg2TTMPs -->
</div>

<div class="tip" style="font-size:.7em"><b>คลิปสัปดาห์ที่ 8</b> ดูโจทย์ในหน้าก่อน ส่งก่อนคาบ 9 <b>ทบทวน 7 คาบ</b> ตอบคำถามข้อละหนึ่งประโยคท้ายใบงาน</div>

<!-- nopic-ok: การบ้าน -->

---

## สรุปท้ายคาบ (5 นาที)


**เขียนท้ายคาบ** s08 | กิจกรรม _ | มั่นใจ _/5 | งานรวม __/20 | ติด: ___ | ต่อไป: ___

**กฎหนึ่งบรรทัดของวันนี้**

<ul class="anim-in" style="font-size:.86em">
<li>ทำให้ <b>ครบสาย</b> ก่อน แล้วค่อยเพิ่มของ</li>
<li>จอ <b>อยู่ในสถานะเดียวเสมอ</b> SIM LIVE หรือ ขาด</li>
<li>ตัดสินที่เดียว <b>ไล่จากเข้มที่สุด</b></li>
<li>ตั้ง <b>งบ widget</b> ก่อนวาด ส่วนของเรา <b>เหนือเครื่องหมาย</b> Studio</li>
<li>ทุกบรรทัดที่ส่ง <b>อธิบายได้</b></li>
</ul>

<div class="coach" style="font-size:.74em">

**โค้ชสุ่มถาม 1 ข้อ** (1) `STALE_MS` ของเราเท่าไร ทำไม (2) ถ้าสลับลำดับ `if` ใน `judge()` อะไรพัง (3) คำรับทราบเดินทางผ่าน topic ไหน

</div>

<div class="cols"><div class="c45"><img src="img/steps/s08/s08-p39a-stale-rule.webp" alt="จอ reTerminal ป้ายขาด ค่าล่าสุดเมื่อ 13 วินาทีก่อน อักษร A ข้อมูลขาด ไปดูที่หน้างาน อักษร B" style="max-height:230px"></div><div>

<div class="dots">

**A** `STALE_MS` → เวลาที่ถือว่าค่าเก่าเกินไป เกินแล้วป้ายเป็น ขาด (ภาพ: ค่าล่าสุดเมื่อ 13 วินาทีก่อน)

**B** `judge()` → ตัดสินที่เดียว เช็กข้อมูลขาดก่อน จอจึงขึ้น ข้อมูลขาด ไปดูที่หน้างาน

</div>

</div></div>

---

## สรุปท้ายคาบ (5 นาที) (ต่อ)


<div class="goal" style="font-size:.76em">

**ก่อนคาบ 9**
- ☐ กด **บันทึก** (Save Project) ในแถบของ Studio ทั้งสองบอร์ด `s08_eva-<โต๊ะ>.zip` `s08_ret-<โต๊ะ>.zip` เก็บในเครื่องและที่เก็บออนไลน์ของตัวเอง
- ☐ ส่งคลิป "IoT App ตัวแรกของฉัน" ที่ space.bentoedge.com
- ☐ ใบงาน DT ขั้น Empathize Define Ideate ครบ
- ☐ BENTO Scene (ติดตั้งตั้งแต่คาบ 5) เปิดได้และเป็นรุ่นล่าสุด (วิธีตรวจ: หน้าถัดไป)
- ☐ ลบรหัสผ่านหรือ IP ที่เผลอพิมพ์ไว้ก่อนแชร์ เก็บบอร์ดในกล่อง ไม่ถอดชิ้นส่วน

</div>

<div class="shot fit"><img src="img/steps/s08/s08-p39b-save-project.webp" alt="ปุ่ม บันทึก ในแถบของ Studio" style="max-height:300px"></div>

---

## สรุปท้ายคาบ: ตรวจว่า BENTO Scene เป็นรุ่นล่าสุด

<div class="play sgl"><ol class="steps" style="counter-reset:st 0">
<li><span>ใน <b>BENTO Scene</b> แถบบน กด <b>ตั้งค่า</b></span></li>
<li><span>ใน <b>BENTO Scene</b> แถบซ้ายของหน้าต่าง กด <b>เกี่ยวกับ</b></span></li>
<li><span>ใน <b>BENTO Scene</b> ใต้ <b>เกี่ยวกับ</b> กด <b>อัปเดตซอฟต์แวร์</b></span></li>
<li><span>ใน <b>BENTO Scene</b> กด <b>ตรวจหาอัปเดต</b></span></li>
</ol></div>
<div class="sg c4">
<figure><img src="img/steps/s08/s08-st-upd-1.webp" alt="เลข 1 ปุ่ม ตั้งค่า บนแถบบน"><figcaption>เลข 1</figcaption></figure>
<figure><img src="img/steps/s08/s08-st-upd-2.webp" alt="เลข 2 เมนู เกี่ยวกับ"><figcaption>เลข 2</figcaption></figure>
<figure><img src="img/steps/s08/s08-st-upd-3.webp" alt="เลข 3 เมนู อัปเดตซอฟต์แวร์"><figcaption>เลข 3</figcaption></figure>
<figure><img src="img/steps/s08/s08-st-upd-4.webp" alt="เลข 4 ปุ่ม ตรวจหาอัปเดต"><figcaption>เลข 4: แถว รุ่นที่ใช้อยู่ และ สถานะ</figcaption></figure>
</div>

<div class="credit">ภาพจาก BENTO Scene 0.7.4 ถ้าสถานะบอกว่ามีรุ่นใหม่ ให้อัปเดตตามที่หน้าจอบอก</div>

---

<!-- _class: sec -->

# เจอกันในช่วงที่ 2

<div class="lead">คาบ 9: เปิด BENTO Scene เป็นหน้างานจำลอง แล้วจับคู่ reTerminal กับ Scene จนจอของสายขึ้น LIVE</div>

<!-- nopic-ok: หน้าปิด -->
