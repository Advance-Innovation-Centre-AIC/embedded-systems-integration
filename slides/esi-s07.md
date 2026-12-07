---
marp: true
theme: default
paginate: true
transition: fade
header: "[หน้าหลักคอร์ส](../index.html#s07)"
title: "คาบที่ 7 สายสนาม Modbus TCP และ Eva ถึง reTerminal: Embedded Systems Integration"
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

![bg right:44% vertical contain](img/ex/modbus-tank-pump.webp)
![bg contain](img/ex/modbus-motor-faceplate.webp)

# คาบ 07 สายสนาม

## Modbus TCP บน reTerminal + ค่าจาก Eva Kit ทาง MQTT บน broker.bentoedge.com

> **ค่าไม่สด จอต้องบอก** อย่าปล่อยให้จอโชว์ค่าเก่าเหมือนเป็นค่าปกติ

Embedded Systems Integration · คาบ 7 / 15

---

## วันนี้เราจะได้อะไร

| ภาพ | วันนี้ทำอะไร | ใช้จริงที่ไหน |
|---|---|---|
| <img src="img/ex/modbus-tank-pump.webp" alt="จอสถานีสูบน้ำ T-201 ระดับน้ำ 51.8 เปอร์เซ็นต์ ระดับตั้ง 60 ปุ่มปั๊มเปิดปิด" style="height:40px;filter:none"> | **กิจกรรม 1 ดูปั๊มตัดสินใจเอง** · <code>modbus-tank-pump</code> | ผู้คุมสถานีสูบน้ำรู้ว่าปั๊มหยุดเพราะ PLC สั่ง ไม่ใช่จอพัง |
| <img src="img/course/s06-regbrowser-plain.webp" alt="จอดูทุก register ของ PLC 8 แถว ค่าดิบและค่าที่แปลงแล้ว" style="height:40px;filter:none"> | **ลองเล่น ดูค่าดิบเทียบค่าที่แปลงแล้ว** · <code>modbus-register-browser</code> | ช่างเปิดตารางรีจิสเตอร์ของ PLC ดูก่อนต่อจอ |
| <img src="img/course/s06-face-plain.webp" alt="จอมอเตอร์สายพาน M-101 ความเร็ว 110 ขวดต่อนาที กระแส 9.4 A ป้าย SIM" style="height:40px;filter:none"> | **กิจกรรม 2 อ่านตารางรีจิสเตอร์สี่ชนิด** · <code>modbus-tank-pump</code> และ <code>modbus-motor-faceplate</code> (อ่านใน Emulator เท่านั้น ไม่มีบน Eva Kit) | ช่างอ่านค่าดิบ 74 ของมอเตอร์ว่าคือ 7.4 A |
| <img src="img/course/s06-eva-plain.webp" alt="จอ Eva Kit อุปกรณ์ภาคสนาม eva-00 ป้าย LIVE ส่งค่าลูกบิดทุก 2 วินาที" style="height:40px;filter:none"> | **กิจกรรม 3 ส่งค่าจาก Eva Kit ไปจอ reTerminal** · <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s07-modbus-link/examples/eva_field_node.py" target="_blank"><code>eva_field_node.py</code></a> (ต้นแบบ <code>aiot-s10-08-real-sensor-leaves-the-board</code>) | ตัวส่งหน้างานส่งระดับน้ำไปจอห้องควบคุม |
| <img src="img/course/s06-ret-stale-plain.webp" alt="จอ reTerminal ป้ายขาด ข้อความข้อมูลขาด ไปดูที่หน้างาน" style="height:40px;filter:none"> | **กิจกรรม 4 ทำให้จอบอกว่าข้อมูลขาด** · <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s07-modbus-link/examples/reterminal_panel.py" target="_blank"><code>reterminal_panel.py</code></a> · ภารกิจ Scene ที่เกี่ยวข้อง <code>plc_offline</code> (ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 โดยตัวอย่างคือ <code>hmi-farm-scene-mid</code> อ่านและรันใน Emulator เท่านั้น ไม่ใช่ไฟล์นี้) | จอห้องควบคุมไม่โชว์ค่าเก่าเหมือนเป็นค่าปกติ |
| <img src="img/ex/modbus-line-overview.webp" alt="จอภาพรวมสายการผลิต L-3 งานดี งานเสีย กำลังไฟ" style="height:40px;filter:none"> | **งานรวม เพิ่มค่าใหม่ 1 ค่าแล้ววาดแผนที่ข้อมูล** · เพิ่มเติม <code>modbus-line-overview</code> (ไม่มีบน Eva Kit) | ทำจอสายงานของเราให้บอกที่มาของทุกตัวเลข |

<div class="timeline">
<div style="flex:20;background:#546e7a"><b>0:00</b>คลิปเพื่อน<br>สุ่มถามสด</div>
<div style="flex:30;background:#00897b"><b>0:20</b>โค้ชสาธิต<br>ปูพื้น + ลองเล่น</div>
<div style="flex:45;background:#1e88e5"><b>0:50</b>กิจกรรม 1 → 2<br>Modbus</div>
<div style="flex:10;background:#ff9f1c"><b>1:35</b>พัก</div>
<div style="flex:35;background:#8e24aa"><b>1:45</b>กิจกรรม 3 → 4<br>Eva → reTerminal</div>
<div style="flex:25;background:#c62828"><b>2:20</b>งานรวม<br>สายสนาม</div>
<div style="flex:15;background:#37474f"><b>2:45</b>DT<br>สรุปท้ายคาบ</div>
</div>

<div class="credit">ทำบน BENTO Emulator ได้ทุกขั้น · ขั้นที่ใช้ reTerminal โค้ชสาธิต มีภาพสำรอง · Eva Kit ไม่มี Modbus (ใช้ MQTT) · ใบงาน sessions/s07-modbus-link/README.md</div>

---

## เริ่มตรงไหนดี เลือกประตูที่ถนัด

<div class="trio anim-in">
<figure><img src="img/ex/modbus-tank-pump.webp" alt="จอสถานีสูบน้ำ"><figcaption style="font-size:.8em"><b>ลงมือก่อน</b> เปิด <a href="https://ide.bentoedge.com/?example=modbus-tank-pump" target="_blank"><code>modbus-tank-pump</code></a> กด <b>Open in Python</b> แล้วกด <b>▶ Run on Emulator</b> ได้เลย ไม่ต้องมีบอร์ด (PLC จำลองอยู่ในไฟล์)<br><small>ครั้งแรกที่เปิด IDE จะมีหน้า EULA ให้กดยอมรับก่อน</small></figcaption></figure>
<figure><img src="img/guide/fnd_registers_th.svg" alt="แผนที่รีจิสเตอร์สี่ตารางของ PLC ในฟาร์มผัก" style="background:#fff"><figcaption style="font-size:.8em"><b>อ่านหลักก่อน</b> อ่านหน้า "รีจิสเตอร์สี่ชนิดของ Modbus" หน้าเดียว แล้วค่อยเริ่มกิจกรรม 1</figcaption></figure>
<figure><img src="img/course/s06-face-plain.webp" alt="จอมอเตอร์สายพาน M-101 ความเร็ว 110 ขวดต่อนาที กระแส 9.4 A ป้าย SIM"><figcaption style="font-size:.8em"><b>ดูตัวอย่างก่อน</b> จอมอเตอร์ <code>modbus-motor-faceplate</code> (เปิดอ่านใน Emulator ได้ ไม่มีบน Eva Kit) บอกตัวเองว่ามันตอบคำถามอะไรให้คนหน้าเครื่อง</figcaption></figure>
</div>

<div class="tip">ถ้าใช้เครื่องมือ AI ช่วยเขียน: ก่อนส่ง ชี้ให้เพื่อนดูได้ว่า 3 บรรทัดสำคัญทำอะไร (ตาราง <code>REGISTERS</code> · <code>fresh = age &lt; STALE_MS</code> · <code>client_id</code>)</div>

<div class="no">ติดแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย</div>

---

## ทำไมต้องสนใจ: กดเปิดปั๊มแล้ว ปั๊มหยุดเอง

<div class="cols">
<div class="c55">
<div class="shot"><img src="img/guide/ep_farm_plc_state.webp" alt="BENTO Scene ฟาร์มผัก แผงรีจิสเตอร์ PLC ขณะเหตุขัดข้องทำงาน" style="max-height:400px"></div>
<div class="credit">ภาพจาก BENTO Scene · ฟาร์มผักกับแผงรีจิสเตอร์ PLC (คู่มือ BENTO Scene)</div>
</div>
<div>
<div class="think">

คนหน้างานสั่ง **เปิดปั๊ม** บนจอ ปั๊มเดินอยู่ครู่หนึ่งแล้ว **หยุดเอง** ทั้งที่จอยังบอกว่าคำสั่งปั๊ม "เปิด"

จอพัง? หรือมีใครอีกคนตัดสินใจอยู่?

</div>
<div class="goal">

ในตู้ควบคุม **PLC เป็นคนตัดสินใจ** บอร์ดของเราแค่ตั้งค่าและเฝ้าดู ถ้าไม่รู้ว่าใครตัดสิน เราจะไล่แก้ผิดที่ทั้งวัน

</div>
</div>
</div>

---

## วันนี้ใครคุยกับใคร ทางไหน

<div class="fig">
<svg viewBox="0 0 1100 390" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:390px" role="img" aria-label="Eva Kit ส่งค่าทาง MQTT ผ่าน broker.bentoedge.com ไป reTerminal reTerminal ส่งคำรับทราบกลับ และคุยกับ PLC ด้วย Modbus TCP">
<g fill="none" stroke-width="4"><path d="M220 150 C 330 150 360 70 450 70" stroke="#ffb74d" stroke-dasharray="9 7"/><path d="M650 70 C 740 70 770 150 860 150" stroke="#ffb74d" stroke-dasharray="9 7"/><path d="M860 180 C 760 180 740 110 650 110" stroke="#ef6c00" stroke-width="2.5" stroke-dasharray="4 5"/><path d="M450 110 C 360 110 330 180 220 180" stroke="#ef6c00" stroke-width="2.5" stroke-dasharray="4 5"/><path d="M960 220 V286" stroke="#78909c"/></g>
<rect x="20" y="110" width="200" height="110" rx="16" fill="#e3f2fd" stroke="#1e88e5" stroke-width="4"/>
<text x="120" y="152" font-size="22" font-weight="700" fill="#1565c0" text-anchor="middle">Eva Kit</text>
<text x="120" y="178" font-size="14" fill="#37474f" text-anchor="middle">ลูกบิด + แผ่นสัมผัส</text>
<text x="120" y="204" font-size="13" font-family="monospace" fill="#37474f" text-anchor="middle">TLS 8886 · บัญชีของเรา</text>
<rect x="450" y="30" width="200" height="110" rx="16" fill="#ede7f6" stroke="#5e35b1" stroke-width="4"/>
<text x="550" y="74" font-size="17" font-weight="700" fill="#4527a0" text-anchor="middle">broker.bentoedge.com</text>
<text x="550" y="100" font-size="15" fill="#37474f" text-anchor="middle">ต้องมีบัญชี · พื้นที่ของเรา</text>
<rect x="860" y="110" width="210" height="110" rx="16" fill="#e0f2f1" stroke="#00897b" stroke-width="4"/>
<text x="965" y="152" font-size="22" font-weight="700" fill="#00695c" text-anchor="middle">reTerminal</text>
<text x="965" y="178" font-size="14" fill="#37474f" text-anchor="middle">จอหน้างาน · client</text>
<text x="965" y="204" font-size="13" font-family="monospace" fill="#37474f" text-anchor="middle">1884 · บัญชีของเรา</text>
<rect x="860" y="288" width="210" height="90" rx="14" fill="#eceff1" stroke="#455a64" stroke-width="4"/>
<text x="965" y="326" font-size="21" font-weight="700" fill="#37474f" text-anchor="middle">PLC · server</text>
<text x="965" y="354" font-size="14" fill="#37474f" text-anchor="middle">ในไฟล์ (SIM) หรือใน Scene</text>
<text x="985" y="262" font-size="15" font-weight="700" fill="#455a64">Modbus TCP</text>
<g font-size="14" font-family="monospace" paint-order="stroke" stroke="#fff" stroke-width="5">
<text x="240" y="92" fill="#e65100">…/eva-07/field</text><text x="690" y="92" fill="#e65100">…/eva-07/field</text>
<text x="680" y="200" fill="#bf360c">…/eva-07/ack</text><text x="250" y="214" fill="#bf360c">…/eva-07/ack</text>
</g>
<g><animateMotion dur="4s" repeatCount="indefinite" path="M220 150 C 330 150 360 70 450 70 L650 70 C 740 70 770 150 860 150"/><rect x="-34" y="-13" width="68" height="26" rx="5" fill="#fff" stroke="#ef6c00" stroke-width="2.5"/><text y="5" font-size="12" font-family="monospace" fill="#e65100" text-anchor="middle">level 62</text></g>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.55;0.56;0.95;0.96;1"/><animateMotion dur="8s" repeatCount="indefinite" path="M860 180 C 760 180 740 110 650 110 L450 110 C 360 110 330 180 220 180" keyPoints="0;0;1;1" keyTimes="0;0.56;0.95;1" calcMode="linear"/><rect x="-28" y="-12" width="56" height="24" rx="5" fill="#ef6c00"/><text y="5" font-size="12" font-weight="700" fill="#fff" text-anchor="middle">ack 3</text></g>
<g><animateMotion dur="1.6s" repeatCount="indefinite" path="M945 222 V286"/><circle r="7" fill="#455a64"/></g>
<g><animateMotion dur="1.6s" repeatCount="indefinite" path="M975 286 V222"/><circle r="7" fill="#90a4ae"/></g>
<text x="20" y="300" font-size="17" fill="#37474f">MQTT: ส่งเข้า topic ของเรา (bento/&lt;ชื่อผู้ใช้&gt;/...) broker ถ่ายสำเนาให้ผู้ฟัง</text>
<text x="20" y="330" font-size="17" fill="#37474f">Modbus: ถาม 1 ตอบ 1 · PLC ไม่เคยพูดก่อน</text>
<text x="20" y="360" font-size="15" fill="#78909c">client id ต้องไม่ซ้ำกันในบัญชีเดียว ซ้ำเมื่อไร broker เตะตัวเก่าออก</text>
</svg>
</div>

ดูตามลูกศร Eva Kit ส่งค่าทาง MQTT ผ่าน broker ไปที่ reTerminal แล้ว reTerminal ส่งคำรับทราบกลับ และถาม PLC ด้วย Modbus TCP

<div class="credit">คอร์สนี้ให้ reTerminal อ่าน PLC (ตัวอย่าง Modbus ไม่มีบน Eva Kit จึงใช้ Eva วัดค่าแล้วส่ง MQTT) · Eva Kit ใช้ TLS พอร์ต 8886 · reTerminal ไม่มี TLS จึงใช้พอร์ต 1884 (ไม่เข้ารหัส ใช้เฉพาะรหัสห้องเรียน)</div>

---

<!-- _class: sec -->

<div class="when">0:20 – 0:50 · โค้ชสาธิต + ลองเล่น</div>

# ปูพื้นก่อนลงมือ: สี่ภาพที่ต้องมีในหัว

<div class="anim-in">
<table class="prep" style="width:100%;table-layout:fixed;border-collapse:collapse;font-size:.62em;line-height:1.3;color:#fff">
<thead><tr><th style="width:17%">ภาพ</th><th style="width:27%">โค้ชทำ (1 นาที)</th><th style="width:29%">ผู้เรียนลอง (3 นาที)</th><th style="width:27%">ได้อะไร</th></tr></thead>
<tbody>
<tr><td><b>1 Modbus TCP ถาม ตอบ ทีละคู่</b></td><td>ชี้ภาพ reTerminal ขออ่านระดับน้ำ แล้วแตะ + เพื่อเขียนค่าตั้ง ถามห้องว่า "ใครเป็นฝ่ายถาม"</td><td>เปิด BENTO Scene เลือกฟาร์มผัก กด ×60 เปิดแผงช่าง กด ถังน้ำต่ำ แล้วคลิกสวิตช์ทำงานปั๊ม ดูปั๊ม P-2 หยุดเอง</td><td>แยกได้ว่า PLC ตัดสินใจเอง บอร์ดมีหน้าที่ถามและขอเปลี่ยนค่า ไม่ได้สั่งปั๊มตรง ๆ</td></tr>
<tr><td><b>2 รีจิสเตอร์สี่ชนิด</b></td><td>ชี้การ์ดสี่ใบ (Coil · Discrete · Input · Holding) ถามห้องว่า "ชนิดไหนอ่านได้อย่างเดียว"</td><td>ที่แท็บ ค่าตั้ง ดับเบิลคลิก Level sp พิมพ์ 950 กด Enter แล้วลองคลิกแก้แถว ถังสูง</td><td>เลือกชนิดรีจิสเตอร์ถูกว่าจะอ่านหรือจะสั่ง และรู้ว่าค่าที่มาจากระบบ เราแก้ไม่ได้</td></tr>
<tr><td><b>3 ค่าดิบกับหน่วย</b></td><td>ชี้สมการ 599 ÷ 10 = 59.9 % ถามห้องว่า "ถ้าลืมหาร จอจะเขียนว่าอะไร"</td><td>เปิด <code>modbus-register-browser</code> รันใน Emulator เทียบคอลัมน์ raw กับ value ทีละแถว</td><td>เห็นเลขที่เป็นไปไม่ได้ (น้ำ 599 %) แล้วรู้ทันทีว่าลืมแปลงหน่วย หรือนับที่อยู่ผิด</td></tr>
<tr><td><b>4 กรอบ 12 ไบต์ + คำยืนยัน</b></td><td>ชี้กรอบคำขอ "ตั้งระดับ 75 %" และกรณี PLC เงียบ ถามห้องว่า "จอควรโชว์อะไรตอนนั้น"</td><td>เปิด <code>modbus-tank-pump</code> รัน แตะ + สองครั้ง แล้วหาบรรทัดที่อ่าน <code>level_sp</code> กลับมาทุกรอบ</td><td>ไม่เชื่อว่าสั่งแล้วสำเร็จ ให้อ่านกลับมายืนยัน และให้จอบอกเมื่ออ่านไม่ได้</td></tr>
</tbody></table>
<p style="font-size:.8em;margin-top:.5em">รวมราว 16 นาที · วิดีโอ Modbus 3 คลิป ดูเป็นการบ้าน</p>
</div>

---

## Modbus TCP: บอร์ดถาม PLC ตอบ ทีละคู่

<div class="fig">
<svg viewBox="0 0 1100 400" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:400px" role="img" aria-label="reTerminal ขออ่าน Input 3 ได้ 599 คือ 59.9 เปอร์เซ็นต์ แล้วแตะบวก เขียน Holding 1 เป็น 750 PLC ทวนกลับ">
<rect x="20" y="40" width="300" height="300" rx="18" fill="#cfd8dc" stroke="#78909c" stroke-width="3"/>
<rect x="38" y="60" width="264" height="260" rx="8" fill="#1b232c"/>
<text x="170" y="34" font-size="19" font-weight="700" fill="#00695c" text-anchor="middle">reTerminal · client ผู้ถาม</text>
<text x="56" y="96" font-size="15" fill="#90a4ae">ระดับน้ำ T-201</text>
<g><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="1;1;0;0" keyTimes="0;0.33;0.331;1"/><text x="56" y="150" font-size="44" font-weight="700" fill="#607d8b">-- %</text></g>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.33;0.331;1"/><text x="56" y="150" font-size="44" font-weight="700" fill="#fff">59.9 %</text></g>
<text x="56" y="200" font-size="15" fill="#90a4ae">ระดับที่ตั้ง</text>
<g><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="1;1;0;0" keyTimes="0;0.76;0.761;1"/><text x="56" y="240" font-size="30" font-weight="700" fill="#4fc3f7">60 %</text></g>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.76;0.761;1"/><text x="56" y="240" font-size="30" font-weight="700" fill="#4fc3f7">75 %</text></g>
<rect x="180" y="214" width="50" height="40" rx="8" fill="#37474f"/><text x="205" y="242" font-size="24" font-weight="700" fill="#fff" text-anchor="middle">−</text>
<rect x="240" y="214" width="50" height="40" rx="8" fill="#37474f"/><text x="265" y="242" font-size="24" font-weight="700" fill="#fff" text-anchor="middle">+</text>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.42;0.421;0.47;0.471;1"/><circle cx="265" cy="234" r="24" fill="none" stroke="#ffd54f" stroke-width="6"/></g>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.76;0.761;1"/><text x="56" y="296" font-size="16" font-weight="700" fill="#3ddc84">PLC ยืนยันแล้ว</text></g>
<rect x="760" y="40" width="320" height="300" rx="18" fill="#eceff1" stroke="#455a64" stroke-width="4"/>
<text x="920" y="34" font-size="19" font-weight="700" fill="#37474f" text-anchor="middle">PLC · server ผู้ตอบ · Unit 1</text>
<text x="780" y="76" font-size="15" font-weight="700" fill="#37474f">Input (อ่านอย่างเดียว)</text>
<rect x="780" y="86" width="280" height="40" rx="6" fill="#fff" stroke="#b0bec5"/>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.15;0.151;0.22;0.221;1"/><rect x="780" y="86" width="280" height="40" rx="6" fill="#fff59d" stroke="#f9a825" stroke-width="3"/></g>
<text x="792" y="112" font-size="16" font-family="monospace" fill="#37474f">3  tank_level   599</text>
<text x="780" y="160" font-size="15" font-weight="700" fill="#37474f">Holding (อ่านและเขียน)</text>
<rect x="780" y="170" width="280" height="40" rx="6" fill="#fff" stroke="#b0bec5"/>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.6;0.601;0.7;0.701;1"/><rect x="780" y="170" width="280" height="40" rx="6" fill="#fff59d" stroke="#f9a825" stroke-width="3"/></g>
<text x="792" y="196" font-size="16" font-family="monospace" fill="#37474f">1  level_sp</text>
<g><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="1;1;0;0" keyTimes="0;0.6;0.601;1"/><text x="1000" y="196" font-size="16" font-family="monospace" fill="#37474f">600</text></g>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.6;0.601;1"/><text x="1000" y="196" font-size="16" font-weight="700" font-family="monospace" fill="#e65100">750</text></g>
<text x="780" y="244" font-size="15" font-weight="700" fill="#37474f">Coil (สวิตช์)</text>
<rect x="780" y="254" width="280" height="40" rx="6" fill="#fff" stroke="#b0bec5"/>
<text x="792" y="280" font-size="16" font-family="monospace" fill="#37474f">1  pump_run     1</text>
<text x="920" y="326" font-size="14" fill="#546e7a" text-anchor="middle">โปรแกรมใน PLC ตัดสินใจเองทุกรอบ</text>
<g fill="none" stroke-width="4"><path d="M322 120 H758" stroke="#1e88e5"/><path d="M758 260 H322" stroke="#00897b"/></g>
<path d="M746 112 l14 8 l-14 8z" fill="#1e88e5"/><path d="M334 252 l-14 8 l14 8z" fill="#00897b"/>
<g font-size="16" font-weight="700"><text x="540" y="106" fill="#1565c0" text-anchor="middle">คำขอ</text><text x="540" y="290" fill="#00695c" text-anchor="middle">คำตอบ</text></g>
<g opacity="0"><animateMotion dur="12s" repeatCount="indefinite" path="M322 140 H758" keyPoints="0;0;1;1" keyTimes="0;0.02;0.15;1" calcMode="linear"/><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.019;0.02;0.15;0.151;1"/><rect x="-10" y="-14" width="200" height="30" rx="6" fill="#1e88e5"/><text x="90" y="6" font-size="15" font-weight="700" fill="#fff" text-anchor="middle">FC4 · Input 3 · 1 ช่อง</text></g>
<g opacity="0"><animateMotion dur="12s" repeatCount="indefinite" path="M690 240 H322" keyPoints="0;0;1;1" keyTimes="0;0.2;0.33;1" calcMode="linear"/><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.199;0.2;0.33;0.331;1"/><rect x="0" y="-14" width="70" height="30" rx="6" fill="#00897b"/><text x="35" y="6" font-size="16" font-weight="700" fill="#fff" text-anchor="middle">[599]</text></g>
<g opacity="0"><animateMotion dur="12s" repeatCount="indefinite" path="M322 140 H758" keyPoints="0;0;1;1" keyTimes="0;0.47;0.6;1" calcMode="linear"/><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.469;0.47;0.6;0.601;1"/><rect x="-10" y="-14" width="230" height="30" rx="6" fill="#1e88e5"/><text x="105" y="6" font-size="15" font-weight="700" fill="#fff" text-anchor="middle">FC6 · Holding 1 = 750</text></g>
<g opacity="0"><animateMotion dur="12s" repeatCount="indefinite" path="M640 240 H322" keyPoints="0;0;1;1" keyTimes="0;0.63;0.76;1" calcMode="linear"/><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.629;0.63;0.76;0.761;1"/><rect x="0" y="-14" width="120" height="30" rx="6" fill="#00897b"/><text x="60" y="6" font-size="15" font-weight="700" fill="#fff" text-anchor="middle">ทวนกลับ 750</text></g>
<text x="540" y="340" font-size="16" fill="#37474f" text-anchor="middle">599 ÷ 10 = 59.9 % · 75 % ส่งไปเป็น 750</text>
<text x="540" y="372" font-size="16" font-weight="700" fill="#c62828" text-anchor="middle">PLC ไม่เคยพูดก่อน ถ้าบอร์ดไม่ถาม บอร์ดก็ไม่รู้</text>
</svg>
</div>

ควรเห็น reTerminal ขออ่าน Input 3 ได้ 599 (คือ 59.9 %) พอแตะ + ก็เขียน Holding 1 เป็น 750 แล้ว PLC ทวนค่ากลับมา

<div class="credit">ตาราง REGISTERS ของ <a href="https://ide.bentoedge.com/?example=modbus-tank-pump" target="_blank">modbus-tank-pump</a></div>

---

## ลองเล่น: PLC ตัดสินใจเอง (BENTO Scene ไม่ต้องมีบอร์ด)

<div class="play">
<div>
<div class="shot tall"><img src="img/course/s00-plc.webp" alt="ฟาร์มผัก: ปุ่มเปลี่ยนระบบ ×60 แผงช่าง ปุ่มถังน้ำต่ำ แท็บสวิตช์ของ PLC และการ์ดปั๊มเติมน้ำ P-2 กับถัง T-101"></div>
<div class="credit">ภาพจาก BENTO Scene · เลขในภาพตรงกับขั้นทางขวา: ① เปลี่ยนระบบ · ×60 · แผงช่าง ② ถังน้ำต่ำ ③ แท็บสวิตช์ ④ การ์ดปั๊มเติมน้ำ P-2 กับถัง T-101</div>
</div>
<div>
<p style="font-size:.72em;margin:0 0 .3em">ต้องเปิดเซิร์ฟเวอร์ Modbus ของฟาร์มผักก่อน (ทำแล้วในคาบ 1 กิจกรรม 4 ข้ามได้): <b>ตั้งค่า</b> › <b>การเชื่อมต่อ</b> › <b>ความปลอดภัย</b> › เลื่อนลงถึง <b>การเข้าถึง Modbus</b> › ช่อง <b>ระบบ</b> เลือกฟาร์มผักเอง (ช่องนี้ไม่เปลี่ยนตามระบบที่เปิดอยู่) › เปิดสวิตช์ <b>เปิดเซิร์ฟเวอร์ Modbus ของระบบนี้</b> › กด ✕ · บนจอเป็นชื่อไทย เช่น Coil 1 <code>pump_run</code> คือแถว 1 ทำงานปั๊ม</p>
<ol class="steps">
<li><span>1.1 ที่ Scene กด <b>เปลี่ยนระบบ</b> แล้วเลือก <b>ฟาร์มผัก</b><br>1.2 กดปุ่ม <b>×60</b> ที่แถบความเร็ว<br>1.3 เปิดสวิตช์ <b>แผงช่าง</b> ที่แถบด้านบน</span></li>
<li><span>ที่แผง <b>เหตุขัดข้อง</b> กดปุ่ม <b>ถังน้ำต่ำ</b> ถัง T-101 ลดเหลือราว 18 %</span></li>
<li><span>3.1 ที่แผง <b>รีจิสเตอร์ PLC</b> คลิกแท็บ <b>สวิตช์</b><br>3.2 คลิกสวิตช์ของแถว 1 <b>ทำงานปั๊ม</b> ให้เป็น 1</span></li>
<li><span>ดูการ์ด <b>ปั๊มเติมน้ำ P-2</b> เดิน 40 L/min แล้วหยุดเองที่ราว 60 %</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ปั๊ม P-2 <b>หยุดเองที่ 60 %</b> ทั้งที่สวิตช์ทำงานปั๊มยังเป็น 1 · Coil 1 คือ "อนุญาตให้เดิน" ไม่ใช่ "เดินตลอด" ถ้าไม่เห็นแท็บ รีจิสเตอร์ PLC หรือปุ่ม ถังน้ำต่ำ แปลว่ายังไม่ได้เปิดสวิตช์ <b>แผงช่าง</b></div>
<div class="warn">กดรีเซ็ตระบบแล้วรีจิสเตอร์ไม่กลับเป็นค่าเดิม จบแล้วต้องคืนสวิตช์แถว 1 ทำงานปั๊ม เป็น 0 เอง (หน้าถัดไปขั้น 4)</div>
</div>
</div>

---

## รีจิสเตอร์สี่ชนิดของ Modbus: นึกถึงแผงหน้าตู้ควบคุม

<div class="cards anim-in" style="gap:14px;margin-top:.5em">
<div class="card" style="background:#fff;color:#263238;border:3px solid #ef6c00;font-size:.98em"><svg viewBox="0 0 120 90" style="height:120px;width:auto;display:block;margin:0 auto"><rect x="30" y="10" width="60" height="70" rx="10" fill="#eceff1" stroke="#455a64" stroke-width="3"/><g><animateTransform attributeName="transform" type="rotate" values="-20 60 60;20 60 60;20 60 60;-20 60 60;-20 60 60" keyTimes="0;0.1;0.5;0.6;1" dur="4s" repeatCount="indefinite"/><rect x="54" y="18" width="12" height="44" rx="6" fill="#ef6c00"/></g></svg><b style="color:#e65100">Coil</b>สวิตช์ที่โยกได้<br>1 บิต · อ่าน <b style="display:inline;font-size:1em">FC1</b> เขียน <b style="display:inline;font-size:1em">FC5</b><br><code>1 pump_run</code></div>
<div class="card" style="background:#fff;color:#263238;border:3px solid #2e7d32;font-size:.98em"><svg viewBox="0 0 120 90" style="height:120px;width:auto;display:block;margin:0 auto"><circle cx="60" cy="45" r="30" fill="#c8e6c9" stroke="#455a64" stroke-width="3"/><g><animate attributeName="opacity" values="1;.2;1" dur="1.6s" repeatCount="indefinite"/><circle cx="60" cy="45" r="20" fill="#2e7d32"/></g></svg><b style="color:#2e7d32">Discrete input</b>ไฟแสดง ดูได้อย่างเดียว<br>1 บิต · อ่าน <b style="display:inline;font-size:1em">FC2</b> เขียนไม่ได้<br><code>2 tank_high</code></div>
<div class="card" style="background:#fff;color:#263238;border:3px solid #1565c0;font-size:.98em"><svg viewBox="0 0 120 90" style="height:120px;width:auto;display:block;margin:0 auto"><path d="M20 72 A40 40 0 0 1 100 72" fill="none" stroke="#455a64" stroke-width="5"/><g><animateTransform attributeName="transform" type="rotate" values="-60 60 72;40 60 72;-60 60 72" dur="4s" repeatCount="indefinite"/><path d="M60 72 V38" stroke="#1565c0" stroke-width="5"/></g><circle cx="60" cy="72" r="6" fill="#1565c0"/></svg><b style="color:#1565c0">Input register</b>หน้าปัด อ่านได้อย่างเดียว<br>16 บิต · อ่าน <b style="display:inline;font-size:1em">FC4</b> เขียนไม่ได้<br><code>3 tank_level</code></div>
<div class="card" style="background:#fff;color:#263238;border:3px solid #6a1b9a;font-size:.98em"><svg viewBox="0 0 120 90" style="height:120px;width:auto;display:block;margin:0 auto"><circle cx="60" cy="45" r="32" fill="#ede7f6" stroke="#455a64" stroke-width="3"/><g><animateTransform attributeName="transform" type="rotate" values="0 60 45;90 60 45;90 60 45;0 60 45" keyTimes="0;0.3;0.7;1" dur="4s" repeatCount="indefinite"/><path d="M60 45 V18" stroke="#6a1b9a" stroke-width="6" stroke-linecap="round"/></g></svg><b style="color:#6a1b9a">Holding register</b>ปุ่มหมุนตั้งค่า อ่านและหมุนได้<br>16 บิต · อ่าน <b style="display:inline;font-size:1em">FC3</b> เขียน <b style="display:inline;font-size:1em">FC6 / FC16</b><br><code>1 level_sp</code></div>
</div>

<div class="tip">ต่างจากแผงจริงตรงที่ แต่ละชนิดเป็น <b>ตารางแยกกัน</b> และนับที่อยู่จาก 0 ใหม่ทุกตาราง · Coil 1 กับ Holding 1 จึงเป็นคนละช่อง</div>

<div class="credit">คู่มือ BENTO Scene พื้นฐานที่ 5 รีจิสเตอร์สี่ชนิดของ Modbus · ตัวอย่างช่องจากฟาร์มผัก</div>

---

## ลองเล่น: ยกค่าตั้งแล้วดูไฟ ถังสูง

<div class="play">
<div>
<div class="shot"><img src="img/course/s00-setpoint.webp" alt="แผงรีจิสเตอร์ PLC ของฟาร์มผัก แท็บค่าตั้ง ดับเบิลคลิกเลข 600 ของแถว Level sp แล้วกลายเป็นช่องพิมพ์" style="max-height:420px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.6 ขณะดับเบิลคลิกเลข 600 · ① แท็บสวิตช์ ② แท็บค่าตั้งและช่องพิมพ์ของ Level sp ③ แท็บสถานะ</div>
</div>
<div>
<p style="font-size:.72em;margin:0 0 .3em">ต่อจากหน้าที่แล้ว (เซิร์ฟเวอร์ Modbus ของฟาร์มผักเปิดอยู่) · บนจอเป็นชื่อไทย เช่น Discrete 2 <code>tank_high</code> คือแถว 2 ถังสูง</p>
<ol class="steps">
<li><span>1.1 ที่แผง <b>รีจิสเตอร์ PLC</b> คลิกแท็บ <b>สวิตช์</b><br>1.2 ดูแถว 1 <b>ทำงานปั๊ม</b> ต้องเป็น 1 (ถ้ายังเป็น 0 คลิกสวิตช์)</span></li>
<li><span>2.1 คลิกแท็บ <b>ค่าตั้ง</b><br>2.2 ดับเบิลคลิกเลข 600 ของแถว 1 <b>Level sp</b><br>2.3 พิมพ์ 950<br>2.4 กด <b>Enter</b> (คลิกที่อื่นแทน Enter ค่าไม่บันทึก)</span></li>
<li><span>3.1 คลิกแท็บ <b>สถานะ</b><br>3.2 รอแถว 2 <b>ถังสูง</b> เป็น 1 (น้ำถึง 90 %)<br>3.3 ลองคลิกสวิตช์ของแถวนี้ ดูว่าแก้ไม่ได้</span></li>
<li><span>4.1 แท็บ <b>ค่าตั้ง</b> ดับเบิลคลิก <b>Level sp</b> พิมพ์ 600 กด <b>Enter</b><br>4.2 แท็บ <b>สวิตช์</b> คลิกแถว <b>ทำงานปั๊ม</b> ให้เป็น 0</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> บรรทัดบนสุดของแผงขึ้น "เขียนล่าสุด HR 1 = 950" ปั๊มกลับมาเดิน · <b>ถังสูง</b> ติดที่ 90 % และคลิกแก้ไม่ได้ เพราะ Discrete มาจากระบบ ถ้าเลขไม่เปลี่ยนเป็น 950 แปลว่าคลิกที่อื่นก่อนกด Enter ให้ดับเบิลคลิกแล้วพิมพ์ใหม่</div>
</div>
</div>

---

## ค่าดิบกับหน่วย และที่อยู่เริ่มจาก 0

<div class="cols">
<div class="c60">
<div class="fig"><img src="img/guide/fnd_registers_th.svg" alt="แผนที่รีจิสเตอร์ของ PLC ในฟาร์มผัก สี่ตาราง ตัวหนาคือช่องที่ฟาร์มผักใช้" style="max-height:400px;background:#fff"></div>
<div class="credit">คู่มือ BENTO Scene พื้นฐานที่ 5 · ภาพที่ 13</div>
</div>
<div class="anim-in">
<div class="quest"><b>ไม่มีทศนิยมในรีจิสเตอร์</b><br>16 บิตเก็บได้แค่จำนวนเต็ม 0 ถึง 65535 · <code>tank_level</code> <b>599</b> ÷ 10 = <b>59.9 %</b></div>
<div class="warn">ลืมหาร จอเขียนว่าน้ำ <b>599 %</b> เลขที่เป็นไปไม่ได้คือสัญญาณให้ย้อนดู</div>
<div class="quest"><b>นับจาก 0 หรือ 1?</b><br>Scene และโมดูล <code>modbus</code> นับจาก 0 · เอกสาร PLC หลายยี่ห้อนับจาก 1 เช่น <code>40002</code> = Holding 1</div>
</div>
</div>

---

## ลองเล่น: ดูค่าดิบเทียบค่าที่แปลงแล้ว (1/2) เปิดและรัน

<ol class="steps">
<li><span>1.1 เปิด <a href="https://ide.bentoedge.com/?example=modbus-register-browser" target="_blank"><code>modbus-register-browser</code></a> กด <b>Open in Python</b> (รอ 2-7 วินาทีให้ตัวอย่างโหลด ถ้ายังขึ้น "No examples match" ให้รอแล้วดูอีกครั้ง)<br>1.2 ถ้า IDE ให้เลือกบอร์ด พิมพ์ reTerminal ในช่อง <b>Search boards...</b> คลิก <b>BENTO RPi (reTerminal)</b><br>1.3 บรรทัด 1 แก้เป็น <code>SCENE_IP = "127.0.0.1"</code><br>1.4 กด <b>▶ Run on Emulator</b><br>1.5 หัวจอขึ้น "PLC 127.0.0.1 ตอบ แต่ค่าไม่ตรงชุด industry"</span></li>
</ol>

<div class="see"><b>ควรเห็น</b> หัวจอ Emulator ขึ้น "PLC 127.0.0.1 ตอบ แต่ค่าไม่ตรงชุด industry" และตารางมี 8 แถว</div>

<div class="no">ครั้งแรกที่เปิด IDE จะมีหน้า EULA ให้กดยอมรับก่อน · ใน Emulator ใส่ IP อะไรก็ได้ Emulator ใช้ PLC จำลองของตัวเอง (TERMINAL ขึ้น <code>modbus: simulated PLC, HOST not used</code>) · เว้น <code>SCENE_IP</code> ว่าง จอขึ้น "ต่อ PLC ไม่ได้" ทุกแถวเป็น -</div>

---

## ลองเล่น: ดูค่าดิบเทียบค่าที่แปลงแล้ว (2/2) อ่านตาราง

<div class="play">
<div>
<div class="shot"><img src="img/course/s06-regbrowser-emu.webp" alt="จอดูทุก register ของ PLC ใน BENTO Emulator หัวจอ PLC 127.0.0.1 ตอบ แต่ค่าไม่ตรงชุด industry ตาราง raw และ value 8 แถว และบรรทัดอ่านสำเร็จ"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=modbus-register-browser" target="_blank">modbus-register-browser</a> คุยกับ PLC จำลองของ Emulator · เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 1">
<li><span>อ่านคอลัมน์ <b>raw</b> กับ <b>value</b> ทีละแถว หาแถวที่ค่าดิบถูกคูณก่อนแสดง</span></li>
<li><span>ดูแถว <code>power_kw</code> ใช้สองช่องติดกัน: <code>in 8</code> กับ <code>in 9</code></span></li>
<li><span>ดูบรรทัดล่าง: อ่านสำเร็จ · ผิดพลาด · รอบละกี่ ms</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> <code>batch_target</code> ค่าดิบ 500 × 100 = 50000 btl · <code>power_kw</code> สองช่อง 16461 37224 รวมเป็น 3.212 kW · ป้ายเหลืองเพราะ PLC จำลองของ Emulator คนละโรงงานกับ Scene</div>
<div class="no">บน reTerminal จริงต้องต่อ Scene (ความสามารถเพิ่มเติม A)</div>
</div>
</div>

---

## กรอบ Modbus TCP 12 ไบต์: "ตั้งระดับ 75 %" หน้าตาแบบนี้

<div class="fig">
<svg viewBox="0 0 1100 360" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:360px" role="img" aria-label="คำขอเขียน Holding 1 เป็น 750 สิบสองไบต์ MBAP เจ็ดไบต์ PDU ห้าไบต์ PLC ทวนกลับครบ หรือตอบ 86 ตามด้วยรหัสข้อยกเว้น">
<rect x="20" y="24" width="606" height="34" rx="8" fill="#ede7f6"/><text x="323" y="47" font-size="17" font-weight="700" fill="#4527a0" text-anchor="middle">MBAP header · 7 ไบต์ (หัวของ TCP)</text>
<rect x="634" y="24" width="446" height="34" rx="8" fill="#fff3e0"/><text x="857" y="47" font-size="17" font-weight="700" fill="#e65100" text-anchor="middle">PDU · 5 ไบต์ (ตัวคำสั่ง)</text>
<g font-family="monospace" font-size="26" font-weight="700" text-anchor="middle">
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.02;0.03;1"/><rect x="20" y="70" width="80" height="60" rx="8" fill="#5e35b1"/><text x="60" y="110" fill="#fff">00</text><rect x="106" y="70" width="80" height="60" rx="8" fill="#5e35b1"/><text x="146" y="110" fill="#fff">01</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.07;0.08;1"/><rect x="192" y="70" width="80" height="60" rx="8" fill="#7e57c2"/><text x="232" y="110" fill="#fff">00</text><rect x="278" y="70" width="80" height="60" rx="8" fill="#7e57c2"/><text x="318" y="110" fill="#fff">00</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.12;0.13;1"/><rect x="364" y="70" width="80" height="60" rx="8" fill="#5e35b1"/><text x="404" y="110" fill="#fff">00</text><rect x="450" y="70" width="80" height="60" rx="8" fill="#5e35b1"/><text x="490" y="110" fill="#fff">06</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.17;0.18;1"/><rect x="536" y="70" width="80" height="60" rx="8" fill="#7e57c2"/><text x="576" y="110" fill="#fff">01</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.22;0.23;1"/><rect x="634" y="70" width="80" height="60" rx="8" fill="#ef6c00"/><text x="674" y="110" fill="#fff">06</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.27;0.28;1"/><rect x="720" y="70" width="80" height="60" rx="8" fill="#fb8c00"/><text x="760" y="110" fill="#fff">00</text><rect x="806" y="70" width="80" height="60" rx="8" fill="#fb8c00"/><text x="846" y="110" fill="#fff">01</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.32;0.33;1"/><rect x="892" y="70" width="80" height="60" rx="8" fill="#ef6c00"/><text x="932" y="110" fill="#fff">02</text><rect x="978" y="70" width="80" height="60" rx="8" fill="#ef6c00"/><text x="1018" y="110" fill="#fff">EE</text></g>
</g>
<g font-size="15" fill="#37474f" text-anchor="middle">
<text x="103" y="156">เลขรายการ</text><text x="103" y="176">จับคู่คำตอบ</text>
<text x="275" y="156">Protocol</text><text x="275" y="176">0 = Modbus</text>
<text x="447" y="156">ความยาว</text><text x="447" y="176">ไบต์ที่ตามมา</text>
<text x="576" y="156">Unit</text><text x="576" y="176">เครื่อง 1</text>
<text x="674" y="156">FC 06</text><text x="674" y="176">เขียน 1 ช่อง</text>
<text x="803" y="156">ที่อยู่</text><text x="803" y="176">Holding 1</text>
<text x="975" y="156">ค่า 0x02EE</text><text x="975" y="176">= 750 = 75.0 %</text>
</g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.45;0.46;1"/>
<rect x="20" y="210" width="1060" height="58" rx="12" fill="#e8f5e9" stroke="#2e7d32" stroke-width="3"/>
<text x="40" y="246" font-size="19" font-weight="700" fill="#2e7d32">ทำแล้ว</text>
<text x="150" y="246" font-size="20" font-family="monospace" fill="#1b5e20">00 01 00 00 00 06 01 06 00 01 02 EE</text>
<text x="1060" y="246" font-size="17" fill="#2e7d32" text-anchor="end">ทวนกลับครบ 12 ไบต์</text>
</g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.6;0.61;1"/>
<rect x="20" y="282" width="1060" height="58" rx="12" fill="#ffebee" stroke="#c62828" stroke-width="3"/>
<text x="40" y="318" font-size="19" font-weight="700" fill="#c62828">ไม่ยอมทำ</text>
<text x="160" y="318" font-size="20" font-family="monospace" fill="#b71c1c">00 01 00 00 00 03 01 86 02</text>
<text x="1060" y="318" font-size="17" fill="#c62828" text-anchor="end">06 ติดบิตสูง = 86 · รหัส 02 = ไม่มีช่องนี้</text>
</g>
</svg>
</div>

ช่อง 2 ไบต์เรียงไบต์สูงก่อน (big-endian) · ในโค้ดเราเรียกแค่ <code>write("level_sp", 75)</code> โมดูลสร้างกรอบให้

<div class="credit">ช่องและค่าจากฟาร์มผักของ BENTO Scene</div>

---

## ทุกคำสั่งต้องมีคำยืนยัน: เงียบ ไม่ใช่สำเร็จ

<div class="fig">
<svg viewBox="0 0 1100 350" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:350px" role="img" aria-label="กรณีปกติ PLC ทวนกลับและอ่านค่าตั้งกลับมาตรงกัน กรณี PLC เงียบ หมดเวลา จอบอกว่าอ่านไม่ได้ ไม่โชว์ค่าเดิมค้าง">
<text x="20" y="40" font-size="20" font-weight="700" fill="#2e7d32">A · ปกติ</text>
<path d="M140 80 H1080" stroke="#cfd8dc" stroke-width="3"/>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.04;0.05;1"/><rect x="140" y="56" width="200" height="48" rx="10" fill="#1e88e5"/><text x="240" y="86" font-size="16" font-weight="700" fill="#fff" text-anchor="middle">เขียน level_sp 750</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.14;0.15;1"/><rect x="380" y="56" width="200" height="48" rx="10" fill="#00897b"/><text x="480" y="86" font-size="16" font-weight="700" fill="#fff" text-anchor="middle">PLC ทวนกลับ 750</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.24;0.25;1"/><rect x="620" y="56" width="200" height="48" rx="10" fill="#5e35b1"/><text x="720" y="86" font-size="16" font-weight="700" fill="#fff" text-anchor="middle">อ่านกลับ FC3 = 750</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.32;0.33;1"/><rect x="860" y="56" width="220" height="48" rx="10" fill="#e8f5e9" stroke="#2e7d32" stroke-width="3"/><text x="970" y="86" font-size="17" font-weight="700" fill="#2e7d32" text-anchor="middle">ตรงกัน: ยืนยันแล้ว</text></g>
<text x="20" y="190" font-size="20" font-weight="700" fill="#c62828">B · PLC เงียบ</text>
<path d="M140 230 H1080" stroke="#cfd8dc" stroke-width="3"/>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.44;0.45;1"/><rect x="140" y="206" width="200" height="48" rx="10" fill="#1e88e5"/><text x="240" y="236" font-size="16" font-weight="700" fill="#fff" text-anchor="middle">อ่าน level (FC4)</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.5;0.51;1"/><rect x="380" y="206" width="200" height="48" rx="10" fill="#fff" stroke="#90a4ae" stroke-width="3" stroke-dasharray="6 5"/><text x="480" y="236" font-size="16" fill="#78909c" text-anchor="middle">… ไม่มีคำตอบ</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.6;0.61;1"/><rect x="620" y="206" width="200" height="48" rx="10" fill="#ffe0b2"/><text x="720" y="236" font-size="16" font-weight="700" fill="#e65100" text-anchor="middle">หมดเวลา 1 วินาที</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.7;0.71;1"/><rect x="860" y="206" width="220" height="48" rx="10" fill="#ffebee" stroke="#c62828" stroke-width="3"/><text x="970" y="236" font-size="17" font-weight="700" fill="#c62828" text-anchor="middle">จอ: "PLC ไม่ตอบ"</text></g>
<g><animateMotion dur="10s" repeatCount="indefinite" path="M0 0 H940" keyPoints="0;1;1" keyTimes="0;0.8;1" calcMode="linear"/><path d="M140 20 V330" stroke="#124e78" stroke-width="2" stroke-dasharray="5 5"/></g>
<text x="140" y="300" font-size="16" fill="#37474f">PLC ตอบ exception = <tspan font-family="monospace">modbus.ModbusError</tspan> · ไม่ตอบในเวลา = <tspan font-family="monospace">OSError</tspan></text>
<text x="140" y="326" font-size="16" font-weight="700" fill="#c62828">ทั้งสองกรณี จอต้องบอกว่าอ่านไม่ได้ ห้ามโชว์ค่าเดิมค้าง</text>
</svg>
</div>

ควรเห็น กรณีปกติ PLC ทวนกลับ และค่าตั้งที่อ่านกลับมาตรงกัน · ถ้า PLC เงียบจนหมดเวลา จอต้องบอกว่าอ่านไม่ได้ ไม่โชว์ค่าเดิมค้างไว้

---

## ลองเล่น: ตัวเลขบนจอมาจาก PLC ไม่ใช่จากปุ่ม

<div class="play">
<div>
<div class="shot"><img src="img/course/s06-tank-plain.webp" alt="จอสถานีสูบน้ำ T-201 ป้าย SIM ระดับที่ตั้ง 60 เปอร์เซ็นต์ ปุ่มลบและบวก ปุ่มปั๊มเปิดปิด"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=modbus-tank-pump" target="_blank">modbus-tank-pump</a> ในโหมด SIM</div>
</div>
<div>
<ol class="steps">
<li><span>1.1 เปิด <a href="https://ide.bentoedge.com/?example=modbus-tank-pump" target="_blank"><code>modbus-tank-pump</code></a> กด <b>Open in Python</b><br>1.2 ถ้า IDE ให้เลือกบอร์ด พิมพ์ reTerminal ในช่อง <b>Search boards...</b> แล้วคลิก <b>BENTO RPi (reTerminal)</b><br>1.3 กด <b>▶ Run on Emulator</b></span></li>
<li><span>แตะ <b>+</b> สองครั้ง ดู "ระดับที่ตั้ง" ขยับทีละ 5 %</span></li>
<li><span>ในตัวแก้โค้ด หาบรรทัด 546 <code>sp = min(100, max(0, read("level_sp") + step))</code></span></li>
<li><span>ใน <code>refresh()</code> หาบรรทัด 551 ที่อ่าน <code>level_sp</code> กลับมาทุกรอบ</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ปุ่มแค่ขอเขียน ตัวเลขบนจอมาจากการ <b>อ่านกลับ</b> จาก PLC ทุกรอบ ถ้า PLC ไม่รับ จอก็ไม่เปลี่ยน</div>
</div>
</div>

---

<!-- _class: sec -->

<div class="when">0:50 – 1:35 · ลงมือ กิจกรรม 1 → 2 (Modbus)</div>

# กิจกรรมของวันนี้

<div class="lead">ทำคนเดียวใน BENTO Emulator ได้ทุกกิจกรรม · กิจกรรม 3 ใช้ Eva Kit ถ้าบอร์ดพร้อม · ขั้นที่ใช้ reTerminal โค้ชสาธิต มีภาพสำรอง · ติดเกิน 5 นาที ใช้คำใบ้ทีละขั้นก่อน</div>

<div class="flow"><b>กิจกรรม 1<br>PLC ตัดสินใจเอง</b><i>→</i><b>กิจกรรม 2<br>อ่านตาราง REGISTERS</b><i>→</i><b>กิจกรรม 3<br>Eva → reTerminal</b><i>→</i><b>กิจกรรม 4<br>ข้อมูลขาด + รับทราบ</b><i>→</i><b>งานรวม<br>สายสนามของฉัน</b></div>

<div class="budget"><span>PLC <b>จำลองในไฟล์</b> (<code>SCENE_IP = ""</code>)</span><span>broker <b>broker.bentoedge.com</b> : <b>8886</b> (Eva) · <b>1884</b> (reTerminal)</span><span><b>DESK</b> = เลขโต๊ะ 2 หลัก</span><span>ผู้อ่าน PLC คือ <b>reTerminal</b> (โค้ชสาธิต · เราลองใน Emulator)</span></div>

<div class="chal"><b>ท้าทาย:</b> ใครอธิบายได้ในประโยคเดียวว่าทำไมปั๊มหยุด ทั้งที่แถวคำสั่งปั๊มยังขึ้น "เปิด"?</div>

---

## กิจกรรม 1 (1/2) เปิดไฟล์และรันบน Emulator

<p style="font-size:.78em;margin:0 0 .3em"><b>ก่อนเริ่ม</b> ทำที่โน้ตบุ๊กใน BENTO Emulator ได้ทุกขั้น · ขั้น 1.6 โค้ชสาธิตบน reTerminal (โค้ชต่อ IDE ด้วย PIN เหมือนคาบ 6)</p>

<ol class="steps">
<li><span>1.1 เปิด <a href="https://ide.bentoedge.com/?example=modbus-tank-pump" target="_blank"><code>modbus-tank-pump</code></a> กด <b>Open in Python</b><br>1.2 ถ้า IDE ให้เลือกบอร์ด พิมพ์ reTerminal ในช่อง <b>Search boards...</b> แล้วคลิก <b>BENTO RPi (reTerminal)</b> (แถบล่างสุดของ IDE ต้องขึ้นชื่อนี้)<br>1.3 บรรทัด 1 <code>SCENE_IP = ""</code> ปล่อยว่างไว้ ไม่ต้องแก้<br>1.4 กด <b>▶ Run on Emulator</b><br>1.5 ดูป้ายขวาบนของจอ Emulator<br>1.6 <b>โค้ชสาธิต:</b> เปิดแท็บ <b>Python</b> (ถ้าอยู่แท็บ Blocks จะขึ้น No code to program) แล้วกด <b>Program to Device</b> ลง reTerminal ถ้าบอร์ดไม่พร้อม ดูภาพจาก Emulator หน้าถัดไปแทน<br><small>ถ้าบอร์ดมีโปรแกรมอยู่แล้ว IDE จะถาม Replace และไฟล์ของโปรเจกต์นั้นจะถูกลบ อ่านชื่อโปรเจกต์ก่อนกดยืนยัน</small></span></li>
</ol>

<div class="see"><b>ควรเห็น</b> ป้ายขวาบนของจอ Emulator ขึ้น "SIM PLC จำลองในไฟล์" แล้วทำต่อหน้าถัดไป</div>

---

## กิจกรรม 1 (2/2) ดูปั๊มตัดสินใจเอง

<div class="play">
<div>
<div class="shot"><img src="img/course/s06-tank-sim.webp" alt="จอ modbus-tank-pump ในโหมด SIM: ป้าย SIM PLC จำลองในไฟล์ แถวคำสั่งปั๊มเปิด ปุ่มลบและบวก แถวอัตราไหล 0.0 L/min"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=modbus-tank-pump" target="_blank">modbus-tank-pump</a> ในโหมด SIM ขณะน้ำ 60.7 % ปั๊มหยุด ทั้งที่คำสั่งปั๊มยังเปิด · เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 1">
<li><span>แถว <b>คำสั่งปั๊ม</b> ต้องขึ้น <b>เปิด</b> (ค่าเริ่มต้น) · ถ้าขึ้น ปิด แตะปุ่ม <b>ปั๊ม เปิด / ปิด</b> หนึ่งครั้ง</span></li>
<li><span>3.1 แตะ <b>-</b> จนระดับที่ตั้งต่ำกว่าระดับน้ำ ดูปั๊มหยุด<br>3.2 แตะ <b>+</b> จนระดับที่ตั้งสูงกว่าระดับน้ำ 5 % ขึ้นไป แล้วรอ</span></li>
<li><span>ดูแถว <b>อัตราไหล</b> (40.0 L/min = เดิน · 0.0 = หยุด) จดว่าปั๊มเดินและหยุดเมื่อไร ทั้งที่คำสั่งปั๊มยังเปิด<br><small>ถ้าบอร์ดพร้อม โค้ชทำซ้ำบน reTerminal ให้ดู</small></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> แถวอัตราไหลเปลี่ยนเป็น 0.0 ขณะแถวคำสั่งปั๊มยังขึ้น เปิด · <b>ผ่านเมื่อ</b> อธิบายได้ว่า "Coil 1 คือการอนุญาตให้ปั๊มเดิน ไม่ใช่คำสั่งให้เดินตลอด"</div>
</div>
</div>

<div class="tip">① ดู <code>sim_step()</code> บรรทัด <code>if not c[1] or level &gt;= sp:</code> ② ปั๊มเดินใหม่เมื่อน้ำต่ำกว่า <code>sp - 2</code> ③ ถามเพื่อนว่าเห็นเหมือนกันไหม ④ แตะ + แล้วปั๊มยังไม่เดิน: แตะต่อจนระดับที่ตั้งสูงกว่าระดับน้ำ 5 % ขึ้นไป</div>

---

## หัวใจของโค้ด กิจกรรม 1–2: อ่านและเขียนตามชื่อ ไม่ใช่ตามเลข

<div class="cols">
<div>

```python
# modbus-tank-pump
# ชื่อ: (ตาราง, address, จำนวน, scale, หน่วย)
REGISTERS = {
    "pump":     ("coil", 1, 1, None, ""),      # ①
    "high":     ("discrete", 2, 1, None, ""),
    "low":      ("discrete", 3, 1, None, ""),
    "level_sp": ("holding", 1, 1, 0.1, "%"),   # ②
    "level":    ("input", 3, 1, 0.1, "%"),
    "flow":     ("input", 4, 1, 0.1, "L/min"),
}
LEVEL_STEP = 5           # แตะ - + ครั้งละ 5%
```

```python
def write(name, value):
    table, addr, n, scale, unit = REGISTERS[name]
    ...
        value = int(round(value / scale))     # ③ 75 -> 750
```

</div>
<div class="c40">
<div class="anim-in">
<p>① Coil 1 คือการอนุญาตให้ปั๊มเดิน ตรงกับฟาร์มผักของ Scene</p>
<p>② Holding 1 คนละช่องกับ Coil 1 เพราะคนละตาราง</p>
<p>③ แปลงหน่วยที่บอร์ด เพราะ PLC เก็บแต่จำนวนเต็ม</p>
</div>
<div class="shot"><img src="img/guide/fnd_modbus_th.svg" alt="คำขอหนึ่งครั้ง คำตอบหนึ่งครั้ง Unit 1 FC4 ที่อยู่ 3 ได้ 599" style="max-height:200px;background:#fff"></div>
<div class="credit">คู่มือ BENTO Scene พื้นฐานที่ 4 · ภาพที่ 11</div>
</div>
</div>

---

## กิจกรรม 2 อ่านตารางรีจิสเตอร์สี่ชนิดให้ออก

<div class="play">
<div>
<div class="shot"><img src="img/course/s06-act2-tank.webp" alt="จอสถานีสูบน้ำ ปุ่มลบและบวกของระดับที่ตั้ง" style="max-height:215px"></div>
<div class="shot"><img src="img/course/s06-act2-face.webp" alt="จอมอเตอร์สายพาน M-101 ป้าย SIM ช่องกระแส A" style="max-height:215px"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=modbus-tank-pump" target="_blank">modbus-tank-pump</a> (บน ขั้น 3) · <a href="https://ide.bentoedge.com/?example=modbus-motor-faceplate" target="_blank">modbus-motor-faceplate</a> (ล่าง ขั้น 4)</div>
</div>
<div>
<ol class="steps">
<li><span>กรอกตารางในใบงานจาก <code>REGISTERS</code>: ชนิด · address · อ่าน/เขียนด้วย FC อะไร · scale</span></li>
<li><span>เดาก่อนรัน: ระดับตั้ง 75 % ส่งไป PLC เป็นค่าดิบเท่าไร</span></li>
<li><span>3.1 กลับไปที่ไฟล์ modbus-tank-pump ในตัวแก้โค้ด (ถ้าปิดไปแล้ว เปิดใหม่และกด <b>Open in Python</b>)<br>3.2 บรรทัด 69 <code>LEVEL_STEP = 5</code> แก้เป็น <code>10</code><br>3.3 กด <b>▶ Run on Emulator</b> อีกครั้ง<br>3.4 แตะ <b>+</b> และ <b>-</b> บนจอ Emulator ดูว่าขยับทีละ 10 %<br><small>โค้ชทำซ้ำบน reTerminal ด้วย Program to Device ถ้าบอร์ดพร้อม</small></span></li>
<li><span>4.1 เปิด <a href="https://ide.bentoedge.com/?example=modbus-motor-faceplate" target="_blank"><code>modbus-motor-faceplate</code></a> กด <b>Open in Python</b> (ตัวอย่างนี้ไม่มีบน Eva Kit อ่านใน Emulator เท่านั้น)<br>4.2 กด <b>▶ Run on Emulator</b><br>4.3 ใน <code>REGISTERS</code> หาว่า <code>current</code> อยู่ตารางไหน<br>4.4 ตอบว่าค่าดิบ 74 คือกี่แอมแปร์</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> แตะ + − แล้วระดับตั้งขยับทีละ 10 % · <b>ผ่านเมื่อ</b> ตารางถูก (โค้ชสุ่มตรวจ 3 แถว) และตอบได้ว่า 74 คือ 7.4 A เพราะเก็บเป็นสิบเท่า</div>
</div>
</div>

<div class="tip">① Coil สวิตช์ · Discrete ไฟแสดง · Input หน้าปัด · Holding ปุ่มหมุน ② อ่าน FC1 FC2 FC4 FC3 · เขียน Coil FC5 · Holding FC6 ③ ดูหน้า "รีจิสเตอร์สี่ชนิด" ④ แตะ + - แล้วไม่ขยับทีละ 10: ยังไม่ได้กด Run on Emulator ใหม่หลังแก้บรรทัด 69</div>

---

## ได้ PLC และ broker จากไหน (ก่อนเรียน BENTO Scene คาบ 9)

| ของ | ที่ได้มา | ข้อควรรู้ |
|---|---|---|
| PLC | **จำลองในไฟล์** (`SCENE_IP` ว่าง) | จอขึ้น "SIM PLC จำลองในไฟล์" ตารางเหมือน Scene |
| PLC | **จำลองของ Emulator** (ใส่ `SCENE_IP` แล้ว Run on Emulator) | คนละโรงงานกับ Scene จอบอกว่า "ค่าไม่ตรงชุด" |
| PLC | **BENTO Scene** (พอร์ต Modbus TCP ดูจากแผงต่อบอร์ด) | Scene ที่เพิ่งติดตั้งปิดเซิร์ฟเวอร์ Modbus ไว้ เปิดตามหน้าถัดไป ขั้น 1–5 |
| broker | **broker.bentoedge.com** : 8886 (Eva Kit, TLS) | ต้องมีบัญชีจาก /me · topic `bento/<ชื่อผู้ใช้>/...` ของเราเท่านั้น |
| broker | **broker.bentoedge.com** : 1884 (reTerminal) | ไม่เข้ารหัส (reTerminal ไม่มี TLS) ใช้เฉพาะรหัสห้องเรียน ห้ามใช้รหัสส่วนตัว |
| broker | **Scene** (พอร์ต MQTT ดูจากแผงต่อบอร์ด) | คาบ 9 เป็นต้นไป วงแลนปิดของห้อง |
| ไม่มี | `BROKER = ""` | SIM ใช้ค่าจำลอง ไม่ต่อใคร |
| แชร์กับเพื่อน | ส่งเข้า `class/<รหัสรุ่น>/<ชื่อผู้ใช้>/...` | เพื่อนฟังที่ `class/<รหัสรุ่น>/#` |

---

## เพิ่มเติม A: เปิดเซิร์ฟเวอร์ Modbus ใน Scene ให้ reTerminal

<div class="shot"><img src="img/course/s06-modbus-access.webp" alt="ซ้าย หน้าตั้งค่า การเข้าถึง Modbus ช่องระบบเลือกสายการผลิตบรรจุขวด PET สวิตช์เปิดเซิร์ฟเวอร์ Modbus ของระบบนี้ ช่องเพิ่มที่อยู่และปุ่มเพิ่ม ขวา หน้าต่างยืนยันว่าเป็นเจ้าของ ช่องรหัสลับของเจ้าของ ปุ่มยืนยัน และรายการเครื่องที่เชื่อมต่อได้ที่มีปุ่มลบ" style="max-height:330px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.7 สายการผลิตบรรจุขวด PET ที่แชร์แล้ว · ซ้าย: ก่อนเปิด · ขวา: หลังกด เพิ่ม และหลังกด ยืนยัน · IP ในภาพถูกปิดไว้ · เลขในภาพตรงกับขั้นด้านล่าง</div>

<p style="font-size:.7em;margin:.35em 0 .2em"><b>โค้ชทำให้ดู</b> (ใช้ reTerminal จริง) ถ้าไม่พร้อม ดูภาพข้างบนแล้วทำ "ลองเล่น (1/2)" ใน Emulator แทน · Scene ต้องแชร์แล้ว (<b>ตั้งค่า</b> › <b>การเชื่อมต่อ</b> › <b>เครือข่าย</b> › <b>ใครเชื่อมต่อได้</b> ขึ้น <b>ทุกเครื่องในเครือข่าย</b>) · เปิด <b>ตั้งค่า</b> › <b>การเชื่อมต่อ</b> › <b>ความปลอดภัย</b> › เลื่อนลงถึง <b>การเข้าถึง Modbus</b></p>
<div class="play" style="grid-template-columns:1fr 1fr;gap:18px">
<ol class="steps">
<li><span>ช่อง <b>ระบบ</b> เลือกระบบที่จะให้อ่าน (ช่องนี้ไม่เปลี่ยนตามระบบที่เปิดอยู่ ต้องเลือกเอง)</span></li>
<li><span>เปิดสวิตช์ <b>เปิดเซิร์ฟเวอร์ Modbus ของระบบนี้</b></span></li>
<li><span>3.1 ช่อง <b>เพิ่มที่อยู่</b> พิมพ์ IP ของ reTerminal<br>3.2 กด <b>เพิ่ม</b></span></li>
</ol>
<ol class="steps" style="counter-reset:st 3">
<li><span>4.1 หน้าต่าง <b>ยืนยันว่าเป็นเจ้าของ</b> พิมพ์ <b>รหัสลับของเจ้าของ</b> (ที่ตั้งตอนแชร์ Scene)<br>4.2 กด <b>ยืนยัน</b></span></li>
<li><span>5.1 หน้าเลื่อนไปล่างสุดเอง เลื่อนกลับขึ้นมาดู <b>เครื่องที่เชื่อมต่อได้</b> ต้องขึ้น IP นั้นพร้อมปุ่ม <b>ลบ</b><br>5.2 กด ✕ ปิดหน้าตั้งค่า</span></li>
</ol>
</div>



---

## เพิ่มเติม A: ให้ Scene บอก IP ของ reTerminal

<ol class="steps">
<li><span>1.1 <b>โค้ชทำให้ดู:</b> เปิด <code>modbus-register-browser</code> ที่ reTerminal<br>1.2 บรรทัด 1 ใส่ <code>SCENE_IP</code> เป็น IP ของโน้ตบุ๊กที่เปิด Scene<br>1.3 บรรทัด 5 ใส่ <code>PLC_PORT</code> เป็นเลข <b>Modbus TCP</b> บนแผงต่อบอร์ด<br>1.4 กด <b>Program to Device</b> ลง reTerminal</span></li>
<li><span>2.1 ที่ Scene ดูด้านบนของแผงต่อบอร์ด ขึ้นข้อความ "Scene ปิดการเชื่อมต่อ Modbus จาก" ตามด้วย IP ของ reTerminal<br>2.2 กดปุ่ม <b>อนุญาตที่อยู่นี้</b> ช่อง <b>เพิ่มที่อยู่</b> จะมี IP ใส่ไว้ให้<br>2.3 ทำต่อจากขั้น 3 ของหน้าก่อน (กด <b>เพิ่ม</b> ยืนยันรหัสลับของเจ้าของ)</span></li>
</ol>

<div class="see"><b>ควรเห็น</b> <b>เครื่องที่เชื่อมต่อได้</b> มี IP ของ reTerminal พร้อมปุ่ม <b>ลบ</b> แล้ว reTerminal อ่านค่า PLC ได้ ถ้าไม่มีข้อความ "Scene ปิดการเชื่อมต่อ" แปลว่ายังไม่ได้เปิดสวิตช์ <b>เปิดเซิร์ฟเวอร์ Modbus ของระบบนี้</b> หรือ <code>PLC_PORT</code> ไม่ตรงกับแผงต่อบอร์ด</div>

<div class="no">ถ้าไม่มี reTerminal: ทำ "ลองเล่น (1/2)" ใน Emulator ใส่ <code>SCENE_IP = "127.0.0.1"</code> จะอ่าน PLC จำลองของ Emulator แทน</div>

<div class="tip">เครื่องอื่นในเครือข่ายอ่านได้อย่างเดียวจนกว่าเจ้าของจะกำหนดช่วงรีจิสเตอร์ที่เขียนได้ (<b>ช่วงรีจิสเตอร์ที่เขียนได้</b> ในหน้า <b>การเข้าถึง Modbus</b>) งานในคาบนี้อ่านอย่างเดียวจึงไม่ต้องตั้ง</div>

---

<!-- _class: brk -->

# พัก 10 นาที

กลับมาแล้วต่อกิจกรรม 3: สายแรกจาก Eva Kit ถึง reTerminal

---

<!-- _class: sec -->

<div class="when">1:45 – 2:20 · ลงมือ กิจกรรม 3 → 4 (Eva → reTerminal)</div>

# สายแรก: Eva Kit → broker → reTerminal

<div class="lead">ตั้ง DESK เลขเดียวกันทั้งสองไฟล์ แล้วค่าจริงจากโต๊ะเราจะขึ้นจอหน้างานของเรา · ฝั่ง Eva ใช้บอร์ดจริงหรือ Emulator · ฝั่ง reTerminal เราลองใน Emulator โค้ชสาธิตบนบอร์ดจริง</div>

<div class="flow"><b>ไฟล์ Eva<br>ตั้ง DESK</b><i>→</i><b>Program to Device<br>ลง Eva Kit</b><i>→</i><b>ไฟล์ reTerminal<br>DESK เดียวกัน</b><i>→</i><b>Run on Emulator<br>แท็บ reTerminal</b><i>→</i><b>หมุนลูกบิด<br>ดู LIVE</b></div>

<div class="budget"><span>Eva <b>TLS 8886</b></span><span>reTerminal <b>bento-esi-ret-07</b> · <b>1884</b></span><span>topic <b>bento/&lt;ชื่อผู้ใช้&gt;/eva-07/field</b> · <b>/ack</b></span></div>

---

## กิจกรรม 3 (1/4) ส่งค่าจาก Eva ขึ้น broker

<div class="play">
<div>
<figure><img src="img/course/s06-eva-live.webp" alt="จอ Eva Kit อุปกรณ์ภาคสนาม eva-00 ป้าย LIVE"><figcaption>ฝั่ง Eva: <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s07-modbus-link/examples/eva_field_node.py" target="_blank"><code>eva_field_node.py</code></a></figcaption></figure>
<div class="credit">ภาพจาก BENTO Emulator ที่รันด้วย <code>DESK = "07"</code> เลขในภาพตรงกับขั้นทางขวา ไฟล์อยู่ใน <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/tree/main/sessions/s07-modbus-link/examples" target="_blank">sessions/s07-modbus-link/examples/</a></div>
</div>
<div>
<p style="font-size:.72em;margin:0 0 .3em"><b>ก่อนเริ่ม</b> มีชื่อผู้ใช้จาก /me กับรหัสผ่านบนบัตร และ Eva ต่อ Wi-Fi ที่ออกอินเทอร์เน็ตได้แล้ว (แตะการ์ด <b>Wi-Fi Setting</b> บนจอ Eva)</p>
<ol class="steps">
<li><span>1.1 กด <b>Welcome</b> เลือก <b>PSoC Edge Eval Kit</b> แล้วกด ✕<br>1.2 เสียบสาย USB กด <b>Connect</b> เลือก <b>KitProg3</b><br>1.3 เปิดลิงก์ <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s07-modbus-link/examples/eva_field_node.py" target="_blank"><code>eva_field_node.py</code></a> กดไอคอน <b>Copy raw file</b> ข้างปุ่ม <b>Raw</b><br>1.4 คลิกในตัวแก้ไขของ IDE กด Ctrl+A แล้ว Ctrl+V (Mac: ⌘A ⌘V) วางทับทั้งไฟล์ ต้องได้ครบ 288 บรรทัด<br>1.5 บรรทัด 37 <code>DESK</code> แก้ 00 เป็นเลขโต๊ะ<br>1.6 กด <b>Program to Device</b><br>1.7 จอ Eva ขึ้นฟอร์ม <b>บัญชีโบรกเกอร์ห้องเรียน</b> พิมพ์ชื่อผู้ใช้กับรหัสผ่าน แล้วแตะ <b>เชื่อมต่อ</b><br>1.8 ดูมุมขวาบนจอ Eva ต้องเป็น <b>LIVE</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอ Eva ป้าย <b>LIVE</b> มุมขวาบน ถ้าขึ้น LOST แปลว่ายังต่อ broker ไม่ได้ (ลองใหม่เองทุก 10 วินาที) ให้อ่านบรรทัดล่างของจอ</div>

<div class="no">ไม่มีบอร์ด Eva: ทำ 1.1 แล้ว 1.3–1.5 ในแท็บ IDE แล้วกด <b>▶ Run on Emulator</b> แทน 1.6 พิมพ์ชื่อผู้ใช้กับรหัสผ่านในฟอร์มบนจอ Emulator</div>
</div>
</div>

<div class="tip">① "ยังไม่ต่อ Wi-Fi": แตะการ์ด Wi-Fi Setting บนจอ Eva ② "รหัสผิด รันใหม่": ตรวจชื่อผู้ใช้กับรหัสที่ /me แล้วกด Program to Device ใหม่ ③ ไฟล์ Eva ได้ไม่ครบ 288 บรรทัด: วางโดยไม่กด Ctrl+A ก่อน กลับไปวางใหม่</div>

---

## กิจกรรม 3 (2/4) เลือกบอร์ดและวางไฟล์ฝั่ง reTerminal

<p style="font-size:.78em;margin:0 0 .3em"><b>ก่อนเริ่ม</b> Eva ขึ้น <b>LIVE</b> แล้ว (หรือรันใน Emulator) · ขั้นนี้ทำในแท็บ IDE ที่สอง (เปิด <code>ide.bentoedge.com</code> อีกแท็บ) ไม่ต้องมี reTerminal · โค้ชทำซ้ำบน reTerminal จริงให้ดู</p>

<ol class="steps" style="counter-reset:st 1">
<li><span>2.1 กด <b>Welcome</b> พิมพ์ reTerminal ในช่อง <b>Search boards...</b> คลิก <b>BENTO RPi (reTerminal)</b> แล้วกด ✕<br>2.2 เปิดลิงก์ <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s07-modbus-link/examples/reterminal_panel.py" target="_blank"><code>reterminal_panel.py</code></a> กดไอคอน <b>Copy raw file</b> ข้างปุ่ม <b>Raw</b><br>2.3 คลิกในตัวแก้ไขของ IDE กด Ctrl+A แล้ว Ctrl+V (Mac: ⌘A ⌘V) วางทับทั้งไฟล์<br>2.4 บรรทัด 30 <code>DESK</code> แก้เป็น<b>เลขเดียวกับ Eva</b></span></li>
</ol>

<div class="see"><b>ควรเห็น</b> ตัวแก้ไขแสดงไฟล์ <code>reterminal_panel.py</code> บรรทัด 30 เป็นเลขโต๊ะของเรา หน้าถัดไปกด Run on Emulator แล้วใส่บัญชี</div>

<div class="tip">วางโดยไม่กด Ctrl+A ก่อน โค้ดเก่าจะค้างปนอยู่ในไฟล์ <code>DESK</code> ของสองไฟล์ต้องเป็นเลขเดียวกัน ไม่งั้น reTerminal ไม่เห็นค่าจาก Eva</div>

---

## กิจกรรม 3 (3/4) รันฝั่ง reTerminal แล้วใส่บัญชี

<p style="font-size:.78em;margin:0 0 .3em"><b>ก่อนเริ่ม</b> ใช้ชื่อผู้ใช้จาก /me และรหัสผ่านบนบัตรชุดเดียวกับที่ใส่ใน Eva</p>

<ol class="steps" style="counter-reset:st 1">
<li><span>2.5 กด <b>▶ Run on Emulator</b><br>2.6 ในฟอร์ม <b>บัญชีโบรกเกอร์ห้องเรียน</b> บนจอ พิมพ์ชื่อผู้ใช้กับรหัสผ่านชุดเดียวกับ Eva แล้วแตะ <b>เชื่อมต่อ</b><br>2.7 ดูป้าย <b>LIVE</b> บนจอ Emulator<br>2.8 <b>โค้ชสาธิต:</b> บน reTerminal จริงแป้นพิมพ์พิมพ์ตัวเลขและแถว q-p, a-l ไม่ได้ จึงใส่บรรทัด 40 <code>CLASS_USER</code> กับบรรทัด 41 <code>CLASS_PASSWORD</code> ในไฟล์ แล้วกด <b>Program to Device</b> ถ้าบอร์ดไม่พร้อม ดูภาพหน้าถัดไป</span></li>
</ol>

<div class="see"><b>ควรเห็น</b> จอ Emulator ป้าย <b>LIVE</b> ถ้าค้างที่ SIM แปลว่ายังต่อ broker ไม่ได้ (ลองใหม่เองทุก 10 วินาที) ถ้าขึ้น "รหัสผิด รันใหม่" ให้ตรวจชื่อผู้ใช้กับรหัสที่ /me แล้ว Run ใหม่</div>

<div class="warn">ฟอร์มบนจอไม่เก็บรหัสลงไฟล์ ใน Emulator ปล่อย <code>CLASS_USER</code> กับ <code>CLASS_PASSWORD</code> ว่างไว้ · ไฟล์ที่ใส่รหัสแล้ว (ที่โค้ชใช้กับบอร์ดจริง) ห้าม commit ห้ามแชร์ และลบรหัสออกเมื่อเลิกคลาส</div>

---

## กิจกรรม 3 (4/4) ดูค่าวิ่งจาก Eva ไปถึง reTerminal

<div class="play">
<div>
<figure><img src="img/course/s06-ret-live.webp" alt="จอ reTerminal ค่าจาก eva-00 ป้าย LIVE วงโค้ง 50 เปอร์เซ็นต์ บรรทัดสถานะ รับค่าจาก eva-00 อยู่"><figcaption>ฝั่ง reTerminal: <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s07-modbus-link/examples/reterminal_panel.py" target="_blank"><code>reterminal_panel.py</code></a></figcaption></figure>
<div class="credit">ภาพจาก BENTO Emulator ที่รันด้วย <code>DESK = "07"</code> เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 2">
<li><span>3.1 หมุนลูกบิด POTEN บน Eva ดูวงโค้งบนจอ reTerminal (แท็บ Emulator) ขยับตาม<br>3.2 แตะแผ่นสัมผัสบน Eva ดูไฟ "ปุ่มเรียก" ติด<br><small>ไม่มี Eva: ใช้แผงฮาร์ดแวร์จำลองของแท็บ Eva (ปุ่ม <b>HW</b>) หมุน POTEN แทน</small></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอ reTerminal ขึ้น <b>LIVE</b> วงโค้งขยับตามลูกบิดภายในราว 2 วินาที แตะแผ่นสัมผัสแล้วไฟ "ปุ่มเรียก" ติด · <b>ผ่านเมื่อ</b> บอกได้ว่า client id ของสองบอร์ดคืออะไร ทำไมต้องไม่ซ้ำ</div>
</div>
</div>

<div class="tip">① ค่าไม่ขยับ: <code>DESK</code> หรือบัญชีสองไฟล์ไม่ตรงกัน ② client id ซ้ำ สองโปรแกรมของบัญชีเดียวผลัดกันหลุด ③ Eva ขึ้น LOST: กลับไปหน้า (1/4) อ่านบรรทัดล่างของจอ Eva</div>

---

## หัวใจของโค้ด กิจกรรม 3: ส่งเมื่อเปลี่ยน ฟังแล้วจดเวลา

<div class="cols">
<div>

```python
# eva_field_node.py
mqtt.connect(broker=BROKER, port=8886,   # ① TLS 8886
             username=USER, password=PASS, tls=True)
T_FIELD = PREFIX + DEVICE + "/field"
def need_send(now, last_at, call, last_call):
    if call != last_call:           # ② ปุ่มเรียกเปลี่ยน: ส่งทันที
        return True
    return time.ticks_diff(now, last_at) >= SEND_MS
payload = json.dumps({"dev": DEVICE, "n": L["n"] + 1,
                      "level": level, "call": call})
mqtt.publish(T_FIELD, payload)      # สั้นกว่า 255 ไบต์
```

</div>
<div>

```python
# reterminal_panel.py
for i in range(6):       # อ่านที่ค้าง ไม่เกิน 6 ต่อรอบ
    m = mqtt.get_message()
    if not m:
        break
    try:
        d = json.loads(m[1])
    except ValueError:   # ข้อความเสีย: ข้ามไป
        continue
    ...
    V["at"] = time.ticks_ms()     # ③ จดว่าค่ามาเมื่อไร
```

</div>
</div>

<div class="anim-in">
<p>① Eva ต่อแบบเข้ารหัส (<code>tls</code> เป็นคีย์เวิร์ด) ต้องเฟิร์มแวร์ 1.13.4 ขึ้นไป รหัสผ่านใช้รหัสบนบัตร (ไม่มีบัตร ขอใหม่ที่ /me) ไม่เขียนลงไฟล์ · client id ซ้ำ broker เตะตัวเก่าออก · ② ส่งทุก 2 วินาทีแม้ค่านิ่ง ปลายทางจึงรู้ว่ายังอยู่ · ③ เวลาที่จดไว้ใช้ต่อในกิจกรรม 4 เพื่อบอกว่าค่ายังสดไหม</p>
</div>

---

## ค่าไม่สด จอต้องบอก

<div class="fig">
<svg viewBox="0 0 1100 360" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:360px" role="img" aria-label="Eva ส่งค่าทุก 2 วินาที แล้วถูกถอดสาย อายุของค่าล่าสุดเพิ่มจนเกิน STALE_MS จอเปลี่ยนเป็นข้อมูลขาด">
<rect x="20" y="40" width="190" height="120" rx="16" fill="#e3f2fd" stroke="#1e88e5" stroke-width="4"/>
<text x="115" y="92" font-size="22" font-weight="700" fill="#1565c0" text-anchor="middle">Eva Kit</text>
<text x="115" y="122" font-size="15" fill="#37474f" text-anchor="middle">ส่งทุก 2 วินาที</text>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.3;0.31;1"/><path d="M60 60 l110 80 M170 60 l-110 80" stroke="#c62828" stroke-width="8"/><text x="115" y="190" font-size="18" font-weight="700" fill="#c62828" text-anchor="middle">ถอดสาย USB</text></g>
<path d="M212 100 H690" stroke="#ffb74d" stroke-width="4" stroke-dasharray="9 7"/>
<g opacity="1"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="1;1;0;0" keyTimes="0;0.3;0.301;1"/><g><animateMotion dur="2s" repeatCount="indefinite" path="M212 100 H690"/><circle r="9" fill="#ef6c00"/></g></g>
<rect x="690" y="20" width="390" height="190" rx="16" fill="#1b232c" stroke="#455a64" stroke-width="4"/>
<text x="710" y="52" font-size="16" fill="#90a4ae">ระดับน้ำ</text>
<g><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="1;1;0;0" keyTimes="0;0.667;0.668;1"/><text x="710" y="118" font-size="52" font-weight="700" fill="#fff">62 %</text><rect x="980" y="34" width="80" height="32" rx="6" fill="#3ddc84"/><text x="1020" y="57" font-size="17" font-weight="700" fill="#1b232c" text-anchor="middle">LIVE</text><text x="710" y="160" font-size="20" font-weight="700" fill="#3ddc84">ปกติ</text></g>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.667;0.668;1"/><text x="710" y="118" font-size="52" font-weight="700" fill="#607d8b">-- %</text><rect x="980" y="34" width="80" height="32" rx="6" fill="#e53935"/><text x="1020" y="57" font-size="17" font-weight="700" fill="#fff" text-anchor="middle">ขาด</text><text x="710" y="160" font-size="20" font-weight="700" fill="#ffb020">ข้อมูลขาด ไปดูที่หน้างาน</text></g>
<text x="710" y="192" font-size="14" fill="#90a4ae">ค่าล่าสุดเมื่อ … วินาทีก่อน</text>
<text x="20" y="262" font-size="17" font-weight="700" fill="#37474f">อายุของค่าล่าสุด</text>
<rect x="200" y="244" width="880" height="28" rx="14" fill="#eceff1"/>
<path d="M786 236 V282" stroke="#c62828" stroke-width="4"/><text x="786" y="302" font-size="16" font-weight="700" fill="#c62828" text-anchor="middle">STALE_MS 6000</text>
<g transform="translate(200 244)"><g><animateTransform attributeName="transform" type="scale" dur="12s" repeatCount="indefinite" values="1 1;195 1;1 1;860 1;860 1" keyTimes="0;0.1666;0.1667;0.9;1"/><rect x="0" y="0" width="1" height="28" fill="#ffb74d"/></g></g>
<text x="200" y="336" font-size="17" fill="#37474f"><tspan font-family="monospace">fresh = age &lt; STALE_MS</tspan> · ไม่สด = โชว์ <tspan font-family="monospace">-- %</tspan> ป้าย "ขาด" ไม่ค้างค่าเก่า</text>
</svg>
</div>

ควรเห็น Eva ส่งค่าทุก 2 วินาที พอถอดสาย อายุของค่าล่าสุดเพิ่มขึ้นเรื่อย ๆ จนเกิน STALE_MS แล้วจอเปลี่ยนเป็น "ข้อมูลขาด"

<div class="credit"><a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s07-modbus-link/examples/reterminal_panel.py" target="_blank">reterminal_panel.py</a> ฟังก์ชัน draw() · หลักเดียวกับ SIM / LIVE / LOST ของคาบ 6</div>

---

## กิจกรรม 4 ทำให้จอบอกเมื่อข้อมูลขาด + คำรับทราบ

<p style="font-size:.72em;margin:0 0 .3em"><b>ก่อนเริ่ม</b> ใช้คู่ไฟล์จากกิจกรรม 3 ทั้ง Eva และจอ reTerminal (แท็บ Emulator) ต้องขึ้น <b>LIVE</b> อยู่</p>

<div class="play">
<div>
<div class="shot"><img src="img/course/s06-ret-stale.webp" alt="จอ reTerminal เมื่อ Eva เงียบ ป้ายขาด ข้อมูลขาด ไปดูที่หน้างาน ขีดขีดเปอร์เซ็นต์ ปุ่มรับทราบ" style="max-height:400px"></div>
<div class="credit">ภาพจาก BENTO Emulator 10 วินาทีหลัง Eva หยุดส่ง · เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<ol class="steps">
<li><span>1.1 ถอดสาย USB ของ Eva แล้วจับเวลา<br>1.2 รอจนจอ reTerminal ขึ้นป้าย <b>ขาด</b><br>1.3 เสียบสาย USB กลับ รอป้าย <b>LIVE</b><br><small>ไม่มี Eva: ปิดแท็บ Eva Emulator แทนถอดสาย แล้วรันใหม่เมื่อจะให้กลับมา</small></span></li>
<li><span>2.1 แตะ <b>รับทราบ</b> บนจอ reTerminal (แท็บ Emulator)<br>2.2 ดูจอ Eva</span></li>
<li><span>3.1 ในไฟล์ reterminal_panel.py บรรทัด 32 <code>STALE_MS = 6000</code> แก้เป็น <code>4000</code><br>3.2 บรรทัด 31 <code>LOW, HIGH = 20, 80</code> แก้เป็นเกณฑ์ของหน้างานเรา</span></li>
<li><span>4.1 กด <b>▶ Run on Emulator</b> ในแท็บ reTerminal อีกครั้ง<br>4.2 ทำข้อ 1 ซ้ำ ดูว่าป้าย <b>ขาด</b> ขึ้นเร็วขึ้น<br><small>โค้ชสาธิตบน reTerminal จริง (Program to Device) ถ้าบอร์ดพร้อม</small></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> Eva เงียบแล้วจอ reTerminal ขึ้น "ข้อมูลขาด ไปดูที่หน้างาน" <code>-- %</code> ป้าย "ขาด" ภายในเวลาที่ตั้ง · แตะรับทราบแล้ว Eva ขึ้น "จอหน้างานรับทราบแล้ว #n" · <b>ผ่านเมื่อ</b> หมุนข้ามเกณฑ์ใหม่แล้วคำบนจอเปลี่ยน</div>
</div>
</div>

<div class="tip">① ดู <code>draw()</code> บรรทัด <code>fresh = age &lt; STALE_MS</code> ② คำรับทราบไปที่ <code>T_ACK</code> Eva ต้อง subscribe ไว้ (ดู <code>link()</code>) ③ ดูหน้า "ค่าไม่สด จอต้องบอก"</div>

---

<!-- _class: sec -->

<div class="when">2:20 – 2:45 · งานรวม (ระดับ 5)</div>

# งานรวม · สายสนามของสายงานฉัน

<div class="lead">เปลี่ยนคู่ไฟล์เริ่มต้นให้เป็นเรื่องของหน้างานตัวเอง และอธิบายได้ทุกทางที่ข้อมูลเดิน</div>

<div class="flow"><b>Eva<br>read_field()</b><i>→</i><b>Eva<br>send() JSON</b><i>→</i><b>broker<br>topic</b><i>→</i><b>reTerminal<br>listen()</b><i>→</i><b>reTerminal<br>draw()</b></div>

---

## งานรวม เพิ่มค่าใหม่ 1 ค่า แล้ววาดแผนที่ของข้อมูล

<div class="cols">
<div>
<div class="boss">

1. เลือก 1 คำถามของคนหน้าจอ (DT คาบ 6) ที่ Eva ตอบได้จริง
2. Eva: เพิ่มค่าใหม่จากเซนเซอร์จริงลง JSON เช่น `slider` จาก `s["capsense"]` หรือ `s["bmi270"]["az"]` (รวม < 255 ไบต์)
3. reTerminal (รันในแท็บ Emulator): แสดงค่าใหม่ เปลี่ยนหัวจอ คำบนป้าย และเกณฑ์เป็นภาษาของหน้างาน
4. วาดแผนที่ 1 หน้า: Eva (client id) → topic → broker (ชื่อ:พอร์ต) → topic → reTerminal และทางกลับของคำรับทราบ
5. สาธิตให้โค้ชดู 2 นาที (ไม่มี Eva: ใช้แผงฮาร์ดแวร์จำลองของแท็บ Eva) โค้ชลงบอร์ด reTerminal จริงให้ดูถ้าพร้อม

**ควรเห็น:** ค่าใหม่ขึ้นบนจอ reTerminal พร้อมป้าย LIVE ขยับตามบอร์ด Eva (หรือแผงจำลอง) · **ผ่านเมื่อ:** ค่าใหม่ขึ้นแบบ LIVE · ใช้คำของหน้างาน · ข้อมูลขาดแล้วจอยังบอก · ชี้บรรทัดที่แก้ได้ทุกจุด · ตอบคำถามเรื่องแผนที่ได้ 1 ข้อ

</div>
</div>
<div class="c40">
<div class="fig">
<svg viewBox="0 0 420 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:330px" role="img" aria-label="สี่จุดที่ต้องแก้ เพิ่มค่าใน read_field และ send ฝั่ง Eva อ่านด้วย d.get ใน listen และสั่ง text ใน draw ฝั่ง reTerminal">
<g font-size="17" font-weight="700" text-anchor="middle">
<rect x="10" y="10" width="190" height="64" rx="10" fill="#e3f2fd" stroke="#1e88e5" stroke-width="3"/><text x="105" y="38" fill="#1565c0">1 read_field()</text><text x="105" y="62" font-size="14" font-weight="400" fill="#37474f">อ่านค่าใหม่</text>
<rect x="220" y="10" width="190" height="64" rx="10" fill="#e3f2fd" stroke="#1e88e5" stroke-width="3"/><text x="315" y="38" fill="#1565c0">2 send()</text><text x="315" y="62" font-size="14" font-weight="400" fill="#37474f">ใส่ลง JSON</text>
<rect x="10" y="250" width="190" height="64" rx="10" fill="#e0f2f1" stroke="#00897b" stroke-width="3"/><text x="105" y="278" fill="#00695c">4 draw()</text><text x="105" y="302" font-size="14" font-weight="400" fill="#37474f">.text() ป้ายใหม่</text>
<rect x="220" y="250" width="190" height="64" rx="10" fill="#e0f2f1" stroke="#00897b" stroke-width="3"/><text x="315" y="278" fill="#00695c">3 listen()</text><text x="315" y="302" font-size="14" font-weight="400" fill="#37474f">d.get("ชื่อ")</text>
<rect x="130" y="130" width="160" height="64" rx="10" fill="#ede7f6" stroke="#5e35b1" stroke-width="3"/><text x="210" y="168" fill="#4527a0">broker</text>
</g>
<g fill="none" stroke="#90a4ae" stroke-width="3"><path d="M200 42 H220"/><path d="M315 74 L260 130"/><path d="M260 194 L315 250"/><path d="M220 282 H200"/></g>
<g><animateMotion dur="4s" repeatCount="indefinite" path="M105 74 V100 H315 V74 M315 74 L260 130 L260 194 L315 250 L220 282 L105 282"/><circle r="8" fill="#ef6c00"/></g>
</svg>
</div>
<div class="tip">ฝั่ง Eva แก้ให้ครบ 4 จุด: <code>return</code> บรรทัด 76 · บรรทัด 276 <code>level, call = v</code> · บรรทัด 281 <code>send(level, call)</code> · <code>send()</code> บรรทัด 247–249 · ฝั่ง reTerminal ป้ายใหม่สร้างครั้งเดียวในส่วน 4) หน้าจอ แล้วสั่ง <code>.text()</code> ใน <code>draw()</code></div>
</div>
</div>

---

## ความสามารถเพิ่มเติม (ไม่บังคับ) ทำเพิ่มถ้าเสร็จเร็ว

<div class="trio">
<figure><img src="img/course/s06-regbrowser-plain.webp" alt="จอดูทุก register ของ PLC 8 แถว ค่าดิบและค่าที่แปลงแล้ว"><figcaption><b>เพิ่มเติม A PLC ตัวจริงใน Scene (โค้ชสาธิตกับ reTerminal จริง ถ้าไม่พร้อมใช้ภาพนี้)</b> โค้ชเปิดระบบ สายการผลิตบรรจุขวด PET เปิดเซิร์ฟเวอร์ Modbus ของระบบนั้น และเพิ่ม IP ของ reTerminal (ขั้น 1–5 หน้า "PLC ใน BENTO Scene") · โค้ชใส่ IP ในบรรทัด 1 <code>SCENE_IP</code> และเลข Modbus TCP ในบรรทัด 5 <code>PLC_PORT</code> ของ <a href="https://ide.bentoedge.com/?example=modbus-register-browser" target="_blank"><code>modbus-register-browser</code></a> · ควรเห็นครบ 8 แถว "อ่านสำเร็จ" เดินขึ้น · เราใน Emulator ใส่ <code>SCENE_IP = "127.0.0.1"</code> · ผ่านเมื่อบอกได้ว่าทำไมจอนี้อ่านอย่างเดียว</figcaption></figure>
<figure><img src="img/course/s06-eva-plain.webp" alt="จอ Eva ส่งค่าจริงออกไป ป้าย LIVE"><figcaption><b>เพิ่มเติม B ฝึกที่บ้านใน BENTO Emulator</b> สองแท็บ: PSoC Edge Eval Kit รัน <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s07-modbus-link/examples/eva_field_node.py" target="_blank"><code>eva_field_node.py</code></a> · BENTO RPi (reTerminal) รัน <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s07-modbus-link/examples/reterminal_panel.py" target="_blank"><code>reterminal_panel.py</code></a> · ใส่บัญชีจาก /me เดียวกันทั้งสองแท็บ · ผ่านเมื่อแท็บ reTerminal ขึ้น LIVE ตามลูกบิด</figcaption></figure>
<figure><img src="img/ex/modbus-line-overview.webp" alt="จอภาพรวมสายการผลิต L-3 งานดี งานเสีย กำลังไฟ"><figcaption><b>เพิ่มเติม C ภาพรวมสายการผลิต</b> เปิด <a href="https://ide.bentoedge.com/?example=modbus-line-overview" target="_blank"><code>modbus-line-overview</code></a> กด <b>Run on Emulator</b> (ไม่มีบน Eva Kit อ่านใน Emulator เท่านั้น) · ควรเห็นจอภาพรวมสายการผลิต · ผ่านเมื่อบอกได้ว่าจอนี้อ่านรีจิสเตอร์ชนิดไหนบ้าง และเขียนอะไรกลับไปที่ PLC</figcaption></figure>
</div>

<div class="credit">ภาพจาก BENTO Emulator · ความสามารถเพิ่มเติมไม่นับระดับ ทำได้หลังผ่านงานรวมแล้ว</div>

---

## Design Thinking: แผนที่การเดินทางของข้อมูล

<div class="dt">

**ขั้น Define (ต่อ)** · `design-thinking/dt-2-define_th.md` ข้อ 4 · นำ 3 คำถามของคนหน้าจอจากคาบ 6 มาเขียนทีละคำถาม

</div>

| คำถามของคนหน้าจอ | ค่าอะไร | วัดด้วยอะไร (Eva) | ส่งบ่อยแค่ไหน | topic | ถ้าค่าขาดจอบอกว่า |
|---|---|---|---|---|---|
| ถังจะหมดก่อนกะจบไหม | ระดับน้ำ % | ลูกบิดแทนเซนเซอร์ | ทุก 2 วินาที | `bento/<ชื่อผู้ใช้>/eva-07/field` | "ข้อมูลขาด ไปดูที่หน้างาน" |
| | | | | | |

<div class="think">ถ้ามีคำสั่งที่ทำให้ของในหน้างานขยับ (ปั๊ม วาล์ว มอเตอร์) เขียนว่าใครตัดสินใจจริง: คน PLC หรือบอร์ด และปุ่มหยุดฉุกเฉินอยู่ที่ไหน · คาบ 8 จะใช้แผนที่นี้คิดไอเดีย</div>

---

## ผสมจริง + จำลอง ขั้น B: ในจอเดียวมีทั้งค่าจริงและค่าจำลอง

<div class="quest"><b class="lv">ผสมจริง + จำลอง</b> เห็นสองที่มาในจอเดียว<br><b>ทำ:</b> จอ reTerminal อ่านทะเบียนจาก PLC จำลองของ Scene ทาง Modbus และรับค่าจาก Eva Kit ทาง MQTT ชี้ว่าค่าไหนมาทางไหน<br><b>ผ่านเมื่อ:</b> ชี้ได้ 1 ค่า <b>จริง</b> (จาก Eva) และ 1 ค่า <b>จำลอง</b> (PLC ของ Scene) บนจอหรือในแผงข้อความ MQTT</div>

<div class="tip">ป้าย <b>จริง</b> / <b>จำลอง</b> และคอลัมน์ <b>ที่มา</b> บอกว่าค่ามาจากไหน ขั้นเต็มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/HYBRID_th.md" target="_blank">ผสมจริง + จำลอง</a> ขั้น D (แทน gateway หรือ PLC) จะมาทีหลัง</div>

---

## ใช้โบรกเกอร์ห้องเรียน broker.bentoedge.com

<div class="quest"><b class="lv">โบรกเกอร์ห้องเรียน</b> ต่อ broker.bentoedge.com ด้วยบัญชีของตัวเอง และรู้ว่า topic ขึ้นต้นด้วยอะไร<br><b>ทำ:</b><br>1) เตรียมชื่อผู้ใช้จาก /me (พิมพ์เล็ก) กับรหัสผ่านบนบัตร<br>2) ไฟล์ <code>eva_field_node.py</code> และ <code>reterminal_panel.py</code> ตั้งไว้ที่ <code>broker.bentoedge.com</code> แล้ว สวิตช์ <code>USE_CLASS_BROKER = True</code> (<code>False</code> = SIM ไม่ต่อใคร)<br>3) Eva: กด <b>Program to Device</b> จอขึ้นฟอร์ม <b>พิมพ์ชื่อผู้ใช้กับรหัสผ่านบนจอ</b> แล้วแตะ <b>เชื่อมต่อ</b> (ไม่เก็บลงไฟล์ ล้างรหัสออกจากหน่วยความจำหลังต่อติด) ไฟล์ใส่ <b>topic นำหน้า</b> เป็น <code>bento/&lt;ชื่อผู้ใช้&gt;/...</code> ให้เอง<br>4) reTerminal จริง (โค้ชสาธิต): แป้นพิมพ์ (runtime 2.3.5-1) พิมพ์ตัวเลขและแถวตัวอักษร q ถึง p กับ a ถึง l ไม่ได้ ให้ใส่ <code>CLASS_USER</code> กับ <code>CLASS_PASSWORD</code> ในไฟล์แทน โปรแกรมจะข้ามฟอร์ม <b>ห้าม commit ห้ามส่งหรือแชร์ไฟล์ที่ใส่รหัสแล้ว และลบรหัสออกเมื่อเลิกคลาส</b><br>5) ถ้าต่อไม่ติด บอร์ดลองแค่ครั้งเดียวต่อหนึ่งรหัสที่พิมพ์ แล้วขึ้น "รหัสผิดหรือไม่มีสิทธิ์ รันใหม่" ให้รันใหม่แล้วพิมพ์อีกครั้ง<br>6) ดูพอร์ตในไฟล์: Eva ใช้ <b>TLS พอร์ต <code>8886</code></b> (<code>mqtt.connect(broker=..., port=8886, username=..., password=..., tls=True)</code> ต้องเฟิร์มแวร์ Eva Kit 1.13.4 ขึ้นไป เก่ากว่านั้นใช้พอร์ต <code>1884</code> และลบ <code>tls=True</code>) reTerminal ใช้พอร์ต <code>1884</code> ไม่เข้ารหัส เพราะ reTerminal ไม่มี TLS (ส่งรหัสผ่านไม่เข้ารหัส ใช้เฉพาะรหัสห้องเรียน ห้ามใช้รหัสส่วนตัว อย่าต่อบน Wi-Fi สาธารณะที่ไม่ไว้ใจ)<br><b>ผ่านเมื่อ:</b> ชี้ได้ว่าไฟล์ Eva ต่อพอร์ตอะไรและเข้ารหัสหรือไม่ ไฟล์ reTerminal ต่อพอร์ตอะไรและทำไมต่างกัน และ topic ของเราต้องขึ้นต้นด้วยอะไร</div>

<div class="tip">ทางหลักคือ TLS พอร์ต <code>8886</code> สำหรับ Eva Kit (ใบรับรองสาธารณะ ไม่ต้องติดตั้งไฟล์) ต้องเฟิร์มแวร์ Eva Kit 1.13.4 ขึ้นไป เฉพาะ <code>broker.bentoedge.com</code> เก่ากว่านั้นใช้ทางสำรอง <code>1884</code> (ไม่เข้ารหัส) · reTerminal ใช้พอร์ต <code>1884</code> เพราะโมดูล MQTT ไม่มี TLS · บน reTerminal อย่าเชื่อค่าที่ <code>mqtt.subscribe</code> ส่งกลับ ให้ดูว่าข้อความแรกมาถึงจริงไหม · หน้าเว็บใช้ <code>wss</code> <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/CLASS_BROKER_th.md" target="_blank">ค่าที่ต้องใช้ topic และเมื่อต่อไม่ได้</a></div>

---

## สนามของฉัน: PLC ของหน้างานฉัน

<div class="cols"><div>

<div class="quest"><b class="lv">หน้างานของกลุ่ม</b> รู้ว่าหน้างานของกลุ่มควรให้ PLC คุมอะไร และบอร์ดถามรีจิสเตอร์ไหน<br><b>ทำ:</b> กลุ่ม A และ B หาจุดที่ตัวอย่างอ่าน PLC แล้วเทียบค่ากับแผงรีจิสเตอร์ PLC ของ Scene กลุ่มอื่นเขียนว่าหน้างานของกลุ่มควรมี PLC คุมอะไร ใช้รีจิสเตอร์ชนิดไหน<br><b>ผ่านเมื่อ:</b> ตาราง 2 แถว รีจิสเตอร์, ชนิด, ค่าดิบ และหน่วย ของหน้างานฉัน</div>

<div class="tip">สี่ขั้นทุกคาบ: ① ทายจากการ์ดภารกิจ ② คลิก <code>on_&lt;id&gt;()</code> ในแผง OUTLINE แล้วรันบน Emulator ที่ต่อ Scene ③ แก้ให้เป็นของฉัน ④ ให้ภารกิจตัดสิน ตารางกลุ่มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/MY_SCENE_th.md" target="_blank">สนามของฉัน</a></div>

</div><div class="c40">
<div class="shot"><img src="img/course/myscene-plc.webp" alt="แผงรีจิสเตอร์ PLC ของส่วนเครื่องจักรโรงงาน เลข 1 แท็บค่าวัด เลข 2 รีจิสเตอร์ที่อยู่ 0 ถึง 10" style="max-height:400px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 ① แท็บค่าวัด ② รีจิสเตอร์ที่บอร์ดอ่านได้อย่างเดียว ที่อยู่ ชื่อ และค่าดิบ</div>
</div></div>

---

<!-- clip:begin -->
## คลิปประจำสัปดาห์ที่ 7: คลิปความรู้

<div class="clip"><b>โค้ชสุ่มให้คุณ 1 หัวข้อจากการ์ดข้างล่าง</b> ทำคลิป ยาวไม่เกิน 2:00 นาที · แนะนำแนวตั้ง 9:16 (แนวนอนก็ได้) อธิบายให้เพื่อนเข้าใจ แล้วส่งที่ space.bentoedge.com ส่งก่อนคาบ 8 หัวข้อหนึ่งมีคนได้ 3–4 คนรวมคุณ จึงต้องยกตัวอย่างจากหน้างานของตัวเอง คลิปจะได้ไม่ซ้ำกัน</div>

<div class="cards clipcards anim-in">
<div class="card" style="background:#124e78"><b>a1 Modbus TCP: บอร์ดถาม PLC ตอบ ทีละคู่</b>ใครเป็น client ใครเป็น server ทำไม PLC ตัดสินใจเองได้แม้ไม่มีจอ และพอร์ต Modbus ที่แผงต่อบอร์ดของ Scene แสดงคืออะไร<span class="where">อ่านที่ สไลด์ "Modbus TCP: บอร์ดถาม PLC ตอบ ทีละคู่" และ <code>modbus-tank-pump</code></span></div>
<div class="card" style="background:#6a1b9a"><b>a2 รีจิสเตอร์สี่ชนิด</b>Coil, Discrete input, Input register และ Holding register ต่างกันอย่างไร ชนิดไหนอ่านอย่างเดียว ชนิดไหนเขียนได้ และใช้รหัสฟังก์ชันอะไร<span class="where">อ่านที่ สไลด์ "รีจิสเตอร์สี่ชนิดของ Modbus" และ <code>modbus-register-browser</code></span></div>
<div class="card" style="background:#00695c"><b>a3 ค่าดิบกับหน่วย</b>ทำไม PLC เก็บ 599 แทน 59.9 % แปลงกลับอย่างไร และทำไมที่อยู่ของรีจิสเตอร์เริ่มนับจาก 0<span class="where">อ่านที่ สไลด์ "ค่าดิบกับหน่วย และที่อยู่เริ่มจาก 0" และตาราง REGISTERS ใน <code>modbus-tank-pump</code></span></div>
<div class="card" style="background:#bf360c"><b>a4 ค่าไม่สด จอต้องบอก</b>จอรู้ได้อย่างไรว่า PLC หรือ Eva Kit เงียบไป ทำไมต้องขึ้นว่าข้อมูลขาดแทนการค้างเลขเดิม และคำรับทราบบอกอะไรกับคนภาคสนาม<span class="where">อ่านที่ สไลด์ "ค่าไม่สด จอต้องบอก" กับ "ทุกคำสั่งต้องมีคำยืนยัน" และกิจกรรม 4 ในใบงาน</span></div>
</div>

<div class="tip"><b>เล่า 3 เรื่อง</b> ① มันคืออะไร ② มีประโยชน์อย่างไร ③ เทคนิคง่าย ๆ ที่ช่วยให้เข้าใจ เช่น เปรียบเทียบกับของใกล้ตัว<br>ห้ามมีรหัส Wi-Fi รหัสผ่าน หรือข้อมูลส่วนตัวของคนอื่น <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/clips/README_th.md" target="_blank">อ่านกติกาเต็ม</a></div>

---

<!-- clip:end -->

## ติดขัด? 6 อาการที่เจอบ่อย

| อาการ | ลองทำ |
|---|---|
| จอ Modbus ขึ้น "PLC ไม่ตอบ: เปิด Modbus ใน Scene แล้วหรือยัง" | ทำขั้น 1–5 หน้า "PLC ใน BENTO Scene" (ช่อง ระบบ เป็นระบบที่อ่าน · สวิตช์ เปิดเซิร์ฟเวอร์ Modbus ของระบบนี้ · IP ของ reTerminal อยู่ใน เครื่องที่เชื่อมต่อได้) และตรวจ `PLC_PORT` ตรงกับช่อง Modbus TCP บนแผงต่อบอร์ด (ไม่ใช่ 502) (ไม่รู้ IP ดูหน้า "ไม่รู้ IP ของ reTerminal") |
| "PLC ตอบผิดพลาด code 2" | อ่านหรือเขียนช่องที่ PLC ไม่มี ตรวจ address ใน `REGISTERS` (นับจาก 0) |
| Eva ขึ้น "ยังไม่ต่อ Wi-Fi" | แตะการ์ด Wi-Fi Setting บนจอ Eva ไม่ต้องใส่ชื่อวงหรือรหัสในโค้ด |
| reTerminal LIVE แต่ตัวเลขไม่ขยับ | `DESK` สองไฟล์ไม่ตรงกัน หรือสองไฟล์ใช้คนละบัญชี (คนละพื้นที่ topic) |
| สองโปรแกรมผลัดกันหลุด | client id ซ้ำกันในบัญชีเดียว ตรวจ `DESK` (broker เติมชื่อผู้ใช้หน้า client id ให้ จึงไม่ชนกับเพื่อน) |
| อยากใช้ MQTTs กับ reTerminal | ตอนนี้ทำไม่ได้ โมดูล `mqtt` ไม่มี TLS ใช้พอร์ต `1884` (ใช้เฉพาะรหัสห้องเรียน) · Eva Kit ใช้ TLS พอร์ต `8886` ได้ |
| แป้นพิมพ์ reTerminal พิมพ์ชื่อผู้ใช้ไม่ได้ | พิมพ์ตัวเลขและแถว q-p, a-l ไม่ได้ ใส่ `CLASS_USER` กับ `CLASS_PASSWORD` ในไฟล์ (ห้าม commit ห้ามแชร์ ลบเมื่อเลิกคลาส) |
| Eva ขึ้น "รหัสผิดหรือไม่มีสิทธิ์ รันใหม่" | ตรวจชื่อผู้ใช้ (พิมพ์เล็ก) กับรหัสที่ /me แล้ว Program to Device ใหม่ อย่าลองรหัสวนซ้ำ ๆ |

<div class="no">ส่ง JSON แล้วจอไม่อ่าน: ข้อความเกิน 255 ไบต์ถูกตัด ใช้ชื่อคีย์สั้น ๆ · บอร์ดค้างตอนต่อ: ไฟล์ลองใหม่เองทุก 10 วินาที</div>

---

<!-- video:txi2p5_OjKU -->
## การบ้าน ดูวิดีโอ: What is Modbus and How does it Work?

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/txi2p5_OjKU" title="What is Modbus and How does it Work?" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>What is Modbus and How does it Work?</b><br>ช่อง RealPars · ราว 9 นาที<br><a href="https://www.youtube.com/watch?v=txi2p5_OjKU" target="_blank" rel="noopener">youtube.com/watch?v=txi2p5_OjKU</a></p>
<p><b>ดูอะไร:</b> ดูภาพผู้ถามกับผู้ตอบ ว่าฝั่งผู้ถามต้องขอทุกครั้ง ฝั่งผู้ตอบไม่ส่งมาเอง</p>
<p><b>ดูแล้วตอบ:</b> ใน Modbus TCP ของเรา reTerminal อยู่ฝั่งไหน และ PLC อยู่ฝั่งไหน</p>
</div>
</div>

---

<!-- /video:txi2p5_OjKU -->

<!-- video:8FYFai21JPA -->
## การบ้าน ดูวิดีโอ: Modbus Data structure

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/8FYFai21JPA" title="Modbus Data structure" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>Modbus Data structure</b><br>ช่อง RealTimeAutomation · ราว 10 นาที<br><a href="https://www.youtube.com/watch?v=8FYFai21JPA" target="_blank" rel="noopener">youtube.com/watch?v=8FYFai21JPA</a></p>
<p><b>ดูอะไร:</b> แยกให้ออกว่า coil, discrete input, input register และ holding register ต่างกันตรงไหน</p>
<p><b>ดูแล้วตอบ:</b> ถ้าจะอ่านระดับน้ำในถัง และสั่งเปิดปั๊ม เราใช้ตารางไหนสำหรับแต่ละงาน</p>
</div>
</div>

---

<!-- /video:8FYFai21JPA -->

<!-- video:kXxFv9N8ZB4 -->
## การบ้าน ดูวิดีโอ: สอน MODBUS แบบคลิปเดียวจบ | Understand MODBUS in one video

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/kXxFv9N8ZB4" title="สอน MODBUS แบบคลิปเดียวจบ | Understand MODBUS in one video" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>สอน MODBUS แบบคลิปเดียวจบ | Understand MODBUS in one video</b><br>ช่อง Factonation · ราว 11 นาที<br><a href="https://www.youtube.com/watch?v=kXxFv9N8ZB4" target="_blank" rel="noopener">youtube.com/watch?v=kXxFv9N8ZB4</a></p>
<p><b>ดูอะไร:</b> คลิปภาษาไทย ทบทวนภาพรวม Modbus ครบในคลิปเดียว</p>
<p><b>ดูแล้วตอบ:</b> เล่าให้เพื่อนฟังใน 3 ประโยคว่า Modbus ถามตอบกันอย่างไร โดยใช้ reTerminal กับ PLC ในหน้างานเราเป็นตัวอย่าง</p>
</div>
</div>

---

<!-- /video:kXxFv9N8ZB4 -->

## สรุปท้ายคาบ (5 นาที)

<div class="cols">
<div>

```
s07 | กิจกรรม _ | มั่นใจ _/5 | ติด: ___ | ต่อไป: ___
```

**กฎหนึ่งบรรทัดของวันนี้**

<ul class="anim-in">
<li><b>PLC ตัดสินใจ</b> บอร์ดตั้งค่าและเฝ้าดู</li>
<li>Modbus <b>ถาม 1 ตอบ 1</b> PLC ไม่พูดก่อน</li>
<li>สี่ตาราง <b>นับจาก 0</b> ทุกตาราง</li>
<li>ค่าดิบ <b>แปลงหน่วยที่บอร์ด</b></li>
<li>เงียบ <b>ไม่ใช่</b> สำเร็จ · ค่าไม่สด <b>จอต้องบอก</b></li>
</ul>

</div>
<div class="c40">

<div class="coach">

**โค้ชสุ่มถาม 1 ข้อ**
1. Coil 1 กับ Holding 1 ต่างกันอย่างไร
2. 599 ในตารางคือกี่ % ทำไม
3. client id ซ้ำแล้วเกิดอะไร

</div>

<div class="goal">

**ก่อนคาบ 8** ส่งคลิปที่ space.bentoedge.com · แผนที่ข้อมูลใน `dt-2-define_th.md` · เก็บคู่ไฟล์ที่แก้แล้ว + .zip จอคาบ 6

</div>

</div>
</div>

---

<!-- _class: sec -->

# เจอกันคาบ 8

<div class="lead">คาบหน้า: งานรวมกลางคอร์ส เอา Eva Kit + reTerminal + เครื่องสถานะ มาประกอบเป็น IoT App ตัวแรกของเรา</div>
