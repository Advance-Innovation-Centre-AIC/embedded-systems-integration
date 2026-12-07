---
marp: true
theme: default
paginate: true
transition: fade
header: "[หน้าหลักคอร์ส](../index.html#s14)"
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

![bg right:44% vertical contain](img/ex/aiot-s12-05-hmi-survives-offline.webp)
![bg contain](img/ex/aiot-s12-03-reconnect-backoff.webp)

# คาบ 14 ทำให้เสถียรและปลอดภัย + ซ้อมสาธิต

## หลุดแล้วต่อเอง: จอบอกได้เมื่อข้อมูลขาด

> **เน็ตหลุดได้ แต่จอต้องไม่ดับ**

Embedded Systems Integration · คาบ 14 / 15

---

## วันนี้เราจะได้อะไร

| ภาพ | วันนี้ทำอะไร | ใช้จริงที่ไหน |
|---|---|---|
| <img src="img/ex/aiot-s12-03-reconnect-backoff.webp" alt="จอ Emulator ของ aiot-s12-03 ป้ายสายตอนนี้ ครั้งถัดไปรออีก และกราฟขั้นบันได" style="height:40px;filter:none"> | **โค้ชสาธิต ถอดเราเตอร์แล้วดูว่าอะไรรอด** · <code>aiot-s12-03-reconnect-backoff</code> <code>aiot-s12-05-hmi-survives-offline</code> | สถานีวัดที่เน็ตหลุดกลางคืน ต้องต่อกลับเองก่อนเช้า |
| <img src="img/ex/aiot-s10-07-disconnect-frees-id.webp" alt="จอ Emulator ของ aiot-s10-07 รายการขั้นเป็นสีเขียว" style="height:40px;filter:none"> | **กิจกรรม 1 ตั้งชื่ออุปกรณ์ให้ไม่ชนกับใคร** · <code>aiot-s10-07-disconnect-frees-id</code> | มิเตอร์ไฟสองตัวใช้เลขที่อยู่เดียวกันบน RS-485 ได้ค่าผิดที่ดูเหมือนถูก |
| <img src="img/course/s13-backoff-emu.webp" alt="จอ Emulator ของ aiot-s12-03 ป้าย offline ครั้งถัดไปรออีก 32000 ms" style="height:40px;filter:none"> | **กิจกรรม 2 ทำให้ Eva Kit ต่อใหม่เองแบบถอยห่าง** · <code>aiot-s12-03-reconnect-backoff</code> | อุปกรณ์ที่กลับมาหลังเน็ตหลุด ต้องรอแล้วค่อยต่อ ไม่รัวใส่ broker |
| <img src="img/ex/aiot-s12-05-hmi-survives-offline.webp" alt="จอ Emulator ของ aiot-s12-05 สไลเดอร์ ป้าย net และตัวนับส่งไม่ออก" style="height:40px;filter:none"> | **กิจกรรม 3 ส่ง heartbeat และทำให้จอรอดเน็ตหลุด** · <code>aiot-s12-04-heartbeat-and-alert</code> <code>aiot-s12-05-hmi-survives-offline</code> | คนหน้างานต้องรู้ว่าตัวเลขบนจอสดหรือค้าง |
| <img src="img/guide/tls_boards.webp" alt="แผงต่อบอร์ดของ Scene บอร์ด tls-watch มีป้าย TLS" style="height:40px;filter:none"> | **กิจกรรม 4 ปิดช่องทางให้ปลอดภัย 4 ชั้น** · <code>aiot-s11-07-real-reading-over-tls</code> (Eva Kit เท่านั้น) | กันคนกลางอ่านค่าที่ส่ง และตรวจจอก่อนส่งมอบ |
| <img src="img/course/myscene-s14-failsafe.webp" alt="แผง OUTLINE คลิก on_fail_safe_soil และการ์ดภารกิจของ Scene 0.6.9" style="height:40px;filter:none"> | **ทำภารกิจที่เริ่มด้วยของพัง** · <code>fail_safe_soil</code> <code>plc_offline</code> <code>meter_comm</code> <code>oee_unknown</code> (แต่ละข้อ ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 ตามตัวอย่างในตารางกลุ่ม) | ของเงียบหรือพังต้องเตือนหรือหยุดงาน ไม่ใช่โชว์ 0 หรือปกติ |

<div class="timeline">
<div style="flex:20;background:#8e24aa"><b>0:00</b>คลิปเพื่อน<br>สุ่มถามสด</div>
<div style="flex:30;background:#1aa39a"><b>0:20</b>โค้ชสาธิต<br>ถอดปลั๊กเราเตอร์</div>
<div style="flex:50;background:#124e78"><b>0:50</b>กิจกรรม 1–3<br>ชื่อ · backoff · heartbeat</div>
<div style="flex:10;background:#ff9f1c"><b>1:40</b>พัก</div>
<div style="flex:30;background:#1e88e5"><b>1:50</b>กิจกรรม 4<br>ความปลอดภัย</div>
<div style="flex:25;background:#c62828"><b>2:20</b>งานรวม<br>ซ้อม + เหตุขัดข้อง</div>
<div style="flex:15;background:#37474f"><b>2:45</b>สรุป</div>
</div>

<div class="credit">ภาพจาก BENTO Emulator และ BENTO Scene · ขั้นที่ลงบอร์ดโค้ชสาธิต มีขั้นสำรองบน BENTO Emulator ทุกขั้น · ใบงาน sessions/s14-hardening/README.md</div>

---

## เริ่มตรงไหนดี เลือกประตูที่ถนัด

<div class="trio anim-in">
<figure><img src="img/ex/aiot-s12-03-reconnect-backoff.webp" alt="ตัวอย่างถอยห่างแล้วรีเซ็ต"><figcaption style="font-size:.8em"><b>ลงมือก่อน</b> เปิด <a href="https://ide.bentoedge.com/?example=aiot-s12-03-reconnect-backoff" target="_blank"><code>aiot-s12-03-reconnect-backoff</code></a> แล้วกด Run on Emulator</figcaption></figure>
<figure><img src="img/ex/aiot-s12-04-heartbeat-and-alert.webp" alt="beat เดินตามรอบเวลา alert เดินตามเหตุการณ์"><figcaption style="font-size:.8em"><b>อ่านหลักก่อน</b> อ่านหน้า "heartbeat" ก่อน แล้วค่อยเริ่มกิจกรรม 1</figcaption></figure>
<figure><img src="img/ex/aiot-s12-05-hmi-survives-offline.webp" alt="จอรอดเน็ตหลุด"><figcaption style="font-size:.8em"><b>ดูตัวอย่างก่อน</b> จอนี้ตอบคนหน้างานว่า "ค่าเท่าไร" และ "ส่งออกไปแล้วหรือยัง"</figcaption></figure>
</div>

<div class="no">ติดแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย</div>

---

## MVP ของเราพังได้ตรงไหนบ้าง

<div class="fig">
<svg viewBox="0 0 1100 370" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:400px" role="img" aria-label="ห้าจุดที่พังได้ ไล่ทีละจุด: Eva Kit, Wi-Fi, Scene, ชื่อซ้ำ และช่องทางที่คนในวงอ่านได้ พร้อมวิธีแก้ของวันนี้">
<g fill="none" stroke="#b0bec5" stroke-width="4"><path d="M220 170 H290"/><path d="M370 170 H440"/><path d="M640 150 L790 100"/><path d="M640 190 L790 250"/></g>
<rect x="40" y="120" width="180" height="100" rx="14" fill="#e3f2fd" stroke="#1e88e5" stroke-width="3"/>
<text x="130" y="165" font-size="21" font-weight="700" fill="#1565c0" text-anchor="middle">Eva Kit</text><text x="130" y="192" font-size="15" fill="#37474f" text-anchor="middle">eva-07</text>
<rect x="40" y="250" width="180" height="56" rx="12" fill="#fafafa" stroke="#90a4ae" stroke-width="2" stroke-dasharray="6 5"/>
<text x="130" y="284" font-size="15" fill="#607d8b" text-anchor="middle">eva-07 ของเพื่อน?</text>
<circle cx="330" cy="170" r="40" fill="#fff8e1" stroke="#f9a825" stroke-width="3"/>
<path d="M310 168 a28 28 0 0 1 40 0 M318 178 a16 16 0 0 1 24 0" fill="none" stroke="#f9a825" stroke-width="4"/><circle cx="330" cy="188" r="4" fill="#f9a825"/>
<text x="330" y="248" font-size="15" fill="#37474f" text-anchor="middle">Wi-Fi ห้อง</text>
<rect x="440" y="120" width="200" height="100" rx="14" fill="#ede7f6" stroke="#5e35b1" stroke-width="3"/>
<text x="540" y="165" font-size="21" font-weight="700" fill="#4527a0" text-anchor="middle">BENTO Scene</text><text x="540" y="192" font-size="15" fill="#37474f" text-anchor="middle">broker บนโน้ตบุ๊ก</text>
<rect x="790" y="60" width="200" height="80" rx="14" fill="#e0f2f1" stroke="#00897b" stroke-width="3"/>
<text x="890" y="107" font-size="20" font-weight="700" fill="#00695c" text-anchor="middle">reTerminal</text>
<rect x="790" y="210" width="200" height="80" rx="14" fill="#fce4ec" stroke="#ad1457" stroke-width="3"/>
<text x="890" y="257" font-size="20" font-weight="700" fill="#ad1457" text-anchor="middle">Mobile App</text>
<g fill="none" stroke="#c62828" stroke-width="7">
<g><animate attributeName="opacity" dur="15s" repeatCount="indefinite" values="1;1;0;0" keyTimes="0;0.195;0.2;1"/><rect x="32" y="112" width="196" height="116" rx="18"/></g>
<g opacity="0"><animate attributeName="opacity" dur="15s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.2;0.205;0.395;0.4;1"/><circle cx="330" cy="170" r="50"/></g>
<g opacity="0"><animate attributeName="opacity" dur="15s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.4;0.405;0.595;0.6;1"/><rect x="432" y="112" width="216" height="116" rx="18"/></g>
<g opacity="0"><animate attributeName="opacity" dur="15s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.6;0.605;0.795;0.8;1"/><rect x="32" y="112" width="196" height="116" rx="18"/><rect x="32" y="242" width="196" height="72" rx="16"/></g>
<g opacity="0"><animate attributeName="opacity" dur="15s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.8;0.805;1"/><path d="M220 160 H290 M370 160 H440" stroke-dasharray="10 6"/></g>
</g>
<g opacity="0"><animate attributeName="opacity" dur="15s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.8;0.805;1"/><ellipse cx="330" cy="100" rx="22" ry="12" fill="#fff" stroke="#c62828" stroke-width="3"/><circle cx="330" cy="100" r="6" fill="#c62828"/></g>
<g font-size="19" text-anchor="middle">
<text x="550" y="345" fill="#263238"><tspan font-weight="700" fill="#c62828">Eva Kit ไฟดับ ลูปค้าง</tspan> → แก้ด้วย heartbeat · backoff · ตัวเฝ้าลูป<animate attributeName="opacity" dur="15s" repeatCount="indefinite" values="1;1;0;0" keyTimes="0;0.195;0.2;1"/></text>
<text x="550" y="345" fill="#263238" opacity="0"><tspan font-weight="700" fill="#c62828">Wi-Fi ล่มทั้งห้อง</tspan> → แยกลูปจอออกจากลูปเน็ต จอไม่ดับตาม<animate attributeName="opacity" dur="15s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.2;0.205;0.395;0.4;1"/></text>
<text x="550" y="345" fill="#263238" opacity="0"><tspan font-weight="700" fill="#c62828">Scene ปิด IP เปลี่ยน</tspan> → ทดสอบ IP ก่อน · จอเข้าโหมด SIM<animate attributeName="opacity" dur="15s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.4;0.405;0.595;0.6;1"/></text>
<text x="550" y="345" fill="#263238" opacity="0"><tspan font-weight="700" fill="#c62828">client id ซ้ำเพื่อน</tspan> → ตั้งชื่อตามกฎของ Scene<animate attributeName="opacity" dur="15s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.6;0.605;0.795;0.8;1"/></text>
<text x="550" y="345" fill="#263238" opacity="0"><tspan font-weight="700" fill="#c62828">คนในวงเดียวกันอ่านได้</tspan> → MQTTs บน Eva Kit · ตารางบทบาท<animate attributeName="opacity" dur="15s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.8;0.805;1"/></text>
</g>
</svg>
</div>

ภาพวนให้ดูทีละจุด ห้าจุดนี้คือสิ่งที่กิจกรรม 1 ถึง 4 ของวันนี้จะแก้ทีละอย่าง

<div class="credit">สรุปจากใบงานคาบ 14 · กิจกรรม 1 → 4 แก้ทีละจุด</div>

---

<!-- _class: sec -->

<div class="when">0:20 – 0:50 · โค้ชสาธิต: ถอดปลั๊กเราเตอร์</div>

# ปูพื้นก่อนลงมือ: สี่ภาพของความเสถียร

<div class="anim-in">
<table class="prep" style="width:100%;table-layout:fixed;border-collapse:collapse;font-size:.68em;line-height:1.3;color:#fff">
<thead><tr><th style="width:17%">ภาพ</th><th style="width:27%">โค้ชทำ (1 นาที)</th><th style="width:29%">ผู้เรียนลอง (3 นาที)</th><th style="width:27%">ได้อะไร</th></tr></thead>
<tbody>
<tr><td><b>1 ต่อใหม่แบบถอยห่าง</b></td><td>ถอดปลั๊กเราเตอร์ระหว่างรัน ถามห้องว่า "บอร์ดควรรอกี่วินาทีก่อนลองต่อใหม่"</td><td>เปิด <code>aiot-s12-03-reconnect-backoff</code> กด Run on Emulator ดู ครั้งถัดไปรออีก (ms) ไต่ 2000 → 4000 → 8000</td><td>เขียนลูปต่อใหม่ที่ไม่รัว broker และกลับมารอสั้นเมื่อต่อได้แล้ว</td></tr>
<tr><td><b>2 heartbeat กับ alert</b></td><td>ชี้สามการ์ด ถามห้องว่า "ค่านิ่งเพราะสบายดี หรือเพราะบอร์ดหลุด ดูจากอะไร"</td><td>เปิด <code>aiot-s12-04-heartbeat-and-alert</code> ดู beat เพิ่มสม่ำเสมอ alert ขึ้นเฉพาะตอนค่าข้ามเส้นแดง</td><td>แยกสัญญาณ "ยังอยู่" ออกจาก "เปลี่ยน" จอจึงบอกได้ว่าบอร์ดหลุด ไม่ใช่แค่ค่านิ่ง</td></tr>
<tr><td><b>3 จอรอดเน็ตหลุด</b></td><td>ชี้เส้นฟ้ากับเส้นเขียว ถามห้องว่า "จอโชว์ -19 °C เฉย ๆ ตอนเน็ตหลุด คนหน้างานเข้าใจว่าอะไร"</td><td>เปิด <code>aiot-s12-05-hmi-survives-offline</code> ลากสไลเดอร์ ดูค่าบนจอเปลี่ยนทันที ส่วน ส่งไม่ออก ไต่ขึ้น</td><td>จอหน้างานใช้ได้ต่อตอนเน็ตหลุด และบอกคนหน้างานว่าค่านี้ค้างมานานเท่าไร</td></tr>
<tr><td><b>4 รับทราบไม่เท่ากับแก้</b></td><td>ชี้ภาพแถบหายแต่โล่ยังแดง ถามห้องว่า "กดรับทราบแล้ว ปัญหาหายไหม"</td><td>ใน Scene เลือก ถังน้ำเล็ก เปิดแผงช่าง กด ใบรับรองของ VT-1 หมดอายุ แล้วกด รับทราบ</td><td>ทำปุ่มรับทราบที่ปิดเสียงได้ แต่สถานะเตือนอยู่จนเหตุหายจริง</td></tr>
</tbody></table>
<p style="font-size:.8em;margin-top:.5em">รวมราว 16 นาที · วิดีโอ 2 คลิป ดูเป็นการบ้าน</p>
</div>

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

กับดักสองข้อ: ถ้า<b>ลืมรีเซ็ต</b> หลุดครั้งหน้าจะเริ่มที่เพดานเลย · ถ้า<b>ไม่ถอยห่าง</b> บอร์ด 13 ตัวจะรัว broker พร้อมกันตอน Scene เพิ่งเปิด

<div class="credit">ตัวเลขตามตัวอย่าง <a href="https://ide.bentoedge.com/?example=aiot-s12-03-reconnect-backoff" target="_blank">aiot-s12-03-reconnect-backoff</a> · เพดานตั้งเองตามที่ผู้ใช้รอได้</div>

---

## ลองเล่น: ถอยห่างแล้วรีเซ็ต

<div class="play">
<div>
<div class="shot"><img src="img/course/s13-backoff-emu.webp" alt="BENTO Emulator รัน aiot-s12-03 ราว 45 วินาที ป้ายสายตอนนี้ offline ครั้งถัดไปรออีก 32000 ms ลองมาแล้ว 4 ครั้ง กราฟขั้นบันได ① Run on Emulator ② ป้ายสามช่อง ③ กราฟ"></div>
<div class="credit">ภาพจาก BENTO IDE (BENTO Emulator) · <a href="https://ide.bentoedge.com/?example=aiot-s12-03-reconnect-backoff" target="_blank">aiot-s12-03-reconnect-backoff</a> · เลขตรงกับขั้นทางขวา</div>
</div>
<div>
<ol class="steps">
<li><span>เปิดลิงก์ <a href="https://ide.bentoedge.com/?example=aiot-s12-03-reconnect-backoff" target="_blank"><code>aiot-s12-03-reconnect-backoff</code></a><br>กด <b>Open in Python</b><br>กด <b>Run on Emulator</b> (ถ้า IDE ให้เลือกบอร์ด คลิกการ์ด <b>PSoC Edge Eval Kit (Eva Kit)</b>)</span></li>
<li><span>ดูป้าย <b>สายตอนนี้</b> ขึ้น offline เอง (ชื่อผู้ใช้กับรหัสผ่านบรรทัด 26–27 ยังเป็นตัวยึด broker จึงปฏิเสธ ไม่ต้องแก้)<br>ดู <b>ครั้งถัดไปรออีก (ms)</b> ไต่ขึ้น<br>ดู <b>ลองมาแล้ว (ครั้ง)</b> เพิ่มทีละ 1</span></li>
<li><span>อ่านกราฟล่าง: ขั้นบันไดคือระยะที่นัดไว้ 2 → 4 → 8 → 16 → 32 → 60 วินาที</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> 2000 → 4000 → 8000 … ไต่ขึ้นเองโดยไม่ต้องปิดอะไร · ในโค้ด บรรทัด 176 คือจุดคูณสอง บรรทัด 169 (ใต้ <code>if online:</code>) คือจุดรีเซ็ตเมื่อต่อได้</div>
</div>
</div>

---

## heartbeat บอกว่า "ยังอยู่" ส่วน alert บอกว่า "เปลี่ยน"

<div class="cols">
<div class="c55">
<div class="anim-in">
<div class="card" style="background:#546e7a;font-size:.8em;margin-bottom:10px"><b>heartbeat · เดินตามรอบเวลา</b>ค่านิ่งก็ส่ง ฝั่งรับนับเวลาเอง ถ้าเงียบเกิน <b style="display:inline">3 เท่าของคาบส่ง</b> ให้ขึ้น "Eva เงียบ"</div>
<div class="card" style="background:#c62828;font-size:.8em;margin-bottom:10px"><b>alert · เดินตามเหตุการณ์</b>ส่งเฉพาะตอนสถานะเปลี่ยน มีช่วงเว้น ไม่ยิงรัวตอนค่าแกว่งแถวเกณฑ์</div>
<div class="card" style="background:#124e78;font-size:.8em"><b>ตัวเฝ้าลูป (ระดับแอป)</b>เก็บเวลารอบล่าสุดของลูปหลัก ถ้าลูปไม่เดินเกินกำหนด ให้เตือน "ลูปค้าง"</div>
</div>
</div>
<div>
<div class="shot"><img src="img/ex/aiot-s12-04-heartbeat-and-alert.webp" alt="beat 2 alert 1 กลั้นไว้ 1" style="max-height:280px"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=aiot-s12-04-heartbeat-and-alert" target="_blank">aiot-s12-04-heartbeat-and-alert</a></div>
</div>
</div>

---

## ลองเล่น: สอง timer ในบอร์ดเดียว

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-s12-04-heartbeat-and-alert.webp" alt="สถานะ OK ค่า 1.0 beat 2 alert 1 กลั้นไว้ 1 แถบถึง heartbeat ใบถัดไป"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=aiot-s12-04-heartbeat-and-alert" target="_blank">aiot-s12-04-heartbeat-and-alert</a> (ไฟล์นี้ไม่ต่อเน็ต)</div>
</div>
<div>
<ol class="steps">
<li><span>เปิดลิงก์ <a href="https://ide.bentoedge.com/?example=aiot-s12-04-heartbeat-and-alert" target="_blank"><code>aiot-s12-04-heartbeat-and-alert</code></a><br>กด <b>Open in Python</b><br>กด <b>Run on Emulator</b></span></li>
<li><span>ดูแถบ <b>ถึง heartbeat ใบถัดไป</b> เต็มแล้ว beat เพิ่ม 1</span></li>
<li><span>ดู <b>alert</b> ขึ้นเฉพาะตอนค่าข้ามเส้นแดง ข้ามซ้ำเร็วไปจะถูก <b>กลั้นไว้</b></span></li>
<li><span>ถามตัวเอง: ถ้า beat หยุด ฝั่งรับควรรอนานเท่าไรก่อนขึ้น "Eva เงียบ"</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> beat มาสม่ำเสมอ alert มาเป็นครั้งคราว · ภาพนี้จบที่ beat 2 · alert 1 · กลั้นไว้ 1</div>
</div>
</div>

---

## จอรอดเน็ตหลุด: ลูปจอแยกจากลูปเน็ต

<div class="duo">
<figure><img src="img/ex/aiot-s12-05-hmi-survives-offline.webp" alt="จอที่ลากสไลเดอร์ได้ เส้นฟ้าคือค่าบนจอ เส้นเขียวคือค่าที่ส่งออกได้จริง"><figcaption>ลูปจอเดินต่อ เส้นฟ้า (ค่าบนจอ) ยังขยับ · เส้นเขียว (ส่งออกจริง) ตกพื้นเมื่อเน็ตหลุด</figcaption></figure>
<figure><img src="img/course/app-stale.webp" alt="แอปขึ้นขาดการติดต่อ 18 วินาที ค่าเก่า" style="max-height:300px"><figcaption>ค่าที่ไม่อัปเดตต้องบอกว่าค้าง พร้อมเวลา (แม่แบบแอปคาบ 12)</figcaption></figure>
</div>

<div class="warn">จอโชว์ "-19 °C" เฉย ๆ ตอนเน็ตหลุด คนหน้าเครื่องตัดสินใจผิด · ให้ขึ้น "-19 °C · ค้าง 2 นาที"</div>

<div class="credit">ภาพจาก BENTO Emulator และแม่แบบ Mobile App ของคอร์ส</div>

---

## ลองเล่น: ถอดเน็ตแล้วอะไรรอด

<div class="play">
<div>
<div class="shot"><img src="img/course/s13-offline-emu.webp" alt="BENTO Emulator รัน aiot-s12-05 ค่าที่กำลังเฝ้าดู 25 สไลเดอร์ลากเพื่อเปลี่ยนค่า ป้าย net offline ส่งไม่ออก 9 ① Run on Emulator ② ค่าและสไลเดอร์ ③ net และส่งไม่ออก"></div>
<div class="credit">ภาพจาก BENTO IDE (BENTO Emulator) · <a href="https://ide.bentoedge.com/?example=aiot-s12-05-hmi-survives-offline" target="_blank">aiot-s12-05-hmi-survives-offline</a> · เลขตรงกับขั้นทางขวา · ในภาพตั้ง BROKER เป็นชื่อที่ต่อไม่ได้เพื่อให้เห็นออฟไลน์ · ป้ายสถานะลิงก์แบบเต็มดู <a href="https://ide.bentoedge.com/?example=aiot-s09-06-link-panel-hmi" target="_blank">aiot-s09-06-link-panel-hmi</a></div>
</div>
<div>
<ol class="steps">
<li><span>เปิดลิงก์ <a href="https://ide.bentoedge.com/?example=aiot-s12-05-hmi-survives-offline" target="_blank"><code>aiot-s12-05-hmi-survives-offline</code></a><br>กด <b>Open in Python</b><br>กด <b>Run on Emulator</b></span></li>
<li><span>ลากสไลเดอร์ <b>ลากเพื่อเปลี่ยนค่า</b><br>ดูเลข <b>ค่าที่กำลังเฝ้าดู</b> เปลี่ยนตามทันที<br>ดูเส้นฟ้าบนกราฟล่างขยับตาม</span></li>
<li><span>ดูป้าย <b>net: offline</b> (ชื่อผู้ใช้กับรหัสผ่านบรรทัด 31–32 ยังเป็นตัวยึด broker จึงปฏิเสธ เหมือนเน็ตหลุดตั้งแต่เริ่ม ไม่ต้องแก้)<br>ดูตัวนับ <b>ส่งไม่ออก</b> ไต่ขึ้น</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอไม่ค้างเลยแม้ส่งไม่ออก ตัวนับส่งไม่ออกไต่ขึ้นทุก 3 วินาที เส้นเขียว (ส่งออกจริง) อยู่ที่พื้น · คนหน้างานรู้ทั้ง "ค่าเท่าไร" และ "ออกไปแล้วหรือยัง"</div>
</div>
</div>

---

## รับทราบ ไม่เท่ากับ แก้

<div class="fig"><img src="img/guide/trust_ack_tank_th.svg" alt="เหตุเกิด กดรับทราบ แถบหายแต่ปุ่มรูปโล่ยังแดง ต่ออายุใบรับรองแล้วจึงปกติทั้งหมด" style="width:100%;max-height:300px"></div>

ปุ่มรับทราบปิดแถบหรือเสียงได้ แต่<b>สถานะเตือนต้องอยู่จนเหตุหายจริง</b> จอของเราก็ใช้หลักเดียวกัน

<div class="credit">คู่มือ BENTO Scene บทที่ 9 แผงความปลอดภัย</div>

---

## ลองเล่น: ใบรับรองของ VT-1 หมดอายุ

<div class="play">
<div>
<div class="shot"><img src="img/guide/bs_sec_alert.webp" alt="แถบเตือนเหนือภาพระบบ ใบรับรองของเซนเซอร์สั่นไม่มี VT-1 หมดอายุ ปุ่มรับทราบ" style="max-height:120px"></div>
<div class="shot"><img src="img/course/s13-trust.webp" alt="แผงความน่าเชื่อถือของอุปกรณ์ เมื่อใบรับรองของ VT-1 หมดอายุ ปุ่มโล่ 1 อันตราย อยู่แถวใต้แถบบน ข้าง PLC" style="max-height:290px"></div>
<div class="credit">ภาพจาก BENTO Scene · คู่มือ BENTO Scene บทที่ 9 · ทำที่ Scene อย่างเดียว ไม่ใช้บอร์ด</div>
</div>
<div>
<ol class="steps">
<li><span>กด <b>เปลี่ยนระบบ</b><br>เลือก <b>ถังน้ำเล็ก</b><br>กด <b>แผงช่าง</b> ที่แถบบน (แผง <b>เหตุขัดข้อง</b> ขึ้นทางขวาล่าง)</span></li>
<li><span>ที่แผง <b>เหตุขัดข้อง</b> กด <b>ใบรับรองดิจิทัลของ VT-1 หมดอายุ</b> แถบเตือนขึ้นเหนือภาพ</span></li>
<li><span>กด <b>รับทราบ</b> ท้ายแถบเตือน แถบหาย</span></li>
<li><span>กดปุ่มโล่ในแถวใต้แถบบน ข้าง <b>PLC</b> (ขึ้น 1 อันตราย) แผงความน่าเชื่อถืออุปกรณ์เปิดทางขวา</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> แถบหายแล้ว แต่โล่ยังแดง 1 · แผงบอกที่มาของค่าทุกแถว เพราะทุกค่าเป็นค่าจำลองหรือค่าที่อุปกรณ์รายงานเอง</div>
</div>
</div>

---

<!-- _class: sec -->

<div class="when">0:50 – 2:20 · ลงมือ (พัก 10 นาทีตอน 1:40)</div>

# กิจกรรมของวันนี้

<div class="flow"><b>กิจกรรม 1<br>ชื่อและตัวตน</b><i>→</i><b>กิจกรรม 2<br>ต่อใหม่ถอยห่าง</b><i>→</i><b>กิจกรรม 3<br>heartbeat + จอรอด</b><i>→</i><b>กิจกรรม 4<br>ความปลอดภัย</b><i>→</i><b>งานรวม<br>ซ้อม + เหตุขัดข้อง</b></div>

<div class="lead">ไล่จากกิจกรรม 1 ขึ้นไป เพราะกิจกรรมหลังใช้ของจากกิจกรรมก่อน ติดตรงไหนเรียกโค้ช เดี๋ยวค่อย ๆ แกะด้วยกัน</div>

<div class="budget"><span>เซฟสำเนาที่รันได้ <b>ก่อนแก้</b></span><span>Eva Kit ผ่าน <b>งานรวมคาบ 5</b> แล้ว</span><span>Scene รุ่นเดียวกับ <b>Demo Day</b></span></div>

---

## กิจกรรม 1 ตั้งชื่ออุปกรณ์ให้ไม่ชนกับใคร

<div class="play">
<div>
<div class="duo">
<figure><img src="img/ex/aiot-s10-07-disconnect-frees-id.webp" alt="บอกลาให้ถูกวิธี ชื่อว่างทันทีหลังบอกลา"><figcaption><a href="https://ide.bentoedge.com/?example=aiot-s10-07-disconnect-frees-id" target="_blank"><code>aiot-s10-07-disconnect-frees-id</code></a></figcaption></figure>
<figure><img src="img/ex/aiot-s10-01-topic-design.webp" alt="ต้นไม้ของ topic"><figcaption><a href="https://ide.bentoedge.com/?example=aiot-s10-01-topic-design" target="_blank"><code>aiot-s10-01-topic-design</code></a></figcaption></figure>
</div>
<div class="credit">ภาพจาก BENTO Emulator · คู่มือ BENTO Scene ตอนที่ 43 ชื่อและตัวตน</div>
</div>
<div>
<ol class="steps">
<li><span>เปิด <code>aiot-s10-07-disconnect-frees-id</code> (ลิงก์ในภาพ) กด <b>Open in Python</b> กด <b>Run on Emulator</b><br>ดูรายการขั้นบนจอเปลี่ยนเป็นเขียวทีละข้อ</span></li>
<li><span>เขียนตารางชื่อ 3 ชิ้น: Eva Kit, reTerminal, Mobile App ชิ้นละหนึ่งแถว<br>เติม client id: บอร์ดที่จับคู่แล้วต่อด้วย <code>client_id=None</code> และใช้ชื่อที่จับคู่ (กติกาข้อ 4 ตาราง 4.0 ของคาบ 11)<br>Mobile App ใช้ <code>app-&lt;ชื่อบอร์ด&gt;-&lt;เลขสุ่ม&gt;</code> ทุกชื่อไม่เกิน 23 ไบต์ ใช้ตัวอักษร ตัวเลข <code>_</code> <code>-</code></span></li>
<li><span>ตรวจว่าไม่มีชิ้นไหนส่งเข้า <code>&lt;prefix&gt;sys/</code> เอง (กติกาข้อ 2)<br>ค้นทุกไฟล์ด้วย <code>password</code> <code>pass</code> <code>ssid</code> ต้องไม่มีค่าจริง</span></li>
<li><span>ถ้าบอร์ดพร้อม (Eva Kit) กดรันบอร์ดซ้ำทันที<br>ดูรายการ <b>บอร์ด</b> ใน Scene มีชื่อเราชื่อเดียวและไม่หลุดสลับ</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> บนจอ Emulator มีบรรทัด "ชื่อ … ว่างทันทีหลังบอกลา" และ "publish ตอนไม่ได้ต่อ = OSError ไม่ใช่ False" (ตามภาพ)<br><b>ผ่านเมื่อ</b> ตารางชื่อไม่ซ้ำกัน · โค้ดไม่มีรหัสผ่าน · บอกเพื่อนได้ว่าทำไมต้องเรียก <code>mqtt.disconnect()</code></div>
</div>
</div>

<div class="tip"><b>ไม่มีบอร์ด</b> ข้ามข้อ 4 แล้วอ่านโค้ดของตัวอย่าง บรรทัด 23 (<code>CLIENT_ID</code> ตัวเดียวทั้งสองรอบ) กับบรรทัด 124 (ต่อกลับด้วยชื่อเดิม) · ภารกิจ <code>meter_comm</code> (มิเตอร์ ID ซ้ำ ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 โดยตัวอย่างคือ <code>hmi-building-scene-basic</code>) ทำในหน้า "ทำภารกิจที่เริ่มด้วยของพัง"</div>

---

## ทำไมชื่อต้องไม่ซ้ำ: broker เตะตัวเก่าออก

<div class="fig">
<svg viewBox="0 0 1000 260" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:300px" role="img" aria-label="สองบอร์ดใช้ client id เดียวกัน ต่อเข้า broker สลับกัน ตัวใหม่เข้ามาตัวเก่าถูกเตะออก วนไปเรื่อย ๆ">
<rect x="30" y="20" width="230" height="80" rx="14" fill="#e3f2fd" stroke="#1e88e5" stroke-width="3"/><text x="145" y="55" font-size="19" font-weight="700" fill="#1565c0" text-anchor="middle">บอร์ดของเรา</text><text x="145" y="82" font-size="15" font-family="monospace" fill="#37474f" text-anchor="middle">id: eva-07</text>
<rect x="30" y="160" width="230" height="80" rx="14" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/><text x="145" y="195" font-size="19" font-weight="700" fill="#e65100" text-anchor="middle">บอร์ดของเพื่อน</text><text x="145" y="222" font-size="15" font-family="monospace" fill="#37474f" text-anchor="middle">id: eva-07</text>
<rect x="640" y="80" width="230" height="100" rx="16" fill="#ede7f6" stroke="#5e35b1" stroke-width="3"/><text x="755" y="125" font-size="20" font-weight="700" fill="#4527a0" text-anchor="middle">broker</text><text x="755" y="152" font-size="15" fill="#37474f" text-anchor="middle">ชื่อละหนึ่งที่</text>
<g stroke-width="6" fill="none">
<g><animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="1;1;0;0;1;1" keyTimes="0;0.45;0.46;0.95;0.96;1"/><path d="M262 60 C 450 60 500 110 638 120" stroke="#2e7d32"/></g>
<g opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.45;0.46;0.95;0.96;1"/><path d="M262 60 C 450 60 500 110 638 120" stroke="#c62828" stroke-dasharray="10 8"/></g>
<g opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.45;0.46;0.95;0.96;1"/><path d="M262 200 C 450 200 500 150 638 140" stroke="#2e7d32"/></g>
<g><animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="1;1;0;0;1;1" keyTimes="0;0.45;0.46;0.95;0.96;1"/><path d="M262 200 C 450 200 500 150 638 140" stroke="#c62828" stroke-dasharray="10 8"/></g>
</g>
<g font-size="17" font-weight="700" text-anchor="middle">
<text x="450" y="48" fill="#2e7d32">ต่ออยู่<animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="1;1;0;0;1;1" keyTimes="0;0.45;0.46;0.95;0.96;1"/></text>
<text x="450" y="48" fill="#c62828" opacity="0">ถูกเตะออก<animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.45;0.46;0.95;0.96;1"/></text>
<text x="450" y="228" fill="#c62828">ถูกเตะออก<animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="1;1;0;0;1;1" keyTimes="0;0.45;0.46;0.95;0.96;1"/></text>
<text x="450" y="228" fill="#2e7d32" opacity="0">ต่ออยู่<animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.45;0.46;0.95;0.96;1"/></text>
</g>
</svg>
</div>

ถ้าไม่เรียก `mqtt.disconnect()` ตอนเลิกใช้ ชื่อเดิมจะยังถูกจองจนครบเวลา keepalive · ความลับไม่อยู่ในโค้ด รหัส Wi-Fi ตั้งบนบอร์ดเท่านั้น

<div class="credit">คู่มือ BENTO Scene ตอนที่ 43 ชื่อและตัวตน</div>

---

## กิจกรรม 2 ทำให้ Eva Kit ต่อใหม่เองแบบถอยห่าง (reconnect + backoff)

<div class="play">
<div>
<div class="duo">
<figure><img src="img/course/s13-backoff-plain.webp" alt="จอจำลองของ aiot-s12-03 สายตอนนี้ offline ครั้งถัดไปรออีก 32000 ms ลองมาแล้ว 4 ครั้ง"><figcaption><a href="https://ide.bentoedge.com/?example=aiot-s12-03-reconnect-backoff" target="_blank"><code>aiot-s12-03-reconnect-backoff</code></a> หลังรันราว 45 วินาที</figcaption></figure>
<figure><img src="img/ex/aiot-s09-07-disconnect-rejoin.webp" alt="สั่งตัดเน็ตเองแล้วต่อกลับ is_connected False ip 0.0.0.0"><figcaption>ประกอบ <a href="https://ide.bentoedge.com/?example=aiot-s09-07-disconnect-rejoin" target="_blank"><code>aiot-s09-07-disconnect-rejoin</code></a></figcaption></figure>
</div>
<div class="credit">ภาพจาก BENTO Emulator</div>
</div>
<div>
<ol class="steps">
<li><span>เปิดตัวอย่าง <code>aiot-s12-03-reconnect-backoff</code> (ลิงก์ในภาพ)<br>กด <b>Open in Python</b><br>กด <b>Run on Emulator</b> โดยไม่แก้ชื่อผู้ใช้กับรหัสผ่าน (บรรทัด 26–27)</span></li>
<li><span>ดูป้าย <b>สายตอนนี้</b> ขึ้น offline เอง<br>ดู <b>ครั้งถัดไปรออีก (ms)</b> เป็น 2000 → 4000 → 8000</span></li>
<li><span>หาจุดคูณสอง (บรรทัด 176)<br>หาจุดรีเซ็ตใต้ <code>if online:</code> (บรรทัด 169)</span></li>
<li><span>เปิดไฟล์ Eva Kit ของ MVP แล้วคัดลอกแนวคิดนี้ไปใส่ตรงที่ต่อ MQTT<br>ตั้งเพดานของเราเอง (<code>BACKOFF_MAX_MS</code>) พร้อมเหตุผล: ผู้ใช้เรารอได้นานแค่ไหน</span></li>
<li><span>ถ้าบอร์ดพร้อม (Eva Kit) กด <b>Program to Device</b> ลง Eva Kit</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ใน Emulator ป้าย offline เลขรอไต่ขึ้นเอง (ภาพซ้าย: ราว 45 วินาที ขึ้น 32000 ms ลองมาแล้ว 4 ครั้ง)<br><b>ผ่านเมื่อ</b> บอกได้ว่าไฟล์ของเราคูณระยะที่บรรทัดไหน รีเซ็ตที่ไหน และเพดานเท่าไรเพราะอะไร</div>
</div>
</div>

<div class="tip"><b>ไม่มีบอร์ด</b> ข้ามข้อ 5 รัน Emulator กับไฟล์ MVP ของเราแทน · ถ้าบอร์ดพร้อม (โค้ชสาธิต) โค้ชปิด Scene 30 วินาทีแล้วเปิดกลับ ดูว่า Eva Kit ต่อกลับเอง ผลบนจอโค้ชเฉลย · กับดักคือลืมรีเซ็ตระยะห่าง (อ่านหัวไฟล์ตัวอย่าง)</div>

---

## กิจกรรม 3 ส่ง heartbeat และทำให้จอรอดเน็ตหลุด

<div class="play">
<div>
<div class="duo">
<figure><img src="img/ex/aiot-s12-04-heartbeat-and-alert.webp" alt="heartbeat กับ alert"><figcaption><a href="https://ide.bentoedge.com/?example=aiot-s12-04-heartbeat-and-alert" target="_blank"><code>aiot-s12-04-heartbeat-and-alert</code></a></figcaption></figure>
<figure><img src="img/ex/aiot-s12-05-hmi-survives-offline.webp" alt="จอรอดเน็ตหลุด"><figcaption><a href="https://ide.bentoedge.com/?example=aiot-s12-05-hmi-survives-offline" target="_blank"><code>aiot-s12-05-hmi-survives-offline</code></a></figcaption></figure>
</div>
<div class="credit">ภาพจาก BENTO Emulator · ป้ายสถานะลิงก์ดู <a href="https://ide.bentoedge.com/?example=aiot-s09-06-link-panel-hmi" target="_blank"><code>aiot-s09-06-link-panel-hmi</code></a></div>
</div>
<div>
<ol class="steps">
<li><span>เปิดสองตัวอย่างในภาพ กด <b>Open in Python</b> แล้ว <b>Run on Emulator</b> ดู beat เพิ่ม · alert ขึ้นเฉพาะตอนข้ามเส้นแดง · ตัวนับ <b>ส่งไม่ออก</b> ไต่ขึ้น</span></li>
<li><span>ในไฟล์ Eva Kit ของ MVP ใช้ timer ตัวหนึ่งส่ง heartbeat ตามรอบเวลา<br>ใช้อีกตัวส่ง alert เฉพาะตอนสถานะเปลี่ยน มีช่วงเว้น</span></li>
<li><span>ในแอปคาบ 12 ตั้ง <code>STALE_S</code> ใน <code>CONFIG</code> ของ <code>app.js</code> เป็น 3 เท่าของคาบส่ง</span></li>
<li><span>ถ้าบอร์ดพร้อม (โค้ชสาธิต) ถอดไฟ Eva Kit แล้วปิดเราเตอร์<br>ดูจอ reTerminal ยังแตะได้ และค่าที่ค้างขึ้นว่าค้าง</span></li>
<li><span>ไอเดีย watchdog: เก็บเวลารอบล่าสุดของลูปหลัก ไม่เดินเกินกำหนดให้เตือนบนจอ</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ใน Emulator จอไม่ค้างแม้ส่งไม่ออก ตัวนับไต่ขึ้นทุก 3 วินาที (<code>SEND_EVERY_MS</code> บรรทัด 47 ของ 05) · beat ทุก 2 วินาที (<code>HEARTBEAT_MS</code> บรรทัด 22 ของ 04)<br><b>ผ่านเมื่อ</b> ชี้ได้ว่า heartbeat กับ alert ใช้ timer คนละตัว · บอกได้ว่าค่าที่ค้างขึ้นข้อความอะไร</div>
</div>
</div>

<div class="tip"><b>ไม่มีบอร์ด</b> ข้ามข้อ 4 ดูภาพแอป "ขาดการติดต่อ … (ค่าเก่า)" ในหน้าการ์ดเหตุขัดข้อง · ถ้าบอร์ดพร้อม จอ reTerminal ขึ้น "Eva เงียบ" แอปขึ้น "ขาดการติดต่อ" ผลบนจอโค้ชเฉลย · Eva Kit 1.13.x ไม่มี watchdog ให้โปรแกรมใช้ ใช้ตัวเฝ้าระดับแอป · เริ่มใหม่ด้วย <code>machine.soft_reset()</code> (ตัวแปรหายหมด ไม่ใช่รีเซ็ตชิป)</div>

---

<!-- _class: brk -->

# พัก 10 นาที

ก่อนลุก: เซฟสำเนาที่รันได้ และจดว่ากิจกรรม 1–3 ผ่านกี่กิจกรรม

---

## กิจกรรม 4 ปิดช่องทางให้ปลอดภัย 4 ชั้น

<div class="trio anim-in" style="grid-template-columns:repeat(4,1fr)">
<figure><img src="img/guide/tls_boards.webp" alt="ป้าย TLS ข้างชื่อบอร์ดในแผงต่อบอร์ด"><figcaption style="font-size:.72em"><b>① MQTTs บน Eva Kit</b> ป้าย TLS ข้างชื่อบอร์ด</figcaption></figure>
<figure><img src="img/ex/hmi-elder-care-scene-basic.webp" alt="จอที่สั่งได้เรื่องเดียวคือรับทราบเตือน"><figcaption style="font-size:.72em"><b>② บทบาทและคีย์</b> จอที่อ่านเป็นหลัก สั่งได้เรื่องเดียว</figcaption></figure>
<figure><img src="img/course/s13-trust.webp" alt="แผงความน่าเชื่อถือของอุปกรณ์"><figcaption style="font-size:.72em"><b>③ แผงความปลอดภัย</b> รับทราบแล้วโล่ยังแดง</figcaption></figure>
<figure><img src="img/guide/hmi_check_first.webp" alt="รายงานตรวจ BENTO App ตามมาตรฐาน มี PASS และ FAIL"><figcaption style="font-size:.72em"><b>④ ตรวจ 13 ข้อ</b> แก้ข้อที่ FAIL</figcaption></figure>
</div>

<div class="boss" style="margin-top:.4em"><b>ผ่านเมื่อ</b> ตารางบทบาทครบ 4 ชิ้น · ผลตรวจไม่มี FAIL ในข้อ 7 (ไม่มีรหัสผ่านในโค้ด) และข้อ 8 (มีบรรทัด <code># SECURITY:</code>) · อธิบายได้ว่าป้ายเข้ารหัสสองแบบมาจากไหน (ทาง A ป้าย TLS ข้างชื่อบอร์ดใน Scene · ทาง B ป้าย "ช่องเข้ารหัสพร้อม" บนจอ Eva Kit ถ้าบอร์ดพร้อม โค้ชสาธิต)</div>

<div class="tip"><b>ไม่มีบอร์ด</b> ① เปิด <code>aiot-s11-07-real-reading-over-tls</code> ใน Emulator อ่านโค้ดบรรทัด 99–107 ว่าป้ายขึ้นเมื่อไร (บรรทัด 100 "ต่อไม่ได้ ..." · บรรทัด 106 "ช่องเข้ารหัสพร้อม") ② ถึง ④ ทำที่ Scene กับ IDE อย่างเดียว</div>

<div class="credit">ภาพจาก BENTO Scene และ BENTO Emulator · คู่มือ BENTO Scene บทที่ 9 ตอนที่ 21 และ 44</div>

---

## ① MQTTs บน Eva Kit เท่านั้น ② ใครอ่าน ใครสั่ง

<div class="cols">
<div class="c45">
<div class="duo">
<figure><img src="img/ex/aiot-s11-07-real-reading-over-tls.webp" alt="ค่าจริงส่งแบบเข้ารหัส"><figcaption>ทาง B <a href="https://ide.bentoedge.com/?example=aiot-s11-07-real-reading-over-tls" target="_blank"><code>aiot-s11-07-real-reading-over-tls</code></a></figcaption></figure>
<figure><img src="img/ex/aiot-s11-05-wait-for-connected.webp" alt="connect คืนค่าก่อนต่อเสร็จ"><figcaption>รอ <code>is_connected</code> ก่อนเชื่อ</figcaption></figure>
</div>
<p style="font-size:.7em">ทาง A <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s05-mqtt-mqtts/examples/s05_scene_tls_publish.py" target="_blank"><code>s05_scene_tls_publish.py</code></a> พอร์ต TLS ของ Scene · แนะนำ Eva Kit 1.13.2 ขึ้นไป · reTerminal 2.3.3 ขึ้นไปจับคู่แล้วต่อ TLS ได้ · ก่อน 2.3.3 ใช้ MQTT ธรรมดา: สาธิต MQTTs ของ Eva แยกช่วง แล้วรันทั้งชุดตอนโหมด TLS ปิด</p>
<div class="credit">ภาพจาก BENTO Emulator</div>
</div>
<div>

| ชิ้น | อ่านอะไร | สั่งอะไรได้ |
|---|---|---|
| <span class="dev eva">Eva Kit</span> | คำสั่งของตัวเอง 1 topic | ส่งค่าและ heartbeat |
| <span class="dev ret">reTerminal</span> | ทุก topic ของสาย | เรื่องเดียวที่จำเป็น เช่น รับทราบ |
| <span class="dev app">Mobile App</span> | ค่าสรุปและเตือน | มือถือทางสะพานอ่านอย่างเดียว คำสั่ง (รับทราบ) ส่งจากแอปโหมด scene บนโน้ตบุ๊ก Scene หรือจากจอ reTerminal |
| <span class="dev scene">Scene</span> | ทุกอย่าง | ตามบทบาทเจ้าของ |

<div class="warn">ถ้าทุกชิ้นใช้กุญแจเดียวกัน กุญแจรั่วครั้งเดียวก็สั่งได้ทุกอย่าง · ให้สิทธิ์เท่าที่ต้องใช้</div>

</div>
</div>

---

<!-- video:RZt9xdVh9Qk -->
## ดูวิดีโอ: What is Mutual TLS (mTLS)?

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/RZt9xdVh9Qk" title="What is Mutual TLS (mTLS)?" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>What is Mutual TLS (mTLS)?</b><br>ช่อง F5 DevCentral Community · ราว 2 นาที<br><a href="https://www.youtube.com/watch?v=RZt9xdVh9Qk" target="_blank" rel="noopener">youtube.com/watch?v=RZt9xdVh9Qk</a></p>
<p><b>ดูอะไร:</b> สังเกตว่าใน mTLS ทั้งสองฝั่งต้องยื่นใบรับรองให้อีกฝั่งตรวจ</p>
<p><b>ดูแล้วตอบ:</b> ถ้าใบรับรองของบอร์ดหมดอายุ broker จะทำอย่างไร และจอของเราควรบอกอะไร</p>
</div>
</div>

---

<!-- /video:RZt9xdVh9Qk -->

## ④ ตรวจ BENTO App ตามมาตรฐาน 13 ข้อ

<div class="play">
<div>
<div class="shot" style="margin:0 0 8px"><img src="img/course/s13-download-py.webp" alt="แถบเครื่องมือแถวที่สองของ BENTO IDE บอร์ด reTerminal: Program to Device, Install BENTO, ไอคอน Download .py เลข 1" style="max-height:80px"></div>
<div class="duo">
<figure><img src="img/guide/hmi_check_first.webp" alt="รายงานรอบแรก ยังไม่ผ่าน ข้อ 1 2 5 6 8 FAIL"><figcaption>รอบแรก: ยังไม่ผ่าน FAIL 5 ข้อ พร้อมบรรทัดที่พบ</figcaption></figure>
<figure><img src="img/guide/hmi_check_fixed.webp" alt="รายงานหลังแก้ข้อ 1 และ 5 เป็น PASS"><figcaption>หลังแก้ข้อ 1 กับ 5: PASS แล้ว เหลือ 2 6 8</figcaption></figure>
</div>
<div class="credit">บน: BENTO IDE เลข 1 ตรงกับขั้น 1 · ล่าง: ภาพจาก BENTO Scene · คู่มือ BENTO Scene ตอนที่ 21</div>
</div>
<div>
<ol class="steps">
<li><span>ใน BENTO IDE เปิดไฟล์จอ reTerminal<br>กดปุ่ม <b>Download .py</b> ทางขวาของ Program to Device (ถ้าแถบแคบ จะเหลือไอคอนลูกศรลง ชี้เมาส์แล้วขึ้น ดาวน์โหลดไฟล์ที่เปิดอยู่) ได้ไฟล์ <code>main.py</code></span></li>
<li><span>ใน Scene เปิดระบบของสายเราไว้ก่อน (ข้อ 2 ตรวจ topic ตามระบบที่เปิดอยู่)<br>กด <b>ไฟล์ › ตรวจ BENTO App ตามมาตรฐาน…</b><br>เลือกไฟล์ที่ดาวน์โหลด</span></li>
<li><span>แก้ข้อที่ FAIL ทีละข้อ ตามบรรทัดที่รายงานชี้</span></li>
<li><span>กด <b>Download .py</b> อีกครั้ง<br>ใน Scene กด <b>ตรวจอีกไฟล์</b> แล้วเลือกไฟล์ใหม่<br>ข้อ 10–13 ดูตอนรันจริง</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> รายงานรายข้อ PASS หรือ FAIL พร้อมบรรทัดที่พบ (ภาพรอบแรก: FAIL ข้อ 1 2 5 6 8) · ทำที่ Scene กับ IDE อย่างเดียว ไม่ใช้บอร์ด<br><b>ต้องผ่านแน่ ๆ</b> ข้อ 7 ไม่มีรหัสผ่านในโค้ด · ข้อ 8 มีบรรทัด <code># SECURITY:</code> · ข้อ 2 FAIL บ่อย: topic ต้องเป็น PREFIX + topic ที่ระบบมี</div>
</div>
</div>

---

## ดูบอร์ดที่เงียบ แต่จอยังเหมือนสด (ผสมจริง + จำลอง)

<div class="quest"><b class="lv">ผสมจริง + จำลอง</b> เห็นว่าบอร์ดจริงที่เงียบไปไม่ทำให้ Scene กลับไปใช้ค่าจำลองเอง<br><b>ทำ:</b> ① ถ้าบอร์ดพร้อม (โค้ชสาธิต) ทำขั้น C ของหน้า ผสมจริง + จำลอง ให้บอร์ดส่งค่าแทนอุปกรณ์ ② หยุดโปรแกรมบนบอร์ด ③ รอ 1 นาที ④ ดูอุปกรณ์ที่แทนไว้: ป้ายยังขึ้น <b>รับจากบอร์ดแล้ว</b> และเกจค้างที่ค่าจริงค่าสุดท้าย (Scene ไม่กลับไปจำลองเอง) ⑤ ในแผง <b>บอร์ดจริงแทนอุปกรณ์</b> กด <b>กลับไปให้ Scene จำลอง</b> ⑥ ดูป้ายกลับเป็น <b>จำลอง</b> ⑦ ตอบ: จอยังดูเหมือนสด จะรู้ได้อย่างไรว่าบอร์ดหายไปแล้ว<br><b>ควรเห็น:</b> ④ ป้าย <b>รับจากบอร์ดแล้ว</b> เกจค้าง · ⑥ ป้าย <b>จำลอง</b> (ผลบนจอโค้ชเฉลย)<br><b>ไม่มีบอร์ด:</b> ข้าม ①–⑥ ทำ ⑦ เทียบกับตัวนับ <b>ส่งไม่ออก</b> ของ <code>aiot-s12-05-hmi-survives-offline</code><br><b>ผ่านเมื่อ:</b> มีบันทึก 1 บรรทัด: เวลาที่หยุด · ป้ายที่เห็น · วิธีที่จะรู้ว่าบอร์ดหาย (เช่น ดูเวลาของข้อความล่าสุดในแผงข้อความ MQTT หรือให้บอร์ดส่ง heartbeat)</div>

<div class="tip">ป้าย <b>จริง</b> / <b>จำลอง</b> และคอลัมน์ <b>ที่มา</b> บอกว่าค่ามาจากไหน ขั้นเต็มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/HYBRID_th.md" target="_blank">ผสมจริง + จำลอง</a> ขั้น D (แทน gateway หรือ PLC) จะมาทีหลัง</div>

---

## ใช้โบรกเกอร์ห้องเรียน broker.bentoedge.com

<div class="quest"><b class="lv">โบรกเกอร์ห้องเรียน</b> รู้ว่าความปลอดภัยของ broker เป็นส่วนหนึ่งของงานทนทาน<br><b>ทำ:</b> โบรกเกอร์ห้องเรียนไม่รับคนไม่ระบุตัว ต้องมีรหัสผ่าน และถ้าบัญชีเดียวมีเกิน 5 การเชื่อมต่อ จะถูกตัดตัวใหม่ ลองอ่านตารางอาการต่อไม่ได้ในกล่องแล้วเลือก 2 อาการมาเขียนว่าจะเตือนผู้ใช้อย่างไร<br><b>ผ่านเมื่อ:</b> มี 2 อาการพร้อมข้อความเตือนที่คนทั่วไปเข้าใจ</div>

<div class="tip">ทางหลักคือ TLS พอร์ต <code>8886</code> (ใบรับรองสาธารณะ ไม่ต้องติดตั้งไฟล์) ใช้ได้กับ Eva Kit · reTerminal โมดูล MQTT ใช้พอร์ต <code>1884</code> (ไม่เข้ารหัส) โค้ชบอกค่าที่ใช้ · Eva Kit ต้องเฟิร์มแวร์ 1.13.4 ขึ้นไป เฉพาะ <code>broker.bentoedge.com</code> เก่ากว่านั้นใช้ทางสำรอง <code>1884</code> (ไม่เข้ารหัส) <code>mosquitto</code> และ Python (paho 2) ใช้ได้ทั้งสองพอร์ต ส่วน MQTT Explorer ให้ใช้ทางจับคู่กับ Scene ตามเดิม หน้าเว็บใช้ <code>wss</code> <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/CLASS_BROKER_th.md" target="_blank">ค่าที่ต้องใช้ topic และเมื่อต่อไม่ได้</a></div>

---

## ทำภารกิจที่เริ่มด้วยของพัง (สนามของฉัน)

<div class="cols"><div>

<div class="quest"><b class="lv">หน้างานของกลุ่ม</b> ภารกิจที่เริ่มด้วยเหตุขัดข้อง และจอบอกเองว่าข้อมูลขาด<br><b>ทำ:</b> ① เปิดตัวอย่างของแถวเรา วาง 5 บรรทัดจาก Scene รันบน Emulator ② คลิก <code>on_&lt;id&gt;()</code> ใน OUTLINE ③ แท็บ <b>ภารกิจ</b> เลือกภารกิจของแถวเรา กด <b>เริ่ม</b> ④ ดูจอตอนของพัง ต้องบอกว่าข้อมูลขาด ไม่ใช่ค้างค่าเดิมหรือขึ้น 0 ⑤ กลุ่มที่ไม่มีแถวตรง กด <b>เซนเซอร์หยุดส่ง</b> ระหว่างภารกิจของตัวเอง<br><b>ควรเห็น:</b> การ์ดภารกิจขึ้น ผ่าน · ไม่ผ่าน · ยังตัดสินไม่ได้ (ผลกลุ่มเรา โค้ชเฉลยบนจอ)<br><b>ไม่มีบอร์ด:</b> ขั้นนี้ใช้ Emulator อยู่แล้ว<br><b>ผ่านเมื่อ:</b> ภาพผลภารกิจ และบอกได้ว่าจอรู้ได้อย่างไรว่าข้อมูลขาด</div>

| ระบบ | ตัวอย่าง | ภารกิจ (ฟังก์ชัน) |
|---|---|---|
| ฟาร์มผัก | <code>hmi-farm-scene-mid</code> (ของ Dev Kit อ่านใน Emulator เท่านั้น) | <code>fail_safe_soil</code> (บรรทัด 1029) · <code>plc_offline</code> (1033) |
| อาคาร | <code>hmi-building-scene-basic</code> | <code>meter_comm</code> (793) |
| สายบรรจุขวด | <code>hmi-industry-scene-basic</code> · <code>hmi-industry-scene-mid</code> | <code>oee_unknown</code> (630 · mid 844) |

<div class="tip">ตารางกลุ่มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/MY_SCENE_th.md" target="_blank">สนามของฉัน</a> · ทั้งสี่ภารกิจ ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 (oee_unknown เป็นของตัว mid ซึ่งอ่านและรันใน Emulator เท่านั้น)</div>

</div><div class="c40">
<div class="shot"><img src="img/course/myscene-s14-failsafe.webp" alt="เลข 1 แผง OUTLINE คลิก on_fail_safe_soil เลข 2 โค้ดของ on_fail_safe_soil คืนค่า soil_stale เลข 3 การ์ดภารกิจเซนเซอร์ดินไม่ส่งข้อมูลของ Scene 0.6.9" style="max-height:330px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 (รุ่นเก่า เลขบรรทัดในภาพไม่ตรงปัจจุบัน) ① OUTLINE ② <code>soil_stale()</code> ③ ผลของรุ่นนี้ โค้ชเฉลยบนจอ</div>
</div></div>

---

## หน้าความปลอดภัยของ Scene: ตั้งค่า › การเชื่อมต่อ › ความปลอดภัย

<div class="play">
<div class="shot"><img src="img/course/s14-security.webp" alt="หน้าความปลอดภัยของ BENTO Scene 0.6.9 สามจุด โหมดโบรกเกอร์ โหมด TLS และการเข้าถึง Modbus" style="max-height:470px"></div>
<div>
<p><b>ก่อนเริ่ม</b> ใน Scene กด <b>ตั้งค่า</b> เลือก <b>การเชื่อมต่อ</b> แล้วเลือก <b>ความปลอดภัย</b></p>
<ol class="steps">
<li><span><b>ใครเชื่อมต่อได้:</b> โหมดโบรกเกอร์และแถว <b>รับการเชื่อมต่อจาก</b> บอกว่าเครื่องไหนต่อเข้ามาได้</span></li>
<li><span><b>โหมด TLS ของโบรกเกอร์:</b> เลือกหนึ่งใน <b>ปิด</b> / <b>TLS ฝั่งโบรกเกอร์</b> / <b>mTLS</b><br>กด <b>บันทึกและเริ่มโบรกเกอร์ใหม่</b> (บอร์ดที่ต่ออยู่หลุดครู่หนึ่งแล้วต่อกลับเอง)</span></li>
<li><span><b>การเข้าถึง Modbus:</b> ช่อง <b>ระบบ</b> กับสวิตช์ <b>เปิดเซิร์ฟเวอร์ Modbus ของระบบนี้</b> (ใช้ตอนเตรียมตัว)</span></li>
</ol>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 IP ถูกปิดไว้</div>
</div>
</div>

---

## เพิ่มกุญแจที่อยู่ใน Secure Core (ความสามารถเพิ่มเติม ไม่บังคับ)

<div class="play">
<div>
<div class="duo">
<figure><img src="img/guide/w50_enrol_card_073_th.webp" alt="หน้า การรับบอร์ดเข้าระบบ ของ Scene 0.7.3 ลายนิ้วมือ CA คำขอที่รออยู่ ช่องระดับกุญแจ ปุ่มรับเข้า ไม่รับ และใบรับรองที่ออกแล้วพร้อมปุ่มถอนสิทธิ์" style="max-height:300px"><figcaption style="font-size:.7em">หน้า <b>การรับบอร์ดเข้าระบบ</b> (ภาพจำลองจากโค้ดหน้าจอของ Scene 0.7.3 บอร์ดในภาพเป็นบอร์ดสมมติ)</figcaption></figure>
<figure><img src="img/guide/tls_mtls_th.svg" alt="ลำดับการเชื่อมต่อ TLS และ mTLS กับ Scene" style="background:#fff"><figcaption>mTLS: บอร์ดส่งใบรับรองของตัวเองด้วย</figcaption></figure>
</div>
<div class="credit">ภาพจาก BENTO Scene · คู่มือ BENTO Scene ตอนที่ 48 และหัวข้อตัวตนของอุปกรณ์</div>
</div>
<div>
<ol class="steps">
<li><span>Scene: กด <b>ตั้งค่า › การเชื่อมต่อ › ความปลอดภัย</b><br>ที่ช่อง <b>โหมด TLS ของโบรกเกอร์</b> เลือก <b>mTLS: อุปกรณ์ต้องมีใบรับรอง</b><br>กด <b>บันทึกและเริ่มโบรกเกอร์ใหม่</b></span></li>
<li><span>ถ้าบอร์ดพร้อม (Eva Kit ที่จับคู่แล้ว) ที่ TERMINAL เรียก <code>mqtt.enrol()</code> พร้อมผู้สอน</span></li>
<li><span>กลับไปหน้าเดียวกัน หัวข้อ <b>การรับบอร์ดเข้าระบบ</b> (คำขอรอ 10 นาที)<br>เปิดหน้า <b>Secure Core Security</b> บนจอ Eva Kit<br>เทียบลายนิ้วมือทีละกลุ่ม ต่างกลุ่มไหน กด <b>ไม่รับ</b></span></li>
<li><span>ช่อง <b>ระดับกุญแจ</b> เลือกพร้อมผู้สอน<br>ตรงทุกกลุ่มแล้วกด <b>รับเข้า</b> แล้วใส่รหัสลับของเจ้าของเมื่อ Scene ถาม<br>รันไฟล์ทาง A ของคาบ 5 ใหม่</span></li>
</ol>
<div class="see" style="font-size:.66em"><b>ควรเห็น</b> การ์ดคำขอขึ้นใต้ <b>คำขอที่รออยู่</b> แล้วแถวขึ้นว่ายืนยันแล้ว (ผลบนจอโค้ชเฉลย) · <b>ไม่มีบอร์ด</b> อ่านหน้า <b>การรับบอร์ดเข้าระบบ</b> ในภาพ ตอบว่าลายนิ้วมือต้องตรงกันเพื่ออะไร</div>
<div class="warn" style="font-size:.62em"><code>mqtt.enrol()</code> ทำพร้อมผู้สอน · ต่ออายุด้วย <code>renew=True</code> ได้ครั้งละหนึ่งต่อการรีเซ็ต (เฟิร์มแวร์ Eva Kit 1.13.0 ขึ้นไป) · ใบรับรองบอกว่าบอร์ดไหนส่ง ไม่ได้บอกว่าเซนเซอร์วัดถูก · Eva Kit เก็บกุญแจใน secure core (Cortex-M33) เสียบ OPTIGA™ Trust M shield เพิ่มได้ (แยกซื้อ) · ห้ามปิด debug port ของบอร์ดห้อง (ย้อนกลับไม่ได้)</div>
</div>
</div>

---

<!-- _class: sec -->

<div class="when">2:20 – 2:45 · งานรวม (ระดับ 5)</div>

# ซ้อมสาธิต + ซ้อมเหตุขัดข้อง (งานรวม)

<div class="lead">ให้ของพังตอนซ้อมวันนี้ เราจะได้แก้ก่อนสาธิตจริงต่อหน้ากรรมการ</div>

<div class="flow"><b>สาธิต 5:00<br>ตามโจทย์ MVP ข้อ 8</b><i>→</i><b>โค้ชสุ่ม<br>ทำให้พัง 1 อย่าง</b><i>→</i><b>พูด + ชี้<br>ว่าระบบรู้ตัว</b><i>→</i><b>ไปต่อ<br>SIM หรือคลิปสำรอง</b></div>

<div class="boss" style="color:#37474f"><b>ผ่านเมื่อ</b> สาธิตจบภายใน 5:00 · ตอนของพัง จอบอกได้เองว่าพังตรงไหน และกู้หรือข้ามไปได้ภายใน 30 วินาที · มีคลิปสำรอง</div>

---

## การ์ดเหตุขัดข้อง (โค้ชสุ่มหยิบ ไม่บอกก่อน)

<div class="cards anim-in">
<div class="card" style="background:#5e35b1"><b>ปิด Scene</b>จอ reTerminal ขึ้นออฟไลน์หรือ SIM · Eva ถอยห่างแล้วต่อกลับเอง</div>
<div class="card" style="background:#1e88e5"><b>ถอดไฟ Eva</b>จอ reTerminal ขึ้น "Eva เงียบ" แอปขึ้น "ขาดการติดต่อ" ภายในเวลาที่ตั้ง</div>
<div class="card" style="background:#ef6c00"><b>ปิด Wi-Fi มือถือ</b>แอปบอกว่าไม่ได้ต่อ ไม่ใช่โชว์ค่าเก่าเหมือนค่าสด</div>
<div class="card" style="background:#c62828"><b>การ์ดเปล่า</b>ไม่มีอะไรพัง สาธิตให้จบใน 5:00</div>
</div>

<div class="trio" style="margin-top:.5em">
<figure><img src="img/ex/hmi-security-scene-basic.webp" alt="จอขึ้น SIM NO BROKER"><figcaption style="font-size:.7em">ปิด Scene: ป้าย SIM สีเหลือง</figcaption></figure>
<figure><img src="img/course/app-stale.webp" alt="แอปขึ้นขาดการติดต่อ ค่าเก่า"><figcaption style="font-size:.7em">ถอดไฟ Eva: "ขาดการติดต่อ"</figcaption></figure>
<figure><img src="img/course/app-scene-noconn.webp" alt="แอปป้ายหลุด กำลังต่อใหม่"><figcaption style="font-size:.7em">หลุดจาก broker: ป้าย "หลุด กำลังต่อใหม่..." (มือถือไม่มีเน็ตเลย ป้ายขึ้น "ไม่มีเน็ต")</figcaption></figure>
</div>

<div class="tip"><b>ไม่มีบอร์ด</b> ซ้อมกับ Emulator ปิด Scene เป็นเหตุขัดข้อง · การ์ดถอดไฟ Eva ใช้ภาพแอป "ขาดการติดต่อ" แทน</div>

---

## ของพังกลางสาธิต: 30 วินาทีพูดอะไร

<div class="cols">
<div>
<ol class="anim-in">
<li><b>บอกสิ่งที่เห็น</b> "ตอนนี้ Scene ปิดไป"</li>
<li><b>ชี้ว่าระบบรู้ตัว</b> "จอขึ้นออฟไลน์ ค่านี้ค้างมา … วินาที" (อ่านจากจอ)</li>
<li><b>บอกว่าระบบทำอะไรต่อ</b> "Eva กำลังลองต่อใหม่ โดยรอนานขึ้นทีละเท่า"</li>
<li><b>ไปต่อ</b> สลับโหมด SIM หรือเปิดคลิปสำรอง</li>
</ol>
<div class="warn">อัดคลิปสำรองของเส้นทางเต็มให้เสร็จวันนี้ เก็บในเครื่อง เปิดได้โดยไม่ใช้เน็ต</div>
</div>
<div class="c40">
<div class="shot"><img src="img/ex/aiot-s12-05-hmi-survives-offline.webp" alt="จอที่ยังทำงานตอนเน็ตหลุด" style="max-height:250px"></div>
<div class="tip">ของพังแล้วจอบอกได้ว่าพังตรงไหน นั่นคือการโชว์ความเสถียร</div>
</div>
</div>

---

## ติดขัด?

| อาการ | ลองทำ |
|---|---|
| ต่อติดแล้วหลุดสลับกัน | client id ซ้ำ · บอร์ดที่จับคู่ต่อด้วย `client_id=None` ชื่อที่จับคู่ซ้ำเพื่อนให้จับคู่ใหม่ด้วยเลขโต๊ะตัวเอง · เรียก `mqtt.disconnect()` ตอนเลิกใช้ |
| ปิด Scene แล้วบอร์ดค้างนาน | ทดสอบ IP ก่อน และใส่ backoff |
| ระยะห่างค้างที่เพดาน | ลืมรีเซ็ตเมื่อต่อกลับได้ |
| alert ยิงรัวแถวเกณฑ์ | ช่วงเว้น + ยืนยัน N รอบ (คาบ 13) |
| Eva ต่อ TLS ไม่ติด | A: โหมด TLS ยังเปิด จับคู่ระบบที่เปิดอยู่ · B: รันไฟล์ตั้งค่าคาบ 5 ใหม่ รอ `is_connected` |
| ตรวจแล้วข้อ 2 FAIL | topic = PREFIX + topic ที่ระบบมี · เปิดชุดระบบที่ถูกก่อนตรวจ |
| Modbus บน reTerminal ไม่ขึ้น | เปิดเซิร์ฟเวอร์ Modbus + เพิ่ม IP reTerminal แล้วคัดลอก 5 บรรทัดใหม่ · `PLC_PORT` ดูจากแผงต่อบอร์ด (เช่น 5020) |
| รับทราบแล้วโล่ยังแดง | ปกติ โล่หายแดงเมื่อแก้ต้นเหตุแล้วเท่านั้น |

---

<!-- clip:begin -->
## คลิปประจำสัปดาห์ที่ 14: คลิปความรู้

<div class="clip"><b>โค้ชสุ่มให้คุณ 1 หัวข้อจากการ์ดข้างล่าง</b> ทำคลิป ยาวไม่เกิน 2:00 นาที · แนะนำแนวตั้ง 9:16 (แนวนอนก็ได้) อธิบายให้เพื่อนเข้าใจ แล้วส่งที่ space.bentoedge.com ส่งก่อนคาบ 15 หัวข้อหนึ่งมีคนได้ 3–4 คนรวมคุณ จึงต้องยกตัวอย่างจากหน้างานของตัวเอง คลิปจะได้ไม่ซ้ำกัน</div>

<div class="cards clipcards anim-in">
<div class="card" style="background:#124e78"><b>a1 ชื่อซ้ำ broker เตะตัวเก่าออก</b>ทำไม client id ต้องไม่ซ้ำ สองบอร์ดที่ใช้ชื่อเดียวกันต่อติดแล้วหลุดสลับกันอย่างไร และกฎชื่อของ Scene มีอะไรบ้าง<span class="where">อ่านที่ สไลด์ "ทำไมชื่อต้องไม่ซ้ำ" และ <code>aiot-s10-07-disconnect-frees-id</code></span></div>
<div class="card" style="background:#6a1b9a"><b>a2 ต่อใหม่แบบถอยห่าง</b>ทำไมรอนานขึ้นทีละเท่าแทนการต่อรัว ตั้งเพดานจากอะไร และทำไมต้องรีเซ็ตระยะห่างเมื่อต่อได้แล้ว<span class="where">อ่านที่ สไลด์ "ต่อใหม่แบบถอยห่าง" และ <code>aiot-s12-03-reconnect-backoff</code></span></div>
<div class="card" style="background:#00695c"><b>a3 heartbeat กับ alert และค่าที่ค้าง</b>heartbeat บอกว่ายังอยู่ alert บอกว่ามีอะไรเปลี่ยน ฝั่งรับรู้ได้อย่างไรว่าอีกฝั่งเงียบไป และจอต้องบอกอย่างไรว่าค่าค้าง<span class="where">อ่านที่ สไลด์ "heartbeat บอกว่ายังอยู่" และ "จอรอดเน็ตหลุด", <code>aiot-s12-04-heartbeat-and-alert</code> และ <code>aiot-s12-05-hmi-survives-offline</code></span></div>
<div class="card" style="background:#bf360c"><b>a4 ใครอ่าน ใครสั่ง: MQTTs กับสิทธิ์ของแต่ละชิ้น</b>MQTTs ปิดท่อระหว่าง Eva Kit กับ Scene แต่ไม่ได้กำหนดว่าใครสั่งอะไรได้ ทำไมจอที่อ่านเป็นหลักควรสั่งได้แค่เรื่องเดียวที่จำเป็น<span class="where">อ่านที่ สไลด์ "① MQTTs บน Eva Kit เท่านั้น ② ใครอ่าน ใครสั่ง" และ "รับทราบ ไม่เท่ากับ แก้"</span></div>
</div>

<div class="tip"><b>เล่า 3 เรื่อง</b> ① มันคืออะไร ② มีประโยชน์อย่างไร ③ เทคนิคง่าย ๆ ที่ช่วยให้เข้าใจ เช่น เปรียบเทียบกับของใกล้ตัว<br>ห้ามมีรหัส Wi-Fi รหัสผ่าน หรือข้อมูลส่วนตัวของคนอื่น <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/clips/README_th.md" target="_blank">อ่านกติกาเต็ม</a></div>

---

<!-- clip:end -->

<!-- video:VbMKRb6SmX8 -->
## การบ้าน ดูวิดีโอ: Watchdog Timer - What is it, and how to use it in MicroPython

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/VbMKRb6SmX8" title="Watchdog Timer - What is it, and how to use it in MicroPython" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>Watchdog Timer - What is it, and how to use it in MicroPython</b><br>ช่อง Kevin McAleer · ราว 5 นาที<br><a href="https://www.youtube.com/watch?v=VbMKRb6SmX8" target="_blank" rel="noopener">youtube.com/watch?v=VbMKRb6SmX8</a></p>
<p><b>ดูอะไร:</b> ดูว่า watchdog รีเซ็ตบอร์ดเองเมื่อโปรแกรมค้าง ถ้าเราไม่ได้ป้อนมันตามเวลา (คลิปใช้บอร์ดอื่น Eva Kit รุ่นนี้ไม่มี watchdog ให้โปรแกรมใช้ เราจึงเฝ้าลูปเองในโปรแกรม)</p>
<p><b>ดูแล้วตอบ:</b> ในลูปของเรา เราควรป้อน watchdog ตรงไหน จึงจะจับอาการค้างได้จริง</p>
</div>
</div>

---

<!-- /video:VbMKRb6SmX8 -->

<!-- video:dNy9GEXngoE -->
## การบ้าน ดูวิดีโอ: MQTT Last Will and Testament | MQTT Essentials Part 10

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/dNy9GEXngoE" title="MQTT Last Will and Testament | MQTT Essentials Part 10" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>MQTT Last Will and Testament | MQTT Essentials Part 10</b><br>ช่อง HiveMQ · ราว 5 นาที<br><a href="https://www.youtube.com/watch?v=dNy9GEXngoE" target="_blank" rel="noopener">youtube.com/watch?v=dNy9GEXngoE</a></p>
<p><b>ดูอะไร:</b> ดูว่า broker ประกาศแทนเราได้เมื่อบอร์ดหลุดไปโดยไม่ได้บอกลา</p>
<p><b>ดูแล้วตอบ:</b> จอของเราจะรู้ได้อย่างไรว่าบอร์ดเงียบเพราะหลุด ไม่ใช่เพราะค่าไม่เปลี่ยน</p>
</div>
</div>

---

<!-- /video:dNy9GEXngoE -->

<!-- _class: sec -->

<div class="when">2:45 – 3:00 · สรุปท้ายคาบ</div>

# สรุปท้ายคาบ

<div class="budget"><span>กิจกรรมที่ผ่าน <b>0–5</b></span><span>ความมั่นใจ <b>1–5</b></span><span>ซ้อมเหตุขัดข้อง <b>อะไรรอด อะไรยังไม่รอด</b></span><span><b>3 อย่าง</b> ที่ต้องแก้ก่อน Demo Day</span></div>

<ul class="anim-in" style="font-size:.9em">
<li>หลุดแล้ว <b>ถอยห่าง</b> ต่อได้แล้ว <b>รีเซ็ต</b></li>
<li>heartbeat บอกว่ายังอยู่ · <b>เงียบเกิน 3 เท่าของคาบส่ง แปลว่า Eva เงียบ</b></li>
<li>ลูปจอแยกจากลูปเน็ต · ค่าค้าง <b>ต้องบอกว่าค้าง</b></li>
<li>รับทราบ <b>ไม่เท่ากับ</b> แก้</li>
</ul>

<div class="chal">DT Test รอบ 2: ตอนเน็ตหลุด ผู้ใช้ของเรารู้ไหมว่าค่าบนจอยังเชื่อได้ ถ้ายังไม่รู้ แก้ข้อนี้ก่อน Demo Day · เขียนตามที่เกิดขึ้นจริง ยังไม่รอดก็เขียนว่ายังไม่รอด</div>
