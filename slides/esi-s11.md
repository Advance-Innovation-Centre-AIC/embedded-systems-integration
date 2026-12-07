---
marp: true
theme: default
paginate: true
transition: fade
header: "[หน้าหลักคอร์ส](../index.html#s11)"
title: "คาบที่ 11 เอา IoT App เข้า Scene: Embedded Systems Integration"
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

![bg right:44% vertical contain](img/ex/hmi-datacenter-scene-mid.webp)
![bg contain](img/guide/rb_eva_local_03.webp)

# คาบ 11 รวมทีมในสนาม: IoT App ของฉันเข้า Scene

## Eva Kit + reTerminal + BENTO Scene → ต้นแบบ v0

> **ตั้งชื่อ topic ตามกติกาเดียวกันทุกบอร์ด ตั้งผิดตัวเดียว ข้อความหายเงียบ**

<span class="dev eva">Eva Kit</span> <span class="dev ret">reTerminal</span> <span class="dev scene">BENTO Scene</span>

Embedded Systems Integration · คาบ 11 / 15

---

<style scoped>section table{font-size:.66em} section td,section th{padding:2px 8px}</style>

## วันนี้เราจะได้อะไร

| ภาพ | วันนี้ทำอะไร | ใช้จริงที่ไหน |
|---|---|---|
| <img src="img/ex/aiot-s10-01-topic-design.webp" alt="จอต้นไม้ของ topic สีเขียว publish ได้ สีส้ม wildcard" style="height:40px;filter:none"> | **กิจกรรม 1 ตรวจชื่อ topic ให้ครบกติกา 7 ข้อ** · <code>aiot-s10-01-topic-design</code> และ <code>aiot-s10-02-payload-shape</code> (ไม่ต้องใช้บอร์ด) | ช่างตั้งชื่อ topic ผิดตัวเดียว ข้อมูลเซนเซอร์ก็เงียบหายโดยไม่มีใครรู้ |
| <img src="img/ex/aiot-s10-08-real-sensor-leaves-the-board.webp" alt="จอค่าจากลูกบิดของ Eva Kit ที่ส่งออกไปหาคนอื่น" style="height:40px;filter:none"> | **กิจกรรม 2 ส่งค่าลูกบิดของ Eva Kit เข้า Scene** · <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/examples/s11_eva_field_node.py" target="_blank"><code>s11_eva_field_node.py</code></a> (ยืมวิธีอ่านลูกบิดจาก <code>aiot-s10-08-real-sensor-leaves-the-board</code> มีบน Eva Kit เท่านั้น) | อุปกรณ์หน้างานส่งค่าไปจอห้องควบคุม เช่น ระดับน้ำในบ่อ |
| <img src="img/course/s10-f1-emu.webp" alt="BENTO Emulator บอร์ด reTerminal รัน hmi-machine-control-scene-mid ป้าย Eva ไม่ได้ส่ง ไม่มีลิงก์ และปุ่ม F1" style="height:40px;filter:none"> | **กิจกรรม 3 ดูค่าของ Eva Kit บนจอ reTerminal แล้วกด F1 รับทราบ** · <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/examples/s11_reterminal_eva_link.py" target="_blank"><code>s11_reterminal_eva_link.py</code></a> บน <code>hmi-machine-control-scene-mid</code> (ภาพ) หรือ <code>hmi-elder-care-scene-basic</code> · โค้ชสาธิตบน reTerminal ผู้เรียนลองบน Emulator | คนคุมเครื่องเห็นเตือนจากอุปกรณ์หน้างานบนจอเดียว แล้วกดรับทราบ |
| <img src="img/course/s10-pos-door-unchanged.webp" alt="แท็บภารกิจของ Scene ขึ้น Pass ภารกิจประตูตู้แช่เปิดค้าง" style="height:40px;filter:none"> | **กิจกรรม 4 ตรวจซ้ำด้วยภารกิจของ Scene หลังรวมระบบ** · ภารกิจ <code>fridge_door</code> ของ <code>hmi-pos-scene-basic</code> (รันเดี่ยวใน Emulator ผ่าน) | ร้านกาแฟรู้ว่าตู้แช่เปิดค้างก่อนนมเสีย และเพิ่มโค้ดใหม่แล้วของเดิมต้องไม่พัง |
| <img src="img/course/s06-ret-stale-plain.webp" alt="จอ reTerminal ป้ายขาด ข้อความข้อมูลขาด ไปดูที่หน้างาน (ตัวอย่างจากคาบ 7)" style="height:40px;filter:none"> | **งานรวม ทำให้จอบอกว่า Eva เงียบ ไม่ใช่ปกติ** · ภารกิจ <code>stale_gauge</code> (<code>hmi-environment-scene-mid</code>) และ <code>fail_safe_soil</code> (<code>hmi-farm-scene-mid</code>) ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 · <code>stale_not_normal</code> (<code>hmi-healthcare-scene-mid</code>) ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 (ตัว mid อ่านและรันใน Emulator เท่านั้น) | ทุ่นวัดน้ำท่วมหรือตู้เก็บยาที่หยุดส่งค่า ต้องขึ้น "ไม่มีข้อมูล" ห้ามขึ้น 0 หรือปกติ ส่วนดินเงียบต้องหยุดรดน้ำ |

<div class="timeline">
<div style="flex:20;background:#546e7a"><b>0:00</b>คลิปเพื่อน<br>สุ่มถามสด</div>
<div style="flex:30;background:#5e35b1"><b>0:20</b>โค้ชสาธิต<br>ครบวง</div>
<div style="flex:45;background:#1e88e5"><b>0:50</b>กิจกรรม 1–2<br>สัญญา · Eva</div>
<div style="flex:10;background:#ff9f1c"><b>1:35</b>พัก</div>
<div style="flex:30;background:#00897b"><b>1:45</b>กิจกรรม 3–4<br>reTerminal · ภารกิจ</div>
<div style="flex:20;background:#c62828"><b>2:15</b>งานรวม<br>v0</div>
<div style="flex:10;background:#f9a825"><b>2:35</b>DT</div>
<div style="flex:15;background:#37474f"><b>2:45</b>สรุป</div>
</div>

<div class="credit">ทำบน BENTO Emulator ได้ทุกขั้น · จอฐานบน reTerminal ลงเองได้ถ้ามีบอร์ด (ภาพจากบอร์ดจริงในกิจกรรม 3) · ขั้นที่ต่อ Scene และรับค่า Eva Kit บน reTerminal โค้ชสาธิต มีภาพสำรอง · Eva Kit ไม่มี Modbus (ใช้ MQTT) · ใบงาน sessions/s11-scene-integration/README.md</div>

---

## เริ่มตรงไหนดี เลือกประตูที่ถนัด

<div class="trio anim-in">
<figure><img src="img/ex/aiot-s10-08-real-sensor-leaves-the-board.webp" alt="จอ aiot-s10-08-real-sensor-leaves-the-board ค่าจริงจากโต๊ะนี้ออกไปหาคนอื่น"><figcaption style="font-size:.8em"><b>ลงมือก่อน</b> เปิด <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/examples/s11_eva_field_node.py" target="_blank"><code>examples/s11_eva_field_node.py</code></a> คัดลอกไปวางใน IDE แล้วกด <b>Run on Emulator</b> ป้าย SIM ค่าตามลูกบิด (ภาพนี้คือ <code>aiot-s10-08</code> ที่ไฟล์ของเรายืมวิธีอ่านลูกบิดมา)</figcaption></figure>
<figure><img src="img/guide/fnd_topic_tree_th.svg" alt="แผนผัง topic ของถังน้ำเล็ก" style="background:#fff"><figcaption style="font-size:.8em"><b>อ่านหลักก่อน</b> อ่านหน้า "กติกาชื่อ topic" หน้าเดียวพอ แล้วค่อยเริ่มกิจกรรม 1</figcaption></figure>
<figure><img src="img/ex/hmi-datacenter-scene-mid.webp" alt="จอศูนย์ข้อมูลห้องควบคุม"><figcaption style="font-size:.8em"><b>ดูตัวอย่างก่อน</b> ดูจอนี้แล้วบอกตัวเองว่ามันตอบคำถามอะไรให้คนหน้างาน วันนี้จอของเราจะมีค่าจาก Eva Kit เพิ่ม</figcaption></figure>
</div>

<div class="tip">ถ้ามีคนหรือเครื่องมือช่วยเขียนโค้ดให้: ก่อนส่ง ชี้ให้เพื่อนดูได้ว่า 3 บรรทัดที่สร้าง topic ส่ง และตอบคำสั่งอยู่ตรงไหน (หน้าโค้ดวันนี้ติดเลข ① ② ③ ไว้ให้แล้ว)</div>

<div class="no">ติดแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย</div>

---

## ทำไมย้ายเข้าหน้างานแล้วพัง: ข้อความหายแบบไม่มีใครเตือน

<div class="fig">
<svg viewBox="0 0 1100 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:330px" role="img" aria-label="ข้อความที่สะกดชื่อ topic ผิดในพื้นที่ของบอร์ดไปถึง broker แล้วหายเงียบ ส่วนข้อความที่ตั้งชื่อตามกติกาไปถึง Mobile App บนโน้ตบุ๊ก Scene">
<g fill="none" stroke-width="3" stroke-dasharray="7 6" stroke="#90a4ae"><path d="M230 90 H440"/><path d="M230 210 H440"/><path d="M660 210 H850"/><path d="M660 90 H780" stroke="#ef9a9a"/></g>
<rect x="20" y="40" width="210" height="220" rx="16" fill="#e3f2fd" stroke="#1e88e5" stroke-width="4"/><text x="125" y="140" font-size="21" font-weight="700" fill="#1565c0" text-anchor="middle">Eva Kit</text><text x="125" y="166" font-size="15" fill="#37474f" text-anchor="middle">IoT App คาบ 8</text>
<rect x="440" y="40" width="220" height="220" rx="16" fill="#ede7f6" stroke="#5e35b1" stroke-width="4"/><text x="550" y="130" font-size="21" font-weight="700" fill="#4527a0" text-anchor="middle">Scene</text><text x="550" y="156" font-size="15" fill="#37474f" text-anchor="middle">broker ของหน้างาน</text><text x="550" y="182" font-size="15" fill="#37474f" text-anchor="middle">คำนำหน้า elder/</text>
<rect x="850" y="150" width="230" height="110" rx="14" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/><text x="965" y="186" font-size="19" font-weight="700" fill="#e65100" text-anchor="middle">Mobile App</text><text x="965" y="210" font-size="12" font-family="monospace" fill="#37474f" text-anchor="middle">subscribe elder/dev/</text><text x="965" y="226" font-size="12" font-family="monospace" fill="#37474f" text-anchor="middle">eva-07/telemetry</text>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.800;0.810;0.970;0.980;1"/><text x="965" y="250" font-size="15" font-weight="700" fill="#2e7d32" text-anchor="middle">ได้รับแล้ว</text></g>
<g opacity="0"><animateMotion dur="8s" repeatCount="indefinite" path="M230 90 H440" keyPoints="0;0;1;1" keyTimes="0;0.040;0.220;1" calcMode="linear"/><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.035;0.045;0.220;0.230;1"/><rect x="-20" y="-14" width="40" height="28" rx="4" fill="#fff" stroke="#c62828" stroke-width="3"/><path d="M-20 -14 L0 2 L20 -14" fill="none" stroke="#c62828" stroke-width="3"/><text y="-22" font-size="13" font-family="monospace" fill="#c62828" text-anchor="middle">elder/dev/eva-07/telemtry</text></g>
<g opacity="0"><animateMotion dur="8s" repeatCount="indefinite" path="M660 90 H780" keyPoints="0;0;1;1" keyTimes="0;0.260;0.400;1" calcMode="linear"/><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.255;0.265;0.400;0.410;1"/><rect x="-20" y="-14" width="40" height="28" rx="4" fill="#fff" stroke="#c62828" stroke-width="3"/><path d="M-20 -14 L0 2 L20 -14" fill="none" stroke="#c62828" stroke-width="3"/></g>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.400;0.410;0.550;0.560;1"/><text x="800" y="80" font-size="17" font-weight="700" fill="#c62828">ไม่มีใคร subscribe</text><text x="800" y="104" font-size="15" fill="#c62828">ข้อความหายเงียบ ไม่มีใครเตือน</text></g>
<g opacity="0"><animateMotion dur="8s" repeatCount="indefinite" path="M230 210 H440" keyPoints="0;0;1;1" keyTimes="0;0.520;0.660;1" calcMode="linear"/><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.515;0.525;0.660;0.670;1"/><rect x="-20" y="-14" width="40" height="28" rx="4" fill="#fff" stroke="#2e7d32" stroke-width="3"/><path d="M-20 -14 L0 2 L20 -14" fill="none" stroke="#2e7d32" stroke-width="3"/><text y="-22" font-size="13" font-family="monospace" fill="#2e7d32" text-anchor="middle">elder/dev/eva-07/telemetry</text></g>
<g opacity="0"><animateMotion dur="8s" repeatCount="indefinite" path="M660 210 H850" keyPoints="0;0;1;1" keyTimes="0;0.680;0.800;1" calcMode="linear"/><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.675;0.685;0.800;0.810;1"/><rect x="-20" y="-14" width="40" height="28" rx="4" fill="#fff" stroke="#2e7d32" stroke-width="3"/><path d="M-20 -14 L0 2 L20 -14" fill="none" stroke="#2e7d32" stroke-width="3"/></g>
</svg>
</div>

<div class="cols">
<div>

ที่ `broker.bentoedge.com` เราส่งได้เฉพาะใต้ `bento/<ชื่อผู้ใช้>/` ของบัญชีตัวเอง ใต้นั้นตั้งชื่อเองได้ หน้างานจริงใน Scene ให้บอร์ดที่จับคู่ส่งได้เฉพาะใน**พื้นที่ของตัวเอง** `elder/dev/eva-07/…` ส่งนอกพื้นที่ถูกตัดทันที แต่สะกดผิดในพื้นที่ตัวเอง ไม่มีใครเตือน

</div>
<div class="c40">
<div class="think"><b>ทายก่อน:</b> reTerminal ส่ง <code>elder/dev/eva-07/cmd</code> ซึ่งเป็นพื้นที่ของ Eva Kit จะเกิดอะไร? <span style="color:#78909c">(ตอบ: ถูกตัดการเชื่อมต่อทันที)</span></div>
</div>
</div>

<div class="credit">คู่มือ BENTO Scene ส่วนที่ 2 "ต่อบอร์ดจริงครั้งแรก" ขั้นที่ 5</div>

---

## ต้นแบบ v0 หน้าตาแบบนี้

<div class="fig">
<svg viewBox="0 0 1100 400" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:420px" role="img" aria-label="ต้นแบบ v0: ทุกข้อความผ่านโน้ตบุ๊ก Scene Eva Kit ส่ง telemetry ถึง Mobile App แอปส่งสำเนาต่อให้ reTerminal ที่ in/eva reTerminal ส่งคำสั่งที่ out/cmd แอปส่งต่อเป็น cmd ของ Eva Kit Eva Kit ตอบ ack แอปส่งต่อที่ in/ack reTerminal รายงาน gateway/status ให้ Scene และอ่าน PLC">
<g fill="none" stroke-width="3" stroke-dasharray="7 6"><path d="M418 100 H270" stroke="#90a4ae"/><path d="M270 128 H418" stroke="#90a4ae"/><path d="M418 180 H270" stroke="#ffb74d"/><path d="M418 213 H270" stroke="#ffb74d"/><path d="M270 246 H418" stroke="#ffb74d"/><path d="M270 312 H418" stroke="#b39ddb"/><path d="M830 180 H682" stroke="#90a4ae"/><path d="M682 213 H830" stroke="#90a4ae"/><path d="M830 246 H682" stroke="#90a4ae"/></g>
<rect x="20" y="76" width="250" height="276" rx="16" fill="#e0f2f1" stroke="#00897b" stroke-width="4"/><text x="145" y="180" font-size="22" font-weight="700" fill="#00695c" text-anchor="middle">reTerminal</text><text x="145" y="206" font-size="15" fill="#37474f" text-anchor="middle">จอหน้างาน</text><text x="145" y="250" font-size="15" fill="#37474f" text-anchor="middle">รวมค่า ให้คนสั่ง</text><text x="145" y="274" font-size="15" fill="#37474f" text-anchor="middle">รายงาน Scene</text>
<rect x="400" y="16" width="300" height="372" rx="16" fill="#ede7f6" stroke="#5e35b1" stroke-width="4"/><text x="550" y="46" font-size="20" font-weight="700" fill="#4527a0" text-anchor="middle">โน้ตบุ๊ก BENTO Scene</text><text x="550" y="72" font-size="14" fill="#37474f" text-anchor="middle">หน้างาน + กรรมการ</text>
<rect x="418" y="86" width="264" height="56" rx="10" fill="#fff" stroke="#7e57c2" stroke-width="2"/><text x="550" y="120" font-size="16" font-weight="700" fill="#4527a0" text-anchor="middle">broker · ภารกิจ</text>
<rect x="418" y="158" width="264" height="110" rx="10" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/><text x="550" y="194" font-size="17" font-weight="700" fill="#e65100" text-anchor="middle">Mobile App ส่งต่อ</text><text x="550" y="222" font-size="14" fill="#37474f" text-anchor="middle">ค่าและคำตอบของ Eva → reTerminal</text><text x="550" y="246" font-size="14" fill="#37474f" text-anchor="middle">คำสั่งของ reTerminal → Eva</text>
<rect x="418" y="284" width="264" height="56" rx="10" fill="#fff" stroke="#7e57c2" stroke-width="2"/><text x="550" y="318" font-size="16" font-weight="700" fill="#4527a0" text-anchor="middle">PLC · Modbus TCP</text><text x="550" y="370" font-size="14" font-weight="700" fill="#e65100" text-anchor="middle">ปิดหน้าแอป = reTerminal ไม่เห็น Eva</text>
<rect x="830" y="120" width="250" height="170" rx="16" fill="#e3f2fd" stroke="#1e88e5" stroke-width="4"/><text x="955" y="160" font-size="22" font-weight="700" fill="#1565c0" text-anchor="middle">Eva Kit</text><text x="955" y="186" font-size="15" fill="#37474f" text-anchor="middle">อุปกรณ์หน้างาน</text><text x="955" y="240" font-size="15" fill="#37474f" text-anchor="middle">วัดค่า ตัดสินเอง</text><text x="955" y="264" font-size="15" fill="#37474f" text-anchor="middle">ตอบทุกคำสั่ง</text>
<g font-size="13" font-family="monospace" text-anchor="middle"><text x="335" y="94" fill="#e65100">หัวข้อของระบบ</text><text x="335" y="122" fill="#e65100">gateway/status</text><text x="335" y="174" fill="#ef6c00">…/in/eva</text><text x="335" y="207" fill="#ef6c00">…/in/ack</text><text x="335" y="240" fill="#ef6c00">…/out/cmd</text><text x="335" y="306" fill="#5e35b1">Modbus</text><text x="756" y="174" fill="#1565c0">…/telemetry</text><text x="756" y="207" fill="#1565c0">…/cmd</text><text x="756" y="240" fill="#1565c0">…/ack</text></g>
<g opacity="0"><animateMotion dur="10s" repeatCount="indefinite" path="M418 100 H270" keyPoints="0;0;1;1" keyTimes="0;0.030;0.120;1" calcMode="linear"/><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.025;0.035;0.120;0.130;1"/><rect x="-20" y="-14" width="40" height="28" rx="4" fill="#fff" stroke="#ef6c00" stroke-width="3"/><path d="M-20 -14 L0 2 L20 -14" fill="none" stroke="#ef6c00" stroke-width="3"/></g>
<g opacity="0"><animateMotion dur="10s" repeatCount="indefinite" path="M830 180 H682" keyPoints="0;0;1;1" keyTimes="0;0.060;0.160;1" calcMode="linear"/><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.055;0.065;0.160;0.170;1"/><rect x="-20" y="-14" width="40" height="28" rx="4" fill="#fff" stroke="#1565c0" stroke-width="3"/><path d="M-20 -14 L0 2 L20 -14" fill="none" stroke="#1565c0" stroke-width="3"/></g>
<g opacity="0"><animateMotion dur="10s" repeatCount="indefinite" path="M418 180 H270" keyPoints="0;0;1;1" keyTimes="0;0.180;0.270;1" calcMode="linear"/><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.175;0.185;0.270;0.280;1"/><rect x="-20" y="-14" width="40" height="28" rx="4" fill="#fff" stroke="#1565c0" stroke-width="3"/><path d="M-20 -14 L0 2 L20 -14" fill="none" stroke="#1565c0" stroke-width="3"/></g>
<g opacity="0"><animateMotion dur="10s" repeatCount="indefinite" path="M270 312 H418" keyPoints="0;0;1;1" keyTimes="0;0.290;0.350;1" calcMode="linear"/><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.285;0.295;0.350;0.360;1"/><circle r="9" fill="#7e57c2"/></g>
<g opacity="0"><animateMotion dur="10s" repeatCount="indefinite" path="M418 312 H270" keyPoints="0;0;1;1" keyTimes="0;0.360;0.420;1" calcMode="linear"/><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.355;0.365;0.420;0.430;1"/><circle r="9" fill="#b39ddb"/></g>
<g opacity="0"><animateMotion dur="10s" repeatCount="indefinite" path="M270 246 H418" keyPoints="0;0;1;1" keyTimes="0;0.450;0.540;1" calcMode="linear"/><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.445;0.455;0.540;0.550;1"/><rect x="-20" y="-14" width="40" height="28" rx="4" fill="#fff" stroke="#1565c0" stroke-width="3"/><path d="M-20 -14 L0 2 L20 -14" fill="none" stroke="#1565c0" stroke-width="3"/></g>
<g opacity="0"><animateMotion dur="10s" repeatCount="indefinite" path="M682 213 H830" keyPoints="0;0;1;1" keyTimes="0;0.560;0.640;1" calcMode="linear"/><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.555;0.565;0.640;0.650;1"/><rect x="-20" y="-14" width="40" height="28" rx="4" fill="#fff" stroke="#1565c0" stroke-width="3"/><path d="M-20 -14 L0 2 L20 -14" fill="none" stroke="#1565c0" stroke-width="3"/><text y="-22" font-size="13" font-family="monospace" fill="#1565c0" text-anchor="middle">{"cmd":"ack","id":5}</text></g>
<g opacity="0"><animateMotion dur="10s" repeatCount="indefinite" path="M830 246 H682" keyPoints="0;0;1;1" keyTimes="0;0.670;0.750;1" calcMode="linear"/><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.665;0.675;0.750;0.760;1"/><rect x="-20" y="-14" width="40" height="28" rx="4" fill="#fff" stroke="#2e7d32" stroke-width="3"/><path d="M-20 -14 L0 2 L20 -14" fill="none" stroke="#2e7d32" stroke-width="3"/><text y="30" font-size="13" font-family="monospace" fill="#2e7d32" text-anchor="middle">{"id":5,"ok":1}</text></g>
<g opacity="0"><animateMotion dur="10s" repeatCount="indefinite" path="M418 213 H270" keyPoints="0;0;1;1" keyTimes="0;0.780;0.860;1" calcMode="linear"/><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.775;0.785;0.860;0.870;1"/><rect x="-20" y="-14" width="40" height="28" rx="4" fill="#fff" stroke="#2e7d32" stroke-width="3"/><path d="M-20 -14 L0 2 L20 -14" fill="none" stroke="#2e7d32" stroke-width="3"/></g>
<g opacity="0"><animateMotion dur="10s" repeatCount="indefinite" path="M270 128 H418" keyPoints="0;0;1;1" keyTimes="0;0.890;0.970;1" calcMode="linear"/><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.885;0.895;0.970;0.980;1"/><rect x="-20" y="-14" width="40" height="28" rx="4" fill="#fff" stroke="#ef6c00" stroke-width="3"/><path d="M-20 -14 L0 2 L20 -14" fill="none" stroke="#ef6c00" stroke-width="3"/></g>
</svg>
</div>

<span class="dev eva">Eva Kit</span> วัดและตัดสินเอง · <span class="dev ret">reTerminal</span> รวมค่า ให้คนสั่ง รายงาน Scene · <span class="dev scene">Scene</span> เป็นหน้างานและกรรมการ · <span class="dev app">App</span> บนโน้ตบุ๊ก Scene ส่งต่อระหว่างสองบอร์ด

<div class="credit">สัญญาหัวข้อ v0 จากใบงานข้อ 4.1</div>

---

<!-- _class: sec -->

<div class="when">0:20 – 0:50 · โค้ชสาธิตครบวง + ลองเล่น</div>

# ปูพื้นก่อนลงมือ: กติกาของหน้างาน

<div class="anim-in">
<table class="prep" style="width:100%;table-layout:fixed;border-collapse:collapse;font-size:.68em;line-height:1.3;color:#fff">
<thead><tr><th style="width:17%">ภาพ</th><th style="width:27%">โค้ชทำ (1 นาที)</th><th style="width:29%">ผู้เรียนลอง (3 นาที)</th><th style="width:27%">ได้อะไร</th></tr></thead>
<tbody>
<tr><td><b>1 กติกาชื่อ topic</b></td><td>ชี้แผนผัง topic ของถังน้ำเล็ก ถามห้องว่า <code>tiny/Tank</code> กับ <code>tiny/tank</code> ต่างกันไหม</td><td>เปิดแผงช่าง กดปุ่มสองขีดให้รายการนิ่ง อ่านคอลัมน์หัวข้อ แล้วหาแถว <code>tiny/device/vb1/ai</code></td><td>ตั้งชื่อ topic ตรงกติกาได้ ไม่เสียเวลาหาว่าทำไมต่อได้แต่ไม่ได้ข้อความ</td></tr>
<tr><td><b>2 client id ห้ามซ้ำ</b></td><td>ชี้บรรทัด <code>CLIENT</code> ใน <code>s11_eva_field_node.py</code> ถามห้องว่าสองบอร์ดใช้ id เดียวกันจะเกิดอะไร</td><td>เปิด <code>aiot-s10-07-disconnect-frees-id</code> รันใน Emulator อ่านห้าบรรทัดบนจอ ดูว่าชื่อว่างเมื่อไร</td><td>ตั้ง client id ไม่ให้ซ้ำ และบอกลาก่อนออก จึงต่อกลับด้วยชื่อเดิมได้ ไม่ผลัดกันหลุด</td></tr>
<tr><td><b>3 สิทธิ์ตอนจับคู่</b></td><td>ชี้ฟอร์ม <b>จับคู่บอร์ด</b> ถามห้องว่า reTerminal กับ Eva Kit ส่งได้ที่หัวข้อไหนบ้าง</td><td>ดูภาพฟอร์ม แล้วตอบว่าผู้ควบคุมต้องติ๊กหัวข้อไหน และ Eva Kit ส่งใน <code>dev/eva-07/</code> ต้องติ๊กไหม</td><td>ตั้งสิทธิ์ตอนจับคู่ให้พอดี ไม่ถูก Scene ตัดการเชื่อมต่อทันที</td></tr>
<tr><td><b>4 Modbus + subscribe</b></td><td>รัน <code>s11_eva_field_node.py</code> บน Eva Kit คู่ reTerminal หมุนลูกบิดให้เตือน กด F1 รับทราบ ชี้ข้อความวิ่งในแผงข้อความ</td><td>อ่านโค้ด subscribe แล้วตอบว่าทำไมใช้หัวข้อเต็ม ไม่ใช้ wildcard และทำไม Eva Kit อ่าน PLC ไม่ได้</td><td>เขียนโค้ดรับคำสั่งโดยไม่หลงฟังข้อความที่ตัวเองส่ง และรู้ว่า PLC ให้ reTerminal เป็นคนอ่าน</td></tr>
</tbody></table>
<p style="font-size:.8em;margin-top:.5em">รวมราว 16 นาที · วิดีโอ MQTT 3 เรื่อง ดูเป็นการบ้าน</p>
</div>

---

## กติกาชื่อ topic (ข้อ 1–3)

<div class="cols">
<div class="c40">
<div class="fig"><img src="img/guide/fnd_topic_tree_th.svg" alt="แผนผัง topic ของถังน้ำเล็ก tiny/ แตกเป็น tank pump vib security online" style="background:#fff;max-height:380px;width:100%;object-fit:contain"></div>
<div class="credit">คู่มือ BENTO Scene พื้นฐานที่ 1 · อ่านจากซ้ายไปขวา</div>
</div>
<div>

| # | กติกา | ถูก | ผิด |
|---|---|---|---|
| 1 | ขึ้นต้นด้วย `PREFIX` (มี `/` ปิดท้าย) | `elder/dev/eva-07/telemetry` | `bento/team07/telemetry` |
| 2 | `<PREFIX>sys/` สงวนให้ Scene | `elder/dev/eva-07/ack` | `elder/sys/eva-07/ack` |
| 3 | พิมพ์เล็ก ตัวเลข `_` · topic ≤ 127 B · ข้อความถึงบอร์ด ≤ 255 B | `do_mgl` | `DO mg/L` |

<div class="warn"><code>tiny/Tank</code> กับ <code>tiny/tank</code> คือคนละ topic ต่อได้ปกติ แต่<b>ไม่ได้ข้อความเลย</b> · ตอน publish ใช้ wildcard ไม่ได้</div>

</div>
</div>

<div class="credit">คู่มือฯ ส่วนที่ 1 กติกาของชื่อ topic · ส่วนที่ 2 "ติดตั้งและเปิดครั้งแรก"</div>

---

## ลองเล่น: อ่านรูปชื่อ topic จากแผงข้อความจริง

<div class="play">
<div>
<div style="overflow:hidden;width:589px;height:308px;border-radius:10px;border:1px solid #cfd8dc"><img src="img/guide/mission_tab_running.webp" alt="แผงข้อความ MQTT แถว tiny/tank tiny/pump/state และ tiny/device/vb1/ai" style="display:block;max-width:none;width:1080px;margin:-574px 0 0 -13px;filter:none"></div>
<div class="credit">ภาพจาก BENTO Scene (ขยายจากแผงข้อความ MQTT ของถังน้ำเล็ก)</div>
</div>
<div>
<ol class="steps">
<li><span>ใน Scene กด <b>เปลี่ยนระบบ</b> แล้วเลือก <b>ถังน้ำเล็ก</b></span></li>
<li><span>ดูแผง <b>ต่อบอร์ด</b> ทางซ้าย อ่านบรรทัด <code>PREFIX</code> (คำนำหน้าหัวข้อ)</span></li>
<li><span>กด <b>แผงช่าง</b> (รูปประแจ) ที่แถบบน แผงข้อความ MQTT ขึ้นล่างซ้าย (ปิดอยู่ตอนเปิดครั้งแรก)</span></li>
<li><span>ที่หัวแผงข้อความ กด<b>ปุ่มสองขีด</b> ให้รายการหยุดนิ่ง แล้วไล่อ่านคอลัมน์หัวข้อ</span></li>
<li><span>หาแถว <code>tiny/device/vb1/ai/…</code> (ผล AI ของบอร์ด)</span></li>
<li><span>เทียบกับ topic ใน IoT App คาบ 8 ของเรา</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ทุกแถวขึ้นต้นด้วยคำนำหน้าเดียวกัน · ผล AI อยู่ที่ <code>device/</code> ซึ่ง Scene ฟังที่นั่นที่เดียว ส่วนค่าอื่นของบอร์ดในสัญญา v0 อยู่ในพื้นที่ <code>dev/&lt;ชื่อบอร์ด&gt;/</code></div>
</div>
</div>

---

## client id ไม่เกิน 23 ไบต์ และห้ามซ้ำกับบอร์ดอื่น (ข้อ 4)

<div class="fig">
<svg viewBox="0 0 1100 250" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:270px" role="img" aria-label="client id สามแบบ 12 ไบต์ 22 ไบต์ ผ่าน 28 ไบต์ เกินเพดาน 23 ไบต์">
<path d="M882 14 V236" stroke="#c62828" stroke-width="3" stroke-dasharray="8 6"/><text x="882" y="248" font-size="15" font-weight="700" fill="#c62828" text-anchor="middle">เพดาน 23 ไบต์</text>
<text x="318" y="59" font-size="16" font-family="monospace" fill="#263238" text-anchor="end">elder-eva-07</text>
<rect x="330" y="38" width="552" height="32" rx="6" fill="#eceff1"/>
<g transform="translate(330 0)"><g><animateTransform attributeName="transform" type="scale" dur="6s" repeatCount="indefinite" values="0 1;1 1;1 1" keyTimes="0;0.45;1"/><rect x="0" y="38" width="288" height="32" rx="6" fill="#2e7d32"/></g></g>
<g opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.450;0.460;0.980;0.990;1"/><text x="894" y="60" font-size="17" font-weight="700" fill="#2e7d32">12 ผ่าน</text></g>
<text x="318" y="125" font-size="16" font-family="monospace" fill="#263238" text-anchor="end">medical_devices-eva-07</text>
<rect x="330" y="104" width="552" height="32" rx="6" fill="#eceff1"/>
<g transform="translate(330 0)"><g><animateTransform attributeName="transform" type="scale" dur="6s" repeatCount="indefinite" values="0 1;1 1;1 1" keyTimes="0;0.45;1"/><rect x="0" y="104" width="528" height="32" rx="6" fill="#2e7d32"/></g></g>
<g opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.450;0.460;0.980;0.990;1"/><text x="894" y="126" font-size="17" font-weight="700" fill="#2e7d32">22 ผ่าน</text></g>
<text x="318" y="191" font-size="16" font-family="monospace" fill="#263238" text-anchor="end">medical_devices-eva-board-07</text>
<rect x="330" y="170" width="552" height="32" rx="6" fill="#eceff1"/>
<g transform="translate(330 0)"><g><animateTransform attributeName="transform" type="scale" dur="6s" repeatCount="indefinite" values="0 1;1 1;1 1" keyTimes="0;0.45;1"/><rect x="0" y="170" width="672" height="32" rx="6" fill="#c62828"/></g></g>
<g opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.450;0.460;0.980;0.990;1"/><text x="1012" y="192" font-size="17" font-weight="700" fill="#c62828">28 เกิน</text></g>
</svg>
</div>

```python
DEVICE = "eva-07"                     # เลขโต๊ะ ไม่ใช้ชื่อจริงหรือรหัสประจำตัว
CLIENT = PREFIX[:-1] + "-" + DEVICE   # ใช้ตอนยังไม่จับคู่เท่านั้น: "elder-eva-07"
link_id = None if mqtt.paired() else CLIENT   # จับคู่แล้ว None = ใช้ชื่อที่จับคู่ "eva-07"
```

จับคู่แล้ว **client id ต้องเท่ากับชื่อที่จับคู่** ไม่อย่างนั้น Scene ไม่ให้เข้า · ใช้ได้ A-Z a-z 0-9 `_` `-` · สองตัวใช้ id เดียวกัน ตัวเก่าถูกเตะออก **ผลัดกันหลุดทั้งคาบ**

<div class="credit"><a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/examples/s11_eva_field_node.py" target="_blank">examples/s11_eva_field_node.py</a> · คู่มือฯ ส่วนที่ 3 บทที่ 7 ต่อบอร์ด</div>

---

## ลองเล่น: ชื่อเดิมกลับมาใช้ได้เมื่อบอกลาก่อนออก

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-s10-07-disconnect-frees-id.webp" alt="จอ aiot-s10-07 ออกกลางคันแล้วกลับมาใหม่ ห้าขั้น และ client id ว่างทันทีที่ส่งบอกลา"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=aiot-s10-07-disconnect-frees-id" target="_blank">aiot-s10-07-disconnect-frees-id</a></div>
</div>
<div>
<ol class="steps">
<li><span>ใน BENTO IDE กด <b>Examples</b> แล้วค้น <a href="https://ide.bentoedge.com/?example=aiot-s10-07-disconnect-frees-id" target="_blank"><code>aiot-s10-07-disconnect-frees-id</code></a> (หรือกดลิงก์นี้)</span></li>
<li><span>กด <b>Open in Python</b></span></li>
<li><span>กด <b>Run on Emulator</b></span></li>
<li><span>อ่านห้าบรรทัดบนจอ: ต่อ ส่ง ตัด ต่อกลับชื่อเดิม ส่งหลังตัด</span></li>
<li><span>อ่านบรรทัดล่าง ชื่อว่างเมื่อไร</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> "ชื่อ … ว่างทันทีหลังบอกลา" (<code>disconnect()</code>) แล้วต่อกลับด้วยชื่อเดิมได้ · ไม่ต้องตั้งชื่อใหม่ทุกครั้ง</div>
<div class="tip">ในไฟล์ของเรา <code>make_topics()</code> สร้างชื่อ topic ครั้งเดียว และ <code>show()</code> เขียนจอเฉพาะเมื่อค่าเปลี่ยน</div>
</div>
</div>

---

## สิทธิ์ตอนจับคู่: พื้นที่ของตัวเอง + หัวข้อที่ติ๊กไว้ (ข้อ 6)

<div class="cols">
<div class="c55">
<div style="overflow:hidden;width:540px;height:242px;border-radius:10px;border:1px solid #cfd8dc"><img src="img/guide/rb_reterminal_local_04.webp" alt="ฟอร์มจับคู่บอร์ด บทบาทผู้ควบคุม และรายการหัวข้อที่ให้บอร์ดสั่งงานได้ บอร์ดที่ส่งคำสั่งซึ่งยังไม่ได้รับสิทธิ์จะถูกตัดการเชื่อมต่อ" style="display:block;max-width:none;width:1200px;margin:-370px 0 0 -330px;filter:none"></div>
<div class="credit">ภาพจาก BENTO Scene (ขยายจากฟอร์ม จับคู่บอร์ด) · หัวข้อในภาพเป็นของระบบสภาพอากาศ</div>
</div>
<div>
<div class="anim-in">
<p><span class="dev ret">reTerminal</span> <b>ผู้ควบคุม</b> ติ๊ก <code>&lt;PREFIX&gt;gateway/status</code> + คำสั่งของชุด · สั่ง Eva ที่ <code>dev/ret-07/out/cmd</code></p>
<p><span class="dev eva">Eva Kit</span> <b>เซนเซอร์</b> ไม่ต้องติ๊ก · ส่งใน <code>dev/eva-07/</code></p>
<p>ส่งหรือฟังนอกสิทธิ์ Scene <b>ตัดการเชื่อมต่อ</b> ทันที · ฟังพื้นที่ของบอร์ดอื่นไม่ได้ จึงมี <span class="dev app">App</span> ส่งต่อ</p>
</div>
<div class="shot"><img src="img/guide/rb_eva_local_03.webp" alt="แผงต่อบอร์ด บอร์ดสองตัว bento-weather-basic และ eva-weather" style="max-height:200px"></div>
<div class="credit">สองบอร์ดขึ้นพร้อมกันในรายการ บอร์ด</div>
</div>
</div>

---

## Modbus อยู่ที่ reTerminal และ subscribe ทีละหัวข้อ (ข้อ 5 และ 7)

<div class="cols">
<div class="c45">
<div class="fig"><img src="img/guide/skill_a2_th.svg" alt="wildcard รับคำสั่งของบอร์ดเองกลับมา subscribe clinic/+ แล้ว publish clinic/ack ได้ข้อความตัวเองกลับมา" style="background:#fff;max-height:250px;width:100%;object-fit:contain"></div>
<div class="credit">คู่มือ BENTO Scene ทักษะ A2 · wildcard จับคำสั่งของคุณเองด้วย</div>
</div>
<div>

```python
# Eva Kit: ไม่มี Modbus อ่าน PLC ไม่ได้ (ไม่ใช้ PLC_PORT)
# reTerminal (ตัวอย่างระดับกลาง)
PL["c"] = modbus.TCP(PLC_HOST, port=PLC_PORT,
                     unit=PLC_UNIT, timeout=1.0)

mqtt.subscribe(T_EVA)       # หัวข้อเต็ม ไม่ใช้ elder/#
listen()                    # อ่านก่อน subscribe ถัดไป
mqtt.subscribe(T_EVA_ACK)
```

<div class="anim-in">
<p><b>ข้อ 5</b> พอร์ต Modbus ตาม <code>PLC_PORT</code> ในกล่อง 5 บรรทัด · ต้นแบบ v0 ให้ reTerminal อ่าน PLC (Eva Kit ไม่มี Modbus) · ชุดที่ไม่มี PLC ได้ <code>PLC_PORT = 0</code></p>
<p><b>ข้อ 7</b> ฟังได้เฉพาะพื้นที่ตัวเองกับหัวข้อของระบบ ใช้หัวข้อเต็ม และไม่ subscribe หัวข้อที่ตัวเองส่ง</p>
</div>

</div>
</div>

<div class="credit"><a href="https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid" target="_blank">hmi-machine-control-scene-mid</a> (ค้นไม่เจอบน Eva Kit เปิดบน reTerminal หรือ Emulator) · หัวไฟล์ <a href="https://ide.bentoedge.com/?example=hmi-datacenter-scene-mid" target="_blank">hmi-datacenter-scene-mid</a> · คู่มือฯ ตอนที่ 31</div>

---

## สัญญาหัวข้อของ v0 (ทุกสายรูปเดียวกัน)

| หัวข้อ | ใคร → ใคร | ข้อมูล (JSON ≤ 255 ไบต์) |
|---|---|---|
| `<PREFIX>dev/<eva>/telemetry` | Eva → App | `{"dev":"eva-07","seq":12,"level":73,"lvl":1,"alarms":[]}` |
| `<PREFIX>dev/<eva>/cmd` | App → Eva | `{"cmd":"ack","id":5}` |
| `<PREFIX>dev/<eva>/ack` | Eva → App | `{"id":5,"ok":1,"why":"acked"}` |
| `<PREFIX>dev/<ret>/in/eva` · `in/ack` | App → reTerminal | สำเนา telemetry และ ack ของ Eva |
| `<PREFIX>dev/<ret>/out/cmd` | reTerminal → App → Eva | `{"cmd":"ack","id":5}` |
| หัวข้อของระบบ | Scene → reTerminal | ตามหัวไฟล์ตัวอย่างของสาย |
| `<PREFIX>gateway/status` | reTerminal → Scene | `alarms` ที่ภารกิจตรวจ |

```python
def make_topics(who):        # ① สร้างครั้งเดียว พื้นที่ของบอร์ดเอง
    base = PREFIX + "dev/" + who + "/"
    T["tele"] = base + "telemetry"
    T["cmd"] = base + "cmd"
    T["ack"] = base + "ack"
```

<div class="credit">&lt;eva&gt; &lt;ret&gt; = ชื่อที่จับคู่ (Eva: mqtt.paired()["device_id"] · reTerminal: ผลของ mqtt.pair()) · App = Mobile App บนโน้ตบุ๊ก Scene ส่งต่อให้ · ผล AI เท่านั้นที่ใช้ &lt;PREFIX&gt;device/&lt;รหัส&gt;/ai/inference (<a href="https://ide.bentoedge.com/?example=hmi-ai-machine-vibration" target="_blank">hmi-ai-machine-vibration</a>)</div>

---

## หัวใจของโค้ด Eva Kit: ต่อ ส่ง รับ แบบตัวอย่าง Scene

<div class="cols">
<div>

```python
# link() ใน s11_eva_field_node.py (ย่อ)
p = hasattr(mqtt, "paired") and mqtt.paired()
link_id = None if p else CLIENT
if p and type(p) is dict and p.get("device_id"):
    L["who"] = p["device_id"]     # ② หัวข้อใช้ชื่อที่จับคู่
    make_topics(L["who"])
if type(p) is dict and p.get("tls_port"):   # จับคู่ตอน Scene เปิด TLS
    L["on"] = mqtt.connect(tls=True)       # ห้ามส่งรหัสทางพอร์ตธรรมดา
else:
    L["on"] = mqtt.connect(BROKER, BROKER_PORT, client_id=link_id)
if L["on"]:
    mqtt.subscribe(T["cmd"])      # หัวข้อเดียว ไม่ใช้ wildcard
    listen()

def send(now_too):   # ③ ยังไม่มีค่าแรก = ไม่ส่ง
    if not L["live"] or V["value"] is None:
        return
```

</div>
<div class="c40">
<div class="shot"><img src="img/ex/hmi-elder-care-scene-basic.webp" alt="จอ hmi-elder-care-scene-basic ต้นแบบของ link listen และปุ่มรับทราบ" style="max-height:200px"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic" target="_blank">hmi-elder-care-scene-basic</a> ต้นแบบของ link() listen() และปุ่ม</div>
<div class="anim-in">
<p style="font-size:.8em">ส่งทุก 5 วินาที <b>และทันทีเมื่อระดับเปลี่ยน</b></p>
<p style="font-size:.8em">ข้อความยาวเกิน 255 B ไม่ส่ง</p>
<p style="font-size:.8em">ทุกคำสั่งตอบที่ <code>.../ack</code> พร้อม <code>id</code> เดิม</p>
</div>
</div>
</div>

---

## reTerminal: เพิ่ม Eva Kit เข้าจอเดิม

<div class="cols">
<div>

```python
# s11_reterminal_eva_link.py: วางเหนือ while True: ของลูปหลัก
T_EVA = PREFIX + "dev/ret-07/in/eva"    # แอปส่งต่อค่า Eva มา
T_EVA_CMD = PREFIX + "dev/ret-07/out/cmd"

_scene_take = take
def take(topic, d):        # ค่า Eva แยกไว้ ไม่แตะ LIVE ของ Scene
    if topic == T_EVA:
        E["v"] = d.get("level")   # คีย์เดียวกับ VALUE_KEY ของ Eva
        E["at"] = time.ticks_ms()
        return
    _scene_take(topic, d)  # ข้อความอื่นให้ตัวอย่างเดิมจัดการ
```

</div>
<div class="c40">
<div class="fig"><img src="img/guide/fnd_cmd_ack_tank_th.svg" alt="สามขั้นของคำสั่งที่ตรวจผลได้ ส่งคำสั่ง รอคำตอบ ดูผลจริง" style="background:#fff;max-height:200px;width:100%;object-fit:contain"></div>
<div class="credit">คู่มือ BENTO Scene พื้นฐานที่ 8 · แบบเดียวกับ tiny/pump/cmd → state → tank</div>
<div class="warn">เขียนโค้ดนี้<b>นอก</b>บรรทัดเครื่องหมายของ HMI Studio · ไม่มี <code>ack</code> ใน 5 วินาที อย่าเชื่อว่าสำเร็จ · <code>ok: 0</code> แปลว่า Eva ปฏิเสธ</div>
</div>
</div>

---

<!-- _class: sec -->

<div class="when">0:50 – 2:35 · ลงมือ กิจกรรม 1 → 4 → งานรวม v0</div>

# กิจกรรมของวันนี้

<div class="lead">ส่วนใหญ่จะติดที่ชื่อ topic กับสิทธิ์ตอนจับคู่ เปิดแผงข้อความ MQTT แล้วไล่ทีละแถว</div>

<div class="flow"><b>กิจกรรม 1<br>ตรวจชื่อ topic</b><i>→</i><b>กิจกรรม 2<br>ส่งค่า Eva</b><i>→</i><b>กิจกรรม 3<br>ดูค่า Eva บน reTerminal</b><i>→</i><b>กิจกรรม 4<br>ตรวจซ้ำด้วยภารกิจ</b><i>→</i><b>งานรวม<br>สาธิต v0</b></div>

<div class="budget"><span>ชื่อบอร์ด <b>eva-&lt;เลขโต๊ะ&gt;</b> · <b>ret-&lt;เลขโต๊ะ&gt;</b></span><span>ใบงาน <b>sessions/s11-scene-integration/</b></span><span>ไม่มีบอร์ด: ทำบน <b>BENTO Emulator</b></span><span>ขั้น reTerminal: <b>โค้ชสาธิต</b></span><span>ติดขัด: ใบงานข้อ 8</span></div>

---

<style scoped>section table{font-size:.64em} section td,section th{padding:2px 8px}</style>

## สายของฉัน: Eva วัดอะไร reTerminal แสดงอะไร

| Eva | สาย · <span class="dev eva">Eva Kit</span> วัด (อิงตัวอย่าง) | `VALUE_KEY` | <span class="dev ret">reTerminal</span> จอฐาน | ภารกิจ Scene ที่ตรวจซ้ำ |
|---|---|---|---|---|
| <img src="img/ex/aiot-s07-01-imu-vibration-monitor.webp" alt="จอเฝ้าการสั่นของเครื่องจักร" style="height:40px;filter:none"> | โรงงาน: การสั่น [`aiot-s07-01-imu-vibration-monitor`](https://ide.bentoedge.com/?example=aiot-s07-01-imu-vibration-monitor) | `vib_rms` | [`hmi-machine-control-scene-mid`](https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid) | `air_low` ผ่านแล้ว · `curtain_stop` โค้ชเฉลยบนจอ |
| <img src="img/ex/hmi-farm-fish-pond.webp" alt="จอบ่อปลา" style="height:40px;filter:none"> | ฟาร์ม: ลูกบิดแทนหัววัดออกซิเจน [`hmi-farm-fish-pond`](https://ide.bentoedge.com/?example=hmi-farm-fish-pond) | `soil_pct` · `do_pct` | [`hmi-farm-scene-mid`](https://ide.bentoedge.com/?example=hmi-farm-scene-mid) | `fail_safe_soil` ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 |
| <img src="img/ex/aiot-s06-02-imu-fall-detection.webp" alt="จอตรวจการล้ม" style="height:40px;filter:none"> | ดูแลคน: การล้ม [`aiot-s06-02-imu-fall-detection`](https://ide.bentoedge.com/?example=aiot-s06-02-imu-fall-detection) · ไอ [`hmi-ai-cough-monitor`](https://ide.bentoedge.com/?example=hmi-ai-cough-monitor) | `fall` · `tilt_deg` | [`hmi-healthcare-scene-mid`](https://ide.bentoedge.com/?example=hmi-healthcare-scene-mid) · [`hmi-medical-devices-scene-basic`](https://ide.bentoedge.com/?example=hmi-medical-devices-scene-basic) | `med_cabinet` ผ่านแล้ว · `ai_cough_trend` กับ `stale_not_normal` (`hmi-healthcare-scene-mid`) ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 |
| <img src="img/ex/aiot-s08-02-mic-sound-level-meter.webp" alt="จอวัดระดับเสียง" style="height:40px;filter:none"> | อาคาร: เสียง [`aiot-s08-02-mic-sound-level-meter`](https://ide.bentoedge.com/?example=aiot-s08-02-mic-sound-level-meter) · ลูกบิดแทน CO2 | `noise_db` · `co2_ppm` | [`hmi-environment-scene-mid`](https://ide.bentoedge.com/?example=hmi-environment-scene-mid) · [`hmi-building-scene-basic`](https://ide.bentoedge.com/?example=hmi-building-scene-basic) | `server_room_hot` ผ่านแล้ว · `stale_gauge` · `meter_comm` ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 |
| <img src="img/ex/aiot-s10-08-real-sensor-leaves-the-board.webp" alt="จอค่าจากลูกบิดออกจากบอร์ด" style="height:40px;filter:none"> | คลัง/ร้าน: ลูกบิดแทนอุณหภูมิ [`aiot-s10-08-real-sensor-leaves-the-board`](https://ide.bentoedge.com/?example=aiot-s10-08-real-sensor-leaves-the-board) | `temp_c` · `tilt_deg` | [`hmi-logistics-scene-mid`](https://ide.bentoedge.com/?example=hmi-logistics-scene-mid) · [`hmi-pos-scene-basic`](https://ide.bentoedge.com/?example=hmi-pos-scene-basic) | `fridge_door` ผ่านแล้ว · `order_fuel` โค้ชเฉลยบนจอ |

<div class="no">ตัวอย่างวัดค่าและ <code>hmi-ai-*</code> มีบน <b>Eva Kit เท่านั้น</b> (Eva Kit ไม่มีเซนเซอร์อุณหภูมิ ใช้ลูกบิดแทน) · "ผ่านแล้ว" = รันตัวอย่างพื้นฐานเดี่ยว ๆ ใน Emulator การ์ดภารกิจขึ้นผ่าน · "โค้ชเฉลยบนจอ" = ดูผลกับโค้ช · <code>-scene-mid</code> ที่ค้นไม่เจอบน Eva Kit เปิดบน reTerminal หรือ Emulator</div>

<div class="tip">สร้างหน้างานของทีมไว้แล้วในคาบ 10: ทำทุกกิจกรรมวันนี้บนหน้างานของทีมได้ ดูหน้า <b>กิจกรรมทางเลือก</b> ก่อนเริ่มกิจกรรม 2</div>

---

## กิจกรรม 1 อุ่นเครื่อง: ตรวจชื่อ topic ของ IoT App ให้ครบ 7 ข้อ

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-s10-01-topic-design.webp" alt="จอต้นไม้ของ topic" style="max-height:215px"></div>
<div class="shot"><img src="img/ex/aiot-s10-02-payload-shape.webp" alt="จอเทียบขนาด payload" style="max-height:215px"></div>
<div class="credit">ภาพจาก BENTO Emulator · ทวนวิธีตั้งชื่อจากคาบ 5 สองไฟล์นี้ไม่ต่อเน็ต</div>
</div>
<div>
<p><b>ก่อนเริ่ม</b> เปิดโค้ด IoT App คาบ 8 ของตัวเองใน BENTO IDE (ทีละไฟล์ ฝั่ง Eva Kit และฝั่ง reTerminal) และเปิดใบงาน <code>design-thinking/dt-4-prototype_th.md</code> ไว้ข้างกัน</p>
<ol class="steps">
<li><span>ไล่หาในโค้ด แล้วจดทุกบรรทัดที่มี <code>publish(</code> <code>subscribe(</code> <code>client_id=</code> <code>PLC_PORT</code> ลงตารางข้อ 2 ของใบงาน dt-4</span></li>
<li><span>เทียบกติกา 7 ข้อ (หน้า "กติกาชื่อ topic") ทีละแถว ติ๊กผ่านหรือไม่ผ่าน</span></li>
<li><span>เขียนชื่อใหม่ทุกตัวที่ไม่ผ่าน ตามสัญญา v0 (ทวนวิธีจาก <code>aiot-s10-01-topic-design</code> และ <code>aiot-s10-02-payload-shape</code> กด <b>Run on Emulator</b>)</span></li>
<li><span>นับความยาว client id ทีละตัวอักษร</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ตาราง topic ครบทุกหัวข้อที่โค้ดใช้ ทุกแถวติ๊กผ่าน 7 กติกา · <b>ผ่านเมื่อ</b> โค้ชสุ่มชี้ 2 แถวแล้วบอกได้ว่าใครส่ง ใครรับ · ไม่ต้องใช้บอร์ด ทำบน BENTO Emulator ได้ทั้งหมด</div>
</div>
</div>

<div class="tip">① topic ที่ต่อสตริงหลายชั้น ให้ <code>print()</code> ออกมาดู ② <code>PREFIX[:-1]</code> คือคำนำหน้าที่ตัด <code>/</code> ท้ายออก ③ ลอกรูปจากตารางสัญญา v0</div>

---

## ลองเล่น: บันทึกแล้วเปิดกลับมา คำนำหน้ายังเดิม

<div class="play">
<div>
<div style="display:flex;gap:10px;align-items:flex-start">
<div style="overflow:hidden;width:330px;height:197px;border-radius:10px;border:1px solid #cfd8dc;flex:none"><img src="img/guide/bs_pjmenu_b20.webp" alt="เมนูไฟล์ มีโปรเจกต์ Scene ใหม่ เปิด และเปิดล่าสุด" style="display:block;max-width:none;max-height:none;width:1800px;height:auto;margin:0 0 0 -690px;border:0;border-radius:0;filter:none"></div>
<div style="overflow:hidden;width:300px;height:284px;border-radius:10px;border:1px solid #cfd8dc;flex:none"><img src="img/guide/bs_connect.webp" alt="แผงต่อบอร์ด คำนำหน้าหัวข้อ และกล่อง 5 บรรทัด" style="display:block;max-width:none;max-height:none;width:300px;height:auto;margin:-176px 0 0 0;border:0;border-radius:0;filter:none"></div>
</div>
<div class="credit">ภาพจาก BENTO Scene · ซ้าย: เมนูไฟล์ · ขวา: แผงต่อบอร์ดของเครื่องนี้ (คำนำหน้าและ 5 บรรทัด) · คู่มือฯ บทที่ 14 "ลองทำ 3 นาที"</div>
</div>
<div>
<ol class="steps">
<li><span><b>ไฟล์ › เปิดล่าสุด</b> → เลือกโปรเจกต์ของทีม (หรือ ถังน้ำของฉัน)</span></li>
<li><span>กด <b>B</b> เข้าโหมดสร้าง แล้ววางต้นไม้ 1 ต้น</span></li>
<li><span>กด <b>B</b> อีกครั้ง ออกจากโหมดสร้าง</span></li>
<li><span>กด <b>Cmd+S</b> (Windows: Ctrl+S) ดูข้อความ <b>บันทึกโปรเจกต์แล้ว</b></span></li>
<li><span>กด <b>เปลี่ยนระบบ</b> แล้วเลือก <b>ฟาร์มผัก</b></span></li>
<li><span><b>ไฟล์ › เปิดล่าสุด</b> → เลือกโปรเจกต์เดิม</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ขึ้น <b>บันทึกโปรเจกต์แล้ว</b> · โปรเจกต์กลับมาพร้อมต้นไม้ และคำนำหน้าหัวข้อยังเป็นค่าเดิม โค้ดที่วาง 5 บรรทัดไว้จึงไม่ต้องแก้</div>
</div>
</div>

---

## กิจกรรมทางเลือก (ก่อนกิจกรรม 2): วางชิ้นของ Eva Kit ในหน้างานทีม

<div class="play">
<div>
<div class="shot"><img src="img/guide/p7_machine-control_s7.webp" alt="โหมดสร้างของส่วนเครื่องจักรโรงงานของฉัน เลือกปั๊มลม AC-1 แผงเพิ่มอุปกรณ์ขึ้นที่มุมขวาล่าง" style="max-height:390px"></div>
<div class="credit">ภาพจาก BENTO Scene · โหมดสร้างของ ส่วนเครื่องจักรโรงงานของฉัน เลือกปั๊มลม AC-1 แล้วแผง <b>เพิ่มอุปกรณ์</b> ขึ้นที่มุมขวาล่าง</div>
</div>
<div>
<ol class="steps">
<li><span><b>ไฟล์ › เปิดล่าสุด</b> → เลือกหน้างานของทีม</span></li>
<li><span>ดูป้ายใต้แถบบนต้องเขียน <b>แชร์แล้ว</b> (ยังไม่แชร์ ให้ทำตามคาบ 9)</span></li>
<li><span>กด <b>B</b> เข้าโหมดสร้าง แล้ววางชิ้นตรงจุดที่ Eva Kit แทน</span></li>
<li><span>กด <b>Enter</b> แล้วตั้งชื่อชิ้นให้มี <code>eva-07</code></span></li>
<li><span>กด <b>B</b> ออกจากโหมดสร้าง แล้วกด <b>Cmd+S</b> (Windows: Ctrl+S)</span></li>
<li><span>กิจกรรม 2 ถึงงานรวมทำบนโปรเจกต์นี้: จับคู่ใหม่, 5 บรรทัดใหม่, client id ต้องเท่ากับชื่อที่จับคู่ใหม่ (ไฟล์ใช้ <code>client_id=None</code>)</span></li>
<li><span>ภารกิจที่ต้องยังผ่าน คือภารกิจที่ติดมากับสำเนา</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> Eva Kit และ reTerminal อยู่ในรายการบอร์ดของหน้างานทีม · แถว <code>…dev/eva-…/telemetry</code> มาจากบอร์ด · <b>ผ่านเมื่อ</b> ชี้ชิ้นที่มีชื่อบอร์ดของตัวเองแล้วบอกได้ว่าแทนอะไร</div>
<div class="no">ไม่มีบอร์ด: ทำขั้น 1–5 ได้ครบ (วางชิ้นและบันทึกไม่ใช้บอร์ด) ส่วนรายการบอร์ดกับแถว telemetry ดูจากภาพสำรองของโค้ช หรือกิจกรรม 2 บน Emulator</div>
</div>
</div>

<div class="tip">สแกนออเดอร์หรือแม่พิมพ์: Eva Kit ไม่มีโมเดลอ่าน QR · คาบ 12 ใช้กล้องมือถือใน Mobile App ส่งรหัสเข้า MQTT · วันนี้ใช้ลูกบิดหรือปุ่มแทน แล้วจดใน dt-4 ข้อ 4 ว่ายังปลอม</div>

---
## กิจกรรม 2 (1/2) จับคู่ Eva Kit กับ Scene

<div class="play">
<div>
<div style="overflow:hidden;width:333px;height:204px;border-radius:10px;border:1px solid #cfd8dc;margin:0 auto"><img src="img/guide/rb_eva_local_08.webp" alt="รายการบอร์ดในแผงต่อบอร์ด bento-weather-basic ต่ออยู่ และ eva-weather ต่อแล้ว" style="display:block;max-width:none;width:2040px;margin:-348px 0 0 -24px;filter:none"></div>
<div class="credit">ภาพจาก BENTO Scene (ขยายจากรายการ บอร์ด) · ผ่านแล้วต้องเห็นชื่อ Eva Kit ของคุณตรงนี้</div>
</div>
<div>
<p><b>ก่อนเริ่ม</b> Eva Kit ต่อ Wi-Fi วงเดียวกับโน้ตบุ๊กแล้ว (การ์ด <b>Wi-Fi Setting</b> บนจอบอร์ด), ป้ายใต้แถบบนของ Scene เขียน <b>แชร์แล้ว</b> · ไม่มี Eva Kit: ข้ามไปหน้า "ไม่มีบอร์ด"</p>
<ol class="steps">
<li><span>ใน BENTO IDE กด <b>Connect</b> แล้วเลือกพอร์ต <b>KitProg3</b> (ต่อสาย USB ไว้แล้ว)</span></li>
<li><span>ใน Scene กดป้าย <b>แชร์แล้ว</b> แล้วกด <b>จับคู่บอร์ด</b></span></li>
<li><span>ใส่ <b>ชื่อบอร์ด</b> <code>eva-&lt;เลขโต๊ะ&gt;</code> เลือก <b>บทบาท</b> เป็น <b>เซนเซอร์ (ส่งค่าอย่างเดียว)</b> ไม่ต้องติ๊กหัวข้อ แล้วกด <b>สร้างรหัส</b></span></li>
<li><span>ที่ช่องพิมพ์ <b>TERMINAL</b> ของ IDE พิมพ์ <code>import mqtt</code> แล้วกด Enter (ถ้าไม่เห็น <code>&gt;&gt;&gt;</code> กด <b>Stop</b> ก่อน)</span></li>
<li><span>พิมพ์ <code>mqtt.pair("&lt;รหัสจากแผ่น&gt;", "&lt;IP ของ Scene&gt;", &lt;พอร์ตบนแผ่น&gt;, timeout_ms=120000)</code> แล้วกด Enter</span></li>
<li><span>เมื่อ Scene ถาม กด <b>รับเข้า</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> TERMINAL พิมพ์บรรทัดขึ้นต้น <code>[PAIR] paired as</code> ตามด้วยชื่อบอร์ด, ชื่อ Eva Kit ขึ้นในรายการบอร์ดของแผ่น <b>แชร์และจับคู่</b></div>
</div>
</div>

<div class="tip">① <code>pair: wrong or expired code</code> กด <b>สร้างรหัสใหม่</b> ใน Scene แล้วพิมพ์ใหม่ ② <code>pair: cannot reach the Scene</code> ตรวจว่า IP ถูก Wi-Fi วงเดียวกัน และรหัสยังไม่หมดอายุ (10 นาที) ③ <code>AttributeError</code> คำว่า pair แปลว่าเฟิร์มแวร์ยังเก่า</div>

---
## กิจกรรม 2 (2/2) ส่งค่าของ Eva Kit เข้า Scene

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-s10-08-real-sensor-leaves-the-board.webp" alt="จออ่านค่าจริงจากลูกบิดแล้วส่งออก" style="max-height:180px"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=aiot-s10-08-real-sensor-leaves-the-board" target="_blank">aiot-s10-08-real-sensor-leaves-the-board</a> ที่ไฟล์ของเรายืมวิธีอ่านลูกบิดมา · ใช้ลูกบิดของ Eva Kit (reTerminal ไม่มีลูกบิด)</div>
</div>
<div>
<ol class="steps">
<li><span>เปิด <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/examples/s11_eva_field_node.py" target="_blank"><code>examples/s11_eva_field_node.py</code></a> คัดลอกทั้งไฟล์ ไปวางแทนโค้ดในแท็บ <b>Python</b> ของ IDE</span></li>
<li><span>แก้ส่วน 1: <code>DEVICE</code> (ชื่อเดียวกับที่จับคู่) <code>VALUE_KEY</code> <code>VALUE_TH</code> <code>UNIT</code> และเกณฑ์ ตามสาย</span></li>
<li><span>ใน Scene แผง <b>ต่อบอร์ด</b> กดชื่อส่วน <b>▸ วิธีต่อบอร์ดใหม่</b> (ถ้าพับอยู่) แล้วคัดลอกกล่อง 5 บรรทัด</span></li>
<li><span>ใน IDE ลากเลือกบรรทัด 1–6 (<code>SCENE_IP = ""</code> ถึง <code>PREFIX = "…"</code>) แล้ววางทับ</span></li>
<li><span>กด <b>Program to Device</b></span></li>
<li><span>รอจอ Eva Kit เปลี่ยนป้ายจาก <b>SIM</b> เป็น <b>LIVE</b></span></li>
<li><span>ใน Scene กด <b>แผงช่าง</b> (รูปประแจ) ถ้าแผงข้อความ MQTT ยังไม่ขึ้น แล้วกดตัวกรอง <b>บอร์ด</b></span></li>
<li><span>หาแถว <code>…/telemetry</code> แล้วหมุนลูกบิดข้ามเกณฑ์ ดู <code>lvl</code> เปลี่ยน</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> telemetry มาจาก<b>บอร์ด</b>ทุกราว 5 วินาที และทันทีเมื่อระดับเปลี่ยน · ชื่อ Eva Kit ขึ้นในรายการบอร์ด · ป้ายบนจอบอร์ดเป็น <b>LIVE</b></div>
<div class="no"><b>ไม่มีบอร์ด:</b> ทำตามหน้าถัดไป (Run on Emulator)</div>
</div>
</div>

<div class="tip">① ค้าง SIM แปลว่ายังไม่ได้วาง 5 บรรทัด (หรือไม่ได้เลือกบรรทัด 1–6) หรือ Wi-Fi คนละวง ② หลุดตอนส่งแถวแรก แปลว่าหัวข้ออยู่นอก <code>dev/&lt;ชื่อที่จับคู่&gt;/</code></div>

---
## กิจกรรม 2 (ไม่มีบอร์ด) ลองส่งค่าลูกบิดบน Emulator แทน

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-s10-08-real-sensor-leaves-the-board.webp" alt="จอ aiot-s10-08 อ่านค่าจากลูกบิดแล้วส่งออก" style="max-height:230px"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=aiot-s10-08-real-sensor-leaves-the-board" target="_blank">aiot-s10-08-real-sensor-leaves-the-board</a> ต้นแบบของไฟล์เรา · ลูกบิดมีบน Eva Kit เท่านั้น</div>
</div>
<div>
<ol class="steps">
<li><span>คัดลอก <code>s11_eva_field_node.py</code> ทั้งไฟล์ไปวางแทนโค้ดในแท็บ <b>Python</b> ของ IDE</span></li>
<li><span>เลือกบอร์ด <b>PSoC Edge Eval Kit</b> ไม่ต้องวาง 5 บรรทัด</span></li>
<li><span>กด <b>Run on Emulator</b></span></li>
<li><span>หมุน POTEN ที่แผง <b>Virtual Hardware Console</b> ให้เกิน 70 แล้วเกิน 85</span></li>
<li><span>แตะ <b>รับทราบเตือน</b> บนจอ</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ป้ายมุมขวาบนเป็น <b>SIM</b> (ไม่ต่อ Scene) · เลขใหญ่ตามลูกบิด · สถานะ <b>ปกติ</b> → <b>เฝ้าระวัง</b> → <b>อันตราย</b> · หลังแตะรับทราบขึ้น "อันตราย (รับทราบแล้ว)" · <b>ผ่านเมื่อ</b> บอกได้ว่า telemetry ของเราคือ <code>&lt;PREFIX&gt;dev/&lt;ชื่อ&gt;/telemetry</code> (อ่านจากบรรทัดบนจอ)</div>
</div>
</div>

---
## กิจกรรม 3 (1/4) เปิดหน้าแอปส่งต่อบนโน้ตบุ๊กที่รัน Scene

<div class="play">
<div>
<div class="shot"><img src="img/course/s10-relay-pair.webp" alt="ซ้าย แผงต่อบอร์ดของ Scene ที่แชร์แล้ว บรรทัด WebSocket ใต้กล่อง 5 บรรทัด ลงท้ายด้วย 8083/mqtt ขวา แบบฟอร์มจับคู่บอร์ด บทบาทผู้ควบคุม สั่งงานได้ และรายการหัวข้อที่ยังไม่ติ๊ก แถว farm/gateway/status" style="max-height:230px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 ฟาร์มผักที่แชร์แล้ว ① บรรทัด <b>WebSocket:</b> (IP ถูกปิดไว้ พอร์ตเป็นของเครื่องที่ถ่าย) ② จับคู่บอร์ดแบบผู้ควบคุม <code>gateway/status</code> ติ๊กไว้ให้แล้ว หัวข้อคำสั่งต้องติ๊กเอง, เลข ① ตรงกับขั้น 1 (เลข ② อยู่หน้าถัดไป)</div>
</div>
<div>
<p><b>ก่อนเริ่ม</b> ทำบนโน้ตบุ๊กเครื่องที่รัน Scene, มี Python 3, Scene ขึ้น <b>แชร์แล้ว</b> และจับคู่ Eva Kit ไว้แล้ว</p>
<ol class="steps">
<li><span>เปิดหน้าแอปส่งต่อ (ทำทีละบรรทัดย่อย)<br>ก) คัดลอกโฟลเดอร์ <code>sessions/s12-mobile-app/app-template/</code> เป็น <code>my-app</code> (macOS: ใน Terminal ที่โฟลเดอร์รีโป พิมพ์ <code>rsync -a sessions/s12-mobile-app/app-template/ my-app/</code>, Windows: คัดลอกใน File Explorer แล้วเปลี่ยนชื่อ)<br>ข) เปิด <code>my-app/app.js</code> หาบรรทัด <code>scene:</code> แล้วแก้ <code>url</code> ให้ตรงกับบรรทัด <b>WebSocket:</b> ในแผง <b>ต่อบอร์ด</b> (เลข ①) แล้วบันทึก<br>ค) ใน Terminal พิมพ์ <code>cd my-app</code> แล้ว <code>python3 -m http.server 8000</code> (Windows: PowerShell ในโฟลเดอร์ <code>my-app</code> พิมพ์ <code>py -m http.server 8000</code>)<br>ง) เปิด Chrome ที่ <code>http://localhost:8000/?mode=scene&amp;prefix=&lt;คำนำหน้า&gt;&amp;device=eva-07&amp;ret=ret-07</code> ใส่คำนำหน้าและชื่อที่จับคู่ของตัวเอง เปิดหน้านี้ค้างไว้จนจบงานรวม</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ป้ายบนหัวแอปเขียน <b>ส่งต่อให้ reTerminal: เปิด</b></div>
</div>
</div>

<div class="tip">ป้ายเขียน <b>ปิด</b> หรือหน้าเปิดไม่ขึ้น: ตรวจว่า <code>python3 -m http.server</code> ยังรันอยู่ และ <code>url</code> ใน <code>app.js</code> ตรงกับบรรทัด <b>WebSocket:</b> ของ Scene</div>


---

## กิจกรรม 3 (2/4) จับคู่ reTerminal เป็นผู้ควบคุม

<div class="play">
<div>
<div class="shot"><img src="img/course/s10-relay-pair.webp" alt="ซ้าย แผงต่อบอร์ดของ Scene ที่แชร์แล้ว บรรทัด WebSocket ใต้กล่อง 5 บรรทัด ลงท้ายด้วย 8083/mqtt ขวา แบบฟอร์มจับคู่บอร์ด บทบาทผู้ควบคุม สั่งงานได้ และรายการหัวข้อที่ยังไม่ติ๊ก แถว farm/gateway/status" style="max-height:230px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.9, เลข ② ตรงกับขั้น 2, ฟอร์มจับคู่บอร์ดแบบผู้ควบคุม <code>gateway/status</code> ติ๊กไว้ให้แล้ว หัวข้อคำสั่งต้องติ๊กเอง</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 1">
<li><span>(โค้ชสาธิต) ตรวจ reTerminal ที่จับคู่ไว้ (เลข ②)<br>ก) ต้องเป็นบทบาท <b>ผู้ควบคุม (สั่งงานได้)</b> ที่ติ๊ก <code>&lt;PREFIX&gt;gateway/status</code> และหัวข้อคำสั่งของตัวอย่างสายคุณ (ดูหัวไฟล์ เช่น <code>elder/alarm/ack</code>) ในกล่อง <b>ให้บอร์ดสั่งงานที่หัวข้อเหล่านี้ได้</b><br>ข) ยังไม่ได้ติ๊ก ให้กดป้าย <b>แชร์แล้ว</b> → <b>จับคู่บอร์ด</b> จับคู่ reTerminal ใหม่ (หัวข้อของ Eva ไม่ต้องติ๊ก)</span></li>
</ol>
<div class="see"><b>ควรเห็น (โค้ชสาธิต)</b> ชื่อ reTerminal และชื่อ Eva Kit อยู่ในรายการบอร์ดพร้อมกัน</div>
<div class="no">ขั้นนี้โค้ชทำบน reTerminal จริงถ้าบอร์ดพร้อม · ไม่มีบอร์ด: ดูภาพซ้ายแล้วชี้ว่าต้องติ๊กหัวข้อไหน (Emulator ไม่ต้องจับคู่)</div>
</div>
</div>

<div class="tip">ติ๊กหัวข้อไม่ครบ reTerminal จะถูกตัดการเชื่อมต่อตอนกดสั่ง ให้จับคู่ใหม่แล้วติ๊กให้ครบ</div>

---
## กิจกรรม 3 (3/4) วางโค้ดรับค่า Eva Kit ใน reTerminal

<div class="play">
<div>

```python
T_EVA = PREFIX + "dev/ret-07/in/eva"
T_EVA_ACK = PREFIX + "dev/ret-07/in/ack"
T_EVA_CMD = PREFIX + "dev/ret-07/out/cmd"
```

<div class="credit">สามบรรทัดที่ต้องแก้ <code>ret-07</code> ในไฟล์ link</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 2">
<li><span>วางโค้ดฝั่ง reTerminal ใน BENTO IDE (ทำทีละบรรทัดย่อย)<br>ก) เปิด <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/examples/s11_reterminal_eva_link.py" target="_blank"><code>s11_reterminal_eva_link.py</code></a> คัดลอกทั้งไฟล์<br>ข) ในโค้ด reTerminal ของสายคุณ คลิกต้นบรรทัด <code>while True:</code> ของลูปหลัก (ชิดซ้าย ใกล้ท้ายไฟล์ นอกเครื่องหมายของ HMI Studio) แล้วกด <b>Enter</b> ให้มีบรรทัดว่างข้างบน<br>ค) คลิกบรรทัดว่างนั้น แล้ววางทั้งไฟล์<br>ง) แก้ <code>ret-07</code> ทั้งสามบรรทัดตามภาพซ้าย เป็นชื่อที่จับคู่ของ reTerminal ตัวเอง<br>จ) ถ้าเปลี่ยน <code>VALUE_KEY</code> ในกิจกรรม 2 ให้แก้ <code>d.get("level")</code> ในไฟล์ link เป็นคีย์เดียวกัน</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> หัวไฟล์ link อยู่เหนือ <code>while True:</code> และไม่มีบรรทัดแดงใน IDE</div>
</div>
</div>

<div class="tip">วางผิดที่ (ในช่วงที่ HMI Studio เขียน) โค้ดหายตอนเปิดโปรเจกต์ซ้ำ ให้วางใหม่เหนือ <code>while True:</code> ของลูปหลักเท่านั้น</div>

---

## กิจกรรม 3 (3/4 ต่อ) ลงจอฐานบน reTerminal ก่อนต่อ Eva

<div class="play" style="grid-template-columns:1.1fr 1fr">
<div>
<div class="shot"><img src="img/course/rt_board_hmi-elder-care-scene-basic.webp" alt="จอ reTerminal ตัวอย่าง hmi-elder-care-scene-basic บ้านพักผู้สูงอายุ 20 เตียง มีปุ่มรับทราบเตือน ป้ายมุมล่างซ้าย SIM Set SCENE_IP first" style="max-height:300px"></div>
<div class="credit">ภาพจากจอ reTerminal จริง ตัวอย่าง hmi-elder-care-scene-basic หลัง Program to Device · ป้ายมุมล่างซ้าย SIM = ยังไม่ได้ใส่ที่อยู่ Scene · ข้อความบนชิปประตูซ้อนกับไอคอนในจอนี้</div>
</div>
<div>
<ol class="steps">
<li><span>ถ้ายังไม่เคยจับคู่ BENTO IDE กับ reTerminal ในคาบนี้ ทำตามหน้า <b>ลงตัวอย่างบน reTerminal (1/2)</b> ของคาบ 10 ก่อน (PIN จากการ์ดใน IDE ใส่ที่ <b>Settings</b> › <b>BENTO IDE</b> · PIN ของเจ้าของบอร์ดโค้ชบอก · ตอบ <b>Yes</b> ที่ <b>Is this your board?</b>)</span></li>
<li><span>ใน BENTO IDE เลือกการ์ด <b>BENTO RPi (reTerminal)</b> กด <b>Examples</b> ค้น <code>hmi-elder-care-scene-basic</code> กด <b>Open in Python</b></span></li>
<li><span>กด <b>Program to Device</b> แล้วดูแผง <b>TERMINAL</b> กับจอ reTerminal</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> TERMINAL ขึ้น <b>Upload Successful</b> และไม่มี <code>Traceback</code> · จอ reTerminal ขึ้นบ้านพักผู้สูงอายุ 20 เตียง มีปุ่ม <b>รับทราบเตือน</b> ป้ายมุมล่างซ้ายเป็น <b>SIM  Set SCENE_IP first</b></div>
<div class="tip"><b>ไม่มีบอร์ด</b> กด <b>Run on Emulator</b> กับตัวอย่างเดียวกัน แล้วทำต่อหน้าถัดไปได้</div>
<div class="coach"><b>โค้ชสาธิต</b> หน้านี้ลงจอฐานเท่านั้น ขั้นที่จอรับค่าจาก Eva Kit และกด F1 บน reTerminal อยู่ในหน้าถัดไป</div>
</div>
</div>

---
## กิจกรรม 3 (4/4) ลองใน Emulator แล้วดูโค้ชสาธิตบนบอร์ดจริง

<div class="play">
<div>
<div class="shot"><img src="img/course/s10-f1-emu.webp" alt="BENTO Emulator บอร์ด BENTO RPi (reTerminal) เลข 4 ป้าย Eva: ไม่ได้ส่ง ไม่มีลิงก์ ที่ตำแหน่ง EVA_XY และปุ่ม F1 ในแผง Virtual Hardware Console" style="max-height:200px"></div>
<div class="credit">ภาพจาก BENTO IDE ไฟล์ link บน BENTO Emulator, เลข 1 หัวไฟล์ link ที่วางไว้ (ขั้น 3), เลข 2 ป้าย Eva "Eva: ไม่ได้ส่ง ไม่มีลิงก์", เลข 3 ปุ่ม F1 ในแผง Virtual Hardware Console (ขั้น 4)</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 3">
<li><span>ทดลองก่อนลงบอร์ด (ทำทีละบรรทัดย่อย)<br>ก) แก้ <code>EVA_XY</code> ให้ป้าย Eva อยู่ที่ว่างของจอ (เครื่องจักร <code>(640, 130)</code>, บ้านพักผู้สูงอายุ <code>(280, 14)</code>)<br>ข) เลือกบอร์ด <b>BENTO RPi (reTerminal)</b> แล้วกด <b>Run on Emulator</b><br>ค) กด <b>F1</b> ในแผง <b>Virtual Hardware Console</b> (แถว USER BUTTONS) ป้าย Eva ขึ้น "Eva: ไม่ได้ส่ง ไม่มีลิงก์" แปลว่า F1 ทำงานแล้ว<br>ง) (โค้ชสาธิต) กด <b>Program to Device</b> ลง reTerminal (จับคู่ไว้แล้ว ครั้งนี้จอต่อ Scene และรับค่า Eva)<br>จ) (โค้ชสาธิต) หมุนลูกบิดบน Eva Kit ถึงอันตราย (85 ขึ้นไป) แล้วกด <b>F1</b> บน reTerminal</span></li>
</ol>
<div class="see"><b>ควรเห็น (โค้ชสาธิต)</b> ป้าย Eva เปลี่ยนตามค่าที่หมุน, หมุนถึงอันตรายแล้วกด F1 Eva ขึ้น "อันตราย (รับทราบแล้ว)", แผงข้อความ MQTT มี <code>out/cmd</code> → <code>cmd</code> → <code>ack</code> → <code>in/ack</code> ที่ <code>id</code> ตรงกัน</div>
<div class="no"><b>ไม่มีบอร์ด:</b> ทำข้อ ก–ค บน Emulator กด F1 ป้ายขึ้น "Eva: ไม่ได้ส่ง ไม่มีลิงก์" (ภาพซ้าย) · <b>ผ่านเมื่อ</b> ป้ายขึ้นตามภาพและไฟล์ link ไม่มีบรรทัดแดง</div>
</div>
</div>

<div class="tip">① ป้าย Eva ไม่ขยับ แปลว่าหน้าแอปส่งต่อปิดอยู่ หรือสะกด topic ไม่ตรงตัวต่อตัว ② หลุดตอนแตะ แปลว่าส่งนอกพื้นที่ตัวเอง ให้ใช้ <code>…/ret-07/out/cmd</code> ③ ดูแบบ <code>ack()</code> ใน <a href="https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic" target="_blank"><code>hmi-elder-care-scene-basic</code></a></div>

---

## กิจกรรม 4 ตรวจซ้ำด้วยภารกิจของ Scene หลังรวมระบบ

<div class="play">
<div>
<div style="overflow:hidden;width:563px;height:178px;border-radius:10px;border:1px solid #cfd8dc"><img src="img/guide/rb_eva_local_08.webp" alt="แท็บภารกิจผ่านครบทุกข้อใน 0.6 วินาที บอร์ดรายงานสัญญาณเตือน storm" style="display:block;max-width:none;width:1560px;margin:-686px 0 0 -982px;filter:none"></div>
<div style="overflow:hidden;width:563px;height:126px;border-radius:10px;border:1px solid #cfd8dc;margin-top:10px"><img src="img/guide/hmi_check_fixed.webp" alt="รายงานตรวจ ข้อ 9 ถึง 13" style="display:block;max-width:none;width:590px;margin:-628px 0 0 -14px;filter:none"></div>
<div class="credit">ภาพจาก BENTO Scene · บน: ภารกิจผ่านตอนมีสองบอร์ด (ระบบสภาพอากาศในคู่มือ Scene 0.6.9) · ล่าง: รายงานตรวจ 13 ข้อ</div>
</div>
<div>
<ol class="steps">
<li><span>ให้ Eva Kit และ reTerminal LIVE พร้อมกัน (ไม่มีบอร์ด: ข้ามขั้น 1, 2, 5)</span></li>
<li><span>บนจอ reTerminal แตะ <b>ส่งสถานะ</b> 1 ครั้ง (โรงงาน: เปิด coil 0 แล้ว coil 1 ในแท็บ <b>สวิตช์</b> ก่อน)</span></li>
<li><span>ใน Scene แผง <b>เหตุขัดข้อง</b> กดแท็บ <b>ภารกิจ</b> ถ้าความเร็วไม่ตรง กด <b>ใช้ ×N</b></span></li>
<li><span>กด <b>เริ่ม</b> ที่ภารกิจของสายเรา (ไม่มีบอร์ด: รัน <code>hmi-pos-scene-basic</code> บน Emulator แบบคาบ 10 แล้วเริ่ม <code>fridge_door</code>)</span></li>
<li><span>ชุดที่มี PLC: การ์ด <b>บอร์ดอ่าน PLC</b> ยังนับเพิ่มระหว่างภารกิจ</span></li>
<li><span>ใน IDE กด <b>Download .py</b> ทีละโปรแกรม (reTerminal แล้ว Eva Kit)</span></li>
<li><span>ใน Scene กด <b>ไฟล์ › ตรวจ BENTO App ตามมาตรฐาน…</b> แล้วเลือกไฟล์ทีละไฟล์</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> การ์ดภารกิจขึ้นผลพร้อมเหตุผล · "ผ่านแล้ว" ขึ้น <b>ผ่าน</b> เมื่อรันเดี่ยวใน Emulator ส่วนอื่นดูผลกับโค้ช · <b>ยังตัดสินไม่ได้</b> ไม่ใช่ ไม่ผ่าน กด <b>เริ่ม</b> ใหม่ · <b>ผ่านเมื่อ</b> 13 ข้อของ reTerminal ไม่แย่กว่าคาบ 10 (ยกเว้นข้อ 2) และไฟล์ Eva ผ่านข้อ 1, 6, 7, 8</div>
</div>
</div>

<div class="tip">① เคยผ่านแต่ตอนนี้ไม่ผ่าน มักเพราะลูปช้าจนอ่าน MQTT ไม่ทัน เรียก <code>listen()</code> หลัง subscribe ทุกครั้ง อย่า sleep นาน ② ข้อ 2 FAIL แปลว่า topic ไม่ได้ขึ้นต้นด้วย <code>PREFIX +</code> ③ ข้อ 5 FAIL แปลว่าป้ายเริ่มต้นไม่มี "ยังไม่มีข้อมูล / No data yet"</div>

---
## งานรวม (1/2) สาธิตต้นแบบ v0: เตรียมแล้วทำให้เกิดเหตุ 2 ทาง

<div class="play">
<div>
<div class="fig">
<svg viewBox="0 0 1100 400" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:240px" role="img" aria-label="ต้นแบบ v0: ทุกข้อความผ่านโน้ตบุ๊ก Scene Eva Kit ส่ง telemetry ถึง Mobile App แอปส่งสำเนาต่อให้ reTerminal ที่ in/eva reTerminal ส่งคำสั่งที่ out/cmd แอปส่งต่อเป็น cmd ของ Eva Kit Eva Kit ตอบ ack แอปส่งต่อที่ in/ack reTerminal รายงาน gateway/status ให้ Scene และอ่าน PLC">
<g fill="none" stroke-width="3" stroke-dasharray="7 6"><path d="M418 100 H270" stroke="#90a4ae"/><path d="M270 128 H418" stroke="#90a4ae"/><path d="M418 180 H270" stroke="#ffb74d"/><path d="M418 213 H270" stroke="#ffb74d"/><path d="M270 246 H418" stroke="#ffb74d"/><path d="M270 312 H418" stroke="#b39ddb"/><path d="M830 180 H682" stroke="#90a4ae"/><path d="M682 213 H830" stroke="#90a4ae"/><path d="M830 246 H682" stroke="#90a4ae"/></g>
<rect x="20" y="76" width="250" height="276" rx="16" fill="#e0f2f1" stroke="#00897b" stroke-width="4"/><text x="145" y="180" font-size="22" font-weight="700" fill="#00695c" text-anchor="middle">reTerminal</text><text x="145" y="206" font-size="15" fill="#37474f" text-anchor="middle">จอหน้างาน</text><text x="145" y="250" font-size="15" fill="#37474f" text-anchor="middle">รวมค่า ให้คนสั่ง</text><text x="145" y="274" font-size="15" fill="#37474f" text-anchor="middle">รายงาน Scene</text>
<rect x="400" y="16" width="300" height="372" rx="16" fill="#ede7f6" stroke="#5e35b1" stroke-width="4"/><text x="550" y="46" font-size="20" font-weight="700" fill="#4527a0" text-anchor="middle">โน้ตบุ๊ก BENTO Scene</text><text x="550" y="72" font-size="14" fill="#37474f" text-anchor="middle">หน้างาน + กรรมการ</text>
<rect x="418" y="86" width="264" height="56" rx="10" fill="#fff" stroke="#7e57c2" stroke-width="2"/><text x="550" y="120" font-size="16" font-weight="700" fill="#4527a0" text-anchor="middle">broker · ภารกิจ</text>
<rect x="418" y="158" width="264" height="110" rx="10" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/><text x="550" y="194" font-size="17" font-weight="700" fill="#e65100" text-anchor="middle">Mobile App ส่งต่อ</text><text x="550" y="222" font-size="14" fill="#37474f" text-anchor="middle">ค่าและคำตอบของ Eva → reTerminal</text><text x="550" y="246" font-size="14" fill="#37474f" text-anchor="middle">คำสั่งของ reTerminal → Eva</text>
<rect x="418" y="284" width="264" height="56" rx="10" fill="#fff" stroke="#7e57c2" stroke-width="2"/><text x="550" y="318" font-size="16" font-weight="700" fill="#4527a0" text-anchor="middle">PLC · Modbus TCP</text><text x="550" y="370" font-size="14" font-weight="700" fill="#e65100" text-anchor="middle">ปิดหน้าแอป = reTerminal ไม่เห็น Eva</text>
<rect x="830" y="120" width="250" height="170" rx="16" fill="#e3f2fd" stroke="#1e88e5" stroke-width="4"/><text x="955" y="160" font-size="22" font-weight="700" fill="#1565c0" text-anchor="middle">Eva Kit</text><text x="955" y="186" font-size="15" fill="#37474f" text-anchor="middle">อุปกรณ์หน้างาน</text><text x="955" y="240" font-size="15" fill="#37474f" text-anchor="middle">วัดค่า ตัดสินเอง</text><text x="955" y="264" font-size="15" fill="#37474f" text-anchor="middle">ตอบทุกคำสั่ง</text>
<g font-size="13" font-family="monospace" text-anchor="middle"><text x="335" y="94" fill="#e65100">หัวข้อของระบบ</text><text x="335" y="122" fill="#e65100">gateway/status</text><text x="335" y="174" fill="#ef6c00">…/in/eva</text><text x="335" y="207" fill="#ef6c00">…/in/ack</text><text x="335" y="240" fill="#ef6c00">…/out/cmd</text><text x="335" y="306" fill="#5e35b1">Modbus</text><text x="756" y="174" fill="#1565c0">…/telemetry</text><text x="756" y="207" fill="#1565c0">…/cmd</text><text x="756" y="240" fill="#1565c0">…/ack</text></g>
<g opacity="0"><animateMotion dur="10s" repeatCount="indefinite" path="M418 100 H270" keyPoints="0;0;1;1" keyTimes="0;0.030;0.120;1" calcMode="linear"/><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.025;0.035;0.120;0.130;1"/><rect x="-20" y="-14" width="40" height="28" rx="4" fill="#fff" stroke="#ef6c00" stroke-width="3"/><path d="M-20 -14 L0 2 L20 -14" fill="none" stroke="#ef6c00" stroke-width="3"/></g>
<g opacity="0"><animateMotion dur="10s" repeatCount="indefinite" path="M830 180 H682" keyPoints="0;0;1;1" keyTimes="0;0.060;0.160;1" calcMode="linear"/><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.055;0.065;0.160;0.170;1"/><rect x="-20" y="-14" width="40" height="28" rx="4" fill="#fff" stroke="#1565c0" stroke-width="3"/><path d="M-20 -14 L0 2 L20 -14" fill="none" stroke="#1565c0" stroke-width="3"/></g>
<g opacity="0"><animateMotion dur="10s" repeatCount="indefinite" path="M418 180 H270" keyPoints="0;0;1;1" keyTimes="0;0.180;0.270;1" calcMode="linear"/><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.175;0.185;0.270;0.280;1"/><rect x="-20" y="-14" width="40" height="28" rx="4" fill="#fff" stroke="#1565c0" stroke-width="3"/><path d="M-20 -14 L0 2 L20 -14" fill="none" stroke="#1565c0" stroke-width="3"/></g>
<g opacity="0"><animateMotion dur="10s" repeatCount="indefinite" path="M270 312 H418" keyPoints="0;0;1;1" keyTimes="0;0.290;0.350;1" calcMode="linear"/><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.285;0.295;0.350;0.360;1"/><circle r="9" fill="#7e57c2"/></g>
<g opacity="0"><animateMotion dur="10s" repeatCount="indefinite" path="M418 312 H270" keyPoints="0;0;1;1" keyTimes="0;0.360;0.420;1" calcMode="linear"/><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.355;0.365;0.420;0.430;1"/><circle r="9" fill="#b39ddb"/></g>
<g opacity="0"><animateMotion dur="10s" repeatCount="indefinite" path="M270 246 H418" keyPoints="0;0;1;1" keyTimes="0;0.450;0.540;1" calcMode="linear"/><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.445;0.455;0.540;0.550;1"/><rect x="-20" y="-14" width="40" height="28" rx="4" fill="#fff" stroke="#1565c0" stroke-width="3"/><path d="M-20 -14 L0 2 L20 -14" fill="none" stroke="#1565c0" stroke-width="3"/></g>
<g opacity="0"><animateMotion dur="10s" repeatCount="indefinite" path="M682 213 H830" keyPoints="0;0;1;1" keyTimes="0;0.560;0.640;1" calcMode="linear"/><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.555;0.565;0.640;0.650;1"/><rect x="-20" y="-14" width="40" height="28" rx="4" fill="#fff" stroke="#1565c0" stroke-width="3"/><path d="M-20 -14 L0 2 L20 -14" fill="none" stroke="#1565c0" stroke-width="3"/><text y="-22" font-size="13" font-family="monospace" fill="#1565c0" text-anchor="middle">{"cmd":"ack","id":5}</text></g>
<g opacity="0"><animateMotion dur="10s" repeatCount="indefinite" path="M830 246 H682" keyPoints="0;0;1;1" keyTimes="0;0.670;0.750;1" calcMode="linear"/><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.665;0.675;0.750;0.760;1"/><rect x="-20" y="-14" width="40" height="28" rx="4" fill="#fff" stroke="#2e7d32" stroke-width="3"/><path d="M-20 -14 L0 2 L20 -14" fill="none" stroke="#2e7d32" stroke-width="3"/><text y="30" font-size="13" font-family="monospace" fill="#2e7d32" text-anchor="middle">{"id":5,"ok":1}</text></g>
<g opacity="0"><animateMotion dur="10s" repeatCount="indefinite" path="M418 213 H270" keyPoints="0;0;1;1" keyTimes="0;0.780;0.860;1" calcMode="linear"/><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.775;0.785;0.860;0.870;1"/><rect x="-20" y="-14" width="40" height="28" rx="4" fill="#fff" stroke="#2e7d32" stroke-width="3"/><path d="M-20 -14 L0 2 L20 -14" fill="none" stroke="#2e7d32" stroke-width="3"/></g>
<g opacity="0"><animateMotion dur="10s" repeatCount="indefinite" path="M270 128 H418" keyPoints="0;0;1;1" keyTimes="0;0.890;0.970;1" calcMode="linear"/><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.885;0.895;0.970;0.980;1"/><rect x="-20" y="-14" width="40" height="28" rx="4" fill="#fff" stroke="#ef6c00" stroke-width="3"/><path d="M-20 -14 L0 2 L20 -14" fill="none" stroke="#ef6c00" stroke-width="3"/></g>
</svg>
</div>
<div class="credit">สาธิต 2 นาที เปิดแผงข้อความ MQTT ไว้ตลอด · ภาพจาก BENTO Scene</div>
</div>
<div>
<ol class="steps">
<li><span>ก่อนจับเวลา ตรวจว่า Scene เดิน, reTerminal LIVE, Eva LIVE (สองชื่อในรายการบอร์ด), หน้าแอปส่งต่อ <b>เปิด</b></span></li>
<li><span>เปิดแผงข้อความ MQTT ไว้ตลอด (<b>แผงช่าง</b> รูปประแจ) แล้วเริ่มจับเวลา</span></li>
<li><span>ใน Scene แผง <b>เหตุขัดข้อง</b> กดปุ่มเหตุที่เห็นผลเร็ว (เช่น ม่านแสง)</span></li>
<li><span>หมุนลูกบิดบน Eva จนอันตราย</span></li>
<li><span>บนจอ reTerminal แตะรับทราบของ Scene แล้วกด <b>F1</b> รับทราบของ Eva</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> reTerminal แสดงทั้งสองเหตุ, แผงข้อความมีแถว <code>ack</code> จาก Eva</div>
<div class="no"><b>ไม่มีบอร์ด:</b> ทำเหตุในแผง <b>เหตุขัดข้อง</b> แล้วดูผลบน Scene กับ Emulator (PSoC Edge Eval Kit และ BENTO RPi (reTerminal)) แล้วชี้ 6 ขั้นบนผังซ้ายว่าวิ่งผ่านหัวข้อไหน · ขั้นที่ใช้ reTerminal จริง ดูภาพสำรองที่โค้ชเปิด</div>
</div>
</div>

<div class="tip">ซ้อมคนเดียว 1 รอบพร้อมจับเวลาก่อน, ใช้เวลาเกิน 2 นาที ให้ดูว่าขั้นไหนช้า</div>

---
## งานรวม (2/2) ต้นแบบ v0: ตัดสาย รีเซ็ต แล้วชี้เส้นทาง

<div class="play">
<div>
<div class="shot"><img src="img/guide/rb_eva_local_03.webp" alt="บอร์ดสองตัวขึ้นในรายการพร้อมกัน" style="max-height:170px"></div>
<div class="credit">สาธิต 2 นาที เปิดแผงข้อความ MQTT ไว้ตลอด · ภาพจาก BENTO Scene</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 5">
<li><span>ปิดแท็บหน้าแอปส่งต่อ 10 วินาที ป้าย Eva บน reTerminal ขึ้น <b>Eva: ข้อมูลขาด</b> (ไม่ใช่ปกติ และไม่ใช่ 0 ตรงกับภารกิจ <code>stale_gauge</code> <code>stale_not_normal</code> <code>fail_safe_soil</code> · <code>stale_gauge</code> กับ <code>fail_safe_soil</code> ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 · <code>stale_not_normal</code> ของ <code>hmi-healthcare-scene-mid</code> ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10)</span></li>
<li><span>เปิดแท็บกลับ (Cmd+Shift+T, Windows Ctrl+Shift+T) ป้าย Eva กลับมา</span></li>
<li><span>กด <b>รีเซ็ตระบบ</b> ใน Scene ทุกจอกลับปกติ</span></li>
<li><span>ชี้ในใบงาน dt-4 ว่าแต่ละขั้นวิ่งผ่านหัวข้อไหน</span></li>
</ol>
<div class="boss"><b>ควรเห็น:</b> ป้าย Eva ขึ้น <b>Eva: ข้อมูลขาด</b> แล้วกลับมาเมื่อเปิดแท็บ · <b>ผ่านเมื่อ:</b> ครบทุกขั้นใน 2 นาที (ไม่มีบอร์ด: ชี้เส้นทางครบบนผัง) และ dt-4 ข้อ 1, 2 และเช็กลิสต์ v0 ข้อ 1, 2, 3, 5</div>
</div>
</div>

<div class="tip">① ซ้อมคนเดียว 1 รอบพร้อมจับเวลา ② ขั้นไหนพัง บอกได้ว่าพังตรงไหนและเห็นจากแถวไหน ยังนับว่าเข้าใจระบบ ③ ให้เพื่อนสายเดียวกันช่วยดูแผงข้อความระหว่างซ้อม</div>

---

## ความสามารถเพิ่มเติม (ไม่บังคับ) ทำเพิ่มถ้าเสร็จเร็ว

<div class="trio">
<figure><img src="img/ex/hmi-ai-machine-vibration.webp" alt="จอสุขภาพเครื่องจักรจากการสั่น"><figcaption><b>เพิ่มเติม 1</b> <span class="dev eva">Eva เท่านั้น</span> ผล AI ขึ้นป้าย: ส่งไป <code>&lt;PREFIX&gt;device/&lt;รหัส&gt;/ai/inference</code> ตาม <code>ai_payload()</code> เปิดสวิตช์ในตัวจำลองอุปกรณ์ อธิบายแท็ก <b>ลิงก์ยังไม่ยืนยัน</b></figcaption></figure>
<figure><img src="img/ex/aiot-s12-04-heartbeat-and-alert.webp" alt="จอ heartbeat และ alert"><figcaption><b>เพิ่มเติม 2</b> <span class="dev ret">reTerminal</span> รู้เมื่อ Eva เงียบ: ไม่มี telemetry เกิน 15 วินาที ขึ้น "Eva Kit ขาดการติดต่อ" (อิง <code>aiot-s12-04</code> และ <code>aiot-s12-05</code> · ไม่มีบอร์ด: กด Stop ที่แท็บ Emulator ของ Eva) ภารกิจที่ตรงเรื่องนี้: <code>stale_gauge</code> (ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 โดยตัวอย่างคือ <code>hmi-environment-scene-mid</code>) <code>stale_not_normal</code> (ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 โดยตัวอย่างคือ <code>hmi-healthcare-scene-mid</code>)</figcaption></figure>
<figure><img src="img/ex/aiot-s04-13-confirm-before-acting.webp" alt="จอสั่งของจริงต้องยืนยันก่อน"><figcaption><b>เพิ่มเติม 3</b> คำสั่งที่สอง <code>{"cmd":"set","warn":60,"id":n}</code> พร้อมหน้าต่างยืนยันก่อนส่ง แสดงผลจาก <code>…/ack</code></figcaption></figure>
</div>

<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=hmi-ai-machine-vibration" target="_blank">hmi-ai-machine-vibration</a> · <a href="https://ide.bentoedge.com/?example=aiot-s12-04-heartbeat-and-alert" target="_blank">aiot-s12-04-heartbeat-and-alert</a> · <a href="https://ide.bentoedge.com/?example=aiot-s04-13-confirm-before-acting" target="_blank">aiot-s04-13-confirm-before-acting</a></div>

---

## ผสมจริง + จำลอง ขั้น B: สั่งเครื่องจำลองด้วย Eva Kit

<div class="quest"><b class="lv">ผสมจริง + จำลอง</b> บอร์ด Eva สั่งอุปกรณ์จำลองของระบบ<br><b>ทำ:</b> ภารกิจกลุ่มเครื่องจักร <code>curtain_stop</code> (ผลโค้ชเฉลยบนจอ) ใช้ Eva Kit สั่งเครื่องจำลองหยุด ส่วนสายอื่นหาภารกิจที่ Eva สั่งได้ในตารางสนามของฉัน แล้วชี้ว่าอุปกรณ์ไหนในระบบเป็นของจำลอง · ไม่มีบอร์ด: ใช้ Eva Kit ใน Emulator แทน<br><b>ผ่านเมื่อ:</b> ชี้ได้ว่าอุปกรณ์ไหนถูกสั่ง และป้ายอุปกรณ์นั้นยังเป็น <b>จำลอง</b></div>

<div class="tip">ป้าย <b>จริง</b> / <b>จำลอง</b> และคอลัมน์ <b>ที่มา</b> บอกว่าค่ามาจากไหน ขั้นเต็มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/HYBRID_th.md" target="_blank">ผสมจริง + จำลอง</a> ขั้น D (แทน gateway หรือ PLC) จะมาทีหลัง</div>

---

## ใช้โบรกเกอร์ห้องเรียน broker.bentoedge.com

<div class="quest"><b class="lv">โบรกเกอร์ห้องเรียน</b> ค่าเริ่มต้นของคาบนี้: Eva Kit และ reTerminal ใช้ broker ของ Scene ที่จับคู่ ไม่ต้องพิมพ์ broker (หน้าแอปคาบ 12 ใช้โหมด <code>class</code> ได้)<br><b>ทางเลือก ส่ง Eva Kit เข้า <code>broker.bentoedge.com</code> ด้วย TLS พอร์ต <code>8886</code>:</b> เตรียมชื่อผู้ใช้จากหน้า <code>/me</code> กับรหัสผ่านบนบัตร (รหัสหาย กด <b>ขอรหัสผ่าน MQTT ใหม่</b> ที่ <code>/me</code> รหัสใหม่แสดงครั้งเดียว รหัสเก่าใช้ไม่ได้) และ Eva Kit ต้องเฟิร์มแวร์ 1.13.4 ขึ้นไป · ไม่มีบอร์ด: ข้ามหน้านี้ได้ กิจกรรม 2 บน Emulator ไม่ต้องใช้ broker
<ol style="margin:.2em 0 .2em 1.2em">
<li>ใน <code>s11_eva_field_node.py</code> เปลี่ยน <code>USE_CLASS_BROKER = False</code> เป็น <code>True</code></li>
<li>กด <b>Program to Device</b></li>
<li>จอ Eva Kit ขึ้นฟอร์ม <b>บัญชีโบรกเกอร์ห้องเรียน</b> แตะช่อง <b>ชื่อผู้ใช้</b> แล้วพิมพ์ชื่อผู้ใช้</li>
<li>แตะช่อง <b>รหัสผ่าน</b> แล้วพิมพ์รหัสผ่าน แล้วแตะ <b>เชื่อมต่อ</b></li>
</ol>
<b>ผ่านเมื่อ:</b> บอกได้ว่าข้อมูลของทีมวิ่งผ่าน broker ไหน (ส่งเข้า <code>bento/&lt;ชื่อผู้ใช้&gt;/elder/dev/&lt;ชื่อบอร์ด&gt;/...</code>), รหัสผิด จอขึ้น "ต่อไม่ได้ รหัสผิดหรือไม่มีสิทธิ์ รันใหม่" ลองได้ครั้งเดียวต่อรหัสที่พิมพ์ ให้กด <b>Program to Device</b> ใหม่</div>

<div class="tip">ทางหลักคือ TLS พอร์ต <code>8886</code> (ใบรับรองสาธารณะ ไม่ต้องติดตั้งไฟล์) ใช้ได้กับ Eva Kit · reTerminal โมดูล MQTT ใช้พอร์ต <code>1884</code> (ไม่เข้ารหัส) โค้ชบอกค่าที่ใช้ · Eva Kit ต้องเฟิร์มแวร์ 1.13.4 ขึ้นไป เฉพาะ <code>broker.bentoedge.com</code> เก่ากว่านั้นใช้ทางสำรอง <code>1884</code> (ไม่เข้ารหัส) <code>mosquitto</code> และ Python (paho 2) ใช้ได้ทั้งสองพอร์ต ส่วน MQTT Explorer ให้ใช้ทางจับคู่กับ Scene ตามเดิม หน้าเว็บใช้ <code>wss</code> <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/CLASS_BROKER_th.md" target="_blank">ค่าที่ต้องใช้ topic และเมื่อต่อไม่ได้</a></div>

---

## สนามของฉัน: ทำภารกิจของกลุ่ม

<div class="cols"><div>

<div class="quest"><b class="lv">หน้างานของกลุ่ม</b> รันตัวอย่างของกลุ่มบน Emulator (หรือบนบอร์ดถ้าพร้อม) และให้ภารกิจตัดสิน<br><b>ทำ:</b> กลุ่ม A และ B ใช้ <code>-scene-basic</code> กลุ่ม C และ D ใช้ระดับกลาง กลุ่ม A เปิดสวิตช์ 0 และ 1 ของ PLC ก่อนเริ่ม · <code>hmi-machine-control-scene-basic</code> (กลุ่ม A) ค้นไม่เจอบน Eva Kit และ <code>hmi-farm-scene-basic</code> (กลุ่ม B) ถูกซ่อนบน Eva Kit เพราะหน่วยความจำภาพ ให้เปิดด้วยลิงก์ <code>?example=</code> แล้วรันบน Emulator (แท็บลิงก์ไม่ได้ Connected กับบอร์ด)<br><b>ควรเห็น:</b> ชื่อบอร์ดขึ้นในแผงต่อบอร์ด และการ์ดภารกิจขึ้นผลพร้อมเหตุผล (ผลของกลุ่ม โค้ชเฉลยบนจอ) · <b>ผ่านเมื่อ:</b> มีภาพผลภารกิจพร้อมเหตุผลของกลุ่มตัวเอง</div>

<div class="tip">สี่ขั้นทุกคาบ: ① ทายจากการ์ดภารกิจ ② คลิก <code>on_&lt;id&gt;()</code> ในแผง OUTLINE แล้วรันบนบอร์ดหรือ Emulator ที่ต่อ Scene ③ แก้ให้เป็นของฉัน ④ ให้ภารกิจตัดสิน ตารางกลุ่มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/MY_SCENE_th.md" target="_blank">สนามของฉัน</a></div>

</div><div class="c40">
<div class="shot"><img src="img/course/myscene-s11-eva-mc.webp" alt="bento-mc-basic ภารกิจม่านแสง ผ่าน 1 นาที" style="max-height:200px"></div>
<div class="shot"><img src="img/course/myscene-s11-eva-farm.webp" alt="bento-farm-basic ภารกิจเซนเซอร์ดิน ผ่าน 14.3 วินาที" style="max-height:200px"></div>
<div class="credit">ภาพตัวอย่างหน้าตาผลภารกิจจาก BENTO Scene 0.6.9 (รุ่นเก่ากว่าที่ใช้ในห้อง) บน: กลุ่ม A ล่าง: กลุ่ม B</div>
</div></div>

---

## ติดขัด? อาการที่เจอบ่อย

| อาการ | ลองทำ |
|---|---|
| Eva Kit ค้าง SIM | `SCENE_IP` ว่าง · Wi-Fi คนละวง · ต่อจากการ์ด Wi-Fi Setting ใหม่ |
| สองบอร์ดผลัดกันหลุด | client id ซ้ำ (กติกาข้อ 4) |
| reTerminal ไม่เห็นค่าจาก Eva | หน้าแอปส่งต่อปิดอยู่ · `ret=` ไม่ตรงชื่อที่จับคู่ · สะกด topic ไม่ตรง · ลืม `listen()` |
| reTerminal หลุดหลัง subscribe หรือตอนแตะ | ฟังหรือส่งในพื้นที่ของ Eva ใช้ `…/ret-07/in/eva` และ `…/ret-07/out/cmd` |
| มี `…/cmd` แต่ไม่มี `…/ack` | Eva ไม่ได้ subscribe `…/cmd` หรือ JSON ผิด (ดู `L["bad"]`) |
| ภารกิจเคยผ่านแต่ตอนนี้ไม่ผ่าน | ลูปช้าลงจนอ่านไม่ทัน · ฟังก์ชันส่งคำเตือนเดิมถูกลบ |
| อยากให้ Eva อ่าน PLC เอง | ทำไม่ได้ Eva Kit ไม่มี Modbus ให้ reTerminal อ่าน PLC แล้ว Eva ส่งค่าทาง MQTT |

<div class="warn">ข้อมูลหาย จอต้องขึ้น "ไม่ทราบ" หรือ "ยังไม่มีข้อมูล / No data yet" <b>ห้ามขึ้น 0</b></div>

---

## Design Thinking: Prototype

<div class="cols">
<div>
<div class="dt">

ใบงาน `design-thinking/dt-4-prototype_th.md`

1. **ผังข้อมูล:** เติมชื่อ topic จริง (วันนี้ Mobile App ทำหน้าที่ส่งต่อ ส่วนจอผู้จัดการไว้คาบ 12)
2. **ตาราง topic:** ใช้ตารางจากกิจกรรม 1
3. **เช็กลิสต์ v0:** ติ๊กตามที่สาธิตในงานรวม
4. **สิ่งที่ยังปลอมอยู่:** ลูกบิดแทนเซนเซอร์ · ภารกิจแทนเหตุจริง · ผล Edge AI ที่ยืมจากตัวอย่าง (ถ้าใช้)
5. **1 ประโยค:** "ต้นแบบ v0 ช่วย __(คน)__ ให้รู้ __(อะไร)__ เร็วขึ้นจาก __ เป็น __"

</div>
</div>
<div class="c40">
<div class="fig"><img src="img/guide/fnd_bigpicture_th.svg" alt="ผังข้อมูล ใครส่งอะไรให้ใคร" style="background:#fff;max-height:240px;width:100%;object-fit:contain"></div>
<div class="tip">ต้นแบบ v0 หยาบได้ ขอให้ข้อมูลผ่านครบ 1 เส้นทาง และเรารู้ว่าส่วนไหนยังปลอม</div>
</div>
</div>

---

<!-- clip:begin -->
## คลิปประจำสัปดาห์ที่ 11: คลิปลงมือ

<div class="clip"><b>โจทย์</b> ต้นแบบ v0 ของคุณ: ค่าจาก Eva Kit ไปถึงจอ reTerminal ผ่าน Scene และคำสั่ง 1 คำสั่งกลับไปถึงบอร์ดจนได้ ack เล่าว่าคุณตรวจ topic ตามกติกา 7 ข้ออย่างไร และ topic ตัวไหนเคยผิดกติกา ทำคลิป ยาวไม่เกิน 2:00 นาที · แนะนำแนวตั้ง 9:16 (แนวนอนก็ได้) ส่งที่ space.bentoedge.com ส่งก่อนคาบ 12</div>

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
<div class="shot"><img src="img/guide/rb_eva_local_03.webp" alt="แผงต่อบอร์ดของ Scene มีบอร์ดสองตัวขึ้นพร้อมกัน" style="max-height:250px;background:#fff"></div>
<div class="credit">ภาพตัวอย่าง: Eva Kit กับ reTerminal ขึ้นในรายการบอร์ดพร้อมกัน</div>
</div>
</div>

<div class="tip"><b>เล่าครบ 4 เรื่องในการ์ดข้างบน</b><br>ห้ามมีรหัส Wi-Fi รหัสผ่าน หรือข้อมูลส่วนตัวของคนอื่น <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/clips/README_th.md" target="_blank">อ่านกติกาเต็ม</a></div>

---

<!-- clip:end -->

<!-- video:juq_l70Vg1w -->
## การบ้าน ดูวิดีโอ: MQTT Topic Best Practices | MQTT Essentials Part 6

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/juq_l70Vg1w" title="MQTT Topic Best Practices | MQTT Essentials Part 6" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>MQTT Topic Best Practices | MQTT Essentials Part 6</b><br>ช่อง HiveMQ · ราว 6 นาที<br><a href="https://www.youtube.com/watch?v=juq_l70Vg1w" target="_blank" rel="noopener">youtube.com/watch?v=juq_l70Vg1w</a></p>
<p><b>ดูอะไร:</b> ดูหลักตั้งชื่อ topic เป็นลำดับชั้น ไม่มีช่องว่าง และไม่ขึ้นต้นด้วย /</p>
<p><b>ดูแล้วตอบ:</b> ชื่อ topic ของทีมเราอ่านแล้วรู้ไหมว่ามาจากหน้างานไหน อุปกรณ์ไหน และเป็นค่าอะไร</p>
</div>
</div>

---

<!-- /video:juq_l70Vg1w -->

<!-- video:2EsrWOFPmc4 -->
## การบ้าน ดูวิดีโอ: MQTT Keep Alive And Client Takeover | MQTT Essentials Part 11

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/2EsrWOFPmc4" title="MQTT Keep Alive And Client Takeover | MQTT Essentials Part 11" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>MQTT Keep Alive And Client Takeover | MQTT Essentials Part 11</b><br>ช่อง HiveMQ · ราว 6 นาที<br><a href="https://www.youtube.com/watch?v=2EsrWOFPmc4" target="_blank" rel="noopener">youtube.com/watch?v=2EsrWOFPmc4</a></p>
<p><b>ดูอะไร:</b> สังเกตว่า client id ซ้ำกันทำให้ตัวที่ต่อก่อนโดนเตะออก</p>
<p><b>ดูแล้วตอบ:</b> ถ้าสองบอร์ดในห้องใช้ client id เดียวกัน อาการที่เราจะเห็นในแผงข้อความคืออะไร</p>
</div>
</div>

---

<!-- /video:2EsrWOFPmc4 -->

<!-- video:mmq4zAJjO-I -->
## การบ้าน ดูวิดีโอ: MQTT 5: Request Response Pattern | MQTT 5 Essentials part 8

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/mmq4zAJjO-I" title="MQTT 5: Request Response Pattern | MQTT 5 Essentials part 8" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>MQTT 5: Request Response Pattern | MQTT 5 Essentials part 8</b><br>ช่อง HiveMQ · ราว 5 นาที<br><a href="https://www.youtube.com/watch?v=mmq4zAJjO-I" target="_blank" rel="noopener">youtube.com/watch?v=mmq4zAJjO-I</a></p>
<p><b>ดูอะไร:</b> ดูรูปแบบส่งคำสั่งไปหัวข้อหนึ่ง แล้วรอคำตอบรับในอีกหัวข้อหนึ่ง</p>
<p><b>ดูแล้วตอบ:</b> คำสั่งของเราจะรู้ได้อย่างไรว่าปลายทางรับแล้วและทำแล้ว ไม่ใช่แค่ส่งถึง broker</p>
</div>
</div>

---

<!-- /video:mmq4zAJjO-I -->

## สรุปท้ายคาบ (5 นาที)

```
s11 | กิจกรรม _/5 | มั่นใจ _/5 | v0: Eva ☐ reTerminal ☐ Scene ☐ ภารกิจ ☐ | ติด: ________ | คาบหน้าจะลอง: ________
```

<div class="cols">
<div>

**วันนี้ได้อะไร**

<div class="anim-in">
<p>กติกา 7 ข้อที่ทุกบอร์ดในหน้างานต้องทำตาม</p>
<p>สร้างครั้งเดียว ใช้ซ้ำ: topic วิดเจ็ต และ client id</p>
<p>คำสั่งต้องมี <code>id</code> และ <code>ack</code></p>
<p>รวมระบบแล้วต้องพิสูจน์ว่าของเดิมยังผ่าน</p>
</div>

</div>
<div class="c45">

**คาบหน้า (คาบ 12)**

**Mobile App ฝั่งผู้จัดการ:** เว็บแอปบนมือถือที่รับค่าจริงจากหัวข้อของเรา และสั่งได้ 1 คำสั่งอย่างปลอดภัย

<div class="tip">ก่อนคาบหน้า: เขียนว่าผู้จัดการของหน้างานเราอยากรู้อะไร 3 อย่าง</div>

</div>
</div>
