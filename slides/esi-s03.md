---
marp: true
theme: default
paginate: true
transition: fade
header: "[หน้าหลักคอร์ส](../index.html#s03)"
title: "คาบที่ 3 Eva Kit รู้สึกได้: Embedded Systems Integration"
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
.use { font-size:.78em; margin:.25em 0 .1em; color:#124e78; }
.fb { background:#fff8e1; border-left:6px solid #ff9f1c; border-radius:8px; padding:.2em .6em; margin-top:.5em; font-size:.68em; }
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

![bg right:42% contain](img/ex/aiot-s05-03-pot-setpoint-deadband.webp)

# คาบ 03 Eva Kit รู้สึกได้

## อ่าน ตัดสิน ลงมือ ในลูปเดียวที่ทำหลายงานต่างรอบเวลา

> **ในลูปห้ามมี `sleep` ยาว** หลับ 5 วินาที ก็ไม่เห็นปุ่มเลย 5 วินาที

Embedded Systems Integration · คาบ 3 / 15

---

## วันนี้เราจะได้อะไร

<style scoped>table{font-size:.66em}</style>

<p style="font-size:.85em;font-weight:600;margin:.1em 0">เรื่องเดียวของวันนี้: <b>อ่านเซนเซอร์ → ตัดสิน → ลงมือ ในลูปเดียวที่ไม่หลับยาว</b></p>

| ภาพ | ทำอะไร (ตัวอย่างที่ใช้) | ควรเห็น | ใช้จริงตรงไหน |
|---|---|---|---|
| <img src="img/ex/aiot-s01-11-lights-and-a-button.webp" alt="จอไฟจริงกับปุ่มจริง" style="height:40px;width:auto;max-width:none;filter:none"> | **1 กดปุ่มแล้วนับ ให้ไฟตามทุกครั้งที่กด** `aiot-s01-11-lights-and-a-button` | กดค้างครั้งเดียว ตัวนับขึ้น 1 | ปุ่มเรียกลิฟต์ นับ "กี่ครั้ง" ไม่ใช่ "นานแค่ไหน" |
| <img src="img/ex/aiot-s05-03-pot-setpoint-deadband.webp" alt="ลูกบิดกับ deadband" style="height:40px;width:auto;max-width:none;filter:none"> | **2 ลากนิ้ว หมุนลูกบิด และดูว่าค่าไหนถูกส่งจริง** `aiot-s05-01-capsense-dimmer` `aiot-s05-03-pot-setpoint-deadband` | ไฟหรี่ตามนิ้ว ลูกบิดสั่นเองแต่ค่าที่ส่งนิ่ง | ตัวหรี่ไฟแบบแตะ ปุ่มหมุนตั้งอุณหภูมิ |
| <img src="img/ex/aiot-s08-02-mic-sound-level-meter.webp" alt="จอเครื่องวัดเสียง" style="height:40px;width:auto;max-width:none;filter:none"> | **3 วัดเสียงห้อง และจับเวลาลูปที่เดินช้า** `aiot-s08-02-mic-sound-level-meter` `aiot-s01-07-ticks-and-beat` | ป้าย ห้องเงียบ / มีเสียง · ช้าสะสมโตทุกรอบ | เครื่องวัดเสียงโรงงาน ปุ่มหยุดฉุกเฉินที่ลูปหลับจนไม่ตอบ |
| <img src="img/ex/aiot-s12-01-state-machine.webp" alt="จอเครื่องสถานะสามสถานะ" style="height:40px;width:auto;max-width:none;filter:none"> | **4 กดปุ่มระหว่างลูปส่งข้อมูล และจัดสถานะ 3 ระดับ** `aiot-s10-05-send-every-5s-still-listen` `aiot-s12-01-state-machine` · ต่อยอดภารกิจ Scene `room_hot` (ดูหน้าภารกิจ My Room) | กดทุกครั้งถูกนับ · ป้ายเปลี่ยน OK → WARN → ALERT | ป้ายเตือนเหลือง/แดงของห้องเซิร์ฟเวอร์ |
| <img src="img/course/s02-field-watch-screen.webp" alt="จอเฝ้าเครื่องด้วยเสียง" style="height:40px;width:auto;max-width:none;filter:none"> | **งานรวม ประกอบอุปกรณ์ที่ฟังเสียงเครื่อง ตัดสิน เตือน และรอรับทราบ** `s03_field_watch.py` (ไฟล์ของคอร์ส) | ปกติ → เฝ้าดู → เตือน! กดรับทราบแล้วไฟนิ่ง | เฝ้าเสียงมอเตอร์หรือปั๊มตอนไม่มีคนอยู่ |

<div class="timeline">
<div style="flex:20;background:#546e7a"><b>0:00</b>คลิปเพื่อน<br>สุ่มถามสด</div>
<div style="flex:30;background:#8e24aa"><b>0:20</b>โค้ชสาธิต<br>ปูพื้น + ลองเล่น</div>
<div style="flex:75;background:#2e7d32"><b>0:50</b>ลงมือ<br>กิจกรรม 1 → 4</div>
<div style="flex:10;background:#ff9f1c"><b>2:05</b>พัก</div>
<div style="flex:30;background:#c62828"><b>2:15</b>งานรวม<br>อุปกรณ์ภาคสนาม</div>
<div style="flex:15;background:#37474f"><b>2:45</b>สรุปท้ายคาบ</div>
</div>

<div class="tip">ขั้นที่ส่งลงบอร์ดมีบรรทัด <b>บอร์ดยังไม่พร้อม</b> ให้ทำใน Emulator แผง <b>HW</b> · กิจกรรม 2 ใช้ได้กับ Eva Kit เท่านั้น</div>

<div class="credit">ภาพจาก BENTO Emulator · ภาพงานรวมคือ <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s03-eva-sense/examples/s03_field_watch.py" target="_blank">s03_field_watch.py</a> บน PSoC Edge Eval Kit · ใบงาน sessions/s03-eva-sense/README.md</div>

---

## เริ่มตรงไหนดี เลือกประตูที่ถนัด

<div class="trio anim-in">
<figure><img src="img/ex/aiot-s01-07-ticks-and-beat.webp" alt="จอรอบเวลาของลูป คาบรอบจริงและเวลาช้าสะสม"><figcaption style="font-size:.8em"><b>ลงมือก่อน</b> เปิด <a href="https://ide.bentoedge.com/?example=aiot-s01-07-ticks-and-beat" target="_blank"><code>aiot-s01-07-ticks-and-beat</code></a> แล้วกด Run on Emulator ได้เลย</figcaption></figure>
<figure><img src="img/ex/aiot-s10-05-send-every-5s-still-listen.webp" alt="จอลูปเดียวสอง timer นับรอบลูปทุก 100 ms ส่งทุก 5 วินาที"><figcaption style="font-size:.8em"><b>อ่านหลักก่อน</b> อ่านหน้า "ลูปเดียว หลายงาน" หน้าเดียวพอ แล้วค่อยเริ่มกิจกรรม 1</figcaption></figure>
<figure><img src="img/ex/aiot-s05-03-pot-setpoint-deadband.webp" alt="ลูกบิดตั้งอุณหภูมิกับ deadband"><figcaption style="font-size:.8em"><b>ดูตัวอย่างก่อน</b> ถามตัวเองว่าจอนี้ตอบคำถามอะไรให้คนหน้างาน</figcaption></figure>
</div>

<div class="tip">ถ้าใช้เครื่องมือ AI ช่วยเขียน: ก่อนส่ง ชี้ให้เพื่อนดูได้ว่า 3 บรรทัดสำคัญทำอะไร (หน้าโค้ดวันนี้ติดเลข ① ② ③ ไว้ให้แล้ว)</div>

<div class="no">ติดแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย</div>

---

## ทำไมต้องสนใจ: ปั๊มที่กดหยุดไม่ได้

<div class="fig">
<svg viewBox="0 0 1000 250" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:300px" role="img" aria-label="ลูปที่หลับ 5 วินาทีไม่เห็นการกดปุ่มเลย ส่วนลูปที่พักทีละ 100 มิลลิวินาทีเห็นครบ">
<text x="20" y="72" font-size="17" font-weight="700" fill="#c62828">sleep(5)</text>
<text x="20" y="162" font-size="17" font-weight="700" fill="#2e7d32">พักทีละ 100 ms</text>
<rect x="170" y="52" width="12" height="30" fill="#2e7d32"/>
<rect x="182" y="52" width="383" height="30" fill="#cfd8dc"/>
<text x="194" y="73" font-size="15" fill="#455a64">หลับ 5 วิ</text>
<rect x="565" y="52" width="12" height="30" fill="#2e7d32"/>
<rect x="577" y="52" width="383" height="30" fill="#cfd8dc"/>
<text x="589" y="73" font-size="15" fill="#455a64">หลับ 5 วิ</text>
<rect x="956" y="52" width="6" height="30" fill="#2e7d32"/>
<rect x="170.0" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="177.9" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="185.8" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="193.7" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="201.6" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="209.5" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="217.4" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="225.3" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="233.2" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="241.1" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="249.0" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="256.9" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="264.8" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="272.7" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="280.6" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="288.5" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="296.4" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="304.3" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="312.2" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="320.1" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="328.0" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="335.9" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="343.8" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="351.7" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="359.6" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="367.5" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="375.4" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="383.3" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="391.2" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="399.1" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="407.0" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="414.9" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="422.8" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="430.7" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="438.6" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="446.5" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="454.4" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="462.3" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="470.2" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="478.1" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="486.0" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="493.9" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="501.8" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="509.7" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="517.6" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="525.5" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="533.4" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="541.3" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="549.2" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="557.1" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="565.0" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="572.9" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="580.8" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="588.7" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="596.6" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="604.5" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="612.4" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="620.3" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="628.2" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="636.1" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="644.0" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="651.9" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="659.8" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="667.7" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="675.6" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="683.5" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="691.4" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="699.3" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="707.2" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="715.1" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="723.0" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="730.9" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="738.8" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="746.7" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="754.6" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="762.5" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="770.4" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="778.3" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="786.2" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="794.1" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="802.0" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="809.9" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="817.8" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="825.7" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="833.6" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="841.5" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="849.4" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="857.3" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="865.2" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="873.1" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="881.0" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="888.9" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="896.8" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="904.7" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="912.6" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="920.5" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="928.4" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="936.3" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="944.2" y="142" width="2.5" height="30" fill="#66bb6a"/>
<rect x="952.1" y="142" width="2.5" height="30" fill="#66bb6a"/>
<line x1="170" y1="200" x2="960" y2="200" stroke="#90a4ae" stroke-width="2"/>
<text x="170" y="222" font-size="14" fill="#546e7a" text-anchor="middle">0</text>
<text x="249" y="222" font-size="14" fill="#546e7a" text-anchor="middle">1</text>
<text x="328" y="222" font-size="14" fill="#546e7a" text-anchor="middle">2</text>
<text x="407" y="222" font-size="14" fill="#546e7a" text-anchor="middle">3</text>
<text x="486" y="222" font-size="14" fill="#546e7a" text-anchor="middle">4</text>
<text x="565" y="222" font-size="14" fill="#546e7a" text-anchor="middle">5</text>
<text x="644" y="222" font-size="14" fill="#546e7a" text-anchor="middle">6</text>
<text x="723" y="222" font-size="14" fill="#546e7a" text-anchor="middle">7</text>
<text x="802" y="222" font-size="14" fill="#546e7a" text-anchor="middle">8</text>
<text x="881" y="222" font-size="14" fill="#546e7a" text-anchor="middle">9</text>
<text x="960" y="222" font-size="14" fill="#546e7a" text-anchor="middle">10</text>
<text x="960" y="244" font-size="14" fill="#546e7a" text-anchor="end">วินาที</text>
<g transform="translate(281 112)"><circle r="13" fill="#ffb74d"/><text y="5" font-size="13" font-weight="700" text-anchor="middle" fill="#5d4037">กด</text></g>
<g transform="translate(415 112)"><circle r="13" fill="#ffb74d"/><text y="5" font-size="13" font-weight="700" text-anchor="middle" fill="#5d4037">กด</text></g>
<g transform="translate(518 112)"><circle r="13" fill="#ffb74d"/><text y="5" font-size="13" font-weight="700" text-anchor="middle" fill="#5d4037">กด</text></g>
<g transform="translate(707 112)"><circle r="13" fill="#ffb74d"/><text y="5" font-size="13" font-weight="700" text-anchor="middle" fill="#5d4037">กด</text></g>
<g transform="translate(849 112)"><circle r="13" fill="#ffb74d"/><text y="5" font-size="13" font-weight="700" text-anchor="middle" fill="#5d4037">กด</text></g>
<g><animateMotion dur="9s" repeatCount="indefinite" path="M0 0 H790" keyPoints="0;1;1" keyTimes="0;0.92;1" calcMode="linear"/><rect x="170" y="40" width="830" height="140" fill="#fff" opacity=".8"/><line x1="170" y1="40" x2="170" y2="180" stroke="#124e78" stroke-width="2" stroke-dasharray="5 5"/></g>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.129;0.134;1"/><g stroke="#c62828" stroke-width="4"><path d="M272 58 l18 18 M290 58 l-18 18"/></g></g>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.129;0.134;1"/><circle cx="281" cy="157" r="9" fill="none" stroke="#1b5e20" stroke-width="4"/></g>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.285;0.29;1"/><g stroke="#c62828" stroke-width="4"><path d="M406 58 l18 18 M424 58 l-18 18"/></g></g>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.285;0.29;1"/><circle cx="415" cy="157" r="9" fill="none" stroke="#1b5e20" stroke-width="4"/></g>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.405;0.41000000000000003;1"/><g stroke="#c62828" stroke-width="4"><path d="M509 58 l18 18 M527 58 l-18 18"/></g></g>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.405;0.41000000000000003;1"/><circle cx="518" cy="157" r="9" fill="none" stroke="#1b5e20" stroke-width="4"/></g>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.626;0.631;1"/><g stroke="#c62828" stroke-width="4"><path d="M698 58 l18 18 M716 58 l-18 18"/></g></g>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.626;0.631;1"/><circle cx="707" cy="157" r="9" fill="none" stroke="#1b5e20" stroke-width="4"/></g>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.791;0.796;1"/><g stroke="#c62828" stroke-width="4"><path d="M840 58 l18 18 M858 58 l-18 18"/></g></g>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.791;0.796;1"/><circle cx="849" cy="157" r="9" fill="none" stroke="#1b5e20" stroke-width="4"/></g>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.95;0.955;1"/><rect x="610" y="2" width="380" height="34" rx="8" fill="#ffebee" stroke="#c62828" stroke-width="2"/><text x="800" y="25" font-size="17" font-weight="700" fill="#c62828" text-anchor="middle">กด 5 ครั้ง sleep(5) เห็น 0 ครั้ง</text></g>
</svg>
</div>

ทีมหนึ่งเขียน `time.sleep(5)` เพื่อ "ส่งค่าทุก 5 วินาที" วันสาธิตกดหยุดปั๊ม บางครั้งติด บางครั้งเงียบ เพราะตลอด 5 วินาทีนั้นโปรแกรมไม่ได้ดูอะไรเลย

<div class="credit">เรื่องเล่าจากหัวไฟล์ <a href="https://ide.bentoedge.com/?example=aiot-s10-05-send-every-5s-still-listen" target="_blank">aiot-s10-05-send-every-5s-still-listen</a></div>

---

## ข้อมูลบน Eva Kit มี 4 รูปแบบ แต่ละแบบอ่านไม่เหมือนกัน

<div class="cards anim-in">
<div class="card" style="background:#e65100"><svg viewBox="0 0 200 70" xmlns="http://www.w3.org/2000/svg" style="max-height:70px" aria-hidden="true"><path d="M5 55 H60 V15 H90 V55 H195" fill="none" stroke="#fff" stroke-width="5"/><circle cx="60" cy="15" r="8" fill="#ffd54f"/></svg><b>เหตุการณ์</b>ห้ามพลาด · ปุ่ม <code>gpio.button(0)</code> ปุ่มสัมผัส <code>btn0</code> <code>btn1</code> · อ่านถี่ จับ <b style="display:inline;font-size:1em">ขอบ</b> คือตอนเพิ่งกด</div>
<div class="card" style="background:#1565c0"><svg viewBox="0 0 200 70" xmlns="http://www.w3.org/2000/svg" style="max-height:70px" aria-hidden="true"><path d="M5 50 C50 50 70 20 110 22 S170 35 195 30" fill="none" stroke="#fff" stroke-width="5"/></svg><b>ระดับ</b>เปลี่ยนช้า · ลูกบิด <code>pot</code> 0–100 % แถบสัมผัส <code>slider</code> · อ่านห่างได้ ใช้ deadband</div>
<div class="card" style="background:#6a1b9a"><svg viewBox="0 0 200 70" xmlns="http://www.w3.org/2000/svg" style="max-height:70px" aria-hidden="true"><g stroke="#fff" stroke-width="5" fill="none"><path d="M100 60 V12"/><path d="M100 60 L160 45"/><path d="M100 60 L55 35"/></g><g fill="#fff" font-size="16" font-family="sans-serif"><text x="106" y="16">z</text><text x="164" y="50">x</text><text x="38" y="34">y</text></g></svg><b>เวกเตอร์</b>IMU <code>bmi270</code> ax ay az gx gy gz · อ่านทุกแกนในคำสั่งเดียว</div>
<div class="card" style="background:#2e7d32"><svg viewBox="0 0 200 70" xmlns="http://www.w3.org/2000/svg" style="max-height:70px" aria-hidden="true"><path d="M5 35 l6 -20 l6 38 l6 -30 l6 22 l6 -26 l6 34 l6 -18 l6 10 l6 -14 l6 8 l6 -4" fill="none" stroke="#fff" stroke-width="3"/><path d="M90 35 H130" stroke="#fff" stroke-width="4"/><path d="M122 27 L132 35 L122 43" fill="none" stroke="#fff" stroke-width="4"/><text x="145" y="45" fill="#fff" font-size="28" font-weight="700" font-family="sans-serif">42</text></svg><b>สตรีม</b>ไมโครโฟน · ให้เฟิร์มแวร์ย่อเหลือเลขเดียว <code>mic.level()</code></div>
</div>

<div class="cols" style="margin-top:.4em">
<div class="c40">
<div class="shot"><img src="img/ex/aiot-s01-12-every-sense-at-once.webp" alt="จอ IMU CapSense และลูกบิดในคำสั่งเดียว" style="max-height:170px"></div>
</div>
<div>
<div class="warn">บน Eva Kit <b>อย่าเรียก</b> <code>sensors.init()</code> หรือ <code>sensors.scan()</code> เพราะจะได้ <code>OSError</code> บัสเซนเซอร์เป็นของแกนจอ (CM55) ซึ่งอ่านค่าอยู่แล้วทุก 200 ms เราแค่ขอค่าด้วย <code>sensors.snapshot()</code> (ซ้าย: ภาพจาก BENTO Emulator เพิ่มเติม 1 คาบ 2)</div>
</div>
</div>

---

<!-- _class: sec -->

<div class="when">0:20 – 0:50 · โค้ชสาธิต + ลองเล่น</div>

# ปูพื้นก่อนลงมือ: ห้าภาพของการวัด

<div class="anim-in">
<table class="prep" style="width:100%;table-layout:fixed;border-collapse:collapse;font-size:.62em;line-height:1.25;color:#fff">
<thead><tr><th style="width:17%">ภาพ</th><th style="width:27%">โค้ชทำ (1 นาที)</th><th style="width:29%">ผู้เรียนลอง (3 นาที)</th><th style="width:27%">ได้อะไร</th></tr></thead>
<tbody>
<tr><td><b>ต่อจากคาบ 2</b></td><td>ทวนว่าคาบ 2 หมุนลูกบิดให้หน้าปัดขยับและแตะแผ่นสัมผัสบน Eva Kit ได้แล้ว ถามห้องว่า "ตัวเลขบนจอมาจากเซนเซอร์ตัวไหน"</td><td>เปิดไฟล์หน้าปัดของคาบ 2 <code>aiot-lvgl-sec3-eva-ex02-arc-gauge</code> หมุนลูกบิด แล้วหา <code>read_raw()</code> ในโค้ด</td><td>วันนี้เพิ่มวิธีอ่านให้ไม่พลาดและไม่ส่งถี่เกิน: ปุ่มจับขอบ ลูกบิดใช้ deadband และลูปเดียวทำหลายงาน</td></tr>
<tr><td><b>1 ปุ่มเดียว อ่านได้ 3 แบบ</b></td><td>ชี้กราฟระดับ ขอบ รูปแบบ ถามห้องว่า "กดค้างครั้งเดียว ควรนับกี่ครั้ง"</td><td>เปิด <code>button-press</code> กด USER BTN 1 ค้างบน Emulator แล้วหา <code>is_pressed()</code> ในลูป</td><td>แยกได้ว่า "กดอยู่" ต่างจาก "เพิ่งกด" ก่อนเขียนโค้ดนับจำนวนครั้ง</td></tr>
<tr><td><b>2 ลูกบิด deadband + ยึดขอบ</b></td><td>ชี้เส้นค่าดิบกับเส้นขั้นบันไดในภาพ</td><td>เปิด <code>aiot-s05-03-pot-setpoint-deadband</code> หมุน POTEN ช้า ๆ อ่านบรรทัด "อ่าน __ ครั้ง / รายงาน __ ครั้ง"</td><td>ลูกบิดที่สั่นตลอดส่งข้อความน้อยลงหลายเท่า และปลายสเกลยังถึง 0 และ 100</td></tr>
<tr><td><b>3 ลูปเดียว หลายงาน</b></td><td>เปิด <code>aiot-s01-07-ticks-and-beat</code> ชี้เลข "ช้าสะสม" ท่าที่ 1 กับท่าที่ 2</td><td>เปิด <code>aiot-s10-05-send-every-5s-still-listen</code> กด USER BTN 1 ระหว่างรอส่ง เทียบเลขรอบลูปกับเลขที่ส่ง</td><td>ลูปที่ส่งข้อมูลทุก 5 วินาทียังนับการกดทุกครั้ง ไม่ต้องหยุดรอด้วย sleep</td></tr>
<tr><td><b>4 สอบเทียบ ก่อนเชื่อ</b></td><td>ชี้ภาพไมค์ ถามห้องว่า "ห้องเงียบของโต๊ะเรา เท่าโต๊ะข้าง ๆ ไหม"</td><td>เปิด <code>aiot-s08-02-mic-sound-level-meter</code> ส่งลง Eva ให้โต๊ะเงียบ 10 วินาที จดระดับที่เห็นบ่อยสุด</td><td>ตั้งเกณฑ์ "มีเสียง" จากค่าที่วัดเองที่โต๊ะ ไม่ใช้เลขของคนอื่น</td></tr>
<tr><td><b>5 ลอจิกตัดสินใจ แยกจากฮาร์ดแวร์</b></td><td>ชี้ฟังก์ชัน <code>level_of</code> ใน <code>aiot-s12-01-state-machine</code> ถามว่า "สลับ if ให้เช็ก WARN ก่อน จอจะขึ้น ALERT ได้ไหม"</td><td>เดาคำตอบเดียวกัน แล้วดูภาพ hysteresis ว่าเกณฑ์เปิดกับเกณฑ์ปิดต่างกันอย่างไร</td><td>เขียนและทดสอบลอจิกตัดสินได้โดยไม่ต้องมีบอร์ด และกันรีเลย์เปิดปิดรัวที่เกณฑ์เดียว</td></tr>
</tbody></table>
<p style="font-size:.8em;margin-top:.5em">รวมราว 24 นาที · วิดีโอ 3 เรื่อง ดูเป็นการบ้าน</p>
</div>

---

## ปุ่มเดียว อ่านได้ 3 แบบ: ระดับ → ขอบ → รูปแบบ

<div class="fig">
<svg viewBox="0 0 1000 315" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:380px" role="img" aria-label="ปุ่มหนึ่งปุ่มอ่านได้สามแบบ ระดับคือกดอยู่ไหม ขอบคือเพิ่งกด รูปแบบต้องดูเวลา">
<text x="20" y="62" font-size="19" font-weight="700" fill="#37474f">ปุ่ม</text>
<text x="20" y="132" font-size="19" font-weight="700" fill="#1565c0">ระดับ</text>
<text x="20" y="202" font-size="19" font-weight="700" fill="#6a1b9a">ขอบ</text>
<text x="20" y="272" font-size="19" font-weight="700" fill="#e65100">รูปแบบ</text>
<polyline points="170,80 269,80 269,44 298,44 298,80 417,80 417,44 614,44 614,80 762,80 762,44 782,44 782,80 812,80 812,44 832,44 832,80 960,80" fill="none" stroke="#37474f" stroke-width="4"/>
<text x="20" y="92" font-size="12" fill="#78909c">สูง = กดอยู่</text>
<rect x="269" y="112" width="30" height="30" rx="4" fill="#42a5f5"/>
<rect x="417" y="112" width="198" height="30" rx="4" fill="#42a5f5"/>
<rect x="762" y="112" width="20" height="30" rx="4" fill="#42a5f5"/>
<rect x="812" y="112" width="20" height="30" rx="4" fill="#42a5f5"/>
<text x="516" y="133" font-size="14" fill="#fff" text-anchor="middle">LED ติดตลอดที่กด</text>
<line x1="170" y1="202" x2="960" y2="202" stroke="#e1bee7" stroke-width="2"/>
<circle cx="269" cy="202" r="10" fill="#8e24aa"/><text x="269" y="184" font-size="15" font-weight="700" fill="#6a1b9a" text-anchor="middle">1</text>
<circle cx="417" cy="202" r="10" fill="#8e24aa"/><text x="417" y="184" font-size="15" font-weight="700" fill="#6a1b9a" text-anchor="middle">2</text>
<circle cx="762" cy="202" r="10" fill="#8e24aa"/><text x="762" y="184" font-size="15" font-weight="700" fill="#6a1b9a" text-anchor="middle">3</text>
<circle cx="812" cy="202" r="10" fill="#8e24aa"/><text x="812" y="184" font-size="15" font-weight="700" fill="#6a1b9a" text-anchor="middle">4</text>
<rect x="300" y="254" width="76" height="30" rx="15" fill="#fff3e0" stroke="#ef6c00" stroke-width="2"/><text x="338" y="275" font-size="15" font-weight="700" fill="#e65100" text-anchor="middle">คลิก</text>
<rect x="458" y="254" width="76" height="30" rx="15" fill="#fff3e0" stroke="#ef6c00" stroke-width="2"/><text x="496" y="275" font-size="15" font-weight="700" fill="#e65100" text-anchor="middle">ค้าง</text>
<rect x="794" y="254" width="76" height="30" rx="15" fill="#fff3e0" stroke="#ef6c00" stroke-width="2"/><text x="832" y="275" font-size="15" font-weight="700" fill="#e65100" text-anchor="middle">ดับเบิล</text>
<text x="269" y="306" font-size="13" fill="#78909c">ปล่อยแล้วรอ 0.4 วิ</text>
<text x="417" y="306" font-size="13" fill="#78909c">ค้างเกิน 0.8 วิ</text>
<text x="723" y="306" font-size="13" fill="#78909c">กดสองครั้งติดกัน</text>
<g><animateMotion dur="9s" repeatCount="indefinite" path="M0 0 H790" keyPoints="0;1;1" keyTimes="0;0.92;1" calcMode="linear"/><rect x="170" y="30" width="830" height="260" fill="#fff" opacity=".8"/><line x1="170" y1="30" x2="170" y2="290" stroke="#124e78" stroke-width="2" stroke-dasharray="5 5"/></g>
</svg>
</div>

**ระดับ** บอกว่าตอนนี้กดอยู่ไหม · **ขอบ** บอกว่าเพิ่งเปลี่ยนจากปล่อยเป็นกด · **รูปแบบ** ต้องดูเวลาประกอบด้วย · กดค้างหนึ่งครั้งต้องนับเป็นหนึ่ง

---

## ลองเล่น: ปุ่มที่อ่านแค่ระดับ

<div class="play">
<div>
<div class="shot tall"><img src="img/course/s02-button-press.webp" alt="BENTO IDE รัน button-press บน Emulator กรอบ 1 ปุ่ม Run on Emulator กรอบ 2 กด USER BTN 1 ค้างไว้แล้วไฟ RGB ติด กรอบ 3 บรรทัด 10 ถึง 11 ลูป for ที่เรียก is_pressed"></div>
<div class="credit">ภาพจาก BENTO IDE + BENTO Emulator (PSoC Edge Eval Kit) · <a href="https://ide.bentoedge.com/?example=button-press" target="_blank">button-press</a> ขณะกด USER BTN 1 ค้าง · เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<ol class="steps">
<li><span>เปิด <a href="https://ide.bentoedge.com/?example=button-press" target="_blank"><code>button-press</code></a> (<b>Examples</b> → <b>Search examples...</b> → การ์ด)<br>กด <b>Open in Python</b><br>กด <b>Run on Emulator</b><br>แผง Virtual Hardware Console ขึ้นใต้จอจำลองเอง (ไม่ขึ้น กด <b>HW</b>)</span></li>
<li><span>พอหัวแผงขึ้น <b>running</b> กด <b>USER BTN 1</b> ในแผงค้างไว้ทันที<br>ดูไฟ <b>RGB</b> แล้วปล่อย (โปรแกรมอ่านปุ่มแค่ราว 4 วินาที ไม่ทัน กด Run on Emulator ใหม่)</span></li>
<li><span>อ่านโค้ด 15 บรรทัดในตัวแก้โค้ด<br>หา <code>is_pressed()</code> ใน <code>for</code> (บรรทัด 10–11) ที่อ่านปุ่ม 20 รอบ รอบละ 0.2 วินาที</span></li>
<li><span>ถามตัวเอง: ถ้าจะนับว่ากดกี่ครั้ง ต้องจำค่าอะไรของรอบก่อน</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ไฟติดตลอดที่กดค้าง นี่คือ <b>ระดับ</b> ยังนับครั้งไม่ได้ กิจกรรม 1 จะนับด้วย <b>ขอบ</b></div>
</div>
</div>

---

## ลูกบิดคือเลขที่สั่นตลอด: deadband + ยึดขอบ

<div class="fig">
<svg viewBox="0 0 1000 305" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:380px" role="img" aria-label="ลูกบิดหมุนจาก 20 ไป 98 เปอร์เซ็นต์ ค่าดิบสั่นตลอด ค่าที่รายงานเป็นขั้นบันไดและยึดปลายสเกลที่ 100">
<g stroke="#b0bec5" stroke-width="2" stroke-dasharray="6 6"><path d="M390 270.0 H960"/><path d="M390 49.99999999999997 H960"/></g>
<g font-size="14" fill="#78909c"><text x="382" y="275.0" text-anchor="end">0 %</text><text x="382" y="54.99999999999997" text-anchor="end">100 %</text></g>
<polyline points="390.0,227.7 393.0,229.4 396.0,224.5 399.0,230.1 402.1,225.7 405.1,227.3 408.1,230.3 411.1,225.9 414.1,230.5 417.1,226.6 420.2,230.2 423.2,230.0 426.2,226.7 429.2,222.8 432.2,229.6 435.2,228.7 438.3,224.8 441.3,221.7 444.3,225.3 447.3,227.0 450.3,221.4 453.3,230.4 456.3,222.5 459.4,228.0 462.4,229.4 465.4,229.7 468.4,227.9 471.4,222.9 474.4,229.1 477.5,225.2 480.5,224.7 483.5,227.2 486.5,225.5 489.5,230.2 492.5,230.3 495.6,228.8 498.6,224.3 501.6,226.7 504.6,227.8 507.6,225.2 510.6,226.5 513.7,227.9 516.7,223.2 519.7,224.1 522.7,228.5 525.7,225.3 528.7,225.8 531.7,222.4 534.8,223.8 537.8,228.1 540.8,221.4 543.8,229.7 546.8,226.8 549.8,223.5 552.9,229.4 555.9,226.1 558.9,230.5 561.9,223.5 564.9,219.5 567.9,218.3 571.0,212.4 574.0,214.8 577.0,208.1 580.0,206.0 583.0,203.1 586.0,201.3 589.0,194.6 592.1,190.5 595.1,192.1 598.1,187.2 601.1,190.0 604.1,180.8 607.1,178.3 610.2,171.9 613.2,170.5 616.2,172.7 619.2,168.7 622.2,162.9 625.2,166.2 628.3,158.9 631.3,158.7 634.3,156.2 637.3,153.7 640.3,143.8 643.3,147.0 646.3,142.8 649.4,138.4 652.4,130.7 655.4,135.3 658.4,128.7 661.4,124.7 664.4,118.5 667.5,116.1 670.5,112.6 673.5,115.3 676.5,110.9 679.5,108.4 682.5,100.3 685.6,96.6 688.6,101.4 691.6,98.1 694.6,94.5 697.6,91.5 700.6,86.0 703.7,82.0 706.7,82.1 709.7,81.6 712.7,74.6 715.7,72.0 718.7,67.1 721.7,60.3 724.8,59.8 727.8,58.5 730.8,54.5 733.8,52.7 736.8,58.7 739.8,50.5 742.9,51.7 745.9,50.8 748.9,51.5 751.9,55.4 754.9,55.4 757.9,58.2 761.0,53.1 764.0,58.6 767.0,58.6 770.0,57.2 773.0,57.7 776.0,55.9 779.0,58.7 782.1,59.2 785.1,57.8 788.1,58.3 791.1,55.7 794.1,59.0 797.1,50.8 800.2,53.3 803.2,57.8 806.2,56.8 809.2,55.9 812.2,55.7 815.2,58.1 818.3,51.0 821.3,50.0 824.3,54.7 827.3,54.6 830.3,58.4 833.3,58.3 836.3,55.9 839.4,56.7 842.4,51.2 845.4,57.7 848.4,59.0 851.4,50.0 854.4,54.1 857.5,57.8 860.5,54.0 863.5,59.0 866.5,54.1 869.5,50.0 872.5,50.9 875.6,52.5 878.6,56.7 881.6,55.7 884.6,57.6 887.6,51.8 890.6,54.1 893.7,51.7 896.7,56.0 899.7,57.1 902.7,51.4 905.7,50.0 908.7,51.0 911.7,51.4 914.8,51.3 917.8,52.1 920.8,57.0 923.8,54.2 926.8,55.8 929.8,59.0 932.9,59.0 935.9,56.5 938.9,56.7 941.9,52.5 944.9,50.0 947.9,54.9 951.0,50.2 954.0,50.0 957.0,50.0 960.0,55.7" fill="none" stroke="#90caf9" stroke-width="2.5"/>
<polyline points="390.0,226.0 393.0,226.0 396.0,226.0 399.0,226.0 402.1,226.0 405.1,226.0 408.1,226.0 411.1,226.0 414.1,226.0 417.1,226.0 420.2,226.0 423.2,226.0 426.2,226.0 429.2,226.0 432.2,226.0 435.2,226.0 438.3,226.0 441.3,226.0 444.3,226.0 447.3,226.0 450.3,226.0 453.3,226.0 456.3,226.0 459.4,226.0 462.4,226.0 465.4,226.0 468.4,226.0 471.4,226.0 474.4,226.0 477.5,226.0 480.5,226.0 483.5,226.0 486.5,226.0 489.5,226.0 492.5,226.0 495.6,226.0 498.6,226.0 501.6,226.0 504.6,226.0 507.6,226.0 510.6,226.0 513.7,226.0 516.7,226.0 519.7,226.0 522.7,226.0 525.7,226.0 528.7,226.0 531.7,226.0 534.8,226.0 537.8,226.0 540.8,226.0 543.8,226.0 546.8,226.0 549.8,226.0 552.9,226.0 555.9,226.0 558.9,226.0 561.9,226.0 564.9,226.0 567.9,226.0 571.0,226.0 571.0,212.8 574.0,212.8 577.0,212.8 580.0,212.8 583.0,212.8 586.0,212.8 586.0,201.8 589.0,201.8 592.1,201.8 592.1,190.8 595.1,190.8 598.1,190.8 601.1,190.8 604.1,190.8 607.1,190.8 607.1,177.6 610.2,177.6 613.2,177.6 616.2,177.6 619.2,177.6 622.2,177.6 622.2,162.2 625.2,162.2 628.3,162.2 631.3,162.2 634.3,162.2 637.3,162.2 640.3,162.2 640.3,144.6 643.3,144.6 646.3,144.6 649.4,144.6 652.4,144.6 652.4,131.4 655.4,131.4 658.4,131.4 661.4,131.4 664.4,131.4 664.4,118.2 667.5,118.2 670.5,118.2 673.5,118.2 676.5,118.2 679.5,118.2 682.5,118.2 682.5,100.6 685.6,100.6 688.6,100.6 691.6,100.6 694.6,100.6 697.6,100.6 700.6,100.6 700.6,85.2 703.7,85.2 706.7,85.2 709.7,85.2 712.7,85.2 715.7,85.2 715.7,72.0 718.7,72.0 721.7,72.0 721.7,61.0 724.8,61.0 727.8,61.0 730.8,61.0 733.8,61.0 736.8,61.0 739.8,61.0 742.9,61.0 745.9,61.0 748.9,61.0 751.9,61.0 754.9,61.0 757.9,61.0 761.0,61.0 764.0,61.0 767.0,61.0 770.0,61.0 773.0,61.0 776.0,61.0 779.0,61.0 782.1,61.0 785.1,61.0 788.1,61.0 791.1,61.0 794.1,61.0 797.1,61.0 800.2,61.0 803.2,61.0 806.2,61.0 809.2,61.0 812.2,61.0 815.2,61.0 818.3,61.0 821.3,61.0 824.3,61.0 827.3,61.0 830.3,61.0 833.3,61.0 836.3,61.0 839.4,61.0 842.4,61.0 845.4,61.0 848.4,61.0 851.4,61.0 854.4,61.0 857.5,61.0 860.5,61.0 863.5,61.0 866.5,61.0 869.5,61.0 872.5,61.0 875.6,61.0 878.6,61.0 881.6,61.0 884.6,61.0 887.6,61.0 890.6,61.0 893.7,61.0 896.7,61.0 899.7,61.0 902.7,61.0 905.7,61.0 908.7,61.0 911.7,61.0 914.8,61.0 917.8,61.0 920.8,61.0 923.8,61.0 926.8,61.0 929.8,61.0 932.9,61.0 935.9,61.0 938.9,61.0 941.9,61.0 944.9,61.0 947.9,61.0 951.0,61.0 954.0,61.0 957.0,61.0 960.0,61.0" fill="none" stroke="#1565c0" stroke-width="4"/>
<text x="400" y="208" font-size="15" fill="#1565c0">ไม่แตะ แต่ค่าดิบยังสั่น · ค่าที่รายงานนิ่ง</text>
<text x="960" y="26" font-size="15" fill="#c62828" text-anchor="end">หมุนสุดได้แค่ 98 → ยึดเป็น 100</text>
<g font-size="15"><rect x="400" y="290" width="22" height="4" fill="#90caf9"/><text x="430" y="297" fill="#37474f">ค่าดิบ</text><rect x="520" y="289" width="22" height="6" fill="#1565c0"/><text x="550" y="297" fill="#37474f">ค่าที่รายงาน (ขั้นบันได)</text></g>
<circle cx="170" cy="160" r="104" fill="#eceff1"/>
<path d="M 96.5 233.5 A 104 104 0 1 1 243.5 233.5" fill="none" stroke="#b0bec5" stroke-width="6"/>
<g><animateTransform attributeName="transform" type="rotate" dur="9s" repeatCount="indefinite" values="-81.0 170 160;-81.0 170 160;129.60000000000002 170 160;129.60000000000002 170 160" keyTimes="0;0.276;0.552;1"/><circle cx="170" cy="160" r="78" fill="#37474f"/><rect x="164" y="88" width="12" height="44" rx="6" fill="#ffd54f"/></g>
<text x="170" y="296" font-size="18" font-weight="700" fill="#37474f" text-anchor="middle">ลูกบิด POTEN</text>
<g><animateMotion dur="9s" repeatCount="indefinite" path="M0 0 H570" keyPoints="0;1;1" keyTimes="0;0.92;1" calcMode="linear"/><rect x="390" y="30" width="610" height="250" fill="#fff" opacity=".8"/><line x1="390" y1="30" x2="390" y2="280" stroke="#124e78" stroke-width="2" stroke-dasharray="5 5"/></g>
</svg>
</div>

ขยับไม่เกิน deadband ถือว่าไม่ได้ขยับ ค่าที่รายงานจึงเป็นขั้นบันได ส่งข้อความน้อยลงหลายเท่า · ปลายสเกลจริงมักถึงไม่สุด ต้องยึดที่ 0 และ 100

<div class="credit">ตัวเลขในภาพเป็นตัวอย่าง</div>

---

## ลองเล่น: หมุน POTEN แล้วนับข้อความที่ประหยัดได้

<div class="play">
<div>
<div class="shot tall"><img src="img/ex/aiot-s05-03-pot-setpoint-deadband.webp" alt="จอลูกบิดตั้งอุณหภูมิ เส้นค่าดิบกับเส้นขั้นบันได และบรรทัดอ่านกี่ครั้ง รายงานกี่ครั้ง"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=aiot-s05-03-pot-setpoint-deadband" target="_blank">aiot-s05-03-pot-setpoint-deadband</a></div>
</div>
<div>
<ol class="steps">
<li><span>เปิด <a href="https://ide.bentoedge.com/?example=aiot-s05-03-pot-setpoint-deadband" target="_blank"><code>aiot-s05-03-pot-setpoint-deadband</code></a> ด้วย <b>Open in Python</b><br>กด <b>Run on Emulator</b></span></li>
<li><span>ในแผง <b>HW</b> หมุน <b>POTEN</b> ช้า ๆ<br>ปล่อยมือ</span></li>
<li><span>ดูเส้นต่อเนื่อง (ค่าดิบ) กับเส้นขั้นบันได (ค่าที่รายงาน)</span></li>
<li><span>อ่านบรรทัดล่าง "อ่าน __ ครั้ง / รายงาน __ ครั้ง"</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> อ่านเป็นร้อยครั้ง รายงานจริงไม่กี่ครั้ง กิจกรรม 2 จะลองตั้ง <code>DEAD_PCT = 0</code> บนบอร์ดจริงแล้วเทียบ</div>
</div>
</div>

---

## ลูปเดียว หลายงาน: เช็กเวลา ไม่ sleep รอ

<div class="fig">
<svg viewBox="0 0 1000 365" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:400px" role="img" aria-label="ลูปเดียวมีหลาย timer อ่านทุก 50 มิลลิวินาทีจึงจับการกดได้ทุกครั้ง ตัดสิน วาดจอ และรายงานห่างกว่า">
<text x="20" y="56" font-size="17" font-weight="700" fill="#e65100">ปุ่ม (เหตุการณ์)</text>
<text x="20" y="116" font-size="17" font-weight="700" fill="#1565c0">อ่าน ทุก 50 ms</text>
<text x="20" y="176" font-size="17" font-weight="700" fill="#6a1b9a">ตัดสิน ทุก 200 ms</text>
<text x="20" y="236" font-size="17" font-weight="700" fill="#2e7d32">วาดจอ ทุก 500 ms</text>
<text x="20" y="296" font-size="17" font-weight="700" fill="#455a64">รายงาน ทุก 3 วิ</text>
<rect x="332.2" y="36" width="34.1" height="28" rx="6" fill="#ffb74d"/>
<rect x="558.5" y="36" width="24.3" height="28" rx="6" fill="#ffb74d"/>
<rect x="767.8" y="36" width="41.4" height="28" rx="6" fill="#ffb74d"/>
<line x1="230.0" y1="94" x2="230.0" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="242.2" y1="94" x2="242.2" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="254.3" y1="94" x2="254.3" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="266.5" y1="94" x2="266.5" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="278.7" y1="94" x2="278.7" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="290.8" y1="94" x2="290.8" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="303.0" y1="94" x2="303.0" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="315.2" y1="94" x2="315.2" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="327.3" y1="94" x2="327.3" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="339.5" y1="94" x2="339.5" y2="126" stroke="#e65100" stroke-width="4"/>
<line x1="351.7" y1="94" x2="351.7" y2="126" stroke="#e65100" stroke-width="4"/>
<line x1="363.8" y1="94" x2="363.8" y2="126" stroke="#e65100" stroke-width="4"/>
<line x1="376.0" y1="94" x2="376.0" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="388.2" y1="94" x2="388.2" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="400.3" y1="94" x2="400.3" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="412.5" y1="94" x2="412.5" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="424.7" y1="94" x2="424.7" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="436.8" y1="94" x2="436.8" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="449.0" y1="94" x2="449.0" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="461.2" y1="94" x2="461.2" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="473.3" y1="94" x2="473.3" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="485.5" y1="94" x2="485.5" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="497.7" y1="94" x2="497.7" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="509.8" y1="94" x2="509.8" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="522.0" y1="94" x2="522.0" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="534.2" y1="94" x2="534.2" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="546.3" y1="94" x2="546.3" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="558.5" y1="94" x2="558.5" y2="126" stroke="#e65100" stroke-width="4"/>
<line x1="570.7" y1="94" x2="570.7" y2="126" stroke="#e65100" stroke-width="4"/>
<line x1="582.8" y1="94" x2="582.8" y2="126" stroke="#e65100" stroke-width="4"/>
<line x1="595.0" y1="94" x2="595.0" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="607.2" y1="94" x2="607.2" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="619.3" y1="94" x2="619.3" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="631.5" y1="94" x2="631.5" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="643.7" y1="94" x2="643.7" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="655.8" y1="94" x2="655.8" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="668.0" y1="94" x2="668.0" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="680.2" y1="94" x2="680.2" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="692.3" y1="94" x2="692.3" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="704.5" y1="94" x2="704.5" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="716.7" y1="94" x2="716.7" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="728.8" y1="94" x2="728.8" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="741.0" y1="94" x2="741.0" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="753.2" y1="94" x2="753.2" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="765.3" y1="94" x2="765.3" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="777.5" y1="94" x2="777.5" y2="126" stroke="#e65100" stroke-width="4"/>
<line x1="789.7" y1="94" x2="789.7" y2="126" stroke="#e65100" stroke-width="4"/>
<line x1="801.8" y1="94" x2="801.8" y2="126" stroke="#e65100" stroke-width="4"/>
<line x1="814.0" y1="94" x2="814.0" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="826.2" y1="94" x2="826.2" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="838.3" y1="94" x2="838.3" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="850.5" y1="94" x2="850.5" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="862.7" y1="94" x2="862.7" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="874.8" y1="94" x2="874.8" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="887.0" y1="94" x2="887.0" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="899.2" y1="94" x2="899.2" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="911.3" y1="94" x2="911.3" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="923.5" y1="94" x2="923.5" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="935.7" y1="94" x2="935.7" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="947.8" y1="94" x2="947.8" y2="126" stroke="#64b5f6" stroke-width="2"/>
<line x1="960.0" y1="94" x2="960.0" y2="126" stroke="#64b5f6" stroke-width="2"/>
<rect x="225.0" y="157" width="10" height="26" rx="3" fill="#ab47bc"/>
<rect x="273.7" y="157" width="10" height="26" rx="3" fill="#ab47bc"/>
<rect x="322.3" y="157" width="10" height="26" rx="3" fill="#ab47bc"/>
<rect x="371.0" y="157" width="10" height="26" rx="3" fill="#ab47bc"/>
<rect x="419.7" y="157" width="10" height="26" rx="3" fill="#ab47bc"/>
<rect x="468.3" y="157" width="10" height="26" rx="3" fill="#ab47bc"/>
<rect x="517.0" y="157" width="10" height="26" rx="3" fill="#ab47bc"/>
<rect x="565.7" y="157" width="10" height="26" rx="3" fill="#ab47bc"/>
<rect x="614.3" y="157" width="10" height="26" rx="3" fill="#ab47bc"/>
<rect x="663.0" y="157" width="10" height="26" rx="3" fill="#ab47bc"/>
<rect x="711.7" y="157" width="10" height="26" rx="3" fill="#ab47bc"/>
<rect x="760.3" y="157" width="10" height="26" rx="3" fill="#ab47bc"/>
<rect x="809.0" y="157" width="10" height="26" rx="3" fill="#ab47bc"/>
<rect x="857.7" y="157" width="10" height="26" rx="3" fill="#ab47bc"/>
<rect x="906.3" y="157" width="10" height="26" rx="3" fill="#ab47bc"/>
<rect x="955.0" y="157" width="10" height="26" rx="3" fill="#ab47bc"/>
<rect x="221.0" y="216" width="18" height="28" rx="4" fill="#66bb6a"/>
<rect x="342.7" y="216" width="18" height="28" rx="4" fill="#66bb6a"/>
<rect x="464.3" y="216" width="18" height="28" rx="4" fill="#66bb6a"/>
<rect x="586.0" y="216" width="18" height="28" rx="4" fill="#66bb6a"/>
<rect x="707.7" y="216" width="18" height="28" rx="4" fill="#66bb6a"/>
<rect x="829.3" y="216" width="18" height="28" rx="4" fill="#66bb6a"/>
<rect x="951.0" y="216" width="18" height="28" rx="4" fill="#66bb6a"/>
<rect x="216.0" y="274" width="28" height="30" rx="5" fill="#78909c"/>
<rect x="946.0" y="274" width="28" height="30" rx="5" fill="#78909c"/>
<line x1="230" y1="322" x2="960" y2="322" stroke="#90a4ae" stroke-width="2"/>
<text x="230" y="342" font-size="14" fill="#546e7a" text-anchor="middle">0</text>
<text x="352" y="342" font-size="14" fill="#546e7a" text-anchor="middle">500</text>
<text x="473" y="342" font-size="14" fill="#546e7a" text-anchor="middle">1000</text>
<text x="595" y="342" font-size="14" fill="#546e7a" text-anchor="middle">1500</text>
<text x="717" y="342" font-size="14" fill="#546e7a" text-anchor="middle">2000</text>
<text x="838" y="342" font-size="14" fill="#546e7a" text-anchor="middle">2500</text>
<text x="960" y="342" font-size="14" fill="#546e7a" text-anchor="middle">3000</text>
<text x="960" y="362" font-size="14" fill="#546e7a" text-anchor="end">ms</text>
<g><animateMotion dur="10s" repeatCount="indefinite" path="M0 0 H740" keyPoints="0;1;1" keyTimes="0;0.92;1" calcMode="linear"/><rect x="230" y="28" width="780" height="284" fill="#fff" opacity=".8"/><line x1="230" y1="28" x2="230" y2="312" stroke="#124e78" stroke-width="2" stroke-dasharray="5 5"/></g>
</svg>
</div>

แต่ละงานมีนัดของตัวเอง ทุกรอบถาม `ticks_diff(now, t_last) >= ทุกกี่ ms` ถึงนัดค่อยทำ แล้วจดเวลาใหม่ ปุ่มถูกอ่านทุก 50 ms จึงไม่พลาด

<div class="credit">จังหวะจริงจาก <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s03-eva-sense/examples/s03_field_watch.py" target="_blank">s03_field_watch.py</a></div>

---

## ลองเล่น: sleep เท่าเดิมทุกรอบ แต่ลูปไม่ตรงเวลา

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-s01-07-ticks-and-beat.webp" alt="จอรอบเวลาของลูป รอบที่ 40 คาบรอบ 201 ms ช้าสะสม" style="max-height:215px"></div>
<div class="shot"><img src="img/ex/aiot-s10-05-send-every-5s-still-listen.webp" alt="จอรอบลูปทุก 100 ms ส่งทุก 5 วินาที และตัวนับการกด SW1" style="max-height:215px"></div>
<div class="credit">ภาพจาก BENTO Emulator · สองไฟล์ที่โค้ชสาธิต</div>
</div>
<div>
<ol class="steps">
<li><span>เปิด <a href="https://ide.bentoedge.com/?example=aiot-s01-07-ticks-and-beat" target="_blank"><code>aiot-s01-07-ticks-and-beat</code></a> ด้วย <b>Open in Python</b><br>กด <b>Run on Emulator</b><br>ดูเลข "ช้าสะสม" ในท่าที่ 1 แล้วท่าที่ 2</span></li>
<li><span>ท่าที่ 1 หลับ 200 ms ทุกรอบ ท่าที่ 2 หักเวลางานออกก่อนหลับ</span></li>
<li><span>เปิด <a href="https://ide.bentoedge.com/?example=aiot-s10-05-send-every-5s-still-listen" target="_blank"><code>aiot-s10-05-send-every-5s-still-listen</code></a> ด้วย <b>Open in Python</b><br>กด <b>Run on Emulator</b><br>กด <b>USER BTN 1</b> ในแผง HW ระหว่างรอส่ง</span></li>
<li><span>เทียบเลขรอบลูปกับเลขที่ส่งแล้ว</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ท่าที่ 1 ช้าสะสมโตทุกรอบ ท่าที่ 2 หยุดโต · ส่งทุก 5 วินาที แต่การกดยังถูกนับทันที</div>
</div>
</div>

<div class="warn">ห้ามลบเวลาด้วย <code>t2 - t1</code> ตัวนับ ticks นับขึ้นแล้ววนกลับ ใช้ <code>time.ticks_diff(t2, t1)</code> เสมอ</div>

---

## สอบเทียบก่อนเชื่อ: เกณฑ์มาจากห้องเงียบของโต๊ะเรา

<div class="fig">
<svg viewBox="0 0 1000 310" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:340px" role="img" aria-label="เกณฑ์เดียวทั้งห้องทำให้โต๊ะที่ห้องเงียบดังกว่าถูกนับว่ามีเสียง เกณฑ์จากค่าห้องเงียบของแต่ละโต๊ะตัดสินถูก">
<text x="20" y="34" font-size="17" font-weight="700" fill="#37474f">ระดับไมค์ตอนห้องเงียบ (ตัวอย่าง)</text>
<line x1="80" y1="250" x2="960" y2="250" stroke="#90a4ae" stroke-width="2"/>
<rect x="170" y="200" width="100" height="50" rx="6" fill="#90caf9"/>
<text x="220" y="224" font-size="18" font-weight="700" fill="#0d47a1" text-anchor="middle">14</text>
<text x="220" y="276" font-size="16" fill="#37474f" text-anchor="middle">โต๊ะ 03</text>
<g opacity="1"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="1;1;0;0;1" keyTimes="0;0.45;0.5;0.95;1"/><text x="220" y="300" font-size="15" font-weight="700" fill="#2e7d32" text-anchor="middle">เงียบ</text></g>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.45;0.5;0.95;1"/><line x1="140" y1="178" x2="300" y2="178" stroke="#2e7d32" stroke-width="4"/><text x="304" y="183" font-size="14" fill="#2e7d32">20</text><text x="220" y="300" font-size="15" font-weight="700" fill="#2e7d32" text-anchor="middle">เงียบ</text></g>
<rect x="450" y="138" width="100" height="112" rx="6" fill="#90caf9"/>
<text x="500" y="162" font-size="18" font-weight="700" fill="#0d47a1" text-anchor="middle">31</text>
<text x="500" y="276" font-size="16" fill="#37474f" text-anchor="middle">โต๊ะ 07</text>
<g opacity="1"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="1;1;0;0;1" keyTimes="0;0.45;0.5;0.95;1"/><text x="500" y="300" font-size="15" font-weight="700" fill="#c62828" text-anchor="middle">มีเสียง?</text></g>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.45;0.5;0.95;1"/><line x1="420" y1="117" x2="580" y2="117" stroke="#2e7d32" stroke-width="4"/><text x="584" y="122" font-size="14" fill="#2e7d32">37</text><text x="500" y="300" font-size="15" font-weight="700" fill="#2e7d32" text-anchor="middle">เงียบ</text></g>
<rect x="730" y="171" width="100" height="79" rx="6" fill="#90caf9"/>
<text x="780" y="195" font-size="18" font-weight="700" fill="#0d47a1" text-anchor="middle">22</text>
<text x="780" y="276" font-size="16" fill="#37474f" text-anchor="middle">โต๊ะ 11</text>
<g opacity="1"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="1;1;0;0;1" keyTimes="0;0.45;0.5;0.95;1"/><text x="780" y="300" font-size="15" font-weight="700" fill="#2e7d32" text-anchor="middle">เงียบ</text></g>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.45;0.5;0.95;1"/><line x1="700" y1="149" x2="860" y2="149" stroke="#2e7d32" stroke-width="4"/><text x="864" y="154" font-size="14" fill="#2e7d32">28</text><text x="780" y="300" font-size="15" font-weight="700" fill="#2e7d32" text-anchor="middle">เงียบ</text></g>
<g opacity="1"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="1;1;0;0;1" keyTimes="0;0.45;0.5;0.95;1"/><line x1="80" y1="160" x2="960" y2="160" stroke="#c62828" stroke-width="3" stroke-dasharray="8 6"/><text x="955" y="152" font-size="15" font-weight="700" fill="#c62828" text-anchor="end">QUIET = 25 เท่ากันทั้งห้อง</text></g>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.45;0.5;0.95;1"/><text x="955" y="34" font-size="15" font-weight="700" fill="#2e7d32" text-anchor="end">QUIET = ห้องเงียบของโต๊ะเรา + เผื่อนิดหน่อย</text></g>
</svg>
</div>

ไมค์ทุกบอร์ดได้ยินเสียงโต๊ะข้าง ๆ ด้วย ค่าห้องเงียบของแต่ละโต๊ะจึงไม่เท่ากัน ตั้งเกณฑ์จากค่าที่วัดเองก่อน แล้วค่อยเชื่อป้าย "มีเสียง"

<div class="credit">ตัวเลขเป็นตัวอย่าง</div>

---

## ลองเล่น: จดค่าห้องเงียบของโต๊ะตัวเอง (ทำก่อนกิจกรรม 3 และงานรวม)

<div class="play">
<div>
<div class="shot tall"><img src="img/ex/aiot-s08-02-mic-sound-level-meter.webp" alt="จอเครื่องวัดระดับเสียง กราฟระดับ ค่าตอนนี้ และค่าสูงสุด"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=aiot-s08-02-mic-sound-level-meter" target="_blank">aiot-s08-02-mic-sound-level-meter</a></div>
</div>
<div>
<ol class="steps">
<li><span>เปิด <a href="https://ide.bentoedge.com/?example=aiot-s08-02-mic-sound-level-meter" target="_blank"><code>aiot-s08-02-mic-sound-level-meter</code></a> ในแท็บที่ขึ้น <b>Connected</b> (<b>Examples</b> → <b>Open in Python</b>)<br>กด <b>Program to Device</b> (ถามว่าแทนที่ กด <b>Replace</b>) ค่าห้องเงียบต้องวัดจากโต๊ะจริง</span></li>
<li><span>ให้ทั้งโต๊ะเงียบ 10 วินาที<br>จดระดับที่เห็นบ่อยที่สุดบนจอ Eva</span></li>
<li><span>ทำซ้ำอีก 2 ครั้ง<br>เอาค่าที่สูงสุดของสามครั้ง</span></li>
<li><span>เขียนลงใบงาน: <code>QUIET</code> ของโต๊ะเรา = ค่านั้น + เผื่อเล็กน้อย</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ค่าห้องเงียบของแต่ละโต๊ะไม่เท่ากัน ป้าย "ห้องเงียบ / มีเสียง" จะถูกก็ต่อเมื่อเกณฑ์มาจากโต๊ะของเราเอง</div>
</div>
</div>

---

## แยกลอจิกตัดสินใจออกจากฮาร์ดแวร์: เครื่องสถานะ 3 สถานะ

<div class="cols">
<div class="c55">
<div class="shot"><img src="img/ex/aiot-s12-01-state-machine.webp" alt="จอสามสถานะกับเส้นแบ่ง ค่าที่วัด สถานะที่ตัดสิน และจำนวนครั้งที่เปลี่ยน"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=aiot-s12-01-state-machine" target="_blank">aiot-s12-01-state-machine</a></div>
</div>
<div>

```python
WARN_LIMIT = 8.0
ALERT_LIMIT = 15.0

def level_of(value):
    # ไล่จากเข้มที่สุดลงมา
    if value > ALERT_LIMIT:
        return "ALERT"
    if value > WARN_LIMIT:
        return "WARN"
    return "OK"
```

<div class="think"><b>เดาก่อนรัน</b> สลับ <code>if</code> ให้เช็ก WARN ก่อน ALERT จอจะขึ้น ALERT ได้ไหม (กิจกรรม 4)</div>

</div>
</div>

ฟังก์ชันรับค่าเข้า คืนสถานะออก ไม่แตะฮาร์ดแวร์ จึงทดสอบได้โดยไม่มีบอร์ด และเปลี่ยนเซนเซอร์ได้โดยไม่แก้ลอจิกตัดสินใจ

---

## Hysteresis ใช้สองเกณฑ์ ดีกว่าเกณฑ์เดียว

<div class="fig">
<svg viewBox="0 0 1000 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:380px" role="img" aria-label="ค่าที่แกว่งรอบเกณฑ์เดียวทำให้สลับ 31 ครั้ง ส่วนสองเกณฑ์สลับ 1 ครั้ง">
<line x1="230" y1="82" x2="960" y2="82" stroke="#c62828" stroke-width="2" stroke-dasharray="6 5"/>
<rect x="230" y="60" width="730" height="45" fill="#2e7d32" opacity=".08"/>
<g font-size="14"><text x="222" y="88" text-anchor="end" fill="#c62828">27.0</text><text x="222" y="64" text-anchor="end" fill="#2e7d32">27.5</text><text x="222" y="115" text-anchor="end" fill="#2e7d32">26.5</text></g>
<text x="20" y="90" font-size="17" font-weight="700" fill="#37474f">ค่าที่วัด</text>
<polyline points="230.0,134.6 236.7,124.7 243.4,127.7 250.1,119.7 256.8,117.5 263.5,131.0 270.2,130.7 276.9,106.8 283.6,120.8 290.3,119.8 297.0,97.6 303.7,110.1 310.4,98.6 317.1,106.7 323.8,100.6 330.5,112.2 337.2,97.4 343.9,89.5 350.6,97.1 357.2,89.6 363.9,89.8 370.6,104.6 377.3,84.2 384.0,87.1 390.7,93.2 397.4,98.9 404.1,74.7 410.8,83.6 417.5,69.9 424.2,65.6 430.9,70.5 437.6,65.9 444.3,81.4 451.0,72.1 457.7,83.5 464.4,72.1 471.1,75.4 477.8,98.0 484.5,98.1 491.2,96.7 497.9,76.7 504.6,90.7 511.3,84.8 518.0,92.4 524.7,85.3 531.4,86.8 538.1,85.9 544.8,77.8 551.5,76.2 558.2,66.2 564.9,71.3 571.6,64.2 578.3,66.2 585.0,63.2 591.7,72.8 598.3,88.0 605.0,70.8 611.7,69.8 618.4,73.3 625.1,84.0 631.8,81.6 638.5,96.3 645.2,80.1 651.9,87.3 658.6,94.7 665.3,99.8 672.0,77.2 678.7,72.0 685.4,94.5 692.1,73.4 698.8,82.2 705.5,87.6 712.2,82.5 718.9,68.9 725.6,65.7 732.3,88.2 739.0,73.5 745.7,90.0 752.4,73.2 759.1,85.4 765.8,72.4 772.5,71.5 779.2,81.9 785.9,66.6 792.6,83.2 799.3,87.5 806.0,71.4 812.7,84.7 819.4,78.3 826.1,70.6 832.8,63.2 839.4,73.5 846.1,74.5 852.8,50.3 859.5,63.3 866.2,43.9 872.9,43.6 879.6,55.6 886.3,51.4 893.0,47.8 899.7,42.4 906.4,41.8 913.1,40.8 919.8,37.1 926.5,26.5 933.2,36.2 939.9,36.3 946.6,26.5 953.3,37.6 960.0,33.9" fill="none" stroke="#1e88e5" stroke-width="3"/>
<text x="20" y="232" font-size="16" font-weight="700" fill="#c62828">เกณฑ์เดียว 27.0</text>
<rect x="230" y="214" width="730" height="26" fill="#ffebee"/>
<rect x="404.1" y="214" width="3.0" height="26" fill="#e53935"/>
<rect x="417.5" y="214" width="36.5" height="26" fill="#e53935"/>
<rect x="464.4" y="214" width="9.7" height="26" fill="#e53935"/>
<rect x="497.9" y="214" width="3.0" height="26" fill="#e53935"/>
<rect x="544.8" y="214" width="49.9" height="26" fill="#e53935"/>
<rect x="605.0" y="214" width="16.4" height="26" fill="#e53935"/>
<rect x="631.8" y="214" width="3.0" height="26" fill="#e53935"/>
<rect x="645.2" y="214" width="3.0" height="26" fill="#e53935"/>
<rect x="672.0" y="214" width="9.7" height="26" fill="#e53935"/>
<rect x="692.1" y="214" width="9.7" height="26" fill="#e53935"/>
<rect x="718.9" y="214" width="9.7" height="26" fill="#e53935"/>
<rect x="739.0" y="214" width="3.0" height="26" fill="#e53935"/>
<rect x="752.4" y="214" width="3.0" height="26" fill="#e53935"/>
<rect x="765.8" y="214" width="23.1" height="26" fill="#e53935"/>
<rect x="806.0" y="214" width="3.0" height="26" fill="#e53935"/>
<rect x="819.4" y="214" width="143.6" height="26" fill="#e53935"/>
<text x="20" y="290" font-size="16" font-weight="700" fill="#2e7d32">เปิด &gt; 27.5 · ปิด &lt; 26.5</text>
<rect x="230" y="272" width="730" height="26" fill="#e8f5e9"/>
<rect x="852.8" y="272" width="110.2" height="26" fill="#43a047"/>
<g><animateMotion dur="9s" repeatCount="indefinite" path="M0 0 H740" keyPoints="0;1;1" keyTimes="0;0.92;1" calcMode="linear"/><rect x="230" y="20" width="780" height="285" fill="#fff" opacity=".8"/><line x1="230" y1="20" x2="230" y2="305" stroke="#124e78" stroke-width="2" stroke-dasharray="5 5"/></g>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.97;0.975;1"/><text x="960" y="208" font-size="16" font-weight="700" fill="#c62828" text-anchor="end">สลับ 31 ครั้ง</text><text x="960" y="320" font-size="16" font-weight="700" fill="#2e7d32" text-anchor="end">สลับ 1 ครั้ง</text></g>
</svg>
</div>

ค่าที่แกว่งรอบเกณฑ์เดียวสั่งเปิดปิดถี่จนรีเลย์จริงพังได้ โดยโปรแกรมไม่ขึ้น error เลย · ข้ามขึ้นเกิน 27.5 จึงเปิด ต้องตกต่ำกว่า 26.5 จึงปิด

<div class="credit">ค่าเกณฑ์จาก <a href="https://ide.bentoedge.com/?example=aiot-s12-06-sense-decide-act-report" target="_blank">aiot-s12-06-sense-decide-act-report</a> (ไฟล์นี้ใช้อุณหภูมิจำลอง เพราะ Eva ไม่มีเซนเซอร์อุณหภูมิ) · เส้นค่าที่วัดเป็นตัวอย่าง</div>

---

## สะพานไป FreeRTOS: บอร์ดนี้มีหลายงานเดินพร้อมกันอยู่แล้ว

<div class="fig">
<svg viewBox="0 0 1000 250" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:290px" role="img" aria-label="สี่งานในเฟิร์มแวร์ BENTO ทำงานสลับกันบน FreeRTOS แต่ละงานมีรอบเวลาของตัวเอง">
<rect x="10" y="10" width="980" height="230" rx="18" fill="#f4f8fc" stroke="#124e78" stroke-width="3"/>
<text x="30" y="42" font-size="20" font-weight="700" fill="#124e78">เฟิร์มแวร์ BENTO สำหรับ Eva Kit ทำงานบน FreeRTOS</text>
<g font-size="17" text-anchor="middle">
<rect x="30" y="64" width="220" height="70" rx="12" fill="#e3f2fd" stroke="#1e88e5" stroke-width="3"/>
<g opacity="0"><animate attributeName="opacity" dur="1s" repeatCount="indefinite" values="1;0;0" keyTimes="0;0.3;1"/><rect x="24" y="58" width="232" height="82" rx="16" fill="none" stroke="#42a5f5" stroke-width="7"/></g>
<text x="140" y="94" font-weight="700" fill="#1565c0">อ่านเซนเซอร์</text><text x="140" y="120" fill="#37474f">ทุก 200 ms (แกนจอ)</text>
<rect x="270" y="64" width="220" height="70" rx="12" fill="#e8f5e9" stroke="#2e7d32" stroke-width="3"/>
<g opacity="0"><animate attributeName="opacity" dur="0.6s" repeatCount="indefinite" values="1;0;0" keyTimes="0;0.4;1"/><rect x="264" y="58" width="232" height="82" rx="16" fill="none" stroke="#66bb6a" stroke-width="7"/></g>
<text x="380" y="94" font-weight="700" fill="#1b5e20">วาดจอ LVGL</text><text x="380" y="120" fill="#37474f">แกนจอ</text>
<rect x="510" y="64" width="220" height="70" rx="12" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/>
<g opacity="0"><animate attributeName="opacity" dur="2.3s" repeatCount="indefinite" values="0;1;0;0;1;0" keyTimes="0;0.1;0.25;0.6;0.7;1"/><rect x="504" y="58" width="232" height="82" rx="16" fill="none" stroke="#ffa726" stroke-width="7"/></g>
<text x="620" y="94" font-weight="700" fill="#e65100">Wi-Fi / เครือข่าย</text><text x="620" y="120" fill="#37474f">งานเบื้องหลัง</text>
<rect x="750" y="64" width="220" height="70" rx="12" fill="#fff5f5" stroke="#c62828" stroke-width="4"/>
<g opacity="0"><animate attributeName="opacity" dur="0.5s" repeatCount="indefinite" values="0;1;0" keyTimes="0;0.5;1"/><rect x="744" y="58" width="232" height="82" rx="16" fill="none" stroke="#ef5350" stroke-width="7"/></g>
<text x="860" y="94" font-weight="700" fill="#c62828">โปรแกรม Python</text><text x="860" y="120" fill="#37474f">ของเรา = อีกงานหนึ่ง</text>
</g>
<text x="30" y="176" font-size="17" fill="#263238">เห็นได้จาก Python: ตัวนับ sequence ใน snapshot เดินเองแม้เราไม่ถาม · ตอน wifi.connect() บล็อก จอของเราไม่ขยับ</text>
<text x="30" y="212" font-size="17" fill="#263238">ในงานเรา: ลูปหลาย timer = ผลัดกันทำ (cooperative) · FreeRTOS = ตัวจัดตารางสลับงานให้เอง (preemptive)</text>
</svg>
</div>

<div class="coach">เทียบแนวคิดกับ FreeRTOS ท่าที่ 1 ของ <a href="https://ide.bentoedge.com/?example=aiot-s01-07-ticks-and-beat" target="_blank"><code>aiot-s01-07-ticks-and-beat</code></a> ใกล้กับ <code>vTaskDelay()</code> ส่วนท่าที่ 2 ใกล้กับ <code>vTaskDelayUntil()</code> · คอร์สนี้ไม่ให้เขียน C ของ FreeRTOS แต่เราต้องเล่าได้ว่าทำไมจังหวะเวลาสำคัญ</div>

---

<!-- _class: sec -->

<div class="when">0:50 – 2:05 · ลงมือ กิจกรรม 1 → 4</div>

# กิจกรรมของวันนี้

<div class="lead">ทำคนเดียวได้ทุกกิจกรรม วันนี้ตัวเลขที่จดสำคัญกว่าความเร็ว ไม่ตรงที่คาดก็จดไว้</div>

<div class="flow"><b>กิจกรรม 1<br>กดปุ่ม นับครั้ง</b><i>→</i><b>กิจกรรม 2<br>ลากนิ้ว หมุนลูกบิด</b><i>→</i><b>กิจกรรม 3<br>วัดเสียง จับเวลา</b><i>→</i><b>กิจกรรม 4<br>กดทัน จัดสถานะ</b><i>→</i><b>งานรวม<br>ประกอบอุปกรณ์ภาคสนาม</b></div>

<div class="budget"><span>บอร์ด <b>Eva Kit</b> + การ์ด <b>Playground</b></span><span>Emulator แผง <b>HW</b> ใช้แทนปุ่มและลูกบิด</span><span>ติดขัด: ใบงานข้อ 8</span></div>

<div class="tip"><b>ก่อนเริ่มทุกกิจกรรม</b> ใช้แท็บ IDE ที่ขวาบนขึ้น <b>Connected</b> เปิดตัวอย่างด้วย <b>Examples</b> → พิมพ์ชื่อใน <b>Search examples...</b> → คลิกการ์ด → <b>Open in Python</b> · ค้นหา 3 ตัวแรกได้แล้ว ลิงก์ไว้สำรอง; hmi-machine-control-scene-mid เป็นตัวอย่างเฉพาะ Dev Kit เปิดจากลิงก์เพื่ออ่านใน Emulator เท่านั้น ห้ามส่งลง Eva Kit (ถ้าจะส่งลงบอร์ด ให้ Connect ในแท็บที่เปิดก่อน): <a href="https://ide.bentoedge.com/?example=aiot-s01-07-ticks-and-beat" target="_blank"><code>aiot-s01-07-ticks-and-beat</code></a>, <a href="https://ide.bentoedge.com/?example=aiot-s10-05-send-every-5s-still-listen" target="_blank"><code>aiot-s10-05-send-every-5s-still-listen</code></a>, <a href="https://ide.bentoedge.com/?example=aiot-s12-01-state-machine" target="_blank"><code>aiot-s12-01-state-machine</code></a>, <a href="https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid" target="_blank"><code>hmi-machine-control-scene-mid</code></a> · "ส่งลงบอร์ด" คือกด <b>Program to Device</b> ถ้าถามว่าแทนที่โปรแกรมเดิมไหม กด <b>Replace</b> · ลิงก์ในสไลด์เปิดแท็บใหม่ที่ยังไม่ Connect ใช้ดูโค้ดอย่างเดียว · รอ 2-7 วินาทีให้ตัวอย่างโหลด ถ้ายังขึ้น "No examples match" ให้รอแล้วดูอีกครั้ง</div>

<div class="chal"><b>ท้าทาย:</b> ใครทำให้ <code>HYST = 0</code> สลับสถานะได้มากที่สุดใน 30 วินาที และใครทำให้ <code>HYST = 5</code> เหลือน้อยที่สุด?</div>

---

## กิจกรรม 1 กดปุ่มแล้วนับ ให้ไฟตามทุกครั้งที่กด

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-s01-11-lights-and-a-button.webp" alt="จอท่าที่ 3 รอปุ่ม ตัวนับการกด และชื่อปุ่ม SW2"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=aiot-s01-11-lights-and-a-button" target="_blank">aiot-s01-11-lights-and-a-button</a></div>
<div class="fb"><b>บอร์ดยังไม่พร้อม</b> กด <b>Run on Emulator</b> แล้วกด <b>USER BTN 1</b> ในแผง <b>HW</b> · ตัวอย่างนี้ไม่พิมพ์อะไรใน TERMINAL ผลอยู่ที่จอและไฟ</div>
</div>
<div>
<p style="font-size:.85em;margin:.25em 0"><b>เปิด</b> <a href="https://ide.bentoedge.com/?example=aiot-s01-11-lights-and-a-button" target="_blank"><code>aiot-s01-11-lights-and-a-button</code></a> ในแท็บที่ขึ้น <b>Connected</b> (<b>Examples</b> → <b>Open in Python</b>)</p>
<div class="use"><b>ใช้จริง:</b> ปุ่มเรียกลิฟต์ต้องนับ "กี่ครั้ง" ไม่ใช่ "กดนานแค่ไหน"</div>
<ol class="steps">
<li><span>ถ้าบอร์ดพร้อม กด <b>Program to Device</b> (ถามว่าแทนที่ กด <b>Replace</b>)<br>ดูสามท่าบนบอร์ด: ไฟวิ่ง · ไล่ความสว่าง · รอปุ่ม</span></li>
<li><span>ท่าที่ 3 กดปุ่มผู้ใช้ค้าง 3 วินาที 1 ครั้ง<br>กดสั้น ๆ 5 ครั้ง<br>ดูตัวนับการกดบนจอ</span></li>
<li><span>แบบฝึกท้ายไฟล์ ให้ทุกการกดเลื่อนไปดวงถัดไป แก้จากล่างขึ้นบน<br>บรรทัด 215 <code>SHOW</code>→<code>cur</code><br>ลบบรรทัด 206<br>บรรทัด 201 แทนด้วย ดับ <code>leds[cur]</code> เลื่อน <code>cur</code> ติด <code>leds[cur]</code><br>ใต้บรรทัด 182 เติม <code>cur = SHOW</code><br>กด <b>Program to Device</b> อีกครั้ง แล้วลองกดปุ่ม</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ท่าที่ 1 ไฟวิ่งทีละดวง ท่าที่ 3 กดค้าง 1 ครั้ง ตัวนับขึ้น 1<br><b>ผ่านเมื่อ</b> ตัวนับขึ้น 1 (ไม่ใช่หลายสิบ) และหลังแก้ ทุกการกดไฟเลื่อนไปดวงถัดไป (บนบอร์ด หรือในแผง <b>HW</b> ของ Emulator)</div>
</div>
</div>

<div class="tip">① ดูบรรทัด <code>if down != was_down:</code> ② ตัวแปรใหม่เก็บ "ดวงที่ติดอยู่" แล้ว <code>+1</code> ทุกการกด ③ <code>cur = (cur + 1) % n_leds</code></div>

---

## หัวใจของโค้ด กิจกรรม 1 และ 4: สามบรรทัดที่ต้องอธิบายได้

<div class="cols">
<div>

```python
# aiot-s01-11-lights-and-a-button (ย่อ)
n_leds = gpio.num_leds()   # ถามบอร์ด ไม่ใช่จำเลข
btn = gpio.button(0)

down = btn.is_pressed()
if down != was_down:       # ① นับเฉพาะตอนเปลี่ยน
    was_down = down
    if down:
        presses = presses + 1
        leds[SHOW].on()
    else:
        leds[SHOW].off()
```

<div class="warn">ไฟชื่อ <code>RGB_RED</code> บน Eva เห็นเป็นสีน้ำเงิน เพราะชื่อในเฟิร์มแวร์ไม่ตรงกับสีจริง ส่วนชื่อปุ่มให้ดูจาก <code>btn.name()</code> (บนแผ่นวงจรพิมพ์ว่า SW2)</div>

</div>
<div>

```python
# aiot-s10-05-send-every-5s-still-listen (ย่อ)
SEND_EVERY_MS = 5000     # รอบการส่ง
LOOP_MS = 100            # รอบเวลาของลูป ต้องสั้นกว่ามาก

now = time.ticks_ms()
waited = time.ticks_diff(now, t_last)
if waited >= SEND_EVERY_MS:   # ② ถึงเวลาหรือยัง
    sent += 1            # คาบ 5 ตรงนี้คือ mqtt.publish()
    t_last = now

v = btn.value()
if v == 0 and prev_btn == 1:  # ③ 0 คือกด
    received += 1
prev_btn = v
time.sleep_ms(LOOP_MS)
```

<div class="anim-in">
<p>① นับทุกรอบที่กดอยู่ กดค้างครั้งเดียวจะนับเป็นร้อย</p>
<p>② "ทุก 5 วินาที" คือคำถาม ไม่ใช่คำสั่งให้หลับ</p>
<p>③ <code>btn.value()</code> ได้ 0 เมื่อกด ส่วน <code>is_pressed()</code> กลับด้านให้แล้ว</p>
</div>

</div>
</div>

---

## กิจกรรม 2 ลากนิ้ว หมุนลูกบิด และดูว่าค่าไหนถูกส่งจริง

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-s05-01-capsense-dimmer.webp" alt="จอสไลเดอร์สัมผัสหรี่ไฟ กราฟตำแหน่งนิ้วกับความสว่าง" style="max-height:215px"></div>
<div class="shot"><img src="img/ex/aiot-s05-03-pot-setpoint-deadband.webp" alt="จอลูกบิดตั้งค่ากับ deadband" style="max-height:215px"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=aiot-s05-01-capsense-dimmer" target="_blank">aiot-s05-01-capsense-dimmer</a> และ <a href="https://ide.bentoedge.com/?example=aiot-s05-03-pot-setpoint-deadband" target="_blank">aiot-s05-03-pot-setpoint-deadband</a></div>
<div class="fb"><b>บอร์ดยังไม่พร้อม</b> กด <b>Run on Emulator</b> ลาก <b>CAPSENSE SLIDER</b> (ไฟล์แรก) หรือหมุน <b>POTEN</b> (ไฟล์สอง) ในแผง <b>HW</b> · สองไฟล์นี้เป็นของ Eva Kit · ถ้า TERMINAL ไม่มีบรรทัดแรก ๆ ที่โปรแกรมพิมพ์ (ช่วงหลัง Restarted MicroPython อาจหาย) ให้ดูที่จอบอร์ด หรือกด Ctrl+C แล้ว Run ซ้ำ</div>
</div>
<div>
<p style="font-size:.85em;margin:.25em 0"><b>เปิด</b> <a href="https://ide.bentoedge.com/?example=aiot-s05-01-capsense-dimmer" target="_blank"><code>aiot-s05-01-capsense-dimmer</code></a> ก่อน แล้วต่อด้วย <a href="https://ide.bentoedge.com/?example=aiot-s05-03-pot-setpoint-deadband" target="_blank"><code>aiot-s05-03-pot-setpoint-deadband</code></a> (ทีละไฟล์ด้วย <b>Examples</b> → <b>Open in Python</b>)</p>
<div class="use"><b>ใช้จริง:</b> ตัวหรี่ไฟแบบแตะและปุ่มหมุนตั้งอุณหภูมิ ค่านิ่งไม่ต้องส่งซ้ำ</div>
<ol class="steps">
<li><span>เปิดไฟล์แรก ถ้าบอร์ดพร้อม กด <b>Program to Device</b> (ถามว่าแทนที่ กด <b>Replace</b>)<br>ลากนิ้วบนแถบสัมผัส ดูไฟดวง <code>gpio.led(0)</code> หรี่ตาม<br>ปล่อยนิ้ว ไฟต้องค้างระดับเดิม</span></li>
<li><span>เปิดไฟล์ที่สอง กด <b>Program to Device</b><br>หมุนลูกบิดช้า ๆ ดูเส้นขั้นบันไดกับเส้นค่าดิบ</span></li>
<li><span>บรรทัด 35 แก้เป็น <code>DEAD_PCT = 0</code><br>กด <b>Program to Device</b> อีกครั้ง<br>ดู "อ่านกี่ครั้ง รายงานจริงกี่ครั้ง" ตอนไม่แตะ</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ไฟหรี่ตามนิ้วแล้วค้าง · เส้นขั้นบันไดนิ่งกว่าเส้นค่าดิบ · ตั้ง <code>DEAD_PCT = 0</code> จำนวนรายงานจริงพุ่งขึ้น<br><b>ผ่านเมื่อ</b> ไฟดวง <code>gpio.led(0)</code> หรี่ตามนิ้ว (บนบอร์ด หรือลาก CAPSENSE ในแผง <b>HW</b>) และบอกตัวเลข "รายงานจริง" ตอน <code>DEAD_PCT = 2.0</code> เทียบกับ <code>0</code> ได้ พร้อมอธิบายว่า deadband ช่วยเครือข่ายอย่างไร</div>
</div>
</div>

<div class="tip">① ลูกบิดสั่นเองแม้ไม่มีใครแตะ ② <code>DEAD_PCT</code> อยู่ในส่วนตั้งค่าบนหัวไฟล์ ③ <code>slider() == 0</code> ไม่ได้แปลว่าปล่อยนิ้ว (กับดักบนหัวไฟล์)</div>

---

## กิจกรรม 3 วัดเสียงห้อง และจับเวลาลูปที่เดินช้า

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-s08-02-mic-sound-level-meter.webp" alt="จอเครื่องวัดระดับเสียง" style="max-height:200px"></div>
<div class="shot"><img src="img/ex/aiot-s01-07-ticks-and-beat.webp" alt="จอรอบเวลาของลูปกับช้าสะสม" style="max-height:200px"></div>
<div class="credit">ภาพจาก BENTO Emulator · aiot-s08-02 และ aiot-s01-07</div>
<div class="fb"><b>บอร์ดยังไม่พร้อม</b> กด <b>Run on Emulator</b> แล้วหมุน <b>POTEN</b> เกินครึ่งแทนเสียงดัง (ไฟล์แรก) · ไฟล์ที่สองไม่ใช้เซนเซอร์ รันใน Emulator ได้เลย ตัวเลขช้าสะสมอาจต่างจากบอร์ด จดว่าได้จากที่ไหน · ถ้า TERMINAL ไม่มีบรรทัดแรก ๆ ที่โปรแกรมพิมพ์ (ช่วงหลัง Restarted MicroPython อาจหาย) ให้ดูที่จอบอร์ด หรือกด Ctrl+C แล้ว Run ซ้ำ</div>
</div>
<div>
<p style="font-size:.85em;margin:.25em 0"><b>เปิด</b> <a href="https://ide.bentoedge.com/?example=aiot-s08-02-mic-sound-level-meter" target="_blank"><code>aiot-s08-02-mic-sound-level-meter</code></a> ก่อน แล้วต่อด้วย <a href="https://ide.bentoedge.com/?example=aiot-s01-07-ticks-and-beat" target="_blank"><code>aiot-s01-07-ticks-and-beat</code></a> (ทีละไฟล์ด้วย <b>Examples</b> → <b>Open in Python</b>)</p>
<div class="use"><b>ใช้จริง:</b> เครื่องวัดเสียงโรงงาน และปุ่มหยุดฉุกเฉินที่ลูปหลับจนไม่ตอบ</div>
<ol class="steps">
<li><span>เปิดไฟล์แรก ถ้าบอร์ดพร้อม กด <b>Program to Device</b> (ถามว่าแทนที่ กด <b>Replace</b>)<br>จดระดับตอนเงียบ ตอนพูดปกติ และตอนตบมือ</span></li>
<li><span>บรรทัด 26 ตั้ง <code>QUIET</code> ให้สูงกว่าห้องเงียบของโต๊ะเล็กน้อย (ค่าที่จดในหน้า "จดค่าห้องเงียบ")<br>กด <b>Program to Device</b> อีกครั้ง</span></li>
<li><span>เปิดไฟล์ที่สอง กด <b>Program to Device</b><br>ดู "ช้าสะสม" ท่าที่ 1 กับท่าที่ 2</span></li>
<li><span>บรรทัด 18 ตั้ง <code>SWITCH_AT = 41</code><br><b>ทำนายก่อนส่ง</b> ว่าช้าสะสมตอนจบราวเท่าไร จดลงตาราง<br>กด <b>Program to Device</b> แล้วจดค่าจริง</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> แถบและเลข 0–100 ขยับตามเสียง เงียบแล้วตกลงเอง · ช้าสะสมท่าที่ 1 โตทุกรอบ ท่าที่ 2 หยุดโต<br><b>ผ่านเมื่อ</b> ป้าย "ห้องเงียบ / มีเสียง" สลับถูกตามเสียงโต๊ะตัวเอง และตารางมีทั้งค่าทำนายกับค่าจริงจากบอร์ด</div>
</div>
</div>

<div class="tip">① ห้องดังทั้งห้อง ลอง <code>SENS</code> ต่ำลง ② ช้าสะสม ≈ ส่วนเกินต่อรอบ × จำนวนรอบ ③ ดูคำใบ้ท้ายไฟล์</div>

---

## กิจกรรม 4 กดปุ่มระหว่างลูปส่งข้อมูล และจัดสถานะ 3 ระดับ

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-s10-05-send-every-5s-still-listen.webp" alt="จอลูปเดียวสอง timer" style="max-height:130px"></div>
<div class="shot"><img src="img/ex/aiot-s12-01-state-machine.webp" alt="จอเครื่องสถานะสามสถานะ" style="max-height:130px"></div>

| LOOP_MS | กดไป | บอร์ดรับได้ |
|---|---|---|
| 100 | 10 | |
| 5000 | 10 | |

<div class="fb"><b>บอร์ดยังไม่พร้อม</b> กด <b>Run on Emulator</b> แล้วกด <b>USER BTN 1</b> ในแผง <b>HW</b> 10 ครั้ง (ไฟล์สองใช้ค่าจำลองในโค้ดอยู่แล้ว) · ถ้า TERMINAL ไม่มีบรรทัดแรก ๆ ที่โปรแกรมพิมพ์ (ช่วงหลัง Restarted MicroPython อาจหาย) ให้ดูที่จอบอร์ด หรือกด Ctrl+C แล้ว Run ซ้ำ</div>
</div>
<div>
<p style="font-size:.74em;margin:.1em 0"><b>เปิด</b> <a href="https://ide.bentoedge.com/?example=aiot-s10-05-send-every-5s-still-listen" target="_blank"><code>aiot-s10-05-send-every-5s-still-listen</code></a> ก่อน แล้วต่อด้วย <a href="https://ide.bentoedge.com/?example=aiot-s12-01-state-machine" target="_blank"><code>aiot-s12-01-state-machine</code></a> (ทีละไฟล์ด้วย <b>Examples</b> → <b>Open in Python</b>)</p>
<div class="use"><b>ใช้จริง:</b> ป้ายเตือนห้องเซิร์ฟเวอร์ · Scene <code>room_hot</code> (ทำต่อในหน้าภารกิจ My Room)</div>
<ol class="steps">
<li><span>เปิดไฟล์แรก ถ้าบอร์ดพร้อม กด <b>Program to Device</b> (ถามว่าแทนที่ กด <b>Replace</b>)<br>กดปุ่มผู้ใช้ 10 ครั้งระหว่างรอ<br>อ่านเลข "รับได้: _ ครั้ง" บนจอ จดลงตาราง</span></li>
<li><span><b>ทดลองทำพัง</b> บรรทัด 38 ตั้ง <code>LOOP_MS = 5000</code><br>กด <b>Program to Device</b> อีกครั้ง<br>กดปุ่มผู้ใช้ 10 ครั้งเท่าเดิม (จดผลแล้วไปต่อ ไม่ต้องรอจบ)</span></li>
<li><span>เปิดไฟล์ที่สอง กด <b>Program to Device</b><br>ตัดบรรทัด 37–38 ไปวางเหนือบรรทัด 35 (เช็ก WARN ก่อน ALERT)<br>กด <b>Program to Device</b> อีกครั้ง ดูผลบนจอ<br>ย้ายบรรทัดกลับที่เดิม</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> <code>100</code> รับการกดเกือบทุกครั้ง <code>5000</code> รับน้อยลงมาก · ป้ายเปลี่ยน OK → WARN → ALERT<br><b>ผ่านเมื่อ</b> ตารางมีเลขจริงสองแถว และบนจอ state machine ที่แก้ลำดับผิด ไม่เคยขึ้น ALERT (แล้วแก้กลับให้ถูก)</div>
</div>
</div>

<div class="tip">① ปุ่มถูกอ่านแค่ตอนที่ลูปตื่น ② <code>t_last</code> เก็บ "ทำครั้งล่าสุดเมื่อไร" ไม่ได้สั่งให้หลับ ③ กับดักอยู่บนหัวไฟล์ <a href="https://ide.bentoedge.com/?example=aiot-s12-01-state-machine" target="_blank"><code>aiot-s12-01-state-machine</code></a></div>

---

## กิจกรรม 4 (ต่อ) ภารกิจ My Room: เปิดตัวอย่างที่ผูกกับภารกิจ แล้วอ่านผลที่การ์ดใน Scene

<style scoped>table{font-size:.6em}</style>

<div class="play">
<div>

| ภารกิจใน Scene | เปิดตัวอย่างนี้ | บอร์ดต้องรายงาน | ผลที่ Scene ตัดสิน |
|---|---|---|---|
| <code>room_hot</code> ห้องร้อนเกิน 30 °C ต้องเตือน | <a href="https://ide.bentoedge.com/?example=hmi-ambient-evening" target="_blank"><code>hmi-ambient-evening</code></a> | <code>room_too_hot</code> | ผ่าน |
| <code>plant_water</code> ต้นไม้ขาดน้ำ ต้องบอกให้รดน้ำ | <a href="https://ide.bentoedge.com/?example=hmi-ambient-nature-lake" target="_blank"><code>hmi-ambient-nature-lake</code></a> | <code>plant_dry</code> | ผ่าน |
| <code>stuffy_air</code> CO2 เกิน 1200 ppm ต้องบอกให้เปิดหน้าต่าง | <a href="https://ide.bentoedge.com/?example=hmi-ambient-kinder-clock" target="_blank"><code>hmi-ambient-kinder-clock</code></a> | <code>co2_high</code> | ผ่าน |

<div style="display:flex;gap:6px;margin:6px 0"><img src="img/course/s03-room-hot-pass.webp" alt="การ์ดภารกิจ room_hot ใน Scene ขึ้น Pass" style="height:92px;width:auto;max-width:none;filter:none"><img src="img/course/s03-plant-water-pass.webp" alt="การ์ดภารกิจ plant_water ใน Scene ขึ้น Pass" style="height:92px;width:auto;max-width:none;filter:none"><img src="img/course/s03-stuffy-air-pass.webp" alt="การ์ดภารกิจ stuffy_air ใน Scene ขึ้น Pass" style="height:92px;width:auto;max-width:none;filter:none"></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.3 (หน้าจออังกฤษ) การ์ดภารกิจขึ้น Pass</div>

<div class="use"><b>ใช้จริง:</b> <code>room_hot</code> เทอร์โมสตัทที่ต้องไม่เตือนจากค่าเดียวที่กระโดด · <code>plant_water</code> แจ้งเตือนความชื้นดินในเรือนกระจกหรือต้นไม้ในออฟฟิศ · <code>stuffy_air</code> เตือนเปิดหน้าต่างเมื่อ CO2 สูง</div>
<div class="tip">ทำทีละภารกิจ ไม่ต้องแก้ข้อความในไฟล์ · ถ้าบอร์ดไม่พร้อมก็ทำได้ครบ เพราะทางนี้รันบน Emulator</div>
</div>
<div>
<div class="tip"><b>ขั้นตอนทีละข้อ</b> อยู่หน้าถัดไป ทำตามหนังสือตอน E03 (ห้องของฉัน) แล้วดูภารกิจในแท็บภารกิจ · ถ้ากดเริ่มภารกิจโดยไม่ได้รันตัวอย่าง การ์ดจะขึ้น <b>Fail</b> เพราะไม่มีบอร์ดรายงาน</div>
<div class="see"><b>ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10</b> แล้วการ์ดของภารกิจนั้นขึ้นผ่าน</div>
</div>
</div>

---
## กิจกรรม 4 (ต่อ) ภารกิจ My Room: ทำตามขั้นตอน

<style scoped>.steps{font-size:.74em;columns:2;column-gap:28px}.steps li{break-inside:avoid}</style>

<ol class="steps">
<li><span>ใน BENTO Scene กด <b>เปลี่ยนระบบ</b> แล้วเลือก <b>ห้องของฉัน</b> (My Room)<br><b>ควรเห็น</b> ชื่อระบบที่แถบบนเป็น ห้องของฉัน และการ์ดห้องนอนบอกอุณหภูมิ</span></li>
<li><span>เปิดสวิตช์ <b>แผงช่าง</b> ที่แถบบน ให้แผงข้อความ MQTT และแผงเหตุขัดข้องขึ้น ปล่อยความเร็วไว้ที่ ×10<br><b>ควรเห็น</b> <code>myroom/room</code> มาในแผงข้อความ MQTT ราวทุก 1 วินาที</span></li>
<li><span>ถ้ายังไม่ได้แชร์ Scene ในเครือข่าย ทำ <b>ให้บอร์ดและ Emulator ต่อเข้ามาได้</b> ก่อน แล้วกด <b>จับคู่ BENTO IDE</b> กด <b>คัดลอก</b> ที่แถว <b>IDE บนเครื่องนี้</b><br>ใน BENTO IDE กดปุ่ม <b>BENTO Scene</b> บนแถบเครื่องมือ วางในช่อง <b>QR text</b> แล้วกด <b>Pair</b><br><b>ควรเห็น</b> หน้าต่าง Connect to Scene มีช่อง QR text ที่อยู่ Scene และรหัส 9 ตัว</span></li>
<li><span>เปิด Chrome หรือ Edge ไปที่ลิงก์ตัวอย่างในตาราง (หน้าก่อน) กด <b>Open in Python</b> ถ้าขึ้นหน้าต่างเลือกบอร์ด เลือกการ์ดบอร์ดของคุณ (ไม่มีบอร์ดเลือก TESAIoT Dev Kit) ถ้า IDE ถามว่าแทนที่โค้ดในตัวแก้ไข กดปุ่มที่ขึ้นต้นด้วย <b>เปิด</b><br><b>ควรเห็น</b> โค้ดอยู่ในแท็บ <b>Python</b> บรรทัดแรกคือ <code>SCENE_IP = ""</code></span></li>
<li><span>กด <b>▶ Run on Emulator</b> โดยไม่แก้โค้ด ถ้า Chrome ถามเรื่องอุปกรณ์ในเครือข่ายท้องถิ่น กด <b>Allow</b><br><b>ควรเห็น</b> TERMINAL ขึ้น <code>[emulator] connected to the real broker</code> และ Emulator ขึ้นในรายการบอร์ดของ Scene</span></li>
<li><span>ใน Scene เปิดแท็บ <b>ภารกิจ</b> (Missions) ของแผงเหตุขัดข้อง กดเริ่ม (<b>Start</b>) ภารกิจที่ตรงกับตัวอย่าง<br><b>ควรเห็น</b> การ์ดภารกิจขึ้น <b>Pass</b></span></li>
</ol>
<div class="see"><b>ถ้าไม่ขึ้น</b> TERMINAL ขึ้น <code>refused</code> แปลว่า IDE ยังไม่ได้จับคู่กับระบบที่เปิดอยู่ ให้จับคู่ใหม่ที่ขั้น 3 · ถ้าสลับระบบใน Scene ก็ต้องจับคู่ใหม่</div>

---

<!-- _class: sec -->

<div class="when">2:15 – 2:45 · งานรวม</div>

# งานรวม · อุปกรณ์ภาคสนามตัวแรก

<div class="lead">ฟังเสียงเครื่องจักร → ตัดสิน → เตือน → รับทราบ ทุกอย่างของวันนี้รวมในไฟล์เดียว</div>

<div class="flow"><b>timer 1<br>อ่าน 50 ms</b><i>→</i><b>timer 2<br>ตัดสิน 200 ms</b><i>→</i><b>timer 3<br>วาดจอ 500 ms</b><i>→</i><b>timer 4<br>รายงาน 3 วิ</b></div>

<div class="budget"><span>ไฟล์ <b><a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s03-eva-sense/examples/s03_field_watch.py" target="_blank">sessions/s03-eva-sense/examples/s03_field_watch.py</a></b></span><span>ระดับ <b>5</b></span></div>

---

## งานรวม (เปิดไฟล์): คัดลอกไฟล์ของคอร์สจาก GitHub ไปวางใน BENTO IDE

<div class="play">
<div>
<div class="shot"><img src="img/course/s02-copy-raw.webp" alt="บน หน้าไฟล์ s03_field_watch.py บน GitHub ไอคอน Copy raw file ข้างปุ่ม Raw ล่าง BENTO IDE แท็บ Python และบรรทัด 1 หลังวาง" style="max-height:420px"></div>
<div class="credit">ภาพจาก GitHub และ BENTO IDE ใน Chrome · เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<ol class="steps">
<li><span>เปิดลิงก์ <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s03-eva-sense/examples/s03_field_watch.py" target="_blank"><code>s03_field_watch.py</code></a> บน GitHub<br>กดไอคอน <b>Copy raw file</b> ข้างปุ่ม <b>Raw</b> มุมขวาบนของกรอบโค้ด</span></li>
<li><span>ใน BENTO IDE กดแท็บ <b>Python</b> (ป้าย MICROPYTHON ขึ้น Editable)</span></li>
<li><span>คลิกในตัวแก้โค้ด<br>กด Ctrl+A (Mac ⌘A)<br>กด Ctrl+V (Mac ⌘V) วางทับทั้งไฟล์</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> บรรทัด 1 ขึ้น <code># s03_field_watch.py</code> และไฟล์ยาว 189 บรรทัด</div>
<div class="tip">ไฟล์นี้เป็นของคอร์ส ไม่มีใน Examples · วางโดยไม่กด Ctrl+A ก่อน โค้ดเก่าจะค้างปนอยู่ในไฟล์</div>
</div>
</div>

---

## งานรวม: ฟังเสียงเครื่องจักร ตัดสิน เตือน รับทราบ

<div class="play">
<div>
<div class="shot"><img src="img/course/s02-field-watch.webp" alt="s03_field_watch.py ใน BENTO Emulator: หัวจอ เฝ้าเครื่องด้วยเสียง eva-00 เกณฑ์เฝ้าดู 50/70 สถานะ ปกติ บรรทัด กด USER Button 1 เพื่อรับทราบการเตือน ปุ่ม Console สีเขียว และไฟ LED2 ติดในแผง HW" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO Emulator (PSoC Edge Eval Kit) · s03_field_watch.py สถานะปกติ · บนบอร์ดจริงชื่อปุ่มในบรรทัดรับทราบอาจไม่ใช่ USER Button 1</div>
</div>
<div>
<p><b>เปิด</b> <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s03-eva-sense/examples/s03_field_watch.py" target="_blank"><code>s03_field_watch.py</code></a> วางลงแท็บ <b>Python</b> ตามหน้าก่อน (Copy raw file → Ctrl+A → Ctrl+V)</p>
<ol class="steps">
<li><span>บรรทัด 21 แก้ <code>DEVICE_ID</code> เป็นเลขโต๊ะ<br>กด <b>Run on Emulator</b> ดูว่าไม่มี error<br>ถ้าบอร์ดพร้อม กด <b>Program to Device</b></span></li>
<li><span>(ถ้าบอร์ดพร้อม หรือดูโค้ชสาธิต) หมุนลูกบิดบนบอร์ดตั้งเกณฑ์ ทำเสียงให้ขึ้น <b>เฝ้าดู</b> แล้ว <b>เตือน!</b> ตอนเตือนไฟกะพริบ<br>กดปุ่มที่จอบอกในบรรทัด "กด …" แล้วไฟนิ่ง</span></li>
<li><span>บรรทัด 24 ตั้ง <code>HYST = 0</code> กด <b>Program to Device</b><br>แตะปุ่ม <b>Console</b> สีเขียวมุมขวาล่างของจอบอร์ด นับการสลับใน 30 วินาที<br>ตั้ง <code>HYST = 5</code> แล้วทำซ้ำ</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ขั้น 1 จอขึ้น "เฝ้าเครื่องด้วยเสียง" และ TERMINAL พิมพ์บรรทัด <code>{"id": ...}</code> ทุก 3 วินาที ไม่มี error<br><b>ผ่านเมื่อ</b> โค้ชเห็นบนบอร์ดจริง ① สามสถานะเปลี่ยนพร้อมไฟจริง ② กดรับทราบแล้วไฟหยุดกะพริบ ③ ตาราง HYST 0 กับ 5 มีเลขจริง (แบบฝึกการสั่นอยู่หน้าถัดไป)</div>
</div>
</div>

<div class="tip"><b>ใช้จริง:</b> เฝ้าเสียงมอเตอร์หรือปั๊มตอนไม่มีคนอยู่ · <b>บอร์ดยังไม่พร้อม</b> ทำขั้น 1 ใน Emulator สถานะค้างที่ ปกติ เป็นเรื่องปกติ เพราะ POTEN คุมทั้งเกณฑ์และเสียงจำลอง ขั้น 2–3 ดูโค้ชสาธิตบนบอร์ด · ถ้า TERMINAL ไม่มีบรรทัดแรก ๆ ที่โปรแกรมพิมพ์ (ช่วงหลัง Restarted MicroPython อาจหาย) ให้ดูที่จอบอร์ด หรือกด Ctrl+C แล้ว Run ซ้ำ</div>

---

## งานรวม (ต่อ): เปลี่ยนเป็นวัดการสั่น แล้วลองหน่วงการวาดจอ

<div class="play">
<div>

```python
# เติมใต้บรรทัด 64 (ใต้ show_leds)
def read_vibration():
    # ความเร่งที่ต่างจากแรงโน้มถ่วง 9.8
    # แปลงเป็น 0-100 (ตัวคูณ 20 ปรับได้)
    try:
        ax, ay, az, _, _, _ = sensors.bmi270.motion()
    except OSError:
        return 0
    g = (ax * ax + ay * ay + az * az) ** 0.5
    return min(100, int(abs(g - 9.8) * 20))
```

</div>
<div>
<ol class="steps" style="counter-reset:st 3">
<li><span>(ถ้าบอร์ดพร้อม) แก้บรรทัด 142 <code>level = mic.level()</code> เป็น <code>level = read_vibration()</code><br>เติมฟังก์ชันทางซ้ายใต้บรรทัด 64 (แก้จากล่างขึ้นบน เลขบรรทัดจะไม่เลื่อน) ห้ามแตะส่วน 3)<br>กด <b>Program to Device</b> แล้วเขย่าบอร์ดแทนการทำเสียง</span></li>
<li><span>บรรทัด 27 ตั้ง <code>DRAW_MS = 5000</code> กด <b>Program to Device</b><br>กดปุ่มรับทราบ ดูว่ารับทันทีไหม แล้วตอบว่าเพราะอะไร</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> เขย่าบอร์ดแล้วสถานะขยับจาก ปกติ ไปเฝ้าดู · <b>บอร์ดยังไม่พร้อม</b> กด <b>Run on Emulator</b> แล้วขยับ <b>TILT · BMI270</b> หรือ Shake ในแผง <b>HW</b><br><b>ผ่านเมื่อ</b> โค้ชเห็นว่าเขย่าแล้วสถานะเปลี่ยน และส่วน 3) ไม่ถูกแก้ตอนเปลี่ยนเซนเซอร์</div>
</div>
</div>

<div class="tip">① <code>read_vibration()</code> อ่าน <code>sensors.bmi270.motion()</code> ② การสั่น ≈ ขนาดความเร่งที่ต่างจาก 9.8 แปลงเป็น 0–100 ③ ดูวิธีคิด RMS ใน <a href="https://ide.bentoedge.com/?example=aiot-s07-01-imu-vibration-monitor" target="_blank"><code>aiot-s07-01-imu-vibration-monitor</code></a></div>

---

## งานรวม: โครงลูปของ [`s03_field_watch.py`](https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s03-eva-sense/examples/s03_field_watch.py)

<div class="cols">
<div class="c55">

```python
# timer 1: อ่าน - ถี่ที่สุด
if time.ticks_diff(now, t_read) >= READ_MS:
    level = mic.level()
    down = btn.is_pressed()
# timer 2: ตัดสิน
if time.ticks_diff(now, t_decide) >= DECIDE_MS:
    new = judge(level, state, warn_at)
# timer 3: วาดจอ
if time.ticks_diff(now, t_draw) >= DRAW_MS:
    draw(level, warn_at, state, acked, loops)
# timer 4: รายงาน (คาบ 5 เปลี่ยนเป็น mqtt.publish)
if time.ticks_diff(now, t_report) >= REPORT_MS:
    print(report_line(level, warn_at, state, acked))
ui.poll()
time.sleep_ms(LOOP_MS)
```

</div>
<div>

<div class="shot"><img src="img/ex/aiot-s07-01-imu-vibration-monitor.webp" alt="จอเฝ้าการสั่นของเครื่องจักร เส้นค่า RMS และเกณฑ์สองระดับ"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=aiot-s07-01-imu-vibration-monitor" target="_blank">aiot-s07-01-imu-vibration-monitor</a> ตัวอย่างวัดการสั่นด้วย RMS</div>

<ul class="anim-in">
<li>ไฟล์มี 5 ส่วน: ตั้งค่า ฮาร์ดแวร์ <b>ลอจิกตัดสินใจ</b> หน้าจอ โปรแกรมหลัก</li>
<li>เปลี่ยนเซนเซอร์ แก้แค่ส่วน 2) ลอจิกตัดสินใจใช้ได้เหมือนเดิม</li>
<li>รายงานส่งแค่ตัวเลขสรุป เสียงไม่ออกจากบอร์ด</li>
</ul>

</div>
</div>

---

## ความสามารถเพิ่มเติม (ไม่บังคับ) ทำเพิ่มถ้าเสร็จเร็ว

<div class="cols">
<div>
<div class="shot"><img src="img/ex/aiot-s12-02-confirm-n.webp" alt="จอยืนยันสามรอบก่อนเชื่อ เทียบสถานะทันทีกับสถานะที่ยืนยันแล้ว"></div>
<div class="quest"><b class="lv">เพิ่มเติม A</b> ยืนยัน N รอบก่อนเปลี่ยนสถานะ · เปิด <a href="https://ide.bentoedge.com/?example=aiot-s12-02-confirm-n" target="_blank"><code>aiot-s12-02-confirm-n</code></a> แล้วเพิ่มการยืนยัน 3 รอบให้ <code>judge()</code> ของงานรวม · ใช้จริง: ห้องร้อนต้องไม่เตือนเพราะค่าเดียวที่กระโดด (ภารกิจ Scene <code>room_hot</code> ทำจริงในหน้าภารกิจ My Room)<br><b>ผ่านเมื่อ:</b> ตบมือครั้งเดียวไม่ทำให้ขึ้น "เตือน!" แต่เสียงดังต่อเนื่องยังเตือน</div>
</div>
<div>
<div class="shot"><img src="img/ex/aiot-s06-02-imu-fall-detection.webp" alt="จอตรวจการล้ม ลำดับสามขั้น ตกอิสระ กระแทก นิ่ง"></div>
<div class="quest"><b class="lv">เพิ่มเติม B</b> ตรวจการล้ม · รัน <a href="https://ide.bentoedge.com/?example=aiot-s06-02-imu-fall-detection" target="_blank"><code>aiot-s06-02-imu-fall-detection</code></a> ปล่อยบอร์ดลงเบาะนุ่ม (บอร์ดยังไม่พร้อม ใช้ <b>TILT</b> กับ Shake ในแผง <b>HW</b>) · ใช้จริง: นาฬิกาเตือนผู้สูงอายุล้ม<br><b>ผ่านเมื่อ:</b> อธิบายได้ว่าทำไมต้องตรวจ "ตกอิสระ → กระแทก → นิ่ง" ตามลำดับ ดูแรงกระแทกอย่างเดียวไม่พอ</div>
</div>
</div>

<div class="credit">ภาพจาก BENTO Emulator</div>

---

## ความสามารถเพิ่มเติม C: เตือนฝุ่น PM2.5 ตัดสินจากค่าเฉลี่ย ไม่ใช่ค่าทันที

<div class="cols">
<div>

```python
# examples/s03_pm25_alert.py (ย่อ) ลูกบิดแทนเซนเซอร์ฝุ่น
PM_HI = (15.0, 25.0, 37.5, 75.0)  # เกณฑ์ คพ. เฉลี่ย 24 ชม.

def band_of(pm):          # ระดับ 0-4 = เกินปลายช่วงไปกี่ช่วง
    b = 0
    for hi in PM_HI:
        if pm > hi:
            b += 1
    return b

def judge(avg, level):    # ขึ้นทันที ลงเมื่อพ้นเส้นอีก HYST
    up = band_of(avg)
    if up > level:
        return up
    down = band_of(avg + HYST)
    return down if down < level else level
```

</div>
<div class="c40">
<div class="shot"><img src="img/course/s02-pm25-alert.webp" alt="จอ Eva Kit เตือนฝุ่น AQI 200 ระดับ 4 เริ่มมีผลกระทบต่อสุขภาพ" style="max-height:210px"></div>
<div class="credit">ภาพจาก BENTO Emulator · ลูกบิดครึ่งทาง = 75.0 มคก./ลบ.ม.</div>
<div class="anim-in">
<p style="font-size:.78em"><b>ห้าระดับ:</b> ≤15 ดีมาก · ≤25 ดี · ≤37.5 ปานกลาง · ≤75 เริ่มมีผลกระทบ · เกิน 75 มีผลกระทบ</p>
<p style="font-size:.78em">ของจริงเฉลี่ย 24 ชม. ไฟล์นี้ย่อเหลือ 30 วินาที ช่วงเดียวกับ <a href="https://ide.bentoedge.com/?example=hmi-environment-air-quality" target="_blank"><code>hmi-environment-air-quality</code></a></p>
<p style="font-size:.78em"><b>ผ่านเมื่อ:</b> หมุนจาก 0 ขึ้นสุดเร็ว ๆ แล้วระดับค่อย ๆ ไต่ ไม่กระโดด และบอกได้ว่าเฉลี่ยยาวได้อะไร เสียอะไร</p>
</div>
</div>
</div>

---

## Design Thinking: Empathize (ต่อ)

<div class="dt">

**ใบงาน:** `design-thinking/dt-1-empathize_th.md` · สัมภาษณ์คนหน้างานให้เสร็จก่อนคาบ 5

</div>

<div class="cols">
<div>

**คำถามเพิ่มจากคาบนี้**

> "ตอนนี้รู้ได้อย่างไรว่าเครื่อง ห้อง หรือคน ผิดปกติ ใช้ **ตา หู หรือมือ**?"

- ฟังด้วยหู ใช้ไมค์ · จับการสั่นด้วยมือ ใช้ IMU · ดูเข็มด้วยตา ใช้ลูกบิดจำลองไปก่อน
- คำตอบใช้เลือกว่า Eva Kit ควรใช้เซนเซอร์ตัวไหน

</div>
<div class="c40">

<div class="warn">จดคำพูดจริง ไม่จดชื่อ เบอร์ หรือข้อมูลที่ระบุตัวคนได้</div>

</div>
</div>

---

## ผสมจริง + จำลอง (ถามไว้ก่อน): เลือกว่าค่าของ Eva แทนเซนเซอร์ตัวไหนใน Scene

<div class="quest"><b class="lv">ผสมจริง + จำลอง</b> ตั้งคำถามที่จะใช้ในคาบ 11 และ 13<br><b>ทำ:</b> เปิด Scene ระบบของสายตัวเอง ดูการ์ดเซนเซอร์ เลือก 1 ตัวที่ค่าจากเซนเซอร์ของ Eva วันนี้แทนได้ จดชื่อ หน่วย และช่วงค่า<br><b>ผ่านเมื่อ:</b> เขียนได้ 1 บรรทัด เช่น "ค่า … จาก Eva แทนเซนเซอร์ … (หน่วย …)"</div>

<div class="tip">ป้าย <b>จริง</b> / <b>จำลอง</b> และคอลัมน์ <b>ที่มา</b> บอกว่าค่ามาจากไหน ขั้นเต็มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/HYBRID_th.md" target="_blank">ผสมจริง + จำลอง</a> ขั้น D (แทน gateway หรือ PLC) จะมาทีหลัง</div>

---

## สนามของฉัน: เลือกเซนเซอร์ของ Eva Kit ที่แทนอุปกรณ์หน้างาน

<div class="quest"><b class="lv">หน้างานของกลุ่ม</b> รู้ว่าภารกิจตัดสินจากค่าอะไร และเซนเซอร์ตัวไหนบน Eva Kit แทนค่านั้นได้<br><b>ทำ:</b> 1) ใน IDE เปิดตัวอย่างของกลุ่ม (กลุ่ม A ใช้ลิงก์ <a href="https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid" target="_blank"><code>hmi-machine-control-scene-mid</code></a> เป็นตัวอย่างเฉพาะ Dev Kit ค้นจาก Eva ไม่เจอ อ่านโค้ดและลองใน Emulator เท่านั้น ห้ามส่งลงบอร์ด Eva · ตารางในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/MY_SCENE_th.md" target="_blank">สนามของฉัน</a>) ด้วย <b>Open in Python</b> 2) ในแผง <b>OUTLINE</b> คลิก <code>on_&lt;id ของภารกิจ&gt;()</code> หาค่าที่ใช้ตัดสิน 3) เลือกเซนเซอร์บน Eva Kit ที่แทนได้ แล้วลองขยับในแผง <b>HW</b> (ลูกบิด POTEN, CAPSENSE หรือ TILT) 4) ใน Scene แท็บ <b>Missions</b> กด <b>Start</b> ของภารกิจนั้น (Emulator ต้องต่อ Scene แล้ว ถ้ายังขึ้น SIM ให้วาง 5 บรรทัดจากแผง <b>ต่อบอร์ด</b> ก่อน ระหว่างขึ้น SIM ค่าใน <code>on_*()</code> มาจากตัวสร้างค่าจำลอง ขยับ POTEN ยังไม่เปลี่ยนค่า) ผลของภารกิจ โค้ชเฉลยบนจอ<br><b>ผ่านเมื่อ:</b> ตาราง 3 ช่อง ค่าในโค้ด, อุปกรณ์จริงในหน้างาน และเซนเซอร์ Eva Kit ที่แทน พร้อมภาพแท็บภารกิจ</div>

<div class="duo"><figure><img src="img/course/myscene-s03-code.webp" alt="แผง OUTLINE และฟังก์ชัน on_curtain_stop" style="max-height:235px"></figure><figure><img src="img/course/myscene-s03-hw.webp" alt="Virtual Hardware Console: POTEN CAPSENSE TILT" style="max-height:235px"></figure></div>
<div class="credit">ภาพจาก BENTO IDE ตัวอย่าง hmi-machine-control-scene-mid · ซ้าย ① คลิกชื่อฟังก์ชันใน OUTLINE ② ฟังก์ชันที่ตอบภารกิจ · ขวา แผง HW ① POTEN ② CAPSENSE ③ TILT</div>

---

<!-- clip:begin -->
## คลิปประจำสัปดาห์ที่ 3: คลิปความรู้

<div class="clip"><b>โค้ชสุ่มให้คุณ 1 หัวข้อจากการ์ดข้างล่าง</b> ทำคลิป ยาวไม่เกิน 2:00 นาที · แนะนำแนวตั้ง 9:16 (แนวนอนก็ได้) อธิบายให้เพื่อนเข้าใจ แล้วส่งที่ space.bentoedge.com ส่งก่อนคาบ 4 หัวข้อหนึ่งมีคนได้ 2–3 คนรวมคุณ จึงต้องยกตัวอย่างจากหน้างานของตัวเอง คลิปจะได้ไม่ซ้ำกัน</div>

<div class="cards clipcards anim-in" style="grid-template-columns:repeat(5,1fr)">
<div class="card" style="background:#124e78"><b>a1 ปุ่มกับลูกบิด: edge detection และเผื่อ deadband</b>ทำไมกดค้างครั้งเดียวต้องนับเป็นหนึ่ง และทำไมลูกบิดที่สั่นตลอดต้องมี deadband ก่อนส่งค่า<span class="where">อ่านที่ สไลด์ "ปุ่มเดียว อ่านได้ 3 แบบ" และ "ลูกบิดคือเลขที่สั่นตลอด", <code>aiot-s01-11-lights-and-a-button</code> และ <code>aiot-s05-03-pot-setpoint-deadband</code></span></div>
<div class="card" style="background:#6a1b9a"><b>a2 ลูปเดียว หลาย timer</b>ทำไมใช้ time.ticks_ms() กับ time.ticks_diff() แทน sleep ยาว และสองงานที่รอบเวลาต่างกันอยู่ในลูปเดียวโดยไม่พลาดการกดปุ่มได้อย่างไร<span class="where">อ่านที่ สไลด์ "ลูปเดียว หลายงาน: เช็กเวลา ไม่ sleep รอ", <code>aiot-s01-07-ticks-and-beat</code> และ <code>aiot-s10-05-send-every-5s-still-listen</code></span></div>
<div class="card" style="background:#00695c"><b>a3 แยกลอจิกตัดสินใจออกจากฮาร์ดแวร์: เครื่องสถานะกับ hysteresis</b>ทำไมฟังก์ชันตัดสินไม่แตะฮาร์ดแวร์ สามสถานะเปลี่ยนกันเมื่อไร และสองเกณฑ์กันไฟเตือนติดดับรัวได้อย่างไร<span class="where">อ่านที่ สไลด์ "แยกลอจิกตัดสินใจออกจากฮาร์ดแวร์" กับ "Hysteresis ใช้สองเกณฑ์" และ <code>aiot-s12-01-state-machine</code></span></div>
<div class="card" style="background:#bf360c"><b>a4 FreeRTOS: บอร์ดมีหลายงานเดินพร้อมกันอยู่แล้ว</b>เฟิร์มแวร์ของ Eva Kit มีงานอะไรเดินอยู่ โปรแกรม Python ของเราเป็นอีกงานหนึ่ง และลูปหลาย timer ที่ผลัดกันทำต่างจากตัวจัดตารางของ FreeRTOS อย่างไร<span class="where">อ่านที่ สไลด์ "สะพานไป FreeRTOS" และท่าที่ 1 กับท่าที่ 2 ใน <code>aiot-s01-07-ticks-and-beat</code></span></div>
<div class="card" style="background:#455a64"><b>a5 ค่าเฉลี่ยกับค่าทันที: AQI ของไทยคิดจาก PM2.5 อย่างไร</b>ทำไมดัชนีคุณภาพอากาศของไทยใช้ PM2.5 เฉลี่ย 24 ชั่วโมงแทนค่าทันที ห้าระดับแบ่งที่ค่าไหน และค่าเฉลี่ยยาวทำให้เตือนช้าลงเท่าไร<span class="where">อ่านที่ สไลด์ "ความสามารถเพิ่มเติม C: เตือนฝุ่น PM2.5", <code>examples/s03_pm25_alert.py</code> และ <code>hmi-environment-air-quality</code></span></div>
</div>

<div class="tip"><b>เล่า 3 เรื่อง</b> ① มันคืออะไร ② มีประโยชน์อย่างไร ③ เทคนิคง่าย ๆ ที่ช่วยให้เข้าใจ เช่น เปรียบเทียบกับของใกล้ตัว<br>ห้ามมีรหัส Wi-Fi รหัสผ่าน หรือข้อมูลส่วนตัวของคนอื่น <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/clips/README_th.md" target="_blank">อ่านกติกาเต็ม</a></div>

---

<!-- clip:end -->

<!-- video:IvU8m_30iK0 -->
## การบ้าน ดูวิดีโอ: What is Switch Bounce and How to Debounce – ATM | Digi-Key Electronics

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/IvU8m_30iK0" title="What is Switch Bounce and How to Debounce – ATM | Digi-Key Electronics" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>What is Switch Bounce and How to Debounce – ATM | Digi-Key Electronics</b><br>ช่อง DigiKey · ราว 3 นาที<br><a href="https://www.youtube.com/watch?v=IvU8m_30iK0" target="_blank" rel="noopener">youtube.com/watch?v=IvU8m_30iK0</a></p>
<p><b>ดูอะไร:</b> ดูกราฟตอนกดปุ่มครั้งเดียว แต่สัญญาณเด้งขึ้นลงหลายรอบ</p>
<p><b>ดูแล้วตอบ:</b> ถ้าไม่ debounce ปุ่มบน Eva Kit กดครั้งเดียวอาจถูกนับเป็นกี่ครั้ง และจะกระทบงานเราอย่างไร</p>
</div>
</div>

---

<!-- /video:IvU8m_30iK0 -->

<!-- video:GYd6gmAnNn4 -->
## การบ้าน ดูวิดีโอ: Temperature hysteresis

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/GYd6gmAnNn4" title="Temperature hysteresis" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>Temperature hysteresis</b><br>ช่อง Texas Instruments · ราว 7 นาที<br><a href="https://www.youtube.com/watch?v=GYd6gmAnNn4" target="_blank" rel="noopener">youtube.com/watch?v=GYd6gmAnNn4</a></p>
<p><b>ดูอะไร:</b> สังเกตว่าเกณฑ์เปิดกับเกณฑ์ปิดแยกกัน เพื่อไม่ให้สถานะสลับไปมาตอนค่าอยู่ใกล้เส้น</p>
<p><b>ดูแล้วตอบ:</b> ถ้าตั้งเตือนที่ค่าเดียวพอดี แล้วค่าลูกบิดสั่นอยู่แถวนั้น จะเกิดอะไรกับข้อความที่ส่งออกไป</p>
</div>
</div>

---

<!-- /video:GYd6gmAnNn4 -->

<!-- video:oq1fLK5vn-g -->
## การบ้าน ดูวิดีโอ: Why MicroPython is a Game Changer for Embedded Engineers

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/oq1fLK5vn-g" title="Why MicroPython is a Game Changer for Embedded Engineers" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>Why MicroPython is a Game Changer for Embedded Engineers</b><br>ช่อง SparkFun Electronics · ราว 8 นาที<br><a href="https://www.youtube.com/watch?v=oq1fLK5vn-g" target="_blank" rel="noopener">youtube.com/watch?v=oq1fLK5vn-g</a></p>
<p><b>ดูอะไร:</b> ดูว่า MicroPython ให้ลองโค้ดสดบนบอร์ดได้ทันที ไม่ต้องคอมไพล์ใหม่ทุกครั้ง</p>
<p><b>ดูแล้วตอบ:</b> งานอ่านเซนเซอร์วันนี้ ส่วนไหนที่ลองใน REPL ก่อนจะช่วยให้เราหาเกณฑ์ได้เร็วขึ้น</p>
</div>
</div>

---

<!-- /video:oq1fLK5vn-g -->

## สรุปท้ายคาบ (5 นาที)

<div class="cols">
<div>

```
s03 | กิจกรรม _ | มั่นใจ _/5 | ติด: ___ | ต่อไป: ___
```

**กฎหนึ่งบรรทัดของวันนี้**

<ul class="anim-in">
<li>นับ <b>ขอบ</b> ไม่นับระดับ</li>
<li>ลูกบิดใช้ <b>deadband</b> และยึดปลาย 0 กับ 100</li>
<li>ถาม <b>ถึงเวลาหรือยัง</b> ไม่ใช่หลับรอ · ใช้ <code>ticks_diff</code></li>
<li>เกณฑ์มาจาก <b>ห้องเงียบของโต๊ะเรา</b></li>
<li><b>ลอจิกตัดสินใจ</b> ไม่แตะฮาร์ดแวร์ · สองเกณฑ์ (hysteresis)</li>
</ul>

</div>
<div class="c40">

<div class="goal">

**ก่อนคาบ 4**
- ส่งคลิปสัปดาห์ที่ 3 ที่ space.bentoedge.com
- สัมภาษณ์คนหน้างาน
- ลองเปิด [`hmi-ai-cough-monitor`](https://ide.bentoedge.com/?example=hmi-ai-cough-monitor) ใน BENTO Emulator

</div>

<div class="shot"><img src="img/ex/hmi-ai-cough-monitor.webp" alt="จอเฝ้าเสียงไอ ผลของโมเดลในบอร์ด" style="max-height:190px"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=hmi-ai-cough-monitor" target="_blank">hmi-ai-cough-monitor</a> (คาบ 4)</div>

</div>
</div>

---

<!-- _class: sec -->

# เจอกันคาบ 4

<div class="lead">คาบหน้า: Edge AI บน Eva Kit โมเดลเสียงและท่าทางในบอร์ด ที่ตอบได้ว่า "ไม่แน่ใจ"</div>
