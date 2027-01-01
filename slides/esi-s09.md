---
marp: true
theme: default
paginate: true
transition: fade
header: "ชุดเก่า ไม่ใช้อ้างอิง · [สไลด์ชุดปัจจุบัน](v2-s09.html) · [หน้าหลักคอร์ส](../index.html#s09)"
title: "คาบที่ 9 เป็นผู้ใช้ BENTO Scene: Embedded Systems Integration"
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
.quad { display:grid; grid-template-columns:repeat(4,1fr); gap:8px; }
.quad figure { margin:0; } .quad img { width:100%; max-height:120px; object-fit:contain; border-radius:6px; border:1px solid #cfd8dc; filter:none; background:#1c232c; }
.quad figcaption { font-size:.5em; }
.modes { display:grid; grid-template-columns:repeat(3,1fr); gap:8px; font-size:.7em; }
.modes div { border:2px dashed #90a4ae; border-radius:10px; padding:.25em .5em; min-height:4.2em; color:#455a64; }
</style>

<!-- _class: cover -->
<!-- _paginate: false -->

![bg right:44% vertical contain](img/ex/hmi-industry-scene-basic.webp)
![bg contain](img/guide/rb_reterminal_local_08.webp)

# คาบ 09 ลงมือจริง: เป็นผู้ใช้ BENTO Scene

## ดูหน้างานก่อน แล้วค่อยต่อบอร์ด

> **Scene กดให้เสียได้ ไม่มีอะไรพังจริง แต่บอร์ดได้ข้อความแบบเดียวกับตอนเครื่องเสียจริง**

<span class="dev scene">BENTO Scene</span> <span class="dev ret">reTerminal</span> <span class="dev eva">Eva Kit</span> (ความสามารถเพิ่มเติม)

Embedded Systems Integration คาบ 9 จาก 15

---

## วันนี้ทำอะไร: เล่นหน้างานใน Scene อธิบาย 3 โหมด แล้วต่อจอเข้า Scene

<div class="cols" style="align-items:center"><div>

<p style="font-size:.8em;margin:.15em 0"><b>ทำไม</b> หน้างานจริงมีเครื่องจักร PLC และคน และเสียได้ทุกเมื่อ Scene จำลองหน้างานไว้บนโน้ตบุ๊ก เรากดให้เสียได้ทุกสัปดาห์ โดยบอร์ดได้ข้อความแบบเดียวกับตอนเครื่องเสียจริง</p>

<p style="font-size:.8em;margin:.15em 0"><b>สายโซ่ของคอร์ส:</b> เซนเซอร์ / I/O → Eva Kit → HMI บนบอร์ด → reTerminal → Scene ของอุตสาหกรรม (วันนี้เราอยู่ที่ Scene)</p>

</div><div class="c40"><div class="shot"><img src="img/guide/m_tiny_05_watch_the_mqtt_log_th_dark.webp" alt="หน้าต่าง BENTO Scene ระบบถังน้ำเล็กที่เล่นวันนี้" style="max-height:150px"></div><div class="credit">ภาพจาก BENTO Scene ระบบถังน้ำเล็ก</div></div></div>

<div style="font-size:.86em">

| | กิจกรรม | ควรเห็นเมื่อเสร็จ |
|---|---|---|
| <img src="img/guide/m_tiny_02_choose_tiny_tank_th_dark.webp" alt="รายการเปลี่ยนระบบของ Scene" style="height:36px;filter:none"> | **1 เปิดหน้างานของสายฉัน** | บอกคำนำหน้าหัวข้อ และอ่านการ์ดค่าได้ 3 ใบ |
| <img src="img/guide/m_tiny_05_watch_the_mqtt_log_th_dark.webp" alt="แผงข้อความ MQTT และแผงเหตุขัดข้อง" style="height:36px;filter:none"> | **2 ทำให้หน้างานเสีย** เล่นเหตุแล้วรีเซ็ต | จดได้ว่าเหตุนั้นเปลี่ยนคีย์ไหนของ topic ไหน |
| <img src="img/course/s09-mission-air-low-pass.webp" alt="การ์ดภารกิจขึ้นผ่าน" style="height:36px;filter:none"> | **3 อ่านโจทย์ของกรรมการ** ภารกิจ | ภารกิจของสายเป็นภาษาคน 3 บรรทัด |
| <img src="img/steps/s09/s09-modes-2-wifi.webp" alt="ตัวช่วยตั้งค่าของ Scene การ์ดสามใบ" style="height:36px;filter:none"> | **4 สามโหมดของ Scene** (20 นาที) | อธิบายให้เพื่อนฟังครบ 3 โหมดใน 2 นาที |
| <img src="img/steps/s09/s09-pair-2-scene-same-line.webp" alt="Scene สายการผลิตบรรจุขวด PET มีบอร์ดหนึ่งตัวในแผงต่อบอร์ด" style="height:36px;filter:none"> | **งานรวม** ต่อจอของสายเข้า Scene | จอกับ Scene ใช้สายเดียวกัน (industry/) และจอต่อกับ Scene ได้ |

</div>

---

## วันนี้ทำอะไร: เล่นหน้างานใน Scene อธิบาย 3 โหมด แล้วต่อจอเข้า Scene (ต่อ)

<div class="timeline">
<div style="flex:10;background:#546e7a"><b>0:00</b>คลิปเพื่อน</div>
<div style="flex:25;background:#5e35b1"><b>0:10</b>ปูพื้น</div>
<div style="flex:45;background:#1e88e5"><b>0:35</b>กิจกรรม 1–3</div>
<div style="flex:10;background:#ff9f1c"><b>1:20</b>พัก</div>
<div style="flex:20;background:#00897b"><b>1:30</b>กิจกรรม 4<br>3 โหมด</div>
<div style="flex:35;background:#c62828"><b>1:50</b>งานรวม<br>ต่อ Scene</div>
<div style="flex:15;background:#6a1b9a"><b>2:25</b>จอแย่<br>vs จอดี</div>
<div style="flex:10;background:#f9a825"><b>2:40</b>สนาม<br>ของฉัน</div>
<div style="flex:10;background:#37474f"><b>2:50</b>สรุป</div>
</div>

<div class="doors">
<div><b>ชอบลงมือก่อน</b><br>เปิด <a href="https://ide.bentoedge.com/?example=hmi-industry-scene-basic" target="_blank"><code>hmi-industry-scene-basic</code></a> กด <b>Run on Emulator</b> ได้เลย</div>
<div><b>ชอบอ่านหลักก่อน</b><br>อ่านหน้า "ปุ่มและแผงของ Scene: หน้าต่าง 8 ส่วน"</div>
<div><b>ชอบดูตัวอย่างก่อน</b><br>ดูหน้า "จอแย่ vs จอดี" ก่อน</div>
</div>
<!-- emu-ok: b สอน Scene โหมด 1 ต่อ Emulator เข้ากับ Scene บนเครื่องเดียวกัน -->

<div class="no" style="font-size:.66em">ทุกค่าใน Scene เป็นค่าจำลอง ตัวอย่างทุกตัวเป็นงานสาธิตการสอน ไม่ใช่ระบบควบคุมหรืออุปกรณ์การแพทย์จริง ติดแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย</div>

<!-- nopic-ok: หน้านี้เป็นตารางเวลาของคาบและทางเข้า 3 ทาง ไม่มีหน้าจอของ Scene หรือบอร์ดที่ตรงกับข้อความ -->

---

## ด่านของคาบ: โค้ชติ๊ก 3 ข้อ

<div class="think"><b>ด่าน 0 (ต้นคาบ)</b> เปิด Scene ระบบของสายตัวเอง แล้วบอกโค้ชว่าคำนำหน้าหัวข้อคืออะไร (กิจกรรม 1)</div>

<ul class="gate">
<li><span><b>ด่าน 1</b> สมุดมีบรรทัด <code>เหตุ __ → topic __ คีย์ __ เปลี่ยนจาก __ เป็น __</code> และระบบกลับปกติหลังรีเซ็ต (กิจกรรม 2)</span></li>
<li><span><b>ด่าน 2</b> อธิบายให้เพื่อน 1 คนฟังครบ 3 โหมดใน 2 นาที พร้อมภาพวาดเส้นทางข้อมูล 3 ช่อง และคำตอบ 3 ข้อ (กิจกรรม 4)</span></li>
<li><span><b>ด่าน 3</b> จอกับ Scene ใช้สายเดียวกัน (industry/) และจอต่อกับ Scene ได้ โค้ชเทียบกับภาพ ① ② ③ ในหน้างานรวม (งานรวม)</span></li>
</ul>

<div class="coach"><b>ติดเกิน 5 นาที</b> ① อ่านกล่อง "ถ้าไม่เห็นแบบนี้" ท้ายหน้า ② ถามเพื่อนข้าง ๆ ③ ยกมือเรียกโค้ช<br><b>ผ่าน</b> ดูจากสิ่งที่โค้ชเห็นบนจอ ข้อไหนยังไม่ผ่าน โค้ชเขียน "ไปต่อ 1 ข้อ" ให้หนึ่งบรรทัด</div>

<div class="tip"><b>แฟ้มหลักฐานของคาบนี้ 3 ชิ้น:</b> ภาพจอคู่กับ Scene แบบหน้างานรวม (ปิดชื่อบอร์ดและ IP ด้วยกล่องทึบ) ภาพวาด 3 โหมด และคำอธิบาย 2 บรรทัดว่าห้องเราใช้โหมดไหนเพราะอะไร</div>

<!-- nopic-ok: หน้านี้เป็นรายการด่านให้โค้ชติ๊ก หลักฐานของแต่ละด่านเป็นภาพที่ผู้เรียนถ่ายเองตามหน้ากิจกรรม -->

---

## คำศัพท์ 5 คำของวันนี้

<div class="vocab">
<div class="tile"><img src="img/course/s09-mission-air-low-pass.webp" alt="การ์ดภารกิจที่ขึ้นผ่าน"><b class="t">ภารกิจ</b>โจทย์ที่ Scene ตรวจให้ เช่น เกิดเหตุแล้วบอร์ดต้องเตือนภายใน 15 วินาที</div>
<div class="tile"><img src="img/steps/s09/s09-modes-1-emulator.webp" alt="ตัวช่วยตั้งค่าของ Scene"><b class="t">BROKER</b>บรรทัดบนสุดของโปรแกรม บอกว่าบอร์ดต้องส่งข้อความไปเครื่องไหน</div>
<div class="tile"><svg viewBox="0 0 200 110" role="img" aria-label="เครื่องเดียวส่งข้อความวนกลับหาตัวเอง"><rect x="60" y="20" width="80" height="52" rx="6" fill="#37474f"/><rect x="67" y="26" width="66" height="38" rx="3" fill="#5e35b1"/><path d="M50 82 h100 l-8 8 h-84z" fill="#546e7a"/><path d="M150 46 C190 46 190 100 120 100" fill="none" stroke="#e65100" stroke-width="4"/><path d="M128 93 L118 100 L128 107" fill="none" stroke="#e65100" stroke-width="4"/><text x="100" y="50" font-size="13" fill="#fff" text-anchor="middle">ตัวเอง</text></svg><b class="t">127.0.0.1</b>ที่อยู่ของเครื่องตัวเอง บนโน้ตบุ๊กคือโน้ตบุ๊ก บนบอร์ดคือตัวบอร์ด</div>
<div class="tile"><img src="img/course/s08-pair-join.webp" alt="การ์ดบอร์ดขอเข้าร่วมและปุ่มรับบอร์ดนี้"><b class="t">จับคู่</b>ให้ Scene รู้จักบอร์ดด้วยรหัสใช้ครั้งเดียว แล้วรับเฉพาะบอร์ดนั้น</div>
<div class="tile"><img src="img/guide/hmi-industry-3level-reterminal.webp" alt="จอภาพรวมโรงงานบน reTerminal"><b class="t">ลำดับจอ</b>จอแบ่งเป็นภาพรวม พื้นที่ และหน้าเครื่อง แตะลงลึกทีละระดับ</div>
</div>

<div class="credit">ภาพจาก BENTO Scene ภาพลำดับจอเป็นภาพจากการจำลอง · การ์ดรับบอร์ดถ่ายจาก BENTO Scene 0.9.4 กับบอร์ดจำลอง</div>

---

<!-- _class: sec -->

<div class="when">0:10 – 0:35 ปูพื้นและลองเล่นบนถังน้ำเล็ก</div>

# ปูพื้นก่อนลงมือ: ต่อจาก Scene ในคาบ 1 แล้วดูให้ลึกขึ้น

<div class="anim-in">
<table class="prep" style="width:100%;table-layout:fixed;border-collapse:collapse;font-size:.66em;line-height:1.3;color:#fff">
<thead><tr><th style="width:22%">ภาพ</th><th style="width:24%">โค้ชทำ (1 นาที)</th><th style="width:27%">ผู้เรียนลอง (3 นาที)</th><th style="width:27%">ได้อะไร</th></tr></thead>
<tbody>
<tr><td><img src="img/guide/m_tiny_05_watch_the_mqtt_log_th_dark.webp" alt="หน้าต่าง BENTO Scene ระบบถังน้ำเล็ก" style="height:100px;filter:none;display:block;margin:0 0 4px;border-radius:4px"><b>1 ทวนจากคาบก่อน</b></td><td>ชี้ตาราง 6 เรื่องที่วันนี้ใช้ต่อ</td><td>เปิด Scene ระบบ <b>ถังน้ำเล็ก</b> ที่ใช้ในคาบ 1 กดแป้น L แล้วเปิดสวิตช์ <b>แผงช่าง</b></td><td>ฐานเดิมพร้อม ไม่ต้องจำใหม่</td></tr>
<tr><td><img src="img/steps/s09/s09-crop-window-8parts.webp" alt="หน้าต่าง Scene ติดตัวอักษร A ถึง H ตามส่วนต่าง ๆ" style="height:100px;filter:none;display:block;margin:0 0 4px;border-radius:4px"><b>2 ปุ่มและแผง</b></td><td>ชี้ภาพหน้าต่าง 8 ส่วน</td><td>หาส่วน C F และ G บนหน้าต่างของตัวเอง</td><td>รู้ว่าแต่ละปุ่มอยู่ส่วนไหน</td></tr>
<tr><td><img src="img/steps/s09/s09-crop-tank-card.webp" alt="การ์ดถังน้ำ T-1 บน Scene" style="height:100px;filter:none;display:block;margin:0 0 4px;border-radius:4px"><b>3 การ์ดค่า</b></td><td>ชี้การ์ดถังน้ำ 3 บรรทัด ถามห้องว่าเลขนี้บอร์ดเห็นจริงหรือ Scene จำลอง</td><td>กดเหตุ <b>ปั๊มค้าง ไม่ยอมเดิน</b> ดูการ์ดปั๊ม แล้วกด <b>รีเซ็ตระบบ</b></td><td>ส่งคำสั่งแล้วยังไม่แปลว่าเครื่องทำตาม</td></tr>
</tbody></table>
</div>

---

<!-- _class: sec -->

# ปูพื้นก่อนลงมือ: ต่อจาก Scene ในคาบ 1 แล้วดูให้ลึกขึ้น (ต่อ)

<div class="anim-in">
<table class="prep" style="width:100%;table-layout:fixed;border-collapse:collapse;font-size:.66em;line-height:1.3;color:#fff">
<thead><tr><th style="width:30%">ภาพ</th><th style="width:22%">โค้ชทำ (1 นาที)</th><th style="width:26%">ผู้เรียนลอง (3 นาที)</th><th style="width:22%">ได้อะไร</th></tr></thead>
<tbody>
<tr><td><img src="img/steps/s09/s09-crop-mqtt-filter.webp" alt="แผงข้อความ MQTT ปุ่มกรอง ทั้งหมด บอร์ด ระบบงาน" style="width:100%;filter:none;display:block;margin:0 0 4px;border-radius:4px"><b>4 แผงข้อความ MQTT</b></td><td>ชี้ปุ่มกรอง <b>ทั้งหมด</b> <b>บอร์ด</b> <b>ระบบงาน</b> (บางรุ่นเขียน <b>Scene</b>) และช่อง <b>ที่มา</b></td><td>คลิกแถว <code>tiny/tank</code> อ่านข้อความเต็ม ดูป้าย <b>จำลอง</b></td><td>แยกได้ว่าแถวไหนบอร์ดส่ง แถวไหน Scene สร้าง</td></tr>
<tr><td><img src="img/steps/s09/s09-crop-mission-rows.webp" alt="แท็บภารกิจ ข้อที่กำลังนับและข้อที่ไม่ผ่านพร้อมค่าตอนตัดสิน" style="width:100%;filter:none;display:block;margin:0 0 4px;border-radius:4px"><b>5 ภารกิจ</b></td><td>อ่านเงื่อนไขภารกิจเป็นภาษาคน</td><td>กด <b>×10</b> แล้ว <b>เริ่ม</b> ทั้งที่ยังไม่มีบอร์ด ทายก่อนว่าจะได้ผลอะไร</td><td>รู้ว่าภารกิจตัดสินจากอะไร</td></tr>
</tbody></table>
<p style="font-size:.78em;margin-top:.5em">5 ภาพรวมราว 20 นาที อีก 5 นาทีเผื่อเปิด Scene และถามตอบ วิดีโอเรื่อง digital twin และ Hardware in the Loop ดูเป็นการบ้าน</p>
</div>

---

## ทวนจากคาบก่อน: 6 เรื่องที่วันนี้ใช้ต่อ

<div style="font-size:.66em">

| | เรื่อง | จำไว้ 1 บรรทัด | วันนี้ใช้ที่ |
|---|---|---|---|
| <img src="img/guide/farm_main_tech.webp" alt="หน้าต่าง BENTO Scene ฟาร์มผัก" style="height:100px;filter:none"> | **4 ชิ้นของเรา** (คาบ 2) | Scene คือหน้างานจำลองที่มี broker กับ PLC จำลองในตัว reTerminal คือจอหน้างาน Eva Kit คืออุปกรณ์หน้างาน Mobile App มาคาบ 12 Scene ไม่สั่งเครื่องเอง บอร์ดเป็นคนสั่ง | ทุกกิจกรรม |
| <img src="img/guide/w6_locked.webp" alt="Scene ที่แชร์แบบเฉพาะที่จับคู่" style="height:100px;filter:none"> | **ใครต่อ Scene ได้บ้าง** (คาบ 1) | ที่เพิ่งติดตั้งคือ <b>เครื่องนี้เท่านั้น</b> (<code>127.0.0.1</code>) แชร์แล้วเป็น <b>แชร์แล้ว · เฉพาะที่จับคู่</b> บทเรียนที่ 0 คือระบบที่เปิดให้ทุกคนในวงสั่งงานได้โดยไม่ถามตัวตน ใช้ Scene บนเครือข่ายห้องแล็บเท่านั้น | กิจกรรม 4 |
| <img src="img/guide/fnd_cmd_ack_tank_th.svg" alt="สามขั้นของคำสั่งที่ตรวจผลได้" style="height:100px;filter:none;background:#fff"> | **ส่งคำสั่งแล้ว ยังไม่แปลว่าเครื่องทำตาม** (คาบ 1) | เหตุ <b>ปั๊มค้าง ไม่ยอมเดิน</b>: บอร์ดสั่ง <code>{"on":1}</code> แต่ <code>tiny/tank</code> ยังส่ง <code>"pump":0</code> | กิจกรรม 2 |

</div>

<div class="credit">ภาพจาก BENTO Scene และแผนภาพของคอร์ส</div>

---

## ทวนจากคาบก่อน: 6 เรื่องที่วันนี้ใช้ต่อ (ต่อ)

<div style="font-size:.64em">

| | เรื่อง | จำไว้ 1 บรรทัด | วันนี้ใช้ที่ |
|---|---|---|---|
| <img src="img/course/s08-connect.webp" alt="แผงต่อบอร์ดและกล่อง 5 บรรทัด" style="height:100px;filter:none"> | **5 บรรทัด** (คาบ 1 และ 2) | แผง <b>ต่อบอร์ด</b> กด <b>▸ วิธีต่อบอร์ดใหม่</b> กดไอคอน <b>คัดลอก</b> มุมขวาบนของกล่อง ใน IDE ลากเลือกบรรทัด 1–6 แล้ววางทับ บอร์ดจริงใช้ <code>127.0.0.1</code> ไม่ได้ ระบบที่ยังปิด Modbus ได้ <code>PLC_PORT = 0</code> | งานรวม |
| <img src="img/course/s08-pair-share.webp" alt="ฟอร์มจับคู่บอร์ด" style="height:100px;filter:none"> | **จับคู่บอร์ด** (คาบ 5 และ 6) | รหัสใช้ครั้งเดียว บทบาท <b>ผู้ควบคุม (สั่งงานได้)</b> ส่งได้ ผู้อ่านอย่างเดียวส่งแล้วถูกตัด โปรแกรมจับคู่มี 2 บรรทัด <code>import mqtt</code> กับ <code>mqtt.pair</code> | การ์ดจับคู่ |
| <img src="img/guide/fnd_ports_th.svg" alt="พอร์ตของ Scene" style="height:100px;filter:none;background:#fff"> | **พอร์ต** | บอร์ดต่อ MQTT ส่วน Emulator ต่อ WebSocket Modbus ของ Scene คือ 5020–5029 <b>ไม่ใช้ 502</b> จับคู่ใช้พอร์ตในช่วง <b>8090–8099</b> ใช้เลขที่แผงต่อบอร์ดแสดงเสมอ | กิจกรรม 4 |

</div>

<div class="credit">ภาพจาก BENTO Scene และแผนภาพของคอร์ส</div>

---

## ปุ่มและแผงของ Scene: หน้าต่าง 8 ส่วน

<div class="fig">
<svg viewBox="0 0 1100 420" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:430px" role="img" aria-label="หน้าต่าง BENTO Scene แบ่งเป็นแปดส่วน ไล่สว่างทีละส่วน">
<rect x="0" y="0" width="1100" height="420" rx="14" fill="#11161d"/>
<rect x="20" y="8" width="1060" height="36" rx="8" fill="#1c232c" stroke="#3a4655" stroke-width="2"/>
<rect x="20" y="50" width="1060" height="24" rx="8" fill="#1c232c" stroke="#3a4655" stroke-width="2"/>
<rect x="20" y="80" width="200" height="196" rx="8" fill="#1c232c" stroke="#3a4655" stroke-width="2"/>
<rect x="228" y="80" width="644" height="196" rx="8" fill="#1c232c" stroke="#3a4655" stroke-width="2"/>
<rect x="880" y="80" width="200" height="96" rx="8" fill="#1c232c" stroke="#3a4655" stroke-width="2" stroke-dasharray="8 6"/>
<rect x="20" y="284" width="524" height="98" rx="8" fill="#1c232c" stroke="#3a4655" stroke-width="2" stroke-dasharray="8 6"/>
<rect x="552" y="284" width="528" height="98" rx="8" fill="#1c232c" stroke="#3a4655" stroke-width="2" stroke-dasharray="8 6"/>
<rect x="20" y="388" width="1060" height="22" rx="8" fill="#1c232c" stroke="#3a4655" stroke-width="2"/>
<path d="M420 250 L560 180 L740 250 L600 270 Z" fill="#24402a"/><rect x="600" y="150" width="46" height="70" rx="6" fill="#8fa3b8"/><rect x="520" y="200" width="60" height="18" rx="4" fill="#3d6fb4"/>
<rect x="250" y="96" width="150" height="58" rx="6" fill="#0d1117" stroke="#55606e"/><text x="260" y="118" font-size="15" fill="#9fb0c2">ถังน้ำ T-1</text><text x="260" y="144" font-size="22" font-weight="700" fill="#e6edf3">55 %</text>
<rect x="690" y="100" width="150" height="58" rx="6" fill="#0d1117" stroke="#55606e"/><text x="700" y="122" font-size="15" fill="#9fb0c2">ปั๊มน้ำ P-1</text><text x="700" y="148" font-size="22" font-weight="700" fill="#e6edf3">40 L/min</text>
<rect x="700" y="176" width="150" height="58" rx="6" fill="#0d1117" stroke="#55606e"/><text x="710" y="198" font-size="15" fill="#9fb0c2">VT-1</text><text x="710" y="224" font-size="22" font-weight="700" fill="#e6edf3">2.0 mm/s</text>
<rect x="36" y="300" width="480" height="8" rx="3" fill="#2a3440"/>
<rect x="36" y="315" width="480" height="8" rx="3" fill="#2a3440"/>
<rect x="36" y="330" width="480" height="8" rx="3" fill="#2a3440"/>
<rect x="568" y="318" width="156" height="24" rx="6" fill="#2a3440"/>
<rect x="738" y="318" width="156" height="24" rx="6" fill="#2a3440"/>
<rect x="908" y="318" width="156" height="24" rx="6" fill="#2a3440"/>
<rect x="736" y="318" width="156" height="24" rx="6" fill="#5c1f1f" stroke="#e57373"/>
<text x="890" y="214" font-size="16" fill="#ffb74d">เส้นประ = ซ่อนอยู่</text><text x="890" y="238" font-size="16" fill="#ffb74d">หลังสวิตช์ แผงช่าง</text>
<g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="1;1;1;0;0" keyTimes="0;0.004;0.121;0.125;1"/><rect x="17" y="5" width="1066" height="42" rx="10" fill="#ffd54f" fill-opacity=".16" stroke="#ffd54f" stroke-width="4"/></g>
<g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.125;0.129;0.246;0.250;1"/><rect x="17" y="47" width="1066" height="30" rx="10" fill="#ffd54f" fill-opacity=".16" stroke="#ffd54f" stroke-width="4"/></g>
<g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.250;0.254;0.371;0.375;1"/><rect x="17" y="77" width="206" height="202" rx="10" fill="#ffd54f" fill-opacity=".16" stroke="#ffd54f" stroke-width="4"/></g>
<g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.375;0.379;0.496;0.500;1"/><rect x="225" y="77" width="650" height="202" rx="10" fill="#ffd54f" fill-opacity=".16" stroke="#ffd54f" stroke-width="4"/></g>
<g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.500;0.504;0.621;0.625;1"/><rect x="877" y="77" width="206" height="102" rx="10" fill="#ffd54f" fill-opacity=".16" stroke="#ffd54f" stroke-width="4"/></g>
<g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.625;0.629;0.746;0.750;1"/><rect x="17" y="281" width="530" height="104" rx="10" fill="#ffd54f" fill-opacity=".16" stroke="#ffd54f" stroke-width="4"/></g>
<g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.750;0.754;0.871;0.875;1"/><rect x="549" y="281" width="534" height="104" rx="10" fill="#ffd54f" fill-opacity=".16" stroke="#ffd54f" stroke-width="4"/></g>
<g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.875;0.879;0.996;1"/><rect x="17" y="385" width="1066" height="28" rx="10" fill="#ffd54f" fill-opacity=".16" stroke="#ffd54f" stroke-width="4"/></g>
<g><circle cx="1056" cy="26.0" r="12" fill="#ffd54f"/><text x="1056" y="31.0" font-size="15" font-weight="700" fill="#0b1426" text-anchor="middle">A</text><text x="1036" y="32.0" font-size="16" fill="#e6edf3" text-anchor="end">แถบบน: เปลี่ยนระบบ เวลา ความเร็ว แผงช่าง</text></g>
<g><circle cx="1056" cy="62.0" r="12" fill="#ffd54f"/><text x="1056" y="67.0" font-size="15" font-weight="700" fill="#0b1426" text-anchor="middle">B</text><text x="1036" y="68.0" font-size="16" fill="#e6edf3" text-anchor="end">แถบปุ่มดูภาพ: ซูม หมุน มุมเริ่มต้น ป้าย</text></g>
<g><circle cx="42" cy="254" r="14" fill="#ffd54f"/><text x="42" y="260" font-size="17" font-weight="700" fill="#0b1426" text-anchor="middle">C</text><text x="64" y="261" font-size="18" font-weight="700" fill="#e6edf3">แผงต่อบอร์ด</text></g>
<g><circle cx="250" cy="254" r="14" fill="#ffd54f"/><text x="250" y="260" font-size="17" font-weight="700" fill="#0b1426" text-anchor="middle">D</text><text x="272" y="261" font-size="18" font-weight="700" fill="#e6edf3">การ์ดค่า</text></g>
<g><circle cx="902" cy="154" r="14" fill="#ffd54f"/><text x="902" y="160" font-size="17" font-weight="700" fill="#0b1426" text-anchor="middle">E</text><text x="924" y="161" font-size="18" font-weight="700" fill="#e6edf3">รีจิสเตอร์ PLC</text></g>
<g><circle cx="42" cy="360" r="14" fill="#ffd54f"/><text x="42" y="366" font-size="17" font-weight="700" fill="#0b1426" text-anchor="middle">F</text><text x="64" y="367" font-size="18" font-weight="700" fill="#e6edf3">ข้อความ MQTT</text></g>
<g><circle cx="574" cy="360" r="14" fill="#ffd54f"/><text x="574" y="366" font-size="17" font-weight="700" fill="#0b1426" text-anchor="middle">G</text><text x="596" y="367" font-size="18" font-weight="700" fill="#e6edf3">เหตุขัดข้อง และภารกิจ</text></g>
<g><circle cx="1056" cy="399.0" r="12" fill="#ffd54f"/><text x="1056" y="404.0" font-size="15" font-weight="700" fill="#0b1426" text-anchor="middle">H</text><text x="1036" y="405.0" font-size="16" fill="#e6edf3" text-anchor="end">แถบล่างสุด: อุปกรณ์ เว็บ PLC</text></g>
</svg>
</div>

<div class="cols" style="align-items:center"><div class="c40"><div class="shot"><img src="img/steps/s09/s09-crop-window-8parts.webp" alt="หน้าต่าง Scene ระบบถังน้ำเล็ก ติดตัวอักษร A ถึง H ตรงกับแผนภาพด้านบน" style="max-height:136px"></div></div><div>

ไม่ต้องจำทั้งหมด เจอปุ่มที่ไม่รู้จักค่อยกลับมาดู ส่วน E–G ซ่อนอยู่หลังสวิตช์ **แผงช่าง** กดครั้งเดียวเห็นครบ

<div class="credit">ภาพจาก BENTO Scene ระบบถังน้ำเล็ก ตัวอักษร A–H ตรงกับแผนภาพ (ส่วน E ว่างเพราะระบบนี้ไม่มี PLC)</div>

</div></div>

---

## การ์ดค่า: อ่าน 3 บรรทัด

<div class="cols">
<div class="c55">
<div style="display:flex;flex-direction:column;gap:14px;align-items:center">
<div class="shot"><img src="img/steps/s09/s09-r-card.webp" alt="การ์ดถังน้ำ เลข 1 ชื่อกับรหัส ถังน้ำ T-1 เลข 2 ค่าตัวใหญ่กับหน่วย เลข 3 บรรทัดที่มา ส่งทุก 2 วินาทีทาง tiny/tank" style="width:440px;max-width:100%"></div>
<div style="overflow:hidden;width:356px;height:150px;border-radius:10px;border:1px solid #cfd8dc"><img src="img/guide/m_tiny_06_run_a_fault_th_dark.webp" alt="การ์ดปั๊มน้ำ P-1 สั่งเปิดแล้ว แต่ปั๊มไม่หมุน" style="display:block;max-width:none;width:2250px;margin:-251px 0 0 -598px;filter:none"></div>
</div>
<div class="credit">ภาพจาก BENTO Scene (ขยายจากหน้าต่างจริง) บน: ปกติ เลขตรงกับข้อทางขวา ล่าง: ระหว่างเหตุปั๊มค้าง</div>
</div>
<div>
<ol class="steps" style="list-style:decimal;padding-left:1.2em;font-size:.9em">
<li>บนจอ Scene อ่าน <b>ชื่อกับรหัส</b> ถังน้ำ T-1</li>
<li>บนจอ Scene อ่าน <b>ค่าตัวใหญ่กับหน่วย</b> เช่น 47 %</li>
<li>บนจอ Scene อ่าน <b>บรรทัดที่มา</b> ส่งทุก 2 วินาทีทาง <code>tiny/tank</code></li>
</ol>
<p style="font-size:.85em">แป้น <b>L</b> วน แสดง / เฉพาะค่า / ซ่อน</p>
<div class="warn">การ์ดที่ยังไม่ผูกบอร์ดแสดงค่าที่ <b>Scene จำลอง</b> ไม่ใช่ค่าที่บอร์ดได้รับ บอร์ดหลุดการ์ดก็ยังขยับ ค่าที่บอร์ดเห็นจริงต้องดูที่จอบอร์ด (คาบ 11 ผูกชิ้นให้แสดงค่าจากบอร์ด)</div>
<div class="tip">มีบอร์ดสั่งเปิดปั๊มอยู่ตอนเหตุปั๊มค้าง การ์ดปั๊มจะเขียน "สั่งเปิดแล้ว แต่ปั๊มไม่หมุน" เล่นเหตุแล้วกด <b>รีเซ็ตระบบ</b> มุมขวาบนของแผงเหตุขัดข้อง ทุกปุ่มกลับสีปกติ</div>
</div>
</div>

---

## แผงข้อความ MQTT: ที่แรกที่ต้องดู

<div class="cols">
<div class="c55">
<div class="shot"><img src="img/steps/s09/s09-r-mq.webp" alt="แผงข้อความ MQTT เลข 1 หัวคอลัมน์ที่มา เลข 2 แถวที่มา Scene พร้อมป้ายจำลอง" style="max-height:400px"></div>
<div class="credit">ภาพจาก BENTO Scene สายโรงงาน เลขในภาพตรงกับตารางทางขวา</div>
</div>
<div>

| ตรงไหน | อ่านว่า |
|---|---|
| ① ช่อง **ที่มา** | แถวนี้ใครส่ง |
| ② **Scene** + ป้าย **จำลอง** | Scene สร้างค่าเอง |
| **บอร์ด** ในช่องที่มา | มาจากบอร์ดหรือโปรแกรมที่จับคู่ |
| ปุ่ม **ทั้งหมด** **บอร์ด** **Scene** | กรองตามที่มา |
| สองขีด | หยุดรายการไว้อ่าน |
| คลิกแถว | เปิดข้อความเต็ม กด **คัดลอก** ได้ |

<p style="font-size:.78em">ชื่อคีย์ต้องตรงทุกตัว <code>level</code> กับ <code>Level</code> คือคนละคีย์ ข้อความที่ Scene ส่งให้บอร์ดยาวไม่เกิน 255 ไบต์</p>

</div>
</div>

---

## ภารกิจ คือโจทย์ภาคปฏิบัติที่ Scene ตรวจให้

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-r-m13a.webp" alt="ภารกิจถังน้ำเล็ก แท็บภารกิจ ปุ่ม x10 ปุ่มเริ่ม และรายการที่กำลังตรวจ เลข 1 เลข 2 เลข 3 เลข 4" style="max-height:455px"></div>
<div class="credit">ภาพจาก BENTO Scene ถังน้ำเล็ก ยังไม่มีบอร์ด เลขในภาพตรงกับขั้น</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0">
<li><span>Scene: กดแท็บ <b>ภารกิจ (1)</b> เห็นชื่อภารกิจและ <b>เริ่มด้วย … · 3 ข้อ</b></span></li>
<li><span>Scene: กด <b>×10</b> ที่แถบ <b>ความเร็ว</b></span></li>
<li><span><b>ทาย</b>ผลก่อน แล้วใน Scene กด <b>เริ่ม</b></span></li>
<li><span>Scene: อ่านสถานะ <b>กำลังนับ</b> <b>รอเงื่อนไข</b> <b>เฝ้าดู</b></span></li>
</ol>
<p style="font-size:.72em"><b>ภาษาคน</b> น้ำลงถึง 20 % บอร์ดต้องเปิดปั๊มใน 30 วินาที ถึง 80 % ต้องปิดใน 10 วินาที ห้ามล้น (วินาทีจริง)</p>
</div>
</div>

---

## ภารกิจ คือโจทย์ภาคปฏิบัติที่ Scene ตรวจให้ (ต่อ)

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-r-m13b.webp" alt="ผลไม่ผ่าน ปุ่มกลับไปที่รายการ ปุ่มเริ่ม ปุ่มหยุด และผลยังตัดสินไม่ได้ เลข 5 เลข 6 เลข 7 เลข 8" style="max-height:455px"></div>
<div class="credit">ภาพจาก BENTO Scene ล่างสุดคือผลหลังกด หยุด เลขในภาพตรงกับขั้น</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>Scene: อ่าน <b>ไม่ผ่าน</b> ข้อ 1 และ <b>ค่าตอนตัดสิน:</b> <code>pump.on = 0</code></span></li>
<li><span>Scene: กด <b>กลับไปที่รายการ</b></span></li>
<li><span>Scene: กด <b>เริ่ม</b> อีกรอบ</span></li>
<li><span>Scene: กด <b>หยุด</b> กลางทาง ผลขึ้น <b>ยังตัดสินไม่ได้</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> <b>ไม่ผ่าน</b> เพราะไม่มีบอร์ดสั่งเปิดปั๊ม <b>ยังตัดสินไม่ได้</b> คือหยุดกลางทาง ไม่ใช่ไม่ผ่าน</div><div class="tip">โค้ดของเราเทียบ <code>&gt;= 80</code> ไม่ใช่ <code>== 80</code> เพราะระดับอาจกระโดดจาก 79 เป็น 83</div>
</div>
</div>

---

<!-- _class: sec -->

<div class="when">0:35 – 2:25 ลงมือ กิจกรรม 1 → 4 → งานรวม</div>

# กิจกรรมของวันนี้

<div class="flow"><b>กิจกรรม 1<br>เปิดหน้างาน</b><i>→</i><b>กิจกรรม 2<br>ทำให้เสีย</b><i>→</i><b>กิจกรรม 3<br>อ่านภารกิจ</b><i>→</i><b>กิจกรรม 4<br>สามโหมดของ Scene</b><i>→</i><b>งานรวม<br>ต่อจอเข้า Scene</b></div>

<div class="lead">กิจกรรมตัดสินด้วย BENTO Emulator ต่อ Scene บนเครื่องเดียวกัน ทำหน้า "ลงบอร์ด reTerminal" ต่อจากนั้น ทำคนเดียวได้ทุกกิจกรรม</div>

<div class="budget"><span>ชื่อบอร์ด <b>ret-&lt;เลขโต๊ะ&gt;</b> และ <b>eva-&lt;เลขโต๊ะ&gt;</b></span><span>ใบงาน <b>sessions/s09-scene-user/</b></span><span>ติดขัด: ใบงานข้อ 8</span></div>

<!-- nopic-ok: หน้าคั่นช่วงลงมือ มีแค่ลำดับกิจกรรม ไม่มีหน้าจอ -->

---

## สายของฉัน: ชื่อบนจอ

<div style="font-size:.7em;line-height:1.25">

| สาย | ระบบใน Scene (พิมพ์ในช่อง ค้นหาระบบ) | ภารกิจ (แท็บ ภารกิจ) | ปุ่มเหตุ (แท็บ เหตุขัดข้อง) |
| --- | --- | --- | --- |
| โรงงาน | สายการผลิตบรรจุขวด PET | ลมอัดตก | ลมอัดตก |
| ดูแลคน | บ้านพักผู้สูงอายุ 20 เตียง | ตู้ยาเปิดค้าง ต้องเตือน | ตู้ยาเปิดค้างหลังรอบแจกยา |
| อาคาร | สำนักงาน ชั้น 7 | เฝ้าห้องเซิร์ฟเวอร์ | แอร์ห้องเซิร์ฟเวอร์เสียกลางคืน |
| อาคาร | สำนักงาน ชั้น 7 | จับมิเตอร์ ID ซ้ำบนสาย RS-485 | มิเตอร์ใหม่ตั้งเลข ID ซ้ำ |
| พลังงาน | บ้านโซลาร์และแบตเตอรี่ | แจ้งเตือนอินเวอร์เตอร์ตัดเพราะแรงดันสูง | แรงดันกริดสูงจนอินเวอร์เตอร์ตัด |
| พลังงาน | บ้านโซลาร์และแบตเตอรี่ | ไม่ทำตามคำสั่ง retained ที่ค้างอยู่ | ฝังคำสั่ง retained ไม่ให้แบตจ่ายไฟ |
| เมือง | ศูนย์ปฏิบัติการเมืองอัจฉริยะ เทศบาลนคร | รถพยาบาลมา ต้องเปิดเส้นทางพิเศษถึงโรงพยาบาล | 1669 สั่งรถพยาบาลนำผู้ป่วยวิกฤตไปโรงพยาบาลทางถนนสายโรงพยาบาล |
| คลัง | ศูนย์กระจายสินค้าห้องเย็น | คนติดในห้องแช่แข็ง | คนติดในห้องแช่แข็ง 2 |
| ความปลอดภัย | ระบบความปลอดภัยโรงงานในนิคม EEC | วาล์วสปริงเกอร์ปิด ต้องแจ้งก่อนเข้ากะ | วาล์วสปริงเกอร์ถูกปิด |
| ร้านค้า | ร้านกาแฟสาขา | ประตูตู้แช่เปิดค้าง | ลืมปิดประตูตู้แช่นมใต้บาร์ |

</div>

<div class="shot"><img src="img/steps/s09/s09-r-tabs.webp" alt="แท็บเหตุขัดข้องและแท็บภารกิจใน BENTO Scene" style="height:100px"></div>
<!-- dense-ok: ตารางค้นชื่อ ผู้เรียนอ่านแถวของสายตัวเองแถวเดียว -->

---

## สายของฉัน: ระบบใน Scene ตัวอย่าง และภารกิจที่ Scene ตรวจ

<div style="font-size:.57em;line-height:1.2">

| สาย (คำนำหน้า) | ตัวอย่าง | ภารกิจ: Scene ตรวจว่าบอร์ดแจ้ง (นาที = นาทีในระบบ) | บรรทัดในโค้ด |
| --- | --- | --- | --- |
| โรงงาน `industry/` | [`hmi-industry-scene-basic`](https://ide.bentoedge.com/?example=hmi-industry-scene-basic) | `air_low`: `air_low` ใน 15 วินาที | `on_air_low()` 732–734 |
| ดูแลคน `elder/` | [`hmi-elder-care-scene-basic`](https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic) | `med_cabinet`: `med_cabinet_open` ใน 2 นาที | `on_med_cabinet()` 874–876 |
| อาคาร `building/` | [`hmi-building-scene-basic`](https://ide.bentoedge.com/?example=hmi-building-scene-basic) | `server_room_hot`: `srv_temp_high` ใน 2 นาที | 815–816 |
| อาคาร `building/` | `hmi-building-scene-basic` | `meter_comm`: `meter_comm` ใน 2 นาที | `on_meter_comm()` 1032 |
| พลังงาน `energy/` | [`hmi-energy-scene-basic`](https://ide.bentoedge.com/?example=hmi-energy-scene-basic) | `overvoltage`: `grid_overvoltage` ใน 10 นาที | `on_overvoltage()` 912–914 |
| พลังงาน `energy/` | `hmi-energy-scene-basic` | `sec_retained`: `retained_command` ใน 2 นาที | `on_sec_retained()` 956 |
| เมือง `city/` | [`hmi-city-ops-scene-basic`](https://ide.bentoedge.com/?example=hmi-city-ops-scene-basic) | `ambulance_route`: `tr.route == 2` ใน 2 นาที | `ROUTE_TH` 110 |
| คลัง `logistics/` | [`hmi-logistics-scene-basic`](https://ide.bentoedge.com/?example=hmi-logistics-scene-basic) | `man_trap`: `man_trap_FZ2` ใน 5 วินาที | `on_man_trap()` 795–797 |
| ความปลอดภัย `security/` | [`hmi-security-scene-basic`](https://ide.bentoedge.com/?example=hmi-security-scene-basic) | `supervisory`: `sprinkler_valve_closed` ใน 2 นาที | `on_supervisory()` 754–756 |
| ร้านค้า `pos/` | [`hmi-pos-scene-basic`](https://ide.bentoedge.com/?example=hmi-pos-scene-basic) | `fridge_door`: `fridge_door_open` ใน 4 นาที | `alarms()` 619–622 |
| สายอื่น (farm, healthcare, medical-devices, machine-control, environment, datacenter, fuel-station) | `hmi-<ชุด>-scene-basic` ของระบบนั้น | ดูในแท็บภารกิจของ Scene | ค้นชื่อ alarm ในโค้ด โค้ชเฉลยผลบนจอ |

</div>

<div class="cols" style="align-items:center"><div class="c40"><div class="shot"><img src="img/steps/s09/s09-crop-air-med-marks.webp" alt="การ์ดภารกิจ air_low ที่ A และ med_cabinet_open ที่ B ขึ้นผ่านทั้งคู่" style="max-height:170px"></div></div>
<div class="dots">

A `on_air_low()` → บรรทัด 732–734 ลมอัดต่ำ แจ้ง `air_low` ใน 15 วินาที ขึ้นผ่าน (ภาพ A)
B `a.append("med_cabinet_open")` → บรรทัด 876 แจ้ง `med_cabinet_open` ขึ้นผ่าน (ภาพ B)

</div></div>

---

## สายของฉัน: ระบบใน Scene ตัวอย่าง และภารกิจที่ Scene ตรวจ (ต่อ)

<p style="margin:.2em 0"><img src="img/course/s09-mission-air-low-pass.webp" alt="การ์ดภารกิจ Compressed air low ขึ้น Pass every check held in 2.2 s และข้อ Within 15 s the board reports the alarm air_low" style="width:48.5%;filter:none"> <img src="img/course/s09-mission-med-cabinet-pass.webp" alt="การ์ดภารกิจ The medication cabinet is left open ขึ้น Pass every check held in 3.6 s" style="width:48.5%;filter:none"></p>
<div class="credit">ภาพจาก BENTO Scene 0.7.3 (Emulator, ×10) ผลในตาราง: ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 ตัวอย่างไม่แก้ รอบเดียวต่อแถว เลขบรรทัดคือบรรทัดในไฟล์ตัวอย่างนั้น ผลบนบอร์ดจริง โค้ชเฉลยบนจอ<br>ไม่ใช้ทำกิจกรรม: <code>hmi-industry-scene-mid</code> (Dev Kit เท่านั้น) <code>hmi-weather-scene-basic</code> <code>hmi-pet-scene-basic</code> ตัวอย่าง Eva Kit ของแต่ละสายอยู่ในใบงานข้อ 4.0</div>

<div class="tip"><b>มูลค่าของจอ</b> คนที่ดูจอและ Scene คู่กันคือหัวหน้ากะหรือวิศวกรควบคุมของโรงงานบรรจุขวด หรือเจ้าของฟาร์มและ SME จอที่ใช้สายเดียวกับ Scene ช่วยซ้อมเหตุขัดข้องก่อนหน้างานจริง ลดเวลาไล่หาจุดเสีย และลดการสั่งงานผิดเครื่อง</div>

---

## ติดตั้ง BENTO Scene บน macOS (ทำครั้งเดียว)

<div class="tip" style="font-size:.7em">ติดตั้งแล้ว ข้ามหน้านี้ · ก่อนข้อ 1: ให้ไฟล์ <code>.dmg</code> และ <code>SHA256SUMS</code> อยู่ในโฟลเดอร์ <b>Downloads</b><br>กด Cmd+Space พิมพ์ <code>Terminal</code> กด Enter แล้วพิมพ์ <code>cd ~/Downloads</code> กด Enter · Windows: ดูใบงาน กิจกรรม 1</div>
<div class="shot"><img src="img/steps/s09/s09-r-i1.webp" alt="หน้าต่าง Terminal บน macOS คำสั่ง shasum เลข 1 คำสั่ง grep เลข 2 ลายนิ้วมือสองบรรทัดตรงกันในกรอบ เลข 3" style="width:1040px"></div>
<div class="play" style="grid-template-columns:1fr 1.15fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-r-i2.webp" alt="หน้าต่าง BENTO Scene จากไฟล์ dmg บน macOS ลูกศรจาก BENTO Scene ไป Applications เลข 4" style="max-height:190px"></div>
<div class="credit">ภาพจาก macOS (ไฟล์ติดตั้งรุ่น 0.7.4) เลขในภาพตรงกับขั้น กล่องทึบปิดชื่อเครื่อง</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0">
<li><span>เทอร์มินัล: พิมพ์ <code>shasum -a 256 BENTO-Scene_*_macos-aarch64.dmg</code> แล้ว Enter</span></li>
<li><span>เทอร์มินัล: พิมพ์ <code>grep dmg SHA256SUMS</code> แล้ว Enter</span></li>
<li><span>เทอร์มินัล: เทียบ 2 บรรทัด ต้องตรงกันทุกหลัก ไม่ตรง อย่าเปิดไฟล์</span></li>
<li><span>Finder: ดับเบิลคลิกไฟล์ <code>.dmg</code> ใน Downloads ในหน้าต่างที่เปิดขึ้น ลาก <b>BENTO Scene</b> ไปวางบน <b>Applications</b></span></li>
</ol>
</div>
</div>
<div class="see" style="font-size:.66em"><b>ควรเห็น</b> <b>BENTO Scene</b> อยู่ในโฟลเดอร์ <b>Applications</b></div>
<div class="ifnot" style="font-size:.66em"><b>macOS ไม่ยอมเปิด:</b><br>① เปิด <b>System Settings</b><br>② กด <b>Privacy &amp; Security</b><br>③ กด <b>Open Anyway</b></div>

---

## กิจกรรม 1 เปิดหน้างานของสายฉัน

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-r-a1a.webp" alt="หน้าต่าง BENTO Scene ปุ่มเปลี่ยนระบบ และช่องค้นหาระบบ เลข 1 เลข 2 เลข 3" style="max-height:455px"></div>
<div class="credit">ภาพจาก BENTO Scene เลขในภาพตรงกับขั้น</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0">
<li><span>เปิดแอป <b>BENTO Scene</b> จาก Applications (Windows: เมนู Start) (ยังไม่ติดตั้ง: ทำหน้า "ติดตั้ง BENTO Scene" ก่อน)</span></li>
<li><span>Scene: กด <b>เปลี่ยนระบบ</b> รายการระบบขึ้น</span></li>
<li><span>Scene: พิมพ์ชื่อระบบของสายในช่อง <b>ค้นหาระบบ</b> (ชื่ออยู่ในหน้า "สายของฉัน: ชื่อบนจอ")</span></li>
</ol>
<div class="think" style="font-size:.74em"><b>ทาย</b> เปลี่ยนระบบแล้ว คำนำหน้าหัวข้อจะเหมือนบรรทัดไหนในตัวอย่างของสาย</div>
</div>
</div>

---

## กิจกรรม 1 เปิดหน้างานของสายฉัน (ต่อ)

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-r-a1b.webp" alt="แถวระบบ PET Bottling Line คำนำหน้าหัวข้อ industry/ และการ์ดเครื่องอัดลม เลข 4 เลข 5 เลข 6" style="max-height:455px"></div>
<div class="credit">ภาพจาก BENTO Scene สายโรงงาน เลขในภาพตรงกับขั้น</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 3">
<li><span>Scene: คลิกแถวระบบของสาย (โรงงาน: <b>สายการผลิตบรรจุขวด PET</b>)</span></li>
<li><span>Scene: ที่แผง <b>ต่อบอร์ด</b> อ่าน <b>คำนำหน้าหัวข้อ</b> เช่น <code>industry/</code></span></li>
<li><span>Scene: ชี้เมาส์ที่อุปกรณ์ 3 ชิ้น อ่านการ์ดค่า 3 บรรทัด</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> คำนำหน้าเดียวกับบรรทัด <code>PREFIX</code> (บรรทัดที่ 6) ของตัวอย่างสายตัวเอง เช่น <code>"industry/"</code> ใน <code>hmi-industry-scene-basic</code> <b>ผ่านเมื่อ</b> บอกโค้ชได้ว่าคำนำหน้าคืออะไร และการ์ดทั้ง 3 ใบเขียนอะไร (ชื่อ ค่า เกณฑ์)</div>
</div>
</div>
<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ① การ์ดหายหมด กดแป้น L ② ค่าไม่ขยับ แปลว่ากดหยุดไว้ กดปุ่มซ้ายสุดของกลุ่มความเร็ว (ขึ้นว่า <b>เล่น</b>) ③ macOS ไม่ยอมเปิด: ดูหน้า "ติดตั้ง BENTO Scene"</div>

---

## กิจกรรม 2 ทำให้หน้างานเสีย: เล่นเหตุแล้วรีเซ็ต

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-r-a2a.webp" alt="ปุ่มแผงช่าง ตัวกรอง Scene ของแผงข้อความ MQTT และรายการ topic เลข 1 เลข 2 เลข 3" style="max-height:455px"></div>
<div class="credit">ภาพจาก BENTO Scene เลขในภาพตรงกับขั้น</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0">
<li><span>Scene: ถ้าแผงล่างยังไม่ขึ้น กด <b>แผงช่าง</b></span></li>
<li><span>Scene: ที่แผง <b>ข้อความ MQTT</b> กดตัวกรอง <b>Scene</b></span></li>
<li><span>Scene: จด topic 1 ตัว และคีย์ 2 คีย์พร้อมค่า</span></li>
</ol>
<div class="think" style="font-size:.74em"><b>ทาย</b> เหตุที่เลือกจะทำให้คีย์ไหนเปลี่ยน ขึ้นหรือลง</div>
</div>
</div>

---

## กิจกรรม 2 ทำให้หน้างานเสีย: เล่นเหตุแล้วรีเซ็ต (ต่อ)

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-r-a2b.webp" alt="แผงเหตุขัดข้องและการ์ดค่าของเครื่องอัดลม เลข 4 เลข 5 เลข 6 เลข 7 เลข 8" style="max-height:455px"></div>
<div class="credit">ภาพจาก BENTO Scene สายโรงงาน เลขในภาพตรงกับขั้น</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 3">
<li><span>Scene: กดแท็บ <b>เหตุขัดข้อง</b></span></li>
<li><span>Scene: กดเหตุ <b>ลมอัดตก</b> (สายอื่นดูหน้า "สายของฉัน: ชื่อบนจอ" ปุ่มอยู่ไกลให้เลื่อนรายการ)</span></li>
<li><span>Scene: ดูการ์ดขอบส้ม และค่าใน topic เดิม</span></li>
<li><span>Scene: กด <b>รีเซ็ตระบบ</b> ทุกอย่างกลับสีปกติ</span></li>
<li><span>Scene: <b>แก้ 1 จุด</b> กดเหตุอีกปุ่ม เช่น <b>ถังบรรจุพร่อง</b> แล้วทำข้อ 6–7 ซ้ำ</span></li>
</ol>
<div class="see"><b>ผ่านเมื่อ</b> สมุดมี <code>เหตุ __ → topic __ คีย์ __ เปลี่ยนจาก __ เป็น __</code> และระบบกลับปกติหลังรีเซ็ต</div>
</div>
</div>
<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ไม่เห็นแผงล่าง แปลว่าสวิตช์แผงช่างยังปิด รายการไม่เลื่อน แปลว่าปุ่มสองขีดค้างอยู่ ตัวเลขเปลี่ยนไม่ชัด เลือกเหตุที่มีคำว่า ต่ำ สูง หรือ ค้าง</div>

---

## กิจกรรม 3 อ่านโจทย์ของกรรมการ: ภารกิจ

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-r-a3a.webp" alt="แท็บภารกิจ (13) ปุ่มใช้ x1 ปุ่มเริ่ม และรายการที่กำลังตรวจ เลข 1 เลข 2 เลข 3 เลข 4" style="max-height:455px"></div>
<div class="credit">ภาพจาก BENTO Scene PET Bottling Line เลขในภาพตรงกับขั้น</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0">
<li><span>Scene: กดแท็บ <b>ภารกิจ (N)</b></span></li>
<li><span>Scene: ถ้าขึ้นปุ่ม <b>ใช้ ×1</b> (หรือ ×N) กดปุ่มนั้น</span></li>
<li><span>Scene: เลื่อนหาภารกิจของสาย (โรงงาน: <b>ลมอัดตก</b>) กด <b>เริ่ม</b> ท้ายแถว</span></li>
<li><span>Scene: อ่านทุกข้อ (<b>ภายใน … หลัง …</b> / <b>ต้องไม่เกิด:</b>) เขียนภาษาคน 3 บรรทัด</span></li>
</ol>
<div class="think" style="font-size:.74em"><b>ทาย</b> ภารกิจของสายเราจะผ่านไหม ถ้ายังไม่มีบอร์ดหรือ Emulator ต่อ</div>
</div>
</div>
<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> คลิกแถวแล้วไม่ขยาย ถูกแล้ว ข้อย่อยขึ้นหลังกด <b>เริ่ม</b> <b>ภายใน … วินาที</b> นับวินาทีจริง <b>ภายใน … นาทีในระบบ</b> นับเวลาของระบบ ภารกิจส่วนใหญ่ตรวจคำเตือนที่บอร์ดส่งไป <code>&lt;คำนำหน้า&gt;gateway/status</code></div>

---

## กิจกรรม 3 อ่านโจทย์ของกรรมการ: ภารกิจ (ต่อ 1)

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-r-a3b.webp" alt="BENTO IDE เปิดตัวอย่างสายโรงงาน เลข 5 เลข 6 เลข 7 เลข 8" style="max-height:455px"></div>
<div class="credit">ภาพจาก BENTO IDE ตัวอย่างสายโรงงาน</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>IDE: ที่ BENTO IDE ในเบราว์เซอร์ กด <b>Examples</b></span></li>
<li><span>IDE: พิมพ์ชื่อตัวอย่างของสาย (โรงงาน: <code>hmi-industry-scene-basic</code>)</span></li>
<li><span>IDE: คลิกการ์ดตัวอย่างนั้น</span></li>
<li><span>IDE: กด <b>Open in Python</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> โค้ดของตัวอย่างในหน้าแก้โค้ด</div>
<div class="tip">เปิด BENTO IDE จากลิงก์ในหน้าหลักคอร์ส ที่ Welcome เลือกการ์ด <b>TESAIoT Dev Kit</b> ถ้าไม่เจอการ์ดตัวอย่าง ดูว่าตัวกรองบอร์ดเป็น TESAIoT Dev Kit</div>
</div>
</div>

---

## กิจกรรม 3 อ่านโจทย์ของกรรมการ: ภารกิจ (ต่อ 2)

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-r-a3c.webp" alt="ปุ่ม Run on Emulator หน้าต่าง Scene และปุ่มเริ่มภารกิจ เลข 9 เลข 10 เลข 11" style="max-height:455px"></div>
<div class="credit">ภาพบน BENTO IDE ภาพล่าง BENTO Scene</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 8">
<li><span>IDE: กด <b>Run on Emulator</b></span></li>
<li><span>Scene: คลิกกลับมาที่หน้าต่าง <b>BENTO Scene</b></span></li>
<li><span>Scene: กด <b>เริ่ม</b> ภารกิจเดิมอีกรอบ</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> หน้าต่าง <b>BENTO Emulator</b> ขึ้นจอของตัวอย่าง</div>
<div class="see"><b>ผ่านเมื่อ</b> มีภาษาคน 3 บรรทัด และอธิบายได้ว่า <b>ไม่ผ่าน</b> กับ <b>ยังตัดสินไม่ได้</b> ต่างกันอย่างไร สายในตารางขึ้น <b>ผ่าน</b> ตอน Emulator ต่ออยู่ สายอื่นโค้ชเฉลยบนจอ</div>
</div>
</div>
<!-- emu-ok: c ภารกิจของคาบนี้ตัดสินบน Emulator -->

---

## กิจกรรม 4 (1/3) สามโหมดของ Scene: เปิดตัวช่วยตั้งค่า แล้วอ่านการ์ด Emulator บนเครื่องเดียวกัน

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-r-w1.webp" alt="BENTO Scene ปุ่มตั้งค่า การเชื่อมต่อ เครือข่าย และปุ่มเปิดตัวช่วยตั้งค่า เลข 1 เลข 2 เลข 3 เลข 4" style="max-height:455px"></div>
<div class="credit">ภาพจาก BENTO Scene เลขในภาพตรงกับขั้น</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0">
<li><span>Scene: กด <b>ตั้งค่า</b> มุมขวาบน</span></li>
<li><span>Scene: กด <b>การเชื่อมต่อ</b></span></li>
<li><span>Scene: กด <b>เครือข่าย</b></span></li>
<li><span>Scene: กด <b>เปิดตัวช่วยตั้งค่า</b> หน้าต่างถาม <b>จะใช้แบบไหน?</b></span></li>
</ol>
<div class="think" style="font-size:.74em"><b>ทาย</b> โหมดที่ Scene กับ Emulator อยู่ในเครื่องเดียวกัน บรรทัด <code>BROKER</code> ควรเป็นอะไร</div>
</div>
</div>

---

## กิจกรรม 4 (1/3) สามโหมดของ Scene: เปิดตัวช่วยตั้งค่า แล้วอ่านการ์ด Emulator บนเครื่องเดียวกัน (ต่อ)

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-r-w2.webp" alt="ตัวช่วยตั้งค่า ปุ่มเลือกของการ์ด Emulator บนเครื่องเดียวกัน ป้ายผ่าน และข้อ BROKER = 127.0.0.1 เลข 5 เลข 6 เลข 7" style="max-height:455px"></div>
<div class="credit">ภาพจาก BENTO Scene เลขในภาพตรงกับขั้น</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>Scene: ที่การ์ด <b>Emulator บนเครื่องเดียวกัน</b> กด <b>เลือก</b> จนขึ้น <b>✓ เลือกอยู่</b></span></li>
<li><span>Scene: ดูป้าย <b>✓ ผ่าน</b> ด้านขวาของข้อ 1</span></li>
<li><span>Scene: อ่าน <b>ใช้ BROKER = 127.0.0.1</b> จดลงช่องโหมด 1</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> <b>Emulator บนเครื่องเดียวกัน: ผ่านทุกข้อที่ตรวจได้</b></div>
</div>
</div>
<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ไม่เจอปุ่ม ดูว่าอยู่แท็บ <b>เครือข่าย</b> ใต้ <b>การเชื่อมต่อ</b> แล้ว (ตัวช่วยมีใน Scene 0.7.0 ขึ้นไป) ข้อ 3 ขึ้น <b>ไม่ผ่าน</b> แปลว่าพอร์ตชนกับโปรแกรมอื่น ทำตาม <b>ข้อควรรู้</b> ใต้ข้อนั้น</div>

---

## กิจกรรม 4 (2/3) โหมด 2 บอร์ดจริงใน Wi-Fi เดียวกัน: แชร์ Scene ด้วยรหัสลับ

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-r-sh1.webp" alt="ตัวช่วยตั้งค่า การ์ดบอร์ดจริงใน Wi-Fi เดียวกัน ข้อ 2 ไม่ผ่าน ปุ่มปิดตัวช่วย และปุ่มปิดหน้าตั้งค่า เลข 1 เลข 2 เลข 3 เลข 4" style="max-height:455px"></div>
<div class="credit">ภาพจาก BENTO Scene เลขในภาพตรงกับขั้น</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0">
<li><span>Scene: ที่การ์ด <b>บอร์ดจริงใน Wi-Fi เดียวกัน</b> กด <b>เลือก</b></span></li>
<li><span>Scene: อ่านข้อ 2 <b>✗ ไม่ผ่าน</b> (ยังเป็น <b>เครื่องนี้เท่านั้น</b>) จดลงช่องโหมด 2</span></li>
<li><span>Scene: กด <b>X</b> ปิดตัวช่วย</span></li>
<li><span>Scene: กด <b>X</b> ปิดหน้า <b>ตั้งค่า</b></span></li>
</ol>
<div class="tip">วิธีแก้ในการ์ดบอกให้เลือก ทุกเครื่องในเครือข่าย แต่ Scene ที่ยังไม่ตั้งรหัสลับยังแชร์ไม่ได้ จึงแชร์ทางป้ายบนแถบสถานะ (หน้าถัดไป)</div>
</div>
</div>

---

## กิจกรรม 4 (2/3) โหมด 2 บอร์ดจริงใน Wi-Fi เดียวกัน: แชร์ Scene ด้วยรหัสลับ (ต่อ 1)

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-r-sh2.webp" alt="ป้ายเครื่องนี้เท่านั้น ปุ่มตั้งรหัสลับแล้วแชร์ ช่องรหัสลับ และช่องพิมพ์ซ้ำ เลข 5 เลข 6 เลข 7 เลข 8" style="max-height:455px"></div>
<div class="credit">ภาพจาก BENTO Scene เลขในภาพตรงกับขั้น</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>Scene: กดป้าย <b>เครื่องนี้เท่านั้น</b> บนแถบสถานะ</span></li>
<li><span>Scene: กด <b>ตั้งรหัสลับแล้วแชร์ในเครือข่ายนี้</b></span></li>
<li><span>Scene: พิมพ์ <b>รหัสลับ</b> อย่างน้อย 12 ตัวอักษร (อย่าใช้รหัสจริงของตัวเอง)</span></li>
<li><span>Scene: พิมพ์รหัสเดิมในช่อง <b>พิมพ์ซ้ำ</b></span></li>
</ol>

</div>
</div>

---

## กิจกรรม 4 (2/3) โหมด 2 บอร์ดจริงใน Wi-Fi เดียวกัน: แชร์ Scene ด้วยรหัสลับ (ต่อ 2)

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-r-sh3.webp" alt="ปุ่มตั้งรหัสลับและล็อกเลย ปุ่มแชร์ตอนนี้ และหน้าต่างแชร์แล้ว เฉพาะที่จับคู่ เลข 9 เลข 10 เลข 11" style="max-height:455px"></div>
<div class="credit">ภาพจาก BENTO Scene เลขในภาพตรงกับขั้น</div>
</div>
<div>
<div class="warn" style="font-size:.8em;margin:0"><b>อ่านก่อนทำข้อ 10:</b> บอร์ดที่ต่ออยู่จะหลุดแล้วต่อใหม่ และเครื่องใน Wi-Fi/LAN เดียวกันจะเห็น Scene (เข้าได้เฉพาะที่จับคู่) Scene ไม่แสดงรหัสลับอีก เก็บไว้ในที่ปลอดภัย อย่าใช้รหัสผ่านจริงของตัวเอง</div>
<ol class="steps" style="counter-reset:st 8">
<li><span>Scene: กด <b>ตั้งรหัสลับและล็อกเลย</b></span></li>
<li><span>Scene: อ่านคำเตือน แล้วกด <b>แชร์ตอนนี้</b></span></li>
<li><span>Scene: อ่าน <b>แชร์แล้ว · เฉพาะที่จับคู่</b> พร้อมปุ่ม <b>จับคู่บอร์ด</b></span></li>
</ol>

</div>
</div>
<div class="ifnot" style="font-size:.64em"><b>ถ้าไม่เห็นแบบนี้:</b> ปุ่ม <b>ตั้งรหัสลับและล็อกเลย</b> ไม่ทำงาน ตรวจว่าสองช่องพิมพ์ตรงกันและยาวพอ อย่าใส่รหัสลับในภาพหรือคลิป</div>

<div class="tip" style="font-size:.64em"><b>จากนี้ Emulator ต้องจับคู่ BENTO IDE ก่อน</b> · BENTO IDE จำการจับคู่ครั้งล่าสุดเท่านั้น เปลี่ยนไปใช้อีกระบบ หรือกลับมาจากระบบอื่นที่จับคู่ไว้ ให้จับคู่ใหม่ (ขั้นพร้อมภาพ: <a href="esi-s02.html#45">คาบ 2</a>)</div>

---

## กิจกรรม 4 (2/3) โหมด 2 บอร์ดจริงใน Wi-Fi เดียวกัน: แชร์ Scene ด้วยรหัสลับ (ต่อ 3: เลิกแชร์ ทำตอนท้าย)

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-r-un.webp" alt="หน้าตั้งค่าเครือข่ายสำหรับเลิกแชร์ เลข 1 เลข 2 เลข 3 เลข 4 เลข 5" style="max-height:455px"></div>
<div class="credit">ภาพจาก BENTO Scene เลขในภาพตรงกับขั้น</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0">
<li><span>Scene: กด <b>ตั้งค่า</b></span></li>
<li><span>Scene: กด <b>การเชื่อมต่อ</b></span></li>
<li><span>Scene: กด <b>เครือข่าย</b></span></li>
<li><span>Scene: เลื่อนลงที่ <b>ใครเชื่อมต่อได้</b> คลิก <b>เครื่องนี้เท่านั้น</b></span></li>
<li><span>Scene: กด <b>บันทึกและเริ่มโบรกเกอร์กับ PLC ใหม่</b></span></li>
</ol>
<div class="see"><b>ทำเมื่อไร</b> ก่อนงานรวมทาง Emulator และก่อนปิดเครื่อง (รหัสลับยังอยู่ Emulator จึงต้องจับคู่ BENTO IDE ด้วย) <b>ควรเห็น</b> ป้ายกลับเป็น <b>เครื่องนี้เท่านั้น</b></div>
</div>
</div>

---

## กิจกรรม 4 (3/3) โหมด 3 ห้องร่วม: เปิดตัวช่วยอีกครั้ง

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-r-w1.webp" alt="ปุ่มตั้งค่า การเชื่อมต่อ เครือข่าย และเปิดตัวช่วยตั้งค่า เลข 1 เลข 2 เลข 3 เลข 4" style="max-height:455px"></div>
<div class="credit">ภาพจาก BENTO Scene เลขในภาพตรงกับขั้น</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0">
<li><span>Scene: กด <b>ตั้งค่า</b></span></li>
<li><span>Scene: กด <b>การเชื่อมต่อ</b></span></li>
<li><span>Scene: กด <b>เครือข่าย</b></span></li>
<li><span>Scene: กด <b>เปิดตัวช่วยตั้งค่า</b></span></li>
</ol>

</div>
</div>

---

## กิจกรรม 4 (3/3) โหมด 3 ห้องร่วม: อ่านการ์ด

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-r-m3.webp" alt="การ์ดห้องร่วมในตัวช่วยตั้งค่า เลข 5 เลข 6" style="max-height:455px"></div>
<div class="credit">ภาพจาก BENTO Scene วันนี้ไม่ต้องกรอกช่องใด</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>Scene: ที่การ์ด <b>ห้องร่วม</b> กด <b>เลือก</b></span></li>
<li><span>Scene: อ่านข้อที่ยัง <b>ไม่ผ่าน</b> และ <b>วิธีแก้</b></span></li>
</ol>

</div>
</div>

---

## กิจกรรม 4 (3/3) อธิบาย 3 โหมดให้เพื่อนฟัง

<div class="modes"><div><b>โหมด 1</b><br>Scene ? Emulator</div><div><b>โหมด 2</b><br>Scene ? ? บอร์ด</div><div><b>โหมด 3</b><br>? กลาง</div></div>
<div class="quest" style="font-size:.72em"><b>ในใบงาน</b> วาดเส้นทางข้อมูลของ 3 โหมด แล้ว <b>ตอบ 3 ข้อ</b><br>ก. ค่า <code>BROKER</code> ของแต่ละโหมดคืออะไร<br>ข. ทำไมบอร์ดจริงใช้ <code>127.0.0.1</code> ไม่ได้<br>ค. ห้องนี้ควรใช้โหมดไหน รู้ได้จากเครื่องหมาย ✓ ✗ และข้อควรระวังตรงไหนในตัวช่วย</div>
<div class="see"><b>ผ่านเมื่อ</b> อธิบายให้เพื่อน 1 คนฟังได้ครบ 3 โหมดใน 2 นาที และเพื่อนเล่ากลับได้</div>
<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> วันนี้ไม่ต้องกรอกช่องใดในการ์ดห้องร่วม ค่าของโบรกเกอร์ห้องเรียนอยู่ในหน้า "ผสมจริง + จำลอง ขั้น A และโบรกเกอร์ห้องเรียน broker.bentoedge.com" ตอบข้อ ค ไม่ได้ อ่านข้อควรรู้ของโหมด 2 ข้อ 1 เรื่อง Wi-Fi ที่กันไม่ให้เครื่องเห็นกัน</div>

<div class="shot"><img src="img/steps/s09/s09-r-room.webp" alt="การ์ดห้องร่วมในตัวช่วยตั้งค่าของ BENTO Scene" style="height:130px"></div>

---

## การ์ดจับคู่ reTerminal: ใช้ซ้ำทุกคาบ

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-r-p1.webp" alt="BENTO IDE เลือก reTerminal และเปิดตัวอย่าง เลข 1 เลข 2 เลข 3 เลข 4 เลข 5" style="max-height:455px"></div>
<div class="credit">ภาพจาก BENTO IDE เลขในภาพตรงกับขั้น</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0">
<li><span>IDE: ที่ <b>Welcome</b> คลิกการ์ด <b>BENTO RPi (reTerminal)</b></span></li>
<li><span>IDE: กด <b>X</b> ปิดหน้าต่าง Welcome</span></li>
<li><span>IDE: กด <b>Examples</b></span></li>
<li><span>IDE: พิมพ์ <code>hmi-industry-3level-reterminal</code></span></li>
<li><span>IDE: คลิกการ์ดตัวอย่าง</span></li>
</ol>
<div class="tip" style="font-size:.72em">ก่อนเริ่ม Scene ต้องแชร์แล้ว (กิจกรรม 4 (2/3)) สาย farm หรือ building เปลี่ยนคำกลางของชื่อ สายอื่นยังไม่มีตัวอย่างสำหรับ reTerminal<br>reTerminal ก่อน 2.3.3: ตั้ง <b>โหมด TLS ของโบรกเกอร์</b> เป็น <b>ปิด</b> วิธีดูรุ่นอยู่ในใบงาน การ์ดจับคู่</div>
</div>
</div>

---

## การ์ดจับคู่ reTerminal: ใช้ซ้ำทุกคาบ (ต่อ 1)

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-r-p2.webp" alt="Open in Python, Program to Device และ PIN ที่ reTerminal เลข 6 เลข 7 เลข 8 เลข 9 เลข 10" style="max-height:455px"></div>
<div class="credit">ภาพจาก BENTO IDE และ reTerminal กล่องทึบปิด PIN</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 5">
<li><span>IDE: กด <b>Open in Python</b></span></li>
<li><span>IDE: กด <b>Program to Device</b></span></li>
<li><span>IDE: ครั้งแรกขึ้น <b>Program your BENTO RPi</b> อ่าน PIN</span></li>
<li><span>reTerminal: ที่ <b>Settings</b> แตะ <b>BENTO IDE</b></span></li>
<li><span>reTerminal: พิมพ์ PIN ที่ IDE แสดง</span></li>
</ol>

</div>
</div>

---

## การ์ดจับคู่ reTerminal: ใช้ซ้ำทุกคาบ (ต่อ 2)

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-r-p3.webp" alt="BENTO PIN, Is this your board และ Upload Successful เลข 11 เลข 12 เลข 13" style="max-height:455px"></div>
<div class="credit">ภาพจาก BENTO IDE และ reTerminal</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 10">
<li><span>reTerminal: พิมพ์ <b>BENTO PIN</b> ที่โค้ชบอก (ไม่ใช่ PIN จาก IDE ข้อ 8)</span></li>
<li><span>IDE: การ์ด <b>Is this your board?</b> กด <b>Yes</b></span></li>
<li><span>IDE: ขึ้น <b>Upload Successful</b> กด <b>OK</b></span></li>
</ol>
<div class="see"><b>ครั้งต่อไป</b> กด Program to Device แล้วขึ้น <b>Upload Successful</b> เลย</div>
</div>
</div>

---

## การ์ดจับคู่ reTerminal: ใช้ซ้ำทุกคาบ (ต่อ 3)

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-r-p4.webp" alt="BENTO Scene จับคู่บอร์ด ชื่อบอร์ด และชนิดอุปกรณ์ เลข 14 เลข 15 เลข 16 เลข 17" style="max-height:455px"></div>
<div class="credit">ภาพจาก BENTO Scene ชื่อ ret-07 เป็นตัวอย่าง</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 13">
<li><span>Scene: กดป้าย <b>แชร์แล้ว · เฉพาะที่จับคู่</b></span></li>
<li><span>Scene: กด <b>จับคู่บอร์ด</b></span></li>
<li><span>Scene: ช่อง <b>ชื่อบอร์ด</b> พิมพ์ <code>ret-&lt;เลขโต๊ะ&gt;</code></span></li>
<li><span>Scene: ช่อง <b>ชนิดอุปกรณ์</b> เลือก <b>บอร์ด BENTO</b></span></li>
</ol>

</div>
</div>

---

## การ์ดจับคู่ reTerminal: ใช้ซ้ำทุกคาบ (ต่อ 4)

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-r-p5.webp" alt="บทบาทผู้ควบคุม หัวข้อ gateway status และสร้างรหัส เลข 18 เลข 19 เลข 20" style="max-height:455px"></div>
<div class="credit">ภาพจาก BENTO Scene สายโรงงาน</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 17">
<li><span>Scene: ช่อง <b>บทบาท</b> เลือก <b>ผู้ควบคุม (สั่งงานได้)</b></span></li>
<li><span>Scene: ให้ติ๊กไว้เฉพาะ <code>&lt;คำนำหน้า&gt;gateway/status</code></span></li>
<li><span>Scene: กด <b>สร้างรหัส</b> แผ่นรหัสขึ้น</span></li>
</ol>
<div class="tip">ปล่อยติ๊ก <b>ให้บอร์ดอ่านค่าของระบบนี้ได้</b> ไว้</div>
</div>
</div>

---

## การ์ดจับคู่ reTerminal: ใช้ซ้ำทุกคาบ (ต่อ 5)

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-r-p6.webp" alt="แผ่นรหัส โปรแกรมจับคู่ 2 บรรทัด และ Program to Device เลข 21 เลข 22 เลข 23" style="max-height:455px"></div>
<div class="credit">ภาพจาก BENTO Scene และ BENTO IDE กล่องทึบปิดรหัสและที่อยู่</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 20">
<li><span>Scene: แผ่นรหัส กดปุ่ม <b>คัดลอกบรรทัด</b> (ได้ 2 บรรทัด)</span></li>
<li><span>IDE: ในช่องแก้โค้ด กด Cmd+A (Windows: Ctrl+A) แล้ววางทับ เติม <code>print(</code> และ <code>)</code> ให้เป็น <code style="display:block">import mqtt</code> <code style="display:block">print(mqtt.pair("&lt;รหัส&gt;", "&lt;IP&gt;"))</code></span></li>
<li><span>IDE: กด <b>Program to Device</b></span></li>
</ol>
<div class="tip" style="font-size:.7em">พิมพ์ <code>mqtt.pair</code> ใน TERMINAL ตอนโปรแกรมยังรันอยู่จะไม่มีผล จึงส่งเป็นโปรแกรม <code>&lt;IP&gt;</code> คือที่อยู่บนแผ่นรหัส · <b>Wi-Fi บล็อก → ใช้โบรกเกอร์ภายนอก (ดูคาบ 3 หน้า 34–37)</b></div>
</div>
</div>

---

## การ์ดจับคู่ reTerminal: ใช้ซ้ำทุกคาบ (ต่อ 6)

<div class="play" style="grid-template-columns:1.5fr 1fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-r-p7.webp" alt="การ์ดบอร์ดขอเข้าร่วม และปุ่มเสร็จ เลข 24 เลข 25" style="max-height:330px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.4 คำขอในภาพมาจากโปรแกรมจำลอง ไม่ใช่ reTerminal จริง กล่องทึบปิด uid และที่อยู่ ชื่อบอร์ดของคุณคือ ret-&lt;เลขโต๊ะ&gt;</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 23">
<li><span>Scene: การ์ด <b>บอร์ดขอเข้าร่วม</b> ตรวจชื่อ แล้วกด <b>รับบอร์ดนี้</b></span></li>
<li><span>Scene: กด <b>เสร็จ</b></span></li>
</ol>
<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> การ์ดไม่ขึ้น ดูว่า reTerminal อยู่ Wi-Fi วงเดียวกับโน้ตบุ๊ก และไฟร์วอลล์ไม่กัน รหัสหมดอายุ สร้างรหัสใหม่แล้วทำข้อ 21–23 อีกครั้ง บอร์ดมีปัญหา ข้ามไปงานรวมทาง Emulator ได้เลย</div>
</div>
</div>

---

## การ์ดจับคู่ reTerminal: ใช้ซ้ำทุกคาบ (ต่อ 7)

<div class="play" style="grid-template-columns:1.5fr 1fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-r-p8.webp" alt="เปิดตัวอย่างเดิมแล้ว Program to Device อีกครั้ง เลข 26 เลข 27 เลข 28 เลข 29" style="max-height:330px"></div>
<div class="credit">ภาพจาก BENTO IDE เลขในภาพตรงกับขั้น</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 25">
<li><span>IDE: กด <b>Examples</b></span></li>
<li><span>IDE: คลิกการ์ดตัวอย่างเดิม</span></li>
<li><span>IDE: กด <b>Open in Python</b></span></li>
<li><span>IDE: กด <b>Program to Device</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> <b>Upload Successful</b> และจอ reTerminal ขึ้นจอของตัวอย่าง</div>
</div>
</div>

---

## SIM กับ LIVE: อ่านป้ายมุมจอ

<div class="fig">
<svg viewBox="0 0 1100 160" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:170px" role="img" aria-label="ป้ายมุมจอเปลี่ยนจาก SIM เป็น LIVE เมื่อต่อ Scene ได้ เป็น STALE เมื่อค่าเก่า และ LOST เมื่อหลุดจาก broker">
<rect x="30" y="20" width="200" height="72" rx="12" fill="#fff8e1" stroke="#f9a825" stroke-width="3"/><text x="130" y="52" font-size="24" font-weight="700" fill="#8d6e00" text-anchor="middle">SIM</text><text x="130" y="78" font-size="14" fill="#37474f" text-anchor="middle">ยังไม่มี Scene ใช้ค่าจำลอง</text>
<rect x="310" y="20" width="200" height="72" rx="12" fill="#e8f5e9" stroke="#2e7d32" stroke-width="3"/><text x="410" y="52" font-size="24" font-weight="700" fill="#1b5e20" text-anchor="middle">LIVE</text><text x="410" y="78" font-size="14" fill="#37474f" text-anchor="middle">ได้ค่าจริงจาก Scene</text>
<rect x="590" y="20" width="200" height="72" rx="12" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/><text x="690" y="52" font-size="24" font-weight="700" fill="#e65100" text-anchor="middle">STALE</text><text x="690" y="78" font-size="14" fill="#37474f" text-anchor="middle">ต่ออยู่ แต่ค่าเก่าเกินเวลา</text>
<rect x="870" y="20" width="200" height="72" rx="12" fill="#ffebee" stroke="#c62828" stroke-width="3"/><text x="970" y="52" font-size="24" font-weight="700" fill="#b71c1c" text-anchor="middle">LOST</text><text x="970" y="78" font-size="14" fill="#37474f" text-anchor="middle">หลุดจาก broker</text>
<path d="M236 56 H302" stroke="#90a4ae" stroke-width="3"/><path d="M294 49 L304 56 L294 63" fill="none" stroke="#90a4ae" stroke-width="3"/><text x="270.0" y="122" font-size="14" fill="#546e7a" text-anchor="middle">5 บรรทัดถูก</text>
<path d="M516 56 H582" stroke="#90a4ae" stroke-width="3"/><path d="M574 49 L584 56 L574 63" fill="none" stroke="#90a4ae" stroke-width="3"/><text x="550.0" y="122" font-size="14" fill="#546e7a" text-anchor="middle">ค่าไม่มาใหม่</text>
<path d="M796 56 H862" stroke="#90a4ae" stroke-width="3"/><path d="M854 49 L864 56 L854 63" fill="none" stroke="#90a4ae" stroke-width="3"/><text x="830.0" y="122" font-size="14" fill="#546e7a" text-anchor="middle">broker หลุด</text>
<g><animateMotion dur="8s" repeatCount="indefinite" path="M0 0 H840" keyPoints="0;0;0.333;0.333;0.667;0.667;1;1" keyTimes="0;0.22;0.25;0.47;0.5;0.72;0.75;1" calcMode="linear"/><rect x="22" y="12" width="216" height="88" rx="16" fill="none" stroke="#124e78" stroke-width="5"/></g>
</svg>
</div>

<div class="duo">
<figure><img src="img/ex/hmi-industry-scene-basic.webp" alt="จอตัวอย่างป้าย SIM จับคู่ BENTO IDE ใน Scene"><figcaption>ตั้ง <code>BROKER</code> แล้วแต่ต่อไม่ถึง: ป้าย <b>SIM Scene ไม่ตอบ</b> (ในภาพยังไม่ตั้งและยังไม่จับคู่ จึงขึ้น <b>จับคู่ BENTO IDE ใน Scene</b>) (บรรทัด 107) ใช้ค่าจำลอง ลองใหม่หลัง 10 และ 30 วินาที แล้วทุก 60 วินาที (Scene ปิดหรือไม่รับบอร์ด: ทุก 10 วินาที)</figcaption></figure>
<figure><img src="img/guide/rb_reterminal_local_09.webp" alt="จอ reTerminal ขึ้น LIVE BENTO Scene และส่งคำเตือนแล้ว"><figcaption>ต่อ Scene ได้: ป้าย <b>LIVE</b> ค่ามาจาก Scene และส่งสถานะกลับได้</figcaption></figure>
</div>

<div class="credit">ภาพซ้ายจาก BENTO Emulator ตัวอย่าง hmi-industry-scene-basic ภาพขวาเป็นจอ reTerminal ของระบบสภาพอากาศ ไม่ใช่ตัวอย่างสายโรงงาน (ป้าย LIVE แบบเดียวกัน) draw_link() บรรทัด 1028 และ send() บรรทัด 819 ใน <a href="https://ide.bentoedge.com/?example=hmi-industry-scene-basic" target="_blank">hmi-industry-scene-basic</a></div>

---

## หัวใจของโค้ด: ตัวอย่างรู้เองว่าจับคู่แล้วหรือยัง

<div class="cols">
<div>

```python
# hmi-industry-scene-basic (ย่อ)
NB = "...ต่อ Scene" if BROKER else "จับคู่ BENTO IDE ใน Scene"  # 137 C
CLIENT = "bento-industry-basic"                       # 147
# บรรทัด 563-568
paired = hasattr(mqtt, "paired") and mqtt.paired()
link_id = None if paired else CLIENT                  # A
L["on"] = bool(BROKER) and scene_connect(link_id)
if L["on"]:
    mqtt.subscribe(T_LINE)
    listen()          # B อ่านก่อน subscribe ถัดไป

def send():           # บรรทัด 819-822 (ย่อ)
    if not L["live"]: # C จำลองอยู่ ไม่ส่งค่าจำลอง
        return
```

</div>
<div class="c40">
<div class="shot"><img src="img/steps/s09/s09-crop-paired-live-sim.webp" alt="ภาพ A แผงต่อบอร์ดของ Scene แถว bento-industry-3level-emu ไม่เข้ารหัส ต่อแล้ว รอค่าแรก ภาพ B ป้าย LIVE BENTO Scene weather บนจอ reTerminal ภาพ C ป้าย SIM เปิด Scene หรือจับคู่ บนจอตัวอย่าง" style="max-height:290px"></div>
<div class="credit">ภาพ A จาก Scene: ตัวอย่างพี่น้อง <code>hmi-industry-3level-reterminal</code> (บรรทัดเดียวกันที่ 532-533 <code>CLIENT = "bento-ind-3level-rt"</code> บรรทัด 203) (ชื่อในภาพเป็นของรุ่นก่อน) รันบน Emulator ยังไม่จับคู่ ภาพ B จอ reTerminal ระบบสภาพอากาศ (ป้าย LIVE แบบเดียวกัน) ภาพ C จาก Emulator ตัวอย่างนี้</div>
</div>
</div>

<div class="dots">

A `link_id = None if paired else CLIENT` → ยังไม่จับคู่: บอร์ดเข้า broker ด้วยชื่อที่ขึ้นต้นด้วย `CLIENT` แบบไม่เข้ารหัส แผงต่อบอร์ดขึ้นชื่อนั้นพร้อม <b>ไม่เข้ารหัส</b> และ <b>ต่อแล้ว รอค่าแรก</b> (ภาพ A) จับคู่แล้ว `link_id` เป็น `None` บอร์ดใช้ชื่อที่จับคู่ไว้ (หน้านี้ไม่มีภาพของกรณีนั้น)
B `listen()` → ช่องรับข้อความมีช่องเดียว อ่านให้ทันก่อน subscribe หัวข้อถัดไป ค่าจาก Scene ทำให้ป้ายเป็น LIVE (ภาพ B)
C `NB` กับ `if not L["live"]:` → ตั้ง BROKER แล้วแต่ต่อไม่ถึง ป้ายขึ้น SIM ตามด้วยเหตุผล <b>Scene ไม่ตอบ</b> หรือ <b>เปิด Scene หรือจับคู่</b> และไม่ส่งค่าจำลองไปหลอก Scene (ภาพ C)

</div>

<div class="warn">จับคู่เป็น <b>ผู้อ่านอย่างเดียว</b> จะถูกตัดเมื่อส่งครั้งแรก การส่งไป <code>gateway/status</code> นับเป็นคำสั่งด้วย</div>

---

## งานรวม (ระดับ 5): ต่อจอของสายเข้า Scene แล้วให้ภารกิจตัดสิน

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-r-j1.webp" alt="BENTO IDE เลือก TESAIoT Dev Kit และเปิดตัวอย่างสายโรงงาน เลข 1 เลข 2 เลข 3 เลข 4 เลข 5" style="max-height:455px"></div>
<div class="credit">ภาพจาก BENTO IDE สายโรงงาน เลขในภาพตรงกับขั้น</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0">
<li><span>IDE: ที่ <b>Welcome</b> คลิกการ์ด <b>TESAIoT Dev Kit</b></span></li>
<li><span>IDE: กด <b>X</b> ปิดหน้าต่าง Welcome</span></li>
<li><span>IDE: กด <b>Examples</b></span></li>
<li><span>IDE: พิมพ์ <code>hmi-industry-scene-basic</code> (สายอื่น <code>hmi-&lt;ชุด&gt;-scene-basic</code>)</span></li>
<li><span>IDE: คลิกการ์ดตัวอย่าง</span></li>
</ol>
<div class="tip">ทางหลักใช้ Scene ที่ <b>ไม่แชร์</b> ถ้าแชร์ไว้ ทำ "เลิกแชร์" ข้อ 1–5 ของกิจกรรม 4 (2/3) ก่อน</div>
</div>
</div>

---

## งานรวม (ระดับ 5): ต่อจอของสายเข้า Scene แล้วให้ภารกิจตัดสิน (ต่อ 1)

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-r-j2.webp" alt="Open in Python เลข 6 วิธีต่อบอร์ดใหม่และกล่อง 5 บรรทัดสำหรับบอร์ดจริง เลข 7 เลข 8 บรรทัด 1 ถึง 6 เลข 9" style="max-height:455px"></div>
<div class="credit">ภาพถ่ายตอนยังวาง 5 บรรทัด เลข 7–8 ไม่ต้องทำแล้ว</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 5">
<li><span>IDE: กด <b>Open in Python</b></span></li>
<li><span>Scene ต้องเปิดระบบตรงกับตัวอย่าง · ถ้าจับคู่ครั้งล่าสุดไม่ใช่ระบบนี้: ถ้า Scene แชร์ให้บอร์ดอยู่แล้ว ไม่ต้องเปลี่ยนการเชื่อมต่อ จับคู่ได้เลย ถ้ายังไม่แชร์ ให้ตั้งเป็น <b>เครื่องนี้เท่านั้น</b> ก่อน › กด <b>จับคู่ BENTO IDE</b> › ปล่อย <code>SCENE_IP</code> ว่าง (ขั้นเต็ม คาบ 1 กิจกรรม 1)</span></li>
<li><span>Scene: ไม่ต้องคัดลอกกล่อง 5 บรรทัด กล่องนี้ใช้กับบอร์ดจริง</span></li>
<li><span>IDE: ดูบรรทัด 1 ยังเป็น <code>SCENE_IP = ""</code> ไม่ต้องแก้</span></li>
</ol>

</div>
</div>

---

## งานรวม (ระดับ 5): ต่อจอของสายเข้า Scene แล้วให้ภารกิจตัดสิน (ต่อ 2)

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-r-j3.webp" alt="บรรทัดบนสุดของโค้ด (ภาพถ่ายตอนยังวาง 5 บรรทัด) เลข 10 ปุ่ม Run on Emulator เลข 11 และปุ่มเริ่มของภารกิจ เลข 12" style="max-height:455px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Scene สายโรงงาน</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 9">
<li><span>IDE: ไม่ต้องวาง IDE ใส่ที่อยู่และพอร์ตให้เองตอนกด <b>Run on Emulator</b></span></li>
<li><span>IDE: กด <b>Run on Emulator</b></span></li>
<li><span>Scene: กด <b>เริ่ม</b> ภารกิจของสาย</span></li>
</ol>
<div class="see"><b>เช็กก่อนรัน</b> บรรทัด 1 คือ <code>SCENE_IP = ""</code> และการ์ด <b>เชื่อมต่อ BENTO Scene</b> ขึ้น <b>จับคู่กับ … แล้ว</b></div>
</div>
</div>
<!-- emu-ok: c ต่อจอเข้า Scene ผ่านการจับคู่ ภารกิจของคาบนี้ตัดสินบน Emulator -->

---

## งานรวม (ระดับ 5): ต่อจอของสายเข้า Scene แล้วให้ภารกิจตัดสิน (ต่อ 3: ตรวจผล)

<div class="play" style="grid-template-columns:1fr 1fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-p28-industry-line-sim-0073.webp" alt="จอ สายบรรจุขวด PET ภาพรวมโรงงาน บน Emulator A ชื่อสายบนหัวจอ B ป้าย SIM NO PLC การ์ด T-201 CNC PRESS M-101 WELD PACK OUT และ OEE 78.2" style="max-height:180px"></div>
<div class="credit">ภาพจาก BENTO Emulator A ชื่อสาย B <b>SIM NO PLC</b> คือ Emulator ที่ไม่จับคู่ ยังไม่มี PLC ให้อ่าน จอจึงเป็น SIM ปกติในขั้นนี้</div>
<div class="shot"><img src="img/steps/s09/s09-p30-system-name-0073.webp" alt="C ปุ่ม System ของ BENTO Scene ขึ้น PET Bottling Line" style="height:100px;width:auto"></div>
<div class="shot"><img src="img/steps/s09/s09-p30-boards-waiting-0073.webp" alt="แผง Boards ของ BENTO Scene D บอร์ด bento-industry-3level-emu แบบ plain ข้อความ Connected waiting for the first value" style="max-height:170px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.3 (ป้ายอังกฤษ) ยังไม่แชร์ สองส่วนจากหน้าต่างเดียวกัน C ชื่อระบบที่ปุ่ม <b>System</b> D ชื่อบอร์ด ต่อแล้วแต่ยัง <b>รอค่าแรก</b></div>
</div>
<div>
<div class="boss" style="font-size:.72em"><b>ผ่านเมื่อ (โค้ชดู):</b> สายบนหัวจอ (A สายบรรจุขวด PET) ตรงกับระบบใน Scene (C PET Bottling Line = สายการผลิตบรรจุขวด PET) และชื่อบอร์ดขึ้นใต้ <b>บอร์ด</b> (Boards) ว่า <b>ต่อแล้ว</b> (Connected D)<br>ภาพหยุดที่ขั้นนี้: จอยังเป็น SIM และ Scene ยังรอค่าแรก สายอื่นใช้คำนำหน้าของสายตัวเอง ผลภารกิจ โค้ชเฉลยบนจอ</div>
<!-- emu-ok: c ต่อจอเข้า Scene ผ่านการจับคู่ ภารกิจของคาบนี้ตัดสินบน Emulator -->
<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ไม่มีชื่อบอร์ดใต้หัวข้อ <b>บอร์ด</b> แปลว่าเบราว์เซอร์นี้ยังไม่ได้จับคู่ (TERMINAL ขึ้น <code>CONNACK refused rc=5</code>) จับคู่ BENTO IDE และปล่อย <code>SCENE_IP</code> ว่าง · Scene เปิดคนละระบบกับตัวอย่าง: <code>Scene refused pack: manifest is for …</code> หรือเปิด Scene คนละระบบ TERMINAL ไม่ขึ้นบรรทัดแรก ๆ ดูที่จอ หรือกด Ctrl+C แล้ว Run อีกครั้ง</div>
</div>
</div>

---

## งานรวม (ระดับ 5): ต่อจอของสายเข้า Scene แล้วให้ภารกิจตัดสิน (ต่อ 4: สลับเป็น reTerminal)

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-r-j5.webp" alt="สลับบอร์ดเป็น reTerminal และเปิดตัวอย่าง 3level-reterminal เลข 13 เลข 14 เลข 15 เลข 16 เลข 17 เลข 18 เลข 19 เลข 20" style="max-height:455px"></div>
<div class="credit">ภาพจาก BENTO IDE เลขในภาพตรงกับขั้น</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 12;font-size:.68em">
<li><span>IDE: แถบบนสุด กด <b>Welcome</b></span></li>
<li><span>IDE: กด <b>›</b> จนเห็นการ์ด <b>BENTO RPi (reTerminal)</b></span></li>
<li><span>IDE: คลิกการ์ด <b>BENTO RPi (reTerminal)</b></span></li>
<li><span>IDE: กด <b>X</b> ปิดหน้าต่าง Welcome</span></li>
<li><span>IDE: กด <b>Examples</b></span></li>
<li><span>IDE: พิมพ์ <code>hmi-industry-3level-reterminal</code> (หรือ farm, building)</span></li>
<li><span>IDE: คลิกการ์ดตัวอย่าง</span></li>
<li><span>IDE: กด <b>Open in Python</b></span></li>
</ol>
<div class="hasb" style="margin-top:0">บอร์ดจริงต้องใช้ Scene ที่แชร์ และทำการ์ดจับคู่ reTerminal ก่อน ตัวอย่าง <code>-scene-basic</code> ของ Dev Kit ห้ามส่งลง reTerminal<br>เลิกแชร์ไว้ในทางหลัก? แชร์อีกครั้งก่อน: ตั้งค่า › การเชื่อมต่อ › เครือข่าย › <b>ทุกเครื่องในเครือข่าย</b> › <b>บันทึกและเริ่มโบรกเกอร์กับ PLC ใหม่</b></div>
</div>
</div>

---

## งานรวม (ระดับ 5): ต่อจอของสายเข้า Scene แล้วให้ภารกิจตัดสิน (ต่อ 5: ลงบอร์ด reTerminal)

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-r-j4.webp" alt="คัดลอก 5 บรรทัดจาก Scene ที่แชร์ วางใน IDE แล้ว Program to Device เลข 21 เลข 22 เลข 23 เลข 24 เลข 25 เลข 26" style="max-height:480px"></div>
<div class="credit">ภาพจาก BENTO Scene และ BENTO IDE ค่าในภาพข้อ 24 เป็นของเครื่องเดียวกัน ของคุณเป็น IP ที่แผงแสดง</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 20;font-size:.68em">
<li><span>Scene (แชร์อยู่): กด <b>▸ วิธีต่อบอร์ดใหม่</b></span></li>
<li><span>Scene: กดไอคอนคัดลอกมุมขวาบนของกล่อง 5 บรรทัด</span></li>
<li><span>IDE: ลากเลือกบรรทัด 1–6</span></li>
<li><span>IDE: กด Cmd+V หรือ Ctrl+V บรรทัด 1 ขึ้น <code>BROKER =</code> เป็น IP ที่แผงแสดง</span></li>
<li><span>IDE: กด <b>Program to Device</b></span></li>
<li><span>IDE: ขึ้น <b>Upload Successful</b> กด <b>OK</b></span></li>
</ol>
<div class="hasb" style="margin-top:0">บอร์ดจริงต้องใช้ Scene ที่แชร์ และทำการ์ดจับคู่ reTerminal ก่อน ภารกิจยังตัดสินบน Emulator สายอื่นใช้ Eva Kit (เพิ่มเติม 1)</div>
</div>
</div>

---

## จอแย่ vs จอดี: ตัวนับเตือนเป็นตัวหนังสือสีเดียว กับรูปทรงคู่เลข

<div class="duo">
<figure><img src="img/ex/hmi-industry-scene-basic.webp" alt="จอ hmi-industry-scene-basic บน Emulator จอเดียวรวมทุกอย่าง มุมขวาล่างตัวนับเตือน OK 12 WARN 7 ALARM 1 เป็นตัวหนังสือสีแดงแถวเดียว" style="max-height:230px"><figcaption><b>ก่อน</b> <code>hmi-industry-scene-basic</code> จอเดียวรวมทุกอย่าง ตัวนับเตือน OK WARN ALARM เป็นตัวหนังสือสีแดงสีเดียวแถวล่างสุด ไม่มีรูปทรง ต้องอ่านทีละคำ</figcaption></figure>
<figure><img src="img/steps/s09/s09-pair-1-hmi-emulator.webp" alt="จอ hmi-industry-3level-reterminal บน Emulator ภาพรวมโรงงาน มุมซ้ายล่างตัวนับเตือนเป็นวงกลม 0 วงกลม 0 และเพชรเลข 3 คู่เลข 1" style="max-height:230px"><figcaption><b>หลัง</b> <code>hmi-industry-3level-reterminal</code> ภาพรวมเป็นสีเทา ตัวนับเตือนมุมซ้ายล่างมีรูปทรง (วงกลม วงกลม เพชรสีม่วงเลข 3) คู่กับเลข (A คือชื่อสาย ใช้ในหน้างานรวม)</figcaption></figure>
</div>

<div style="font-size:.72em;line-height:1.35;margin:.3em 0">
<p><b>สีเทา = ปกติ</b> สีมีไว้บอกสิ่งที่ผิดปกติเท่านั้น และห้ามใช้สีเป็นทางเดียวที่บอกความหมาย ต้องมีรูปทรงหรือคำด้วย</p>
<p><b>ระดับของจอทั้งระบบ</b> Scene ทั้งหน้างาน = L1 จอหลักของ Eva = L2 หน้าค่าเซนเซอร์หนึ่งตัว = L3 ช่อง TERMINAL = L4 สายฟาร์มเทียบ <code>hmi-farm-scene-basic</code> (Eva Kit: ดูใน Emulator) กับ <code>hmi-farm-3level-reterminal</code> สายอาคารเทียบ <code>hmi-building-scene-basic</code> กับ <code>hmi-building-3level-reterminal</code></p>
</div>

---

## จอแย่ vs จอดี: ตัวนับเตือนเป็นตัวหนังสือสีเดียว กับรูปทรงคู่เลข (ต่อ)

<div class="think"><b>อันไหนที่โรงงาน/SME ยอมจ่าย เพราะอะไร</b><br>ลองคิดต่อ (ข้อสันนิษฐาน ไม่ใช่ข้อเท็จจริง): คนตาบอดสีอ่านจอได้ ลดความเสี่ยงด้านความปลอดภัย. เห็นด้วยไหม เพราะอะไร</div>

<div class="shot"><img src="img/steps/s09/s09-crop-alarm-corners.webp" alt="มุมจอจากภาพก่อนและหลัง A อุปกรณ์ยืนยันแล้ว 4 SIM และ OK 12 WARN 7 ALARM 1 เป็นตัวหนังสือสีแดง B วงกลม 0 วงกลม 0 เพชรสีม่วงเลข 3 คู่เลข 1 และคำ ช้ากว่าป้ายเครื่อง" style="max-height:120px"></div>

<div class="credit">ภาพ A มุมขวาล่างของจอ <b>ก่อน</b>: สามระดับเป็นคำสีแดงสีเดียว B มุมซ้ายล่างของจอ <b>หลัง</b>: แต่ละระดับมีรูปทรงของตัวเองคู่เลข ภาพจาก BENTO Emulator สีเทาเป็นปกติ: ABB (2017) และ ASM Consortium ห้ามใช้สีอย่างเดียว: WCAG 1.4.1<br>ตัวเลขจากผู้ผลิต (ABB 2017): ผู้ควบคุมที่ใช้จอแบบ high-performance HMI มีโอกาสเห็นความผิดปกติก่อนสัญญาณเตือนมากกว่าราว 5 เท่า ABB อ้างงานวิจัยที่ไม่ระบุชื่อ <a href="https://library.e.abb.com/public/586c4f81ad7c481399ca9ff22a38d966/2VAA008549_Four%20pillars%20of%20operator%20effectiveness_082017.pdf" target="_blank">ABB, Four pillars of operator effectiveness (2017)</a></div>

---

## LVGL ขั้น 8: ลำดับจอ 3 ระดับ และเตือนด้วยรูปทรงคู่สี

<div class="cols">
<div class="c55">
<div class="fig">
<svg viewBox="0 0 620 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" role="img" aria-label="จอสามระดับ ภาพรวม แตะหมุดลงไปพื้นที่ แตะอีกครั้งลงไปหน้าเครื่อง ปุ่มกลับขึ้นทีละระดับ และตัวเตือนที่มีสี รูปทรง เลข และคำ">
<rect x="10" y="20" width="180" height="120" rx="10" fill="#263238" stroke="#90a4ae" stroke-width="3"/><text x="100" y="48" font-size="17" font-weight="700" fill="#eceff1" text-anchor="middle">ระดับ 1 ภาพรวม</text><text x="100" y="72" font-size="13" fill="#b0bec5" text-anchor="middle">ทั้งโรงงาน ค่าปกติสีเทา</text><circle cx="70" cy="105" r="9" fill="none" stroke="#4fc3f7" stroke-width="3"/><circle cx="130" cy="105" r="9" fill="none" stroke="#4fc3f7" stroke-width="3"/><text x="100" y="133" font-size="12" fill="#4fc3f7" text-anchor="middle">หมุดที่แตะได้</text>
<rect x="220" y="20" width="180" height="120" rx="10" fill="#263238" stroke="#90a4ae" stroke-width="3"/><text x="310" y="48" font-size="17" font-weight="700" fill="#eceff1" text-anchor="middle">ระดับ 2 พื้นที่</text><text x="310" y="72" font-size="13" fill="#b0bec5" text-anchor="middle">สายการผลิตหนึ่งสาย</text><circle cx="310" cy="105" r="9" fill="none" stroke="#4fc3f7" stroke-width="3"/>
<rect x="430" y="20" width="180" height="120" rx="10" fill="#263238" stroke="#90a4ae" stroke-width="3"/><text x="520" y="48" font-size="17" font-weight="700" fill="#eceff1" text-anchor="middle">ระดับ 3 หน้าเครื่อง</text><text x="520" y="72" font-size="13" fill="#b0bec5" text-anchor="middle">ปรับค่า ต้องยืนยันก่อน</text><rect x="470" y="92" width="100" height="28" rx="6" fill="#0277bd"/><text x="520" y="111" font-size="13" fill="#fff" text-anchor="middle">ยืนยัน</text>
<path d="M190 70 H218" stroke="#4fc3f7" stroke-width="3"/><path d="M210 63 L220 70 L210 77" fill="none" stroke="#4fc3f7" stroke-width="3"/>
<path d="M400 70 H428" stroke="#4fc3f7" stroke-width="3"/><path d="M420 63 L430 70 L420 77" fill="none" stroke="#4fc3f7" stroke-width="3"/>
<path d="M520 150 C520 180 100 180 100 150" fill="none" stroke="#ffb74d" stroke-width="3" stroke-dasharray="7 5"/><text x="310" y="190" font-size="14" fill="#e65100" text-anchor="middle">"&lt; กลับ" ขวาบน ขึ้นทีละระดับ</text>
<text x="160" y="232" font-size="15" font-weight="700" fill="#37474f" text-anchor="middle">สีอย่างเดียว</text>
<circle cx="120" cy="272" r="16" fill="#e53935"/><circle cx="170" cy="272" r="16" fill="#fdd835"/><circle cx="220" cy="272" r="16" fill="#8e24aa"/><text x="170" y="312" font-size="13" fill="#78909c" text-anchor="middle">ตาบอดสีแยกไม่ออก</text>
<text x="460" y="232" font-size="15" font-weight="700" fill="#37474f" text-anchor="middle">สี + รูปทรง + เลข + คำ</text>
<g><rect x="340" y="254" width="34" height="34" fill="#e53935"/><text x="357" y="278" font-size="17" font-weight="700" fill="#fff" text-anchor="middle">1</text><animate attributeName="opacity" values="1;.35;1" dur="1.6s" repeatCount="indefinite"/></g><text x="384" y="278" font-size="14" fill="#37474f">ลมอัดตก</text>
<path d="M500 288 L518 254 L536 288 Z" fill="#fdd835" stroke="#827717" stroke-width="2"/><text x="518" y="284" font-size="15" font-weight="700" fill="#37474f" text-anchor="middle">2</text><text x="544" y="278" font-size="14" fill="#37474f">ถังใกล้หมด</text>
<text x="460" y="318" font-size="12" fill="#78909c" text-anchor="middle">ภาพวาดแนวคิด รูปทรงจริงดูในหัวไฟล์ตัวอย่าง</text>
</svg>
</div>
</div>
<div>
<div class="shot"><img src="img/guide/hmi-industry-3level-reterminal.webp" alt="จอ reTerminal ภาพรวมโรงงาน ระดับ 1 ค่าปกติเป็นสีเทา ตัวนับเตือน 3 ช่องเป็น 0 และคำว่าไม่มีเตือน" style="max-height:170px"></div>
<div class="credit">ภาพจาก BENTO Emulator ช่วงแรกหลังเริ่มรัน ยังไม่จับคู่ มุมล่างซ้าย: ตัวนับเตือน 3 ช่องเป็น 0 และ <b>ไม่มีเตือน จำลอง</b> ไม่กี่วินาทีต่อมา ช่องที่ 3 ขึ้นเพชรสีม่วง และเลขข้าง ๆ เป็น 1</div>

</div>
</div>

---

## LVGL ขั้น 8: ลำดับจอ 3 ระดับ และเตือนด้วยรูปทรงคู่สี (ต่อ 1)

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-r-p1.webp" alt="BENTO IDE เลือก reTerminal และเปิดตัวอย่าง เลข 1 เลข 2 เลข 3 เลข 4 เลข 5" style="max-height:455px"></div>
<div class="credit">ภาพจาก BENTO IDE เลขในภาพตรงกับขั้น</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 0">
<li><span>IDE: ที่ <b>Welcome</b> คลิกการ์ด <b>BENTO RPi (reTerminal)</b></span></li>
<li><span>IDE: กด <b>X</b> ปิดหน้าต่าง Welcome</span></li>
<li><span>IDE: กด <b>Examples</b></span></li>
<li><span>IDE: พิมพ์ <code>hmi-industry-3level-reterminal</code> (หรือ farm, building)</span></li>
<li><span>IDE: คลิกการ์ดตัวอย่าง</span></li>
</ol>

</div>
</div>

---

## LVGL ขั้น 8: ลำดับจอ 3 ระดับ และเตือนด้วยรูปทรงคู่สี (ต่อ 2)

<div class="play" style="grid-template-columns:1.5fr 1fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-r-l1.webp" alt="Open in Python, Program to Device และ Upload Successful เลข 6 เลข 7 เลข 8" style="max-height:330px"></div>
<div class="credit">ภาพจาก BENTO IDE</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 5">
<li><span>IDE: กด <b>Open in Python</b></span></li>
<li><span>IDE: กด <b>Program to Device</b> (ครั้งแรกใส่ PIN ตามการ์ดจับคู่ ข้อ 8–12)</span></li>
<li><span>IDE: ขึ้น <b>Upload Successful</b> กด <b>OK</b></span></li>
</ol>
<div class="tip">บอร์ดมีปัญหา: ข้อ 7 กด <b>Run on Emulator</b> แทน แล้วข้ามข้อ 8</div>
</div>
</div>

---

## LVGL ขั้น 8: ลำดับจอ 3 ระดับ และเตือนด้วยรูปทรงคู่สี (ต่อ 3)

<div class="play" style="grid-template-columns:1.45fr 1fr">
<div>
<div class="shot"><img src="img/steps/s09/s09-r-l2.webp" alt="จอสามระดับบน BENTO Emulator และหัวไฟล์ใน BENTO IDE เลข 9 เลข 10 เลข 11 เลข 12 เลข 13" style="max-height:455px"></div>
<div class="credit">ภาพจอจาก BENTO Emulator ภาพล่างขวาจาก BENTO IDE</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 8">
<li><span>reTerminal หรือ BENTO Emulator: ดูระดับ 1 ภาพรวม ค่าปกติเป็นสีเทา</span></li>
<li><span>จอเดิม: <b>ทาย</b> แล้วแตะหมุดใต้ป้ายเครื่อง ลงระดับ 2</span></li>
<li><span>จอเดิม: แตะป้ายเครื่องอีกครั้ง ลงระดับ 3 อ่านสัญญาณเตือน</span></li>
<li><span>จอเดิม: กด <b>&lt; กลับ</b> ขึ้นทีละระดับ</span></li>
<li><span>IDE: อ่านหัวไฟล์บรรทัด <b>ISA-18.2</b> จดว่าสีไหนคู่รูปทรงอะไร</span></li>
</ol>

</div>
</div>

---

## LVGL ขั้น 8: ลำดับจอ 3 ระดับ และเตือนด้วยรูปทรงคู่สี (ต่อ)

<div class="cols" style="align-items:center"><div><div class="no" style="font-size:.66em">ตัวอย่างนี้เขียนด้วยคำสั่ง <code>ui</code> ที่เรามี (ภาพพื้นหลัง ป้าย ปุ่ม) หัวไฟล์บอกว่าทำตามแนว ISA-101 (ลำดับจอ) และ ISA-18.2 (เตือน) ส่วน style, flex/grid, <code>lv_timer</code> และการเลือกฟอนต์ของ LVGL ตัวเต็ม <code>ui</code> ไม่มี ดูเป็นแนวคิดจากแผนภาพ ส่วน PLC จาก Scene เปิดในคาบ 10 วันนี้ส่วนนั้นขึ้น SIM</div>
</div><div class="c40"><div class="shot"><img src="img/steps/s09/s09-crop-ui-parts.webp" alt="จอ hmi-industry-3level-reterminal ภาพพื้นหลังโรงงาน ป้ายเครื่อง T-201 CNC PRESS M-101 WELD PACK OUT การ์ด OEE ขวดดี กำลังไฟ และตัวนับเตือนมุมซ้ายล่าง" style="max-height:260px"></div><div class="credit">ภาพจาก BENTO Emulator จอ hmi-industry-3level-reterminal (ใต้หัวจอ)</div></div></div>



---

## ความสามารถเพิ่มเติม (ไม่บังคับ) และลองต่อเอง

<div class="cols">
<div>
<div class="shot"><img src="img/guide/rb_eva_local_03.webp" alt="แผงต่อบอร์ดของ Scene มีบอร์ดสองตัวขึ้นพร้อมกัน" style="max-height:190px"></div>
<div class="quest"><b class="lv">เพิ่มเติม 1</b> <span class="dev eva">Eva Kit</span> เข้าหน้างานด้วย ชื่อบอร์ด <code>eva-&lt;โต๊ะ&gt;</code> ใช้รหัสใหม่<br>ทำทีละข้อพร้อมภาพใน <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s09-scene-user/README.md" target="_blank">ใบงาน เพิ่มเติม 1</a><br><b>ควรเห็น:</b> บอร์ดสองตัวขึ้นในรายการพร้อมกัน</div>
</div>
<div>
<div class="quest"><b class="lv">เพิ่มเติม 2</b> <span class="dev scene">Scene</span> ตอนจอต่อ Scene แล้ว กด <b>ใช้ ×N</b> ถ้าขึ้น แล้ว <b>เริ่ม</b> ภารกิจจากกิจกรรม 3 บอกได้ว่าตัวอย่าง basic ขาดคำเตือนอะไร</div>
<div class="quest"><b class="lv">เพิ่มเติม 3</b> สลับ ×1 กับ ×10 จับเวลาว่าค่าหลักบนการ์ดเปลี่ยนเร็วขึ้นราวกี่เท่า เขียน 1 ประโยคว่าทำไมภารกิจที่ ×10 จบใน 1–2 นาที</div>
</div>
</div>

<div class="credit">ภาพจาก BENTO Scene เพิ่มเติม 1: จับคู่ Eva Kit ไม่ได้ ให้จดข้อความที่ขึ้นไว้แล้วหยุด Scene ที่แชร์แบบเฉพาะที่จับคู่ไม่รับบอร์ดที่ยังไม่จับคู่</div>

---

## ความสามารถเพิ่มเติม (ไม่บังคับ) และลองต่อเอง (ต่อ)

<div class="cols">
<div>
<div class="shot"><img src="img/steps/s09/s09-crop-fish-upload.webp" alt="BENTO IDE เปิดโค้ดบ่อปลาอัจฉริยะ ขึ้น Upload Successful แล้วกำลังรันบน Eva Kit" style="max-height:170px"></div>
<div class="credit">ภาพจาก BENTO IDE ตัวอย่างบ่อปลาอัจฉริยะ (Fish Pond) หลัง Program to Device ลง Eva Kit</div>

<div class="quest"><b class="lv">เพิ่มเติม 4</b> <span class="dev eva">Eva Kit</span> จอบ่อปลา <a href="https://ide.bentoedge.com/?example=hmi-farm-fish-pond" target="_blank"><code>hmi-farm-fish-pond</code></a> ไม่ต่อ Scene<br>① กด <b>Program to Device</b> ลง Eva Kit<br>② หมุนลูกบิด POTEN แทนหัววัดออกซิเจน<br>③ แตะ <b>ให้อาหารตอนนี้</b><br>ภาพทุกขั้นอยู่ในใบงาน (บอร์ดมีปัญหา: <b>Run on Emulator</b> แล้วหมุนลูกบิดในแผง HW)</div>
</div>
<div>
<div class="quest" style="background:#f1f8e9;border-color:#7cb342"><b class="lv" style="background:#558b2f">ลองต่อเอง</b> เมนูตั้งค่าแบบต้นไม้ <a href="https://ide.bentoedge.com/?example=aiot-s04-11-menu-settings-tree" target="_blank"><code>aiot-s04-11-menu-settings-tree</code></a> เมนูซ้อนเป็นชั้น ๆ คือหลักเดียวกับลำดับจอ 3 ระดับ ลองเพิ่มเมนูย่อย 1 ข้อ</div>
</div>
</div>

---

## ผสมจริง + จำลอง ขั้น A และโบรกเกอร์ห้องเรียน broker.bentoedge.com

<div class="quest"><b class="lv">ผสมจริง + จำลอง</b> บอร์ดหรือ Emulator อ่านค่าจากอุปกรณ์จำลองของ Scene<br><b>ทำ:</b> ฟาร์มผัก: ตัวอย่าง <code>hmi-farm-scene-basic</code> (Eva Kit: รันบน Emulator) ฟังหัวข้อ <code>farm/field/soil1</code> ค่าอยู่ใต้คีย์ <code>soil</code> สายอื่นหา 1 ค่าที่ตัวอย่างของตัวเองอ่านจาก Scene แล้วจดหัวข้อกับคีย์<br><b>ควรเห็น:</b> แถว <code>farm/field/soil1</code> ในแผงข้อความ MQTT ช่อง <b>ที่มา</b> เป็น <b>Scene</b> แบบแถวในภาพ (<code>T_SOIL</code> บรรทัด 155 ของ <code>hmi-farm-scene-basic</code>)<br><b>ผ่านเมื่อ:</b> ชี้ได้ว่าค่าดิน (หรือค่าของสายตัวเอง) บนจอมาจากหัวข้อไหน และช่อง ที่มา เป็น Scene คือ Scene สร้างเอง ไม่ใช่บอร์ด</div>

<div class="shot"><img src="img/steps/s09/s09-crop-mqtt-source-farm.webp" alt="แผงข้อความ MQTT ปุ่มกรอง ทั้งหมด บอร์ด Scene A หัวคอลัมน์ที่มา ทุกแถวที่มาเป็น Scene หัวข้อ farm/gh" style="max-height:150px"></div>
<div class="credit">ภาพจาก BENTO Scene ระบบฟาร์มผัก A คอลัมน์ ที่มา ทุกแถวเป็น Scene (ภาพตัวอย่างหัวข้อ <code>farm/gh/…</code> ไม่ใช่ <code>farm/field/soil1</code>)</div>

<div class="tip">ช่อง <b>ที่มา</b> บอกว่าค่ามาจากไหน: <b>บอร์ด</b> มาจากบอร์ดหรือโปรแกรมที่จับคู่ <b>Scene</b> คือ Scene สร้างเอง ขั้นเต็มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/HYBRID_th.md" target="_blank">ผสมจริง + จำลอง</a> ขั้น D (แทน gateway หรือ PLC) จะมาทีหลัง</div>

---

## ผสมจริง + จำลอง ขั้น A และโบรกเกอร์ห้องเรียน broker.bentoedge.com (ต่อ)

<div class="quest"><b class="lv">โบรกเกอร์ห้องเรียน</b> รู้ว่าบอร์ดและจอใช้ broker ของ Scene ที่จับคู่<br><b>ทำ:</b> Eva Kit และ reTerminal ใช้ broker ของ Scene ที่จับคู่ ตามเดิม ไม่ต้องพิมพ์ broker โบรกเกอร์ห้องเรียนทำหน้าที่เดียวกับการ์ด <b>ห้องร่วม</b> ในกิจกรรม 4 คือเป็นจุดกลางที่ทุกเครื่องมาพบกัน<br><b>ผ่านเมื่อ:</b> บอกได้ว่าข้อมูลของงานผ่าน broker ของ Scene ที่จับคู่</div>

<div class="shot"><img src="img/steps/s09/s09-crop-room-card.webp" alt="ตัวช่วยตั้งค่า กรอบ A คือการ์ดห้องร่วม มีโบรกเกอร์กลางต่อกับ Scene บอร์ด และ Emulator" style="max-height:150px"></div>
<div class="credit">ภาพจาก BENTO Scene ตัวช่วยตั้งค่า การ์ดห้องร่วม</div>

<div class="tip">วันนี้และคาบ 11 ใช้ broker ของ Scene ค่าด้านล่างใช้เมื่อโค้ชบอกให้ใช้โบรกเกอร์ห้องเรียน ทางหลักคือ TLS พอร์ต <code>8886</code> (ใบรับรองสาธารณะ ไม่ต้องติดตั้งไฟล์) Eva Kit ต้องเฟิร์มแวร์ 1.13.4 ขึ้นไปและต่อได้เฉพาะ <code>broker.bentoedge.com</code> เก่ากว่านั้นใช้ทางสำรอง <code>1884</code> (ไม่เข้ารหัส) reTerminal ใช้ทางสำรอง <code>1884</code> <code>mosquitto</code> และ Python (paho 2) ใช้ได้ทั้งสองพอร์ต หน้าเว็บใช้ <code>wss</code> <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/CLASS_BROKER_th.md" target="_blank">ค่าที่ต้องใช้ topic และเมื่อต่อไม่ได้</a></div>

---

## สนามของฉัน: จับคู่บอร์ดของกลุ่ม ภารกิจยังตัดสินบน Emulator

<div class="cols"><div>

<div class="quest"><b class="lv">หน้างานของกลุ่ม</b> จับคู่บอร์ดของกลุ่มกับ Scene ภารกิจยังตัดสินจากตัวอย่างบน Emulator ตัวอย่างในตารางทำไว้สำหรับ Eva Kit / Dev Kit (reTerminal ใช้ <code>hmi-&lt;ชุด&gt;-3level-reterminal</code>)<br><b>ทำ:</b><br>① แชร์ Scene อีกครั้ง: <b>ใครเชื่อมต่อได้</b> เลือก <b>ทุกเครื่องในเครือข่าย</b><br>② กด <b>บันทึกและเริ่มโบรกเกอร์กับ PLC ใหม่</b><br>③ จับคู่บอร์ดของกลุ่มตามการ์ดจับคู่<br>④ รันตัวอย่างของกลุ่มบน Emulator ให้ภารกิจตัดสิน<br><b>ผ่านเมื่อ:</b> ชื่อบอร์ดของกลุ่มขึ้นในแผงต่อบอร์ด และมีภาพผลภารกิจจาก Emulator พร้อมเหตุผล</div>

</div><div class="c40">
<div class="shot"><img src="img/course/myscene-s09-ret.webp" alt="A แถวบอร์ด bento-farm-mid ในแผงต่อบอร์ด บรรทัดสถานะถูกปิด B ภารกิจเติมน้ำอัตโนมัติ ผ่าน ครบทุกข้อใน 3 นาที 0 วินาที ที่ x10" style="max-height:300px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.4 ใช้ดูหน้าตาเท่านั้น ไม่ใช่ผลจากบอร์ดจริง A แถวบอร์ดในแผงต่อบอร์ด (บรรทัดสถานะถูกปิด) B การ์ดผลภารกิจเติมน้ำอัตโนมัติ ผ่าน ผลของกลุ่มเรา โค้ชเฉลยบนจอ</div>
</div></div>

---

## สนามของฉัน: จับคู่บอร์ดของกลุ่ม ภารกิจยังตัดสินบน Emulator (ต่อ)

<div class="cols"><div>

<div style="font-size:.6em">

| ภารกิจกลุ่มที่เลือกได้ | ตัวอย่างเริ่มต้น |
|---|---|
| บอร์ดตัดสินเองก่อนส่ง: อ่าน ตัดสิน ลงมือ รายงาน | `aiot-s12-06-sense-decide-act-report` (Eva Kit) |
| ฟาร์มอัตโนมัติ `auto_fill` `fail_safe_soil`: ลูกบิดแทนความชื้นดิน | `aiot-s05-03-pot-setpoint-deadband` กับ `hmi-farm-scene-basic` (Eva Kit: รันบน Emulator) |
| ติดตามแม่พิมพ์: พิมพ์รหัสบนจอ Eva Kit แล้วส่งไป Scene | `aiot-s09-11-two-fields-one-keyboard` (Eva Kit) |
| ระบบที่เชื่อมกัน `order_fuel` `fridge_door` | `hmi-fuel-station-scene-basic` `hmi-appliances-scene-basic` |

</div>

</div><div class="c40">
<div class="shot"><img src="img/steps/s09/s09-crop-verdict.webp" alt="การ์ดผลภารกิจขึ้นผ่านพร้อมข้อและเวลา" style="max-height:130px"></div>
<div class="credit">ภาพจาก BENTO Scene การ์ดผลภารกิจ ม่านแสงถูกบัง ผ่าน (ระบบอื่น ใช้เป็นตัวอย่างหน้าตา)</div>

<div class="tip">สี่ขั้นทุกคาบ: ① ทายจากการ์ดภารกิจ ② คลิก <code>on_&lt;id&gt;()</code> ในแผง OUTLINE แล้วรันบนบอร์ดหรือ Emulator ที่ต่อ Scene ③ แก้ให้เป็นของฉัน ④ ให้ภารกิจตัดสิน ตารางกลุ่มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/MY_SCENE_th.md" target="_blank">สนามของฉัน</a></div>
<div class="coach"><b>ไปต่อ 1 ข้อ</b> โค้ชเขียนให้หนึ่งบรรทัดใต้ภาพผลภารกิจ</div>
</div></div>

---

## ติดขัด? อาการที่เจอบ่อย

<div class="cols">
<div>

| อาการ | ลองทำ |
|---|---|
| IP เครื่องนี้ = `127.0.0.1` | ยังไม่แชร์ ทำกิจกรรม 4 (2/3) |
| ค้าง SIM | 5 บรรทัดยังเก่า, Scene ไม่แชร์ หรือ Wi-Fi คนละวง |
| แตะส่งสถานะแล้วหลุด | จับคู่เป็นผู้อ่านอย่างเดียว หรือไม่ติ๊กหัวข้อ ให้จับคู่ใหม่ |
| เปลี่ยนระบบแล้วบอร์ดเงียบ | คำนำหน้าหัวข้อเปลี่ยน เปิดตัวอย่างของระบบใหม่ แล้วทำงานรวมข้อ 7–10 |
| Dev Kit: **เชื่อมต่อไม่ได้** หลังย้ายระบบ | จับคู่บอร์ดใหม่ · แค่เปิดดูระบบอื่นแล้วกลับ: กด Run อีกครั้ง |
| สองบอร์ดผลัดกันหลุด | ชื่อซ้ำ จับคู่คนละชื่อ บอร์ดไม่จับคู่: แก้ `CLIENT` |
| `AttributeError` คำว่า pair | อัปเดตแพ็กเกจ BENTO หรือเฟิร์มแวร์ |

</div>
<div class="c40">
<div class="shot"><img src="img/guide/w6_locked.webp" alt="Scene ที่แชร์แบบเฉพาะที่จับคู่ ที่อยู่ถูกปิดทับ" style="max-height:250px"></div>
<div class="credit">ภาพจาก BENTO Scene แชร์แบบเฉพาะที่จับคู่แล้ว ช่อง IP ไม่ใช่ 127.0.0.1</div>
<div class="warn">อย่าใส่ IP ที่ไม่มีอยู่จริงในบอร์ด บอร์ดอาจค้างนานตอนต่อ MQTT ปล่อย <code>SCENE_IP = ""</code> ไว้จนกว่า Scene จะแชร์</div>
</div>
</div>

---

<!-- dense-ok: หน้าคลิปสร้างจาก tools/add_clips.py การ์ดหัวข้อ 4 ใบชุดเดียว -->
<!-- clip:begin -->
<!-- nopic-ok: หน้าคลิปประจำสัปดาห์สร้างจากเครื่องมือเป็นการ์ดหัวข้อ ไม่มีหน้าจอของบอร์ดหรือ Scene -->
## คลิปประจำสัปดาห์ที่ 9: คลิปความรู้

<div class="clip"><b>โค้ชสุ่มให้คุณ 1 หัวข้อจากการ์ดข้างล่าง</b> ทำคลิป ยาวไม่เกิน 2:00 นาที แนะนำแนวตั้ง 9:16 (แนวนอนก็ได้) อธิบายให้เพื่อนเข้าใจ แล้วส่งที่ space.bentoedge.com ส่งก่อนคาบ 10 หัวข้อหนึ่งมีคนได้ 3–4 คนรวมคุณ จึงต้องยกตัวอย่างจากหน้างานของตัวเอง คลิปจะได้ไม่ซ้ำกัน</div>

<div class="cards clipcards anim-in">
<div class="card" style="background:#124e78"><b>a1 หน้างานจำลอง: ทำไมต้องลองกับ Scene ก่อนหน้างานจริง</b>หน้างานจำลองต่างจากหน้างานจริงตรงไหน ลองอะไรได้ที่หน้างานจริงลองไม่ได้ และอะไรที่หน้างานจำลองยังบอกไม่ได้<span class="where">อ่านที่ สไลด์ "วันนี้ทำอะไร: เล่นหน้างานใน Scene อธิบาย 3 โหมด แล้วต่อจอเข้า Scene"</span></div>
<div class="card" style="background:#6a1b9a"><b>a2 ใครต่อ Scene ได้บ้าง: เครื่องนี้เท่านั้น กับ แชร์เฉพาะที่จับคู่</b>สองสภาพนี้ต่างกันอย่างไร รหัสลับของเจ้าของใช้ทำอะไร และบทเรียนที่ 0 บอกอะไรเรื่องระบบที่ทำงานได้แต่ยังไม่ได้ล็อก<span class="where">อ่านที่ สไลด์ "ทวนจากคาบก่อน: 6 เรื่องที่วันนี้ใช้ต่อ" และ "กิจกรรม 4 (2/3) โหมด 2 บอร์ดจริงใน Wi-Fi เดียวกัน: แชร์ Scene ด้วยรหัสลับ"</span></div>
<div class="card" style="background:#00695c"><b>a3 การจับคู่บอร์ด: รหัสใช้ครั้งเดียว บทบาท และหัวข้อที่สั่งได้</b>ทำไมรหัสจับคู่ใช้ได้ครั้งเดียว บทบาทของบอร์ดกำหนดอะไร และตัวอย่างรู้เองได้อย่างไรว่าจับคู่แล้วหรือยัง<span class="where">อ่านที่ สไลด์ "การ์ดจับคู่ reTerminal: ใช้ซ้ำทุกคาบ" และ "หัวใจของโค้ด: ตัวอย่างรู้เองว่าจับคู่แล้วหรือยัง"</span></div>
<div class="card" style="background:#bf360c"><b>a4 ภารกิจ: Scene ตรวจงานให้อย่างไร</b>ข้อแบบ "ภายใน … วินาที หลัง …" กับ "ต้องไม่เกิด" ต่างกันอย่างไร ทำไมต้องเดินที่ความเร็วที่ภารกิจเขียนไว้ (ปุ่ม ใช้ ×N) และภารกิจไม่ผ่านบอกอะไรเราได้บ้าง<span class="where">อ่านที่ สไลด์ "ภารกิจ คือโจทย์ภาคปฏิบัติที่ Scene ตรวจให้"</span></div>
</div>

<div class="tip"><b>เล่า 3 เรื่อง</b> ① มันคืออะไร ② มีประโยชน์อย่างไร ③ เทคนิคง่าย ๆ ที่ช่วยให้เข้าใจ เช่น เปรียบเทียบกับของใกล้ตัว<br>ห้ามมีรหัส Wi-Fi รหัสผ่าน หรือข้อมูลส่วนตัวของคนอื่น <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/clips/README_th.md" target="_blank">อ่านกติกาเต็ม</a></div>

---

<!-- clip:end -->

## การบ้าน: ดูวิดีโอ 3 เรื่อง แล้วตอบเรื่องละ 1 ข้อ

<div class="hw3">
<!-- video:CeTfBwwy4p4 -->
<div class="vid">
<iframe width="208" height="117" src="https://www.youtube.com/embed/CeTfBwwy4p4" title="Digital Twins vs. Simulations – What’s the Difference?" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>Digital Twins vs. Simulations – What’s the Difference?</b> ช่อง IMAGINiT Technologies ราว 2 นาที <a href="https://www.youtube.com/watch?v=CeTfBwwy4p4" target="_blank" rel="noopener">youtube.com/watch?v=CeTfBwwy4p4</a></p>
<p><b>ดูแล้วตอบ:</b> ทำไมเราควรลองเหตุขัดข้องในหน้างานจำลองก่อน แทนที่จะลองกับเครื่องจริง</p>
</div>
</div>
<!-- /video:CeTfBwwy4p4 -->
<!-- video:2hnoGo27uf8 -->
<div class="vid">
<iframe width="208" height="117" src="https://www.youtube.com/embed/2hnoGo27uf8" title="What is a Digital Twin?" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>What is a Digital Twin?</b> ช่อง IBM Technology ราว 7 นาที <a href="https://www.youtube.com/watch?v=2hnoGo27uf8" target="_blank" rel="noopener">youtube.com/watch?v=2hnoGo27uf8</a></p>
<p><b>ดูแล้วตอบ:</b> BENTO Scene ในคาบนี้ใกล้เคียง digital twin ตรงไหน และยังต่างจากของจริงตรงไหน</p>
</div>
</div>
<!-- /video:2hnoGo27uf8 -->
<!-- video:8vbf9MZMOCY -->
<div class="vid">
<iframe width="208" height="117" src="https://www.youtube.com/embed/8vbf9MZMOCY" title="Hardware in the Loop Testing" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>Hardware in the Loop Testing</b> ช่อง MATLAB ราว 4 นาที <a href="https://www.youtube.com/watch?v=8vbf9MZMOCY" target="_blank" rel="noopener">youtube.com/watch?v=8vbf9MZMOCY</a></p>
<p><b>ดูแล้วตอบ:</b> ตอนส่งคำสั่งให้ปั๊มใน Scene เราจะเช็กอย่างไรว่าเครื่องทำตามจริง ไม่ใช่แค่ส่งออกไปแล้ว</p>
</div>
</div>
<!-- /video:8vbf9MZMOCY -->
</div>

<div class="dt" style="font-size:.66em"><b>Design Thinking: Empathize อีกรอบ จากมุมของหน้างาน</b> ใบงาน <code>design-thinking/dt-1-empathize_th.md</code> เลือกคนหน้างาน 1 บทบาท ตอนเล่นเหตุขัดข้องถามแทนเขาว่ารู้ตัวจากอะไร ต้องเดินไปไหน ต้องบอกใครต่อ เติม Empathy Map อีกชุด แล้วเขียนปัญหา MVP ใหม่ 1 ประโยค (ใบงานข้อ 5)</div>

<!-- nopic-ok: การบ้านเป็นวิดีโอ YouTube ที่ฝังไว้ ไม่ใช่ภาพจากบอร์ดหรือ Scene -->

---

## สรุปท้ายคาบ (5 นาที)

<div class="tip" style="font-family:monospace">s09 | กิจกรรม _/5 | มั่นใจ _/5 | สาย ____ ระบบ ____ | ติด: ________ | คาบหน้าจะลอง: ________</div>

<div class="cols">
<div>

**วันนี้ได้อะไร**

<div class="anim-in">
<p>Scene เป็นหน้างานจำลองที่กดให้เสียได้</p>
<p>การ์ดที่ยังไม่ผูกบอร์ดแสดงค่าที่ Scene จำลอง ค่าที่บอร์ดเห็นจริงดูจาก<b>ข้อความ MQTT</b> และช่องที่มา</p>
<p>ภารกิจคือเกณฑ์ผ่านที่เขียนไว้ล่วงหน้า</p>
<p>สามโหมดต่างกันที่ค่า <code>BROKER</code>: <code>127.0.0.1</code> IP ของโน้ตบุ๊กใน Wi-Fi หรือโบรกเกอร์กลาง</p>
<p>จอที่ลูกค้าจ่ายเงินให้: ปกติสีเทา เตือนด้วยรูปทรงคู่สี และแบ่งระดับ</p>
</div>

</div>
<div class="c45">

**คาบหน้า (คาบ 10)**

ภารกิจระดับกลางของสายตัวเอง แผงรีจิสเตอร์ PLC และปรับ Smart HMI ใน HMI Studio ตามมาตรฐาน 13 ข้อ

<div class="tip">ก่อนปิดเครื่อง: ถ้า Scene ยังแชร์อยู่ ให้ <b>เลิกแชร์</b> ตามหน้ากิจกรรม 4 (2/3) ก่อนคาบหน้า: ทำหน้า "การบ้าน" และเปิดแท็บภารกิจของระบบตัวเอง อ่านชื่อภารกิจและบรรทัด เริ่มด้วย … ให้ครบทุกข้อ</div>

<div class="coach"><b>เรื่องจากหน้างาน</b> โค้ชเล่า 1 เรื่องจริงที่จอเตือนด้วยสีอย่างเดียวแล้วคนมองไม่เห็น</div>

</div>
</div>

<!-- nopic-ok: สรุปท้ายคาบเป็นแบบฟอร์มที่ผู้เรียนเขียนเอง ไม่มีหน้าจอ -->
