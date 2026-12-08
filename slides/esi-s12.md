---
marp: true
theme: default
paginate: true
transition: fade
header: "[หน้าหลักคอร์ส](../index.html#s12)"
title: "คาบที่ 12 Mobile App ฝั่งผู้จัดการ: Embedded Systems Integration"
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
</style>

<!-- _class: cover -->
<!-- _paginate: false -->

![bg right:46% contain](img/course/app-danger.webp)
![bg contain](img/course/app-acked.webp)

# คาบ 12 Mobile App ฝั่งผู้จัดการ

## ค่าจริงบนมือถือ + คำสั่งที่ปลอดภัย 1 คำสั่ง

> **แอปต้องบอกได้ว่าค่าสดไหม และคำสั่งถึงบอร์ดหรือยัง**

Embedded Systems Integration คาบ 12 จาก 15

---

<style scoped>section table{font-size:.64em} section td,section th{padding:2px 8px}</style>

<!-- dense-ok: ตารางเดียว 6 แถว แต่ละแถวมีภาพของตัวเอง -->

## วันนี้ทำอะไร: แอปของผู้จัดการ ค่าสด และคำสั่งที่ปลอดภัย 1 คำสั่ง

| ภาพ | วันนี้ทำอะไร | ใช้จริงที่ไหน |
|---|---|---|
| <img src="img/course/app-template-demo.webp" alt="แม่แบบแอปขนาดมือถือในโหมดทดลอง มีป้ายบอกว่าเป็นค่าปลอม" style="height:34px;filter:none"> | **กิจกรรม 1 เปิดแอปของหน้างานตัวเองในโหมดทดลอง** (ไม่ต้องมีบอร์ด ทำเป็นอย่างแรก) | ผู้จัดการดูหน้างานจากมือถือโดยไม่ต้องยืนหน้าเครื่อง |
| <img src="img/ex/hmi-elder-care-scene-basic.webp" alt="จอบ้านพักผู้สูงอายุของตัวอย่าง hmi-elder-care-scene-basic" style="height:34px;filter:none"> | **กิจกรรม 2 ต่อแอปเข้า Scene แล้วอ่านค่าจริงจาก Eva Kit** (บอร์ดมีปัญหา ส่งค่าแทนด้วย MQTT Explorer) | หัวหน้าเวรบ้านพักผู้สูงอายุเห็นระดับเตือนโดยไม่ต้องเดินไปที่จอ |
| <img src="img/course/app-stale.webp" alt="การ์ดจางลง ขอบเส้นประ ขึ้นว่าขาดการติดต่อ ค่าเก่า" style="height:34px;filter:none"> | **กิจกรรม 2 ต่อ โค้ชสาธิต: ทำให้ค่าเงียบ แล้วดูว่าจอบอกว่าค่าเก่า** คู่กับภารกิจ `sec_takeover` ("ข้อมูลเรียกพยาบาลหายไป ต้องเตือนว่าไม่มีข้อมูล") ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 | ข้อมูลเรียกพยาบาลหายเงียบ ต้องไม่ดูเหมือนปลอดภัย |
| <img src="img/course/app-acked.webp" alt="แอปบอกว่าบอร์ดรับแล้ว คำสั่งหมายเลข 1" style="height:34px;filter:none"> | **กิจกรรม 3 ส่งคำสั่งรับทราบ 1 คำสั่ง แล้วรอบอร์ดตอบ** ดูแบบยืนยันก่อนสั่งใน `aiot-s04-13-confirm-before-acting` | หัวหน้าเวรกดรับทราบจากมือถือ แล้วรู้แน่ว่าบอร์ดได้รับ |
| <img src="img/ex/hmi-security-scene-basic.webp" alt="จอป้อมยาม หัวจอเขียนว่ารีเซ็ตไฟไหม้ได้ที่แผงเท่านั้น" style="height:34px;filter:none"> | **อ่านว่าจอห้ามสั่งอะไร** `hmi-security-scene-basic` (Emulator) | รีเซ็ตสัญญาณไฟไหม้ทำที่แผงเท่านั้น |
| <img src="img/course/myscene-s12-app.webp" alt="ส่วนหน้างานของแอปขึ้นหัวข้อ machine_control/press/state" style="height:34px;filter:none"> | **กิจกรรม 4 และงานรวม เพิ่ม 1 อย่างที่ผู้จัดการอยากเห็น แล้วเปิดบนมือถือจริง** | หัวหน้างานเปิดแอปดูสถานะบนมือถือของตัวเอง |

<div class="timeline">
<div style="flex:15;background:#546e7a"><b>0:00</b>คลิปเพื่อน</div>
<div style="flex:20;background:#f9a825"><b>0:15</b>กิจกรรม 1<br>โหมดทดลอง</div>
<div style="flex:30;background:#8e24aa"><b>0:35</b>ปูพื้น<br>+ ลองเล่น</div>
<div style="flex:30;background:#1e88e5"><b>1:05</b>กิจกรรม 2<br>ค่าจริง</div>
<div style="flex:10;background:#ff9f1c"><b>1:35</b>พัก</div>
<div style="flex:35;background:#00897b"><b>1:45</b>กิจกรรม 3–4</div>
<div style="flex:25;background:#c62828"><b>2:20</b>งานรวม</div>
<div style="flex:15;background:#37474f"><b>2:45</b>สรุป</div>
</div>

<div class="doors">
<div><b>ชอบลงมือก่อน</b><br>เริ่มกิจกรรม 1 เปิด <code>?mode=demo</code> ได้เลย ยังไม่ต้องมีบอร์ด</div>
<div><b>ชอบอ่านหลักก่อน</b><br>อ่านหน้า "คำสั่งต้องมีคำยืนยัน: เงียบไม่ใช่สำเร็จ" หน้าเดียวพอ</div>
<div><b>ชอบดูตัวอย่างก่อน</b><br>ดูหน้า "จอแย่ vs จอดี: JSON ดิบ กับการ์ดที่บอกอายุของค่า"</div>
</div>

<div class="credit">ภาพจากแม่แบบ Mobile App ของคอร์ส (ขนาดมือถือ โหมดทดลอง) และ BENTO Emulator ใบงาน sessions/s12-mobile-app/README.md</div>

<!-- nopic-ok: หน้าภาพรวมของคาบ แต่ละแถวมีภาพของตัวเองในหน้าต่อ ๆ ไป -->

---

## ด่านของคาบ: โค้ชติ๊ก 3 ข้อ

<div class="cols">
<div class="c60">

<div class="think"><b>ด่าน 0 (ต้นคาบ)</b> เปิดโปรแกรม BENTO Scene ค้างไว้ แล้วหาโฟลเดอร์ <code>my-app</code> จากคาบ 11 (ไม่มี คัดลอก <code>app-template</code> ใหม่) โชว์เพื่อน 1 คน</div>

<ul class="gate">
<li><span><b>ด่าน 1</b> แอปของหน้างานตัวเองเปิดใน <code>?mode=demo</code> ขนาดมือถือ ชื่อ หน่วย และหัวข้อท้ายหน้าเป็นของตัวเอง (กิจกรรม 1)</span></li>
<li><span><b>ด่าน 2</b> ป้ายหัวแอปในโหมด scene เป็น <b>ต่อแล้ว</b> ค่าบนแอปตรงกับจอ Eva Kit หรือค่าที่ส่งจาก MQTT Explorer และเมื่อค่าเงียบ การ์ดขึ้น "ขาดการติดต่อ" (กิจกรรม 2)</span></li>
<li><span><b>ด่าน 3</b> กดรับทราบแล้วได้ "บอร์ดรับแล้ว" ตอนไม่มีคำตอบแอปไม่บอกว่าสำเร็จ และอธิบายตารางทุก topic ในหัว <code>app.js</code> ได้โดยไม่ต้องอ่าน (กิจกรรม 3)</span></li>
</ul>

<div class="coach"><b>ติดเกิน 5 นาที</b> ① อ่านกล่อง "ถ้าไม่เห็นแบบนี้" ท้ายหน้า ② ถามเพื่อนข้าง ๆ ③ ยกมือเรียกโค้ช<br><b>ผ่าน</b> ดูจากสิ่งที่โค้ชเห็นบนจอ คำว่า "เข้าใจแล้ว" ไม่นับ ท้ายคาบโค้ชเขียน "ไปต่อ 1 ข้อ" ลงแฟ้มหลักฐานของเรา ติดแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย</div>

</div>
<div>

<div class="shot"><img src="img/course/app-trio.webp" alt="แอปผู้จัดการสามหน้าจอ ค่าปกติ ค่าอันตราย และคำสั่งที่บอร์ดรับแล้ว จากแม่แบบแอปของคอร์ส" style="max-height:300px"><div class="cap">สามหน้าจอของแอป ด่าน 1 คือแอปเปิดได้ ด่าน 2 คือป้ายต่อแล้ว ด่าน 3 คือบอร์ดรับแล้ว</div></div>

</div>
</div>

---

## คำศัพท์ 5 คำของวันนี้

<div class="vocab">
<div class="tile"><img src="img/course/s12-ws-line.webp" alt="แผงต่อบอร์ดของ Scene บรรทัด WebSocket ใต้กล่อง 5 บรรทัด" style="object-position:top"><b class="t">WebSocket</b>ทางที่เบราว์เซอร์ใช้คุย MQTT ได้ ของ Scene อยู่ที่พอร์ต MQTT บวก 6200 ทาง <code>/mqtt</code></div>
<div class="tile"><img src="img/course/app-stale.webp" alt="การ์ดจางลง ขอบเส้นประ ขาดการติดต่อ ค่าเก่า" style="object-position:top"><b class="t">ค่าเก่า (STALE_S)</b>บอร์ดเงียบเกิน <code>STALE_S</code> วินาที แอปต้องบอกว่าขาดการติดต่อ ไม่โชว์เลขเดิมเหมือนค่าสด</div>
<div class="tile"><img src="img/course/app-acked.webp" alt="แอปขึ้นว่าบอร์ดรับแล้ว คำสั่งหมายเลข 1" style="object-position:bottom"><b class="t">ack กับ id</b>คำตอบจากบอร์ดว่ารับคำสั่งแล้ว แอปนับเฉพาะ <code>ack</code> ที่ <code>id</code> ตรงกับคำสั่งที่ส่ง</div>
<div class="tile"><svg viewBox="0 0 200 110" role="img" aria-label="หน้า https บนมือถือต่อ wss ได้ ต่อ ws ไม่ได้"><text x="100" y="36" font-size="17" font-weight="700" text-anchor="middle" fill="#2e7d32">wss:// ต่อได้</text><text x="100" y="66" font-size="17" font-weight="700" text-anchor="middle" fill="#c62828">ws:// ต่อไม่ได้</text><text x="100" y="94" font-size="13" text-anchor="middle" fill="#546e7a">จากหน้า https บนมือถือ</text></svg><b class="t">wss</b>WebSocket ที่เข้ารหัส หน้าเว็บ https ต่อได้แค่ <code>wss://</code> เช่น <code>wss://broker.bentoedge.com/mqtt</code></div>
<div class="tile"><img src="img/course/app-template-demo.webp" alt="แม่แบบแอปขนาดมือถือ หัวแอปและการ์ดค่าที่วัด" style="object-position:top"><b class="t">PWA</b>หน้าเว็บที่ติดตั้งลงเครื่องได้เหมือนแอป ด้วยไฟล์ <code>manifest.webmanifest</code> และ <code>sw.js</code></div>
</div>

<div class="credit">ภาพจาก BENTO Scene และแม่แบบ Mobile App ของคอร์ส</div>

---

## ทำไมต้องสนใจ: เลขที่ค้างอยู่ 10 นาทีบนชิ้นที่ 4 ของระบบ

<div class="cols">
<div class="c55">
<div class="duo">
<figure>
<svg viewBox="0 0 300 420" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:250px;width:100%;background:#0d1117;border-radius:8px" role="img" aria-label="แอปที่โชว์เลข 42 ปกติ โดยไม่บอกว่าได้ยินบอร์ดครั้งล่าสุดเมื่อไร">
<rect x="70" y="20" width="160" height="380" rx="24" fill="#0b1220" stroke="#546e7a" stroke-width="4"/>
<text x="150" y="62" font-size="16" font-weight="700" fill="#e3f2fd" text-anchor="middle">หน้างานของฉัน</text>
<rect x="86" y="84" width="128" height="140" rx="12" fill="#101b2e" stroke="#64b5f6" stroke-width="3"/>
<text x="150" y="112" font-size="13" fill="#90caf9" text-anchor="middle">ค่าที่วัด (%)</text>
<text x="150" y="172" font-size="48" font-weight="700" fill="#fff" text-anchor="middle">42</text>
<text x="150" y="204" font-size="17" font-weight="700" fill="#66bb6a" text-anchor="middle">ปกติ</text>
<text x="150" y="262" font-size="14" fill="#78909c" text-anchor="middle">(ไม่มีบรรทัดบอกเวลา)</text>
<g opacity="0"><animate attributeName="opacity" dur="3s" repeatCount="indefinite" values="0;1;0"/><text x="150" y="330" font-size="15" font-weight="700" fill="#ef5350" text-anchor="middle">บอร์ดดับไป 10 นาทีแล้ว</text></g>
</svg>
<figcaption>แอปที่ไม่บอกอายุของค่า: ดูปกติทุกอย่าง</figcaption>
</figure>
<figure><img src="img/course/app-stale.webp" alt="แม่แบบของคอร์ส การ์ดจางลง ขอบเส้นประ ขึ้นว่าขาดการติดต่อ 18 วินาที ค่าเก่า" style="max-height:250px"><figcaption>แม่แบบของเรา: การ์ดจาง ขอบเส้นประ บอกว่าเงียบมากี่วินาที</figcaption></figure>
</div>
</div>
<div>
<p style="font-size:.74em;margin:0 0 .3em"><b>สายโซ่ของวันนี้</b> ค่าเดินจาก Eva Kit และ reTerminal ผ่าน broker ไปถึงมือถือผู้จัดการ</p>
<div class="duo" style="gap:8px">
<figure><img src="img/guide/bs_board.webp" alt="BENTO Scene ถังน้ำเล็กหลังบอร์ดต่อเข้ามา" style="max-height:90px"><figcaption><b>BENTO Scene</b> หน้างานจำลอง + broker</figcaption></figure>
<figure><img src="img/ex/aiot-s10-03-connect-and-publish.webp" alt="จอ Eva Kit ไล่สามขั้น WiFi broker publish" style="max-height:90px"><figcaption><b>Eva Kit</b> วัด ตัดสิน ส่ง</figcaption></figure>
<figure><img src="img/guide/hmi-industry-3level-reterminal.webp" alt="จอ reTerminal ของตัวอย่าง hmi-industry-3level-reterminal" style="max-height:90px"><figcaption><b>reTerminal</b> จอของคนหน้างาน</figcaption></figure>
<figure><img src="img/course/app-template-demo.webp" alt="แม่แบบ Mobile App" style="max-height:90px"><figcaption><b>Mobile App</b> ของผู้จัดการ ชิ้นที่ 4 ทำวันนี้</figcaption></figure>
</div>
</div>
</div>

<div class="think">ผู้จัดการไม่ได้ยืนหน้าเครื่อง เขาเชื่อสิ่งที่เห็นบนมือถือ <b>ค่าเก่าที่ดูเหมือนค่าสด อันตรายกว่าไม่มีค่า</b></div>

<div class="credit">ภาพจาก BENTO Scene, BENTO Emulator และแม่แบบ Mobile App</div>

---

## กิจกรรม 1 เปิดแอปของฉันในโหมดทดลอง

<div class="cols">
<div class="c55">

<p style="font-size:.74em"><b>เปิด</b> ถ้ายังมี <code>my-app</code> กับ <code>http.server</code> จากคาบ 11 ใช้ต่อได้ ไม่งั้น ก. คัดลอก <code>app-template</code> เปลี่ยนชื่อสำเนาเป็น <code>my-app</code> ข. เปิด Terminal (Windows: Command Prompt) ในโฟลเดอร์นั้น ค. รัน <code>python3 -m http.server 8000</code> ค้างไว้</p>

</div>
<div>

<div class="shot"><img src="img/steps/s12/s12-p06-open-demo.webp" alt="หัวแอปในโหมดทดลอง ชื่อหน้างาน ป้ายทดลอง และป้ายบอร์ดจำลอง" style="max-height:340px"><div class="cap">สิ่งที่ควรเห็นหลังรันขั้น ค. แล้วเปิดแอปในโหมดทดลอง</div></div>

</div>
</div>

---

## กิจกรรม 1 เปิดแอปของฉันในโหมดทดลอง (ต่อ)

<div class="play">
<div>
<div class="duo">
<figure><img src="img/course/s11-act1-demo.webp" alt="เลข 1 ที่ป้ายทดลองและแถบโหมดทดลอง เลข 4 ที่ชื่อแอปและชื่อค่าพร้อมหน่วย"><figcaption>หัวแอป: ① ป้ายโหมดทดลอง ④ ชื่อ หน่วย</figcaption></figure>
<figure><img src="img/course/s11-act1-footer.webp" alt="เลข 4 ที่บรรทัดหัวข้อท้ายแอป"><figcaption>④ ท้ายแอป: หัวข้อของตัวเอง</figcaption></figure>
</div>
<div class="credit">ภาพจากแม่แบบ Mobile App ของคอร์ส ขนาดมือถือ เลขในภาพตรงกับขั้นทางขวา (ขั้น 2–3 ไม่มีในภาพ)</div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทาย</b> ก่อนเปิด แอปที่ยังไม่ต่อบอร์ดเลยจะโชว์ตัวเลขไหม ถ้าโชว์ จะบอกเราอย่างไรว่าเป็นเลขปลอม</div>
<ol class="steps" style="font-size:.74em">
<li><span><b>รัน</b> เปิด Chrome พิมพ์ <code>http://localhost:8000/?mode=demo</code> ในช่องที่อยู่</span></li>
<li><span><b>อ่าน</b> กด F12 (Mac: ⌘+⌥+I)<br>กดปุ่มรูปมือถือ (<b>Toggle device toolbar</b>) แล้วเลือกขนาดมือถือ</span></li>
<li><span><b>แก้</b> เปิดไฟล์ <code>app.js</code> ใน <code>my-app</code> ด้วยโปรแกรมแก้ไขข้อความ<br>แก้ <code>CONFIG</code> ให้ตรงไฟล์ Eva Kit ของคาบ 11: <code>TITLE</code> <code>PREFIX</code> <code>DEVICE</code> <code>VALUE_KEY</code> <code>VALUE_TH</code> <code>UNIT</code><br>เลือก <code>THEME</code> <code>VISUAL</code> แล้วบันทึกไฟล์</span></li>
<li><span><b>ดูผล</b> กดโหลดหน้าใหม่ ดูชื่อ หน่วย และบรรทัดท้ายหน้า</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ชื่อและหน่วยของหน้างานตัวเอง ป้าย "โหมดทดลอง" และบรรทัดท้ายหน้าตรงกับตารางใน dt-4 <b>ไม่มีบอร์ด</b> ทำได้เลย กิจกรรมนี้ไม่ใช้บอร์ด</div>
</div>
</div>

---

## กิจกรรม 1 เปิดแอปของฉันในโหมดทดลอง (ต่อ 2)

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ① หน้าว่าง แปลว่าเปิดด้วย <code>file://</code> ② แก้แล้วไม่เปลี่ยน กด Shift+โหลดใหม่ (เบราว์เซอร์เก็บไฟล์เก่า) ③ ดู F12 › Console ④ Windows ใช้ <code>py -m http.server 8000</code></div>

<div class="shot"><img src="img/steps/s12/s12-p08-footer-zoom.webp" alt="ท้ายแอปที่บันทึกคำสั่งและกรอบหัวข้อ elder/dev/eva-07 ที่ควรเห็นเมื่อแอปเปิดได้ถูกต้อง" style="max-height:300px"><div class="cap">ท้ายแอปที่ควรเห็นเมื่อแอปเปิดได้ถูกต้อง (ใช้เทียบกับข้อ ① ถึง ④)</div></div>

---

## หัวใจของโค้ด กิจกรรม 1: CONFIG ส่วนเดียวที่ต้องแก้ก่อน

<div class="cols">
<div class="c55">

```javascript
// app.js ส่วนที่ 1 (ย่อ)
const CONFIG = {
  TITLE: "หน้างานของฉัน",   // ① ชื่อบนหัวแอป
  PREFIX: "elder/",         // ② คำนำหน้าของระบบใน Scene มี / ปิดท้าย
  DEVICE: "eva-07",         // ② ชื่อบอร์ด (เลขโต๊ะ)
  RET: "ret-07", RELAY: true, // โหมด scene: ส่งต่อให้ reTerminal
  VALUE_KEY: "level",       // ③ คีย์ใน telemetry ต้องตรงกับ Eva Kit
  VALUE_TH: "ค่าที่วัด", UNIT: "%",
  THEME: "care", VISUAL: "gauge", // สีของหน้างาน · หน้าปัดหรือถัง
  STALE_S: 15,              // เงียบเกินนี้ = ขาดการติดต่อ
  ACK_WAIT_MS: 5000,        // รอคำตอบของคำสั่งนานสุด
  SCENE_TOPICS: [],         // ไม่บังคับ เช่น ["elder/alarms"]
  CLASS_USER: "<ชื่อผู้ใช้>", // ④ ชื่อผู้ใช้ (รหัสผ่านพิมพ์ในแอป)
  BROKERS: { demo, scene, bridge, class },   // เริ่มที่ class
};
```

</div>
<div>
<div class="shot"><img src="img/steps/s12/s12-p09-config-marks.webp" alt="หัวแอปของแม่แบบ มีเลข 1 ที่ชื่อหน้างาน เลข 2 ที่บรรทัดชื่อบอร์ด เลข 3 ที่ตัวเลขของการ์ดค่าที่วัด" style="max-height:300px"><div class="cap">ภาพจากโหมดทดลอง เลขแดงตรงกับกล่องเหลืองด้านล่าง</div></div>
</div>
</div>

<div class="tip">ทับค่าทางที่อยู่ได้ <code>?mode=scene&amp;device=eva-07&amp;prefix=elder/</code> แอปตรวจรูปแบบก่อนใช้เสมอ (ชื่อบอร์ดไม่เกิน 23 ตัว คำนำหน้าพิมพ์เล็กมี <code>/</code>)</div>

<div class="dots">

① `TITLE: "หน้างานของฉัน"` → เปลี่ยนชื่อใหญ่บนหัวแอป
② `DEVICE` กับ `PREFIX` → เปลี่ยนบรรทัดเล็กใต้ชื่อ (และหัวข้อท้ายหน้า)
③ `VALUE_KEY: "level"` → ถ้าสะกดต่างจากฝั่ง Eva Kit ตัวเลขในการ์ดนี้จะว่างตลอด

</div>

<p>④ <code>CLASS_USER</code> ไม่อยู่ในภาพนี้ เป็นชื่อผู้ใช้โบรกเกอร์ห้องเรียน กรอกเองในไฟล์ (กิจกรรมทางเลือก)</p>

---

## จอแย่ vs จอดี: JSON ดิบ กับการ์ดที่บอกอายุของค่า

<div class="duo">
<figure><img src="img/steps/s12/s12-pvg-poor.webp" alt="ส่วนหน้างานของแอป app-template ขึ้นชื่อหัวข้อ elder/alarms ตามด้วย JSON ดิบ" style="height:230px"><figcaption><b>ก่อน</b> ส่วน <b>หน้างาน</b> ของแอปที่ใส่ <code>SCENE_TOPICS</code> ขึ้นชื่อหัวข้อตามด้วย JSON ทั้งก้อน ผู้จัดการต้องอ่านวงเล็บและชื่อคีย์เอง และไม่รู้ว่าข้อความนี้เก่าแค่ไหน</figcaption></figure>
<figure><img src="img/steps/s12/s12-pvg-good.webp" alt="การ์ดผู้จัดการของแอปขึ้น 2.7 kW ปกติ อัปเดต 1 วินาทีที่แล้ว คู่กับจอ hmi-energy-scene-basic ขึ้น 2.7" style="height:230px"><figcaption><b>หลัง</b> การ์ดผู้จัดการของแอปมีชื่อค่า หน่วย ระดับ และบรรทัด "อัปเดต n วินาทีที่แล้ว" วางคู่กับจอ <code>hmi-energy-scene-basic</code> ที่คนหน้างานใช้ (คนละเรื่องกับภาพก่อน ดูที่รูปแบบการแสดงผล ไม่ได้เทียบค่าเดียวกัน)</figcaption></figure>
</div>

<div style="font-size:.72em;line-height:1.35;margin:.3em 0">
<p>การ์ดที่ดีตอบ 3 อย่างในแวบเดียว: ค่าเท่าไร ปกติไหม และค่านี้สดแค่ไหน ข้อความดิบเหมาะกับช่างที่ไล่หาสาเหตุ ไม่ใช่กับผู้จัดการ</p>
<p>ลองเองตอนนี้: แอปจากกิจกรรม 1 ยังเปิดอยู่ ดูการ์ดค่าที่วัดแล้วหาบรรทัด "อัปเดต"</p>
</div>

<div class="think"><b>อันไหนที่โรงงาน/SME ยอมจ่าย เพราะอะไร</b><br>ลองคิดต่อ (ข้อสันนิษฐาน ไม่ใช่ข้อเท็จจริง): ผู้จัดการเปิดดูจากที่ไหนก็ได้ และเชื่อตัวเลขที่เห็น. เห็นด้วยไหม เพราะอะไร</div>

<div class="credit">ภาพจากแม่แบบ Mobile App ของคอร์ส และ BENTO Emulator</div>

---

<!-- _class: sec -->
<!-- dense-ok: ตารางเดียว 6 แถว ปูพื้นก่อนลงมือ -->

<div class="when">0:35 – 1:05 โค้ชสาธิต + ลองเล่น</div>

# ปูพื้นก่อนลงมือ: หกภาพจากฝั่งแอป

<div class="anim-in">
<table class="prep" style="width:100%;table-layout:fixed;border-collapse:collapse;font-size:.6em;line-height:1.28;color:#fff">
<thead><tr><th style="width:17%">ภาพ</th><th style="width:27%">โค้ชทำ (1 นาที)</th><th style="width:29%">ผู้เรียนลอง (3 นาที)</th><th style="width:27%">ได้อะไร</th></tr></thead>
<tbody>
<tr><td><b>1 แอปคือผู้รับอีกคน ต่อได้ 4 ทาง</b></td><td>ชี้ภาพ Eva Kit → broker → แอป ทวนว่าคาบ 11 แอปบนโน้ตบุ๊กส่งค่า Eva Kit ต่อให้ reTerminal ถามห้องว่า "ทำไมเบราว์เซอร์ต่อ broker ตรง ๆ ไม่ได้"</td><td>ดูการ์ด 4 ทางต่อ แล้วบอกเพื่อนว่าทางไหนมีคนอ่านค่าได้มากที่สุด</td><td>รู้ว่าแอปต่อทาง WebSocket และแต่ละทางใครอ่านได้บ้าง</td></tr>
<tr><td><b>2 พอร์ต WebSocket และป้ายหัวแอป</b></td><td>เปิดแผง ต่อบอร์ด ของ Scene ชี้บรรทัด WebSocket</td><td>อ่าน <code>BROKER_PORT</code> กับบรรทัด WebSocket แล้วปิด Scene ลอง <code>?mode=scene</code> ดูป้ายบนหัวแอป</td><td>หาพอร์ตได้เอง และดูป้ายแล้วรู้ว่าเลขบนจอเป็นค่าปลอม ค่าจริง หรือยังต่อไม่ได้</td></tr>
<tr><td><b>3 JSON ตรวจก่อนใช้</b></td><td>ชี้สี่ข้อบนจอ ถามห้องว่า "JSON พังมา แอปควรตายไหม"</td><td>อ่านบรรทัด ฟัง … สั่งที่ … ท้ายแอป แล้วเทียบกับแถวในแผงข้อความ MQTT ของ Scene</td><td>ตรวจข้อความจากเน็ตก่อนใช้ และไล่หาเองได้ว่าทำไมค่าไม่ขึ้นจอ</td></tr>
<tr><td><b>4 ค่าเก่าต้องดูออก (ทวนคาบ 5)</b></td><td>ชี้ภาพ ถามห้องว่า "บอร์ดเงียบไป ใครบอกแอป"</td><td>ใน Scene เลือก ถังน้ำเล็ก กด หยุดส่งข้อมูล ดูแถว <code>tiny/tank</code> เงียบเกิน 6 วินาที แล้วกด รีเซ็ตระบบ</td><td>จอไม่โชว์เลขค้างโดยไม่บอก และไม่โชว์ 0 ตอนยังไม่มีข้อมูล</td></tr>
<tr><td><b>5 คำสั่งต้องมีคำยืนยัน (ต่อจากคาบ 5 และ 7)</b></td><td>ชี้สามผลของคำสั่ง (รอ ได้ ack เงียบ) ถามห้องว่า "เงียบ 5 วินาที แปลว่าสำเร็จไหม"</td><td>เปิด <code>aiot-s04-13-confirm-before-acting</code> คลิก เปิดพัดลม กับ ปิดพัดลม ดูกล่องยืนยันก่อนกด ตกลง</td><td>ทำปุ่มสั่งงานที่ให้ยืนยันก่อน และไม่เชื่อว่าสำเร็จจนกว่าบอร์ดตอบ</td></tr>
<tr><td><b>6 ของจริงในแอป และสั่งอะไรได้</b></td><td>ชี้สามภาพของแอป ถามห้องว่า "ปุ่มไหนที่ห้ามมีบนมือถือ"</td><td>อ่านหัวจอ <code>hmi-security-scene-basic</code> ว่ารีเซ็ตไฟไหม้ทำที่ไหน</td><td>เลือกคำสั่งที่ปลอดภัยพอให้สั่งจากมือถือ</td></tr>
</tbody></table>
<p style="font-size:.8em;margin-top:.4em">รวมราว 25 นาที วิดีโอ 3 คลิปอยู่ในหน้าการบ้าน</p>
</div>

<!-- nopic-ok: หน้าเปิดส่วน ตารางสรุปกิจกรรม ภาพอยู่ในหน้าถัดไป -->

---

## แอปก็เป็นแค่ผู้รับอีกคนของ broker เดียวกัน

<div class="fig">
<svg viewBox="0 0 1100 430" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:235px" role="img" aria-label="Eva Kit ส่ง telemetry ไป broker ของ Scene ซึ่งถ่ายสำเนาให้แอปทาง WebSocket แอปส่งสำเนาต่อให้ reTerminal ทาง TCP แอปส่งคำสั่งรับทราบพร้อม id กลับไปที่ Eva Kit แล้วรอ ack ที่ id ตรงกัน">
<defs>
<g id="s11-et"><rect x="-22" y="-15" width="44" height="30" rx="4" fill="#fff" stroke="#1e88e5" stroke-width="3"/><path d="M-22 -15 L0 3 L22 -15" fill="none" stroke="#1e88e5" stroke-width="3"/></g>
<g id="s11-ec"><rect x="-22" y="-15" width="44" height="30" rx="4" fill="#fff" stroke="#ef6c00" stroke-width="3"/><path d="M-22 -15 L0 3 L22 -15" fill="none" stroke="#ef6c00" stroke-width="3"/></g>
<g id="s11-ea"><rect x="-22" y="-15" width="44" height="30" rx="4" fill="#fff" stroke="#2e7d32" stroke-width="3"/><path d="M-22 -15 L0 3 L22 -15" fill="none" stroke="#2e7d32" stroke-width="3"/></g>
</defs>
<g fill="none" stroke="#b0bec5" stroke-width="3" stroke-dasharray="7 6"><path d="M222 205 H438"/><path d="M662 175 L868 135"/><path d="M662 250 L868 330"/></g>
<g font-size="15" font-weight="700" paint-order="stroke" stroke="#fff" stroke-width="6" stroke-linejoin="round" text-anchor="middle">
<text x="330" y="180" fill="#546e7a">TCP พอร์ต MQTT</text>
<text x="752" y="138" fill="#5e35b1">WebSocket +6200 /mqtt</text>
<text x="752" y="318" fill="#546e7a">TCP พอร์ต MQTT</text>
<text x="752" y="342" font-size="13" fill="#e65100">สำเนาที่แอปส่งต่อ in/eva</text>
</g>
<rect x="20" y="130" width="200" height="150" rx="16" fill="#e3f2fd" stroke="#1e88e5" stroke-width="4"/>
<rect x="34" y="150" width="96" height="56" rx="6" fill="#0d1117"/>
<text x="82" y="184" font-size="15" font-weight="700" fill="#fff" text-anchor="middle">62 %<animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="1;1;0;0;1" keyTimes="0;0.03;0.035;0.995;1"/></text>
<text x="82" y="184" font-size="15" font-weight="700" fill="#ef5350" text-anchor="middle" opacity="0">อันตราย<animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.03;0.035;0.56;0.565;1"/></text>
<text x="82" y="184" font-size="13" font-weight="700" fill="#66bb6a" text-anchor="middle" opacity="0">รับทราบแล้ว<animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.56;0.565;0.995;1"/></text>
<text x="176" y="176" font-size="21" font-weight="700" fill="#1565c0" text-anchor="middle">Eva Kit</text>
<text x="176" y="200" font-size="15" fill="#37474f" text-anchor="middle">eva-07</text>
<text x="120" y="262" font-size="14" fill="#37474f" text-anchor="middle">ส่งค่าทุก 5 วินาที</text>
<rect x="440" y="120" width="220" height="160" rx="18" fill="#ede7f6" stroke="#5e35b1" stroke-width="4"/>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;0;0;1;0;0;1;0;0" keyTimes="0;0.115;0.125;0.14;0.455;0.465;0.48;0.69;0.70;0.715;1"/><rect x="433" y="113" width="234" height="174" rx="22" fill="none" stroke="#7e57c2" stroke-width="8"/></g>
<g text-anchor="middle"><text x="550" y="164" font-size="21" font-weight="700" fill="#4527a0">BENTO Scene</text><text x="550" y="190" font-size="15" fill="#37474f">broker บนโน้ตบุ๊ก</text><text x="550" y="222" font-size="14" font-family="monospace" fill="#37474f">MQTT เช่น 32601</text><text x="550" y="248" font-size="14" font-family="monospace" fill="#5e35b1">WebSocket เช่น 38801</text></g>
<rect x="870" y="20" width="170" height="232" rx="24" fill="#0b1220" stroke="#546e7a" stroke-width="4"/>
<text x="955" y="52" font-size="14" font-weight="700" fill="#90caf9" text-anchor="middle">แอปผู้จัดการ</text>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.24;0.245;0.995;1"/><rect x="886" y="64" width="138" height="86" rx="10" fill="none" stroke="#ef5350" stroke-width="3"/></g>
<text x="955" y="112" font-size="38" font-weight="700" fill="#cfd8dc" text-anchor="middle">--<animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="1;1;0;0;1" keyTimes="0;0.24;0.245;0.995;1"/></text>
<text x="955" y="112" font-size="38" font-weight="700" fill="#fff" text-anchor="middle" opacity="0">92<animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.24;0.245;0.995;1"/></text>
<text x="955" y="140" font-size="14" fill="#90a4ae" text-anchor="middle">ยังไม่มีข้อมูล<animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="1;1;0;0;1" keyTimes="0;0.24;0.245;0.995;1"/></text>
<text x="955" y="140" font-size="16" font-weight="700" fill="#ef5350" text-anchor="middle" opacity="0">อันตราย<animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.24;0.245;0.995;1"/></text>
<rect x="888" y="160" width="134" height="30" rx="8" fill="#64b5f6"/>
<text x="955" y="181" font-size="14" font-weight="700" fill="#0d1117" text-anchor="middle">รับทราบเตือน</text>
<text x="955" y="220" font-size="13" fill="#ffb74d" text-anchor="middle" opacity="0">รอบอร์ดตอบ...<animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.38;0.385;0.80;0.805;1"/></text>
<text x="955" y="220" font-size="13" font-weight="700" fill="#66bb6a" text-anchor="middle" opacity="0">บอร์ดรับแล้ว #7<animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.80;0.805;0.995;1"/></text>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.30;0.305;0.375;0.38;1"/><rect x="880" y="118" width="150" height="92" rx="10" fill="#fff" stroke="#90a4ae" stroke-width="2"/><text x="955" y="146" font-size="14" font-weight="700" fill="#263238" text-anchor="middle">ส่ง รับทราบเตือน?</text><text x="955" y="168" font-size="13" fill="#455a64" text-anchor="middle">ไป eva-07 id 7</text><text x="955" y="196" font-size="15" font-weight="700" fill="#1565c0" text-anchor="middle">ตกลง</text></g>
<text x="955" y="276" font-size="15" font-weight="700" fill="#37474f" text-anchor="middle">Mobile App</text>
<rect x="870" y="290" width="170" height="80" rx="14" fill="#e0f2f1" stroke="#00897b" stroke-width="4"/>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.35;0.355;0.47;0.475;1"/><rect x="870" y="290" width="170" height="80" rx="14" fill="#c8e6c9" stroke="#2e7d32" stroke-width="4"/></g>
<text x="955" y="324" font-size="19" font-weight="700" fill="#00695c" text-anchor="middle">reTerminal</text>
<text x="955" y="350" font-size="14" fill="#37474f" text-anchor="middle">จอหน้างาน</text>
<g opacity="0"><use href="#s11-et"/><text y="-22" font-size="13" font-family="monospace" fill="#1565c0" text-anchor="middle">{"level":92,"lvl":2}</text><animateMotion dur="12s" repeatCount="indefinite" path="M222 190 H438" keyPoints="0;0;1;1" keyTimes="0;0.03;0.12;1" calcMode="linear"/><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.025;0.03;0.12;0.125;1"/></g>
<g opacity="0"><use href="#s11-et"/><animateMotion dur="12s" repeatCount="indefinite" path="M662 170 L868 128" keyPoints="0;0;1;1" keyTimes="0;0.14;0.24;1" calcMode="linear"/><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.135;0.14;0.24;0.245;1"/></g>
<g opacity="0"><use href="#s11-et"/><animateMotion dur="12s" repeatCount="indefinite" path="M662 250 L868 330" keyPoints="0;0;1;1" keyTimes="0;0.25;0.35;1" calcMode="linear"/><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.245;0.25;0.35;0.355;1"/></g>
<g opacity="0"><use href="#s11-ec"/><text y="-22" font-size="13" font-family="monospace" fill="#e65100" text-anchor="middle">{"cmd":"ack","id":7}</text><animateMotion dur="12s" repeatCount="indefinite" path="M868 150 L662 192" keyPoints="0;0;1;1" keyTimes="0;0.38;0.46;1" calcMode="linear"/><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.375;0.38;0.46;0.465;1"/></g>
<g opacity="0"><use href="#s11-ec"/><animateMotion dur="12s" repeatCount="indefinite" path="M438 205 H222" keyPoints="0;0;1;1" keyTimes="0;0.48;0.56;1" calcMode="linear"/><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.475;0.48;0.56;0.565;1"/></g>
<g opacity="0"><use href="#s11-ea"/><text y="26" font-size="13" font-family="monospace" fill="#2e7d32" text-anchor="middle">{"id":7,"ok":1}</text><animateMotion dur="12s" repeatCount="indefinite" path="M222 226 H438" keyPoints="0;0;1;1" keyTimes="0;0.62;0.70;1" calcMode="linear"/><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.615;0.62;0.70;0.705;1"/></g>
<g opacity="0"><use href="#s11-ea"/><animateMotion dur="12s" repeatCount="indefinite" path="M662 210 L868 170" keyPoints="0;0;1;1" keyTimes="0;0.72;0.80;1" calcMode="linear"/><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.715;0.72;0.80;0.805;1"/></g>
<g font-size="15" fill="#37474f" font-family="monospace"><use href="#s11-et" x="40" y="408"/><text x="72" y="413">…/dev/eva-07/telemetry</text><use href="#s11-ec" x="400" y="408"/><text x="432" y="413">…/cmd</text><use href="#s11-ea" x="560" y="408"/><text x="592" y="413">…/ack (id ต้องตรงกับคำสั่ง)</text></g>
</svg>
</div>

<p style="font-size:.7em;margin:.1em 0">บอร์ดคุยกับ broker ทาง TCP แต่เบราว์เซอร์คุยได้แค่ WebSocket จึงต่อที่พอร์ต MQTT บวก 6200 ทาง <code>/mqtt</code> reTerminal ฟังหัวข้อของ Eva Kit ตรง ๆ ไม่ได้ แอปบนโน้ตบุ๊ก Scene จึงส่งสำเนาให้ที่ <code>dev/ret-07/in/eva</code></p>

<div class="shot"><img src="img/steps/s12/s12-p12b-scene-count.webp" alt="แถบล่างของ Scene ช่องเว็บ 0 ก่อนเปิดแอป และช่องเว็บ 1 หลังเปิดแอป" style="max-height:130px"><div class="cap">ภาพจริงจาก BENTO Scene: ① ช่อง เว็บ ก่อนเปิดแอป ② ช่อง เว็บ หลังเปิดแอปโหมด scene แอปที่ต่อเข้ามาถูกนับเป็นเว็บ 1 เครื่อง</div></div>

---

## แอปก็เป็นแค่ผู้รับอีกคนของ broker เดียวกัน (ต่อ)

<h3 style="font-size:.8em">ต่อได้ 4 ทาง ยิ่งไกล ยิ่งมีคนอ่านได้มาก</h3>

<div class="cards anim-in" style="font-size:.78em">
<div class="card" style="background:#546e7a;padding:6px 10px"><b>demo</b>ไม่ต่อเน็ต ค่าปลอม <code style="color:#fff;background:rgba(0,0,0,.25)">?mode=demo</code><br>ใครอ่านได้: <b style="display:inline">ไม่มี</b><div style="height:7px;width:6%;background:#fff;border-radius:4px;margin-top:5px"></div></div>
<div class="card" style="background:#00897b;padding:6px 10px"><b>class</b>โบรกเกอร์ห้องเรียน (โหมดเริ่มต้น) <code style="color:#fff;background:rgba(0,0,0,.25)">wss://broker.bentoedge.com/mqtt</code><br>ใครอ่านได้: <b style="display:inline">เจ้าของบัญชี</b><div style="height:7px;width:18%;background:#fff;border-radius:4px;margin-top:5px"></div></div>
<div class="card" style="background:#5e35b1;padding:6px 10px"><b>scene</b>Scene บนเครื่องนี้ <code style="color:#fff;background:rgba(0,0,0,.25)">ws://127.0.0.1:&lt;MQTT+6200&gt;/mqtt</code><br>ใครอ่านได้: <b style="display:inline">คนในเครื่องนี้</b><div style="height:7px;width:30%;background:#fff;border-radius:4px;margin-top:5px"></div></div>
<div class="card" style="background:#ef6c00;padding:6px 10px"><b>bridge</b>สะพานของ Scene ไป broker ภายนอก <code style="color:#fff;background:rgba(0,0,0,.25)">bento/&lt;รหัสกลุ่ม&gt;/</code><br>ใครอ่านได้: <b style="display:inline">ใครรู้รหัสกลุ่ม</b><div style="height:7px;width:65%;background:#fff;border-radius:4px;margin-top:5px"></div></div>
</div>

<div class="warn">มือถือต่อ broker ของ Scene ตรง ๆ ไม่ได้ (รับเฉพาะเครื่องนี้และบอร์ดที่จับคู่แล้ว) และหน้า https ต่อ <code>ws://</code> ไม่ได้ ต้อง <code>wss://</code></div>

<div class="credit">แถบขาวใต้การ์ดเป็นภาพประกอบเทียบกัน ไม่ใช่ตัวเลขที่วัดได้ หัวข้อตามสัญญาคาบ 11 ทางต่อตามคู่มือ BENTO Scene บทที่ 7 ต่อบอร์ด และภาคผนวก สะพานไปยังโบรกเกอร์ภายนอก</div>

<div class="shot"><img src="img/steps/s12/s12-p13-app-route.webp" alt="หัวแอปบอกเส้นทางที่ต่ออยู่ Scene บนเครื่องนี้ และป้ายต่อแล้ว" style="max-height:150px"><div class="cap">① ชื่อทางที่แอปต่ออยู่ ② ป้ายสถานะการต่อ ในภาพคือทาง scene</div></div>

---

## ลองเล่น: อ่านพอร์ต WebSocket แล้วดูป้ายบนหัวแอป (1/2)

<div class="play" style="grid-template-columns:1.1fr 1fr">
<div>
<div class="trio" style="gap:8px">
<figure><img src="img/course/s12-ws-line.webp" alt="แผงต่อบอร์ด เลข 1 กล่อง 5 บรรทัด เลข 2 ไอคอนคัดลอก เลข 3 ข้อความแนะนำ เลข 4 บรรทัด WebSocket เลข 5 หน้าเว็บที่ใช้ WebSocket ได้" style="max-height:340px"><figcaption>ภาพซ้าย: ① กล่อง 5 บรรทัด ④ บรรทัด WebSocket</figcaption></figure>
<figure><img src="img/course/s11-badge-demo.webp" alt="เลข 1 ที่ป้ายใต้ชื่อแอป ทดลอง ข้อมูลปลอม ไม่ได้ต่อบอร์ด" style="max-height:340px"><figcaption>ภาพกลาง: ① <code>?mode=demo</code></figcaption></figure>
<figure><img src="img/course/s11-badge-scene.webp" alt="เลข 3 ที่ป้าย หลุด กำลังต่อใหม่ และการ์ดค่าที่วัดซึ่งขึ้นว่ายังไม่มีข้อมูล" style="max-height:340px"><figcaption>ภาพขวา: ③ <code>?mode=scene</code> ตอนปิด Scene</figcaption></figure>
</div>
<div class="credit">ภาพจาก BENTO Scene และแม่แบบ Mobile App ของคอร์ส พอร์ตในภาพเป็นของเครื่องที่ถ่าย</div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทาย</b> ถ้าปิด Scene แล้วเปิดแอปโหมด scene การ์ดจะขึ้น 0 หรือขึ้นอะไร</div>
<ol class="steps" style="font-size:.72em">
<li><span>ใน <b>BENTO Scene</b> แผงซ้าย <b>ต่อบอร์ด</b> กดแถว <b>▸ วิธีต่อบอร์ดใหม่</b> (เปิดอยู่แล้ว ไม่ต้องกด)</span></li>
<li><span>ใน <b>BENTO Scene</b> แผงซ้าย จด <code>BROKER_PORT</code> ในกล่อง 5 บรรทัด (ภาพซ้าย ①) และบรรทัด <b>WebSocket:</b> ใต้กล่อง (ภาพซ้าย ④)</span></li>
<li><span>ใน <b>BENTO Scene</b> แถบล่างสุดซ้าย อ่านเลขช่อง <b>อุปกรณ์</b> กับ <b>เว็บ</b></span></li>
<li><span>สลับไปที่ <b>Chrome</b></span></li>
<li><span>ใน <b>Chrome</b> แถบที่อยู่ พิมพ์ <code>http://localhost:8000/?mode=demo</code> แล้วกด Enter</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ในหน้าแอป ป้ายใต้ชื่อแอปขึ้น <b>ทดลอง</b> (ภาพกลาง ①)</div>
</div>
</div>

---

## ลองเล่น: อ่านพอร์ต WebSocket แล้วดูป้ายบนหัวแอป (2/2)

<div class="play" style="grid-template-columns:1.1fr 1fr">
<div>
<div class="trio" style="gap:8px">
<figure><img src="img/course/s12-ws-line.webp" alt="แผงต่อบอร์ด เลข 1 กล่อง 5 บรรทัด เลข 2 ไอคอนคัดลอก เลข 3 ข้อความแนะนำ เลข 4 บรรทัด WebSocket เลข 5 หน้าเว็บที่ใช้ WebSocket ได้" style="max-height:340px"><figcaption>ภาพซ้าย: ① กล่อง 5 บรรทัด ④ บรรทัด WebSocket</figcaption></figure>
<figure><img src="img/course/s11-badge-demo.webp" alt="เลข 1 ที่ป้ายใต้ชื่อแอป ทดลอง ข้อมูลปลอม ไม่ได้ต่อบอร์ด" style="max-height:340px"><figcaption>ภาพกลาง: ① <code>?mode=demo</code></figcaption></figure>
<figure><img src="img/course/s11-badge-scene.webp" alt="เลข 3 ที่ป้าย หลุด กำลังต่อใหม่ และการ์ดค่าที่วัดซึ่งขึ้นว่ายังไม่มีข้อมูล" style="max-height:340px"><figcaption>ภาพขวา: ③ <code>?mode=scene</code> ตอนปิด Scene</figcaption></figure>
</div>
<div class="credit">ภาพจาก BENTO Scene และแม่แบบ Mobile App ของคอร์ส พอร์ตในภาพเป็นของเครื่องที่ถ่าย</div>
</div>
<div>
<ol class="steps" style="font-size:.72em;counter-reset:st 5">
<li><span>สลับไปที่ <b>BENTO Scene</b></span></li>
<li><span>ปิดโปรแกรม <b>BENTO Scene</b></span></li>
<li><span>ใน <b>Chrome</b> แถบที่อยู่ เปลี่ยน <code>mode=demo</code> เป็น <code>mode=scene</code> แล้วกด Enter ดูป้ายและการ์ด (ภาพขวา ③)</span></li>
<li><span>เปิดโปรแกรม <b>BENTO Scene</b> กลับมา</span></li>
<li><span>ใน <b>Chrome</b> กดโหลดหน้าใหม่</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> พอร์ต WebSocket ลบพอร์ต MQTT ได้ 6200 เสมอ (ในภาพ 6383 → 12583) ตอนปิด Scene ในหน้าแอปป้ายส้ม "หลุด กำลังต่อใหม่..." และการ์ดขึ้น "ยังไม่มีข้อมูล" <b>ไม่ใช่ 0</b></div>
</div>
</div>

---

## ลองเล่น: อ่านพอร์ต WebSocket แล้วดูป้ายบนหัวแอป (ต่อ)

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> เปิด Scene แล้วป้ายยังเป็น "หลุด กำลังต่อใหม่..." แปลว่าพอร์ตใน <code>url</code> ยังเป็นค่าเดิมของแม่แบบ (<code>app.js</code> บรรทัด 54) แก้ในกิจกรรม 2 ขั้น 1–3 เลขพอร์ตของเครื่องเราไม่ตรงกับในภาพเป็นเรื่องปกติ</div>

<div class="shot"><img src="img/steps/s12/s12-p15-wsline-zoom.webp" alt="ช่องต่อบอร์ดของ Scene ซูมที่บรรทัด WebSocket ws://127.0.0.1 ตามด้วยพอร์ตและ /mqtt" style="max-height:230px"><div class="cap">① บรรทัด WebSocket ในแผง ต่อบอร์ด ของ Scene พอร์ตของเครื่องเราไม่ตรงกับภาพเป็นเรื่องปกติ</div></div>

---

## JSON จากเน็ต ตรวจก่อนใช้ทุกครั้ง

<div class="play">
<div>
<p style="font-size:.74em;margin-top:0">คาบ 5 เราอ่านโครง JSON ของข้อความแล้ว วันนี้แอปต้องตรวจก่อนใช้ เพราะข้อความมาจากเครือข่าย</p>
<ul class="anim-in" style="font-size:.78em">
<li>ใหญ่เกิน 4096 ไบต์ → <b>ไม่อ่าน</b></li>
<li>JSON พัง → <b>ข้ามข้อความนั้น</b> แอปไม่ตาย</li>
<li>คีย์ไม่รู้จัก หรือ <code>lvl</code> นอก 0–2 → <b>ทิ้ง</b></li>
<li>ขึ้นจอด้วย <code>textContent</code> เสมอ ห้าม <code>innerHTML</code></li>
</ul>
<div class="think">ข้อความจากเครือข่ายผิดได้เสมอ: โค้ดของเราเอง หรือสะพานที่ใครรู้รหัสกลุ่มก็ส่งเข้ามาได้</div>
<div class="tip"><b>จอบอร์ดก็ทำแบบเดียวกัน</b> <code>s11_eva_field_node.py</code> แกะคำสั่งด้วย <code>json.loads</code> ใน <code>try</code> ข้อความที่ไม่ใช่ JSON ไม่ทำอะไร และ <code>handle()</code> รับเกณฑ์ใหม่เฉพาะ 10–90 ก่อนแตะจอ</div>
</div>
<div>
<div class="duo">
<figure><img src="img/course/s11-topics-footer.webp" alt="เลข 1 ที่บรรทัดท้ายแอป ฟัง elder/dev/eva-07/telemetry และ elder/dev/eva-07/ack สั่งที่ elder/dev/eva-07/cmd" style="max-height:170px"><figcaption>① ท้ายแอป: ฟังอะไร สั่งที่ไหน</figcaption></figure>
<figure><img src="img/guide/bs_log_row.webp" alt="BENTO Scene เปิดกล่องข้อความหนึ่งแถว เห็นหัวข้อและ JSON" style="max-height:170px"><figcaption>Scene: คลิกแถว เห็นหัวข้อ + JSON</figcaption></figure>
</div>
<ol class="steps" style="font-size:.72em">
<li><span>เลื่อนลงท้ายแอป อ่านบรรทัด <b>ฟัง … สั่งที่ …</b> ①</span></li>
<li><span>ใน Scene เปิดสวิตช์ <b>แผงช่าง</b> ที่แถบบน ในแผง <b>ข้อความ MQTT</b> คลิกแถวหนึ่ง</span></li>
<li><span>เทียบโครงหัวข้อ: คำนำหน้า <code>dev/</code> ชื่อบอร์ด แล้วหาคีย์ที่ตรงกับ <code>VALUE_KEY</code></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ในกิจกรรม 2 หัวข้อของ Eva Kit ตรงกับท้ายแอปทุกตัวอักษร ค่าจึงขึ้นจอ ต่างแม้ตัวเดียว แอปเงียบ ไม่มีใครเตือน</div>
</div>
</div>

---

## JSON จากเน็ต ตรวจก่อนใช้ทุกครั้ง (ต่อ)

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ไม่เห็นแผง <b>ข้อความ MQTT</b> แปลว่ายังไม่ได้เปิดสวิตช์ <b>แผงช่าง</b> ที่แถบบน</div>

<div class="credit">ภาพจากแม่แบบ Mobile App และ BENTO Scene คู่มือ BENTO Scene พื้นฐานที่ 3</div>

<div class="shot"><img src="img/steps/s12/s12-p17-mqtt-panel.webp" alt="แผงข้อความ MQTT ของ Scene ที่ด้านล่างจอ มีแถวหัวข้อ tiny และข้อมูล level" style="max-height:230px"><div class="cap">① แผง ข้อความ MQTT ด้านล่างของ Scene (ต้องเปิดแผงช่างก่อน)</div></div>

---

## ค่าเก่าต้องดูออกว่าเก่า: แอปนับความเงียบเอง

<div class="cols">
<div class="c60">

<div class="fig">
<svg viewBox="0 0 1100 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:300px" role="img" aria-label="ข้อความมาทุก 5 วินาที บอร์ดดับที่วินาทีที่ 22 แอปนับต่อ เมื่อเงียบเกิน 15 วินาที การ์ดเปลี่ยนเป็นค่าเก่า">
<text x="80" y="40" font-size="17" font-weight="700" fill="#37474f">telemetry ที่แอปได้รับ (บอร์ดส่งทุก 5 วินาที)</text>
<line x1="80" y1="100" x2="1040" y2="100" stroke="#90a4ae" stroke-width="2"/>
<g font-size="15" fill="#546e7a" text-anchor="middle"><text x="80" y="122">0</text><text x="320" y="122">10</text><text x="560" y="122">20</text><text x="800" y="122">30</text><text x="1040" y="122">40 วิ</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.000;0.004;1"/><circle cx="80" cy="78" r="10" fill="#1e88e5"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.112;0.116;1"/><circle cx="200" cy="78" r="10" fill="#1e88e5"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.225;0.229;1"/><circle cx="320" cy="78" r="10" fill="#1e88e5"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.337;0.341;1"/><circle cx="440" cy="78" r="10" fill="#1e88e5"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.450;0.454;1"/><circle cx="560" cy="78" r="10" fill="#1e88e5"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.495;0.499;1"/><path d="M596 66 l24 24 M620 66 l-24 24" stroke="#c62828" stroke-width="5"/><text x="608" y="56" font-size="16" font-weight="700" fill="#c62828" text-anchor="middle">บอร์ดดับ</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.455;0.459;1"/><path d="M560 136 v10 H920 v-10" fill="none" stroke="#ef6c00" stroke-width="3"/><text x="740" y="170" font-size="16" font-weight="700" fill="#e65100" text-anchor="middle">STALE_S = 15 วินาที = พลาด 3 รอบ</text></g>
<rect x="330" y="190" width="440" height="90" rx="14" fill="#0d1117" stroke="#64b5f6" stroke-width="3"/>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.7875;0.79;1"/><rect x="330" y="190" width="440" height="90" rx="14" fill="#0d1117" stroke="#66bb6a" stroke-width="3" stroke-dasharray="9 7"/></g>
<text x="410" y="250" font-size="40" font-weight="700" fill="#fff" text-anchor="middle">68<animate attributeName="fill" dur="10s" repeatCount="indefinite" values="#ffffff;#ffffff;#607d8b;#607d8b" keyTimes="0;0.7875;0.79;1"/></text>
<text x="490" y="242" font-size="16" fill="#b0bec5" opacity="0">อัปเดต 1 วินาทีที่แล้ว<animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="1;1;0;0" keyTimes="0;0.55;0.555;1"/></text>
<text x="490" y="242" font-size="16" fill="#b0bec5" opacity="0">อัปเดต 9 วินาทีที่แล้ว<animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.55;0.555;0.7875;0.79;1"/></text>
<text x="490" y="242" font-size="16" font-weight="700" fill="#ef9a9a" opacity="0">ขาดการติดต่อ 15 วินาที (ค่าเก่า)<animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.7875;0.79;1"/></text>
<g><animateMotion dur="10s" repeatCount="indefinite" path="M0 0 H960" keyPoints="0;1;1" keyTimes="0;0.9;1" calcMode="linear"/><line x1="80" y1="56" x2="80" y2="150" stroke="#124e78" stroke-width="2" stroke-dasharray="5 5"/></g>
</svg>
</div>

ไม่มีใครแจ้งว่าบอร์ดเงียบ แอปต้องจับเวลาเอง ยังไม่มีค่าแรก ให้ขึ้น "ยังไม่มีข้อมูล" ห้ามขึ้น 0

<div class="tip">ทวนคาบ 5: ถังน้ำเล็ก เปิดสวิตช์ <b>แผงช่าง</b> กด ×10 แล้วกด <b>หยุดส่งข้อมูล</b> ที่แถว <b>เซนเซอร์หยุดส่ง</b> (เลือก <b>tank</b>) แถว <code>tiny/tank</code> เงียบเกิน 3 รอบ (6 วินาที) คือเงียบจริง ไม่มีป้ายไหนบอก กด <b>รีเซ็ตระบบ</b> เมื่อเสร็จ คาบ 7 จอ reTerminal ขึ้น "ข้อมูลขาด" เมื่ออายุของค่าเกิน <code>STALE_MS</code> วันนี้แอปทำแบบเดียวกัน</div>

<div class="credit">ทำงานด้วย <code>drawAge()</code> ในแม่แบบ ทุก 1 วินาที</div>

</div>
<div>

<div class="shot"><img src="img/steps/s12/s12-p18-stale-card.webp" alt="การ์ดค่าที่วัดจางลง ขอบเส้นประ ตัวเลข 68 และข้อความขาดการติดต่อ 18 วินาที ค่าเก่า" style="max-height:330px"><div class="cap">① ตัวเลขที่ค้างอยู่ ② ข้อความบอกว่าเงียบมากี่วินาที (ภาพจากโหมดทดลอง ข้อมูลจำลอง)</div></div>

</div>
</div>

---

## คำสั่งต้องมีคำยืนยัน: เงียบไม่ใช่สำเร็จ

<div class="play">
<div>
<div class="shot"><img src="img/course/s11-confirm-ide.webp" alt="BENTO IDE เลข 1 ที่ปุ่ม Run on Emulator เลข 2 ที่ปุ่มเปิดพัดลมและกล่องยืนยัน เปิด พัดลมจะเริ่มหมุนทันที เลข 3 ที่ปุ่มปิดพัดลมและบรรทัด ตอนนี้ พัดลมปิดอยู่ เลข 4 ที่ปุ่มตกลง" style="max-height:230px"></div>
<div class="credit">ภาพจาก BENTO IDE + BENTO Emulator (PSoC Edge Eval Kit) หลังคลิกเปิดพัดลม <a href="https://ide.bentoedge.com/?example=aiot-s04-13-confirm-before-acting" target="_blank">aiot-s04-13-confirm-before-acting</a> เลขในภาพ: ① Run on Emulator ② เปิดพัดลม ③ ปิดพัดลม ④ ตกลง (ไม่ใช่เลขขั้น)</div>
<div class="anim-in" style="font-size:.72em">
<p><b>ก. ยืนยันก่อนส่ง</b> คนต้องรู้ว่าสั่งอะไร ไปที่ไหน</p>
<p><b>ข. ส่งพร้อม id</b> แล้วรอ <code>ack</code> ที่ id ตรงกัน</p>
<p><b>ค. หมดเวลาแปลว่า "ไม่รู้"</b> ไม่ใช่ "สำเร็จ"</p>
<p><b>ง. ด่านสุดท้ายอยู่ที่ตัวเครื่อง</b> บอร์ดตรวจคำสั่งเองอีกชั้น</p>
</div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทาย</b> คลิกปุ่มเปิดพัดลมบนจอ แล้วพัดลมจะหมุนทันทีไหม</div>
<ol class="steps" style="font-size:.66em">
<li><span>ใน <b>เบราว์เซอร์</b> เปิดลิงก์ <a href="https://ide.bentoedge.com/?example=aiot-s04-13-confirm-before-acting" target="_blank"><code>aiot-s04-13-confirm-before-acting</code></a></span></li>
<li><span>ใน <b>BENTO IDE</b> กล่องตัวอย่างที่เด้งขึ้น กด <b>Open in Python</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าขึ้นหน้าเลือกบอร์ด กด <b>PSoC Edge Eval Kit</b></span></li>
<li><span>เสียบสาย USB ของ Eva Kit แล้วใน <b>BENTO IDE</b> มุมขวาบน กด <b>Connect</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กล่องที่เด้งขึ้น เลือก <b>KitProg3</b></span></li>
<li><span>ใน <b>BENTO IDE</b> แถบบนซ้าย กด <b>Program to Device</b></span></li>
<li><span>ที่จอ <b>Eva Kit</b> แตะ <b>เปิดพัดลม</b> อ่านกล่องยืนยันทางขวา: <b>ยืนยัน เปิด</b> และ <b>พัดลมจะเริ่มหมุนทันที</b></span></li>
</ol>
<div class="tip" style="font-size:.64em"><b>บอร์ดมีปัญหา</b> แทนขั้น 4–6: ใน <b>BENTO IDE</b> เหนือกล่องโค้ด กด <b>▶ Run on Emulator</b> (ภาพซ้าย ①) แล้วขั้น 7 คลิกบนจอ <b>BENTO Emulator</b> ทางขวา เดโมรัน 30 วินาที</div>
</div>
</div>

---

## คำสั่งต้องมีคำยืนยัน: เงียบไม่ใช่สำเร็จ (ต่อ)

<div class="cols">
<div class="c55">

<div class="play" style="display:block">
<ol class="steps" style="font-size:.72em;counter-reset:st 7">
<li><span>ที่จอ <b>Eva Kit</b> (หรือจอ Emulator) แตะ <b>ปิดพัดลม</b> กล่องเปลี่ยนเป็น <b>ยืนยัน ปิด</b> แต่บรรทัด <b>ตอนนี้: พัดลมปิดอยู่</b> ยังไม่เปลี่ยน</span></li>
<li><span>ที่จอเดียวกัน ดูปุ่ม <b>ตกลง</b> ในกล่อง คือจุดเดียวที่สั่งจริง (บน BENTO Emulator ตอนนี้ปุ่มนี้ยังไม่ส่งเหตุการณ์ให้โค้ด บรรทัด ตอนนี้ จึงไม่เปลี่ยน)<br>อ่านในโค้ดบรรทัด 79–86 ว่ากิ่ง <code>mb.id()</code> เปลี่ยนบรรทัดนี้อย่างไร (ตาราง <code>ACTION</code> อยู่บรรทัด 61–62)</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> คลิกปุ่มซ้ายกี่ครั้งก็แค่เปลี่ยนข้อความในกล่อง ยังไม่สั่งอะไร แม่แบบแอปของเราใช้หน้าต่างยืนยันแบบเดียวกันก่อนส่งรับทราบ</div>
</div>

<div class="dots">

① `ACTION` (บรรทัด 61–62) → ตารางว่าปุ่มซ้ายแต่ละปุ่มคือคำสั่งอะไร ในภาพคือปุ่ม เปิดพัดลม และ ปิดพัดลม
② `mb.text(...)` (บรรทัด 75) → เขียนข้อความในกล่องยืนยันฝั่งขวา ยังไม่สั่งอะไร
③ `state.text(...)` (บรรทัด 81–82) → เปลี่ยนบรรทัด ตอนนี้: พัดลม... จะเปลี่ยนก็ต่อเมื่อกด ตกลง

</div>

</div>
<div>

<div class="shot"><img src="img/steps/s12/s12-p20-confirm-marks.webp" alt="จอตัวอย่างสั่งของจริง ต้องยืนยันก่อน ปุ่มเปิดพัดลมและปิดพัดลมทางซ้าย กล่องยืนยันทางขวา และบรรทัดตอนนี้พัดลมปิดอยู่" style="max-height:300px"><div class="cap">ภาพจาก BENTO Emulator ตัวอย่าง aiot-s04-13-confirm-before-acting เลขแดงตรงกับกล่องเหลืองด้านล่าง</div></div>

</div>
</div>

---

## คำสั่งต้องมีคำยืนยัน: เงียบไม่ใช่สำเร็จ (ต่อ 2)

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> จอนิ่งแล้วปุ่มไม่ตอบ ใน <b>BENTO IDE</b> แถบบนซ้าย กด <b>Program to Device</b> ใหม่ บอร์ดมีปัญหา: เดโมบน Emulator หยุดเองหลัง 30 วินาที ใน <b>BENTO IDE</b> เหนือกล่องโค้ด กด <b>▶ Run on Emulator</b> ใหม่</div>

<div class="shot"><img src="img/steps/s12/s12-p20b-run-bar.webp" alt="แถบบนของ BENTO Emulator มีปุ่ม Run และ Stop และคำว่า running" style="max-height:290px"><div class="cap">ปุ่ม ▶ Run และ ■ Stop บนแถบของ Emulator ถ้าจอนิ่ง ให้กด Run ใหม่ (ภาพนี้ขึ้นว่า running)</div></div>

---

## ของจริงในแอป: คำสั่งเดียว ผลได้สามแบบ และสั่งอะไรได้จากมือถือ

<div class="cols">
<div class="c55">
<div class="trio anim-in">
<figure><img src="img/course/app-wait.webp" alt="ส่งคำสั่งหมายเลข 1 แล้ว รอบอร์ดตอบ ปุ่มกดไม่ได้" style="max-height:250px"><figcaption style="font-size:.72em"><b>รอ</b> "ส่งคำสั่ง #1 แล้ว รอบอร์ดตอบ..." ปุ่มกดซ้ำไม่ได้</figcaption></figure>
<figure><img src="img/course/app-acked.webp" alt="บอร์ดรับแล้ว คำสั่งหมายเลข 1 405 มิลลิวินาที" style="max-height:250px"><figcaption style="font-size:.72em"><b>ได้ ack</b> "บอร์ดรับแล้ว คำสั่ง #1"</figcaption></figure>
<figure><img src="img/course/app-noack.webp" alt="ไม่มีคำตอบใน 5 วินาที อย่าเชื่อว่าสำเร็จ" style="max-height:250px"><figcaption style="font-size:.72em"><b>เงียบ 5 วินาที</b> "ไม่มีคำตอบ … อย่าเชื่อว่าสำเร็จ"</figcaption></figure>
</div>
<div class="tip">บอร์ดปฏิเสธได้ด้วย <code>"ok":0</code> พร้อมเหตุผล แอปต้องบอกตามนั้น คำสั่งส่งแบบ <code>retain: false</code> เสมอ ไม่อย่างนั้นใครต่อเข้ามาทีหลังจะได้คำสั่งเก่าซ้ำ</div>
</div>
<div>
<div class="duo" style="grid-template-columns:1fr">
<figure><img src="img/ex/hmi-elder-care-scene-basic.webp" alt="จอบ้านพักผู้สูงอายุ มีปุ่มรับทราบเตือน" style="max-height:110px;object-fit:contain"><figcaption><b>สั่งได้</b> รับทราบเตือน (มีคนไปดูแล้ว ไม่ใช่ปิดเหตุ) ปุ่มบนจอนี้คือ <code>ack()</code> บรรทัด 675</figcaption></figure>
<figure><img src="img/ex/hmi-security-scene-basic.webp" alt="จอป้อมยาม หัวจอเขียนว่ารีเซ็ตไฟไหม้ได้ที่แผงเท่านั้น" style="max-height:110px;object-fit:contain"><figcaption><b>ห้ามสั่งจากจอนี้</b> รีเซ็ตสัญญาณไฟไหม้ (หัวจอ และคอมเมนต์บรรทัด 21) กติกาคอร์ส: แอปสั่งได้แค่รับทราบ ไม่สั่งเดินเครื่อง หยุดฉุกเฉิน หรือปลดล็อกประตู</figcaption></figure>
</div>
</div>
</div>

<div class="warn">หยุดฉุกเฉินและอินเตอร์ล็อกอยู่ที่ตัวเครื่องเสมอ ดูหัวจอป้อมยาม: "รีเซ็ตไฟไหม้ได้ที่แผงเท่านั้น"</div>

---

## ของจริงในแอป: คำสั่งเดียว ผลได้สามแบบ และสั่งอะไรได้จากมือถือ (ต่อ)

<div class="tip" style="font-size:.7em"><b>มูลค่าของจอ</b> คนที่เปิดแอปวันนี้คือหัวหน้าเวรบ้านพักผู้สูงอายุหรือผู้จัดการโรงงาน SME ที่ไม่ได้ยืนหน้าเครื่อง การ์ดที่บอกอายุของค่า และขึ้น "บอร์ดรับแล้ว" ก่อนถือว่าสำเร็จ ช่วยให้รู้ทันทีว่าเชื่อเลขนี้ได้ไหม และไม่กดสั่งซ้ำเพราะเข้าใจผิดว่าคำสั่งสำเร็จ</div>

<div class="try" style="font-size:.7em"><b>อ่านเอง ใน Emulator</b> <code>hmi-security-scene-basic</code> บรรทัด 162 (ป้ายหัวจอ) และ <code>hmi-home-ui-scene-mid</code> บรรทัด 550 <code>CONFIRM_MS = 60000</code> คำสั่งเสียงรอยืนยัน ส่วน <code>hmi-home-ui-scene-pro</code> เป็นของ Dev Kit อ่านใน Emulator เท่านั้น</div>

<div class="credit">ภาพจากแม่แบบ Mobile App ของคอร์ส (โหมดทดลอง ภาพขวาปิดคำตอบของบอร์ดทดลองไว้) และ BENTO Emulator <a href="https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic" target="_blank">hmi-elder-care-scene-basic</a> <a href="https://ide.bentoedge.com/?example=hmi-security-scene-basic" target="_blank">hmi-security-scene-basic</a></div>

<div class="shot"><img src="img/steps/s12/s12-p22-security-head.webp" alt="หัวจอป้อมยาม โรงงาน EEC ชลบุรี และบรรทัดรีเซ็ตไฟไหม้ได้ที่แผงเท่านั้น" style="max-height:220px"><div class="cap">① ป้ายหัวจอของ hmi-security-scene-basic (บรรทัด 162 ของตัวอย่าง) บอกว่ารีเซ็ตไฟไหม้ทำที่แผงเท่านั้น ไม่มีปุ่มรีเซ็ตบนจอ</div></div>

---

<!-- _class: sec -->

<div class="when">1:05 – 2:20 ลงมือ กิจกรรม 2 → 4 (พักหลังกิจกรรม 2)</div>

# กิจกรรมของวันนี้

<div class="lead">ทำคนเดียวได้ทุกกิจกรรม กิจกรรมที่ผ่านคือระดับของวันนี้ (0–5) ขั้นในหน้าจะสั้นลงเรื่อย ๆ กิจกรรม 4 กับงานรวมเหลือแค่เป้าและคำใบ้</div>

<div class="flow"><b>กิจกรรม 1<br>โหมดทดลอง (ทำแล้ว)</b><i>→</i><b>กิจกรรม 2<br>ค่าจริง</b><i>→</i><b>กิจกรรม 3<br>คำสั่ง 1 คำสั่ง</b><i>→</i><b>กิจกรรม 4<br>ที่ผู้จัดการอยากได้</b><i>→</i><b>งานรวม<br>มือถือจริง</b></div>

<div class="budget"><span>แม่แบบ <b>sessions/s12-mobile-app/app-template/</b></span><span>เปิดผ่าน <b>http://localhost:8000</b></span><span>Scene: พอร์ต MQTT <b>+ 6200</b> ที่ <b>/mqtt</b></span></div>

<div class="chal"><b>ท้าทาย:</b> แอปของใครตอบคำถามของผู้จัดการได้ในแวบเดียว โดยไม่ต้องเลื่อนจอ?</div>

<!-- nopic-ok: หน้าเปิดส่วนกิจกรรม -->

---

## กิจกรรม 2 อ่านค่าจริงจาก Eva Kit ในโหมด Scene

<div class="play">
<div>
<div class="duo" style="grid-template-columns:1fr">
<figure><img src="img/course/s12-web-count.webp" alt="แถบล่างของ Scene อุปกรณ์ 0 เว็บ 0 ก่อนเปิดแอป อุปกรณ์ 1 เว็บ 1 หลังเปิด ป้ายแอป ต่อแล้ว Scene บนเครื่องนี้" style="max-height:330px;width:auto;max-width:100%"><figcaption>① ก่อนเปิดแอป ② หลังเปิด ③ ป้าย ต่อแล้ว</figcaption></figure>
</div>
<div class="credit">ภาพจาก BENTO Scene และแม่แบบ Mobile App</div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทาย</b> เปิดแอปโหมด scene แล้ว ช่อง <b>เว็บ</b> ของ Scene จะเพิ่มเท่าไร และช่อง <b>อุปกรณ์</b> เปลี่ยนไหม</div>
<ol class="steps" style="font-size:.74em">
<li><span>ใน <b>โปรแกรมแก้ข้อความ</b> เปิด <code>app.js</code> ไปบรรทัด 54 (<code>scene: { … url: … }</code>)</span></li>
<li><span>แก้เฉพาะเลขพอร์ตใน <code>url</code> ให้ตรงกับบรรทัด <b>WebSocket:</b> ที่จดไว้ ที่อยู่คง <code>127.0.0.1</code> เช่น <code>ws://127.0.0.1:38801/mqtt</code></span></li>
<li><span>บันทึกไฟล์</span></li>
<li><span>ใน <b>BENTO Scene</b> แถบล่างสุด จดเลขช่อง <b>เว็บ</b> ①</span></li>
<li><span>ใน <b>Chrome</b> บนโน้ตบุ๊กที่รัน Scene พิมพ์ <code>http://localhost:8000/?mode=scene</code> แล้วกด Enter</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ในหน้าแอป ป้ายหัวแอปเป็น <b>ต่อแล้ว</b> ③ การ์ด "ยังไม่มีข้อมูล" ใน <b>BENTO Scene</b> แถบล่าง ช่อง เว็บ และ อุปกรณ์ เพิ่มขึ้น 1 ②</div>
</div>
</div>

---

## กิจกรรม 2 ต่อ Eva Kit เข้า Scene (1/4): ต่อบอร์ดกับ IDE

<p style="font-size:.68em;margin:.1em 0"><b>ก่อนเริ่ม</b> บอร์ดจริงต้องใช้ Scene ที่แชร์แล้วและจับคู่บอร์ด ที่จอ <b>Eva Kit</b> ต่อ Wi-Fi วงเดียวกับโน้ตบุ๊กจากการ์ด <b>Wi-Fi Setting</b> แล้ว</p>

<div class="play" style="display:block">
<ol class="steps" style="font-size:.72em;counter-reset:st 5">
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Welcome</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าต่างที่เด้งขึ้น กด <b>PSoC Edge Eval Kit</b> (คือ Eva Kit)</span></li>
<li><span>กด ✕ มุมขวาบนของหน้าต่างนั้น</span></li>
<li><span>เสียบสาย USB ของ Eva Kit เข้าโน้ตบุ๊ก</span></li>
<li><span>ใน <b>BENTO IDE</b> มุมขวาบน กด <b>Connect</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กล่องที่เด้งขึ้น เลือก <b>KitProg3</b></span></li>
<li><span>ใน <b>BENTO IDE</b> แถบบนตรงกลาง กด <b>Python</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กล่องโค้ด วางไฟล์ <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/examples/s11_eva_field_node.py" target="_blank"><code>s11_eva_field_node.py</code></a> ของเราจากคาบ 11 แทนโค้ดทั้งหมด</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ใน BENTO IDE มุมขวาบนไม่ขึ้น <b>Disconnected</b> และบรรทัด 1 ของกล่องโค้ดคือ <code>SCENE_IP = ""</code></div>
</div>

<!-- nopic-ok: รอภาพ BENTO IDE ที่มีเลขกำกับ -->

---

## กิจกรรม 2 ต่อ Eva Kit เข้า Scene (2/4): สร้างรหัสจับคู่

<div class="play">
<div>
<div class="shot"><img src="img/steps/s11/s11-crop-share-now.webp" alt="กล่อง แชร์ในเครือข่ายนี้เลยไหม เลข 1 ปุ่ม แชร์ตอนนี้" style="max-height:200px"><div class="cap">① ปุ่ม แชร์ตอนนี้ ในกล่องของ BENTO Scene (ขั้น 17)</div></div>
<div class="tip">จับคู่บอร์ดนี้กับระบบเดียวกันไว้แล้วในคาบ 11: ข้ามขั้น 14–25</div>
</div>
<div>
<ol class="steps" style="font-size:.72em;counter-reset:st 13">
<li><span>สลับไปที่ <b>BENTO Scene</b></span></li>
<li><span>ใน <b>BENTO Scene</b> กดป้ายใต้แถบบน (<b>แชร์แล้ว · เฉพาะที่จับคู่</b> หรือ <b>เครื่องนี้เท่านั้น</b>)</span></li>
<li><span>ในกล่อง <b>แชร์และจับคู่</b> กด <b>จับคู่บอร์ด</b></span></li>
<li><span>ถ้าเด้งกล่อง <b>แชร์ในเครือข่ายนี้เลยไหม</b> กด <b>แชร์ตอนนี้</b></span></li>
<li><span>ในกล่อง <b>จับคู่บอร์ด</b> ช่อง <b>ชื่อบอร์ด</b> พิมพ์ <code>eva-&lt;เลขโต๊ะ&gt;</code></span></li>
<li><span>ช่อง <b>บทบาท</b> เลือก <b>เซนเซอร์ (ส่งค่าอย่างเดียว)</b></span></li>
<li><span>กด <b>สร้างรหัส</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ใน BENTO Scene แผ่นจับคู่แสดงรหัสและพอร์ต (ห้ามถ่ายส่งต่อ) ยังไม่มีป้ายให้จับคู่เลย: ตั้งรหัสลับก่อนด้วยปุ่ม <b>ตั้งรหัสลับแล้วแชร์ในเครือข่ายนี้</b> (คาบ 9)</div>
</div>
</div>

---

## กิจกรรม 2 ต่อ Eva Kit เข้า Scene (3/4): ให้บอร์ดใส่รหัส

<div class="play">
<div>
<div class="shot"><img src="img/steps/s11/s11-crop2-boards-list.webp" alt="รายการบอร์ดของ Scene เลข 1 ที่แถว eva-weather" style="max-height:200px"><div class="cap">① แถวบอร์ดที่จับคู่แล้วในรายการบอร์ดของ BENTO Scene (ภาพจากระบบอากาศ ของเราต้องขึ้น eva-&lt;เลขโต๊ะ&gt;)</div></div>
</div>
<div>
<ol class="steps" style="font-size:.72em;counter-reset:st 20">
<li><span>สลับไปที่ <b>BENTO IDE</b></span></li>
<li><span>ใน <b>BENTO IDE</b> แถบล่าง <b>TERMINAL</b> พิมพ์ <code>import mqtt</code> แล้วกด Enter (ไม่เห็น <code>&gt;&gt;&gt;</code> กด <b>Stop</b> ก่อน)</span></li>
<li><span>ที่ช่องเดิม พิมพ์ <code>mqtt.pair("&lt;รหัส&gt;", "&lt;IP ของ Scene&gt;", &lt;พอร์ตบนแผ่น&gt;, timeout_ms=120000)</code> แล้วกด Enter</span></li>
<li><span>สลับไปที่ <b>BENTO Scene</b></span></li>
<li><span>ใน <b>BENTO Scene</b> กล่องที่เด้งขึ้น กด <b>รับเข้า</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> TERMINAL ขึ้น <code>[PAIR] paired as</code> ตามด้วยชื่อบอร์ด และชื่อขึ้นในรายการบอร์ดของ Scene</div>
</div>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> <code>pair: wrong or expired code</code> กด <b>สร้างรหัสใหม่</b> ใน Scene · <code>pair: cannot reach the Scene</code> ตรวจ IP และ Wi-Fi วงเดียวกัน (รหัสอายุ 10 นาที)</div>

---

## กิจกรรม 2 ต่อ Eva Kit เข้า Scene (4/4): วาง 5 บรรทัดแล้วลงบอร์ด

<div class="play" style="grid-template-columns:.55fr 1.5fr">
<div>
<div class="shot"><img src="img/course/s12-ws-line.webp" alt="แผงต่อบอร์ด เลข 1 กล่อง 5 บรรทัด เลข 2 ไอคอนคัดลอก" style="max-height:400px"><div class="cap">① กล่อง 5 บรรทัด ② ไอคอนคัดลอก (ภาพตอนยังไม่แชร์ ของบอร์ดจริง BROKER ต้องไม่ใช่ 127.0.0.1)</div></div>
</div>
<div>
<ol class="steps" style="font-size:.68em;counter-reset:st 25">
<li><span>ใน <b>BENTO Scene</b> แผงซ้าย <b>ต่อบอร์ด</b> กดแถว <b>▸ วิธีต่อบอร์ดใหม่</b> (เปิดอยู่แล้ว ไม่ต้องกด)</span></li>
<li><span>ในกล่อง 5 บรรทัด กดไอคอนคัดลอกมุมขวาบน (ภาพ ②)</span></li>
<li><span>สลับไปที่ <b>BENTO IDE</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กล่องโค้ด ลากเลือกบรรทัด 1–6 ตั้งแต่ <code>SCENE_IP = ""</code> ถึง <code>PREFIX = "…"</code></span></li>
<li><span>กด Ctrl+V (Mac: ⌘+V) วางทับบรรทัด 1–6 (<code>SCENE_IP = ""</code> ถึง <code>PREFIX</code>) ด้วย 5 บรรทัดจากแผง <b>ต่อบอร์ด</b> ที่คัดลอกในขั้น 27 เช็ก: บรรทัด 1 ขึ้นต้น <code>BROKER =</code> และมี <code>PREFIX</code> บรรทัดเดียว</span></li>
<li><span>ใน <b>BENTO IDE</b> แถบบนซ้าย กด <b>Program to Device</b></span></li>
<li><span>ที่จอ <b>Eva Kit</b> มุมขวาบน รอป้าย <b>SIM</b> เปลี่ยนเป็น <b>LIVE</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอ Eva Kit ขึ้น <b>LIVE</b> และ <code>PREFIX</code> กับชื่อบอร์ดตรงกับ <code>PREFIX</code> <code>DEVICE</code> ใน <code>app.js</code></div>
</div>
</div>

---

## กิจกรรม 2 อ่านค่าจริงจาก Eva Kit ในโหมด Scene (ต่อ)

<div class="play" style="display:block">
<ol class="steps" style="font-size:.9em;counter-reset:st 32">
<li><span>ที่บอร์ด <b>Eva Kit</b> หมุนลูกบิด แล้วดูตัวเลขบนหน้าแอปเปลี่ยนตาม</span></li>
<li><span>ถอดสายของ <b>Eva Kit</b> แล้วดูหน้าแอป</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ตัวเลขตรงกับจอ Eva Kit หลังบอร์ดส่งรอบถัดไป และถอดสายแล้วการ์ดจางลง ขึ้น "ขาดการติดต่อ" เมื่อเงียบเกิน <code>STALE_S</code></div>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ป้ายค้างที่ "หลุด กำลังต่อใหม่..." พอร์ตต้องเป็นพอร์ต MQTT บวก 6200 และมี <code>/mqtt</code> <b>บอร์ดมีปัญหา</b> ส่ง telemetry แทนบอร์ดด้วย MQTT Explorer ใน <b>งานรวม ทาง B</b> หยุดส่งแล้วรอ <code>STALE_S</code> ก็เห็นค่าเก่าแบบเดียวกัน reTerminal: หน้าถัดไป</div>

<div class="shot"><img src="img/steps/s12/s12-p25-stale-zoom.webp" alt="ข้อความขาดการติดต่อ 18 วินาที ค่าเก่า ใต้ป้ายปกติ ในการ์ดที่จางลง" style="max-height:200px"><div class="cap">① การ์ดจางลงและขึ้นขาดการติดต่อ เมื่อเงียบเกิน STALE_S (ภาพจากโหมดทดลอง ข้อมูลจำลอง ใช้แทนภาพการถอดสายจริง)</div></div>

---

## กิจกรรม 2 ต่อ ขั้นของ reTerminal และเมื่อต่อไม่ได้

<div class="play">
<div>
<div class="shot"><img src="img/steps/s12/s12-p22-gap.webp" alt="แอปโหมด scene ป้ายส่งต่อให้ reTerminal เปิด (②) และจอ reTerminal ขึ้นค่าจาก Eva Kit (③)" style="height:300px"></div>
<div class="credit">เลข ② ③ ในภาพตรงกับขั้นทางขวา (① ตั้งค่าในไฟล์ ไม่อยู่ในภาพ) ภาพนี้เป็นภาพสองภาพวางคู่กัน</div>
</div>
<div>
<div class="coach"><b>reTerminal: โค้ชสาธิต (ถ้าบอร์ดพร้อม)</b><br>① ใน <b>app.js</b> โค้ชตั้ง <code>RET</code> ใน <code>CONFIG</code> เป็นชื่อที่จับคู่ของ reTerminal<br>② ใน <b>หน้าแอป</b> ด้านบน ป้าย <b>ส่งต่อให้ reTerminal: เปิด</b> ขึ้น<br>③ ที่จอ <b>reTerminal</b> ดูว่าขึ้นค่าจาก Eva Kit หรือไม่<br>ผลดูบนจอจริงกับโค้ช ผู้เรียนไม่ต้องจับคู่เอง</div>
<div class="tip"><b>บอร์ดมีปัญหา:</b> ใช้ทาง B (ส่งค่าด้วยมือ) ในหน้าถัดไป</div>
</div>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ① ต่อไม่ได้: ลืม +6200 หรือ <code>/mqtt</code> ② เปิดหน้าแอปจาก <code>http://localhost:8000</code> บนเครื่องที่รัน Scene เท่านั้น (Scene รับหน้าเว็บจากเครื่องนี้ทุกพอร์ต) ③ ต่อได้แต่ไม่มีค่า: เทียบบรรทัดท้ายแอปกับแผงข้อความ MQTT ④ ชื่อ reTerminal ไม่ใช่ <code>ret-07</code>: เติม <code>&amp;ret=&lt;ชื่อที่จับคู่&gt;</code> ท้ายที่อยู่หน้าแอป</div>

---
## กิจกรรม 2 ต่อ โค้ชสาธิต 5 นาที: ค่าเก่าในตัวอย่างหน้างาน hmi-elder-care-scene-basic

<div class="play" style="grid-template-columns:.8fr 1.5fr">
<div>
<div class="duo" style="grid-template-columns:1fr">
<figure><img src="img/ex/hmi-elder-care-scene-basic.webp" alt="จอบ้านพักผู้สูงอายุ 20 เตียง มีเรียกที่ยังเปิด ป้ายสถานะมุมล่างซ้ายเป็น SIM และปุ่มรับทราบเตือน" style="max-height:150px"><figcaption style="font-size:.7em">Emulator (ขั้น 8–9)</figcaption></figure>
<figure><img src="img/course/rt_board_hmi-elder-care-scene-basic.webp" alt="จอ reTerminal จริงของตัวอย่าง hmi-elder-care-scene-basic ป้ายมุมล่างซ้าย SIM Set SCENE_IP first" style="max-height:150px"><figcaption style="font-size:.7em">reTerminal จริง (ขั้น 6–7 ภาพของโค้ช)</figcaption></figure>
</div>
<div class="credit">ภาพจาก Emulator และจอ reTerminal จริง <a href="https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic" target="_blank">hmi-elder-care-scene-basic</a> ป้ายมุมล่างซ้ายคือป้ายสถานะ (SIM ทั้งคู่)</div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทาย</b> ถ้าข้อมูลเรียกพยาบาลหายไป จอนี้จะโชว์ตัวเลขปกติ หรือขึ้นป้ายอะไร</div>
<p style="font-size:.72em;margin:.1em 0">โค้ชทำบนจอหน้าห้อง ผู้เรียนทำตามบนบอร์ดของตัวเอง</p>
<ol class="steps" style="font-size:.62em">
<li><span>ใน <b>เบราว์เซอร์</b> เปิดลิงก์ <a href="https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic" target="_blank"><code>hmi-elder-care-scene-basic</code></a></span></li>
<li><span>ใน <b>BENTO IDE</b> กล่องตัวอย่าง กด <b>Open in Python</b></span></li>
<li><span>ถ้าขึ้นหน้าเลือกบอร์ด กด <b>PSoC Edge Eval Kit</b> (Eva Kit / Dev Kit) หรือ <b>BENTO RPi (reTerminal)</b></span></li>
<li><span>Eva Kit: เสียบสาย USB แล้วใน <b>BENTO IDE</b> มุมขวาบน กด <b>Connect</b></span></li>
<li><span>ในกล่องที่เด้งขึ้น เลือก <b>KitProg3</b></span></li>
<li><span>ใน <b>BENTO IDE</b> แถบบนซ้าย กด <b>Program to Device</b> (reTerminal ครั้งแรกพิมพ์ BENTO PIN)</span></li>
<li><span>ที่จอ <b>บอร์ด</b> ดูป้ายมุมล่างซ้าย</span></li>
<li><span><b>บอร์ดมีปัญหา</b> (แทนขั้น 4–7): ใน <b>BENTO IDE</b> เหนือกล่องโค้ด กด <b>▶ Run on Emulator</b></span></li>
<li><span>ในแผง <b>BENTO Emulator</b> ทางขวา ดูป้ายมุมล่างซ้ายของจอ</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ป้ายสถานะเป็นข้อความ ไม่ใช่เลขปกติ (บอร์ดจริง: <b>SIM  Set SCENE_IP first</b>)</div>
</div>
</div>

---
## กิจกรรม 2 ต่อ โค้ชสาธิต 5 นาที: ค่าเก่าในตัวอย่างหน้างาน hmi-elder-care-scene-basic (ต่อ)

<div class="cols">
<div class="c55">

<div class="play" style="display:block">
<ol class="steps" style="font-size:.9em;counter-reset:st 9">
<li><span>อ่านโค้ด <code>draw_link()</code> บรรทัด 874–887: ป้ายมี 5 แบบ ยังไม่มีข้อมูล SIM LOST STALE ค่าเก่า LIVE<br>อ่านบรรทัด 78 <code>STALE_MS = 300000</code> เทียบกับ <code>STALE_S: 15</code> ของแอปเรา</span></li>
<li><span>อ่าน <code>on_sec_takeover()</code> บรรทัด 624–626: ถ้า <code>feed_lost()</code> ให้ใส่ <code>call_feed_lost</code> ในรายการเตือน</span></li>
</ol>
</div>

<div class="dots">

① `draw_link()` (บรรทัด 874–887) → เลือกป้ายสถานะมุมล่างซ้าย ในภาพขึ้น SIM เพราะยังไม่ต่อ Scene
② `STALE_MS = 300000` (บรรทัด 78) → เกินเวลานี้ป้ายที่ ① เปลี่ยนเป็น STALE ค่าเก่า (ภาพนี้ยังไม่ถึงเวลา ป้ายจึงยังขึ้น SIM)
③ `on_sec_takeover()` (บรรทัด 624–626) → เติม call_feed_lost ลงรายการเตือนฝั่งขวา ในภาพยังขึ้น ไม่มีเตือน

</div>

</div>
<div>

<div class="shot"><img src="img/steps/s12/s12-p28-elder-marks.webp" alt="ส่วนล่างของจอบ้านพักผู้สูงอายุ ป้ายสถานะ SIM มุมล่างซ้าย และกล่องไม่มีเตือน เรียก 0 เชือกดึง 0 ลุกเตียง 0 ทางขวา" style="max-height:240px"><div class="cap">ภาพจาก BENTO Emulator ตัวอย่าง hmi-elder-care-scene-basic เลขแดงตรงกับกล่องเหลืองด้านล่าง</div></div>

</div>
</div>

---

## กิจกรรม 2 ต่อ โค้ชสาธิต 5 นาที: ค่าเก่าในตัวอย่างหน้างาน hmi-elder-care-scene-basic (ต่อ 2)

<div class="play" style="display:block">
<ol class="steps" style="font-size:.9em;counter-reset:st 11">
<li><span>กด <b>เริ่ม</b> ที่ภารกิจ <code>sec_takeover</code> ในแท็บ <b>ภารกิจ</b> ของ Scene แล้วดูการ์ดผ่าน</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ตัวเลขเวลาของตัวอย่างกับของแอปต่างกัน แต่หลักเดียวกัน: เงียบเกินเวลาที่ตั้ง ต้องขึ้นป้ายค่าเก่า <code>sec_takeover</code> ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10</div>
</div>

<div class="shot"><img src="img/steps/s12/s12-p28b-mission-pass.webp" alt="แท็บภารกิจของ Scene การ์ดภารกิจขึ้นคำว่าผ่าน พร้อมรายการเงื่อนไขที่ผ่านแล้ว" style="max-height:280px"><div class="cap">แท็บ ภารกิจ ของ Scene เมื่อภารกิจผ่าน (ภาพนี้เป็นภารกิจตัวอย่างของถังน้ำ ไม่ใช่ sec_takeover ใช้ดูว่าการ์ดผ่านหน้าตาอย่างไร)</div></div>

---
## กิจกรรม 3 ส่งคำสั่งรับทราบ 1 คำสั่งที่ปลอดภัย

<div class="play">
<div>
<div class="duo" style="grid-template-columns:1fr">
<figure><img src="img/course/s11-act3-acked.webp" alt="เลข 1 ที่การ์ดค่าที่ขึ้นอันตรายสีแดง เลข 2 ที่ปุ่มรับทราบเตือนและข้อความบอร์ดรับแล้ว คำสั่ง 1"><figcaption>ตอนบอร์ดตอบ: ① การ์ดค่าเป็นสีแดง อันตราย ② กดแล้วได้ ack</figcaption></figure>
</div>
<div class="credit">ภาพจากแม่แบบ Mobile App ในโหมดทดลอง ขนาดมือถือ เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทาย</b> ถอดสาย Eva Kit แล้วกดรับทราบ แอปจะขึ้นอะไรหลัง 5 วินาที</div>
<ol class="steps" style="font-size:.74em">
<li><span><b>Eva Kit:</b> หมุนลูกบิดจนอันตราย (85 ขึ้นไป) แถบแดงบนแอปขึ้น</span></li>
<li><span>กด <b>รับทราบเตือน</b> อ่านหน้าต่างยืนยัน <code>ส่ง "รับทราบเตือน" ไปที่ eva-07?</code> แล้วกด <b>OK</b><br>ใต้ปุ่มขึ้น "บอร์ดรับแล้ว คำสั่ง #n" จอ Eva Kit ขึ้น "รับทราบแล้ว"</span></li>
<li><span>Scene แผง <b>ข้อความ MQTT</b> (เปิด <b>แผงช่าง</b> ก่อน) ดูแถว <code>…/cmd</code> แล้ว <code>…/ack</code> ที่ <code>id</code> ตรงกัน</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ยืนยัน → ส่ง → <code>ack</code> ครบหนึ่งรอบ</div>
</div>
</div>

---
## กิจกรรม 3 ส่งคำสั่งรับทราบ 1 คำสั่งที่ปลอดภัย (ต่อ)

<div class="play">
<div>
<div class="duo" style="grid-template-columns:1fr">
<figure><img src="img/course/s11-act3-noack.webp" alt="เลข 4 ที่ข้อความไม่มีคำตอบใน 5 วินาที อย่าเชื่อว่าสำเร็จ"><figcaption>④ ตอนไม่มีคำตอบ: ต้องไม่บอกว่าสำเร็จ</figcaption></figure>
</div>
<div class="tip"><b>บอร์ดมีปัญหา</b> เปิด <code>?mode=demo</code> รอแถบแดง กดรับทราบเตือน ได้ครบยืนยัน ส่ง "บอร์ดรับแล้ว" (บอร์ดทดลองตอบให้) ขั้นเงียบทำใน <b>งานรวม ทาง B</b> โดยไม่ Publish <code>ack</code> ตัวอย่าง <code>aiot-s04-13-confirm-before-acting</code> อยู่ในหน้า "คำสั่งต้องมีคำยืนยัน: เงียบไม่ใช่สำเร็จ"</div>
</div>
<div>
<ol class="steps" style="font-size:.74em;counter-reset:st 3">
<li><span><b>Eva Kit:</b> ถอดสายแล้วกด <b>รับทราบเตือน</b> อีกครั้ง กด <b>OK</b><br>ใน <code>app.js</code> คลิกท้ายบรรทัด 21 (<code>//   - ...</code>) กด Enter เติมตาราง <b>ทุก topic ทุกคำสั่ง</b> ทีละบรรทัด ขึ้นต้นด้วย <code>//</code></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> บอร์ดปิดแล้วใต้ปุ่มขึ้น "ไม่มีคำตอบใน 5 วินาที อย่าเชื่อว่าสำเร็จ" อธิบายตารางให้โค้ชฟังได้โดยไม่ต้องอ่าน</div>
</div>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ① ขึ้น "ยังไม่ได้ต่อ broker" แปลว่าป้ายยังไม่เป็น ต่อแล้ว ② มี <code>cmd</code> แต่ไม่มี <code>ack</code> แปลว่าหัวข้อ cmd ของแอปกับบอร์ดไม่ตรงกัน</div>

---

## หัวใจของโค้ด กิจกรรม 3: ยืนยัน → ส่ง → รอ ack

<div class="cols">
<div class="c55">

```javascript
// app.js sendAck() (ย่อ)
const ok = window.confirm("ส่ง \"รับทราบเตือน\" ไปที่ " + DEVICE + "?"); // ①
if (!ok) { setMsg("ยกเลิก ไม่ได้ส่ง", ""); return; }
S.pending = { id, at: Date.now(), timer: setTimeout(() => {
  setMsg("ไม่มีคำตอบใน 5 วินาที อย่าเชื่อว่าสำเร็จ ...", "bad"); // ②
  S.pending = null;
}, CONFIG.ACK_WAIT_MS) };
S.client.publish(T.cmd, text, { qos: 0, retain: false });
```

```javascript
// app.js onAck() (ย่อ)
const id = num(d.id);
if (!S.pending || id !== S.pending.id) return;   // ③ ต้องเป็นคำตอบของคำสั่งนี้
clearTimeout(S.pending.timer);
```

</div>
<div>
<div class="shot"><img src="img/steps/s12/s12-p31-ack-flow.webp" alt="ซ้าย ปุ่มรับทราบเตือนสีแดงกับข้อความไม่มีคำตอบใน 5 วินาที ขวา ปุ่มรับทราบเตือนกับข้อความบอร์ดรับแล้ว คำสั่ง 1" style="max-height:240px"><div class="cap">ภาพจากแม่แบบแอป เลขแดงตรงกับกล่องเหลือง ① ปุ่ม ② ข้อความเมื่อไม่มีคำตอบ ③ บอร์ดรับแล้ว</div></div>
<div class="dots">

① `window.confirm(...)` → กล่องถามก่อนส่ง (เกิดตอนกดปุ่มรับทราบเตือน ในภาพคือปุ่มแดง)
② `setTimeout(..., CONFIG.ACK_WAIT_MS)` → นับ 5 วินาที หมดเวลาแล้วขึ้นข้อความแดง ไม่ใช่ขึ้นว่าสำเร็จ
③ `id !== S.pending.id` → ack ที่ id ตรงเท่านั้น จึงขึ้น บอร์ดรับแล้ว สีเขียว

</div>
</div>
</div>

---
## กิจกรรม 4 เพิ่ม 1 อย่างที่ผู้จัดการอยากเห็น

<div class="play">
<div>
<div class="duo">
<figure><img src="img/course/myscene-s12-app.webp" alt="ส่วนหน้างานของแอปขึ้นหัวข้อ machine_control/press/state เทียบกับแถวในแผงข้อความ MQTT" style="background:#0d1117"><figcaption>การ์ด <b>หน้างาน</b> ที่ใส่ <code>SCENE_TOPICS</code> แล้ว</figcaption></figure>
<figure><img src="img/ex/hmi-elder-care-scene-basic.webp" alt="จอบ้านพักผู้สูงอายุ นับเรียกที่ยังเปิด และค้างกี่วินาที"><figcaption>ไอเดียจากจอตัวอย่าง <code>hmi-elder-care-scene-basic</code>: เรียกที่ยังเปิด ค้างนานเท่าไร</figcaption></figure>
</div>
<div class="credit">ภาพจากแม่แบบ Mobile App และ BENTO Emulator</div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทำเอง</b> เป้า: ผู้จัดการเห็นสิ่งที่เขาอยากรู้เพิ่ม 1 อย่าง โดยไม่ต้องเลื่อนจอ</div>
<ol class="steps" style="font-size:.76em">
<li><span>เลือก 1 อย่างจากการบ้าน "ผู้จัดการอยากรู้ 3 อย่าง" เช่น <code>SCENE_TOPICS</code> (หัวข้อ <code>"elder/alarms"</code> ที่ <code>hmi-elder-care-scene-basic</code> ใช้ ตามบรรทัด 98) นับครั้งที่อันตราย เวลารอรับทราบนานสุด CSV</span></li>
<li><span>เขียนเองทีละอย่าง เพิ่มเสร็จหนึ่งอย่างแล้วโหลดหน้าใหม่ทดสอบก่อนเพิ่มอย่างถัดไป อธิบายทุก topic ที่ใช้ได้</span></li>
</ol>
</div>
</div>

---
## กิจกรรม 4 เพิ่ม 1 อย่างที่ผู้จัดการอยากเห็น (ต่อ)

<div class="cols">
<div class="c60">

<div class="play" style="display:block">
<ol class="steps" style="font-size:.9em;counter-reset:st 2">
<li><span>F12 › Console ไม่มีสีแดง ทดสอบโหมด demo แล้วโหมด scene</span></li>
<li><span>บันทึกการต่อยอดทับบรรทัด 21 (<code>//   - ...</code>) ของ <code>app.js</code> แล้วใน Chrome เลือก <b>ติดตั้ง</b> เป็นแอป</span></li>
</ol>
<div class="see"><b>ผ่านเมื่อ</b> สิ่งที่เพิ่มทำงานในโหมด demo (มีบอร์ด: กับค่าจริงด้วย) เปิดจากไอคอนที่ติดตั้งได้ โค้ชชี้บรรทัดที่เพิ่ม 1 บรรทัด แล้วอธิบายได้</div>
<div class="tip"><b>บอร์ดมีปัญหา</b> ทำให้ครบในโหมด demo กับโหมด class (ส่ง JSON ด้วย MQTT Explorer แทนบอร์ด)</div>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ① แท็กหรือเครื่องหมายแปลก ๆ ขึ้นบนการ์ด: ใส่ข้อความจาก MQTT ด้วย <code>textContent</code> ไม่ใช้ <code>innerHTML</code> ② ไม่เห็นเมนูติดตั้ง: เปิดจาก <code>http://localhost</code> บนโน้ตบุ๊ก (มือถือที่เปิดผ่าน <code>http://&lt;IP&gt;</code> ติดตั้งไม่ได้) ③ เพิ่มแล้วแอปค้างหรือ Console ขึ้นสีแดง: ลบสิ่งที่เพิ่มล่าสุดออก ให้แอปกลับมาทำงานก่อน แล้วเพิ่มกลับทีละอย่าง ทดสอบโหมด demo ทุกครั้ง</div>

</div>
<div>

<div class="shot"><img src="img/steps/s12/s12-p33-chart-zoom.webp" alt="ส่วนกราฟค่าล่าสุดและส่วนหน้างานของแม่แบบแอปก่อนเพิ่มอะไร" style="max-height:300px"><div class="cap">ภาพใกล้เคียงที่สุดที่มี: ส่วนล่างของแม่แบบก่อนเพิ่มสิ่งใหม่ ใช้เทียบ (ยังไม่มีภาพของที่เพิ่มแล้วหรือหน้าต่างติดตั้ง)</div></div>

</div>
</div>

---

## งานรวม: เปิดแอปบนมือถือจริงของผู้จัดการ

<div class="play" style="grid-template-columns:.7fr 1.5fr">
<div>
<div class="shot"><img src="img/steps/s12/s12-p27-gap.webp" alt="แอปผู้จัดการบนหน้าจอขนาดมือถือ แถบเตือนอันตราย (②) ปุ่มรับทราบเตือน (③) และข้อความบอร์ดรับแล้ว (④)" style="height:330px"></div>
<div class="credit">เลข ② ③ ④ ตรงกับขั้นทางขวา (① คือแถบที่อยู่ ไม่อยู่ในภาพ) ภาพนี้ถ่ายจาก Chrome ที่จำลองจอมือถือ ค่าและคำตอบรับในภาพส่งด้วยมือแทนบอร์ด (ทาง B)</div>
</div>
<div>
<div class="lead" style="background:#e3f2fd;color:#124e78;font-size:.7em">เป้า: ผู้จัดการเห็นค่าจริงบนมือถือของตัวเอง ทาง B (โบรกเกอร์ห้องเรียน) เป็นทางหลัก ทาง A ใช้เมื่อโค้ชยืนยันว่าสะพานของ Scene ใช้ได้</div>
<ol class="steps" style="font-size:.68em">
<li><span>ทำทาง B ขั้น 1–6 (หน้าถัดไป) บนโน้ตบุ๊กให้ป้ายเป็น <b>ต่อแล้ว</b> ก่อน</span></li>
<li><span>หา IP โน้ตบุ๊กที่ช่อง <b>IP เครื่องนี้</b> ในแผง <b>ต่อบอร์ด</b> ของ Scene ถ้าขึ้น 127.0.0.1 ให้ใช้ IP ของโน้ตบุ๊กในวง Wi-Fi (ดูในตั้งค่าเครือข่ายของเครื่อง) และรู้ไว้ว่าการแชร์เปิดให้เครื่องในวงเดียวกันเห็น Scene</span></li>
<li><span>มือถือเข้า Wi-Fi วงเดียวกัน เปิด Chrome พิมพ์ <code>http://&lt;IP โน้ตบุ๊ก&gt;:8000/</code> ①</span></li>
<li><span>ส่งค่าอันตราย ดูแถบแดง ② กด <b>รับทราบเตือน</b> ③ รอ "บอร์ดรับแล้ว" ④</span></li>
</ol>
<div class="boss" style="color:#37474f;font-size:.66em"><b>ผ่านเมื่อ</b> มือถือจริงแสดงค่าจริง (ไม่ใช่ demo) แถบเตือน และรับทราบได้ <code>ack</code> บอกได้ว่าทางที่เลือกใครอ่านข้อมูลนี้ได้บ้าง ทาง A มือถืออ่านอย่างเดียว กดรับทราบจากโน้ตบุ๊ก</div>
</div>
</div>

---

## งานรวม: เปิดแอปบนมือถือจริงของผู้จัดการ (ต่อ)

<div class="ifnot" style="font-size:.62em"><b>ถ้าไม่เห็นแบบนี้:</b> ① มือถือเปิดหน้าไม่ขึ้น: อยู่คนละ Wi-Fi หรือ firewall ของโน้ตบุ๊กกันพอร์ต 8000 ② หน้าขึ้นแต่ป้ายไม่เป็น ต่อแล้ว: พิมพ์รหัสผ่านในแอปบนมือถืออีกครั้ง ③ มือถือติดตั้งเป็นแอปไม่ได้ เป็นเรื่องปกติของ <code>http://&lt;IP&gt;</code> ติดตั้งบนโน้ตบุ๊กที่ localhost ④ เสร็จแล้วกด Ctrl+C ในหน้าต่างที่รัน <code>http.server</code> ระหว่างที่รันอยู่ คนใน Wi-Fi เดียวกันเปิดโฟลเดอร์ <code>my-app</code> ได้ ส่งภาพจอมือถือ: ปิดทึบ IP ชื่อ Wi-Fi และชื่อผู้ใช้ก่อน</div>

<div class="shot"><img src="img/steps/s12/s12-p35-badge-noconn.webp" alt="หัวแอปที่ป้ายขึ้นหลุด กำลังต่อใหม่ แทนที่จะเป็นต่อแล้ว" style="max-height:200px"><div class="cap">① ป้ายที่ไม่ใช่ ต่อแล้ว (ภาพจากหน้าจอแอปโหมด scene ที่ต่อไม่ได้ ใช้แทนภาพมือถือจริง เพราะภาพมือถือมี IP ต้องปิดทึบ)</div></div>

---
## งานรวม ทาง B: โบรกเกอร์ห้องเรียน แทนบอร์ดด้วย MQTT Explorer แล้วเปิดบนมือถือ

<div class="play">
<div>
<div class="duo" style="grid-template-columns:1fr">
<figure><img src="img/steps/s12/s12-p29-gap.webp" alt="แอปที่ตั้งชื่อผู้ใช้แล้ว ป้ายต่อแล้ว โบรกเกอร์ห้องเรียน ป้ายรอ eva-07 และการ์ดขึ้น ยังไม่มีข้อมูล (③)" style="height:260px"><figcaption>ผลของขั้น 3 (เลข ③ ในภาพ): ป้ายต่อแล้ว การ์ดยังไม่มีข้อมูล ขั้น 1–2 ทำในไฟล์ ไม่อยู่ในภาพ</figcaption></figure>
</div>
<div class="credit">ชื่อผู้ใช้ในหัวข้อบนจอถูกปิดด้วยกล่องทึบ ชื่อจริงของคุณมาจากหน้า /me (ใช้ได้เฉพาะ a-z 0-9 และ _ ไม่มีขีดกลาง)</div>
</div>
<div>
<ol class="steps" style="font-size:.74em">
<li><span>เปิด <b>broker.bentoedge.com/me</b> ดูชื่อผู้ใช้ (รหัสผ่านอยู่บนบัตร ไม่เขียนลงไฟล์)</span></li>
<li><span><code>app.js</code> ตั้ง <code>CLASS_USER</code> = <code>"&lt;ชื่อผู้ใช้&gt;"</code> (พิมพ์เล็ก) บันทึกไฟล์</span></li>
<li><span>เปิด <code>http://localhost:8000/</code> พิมพ์รหัสผ่านในช่องของแอป Chrome ถามบันทึกรหัสผ่าน กด <b>ไม่</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ขั้น 3 ป้ายหัวแอปเป็น <b>ต่อแล้ว</b> โบรกเกอร์ห้องเรียน การ์ด "ยังไม่มีข้อมูล" (ไม่ใช่ 0)</div>
</div>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ป้ายขึ้น "ตั้ง CLASS_USER ใน app.js ให้ครบ" แก้ตัวยึดเป็นชื่อผู้ใช้พิมพ์เล็ก ขึ้น auth หรือ password ผิด: หยุด อย่าลองวน ตรวจบัตร บัตรหาย กด <b>ขอรหัสผ่าน MQTT ใหม่</b> ที่ /me</div>

---
## งานรวม ทาง B: โบรกเกอร์ห้องเรียน แทนบอร์ดด้วย MQTT Explorer แล้วเปิดบนมือถือ (ต่อ)

<div class="play">
<div>
<div class="duo" style="grid-template-columns:1fr">
<figure><img src="img/course/s11-pathb-ide.webp" alt="BENTO IDE เลข 1 ที่บรรทัดตั้งค่าหัวไฟล์ เลข 2 ที่ปุ่ม Run on Emulator ป้าย LIVE และบรรทัดใน TERMINAL" style="max-height:230px"><figcaption>ใช้บอร์ดแทน MQTT Explorer ได้: เลข 1 <code>USE_CLASS_BROKER = True</code> เลข 2 กด Program to Device (ในภาพคือปุ่ม Run on Emulator บอร์ดมีปัญหา: กดปุ่มนี้แทน)</figcaption></figure>
</div>
</div>
<div>
<ol class="steps" style="font-size:.74em;counter-reset:st 3">
<li><span>MQTT Explorer: Host <code>broker.bentoedge.com</code> Port <code>8886</code> ชื่อผู้ใช้และรหัสผ่านของตัวเอง เปิด Encryption (tls) กด Connect แล้ว subscribe <code>bento/&lt;ชื่อผู้ใช้&gt;/#</code> (เครื่องส่วนกลาง: ใช้เสร็จลบการเชื่อมต่อ) MQTT Explorer ที่พอร์ต 8886 ใช้ได้ทั้งสองทาง แต่ยังไม่ได้ทดสอบกับ broker ห้องเรียน</span></li>
</ol>
</div>
</div>

<div class="tip" style="font-size:.66em">หน้าเว็บต้องใช้ <code>wss</code> ใช้พอร์ต <code>1884</code> ไม่ได้ TLS พอร์ต <code>8886</code> ใช้ได้กับ Eva Kit เฟิร์มแวร์ 1.13.4 ขึ้นไป reTerminal โมดูล MQTT ใช้พอร์ต <code>1884</code> (ไม่เข้ารหัส) โค้ชบอกค่าที่ใช้ <b>ห้าม commit รหัสผ่านลง repo หรือหน้าที่แชร์</b> <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/CLASS_BROKER_th.md" target="_blank">ค่าที่ต้องใช้ topic และเมื่อต่อไม่ได้</a></div>

---
## งานรวม ทาง B: โบรกเกอร์ห้องเรียน แทนบอร์ดด้วย MQTT Explorer แล้วเปิดบนมือถือ (ต่อ 2)

<div class="play" style="display:block">
<ol class="steps" style="font-size:.9em;counter-reset:st 4">
<li><span>Publish ไปหัวข้อท้ายหน้าแอป <code>.../elder/dev/eva-07/telemetry</code> เช่น <code>{"dev":"eva-07","seq":2,"level":92,"lvl":2,"alarms":["value_high"]}</code> (ไม่ติ๊ก retain)</span></li>
<li><span>กด <b>รับทราบเตือน</b> กด <b>OK</b> ดูแถว <code>.../cmd</code> แล้วตอบที่ <code>.../ack</code> ด้วย <code>{"id":1,"ok":1,"why":"acked"}</code> (<code>id</code> ตรงกับใน <code>cmd</code>)</span></li>
<li><span>มือถือเข้า Wi-Fi วงเดียวกับโน้ตบุ๊ก เปิด <code>http://&lt;IP โน้ตบุ๊ก&gt;:8000/</code> พิมพ์รหัสผ่านอีกครั้ง Chrome ถามบันทึก กด <b>ไม่</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ขั้น 5 แถบแดงขึ้น ขั้น 6 "บอร์ดรับแล้ว"</div>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ส่งแล้วแอปเงียบ: หัวข้อต้องตรงกับท้ายหน้าแอปทุกตัวอักษร "ไม่มีคำตอบ": ตอบ ack ภายใน 5 วินาที</div>

<div class="shot"><img src="img/steps/s12/s12-p38-red-then-acked.webp" alt="ซ้าย แถบแดงอันตราย value_high ขวา ข้อความบอร์ดรับแล้ว คำสั่ง 1" style="max-height:170px"><div class="cap">① แถบแดงของขั้น 5 ② บอร์ดรับแล้ว ของขั้น 6 (ภาพจากแม่แบบแอปที่ถ่ายตอนใช้บอร์ดทดลอง หน้าจอเหมือนกับทาง B)</div></div>

---

## งานรวม ทาง A: สะพานของ Scene ไป broker ภายนอก

<div class="play">
<div>
<div class="duo">
<figure><img src="img/course/s12-bridge.webp" alt="เลข 1 สวิตช์ส่งต่อไปยังโบรกเกอร์ภายนอก เลข 2 broker.emqx.io TLS 8883 wss 8084 เลข 3 รหัสกลุ่มที่ปิดไว้ ปุ่มรหัสใหม่"><figcaption>① สวิตช์ ② โบรกเกอร์สาธารณะ ③ รหัสกลุ่ม</figcaption></figure>
<figure><img src="img/guide/bridge_filter_th.svg" alt="สะพานไม่ส่ง security sys online sim และหัวข้อที่มีคำว่า trust ใครรู้รหัสกลุ่มอ่านได้" style="background:#fff"><figcaption>สะพานกรองอะไร ใครรู้รหัสกลุ่มอ่านได้</figcaption></figure>
</div>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 (สวิตช์ยังปิด รหัสกลุ่มปิดไว้) ภาพขวาจากคู่มือ BENTO Scene ภาคผนวก สะพานไปยังโบรกเกอร์ภายนอก</div>
</div>
<div>
<ol class="steps" style="font-size:.74em">
<li><span>Scene <b>ตั้งค่า</b> › <b>การเชื่อมต่อ</b> › <b>โบรกเกอร์ภายนอก</b> เปิดสวิตช์ <b>ส่งต่อไปยังโบรกเกอร์ภายนอก</b> ① จด <b>รหัสกลุ่ม</b> ③</span></li>
<li><span>ใน <code>app.js</code> บรรทัด <code>bridge: {</code> (บรรทัด 57) ตั้ง <code>url</code> = <code>"wss://broker.emqx.io:8084/mqtt"</code> ตามช่อง <b>โบรกเกอร์สาธารณะ</b> ② และ <code>root</code> = <code>"bento/&lt;รหัสกลุ่ม&gt;/"</code></span></li>
<li><span>มือถือเข้า Wi-Fi วงเดียวกับโน้ตบุ๊ก เปิด <code>http://&lt;IP โน้ตบุ๊ก&gt;:8000/?mode=bridge</code> (IP คือช่อง <b>IP เครื่องนี้</b> ในแผง <b>ต่อบอร์ด</b>)</span></li>
<li><span>มือถือ<b>อ่านอย่างเดียว</b> กดรับทราบและดูคำตอบที่แอปบนโน้ตบุ๊ก</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ป้ายหัวแอปบนมือถือขึ้น "ต่อแล้ว" พร้อมชื่อทาง สะพาน Scene → broker สาธารณะ และค่าจาก Eva Kit ขึ้นตามจอ</div>
<div class="warn"><b>รหัสกลุ่มไม่ใช่รหัสผ่าน</b> TLS กันแค่ทางระหว่าง Scene กับ broker ใช้กับข้อมูลฝึกเท่านั้น</div>
</div>
</div>

---

## งานรวม ทาง A: สะพานของ Scene ไป broker ภายนอก (ต่อ)

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ไม่มีค่า หัวข้อต้องขึ้นต้น <code>bento/&lt;รหัสกลุ่ม&gt;/</code> มือถือเปิดหน้าแอปได้แต่ต่อ broker ไม่ได้ ดูว่า <code>url</code> ขึ้นต้นด้วย <code>wss://</code></div>

<div class="shot"><img src="img/steps/s12/s12-p40-bridge-group.webp" alt="ช่องตั้งค่าสะพานของ Scene โบรกเกอร์สาธารณะ และช่องรหัสกลุ่มที่ปิดทึบไว้" style="max-height:250px"><div class="cap">① ช่อง รหัสกลุ่ม ในตั้งค่าสะพานของ Scene (ช่องรหัสถูกปิดทึบในภาพ) หัวข้อจะขึ้นต้นด้วย bento/&lt;รหัสกลุ่ม&gt;/</div></div>

---

## ความสามารถเพิ่มเติม (ไม่บังคับ) และลองต่อเอง

<div class="cols">
<div>
<div class="quest"><b class="lv">เพิ่มเติม 1</b> แจ้งเตือนบนเครื่อง: กด "เปิดการแจ้งเตือนบนเครื่องนี้" ทำให้อันตราย ปิดแอปแล้วยังเตือนไหม ต่างจาก push จากเซิร์ฟเวอร์อย่างไร</div>
<div class="quest"><b class="lv">เพิ่มเติม 2</b> ดู Eva Kit 2 ตัว (เพื่อนสายเดียวกันที่ยินยอม) ด้วย <code>DEVICE</code> สองค่า โดยไม่ใช้ wildcard</div>
<div class="quest"><b class="lv">ภารกิจกลุ่ม D1</b> ติดตามแม่พิมพ์: พิมพ์รหัสแม่พิมพ์บนจอ Eva Kit / Dev Kit แบบ <a href="https://ide.bentoedge.com/?example=aiot-s09-11-two-fields-one-keyboard" target="_blank"><code>aiot-s09-11-two-fields-one-keyboard</code></a> ส่งเป็น JSON แล้วให้แอปแสดงรหัสล่าสุดผ่าน <code>SCENE_TOPICS</code> ผู้จัดการเห็นว่าแม่พิมพ์ไหนอยู่ที่เครื่องไหน</div>
</div>
<div>
<div class="shot"><img src="img/ex/aiot-s12-07-spangroup-event-log.webp" alt="แถบบันทึกเหตุการณ์บนจอ เวลาและเหตุ" style="max-height:240px"></div>
<div class="quest"><b class="lv">ลองต่อเอง</b> บันทึกเหตุการณ์บนจอ <a href="https://ide.bentoedge.com/?example=aiot-s12-07-spangroup-event-log" target="_blank"><code>aiot-s12-07-spangroup-event-log</code></a> แถบเวลาและเหตุ ถ้าแอปมีรายการแบบนี้ ผู้จัดการย้อนดูได้ว่าอะไรเกิดก่อนหลัง</div>
<div class="credit">ภาพจาก BENTO Emulator</div>
</div>
</div>

---

## สนามของฉัน: ต่อตัวอย่างของกลุ่มเข้า Scene (1/2): Emulator จับคู่กับ Scene

<p style="font-size:.66em;margin:.1em 0">ใช้ทางนี้บน <b>BENTO Emulator</b> เมื่อ Scene แชร์แล้ว ทำครั้งเดียวต่อเบราว์เซอร์ บอร์ดจริงใช้ทางนี้ไม่ได้: ทำตามหน้า "ต่อ Eva Kit เข้า Scene" บทบาทและหัวข้อที่ต้องติ๊กดูหัวไฟล์ตัวอย่าง</p>

<div class="play">
<div>
<ol class="steps" style="font-size:.7em;counter-reset:st 0">
<li><span>ใน <b>BENTO Scene</b> กดป้าย <b>แชร์แล้ว · เฉพาะที่จับคู่</b> ใต้แถบบน</span></li>
<li><span>ในกล่อง <b>แชร์และจับคู่</b> กด <b>จับคู่ BENTO IDE</b> (ได้รหัส 9 ตัว)</span></li>
<li><span>สลับไปที่ <b>BENTO IDE</b></span></li>
<li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือด้านบน กด <b>BENTO Scene</b></span></li>
<li><span>ในการ์ด <b>เชื่อมต่อ BENTO Scene</b> กด <b>ใช้ 127.0.0.1</b></span></li>
<li><span>พิมพ์รหัส 9 ตัว</span></li>
<li><span>กด <b>จับคู่</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> การ์ดขึ้น <b>จับคู่กับ … แล้ว</b></div>
</div>
<div>
<div class="shot"><img src="img/course/s01-pair-ide.webp" alt="การ์ดเชื่อมต่อ BENTO Scene ใน IDE หลังจับคู่แล้ว เลข 1 ปุ่มตรวจการเชื่อมต่อ เลข 2 ชื่อ Scene ที่จับคู่และ PREFIX เลข 3 ปุ่มเปิดใน Scene" style="max-height:420px"><div class="cap">การ์ดหลังจับคู่แล้ว ① ตรวจการเชื่อมต่อ ② Scene ที่จับคู่และ PREFIX ③ เปิดใน Scene (ภาพจากระบบฟาร์ม)</div></div>
</div>
</div>

---

## สนามของฉัน: ต่อตัวอย่างของกลุ่มเข้า Scene (2/2): รันตัวอย่าง

<div class="play" style="display:block">
<ol class="steps" style="font-size:.8em;counter-reset:st 7">
<li><span>ในการ์ดเดิม กด <b>ปิด</b></span></li>
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Examples</b></span></li>
<li><span>ค้นตัวอย่างของกลุ่ม แล้วกด <b>Open in Python</b></span></li>
<li><span>ใน <b>BENTO IDE</b> เหนือกล่องโค้ด กด <b>▶ Run on Emulator</b> (ไม่ต้องวาง 5 บรรทัด)</span></li>
<li><span>สลับไปที่ <b>BENTO Scene</b> ดูแผงซ้าย <b>ต่อบอร์ด</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> TERMINAL ขึ้น <code>[Scene] เติมค่าของ … ให้รอบนี้ โค้ดใน editor ไม่เปลี่ยน</code> และแผง <b>ต่อบอร์ด</b> ขึ้นชื่อบอร์ด หัวข้อของบอร์ดที่จับคู่มี <code>dev/&lt;ชื่อ&gt;/</code> ให้คัดลอกหัวข้อตามแผงข้อความ MQTT ทุกตัว</div>
</div>

<!-- nopic-ok: รอภาพที่มีเลขกำกับ -->

---

## สนามของฉัน: ให้แอปแสดงค่าที่ภารกิจใช้ตัดสิน และผสมจริง + จำลอง ขั้น A

<div class="quest"><b class="lv">หน้างานของกลุ่ม</b> แอปแสดงหัวข้อที่ภารกิจของกลุ่มใช้ตัดสิน<br><b>ทำ:</b> ① อ่าน <code>on_&lt;id&gt;()</code> ว่าใช้หัวข้อไหน แล้วหาแถวนั้นในแผง <b>ข้อความ MQTT</b> (เปิดสวิตช์ <b>แผงช่าง</b> ก่อน) ② ใน <code>app.js</code> บรรทัด 47 ใส่ <code>SCENE_TOPICS: ["machine_control/press/state"],</code> (ใส่คำนำหน้าด้วย) แล้วบันทึกไฟล์ ③ โหลดแอป <code>?mode=scene</code> ใหม่ ดูส่วน <b>หน้างาน (ไม่บังคับ)</b> ④ ใน Scene แผง <b>เหตุขัดข้อง</b> แท็บ <b>ภารกิจ</b> กด <b>เริ่ม</b> ดูว่าค่าเปลี่ยนตอนไหน<br><b>ผ่านเมื่อ:</b> ภาพแอปที่ขึ้นหัวข้อของภารกิจ และบอกได้ว่าค่าไหนที่ภารกิจใช้ตัดสิน</div>

<div class="shot"><img src="img/steps/s12/s12-p42-topics-line.webp" alt="ส่วนหน้างานของแอปขึ้นข้อความ machine_control/press/state พร้อม JSON ของค่า" style="max-height:150px"><div class="cap">① แถวหัวข้อ machine_control/press/state ที่ใส่ใน SCENE_TOPICS แล้วแอปแสดงในส่วนหน้างาน</div></div>

---

## สนามของฉัน: ให้แอปแสดงค่าที่ภารกิจใช้ตัดสิน และผสมจริง + จำลอง ขั้น A (ต่อ)

<div class="shot"><img src="img/course/myscene-s12-app.webp" alt="เลข 1 แอปคาบ 12 ส่วนหน้างาน บรรทัด machine_control/press/state พร้อมข้อมูล เลข 2 แถวเดียวกันในแผงข้อความ MQTT ของ Scene" style="max-height:150px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 ① ส่วนหน้างานของแอป ② แถวเดียวกันในแผงข้อความ MQTT</div>

<div class="quest"><b class="lv">ผสมจริง + จำลอง</b> ค่าบนแอปมีทั้งที่มาจากบอร์ดและที่ Scene จำลอง<br><b>ทำ:</b> เปิดแอปโหมด scene เทียบค่า 2 ค่ากับแผงข้อความ MQTT ดูคอลัมน์ <b>ที่มา</b>: <b>บอร์ด</b> คือมาจากบอร์ดหรือโปรแกรมที่จับคู่ <b>Scene</b> พร้อมป้าย <b>จำลอง</b> คือ Scene สร้างเอง (แท็บกรอง ทั้งหมด บอร์ด Scene) แล้วเขียนไว้ใต้ภาพของแอป<br><b>ผ่านเมื่อ:</b> ภาพแอปพร้อมคำบรรยาย 2 ค่า: ค่า และที่มา (บอร์ด หรือ Scene จำลอง)</div>

<div class="tip">สี่ขั้นทุกคาบ: ① ทายจากการ์ดภารกิจ ② คลิก <code>on_&lt;id&gt;()</code> ในแผง OUTLINE แล้วรันบนบอร์ดหรือ Emulator ที่ต่อ Scene ③ แก้ให้เป็นของฉัน ④ ให้ภารกิจตัดสิน <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/MY_SCENE_th.md" target="_blank">สนามของฉัน</a> <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/HYBRID_th.md" target="_blank">ผสมจริง + จำลอง</a></div>

---

## ติดขัด? 5 อาการที่เจอบ่อย

<div class="cols">
<div class="c55">

| อาการ | ลองทำ |
|---|---|
| หน้าว่าง | เปิดผ่าน `http://localhost:8000` ไม่ใช่ `file://` |
| "โหลด mqtt.js ไม่ได้" | ไม่มีเน็ต หรือแก้ `<script>` จน SRI ไม่ตรง |
| โหมด scene ต่อไม่ได้ | +6200 กับ `/mqtt` และเปิดบนเครื่องที่รัน Scene |
| แก้แล้วไม่เปลี่ยน | Shift+โหลดใหม่ หรือเปลี่ยนเลข `CACHE` ใน `sw.js` |
| มือถือ (https) ต่อ `ws://` ไม่ได้ | ใช้ `wss://` (ทาง B หรือ A) |

</div>
<div>
<div class="shot"><img src="img/course/app-scene-noconn.webp" alt="โหมด scene ต่อ Scene ไม่ได้ ป้ายบนหัวแอปขึ้นว่าหลุด กำลังต่อใหม่ การ์ดยังไม่มีข้อมูล" style="max-height:250px"></div>
<div class="credit">ภาพจากแม่แบบ Mobile App โหมด scene ต่อไม่ได้: ป้าย "หลุด กำลังต่อใหม่..." ค้าง ดูพอร์ตใน <code>url</code> ให้ตรงบรรทัด WebSocket ของแผงต่อบอร์ด</div>
</div>
</div>

---

<!-- clip:begin -->
<!-- dense-ok: การ์ดคลิป 5 ใบ สร้างโดย tools/add_clips.py -->
## คลิปประจำสัปดาห์ที่ 12: คลิปความรู้

<div class="clip"><b>โค้ชสุ่มให้คุณ 1 หัวข้อจากการ์ดข้างล่าง</b> ทำคลิป ยาวไม่เกิน 2:00 นาที แนะนำแนวตั้ง 9:16 (แนวนอนก็ได้) อธิบายให้เพื่อนเข้าใจ แล้วส่งที่ space.bentoedge.com ส่งก่อนคาบ 13 หัวข้อหนึ่งมีคนได้ 2–3 คนรวมคุณ จึงต้องยกตัวอย่างจากหน้างานของตัวเอง คลิปจะได้ไม่ซ้ำกัน</div>

<div class="cards clipcards anim-in" style="grid-template-columns:repeat(5,1fr)">
<div class="card" style="background:#124e78"><b>a1 แอปเป็นผู้รับอีกคนของ broker: MQTT ผ่าน WebSocket</b>ทำไมเบราว์เซอร์ต่อ MQTT ตรง ๆ ไม่ได้ ต้องผ่าน WebSocket และพอร์ต WebSocket ของ Scene หาได้จากตรงไหน<span class="where">อ่านที่ สไลด์ "แอปก็เป็นแค่ผู้รับอีกคนของ broker เดียวกัน" และ "ลองเล่น: อ่านพอร์ต WebSocket แล้วดูป้ายบนหัวแอป"</span></div>
<div class="card" style="background:#6a1b9a"><b>a2 เบราว์เซอร์ต่อได้ 4 ทาง ใครอ่านได้บ้าง</b>สี่ทางต่อต่างกันอย่างไร ทำไมยิ่งไกลยิ่งมีคนอ่านได้มาก และทำไมมือถือผ่านสะพานอ่านได้อย่างเดียว<span class="where">อ่านที่ สไลด์ "แอปก็เป็นแค่ผู้รับอีกคนของ broker เดียวกัน" (ส่วน ต่อได้ 4 ทาง)</span></div>
<div class="card" style="background:#00695c"><b>a3 JSON จากเน็ต: ตรวจก่อนใช้ทุกครั้ง</b>ข้อความที่มาจากเครือข่ายผิดได้แบบไหนบ้าง และแอปควรตรวจอะไรก่อนเอาค่าไปแสดง<span class="where">อ่านที่ สไลด์ "JSON จากเน็ต ตรวจก่อนใช้ทุกครั้ง"</span></div>
<div class="card" style="background:#bf360c"><b>a4 ค่าเก่าต้องดูออกว่าเก่า</b>ทำไมเลขที่ค้างอยู่ 10 นาทีอันตราย แอปนับความเงียบอย่างไร และควรแสดงอะไรเมื่อข้อมูลขาด<span class="where">อ่านที่ สไลด์ "ค่าเก่าต้องดูออกว่าเก่า: แอปนับความเงียบเอง"</span></div>
<div class="card" style="background:#455a64"><b>a5 คำสั่งต้องมีคำยืนยัน: เงียบไม่ใช่สำเร็จ</b>คำสั่งเดียวมีผลได้สามแบบอะไรบ้าง ทำไมต้องรอคำยืนยัน และระบบจริงขีดเส้นไว้อย่างไรว่ามือถือสั่งอะไรได้<span class="where">อ่านที่ สไลด์ "คำสั่งต้องมีคำยืนยัน: เงียบไม่ใช่สำเร็จ" และ "ของจริงในแอป: คำสั่งเดียว ผลได้สามแบบ และสั่งอะไรได้จากมือถือ"</span></div>
</div>

<div class="tip"><b>เล่า 3 เรื่อง</b> ① มันคืออะไร ② มีประโยชน์อย่างไร ③ เทคนิคง่าย ๆ ที่ช่วยให้เข้าใจ เช่น เปรียบเทียบกับของใกล้ตัว<br>ห้ามมีรหัส Wi-Fi รหัสผ่าน หรือข้อมูลส่วนตัวของคนอื่น <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/clips/README_th.md" target="_blank">อ่านกติกาเต็ม</a></div>

<!-- nopic-ok: หน้าการ์ดหัวข้อคลิป -->

---

<!-- clip:end -->

## การบ้าน: ดูวิดีโอ 3 เรื่อง แล้วตอบเรื่องละ 1 ข้อ

<div class="hw3">
<!-- video:sFsRylCQblw -->
<div class="vid">
<iframe width="208" height="117" src="https://www.youtube.com/embed/sFsRylCQblw" title="Progressive Web Apps in 100 Seconds // Build a PWA from Scratch" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>Progressive Web Apps in 100 Seconds // Build a PWA from Scratch</b> ช่อง Fireship ราว 8 นาที <a href="https://www.youtube.com/watch?v=sFsRylCQblw" target="_blank" rel="noopener">youtube.com/watch?v=sFsRylCQblw</a></p>
<p><b>ดูแล้วตอบ:</b> แอปผู้จัดการของเราต้องมีอะไรบ้าง จึงจะเพิ่มลงหน้าจอโทรศัพท์ได้เหมือนแอปทั่วไป</p>
</div>
</div>
<!-- /video:sFsRylCQblw -->
<!-- video:pabKK_ZYI40 -->
<div class="vid">
<iframe width="208" height="117" src="https://www.youtube.com/embed/pabKK_ZYI40" title="MQTT vs. WebSockets for IoT" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>MQTT vs. WebSockets for IoT</b> ช่อง HiveMQ ราว 6 นาที <a href="https://www.youtube.com/watch?v=pabKK_ZYI40" target="_blank" rel="noopener">youtube.com/watch?v=pabKK_ZYI40</a></p>
<p><b>ดูแล้วตอบ:</b> ทำไมเบราว์เซอร์ต่อ broker ด้วย MQTT ธรรมดาไม่ได้ ต้องผ่าน WebSocket</p>
</div>
</div>
<!-- /video:pabKK_ZYI40 -->
<!-- video:cTtc90jCULU -->
<div class="vid">
<iframe width="208" height="117" src="https://www.youtube.com/embed/cTtc90jCULU" title="Usability Heuristic 1: Visibility of System Status" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>Usability Heuristic 1: Visibility of System Status</b> ช่อง NNgroup ราว 3 นาที <a href="https://www.youtube.com/watch?v=cTtc90jCULU" target="_blank" rel="noopener">youtube.com/watch?v=cTtc90jCULU</a></p>
<p><b>ดูแล้วตอบ:</b> ถ้าค่าบนแอปค้างมา 10 นาที แอปเราบอกผู้ใช้อย่างไรว่าค่านี้เก่าแล้ว</p>
</div>
</div>
<!-- /video:cTtc90jCULU -->
</div>

<div class="tip" style="font-size:.7em"><b>คลิปสัปดาห์ที่ 12</b> ดูโจทย์ในหน้าก่อน ส่งก่อนคาบ 13</div>

<!-- nopic-ok: หน้าการบ้าน มีวิดีโอฝังอยู่แล้ว -->

---

## สรุปท้ายคาบ (5 นาที)

```
s12 | กิจกรรม _/5 | มั่นใจ _/5 | โหมดที่ใช้ได้: class ☐ demo ☐ scene ☐ bridge ☐ | ติด: ___ | คาบหน้าจะลอง: ___
```

**กฎหนึ่งบรรทัดของวันนี้**

<ul class="anim-in">
<li>เบราว์เซอร์ต่อ MQTT ผ่าน <b>WebSocket</b> (+6200 ที่ <code>/mqtt</code> หน้า https ใช้ wss)</li>
<li><b>ค่าเก่าต้องดูออกว่าเก่า</b> ยังไม่มีค่า ห้ามขึ้น 0</li>
<li>คำสั่ง: <b>ยืนยัน → id → รอ ack</b> เงียบไม่ใช่สำเร็จ</li>
<li>ใช้สะพานหรือโบรกเกอร์ ต้องรู้ <b>ใครอ่านได้บ้าง</b></li>
</ul>

<div class="shot"><img src="img/steps/s12/s12-p47-three-rules.webp" alt="สามภาพจากแอป ซ้าย หัวแอปที่มีป้ายทดลอง กลาง การ์ดจางลงขึ้นขาดการติดต่อ ขวา ปุ่มรับทราบและบอร์ดรับแล้ว" style="max-height:130px"><div class="cap">ภาพจากแม่แบบแอป เลขแดงตรงกับกล่องเหลืองด้านล่าง</div></div>

<div class="dots">

① `?mode=scene` → ป้ายหัวแอปบอกว่าเลขบนจอเป็นค่าปลอม ค่าจริง หรือยังต่อไม่ได้
② `STALE_S` → เงียบเกินเวลานี้ การ์ดจางและขึ้นขาดการติดต่อ ไม่ค้างเลขเก่าเฉย ๆ
③ `sendAck()` → ยืนยัน แล้วรอ ack ที่ id ตรง จึงขึ้น บอร์ดรับแล้ว

</div>

---

## สรุปท้ายคาบ: การบ้าน Design Thinking และคาบหน้า

<div class="cols">
<div>

<div class="dt" style="font-size:.7em"><b>Design Thinking</b> ใบงาน <code>design-thinking/dt-4-prototype_th.md</code> และเตรียม <code>dt-5-test_th.md</code>: ① เติมช่อง Mobile App ในผังข้อมูล dt-4 ด้วยหัวข้อจริงของโหมดที่ใช้ ② ติ๊ก "Mobile App เห็นค่าเดียวกัน" ③ ผู้จัดการอยากรู้ 3 อย่าง แอปตอบได้กี่อย่าง ที่เหลือเป็นงานสปรินต์คาบ 13 ④ เลือกคน 1 คน (บอกแค่บทบาท) ที่จะให้ลองแอปคาบ 13 และงาน 1 อย่างที่จะให้เขาทำ</div>

</div>
<div class="c40">

<div class="goal">

**คาบหน้า (คาบ 13)** สปรินต์ MVP + ให้ผู้ใช้ลอง (Design Thinking ขั้น Test)

- นัดคนที่จะให้ลองแอป
- เตรียมงาน 1 อย่างให้เขาทำ

</div>

<div class="shot"><img src="img/course/app-acked.webp" alt="แอปบอกว่าบอร์ดรับแล้ว" style="max-height:200px"></div>

</div>
</div>
