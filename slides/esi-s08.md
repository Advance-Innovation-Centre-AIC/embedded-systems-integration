---
marp: true
theme: default
paginate: true
transition: fade
header: "[หน้าหลักคอร์ส](../index.html#s08)"
title: "คาบที่ 8 งานรวมใหญ่ IoT App ตัวแรกของฉัน: Embedded Systems Integration"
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

![bg right:44% vertical contain](img/ex/tiny-tank.webp)
![bg contain](img/guide/hmi-farm-3level-reterminal.webp)

# คาบ 08 งานรวมใหญ่ปิดช่วงที่ 1

## IoT App ตัวแรกของฉัน: Eva Kit + reTerminal

> **ทุกบรรทัดที่ส่ง ต้องอธิบายได้และแก้ได้ต่อหน้าโค้ช**

Embedded Systems Integration · คาบ 8 / 15

---

## วันนี้เราจะได้อะไร

<div class="tiles anim-in" style="grid-template-columns:repeat(3,1fr);gap:8px">
<div class="tile" style="display:flex;gap:8px"><img src="img/ex/aiot-s01-12-every-sense-at-once.webp" alt="จอ Eva Kit อ่านทุกเซนเซอร์ในคำสั่งเดียว" style="width:150px;height:auto;flex:none;object-fit:contain;background:#0d1117;align-self:flex-start"><div><b class="t">กิจกรรม 1 คิดไอเดีย 8 แบบ แล้วเลือกหนึ่ง</b><code>aiot-s01-12-every-sense-at-once</code> (ดูว่า Eva วัดอะไรได้)<br><b>ใช้จริง:</b> ทีมผลิตภัณฑ์คัดไอเดียก่อนลงทุนสร้างจริง</div></div>
<div class="tile" style="display:flex;gap:8px"><img src="img/ex/aiot-s10-08-real-sensor-leaves-the-board.webp" alt="จอ Eva Kit ค่าจริงจากโต๊ะนี้ออกไปหาคนอื่น" style="width:150px;height:auto;flex:none;object-fit:contain;background:#0d1117;align-self:flex-start"><div><b class="t">กิจกรรม 2 ส่งค่าจริงของ Eva ขึ้น broker</b><code>aiot-s10-08-real-sensor-leaves-the-board</code><br><b>ใช้จริง:</b> ค่าจากเซนเซอร์หน้างานขึ้นระบบกลางให้คนที่อยู่ไกลเห็น (วันนี้ลูกบิดแทนค่าที่ Eva ไม่มี)</div></div>
<div class="tile" style="display:flex;gap:8px"><img src="img/course/s06-ret-live.webp" alt="จอ reTerminal ค่าจาก eva-00 ป้าย LIVE วงโค้ง 50 เปอร์เซ็นต์" style="width:150px;height:auto;flex:none;object-fit:contain;background:#0d1117;align-self:flex-start"><div><b class="t">กิจกรรม 3 ต่อจอรับค่า เปลี่ยนเป็นคำของหน้างาน</b><code>reterminal_panel.py</code> (แบบจาก <code>tiny-tank</code>)<br><b>ใช้จริง:</b> คนเฝ้าถังมองจอครั้งเดียวรู้ว่าต้องไปเปิดปั๊มไหม · reTerminal โค้ชสาธิต เรารันบน Emulator</div></div>
<div class="tile" style="display:flex;gap:8px"><img src="img/guide/ide_first-project_shots_studio-s9.webp" alt="HMI Studio เขียนโค้ดแล้วรันจอใน Emulator" style="width:150px;height:auto;flex:none;object-fit:contain;background:#0d1117;align-self:flex-start"><div><b class="t">กิจกรรม 4 ออกแบบจอใน HMI Studio</b>ไฟล์ของกิจกรรม 3<br><b>ใช้จริง:</b> ช่างปรับคำและสีจอให้ตรงหน้างาน โดยไม่ต้องจัดตำแหน่งเอง</div></div>
<div class="tile" style="background:#fff8e1;border-color:#ffe082"><b class="t">งานรวม สาธิตครบสาย 3 นาที</b><code>eva_field_node.py</code> + <code>reterminal_panel.py</code><br><b>ใช้จริง:</b> รายงานก่อนส่งมอบว่าค่าถึงจอ เตือนเมื่อข้ามเกณฑ์ และคนหน้างานรับทราบกลับถึงอุปกรณ์</div>
<div class="tile" style="display:flex;gap:8px"><img src="img/ex/tiny-tank.webp" alt="จอถังน้ำ วงโค้งระดับน้ำ ปุ่ม และป้ายสถานะ" style="width:150px;height:auto;flex:none;object-fit:contain;background:#0d1117;align-self:flex-start"><div><b class="t">สนามของฉัน ให้ Scene ตรวจงานของเรา</b>Scene <code>first_fill</code> (<code>tiny-tank</code>) · <code>auto_fill</code> (<code>modbus-tank-pump</code> ดูใน Emulator เท่านั้น ไม่มีขา Eva)<br><b>ใช้จริง:</b> ทดสอบกับหน้างานจำลองก่อนไปติดตั้งจริง · ผล <code>auto_fill</code> ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 โดยตัวอย่างคือ <code>hmi-farm-scene-mid</code> ไม่ใช่ <code>modbus-tank-pump</code> · ผล <code>first_fill</code> โค้ชเฉลยบนจอ</div></div>
</div>

<div class="timeline">
<div style="flex:15;background:#546e7a"><b>0:00</b>คลิปเพื่อน</div>
<div style="flex:10;background:#37474f"><b>0:15</b>กติกา</div>
<div style="flex:20;background:#f9a825"><b>0:25</b>Ideate<br>กิจกรรม 1</div>
<div style="flex:75;background:#1e88e5"><b>0:45</b>สปรินต์สร้าง<br>กิจกรรม 2 → 3 → 4</div>
<div style="flex:52;background:#c62828"><b>2:00</b>รอบสาธิต<br>งานรวม</div>
<div style="flex:8;background:#37474f"><b>2:52</b>สรุป</div>
</div>

<div class="credit">ภาพจาก BENTO Emulator · ขั้นที่ใช้ reTerminal โค้ชสาธิต มีภาพสำรอง ทุกคนทำบน Emulator ได้ · ใบงาน sessions/s08-boss-first-iot-app/README.md</div>

---

## เริ่มตรงไหนดี เลือกประตูที่ถนัด

<div class="trio anim-in">
<figure><img src="img/ex/aiot-s10-08-real-sensor-leaves-the-board.webp" alt="จอ Eva Kit ส่งค่าจริงออกไป"><figcaption style="font-size:.8em"><b>ลงมือก่อน</b> เปิดคู่ไฟล์ของคาบ 7 ที่รันได้แล้ว แล้วแก้ทีละจุด</figcaption></figure>
<figure><img src="img/ex/aiot-s12-01-state-machine.webp" alt="จอสามสถานะกับเส้นแบ่ง OK WARN ALERT"><figcaption style="font-size:.8em"><b>อ่านหลักก่อน</b> อ่านหน้า "เครื่องสถานะ" หน้าเดียว แล้วค่อยเริ่มกิจกรรม 1</figcaption></figure>
<figure><img src="img/ex/tiny-tank.webp" alt="จอถัง T-1 กับปั๊ม P-1"><figcaption style="font-size:.8em"><b>ดูตัวอย่างก่อน</b> ดูจอนี้ แล้วบอกตัวเองว่ามันตอบคำถามอะไรให้คนหน้างาน</figcaption></figure>
</div>

<div class="tip">ถ้าใช้เครื่องมือ AI ช่วยเขียน: ก่อนส่ง ชี้ให้เพื่อนดูได้ว่า 3 บรรทัดสำคัญทำอะไร · วันนี้โค้ชจะขอให้ชี้จริง ถ้าอธิบายไม่ได้ เกณฑ์ข้อ 4 ได้ 0</div>

<div class="no">ติดแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย</div>

---

## ทำไมต้องมีงานรวมปิดช่วงที่ 1: คะแนนอยู่ที่การอธิบาย

<div class="fig">
<svg viewBox="0 0 1100 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:330px" role="img" aria-label="เกณฑ์ 20 คะแนน ห้าข้อ ข้อละ 4 คะแนน ข้อ 4 อธิบายโค้ดและข้อ 5 แก้สดรวม 8 คะแนน">
<g font-size="18" fill="#37474f">
<text x="20" y="46">1 ทำงานครบสาย</text><text x="20" y="102">2 ตอบโจทย์คนหน้างาน</text><text x="20" y="158">3 จอ Studio · ซื่อสัตย์ · ปลอดภัย</text>
<text x="20" y="214" font-weight="700" fill="#c62828">4 อธิบายโค้ดได้</text><text x="20" y="270" font-weight="700" fill="#c62828">5 แก้สดได้</text>
</g>
<g transform="translate(330 24)"><g><animateTransform attributeName="transform" type="scale" dur="6s" repeatCount="indefinite" values="0 1;1 1;1 1" keyTimes="0;0.15;1"/><rect width="400" height="30" rx="6" fill="#90a4ae"/></g></g>
<g transform="translate(330 80)"><g><animateTransform attributeName="transform" type="scale" dur="6s" repeatCount="indefinite" values="0 1;0 1;1 1;1 1" keyTimes="0;0.1;0.25;1"/><rect width="400" height="30" rx="6" fill="#90a4ae"/></g></g>
<g transform="translate(330 136)"><g><animateTransform attributeName="transform" type="scale" dur="6s" repeatCount="indefinite" values="0 1;0 1;1 1;1 1" keyTimes="0;0.2;0.35;1"/><rect width="400" height="30" rx="6" fill="#90a4ae"/></g></g>
<g transform="translate(330 192)"><g><animateTransform attributeName="transform" type="scale" dur="6s" repeatCount="indefinite" values="0 1;0 1;1 1;1 1" keyTimes="0;0.3;0.45;1"/><rect width="400" height="30" rx="6" fill="#e53935"/></g></g>
<g transform="translate(330 248)"><g><animateTransform attributeName="transform" type="scale" dur="6s" repeatCount="indefinite" values="0 1;0 1;1 1;1 1" keyTimes="0;0.4;0.55;1"/><rect width="400" height="30" rx="6" fill="#e53935"/></g></g>
<g font-size="18" font-weight="700" fill="#37474f"><text x="745" y="46">4</text><text x="745" y="102">4</text><text x="745" y="158">4</text><text x="745" y="214" fill="#c62828">4</text><text x="745" y="270" fill="#c62828">4</text></g>
<g opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.6;0.61;1"/>
<path d="M780 190 h20 v90 h-20" fill="none" stroke="#c62828" stroke-width="4"/>
<text x="815" y="232" font-size="26" font-weight="700" fill="#c62828">8 / 20</text>
<text x="815" y="262" font-size="17" fill="#37474f">มากกว่าข้อ 1 ที่ดูแค่ว่าระบบทำงาน</text>
</g>
<text x="20" y="318" font-size="16" fill="#546e7a">ผ่านงานรวมใหญ่ ≥ 12 / 20 · คิดเป็น 15% ของคะแนนรวม</text>
</svg>
</div>

<div class="goal">ทำให้เล็กพอที่จะเสร็จวันนี้: Eva ส่ง <b>ค่าเดียว</b> ขึ้นจอ reTerminal จอเดียว แล้วแตะรับทราบกลับได้</div>

---

## IoT App ตัวแรก: ครบสาย 4 ขั้นที่โค้ชจะดู

<div class="fig">
<svg viewBox="0 0 1100 400" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:400px" role="img" aria-label="สาธิตสี่ขั้น ค่าขยับตาม Eva ข้ามเกณฑ์แล้วเตือน ถอด Eva แล้วขึ้นข้อมูลขาด แตะรับทราบแล้ว Eva ได้รับ">
<g fill="none" stroke-width="4"><path d="M222 110 H448" stroke="#ffb74d" stroke-dasharray="9 7"/><path d="M652 110 H858" stroke="#ffb74d" stroke-dasharray="9 7"/><path d="M858 160 C 700 230 400 230 222 160" stroke="#ef6c00" stroke-width="2.5" stroke-dasharray="4 5"/></g>
<rect x="20" y="50" width="200" height="130" rx="16" fill="#e3f2fd" stroke="#1e88e5" stroke-width="4"/>
<text x="120" y="92" font-size="22" font-weight="700" fill="#1565c0" text-anchor="middle">Eva Kit</text>
<text x="120" y="120" font-size="14" font-family="monospace" fill="#37474f" text-anchor="middle">bento-esi-eva-07</text>
<g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.5;0.501;0.75;0.751;1"/><path d="M50 60 l140 110 M190 60 l-140 110" stroke="#c62828" stroke-width="8"/></g>
<g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.9;0.901;1"/><rect x="34" y="136" width="172" height="34" rx="8" fill="#2e7d32"/><text x="120" y="159" font-size="15" font-weight="700" fill="#fff" text-anchor="middle">รับทราบแล้ว #1</text></g>
<rect x="450" y="60" width="200" height="100" rx="16" fill="#ede7f6" stroke="#5e35b1" stroke-width="4"/>
<text x="550" y="104" font-size="16" font-weight="700" fill="#4527a0" text-anchor="middle">broker.bentoedge.com</text>
<text x="550" y="130" font-size="15" fill="#37474f" text-anchor="middle">:8886 TLS</text>
<rect x="860" y="30" width="220" height="190" rx="16" fill="#1b232c" stroke="#00897b" stroke-width="4"/>
<text x="880" y="60" font-size="15" fill="#90a4ae">ระดับน้ำบ่อ 2</text>
<g><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="1;1;0;0;1;1" keyTimes="0;0.25;0.251;0.75;0.751;1"/><text x="880" y="122" font-size="48" font-weight="700" fill="#fff">62 %</text><text x="880" y="160" font-size="19" font-weight="700" fill="#3ddc84">ปกติ</text><rect x="1000" y="40" width="66" height="28" rx="6" fill="#3ddc84"/><text x="1033" y="60" font-size="15" font-weight="700" fill="#1b232c" text-anchor="middle">LIVE</text></g>
<g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.25;0.251;0.5;0.501;1"/><text x="880" y="122" font-size="48" font-weight="700" fill="#fff">88 %</text><text x="880" y="160" font-size="19" font-weight="700" fill="#ffb020">สูงเกิน ไปเปิดวาล์ว</text><rect x="1000" y="40" width="66" height="28" rx="6" fill="#3ddc84"/><text x="1033" y="60" font-size="15" font-weight="700" fill="#1b232c" text-anchor="middle">LIVE</text></g>
<g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.5;0.501;0.75;0.751;1"/><text x="880" y="122" font-size="48" font-weight="700" fill="#607d8b">-- %</text><text x="880" y="160" font-size="17" font-weight="700" fill="#ffb020">ข้อมูลขาด ไปดูที่หน้างาน</text><rect x="1000" y="40" width="66" height="28" rx="6" fill="#e53935"/><text x="1033" y="60" font-size="15" font-weight="700" fill="#fff" text-anchor="middle">ขาด</text></g>
<rect x="880" y="176" width="180" height="34" rx="8" fill="#1e88e5"/><text x="970" y="199" font-size="16" font-weight="700" fill="#fff" text-anchor="middle">รับทราบ</text>
<g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.78;0.781;0.82;0.821;1"/><circle cx="970" cy="193" r="22" fill="none" stroke="#ffd54f" stroke-width="6"/></g>
<g opacity="1"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="1;1;0;0;1;1" keyTimes="0;0.5;0.501;0.75;0.751;1"/>
<g><animateMotion dur="2s" repeatCount="indefinite" path="M222 110 H448"/><circle r="8" fill="#ef6c00"/></g>
<g><animateMotion dur="2s" repeatCount="indefinite" path="M652 110 H858"/><circle r="8" fill="#ef6c00"/></g>
</g>
<g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.82;0.821;0.9;0.901;1"/><animateMotion dur="16s" repeatCount="indefinite" path="M858 160 C 700 230 400 230 222 160" keyPoints="0;0;1;1" keyTimes="0;0.82;0.9;1" calcMode="linear"/><rect x="-30" y="-13" width="60" height="26" rx="5" fill="#ef6c00"/><text y="5" font-size="12" font-weight="700" fill="#fff" text-anchor="middle">ack 1</text></g>
<g font-size="17">
<rect x="20" y="262" width="250" height="120" rx="12" fill="#f4f8fc" stroke="#cfd8dc" stroke-width="2"/><g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;1;1;0;0" keyTimes="0;0.001;0.25;0.251;1"/><rect x="20" y="262" width="250" height="120" rx="12" fill="#e3f2fd" stroke="#1e88e5" stroke-width="4"/></g>
<text x="40" y="300" font-weight="700" fill="#1565c0">① ค่าขยับตาม Eva</text><text x="40" y="330" font-size="15" fill="#37474f">หมุนลูกบิดแล้วจอเปลี่ยน</text><text x="40" y="356" font-size="15" fill="#37474f">ป้าย LIVE</text>
<rect x="290" y="262" width="250" height="120" rx="12" fill="#f4f8fc" stroke="#cfd8dc" stroke-width="2"/><g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.25;0.251;0.5;0.501;1"/><rect x="290" y="262" width="250" height="120" rx="12" fill="#fff8e1" stroke="#f9a825" stroke-width="4"/></g>
<text x="310" y="300" font-weight="700" fill="#e65100">② ข้ามเกณฑ์ เตือน</text><text x="310" y="330" font-size="15" fill="#37474f">คำบอกต้องทำอะไร</text><text x="310" y="356" font-size="15" fill="#37474f">ใช้คำของหน้างาน</text>
<rect x="560" y="262" width="250" height="120" rx="12" fill="#f4f8fc" stroke="#cfd8dc" stroke-width="2"/><g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.5;0.501;0.75;0.751;1"/><rect x="560" y="262" width="250" height="120" rx="12" fill="#ffebee" stroke="#c62828" stroke-width="4"/></g>
<text x="580" y="300" font-weight="700" fill="#c62828">③ ถอด Eva = ขาด</text><text x="580" y="330" font-size="15" fill="#37474f">ไม่ค้างค่าเก่า</text><text x="580" y="356" font-size="15" fill="#37474f">ภายใน STALE_MS</text>
<rect x="830" y="262" width="250" height="120" rx="12" fill="#f4f8fc" stroke="#cfd8dc" stroke-width="2"/><g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.75;0.751;1"/><rect x="830" y="262" width="250" height="120" rx="12" fill="#e8f5e9" stroke="#2e7d32" stroke-width="4"/></g>
<text x="850" y="300" font-weight="700" fill="#2e7d32">④ รับทราบกลับ</text><text x="850" y="330" font-size="15" fill="#37474f">แตะจอหรือ F1</text><text x="850" y="356" font-size="15" fill="#37474f">Eva ขึ้น #n ไฟติด</text>
</g>
</svg>
</div>

โค้ชจะดูสี่ขั้นนี้ตามลำดับ หมุนลูกบิดแล้วค่าขยับ ข้ามเกณฑ์แล้วเตือน ถอด Eva แล้วขึ้นข้อมูลขาด และแตะรับทราบแล้ว Eva ได้รับ

**ถ้า reTerminal ไม่พร้อม** โค้ชสาธิตสี่ขั้นนี้ให้ดู ภาพสำรองอยู่หน้ากิจกรรม 3 และเราดูจอเดียวกันบน Emulator (ป้าย SIM ค่าจำลองเดินเอง)

<div class="credit">ทุกขั้นมาจากคู่ไฟล์คาบ 7 · เกณฑ์ข้อ 1 "ทำงานครบสาย" ได้เต็มเมื่อครบทั้ง 4</div>

---

## หกคาบที่ผ่านมา ในภาพเดียว

<div class="trio" style="grid-template-columns:repeat(3,1fr);gap:10px 14px">
<figure><img src="img/ex/aiot-s01-07-ticks-and-beat.webp" alt="รอบเวลาของลูป" style="max-height:170px"><figcaption><b>คาบ 2</b> ลูปเดียว หลายงาน · <code>ticks_ms()</code></figcaption></figure>
<figure><img src="img/ex/aiot-s01-12-every-sense-at-once.webp" alt="อ่านทุกเซนเซอร์ในคำสั่งเดียว" style="max-height:170px"><figcaption><b>คาบ 3</b> วัด · <code>sensors.snapshot()</code></figcaption></figure>
<figure><img src="img/ex/hmi-ai-cough-monitor.webp" alt="เฝ้าฟังเสียงไอ มั่นใจ 65 เปอร์เซ็นต์" style="max-height:170px"><figcaption><b>คาบ 4</b> ตัดสิน · Edge AI ต้องกล้าบอก "ไม่แน่ใจ"</figcaption></figure>
<figure><img src="img/ex/aiot-s10-03-connect-and-publish.webp" alt="ป้ายสามขั้น WiFi broker publish" style="max-height:170px"><figcaption><b>คาบ 5</b> ส่ง · MQTT / MQTTs · นับของที่กลับมา</figcaption></figure>
<figure><img src="img/ex/hmi-elder-care-scene-basic.webp" alt="จอหน้างานบ้านพักผู้สูงอายุ" style="max-height:170px"><figcaption><b>คาบ 6</b> โชว์ · Python สั่ง LVGL วาด · HMI Studio</figcaption></figure>
<figure><img src="img/ex/modbus-tank-pump.webp" alt="จอสถานีสูบน้ำ Modbus" style="max-height:170px"><figcaption><b>คาบ 7</b> PLC ตัดสินใจ · ค่าไม่สด จอต้องบอก</figcaption></figure>
</div>

<div class="credit">ภาพจาก BENTO Emulator · ทบทวนด้วยคำถามข้อละหนึ่งประโยคท้ายใบงานคาบ 8</div>

---

<!-- _class: sec -->

<div class="when">0:15 – 0:25 · โค้ชอธิบายกติกา + ปูพื้น</div>

# ปูพื้นก่อนลงมือ: สองภาพที่ใช้ทั้งคาบ

<div class="anim-in">
<table class="prep" style="width:100%;table-layout:fixed;border-collapse:collapse;font-size:.78em;line-height:1.3;color:#fff">
<thead><tr><th style="width:17%">ภาพ</th><th style="width:27%">โค้ชทำ (1 นาที)</th><th style="width:29%">ผู้เรียนลอง (3 นาที)</th><th style="width:27%">ได้อะไร</th></tr></thead>
<tbody>
<tr><td><b>1 เครื่องสถานะ</b></td><td>ชี้ภาพป้าย SIM → LIVE → ขาด ถามห้องว่า "ป้ายบนจอเราเป็นได้กี่สถานะพร้อมกัน"</td><td>เปิด <code>aiot-s12-01-state-machine</code> รัน ดูป้าย OK → WARN → ALERT แล้วสลับลำดับตรวจใน <code>level_of()</code> รันซ้ำ</td><td>เขียนเงื่อนไขเตือนหลายระดับให้ถูกลำดับ: ตรวจระดับเข้มสุดก่อน ไม่งั้นป้ายแดงไม่มีวันขึ้น</td></tr>
<tr><td><b>2 HUD ในเกม = HMI ของฉัน</b></td><td>ชี้จอ reTerminal ฟาร์มบ้านสวน ถามห้องว่า "ใน 3 วินาที เห็นอะไรก่อน" แล้วไล่สี่อย่างที่ต้องเห็น</td><td>เปิด <code>hmi-ai-machine-vibration</code> รัน มอง 3 วินาที หันหนี ตอบว่าปกติไหม ต้องทำอะไร แล้วชี้สี่อย่างบนจอ</td><td>วางป้ายสถานะ ตัวเลขใหญ่ คำบอก และปุ่มรับทราบบนจอของเรา ให้คนอ่านรู้เรื่องใน 3 วินาที</td></tr>
</tbody></table>
<p style="font-size:.8em;margin-top:.5em">รวมราว 8 นาที · วิดีโอ State Machines ดูเป็นการบ้าน</p>
</div>

---

## เครื่องสถานะ: จออยู่ในสถานะเดียวเสมอ

<div class="fig">
<svg viewBox="0 0 1100 380" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:380px" role="img" aria-label="ป้ายของจอหน้างานเป็นเครื่องสถานะ SIM ไป LIVE เมื่อได้ค่าแรก LIVE ไปขาดเมื่อค่าไม่มาเกิน STALE_MS ขาดกลับ LIVE เมื่อค่าใหม่มา">
<g fill="none" stroke="#90a4ae" stroke-width="4"><path d="M262 130 H432"/><path d="M652 120 H822"/><path d="M822 170 C 760 250 690 250 640 180"/></g>
<g fill="#90a4ae"><path d="M424 120 l16 10 l-16 10z"/><path d="M814 110 l16 10 l-16 10z"/><path d="M650 194 l-12 -16 l18 2z"/></g>
<g font-size="16" font-weight="700" fill="#37474f" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="5"><text x="347" y="112">ได้ค่าแรก</text><text x="744" y="96">ไม่มีค่าใหม่เกิน STALE_MS</text><text x="730" y="262">ค่าใหม่มา</text></g>
<g text-anchor="middle">
<circle cx="180" cy="130" r="80" fill="#fff8e1" stroke="#ffb020" stroke-width="5"/><text x="180" y="138" font-size="32" font-weight="700" fill="#b26a00">SIM</text><text x="180" y="166" font-size="14" fill="#37474f">ยังไม่มีค่าจริง</text>
<circle cx="545" cy="130" r="80" fill="#e8f5e9" stroke="#2e7d32" stroke-width="5"/><text x="545" y="138" font-size="32" font-weight="700" fill="#2e7d32">LIVE</text><text x="545" y="166" font-size="14" fill="#37474f">ค่าสด</text>
<circle cx="910" cy="130" r="80" fill="#ffebee" stroke="#c62828" stroke-width="5"/><text x="910" y="138" font-size="32" font-weight="700" fill="#c62828">ขาด</text><text x="910" y="166" font-size="14" fill="#37474f">-- % · ไปดูหน้างาน</text>
</g>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="1;1;0;0" keyTimes="0;0.24;0.25;1"/><circle cx="180" cy="130" r="94" fill="none" stroke="#ffb020" stroke-width="6" stroke-dasharray="10 8"/></g>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1;0;0;1;1" keyTimes="0;0.3;0.31;0.54;0.55;0.84;0.85;1"/><circle cx="545" cy="130" r="94" fill="none" stroke="#2e7d32" stroke-width="6" stroke-dasharray="10 8"/></g>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.6;0.61;0.79;0.8;1"/><circle cx="910" cy="130" r="94" fill="none" stroke="#c62828" stroke-width="6" stroke-dasharray="10 8"/></g>
<g opacity="0"><animateMotion dur="9s" repeatCount="indefinite" path="M262 130 H432" keyPoints="0;0;1;1" keyTimes="0;0.25;0.3;1" calcMode="linear"/><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.249;0.25;0.3;0.301;1"/><circle r="10" fill="#124e78"/></g>
<g opacity="0"><animateMotion dur="9s" repeatCount="indefinite" path="M652 120 H822" keyPoints="0;0;1;1" keyTimes="0;0.55;0.6;1" calcMode="linear"/><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.549;0.55;0.6;0.601;1"/><circle r="10" fill="#124e78"/></g>
<g opacity="0"><animateMotion dur="9s" repeatCount="indefinite" path="M822 170 C 760 250 690 250 640 180" keyPoints="0;0;1;1" keyTimes="0;0.8;0.85;1" calcMode="linear"/><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.799;0.8;0.85;0.851;1"/><circle r="10" fill="#124e78"/></g>
<g font-size="16" fill="#37474f">
<text x="20" y="310" font-weight="700">ที่อื่นก็ใช้หลักเดียวกัน</text>
<rect x="230" y="288" width="250" height="34" rx="17" fill="#eceff1"/><text x="355" y="311" text-anchor="middle">ไฟจราจร เขียว → เหลือง → แดง</text>
<rect x="495" y="288" width="270" height="34" rx="17" fill="#eceff1"/><text x="630" y="311" text-anchor="middle">เกม เริ่ม → เล่น → GAME OVER</text>
<rect x="780" y="288" width="300" height="34" rx="17" fill="#eceff1"/><text x="930" y="311" text-anchor="middle">โซนรถยก NORMAL → … → LOCKOUT</text>
<text x="20" y="360">เขียนเกณฑ์ไว้ที่เดียว ไล่จากเข้มที่สุดลงมา แล้วสั่งจอเฉพาะตอนสถานะเปลี่ยน</text>
</g>
</svg>
</div>

ป้ายมีได้ทีละสถานะเดียว SIM เปลี่ยนเป็น LIVE เมื่อได้ค่าแรก และเปลี่ยนเป็น ขาด เมื่อไม่มีค่าใหม่นานเกิน STALE_MS

<div class="credit">ป้าย SIM / LIVE / ขาด ของ <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s07-modbus-link/examples/reterminal_panel.py" target="_blank">reterminal_panel.py</a></div>

---

## ลองเล่น: สามสถานะกับเส้นแบ่ง

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-s12-01-state-machine.webp" alt="จอสามสถานะ ค่าที่วัด สถานะ OK เปลี่ยนสถานะ 4 ครั้ง กราฟพร้อมเส้น WARN และ ALERT"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=aiot-s12-01-state-machine" target="_blank">aiot-s12-01-state-machine</a></div>
</div>
<div>
<ol class="steps">
<li><span>คลิกลิงก์ <a href="https://ide.bentoedge.com/?example=aiot-s12-01-state-machine" target="_blank"><code>aiot-s12-01-state-machine</code></a> ให้ BENTO IDE เปิดตัวอย่างนี้</span></li>
<li><span>กด <b>Open in Python</b></span></li>
<li><span>กด <b>Run on Emulator</b></span></li>
<li><span>ดูป้ายสถานะตัวใหญ่เปลี่ยน OK → WARN → ALERT ตามเส้นส้มและเส้นแดง</span></li>
<li><span>เปิดลิ้นชัก Console ดูว่าบันทึกเฉพาะตอนสถานะเปลี่ยน</span></li>
<li><span>ใน <code>level_of()</code> สลับให้ตรวจ <code>WARN_LIMIT</code> ก่อน <code>ALERT_LIMIT</code></span></li>
<li><span>กด <b>Run on Emulator</b> อีกครั้ง</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จบชุดข้อมูลเปลี่ยนสถานะ 4 ครั้งจาก 15 รอบ · พอสลับลำดับ ป้ายไม่มีทางเป็น ALERT เลย จึงต้องไล่จากเข้มที่สุดลงมา</div>
</div>
</div>

---

## จอของเราทำแบบ HUD ในเกม สี่อย่างที่ต้องเห็นใน 3 วินาที

<div class="cols">
<div class="c55">
<div class="shot"><img src="img/guide/hmi-farm-3level-reterminal.webp" alt="จอ reTerminal ฟาร์มบ้านสวน อุณหภูมิ 30.8 องศาตัวใหญ่ ป้าย MQTT SIM PLC OK มุมขวาบน" style="max-height:380px"></div>
<div class="credit">ภาพจากคู่มือ BENTO Scene · จอฟาร์มบ้านสวนบน reTerminal</div>
</div>
<div>
<ol class="anim-in" style="font-size:.86em">
<li><b>ป้ายสถานะที่เดิม</b> SIM / LIVE / ขาด มุมเดิมทุกครั้ง</li>
<li><b>ตัวเลขสำคัญตัวใหญ่</b> พร้อมหน่วย</li>
<li><b>คำบอกว่าต้องทำอะไร</b> สีเด่นเฉพาะตอนผิดปกติ</li>
<li><b>"ค่าล่าสุดเมื่อ ... วินาทีก่อน"</b> และปุ่มรับทราบ</li>
</ol>
<div class="think">เกมตอบ "ตอนนี้ฉันเป็นยังไง" ในครึ่งวินาที จอของเราตอบ "ตอนนี้ปกติไหม ต้องทำอะไร" ใน 3 วินาที</div>
</div>
</div>

<div class="credit">ทดสอบ 3 วินาทีจากคาบ 6</div>

---

## ลองเล่น: หาสี่อย่างนั้นในจอจริง

<div class="play">
<div>
<div class="shot"><img src="img/ex/hmi-ai-machine-vibration.webp" alt="จอสุขภาพเครื่องจักรจากการสั่น สถานะปกติ ตัวเลข 0 เปอร์เซ็นต์ ปุ่มรับทราบ บรรทัดล่างตั้งค่า SCENE_IP ก่อน" style="max-height:400px"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=hmi-ai-machine-vibration" target="_blank">hmi-ai-machine-vibration</a> (ตัวอย่าง Eva Kit เท่านั้น)</div>
</div>
<div>
<ol class="steps">
<li><span>กด <b>Welcome</b> เลือก <b>PSoC Edge Eval Kit</b> แล้วกด ✕ ปิดหน้าต่าง<br>คลิกลิงก์ <a href="https://ide.bentoedge.com/?example=hmi-ai-machine-vibration" target="_blank"><code>hmi-ai-machine-vibration</code></a> ให้ IDE เปิดตัวอย่าง<br>กด <b>Open in Python</b><br>กด <b>Run on Emulator</b></span></li>
<li><span>มองจอ 3 วินาที แล้วหันหน้าหนี ตอบ: ปกติไหม ต้องทำอะไร</span></li>
<li><span>ชี้ 4 อย่าง: ป้ายสถานะ · ตัวเลขใหญ่ · คำบอก · ปุ่มรับทราบ</span></li>
<li><span>จดว่าจอของเราวันนี้จะวางสี่อย่างนี้ตรงไหน</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> คำ "ปกติ" คู่กับไฟเขียว · ตัวเลข % ตัวใหญ่ขวาบน · ปุ่ม <b>รับทราบ</b> · บรรทัดล่าง <b>ตั้งค่า SCENE_IP ก่อน</b> (ยังไม่ต่อ Scene จึงเป็นป้ายเหลือง) · ลิงก์ไม่เปิด ค้นชื่อตัวอย่างใน Example Explorer ของบอร์ด Eva</div>
</div>
</div>

---

<!-- _class: sec -->

<div class="when">0:25 – 0:45 · 20 นาที · กิจกรรม 1</div>

# Ideate: คิดหลายทาง แล้วเลือกหนึ่ง

<div class="lead">คิดให้เยอะก่อนตัดสิน ไอเดียแรกมักไม่ใช่ไอเดียที่ดีที่สุด</div>

<div class="flow"><b>อ่าน HMW<br>ข้อที่ชอบ</b><i>→</i><b>Crazy 8s<br>8 นาที</b><i>→</i><b>คัดเหลือ 3<br>ให้คะแนน</b><i>→</i><b>ประโยคเดียว<br>ของไอเดีย</b></div>

---

## Crazy 8s: แปดช่อง ช่องละ 1 นาที

<div class="cols">
<div class="c55">
<div class="fig">
<svg viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:340px" role="img" aria-label="กระดาษพับแปดช่อง ทีละช่อง ทุกช่องมี Eva วัดอะไร และจอบอกใคร">
<rect x="10" y="10" width="620" height="320" rx="10" fill="#fffdf5" stroke="#8d6e63" stroke-width="3"/>
<g stroke="#bcaaa4" stroke-width="2" stroke-dasharray="6 5"><path d="M165 10 V330 M320 10 V330 M475 10 V330 M10 170 H630"/></g>
<g font-size="15" fill="#5d4037">
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;1;1" keyTimes="0;0.02;1"/><text x="24" y="42" font-weight="700">1</text><text x="24" y="90">Eva: ลูกบิด</text><text x="24" y="118">จอ: คนเลี้ยงปลา</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.1;0.11;1"/><text x="179" y="42" font-weight="700">2</text><text x="179" y="90">Eva: แผ่นสัมผัส</text><text x="179" y="118">จอ: พยาบาลเวร</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.2;0.21;1"/><text x="334" y="42" font-weight="700">3</text><text x="334" y="90">Eva: การสั่น</text><text x="334" y="118">จอ: ช่างซ่อม</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.3;0.31;1"/><text x="489" y="42" font-weight="700">4</text><text x="489" y="90">Eva: เสียงไอ AI</text><text x="489" y="118">จอ: ญาติ</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.4;0.41;1"/><text x="24" y="202" font-weight="700">5</text><text x="24" y="250">Eva: ความเอียง</text><text x="24" y="278">จอ: หัวหน้ากะ</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.5;0.51;1"/><text x="179" y="202" font-weight="700">6</text><text x="179" y="250">Eva: แถบเลื่อน</text><text x="179" y="278">จอ: พนักงานร้าน</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.6;0.61;1"/><text x="334" y="202" font-weight="700">7</text><text x="334" y="250">Eva: ลูกบิด</text><text x="334" y="278">จอ: เจ้าของ</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.7;0.71;1"/><text x="489" y="202" font-weight="700">8</text><text x="489" y="250">Eva: ปุ่ม 2 ปุ่ม</text><text x="489" y="278">จอ: คนเวรดึก</text></g>
</g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.8;0.81;1"/><circle cx="397" cy="95" r="70" fill="none" stroke="#c62828" stroke-width="5"/></g>
</svg>
</div>
</div>
<div>
<ul class="anim-in" style="font-size:.86em">
<li>พับ A4 เป็น 8 ช่อง จับเวลา <b>ช่องละ 1 นาที</b></li>
<li>ทุกช่องต้องมี <b>"Eva วัดอะไร"</b> และ <b>"จอบอกใคร"</b></li>
<li>ติดที่ช่อง 3–4 เป็นเรื่องปกติ เปลี่ยนคนหน้างานแล้วคิดต่อ</li>
<li>วาดแย่ได้ ห้ามหยุดเขียน</li>
</ul>
</div>
</div>

<div class="credit">ใบงาน design-thinking/dt-3-ideate_th.md ขั้น Ideate</div>

---

<!-- video:yz4g87XapQ0 -->
## ดูวิดีโอ: Design Sprint Crazy 8s - Generate design ideas FAST

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/yz4g87XapQ0" title="Design Sprint Crazy 8s - Generate design ideas FAST" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>Design Sprint Crazy 8s - Generate design ideas FAST</b><br>ช่อง AJ&amp;Smart · ราว 2 นาที<br><a href="https://www.youtube.com/watch?v=yz4g87XapQ0" target="_blank" rel="noopener">youtube.com/watch?v=yz4g87XapQ0</a></p>
<p><b>ดูอะไร:</b> ดูจังหวะแปดช่องในแปดนาที ที่เน้นจำนวนไอเดียก่อนความสวย</p>
<p><b>ดูแล้วตอบ:</b> จากแปดไอเดียของเรา ข้อไหนใช้สิ่งที่ Eva Kit วัดได้จริง และตอบปัญหาผู้ใช้ได้ตรงที่สุด</p>
</div>
</div>

---

<!-- /video:yz4g87XapQ0 -->

## Eva Kit วัดอะไรได้จริง (ใช้คิดไอเดีย)

<div class="trio" style="grid-template-columns:repeat(3,1fr);gap:10px 14px">
<figure><img src="img/ex/aiot-s05-03-pot-setpoint-deadband.webp" alt="จอลูกบิดตั้งอุณหภูมิ" style="max-height:165px"><figcaption><b>ลูกบิด POTEN</b> <code>s["pot"]["percent"]</code> · ระดับน้ำ ความชื้น (เป็นค่า <b>แทน</b> ต้องบอกบนจอ)</figcaption></figure>
<figure><img src="img/ex/aiot-s05-01-capsense-dimmer.webp" alt="จอสไลเดอร์สัมผัส" style="max-height:165px"><figcaption><b>แผ่นสัมผัส</b> <code>["btn0"]</code> <code>["btn1"]</code> <code>["slider"]</code> · ปุ่มเรียก ยืนยัน นับ</figcaption></figure>
<figure><img src="img/ex/aiot-s06-02-imu-fall-detection.webp" alt="จอตรวจการล้ม" style="max-height:165px"><figcaption><b>IMU BMI270</b> <code>s["bmi270"]["ax"]</code> <code>["ay"]</code> <code>["az"]</code> · เอียง สั่น ล้ม</figcaption></figure>
<figure><img src="img/ex/hmi-ai-cough-monitor.webp" alt="จอเฝ้าฟังเสียงไอ" style="max-height:165px"><figcaption><b>ไมโครโฟน + Edge AI</b> ผลจากคาบ 4 · ส่งชื่อคลาสกับ % ไม่ส่งค่าดิบ</figcaption></figure>
<figure><img src="img/ex/aiot-s01-12-every-sense-at-once.webp" alt="จออ่านทุกเซนเซอร์ในคำสั่งเดียว" style="max-height:165px"><figcaption><b>ทุกอย่างในคำสั่งเดียว</b> <code>sensors.snapshot()</code> ค่าจากเวลาเดียวกัน</figcaption></figure>
<div class="no" style="font-size:.8em;align-self:center">Eva Kit <b>ไม่มีเซนเซอร์อุณหภูมิที่ Python อ่านได้</b> ไอเดียที่ต้องใช้อุณหภูมิ ก๊าซ หรือน้ำ ใช้ลูกบิดแทน แล้วจดเซนเซอร์จริงไว้ใน "ไว้ทีหลัง"</div>
</div>

<div class="credit">ภาพจาก BENTO Emulator</div>

---

## กิจกรรม 1 คิดไอเดีย 8 แบบ แล้วเลือกหนึ่ง

<div class="play">
<div>

| ไอเดีย | ช่วยผู้ใช้ (1–5) | ทันใน 7 คาบ (1–5) | ใช้ 4 ชิ้นครบ (1–5) | **ทันใน 75 นาทีวันนี้ (1–5)** | รวม |
|---|---|---|---|---|---|
| ก | | | | | |
| ข | | | | | |
| ค | | | | | |

<div class="goal">

**ประโยคเดียว:** "IoT App ของฉันช่วย **___ (ใคร)** ให้รู้ **___ (อะไร)** ทันที เมื่อ **___ (เหตุการณ์)**"

</div>

<div class="credit">ตัวอย่างดูแนว: ช่างซ่อมรู้ทันทีเมื่อเครื่องสั่นผิดปกติ · คนเลี้ยงปลารู้เมื่อน้ำในบ่อต่ำ · ผู้ดูแลรู้ว่าห้องไหนกดเรียก</div>

<div class="shot"><img src="img/ex/aiot-s01-12-every-sense-at-once.webp" alt="จออ่านทุกเซนเซอร์ของ Eva ในคำสั่งเดียว IMU CapSense ลูกบิด" style="max-height:95px"></div>
<div class="credit">ของที่ Eva วัดได้จริงในจอเดียว ใช้เติมช่อง "Eva วัดอะไร" · ภาพจาก BENTO Emulator</div>

</div>
<div>
<ol class="steps">
<li><span>เปิด <a href="https://ide.bentoedge.com/?example=aiot-s01-12-every-sense-at-once" target="_blank"><code>aiot-s01-12-every-sense-at-once</code></a> กด <b>Open in Python</b> แล้ว <b>Run on Emulator</b> ดูว่า Eva วัดอะไรได้</span></li>
<li><span>อ่านคำถาม HMW ข้อที่ชอบที่สุดจากขั้น Define</span></li>
<li><span>Crazy 8s ช่องละ 1 นาที ทุกช่องมี "Eva วัดอะไร" "จอบอกใคร"</span></li>
<li><span>คัดเหลือ 3 ให้คะแนนตามตาราง (เกณฑ์ข้อ 4 ของวันนี้: ทันใน 75 นาทีด้วยคู่ไฟล์คาบ 7)</span></li>
<li><span>เขียนประโยคเดียวของไอเดียที่เลือก</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ขั้น 1: จอเดียวแสดงค่าเซนเซอร์ของ Eva (IMU แผ่นสัมผัส ลูกบิด)<br><b>ผ่านเมื่อ</b> โค้ชเห็นกระดาษ 8 ช่อง ตารางคะแนน 3 ไอเดีย และประโยคเดียวที่ใช้ของที่ Eva วัดได้จริง</div>
</div>
</div>

<div class="tip">ติดช่อง 3–4: เปลี่ยนคนหน้างาน (เวรกลางคืน เจ้าของ ช่างซ่อม) หรือเล่าโจทย์ให้เพื่อนฟัง 30 วินาทีแล้วให้เพื่อนเสนอ 1 ไอเดีย</div>

---

<!-- _class: sec -->

<div class="when">0:45 – 2:00 · 75 นาที · กิจกรรม 2 → 3 → 4</div>

# สปรินต์สร้าง

<div class="lead">เริ่มจากคู่ไฟล์คาบ 7 ที่รันได้แล้ว แก้ทีละจุด ส่งลงบอร์ด ดูว่ายัง LIVE แล้วค่อยแก้ต่อ</div>

<div class="flow"><b>กิจกรรม 2<br>Eva ส่งค่าของฉัน</b><i>→</i><b>กิจกรรม 3<br>คำของหน้างาน</b><i>→</i><b>ยืดเส้น<br>5 นาที</b><i>→</i><b>กิจกรรม 4<br>จอจาก Studio</b><i>→</i><b>งานรวม<br>สาธิต 3 นาที</b></div>

<div class="budget"><span>broker <b>broker.bentoedge.com</b> : <b>8886</b> TLS</span><span>topic <b>bento/&lt;ชื่อผู้ใช้&gt;/…</b></span><span>Eva <b>bento-esi-eva-&lt;โต๊ะ&gt;</b></span><span>reTerminal <b>bento-esi-ret-&lt;โต๊ะ&gt;</b></span><span>ข้อความ <b>&lt; 255 ไบต์</b></span></div>

<div class="tip"><b>ก่อนเริ่ม:</b> ชื่อผู้ใช้ดูที่ <code>broker.bentoedge.com/me</code> (เข้าด้วยบัญชี Google ที่ผู้สอนลงทะเบียนไว้) รหัสผ่านใช้รหัสบนบัตร (ไม่ได้รับบัตร บัตรหาย หรือลืม กด ขอรหัสผ่าน MQTT ใหม่ ที่ /me) เก็บรหัสไว้กับตัว ไม่พิมพ์ลงไฟล์ (ยกเว้นตอนโค้ชส่งลง reTerminal จริงที่พิมพ์ตัวเลขบนจอไม่ได้ ใส่ <code>CLASS_USER</code> กับ <code>CLASS_PASSWORD</code> ในไฟล์ตามคาบ 7) ในไฟล์ต้องเป็น <code>USE_CLASS_BROKER = True</code> แล้วพิมพ์ชื่อผู้ใช้กับรหัสผ่านบนจอ Eva ทั้ง Eva และ reTerminal ใช้บัญชีเดียวกัน</div>

---

## กิจกรรม 2 ส่งค่าจริงของ Eva ขึ้น broker

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-s10-08-real-sensor-leaves-the-board.webp" alt="จอ Eva Kit ค่าจริงจากโต๊ะนี้ออกไปหาคนอื่น อุณหภูมิที่วัดได้ตอนนี้ ส่งออกไปแล้ว"></div>
<div class="credit">ภาพใกล้เคียงจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=aiot-s10-08-real-sensor-leaves-the-board" target="_blank">aiot-s10-08-real-sensor-leaves-the-board</a> ต้นแบบ API ของ <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s07-modbus-link/examples/eva_field_node.py" target="_blank"><code>eva_field_node.py</code></a> · ตัวอย่างใช้ลูกบิดแทนอุณหภูมิ เพราะ Eva ไม่มีเซนเซอร์อุณหภูมิ</div>
</div>
<div>
<p><b>ก่อนเริ่ม</b> Eva ต่อ BENTO IDE อยู่ (<b>Connect</b> เลือก <b>KitProg3</b> ตามคาบ 7) และตัวแก้ไขมี <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s07-modbus-link/examples/eva_field_node.py" target="_blank"><code>eva_field_node.py</code></a> ของคาบ 7 (เลขบรรทัดข้างล่างนับจากไฟล์ที่ยังไม่แก้)</p>
<ol class="steps">
<li><span>แก้ <code>read_field()</code> (บรรทัด 63–76) ให้คืนค่าที่ไอเดียต้องใช้ (ลูกบิด แผ่นสัมผัส IMU หรือผล Edge AI)</span></li>
<li><span>แก้คีย์ JSON ใน <code>send()</code> (บรรทัด 248–249) ให้สั้นและมีความหมาย รวมไม่เกิน 255 ไบต์</span></li>
<li><span>แก้ป้ายบรรทัด 157 และ 161 ให้บอกว่าวัดอะไร</span></li>
<li><span>กด <b>Program to Device</b></span></li>
<li><span>จอ Eva ขึ้นฟอร์ม <b>บัญชีโบรกเกอร์ห้องเรียน</b> พิมพ์ชื่อผู้ใช้จาก /me กับรหัสผ่านบนบัตร แล้วแตะ <b>เชื่อมต่อ</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ป้ายมุมจอ Eva เป็น <b>LIVE</b> · ค่าขยับตามลูกบิด · "ส่งแล้ว n ครั้ง" เดินขึ้นทุก 2 วินาที<br><b>ผ่านเมื่อ</b> ข้างบนครบ และอธิบายได้ว่า <code>read_field()</code> อ่านอะไร จากเซนเซอร์ไหน</div>
</div>
</div>

<div class="tip"><b>ถ้าบอร์ดไม่พร้อม:</b> เลือก <b>PSoC Edge Eval Kit</b> แล้วกด <b>Run on Emulator</b> หมุนลูกบิด POTEN ที่แผง HW ของ Emulator ตั้ง <code>USE_CLASS_BROKER = False</code> จอขึ้น <b>SIM</b> ไม่ส่งจริง · ① คีย์ของ <code>sensors.snapshot()</code> อยู่หน้า "Eva Kit วัดอะไรได้จริง" ② ผล AI: ดู <code>poll_ai()</code> ใน <a href="https://ide.bentoedge.com/?example=hmi-ai-machine-vibration" target="_blank"><code>hmi-ai-machine-vibration</code></a> ③ แก้แล้วพัง กลับไปไฟล์คาบ 7 ที่รันได้ แล้วแก้ทีละบรรทัด ④ ถ้าค่าที่คืนเปลี่ยนจำนวน แก้ <code>level, call = v</code> ในลูปหลัก (บรรทัด 276) ให้ตรงด้วย</div>

---

## หัวใจของโค้ด กิจกรรม 2: เปลี่ยนค่าที่อ่าน ไม่เปลี่ยนท่อ

<div class="cols">
<div>

```python
# eva_field_node.py (คาบ 7) จุดที่แก้
def read_field():
    try:
        s = sensors.snapshot()   # ① ค่าทุกตัวจากเวลาเดียวกัน
    except OSError:
        return None
    if "pot" not in s:
        return None
    level = int(s["pot"]["percent"])  # ② เปลี่ยนเป็นค่าของฉัน
    ...
payload = json.dumps({"dev": DEVICE, "n": L["n"] + 1,
                      "level": level, "call": call})  # ③
```

</div>
<div>

```python
# ถ้าไอเดียใช้ผล Edge AI (hmi-ai-machine-vibration)
r = edge_ai.result()
if not r or r["label"] is None or r["seq"] == S["rseq"]:
    return                      # ยังไม่มีผลใหม่
S["rseq"] = r["seq"]
# ส่งแค่ชื่อคลาสกับ % เช่น
# {"dev": "eva-07", "n": 5, "label": "cough", "pct": 87}
```

<div class="anim-in">
<p>① <code>snapshot()</code> ครั้งเดียวต่อรอบ</p>
<p>② ปัดทศนิยม ชื่อคีย์สั้น</p>
<p>③ ไม่ลบของเดิม เพิ่มทีละค่า แล้วดูว่ายัง LIVE</p>
</div>

</div>
</div>

<div class="credit">ตัวอย่าง Edge AI บน Eva โมเดลที่ไม่มากับเฟิร์มแวร์ติดตั้งจาก Local Edge AI Store · ความมั่นใจต่ำ จอบอก "ไม่แน่ใจ" (ทบทวนคาบ 4)</div>

---

## กิจกรรม 3 ต่อจอรับค่า แล้วเปลี่ยนเป็นคำของหน้างาน

<div class="play">
<div>
<div class="shot"><img src="img/course/s06-ret-live.webp" alt="จอ reTerminal ค่าจาก eva-00 ป้าย LIVE วงโค้ง 50 เปอร์เซ็นต์ ปุ่มรับทราบ" style="max-height:120px"> <img src="img/course/s06-ret-stale-plain.webp" alt="จอ reTerminal ป้ายขาด ข้อความข้อมูลขาด ไปดูที่หน้างาน" style="max-height:120px"></div>
<div class="credit">ภาพสำรองจาก BENTO Emulator: LIVE (ซ้าย) ขาด (ขวา) ของ <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s07-modbus-link/examples/reterminal_panel.py" target="_blank"><code>reterminal_panel.py</code></a> · แบบ API: <a href="https://ide.bentoedge.com/?example=tiny-tank" target="_blank">tiny-tank</a> (Eval Kit ใน Emulator) · ภารกิจ <code>first_fill</code></div>
</div>
<div>
<p style="font-size:.8em"><b>ก่อนเริ่ม</b> ตัวแก้ไขมี <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s07-modbus-link/examples/reterminal_panel.py" target="_blank"><code>reterminal_panel.py</code></a> ของคาบ 7 · <b>Welcome</b> เลือก <b>BENTO RPi (reTerminal)</b> ไว้รัน Emulator</p>
<ol class="steps" style="font-size:.8em">
<li><span>แก้ <code>listen()</code> ให้อ่านคีย์ใหม่จากกิจกรรม 2</span></li>
<li><span>เปลี่ยนหัวจอ คำบอกสถานะ และ <code>LOW</code> <code>HIGH</code> ตามคนหน้างานของเรา</span></li>
<li><span>ตั้ง <code>STALE_MS</code> ให้เหมาะกับงาน พร้อมเหตุผลในคอมเมนต์</span></li>
<li><span>ปล่อย <code>CLASS_USER</code> กับ <code>CLASS_PASSWORD</code> ว่าง แล้วพิมพ์บัญชีบนจอ พิมพ์ไม่ได้ ตั้ง <code>USE_CLASS_BROKER = False</code> จอขึ้น SIM</span></li>
<li><span>กด <b>Run on Emulator</b> ดูป้ายมุมจอ แล้วทดสอบ 3 วินาทีกับเพื่อน 1 คน</span></li>
<li><span><b>โค้ชสาธิต:</b> ถ้า reTerminal พร้อม โค้ชกด <b>Program to Device</b> ส่งงานของเรา 1 คนลงบอร์ด ไม่พร้อม ดูภาพสำรองและจอ Emulator</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ป้าย <b>SIM</b> ระดับขยับเอง หรือ <b>LIVE</b> เมื่อ Eva ส่งอยู่ · เกินเกณฑ์แล้วคำเตือนของเราขึ้น · แตะ <b>รับทราบ</b> ได้ "จำลองอยู่ ไม่ได้ส่งจริง" (SIM) หรือ "ส่งรับทราบ #n" (LIVE) · LIVE แล้วถอด Eva ขึ้น "ขาด"<br><b>ผ่านเมื่อ</b> จอขึ้นคำของหน้างานเรา และเพื่อนตอบถูกใน 3 วินาที</div>
</div>
</div>

<div class="tip">ค่าไม่มา: <code>DESK</code> สองไฟล์ตรงกันไหม ชื่อผู้ใช้เดียวกันไหม</div>

---

## ซ้อมส่งตัวอย่างเล็กลง reTerminal จริง ก่อนส่งงานของเรา

<div class="play">
<div>
<div class="shot"><img src="img/course/rt_board_tiny-tank.webp" alt="จอ tiny-tank บน reTerminal วงโค้งระดับน้ำ ข้อความปั๊ม P-1 หยุด ปุ่มเปิด/ปิดปั๊ม และป้าย SIM มุมขวาบน" style="max-height:220px"></div>
<div class="credit">จอ reTerminal จริงหลัง Program to Device ของ <a href="https://ide.bentoedge.com/?example=tiny-tank" target="_blank">tiny-tank</a> · ยังไม่ต่อ broker จึงเป็นป้าย SIM</div>
</div>
<div>
<ol class="steps" style="font-size:.84em">
<li><span>ที่หน้า <b>Welcome</b> ของ BENTO IDE กดการ์ด <b>BENTO RPi (reTerminal)</b></span></li>
<li><span>กด <b>Examples</b> ค้น <code>tiny-tank</code> กด <b>Open in Python</b></span></li>
<li><span>กด <b>Program to Device</b> ครั้งแรกในคาบ IDE ให้จับคู่ด้วย PIN ก่อน เหมือนคาบ 6 (PIN ของเจ้าของบอร์ด โค้ชบอก)</span></li>
<li><span>ดูจอ reTerminal เพราะ TERMINAL ไม่ขึ้นข้อความของตัวอย่างนี้</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> IDE ขึ้น <b>Upload Successful</b> และโปรแกรมทำงานบนบอร์ด · จอ reTerminal ขึ้นวงโค้งระดับน้ำ ข้อความ <b>ปั๊ม P-1: หยุด</b> ปุ่ม <b>เปิด/ปิดปั๊ม</b> และป้าย <b>SIM</b><br><b>บอร์ดไม่พร้อม</b> กด <b>Run on Emulator</b> ตัวอย่างเดิม แล้วดูจอเดียวกันบน Emulator</div>
</div>
</div>

<div class="tip">ซ้อมนี้ใช้เส้นทางเดียวกับตอนโค้ชส่งงานของเราลงบอร์ด · ส่งงานของเราที่ต่อ Eva ผ่าน broker โค้ชสาธิตตามหน้าก่อนหน้า</div>

---

## หัวใจของโค้ด กิจกรรม 3: ตัดสินที่เดียว ไล่จากเข้มที่สุด

<div class="cols">
<div>

```python
# reterminal_panel.py (คาบ 7)
LOW, HIGH = 20, 80     # ① เกณฑ์ของหน้างานฉัน
STALE_MS = 6000        # ② เตือนคนล้มต้องสั้นกว่างานดูระดับน้ำ

def judge(level, fresh):
    if not fresh:                      # ③ เข้มที่สุดก่อน
        return "ข้อมูลขาด ไปดูที่หน้างาน", WARN
    if level < LOW:
        ...
    if level > HIGH:
        ...
```

```python
fresh = age < STALE_MS
words, colour = judge(V["level"], fresh)
```

</div>
<div class="c40">
<div class="anim-in">
<div class="quest"><b>①</b> เปลี่ยนคำเป็นภาษาของคนหน้างาน เช่น "น้ำบ่อ 2 ต่ำ ไปเปิดปั๊ม"</div>
<div class="quest"><b>②</b> เขียนเหตุผลของตัวเลขไว้ในคอมเมนต์ โค้ชจะถาม</div>
<div class="quest"><b>③</b> <code>judge()</code> คือเครื่องสถานะของจอเรา ลำดับ <code>if</code> สำคัญ</div>
</div>
</div>
</div>

---

<!-- _class: brk -->

# ยืดเส้น 5 นาที

ลุกเดิน ดื่มน้ำ แล้วกลับมาต่อกิจกรรม 4: จอจาก HMI Studio

---

## กิจกรรม 4 (1/5): เก็บสำเนา แล้วเปิด HMI Studio

<div class="play">
<div>
<div class="shot"><img src="img/course/s07-studio-design.webp" alt="บน: Welcome ช่องค้นหา reTerminal การ์ด BENTO RPi (reTerminal) ปุ่ม BENTO HMI Studio การ์ดเริ่มจากจอว่าง ล่าง: แถบวิดเจ็ต ช่องชื่อตัวแปร tag แท็บเหตุการณ์ เรียกฟังก์ชันของฉัน on_tap และเหตุการณ์ของหน้าจอ ทุก 1 วินาที" style="max-height:400px"></div>
<div class="credit">ภาพจาก BENTO IDE + HMI Studio บนบอร์ด BENTO RPi (reTerminal) · เลขในภาพตรงกับขั้นทางขวา ขั้นนี้คือเลข ①</div>
</div>
<div>
<p><b>ก่อนเริ่ม</b> ตัวแก้ไขมี <code>reterminal_panel.py</code> ที่รันบน Emulator ได้แล้ว (กิจกรรม 3)</p>
<ol class="steps">
<li><span>กด <b>Save Project</b><br>คลิกในโค้ด กด Cmd+A แล้ว Cmd+C (Windows: Ctrl+A แล้ว Ctrl+C)<br>วางเก็บใน TextEdit หรือ Notepad ไว้ใช้ในขั้น 5<br>กด <b>Welcome</b> แล้วพิมพ์ <code>reTerminal</code> ในช่อง <b>Search boards...</b><br>คลิกการ์ด <b>BENTO RPi (reTerminal)</b> แล้วกด ✕ ปิดหน้าต่าง<br>กด <b>BENTO HMI Studio</b> (กล่อง <b>เริ่มจากแม่แบบ</b> ขึ้นมาเอง)<br>กดการ์ด <b>เริ่มจากจอว่าง</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> หน้า HMI Studio เป็นจอว่าง มีแถบ <b>วิดเจ็ต</b> ทางซ้าย</div>
<div class="tip">ลืมเก็บสำเนาก่อนเปิด Studio: เปิด <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s07-modbus-link/examples/reterminal_panel.py" target="_blank"><code>reterminal_panel.py</code></a> จากลิงก์ แล้ววางเก็บสำเนาใหม่</div>
</div>
</div>

---

## กิจกรรม 4 (2/5): วางวิดเจ็ต แล้วตั้งชื่อตัวแปร

<div class="play">
<div>
<div class="shot"><img src="img/course/s07-studio-design.webp" alt="บน: Welcome ช่องค้นหา reTerminal การ์ด BENTO RPi (reTerminal) ปุ่ม BENTO HMI Studio การ์ดเริ่มจากจอว่าง ล่าง: แถบวิดเจ็ต ช่องชื่อตัวแปร tag แท็บเหตุการณ์ เรียกฟังก์ชันของฉัน on_tap และเหตุการณ์ของหน้าจอ ทุก 1 วินาที" style="max-height:400px"></div>
<div class="credit">ภาพจาก BENTO IDE + HMI Studio บนบอร์ด BENTO RPi (reTerminal) · เลขในภาพตรงกับขั้นทางขวา ขั้นนี้คือเลข ②</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 1">
<li><span>กด <b>วิดเจ็ต</b> ที่แถบซ้าย<br>กดชิ้นที่ต้องการ แล้วลากไปวางบนจอ<br>คลิกชิ้นนั้น แล้วพิมพ์ <b>ชื่อตัวแปร</b> ที่แท็บ <b>ออกแบบ</b> ตามตาราง<br>ทำซ้ำจนครบ 9 ชื่อ</span></li>
</ol>
<table><thead><tr><th>ชื่อตัวแปร</th><th>ชนิดวิดเจ็ต</th></tr></thead><tbody>
<tr><td><code>tag pct state word seen note</code></td><td>ข้อความ <code>ui.Label</code></td></tr>
<tr><td><code>gauge</code></td><td>วงโค้ง <code>ui.Arc</code></td></tr>
<tr><td><code>lamp</code></td><td>กล่องพื้น <code>ui.Panel</code> (ตั้ง <b>กว้าง</b> และ <b>สูง</b> เป็น 40)</td></tr>
<tr><td><code>btn</code></td><td>ปุ่ม <code>ui.Button</code></td></tr>
</tbody></table>
<div class="see"><b>ควรเห็น</b> บนจอมีชิ้นครบ 9 ชื่อ: <code>tag gauge pct state lamp word btn seen note</code></div>
<div class="tip">จอไม่ขยับตอนทดสอบ: ชื่อตัวแปรไม่ตรงกับชื่อที่ฟังก์ชันของเราใช้ (พิมพ์เล็กทั้งหมด)</div>
</div>
</div>

---

## กิจกรรม 4 (3/5): ตั้งเหตุการณ์ 4 อย่าง

<div class="play">
<div>
<div class="shot"><img src="img/course/s07-studio-design.webp" alt="บน: Welcome ช่องค้นหา reTerminal การ์ด BENTO RPi (reTerminal) ปุ่ม BENTO HMI Studio การ์ดเริ่มจากจอว่าง ล่าง: แถบวิดเจ็ต ช่องชื่อตัวแปร tag แท็บเหตุการณ์ เรียกฟังก์ชันของฉัน on_tap และเหตุการณ์ของหน้าจอ ทุก 1 วินาที" style="max-height:400px"></div>
<div class="credit">ภาพจาก BENTO IDE + HMI Studio บนบอร์ด BENTO RPi (reTerminal) · เลขในภาพตรงกับขั้นทางขวา ขั้นนี้คือเลข ③</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 2;font-size:.86em">
<li><span>คลิกปุ่ม <code>btn</code> บนจอ แล้วกดแท็บ <b>เหตุการณ์</b><br>กด <b>เมื่อแตะ</b> เลือก <b>เรียกฟังก์ชันของฉัน</b> แก้ชื่อ <code>my_func</code> เป็น <code>on_tap</code><br>คลิกพื้นสีเทานอกจอ แล้วกด Esc<br>กด <b>+ เมื่อ เริ่ม</b> เลือก <b>เรียกฟังก์ชันของฉัน</b> พิมพ์ <code>on_start</code><br>กด <b>+ เมื่อ ทุก 1 วินาที</b> แก้เลข 1 เป็น 0.1 เลือก <b>เรียกฟังก์ชันของฉัน</b> พิมพ์ <code>on_listen</code><br>กด <b>+ เมื่อ ทุก 1 วินาที</b> อีกครั้ง (คงเลข 1) เลือก <b>เรียกฟังก์ชันของฉัน</b> พิมพ์ <code>on_tick</code></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ช่อง <b>เจ้าของเหตุการณ์</b> ใต้จอมี 4 แถว: btn · เมื่อแตะ · หน้าจอ · เมื่อเริ่ม · ทุก 0.1 วินาที · ทุก 1 วินาที</div>
<div class="tip">แถวไม่ครบ 4: ลืมคลิกพื้นสีเทานอกจอก่อนกด <b>+</b> ของหน้าจอ</div>
</div>
</div>

---

## กิจกรรม 4 (4/5): ส่งโค้ดจาก Studio ลงตัวแก้ไข

<div class="play">
<div>
<div class="shot"><img src="img/course/s07-studio-code.webp" alt="บน: ปุ่ม Emulator ของ Studio และกล่องตัวแก้ไขมีโค้ดอยู่แล้ว ปุ่มแทนที่ทั้งโปรแกรม ล่าง: ตัวแก้ไขที่วางส่วนของเราเหนือบรรทัด screen start ปุ่ม Program to Device และฟังก์ชัน on_start on_listen on_tick ใต้ screen end" style="max-height:440px"></div>
<div class="credit">ภาพจาก BENTO IDE + HMI Studio บนบอร์ด BENTO RPi (reTerminal) · เลขในภาพตรงกับขั้นทางขวา ขั้นนี้คือเลข ④ (ภาพบน)</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 3">
<li><span>กดปุ่ม <b>Emulator</b> ที่แถบของ Studio (กล่อง <b>ตัวแก้ไขมีโค้ดอยู่แล้ว</b> ขึ้นมา)<br>กด <b>แทนที่ทั้งโปรแกรม</b><br>กด ✕ มุมขวาของแถบ Studio กลับไปที่ตัวแก้ไข</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ตัวแก้ไขมีโค้ดของ Studio บรรทัดแรกคือ <code># &gt;&gt;&gt; HMI Studio: screen start</code></div>
<div class="tip">ในกล่องนั้นมีอีกปุ่มให้คัดลอกไปวางเอง ถ้ากดปุ่มนั้น โค้ดในตัวแก้ไขไม่เปลี่ยน กลับไปกด <b>Emulator</b> ใหม่</div>
</div>
</div>

---

## กิจกรรม 4 (5/5): วางส่วนของเรา แล้วส่งลงบอร์ด

<div class="play">
<div>
<div class="shot"><img src="img/course/s07-studio-code.webp" alt="บน: ปุ่ม Emulator ของ Studio และกล่องตัวแก้ไขมีโค้ดอยู่แล้ว ปุ่มแทนที่ทั้งโปรแกรม ล่าง: ตัวแก้ไขที่วางส่วนของเราเหนือบรรทัด screen start ปุ่ม Program to Device และฟังก์ชัน on_start on_listen on_tick ใต้ screen end" style="max-height:440px"></div>
<div class="credit">ภาพจาก BENTO IDE + HMI Studio บนบอร์ด BENTO RPi (reTerminal) · เลขในภาพตรงกับขั้นทางขวา ขั้นนี้คือเลข ⑤ (ภาพล่าง)</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4;font-size:.86em">
<li><span>คลิกต้นบรรทัด 1 แล้วกด Enter 3 ครั้ง<br>จากสำเนา คัดลอกบรรทัด 16–138 (<code>import time, json, ui</code> ถึง <code>BROKER = ""</code> ท้ายบล็อก <code>else:</code>) วางที่บรรทัด 1<br>คัดลอกบรรทัด 158–265 (<code>V = {"level": 50</code> ถึงจบ <code>draw()</code>) วางที่บรรทัดว่างติดเหนือ <code>screen start</code><br>แทนฟังก์ชันว่าง <code>on_*</code> ใต้ <code>screen end</code> ด้วยโค้ดหน้าถัดไป<br>กด <b>Run on Emulator</b> ดูจอ<br>กด <b>Save Project</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอ Emulator เป็นจอที่ออกแบบใน Studio ป้าย SIM หรือ LIVE · แตะ <b>รับทราบ</b> แล้วบรรทัดล่างเปลี่ยน<br><b>ผ่านเมื่อ</b> โค้ดมี <code># &gt;&gt;&gt; HMI Studio: screen start</code> จอรับค่า (SIM หรือ LIVE จาก Eva) แตะปุ่มแล้วขึ้นบรรทัดรับทราบ และมีไฟล์ .zip<br><b>โค้ชสาธิต:</b> ถ้า reTerminal พร้อม โค้ชกด <b>Program to Device</b> ส่งงานของเรา 1 คนลงบอร์ด ไม่พร้อม ใช้จอ Emulator</div>
</div>
</div>

<div class="tip">① ชื่อวิดเจ็ตต้องตรงกับที่ฟังก์ชันใช้ ② ห้ามแก้ระหว่างเครื่องหมาย ③ เวลาไม่พอ: ใช้ <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s07-modbus-link/examples/reterminal_panel.py" target="_blank"><code>reterminal_panel.py</code></a> สาธิตได้ แต่เกณฑ์ "จอ" ไม่เต็ม</div>

---

## หลังแทนที่ทั้งโปรแกรม: วางอะไรไว้ตรงไหน

<div class="cols">
<div class="c55">
<div class="fig">
<svg viewBox="0 0 600 432" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:400px" role="img" aria-label="ไฟล์หลังแทนที่ทั้งโปรแกรม ส่วนของเราอยู่บนสุดเหนือ screen start ตามด้วยบล็อกหน้าจอ ฟังก์ชันว่างที่ Studio สร้างให้เราเติม บล็อกเหตุการณ์ และลูป while True">
<rect x="10" y="10" width="580" height="118" rx="10" fill="#e3f2fd" stroke="#1e88e5" stroke-width="3"/>
<text x="26" y="38" font-size="18" font-weight="700" fill="#1565c0">ของเรา (วางเหนือ screen start)</text>
<g font-size="15" font-family="monospace" fill="#0d47a1"><text x="26" y="64">import · 1) ตั้งค่า 2) ฮาร์ดแวร์ 3) ลอจิกตัดสินใจ</text><text x="26" y="88">V  L  link  check_link  listen</text><text x="26" y="112">simulate  acknowledge  draw</text></g>
<rect x="10" y="138" width="580" height="84" rx="10" fill="#eceff1" stroke="#78909c" stroke-width="3"/>
<g font-size="15" font-family="monospace" fill="#37474f"><text x="26" y="162"># &gt;&gt;&gt; HMI Studio: screen start</text><text x="26" y="186">    วิดเจ็ตทั้งหมด (Studio เขียน)</text><text x="26" y="210"># &lt;&lt;&lt; HMI Studio: screen end</text></g>
<rect x="10" y="232" width="580" height="78" rx="10" fill="#e3f2fd" stroke="#1e88e5" stroke-width="3" stroke-dasharray="10 6"/>
<text x="26" y="258" font-size="16" font-weight="700" fill="#1565c0">ฟังก์ชันว่างที่ Studio สร้าง → เราแทน pass ด้วยโค้ด</text>
<g font-size="15" font-family="monospace" fill="#0d47a1"><text x="26" y="290">def on_start · on_listen · on_tick · on_tap (e)</text></g>
<rect x="10" y="320" width="580" height="80" rx="10" fill="#eceff1" stroke="#78909c" stroke-width="3"/>
<g font-size="15" font-family="monospace" fill="#37474f"><text x="26" y="344"># &gt;&gt;&gt; HMI Studio: events start</text><text x="26" y="368">    เหตุการณ์ (Studio เขียน)</text><text x="26" y="392"># &lt;&lt;&lt; HMI Studio: events end</text><text x="26" y="424">while True: …  ลูปที่ Studio เขียน ไม่ต้องแก้</text></g>
<g><animate attributeName="opacity" dur="2.4s" repeatCount="indefinite" values="1;.3;1"/><rect x="6" y="6" width="588" height="126" rx="12" fill="none" stroke="#ffb020" stroke-width="5"/><rect x="6" y="228" width="588" height="86" rx="12" fill="none" stroke="#ffb020" stroke-width="5"/></g>
</svg>
</div>
</div>
<div>

| ฟังก์ชันว่าง | แทน <code>pass</code> ด้วย |
|---|---|
| `on_start(e)` | `link()` |
| `on_listen(e)` | `listen()` · `if f1_tapped(): acknowledge()` |
| `on_tick(e)` | `check_link()` · หลุดแล้ว `link()` ใหม่ทุก 10 วินาที · `simulate()` เมื่อยังไม่ LIVE · `draw()` |
| `on_tap(e)` | `acknowledge()` |

<div class="warn">ถ้าส่วนตั้งค่าหายหลังส่งโค้ดจาก Studio อีกครั้ง แปลว่าเราวางไว้ <b>ใน</b> เครื่องหมาย ให้ย้ายขึ้นไปเหนือ <code>screen start</code></div>

<div class="tip">ใช้ <code>ui.Led</code> แทนแผ่นสี? แก้ใน <code>draw()</code> เช่น <code>lamp.value(1)</code></div>

</div>
</div>

---

<!-- _class: sec -->

<div class="when">2:00 – 2:52 · รอบสาธิต (งานรวม ระดับ 5)</div>

# สาธิต IoT App ตัวแรกของฉัน 3 นาที

<div class="lead">เรียงตามเลขโต๊ะ คนละ 3 นาที + แก้สด 1 จุด · คนที่ยังไม่ถึงคิวขัดเกลางานต่อ</div>

<div class="flow"><b>0:00<br>ปัญหา + คน</b><i>→</i><b>0:30<br>สาธิตสด</b><i>→</i><b>1:30<br>โค้ดของฉัน 3 จุด</b><i>→</i><b>2:30<br>ต่อยอด MVP</b><i>→</i><b>แก้สด<br>≤ 2 นาที</b></div>

---

## ลำดับสาธิต 3 นาที

<div class="fig">
<svg viewBox="0 0 1100 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:300px" role="img" aria-label="แถบเวลาสามนาที สี่ช่วง และช่วงแก้สดสองนาทีต่อท้าย">
<rect x="20" y="40" width="150" height="80" rx="10" fill="#546e7a"/><text x="95" y="75" font-size="17" font-weight="700" fill="#fff" text-anchor="middle">0:00–0:30</text><text x="95" y="102" font-size="15" fill="#fff" text-anchor="middle">ปัญหา + คน</text>
<rect x="176" y="40" width="300" height="80" rx="10" fill="#1e88e5"/><text x="326" y="75" font-size="17" font-weight="700" fill="#fff" text-anchor="middle">0:30–1:30 สาธิตสด</text><text x="326" y="102" font-size="15" fill="#fff" text-anchor="middle">4 ขั้นครบสาย</text>
<rect x="482" y="40" width="300" height="80" rx="10" fill="#8e24aa"/><text x="632" y="75" font-size="17" font-weight="700" fill="#fff" text-anchor="middle">1:30–2:30 โค้ดของฉัน</text><text x="632" y="102" font-size="15" fill="#fff" text-anchor="middle">ชี้ 3 จุด Eva ≥1 · reTerminal ≥1</text>
<rect x="788" y="40" width="150" height="80" rx="10" fill="#2e7d32"/><text x="863" y="75" font-size="17" font-weight="700" fill="#fff" text-anchor="middle">2:30–3:00</text><text x="863" y="102" font-size="15" fill="#fff" text-anchor="middle">ต่อยอด MVP</text>
<rect x="950" y="40" width="130" height="80" rx="10" fill="#fff" stroke="#c62828" stroke-width="4" stroke-dasharray="8 6"/><text x="1015" y="75" font-size="17" font-weight="700" fill="#c62828" text-anchor="middle">แก้สด</text><text x="1015" y="102" font-size="15" fill="#c62828" text-anchor="middle">≤ 2 นาที</text>
<g><animateMotion dur="12s" repeatCount="indefinite" path="M20 0 H1080" keyPoints="0;1;1" keyTimes="0;0.9;1" calcMode="linear"/><path d="M0 28 V132" stroke="#ffb020" stroke-width="5"/><path d="M-9 20 h18 l-9 12z" fill="#ffb020"/></g>
<g font-size="16" fill="#37474f">
<text x="20" y="170">• ปัญหา: คำพูดจริงจากการสัมภาษณ์ 1 ประโยค <tspan font-weight="700">ไม่บอกชื่อ</tspan></text>
<text x="20" y="200">• สาธิตสด: ค่าขยับ → ข้ามเกณฑ์เตือน → ถอด Eva ขึ้น "ข้อมูลขาด" → แตะรับทราบ Eva ได้รับ</text>
<text x="20" y="230">• แก้สด เช่น เปลี่ยนเกณฑ์ · เปลี่ยนคำบนจอ · <tspan font-family="monospace">SEND_MS</tspan> แล้วบอกผลต่อ broker · <tspan font-family="monospace">STALE_MS</tspan></text>
<text x="20" y="260" font-weight="700" fill="#c62828">บอกผลที่คาดไว้ก่อนกดส่งลงบอร์ด</text>
</g>
</svg>
</div>

<div class="tip">ซ้อมพูดกับเพื่อน 1 รอบก่อนถึงคิว · เปิดไฟล์ไว้ที่บรรทัดที่จะชี้ล่วงหน้า · ระบบล่ม: ดูป้าย SIM/LIVE/ขาด บอกว่าล่มตรงไหน แล้วขอสาธิตใหม่ได้ 1 ครั้งท้ายรอบ</div>

---

## เกณฑ์งานรวมใหญ่ (20 คะแนน)

| เกณฑ์ | 0 | 2 | 4 |
|---|---|---|---|
| **1. ทำงานครบสาย** | ไม่ต่อ หรือค่าจำลอง | LIVE แต่ขาดบางส่วน | LIVE เตือนเมื่อข้ามเกณฑ์ บอกข้อมูลขาด รับทราบกลับถึง Eva |
| **2. ตอบโจทย์คนหน้างาน** | ไม่เชื่อมกับโจทย์ DT | เชื่อมแต่ใช้คำของตัวอย่าง | คำของหน้างาน ผ่านทดสอบ 3 วินาที |
| **3. จอ Studio + ซื่อสัตย์ + ปลอดภัย** | ไม่มีป้ายสถานะ หรือมีรหัสในโค้ด | มี SIM/LIVE แต่จอไม่ได้มาจาก Studio | จอ Studio ป้ายครบ client id ไม่ซ้ำ ไม่มีรหัส < 255 ไบต์ |
| **4. อธิบายโค้ดได้** | อธิบายบรรทัดที่ส่งไม่ได้ | ชี้จุดที่แก้ได้ ตอบคำถามสุ่มไม่ได้ | ชี้ 3 จุดพร้อมเหตุผล ตอบคำถามสุ่ม 1 ข้อ |
| **5. แก้สดได้** | แก้ไม่ได้ | เกิน 2 นาที หรือต้องมีคนช่วย | แก้เองใน 2 นาที บอกผลก่อนส่ง |

<div class="warn">ใช้เครื่องมือ AI ช่วยเขียนโค้ดได้ตามกฎทองของคอร์ส แต่ถ้าอธิบายบรรทัดที่ส่งไม่ได้ เกณฑ์ข้อ 4 ได้ 0</div>

---

## งานรวม: สาธิต IoT App ตัวแรกของฉัน

<div class="cols">
<div>
<div class="boss">

**ทำ:** สาธิต 3 นาทีตามลำดับ แล้ว **แก้สด 1 จุด** ที่โค้ชขอภายใน 2 นาที

**ผ่านเมื่อ:**
- ครบสายต่อหน้าโค้ช: Eva → broker → จอหน้างาน LIVE (reTerminal ที่โค้ชต่อให้ หรือ Emulator) และคำรับทราบกลับ
- ชี้ 3 จุดที่แก้เองได้ และแก้สดสำเร็จภายใน 2 นาที
- ได้คะแนนตามเกณฑ์อย่างน้อย **12 / 20**

</div>
<div class="tip">① ซ้อมพูดกับเพื่อน 1 รอบ ② เปิดไฟล์ไว้ที่บรรทัดที่จะชี้ ③ ระบบล่ม: บอกว่าล่มตรงไหนจากป้าย แล้วสาธิตใหม่ได้ 1 ครั้งท้ายรอบ ④ reTerminal ไม่พร้อม: สาธิตฝั่งจอบน Emulator เล่าสี่ขั้นด้วยภาพสำรอง โค้ชบอกวิธีให้คะแนนข้อ 1 หน้าห้อง</div>
</div>
<div class="c40">
<div class="duo">
<figure><img src="img/course/s06-eva-live.webp" alt="จอ Eva Kit อุปกรณ์ภาคสนาม ป้าย LIVE ส่งแล้ว 16 ครั้ง"><figcaption>Eva Kit ของฉัน</figcaption></figure>
<figure><img src="img/course/s06-ret-live.webp" alt="จอ reTerminal ค่าจาก eva-00 ป้าย LIVE"><figcaption>จอหน้างานของฉัน</figcaption></figure>
</div>
<div class="credit">ภาพจาก BENTO Emulator (คู่ไฟล์คาบ 7) · วันจริง Eva เป็นบอร์ดบนโต๊ะ ส่วน reTerminal โค้ชสาธิต</div>
</div>
</div>

---

## ความสามารถเพิ่มเติม (ไม่บังคับ)

<div class="trio">
<figure><img src="img/ex/hmi-ai-machine-vibration.webp" alt="จอสุขภาพเครื่องจักรจาก AI"><figcaption><b>เพิ่มเติม A ผล Edge AI ขึ้นจอหน้างาน</b> Eva ส่งชื่อคลาสกับ % แบบ <code>poll_ai()</code> ของ <code>hmi-ai-machine-vibration</code> (Eva Kit เท่านั้น) · ผ่านเมื่อจอหน้างานเปลี่ยนตามผล AI จริงบน Eva และมีสถานะ "ไม่แน่ใจ"</figcaption></figure>
<figure><img src="img/ex/modbus-tank-pump.webp" alt="จอสถานีสูบน้ำ Modbus"><figcaption><b>เพิ่มเติม B PLC บนจอเดียวกัน</b> เพิ่มค่าจาก PLC จำลองแบบ <a href="https://ide.bentoedge.com/?example=modbus-tank-pump" target="_blank"><code>modbus-tank-pump</code></a> 1 ค่า (ไม่มีขา Eva: PLC อ่านบนจอ reTerminal เท่านั้น ดูใน Emulator โปรไฟล์ reTerminal โค้ชสาธิตบนบอร์ด) · ผ่านเมื่อจอเดียวมีทั้งค่า MQTT และ Modbus พร้อมป้ายบอกที่มา</figcaption></figure>
</div>

<div class="credit">ภาพจาก BENTO Emulator · ความสามารถเพิ่มเติมไม่นับระดับ</div>

---

## Design Thinking: Ideate → ต้นทาง MVP

<div class="cols">
<div>
<div class="dt">

**ขั้น Ideate** · `design-thinking/dt-3-ideate_th.md`

1. Crazy 8s คัดเหลือ 3 ให้คะแนน แล้วเขียนไอเดียที่เลือก (กิจกรรม 1)
2. สิ่งที่ **"ต้องมี"** ใน MVP ไม่เกิน 3 อย่าง และสิ่งที่ **"ไว้ทีหลัง"**
3. หลังสาธิต เติม 2 บรรทัด: คำติจากโค้ชหรือเพื่อน 1 ข้อ และสิ่งที่จะเปลี่ยนก่อนคาบ 11 (Prototype v0)

</div>
</div>
<div class="c40">
<div class="fig">
<svg viewBox="0 0 420 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:300px" role="img" aria-label="เส้นทาง MVP จากคาบ 8 ไป Scene คาบ 9 ถึง 11 และ Mobile App คาบ 12 ถึง Demo Day">
<path d="M40 250 C 120 250 120 170 200 170 C 280 170 280 90 380 60" fill="none" stroke="#90a4ae" stroke-width="5" stroke-dasharray="10 8"/>
<g text-anchor="middle" font-size="15" font-weight="700">
<circle cx="40" cy="250" r="26" fill="#c62828"/><text x="40" y="256" fill="#fff">8</text><text x="40" y="294" fill="#37474f">IoT App</text>
<circle cx="200" cy="170" r="26" fill="#5e35b1"/><text x="200" y="176" fill="#fff">9–11</text><text x="200" y="214" fill="#37474f">BENTO Scene</text>
<circle cx="300" cy="118" r="26" fill="#ef6c00"/><text x="300" y="124" fill="#fff">12</text><text x="300" y="80" fill="#37474f">Mobile App</text>
<circle cx="380" cy="60" r="26" fill="#2e7d32"/><text x="380" y="66" fill="#fff">15</text><text x="380" y="24" fill="#37474f">Demo Day</text>
</g>
<g><animateMotion dur="5s" repeatCount="indefinite" path="M40 250 C 120 250 120 170 200 170 C 280 170 280 90 380 60"/><circle r="9" fill="#ffb020"/></g>
</svg>
</div>
</div>
</div>

---

## ผสมจริง + จำลอง ขั้น A และ B: Eva จริง ที่เหลือใน Scene ยังจำลอง

<div class="quest"><b class="lv">ผสมจริง + จำลอง</b> งานรวมใหญ่ใช้บอร์ดจริงแค่สองตัว ส่วนที่เหลือของระบบยังเป็นของจำลอง<br><b>ทำ:</b> ตอนทำงานรวม เขียนลงใบงาน 2 บรรทัด: ค่าที่ Eva ส่งเป็น <b>จริง</b> ส่วนค่าอื่นของระบบเป็น <b>จำลอง</b> ดูที่คอลัมน์ <b>ที่มา</b><br><b>ผ่านเมื่อ:</b> บอกได้ว่าระบบของตัวเองมีกี่ค่าที่จริงและกี่ค่าที่จำลอง</div>

<div class="tip">ป้าย <b>จริง</b> / <b>จำลอง</b> และคอลัมน์ <b>ที่มา</b> บอกว่าค่ามาจากไหน ขั้นเต็มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/HYBRID_th.md" target="_blank">ผสมจริง + จำลอง</a> ขั้น D (แทน gateway หรือ PLC) จะมาทีหลัง</div>

---

## ใช้โบรกเกอร์ห้องเรียน broker.bentoedge.com

<div class="quest"><b class="lv">โบรกเกอร์ห้องเรียน</b> งานรวมของเราส่งข้อมูลผ่านโบรกเกอร์ห้องเรียน ที่แต่ละคนมีพื้นที่ topic ของตัวเอง<br><b>ทำ:</b> ① ดูชื่อผู้ใช้ที่ <code>broker.bentoedge.com/me</code> (เข้าด้วยบัญชี Google ที่ผู้สอนลงทะเบียนไว้) รหัสผ่านใช้รหัสบนบัตรที่ผู้สอนแจก (ไม่ได้รับบัตร บัตรหาย หรือลืม กด <b>ขอรหัสผ่าน MQTT ใหม่</b> ที่ /me ได้รหัสใหม่ แสดงครั้งเดียว รหัสเดิมใช้ไม่ได้ทันที) ② ในไฟล์ต้องเป็น <code>USE_CLASS_BROKER = True</code> แล้วพิมพ์ชื่อผู้ใช้ <code>&lt;ชื่อผู้ใช้&gt;</code> กับรหัสผ่านบนจอ Eva (reTerminal พิมพ์ตัวเลขบนจอไม่ได้ ใส่ <code>CLASS_USER</code> กับ <code>CLASS_PASSWORD</code> ในไฟล์) ทั้งสองบอร์ดใช้บัญชีเดียวกัน ③ topic ขึ้นต้น <code>bento/&lt;ชื่อผู้ใช้&gt;/</code> เพื่อนอ่านไม่ได้ ถ้าอยากให้เพื่อนเห็น ส่งที่ <code>class/&lt;รหัสรุ่น&gt;/&lt;ชื่อผู้ใช้&gt;/…</code> และฟัง <code>class/&lt;รหัสรุ่น&gt;/#</code> ④ ส่งแต่ค่าทดสอบ ห้ามข้อมูลส่วนตัวของใคร<br><b>ผ่านเมื่อ:</b> บอกได้ว่าข้อมูลของงานตัวเองอยู่บน broker ไหน topic อะไร และใครอ่านได้บ้าง</div>

<div class="tip">Eva Kit ใช้ TLS พอร์ต <code>8886</code> (ใบรับรองสาธารณะ ไม่ต้องติดตั้งไฟล์) ต้องเฟิร์มแวร์ Eva Kit 1.13.4 ขึ้นไป และต่อได้เฉพาะ <code>broker.bentoedge.com</code> เก่ากว่านั้นใช้ทางสำรอง <code>1884</code> (ไม่เข้ารหัส) · reTerminal ใช้พอร์ต <code>1884</code> ไม่เข้ารหัส จึงใช้เฉพาะรหัสห้องเรียนนี้ ห้ามใช้รหัสเดียวกับที่อื่น · <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/CLASS_BROKER_th.md" target="_blank">ค่าที่ต้องใช้ topic และเมื่อต่อไม่ได้</a></div>

---

## สนามของฉัน: ทำให้ IoT App ผ่านภารกิจของหน้างาน

<div class="quest"><b class="lv">หน้างานของกลุ่ม</b> ให้ Scene ตรวจ IoT App ตัวแรกด้วยภารกิจ 1 ข้อ เช่น <code>first_fill</code> (ตัวอย่าง <code>tiny-tank</code>) หรือ <code>auto_fill</code> (ตัวอย่าง <code>modbus-tank-pump</code> ดูใน Emulator เท่านั้น · ผล <code>auto_fill</code> ที่ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 เป็นของ <code>hmi-farm-scene-mid</code> (อ่านและรันใน Emulator เท่านั้น))<br><b>ทำ:</b> ทำครบ 4 ขั้นกับ IoT App ของตัวเอง บน BENTO Emulator ที่ต่อ Scene ของกลุ่ม<br><b>ควรเห็น:</b> แท็บภารกิจของ Scene ขึ้นผลตัดสิน (ผ่าน · ไม่ผ่าน · ยังตัดสินไม่ได้) พร้อมข้อที่ตรวจ ผลของภารกิจที่ยังไม่เคยเห็นในห้อง โค้ชเฉลยบนจอ<br><b>ผ่านเมื่อ:</b> เก็บภาพแท็บภารกิจ อ่านผลตัดสินแล้วบอกเหตุผลได้ 1 บรรทัด และมีโค้ดฟังก์ชัน <code>on_&lt;id ของภารกิจ&gt;()</code> ที่เป็นของฉัน</div>

<div class="tip">สี่ขั้นทุกคาบ: ① ทายจากการ์ดภารกิจ ② คลิก <code>on_&lt;id&gt;()</code> ในแผง OUTLINE แล้วรันบน Emulator ที่ต่อ Scene ③ แก้ให้เป็นของฉัน ④ ให้ภารกิจตัดสิน ตารางกลุ่มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/MY_SCENE_th.md" target="_blank">สนามของฉัน</a></div>

<div class="shot"><img src="img/course/myscene-result.webp" alt="ผลภารกิจ ผ่าน ครบทุกข้อ" style="max-height:170px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 ส่วนเครื่องจักรโรงงาน หน้าตาของผลที่ต้องส่ง</div>

---

<!-- clip:begin -->
## คลิปประจำสัปดาห์ที่ 8: คลิปลงมือ

<div class="clip"><b>โจทย์</b> IoT App ตัวแรกของคุณ: Eva Kit ส่งค่าอะไร จอ reTerminal บอกอะไรกับคนหน้างาน คุณเลือกไอเดียนี้จาก Crazy 8s เพราะอะไร และตอนต่อสองบอร์ดเข้าหากันติดตรงไหน ทำคลิป ยาวไม่เกิน 2:00 นาที · แนะนำแนวตั้ง 9:16 (แนวนอนก็ได้) ส่งที่ space.bentoedge.com ส่งก่อนคาบ 9</div>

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
<div class="shot"><img src="img/guide/hmi-farm-3level-reterminal.webp" alt="จอ reTerminal ฟาร์ม อุณหภูมิตัวใหญ่ และป้ายสถานะการเชื่อมต่อ" style="max-height:250px;background:#fff"></div>
<div class="credit">ภาพตัวอย่าง: จอ reTerminal ที่แสดงค่าจากภาคสนาม</div>
</div>
</div>

<div class="tip"><b>เล่าครบ 4 เรื่องในการ์ดข้างบน</b><br>ห้ามมีรหัส Wi-Fi รหัสผ่าน หรือข้อมูลส่วนตัวของคนอื่น <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/clips/README_th.md" target="_blank">อ่านกติกาเต็ม</a></div>

---

<!-- clip:end -->

## รายการตรวจก่อนเริ่มช่วงที่ 2

<div class="cols">
<div style="font-size:.82em">

- ☐ **เก็บงานไว้ 2 ที่:** Save Project ทั้งสองบอร์ด `s08_eva-<โต๊ะ>.zip` `s08_ret-<โต๊ะ>.zip` ในเครื่องและที่เก็บออนไลน์ของตัวเอง
- ☐ **ส่งคลิป** "IoT App ตัวแรกของฉัน" ที่ space.bentoedge.com ก่อนคาบ 9
- ☐ **ใบงาน DT** Empathize · Define · Ideate ครบ
- ☐ **เตรียมครึ่งหลัง:** ตรวจว่า BENTO Scene (ติดตั้งตั้งแต่คาบ 5) เปิดได้และเป็นรุ่นล่าสุด (ตั้งค่า › เกี่ยวกับ › อัปเดตซอฟต์แวร์ › ตรวจหาอัปเดต) · เก็บบอร์ดในกล่อง ไม่ถอดชิ้นส่วน
- ☐ **ความปลอดภัยของข้อมูล:** ลบรหัสผ่านหรือ IP ที่เผลอพิมพ์ไว้ก่อนแชร์

</div>
<div class="c45">
<div class="coach" style="font-size:.86em">

**ทบทวน 7 คาบ ข้อละหนึ่งประโยค**
1. `sensors.snapshot()` และ `ui.poll()` ทุกรอบ ทำไม
2. วัดถี่ ส่งห่าง ฟังคำสั่ง ด้วย `ticks_ms()` ต่างจาก `sleep` ยาวอย่างไร
3. ผล Edge AI ความมั่นใจต่ำ จอควรบอกอะไร
4. MQTT กับ MQTTs ต่างกันอย่างไร reTerminal ก่อน 2.3.3 กับ 2.3.3 ขึ้นไปต่อ Scene ต่างกันอย่างไร
5. หลัก LVGL 3 ข้อ และบรรทัดเครื่องหมายของ Studio
6. รีจิสเตอร์ 4 ชนิดอ่านเขียนด้วยอะไร ทำไม PLC ของ Scene ไม่ใช้พอร์ต 502
7. client id ซ้ำเกิดอะไร ทำไมโบรกเกอร์ห้องเรียนต้องมีชื่อผู้ใช้กับรหัสผ่าน

</div>
</div>
</div>

---

## ติดขัด?

| อาการ | ลองทำ |
|---|---|
| Crazy 8s คิดไม่ออกเกิน 4 ช่อง | เปลี่ยนคนหน้างาน แล้วถามว่า "เขาอยากรู้อะไรเป็นอย่างแรก" |
| ไอเดียต้องใช้เซนเซอร์ที่ Eva ไม่มี | ใช้ลูกบิดแทน บอกบนจอว่าเป็นค่าแทน จดเซนเซอร์จริงไว้ใน "ไว้ทีหลัง" |
| แก้ `read_field()` แล้ว Eva ส่งไม่ออก | เกิน 255 ไบต์ หรือ `json.dumps` เจอค่าแปลก · ปัดทศนิยม ย่อชื่อคีย์ |
| จอจาก Studio ไม่ขยับ | ชื่อวิดเจ็ตไม่ตรงฟังก์ชัน · ยังไม่ได้ตั้ง "ทุก … วินาที" ของหน้าจอ (ช่องเจ้าของเหตุการณ์ต้องมี 4 แถว) |
| ส่งโค้ดจาก Studio แล้วส่วนตั้งค่าของเราหาย | ส่วนของเราต้องอยู่ **นอก** เครื่องหมาย เหนือ `screen start` |
| โบรกเกอร์ไม่ตอบเป็นพัก ๆ | `SEND_MS` อย่าต่ำกว่า 1000 · ส่งเมื่อเปลี่ยน + ส่งว่ายังอยู่ |
| ต่อไม่ได้ (`False`) หรือส่งแล้วจอไม่ขยับ | เช็กชื่อผู้ใช้ (พิมพ์เล็ก) รหัสผ่านบนบัตร และ topic ขึ้นต้น `bento/<ชื่อผู้ใช้>/` ตรงตัว อย่าลองรหัสวนซ้ำ |

---

<!-- video:-Yicg2TTMPs -->
## การบ้าน ดูวิดีโอ: Understanding State Machines, Part 1: What Are They?

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/-Yicg2TTMPs" title="Understanding State Machines, Part 1: What Are They?" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>Understanding State Machines, Part 1: What Are They?</b><br>ช่อง MATLAB · ราว 3 นาที<br><a href="https://www.youtube.com/watch?v=-Yicg2TTMPs" target="_blank" rel="noopener">youtube.com/watch?v=-Yicg2TTMPs</a></p>
<p><b>ดูอะไร:</b> ดูว่าระบบอยู่ในสถานะเดียวเสมอ และเปลี่ยนสถานะเมื่อมีเหตุการณ์ตามเงื่อนไข</p>
<p><b>ดูแล้วตอบ:</b> จอของเรามีสถานะอะไรบ้าง และเหตุการณ์ไหนพาจากสถานะหนึ่งไปอีกสถานะ</p>
</div>
</div>

---

<!-- /video:-Yicg2TTMPs -->

## สรุปท้ายคาบ (5 นาที)

<div class="cols">
<div>

```
s08 | กิจกรรม _ | มั่นใจ _/5 | งานรวม __/20 | ติด: ___ | ต่อไป: ___
```

**กฎหนึ่งบรรทัดของวันนี้**

<ul class="anim-in">
<li>ทำให้ <b>ครบสาย</b> ก่อน แล้วค่อยเพิ่มของ</li>
<li>จอ <b>อยู่ในสถานะเดียวเสมอ</b> SIM · LIVE · ขาด</li>
<li>ตัดสินที่เดียว <b>ไล่จากเข้มที่สุด</b></li>
<li>ส่วนของเรา <b>เหนือเครื่องหมาย</b> Studio</li>
<li>ทุกบรรทัดที่ส่ง <b>อธิบายได้</b></li>
</ul>

</div>
<div class="c40">

<div class="coach">

**โค้ชสุ่มถาม 1 ข้อ**
1. `STALE_MS` ของเราเท่าไร ทำไม
2. ถ้าสลับลำดับ `if` ใน `judge()` อะไรพัง
3. คำรับทราบเดินทางผ่าน topic ไหน

</div>

<div class="goal">

**ก่อนคาบ 9** ส่งคลิปที่ space.bentoedge.com · เก็บ .zip สองบอร์ดไว้ 2 ที่ · ตรวจว่า BENTO Scene เปิดได้

</div>

</div>
</div>

---

<!-- _class: sec -->

# เจอกันในช่วงที่ 2

<div class="lead">คาบ 9: เปิด BENTO Scene เป็นหน้างานจำลอง แล้วจับคู่ reTerminal กับ Scene จนจอของสายขึ้น LIVE</div>
