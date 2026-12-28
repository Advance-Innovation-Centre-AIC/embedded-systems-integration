---
marp: true
theme: default
paginate: true
transition: fade
header: "ชุดเก่า ไม่ใช้อ้างอิง · [สไลด์ชุดปัจจุบัน](v2-s03.html) · [หน้าหลักคอร์ส](../index.html#s03)"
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
.ifnot { background:#fff3e0; border-left:6px solid #ef6c00; border-radius:8px; padding:.2em .7em; margin:.3em 0; font-size:.74em; color:#5d4037; }
</style>

<!-- _class: cover -->
<!-- _paginate: false -->

![bg right:42% contain](img/ex/aiot-s05-03-pot-setpoint-deadband.webp)

# คาบ 03 Eva Kit รู้สึกได้

## อ่าน ตัดสิน ลงมือ ในลูปเดียวที่ทำหลายงานต่างรอบเวลา

> **ในลูปห้ามมี `sleep` ยาว** หลับ 5 วินาที ก็ไม่เห็นปุ่มเลย 5 วินาที

Embedded Systems Integration คาบ 3 / 15

---

<style scoped>table{font-size:.58em} .tip,.no{font-size:.72em}</style>

## วันนี้ทำอะไร

![bg right:36% contain](img/dots/s03/p02-send5s.webp)

<p style="font-size:.8em;margin:.1em 0"><b>ทำไม:</b> ทีมหนึ่งเขียน <code>time.sleep(5)</code> เพื่อส่งค่าทุก 5 วินาที วันสาธิตกดหยุดปั๊มแล้วบางครั้งเงียบ เพราะตลอด 5 วินาทีนั้นโปรแกรมไม่ได้ดูปุ่มเลย วันนี้เราเขียนลูปที่ <b>อ่าน → ตัดสิน → ลงมือ</b> โดยไม่หลับยาว</p>

<div class="credit">ภาพจาก BENTO Emulator aiot-s10-05-send-every-5s-still-listen ลูปที่ส่งทุก 5 วินาทีแต่ยังรับการกด</div>

<div class="warn" style="font-size:.7em"><b>บน Eva ปุ่มนี้คือ USER BTN 1 (SW2)</b> อย่ากด SW1 = RESET</div>
<!-- dense-ok: board safety note -->

---

<style scoped>table{font-size:.58em} .tip,.no{font-size:.72em}</style>

## วันนี้ทำอะไร (ต่อ)

![bg right:20% contain](img/dots/s03/p03-fieldwatch.webp)

<!-- dense-ok: ตารางเดียว 5 แถวของกิจกรรมทั้งคาบ -->

| ภาพ | ทำอะไร (ตัวอย่างที่ใช้) | ควรเห็น | ใช้จริงตรงไหน |
|---|---|---|---|
| <img src="img/ex/aiot-s01-11-lights-and-a-button.webp" alt="จอไฟจริงกับปุ่มจริง" style="height:40px;width:auto;max-width:none;filter:none"> | **1 กดปุ่มแล้วนับ ให้ไฟตามทุกครั้งที่กด** `aiot-s01-11-lights-and-a-button` | กดค้างครั้งเดียว ตัวนับขึ้น 1 | ปุ่มเรียกลิฟต์ นับ "กี่ครั้ง" ไม่ใช่ "นานแค่ไหน" |
| <img src="img/ex/aiot-s05-01-capsense-dimmer.webp" alt="จอแถบสัมผัสหรี่ไฟ" style="height:40px;width:auto;max-width:none;filter:none"> | **2 จอสั่งของจริง และของจริงขึ้นจอ** `aiot-lvgl-sec2-eva-ex06-hw-led-control` `aiot-lvgl-sec2-eva-ex07-hw-button-status` `aiot-lvgl-sec2-eva-ex11-capsense-hardware` | แตะ ON บนจอ ไฟจริงติด กดปุ่มจริง ป้ายบนจอเปลี่ยน | ปุ่มบนจอสั่งไฟหน้าเครื่อง ไฟสถานะบนจอตามปุ่มจริง |
| <img src="img/ex/aiot-s08-02-mic-sound-level-meter.webp" alt="จอเครื่องวัดเสียง" style="height:40px;width:auto;max-width:none;filter:none"> | **3 วัดเสียงห้อง และจับเวลาลูปที่เดินช้า** `aiot-s08-02-mic-sound-level-meter` `aiot-s01-07-ticks-and-beat` | ป้าย ห้องเงียบ / มีเสียง ช้าสะสมโตทุกรอบ | เครื่องวัดเสียงโรงงาน ปุ่มหยุดฉุกเฉินที่ลูปหลับจนไม่ตอบ |
| <img src="img/ex/aiot-s12-01-state-machine.webp" alt="จอเครื่องสถานะสามสถานะ" style="height:40px;width:auto;max-width:none;filter:none"> | **4 กดปุ่มระหว่างลูปส่งข้อมูล และจัดสถานะ 3 ระดับ** `aiot-s10-05-send-every-5s-still-listen` `aiot-s12-01-state-machine` ต่อยอดภารกิจ Scene `room_hot` | กดทุกครั้งถูกนับ ป้ายเปลี่ยน OK → WARN → ALERT | ป้ายเตือนเหลือง/แดงของห้องเซิร์ฟเวอร์ |
| <img src="img/course/s02-field-watch-screen.webp" alt="จอเฝ้าเครื่องด้วยเสียง" style="height:40px;width:auto;max-width:none;filter:none"> | **งานรวม ประกอบอุปกรณ์ที่ฟังเสียงเครื่อง ตัดสิน เตือน และรอรับทราบ** `s03_field_watch.py` (ไฟล์ของคอร์ส) | ปกติ → เฝ้าดู → เตือน! กดรับทราบแล้วไฟนิ่ง | เฝ้าเสียงมอเตอร์หรือปั๊มตอนไม่มีคนอยู่ |

---

<style scoped>table{font-size:.58em} .tip,.no{font-size:.72em}</style>

## วันนี้ทำอะไร (ต่อ 2)

![bg right:24% contain](img/dots/s03/p04-ticks.webp)

<div class="timeline">
<div style="flex:10;background:#546e7a"><b>0:00</b>คลิปเพื่อน 2 คลิป</div>
<div style="flex:35;background:#8e24aa"><b>0:10</b>กิจกรรม 0<br>จอแย่ vs จอดี</div>
<div style="flex:80;background:#2e7d32"><b>0:45</b>ลงมือ<br>กิจกรรม 1 → 4</div>
<div style="flex:10;background:#ff9f1c"><b>2:05</b>พัก</div>
<div style="flex:30;background:#c62828"><b>2:15</b>งานรวม<br>อุปกรณ์ภาคสนาม</div>
<div style="flex:15;background:#37474f"><b>2:45</b>ด่านของคาบ<br>สรุป</div>
</div>

<div class="tip"><b>ต้นคาบ:</b> <a href="#6">กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene</a> · <b>ทำมาก่อนคาบ:</b> <a href="#134">ลองเล่น 1–3</a> ด้วย Emulator ยังไม่ได้ทำ: ทำต่อหลังกิจกรรม 0 ก่อนกิจกรรม 1</div>

<div class="no">ทุกขั้นทำบนบอร์ดได้ กด <b>Program to Device</b> บอร์ดมีปัญหา: <b>Run on Emulator</b> แล้วใช้แผง <b>HW</b> ติดแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย</div>

<div class="credit">ภาพจาก BENTO Emulator เรื่องปั๊มมาจากหัวไฟล์ <a href="https://ide.bentoedge.com/?example=aiot-s10-05-send-every-5s-still-listen" target="_blank">aiot-s10-05-send-every-5s-still-listen</a> ใบงาน sessions/s03-eva-sense/README.md</div>

---

## คำศัพท์ 5 คำ ของวันนี้

<div class="tiles anim-in" style="grid-template-columns:repeat(5,1fr)">
<div class="tile"><img src="img/dots/s03/p05-userbtn.webp" alt="ปุ่ม USER BTN 1 ในแผง HW"><b class="t">ขอบ (edge)</b>ตอนที่ปุ่มเพิ่งเปลี่ยนจากปล่อยเป็นกด นับครั้งจากตรงนี้ ไม่นับทุกรอบที่กดอยู่</div>
<div class="tile"><img src="img/ex/aiot-s05-03-pot-setpoint-deadband.webp" alt="เส้นค่าดิบกับเส้นขั้นบันได"><b class="t">deadband</b>ค่าขยับน้อยกว่าช่วงนี้ถือว่าไม่ขยับ จึงไม่ต้องส่งค่าใหม่</div>
<div class="tile"><img src="img/ex/aiot-s10-05-send-every-5s-still-listen.webp" alt="จอลูปเดียวสอง timer"><b class="t">timer ในลูป</b>ทุกรอบถามด้วย <code>ticks_diff</code> ว่าถึงนัดหรือยัง ไม่หลับรอ</div>
<div class="tile"><img src="img/steps/s03/s03-ex06-led.webp" alt="จอ ex06 ปุ่ม ON OFF และแถบเลื่อน"><b class="t">event</b>สิ่งที่เกิดบนจอ เช่น แตะปุ่ม เลื่อนแถบ โปรแกรมอ่านจาก <code>ui.poll()</code></div>
<div class="tile"><img src="img/course/s02-field-watch.webp" alt="จอเฝ้าเครื่องด้วยเสียง เกณฑ์สองค่า"><b class="t">hysteresis</b>เกณฑ์เปิดกับเกณฑ์ปิดแยกกัน ค่าแกว่งใกล้เส้นแล้วสถานะไม่สลับรัว</div>
</div>

<div class="tip">เจอคำเหล่านี้ในลองเล่น (ทำก่อนคาบ) และกิจกรรม ถ้าลืมความหมาย กลับมาดูหน้านี้</div>

<div class="dots">

A `gpio.button(0)` → ปุ่ม <b>USER BTN 1</b> ในแผง HW บางจอเรียก SW2 หรือ USER Button 1 คือปุ่มเดียวกัน (ภาพ A ในช่อง ขอบ)

</div>

<div class="coach">โค้ช: ตรวจชื่อในแผง HW ของ Emulator จริงก่อนเริ่มคาบ (ชื่อไฟและแผ่นสัมผัส) แล้วบอกห้องตามที่เห็นบนจอวันนั้น</div>

---

<!-- _class: sec -->
<div class="when">0:10 กิจกรรม 0 (ในห้อง)</div>

# กิจกรรม 0: ต่อบอร์ดจริงเข้า Scene

<div class="lead"><b>ทำไมเริ่มที่นี่:</b> บอร์ดอยู่ที่ห้องเรียน จึงทำตอนต้นคาบในห้อง<br>
<b>สำเร็จเมื่อ:</b> การ์ดบอร์ดของฉันใน Scene ค่าเปลี่ยนตามมือ<br>
<b>ที่บ้านต้องทำมาแล้ว:</b> <a href="#134" style="color:#fff">ลองเล่น 1–3</a> ด้วย Emulator · ยังไม่ได้ทำ: ทำต่อหลังกิจกรรม 0 ก่อนกิจกรรม 1<br>
มี <b>Eva Kit</b>: หน้าถัดไป · มี <b>reTerminal</b>: <a href="#27" style="color:#fff">หน้า 27</a></div>
<div style="text-align:center;margin-top:8px"><img src="img/steps9/hw/card.webp" alt="การ์ดบอร์ดใน Scene มีค่าขึ้น" style="max-height:170px;height:170px"></div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene ก่อนเริ่ม: โหลด 2 อย่าง

<div class="tip" style="font-size:.7em"><b>สำหรับ Eva Kit (ลองแล้วจริง)</b> ภารกิจยังตัดสินบน Emulator ปุ่ม <b>จับคู่ BENTO IDE</b> ช่วยเฉพาะ Emulator ไม่ใช่บอร์ดจริง โน้ตบุ๊กกับบอร์ดอยู่ Wi-Fi เดียวกัน (บอร์ดยังไม่เคยต่อ Wi-Fi ดู <a href="esi-s05.html">คาบ 5</a>) · มี reTerminal ใช้ขั้นใน <a href="esi-s10.html">คาบ 10</a></div>

<div class="play" style="grid-template-columns:1fr 1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/rbp-1.webp" alt="เลข 1 ชื่อไฟล์ esi-board-live.bentoscene บนหน้า GitHub" style="max-height:170px"></div>
<ol class="steps" style="counter-reset:st 0"><li><span>ใน <b>Chrome</b> กดลิงก์ <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/esi-board-live.bentoscene" target="_blank"><b>ไฟล์ Scene</b></a></span></li></ol>
<div style="font-size:.4em;line-height:1.3;word-break:break-all;color:#555;margin:.1em 0">https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/esi-board-live.bentoscene</div>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rbp-2.webp" alt="เลข 2 ใต้ปุ่ม Download raw file" style="max-height:170px"></div>
<ol class="steps" style="counter-reset:st 1"><li><span>ใน <b>Chrome</b> หน้า GitHub กดปุ่ม <b>Download raw file</b> (ลูกศรลง ขวาสุด)</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rbp-3.webp" alt="เลข 3 หน้าต่างตัวอย่าง Eva Kit ส่งค่าจริงขึ้น BENTO Scene" style="max-height:230px"></div>
<ol class="steps" style="counter-reset:st 2"><li><span>ใน <b>Chrome</b> กดลิงก์ <a href="https://ide.bentoedge.com/?example=esi-eva-board-to-scene&board=ifx.psoc_edge_e84.eval_epc2" target="_blank"><b>โปรแกรม Eva</b></a> (รอโหลดราว 15 วินาที)</span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> ไฟล์ <code>esi-board-live.bentoscene</code> (ราว 17 KB) อยู่ใน Downloads และแท็บ BENTO IDE เปิดหน้าต่างตัวอย่างค้างไว้ (ถ้ามีหน้าข้อตกลง กดยอมรับก่อน)</div></div>
<div class="credit">ภาพจาก BENTO IDE และ GitHub ถ่ายจริง กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene ก: เปิดระบบ แล้วแชร์ในเครือข่าย


<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/rb-open.webp" alt="เลข 1 เมนู เปิด… ใต้ปุ่ม ไฟล์" style="max-height:220px"></div>
<ol class="steps" style="counter-reset:st 0"><li><span>ใน <b>BENTO Scene</b> กด <b>⌘O</b> (Windows: <b>Ctrl+O</b>) หรือเมนู <b>ไฟล์</b> › <b>เปิด…</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-02.webp" alt="เลข 2 ปุ่ม Open" style="max-height:220px"></div>
<ol class="steps" style="counter-reset:st 1"><li><span>ใน <b>BENTO Scene</b> หน้าต่างเลือกไฟล์ โฟลเดอร์ <b>Downloads</b> เลือก <code>esi-board-live.bentoscene</code> กด <b>Open</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> ระบบชื่อ บอร์ดจริงในซีน มีชิ้น Eva Kit และ reTerminal</div></div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene ก: เปิดระบบ แล้วแชร์ในเครือข่าย (ต่อ)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-03.webp" alt="เลข 3 ลิงก์ ตั้งค่าความปลอดภัย" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 2"><li><span>ใน <b>BENTO Scene</b> แผงซ้าย กล่องเหลือง กด <b>ตั้งค่าความปลอดภัย</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-04.webp" alt="เลข 4 แท็บ เครือข่าย" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 3"><li><span>ใน <b>BENTO Scene</b> หน้าตั้งค่า รายการซ้าย กด <b>เครือข่าย</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> หน้า ความปลอดภัย แล้วหน้า เครือข่าย</div></div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene ก: เปิดระบบ แล้วแชร์ในเครือข่าย (ต่อ 2)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-05.webp" alt="เลข 5 ตัวเลือก ทุกเครื่องในเครือข่าย" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 4"><li><span>ใน <b>BENTO Scene</b> หน้าตั้งค่า เลื่อนลง เลือก <b>ทุกเครื่องในเครือข่าย</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-06.webp" alt="เลข 6 ปุ่มบันทึกและเริ่มใหม่" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 5"><li><span>ใน <b>BENTO Scene</b> หน้าตั้งค่า กด <b>บันทึกและเริ่มโบรกเกอร์กับ PLC ใหม่</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> ตัวเลือก ทุกเครื่องในเครือข่าย ถูกเลือก แล้วมีกล่องให้ตั้งรหัสลับ</div></div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene ก: เปิดระบบ แล้วแชร์ในเครือข่าย (ต่อ 3)

<div class="play" style="grid-template-columns:1fr 1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-07.webp" alt="เลข 7 ช่องรหัสลับ" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 6"><li><span>ใน <b>BENTO Scene</b> กล่องกลางจอ ช่อง <b>รหัสลับ</b> พิมพ์รหัสลับของเรา (12 ตัวขึ้นไป)</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-08.webp" alt="เลข 8 ช่องพิมพ์ซ้ำ" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 7"><li><span>ใน <b>BENTO Scene</b> ช่อง <b>พิมพ์ซ้ำ</b> พิมพ์รหัสเดิมอีกครั้ง</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-09.webp" alt="เลข 9 ปุ่ม ตั้งรหัสลับและล็อกเลย" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 8"><li><span>ใน <b>BENTO Scene</b> กล่องเดียวกัน กด <b>ตั้งรหัสลับและล็อกเลย</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> กล่อง แชร์ในเครือข่ายนี้เลยไหม</div></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.4 (ภาพ 9 จากการลองจริงบน Eva Kit) กล่องดำ = ข้อมูลที่ปิดไว้</div>

<div class="tip" style="font-size:.64em"><b>จากนี้ Emulator ต้องจับคู่ BENTO IDE ก่อน</b> · BENTO IDE จำการจับคู่ครั้งล่าสุดเท่านั้น เปลี่ยนไปใช้อีกระบบ หรือกลับมาจากระบบอื่นที่จับคู่ไว้ ให้จับคู่ใหม่ (เมื่อ Scene ไม่รับ ทำหน้า <a href="esi-s02.html#45">ถ้า Scene ไม่รับ Emulator</a> ของคาบ 2)</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene ก: เปิดระบบ แล้วแชร์ในเครือข่าย (ต่อ 4)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-10.webp" alt="เลข 10 ปุ่ม แชร์ตอนนี้" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 9"><li><span>ใน <b>BENTO Scene</b> กล่องกลางจอ กด <b>แชร์ตอนนี้</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-11.webp" alt="เลข 11 ปุ่มปิดหน้าตั้งค่า" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 10"><li><span>ใน <b>BENTO Scene</b> หน้าตั้งค่า มุมขวาบน กด <b>×</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> แถบบนขึ้น แชร์แล้ว · เฉพาะที่จับคู่</div></div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene ข: จับคู่บอร์ด

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-12.webp" alt="เลข 12 ป้าย แชร์แล้ว" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 11"><li><span>ใน <b>BENTO Scene</b> แถบบน กด <b>แชร์แล้ว · เฉพาะที่จับคู่</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-13.webp" alt="เลข 13 ปุ่ม จับคู่บอร์ด" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 12"><li><span>ใน <b>BENTO Scene</b> กล่อง แชร์และจับคู่ กด <b>จับคู่บอร์ด</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> กล่อง จับคู่บอร์ด</div></div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene ข: จับคู่บอร์ด (ต่อ)

<div class="warn">บทบาท <b>เกตเวย์</b> ใช้ไม่ได้ Scene จะตัดการเชื่อมต่อบอร์ด</div>

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-14.webp" alt="เลข 14 ช่องชื่อบอร์ด" style="max-height:220px"></div>
<ol class="steps" style="counter-reset:st 13"><li><span>ใน <b>BENTO Scene</b> ช่อง <b>ชื่อบอร์ด</b> พิมพ์ <code>bento-eva-board</code> (ต้องตรงกับ <code>CLIENT</code> ในโปรแกรม)</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-15.webp" alt="เลข 15 ช่องบทบาทเลือกผู้ควบคุม" style="max-height:220px"></div>
<ol class="steps" style="counter-reset:st 14"><li><span>ใน <b>BENTO Scene</b> ช่อง <b>บทบาท</b> เลือก <b>ผู้ควบคุม (สั่งงานได้)</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> ชื่อ bento-eva-board บทบาท ผู้ควบคุม</div></div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene ข: จับคู่บอร์ด (ต่อ 2)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-16.webp" alt="เลข 16 ช่องติ๊กหัวข้อของบอร์ด" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 15"><li><span>ใน <b>BENTO Scene</b> กรอบหัวข้อ ติ๊ก <code>esi/eva1/state</code></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-17.webp" alt="เลข 17 ปุ่ม สร้างรหัส" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 16"><li><span>ใน <b>BENTO Scene</b> มุมล่างของกล่อง กด <b>สร้างรหัส</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> รหัสใช้ครั้งเดียว กับเวลานับถอยหลัง 10 นาที ห้ามถ่ายหรือส่งต่อรหัส</div></div>
<div class="ifnot" style="font-size:.72em"><b>ถ้าไม่เห็นแบบนี้:</b> หน้าต่างรหัสปิดก่อนพิมพ์รหัสในข้อ 28 เสร็จ (รุ่น 0.7.4 ปิดเมื่อคลิกนอกหน้าต่าง) ให้ทำข้อ 12–17 ใหม่ (กด จับคู่บอร์ด › สร้างรหัส)</div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene ค: เปิดโปรแกรมใน BENTO IDE

<div class="tip" style="font-size:.72em">ค้นใน <b>Examples</b> แล้วขึ้น 0 examples แปลว่าเลือกบอร์ดอื่นอยู่ ใช้ลิงก์ในก่อนเริ่มจะเปิดได้เลย</div>

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/rbi-18.webp" alt="เลข 18 ปุ่ม Open in Python" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 17"><li><span>ใน <b>BENTO IDE</b> แท็บจากก่อนเริ่ม ข้อ 3 มุมล่างของกล่องตัวอย่าง กด <b>Open in Python</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rbi-19.webp" alt="เลข 19 ปุ่ม Welcome บนแถบบน" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 18"><li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Welcome</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> โค้ดเปิดแล้ว แล้วหน้าเลือกบอร์ดขึ้นมา</div></div>
<div class="play" style="display:block"><div class="ifnot" style="font-size:.6em">ถ้าขึ้นกล่อง <b>Replace the code in the editor?</b> กดปุ่มสีม่วง <b>Open …</b> <img src="img/steps9/s02/replace-box.webp" alt="กล่องถามว่าจะแทนโค้ดในช่องไหม ปุ่มสีม่วง Open" style="height:60px;width:auto;vertical-align:middle"></div></div>
<div class="credit">ภาพจาก BENTO IDE และ GitHub ถ่ายจริง กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene ค: เปิดโปรแกรมใน BENTO IDE (ต่อ)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/rbi-20.webp" alt="เลข 20 การ์ด PSoC Edge Eval Kit" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 19"><li><span>ใน <b>BENTO IDE</b> หน้าเลือกบอร์ด กดการ์ด <b>PSoC Edge Eval Kit</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rbi-21.webp" alt="เลข 21 ปุ่มปิดหน้าเลือกบอร์ด" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 20"><li><span>ใน <b>BENTO IDE</b> หน้าเดียวกัน มุมขวาบน กด <b>×</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> การ์ด Eval Kit มีกรอบม่วง แล้วหน้าเลือกบอร์ดปิด</div></div>
<div class="credit">ภาพจาก BENTO IDE และ GitHub ถ่ายจริง กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene ค: เปิดโปรแกรมใน BENTO IDE (ต่อ 2)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/rbi-22.webp" alt="เลข 22 ชื่อบอร์ดมุมล่างซ้าย PSoC Edge Eval Kit" style="max-height:250px"></div>
<ol class="steps" style="counter-reset:st 21"><li><span>ใน <b>BENTO IDE</b> ดูมุมล่างซ้าย ต้องเป็น <b>PSoC Edge Eval Kit</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rbi-23.webp" alt="เลข 23 บรรทัดแรกของโค้ด SCENE_IP" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 22"><li><span>ใน <b>BENTO IDE</b> ดูช่องโค้ด บรรทัด 1 ต้องเป็น <code>SCENE_IP = ""</code></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> บอร์ดเป็น Eva Kit และโค้ดตัวอย่างยังอยู่ครบ</div></div>
<div class="credit">ภาพจาก BENTO IDE และ GitHub ถ่ายจริง กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene ง: บอร์ดใส่รหัส

<div class="boardcheck" style="background:#fff3e0;border-left:6px solid #ef6c00;border-radius:6px;padding:.1em .5em;margin:.1em 0;font-size:.6em"><b>เช็กก่อนต่อ:</b> จอบอร์ด › BENTO Playground ยังมีโปรแกรมเก่า? ลบก่อน (ถังขยะ › Tap again)</div>

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-24.webp" alt="เลข 24 ปุ่ม Connect" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 23"><li><span>ใน <b>BENTO IDE</b> เสียบสาย USB แล้วกด <b>Connect</b> มุมขวาบน</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-25.webp" alt="เลข 25 รายการ KitProg3" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 24"><li><span>ใน <b>BENTO IDE</b> หน้าต่างของเบราว์เซอร์ เลือก <b>KitProg3 CMSIS-DAP</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> รายการพอร์ตมี KitProg3 ถูกเลือก</div></div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene ง: บอร์ดใส่รหัส (ต่อ)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-26.webp" alt="เลข 26 ปุ่ม Connect ในหน้าต่าง" style="max-height:260px"></div>
<ol class="steps" style="counter-reset:st 25"><li><span>ใน <b>BENTO IDE</b> หน้าต่างเดียวกัน กด <b>Connect</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-27.webp" alt="เลข 27 ช่องพิมพ์คำสั่ง import mqtt" style="max-height:260px"></div>
<ol class="steps" style="counter-reset:st 26"><li><span>ใน <b>BENTO IDE</b> ช่องใต้ TERMINAL พิมพ์บรรทัดในกล่องโค้ด แล้ว Enter</span></li></ol>
<pre style="font-size:1.05em;line-height:1.45;margin:.25em 0;padding:.45em .9em"><code>import mqtt</code></pre>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> TERMINAL ขึ้น <code>Connected to PSoC Edge E84</code> (ยังไม่ขึ้น อย่าเพิ่งทำข้อ 28)</div></div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene ง: บอร์ดใส่รหัส (ต่อ 2)

<pre style="font-size:1.05em;line-height:1.45;margin:.25em 0;padding:.45em .9em"><code>mqtt.pair("รหัสจากข้อ 17", "IP เครื่อง Scene")</code></pre>
<div style="display:grid;grid-template-columns:1.2fr 1fr;gap:12px;margin:.15em 0;align-items:start">
<figure style="margin:0;text-align:center"><img src="img/steps9/pair/a-code.webp" alt="A รหัส 9 ตัวในกล่อง จับคู่บอร์ด ของ Scene ปิดทึบ" style="max-height:118px"><figcaption style="font-size:.6em"><b>A</b> = รหัส 9 ตัวนี้ → ใส่แทน <b>รหัสจากข้อ 17</b> (พิมพ์เอง)</figcaption></figure>
<figure style="margin:0;text-align:center"><img src="img/steps9/pair/b-ip.webp" alt="B ช่อง IP เครื่องนี้ ในแผง ต่อบอร์ด ปิดทึบ" style="max-height:118px"><figcaption style="font-size:.6em"><b>B</b> = ใส่แทน <b>IP เครื่อง Scene</b></figcaption></figure>
</div>

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-28.webp" alt="เลข 28 ช่องพิมพ์คำสั่ง mqtt.pair ปิดรหัสและ IP" style="max-height:100px"></div>
<ol class="steps" style="counter-reset:st 27"><li><span>ใน <b>BENTO IDE</b> ช่องเดิม พิมพ์บรรทัดในกล่องโค้ด แล้ว Enter</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-pair-result.webp" alt="TERMINAL ขึ้น PAIR paired as bento-eva-board ปิด IP และรหัส" style="max-height:100px"></div>
<div class="see" style="font-size:.66em"><b>ควรเห็น</b> Scene ขึ้นกล่อง บอร์ดขอเข้าร่วม ภายใน 2 นาที หลังข้อ 29 TERMINAL ขึ้น <code>[PAIR] paired as 'bento-eva-board'</code></div>
</div>
</div>
<div class="ifnot" style="font-size:.64em"><b>ถ้าเห็นแบบนี้:</b> ถ้า TERMINAL ขึ้น <code>[REPL→Emulator] ไม่ได้เชื่อมต่อบอร์ด</code> หรือ <code>no attribute 'pair'</code> = ยังไม่ได้ต่อบอร์ด ทำข้อ 24–26 (Connect → KitProg3) จนเห็น <code>Connected to PSoC Edge E84</code> แล้วทำข้อ 27–28 ใหม่ เกิน 10 นาทีแล้ว ให้สร้างรหัสใหม่ใน Scene ก่อน · <b>เช็กก่อนต่อ:</b> จอบอร์ด › BENTO Playground ยังมีโปรแกรมเก่า? ลบก่อน (ถังขยะ › Tap again) · <b>Wi-Fi บล็อก → ใช้โบรกเกอร์ภายนอก (ดูคาบ 3 หน้า 34–37)</b></div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene ง: บอร์ดใส่รหัส (ต่อ 3)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-29.webp" alt="เลข 29 ปุ่ม รับบอร์ดนี้" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 28"><li><span>ใน <b>BENTO Scene</b> กล่อง บอร์ดขอเข้าร่วม ตรวจชื่อ แล้วกด <b>รับบอร์ดนี้</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-30.webp" alt="เลข 30 ปุ่ม เสร็จ" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 29"><li><span>ใน <b>BENTO Scene</b> กล่องรหัส กด <b>เสร็จ</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> กล่องปิด บอร์ดอยู่ในรายการบอร์ดของแผง ต่อบอร์ด</div></div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้ · การ์ดรับบอร์ดถ่ายจาก BENTO Scene 0.9.4 กับบอร์ดจำลอง</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene จ: ใส่ 5 บรรทัด แล้วส่งลงบอร์ด

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-31.webp" alt="เลข 31 ไอคอนคัดลอก 5 บรรทัด" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 30"><li><span>ใน <b>BENTO Scene</b> แผง <b>ต่อบอร์ด</b> กดไอคอนคัดลอกของกล่อง 5 บรรทัด (ไม่เห็นกล่อง ให้กาง <b>▸ วิธีต่อบอร์ดใหม่</b>)</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-32.webp" alt="เลข 32 บรรทัด 1 ถึง 6 ที่เลือก" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 31"><li><span>ใน <b>BENTO IDE</b> ช่องโค้ด ลากเลือกบรรทัด 1–6 ตั้งแต่ <code>SCENE_IP = ""</code> ถึง <code>PREFIX = "esi/"</code></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> บรรทัด 1–6 ถูกเลือกครบ</div></div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้ ภาพข้อ 31 ใช้พอร์ต 18830 ของเครื่องทดลอง ของคุณมักเป็น 1883 ใช้ค่าจากเครื่องตัวเอง</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene จ: ใส่ 5 บรรทัด แล้วส่งลงบอร์ด (ต่อ)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-33.webp" alt="เลข 33 5 บรรทัดที่วางแล้ว" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 32"><li><span>ใน <b>BENTO IDE</b> วาง 5 บรรทัดที่คัดลอกในข้อ 31 ทับ ตรวจ: บรรทัด 1 ขึ้นต้น <code>BROKER =</code> และมี <code>PREFIX</code> บรรทัดเดียว</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-34.webp" alt="เลข 34 ปุ่ม Program to Device" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 33"><li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>Program to Device</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> IDE ถามเรื่อง Replace หรือเริ่มส่งทันที</div></div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene จ: ใส่ 5 บรรทัด แล้วส่งลงบอร์ด (ต่อ 2)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-35.webp" alt="เลข 35 ปุ่ม Replace" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 34"><li><span>ใน <b>BENTO IDE</b> กล่อง <b>Replace … on the board?</b> กด <b>Replace</b> (ขึ้นเมื่อบอร์ดมีโปรแกรมอยู่แล้ว ไม่ขึ้นก็ข้ามไปข้อ 36)</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-36.webp" alt="เลข 36 ปุ่ม OK ของ Upload Successful" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 35"><li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> กล่องปิด โปรแกรมรันบนบอร์ดแล้ว</div></div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene จ: ใส่ 5 บรรทัด แล้วส่งลงบอร์ด (ต่อ 3)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-37.webp" alt="เลข 37 ชิ้นบอร์ด Eva Kit ที่ค่าตามบอร์ด" style="max-height:220px"></div>
<ol class="steps" style="counter-reset:st 36"><li><span>ใน <b>BENTO Scene</b> ดูชิ้น <b>บอร์ด Eva Kit ของคุณ</b> แล้วเอียงบอร์ดจริง</span></li></ol>
</div>
<div>
<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> Scene ตัดการเชื่อมต่อ (ภาพล่าง) แปลว่าบทบาทหรือหัวข้อผิด จับคู่ใหม่ตั้งแต่ข้อ 13 โปรแกรมอื่น: ชื่อ = <code>CLIENT</code> และติ๊กหัวข้อที่โปรแกรมนั้นส่ง</div>

<div class="shot"><img src="img/steps/s10/rb-90.webp" alt="ข้อความของ Scene ว่าตัดการเชื่อมต่อบอร์ดเพราะส่งนอกสิทธิ์" style="max-height:90px"></div>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> บอร์ดในรายการมีจุดเขียว ค่าบนชิ้นเปลี่ยนตามบอร์ด (แผงซ้ายอาจยังขึ้น ต่อแล้ว รอค่าแรก ไม่ต้องรอ)</div></div>
<div class="tip" style="font-size:.66em"><b>ปุ่มและสัมผัสบนบอร์ด:</b> กดค้างไว้ 2–3 วินาที (บอร์ดส่งค่าวินาทีละครั้ง กดสั้นการ์ดอาจไม่ทันเห็น)</div>
<div class="play" style="display:block"><div class="ifnot" style="font-size:.6em"><b>ถ้าเห็นแบบนี้:</b> ชิ้นในฉากขึ้นออฟไลน์หลังราว 30 นาที = โปรแกรมหยุดเองตามที่ออกแบบ กดปุ่ม <b>RESET</b> บนบอร์ด (หรือ <b>Program to Device</b> อีกครั้ง)</div></div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

<div class="tip" style="font-size:.66em">เสร็จแล้วเลิกแชร์ Scene: ขั้นพร้อมภาพอยู่ใน <a href="esi-s09.html">คาบ 9</a></div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene: reTerminal: อ่านก่อนเริ่ม

<div class="ifnot"><b>ห้ามพิมพ์ใน TERMINAL — reTerminal ไม่รันบรรทัดที่พิมพ์ขณะโปรแกรมทำงาน และไม่ขึ้นข้อความเตือน</b></div>

<div class="play" style="grid-template-columns:1.15fr .85fr;gap:14px;align-items:start">
<div>
<div class="ifnot" style="font-size:.7em"><b>ถ้าเห็นแบบนี้:</b> พิมพ์หลัง <code>&gt;&gt;&gt;</code> ได้ แต่ไม่มีอะไรเกิดขึ้น = โปรแกรมกำลังรันอยู่</div>
<pre style="font-size:.7em;margin:.3em 0;padding:.5em .9em"><code>Restarted MicroPython to run main.py
&gt;&gt;&gt;</code></pre>

<div class="tip" style="font-size:.75em">ใน <b>BENTO Scene</b> ใช้ข้อ <b>1–17</b> ของบล็อกต่อบอร์ดจริง (Eva Kit) ข้างหน้า เปลี่ยน 2 อย่าง: ชื่อบอร์ด <code>bento-rt-board</code> และติ๊กหัวข้อ <code>esi/rt1/state</code> · บทบาท <b>ผู้ควบคุม</b> เหมือนเดิม · ค้างกล่องรหัสไว้ (รหัสใช้ได้ 10 นาที) แล้วทำข้อ 1–26 ในหน้าถัดไป ไม่ต้องต่อสาย USB</div>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rtn-pair.webp" alt="กล่องจับคู่บอร์ด ชื่อ bento-rt-board บทบาทผู้ควบคุม ติ๊ก esi/rt1/state" style="max-height:340px"></div>
</div>
</div>
<div class="credit">ภาพจาก BENTO Scene 0.7.4</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene: reTerminal ก่อนเริ่ม: โหลดไฟล์ Scene

<div class="tip" style="font-size:.7em">โหลดไฟล์นี้แล้ว (บล็อก Eva Kit) ข้ามหน้านี้ได้</div>

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/rbp-1.webp" alt="เลข 1 ชื่อไฟล์ esi-board-live.bentoscene บนหน้า GitHub" style="max-height:170px"></div>
<ol class="steps" style="counter-reset:st 0"><li><span>ใน <b>Chrome</b> กดลิงก์ <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/esi-board-live.bentoscene" target="_blank"><b>ไฟล์ Scene</b></a></span></li></ol>
<div style="font-size:.4em;line-height:1.3;word-break:break-all;color:#555;margin:.1em 0">https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/esi-board-live.bentoscene</div>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rbp-2.webp" alt="เลข 2 ใต้ปุ่ม Download raw file" style="max-height:170px"></div>
<ol class="steps" style="counter-reset:st 1"><li><span>ใน <b>Chrome</b> หน้า GitHub กดปุ่ม <b>Download raw file</b> (ลูกศรลง ขวาสุด)</span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see"><b>ควรเห็น</b> ไฟล์ <code>esi-board-live.bentoscene</code> (ราว 17 KB) อยู่ใน Downloads</div></div>
<div class="credit">ภาพจาก GitHub</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene: reTerminal (ต่อ 1)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/rtn-01.webp" alt="เลข 1 ภาพจุดที่ทำในข้อ 1" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 0"><li><span>ใน <b>BENTO IDE</b> หน้า <b>Welcome</b> กดการ์ด <b>BENTO RPi (reTerminal)</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rtn-02.webp" alt="เลข 2 ภาพจุดที่ทำในข้อ 2" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 1"><li><span>ใน <b>BENTO IDE</b> หน้า <b>Welcome</b> มุมขวาบน กด <b>×</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see" style="font-size:.66em"><b>ควรเห็น</b> หน้าเลือกบอร์ดปิดแล้ว IDE ขึ้นหน้า <b>Blocks</b> (ช่องโค้ดตอนนี้ยังพิมพ์ไม่ได้)</div></div>
<div class="play" style="display:block"><div class="ifnot" style="font-size:.62em"><b>ถ้าเห็นแบบนี้:</b> ไม่เห็นหน้า Welcome ตอนเริ่มข้อ 1: กดปุ่ม <b>Welcome</b> บนแถบบน</div></div>
<div class="credit">ภาพจากการลองจริงบน reTerminal กับ BENTO IDE และ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene: reTerminal (ต่อ 2)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/rtn-03.webp" alt="เลข 3 ภาพจุดที่ทำในข้อ 3" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 2"><li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Python</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rtn-04.webp" alt="เลข 4 ภาพจุดที่ทำในข้อ 4" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 3"><li><span>ใน <b>BENTO IDE</b> คลิกในช่องโค้ด (ไม่ใช่ TERMINAL) ใช้คีย์ Cmd+A (Windows: Ctrl+A)</span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see" style="font-size:.66em"><b>ควรเห็น</b> หัวช่องโค้ดขึ้น <b>MICROPYTHON</b> และ <b>Editable</b> โค้ดในช่องถูกเลือกทั้งหมด</div></div>
<div class="credit">ภาพจากการลองจริงบน reTerminal กับ BENTO IDE และ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene: reTerminal (ต่อ 3)

<div class="play" style="display:block"><ol class="steps" style="counter-reset:st 4"><li><span>ใน <b>BENTO IDE</b> ช่องโค้ด พิมพ์ 2 บรรทัดในกล่องโค้ดทับ</span></li></ol></div>
<pre style="font-size:1.05em;line-height:1.5;margin:.25em 0;padding:.5em .9em"><code>import mqtt
print(mqtt.pair("รหัสจากข้อ 17", "IP เครื่อง Scene"))</code></pre>
<div style="display:grid;grid-template-columns:1.2fr 1fr;gap:12px;margin:.15em 0;align-items:start">
<figure style="margin:0;text-align:center"><img src="img/steps9/pair/a-code.webp" alt="A รหัส 9 ตัวในกล่อง จับคู่บอร์ด ของ Scene ปิดทึบ" style="max-height:118px"><figcaption style="font-size:.6em"><b>A</b> = รหัส 9 ตัวนี้ → ใส่แทน <b>รหัสจากข้อ 17</b> (พิมพ์เอง)</figcaption></figure>
<figure style="margin:0;text-align:center"><img src="img/steps9/pair/b-ip.webp" alt="B ช่อง IP เครื่องนี้ ในแผง ต่อบอร์ด ปิดทึบ" style="max-height:118px"><figcaption style="font-size:.6em"><b>B</b> = ใส่แทน <b>IP เครื่อง Scene</b></figcaption></figure>
</div>
<div class="shot"><img src="img/steps9/s02/rtn-05.webp" alt="เลข 5 ภาพจุดที่ทำในข้อ 5" style="max-height:100px"></div>
<div class="play" style="display:block"><div class="see" style="font-size:.66em"><b>ควรเห็น</b> ช่องโค้ดเหลือ 2 บรรทัด มีรหัสและ IP ของคุณแทนข้อความไทย</div></div>
<div class="credit">ภาพจากการลองจริงบน reTerminal กับ BENTO IDE และ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene: reTerminal (ต่อ 4)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/rtn-06.webp" alt="เลข 6 ภาพจุดที่ทำในข้อ 6" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 5"><li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>Program to Device</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rtn-07.webp" alt="เลข 7 ภาพจุดที่ทำในข้อ 7" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 6"><li><span>ใน <b>BENTO IDE</b> กล่อง <b>Program your BENTO RPi</b> อ่านรหัส 6 หลัก (ใช้ในข้อ 8 ภายใน 2 นาที)</span></li></ol>
</div>
</div>
<div class="credit">ภาพจากการลองจริงบน reTerminal กับ BENTO IDE และ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene: reTerminal (ต่อ 5)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/rtn-08.webp" alt="เลข 8 ภาพจุดที่ทำในข้อ 8" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 7"><li><span>ที่จอ <b>reTerminal</b> หน้า <b>Settings › BENTO IDE</b> พิมพ์รหัส 6 หลักจากข้อ 7</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rtn-09.webp" alt="เลข 9 ภาพจุดที่ทำในข้อ 9" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 8"><li><span>ที่จอ <b>reTerminal</b> กล่อง <b>Enter your BENTO PIN</b> พิมพ์ PIN ของเครื่อง แล้วกด <b>OK</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="ifnot" style="font-size:.62em"><b>ถ้าเห็นแบบนี้:</b> เครื่องขึ้น <b>Connected</b> อยู่แล้ว: กด <b>Disconnect</b> ก่อน · ครั้งต่อไปไม่ถามรหัส ข้ามข้อ 7–10</div></div>
<div class="credit">ภาพจากการลองจริงบน reTerminal กับ BENTO IDE และ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene: reTerminal (ต่อ 6)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/rtn-10.webp" alt="เลข 10 ภาพจุดที่ทำในข้อ 10" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 9"><li><span>ใน <b>BENTO IDE</b> กล่อง <b>Is this your board?</b> ตรวจชื่อเครื่อง กด <b>Yes</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rtn-11.webp" alt="เลข 11 ภาพจุดที่ทำในข้อ 11" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 10"><li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b> แล้วไปที่ Scene ทันที</span></li></ol>
</div>
</div>
<div class="credit">ภาพจากการลองจริงบน reTerminal กับ BENTO IDE และ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene: reTerminal (ต่อ 7)

<div class="shot"><img src="img/steps9/s02/rtn-12.webp" alt="เลข 12 ภาพจุดที่ทำในข้อ 12" style="max-height:300px"></div>
<div class="play" style="display:block"><ol class="steps" style="counter-reset:st 11"><li><span>ใน <b>BENTO Scene</b> กล่อง <b>บอร์ดขอเข้าร่วม</b> ตรวจชื่อ <code>bento-rt-board</code> กด <b>รับบอร์ดนี้</b> ภายใน 2 นาทีหลังข้อ 11</span></li></ol></div>
<div class="credit">ภาพจากการลองจริงบน reTerminal กับ BENTO IDE และ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene: reTerminal (ต่อ 8)

<div class="shot"><img src="img/steps9/s02/rtn-13.webp" alt="เลข 13 ภาพจุดที่ทำในข้อ 13" style="max-height:150px"></div>
<div class="play" style="display:block"><ol class="steps" style="counter-reset:st 12"><li><span>ใน <b>BENTO IDE</b> ช่อง TERMINAL ดูบรรทัดที่มี <code>'device_id': 'bento-rt-board'</code></span></li></ol></div>
<div class="play" style="display:block"><div class="see" style="font-size:.66em"><b>ควรเห็น</b> TERMINAL ขึ้นบรรทัดที่มี <code>device_id</code> = จับคู่สำเร็จ</div></div>
<div class="play" style="display:block"><div class="ifnot" style="font-size:.62em"><b>ถ้าเห็นแบบนี้:</b> ไม่มีบรรทัด <code>device_id</code>: รหัสผิด หมดอายุ ใช้ไปแล้ว หรือไม่ได้กดรับบอร์ดนี้ใน 2 นาที สร้างรหัสใหม่ใน Scene แล้วทำข้อ 4–12 อีกรอบ · ขึ้นชื่ออื่น เช่น <code>rpi-01</code>: ชื่อบอร์ดใน Scene ไม่ใช่ <code>bento-rt-board</code> จับคู่ใหม่</div></div>
<div class="credit">ภาพจากการลองจริงบน reTerminal กับ BENTO IDE และ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene: reTerminal (ต่อ 9)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/rtn-14.webp" alt="เลข 14 ภาพจุดที่ทำในข้อ 14" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 13"><li><span>ใน <b>BENTO Scene</b> กล่องรหัส กด <b>เสร็จ</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rtn-15.webp" alt="เลข 15 ภาพจุดที่ทำในข้อ 15" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 14"><li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>Examples</b> (รอรายการโหลด)</span></li></ol>
</div>
</div>
<div class="credit">ภาพจากการลองจริงบน reTerminal กับ BENTO IDE และ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene: reTerminal (ต่อ 10)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/rtn-16.webp" alt="เลข 16 ภาพจุดที่ทำในข้อ 16" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 15"><li><span>ใน <b>BENTO IDE</b> ช่องค้นหา พิมพ์ <code>esi-reterminal-board-to-scene</code></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rtn-17.webp" alt="เลข 17 ภาพจุดที่ทำในข้อ 17" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 16"><li><span>ใน <b>BENTO IDE</b> กดการ์ดตัวอย่างนั้น</span></li></ol>
</div>
</div>
<div class="credit">ภาพจากการลองจริงบน reTerminal กับ BENTO IDE และ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene: reTerminal (ต่อ 11)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/rtn-18.webp" alt="เลข 18 ภาพจุดที่ทำในข้อ 18" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 17"><li><span>ใน <b>BENTO IDE</b> หน้าต่างตัวอย่าง กด <b>Open in Python</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rtn-19.webp" alt="เลข 19 ภาพจุดที่ทำในข้อ 19" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 18"><li><span>ใน <b>BENTO IDE</b> กล่อง <b>Replace the code in the editor?</b> กดปุ่มสีม่วง <b>Open …</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see" style="font-size:.66em"><b>ควรเห็น</b> โค้ดตัวอย่างขึ้นในช่อง Python</div></div>
<div class="credit">ภาพจากการลองจริงบน reTerminal กับ BENTO IDE และ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene: reTerminal (ต่อ 12)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/rtn-20.webp" alt="เลข 20 ภาพจุดที่ทำในข้อ 20" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 19"><li><span>ใน <b>BENTO Scene</b> แผง <b>ต่อบอร์ด</b> กดไอคอนคัดลอกของกล่อง 5 บรรทัด</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rtn-21.webp" alt="เลข 21 ภาพจุดที่ทำในข้อ 21" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 20"><li><span>ใน <b>BENTO IDE</b> ช่องโค้ด ลากเลือกบรรทัด 1–6 (<code>SCENE_IP</code> ถึง <code>PREFIX</code>)</span></li></ol>
</div>
</div>
<div class="credit">ภาพจากการลองจริงบน reTerminal กับ BENTO IDE และ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene: reTerminal (ต่อ 13)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/rtn-22.webp" alt="เลข 22 ภาพจุดที่ทำในข้อ 22" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 21"><li><span>ใน <b>BENTO IDE</b> ช่องโค้ด วางด้วย Cmd+V (Windows: Ctrl+V)</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rtn-23.webp" alt="เลข 23 ภาพจุดที่ทำในข้อ 23" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 22"><li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>Program to Device</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see" style="font-size:.66em"><b>ควรเห็น</b> บรรทัด 1 ขึ้นต้น <code>BROKER =</code> และ <code>BROKER_PORT</code> ตรงกับกล่อง 5 บรรทัดของ Scene (เลขในภาพเป็นของเครื่องทดสอบ)</div></div>
<div class="credit">ภาพจากการลองจริงบน reTerminal กับ BENTO IDE และ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene: reTerminal (ต่อ 14)

<div class="shot"><img src="img/steps9/s02/rtn-24.webp" alt="เลข 24 ภาพจุดที่ทำในข้อ 24" style="max-height:300px"></div>
<div class="play" style="display:block"><ol class="steps" style="counter-reset:st 23"><li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b></span></li></ol></div>
<div class="credit">ภาพจากการลองจริงบน reTerminal กับ BENTO IDE และ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene: reTerminal (ต่อ 15)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps9/s02/rtn-25.webp" alt="เลข 25 ภาพจุดที่ทำในข้อ 25" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 24"><li><span>ที่เครื่อง <b>reTerminal</b> กดปุ่ม <b>F1</b> ค้างไว้ ดูจอ</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps9/s02/rtn-26.webp" alt="เลข 26 ภาพจุดที่ทำในข้อ 26" style="max-height:270px"></div>
<ol class="steps" style="counter-reset:st 25"><li><span>ใน <b>BENTO Scene</b> ดูชิ้น <b>reTerminal ของคุณ</b></span></li></ol>
</div>
</div>
<div class="play" style="display:block"><div class="see" style="font-size:.66em"><b>ควรเห็น</b> จอ reTerminal ขึ้น <b>linked</b> ปุ่ม F1 สีเขียว และชิ้นใน Scene ขึ้น ปุ่ม F1 <b>1</b> ไฟ USR <b>1</b></div></div>
<div class="play" style="display:block"><div class="ifnot" style="font-size:.62em"><b>ถ้าเห็นแบบนี้:</b> จอขึ้น <code>จับคู่ BENTO IDE ใน Scene</code> <code>เปิด Scene หรือจับคู่</code> หรือ <code>Scene ไม่ตอบ</code>: ยังไม่ได้จับคู่ หรือ 5 บรรทัดไม่ตรง ตรวจ <code>BROKER</code> และ <code>BROKER_PORT</code> แล้ว Program to Device ใหม่</div></div>
<div class="play" style="display:block"><div class="ifnot" style="font-size:.6em"><b>ถ้าเห็นแบบนี้:</b> ชิ้นในฉากขึ้นออฟไลน์หลังราว 30 นาที = โปรแกรมหยุดเองตามที่ออกแบบ กด <b>Program to Device</b> อีกครั้ง</div></div>
<div class="credit">ภาพจากการลองจริงบน reTerminal กับ BENTO IDE และ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## สายโซ่วันนี้ และสะพานไป FreeRTOS: I/O → Eva Kit → จอ Eva

![bg right:26% contain](img/dots/s03/p13-eva-hw.webp)

<div class="fig"><svg viewBox="0 0 1000 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:290px" role="img" aria-label="สายโซ่วันนี้ I/O บน Eva Kit ส่งค่าเข้าโปรแกรม Python บนแกน CM33 โปรแกรมฝากคำสั่งจอข้าม IPC ให้งาน GFX บนแกน CM55 ซึ่งเป็นงานเดียวที่แตะ LVGL แล้ววาดจอ Eva">
<rect x="10" y="40" width="175" height="210" rx="14" fill="#f6faf5" stroke="#90a4ae" stroke-width="2"/>
<text x="97" y="66" font-size="17" font-weight="700" fill="#37474f" text-anchor="middle">I/O บน Eva</text>
<g font-size="14"><rect x="24" y="82" width="12" height="12" fill="#e65100"/><text x="44" y="93" fill="#263238">ปุ่ม: เหตุการณ์</text>
<rect x="24" y="116" width="12" height="12" fill="#1565c0"/><text x="44" y="127" fill="#263238">ลูกบิด แถบสัมผัส: ระดับ</text>
<rect x="24" y="150" width="12" height="12" fill="#6a1b9a"/><text x="44" y="161" fill="#263238">IMU: เวกเตอร์</text>
<rect x="24" y="184" width="12" height="12" fill="#2e7d32"/><text x="44" y="195" fill="#263238">ไมค์: สตรีม</text>
<rect x="24" y="218" width="12" height="12" fill="#f9a825"/><text x="44" y="229" fill="#263238">LED: ลงมือ</text></g>
<path d="M188 145 H222" stroke="#455a64" stroke-width="4"/><path d="M214 137 L226 145 L214 153" fill="none" stroke="#455a64" stroke-width="4"/>
<rect x="230" y="10" width="560" height="280" rx="18" fill="#f4f8fc" stroke="#124e78" stroke-width="3"/>
<text x="246" y="36" font-size="17" font-weight="700" fill="#124e78">Eva Kit: เฟิร์มแวร์ BENTO บน FreeRTOS มีหลายงานเดินพร้อมกัน</text>
<rect x="246" y="52" width="250" height="222" rx="12" fill="#fff" stroke="#90a4ae" stroke-width="2"/>
<text x="371" y="74" font-size="16" font-weight="700" fill="#37474f" text-anchor="middle">แกน CM33</text>
<rect x="258" y="86" width="226" height="110" rx="10" fill="#fff5f5" stroke="#c62828" stroke-width="3"/>
<text x="371" y="112" font-size="16" font-weight="700" fill="#c62828" text-anchor="middle">โปรแกรม Python ของเรา</text>
<text x="371" y="138" font-size="14" fill="#37474f" text-anchor="middle">อ่าน → ตัดสิน → ลงมือ</text>
<text x="371" y="162" font-size="14" fill="#37474f" text-anchor="middle">ui.* แค่ฝากคำสั่งจอ</text>
<text x="371" y="184" font-size="13" fill="#78909c" text-anchor="middle">event กลับมาทาง ui.poll()</text>
<rect x="258" y="208" width="226" height="52" rx="10" fill="#fff3e0" stroke="#ef6c00" stroke-width="2"/>
<text x="371" y="240" font-size="15" fill="#e65100" text-anchor="middle">Wi-Fi / เครือข่าย</text>
<path d="M500 140 H546" stroke="#124e78" stroke-width="4"/><path d="M538 132 L550 140 L538 148" fill="none" stroke="#124e78" stroke-width="4"/>
<text x="524" y="126" font-size="13" font-weight="700" fill="#124e78" text-anchor="middle">IPC</text>
<rect x="554" y="52" width="222" height="222" rx="12" fill="#fff" stroke="#90a4ae" stroke-width="2"/>
<text x="665" y="74" font-size="16" font-weight="700" fill="#37474f" text-anchor="middle">แกน CM55</text>
<rect x="566" y="86" width="198" height="110" rx="10" fill="#e8f5e9" stroke="#2e7d32" stroke-width="4"/>
<text x="665" y="114" font-size="16" font-weight="700" fill="#1b5e20" text-anchor="middle">งาน GFX</text>
<text x="665" y="140" font-size="14" fill="#263238" text-anchor="middle">งานเดียวที่แตะ LVGL</text>
<text x="665" y="164" font-size="14" fill="#263238" text-anchor="middle">วาดจอจากคิวคำสั่ง</text>
<rect x="566" y="208" width="198" height="52" rx="10" fill="#e3f2fd" stroke="#1e88e5" stroke-width="2"/>
<text x="665" y="232" font-size="14" font-weight="700" fill="#1565c0" text-anchor="middle">อ่านเซนเซอร์</text>
<text x="665" y="251" font-size="13" fill="#37474f" text-anchor="middle">ทุก 200 ms</text>
<path d="M793 120 H826" stroke="#455a64" stroke-width="4"/><path d="M818 112 L830 120 L818 128" fill="none" stroke="#455a64" stroke-width="4"/>
<rect x="834" y="40" width="156" height="150" rx="14" fill="#263238"/>
<rect x="846" y="54" width="132" height="88" rx="6" fill="#455a64"/>
<rect x="856" y="66" width="70" height="12" rx="3" fill="#9e9e9e"/><rect x="856" y="88" width="112" height="10" rx="3" fill="#9e9e9e"/><rect x="856" y="108" width="50" height="22" rx="4" fill="#e53935"/>
<text x="912" y="162" font-size="15" font-weight="700" fill="#fff" text-anchor="middle">จอ Eva</text>
<text x="912" y="181" font-size="12" fill="#cfd8dc" text-anchor="middle">L2 หน้าหลัก L3 หน้าเซนเซอร์</text>
<rect x="834" y="206" width="156" height="40" rx="10" fill="#fff" stroke="#90a4ae" stroke-width="2" stroke-dasharray="6 5"/>
<text x="912" y="231" font-size="13" fill="#78909c" text-anchor="middle">Scene L1 (คาบ 5 ขึ้นไป)</text>
<text x="912" y="270" font-size="13" fill="#546e7a" text-anchor="middle">TERMINAL = L4</text>
<g><animateMotion dur="5s" repeatCount="indefinite" path="M190 145 H371 V140 H665 V120 H912"/><circle cx="0" cy="0" r="8" fill="#ff9f1c" stroke="#fff" stroke-width="2"/></g>
</svg></div>

<div class="credit">ภาพจากตัวอย่าง button-press: จอ Eva Kit กับแผง HW ใน BENTO Emulator</div>

---

## สายโซ่วันนี้ และสะพานไป FreeRTOS: I/O → Eva Kit → จอ Eva (ต่อ)

![bg right:30% contain](img/dots/s03/p14-eva-screen.webp)

<div class="cols" style="margin-top:.2em">
<div>
<div class="warn"><b>LVGL ให้แตะได้ทีละงาน</b> ถ้าสองงานแก้จอพร้อมกัน ข้อมูลของจอพังได้ เฟิร์มแวร์ BENTO เคยล้ม (HardFault) เพราะมีงานอื่นสร้าง widget นอกงาน GFX เราจึงใช้ <code>ui.*</code> ที่ฝากคำสั่งไปให้งาน GFX วาดแทน</div>
</div>
<div>
<div class="warn">บน Eva Kit <b>อย่าเรียก</b> <code>sensors.init()</code> หรือ <code>sensors.scan()</code> จะได้ <code>OSError</code> แกนจอ (CM55) อ่านเซนเซอร์อยู่แล้วทุก 200 ms เราแค่ขอค่าด้วย <code>sensors.snapshot()</code></div>
</div>
</div>

<div class="coach">เทียบกับ FreeRTOS: ท่าที่ 1 ของ <a href="https://ide.bentoedge.com/?example=aiot-s01-07-ticks-and-beat" target="_blank"><code>aiot-s01-07-ticks-and-beat</code></a> ใกล้กับ <code>vTaskDelay()</code> ท่าที่ 2 ใกล้กับ <code>vTaskDelayUntil()</code> ลูปหลาย timer ของเราคือผลัดกันทำ (cooperative) ส่วน FreeRTOS สลับงานให้เอง (preemptive) คอร์สนี้ไม่ให้เขียน C ของ FreeRTOS</div>

<div class="credit">ภาพจาก BENTO Emulator ตัวอย่าง aiot-lvgl-sec2-eva-ex11-capsense-hardware จอ LVGL ที่งาน GFX วาด</div>

---

<style scoped>figcaption{font-size:.6em;line-height:1.3} pre{font-size:.6em;padding:8px 12px}</style>

## จอแย่ vs จอดี: ระดับเสียงของเครื่องจักร

<div class="cols">
<div class="c60">
<div class="duo">
<figure><img src="img/steps/s03/s03-pvg-poor.webp" alt="TERMINAL ของ BENTO IDE พิมพ์ระดับเสียงเป็นตัวเลขเรียงลงมา ไม่มีหน่วย ไม่มีสี วงจุดที่อ่านยาก" style="max-height:200px"><figcaption><b>จอแย่ (L4 TERMINAL)</b> สำเนาของตัวอย่างเดียวกันที่แก้ให้ <code>print(lv)</code> ทุกรอบ เลขล้วน ไม่มีหน่วย ไม่มีสี วงในภาพคือจุดที่อ่านยาก</figcaption></figure>
<figure><img src="img/dots/s03/p15-mic-dots.webp" alt="จอ Emulator ของ aiot-s08-02-mic-sound-level-meter แถบ ตัวเลขใหญ่ กราฟตามเวลา และป้ายมีเสียงหรือห้องเงียบ วงจุดที่อ่านง่าย" style="max-height:200px"><figcaption><b>จอดี (L3 หน้าเซนเซอร์เดียว)</b> <a href="https://ide.bentoedge.com/?example=aiot-s08-02-mic-sound-level-meter" target="_blank"><code>aiot-s08-02-mic-sound-level-meter</code></a> เลขในภาพตรงกับกล่องข้างขวา</figcaption></figure>
</div>
</div>
<div>
<div class="dots">

A `ch.set_next(0, lv)` → กราฟเส้นตามเวลา (ภาพ A)
B `seg.text(str(lv))` → เลขความดังตอนนี้ (ภาพ B)
C `bar.value(lv)` → แถบ (ภาพ C)

</div>

<p style="font-size:.66em;margin:.1em 0">อยากเห็นจอแย่บนบอร์ดของตัวเอง ทำตามสองหน้าถัดไป</p>
</div>
</div>

<div class="tip"><b>มูลค่าของจอ</b> หัวหน้ากะหรือช่างซ่อมบำรุงในโรงงาน SME มองจอเสียงของเครื่องจักรจากไกล จอที่บอกทันทีว่ามีเสียงหรือเงียบช่วยให้หาเครื่องที่ผิดปกติได้เร็วขึ้น และลดการเดินไปตรวจผิดเครื่อง</div>

---

## ทำจอแย่เอง: เปิดตัวอย่างเครื่องวัดเสียง

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/bad-0.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดเครื่องวัดระดับเสียง เลข 4 ปุ่ม Open in Python" style="max-height:330px"></div>
<div class="credit">ภาพจาก BENTO IDE</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.62em">
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>Sound level meter</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>เครื่องวัดระดับเสียงในห้อง (Sound level meter)</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b></span></li>
</ol>
</div>
</div>

---

## ทำจอแย่เอง: ตัดจอออก เหลือแต่เลข (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/bad-1.webp" alt="เลข 5 ลากคลุมบรรทัด 86 ถึง 88 เลข 6 ที่เดียวกันสำหรับพิมพ์ทับ เลข 7 ปุ่ม Program to Device เลข 8 ปุ่ม Replace" style="max-height:330px"></div>
<div class="credit">ภาพจาก BENTO IDE (แก้เพื่อเทียบเท่านั้น)</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4;font-size:.62em">
<li><span>ใน <b>BENTO IDE</b> ลากคลุมตั้งแต่ <code>ch</code> บรรทัด 86 ถึงท้ายบรรทัด 88</span></li>
<li><span>ใน <b>BENTO IDE</b> พิมพ์ <code>print(lv)</code> ทับ</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
</ol>
<div class="see" style="font-size:.62em">ใต้บรรทัด 78 <code>lv = mic.level()</code> สามบรรทัดที่จะแทนคือ <code>ch.set_next</code>, <code>seg.text</code>, <code>bar.value</code></div>
</div>
</div>

---

## ทำจอแย่เอง (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/bad-2.webp" alt="เลข 9 ปุ่ม OK ใต้ Upload Successful เลข 10 TERMINAL ที่พิมพ์เลขล้วน" style="max-height:200px"></div>
<div class="credit">ภาพจาก BENTO IDE</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 8;font-size:.62em">
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ดู TERMINAL จนเห็นเลขเลื่อนลงมาเรื่อย ๆ</span></li>
</ol>
<div class="see" style="font-size:.62em"><b>ควรเห็น</b> เลขล้วน ไม่มีหน่วย ไม่มีสี เลื่อนผ่านเร็ว เทียบกับจอดีแล้วเปิดตัวอย่างใหม่</div>
</div>
</div>

<div class="warn" style="font-size:.6em"><b>ถ้าไม่เห็นแบบนี้:</b> บอร์ดมีปัญหา: กด <b>▶ Run on Emulator</b> กับไฟล์เดียวกัน</div>

---

<style scoped>figcaption{font-size:.6em;line-height:1.3} pre{font-size:.6em;padding:8px 12px}</style>

## จอแย่ vs จอดี: ระดับเสียงของเครื่องจักร (ต่อ)

![bg right:30% contain](img/dots/s03/p16-mic.webp)

<div class="tip"><b>กฎจอหน้างาน</b> ให้กราฟอยู่คู่ตัวเลข และใช้สีบอกสถานะ ไม่ใช่ตกแต่ง ตัวอย่างนี้มีสองสี: เขียว = มีเสียง เทา = ห้องเงียบ (<code>QUIET = 35</code> บรรทัด 26) จอเฝ้าเครื่องจริงมักให้ตอนปกติเป็นสีเทา แล้วใช้สีเฉพาะตอนผิดปกติ</div>

<div class="think"><b>คำถาม:</b> อันไหนที่โรงงาน/SME ยอมจ่าย เพราะอะไร</div>

<div class="goal"><b>ลองคิดต่อ (ข้อสันนิษฐาน ไม่ใช่ข้อเท็จจริง):</b> ลูกค้าจ่ายเพื่อรู้ทันทีว่าตอนนี้มีเสียงหรือเงียบ โดยไม่ต้องอ่านเลข เห็นด้วยไหม เพราะอะไร</div>

<div class="credit">L1–L4 คือระดับของจอ: Scene ทั้งโรงงาน = L1 หน้าหลักของ Eva = L2 หน้าเซนเซอร์เดียว = L3 TERMINAL = L4 แนวคิดสีเทาตอนปกติจากเอกสาร ABB 2017 (ตัวเลขจากผู้ผลิต)</div>

---

<!-- _class: sec -->

<div class="when">0:45 – 2:05 ลงมือ กิจกรรม 1 → 4</div>

<!-- nopic-ok: หน้าแบ่งช่วงกิจกรรม -->
# กิจกรรมของวันนี้

<div class="lead">ทำคนเดียวได้ทุกกิจกรรม กิจกรรม 1 บอกทุกขั้น ยิ่งไปท้าย ๆ ยิ่งบอกน้อยลง ตัวเลขที่จดสำคัญกว่าความเร็ว ไม่ตรงที่คาดก็จดไว้</div>

<div class="flow"><b>กิจกรรม 1<br>กดปุ่ม นับครั้ง</b><i>→</i><b>กิจกรรม 2<br>จอสั่งของจริง</b><i>→</i><b>กิจกรรม 3<br>วัดเสียง จับเวลา</b><i>→</i><b>กิจกรรม 4<br>กดทัน จัดสถานะ</b><i>→</i><b>งานรวม<br>ประกอบอุปกรณ์ภาคสนาม</b></div>

<div class="budget"><span>ทางหลัก <b>Eva Kit</b> + การ์ด <b>Playground</b></span><span>บอร์ดมีปัญหา: <b>Run on Emulator</b> แผง <b>HW</b> แทนปุ่ม ลูกบิด CAPSENSE</span><span>ติดขัด: ใบงานข้อ 8</span></div>

---
## กิจกรรมของวันนี้ (ต่อ): เปิดตัวอย่างอย่างไร

![bg right:30% contain](img/steps/s02/s02-02-examples-search.webp)

<div class="tip"><b>เปิดตัวอย่างทุกกิจกรรม</b> <b>Examples</b> → พิมพ์ชื่อใน <b>Search examples...</b> → คลิกการ์ด → <b>Open in Python</b> สามตัวนี้ค้นหาเจอแล้ว ลิงก์มีไว้สำรอง: <a href="https://ide.bentoedge.com/?example=aiot-s01-07-ticks-and-beat" target="_blank"><code>aiot-s01-07-ticks-and-beat</code></a>, <a href="https://ide.bentoedge.com/?example=aiot-s10-05-send-every-5s-still-listen" target="_blank"><code>aiot-s10-05-send-every-5s-still-listen</code></a>, <a href="https://ide.bentoedge.com/?example=aiot-s12-01-state-machine" target="_blank"><code>aiot-s12-01-state-machine</code></a> ส่วน <a href="https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid" target="_blank"><code>hmi-machine-control-scene-mid</code></a> เป็นตัวอย่างเฉพาะ Dev Kit เปิดจากลิงก์เพื่ออ่านใน Emulator เท่านั้น ห้ามส่งลง Eva Kit<br>ใช้แท็บ IDE ที่ขวาบนขึ้น <b>Connected</b> แล้วกด <b>Program to Device</b> ถ้าถามว่าแทนที่โปรแกรมเดิมไหม กด <b>Replace</b> (ลิงก์ในสไลด์เปิดแท็บใหม่ที่ยังไม่ Connect) รอ 2-7 วินาทีให้ตัวอย่างโหลด ถ้ายังขึ้น "No examples match" ให้รอแล้วดูอีกครั้ง</div>

<div class="chal"><b>ท้าทาย:</b> ใครทำให้ <code>HYST = 0</code> สลับสถานะได้มากที่สุดใน 30 วินาที และใครทำให้ <code>HYST = 5</code> เหลือน้อยที่สุด?</div>

---

## กิจกรรม 1 กดปุ่มแล้วนับ ให้ไฟตามทุกครั้งที่กด

<div class="play">
<div>
<div class="shot"><img src="img/dots/s03/p19-button-dots.webp" alt="จอท่าที่ 3 ป้ายปุ่มบนบอร์ด และตัวนับการกด" style="max-height:150px"></div>
<div class="credit">ภาพจาก BENTO Emulator <a href="https://ide.bentoedge.com/?example=aiot-s01-11-lights-and-a-button" target="_blank">aiot-s01-11-lights-and-a-button</a></div>

```python
down = btn.is_pressed()
if down != was_down:       # A นับเฉพาะตอนเปลี่ยน
    was_down = down
    if down:
        presses = presses + 1
```

<div class="dots">

A `state_lbl.text("ปล่อยอยู่")` → ป้ายปุ่มบนบอร์ด (ภาพ A)
B `seg_cnt.text(str(presses))` → เลข กดไปแล้ว (ครั้ง) (ภาพ B)

</div>

</div>
<div>
<p style="font-size:.8em;margin:.2em 0"><b>เปิด</b> <a href="https://ide.bentoedge.com/?example=aiot-s01-11-lights-and-a-button" target="_blank"><code>aiot-s01-11-lights-and-a-button</code></a> <b>ใช้จริง:</b> ปุ่มเรียกลิฟต์ต้องนับ "กี่ครั้ง" ไม่ใช่ "กดนานแค่ไหน"</p>
<div class="think"><b>ทายก่อนรัน</b> กดค้าง 3 วินาที 1 ครั้ง ตัวนับจะขึ้นเท่าไร</div>
</div>
</div>

---

## กิจกรรม 1 กดปุ่มแล้วนับ ให้ไฟตามทุกครั้งที่กด · ทำตาม

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/act1a-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>Lights and a button</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>หลอดไฟกับปุ่มจริงตัวแรก (Lights and a button)</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 1 กดปุ่มแล้วนับ ให้ไฟตามทุกครั้งที่กด · ทำตาม (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/act1a-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 จอไฟจริงกับปุ่มจริง" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>ที่<b>จอ</b> ดูท่าที่ 1 ไฟวิ่ง และท่าที่ 2 ไล่ความสว่าง</span></li>
</ol>
</div>
</div>

<div class="warn" style="font-size:.7em"><b>บน Eva ปุ่มนี้คือ USER BTN 1 (SW2)</b> อย่ากด SW1 = RESET</div>
<!-- dense-ok: board safety note -->

---

## กิจกรรม 1 กดปุ่มแล้วนับ ให้ไฟตามทุกครั้งที่กด · ทำตาม (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/act1a-3.webp" alt="เลข 9 ปุ่ม USER BTN1 (SW2) บน Eva Kit เลข 10 บรรทัดจับขอบ" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 8">
<li><span>ที่<b>บอร์ด</b> ท่าที่ 3 กด <b>USER BTN 1</b> ค้าง 3 วินาที 1 ครั้ง แล้วกดสั้น ๆ 5 ครั้ง</span></li>
<li><span>ใน <b>BENTO IDE</b> หาบรรทัด <code>if down != was_down:</code> นี่คือการจับขอบ</span></li>
</ol>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> บอร์ดมีปัญหา: กด <b>▶ Run on Emulator</b> แทน แล้วกดหรือหมุนในแผง <b>HW</b></div>

---

## กิจกรรม 1 กดปุ่มแล้วนับ ให้ไฟตามทุกครั้งที่กด · แบบฝึกไฟเลื่อน (แก้จากล่างขึ้นบน)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/act1b-1.webp" alt="เลข 1 บรรทัด 215 เลข 2 บรรทัด 206 เลข 3 บรรทัด 201 เลข 4 บรรทัด 182" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> บรรทัด 215 แก้ <code>SHOW</code> เป็น <code>cur</code></span></li>
<li><span>ใน <b>BENTO IDE</b> ลบบรรทัด 206 (<code>leds[SHOW].off()</code>)</span></li>
<li><span>ใน <b>BENTO IDE</b> แทนบรรทัด 201 ด้วยสามบรรทัด <code>leds[cur].off()</code> · <code>cur = (cur + 1) % n_leds</code> · <code>leds[cur].on()</code> (เยื้องเท่าบรรทัดเดิม)</span></li>
<li><span>ใน <b>BENTO IDE</b> ใต้บรรทัด 182 เติม <code>cur = SHOW</code> (เยื้องเท่าบรรทัดบน)</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 1 กดปุ่มแล้วนับ ให้ไฟตามทุกครั้งที่กด · แบบฝึกไฟเลื่อน (แก้จากล่างขึ้นบน) (ต่อ)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/act1b-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 ปุ่ม USER BTN1 (SW2) บน Eva Kit" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>

<div class="dots" style="font-size:.6em">

`cur = (cur + 1) % n_leds` → ดวงถัดไปติดเมื่อกดครั้งต่อไป

</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>ที่<b>บอร์ด</b> กด <b>USER BTN 1</b> หลายครั้ง ดูไฟเลื่อน</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ตัวนับขึ้น 1 (ไม่ใช่หลายสิบ) และหลังแก้ ทุกการกดไฟเลื่อนไปดวงถัดไป (บนบอร์ด หรือในแผง <b>HW</b> ของ Emulator)</div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> ไม่รู้จะเลื่อน <code>cur</code> อย่างไร ใช้ <code>cur = (cur + 1) % n_leds</code> ไฟชื่อ <code>RGB_RED</code> บน Eva เห็นเป็นสีน้ำเงิน ชื่อในเฟิร์มแวร์ไม่ตรงกับสีจริง ชื่อปุ่มดูจาก <code>btn.name()</code></div>

---

## กิจกรรม 2 จอสั่งของจริง และของจริงขึ้นจอ (LVGL ขั้น 2)

<div class="think"><b>ทายก่อนรัน</b> แตะปุ่ม ON บนจอ ไฟดวงไหนติด และโปรแกรมรู้ได้อย่างไรว่ามีคนแตะ</div>

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/act2a-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>HW LED Control</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>ปุ่มและสไลเดอร์คุมไฟจริง (HW LED Control, Eva Kit)</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 2 จอสั่งของจริง และของจริงขึ้นจอ (LVGL ขั้น 2) (ต่อ)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/act2a-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 ปุ่ม ON เลข 9 ปุ่ม OFF เลข 10 แถบเลื่อน" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>ที่<b>จอ</b> แตะ <b>ON</b> ดูไฟจริงติด</span></li>
<li><span>ที่<b>จอ</b> แตะ <b>OFF</b> ดูไฟจริงดับ</span></li>
<li><span>ที่<b>จอ</b> เลื่อนแถบ ดูไฟจริงหรี่ตาม</span></li>
</ol>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> บอร์ดมีปัญหา: กด <b>▶ Run on Emulator</b> แทน แล้วกดหรือหมุนในแผง <b>HW</b></div>

---

## กิจกรรม 2 ของจริงขึ้นจอ: ปุ่มและแผ่นสัมผัส

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/act2b-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>HW Button Status</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>สถานะปุ่มจริงบนจอ (HW Button Status, Eva Kit)</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 2 ของจริงขึ้นจอ: ปุ่มและแผ่นสัมผัส (ต่อ)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/act2b-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
</ol>
</div>
</div>

---

## กิจกรรม 2 ของจริงขึ้นจอ: ปุ่มและแผ่นสัมผัส (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/act2b-3.webp" alt="เลข 8 ปุ่ม USER BTN1 (SW2) บน Eva Kit ตัวอักษร A จอ (BENTO Emulator) ป้าย USER Button 1 ขึ้น PRESSED เลข 9 แผ่น CAPSENSE BTN0 ตัวอักษร B ป้าย CapSense BTN0 ขึ้น PRESSED" style="max-height:360px"></div>
<div class="credit">ภาพบอร์ด Eva Kit และจอผลจาก BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 7">
<li><span>ที่<b>บอร์ด</b> กด <b>USER BTN 1</b> ดูป้าย <b>PRESSED / Released</b></span></li>
<li><span>ที่<b>บอร์ด</b> แตะแผ่น CAPSENSE (บนจอชื่อ CapSense BTN0) ดูป้าย <b>PRESSED / Released</b></span></li>
</ol>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> ไฟติดผิดดวง เลือกดวงจากชื่อ ไม่ใช่จากเลข ดวงที่ชื่อ RGB_RED บน Eva เป็นสีน้ำเงิน จอหยุดรับปุ่มเพราะตัวอย่างรันครบเวลาแล้ว กด <b>Program to Device</b> ใหม่ (บอร์ดมีปัญหา: Run on Emulator)</div>

---

## LVGL ต่อ GPIO: ไฟและปุ่มจริงขับ widget บนจอ

<div class="think" style="font-size:.62em"><b>เทคนิค LVGL</b> สร้าง <code>ui.Bar</code> กับ <code>ui.Seg7</code> ครั้งเดียว แล้วลูปแก้เฉพาะค่า (<code>bar.value(pct)</code> <code>seg_led.text(...)</code>) และเรียก <code>ui.poll()</code> ทุกก้าวให้จอไม่ค้างระหว่างไฟวิ่ง</div>

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/lvgl-gpio-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>

<div class="dots" style="font-size:.6em">

`bar.value(pct)` → แถบความสว่างบนจอ · `ui.poll()` → จอไม่ค้างระหว่างไฟวิ่ง

</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>Lights and a button</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>หลอดไฟกับปุ่มจริงตัวแรก (Lights and a button)</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
</ol>
</div>
</div>

---

## LVGL ต่อ GPIO: ไฟและปุ่มจริงขับ widget บนจอ (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/lvgl-gpio-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
</ol>
</div>
</div>

---

## LVGL ต่อ GPIO: ไฟและปุ่มจริงขับ widget บนจอ (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/lvgl-gpio-3.webp" alt="เลข 8 จอไฟจริง เลข 9 ปุ่ม USER BTN1 (SW2) บน Eva Kit" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 7">
<li><span>ที่<b>บอร์ด</b> ดูไฟวิ่งทีละดวง พร้อมเลขดวงและชื่อไฟบนจอ แล้วดูแถบความสว่าง</span></li>
<li><span>ที่<b>บอร์ด</b> เมื่อจอรอปุ่ม กดปุ่มตามชื่อที่จอบอก ดูตัวนับ <b>กดไปแล้ว (ครั้ง)</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ไฟบนบอร์ดกับ widget บนจอเปลี่ยนพร้อมกัน</div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> จอนิ่ง ตัวนับไม่ขยับ กด <b>Program to Device</b> ใหม่ แล้วกดปุ่มตามที่จอบอกชื่อ</div>

<div class="warn" style="font-size:.7em"><b>บน Eva ปุ่มนี้คือ USER BTN 1 (SW2)</b> อย่ากด SW1 = RESET</div>
<!-- dense-ok: board safety note -->

---

## LVGL ต่อไมค์: เสียงขับแถบ ตัวเลข และกราฟบนจอ

<div class="think" style="font-size:.62em"><b>เทคนิค LVGL</b> <code>mic.level()</code> ให้ตัวเลขเดียว แล้วส่งให้ widget สามชิ้นพร้อมกัน: <code>ch.set_next(0, lv)</code> ของ <code>ui.Chart</code> <code>seg.text(...)</code> และ <code>bar.value(lv)</code> แล้ว <code>ui.poll()</code> ก่อน <code>time.sleep_ms(PERIOD_MS)</code> ทุกรอบ</div>

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/lvgl-mic-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>

<div class="dots" style="font-size:.6em">

`lv = mic.level()` → เลขเดียว ส่งให้กราฟ แถบ และตัวเลขบนจอ

</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>Sound level meter</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>เครื่องวัดระดับเสียงในห้อง (Sound level meter)</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
</ol>
</div>
</div>

---

## LVGL ต่อไมค์: เสียงขับแถบ ตัวเลข และกราฟบนจอ (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/lvgl-mic-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
</ol>
</div>
</div>

---

## LVGL ต่อไมค์: เสียงขับแถบ ตัวเลข และกราฟบนจอ (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/lvgl-mic-3.webp" alt="เลข 8 เครื่องวัดระดับเสียง เลข 9 ค่าสูงสุดบนจอ" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 7">
<li><span>ที่<b>บอร์ด</b> พูดใส่บอร์ด ดูกราฟ แถบ และตัวเลขความดังขยับพร้อมกัน</span></li>
<li><span>ที่<b>จอ</b> หยุดพูด ดูค่าตกลงเอง ส่วน <b>ดังที่สุดที่เจอ</b> ค้างค่าสูงสุด</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> กราฟ แถบ และตัวเลข 0 ถึง 100 ขยับพร้อมกัน ห้องเงียบแล้วตกลงมาเอง</div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> ตัวเลขไม่ขยับเมื่อพูด พูดให้ใกล้บอร์ดและดังขึ้น หรือกด <b>Program to Device</b> ใหม่</div>

---

## กิจกรรม 2 อ่านโค้ด: จอสั่ง กับ ของจริงขึ้นจอ

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/act2c-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE</div>

<div class="dots" style="font-size:.6em">

`ui.poll()` → รับการแตะจอ ปุ่ม ON/OFF บนจอจึงสั่งไฟได้ · `read_buttons()` → ป้าย PRESSED / Released บนจอเปลี่ยน

</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>HW LED Control</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>ปุ่มและสไลเดอร์คุมไฟจริง (HW LED Control, Eva Kit)</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 2 อ่านโค้ด: จอสั่ง กับ ของจริงขึ้นจอ (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/act2c-2.webp" alt="เลข 5 บรรทัดรับ event เลข 6 ปุ่ม Examples เลข 7 ช่อง Search examples เลข 8 การ์ดของตัวอย่าง" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE</div>

<div class="dots" style="font-size:.6em">

`ui.poll()` → รับการแตะจอ ปุ่ม ON/OFF บนจอจึงสั่งไฟได้ · `read_buttons()` → ป้าย PRESSED / Released บนจอเปลี่ยน

</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> หาบรรทัด 138–143: รับ <code>clicked</code> และ <code>value_changed</code> จาก <code>ui.poll()</code></span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>HW Button Status</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>สถานะปุ่มจริงบนจอ (HW Button Status, Eva Kit)</b></span></li>
</ol>
</div>
</div>

---

## กิจกรรม 2 อ่านโค้ด: จอสั่ง กับ ของจริงขึ้นจอ (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/act2c-3.webp" alt="เลข 9 ปุ่ม Open in Python เลข 10 บรรทัดอ่านปุ่ม" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO IDE</div>

<div class="dots" style="font-size:.6em">

`ui.poll()` → รับการแตะจอ ปุ่ม ON/OFF บนจอจึงสั่งไฟได้ · `read_buttons()` → ป้าย PRESSED / Released บนจอเปลี่ยน

</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 8">
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
<li><span>ใน <b>BENTO IDE</b> หาบรรทัด 125–126: อ่านปุ่มทุกรอบ แล้วแก้จอเฉพาะตอนค่าเปลี่ยน</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 2 ทำเอง: ปล่อยนิ้วแล้วไฟของสองไฟล์ต่างกันไหม

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/act2d-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>CapSense Hardware</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>ปุ่มสัมผัสจริงคุมไฟ (CapSense Hardware, Eva Kit)</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 2 ทำเอง: ปล่อยนิ้วแล้วไฟของสองไฟล์ต่างกันไหม (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/act2d-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 โซนสัมผัส CAPSENSE บน Eva Kit" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>ที่<b>บอร์ด</b> ลากแถบสัมผัส แล้วปล่อยนิ้ว จดว่าไฟทำอย่างไร</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 2 ทำเอง: ปล่อยนิ้วแล้วไฟของสองไฟล์ต่างกันไหม (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/act2d-3.webp" alt="เลข 9 ปุ่ม Examples เลข 10 ช่อง Search examples เลข 11 การ์ดของตัวอย่าง เลข 12 ปุ่ม Open in Python" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 8">
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>CapSense dimmer</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>สไลเดอร์สัมผัสหรี่ไฟ (CapSense dimmer)</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 2 ทำเอง: ปล่อยนิ้วแล้วไฟของสองไฟล์ต่างกันไหม (ต่อ 3)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/act2d-4.webp" alt="เลข 13 ปุ่ม Program to Device เลข 14 ปุ่ม Replace เลข 15 ปุ่ม OK ใต้ Upload Successful" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 12">
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
</ol>
</div>
</div>

---

## กิจกรรม 2 ทำเอง: ปล่อยนิ้วแล้วไฟของสองไฟล์ต่างกันไหม (ต่อ 4)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/act2d-5.webp" alt="เลข 16 โซนสัมผัส CAPSENSE บน Eva Kit เลข 17 โค้ดของ capsense dimmer" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 15">
<li><span>ที่<b>บอร์ด</b> ลากแบบเดียวกัน แล้วปล่อยนิ้ว</span></li>
<li><span>ใน <b>BENTO IDE</b> เลื่อนไปบรรทัด 166 <code>led.hold(…)</code> บรรทัดนี้ทำให้ไฟค้างตามค่า</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ชี้ได้ว่าบรรทัดไหนรับ event จากจอ บรรทัดไหนอ่านของจริงขึ้นจอ และอธิบายผลการปล่อยนิ้วของสองไฟล์ได้</div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> บอร์ดมีปัญหา: กด <b>▶ Run on Emulator</b> แทน แล้วกดหรือหมุนในแผง <b>HW</b></div>

---

## กิจกรรม 3 วัดเสียงห้อง และจับเวลาลูปที่เดินช้า

<style scoped>.play .see,.warn,.think{font-size:.66em}</style>

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-s08-02-mic-sound-level-meter.webp" alt="จอเครื่องวัดระดับเสียง กราฟระดับ ค่าตอนนี้ และค่าสูงสุด" style="max-height:130px"></div>
<div class="credit">ภาพจาก BENTO Emulator aiot-s08-02 และ aiot-s01-07</div>
</div>
<div>
<p style="font-size:.7em;margin:.1em 0"><b>เปิด</b> <a href="https://ide.bentoedge.com/?example=aiot-s08-02-mic-sound-level-meter" target="_blank"><code>aiot-s08-02-mic-sound-level-meter</code></a> ก่อน แล้วต่อด้วย <a href="https://ide.bentoedge.com/?example=aiot-s01-07-ticks-and-beat" target="_blank"><code>aiot-s01-07-ticks-and-beat</code></a> <b>ใช้จริง:</b> เครื่องวัดเสียงโรงงาน และปุ่มหยุดฉุกเฉินที่ลูปหลับจนไม่ตอบ</p>
<div class="think"><b>ทายก่อนรัน</b> ห้องเงียบของโต๊ะเรากับโต๊ะข้าง ๆ ได้เลขเท่ากันไหม</div>
</div>
</div>

---

## กิจกรรม 3 วัดเสียงห้อง และจับเวลาลูปที่เดินช้า · ไฟล์ที่ 1

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/act3a-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>Sound level meter</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>เครื่องวัดระดับเสียงในห้อง (Sound level meter)</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 3 วัดเสียงห้อง และจับเวลาลูปที่เดินช้า · ไฟล์ที่ 1 (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/act3a-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 ระดับเสียงห้องเงียบ" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>ที่<b>จอ</b> ทั้งโต๊ะเงียบ 10 วินาที จดระดับที่เห็นบ่อยสุด ทำ 3 ครั้งเอาค่าสูงสุด</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 3 วัดเสียงห้อง และจับเวลาลูปที่เดินช้า · ไฟล์ที่ 1 (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/act3a-3.webp" alt="เลข 9 ระดับเสียงตอนพูด เลข 10 บรรทัด QUIET เลข 11 ปุ่ม Program to Device" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 8">
<li><span>ที่<b>จอ</b> จดระดับตอนพูดปกติ และตอนตบมือ</span></li>
<li><span>ใน <b>BENTO IDE</b> บรรทัด 26 แก้ <code>QUIET = 35</code> เป็นค่าห้องเงียบของโต๊ะ บวกเผื่อเล็กน้อย</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 3 วัดเสียงห้อง และจับเวลาลูปที่เดินช้า · ไฟล์ที่ 1 (ต่อ 3)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/act3a-4.webp" alt="เลข 12 ปุ่ม Replace เลข 13 ปุ่ม OK ใต้ Upload Successful" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 11">
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
</ol>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> ไมค์ได้ยินโต๊ะข้าง ๆ ด้วย ห้องดังทั้งห้องให้ลด <code>SENS</code> · วัดห้องได้บนบอร์ดเท่านั้น บน Emulator หมุน <b>POTEN</b> แทนเสียงเพื่อฝึกขั้น เทียบโต๊ะไม่ได้</div>

---

## กิจกรรม 3 วัดเสียงห้อง และจับเวลาลูปที่เดินช้า · ไฟล์ที่ 2

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/act3b-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>ticks_ms</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>คาบ 01 · 07. ticks_ms กับคาบจริงของลูป</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 3 วัดเสียงห้อง และจับเวลาลูปที่เดินช้า · ไฟล์ที่ 2 (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/act3b-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 ช้าสะสม" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>ที่<b>จอ</b> ดู <b>ช้าสะสม</b> ท่าที่ 1 กับท่าที่ 2</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 3 วัดเสียงห้อง และจับเวลาลูปที่เดินช้า · ไฟล์ที่ 2 (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/act3b-3.webp" alt="เลข 9 บรรทัด SWITCH_AT เลข 10 ปุ่ม Program to Device เลข 11 ปุ่ม Replace" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 8">
<li><span>ใน <b>BENTO IDE</b> บรรทัด 18 แก้ <code>SWITCH_AT = 20</code> เป็น <code>SWITCH_AT = 41</code> (ไม่เปลี่ยนท่า) แล้วจดคำทำนายช้าสะสมก่อนรัน</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
</ol>
</div>
</div>

---

## กิจกรรม 3 วัดเสียงห้อง และจับเวลาลูปที่เดินช้า · ไฟล์ที่ 2 (ต่อ 3)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/act3b-4.webp" alt="เลข 12 ปุ่ม OK ใต้ Upload Successful เลข 13 ช้าสะสมตอนจบ" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 11">
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>ที่<b>จอ</b> จดช้าสะสมตอนจบ เทียบกับที่ทำนาย</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> แถบและเลข 0–100 ขยับตามเสียง เงียบแล้วตกลงเอง ช้าสะสมท่าที่ 1 โตทุกรอบ ท่าที่ 2 หยุดโต<br><b>ผ่านเมื่อ</b> ป้าย "ห้องเงียบ / มีเสียง" สลับถูกตามเสียงโต๊ะตัวเอง (บอร์ด) หรือตามเกณฑ์ที่ตั้งเมื่อหมุน POTEN (Emulator) และตารางช้าสะสมมีทั้งค่าทำนายกับค่าจริง จดว่าได้จากบอร์ดหรือ Emulator</div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> ช้าสะสม ≈ ส่วนเกินต่อรอบ × จำนวนรอบ ดูคำใบ้ท้ายไฟล์ TERMINAL ไม่มีบรรทัดแรก ๆ ให้ดูที่จอ หรือกด Ctrl+C แล้ว Run ซ้ำ</div>

---

## แยกลอจิกตัดสินใจออกจากฮาร์ดแวร์: เครื่องสถานะ 3 สถานะ และ Hysteresis ใช้สองเกณฑ์

<div class="cols">
<div class="c45">
<div class="shot"><img src="img/dots/s03/p27-state-dots.webp" alt="จอสามสถานะ ป้ายสถานะที่ตัดสิน เส้นส้ม WARN และเส้นแดง ALERT" style="max-height:150px"></div>
<div class="credit">ภาพจาก BENTO Emulator <a href="https://ide.bentoedge.com/?example=aiot-s12-01-state-machine" target="_blank">aiot-s12-01-state-machine</a></div>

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

</div>
<div>
<div class="fig"><svg viewBox="0 0 1000 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:230px" role="img" aria-label="ค่าที่แกว่งรอบเกณฑ์เดียวทำให้สลับ 31 ครั้ง ส่วนสองเกณฑ์สลับ 1 ครั้ง">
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
<text x="20" y="290" font-size="16" font-weight="700" fill="#2e7d32">เปิด &gt; 27.5 ปิด &lt; 26.5</text>
<rect x="230" y="272" width="730" height="26" fill="#e8f5e9"/>
<rect x="852.8" y="272" width="110.2" height="26" fill="#43a047"/>
<g><animateMotion dur="9s" repeatCount="indefinite" path="M0 0 H740" keyPoints="0;1;1" keyTimes="0;0.92;1" calcMode="linear"/><rect x="230" y="20" width="780" height="285" fill="#fff" opacity=".8"/><line x1="230" y1="20" x2="230" y2="305" stroke="#124e78" stroke-width="2" stroke-dasharray="5 5"/></g>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.97;0.975;1"/><text x="960" y="208" font-size="16" font-weight="700" fill="#c62828" text-anchor="end">สลับ 31 ครั้ง</text><text x="960" y="320" font-size="16" font-weight="700" fill="#2e7d32" text-anchor="end">สลับ 1 ครั้ง</text></g>
</svg></div>
<p style="font-size:.66em;margin:.15em 0">ฟังก์ชันรับค่าเข้า คืนสถานะออก ไม่แตะฮาร์ดแวร์ จึงทดสอบได้โดยไม่มีบอร์ด ค่าที่แกว่งรอบเกณฑ์เดียวสั่งเปิดปิดถี่จนรีเลย์จริงพังได้ ข้ามขึ้นเกิน 27.5 จึงเปิด ต้องตกต่ำกว่า 26.5 จึงปิด</p>
<div class="dots">

A `return "OK"` → ป้าย สถานะที่ตัดสิน (ภาพ A)
B `WARN_LIMIT = 8.0` → เส้นส้ม WARN 8.0 (ภาพ B)
C `ALERT_LIMIT = 15.0` → เส้นแดง ALERT 15.0 (ภาพ C)

</div>
<div class="think"><b>เดาก่อนรัน</b> สลับ <code>if</code> ให้เช็ก WARN ก่อน ALERT จอจะขึ้น ALERT ได้ไหม (กิจกรรม 4)</div>
<div class="credit">ค่าเกณฑ์จาก <a href="https://ide.bentoedge.com/?example=aiot-s12-06-sense-decide-act-report&board=ifx.psoc_edge_e84.eval_epc2" target="_blank">aiot-s12-06-sense-decide-act-report</a> (อุณหภูมิจำลอง เพราะ Eva ไม่มีเซนเซอร์อุณหภูมิ) เส้นค่าที่วัดเป็นตัวอย่าง</div>
</div>
</div>

---

## กิจกรรม 4 กดปุ่มระหว่างลูปส่งข้อมูล และจัดสถานะ 3 ระดับ

![bg right:36% contain](img/dots/s03/p28-send5s.webp)

<p style="font-size:.78em;margin:.2em 0"><b>เป้า:</b> สองงานต่างรอบเวลาในลูปเดียวโดยไม่พลาดการกด และแยกค่าที่วัดออกจากสถานะที่ตัดสิน <b>ใช้จริง:</b> ป้ายเตือนห้องเซิร์ฟเวอร์ Scene <code>room_hot</code> (ทำต่อในหน้าภารกิจ My Room)</p>

<div class="credit">ภาพจาก BENTO Emulator aiot-s10-05-send-every-5s-still-listen</div>

<div class="warn" style="font-size:.7em"><b>บน Eva ปุ่มนี้คือ USER BTN 1 (SW2)</b> อย่ากด SW1 = RESET</div>
<!-- dense-ok: board safety note -->

---

## กิจกรรม 4 ลูปหลับนาน ปุ่มหายไหม

| LOOP_MS | กดไป | บอร์ดรับได้ |
|---|---|---|
| 100 | 10 | |
| 5000 | 10 | |

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/act4a-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>ส่งทุก 5 วิ</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>คาบ 10 · 05. ส่งทุก 5 วิ โดยไม่หยุดฟังคำสั่ง</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 4 ลูปหลับนาน ปุ่มหายไหม (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/act4a-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 ปุ่ม USER BTN1 (SW2) บน Eva Kit" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>ที่<b>บอร์ด</b> กด <b>USER BTN 1</b> 10 ครั้งระหว่างรอ จด <b>รับได้ __ ครั้ง</b></span></li>
</ol>
</div>
</div>

---

## กิจกรรม 4 ลูปหลับนาน ปุ่มหายไหม (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/act4a-3.webp" alt="เลข 9 บรรทัด LOOP_MS เลข 10 ปุ่ม Program to Device เลข 11 ปุ่ม Replace" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 8">
<li><span>ใน <b>BENTO IDE</b> บรรทัด 38 แก้ <code>LOOP_MS = 100</code> เป็น <code>LOOP_MS = 5000</code></span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
</ol>
</div>
</div>

---

## กิจกรรม 4 ลูปหลับนาน ปุ่มหายไหม (ต่อ 3)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/act4a-4.webp" alt="เลข 12 ปุ่ม OK ใต้ Upload Successful เลข 13 ปุ่ม USER BTN1 (SW2) บน Eva Kit และจอตอน LOOP_MS = 5000 รับ 0 จาก 10 ครั้ง" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 11">
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>ที่<b>บอร์ด</b> กด 10 ครั้งเท่าเดิม จดแล้วไปต่อ ไม่ต้องรอจบ</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> <code>100</code> รับการกดเกือบทุกครั้ง <code>5000</code> รับน้อยลงมาก<br><b>ผ่านเมื่อ</b> ตารางมีเลขจริงสองแถว</div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> ① ปุ่มถูกอ่านแค่ตอนที่ลูปตื่น ② "ทุก 5 วินาที" คือคำถาม ไม่ใช่คำสั่งให้หลับ <code>t_last</code> เก็บว่าทำครั้งล่าสุดเมื่อไร · บอร์ดมีปัญหา: กด <b>▶ Run on Emulator</b> แทน แล้วกดหรือหมุนในแผง <b>HW</b></div>

---

## กิจกรรม 4 สลับลำดับเงื่อนไข แล้วดูว่าอะไรพัง

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/act4b-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>เครื่องสถานะ</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>Capstone · คาบ 12 · 01. เครื่องสถานะ OK / WARN / ALERT</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 4 สลับลำดับเงื่อนไข แล้วดูว่าอะไรพัง (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/act4b-2.webp" alt="เลข 5 บรรทัด 37 ถึง 38 เลข 6 ตัดสองบรรทัด เลข 7 บรรทัด 35 เลข 8 ปุ่ม Program to Device" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> ลากเลือกบรรทัด 37–38 (<code>if value &gt; WARN_LIMIT:</code> กับ <code>return "WARN"</code>)</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Ctrl+X</b> (Mac <b>⌘X</b>) ตัดสองบรรทัดนั้น</span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกหน้าคำว่า <code>if</code> ของบรรทัด 35 กด <b>Ctrl+V</b> (Mac <b>⌘V</b>) แล้วจัดเยื้องให้ตรงบรรทัดอื่น</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 4 สลับลำดับเงื่อนไข แล้วดูว่าอะไรพัง (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/act4b-3.webp" alt="เลข 9 ปุ่ม Replace เลข 10 ปุ่ม OK ใต้ Upload Successful เลข 11 ป้ายสถานะ เลข 12 ย้อนกลับ" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>

<div class="dots" style="font-size:.6em">

`if value > ALERT_LIMIT:` → ต้องถามค่าสูงสุดก่อน ป้ายบนจอจึงขึ้น ALERT ได้

</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 8">
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>ที่<b>จอ</b> รอจนกราฟถึงจุดสูงสุด ดูว่าป้ายขึ้น <b>ALERT</b> ไหม</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Ctrl+Z</b> (Mac <b>⌘Z</b>) จนบรรทัดกลับที่เดิม</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ตอนสลับลำดับ ป้ายขึ้นแค่ OK กับ WARN<br><b>ผ่านเมื่อ</b> บนจอ state machine ที่แก้ลำดับผิด ไม่เคยขึ้น ALERT (แล้วแก้กลับให้ถูก)</div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> ป้ายยังขึ้น ALERT แปลว่ายังไม่ได้สลับ ให้ถามค่าที่หลวมกว่า (<code>WARN_LIMIT</code>) เป็นข้อแรก</div>

---

## กิจกรรม 4 (ต่อ) ภารกิจ My Room: เปิดตัวอย่างที่ผูกกับภารกิจ แล้วอ่านผลที่การ์ดใน Scene

<style scoped>table{font-size:.6em}</style>

| ภารกิจใน Scene | ตัวอย่างของภารกิจ (พิมพ์ id ใน Examples) | บอร์ดต้องรายงาน | ผลที่ Scene ตัดสิน |
|---|---|---|---|
| <code>room_hot</code> ห้องร้อนเกิน 30 °C ต้องเตือน | <code>hmi-ambient-evening</code> | <code>room_too_hot</code> | ผ่าน |
| <code>plant_water</code> ต้นไม้ขาดน้ำ ต้องบอกให้รดน้ำ | <code>hmi-ambient-nature-lake</code> | <code>plant_dry</code> | ผ่าน |
| <code>stuffy_air</code> CO2 เกิน 1200 ppm ต้องบอกให้เปิดหน้าต่าง | <code>hmi-ambient-nature-lake</code> | <code>co2_high</code> | ผ่าน |

<div style="display:flex;gap:6px;margin:6px 0"><img src="img/course/s03-room-hot-pass.webp" alt="การ์ดภารกิจ room_hot ใน Scene ขึ้น Pass" style="height:100px;width:auto;max-width:none;filter:none"><img src="img/course/s03-plant-water-pass.webp" alt="การ์ดภารกิจ plant_water ใน Scene ขึ้น Pass" style="height:100px;width:auto;max-width:none;filter:none"><img src="img/course/s03-stuffy-air-pass.webp" alt="การ์ดภารกิจ stuffy_air ใน Scene ขึ้น Pass" style="height:100px;width:auto;max-width:none;filter:none"></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.3 ที่ตั้งภาษาอังกฤษ การ์ดภารกิจขึ้น Pass (= ผ่าน) ขั้นหน้าถัดไปใช้ชื่อปุ่มภาษาไทย บางชื่อมีชื่ออังกฤษในวงเล็บ</div>

---
## กิจกรรม 4 (ต่อ) ภารกิจ My Room: ผลที่ต้องเห็น

![bg right:34% contain](img/dots/s03/p32-room-pass.webp)

<div class="use"><b>ใช้จริง:</b> <code>room_hot</code> เทอร์โมสตัทที่ต้องไม่เตือนจากค่าเดียวที่กระโดด <code>plant_water</code> แจ้งเตือนความชื้นดินในเรือนกระจกหรือต้นไม้ในออฟฟิศ <code>stuffy_air</code> เตือนเปิดหน้าต่างเมื่อ CO2 สูง</div>

<div class="tip">ทำทีละภารกิจ ไม่ต้องแก้ข้อความในไฟล์ ถ้าบอร์ดไม่พร้อมก็ทำได้ครบ เพราะทางนี้รันบน Emulator</div>

<div class="tip"><b>ขั้นตอนทีละข้อ</b> อยู่หน้าถัดไป ทำตามหนังสือตอน E03 (ห้องของฉัน) แล้วดูภารกิจในแท็บภารกิจ ถ้ากดเริ่มภารกิจโดยไม่ได้รันตัวอย่าง การ์ดจะขึ้น <b>Fail</b> เพราะไม่มีบอร์ดรายงาน</div>

<div class="see"><b>ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10</b> แล้วการ์ดของภารกิจนั้นขึ้นผ่าน</div>

<div class="credit">ภาพจาก Scene แท็บ Missions ภารกิจ room_hot ขึ้น Pass</div>

---

## กิจกรรม 4 (ต่อ) ภารกิจ My Room: เตรียมห้องใน Scene

<!-- emu-ok: ภารกิจตัดสินบน Emulator -->

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/room1-1.webp" alt="เลข 1 หน้าต่างแอป BENTO Scene เลข 2 ปุ่ม เปลี่ยนระบบ" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO Scene</div>
</div>
<div>
<ol class="steps">
<li><span>บน <b>คอมพิวเตอร์</b> เปิดแอป <b>BENTO Scene</b> รอจนเห็นแถบบน</span></li>
<li><span>ใน <b>BENTO Scene</b> กด <b>เปลี่ยนระบบ</b></span></li>
</ol>
</div>
</div>

---

## กิจกรรม 4 (ต่อ) ภารกิจ My Room: เตรียมห้องใน Scene (ต่อ)

<!-- emu-ok: ภารกิจตัดสินบน Emulator -->

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/room1-2.webp" alt="เลข 3 แถว ห้องของฉัน ในรายการเลือกระบบ เลข 4 ปุ่ม แผงช่าง" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO Scene</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 2">
<li><span>ใน <b>BENTO Scene</b> เลื่อนรายการ แล้วคลิก <b>ห้องของฉัน</b></span></li>
<li><span>ใน <b>BENTO Scene</b> กดสวิตช์ <b>แผงช่าง</b> ที่แถบบน ปล่อยความเร็วไว้ที่ <b>×10</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> แผง <b>ข้อความ MQTT</b> มี <code>myroom/room</code> มาราวทุก 1 วินาที</div>
</div>
</div>

---

## กิจกรรม 4 (ต่อ) ภารกิจ My Room: แชร์ Scene ก่อนจับคู่

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/room-share-1.webp" alt="เลข 5 ป้าย เครื่องนี้เท่านั้น เลข 6 ปุ่มตั้งรหัสลับแล้วแชร์ เลข 7 ช่องรหัสลับ เลข 8 ช่องพิมพ์ซ้ำ" style="max-height:330px"></div>
<div class="credit">ภาพจาก BENTO Scene</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4;font-size:.62em">
<li><span>ใน <b>BENTO Scene</b> กดป้าย <b>เครื่องนี้เท่านั้น</b> บนแถบสถานะ (ป้ายขึ้น <b>แชร์แล้ว</b> อยู่แล้ว ข้ามขั้น 5–11)</span></li>
<li><span>ใน <b>BENTO Scene</b> กด <b>ตั้งรหัสลับแล้วแชร์ในเครือข่ายนี้</b></span></li>
<li><span>ใน <b>BENTO Scene</b> ช่อง <b>รหัสลับ</b> พิมพ์อย่างน้อย 12 ตัวอักษร (อย่าใช้รหัสจริงของตัวเอง)</span></li>
<li><span>ใน <b>BENTO Scene</b> ช่อง <b>พิมพ์ซ้ำ</b> พิมพ์รหัสเดิม</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 4 (ต่อ) ภารกิจ My Room: แชร์ Scene ก่อนจับคู่ (ต่อ)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/room-share-2.webp" alt="เลข 9 ปุ่มตั้งรหัสลับและล็อกเลย เลข 10 ปุ่มแชร์ตอนนี้ เลข 11 บรรทัดแชร์แล้ว" style="max-height:330px"></div>
<div class="credit">ภาพจาก BENTO Scene</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 8;font-size:.62em">
<li><span>ใน <b>BENTO Scene</b> กด <b>ตั้งรหัสลับและล็อกเลย</b></span></li>
<li><span>ใน <b>BENTO Scene</b> อ่านคำเตือน แล้วกด <b>แชร์ตอนนี้</b></span></li>
<li><span>ใน <b>BENTO Scene</b> อ่านบรรทัด <b>แชร์แล้ว · เฉพาะที่จับคู่</b></span></li>
</ol>
</div>
</div>

<div class="tip" style="font-size:.64em"><b>จากนี้ Emulator ต้องจับคู่ BENTO IDE ก่อน</b> · BENTO IDE จำการจับคู่ครั้งล่าสุดเท่านั้น เปลี่ยนไปใช้อีกระบบ หรือกลับมาจากระบบอื่นที่จับคู่ไว้ ให้จับคู่ใหม่ (ขั้นพร้อมภาพ: <a href="esi-s02.html#45">คาบ 2</a>)</div>

---

## กิจกรรม 4 (ต่อ) ภารกิจ My Room: จับคู่ IDE กับ Scene

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/room2-1.webp" alt="เลข 1 ป้าย แชร์แล้ว เลข 2 ปุ่ม จับคู่ BENTO IDE เลข 3 ปุ่ม คัดลอก แถว IDE บนเครื่องนี้" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO Scene และ BENTO IDE (ปิดข้อความ QR ด้วยกล่องทึบ)</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO Scene</b> กดป้าย <b>แชร์แล้ว</b> ใต้แถบบน</span></li>
<li><span>ใน <b>BENTO Scene</b> กด <b>จับคู่ BENTO IDE</b></span></li>
<li><span>ใน <b>BENTO Scene</b> แถว <b>IDE บนเครื่องนี้</b> กด <b>คัดลอก</b> (ข้อความนี้คือกุญแจเข้าห้อง ห้ามส่งต่อ)</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 4 (ต่อ) ภารกิจ My Room: จับคู่ IDE กับ Scene (ต่อ)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/room2-2.webp" alt="เลข 4 ปุ่ม BENTO Scene เลข 5 ช่อง QR text เลข 6 ปุ่ม จับคู่" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO Scene และ BENTO IDE (ปิดข้อความ QR ด้วยกล่องทึบ)</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 3">
<li><span>ใน <b>BENTO IDE</b> กดปุ่ม <b>BENTO Scene</b> บนแถบเครื่องมือ</span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกช่อง <b>QR text</b> แล้ววาง (<b>Ctrl+V</b> / <b>⌘V</b>)</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>จับคู่ · Pair</b></span></li>
</ol>
</div>
</div>

---

## กิจกรรม 4 (ต่อ) ภารกิจ My Room: รันแล้วอ่านผล

<!-- emu-ok: ภารกิจตัดสินบน Emulator -->

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/room3-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Scene</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>หน้าต่างยามเย็น</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>Smart HMI: หน้าต่างยามเย็น</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 4 (ต่อ) ภารกิจ My Room: รันแล้วอ่านผล (ต่อ 1)

<!-- emu-ok: ภารกิจตัดสินบน Emulator -->

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/room3-2.webp" alt="เลข 5 ปุ่ม รันบน Emulator เลข 6 ปุ่ม Allow ในหน้าต่างขออนุญาตของ Chrome เลข 7 แท็บ ภารกิจ ของ ห้องของฉัน" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Scene</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> กด <b>▶ Run on Emulator</b></span></li>
<li><span>ใน <b>Chrome</b> หน้าต่าง <b>Access other apps and services on this device</b> กด <b>Allow</b></span></li>
<li><span>ใน <b>BENTO Scene</b> แผงล่างขวา กดแท็บ <b>ภารกิจ</b></span></li>
</ol>
</div>
</div>

---

## กิจกรรม 4 (ต่อ) ภารกิจ My Room: รันแล้วอ่านผล (ต่อ 2)

<!-- emu-ok: ภารกิจตัดสินบน Emulator -->

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/room3-3.webp" alt="เลข 8 ปุ่ม เริ่ม ของการ์ด ห้องร้อนเกิน 30 °C เลข 9 แถบผล ผ่าน" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Scene</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 7">
<li><span>ใน <b>BENTO Scene</b> การ์ด <b>ห้องร้อนเกิน 30 °C ต้องเตือน</b> กด <b>▷ เริ่ม</b> แล้วรอ</span></li>
<li><span>ใน <b>BENTO Scene</b> อ่านแถบผล (ที่ ×10 ใช้เวลาราว 1 นาที 12 วินาที)</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> การ์ดภารกิจขึ้น <b>ผ่าน</b></div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> TERMINAL ขึ้น <code>refused</code> แปลว่า IDE ยังไม่ได้จับคู่กับระบบที่เปิดอยู่ ให้จับคู่ใหม่ที่หน้าจับคู่ · BENTO IDE จำการจับคู่ครั้งล่าสุดเท่านั้น เปลี่ยนไปใช้อีกระบบ หรือกลับมาจากระบบอื่นที่จับคู่ไว้ ให้จับคู่ใหม่</div>

---

<!-- _class: sec -->

<div class="when">2:15 – 2:45 งานรวม</div>

# งานรวม อุปกรณ์ภาคสนามตัวแรก

<div class="lead">ฟังเสียงเครื่องจักร → ตัดสิน → เตือน → รับทราบ ทุกอย่างของวันนี้รวมในไฟล์เดียว</div>

<div class="flow"><b>timer 1<br>อ่าน 50 ms</b><i>→</i><b>timer 2<br>ตัดสิน 200 ms</b><i>→</i><b>timer 3<br>วาดจอ 500 ms</b><i>→</i><b>timer 4<br>รายงาน 3 วิ</b></div>

<div class="budget"><span>ไฟล์ <b><a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s03-eva-sense/examples/s03_field_watch.py" target="_blank">sessions/s03-eva-sense/examples/s03_field_watch.py</a></b></span><span>ระดับ <b>5</b></span></div>

<div class="shot"><img src="img/steps/s03/s03-p26-gap.webp" alt="จอ s03_field_watch.py สามสถานะ ปกติ เฝ้าดู เตือน เลขขั้นในภาพ" style="max-height:230px"></div>
<div class="credit">ภาพ ① ใช้โค้ดตามไฟล์ ภาพ ② ③ ถ่ายหลังแก้ <code>read_setpoint</code> ให้เกณฑ์ต่างจากลูกบิด POTEN (ใน Emulator ลูกบิดคุมทั้งเกณฑ์และเสียง) ตัวเลข level บนจอแกว่งเอง ±5</div>

---

## งานรวม (เปิดไฟล์): คัดลอกไฟล์ของคอร์สจาก GitHub ไปวางใน BENTO IDE

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/copy-1.webp" alt="เลข 1 ไฟล์ s03_field_watch.py บน GitHub เลข 2 ไอคอน Copy raw file เลข 3 แท็บ Python" style="max-height:360px"></div>
<div class="credit">ภาพจาก GitHub และ BENTO IDE</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>Chrome</b> เปิดลิงก์ <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s03-eva-sense/examples/s03_field_watch.py" target="_blank"><code>s03_field_watch.py</code></a> บน GitHub</span></li>
<li><span>ใน <b>Chrome</b> กดไอคอน <b>Copy raw file</b> ข้างปุ่ม Raw</span></li>
<li><span>ใน <b>BENTO IDE</b> กดแท็บ <b>Python</b></span></li>
</ol>
</div>
</div>

---

## งานรวม (เปิดไฟล์): คัดลอกไฟล์ของคอร์สจาก GitHub ไปวางใน BENTO IDE (ต่อ)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/copy-2.webp" alt="เลข 4 ตัวแก้โค้ด เลข 5 เลือกทั้งไฟล์ เลข 6 บรรทัด 1 หลังวาง" style="max-height:360px"></div>
<div class="credit">ภาพจาก GitHub และ BENTO IDE</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 3">
<li><span>ใน <b>BENTO IDE</b> คลิกในตัวแก้โค้ด</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Ctrl+A</b> (Mac <b>⌘A</b>) เลือกทั้งไฟล์</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Ctrl+V</b> (Mac <b>⌘V</b>) วางทับ</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> บรรทัด 1 ขึ้น <code># s03_field_watch.py</code> และไฟล์ยาว 189 บรรทัด</div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> ไฟล์นี้เป็นของคอร์ส ไม่มีใน Examples วางโดยไม่กด Ctrl+A ก่อน โค้ดเก่าจะค้างปนอยู่ในไฟล์</div>

---
## งานรวม: ฟังเสียงเครื่องจักร ตัดสิน เตือน รับทราบ

<style scoped>.play .steps{font-size:.68em} .play .see{font-size:.66em} .tip{font-size:.66em}</style>

<div class="play">
<div>
<div class="shot"><img src="img/course/s02-field-watch.webp" alt="s03_field_watch.py ใน BENTO Emulator: หัวจอ เฝ้าเครื่องด้วยเสียง eva-00 เกณฑ์เฝ้าดู 50/70 สถานะ ปกติ บรรทัด กด USER Button 1 เพื่อรับทราบการเตือน ปุ่ม Console สีเขียว และไฟ LED2 ติดในแผง HW" style="max-height:300px"></div>
<div class="credit">ภาพจาก BENTO Emulator (PSoC Edge Eval Kit) s03_field_watch.py สถานะปกติ บนบอร์ดจริงชื่อปุ่มในบรรทัดรับทราบอาจไม่ใช่ USER Button 1</div>
</div>
<div>
<p style="font-size:.7em;margin:.1em 0"><b>เปิด</b> <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s03-eva-sense/examples/s03_field_watch.py" target="_blank"><code>s03_field_watch.py</code></a> วางลงแท็บ <b>Python</b> ตามหน้าก่อน</p>
</div>
</div>

---

## งานรวม: ฟังเสียงเครื่องจักร ตัดสิน เตือน รับทราบ · ทำตาม

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/fw1-1.webp" alt="เลข 1 บรรทัด DEVICE_ID เลข 2 ปุ่ม Program to Device เลข 3 ปุ่ม Replace เลข 4 ปุ่ม OK ใต้ Upload Successful" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> บรรทัด 21 แก้ <code>DEVICE_ID = "eva-00"</code> เป็นเลขโต๊ะ เช่น <code>"eva-07"</code></span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
</ol>
</div>
</div>

---

## งานรวม: ฟังเสียงเครื่องจักร ตัดสิน เตือน รับทราบ · ทำตาม (ต่อ)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/fw1-2.webp" alt="เลข 5 ลูกบิด POTEN บน Eva Kit เลข 6 ปุ่ม USER BTN1 (SW2) บน Eva Kit" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ที่<b>บอร์ด</b> หมุนลูกบิดตั้งเกณฑ์ ทำเสียงให้ขึ้น <b>เฝ้าดู</b> แล้ว <b>เตือน!</b></span></li>
<li><span>ที่<b>บอร์ด</b> กดปุ่มที่จอบอกในบรรทัด <b>กด …</b> ไฟหยุดกะพริบ</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอขึ้น "เฝ้าเครื่องด้วยเสียง" และ TERMINAL พิมพ์บรรทัด <code>{"id": ...}</code> ทุก 3 วินาที ไม่มี error</div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> บอร์ดมีปัญหา: ใส่ <code>#</code> หน้าบรรทัด 152 กด <b>▶ Run on Emulator</b> เกณฑ์จะค้างที่ 50 / 70 แล้วหมุน POTEN แทนเสียง</div>

---

## งานรวม: เทียบ HYST 0 กับ 5

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/fw2-1.webp" alt="เลข 1 บรรทัด HYST เลข 2 ปุ่ม Program to Device เลข 3 ปุ่ม Replace เลข 4 ปุ่ม OK ใต้ Upload Successful" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> บรรทัด 24 แก้ <code>HYST = 5</code> เป็น <code>HYST = 0</code></span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
</ol>
</div>
</div>

---

## งานรวม: เทียบ HYST 0 กับ 5 (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/fw2-2.webp" alt="เลข 5 จอที่ป้ายสลับ เลข 6 บรรทัดใน Console เลข 7 บรรทัด HYST เลข 8 ปุ่ม Program to Device" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ที่<b>จอ</b> ทำให้ป้ายสลับ <b>ปกติ</b> กับ <b>เฝ้าดู</b> แล้วแตะปุ่ม <b>Console</b> สีเขียว</span></li>
<li><span>ที่<b>จอ</b> นับบรรทัด <b>ปกติ -&gt; เฝ้าดู</b> ใน 30 วินาที จดลงตาราง</span></li>
<li><span>ใน <b>BENTO IDE</b> แก้กลับเป็น <code>HYST = 5</code></span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
</ol>
</div>
</div>

---

## งานรวม: เทียบ HYST 0 กับ 5 (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/fw2-3.webp" alt="เลข 9 ปุ่ม Replace เลข 10 ปุ่ม OK ใต้ Upload Successful เลข 11 นับซ้ำ" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 8">
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>ที่<b>จอ</b> นับซ้ำที่ตำแหน่งเดิม จดลงตาราง</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> <b>ผ่านเมื่อ (บอร์ด ฉบับเต็ม)</b> โค้ชเห็น ① สามสถานะเปลี่ยนพร้อมไฟจริง ② กดรับทราบแล้วไฟหยุดกะพริบ ③ ตาราง HYST 0 กับ 5 มีเลขจริง<br><b>ผ่านเมื่อ (Emulator)</b> ① ป้ายเปลี่ยนครบสามสถานะตาม POTEN ② ป้ายขึ้น (รับทราบ) ③ ตาราง HYST 0 กับ 5 นับจาก Console และเขียนว่าได้จาก Emulator</div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> <b>ใช้จริง:</b> เฝ้าเสียงมอเตอร์หรือปั๊มตอนไม่มีคนอยู่ แบบฝึกการสั่นอยู่หน้าถัดไป TERMINAL ไม่มีบรรทัดแรก ๆ ให้ดูที่จอ หรือกด Ctrl+C แล้ว Run ซ้ำ</div>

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

<div class="shot"><img src="img/dots/s03/p40-shake-dots.webp" alt="Emulator แผง HW ช่อง TILT BMI270 และจอ s03_field_watch.py สถานะเปลี่ยนเมื่อเขย่า ตัวอักษร A B ในภาพ" style="max-height:170px"></div>

</div>
<div>
</div>
</div>

<div class="dots">

A `sensors.bmi270.motion()` → ปุ่ม Shake ในแผง HW ช่อง TILT · BMI270 (ภาพ A)
B `return min(100, int(abs(g - 9.8) * 20))` → เลขช่องแรกบนจอขึ้นถึง 100 แล้วป้ายเป็น เตือน! (ภาพ B)

</div>

---

## งานรวม (ต่อ): เปลี่ยนเป็นวัดการสั่น แล้วลองหน่วงการวาดจอ · ทำตาม

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/fw3-1.webp" alt="เลข 1 บรรทัด 142 เลข 2 บรรทัด 64 เลข 3 ปุ่ม Program to Device เลข 4 ปุ่ม Replace" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> บรรทัด 142 แก้ <code>level = mic.level()</code> เป็น <code>level = read_vibration()</code></span></li>
<li><span>ใน <b>BENTO IDE</b> ใต้บรรทัด 64 วางฟังก์ชัน <code>read_vibration</code> จากหน้าก่อน (ห้ามแตะส่วน 3)</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
</ol>
</div>
</div>

---

## งานรวม (ต่อ): เปลี่ยนเป็นวัดการสั่น แล้วลองหน่วงการวาดจอ · ทำตาม (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/fw3-2.webp" alt="เลข 5 ปุ่ม OK ใต้ Upload Successful เลข 6 บอร์ด Eva Kit เลข 7 บรรทัด DRAW_MS เลข 8 ปุ่ม Program to Device" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>ที่<b>บอร์ด</b> เขย่าบอร์ดแทนการทำเสียง</span></li>
<li><span>ใน <b>BENTO IDE</b> บรรทัด 27 แก้ <code>DRAW_MS = 500</code> เป็น <code>DRAW_MS = 5000</code></span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
</ol>
</div>
</div>

---

## งานรวม (ต่อ): เปลี่ยนเป็นวัดการสั่น แล้วลองหน่วงการวาดจอ · ทำตาม (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/fw3-3.webp" alt="เลข 9 ปุ่ม Replace เลข 10 ปุ่ม OK ใต้ Upload Successful เลข 11 ปุ่ม USER BTN1 (SW2) บน Eva Kit" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 8">
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>ที่<b>บอร์ด</b> กดปุ่มรับทราบ ดูว่ารับทันทีไหม แล้วบอกเหตุผล</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> เขย่าบอร์ดแล้วสถานะขยับจาก ปกติ ไปเฝ้าดูหรือเตือน ปุ่ม Shake ใน Emulator ขึ้น <b>เตือน!</b> สั้น ๆ ราว 1–2 วินาทีแล้วกลับเป็น ปกติ<br><b>บอร์ดมีปัญหา</b> กด <b>Run on Emulator</b> แล้วขยับ <b>TILT · BMI270</b> หรือ Shake ในแผง <b>HW</b><br><b>ผ่านเมื่อ</b> โค้ชเห็นว่าเขย่าแล้วสถานะเปลี่ยน และส่วน 3) ไม่ถูกแก้ตอนเปลี่ยนเซนเซอร์</div>
</div>
</div>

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

<div class="shot"><img src="img/dots/s03/p41-loop-dots.webp" alt="จอ s03_field_watch.py ความดังตอนนี้ สถานะ และรอบลูป" style="max-height:170px"></div>
<div class="credit">ภาพจาก BENTO Emulator <code>s03_field_watch.py</code></div>

<div class="dots">

A `level = mic.level()` → เลข ความดังตอนนี้ (ภาพ A)
B `new = judge(level, state, warn_at)` → ป้าย สถานะ (ภาพ B)
C `draw(level, warn_at, state, acked, loops)` → เลข รอบลูป (ภาพ C)

</div>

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
<div class="quest"><b class="lv">เพิ่มเติม A</b> ยืนยัน N รอบก่อนเปลี่ยนสถานะ เปิด <a href="https://ide.bentoedge.com/?example=aiot-s12-02-confirm-n" target="_blank"><code>aiot-s12-02-confirm-n</code></a> แล้วเพิ่มการยืนยัน 3 รอบให้ <code>judge()</code> ของงานรวม ใช้จริง: ห้องร้อนต้องไม่เตือนเพราะค่าเดียวที่กระโดด (ภารกิจ Scene <code>room_hot</code> ทำจริงในหน้าภารกิจ My Room)<br><b>ผ่านเมื่อ:</b> ตบมือครั้งเดียวไม่ทำให้ขึ้น "เตือน!" แต่เสียงดังต่อเนื่องยังเตือน</div>
</div>
<div>
<div class="shot"><img src="img/ex/aiot-s06-02-imu-fall-detection.webp" alt="จอตรวจการล้ม ลำดับสามขั้น ตกอิสระ กระแทก นิ่ง"></div>
<div class="quest"><b class="lv">เพิ่มเติม B</b> ตรวจการล้ม รัน <a href="https://ide.bentoedge.com/?example=aiot-s06-02-imu-fall-detection" target="_blank"><code>aiot-s06-02-imu-fall-detection</code></a> ปล่อยบอร์ดลงเบาะนุ่ม (บอร์ดมีปัญหา ใช้ <b>TILT</b> กับ Shake ในแผง <b>HW</b>) ใช้จริง: นาฬิกาเตือนผู้สูงอายุล้ม<br><b>ผ่านเมื่อ:</b> อธิบายได้ว่าทำไมต้องตรวจ "ตกอิสระ → กระแทก → นิ่ง" ตามลำดับ ดูแรงกระแทกอย่างเดียวไม่พอ</div>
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
<div class="shot"><img src="img/dots/s03/p43-pm-dots.webp" alt="จอ Eva Kit เตือนฝุ่น AQI 200 ระดับ 4 เริ่มมีผลกระทบต่อสุขภาพ" style="max-height:210px"></div>
<div class="credit">ภาพจาก BENTO Emulator ลูกบิดครึ่งทาง = 75.0 มคก./ลบ.ม.</div>
<div class="dots">

A `judge(avg, level)` → เลข ฝุ่นตอนนี้ / เฉลี่ย (ภาพ A)
B `band_of(pm)` → ป้าย ระดับ 4 (ภาพ B)

</div>
<div class="anim-in">
<p style="font-size:.78em"><b>ห้าระดับ:</b> ≤15 ดีมาก ≤25 ดี ≤37.5 ปานกลาง ≤75 เริ่มมีผลกระทบ เกิน 75 มีผลกระทบ</p>
<p style="font-size:.78em">ของจริงเฉลี่ย 24 ชม. ไฟล์นี้ย่อเหลือ 30 วินาที ช่วงเดียวกับ <a href="https://ide.bentoedge.com/?example=hmi-environment-air-quality" target="_blank"><code>hmi-environment-air-quality</code></a></p>
<p style="font-size:.78em"><b>ผ่านเมื่อ:</b> หมุนจาก 0 ขึ้นสุดเร็ว ๆ แล้วระดับค่อย ๆ ไต่ ไม่กระโดด และบอกได้ว่าเฉลี่ยยาวได้อะไร เสียอะไร</p>
</div>
</div>
</div>

---

<!-- nopic-ok: หน้ารายการตัวอย่างอ่านต่อ ไม่บังคับ -->
## ลองต่อเอง: ตัวอย่างเปิดโลกของคาบนี้ (ไม่บังคับ)

<div class="cols">
<div>
<div class="quest"><b class="lv">เปิดโลก</b> <a href="https://ide.bentoedge.com/?example=aiot-s05-02-capsense-menu-wet-hand&board=ifx.psoc_edge_e84.eval_epc2" target="_blank"><code>aiot-s05-02-capsense-menu-wet-hand</code></a> เมนูสี่รายการที่เลื่อนด้วยปุ่มสัมผัสสองปุ่ม และตอบกลับทุกครั้งด้วยจอ ไฟ และเสียง ใช้จริง: แผงตู้กดน้ำหรือเครื่องล้างจานที่ต้องเช็ดได้ทั้งแผง<br><b>ลองตอบ:</b> น้ำบนแผ่นสัมผัสทำให้เครื่องคิดว่ามีนิ้วแตะค้าง ไฟล์นี้รู้ได้อย่างไร</div>
</div>
<div>
<div class="quest"><b class="lv">LVGL ขั้น 2c</b> <a href="https://ide.bentoedge.com/?example=aiot-lvgl-sec2-eva-ex09-hw-gpio-dashboard&board=ifx.psoc_edge_e84.eval_epc2" target="_blank"><code>aiot-lvgl-sec2-eva-ex09-hw-gpio-dashboard</code></a> แผงเดียวที่มีทั้งสองทาง สวิตช์บนจอสั่ง LED ปุ่มจริงขึ้นสถานะบนจอ และลูกบิดหรี่หลอดน้ำเงิน<br><b>ลองตอบ:</b> ในลูปเดียว ไฟล์นี้ทำอะไรก่อนหลัง</div>
</div>
</div>

<div class="no"><b>โจทย์คิดต่อ: แสงเป็นบิต</b> ไฟเปิดแทน 1 ไฟปิดแทน 0 ถ้าบอร์ดหนึ่งกะพริบไฟเป็นจังหวะ อีกบอร์ดที่มีเซนเซอร์แสงจะถอดกลับเป็นข้อความได้อย่างไร ต้องตกลงอะไรกันก่อน (ยังไม่มีตัวอย่างสำเร็จรูปใน IDE วาดแผนลงใบงานพอ)</div>

---

<!-- emu-ok: ภารกิจสนามของฉันทำบน Emulator -->

## สนามของฉัน: เลือกเซนเซอร์ของ Eva Kit ที่แทนอุปกรณ์หน้างาน

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/mine-1.webp" alt="เลข 1 ปุ่ม Open in Python เลข 2 on_curtain_stop ในแผง OUTLINE เลข 3 บรรทัด return เลข 4 ปุ่มรันบน Emulator" style="max-height:330px"></div>
<div class="credit">ภาพจาก BENTO IDE ตัวอย่าง hmi-machine-control-scene-mid</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0;font-size:.62em">
<li><span>ใน <b>BENTO IDE</b> การ์ดตัวอย่างของกลุ่ม (เปิดจากลิงก์ id ในตาราง สนามของฉัน) กด <b>Open in Python</b></span></li>
<li><span>ใน <b>BENTO IDE</b> แผง <b>OUTLINE</b> เลื่อนลง คลิก <code>on_curtain_stop()</code> (กลุ่มอื่นใช้ <code>on_&lt;id ภารกิจของกลุ่ม&gt;()</code>)</span></li>
<li><span>ใน <b>BENTO IDE</b> อ่านบรรทัดใต้ <code>def</code> จดค่าที่ใช้ตัดสิน เช่น <code>L["lc"]</code> คือสถานะม่านแสง</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>▶ Run on Emulator</b></span></li>
</ol>
<div class="see" style="font-size:.62em"><b>เป้า</b> รู้ว่าภารกิจตัดสินจากค่าอะไร และเซนเซอร์ตัวไหนบน Eva Kit แทนค่านั้นได้</div>
</div>
</div>

<div class="warn" style="font-size:.6em"><b>กลุ่ม A</b> ใช้ลิงก์ <a href="https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid" target="_blank"><code>hmi-machine-control-scene-mid</code></a> เป็นตัวอย่างเฉพาะ Dev Kit ค้นจาก Eva ไม่เจอ ใช้ดูและลองใน Emulator เท่านั้น ห้ามส่งลงบอร์ด Eva · ตารางกลุ่มอยู่หน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/MY_SCENE_th.md" target="_blank">สนามของฉัน</a></div>

---

## สนามของฉัน (ต่อ): ลองเซนเซอร์ และเปิดระบบของกลุ่มใน Scene

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/mine-2.webp" alt="เลข 5 ลูกบิด POTEN เลข 6 ปุ่ม เปลี่ยนระบบ เลข 7 แถวระบบในรายการ เลข 8 หัวข้อวิธีต่อบอร์ดใหม่ เลข 9 กล่อง 5 บรรทัดสำหรับบอร์ดจริง ไม่ต้องคัดลอก" style="max-height:430px"></div>
<div class="credit">ภาพจาก BENTO Emulator และ BENTO Scene</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4;font-size:.62em">
<li><span>ใน <b>BENTO Emulator</b> แผง <b>HW</b> ลองขยับตัวที่จะใช้แทน: ลูกบิด <b>POTEN</b> (A), <b>CAPSENSE</b> (B) หรือ <b>TILT</b> (C)</span></li>
<li><span>ใน <b>BENTO Scene</b> กด <b>เปลี่ยนระบบ</b> ที่แถบบน</span></li>
<li><span>ใน <b>BENTO Scene</b> เลื่อนรายการ คลิกแถวระบบของกลุ่มตามตาราง สนามของฉัน (ภาพคือแถว ฟาร์มผัก)</span></li>
<li><span>Scene ต้องเปิดระบบตรงกับตัวอย่าง · ถ้าจับคู่ครั้งล่าสุดไม่ใช่ระบบนี้: ถ้า Scene แชร์ให้บอร์ดอยู่แล้ว ไม่ต้องเปลี่ยนการเชื่อมต่อ จับคู่ได้เลย ถ้ายังไม่แชร์ ให้ตั้งเป็น <b>เครื่องนี้เท่านั้น</b> ก่อน › กด <b>จับคู่ BENTO IDE</b> › ปล่อย <code>SCENE_IP</code> ว่าง (ขั้นเต็มอยู่ในคาบ 1 กิจกรรม 1)</span></li>
<li><span>ไม่ต้องคัดลอกกล่อง 5 บรรทัด กล่องนี้ใช้กับบอร์ดจริง</span></li>
</ol>
</div>
</div>

---

<!-- emu-ok: ภารกิจสนามของฉันทำบน Emulator -->

## สนามของฉัน (ต่อ): ต่อ Emulator กับ Scene

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/mine-3.webp" alt="เลข 10 และ 11 บรรทัดบนสุดของโค้ด (ภาพนี้ถ่ายตอนยังวาง 5 บรรทัด ตอนนี้ปล่อย SCENE_IP ว่างไว้) เลข 12 ปุ่มรันบน Emulator เลข 13 ปุ่ม Allow" style="max-height:330px"></div>
<div class="credit">ภาพจาก BENTO IDE และ Chrome</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 9;font-size:.62em">
<li><span>ใน <b>BENTO IDE</b> ดูบรรทัด 1 ยังเป็น <code>SCENE_IP = ""</code> ไม่ต้องแก้ (ภาพนี้ถ่ายตอนยังวาง 5 บรรทัด)</span></li>
<li><span>ไม่ต้องวาง 5 บรรทัด IDE ใส่ที่อยู่และพอร์ตให้เองตอนกด <b>Run on Emulator</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>▶ Run on Emulator</b> อีกครั้ง</span></li>
<li><span>ใน <b>Chrome</b> หน้าต่าง <b>Access other apps and services on this device</b> กด <b>Allow</b></span></li>
</ol>
<div class="see" style="font-size:.62em">ระหว่างจอขึ้น SIM ค่าใน <code>on_*()</code> มาจากตัวสร้างค่าจำลอง ขยับ POTEN ยังไม่เปลี่ยนค่า ทำขั้น 8–13 ก่อน</div>
</div>
</div>

---

## สนามของฉัน (ต่อ): เริ่มภารกิจใน Scene

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/mine-4.webp" alt="เลข 14 แท็บ ภารกิจ เลข 15 ปุ่ม เริ่ม" style="max-height:300px"></div>
<div class="credit">ภาพจาก BENTO Scene</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 13;font-size:.62em">
<li><span>ใน <b>BENTO Scene</b> แผงล่างขวา กดแท็บ <b>ภารกิจ</b></span></li>
<li><span>ใน <b>BENTO Scene</b> การ์ดภารกิจของกลุ่ม กด <b>▷ เริ่ม</b> แล้วรอ (ภาพเป็นการ์ดภารกิจห้อง)</span></li>
</ol>
<div class="see" style="font-size:.62em"><b>ควรเห็น</b> การ์ดภารกิจแสดงผลตรวจ โค้ชเฉลยบนจอ<br><b>ผ่านเมื่อ</b> ตาราง 3 ช่อง: ค่าที่ใช้ตัดสิน (ขั้น 3), อุปกรณ์จริงในหน้างาน, เซนเซอร์ Eva Kit ที่แทน พร้อมภาพแท็บภารกิจ</div>
</div>
</div>

<div class="warn" style="font-size:.6em">ทำไมถึงเห็นแบบนี้: การ์ดภารกิจขึ้น ผ่าน เมื่อค่าที่บอร์ดรายงานผ่านทุกจุดตรวจตามเวลาที่ภารกิจกำหนด</div>

---

## สนามของฉัน: เลือกเซนเซอร์ของ Eva Kit ที่แทนอุปกรณ์หน้างาน (ต่อ)

<div class="duo"><figure><img src="img/dots/s03/p45-outline-dots.webp" alt="แผง OUTLINE และฟังก์ชัน on_curtain_stop" style="max-height:235px"></figure><figure><img src="img/dots/s03/hw-mine.webp" alt="Virtual Hardware Console: A POTEN B CAPSENSE C TILT" style="max-height:235px"></figure></div>
<div class="credit">ภาพจาก BENTO IDE และ Emulator ตัวอย่าง hmi-machine-control-scene-mid ซ้าย A ชื่อฟังก์ชันที่ถูกเลือกใน OUTLINE B ฟังก์ชันที่ตอบภารกิจ ขวา แผง HW ของ Emulator (ไม่ใช่ Scene) A POTEN B CAPSENSE C TILT</div>

<div class="tip" style="font-size:.66em"><b>ต่อในสนามของฉัน 3 บรรทัด</b> ① สัมภาษณ์คนหน้างาน (ใบงาน <code>design-thinking/dt-1-empathize_th.md</code>) เพิ่มคำถาม "รู้ได้อย่างไรว่าเครื่อง ห้อง หรือคนผิดปกติ ใช้ตา หู หรือมือ" จดคำพูดจริง ไม่จดชื่อ ② ผสมจริง + จำลอง: จด 1 บรรทัดว่าค่าจาก Eva แทนเซนเซอร์ตัวไหนใน Scene (หน่วย ช่วงค่า) ขั้นเต็มอยู่คาบ 5 ③ กราฟ flow rate: flow = ระดับที่เปลี่ยน ÷ เวลา ลองคิดจากระดับถังของ <a href="https://ide.bentoedge.com/?example=tiny-tank" target="_blank"><code>tiny-tank</code></a> แล้ววาดด้วย <code>ui.Chart</code></div>

---

<!-- dense-ok: หน้าคลิปสร้างจาก tools/add_clips.py การ์ดหัวข้อชุดเดียว -->
<!-- nopic-ok: หน้ารายการคลิป -->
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

<!-- nopic-ok: หน้าการบ้าน วิดีโอ -->
## การบ้าน: ดูวิดีโอ 3 เรื่อง ตอบเรื่องละ 1 คำถาม

<div class="trio">
<!-- video:IvU8m_30iK0 -->
<div><iframe width="300" height="169" src="https://www.youtube.com/embed/IvU8m_30iK0" title="What is Switch Bounce and How to Debounce – ATM | Digi-Key Electronics" loading="lazy" frameborder="0" allowfullscreen></iframe>
<p style="font-size:.6em;margin:.2em 0"><b>What is Switch Bounce and How to Debounce – ATM | Digi-Key Electronics</b><br>ช่อง DigiKey ราว 3 นาที <a href="https://www.youtube.com/watch?v=IvU8m_30iK0" target="_blank" rel="noopener">youtube.com/watch?v=IvU8m_30iK0</a></p>
<p style="font-size:.6em;margin:.2em 0"><b>ดูแล้วตอบ:</b> ถ้าไม่ debounce ปุ่มบน Eva Kit กดครั้งเดียวอาจถูกนับเป็นกี่ครั้ง และจะกระทบงานเราอย่างไร</p></div>
<!-- /video:IvU8m_30iK0 -->
<!-- video:GYd6gmAnNn4 -->
<div><iframe width="300" height="169" src="https://www.youtube.com/embed/GYd6gmAnNn4" title="Temperature hysteresis" loading="lazy" frameborder="0" allowfullscreen></iframe>
<p style="font-size:.6em;margin:.2em 0"><b>Temperature hysteresis</b><br>ช่อง Texas Instruments ราว 7 นาที <a href="https://www.youtube.com/watch?v=GYd6gmAnNn4" target="_blank" rel="noopener">youtube.com/watch?v=GYd6gmAnNn4</a></p>
<p style="font-size:.6em;margin:.2em 0"><b>ดูแล้วตอบ:</b> ถ้าตั้งเตือนที่ค่าเดียวพอดี แล้วค่าลูกบิดสั่นอยู่แถวนั้น จะเกิดอะไรกับข้อความที่ส่งออกไป</p></div>
<!-- /video:GYd6gmAnNn4 -->
<!-- video:oq1fLK5vn-g -->
<div><iframe width="300" height="169" src="https://www.youtube.com/embed/oq1fLK5vn-g" title="Why MicroPython is a Game Changer for Embedded Engineers" loading="lazy" frameborder="0" allowfullscreen></iframe>
<p style="font-size:.6em;margin:.2em 0"><b>Why MicroPython is a Game Changer for Embedded Engineers</b><br>ช่อง SparkFun Electronics ราว 8 นาที <a href="https://www.youtube.com/watch?v=oq1fLK5vn-g" target="_blank" rel="noopener">youtube.com/watch?v=oq1fLK5vn-g</a></p>
<p style="font-size:.6em;margin:.2em 0"><b>ดูแล้วตอบ:</b> งานอ่านเซนเซอร์วันนี้ ส่วนไหนที่ลองใน REPL ก่อนจะช่วยให้เราหาเกณฑ์ได้เร็วขึ้น</p></div>
<!-- /video:oq1fLK5vn-g -->
</div>

<div class="clip"><b>คลิปประจำสัปดาห์ที่ 3</b> หัวข้อที่โค้ชสุ่มให้อยู่หน้าก่อน (a1–a5) ทำคลิปไม่เกิน 2:00 นาที ส่งที่ space.bentoedge.com ก่อนคาบ 4</div>

---

## ด่านของคาบ: โค้ชติ๊ก 3 ข้อ

![bg right:28% contain](img/dots/s03/p49-ex07.webp)

<div class="think"><b>ด่าน 0 (กิจกรรม 0)</b> การ์ดบอร์ดจริงของฉันใน <b>Scene</b> ค่าเปลี่ยนตามมือ โชว์เพื่อน 1 คน</div>

<div class="quest" style="font-size:.86em">
<p>☐ <b>1 ขอบ</b> กดค้าง 1 ครั้ง ตัวนับขึ้น 1 และชี้บรรทัด <code>if down != was_down:</code> ได้ (กิจกรรม 1)</p>
<p>☐ <b>2 จอกับของจริง</b> แตะจอแล้วไฟติด กดปุ่มจริงแล้วป้ายบนจอเปลี่ยน และชี้บรรทัดที่รับ event ได้ (กิจกรรม 2)</p>
<p>☐ <b>3 ลูปไม่หลับยาว</b> ตาราง LOOP_MS 100 กับ 5000 มีเลขจริง และบอกได้ว่าทำไม 5000 พลาดการกด (กิจกรรม 4)</p>
</div>

<div class="cols">
<div>
<div class="goal"><b>แฟ้มหลักฐาน 3 ชิ้น</b><br>1. ภาพจองานรวมที่ป้ายขึ้น เฝ้าดู หรือ เตือน!<br>2. ตาราง LOOP_MS และตาราง HYST 0 กับ 5 พร้อมบอกว่าได้จากบอร์ดหรือ Emulator<br>3. คำอธิบาย 2 บรรทัดว่าทำไมสองเกณฑ์สลับน้อยกว่า</div>
</div>
<div>
<div class="coach"><b>ไปต่อ 1 ข้อ</b> โค้ชเขียน 1 บรรทัดในแฟ้มหลักฐาน ว่าคาบหน้าควรลองอะไรเพิ่ม<br>ข้อไหนยังไม่ผ่าน ดูกล่อง "ถ้าไม่เห็นแบบนี้" ติดแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย</div>
</div>
</div>

---

## สรุปท้ายคาบ (5 นาที)

<div class="cols">
<div>

<p><code>s03 | กิจกรรม _ | มั่นใจ _/5 | ติด: ___ | ต่อไป: ___</code></p>

**กฎหนึ่งบรรทัดของวันนี้**

<ul class="anim-in">
<li>นับ <b>ขอบ</b> ไม่นับระดับ</li>
<li>ลูกบิดใช้ <b>deadband</b> และยึดปลาย 0 กับ 100</li>
<li>ถาม <b>ถึงเวลาหรือยัง</b> ไม่ใช่หลับรอ ใช้ <code>ticks_diff</code></li>
<li>เกณฑ์มาจาก <b>ห้องเงียบของโต๊ะเรา</b></li>
<li><b>ลอจิกตัดสินใจ</b> ไม่แตะฮาร์ดแวร์ สองเกณฑ์ (hysteresis)</li>
</ul>

</div>
<div class="c40">

<div class="goal">

**ก่อนคาบ 4**
- ส่งคลิปสัปดาห์ที่ 3 ที่ space.bentoedge.com
- สัมภาษณ์คนหน้างาน
- ใน BENTO IDE กด Examples พิมพ์ `hmi-ai-cough-monitor` กด Open in Python ส่งลง Eva Kit ด้วย Program to Device (บอร์ดมีปัญหา: ใน BENTO Emulator)

</div>

<div class="shot"><img src="img/ex/hmi-ai-cough-monitor.webp" alt="จอเฝ้าเสียงไอ ผลของโมเดลในบอร์ด" style="max-height:190px"></div>
<div class="credit">ภาพจาก BENTO Emulator <a href="https://ide.bentoedge.com/?example=hmi-ai-cough-monitor" target="_blank">hmi-ai-cough-monitor</a> (คาบ 4)</div>

</div>
</div>

---

<!-- _class: sec -->

<!-- nopic-ok: หน้าปิดท้าย -->
# เจอกันคาบ 4

<div class="lead">คาบหน้า: Edge AI บน Eva Kit โมเดลเสียงและท่าทางในบอร์ด ที่ตอบได้ว่า "ไม่แน่ใจ"</div>

---

<!-- _class: sec -->
<div class="when">ทำมาก่อนคาบ 3 · ในห้องไม่สอนซ้ำ</div>
<!-- nopic-ok: หน้าแบ่งส่วนเตรียมตัว -->
<!-- emu-ok: ทำที่บ้าน ไม่มีบอร์ด -->

# เตรียมตัวก่อนคาบ 3: ลองเล่น 1–3 ด้วย Emulator

<div class="lead">ที่บ้านไม่มีบอร์ด: เปิดตัวอย่างตามขั้น แล้วกด <b>▶ Run on Emulator</b> แทนขั้น Connect, Program to Device, Replace และ Upload Successful · ที่บอร์ดและที่จอ = แผง <b>HW</b> และจอจำลอง<br>
<b>ลองเล่น 1 ปุ่ม</b> แยก "กดอยู่" กับ "เพิ่งกด" · <b>ลองเล่น 2 ลูกบิด</b> ส่งข้อความน้อยลงด้วย deadband · <b>ลองเล่น 3 ลูป</b> ลูปที่ส่งทุก 5 วินาทียังฟังปุ่ม</div>

---
## ลองเล่น 1 ปุ่มเดียว อ่านได้ 3 แบบ: ระดับ → ขอบ → รูปแบบ

<div class="play">
<div>
<div class="shot"><img src="img/course/s02-button-press.webp" alt="BENTO IDE รัน button-press บน Emulator กรอบ 1 ปุ่ม Run on Emulator กรอบ 2 กด USER BTN 1 ค้างไว้แล้วไฟ RGB ติด กรอบ 3 บรรทัด 10 ถึง 11 ลูป for ที่เรียก is_pressed" style="max-height:235px"></div>
<div class="credit">ภาพจาก BENTO IDE + BENTO Emulator <a href="https://ide.bentoedge.com/?example=button-press" target="_blank">button-press</a> ขณะกด USER BTN 1 ค้าง เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<div class="think"><b>ทายก่อนรัน</b> กด USER BTN 1 ค้างไว้ ไฟ RGB จะติดค้าง กะพริบ หรือติดแวบเดียว</div>
</div>
</div>

---

## ลองเล่น 1 ปุ่มเดียว อ่านได้ 3 แบบ: ระดับ → ขอบ → รูปแบบ (ต่อ)

<div class="play">
<div>
<div class="fig"><svg viewBox="0 0 1000 315" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:150px" role="img" aria-label="ปุ่มหนึ่งปุ่มอ่านได้สามแบบ ระดับคือกดอยู่ไหม ขอบคือเพิ่งกด รูปแบบต้องดูเวลา">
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
</svg></div>
<img src="img/dots/s03/p08-press-dots.webp" alt="แผง HW ปุ่ม USER BTN 1 กับไฟ RGB ที่ติดตอนกดค้าง" style="height:120px;width:auto">
<div class="credit">ภาพจาก BENTO Emulator ตัวอย่าง button-press</div>
</div>
<div>
<div class="dots">

A `gpio.button(0).is_pressed()` → ปุ่ม USER BTN 1 ที่กดค้าง (ภาพ A)
B `gpio.led(2).on()` → ไฟ RGB ในแผง HW ติดตลอดที่กดค้าง (ภาพ B)

</div>
</div>
</div>

---

## ลองเล่น 1 ปุ่มเดียว อ่านได้ 3 แบบ: ระดับ → ขอบ → รูปแบบ · ทำตาม

<div class="boardcheck" style="background:#fff3e0;border-left:6px solid #ef6c00;border-radius:6px;padding:.1em .5em;margin:.1em 0;font-size:.6em"><b>เช็กก่อนต่อ:</b> จอบอร์ด › BENTO Playground ยังมีโปรแกรมเก่า? ลบก่อน (ถังขยะ › Tap again)</div>

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/play1-1.webp" alt="เลข 1 การ์ด PSoC Edge Eval Kit เลข 2 ปุ่มกากบาทปิดหน้า Welcome เลข 3 ปุ่ม Connect เลข 4 แถว KitProg3 CMSIS-DAP" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE, Chrome และ BENTO Emulator</div>
</div>
<div>
<!-- emu-ok: ทำก่อนคาบที่บ้าน -->
<div class="tip" style="font-size:.62em;margin:0 0 .2em">ทำที่บ้าน: ใช้ <b>▶ Run on Emulator</b> แทน Connect, Program to Device, Replace, Upload Successful</div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> หน้า <b>Welcome</b> คลิกการ์ด <b>PSoC Edge Eval Kit</b> (ถ้าแถบล่างซ้ายขึ้นชื่อนี้แล้ว ข้ามขั้นนี้และขั้นถัดไป)</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>×</b> มุมขวาบนของหน้า Welcome</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Connect</b> มุมขวาบน (ถ้าขึ้น <b>Connected</b> แล้ว ข้ามไปขั้น Examples)</span></li>
<li><span>ใน <b>Chrome</b> หน้าต่างเลือกพอร์ต คลิกแถว <b>KitProg3 CMSIS-DAP</b></span></li>
</ol>
</div>
</div>

---

## ลองเล่น 1 ปุ่มเดียว อ่านได้ 3 แบบ: ระดับ → ขอบ → รูปแบบ · ทำตาม (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/play1-2.webp" alt="เลข 5 ปุ่ม Connect ในหน้าต่างเลือกพอร์ต เลข 6 ปุ่ม Examples เลข 7 ช่อง Search examples เลข 8 การ์ดของตัวอย่าง" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE, Chrome และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>Chrome</b> กดปุ่ม <b>Connect</b> ของหน้าต่างนั้น</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>Button Press</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>กดปุ่มแล้วไฟติด (Button Press Check)</b></span></li>
</ol>
</div>
</div>

---

## ลองเล่น 1 ปุ่มเดียว อ่านได้ 3 แบบ: ระดับ → ขอบ → รูปแบบ · ทำตาม (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/play1-3.webp" alt="เลข 9 ปุ่ม Open in Python เลข 10 ปุ่ม Program to Device เลข 11 ปุ่ม Replace เลข 12 ปุ่ม OK ใต้ Upload Successful" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE, Chrome และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 8">
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
</ol>
</div>
</div>

---

## ลองเล่น 1 ปุ่มเดียว อ่านได้ 3 แบบ: ระดับ → ขอบ → รูปแบบ · ทำตาม (ต่อ 3)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/play1-4.webp" alt="เลข 13 ปุ่ม USER BTN1 (SW2) บน Eva Kit เลข 14 บรรทัด 10 ถึง 11" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO IDE, Chrome และ BENTO Emulator</div>

<div class="dots" style="font-size:.6em">

`gpio.button(0).is_pressed()` → ปุ่ม USER BTN 1 ที่กดค้าง (ในภาพ เลข 13)
`gpio.led(2).on()` → ไฟ RGB บนบอร์ดติดตลอดที่กดค้าง (บรรทัด 12 ในภาพ)

</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 12">
<li><span>ที่<b>บอร์ด</b> กด <b>USER BTN 1</b> (SW2) ค้างไว้ ดูไฟ RGB แล้วปล่อย</span></li>
<li><span>ใน <b>BENTO IDE</b> หาบรรทัด 10–11 ที่เรียก <code>is_pressed()</code> แล้วคิดต่อ: ถ้าจะนับครั้ง ต้องจำค่าอะไรของรอบก่อน</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ไฟติดตลอดที่กดค้าง นี่คือ <b>ระดับ</b> ยังนับครั้งไม่ได้ กิจกรรม 1 จะนับด้วย <b>ขอบ</b></div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> โปรแกรมอ่านปุ่มแค่ราว 4 วินาที กดไม่ทันให้กด <b>Program to Device</b> ใหม่ (บน Emulator ถ้าแผง Virtual Hardware Console ไม่ขึ้น กด <b>HW</b>)</div>

---

## ลองเล่น 2 ลูกบิดคือเลขที่สั่นตลอด: deadband + ยึดขอบ

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-s05-03-pot-setpoint-deadband.webp" alt="จอลูกบิดตั้งอุณหภูมิ เส้นค่าดิบกับเส้นขั้นบันได และบรรทัดอ่านกี่ครั้ง รายงานกี่ครั้ง" style="max-height:220px"></div>
<div class="credit">ภาพจาก BENTO Emulator <a href="https://ide.bentoedge.com/?example=aiot-s05-03-pot-setpoint-deadband&board=ifx.psoc_edge_e84.eval_epc2" target="_blank">aiot-s05-03-pot-setpoint-deadband</a></div>
<div class="fig"><svg viewBox="0 0 1000 305" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:150px" role="img" aria-label="ลูกบิดหมุนจาก 20 ไป 98 เปอร์เซ็นต์ ค่าดิบสั่นตลอด ค่าที่รายงานเป็นขั้นบันไดและยึดปลายสเกลที่ 100">
<g stroke="#b0bec5" stroke-width="2" stroke-dasharray="6 6"><path d="M390 270.0 H960"/><path d="M390 49.99999999999997 H960"/></g>
<g font-size="14" fill="#78909c"><text x="382" y="275.0" text-anchor="end">0 %</text><text x="382" y="54.99999999999997" text-anchor="end">100 %</text></g>
<polyline points="390.0,227.7 393.0,229.4 396.0,224.5 399.0,230.1 402.1,225.7 405.1,227.3 408.1,230.3 411.1,225.9 414.1,230.5 417.1,226.6 420.2,230.2 423.2,230.0 426.2,226.7 429.2,222.8 432.2,229.6 435.2,228.7 438.3,224.8 441.3,221.7 444.3,225.3 447.3,227.0 450.3,221.4 453.3,230.4 456.3,222.5 459.4,228.0 462.4,229.4 465.4,229.7 468.4,227.9 471.4,222.9 474.4,229.1 477.5,225.2 480.5,224.7 483.5,227.2 486.5,225.5 489.5,230.2 492.5,230.3 495.6,228.8 498.6,224.3 501.6,226.7 504.6,227.8 507.6,225.2 510.6,226.5 513.7,227.9 516.7,223.2 519.7,224.1 522.7,228.5 525.7,225.3 528.7,225.8 531.7,222.4 534.8,223.8 537.8,228.1 540.8,221.4 543.8,229.7 546.8,226.8 549.8,223.5 552.9,229.4 555.9,226.1 558.9,230.5 561.9,223.5 564.9,219.5 567.9,218.3 571.0,212.4 574.0,214.8 577.0,208.1 580.0,206.0 583.0,203.1 586.0,201.3 589.0,194.6 592.1,190.5 595.1,192.1 598.1,187.2 601.1,190.0 604.1,180.8 607.1,178.3 610.2,171.9 613.2,170.5 616.2,172.7 619.2,168.7 622.2,162.9 625.2,166.2 628.3,158.9 631.3,158.7 634.3,156.2 637.3,153.7 640.3,143.8 643.3,147.0 646.3,142.8 649.4,138.4 652.4,130.7 655.4,135.3 658.4,128.7 661.4,124.7 664.4,118.5 667.5,116.1 670.5,112.6 673.5,115.3 676.5,110.9 679.5,108.4 682.5,100.3 685.6,96.6 688.6,101.4 691.6,98.1 694.6,94.5 697.6,91.5 700.6,86.0 703.7,82.0 706.7,82.1 709.7,81.6 712.7,74.6 715.7,72.0 718.7,67.1 721.7,60.3 724.8,59.8 727.8,58.5 730.8,54.5 733.8,52.7 736.8,58.7 739.8,50.5 742.9,51.7 745.9,50.8 748.9,51.5 751.9,55.4 754.9,55.4 757.9,58.2 761.0,53.1 764.0,58.6 767.0,58.6 770.0,57.2 773.0,57.7 776.0,55.9 779.0,58.7 782.1,59.2 785.1,57.8 788.1,58.3 791.1,55.7 794.1,59.0 797.1,50.8 800.2,53.3 803.2,57.8 806.2,56.8 809.2,55.9 812.2,55.7 815.2,58.1 818.3,51.0 821.3,50.0 824.3,54.7 827.3,54.6 830.3,58.4 833.3,58.3 836.3,55.9 839.4,56.7 842.4,51.2 845.4,57.7 848.4,59.0 851.4,50.0 854.4,54.1 857.5,57.8 860.5,54.0 863.5,59.0 866.5,54.1 869.5,50.0 872.5,50.9 875.6,52.5 878.6,56.7 881.6,55.7 884.6,57.6 887.6,51.8 890.6,54.1 893.7,51.7 896.7,56.0 899.7,57.1 902.7,51.4 905.7,50.0 908.7,51.0 911.7,51.4 914.8,51.3 917.8,52.1 920.8,57.0 923.8,54.2 926.8,55.8 929.8,59.0 932.9,59.0 935.9,56.5 938.9,56.7 941.9,52.5 944.9,50.0 947.9,54.9 951.0,50.2 954.0,50.0 957.0,50.0 960.0,55.7" fill="none" stroke="#90caf9" stroke-width="2.5"/>
<polyline points="390.0,226.0 393.0,226.0 396.0,226.0 399.0,226.0 402.1,226.0 405.1,226.0 408.1,226.0 411.1,226.0 414.1,226.0 417.1,226.0 420.2,226.0 423.2,226.0 426.2,226.0 429.2,226.0 432.2,226.0 435.2,226.0 438.3,226.0 441.3,226.0 444.3,226.0 447.3,226.0 450.3,226.0 453.3,226.0 456.3,226.0 459.4,226.0 462.4,226.0 465.4,226.0 468.4,226.0 471.4,226.0 474.4,226.0 477.5,226.0 480.5,226.0 483.5,226.0 486.5,226.0 489.5,226.0 492.5,226.0 495.6,226.0 498.6,226.0 501.6,226.0 504.6,226.0 507.6,226.0 510.6,226.0 513.7,226.0 516.7,226.0 519.7,226.0 522.7,226.0 525.7,226.0 528.7,226.0 531.7,226.0 534.8,226.0 537.8,226.0 540.8,226.0 543.8,226.0 546.8,226.0 549.8,226.0 552.9,226.0 555.9,226.0 558.9,226.0 561.9,226.0 564.9,226.0 567.9,226.0 571.0,226.0 571.0,212.8 574.0,212.8 577.0,212.8 580.0,212.8 583.0,212.8 586.0,212.8 586.0,201.8 589.0,201.8 592.1,201.8 592.1,190.8 595.1,190.8 598.1,190.8 601.1,190.8 604.1,190.8 607.1,190.8 607.1,177.6 610.2,177.6 613.2,177.6 616.2,177.6 619.2,177.6 622.2,177.6 622.2,162.2 625.2,162.2 628.3,162.2 631.3,162.2 634.3,162.2 637.3,162.2 640.3,162.2 640.3,144.6 643.3,144.6 646.3,144.6 649.4,144.6 652.4,144.6 652.4,131.4 655.4,131.4 658.4,131.4 661.4,131.4 664.4,131.4 664.4,118.2 667.5,118.2 670.5,118.2 673.5,118.2 676.5,118.2 679.5,118.2 682.5,118.2 682.5,100.6 685.6,100.6 688.6,100.6 691.6,100.6 694.6,100.6 697.6,100.6 700.6,100.6 700.6,85.2 703.7,85.2 706.7,85.2 709.7,85.2 712.7,85.2 715.7,85.2 715.7,72.0 718.7,72.0 721.7,72.0 721.7,61.0 724.8,61.0 727.8,61.0 730.8,61.0 733.8,61.0 736.8,61.0 739.8,61.0 742.9,61.0 745.9,61.0 748.9,61.0 751.9,61.0 754.9,61.0 757.9,61.0 761.0,61.0 764.0,61.0 767.0,61.0 770.0,61.0 773.0,61.0 776.0,61.0 779.0,61.0 782.1,61.0 785.1,61.0 788.1,61.0 791.1,61.0 794.1,61.0 797.1,61.0 800.2,61.0 803.2,61.0 806.2,61.0 809.2,61.0 812.2,61.0 815.2,61.0 818.3,61.0 821.3,61.0 824.3,61.0 827.3,61.0 830.3,61.0 833.3,61.0 836.3,61.0 839.4,61.0 842.4,61.0 845.4,61.0 848.4,61.0 851.4,61.0 854.4,61.0 857.5,61.0 860.5,61.0 863.5,61.0 866.5,61.0 869.5,61.0 872.5,61.0 875.6,61.0 878.6,61.0 881.6,61.0 884.6,61.0 887.6,61.0 890.6,61.0 893.7,61.0 896.7,61.0 899.7,61.0 902.7,61.0 905.7,61.0 908.7,61.0 911.7,61.0 914.8,61.0 917.8,61.0 920.8,61.0 923.8,61.0 926.8,61.0 929.8,61.0 932.9,61.0 935.9,61.0 938.9,61.0 941.9,61.0 944.9,61.0 947.9,61.0 951.0,61.0 954.0,61.0 957.0,61.0 960.0,61.0" fill="none" stroke="#1565c0" stroke-width="4"/>
<text x="400" y="208" font-size="15" fill="#1565c0">ไม่แตะ แต่ค่าดิบยังสั่น ค่าที่รายงานนิ่ง</text>
<text x="960" y="26" font-size="15" fill="#c62828" text-anchor="end">หมุนสุดได้แค่ 98 → ยึดเป็น 100</text>
<g font-size="15"><rect x="400" y="290" width="22" height="4" fill="#90caf9"/><text x="430" y="297" fill="#37474f">ค่าดิบ</text><rect x="520" y="289" width="22" height="6" fill="#1565c0"/><text x="550" y="297" fill="#37474f">ค่าที่รายงาน (ขั้นบันได)</text></g>
<circle cx="170" cy="160" r="104" fill="#eceff1"/>
<path d="M 96.5 233.5 A 104 104 0 1 1 243.5 233.5" fill="none" stroke="#b0bec5" stroke-width="6"/>
<g><animateTransform attributeName="transform" type="rotate" dur="9s" repeatCount="indefinite" values="-81.0 170 160;-81.0 170 160;129.60000000000002 170 160;129.60000000000002 170 160" keyTimes="0;0.276;0.552;1"/><circle cx="170" cy="160" r="78" fill="#37474f"/><rect x="164" y="88" width="12" height="44" rx="6" fill="#ffd54f"/></g>
<text x="170" y="296" font-size="18" font-weight="700" fill="#37474f" text-anchor="middle">ลูกบิด POTEN</text>
<g><animateMotion dur="9s" repeatCount="indefinite" path="M0 0 H570" keyPoints="0;1;1" keyTimes="0;0.92;1" calcMode="linear"/><rect x="390" y="30" width="610" height="250" fill="#fff" opacity=".8"/><line x1="390" y1="30" x2="390" y2="280" stroke="#124e78" stroke-width="2" stroke-dasharray="5 5"/></g>
</svg></div>
<div class="credit">ตัวเลขในภาพวาดเป็นตัวอย่าง หมุนสุดได้แค่ 98 จึงยึดเป็น 100</div>
</div>
<div>
<div class="think"><b>ทายก่อนรัน</b> ปล่อยลูกบิดไว้เฉย ๆ โปรแกรมจะรายงานค่าใหม่บ่อยแค่ไหน</div>
</div>
</div>

---

## ลองเล่น 2 ลูกบิดคือเลขที่สั่นตลอด: deadband + ยึดขอบ (ต่อ)

![bg right:34% contain](img/dots/s03/p10-pot-count.webp)

<div class="play" style="display:block">
</div>

---

## ลองเล่น 2 ลูกบิดคือเลขที่สั่นตลอด: deadband + ยึดขอบ · ทำตาม

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/play2-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<!-- emu-ok: ทำก่อนคาบที่บ้าน -->
<div class="tip" style="font-size:.62em;margin:0 0 .2em">ทำที่บ้าน: ใช้ <b>▶ Run on Emulator</b> แทน Connect, Program to Device, Replace, Upload Successful</div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>Pot setpoint</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>ลูกบิดตั้งค่าพร้อมแถบตาย (Pot setpoint with dead-band)</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
</ol>
</div>
</div>

---

## ลองเล่น 2 ลูกบิดคือเลขที่สั่นตลอด: deadband + ยึดขอบ · ทำตาม (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/play2-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 ลูกบิด POTEN บน Eva Kit" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>ที่<b>บอร์ด</b> หมุน <b>POTEN</b> ช้า ๆ แล้วปล่อยมือ ดูเส้นค่าดิบกับเส้นขั้นบันได</span></li>
</ol>
</div>
</div>

---

## ลองเล่น 2 ลูกบิดคือเลขที่สั่นตลอด: deadband + ยึดขอบ · ทำตาม (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/play2-3.webp" alt="เลข 9 บรรทัดนับจำนวนครั้ง เลข 10 บรรทัด DEAD_PCT เลข 11 ปุ่ม Program to Device เลข 12 ปุ่ม Replace" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 8">
<li><span>ที่<b>จอ</b> จดบรรทัด <b>อ่าน __ ครั้ง / รายงาน __ ครั้ง</b></span></li>
<li><span>ใน <b>BENTO IDE</b> บรรทัด 35 แก้ <code>DEAD_PCT = 2.0</code> เป็น <code>DEAD_PCT = 0</code></span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
</ol>
</div>
</div>

---

## ลองเล่น 2 ลูกบิดคือเลขที่สั่นตลอด: deadband + ยึดขอบ · ทำตาม (ต่อ 3)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/play2-4.webp" alt="เลข 13 ปุ่ม OK ใต้ Upload Successful เลข 14 จำนวนครั้งที่รายงาน" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 12">
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>ที่<b>จอ</b> ไม่แตะลูกบิด ดูจำนวน <b>รายงาน</b> อีกครั้ง</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> อ่านเป็นร้อยครั้ง รายงานจริงไม่กี่ครั้ง ตั้ง <code>DEAD_PCT = 0</code> จำนวนรายงานจริงพุ่งขึ้น</div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> หา <code>DEAD_PCT</code> ไม่เจอ อยู่ในส่วนตั้งค่าบนหัวไฟล์ ค่าดิบขยับเองทั้งที่ไม่มีใครแตะเป็นเรื่องปกติ ลูกบิดเป็นเลข ADC ที่สั่นนิดหน่อยตลอด · บอร์ดมีปัญหา: กด <b>▶ Run on Emulator</b> แทน แล้วกดหรือหมุนในแผง <b>HW</b></div>

---
## ลองเล่น 3 ลูปเดียว หลายงาน: เช็กเวลา ไม่ sleep รอ

<div class="play">
<div>
<div class="fig"><svg viewBox="0 0 1000 365" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:175px" role="img" aria-label="ลูปเดียวมีหลาย timer อ่านทุก 50 มิลลิวินาทีจึงจับการกดได้ทุกครั้ง ตัดสิน วาดจอ และรายงานห่างกว่า">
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
</svg></div>
<p style="font-size:.6em;margin:.1em 0">แต่ละงานมีนัดของตัวเอง ทุกรอบถาม <code>ticks_diff(now, t_last) &gt;= ทุกกี่ ms</code> ถึงนัดค่อยทำ แล้วจดเวลาใหม่ ปุ่มถูกอ่านทุก 50 ms จึงไม่พลาด</p>
<div class="shot"><img src="img/ex/aiot-s01-07-ticks-and-beat.webp" alt="จอรอบเวลาของลูป รอบที่ 40 คาบรอบ 201 ms ช้าสะสม" style="max-height:150px"><div class="credit">ขั้น 1–2 aiot-s01-07-ticks-and-beat</div></div>
<div class="credit">ภาพจาก BENTO Emulator จังหวะในภาพวาดจาก <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s03-eva-sense/examples/s03_field_watch.py" target="_blank">s03_field_watch.py</a></div>
</div>
<div>
<div class="think"><b>ทายก่อนรัน</b> ลูปที่หลับ 200 ms ทุกรอบ ผ่านไป 40 รอบ จะช้ากว่านาฬิกาไหม</div>
</div>
</div>

---

## ลองเล่น 3 ลูปเดียว หลายงาน: เช็กเวลา ไม่ sleep รอ · ทำตาม

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/play3a-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<!-- emu-ok: ทำก่อนคาบที่บ้าน -->
<div class="tip" style="font-size:.62em;margin:0 0 .2em">ทำที่บ้าน: ใช้ <b>▶ Run on Emulator</b> แทน Connect, Program to Device, Replace, Upload Successful</div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>ticks_ms</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>คาบ 01 · 07. ticks_ms กับคาบจริงของลูป</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
</ol>
</div>
</div>

---

## ลองเล่น 3 ลูปเดียว หลายงาน: เช็กเวลา ไม่ sleep รอ · ทำตาม (ต่อ)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/play3a-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 จอช้าสะสม" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>ที่<b>จอ</b> ดูเลข <b>ช้าสะสม</b> ท่าที่ 1 (หลับ 200 ms ทุกรอบ) แล้วท่าที่ 2 (หักเวลางานก่อนหลับ)</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ท่าที่ 1 ช้าสะสมโตทุกรอบ ท่าที่ 2 หยุดโต</div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> บอร์ดมีปัญหา: กด <b>▶ Run on Emulator</b> แทน แล้วกดหรือหมุนในแผง <b>HW</b></div>

---

## ลองเล่น 3 ลูปเดียว หลายงาน: เช็กเวลา ไม่ sleep รอ · ฟังปุ่มระหว่างรอ

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/play3b-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<!-- emu-ok: ทำก่อนคาบที่บ้าน -->
<div class="tip" style="font-size:.62em;margin:0 0 .2em">ทำที่บ้าน: ใช้ <b>▶ Run on Emulator</b> แทน Connect, Program to Device, Replace, Upload Successful</div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>ส่งทุก 5 วิ</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>คาบ 10 · 05. ส่งทุก 5 วิ โดยไม่หยุดฟังคำสั่ง</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
</ol>
</div>
</div>

---

## ลองเล่น 3 ลูปเดียว หลายงาน: เช็กเวลา ไม่ sleep รอ · ฟังปุ่มระหว่างรอ (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/play3b-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful" style="max-height:360px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
</ol>
</div>
</div>

---

## ลองเล่น 3 ลูปเดียว หลายงาน: เช็กเวลา ไม่ sleep รอ · ฟังปุ่มระหว่างรอ (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s03/play3b-3.webp" alt="เลข 8 ปุ่ม USER BTN1 (SW2) บน Eva Kit เลข 9 เลขรอบลูปและเลขที่ส่ง" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 7">
<li><span>ที่<b>บอร์ด</b> กด <b>USER BTN 1</b> (SW2) ระหว่างรอส่ง</span></li>
<li><span>ที่<b>จอ</b> เทียบเลขรอบลูปกับเลขที่ส่งแล้ว</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ส่งทุก 5 วินาที แต่การกดยังถูกนับทันที</div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> เลขช้าสะสมบน Emulator อาจต่างจากบอร์ด จดว่าได้จากที่ไหน ห้ามลบเวลาด้วย <code>t2 - t1</code> ตัวนับ ticks นับขึ้นแล้ววนกลับ ใช้ <code>time.ticks_diff(t2, t1)</code> เสมอ · บอร์ดมีปัญหา: กด <b>▶ Run on Emulator</b> แทน แล้วกดหรือหมุนในแผง <b>HW</b></div>
