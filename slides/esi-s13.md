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

![bg right:44% vertical contain](img/ex/hmi-logistics-scene-basic.webp)
![bg contain](img/ex/aiot-s12-02-confirm-n.webp)

# คาบ 13 สปรินต์ MVP + ให้ผู้ใช้ลอง

## ทำให้ครบระดับ 1 แล้วให้คนอื่นลองใช้จริง

> **ผู้ใช้กดผิด ให้แก้ที่จอของเรา**

Embedded Systems Integration · คาบ 13 / 15 · Design Thinking ขั้น Test

---

## วันนี้เราจะได้อะไร

| ภาพ | วันนี้ทำอะไร | ใช้จริงที่ไหน |
|---|---|---|
| <img src="img/ex/hmi-logistics-scene-basic.webp" alt="จอ reTerminal ห้องเย็นบางนา-ตราด อุณหภูมิห้องแช่แข็ง" style="height:38px;filter:none"> | **โค้ชสาธิต ทดสอบกับผู้ใช้สด 10 นาที** · <code>hmi-logistics-scene-basic</code> (ภารกิจ <code>man_trap</code>) | คนติดในห้องแช่แข็ง หัวหน้ากะต้องอ่านจอแล้วรู้ว่าทำอะไรต่อ |
| <img src="img/course/s13-mission-supervisory-pass.webp" alt="การ์ดภารกิจของ Scene ขึ้น Pass ภารกิจ Report a closed sprinkler valve" style="height:38px;filter:none"> | **กิจกรรม 1 เช็กค่าเดียวกันครบ 4 ชิ้น แล้วให้ Scene ตัดสินภารกิจของสายเรา** · <code>aiot-s12-06-sense-decide-act-report</code> (Eva Kit) · <code>hmi-security-scene-basic</code> (ภารกิจ <code>supervisory</code>) | โรงงานต้องแจ้งก่อนเข้ากะว่าวาล์วสปริงเกอร์ปิดอยู่ |
| <img src="img/ex/aiot-s12-02-confirm-n.webp" alt="ป้ายซ้ายเชื่อทันที ป้ายขวายืนยัน 3 รอบ" style="height:38px;filter:none"> | **กิจกรรม 2 กันเตือนผิดด้วยการยืนยัน N รอบ** · <code>aiot-s12-02-confirm-n</code> · <code>aiot-s12-01-state-machine</code> | ค่าเซนเซอร์สะดุดวูบเดียว ห้องเย็นไม่ควรเตือนผิด |
| <img src="img/ex/hmi-elder-care-scene-basic.webp" alt="จอ reTerminal บ้านพักผู้สูงอายุ" style="height:38px;filter:none"> | **กิจกรรม 3–4 เขียนสคริปต์ 3 งาน แล้วให้เพื่อนต่างสายลองจริง** · จอของเพื่อน เช่น <code>hmi-elder-care-scene-basic</code> (ภารกิจ <code>med_cabinet</code>) | ตู้ยาเปิดค้าง ผู้ดูแลต้องรู้เอง โดยไม่ต้องถามคนทำจอ |
| <img src="img/course/hybrid-real-value.webp" alt="Scene ฟาร์มผัก ตัวนับ จำลอง 3 รอบอร์ด 0 รับจากบอร์ดแล้ว 1 เกจความชื้นดินขึ้นจริง" style="height:38px;filter:none"> | **ถ้ามีเวลา ส่งค่า Eva แทนเซนเซอร์ความชื้นดิน 1 ตัว** · ระบบฟาร์มผักของ Scene ขั้น C (Eva Kit เท่านั้น) | ฟาร์มเริ่มจากเซนเซอร์จริงตัวเดียว ที่เหลือยังจำลอง |
| <img src="img/course/myscene-s13-confirm.webp" alt="on_curtain_stop ที่แก้ให้นับรอบ กับการ์ดภารกิจของ Scene" style="height:38px;filter:none"> | **ถ้ามีเวลา ใส่ยืนยัน N รอบใน <code>on_&lt;id&gt;()</code> แล้วดูว่าภารกิจของสายเรายังทันเวลา** (ผลของสายเรา โค้ชเฉลยบนจอ) | เตือนช้าลงเท่าไรจึงยังทันเวลาที่ภารกิจกำหนด |

<div class="timeline">
<div style="flex:20;background:#8e24aa"><b>0:00</b>คลิปเพื่อน<br>สุ่มถามสด</div>
<div style="flex:30;background:#1aa39a"><b>0:20</b>โค้ชสาธิต<br>ทดสอบกับผู้ใช้สด</div>
<div style="flex:50;background:#124e78"><b>0:50</b>กิจกรรม 1–3<br>สปรินต์ + สคริปต์</div>
<div style="flex:10;background:#ff9f1c"><b>1:40</b>พัก</div>
<div style="flex:30;background:#1e88e5"><b>1:50</b>กิจกรรม 4<br>ทดสอบจริง</div>
<div style="flex:25;background:#c62828"><b>2:20</b>งานรวม<br>แก้ + ทดสอบซ้ำ</div>
<div style="flex:15;background:#37474f"><b>2:45</b>สรุป</div>
</div>

<div class="credit">ภาพจาก BENTO Emulator, BENTO Scene 0.7.3 (หน้าจอภาษาอังกฤษ) และ 0.6.9 · ขั้นที่ลงบอร์ดจริง โค้ชสาธิต มีขั้นสำรองบน BENTO Emulator · ใบงาน sessions/s13-mvp-sprint/README.md</div>

---

## เริ่มตรงไหนดี เลือกประตูที่ถนัด

<div class="trio anim-in">
<figure><img src="img/ex/aiot-s12-06-sense-decide-act-report.webp" alt="จอวัด ตัดสิน สั่ง รายงาน ครบในไฟล์เดียว"><figcaption style="font-size:.8em"><b>ลงมือก่อน</b> เปิด <a href="https://ide.bentoedge.com/?example=aiot-s12-06-sense-decide-act-report" target="_blank"><code>aiot-s12-06-sense-decide-act-report</code></a> แล้วกด Run on Emulator</figcaption></figure>
<figure>
<svg viewBox="0 0 400 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="width:100%;max-height:300px;background:#fff;border-radius:8px;border:1px solid #cfd8dc" role="img" aria-label="วงทดสอบ สังเกต แก้ ทดสอบซ้ำ">
<circle cx="200" cy="150" r="95" fill="none" stroke="#b0bec5" stroke-width="4"/>
<g font-size="17" font-weight="700" text-anchor="middle"><text x="200" y="44" fill="#1565c0">ทดสอบ</text><text x="335" y="156" fill="#6a1b9a">สังเกต</text><text x="200" y="272" fill="#c62828">แก้ 1 จุด</text><text x="62" y="156" fill="#2e7d32">ทดสอบซ้ำ</text></g>
<text x="200" y="146" font-size="16" fill="#37474f" text-anchor="middle">ทดสอบ MVP</text><text x="200" y="168" font-size="16" fill="#37474f" text-anchor="middle">ไม่ได้ทดสอบคน</text>
<g><animateMotion dur="6s" repeatCount="indefinite" path="M200 55 A95 95 0 1 1 199.9 55"/><circle r="9" fill="#f9a825"/></g>
</svg>
<figcaption style="font-size:.8em"><b>อ่านหลักก่อน</b> อ่านหน้า "ทดสอบกับผู้ใช้" ก่อน แล้วค่อยเริ่มกิจกรรม 1</figcaption></figure>
<figure><img src="img/ex/hmi-logistics-scene-basic.webp" alt="จอห้องเย็นที่อาสาสมัครจะลองวันนี้"><figcaption style="font-size:.8em"><b>ดูตัวอย่างก่อน</b> จอนี้ตอบคำถามอะไรให้คนหน้างาน ตอบให้ได้ในแวบเดียว</figcaption></figure>
</div>

<div class="tip">ถ้ามีโค้ดส่วนที่ไม่ได้เขียนเอง: ก่อนส่ง ชี้ให้เพื่อนดูได้ว่า 3 บรรทัดสำคัญทำอะไร (กฎยืนยัน N รอบ คือบรรทัดที่โค้ชจะถาม)</div>

<div class="no">ติดแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย</div>

---

## ทำไมต้องให้คนอื่นลอง

<div class="cols">
<div class="c55">
<div class="shot"><img src="img/ex/hmi-logistics-scene-basic.webp" alt="จอห้องเย็น มีป้ายสถานะ ปุ่มส่งสถานะ และตัวเลขใหญ่"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=hmi-logistics-scene-basic" target="_blank">hmi-logistics-scene-basic</a> จอที่โค้ชใช้สาธิตวันนี้</div>
</div>
<div>
<ul class="anim-in">
<li>เราเห็นจอของเราทุกวัน จนมองไม่ออกว่าตรงไหนงง</li>
<li>ผู้ใช้ไม่รู้ว่าเราตั้งใจอะไร เขาเห็นแค่จอ</li>
<li>1 คน 15 นาที เจอปัญหาใหญ่ได้มากกว่าที่คิด</li>
</ul>
<div class="rule">ผู้ใช้กดผิด<br>ให้แก้ที่จอของเรา</div>
</div>
</div>

---

<!-- _class: sec -->

<div class="when">0:00 – 0:20 · คลิปเพื่อน + สุ่มถามสด</div>

# ตอนนี้ MVP ของคุณขาดชิ้นไหน

<div class="anim-in">
<div class="flow"><b>MVP ขาดชิ้นไหน<br>ต่อให้เสร็จอย่างไร</b><i>·</i><b>ค่าบนมือถือ<br>มาจาก topic อะไร</b><i>·</i><b>Scene ปิดตอนนี้<br>จอขึ้นอะไร</b></div>
<div class="lead">โค้ชสุ่มถามคนละ 1 ข้อ · คู่หูเขียนตอบ 3 บรรทัด: ชอบ · ไม่เข้าใจ · ข้อเสนอ</div>
</div>

---

<!-- _class: sec -->

<div class="when">0:20 – 0:50 · โค้ชสาธิต + ลองเล่น</div>

# ปูพื้นก่อนลงมือ: สี่ภาพของวันสปรินต์

<div class="anim-in">
<table class="prep" style="width:100%;table-layout:fixed;border-collapse:collapse;font-size:.68em;line-height:1.3;color:#fff">
<thead><tr><th style="width:17%">ภาพ</th><th style="width:27%">โค้ชทำ (1 นาที)</th><th style="width:29%">ผู้เรียนลอง (3 นาที)</th><th style="width:27%">ได้อะไร</th></tr></thead>
<tbody>
<tr><td><b>1 MVP ระดับ 1</b></td><td>ชี้ภาพสี่ชิ้น Eva Kit → Scene → reTerminal → Mobile App กับเช็กลิสต์ 6 ข้อ ถามห้องว่า "ข้อไหนทำแล้ว"</td><td>อ่านเช็กลิสต์ 6 ข้อ ติ๊กในใจว่า MVP ของตัวเองผ่านกี่ข้อ ข้อไหนยังขาด</td><td>รู้ก่อนเริ่มว่าระดับ 1 ต้องมีอะไรบ้าง ไม่เสียเวลาทำของเกินจำเป็น</td></tr>
<tr><td><b>2 ไล่จากต้นทาง</b></td><td>ชี้ลำดับไล่จากต้นทาง ถามห้องว่า "ค่าไม่ขึ้นบนมือถือ เช็กชิ้นไหนก่อน"</td><td>เปิด <code>hmi-security-scene-basic</code> (หรือจอพื้นฐานของสายตัวเอง) กด Run on Emulator ดูป้ายเหลือง SIM แล้ววาง 5 บรรทัดจากแผงต่อบอร์ด</td><td>ระบบไม่ขึ้น ก็หาจุดพังแรกได้เร็ว และจอยังเดินด้วยโหมด SIM ระหว่างรอต่อ</td></tr>
<tr><td><b>3 ยืนยัน N รอบ</b></td><td>ชี้เปรียบสองป้าย ถามห้องว่า "ค่าวูบครั้งเดียว ควรเตือนไหม"</td><td>เปิด <code>aiot-s12-02-confirm-n</code> กด Run on Emulator ดูป้ายเชื่อทันทีกับยืนยัน 3 รอบ แล้วอ่านบรรทัดล่างว่าต่างกันกี่ครั้ง</td><td>ตั้งตัวนับยืนยันให้ไม่เตือนผิดทุกครั้งที่ค่าวูบ และตอบเป็นตัวเลขได้ว่าเตือนช้าลงเท่าไร</td></tr>
<tr><td><b>4 ทดสอบกับผู้ใช้</b></td><td>อ่านสามข้อ ห้าม · ถามกลับ · เงียบแล้วจด แล้วให้อาสาสมัครลอง <code>hmi-logistics-scene-basic</code></td><td>ดูโค้ชทดสอบสด 10 นาที (ภาพนี้ไม่ใช่ 3 นาที) จดทุกครั้งที่อาสาสมัครลังเลหรือแตะผิด</td><td>ทดสอบ MVP กับผู้ใช้โดยไม่ชี้ ไม่ใบ้ และได้จุดที่ต้องแก้ไปทำในงานรวม</td></tr>
</tbody></table>
<p style="font-size:.8em;margin-top:.5em">รวมราว 23 นาที (ภาพ 4 มีทดสอบสด 10 นาที) · วิดีโอ 3 คลิป ดูเป็นการบ้าน</p>
</div>

---

## MVP ระดับ 1: ค่าเดียวกันผ่านครบ 4 ชิ้น แล้วสั่งกลับได้ 1 คำสั่ง

<div class="trio anim-in" style="grid-template-columns:repeat(4,1fr)">
<figure><img src="img/ex/aiot-s12-06-sense-decide-act-report.webp" alt="Eva Kit วัด ตัดสิน สั่ง รายงาน"><figcaption style="font-size:.72em"><b>① Eva Kit</b> วัดและตัดสิน</figcaption></figure>
<figure><img src="img/guide/w7_35_track_shop.webp" alt="Scene ศูนย์กระจายสินค้าห้องเย็น"><figcaption style="font-size:.72em"><b>② BENTO Scene</b> หน้างานจำลอง + broker</figcaption></figure>
<figure><img src="img/ex/hmi-logistics-scene-basic.webp" alt="จอ reTerminal ห้องเย็น"><figcaption style="font-size:.72em"><b>③ reTerminal</b> จอคนหน้างาน</figcaption></figure>
<figure><img src="img/course/app-acked.webp" alt="Mobile App รับทราบแล้วบอร์ดตอบ"><figcaption style="font-size:.72em"><b>④ Mobile App</b> ผู้จัดการ ↺ คำสั่งกลับ</figcaption></figure>
</div>

<div class="no">มือถือทางสะพานอ่านอย่างเดียว คำสั่ง (รับทราบ) ส่งจากแอปโหมด scene บนโน้ตบุ๊ก Scene หรือจากจอ reTerminal</div>

<div class="budget" style="margin-top:.4em"><span style="background:#124e78">① ครบ 4 ชิ้น 1 เส้นทาง</span><span style="background:#124e78">② คำสั่งกลับ 1 คำสั่ง</span><span style="background:#124e78">③ client id ไม่ซ้ำ</span><span style="background:#124e78">④ ไม่มี Scene จอเข้าโหมด SIM</span><span style="background:#124e78">⑤ ของที่ฉันทำเอง 3 อย่าง</span><span style="background:#124e78">⑥ หลักฐาน DT ครบ</span></div>

<div class="credit">ภาพจาก BENTO Emulator, BENTO Scene และแม่แบบ Mobile App · เช็กลิสต์เต็ม project/MVP_BRIEF_th.md</div>

---

## ชิ้นไหนไม่ขึ้น? ไล่จากต้นทาง แก้จุดพังแรกก่อน

<div class="fig">
<svg viewBox="0 0 1100 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:330px" role="img" aria-label="ตรวจทีละชิ้นจาก Eva Kit ไป Scene ผ่านทั้งสอง แล้วเจอ topic ไม่ตรงที่ชิ้นที่สาม จึงแก้ตรงนั้นก่อน ไม่ต้องไปดูมือถือ">
<g fill="none" stroke="#90a4ae" stroke-width="3"><path d="M202 140 H248"/><path d="M422 140 H468"/><path d="M642 140 H688"/><path d="M862 140 H908"/></g>
<g fill="#90a4ae"><path d="M248 133 l12 7 l-12 7z"/><path d="M468 133 l12 7 l-12 7z"/><path d="M688 133 l12 7 l-12 7z"/><path d="M908 133 l12 7 l-12 7z"/></g>
<g text-anchor="middle">
<rect x="30" y="90" width="170" height="100" rx="14" fill="#e3f2fd" stroke="#1e88e5" stroke-width="3"/><text x="115" y="128" font-size="19" font-weight="700" fill="#1565c0">1 · Eva Kit</text><text x="115" y="156" font-size="14" fill="#37474f">จอ Eva ส่งออกไหม</text>
<rect x="250" y="90" width="170" height="100" rx="14" fill="#ede7f6" stroke="#5e35b1" stroke-width="3"/><text x="335" y="128" font-size="19" font-weight="700" fill="#4527a0">2 · Scene</text><text x="335" y="156" font-size="14" fill="#37474f">แผงข้อความ MQTT</text>
<rect x="470" y="90" width="170" height="100" rx="14" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/><text x="555" y="128" font-size="19" font-weight="700" fill="#e65100">3 · topic</text><text x="555" y="156" font-size="14" fill="#37474f">PREFIX + ชื่อ ตรงไหม</text>
<rect x="690" y="90" width="170" height="100" rx="14" fill="#e0f2f1" stroke="#00897b" stroke-width="3"/><text x="775" y="128" font-size="19" font-weight="700" fill="#00695c">4 · reTerminal</text><text x="775" y="156" font-size="14" fill="#37474f">subscribe ถูกไหม</text>
<rect x="910" y="90" width="170" height="100" rx="14" fill="#fce4ec" stroke="#ad1457" stroke-width="3"/><text x="995" y="128" font-size="19" font-weight="700" fill="#ad1457">5 · มือถือ</text><text x="995" y="156" font-size="14" fill="#37474f">ดูทีหลังสุด</text>
</g>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;0.7;0.7" keyTimes="0;0.5;0.52;1"/><rect x="686" y="86" width="398" height="108" rx="16" fill="#eceff1"/><text x="885" y="234" font-size="18" font-weight="700" fill="#78909c" text-anchor="middle">ยังไม่ต้องดู</text></g>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.12;0.125;1"/><path d="M101 222 l10 10 l20 -22" fill="none" stroke="#2e7d32" stroke-width="6" stroke-linecap="round"/></g>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.30;0.305;1"/><path d="M321 222 l10 10 l20 -22" fill="none" stroke="#2e7d32" stroke-width="6" stroke-linecap="round"/></g>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.47;0.475;1"/><path d="M543 210 l24 24 M567 210 l-24 24" fill="none" stroke="#c62828" stroke-width="6" stroke-linecap="round"/></g>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.5;0.52;1"/><rect x="380" y="250" width="350" height="40" rx="10" fill="#ffebee" stroke="#c62828" stroke-width="2"/><text x="555" y="277" font-size="17" font-weight="700" fill="#c62828" text-anchor="middle">จุดพังแรก: แก้ตรงนี้ก่อน</text></g>
<g><animateMotion dur="8s" repeatCount="indefinite" path="M115 50 H335 H555" keyPoints="0;0;0.5;0.5;1;1" keyTimes="0;0.10;0.22;0.30;0.45;1" calcMode="linear"/><circle cx="0" cy="0" r="18" fill="#fff" stroke="#124e78" stroke-width="5"/><path d="M13 13 L28 28" stroke="#124e78" stroke-width="6" stroke-linecap="round"/></g>
</svg>
</div>

IP ผิดทำให้ MQTT ค้างนาน ใช้ IP จาก 5 บรรทัดในแผงต่อบอร์ดเท่านั้น · ชิ้นที่ยังต่อไม่ได้ ตั้ง `BROKER = ""` ให้รันโหมด SIM ไปก่อน

<div class="credit">ลำดับจากใบงานคาบ 13 คำใบ้ทีละขั้นกิจกรรม 1</div>

---

## ลองเล่น โหมด SIM: จอยังทำงานได้ แม้ยังไม่ต่อ Scene

<div class="play">
<div>
<div class="duo">
<figure><img src="img/course/s12-sim-badge.webp" alt="BENTO Emulator จอป้อมยาม เลข 1 ที่ปุ่ม Run on Emulator และชื่อบอร์ด BENTO RPi (reTerminal) เลข 2 ที่ป้าย SIM Set SCENE_IP first มุมซ้ายล่าง และแถว OK WARN ALARM มุมขวาล่าง"><figcaption>① บอร์ด <b>BENTO RPi (reTerminal)</b> ② ป้าย <b>SIM  Set SCENE_IP first</b> สีเหลืองมุมซ้ายล่าง</figcaption></figure>
<figure><img src="img/course/s12-mqtt-panel.webp" alt="Scene เลข 4 ที่สวิตช์แผงช่างและแผงข้อความ MQTT"><figcaption>④ สวิตช์ <b>แผงช่าง</b> และแผงข้อความ MQTT (ภาพจากระบบถังน้ำเล็ก)</figcaption></figure>
</div>
<div class="credit">ภาพจาก BENTO Emulator และ BENTO Scene · คู่มือ BENTO Scene พื้นฐานที่ 3 · เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<ol class="steps" style="font-size:.7em">
<li><span>เปิดลิงก์จอพื้นฐานของสายเรา เช่น <a href="https://ide.bentoedge.com/?example=hmi-security-scene-basic" target="_blank"><code>hmi-security-scene-basic</code></a><br>กด <b>Open in Python</b><br>ถ้าขึ้นหน้าเลือกบอร์ด กดลูกศร <b>›</b> ขวาของแถวการ์ด แล้วเลือก <b>BENTO RPi (reTerminal)</b><br>กด <b>▶ Run on Emulator</b></span></li>
<li><span>ดูมุมซ้ายล่าง ป้ายสีเหลือง <b>SIM  Set SCENE_IP first</b> กับแถว <b>OK … WARN … ALARM …</b> มุมขวาล่าง</span></li>
<li><span>ใน Scene แผง <b>ต่อบอร์ด</b> กด <b>▸ วิธีต่อบอร์ดใหม่</b> แล้วเลื่อนลง<br>กดไอคอน <b>คัดลอก</b> มุมขวาบนของกล่อง 5 บรรทัด<br>ใน IDE ลากเลือกบรรทัด 1–6 (<code>SCENE_IP = ""</code> ถึง <code>PREFIX</code>) แล้ววางทับ<br>กด <b>▶ Run on Emulator</b> อีกครั้ง (บอร์ดพร้อม โค้ชสาธิต: <b>Program to Device</b> ลง reTerminal)</span></li>
<li><span>ใน Scene เปิดสวิตช์ <b>แผงช่าง</b> (แถบบน) แล้วหาแถวใน MQTT ที่หัวข้อขึ้นต้นด้วย PREFIX ของเรา</span></li>
</ol>
<p style="font-size:.8em;margin:.2em 0"><b>ก่อนเริ่ม</b> Scene เปิดอยู่ แชร์แล้ว และเปิดระบบของสายเรา</p>
<div class="see"><b>ควรเห็น</b> ไม่มี Scene จอยังเดินด้วยค่าจำลอง ป้ายเหลืองบอกตรง ๆ · ต่อได้แล้วป้ายเป็น <b>LIVE</b> และแถวของเราโผล่ในแผงข้อความ MQTT · ไม่มีบอร์ด ใช้ Emulator ได้เลย</div>
<div class="tip">ป้ายเหลืองไม่หาย: ยังไม่ได้เลือกบรรทัด 1–6 ก่อนวาง หรือ Wi-Fi คนละวง</div>
</div>
</div>

---

## ยืนยัน N รอบ: ค่าวูบเดียวไม่เตือน ค่าเกินต่อเนื่องจึงเตือน

<div class="fig">
<svg viewBox="0 0 1100 340" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:360px" role="img" aria-label="ค่ากระโดดวูบเดียวที่จุดที่ 5 ป้ายเชื่อทันทีเป็นแดง ป้ายยืนยัน 3 รอบยังเขียว เมื่อค่าเกินต่อเนื่องสามจุด ป้ายยืนยัน 3 รอบจึงเป็นแดง">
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

ตัวนับต้อง <b>รีเซ็ตเมื่อค่ากลับมาปกติ</b> ไม่อย่างนั้นวูบสามครั้งห่าง ๆ กันก็เตือนผิดอยู่ดี

---

## ลองเล่น: สองป้าย ค่าชุดเดียวกัน

<div class="play">
<div>
<div class="shot"><img src="img/course/s12-confirm-n.webp" alt="BENTO IDE เลข 1 ที่ปุ่ม Run on Emulator และช่องสถานะ done เลข 2 ที่ป้ายเชื่อทันที OK กับป้ายยืนยัน 3 รอบ ALERT เลข 3 ที่แถบ streak เลข 4 ที่บรรทัดล่าง ทันที 6 ครั้ง ยืนยัน 1 ครั้ง"></div>
<div class="credit">ภาพจาก BENTO IDE + BENTO Emulator (PSoC Edge Eval Kit) เมื่อรันจบ · <a href="https://ide.bentoedge.com/?example=aiot-s12-02-confirm-n" target="_blank">aiot-s12-02-confirm-n</a> · เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<ol class="steps">
<li><span>เปิดลิงก์ <a href="https://ide.bentoedge.com/?example=aiot-s12-02-confirm-n" target="_blank"><code>aiot-s12-02-confirm-n</code></a><br>กด <b>Open in Python</b> (ถ้าขึ้นหน้าเลือกบอร์ด เลือก <b>PSoC Edge Eval Kit</b>)<br>กด <b>▶ Run on Emulator</b> แล้วรอจนช่องสถานะมุมขวาบนของแผงขึ้น <b>done</b></span></li>
<li><span>ดูป้ายซ้าย <b>เชื่อทันที</b> กับป้ายขวา <b>ยืนยัน 3 รอบ</b> ตอนค่ากระโดดวูบเดียว</span></li>
<li><span>ดูแถบ <b>streak</b> เต็มขึ้นทีละรอบตอนค่าเกิน และลดลงเมื่อค่ากลับมาปกติ</span></li>
<li><span>อ่านบรรทัดล่าง: เชื่อทันทีเปลี่ยนกี่ครั้ง ยืนยันกี่ครั้ง</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> บรรทัดล่างจบที่ "ทันที 6 ครั้ง - ยืนยัน 1 ครั้ง - ต่างกัน 5 สาย" · ต่างกัน 5 ครั้งคือเตือนผิดที่กันได้</div>
<div class="tip">ไม่เห็นป้ายสองใบ: เลือกบอร์ดผิด ให้เลือก <b>PSoC Edge Eval Kit</b> แล้วกด <b>Run on Emulator</b> ใหม่</div>
</div>
</div>

---

## กันเตือนผิดแล้ว เตือนช้าลงเท่าไร

<div class="cols">
<div class="c55">
<div class="anim-in" style="font-size:.82em">
<p><b>N 3 × อ่านทุก 1 วิ</b> <span style="display:inline-block;width:75px;height:16px;background:#2e7d32;border-radius:4px;vertical-align:middle"></span> ช้า 3 วิ · ห้องเย็น ประตูเปิดค้าง</p>
<p><b>N 5 × อ่านทุก 2 วิ</b> <span style="display:inline-block;width:250px;height:16px;background:#f9a825;border-radius:4px;vertical-align:middle"></span> ช้า 10 วิ · ตู้ยา</p>
<p><b>N 10 × อ่านทุก 1 วิ</b> <span style="display:inline-block;width:250px;height:16px;background:#c62828;border-radius:4px;vertical-align:middle"></span> ช้า 10 วิ · <b>ไฟไหม้ ช้าเกินไป</b></p>
</div>
<div class="think" style="font-size:.9em"><b>เตือนช้าลง = N × รอบอ่านค่า</b> เช่นไฟล์คาบ 11 อ่านทุก 500 ms N = 3 ช้า 1.5 วิ · ตอบเป็นตัวเลขให้ได้ อย่าตั้ง N ใหญ่ไว้ก่อน</div>
</div>
<div>
<div class="shot"><img src="img/ex/aiot-s12-01-state-machine.webp" alt="สามสถานะ OK WARN ALERT กับเส้นแบ่งสองเส้น เปลี่ยนสถานะ 4 ครั้งจาก 15 รอบ" style="max-height:300px"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=aiot-s12-01-state-machine" target="_blank">aiot-s12-01-state-machine</a> · สามสถานะกับเส้นแบ่ง WARN 8.0 ALERT 15.0</div>
</div>
</div>

---

## ทดสอบกับผู้ใช้: เราทดสอบ MVP ไม่ได้ทดสอบคน

<div class="cols">
<div class="c45">
<div class="fig">
<svg viewBox="0 0 400 320" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:360px" role="img" aria-label="วงทดสอบ สังเกต แก้ 1 จุด ทดสอบซ้ำ">
<circle cx="200" cy="160" r="110" fill="none" stroke="#cfd8dc" stroke-width="6"/>
<g text-anchor="middle" font-weight="700">
<rect x="140" y="30" width="120" height="40" rx="20" fill="#1565c0"/><text x="200" y="57" font-size="18" fill="#fff">ทดสอบ</text>
<rect x="270" y="140" width="120" height="40" rx="20" fill="#6a1b9a"/><text x="330" y="167" font-size="18" fill="#fff">สังเกต</text>
<rect x="140" y="250" width="120" height="40" rx="20" fill="#c62828"/><text x="200" y="277" font-size="18" fill="#fff">แก้ 1 จุด</text>
<rect x="10" y="140" width="120" height="40" rx="20" fill="#2e7d32"/><text x="70" y="167" font-size="18" fill="#fff">ทดสอบซ้ำ</text>
</g>
<text x="200" y="155" font-size="15" fill="#546e7a" text-anchor="middle">นั่งเงียบ</text><text x="200" y="176" font-size="15" fill="#546e7a" text-anchor="middle">แล้วจด</text>
<g><animateMotion dur="8s" repeatCount="indefinite" path="M200 50 A110 110 0 1 1 199.9 50"/><circle r="10" fill="#f9a825" stroke="#fff" stroke-width="3"/></g>
</svg>
</div>
</div>
<div>
<div class="anim-in">
<div class="warn"><b>ห้าม</b> อธิบายระหว่างทำ · แก้ตัว · ถามนำ "ปุ่มนี้ชัดใช่ไหม"</div>
<div class="tip"><b>ถามกลับแทน</b> "คุณคิดว่ามันทำอะไร" · "คุณกำลังมองหาอะไร"</div>
<div class="tip"><b>เงียบแล้วจด</b> ลังเล 5 วินาที จดว่าตรงไหน · เกิน 2 นาที "ไม่เป็นไร ไปงานต่อไป"</div>
</div>
</div>
</div>

<div class="credit">สคริปต์เต็ม project/USER_TEST_SCRIPT_th.md · Design Thinking ขั้น Test</div>

---

## ลองเล่น: ดูโค้ชทดสอบสด 10 นาที แล้วจดตาม

<div class="play">
<div>
<div class="shot"><img src="img/ex/hmi-logistics-scene-basic.webp" alt="จอห้องเย็นบางนา-ตราด ที่อาสาสมัครลอง"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=hmi-logistics-scene-basic" target="_blank">hmi-logistics-scene-basic</a> จอห้องเย็นโหมด SIM (ยังไม่ต่อ Scene)</div>
</div>
<div>
<ol class="steps">
<li><span>เปิดใบงาน <code>design-thinking/dt-5-test_th.md</code> ไว้ข้างตัวเพื่อจด</span></li>
<li><span>ฟังโค้ชพูดเปิด: "วันนี้เราทดสอบ<b>ระบบ</b> ไม่ได้ทดสอบคุณ ช่วยพูดออกมาดัง ๆ"</span></li>
<li><span>ดูโค้ชยื่นงานให้อาสาสมัครทีละงาน: งาน 1 อ่านสถานะ, งาน 2 รับมือเหตุ, งาน 3 สั่งจากไกล</span></li>
<li><span>จดทุกครั้งที่อาสาสมัครลังเล หรือแตะผิดที่</span></li>
<li><span>ฟังคำถามหลังทดสอบ: อะไรสับสนที่สุด ถ้าแก้ได้อย่างเดียวจะแก้อะไร</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> โค้ชไม่ชี้ ไม่ใบ้ ไม่แก้ตัวเลยตลอด 10 นาที · ที่เขาลังเลคือสิ่งที่เราอยากเห็น</div>
</div>
</div>

---

<!-- _class: sec -->

<div class="when">0:50 – 2:20 · ลงมือ (พัก 10 นาทีตอน 1:40)</div>

# กิจกรรมของวันนี้

<div class="flow"><b>กิจกรรม 1<br>เช็กลิสต์ระดับ 1</b><i>→</i><b>กิจกรรม 2<br>กันเตือนผิด</b><i>→</i><b>กิจกรรม 3<br>สคริปต์ 3 งาน</b><i>→</i><b>กิจกรรม 4<br>ทดสอบจริง</b><i>→</i><b>งานรวม<br>แก้ + ทดสอบซ้ำ</b></div>

<div class="budget"><span>เซฟสำเนา <b>v_ok</b> ก่อนแก้</span><span>หัวไฟล์: <b>ของที่ฉันทำเอง</b></span><span>ใบงาน <b>dt-5-test_th.md</b></span></div>

<div class="chal">ตัดที่ <b>1:50</b> ทุกคนเริ่มทดสอบ แม้ระดับ 1 ยังไม่ครบ · จอโหมด SIM ก็ทดสอบได้</div>

---

## เลือกระบบของสาย แล้วหาข้อความของเรา (ก่อนเช็กลิสต์)

<div class="play">
<div>
<figure class="shot"><img src="img/course/s13-switch-system.webp" alt="เลข 1 ปุ่มเปลี่ยนระบบ เลข 2 รายการเลือกระบบ ช่องค้นหาระบบ กลุ่มเกษตร อุตสาหกรรมและคลังสินค้า พลังงานและเมือง" style="max-height:330px"><figcaption>① <b>เปลี่ยนระบบ</b> ② รายการระบบ</figcaption></figure>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 (แผงข้อความจากระบบถังน้ำเล็ก)</div>
</div>
<div>
<ol class="steps">
<li><span>กดปุ่ม <b>เปลี่ยนระบบ</b> (ภาพบน ①)</span></li>
<li><span>เลือกระบบของสายเราจากรายการ (พิมพ์ในช่อง <b>ค้นหาระบบ</b> ได้) (ภาพบน ②)</span></li>
<li><span>เปิดสวิตช์ <b>แผงช่าง</b> (แถบบน) แผงข้อความ MQTT จะขึ้น</span></li>
<li><span>ฝั่งขวา <b>ที่เน้นดู</b> กด <b>+ หัวข้อ</b> (ภาพล่าง ①)</span></li>
<li><span>พิมพ์ PREFIX ของเรา (ค่าหลัง <code>PREFIX =</code> ในไฟล์ เช่น <code>security/</code>) แล้วกด Enter ชิปตัวกรองขึ้น (ภาพล่าง ②)</span></li>
<li><span>ดูคอลัมน์ <b>ที่มา</b> ว่าใครส่ง แถวจากบอร์ดต้องเป็น <b>บอร์ด</b> (ภาพล่าง ③)</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ชิปตัวกรองเป็น PREFIX ของเรา และมีแถวขึ้นต้นด้วย PREFIX · <b>ไม่มีบอร์ด</b> Run on Emulator จอพื้นฐานของสายก่อน (หน้า "ลองเล่น โหมด SIM") ไม่มีแถว: PREFIX ไม่ตรง (ลืม <code>/</code> ท้าย) หรือยังไม่ได้ Program to Device</div>
<figure><img src="img/course/s13-mqtt-split.webp" alt="แผงข้อความ MQTT สองฝั่ง ซ้ายทั้งหมด ขวาที่เน้นดู ชิปตัวกรองหัวข้อ และคอลัมน์ที่มา" style="max-height:140px"><figcaption>แผงข้อความ MQTT สองฝั่ง: ① <b>+ หัวข้อ</b> ② ชิปตัวกรอง ③ คอลัมน์ <b>ที่มา</b></figcaption></figure>
</div>
</div>

---

## เช็กแผงต่อบอร์ด: คำนำหน้าหัวข้อ และชื่อบอร์ดของเรา

<div class="play">
<div>
<div class="shot"><img src="img/course/s13-prefix-board.webp" alt="แผงต่อบอร์ด เลข 1 ช่องคำนำหน้าหัวข้อ tiny/ เลข 2 ใต้หัวข้อบอร์ด แถว bento-tiny-tank-emu 127.0.0.1 ป้ายไม่เข้ารหัส ต่อแล้ว รอค่าแรก" style="max-height:420px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 ระบบถังน้ำเล็ก</div>
</div>
<div>
<ol class="steps">
<li><span>ช่อง <b>คำนำหน้าหัวข้อ</b> ① ต้องตรงกับ <code>PREFIX</code> ในไฟล์ของเรา</span></li>
<li><span>ใต้หัวข้อ <b>บอร์ด</b> ② ชื่อบอร์ดของเราต้องขึ้น และไม่ซ้ำกับเพื่อน</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ช่องคำนำหน้าเท่ากับค่าหลัง <code>PREFIX =</code> ในไฟล์ (ระบบถังน้ำเล็กคือ <code>tiny/</code>) และมีชื่อบอร์ดของเรา 1 แถว · <b>ไม่มีบอร์ด</b> ชื่อบอร์ดของ Emulator (ลงท้าย <code>127.0.0.1</code> ตามภาพ) ขึ้นแถวนี้แทน</div>
<div class="tip">พอมีบอร์ดต่อ กล่อง <b>วิธีต่อบอร์ดใหม่</b> จะปิดเอง ถ้าไม่เห็นช่องคำนำหน้า คลิก <b>▸ วิธีต่อบอร์ดใหม่</b> หนึ่งครั้ง</div>
</div>
</div>

---

## กิจกรรม 1 เช็กลิสต์ระดับ 1 (1/3) Eva Kit และ Scene

<div class="play">
<div>
<div class="duo">
<figure><img src="img/ex/aiot-s12-06-sense-decide-act-report.webp" alt="จอ Eva Kit วัด ตัดสิน สั่ง รายงาน"><figcaption><a href="https://ide.bentoedge.com/?example=aiot-s12-06-sense-decide-act-report" target="_blank"><code>aiot-s12-06-sense-decide-act-report</code></a> ดูโครง 4 ขั้นในไฟล์เดียว (ไม่ต่อ Scene)</figcaption></figure>
<figure><img src="img/ex/hmi-security-scene-basic.webp" alt="จอพื้นฐานสายรักษาความปลอดภัย"><figcaption>จอพื้นฐานของสายเรา เช่น <a href="https://ide.bentoedge.com/?example=hmi-security-scene-basic" target="_blank"><code>hmi-security-scene-basic</code></a></figcaption></figure>
</div>
<div class="credit">ภาพจาก BENTO Emulator</div>
</div>
<div>
<p style="font-size:.8em;margin:.1em 0"><b>ก่อนเริ่ม</b> Scene เปิดอยู่และแชร์แล้ว, Eva Kit จับคู่แล้ว (คาบ 11), มีไฟล์ Eva ของเราจากคาบ 11 (<code>s11_eva_field_node.py</code> ที่แก้แล้ว)</p>
<ol class="steps">
<li><span><b>Eva Kit:</b> ใน IDE เปิดไฟล์ Eva ของเรา กด <b>Program to Device</b><br><b>ไม่มีบอร์ด:</b> กด <b>▶ Run on Emulator</b> แทน (เลือกบอร์ด <b>PSoC Edge Eval Kit</b>)</span></li>
<li><span><b>Scene:</b> เปิดสวิตช์ <b>แผงช่าง</b> (แถบบน) แผงข้อความ MQTT จะขึ้น</span></li>
<li><span><b>Scene:</b> กรองด้วย PREFIX ของเรา (วิธีอยู่หน้า "ก่อนเช็กลิสต์") หาแถว <code>…/telemetry</code> ที่ <b>ที่มา</b> เป็น <b>บอร์ด</b></span></li>
<li><span><b>Scene:</b> แผง <b>ต่อบอร์ด</b> ใต้หัวข้อ <b>บอร์ด</b> ต้องมีชื่ออุปกรณ์ของเรา 1 แถว ไม่ซ้ำเพื่อน</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ราว 5 วินาทีมีแถว <code>…/telemetry</code> จากบอร์ดเข้ามา (ไฟล์คาบ 11 ส่งทุก 5 วินาที) และชื่อ Eva Kit ของเราอยู่ใต้หัวข้อ <b>บอร์ด</b> · ไม่มีบอร์ด ชื่อบอร์ดของ Emulator ขึ้นแทน</div>
</div>
</div>

<div class="tip">ไม่เห็นแถว: ① ไล่จาก Eva ไป Scene ก่อน อย่าเริ่มที่มือถือ ② PREFIX และ topic ที่ส่งกับที่ subscribe สะกดตรงกันทุกตัวไหม ③ เทียบตาราง topic ใน dt-4 หรือให้เพื่อนสายเดียวกันดู</div>

---

## กิจกรรม 1 เช็กลิสต์ระดับ 1 (2/3) reTerminal และ Mobile App (โค้ชสาธิต)

<div class="play">
<div>
<p style="font-size:.8em;margin:.1em 0"><b>ถ้าบอร์ดพร้อม (โค้ชสาธิต)</b> ขั้น 5–11 ทำบน reTerminal ของโค้ช · ก่อนเริ่มต้องผ่านขั้น 1–4, reTerminal จับคู่แล้ว (คาบ 9) และมีไฟล์ของเราจากคาบ 11 (จอฐาน + <code>s11_reterminal_eva_link.py</code>)</p>
<ol class="steps" style="counter-reset:st 4">
<li><span><b>reTerminal:</b> ใน IDE เปิดไฟล์ reTerminal ของเรา กด <b>Program to Device</b></span></li>
<li><span><b>โน้ตบุ๊ก Scene:</b> เปิดแอปคาบ 12 ในโหมด scene ค้างไว้ ป้ายต้องเป็น <b>ส่งต่อให้ reTerminal: เปิด</b></span></li>
<li><span><b>reTerminal:</b> ดูป้าย Eva บนจอ ค่าต้องตรงกับที่ Eva ส่ง</span></li>
<li><span><b>reTerminal:</b> ปิดแท็บแอปโหมด scene 10 วินาที ป้ายเปลี่ยนเป็น <b>Eva: ข้อมูลขาด</b> แล้วเปิดแท็บกลับ</span></li>
<li><span><b>Eva Kit:</b> หมุนลูกบิดจนถึงระดับอันตราย</span></li>
<li><span><b>Mobile App:</b> บนแอปโหมด scene ดูค่าเดียวกับจอ แล้วกด <b>รับทราบเตือน</b></span></li>
<li><span>กด <b>ตกลง</b> (OK) ในหน้าต่างยืนยัน ใต้ปุ่มต้องขึ้น "บอร์ดรับแล้ว คำสั่ง #n" (หรือกด F1 บน reTerminal แทน)</span></li>
</ol>
<figure><img src="img/course/app-acked.webp" alt="แอปบอกว่าบอร์ดรับคำสั่งแล้ว" style="max-height:130px"><figcaption style="font-size:.7em">ภาพแทนขั้น 10–11: แม่แบบ Mobile App ของคอร์ส</figcaption></figure>
</div>
<div>
<div class="see"><b>ผ่านเมื่อ</b> โค้ชเห็นค่าเดียวกันบน 3 ที่ (แผง MQTT จอ reTerminal มือถือ) และคำสั่งรับทราบ 1 คำสั่งทำให้บอร์ดเปลี่ยน</div>
<div class="tip"><b>ไม่มีบอร์ด:</b> ① ใน IDE เลือกบอร์ด <b>BENTO RPi (reTerminal)</b> เปิดไฟล์ reTerminal ของเรา กด <b>▶ Run on Emulator</b> ② ดูป้ายสถานะมุมซ้ายล่าง (SIM เหลือง หรือ LIVE) และแถว OK WARN ALARM ③ ขั้นรับทราบต้องมีบอร์ดตอบ ให้ดูภาพแอปขึ้น "บอร์ดรับแล้ว" ทางซ้ายล่าง แล้วจดในสรุปท้ายคาบว่า ชิ้นไหนดูจากภาพ</div>
<div class="tip">ป้าย Eva ไม่ขยับ: แท็บแอปโหมด scene ปิดอยู่ หรือ <code>ret=</code> ไม่ตรงชื่อที่จับคู่ ปิดแท็บเมื่อไร reTerminal จะไม่เห็นค่าของ Eva Kit</div>
<div class="no">มือถือทางสะพานอ่านอย่างเดียว คำสั่ง (รับทราบ) ส่งจากแอปโหมด scene บนโน้ตบุ๊ก Scene หรือจากจอ reTerminal</div>
</div>
</div>

---

## หาจอพื้นฐานของสายตัวเอง: ป้าย SIM แถว OK WARN ALARM และภารกิจของแต่ละสาย

<div class="trio anim-in">
<figure><img src="img/ex/hmi-industry-scene-basic.webp" alt="สายบรรจุขวด PET"><figcaption style="font-size:.7em">โรงงาน <a href="https://ide.bentoedge.com/?example=hmi-industry-scene-basic" target="_blank"><code>hmi-industry-scene-basic</code></a> ภารกิจ <code>air_low</code></figcaption></figure>
<figure><img src="img/ex/hmi-farm-scene-basic.webp" alt="ฟาร์มผักสาธิต"><figcaption style="font-size:.7em">ฟาร์ม <a href="https://ide.bentoedge.com/?example=hmi-farm-scene-basic" target="_blank"><code>hmi-farm-scene-basic</code></a> โค้ชเฉลยภารกิจบนจอ</figcaption></figure>
<figure><img src="img/ex/hmi-building-scene-basic.webp" alt="อาคารสำนักงาน"><figcaption style="font-size:.7em">อาคาร <a href="https://ide.bentoedge.com/?example=hmi-building-scene-basic" target="_blank"><code>hmi-building-scene-basic</code></a> ภารกิจ <code>server_room_hot</code></figcaption></figure>
<figure><img src="img/ex/hmi-energy-scene-basic.webp" alt="บ้านโซลาร์"><figcaption style="font-size:.7em">พลังงาน <a href="https://ide.bentoedge.com/?example=hmi-energy-scene-basic" target="_blank"><code>hmi-energy-scene-basic</code></a> ภารกิจ <code>overvoltage</code></figcaption></figure>
<figure><img src="img/ex/hmi-pos-scene-basic.webp" alt="ร้านกาแฟสาขา"><figcaption style="font-size:.7em">ร้าน <a href="https://ide.bentoedge.com/?example=hmi-pos-scene-basic" target="_blank"><code>hmi-pos-scene-basic</code></a> ภารกิจ <code>fridge_door</code></figcaption></figure>
<figure><img src="img/ex/hmi-medical-devices-scene-basic.webp" alt="ICU 8 เตียง"><figcaption style="font-size:.7em">การแพทย์ <a href="https://ide.bentoedge.com/?example=hmi-medical-devices-scene-basic" target="_blank"><code>hmi-medical-devices-scene-basic</code></a> โค้ชเฉลยภารกิจบนจอ</figcaption></figure>
</div>

<div class="credit">ภาพจาก BENTO Emulator · ภารกิจที่ระบุ โค้ชรันกับตัวอย่างที่ไม่แก้โค้ดใน Emulator (Scene 0.7.3) ได้ผล ผ่าน · ไม่เจอสาย กด <b>Examples</b> ค้น <code>hmi-&lt;ชุด&gt;-scene-basic</code></div>

---

## กิจกรรม 1 (3/3) ให้ Scene ตัดสินภารกิจของสายเรา

<div class="play">
<div>
<div class="duo">
<figure><img src="img/course/s13-mission-man-trap-pass.webp" alt="แท็บภารกิจของ Scene ขึ้น Pass every check held in 0.1 s ภารกิจ Person trapped in a freezer"><figcaption>ห้องเย็น <code>man_trap</code> (<code>hmi-logistics-scene-basic</code>)</figcaption></figure>
<figure><img src="img/course/s13-mission-supervisory-pass.webp" alt="แท็บภารกิจของ Scene ขึ้น Pass every check held in 1.6 s ภารกิจ Report a closed sprinkler valve"><figcaption>รักษาความปลอดภัย <code>supervisory</code> (<code>hmi-security-scene-basic</code>)</figcaption></figure>
</div>
<div class="credit">ภาพจาก BENTO Scene 0.7.3 (หน้าจอภาษาอังกฤษ) · โค้ชรันตัวอย่างที่ไม่แก้โค้ดใน Emulator ที่ ×10 · "Pass" = ผ่าน</div>
</div>
<div>
<ol class="steps">
<li><span>เปิดจอพื้นฐานของสายเรา (หน้าก่อน) กด <b>Open in Python</b> วาง 5 บรรทัดจาก Scene ทับบรรทัด 1–6 แล้วกด <b>▶ Run on Emulator</b></span></li>
<li><span>บนจอตัวอย่าง แตะ <b>ส่งสถานะ</b> 1 ครั้งตอนระบบปกติ (ถ้ามีปุ่ม)</span></li>
<li><span>ที่ Scene เปิดแผงช่าง แล้วกดแท็บ <b>ภารกิจ</b> (ภาพ: Missions) เลือกภารกิจของสายเรา กด <b>ใช้ ×N</b> ถ้าขึ้น แล้วกด <b>เริ่ม</b></span></li>
<li><span>ดูแต่ละข้อจนสรุปผล</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> การ์ดสรุปผลอย่างใดอย่างหนึ่ง: <b>ผ่าน</b> · <b>ไม่ผ่าน</b> · <b>ยังตัดสินไม่ได้</b> · ตัวอย่างของโค้ช: ห้องเย็นผ่านทุกข้อใน 0.1 วินาที (Scene เวลาระบบ) รักษาความปลอดภัยผ่านใน 1.6 วินาที · สายอื่น: โค้ชเฉลยบนจอ · <b>ไม่มีบอร์ด</b> ขั้นนี้ใช้ Emulator อยู่แล้ว</div>
</div>
</div>

<div class="tip">ยังตัดสินไม่ได้ แปลว่ามีการกดรีเซ็ตระบบหรือหยุดเวลาระหว่างตรวจ ไม่ใช่ไม่ผ่าน · ไม่ผ่านให้เปิดแถว <code>gateway/status</code> ในแผงข้อความ ดูชื่อคำเตือนที่บอร์ดส่ง</div>

---

## กิจกรรม 2 กันเตือนผิด: ยืนยัน N รอบ

<div class="play">
<div>
<div class="duo">
<figure><img src="img/ex/aiot-s12-02-confirm-n.webp" alt="ป้ายเชื่อทันทีกับยืนยัน 3 รอบ"><figcaption><a href="https://ide.bentoedge.com/?example=aiot-s12-02-confirm-n" target="_blank"><code>aiot-s12-02-confirm-n</code></a></figcaption></figure>
<figure><img src="img/ex/aiot-s12-01-state-machine.webp" alt="สามสถานะ OK WARN ALERT"><figcaption><a href="https://ide.bentoedge.com/?example=aiot-s12-01-state-machine" target="_blank"><code>aiot-s12-01-state-machine</code></a></figcaption></figure>
</div>
<div class="credit">ภาพจาก BENTO Emulator</div>
</div>
<div>
<ol class="steps">
<li><span>กดลิงก์ <code>aiot-s12-02-confirm-n</code> ข้างซ้าย กด <b>Open in Python</b> แล้วกด <b>▶ Run on Emulator</b> ดูป้ายสองใบตอนค่ากระโดดวูบเดียว</span></li>
<li><span>ใน IDE เปิดไฟล์ Eva ของเรา (<code>s11_eva_field_node.py</code>) หาบรรทัด <code>V["level"] = judge(...)</code> ในลูปหลัก</span></li>
<li><span>เติมตัวนับ streak แบบ <code>aiot-s12-02-confirm-n</code>: ระดับใหม่ต้องซ้ำ N รอบติดก่อนจึงเปลี่ยน และรีเซ็ตเมื่อค่ากลับมา</span></li>
<li><span>ตั้ง N เอง คำนวณว่าเตือนช้าลงกี่วินาที (N × รอบอ่านค่า เช่นอ่านทุก 500 ms N = 3 ช้า 1.5 วิ)</span></li>
<li><span>เขียนเหตุผลของ N ในหัวไฟล์ แล้วกด <b>Program to Device</b><br><b>ไม่มีบอร์ด:</b> กด <b>▶ Run on Emulator</b> แทน</span></li>
<li><span>หมุนลูกบิดข้ามเกณฑ์แล้วรีบหมุนกลับ จอต้องไม่เตือน หมุนค้างไว้ จอต้องเตือน<br><b>ไม่มีบอร์ด:</b> หมุนลูกบิดที่แผง <b>HW</b> ของ Emulator (ไฟล์คาบ 11 บอกไว้ในหัวไฟล์)</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ตัวอย่าง <code>aiot-s12-02-confirm-n</code> มีป้ายสองใบ ใบซ้ายเปลี่ยนตามค่าวูบเดียว ใบขวารอครบ N รอบ · <b>ผ่านเมื่อ</b> สาธิต 2 กรณี: ค่าเกินวูบเดียวไม่เตือน ค่าเกินต่อเนื่องเตือน และตอบได้ว่า "ช้าไปกี่วินาที"</div>
</div>
</div>

<div class="tip">① ตัวนับต้องรีเซ็ตเมื่อค่ากลับมาปกติ ② ดูตัวแปร streak ในตัวอย่าง ③ ดูเฉลยในตัวอย่าง หรือถามเพื่อน</div>

---

<!-- _class: brk -->

# พัก 10 นาที

เซฟไฟล์ที่รันได้เป็นสำเนา `v_ok` ก่อนลุก

---

## กิจกรรม 3 เขียนสคริปต์ทดสอบ 3 งาน: ภาษาของผู้ใช้

<div class="play">
<div>
<div class="shot"><img src="img/ex/hmi-logistics-scene-basic.webp" alt="จอห้องเย็นที่ผู้ทดสอบเห็น"></div>
<div class="credit">ผู้ทดสอบเห็นแค่จอนี้ ไม่เห็นโค้ด ไม่รู้ว่า topic คืออะไร · ภาพจาก BENTO Emulator</div>
</div>
<div>
<ol class="steps">
<li><span>เปิด <code>project/USER_TEST_SCRIPT_th.md</code> ข้อ 3 แล้วเขียนงาน 1 <b>อ่านสถานะ</b> "ตอนนี้ห้องแช่แข็งปกติไหม ดูจากจอนี้"</span></li>
<li><span>เขียนงาน 2 <b>รับมือเหตุ</b> "ถ้าคุณเป็นหัวหน้ากะ ตอนนี้จะทำอะไร" (ก่อนให้ทำ คุณทำให้เกิดเหตุเอง เช่น หมุนลูกบิดบน Eva Kit ถึงระดับอันตราย · <b>ไม่มีบอร์ด:</b> หมุนที่แผง <b>HW</b> ของ Emulator)</span></li>
<li><span>เขียนงาน 3 <b>สั่งจากไกล</b> "สมมติคุณอยู่ที่ออฟฟิศ ใช้แอปนี้รับทราบเหตุ" (ยื่นแอปโหมด scene บนโน้ตบุ๊ก Scene ให้ · <b>ไม่มีบอร์ด:</b> บอร์ดตอบไม่ได้ ให้เขียนงานไว้ก่อน แล้วลองจริงตอนโค้ชสาธิตบอร์ด)</span></li>
<li><span>อ่านทั้ง 3 งานทวนหาคำเทคนิค แล้วเขียนใหม่ให้เป็นคำของผู้ใช้</span></li>
<li><span>ซ้อมพูดเปิดกับเพื่อนข้าง ๆ 1 รอบ</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> สคริปต์ 3 งาน งานละ 1 ประโยคเป็นคำของผู้ใช้ ผูกกับจอจริง เช่น เหตุ <code>man_trap</code> ของ <code>hmi-logistics-scene-basic</code> · <b>ผ่านเมื่อ</b> โค้ชอ่านแล้วไม่มีคำเทคนิค และทุกงานวัดผลได้ (สำเร็จ / ไม่สำเร็จ / เวลา)</div>
</div>
</div>

<div class="cols">
<div class="warn">อย่าใช้: "ลอง subscribe topic alarm" · "กดปุ่มที่ publish ack"</div>
<div class="tip" style="margin:.25em 0">ใช้: "ตอนนี้มีอะไรต้องรีบทำไหม" · "บอกระบบว่าคุณเห็นแล้ว"</div>
</div>

---

## กิจกรรม 4 ทดสอบจริงกับผู้ใช้ 1 คน

<div class="play">
<div>
<div class="duo">
<figure><img src="img/ex/hmi-elder-care-scene-basic.webp" alt="จอ reTerminal บ้านพักผู้สูงอายุ"><figcaption>จอของเพื่อนต่างสาย เช่น <code>hmi-elder-care-scene-basic</code>: เราไม่เคยเห็น เหมือนผู้ใช้จริง</figcaption></figure>
<figure><img src="img/course/app-acked.webp" alt="แอปรับทราบแล้ว บอร์ดรับแล้ว"><figcaption>งาน 3: รับทราบจากแอปบนโน้ตบุ๊ก Scene</figcaption></figure>
</div>
<div class="credit">ภาพจาก BENTO Emulator และแม่แบบ Mobile App</div>
</div>
<div>
<ol class="steps">
<li><span>จับคู่<b>ต่างสาย</b> A เป็นผู้ใช้ ลองของ B แล้วสลับ คนละ 15 นาที (สามคน A→B→C→A คนละ 10 นาที)</span></li>
<li><span>B เปิดชุดของตัวเองให้ทำงาน (Eva Kit, reTerminal, Scene, แอปโหมด scene) แล้วให้ A นั่งหน้าจอ<br><b>ไม่มีบอร์ด:</b> เปิดจอพื้นฐานของสายใน Emulator (ป้าย SIM) ให้ A ลองงาน 1 กับ 2 ส่วนงาน 3 รอโค้ชสาธิตบอร์ด<br>ลงจอเพื่อนบน reTerminal: ดู 2 หน้าถัดไป</span></li>
<li><span>B พูดเปิดตามสคริปต์ แล้วยื่นงาน 1, 2, 3 ทีละงาน ไม่ชี้ ไม่ใบ้ ไม่แก้ตัว</span></li>
<li><span>B จดลงใบงาน DT ขั้น 5 (<code>dt-5-test_th.md</code>): สำเร็จไหม, เวลา, ลังเลตรงไหน, <b>คำพูดคำต่อคำ</b> ของ A</span></li>
<li><span>ครบเวลาแล้วสลับบทบาท</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> A ทำงานเองโดยไม่ถูกชี้ และใบงานมีเวลา กับคำพูดคำต่อคำ · <b>ผ่านเมื่อ</b> ใบงาน DT ขั้น 5 มีผลครบ 3 งาน และคำพูดของผู้ทดสอบอย่างน้อย 2 ประโยค</div>
<div class="tip">ติดเกิน 2 นาที: พูดว่า "ไม่เป็นไร ไปงานต่อไป" แล้วจดว่างานไหนติด</div>
<div class="warn">ไม่จดชื่อ ใช้บทบาทแทน · ขออนุญาตก่อนอัด · มีคนหน้างานจริง ทดสอบกับเขาแทน (โทรวิดีโอได้)</div>
</div>
</div>

---

## ลงจอของเพื่อนต่างสายบน reTerminal (1/2) เปิดตัวอย่างแล้ว Program to Device

<div class="play">
<div>
<figure><img src="img/course/rt_board_hmi-elder-care-scene-basic.webp" alt="จอ reTerminal ขึ้นจอบ้านพักผู้สูงอายุ ป้าย SIM Set SCENE_IP first มุมซ้ายล่าง" style="max-height:260px"><figcaption style="font-size:.7em">จอบน reTerminal หลัง Program to Device ของ <code>hmi-elder-care-scene-basic</code></figcaption></figure>
<div class="credit">ภาพจาก reTerminal จริง (BENTO RPi reTerminal)</div>
</div>
<div>
<ol class="steps">
<li><span>ใน BENTO IDE ที่หน้า Welcome กดการ์ด <b>BENTO RPi (reTerminal)</b></span></li>
<li><span>ในหน้าตัวอย่าง (Examples) กดการ์ด <code>hmi-elder-care-scene-basic</code> แล้วกด <b>Open in Python</b></span></li>
<li><span>กด <b>Program to Device</b></span></li>
<li><span>ถ้า IDE ขึ้นการ์ด <b>Program your BENTO RPi</b> ทำตามหน้าถัดไป</span></li>
<li><span>ดู TERMINAL จนขึ้น <b>Upload Successful</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอ reTerminal ขึ้นจอบ้านพักผู้สูงอายุ ป้ายมุมซ้ายล่างเป็น <b>SIM  Set SCENE_IP first</b> (ยังไม่ได้ใส่ที่อยู่ Scene จอจึงวิ่งด้วยค่าจำลอง) · <b>ไม่มีบอร์ด:</b> เลือกบอร์ด <b>BENTO RPi (reTerminal)</b> แล้วกด <b>▶ Run on Emulator</b></div>
<div class="tip">ตัวอย่างลงบอร์ดจริงแล้วมี 3 ตัว: <code>hmi-elder-care-scene-basic</code> · <code>hmi-industry-scene-basic</code> · <code>hmi-pos-scene-basic</code> สายอื่น ใช้ Emulator หรือให้โค้ชสาธิต</div>
</div>
</div>

---

## ลงจอของเพื่อนต่างสายบน reTerminal (2/2) จับคู่บอร์ดกับ IDE

<div class="play">
<div>
<div class="duo">
<figure><img src="img/course/rt_step1_settings_bento_ide.webp" alt="จอ reTerminal หน้า Settings เลือก BENTO IDE มีกล่องว่าง 6 ช่อง" style="max-height:150px"><figcaption style="font-size:.66em">① Settings > BENTO IDE</figcaption></figure>
<figure><img src="img/course/rt_step2_ide_pin_card_masked.webp" alt="การ์ด Program your BENTO RPi ใน IDE ปิดเลข PIN ไว้" style="max-height:150px"><figcaption style="font-size:.66em">② การ์ดใน IDE</figcaption></figure>
</div>
<div class="duo">
<figure><img src="img/course/rt_step3_board_pin_pad_empty.webp" alt="จอ reTerminal ขอ Enter your BENTO PIN ช่องว่าง" style="max-height:150px"><figcaption style="font-size:.66em">③ จอบอร์ดขอ BENTO PIN</figcaption></figure>
<figure><img src="img/course/rt_step4_is_this_your_board_masked.webp" alt="การ์ด Is this your board? ปุ่ม No และ Yes" style="max-height:150px"><figcaption style="font-size:.66em">④ Is this your board?</figcaption></figure>
</div>
<div class="credit">ภาพจาก reTerminal และ IDE จริง ปิดเลข PIN แล้ว</div>
</div>
<div>
<ol class="steps">
<li><span>บน reTerminal กด <b>Settings</b> แล้วเลือก <b>BENTO IDE</b> จะเห็นกล่อง PIN 6 ช่อง</span></li>
<li><span>ดู PIN 6 หลักในการ์ด <b>Program your BENTO RPi</b> ของ IDE แล้วพิมพ์ลงกล่องบนจอ reTerminal (PIN หมดอายุใน 2 นาที)</span></li>
<li><span>จอ reTerminal ขึ้น <b>Enter your BENTO PIN</b> ให้เจ้าของบอร์ดพิมพ์ BENTO PIN ของตัวเอง (โค้ชบอก ไม่จดลงใบงาน) แล้วกด <b>OK</b></span></li>
<li><span>ใน IDE เมื่อการ์ด <b>Is this your board?</b> ขึ้น กด <b>Yes</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> การ์ด <b>Is this your board?</b> ขึ้นหลังพิมพ์ PIN ครบ · กด <b>Yes</b> แล้ว TERMINAL ขึ้น <b>Upload Successful</b> · <b>ไม่มีบอร์ด:</b> ข้ามหน้านี้ ใช้ <b>▶ Run on Emulator</b></div>
<div class="warn">ไม่ถ่ายรูปหรือจดเลข PIN ไว้ในใบงานหรือสไลด์</div>
</div>
</div>

---

<!-- _class: sec -->

<div class="when">2:20 – 2:45 · งานรวม (ระดับ 5)</div>

# งานรวม · แก้ 1 จุด แล้วทดสอบซ้ำ

<div class="flow"><b>เห็นอะไร<br>ข้อเท็จจริง</b><i>→</i><b>แปลว่าอะไร<br>ตีความ</b><i>→</i><b>จะแก้อะไร<br>1 จุด</b><i>→</i><b>ทดสอบซ้ำ<br>จับเวลา</b></div>

<div class="boss" style="color:#37474f"><b>ผ่านเมื่อ</b> งานที่เคยไม่สำเร็จหรือช้า สำเร็จหรือเร็วขึ้นในรอบที่ 2 และชี้บรรทัดที่แก้ให้โค้ชดูได้ (นับเป็นของที่ฉันทำเอง 1 อย่าง)</div>

---

## งานรวม: แยกสิ่งที่เห็น ออกจากการตีความ

<div class="cols">
<div class="c55">

| เห็นอะไร | แปลว่าอะไร | จะแก้อะไร |
|---|---|---|
| แตะป้ายสถานะ 3 ครั้ง | ป้ายดูเหมือนปุ่ม | ป้ายเป็นแถบสีเรียบ ปุ่มจริงมีขอบ |
| หาปุ่มรับทราบ 40 วินาที | ปุ่มอยู่ไกลจากเตือน | ย้ายปุ่มไปใต้ข้อความเตือน |
| "สีเหลืองนี่เสียหรือยัง" | สีไม่บอกความหมาย | เพิ่มคำ "เฝ้าระวัง" ข้างสี |

</div>
<div>
<div class="shot"><img src="img/ex/hmi-elder-care-scene-basic.webp" alt="จอที่ปุ่มรับทราบเตือนอยู่ใต้กล่องเตือน และมีคำกำกับข้างสี" style="max-height:250px"></div>
<div class="credit">ตัวอย่างที่ทำไว้แล้ว: ปุ่ม <b>รับทราบเตือน</b> อยู่ใต้กล่องเตือน และมีคำกำกับทุกสี · ภาพจาก BENTO Emulator</div>
</div>
</div>

<div class="see"><b>ควรเห็น</b> งานที่เคยติด ทำได้ในรอบที่ 2 (ดูเวลาในใบงาน) · แก้ไฟล์บนบอร์ด กด <b>Program to Device</b> อีกครั้ง · <b>ไม่มีบอร์ด:</b> กด <b>▶ Run on Emulator</b> แทน</div>
<div class="tip">สิ่งที่แก้จากผลทดสอบ นับเป็น <b>ของที่ฉันทำเอง</b> ได้ 1 อย่าง ถ้าชี้ในโค้ดและอธิบายได้</div>

---

## ความสามารถเพิ่มเติม (ไม่บังคับ)

<div class="shot"><img src="img/ex/aiot-s12-07-spangroup-event-log.webp" alt="แถบบันทึกเหตุการณ์บนจอ เวลาและเหตุ" style="max-height:300px"></div>
<div class="credit">ภาพจาก BENTO Emulator</div>
<div class="quest"><b class="lv">เพิ่มเติม</b> บันทึกเหตุการณ์บนจอ · <a href="https://ide.bentoedge.com/?example=aiot-s12-07-spangroup-event-log" target="_blank"><code>aiot-s12-07-spangroup-event-log</code></a> แถบเวลา + เหตุ ให้ผู้ใช้ย้อนดูได้ว่าอะไรเกิดก่อนหลัง</div>

---

## ส่งค่า Eva แทนเซนเซอร์ 1 ตัว (ผสมจริง + จำลอง ขั้น C)

<div class="quest"><b class="lv">ผสมจริง + จำลอง</b> ค่าจริงจาก Eva ขึ้นแทนเซนเซอร์ 1 ตัวในระบบ ตัวอื่นยังจำลอง<br><b>ทำ:</b> ทำตามขั้น C ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/HYBRID_th.md" target="_blank">ผสมจริง + จำลอง</a> (ฟาร์มผัก ความชื้นดิน) ส่ง <code>{"soil": ค่า}</code> ไปหัวข้อ <code>farm/field/soil1</code> แล้วกด <b>ใช้ค่าจากบอร์ด</b> ที่แถว <b>ความชื้นดิน</b> กับดัก: คีย์ต้องเป็น <code>soil</code> ไม่ใช่ <code>moisture</code> ถ้าผิดอุปกรณ์ค้าง <b>รอบอร์ด</b><br><b>ควรเห็น:</b> ตัวนับขึ้น <code>จำลอง 3 · รอบอร์ด 0 · รับจากบอร์ดแล้ว 1</code> และเกจขึ้น <b>จริง</b> (ภาพถ่ายส่งโค้ช) สายอื่นเลือกเซนเซอร์ที่จดไว้ในคาบ 3 และถามโค้ชหาคีย์ของระบบ<br><b>ไม่มีบอร์ด:</b> ขั้นนี้ต้องใช้ Eva Kit จริง ให้อ่านขั้น C ในหน้า HYBRID แล้วดูภาพผลของจริงด้านล่าง</div>

<div class="shot"><img src="img/course/hybrid-real-value.webp" alt="เลข 1 แถวบอร์ด farm-soil1 เลข 2 ตัวนับ จำลอง 3 รอบอร์ด 0 รับจากบอร์ดแล้ว 1 เลข 3 เกจความชื้นดิน S-1 ขึ้นป้ายจริง เลข 4 แถวของบอร์ดในแผงข้อความ MQTT" style="max-height:230px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.0 ระบบฟาร์มผัก (ชื่อบอร์ดตัวอย่างในภาพ) · ① แถวบอร์ด ② ตัวนับ ③ เกจ ขึ้น <b>จริง</b> ④ แถวใน MQTT ที่มาเป็น <b>บอร์ด</b></div>

<div class="tip">ป้าย <b>จริง</b> / <b>จำลอง</b> และคอลัมน์ <b>ที่มา</b> บอกว่าค่ามาจากไหน ขั้นเต็มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/HYBRID_th.md" target="_blank">ผสมจริง + จำลอง</a> ขั้น D (แทน gateway หรือ PLC) จะมาทีหลัง</div>

---

## ใช้โบรกเกอร์ห้องเรียน broker.bentoedge.com

<div class="quest"><b class="lv">โบรกเกอร์ห้องเรียน</b> รู้ว่า MVP ใช้ broker ของ Scene<br><b>ทำ:</b> Eva Kit และ reTerminal ใช้ broker ของ Scene ที่จับคู่ ตามเดิม ไม่ต้องพิมพ์ broker โบรกเกอร์ห้องเรียน<br><b>ผ่านเมื่อ:</b> บอกได้ว่า MVP ต่อ broker ของ Scene</div>

<div class="tip">ทางหลักคือ TLS พอร์ต <code>8886</code> (ใบรับรองสาธารณะ ไม่ต้องติดตั้งไฟล์) ใช้ได้กับ Eva Kit · reTerminal โมดูล MQTT ใช้พอร์ต <code>1884</code> (ไม่เข้ารหัส) โค้ชบอกค่าที่ใช้ · Eva Kit ต้องเฟิร์มแวร์ 1.13.4 ขึ้นไป เฉพาะ <code>broker.bentoedge.com</code> เก่ากว่านั้นใช้ทางสำรอง <code>1884</code> (ไม่เข้ารหัส) <code>mosquitto</code> และ Python (paho 2) ใช้ได้ทั้งสองพอร์ต ส่วน MQTT Explorer ให้ใช้ทางจับคู่กับ Scene ตามเดิม หน้าเว็บใช้ <code>wss</code> <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/CLASS_BROKER_th.md" target="_blank">ค่าที่ต้องใช้ topic และเมื่อต่อไม่ได้</a></div>

---

## ใส่ยืนยัน N รอบใน on_&lt;id&gt;() แล้วดูว่าภารกิจของสายเรายังทันเวลา

<div class="cols"><div>

<div class="quest"><b class="lv">หน้างานของกลุ่ม</b> ใส่การยืนยัน N รอบลงใน <code>on_&lt;id&gt;()</code> แล้วดูว่ายังทันเวลา<br><b>ทำ:</b> ① จดเวลาจากข้อ <b>ภายใน … วินาที</b> ② นับรอบที่เงื่อนไขจริงติดกัน คืน <code>True</code> เมื่อครบ N ③ รันบน Emulator ที่ต่อ Scene แล้วกด <b>เริ่ม</b> ของภารกิจ ④ เพิ่ม N หาค่ามากสุดที่ยังผ่าน<br><b>ควรเห็น:</b> การ์ดภารกิจขึ้นผลอย่างใดอย่างหนึ่ง ผ่าน / ไม่ผ่าน / ยังตัดสินไม่ได้ ผลของสายเราโค้ชเฉลยบนจอ · <b>ไม่มีบอร์ด:</b> ขั้นนี้ใช้ Emulator อยู่แล้ว<br><b>ผ่านเมื่อ:</b> บอกได้ว่า N เท่าไรเริ่มไม่ทัน เพราะอะไร</div>

<div class="tip">กด <b>เริ่ม</b> แล้วภารกิจไม่นับ: สลับสวิตช์ <b>Cycle req</b> ในแผงรีจิสเตอร์ PLC ใหม่หนึ่งครั้ง<br>สี่ขั้นทุกคาบ: ① ทายจากการ์ดภารกิจ ② คลิก <code>on_&lt;id&gt;()</code> ในแผง OUTLINE แล้วรันบนบอร์ดหรือ Emulator ที่ต่อ Scene ③ แก้ให้เป็นของฉัน ④ ให้ภารกิจตัดสิน ตารางกลุ่มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/MY_SCENE_th.md" target="_blank">สนามของฉัน</a></div>

</div><div class="c40">
<div class="shot"><img src="img/course/myscene-s13-confirm.webp" alt="เลข 1 on_curtain_stop ที่แก้ให้นับ lc_n แล้วคืน True เมื่อเห็นม่านถูกบัง 2 รอบติด เลข 2 การ์ดภารกิจม่านแสงถูกบัง light_curtain_trip ข้อ ภายใน 3 วินาที" style="max-height:380px"></div>
<div class="credit">ภาพตัวอย่างจากสายเครื่องจักร ภาพจาก BENTO Scene 0.6.9 ① N = 2 ② การ์ดภารกิจของตัวอย่างนี้ · ผลของสายเรา โค้ชเฉลยบนจอ</div>
</div></div>

---

## ติดขัด?

<div class="cols">
<div class="c55">

| อาการ | ลองทำ |
|---|---|
| Scene ไม่เห็นข้อความจาก Eva | เทียบ `BROKER` `BROKER_PORT` `PREFIX` กับ 5 บรรทัดในแผงต่อบอร์ด (พอร์ตดูจากแผงต่อบอร์ด) |
| ต่อติดแล้วหลุดสลับกับเพื่อน | client id ซ้ำ · บอร์ดที่จับคู่แล้วต่อด้วย `client_id=None` ใช้ชื่อที่จับคู่ (กติกาข้อ 4 คาบ 11) |
| จอขึ้น SIM เหลือง | `BROKER` ว่างหรือต่อไม่ได้ ยังทดสอบกับผู้ใช้ได้ |
| ผู้ทดสอบทำงาน 1 ไม่ได้เลย | จดไว้ นี่คือสิ่งที่ต้องแก้ข้อแรก |
| ไม่มีคนหน้างานจริง | วันนี้เพื่อนต่างสาย ระหว่างสัปดาห์โทรวิดีโอ |
| N รอบทำให้เตือนช้าเกิน | ลด N หรืออ่านค่าถี่ขึ้น แล้วบอกเหตุผลเป็นตัวเลข |

</div>
<div>
<div class="shot"><img src="img/ex/aiot-s10-07-disconnect-frees-id.webp" alt="บอกลาให้ถูกวิธีแล้วกลับมาใหม่ ชื่อว่างทันทีหลังบอกลา" style="max-height:260px"></div>
<div class="credit">client id ซ้ำ: ดู <a href="https://ide.bentoedge.com/?example=aiot-s10-07-disconnect-frees-id" target="_blank"><code>aiot-s10-07-disconnect-frees-id</code></a> · ภาพจาก BENTO Emulator</div>
</div>
</div>

---

## Design Thinking สัปดาห์นี้: Test

<div class="dt">

**ใบงาน:** `design-thinking/dt-5-test_th.md` · **สคริปต์:** `project/USER_TEST_SCRIPT_th.md`

1. ผู้ทดสอบ (บทบาท ไม่ใส่ชื่อ)
2. งาน 3 งาน: สำเร็จไหม · เวลา · เขาพูดอะไร
3. สิ่งที่เห็น: ลังเล · ชอบ · ไม่ได้ใช้เลย
4. สิ่งที่จะแก้ก่อน Demo Day เรียงตามความสำคัญ

</div>

ระหว่างสัปดาห์: ทดสอบกับ **คนหน้างานจริง** อีก 1 คน ถ้าทำได้

---

<!-- clip:begin -->
## คลิปประจำสัปดาห์ที่ 13: คลิปลงมือ

<div class="clip"><b>โจทย์</b> MVP ครบ 4 ชิ้นกับผู้ใช้คนแรก: ผู้ทดสอบทำอะไรไม่ได้หรือพูดอะไร 1 อย่าง คุณแยกสิ่งที่เห็นออกจากสิ่งที่ตีความอย่างไร แก้จุดไหน และทดสอบซ้ำแล้วเป็นอย่างไร ทำคลิป ยาวไม่เกิน 2:00 นาที · แนะนำแนวตั้ง 9:16 (แนวนอนก็ได้) ส่งที่ space.bentoedge.com ส่งก่อนคาบ 14</div>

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
<div class="shot"><img src="img/ex/aiot-s12-02-confirm-n.webp" alt="ป้ายซ้ายเชื่อทันที ป้ายขวายืนยัน 3 รอบก่อนเตือน" style="max-height:250px;background:#fff"></div>
<div class="credit">ภาพตัวอย่าง: กฎยืนยัน N รอบกันเตือนผิด</div>
</div>
</div>

<div class="tip"><b>เล่าครบ 4 เรื่องในการ์ดข้างบน</b><br>ห้ามมีรหัส Wi-Fi รหัสผ่าน หรือข้อมูลส่วนตัวของคนอื่น <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/clips/README_th.md" target="_blank">อ่านกติกาเต็ม</a></div>

---

<!-- clip:end -->

<!-- video:1hHMwLxN6EM -->
## การบ้าน ดูวิดีโอ: Michael Seibel - How to Plan an MVP

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/1hHMwLxN6EM" title="Michael Seibel - How to Plan an MVP" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>Michael Seibel - How to Plan an MVP</b><br>ช่อง Y Combinator · ราว 14 นาที<br><a href="https://www.youtube.com/watch?v=1hHMwLxN6EM" target="_blank" rel="noopener">youtube.com/watch?v=1hHMwLxN6EM</a></p>
<p><b>ดูอะไร:</b> ฟังว่า MVP คือของเล็กที่สุดที่ปล่อยให้คนลองได้เร็ว แล้วเรียนรู้จากเขา</p>
<p><b>ดูแล้วตอบ:</b> ระดับ 1 ของเราตัดอะไรออกได้อีก โดยยังพิสูจน์ได้ว่าค่าผ่านครบ 4 ชิ้น</p>
</div>
</div>

---

<!-- /video:1hHMwLxN6EM -->

<!-- video:LKaCtvvhbcg -->
## การบ้าน ดูวิดีโอ: Usability Test Facilitation: 6 Mistakes to Avoid

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/LKaCtvvhbcg" title="Usability Test Facilitation: 6 Mistakes to Avoid" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>Usability Test Facilitation: 6 Mistakes to Avoid</b><br>ช่อง NNgroup · ราว 6 นาที<br><a href="https://www.youtube.com/watch?v=LKaCtvvhbcg" target="_blank" rel="noopener">youtube.com/watch?v=LKaCtvvhbcg</a></p>
<p><b>ดูอะไร:</b> สังเกตข้อผิดพลาดของผู้ทดสอบ เช่น บอกใบ้ หรือรีบอธิบายแทนผู้ใช้</p>
<p><b>ดูแล้วตอบ:</b> ตอนผู้ใช้ติด เราควรพูดอะไร และไม่ควรพูดอะไร</p>
</div>
</div>

---

<!-- /video:LKaCtvvhbcg -->

<!-- video:n8MnoJyl3W4 -->
## การบ้าน ดูวิดีโอ: Usability Testing 101

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/n8MnoJyl3W4" title="Usability Testing 101" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>Usability Testing 101</b><br>ช่อง NNgroup · ราว 2 นาที<br><a href="https://www.youtube.com/watch?v=n8MnoJyl3W4" target="_blank" rel="noopener">youtube.com/watch?v=n8MnoJyl3W4</a></p>
<p><b>ดูอะไร:</b> ดูว่าการทดสอบคือให้ผู้ใช้ทำงานจริง แล้วเราเฝ้าดูโดยไม่ช่วย</p>
<p><b>ดูแล้วตอบ:</b> งานที่เราจะให้ผู้ใช้ลองทำกับ MVP ของเรา 1 งาน คืออะไร และเราจะดูอะไรระหว่างเขาทำ</p>
</div>
</div>

---

<!-- /video:n8MnoJyl3W4 -->

<!-- _class: sec -->

<div class="when">2:45 – 3:00 · สรุปท้ายคาบ</div>

# สรุปท้ายคาบ

<div class="budget"><span>กิจกรรมที่ผ่าน <b>0–5</b></span><span>ความมั่นใจ <b>1–5</b></span><span>ผู้ใช้สอนอะไรเรา <b>1 ประโยค</b></span><span>คาบหน้าจะทำให้อะไร <b>เสถียรขึ้น</b></span></div>

<ul class="anim-in" style="font-size:.9em">
<li>MVP ระดับ 1 คือ <b>ค่าเดียวกันครบ 4 ชิ้น</b> และคำสั่งกลับ 1 คำสั่ง</li>
<li>ไม่ขึ้น: <b>ไล่จากต้นทาง</b> แก้จุดพังแรก</li>
<li>ยืนยัน N รอบ: <b>ช้าลง N × รอบอ่านค่า</b> ตอบเป็นตัวเลข</li>
<li>ผู้ใช้กดผิด <b>แก้ที่จอของเรา</b></li>
</ul>

<div class="chal">คาบหน้า: ให้ MVP กลับมาทำงานเองหลังล่ม และซ้อมสาธิต · เตรียม MVP ระดับ 1 รันได้ · Eva Kit ตั้งค่า TLS ของคาบ 5 แล้ว · ชื่ออุปกรณ์ไม่ซ้ำใคร</div>
