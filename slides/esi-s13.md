---
marp: true
theme: default
paginate: true
transition: fade
header: "[หน้าหลักคอร์ส](../index.html#s13)"
title: "คาบที่ 13 สปรินต์ MVP และการทดสอบกับผู้ใช้: Embedded Systems Integration"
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
/* ---- v3: ด่าน คำศัพท์ กล่องถ้าไม่เห็น กล่องบอร์ดมีปัญหา การบ้าน ---- */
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
.quad { display:grid; grid-template-columns:repeat(4,1fr); gap:8px; }
.quad figure { margin:0; } .quad img { width:100%; max-height:120px; object-fit:contain; border-radius:6px; border:1px solid #cfd8dc; filter:none; background:#1c232c; }
.quad figcaption { font-size:.5em; }
.lines { width:100%; border-collapse:collapse; font-size:.5em; line-height:1.25; margin-top:.3em; }
.lines td { border-bottom:1px solid #eceff1; padding:.1em .3em; vertical-align:top; }
/* ---- ขั้นตอนละ 1 ภาพ ---- */
.sg ol.steps { display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:10px; list-style:none; padding:0; margin:.1em 0; }
.sg.c2 ol.steps { grid-template-columns:repeat(2,minmax(0,1fr)); }
.sg.c4 ol.steps { grid-template-columns:repeat(4,minmax(0,1fr)); }
.sg ol.steps > li { counter-increment:st; display:flex; flex-direction:column; justify-content:space-between; margin:0; padding:5px 7px; border:1px solid #cfd8dc; border-radius:10px; background:#fbfdff; min-width:0; }
.sg li > span { display:block; font-size:.62em; line-height:1.3; margin-bottom:4px; }
.sg li > span::before { content:counter(st); display:inline-block; min-width:1.6em; height:1.6em; line-height:1.6em; text-align:center; border-radius:999px; background:#124e78; color:#fff; font-weight:700; margin-right:6px; }
.sg ol.steps li img { width:100%; height:var(--ph,180px); object-fit:contain; filter:none; border-radius:6px; display:block; }
.sg .two { display:flex; flex-direction:column; gap:3px; } .sg ol.steps li .two img { height:calc(var(--ph,180px) / 2); }
.sg .np { font-size:.56em; color:#90a4ae; font-style:normal; text-align:center; display:block; padding:1em 0; }
</style>

<!-- _class: cover -->
<!-- _paginate: false -->

![bg right:44% vertical contain](img/ex/hmi-logistics-scene-basic.webp)
![bg contain](img/ex/aiot-s12-02-confirm-n.webp)

# คาบ 13 สปรินต์ MVP + ให้ผู้ใช้ลอง

## ทำให้ครบระดับ 1 แล้วให้คนอื่นลองใช้จริง

> **ผู้ใช้กดผิด ให้แก้ที่จอของเรา**

Embedded Systems Integration คาบ 13 จาก 15 Design Thinking ขั้น Test

---

## วันนี้ทำอะไร: ทำ MVP ให้ครบระดับ 1 แล้วให้คนต่างสายลองใช้

<p style="font-size:.8em;margin:.15em 0"><b>ทำไม</b> เราเห็นจอของตัวเองทุกวันจนมองไม่ออกว่าตรงไหนงง วันนี้ให้คนที่ไม่เคยเห็นจอเรามาลองทำงานจริง แล้วแก้จากสิ่งที่เขาทำ ไม่ใช่จากสิ่งที่เราคิดเอง</p>

<div style="font-size:.84em">

| | กิจกรรม | ควรเห็นเมื่อเสร็จ |
|---|---|---|
| <img src="img/course/s13-mission-supervisory-pass.webp" alt="การ์ดภารกิจของ Scene ขึ้น Pass" style="height:34px;filter:none"> | **1 เช็กลิสต์ระดับ 1** ค่าเดียวกันครบ 4 ชิ้น แล้วให้ Scene ตัดสินภารกิจของสาย | แถวของเราในแผงข้อความ MQTT และการ์ดภารกิจที่สรุปผลแล้ว |
| <img src="img/ex/aiot-s12-02-confirm-n.webp" alt="ป้ายเชื่อทันทีกับยืนยัน 3 รอบ" style="height:34px;filter:none"> | **2 กันเตือนผิด** ยืนยัน N รอบ | ค่าวูบเดียวไม่นับ เตือนน้อยครั้งกว่า และตอบได้ว่าเตือนช้าลงกี่วินาที |
| <img src="img/ex/hmi-logistics-scene-basic.webp" alt="จอห้องเย็นที่ผู้ทดสอบเห็น" style="height:34px;filter:none"> | **3 สคริปต์ทดสอบ 3 งาน** | 3 ประโยคเป็นคำของผู้ใช้ ไม่มีคำเทคนิค |
| <img src="img/course/app-acked.webp" alt="แอปบอกว่าบอร์ดรับคำสั่งแล้ว" style="height:34px;filter:none"> | **4 ทดสอบกับผู้ใช้ 1 คน** เพื่อนต่างสาย | ใบงาน dt-5 มีผลครบ 3 งาน และคำพูดคำต่อคำ |
| <img src="img/ex/hmi-elder-care-scene-basic.webp" alt="จอที่แก้ปุ่มรับทราบให้อยู่ใต้กล่องเตือน" style="height:34px;filter:none"> | **งานรวม** แก้ 1 จุด แล้วทดสอบซ้ำ | งานที่เคยติด รอบ 2 สำเร็จหรือเร็วขึ้น |

</div>

<div class="shot"><img src="img/steps/s13/s13-crop-overview-strip.webp" alt="ภาพจริงเรียงตามแถว: การ์ดภารกิจ Scene ผ่าน, ป้ายยืนยัน 3 รอบ, จอห้องเย็น, แอปรับทราบ, จอบ้านพักผู้สูงอายุ" style="max-height:110px"></div>
<div class="credit">ภาพจาก BENTO Scene, BENTO Emulator และแม่แบบ Mobile App เรียงซ้ายไปขวาตรงกับแถว 1 ถึงงานรวม</div>

---

## วันนี้ทำอะไร: ทำ MVP ให้ครบระดับ 1 แล้วให้คนต่างสายลองใช้ (ต่อ)

<div class="timeline">
<div style="flex:10;background:#8e24aa"><b>0:00</b>คลิปเพื่อน</div>
<div style="flex:25;background:#1aa39a"><b>0:10</b>ปูพื้น + ดู<br>ทดสอบสด</div>
<div style="flex:65;background:#124e78"><b>0:35</b>กิจกรรม 1–3<br>สปรินต์ + สคริปต์</div>
<div style="flex:10;background:#ff9f1c"><b>1:40</b>พัก</div>
<div style="flex:30;background:#1e88e5"><b>1:50</b>กิจกรรม 4<br>ทดสอบจริง</div>
<div style="flex:25;background:#c62828"><b>2:20</b>งานรวม<br>แก้ + ทดสอบซ้ำ</div>
<div style="flex:15;background:#37474f"><b>2:45</b>สรุป</div>
</div>

<div class="doors">
<div><b>ชอบลงมือก่อน</b><br>ใน <b>BENTO IDE</b> เปิด <a href="https://ide.bentoedge.com/?example=aiot-s12-06-sense-decide-act-report" target="_blank"><code>aiot-s12-06-sense-decide-act-report</code></a> กด <b>Open in Python</b> แล้ว <b>Program to Device</b> ลง Eva Kit</div>
<div><b>ชอบอ่านหลักก่อน</b><br>อ่านหน้า "ทดสอบกับผู้ใช้: ลองเล่น ดูโค้ชทดสอบสด 10 นาที แล้วจดตาม"</div>
<div><b>ชอบดูตัวอย่างก่อน</b><br>ดูหน้า "จอแย่ vs จอดี: หาเกณฑ์เตือนไม่เจอ กับจอที่แก้ 1 จุดแล้วจับเวลาซ้ำ"</div>
</div>

<div class="shot"><img src="img/ex/aiot-s12-06-sense-decide-act-report.webp" alt="จอ Eva Kit ตัวอย่างวัด ตัดสิน สั่ง รายงาน ที่เปิดจากประตูชอบลงมือก่อน" style="max-height:105px"></div>
<div class="credit">ภาพจาก BENTO Emulator aiot-s12-06-sense-decide-act-report</div>

<div class="no" style="font-size:.66em">ทุกคนมี Eva Kit และ reTerminal ทางหลักทุกกิจกรรมคือบอร์ดจริง Eva Kit ลงด้วย <b>Program to Device</b> reTerminal จับคู่กับ <b>BENTO IDE</b> ด้วย PIN และจับคู่กับ <b>BENTO Scene</b> ด้วยรหัสของ Scene (คนละเรื่องกัน) Scene บนโน้ตบุ๊กจึงรับค่าจากบอร์ด บอร์ดมีปัญหา: Run on Emulator ติดแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย</div>

---

## ด่านของคาบ: โค้ชติ๊ก 3 ข้อ

<div class="think"><b>ด่าน 0 (ต้นคาบ)</b> บอกโค้ชได้ว่า MVP ของเราตอนนี้ขาดชิ้นไหน และจะต่อให้เสร็จอย่างไร</div>

<ul class="gate">
<li><span><b>ด่าน 1</b> แถว <code>…/telemetry</code> ของเราขึ้นในแผงข้อความ MQTT ช่อง <b>ที่มา</b> เป็น <b>บอร์ด</b> และการ์ดภารกิจของสายสรุปผลแล้ว (กิจกรรม 1)</span></li>
<li><span><b>ด่าน 2</b> สาธิต 2 กรณี ค่าเกินวูบเดียวไม่เตือน ค่าเกินต่อเนื่องเตือน แล้วตอบเป็นตัวเลขว่าเตือนช้าลงกี่วินาที (กิจกรรม 2)</span></li>
<li><span><b>ด่าน 3</b> ใบงาน <code>dt-5-test_th.md</code> มีผลครบ 3 งาน คำพูดของผู้ทดสอบอย่างน้อย 2 ประโยค และงานที่แก้แล้ว รอบ 2 สำเร็จหรือเร็วขึ้น (กิจกรรม 4 และงานรวม)</span></li>
</ul>

<div class="shot"><img src="img/steps/s11/s11-live-4-mqtt-source-column.webp" alt="แผงข้อความ MQTT เลข 1 ช่องที่มา เลข 2 แถวที่ที่มาเป็นบอร์ด เลข 3 แถวที่ Scene สร้างเอง" style="max-height:125px"></div>
<div class="credit">ภาพจาก BENTO Scene คาบ 11 ใช้แทน แถวของเราเป็นหัวข้ออื่น ① ช่องที่มา ② แถวที่ที่มาเป็น <b>บอร์ด</b> ③ แถวที่ Scene สร้างเอง (จำลอง)</div>

---

## ด่านของคาบ: โค้ชติ๊ก 3 ข้อ (ต่อ)

<div class="coach"><b>ติดเกิน 5 นาที</b> ① อ่านกล่อง "ถ้าไม่เห็นแบบนี้" ท้ายหน้า ② ถามเพื่อนข้าง ๆ ③ ยกมือเรียกโค้ช<br><b>ผ่าน</b> ดูจากสิ่งที่โค้ชเห็นบนจอ ข้อไหนยังไม่ผ่าน โค้ชเขียน "ไปต่อ 1 ข้อ" ให้หนึ่งบรรทัด</div>

<div class="tip" style="font-size:.66em"><b>เช็กลิสต์ระดับ 1 ทั้ง 6 ข้อ (project/MVP_BRIEF_th.md) ติ๊กเองระหว่างคาบ</b>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:1px 14px;margin:.15em 0">
<span>☐ ① ครบ 4 ชิ้น 1 เส้นทาง: กิจกรรม 1 ขั้น 1–41</span>
<span>☐ ② คำสั่งกลับ 1 คำสั่ง: กิจกรรม 1 ขั้น 42–44</span>
<span>☐ ③ client id และชื่อบอร์ดไม่ซ้ำ: กิจกรรม 1 ขั้น 19</span>
<span>☐ ④ ไม่มี Scene จอยังรันโหมด SIM: กิจกรรม 1 ขั้น 35</span>
<span>☐ ⑤ ของที่ฉันทำเอง 3 อย่าง: กิจกรรม 2 กับงานรวมนับได้ 2 อย่าง</span>
<span>☐ ⑥ หลักฐาน DT ครบ: กิจกรรม 3–4 ใบงาน dt-5</span>
</div>
<b>แฟ้มหลักฐาน 3 ชิ้น</b> ภาพการ์ดภารกิจที่สรุปผล ใบงาน dt-5 ที่จดแล้ว (ใช้บทบาท ไม่ใส่ชื่อ) ภาพจอก่อนกับหลังแก้ 1 จุด</div>

<div class="shot"><img src="img/steps/s13/s13-crop-before-after-label.webp" alt="ภาพจอก่อน (ป้ายเตือนเกิน -18 ตัวเล็กสีจาง) กับหลังแก้ 1 จุด (ป้ายใหญ่และสว่างขึ้น) เป็นหลักฐานชิ้นที่ 3" style="max-height:120px"></div>
<div class="credit">ภาพจาก BENTO Emulator ซ้าย ก่อน ขวา หลัง ภาพตัวอย่างของคอร์ส ไม่ใช่ผลของใคร</div>

---

## คำศัพท์ 5 คำของวันนี้

<div class="vocab">
<div class="tile"><img src="img/ex/aiot-s12-06-sense-decide-act-report.webp" alt="จอ Eva Kit วัด ตัดสิน สั่ง รายงาน"><b class="t">MVP ระดับ 1</b>ค่าเดียวกันผ่านครบ 4 ชิ้น และสั่งกลับได้ 1 คำสั่ง</div>
<div class="tile"><img src="img/ex/aiot-s12-02-confirm-n.webp" alt="ป้ายเชื่อทันทีกับยืนยัน 3 รอบ"><b class="t">ยืนยัน N รอบ</b>ค่าต้องเกินติดกัน N ครั้งจึงเตือน ค่าวูบครั้งเดียวไม่นับ</div>
<div class="tile"><svg viewBox="0 0 200 110" role="img" aria-label="สามกล่องเรียงกัน สองกล่องแรกผ่าน กล่องที่สามพัง"><g fill="#e8f5e9" stroke="#2e7d32" stroke-width="3"><rect x="10" y="30" width="50" height="40" rx="6"/><rect x="75" y="30" width="50" height="40" rx="6"/></g><rect x="140" y="30" width="50" height="40" rx="6" fill="#ffebee" stroke="#c62828" stroke-width="3"/><path d="M24 50 l7 7 l14 -15 M89 50 l7 7 l14 -15" fill="none" stroke="#2e7d32" stroke-width="4"/><path d="M156 42 l18 18 M174 42 l-18 18" stroke="#c62828" stroke-width="4"/><text x="165" y="95" font-size="14" fill="#c62828" text-anchor="middle">แก้ตรงนี้</text></svg><b class="t">จุดพังแรก</b>ชิ้นแรกนับจากต้นทางที่ค่าไม่มาถึง แก้ตรงนี้ก่อน ชิ้นหลังจากนั้นยังไม่ต้องดู</div>
<div class="tile"><img src="img/ex/hmi-logistics-scene-basic.webp" alt="จอห้องเย็นที่ผู้ทดสอบเห็น"><b class="t">สคริปต์ทดสอบ</b>งาน 3 งานที่ยื่นให้ผู้ใช้ทีละงาน เขียนด้วยคำของผู้ใช้</div>
<div class="tile"><img src="img/ex/aiot-s12-07-spangroup-event-log.webp" alt="แถบบันทึกเหตุการณ์บนจอ เวลาและเหตุ"><b class="t">บันทึกเหตุการณ์</b>แถบบนจอที่บอกเวลาและเหตุ ผู้ใช้ย้อนดูได้ว่าอะไรเกิดก่อนหลัง</div>
</div>

<div class="credit">ภาพจาก BENTO Emulator</div>

---

<!-- _class: sec -->

<div class="when">0:00 – 0:10 คลิปเพื่อน + สุ่มถามสด</div>

# ทำไมต้องให้คนอื่นลอง

<div class="anim-in">
<div class="lead">เราเห็นจอของเราทุกวัน จนมองไม่ออกว่าตรงไหนงง ผู้ใช้ไม่รู้ว่าเราตั้งใจอะไร เขาเห็นแค่จอ</div>
<div class="flow"><b>MVP ขาดชิ้นไหน<br>ต่อให้เสร็จอย่างไร</b><i>/</i><b>ค่าบนมือถือ<br>มาจาก topic อะไร</b><i>/</i><b>Scene ปิดตอนนี้<br>จอขึ้นอะไร</b></div>
<div class="lead">โค้ชสุ่มถามคนละ 1 ข้อ (ด่าน 0) คู่หูเขียนตอบ 3 บรรทัด: ชอบ ไม่เข้าใจ ข้อเสนอ</div>
</div>

<div class="shot"><img src="img/ex/hmi-logistics-scene-basic.webp" alt="จอห้องเย็นที่ผู้ใช้เห็น มีแต่จอ ไม่มีโค้ด" style="max-height:130px"></div>
<div class="credit">ภาพจาก BENTO Emulator</div>

<div class="chal">ผู้ใช้กดผิด <b>ให้แก้ที่จอของเรา</b></div>

---

<!-- _class: sec -->

<div class="when">0:10 – 0:35 ปูพื้น + ดูโค้ชทดสอบสด</div>

# ปูพื้นก่อนลงมือ: สี่ภาพของวันสปรินต์

<div class="anim-in">
<table class="prep" style="width:100%;table-layout:fixed;border-collapse:collapse;font-size:.66em;line-height:1.3;color:#fff">
<thead><tr><th style="width:17%">ภาพ</th><th style="width:27%">โค้ชทำ (1 นาที)</th><th style="width:29%">ผู้เรียนลอง (3 นาที)</th><th style="width:27%">ได้อะไร</th></tr></thead>
<tbody>
<tr><td><b>1 MVP ครบทั้งสาย</b></td><td>ชี้สายโซ่ I/O → Eva Kit → Scene → reTerminal และ Mobile App ที่คาบ 12 ต่อครบแล้ว ถามห้องว่า "ข้อไหนในเช็กลิสต์ 6 ข้อทำแล้ว"</td><td>เปิดแอปของคาบ 12 (โหมด scene หรือโหมดทดลอง) ดูป้ายหัวแอป แล้วติ๊กในใจว่า MVP ของตัวเองผ่านกี่ข้อ ข้อไหนยังขาด</td><td>วันนี้ไม่ต่อชิ้นใหม่ แต่เช็กว่าสี่ชิ้นที่ต่อแล้วครบระดับ 1</td></tr>
<tr><td><b>2 ไล่จากต้นทาง</b></td><td>ชี้ลำดับไล่จากต้นทาง ถามห้องว่า "ค่าไม่ขึ้นบนมือถือ เช็กชิ้นไหนก่อน"</td><td>ใน <b>BENTO IDE</b> เปิดจอพื้นฐานของสาย (เช่น <code>hmi-security-scene-basic</code>) กด <b>Program to Device</b> ที่แถบบน แล้วที่จอ <b>Eva Kit</b> อ่านป้ายมุมซ้ายล่างว่า SIM หรือ LIVE (บอร์ดมีปัญหา: ใน BENTO IDE กด <b>▶ Run on Emulator</b>)</td><td>หาจุดพังแรกได้เร็ว และจอยังเดินด้วยโหมด SIM ระหว่างรอต่อ</td></tr>
</tbody></table>
</div>

<div class="shot"><img src="img/course/s12-sim-badge.webp" alt="BENTO Emulator เลข 1 ปุ่ม Run on Emulator เลข 2 ป้าย SIM Set SCENE_IP first มุมซ้ายล่างของจอ" style="max-height:120px"></div>
<div class="credit">ภาพจาก BENTO Emulator ① ปุ่ม Run ② ป้าย SIM หรือ LIVE ที่ภาพ 2 ให้อ่าน</div>

---

<!-- _class: sec -->

<div class="when">0:10 – 0:35 ปูพื้น + ดูโค้ชทดสอบสด</div>

# ปูพื้นก่อนลงมือ: สี่ภาพของวันสปรินต์ (ต่อ ภาพ 3–4)

<div class="anim-in">
<table class="prep" style="width:100%;table-layout:fixed;border-collapse:collapse;font-size:.66em;line-height:1.3;color:#fff">
<thead><tr><th style="width:17%">ภาพ</th><th style="width:27%">โค้ชทำ (1 นาที)</th><th style="width:29%">ผู้เรียนลอง (3 นาที)</th><th style="width:27%">ได้อะไร</th></tr></thead>
<tbody>
<tr><td><b>3 ยืนยัน N รอบ</b></td><td>ชี้ป้ายสองใบที่คาบ 4 เคยดู (เชื่อทันที กับยืนยัน 3 รอบ) ถามห้องว่า "ค่าวูบครั้งเดียว ควรเตือนไหม"</td><td>เปิดไฟล์ Eva ของตัวเอง (<code>s11_eva_field_node.py</code>) หาบรรทัด <code>V["level"] = judge(...)</code> แล้วคิดว่าจะตั้ง N เท่าไร</td><td>รู้ว่าจะใส่ตัวนับตรงไหน และตอบเป็นตัวเลขได้ว่าเตือนช้าลงเท่าไร</td></tr>
<tr><td><b>4 ทดสอบกับผู้ใช้</b></td><td>อ่านสามข้อ ห้าม ถามกลับ เงียบแล้วจด แล้วให้อาสาสมัครลอง <code>hmi-logistics-scene-basic</code></td><td>ดูโค้ชทดสอบสด 10 นาที (ภาพนี้ไม่ใช่ 3 นาที) จดทุกครั้งที่อาสาสมัครลังเลหรือแตะผิด</td><td>เห็นการทดสอบที่ไม่ชี้ ไม่ใบ้ และได้แบบไปใช้ในกิจกรรม 4</td></tr>
</tbody></table>
<p style="font-size:.78em;margin-top:.5em">รวมราว 25 นาที (ภาพ 4 มีทดสอบสด 10 นาที) วิดีโอ 3 คลิปดูเป็นการบ้าน</p>
</div>

<div class="shot"><img src="img/steps/s13/s13-crop-confirm-badges.webp" alt="ป้ายเชื่อทันทีกับป้ายยืนยัน 3 รอบ ตัวอย่างของภาพ 3" style="max-height:110px"></div>
<div class="credit">ภาพจาก BENTO Emulator aiot-s12-02-confirm-n</div>

---

## MVP ครบทั้งสาย: ค่าเดียวกันผ่าน 4 ชิ้น แล้วสั่งกลับได้ 1 คำสั่ง

<div class="fig">
<svg viewBox="0 0 1100 260" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:215px" role="img" aria-label="สายโซ่ของ MVP: ลูกบิดหรือ CAPSENSE เข้า Eva Kit ส่งผ่าน broker ของ Scene ไปจอ reTerminal และ Mobile App แล้วคำสั่งรับทราบย้อนกลับถึงบอร์ด โหมดวันนี้คือบอร์ดจริง Eva Kit และ reTerminal ใน Wi-Fi เดียวกับ Scene">
<g fill="none" stroke="#90a4ae" stroke-width="3"><path d="M150 85 H186"/><path d="M360 85 H396"/><path d="M600 65 H646"/><path d="M600 155 H646"/></g>
<g fill="#90a4ae"><path d="M186 78 l12 7 l-12 7z"/><path d="M396 78 l12 7 l-12 7z"/><path d="M646 58 l12 7 l-12 7z"/><path d="M646 148 l12 7 l-12 7z"/></g>
<g text-anchor="middle">
<rect x="10" y="40" width="140" height="90" rx="14" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/><text x="80" y="76" font-size="18" font-weight="700" fill="#e65100">I/O</text><text x="80" y="108" font-size="13" fill="#37474f">ลูกบิด CAPSENSE</text>
<rect x="200" y="40" width="160" height="90" rx="14" fill="#e3f2fd" stroke="#1e88e5" stroke-width="3"/><text x="280" y="70" font-size="18" font-weight="700" fill="#1565c0">① Eva Kit</text><text x="280" y="108" font-size="13" fill="#37474f">วัด ตัดสิน จอ LVGL</text>
<rect x="410" y="30" width="190" height="160" rx="14" fill="#ede7f6" stroke="#5e35b1" stroke-width="3"/><text x="505" y="72" font-size="18" font-weight="700" fill="#4527a0">② BENTO Scene</text><text x="505" y="112" font-size="13" fill="#37474f">broker ของ Scene</text><text x="505" y="134" font-size="13" fill="#37474f">+ หน้างานจำลอง</text>
<rect x="660" y="30" width="170" height="70" rx="14" fill="#e0f2f1" stroke="#00897b" stroke-width="3"/><text x="745" y="60" font-size="17" font-weight="700" fill="#00695c">③ reTerminal</text><text x="745" y="84" font-size="13" fill="#37474f">จอคนหน้างาน</text>
<rect x="660" y="120" width="170" height="70" rx="14" fill="#fce4ec" stroke="#ad1457" stroke-width="3"/><text x="745" y="150" font-size="17" font-weight="700" fill="#ad1457">④ Mobile App</text><text x="745" y="174" font-size="13" fill="#37474f">ผู้จัดการ</text>
</g>
<path d="M745 190 V228 H280 V136" fill="none" stroke="#ef6c00" stroke-width="3" stroke-dasharray="8 6"/><path d="M273 146 l7 -12 l7 12z" fill="#ef6c00"/>
<text x="512" y="250" font-size="14" font-weight="700" fill="#e65100" text-anchor="middle">คำสั่งกลับ 1 คำสั่ง (รับทราบ) ผ่าน broker เดิม ถึงบอร์ด</text>
<rect x="860" y="30" width="230" height="75" rx="12" fill="#ede7f6" stroke="#5e35b1" stroke-width="2"/><text x="975" y="54" font-size="14" font-weight="700" fill="#4527a0" text-anchor="middle">โหมดวันนี้</text><text x="975" y="76" font-size="13" fill="#37474f" text-anchor="middle">บอร์ดจริงใน Wi-Fi เดียวกัน</text><text x="975" y="96" font-size="12" fill="#546e7a" text-anchor="middle">Eva Kit + reTerminal + Scene</text>
<rect x="860" y="120" width="230" height="75" rx="12" fill="#fff" stroke="#00897b" stroke-width="2" stroke-dasharray="6 4"/><text x="975" y="144" font-size="14" font-weight="700" fill="#00695c" text-anchor="middle">บอร์ดมีปัญหา</text><text x="975" y="166" font-size="13" fill="#37474f" text-anchor="middle">Run on Emulator บนโน้ตบุ๊ก</text><text x="975" y="186" font-size="12" fill="#546e7a" text-anchor="middle">โค้ดเดิม เปลี่ยนแค่ 5 บรรทัดบนสุด</text>
<g><animateMotion dur="6s" repeatCount="indefinite" path="M80 88 H505 V65 H745"/><circle r="7" fill="#f9a825" opacity=".9"/></g>
</svg>
</div>

<div class="quad">
<figure><img src="img/ex/aiot-s12-06-sense-decide-act-report.webp" alt="Eva Kit วัด ตัดสิน สั่ง รายงาน"><figcaption><b>① Eva Kit</b> วัดและตัดสิน</figcaption></figure>
<figure><img src="img/guide/w7_35_track_shop.webp" alt="Scene ศูนย์กระจายสินค้าห้องเย็น"><figcaption><b>② BENTO Scene</b> หน้างานจำลอง + broker</figcaption></figure>
<figure><img src="img/ex/hmi-logistics-scene-basic.webp" alt="จอ reTerminal ห้องเย็น"><figcaption><b>③ reTerminal</b> จอคนหน้างาน</figcaption></figure>
<figure><img src="img/course/app-acked.webp" alt="Mobile App รับทราบแล้วบอร์ดตอบ"><figcaption><b>④ Mobile App</b> คำสั่งกลับ</figcaption></figure>
</div>

---

## MVP ครบทั้งสาย: ค่าเดียวกันผ่าน 4 ชิ้น แล้วสั่งกลับได้ 1 คำสั่ง (ต่อ)

<div class="budget" style="margin-top:.3em"><span style="background:#124e78">① ครบ 4 ชิ้น 1 เส้นทาง</span><span style="background:#124e78">② คำสั่งกลับ 1 คำสั่ง</span><span style="background:#124e78">③ client id ไม่ซ้ำ</span><span style="background:#124e78">④ ไม่มี Scene จอเข้าโหมด SIM</span><span style="background:#124e78">⑤ ของที่ฉันทำเอง 3 อย่าง</span><span style="background:#124e78">⑥ หลักฐาน DT ครบ</span></div>

<div class="no" style="font-size:.64em">มือถือทางสะพานอ่านอย่างเดียว คำสั่ง (รับทราบ) ส่งจากแอปโหมด scene บนโน้ตบุ๊ก Scene หรือจากจอ reTerminal ชิ้น Eva Kit จะใช้ผล Edge AI จากคาบ 4 ก็ได้ เช่น <code>hmi-ai-cough-monitor</code> อยากต่อเป็นโปรเจกต์จบหรือโปรเจกต์ที่ทำงาน ใช้ MVP นี้เป็นต้นแบบได้ (ถามผู้ดูแลโปรเจกต์ก่อน)</div>

<div class="credit">ภาพจาก BENTO Emulator, BENTO Scene และแม่แบบ Mobile App ติ๊ก 6 ข้อนี้ในหน้า "ด่านของคาบ: โค้ชติ๊ก 3 ข้อ"</div>

<div class="shot"><img src="img/steps/s13/s13-crop-mission-verdict.webp" alt="การ์ดภารกิจของ Scene ขึ้น Pass every check held แปลว่าเช็กลิสต์ข้อ 1 ผ่าน" style="max-height:110px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.3 (หน้าจอภาษาอังกฤษ) Pass = ผ่าน</div>

---

## ชิ้นไหนไม่ขึ้น? ไล่จากต้นทาง แก้จุดพังแรกก่อน (1/2)

<!-- emu-ok: คำบรรยายภาพจาก Emulator ไม่ใช่ขั้นให้กด -->

<div class="fig">
<svg viewBox="0 0 1100 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:230px" role="img" aria-label="ตรวจทีละชิ้นจาก Eva Kit ไป Scene ผ่านทั้งสอง แล้วเจอ topic ไม่ตรงที่ชิ้นที่สาม จึงแก้ตรงนั้นก่อน ไม่ต้องไปดูมือถือ">
<g fill="none" stroke="#90a4ae" stroke-width="3"><path d="M202 140 H248"/><path d="M422 140 H468"/><path d="M642 140 H688"/><path d="M862 140 H908"/></g>
<g fill="#90a4ae"><path d="M248 133 l12 7 l-12 7z"/><path d="M468 133 l12 7 l-12 7z"/><path d="M688 133 l12 7 l-12 7z"/><path d="M908 133 l12 7 l-12 7z"/></g>
<g text-anchor="middle">
<rect x="30" y="90" width="170" height="100" rx="14" fill="#e3f2fd" stroke="#1e88e5" stroke-width="3"/><text x="115" y="128" font-size="19" font-weight="700" fill="#1565c0">1 Eva Kit</text><text x="115" y="156" font-size="14" fill="#37474f">จอ Eva ส่งออกไหม</text>
<rect x="250" y="90" width="170" height="100" rx="14" fill="#ede7f6" stroke="#5e35b1" stroke-width="3"/><text x="335" y="128" font-size="19" font-weight="700" fill="#4527a0">2 Scene</text><text x="335" y="156" font-size="14" fill="#37474f">แผงข้อความ MQTT</text>
<rect x="470" y="90" width="170" height="100" rx="14" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/><text x="555" y="128" font-size="19" font-weight="700" fill="#e65100">3 topic</text><text x="555" y="156" font-size="14" fill="#37474f">PREFIX + ชื่อ ตรงไหม</text>
<rect x="690" y="90" width="170" height="100" rx="14" fill="#e0f2f1" stroke="#00897b" stroke-width="3"/><text x="775" y="128" font-size="19" font-weight="700" fill="#00695c">4 reTerminal</text><text x="775" y="156" font-size="14" fill="#37474f">subscribe ถูกไหม</text>
<rect x="910" y="90" width="170" height="100" rx="14" fill="#fce4ec" stroke="#ad1457" stroke-width="3"/><text x="995" y="128" font-size="19" font-weight="700" fill="#ad1457">5 มือถือ</text><text x="995" y="156" font-size="14" fill="#37474f">ดูทีหลังสุด</text>
</g>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;0.7;0.7" keyTimes="0;0.5;0.52;1"/><rect x="686" y="86" width="398" height="108" rx="16" fill="#eceff1"/><text x="885" y="234" font-size="18" font-weight="700" fill="#78909c" text-anchor="middle">ยังไม่ต้องดู</text></g>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.12;0.125;1"/><path d="M101 222 l10 10 l20 -22" fill="none" stroke="#2e7d32" stroke-width="6" stroke-linecap="round"/></g>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.30;0.305;1"/><path d="M321 222 l10 10 l20 -22" fill="none" stroke="#2e7d32" stroke-width="6" stroke-linecap="round"/></g>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.47;0.475;1"/><path d="M543 210 l24 24 M567 210 l-24 24" fill="none" stroke="#c62828" stroke-width="6" stroke-linecap="round"/></g>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.5;0.52;1"/><rect x="380" y="250" width="350" height="40" rx="10" fill="#ffebee" stroke="#c62828" stroke-width="2"/><text x="555" y="277" font-size="17" font-weight="700" fill="#c62828" text-anchor="middle">จุดพังแรก: แก้ตรงนี้ก่อน</text></g>
<g><animateMotion dur="8s" repeatCount="indefinite" path="M115 50 H335 H555" keyPoints="0;0;0.5;0.5;1;1" keyTimes="0;0.10;0.22;0.30;0.45;1" calcMode="linear"/><circle cx="0" cy="0" r="18" fill="#fff" stroke="#124e78" stroke-width="5"/><path d="M13 13 L28 28" stroke="#124e78" stroke-width="6" stroke-linecap="round"/></g>
</svg>
</div>

<div class="cols">
<div class="c40">
<div class="shot"><img src="img/course/s12-sim-badge.webp" alt="BENTO Emulator จอป้อมยาม เลข 1 ที่ปุ่ม Run on Emulator และชื่อบอร์ด BENTO RPi (reTerminal) เลข 2 ที่ป้าย SIM Set SCENE_IP first มุมซ้ายล่าง และแถว OK WARN ALARM มุมขวาล่าง" style="max-height:165px"></div>
<div class="credit">ภาพจาก BENTO Emulator ① ปุ่ม <b>▶ Run on Emulator</b> ② ป้าย <b>SIM  Set SCENE_IP first</b> สีเหลืองมุมซ้ายล่าง</div>
</div>
<div style="font-size:.74em">
<p><b>ทวนจากคาบ 9–10</b> ป้ายมุมจอ <b>SIM</b> ใช้ค่าจำลอง <b>LIVE</b> ค่ามาจาก Scene วิธีต่อทีละคลิกอยู่หน้าถัดไป</p>
<p><b>วันนี้ใช้ต่อ</b> ชิ้นไหนต่อไม่ถึง ตั้ง <code>BROKER = ""</code> ให้จอรันโหมด SIM ไปก่อน ป้ายเหลืองบอกตรง ๆ ว่ายังไม่ต่อ จึงทดสอบกับผู้ใช้ด้วยจอ SIM ได้</p>
</div>
</div>

---

## ชิ้นไหนไม่ขึ้น? ต่อจอกับ Scene ทีละคลิก (2/2)

<p style="font-size:.66em"><b>ก่อนเริ่ม (บอร์ดจริง)</b> ใน <b>BENTO Scene</b> ป้ายใต้แถบบนเขียน <b>แชร์แล้ว</b> และใน <b>BENTO IDE</b> เปิดโค้ดของชิ้นนั้นอยู่</p>

<div class="sg c3">
<ol class="steps" style="counter-reset:st 0">
<li><span>ใน <b>BENTO Scene</b> แผงซ้าย <b>ต่อบอร์ด</b> กด <b>▸ วิธีต่อบอร์ดใหม่</b> (เฉพาะตอนพับอยู่)</span><img src="img/steps/s13/s13-ch-01.webp" alt="ภาพขั้น 1: Scene แผงต่อบอร์ด หัวข้อวิธีต่อบอร์ดใหม่ (เลข 1)"></li>
<li><span>ใน <b>BENTO Scene</b> เลื่อนแผงซ้ายลง กดไอคอน <b>คัดลอก</b> มุมขวาบนของกล่อง 5 บรรทัด</span><img src="img/steps/s13/s13-ch-02.webp" alt="ภาพขั้น 2: Scene ไอคอนคัดลอกของกล่อง 5 บรรทัด (เลข 2)"></li>
<li><span>สลับไปหน้าต่าง <b>BENTO IDE</b> <small>(ภาพขั้น 3–6 มาจากคนละไฟล์ ดูเฉพาะตำแหน่ง)</small></span><img src="img/steps/s13/s13-ch-03.webp" alt="ภาพขั้น 3: หน้าต่าง BENTO IDE ก่อนวาง (เลข 3)"></li>
<li><span>ใน <b>BENTO IDE</b> ช่องโค้ด ลากเลือกตั้งแต่บรรทัด 1 ถึงบรรทัด <code>PREFIX</code> (บรรทัด 1 เป็น <code>SCENE_IP</code> หรือ <code>BROKER</code> ก็ได้)</span><img src="img/steps/s13/s13-ch-04.webp" alt="ภาพขั้น 4: BENTO IDE เลือกบรรทัด 1 ถึง 6 (เลข 4)"></li>
<li><span>ใน <b>BENTO IDE</b> กด Cmd+V (Windows: Ctrl+V) วาง 5 บรรทัดจากแผง <b>ต่อบอร์ด</b> (ขั้น 2) ทับที่เลือกไว้ ตรวจ: บรรทัด 1 ขึ้นต้น <code>BROKER =</code> และมี <code>PREFIX</code> บรรทัดเดียว <small>(ภาพเป็นระบบตัวอย่างจึงเห็น tiny/ ของเราเป็นคำนำหน้าของสาย)</small></span><img src="img/steps/s13/s13-ch-05.webp" alt="ภาพขั้น 5: BENTO IDE หลังวาง 5 บรรทัด (เลข 5)"></li>
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Program to Device</b></span><img src="img/steps/s13/s13-ch-06.webp" alt="ภาพขั้น 6: BENTO IDE ปุ่ม Program to Device (เลข 6)"></li>
</ol>
</div>

---

## ชิ้นไหนไม่ขึ้น? ต่อจอกับ Scene ทีละคลิก (2/2) (ต่อ ขั้น 7–9)

<div class="sg c3" style="--ph:250px">
<ol class="steps" style="counter-reset:st 6">
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Replace … on the board?</b> กด <b>Replace</b> (ไม่ขึ้นกล่อง ข้ามได้ · reTerminal ไม่มีกล่องนี้)</span><img src="img/steps/s13/s13-ch-07.webp" alt="ภาพขั้น 7: กล่อง Replace on the board ปุ่ม Replace (เลข 7)"></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b></span><img src="img/steps/s13/s13-ch-08.webp" alt="ภาพขั้น 8: กล่อง Upload Successful ปุ่ม OK (เลข 8)"></li>
<li><span>ที่จอ <b>Eva Kit</b> อ่านป้ายสถานะ <b>SIM</b> หรือ <b>LIVE</b> <small>(ภาพ: จอ Eva จาก Emulator)</small></span><img src="img/steps/s13/s13-ch-09.webp" alt="ภาพขั้น 9: จอ Eva ป้าย LIVE (เลข 9)"></li>
</ol>
</div>

<div class="goal"><b>ควรเห็น</b> ที่จอบอร์ด ป้ายเปลี่ยนจาก <b>SIM</b> เป็น <b>LIVE</b> ตอบได้ว่าค่าบนจอตอนนี้มาจากไหน</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ป้ายเหลืองไม่หาย แปลว่าไม่ได้เลือกบรรทัด 1–6 ก่อนวาง หรือ Wi-Fi คนละวง อย่าพิมพ์ IP เอง IP ผิดทำให้ MQTT ค้างนาน</div>

---

## ยืนยัน N รอบ: ค่าวูบเดียวไม่เตือน ค่าเกินต่อเนื่องจึงเตือน

<div class="fig">
<svg viewBox="0 0 1100 340" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:255px" role="img" aria-label="ค่ากระโดดวูบเดียวที่จุดที่ 5 ป้ายเชื่อทันทีเป็นแดง ป้ายยืนยัน 3 รอบยังเขียว เมื่อค่าเกินต่อเนื่องสามจุด ป้ายยืนยัน 3 รอบจึงเป็นแดง">
<rect x="60" y="20" width="960" height="190" rx="10" fill="#f7f9fb" stroke="#cfd8dc"/>
<line x1="60" y1="115" x2="1020" y2="115" stroke="#c62828" stroke-width="2.5" stroke-dasharray="8 6"/>
<text x="1012" y="108" font-size="15" font-weight="700" fill="#c62828" text-anchor="end">เกณฑ์เตือน</text>
<polyline points="80,172 145,165 210,170 275,168 340,70 405,166 470,171 535,160 600,150 665,95 730,88 795,84 860,90 925,86 990,92" fill="none" stroke="#90caf9" stroke-width="3"/>
<g fill="#1e88e5">
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.000;0.003;1"/><circle cx="80" cy="172" r="8"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.064;0.067;1"/><circle cx="145" cy="165" r="8"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.129;0.132;1"/><circle cx="210" cy="170" r="8"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.193;0.196;1"/><circle cx="275" cy="168" r="8"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.257;0.260;1"/><circle cx="340" cy="70" r="10" fill="#c62828"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.321;0.324;1"/><circle cx="405" cy="166" r="8"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.386;0.389;1"/><circle cx="470" cy="171" r="8"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.450;0.453;1"/><circle cx="535" cy="160" r="8"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.514;0.517;1"/><circle cx="600" cy="150" r="8"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.579;0.582;1"/><circle cx="665" cy="95" r="10" fill="#c62828"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.643;0.646;1"/><circle cx="730" cy="88" r="10" fill="#c62828"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.707;0.710;1"/><circle cx="795" cy="84" r="10" fill="#c62828"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.771;0.774;1"/><circle cx="860" cy="90" r="10" fill="#c62828"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.836;0.839;1"/><circle cx="925" cy="86" r="10" fill="#c62828"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.900;0.903;1"/><circle cx="990" cy="92" r="10" fill="#c62828"/></g>
</g>
<text x="340" y="48" font-size="15" font-weight="700" fill="#c62828" text-anchor="middle">วูบเดียว</text>
<text x="795" y="58" font-size="15" font-weight="700" fill="#c62828" text-anchor="middle">เกินต่อเนื่อง</text>
<g><animateMotion dur="10s" repeatCount="indefinite" path="M0 0 H910" keyPoints="0;1;1" keyTimes="0;0.9;1" calcMode="linear"/><line x1="80" y1="24" x2="80" y2="206" stroke="#124e78" stroke-width="2" stroke-dasharray="5 5"/></g>
<rect x="60" y="240" width="300" height="80" rx="14" fill="#e8f5e9" stroke="#2e7d32" stroke-width="3"/>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0;1;1" keyTimes="0;0.257;0.26;0.321;0.324;0.579;0.582;1"/><rect x="60" y="240" width="300" height="80" rx="14" fill="#ffebee" stroke="#c62828" stroke-width="3"/></g>
<text x="210" y="274" font-size="20" font-weight="700" fill="#37474f" text-anchor="middle">เชื่อทันที</text>
<text x="210" y="304" font-size="15" fill="#546e7a" text-anchor="middle">เกินเมื่อไร เตือนเมื่อนั้น</text>
<rect x="400" y="240" width="300" height="80" rx="14" fill="#e8f5e9" stroke="#2e7d32" stroke-width="3"/>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.707;0.71;1"/><rect x="400" y="240" width="300" height="80" rx="14" fill="#ffebee" stroke="#c62828" stroke-width="3"/></g>
<text x="550" y="274" font-size="20" font-weight="700" fill="#37474f" text-anchor="middle">ยืนยัน 3 รอบ</text>
<text x="550" y="304" font-size="15" fill="#546e7a" text-anchor="middle">เกินติดกัน 3 ครั้งจึงเตือน</text>
<g font-size="22" font-weight="700" font-family="monospace" fill="#124e78">
<text x="740" y="292">streak 0<animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="1;1;0;0;1;1;0;0" keyTimes="0;0.257;0.26;0.321;0.324;0.579;0.582;1"/></text>
<text x="740" y="292" opacity="0">streak 1<animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0;1;1;0;0" keyTimes="0;0.257;0.26;0.321;0.324;0.579;0.582;0.643;0.646;1"/></text>
<text x="740" y="292" opacity="0">streak 2<animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.643;0.646;0.707;0.71;1"/></text>
<text x="740" y="292" fill="#c62828" opacity="0">streak 3 → เตือน<animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.707;0.71;1"/></text>
</g>
</svg>
</div>

<div class="cols">
<div class="c55" style="font-size:.74em">
<p><b>N 3 × อ่านทุก 1 วิ</b> <span style="display:inline-block;width:60px;height:14px;background:#2e7d32;border-radius:4px;vertical-align:middle"></span> ช้า 3 วิ ห้องเย็น ประตูเปิดค้าง</p>
<p><b>N 5 × อ่านทุก 2 วิ</b> <span style="display:inline-block;width:200px;height:14px;background:#f9a825;border-radius:4px;vertical-align:middle"></span> ช้า 10 วิ ตู้ยา</p>
<p><b>N 10 × อ่านทุก 1 วิ</b> <span style="display:inline-block;width:200px;height:14px;background:#c62828;border-radius:4px;vertical-align:middle"></span> ช้า 10 วิ <b>ไฟไหม้ ช้าเกินไป</b></p>
</div>
<div>
<div class="shot"><img src="img/ex/aiot-s12-02-confirm-n.webp" alt="ป้ายซ้ายเชื่อทันทีเตือน 6 ครั้ง ป้ายขวายืนยัน 3 รอบเตือน 1 ครั้ง" style="max-height:110px"></div>
<div class="credit">ภาพจาก BENTO Emulator aiot-s12-02-confirm-n</div>
<div class="think" style="font-size:.78em"><b>เตือนช้าลง = N × รอบอ่านค่า</b> ไฟล์คาบ 11 อ่านทุก 500 ms N = 3 ช้า 1.5 วิ ตัวนับต้อง <b>รีเซ็ตเมื่อค่ากลับมาปกติ</b> ไม่อย่างนั้นวูบสามครั้งห่าง ๆ กันก็เตือนผิดอยู่ดี</div>
</div>
</div>

---

## ทดสอบกับผู้ใช้: ลองเล่น ดูโค้ชทดสอบสด 10 นาที แล้วจดตาม

<div class="play">
<div>
<div class="shot"><img src="img/ex/hmi-logistics-scene-basic.webp" alt="จอห้องเย็นบางนา-ตราด ที่อาสาสมัครลอง" style="max-height:250px"></div>
<div class="credit">ภาพจาก BENTO Emulator <a href="https://ide.bentoedge.com/?example=hmi-logistics-scene-basic" target="_blank">hmi-logistics-scene-basic</a> จอห้องเย็นโหมด SIM (ยังไม่ต่อ Scene)</div>
<div class="warn" style="font-size:.7em"><b>ห้าม</b> อธิบายระหว่างทำ แก้ตัว ถามนำ "ปุ่มนี้ชัดใช่ไหม"</div>
<div class="tip" style="font-size:.7em"><b>ถามกลับแทน</b> "คุณคิดว่ามันทำอะไร" "คุณกำลังมองหาอะไร"<br><b>เงียบแล้วจด</b> ลังเล 5 วินาที จดว่าตรงไหน เกิน 2 นาที "ไม่เป็นไร ไปงานต่อไป"</div>
</div>
<div>
<div class="think" style="font-size:.74em"><b>ทาย</b> อาสาสมัครจะลังเลที่ส่วนไหนของจอนี้ก่อน เขียนไว้ 1 บรรทัด</div>
<p style="font-size:.7em">ขั้นที่ 1–4 อยู่หน้าถัดไป</p>
</div>
</div>

---

## ทดสอบกับผู้ใช้: ลองเล่น ดูโค้ชทดสอบสด 10 นาที แล้วจดตาม (ต่อ ขั้น 1–4)

<div class="sg c4" style="--ph:270px">
<ol class="steps" style="counter-reset:st 0">
<li><span>บนโน้ตบุ๊ก ใน VS Code (หรือหน้า GitHub ของคอร์สใน Chrome) เปิด <code>design-thinking/dt-5-test_th.md</code> ไว้จด</span><img src="img/steps/s13/s13-tw-01.webp" alt="ภาพขั้น 1: หัวใบงาน dt-5-test (เลข 1)"></li>
<li><span>ที่จอหน้าห้อง ฟังโค้ชพูดเปิด: "วันนี้เราทดสอบ<b>ระบบ</b> ไม่ได้ทดสอบคุณ ช่วยพูดออกมาดัง ๆ"</span><img src="img/steps/s13/s13-tw-02.webp" alt="ภาพขั้น 2: สคริปต์ทดสอบ ประโยคพูดเปิด (เลข 2)"></li>
<li><span>ที่จอหน้าห้อง ดูโค้ชยื่นงาน 1 อ่านสถานะ, 2 รับมือเหตุ, 3 สั่งจากไกล จดทุกครั้งที่อาสาสมัครลังเลหรือแตะผิด</span><img src="img/steps/s13/s13-tw-03.webp" alt="ภาพขั้น 3: สคริปต์ทดสอบ ตารางงาน 3 งาน (เลข 3)"></li>
<li><span>ที่จอหน้าห้อง ฟังคำถามหลังทดสอบ: อะไรสับสนที่สุด ถ้าแก้ได้อย่างเดียวจะแก้อะไร</span><img src="img/steps/s13/s13-tw-04.webp" alt="ภาพขั้น 4: สคริปต์ทดสอบ คำถามหลังทดสอบ (เลข 4)"></li>
</ol>
</div>

<div class="goal"><b>ควรเห็น</b> โค้ชไม่ชี้ ไม่ใบ้ ไม่แก้ตัวเลยตลอด 10 นาที ที่เขาลังเลคือสิ่งที่เราอยากเห็น เทียบกับที่ทายไว้</div>

<div class="credit">ภาพคือหน้าใบงานและสคริปต์ project/USER_TEST_SCRIPT_th.md Design Thinking ขั้น Test</div>

---

<!-- _class: sec -->

<div class="when">0:35 – 2:20 ลงมือ (พัก 10 นาทีตอน 1:40)</div>

# กิจกรรมของวันนี้

<div class="flow"><b>กิจกรรม 1<br>เช็กลิสต์ระดับ 1</b><i>→</i><b>กิจกรรม 2<br>กันเตือนผิด</b><i>→</i><b>กิจกรรม 3<br>สคริปต์ 3 งาน</b><i>→</i><b>กิจกรรม 4<br>ทดสอบจริง</b><i>→</i><b>งานรวม<br>แก้ + ทดสอบซ้ำ</b></div>

<div class="budget"><span>เซฟสำเนา <b>v_ok</b> ก่อนแก้</span><span>หัวไฟล์: <b>ของที่ฉันทำเอง</b></span><span>ใบงาน <b>dt-5-test_th.md</b></span></div>

<div class="chal">ตัดที่ <b>1:50</b> ทุกคนเริ่มทดสอบ แม้ระดับ 1 ยังไม่ครบ จอโหมด SIM ก็ทดสอบได้</div>

<!-- nopic-ok: หน้าคั่นหัวข้อช่วงลงมือ มีแต่แผนภาพขั้นตอนของวัน ไม่มีภาพจับจากจอที่ตรงกับหน้า -->

---

## กิจกรรม 1 เช็กลิสต์ระดับ 1 (1/3) Eva Kit และ Scene: หาข้อความของเรา

<div class="think" style="font-size:.7em"><b>ทาย</b> แถวของเราจะขึ้นต้นด้วยอะไร และช่อง <b>ที่มา</b> จะเขียนว่าอะไร</div>

<p style="font-size:.64em;margin:.1em 0"><b>ก่อนเริ่ม</b> Scene แชร์แล้ว (ป้ายใต้แถบบนเขียน <b>แชร์แล้ว</b>) Eva Kit จับคู่แล้วในคาบ 11 และมีไฟล์ <code>s11_eva_field_node.py</code> ของเราที่วาง 5 บรรทัดแล้ว</p>

<figure class="shot" style="margin:0"><img src="img/ex/aiot-s12-06-sense-decide-act-report.webp" alt="จอ Eva Kit ตัวอย่าง วัด ตัดสิน สั่ง รายงาน" style="max-height:230px"><figcaption>ตัวอย่างจอ Eva Kit (จาก BENTO Emulator) ไฟล์ของเราหน้าตาต่างได้</figcaption></figure>

<div class="hasb"><b>บอร์ดมีปัญหา:</b> ข้ามขั้น 5–8 ใน <b>BENTO IDE</b> กด <b>▶ Run on Emulator</b> แทนขั้น 9–11</div>

---

## กิจกรรม 1 เช็กลิสต์ระดับ 1 (1/3) Eva Kit และ Scene: หาข้อความของเรา (ต่อ ขั้น 1–4)

<div class="sg c2" style="--ph:150px">
<ol class="steps" style="counter-reset:st 0">
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Welcome</b></span><img src="img/steps/s13/s13-a1-01.webp" alt="ภาพขั้น 1: BENTO IDE แถบบน ปุ่ม Welcome (เลข 1)"></li>
<li><span>ใน <b>BENTO IDE</b> หน้า Welcome กดการ์ด <b>PSoC Edge Eval Kit</b> (หน้าต่างยังค้าง กด ✕)</span><img src="img/steps/s13/s13-a1-02.webp" alt="ภาพขั้น 2: หน้า Welcome การ์ด PSoC Edge Eval Kit (เลข 2)"></li>
<li><span>ใน <b>BENTO IDE</b> คลิกในช่องโค้ด แล้วกด Cmd+A (Windows: Ctrl+A) ตามด้วย Delete ให้ช่องว่าง</span><img src="img/steps/s13/s13-a1-03.webp" alt="ภาพขั้น 3: BENTO IDE เลือกโค้ดทั้งหมดก่อนลบ (เลข 3)"></li>
<li><span>บนโน้ตบุ๊ก ลากไฟล์ Eva ของเรา (<code>main.py</code> ที่ Download .py ไว้ หรือ <code>s11_eva_field_node.py</code>) จากโฟลเดอร์ Downloads มาวางในช่องโค้ดที่ว่าง ตรวจ: บรรทัด 1 ขึ้นต้น <code>BROKER =</code> และมี <code>PREFIX</code> บรรทัดเดียว หัวไฟล์มีชื่อ <code>s11_eva_field_node.py</code></span><div class="two"><img src="img/steps/s13/s13-a1-04.webp" alt="ภาพขั้น 4: ช่องโค้ดว่าง ที่วางไฟล์ (เลข 4)"><img src="img/steps/s13/s13-a1-04-b.webp" alt="ภาพขั้น 4: ไฟล์ Eva หลังวาง บรรทัด 1 BROKER (เลข 4)"></div></li>
</ol>
</div>

<div class="ifnot" style="font-size:.62em"><b>หาไฟล์ Eva ของเราไม่เจอ:</b> ใน <b>Chrome</b> เปิด <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/examples/s11_eva_field_node.py" target="_blank"><code>s11_eva_field_node.py</code></a> กดปุ่ม <b>Copy raw file</b> วางในช่องโค้ดที่ว่าง แล้ววาง 5 บรรทัดจาก Scene ทับบรรทัด 1–6 (วิธีอยู่หน้า "ต่อจอกับ Scene ทีละคลิก")</div>

---

## กิจกรรม 1 เช็กลิสต์ระดับ 1 (1/3) Eva Kit และ Scene: หาข้อความของเรา (ต่อ ขั้น 5–8)

<div class="boardcheck" style="background:#fff3e0;border-left:6px solid #ef6c00;border-radius:8px;padding:.2em .6em;margin:.15em 0;font-size:.58em;line-height:1.35"><b>เช็คก่อนต่อบอร์ด:</b> ที่จอบอร์ด หน้า Home › การ์ด <b>BENTO Playground</b> ถ้ายังมีโปรแกรมเก่ารันอยู่ ให้ลบก่อน<br>· กดปุ่มถังขยะที่แถวบนของหน้า (ถ้าขึ้น <b>Tap again</b> ให้กดซ้ำ)<br>· ถ้าโปรแกรมเต็มจอ ให้แตะมุมซ้ายบนของจอ › <b>Delete</b> › <b>Tap again</b><br>บอร์ดจะเริ่มใหม่เอง ถ้าข้ามขั้นนี้ TERMINAL จะขึ้น <code>[MQTT] Connecting to …</code> เองทั้งที่ยังไม่ได้รันอะไร</div>

<div class="sg c2" style="--ph:180px">
<ol class="steps" style="counter-reset:st 4">
<li><span>ที่บอร์ด <b>Eva Kit</b> เสียบสาย USB เข้าช่อง <b>KitProg3</b> <small>(ภาพจาก KIT_PSE84_EVAL user guide ของ Infineon)</small></span><img src="img/steps/s13/s13-a1-05.webp" alt="ภาพขั้น 5: บอร์ด Eva Kit ช่อง USB KitProg3 มุมซ้ายบน (เลข 5)"></li>
<li><span>ใน <b>BENTO IDE</b> มุมขวาบน กด <b>Connect</b> (ต่อค้างอยู่แล้ว ข้าม 3 ขั้นนี้ได้)</span><img src="img/steps/s13/s13-a1-06.webp" alt="ภาพขั้น 6: BENTO IDE ปุ่ม Connect (เลข 6)"></li>
<li><span>ใน <b>Chrome</b> กล่องที่เด้งขึ้น เลือก <b>KitProg3 CMSIS-DAP</b></span><img src="img/steps/s13/s13-a1-07.webp" alt="ภาพขั้น 7: กล่องเลือกพอร์ตของ Chrome แถว KitProg3 CMSIS-DAP (เลข 7)"></li>
<li><span>ใน <b>Chrome</b> กล่องเดิม กด <b>Connect</b></span><img src="img/steps/s13/s13-a1-08.webp" alt="ภาพขั้น 8: กล่องเลือกพอร์ต ปุ่ม Connect (เลข 8)"></li>
</ol>
</div>

---

## กิจกรรม 1 เช็กลิสต์ระดับ 1 (1/3) Eva Kit และ Scene: หาข้อความของเรา (ต่อ ขั้น 9–12)

<div class="sg c2" style="--ph:180px">
<ol class="steps" style="counter-reset:st 8">
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Program to Device</b></span><img src="img/steps/s13/s13-a1-09.webp" alt="ภาพขั้น 9: BENTO IDE ปุ่ม Program to Device (เลข 9)"></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Replace … on the board?</b> กด <b>Replace</b> (ไม่ขึ้นกล่อง ข้ามได้)</span><img src="img/steps/s13/s13-a1-10.webp" alt="ภาพขั้น 10: กล่อง Replace on the board ปุ่ม Replace (เลข 10)"></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b></span><img src="img/steps/s13/s13-a1-11.webp" alt="ภาพขั้น 11: กล่อง Upload Successful ปุ่ม OK (เลข 11)"></li>
<li><span>ที่จอ <b>Eva Kit</b> รอป้ายเป็น <b>LIVE</b> <small>(ภาพ: จอจาก Emulator)</small></span><img src="img/steps/s13/s13-a1-12.webp" alt="ภาพขั้น 12: จอ Eva ป้าย LIVE มุมขวาบน ถ่ายจาก Emulator (เลข 12)"></li>
</ol>
</div>

---

## กิจกรรม 1 เช็กลิสต์ระดับ 1 (1/3) Eva Kit และ Scene: หาข้อความของเรา (ต่อ ขั้น 13–15)

<div class="sg c3" style="--ph:220px">
<ol class="steps" style="counter-reset:st 12">
<li><span>สลับไปหน้าต่าง <b>BENTO Scene</b></span><img src="img/steps/s13/s13-a1-13.webp" alt="ภาพขั้น 13: หน้าต่าง BENTO Scene (เลข 13)"></li>
<li><span>ใน <b>BENTO Scene</b> แถบบน กด <b>เปลี่ยนระบบ</b></span><img src="img/steps/s13/s13-a1-14.webp" alt="ภาพขั้น 14: Scene ปุ่มเปลี่ยนระบบ (เลข 14)"></li>
<li><span>ใน <b>BENTO Scene</b> กล่อง <b>เลือกระบบ</b> กดชื่อระบบของสายเรา (ตารางชื่อระบบท้ายหน้า)</span><img src="img/steps/s13/s13-a1-15.webp" alt="ภาพขั้น 15: Scene รายการเลือกระบบ แถวศูนย์กระจายสินค้าห้องเย็น (เลข 15)"></li>
</ol>
</div>

<div class="think" style="font-size:.62em"><b>ชื่อระบบของแต่ละสาย (ขั้น 15)</b> ห้องเย็น: ศูนย์กระจายสินค้าห้องเย็น · รักษาความปลอดภัย: ระบบความปลอดภัยโรงงานในนิคม EEC · โรงงาน: สายการผลิตบรรจุขวด PET · อาคาร: สำนักงาน ชั้น 7 · พลังงาน: บ้านโซลาร์และแบตเตอรี่ · ร้าน: ร้านกาแฟสาขา · ฟาร์ม: ฟาร์มผัก · การแพทย์: หอผู้ป่วยวิกฤตอายุรกรรม 8 เตียง</div>

---

## กิจกรรม 1 เช็กลิสต์ระดับ 1 (1/3) Eva Kit และ Scene: หาข้อความของเรา (ต่อ ขั้น 16–19)

<div class="sg c2" style="--ph:170px">
<ol class="steps" style="counter-reset:st 15">
<li><span>ใน <b>BENTO Scene</b> แถบบน กดสวิตช์ <b>แผงช่าง</b></span><img src="img/steps/s13/s13-a1-16.webp" alt="ภาพขั้น 16: Scene ปุ่มแผงช่าง (เลข 16)"></li>
<li><span>ใน <b>BENTO Scene</b> แผงซ้าย <b>ต่อบอร์ด</b> กด <b>▸ วิธีต่อบอร์ดใหม่</b> (เฉพาะตอนพับอยู่)</span><img src="img/steps/s13/s13-a1-17.webp" alt="ภาพขั้น 17: Scene แผงต่อบอร์ด หัวข้อวิธีต่อบอร์ดใหม่ (เลข 17)"></li>
<li><span>ใน <b>BENTO Scene</b> แผงซ้าย อ่านช่อง <b>คำนำหน้าหัวข้อ</b> จดไว้ คือ PREFIX ของเรา <small>(ภาพ: ระบบตัวอย่าง ขึ้น tiny/)</small></span><img src="img/steps/s13/s13-a1-18.webp" alt="ภาพขั้น 18: Scene ช่องคำนำหน้าหัวข้อ (เลข 18)"></li>
<li><span>ใน <b>BENTO Scene</b> แผงซ้าย ใต้ <b>บอร์ด</b> ต้องมีชื่อ Eva ของเรา 1 แถว</span><img src="img/steps/s13/s13-a1-19.webp" alt="ภาพขั้น 19: Scene หัวข้อบอร์ด แถวบอร์ดที่ต่อแล้ว (เลข 19)"></li>
</ol>
</div>

<div class="goal"><b>ควรเห็น</b> ใน BENTO Scene ชื่อระบบของสายเรา และแผง <b>ข้อความ MQTT</b> ขึ้นด้านล่าง</div>

---

## กิจกรรม 1 เช็กลิสต์ระดับ 1 (1/3) Eva Kit และ Scene: หาข้อความของเรา (ต่อ ขั้น 20–21)

<div class="sg c2" style="--ph:170px">
<ol class="steps" style="counter-reset:st 19">
<li><span>ใน <b>BENTO Scene</b> แผง <b>ข้อความ MQTT</b> ฝั่ง <b>ที่เน้นดู</b> กด <b>+ หัวข้อ</b></span><img src="img/steps/s13/s13-a1-20.webp" alt="ภาพขั้น 20: Scene แผงข้อความ MQTT ปุ่ม + หัวข้อ (เลข 20)"></li>
<li><span>ใน <b>BENTO Scene</b> ช่อง <b>กรองหัวข้อ</b> พิมพ์ PREFIX ที่จดไว้ แล้วกด Enter</span><img src="img/steps/s13/s13-a1-21.webp" alt="ภาพขั้น 21: Scene ช่องกรองหัวข้อ (เลข 21)"></li>
</ol>
</div>

<div class="goal"><b>ควรเห็น</b> ใน BENTO Scene ราว 5 วินาทีมีแถว <code>…/telemetry</code> ฝั่งขวา ช่อง <b>ที่มา</b> เป็น <b>บอร์ด</b></div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ไม่มีแถว แปลว่า PREFIX ไม่ตรง (ลืม <code>/</code> ท้าย) หรือ topic ที่ส่งกับที่ subscribe สะกดไม่ตรง ไล่จาก Eva ไป Scene ก่อน</div>

---

## กิจกรรม 1 เช็กลิสต์ระดับ 1 (2/3) reTerminal และ Mobile App

<div class="think" style="font-size:.7em"><b>ทาย</b> ค่าบนจอ reTerminal กับบนแอปจะตรงกับค่าในแผงข้อความ MQTT ไหม</div>

<div class="shot"><img src="img/steps/s13/s13-a1-35-plain.webp" alt="จอ reTerminal จริงที่จะได้เห็นระหว่างกิจกรรมนี้" style="max-height:300px"></div>

---

## กิจกรรม 1 เช็กลิสต์ระดับ 1 (2/3) reTerminal และ Mobile App (ต่อ ขั้น 22–25)

<div class="sg c2" style="--ph:170px">
<ol class="steps" style="counter-reset:st 21">
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Welcome</b></span><img src="img/steps/s13/s13-a1-22.webp" alt="ภาพขั้น 22: BENTO IDE แถบบน ปุ่ม Welcome (เลข 22)"></li>
<li><span>ใน <b>BENTO IDE</b> หน้า Welcome กดการ์ด <b>BENTO RPi (reTerminal)</b></span><img src="img/steps/s13/s13-a1-23.webp" alt="ภาพขั้น 23: หน้า Welcome การ์ด BENTO RPi reTerminal (เลข 23)"></li>
<li><span>ใน <b>BENTO IDE</b> คลิกในช่องโค้ด แล้วกด Cmd+A (Windows: Ctrl+A) ตามด้วย Delete ให้ช่องว่าง</span><img src="img/steps/s13/s13-a1-24.webp" alt="ภาพขั้น 24: BENTO IDE เลือกโค้ดทั้งหมดก่อนลบ (เลข 24)"></li>
<li><span>บนโน้ตบุ๊ก ลากไฟล์ reTerminal ของเรา (จอฐาน + <code>s11_reterminal_eva_link.py</code> ที่ Download .py ไว้) มาวางในช่องโค้ดที่ว่าง ตรวจ: บรรทัด 1 ขึ้นต้น <code>BROKER =</code> และมี <code>PREFIX</code> บรรทัดเดียว</span><div class="two"><img src="img/steps/s13/s13-a1-25.webp" alt="ภาพขั้น 25: ช่องโค้ดว่างของ reTerminal ที่วางไฟล์ (เลข 25)"><img src="img/steps/s13/s13-a1-25-b.webp" alt="ภาพขั้น 25: ไฟล์ reTerminal หลังวาง บรรทัด 1 BROKER (เลข 25)"></div></li>
</ol>
</div>

<div class="ifnot" style="font-size:.62em"><b>reTerminal ยังไม่เคยจับคู่กับ Scene</b> (คนละเรื่องกับ PIN ของ IDE) ทำหัวข้อ "จับคู่ reTerminal กับ BENTO Scene" ก่อน</div>

---

## กิจกรรม 1 เช็กลิสต์ระดับ 1 (2/3) reTerminal และ Mobile App (ต่อ ขั้น 26–28)

<div class="sg c3" style="--ph:230px">
<ol class="steps" style="counter-reset:st 25">
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Program to Device</b> กล่อง <b>Program your BENTO RPi</b> ไม่เด้ง ข้ามไปขั้น 34</span><img src="img/steps/s13/s13-a1-26.webp" alt="ภาพขั้น 26: BENTO IDE ปุ่ม Program to Device (เลข 26)"></li>
<li><span>ที่จอ <b>reTerminal</b> หน้าหลัก กด <b>Settings</b> (PIN หมดอายุใน 2 นาที ทำต่อเลย)</span><img src="img/steps/s13/s13-a1-27.webp" alt="ภาพขั้น 27: หน้าหลัก reTerminal ไอคอน Settings (เลข 27)"></li>
<li><span>ที่จอ <b>reTerminal</b> แผงซ้าย กด <b>BENTO IDE</b></span><img src="img/steps/s13/s13-a1-28.webp" alt="ภาพขั้น 28: จอ reTerminal หน้า Settings แถว BENTO IDE (เลข 28)"></li>
</ol>
</div>

<div class="coach" style="font-size:.62em"><b>PIN มี 2 ตัวไม่เหมือนกัน</b> PIN ในกล่องของ IDE หมดอายุใน 2 นาที ส่วน BENTO PIN เป็นของเจ้าของบอร์ด ต้องได้จากโค้ช</div>

---

## กิจกรรม 1 เช็กลิสต์ระดับ 1 (2/3) reTerminal และ Mobile App (ต่อ ขั้น 29–33)

<div class="sg c3" style="--ph:180px">
<ol class="steps" style="counter-reset:st 28">
<li><span>ใน <b>BENTO IDE</b> อ่าน PIN กลางกล่อง <b>Program your BENTO RPi</b></span><img src="img/steps/s13/s13-a1-29.webp" alt="ภาพขั้น 29: การ์ดใน IDE ตำแหน่ง PIN ที่ปิดไว้ (เลข 29)"></li>
<li><span>ที่จอ <b>reTerminal</b> พิมพ์ PIN นั้นในช่อง <b>PIN from BENTO IDE</b> ด้วยแป้นตัวเลขด้านขวา</span><img src="img/steps/s13/s13-a1-30.webp" alt="ภาพขั้น 30: จอ reTerminal ช่องใส่ PIN (เลข 30)"></li>
<li><span>ที่จอ <b>reTerminal</b> กล่อง <b>Enter your BENTO PIN</b> เจ้าของบอร์ดพิมพ์ BENTO PIN ของตัวเอง</span><img src="img/steps/s13/s13-a1-31.webp" alt="ภาพขั้น 31: จอ reTerminal กล่อง Enter your BENTO PIN (เลข 31)"></li>
<li><span>ที่จอ <b>reTerminal</b> กล่องเดิม กด <b>OK</b></span><img src="img/steps/s13/s13-a1-32.webp" alt="ภาพขั้น 32: กล่อง Enter your BENTO PIN ปุ่ม OK (เลข 32)"></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Is this your board?</b> กด <b>Yes</b></span><img src="img/steps/s13/s13-a1-33.webp" alt="ภาพขั้น 33: กล่อง Is this your board ปุ่ม Yes (เลข 33)"></li>
</ol>
</div>

---

## กิจกรรม 1 เช็กลิสต์ระดับ 1 (2/3) reTerminal และ Mobile App (ต่อ ขั้น 34–37)

<div class="sg c2" style="--ph:180px">
<ol class="steps" style="counter-reset:st 33">
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b> (reTerminal ไม่มีกล่อง Replace)</span><img src="img/steps/s13/s13-a1-34.webp" alt="ภาพขั้น 34: กล่อง Upload Successful ปุ่ม OK (เลข 34)"></li>
<li><span>ที่จอ <b>reTerminal</b> อ่านป้ายมุมซ้ายล่าง (SIM หรือ LIVE) และแถว <b>OK WARN ALARM</b></span><img src="img/steps/s13/s13-a1-35.webp" alt="ภาพขั้น 35: จอ reTerminal จริง ป้ายและแถว OK WARN ALARM (เลข 35)"></li>
<li><span>ใน <b>Chrome</b> บนโน้ตบุ๊ก Scene กด <b>+</b> เปิดแท็บใหม่ (แท็บ BENTO IDE เปิดค้างไว้)</span><img src="img/steps/s13/s13-a1-36.webp" alt="ภาพขั้น 36: แถบแท็บของ Chrome ปุ่ม + แท็บใหม่ (เลข 36)"></li>
<li><span>ใน <b>Chrome</b> แท็บใหม่ พิมพ์ <code>http://localhost:8000/?mode=scene</code> ในช่องที่อยู่ แล้ว Enter (หน้าไม่ขึ้น: ใน Terminal ที่โฟลเดอร์ my-app พิมพ์ <code>python3 -m http.server 8000</code> Windows ใช้ <code>py</code> แล้วโหลดหน้าใหม่)</span><img src="img/steps/s13/s13-a1-37.webp" alt="ภาพขั้น 37: ช่องที่อยู่ของ Chrome พิมพ์ที่อยู่แอป (เลข 37)"></li>
</ol>
</div>

<div class="hasb"><b>บอร์ดมีปัญหา:</b> ใน <b>BENTO IDE</b> กด <b>▶ Run on Emulator</b> แทนขั้น 26–34</div>

---

## กิจกรรม 1 เช็กลิสต์ระดับ 1 (2/3) reTerminal และ Mobile App (ต่อ ขั้น 38–40)

<div class="sg c3" style="--ph:260px">
<ol class="steps" style="counter-reset:st 37">
<li><span>ในแอป ตรวจป้าย <b>ต่อแล้ว</b> และ <b>ส่งต่อให้ reTerminal: เปิด</b> แล้วเทียบค่ากับจอ</span><div class="two"><img src="img/steps/s13/s13-a1-38.webp" alt="ภาพขั้น 38: หัวแอป ป้ายการเชื่อมต่อ ต่อแล้ว (เลข 38)"><img src="img/steps/s13/s13-a1-38-b.webp" alt="ภาพขั้น 38: หัวแอป ป้ายส่งต่อให้ reTerminal (เลข 38)"></div></li>
<li><span>ใน <b>Chrome</b> กด <b>×</b> บนแท็บแอป <b>หน้างานของฉัน</b> (ไม่ใช่แท็บ BENTO IDE) ปิดเฉพาะแท็บแอป</span><div class="two"><img src="img/steps/s13/s13-a1-39.webp" alt="ภาพขั้น 39: แถบแท็บของ Chrome แท็บแอป (เลข 39)"><img src="img/steps/s13/s13-a1-39-b.webp" alt="ภาพขั้น 39: ปุ่ม × บนแท็บแอป ภาพขยาย (เลข 39)"></div></li>
<li><span>ที่จอ <b>reTerminal</b> รอ 10 วินาที ต้องขึ้น <b>Eva: ข้อมูลขาด</b> <small>(ภาพ: จาก Emulator)</small></span><img src="img/steps/s13/s13-a1-40.webp" alt="ภาพขั้น 40: จอ reTerminal ป้าย Eva: ข้อมูลขาด (เลข 40)"></li>
</ol>
</div>

---

## กิจกรรม 1 เช็กลิสต์ระดับ 1 (2/3) reTerminal และ Mobile App (ต่อ ขั้น 41–44)

<div class="sg c2" style="--ph:135px">
<ol class="steps" style="counter-reset:st 40">
<li><span>ใน <b>Chrome</b> กด Cmd+Shift+T (Windows: Ctrl+Shift+T) แท็บแอปจะกลับมา</span><img src="img/steps/s13/s13-a1-41.webp" alt="ภาพขั้น 41: หน้าแอปหลังเปิดแท็บกลับ (เลข 41)"></li>
<li><span>ที่ <b>Eva Kit</b> หมุนลูกบิดถึงระดับอันตราย <small>(ภาพ: ลูกบิดบน Emulator)</small></span><img src="img/steps/s13/s13-a1-42.webp" alt="ภาพขั้น 42: ลูกบิดบนแผง HW ของ Emulator ใช้แทนภาพบอร์ด (เลข 42)"></li>
<li><span>ในแอป กด <b>รับทราบเตือน</b> (หรือกด F1 บน reTerminal)</span><img src="img/steps/s13/s13-a1-43.webp" alt="ภาพขั้น 43: แอป ปุ่มรับทราบเตือน (เลข 43)"></li>
<li><span>ในแอป กล่องยืนยัน กด <b>ตกลง</b> ใต้ปุ่มขึ้น "บอร์ดรับแล้ว คำสั่ง #n" <small>(ภาพ: โหมดทดลอง)</small></span><img src="img/steps/s13/s13-a1-44.webp" alt="ภาพขั้น 44: กล่องยืนยันของแอป ปุ่มตกลง (เลข 44)"></li>
</ol>
</div>

<div class="goal"><b>ผ่านเมื่อ</b> ค่าเดียวกันบน 3 ที่ คือแผง MQTT จอ reTerminal จริง และแอปโหมด scene ขั้น 44 ขึ้น "บอร์ดรับแล้ว" และบอร์ดจริงเปลี่ยนเมื่อกดรับทราบ</div>

<div class="hasb"><b>บอร์ดมีปัญหา:</b> ขั้น 37 เปิดแอป <code>?mode=demo</code> รอแถบแดง กดรับทราบ (บอร์ดทดลองในแอปตอบ ไม่ใช่บอร์ดจริง)</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ป้าย Eva ไม่ขยับ แปลว่าแท็บแอปโหมด scene ปิดอยู่ หรือ <code>ret=</code> ไม่ตรงชื่อที่จับคู่ กดรับทราบจากมือถือทางสะพานแล้วไม่มีอะไรเกิด ถูกแล้ว มือถือทางสะพานอ่านอย่างเดียว</div>

---

## กิจกรรม 1 เช็กลิสต์ระดับ 1 (3/3) ให้ Scene ตัดสินภารกิจของสายเรา

<div class="duo">
<figure><img src="img/course/s13-mission-man-trap-pass.webp" alt="แท็บภารกิจของ Scene ขึ้น Pass every check held in 0.1 s ภารกิจ Person trapped in a freezer" style="max-height:150px"><figcaption>ห้องเย็น <code>man_trap</code></figcaption></figure>
<figure><img src="img/course/s13-mission-supervisory-pass.webp" alt="แท็บภารกิจของ Scene ขึ้น Pass every check held in 1.6 s ภารกิจ Report a closed sprinkler valve" style="max-height:150px"><figcaption>รักษาความปลอดภัย <code>supervisory</code></figcaption></figure>
</div>
<table class="lines">
<tr><td><b>สาย และจอ</b></td><td><b>ภารกิจ</b></td><td><b>ชื่อภารกิจบนจอ</b></td></tr>
<tr><td>ห้องเย็น <a href="https://ide.bentoedge.com/?example=hmi-logistics-scene-basic" target="_blank"><code>hmi-logistics-scene-basic</code></a></td><td><code>man_trap</code></td><td>คนติดในห้องแช่แข็ง</td></tr>
<tr><td>รักษาความปลอดภัย <a href="https://ide.bentoedge.com/?example=hmi-security-scene-basic" target="_blank"><code>hmi-security-scene-basic</code></a></td><td><code>supervisory</code></td><td>วาล์วสปริงเกอร์ปิด ต้องแจ้งก่อนเข้ากะ</td></tr>
<tr><td>โรงงาน <a href="https://ide.bentoedge.com/?example=hmi-industry-scene-basic" target="_blank"><code>hmi-industry-scene-basic</code></a></td><td><code>air_low</code></td><td>ลมอัดตก</td></tr>
<tr><td>อาคาร <a href="https://ide.bentoedge.com/?example=hmi-building-scene-basic" target="_blank"><code>hmi-building-scene-basic</code></a></td><td><code>server_room_hot</code></td><td>เฝ้าห้องเซิร์ฟเวอร์</td></tr>
<tr><td>พลังงาน <a href="https://ide.bentoedge.com/?example=hmi-energy-scene-basic" target="_blank"><code>hmi-energy-scene-basic</code></a></td><td><code>overvoltage</code></td><td>แจ้งเตือนอินเวอร์เตอร์ตัดเพราะแรงดันสูง</td></tr>
<tr><td>ร้าน <a href="https://ide.bentoedge.com/?example=hmi-pos-scene-basic" target="_blank"><code>hmi-pos-scene-basic</code></a></td><td><code>fridge_door</code></td><td>ประตูตู้แช่เปิดค้าง</td></tr>
<tr><td>ฟาร์ม <code>hmi-farm-scene-basic</code> (Eva Kit: รันบน Emulator) การแพทย์ <code>hmi-medical-devices-scene-basic</code></td><td>โค้ชเฉลยบนจอ</td><td></td></tr>
</table>
<div class="no" style="font-size:.7em">ภารกิจของสายตัดสินจาก Emulator ที่ต่อ Scene (บอร์ดที่จับคู่ส่งหัวข้อคนละที่) ขั้นนี้จึงไม่ลงบอร์ด</div>
<div class="credit">ภาพจาก BENTO Scene 0.7.3 (หน้าจอภาษาอังกฤษ) "Pass" = ผ่าน ภารกิจในตาราง โค้ชรันกับตัวอย่างที่ไม่แก้โค้ดใน Emulator แล้วผ่าน</div>

---

<!-- emu-ok: ภารกิจของสายตัดสินจาก Emulator ที่ต่อ Scene (Scene mode-1 teaching) บอร์ดที่จับคู่ส่งหัวข้อคนละที่ -->

## กิจกรรม 1 เช็กลิสต์ระดับ 1 (3/3) ให้ Scene ตัดสินภารกิจของสายเรา (ต่อ ขั้น 1–6)

<div class="think" style="font-size:.72em"><b>ทาย</b> ตัวอย่างที่ยังไม่แก้โค้ด จะผ่านภารกิจของสายเราไหม</div>

<div class="sg c3" style="--ph:170px">
<ol class="steps" style="counter-reset:st 0">
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Examples</b></span><img src="img/steps/s13/s13-mi-01.webp" alt="ภาพขั้น 1: BENTO IDE ปุ่ม Examples (เลข 1)"></li>
<li><span>ใน <b>BENTO IDE</b> พิมพ์ชื่อจอของสาย (ตารางหน้าแรกของ 3/3) ในช่องค้นหา</span><img src="img/steps/s13/s13-mi-02.webp" alt="ภาพขั้น 2: BENTO IDE ช่องค้นหาตัวอย่าง (เลข 2)"></li>
<li><span>ใน <b>BENTO IDE</b> กดการ์ดจอนั้น</span><img src="img/steps/s13/s13-mi-03.webp" alt="ภาพขั้น 3: การ์ดตัวอย่างจอของสาย (เลข 3)"></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Open in Python</b> (ถ้าขึ้นกล่อง <b>แทนที่โค้ดในตัวแก้ไข?</b> กดปุ่มม่วง <b>เปิด …</b>)</span><img src="img/steps/s13/s13-mi-04.webp" alt="ภาพขั้น 4: ปุ่ม Open in Python (เลข 4)"></li>
<li><span>สลับไปหน้าต่าง <b>BENTO Scene</b></span><img src="img/steps/s13/s13-mi-05.webp" alt="ภาพขั้น 5: หน้าต่าง BENTO Scene (เลข 5)"></li>
<li><span>ใน <b>BENTO Scene</b> จับคู่หลังเปิดระบบนี้ (ระบบนี้จับคู่แล้วข้าม 6–7): ตั้ง <b>เครื่องนี้เท่านั้น</b> › กด <b>จับคู่ BENTO IDE</b> › กด <b>คัดลอก</b> (ขั้นเต็ม คาบ 1 กิจกรรม 1)</span><img src="img/course/s01-pair-scene.webp" alt="หน้าต่างจับคู่ BENTO IDE ของ Scene เลข 1 รหัส 9 ตัวกับเวลาที่ใช้ได้อีก เลข 2 คิวอาร์ เลข 3 รายการที่อยู่สำหรับคัดลอก แถวล่างสุดคือ IDE บนเครื่องนี้"></li>
</ol>
</div>

---

<!-- emu-ok: ภารกิจของสายตัดสินจาก Emulator ที่ต่อ Scene (Scene mode-1 teaching) บอร์ดที่จับคู่ส่งหัวข้อคนละที่ -->

## กิจกรรม 1 เช็กลิสต์ระดับ 1 (3/3) ให้ Scene ตัดสินภารกิจของสายเรา (ต่อ ขั้น 7–12)

<div class="sg c3">
<ol class="steps" style="counter-reset:st 6">
<li><span>ใน <b>BENTO IDE</b> ปุ่ม <b>BENTO Scene</b> › วางในช่อง <b>ข้อความ QR</b> › <b>จับคู่ · Pair</b></span><img src="img/course/s01-pair-ide.webp" alt="การ์ดเชื่อมต่อ BENTO Scene ใน IDE หลังจับคู่แล้ว เลข 1 ปุ่มตรวจการเชื่อมต่อ เลข 2 ชื่อ Scene ที่จับคู่และ PREFIX เลข 3 ปุ่มเปิดใน Scene"></li>
<li><span>สลับกลับไปหน้าต่าง <b>BENTO IDE</b></span><img src="img/steps/s13/s13-mi-08.webp" alt="ภาพขั้น 8: หน้าต่าง BENTO IDE ก่อนวาง (เลข 8)"></li>
<li><span>ใน <b>BENTO IDE</b> ดูบรรทัด 1 ยังเป็น <code>SCENE_IP = ""</code> ไม่ต้องแก้ <small>(ภาพถ่ายตอนลากเลือกไว้ ไม่ต้องเลือก)</small></span><img src="img/steps/s13/s13-mi-09.webp" alt="ภาพขั้น 9: BENTO IDE บรรทัด 1 ถึง 6 เริ่มที่ SCENE_IP (เลข 9)"></li>
<li><span>ไม่ต้องวาง 5 บรรทัดจาก Scene IDE ใส่ 127.0.0.1 พอร์ต และ PREFIX ให้เองตอนกด <b>Run on Emulator</b> อย่าพิมพ์ IP หรือ <code>localhost</code> เอง</span></li>
<li><span>ใน <b>BENTO IDE</b> มุมขวาบนของช่องโค้ด กด <b>▶ Run on Emulator</b></span><img src="img/steps/s13/s13-mi-11.webp" alt="ภาพขั้น 11: BENTO IDE ปุ่ม Run on Emulator (เลข 11)"></li>
<li><span>ใน <b>Chrome</b> ถ้าเด้งถาม <b>Access other apps and services on this device</b> กด <b>Allow</b></span><img src="img/steps/s13/s13-mi-12.webp" alt="ภาพขั้น 12: กล่องขออนุญาตของ Chrome ปุ่ม Allow (เลข 12)"></li>
</ol>
</div>

---

<!-- emu-ok: ภารกิจของสายตัดสินจาก Emulator ที่ต่อ Scene (Scene mode-1 teaching) บอร์ดที่จับคู่ส่งหัวข้อคนละที่ -->

## กิจกรรม 1 เช็กลิสต์ระดับ 1 (3/3) ให้ Scene ตัดสินภารกิจของสายเรา (ต่อ ขั้น 13–18)

<div class="sg c3">
<ol class="steps" style="counter-reset:st 12">
<li><span>ที่จอ <b>Emulator</b> ตอนระบบปกติ แตะ <b>ส่งสถานะ</b> 1 ครั้ง (ถ้ามีปุ่ม) <small>(ภาพ: BENTO Emulator ต่อตัวจำลอง Scene ป้ายขึ้น LIVE)</small></span><img src="img/steps/s13/s13-mi-13.webp" alt="ภาพขั้น 13: จอ Emulator ป้าย LIVE ต่อ Scene แล้ว ปุ่มส่งสถานะ (เลข 13)"></li>
<li><span>สลับไปหน้าต่าง <b>BENTO Scene</b> (แผงล่างยังไม่ขึ้น กด <b>แผงช่าง</b>)</span><img src="img/steps/s13/s13-mi-14.webp" alt="ภาพขั้น 14: Scene ปุ่มแผงช่าง (เลข 14)"></li>
<li><span>ใน <b>BENTO Scene</b> แผงล่าง กดแท็บ <b>ภารกิจ</b></span><img src="img/steps/s13/s13-mi-15.webp" alt="ภาพขั้น 15: Scene แท็บภารกิจ (เลข 15)"></li>
<li><span>ใน <b>BENTO Scene</b> กดชื่อภารกิจของสาย (คอลัมน์ <b>ชื่อภารกิจบนจอ</b> ในตารางหน้าแรกของ 3/3)</span><img src="img/steps/s13/s13-mi-16.webp" alt="ภาพขั้น 16: Scene รายการภารกิจ ในภาพชี้ภารกิจแรกของห้องเย็น (เลข 16)"></li>
<li><span>ใน <b>BENTO Scene</b> กด <b>ใช้ ×10</b> (ถ้าขึ้น)</span><img src="img/steps/s13/s13-mi-17.webp" alt="ภาพขั้น 17: Scene ปุ่มใช้ ×10 (เลข 17)"></li>
<li><span>ใน <b>BENTO Scene</b> กด <b>เริ่ม</b></span><img src="img/steps/s13/s13-mi-18.webp" alt="ภาพขั้น 18: Scene ปุ่มเริ่ม (เลข 18)"></li>
</ol>
</div>

---

<!-- emu-ok: ภารกิจของสายตัดสินจาก Emulator ที่ต่อ Scene (Scene mode-1 teaching) บอร์ดที่จับคู่ส่งหัวข้อคนละที่ -->

## กิจกรรม 1 เช็กลิสต์ระดับ 1 (3/3) ให้ Scene ตัดสินภารกิจของสายเรา (ต่อ ขั้น 19)

<div class="sg c2" style="--ph:200px">
<ol class="steps" style="counter-reset:st 18">
<li><span>ใน <b>BENTO Scene</b> ดูแต่ละข้อจนการ์ดสรุปผลขึ้น</span><img src="img/steps/s13/s13-mi-19.webp" alt="ภาพขั้น 19: การ์ดภารกิจของ Scene สรุปผ่าน ภารกิจคนติดในห้องแช่แข็ง (เลข 19)"></li>
</ol>
</div>

<div class="goal"><b>ควรเห็น</b> การ์ดสรุปผลอย่างใดอย่างหนึ่ง: <b>ผ่าน</b> <b>ไม่ผ่าน</b> หรือ <b>ยังตัดสินไม่ได้</b> ตัวอย่างของโค้ช ห้องเย็นผ่านทุกข้อใน 0.1 วินาที (เวลาระบบ) รักษาความปลอดภัยผ่านใน 1.6 วินาที สายอื่นโค้ชเฉลยบนจอ</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> <b>ยังตัดสินไม่ได้</b> แปลว่ามีการกดรีเซ็ตระบบหรือหยุดเวลาระหว่างตรวจ ไม่ใช่ไม่ผ่าน <b>ไม่ผ่าน</b> ให้เปิดแถว <code>gateway/status</code> ในแผงข้อความ ดูชื่อคำเตือนที่บอร์ดส่ง</div>

<div class="goal"><b>ควรเห็น (หลังขั้น 4)</b> ใน BENTO IDE โค้ดของจอสายเรา บรรทัด 1 คือ <code>SCENE_IP = ""</code></div>

<div class="goal"><b>ควรเห็น (หลังขั้น 11)</b> ใน BENTO IDE แถบ TERMINAL ขึ้น <code>[emulator] connected to the real broker</code> และป้ายบนจอ Emulator ไม่เป็น SIM แล้ว</div>

---

## กิจกรรม 2 กันเตือนผิด: ยืนยัน N รอบ

<div class="think" style="font-size:.72em"><b>ทาย</b> ค่ากระโดดวูบเดียว ป้ายซ้ายกับป้ายขวาจะต่างกันอย่างไร</div>

<figure style="margin:0"><img src="img/ex/aiot-s12-02-confirm-n.webp" alt="ป้ายเชื่อทันทีกับยืนยัน 3 รอบ" style="max-height:170px;display:block;margin:0 auto;filter:none"><figcaption><a href="https://ide.bentoedge.com/?example=aiot-s12-02-confirm-n" target="_blank"><code>aiot-s12-02-confirm-n</code></a> ภาพจาก BENTO Emulator ภาพท้ายรอบ: เชื่อทันทีเตือน 6 ครั้ง ยืนยัน 3 รอบเตือน 1 ครั้ง</figcaption></figure>

---

## กิจกรรม 2 กันเตือนผิด: ยืนยัน N รอบ (ต่อ ขั้น 1–6)

<div class="sg c3" style="--ph:180px">
<ol class="steps" style="counter-reset:st 0">
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Welcome</b></span><img src="img/steps/s13/s13-a2-01.webp" alt="ภาพขั้น 1: BENTO IDE แถบบน ปุ่ม Welcome (เลข 1)"></li>
<li><span>ใน <b>BENTO IDE</b> หน้า Welcome กดการ์ด <b>PSoC Edge Eval Kit</b> (หน้าต่างยังค้าง กด ✕)</span><img src="img/steps/s13/s13-a2-02.webp" alt="ภาพขั้น 2: หน้า Welcome การ์ด PSoC Edge Eval Kit (เลข 2)"></li>
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Examples</b></span><img src="img/steps/s13/s13-a2-03.webp" alt="ภาพขั้น 3: BENTO IDE ปุ่ม Examples (เลข 3)"></li>
<li><span>ใน <b>BENTO IDE</b> พิมพ์ <code>aiot-s12-02-confirm-n</code> ในช่องค้นหา</span><img src="img/steps/s13/s13-a2-04.webp" alt="ภาพขั้น 4: ช่องค้นหาตัวอย่าง (เลข 4)"></li>
<li><span>ใน <b>BENTO IDE</b> กดการ์ดตัวอย่างนั้น</span><img src="img/steps/s13/s13-a2-05.webp" alt="ภาพขั้น 5: การ์ดตัวอย่าง confirm-n (เลข 5)"></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Open in Python</b> (ถ้าขึ้นกล่อง <b>แทนที่โค้ดในตัวแก้ไข?</b> กดปุ่มม่วง <b>เปิด …</b>)</span><img src="img/steps/s13/s13-a2-06.webp" alt="ภาพขั้น 6: ปุ่ม Open in Python (เลข 6)"></li>
</ol>
</div>

<div class="goal"><b>ควรเห็น</b> ใน BENTO IDE โค้ดของตัวอย่างในแท็บ <b>Python</b></div>

---

## กิจกรรม 2 กันเตือนผิด: ยืนยัน N รอบ (ต่อ ขั้น 7–12)

<div class="boardcheck" style="background:#fff3e0;border-left:6px solid #ef6c00;border-radius:8px;padding:.2em .6em;margin:.15em 0;font-size:.58em;line-height:1.35"><b>เช็คก่อนต่อบอร์ด:</b> ที่จอบอร์ด หน้า Home › การ์ด <b>BENTO Playground</b> ถ้ายังมีโปรแกรมเก่ารันอยู่ ให้ลบก่อน<br>· กดปุ่มถังขยะที่แถวบนของหน้า (ถ้าขึ้น <b>Tap again</b> ให้กดซ้ำ)<br>· ถ้าโปรแกรมเต็มจอ ให้แตะมุมซ้ายบนของจอ › <b>Delete</b> › <b>Tap again</b><br>บอร์ดจะเริ่มใหม่เอง ถ้าข้ามขั้นนี้ TERMINAL จะขึ้น <code>[MQTT] Connecting to …</code> เองทั้งที่ยังไม่ได้รันอะไร</div>

<div class="sg c3">
<ol class="steps" style="counter-reset:st 6">
<li><span>ใน <b>BENTO IDE</b> มุมขวาบน กด <b>Connect</b> (ต่อค้างอยู่แล้ว ข้าม 3 ขั้นนี้ได้)</span><img src="img/steps/s13/s13-a2-07.webp" alt="ภาพขั้น 7: BENTO IDE ปุ่ม Connect (เลข 7)"></li>
<li><span>ใน <b>Chrome</b> กล่องที่เด้งขึ้น เลือก <b>KitProg3 CMSIS-DAP</b></span><img src="img/steps/s13/s13-a2-08.webp" alt="ภาพขั้น 8: กล่องเลือกพอร์ตของ Chrome แถว KitProg3 CMSIS-DAP (เลข 8)"></li>
<li><span>ใน <b>Chrome</b> กล่องเดิม กด <b>Connect</b></span><img src="img/steps/s13/s13-a2-09.webp" alt="ภาพขั้น 9: กล่องเลือกพอร์ต ปุ่ม Connect (เลข 9)"></li>
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Program to Device</b></span><img src="img/steps/s13/s13-a2-10.webp" alt="ภาพขั้น 10: BENTO IDE ปุ่ม Program to Device (เลข 10)"></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Replace … on the board?</b> กด <b>Replace</b> (ไม่ขึ้นกล่อง ข้ามได้)</span><img src="img/steps/s13/s13-a2-11.webp" alt="ภาพขั้น 11: กล่อง Replace on the board ปุ่ม Replace (เลข 11)"></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b></span><img src="img/steps/s13/s13-a2-12.webp" alt="ภาพขั้น 12: กล่อง Upload Successful ปุ่ม OK (เลข 12)"></li>
</ol>
</div>

<div class="hasb"><b>บอร์ดมีปัญหา:</b> แทนขั้น 7–12 ใน <b>BENTO IDE</b> กด <b>▶ Run on Emulator</b> รอช่องสถานะมุมขวาบนของ Emulator ขึ้น <b>done</b></div>

---

## กิจกรรม 2 กันเตือนผิด: ยืนยัน N รอบ (ต่อ ขั้น 13–14)

<div class="sg c2" style="--ph:250px">
<ol class="steps" style="counter-reset:st 12">
<li><span>ที่จอ <b>Eva Kit</b> ดูป้ายสองใบตอนค่าวูบ อ่าน <b>เปลี่ยนแล้ว</b> ใต้ป้ายท้ายรอบ</span><img src="img/steps/s13/s13-a2-13.webp" alt="ภาพขั้น 13: จอตัวอย่างใน Emulator ตัวเลขเปลี่ยนแล้วใต้ป้ายสองใบ (เลข 13)"></li>
<li><span><b>อ่าน</b> ใน <b>BENTO IDE</b> โค้ดตัวอย่าง บรรทัด 87–88 (ตัวนับ) และ 104–112 (ครบ N จึงเปลี่ยน)</span><div class="two"><img src="img/steps/s13/s13-a2-14.webp" alt="ภาพขั้น 14: โค้ดตัวอย่าง บรรทัด pending และ streak (เลข 14)"><img src="img/steps/s13/s13-a2-14-b.webp" alt="ภาพขั้น 14: โค้ดตัวอย่าง บรรทัดที่เปลี่ยนเมื่อครบ CONFIRM_N (เลข 14)"></div></li>
</ol>
</div>

<div class="dots">

บรรทัด 87–88 `pending` ระดับที่กำลังจะเชื่อ `streak` เห็นระดับนั้นติดกันกี่รอบ → จอยังไม่เปลี่ยน
บรรทัด 110–112 ครบ `CONFIRM_N` จึง `state = pending` → ป้ายเปลี่ยน และ "เปลี่ยนแล้ว" เพิ่ม 1

</div>

---

## กิจกรรม 2 กันเตือนผิด: ยืนยัน N รอบ (ต่อ ขั้น 15–16)

<div class="sg c2" style="--ph:220px">
<ol class="steps" style="counter-reset:st 14">
<li><span>ใน <b>BENTO IDE</b> คลิกในช่องโค้ด แล้วกด Cmd+A (Windows: Ctrl+A) ตามด้วย Delete ให้ช่องว่าง</span><img src="img/steps/s13/s13-a2-15.webp" alt="ภาพขั้น 15: BENTO IDE เลือกโค้ดทั้งหมดก่อนลบ (เลข 15)"></li>
<li><span>บนโน้ตบุ๊ก ลากไฟล์ Eva ของเรา (<code>main.py</code> ที่ Download .py ไว้ หรือ <code>s11_eva_field_node.py</code>) จากโฟลเดอร์ Downloads มาวางในช่องโค้ดที่ว่าง ตรวจ: บรรทัด 1 ขึ้นต้น <code>BROKER =</code> และมี <code>PREFIX</code> บรรทัดเดียว หัวไฟล์มีชื่อ <code>s11_eva_field_node.py</code></span><div class="two"><img src="img/steps/s13/s13-a2-16.webp" alt="ภาพขั้น 16: ช่องโค้ดว่าง ที่วางไฟล์ (เลข 16)"><img src="img/steps/s13/s13-a2-16-b.webp" alt="ภาพขั้น 16: ไฟล์ Eva หลังวาง บรรทัด 1 BROKER (เลข 16)"></div></li>
</ol>
</div>

<div class="ifnot" style="font-size:.62em"><b>หาไฟล์ Eva ของเราไม่เจอ:</b> ใน <b>Chrome</b> เปิด <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/examples/s11_eva_field_node.py" target="_blank"><code>s11_eva_field_node.py</code></a> กดปุ่ม <b>Copy raw file</b> วางในช่องโค้ดที่ว่าง แล้ววาง 5 บรรทัดจาก Scene ทับบรรทัด 1–6 (วิธีอยู่หน้า "ต่อจอกับ Scene ทีละคลิก")</div>

---

## กิจกรรม 2 กันเตือนผิด: ยืนยัน N รอบ (ต่อ ขั้น 17–18)

<div class="sg c2" style="--ph:250px">
<ol class="steps" style="counter-reset:st 16">
<li><span><b>แก้ ก</b> ใน <b>BENTO IDE</b> ลากเลือกทั้งบรรทัด <code>V["level"] = judge(...)</code> ตั้งแต่ขอบซ้ายสุด (ราวบรรทัด 377)</span><img src="img/steps/s13/s13-a2-17.webp" alt="ภาพขั้น 17: ไฟล์ Eva เลือกบรรทัด judge (เลข 17)"></li>
<li><span>ใน <b>BENTO IDE</b> กด Cmd+V (Windows: Ctrl+V) วางโค้ด<b>กล่อง ก</b> (คัดลอกจากหน้าโค้ด) ตรวจ: บรรทัด <code>new = judge(</code> เยื้องเท่าบรรทัด <code>old =</code> ด้านบน</span><img src="img/steps/s13/s13-a2-18.webp" alt="ภาพขั้น 18: ไฟล์ Eva หลังวางกล่อง ก (เลข 18)"></li>
</ol>
</div>

---

## กิจกรรม 2 กันเตือนผิด: ยืนยัน N รอบ (ต่อ โค้ดกล่อง ก)

<p style="font-size:.7em;margin:.1em 0"><b>กล่อง ก</b> (ขั้น 18) กดปุ่มคัดลอกของกล่องนี้ แล้ววางทับบรรทัด <code>V["level"] = judge(...)</code> ที่เลือกไว้ (ราวบรรทัด 377) ตรวจ: <code>new = judge(</code> เยื้องเท่า <code>old =</code></p>

```python
        new = judge(V["value"], old, V["warn"])
        if new == pending:
            streak += 1
        else:
            pending, streak = new, 1
        if streak >= CONFIRM_N:
            V["level"] = new
```

<div class="shot"><img src="img/steps/s13/s13-crop-confirm-markers.webp" alt="ตัวอย่าง aiot-s12-02-confirm-n A ป้ายยืนยัน 3 รอบ B แถบ streak C จำนวนครั้งที่เปลี่ยนแล้วของป้ายยืนยัน" style="max-height:110px"></div>

<div class="dots">

**A** `if streak >= CONFIRM_N:` → ป้าย "ยืนยัน 3 รอบ" เปลี่ยนเมื่อครบเท่านั้น
**B** `streak += 1` → แถบ streak ยาวขึ้น ค่าเปลี่ยนก็นับใหม่
**C** `V["level"] = new` → ระดับเปลี่ยน ในตัวอย่างคือ "เปลี่ยนแล้ว" เพิ่ม 1

</div>

---

## กิจกรรม 2 กันเตือนผิด: ยืนยัน N รอบ (ต่อ ขั้น 19–20)

<div class="sg c2" style="--ph:250px">
<ol class="steps" style="counter-reset:st 18">
<li><span><b>แก้ ข</b> ใน <b>BENTO IDE</b> เลื่อนขึ้น ลากเลือกทั้งบรรทัด <code>while True:</code> ของลูปหลัก (ราวบรรทัด 364 ติดขอบซ้าย)</span><img src="img/steps/s13/s13-a2-19.webp" alt="ภาพขั้น 19: ไฟล์ Eva เลือกบรรทัด while True (เลข 19)"></li>
<li><span>ใน <b>BENTO IDE</b> กด Cmd+V (Windows: Ctrl+V) วางโค้ด<b>กล่อง ข</b> ตรวจ: <code>CONFIRM_N</code> และ <code>while True:</code> ชิดขอบซ้าย ตั้ง N เอง เขียนเหตุผลในหัวไฟล์</span><img src="img/steps/s13/s13-a2-20.webp" alt="ภาพขั้น 20: ไฟล์ Eva หลังวางกล่อง ข (เลข 20)"></li>
</ol>
</div>

---

## กิจกรรม 2 กันเตือนผิด: ยืนยัน N รอบ (ต่อ โค้ดกล่อง ข)

<p style="font-size:.7em;margin:.1em 0"><b>กล่อง ข</b> (ขั้น 20) กดปุ่มคัดลอกของกล่องนี้ แล้ววางทับบรรทัด <code>while True:</code> ที่เลือกไว้ (ราวบรรทัด 364) ตรวจ: <code>while True:</code> มี 1 บรรทัดตรงนั้น ชิดขอบซ้าย</p>

```python
CONFIRM_N = 3              # ช้าลง 3 x READ_MS
pending, streak = 0, 0
while True:
```

<div class="shot"><img src="img/steps/s13/s13-crop-confirm-markers.webp" alt="ตัวอย่าง aiot-s12-02-confirm-n A ป้ายยืนยัน 3 รอบ B แถบ streak C จำนวนครั้งที่เปลี่ยนแล้วของป้ายยืนยัน" style="max-height:120px"></div>
<div class="credit">ภาพจาก BENTO Emulator ตัวอย่าง aiot-s12-02-confirm-n กติกาเดียวกับกรอบซ้าย ไฟล์ s11_eva_field_node.py ไม่มีป้ายเหล่านี้</div>

<div class="dots">

**A** `CONFIRM_N = 3` บรรทัด 16 ของตัวอย่าง → ป้าย "ยืนยัน 3 รอบ"
**B** `streak += 1` บรรทัด 104 → แถบ streak ยาวขึ้น
**C** `changes += 1` บรรทัด 112 → "เปลี่ยนแล้ว" เพิ่ม 1 ในไฟล์เราคือ `V["level"] = new`

</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> วูบห่าง ๆ 3 ครั้งแล้วจอเตือน แปลว่าตัวนับไม่รีเซ็ตเมื่อค่ากลับมาปกติ ดูตัวแปร streak ในตัวอย่าง จอไม่ตอบลูกบิด ดูหัวไฟล์คาบ 11</div>

---

## กิจกรรม 2 กันเตือนผิด: ยืนยัน N รอบ (ต่อ ขั้น 21–24)

<div class="sg c2" style="--ph:180px">
<ol class="steps" style="counter-reset:st 20">
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Program to Device</b></span><img src="img/steps/s13/s13-a2-21.webp" alt="ภาพขั้น 21: BENTO IDE ปุ่ม Program to Device (เลข 21)"></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Replace … on the board?</b> กด <b>Replace</b> (ไม่ขึ้นกล่อง ข้ามได้)</span><img src="img/steps/s13/s13-a2-22.webp" alt="ภาพขั้น 22: กล่อง Replace on the board ปุ่ม Replace (เลข 22)"></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b></span><img src="img/steps/s13/s13-a2-23.webp" alt="ภาพขั้น 23: กล่อง Upload Successful ปุ่ม OK (เลข 23)"></li>
<li><span><b>ทำ</b> ที่ <b>Eva Kit</b> หมุนลูกบิดข้ามเกณฑ์แล้วรีบหมุนกลับ จอต้องไม่เตือน หมุนค้าง จอต้องเตือน <small>(ภาพ: ลูกบิดบน Emulator)</small></span><img src="img/steps/s13/s13-a2-24.webp" alt="ภาพขั้น 24: ลูกบิดบนแผง HW ของ Emulator ใช้แทนภาพบอร์ด (เลข 24)"></li>
</ol>
</div>

<div class="goal"><b>ผ่านเมื่อ</b> สาธิต 2 กรณี ค่าเกินวูบเดียวไม่เตือน ค่าเกินต่อเนื่องเตือน และตอบได้ว่า "ช้าไปกี่วินาที" (N × <code>READ_MS</code> 500 ms)</div>

<div class="hasb"><b>บอร์ดมีปัญหา:</b> ใน <b>BENTO IDE</b> กด <b>▶ Run on Emulator</b> แล้วหมุนลูกบิดที่แผง <b>HW</b> ของ Emulator</div>

---

<!-- _class: brk -->

# พัก 10 นาที

เซฟไฟล์ที่รันได้เป็นสำเนา `v_ok` ก่อนลุก

<!-- nopic-ok: หน้าพัก 10 นาที ไม่มีเนื้อหาให้ประกอบภาพ -->

---

## กิจกรรม 3 เขียนสคริปต์ทดสอบ 3 งาน: ภาษาของผู้ใช้

<div class="play">
<div>
<div class="shot"><img src="img/ex/hmi-logistics-scene-basic.webp" alt="จอห้องเย็นที่ผู้ทดสอบเห็น" style="max-height:230px"></div>
<div class="credit">ผู้ทดสอบเห็นแค่จอนี้ ไม่เห็นโค้ด ไม่รู้ว่า topic คืออะไร ภาพจาก BENTO Emulator</div>
<div class="warn" style="font-size:.7em">อย่าใช้: "ลอง subscribe topic alarm" "กดปุ่มที่ publish ack"</div>
<div class="tip" style="font-size:.7em">ใช้: "ตอนนี้มีอะไรต้องรีบทำไหม" "บอกระบบว่าคุณเห็นแล้ว"</div>
</div>
<div>
<div class="think" style="font-size:.72em"><b>ทาย</b> คำไหนในงานของเราที่ผู้ใช้จะไม่เข้าใจ</div>
</div>
</div>

---

## กิจกรรม 3 เขียนสคริปต์ทดสอบ 3 งาน: ภาษาของผู้ใช้ (ต่อ ขั้น 1–4)

<div class="sg c2" style="--ph:190px">
<ol class="steps" style="counter-reset:st 0">
<li><span>บนโน้ตบุ๊ก ใน VS Code เปิด <code>project/USER_TEST_SCRIPT_th.md</code> ข้อ 3 เขียนงาน 1 <b>อ่านสถานะ</b> เช่น "ตอนนี้ห้องแช่แข็งปกติไหม"</span><img src="img/steps/s13/s13-a3-01.webp" alt="ภาพขั้น 1: สคริปต์ทดสอบ แถวงาน 1 (เลข 1)"></li>
<li><span>บนโน้ตบุ๊ก เขียนงาน 2 <b>รับมือเหตุ</b> "ถ้าคุณเป็นหัวหน้ากะ ตอนนี้จะทำอะไร" ก่อนยื่นงาน หมุนลูกบิด <b>Eva Kit</b> ให้ถึงระดับอันตราย</span><img src="img/steps/s13/s13-a3-02.webp" alt="ภาพขั้น 2: สคริปต์ทดสอบ แถวงาน 2 (เลข 2)"></li>
<li><span>บนโน้ตบุ๊ก เขียนงาน 3 <b>สั่งจากไกล</b> "สมมติคุณอยู่ที่ออฟฟิศ ใช้แอปนี้รับทราบเหตุ" ยื่นแอปโหมด scene ให้ผู้ทดสอบ</span><img src="img/steps/s13/s13-a3-03.webp" alt="ภาพขั้น 3: สคริปต์ทดสอบ แถวงาน 3 (เลข 3)"></li>
<li><span>บนโน้ตบุ๊ก อ่านทวนหาคำเทคนิค เขียนเป็นคำของผู้ใช้ แล้วซ้อมพูดเปิดกับเพื่อน 1 รอบ</span><img src="img/steps/s13/s13-a3-04.webp" alt="ภาพขั้น 4: สคริปต์ทดสอบ ส่วนพูดเปิด (เลข 4)"></li>
</ol>
</div>

---

## กิจกรรม 3 เขียนสคริปต์ทดสอบ 3 งาน: ภาษาของผู้ใช้ (ต่อ ผ่านเมื่อ)

<div class="goal"><b>ผ่านเมื่อ</b> โค้ชอ่านแล้วไม่มีคำเทคนิค และทุกงานวัดผลได้ (สำเร็จ / ไม่สำเร็จ / เวลา) ผูกกับจอจริง เช่น เหตุ <code>man_trap</code> ของ <code>hmi-logistics-scene-basic</code></div>

<div class="hasb"><b>บอร์ดมีปัญหา:</b> ใน <b>BENTO IDE</b> กด <b>▶ Run on Emulator</b> แล้วทำให้เกิดเหตุที่แผง <b>HW</b> ของ Emulator</div>

<div class="shot"><img src="img/steps/s13/s13-crop-app-ack.webp" alt="แอปโหมดทดลอง ปุ่มรับทราบเตือน และข้อความบอร์ดรับแล้ว คำสั่ง #1 ของงาน 3 สั่งจากไกล" style="max-height:120px"></div>
<div class="credit">ภาพจาก แม่แบบ Mobile App โหมดทดลอง ข้อมูลจำลอง</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ยังมีคำอย่าง topic, MQTT หรือ payload ให้ถามตัวเองว่า "ผู้ใช้ของเราพูดคำนี้ไหม" หรือให้เพื่อนต่างสายอ่าน ถ้าเขาไม่เข้าใจ เขียนใหม่</div>

---

## ลงจอของเพื่อนต่างสายบน reTerminal (1/2) เปิดตัวอย่างแล้ว Program to Device

<div class="sg c3" style="--ph:190px">
<ol class="steps" style="counter-reset:st 0">
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Welcome</b></span><img src="img/steps/s13/s13-rt-01.webp" alt="ภาพขั้น 1: BENTO IDE แถบบน ปุ่ม Welcome (เลข 1)"></li>
<li><span>ใน <b>BENTO IDE</b> หน้า Welcome กดการ์ด <b>BENTO RPi (reTerminal)</b></span><img src="img/steps/s13/s13-rt-02.webp" alt="ภาพขั้น 2: หน้า Welcome การ์ด BENTO RPi reTerminal (เลข 2)"></li>
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Examples</b></span><img src="img/steps/s13/s13-rt-03.webp" alt="ภาพขั้น 3: BENTO IDE ปุ่ม Examples (เลข 3)"></li>
<li><span>ใน <b>BENTO IDE</b> กดการ์ด <code>hmi-elder-care-scene-basic</code> (พิมพ์ชื่อในช่องค้นหาได้)</span><img src="img/steps/s13/s13-rt-04.webp" alt="ภาพขั้น 4: การ์ดตัวอย่าง elder care (เลข 4)"></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Open in Python</b> (ถ้าขึ้นกล่อง <b>แทนที่โค้ดในตัวแก้ไข?</b> กดปุ่มม่วง <b>เปิด …</b>)</span><img src="img/steps/s13/s13-rt-05.webp" alt="ภาพขั้น 5: ปุ่ม Open in Python (เลข 5)"></li>
</ol>
</div>

<div class="hasb"><b>บอร์ดมีปัญหา:</b> ทั้งหน้านี้และหน้าถัดไป เลือกบอร์ด <b>BENTO RPi (reTerminal)</b> แล้วกด <b>▶ Run on Emulator</b> ได้เลย</div>

---

## ลงจอของเพื่อนต่างสายบน reTerminal (1/2) เปิดตัวอย่างแล้ว Program to Device (ต่อ ขั้น 6–8)

<div class="sg c3" style="--ph:230px">
<ol class="steps" style="counter-reset:st 5">
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Program to Device</b> กล่อง <b>Program your BENTO RPi</b> ไม่เด้ง ข้ามไปขั้น 14</span><img src="img/steps/s13/s13-rt-06.webp" alt="ภาพขั้น 6: BENTO IDE ปุ่ม Program to Device (เลข 6)"></li>
<li><span>ที่จอ <b>reTerminal</b> หน้าหลัก กด <b>Settings</b> (PIN หมดอายุใน 2 นาที ทำต่อเลย)</span><img src="img/steps/s13/s13-rt-07.webp" alt="ภาพขั้น 7: หน้าหลัก reTerminal ไอคอน Settings (เลข 7)"></li>
<li><span>ที่จอ <b>reTerminal</b> แผงซ้าย กด <b>BENTO IDE</b></span><img src="img/steps/s13/s13-rt-08.webp" alt="ภาพขั้น 8: จอ reTerminal หน้า Settings แถว BENTO IDE (เลข 8)"></li>
</ol>
</div>

<div class="coach" style="font-size:.62em"><b>PIN มี 2 ตัวไม่เหมือนกัน</b> PIN ในกล่องของ IDE หมดอายุใน 2 นาที ส่วน BENTO PIN เป็นของเจ้าของบอร์ด ต้องได้จากโค้ช</div>

---

## ลงจอของเพื่อนต่างสายบน reTerminal (1/2) เปิดตัวอย่างแล้ว Program to Device (ต่อ ขั้น 9–13)

<div class="sg c3" style="--ph:180px">
<ol class="steps" style="counter-reset:st 8">
<li><span>ใน <b>BENTO IDE</b> อ่าน PIN กลางกล่อง <b>Program your BENTO RPi</b></span><img src="img/steps/s13/s13-rt-09.webp" alt="ภาพขั้น 9: การ์ดใน IDE ตำแหน่ง PIN ที่ปิดไว้ (เลข 9)"></li>
<li><span>ที่จอ <b>reTerminal</b> พิมพ์ PIN นั้นในช่อง <b>PIN from BENTO IDE</b> ด้วยแป้นตัวเลขด้านขวา</span><img src="img/steps/s13/s13-rt-10.webp" alt="ภาพขั้น 10: จอ reTerminal ช่องใส่ PIN (เลข 10)"></li>
<li><span>ที่จอ <b>reTerminal</b> กล่อง <b>Enter your BENTO PIN</b> เจ้าของบอร์ดพิมพ์ BENTO PIN ของตัวเอง</span><img src="img/steps/s13/s13-rt-11.webp" alt="ภาพขั้น 11: จอ reTerminal กล่อง Enter your BENTO PIN (เลข 11)"></li>
<li><span>ที่จอ <b>reTerminal</b> กล่องเดิม กด <b>OK</b></span><img src="img/steps/s13/s13-rt-12.webp" alt="ภาพขั้น 12: กล่อง Enter your BENTO PIN ปุ่ม OK (เลข 12)"></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Is this your board?</b> กด <b>Yes</b></span><img src="img/steps/s13/s13-rt-13.webp" alt="ภาพขั้น 13: กล่อง Is this your board ปุ่ม Yes (เลข 13)"></li>
</ol>
</div>

---

## ลงจอของเพื่อนต่างสายบน reTerminal (1/2) เปิดตัวอย่างแล้ว Program to Device (ต่อ ขั้น 14–15)

<div class="sg c2" style="--ph:190px">
<ol class="steps" style="counter-reset:st 13">
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b> (reTerminal ไม่มีกล่อง Replace)</span><img src="img/steps/s13/s13-rt-14.webp" alt="ภาพขั้น 14: กล่อง Upload Successful ปุ่ม OK (เลข 14)"></li>
<li><span>ที่จอ <b>reTerminal</b> ตรวจว่าจอตัวอย่างขึ้น และมีแถว <b>OK WARN ALARM</b></span><img src="img/steps/s13/s13-rt-15.webp" alt="ภาพขั้น 15: จอ reTerminal จริง (เลข 15)"></li>
</ol>
</div>

<div class="goal"><b>ควรเห็น</b> จอ reTerminal ขึ้นจอบ้านพักผู้สูงอายุ ป้ายมุมซ้ายล่างเป็น <b>SIM  Set SCENE_IP first</b> (ยังไม่ได้ใส่ที่อยู่ Scene จอจึงวิ่งด้วยค่าจำลอง)</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ภาพจากบอร์ดจริงที่คอร์สมีตอนนี้คือ <code>hmi-elder-care-scene-basic</code> ตัวเดียว ตัวอย่างอื่นลงแล้วจอไม่ขึ้น ถามโค้ช บอร์ดมีปัญหา: <b>▶ Run on Emulator</b></div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> PIN หมดอายุก่อนพิมพ์เสร็จ ใน <b>BENTO IDE</b> กด <b>Program to Device</b> ใหม่เพื่อขอการ์ดใบใหม่ บอร์ดมีปัญหา: ข้ามหน้านี้ ใน <b>BENTO IDE</b> กด <b>▶ Run on Emulator</b></div>

---

## ลงจอของเพื่อนต่างสายบน reTerminal (2/2) จับคู่ reTerminal กับ BENTO Scene (ถ้ายังไม่เคย)

<p style="font-size:.64em;margin:.1em 0">ใช้เมื่อ Scene ยังไม่เคยจับคู่ reTerminal ของเรา (คนละเรื่องกับ PIN ของ IDE) reTerminal ที่มีโปรแกรมรันอยู่ พิมพ์ <code>mqtt.pair</code> ใน TERMINAL แล้วไม่เกิดอะไร จึงส่งเป็นโปรแกรม 2 บรรทัด</p>

<div class="sg c3" style="--ph:170px">
<ol class="steps" style="counter-reset:st 0">
<li><span>ใน <b>BENTO Scene</b> ใต้แถบบน กดป้าย <b>แชร์แล้ว · เฉพาะที่จับคู่</b></span><img src="img/steps/s13/s13-sp-01.webp" alt="ภาพขั้น 1: Scene ป้ายแชร์แล้ว (เลข 1)"></li>
<li><span>ใน <b>BENTO Scene</b> กล่อง <b>แชร์และจับคู่</b> กด <b>จับคู่บอร์ด</b></span><img src="img/steps/s13/s13-sp-02.webp" alt="ภาพขั้น 2: Scene ปุ่มจับคู่บอร์ด (เลข 2)"></li>
<li><span>ใน <b>BENTO Scene</b> ช่อง <b>ชื่อบอร์ด</b> พิมพ์ชื่อเดียวกับ <code>CLIENT</code> ในโค้ด reTerminal ของเรา <small>(ภาพ: ชื่อตัวอย่าง ret-07)</small></span><img src="img/steps/s13/s13-sp-03.webp" alt="ภาพขั้น 3: Scene ช่องชื่อบอร์ด (เลข 3)"></li>
<li><span>ใน <b>BENTO Scene</b> ช่อง <b>บทบาท</b> เลือก <b>ผู้ควบคุม (สั่งงานได้)</b></span><img src="img/steps/s13/s13-sp-04.webp" alt="ภาพขั้น 4: Scene ช่องบทบาท (เลข 4)"></li>
<li><span>ใน <b>BENTO Scene</b> ติ๊กหัวข้อของบอร์ดเรา (คาบ 11: <code>&lt;PREFIX&gt;gateway/status</code> และหัวข้อคำสั่งของสาย) <small>(ภาพ: หัวข้อของระบบตัวอย่าง)</small></span><img src="img/steps/s13/s13-sp-05.webp" alt="ภาพขั้น 5: Scene ช่องติ๊กหัวข้อ (เลข 5)"></li>
<li><span>ใน <b>BENTO Scene</b> กด <b>สร้างรหัส</b> (รหัสใช้ได้ 10 นาที)</span><img src="img/steps/s13/s13-sp-06.webp" alt="ภาพขั้น 6: Scene ปุ่มสร้างรหัส (เลข 6)"></li>
</ol>
</div>

<div class="dots">

`CLIENT` ในโค้ด reTerminal คือชื่อที่ Scene จะเห็น → ขั้น 3 พิมพ์ให้ตรงกัน

</div>

---

## ลงจอของเพื่อนต่างสายบน reTerminal (2/2) จับคู่ reTerminal กับ BENTO Scene (ถ้ายังไม่เคย) (ต่อ ขั้น 7–12)

<div class="sg c3">
<ol class="steps" style="counter-reset:st 6">
<li><span>ใน <b>BENTO IDE</b> คลิกในช่องโค้ด แล้วกด Cmd+A (Windows: Ctrl+A) ตามด้วย Delete ให้ช่องว่าง</span><img src="img/steps/s13/s13-sp-07.webp" alt="ภาพขั้น 7: BENTO IDE เลือกโค้ดทั้งหมดก่อนลบ (เลข 7)"></li>
<li><span>ใน <b>BENTO IDE</b> พิมพ์ 2 บรรทัด <code>import mqtt</code> และ <code>print(mqtt.pair("รหัส", "IP"))</code> ใช้รหัสกับ IP บนแผ่นรหัสของ Scene</span><img src="img/steps/s13/s13-sp-08.webp" alt="ภาพขั้น 8: ช่องโค้ดว่าง ที่พิมพ์ 2 บรรทัด (เลข 8)"></li>
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Program to Device</b></span><img src="img/steps/s13/s13-sp-09.webp" alt="ภาพขั้น 9: BENTO IDE ปุ่ม Program to Device (เลข 9)"></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b> (reTerminal ไม่มีกล่อง Replace)</span><img src="img/steps/s13/s13-sp-10.webp" alt="ภาพขั้น 10: กล่อง Upload Successful ปุ่ม OK (เลข 10)"></li>
<li><span>ใน <b>BENTO Scene</b> กล่อง <b>บอร์ดขอเข้าร่วม</b> ตรวจชื่อ แล้วกด <b>รับเข้า</b> <small>(ภาพ: บอร์ดอีกตัว)</small></span><img src="img/steps/s13/s13-sp-11.webp" alt="ภาพขั้น 11: Scene ปุ่มรับเข้า (เลข 11)"></li>
<li><span>ใน <b>BENTO Scene</b> แผ่นรหัส กด <b>เสร็จ</b></span><img src="img/steps/s13/s13-sp-12.webp" alt="ภาพขั้น 12: Scene ปุ่มเสร็จ (เลข 12)"></li>
</ol>
</div>

---

## ลงจอของเพื่อนต่างสายบน reTerminal (2/2) จับคู่ reTerminal กับ BENTO Scene (ถ้ายังไม่เคย) (ต่อ ขั้น 13–16)

<div class="sg c2" style="--ph:150px">
<ol class="steps" style="counter-reset:st 12">
<li><span>ใน <b>BENTO IDE</b> คลิกในช่องโค้ด แล้วกด Cmd+A (Windows: Ctrl+A) ตามด้วย Delete ให้ช่องว่าง</span><img src="img/steps/s13/s13-sp-13.webp" alt="ภาพขั้น 13: BENTO IDE เลือกโค้ดทั้งหมดก่อนลบ (เลข 13)"></li>
<li><span>บนโน้ตบุ๊ก ลากไฟล์ reTerminal ของเรา (จอฐาน + <code>s11_reterminal_eva_link.py</code> ที่ Download .py ไว้) มาวางในช่องโค้ดที่ว่าง ตรวจ: บรรทัด 1 ขึ้นต้น <code>BROKER =</code> และมี <code>PREFIX</code> บรรทัดเดียว</span><div class="two"><img src="img/steps/s13/s13-sp-14.webp" alt="ภาพขั้น 14: ช่องโค้ดว่างของ reTerminal ที่วางไฟล์ (เลข 14)"><img src="img/steps/s13/s13-sp-14-b.webp" alt="ภาพขั้น 14: ไฟล์ reTerminal หลังวาง บรรทัด 1 BROKER (เลข 14)"></div></li>
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Program to Device</b></span><img src="img/steps/s13/s13-sp-15.webp" alt="ภาพขั้น 15: BENTO IDE ปุ่ม Program to Device (เลข 15)"></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b></span><img src="img/steps/s13/s13-sp-16.webp" alt="ภาพขั้น 16: กล่อง Upload Successful ปุ่ม OK (เลข 16)"></li>
</ol>
</div>

<div class="goal"><b>ควรเห็น</b> ใน BENTO Scene ใต้ <b>บอร์ด</b> มีชื่อ reTerminal ของเรา และจอ reTerminal ขึ้นป้าย <b>LIVE</b></div>

---

## กิจกรรม 4 ทดสอบจริงกับผู้ใช้ 1 คน

<div class="play">
<div>
<div class="duo">
<figure><img src="img/ex/hmi-elder-care-scene-basic.webp" alt="จอ Emulator ตัวอย่างบ้านพักผู้สูงอายุ"><figcaption>จอของเพื่อนต่างสาย เช่น <code>hmi-elder-care-scene-basic</code>: เราไม่เคยเห็น เหมือนผู้ใช้จริง</figcaption></figure>
<figure><img src="img/course/app-acked.webp" alt="แอปรับทราบแล้ว บอร์ดรับแล้ว"><figcaption>งาน 3: รับทราบจากแอปบนโน้ตบุ๊ก Scene (ภาพโหมดทดลอง ข้อมูลจำลอง)</figcaption></figure>
</div>
<div class="credit">ภาพจาก BENTO Emulator และแม่แบบ Mobile App</div>
</div>
<div>
<div class="think" style="font-size:.72em"><b>ทาย</b> ผู้ทดสอบจะติดที่งานไหนในสามงาน</div>
</div>
</div>

---

## กิจกรรม 4 ทดสอบจริงกับผู้ใช้ 1 คน (ต่อ ขั้น 1–4)

<div class="sg c2" style="--ph:170px">
<ol class="steps" style="counter-reset:st 0">
<li><span>บนโน้ตบุ๊ก ใบงาน dt-5: จับคู่<b>ต่างสาย</b> คนละ 15 นาที (สามคนวนกัน คนละ 10 นาที)</span><img src="img/steps/s13/s13-a4-01.webp" alt="ภาพขั้น 1: ใบงาน dt-5 ช่องผู้ทดสอบ (เลข 1)"></li>
<li><span>ที่จอ <b>reTerminal</b> B ตรวจว่าจอที่จะทดสอบขึ้นแล้ว (ยังไม่ขึ้น ทำหัวข้อ "ลงจอของเพื่อนต่างสายบน reTerminal" ก่อน)</span><img src="img/steps/s13/s13-a4-02.webp" alt="ภาพขั้น 2: จอ reTerminal ที่ผู้ทดสอบเห็น (เลข 2)"></li>
<li><span>ที่จอ <b>Eva Kit</b> B ตรวจว่าโปรแกรม Eva รันอยู่ ป้ายเป็น <b>LIVE</b> หรือ <b>SIM</b> <small>(ภาพ: จอจาก Emulator)</small></span><img src="img/steps/s13/s13-a4-03.webp" alt="ภาพขั้น 3: จอ Eva ป้ายสถานะ (เลข 3)"></li>
<li><span>ใน <b>BENTO Scene</b> B ตรวจป้ายใต้แถบบนเขียน <b>แชร์แล้ว</b> และระบบที่เปิดอยู่เป็นของสาย</span><img src="img/steps/s13/s13-a4-04.webp" alt="ภาพขั้น 4: Scene ป้ายแชร์แล้ว (เลข 4)"></li>
</ol>
</div>

---

## กิจกรรม 4 ทดสอบจริงกับผู้ใช้ 1 คน (ต่อ ขั้น 5–7)

<div class="sg c3" style="--ph:250px">
<ol class="steps" style="counter-reset:st 4">
<li><span>ในแอป (โหมด scene) B ดูว่าหน้าแอปค้างอยู่ แล้วให้ A นั่งหน้าจอ</span><img src="img/steps/s13/s13-a4-05.webp" alt="ภาพขั้น 5: หน้าแอปโหมด scene (เลข 5)"></li>
<li><span>บนโน้ตบุ๊ก B พูดเปิดตามสคริปต์ ยื่นงาน 1, 2, 3 ทีละงาน ไม่ชี้ ไม่ใบ้ ไม่แก้ตัว</span><img src="img/steps/s13/s13-a4-06.webp" alt="ภาพขั้น 6: สคริปต์ทดสอบ ตารางงาน 3 งาน (เลข 6)"></li>
<li><span>บนโน้ตบุ๊ก B จดลง <code>dt-5-test_th.md</code>: สำเร็จไหม เวลา ลังเลตรงไหน <b>คำพูดคำต่อคำ</b> ครบเวลาแล้วสลับบทบาท</span><img src="img/steps/s13/s13-a4-07.webp" alt="ภาพขั้น 7: ใบงาน dt-5 ตารางจดผล (เลข 7)"></li>
</ol>
</div>

---

## กิจกรรม 4 ทดสอบจริงกับผู้ใช้ 1 คน (ต่อ ผ่านเมื่อ)

<div class="goal"><b>ผ่านเมื่อ</b> ใบงาน DT ขั้น 5 มีผลครบ 3 งาน และคำพูดของผู้ทดสอบอย่างน้อย 2 ประโยค</div>

<div class="hasb"><b>บอร์ดมีปัญหา:</b> ใน <b>BENTO IDE</b> เปิดจอของสาย แล้วกด <b>▶ Run on Emulator</b> แทน</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ผู้ทดสอบติดเกิน 2 นาที พูดว่า "ไม่เป็นไร ไปงานต่อไป" แล้วจดว่างานไหนติด ไม่จดชื่อ ใช้บทบาทแทน ขออนุญาตก่อนอัด มีคนหน้างานจริง ทดสอบกับเขาแทน (โทรวิดีโอได้)</div>

<div class="shot"><img src="img/steps/s13/s13-crop-elder-alarm-panel.webp" alt="จอบ้านพักผู้สูงอายุฝั่งขวา จำนวนเรียกที่ยังเปิดและปุ่มรับทราบเตือน ที่ผู้ทดสอบต้องหาให้เจอ" style="max-height:170px"></div>
<div class="credit">ภาพจาก BENTO Emulator hmi-elder-care-scene-basic ส่วนที่ผู้ทดสอบมักลังเล</div>

---

## งานรวม: แก้ 1 จุด แล้วทดสอบซ้ำ

<!-- nopic-ok: ตารางตัวอย่างการจด ภาพจออยู่หน้าขั้นที่ลงมือแก้ -->

<div class="flow"><b>เห็นอะไร<br>ข้อเท็จจริง</b><i>→</i><b>แปลว่าอะไร<br>ตีความ</b><i>→</i><b>จะแก้อะไร<br>1 จุด</b><i>→</i><b>ทดสอบซ้ำ<br>จับเวลา</b></div>

<table style="font-size:.72em;width:100%;margin-top:.3em">
<thead><tr><th>เห็นอะไร</th><th>แปลว่าอะไร</th><th>จะแก้อะไร</th></tr></thead>
<tbody>
<tr><td>มองหาเกณฑ์เตือนนาน ถามว่า "เตือนที่กี่องศา"</td><td>ป้าย <b>เตือนเกิน -18</b> ตัวเล็กสีจาง</td><td>บรรทัด 182 <code>20, T3</code> เป็น <code>24, T1</code></td></tr>
<tr><td>แตะป้ายสถานะ 3 ครั้ง</td><td>ป้ายดูเหมือนปุ่ม</td><td>ป้ายเป็นแถบสีเรียบ ปุ่มจริงมีขอบ</td></tr>
<tr><td>"สีเหลืองนี่เสียหรือยัง"</td><td>สีไม่บอกความหมาย</td><td>เพิ่มคำ "เฝ้าระวัง" ข้างสี</td></tr>
</tbody></table>

<div class="credit">ตารางตัวอย่าง แถวแรกทำตามได้จริงในขั้น 8</div>

---

## งานรวม: แก้ 1 จุด แล้วทดสอบซ้ำ (ต่อ ขั้น 1–6)

<div class="sg c3" style="--ph:160px">
<ol class="steps" style="counter-reset:st 0">
<li><span>บนโน้ตบุ๊ก เขียนตาราง เห็นอะไร แปลว่าอะไร จะแก้อะไร ลง <code>project/USER_TEST_SCRIPT_th.md</code> ข้อ 6 เลือกแถวที่ติดนานที่สุด</span><img src="img/steps/s13/s13-fx-01.webp" alt="ภาพขั้น 1: สคริปต์ทดสอบ ข้อ 6 ตารางแก้ (เลข 1)"></li>
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Welcome</b></span><img src="img/steps/s13/s13-fx-02.webp" alt="ภาพขั้น 2: BENTO IDE แถบบน ปุ่ม Welcome (เลข 2)"></li>
<li><span>ใน <b>BENTO IDE</b> หน้า Welcome กดการ์ดบอร์ดที่จอเราใช้ (<b>PSoC Edge Eval Kit</b> หรือ <b>BENTO RPi (reTerminal)</b>)</span><div class="two"><img src="img/steps/s13/s13-fx-03.webp" alt="ภาพขั้น 3: หน้า Welcome การ์ด PSoC Edge Eval Kit (เลข 3)"><img src="img/steps/s13/s13-fx-03-b.webp" alt="ภาพขั้น 3: หน้า Welcome การ์ด BENTO RPi reTerminal (เลข 3)"></div></li>
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Examples</b></span><img src="img/steps/s13/s13-fx-04.webp" alt="ภาพขั้น 4: BENTO IDE ปุ่ม Examples (เลข 4)"></li>
<li><span>ใน <b>BENTO IDE</b> พิมพ์ <code>hmi-logistics-scene-basic</code> ในช่องค้นหา</span><img src="img/steps/s13/s13-fx-05.webp" alt="ภาพขั้น 5: ช่องค้นหาตัวอย่าง (เลข 5)"></li>
<li><span>ใน <b>BENTO IDE</b> กดการ์ดตัวอย่างนั้น</span><img src="img/steps/s13/s13-fx-06.webp" alt="ภาพขั้น 6: การ์ดตัวอย่าง logistics (เลข 6)"></li>
</ol>
</div>

<div class="tip" style="font-size:.66em">ใช้จอของเราเอง: ลากไฟล์จอของเรามาวางในช่องโค้ดแทนขั้น 4–7 แก้จุดของเรา แล้วทำต่อตั้งแต่ขั้น 9</div>

---

## งานรวม: แก้ 1 จุด แล้วทดสอบซ้ำ (ต่อ ขั้น 7–8)

<div class="sg c2" style="--ph:250px">
<ol class="steps" style="counter-reset:st 6">
<li><span>ใน <b>BENTO IDE</b> กด <b>Open in Python</b> (ถ้าขึ้นกล่อง <b>แทนที่โค้ดในตัวแก้ไข?</b> กดปุ่มม่วง <b>เปิด …</b>)</span><img src="img/steps/s13/s13-fx-07.webp" alt="ภาพขั้น 7: ปุ่ม Open in Python (เลข 7)"></li>
<li><span>ใน <b>BENTO IDE</b> บรรทัด 182 <code>label("เตือนเกิน -18", ...)</code> แก้ <code>20, T3</code> เป็น <code>24, T1</code></span><img src="img/steps/s13/s13-fx-08.webp" alt="ภาพขั้น 8: โค้ดบรรทัด 182 (เลข 8)"></li>
</ol>
</div>

---

## งานรวม: แก้ 1 จุด แล้วทดสอบซ้ำ (ต่อ ขั้น 9–13)

<div class="sg c3" style="--ph:180px">
<ol class="steps" style="counter-reset:st 8">
<li><span>ใน <b>BENTO Scene</b> แผงซ้าย <b>ต่อบอร์ด</b> กด <b>▸ วิธีต่อบอร์ดใหม่</b> (เฉพาะตอนพับอยู่)</span><img src="img/steps/s13/s13-fx-09.webp" alt="ภาพขั้น 9: Scene แผงต่อบอร์ด หัวข้อวิธีต่อบอร์ดใหม่ (เลข 9)"></li>
<li><span>ใน <b>BENTO Scene</b> เลื่อนแผงซ้ายลง กดไอคอน <b>คัดลอก</b> มุมขวาบนของกล่อง 5 บรรทัด</span><img src="img/steps/s13/s13-fx-10.webp" alt="ภาพขั้น 10: Scene ไอคอนคัดลอกของกล่อง 5 บรรทัด (เลข 10)"></li>
<li><span>สลับไปหน้าต่าง <b>BENTO IDE</b></span><img src="img/steps/s13/s13-fx-11.webp" alt="ภาพขั้น 11: หน้าต่าง BENTO IDE ก่อนวาง (เลข 11)"></li>
<li><span>ใน <b>BENTO IDE</b> ช่องโค้ด ลากเลือกบรรทัด 1–6 (<code>SCENE_IP = ""</code> ถึง <code>PREFIX = "…"</code>)</span><img src="img/steps/s13/s13-fx-12.webp" alt="ภาพขั้น 12: BENTO IDE เลือกบรรทัด 1 ถึง 6 (เลข 12)"></li>
<li><span>ใน <b>BENTO IDE</b> กด Cmd+V (Windows: Ctrl+V) วาง 5 บรรทัดจากแผง <b>ต่อบอร์ด</b> (ขั้น 10) ทับบรรทัด 1–6 ตรวจ: บรรทัด 1 ขึ้นต้น <code>BROKER =</code> และมี <code>PREFIX</code> บรรทัดเดียว <small>(ภาพเป็นระบบตัวอย่างจึงเห็น tiny/ ของเราเป็นคำนำหน้าของสาย)</small></span><img src="img/steps/s13/s13-fx-13.webp" alt="ภาพขั้น 13: BENTO IDE หลังวาง 5 บรรทัด (เลข 13)"></li>
</ol>
</div>

---

## งานรวม: แก้ 1 จุด แล้วทดสอบซ้ำ (ต่อ ขั้น 14–16)

<div class="sg c3" style="--ph:240px">
<ol class="steps" style="counter-reset:st 13">
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Program to Device</b></span><img src="img/steps/s13/s13-fx-14.webp" alt="ภาพขั้น 14: BENTO IDE ปุ่ม Program to Device (เลข 14)"></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Replace … on the board?</b> กด <b>Replace</b> (ไม่ขึ้นกล่อง ข้ามได้)</span><img src="img/steps/s13/s13-fx-15.webp" alt="ภาพขั้น 15: กล่อง Replace on the board ปุ่ม Replace (เลข 15)"></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b></span><img src="img/steps/s13/s13-fx-16.webp" alt="ภาพขั้น 16: กล่อง Upload Successful ปุ่ม OK (เลข 16)"></li>
</ol>
</div>

---

## งานรวม: แก้ 1 จุด แล้วทดสอบซ้ำ (ต่อ ขั้น 17–19)

<div class="sg c3" style="--ph:170px">
<ol class="steps" style="counter-reset:st 16">
<li><span>ที่จอ<b>บอร์ด</b> ดูจุดที่แก้ (ป้ายเตือนเกิน -18 ใหญ่และสว่างขึ้น) <small>(ภาพ: จาก Emulator)</small></span><img src="img/steps/s13/s13-fx-17.webp" alt="ภาพขั้น 17: จอ Emulator ป้ายเตือนเกินหลังแก้ (เลข 17)"></li>
<li><span>ใน <b>BENTO Scene</b> แผง <b>ข้อความ MQTT</b> ดูว่าค่าของเรายังขึ้น <small>(ภาพมีแต่แถวของ Scene ของเราต้องมีแถวที่ ที่มา เป็น บอร์ด)</small></span><img src="img/steps/s13/s13-fx-18.webp" alt="ภาพขั้น 18: Scene แถวข้อความใต้ตัวกรองหัวข้อ (เลข 18)"></li>
<li><span>บนโน้ตบุ๊ก ให้ผู้ทดสอบทำงานเดิมอีกรอบ จับเวลา จดใบงาน dt-5 ข้อ 2 ช่อง <b>ใช้เวลา</b> เป็น "รอบ 1 / รอบ 2"</span><img src="img/steps/s13/s13-fx-19.webp" alt="ภาพขั้น 19: ใบงาน dt-5 ช่องใช้เวลา (เลข 19)"></li>
</ol>
</div>

<div class="boss" style="color:#37474f"><b>ผ่านเมื่อ</b> งานที่เคยไม่สำเร็จหรือช้า สำเร็จหรือเร็วขึ้นในรอบที่ 2 และชี้บรรทัดที่แก้ให้โค้ชดูได้ (นับเป็นของที่ฉันทำเอง 1 อย่าง)</div>

<div class="hasb"><b>บอร์ดมีปัญหา:</b> ขั้น 14–16 ใน <b>BENTO IDE</b> กด <b>▶ Run on Emulator</b> แทน</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ไม่รู้จะแก้อะไร เลือกจุดที่ผู้ทดสอบลังเลนานที่สุด แล้วแก้ขนาด สี หรือคำของป้ายตรงนั้น 1 บรรทัดแบบแถวแรกของตาราง รอบ 2 ยังช้าเท่าเดิม แปลว่าแก้ผิดจุด กลับไปดูคำพูดคำต่อคำในใบงาน แก้แอปแล้วไม่เห็นผล ให้โหลดหน้าแอปใหม่</div>

---

## จอแย่ vs จอดี: หาเกณฑ์เตือนไม่เจอ กับจอที่แก้ 1 จุดแล้วจับเวลาซ้ำ

<div class="duo">
<figure><img src="img/steps/s13/s13-pvg-poor.webp" alt="จอ hmi-logistics-scene-basic บน Emulator ตามตัวอย่าง กรอบ A ครอบทั้งจอ ป้ายเตือนเกิน -18 ตัวเล็กสีจาง" style="max-height:210px"><figcaption><b>ก่อน</b> <code>hmi-logistics-scene-basic</code> ตามตัวอย่าง กรอบ A คือทั้งจอ จุดที่อ่านยาก: ป้าย <b>เตือนเกิน -18</b> ตัวเล็กสีจาง สมมติว่าผู้ทดสอบหาไม่เจอ</figcaption></figure>
<figure><img src="img/steps/s13/s13-pvg-good.webp" alt="จอเดียวกันหลังแก้บรรทัด 182 กรอบ A ครอบทั้งจอ ป้ายเตือนเกิน -18 ใหญ่และสว่างขึ้น" style="max-height:210px"><figcaption><b>หลัง</b> แก้ 1 จุด บรรทัด 182 <code>20, T3</code> เป็น <code>24, T1</code> แล้ว <b>Program to Device</b> ทำเองได้ จากนั้นให้ผู้ทดสอบทำงานเดิมแล้วจับเวลาซ้ำ</figcaption></figure>
</div>

<div style="font-size:.72em;line-height:1.35;margin:.3em 0">
<p><b>ภาพคู่นี้คอร์สทำขึ้นเป็นตัวอย่าง</b> ไม่ใช่ผลทดสอบจริง เวลารอบ 1 กับรอบ 2 ต้องมาจากการจับเวลาของเราเอง ไม่ใช่ความรู้สึกว่า "ดูดีขึ้น"</p>
<p><b>สีเทา = ปกติ</b> ถ้าจุดที่แก้เป็นเรื่องสี ให้ค่าปกติเป็นสีเทา ใช้สีเฉพาะตอนผิดปกติ และมีคำกำกับข้างสีเสมอ</p>
</div>

<div class="think"><b>อันไหนที่โรงงาน/SME ยอมจ่าย เพราะอะไร</b><br>ลองคิดต่อ (ข้อสันนิษฐาน ไม่ใช่ข้อเท็จจริง): เวลาทำงานที่สั้นลงต่อกะ ซึ่งเป็นตัวเลขที่เอาไปเสนอขายได้. เห็นด้วยไหม เพราะอะไร</div>

<div class="credit">ภาพจาก BENTO Emulator</div>

---

## มูลค่าของจอ: ใครมองจอนี้ และจอที่ดีช่วยประหยัดอะไร

<div class="think"><b>มูลค่าของจอ</b> คนที่มองจอไม่ใช่เรา แต่เป็นหัวหน้ากะห้องเย็นของ SME โลจิสติกส์ ที่ต้องตัดสินใจจากป้ายเตือนทันที จอที่หาเกณฑ์เตือนไม่เจอทำให้ต้องถามคนอื่นหรือเดา จอที่แก้แล้วช่วยประหยัดเวลาหาเกณฑ์ ลดการตัดสินใจผิด และลดการหยุดงานที่ไม่จำเป็น</div>

| จอตัวอย่าง | คนที่มอง | จอที่ดีช่วยประหยัดอะไร |
|---|---|---|
| ห้องเย็น | หัวหน้ากะคลังสินค้าห้องเย็น | เวลาหาเกณฑ์เตือน และการรับมือที่ช้าเมื่อมีคนติดในห้อง |
| ร้านกาแฟ | ผู้จัดการร้านกาแฟ | เห็นประตูตู้แช่นมเปิดค้างเร็วขึ้น นมไม่เสีย |
| โรงงาน | ช่างซ่อมบำรุงโรงงานชิ้นส่วน | ไม่ตีความแรงดันลมต่ำผิดจนหยุดสายผลิตโดยไม่จำเป็น |

<div class="shot"><img src="img/steps/s13/s13-crop-value-three-screens.webp" alt="จอตัวอย่างสามจอ ห้องเย็น ร้านกาแฟ โรงงาน ตามแถวของตาราง" style="max-height:110px"></div>
<div class="credit">ภาพจาก BENTO Emulator ซ้ายไปขวา hmi-logistics-scene-basic, hmi-pos-scene-basic (ร้านกาแฟ มีตู้แช่นม) และ hmi-industry-scene-basic</div>

<div class="tip" style="font-size:.7em">ตัวเลขเงินหรือนาทีที่ประหยัดได้ ถ้าจะเขียนในรายงาน ให้ระบุว่า "สมมติ" และใช้เวลารอบ 1 กับรอบ 2 ที่จับเองในงานรวมเป็นฐาน ไม่ยืมตัวเลขของคนอื่น</div>

---

## LVGL ขั้น 10: บันทึกเหตุการณ์บนจอ และกันแตะพลาดตอนมือเปียก

<div class="cols">
<div class="c55">
<div class="fig">
<svg viewBox="0 0 620 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" role="img" aria-label="ซ้าย บันทึกเหตุการณ์ 5 บรรทัดล่าสุด เวลาตัวเล็กสีจาง คำบอกระดับมีเส้นใต้ ขวา น้ำบนแผ่นสัมผัสถูกอ่านเป็นนิ้วแตะค้าง ตัวนับรอบเต็ม จอขึ้นแตะค้างผิดปกติ เช็ดแผ่นสัมผัส">
<text x="155" y="20" font-size="15" font-weight="700" fill="#37474f" text-anchor="middle">บันทึกเหตุการณ์ 5 บรรทัดล่าสุด</text>
<rect x="10" y="32" width="290" height="180" rx="10" fill="#171b22"/>
<g font-size="13">
<text x="22" y="62" fill="#9aa3af">9 s</text><text x="60" y="62" fill="#9aa3af">ปกติ</text><text x="140" y="62" fill="#e8eaed">ต่อ broker ได้</text>
<text x="22" y="96" fill="#9aa3af">15 s</text><text x="60" y="96" fill="#f5a623">เฝ้าระวัง</text><text x="140" y="96" fill="#e8eaed">อุณหภูมิ 62 องศา</text>
<text x="22" y="130" fill="#9aa3af">21 s</text><text x="60" y="130" fill="#e5484d">ผิดปกติ</text><text x="140" y="130" fill="#e8eaed">อุณหภูมิ 81 องศา</text>
<text x="22" y="164" fill="#9aa3af">27 s</text><text x="60" y="164" fill="#f5a623">เฝ้าระวัง</text><text x="140" y="164" fill="#e8eaed">อุณหภูมิ 64 องศา</text>
</g>
<g stroke-width="2"><path d="M60 100 H118" stroke="#f5a623"/><path d="M60 134 H110" stroke="#e5484d"/><path d="M60 168 H118" stroke="#f5a623"/></g>
<g opacity="0"><animate attributeName="opacity" values="0;0;1;1" keyTimes="0;0.3;0.35;1" dur="5s" repeatCount="indefinite"/><text x="22" y="198" font-size="13" fill="#9aa3af">33 s</text><text x="60" y="198" font-size="13" fill="#9aa3af">ปกติ</text><text x="140" y="198" font-size="13" fill="#e8eaed">กลับเข้าพิสัย</text></g>
<text x="155" y="238" font-size="13" fill="#546e7a" text-anchor="middle">เวลาตัวเล็กสีจาง คำบอกระดับมีเส้นใต้</text>
<text x="155" y="258" font-size="13" fill="#546e7a" text-anchor="middle">ผู้ทดสอบย้อนดูได้ว่าอะไรเกิดก่อนหลัง</text>
<text x="470" y="20" font-size="15" font-weight="700" fill="#37474f" text-anchor="middle">มือเปียกบนแผ่นสัมผัส</text>
<rect x="335" y="40" width="100" height="62" rx="10" fill="#cfd8dc" stroke="#78909c" stroke-width="2"/><text x="385" y="95" font-size="12" fill="#37474f" text-anchor="middle">CAP1</text>
<path d="M385 50 C375 64 372 72 385 78 C398 72 395 64 385 50 Z" fill="#4fc3f7"/>
<path d="M440 71 H470" stroke="#90a4ae" stroke-width="3"/><path d="M468 64 l10 7 l-10 7z" fill="#90a4ae"/>
<rect x="482" y="40" width="128" height="62" rx="10" fill="#fff" stroke="#90a4ae" stroke-width="2"/><text x="546" y="66" font-size="13" fill="#37474f" text-anchor="middle">เครื่องอ่านว่า</text><text x="546" y="88" font-size="13" font-weight="700" fill="#37474f" text-anchor="middle">นิ้วแตะค้าง</text>
<text x="335" y="132" font-size="13" fill="#37474f">แตะค้างมาแล้วกี่รอบ</text>
<rect x="335" y="142" width="275" height="24" rx="6" fill="#eceff1"/><rect x="335" y="142" width="275" height="24" rx="6" fill="#90a4ae"/><text x="604" y="184" font-size="13" fill="#37474f" text-anchor="end">40 / 40</text>
<g><animate attributeName="opacity" values="1;.35;1" dur="1.6s" repeatCount="indefinite"/><rect x="335" y="196" width="275" height="56" rx="10" fill="#ffebee" stroke="#e5484d" stroke-width="3"/><text x="472" y="220" font-size="14" font-weight="700" fill="#c62828" text-anchor="middle">แตะค้างผิดปกติ</text><text x="472" y="242" font-size="14" font-weight="700" fill="#c62828" text-anchor="middle">เช็ดแผ่นสัมผัส</text></g>
<text x="472" y="274" font-size="13" fill="#546e7a" text-anchor="middle">ไฟ LED ติดด้วย บอกด้วยคำ ไม่ใช่สีอย่างเดียว</text>
<text x="310" y="318" font-size="12" fill="#78909c" text-anchor="middle">ภาพวาดแนวคิด ค่าจริงดูในหัวไฟล์ตัวอย่าง</text>
</svg>
</div>
</div>
<div>
<div class="shot"><img src="img/ex/aiot-s12-07-spangroup-event-log.webp" alt="จอบันทึกเหตุการณ์บนจอ บรรทัดแรก 3 s ปกติ เริ่มทำงาน รอบส่ง 5 วินาที" style="max-height:165px"></div>
<div class="credit">ภาพจาก BENTO Emulator <a href="https://ide.bentoedge.com/?example=aiot-s12-07-spangroup-event-log" target="_blank">aiot-s12-07-spangroup-event-log</a> ตอนบรรทัดแรกขึ้น</div>
</div>
</div>

---

## LVGL ขั้น 10: บันทึกเหตุการณ์บนจอ และกันแตะพลาดตอนมือเปียก (ต่อ ขั้น 1–6)

<div class="boardcheck" style="background:#fff3e0;border-left:6px solid #ef6c00;border-radius:8px;padding:.2em .6em;margin:.15em 0;font-size:.58em;line-height:1.35"><b>เช็คก่อนต่อบอร์ด:</b> ที่จอบอร์ด หน้า Home › การ์ด <b>BENTO Playground</b> ถ้ายังมีโปรแกรมเก่ารันอยู่ ให้ลบก่อน<br>· กดปุ่มถังขยะที่แถวบนของหน้า (ถ้าขึ้น <b>Tap again</b> ให้กดซ้ำ)<br>· ถ้าโปรแกรมเต็มจอ ให้แตะมุมซ้ายบนของจอ › <b>Delete</b> › <b>Tap again</b><br>บอร์ดจะเริ่มใหม่เอง ถ้าข้ามขั้นนี้ TERMINAL จะขึ้น <code>[MQTT] Connecting to …</code> เองทั้งที่ยังไม่ได้รันอะไร</div>

<div class="sg c3">
<ol class="steps" style="counter-reset:st 0">
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Welcome</b> ดูว่าเลือก <b>PSoC Edge Eval Kit</b></span><img src="img/steps/s13/s13-lv-01.webp" alt="ภาพขั้น 1: ปุ่ม Welcome (เลข 1)"></li>
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Examples</b></span><img src="img/steps/s13/s13-lv-02.webp" alt="ภาพขั้น 2: BENTO IDE ปุ่ม Examples (เลข 2)"></li>
<li><span>ใน <b>BENTO IDE</b> พิมพ์ <a href="https://ide.bentoedge.com/?example=aiot-s12-07-spangroup-event-log" target="_blank"><code>aiot-s12-07-spangroup-event-log</code></a> ในช่องค้นหา</span><img src="img/steps/s13/s13-lv-03.webp" alt="ภาพขั้น 3: ช่องค้นหาตัวอย่าง event log (เลข 3)"></li>
<li><span>ใน <b>BENTO IDE</b> กดการ์ดตัวอย่างนั้น</span><img src="img/steps/s13/s13-lv-04.webp" alt="ภาพขั้น 4: การ์ดตัวอย่าง event log (เลข 4)"></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Open in Python</b> (ถ้าขึ้นกล่อง <b>แทนที่โค้ดในตัวแก้ไข?</b> กดปุ่มม่วง <b>เปิด …</b>)</span><img src="img/steps/s13/s13-lv-05.webp" alt="ภาพขั้น 5: ปุ่ม Open in Python (เลข 5)"></li>
<li><span>ใน <b>BENTO IDE</b> มุมขวาบน กด <b>Connect</b> (ต่อค้างอยู่แล้ว ข้าม 3 ขั้นนี้ได้)</span><img src="img/steps/s13/s13-lv-06.webp" alt="ภาพขั้น 6: BENTO IDE ปุ่ม Connect (เลข 6)"></li>
</ol>
</div>

---

## LVGL ขั้น 10: บันทึกเหตุการณ์บนจอ และกันแตะพลาดตอนมือเปียก (ต่อ ขั้น 7–12)

<div class="sg c3">
<ol class="steps" style="counter-reset:st 6">
<li><span>ใน <b>Chrome</b> กล่องที่เด้งขึ้น เลือก <b>KitProg3 CMSIS-DAP</b></span><img src="img/steps/s13/s13-lv-07.webp" alt="ภาพขั้น 7: กล่องเลือกพอร์ตของ Chrome แถว KitProg3 CMSIS-DAP (เลข 7)"></li>
<li><span>ใน <b>Chrome</b> กล่องเดิม กด <b>Connect</b></span><img src="img/steps/s13/s13-lv-08.webp" alt="ภาพขั้น 8: กล่องเลือกพอร์ต ปุ่ม Connect (เลข 8)"></li>
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Program to Device</b></span><img src="img/steps/s13/s13-lv-09.webp" alt="ภาพขั้น 9: BENTO IDE ปุ่ม Program to Device (เลข 9)"></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Replace … on the board?</b> กด <b>Replace</b> (ไม่ขึ้นกล่อง ข้ามได้)</span><img src="img/steps/s13/s13-lv-10.webp" alt="ภาพขั้น 10: กล่อง Replace on the board ปุ่ม Replace (เลข 10)"></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b></span><img src="img/steps/s13/s13-lv-11.webp" alt="ภาพขั้น 11: กล่อง Upload Successful ปุ่ม OK (เลข 11)"></li>
<li><span>ที่จอ <b>Eva Kit</b> <b>ทาย</b> หรี่ตาดู บรรทัดไหนยังโดด แล้วรอราว 1 นาทีให้บรรทัดเพิ่ม <small>(ภาพ: จาก Emulator)</small></span><img src="img/steps/s13/s13-lv-12.webp" alt="ภาพขั้น 12: จอบันทึกเหตุการณ์ใน Emulator (เลข 12)"></li>
</ol>
</div>

<div class="hasb"><b>บอร์ดมีปัญหา:</b> แทนขั้น 6–11 ใน <b>BENTO IDE</b> กด <b>▶ Run on Emulator</b></div>

---

## LVGL ขั้น 10: บันทึกเหตุการณ์บนจอ และกันแตะพลาดตอนมือเปียก (ต่อ ขั้น 13–18)

<div class="sg c3" style="--ph:170px">
<ol class="steps" style="counter-reset:st 12">
<li><span>ใน <b>BENTO IDE</b> <b>อ่าน</b> <code>log.pen(...)</code> มีผลกับท่อนที่เติมหลังจากนั้น ไม่ใช่ท่อนเดิม</span><img src="img/steps/s13/s13-lv-13.webp" alt="ภาพขั้น 13: โค้ดบรรทัด log.pen (เลข 13)"></li>
<li><span>ใน <b>BENTO IDE</b> <b>แก้ 1 จุด</b> บรรทัด 94 <code>add_span</code> ท่อนที่สอง เอา <code>decor</code> ออก</span><img src="img/steps/s13/s13-lv-14.webp" alt="ภาพขั้น 14: โค้ดบรรทัด add_span ที่มี decor (เลข 14)"></li>
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Program to Device</b></span><img src="img/steps/s13/s13-lv-15.webp" alt="ภาพขั้น 15: BENTO IDE ปุ่ม Program to Device (เลข 15)"></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Replace … on the board?</b> กด <b>Replace</b> (ไม่ขึ้นกล่อง ข้ามได้)</span><img src="img/steps/s13/s13-lv-16.webp" alt="ภาพขั้น 16: กล่อง Replace on the board ปุ่ม Replace (เลข 16)"></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b></span><img src="img/steps/s13/s13-lv-17.webp" alt="ภาพขั้น 17: กล่อง Upload Successful ปุ่ม OK (เลข 17)"></li>
<li><span>ที่จอ <b>Eva Kit</b> ดูว่าเหลือแค่สีบอกระดับ <small>(ภาพ: จาก Emulator)</small></span><img src="img/steps/s13/s13-lv-18.webp" alt="ภาพขั้น 18: จอบันทึกเหตุการณ์ใน Emulator (เลข 18)"></li>
</ol>
</div>

<div class="goal"><b>ควรเห็น (หลังขั้น 11)</b> ที่จอ Eva Kit บันทึกเหตุการณ์บรรทัดแรก</div>

---

## LVGL ขั้น 10: บันทึกเหตุการณ์บนจอ และกันแตะพลาดตอนมือเปียก (ต่อ อ่านจอ)

<div class="shot"><img src="img/steps/s13/s13-crop-eventlog-markers.webp" alt="แถวบันทึกเหตุการณ์ 3 s ปกติ เริ่มทำงาน A เวลาสีจาง B คำระดับสีเขียว C เนื้อความสีปกติ" style="max-height:115px"></div>
<div class="credit">ภาพจาก BENTO Emulator aiot-s12-07-spangroup-event-log ซูมแถวแรก</div>

<div class="dots">

**A** `log.pen(COL_DIM)` → เวลา "3 s" ตัวเล็กสีจาง
**B** `log.pen(color)` → คำระดับ "ปกติ" สีเขียว ส่วน `decor` ใน `log.add_span(level, 24, decor)` ทำเส้นใต้ ขึ้นเฉพาะแถวเฝ้าระวังกับผิดปกติ
**C** `log.pen(COL_TEXT)` → เนื้อความกลับเป็นสีปกติ

</div>

<div class="no" style="font-size:.64em">สองตัวอย่างนี้ใช้คำสั่ง <code>ui</code> ที่เรามี (SpanGroup ป้าย แถบ และเสียง) ส่วน style, flex/grid, <code>lv_timer</code> และการเลือกฟอนต์ของ LVGL ตัวเต็ม <code>ui</code> ไม่มี ดูเป็นแนวคิดจากแผนภาพ ฝั่งมือเปียกลองเองได้ในหน้า "ความสามารถเพิ่มเติม (ไม่บังคับ) และลองต่อเอง"</div>

---

## ความสามารถเพิ่มเติม (ไม่บังคับ) และลองต่อเอง

<!-- emu-ok: ภารกิจของสายตัดสินจาก Emulator ที่ต่อ Scene (Scene mode-1 teaching) -->

<div class="cols">
<div>
<div class="quest"><b class="lv">เพิ่มเติม 1</b> <b>ใส่ยืนยัน N รอบใน <code>on_&lt;id&gt;()</code></b> แล้วดูว่าภารกิจของสายยังทันเวลา ① จดเวลาจากข้อ <b>ภายใน … วินาที</b> ② นับรอบที่เงื่อนไขจริงติดกัน คืน <code>True</code> เมื่อครบ N ③ ใน <b>BENTO IDE</b> กด <b>▶ Run on Emulator</b> (ต่อ Scene แบบกิจกรรม 1 (3/3) ขั้น 5–12) แล้วใน <b>BENTO Scene</b> แท็บ <b>ภารกิจ</b> กด <b>เริ่ม</b> ④ เพิ่ม N หาค่ามากสุดที่ยังผ่าน<br><b>ผ่านเมื่อ:</b> บอกได้ว่า N เท่าไรเริ่มไม่ทัน เพราะอะไร ผลของสายเรา โค้ชเฉลยบนจอ</div>
<div class="credit">ภาพตัวอย่างจากสายเครื่องจักร บน BENTO Scene 0.7.4 ไม่ใช่ผลจากบอร์ดจริง A คือ N = 2, B คือการ์ดภารกิจ กด <b>เริ่ม</b> แล้วไม่นับ: สลับสวิตช์ <b>Cycle req</b> ในแผงรีจิสเตอร์ PLC ใหม่หนึ่งครั้ง ตารางกลุ่มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/MY_SCENE_th.md" target="_blank">สนามของฉัน</a></div>
</div>
<div class="c55">
<div class="shot"><img src="img/steps/s13/s13-crop-confirm-code.webp" alt="A on_curtain_stop ที่แก้ให้นับ lc_n แล้วคืน True เมื่อเห็นม่านถูกบัง 2 รอบติด B การ์ดภารกิจม่านแสงถูกบัง light_curtain_trip ข้อ ภายใน 3 วินาที" style="max-height:430px"></div>
</div>
</div>

---

## ความสามารถเพิ่มเติม (ไม่บังคับ) และลองต่อเอง (ต่อ)

<div class="cols">
<div>
<div class="quest"><b class="lv">เพิ่มเติม 2</b> <b>ผสมจริง + จำลอง ขั้น C</b> (ต้องมี Eva Kit) ส่ง <code>{"soil": ค่า}</code> ไปหัวข้อ <code>farm/field/soil1</code> แล้วใน <b>BENTO Scene</b> กด <b>ใช้ค่าจากบอร์ด</b> ที่แถว <b>ความชื้นดิน</b> ควรเห็นตัวนับ <b>รับจากบอร์ดแล้ว 1</b> และเกจขึ้น <b>จริง</b> ขั้นเต็มในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/HYBRID_th.md" target="_blank">ผสมจริง + จำลอง</a></div>
<div class="quest"><b class="lv">โบรกเกอร์ห้องเรียน</b> MVP ใช้ broker ของ Scene ที่จับคู่ตามเดิม ไม่ต้องพิมพ์ <code>broker.bentoedge.com</code> ถ้าจะใช้ ทางหลักคือ TLS พอร์ต <code>8886</code> reTerminal ใช้พอร์ต <code>1884</code> (ไม่เข้ารหัส) <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/CLASS_BROKER_th.md" target="_blank">ค่าที่ต้องใช้ topic และเมื่อต่อไม่ได้</a></div>
<div class="quest" style="background:#f1f8e9;border-color:#7cb342"><b class="lv" style="background:#558b2f">ลองต่อเอง</b> เมนูสัมผัสสองปุ่มกับมือเปียก <a href="https://ide.bentoedge.com/?example=aiot-s05-02-capsense-menu-wet-hand" target="_blank"><code>aiot-s05-02-capsense-menu-wet-hand</code></a> ใน <b>BENTO IDE</b> กด <b>Program to Device</b> ลง Eva Kit แตะ CAP1 กับ CAP2 บนบอร์ด เลื่อนเมนู (บอร์ดมีปัญหา: <b>▶ Run on Emulator</b> แล้วแตะที่แผง <b>HW</b>) แล้วอ่านหัวไฟล์ว่าทำไมน้ำบนแผ่นสัมผัสทำให้เครื่องคิดว่ามีนิ้วแตะค้าง ใช้จริง: แผงตู้กดน้ำหรือเครื่องล้างจานที่ต้องเช็ดได้ทั้งแผง</div>
</div>
</div>

<div class="shot"><img src="img/ex/aiot-s05-02-capsense-menu-wet-hand.webp" alt="จอเมนูสัมผัสสองปุ่ม เมนูสี่รายการ CAP1 เลื่อนขึ้น CAP2 เลื่อนลง ตัวนับแตะค้าง 0 / 40" style="max-height:150px"></div>
<div class="credit">ภาพจาก BENTO Emulator aiot-s05-02-capsense-menu-wet-hand</div>

---

## ติดขัด?

<div class="cols">
<div class="c55">

| อาการ | ลองทำ |
|---|---|
| Scene ไม่เห็นข้อความจาก Eva | เทียบ `BROKER` `BROKER_PORT` `PREFIX` กับ 5 บรรทัดในแผงต่อบอร์ด (พอร์ตดูจากแผงต่อบอร์ด) |
| ต่อติดแล้วหลุดสลับกับเพื่อน | client id ซ้ำ บอร์ดที่จับคู่แล้วต่อด้วย `client_id=None` ใช้ชื่อที่จับคู่ (กติกาข้อ 4 คาบ 11) |
| จอขึ้น SIM เหลือง | `BROKER` ว่างหรือต่อไม่ได้ ยังทดสอบกับผู้ใช้ได้ |
| ผู้ทดสอบทำงาน 1 ไม่ได้เลย | จดไว้ นี่คือสิ่งที่ต้องแก้ข้อแรก |
| ไม่มีคนหน้างานจริง | วันนี้เพื่อนต่างสาย ระหว่างสัปดาห์โทรวิดีโอ |
| N รอบทำให้เตือนช้าเกิน | ลด N หรืออ่านค่าถี่ขึ้น แล้วบอกเหตุผลเป็นตัวเลข |
| reTerminal ไม่เห็นค่าของ Eva | เปิดแอปโหมด scene ค้างไว้ ใน Scene ตรวจว่า reTerminal จับคู่เป็น **ผู้ควบคุม** ติ๊กหัวข้อแล้ว ชื่อ = `CLIENT` |

</div>
<div>
<div class="shot"><img src="img/ex/aiot-s10-07-disconnect-frees-id.webp" alt="บอกลาให้ถูกวิธีแล้วกลับมาใหม่ ชื่อว่างทันทีหลังบอกลา" style="max-height:260px"></div>
<div class="credit">client id ซ้ำ: ดู <a href="https://ide.bentoedge.com/?example=aiot-s10-07-disconnect-frees-id" target="_blank"><code>aiot-s10-07-disconnect-frees-id</code></a> ภาพจาก BENTO Emulator</div>
</div>
</div>

---

<!-- clip:begin -->
## คลิปประจำสัปดาห์ที่ 13: คลิปลงมือ

<div class="clip"><b>โจทย์</b> MVP ครบ 4 ชิ้นกับผู้ใช้คนแรก: ผู้ทดสอบทำอะไรไม่ได้หรือพูดอะไร 1 อย่าง คุณแยกสิ่งที่เห็นออกจากสิ่งที่ตีความอย่างไร แก้จุดไหน และทดสอบซ้ำแล้วเป็นอย่างไร ทำคลิป ยาวไม่เกิน 2:00 นาที แนะนำแนวตั้ง 9:16 (แนวนอนก็ได้) ส่งที่ space.bentoedge.com ส่งก่อนคาบ 14</div>

<div class="cols">
<div>

<div class="cards clipcards anim-in" style="grid-template-columns:repeat(2,1fr)">
<div class="card" style="background:#124e78"><b>① ทำอะไรให้รันได้</b>บนบอร์ดจริงหรือใน Scene ให้เพื่อนเห็นผลที่ได้ (บอร์ดมีปัญหา: BENTO Emulator)</div>
<div class="card" style="background:#6a1b9a"><b>② คิดอย่างไร</b>ทำไมเลือกทางนี้ และลองอะไรก่อน</div>
<div class="card" style="background:#00695c"><b>③ ติดตรงไหน</b>อาการที่เห็นจริง เช่น ข้อความบนจอหรือใน TERMINAL</div>
<div class="card" style="background:#bf360c"><b>④ แก้อย่างไร</b>ลองอะไรแล้วอะไรได้ผล ครั้งหน้าจะทำอย่างไร</div>
</div>

</div>
<div class="c40">
<div class="shot"><img src="img/ex/aiot-s12-02-confirm-n.webp" alt="ป้ายซ้ายเชื่อทันที ป้ายขวายืนยัน 3 รอบก่อนเตือน" style="max-height:250px;background:#fff"></div>
<div class="credit">ภาพตัวอย่าง: กฎยืนยัน N รอบกันเตือนผิด</div>
</div>
</div>

<div class="tip"><b>เล่าครบ 4 เรื่องในการ์ดข้างบน</b><br>ห้ามมีรหัส Wi-Fi รหัสผ่าน หรือข้อมูลส่วนตัวของคนอื่น <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/clips/README_th.md" target="_blank">อ่านกติกาเต็ม</a></div>

---

<!-- clip:end -->

## การบ้าน: ดูวิดีโอ 3 เรื่อง แล้วตอบเรื่องละ 1 ข้อ

<div class="hw3">
<!-- video:1hHMwLxN6EM -->
<div class="vid">
<iframe width="208" height="117" src="https://www.youtube.com/embed/1hHMwLxN6EM" title="Michael Seibel - How to Plan an MVP" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>Michael Seibel - How to Plan an MVP</b> ช่อง Y Combinator ราว 14 นาที <a href="https://www.youtube.com/watch?v=1hHMwLxN6EM" target="_blank" rel="noopener">youtube.com/watch?v=1hHMwLxN6EM</a></p>
<p><b>ดูแล้วตอบ:</b> ระดับ 1 ของเราตัดอะไรออกได้อีก โดยยังพิสูจน์ได้ว่าค่าผ่านครบ 4 ชิ้น</p>
</div>
</div>
<!-- /video:1hHMwLxN6EM -->
<!-- video:LKaCtvvhbcg -->
<div class="vid">
<iframe width="208" height="117" src="https://www.youtube.com/embed/LKaCtvvhbcg" title="Usability Test Facilitation: 6 Mistakes to Avoid" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>Usability Test Facilitation: 6 Mistakes to Avoid</b> ช่อง NNgroup ราว 6 นาที <a href="https://www.youtube.com/watch?v=LKaCtvvhbcg" target="_blank" rel="noopener">youtube.com/watch?v=LKaCtvvhbcg</a></p>
<p><b>ดูแล้วตอบ:</b> ตอนผู้ใช้ติด เราควรพูดอะไร และไม่ควรพูดอะไร</p>
</div>
</div>
<!-- /video:LKaCtvvhbcg -->
<!-- video:n8MnoJyl3W4 -->
<div class="vid">
<iframe width="208" height="117" src="https://www.youtube.com/embed/n8MnoJyl3W4" title="Usability Testing 101" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>Usability Testing 101</b> ช่อง NNgroup ราว 2 นาที <a href="https://www.youtube.com/watch?v=n8MnoJyl3W4" target="_blank" rel="noopener">youtube.com/watch?v=n8MnoJyl3W4</a></p>
<p><b>ดูแล้วตอบ:</b> งานที่เราจะให้ผู้ใช้ลองทำกับ MVP ของเรา 1 งาน คืออะไร และเราจะดูอะไรระหว่างเขาทำ</p>
</div>
</div>
<!-- /video:n8MnoJyl3W4 -->
</div>

<div class="dt" style="font-size:.66em"><b>Design Thinking สัปดาห์นี้: Test</b> ใบงาน <code>design-thinking/dt-5-test_th.md</code> สคริปต์ <code>project/USER_TEST_SCRIPT_th.md</code> จด ① ผู้ทดสอบ (บทบาท ไม่ใส่ชื่อ) ② งาน 3 งาน สำเร็จไหม เวลา เขาพูดอะไร ③ สิ่งที่เห็น ลังเล ชอบ ไม่ได้ใช้เลย ④ สิ่งที่จะแก้ก่อน Demo Day เรียงตามความสำคัญ ระหว่างสัปดาห์ทดสอบกับ <b>คนหน้างานจริง</b> อีก 1 คน ถ้าทำได้</div>

<!-- nopic-ok: หน้าการบ้านเป็นวิดีโอ YouTube 3 เรื่องกับใบงาน ไม่มีภาพจับจาก BENTO ที่ตรงกับหน้า -->

---

<!-- _class: sec -->

<div class="when">2:45 – 3:00 สรุปท้ายคาบ</div>

# สรุปท้ายคาบ

<div class="budget"><span>กิจกรรมที่ผ่าน <b>0–5</b></span><span>ความมั่นใจ <b>1–5</b></span><span>ผู้ใช้สอนอะไรเรา <b>1 ประโยค</b></span></div>

<div class="lead">สถานะงาน 3 บรรทัด: <b>ทำแล้ว</b> 1 บรรทัด <b>ติดอยู่</b> 1 บรรทัด <b>ต่อไป</b> 1 บรรทัด (คาบหน้าจะทำให้อะไรเสถียรขึ้น)</div>

<ul class="anim-in" style="font-size:.9em">
<li>MVP ระดับ 1 คือ <b>ค่าเดียวกันครบ 4 ชิ้น</b> และคำสั่งกลับ 1 คำสั่ง</li>
<li>ไม่ขึ้น: <b>ไล่จากต้นทาง</b> แก้จุดพังแรก</li>
<li>ยืนยัน N รอบ: <b>ช้าลง N × รอบอ่านค่า</b> ตอบเป็นตัวเลข</li>
<li>ผู้ใช้กดผิด <b>แก้ที่จอของเรา</b> แล้วจับเวลาซ้ำ</li>
</ul>

<div class="chal">คาบหน้า: ให้ MVP กลับมาทำงานเองหลังล่ม และซ้อมสาธิต เตรียม MVP ระดับ 1 รันได้ Eva Kit ตั้งค่า TLS ของคาบ 5 แล้ว ชื่ออุปกรณ์ไม่ซ้ำใคร</div>

<!-- nopic-ok: หน้าสรุปท้ายคาบเป็นข้อความทบทวนและโจทย์คาบหน้า ไม่มีภาพจับที่ตรงกับหน้า -->
