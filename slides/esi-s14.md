---
marp: true
theme: default
paginate: true
transition: fade
header: "ชุดเก่า ไม่ใช้อ้างอิง · [สไลด์ชุดปัจจุบัน](v2-s14.html) · [หน้าหลักคอร์ส](../index.html#s14)"
title: "คาบที่ 14 ทำให้เสถียรและปลอดภัย แล้วซ้อมสาธิต: Embedded Systems Integration"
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
/* ---- รอบเขียนใหม่ 12-08: ด่าน ศัพท์ ถ้าไม่เห็นแบบนี้ กล่องบอร์ด ---- */
.ifnot { background:#fff3e0; border-left:6px solid #ef6c00; border-radius:8px; padding:.2em .7em; margin:.3em 0; font-size:.74em; color:#5d4037; }
.hasb { background:#f0faf8; border:2px dashed #00897b; border-radius:8px; padding:.2em .7em; margin:.3em 0; font-size:.74em; color:#004d40; }
.gate { list-style:none; padding:0; margin:.3em 0; font-size:.9em; }
.gate li { display:flex; gap:12px; align-items:flex-start; background:#f4f8fc; border:2px solid #124e78; border-radius:12px; padding:.35em .8em; margin:.35em 0; }
.gate li::before { content:"\2610"; font-size:1.5em; line-height:1; color:#124e78; }
.vocab { display:grid; grid-template-columns:repeat(5,1fr); gap:12px; }
.vocab .tile img { height:110px; }
.hw3 .vid { padding:6px 8px; margin:.3em 0; }
.hw3 .vid iframe { width:208px; height:117px; }
.hw3 .vid div { font-size:.62em; }
.lvb { display:inline-block; background:#124e78; color:#fff; border-radius:999px; padding:0 .6em; font-size:.6em; vertical-align:middle; }
/* ---- ขั้นละหนึ่งคลิก พร้อมภาพของขั้นนั้น ---- */
.sg ol.steps { display:grid; grid-template-columns:1fr 1fr; gap:16px; list-style:none; padding:0; margin:.2em 0; counter-reset:st; align-items:start; }
.sg.one ol.steps { grid-template-columns:1fr; }
.sg ol.steps li { counter-increment:st; display:block; min-width:0; background:#f4f8fc; border:2px solid #c9d8e8; border-radius:12px; padding:8px 12px; margin:0; font-size:.78em; line-height:1.32; color:#263238; }
.sg ol.steps li::before { content:counter(st); float:left; width:1.7em; height:1.7em; line-height:1.7em; text-align:center; border-radius:50%; background:#e65100; color:#fff; font-weight:700; margin:0 .45em .1em 0; }
.sg ol.steps li img { display:block; clear:both; margin:6px auto; max-width:100%; max-height:260px; filter:none; border-radius:8px; border:1px solid #b0bec5; }
.sg.one ol.steps li img { max-height:300px; }
.sg .ok { display:block; background:#e8f5e9; border-radius:6px; padding:1px 8px; }
.sg .ok::before { content:"เห็น: "; font-weight:700; color:#2e7d32; }
.sg code { background:#263238; color:#ffe082; border-radius:4px; padding:0 .25em; font-size:.92em; }
</style>

<!-- _class: cover -->
<!-- _paginate: false -->

![bg right:44% vertical contain](img/ex/aiot-s12-05-hmi-survives-offline.webp)
![bg contain](img/ex/aiot-s12-03-reconnect-backoff.webp)

# คาบ 14 ทำให้เสถียรและปลอดภัย + ซ้อมสาธิต

## หลุดแล้วต่อเอง: จอบอกได้เมื่อข้อมูลขาด

> **เน็ตหลุดได้ แต่จอต้องไม่ดับ**

Embedded Systems Integration คาบ 14 / 15

---

## วันนี้ทำอะไร

<div style="font-size:.92em">

| ภาพ | วันนี้ทำอะไร | ใช้จริงที่ไหน |
|---|---|---|
| <img src="img/ex/aiot-s12-03-reconnect-backoff.webp" alt="จอ Emulator ของ aiot-s12-03 ป้ายสายตอนนี้ ครั้งถัดไปรออีก และกราฟขั้นบันได" style="height:100px;filter:none"> | **ปูพื้น 3 ภาพ: ถอยห่าง heartbeat และจอรอดเน็ตหลุด** <code>aiot-s12-03-reconnect-backoff</code> <code>aiot-s12-05-hmi-survives-offline</code> | สถานีวัดที่เน็ตหลุดกลางคืน ต้องต่อกลับเองก่อนเช้า |
| <img src="img/ex/aiot-s10-07-disconnect-frees-id.webp" alt="จอ Emulator ของ aiot-s10-07 รายการขั้นเป็นสีเขียว" style="height:100px;filter:none"> | **กิจกรรม 1 ตั้งชื่ออุปกรณ์ให้ไม่ชนกับใคร** <code>aiot-s10-07-disconnect-frees-id</code> | มิเตอร์ไฟสองตัวใช้เลขที่อยู่เดียวกันบน RS-485 ได้ค่าผิดที่ดูเหมือนถูก |
| <img src="img/course/s13-backoff-emu.webp" alt="จอ Emulator ของ aiot-s12-03 ป้าย offline ครั้งถัดไปรออีก 32000 ms" style="height:100px;filter:none"> | **กิจกรรม 2 ทำให้ Eva Kit ต่อใหม่เองแบบถอยห่าง** <code>aiot-s12-03-reconnect-backoff</code> | อุปกรณ์ที่กลับมาหลังเน็ตหลุด ต้องรอแล้วค่อยต่อ ไม่รัวใส่ broker |

</div>

---

## วันนี้ทำอะไร (ต่อ กิจกรรม 3 ถึง ภารกิจ)

<div style="font-size:.92em">

| ภาพ | วันนี้ทำอะไร | ใช้จริงที่ไหน |
|---|---|---|
| <img src="img/ex/aiot-s12-05-hmi-survives-offline.webp" alt="จอ Emulator ของ aiot-s12-05 สไลเดอร์ ป้าย net และตัวนับส่งไม่ออก" style="height:100px;filter:none"> | **กิจกรรม 3 ส่ง heartbeat และทำให้จอรอดเน็ตหลุด** <code>aiot-s12-04-heartbeat-and-alert</code> <code>aiot-s12-05-hmi-survives-offline</code> | คนหน้างานต้องรู้ว่าตัวเลขบนจอสดหรือค้าง |
| <img src="img/guide/tls_boards.webp" alt="แผงต่อบอร์ดของ Scene บอร์ด tls-watch มีป้าย TLS" style="height:100px;filter:none"> | **กิจกรรม 4 ปิดช่องทางให้ปลอดภัย 4 ชั้น** <code>aiot-s11-07-real-reading-over-tls</code> (Eva Kit เท่านั้น) | กันคนกลางอ่านค่าที่ส่ง และตรวจจอก่อนส่งมอบ |
| <img src="img/course/myscene-s14-failsafe.webp" alt="แผง OUTLINE คลิก on_fail_safe_soil และการ์ดภารกิจของ Scene 0.6.9" style="height:100px;filter:none"> | **ทำภารกิจที่เริ่มด้วยของพัง** <code>fail_safe_soil</code> <code>plc_offline</code> <code>meter_comm</code> <code>oee_unknown</code> (แต่ละข้อ ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 ตามตัวอย่างในตารางกลุ่ม) | ของเงียบหรือพังต้องเตือนหรือหยุดงาน ไม่ใช่โชว์ 0 หรือปกติ |

</div>

---

## วันนี้ทำอะไร (ต่อ เริ่มตรงไหนและเวลา)

<div class="tip" style="font-size:.68em"><b>เริ่มตรงไหนก็ได้</b> ชอบลงมือ: เปิด <a href="https://ide.bentoedge.com/?example=aiot-s12-03-reconnect-backoff" target="_blank"><code>aiot-s12-03-reconnect-backoff</code></a> กด <b>Open in Python</b> แล้ว <b>Program to Device</b> ลง Eva Kit ได้เลย<br>ชอบอ่านหลัก: อ่านหน้า "heartbeat บอกว่า "ยังอยู่" ส่วน alert บอกว่า "เปลี่ยน"" ก่อน<br>ชอบดูตัวอย่าง: ปลายทางของวันนี้อยู่ในหน้า "จอแย่ vs จอดี: เน็ตหลุดแล้วจอค้างเงียบ กับจอที่บอกสถานะ"</div>

<div class="timeline">
<div style="flex:10;background:#546e7a"><b>0:00</b>คลิปเพื่อน</div>
<div style="flex:15;background:#5e35b1"><b>0:10</b>ปูพื้น 3 ภาพ</div>
<div style="flex:65;background:#124e78"><b>0:25</b>กิจกรรม 1 → 3 ชื่อ ถอยห่าง heartbeat</div>
<div style="flex:10;background:#ff9f1c"><b>1:30</b>พัก</div>
<div style="flex:40;background:#1e88e5"><b>1:40</b>กิจกรรม 4 ความปลอดภัย</div>
<div style="flex:25;background:#c62828"><b>2:20</b>งานรวม + ด่าน</div>
<div style="flex:15;background:#37474f"><b>2:45</b>สรุป</div>
</div>

<div class="credit">ภาพจาก BENTO Emulator และ BENTO Scene ทุกกิจกรรมลงมือบน Eva Kit และ reTerminal ของเราเอง ใบงาน sessions/s14-hardening/README.md</div>

<!-- nopic-ok: หน้าเส้นเวลาของคาบ ไม่มีภาพจับจากจอที่ตรงกับตารางเวลา -->

---

## ด่านของคาบ: โค้ชติ๊ก 3 ข้อ

<div class="think"><b>ด่าน 0 (ต้นงานลงมือ)</b> Eva Kit รัน <code>aiot-s12-03-reconnect-backoff</code> (<b>Program to Device</b> บอร์ดมีปัญหา: <b>Run on Emulator</b>) แล้วป้าย <b>สายตอนนี้</b> ขึ้น offline และ <b>ครั้งถัดไปรออีก (ms)</b> ไต่จาก 2000 เป็น 4000 (ปูพื้นภาพ 1)</div>

<ul class="gate">
<li><span><b>ด่าน 1</b> ตารางชื่อ 3 ชิ้นไม่ซ้ำ และชี้ในไฟล์ Eva ของเราได้ว่าคูณระยะที่ไหน รีเซ็ตที่ไหน เพดานเท่าไร (กิจกรรม 1 และ 2)</span></li>
<li><span><b>ด่าน 2</b> heartbeat กับ alert ใช้ timer คนละตัว และจอบอกได้ว่าค่าค้าง ไม่ใช่โชว์ค่าเก่าเหมือนค่าสด (กิจกรรม 3)</span></li>
<li><span><b>ด่าน 3</b> ผลตรวจ 13 ข้อ: ข้อที่ตัวอย่างเดิมผ่าน ไฟล์ของเราต้องยังผ่าน (ถ้าวางไฟล์ link ของคาบ 11 ไว้ ไม่นับข้อ 2 และ 5) ไม่มีรหัสผ่านในโค้ด และซ้อมสาธิตจบใน 5:00 โดยจอบอกเองว่าพังตรงไหน (กิจกรรม 4 และงานรวม)</span></li>
</ul>

<div class="coach"><b>ติดเกิน 5 นาที</b> ① อ่านกล่อง "ถ้าไม่เห็นแบบนี้" ท้ายหน้า ② ถามเพื่อนข้าง ๆ ③ ยกมือเรียกโค้ช<br><b>ผ่าน</b> ดูจากสิ่งที่โค้ชเห็นบนจอ ข้อไหนยังไม่ผ่าน โค้ชเขียน "ไปต่อ 1 ข้อ" ให้หนึ่งบรรทัด</div>

<div class="tip"><b>แฟ้มหลักฐานของคาบนี้ 3 ชิ้น:</b> ตารางชื่อ 3 ชิ้น ภาพจอตอนส่งไม่ออกหรือ "Eva: ข้อมูลขาด" และผลตรวจ 13 ข้อพร้อมคลิปสำรอง (ปิดชื่อบอร์ดและ IP ด้วยกล่องทึบ)</div>

<div class="shot"><img src="img/steps/s14/s14-crop-backoff-labels.webp" alt="ป้าย สายตอนนี้ ครั้งถัดไปรออีก และ ลองมาแล้ว บนจอ Emulator ของ aiot-s12-03" style="max-height:100px"></div>

---

## คำศัพท์ 5 คำ

<div class="vocab">
<div class="tile"><img src="img/ex/aiot-s12-03-reconnect-backoff.webp" alt="ตัวเลขรอครั้งถัดไปและกราฟขั้นบันได" style="object-fit:contain;background:#0d1117"><b class="t">ถอยห่าง (backoff)</b>ต่อใหม่ไม่สำเร็จ รอนานขึ้นเท่าตัวจนถึงเพดาน ต่อได้แล้วกลับไปรอสั้นเท่าเดิม</div>
<div class="tile"><img src="img/ex/aiot-s12-04-heartbeat-and-alert.webp" alt="ตัวนับ beat alert และกลั้นไว้" style="object-fit:contain;background:#0d1117"><b class="t">heartbeat</b>ข้อความ "ยังอยู่" ที่ส่งตามรอบเวลาแม้ค่าไม่เปลี่ยน ฝั่งรับใช้นับว่าอีกฝั่งเงียบไปนานเท่าไร</div>
<div class="tile"><img src="img/course/app-stale.webp" alt="แอปขึ้นขาดการติดต่อ ค่าเก่า" style="object-fit:contain;background:#0d1117"><b class="t">ค่าค้าง</b>ค่าสุดท้ายที่ไม่อัปเดตแล้ว จอต้องบอกว่าค้าง และค้างมานานเท่าไร</div>
<div class="tile"><img src="img/ex/aiot-s10-07-disconnect-frees-id.webp" alt="ชื่อว่างทันทีหลังบอกลา" style="object-fit:contain;background:#0d1117"><b class="t">client id</b>ชื่อที่บอร์ดใช้ต่อ broker ห้ามซ้ำกับใคร ถ้าซ้ำ broker เตะตัวเก่าออก</div>
<div class="tile"><img src="img/guide/bs_sec_alert.webp" alt="แถบเตือนใบรับรองหมดอายุ มีปุ่มรับทราบ" style="object-fit:contain;background:#0d1117"><b class="t">รับทราบ</b>ปุ่มที่ปิดแถบหรือเสียงเตือน ไม่ได้แก้ต้นเหตุ สถานะเตือนอยู่จนเหตุหายจริง</div>
</div>

<div class="credit">ภาพจาก BENTO Emulator BENTO Scene และแม่แบบ Mobile App ของคอร์ส</div>

---

## สายโซ่ของวันนี้: เน็ตหลุดแล้วทั้งสายเหลืออะไร

<div class="fig">
<svg viewBox="0 0 1100 400" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:380px" role="img" aria-label="สายโซ่ I/O ไป Eva Kit ไปจอของบอร์ด และผ่านเราเตอร์ไป BENTO Scene แล้วไปจอ reTerminal กับ Mobile App เมื่อเราเตอร์ดับ ส่วนที่อยู่บนบอร์ดยังทำงาน ส่วนปลายทางต้องบอกว่าข้อมูลขาด">
<g font-size="17" font-weight="700" text-anchor="middle">
<rect x="20" y="40" width="150" height="80" rx="12" fill="#f5f5f5" stroke="#78909c" stroke-width="2.5"/><text x="95" y="76" fill="#37474f">I/O</text><text x="95" y="100" font-size="14" font-weight="400" fill="#546e7a">ลูกบิด ปุ่ม เซนเซอร์</text>
<rect x="220" y="40" width="170" height="80" rx="12" fill="#e3f2fd" stroke="#1e88e5" stroke-width="3"/><text x="305" y="76" fill="#1565c0">Eva Kit</text><text x="305" y="100" font-size="14" font-weight="400" fill="#37474f">ชื่อไม่ซ้ำใคร</text>
<rect x="220" y="190" width="170" height="70" rx="12" fill="#e3f2fd" stroke="#1e88e5" stroke-width="2"/><text x="305" y="222" fill="#1565c0">จอของบอร์ด</text><text x="305" y="245" font-size="14" font-weight="400" fill="#37474f">LVGL ขั้น 11</text>
<circle cx="490" cy="80" r="38" fill="#fff8e1" stroke="#f9a825" stroke-width="3"/><text x="490" y="86" font-size="15" fill="#e65100">เราเตอร์</text>
<rect x="590" y="40" width="200" height="80" rx="12" fill="#ede7f6" stroke="#5e35b1" stroke-width="3"/><text x="690" y="76" fill="#4527a0">BENTO Scene</text><text x="690" y="100" font-size="14" font-weight="400" fill="#37474f">broker และหน้างาน</text>
<rect x="860" y="20" width="220" height="64" rx="12" fill="#e0f2f1" stroke="#00897b" stroke-width="3"/><text x="970" y="58" fill="#00695c">จอ reTerminal</text>
<rect x="860" y="110" width="220" height="64" rx="12" fill="#fce4ec" stroke="#ad1457" stroke-width="3"/><text x="970" y="148" fill="#ad1457">Mobile App</text>
</g>
<g fill="none" stroke-width="4"><path d="M172 80 H216" stroke="#2e7d32"/><path d="M305 122 V186" stroke="#2e7d32"/><path d="M392 80 H450" stroke="#90a4ae"/><path d="M530 80 H586" stroke="#90a4ae"/><path d="M792 70 L856 52" stroke="#90a4ae"/><path d="M792 90 L856 140" stroke="#90a4ae"/></g>
<g opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.3;0.32;1"/><path d="M472 62 l36 36 M508 62 l-36 36" stroke="#c62828" stroke-width="7"/><path d="M392 80 H450 M530 80 H586" stroke="#c62828" stroke-width="5" stroke-dasharray="10 7" fill="none"/></g>
<g font-size="15" text-anchor="middle">
<g opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.4;0.42;1"/>
<rect x="190" y="280" width="230" height="58" rx="10" fill="#e8f5e9"/><text x="305" y="304" fill="#1b5e20" font-weight="700">จอบอร์ดยังเดิน ยังแตะได้</text><text x="305" y="326" fill="#1b5e20">กิจกรรม 3</text>
<rect x="400" y="140" width="180" height="58" rx="10" fill="#fff3e0"/><text x="490" y="164" fill="#e65100" font-weight="700">รอ 2 → 4 → 8 วิ</text><text x="490" y="186" fill="#e65100">กิจกรรม 2</text>
<rect x="590" y="140" width="200" height="58" rx="10" fill="#ede7f6"/><text x="690" y="164" fill="#4527a0" font-weight="700">ชื่อเดิมยังต่อกลับได้</text><text x="690" y="186" fill="#4527a0">กิจกรรม 1</text>
<rect x="850" y="190" width="240" height="78" rx="10" fill="#ffebee"/><text x="970" y="216" fill="#c62828" font-weight="700">"Eva: ข้อมูลขาด" และ</text><text x="970" y="238" fill="#c62828" font-weight="700">"ขาดการติดต่อ (ค่าเก่า)"</text><text x="970" y="260" fill="#c62828">กิจกรรม 3</text>
</g>
<text x="490" y="30" fill="#124e78" font-weight="700">กิจกรรม 4 เข้ารหัสช่องนี้</text>
</g>
<text x="550" y="385" font-size="16" fill="#263238" text-anchor="middle">ส่วนที่อยู่บนบอร์ดต้องทำงานต่อ ส่วนปลายทางต้องบอกว่าข้อมูลขาด ไม่ใช่โชว์ค่าเก่าเหมือนค่าสด</text>
</svg>
</div>

<div class="shot"><img src="img/steps/s14/s14-crop-eva-missing.webp" alt="จอ reTerminal ใน Emulator ขึ้น Eva: ข้อมูลขาด ข้างเลข 0" style="max-height:100px"></div>
<div class="credit">ภาพเล็ก: จอ reTerminal ใน BENTO Emulator ตอน Eva เงียบ ขึ้น "Eva: ข้อมูลขาด" แผนภาพของคอร์ส ตัวอย่างคาบ 12 ชุดนี้ต่อโบรกเกอร์ห้องเรียน ไม่ใช่ Scene ถ้ายังไม่ใส่บัญชีจะต่อไม่ได้ จึงเห็นอาการเน็ตหลุดโดยไม่ต้องถอดอะไร ส่วน Eva Kit ของเราเองใน Wi-Fi เดียวกัน ให้ถอดปลั๊กเราเตอร์ดูเอง</div>


---

<!-- _class: sec -->

<div class="when">0:10 – 0:25 ปูพื้น แล้วลงมือกิจกรรม 1 เลย</div>

# ปูพื้นก่อนลงมือ: สามภาพของความเสถียร

<div class="lead">ต่อจากคาบ 13: เปิดสำเนา <code>v_ok</code> ที่เซฟไว้ กด Program to Device ลง Eva Kit แล้วจดจุดที่ผู้ใช้ลังเลมา 1 จุด วันนี้ไม่เพิ่มชิ้นใหม่ ทำให้ MVP ชุดเดิมไม่พัง</div>

<div class="anim-in">
<table class="prep" style="width:100%;table-layout:fixed;border-collapse:collapse;font-size:.62em;line-height:1.28;color:#fff">
<thead><tr><th style="width:17%">ภาพ</th><th style="width:27%">โค้ชทำ (1 นาที)</th><th style="width:29%">ผู้เรียนลอง (3 นาที)</th><th style="width:27%">ได้อะไร</th></tr></thead>
<tbody>
<tr><td><b>1 ต่อใหม่แบบถอยห่าง</b></td><td>ถามห้องว่า "บอร์ดควรรอกี่วินาทีก่อนลองต่อใหม่"</td><td>เปิด <code>aiot-s12-03-reconnect-backoff</code> กด Program to Device ลง Eva Kit แล้วถอดปลั๊กเราเตอร์ระหว่างรัน ดู ครั้งถัดไปรออีก (ms) ไต่ 2000 → 4000 → 8000 แล้วปล่อยไว้ ใช้ต่อในกิจกรรม 2 (บอร์ดมีปัญหา: Run on Emulator)</td><td>ลูปต่อใหม่ที่ไม่รัว broker และกลับมารอสั้นเมื่อต่อได้แล้ว</td></tr>
</tbody></table>
<p style="font-size:.8em;margin-top:.5em">สามภาพรวมราว 15 นาที แล้วเริ่มกิจกรรม 1 ทันที เรื่องรับทราบกับเรื่องภาพบนจอมีหน้าลองเล่นสั้น ๆ ก่อนกิจกรรมที่ใช้ วิดีโอ 3 เรื่องอยู่ในหน้าการบ้าน</p>
</div>

<div class="shot"><img src="img/ex/aiot-s12-03-reconnect-backoff.webp" alt="จอ Emulator ของ aiot-s12-03 ป้ายสายตอนนี้ ครั้งถัดไปรออีก และกราฟขั้นบันได" style="max-height:130px"></div>
<div class="credit">ภาพจาก BENTO Emulator ตัวอย่าง aiot-s12-03-reconnect-backoff</div>

---

<!-- _class: sec -->

# ปูพื้นก่อนลงมือ (ต่อ ภาพ 2–3)

<div class="anim-in">
<table class="prep" style="width:100%;table-layout:fixed;border-collapse:collapse;font-size:.62em;line-height:1.28;color:#fff">
<thead><tr><th style="width:17%">ภาพ</th><th style="width:27%">โค้ชทำ (1 นาที)</th><th style="width:29%">ผู้เรียนลอง (3 นาที)</th><th style="width:27%">ได้อะไร</th></tr></thead>
<tbody>
<tr><td><b>2 heartbeat กับ alert</b></td><td>ชี้สามการ์ด ถามห้องว่า "ค่านิ่งเพราะสบายดี หรือเพราะบอร์ดหลุด ดูจากอะไร"</td><td>เปิด <code>s11_eva_field_node.py</code> (คาบ 11 ส่งทุก <code>SEND_MS</code> และทันทีเมื่อระดับเปลี่ยน) หา <code>SEND_MS</code> (บรรทัด 116) แล้วเทียบกับ <code>EVA_STALE_MS</code> ใน <code>s11_reterminal_eva_link.py</code> (บรรทัด 18) ที่จอ reTerminal ใช้ตัดสินว่าขึ้น "Eva: ข้อมูลขาด"</td><td>แยก "ยังอยู่" ออกจาก "เปลี่ยน" จอจึงบอกได้ว่าบอร์ดหลุด ไม่ใช่แค่ค่านิ่ง</td></tr>
<tr><td><b>3 จอรอดเน็ตหลุด</b></td><td>ชี้แผนภาพสองแกน ถามห้องว่า "จอโชว์ -19 °C เฉย ๆ ตอนเน็ตหลุด คนหน้างานเข้าใจว่าอะไร"</td><td>เปิด <code>aiot-s12-05-hmi-survives-offline</code> กด Program to Device ลง Eva Kit ลากสไลเดอร์บนจอ ดูค่าบนจอเปลี่ยนทันที ส่วน ส่งไม่ออก ไต่ขึ้น (บอร์ดมีปัญหา: Run on Emulator)</td><td>จอหน้างานใช้ได้ต่อตอนเน็ตหลุด และบอกว่าค่านี้ค้างมานานเท่าไร</td></tr>
</tbody></table>
</div>

<div class="duo"><figure><img src="img/ex/aiot-s12-04-heartbeat-and-alert.webp" alt="จอ Emulator ของ aiot-s12-04 ตัวนับ beat กับ alert" style="max-height:120px"><figcaption>ภาพ 2 heartbeat กับ alert</figcaption></figure><figure><img src="img/ex/aiot-s12-05-hmi-survives-offline.webp" alt="จอ Emulator ของ aiot-s12-05 ป้าย net และตัวนับส่งไม่ออก" style="max-height:120px"><figcaption>ภาพ 3 จอรอดเน็ตหลุด</figcaption></figure></div>
<div class="credit">ภาพจาก BENTO Emulator</div>

---

## ต่อใหม่แบบถอยห่าง: รอนานขึ้นทีละเท่า ต่อได้แล้วรีเซ็ต

<div class="fig">
<svg viewBox="0 0 1100 280" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:330px" role="img" aria-label="หลุดแล้วรอ 2 วินาที 4 วินาที 8 วินาที ต่อได้แล้วระยะรอรีเซ็ตกลับเป็น 2 วินาที">
<line x1="60" y1="120" x2="1040" y2="120" stroke="#cfd8dc" stroke-width="2"/>
<g><rect x="60" y="100" width="140" height="40" rx="8" fill="#2e7d32"/><text x="130" y="127" font-size="16" font-weight="700" fill="#fff" text-anchor="middle">online</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.129;0.132;1"/><path d="M192 92 l18 18 M210 92 l-18 18" stroke="#c62828" stroke-width="5"/><text x="201" y="80" font-size="15" font-weight="700" fill="#c62828" text-anchor="middle">หลุด</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.133;0.136;1"/><rect x="215" y="104" width="50" height="32" rx="6" fill="#ffb74d"/><text x="240" y="160" font-size="15" fill="#e65100" text-anchor="middle">2 วิ</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.193;0.196;1"/><circle cx="270" cy="120" r="7" fill="#c62828"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.197;0.2;1"/><rect x="280" y="104" width="115" height="32" rx="6" fill="#ffa726"/><text x="337" y="160" font-size="15" fill="#e65100" text-anchor="middle">4 วิ</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.308;0.311;1"/><circle cx="400" cy="120" r="7" fill="#c62828"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.317;0.32;1"/><rect x="410" y="104" width="235" height="32" rx="6" fill="#fb8c00"/><text x="527" y="160" font-size="15" fill="#e65100" text-anchor="middle">8 วิ</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.537;0.54;1"/><circle cx="650" cy="120" r="9" fill="#2e7d32"/><text x="650" y="80" font-size="15" font-weight="700" fill="#2e7d32" text-anchor="middle">ต่อได้</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.546;0.549;1"/><rect x="662" y="100" width="378" height="40" rx="8" fill="#2e7d32"/><text x="851" y="127" font-size="16" font-weight="700" fill="#fff" text-anchor="middle">online อีกครั้ง</text></g>
<g><animateMotion dur="10s" repeatCount="indefinite" path="M0 0 H980" keyPoints="0;1;1" keyTimes="0;0.9;1" calcMode="linear"/><line x1="60" y1="70" x2="60" y2="170" stroke="#124e78" stroke-width="2" stroke-dasharray="5 5"/></g>
<rect x="300" y="190" width="500" height="74" rx="14" fill="#0d1117"/>
<text x="330" y="235" font-size="17" fill="#90a4ae">ครั้งถัดไปรออีก (ms)</text>
<g font-size="34" font-weight="700" font-family="monospace">
<text x="770" y="240" fill="#66bb6a" text-anchor="end">online<animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="1;1;0;0" keyTimes="0;0.129;0.132;1"/></text>
<text x="770" y="240" fill="#ffb74d" text-anchor="end" opacity="0">2000<animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.132;0.135;0.197;0.2;1"/></text>
<text x="770" y="240" fill="#ffa726" text-anchor="end" opacity="0">4000<animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.197;0.2;0.317;0.32;1"/></text>
<text x="770" y="240" fill="#fb8c00" text-anchor="end" opacity="0">8000<animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.317;0.32;0.546;0.549;1"/></text>
<text x="770" y="240" fill="#66bb6a" text-anchor="end" opacity="0">2000 รีเซ็ต<animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.546;0.549;1"/></text>
</g>
</svg>
</div>

<div class="warn">กับดักข้อ 1: ถ้า<b>ลืมรีเซ็ต</b> หลุดครั้งหน้าจะเริ่มที่เพดานเลย<br>กับดักข้อ 2: ถ้า<b>ไม่ถอยห่าง</b> บอร์ด 13 ตัวจะรัว broker พร้อมกันตอน Scene เพิ่งเปิด</div>

<div class="credit">ตัวเลขตามตัวอย่าง <a href="https://ide.bentoedge.com/?example=aiot-s12-03-reconnect-backoff" target="_blank">aiot-s12-03-reconnect-backoff</a> เพดานตั้งเองตามที่ผู้ใช้รอได้</div>

<div class="shot"><img src="img/steps/s14/s14-crop-backoff-graph.webp" alt="กราฟขั้นบันไดของระยะรอบนจอ Emulator ของ aiot-s12-03" style="max-height:110px"></div>
<div class="credit">ภาพจาก BENTO Emulator (ตัดมาจากภาพกิจกรรม 2)</div>

---

## heartbeat บอกว่า "ยังอยู่" ส่วน alert บอกว่า "เปลี่ยน"

<div class="cols">
<div class="c55">
<div class="anim-in">
<div class="card" style="background:#546e7a;font-size:.8em;margin-bottom:10px"><b>heartbeat เดินตามรอบเวลา</b>ค่านิ่งก็ส่ง ฝั่งรับนับเวลาเอง ถ้าเงียบเกิน<b style="display:inline">เวลารอที่ตั้งไว้ (ต้องมากกว่าคาบส่ง)</b> ให้ขึ้น "Eva: ข้อมูลขาด"</div>
<div class="card" style="background:#c62828;font-size:.8em;margin-bottom:10px"><b>alert เดินตามเหตุการณ์</b>ส่งเฉพาะตอนสถานะเปลี่ยน มีช่วงเว้น ไม่ยิงรัวตอนค่าแกว่งแถวเกณฑ์</div>
<div class="card" style="background:#124e78;font-size:.8em"><b>ตัวเฝ้าลูป (ระดับแอป)</b>เก็บเวลารอบล่าสุดของลูปหลัก ถ้าลูปไม่เดินเกินกำหนด ให้เตือน "ลูปค้าง"</div>
</div>
<p style="font-size:.78em;margin:.5em 0 0">คาบ 5 เราเล่นสอง timer นี้แล้ว (<code>aiot-s12-04-heartbeat-and-alert</code>) วันนี้เพิ่มฝั่งรับ: ไฟล์ reTerminal คาบ 11 ตั้ง <code>EVA_STALE_MS = 6000</code> ส่วน Eva ส่งทุก 5000 ms เงียบเกินนั้นจอขึ้น "Eva: ข้อมูลขาด" และเพิ่มตัวเฝ้าลูป</p>
</div>
<div>
<div class="shot"><img src="img/ex/aiot-s12-04-heartbeat-and-alert.webp" alt="beat 2 alert 1 กลั้นไว้ 1" style="max-height:280px"></div>
<div class="credit">ภาพจาก BENTO Emulator <a href="https://ide.bentoedge.com/?example=aiot-s12-04-heartbeat-and-alert" target="_blank">aiot-s12-04-heartbeat-and-alert</a></div>
</div>
</div>

---

## จอรอดเน็ตหลุด: ลูปจอแยกจากลูปเน็ต

<div class="cols">
<div class="c60">
<svg viewBox="0 0 640 360" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:330px;background:#fff;border-radius:10px" role="img" aria-label="โปรแกรม Python บนแกน CM33 มีงานสองจังหวะ อ่านแตะและแก้ตัวเลขทุก 200 ms ส่งคำสั่งจอข้ามไปแกน CM55 ซึ่งเป็นงานวาดจอตัวเดียวที่แตะ LVGL ส่วนการส่ง MQTT ทุก 3 วินาที ส่งไม่ออกก็นับแล้วเดินต่อ">
<rect x="10" y="14" width="370" height="300" rx="14" fill="#e3f2fd" stroke="#1e88e5" stroke-width="2.5"/>
<text x="195" y="42" font-size="17" font-weight="700" fill="#1565c0" text-anchor="middle">แกน CM33: โปรแกรม Python ของเรา</text>
<rect x="30" y="62" width="330" height="96" rx="10" fill="#fff" stroke="#2e7d32" stroke-width="2.5"/>
<text x="46" y="90" font-size="16" font-weight="700" fill="#1b5e20">ทุก 200 ms: จอ</text>
<text x="46" y="116" font-size="15" font-family="monospace" fill="#263238">ui.poll() แล้ว seg.text()</text>
<text x="46" y="142" font-size="14" fill="#37474f">อ่านแตะ แก้ตัวเลข ไม่รอใคร</text>
<rect x="30" y="178" width="330" height="116" rx="10" fill="#fff" stroke="#90a4ae" stroke-width="2.5"/>
<text x="46" y="206" font-size="16" font-weight="700" fill="#455a64">ทุก 3 วินาที: เน็ต</text>
<text x="46" y="232" font-size="15" font-family="monospace" fill="#263238">mqtt.publish()</text>
<text x="46" y="258" font-size="14" fill="#37474f">ส่งไม่ออก นับ ส่งไม่ออก +1</text>
<text x="46" y="280" font-size="14" fill="#37474f">แล้วกลับไปทำงานจอต่อ</text>
<g opacity="0"><animate attributeName="opacity" dur="4s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.4;0.42;1"/><path d="M300 196 l40 40 M340 196 l-40 40" stroke="#c62828" stroke-width="7"/></g>
<path d="M362 110 H426" stroke="#2e7d32" stroke-width="4" fill="none"/><path d="M426 110 l-12 -8 v16 z" fill="#2e7d32"/>
<text x="394" y="98" font-size="13" fill="#1b5e20" text-anchor="middle">คำสั่งจอ</text>
<rect x="430" y="40" width="200" height="140" rx="14" fill="#ede7f6" stroke="#5e35b1" stroke-width="2.5"/>
<text x="530" y="74" font-size="16" font-weight="700" fill="#4527a0" text-anchor="middle">แกน CM55</text>
<text x="530" y="100" font-size="15" fill="#263238" text-anchor="middle">งานวาดจอ (GFX)</text>
<text x="530" y="126" font-size="15" fill="#263238" text-anchor="middle">ตัวเดียวที่แตะ</text>
<text x="530" y="150" font-size="15" font-weight="700" fill="#4527a0" text-anchor="middle">LVGL</text>
<path d="M530 182 V206" stroke="#5e35b1" stroke-width="4"/>
<rect x="455" y="210" width="150" height="96" rx="10" fill="#0d1117"/>
<text x="530" y="256" font-size="30" font-weight="700" font-family="monospace" fill="#e8eaed" text-anchor="middle">25</text>
<text x="530" y="288" font-size="14" font-family="monospace" fill="#e5484d" text-anchor="middle">net: offline</text>
<text x="320" y="345" font-size="15" fill="#c62828" text-anchor="middle" font-weight="700">ห้ามรอเน็ตนานในลูปนี้ คำสั่งจอจะไม่ออก จอไม่ตอบแตะ</text>
</svg>
<div class="credit"><span class="lvb">LVGL ขั้น 11</span> แผนภาพแนวคิดบน Eva Kit โปรแกรมของเราไม่แตะ LVGL เอง ส่งคำสั่งให้งานวาดจอตัวเดียวทำ เพราะ LVGL ไม่รองรับหลายงานเรียกพร้อมกัน</div>
</div>
<div>
<div class="shot"><img src="img/ex/aiot-s12-05-hmi-survives-offline.webp" alt="จอที่ลากสไลเดอร์ได้ เส้นฟ้าคือค่าบนจอ เส้นเขียวคือค่าที่ส่งออกได้จริง" style="max-height:220px"></div>
<p style="font-size:.66em;margin:.3em 0">เส้นฟ้า (ค่าบนจอ) ยังขยับ เส้นเขียว (ส่งออกจริง) ตกพื้นเมื่อเน็ตหลุด</p>
<div class="warn" style="font-size:.7em">จอโชว์ "-19 °C" เฉย ๆ ตอนเน็ตหลุด คนหน้าเครื่องตัดสินใจผิด ให้ขึ้น "-19 °C ค้าง 2 นาที"</div>
<div class="credit">ภาพจาก BENTO Emulator <a href="https://ide.bentoedge.com/?example=aiot-s12-05-hmi-survives-offline" target="_blank">aiot-s12-05-hmi-survives-offline</a></div>
</div>
</div>

---

## เตรียมสนาม: เปิด Modbus ให้ reTerminal

<div class="think"><b>เฉพาะสายที่ reTerminal อ่าน PLC (Modbus)</b> จับคู่ reTerminal ด้วย BENTO PIN ก่อน แล้วทำ 12 ขั้นนี้ สายที่ไม่ใช้ Modbus ข้ามไปกิจกรรม 1</div>

<div class="shot"><img src="img/guide/w8_modbus_access.webp" alt="หน้า การเข้าถึง Modbus ในตั้งค่าความปลอดภัยของ Scene" style="max-height:400px"></div>
<div class="credit">ภาพจาก BENTO Scene ไม่มี reTerminal: ข้ามได้ ตัวอย่าง Modbus อ่านใน Emulator เท่านั้น</div>

---

## เตรียมสนาม: เปิด Modbus ให้ reTerminal (ต่อ ขั้น 1–2)

<div class="sg">
<ol class="steps" style="counter-reset:st 0">
<li>ใน <b>BENTO Scene</b> มุมขวาบน กด <b>ตั้งค่า</b><img src="img/steps/s14/s14-st-prep-01.webp" alt="ปุ่ม ตั้งค่า มุมขวาบนของ Scene เลข 1"><span class="ok">หน้าต่าง <b>ตั้งค่า</b></span></li>
<li>ใน <b>BENTO Scene</b> เมนูซ้ายของหน้าต่าง กด <b>ความปลอดภัย</b><img src="img/steps/s14/s14-st-prep-02.webp" alt="เมนู ความปลอดภัย ใต้ การเชื่อมต่อ เลข 2"><span class="ok">หน้า <b>ความปลอดภัย</b></span></li>
</ol>
</div>

---

## เตรียมสนาม: เปิด Modbus ให้ reTerminal (ต่อ ขั้น 3–4)

<div class="sg">
<ol class="steps" style="counter-reset:st 2">
<li>ใน <b>BENTO Scene</b> เลื่อนลงถึง <b>การเข้าถึง Modbus</b> ช่อง <b>ระบบ</b> เลือกระบบของเรา<img src="img/steps/s14/s14-st-prep-03.webp" alt="ช่อง ระบบ ใต้หัวข้อ การเข้าถึง Modbus เลข 3"><span class="ok">ชื่อระบบของเราในช่อง</span></li>
<li>ใน <b>BENTO Scene</b> เปิดสวิตช์ <b>เปิดเซิร์ฟเวอร์ Modbus ของระบบนี้</b><img src="img/steps/s14/s14-st-prep-04.webp" alt="สวิตช์ เปิดเซิร์ฟเวอร์ Modbus ของระบบนี้ เลข 4"><span class="ok">สวิตช์เป็นสีส้ม</span></li>
</ol>
</div>

---

## เตรียมสนาม: เปิด Modbus ให้ reTerminal (ต่อ ขั้น 5–6)

<div class="sg">
<ol class="steps" style="counter-reset:st 4">
<li>ใน <b>BENTO Scene</b> ช่อง <b>เพิ่มที่อยู่</b> พิมพ์ IP ของ reTerminal<img src="img/steps/s14/s14-st-prep-05.webp" alt="ช่อง เพิ่มที่อยู่ (ที่อยู่ตัวอย่างปิดไว้) เลข 5"><span class="ok">IP อยู่ในช่อง</span></li>
<li>ใน <b>BENTO Scene</b> ข้างช่องนั้น กด <b>เพิ่ม</b><img src="img/steps/s14/s14-st-prep-06.webp" alt="ปุ่ม เพิ่ม ข้างช่องที่อยู่ เลข 6"><span class="ok">หน้าต่างถามรหัสลับ</span></li>
</ol>
</div>

---

## เตรียมสนาม: เปิด Modbus ให้ reTerminal (ต่อ ขั้น 7–8)

<div class="sg">
<ol class="steps" style="counter-reset:st 6">
<li>ใน <b>BENTO Scene</b> หน้าต่างยืนยัน พิมพ์รหัสลับของเจ้าของ<img src="img/steps/s14/s14-st-prep-07.webp" alt="ช่องรหัสลับในหน้าต่างยืนยันว่าเป็นเจ้าของ เลข 7"><span class="ok">รหัสขึ้นเป็นจุด</span></li>
<li>ใน <b>BENTO Scene</b> หน้าต่างเดียวกัน กด <b>ยืนยันตัวตน</b><img src="img/steps/s14/s14-st-prep-08.webp" alt="ปุ่ม ยืนยันตัวตน เลข 8"><span class="ok">ที่อยู่ขึ้นใต้ <b>เครื่องที่เชื่อมต่อได้</b></span></li>
</ol>
</div>

---

## เตรียมสนาม: เปิด Modbus ให้ reTerminal (ต่อ ขั้น 9–10)

<div class="sg">
<ol class="steps" style="counter-reset:st 8">
<li>ใน <b>BENTO Scene</b> มุมขวาของหน้าต่าง กด <b>✕</b><img src="img/steps/s14/s14-st-prep-09.webp" alt="ปุ่มกากบาทปิดหน้าต่างตั้งค่า เลข 9"><span class="ok">กลับมาหน้าระบบ</span></li>
<li>ใน <b>BENTO Scene</b> แผงซ้าย <b>ต่อบอร์ด</b> กดไอคอนคัดลอกข้างกล่อง 5 บรรทัด<img src="img/steps/s14/s14-st-prep-10.webp" alt="กล่อง 5 บรรทัดในแผง ต่อบอร์ด ปุ่มคัดลอกมุมขวา เลข 10"><span class="ok">ได้ 5 บรรทัด <code>BROKER</code> ถึง <code>PREFIX</code> ในคลิปบอร์ด · ภาพคือระบบฟาร์ม PREFIX ของคุณตามระบบที่เปิดอยู่ หลังเปิด Modbus แล้ว <code>PLC_PORT</code> ต้องไม่เป็น 0</span></li>
</ol>
</div>

---

## เตรียมสนาม: เปิด Modbus ให้ reTerminal (ต่อ ขั้น 11–12)

<div class="sg">
<ol class="steps" style="counter-reset:st 10">
<li>ใน <b>BENTO IDE</b> ไฟล์จอ reTerminal ลากเลือกบรรทัด 1–6 (<code>SCENE_IP</code> ถึง <code>PREFIX</code>) ถ้าเคยวางแล้ว เลือก <code>BROKER</code> ถึง <code>PREFIX</code><img src="img/steps/s14/s14-st-prep-11.webp" alt="หกบรรทัดแรกถูกเลือกเป็นแถบสี เลข 11"><span class="ok">ช่วงที่เลือกเป็นแถบสี</span></li>
<li>ใน <b>BENTO IDE</b> กด <b>⌘V</b> (Windows: Ctrl+V) วาง 5 บรรทัดจากขั้น 10<img src="img/steps/s14/s14-st-prep-12.webp" alt="ห้าบรรทัดที่วางทับแล้วในตัวแก้โค้ด เลข 12"><span class="ok">บรรทัด 1 ขึ้นต้น <code>BROKER =</code> และมี <code>PREFIX</code> บรรทัดเดียว · ภาพคือระบบฟาร์ม ของคุณตามระบบที่เปิดอยู่</span></li>
</ol>
</div>

---

<!-- _class: sec -->

<div class="when">0:25 – 1:30 กิจกรรม 1 ถึง 3 (พัก 10 นาทีตอน 1:30) แล้ว 1:40 – 2:20 กิจกรรม 4</div>

# กิจกรรมของวันนี้

<div class="flow"><b>กิจกรรม 1<br>ชื่อและตัวตน</b><i>→</i><b>กิจกรรม 2<br>ต่อใหม่ถอยห่าง</b><i>→</i><b>กิจกรรม 3<br>heartbeat + จอรอด</b><i>→</i><b>กิจกรรม 4<br>ความปลอดภัย</b><i>→</i><b>งานรวม<br>ซ้อม + เหตุขัดข้อง</b></div>

<div class="lead">ไล่จากกิจกรรม 1 ขึ้นไป เพราะกิจกรรมหลังใช้ของจากกิจกรรมก่อน ทุกกิจกรรมเริ่มด้วย ทาย 1 ประโยค แล้วรัน อ่าน แก้ 1 จุด และทำเองกับไฟล์ MVP ติดตรงไหนเรียกโค้ช</div>

<div class="budget"><span>เซฟสำเนาที่รันได้ <b>ก่อนแก้</b></span><span>Eva Kit ผ่าน <b>งานรวมคาบ 5</b> แล้ว</span><span>Scene รุ่นเดียวกับ <b>Demo Day</b></span><span>ก่อนพัก <b>จดว่าผ่านกี่กิจกรรม</b></span></div>

<!-- nopic-ok: หน้าแบ่งช่วงของคาบ เป็นลูกศรลำดับกิจกรรม ไม่มีภาพจับจากจอ -->

---

## กิจกรรม 1 ตั้งชื่ออุปกรณ์ให้ไม่ชนกับใคร

<div class="play" style="grid-template-columns:.9fr 1.1fr">
<div>
<div class="shot"><img src="img/ex/aiot-s10-07-disconnect-frees-id.webp" alt="บอกลาให้ถูกวิธี ชื่อว่างทันทีหลังบอกลา" style="max-height:140px"></div>
<div class="think" style="font-size:.68em"><b>ทำไมชื่อต้องไม่ซ้ำ</b> broker ให้ชื่อละหนึ่งที่ สองบอร์ดใช้ client id เดียวกัน ตัวใหม่เข้ามา ตัวเก่าถูกเตะออก แล้วตัวเก่าต่อใหม่ก็เตะอีกตัว วนไปเรื่อย ๆ ถ้าไม่เรียก <code>mqtt.disconnect()</code> ชื่อเดิมยังถูกจองจนครบ keepalive</div>
<svg viewBox="0 0 1000 260" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:110px" role="img" aria-label="สองบอร์ดใช้ client id เดียวกัน ต่อเข้า broker สลับกัน ตัวใหม่เข้ามาตัวเก่าถูกเตะออก">
<rect x="30" y="20" width="230" height="80" rx="14" fill="#e3f2fd" stroke="#1e88e5" stroke-width="3"/><text x="145" y="70" font-size="22" font-weight="700" fill="#1565c0" text-anchor="middle">id: eva-07</text>
<rect x="30" y="160" width="230" height="80" rx="14" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/><text x="145" y="210" font-size="22" font-weight="700" fill="#e65100" text-anchor="middle">id: eva-07</text>
<rect x="640" y="80" width="230" height="100" rx="16" fill="#ede7f6" stroke="#5e35b1" stroke-width="3"/><text x="755" y="138" font-size="24" font-weight="700" fill="#4527a0" text-anchor="middle">broker</text>
<g stroke-width="6" fill="none">
<g><animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="1;1;0;0;1;1" keyTimes="0;0.45;0.46;0.95;0.96;1"/><path d="M262 60 C 450 60 500 110 638 120" stroke="#2e7d32"/><path d="M262 200 C 450 200 500 150 638 140" stroke="#c62828" stroke-dasharray="10 8"/></g>
<g opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.45;0.46;0.95;0.96;1"/><path d="M262 60 C 450 60 500 110 638 120" stroke="#c62828" stroke-dasharray="10 8"/><path d="M262 200 C 450 200 500 150 638 140" stroke="#2e7d32"/></g>
</g>
</svg>
<div class="credit">ภาพจาก BENTO Emulator <a href="https://ide.bentoedge.com/?example=aiot-s10-07-disconnect-frees-id" target="_blank">aiot-s10-07-disconnect-frees-id</a> กติกาชื่อทวนจากคาบ 11 ภาพหลังใส่บัญชีห้องเรียนที่บรรทัด 21–22</div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทาย:</b> รันตัวอย่างซ้ำทันทีด้วยชื่อเดิม broker จะรับไหม</div>
<div class="goal">ตัวอย่างนี้ต่อ <b>โบรกเกอร์ห้องเรียน</b> ไม่ใช่ Scene เตรียมบัตรบัญชีและรหัส Wi-Fi ของห้อง ดูผลบนจอ Eva Kit</div>
<div class="tip">ทำ 19 ขั้นในหน้าถัดไป ขั้นละหนึ่งคลิก</div>
</div>
</div>

---

## กิจกรรม 1 ตั้งชื่ออุปกรณ์ให้ไม่ชนกับใคร (ต่อ ขั้น 1–2)

<div class="boardcheck" style="background:#fff3e0;border-left:6px solid #ef6c00;border-radius:6px;padding:.1em .5em;margin:.1em 0;font-size:.6em"><b>เช็กก่อนต่อ:</b> จอบอร์ด › BENTO Playground ยังมีโปรแกรมเก่า? ลบก่อน (ถังขยะ › Tap again)</div>

<div class="sg">
<ol class="steps" style="counter-reset:st 0">
<li>ใน <b>BENTO IDE</b> หน้าต่างเลือกบอร์ด คลิกการ์ด <b>PSoC Edge Eval Kit</b><img src="img/steps/s14/s14-st-a1-01.webp" alt="การ์ด PSoC Edge Eval Kit เลข 1"><span class="ok">แถบล่างสุดขึ้นชื่อ PSoC Edge Eval Kit</span></li>
<li>ใน <b>BENTO IDE</b> มุมขวาบน กด <b>Connect</b><img src="img/steps/s14/s14-st-a1-02.webp" alt="ปุ่ม Connect มุมขวาบน เลข 2"><span class="ok">หน้าต่างเลือกพอร์ตของ Chrome</span></li>
</ol>
</div>

---

## กิจกรรม 1 ตั้งชื่ออุปกรณ์ให้ไม่ชนกับใคร (ต่อ ขั้น 3–4)

<div class="sg">
<ol class="steps" style="counter-reset:st 2">
<li>ใน <b>Chrome</b> หน้าต่างเลือกพอร์ต คลิกแถว <b>KitProg3 CMSIS-DAP</b><img src="img/steps/s14/s14-st-a1-03.webp" alt="แถว KitProg3 CMSIS-DAP เลข 3"><span class="ok">แถวถูกเลือก</span></li>
<li>ใน <b>Chrome</b> หน้าต่างเดิม มุมขวาล่าง กด <b>Connect</b><img src="img/steps/s14/s14-st-a1-04.webp" alt="ปุ่ม Connect ในหน้าต่างเลือกพอร์ต เลข 4"><span class="ok">ป้าย <b>Disconnected</b> บนขวาของ IDE หายไป</span></li>
</ol>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ไม่มีแถว KitProg3 ตรวจสาย USB ของบอร์ด</div>

---

## กิจกรรม 1 ตั้งชื่ออุปกรณ์ให้ไม่ชนกับใคร (ต่อ ขั้น 5–6)

<div class="sg">
<ol class="steps" style="counter-reset:st 4">
<li>ใน <b>BENTO IDE</b> เปิดลิงก์ <a href="https://ide.bentoedge.com/?example=aiot-s10-07-disconnect-frees-id" target="_blank"><code>aiot-s10-07-disconnect-frees-id</code></a><img src="img/steps/s14/s14-st-a1-05.webp" alt="การ์ดตัวอย่างใน BENTO IDE เลข 5"><span class="ok">การ์ดตัวอย่างชื่อนี้กลางจอ</span></li>
<li>ใน <b>BENTO IDE</b> ท้ายการ์ด กด <b>Open in Python</b><img src="img/steps/s14/s14-st-a1-06.webp" alt="ปุ่ม Open in Python ท้ายการ์ด เลข 6"><span class="ok">โค้ดอยู่ในแท็บ <b>Python</b></span></li>
</ol>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> IDE ถามว่า <b>แทนที่โค้ดในตัวแก้ไข?</b> กดปุ่มสีม่วง <b>เปิด …</b> (โค้ดเก่าอยู่ใน ประวัติ / History)</div>

---

## กิจกรรม 1 ตั้งชื่ออุปกรณ์ให้ไม่ชนกับใคร (ต่อ ขั้น 7–8)

<div class="sg">
<ol class="steps" style="counter-reset:st 6">
<li>ใน <b>BENTO IDE</b> บรรทัด 21 <code>USERNAME</code> พิมพ์ชื่อผู้ใช้บนบัตร<img src="img/steps/s14/s14-st-a1-07.webp" alt="บรรทัด 21 USERNAME เลข 7"><span class="ok">ชื่ออยู่ในเครื่องหมายคำพูด</span></li>
<li>ใน <b>BENTO IDE</b> บรรทัด 22 <code>PASSWORD</code> พิมพ์รหัสผ่านบนบัตร<img src="img/steps/s14/s14-st-a1-08.webp" alt="บรรทัด 22 PASSWORD เลข 8"><span class="ok">รหัสอยู่ในเครื่องหมายคำพูด</span></li>
</ol>
</div>

---

## กิจกรรม 1 ตั้งชื่ออุปกรณ์ให้ไม่ชนกับใคร (ต่อ ขั้น 9–10)

<div class="sg">
<ol class="steps" style="counter-reset:st 8">
<li>ใน <b>BENTO IDE</b> บรรทัด 24 <code>WIFI_SSID</code> พิมพ์ชื่อ Wi-Fi ของห้อง<img src="img/steps/s14/s14-st-a1-09.webp" alt="บรรทัด 24 WIFI_SSID เลข 9"><span class="ok">ชื่อ Wi-Fi อยู่ในเครื่องหมายคำพูด</span></li>
<li>ใน <b>BENTO IDE</b> บรรทัด 25 <code>WIFI_PASS</code> พิมพ์รหัส Wi-Fi ของห้อง<img src="img/steps/s14/s14-st-a1-10.webp" alt="บรรทัด 25 WIFI_PASS เลข 10"><span class="ok">รหัสอยู่ในเครื่องหมายคำพูด</span></li>
</ol>
</div>

---

## กิจกรรม 1 ตั้งชื่ออุปกรณ์ให้ไม่ชนกับใคร (ต่อ ขั้น 11–12)

<div class="sg">
<ol class="steps" style="counter-reset:st 10">
<li>ใน <b>BENTO IDE</b> แถบซ้ายบน กด <b>Program to Device</b><img src="img/steps/s14/s14-st-a1-11.webp" alt="ปุ่ม Program to Device เลข 11"><span class="ok">ช่อง TERMINAL ด้านล่างมีข้อความวิ่ง</span></li>
<li>ที่จอ <b>Eva Kit</b> รอดูรายการ 5 แถว<img src="img/steps/s14/s14-st-a1-12.webp" alt="รายการ 5 แถวสีเขียว (ภาพจาก Emulator) เลข 12"><span class="ok">ทั้ง 5 แถวเป็นสีเขียว</span></li>
</ol>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> แถว 1 ขึ้น ต่อ broker ไม่ได้: ตรวจ 4 บรรทัดที่พิมพ์ เฟิร์มแวร์ Eva Kit ต้อง 1.13.4 ขึ้นไป บอร์ดที่จับคู่กับ Scene แบบ TLS จะต่อ Scene แทนและไม่ใช้บัญชีนี้</div>

<div class="ifnot"><b>บอร์ดมีปัญหา:</b> กด Run on Emulator แทน Program to Device</div>

<div class="credit">ภาพจอบอร์ดมาจาก BENTO Emulator</div>

---

## กิจกรรม 1 ตั้งชื่ออุปกรณ์ให้ไม่ชนกับใคร (ต่อ ขั้น 13–14)

<div class="sg">
<ol class="steps" style="counter-reset:st 12">
<li>ใน <b>BENTO IDE</b> แถบซ้ายบน กด <b>Program to Device</b> อีกครั้งทันที<img src="img/steps/s14/s14-st-a1-13.webp" alt="ปุ่ม Program to Device เลข 13"><span class="ok">จอ Eva Kit เริ่มรายการใหม่</span></li>
<li>ที่จอ <b>Eva Kit</b> อ่านแถว <b>4) ต่อกลับชื่อเดิม</b><img src="img/steps/s14/s14-st-a1-14.webp" alt="แถว 4 ต่อกลับชื่อเดิม สำเร็จ (ภาพจาก Emulator) เลข 14"><span class="ok"><b>สำเร็จ</b> สีเขียวอีกครั้ง ชื่อเดิมว่างแล้ว</span></li>
</ol>
</div>

<div class="ifnot"><b>บอร์ดมีปัญหา:</b> กด Run on Emulator แทน Program to Device</div>

<div class="credit">ภาพจอบอร์ดมาจาก BENTO Emulator</div>

---

## กิจกรรม 1 ตั้งชื่ออุปกรณ์ให้ไม่ชนกับใคร (ต่อ ขั้น 15–16)

<div class="sg">
<ol class="steps" style="counter-reset:st 14">
<li>ใน <b>BENTO IDE</b> บรรทัด 22 พิมพ์ <code>รหัสผ่านบนบัตร</code> ทับรหัสจริง<img src="img/steps/s14/s14-st-a1-15.webp" alt="บรรทัด 22 คืนเป็นข้อความตัวยึด เลข 15"><span class="ok">ไม่เหลือรหัสผ่านจริง</span></li>
<li>ใน <b>BENTO IDE</b> บรรทัด 25 พิมพ์ <code>&lt;รหัสผ่านของห้องเรียน&gt;</code> ทับรหัส Wi-Fi<img src="img/steps/s14/s14-st-a1-16.webp" alt="บรรทัด 25 คืนเป็นข้อความตัวยึด เลข 16"><span class="ok">ไม่เหลือรหัส Wi-Fi จริง</span></li>
</ol>
</div>

---

## กิจกรรม 1 ตั้งชื่ออุปกรณ์ให้ไม่ชนกับใคร (ต่อ ตารางชื่อ)

<p style="font-size:.8em">จดชื่อ (client id) ของ 3 ชิ้นในสมุด ยาวไม่เกิน 23 ไบต์ ใช้ได้แค่ตัวอักษร ตัวเลข <code>_</code> และ <code>-</code></p>

| ชิ้น | ชื่อของเรา | ดูหรือตั้งที่ไหน |
|---|---|---|
| <span class="dev eva">Eva Kit</span> | … | ชื่อที่จับคู่ ในแผง <b>ต่อบอร์ด</b> ของ Scene (บอร์ดที่จับคู่ต่อด้วย <code>client_id=None</code>) |
| <span class="dev ret">reTerminal</span> | … | ชื่อที่จับคู่ รายการเดียวกัน |
| <span class="dev app">Mobile App</span> | … | แม่แบบสร้างให้: <code>app-&lt;ชื่อบอร์ด&gt;-&lt;เลขสุ่ม&gt;</code> |

<div class="shot"><img src="img/steps/s14/s14-crop-tls-board-list.webp" alt="รายการ บอร์ดที่ต่ออยู่ ใน Scene ชื่อบอร์ดขึ้นตรงนี้ (ที่อยู่ปิดด้วยกล่องทึบ)" style="max-height:130px"></div>
<div class="credit">ภาพจาก BENTO Scene แผงต่อบอร์ด (tls-watch เป็นบอร์ดตัวอย่าง)</div>

---

## กิจกรรม 1 ตั้งชื่ออุปกรณ์ให้ไม่ชนกับใคร (ต่อ ขั้น 17–18)

<div class="sg">
<ol class="steps" style="counter-reset:st 16">
<li>ใน <b>BENTO IDE</b> (เคอร์เซอร์อยู่ในช่องโค้ด) กด <b>⌘F</b> (Windows: Ctrl+F)<img src="img/steps/s14/s14-st-a1-17.webp" alt="ช่องค้นหาใต้โค้ด เลข 17"><span class="ok">ช่องค้นหาใต้โค้ด</span></li>
<li>ใน <b>BENTO IDE</b> ช่องค้นหา พิมพ์ <code>pass</code><img src="img/steps/s14/s14-st-a1-18.webp" alt="ช่องค้นหาพิมพ์ pass เลข 18"><span class="ok">คำที่พบถูกเน้นสี ไม่มีรหัสจริง</span></li>
</ol>
</div>

---

## กิจกรรม 1 ตั้งชื่ออุปกรณ์ให้ไม่ชนกับใคร (ต่อ ขั้น 19)

<div class="sg one">
<ol class="steps" style="counter-reset:st 18">
<li>ใน <b>BENTO IDE</b> ช่องเดิม พิมพ์ <code>ssid</code> แทน<img src="img/steps/s14/s14-st-a1-19.webp" alt="ช่องค้นหาช่องเดิม เลข 19"><span class="ok">ไม่มีชื่อ Wi-Fi จริง</span></li>
</ol>
</div>

<div class="ifnot"><b>ทำขั้น 17–19 กับโค้ดของทุกชิ้น</b> และไม่มีชิ้นไหนส่งเข้า <code>&lt;prefix&gt;sys/</code> เอง</div>

---

## กิจกรรม 1 ตั้งชื่ออุปกรณ์ให้ไม่ชนกับใคร (ต่อ ผ่านเมื่อ)

<div class="boss"><b>ผ่านเมื่อ</b> ตารางชื่อไม่ซ้ำกัน โค้ดไม่มีรหัสผ่าน และบอกเพื่อนได้ว่าทำไมต้องเรียก <code>mqtt.disconnect()</code></div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ต่อติดแล้วหลุดสลับกัน แปลว่า client id ซ้ำ บอร์ดที่จับคู่ต้องต่อด้วย <code>client_id=None</code> ชื่อที่จับคู่ซ้ำเพื่อน ให้จับคู่ใหม่ด้วยเลขโต๊ะตัวเอง<br><b>บอร์ดมีปัญหา:</b> Run on Emulator แล้วอ่านโค้ดของตัวอย่าง บรรทัด 23 <code>CLIENT_ID</code> ตัวเดียวทั้งสองรอบ กับบรรทัด 146 ต่อกลับด้วยชื่อเดิม ภารกิจ <code>meter_comm</code> (มิเตอร์ ID ซ้ำ ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 โดยตัวอย่างคือ <code>hmi-building-scene-basic</code>) ทำในหน้า "ทำภารกิจที่เริ่มด้วยของพัง (สนามของฉัน)"</div>

<div class="dots">

① `mqtt.publish(TOPIC, json.dumps({"round": 3}))` → ส่งหลังบอกลา (บรรทัด 162) แถว 5 ขึ้น OSError ตามคาด (ภาพ ①)
② `CLIENT_ID = USERNAME + "-board"` → ข้อความล่างบอกว่าใช้ client_id เดิมซ้ำสองรอบ (ภาพ ②)

</div>

<div class="shot"><img src="img/steps/s14/s14-crop-disconnect-lower.webp" alt="จอ Emulator ของ aiot-s10-07 แถว 4 ต่อกลับชื่อเดิม แถว 5 OSError ตามคาด เลข ① ที่แถว 5 และเลข ② ที่ข้อความ client_id เดิม" style="max-height:140px"></div>
<div class="credit">ภาพจาก BENTO Emulator ตัวอย่าง aiot-s10-07 ตัดแถว 4–5 เลข ①② ตรงกับโค้ดด้านบน</div>

---

## กิจกรรม 2 ทำให้ Eva Kit ต่อใหม่เองแบบถอยห่าง (reconnect + backoff)

<div class="play">
<div>
<div class="shot"><img src="img/course/s13-backoff-emu.webp" alt="BENTO Emulator รัน aiot-s12-03 ราว 45 วินาที ป้ายสายตอนนี้ offline ครั้งถัดไปรออีก 32000 ms ลองมาแล้ว 4 ครั้ง กราฟขั้นบันได ① Run on Emulator ② ป้ายสามช่อง ③ กราฟ" style="max-height:200px"></div>
<div class="credit">ภาพจาก BENTO IDE (BENTO Emulator) หลังรันราว 45 วินาที เลข ①–③ ในภาพ: ① ปุ่มรันบน Emulator (ทางสำรอง) ② ป้ายสามช่อง ③ กราฟ ตัดเน็ตเองแล้วต่อกลับดู <a href="https://ide.bentoedge.com/?example=aiot-s09-07-disconnect-rejoin" target="_blank">aiot-s09-07-disconnect-rejoin</a></div>

```python
WAIT_MAX = 32000   # ใต้บรรทัด 117 เพดานของเรา
# บรรทัด 127 เพิ่มในดิกต์ L: "wait": 2000
# บรรทัด 256 เปลี่ยน RETRY_MS เป็น L["wait"]
L["wait"] = min(L["wait"] * 2, WAIT_MAX)  # ใต้บรรทัด 258
L["wait"] = 2000   # ใต้บรรทัด 287 ต่อได้แล้วรีเซ็ต
```

<div class="dots">

ตัวอย่าง aiot-s12-03-reconnect-backoff (ไม่ใช่โค้ดในกรอบซ้าย) ที่ป้ายในภาพ:
②  `backoff = min(backoff * 2, BACKOFF_MAX_MS)` → ป้าย ครั้งถัดไปรออีก (ms) คูณสองทุกครั้งที่ต่อไม่ติด จนชนเพดาน (ภาพ ②)
③ `backoff = BACKOFF_START_MS` → ต่อได้แล้วระยะรอเริ่มนับ 2000 ใหม่ กราฟขั้นบันได (ภาพ ③) จึงเริ่มต้นใหม่

</div>

</div>
<div>
<div class="think" style="margin-top:0"><b>ทาย:</b> ต่อไม่ได้เลย ครั้งที่ 7 จะรอกี่ ms</div>
<div class="tip">หน้าถัดไป: ขั้น 1–11 ลองตัวอย่าง ขั้น 12–22 ใส่ 5 บรรทัดในกรอบซ้ายลงไฟล์ของเรา (แก้จากล่างขึ้นบน เลขบรรทัดจึงไม่เลื่อน)</div>
</div>
</div>

---

## กิจกรรม 2 ทำให้ Eva Kit ต่อใหม่เองแบบถอยห่าง (ต่อ ขั้น 1–2)

<div class="sg">
<ol class="steps" style="counter-reset:st 0">
<li>ใน <b>BENTO IDE</b> เปิดลิงก์ <a href="https://ide.bentoedge.com/?example=aiot-s12-03-reconnect-backoff" target="_blank"><code>aiot-s12-03-reconnect-backoff</code></a><img src="img/steps/s14/s14-st-a2-01.webp" alt="การ์ดตัวอย่างใน BENTO IDE เลข 1"><span class="ok">การ์ดตัวอย่างชื่อนี้กลางจอ</span></li>
<li>ใน <b>BENTO IDE</b> ท้ายการ์ด กด <b>Open in Python</b><img src="img/steps/s14/s14-st-a2-02.webp" alt="ปุ่ม Open in Python ท้ายการ์ด เลข 2"><span class="ok">โค้ดอยู่ในแท็บ <b>Python</b></span></li>
</ol>
</div>

---

## กิจกรรม 2 ทำให้ Eva Kit ต่อใหม่เองแบบถอยห่าง (ต่อ ขั้น 3–4)

<div class="sg">
<ol class="steps" style="counter-reset:st 2">
<li>ใน <b>BENTO IDE</b> แถบซ้ายบน กด <b>Program to Device</b><img src="img/steps/s14/s14-st-a2-03.webp" alt="ปุ่ม Program to Device เลข 3"><span class="ok">จอ Eva Kit ขึ้น ถอยห่างแล้วรีเซ็ต (บรรทัด 26–27 ไม่ต้องแก้)</span></li>
<li>ที่จอ <b>Eva Kit</b> อ่านช่อง <b>สายตอนนี้</b><img src="img/steps/s14/s14-st-a2-04.webp" alt="ช่อง สายตอนนี้ offline (ภาพจาก Emulator) เลข 4"><span class="ok"><b>offline</b> เพราะบัญชียังเป็นตัวยึด</span></li>
</ol>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ป้ายขึ้น online แปลว่าใส่บัญชีจริงไว้ หรือบอร์ดจับคู่กับ Scene แบบ TLS อยู่</div>

<div class="ifnot"><b>บอร์ดมีปัญหา:</b> กด Run on Emulator แทน Program to Device</div>

<div class="credit">ภาพจอบอร์ดมาจาก BENTO Emulator</div>

---

## กิจกรรม 2 ทำให้ Eva Kit ต่อใหม่เองแบบถอยห่าง (ต่อ ขั้น 5–6)

<div class="sg">
<ol class="steps" style="counter-reset:st 4">
<li>ที่จอ <b>Eva Kit</b> ดูช่อง <b>ครั้งถัดไปรออีก (ms)</b><img src="img/steps/s14/s14-st-a2-05.webp" alt="ช่อง ครั้งถัดไปรออีก (ภาพจาก Emulator) เลข 5"><span class="ok">2000 แล้ว 4000 แล้ว 8000</span></li>
<li>ที่จอ <b>Eva Kit</b> ดูกราฟด้านล่าง<img src="img/steps/s14/s14-st-a2-06.webp" alt="กราฟขั้นบันได (ภาพจาก Emulator) เลข 6"><span class="ok">เส้นขั้นบันได สูงขึ้นทีละขั้น</span></li>
</ol>
</div>

<div class="credit">ภาพจอบอร์ดมาจาก BENTO Emulator</div>

---

## กิจกรรม 2 ทำให้ Eva Kit ต่อใหม่เองแบบถอยห่าง (ต่อ ขั้น 7–8)

<div class="sg">
<ol class="steps" style="counter-reset:st 6">
<li>ใน <b>BENTO IDE</b> อ่านบรรทัด 189 <code>backoff = min(backoff * 2, BACKOFF_MAX_MS)</code><img src="img/steps/s14/s14-st-a2-07.webp" alt="บรรทัด 189 คูณระยะสองเท่า เลข 7"><span class="ok"><code>backoff * 2</code> คือจุดคูณสอง</span></li>
<li>ใน <b>BENTO IDE</b> อ่านบรรทัด 182 <code>backoff = BACKOFF_START_MS</code><img src="img/steps/s14/s14-st-a2-08.webp" alt="บรรทัด 182 รีเซ็ตระยะ เลข 8"><span class="ok"><code>BACKOFF_START_MS</code> คือจุดรีเซ็ต</span></li>
</ol>
</div>

<div class="dots">

⑦ `backoff = min(backoff * 2, BACKOFF_MAX_MS)` → ช่อง ครั้งถัดไปรออีก คูณสองทุกครั้ง
⑧ `backoff = BACKOFF_START_MS` → ต่อได้แล้วกลับไปเริ่ม 2000

</div>

---

## กิจกรรม 2 ทำให้ Eva Kit ต่อใหม่เองแบบถอยห่าง (ต่อ ขั้น 9–10)

<div class="sg">
<ol class="steps" style="counter-reset:st 8">
<li>ใน <b>BENTO IDE</b> บรรทัด 37 <code>BACKOFF_MAX_MS</code> พิมพ์ <code>8000</code> แทน <code>60000</code><img src="img/steps/s14/s14-st-a2-09.webp" alt="บรรทัด 37 BACKOFF_MAX_MS เลข 9"><span class="ok">บรรทัด 37 เป็น 8000</span></li>
<li>ใน <b>BENTO IDE</b> แถบซ้ายบน กด <b>Program to Device</b> อีกครั้ง<img src="img/steps/s14/s14-st-a2-10.webp" alt="ปุ่ม Program to Device เลข 10"><span class="ok">โปรแกรมเริ่มใหม่</span></li>
</ol>
</div>

<div class="dots">

⑨ `BACKOFF_MAX_MS = 8000` → ⑪ ช่อง ครั้งถัดไปรออีก หยุดที่ 8000

</div>

<div class="ifnot"><b>บอร์ดมีปัญหา:</b> กด Run on Emulator แทน Program to Device</div>

---

## กิจกรรม 2 ทำให้ Eva Kit ต่อใหม่เองแบบถอยห่าง (ต่อ ขั้น 11–12)

<div class="sg">
<ol class="steps" style="counter-reset:st 10">
<li>ที่จอ <b>Eva Kit</b> ดู <b>ครั้งถัดไปรออีก (ms)</b> อีกรอบ<img src="img/steps/s14/s14-st-a2-11.webp" alt="ช่อง ครั้งถัดไปรออีก ก่อนแก้ (ภาพจาก Emulator) เลข 11"><span class="ok">หยุดที่ 8000 (ภาพคือก่อนแก้)</span></li>
<li>ใน <b>BENTO IDE</b> แท็บ <b>Python</b> คลิกในตัวแก้ เลือกทั้งหมดด้วย ⌘A (Windows: Ctrl+A) แล้ววางโค้ดไฟล์ Eva ของ MVP เราทับ<img src="img/steps/s14/s14-st-a2-12.webp" alt="ไฟล์ Eva ของ MVP ในแท็บ Python เลข 12"><span class="ok">เห็นโค้ดของ <code>s11_eva_field_node.py</code></span></li>
</ol>
</div>

<div class="credit">ภาพจอบอร์ดมาจาก BENTO Emulator</div>

---

## กิจกรรม 2 ทำให้ Eva Kit ต่อใหม่เองแบบถอยห่าง (ต่อ ขั้น 13–14)

<div class="sg">
<ol class="steps" style="counter-reset:st 12">
<li>ใน <b>BENTO IDE</b> ใต้บรรทัด <code>if L["on"]:</code> (ราว 287) พิมพ์ <code>L["wait"] = 2000</code><img src="img/steps/s14/s14-st-a2-13.webp" alt="บรรทัด 287 if L on เลข 13"><span class="ok">ย่อหน้าเท่า <code>mqtt.subscribe</code></span></li>
<li>ใน <b>BENTO IDE</b> ใต้ <code>L["try"] = time.ticks_ms()</code> (ราว 258) พิมพ์ <code>L["wait"] = min(L["wait"] * 2, WAIT_MAX)</code><img src="img/steps/s14/s14-st-a2-14.webp" alt="บรรทัด 258 ตั้งเวลาลองใหม่ เลข 14"><span class="ok">ย่อหน้าเท่าบรรทัดบน</span></li>
</ol>
</div>

<div class="dots">

⑬ `L["wait"] = 2000` → ต่อติดแล้ว ครั้งหน้าเริ่มรอ 2 วินาที
⑭ `min(L["wait"] * 2, WAIT_MAX)` → ต่อไม่ติด รอนานขึ้นเท่าตัวจนถึงเพดาน

</div>

---

## กิจกรรม 2 ทำให้ Eva Kit ต่อใหม่เองแบบถอยห่าง (ต่อ ขั้น 15–16)

<div class="sg">
<ol class="steps" style="counter-reset:st 14">
<li>ใน <b>BENTO IDE</b> บรรทัดที่มี <code>&lt; RETRY_MS:</code> (ราว 256) พิมพ์ <code>L["wait"]</code> แทน <code>RETRY_MS</code><img src="img/steps/s14/s14-st-a2-15.webp" alt="บรรทัด 256 เทียบกับ RETRY_MS เลข 15"><span class="ok">บรรทัดเป็น <code>&lt; L["wait"]:</code></span></li>
<li>ใน <b>BENTO IDE</b> ในดิกต์ <code>L</code> ก่อน <code>}</code> (ราว 127) พิมพ์ <code>, "wait": 2000</code><img src="img/steps/s14/s14-st-a2-16.webp" alt="บรรทัด 127 ท้ายดิกต์ L เลข 16"><span class="ok">ดิกต์ <code>L</code> มีคีย์ <code>wait</code></span></li>
</ol>
</div>

<div class="dots">

⑮ `L["wait"]` → จอ SIM นานขึ้นทีละเท่าก่อนลองใหม่
⑯ `"wait": 2000` → ค่ารอครั้งแรกหลังรัน

</div>

---

## กิจกรรม 2 ทำให้ Eva Kit ต่อใหม่เองแบบถอยห่าง (ต่อ ขั้น 17–18)

<div class="sg">
<ol class="steps" style="counter-reset:st 16">
<li>ใน <b>BENTO IDE</b> ใต้ <code>RETRY_MS = 10000</code> (ราว 117) พิมพ์ <code>WAIT_MAX = 32000</code><img src="img/steps/s14/s14-st-a2-17.webp" alt="บรรทัด 117 RETRY_MS เลข 17"><span class="ok">เพดานของเรา</span></li>
<li>ใน <b>BENTO IDE</b> แถบซ้ายบน กด <b>Program to Device</b><img src="img/steps/s14/s14-st-a2-18.webp" alt="ปุ่ม Program to Device เลข 18"><span class="ok">จอ Eva Kit ป้ายมุมขวาบน <b>LIVE</b></span></li>
</ol>
</div>

<div class="dots">

⑰ `WAIT_MAX = 32000` → เพดานที่เราเลือก บอกเหตุผลให้โค้ชได้

</div>

<div class="ifnot"><b>บอร์ดมีปัญหา:</b> กด Run on Emulator แทน Program to Device</div>

---

## กิจกรรม 2 ทำให้ Eva Kit ต่อใหม่เองแบบถอยห่าง (ต่อ ขั้น 19–20)

<div class="sg">
<ol class="steps" style="counter-reset:st 18">
<li>ใน <b>BENTO Scene</b> ปิดแอป (<b>⌘Q</b> หรือปุ่มปิดหน้าต่าง)<img src="img/steps/s14/s14-st-a2-19.webp" alt="ปุ่มปิดหน้าต่าง BENTO Scene มุมขวาบน เลข 19"><span class="ok">หน้าต่าง Scene หายไป</span></li>
<li>ที่จอ <b>Eva Kit</b> รอ 30 วินาที ดูป้ายมุมขวาบน<img src="img/steps/s14/s14-st-a2-20.webp" alt="ป้าย SIM บนจอ Eva (ภาพจาก Emulator) เลข 20"><span class="ok"><b>SIM</b> สีเหลือง บอกว่าไม่ได้ต่อ</span></li>
</ol>
</div>

<div class="credit">ภาพจอบอร์ดมาจาก BENTO Emulator</div>

---

## กิจกรรม 2 ทำให้ Eva Kit ต่อใหม่เองแบบถอยห่าง (ต่อ ขั้น 21–22)

<div class="sg">
<ol class="steps" style="counter-reset:st 20">
<li>ใน <b>Finder</b> (Windows: เมนู Start) ดับเบิลคลิก <b>BENTO Scene</b> เพื่อเปิดกลับ<img src="img/steps/s14/s14-st-a2-21.webp" alt="แถว BENTO Scene ใน Finder โฟลเดอร์ Applications เลข 21"><span class="ok">ระบบเดิมของเรา</span></li>
<li>ที่จอ <b>Eva Kit</b> รอโดยไม่แตะอะไร<img src="img/steps/s14/s14-st-a2-22.webp" alt="ป้ายมุมขวาบนของจอ Eva (ภาพจาก Emulator ตอน LIVE) เลข 22"><span class="ok">ป้ายกลับเป็น <b>LIVE</b> เอง (ภาพจาก BENTO Emulator)</span></li>
</ol>
</div>

---

## กิจกรรม 2 ทำให้ Eva Kit ต่อใหม่เองแบบถอยห่าง (ต่อ ผ่านเมื่อ)

<div class="see"><b>ควรเห็น</b> 2000 → 4000 → 8000 ไต่ขึ้นเอง หลังแก้ขั้น 9 เลขหยุดที่ 8000</div>
<div class="boss"><b>ผ่านเมื่อ</b> บอกได้ว่าไฟล์ของเราคูณระยะที่บรรทัดไหน รีเซ็ตที่ไหน และเพดานเท่าไรเพราะอะไร</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> เลขค้างที่เพดานแม้ต่อได้แล้ว แปลว่าลืมขั้น 13 จอค้าง SIM ตลอด แปลว่าไฟล์ยังไม่มี 5 บรรทัดจาก Scene (คาบ 11) เลขบรรทัดอาจเลื่อนตามไฟล์เรา ให้ยึดข้อความในบรรทัด</div>

<div class="shot"><img src="img/course/s13-backoff-plain.webp" alt="จอ Emulator ของ aiot-s12-03 ตอน offline รออีก 32000 ms ก่อนแก้เพดาน" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO Emulator ก่อนแก้เพดาน</div>

---

## กิจกรรม 3 ส่ง heartbeat และทำให้จอรอดเน็ตหลุด

<div class="play">
<div>
<div class="shot"><img src="img/course/s13-offline-emu.webp" alt="BENTO Emulator รัน aiot-s12-05 ค่าที่กำลังเฝ้าดู 25 สไลเดอร์ลากเพื่อเปลี่ยนค่า ป้าย net offline ส่งไม่ออก 9 ① Run on Emulator ② ค่าและสไลเดอร์ ③ net และส่งไม่ออก" style="max-height:330px"></div>
<div class="credit">ภาพจาก BENTO IDE (BENTO Emulator) เลข ①–③ ในภาพ: ① ปุ่มรันบน Emulator (ทางสำรอง) ② สไลเดอร์ ③ ป้าย net ในภาพตั้ง BROKER เป็นชื่อที่ต่อไม่ได้เพื่อให้เห็นออฟไลน์ ป้ายสถานะลิงก์แบบเต็มดู <a href="https://ide.bentoedge.com/?example=aiot-s09-06-link-panel-hmi" target="_blank">aiot-s09-06-link-panel-hmi</a></div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทาย:</b> เน็ตหลุดแล้ว สไลเดอร์ยังลากได้ไหม</div>
<div class="tip">หน้าถัดไป: ขั้น 1–11 สองตัวอย่าง แล้วใส่ timer สองตัวในไฟล์ของเรา ขั้น 12–16 ดูตอนเน็ตหลุดจริง</div>
</div>
</div>

---

## กิจกรรม 3 ส่ง heartbeat และทำให้จอรอดเน็ตหลุด (ต่อ ขั้น 1–2)

<div class="sg">
<ol class="steps" style="counter-reset:st 0">
<li>ใน <b>BENTO IDE</b> เปิดลิงก์ <a href="https://ide.bentoedge.com/?example=aiot-s12-05-hmi-survives-offline" target="_blank"><code>aiot-s12-05-hmi-survives-offline</code></a><img src="img/steps/s14/s14-st-a3-01.webp" alt="การ์ดตัวอย่างใน BENTO IDE เลข 1"><span class="ok">การ์ดตัวอย่างชื่อนี้กลางจอ</span></li>
<li>ใน <b>BENTO IDE</b> ท้ายการ์ด กด <b>Open in Python</b><img src="img/steps/s14/s14-st-a3-02.webp" alt="ปุ่ม Open in Python ท้ายการ์ด เลข 2"><span class="ok">โค้ดอยู่ในแท็บ <b>Python</b></span></li>
</ol>
</div>

---

## กิจกรรม 3 ส่ง heartbeat และทำให้จอรอดเน็ตหลุด (ต่อ ขั้น 3–4)

<div class="sg">
<ol class="steps" style="counter-reset:st 2">
<li>ใน <b>BENTO IDE</b> แถบซ้ายบน กด <b>Program to Device</b><img src="img/steps/s14/s14-st-a3-03.webp" alt="ปุ่ม Program to Device เลข 3"><span class="ok">จอ Eva Kit มีสไลเดอร์ (บรรทัด 31–32 ไม่ต้องแก้)</span></li>
<li>ที่จอ <b>Eva Kit</b> ลากสไลเดอร์<img src="img/steps/s14/s14-st-a3-04.webp" alt="สไลเดอร์และค่าที่กำลังเฝ้าดู (ภาพจาก Emulator) เลข 4"><span class="ok"><b>ค่าที่กำลังเฝ้าดู</b> เปลี่ยนตาม</span></li>
</ol>
</div>

<div class="ifnot"><b>บอร์ดมีปัญหา:</b> กด Run on Emulator แทน Program to Device</div>

<div class="credit">ภาพจอบอร์ดมาจาก BENTO Emulator</div>

---

## กิจกรรม 3 ส่ง heartbeat และทำให้จอรอดเน็ตหลุด (ต่อ ขั้น 5–6)

<div class="sg">
<ol class="steps" style="counter-reset:st 4">
<li>ที่จอ <b>Eva Kit</b> อ่านป้ายแดงด้านขวา<img src="img/steps/s14/s14-st-a3-05.webp" alt="ป้าย net offline และ ส่งไม่ออก (ภาพจาก Emulator) เลข 5"><span class="ok"><b>net: offline</b> และ <b>ส่งไม่ออก</b> ไต่ขึ้น</span></li>
<li>ใน <b>BENTO IDE</b> อ่านบรรทัด 47 <code>SEND_EVERY_MS</code><img src="img/steps/s14/s14-st-a3-06.webp" alt="บรรทัด 47 SEND_EVERY_MS เลข 6"><span class="ok">ส่งทุก 3000 ms</span></li>
</ol>
</div>

<div class="dots">

⑤ `l_net.text("net: offline")` → ป้าย net: offline สีแดง
⑥ `SEND_EVERY_MS` → ตัวนับ ส่งไม่ออก ไต่ขึ้นตามคาบนี้

</div>

<div class="credit">ภาพจอบอร์ดมาจาก BENTO Emulator</div>

---

## กิจกรรม 3 ส่ง heartbeat และทำให้จอรอดเน็ตหลุด (ต่อ ขั้น 7–8)

<div class="sg">
<ol class="steps" style="counter-reset:st 6">
<li>ใน <b>BENTO IDE</b> เปิดลิงก์ <a href="https://ide.bentoedge.com/?example=aiot-s12-04-heartbeat-and-alert" target="_blank"><code>aiot-s12-04-heartbeat-and-alert</code></a><img src="img/steps/s14/s14-st-a3-07.webp" alt="การ์ดตัวอย่างใน BENTO IDE เลข 7"><span class="ok">การ์ดตัวอย่างชื่อนี้กลางจอ</span></li>
<li>ใน <b>BENTO IDE</b> ท้ายการ์ด กด <b>Open in Python</b><img src="img/steps/s14/s14-st-a3-08.webp" alt="ปุ่ม Open in Python ท้ายการ์ด เลข 8"><span class="ok">โค้ดอยู่ในแท็บ <b>Python</b></span></li>
</ol>
</div>

---

## กิจกรรม 3 ส่ง heartbeat และทำให้จอรอดเน็ตหลุด (ต่อ ขั้น 9–10)

<div class="sg">
<ol class="steps" style="counter-reset:st 8">
<li>ใน <b>BENTO IDE</b> แถบซ้ายบน กด <b>Program to Device</b><img src="img/steps/s14/s14-st-a3-09.webp" alt="ปุ่ม Program to Device เลข 9"><span class="ok">จอ Eva Kit มีกราฟกับเส้นแดง (ไฟล์นี้ไม่ต่อเน็ต)</span></li>
<li>ที่จอ <b>Eva Kit</b> ดูตัวนับ <b>beat</b> และ <b>alert</b><img src="img/steps/s14/s14-st-a3-10.webp" alt="ตัวนับ beat และ alert (ภาพจาก Emulator) เลข 10"><span class="ok">beat นับตามเวลา alert นับเมื่อข้ามเส้นแดง</span></li>
</ol>
</div>

<div class="ifnot"><b>บอร์ดมีปัญหา:</b> กด Run on Emulator แทน Program to Device</div>

<div class="credit">ภาพจอบอร์ดมาจาก BENTO Emulator</div>

---

## กิจกรรม 3 ส่ง heartbeat และทำให้จอรอดเน็ตหลุด (ต่อ ขั้น 11–12)

<div class="sg">
<ol class="steps" style="counter-reset:st 10">
<li>ใน <b>BENTO IDE</b> อ่านบรรทัด 22 <code>HEARTBEAT_MS</code><img src="img/steps/s14/s14-st-a3-11.webp" alt="บรรทัด 22 HEARTBEAT_MS เลข 11"><span class="ok">timer ของ heartbeat แยกจาก <code>ALERT_GAP_MS</code></span></li>
<li>ใน<b>เบราว์เซอร์</b> เปิด <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s12-mobile-app/app-template/app.js#L42" target="_blank"><code>app.js</code></a> อ่านบรรทัด 42 <code>STALE_S</code><img src="img/steps/s14/s14-st-a3-12.webp" alt="บรรทัด 42 STALE_S ในไฟล์ app.js เลข 12"><span class="ok">ค่าเดิม 15 ต้องมากกว่าคาบส่งของ Eva (เปลี่ยนคาบส่ง แก้ค่านี้ในแอปของเราด้วย)</span></li>
</ol>
</div>

<div class="dots">

⑪ `HEARTBEAT_MS` → ตัวนับ beat เพิ่มตามนาฬิกา ไม่รอให้ค่าเปลี่ยน

</div>

---

## กิจกรรม 3 ส่ง heartbeat และทำให้จอรอดเน็ตหลุด (ต่อ ขั้น 13–14)

<div class="sg">
<ol class="steps" style="counter-reset:st 12">
<li>ที่บอร์ด <b>Eva Kit</b> ดึงสาย USB ออก<img src="img/steps/s14/s14-st-a3-13.webp" alt="สาย USB ที่ช่อง KITPROG3 ของบอร์ด Eva Kit เลข 13"><span class="ok">จอ Eva Kit ดับ</span></li>
<li>ที่เราเตอร์ที่<b>บอร์ด</b>ต่ออยู่ ถอดปลั๊ก<img src="img/steps/s14/s14-st-a3-14.webp" alt="แอปขึ้น หลุด กำลังต่อใหม่ หลังเครือข่ายดับ (เราเตอร์ไม่อยู่ในภาพ) เลข 14"><span class="ok">เครือข่ายของกลุ่มดับ</span></li>
</ol>
</div>

---

## กิจกรรม 3 ส่ง heartbeat และทำให้จอรอดเน็ตหลุด (ต่อ ขั้น 15–16)

<div class="sg">
<ol class="steps" style="counter-reset:st 14">
<li>ที่จอ <b>reTerminal</b> แตะหน้าจอ ดูข้อความข้างตัวเลข<img src="img/steps/s14/s14-st-a3-15.webp" alt="ข้อความ Eva ข้อมูลขาด (ภาพจาก Emulator) เลข 15"><span class="ok">จอยังแตะได้ ขึ้น <b>Eva: ข้อมูลขาด</b></span></li>
<li>ใน<b>แอป</b>บนโน้ตบุ๊กหรือมือถือ ดูใต้เกจ<img src="img/steps/s14/s14-st-a3-16.webp" alt="ข้อความขาดการติดต่อใต้เกจ เลข 16"><span class="ok"><b>ขาดการติดต่อ … (ค่าเก่า)</b> สีจาง</span></li>
</ol>
</div>

<div class="credit">ภาพจอบอร์ดมาจาก BENTO Emulator</div>

---

## กิจกรรม 3 ส่ง heartbeat และทำให้จอรอดเน็ตหลุด (ต่อ ทำเองและผ่านเมื่อ)

<div class="goal"><b>ทำเอง:</b> ในไฟล์ Eva ของ MVP ให้ heartbeat (ส่งตามรอบเวลา) กับ alert (ส่งตอนสถานะเปลี่ยน มีช่วงเว้น) ใช้ timer คนละตัว แบบขั้น 11</div>

<div class="see"><b>ควรเห็น</b> จอไม่ค้าง ตัวนับไต่ขึ้นทุก 3 วินาที เส้นเขียวอยู่ที่พื้น</div>
<div class="boss"><b>ผ่านเมื่อ</b> ชี้ได้ว่า heartbeat กับ alert ใช้ timer คนละตัว และบอกได้ว่าค่าที่ค้างขึ้นข้อความอะไร</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ป้าย net ขึ้น online แปลว่าใส่บัญชีจริงไว้ ยังไม่เคยจับคู่ reTerminal: ดูคาบ 6 กิจกรรม 1 ขั้น 2 ใน Eva Kit ไม่มี <code>machine.WDT</code> ให้เก็บเวลารอบล่าสุดของลูปเอง</div>

<div class="shot"><img src="img/steps/s14/s14-crop-offline-counter.webp" alt="จอ Emulator ของ aiot-s12-05 สไลเดอร์ยังลากได้ ป้าย net: offline และตัวนับส่งไม่ออก" style="max-height:170px"></div>
<div class="credit">ภาพจาก BENTO Emulator</div>

---

## จอแย่ vs จอดี: เน็ตหลุดแล้วจอค้างเงียบ กับจอที่บอกสถานะ

<div class="duo">
<figure><img src="img/steps/s14/s14-pvg-poor.webp" alt="จอ Emulator ฉากของ aiot-s12-05 ก่อนมีป้ายออฟไลน์ ตัวเลขค้างนิ่งเหมือนยังสด กรอบ ① ครอบทั้งจอ" style="max-height:260px"><figcaption style="font-size:.6em"><b>ก่อน</b> จอค้างเงียบ: ฉากของ <code>aiot-s12-05-hmi-survives-offline</code> ก่อนมีป้ายออฟไลน์ ตัวเลขดูเหมือนยังสด กรอบ ① คือทั้งจอ (ภาพนี้เป็นสำเนาที่แก้ในตัวแก้ไขเท่านั้น ตัดป้าย net ตัวนับ "ส่งไม่ออก" และจุดกับป้าย MQTT ออก ตัวอย่างที่ส่งมอบไม่ถูกแก้)</figcaption></figure>
<figure><img src="img/steps/s14/s14-pvg-good.webp" alt="จอ Emulator ของ aiot-s12-05 ป้าย net: offline สีแดง และตัวนับ ส่งไม่ออก กรอบ ① ครอบทั้งจอ" style="max-height:260px"><figcaption style="font-size:.6em"><b>หลัง</b> จอรอด บอกสถานะ: <code>aiot-s12-05-hmi-survives-offline</code> มีป้าย <b>net: offline</b> สีแดงและตัวนับ "ส่งไม่ออก" บอกคนหน้างานว่าตัวเลขบนจอไม่สดแล้ว (<code>aiot-s12-03-reconnect-backoff</code> สอนการรอต่อใหม่ต่อจากนี้) กรอบ ① คือทั้งจอ</figcaption></figure>
</div>

<div class="think"><b>อันไหนที่โรงงาน/SME ยอมจ่าย เพราะอะไร</b> คุยกับเพื่อนข้างตัว 1 นาที แล้วตอบเป็นประโยคเดียว จากนั้นดูจอ MVP ของเราว่าตอนนี้อยู่ฝั่งไหน</div>

<div class="goal"><b>ลองคิดต่อ (ข้อสันนิษฐาน ไม่ใช่ข้อเท็จจริง):</b> หน้างานไม่ต้องเรียกช่างเมื่อเราเตอร์รีบูต. เห็นด้วยไหม เพราะอะไร</div>

<div class="credit">ภาพจาก BENTO Emulator สีเทาคือปกติ ใช้สีเฉพาะตอนผิดปกติ ป้ายแดงจึงเห็นได้ทันที</div>

---

## มูลค่าของจอ: จอที่ไม่ค้างเงียบตอนข้อมูลขาด

<div class="cols">
<div class="c55">
<div class="think"><b>มูลค่าของจอ</b> คนที่มองจอนี้คือหัวหน้ากะในโรงงานแช่เย็นของ SME ที่ต้องตัดสินใจว่าจะเดินไปดูตู้หรือรอ จอที่ขึ้น "-19 °C ค้าง 2 นาที" และ "net: offline" ช่วยประหยัดเวลาเดินไปตรวจโดยไม่จำเป็น กันการตัดสินใจผิดจากค่าเก่า และบอกได้ว่าควรหยุดงานหรือเรียกช่างเมื่อใด จอที่โชว์ค่าเก่าเหมือนค่าสดทำให้เชื่อตัวเลขผิดโดยไม่รู้ตัว</div>
<div class="goal"><b>ทำ:</b> เขียน 1 ประโยค ใครมองจอของทีมเรา (ตำแหน่ง) ในธุรกิจแบบไหน และจอที่บอกว่าข้อมูลขาดช่วยเขาประหยัดอะไร: เวลา การตัดสินใจผิด หรือการหยุดงาน ถ้าจะใส่ตัวเลข ให้เขียนว่า "สมมติ" ตรงตัวเลขนั้น</div>
</div>
<div>
<div class="shot"><img src="img/steps/s14/s14-pvg-good.webp" alt="จอ Emulator ของ aiot-s12-05 ป้าย net: offline สีแดง และตัวนับ ส่งไม่ออก" style="max-height:260px"></div>
</div>
</div>

---

## LVGL ขั้น 11 ต่อ: ภาพกับหน่วยความจำ

<div class="cols">
<div class="c45">
<svg viewBox="0 0 460 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:300px;background:#fff;border-radius:10px" role="img" aria-label="ไอคอนในตัวส่งแค่ชื่อ ภาพ 24 คูณ 24 จุดใช้ 1152 ไบต์ ภาพ 128 คูณ 128 จุดใช้ 32768 ไบต์">
<text x="230" y="30" font-size="17" font-weight="700" fill="#263238" text-anchor="middle">ภาพ RGB565: กว้าง × สูง × 2 ไบต์</text>
<rect x="24" y="70" width="48" height="48" rx="6" fill="#eceff1" stroke="#90a4ae" stroke-width="2"/><path d="M36 96 l8 8 l16 -18" stroke="#78909c" stroke-width="5" fill="none"/>
<text x="48" y="146" font-size="14" fill="#37474f" text-anchor="middle">"check"</text><text x="48" y="168" font-size="13" fill="#546e7a" text-anchor="middle">ส่งแค่ชื่อ</text>
<rect x="110" y="94" width="24" height="24" fill="#ffb74d"/>
<text x="122" y="146" font-size="14" fill="#37474f" text-anchor="middle">24×24</text><text x="122" y="168" font-size="13" fill="#e65100" text-anchor="middle">1,152 ไบต์</text>
<rect x="180" y="60" width="128" height="128" fill="#ef6c00" opacity=".85"/>
<text x="244" y="214" font-size="14" fill="#37474f" text-anchor="middle">128×128</text><text x="244" y="236" font-size="13" fill="#c62828" text-anchor="middle">32,768 ไบต์</text>
<text x="380" y="120" font-size="38" font-weight="700" fill="#c62828" text-anchor="middle">×28</text>
<text x="380" y="148" font-size="13" fill="#546e7a" text-anchor="middle">ของภาพ 24×24</text>
<text x="230" y="280" font-size="15" fill="#1b5e20" text-anchor="middle" font-weight="700">สร้างภาพครั้งเดียวนอกลูป แล้วเปลี่ยนแค่ไอคอนกับสี</text>
<text x="230" y="306" font-size="14" fill="#37474f" text-anchor="middle">ไม่สร้างภาพใหม่ทุกรอบลูป</text>
</svg>
<div class="credit">แผนภาพของคอร์ส ตัวเลขคำนวณจาก 2 ไบต์ต่อจุด ไอคอนในตัวมีชื่อตามหัวไฟล์ ui-image</div>
<div class="shot"><img src="img/steps/s14/s14-crop-ui-image-menu2.webp" alt="เมนูตัวอย่าง ui-image มีเลข ① ที่ปุ่ม 7.Status Icons และเลข ② ที่ปุ่ม 4.Switch Icons" style="max-height:130px"></div>
<div class="credit">ภาพจาก BENTO Emulator ตัวอย่าง ui-image</div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทาย:</b> ป้ายสถานะเน็ตบนจอ ควรสร้างภาพใหม่ทุกครั้งที่สถานะเปลี่ยน หรือใช้ภาพเดิม</div>

```python
net_icon = ui.Image("check", x=24, y=8, color=0x9AA3AF)  # สร้างครั้งเดียว
# เมื่อเน็ตหลุด เปลี่ยนภาพเดิม
net_icon.icon("cross")
net_icon.color(0xE5484D)
```

<div class="dots">

① `icon_name = "check" if ok else "cross"` → แตะ 7.Status Icons เห็น check กับ cross (ภาพ ①)
② `img.icon(name)` → แตะ 4.Switch Icons ภาพเดียวเปลี่ยนไอคอน (ภาพ ②)

</div>

<div class="no" style="font-size:.66em">โมดูล <code>ui</code> ไม่มี style ไม่มีการเลือกฟอนต์ และไม่มี lv timer ภาพที่ใช้ได้คือไอคอนในตัวกับภาพ RGB565 ของเราเอง</div>
</div>
</div>

---

## LVGL ขั้น 11 ต่อ: ภาพกับหน่วยความจำ (ต่อ ขั้น 1–2)

<div class="sg">
<ol class="steps" style="counter-reset:st 0">
<li>ใน <b>BENTO IDE</b> เปิดลิงก์ <a href="https://ide.bentoedge.com/?example=ui-image" target="_blank"><code>ui-image</code></a><img src="img/steps/s14/s14-st-ui-01.webp" alt="การ์ดตัวอย่างใน BENTO IDE เลข 1"><span class="ok">การ์ดตัวอย่างชื่อนี้กลางจอ</span></li>
<li>ใน <b>BENTO IDE</b> ท้ายการ์ด กด <b>Open in Python</b><img src="img/steps/s14/s14-st-ui-02.webp" alt="ปุ่ม Open in Python ท้ายการ์ด เลข 2"><span class="ok">โค้ดอยู่ในแท็บ <b>Python</b></span></li>
</ol>
</div>

<div class="ifnot">IDE ให้เลือกบอร์ด: คลิกการ์ด <b>PSoC Edge Eval Kit</b></div>

---

## LVGL ขั้น 11 ต่อ: ภาพกับหน่วยความจำ (ต่อ ขั้น 3–4)

<div class="sg">
<ol class="steps" style="counter-reset:st 2">
<li>ใน <b>BENTO IDE</b> แถบซ้ายบน กด <b>Program to Device</b><img src="img/steps/s14/s14-st-ui-03.webp" alt="ปุ่ม Program to Device เลข 3"><span class="ok">จอ Eva Kit ขึ้นเมนู <b>Image Examples</b></span></li>
<li>ที่จอ <b>Eva Kit</b> แตะ <b>7.Status Icons</b><img src="img/steps/s14/s14-st-ui-04.webp" alt="ปุ่ม 7.Status Icons (ภาพจาก Emulator) เลข 4"><span class="ok">ไอคอน check กับ cross</span></li>
</ol>
</div>

<div class="ifnot"><b>บอร์ดมีปัญหา:</b> กด Run on Emulator แทน Program to Device</div>

<div class="credit">ภาพจอบอร์ดมาจาก BENTO Emulator</div>

---

## LVGL ขั้น 11 ต่อ: ภาพกับหน่วยความจำ (ต่อ ขั้น 5–6)

<div class="sg">
<ol class="steps" style="counter-reset:st 4">
<li>ที่จอ <b>Eva Kit</b> มุมล่างซ้าย แตะ <b>&lt; Menu</b><img src="img/steps/s14/s14-st-ui-05.webp" alt="ปุ่ม Menu (ภาพจาก Emulator) เลข 5"><span class="ok">กลับเมนู</span></li>
<li>ที่จอ <b>Eva Kit</b> แตะ <b>4.Switch Icons</b><img src="img/steps/s14/s14-st-ui-06.webp" alt="ปุ่ม 4.Switch Icons (ภาพจาก Emulator) เลข 6"><span class="ok">ภาพเดียว ไอคอนเปลี่ยนไปเรื่อย ๆ</span></li>
</ol>
</div>

<div class="dots">

④ `icon_name = "check" if ok else "cross"` → จอ 7.Status Icons เห็น check กับ cross
⑥ `img.icon(name)` → ภาพใบเดิมเปลี่ยนไอคอน ไม่สร้างใหม่

</div>

<div class="credit">ภาพจอบอร์ดมาจาก BENTO Emulator</div>

---

## LVGL ขั้น 11 ต่อ: ภาพกับหน่วยความจำ (ต่อ ขั้น 7–8)

<div class="sg">
<ol class="steps" style="counter-reset:st 6">
<li>ใน <b>BENTO IDE</b> เปิดลิงก์ <a href="https://ide.bentoedge.com/?example=aiot-widget-picture" target="_blank"><code>aiot-widget-picture</code></a><img src="img/steps/s14/s14-st-ui-07.webp" alt="การ์ดตัวอย่างใน BENTO IDE เลข 7"><span class="ok">การ์ดตัวอย่างชื่อนี้กลางจอ</span></li>
<li>ใน <b>BENTO IDE</b> ท้ายการ์ด กด <b>Open in Python</b><img src="img/steps/s14/s14-st-ui-08.webp" alt="ปุ่ม Open in Python ท้ายการ์ด เลข 8"><span class="ok">โค้ดอยู่ในแท็บ <b>Python</b></span></li>
</ol>
</div>

---

## LVGL ขั้น 11 ต่อ: ภาพกับหน่วยความจำ (ต่อ ขั้น 9)

<div class="sg one">
<ol class="steps" style="counter-reset:st 8">
<li>ใน <b>BENTO IDE</b> แถบซ้ายบน กด <b>Program to Device</b><img src="img/steps/s14/s14-st-ui-09.webp" alt="ปุ่ม Program to Device เลข 9"><span class="ok">สามภาพ: อยู่นิ่ง หมุน ย่อขยาย</span></li>
</ol>
</div>

<div class="ifnot"><b>บอร์ดมีปัญหา:</b> กด Run on Emulator แทน Program to Device</div>

---

## LVGL ขั้น 11 ต่อ: ภาพกับหน่วยความจำ (ต่อ ลองคิด)

<div class="tip"><b>จด 1 ข้อ:</b> <code>ui.Picture</code> ทำอะไรได้ที่ <code>ui.Image</code> ทำไม่ได้</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ไม่มีภาพเลย แปลว่าชื่อไอคอนสะกดผิด ชื่อที่มีจริงอยู่ที่หัวไฟล์ <code>ui-image</code> บรรทัด 11–13</div>

<div class="shot"><img src="img/ex/wref-picture.webp" alt="จอ Emulator ภาพสามใบ ใบซ้ายอยู่นิ่ง ใบกลางหมุน ใบขวาย่อขยาย" style="max-height:300px"></div>
<div class="credit">ภาพจาก BENTO Emulator</div>

---

## รับทราบ ไม่เท่ากับ แก้

<div class="think"><b>ทาย:</b> กดรับทราบแล้ว ปุ่มโล่จะหายแดงไหม</div>

<div class="shot"><img src="img/guide/bs_sec_alert.webp" alt="แถบเตือนใบรับรองของ VT-1 หมดอายุ ปุ่มรับทราบ" style="max-height:200px"></div>
<div class="goal">ปุ่มรับทราบปิดแถบหรือเสียงได้ แต่<b>สถานะเตือนต้องอยู่จนเหตุหายจริง</b> จอของเราใช้หลักเดียวกัน</div>
<div class="credit">ภาพจาก BENTO Scene ทำที่ Scene อย่างเดียว ไม่ใช้บอร์ด 6 ขั้นในหน้าถัดไป</div>

---

## รับทราบ ไม่เท่ากับ แก้ (ต่อ ขั้น 1–2)

<div class="sg">
<ol class="steps" style="counter-reset:st 0">
<li>ใน <b>BENTO Scene</b> แถบบน กด <b>เปลี่ยนระบบ</b><img src="img/steps/s14/s14-st-ack-01.webp" alt="ปุ่ม เปลี่ยนระบบ เลข 1"><span class="ok">รายการระบบ</span></li>
<li>ใน <b>BENTO Scene</b> รายการระบบ คลิก <b>ถังน้ำเล็ก</b><img src="img/steps/s14/s14-st-ack-02.webp" alt="รายการ ถังน้ำเล็ก เลข 2"><span class="ok">ฉากถังน้ำเล็ก</span></li>
</ol>
</div>

---

## รับทราบ ไม่เท่ากับ แก้ (ต่อ ขั้น 3–4)

<div class="sg">
<ol class="steps" style="counter-reset:st 2">
<li>ใน <b>BENTO Scene</b> แถบบน กด <b>แผงช่าง</b><img src="img/steps/s14/s14-st-ack-03.webp" alt="ปุ่ม แผงช่าง เลข 3"><span class="ok">แผง <b>เหตุขัดข้อง</b> ขวาล่าง</span></li>
<li>ใน <b>BENTO Scene</b> แผง <b>เหตุขัดข้อง</b> กด <b>ใบรับรองดิจิทัลของ VT-1 หมดอายุ</b><img src="img/steps/s14/s14-st-ack-04.webp" alt="ปุ่ม ใบรับรองดิจิทัลของ VT-1 หมดอายุ เลข 4"><span class="ok">แถบเตือนเหนือภาพ</span></li>
</ol>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ไม่มีปุ่มใบรับรอง แปลว่ายังไม่ได้เลือก ถังน้ำเล็ก หรือยังไม่ได้เปิดแผงช่าง</div>

---

## รับทราบ ไม่เท่ากับ แก้ (ต่อ ขั้น 5–6)

<div class="sg">
<ol class="steps" style="counter-reset:st 4">
<li>ใน <b>BENTO Scene</b> ท้ายแถบเตือน กด <b>รับทราบ</b><img src="img/steps/s14/s14-st-ack-05.webp" alt="ปุ่ม รับทราบ ท้ายแถบเตือน เลข 5"><span class="ok">แถบเตือนหาย</span></li>
<li>ใน <b>BENTO Scene</b> แถวใต้แถบบน กดปุ่มโล่ข้าง <b>PLC</b><img src="img/steps/s14/s14-st-ack-06.webp" alt="ปุ่มโล่ 1 อันตราย และแผงความน่าเชื่อถือ เลข 6"><span class="ok">โล่ยังแดง <b>1 อันตราย</b> แผงความน่าเชื่อถือเปิดขวา</span></li>
</ol>
</div>

<div class="goal"><b>ควรเห็น</b> แถบหายแล้ว แต่โล่ยังแดง เพราะเหตุยังไม่หาย</div>

---

## กิจกรรม 4 ปิดช่องทางให้ปลอดภัย 4 ชั้น

<div class="think"><b>ทาย:</b> เข้ารหัสช่องแล้ว คนที่ได้กุญแจของจอ reTerminal ไปจะสั่งอะไรได้บ้าง</div>

<div class="goal">4 ชั้น: ① MQTTs (ขั้น 1–21) ② ใครอ่าน ใครสั่ง (ตาราง) ③ แผงความปลอดภัย (หน้า รับทราบ ทำแล้ว) ④ ตรวจ 13 ข้อ</div>
<div class="tip">ทาง A: Eva Kit ต้องจับคู่กับ Scene <b>หลัง</b>เปิด TLS (คาบ 5 งานรวม) เฟิร์มแวร์ Eva Kit 1.13.2 ขึ้นไป</div>

<div class="shot"><img src="img/steps/s14/s14-crop-tls-board-mark.webp" alt="ป้าย TLS ข้างชื่อบอร์ดในแผงต่อบอร์ด (ที่อยู่ปิดด้วยกล่องทึบ)" style="max-height:170px"></div>
<div class="credit">ภาพจาก BENTO Scene เป้าของวันนี้: ป้าย TLS ข้างชื่อบอร์ด</div>

---

## กิจกรรม 4 ปิดช่องทางให้ปลอดภัย 4 ชั้น (ต่อ ขั้น 1–2)

<div class="sg">
<ol class="steps" style="counter-reset:st 0">
<li>ใน <b>BENTO Scene</b> มุมขวาบน กด <b>ตั้งค่า</b><img src="img/steps/s14/s14-st-a4-01.webp" alt="ปุ่ม ตั้งค่า มุมขวาบนของ Scene เลข 1"><span class="ok">หน้าต่าง <b>ตั้งค่า</b></span></li>
<li>ใน <b>BENTO Scene</b> เมนูซ้ายของหน้าต่าง กด <b>ความปลอดภัย</b><img src="img/steps/s14/s14-st-a4-02.webp" alt="เมนู ความปลอดภัย ใต้ การเชื่อมต่อ เลข 2"><span class="ok">หน้า <b>ความปลอดภัย</b></span></li>
</ol>
</div>

---

## กิจกรรม 4 ปิดช่องทางให้ปลอดภัย 4 ชั้น (ต่อ ขั้น 3–4)

<div class="sg">
<ol class="steps" style="counter-reset:st 2">
<li>ใน <b>BENTO Scene</b> เลื่อนลงถึง <b>โหมด TLS ของโบรกเกอร์</b> เลือก <b>TLS ฝั่งโบรกเกอร์</b><img src="img/steps/s14/s14-st-a4-03.webp" alt="ตัวเลือก TLS ฝั่งโบรกเกอร์ เลข 3"><span class="ok">วงกลมหน้าตัวเลือกถูกเลือก</span></li>
<li>ใน <b>BENTO Scene</b> ใต้กรอบโหมด กด <b>บันทึกและเริ่มโบรกเกอร์ใหม่</b><img src="img/steps/s14/s14-st-a4-04.webp" alt="ปุ่ม บันทึกและเริ่มโบรกเกอร์ใหม่ เลข 4"><span class="ok">หัวข้อ <b>สถานะ TLS</b> แถว <b>ตอนนี้</b> เป็น เปิด TLS</span></li>
</ol>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ไม่มีกลุ่มโหมด TLS ให้เลื่อนลงใต้กลุ่ม การเชื่อมต่อ</div>

---

## กิจกรรม 4 ปิดช่องทางให้ปลอดภัย 4 ชั้น (ต่อ ขั้น 5–6)

<div class="sg">
<ol class="steps" style="counter-reset:st 4">
<li>ใน <b>BENTO Scene</b> มุมขวาของหน้าต่าง กด <b>✕</b><img src="img/steps/s14/s14-st-a4-05.webp" alt="ปุ่มกากบาทปิดหน้าต่างตั้งค่า เลข 5"><span class="ok">กลับมาหน้าระบบ</span></li>
<li>ใน<b>เบราว์เซอร์</b> เปิด <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s05-mqtt-mqtts/examples/s05_scene_tls_publish.py" target="_blank"><code>s05_scene_tls_publish.py</code></a> กดไอคอน <b>Copy raw file</b><img src="img/steps/s14/s14-st-a4-06.webp" alt="ไอคอน Copy raw file ข้างปุ่ม Raw เลข 6"><span class="ok">โค้ดอยู่ในคลิปบอร์ด</span></li>
</ol>
</div>

<div class="warn" style="font-size:.62em"><b>ทาง B</b> ใช้ CE ตั้งค่าคาบ 5 แล้ว: ทำขั้น 18–21 แทนขั้น 6–17</div>

---

## กิจกรรม 4 ปิดช่องทางให้ปลอดภัย 4 ชั้น (ต่อ ขั้น 7–8)

<div class="sg">
<ol class="steps" style="counter-reset:st 6">
<li>ใน <b>BENTO IDE</b> แท็บ <b>Python</b> คลิกกลางโค้ด<img src="img/steps/s14/s14-st-a4-07.webp" alt="ช่องโค้ดในแท็บ Python เลข 7"><span class="ok">เคอร์เซอร์กะพริบ</span></li>
<li>ใน <b>BENTO IDE</b> กด <b>⌘A</b> (Windows: Ctrl+A)<img src="img/steps/s14/s14-st-a4-08.webp" alt="โค้ดเก่าถูกเลือกทั้งหมดเป็นแถบสี เลข 8"><span class="ok">โค้ดเก่าถูกเลือกทั้งหมด</span></li>
</ol>
</div>

<div class="ifnot">โค้ดเก่าอยากเก็บ: บันทึกก่อนวาง (Download .py)</div>

---

## กิจกรรม 4 ปิดช่องทางให้ปลอดภัย 4 ชั้น (ต่อ ขั้น 9–10)

<div class="sg">
<ol class="steps" style="counter-reset:st 8">
<li>ใน <b>BENTO IDE</b> กด <b>⌘V</b> (Windows: Ctrl+V)<img src="img/steps/s14/s14-st-a4-09.webp" alt="ไฟล์ s05 หลังวาง เลข 9"><span class="ok">บรรทัด 1 ขึ้นต้น <code># s05_scene_tls_publish.py</code></span></li>
<li>ใน <b>BENTO Scene</b> แผง <b>ต่อบอร์ด</b> กด <b>วิธีต่อบอร์ดใหม่</b><img src="img/steps/s14/s14-st-a4-10.webp" alt="หัวข้อ วิธีต่อบอร์ดใหม่ ในแผง ต่อบอร์ด (IP ปิดไว้) เลข 10"><span class="ok">แผงกางออก เห็น IP เครื่องนี้ · ถ้าจอคุณมีป้าย <b>MQTT เปิดเฉพาะเครื่องนี้</b> บอร์ดจะต่อไม่ได้ ให้กด <b>ตั้งค่าความปลอดภัย</b> ในป้าย เปิดให้บอร์ดในเครือข่ายต่อ แล้วจับคู่ใหม่ (คาบ 11 กิจกรรม 2)</span></li>
</ol>
</div>

---

## กิจกรรม 4 ปิดช่องทางให้ปลอดภัย 4 ชั้น (ต่อ ขั้น 11–12)

<div class="sg">
<ol class="steps" style="counter-reset:st 10">
<li>ใน <b>BENTO Scene</b> ใต้ <b>IP เครื่องนี้</b> กดไอคอนคัดลอก<img src="img/steps/s14/s14-st-a4-11.webp" alt="ไอคอนคัดลอกข้าง IP เครื่องนี้ (IP ปิดไว้) เลข 11"><span class="ok">ได้ IP เครื่องนี้ในคลิปบอร์ด</span></li>
<li>ใน <b>BENTO IDE</b> บรรทัด 37 <code>SCENE_IP</code> คลิกระหว่าง <code>""</code><img src="img/steps/s14/s14-st-a4-12.webp" alt="บรรทัด 37 SCENE_IP เลข 12"><span class="ok">เคอร์เซอร์อยู่ระหว่างเครื่องหมายคำพูด</span></li>
</ol>
</div>

---

## กิจกรรม 4 ปิดช่องทางให้ปลอดภัย 4 ชั้น (ต่อ ขั้น 13–14)

<div class="sg">
<ol class="steps" style="counter-reset:st 12">
<li>ใน <b>BENTO IDE</b> กด <b>⌘V</b> (Windows: Ctrl+V)<img src="img/steps/s14/s14-st-a4-13.webp" alt="บรรทัด 37 ที่จะวาง IP เลข 13"><span class="ok">IP อยู่ในเครื่องหมายคำพูด</span></li>
<li>ใน <b>BENTO IDE</b> บรรทัด 40 <code>DESK</code> พิมพ์เลขโต๊ะ 2 หลักแทน <code>00</code><img src="img/steps/s14/s14-st-a4-14.webp" alt="บรรทัด 40 DESK เลข 14"><span class="ok">ตรงกับชื่อที่จับคู่ <code>eva-&lt;เลขโต๊ะ&gt;</code></span></li>
</ol>
</div>

---

## กิจกรรม 4 ปิดช่องทางให้ปลอดภัย 4 ชั้น (ต่อ ขั้น 15–16)

<div class="sg">
<ol class="steps" style="counter-reset:st 14">
<li>ใน <b>BENTO IDE</b> แถบซ้ายบน กด <b>Program to Device</b><img src="img/steps/s14/s14-st-a4-15.webp" alt="ปุ่ม Program to Device เลข 15"><span class="ok">จอ Eva Kit เริ่มทำงาน</span></li>
<li>ที่จอ <b>Eva Kit</b> อ่านป้ายและบรรทัดสถานะ<img src="img/steps/s14/s14-st-a4-16.webp" alt="จอ Eva Kit ป้าย LIVE และพอร์ต TLS เลข 16"><span class="ok"><b>LIVE</b> และ <b>พอร์ต … - TLS</b> (เลขพอร์ตในภาพเป็นของเครื่องทดสอบ ของคุณอาจต่างกัน)</span></li>
</ol>
</div>

<div class="ifnot"><b>บอร์ดมีปัญหา:</b> จับคู่บอร์ดของเพื่อนดูผลด้วยกัน (จอจำลองต่อ TLS ไม่ได้)</div>

---

## กิจกรรม 4 ปิดช่องทางให้ปลอดภัย 4 ชั้น (ต่อ ขั้น 17)

<div class="sg one">
<ol class="steps" style="counter-reset:st 16">
<li>ใน <b>BENTO Scene</b> แผง <b>ต่อบอร์ด</b> ดูรายการบอร์ดที่ต่ออยู่<img src="img/steps/s14/s14-st-a4-17.webp" alt="ป้าย TLS ข้างชื่อบอร์ดตัวอย่าง เลข 17"><span class="ok">ป้าย <b>TLS</b> ข้างชื่อบอร์ดของเรา</span></li>
</ol>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ไม่มีป้าย TLS แปลว่าจับคู่ก่อนเปิดโหมด TLS ให้ถอนสิทธิ์แล้วจับคู่ใหม่ (คาบ 11 กิจกรรม 2)</div>

---

## กิจกรรม 4 ปิดช่องทางให้ปลอดภัย 4 ชั้น (ต่อ ขั้น 18–19)

<div class="sg">
<ol class="steps" style="counter-reset:st 17">
<li>ใน <b>BENTO IDE</b> เปิดลิงก์ <a href="https://ide.bentoedge.com/?example=aiot-s11-07-real-reading-over-tls&board=ifx.psoc_edge_e84.eval_epc2" target="_blank"><code>aiot-s11-07-real-reading-over-tls</code></a><img src="img/steps/s14/s14-st-a4-18.webp" alt="การ์ดตัวอย่างใน BENTO IDE เลข 18"><span class="ok">การ์ดตัวอย่างชื่อนี้กลางจอ</span></li>
<li>ใน <b>BENTO IDE</b> ท้ายการ์ด กด <b>Open in Python</b><img src="img/steps/s14/s14-st-a4-19.webp" alt="ปุ่ม Open in Python ท้ายการ์ด เลข 19"><span class="ok">โค้ดอยู่ในแท็บ <b>Python</b></span></li>
</ol>
</div>

<div class="tip"><b>ทาง B</b> (ใช้ CE): ขั้น 18–21 แทนขั้น 6–17</div>

---

## กิจกรรม 4 ปิดช่องทางให้ปลอดภัย 4 ชั้น (ต่อ ขั้น 20–21)

<div class="sg">
<ol class="steps" style="counter-reset:st 19">
<li>ใน <b>BENTO IDE</b> แถบซ้ายบน กด <b>Program to Device</b><img src="img/steps/s14/s14-st-a4-20.webp" alt="ปุ่ม Program to Device เลข 20"><span class="ok">จอ Eva Kit เริ่มทำงาน (ต้องตั้งค่าคาบ 5 ทาง B แล้ว)</span></li>
<li>ที่จอ <b>Eva Kit</b> อ่านป้ายสถานะ<img src="img/steps/s14/s14-st-a4-21.webp" alt="ป้ายสถานะของ aiot-s11-07 (ภาพจาก Emulator) เลข 21"><span class="ok"><b>ช่องเข้ารหัสพร้อม</b> (ภาพคือตอนยังไม่ตั้งค่า)</span></li>
</ol>
</div>

<div class="dots">

㉑ `lbl_tls.text("ช่องเข้ารหัสพร้อม - " + tesaiot.device_id())` → ข้อความบนจอ Eva Kit ว่าช่องเข้ารหัสแล้ว

</div>

<div class="ifnot"><b>บอร์ดมีปัญหา:</b> กด Run on Emulator แทน Program to Device</div>

<div class="credit">ภาพจอบอร์ดมาจาก BENTO Emulator</div>

---

## กิจกรรม 4 ปิดช่องทางให้ปลอดภัย 4 ชั้น (ต่อ ผ่านเมื่อ)

<div class="boss"><b>ผ่านเมื่อ</b> ตารางครบ 4 แถว ผลตรวจ 13 ข้อ: ข้อที่ตัวอย่างเดิมผ่าน ไฟล์ของเราต้องยังผ่าน (ถ้าวางไฟล์ link ของคาบ 11 ไว้ ไม่นับข้อ 2 และ 5) ใต้ข้อ 7 ไม่มีบรรทัด "มีรหัสผ่าน โทเคน หรือกุญแจอยู่ในโค้ด" (<code>username=</code> กับ <code>password=</code> ขึ้นได้ ตัวอย่าง Scene ก็ขึ้น) มีบล็อก <code># SECURITY:</code> และบอกได้ว่าป้ายเข้ารหัสสองแบบมาจากไหน</div>

<div class="dots">

① `# SECURITY:` → ข้อ 8 มองหาบล็อกนี้และข้อความของระบบที่เปิดอยู่ ขาด = FAIL (ภาพ ① จาก Scene รุ่นก่อน)

</div>

<div class="ifnot"><b>บอร์ดมีปัญหา:</b> Run on Emulator กับ <code>aiot-s11-07-real-reading-over-tls</code> แล้วอ่านบรรทัด 99–107</div>

<div class="shot"><img src="img/steps/s14/s14-crop-check-sec.webp" alt="รายงานตรวจ BENTO App ข้อ 7 PASS และข้อ 8 FAIL มีเลข ① ที่ข้อ 8" style="max-height:230px"></div>
<div class="credit">ภาพจากรายงานตรวจของ BENTO Scene</div>

---

## ① MQTTs บน Eva Kit เท่านั้น ② ใครอ่าน ใครสั่ง

<div class="cols">
<div class="c45">
<div class="duo">
<figure><img src="img/ex/aiot-s11-07-real-reading-over-tls.webp" alt="ค่าจริงส่งแบบเข้ารหัส"><figcaption>ทาง B <a href="https://ide.bentoedge.com/?example=aiot-s11-07-real-reading-over-tls&board=ifx.psoc_edge_e84.eval_epc2" target="_blank"><code>aiot-s11-07-real-reading-over-tls</code></a></figcaption></figure>
<figure><img src="img/ex/aiot-s11-05-wait-for-connected.webp" alt="connect คืนค่าก่อนต่อเสร็จ"><figcaption>รอ <code>is_connected</code> ก่อนเชื่อ</figcaption></figure>
</div>
<p style="font-size:.7em">ทาง A <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s05-mqtt-mqtts/examples/s05_scene_tls_publish.py" target="_blank"><code>s05_scene_tls_publish.py</code></a> ส่งเข้าพอร์ต TLS ของ Scene<br>reTerminal 2.3.3 ขึ้นไปจับคู่แล้วต่อ TLS ได้ ก่อน 2.3.3 ใช้ MQTT ธรรมดา: สาธิต MQTTs ของ Eva แยกช่วง แล้วรันทั้งชุดตอนโหมด TLS ปิด<br><b>เฟิร์มแวร์ Eva Kit:</b> พอร์ต TLS ของ Scene ที่จับคู่ (ทาง A) ใช้ 1.13.2 ขึ้นไป โบรกเกอร์ห้องเรียน TLS พอร์ต 8886 ใช้ 1.13.4 ขึ้นไป</p>
<div class="credit">ภาพจาก BENTO Emulator</div>
</div>
</div>

---

## ① MQTTs บน Eva Kit เท่านั้น ② ใครอ่าน ใครสั่ง (ต่อ กรอกตาราง)

<div class="cols">
<div>

<p style="font-size:.7em;margin:0 0 .2em"><b>กรอกเอง</b> แถวแรกเป็นตัวอย่าง ใช้ <b>กติกาของคอร์ส</b>: ให้สิทธิ์เท่าที่ชิ้นนั้นต้องใช้</p>

| ชิ้น | อ่านอะไร | สั่งอะไรได้ |
|---|---|---|
| <span class="dev eva">Eva Kit</span> | คำสั่งของตัวเอง 1 topic | ส่งค่าและ heartbeat |
| <span class="dev ret">reTerminal</span> | … | … |
| <span class="dev app">Mobile App</span> | … | … |
| <span class="dev scene">Scene</span> | … | … |

<div class="warn">ถ้าทุกชิ้นใช้กุญแจเดียวกัน กุญแจรั่วครั้งเดียวก็สั่งได้ทุกอย่าง มือถือทางสะพานอ่านอย่างเดียว คำสั่งรับทราบส่งจากแอปโหมด scene บนโน้ตบุ๊ก Scene หรือจากจอ reTerminal</div>
<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> Eva ต่อ TLS ไม่ติด ทาง A ดูว่าโหมด TLS ยังเปิดและจับคู่กับระบบที่เปิดอยู่ ทาง B รันไฟล์ตั้งค่าคาบ 5 ใหม่ แล้วรอ <code>is_connected</code></div>

</div>
</div>

<div class="shot"><img src="img/steps/s14/s14-crop-ack-button.webp" alt="จอที่อ่านเป็นหลัก มีปุ่มเดียวที่สั่งได้คือ รับทราบเตือน" style="max-height:100px"></div>
<div class="credit">ภาพจาก BENTO Emulator จอ hmi-elder-care-scene-basic ตัดเฉพาะปุ่มรับทราบเตือน</div>

---

## ④ ตรวจ 13 ข้อ เฉพาะข้อที่เปลี่ยน

<div class="play">
<div>
<div class="duo">
<figure><img src="img/steps/s14/s14-crop-check-rows.webp" alt="รายงานรอบแรก มีเลข ① ที่ข้อ 2 FAIL และเลข ② ที่ข้อ 8 FAIL ส่วนข้อ 7 PASS"><figcaption>รอบแรก: FAIL 5 ข้อ พร้อมบรรทัดที่พบ </figcaption></figure>
<figure><img src="img/guide/hmi_check_fixed.webp" alt="รายงานหลังแก้ข้อ 1 และ 5 เป็น PASS"><figcaption>หลังแก้ข้อ 1 กับ 5: PASS แล้ว เหลือ 2 6 8</figcaption></figure>
</div>
<div class="credit">ภาพจาก BENTO Scene รุ่นก่อน คู่มือ BENTO Scene ตอนที่ 21</div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทาย:</b> แก้โค้ดวันนี้แล้ว ข้อไหนในรายงานจะเปลี่ยนผล</div>
<div class="see"><b>ต้องเป็นแบบนี้</b> ข้อที่ตัวอย่างเดิมผ่าน ไฟล์ของเราต้องยังผ่าน (ถ้าวางไฟล์ link ของคาบ 11 ไว้ ไม่นับข้อ 2 และ 5) ไม่มีรหัสผ่านในโค้ด (ข้อ 7 ขึ้นไม่ผ่านได้ ถ้าเหตุผลมีแค่ <code>username=</code> กับ <code>password=</code>) และมีบล็อก <code># SECURITY:</code> ข้อ 10–13 ดูตอนรันจริง ทำที่ Scene กับ IDE อย่างเดียว ไม่ใช้บอร์ด</div>
</div>
</div>

<div class="dots">

① `PREFIX + "<หัวข้อ>"` → ข้อ 2 FAIL หัวข้ออ่านจากโค้ดไม่ได้ (ภาพ ①)
② `# SECURITY:` → ข้อ 8 FAIL ไม่มีบรรทัดนี้ (ภาพ ②)

</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ข้อ 2 FAIL แปลว่า topic ไม่ใช่ PREFIX + topic ที่ระบบมี หรือเปิดระบบผิดก่อนตรวจ หาปุ่ม Download .py ไม่เจอ อยู่ทางขวาของ Program to Device ถ้าแถบแคบเหลือแต่ไอคอนลูกศรลง</div>

---

## ④ ตรวจ 13 ข้อ เฉพาะข้อที่เปลี่ยน (ต่อ ขั้น 1–2)

<div class="sg">
<ol class="steps" style="counter-reset:st 0">
<li>ใน <b>BENTO IDE</b> แท็บ <b>Python</b> วางโค้ดจอ reTerminal ของเรา<img src="img/steps/s14/s14-st-c13-01.webp" alt="ไฟล์จอ reTerminal ในแท็บ Python เลข 1"><span class="ok">โค้ดจอของเราเต็มช่อง</span></li>
<li>ใน <b>BENTO IDE</b> ทางขวาของ Program to Device กด <b>Download .py</b><img src="img/steps/s14/s14-st-c13-02.webp" alt="ปุ่ม Download .py เลข 2"><span class="ok">ได้ไฟล์ <code>main.py</code></span></li>
</ol>
</div>

<div class="ifnot">แถบแคบ: ปุ่มเหลือแต่ไอคอนลูกศรลง ชี้เมาส์แล้วขึ้น ดาวน์โหลดไฟล์ที่เปิดอยู่</div>

---

## ④ ตรวจ 13 ข้อ เฉพาะข้อที่เปลี่ยน (ต่อ ขั้น 3–4)

<div class="sg">
<ol class="steps" style="counter-reset:st 2">
<li>ใน <b>BENTO Scene</b> แถบบน กด <b>ไฟล์</b><img src="img/steps/s14/s14-st-c13-03.webp" alt="ปุ่ม ไฟล์ บนแถบบน เลข 3"><span class="ok">เมนูเปิดลง (เปิดระบบของสายเราไว้ก่อน)</span></li>
<li>ใน <b>BENTO Scene</b> เมนู <b>ไฟล์</b> กด <b>ตรวจ BENTO App ตามมาตรฐาน…</b><img src="img/steps/s14/s14-st-c13-04.webp" alt="เมนู ตรวจ BENTO App ตามมาตรฐาน ในเมนู ไฟล์ เลข 4"><span class="ok">หน้าต่างเลือกไฟล์</span></li>
</ol>
</div>

---

## ④ ตรวจ 13 ข้อ เฉพาะข้อที่เปลี่ยน (ต่อ ขั้น 5–6)

<div class="sg">
<ol class="steps" style="counter-reset:st 4">
<li>ใน <b>BENTO Scene</b> หน้าต่างเลือกไฟล์ ดับเบิลคลิก <code>main.py</code><img src="img/steps/s14/s14-st-c13-05.webp" alt="เลือก main.py ในหน้าต่างเลือกไฟล์ หัวรายงานขึ้นชื่อ main.py เลข 5"><span class="ok">รายงานขึ้น ชื่อไฟล์อยู่หัวรายงาน</span></li>
<li>ใน <b>BENTO Scene</b> รายงาน อ่านแถว <b>FAIL</b> ทีละข้อ<img src="img/steps/s14/s14-st-c13-06.webp" alt="แถว FAIL ในรายงาน เลข 6"><span class="ok">ใต้ข้อที่ FAIL บอกบรรทัดที่พบ</span></li>
</ol>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ข้อ 2 FAIL แปลว่า topic ไม่ใช่ PREFIX + topic ของระบบ หรือเปิดระบบผิดก่อนตรวจ</div>

---

## ④ ตรวจ 13 ข้อ เฉพาะข้อที่เปลี่ยน (ต่อ ขั้น 7–8)

<div class="sg">
<ol class="steps" style="counter-reset:st 6">
<li>ใน <b>BENTO IDE</b> แก้ 1 ข้อตามที่รายงานบอก<img src="img/steps/s14/s14-st-c13-07.webp" alt="ช่องโค้ดที่จะแก้ เลข 7"><span class="ok">ข้อ 8 ต้องมีบล็อก <code># SECURITY:</code> ถ้ารายงานบอกว่าขาดข้อ ให้คัดลอกข้อความหลังคำว่า "ไม่ตรงคำต่อคำ:" มาใส่ในบล็อก ทั้งไทยและอังกฤษ (เปลี่ยนภาษาของ Scene แล้วตรวจซ้ำ จะเห็นอีกภาษา) บรรทัดแรกของข้อขึ้นต้นด้วย <code># -</code> บรรทัดถัดไปและข้อความอังกฤษขึ้นต้นด้วย <code>#</code> แล้วเว้น 3 ช่อง แต่ละบรรทัดไม่เกิน 72 ตัวอักษร</span></li>
<li>ใน <b>BENTO IDE</b> กด <b>Download .py</b> อีกครั้ง<img src="img/steps/s14/s14-st-c13-08.webp" alt="ปุ่ม Download .py อีกครั้ง เลข 8"><span class="ok">ได้ไฟล์ใหม่</span></li>
</ol>
</div>

<div class="dots">

⑦ `# SECURITY:` → ครบทุกข้อความทั้งไทยและอังกฤษ ข้อ 8 จึงผ่าน
⑦ `PREFIX + "<หัวข้อ>"` → ข้อ 2 อ่านหัวข้อได้

</div>

---

## ④ ตรวจ 13 ข้อ เฉพาะข้อที่เปลี่ยน (ต่อ ขั้น 9–10)

<div class="sg">
<ol class="steps" style="counter-reset:st 8">
<li>ใน <b>BENTO Scene</b> หน้ารายงาน กด <b>ตรวจอีกไฟล์</b><img src="img/steps/s14/s14-st-c13-09.webp" alt="ปุ่ม ตรวจอีกไฟล์ ท้ายรายงาน เลข 9"><span class="ok">หน้าต่างเลือกไฟล์</span></li>
<li>ใน <b>BENTO Scene</b> หน้าต่างเลือกไฟล์ ดับเบิลคลิกไฟล์ใหม่<img src="img/steps/s14/s14-st-c13-10.webp" alt="เลือกไฟล์ใหม่ รายงานรอบใหม่ข้อ 8 เป็น PASS เลข 10"><span class="ok">ข้อที่แก้เป็น <b>PASS</b></span></li>
</ol>
</div>

---

## ผสมจริง + จำลอง และโบรกเกอร์ห้องเรียน: รู้ว่าค่ามาจากไหน

<div class="cols">
<div>
<div class="quest"><b class="lv">ผสมจริง + จำลอง</b> บอร์ดจริงที่เงียบไป ไม่ทำให้ Scene กลับไปใช้ค่าจำลองเอง<br><b>เตรียม:</b> ทำขั้น C ของหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/HYBRID_th.md" target="_blank">ผสมจริง + จำลอง</a> ให้ Eva Kit ส่งค่าแทนอุปกรณ์ แล้วทำ 4 ขั้นถัดไป</div>
</div>
<div class="c40">
<div class="shot"><img src="img/steps/s11/s11-live-4-mqtt-source-column.webp" alt="แผงข้อความ MQTT ใน Scene คอลัมน์ ที่มา แยกแถว บอร์ด กับ Scene (จำลอง) เลข ① ถึง ③" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO Scene ที่ใช้ Emulator แทนบอร์ด คอลัมน์ ที่มา แยกแถวจากบอร์ดกับแถวที่ Scene สร้างเอง</div>
</div>
</div>

---

## ผสมจริง + จำลอง และโบรกเกอร์ห้องเรียน: รู้ว่าค่ามาจากไหน (ต่อ ขั้น 1–2)

<div class="sg">
<ol class="steps" style="counter-reset:st 0">
<li>ใน <b>BENTO Scene</b> แผง <b>บอร์ดจริงแทนอุปกรณ์</b> กด <b>ใช้ค่าจากบอร์ด</b> ที่แถวของเรา<img src="img/steps/s14/s14-st-mix-01.webp" alt="ปุ่ม ใช้ค่าจากบอร์ด ที่แถว soil1 เลข 1"><span class="ok"><b>บอร์ดส่งค่าแล้ว 1 ค่า</b> ใต้ชื่อค่าที่สลับ (ภาพคือแถว soil1 ของฟาร์ม ก่อนกด)</span></li>
<li>ที่บอร์ด <b>Eva Kit</b> ดึงสาย USB ออก<img src="img/steps/s14/s14-st-mix-02.webp" alt="สาย USB ที่ช่อง KITPROG3 ของบอร์ด Eva Kit เลข 2"><span class="ok">บอร์ดหยุดส่ง</span></li>
</ol>
</div>

<div class="ifnot"><b>บอร์ดมีปัญหา:</b> เทียบกับตัวนับ ส่งไม่ออก ของ <code>aiot-s12-05-hmi-survives-offline</code> ด้วย Run on Emulator</div>

---

## ผสมจริง + จำลอง และโบรกเกอร์ห้องเรียน: รู้ว่าค่ามาจากไหน (ต่อ ขั้น 3–4)

<div class="sg">
<ol class="steps" style="counter-reset:st 2">
<li>ใน <b>BENTO Scene</b> รอ 1 นาที ดูตัวนับใต้ <b>บอร์ดจริงแทนอุปกรณ์</b><img src="img/steps/s14/s14-st-mix-03.webp" alt="ตัวนับ จำลอง รอบอร์ด รับจากบอร์ดแล้ว เลข 3"><span class="ok">ยังเป็น <b>รับจากบอร์ดแล้ว</b> เกจค้างค่าเดิม</span></li>
<li>ใน <b>BENTO Scene</b> แถวเดิม กด <b>กลับไปให้ Scene จำลอง</b><img src="img/steps/s14/s14-st-mix-04.webp" alt="ปุ่ม กลับไปให้ Scene จำลอง เลข 4"><span class="ok">ป้ายกลับเป็น <b>จำลอง</b></span></li>
</ol>
</div>

<div class="goal"><b>ตอบ:</b> จอยังดูเหมือนสด จะรู้ได้อย่างไรว่าบอร์ดหายไปแล้ว บันทึก 1 บรรทัด: เวลาที่หยุด ป้ายที่เห็น วิธีรู้ (เวลาข้อความล่าสุด หรือ heartbeat)</div>

---

## ผสมจริง + จำลอง และโบรกเกอร์ห้องเรียน: รู้ว่าค่ามาจากไหน (ต่อ โบรกเกอร์ห้องเรียน)

<div class="cols">
<div>
<div class="quest" style="font-size:.7em"><b class="lv">โบรกเกอร์ห้องเรียน</b> ไม่รับคนไม่ระบุตัว ต้องมีรหัสผ่าน และถ้าบัญชีเดียวมีเกิน 5 การเชื่อมต่อ จะถูกตัดตัวใหม่<br><b>ทำ:</b> อ่านตารางอาการต่อไม่ได้ในลิงก์ด้านล่าง เลือก 2 อาการมาเขียนว่าจะเตือนผู้ใช้อย่างไร<br><b>ผ่านเมื่อ:</b> มี 2 อาการพร้อมข้อความเตือนที่คนทั่วไปเข้าใจ</div>
</div>
<div class="c40">
<div class="tip" style="font-size:.62em">ทางหลักของโบรกเกอร์ห้องเรียนคือ TLS พอร์ต <code>8886</code> (ใบรับรองสาธารณะ ไม่ต้องติดตั้งไฟล์) ใช้ได้กับ Eva Kit เฟิร์มแวร์ 1.13.4 ขึ้นไป reTerminal โมดูล MQTT และเฟิร์มแวร์ที่เก่ากว่าใช้พอร์ต <code>1884</code> (ไม่เข้ารหัส) โค้ชบอกค่าที่ใช้ <code>mosquitto</code> และ Python (paho 2) ใช้ได้ทั้งสองพอร์ต MQTT Explorer ให้ใช้ทางจับคู่กับ Scene ตามเดิม หน้าเว็บใช้ <code>wss</code> <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/CLASS_BROKER_th.md" target="_blank">ค่าที่ต้องใช้ topic และเมื่อต่อไม่ได้</a> ขั้นเต็มของผสมจริง <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/HYBRID_th.md" target="_blank">ผสมจริง + จำลอง</a></div>
</div>
</div>

<div class="shot"><img src="img/steps/s14/s14-crop-broker-mode.webp" alt="กลุ่ม การเชื่อมต่อ ในหน้าความปลอดภัยของ Scene 0.6.9 โหมดโบรกเกอร์ ไม่รับผู้เชื่อมต่อที่ไม่มีรหัสจากเครือข่าย" style="max-height:130px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 หน้าความปลอดภัย โหมดโบรกเกอร์ของ Scene เครื่องที่ถ่ายภาพ เป็นตัวแทนให้ดูว่าโบรกเกอร์เลือกรับใคร ไม่ใช่โบรกเกอร์ห้องเรียน</div>

---

<!-- emu-ok: Scene mode-1 teaching -->

## ทำภารกิจที่เริ่มด้วยของพัง (สนามของฉัน)

<div class="cols"><div>

<div class="quest"><b class="lv">หน้างานของกลุ่ม</b> ภารกิจที่เริ่มด้วยเหตุขัดข้อง และจอต้องบอกเองว่าข้อมูลขาด<br>ทำ 15 ขั้นถัดไป (เลือกตัวอย่างของสายเราจากตารางท้ายหัวข้อ)<br><b>ผ่านเมื่อ:</b> ภาพผลภารกิจ และบอกได้ว่าจอรู้ได้อย่างไรว่าข้อมูลขาด</div>

</div><div class="c40">
<div class="shot"><img src="img/steps/s14/s14-crop-failsafe-code.webp" alt="โค้ดของ on_fail_safe_soil คืนค่า soil_stale ในกรอบเลข 2 ใน Scene 0.6.9" style="max-height:300px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 (รุ่นเก่า เลขบรรทัดไม่ตรงกับปัจจุบัน) กรอบ ② คือ <code>on_fail_safe_soil()</code></div>
</div></div>

<div class="dots">

② `on_fail_safe_soil()` → คืน `soil_stale()` คือคำตอบว่าเซนเซอร์ดินเงียบหรือยัง

</div>

---

## ทำภารกิจที่เริ่มด้วยของพัง (สนามของฉัน) (ต่อ ขั้น 1–2)

<div class="sg">
<ol class="steps" style="counter-reset:st 0">
<li>ใน <b>BENTO IDE</b> เปิดลิงก์ตัวอย่างของสายเรา เช่น <a href="https://ide.bentoedge.com/?example=hmi-farm-scene-basic" target="_blank"><code>hmi-farm-scene-basic</code></a><img src="img/steps/s14/s14-st-mis-01.webp" alt="การ์ดตัวอย่างฟาร์ม เลข 1"><span class="ok">การ์ดตัวอย่าง</span></li>
<li>ใน <b>BENTO IDE</b> ท้ายการ์ด กด <b>Open in Python</b><img src="img/steps/s14/s14-st-mis-02.webp" alt="ปุ่ม Open in Python ท้ายการ์ด เลข 2"><span class="ok">โค้ดอยู่ในแท็บ <b>Python</b></span></li>
</ol>
</div>

---

## ทำภารกิจที่เริ่มด้วยของพัง (สนามของฉัน) (ต่อ ขั้น 3–4)

<div class="sg">
<ol class="steps" style="counter-reset:st 2">
<li>ใน <b>BENTO Scene</b> แถบบน กด <b>เปลี่ยนระบบ</b><img src="img/steps/s14/s14-st-mis-03.webp" alt="ปุ่ม เปลี่ยนระบบ เลข 3"><span class="ok">รายการระบบ</span></li>
<li>ใน <b>BENTO Scene</b> รายการระบบ คลิกระบบของสายเรา (ฟาร์มผัก อาคาร หรือสายบรรจุขวด ตามตัวอย่างในขั้น 1)<img src="img/steps/s14/s14-st-mis-04.webp" alt="รายการระบบ (ในภาพเลือกถังน้ำเล็ก) เลข 4"><span class="ok">ฉากของระบบนั้น</span></li>
</ol>
</div>

---

## ทำภารกิจที่เริ่มด้วยของพัง (สนามของฉัน) (ต่อ ขั้น 5–6)

<div class="sg">
<ol class="steps" style="counter-reset:st 4">
<li>Scene ต้องเปิดระบบตรงกับตัวอย่าง · ถ้าจับคู่ครั้งล่าสุดไม่ใช่ระบบนี้: ถ้า Scene แชร์ให้บอร์ดอยู่แล้ว ไม่ต้องเปลี่ยนการเชื่อมต่อ จับคู่ได้เลย ถ้ายังไม่แชร์ ให้ตั้งเป็น <b>เครื่องนี้เท่านั้น</b> ก่อน › กด <b>จับคู่ BENTO IDE</b> › ปล่อย <code>SCENE_IP</code> ว่าง (ขั้นเต็ม คาบ 1 กิจกรรม 1)<img src="img/course/s01-pair-scene.webp" alt="หน้าต่างจับคู่ BENTO IDE ของ Scene เลข 1 ช่องให้โปรแกรมใน BENTO IDE แทนอุปกรณ์ (ปล่อยตามเดิม) เลข 2 รหัส 9 ตัวกับเวลาที่ใช้ได้อีก เลข 3 รายการที่อยู่สำหรับคัดลอก แถวล่างสุดคือ IDE บนเครื่องนี้"><span class="ok">การ์ด <b>เชื่อมต่อ BENTO Scene</b> ขึ้น <b>จับคู่กับ … แล้ว</b></span></li>
<li>ใน <b>BENTO IDE</b> ดูบรรทัด 1 ยังเป็น <code>SCENE_IP = ""</code> ไม่ต้องแก้<img src="img/steps/s14/s14-st-mis-06.webp" alt="หกบรรทัดแรกของโค้ด เริ่มที่ SCENE_IP เลข 6 (ภาพถ่ายตอนลากเลือกไว้ ไม่ต้องเลือก)"><span class="ok">บรรทัด 1 คือ <code>SCENE_IP = ""</code></span></li>
</ol>
</div>

---

<!-- emu-ok: Scene mode-1 teaching, missions are judged on the Emulator -->
## ทำภารกิจที่เริ่มด้วยของพัง (สนามของฉัน) (ต่อ ขั้น 7–8)

<div class="sg">
<ol class="steps" style="counter-reset:st 6">
<li>ไม่ต้องวาง 5 บรรทัดจาก Scene IDE ใส่ที่อยู่และพอร์ตให้เองตอนกด <b>Run on Emulator</b><img src="img/course/s01-pair-ide.webp" alt="การ์ดเชื่อมต่อ BENTO Scene ใน IDE หลังจับคู่แล้ว เลข 1 ปุ่มตรวจการเชื่อมต่อ เลข 2 ชื่อ Scene ที่จับคู่และ PREFIX เลข 3 ปุ่มเปิดใน Scene"><span class="ok">ไม่ได้พิมพ์ IP หรือ <code>localhost</code> ลงในโค้ด</span></li>
<li>ใน <b>BENTO IDE</b> เหนือโค้ด กด <b>Run on Emulator</b><img src="img/steps/s14/s14-st-mis-08.webp" alt="ปุ่มรันบน Emulator เหนือโค้ด เลข 8"><span class="ok">จอตัวอย่างขึ้นใน Emulator</span></li>
</ol>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> TERMINAL ขึ้น <code>CONNACK refused rc=5</code> แปลว่าเบราว์เซอร์นี้ยังไม่ได้จับคู่ · ขึ้น <code>could not reach … nothing answered</code> แปลว่าในโค้ดมี IP ที่พิมพ์เอง ปล่อย <code>SCENE_IP = ""</code> ว่าง แล้วจับคู่ใหม่</div>

---

## ทำภารกิจที่เริ่มด้วยของพัง (สนามของฉัน) (ต่อ ขั้น 9–10)

<div class="sg">
<ol class="steps" style="counter-reset:st 8">
<li>ใน <b>BENTO IDE</b> แผง <b>OUTLINE</b> ขวา คลิก <code>on_fail_safe_soil()</code> (ภารกิจของแถวเรา)<img src="img/steps/s14/s14-st-mis-09.webp" alt="on_fail_safe_soil ในแผง OUTLINE เลข 9"><span class="ok">โค้ดกระโดดไปฟังก์ชันนั้น</span></li>
<li>ใน <b>BENTO Scene</b> แถบบน กด <b>แผงช่าง</b><img src="img/steps/s14/s14-st-mis-10.webp" alt="ปุ่ม แผงช่าง เลข 10"><span class="ok">แผงขวาล่างเปิด</span></li>
</ol>
</div>

<div class="dots">

⑨ `on_fail_safe_soil()` → คืน `soil_stale()` คือคำตอบว่าเซนเซอร์ดินเงียบหรือยัง

</div>

---

## ทำภารกิจที่เริ่มด้วยของพัง (สนามของฉัน) (ต่อ ขั้น 11–12)

<div class="sg">
<ol class="steps" style="counter-reset:st 10">
<li>ใน <b>BENTO Scene</b> แผงขวาล่าง กดแท็บ <b>ภารกิจ</b><img src="img/steps/s14/s14-st-mis-11.webp" alt="แท็บ ภารกิจ เลข 11"><span class="ok">รายการภารกิจ</span></li>
<li>ใน <b>BENTO Scene</b> ที่ภารกิจของแถวเรา กด <b>เริ่ม</b><img src="img/steps/s14/s14-st-mis-12.webp" alt="ปุ่ม เริ่ม ท้ายแถวภารกิจ เลข 12"><span class="ok">เหตุขัดข้องเกิดในฉาก</span></li>
</ol>
</div>

---

## ทำภารกิจที่เริ่มด้วยของพัง (สนามของฉัน) (ต่อ ขั้น 13–14)

<div class="sg">
<ol class="steps" style="counter-reset:st 12">
<li>ในจอ <b>Emulator</b> ดูตอนของพัง<img src="img/steps/s14/s14-st-mis-13.webp" alt="ตัวอย่างจอที่บอกว่าข้อมูลขาด (ภาพจาก Emulator) เลข 13"><span class="ok">เห็นข้อความ ข้อมูลขาด หรือ ไม่ทราบ ค่าของอุปกรณ์ที่พังต้องไม่กลายเป็น 0 (เลข 0 ใหญ่ในภาพคือจำนวนเรียกที่ยังเปิด ไม่ใช่ค่าของอุปกรณ์)</span></li>
<li>ใน <b>BENTO Scene</b> การ์ดภารกิจ อ่านผล<img src="img/steps/s14/s14-st-mis-14.webp" alt="การ์ดผลภารกิจ เลข 14"><span class="ok"><b>ผ่าน</b> <b>ไม่ผ่าน</b> หรือ <b>ยังตัดสินไม่ได้</b></span></li>
</ol>
</div>

<div class="goal"><b>บอร์ดมีปัญหา:</b> ไม่กระทบ ภารกิจตัดสินบน Emulator อยู่แล้ว</div>

<div class="credit">ภาพจอบอร์ดมาจาก BENTO Emulator</div>

---

## ทำภารกิจที่เริ่มด้วยของพัง (สนามของฉัน) (ต่อ ขั้น 15)

<div class="sg one">
<ol class="steps" style="counter-reset:st 14">
<li>ใน <b>BENTO Scene</b> (ไม่มีแถวตรง) แท็บ <b>เหตุขัดข้อง</b> แถว <b>เซนเซอร์หยุดส่ง</b> กด <b>หยุดส่งข้อมูล</b><img src="img/steps/s14/s14-st-mis-15.webp" alt="ปุ่ม หยุดส่งข้อมูล เลข 15"><span class="ok">จอต้องบอกว่าข้อมูลขาด</span></li>
</ol>
</div>

---

## ทำภารกิจที่เริ่มด้วยของพัง (ต่อ ตารางภารกิจของแต่ละสาย)

| ระบบ | ตัวอย่าง | ภารกิจ (บรรทัดก่อนวาง 5 บรรทัด) |
|---|---|---|
| ฟาร์มผัก | <code>hmi-farm-scene-basic</code> | <code>fail_safe_soil</code> (บรรทัด 1306) และ <code>plc_offline</code> (1310) |
| อาคาร | <code>hmi-building-scene-basic</code> | <code>meter_comm</code> (1032) |
| สายบรรจุขวด | <code>hmi-industry-scene-basic</code> และ <code>hmi-industry-scene-mid</code> | <code>oee_unknown</code> (655 ตัว mid 869) |

<div class="tip" style="font-size:.7em">ตารางกลุ่มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/MY_SCENE_th.md" target="_blank">สนามของฉัน</a> ทั้งสี่ภารกิจ ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 (oee_unknown เป็นของตัว mid ซึ่งอ่านและรันใน Emulator เท่านั้น)</div>

<div class="shot"><img src="img/steps/s14/s14-crop-mission-result.webp" alt="แผงภารกิจของ Scene ผ่าน ครบทุกข้อใน 18 วินาที ที่ความเร็ว x10" style="max-height:110px"></div>
<div class="credit">ภาพจาก BENTO Scene แผงภารกิจ ผลของภารกิจ fail_safe_soil</div>

---

## เพิ่มกุญแจที่อยู่ใน Secure Core (ความสามารถเพิ่มเติม ไม่บังคับ)

<div class="think"><b>ทำพร้อมผู้สอน</b> Eva Kit ที่จับคู่แล้ว ขอใบรับรองของตัวเอง กุญแจลับไม่ออกจาก Secure Core ของชิป</div>

<div class="warn"><code>mqtt.enrol()</code> บันทึกใบรับรองลงบอร์ด ต่ออายุด้วย <code>renew=True</code> ได้ครั้งละหนึ่งต่อการรีเซ็ต (เฟิร์มแวร์ 1.13.0 ขึ้นไป) ใบรับรองบอกว่าบอร์ดไหนส่ง ไม่ได้บอกว่าเซนเซอร์วัดถูก ห้ามปิด debug port ของบอร์ดห้อง (ย้อนกลับไม่ได้)</div>

<div class="shot"><img src="img/guide/w50_enrol_card_073_th.webp" alt="หน้า การรับบอร์ดเข้าระบบ ของ Scene ลายนิ้วมือ CA คำขอที่รออยู่ และใบรับรองที่ออกแล้ว" style="max-height:320px"></div>
<div class="credit">ภาพจำลองจากโค้ดหน้าจอของ Scene 0.7.3 บอร์ดในภาพเป็นบอร์ดสมมติ</div>

<div class="dots">

① `mqtt.enrol()` → การ์ดคำขอของบอร์ดเราขึ้นใน Scene

</div>

---

## เพิ่มกุญแจที่อยู่ใน Secure Core (ต่อ ขั้น 1–2)

<div class="sg">
<ol class="steps" style="counter-reset:st 0">
<li>ใน <b>BENTO Scene</b> มุมขวาบน กด <b>ตั้งค่า</b><img src="img/steps/s14/s14-st-sec-01.webp" alt="ปุ่ม ตั้งค่า มุมขวาบนของ Scene เลข 1"><span class="ok">หน้าต่าง <b>ตั้งค่า</b></span></li>
<li>ใน <b>BENTO Scene</b> เมนูซ้ายของหน้าต่าง กด <b>ความปลอดภัย</b><img src="img/steps/s14/s14-st-sec-02.webp" alt="เมนู ความปลอดภัย ใต้ การเชื่อมต่อ เลข 2"><span class="ok">หน้า <b>ความปลอดภัย</b></span></li>
</ol>
</div>

---

## เพิ่มกุญแจที่อยู่ใน Secure Core (ต่อ ขั้น 3–4)

<div class="sg">
<ol class="steps" style="counter-reset:st 2">
<li>ใน <b>BENTO Scene</b> ที่ <b>โหมด TLS ของโบรกเกอร์</b> เลือก <b>mTLS: อุปกรณ์ต้องมีใบรับรอง</b><img src="img/steps/s14/s14-st-sec-03.webp" alt="ตัวเลือก mTLS เลข 3"><span class="ok">ตัวเลือก mTLS ถูกเลือก</span></li>
<li>ใน <b>BENTO Scene</b> กด <b>บันทึกและเริ่มโบรกเกอร์ใหม่</b><img src="img/steps/s14/s14-st-sec-04.webp" alt="ปุ่ม บันทึกและเริ่มโบรกเกอร์ใหม่ เลข 4"><span class="ok">บอร์ดหลุดครู่หนึ่งแล้วต่อกลับ</span></li>
</ol>
</div>

<div class="ifnot">หลังเปิด mTLS บอร์ดที่ยังไม่ enrol ถูกปฏิเสธ เป็นเรื่องปกติ ทำขั้น 5 ต่อ</div>

---

## เพิ่มกุญแจที่อยู่ใน Secure Core (ต่อ ขั้น 5–6)

<div class="sg">
<ol class="steps" style="counter-reset:st 4">
<li>ใน <b>BENTO IDE</b> ช่อง TERMINAL พิมพ์ <code>mqtt.enrol()</code> แล้ว Enter (ทำพร้อมผู้สอน)<img src="img/steps/s14/s14-st-sec-05.webp" alt="บรรทัดพิมพ์ใน TERMINAL เลข 5"><span class="ok">บอร์ดส่งคำขอใบรับรอง</span></li>
<li>ใน <b>BENTO Scene</b> เลื่อนลงถึง <b>การรับบอร์ดเข้าระบบ</b><img src="img/steps/s14/s14-st-sec-06.webp" alt="หัวข้อ การรับบอร์ดเข้าระบบ (ภาพจำลอง) เลข 6"><span class="ok">การ์ดใต้ <b>คำขอที่รออยู่</b> (รอ 10 นาที)</span></li>
</ol>
</div>

<div class="dots">

⑤ `mqtt.enrol()` → ⑥ การ์ดคำขอขึ้นใน Scene

</div>

---

## เพิ่มกุญแจที่อยู่ใน Secure Core (ต่อ ขั้น 7–8)

<div class="sg">
<ol class="steps" style="counter-reset:st 6">
<li>ที่จอ <b>Eva Kit</b> หน้าแรก แตะการ์ด <b>Secure Core Security</b> (อยู่ในแถวการ์ด ปัดจึงเห็น)<img src="img/steps/s14/s14-st-sec-07.webp" alt="จอ Eva Kit จริง หน้าแรก: เลข 7 การ์ด Secure Core Security"><span class="ok">หน้า <b>Secure Core Security</b></span></li>
<li>ที่จอ <b>Eva Kit</b> แตะแท็บ <b>Key</b><img src="img/steps/s14/s14-st-sec-08.webp" alt="จอ Eva Kit จริง หน้า Secure Core Security: เลข 8 แท็บ Key (เลขประจำเครื่องปิดทับไว้)"><span class="ok">ลายนิ้วมือกุญแจของบอร์ด (แท็บ <b>Cloud</b> มีลายนิ้วมือ CA)</span></li>
</ol>
</div>

<div class="ifnot"><b>บอร์ดมีปัญหา:</b> อ่านภาพหน้ารับบอร์ด แล้วตอบว่าลายนิ้วมือต้องตรงกันเพื่ออะไร</div>

---

## เพิ่มกุญแจที่อยู่ใน Secure Core (ต่อ ขั้น 9–10)

<div class="sg">
<ol class="steps" style="counter-reset:st 8">
<li>ใน <b>BENTO Scene</b> การ์ดคำขอ เทียบลายนิ้วมือกับจอบอร์ดทีละกลุ่ม<img src="img/steps/s14/s14-st-sec-09.webp" alt="ลายนิ้วมือกุญแจของบอร์ดในการ์ดคำขอ เลข 9"><span class="ok">ต่างกลุ่มไหน กด <b>ปฏิเสธ</b> · ภาพใช้คำขอจากบอร์ดจำลอง</span></li>
<li>ใน <b>BENTO Scene</b> การ์ดเดิม ที่ <b>ระดับกุญแจ</b> เลือกพร้อมผู้สอน<img src="img/steps/s14/s14-st-sec-10.webp" alt="ช่อง ระดับกุญแจ เลข 10"><span class="ok">วงกลมหน้าระดับถูกเลือก</span></li>
</ol>
</div>

---

## เพิ่มกุญแจที่อยู่ใน Secure Core (ต่อ ขั้น 11–12)

<div class="sg">
<ol class="steps" style="counter-reset:st 10">
<li>ใน <b>BENTO Scene</b> ตรงทุกกลุ่มแล้ว กด <b>รับบอร์ดนี้</b><img src="img/steps/s14/s14-st-sec-11.webp" alt="ปุ่ม รับบอร์ดนี้ เลข 11"><span class="ok">Scene ถามรหัสลับ</span></li>
<li>ใน <b>BENTO Scene</b> หน้าต่างยืนยัน พิมพ์รหัสลับของเจ้าของ<img src="img/steps/s14/s14-st-sec-12.webp" alt="ช่อง รหัสลับของเจ้าของ ในหน้าต่าง ยืนยันว่าเป็นเจ้าของ เลข 12"><span class="ok">รหัสขึ้นเป็นจุด</span></li>
</ol>
</div>

---

## เพิ่มกุญแจที่อยู่ใน Secure Core (ต่อ ขั้น 13–14)

<div class="sg">
<ol class="steps" style="counter-reset:st 12">
<li>ใน <b>BENTO Scene</b> หน้าต่างเดียวกัน กด <b>ยืนยันตัวตน</b><img src="img/steps/s14/s14-st-sec-13.webp" alt="ปุ่ม ยืนยันตัวตน ในหน้าต่าง ยืนยันว่าเป็นเจ้าของ เลข 13"><span class="ok">แถว Eva Kit ขึ้นว่ายืนยันแล้ว</span></li>
<li>ใน <b>BENTO IDE</b> แถบซ้ายบน กด <b>Program to Device</b><img src="img/steps/s14/s14-st-sec-14.webp" alt="ปุ่ม Program to Device เลข 14"><span class="ok">ไฟล์ทาง A ของคาบ 5 ต่อกลับได้</span></li>
</ol>
</div>

<div class="ifnot"><b>บอร์ดมีปัญหา:</b> กด Run on Emulator แทน Program to Device</div>

---

<!-- _class: sec -->

<div class="when">2:20 – 2:45 งานรวม (ระดับ 5)</div>

# ซ้อมสาธิต + ซ้อมเหตุขัดข้อง (งานรวม)

<div class="flow"><b>ก บอกสิ่งที่เห็น<br>"ตอนนี้ Scene ปิดไป"</b><i>→</i><b>ข ชี้ว่าระบบรู้ตัว<br>"จอขึ้นออฟไลน์ ค่านี้ค้างมา … วินาที"</b><i>→</i><b>ค บอกว่าระบบทำอะไรต่อ<br>"Eva กำลังลองต่อใหม่ โดยรอนานขึ้นทีละเท่า"</b><i>→</i><b>ง ไปต่อ<br>สลับโหมด SIM หรือเปิดคลิปสำรอง</b></div>

<div class="cols">
<div>
<div class="boss" style="color:#37474f;font-size:.7em">โค้ชหรือเพื่อนหยิบการ์ดเหตุขัดข้อง 1 ใบระหว่างสาธิต โดยไม่บอกก่อน ตามลำดับสาธิตของโจทย์ MVP ข้อ 8<br>5 ขั้นในหน้าถัดไป</div>
</div>
<div class="c40">
<div class="shot"><img src="img/steps/s14/s14-p28-gap.webp" alt="จอ Emulator ขึ้นออฟไลน์ แสดงเวลารอครั้งถัดไปและจำนวนครั้งที่ลองต่อใหม่ เลข 1–3 ตรงกับสามกล่องแรก" style="max-height:230px"></div>
<div class="credit" style="color:#e3f2fd">เลข 1 สายตอนนี้ offline (ก) เลข 2 MQTT: ออฟไลน์ (ข) เลข 3 ครั้งถัดไปรออีก 60000 ms ลองมาแล้ว 5 ครั้ง (ค) ภาพจาก <code>aiot-s12-03-reconnect-backoff</code> ใน Emulator ส่วน ง ไปต่อ เป็นคำพูด ไม่อยู่ในภาพ</div>
</div>
</div>

---

## ซ้อมสาธิต + ซ้อมเหตุขัดข้อง (ต่อ ขั้น 1–2)

<div class="sg">
<ol class="steps" style="counter-reset:st 0">
<li>บนโน้ตบุ๊กหรือมือถือ เริ่มอัดจอ แล้วรันเส้นทางเต็มหนึ่งรอบ<img src="img/guide/bs_window.webp" alt="จอ Scene ที่จะอัด"><span class="ok">ได้คลิปสำรองในเครื่อง</span></li>
<li>บนโน้ตบุ๊ก ใน <b>System Settings</b> › <b>Wi-Fi</b> (Windows: <b>Settings</b> หน้า <b>Network &amp; internet</b>) กดสวิตช์ <b>Wi-Fi</b> ให้ปิด<img src="img/steps/s14/s14-st-demo-02.webp" alt="สวิตช์ Wi-Fi ในหน้า System Settings ของ Mac เลข 2"><span class="ok">สวิตช์ <b>Wi-Fi</b> เป็นสีเทา</span></li>
</ol>
</div>

---

## ซ้อมสาธิต + ซ้อมเหตุขัดข้อง (ต่อ ขั้น 3–4)

<div class="sg">
<ol class="steps" style="counter-reset:st 2">
<li>บนโน้ตบุ๊ก ใน <b>Finder</b> (Windows: <b>File Explorer</b>) ดับเบิลคลิกไฟล์คลิปที่อัดไว้<img src="img/steps/s14/s14-st-demo-03.webp" alt="ไฟล์ คลิปสำรอง.mov ในหน้าต่าง Finder เลข 3"><span class="ok">เล่นได้โดยไม่ใช้เน็ต</span></li>
<li>จัดจอ Scene reTerminal Eva Kit และแอปให้เห็นพร้อมกัน จับเวลา 5:00<img src="img/steps/s14/s14-st-demo-04.webp" alt="หน้าต่าง Scene หนึ่งในจอที่ต้องเห็น เลข 4"><span class="ok">เพื่อนต่างสายเห็นครบทุกจอ</span></li>
</ol>
</div>

---

## ซ้อมสาธิต + ซ้อมเหตุขัดข้อง (ต่อ ขั้น 5–6)

<div class="sg">
<ol class="steps" style="counter-reset:st 4">
<li>ที่จอที่พัง (โค้ชหยิบการ์ด 1 ใบ) พูด ก ข ค ง<img src="img/steps/s14/s14-st-demo-05.webp" alt="จอที่บอกว่า offline (ภาพจาก Emulator) เลข 5"><span class="ok">ชี้ป้ายบนจอประกอบคำพูด</span></li>
<li>ที่จอเดิม กู้หรือข้ามภายใน 30 วินาที<img src="img/steps/s14/s14-st-demo-06.webp" alt="จอที่ยังใช้ได้ตอนออฟไลน์ (ภาพจาก Emulator) เลข 6"><span class="ok">สาธิตต่อจนจบ (SIM หรือคลิปสำรอง)</span></li>
</ol>
</div>

<div class="credit">ภาพจอบอร์ดมาจาก BENTO Emulator</div>

---

<!-- _class: sec -->

# ซ้อมสาธิต + ซ้อมเหตุขัดข้อง (ต่อ ผ่านเมื่อ)

<div class="boss" style="color:#37474f;font-size:.66em"><b>ผ่านเมื่อ</b> สาธิตจบภายใน 5:00 ตอนของพัง จอบอกได้เองว่าพังตรงไหน กู้หรือข้ามได้ภายใน 30 วินาที และเปิดคลิปสำรองได้โดยไม่ใช้เน็ต</div>
<div class="ifnot" style="font-size:.62em"><b>ถ้าไม่เห็นแบบนี้:</b> ของพังแล้วจอไม่บอกอะไร กลับไปกิจกรรม 3 ให้จอขึ้นว่าค่าค้าง <b>บอร์ดมีปัญหา:</b> Run on Emulator ใช้การ์ดปิด Scene <b>ซ้อมคนเดียว</b> ตั้งเวลาปลุกในมือถือไว้กลางการสาธิต เสียงดังเมื่อไรให้ปิด Scene เอง</div>

<div class="shot"><img src="img/steps/s14/s14-crop-poor-body.webp" alt="จอ Emulator ตอนเน็ตหลุดที่ไม่บอกอะไร ไม่มีป้ายสถานะเน็ตและไม่มีตัวนับ" style="max-height:110px"></div>
<div class="credit">ภาพจาก BENTO Emulator จอแบบที่ไม่บอกว่าเน็ตหลุด (สำเนาที่แก้ในตัวแก้ไข ตัดป้าย net ออก) เทียบกับจอที่บอกในหน้า จอแย่ vs จอดี</div>

---

## การ์ดเหตุขัดข้อง (โค้ชสุ่มหยิบ ไม่บอกก่อน)

<div class="cards anim-in">
<div class="card" style="background:#5e35b1"><b>ปิด Scene</b>จอ reTerminal ขึ้นออฟไลน์ LOST หรือ SIM Eva ถอยห่างแล้วต่อกลับเอง</div>
<div class="card" style="background:#1e88e5"><b>ถอดไฟ Eva</b>จอ reTerminal ขึ้น "Eva: ข้อมูลขาด" แอปขึ้น "ขาดการติดต่อ" ภายในเวลาที่ตั้ง</div>
<div class="card" style="background:#ef6c00"><b>ปิด Wi-Fi มือถือ</b>แอปบอกว่าไม่ได้ต่อ ไม่ใช่โชว์ค่าเก่าเหมือนค่าสด</div>
<div class="card" style="background:#c62828"><b>การ์ดเปล่า</b>ไม่มีอะไรพัง สาธิตให้จบใน 5:00</div>
</div>

<div class="trio" style="margin-top:.5em">
<figure><img src="img/ex/hmi-security-scene-basic.webp" alt="จอขึ้น SIM จับคู่ BENTO IDE ใน Scene"><figcaption style="font-size:.7em">ปิด Scene: จอที่เคย LIVE ขึ้น LOST สีแดง ยังไม่เคยต่อได้ขึ้น SIM สีเหลือง (ในภาพ)</figcaption></figure>
<figure><img src="img/steps/s14/s14-crop-eva-missing.webp" alt="จอ reTerminal ใน Emulator ขึ้น Eva: ข้อมูลขาด"><figcaption style="font-size:.7em">ถอดไฟ Eva: จอ reTerminal (BENTO Emulator) ขึ้น "Eva: ข้อมูลขาด"</figcaption></figure>
<figure><img src="img/course/app-scene-noconn.webp" alt="แอปป้ายหลุด กำลังต่อใหม่"><figcaption style="font-size:.7em">หลุดจาก broker: ป้าย "หลุด กำลังต่อใหม่..." (มือถือไม่มีเน็ตเลย ป้ายขึ้น "ไม่มีเน็ต")</figcaption></figure>
</div>

---

<!-- clip:begin -->
## คลิปประจำสัปดาห์ที่ 14: คลิปความรู้

<div class="clip"><b>โค้ชสุ่มให้คุณ 1 หัวข้อจากการ์ดข้างล่าง</b> ทำคลิป ยาวไม่เกิน 2:00 นาที แนะนำแนวตั้ง 9:16 (แนวนอนก็ได้) อธิบายให้เพื่อนเข้าใจ แล้วส่งที่ space.bentoedge.com ส่งก่อนคาบ 15 หัวข้อหนึ่งมีคนได้ 3–4 คนรวมคุณ จึงต้องยกตัวอย่างจากหน้างานของตัวเอง คลิปจะได้ไม่ซ้ำกัน</div>

<div class="cards clipcards anim-in" style="grid-template-columns:repeat(2,1fr)">
<div class="card" style="background:#124e78"><b>a1 ชื่อซ้ำ broker เตะตัวเก่าออก</b>ทำไม client id ต้องไม่ซ้ำ สองบอร์ดที่ใช้ชื่อเดียวกันต่อติดแล้วหลุดสลับกันอย่างไร และกฎชื่อของ Scene มีอะไรบ้าง<span class="where">อ่านที่ สไลด์ "กิจกรรม 1 ตั้งชื่ออุปกรณ์ให้ไม่ชนกับใคร" (กล่องทำไมชื่อต้องไม่ซ้ำ) และ <code>aiot-s10-07-disconnect-frees-id</code></span></div>
<div class="card" style="background:#6a1b9a"><b>a2 ต่อใหม่แบบถอยห่าง</b>ทำไมรอนานขึ้นทีละเท่าแทนการต่อรัว ตั้งเพดานจากอะไร และทำไมต้องรีเซ็ตระยะห่างเมื่อต่อได้แล้ว<span class="where">อ่านที่ สไลด์ "ต่อใหม่แบบถอยห่าง: รอนานขึ้นทีละเท่า ต่อได้แล้วรีเซ็ต" และ <code>aiot-s12-03-reconnect-backoff</code></span></div>
</div>

<div class="duo"><figure><img src="img/ex/aiot-s10-07-disconnect-frees-id.webp" alt="จอ Emulator ของ aiot-s10-07" style="max-height:110px"><figcaption>a1 ชื่อซ้ำ</figcaption></figure><figure><img src="img/ex/aiot-s12-03-reconnect-backoff.webp" alt="จอ Emulator ของ aiot-s12-03" style="max-height:110px"><figcaption>a2 ถอยห่าง</figcaption></figure></div>
<div class="credit">ภาพจาก BENTO Emulator</div>

---

## คลิปประจำสัปดาห์ที่ 14: คลิปความรู้ (ต่อ หัวข้อ a3–a4)

<div class="cards clipcards anim-in" style="grid-template-columns:repeat(2,1fr)">
<div class="card" style="background:#00695c"><b>a3 heartbeat กับ alert และค่าที่ค้าง</b>heartbeat บอกว่ายังอยู่ alert บอกว่ามีอะไรเปลี่ยน ฝั่งรับรู้ได้อย่างไรว่าอีกฝั่งเงียบไป และจอต้องบอกอย่างไรว่าค่าค้าง<span class="where">อ่านที่ สไลด์ <i>heartbeat บอกว่า &quot;ยังอยู่&quot; ส่วน alert บอกว่า &quot;เปลี่ยน&quot;</i> และ "จอรอดเน็ตหลุด: ลูปจอแยกจากลูปเน็ต", <code>aiot-s12-04-heartbeat-and-alert</code> และ <code>aiot-s12-05-hmi-survives-offline</code></span></div>
<div class="card" style="background:#bf360c"><b>a4 ใครอ่าน ใครสั่ง: MQTTs กับสิทธิ์ของแต่ละชิ้น</b>MQTTs ปิดท่อระหว่าง Eva Kit กับ Scene แต่ไม่ได้กำหนดว่าใครสั่งอะไรได้ ทำไมจอที่อ่านเป็นหลักควรสั่งได้แค่เรื่องเดียวที่จำเป็น<span class="where">อ่านที่ สไลด์ "① MQTTs บน Eva Kit เท่านั้น ② ใครอ่าน ใครสั่ง" และ "รับทราบ ไม่เท่ากับ แก้"</span></div>
</div>

<div class="tip"><b>เล่า 3 เรื่อง</b> ① มันคืออะไร ② มีประโยชน์อย่างไร ③ เทคนิคง่าย ๆ ที่ช่วยให้เข้าใจ เช่น เปรียบเทียบกับของใกล้ตัว<br>ห้ามมีรหัส Wi-Fi รหัสผ่าน หรือข้อมูลส่วนตัวของคนอื่น <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/clips/README_th.md" target="_blank">อ่านกติกาเต็ม</a></div>

<div class="duo"><figure><img src="img/ex/aiot-s12-04-heartbeat-and-alert.webp" alt="จอ Emulator ของ aiot-s12-04" style="max-height:110px"><figcaption>a3 heartbeat กับ alert</figcaption></figure><figure><img src="img/steps/s14/s14-crop-tls-board-list.webp" alt="ป้าย TLS ข้างชื่อบอร์ดใน Scene" style="max-height:100px"><figcaption>a4 ป้าย TLS</figcaption></figure></div>

---

<!-- clip:end -->

## การบ้าน: ดูวิดีโอ 3 เรื่อง แล้วตอบเรื่องละ 1 ข้อ

<div class="hw3">
<!-- video:RZt9xdVh9Qk -->
<div class="vid">
<iframe width="208" height="117" src="https://www.youtube.com/embed/RZt9xdVh9Qk" title="What is Mutual TLS (mTLS)?" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>What is Mutual TLS (mTLS)?</b> ช่อง F5 DevCentral Community ราว 2 นาที <a href="https://www.youtube.com/watch?v=RZt9xdVh9Qk" target="_blank" rel="noopener">youtube.com/watch?v=RZt9xdVh9Qk</a></p>
<p><b>ดูแล้วตอบ:</b> ใน mTLS ทั้งสองฝั่งยื่นใบรับรองให้กันตรวจ ถ้าใบรับรองของบอร์ดหมดอายุ broker จะทำอย่างไร และจอของเราควรบอกอะไร</p>
</div>
</div>
<!-- /video:RZt9xdVh9Qk -->
<!-- video:VbMKRb6SmX8 -->
<div class="vid">
<iframe width="208" height="117" src="https://www.youtube.com/embed/VbMKRb6SmX8" title="Watchdog Timer - What is it, and how to use it in MicroPython" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>Watchdog Timer - What is it, and how to use it in MicroPython</b> ช่อง Kevin McAleer ราว 5 นาที <a href="https://www.youtube.com/watch?v=VbMKRb6SmX8" target="_blank" rel="noopener">youtube.com/watch?v=VbMKRb6SmX8</a></p>
<p><b>ดูแล้วตอบ:</b> คลิปใช้บอร์ดอื่น Eva Kit รุ่นนี้ไม่มี watchdog ให้โปรแกรมใช้ เราจึงเฝ้าลูปเอง ในลูปของเรา ควรบันทึกเวลารอบล่าสุดตรงไหน จึงจะจับอาการค้างได้จริง</p>
</div>
</div>
<!-- /video:VbMKRb6SmX8 -->
</div>

<!-- nopic-ok: หน้าการบ้านวิดีโอ YouTube ฝังจากเว็บ ไม่มีภาพจับจากระบบของเรา -->

---

## การบ้าน: ดูวิดีโอ 3 เรื่อง แล้วตอบเรื่องละ 1 ข้อ (ต่อ เรื่องที่ 3)

<div class="hw3">
<!-- video:dNy9GEXngoE -->
<div class="vid">
<iframe width="208" height="117" src="https://www.youtube.com/embed/dNy9GEXngoE" title="MQTT Last Will and Testament | MQTT Essentials Part 10" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>MQTT Last Will and Testament | MQTT Essentials Part 10</b> ช่อง HiveMQ ราว 5 นาที <a href="https://www.youtube.com/watch?v=dNy9GEXngoE" target="_blank" rel="noopener">youtube.com/watch?v=dNy9GEXngoE</a></p>
<p><b>ดูแล้วตอบ:</b> broker ประกาศแทนเราได้เมื่อบอร์ดหลุดไปโดยไม่ได้บอกลา จอของเราจะรู้ได้อย่างไรว่าบอร์ดเงียบเพราะหลุด ไม่ใช่เพราะค่าไม่เปลี่ยน</p>
</div>
</div>
<!-- /video:dNy9GEXngoE -->
</div>

<div class="dt" style="font-size:.66em"><b>Design Thinking: Test รอบ 2</b> ตอนซ้อมเหตุขัดข้อง ถามตัวเองว่า "ตอนเน็ตหลุด ผู้ใช้ของเรารู้ไหมว่าค่าบนจอยังเชื่อได้" ใช้ใบงาน <code>dt-5-test_th.md</code></div>

<div class="clip" style="font-size:.66em"><b>คลิปประจำสัปดาห์:</b> ทำคลิปตามโจทย์ในหน้า "คลิปประจำสัปดาห์ที่ 14: คลิปความรู้" ส่งที่ space.bentoedge.com ก่อนคาบ 15</div>

<!-- nopic-ok: หน้าการบ้านวิดีโอ YouTube ต่อจากหน้าก่อน ไม่มีภาพจับจากระบบของเรา -->

---

<!-- _class: sec -->

<div class="when">2:45 – 3:00 สรุปท้ายคาบ</div>

# สรุปท้ายคาบ

<div class="budget"><span>กิจกรรมที่ผ่าน <b>0–5</b></span><span>ความมั่นใจ <b>1–5</b></span><span>ซ้อมเหตุขัดข้อง <b>อะไรรอด อะไรยังไม่รอด</b></span><span><b>3 อย่าง</b> ที่ต้องแก้ก่อน Demo Day</span></div>

<ul class="anim-in" style="font-size:.86em">
<li>หลุดแล้ว <b>ถอยห่าง</b> ต่อได้แล้ว <b>รีเซ็ต</b></li>
<li>heartbeat บอกว่ายังอยู่ <b>เงียบเกินเวลารอที่ตั้งไว้ จอขึ้น "Eva: ข้อมูลขาด"</b></li>
<li>ลูปจอแยกจากลูปเน็ต ค่าค้าง <b>ต้องบอกว่าค้าง</b></li>
<li>รับทราบ <b>ไม่เท่ากับ</b> แก้</li>
</ul>

<div class="lead" style="font-size:.8em">สถานะ 3 บรรทัด ส่งให้ทีมและโค้ช: <b>ทำแล้ว</b> 1 บรรทัด <b>ติดอยู่</b> 1 บรรทัด <b>ต่อไป</b> 1 บรรทัด</div>

<div class="chal">DT Test รอบ 2: ตอนเน็ตหลุด ผู้ใช้ของเรารู้ไหมว่าค่าบนจอยังเชื่อได้ ถ้ายังไม่รู้ แก้ข้อนี้ก่อน Demo Day เขียนตามที่เกิดขึ้นจริง ยังไม่รอดก็เขียนว่ายังไม่รอด</div>

<div class="shot"><img src="img/steps/s14/s14-crop-eva-missing.webp" alt="จอ reTerminal ใน Emulator ขึ้น Eva: ข้อมูลขาด" style="max-height:100px"></div>
<div class="credit">ภาพจาก BENTO Emulator จอ reTerminal ตอน Eva เงียบ ขึ้น "Eva: ข้อมูลขาด"</div>
