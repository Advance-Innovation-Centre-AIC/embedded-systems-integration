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
</style>

<!-- _class: cover -->
<!-- _paginate: false -->

![bg right:44% vertical contain](img/course/s00-thumb.webp)
![bg contain](img/ex/hmi-logistics-scene-basic.webp)

# คาบ 15 Demo Day

## สาธิต MVP 5 นาที ตอบคำถาม แล้วแก้โค้ดสด

> **ของพังกลางทาง บอกว่าพังตรงไหน แล้วสาธิตต่อ**

Embedded Systems Integration · คาบ 15 / 15

---

<!-- video:Cxl_3ANnE0A -->
## ดูวิดีโอ: Stephen Lead - how to give a kick-ass demo

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/Cxl_3ANnE0A" title="Stephen Lead - how to give a kick-ass demo" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>Stephen Lead - how to give a kick-ass demo</b><br>ช่อง Ignite Sydney · ราว 5 นาที<br><a href="https://www.youtube.com/watch?v=Cxl_3ANnE0A" target="_blank" rel="noopener">youtube.com/watch?v=Cxl_3ANnE0A</a></p>
<p><b>ดูอะไร:</b> ดูว่าการสาธิตที่ดีเล่าเรื่องจากปัญหาของผู้ใช้ ไม่ใช่ไล่ฟีเจอร์</p>
<p><b>ดูแล้วตอบ:</b> ใน 5 นาทีของเรา ภาพแรกที่กรรมการเห็นคืออะไร และมันบอกปัญหาของใครชัดพอไหม</p>
</div>
</div>

---

<!-- /video:Cxl_3ANnE0A -->

## วันนี้จะทำอะไร: ซ้อมสาธิตให้ครบเกณฑ์ 5 นาที

<style scoped>table{font-size:.66em} td,th{padding:1px 8px} td img{height:46px !important}</style>

| ภาพ | วันนี้ทำอะไร | ใช้จริงที่ไหน |
|---|---|---|
| <img src="img/course/s00-thumb.webp" alt="BENTO Scene เปิดชุดระบบ" style="filter:none"> | **กิจกรรม 1 ตั้งโต๊ะ 30 วินาที** · เปิด <code>hmi-logistics-scene-basic</code> ใน Emulator กับ Scene | ช่างเปิดเครื่องที่หน้างานให้พร้อมก่อนผู้จัดการมาดู |
| <img src="img/guide/fnd_pubsub_th.svg" alt="ผังใครส่ง ใครรับ ผ่านโบรกเกอร์" style="background:#fff;filter:none"> | **กิจกรรม 2 เล่าปัญหาและทางแก้ 1 นาที** · ชี้ผัง 4 ชิ้น เล่าจากห้องแช่แข็งของ <code>hmi-logistics-scene-basic</code> | ผู้จัดการคลังต้องรู้ว่าระบบช่วยใคร ก่อนตัดสินใจใช้ |
| <img src="img/course/s15-man-trap-unchanged.webp" alt="แท็บภารกิจของ Scene ขึ้น Pass ภารกิจ Person trapped in a freezer" style="filter:none"> | **กิจกรรม 3 สาธิตสดครบเส้นทาง** · ซ้อมกับภารกิจ <code>man_trap</code> ที่ Scene ตัดสินว่าผ่าน | คนติดในห้องแช่แข็ง ระบบต้องเตือนทุกครั้ง |
| <img src="img/ex/aiot-s12-05-hmi-survives-offline.webp" alt="จอตัวอย่าง aiot-s12-05 ขณะเน็ตหลุด" style="filter:none"> | **กิจกรรม 4 ถอดเน็ตให้จอบอกออฟไลน์** · <code>aiot-s12-05-hmi-survives-offline</code> | เน็ตโรงงานหลุดตอนดึก จอหน้างานต้องบอกว่าค่าไม่สด |
| <img src="img/course/s15-man-trap-edit.webp" alt="แท็บภารกิจของ Scene ขึ้น Fail เพราะชื่อคำเตือนผิด" style="filter:none"> | **งานรวม ตอบคำถามและแก้สด** · ซ้อมแก้ <code>man_trap_FZ2</code> เป็น <code>man_trap_FZ3</code> (บรรทัด 554) แล้วแก้กลับ | ชื่อเตือนผิดตัวเดียว ระบบเฝ้าระวังก็มองไม่เห็นเหตุ |
| <img src="img/ex/hmi-ev-scene-pro.webp" alt="จอ hmi-ev-scene-pro ภาพรวมลานจอดรถไฟฟ้า" style="filter:none"> | **ไม่บังคับ ดูหลายไซต์ในภาพเดียว** · <code>hmi-farm-scene-pro</code> <code>hmi-logistics-scene-pro</code> <code>hmi-ev-scene-pro</code> (อ่านใน Emulator) | สำนักงานใหญ่เห็นสามไซต์ในภาพรวมเดียว |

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

<div class="credit">ภารกิจจาก BENTO Scene 0.7.3 (หน้าจอภาษาอังกฤษ) ที่โค้ชรันใน Emulator · reTerminal โค้ชสาธิต ไม่มีบอร์ดใช้ Emulator · ใบงาน sessions/s15-demo-day/README.md</div>

---

## เริ่มตรงไหนดี เลือกประตูที่ถนัด

<div class="trio anim-in">
<figure><img src="img/ex/hmi-logistics-scene-basic.webp" alt="จอ MVP ที่จะสาธิต"><figcaption style="font-size:.8em"><b>ลงมือก่อน</b> ซ้อมสาธิตกับเพื่อน 1 รอบ จับเวลา 5:00</figcaption></figure>
<figure>
<svg viewBox="0 0 400 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="width:100%;max-height:300px;background:#fff;border-radius:8px;border:1px solid #cfd8dc" role="img" aria-label="ห้าขั้นของการสาธิต 5 นาที">
<g font-size="15" font-weight="700" fill="#fff">
<rect x="20" y="30" width="360" height="40" rx="8" fill="#546e7a"/><text x="34" y="56">① ปัญหาและผู้ใช้ · 0:30</text>
<rect x="20" y="78" width="360" height="40" rx="8" fill="#5e35b1"/><text x="34" y="104">② ผังข้อมูล 4 ชิ้น · 0:30</text>
<rect x="20" y="126" width="360" height="40" rx="8" fill="#124e78"/><text x="34" y="152">③ สาธิตสด · 2:30</text>
<rect x="20" y="174" width="360" height="40" rx="8" fill="#ef6c00"/><text x="34" y="200">④ ผู้ใช้สอนอะไร · 1:00</text>
<rect x="20" y="222" width="360" height="40" rx="8" fill="#2e7d32"/><text x="34" y="248">⑤ ของที่ฉันทำเอง · 0:30</text>
</g>
</svg>
<figcaption style="font-size:.8em"><b>อ่านหลักก่อน</b> อ่านลำดับ ① ถึง ⑤ ในภาพนี้ก่อน แล้วค่อยเริ่มกิจกรรม 1</figcaption></figure>
<figure><img src="img/course/s00-thumb.webp" alt="BENTO Scene เปิดครั้งแรก ธีมมืด"><figcaption style="font-size:.8em"><b>ดูตัวอย่างก่อน</b> จอนี้ตอบคำถามอะไรให้คนหน้างาน พูดให้กรรมการฟังได้ใน 1 ประโยค</figcaption></figure>
</div>

<div class="tip">ก่อนขึ้นเวที: อธิบาย 3 บรรทัดสำคัญของตัวเองให้ได้ กรรมการจะชี้บรรทัดแล้วถามว่าทำอะไร</div>

<div class="no">ตื่นเต้นได้ เป็นเรื่องปกติ · ติดแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย</div>

---

## ของพังกลางทางได้ ขอให้จอบอกได้ว่าพังตรงไหน

<div class="trio anim-in">
<figure><img src="img/ex/hmi-security-scene-basic.webp" alt="จอขึ้นป้าย SIM NO BROKER"><figcaption style="font-size:.76em"><b>Wi-Fi ห้องล่ม</b> ป้าย SIM สีเหลือง สาธิตตรรกะต่อได้ · <code>hmi-security-scene-basic</code></figcaption></figure>
<figure><img src="img/course/app-stale.webp" alt="แอปขึ้นขาดการติดต่อ ค่าเก่า"><figcaption style="font-size:.76em"><b>Eva Kit เงียบ</b> มือถือบอก "ขาดการติดต่อ"</figcaption></figure>
<figure><img src="img/ex/aiot-s12-03-reconnect-backoff.webp" alt="ถอยห่างแล้วรีเซ็ต"><figcaption style="font-size:.76em"><b>broker กลับมา</b> ต่อใหม่เอง ระยะรอรีเซ็ต · <code>aiot-s12-03-reconnect-backoff</code></figcaption></figure>
</div>

<div class="rule" style="font-size:1em">วันนี้ไม่มีเรื่องใหม่ เป็นวันโชว์ของที่ทำมาทั้งช่วง · ทำตามลำดับที่ซ้อมในคาบ 14 · สิ่งที่ผู้ใช้สอนในคาบ 13 เอามาเล่าในกิจกรรม 4</div>

<div class="credit">ภาพจาก BENTO Emulator และแม่แบบ Mobile App ของคอร์ส</div>

---

## ช่องละ 8 นาที: ตัดที่ 5:00 ไม่ต่อเวลา

<div class="fig">
<svg viewBox="0 0 1100 270" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:320px" role="img" aria-label="ช่อง 8 นาที สาธิต 5 นาที กริ่งที่ 4 นาที ตัดที่ 5 นาที ถามตอบและแก้สด 2 นาทีครึ่ง เปลี่ยนคนครึ่งนาที">
<rect x="60" y="70" width="612" height="56" rx="10" fill="#124e78"/>
<rect x="673" y="70" width="306" height="56" rx="10" fill="#c62828"/>
<rect x="980" y="70" width="60" height="56" rx="10" fill="#37474f"/>
<g font-size="19" font-weight="700" fill="#fff" text-anchor="middle"><text x="366" y="105">สาธิต 5:00</text><text x="826" y="105">ถามตอบ + แก้สด 2:30</text></g>
<text x="1010" y="104" font-size="13" font-weight="700" fill="#fff" text-anchor="middle">เปลี่ยน</text>
<g font-size="15" fill="#546e7a" text-anchor="middle"><text x="60" y="150">0:00</text><text x="550" y="150">4:00</text><text x="673" y="150">5:00</text><text x="979" y="150">7:30</text></g>
<g><path d="M538 52 q12 -22 24 0 v6 h-24z" fill="#f9a825"/><circle cx="550" cy="62" r="3" fill="#f9a825"/><text x="550" y="34" font-size="15" font-weight="700" fill="#e65100" text-anchor="middle">กริ่ง</text></g>
<g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;0;1;0;0" keyTimes="0;0.5;0.51;0.53;0.55;0.57;1"/><circle cx="550" cy="50" r="26" fill="none" stroke="#f9a825" stroke-width="4"/></g>
<path d="M673 40 V136" stroke="#c62828" stroke-width="5"/><text x="690" y="44" font-size="15" font-weight="700" fill="#c62828">ตัด</text>
<g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.625;0.63;0.93;0.9375;1"/><rect x="690" y="176" width="300" height="40" rx="10" fill="#e3f2fd" stroke="#1e88e5" stroke-width="2"/><text x="840" y="202" font-size="15" font-weight="700" fill="#1565c0" text-anchor="middle">คนถัดไปต่อบอร์ดระหว่างนี้</text></g>
<g font-size="20" font-weight="700">
<text x="60" y="244" fill="#124e78">กำลังสาธิต: ปัญหา → ผัง → สาธิตสด → ผู้ใช้ → ของที่ฉันทำเอง<animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="1;1;0;0" keyTimes="0;0.5;0.505;1"/></text>
<text x="60" y="244" fill="#e65100" opacity="0">กริ่ง: เหลือ 1 นาที ข้ามไปสาธิตสดถ้ายังไม่ถึง<animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.5;0.505;0.62;0.625;1"/></text>
<text x="60" y="244" fill="#c62828" opacity="0">ตัด · ฟังคำถามให้จบ ตอบด้วยคำของตัวเอง แก้สด 1 จุด<animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.625;0.63;0.93;0.9375;1"/></text>
<text x="60" y="244" fill="#37474f" opacity="0">เปลี่ยนคน · เริ่มพูดภายใน 30 วินาที<animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.9375;0.94;1"/></text>
</g>
<g><animateMotion dur="16s" repeatCount="indefinite" path="M0 0 H980" keyPoints="0;1" keyTimes="0;1" calcMode="linear"/><path d="M60 60 V136" stroke="#ffd54f" stroke-width="4"/><path d="M52 58 h16 l-8 10z" fill="#ffd54f"/></g>
</svg>
</div>

สาธิต 5 นาที กริ่งดังที่ 4:00 และตัดที่ 5:00 จากนั้นถามตอบและแก้สด 2:30 แล้วเปลี่ยนคนอีกครึ่งนาที

<div class="credit">กรรมการ: โค้ช + แขกจากหน้างาน (ถ้ามี) · คะแนนใช้ค่าเฉลี่ย · ใบให้คะแนน project/DEMO_DAY_SCORESHEET_th.md</div>

---

## ③ สาธิตสด: กรรมการต้องเห็นครบ 5 ขั้น (+ ระดับ 2)

<div class="trio anim-in">
<figure><img src="img/ex/hmi-logistics-scene-basic.webp" alt="จอปกติ ทุกห้องปกติ" style="max-height:175px"><figcaption style="font-size:.72em"><b>1 ปกติ</b> จอหน้างานเขียว</figcaption></figure>
<figure><img src="img/course/app-danger.webp" alt="แถบแดงอันตราย" style="max-height:175px"><figcaption style="font-size:.72em"><b>2 เกิดเหตุ</b> จอเตือน</figcaption></figure>
<figure><img src="img/ex/aiot-s12-02-confirm-n.webp" alt="ค่ากระโดดวูบเดียว ยืนยัน 3 รอบยังไม่เตือน" style="max-height:175px"><figcaption style="font-size:.72em"><b>3 ไม่ควรเตือน</b> ค่าวูบเดียว ไม่เตือน</figcaption></figure>
<figure><img src="img/course/app-template-demo.webp" alt="มือถือเห็นค่าเดียวกัน" style="max-height:175px"><figcaption style="font-size:.72em"><b>4 มือถือ</b> เห็นค่าเดียวกัน</figcaption></figure>
<figure><img src="img/course/app-acked.webp" alt="สั่งกลับแล้วบอร์ดตอบรับ" style="max-height:175px"><figcaption style="font-size:.72em"><b>5 สั่งกลับ</b> รับทราบแล้วบอร์ดตอบรับ</figcaption></figure>
<figure><img src="img/ex/aiot-s12-05-hmi-survives-offline.webp" alt="จอรอดเน็ตหลุด" style="max-height:175px"><figcaption style="font-size:.72em"><b>ระดับ 2</b> ถอดเน็ต จอบอกออฟไลน์ ต่อกลับเอง</figcaption></figure>
</div>

<div class="tip">ซ้อมเส้นทางนี้กับ <code>hmi-logistics-scene-basic</code> ภารกิจ <code>man_trap</code> (Scene ตัดสินผ่าน) · ไม่มีบอร์ด ใช้ BENTO Emulator แทน Eva Kit และ reTerminal</div>

<div class="no">มือถือทางสะพานอ่านอย่างเดียว คำสั่ง (รับทราบ) ส่งจากแอปโหมด scene บนโน้ตบุ๊ก Scene หรือจากจอ reTerminal</div>

<div class="credit">ภาพจาก BENTO Emulator และแม่แบบ Mobile App · ใช้คลิปสำรองแทนได้บางช่วง แต่ต้องบอกว่าช่วงไหน</div>

---

<!-- _class: sec -->

<div class="when">0:10 – 2:04 · กิจกรรมของวันนี้คือเช็กลิสต์การสาธิต</div>

# กิจกรรมของวันนี้

<div class="flow"><b>กิจกรรม 1<br>ตั้งโต๊ะ 30 วินาที</b><i>→</i><b>กิจกรรม 2<br>ปัญหา + ทางแก้ 1:00</b><i>→</i><b>กิจกรรม 3<br>สาธิตสดครบเส้นทาง</b><i>→</i><b>กิจกรรม 4<br>เสถียร + ผู้ใช้สอน</b><i>→</i><b>งานรวม<br>ถามตอบ + แก้สด</b></div>

<div class="lead">กรรมการติ๊กในใบให้คะแนน · กิจกรรมที่ผ่านคือระดับของวันนี้ (0–5)</div>

<div class="budget"><span>สไลด์ไม่เกิน <b>3 หน้า</b></span><span>ไฟล์ล่าสุดเปิดใน <b>BENTO IDE</b> + <b>v_ok</b></span><span>คลิปสำรอง <b>ในเครื่อง</b></span></div>

---

## กิจกรรม 1 ตั้งโต๊ะใน 30 วินาที

<div class="play">
<div>
<div class="trio">
<figure><img src="img/course/s10-pos-board-connected.webp" alt="แผงต่อบอร์ดของ Scene ขึ้นชื่อบอร์ดและคำว่า Connected" style="max-height:170px"><figcaption style="font-size:.7em">แผง <b>ต่อบอร์ด</b> ของ Scene (ภาพจาก <code>hmi-pos-scene-basic</code>)</figcaption></figure>
<figure><img src="img/ex/hmi-logistics-scene-basic.webp" alt="จอ HMI ของ hmi-logistics-scene-basic" style="max-height:170px"><figcaption style="font-size:.7em">จอ HMI <code>hmi-logistics-scene-basic</code> · reTerminal โค้ชสาธิต</figcaption></figure>
<figure><img src="img/course/app-template-demo.webp" alt="มือถือ" style="max-height:170px"><figcaption style="font-size:.7em">มือถือ ใต้กล้องเอกสาร</figcaption></figure>
</div>
<div class="credit">ภาพจาก BENTO Scene 0.7.3, BENTO Emulator และแม่แบบ Mobile App</div>
</div>
<div>
<ol class="steps">
<li><span>ต่อจอโน้ตบุ๊กเข้าโปรเจกเตอร์</span></li>
<li><span>เปิด Scene ที่ระบบของสายเรา (ถ้ายังไม่ใช่ กด <b>เปลี่ยนระบบ</b> แล้วเลือก)</span></li>
<li><span>เปิดจอ HMI ของ MVP ใน BENTO Emulator (หรือบน Eva Kit) ให้กรรมการเห็น</span></li>
<li><span>เปิดหน้าจอมือถือให้กรรมการเห็น (วางใต้กล้องเอกสาร)</span></li>
<li><span>บอกชื่อสายและ PREFIX (อ่านจากช่อง <b>คำนำหน้าหัวข้อ</b> ในแผงต่อบอร์ดของ Scene)</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> แผง <b>ต่อบอร์ด</b> ขึ้นชื่อบอร์ดของเรากับคำว่า <b>Connected</b> · <b>ผ่านเมื่อ</b> เริ่มพูดประโยคแรกภายใน 30 วินาทีหลังคนก่อนหน้าจบ</div>
</div>
</div>

<div class="tip"><b>ไม่มีบอร์ด</b> ใช้ BENTO Emulator ได้ครบทุกข้อ · reTerminal โค้ชสาธิตถ้าบอร์ดพร้อม ไม่มีก็เปิดจอเดียวกันใน Emulator · โปรเจกเตอร์ไม่ติด สาธิตที่โต๊ะกรรมการ · ซ้อมตั้งโต๊ะตอนพัก</div>

---

## กิจกรรม 2 เล่าปัญหาและทางแก้ใน 1 นาที

<div class="play">
<div>
<div class="duo">
<figure><img src="img/guide/w7_35_track_shop.webp" alt="Scene ศูนย์กระจายสินค้าห้องเย็น"><figcaption>หน้างานของเรา: ใครเดือดร้อนอะไร</figcaption></figure>
<figure><img src="img/guide/fnd_pubsub_th.svg" alt="ผังใครส่ง ใครรับ ผ่านโบรกเกอร์" style="background:#fff"><figcaption>ผัง 4 ชิ้น: ชี้ว่าข้อมูลวิ่งทางไหน</figcaption></figure>
</div>
<div class="credit">ภาพจาก BENTO Scene · คู่มือ BENTO Scene พื้นฐานที่ 2</div>
</div>
<div>
<ol class="steps">
<li><span>เปิดสไลด์หน้า "ปัญหาและผู้ใช้" แล้วพูด 1 ประโยค จากบันทึก Empathize</span></li>
<li><span>เปิดสไลด์หน้า "ผังข้อมูล 4 ชิ้น" แล้วชี้ว่าข้อมูลวิ่งทางไหน</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> กรรมการพยักหน้าตามผัง: ผู้ใช้ → ข้อมูลวิ่งทางไหน → ใครเตือน · <b>ผ่านเมื่อ</b> จบภายใน 1:00 และพูดถึง<b>ผู้ใช้ก่อน</b>พูดถึงบอร์ด</div>
<div class="tip"><b>ไม่ต้องใช้บอร์ด</b> · ตัวอย่างเล่า: ห้องแช่แข็งของ <code>hmi-logistics-scene-basic</code> ① เริ่มว่า "<b>บทบาทผู้ใช้</b> เสีย <b>อะไร</b> เพราะ <b>อะไร</b>" ② ใช้ POV จาก DT ขั้น 2 ③ อ่านจากการ์ดได้</div>
</div>
</div>

---

## กิจกรรม 3 สาธิตสดครบเส้นทาง

<div class="play">
<div>
<div class="duo">
<figure><img src="img/course/s15-man-trap-unchanged.webp" alt="แท็บภารกิจของ Scene ขึ้น Pass every check held in 0.1 s ภารกิจ Person trapped in a freezer" style="filter:none"><figcaption>ซ้อมกับ <code>hmi-logistics-scene-basic</code> ภารกิจ <code>man_trap</code>: Scene ตัดสิน <b>ผ่าน</b></figcaption></figure>
<figure><img src="img/course/app-template-demo.webp" alt="มือถือเห็นค่าเดียวกัน"><figcaption>มือถือเห็นค่าเดียวกัน</figcaption></figure>
</div>
<div class="credit">ภาพภารกิจจาก BENTO Scene 0.7.3 (หน้าจอภาษาอังกฤษ) ที่โค้ชรันใน Emulator · ภาพมือถือจากแม่แบบ Mobile App</div>
</div>
<div>
<ol class="steps">
<li><span>เริ่มจากตอนปกติ ให้เห็นจอเขียว</span></li>
<li><span>ทำให้เกิดเหตุ (จอเตือน)</span></li>
<li><span>ทำกรณี "ไม่ควรเตือน" ให้เห็นว่าจอไม่เตือน</span></li>
<li><span>ชี้ให้ดูมือถือเห็นค่าเดียวกัน</span></li>
<li><span>กดรับทราบจากแอปบนโน้ตบุ๊ก Scene หรือจอ reTerminal (ถ้าบอร์ดพร้อม โค้ชสาธิต) แล้วบอร์ดตอบรับ</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ครบ 5 ขั้น · ตัวซ้อม <code>man_trap</code> การ์ดภารกิจขึ้น <b>ผ่าน</b> ตามภาพ · <b>ผ่านเมื่อ</b> กรรมการเห็นครบ 5 ขั้น (คลิปสำรองแทนได้บางช่วง ต้องบอกว่าช่วงไหน)</div>
</div>
</div>

<div class="tip"><b>ไม่มีบอร์ด</b> ทำทั้ง 5 ขั้นบน BENTO Emulator กับ Scene · Eva Kit ไม่ส่ง ใช้ลูกบิดหรือค่าจำลองแล้วบอกกรรมการ · ของพัง พูดว่าเกิดอะไร แล้วชี้ป้ายบนจอที่บอก หรือสลับไปโหมด SIM</div>

---

## กิจกรรม 4 ถอดเน็ตให้เห็นว่าระบบรอด และเล่าสิ่งที่ผู้ใช้สอน

<div class="play">
<div>
<div class="duo">
<figure><img src="img/ex/aiot-s12-05-hmi-survives-offline.webp" alt="จอตัวอย่าง aiot-s12-05 รอดเน็ตหลุด"><figcaption><code>aiot-s12-05-hmi-survives-offline</code></figcaption></figure>
<figure><img src="img/course/app-stale.webp" alt="แอปบอกขาดการติดต่อ"><figcaption>มือถือบอก "ขาดการติดต่อ"</figcaption></figure>
</div>
<div class="credit">ภาพจาก BENTO Emulator และแม่แบบ Mobile App</div>
</div>
<div>
<ol class="steps">
<li><span>ถอดเน็ตหรือปิด Scene</span></li>
<li><span>ชี้ป้ายบนจอที่บอกออฟไลน์ (ตัวอย่างใช้ป้าย <code>net: offline</code> บรรทัด 155)</span></li>
<li><span>รอให้ต่อกลับเอง แล้วบอกกรรมการว่าเห็นอะไรเปลี่ยน</span></li>
<li><span>เล่า 1 อย่างที่ผู้ทดสอบทำไม่ได้ และสิ่งที่แก้แล้ว</span></li>
<li><span>บอกของที่ฉันทำเอง 3 อย่าง พร้อมชี้ในโค้ด</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอบอกออฟไลน์ ไม่ค้าง (ตัวอย่างนับ <code>ส่งไม่ออก:</code> บรรทัด 158 ถ้าต่อกลับได้ป้ายเป็น <code>net: online</code> บรรทัด 152) · <b>ผ่านเมื่อ</b> ครบ 5 ข้อ และสาธิตทั้งหมดจบภายใน 5:00</div>
</div>
</div>

<div class="tip"><b>ไม่มีบอร์ด</b> เปิด <code>aiot-s12-05-hmi-survives-offline</code> ใน BENTO Emulator แล้วอ่านบรรทัด 111–113 และ 150–156 ว่าป้ายเปลี่ยนเมื่อไร โค้ชเฉลยสิ่งที่ Emulator แสดงบนจอ · ใช้ได้กับ Eva Kit · ของพังกู้ไม่ทัน เปิดคลิปสำรอง</div>

---

## งานรวม (ระดับ 5) ตอบคำถามและแก้สด

<div class="cols">
<div class="c55">
<div class="shot"><img src="img/guide/ide_export_ide_th_03_editor_main_py.webp" alt="BENTO IDE เปิดไฟล์ main.py พร้อม TERMINAL ด้านล่าง" style="max-height:250px"></div>
<div class="credit">ภาพจาก BENTO IDE · เปิดไฟล์ล่าสุดไว้ก่อนถึงคิว</div>
<div class="boss"><b>ควรเห็น</b> ผลบนจอเปลี่ยนตามที่แก้ · <b>ไม่มีบอร์ด</b> รันบน Emulator · <b>ผ่านเมื่อ</b> ตอบคำถามโค้ดด้วยคำของตัวเอง และแก้ตามที่กรรมการขอ รันแล้วเห็นผลภายใน 2 นาที</div>
</div>
<div>
<div class="anim-in" style="font-size:.78em">
<p><b>แก้สดที่อาจได้</b> เปลี่ยนเกณฑ์เตือน · ข้อความเตือนบนจอ · เพิ่ม field ใน payload ให้มือถือแสดง · จำนวนรอบยืนยัน</p>
<p><b>คำถามที่อาจได้</b> ข้อความนี้วิ่งผ่าน topic อะไร · เน็ตหลุดตรงนี้จะเกิดอะไร · client id คืออะไร ทำไมต้องไม่ซ้ำ · บรรทัดไหนกันเตือนผิด · ผู้ใช้บอกอะไรที่ทำให้แก้</p>
</div>
<ol class="steps" style="font-size:.78em"><li><span>ฟังคำถามให้จบ แล้วตอบด้วยคำของตัวเอง</span></li><li><span>แก้ 1 จุดตามที่กรรมการขอ แล้วรัน (<b>Run on Emulator</b> หรือ <b>Program to Device</b>)</span></li><li><span>อ่านผลที่ขึ้นบนจอ แล้วอธิบายว่าที่เห็นตรงกับที่แก้อย่างไร</span></li></ol>
<div class="think" style="font-size:.78em">กรรมการไม่ได้รอดูระบบที่สมบูรณ์ อยากเห็นว่าคุณเข้าใจโค้ดของตัวเอง ฟังคำถามให้จบก่อนตอบ</div>
</div>
</div>

---

## ซ้อมแก้สด 2 นาที: ทำให้ภารกิจไม่ผ่าน แล้วแก้กลับ

<div class="play">
<div>
<div class="duo">
<figure><img src="img/course/s15-man-trap-unchanged.webp" alt="แท็บภารกิจของ Scene ขึ้น Pass every check held in 0.1 s ภารกิจ Person trapped in a freezer" style="filter:none"><figcaption>ข้อ 3 ยังไม่แก้ → <b>ผ่าน</b></figcaption></figure>
<figure><img src="img/course/s15-man-trap-edit.webp" alt="แท็บภารกิจของ Scene ขึ้น Fail step 1 board reports the alarm man_trap_FZ2 did not happen within 5 s และ Values then gateway.status.alarms has man_trap_FZ2 เป็น false" style="filter:none"><figcaption>ข้อ 5 แก้ชื่อ 1 ตัว → <b>ไม่ผ่าน</b></figcaption></figure>
</div>
<div class="credit">ภาพจาก BENTO Scene 0.7.3 (หน้าจอภาษาอังกฤษ) · โค้ชรัน <code>hmi-logistics-scene-basic</code> ใน Emulator · Fail = ไม่ผ่าน · Values then = ค่าตอนตัดสิน</div>
</div>
<div>
<ol class="steps" style="font-size:.86em">
<li><span>ใน IDE เปิด <code>hmi-logistics-scene-basic</code> กด <b>Open in Python</b></span></li>
<li><span>ที่ Scene เลือกระบบห้องเย็น คัดลอกกล่อง 5 บรรทัด วางทับบรรทัด 1–6 กด <b>Run on Emulator</b></span></li>
<li><span>ที่ Scene แท็บ <b>ภารกิจ</b> เลือก <code>man_trap</code> กด <b>เริ่ม</b></span></li>
<li><span>แก้บรรทัด 554 <code>a.append("man_trap_FZ2")</code> เป็น <code>man_trap_FZ3</code> กด <b>Run on Emulator</b> แล้ว <b>เริ่ม</b> ภารกิจใหม่</span></li>
<li><span>แก้กลับเป็น <code>man_trap_FZ2</code> รันและเริ่มอีกรอบ</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ข้อ 3 การ์ดขึ้น <b>ผ่าน</b> · ข้อ 4 ขึ้น <b>ไม่ผ่าน</b> ข้อ 1 และค่าตอนตัดสินบอกว่าไม่มี <code>man_trap_FZ2</code> · ข้อ 5 เป็นโค้ดเดิม ควรได้ผลเหมือนข้อ 3 <b>ไม่มีบอร์ด</b> ใช้ Emulator ได้ครบ</div>
</div>
</div>

<div class="tip">คาบ 10 เราแก้ชื่อคำเตือน 1 ตัวอักษรให้ภารกิจไม่ผ่านมาแล้ว (กิจกรรม 1 ตอน 3/3 กับ <code>hmi-pos-scene-basic</code>) วันนี้ซ้อมวิธีเดียวกันเป็นแก้สดจับเวลา 2 นาที บนจอของสายเรา</div>

---

## เลือกตัวซ้อมของสายเรา (ผลที่โค้ชรันจริงใน Emulator)

<style scoped>table{font-size:.72em} td,th{padding:2px 8px}</style>

| สาย | ตัวอย่าง (basic) | ภารกิจ | ผลที่โค้ชรัน |
|---|---|---|---|
| ห้องเย็น | `hmi-logistics-scene-basic` | `man_trap` | ผ่าน · แก้ `man_trap_FZ2`→`man_trap_FZ3` ไม่ผ่าน |
| ร้านค้า | `hmi-pos-scene-basic` | `fridge_door` | ผ่าน · แก้ `fridge_door_open`→`fridge_door_opn` ไม่ผ่าน |
| โรงงาน | `hmi-industry-scene-basic` (อ่านใน Emulator: เปิดด้วยลิงก์) | `air_low` | ผ่าน · แก้ `air_low`→`air_lo` ไม่ผ่าน |
| อาคาร | `hmi-building-scene-basic` | `server_room_hot` | ผ่าน · แก้ `srv_temp_high`→`srv_temp_hi` ไม่ผ่าน |
| อาคาร | `hmi-building-scene-basic` | `meter_comm` | ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 |
| พลังงาน | `hmi-energy-scene-basic` | `overvoltage` | ผ่าน · แก้ `grid_overvoltage`→`grid_overvolt` ไม่ผ่าน |
| พลังงาน | `hmi-energy-scene-basic` | `sec_retained` | ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 |
| เมือง | `hmi-city-ops-scene-basic` | `ambulance_route` | ผ่าน · แก้ `{"route":`→`{"rte":` ไม่ผ่าน |
| ความปลอดภัย | `hmi-security-scene-basic` | `supervisory` | ผ่าน (ไม่มีผลแก้ชื่อ) |
| ผู้สูงอายุ | `hmi-elder-care-scene-basic` | `med_cabinet` | ผ่าน (ไม่มีผลแก้ชื่อ) |

<div class="tip">ภารกิจอื่นและตัวอย่างระดับ mid และ pro โค้ชเฉลยบนจอ ห้ามบอกว่าผ่านหรือไม่ผ่านล่วงหน้า · ค้นชื่อที่จะแก้ด้วย Ctrl+F</div>

---

## เกณฑ์ 100 คะแนน: อธิบายได้และแก้สดได้รวม 40 คะแนน

<style scoped>table{font-size:.64em} td,th{padding:1px 8px}</style>

| หมวด | เต็ม | กรรมการให้เต็มเมื่อเห็น | คุณทำให้เห็นอย่างไร |
|---|---|---|---|
| อธิบายได้ | 20 | อธิบายเส้นทางข้อมูลและโค้ดที่ถูกถาม ด้วยคำของตัวเอง | ฟังคำถามจบ ชี้บรรทัดในโค้ด ตอบด้วยคำของตัวเอง |
| แก้สดได้ | 20 | แก้ตามที่ขอ รันแล้วเห็นผลภายใน 2 นาที | ซ้อมจากหน้า "ซ้อมแก้สด 2 นาที" |
| ของที่ฉันทำเอง 3 อย่าง | 15 | ครบ 3 อย่าง เปลี่ยนพฤติกรรมจริง มาจากผู้ใช้ | ชี้ 3 จุดในโค้ด บอกว่าผู้ใช้คนไหนทำให้แก้ |
| ปัญหาจริงและหลักฐาน DT | 15 | ผู้ใช้ชัด มีบันทึกครบ 5 ขั้น | พูดผู้ใช้ก่อนบอร์ด เปิดบันทึก DT ให้ดูถ้าถาม |
| ระบบ 4 ชิ้นทำงานจริง | 15 | สาธิตครบ 5 ขั้น รวม "ไม่ควรเตือน" และคำสั่งกลับ | ทำตามกิจกรรม 3 · ใช้คลิปสำรองบอกว่าช่วงไหน |
| เสถียรและปลอดภัย | 10 | ต่อใหม่เอง จอบอกออฟไลน์ ไม่มีรหัสผ่านบนจอ | ทำกิจกรรม 4 · เช็กจอก่อนฉาย |
| ความเรียบร้อยของจอ | 5 | จออ่านง่ายจากหนึ่งเมตร ตรงเวลา | ตัวอักษรใหญ่ จบที่ 5:00 |

<div class="tip">ของพังแล้วอธิบายได้ว่าระบบรู้ตัวอย่างไร ยังได้คะแนน "อธิบายได้" และ "เสถียร" · ความสวยของจอได้แค่ 5 คะแนน เพราะหน้างานจริงต้องการคนที่ซ่อมระบบได้</div>

<div class="credit">เกณฑ์เต็ม: project/MVP_BRIEF_th.md ข้อ 9 · ใบให้คะแนน: project/DEMO_DAY_SCORESHEET_th.md</div>

---

## ของพังตอนถึงคิว ทำอย่างไร

<div class="cols">
<div class="c55">

| ถ้า… | ทำแบบนี้ |
|---|---|
| Wi-Fi ห้องล่ม | ① ในไฟล์ reTerminal ตั้ง `BROKER = ""` (และ `PLC_HOST = ""` ถ้าไฟล์อ่าน PLC) ② กด **Run on Emulator** ③ ป้ายขึ้น SIM สีเหลือง `SIM  Set SCENE_IP first` จอวิ่งด้วยค่าจำลอง สาธิตตรรกะ แล้วเปิดคลิปสำรอง · รัน Emulator ไว้ก่อนถึงคิว |
| reTerminal ไม่ติด | รันจอเดียวกันใน BENTO Emulator |
| Eva Kit ไม่ส่ง | ใช้ลูกบิดหรือค่าจำลอง แล้วบอกกรรมการ |
| แก้สดแล้ว error | กลับ `v_ok` อ่าน error 1 บรรทัด บอกว่าจะแก้อย่างไร |
| ตื่นเต้นจนลืม | ดูการ์ด 5 ขั้น |
| เวลาเหลือน้อย | ข้ามไปสาธิตสด สาธิตสำคัญกว่าสไลด์ |

</div>
<div>
<div class="shot"><img src="img/course/s14-sim-fallback.webp" alt="BENTO IDE ไฟล์ reTerminal เลข 1 บรรทัด BROKER และ PLC_HOST เป็นค่าว่าง เลข 2 ปุ่ม Run on Emulator เลข 3 ป้าย SIM Set SCENE_IP first บนจอจำลองที่ยังวิ่ง" style="max-height:250px"></div>
<div class="credit">ภาพจาก BENTO IDE + BENTO Emulator บอร์ด BENTO RPi (reTerminal) · เลขตรงกับแถว Wi-Fi ห้องล่ม · reTerminal ไม่ติดก็รันไฟล์เดียวกันแบบนี้</div>
</div>
</div>

---

<!-- _class: sec -->

<div class="when">0:10 · 56 นาที</div>

# สาธิตชุดที่ 1

<div class="flow anim-in"><b>คนที่ 1<br>0:10</b><b>คนที่ 2<br>0:18</b><b>คนที่ 3<br>0:26</b><b>คนที่ 4<br>0:34</b><b>คนที่ 5<br>0:42</b><b>คนที่ 6<br>0:50</b><b>คนที่ 7<br>0:58</b></div>

<div class="budget"><span>สาธิต <b>5:00</b></span><span>ถามตอบ + แก้สด <b>2:30</b></span><span>เปลี่ยนคน <b>0:30</b></span></div>

---

<!-- _class: brk -->

# พัก 10 นาที

1:06–1:16 คนที่ 8 ตั้งโต๊ะ · คนที่สาธิตแล้วเขียนใบความเห็นให้เพื่อนต่อ

---

<!-- _class: sec -->

<div class="when">1:16 · 48 นาที</div>

# สาธิตชุดที่ 2

<div class="flow anim-in"><b>คนที่ 8<br>1:16</b><b>คนที่ 9<br>1:24</b><b>คนที่ 10<br>1:32</b><b>คนที่ 11<br>1:40</b><b>คนที่ 12<br>1:48</b><b>คนที่ 13<br>1:56</b></div>

<div class="budget"><span>สาธิต <b>5:00</b></span><span>ถามตอบ + แก้สด <b>2:30</b></span><span>เปลี่ยนคน <b>0:30</b></span></div>

---

## 2:04 เดินชมผลงาน: ให้ความเห็นแบบเจาะจง

<div class="flow" style="background:#8e24aa;border-radius:12px;padding:.5em"><b>ลองใช้<br>MVP ของเพื่อน</b><i>→</i><b>ชอบที่สุด</b><i>→</i><b>ยังไม่เข้าใจ</b><i>→</i><b>ข้อเสนอ 1 อย่าง</b><i>→</i><b>ผู้ใช้จะใช้ไหม 1–5</b></div>

<div class="cols">
<div class="c40">
<div class="warn"><b>กว้างเกินไป</b> "ดีมาก" · "สวย" · "น่าจะทำให้ดีขึ้น"</div>
<div class="no">ใบความเห็นไม่ใส่ชื่อผู้เขียน โค้ชรวบรวมแล้วส่งคืนเจ้าของ</div>
</div>
<div>
<div class="duo">
<figure><img src="img/course/app-stale.webp" alt="จอบอกว่าค่าค้างมากี่วินาที" style="max-height:200px"><figcaption>"ชอบที่จอบอกว่าค่าค้างมากี่วินาที"</figcaption></figure>
<figure><img src="img/ex/hmi-elder-care-scene-basic.webp" alt="ปุ่มรับทราบอยู่ใต้กล่องเตือน" style="max-height:200px"><figcaption>"ลองย้ายปุ่มรับทราบไว้ใต้ข้อความเตือน"</figcaption></figure>
</div>
</div>
</div>

---

## 2:20 สะท้อนคิด: เขียนคนเดียว 10 นาที แล้วแชร์ 1 ประโยค

<div class="dt">

1. ตอนคาบ 2 ฉันคิดว่าระบบสมองกลฝังตัวในหน้างานคือ… **ตอนนี้ฉันคิดว่า…**
2. เรื่องที่ยากที่สุดที่ **ฉันทำได้เองแล้ว** คือ…
3. ถ้าเริ่มใหม่ ฉันจะทำอะไร **ต่างไป 1 อย่าง**
4. ขั้นต่อไปของฉัน (งาน ฝึกงาน หัวข้อโปรเจกต์จบ หรือเรื่องที่อยากเรียนต่อ)

</div>

<div class="budget" style="background:#124e78;border-radius:10px;padding:.3em"><span>กิจกรรมที่ผ่านวันนี้ <b>0–5</b></span><span>ความมั่นใจ <b>1–5</b></span><span>ไม่มีคำตอบผิด</span></div>

---

## ย้อนดูเส้นทาง 15 คาบ

<div class="trio anim-in" style="grid-template-columns:repeat(7,1fr);gap:8px">
<figure><img src="img/ex/aiot-s01-12-every-sense-at-once.webp" alt="อ่านทุกเซนเซอร์ของ Eva Kit" style="max-height:110px"><figcaption style="font-size:.6em"><b>2–5</b> Eva Kit เซนเซอร์ AI MQTT/MQTTs</figcaption></figure>
<figure><img src="img/ex/modbus-tank-pump.webp" alt="จอสถานีสูบน้ำผ่าน Modbus" style="max-height:110px"><figcaption style="font-size:.6em"><b>6–7</b> reTerminal HMI Modbus</figcaption></figure>
<figure><img src="img/ex/aiot-s12-06-sense-decide-act-report.webp" alt="วัด ตัดสิน สั่ง รายงาน" style="max-height:110px"><figcaption style="font-size:.6em"><b>8</b> งานรวม IoT App ตัวแรก</figcaption></figure>
<figure><img src="img/course/s00-thumb.webp" alt="BENTO Scene" style="max-height:110px"><figcaption style="font-size:.6em"><b>9–11</b> Scene ภารกิจ ต้นแบบ v0</figcaption></figure>
<figure><img src="img/course/app-template-demo.webp" alt="Mobile App" style="max-height:110px"><figcaption style="font-size:.6em"><b>12</b> Mobile App ผู้จัดการ</figcaption></figure>
<figure><img src="img/ex/aiot-s12-03-reconnect-backoff.webp" alt="ถอยห่างแล้วรีเซ็ต" style="max-height:110px"><figcaption style="font-size:.6em"><b>13–14</b> ทดสอบ เสถียร ปลอดภัย</figcaption></figure>
<figure><img src="img/ex/hmi-logistics-scene-basic.webp" alt="MVP ของสาย" style="max-height:110px"><figcaption style="font-size:.6em"><b>15</b> Demo Day</figcaption></figure>
</div>

<div class="dt">

**Design Thinking ทั้งวง:** ฟังใคร (Empathize) → ตั้งโจทย์อะไร (Define) → คิดกี่ทาง เลือกทางไหน (Ideate) → v0 หน้าตาอย่างไร (Prototype) → ผู้ใช้สอนอะไร แก้อะไร (Test)

</div>

<div class="credit">ภาพจาก BENTO Emulator, BENTO Scene และแม่แบบ Mobile App · ภาพคาบ 8 คือแบบ วัด → ตัดสิน → สั่ง → รายงาน</div>

---

## 2:40 ก้าวต่อไป: สายที่ทำ ต่อเป็นอาชีพอะไรได้

| | สายที่ทำ | อาชีพที่ต่อยอดได้ |
|---|---|---|
| <img src="img/guide/w7_30_track_factory.webp" alt="โรงงานใน Scene" style="height:48px;filter:none"> | โรงงานและเครื่องจักร | วิศวกรระบบอัตโนมัติ · ซ่อมบำรุง · วิศวกร OT |
| <img src="img/guide/w7_31_track_farm.webp" alt="ฟาร์มใน Scene" style="height:48px;filter:none"> | ฟาร์มและเพาะเลี้ยงสัตว์น้ำ | วิศวกร AgriTech · ผู้ทำระบบฟาร์มอัจฉริยะ |
| <img src="img/guide/p7_elder-care_done.webp" alt="บ้านพักผู้สูงอายุใน Scene" style="height:48px;filter:none"> | ดูแลผู้สูงอายุและสุขภาพ | วิศวกรอุปกรณ์การแพทย์ · HealthTech |
| <img src="img/guide/w7_34_track_building.webp" alt="อาคารใน Scene" style="height:48px;filter:none"> | อาคาร พลังงาน เมือง ศูนย์ข้อมูล | วิศวกรอาคาร · พลังงาน · Smart City · ศูนย์ข้อมูล |
| <img src="img/guide/w7_35_track_shop.webp" alt="ศูนย์กระจายสินค้าใน Scene" style="height:48px;filter:none"> | โลจิสติกส์ ความปลอดภัย หน้าร้าน | ระบบคลังสินค้า · ระบบรักษาความปลอดภัย · ระบบหน้าร้าน |

<div class="think">ทุกสายใช้ทักษะชุดเดียวกัน: ต่อหลายชิ้นให้ส่งข้อมูลถึงกัน ต่อกลับเองเมื่อเน็ตหลุด และฟังคนหน้างาน</div>

---

## ผสมจริง + จำลอง ขั้น E: บอกกรรมการว่าอะไรจริง อะไรจำลอง

<div class="quest"><b class="lv">ผสมจริง + จำลอง</b> กรรมการเข้าใจว่าส่วนไหนของระบบเป็นบอร์ดจริง<br><b>ทำ:</b> เตรียม 1 ประโยคก่อนสาธิต: ค่า … มาจากบอร์ด ที่เหลือ Scene จำลอง แล้วชี้ป้าย <b>จริง</b> กับ <b>จำลอง</b> บนจอ Scene ตอนสาธิต<br><b>ผ่านเมื่อ:</b> กรรมการชี้ได้เองว่าค่าไหนมาจากบอร์ด</div>

<div class="tip">ป้าย <b>จริง</b> / <b>จำลอง</b> และคอลัมน์ <b>ที่มา</b> บอกว่าค่ามาจากไหน ขั้นเต็มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/HYBRID_th.md" target="_blank">ผสมจริง + จำลอง</a> ขั้น D (แทน gateway หรือ PLC) จะมาทีหลัง</div>

---

## ใช้โบรกเกอร์ห้องเรียน broker.bentoedge.com

<div class="quest"><b class="lv">โบรกเกอร์ห้องเรียน</b> รู้ว่าวันสาธิตระบบต่อ broker ตัวไหน<br><b>ทำ:</b> ก่อนสาธิตเช็กว่าระบบต่อ broker ของ Scene หรือโบรกเกอร์ห้องเรียน และเก็บรหัสผ่านไว้นอกไฟล์และนอกสไลด์<br><b>ผ่านเมื่อ:</b> ไม่มีรหัสผ่านปรากฏบนจอหรือในไฟล์ที่ส่งกรรมการ</div>

<div class="tip">ทางหลักคือ TLS พอร์ต <code>8886</code> (ใบรับรองสาธารณะ ไม่ต้องติดตั้งไฟล์) ใช้ได้กับ Eva Kit · reTerminal โมดูล MQTT ใช้พอร์ต <code>1884</code> (ไม่เข้ารหัส) โค้ชบอกค่าที่ใช้ · Eva Kit ต้องเฟิร์มแวร์ 1.13.4 ขึ้นไป เฉพาะ <code>broker.bentoedge.com</code> เก่ากว่านั้นใช้ทางสำรอง <code>1884</code> (ไม่เข้ารหัส) <code>mosquitto</code> และ Python (paho 2) ใช้ได้ทั้งสองพอร์ต ส่วน MQTT Explorer ให้ใช้ทางจับคู่กับ Scene ตามเดิม หน้าเว็บใช้ <code>wss</code> <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/CLASS_BROKER_th.md" target="_blank">ค่าที่ต้องใช้ topic และเมื่อต่อไม่ได้</a></div>

---

## สนามของฉัน: หลักฐานปิดเทอม

<div class="cols"><div>

<div class="quest"><b class="lv">หน้างานของกลุ่ม</b> รวมงานสนามของฉันตลอดเทอมเป็นหลักฐานของตัวเอง<br><b>ทำ:</b> ใส่ใน Portfolio ภาพแท็บภารกิจที่ดีที่สุด 1 ภาพ โค้ด <code>on_&lt;id&gt;()</code> ที่แก้เอง และ 2–3 ประโยคว่าแก้อะไร<br><b>ผ่านเมื่อ:</b> มีภาพผลภารกิจ โค้ดที่แก้ และคำอธิบายที่เป็นของตัวเอง</div>

<div class="tip">สี่ขั้นทุกคาบ: ① ทายจากการ์ดภารกิจ ② คลิก <code>on_&lt;id&gt;()</code> ในแผง OUTLINE แล้วรันบนบอร์ดหรือ Emulator ที่ต่อ Scene ③ แก้ให้เป็นของฉัน ④ ให้ภารกิจตัดสิน ตารางกลุ่มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/MY_SCENE_th.md" target="_blank">สนามของฉัน</a></div>

</div><div class="c40">
<div class="shot"><img src="img/course/myscene-result.webp" alt="ผลภารกิจ ผ่าน ครบทุกข้อใน 1 นาที 0 วินาที พร้อมข้อที่ตรวจ" style="max-height:400px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 หน้าตาของผลภารกิจที่ใส่ใน Portfolio</div>
</div></div>

---

## Portfolio จาก MVP

<div class="cards anim-in">
<div class="card" style="background:#124e78"><b>① รีโปของ MVP</b>โค้ด 4 ชิ้น · README ผังข้อมูล · หัวไฟล์ "ของที่ฉันทำเอง" · ไม่มีรหัสผ่านหรือข้อมูลส่วนตัว</div>
<div class="card" style="background:#8e24aa"><b>② คลิป 60 วินาที</b>ตัดจากคลิปประจำสัปดาห์ของคุณ · ปัญหา → ระบบรันจริง → ของที่ฉันทำเอง</div>
<div class="card" style="background:#1aa39a"><b>③ กรณีศึกษา 1 หน้า</b>ปัญหา → ผู้ใช้ → ทางแก้ → ผล → สิ่งที่เรียน</div>
<div class="card" style="background:#ef6c00"><b>④ (ถ้ามี) ผลทดสอบ</b>ก่อนแก้ · หลังแก้ · เวลาที่ผู้ใช้ใช้ทำงาน</div>
</div>

<div class="warn" style="margin-top:.4em">ไม่ใส่ชื่อ ใบหน้า หรือคำพูดที่ระบุตัวผู้ทดสอบได้ ใน portfolio และคลิป</div>

---

<!-- clip:begin -->
## คลิปหลัง Demo Day (ไม่บังคับ แนะนำ): คลิปลงมือ

<div class="clip"><b>โจทย์</b> MVP ของคุณตั้งแต่ปัญหาจนถึง Demo Day: ผู้ใช้มีปัญหาอะไร ระบบ 4 ชิ้นทำงานอย่างไร จุดที่ติดหนักที่สุดคืออะไร และผู้ใช้หรือกรรมการสอนอะไรคุณ ใช้คลิปนี้ใน portfolio ได้ ทำคลิป ยาวไม่เกิน 2:00 นาที · แนะนำแนวตั้ง 9:16 (แนวนอนก็ได้) ส่งที่ space.bentoedge.com </div>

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
<div class="shot"><img src="img/guide/fnd_bigpicture_th.svg" alt="ผังข้อมูล ใครส่งอะไรให้ใคร ระหว่าง Scene บอร์ด และแอป" style="max-height:250px;background:#fff"></div>
<div class="credit">ภาพตัวอย่าง: ผังใครส่งอะไรให้ใคร ลองวาดของ MVP คุณแบบนี้</div>
</div>
</div>

<div class="tip"><b>เล่าครบ 4 เรื่องในการ์ดข้างบน</b><br>ห้ามมีรหัส Wi-Fi รหัสผ่าน หรือข้อมูลส่วนตัวของคนอื่น <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/clips/README_th.md" target="_blank">อ่านกติกาเต็ม</a></div>

---

<!-- clip:end -->

## ขยาย MVP ต่อ: อยากทำเรื่องไหน

<div class="cols">
<div class="c45">
<div class="shot"><img src="img/guide/w8_platform_ce.webp" alt="Scene ตั้งค่า TESAIoT Platform เลือกเซิร์ฟเวอร์ของคุณเอง Community Edition" style="max-height:280px"></div>
<div class="credit">ภาพจาก BENTO Scene · ตั้งค่า › การเชื่อมต่อ › TESAIoT Platform › เซิร์ฟเวอร์ของคุณเอง (Community Edition)</div>
</div>
<div>
<ul class="anim-in" style="font-size:.84em">
<li><b>เก็บข้อมูลบนเซิร์ฟเวอร์ของเราเอง</b> → TESAIoT CE · <b>หลายไซต์ แชร์ทีม</b> → TESAIoT Platform</li>
<li><b>ขนาดระบบและต้นทุน</b></li>
<li><b>เฝ้าระวัง ระดับบริการ รับมือเหตุ</b></li>
<li><b>อัปเดต สำรอง กู้คืน</b></li>
</ul>
<div class="quest"><b class="lv">ความสามารถเพิ่มเติม</b> สไลด์สำรอง "ถ้ามีอีก 3 เดือน": ขยายไปกี่ไซต์ เฝ้าระวังอะไรเพิ่ม ค่าใช้จ่ายประมาณเท่าไร</div>
<div class="tip">MVP นี้ต่อเป็นหัวข้อโปรเจกต์จบ หรือฝึกงานกับหน้างานที่ไปคุยมาได้</div>
</div>
</div>

---

## ไม่บังคับ ดูหลายไซต์ในภาพเดียว: อ่านตัวอย่าง pro ใน Emulator

<div class="trio anim-in">
<figure><img src="img/ex/hmi-farm-scene-pro.webp" alt="จอ hmi-farm-scene-pro ฟาร์มผัก"><figcaption style="font-size:.72em"><code>hmi-farm-scene-pro</code></figcaption></figure>
<figure><img src="img/ex/hmi-logistics-scene-pro.webp" alt="จอ hmi-logistics-scene-pro ห้องเย็น"><figcaption style="font-size:.72em"><code>hmi-logistics-scene-pro</code></figcaption></figure>
<figure><img src="img/ex/hmi-ev-scene-pro.webp" alt="จอ hmi-ev-scene-pro ลานจอดรถไฟฟ้า"><figcaption style="font-size:.72em"><code>hmi-ev-scene-pro</code></figcaption></figure>
</div>

<ol class="steps" style="font-size:.85em">
<li><span>เปิดลิงก์ <code>ide.bentoedge.com/?example=hmi-ev-scene-pro</code> กด <b>Open in Python</b> แล้วกด <b>Run on Emulator</b> (ทำซ้ำกับอีกสองตัว)</span></li>
<li><span>ดูแถบปุ่มล่างของจอ แล้วบอกว่าแต่ละหน้าตอบคำถามอะไรของหัวหน้าที่ดูหลายไซต์</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอไซต์แบบเดียวกับภาพ · <b>ไม่มีบอร์ด</b> ขั้นนี้ใช้ Emulator อย่างเดียว ตัวอย่างนี้อ่านใน Emulator เท่านั้น (สองตัวแรกเป็นของ Dev Kit) ภารกิจของตอนนี้ (สามไซต์ หนึ่งภาพรวม) โค้ชเฉลยบนจอ · ใช้จริง: สำนักงานใหญ่เห็นสามไซต์ในภาพเดียวและเชื่อไซต์ที่ข้อมูลยังสด</div>

---

<!-- video:pQnOBHNKlgs -->
## ดูวิดีโอ: How Pitching Investors is Different Than Pitching Customers - Michael Seibel

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/pQnOBHNKlgs" title="How Pitching Investors is Different Than Pitching Customers - Michael Seibel" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>How Pitching Investors is Different Than Pitching Customers - Michael Seibel</b><br>ช่อง Y Combinator · ราว 6 นาที<br><a href="https://www.youtube.com/watch?v=pQnOBHNKlgs" target="_blank" rel="noopener">youtube.com/watch?v=pQnOBHNKlgs</a></p>
<p><b>ดูอะไร:</b> ฟังว่าผู้ฟังต่างกลุ่มอยากรู้คนละเรื่อง การเล่าต้องเปลี่ยนตาม</p>
<p><b>ดูแล้วตอบ:</b> กรรมการ Demo Day อยากรู้อะไรจากเรา ต่างจากผู้ใช้หน้างานอย่างไร</p>
</div>
</div>

---

<!-- /video:pQnOBHNKlgs -->

<!-- _class: sec -->

<div class="when">2:55 · ปิดงาน</div>

# สรุปท้ายคาบ

<div class="budget"><span>กิจกรรมที่ผ่าน <b>0–5</b></span><span>ความมั่นใจ <b>1–5</b></span><span>ใบสะท้อนคิด <b>4 ข้อ</b></span><span>ใบความเห็นเพื่อน <b>ส่งโค้ช</b></span></div>

<div class="flow"><b>Eva Kit</b><i>→</i><b>BENTO Scene</b><i>→</i><b>reTerminal</b><i>→</i><b>Mobile App</b><i>↺</i><b>คำสั่งกลับ</b></div>

<div class="lead">ขอบคุณนักกีฬาทุกคนที่อยู่ด้วยกันครบ 15 คาบ</div>

**BENTO : : Make Anything.**
