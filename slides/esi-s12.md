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

![bg right:46% contain](img/course/app-danger.webp)
![bg contain](img/course/app-acked.webp)

# คาบ 12 Mobile App ฝั่งผู้จัดการ

## ค่าจริงบนมือถือ + คำสั่งที่ปลอดภัย 1 คำสั่ง

> **แอปต้องบอกได้ว่าค่าสดไหม และคำสั่งถึงบอร์ดหรือยัง**

Embedded Systems Integration · คาบ 12 / 15

---

<style scoped>section table{font-size:.72em} section td,section th{padding:2px 8px}</style>

## วันนี้เราจะได้อะไร

| ภาพ | วันนี้ทำอะไร | ใช้จริงที่ไหน |
|---|---|---|
| <img src="img/course/app-template-demo.webp" alt="แม่แบบแอปขนาดมือถือในโหมดทดลอง มีป้ายบอกว่าเป็นค่าปลอม" style="height:38px;filter:none"> | **กิจกรรม 1 เปิดแอปของหน้างานตัวเองในโหมดทดลอง** (ไม่ต้องมีบอร์ด) | ผู้จัดการดูหน้างานจากมือถือโดยไม่ต้องยืนหน้าเครื่อง |
| <img src="img/ex/hmi-elder-care-scene-basic.webp" alt="จอ reTerminal บ้านพักผู้สูงอายุของตัวอย่าง hmi-elder-care-scene-basic" style="height:38px;filter:none"> | **กิจกรรม 2 อ่านค่าจริงจาก Eva Kit บนแอป** แล้วอ่านตัวอย่าง `hmi-elder-care-scene-basic` ใน Emulator (ลงบน reTerminal ได้ถ้ามีบอร์ด) | หัวหน้าเวรบ้านพักผู้สูงอายุเห็นระดับเตือนโดยไม่ต้องเดินไปที่จอ |
| <img src="img/course/app-stale.webp" alt="การ์ดจางลง ขอบเส้นประ ขึ้นว่าขาดการติดต่อ ค่าเก่า" style="height:38px;filter:none"> | **กิจกรรม 2 ต่อ ทำให้ค่าเงียบ แล้วดูว่าแอปบอกว่าค่าเก่า** คู่กับภารกิจ `sec_takeover` ("ข้อมูลเรียกพยาบาลหายไป ต้องเตือนว่าไม่มีข้อมูล") ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 | ข้อมูลเรียกพยาบาลหายเงียบ ต้องไม่ดูเหมือนปลอดภัย |
| <img src="img/course/app-acked.webp" alt="แอปบอกว่าบอร์ดรับแล้ว คำสั่งหมายเลข 1" style="height:38px;filter:none"> | **กิจกรรม 3 ส่งคำสั่งรับทราบ 1 คำสั่ง แล้วรอบอร์ดตอบ** ดูแบบยืนยันก่อนสั่งใน `aiot-s04-13-confirm-before-acting` | หัวหน้าเวรกดรับทราบจากมือถือ แล้วรู้แน่ว่าบอร์ดได้รับ |
| <img src="img/ex/hmi-security-scene-basic.webp" alt="จอป้อมยาม หัวจอเขียนว่ารีเซ็ตไฟไหม้ได้ที่แผงเท่านั้น" style="height:38px;filter:none"> | **กิจกรรม 3 ต่อ อ่านว่าจอห้ามสั่งอะไร** `hmi-security-scene-basic` (Emulator) | รีเซ็ตสัญญาณไฟไหม้ทำที่แผงเท่านั้น |
| <img src="img/course/myscene-s12-app.webp" alt="ส่วนหน้างานของแอปขึ้นหัวข้อ machine_control/press/state" style="height:38px;filter:none"> | **กิจกรรม 4 และงานรวม เพิ่ม 1 อย่างที่ผู้จัดการอยากเห็น แล้วเปิดบนมือถือจริง** | หัวหน้างานเปิดแอปดูสถานะบนมือถือของตัวเอง |

<div class="no">แอปมือถือของคาบนี้เป็นแม่แบบของคอร์สเอง ไม่มีบทเรียนสำเร็จรูปของ BENTO Scene เรื่องนี้ จึงผูกแต่ละกิจกรรมกับตัวอย่างและภารกิจที่ใกล้ที่สุด (คำสั่งที่ต้องรอคำยืนยัน · ค่าเก่า · <code>ack</code> ที่ <code>id</code> ตรงกับคำสั่ง)</div>

<div class="timeline">
<div style="flex:20;background:#546e7a"><b>0:00</b>คลิปเพื่อน<br>สุ่มถามสด</div>
<div style="flex:30;background:#8e24aa"><b>0:20</b>โค้ชสาธิต<br>ปูพื้น + ลองเล่น</div>
<div style="flex:45;background:#1e88e5"><b>0:50</b>กิจกรรม 1–2<br>ทดลอง · ค่าจริง</div>
<div style="flex:10;background:#ff9f1c"><b>1:35</b>พัก</div>
<div style="flex:35;background:#00897b"><b>1:45</b>กิจกรรม 3–4<br>คำสั่ง · ต่อยอด</div>
<div style="flex:25;background:#c62828"><b>2:20</b>งานรวม<br>มือถือจริง</div>
<div style="flex:15;background:#37474f"><b>2:45</b>สรุป</div>
</div>

<div class="credit">ภาพจากแม่แบบ Mobile App ของคอร์ส (ขนาดมือถือ โหมดทดลอง) BENTO Emulator และจอ reTerminal จริง</div>

---

## เริ่มตรงไหนดี เลือกประตูที่ถนัด

<div class="trio anim-in">
<figure><img src="img/course/app-template-demo.webp" alt="แม่แบบแอปในโหมดทดลอง"><figcaption style="font-size:.8em"><b>ลงมือก่อน</b> คัดลอกแม่แบบ เปิด <code>?mode=demo</code> ได้เลย ยังไม่ต้องมีบอร์ด</figcaption></figure>
<figure><img src="img/guide/fnd_cmd_ack_tank_th.svg" alt="สามขั้นของคำสั่งที่ตรวจผลได้" style="background:#fff"><figcaption style="font-size:.8em"><b>อ่านหลักก่อน</b> อ่านหน้า "คำสั่งต้องมีคำยืนยัน" หน้าเดียวพอ แล้วค่อยเริ่มกิจกรรม 1</figcaption></figure>
<figure><img src="img/course/app-acked.webp" alt="แอปบอกว่าบอร์ดรับคำสั่งแล้ว"><figcaption style="font-size:.8em"><b>ดูตัวอย่างก่อน</b> ปลายทางของวันนี้: กดรับทราบ แล้วแอปบอกว่าบอร์ดรับแล้ว</figcaption></figure>
</div>

<div class="tip">ก่อนส่งงาน ชี้ให้เพื่อนดูได้ว่า 3 บรรทัดสำคัญของแอปทำอะไร (หน้าโค้ดวันนี้ติดเลข ① ② ③ ไว้ให้แล้ว)</div>

<div class="no">ติดแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย</div>

---

## ทำไมต้องสนใจ: เลขที่ค้างอยู่ 10 นาที

<div class="duo">
<figure>
<svg viewBox="0 0 300 420" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:300px;width:100%;background:#0d1117;border-radius:8px" role="img" aria-label="แอปที่โชว์เลข 42 ปกติ โดยไม่บอกว่าได้ยินบอร์ดครั้งล่าสุดเมื่อไร">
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
<figure><img src="img/course/app-stale.webp" alt="แม่แบบของคอร์ส การ์ดจางลง ขอบเส้นประ ขึ้นว่าขาดการติดต่อ 18 วินาที ค่าเก่า"><figcaption>แม่แบบของเรา: การ์ดจาง ขอบเส้นประ บอกว่าเงียบมากี่วินาที</figcaption></figure>
</div>

<div class="think">ผู้จัดการไม่ได้ยืนหน้าเครื่อง เขาเชื่อสิ่งที่เห็นบนมือถือ <b>ค่าเก่าที่ดูเหมือนค่าสด อันตรายกว่าไม่มีค่า</b></div>

---

## วันนี้เราเติมชิ้นที่ 4 ของระบบ

<div class="trio anim-in" style="grid-template-columns:repeat(4,1fr)">
<figure><img src="img/guide/bs_board.webp" alt="BENTO Scene ถังน้ำเล็กหลังบอร์ดต่อเข้ามา"><figcaption style="font-size:.74em"><b>BENTO Scene</b> หน้างานจำลอง + broker</figcaption></figure>
<figure><img src="img/ex/aiot-s10-03-connect-and-publish.webp" alt="จอ Eva Kit ไล่สามขั้น WiFi broker publish"><figcaption style="font-size:.74em"><b>Eva Kit</b> วัด ตัดสิน ส่ง</figcaption></figure>
<figure><img src="img/ex/hmi-elder-care-scene-basic.webp" alt="จอ reTerminal บ้านพักผู้สูงอายุ มีปุ่มรับทราบเตือน"><figcaption style="font-size:.74em"><b>reTerminal</b> จอของคนหน้างาน</figcaption></figure>
<figure><img src="img/course/app-template-demo.webp" alt="แม่แบบ Mobile App"><figcaption style="font-size:.74em"><b>Mobile App</b> ของผู้จัดการ ← วันนี้</figcaption></figure>
</div>

ทุกโปรเจกต์มีจอบนบอร์ด และหน้าเว็บที่รับค่าจริงผ่าน MQTT เปิดบนมือถือได้

<div class="credit">ภาพจาก BENTO Scene, BENTO Emulator และแม่แบบ Mobile App</div>

---

<!-- _class: sec -->

<div class="when">0:20 – 0:50 · โค้ชสาธิต + ลองเล่น</div>

# ปูพื้นก่อนลงมือ: ห้าภาพจากฝั่งแอป

<div class="anim-in">
<table class="prep" style="width:100%;table-layout:fixed;border-collapse:collapse;font-size:.7em;line-height:1.3;color:#fff">
<thead><tr><th style="width:17%">ภาพ</th><th style="width:27%">โค้ชทำ (1 นาที)</th><th style="width:29%">ผู้เรียนลอง (3 นาที)</th><th style="width:27%">ได้อะไร</th></tr></thead>
<tbody>
<tr><td><b>1 แอปคือผู้รับอีกคน</b></td><td>ชี้ภาพ Eva Kit → broker → แอป ถามห้องว่า "ทำไมเบราว์เซอร์ต่อ broker ตรง ๆ ไม่ได้"</td><td>ในแผงต่อบอร์ดของ Scene อ่านพอร์ต <code>BROKER_PORT</code> กับบรรทัด WebSocket แล้วดูช่อง เว็บ ที่แถบล่าง</td><td>หาพอร์ตที่แอปต้องต่อได้เอง ไม่ต้องเดาเลขพอร์ต</td></tr>
<tr><td><b>2 สี่ทางต่อ ใครอ่านได้</b></td><td>ชี้การ์ดสี่ทาง ถามห้องว่า "ทางไหนมีคนอ่านค่าได้มากที่สุด"</td><td>เปิดแอป <code>?mode=demo</code> แล้วปิด Scene ลอง <code>?mode=scene</code> ดูป้ายบนหัวแอป</td><td>ดูป้ายแล้วรู้ทันทีว่าเลขบนจอเป็นค่าปลอม ค่าจริง หรือยังต่อไม่ได้</td></tr>
<tr><td><b>3 JSON ตรวจก่อนใช้</b></td><td>ชี้สี่ข้อบนจอ ถามห้องว่า "JSON พังมา แอปควรตายไหม"</td><td>อ่านบรรทัด ฟัง … สั่งที่ … ท้ายแอป แล้วเทียบกับแถว telemetry ในแผงข้อความ MQTT ของ Scene</td><td>ตรวจข้อความจากเน็ตก่อนใช้ และไล่หาเองได้ว่าทำไมค่าไม่ขึ้นจอ</td></tr>
<tr><td><b>4 ค่าเก่าต้องดูออก</b></td><td>ชี้ภาพ ถามห้องว่า "บอร์ดเงียบไป ใครบอกแอป"</td><td>ใน Scene เลือก ถังน้ำเล็ก กด หยุดส่งข้อมูล ดูแถว <code>tiny/tank</code> เงียบเกิน 6 วินาที แล้วกด รีเซ็ตระบบ</td><td>จอไม่โชว์เลขค้างโดยไม่บอก และไม่โชว์ 0 ตอนยังไม่มีข้อมูล</td></tr>
<tr><td><b>5 คำสั่งต้องมีคำยืนยัน</b></td><td>ชี้สามผลของคำสั่ง (รอ · ได้ ack · เงียบ) ถามห้องว่า "เงียบ 5 วินาที แปลว่าสำเร็จไหม"</td><td>เปิด <code>aiot-s04-13-confirm-before-acting</code> คลิก เปิดพัดลม กับ ปิดพัดลม ดูกล่องยืนยันก่อนกด ตกลง</td><td>ทำปุ่มสั่งงานที่ให้ยืนยันก่อน และไม่เชื่อว่าสำเร็จจนกว่าบอร์ดตอบ</td></tr>
</tbody></table>
<p style="font-size:.8em;margin-top:.5em">รวมราว 20 นาที · วิดีโอ 2 คลิป ดูเป็นการบ้าน</p>
</div>

---

## แอปก็เป็นแค่ผู้รับอีกคนของ broker เดียวกัน

<div class="fig">
<svg viewBox="0 0 1100 430" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:415px" role="img" aria-label="Eva Kit ส่ง telemetry ไป broker ของ Scene ซึ่งถ่ายสำเนาให้แอปทาง WebSocket แอปส่งสำเนาต่อให้ reTerminal ทาง TCP แอปส่งคำสั่งรับทราบพร้อม id กลับไปที่ Eva Kit แล้วรอ ack ที่ id ตรงกัน">
<defs>
<g id="s11-et"><rect x="-22" y="-15" width="44" height="30" rx="4" fill="#fff" stroke="#1e88e5" stroke-width="3"/><path d="M-22 -15 L0 3 L22 -15" fill="none" stroke="#1e88e5" stroke-width="3"/></g>
<g id="s11-ec"><rect x="-22" y="-15" width="44" height="30" rx="4" fill="#fff" stroke="#ef6c00" stroke-width="3"/><path d="M-22 -15 L0 3 L22 -15" fill="none" stroke="#ef6c00" stroke-width="3"/></g>
<g id="s11-ea"><rect x="-22" y="-15" width="44" height="30" rx="4" fill="#fff" stroke="#2e7d32" stroke-width="3"/><path d="M-22 -15 L0 3 L22 -15" fill="none" stroke="#2e7d32" stroke-width="3"/></g>
</defs>
<g fill="none" stroke="#b0bec5" stroke-width="3" stroke-dasharray="7 6"><path d="M222 205 H438"/><path d="M662 175 L868 135"/><path d="M662 250 L868 330"/></g>
<g font-size="15" font-weight="700" paint-order="stroke" stroke="#fff" stroke-width="6" stroke-linejoin="round" text-anchor="middle">
<text x="330" y="180" fill="#546e7a">TCP · พอร์ต MQTT</text>
<text x="752" y="138" fill="#5e35b1">WebSocket · +6200 /mqtt</text>
<text x="752" y="318" fill="#546e7a">TCP · พอร์ต MQTT</text>
<text x="752" y="342" font-size="13" fill="#e65100">สำเนาที่แอปส่งต่อ · in/eva</text>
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
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.30;0.305;0.375;0.38;1"/><rect x="880" y="118" width="150" height="92" rx="10" fill="#fff" stroke="#90a4ae" stroke-width="2"/><text x="955" y="146" font-size="14" font-weight="700" fill="#263238" text-anchor="middle">ส่ง รับทราบเตือน?</text><text x="955" y="168" font-size="13" fill="#455a64" text-anchor="middle">ไป eva-07 · id 7</text><text x="955" y="196" font-size="15" font-weight="700" fill="#1565c0" text-anchor="middle">ตกลง</text></g>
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

บอร์ดคุยกับ broker ทาง TCP แต่เบราว์เซอร์คุยได้แค่ WebSocket จึงต่อที่พอร์ต MQTT บวก 6200 ทาง `/mqtt` · reTerminal ฟังหัวข้อของ Eva Kit ตรง ๆ ไม่ได้ แอปบนโน้ตบุ๊ก Scene จึงส่งสำเนาให้ที่ `dev/ret-07/in/eva`

<div class="credit">หัวข้อตามสัญญาคาบ 11</div>

---

## ลองเล่น: อ่านพอร์ต WebSocket และช่อง "เว็บ" จาก Scene

<div class="play">
<div>
<div class="shot"><img src="img/course/s12-ws-line.webp" alt="แผงต่อบอร์ด เลข 1 กล่อง 5 บรรทัด เลข 2 ไอคอนคัดลอก เลข 4 บรรทัด WebSocket ใต้กล่อง" style="max-height:420px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 · ① กล่อง 5 บรรทัด ② บรรทัด WebSocket ใต้กล่อง · พอร์ตในภาพเป็นของเครื่องที่ถ่าย</div>
</div>
<div>
<p><b>ก่อนเริ่ม</b> เปิดโปรแกรม <b>BENTO Scene</b> บนโน้ตบุ๊กค้างไว้</p>
<ol class="steps">
<li><span>มองแผง <b>ต่อบอร์ด</b> ทางซ้ายของ Scene ถ้าแถว <b>▸ วิธีต่อบอร์ดใหม่</b> พับอยู่ ให้กดชื่อแถวเพื่อเปิด<br>อ่านบรรทัด <code>BROKER_PORT</code> ในกล่อง 5 บรรทัด ①</span></li>
<li><span>เลื่อนแผงลงใต้กล่องโค้ด 5 บรรทัด อ่านบรรทัด <b>WebSocket:</b> ②</span></li>
<li><span>ดูแถบล่างสุดซ้ายของหน้าต่าง ช่อง <b>อุปกรณ์</b> กับ <b>เว็บ</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> พอร์ต WebSocket ลบพอร์ต MQTT ได้ 6200 เสมอ (ในภาพ 6383 → 12583) · ช่อง <b>เว็บ</b> นับเบราว์เซอร์ที่ต่อ กิจกรรม 2 แอปเราจะทำให้เลขนี้เพิ่ม 1</div>
<div class="tip">เลขพอร์ตของเครื่องคุณไม่ตรงกับในภาพ เป็นเรื่องปกติ ให้ใช้เลขที่เห็นบนจอของตัวเอง</div>
</div>
</div>

---

## เบราว์เซอร์ต่อได้ 4 ทาง ยิ่งไกล ยิ่งมีคนอ่านได้มาก

<div class="cards anim-in">
<div class="card" style="background:#546e7a"><b>demo</b>ไม่ต่อเน็ต ค่าปลอม<br><code style="color:#fff;background:rgba(0,0,0,.25)">?mode=demo</code><br><br>ใครอ่านได้: <b style="display:inline">ไม่มี</b><div style="height:8px;width:6%;background:#fff;border-radius:4px;margin-top:8px"></div></div>
<div class="card" style="background:#00897b"><b>class</b>โบรกเกอร์ห้องเรียน (โหมดเริ่มต้น)<br><code style="color:#fff;background:rgba(0,0,0,.25)">wss://broker.bentoedge.com/mqtt</code><br><br>ใครอ่านได้: <b style="display:inline">เจ้าของบัญชี</b><div style="height:8px;width:18%;background:#fff;border-radius:4px;margin-top:8px"></div></div>
<div class="card" style="background:#5e35b1"><b>scene</b>Scene บนเครื่องนี้<br><code style="color:#fff;background:rgba(0,0,0,.25)">ws://127.0.0.1:&lt;MQTT+6200&gt;/mqtt</code><br><br>ใครอ่านได้: <b style="display:inline">คนในเครื่องนี้</b><div style="height:8px;width:30%;background:#fff;border-radius:4px;margin-top:8px"></div></div>
<div class="card" style="background:#ef6c00"><b>bridge</b>สะพานของ Scene ไป broker ภายนอก<br><code style="color:#fff;background:rgba(0,0,0,.25)">bento/&lt;รหัสกลุ่ม&gt;/</code><br><br>ใครอ่านได้: <b style="display:inline">ใครรู้รหัสกลุ่ม</b><div style="height:8px;width:65%;background:#fff;border-radius:4px;margin-top:8px"></div></div>
</div>

<div class="fig" style="margin-top:.4em"><img src="img/guide/board_emulator_th.svg" alt="Emulator ใน BENTO IDE ต่อ BENTO Scene ผ่าน WebSocket ที่พอร์ต MQTT บวก 6200" style="max-height:170px;background:#fff;border-radius:8px"></div>

<div class="warn">มือถือต่อ broker ของ Scene ตรง ๆ ไม่ได้ (รับเฉพาะเครื่องนี้และบอร์ดที่จับคู่แล้ว) และหน้า https ต่อ <code>ws://</code> ไม่ได้ ต้อง <code>wss://</code></div>

<div class="credit">คู่มือ BENTO Scene ส่วนที่ 2 ติดตั้งและเปิดครั้งแรก · บทที่ 7 ต่อบอร์ด · ภาคผนวก สะพานไปยังโบรกเกอร์ภายนอก</div>

---

## ลองเล่น: ป้ายบนหัวแอปบอกความจริงเสมอ

<div class="play">
<div>
<div class="duo">
<figure><img src="img/course/s11-badge-demo.webp" alt="เลข 1 ที่ป้ายใต้ชื่อแอป ทดลอง ข้อมูลปลอม ไม่ได้ต่อบอร์ด"><figcaption>① <code>?mode=demo</code> ป้ายบอกว่าค่าปลอม</figcaption></figure>
<figure><img src="img/course/s11-badge-scene.webp" alt="เลข 3 ที่ป้าย หลุด กำลังต่อใหม่ และการ์ดค่าที่วัดซึ่งขึ้นว่ายังไม่มีข้อมูล"><figcaption>③ <code>?mode=scene</code> ตอนยังไม่เปิด Scene</figcaption></figure>
</div>
<div class="credit">ภาพจากแม่แบบ Mobile App ของคอร์ส ขนาดมือถือ · เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<p><b>ก่อนเริ่ม</b> ทำขั้น <b>เปิด</b> ของกิจกรรม 1 ให้เสร็จ: <code>python3 -m http.server 8000</code> ต้องรันค้างในโฟลเดอร์ <code>my-app</code></p>
<ol class="steps">
<li><span>เปิด Chrome พิมพ์ <code>http://localhost:8000/?mode=demo</code> ในช่องที่อยู่<br>อ่านป้ายใต้ชื่อแอป: <b>ทดลอง · ข้อมูลปลอม ไม่ได้ต่อบอร์ด</b></span></li>
<li><span>ปิดโปรแกรม Scene<br>ในช่องที่อยู่ของ Chrome เปลี่ยน <code>mode=demo</code> เป็น <code>mode=scene</code> แล้วกดโหลดใหม่</span></li>
<li><span>ดูป้ายบนหัวแอป และการ์ดค่าที่วัด</span></li>
<li><span>เปิดโปรแกรม Scene กลับมา<br>กลับไปที่แท็บของแอป แล้วกดโหลดใหม่</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ไม่มี Scene: ป้ายส้ม "หลุด กำลังต่อใหม่..." และการ์ดขึ้น "ยังไม่มีข้อมูล" <b>ไม่ใช่ 0</b> · มี Scene และพอร์ตใน <code>url</code> ของ <code>scene</code> ตรงแล้ว (กิจกรรม 2 ข้อ 1): ป้ายเป็น "ต่อแล้ว"</div>
<div class="tip">เปิด Scene แล้วป้ายยังเป็น "หลุด กำลังต่อใหม่..." แปลว่าพอร์ตใน <code>url</code> ยังเป็นค่าเดิมของแม่แบบ (<code>app.js</code> บรรทัด 54) ให้แก้ตามกิจกรรม 2 ข้อ 1</div>
</div>
</div>

---

## JSON จากเน็ต ตรวจก่อนใช้ทุกครั้ง

<div class="cols">
<div class="c55">
<div class="fig"><img src="img/guide/fnd_json_tank_th.svg" alt="ส่วนประกอบของข้อความ JSON: วงเล็บปีกกา คีย์ และค่า" style="width:100%;max-height:380px"></div>
<div class="credit">คู่มือ BENTO Scene พื้นฐานที่ 3</div>
</div>
<div>
<ul class="anim-in" style="font-size:.86em">
<li>ใหญ่เกิน 4096 ไบต์ → <b>ไม่อ่าน</b></li>
<li>JSON พัง → <b>ข้ามข้อความนั้น</b> แอปไม่ตาย</li>
<li>คีย์ไม่รู้จัก หรือ <code>lvl</code> นอก 0–2 → <b>ทิ้ง</b></li>
<li>ขึ้นจอด้วย <code>textContent</code> เสมอ ห้าม <code>innerHTML</code></li>
</ul>
<div class="think">ข้อความจากเครือข่ายผิดได้เสมอ: โค้ดของเราเอง หรือสะพานที่ใครรู้รหัสกลุ่มก็ส่งเข้ามาได้</div>
</div>
</div>

---

## ลองเล่น: เทียบหัวข้อท้ายแอปกับแถวในแผงข้อความ MQTT

<div class="play">
<div>
<div class="duo">
<figure><img src="img/course/s11-topics-footer.webp" alt="เลข 1 ที่บรรทัดท้ายแอป ฟัง elder/dev/eva-07/telemetry และ elder/dev/eva-07/ack สั่งที่ elder/dev/eva-07/cmd"><figcaption>① ท้ายแอป: ฟังอะไร สั่งที่ไหน</figcaption></figure>
<figure><img src="img/guide/bs_log_row.webp" alt="BENTO Scene เปิดกล่องข้อความหนึ่งแถว เห็นหัวข้อและ JSON"><figcaption>Scene: คลิกแถว เห็นหัวข้อ + JSON</figcaption></figure>
</div>
<div class="credit">ภาพจากแม่แบบ Mobile App (เลข 1 ตรงกับขั้นที่ 1) และ BENTO Scene · คู่มือ BENTO Scene พื้นฐานที่ 3</div>
</div>
<div>
<p><b>ก่อนเริ่ม</b> เปิดแอป <code>?mode=scene</code> ค้างไว้บนโน้ตบุ๊กที่รัน Scene และให้ Eva Kit ส่ง telemetry อยู่ (ตามกิจกรรม 2)</p>
<ol class="steps">
<li><span>เลื่อนลงท้ายแอป อ่านบรรทัด <b>ฟัง … สั่งที่ …</b></span></li>
<li><span>ใน Scene เปิดสวิตช์ <b>แผงช่าง</b> ที่แถบบน<br>ในแผง <b>ข้อความ MQTT</b> คลิกแถว telemetry ของ Eva Kit</span></li>
<li><span>เทียบหัวข้อทีละตัวอักษร: คำนำหน้า <code>dev/</code> ชื่อบอร์ด</span></li>
<li><span>หาคีย์ใน JSON ที่ตรงกับ <code>VALUE_KEY</code></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ตรงทุกตัวอักษร ค่าจึงขึ้นจอ · ต่างแม้ตัวเดียว แอปเงียบ ไม่มีใครเตือน</div>
<div class="tip">ไม่เห็นแผง <b>ข้อความ MQTT</b> แปลว่ายังไม่ได้เปิดสวิตช์ <b>แผงช่าง</b> ที่แถบบน</div>
</div>
</div>

---

## ค่าเก่าต้องดูออกว่าเก่า: แอปนับความเงียบเอง

<div class="fig">
<svg viewBox="0 0 1100 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:330px" role="img" aria-label="ข้อความมาทุก 5 วินาที บอร์ดดับที่วินาทีที่ 22 แอปนับต่อ เมื่อเงียบเกิน 15 วินาที การ์ดเปลี่ยนเป็นค่าเก่า">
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

ไม่มีใครแจ้งว่าบอร์ดเงียบ แอปต้องจับเวลาเอง · ยังไม่มีค่าแรก ให้ขึ้น "ยังไม่มีข้อมูล" ห้ามขึ้น 0

<div class="credit">ทำงานด้วย <code>drawAge()</code> ในแม่แบบ ทุก 1 วินาที</div>

---

## ลองเล่น: ผู้รับได้แค่ความเงียบ

<div class="play">
<div>
<div class="shot tall"><img src="img/course/s11-silent.webp" alt="BENTO Scene ถังน้ำเล็ก ความเร็ว ×10 แผงช่างเปิด แผงข้อความ MQTT มีแถว tiny/tank ทุก 2 วินาที แผงเหตุขัดข้องแถวเซนเซอร์หยุดส่ง และปุ่มรีเซ็ตระบบ"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.6 ก่อนกดหยุดส่ง (ช่องเลือกยังเป็น sim)</div>
</div>
<div>
<ol class="steps">
<li><span>ใน Scene กด <b>เปลี่ยนระบบ</b> แล้วเลือก <b>ถังน้ำเล็ก</b><br>เปิดสวิตช์ <b>แผงช่าง</b> ที่แถบบน<br>กด <b>×10</b></span></li>
<li><span>แผง <b>เหตุขัดข้อง</b> แถว <b>เซนเซอร์หยุดส่ง</b> กดกล่องเลือกอุปกรณ์ (ตอนนี้เป็น <code>sim</code>) แล้วเลือก <b>tank</b><br>กด <b>หยุดส่งข้อมูล</b> ท้ายแถวเดียวกัน</span></li>
<li><span>แผง <b>ข้อความ MQTT</b> ดูเวลาของแถว <code>tiny/tank</code> ปกติมาทุก 2 วินาที เงียบเกิน 3 รอบ (6 วินาที) คือเงียบจริง</span></li>
<li><span>กด <b>รีเซ็ตระบบ</b> ที่มุมขวาบนของแผง <b>เหตุขัดข้อง</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ไม่มีป้ายไหนบอกว่าเงียบ · กิจกรรม 2 ถอดสาย Eva Kit แล้วแอปต้องขึ้น "ขาดการติดต่อ" ภายใน <code>STALE_S</code> และหลังรีเซ็ต แถว <code>tiny/tank</code> กลับมา</div>
<div class="tip">ไม่เห็นแผง <b>ข้อความ MQTT</b> หรือ <b>เหตุขัดข้อง</b> แปลว่ายังไม่ได้เปิดสวิตช์ <b>แผงช่าง</b></div>
</div>
</div>

---

## คำสั่งต้องมีคำยืนยัน: เงียบไม่ใช่สำเร็จ

<div class="cols">
<div class="c55">
<div class="fig"><img src="img/guide/fnd_cmd_ack_tank_th.svg" alt="สามขั้นของคำสั่งที่ตรวจผลได้: ส่งคำสั่ง รอคำตอบ ดูผลจริง" style="width:100%;max-height:390px"></div>
<div class="credit">คู่มือ BENTO Scene พื้นฐานที่ 8</div>
</div>
<div>
<div class="anim-in" style="font-size:.86em">
<p><b>① ยืนยันก่อนส่ง</b> คนต้องรู้ว่าสั่งอะไร ไปที่ไหน</p>
<p><b>② ส่งพร้อม id</b> แล้วรอ <code>ack</code> ที่ id ตรงกัน</p>
<p><b>③ หมดเวลาแปลว่า "ไม่รู้"</b> ไม่ใช่ "สำเร็จ"</p>
<p><b>④ กิจกรรมสุดท้ายอยู่ที่ตัวเครื่อง</b> บอร์ดตรวจคำสั่งเองอีกชั้น</p>
</div>
</div>
</div>

---

## ลองเล่น: สั่งของจริง ต้องยืนยันก่อน

<div class="play">
<div>
<div class="shot"><img src="img/course/s11-confirm-ide.webp" alt="BENTO IDE เลข 1 ที่ปุ่ม Run on Emulator เลข 2 ที่ปุ่มเปิดพัดลมและกล่องยืนยัน เปิด พัดลมจะเริ่มหมุนทันที เลข 3 ที่ปุ่มปิดพัดลมและบรรทัด ตอนนี้ พัดลมปิดอยู่ เลข 4 ที่ปุ่มตกลง"></div>
<div class="credit">ภาพจาก BENTO IDE + BENTO Emulator (PSoC Edge Eval Kit) หลังคลิกเปิดพัดลม · <a href="https://ide.bentoedge.com/?example=aiot-s04-13-confirm-before-acting" target="_blank">aiot-s04-13-confirm-before-acting</a> · เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<ol class="steps">
<li><span>เปิดลิงก์ <a href="https://ide.bentoedge.com/?example=aiot-s04-13-confirm-before-acting" target="_blank"><code>aiot-s04-13-confirm-before-acting</code></a> แล้วกด <b>Open in Python</b><br>ถ้าขึ้นหน้าเลือกบอร์ด เลือก <b>PSoC Edge Eval Kit</b><br>กด <b>▶ Run on Emulator</b> (เดโมรัน 30 วินาที)</span></li>
<li><span>คลิก <b>เปิดพัดลม</b> บนจอจำลอง<br>อ่านกล่องยืนยันทางขวา: <b>ยืนยัน เปิด · พัดลมจะเริ่มหมุนทันที</b></span></li>
<li><span>คลิก <b>ปิดพัดลม</b> กล่องเปลี่ยนเป็น <b>ยืนยัน ปิด</b> แต่บรรทัด <b>ตอนนี้: พัดลมปิดอยู่</b> ยังไม่เปลี่ยน</span></li>
<li><span>ปุ่ม <b>ตกลง</b> ในกล่องคือจุดเดียวที่สั่งจริง (บน BENTO Emulator ตอนนี้ปุ่มนี้ยังไม่ส่งเหตุการณ์ให้โค้ด บรรทัด ตอนนี้ จึงไม่เปลี่ยน)<br>อ่านในโค้ดบรรทัด 79–86 ว่ากิ่ง <code>mb.id()</code> เปลี่ยนบรรทัดนี้อย่างไร (ตาราง <code>ACTION</code> อยู่บรรทัด 61–62)</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> คลิกปุ่มซ้ายกี่ครั้งก็แค่เปลี่ยนข้อความในกล่อง ยังไม่สั่งอะไร · แม่แบบแอปของเราใช้หน้าต่างยืนยันแบบเดียวกันก่อนส่งรับทราบ</div>
<div class="tip">เดโมหยุดเองหลัง 30 วินาที ถ้าจอนิ่งแล้วปุ่มไม่ตอบ ให้กด <b>▶ Run on Emulator</b> ใหม่</div>
</div>
</div>

---

## ของจริงในแอป: คำสั่งเดียว ผลได้สามแบบ

<div class="trio anim-in">
<figure><img src="img/course/app-wait.webp" alt="ส่งคำสั่งหมายเลข 1 แล้ว รอบอร์ดตอบ ปุ่มกดไม่ได้"><figcaption style="font-size:.76em"><b>รอ</b> "ส่งคำสั่ง #1 แล้ว รอบอร์ดตอบ..." ปุ่มกดซ้ำไม่ได้</figcaption></figure>
<figure><img src="img/course/app-acked.webp" alt="บอร์ดรับแล้ว คำสั่งหมายเลข 1 405 มิลลิวินาที"><figcaption style="font-size:.76em"><b>ได้ ack</b> "บอร์ดรับแล้ว คำสั่ง #1"</figcaption></figure>
<figure><img src="img/course/app-noack.webp" alt="ไม่มีคำตอบใน 5 วินาที อย่าเชื่อว่าสำเร็จ"><figcaption style="font-size:.76em"><b>เงียบ 5 วินาที</b> "ไม่มีคำตอบ … อย่าเชื่อว่าสำเร็จ"</figcaption></figure>
</div>

<div class="tip">บอร์ดปฏิเสธได้ด้วย <code>"ok":0</code> พร้อมเหตุผล แอปต้องบอกตามนั้น · คำสั่งส่งแบบ <code>retain: false</code> เสมอ ไม่อย่างนั้นใครต่อเข้ามาทีหลังจะได้คำสั่งเก่าซ้ำ</div>

<div class="credit">ภาพจากแม่แบบ Mobile App ของคอร์ส · ภาพทั้งสามจากโหมดทดลอง ภาพขวาปิดคำตอบของบอร์ดทดลองไว้ แทนการปิด Eva Kit</div>

---

## สั่งอะไรได้จากมือถือ: ระบบจริงเขาขีดเส้นไว้แล้ว

<div class="duo" style="grid-template-columns:1fr">
<figure><img src="img/ex/hmi-elder-care-scene-basic.webp" alt="จอบ้านพักผู้สูงอายุ มีปุ่มรับทราบเตือน" style="max-height:180px;object-fit:contain"><figcaption><b>สั่งได้</b> รับทราบเตือน (มีคนไปดูแล้ว ไม่ใช่ปิดเหตุ) ปุ่มบนจอนี้คือ <code>ack()</code> บรรทัด 675</figcaption></figure>
<figure><img src="img/ex/hmi-security-scene-basic.webp" alt="จอป้อมยาม หัวจอเขียนว่ารีเซ็ตไฟไหม้ได้ที่แผงเท่านั้น" style="max-height:180px;object-fit:contain"><figcaption><b>ห้ามสั่งจากจอนี้</b> รีเซ็ตสัญญาณไฟไหม้ (หัวจอ และคอมเมนต์บรรทัด 21) · กติกาคอร์ส: แอปสั่งได้แค่รับทราบ ไม่สั่งเดินเครื่อง หยุดฉุกเฉิน หรือปลดล็อกประตู</figcaption></figure>
</div>

<div class="warn">หยุดฉุกเฉินและอินเตอร์ล็อกอยู่ที่ตัวเครื่องเสมอ · ดูหัวจอซ้าย: "รีเซ็ตไฟไหม้ได้ที่แผงเท่านั้น"</div>

<div class="try"><b>อ่านเอง ใน Emulator</b> · <code>hmi-security-scene-basic</code> บรรทัด 162 (ป้ายหัวจอ) · <code>hmi-home-ui-scene-mid</code> บรรทัด 550 <code>CONFIRM_MS = 60000</code> คำสั่งเสียงรอยืนยัน · <code>hmi-home-ui-scene-pro</code> เป็นของ Dev Kit อ่านใน Emulator เท่านั้น</div>

<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic" target="_blank">hmi-elder-care-scene-basic</a> · <a href="https://ide.bentoedge.com/?example=hmi-security-scene-basic" target="_blank">hmi-security-scene-basic</a></div>

---

<!-- _class: sec -->

<div class="when">0:50 – 2:20 · ลงมือ กิจกรรม 1 → 4 (พักหลังกิจกรรม 2)</div>

# กิจกรรมของวันนี้

<div class="lead">ทำคนเดียวได้ทุกกิจกรรม กิจกรรมที่ผ่านคือระดับของวันนี้ (0–5)</div>

<div class="flow"><b>กิจกรรม 1<br>โหมดทดลอง</b><i>→</i><b>กิจกรรม 2<br>ค่าจริง</b><i>→</i><b>กิจกรรม 3<br>คำสั่ง 1 คำสั่ง</b><i>→</i><b>กิจกรรม 4<br>ที่ผู้จัดการอยากได้</b><i>→</i><b>งานรวม<br>มือถือจริง</b></div>

<div class="budget"><span>แม่แบบ <b>sessions/s12-mobile-app/app-template/</b></span><span>เปิดผ่าน <b>http://localhost:8000</b></span><span>Scene: พอร์ต MQTT <b>+ 6200</b> ที่ <b>/mqtt</b></span></div>

<div class="chal"><b>ท้าทาย:</b> แอปของใครตอบคำถามของผู้จัดการได้ในแวบเดียว โดยไม่ต้องเลื่อนจอ?</div>

---

## กิจกรรม 1 เปิดแอปของฉันในโหมดทดลอง

<div class="play">
<div>
<div class="duo">
<figure><img src="img/course/s11-act1-demo.webp" alt="เลข 1 ที่ป้ายทดลองและแถบโหมดทดลอง เลข 4 ที่ชื่อแอปและชื่อค่าพร้อมหน่วย"><figcaption>หัวแอป: ① ป้ายโหมดทดลอง ④ ชื่อ หน่วย</figcaption></figure>
<figure><img src="img/course/s11-act1-footer.webp" alt="เลข 4 ที่บรรทัดหัวข้อท้ายแอป"><figcaption>④ ท้ายแอป: หัวข้อของตัวเอง</figcaption></figure>
</div>
<div class="credit">ภาพจากแม่แบบ Mobile App ของคอร์ส ขนาดมือถือ · เลขในภาพตรงกับขั้นทางขวา (ขั้น 2–3 ไม่มีในภาพ)</div>
</div>
<div>
<p><b>เปิด</b> ก. คัดลอก <code>app-template</code> เปลี่ยนชื่อสำเนาเป็น <code>my-app</code> ข. เปิด Terminal (Windows: Command Prompt) ในโฟลเดอร์นั้น ค. รัน <code>python3 -m http.server 8000</code> ค้างไว้</p>
<ol class="steps">
<li><span>เปิด Chrome พิมพ์ <code>http://localhost:8000/?mode=demo</code> ในช่องที่อยู่</span></li>
<li><span>กด F12 (Mac: ⌘+⌥+I)<br>กดปุ่มรูปมือถือ (<b>Toggle device toolbar</b>) แล้วเลือกขนาดมือถือ</span></li>
<li><span>เปิดไฟล์ <code>app.js</code> ใน <code>my-app</code> ด้วยโปรแกรมแก้ไขข้อความ<br>แก้ <code>CONFIG</code> ให้ตรงไฟล์ Eva Kit ของคาบ 11: <code>TITLE</code> <code>PREFIX</code> <code>DEVICE</code> <code>VALUE_KEY</code> <code>VALUE_TH</code> <code>UNIT</code><br>เลือก <code>THEME</code> <code>VISUAL</code> แล้วบันทึกไฟล์</span></li>
<li><span>กดโหลดหน้าใหม่ ดูชื่อ หน่วย และบรรทัดท้ายหน้า</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ชื่อและหน่วยของหน้างานตัวเอง ป้าย "โหมดทดลอง" และบรรทัดท้ายหน้าตรงกับตารางใน dt-4 · <b>ไม่มีบอร์ด</b> ทำได้เลย กิจกรรมนี้ไม่ใช้บอร์ด</div>
</div>
</div>

<div class="tip">① หน้าว่าง แปลว่าเปิดด้วย <code>file://</code> ② แก้แล้วไม่เปลี่ยน กด Shift+โหลดใหม่ (เบราว์เซอร์เก็บไฟล์เก่า) ③ ดู F12 › Console ④ Windows ใช้ <code>py -m http.server 8000</code></div>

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
<div class="shot"><img src="img/course/app-template-demo.webp" alt="หัวแอปและการ์ดค่าที่วัด" style="max-height:240px"></div>
<div class="anim-in" style="font-size:.74em">
<p>① <code>TITLE</code> → หัวแอป</p>
<p>② <code>DEVICE</code> · <code>PREFIX</code> → บรรทัดใต้หัว และหัวข้อท้ายหน้า</p>
<p>③ ถ้า <code>VALUE_KEY</code> สะกดต่างจากฝั่ง Eva Kit การ์ดจะว่างตลอด</p>
<p>④ <code>CLASS_USER</code> → ชื่อผู้ใช้โบรกเกอร์ห้องเรียน</p>
</div>
</div>
</div>

<div class="tip">ทับค่าทางที่อยู่ได้ <code>?mode=scene&amp;device=eva-07&amp;prefix=elder/</code> · แอปตรวจรูปแบบก่อนใช้เสมอ (ชื่อบอร์ดไม่เกิน 23 ตัว · คำนำหน้าพิมพ์เล็กมี <code>/</code>)</div>

---

## กิจกรรม 2 อ่านค่าจริงจาก Eva Kit ในโหมด Scene

<div class="play">
<div>
<div class="duo">
<figure><img src="img/course/s12-web-count.webp" alt="แถบล่างของ Scene อุปกรณ์ 0 เว็บ 0 ก่อนเปิดแอป อุปกรณ์ 1 เว็บ 1 หลังเปิด ป้ายแอป ต่อแล้ว Scene บนเครื่องนี้"><figcaption>① ก่อนเปิดแอป ② หลังเปิด ③ ป้าย ต่อแล้ว</figcaption></figure>
<figure><img src="img/course/app-stale.webp" alt="การ์ดค่าจางลง ขอบเส้นประ ขึ้นว่าขาดการติดต่อ 18 วินาที ค่าเก่า"><figcaption>ค่าเงียบ ต้องเห็นแบบนี้ (ภาพจากโหมดทดลองที่ปิดบอร์ดทดลอง)</figcaption></figure>
</div>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 · แม่แบบ Mobile App</div>
</div>
<div>
<ol class="steps">
<li><span>เปิด <code>app.js</code> ไปที่บรรทัด 54 (<code>scene: { … url: … }</code>)<br>แก้ <code>url</code> เป็นบรรทัด <b>WebSocket:</b> จากแผง <b>ต่อบอร์ด</b> (หน้า "ลองเล่น: อ่านพอร์ต WebSocket") เช่น <code>ws://127.0.0.1:38801/mqtt</code> แล้วบันทึกไฟล์</span></li>
<li><span><b>Eva Kit:</b> รัน <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/examples/s11_eva_field_node.py" target="_blank"><code>s11_eva_field_node.py</code></a> จนป้ายบนจอบอร์ดเปลี่ยนจาก SIM เป็น LIVE (ตามกิจกรรม 2 คาบ 11)</span></li>
<li><span>ดูเลขในช่อง <b>เว็บ</b> ที่แถบล่างสุดของ Scene จดไว้<br>เปิด <code>http://localhost:8000/?mode=scene</code> <b>บนโน้ตบุ๊กที่รัน Scene</b><br>หมุนลูกบิดบน Eva Kit ดูตัวเลขบนแอปเปลี่ยนตาม</span></li>
<li><span>ดูช่อง <b>เว็บ</b> และ <b>อุปกรณ์</b> ที่แถบล่างสุดของ Scene อีกครั้ง เทียบกับเลขที่จดไว้</span></li>
<li><span><b>Eva Kit:</b> ถอดสายแล้วดูแอป</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ป้ายหัวแอปเป็น <b>ต่อแล้ว</b> · ตัวเลขบนแอปตรงกับจอ Eva Kit หลังบอร์ดส่งรอบถัดไป · ช่อง เว็บ และ อุปกรณ์ เพิ่มขึ้น 1 · ถอดสายแล้วการ์ดจางลงและขึ้น "ขาดการติดต่อ" เมื่อเงียบเกิน <code>STALE_S</code></div>
<div class="tip"><b>ไม่มีบอร์ด</b> ข้ามขั้น 2–5 แล้วทำ <b>งานรวม ทาง B</b> (MQTT Explorer ส่ง telemetry แทนบอร์ด) · reTerminal: หน้าถัดไป</div>
</div>
</div>

---

## กิจกรรม 2 ต่อ ขั้นของ reTerminal และเมื่อต่อไม่ได้

<div class="coach"><b>reTerminal: โค้ชสาธิต (ถ้าบอร์ดพร้อม)</b> โค้ชตั้ง <code>RET</code> ใน <code>CONFIG</code> เป็นชื่อที่จับคู่ของ reTerminal ให้ป้าย <b>ส่งต่อให้ reTerminal: เปิด</b> ขึ้นบนแอป แล้วเปิดจอ reTerminal ดูว่าขึ้นค่าจาก Eva Kit หรือไม่ ผลดูบนจอจริงกับโค้ช ผู้เรียนไม่ต้องจับคู่เอง</div>

<div class="tip"><b>ไม่มีบอร์ด หรือ reTerminal ไม่พร้อม</b> ดูภาพจอ reTerminal ในหน้าถัดไป (<code>hmi-elder-care-scene-basic</code> มีภาพจากบอร์ดจริงและจาก Emulator)</div>

<div class="tip">① ต่อไม่ได้: ลืม +6200 หรือ <code>/mqtt</code> ② เปิดหน้าแอปจาก <code>http://localhost:8000</code> บนเครื่องที่รัน Scene เท่านั้น (Scene รับหน้าเว็บจากเครื่องนี้ทุกพอร์ต) ③ ต่อได้แต่ไม่มีค่า: เทียบบรรทัดท้ายแอปกับแผงข้อความ MQTT ④ ชื่อ reTerminal ไม่ใช่ <code>ret-07</code>: เติม <code>&amp;ret=&lt;ชื่อที่จับคู่&gt;</code> ท้ายที่อยู่หน้าแอป</div>

---

## กิจกรรม 2 ต่อ อ่านค่าเก่าในตัวอย่างหน้างาน: hmi-elder-care-scene-basic

<div class="play" style="grid-template-columns:.8fr 1.5fr">
<div>
<div class="duo" style="grid-template-columns:1fr">
<figure><img src="img/ex/hmi-elder-care-scene-basic.webp" alt="จอบ้านพักผู้สูงอายุ 20 เตียง มีเรียกที่ยังเปิด ป้ายสถานะมุมล่างซ้ายเป็น SIM และปุ่มรับทราบเตือน" style="max-height:150px"><figcaption style="font-size:.7em">Emulator (ขั้น 1)</figcaption></figure>
<figure><img src="img/course/rt_board_hmi-elder-care-scene-basic.webp" alt="จอ reTerminal จริงของตัวอย่าง hmi-elder-care-scene-basic ป้ายมุมล่างซ้าย SIM Set SCENE_IP first" style="max-height:150px"><figcaption style="font-size:.7em">reTerminal จริง (ขั้น 3)</figcaption></figure>
</div>
<div class="credit">ภาพจาก Emulator และจอ reTerminal จริง · <a href="https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic" target="_blank">hmi-elder-care-scene-basic</a> · ป้ายมุมล่างซ้ายคือป้ายสถานะ (SIM ทั้งคู่)</div>
</div>
<div>
<ol class="steps">
<li><span>เปิดลิงก์ <a href="https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic" target="_blank"><code>hmi-elder-care-scene-basic</code></a> กด <b>Open in Python</b><br>ถ้าขึ้นหน้าเลือกบอร์ด เลือก <b>PSoC Edge Eval Kit</b> แล้วกด <b>▶ Run on Emulator</b></span></li>
<li><span>ดูป้ายสถานะมุมล่างซ้ายของจอ</span></li>
<li><span><b>ถ้ามี reTerminal ที่จับคู่แล้ว</b> (ตามหน้าคาบ 10) เลือกการ์ด <b>BENTO RPi (reTerminal)</b> เปิดตัวอย่างเดียวกัน กด <b>Open in Python</b> แล้ว <b>Program to Device</b> ดูป้ายมุมล่างซ้ายบนจอบอร์ด</span></li>
<li><span>อ่านโค้ด <code>draw_link()</code> บรรทัด 874–887: ป้ายมี 5 แบบ ยังไม่มีข้อมูล · SIM · LOST · STALE ค่าเก่า · LIVE<br>อ่านบรรทัด 78 <code>STALE_MS = 300000</code> เทียบกับ <code>STALE_S: 15</code> ของแอปเรา</span></li>
<li><span>อ่าน <code>on_sec_takeover()</code> บรรทัด 624–626: ถ้า <code>feed_lost()</code> ให้ใส่ <code>call_feed_lost</code> ในรายการเตือน</span></li>
<li><span>กด <b>เริ่ม</b> ที่ภารกิจ <code>sec_takeover</code> ในแท็บ <b>ภารกิจ</b> ของ Scene แล้วดูการ์ดผ่าน</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ป้ายสถานะเป็นข้อความ ไม่ใช่เลขปกติ (บอร์ดจริง: <b>SIM  Set SCENE_IP first</b>) · ตัวเลขเวลาของตัวอย่างกับของแอปต่างกัน แต่หลักเดียวกัน: เงียบเกินเวลาที่ตั้ง ต้องขึ้นป้ายค่าเก่า · <code>sec_takeover</code> ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10</div>
<div class="tip"><b>ไม่มีบอร์ด</b> ข้ามข้อ 3 ขั้นอื่นอ่านใน Emulator อยู่แล้ว ป้ายจะเป็น SIM</div>
</div>
</div>

---

## กิจกรรม 3 ส่งคำสั่งรับทราบ 1 คำสั่งที่ปลอดภัย

<div class="play">
<div>
<div class="duo">
<figure><img src="img/course/s11-act3-acked.webp" alt="เลข 1 ที่แถบแดงอันตราย เลข 2 ที่ปุ่มรับทราบเตือนและข้อความบอร์ดรับแล้ว คำสั่ง 1"><figcaption>ตอนบอร์ดตอบ: ① แถบแดง ② กดแล้วได้ ack</figcaption></figure>
<figure><img src="img/course/s11-act3-noack.webp" alt="เลข 4 ที่ข้อความไม่มีคำตอบใน 5 วินาที อย่าเชื่อว่าสำเร็จ"><figcaption>④ ตอนไม่มีคำตอบ: ต้องไม่บอกว่าสำเร็จ</figcaption></figure>
</div>
<div class="credit">ภาพจากแม่แบบ Mobile App ในโหมดทดลอง ขนาดมือถือ · เลขในภาพตรงกับขั้นทางขวา</div>
<div class="tip"><b>ไม่มีบอร์ด</b> เปิด <code>?mode=demo</code> รอแถบแดง กดรับทราบเตือน ได้ครบยืนยัน ส่ง "บอร์ดรับแล้ว" (บอร์ดทดลองตอบให้) ขั้นเงียบทำใน <b>งานรวม ทาง B</b> โดยไม่ Publish <code>ack</code> · ตัวอย่าง <code>aiot-s04-13-confirm-before-acting</code> อยู่ในหน้า "ลองเล่น: สั่งของจริง"</div>
</div>
<div>
<ol class="steps">
<li><span><b>Eva Kit:</b> หมุนลูกบิดจนอันตราย (85 ขึ้นไป) แถบแดงบนแอปขึ้น</span></li>
<li><span>กดปุ่ม <b>รับทราบเตือน</b> ในแอป<br>อ่านหน้าต่างยืนยัน <code>ส่ง "รับทราบเตือน" ไปที่ eva-07?</code> พร้อมหัวข้อและข้อมูล แล้วกด <b>OK</b><br>ดูใต้ปุ่ม ขึ้น "บอร์ดรับแล้ว คำสั่ง #n" และจอ Eva Kit ขึ้น "รับทราบแล้ว"</span></li>
<li><span>ใน Scene เปิดสวิตช์ <b>แผงช่าง</b> (ถ้ายังไม่เปิด)<br>แผง <b>ข้อความ MQTT</b> ดูแถว <code>…/cmd</code> แล้ว <code>…/ack</code> ที่ <code>id</code> ตรงกัน</span></li>
<li><span><b>Eva Kit:</b> ถอดสายแล้วกด <b>รับทราบเตือน</b> อีกครั้ง กด <b>OK</b><br>เปิด <code>app.js</code> คลิกท้ายบรรทัด 21 (<code>//   - ...</code>) กด Enter แล้วเติมตาราง <b>ทุก topic ทุกคำสั่ง</b> ทีละบรรทัด ขึ้นต้นด้วย <code>//</code></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ยืนยัน → ส่ง → <code>ack</code> ครบหนึ่งรอบ · บอร์ดปิดแล้วใต้ปุ่มขึ้น "ไม่มีคำตอบใน 5 วินาที อย่าเชื่อว่าสำเร็จ" แอปไม่บอกว่าสำเร็จ · อธิบายตารางให้โค้ชฟังได้โดยไม่ต้องอ่าน</div>
</div>
</div>

<div class="tip">① ขึ้น "ยังไม่ได้ต่อ broker" แปลว่าป้ายยังไม่เป็น ต่อแล้ว ② มี <code>cmd</code> แต่ไม่มี <code>ack</code> แปลว่าหัวข้อ cmd ของแอปกับบอร์ดไม่ตรงกัน</div>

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
<div class="shot"><img src="img/course/app-noack.webp" alt="ข้อความไม่มีคำตอบใน 5 วินาที" style="max-height:260px"></div>
<div class="anim-in" style="font-size:.74em">
<p>① คนต้องเห็นหัวข้อและข้อมูลก่อนกดตกลง</p>
<p>② นาฬิกาเริ่มเดิน <b>ก่อน</b> publish ถ้าหมดเวลาแปลว่า "ไม่รู้"</p>
<p>③ <code>ack</code> ที่ id ไม่ตรง ไม่นับ</p>
</div>
</div>
</div>

---

## กิจกรรม 4 เพิ่ม 1 อย่างที่ผู้จัดการอยากเห็น

<div class="play">
<div>
<div class="duo">
<figure><img src="img/course/myscene-s12-app.webp" alt="ส่วนหน้างานของแอปขึ้นหัวข้อ machine_control/press/state เทียบกับแถวในแผงข้อความ MQTT" style="background:#0d1117"><figcaption>การ์ด <b>หน้างาน</b> ที่ใส่ <code>SCENE_TOPICS</code> แล้ว (ภาพจาก Scene 0.6.9)</figcaption></figure>
<figure><img src="img/ex/hmi-elder-care-scene-basic.webp" alt="จอ reTerminal นับเรียกที่ยังเปิด และค้างกี่วินาที"><figcaption>ไอเดียจากจอตัวอย่าง <code>hmi-elder-care-scene-basic</code>: เรียกที่ยังเปิด ค้างนานเท่าไร</figcaption></figure>
</div>
<div class="credit">ภาพจากแม่แบบ Mobile App และ BENTO Emulator</div>
</div>
<div>
<ol class="steps">
<li><span>เลือก 1 อย่างจากการบ้าน "ผู้จัดการอยากรู้ 3 อย่าง" เช่น <code>SCENE_TOPICS</code> (ใส่หัวข้อ <code>"elder/alarms"</code> ที่ตัวอย่าง <code>hmi-elder-care-scene-basic</code> ใช้ ตามบรรทัด 98) นับครั้งที่อันตราย เวลารอรับทราบนานสุด CSV</span></li>
<li><span>เขียนโค้ดที่เพิ่มเอง ทีละอย่าง แล้วอ่านทุกบรรทัด อธิบายทุก topic ที่ใช้ได้</span></li>
<li><span>กดโหลดแอปใหม่ เปิด F12 › Console ต้องไม่มีข้อความสีแดง<br>ทดสอบในโหมด demo แล้วทดสอบในโหมด scene</span></li>
<li><span>เขียนบันทึกการต่อยอดทับบรรทัด 21 (<code>//   - ...</code>) ของ <code>app.js</code>: เพิ่มอะไร ตัวเองแก้อะไร<br>ใน Chrome เลือก <b>ติดตั้ง</b> เป็นแอป</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> สิ่งที่เพิ่มขึ้นบนแอปในโหมด demo · มีบอร์ด: ทำงานกับค่าจริงจาก Eva Kit ด้วย · เปิดจากไอคอนที่ติดตั้งได้ · โค้ชชี้บรรทัดที่เพิ่ม 1 บรรทัด แล้วอธิบายได้</div>
<div class="tip"><b>ไม่มีบอร์ด</b> ทำให้ครบในโหมด demo กับโหมด class (ส่ง JSON ด้วย MQTT Explorer แทนบอร์ด)</div>
</div>
</div>

<div class="tip">① ข้อความจาก MQTT ขึ้นจอด้วย <code>textContent</code> ② ไม่เห็นเมนูติดตั้ง: ต้องเปิดจาก <code>http://localhost</code> หรือ https ③ ทีละอย่าง ทดสอบทีละอย่าง</div>

---

<!-- _class: sec -->

<div class="when">2:20 – 2:45 · งานรวม (ระดับ 5)</div>

# งานรวม · เปิดแอปบนมือถือจริงของผู้จัดการ

<div class="lead">ทาง B (โบรกเกอร์ห้องเรียน) เป็นทางหลัก ถ้าโค้ชยืนยันว่าสะพานของ Scene ใช้ได้ เลือกทาง A แทนก็ได้</div>

<div class="flow"><b>ค่าเปลี่ยน</b><i>→</i><b>แถบแดง</b><i>→</i><b>รับทราบ</b><i>→</i><b>บอร์ดตอบ ack</b><i>→</i><b>อธิบายทุก topic</b></div>

<div class="boss" style="color:#37474f"><b>ไม่มีบอร์ด</b> ทาง B ใช้ MQTT Explorer ส่งค่าแทนบอร์ดได้ ทาง A ต้องมีค่าวิ่งใน Scene อยู่ก่อน · <b>ผ่านเมื่อ</b> มือถือจริงแสดงค่าจริง (ไม่ใช่ demo) แถบเตือน และรับทราบได้ <code>ack</code> · บอกได้ว่าทางที่เลือก ใครอ่านข้อมูลนี้ได้บ้าง · ทาง A มือถืออ่านอย่างเดียว กดรับทราบจากโน้ตบุ๊ก</div>

---

## งานรวม ทาง A: สะพานของ Scene ไป broker ภายนอก

<div class="play">
<div>
<div class="duo">
<figure><img src="img/course/s12-bridge.webp" alt="เลข 1 สวิตช์ส่งต่อไปยังโบรกเกอร์ภายนอก เลข 2 broker.emqx.io TLS 8883 wss 8084 เลข 3 รหัสกลุ่มที่ปิดไว้ ปุ่มรหัสใหม่"><figcaption>① สวิตช์ ② โบรกเกอร์สาธารณะ ③ รหัสกลุ่ม</figcaption></figure>
<figure><img src="img/guide/bridge_filter_th.svg" alt="สะพานไม่ส่ง security sys online sim และหัวข้อที่มีคำว่า trust ใครรู้รหัสกลุ่มอ่านได้" style="background:#fff"><figcaption>สะพานกรองอะไร · ใครรู้รหัสกลุ่มอ่านได้</figcaption></figure>
</div>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 (สวิตช์ยังปิด รหัสกลุ่มปิดไว้) · ภาพขวาจากคู่มือ BENTO Scene ภาคผนวก สะพานไปยังโบรกเกอร์ภายนอก</div>
</div>
<div>
<ol class="steps">
<li><span>ใน Scene เปิด <b>ตั้งค่า</b> › <b>การเชื่อมต่อ</b> › <b>โบรกเกอร์ภายนอก</b><br>เปิดสวิตช์ <b>ส่งต่อไปยังโบรกเกอร์ภายนอก</b> ①<br>จด <b>รหัสกลุ่ม</b> ③ (ขึ้นตั้งแต่สวิตช์ยังปิด)</span></li>
<li><span>จดชื่อและพอร์ต wss ในช่อง <b>โบรกเกอร์สาธารณะ</b> ②<br>ใน <code>app.js</code> หาบรรทัด <code>bridge: {</code> (บรรทัด 57) ตั้ง <code>url</code> = <code>"wss://broker.emqx.io:8084/mqtt"</code><br>ตั้ง <code>root</code> = <code>"bento/&lt;รหัสกลุ่ม&gt;/"</code> แล้วบันทึกไฟล์</span></li>
<li><span>ต่อมือถือเข้า Wi-Fi วงเดียวกับโน้ตบุ๊ก<br>เปิดเบราว์เซอร์มือถือ พิมพ์ <code>http://&lt;IP โน้ตบุ๊ก&gt;:8000/?mode=bridge</code> (IP คือเลขช่อง <b>IP เครื่องนี้</b> ในแผง <b>ต่อบอร์ด</b> ของ Scene เลขเดียวกับ <code>SCENE_IP</code> ของคาบ 11)</span></li>
<li><span>มือถือ<b>อ่านอย่างเดียว</b> สะพานไม่ส่งคำสั่งจากข้างนอกถึงบอร์ด กดรับทราบและดูคำตอบที่แอปบนโน้ตบุ๊ก</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ป้ายหัวแอปบนมือถือขึ้น "ต่อแล้ว · สะพาน Scene → broker สาธารณะ" และค่าจาก Eva Kit ขึ้นตามจอ ถ้าไม่มีค่า หัวข้อต้องขึ้นต้น <code>bento/&lt;รหัสกลุ่ม&gt;/</code></div>
<div class="warn"><b>รหัสกลุ่มไม่ใช่รหัสผ่าน</b> TLS กันแค่ทางระหว่าง Scene กับ broker · ใช้กับข้อมูลฝึกเท่านั้น</div>
</div>
</div>

---

## งานรวม ทาง B (1/2): ตั้งแอปให้ต่อโบรกเกอร์ห้องเรียน

<div class="play">
<div>
<div class="see"><b>ควรเห็น</b> เมื่อจบ 3 ขั้น ป้ายหัวแอปเป็น <b>ต่อแล้ว · โบรกเกอร์ห้องเรียน</b> และการ์ดค่ายังขึ้น "ยังไม่มีข้อมูล" (ยังไม่มีบอร์ดส่ง ไม่ใช่ 0)</div>
<div class="tip">① ป้ายขึ้น "ตั้ง CLASS_USER ใน app.js ให้ครบ": <code>CLASS_USER</code> ยังเป็นตัวยึด แก้เป็นชื่อผู้ใช้พิมพ์เล็ก แล้วโหลดหน้าใหม่ ② ขึ้น auth หรือ password ผิด: หยุด อย่าลองวน ตรวจรหัสผ่านบนบัตร ถ้าบัตรหาย กด <b>ขอรหัสผ่าน MQTT ใหม่</b> ที่ /me (รหัสใหม่แสดงครั้งเดียว รหัสเดิมใช้ไม่ได้ทันที)</div>
</div>
<div>
<ol class="steps">
<li><span>เปิด <b>broker.bentoedge.com/me</b> ดูชื่อผู้ใช้ของตัวเอง (รหัสผ่านอยู่บนบัตร ไม่เขียนลงไฟล์)</span></li>
<li><span>เปิด <code>app.js</code> ตั้ง <code>CLASS_USER</code> = <code>"&lt;ชื่อผู้ใช้&gt;"</code> (พิมพ์เล็กทั้งหมด) แล้วบันทึกไฟล์</span></li>
<li><span>เปิด <code>http://localhost:8000/</code> ใน Chrome<br>พิมพ์รหัสผ่านในช่องของแอป ถ้า Chrome ถามบันทึกรหัสผ่าน กด <b>ไม่</b></span></li>
</ol>
</div>
</div>

---

## งานรวม ทาง B (2/2): แทนบอร์ดด้วย MQTT Explorer แล้วเปิดบนมือถือ

<div class="play">
<div>
<div class="shot"><img src="img/course/s11-pathb-ide.webp" alt="BENTO IDE เลข 1 ที่บรรทัดตั้งค่าหัวไฟล์ เลข 2 ที่ปุ่ม Run on Emulator ป้าย LIVE และบรรทัดใน TERMINAL" style="max-height:300px"></div>
<div class="credit">เลข 1 ที่บรรทัด <code>USE_CLASS_BROKER = True</code> เลข 2 ที่ปุ่ม Run on Emulator · ชื่อผู้ใช้ในภาพเป็นบัญชีตัวอย่าง</div>
<div class="see"><b>ควรเห็น</b> แถบแดงขึ้น กดรับทราบแล้วแอปขึ้น "บอร์ดรับแล้ว" · ใช้บอร์ดจริงแทน MQTT Explorer ได้ถ้าส่งเข้า <code>bento/&lt;ชื่อผู้ใช้&gt;/…</code> ตามเดียวกัน</div>
</div>
<div>
<ol class="steps">
<li><span>เปิด MQTT Explorer สร้างการเชื่อมต่อใหม่: Host <code>broker.bentoedge.com</code> Port <code>8886</code> Username และ Password ของตัวเอง เปิด Encryption (tls)<br>กด Connect แล้ว subscribe <code>bento/&lt;ชื่อผู้ใช้&gt;/#</code></span></li>
<li><span>Publish ไปหัวข้อท้ายหน้าแอป <code>.../elder/dev/eva-07/telemetry</code> เช่น <code>{"dev":"eva-07","seq":2,"level":92,"lvl":2,"alarms":["value_high"]}</code> (ไม่ติ๊ก retain) แถบแดงต้องขึ้น</span></li>
<li><span>กด <b>รับทราบเตือน</b> ในแอป กด <b>OK</b> ดูแถว <code>.../cmd</code> ใน MQTT Explorer<br>Publish ตอบที่ <code>.../ack</code> ด้วย <code>{"id":1,"ok":1,"why":"acked"}</code> (<code>id</code> ตรงกับใน <code>cmd</code>)</span></li>
<li><span>ต่อมือถือเข้า Wi-Fi วงเดียวกับโน้ตบุ๊ก<br>เปิดเบราว์เซอร์มือถือ พิมพ์ <code>http://&lt;IP โน้ตบุ๊ก&gt;:8000/</code> แล้วพิมพ์รหัสผ่านในช่องของแอปอีกครั้ง</span></li>
</ol>
</div>
</div>

<div class="tip">① ส่งแล้วแอปเงียบ: หัวข้อต้องตรงทุกตัวอักษรกับบรรทัดท้ายหน้าแอป และขึ้นต้น <code>bento/&lt;ชื่อผู้ใช้&gt;/</code> ② กดรับทราบแล้ว "ไม่มีคำตอบ": ยังไม่ได้ Publish ack ที่ <code>.../ack</code> ภายใน 5 วินาที กดใหม่แล้วตอบเร็วขึ้น ③ ทาง A ไม่มีค่า: หัวข้อต้องขึ้นต้น <code>bento/&lt;รหัสกลุ่ม&gt;/</code></div>

---

## ความสามารถเพิ่มเติม (ไม่บังคับ) ทำเพิ่มถ้าเสร็จเร็ว

<div class="cols">
<div>
<div class="quest"><b class="lv">เพิ่มเติม 1</b> แจ้งเตือนบนเครื่อง: กด "เปิดการแจ้งเตือนบนเครื่องนี้" ทำให้อันตราย · ปิดแอปแล้วยังเตือนไหม ต่างจาก push จากเซิร์ฟเวอร์อย่างไร</div>
<div class="quest"><b class="lv">เพิ่มเติม 2</b> ดู Eva Kit 2 ตัว (เพื่อนสายเดียวกันที่ยินยอม) ด้วย <code>DEVICE</code> สองค่า โดยไม่ใช้ wildcard</div>
</div>
<div>
<div class="shot"><img src="img/course/app-danger.webp" alt="แอปขณะแถบแดงอันตรายขึ้น" style="max-height:330px"></div>
<div class="credit">ภาพจากแม่แบบ Mobile App ของคอร์ส · ทำให้อันตรายแบบนี้ แล้วดูว่าแจ้งเตือนขึ้นไหมตอนแอปอยู่เบื้องหลัง</div>
</div>
</div>

---

## ดูค่าผสมจริงกับจำลองบนแอปมือถือ (ขั้น A)

<div class="quest"><b class="lv">ผสมจริง + จำลอง</b> ค่าบนแอปมีทั้งจริงและจำลอง<br><b>ทำ:</b> เปิดแอปโหมด scene เทียบค่า 2 ค่ากับแผงข้อความ MQTT ดูคอลัมน์ <b>ที่มา</b> ว่าค่าไหนจริงค่าไหนจำลอง แล้วเขียนไว้ใต้ภาพของแอป<br><b>ผ่านเมื่อ:</b> ภาพแอปพร้อมคำบรรยาย 2 ค่า: ค่า · ที่มา (จริง/จำลอง)</div>

<div class="tip">ป้าย <b>จริง</b> / <b>จำลอง</b> และคอลัมน์ <b>ที่มา</b> บอกว่าค่ามาจากไหน ขั้นเต็มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/HYBRID_th.md" target="_blank">ผสมจริง + จำลอง</a> ขั้น D (แทน gateway หรือ PLC) จะมาทีหลัง</div>

---

## ต่อแอปเข้าโบรกเกอร์ห้องเรียน broker.bentoedge.com

<div class="quest"><b class="lv">โบรกเกอร์ห้องเรียน</b> แอปมือถือต่อโบรกเกอร์ห้องเรียนผ่าน wss (หน้าเว็บต้องเข้ารหัส ใช้พอร์ต <code>1884</code> ไม่ได้)<br><b>ทำ:</b><br>① เปิด <b>broker.bentoedge.com/me</b> ดูชื่อผู้ใช้ รหัสผ่านอยู่บนบัตร (บัตรหาย กด <b>ขอรหัสผ่าน MQTT ใหม่</b> ที่หน้านั้น)<br>② ใน <code>app.js</code> ตั้ง <code>CLASS_USER</code> เป็น <code>&lt;ชื่อผู้ใช้&gt;</code> (พิมพ์เล็กทั้งหมด) แล้วบันทึกไฟล์ (แอปเริ่มที่โหมด <code>class</code> อยู่แล้ว: <code>USE_CLASS_BROKER: true</code>)<br>③ เปิดแอป พิมพ์รหัสผ่านในช่องที่ไม่โชว์ตัวอักษร ไม่เขียนลงไฟล์ ถ้า Chrome ถามบันทึกรหัสผ่าน กด <b>ไม่</b> <b>ห้าม commit รหัสผ่านลง repo หรือหน้าที่แชร์</b><br>④ topic ของแอปขึ้นต้น <code>bento/&lt;ชื่อผู้ใช้&gt;/</code> (บรรทัด topic ท้ายหน้าแอปบอกเต็ม เช่น <code>bento/&lt;ชื่อผู้ใช้&gt;/elder/dev/eva-07/telemetry</code>) ให้ตัวส่ง (MQTT Explorer) ส่ง JSON ไปที่ topic นั้น เช่น <code>{"dev":"eva-07","seq":1,"level":50,"lvl":0}</code><br><b>ผ่านเมื่อ:</b> ป้ายหัวแอปขึ้น <code>ต่อแล้ว · โบรกเกอร์ห้องเรียน</code> และเห็นค่าที่ส่งเองบนหน้าแอป</div>

<div class="tip">ทางหลักคือ TLS พอร์ต <code>8886</code> (ใบรับรองสาธารณะ ไม่ต้องติดตั้งไฟล์) ใช้ได้กับ Eva Kit · reTerminal โมดูล MQTT ใช้พอร์ต <code>1884</code> (ไม่เข้ารหัส) โค้ชบอกค่าที่ใช้ · Eva Kit ต้องเฟิร์มแวร์ 1.13.4 ขึ้นไป เฉพาะ <code>broker.bentoedge.com</code> เก่ากว่านั้นใช้ทางสำรอง <code>1884</code> (ไม่เข้ารหัส) <code>mosquitto</code> และ Python (paho 2) ใช้ได้ทั้งสองพอร์ต ส่วน MQTT Explorer หน้าเว็บใช้ <code>wss</code> <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/CLASS_BROKER_th.md" target="_blank">ค่าที่ต้องใช้ topic และเมื่อต่อไม่ได้</a></div>

---

## ให้แอปแสดงค่าที่ภารกิจใช้ตัดสิน (สนามของฉัน)

<div class="quest"><b class="lv">หน้างานของกลุ่ม</b> แอปแสดงหัวข้อที่ภารกิจของกลุ่มใช้ตัดสิน<br><b>ทำ:</b><br>① อ่าน <code>on_&lt;id&gt;()</code> ว่าใช้หัวข้อไหน แล้วหาแถวนั้นในแผง <b>ข้อความ MQTT</b> (เปิดสวิตช์ <b>แผงช่าง</b> ก่อน)<br>② ใน <code>app.js</code> บรรทัด 47 ใส่ <code>SCENE_TOPICS: ["machine_control/press/state"],</code> (ใส่คำนำหน้าด้วย) แล้วบันทึกไฟล์<br>③ โหลดแอป <code>?mode=scene</code> ใหม่ ดูส่วน <b>หน้างาน (ไม่บังคับ)</b><br>④ ใน Scene แผง <b>เหตุขัดข้อง</b> แท็บ <b>ภารกิจ</b> กด <b>เริ่ม</b> ดูว่าค่าเปลี่ยนตอนไหน<br><b>ผ่านเมื่อ:</b> ภาพแอปที่ขึ้นหัวข้อของภารกิจ และบอกได้ว่าค่าไหนที่ภารกิจใช้ตัดสิน</div>

<div class="shot"><img src="img/course/myscene-s12-app.webp" alt="เลข 1 แอปคาบ 12 ส่วนหน้างาน บรรทัด machine_control/press/state พร้อมข้อมูล เลข 2 แถวเดียวกันในแผงข้อความ MQTT ของ Scene" style="max-height:200px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 ① ส่วนหน้างานของแอป ② แถวเดียวกันในแผงข้อความ MQTT</div>

<div class="tip">สี่ขั้นทุกคาบ: ① ทายจากการ์ดภารกิจ ② คลิก <code>on_&lt;id&gt;()</code> ในแผง OUTLINE แล้วรันบนบอร์ดหรือ Emulator ที่ต่อ Scene ③ แก้ให้เป็นของฉัน ④ ให้ภารกิจตัดสิน ตารางกลุ่มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/MY_SCENE_th.md" target="_blank">สนามของฉัน</a></div>

---

## ติดขัด? 5 อาการที่เจอบ่อย

<div class="cols">
<div class="c55">

| อาการ | ลองทำ |
|---|---|
| หน้าว่าง | เปิดผ่าน `http://localhost:8000` ไม่ใช่ `file://` |
| "โหลด mqtt.js ไม่ได้" | ไม่มีเน็ต หรือแก้ `<script>` จน SRI ไม่ตรง |
| โหมด scene ต่อไม่ได้ | +6200 · `/mqtt` · เปิดบนเครื่องที่รัน Scene |
| แก้แล้วไม่เปลี่ยน | Shift+โหลดใหม่ หรือเปลี่ยนเลข `CACHE` ใน `sw.js` |
| มือถือ (https) ต่อ `ws://` ไม่ได้ | ใช้ `wss://` (ทาง B หรือ A) |

</div>
<div>
<div class="shot"><img src="img/course/app-scene-noconn.webp" alt="โหมด scene ต่อ Scene ไม่ได้ ป้ายบนหัวแอปขึ้นว่าหลุด กำลังต่อใหม่ การ์ดยังไม่มีข้อมูล" style="max-height:250px"></div>
<div class="credit">ภาพจากแม่แบบ Mobile App · โหมด scene ต่อไม่ได้: ป้าย "หลุด กำลังต่อใหม่..." ค้าง ดูพอร์ตใน <code>url</code> ให้ตรงบรรทัด WebSocket ของแผงต่อบอร์ด</div>
</div>
</div>

---

## Design Thinking: เติม Mobile App ในต้นแบบ

<div class="dt">

**ใบงาน:** `design-thinking/dt-4-prototype_th.md` และเตรียม `dt-5-test_th.md`

</div>

<div class="cols">
<div>

1. ผังข้อมูล dt-4: เติมช่อง Mobile App ด้วยหัวข้อจริงของโหมดที่ใช้
2. ติ๊ก "Mobile App เห็นค่าเดียวกัน"
3. ผู้จัดการอยากรู้ 3 อย่าง แอปตอบได้กี่อย่าง ที่เหลือเป็นงานสปรินต์คาบ 13

</div>
<div>

4. เลือกคน 1 คน (บอกแค่บทบาท) ที่จะให้ลองแอปคาบ 13 และงาน 1 อย่างที่จะให้เขาทำ

<div class="shot"><img src="img/course/app-danger.webp" alt="แอปขณะแถบแดงขึ้น" style="max-height:200px"></div>

</div>
</div>

---

<!-- video:sFsRylCQblw -->
## ดูวิดีโอ: Progressive Web Apps in 100 Seconds // Build a PWA from Scratch

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/sFsRylCQblw" title="Progressive Web Apps in 100 Seconds // Build a PWA from Scratch" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>Progressive Web Apps in 100 Seconds // Build a PWA from Scratch</b><br>ช่อง Fireship · ราว 8 นาที<br><a href="https://www.youtube.com/watch?v=sFsRylCQblw" target="_blank" rel="noopener">youtube.com/watch?v=sFsRylCQblw</a></p>
<p><b>ดูอะไร:</b> ดูว่า manifest และ service worker ทำให้เว็บติดตั้งบนมือถือและเปิดได้แม้เน็ตไม่ดี</p>
<p><b>ดูแล้วตอบ:</b> แอปผู้จัดการของเราต้องมีอะไรบ้าง จึงจะเพิ่มลงหน้าจอโทรศัพท์ได้เหมือนแอปทั่วไป</p>
</div>
</div>

---

<!-- /video:sFsRylCQblw -->

<!-- clip:begin -->
## คลิปประจำสัปดาห์ที่ 12: คลิปความรู้

<div class="clip"><b>โค้ชสุ่มให้คุณ 1 หัวข้อจากการ์ดข้างล่าง</b> ทำคลิป ยาวไม่เกิน 2:00 นาที · แนะนำแนวตั้ง 9:16 (แนวนอนก็ได้) อธิบายให้เพื่อนเข้าใจ แล้วส่งที่ space.bentoedge.com ส่งก่อนคาบ 13 หัวข้อหนึ่งมีคนได้ 2–3 คนรวมคุณ จึงต้องยกตัวอย่างจากหน้างานของตัวเอง คลิปจะได้ไม่ซ้ำกัน</div>

<div class="cards clipcards anim-in" style="grid-template-columns:repeat(5,1fr)">
<div class="card" style="background:#124e78"><b>a1 แอปเป็นผู้รับอีกคนของ broker: MQTT ผ่าน WebSocket</b>ทำไมเบราว์เซอร์ต่อ MQTT ตรง ๆ ไม่ได้ ต้องผ่าน WebSocket และพอร์ต WebSocket ของ Scene หาได้จากตรงไหน<span class="where">อ่านที่ สไลด์ "แอปก็เป็นแค่ผู้รับอีกคนของ broker เดียวกัน"</span></div>
<div class="card" style="background:#6a1b9a"><b>a2 เบราว์เซอร์ต่อได้ 4 ทาง ใครอ่านได้บ้าง</b>สี่ทางต่อต่างกันอย่างไร ทำไมยิ่งไกลยิ่งมีคนอ่านได้มาก และทำไมมือถือผ่านสะพานอ่านได้อย่างเดียว<span class="where">อ่านที่ สไลด์ "เบราว์เซอร์ต่อได้ 4 ทาง ยิ่งไกล ยิ่งมีคนอ่านได้มาก"</span></div>
<div class="card" style="background:#00695c"><b>a3 JSON จากเน็ต: ตรวจก่อนใช้ทุกครั้ง</b>ข้อความที่มาจากเครือข่ายผิดได้แบบไหนบ้าง และแอปควรตรวจอะไรก่อนเอาค่าไปแสดง<span class="where">อ่านที่ สไลด์ "JSON จากเน็ต ตรวจก่อนใช้ทุกครั้ง"</span></div>
<div class="card" style="background:#bf360c"><b>a4 ค่าเก่าต้องดูออกว่าเก่า</b>ทำไมเลขที่ค้างอยู่ 10 นาทีอันตราย แอปนับความเงียบอย่างไร และควรแสดงอะไรเมื่อข้อมูลขาด<span class="where">อ่านที่ สไลด์ "ค่าเก่าต้องดูออกว่าเก่า: แอปนับความเงียบเอง"</span></div>
<div class="card" style="background:#455a64"><b>a5 คำสั่งต้องมีคำยืนยัน: เงียบไม่ใช่สำเร็จ</b>คำสั่งเดียวมีผลได้สามแบบอะไรบ้าง ทำไมต้องรอคำยืนยัน และระบบจริงขีดเส้นไว้อย่างไรว่ามือถือสั่งอะไรได้<span class="where">อ่านที่ สไลด์ "คำสั่งต้องมีคำยืนยัน: เงียบไม่ใช่สำเร็จ" และ "สั่งอะไรได้จากมือถือ"</span></div>
</div>

<div class="tip"><b>เล่า 3 เรื่อง</b> ① มันคืออะไร ② มีประโยชน์อย่างไร ③ เทคนิคง่าย ๆ ที่ช่วยให้เข้าใจ เช่น เปรียบเทียบกับของใกล้ตัว<br>ห้ามมีรหัส Wi-Fi รหัสผ่าน หรือข้อมูลส่วนตัวของคนอื่น <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/clips/README_th.md" target="_blank">อ่านกติกาเต็ม</a></div>

---

<!-- clip:end -->

<!-- video:pabKK_ZYI40 -->
## การบ้าน ดูวิดีโอ: MQTT vs. WebSockets for IoT

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/pabKK_ZYI40" title="MQTT vs. WebSockets for IoT" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>MQTT vs. WebSockets for IoT</b><br>ช่อง HiveMQ · ราว 6 นาที<br><a href="https://www.youtube.com/watch?v=pabKK_ZYI40" target="_blank" rel="noopener">youtube.com/watch?v=pabKK_ZYI40</a></p>
<p><b>ดูอะไร:</b> แยกให้ออกว่า WebSocket คือทางเชื่อม ส่วน MQTT คือภาษาที่คุยกันบนทางนั้น</p>
<p><b>ดูแล้วตอบ:</b> ทำไมเบราว์เซอร์ต่อ broker ด้วย MQTT ธรรมดาไม่ได้ ต้องผ่าน WebSocket</p>
</div>
</div>

---

<!-- /video:pabKK_ZYI40 -->

<!-- video:cTtc90jCULU -->
## การบ้าน ดูวิดีโอ: Usability Heuristic 1: Visibility of System Status

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/cTtc90jCULU" title="Usability Heuristic 1: Visibility of System Status" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>Usability Heuristic 1: Visibility of System Status</b><br>ช่อง NNgroup · ราว 3 นาที<br><a href="https://www.youtube.com/watch?v=cTtc90jCULU" target="_blank" rel="noopener">youtube.com/watch?v=cTtc90jCULU</a></p>
<p><b>ดูอะไร:</b> ดูว่าระบบที่ดีบอกผู้ใช้เสมอว่าตอนนี้เกิดอะไรขึ้น</p>
<p><b>ดูแล้วตอบ:</b> ถ้าค่าบนแอปค้างมา 10 นาที แอปเราบอกผู้ใช้อย่างไรว่าค่านี้เก่าแล้ว</p>
</div>
</div>

---

<!-- /video:cTtc90jCULU -->

## สรุปท้ายคาบ (5 นาที)

<div class="cols">
<div>

```
s12 | กิจกรรม _/5 | มั่นใจ _/5 | โหมดที่ใช้ได้: class ☐ demo ☐ scene ☐ bridge ☐ | ติด: ___ | คาบหน้าจะลอง: ___
```

**กฎหนึ่งบรรทัดของวันนี้**

<ul class="anim-in">
<li>เบราว์เซอร์ต่อ MQTT ผ่าน <b>WebSocket</b> (+6200 ที่ <code>/mqtt</code> · หน้า https ใช้ wss)</li>
<li><b>ค่าเก่าต้องดูออกว่าเก่า</b> ยังไม่มีค่า ห้ามขึ้น 0</li>
<li>คำสั่ง: <b>ยืนยัน → id → รอ ack</b> เงียบไม่ใช่สำเร็จ</li>
<li>ใช้สะพานหรือโบรกเกอร์ ต้องรู้ <b>ใครอ่านได้บ้าง</b></li>
</ul>

</div>
<div class="c40">

<div class="goal">

**คาบหน้า (คาบ 13)** สปรินต์ MVP + ให้ผู้ใช้ลอง (Design Thinking ขั้น Test)

- นัดคนที่จะให้ลองแอป
- เตรียมงาน 1 อย่างให้เขาทำ

</div>

<div class="shot"><img src="img/course/app-acked.webp" alt="แอปบอกว่าบอร์ดรับแล้ว" style="max-height:230px"></div>

</div>
</div>
