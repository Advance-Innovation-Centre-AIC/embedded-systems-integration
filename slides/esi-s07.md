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
/* ---- v3: หน้าขั้นตอน ด่าน ศัพท์ ---- */
.miss { background:#fff3e0; border-left:6px solid #ef6c00; border-radius:8px; padding:.2em .7em; margin:.3em 0; font-size:.74em; color:#5d4037; }
.vocab { display:grid; grid-template-columns:repeat(5,1fr); gap:10px; margin-top:.3em; }
.vocab div { background:#f6f8fa; border:1px solid #cfd8dc; border-radius:12px; padding:8px 10px; font-size:.66em; line-height:1.35; }
.vocab b { display:block; font-size:1.3em; color:#124e78; margin:.25em 0 .15em; }
.vocab img, .vocab svg { width:100%; height:150px; object-fit:contain; background:#0d1117; border-radius:8px; filter:none; }
.ticks { list-style:none; padding:0; margin:.3em 0; font-size:.86em; }
.ticks li { display:flex; gap:12px; align-items:flex-start; margin:.45em 0; }
.ticks li::before { content:""; flex:0 0 26px; height:26px; border:3px solid #124e78; border-radius:5px; background:#fff; margin-top:2px; }
.hw { display:grid; grid-template-columns:repeat(3,1fr); gap:14px; }
.hw > div { background:#f3f6fb; border:1px solid #d6deea; border-radius:10px; padding:8px; font-size:.6em; line-height:1.35; }
.hw iframe { width:100%; height:190px; border-radius:6px; }
.hw p { margin:.2em 0; }
</style>

<!-- _class: cover -->
<!-- _paginate: false -->

![bg right:44% vertical contain](img/ex/modbus-tank-pump.webp)
![bg contain](img/ex/modbus-motor-faceplate.webp)

# คาบ 07 สายสนาม

## Modbus TCP บน reTerminal + ค่าจาก Eva Kit ทาง MQTT บน broker.bentoedge.com

> **ค่าไม่สด จอต้องบอก** อย่าปล่อยให้จอโชว์ค่าเก่าเหมือนเป็นค่าปกติ

Embedded Systems Integration คาบ 7 / 15

---

## วันนี้ทำอะไร

<div class="think" style="margin-top:0"><b>ทำไม:</b> คนหน้างานกดเปิดปั๊มบนจอ ปั๊มเดินครู่หนึ่งแล้วหยุดเอง ทั้งที่จอยังบอกว่า "เปิด" จอไม่ได้พัง PLC ในตู้ควบคุมเป็นคนตัดสินใจ วันนี้เราทำจอที่อ่าน PLC ให้ถูก และบอกตรง ๆ เมื่อข้อมูลไม่สด</div>

<p>ทุกกิจกรรมลงบอร์ดด้วย <b>Program to Device</b> · บอร์ดมีปัญหา: <b>Run on Emulator</b></p>

<div class="credit">ทำบน Eva Kit และ reTerminal ของเรา Eva Kit ไม่มี Modbus จึงส่งค่าทาง MQTT ตัวอย่าง modbus-* เปิดอ่านและรันใน Emulator ได้ ไม่มีบน Eva Kit ภารกิจ Scene ที่เกี่ยวข้องกับกิจกรรม 4 คือ <code>plc_offline</code> (ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 โดยตัวอย่างคือ <code>hmi-farm-scene-mid</code> อ่านและรันใน Emulator เท่านั้น ไม่ใช่ไฟล์ reterminal_panel.py) ใบงาน sessions/s07-modbus-link/README.md</div>

<img src="img/steps/s07/s07-p02-pump.webp" alt="ถังน้ำ ท่อ และปั๊ม P-201 บนจอสถานีสูบน้ำ (modbus-tank-pump) ที่รันใน Emulator" style="height:260px;width:auto;border-radius:6px">

---

## วันนี้ทำอะไร (ต่อ)

<div class="tiles anim-in" style="grid-template-columns:repeat(3,1fr);gap:8px">
<div class="tile" style="display:flex;gap:8px"><img src="img/ex/modbus-tank-pump.webp" alt="จอสถานีสูบน้ำ T-201 ระดับน้ำ ระดับตั้ง ปุ่มปั๊มเปิดปิด" style="width:120px;height:auto;flex:none;object-fit:contain;background:#0d1117;align-self:flex-start"><div><b class="t">กิจกรรม 1 ดูปั๊มตัดสินใจเอง</b><code>modbus-tank-pump</code><br>ใช้จริง: ผู้คุมสถานีสูบน้ำรู้ว่าปั๊มหยุดเพราะ PLC สั่ง ไม่ใช่จอพัง</div></div>
<div class="tile" style="display:flex;gap:8px"><img src="img/course/s06-face-plain.webp" alt="จอมอเตอร์สายพาน M-101 ความเร็ว กระแส ป้าย SIM" style="width:120px;height:auto;flex:none;object-fit:contain;background:#0d1117;align-self:flex-start"><div><b class="t">กิจกรรม 2 อ่านตารางรีจิสเตอร์สี่ชนิด</b><code>modbus-tank-pump</code> และ <code>modbus-motor-faceplate</code><br>ใช้จริง: ช่างอ่านค่าดิบ 74 ของมอเตอร์ว่าคือ 7.4 A</div></div>
<div class="tile" style="display:flex;gap:8px"><img src="img/course/s06-eva-plain.webp" alt="จอ Eva Kit อุปกรณ์ภาคสนาม ป้าย LIVE" style="width:120px;height:auto;flex:none;object-fit:contain;background:#0d1117;align-self:flex-start"><div><b class="t">กิจกรรม 3 ส่งค่าจาก Eva Kit ไปจอ reTerminal</b><a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s07-modbus-link/examples/eva_field_node.py" target="_blank"><code>eva_field_node.py</code></a> (ต้นแบบ <code>aiot-s10-08-real-sensor-leaves-the-board</code>)<br>ใช้จริง: ตัวส่งหน้างานส่งระดับน้ำไปจอห้องควบคุม</div></div>
<div class="tile" style="display:flex;gap:8px"><img src="img/course/s06-ret-stale-plain.webp" alt="จอ reTerminal ป้ายขาด ข้อมูลขาด ไปดูที่หน้างาน" style="width:120px;height:auto;flex:none;object-fit:contain;background:#0d1117;align-self:flex-start"><div><b class="t">กิจกรรม 4 ทำให้จอบอกว่าข้อมูลขาด</b><a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s07-modbus-link/examples/reterminal_panel.py" target="_blank"><code>reterminal_panel.py</code></a><br>ใช้จริง: จอห้องควบคุมไม่โชว์ค่าเก่าเหมือนเป็นค่าปกติ</div></div>
<div class="tile" style="background:#fff8e1;border-color:#ffe082"><b class="t">งานรวม เพิ่มค่าใหม่ 1 ค่าแล้ววาดแผนที่ข้อมูล</b>คู่ไฟล์ Eva Kit กับ reTerminal ของกิจกรรม 3<br>ใช้จริง: จอสายงานของเราบอกที่มาของทุกตัวเลขได้</div>
<div class="tile" style="display:flex;gap:8px"><img src="img/ex/modbus-line-overview.webp" alt="จอภาพรวมสายการผลิต L-3 งานดี งานเสีย กำลังไฟ" style="width:120px;height:auto;flex:none;object-fit:contain;background:#0d1117;align-self:flex-start"><div><b class="t">เพิ่มเติม และตัวอย่างเปิดโลก</b><code>modbus-line-overview</code> (ไม่มีบน Eva Kit)<br>ทำถ้าเสร็จเร็ว</div></div>
</div>

---

## วันนี้ทำอะไร (ต่อ 2)

<div class="tip"><b>เริ่มตรงไหนก็ได้</b> ชอบลงมือ: เปิด <a href="https://ide.bentoedge.com/?example=modbus-tank-pump" target="_blank"><code>modbus-tank-pump</code></a> กด <b>Open in Python</b> แล้ว <b>Program to Device</b> ลง reTerminal ได้เลย (PLC จำลองอยู่ในไฟล์ ครั้งแรกที่เปิด IDE มีหน้า EULA ให้กดยอมรับ) บอร์ดมีปัญหา: <b>▶ Run on Emulator</b><br>ชอบอ่านหลัก: อ่านหน้า "ทวนจากคาบ 1: รีจิสเตอร์สี่ชนิดของ Modbus นึกถึงแผงหน้าตู้ควบคุม" ก่อน<br>ชอบดูตัวอย่าง: ดูภาพกิจกรรม 2 แล้วถามว่าจอมอเตอร์นี้ตอบคำถามอะไรให้คนหน้าเครื่อง</div>

<div class="timeline">
<div style="flex:10;background:#546e7a"><b>0:00</b>คลิปเพื่อน</div>
<div style="flex:20;background:#00897b"><b>0:10</b>ปูพื้น + ลองเล่น</div>
<div style="flex:50;background:#1e88e5"><b>0:30</b>กิจกรรม 1 → 2 Modbus</div>
<div style="flex:10;background:#ff9f1c"><b>1:20</b>พัก</div>
<div style="flex:45;background:#8e24aa"><b>1:30</b>กิจกรรม 3 → 4 Eva → reTerminal</div>
<div style="flex:30;background:#c62828"><b>2:15</b>งานรวม + ด่าน</div>
<div style="flex:15;background:#37474f"><b>2:45</b>สรุป</div>
</div>

<img src="img/steps/s07/s07-p04-motor.webp" alt="จอมอเตอร์สายพาน แสดงความเร็วรอบ กระแส และอุณหภูมิ พร้อมปุ่มลดเพิ่มค่าตั้ง" style="height:250px;width:auto;border-radius:6px">

---

## คำศัพท์ 5 คำ

<div class="vocab anim-in">
<div><img src="img/guide/ep_farm_plc_state.webp" alt="BENTO Scene ฟาร์มผัก แผงรีจิสเตอร์ PLC"><b>PLC</b>คอมพิวเตอร์ในตู้ควบคุมที่ตัดสินใจเองตามโปรแกรม บอร์ดของเราแค่ตั้งค่าและเฝ้าดู</div>
<div><img src="img/guide/fnd_modbus_th.svg" alt="บอร์ดส่งคำขอหนึ่งครั้ง PLC ตอบหนึ่งครั้ง" style="background:#fff"><b>Modbus TCP</b>บอร์ดถาม (client) PLC ตอบ (server) ถาม 1 ครั้ง ตอบ 1 ครั้ง PLC ไม่เคยส่งมาเอง</div>
<div><img src="img/guide/fnd_registers_th.svg" alt="รีจิสเตอร์สี่ตารางของ PLC ในฟาร์มผัก" style="background:#fff"><b>รีจิสเตอร์สี่ชนิด</b>Coil, Discrete input, Input register, Holding register แต่ละชนิดเป็นตารางแยก นับที่อยู่จาก 0</div>
<div><img src="img/course/s06-regbrowser-plain.webp" alt="ตาราง raw กับ value ของ PLC 8 แถว"><b>ค่าดิบกับ scale</b>รีจิสเตอร์เก็บแต่จำนวนเต็ม ค่าดิบ 599 คูณ scale 0.1 ได้ 59.9 % แปลงหน่วยที่บอร์ด</div>
<div><img src="img/course/s06-ret-stale-plain.webp" alt="จอ reTerminal ป้ายขาด ข้อมูลขาด"><b>ค่าไม่สด</b>ไม่มีค่าใหม่นานเกิน <code>STALE_MS</code> จอต้องขึ้นว่าข้อมูลขาด ไม่ค้างเลขเดิม</div>
</div>

<div class="credit">ภาพจาก BENTO Scene (ฟาร์มผัก) และ BENTO Emulator ภาพที่ 2 และ 3 เป็นแผนภาพจากคู่มือ BENTO Scene พื้นฐานที่ 4 และ 5</div>

---

## สายโซ่ของวันนี้: Eva Kit → broker → reTerminal และ PLC

<div class="fig">
<svg viewBox="0 0 1100 460" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:400px" role="img" aria-label="สายโซ่ของคอร์ส I/O ไป Eva Kit ไปจอ reTerminal แล้วไป BENTO Scene วันนี้ทำสามกล่องแรก Eva Kit ส่งค่าทาง MQTT ผ่าน broker.bentoedge.com ไป reTerminal reTerminal ส่งคำรับทราบกลับ และถาม PLC ด้วย Modbus TCP">
<rect x="10" y="2" width="790" height="56" rx="12" fill="#f4f8fc" stroke="#124e78" stroke-width="2" stroke-dasharray="6 5"/>
<g font-size="15" font-weight="700" text-anchor="middle">
<rect x="20" y="10" width="230" height="40" rx="8" fill="#fff3e0" stroke="#ef6c00" stroke-width="2.5"/><text x="135" y="36" fill="#e65100">I/O ลูกบิด แผ่นสัมผัส</text>
<rect x="290" y="10" width="230" height="40" rx="8" fill="#e3f2fd" stroke="#1e88e5" stroke-width="2.5"/><text x="405" y="36" fill="#1565c0">Eva Kit อุปกรณ์ IoT</text>
<rect x="560" y="10" width="230" height="40" rx="8" fill="#e0f2f1" stroke="#00897b" stroke-width="2.5"/><text x="675" y="36" fill="#00695c">จอ HMI บน reTerminal</text>
<rect x="840" y="10" width="240" height="40" rx="8" fill="#f5f5f5" stroke="#b0bec5" stroke-width="2" stroke-dasharray="5 4"/><text x="960" y="36" fill="#90a4ae">BENTO Scene (คาบ 9)</text>
</g>
<g stroke="#455a64" stroke-width="3"><path d="M252 30 H284"/><path d="M522 30 H554"/><path d="M792 30 H834" stroke="#b0bec5"/></g>
<text x="805" y="72" font-size="13" fill="#124e78" text-anchor="end">กรอบประ = ส่วนที่ทำวันนี้</text>
<g transform="translate(0 70)">
<g fill="none" stroke-width="4"><path d="M220 150 C 330 150 360 70 450 70" stroke="#ffb74d" stroke-dasharray="9 7"/><path d="M650 70 C 740 70 770 150 860 150" stroke="#ffb74d" stroke-dasharray="9 7"/><path d="M860 180 C 760 180 740 110 650 110" stroke="#ef6c00" stroke-width="2.5" stroke-dasharray="4 5"/><path d="M450 110 C 360 110 330 180 220 180" stroke="#ef6c00" stroke-width="2.5" stroke-dasharray="4 5"/><path d="M960 220 V286" stroke="#78909c"/></g>
<rect x="20" y="110" width="200" height="110" rx="16" fill="#e3f2fd" stroke="#1e88e5" stroke-width="4"/>
<text x="120" y="152" font-size="22" font-weight="700" fill="#1565c0" text-anchor="middle">Eva Kit</text>
<text x="120" y="178" font-size="14" fill="#37474f" text-anchor="middle">ลูกบิด + แผ่นสัมผัส</text>
<text x="120" y="204" font-size="13" font-family="monospace" fill="#37474f" text-anchor="middle">TLS 8886 บัญชีของเรา</text>
<rect x="450" y="30" width="200" height="110" rx="16" fill="#ede7f6" stroke="#5e35b1" stroke-width="4"/>
<text x="550" y="74" font-size="17" font-weight="700" fill="#4527a0" text-anchor="middle">broker.bentoedge.com</text>
<text x="550" y="100" font-size="15" fill="#37474f" text-anchor="middle">ต้องมีบัญชี พื้นที่ของเรา</text>
<rect x="860" y="110" width="210" height="110" rx="16" fill="#e0f2f1" stroke="#00897b" stroke-width="4"/>
<text x="965" y="152" font-size="22" font-weight="700" fill="#00695c" text-anchor="middle">reTerminal</text>
<text x="965" y="178" font-size="14" fill="#37474f" text-anchor="middle">จอหน้างาน client</text>
<text x="965" y="204" font-size="13" font-family="monospace" fill="#37474f" text-anchor="middle">1884 บัญชีของเรา</text>
<rect x="860" y="288" width="210" height="90" rx="14" fill="#eceff1" stroke="#455a64" stroke-width="4"/>
<text x="965" y="326" font-size="21" font-weight="700" fill="#37474f" text-anchor="middle">PLC server</text>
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
<text x="20" y="290" font-size="17" fill="#37474f">MQTT: ส่งเข้า topic ของเรา (bento/&lt;ชื่อผู้ใช้&gt;/...) broker ถ่ายสำเนาให้ผู้ฟัง</text>
<text x="20" y="320" font-size="17" fill="#37474f">Modbus: ถาม 1 ตอบ 1 PLC ไม่เคยพูดก่อน</text>
<text x="20" y="350" font-size="16" fill="#124e78">โหมดของวันนี้: broker ห้องเรียนอยู่นอกห้อง ทำหน้าที่แบบการ์ด "ห้องร่วม" ของ Scene (คาบ 9)</text>
</g>
</svg>
</div>

<div class="credit">Eva Kit ใช้ TLS พอร์ต 8886 reTerminal ไม่มี TLS จึงใช้พอร์ต 1884 (ไม่เข้ารหัส ใช้เฉพาะรหัสห้องเรียน) client id ต้องไม่ซ้ำกันในบัญชีเดียว ซ้ำเมื่อไร broker เตะตัวเก่าออก รายละเอียดโบรกเกอร์ห้องเรียนอยู่ในคาบ 5 และ <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/CLASS_BROKER_th.md" target="_blank">ค่าที่ต้องใช้ topic และเมื่อต่อไม่ได้</a></div>

<img src="img/steps/s07/s07-p06-chain.webp" alt="ซ้าย: จอ Eva Kit ส่งค่า ขวา: จอ reTerminal รับค่ามาแสดงและมีปุ่มรับทราบ" style="height:190px;width:auto;border-radius:6px">

---

<!-- _class: sec -->
<!-- dense-ok: ตารางเตรียมตัว 3 ภาพ ตารางเดียวแยกไม่ได้ -->

<div class="when">0:10 – 0:30 โค้ชสาธิตและลองเล่น</div>

# ปูพื้นก่อนลงมือ: สามภาพที่ต้องมีในหัว

<div class="anim-in">
<table class="prep" style="width:100%;table-layout:fixed;border-collapse:collapse;font-size:.6em;line-height:1.3;color:#fff">
<thead><tr><th style="width:17%">ภาพ</th><th style="width:27%">โค้ชทำ (1 นาที)</th><th style="width:29%">ผู้เรียนลอง (3 นาที)</th><th style="width:27%">ได้อะไร</th></tr></thead>
<tbody>
<tr><td><img src="img/guide/fnd_registers_th.svg" alt="รีจิสเตอร์สี่ตาราง" style="height:100px;background:#fff;filter:none;border-radius:4px"><br><b>1 รีจิสเตอร์สี่ชนิด</b></td><td>ทวนว่าคาบ 1 ปั๊ม P-2 หยุดเองที่ 60 % ทั้งที่ Coil 1 ยังเป็น 1 แล้วถามห้องว่า "ชนิดไหนอ่านได้อย่างเดียว"</td><td>เปิด BENTO Scene ฟาร์มผักที่เปิดเซิร์ฟเวอร์ Modbus ไว้ตั้งแต่คาบ 1 ที่แท็บ ค่าตั้ง ดับเบิลคลิก Level sp พิมพ์ 950 กด Enter แล้วลองคลิกแก้แถว ถังสูง</td><td>รู้ว่าแถวไหนเขียนได้ แถวไหนอ่านได้อย่างเดียว</td></tr>
<tr><td><img src="img/course/s06-regbrowser-plain.webp" alt="ตาราง raw กับ value" style="height:100px;filter:none;border-radius:4px"><br><b>2 ค่าดิบกับหน่วย</b></td><td>ชี้สมการ 599 ÷ 10 = 59.9 % ถามห้องว่า "ถ้าลืมหาร จอจะเขียนว่าอะไร"</td><td>เปิด <code>modbus-register-browser</code> รันใน Emulator เทียบคอลัมน์ raw กับ value ทีละแถว</td><td>เห็นเลขที่เป็นไปไม่ได้ (น้ำ 599 %) แล้วรู้ทันทีว่าลืมแปลงหน่วย</td></tr>
<tr><td><img src="img/course/s06-tank-plain.webp" alt="จอสถานีสูบน้ำ" style="height:100px;filter:none;border-radius:4px"><br><b>3 อ่านกลับยืนยัน</b></td><td>ถามห้องว่า "แตะ + แล้วเลขบนจอเปลี่ยน เพราะปุ่มหรือเพราะ PLC"</td><td>เปิด <code>modbus-tank-pump</code> รัน แตะ + สองครั้ง แล้วหาบรรทัดที่อ่าน <code>level_sp</code> กลับมาทุกรอบ</td><td>ไม่เชื่อว่าสั่งแล้วสำเร็จ ต้องอ่านกลับมายืนยัน</td></tr>
</tbody></table>
<p style="font-size:.8em;margin-top:.5em">แถว 1 อยู่หน้าถัดไป แถว 2 คือลองเล่น (1/2) และ (2/2) แถว 3 คือลองเล่น "ตัวเลขบนจอมาจาก PLC" วิดีโอ Modbus 3 คลิปอยู่ในหน้า การบ้าน</p>
</div>

---

## ทวนจากคาบ 1: รีจิสเตอร์สี่ชนิดของ Modbus นึกถึงแผงหน้าตู้ควบคุม

<p style="font-size:.85em;margin:.2em 0 .1em">คาบ 1 เรากด ถังน้ำต่ำ แล้วปั๊ม P-2 หยุดเองที่ 60 % ทั้งที่ Coil 1 ยังเป็น 1 เพราะ PLC ตัดสินเอง Modbus TCP ถามหนึ่งครั้ง ตอบหนึ่งครั้ง ฝ่ายถามคือ reTerminal</p>

<div class="cards anim-in" style="gap:14px;margin-top:.5em">
<div class="card" style="background:#fff;color:#263238;border:3px solid #ef6c00;font-size:.98em"><svg viewBox="0 0 120 90" style="height:90px;width:auto;display:block;margin:0 auto"><rect x="30" y="10" width="60" height="70" rx="10" fill="#eceff1" stroke="#455a64" stroke-width="3"/><g><animateTransform attributeName="transform" type="rotate" values="-20 60 60;20 60 60;20 60 60;-20 60 60;-20 60 60" keyTimes="0;0.1;0.5;0.6;1" dur="4s" repeatCount="indefinite"/><rect x="54" y="18" width="12" height="44" rx="6" fill="#ef6c00"/></g></svg><b style="color:#e65100">Coil</b>สวิตช์ที่โยกได้<br>1 บิต อ่าน <b style="display:inline;font-size:1em">FC1</b> เขียน <b style="display:inline;font-size:1em">FC5</b><br><code>1 pump_run</code></div>
<div class="card" style="background:#fff;color:#263238;border:3px solid #2e7d32;font-size:.98em"><svg viewBox="0 0 120 90" style="height:90px;width:auto;display:block;margin:0 auto"><circle cx="60" cy="45" r="30" fill="#c8e6c9" stroke="#455a64" stroke-width="3"/><g><animate attributeName="opacity" values="1;.2;1" dur="1.6s" repeatCount="indefinite"/><circle cx="60" cy="45" r="20" fill="#2e7d32"/></g></svg><b style="color:#2e7d32">Discrete input</b>ไฟแสดง ดูได้อย่างเดียว<br>1 บิต อ่าน <b style="display:inline;font-size:1em">FC2</b> เขียนไม่ได้<br><code>2 tank_high</code></div>
<div class="card" style="background:#fff;color:#263238;border:3px solid #1565c0;font-size:.98em"><svg viewBox="0 0 120 90" style="height:90px;width:auto;display:block;margin:0 auto"><path d="M20 72 A40 40 0 0 1 100 72" fill="none" stroke="#455a64" stroke-width="5"/><g><animateTransform attributeName="transform" type="rotate" values="-60 60 72;40 60 72;-60 60 72" dur="4s" repeatCount="indefinite"/><path d="M60 72 V38" stroke="#1565c0" stroke-width="5"/></g><circle cx="60" cy="72" r="6" fill="#1565c0"/></svg><b style="color:#1565c0">Input register</b>หน้าปัด อ่านได้อย่างเดียว<br>16 บิต อ่าน <b style="display:inline;font-size:1em">FC4</b> เขียนไม่ได้<br><code>3 tank_level</code></div>
<div class="card" style="background:#fff;color:#263238;border:3px solid #6a1b9a;font-size:.98em"><svg viewBox="0 0 120 90" style="height:90px;width:auto;display:block;margin:0 auto"><circle cx="60" cy="45" r="32" fill="#ede7f6" stroke="#455a64" stroke-width="3"/><g><animateTransform attributeName="transform" type="rotate" values="0 60 45;90 60 45;90 60 45;0 60 45" keyTimes="0;0.3;0.7;1" dur="4s" repeatCount="indefinite"/><path d="M60 45 V18" stroke="#6a1b9a" stroke-width="6" stroke-linecap="round"/></g></svg><b style="color:#6a1b9a">Holding register</b>ปุ่มหมุนตั้งค่า อ่านและหมุนได้<br>16 บิต อ่าน <b style="display:inline;font-size:1em">FC3</b> เขียน <b style="display:inline;font-size:1em">FC6 / FC16</b><br><code>1 level_sp</code></div>
</div>

<div class="tip">ต่างจากแผงจริงตรงที่ แต่ละชนิดเป็น <b>ตารางแยกกัน</b> และนับที่อยู่จาก 0 ใหม่ทุกตาราง Coil 1 กับ Holding 1 จึงเป็นคนละช่อง ลองซ้ำใน Scene ฟาร์มผัก: ค่าตั้ง Level sp เป็น 950 แล้วดูไฟ ถังสูง จบแล้วคืน Level sp เป็น 600 และสวิตช์ ทำงานปั๊ม เป็น 0 (ถ้าแผงรีจิสเตอร์ว่าง เปิดเซิร์ฟเวอร์ Modbus ตามคาบ 1 กิจกรรม 4)</div>

<div class="credit">คู่มือ BENTO Scene พื้นฐานที่ 5 ตัวอย่างช่องจากฟาร์มผัก</div>

<img src="img/steps/s07/s07-p08-regnames.webp" alt="ตารางจากตัวอย่าง modbus-register-browser คอลัมน์ ชื่อ ชนิดตาราง และที่อยู่ เช่น coil 0 disc 1 hold 0 in 0" style="height:120px;width:auto;border-radius:6px">

---

## ลองเล่น: ดูค่าดิบเทียบค่าที่แปลงแล้ว (1/2) เปิดและรัน

<!-- emu-ok: a ตัวอย่างนี้อ่าน PLC จำลองของ Emulator (SCENE_IP 127.0.0.1) ไม่มีบนบอร์ด -->

<div class="play">
<div>
<div class="shot"><img src="img/steps/s07/s07-p9-gap.webp" alt="BENTO IDE เปิด modbus-register-browser บอร์ด BENTO RPi reTerminal บรรทัด 1 SCENE_IP 127.0.0.1 ปุ่ม Run on Emulator และหัวจอ PLC 127.0.0.1 ตอบ" style="max-height:330px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทาย:</b> PLC เก็บระดับน้ำ 59.9 % เป็นเลขอะไรในรีจิสเตอร์</div>
<ol class="steps">
<li><span><b>เลือกบอร์ดในหน้า Welcome ก่อน</b> แล้วเปิด <a href="https://ide.bentoedge.com/?example=modbus-register-browser" target="_blank"><code>modbus-register-browser</code></a> กด <b>Open in Python</b> (รอ 2-7 วินาทีให้ตัวอย่างโหลด)</span></li>
<li><span>ถ้า IDE ให้เลือกบอร์ด พิมพ์ reTerminal ในช่อง <b>Search boards...</b> คลิก <b>BENTO RPi (reTerminal)</b></span></li>
<li><span>บรรทัด 1 แก้เป็น <code>SCENE_IP = "127.0.0.1"</code></span></li>
<li><span>กด <b>▶ Run on Emulator</b></span></li>
<li><span>ควรเห็นหัวจอขึ้น "PLC 127.0.0.1 ตอบ แต่ค่าไม่ตรงชุด industry"</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> หัวจอ Emulator ขึ้น "PLC 127.0.0.1 ตอบ แต่ค่าไม่ตรงชุด industry" และตารางมี 8 แถว</div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> จอขึ้น "ต่อ PLC ไม่ได้" ทุกแถวเป็น - แปลว่า <code>SCENE_IP</code> ยังว่าง ใส่ "127.0.0.1" แล้วรันใหม่ (Emulator ใช้ PLC จำลองของตัวเอง TERMINAL ขึ้น <code>modbus: simulated PLC, HOST not used</code>) ถ้าขึ้น "No examples match" ให้รอแล้วดูอีกครั้ง</div>
</div>
</div>

---

## ลองเล่น: ดูค่าดิบเทียบค่าที่แปลงแล้ว (2/2) ค่าดิบกับหน่วย และที่อยู่เริ่มจาก 0

<!-- emu-ok: a ภาพนี้มาจาก PLC จำลองของ Emulator เท่านั้น -->

<div class="play">
<div>
<div class="shot"><img src="img/course/s06-regbrowser-emu.webp" alt="จอดูทุก register ของ PLC ใน BENTO Emulator หัวจอ PLC 127.0.0.1 ตอบ แต่ค่าไม่ตรงชุด industry ตาราง raw และ value 8 แถว และบรรทัดอ่านสำเร็จ"></div>
<div class="credit">ภาพจาก BENTO Emulator <a href="https://ide.bentoedge.com/?example=modbus-register-browser" target="_blank">modbus-register-browser</a> คุยกับ PLC จำลองของ Emulator เลขในภาพตรงกับขั้นทางขวา</div>

</div>
<div>
<ol class="steps" style="counter-reset:st 1">
<li><span>อ่านคอลัมน์ <b>raw</b> กับ <b>value</b> ทีละแถว หาแถวที่ค่าดิบถูกคูณก่อนแสดง</span></li>
<li><span>ดูแถว <code>power_kw</code> ใช้สองช่องติดกัน: <code>in 8</code> กับ <code>in 9</code></span></li>
<li><span>ดูบรรทัดล่าง: อ่านสำเร็จ ผิดพลาด และรอบละกี่ ms</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> <code>batch_target</code> ค่าดิบ 500 × 100 = 50000 btl ส่วน <code>power_kw</code> สองช่อง 16461 37224 รวมเป็น 3.212 kW ป้ายเหลืองเพราะ PLC จำลองของ Emulator คนละโรงงานกับ Scene</div>

<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> ป้ายเหลืองไม่ใช่ข้อผิดพลาด ถ้าบรรทัดล่าง "ผิดพลาด" เดินขึ้น กด <b>Stop</b> แล้ว <b>▶ Run on Emulator</b> ใหม่ reTerminal จริงต้องต่อ Scene ตามหน้า "เพิ่มเติม A: ต่อ Scene เปิด Modbus ให้ reTerminal"</div>
</div>
</div>

---

## ลองเล่น: ดูค่าดิบเทียบค่าที่แปลงแล้ว (2/2) ค่าดิบกับหน่วย และที่อยู่เริ่มจาก 0 (ต่อ)

<div class="quest"><b>ไม่มีทศนิยมในรีจิสเตอร์</b> 16 บิตเก็บได้แค่จำนวนเต็ม 0 ถึง 65535 <code>tank_level</code> <b>599</b> ÷ 10 = <b>59.9 %</b> ลืมหาร จอจะเขียนว่าน้ำ 599 % เลขที่เป็นไปไม่ได้คือสัญญาณให้ย้อนดู</div>

<div class="tip"><b>นับจาก 0 หรือ 1?</b> Scene และโมดูล <code>modbus</code> นับจาก 0 เอกสาร PLC หลายยี่ห้อนับจาก 1 เช่น <code>40002</code> = Holding 1</div>

<img src="img/steps/s07/s07-p11-regscaled.webp" alt="แถวล่างของตาราง raw กับ value ในตัวอย่างเดียวกัน ค่าดิบ 16461 37224 แปลงเป็น 3.212 kW" style="height:170px;width:auto;border-radius:6px">

---

## ลองเล่น: ตัวเลขบนจอมาจาก PLC ไม่ใช่จากปุ่ม

<div class="play">
<div>
<div class="shot"><img src="img/course/s06-tank-plain.webp" alt="จอสถานีสูบน้ำ T-201 ป้าย SIM ระดับที่ตั้ง 60 เปอร์เซ็นต์ ปุ่มลบและบวก ปุ่มปั๊มเปิดปิด"></div>
<div class="credit">ภาพจาก BENTO Emulator <a href="https://ide.bentoedge.com/?example=modbus-tank-pump" target="_blank">modbus-tank-pump</a> ในโหมด SIM</div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทาย:</b> แตะ + แล้วเลข "ระดับที่ตั้ง" เปลี่ยน เพราะปุ่ม หรือเพราะ PLC</div>
<ol class="steps">
<li><span>1.1 เปิด <a href="https://ide.bentoedge.com/?example=modbus-tank-pump" target="_blank"><code>modbus-tank-pump</code></a> กด <b>Open in Python</b><br>1.2 ถ้า IDE ให้เลือกบอร์ด พิมพ์ reTerminal ในช่อง <b>Search boards...</b> แล้วคลิก <b>BENTO RPi (reTerminal)</b><br>1.3 กด <b>Program to Device</b> ลง reTerminal (ต่อ IDE ด้วย PIN แล้วเหมือนคาบ 6) · บอร์ดมีปัญหา: <b>▶ Run on Emulator</b></span></li>
<li><span>แตะ <b>+</b> สองครั้ง ดู "ระดับที่ตั้ง" ขยับทีละ 5 %</span></li>
<li><span>ในตัวแก้โค้ด กด Ctrl+F (Mac: ⌘F) หาบรรทัด <code>sp = min(100, max(0, read("level_sp") + step))</code></span></li>
<li><span>ใน <code>refresh()</code> หาบรรทัดที่อ่าน <code>level_sp</code> กลับมาทุกรอบ</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ปุ่มแค่ขอเขียน ตัวเลขบนจอมาจากการ <b>อ่านกลับ</b> จาก PLC ทุกรอบ ถ้า PLC ไม่รับ จอก็ไม่เปลี่ยน เงียบจึงไม่ใช่สำเร็จ</div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> แตะ + แล้วเลขไม่ขยับ โปรแกรมอาจหยุดไปแล้ว กด <b>Program to Device</b> อีกครั้ง (บอร์ดมีปัญหา: <b>▶ Run on Emulator</b>) หาบรรทัดไม่เจอ กด Ctrl+F (Mac: ⌘F) พิมพ์ <code>level_sp</code></div>
</div>
</div>

---

<!-- _class: sec -->

<div class="when">0:30 – 1:20 ลงมือ กิจกรรม 1 → 2 (Modbus)</div>

# กิจกรรมของวันนี้

<div class="lead">ทำคนเดียวใน BENTO Emulator ได้ทุกกิจกรรม ทุกกิจกรรมเริ่มด้วย ทาย 1 ประโยค แล้วรัน อ่าน แก้ 1 จุด และทำเอง กิจกรรม 1 บอกทุกขั้น แล้วค่อย ๆ เหลือแค่คำใบ้จนถึงกิจกรรม 4</div>

<div class="flow"><b>กิจกรรม 1<br>PLC ตัดสินใจเอง</b><i>→</i><b>กิจกรรม 2<br>อ่านตาราง REGISTERS</b><i>→</i><b>กิจกรรม 3<br>Eva → reTerminal</b><i>→</i><b>กิจกรรม 4<br>ข้อมูลขาด + รับทราบ</b><i>→</i><b>งานรวม<br>สายสนามของฉัน</b></div>

<div class="budget"><span>PLC <b>จำลองในไฟล์</b> (<code>SCENE_IP = ""</code>)</span><span>broker <b>broker.bentoedge.com</b> : <b>8886</b> (Eva) และ <b>1884</b> (reTerminal)</span><span><b>DESK</b> = เลขโต๊ะ 2 หลัก</span><span>ผู้อ่าน PLC คือ <b>reTerminal</b> (โค้ชสาธิต เราลองใน Emulator)</span></div>

<div class="chal"><b>ท้าทาย:</b> ใครอธิบายได้ในประโยคเดียวว่าทำไมปั๊มหยุด ทั้งที่แถวคำสั่งปั๊มยังขึ้น "เปิด"? ติดเกิน 5 นาที ใช้คำใบ้ทีละขั้นก่อน แล้วค่อยเรียกโค้ช</div>

<!-- nopic-ok: section divider (activity overview); every activity page after it carries its own picture -->

---

## กิจกรรม 1 (1/2) เปิดไฟล์และรัน

<div class="play">
<div>
<div class="shot"><img src="img/steps/s07/s07-p15-gap.webp" alt="BENTO IDE เปิด modbus-tank-pump บอร์ด BENTO RPi reTerminal บรรทัด 1 SCENE_IP ว่าง ปุ่ม Run on Emulator และป้าย SIM PLC จำลองในไฟล์" style="max-height:480px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทาย:</b> ถ้าปล่อยคำสั่งปั๊ม "เปิด" ไว้ ปั๊มจะเดินตลอดไหม</div>
<ol class="steps">
<li><span>1.1 เปิด <a href="https://ide.bentoedge.com/?example=modbus-tank-pump" target="_blank"><code>modbus-tank-pump</code></a> กด <b>Open in Python</b><br>1.2 ถ้า IDE ให้เลือกบอร์ด พิมพ์ reTerminal ในช่อง <b>Search boards...</b> แล้วคลิก <b>BENTO RPi (reTerminal)</b> (แถบล่างสุดของ IDE ต้องขึ้นชื่อนี้)<br>1.3 บรรทัด 1 <code>SCENE_IP = ""</code> ปล่อยว่างไว้ ไม่ต้องแก้<br>1.4 เปิดแท็บ <b>Python</b> (ถ้าอยู่แท็บ Blocks จะขึ้น No code to program) แล้วกด <b>Program to Device</b> ลง reTerminal ที่ต่อ IDE ด้วย PIN เหมือนคาบ 6 ถ้าถาม Replace อ่านชื่อโปรเจกต์ก่อนกด เพราะไฟล์ของโปรเจกต์เดิมจะถูกลบ<br>1.5 ดูป้ายขวาบนของจอ</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ป้ายขวาบนของจอขึ้น "SIM PLC จำลองในไฟล์" แล้วทำต่อหน้าถัดไป</div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> แถบล่างสุดของ IDE ไม่ขึ้น BENTO RPi (reTerminal) กด <b>Welcome</b> เลือกการ์ดนี้ กด ✕ แล้วเปิดลิงก์ตัวอย่างอีกครั้ง · บอร์ดมีปัญหา: <b>▶ Run on Emulator</b></div>
</div>
</div>

---

## กิจกรรม 1 (2/2) ดูปั๊มตัดสินใจเอง

<div class="play">
<div>
<div class="shot"><img src="img/course/s06-tank-sim.webp" alt="จอ modbus-tank-pump ในโหมด SIM: ป้าย SIM PLC จำลองในไฟล์ แถวคำสั่งปั๊มเปิด ปุ่มลบและบวก แถวอัตราไหล 0.0 L/min"></div>
<div class="credit">ภาพจาก BENTO Emulator <a href="https://ide.bentoedge.com/?example=modbus-tank-pump" target="_blank">modbus-tank-pump</a> ในโหมด SIM ขณะน้ำ 60.7 % ปั๊มหยุด ทั้งที่คำสั่งปั๊มยังเปิด เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 1">
<li><span>แถว <b>คำสั่งปั๊ม</b> ต้องขึ้น <b>เปิด</b> (ค่าเริ่มต้น) ถ้าขึ้น ปิด แตะปุ่ม <b>ปั๊ม เปิด / ปิด</b> หนึ่งครั้ง</span></li>
<li><span>3.1 แตะ <b>-</b> จนระดับที่ตั้งต่ำกว่าระดับน้ำ ดูปั๊มหยุด<br>3.2 แตะ <b>+</b> จนระดับที่ตั้งสูงกว่าระดับน้ำ 5 % ขึ้นไป แล้วรอ</span></li>
<li><span>ดูแถว <b>อัตราไหล</b> (40.0 L/min = เดิน, 0.0 = หยุด) จดว่าปั๊มเดินและหยุดเมื่อไร ทั้งที่คำสั่งปั๊มยังเปิด</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> แถวอัตราไหลเปลี่ยนเป็น 0.0 ขณะแถวคำสั่งปั๊มยังขึ้น เปิด <b>ผ่านเมื่อ</b> อธิบายได้ว่า "Coil 1 คือการอนุญาตให้ปั๊มเดิน ไม่ใช่คำสั่งให้เดินตลอด"</div>
<div class="tip"><b>อ่าน:</b> <code>sim_step()</code> บรรทัด <code>if not c[1] or level &gt;= sp:</code> <b>แก้ 1 จุด:</b> ปั๊มเดินใหม่เมื่อน้ำต่ำกว่า <code>sp - 2</code> ลองเดาก่อนว่าถ้าเปลี่ยนเป็น <code>sp - 10</code> ปั๊มจะเดินถี่ขึ้นหรือห่างขึ้น</div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> แตะ + แล้วปั๊มยังไม่เดิน แตะต่อจนระดับที่ตั้งสูงกว่าระดับน้ำ 5 % ขึ้นไป แล้วรอ</div>
</div>
</div>

---

## กิจกรรม 2 อ่านตารางรีจิสเตอร์สี่ชนิดให้ออก (10 นาที)

<div class="think" style="margin-top:0"><b>ทาย:</b> ระดับตั้ง 75 % ส่งไป PLC เป็นค่าดิบเท่าไร</div>

<ol class="steps">
<li><span>กรอกตารางในใบงานจาก <code>REGISTERS</code> ของ <code>modbus-tank-pump</code>: ชนิด, address, FC ที่อ่าน/เขียน และ scale</span></li>
<li><span>ตรวจคำทายใน <code>write()</code> บรรทัด <code>value = int(round(value / scale))</code></span></li>
</ol>

<div class="tip"><b>อ่าน:</b> แต่ละแถวของ <code>REGISTERS</code> คือ (ตาราง, address, จำนวน, scale, หน่วย) <code>"pump"</code> คือ Coil 1 ส่วน <code>"level_sp"</code> คือ Holding 1 คนละช่องเพราะคนละตาราง แปลงหน่วยที่บอร์ด เพราะ PLC เก็บแต่จำนวนเต็ม</div>

<img src="img/steps/s07/s07-p16-panel.webp" alt="ด้านขวาของจอสถานีสูบน้ำ ระดับน้ำ ระดับที่ตั้ง อัตราไหล คำสั่งปั๊ม และปุ่มเปิดปิด" style="height:250px;width:auto;border-radius:6px">

---

## กิจกรรม 2 อ่านตารางรีจิสเตอร์สี่ชนิดให้ออก (10 นาที) (ต่อ)

<div class="play">
<div>
<div class="shot"><img src="img/course/s06-act2-tank.webp" alt="จอสถานีสูบน้ำ ปุ่มลบและบวกของระดับที่ตั้ง" style="max-height:200px"></div>
<div class="shot"><img src="img/course/s06-act2-face.webp" alt="จอมอเตอร์สายพาน M-101 ป้าย SIM ช่องกระแส A" style="max-height:200px"></div>
<div class="credit">ภาพจาก BENTO Emulator <a href="https://ide.bentoedge.com/?example=modbus-tank-pump" target="_blank">modbus-tank-pump</a> (บน ขั้น 3) และ <a href="https://ide.bentoedge.com/?example=modbus-motor-faceplate" target="_blank">modbus-motor-faceplate</a> (ล่าง ขั้น 4)</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 2">
<li><span>บรรทัด 69 <code>LEVEL_STEP = 5</code> แก้เป็น <code>10</code> แล้วกด <b>Program to Device</b> ใหม่ แตะ + และ - ดูว่าขยับทีละเท่าไร</span></li>
<li><span><b>เลือกบอร์ดในหน้า Welcome ก่อน</b> แล้วเปิด <a href="https://ide.bentoedge.com/?example=modbus-motor-faceplate" target="_blank"><code>modbus-motor-faceplate</code></a> กด <b>Program to Device</b> หาว่า <code>current</code> อยู่ตารางไหน ค่าดิบ 74 คือกี่แอมแปร์</span></li>
</ol>
<div class="see"><b>ผ่านเมื่อ</b> ตารางถูก (โค้ชสุ่มตรวจ 3 แถว) และตอบได้ว่า 74 คือ 7.4 A เพราะเก็บเป็นสิบเท่า</div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> แตะ + - แล้วไม่ขยับทีละ 10 ยังไม่ได้กด Program to Device ใหม่หลังแก้บรรทัด 69 · บอร์ดมีปัญหา: Run on Emulator</div>
</div>
</div>

---

## กรอบ Modbus TCP 12 ไบต์: "ตั้งระดับ 75 %" หน้าตาแบบนี้

<div class="fig">
<svg viewBox="0 0 1100 360" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:360px" role="img" aria-label="คำขอเขียน Holding 1 เป็น 750 สิบสองไบต์ MBAP เจ็ดไบต์ PDU ห้าไบต์ PLC ทวนกลับครบ หรือตอบ 86 ตามด้วยรหัสข้อยกเว้น">
<rect x="20" y="24" width="606" height="34" rx="8" fill="#ede7f6"/><text x="323" y="47" font-size="17" font-weight="700" fill="#4527a0" text-anchor="middle">MBAP header 7 ไบต์ (หัวของ TCP)</text>
<rect x="634" y="24" width="446" height="34" rx="8" fill="#fff3e0"/><text x="857" y="47" font-size="17" font-weight="700" fill="#e65100" text-anchor="middle">PDU 5 ไบต์ (ตัวคำสั่ง)</text>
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
<text x="1060" y="318" font-size="17" fill="#c62828" text-anchor="end">06 ติดบิตสูง = 86 รหัส 02 = ไม่มีช่องนี้</text>
</g>
</svg>
</div>

คำตอบของคำทายในกิจกรรม 2 อยู่ในกรอบนี้: 75 % ส่งเป็น 750 (0x02EE) ช่อง 2 ไบต์เรียงไบต์สูงก่อน (big-endian)

<img src="img/steps/s07/s07-p18a-scene-regs.webp" alt="ภาพประกอบแทน: ภาพจริงจาก BENTO Scene ฟาร์มผัก ตารางรีจิสเตอร์ของ PLC ที่เป็นที่มาของช่องและค่าในกรอบนี้" style="height:190px;width:auto;border-radius:6px">


<div class="credit">ช่องและค่าจากฟาร์มผักของ BENTO Scene</div>

---

## กรอบ Modbus TCP 12 ไบต์ (ต่อ): ในโค้ดเรียกบรรทัดเดียว

ในโค้ดเราเรียกแค่ <code>write("level_sp", 75)</code> โมดูลสร้างกรอบ 12 ไบต์ให้ ผู้เรียนไม่ต้องนับไบต์เอง

<div class="dots">

① `write("level_sp", 75)` → สั่งตั้งระดับ ส่งไป PLC เป็นค่าดิบ 750 ปุ่ม − และ + บนจอ "ระดับที่ตั้ง" คือที่ผู้เรียนสั่งในตัวอย่างนี้
② `level_sp` ที่อ่านกลับ → เลข "ระดับที่ตั้ง" ที่เห็นบนจอ มาจากค่าที่ PLC ตอบกลับ ไม่ใช่จากปุ่ม

</div>

<img src="img/steps/s07/s07-p18-setpoint.webp" alt="ส่วนขวาของจอสถานีสูบน้ำ ระดับน้ำ ระดับที่ตั้ง 60% ปุ่ม ลบ และ บวก มีเลข 1 ที่ปุ่ม และเลข 2 ที่เลขระดับที่ตั้ง" style="height:250px;width:auto;border-radius:6px">

---

## ทุกคำสั่งต้องมีคำยืนยัน: LVGL ขั้น 6 ถามคนก่อนสั่ง อ่านกลับหลังสั่ง

<div class="fig">
<svg viewBox="0 0 1100 250" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:225px" role="img" aria-label="กรณีปกติ คนแตะเดิน กล่องยืนยันบอกสิ่งที่จะเกิด เขียน Coil 0 PLC ทวนกลับ อ่านกลับ running เท่ากับ 1 จึงยืนยัน กรณี PLC เงียบ หมดเวลา 1 วินาที จอบอกว่า PLC ไม่ตอบ">
<text x="20" y="26" font-size="18" font-weight="700" fill="#2e7d32">A ปกติ</text>
<g font-size="15" font-weight="700" text-anchor="middle">
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.03;0.04;1"/><rect x="20" y="38" width="190" height="56" rx="10" fill="#546e7a"/><text x="115" y="62" fill="#fff">คนแตะ เดิน</text><text x="115" y="84" font-size="13" font-weight="400" fill="#fff">บนจอ reTerminal</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.11;0.12;1"/><rect x="238" y="38" width="190" height="56" rx="10" fill="#fff8e1" stroke="#f5a623" stroke-width="3"/><text x="333" y="62" fill="#e65100">กล่องยืนยันบอก</text><text x="333" y="84" fill="#e65100">สิ่งที่จะเกิด</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.19;0.2;1"/><rect x="456" y="38" width="190" height="56" rx="10" fill="#1e88e5"/><text x="551" y="62" fill="#fff">เขียน run</text><text x="551" y="84" font-size="13" font-weight="400" fill="#fff">Coil 0 (FC5)</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.27;0.28;1"/><rect x="674" y="38" width="190" height="56" rx="10" fill="#00897b"/><text x="769" y="62" fill="#fff">PLC ทวนกลับ</text><text x="769" y="84" font-size="13" font-weight="400" fill="#fff">คำสั่งเดียวกัน</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.35;0.36;1"/><rect x="892" y="38" width="190" height="56" rx="10" fill="#e8f5e9" stroke="#2e7d32" stroke-width="3"/><text x="987" y="62" fill="#2e7d32">อ่านกลับ running</text><text x="987" y="84" fill="#2e7d32">= 1 ยืนยันแล้ว</text></g>
</g>
<g font-size="14" fill="#124e78" text-anchor="middle"><path d="M20 104 H428" stroke="#f5a623" stroke-width="3"/><text x="224" y="124" font-weight="700" fill="#e65100">ขั้น 1 ถามคน (ui.MsgBox)</text><path d="M456 104 H1082" stroke="#1e88e5" stroke-width="3"/><text x="769" y="124" font-weight="700">ขั้น 2 ถามเครื่อง (อ่านกลับจาก PLC)</text></g>
<text x="20" y="160" font-size="18" font-weight="700" fill="#c62828">B PLC เงียบ</text>
<g font-size="15" font-weight="700" text-anchor="middle">
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.5;0.51;1"/><rect x="20" y="172" width="245" height="48" rx="10" fill="#1e88e5"/><text x="142" y="202" fill="#fff">เขียนหรืออ่าน</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.58;0.59;1"/><rect x="293" y="172" width="245" height="48" rx="10" fill="#fff" stroke="#90a4ae" stroke-width="3" stroke-dasharray="6 5"/><text x="415" y="202" font-weight="400" fill="#78909c">… ไม่มีคำตอบ</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.66;0.67;1"/><rect x="566" y="172" width="245" height="48" rx="10" fill="#ffe0b2"/><text x="688" y="202" fill="#e65100">หมดเวลา 1 วินาที</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.74;0.75;1"/><rect x="839" y="172" width="243" height="48" rx="10" fill="#ffebee" stroke="#c62828" stroke-width="3"/><text x="960" y="202" fill="#c62828">จอ: "PLC ไม่ตอบ"</text></g>
</g>
<text x="20" y="244" font-size="15" font-weight="700" fill="#c62828">ห้ามโชว์ว่าเดินแล้วจนกว่าจะอ่านกลับได้ และห้ามค้างค่าเดิมเมื่อ PLC เงียบ</text>
</svg>
</div>

<img src="img/steps/s07/s07-p19-confirm.webp" alt="กล่องยืนยันคำสั่งบนจอ: พัดลมจะเริ่มหมุนทันที และปุ่มตกลง" style="height:230px;width:auto;border-radius:6px">

---

## ทุกคำสั่งต้องมีคำยืนยัน: LVGL ขั้น 6 ถามคนก่อนสั่ง อ่านกลับหลังสั่ง (ต่อ)

<div class="cols">
<div class="c45">
<div class="shot"><img src="img/ex/aiot-s04-13-confirm-before-acting.webp" alt="จอ สั่งของจริง ต้องยืนยันก่อน ปุ่มเปิดพัดลมและปิดพัดลมแยกกัน กล่องยืนยันบอกว่าพัดลมจะเริ่มหมุนทันที ปุ่มตกลง" style="max-height:190px"></div>
<div class="credit">ภาพจาก BENTO Emulator <a href="https://ide.bentoedge.com/?example=aiot-s04-13-confirm-before-acting" target="_blank">aiot-s04-13-confirm-before-acting</a> บน PSoC Edge Eval Kit</div>
</div>
<div>
<div class="think" style="margin:0"><b>ทาย:</b> ถ้ากล่องเขียนแค่ "ยืนยันไหม" คนหน้าเครื่องจะหยุดคิดก่อนกดไหม</div>
<ol class="steps" style="font-size:.74em;margin:.2em 0">
<li>เปิด <a href="https://ide.bentoedge.com/?example=aiot-s04-13-confirm-before-acting" target="_blank"><code>aiot-s04-13-confirm-before-acting</code></a> (บอร์ด PSoC Edge Eval Kit) กด <b>Program to Device</b> แตะ <b>เปิดพัดลม</b> อ่านกล่อง แล้วแตะ <b>ตกลง</b> · บอร์ดมีปัญหา: <b>▶ Run on Emulator</b> แล้วคลิกแทนแตะ</li>
<li>แก้ 1 จุด: บรรทัด 75 เปลี่ยนเป็น <code>mb.text("ยืนยันไหม")</code> รันใหม่ แล้วเทียบกับของเดิม</li>
</ol>
<div class="no" style="margin:.2em 0">กล่องยืนยันใช้ <code>ui.ButtonMatrix</code> กับ <code>ui.MsgBox</code> ซึ่งมีในโมดูล <code>ui</code> บน Eva Kit โมดูล <code>ui</code> แค่ฝากคำสั่งเข้าคิว งานวาดจอเป็นงานเดียวที่แตะ LVGL (คาบ 4) แผงมอเตอร์ <code>modbus-motor-faceplate</code> อ่านกลับจาก PLC ทุก 0.5 วินาทีแล้ว (ขั้น 2) แต่แตะ เดิน แล้วเขียนทันที ยังไม่มีขั้น 1</div>
</div>
</div>

---

## จอแย่ vs จอดี: ช่างหน้าเครื่องต้องรู้เลขรีจิสเตอร์ไหม

<div class="duo">
<figure><img src="img/steps/s07/s07-pvg-poor.webp" alt="จอ modbus-register-browser บน Emulator ตารางรีจิสเตอร์ดิบ ชื่อ ตาราง ที่อยู่ ค่าดิบ ค่าที่แปลงแล้ว" style="max-height:270px"><figcaption style="font-size:.6em"><b>จอแย่</b> <code>modbus-register-browser</code> ตารางรีจิสเตอร์ดิบ คนอ่านต้องรู้เองว่าแต่ละแถวคือค่าอะไร และค่าไหนผิดปกติ ใช้ดีตอนช่างต่อระบบ ไม่ใช่ตอนคุมเครื่อง</figcaption></figure>
<figure><img src="img/steps/s07/s07-pvg-good.webp" alt="จอ modbus-motor-faceplate บน Emulator แผงหน้าเครื่องมอเตอร์สายพาน ภาพเครื่อง หน้าปัดความเร็ว ค่าตั้ง กระแส อุณหภูมิ ปุ่มเดิน หยุด รีเซ็ต" style="max-height:270px"><figcaption style="font-size:.6em"><b>จอดี</b> <code>modbus-motor-faceplate</code> แผงหน้าเครื่องของมอเตอร์ตัวเดียว ชื่อเครื่อง หน้าปัดความเร็ว ค่าตั้ง กระแส อุณหภูมิ ปุ่มเดิน หยุด รีเซ็ต แยกกันคนละปุ่ม เป็นจอ reTerminal ที่อ่าน PLC จำลองเหมือนกัน แต่ไม่ได้ใช้ชุดรีจิสเตอร์เดียวกัน ตัวอย่างนี้เขียนค่าทันทีที่แตะ ไม่มีกล่องยืนยัน</figcaption></figure>
</div>

<div class="think"><b>อันไหนที่โรงงาน/SME ยอมจ่าย เพราะอะไร</b> คุยกับเพื่อนข้างตัว 1 นาที แล้วตอบเป็นประโยคเดียว</div>

<div class="goal"><b>ลองคิดต่อ (ข้อสันนิษฐาน ไม่ใช่ข้อเท็จจริง):</b> ช่างหน้างานสั่งได้โดยไม่ต้องรู้เลขรีจิสเตอร์ และปุ่มแยกกันทำให้กดผิดน้อยลง. เห็นด้วยไหม เพราะอะไร</div>

<div class="credit">ภาพจาก BENTO Emulator คนละตัวอย่าง คนละชุดรีจิสเตอร์ · reTerminal ที่ <code>SCENE_IP</code> ว่าง จอซ้ายขึ้น "ต่อ PLC ไม่ได้" ไม่ใช่ SIM ตามภาพ</div>

---

## เพิ่มเติม A: ต่อ Scene เปิด Modbus ให้ reTerminal

<p style="font-size:.62em;margin:0 0 .2em"><b>reTerminal จริง โค้ชทำให้ดู</b> บอร์ดมีปัญหา: ทำหน้า "ลองเล่น: ดูค่าดิบเทียบค่าที่แปลงแล้ว (1/2) เปิดและรัน" ใน Emulator แทน (Run on Emulator) PLC มีสามที่: <b>จำลองในไฟล์</b> (<code>SCENE_IP</code> ว่าง จอขึ้น SIM) <b>จำลองของ Emulator</b> (ใส่ 127.0.0.1 คนละโรงงานกับ Scene) และ <b>BENTO Scene</b> (หน้านี้ Scene ที่เพิ่งติดตั้งปิดเซิร์ฟเวอร์ Modbus ไว้)</p>

<img src="img/steps/s07/s07-p22-scene-left.webp" alt="แผงต่อบอร์ดฝั่งซ้ายของ BENTO Scene ฟาร์มผัก ช่อง Modbus TCP และสวิตช์ของระบบที่อ่าน" style="height:250px;width:auto;border-radius:6px">

---

## เพิ่มเติม A: ต่อ Scene เปิด Modbus ให้ reTerminal (ต่อ)

<div class="shot"><img src="img/course/s06-modbus-access.webp" alt="ซ้าย หน้าตั้งค่า การเข้าถึง Modbus ช่องระบบ สวิตช์เปิดเซิร์ฟเวอร์ Modbus ของระบบนี้ ช่องเพิ่มที่อยู่และปุ่มเพิ่ม ขวา หน้าต่างยืนยันว่าเป็นเจ้าของ และรายการเครื่องที่เชื่อมต่อได้ที่มีปุ่มลบ" style="max-height:130px"></div>

<div class="play" style="grid-template-columns:1fr 1.15fr;gap:16px">
<div class="duo" style="gap:8px">
<figure><img src="img/guide/w8_modbus_access.webp" alt="BENTO Scene หน้าต่างตั้งค่า การเชื่อมต่อ ความปลอดภัย หัวข้อการเข้าถึง Modbus" style="max-height:130px"><figcaption>ตั้งค่า › การเชื่อมต่อ › ความปลอดภัย</figcaption></figure>
<figure><img src="img/guide/w9_modbus_refused.webp" alt="BENTO Scene แผงต่อบอร์ด กล่อง Scene ปิดการเชื่อมต่อ Modbus จาก ปุ่มอนุญาตที่อยู่นี้ และช่อง Modbus TCP" style="max-height:130px"><figcaption>แผงต่อบอร์ดบอก IP ที่ถูกปิด (ขั้น 6)</figcaption></figure>
</div>
<div>
<ol class="steps" style="font-size:.58em;margin:0">
<li><span>Scene ต้องแชร์แล้ว แล้วเปิด <b>ตั้งค่า</b> › <b>การเชื่อมต่อ</b> › <b>ความปลอดภัย</b> › <b>การเข้าถึง Modbus</b> ช่อง <b>ระบบ</b> เลือกระบบที่จะให้อ่าน (ไม่เปลี่ยนตามระบบที่เปิดอยู่)</span></li>
<li><span>เปิดสวิตช์ <b>เปิดเซิร์ฟเวอร์ Modbus ของระบบนี้</b></span></li>
<li><span>ช่อง <b>เพิ่มที่อยู่</b> พิมพ์ IP ของ reTerminal แล้วกด <b>เพิ่ม</b></span></li>
<li><span>หน้าต่าง <b>ยืนยันว่าเป็นเจ้าของ</b> พิมพ์ <b>รหัสลับของเจ้าของ</b> แล้วกด <b>ยืนยัน</b></span></li>
<li><span>เลื่อนขึ้นดู <b>เครื่องที่เชื่อมต่อได้</b> ต้องมี IP นั้นพร้อมปุ่ม <b>ลบ</b> แล้วกด ✕</span></li>
<li><span>ไม่รู้ IP: ลง <code>modbus-register-browser</code> ที่ reTerminal ก่อน (บรรทัด 1 <code>SCENE_IP</code> = IP ของ Scene บรรทัด 5 <code>PLC_PORT</code> = เลข <b>Modbus TCP</b> บนแผงต่อบอร์ด) แผงต่อบอร์ดจะขึ้น "Scene ปิดการเชื่อมต่อ Modbus จาก" กด <b>อนุญาตที่อยู่นี้</b> แล้วทำต่อขั้น 3</span></li>
</ol>
</div>
</div>

---

## เพิ่มเติม A: ต่อ Scene เปิด Modbus ให้ reTerminal (ต่อ 2)

<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> ไม่มีข้อความ "Scene ปิดการเชื่อมต่อ" แปลว่ายังไม่เปิดสวิตช์ในขั้น 2 หรือ <code>PLC_PORT</code> ไม่ตรงกับแผงต่อบอร์ด (ไม่ใช่ 502) งานคาบนี้อ่านอย่างเดียว จึงไม่ต้องตั้ง <b>ช่วงรีจิสเตอร์ที่เขียนได้</b></div>

<div class="credit">ภาพจาก BENTO Scene 0.6.7 สายการผลิตบรรจุขวด PET และฟาร์มผัก IP ในภาพถูกปิดไว้ เลขในภาพบนตรงกับขั้น 1 ถึง 5</div>

<img src="img/steps/s07/s07-p24-refused.webp" alt="ภาพประกอบแทน: ภาพจริงจาก BENTO Scene ขั้น 4 ถึง 5 (หน้าต่างยืนยันว่าเป็นเจ้าของ และรายการเครื่องที่เชื่อมต่อได้) ไม่ใช่ข้อความ Scene ปิดการเชื่อมต่อ" style="height:230px;width:auto;border-radius:6px">

---

<!-- _class: sec -->

<div class="when">1:20 พัก 10 นาที แล้ว 1:30 – 2:15 ลงมือ กิจกรรม 3 → 4</div>

# พัก 10 นาที แล้วต่อสายแรก: Eva Kit → broker → reTerminal

<div class="lead">ตั้ง DESK เลขเดียวกันทั้งสองไฟล์ แล้วค่าจากโต๊ะเราจะขึ้นจอหน้างานของเรา Eva และ reTerminal ลงบอร์ดจริงของเรา บอร์ดมีปัญหา: ทั้งสองฝั่งรันใน Emulator ได้</div>

<div class="flow"><b>แท็บ 1<br>Eva ตั้ง DESK</b><i>→</i><b>Program to Device<br>ใส่บัญชีบนจอ Eva</b><i>→</i><b>แท็บ 2<br>reTerminal DESK เดียวกัน</b><i>→</i><b>Program to Device<br>ใส่บัญชีในไฟล์</b><i>→</i><b>หมุนลูกบิด<br>ดู LIVE</b></div>

<div class="budget"><span>Eva <b>TLS 8886</b></span><span>reTerminal <b>bento-esi-ret-07</b> พอร์ต <b>1884</b></span><span>topic <b>bento/&lt;ชื่อผู้ใช้&gt;/eva-07/field</b> และ <b>/ack</b></span></div>

<!-- nopic-ok: section divider (break); the next four activity pages each carry their own picture -->

---

## กิจกรรม 3 (1/4) ส่งค่าจาก Eva ขึ้น broker

<div class="play">
<div>
<figure><img src="img/course/s06-eva-live.webp" alt="จอ Eva Kit อุปกรณ์ภาคสนาม eva-00 ป้าย LIVE"><figcaption>ฝั่ง Eva: <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s07-modbus-link/examples/eva_field_node.py" target="_blank"><code>eva_field_node.py</code></a></figcaption></figure>
<div class="credit">ภาพจาก BENTO Emulator เลขในภาพตรงกับขั้นทางขวา ไฟล์อยู่ใน <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/tree/main/sessions/s07-modbus-link/examples" target="_blank">sessions/s07-modbus-link/examples/</a></div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทาย:</b> ถ้าสองไฟล์ตั้ง DESK ไม่ตรงกัน จอ reTerminal จะเห็นอะไร</div>
<ol class="steps">
<li><span>1.1 <b>Welcome</b> › <b>PSoC Edge Eval Kit</b> › ✕<br>1.2 <b>Copy raw file</b> จาก GitHub ของ <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s07-modbus-link/examples/eva_field_node.py" target="_blank"><code>eva_field_node.py</code></a> วางทับทั้งหมด (Ctrl+A, Ctrl+V) บรรทัด 1 <code style="white-space:nowrap"># eva_field_node.py</code> จบที่ 288<br>1.3 บรรทัด 37 <code>DESK</code> แก้ 00 เป็นเลขโต๊ะ<br>1.4 Eva ต่อ Wi-Fi ที่ออกอินเทอร์เน็ตได้ก่อน (แตะการ์ด <b>Wi-Fi Setting</b> บนจอ Eva) เสียบ USB กด <b>Connect</b> เลือก <b>KitProg3</b> แล้วกด <b>Program to Device</b> พิมพ์ชื่อผู้ใช้จาก /me กับรหัสบนบัตรในฟอร์ม <b>บัญชีโบรกเกอร์ห้องเรียน</b> บนจอ Eva แล้วแตะ <b>เชื่อมต่อ</b><br>1.5 ดูมุมขวาบนต้องเป็น <b>LIVE</b></span></li>
</ol>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> ขึ้น LOST แปลว่ายังต่อ broker ไม่ได้ อ่านบรรทัดล่างของจอ ถ้าเป็น "รหัสผิด รันใหม่" ตรวจชื่อผู้ใช้ (พิมพ์เล็ก) กับรหัสที่ /me แล้วรันใหม่ ไฟล์ไม่ครบ ทำข้อ 1.2 ใหม่ · บอร์ดมีปัญหา: <b>▶ Run on Emulator</b></div>
</div>
</div>

---

## กิจกรรม 3 (2/4) เลือกบอร์ดและวางไฟล์ฝั่ง reTerminal

<div class="play">
<div>
<div class="shot"><img src="img/steps/s07/s07-p25-gap.webp" alt="แท็บ IDE ที่สอง เลข 2.1 ช่อง Search boards พิมพ์ reTerminal การ์ด BENTO RPi reTerminal และปุ่ม X เลข 2.2 ไฟล์ reterminal_panel.py ที่วางทับ เลข 2.3 บรรทัด 30 DESK และแถบล่างบอกบอร์ด" style="max-height:340px"></div>
<div class="credit">ภาพจาก BENTO IDE เลขในภาพตรงกับขั้นทางขวา (ค่า DESK "07" เป็นเลขสมมติ ใส่เลขโต๊ะของตัวเอง)</div>
</div>
<div>
<p style="font-size:.72em;margin:0 0 .3em"><b>ก่อนเริ่ม</b> Eva ขึ้น <b>LIVE</b> แล้ว เปิด <code>ide.bentoedge.com</code> อีกแท็บ ขั้นนี้ไม่ต้องมี reTerminal</p>
<ol class="steps" style="counter-reset:st 1">
<li><span>2.1 <b>Welcome</b> พิมพ์ reTerminal ในช่อง <b>Search boards...</b> คลิก <b>BENTO RPi (reTerminal)</b> › ✕<br>2.2 บน GitHub กด <b>Copy raw file</b> ของ <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s07-modbus-link/examples/reterminal_panel.py" target="_blank"><code>reterminal_panel.py</code></a> แล้ววางทับโค้ดทั้งหมด (Ctrl+A, Ctrl+V) ตรวจ: บรรทัด 1 ขึ้นต้น <code># reterminal_panel.py</code> โค้ดจบบรรทัด 289<br>2.3 บรรทัด 30 <code>DESK</code> แก้เป็น<b>เลขเดียวกับ Eva</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ตัวแก้ไขแสดง <code>reterminal_panel.py</code> บรรทัด 30 เป็นเลขโต๊ะของเรา แถบล่างของ IDE ขึ้น BENTO RPi (reTerminal)</div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> วางโดยไม่กด Ctrl+A ก่อน โค้ดเก่าจะค้างปนอยู่ ไม่เห็นการ์ด BENTO RPi (reTerminal) เพราะอยู่ท้ายแถว พิมพ์ reTerminal ในช่องค้นหา</div>
</div>
</div>

---

## กิจกรรม 3 (3/4) รันฝั่ง reTerminal แล้วใส่บัญชี

<div class="play">
<div>
<div class="shot"><img src="img/steps/s07/s07-p26-gap.webp" alt="BENTO Emulator แท็บ reTerminal เลข 2.4 ปุ่ม Run on Emulator เลข 2.5 ฟอร์มบัญชีโบรกเกอร์ห้องเรียน ช่องชื่อผู้ใช้และรหัสผ่านว่าง กับปุ่มเชื่อมต่อ" style="max-height:340px"></div>
<div class="credit">ภาพจาก BENTO Emulator ช่องชื่อผู้ใช้และรหัสผ่านในภาพว่าง ไม่มีข้อมูลจริง เลข 2.4 และ 2.5 ตรงกับขั้นทางขวา ภาพที่ขึ้น LIVE ดูหน้าถัดไป</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 1">
<li><span>2.4 ไม่พิมพ์บัญชีบนจอ reTerminal (แป้นพิมพ์พิมพ์ตัวเลขและแถว q-p, a-l ไม่ได้) ใส่บรรทัด 40 <code>CLASS_USER</code> กับบรรทัด 41 <code>CLASS_PASSWORD</code> ในไฟล์ (พิมพ์บนโน้ตบุ๊ก) แล้วกด <b>Program to Device</b> (ภาพเป็นของทางสำรอง: ปุ่ม <b>Run on Emulator</b>)<br>2.5 บอร์ดมีปัญหา (Emulator): ฟอร์ม <b>บัญชีโบรกเกอร์ห้องเรียน</b> ใช้ชื่อผู้ใช้กับรหัสชุดเดียวกับ Eva แล้วแตะ <b>เชื่อมต่อ</b><br>2.6 ดูป้าย <b>LIVE</b> บนจอ reTerminal (แค่ดูว่าต่อติด)</span></li>
</ol>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> ค้างที่ SIM แปลว่ายังต่อ broker ไม่ได้ (ลองใหม่เองทุก 10 วินาที) ขึ้น "รหัสผิด รันใหม่" ตรวจชื่อผู้ใช้กับรหัสที่ /me แล้วรันใหม่ · บอร์ดมีปัญหา: <b>▶ Run on Emulator</b></div>
<div class="warn">ฟอร์มบนจอไม่เก็บรหัสลงไฟล์ ใน Emulator ปล่อย <code>CLASS_USER</code> กับ <code>CLASS_PASSWORD</code> ว่างไว้ ไฟล์ที่ใส่รหัสแล้วห้าม commit ห้ามแชร์ และลบรหัสออกเมื่อเลิกคลาส</div>
</div>
</div>

---

## กิจกรรม 3 (4/4) ดูค่าวิ่งจาก Eva ไปถึง reTerminal

<div class="play">
<div>
<figure><img src="img/steps/s07/s07-p30-ret-plain.webp" alt="จอ reTerminal ค่าจาก eva-00 ป้าย LIVE วงโค้ง 50 เปอร์เซ็นต์ ปุ่มเรียก ว่าง บรรทัดสถานะ รับค่าจาก eva-00 อยู่" style="max-height:300px;width:auto"><figcaption>ฝั่ง reTerminal: <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s07-modbus-link/examples/reterminal_panel.py" target="_blank"><code>reterminal_panel.py</code></a></figcaption></figure>
<div class="credit">ภาพจาก BENTO Emulator ก่อนแตะแผ่นสัมผัส (ปุ่มเรียก: ว่าง) เมื่อแตะแล้วไฟปุ่มเรียกจะติด</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 2">
<li><span>3.1 หมุนลูกบิด POTEN ดูวงโค้งบนจอ reTerminal ขยับตาม<br>3.2 แตะแผ่นสัมผัส ดูไฟ "ปุ่มเรียก" ติด<br><small>ใน Emulator ใช้แผงฮาร์ดแวร์จำลองของแท็บ Eva (ปุ่ม <b>HW</b>)</small></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอ reTerminal ขึ้น <b>LIVE</b> วงโค้งขยับตามลูกบิดภายในราว 2 วินาที <b>ผ่านเมื่อ</b> บอกได้ว่า client id ของสองบอร์ดคืออะไร ทำไมต้องไม่ซ้ำ</div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> LIVE แต่ค่าไม่ขยับ <code>DESK</code> หรือบัญชีของสองไฟล์ไม่ตรงกัน สองโปรแกรมผลัดกันหลุด client id ซ้ำ Eva ขึ้น LOST กลับไปหน้า (1/4)</div>
</div>
</div>

---

## หัวใจของโค้ด กิจกรรม 3 (1/2): ฝั่ง Eva ส่งเมื่อเปลี่ยน

<div class="cols">
<div>

```python
# eva_field_node.py
ok = mqtt.connect(broker=BROKER, port=BROKER_PORT,  # ① TLS 8886
                  username=CRED["user"], password=CRED["pw"], tls=True)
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

<img src="img/steps/s07/s07-p30a-eva.webp" alt="จอ Eva Kit มีจุดเขียว LIVE เลข 1 และบรรทัด ส่งแล้ว 16 ครั้ง ต่อแล้ว ส่งทุก 2 วินาที เลข 2" style="height:250px;width:auto;border-radius:6px">

</div>
</div>

<div class="dots">

① `mqtt.connect(... tls=True)` → ต่อ broker แบบเข้ารหัสสำเร็จ จอ Eva ขึ้นจุดเขียว LIVE (ภาพ ①)
② `mqtt.publish(T_FIELD, payload)` → ส่งขึ้นหัวข้อ …/field จอ Eva แสดงชื่อหัวข้อนั้นและนับ "ส่งแล้ว ... ครั้ง" (ภาพ ②)

</div>

<p>① Eva ต่อแบบเข้ารหัส (<code>tls</code> เป็นคีย์เวิร์ด) ต้องเฟิร์มแวร์ 1.13.4 ขึ้นไป รหัสผ่านใช้รหัสบนบัตร (ไม่มีบัตร ขอใหม่ที่ /me) ไม่เขียนลงไฟล์ client id ซ้ำ broker เตะตัวเก่าออก ② ส่งทุก 2 วินาทีแม้ค่านิ่ง ปลายทางจึงรู้ว่ายังอยู่</p>

---

## หัวใจของโค้ด กิจกรรม 3 (2/2): ฝั่ง reTerminal ฟังแล้วจดเวลา

<div class="cols">
<div>

```python
# reterminal_panel.py
for i in range(6):       # อ่านที่ค้าง ไม่เกิน 6 ต่อรอบ
    m = mqtt.get_message()
    if not m:
        break
    try:
        d = json.loads(m[1])          # ④ แปลงข้อความเป็นค่า
    except ValueError:   # ข้อความเสีย: ข้ามไป
        continue
    ...
    V["at"] = time.ticks_ms()     # ③ จดว่าค่ามาเมื่อไร
```

</div>
<div>

<img src="img/steps/s07/s07-p30b-ret.webp" alt="จอ reTerminal แสดงวงแหวน 50 เปอร์เซ็นต์ เลข 4 และบรรทัด ค่าล่าสุดเมื่อ 1 วินาทีก่อน เลข 3" style="height:250px;width:auto;border-radius:6px">

</div>
</div>

<div class="dots">

③ `V["at"] = time.ticks_ms()` → จดเวลาที่ค่ามาถึง จอแสดงเป็น "ค่าล่าสุดเมื่อ 1 วินาทีก่อน" (ภาพ ③)
④ `json.loads(m[1])` → แปลงข้อความจาก Eva เป็นตัวเลข วงแหวนบนจอจึงขึ้น 50 % ตรงกับที่ Eva วัด (ภาพ ④)

</div>

<p>③ เวลาที่จดไว้ใช้ต่อในกิจกรรม 4 เพื่อบอกว่าค่ายังสดไหม</p>

---

## ค่าไม่สด จอต้องบอก

<div class="fig">
<svg viewBox="0 0 1100 360" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:230px" role="img" aria-label="Eva ส่งค่าทุก 2 วินาที แล้วถูกถอดสาย อายุของค่าล่าสุดเพิ่มจนเกิน STALE_MS จอเปลี่ยนเป็นข้อมูลขาด">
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
<text x="200" y="336" font-size="17" fill="#37474f"><tspan font-family="monospace">fresh = age &lt; STALE_MS</tspan> ไม่สด = โชว์ <tspan font-family="monospace">-- %</tspan> ป้าย "ขาด" ไม่ค้างค่าเก่า</text>
</svg>
</div>

ควรเห็น Eva ส่งค่าทุก 2 วินาที พอถอดสาย อายุของค่าล่าสุดเพิ่มขึ้นเรื่อย ๆ จนเกิน STALE_MS แล้วจอเปลี่ยนเป็น "ข้อมูลขาด"

<div class="tip"><b>มูลค่าของจอ</b> ช่างกะดึกของโรงสูบน้ำ SME มองจอ reTerminal เพื่อรู้ว่าตัวเลขยังสดไหม จอที่ขึ้น "ข้อมูลขาด" ทันทีที่ PLC หรือ Eva Kit เงียบ ทำให้ไม่ตัดสินใจจากเลขเก่า และเรียกซ่อมได้เร็วกว่าจอที่ค้างเลขเดิมแล้วดูเหมือนปกติ</div>

<div class="credit"><a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s07-modbus-link/examples/reterminal_panel.py" target="_blank">reterminal_panel.py</a> ฟังก์ชัน draw() หลักเดียวกับ SIM / LIVE / LOST ของคาบ 6</div>

<img src="img/steps/s07/s07-p31-stale.webp" alt="จอ reTerminal ตอนข้อมูลขาด: ข้อความ ข้อมูลขาด ไปดูที่หน้างาน ปุ่มรับทราบ และค่าล่าสุดเมื่อ 10 วินาทีก่อน" style="height:230px;width:auto;border-radius:6px">

---

## กิจกรรม 4 ทำให้จอบอกเมื่อข้อมูลขาด + คำรับทราบ

<div class="play">
<div>
<div class="shot"><img src="img/course/s06-ret-stale.webp" alt="จอ reTerminal เมื่อ Eva เงียบ ป้ายขาด ข้อมูลขาด ไปดูที่หน้างาน ขีดขีดเปอร์เซ็นต์ ปุ่มรับทราบ" style="max-height:330px"></div>
<div class="credit">ภาพจาก BENTO Emulator 10 วินาทีหลัง Eva หยุดส่ง เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทาย:</b> Eva เงียบไปกี่วินาที จอถึงจะขึ้น "ขาด"</div>
<p style="font-size:.72em;margin:0 0 .2em"><b>เป้า</b> ใช้คู่ไฟล์จากกิจกรรม 3 ที่ขึ้น <b>LIVE</b> อยู่ ทำให้จอบอกเมื่อ Eva เงียบ และให้คนหน้างานตอบกลับได้</p>
<ol class="steps">
<li><span>ทำให้ Eva เงียบ (ปิดแท็บ Eva หรือถอด USB) จับเวลาจนป้ายขึ้น <b>ขาด</b> แล้วทำให้กลับมา <b>LIVE</b></span></li>
<li><span>แตะ <b>รับทราบ</b> แล้วดูว่า Eva เห็นอะไร</span></li>
<li><span>แก้ <code>STALE_MS</code> และ <code>LOW, HIGH</code> ให้เป็นของหน้างานเรา</span></li>
<li><span>รันใหม่ ทำข้อ 1 ซ้ำ ดูว่าป้าย <b>ขาด</b> ขึ้นตามเวลาที่ตั้ง</span></li>
</ol>
<div class="see"><b>ผ่านเมื่อ</b> จอขึ้น "ข้อมูลขาด ไปดูที่หน้างาน" <code>-- %</code> ภายในเวลาที่ตั้ง แตะรับทราบแล้ว Eva ขึ้น "จอหน้างานรับทราบแล้ว #n" และหมุนข้ามเกณฑ์ใหม่แล้วคำบนจอเปลี่ยน</div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> คำใบ้อยู่ใน <code>draw()</code> บรรทัด <code>fresh = age &lt; STALE_MS</code> และคำรับทราบไปที่ <code>T_ACK</code> ซึ่ง Eva ต้อง subscribe ไว้ใน <code>link()</code></div>
</div>
</div>

---

## งานรวม: สายสนามของสายงานฉัน เพิ่มค่าใหม่ 1 ค่า แล้ววาดแผนที่ของข้อมูล

<div class="cols">
<div>
<div class="boss">

**เป้า** เปลี่ยนคู่ไฟล์เริ่มต้นให้เป็นเรื่องของหน้างานตัวเอง และอธิบายได้ทุกทางที่ข้อมูลเดิน (2:15 – 2:45)

1. เลือก 1 คำถามของคนหน้าจอ (DT คาบ 6) ที่ Eva ตอบได้จริง
2. Eva: เพิ่มค่าใหม่จากเซนเซอร์จริงลง JSON เช่น `slider` จาก `s["capsense"]` หรือ `s["bmi270"]["az"]` (รวม < 255 ไบต์)
3. reTerminal (รันในแท็บ Emulator): แสดงค่าใหม่ เปลี่ยนหัวจอ คำบนป้าย และเกณฑ์เป็นภาษาของหน้างาน
4. วาดแผนที่ 1 หน้า: Eva (client id) → topic → broker (ชื่อ:พอร์ต) → topic → reTerminal และทางกลับของคำรับทราบ
5. สาธิตให้โค้ชดู 2 นาที

**ผ่านเมื่อ:** ค่าใหม่ขึ้นแบบ LIVE ใช้คำของหน้างาน ข้อมูลขาดแล้วจอยังบอก ชี้บรรทัดที่แก้ได้ทุกจุด และตอบคำถามเรื่องแผนที่ได้ 1 ข้อ

</div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> บรรทัด 276 หยุดด้วย ValueError แปลว่าแก้ฝั่ง Eva ไม่ครบ 4 จุด ค่าใหม่ไม่ขึ้นบน reTerminal ป้ายใหม่ต้องสร้างครั้งเดียวในส่วน 4) หน้าจอ แล้วสั่ง <code>.text()</code> ใน <code>draw()</code></div>
</div>
<div class="c40">
<div class="fig">
<svg viewBox="0 0 420 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:200px" role="img" aria-label="สี่จุดที่ต้องแก้ เพิ่มค่าใน read_field และ send ฝั่ง Eva อ่านด้วย d.get ใน listen และสั่ง text ใน draw ฝั่ง reTerminal">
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
<div class="shot"><img src="img/steps/s07/s07-p32-gap.webp" alt="ค่าจำลองจาก Scene ทดสอบ ไม่ใช่ค่าใหม่จากผู้เรียน: จอ reTerminal บน Emulator ป้าย LIVE ค่า 72 % และบรรทัด รับค่าจาก eva-07 อยู่" style="max-height:230px"></div>
<div class="credit">ตัวอย่างจอ reTerminal ที่ขึ้น LIVE ค่ามาจาก Scene ทดสอบ ไม่ใช่บอร์ด Eva จริง และไม่ใช่ค่าใหม่จากผู้เรียน</div>
<div class="tip">ฝั่ง Eva แก้ให้ครบ 4 จุด: <code>return</code> บรรทัด 76, บรรทัด 276 <code>level, call = v</code>, บรรทัด 281 <code>send(level, call)</code> และ <code>send()</code> บรรทัด 247–249</div>
</div>
</div>

---

## ด่านของคาบ: โค้ชติ๊ก 3 ข้อ

<ul class="ticks">
<li><span><b>ด่าน 0 (10 นาทีแรกของงานลงมือ)</b> จอ <code>modbus-tank-pump</code> บน Emulator ขึ้น "SIM PLC จำลองในไฟล์" และชี้ได้ว่าแถวไหนคือคำสั่งปั๊ม แถวไหนคืออัตราไหล</span></li>
<li><span><b>กิจกรรม 2</b> ตาราง <code>REGISTERS</code> ถูก 3 แถวที่โค้ชสุ่ม และตอบได้ว่าค่าดิบ 74 ของ <code>current</code> คือ 7.4 A เพราะอะไร</span></li>
<li><span><b>กิจกรรม 4 และงานรวม</b> ทำให้ Eva เงียบแล้วจอ reTerminal ขึ้น "ขาด" ภายในเวลาที่ตั้ง และชี้บรรทัด <code>fresh = age &lt; STALE_MS</code> ได้</span></li>
</ul>

<div class="cols">
<div>
<div class="goal"><b>แฟ้มหลักฐาน 3 ชิ้น</b><br>1. ภาพจอ reTerminal (Emulator หรือบอร์ด) ที่ขึ้น LIVE และขึ้น ขาด<br>2. บรรทัดที่แก้ เช่น <code>STALE_MS</code> หรือค่าใหม่ใน JSON<br>3. แผนที่การเดินทางของข้อมูล 1 หน้า</div>
</div>
<div>
<div class="coach"><b>ไปต่อ 1 ข้อ</b> โค้ชเขียน 1 บรรทัดในแฟ้มหลักฐาน ว่าคาบหน้าควรลองอะไรเพิ่ม<br><br>ติดแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย</div>
</div>
</div>

<img src="img/steps/s07/s07-p34-live-stale.webp" alt="เทียบจอ reTerminal ตอนขึ้น LIVE กับตอนข้อมูลขาด สำหรับแฟ้มหลักฐานข้อ 1" style="height:220px;width:auto;border-radius:6px">

---

## ความสามารถเพิ่มเติม (ไม่บังคับ) ทำเพิ่มถ้าเสร็จเร็ว

<div class="duo">
<figure><img src="img/course/s06-regbrowser-plain.webp" alt="จอดูทุก register ของ PLC 8 แถว ค่าดิบและค่าที่แปลงแล้ว"><figcaption><b>เพิ่มเติม A PLC ตัวจริงใน Scene (reTerminal จริง โค้ชทำให้ดู)</b> โค้ชเปิดระบบ สายการผลิตบรรจุขวด PET แล้วทำขั้น 1–5 หน้า "เพิ่มเติม A: ต่อ Scene เปิด Modbus ให้ reTerminal" ใส่ IP ในบรรทัด 1 <code>SCENE_IP</code> และเลข Modbus TCP ในบรรทัด 5 <code>PLC_PORT</code> ของ <a href="https://ide.bentoedge.com/?example=modbus-register-browser" target="_blank"><code>modbus-register-browser</code></a> ควรเห็นครบ 8 แถว "อ่านสำเร็จ" เดินขึ้น เราใน Emulator ใส่ <code>SCENE_IP = "127.0.0.1"</code> ผ่านเมื่อบอกได้ว่าทำไมจอนี้อ่านอย่างเดียว</figcaption></figure>
<figure><img src="img/course/s06-eva-plain.webp" alt="จอ Eva ส่งค่าจริงออกไป ป้าย LIVE"><figcaption><b>เพิ่มเติม B ฝึกที่บ้านใน BENTO Emulator</b> สองแท็บ: PSoC Edge Eval Kit รัน <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s07-modbus-link/examples/eva_field_node.py" target="_blank"><code>eva_field_node.py</code></a> และ BENTO RPi (reTerminal) รัน <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s07-modbus-link/examples/reterminal_panel.py" target="_blank"><code>reterminal_panel.py</code></a> ใส่บัญชีจาก /me เดียวกันทั้งสองแท็บ ผ่านเมื่อแท็บ reTerminal ขึ้น LIVE ตามลูกบิด</figcaption></figure>
</div>

<div class="credit">ภาพจาก BENTO Emulator ความสามารถเพิ่มเติมไม่นับระดับ ทำได้หลังผ่านงานรวมแล้ว</div>

---

## ความสามารถเพิ่มเติม (ไม่บังคับ) ทำเพิ่มถ้าเสร็จเร็ว (ต่อ)

<div class="duo">
<figure><img src="img/ex/modbus-line-overview.webp" alt="จอภาพรวมสายการผลิต L-3 งานดี งานเสีย กำลังไฟ"><figcaption><b>เพิ่มเติม C ตัวอย่างเปิดโลก: ภาพรวมสายการผลิต</b> <a href="https://ide.bentoedge.com/?example=modbus-line-overview" target="_blank">ลองต่อเอง</a> เปิด <code>modbus-line-overview</code> กด <b>Program to Device</b> ลง reTerminal (ไม่มีบน Eva Kit) บอร์ดมีปัญหา: <b>Run on Emulator</b> จอเดียวเห็นทั้งสาย ไม่ใช่แค่เครื่องเดียว ผ่านเมื่อบอกได้ว่าจอนี้อ่านรีจิสเตอร์ชนิดไหนบ้าง และเขียนอะไรกลับไปที่ PLC</figcaption></figure>
</div>

---

## สนามของฉัน: PLC ของหน้างานฉัน

<div class="cols"><div>

<table style="font-size:.6em;width:100%">
<thead><tr><th style="width:22%">แถว</th><th>ทำ</th><th style="width:30%">ผ่านเมื่อ</th></tr></thead>
<tbody>
<tr><td><b>หน้างานของกลุ่ม</b></td><td>กลุ่ม A และ B หาจุดที่ตัวอย่างอ่าน PLC แล้วเทียบกับแผงรีจิสเตอร์ PLC ของ Scene กลุ่มอื่นเขียนว่าหน้างานควรมี PLC คุมอะไร ใช้รีจิสเตอร์ชนิดไหน</td><td>ตาราง 2 แถว รีจิสเตอร์, ชนิด, ค่าดิบ และหน่วย ของหน้างานฉัน</td></tr>
<tr><td><b>ผสมจริง + จำลอง ขั้น B</b></td><td>จอ reTerminal อ่านรีจิสเตอร์จาก PLC จำลองของ Scene ทาง Modbus และรับค่าจาก Eva Kit ทาง MQTT</td><td>ชี้ได้ 1 ค่า <b>จริง</b> (จาก Eva) และ 1 ค่า <b>จำลอง</b> (PLC ของ Scene)</td></tr>
<tr><td><b>Design Thinking (Define ต่อ)</b></td><td>เขียนแผนที่การเดินทางของข้อมูล 3 คำถามของคนหน้าจอจากคาบ 6 ใน <code>design-thinking/dt-2-define_th.md</code> ข้อ 4 ถ้ามีคำสั่งที่ทำให้ของขยับ เขียนว่าใครตัดสินใจจริง และปุ่มหยุดฉุกเฉินอยู่ที่ไหน</td><td>ครบ 6 ช่อง: คำถาม ค่า วัดด้วยอะไร ส่งบ่อยแค่ไหน topic และถ้าค่าขาดจอบอกว่าอะไร</td></tr>
</tbody></table>



</div><div class="c40">
<div class="shot"><img src="img/course/myscene-plc.webp" alt="แผงรีจิสเตอร์ PLC ของส่วนเครื่องจักรโรงงาน เลข 1 แท็บค่าวัด เลข 2 รีจิสเตอร์ที่อยู่ 0 ถึง 10" style="max-height:330px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 ① แท็บค่าวัด ② รีจิสเตอร์ที่บอร์ดอ่านได้อย่างเดียว ที่อยู่ ชื่อ และค่าดิบ</div>
</div></div>

---

## สนามของฉัน: PLC ของหน้างานฉัน (ต่อ)

<div class="tip">สี่ขั้นทุกคาบ: ① ทายจากการ์ดภารกิจ ② คลิก <code>on_&lt;id&gt;()</code> ในแผง OUTLINE แล้วรันบน Emulator ที่ต่อ Scene ③ แก้ให้เป็นของฉัน ④ ให้ภารกิจตัดสิน ตารางกลุ่มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/MY_SCENE_th.md" target="_blank">สนามของฉัน</a> ขั้นเต็มของผสมจริง + จำลองอยู่ใน <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/HYBRID_th.md" target="_blank">ผสมจริง + จำลอง</a></div>

<img src="img/steps/s07/s07-p38-myscene.webp" alt="แผงรีจิสเตอร์ PLC ใน Scene แท็บ ค่าตั้ง ค่าวัด สถานะ สวิตช์" style="height:260px;width:auto;border-radius:6px">

---

<!-- dense-ok: หน้าคลิปสร้างจาก tools/add_clips.py การ์ดหัวข้อ 4 ใบชุดเดียว -->
<!-- clip:begin -->
## คลิปประจำสัปดาห์ที่ 7: คลิปความรู้

<div class="clip"><b>โค้ชสุ่มให้คุณ 1 หัวข้อจากการ์ดข้างล่าง</b> ทำคลิป ยาวไม่เกิน 2:00 นาที · แนะนำแนวตั้ง 9:16 (แนวนอนก็ได้) อธิบายให้เพื่อนเข้าใจ แล้วส่งที่ space.bentoedge.com ส่งก่อนคาบ 8 หัวข้อหนึ่งมีคนได้ 3–4 คนรวมคุณ จึงต้องยกตัวอย่างจากหน้างานของตัวเอง คลิปจะได้ไม่ซ้ำกัน</div>

<div class="cards clipcards anim-in">
<div class="card" style="background:#124e78"><b>a1 Modbus TCP: บอร์ดถาม PLC ตอบ ทีละคู่</b>ใครเป็น client ใครเป็น server ทำไม PLC ตัดสินใจเองได้แม้ไม่มีจอ และพอร์ต Modbus ที่แผงต่อบอร์ดของ Scene แสดงคืออะไร<span class="where">อ่านที่ สไลด์ "ทวนจากคาบ 1: รีจิสเตอร์สี่ชนิดของ Modbus" (ข้อความ "ถามหนึ่ง ตอบหนึ่ง" อยู่บรรทัดแรกของหน้า) และ <code>modbus-tank-pump</code></span></div>
<div class="card" style="background:#6a1b9a"><b>a2 รีจิสเตอร์สี่ชนิด</b>Coil, Discrete input, Input register และ Holding register ต่างกันอย่างไร ชนิดไหนอ่านอย่างเดียว ชนิดไหนเขียนได้ และใช้รหัสฟังก์ชันอะไร<span class="where">อ่านที่ สไลด์ "รีจิสเตอร์สี่ชนิดของ Modbus" และ <code>modbus-register-browser</code></span></div>
<div class="card" style="background:#00695c"><b>a3 ค่าดิบกับหน่วย</b>ทำไม PLC เก็บ 599 แทน 59.9 % แปลงกลับอย่างไร และทำไมที่อยู่ของรีจิสเตอร์เริ่มนับจาก 0<span class="where">อ่านที่ สไลด์ "ค่าดิบกับหน่วย และที่อยู่เริ่มจาก 0" และตาราง REGISTERS ใน <code>modbus-tank-pump</code></span></div>
<div class="card" style="background:#bf360c"><b>a4 ค่าไม่สด จอต้องบอก</b>จอรู้ได้อย่างไรว่า PLC หรือ Eva Kit เงียบไป ทำไมต้องขึ้นว่าข้อมูลขาดแทนการค้างเลขเดิม และคำรับทราบบอกอะไรกับคนภาคสนาม<span class="where">อ่านที่ สไลด์ "ค่าไม่สด จอต้องบอก" กับ "ทุกคำสั่งต้องมีคำยืนยัน" และกิจกรรม 4 ในใบงาน</span></div>
</div>

<div class="tip"><b>เล่า 3 เรื่อง</b> ① มันคืออะไร ② มีประโยชน์อย่างไร ③ เทคนิคง่าย ๆ ที่ช่วยให้เข้าใจ เช่น เปรียบเทียบกับของใกล้ตัว<br>ห้ามมีรหัส Wi-Fi รหัสผ่าน หรือข้อมูลส่วนตัวของคนอื่น <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/clips/README_th.md" target="_blank">อ่านกติกาเต็ม</a></div>

<!-- nopic-ok: reference page: weekly clip topics generated by tools/add_clips.py, links to earlier slides -->

---

<!-- clip:end -->

## ติดขัด? 6 อาการที่เจอบ่อย (1/3)
| อาการ | ลองทำ |
|---|---|
| จอ Modbus ขึ้น "PLC ไม่ตอบ: เปิด Modbus ใน Scene แล้วหรือยัง" | ทำขั้น 1–5 หน้า "เพิ่มเติม A: ต่อ Scene เปิด Modbus ให้ reTerminal" (ช่อง ระบบ เป็นระบบที่อ่าน, สวิตช์ เปิดเซิร์ฟเวอร์ Modbus ของระบบนี้, IP ของ reTerminal อยู่ใน เครื่องที่เชื่อมต่อได้) และตรวจ `PLC_PORT` ตรงกับช่อง Modbus TCP บนแผงต่อบอร์ด (ไม่ใช่ 502) ไม่รู้ IP ดูขั้น 6 หน้าเดียวกัน |
| "PLC ตอบผิดพลาด code 2" | อ่านหรือเขียนช่องที่ PLC ไม่มี ตรวจ address ใน `REGISTERS` (นับจาก 0) |

<img src="img/steps/s07/s07-p40a-modbus-access.webp" alt="แผงต่อบอร์ดของ Scene ขั้น 1 ถึง 3 เลือกระบบ เปิดสวิตช์ Modbus และเพิ่มที่อยู่" style="height:250px;width:auto;border-radius:6px">

---

## ติดขัด? 6 อาการที่เจอบ่อย (2/3)

| อาการ | ลองทำ |
|---|---|
| Eva ขึ้น "ยังไม่ต่อ Wi-Fi" | แตะการ์ด Wi-Fi Setting บนจอ Eva ไม่ต้องใส่ชื่อวงหรือรหัสในโค้ด |
| reTerminal LIVE แต่ตัวเลขไม่ขยับ | `DESK` สองไฟล์ไม่ตรงกัน หรือสองไฟล์ใช้คนละบัญชี (คนละพื้นที่ topic) |
| สองโปรแกรมผลัดกันหลุด | client id ซ้ำกันในบัญชีเดียว ตรวจ `DESK` (broker เติมชื่อผู้ใช้หน้า client id ให้ จึงไม่ชนกับเพื่อน) |

<div class="dots">

① `DESK` ในไฟล์ Eva → เลขโต๊ะต่อท้ายชื่ออุปกรณ์ที่จอ Eva ขึ้น (eva-00) (ภาพ ①)
② `DESK` ในไฟล์ reTerminal → ต้องเลขเดียวกัน จอจึงขึ้น "รับค่าจาก eva-00 อยู่" (ภาพ ②)

</div>

<img src="img/steps/s07/s07-p40b-desk.webp" alt="ซ้าย: จอ Eva ชื่ออุปกรณ์ eva-00 เลข 1 ขวา: จอ reTerminal บรรทัด รับค่าจาก eva-00 อยู่ เลข 2" style="height:200px;width:auto;border-radius:6px">

---

## ติดขัด? 6 อาการที่เจอบ่อย (3/3)

| อาการ | ลองทำ |
|---|---|
| อยากใช้ MQTTs กับ reTerminal | ตอนนี้ทำไม่ได้ โมดูล `mqtt` ไม่มี TLS ใช้พอร์ต `1884` (ใช้เฉพาะรหัสห้องเรียน) ส่วน Eva Kit ใช้ TLS พอร์ต `8886` ได้ |
| แป้นพิมพ์ reTerminal พิมพ์ชื่อผู้ใช้ไม่ได้ | พิมพ์ตัวเลขและแถว q-p, a-l ไม่ได้ ใส่ `CLASS_USER` กับ `CLASS_PASSWORD` ในไฟล์ (ห้าม commit ห้ามแชร์ ลบเมื่อเลิกคลาส) |
| Eva ขึ้น "รหัสผิดหรือไม่มีสิทธิ์ รันใหม่" | ตรวจชื่อผู้ใช้ (พิมพ์เล็ก) กับรหัสที่ /me แล้ว Program to Device ใหม่ อย่าลองรหัสวนซ้ำ ๆ |

<div class="no">ส่ง JSON แล้วจอไม่อ่าน: ข้อความเกิน 255 ไบต์ถูกตัด ใช้ชื่อคีย์สั้น ๆ<br>บอร์ดค้างตอนต่อ: ไฟล์ลองใหม่เองทุก 10 วินาที</div>

<img src="img/steps/s07/s07-p41-topic.webp" alt="ภาพประกอบแทน: ภาพจริงของจอ Eva ส่วนล่าง หัวข้อ topic และตัวนับ ส่งแล้ว 16 ครั้ง ใช้แสดงว่าจอ Eva ส่งค่าอยู่ ไม่ใช่หน้าจอของอาการในตาราง" style="height:150px;width:auto;border-radius:6px">

---

## การบ้าน

<div class="hw">
<div>
<!-- video:txi2p5_OjKU -->
<iframe src="https://www.youtube.com/embed/txi2p5_OjKU" title="What is Modbus and How does it Work?" loading="lazy" frameborder="0" allowfullscreen></iframe>
<p><b>What is Modbus and How does it Work?</b> ช่อง RealPars ราว 9 นาที<br><a href="https://www.youtube.com/watch?v=txi2p5_OjKU" target="_blank" rel="noopener">youtube.com/watch?v=txi2p5_OjKU</a></p>
<p><b>ดูแล้วตอบ:</b> ใน Modbus TCP ของเรา reTerminal อยู่ฝั่งไหน และ PLC อยู่ฝั่งไหน</p>
<!-- /video:txi2p5_OjKU -->
</div>
<div>
<!-- video:8FYFai21JPA -->
<iframe src="https://www.youtube.com/embed/8FYFai21JPA" title="Modbus Data structure" loading="lazy" frameborder="0" allowfullscreen></iframe>
<p><b>Modbus Data structure</b> ช่อง RealTimeAutomation ราว 10 นาที<br><a href="https://www.youtube.com/watch?v=8FYFai21JPA" target="_blank" rel="noopener">youtube.com/watch?v=8FYFai21JPA</a></p>
<p><b>ดูแล้วตอบ:</b> ถ้าจะอ่านระดับน้ำในถัง และสั่งเปิดปั๊ม เราใช้ตารางไหนสำหรับแต่ละงาน</p>
<!-- /video:8FYFai21JPA -->
</div>
<div>
<!-- video:kXxFv9N8ZB4 -->
<iframe src="https://www.youtube.com/embed/kXxFv9N8ZB4" title="สอน MODBUS แบบคลิปเดียวจบ | Understand MODBUS in one video" loading="lazy" frameborder="0" allowfullscreen></iframe>
<p><b>สอน MODBUS แบบคลิปเดียวจบ | Understand MODBUS in one video</b> ช่อง Factonation ราว 11 นาที<br><a href="https://www.youtube.com/watch?v=kXxFv9N8ZB4" target="_blank" rel="noopener">youtube.com/watch?v=kXxFv9N8ZB4</a></p>
<p><b>ดูแล้วตอบ:</b> เล่าให้เพื่อนฟังใน 3 ประโยคว่า Modbus ถามตอบกันอย่างไร โดยใช้ reTerminal กับ PLC ในหน้างานเราเป็นตัวอย่าง</p>
<!-- /video:kXxFv9N8ZB4 -->
</div>
</div>

<div class="clip"><b>คลิปประจำสัปดาห์:</b> ทำคลิปตามหัวข้อที่โค้ชสุ่มให้จากหน้า "คลิปประจำสัปดาห์ที่ 7: คลิปความรู้" ส่งที่ space.bentoedge.com ก่อนคาบ 8</div>

<div class="goal"><b>ก่อนคาบ 8</b> แผนที่ข้อมูลใน <code>dt-2-define_th.md</code> เก็บคู่ไฟล์ที่แก้แล้ว และไฟล์ .zip ของจอคาบ 6 ไว้ใกล้มือ</div>

<!-- nopic-ok: homework page: three video links and the weekly clip task -->

---

## สรุปท้ายคาบ (5 นาที)

<div class="cols">
<div>

> s07 | กิจกรรม _ | มั่นใจ _/5 | ติด: ___ | ต่อไป: ___

**กฎหนึ่งบรรทัดของวันนี้**

<ul class="anim-in">
<li><b>PLC ตัดสินใจ</b> บอร์ดตั้งค่าและเฝ้าดู</li>
<li>Modbus <b>ถาม 1 ตอบ 1</b> PLC ไม่พูดก่อน</li>
<li>สี่ตาราง <b>นับจาก 0</b> ทุกตาราง</li>
<li>ค่าดิบ <b>แปลงหน่วยที่บอร์ด</b></li>
<li>สั่งเครื่องจริง <b>ถามคนก่อน อ่านกลับหลังสั่ง</b></li>
<li>เงียบ <b>ไม่ใช่</b> สำเร็จ ค่าไม่สด <b>จอต้องบอก</b></li>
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

**นัดคุย 15 นาที** เรื่องทุนและแล็บ ลงชื่อในตารางนัดที่โค้ชเปิดไว้ ภายในคาบ 8

</div>

</div>
</div>

<img src="img/steps/s07/s07-p43-line.webp" alt="ภาพประกอบแทน: จอสายการผลิตตัวอย่าง modbus-line-overview ที่รันใน Emulator แสดงค่าที่อ่านจาก PLC (หน้านี้เป็นสรุปท้ายคาบ ไม่มีหน้าจอของตัวเอง)" style="height:200px;width:auto;border-radius:6px">

---

<!-- _class: sec -->

# เจอกันคาบ 8

<div class="lead">คาบหน้า: งานรวมกลางคอร์ส เอา Eva Kit + reTerminal + เครื่องสถานะ มาประกอบเป็น IoT App ตัวแรกของเรา</div>

<!-- nopic-ok: closing divider -->
