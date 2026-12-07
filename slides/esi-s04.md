---
marp: true
theme: default
paginate: true
transition: fade
header: "[หน้าหลักคอร์ส](../index.html#s04)"
title: "คาบที่ 4 Edge AI บน Eva Kit: Embedded Systems Integration"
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

![bg right:42% contain](img/ex/hmi-ai-cough-monitor.webp)

# คาบ 04 Edge AI บน Eva Kit

## โมเดลเสียงและท่าทางในบอร์ด ที่ตอบได้ว่า "ไม่แน่ใจ"

> **AI ต้องตอบได้ว่า "ไม่แน่ใจ"** และส่งออกจากบอร์ดแค่คลาสกับคะแนน

Embedded Systems Integration · คาบ 4 / 15

---

## วันนี้เราจะได้อะไร

<div class="tiles anim-in" style="grid-template-columns:repeat(3,1fr);gap:8px">
<div class="tile" style="display:flex;gap:8px"><img src="img/ex/hmi-ai-cough-monitor.webp" alt="จอเฝ้าฟังเสียงไอ สถานะไอ คะแนน 97% และตัวนับครั้ง" style="width:150px;height:auto;flex:none;object-fit:contain;background:#0d1117;align-self:flex-start"><div><b class="t">กิจกรรม 1 นับเสียงไอด้วยโมเดลในบอร์ด</b><code>hmi-ai-cough-monitor</code> · Scene <code>ai_cough_trend</code><br><b>ใช้จริง:</b> ตึกผู้ป่วยนับเสียงไอรายโซน ไม่อัดเสียง ไม่จดชื่อ</div></div>
<div class="tile" style="display:flex;gap:8px"><img src="img/ex/hmi-ai-gesture-lamp.webp" alt="จอไฟควบคุมด้วยท่าทาง ไฟเปิด และท่าล่าสุดคือเขย่า" style="width:150px;height:auto;flex:none;object-fit:contain;background:#0d1117;align-self:flex-start"><div><b class="t">กิจกรรม 2 วาดวงในอากาศเพื่อเปิดไฟ</b><code>hmi-ai-gesture-lamp</code><br><b>ใช้จริง:</b> สั่งโคมไฟโดยไม่ต้องแตะ เวลามือเปียกหรือใส่ถุงมือ (วันนี้เป็นไฟบนจอ)</div></div>
<div class="tile" style="display:flex;gap:8px"><img src="img/course/s03-gate.webp" alt="จอ s04_confidence_gate.py ช่อง AI ตอบว่า ตัวนับ ใช่ ไม่แน่ใจ ไม่ใช่ และบรรทัด K=3 N=5" style="width:150px;height:auto;flex:none;object-fit:contain;background:#0d1117;align-self:flex-start"><div><b class="t">กิจกรรม 3 วัดประตูความมั่นใจด้วยตัวเลข</b><code>s04_confidence_gate.py</code> (ไฟล์ของคอร์ส)<br><b>ใช้จริง:</b> ก่อนให้ AI เตือนคน ต้องรู้ว่ามันเตือนผิดกี่ครั้งใน 10 ครั้ง</div></div>
<div class="tile" style="display:flex;gap:8px"><img src="img/ex/hmi-ai-baby-cry-watch.webp" alt="จอเฝ้าฟังเสียงเด็กร้อง ร้องมา 5 วินาที ยังไม่ถึง 20 วินาที" style="width:150px;height:auto;flex:none;object-fit:contain;background:#0d1117;align-self:flex-start"><div><b class="t">กิจกรรม 4 ปรับตัวเลขให้เข้ากับหน้างาน</b><code>hmi-ai-baby-cry-watch</code> · Scene <code>ai_baby_cry</code><br><b>ใช้จริง:</b> จอเฝ้าห้องเด็ก เตือนพ่อแม่เมื่อร้องนานเกินเกณฑ์</div></div>
<div class="tile" style="display:flex;gap:8px"><img src="img/ex/hmi-ai-machine-vibration.webp" alt="จอสุขภาพเครื่องจักรจากการสั่น คะแนนผิดปกติ" style="width:150px;height:auto;flex:none;object-fit:contain;background:#0d1117;align-self:flex-start"><div><b class="t">เพิ่มเติม A ฟังเครื่องจักรสั่นผิดปกติ</b><code>hmi-ai-machine-vibration</code> · Scene <code>ai_motor_advisory</code><br><b>ใช้จริง:</b> โรงงานเตือนให้ซ่อม แต่คนกับเครื่องเป็นผู้ตัดสินใจหยุด</div></div>
<div class="tile" style="background:#fff8e1;border-color:#ffe082"><b class="t">งานรวม สร้าง AI ที่ตอบว่าไม่แน่ใจได้</b><code>s04_confidence_gate.py</code> + ไฟ LED<br><b>ใช้จริง:</b> อุปกรณ์หน้างานของฉัน ใช่ = เตือน · ไม่แน่ใจ = ให้คนไปดู · ไม่ใช่ = เงียบ</div>
</div>

<div class="timeline">
<div style="flex:20;background:#546e7a"><b>0:00</b>คลิปเพื่อน<br>สุ่มถามสด</div>
<div style="flex:30;background:#8e24aa"><b>0:20</b>โค้ชสาธิต<br>ปูพื้น + ลองเล่น</div>
<div style="flex:75;background:#2e7d32"><b>0:50</b>ลงมือ<br>กิจกรรม 1 → 4</div>
<div style="flex:10;background:#ff9f1c"><b>2:05</b>พัก</div>
<div style="flex:30;background:#c62828"><b>2:15</b>งานรวม<br>ประตูสามทาง</div>
<div style="flex:15;background:#37474f"><b>2:45</b>สรุปท้ายคาบ</div>
</div>

<div class="credit">ภาพจาก BENTO Emulator · ตัวอย่าง hmi-ai-* ใช้ได้เฉพาะ Eva Kit · บอร์ดยังไม่พร้อม ทุกกิจกรรมเริ่มบน Emulator ได้ · ภารกิจ Scene ดูผลในคาบ 9 · <code>ai_baby_cry</code> (<code>hmi-living-scene-mid</code>) · <code>ai_motor_advisory</code> (<code>hmi-industry-scene-mid</code>) · <code>ai_cough_trend</code> (<code>hmi-healthcare-scene-mid</code>) ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 อ่านและรันใน Emulator เท่านั้น ไม่ใช่ตัวอย่าง hmi-ai-*</div>

---

## เริ่มตรงไหนดี เลือกประตูที่ถนัด

<div class="trio anim-in">
<figure><img src="img/course/s03-cough-emulator.webp" alt="BENTO IDE รัน hmi-ai-cough-monitor บน PSoC Edge Eval Kit ใน BENTO Emulator พร้อมแผง EDGE AI จำลอง"><figcaption style="font-size:.8em"><b>ลงมือก่อน</b> เปิด <a href="https://ide.bentoedge.com/?example=hmi-ai-cough-monitor" target="_blank"><code>hmi-ai-cough-monitor</code></a> แล้วกด Run on Emulator ได้เลย</figcaption></figure>
<figure><svg viewBox="0 0 400 240" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:230px;background:#fff;border:1px solid #cfd8dc;border-radius:8px" role="img" aria-label="ภาพย่อประตูความมั่นใจ ใช่ ไม่แน่ใจ ไม่ใช่"><path d="M20 70 H230 M20 140 H230" stroke-width="3" stroke-dasharray="8 6" fill="none" stroke="#90a4ae"/><g font-size="14" fill="#546e7a"><text x="24" y="62">confirm × K ครั้ง</text><text x="24" y="132">enter</text></g><rect x="40" y="150" width="30" height="70" rx="4" fill="#b0bec5"/><rect x="90" y="100" width="30" height="120" rx="4" fill="#ffa726"/><rect x="140" y="50" width="30" height="170" rx="4" fill="#43a047"/><rect x="190" y="40" width="30" height="180" rx="4" fill="#43a047"/><g font-size="20" font-weight="700" text-anchor="middle"><rect x="255" y="30" width="130" height="46" rx="23" fill="#e53935"/><text x="320" y="60" fill="#fff">ใช่</text><rect x="255" y="96" width="130" height="46" rx="23" fill="#fff" stroke="#fb8c00" stroke-width="3"/><text x="320" y="126" fill="#e65100">ไม่แน่ใจ</text><rect x="255" y="162" width="130" height="46" rx="23" fill="#fff" stroke="#43a047" stroke-width="3"/><text x="320" y="192" fill="#2e7d32">ไม่ใช่</text></g></svg><figcaption style="font-size:.8em"><b>อ่านหลักก่อน</b> อ่านหน้า "ประตูความมั่นใจ" หน้าเดียวพอ แล้วค่อยเริ่มกิจกรรม 1</figcaption></figure>
<figure><img src="img/ex/hmi-ai-cough-monitor.webp" alt="จอเฝ้าฟังเสียงไอ"><figcaption style="font-size:.8em"><b>ดูตัวอย่างก่อน</b> ถามตัวเองว่าจอนี้ตอบคำถามอะไรให้คนหน้างาน</figcaption></figure>
</div>

<div class="tip">ถ้าใช้เครื่องมือ AI ช่วยเขียน: ก่อนส่ง ชี้ให้เพื่อนดูได้ว่า 3 บรรทัดสำคัญทำอะไร (หน้าโค้ดวันนี้ติดเลข ① ② ③ ไว้ให้แล้ว)</div>

<div class="no">ติดแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย</div>

---

## ทำไมต้องสนใจ: ห้องพักผู้สูงอายุตอนตีสอง

<div class="cols">
<div class="c55">
<div class="shot"><img src="img/ex/hmi-elder-care-scene-mid.webp" alt="จอเฝ้าระวังบ้านพัก มีแถว Edge AI ตรวจการล้ม เตือนเชือกดึง และตู้เย็นยา"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=hmi-elder-care-scene-mid" target="_blank">hmi-elder-care-scene-mid</a> แถว Edge AI อยู่กลางจอหน้างาน</div>
</div>
<div>

<div class="anim-in">
<p>ผู้ดูแล 1 คน ฟังเสียงไอทุกห้องพร้อมกันไม่ได้</p>
<p>อัดเสียงส่งขึ้นเน็ต ข้อมูลสุขภาพส่วนบุคคล (PDPA) หลุดได้</p>
<p>AI ฟังในบอร์ด แล้วส่งออกแค่ "ไอ 82%"</p>
<p>แต่ถ้าเตือนผิดทุกคืน ผู้ดูแลจะปิดเสียงทิ้ง</p>
</div>

<div class="think">AI ที่ไม่เคยตอบว่าไม่แน่ใจ กับ AI ที่บอกว่า <b>ไม่แน่ใจ ให้คนไปดู</b> คนหน้างานจะไว้ใจตัวไหนมากกว่า</div>

</div>
</div>

<div class="no">ตัวอย่างวันนี้เป็นสาธิตการสอน ไม่ใช่อุปกรณ์การแพทย์ (หัวไฟล์ทุกแถวเขียนไว้)</div>

---

## Edge AI: ตัดสินที่บอร์ด ไม่ส่งข้อมูลดิบขึ้นเน็ต

<div class="fig">
<svg viewBox="0 0 1000 260" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:300px" role="img" aria-label="เสียงจากไมค์เข้าโมเดลในบอร์ด ผ่านประตูความมั่นใจ แล้วออกจากบอร์ดได้เฉพาะคลาสกับคะแนน เสียงดิบถูกกันไว้">
<rect x="150" y="20" width="500" height="190" rx="18" fill="#e3f2fd" stroke="#1e88e5" stroke-width="3"/>
<text x="170" y="50" font-size="19" font-weight="700" fill="#1565c0">ในบอร์ด Eva Kit</text>
<line x1="650" y1="14" x2="650" y2="216" stroke="#1e88e5" stroke-width="6"/>
<g font-size="17" text-anchor="middle"><rect x="190" y="80" width="170" height="90" rx="12" fill="#fff" stroke="#8e24aa" stroke-width="3"/><text x="275" y="118" font-weight="700" fill="#6a1b9a">โมเดล AI</text><text x="275" y="146" fill="#37474f">edge_ai</text><rect x="420" y="80" width="190" height="90" rx="12" fill="#fff" stroke="#f5a623" stroke-width="3"/><text x="515" y="118" font-weight="700" fill="#e65100">ประตูความมั่นใจ</text><text x="515" y="146" fill="#37474f">K ใน N</text></g>
<g transform="translate(70 125)"><rect x="-16" y="-40" width="32" height="56" rx="16" fill="#546e7a"/><path d="M-26 0 a26 26 0 0 0 52 0 M0 26 V44 M-16 44 H16" fill="none" stroke="#546e7a" stroke-width="5"/></g>
<text x="70" y="200" font-size="15" fill="#37474f" text-anchor="middle">ไมค์ / IMU</text>
<rect x="710" y="70" width="270" height="110" rx="14" fill="#e8f5e9" stroke="#2e7d32" stroke-width="3"/>
<text x="845" y="105" font-size="18" font-weight="700" fill="#1b5e20" text-anchor="middle">ออกจากบอร์ดได้</text><text x="845" y="135" font-size="16" fill="#263238" text-anchor="middle">คลาส + คะแนน + ตัวนับ</text>
<g opacity="0"><path d="M-30 0 q7.5 -18 15 0 t15 0 t15 0 t15 0" fill="none" stroke="#1e88e5" stroke-width="4"/><animateMotion dur="8s" repeatCount="indefinite" path="M100 125 H230" keyPoints="0;0;1;1" keyTimes="0;0.05;0.25;1" calcMode="linear"/><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.04;0.05;0.25;0.27;1"/></g>
<g opacity="0"><path d="M-30 0 q7.5 -18 15 0 t15 0 t15 0 t15 0" fill="none" stroke="#1e88e5" stroke-width="4"/><animateMotion dur="8s" repeatCount="indefinite" path="M360 195 H640" keyPoints="0;0;1;1" keyTimes="0;0.30;0.48;1" calcMode="linear"/><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.29;0.30;0.48;0.60;1"/></g>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.48;0.49;0.70;0.72"/><g stroke="#c62828" stroke-width="6"><path d="M636 181 l28 28 M664 181 l-28 28"/></g><text x="650" y="240" font-size="15" font-weight="700" fill="#c62828" text-anchor="middle">เสียงดิบไม่ออก</text></g>
<g opacity="0"><rect x="-48" y="-17" width="96" height="34" rx="17" fill="#fff" stroke="#2e7d32" stroke-width="3"/><text y="6" font-size="16" font-weight="700" fill="#1b5e20" text-anchor="middle">ไอ 82%</text><animateMotion dur="8s" repeatCount="indefinite" path="M515 60 H845" keyPoints="0;0;1;1" keyTimes="0;0.55;0.85;1" calcMode="linear"/><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.54;0.55;0.97;1"/></g>
<text x="20" y="250" font-size="16" fill="#263238">วันนี้ SCENE_IP ว่าง จึงไม่มีอะไรออกจากบอร์ดเลย · คาบ 9 ต่อ Scene แล้วจะออกเฉพาะกล่องเขียว</text>
</svg>
</div>

เสียงจากไมค์และค่า IMU ดิบอยู่ในบอร์ดเท่านั้น สิ่งที่ออกได้คือคำตอบที่ผ่านประตูแล้ว

<div class="credit">ส่วน SECURITY บนหัวไฟล์ <a href="https://ide.bentoedge.com/?example=hmi-ai-cough-monitor" target="_blank">hmi-ai-cough-monitor</a></div>

---

<!-- video:Y1qwcPqxkp0 -->
## ดูวิดีโอ: What is TinyML?

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/Y1qwcPqxkp0" title="What is TinyML?" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>What is TinyML?</b><br>ช่อง Arm® · ราว 6 นาที<br><a href="https://www.youtube.com/watch?v=Y1qwcPqxkp0" target="_blank" rel="noopener">youtube.com/watch?v=Y1qwcPqxkp0</a></p>
<p><b>ดูอะไร:</b> ดูว่าโมเดลเล็กพอจะรันบนไมโครคอนโทรลเลอร์ และตัดสินใจได้โดยไม่ต้องส่งข้อมูลดิบขึ้นเน็ต</p>
<p><b>ดูแล้วตอบ:</b> ทำไมการตัดสินที่บอร์ดจึงช่วยเรื่องความเป็นส่วนตัวในห้องผู้สูงอายุ</p>
</div>
</div>

---

<!-- /video:Y1qwcPqxkp0 -->

<!-- _class: sec -->

<div class="when">0:20 – 0:50 · โค้ชสาธิต + ลองเล่น</div>

# ปูพื้นก่อนลงมือ: สี่ภาพของการตัดสิน

<div class="anim-in">
<table class="prep" style="width:100%;table-layout:fixed;border-collapse:collapse;font-size:.66em;line-height:1.25;color:#fff">
<thead><tr><th style="width:17%">ภาพ</th><th style="width:27%">โค้ชทำ (1 นาที)</th><th style="width:29%">ผู้เรียนลอง (3 นาที)</th><th style="width:27%">ได้อะไร</th></tr></thead>
<tbody>
<tr><td><b>ต่อจากคาบ 3</b></td><td>ทวนว่าคาบ 3 Eva Kit ตัดสินจากเซนเซอร์ด้วยเกณฑ์เดียวและสองเกณฑ์ (hysteresis) ถามห้องว่า "ถ้าค่าแกว่งรอบเส้น เกณฑ์เดียวพังอย่างไร"</td><td>เปิด <code>aiot-s12-01-state-machine</code> จากกิจกรรม 4 ของคาบ 3 หา <code>level_of</code> แล้วตอบว่าโค้ดเช็กสถานะไล่จากข้อไหนก่อน</td><td>วันนี้เพิ่มขั้นถัดไปของบันได: ต้องค้างหลายรอบ เทียบเส้นฐาน และให้โมเดลในบอร์ดตอบว่า "ไม่แน่ใจ" ได้</td></tr>
<tr><td><b>1 บันไดตัดสิน 6 ขั้น</b></td><td>ชี้บันได 6 ขั้น ถามห้องว่า "งานเราควรเริ่มที่ขั้นไหน"</td><td>เปิด <code>aiot-s12-02-confirm-n</code> ดูป้าย "เชื่อทันที" กับ "ยืนยัน 3 รอบ" ตอนค่ากระโดดวูบเดียว</td><td>เลือกขั้นต่ำสุดที่แก้ปัญหาได้ และรู้ว่ายืนยันซ้ำกันเตือนผิดแลกกับตอบช้าลง</td></tr>
<tr><td><b>2 กรองก่อนตัดสิน</b></td><td>ชี้สัญญาณรบกวน 3 รูป ถามห้องว่า "ตัดสินจากค่าดิบ คือตัดสินจากอะไร"</td><td>เปิด <code>aiot-s07-01-imu-vibration-monitor</code> รอเส้นฐาน แล้วกด Shake ดูตัวเลข "กี่เท่าของเส้นฐาน"</td><td>วัดการสั่นเป็น "กี่เท่าของปกติ" เทียบข้ามเครื่องได้ ไม่ต้องจำค่าดิบ</td></tr>
<tr><td><b>3 สามระดับ + ช่องว่าง</b></td><td>ชี้ช่องกลางในภาพ ถามห้องว่า "ถ้าไม่แน่ใจ ควรสั่งอะไร"</td><td>เปิด <code>hmi-ai-baby-cry-watch</code> หา <code>ALERT_MS</code> กับ <code>END_MS</code> ตอบว่าร้อง 10 วินาทีแล้วเงียบ จอควรทำอะไร</td><td>ออกแบบให้ยังไม่เตือนจนกว่าจะแน่ใจพอ ไม่ปลุกคนโดยไม่จำเป็น</td></tr>
<tr><td><b>4 ประตูความมั่นใจ</b></td><td>เปิด <code>hmi-ai-cough-monitor</code> บนบอร์ดจริง (ไม่พร้อมใช้ Emulator) ชี้ <code>K, N</code> กับ <code>DEF_TH</code></td><td>เปิดตัวเดียวกันบน Emulator หาบรรทัด 69 กับ 72 แล้วจับคู่สามสถานะบนจอกับ ไม่ใช่ · ไม่แน่ใจ · ใช่</td><td>อ่านผล AI เป็น ใช่ / ไม่แน่ใจ / ไม่ใช่ และไม่เชื่อคะแนนสูงครั้งเดียว</td></tr>
</tbody></table>
<p style="font-size:.8em;margin-top:.5em">รวมราว 20 นาที · วิดีโอ 2 เรื่อง ดูเป็นการบ้าน</p>
</div>

---

## บันไดตัดสิน 6 ขั้น: ใช้ขั้นที่ต่ำที่สุดที่ได้ผล

<div class="anim-in" style="display:flex;align-items:flex-end;gap:8px;height:400px;margin-top:.2em">
<div style="flex:1;height:56%;background:#e3f2fd;border-top:5px solid #1e88e5;border-radius:10px 10px 0 0;padding:6px;font-size:.56em;line-height:1.25"><b style="font-size:1.25em">1 เกณฑ์เดียว</b><br>ค่านิ่ง ไม่แกว่งใกล้เส้น<img src="img/ex/aiot-s08-02-mic-sound-level-meter.webp" alt="เครื่องวัดเสียงเกณฑ์ QUIET" style="width:100%;margin-top:6px;border-radius:6px;filter:none">คาบ 3 · QUIET</div>
<div style="flex:1;height:64%;background:#e3f2fd;border-top:5px solid #1e88e5;border-radius:10px 10px 0 0;padding:6px;font-size:.56em;line-height:1.25"><b style="font-size:1.25em">2 hysteresis</b><br>ค่าแกว่งรอบเส้น<img src="img/ex/aiot-s12-06-sense-decide-act-report.webp" alt="สองเกณฑ์เปิดปิดพัดลม" style="width:100%;margin-top:6px;border-radius:6px;filter:none">คาบ 3 · HYST</div>
<div style="flex:1;height:72%;background:#ede7f6;border-top:5px solid #5e35b1;border-radius:10px 10px 0 0;padding:6px;font-size:.56em;line-height:1.25"><b style="font-size:1.25em">3 ต้องค้าง N รอบ</b><br>มีหนามสั้น ๆ หลอก · แลก: ช้าลง<img src="img/ex/aiot-s12-02-confirm-n.webp" alt="ยืนยันสามรอบก่อนเชื่อ" style="width:100%;margin-top:6px;border-radius:6px;filter:none">ลองเล่นถัดไป</div>
<div style="flex:1;height:80%;background:#e3f2fd;border-top:5px solid #1e88e5;border-radius:10px 10px 0 0;padding:6px;font-size:.56em;line-height:1.25"><b style="font-size:1.25em">4 เครื่องสถานะ</b><br>ต้องจำว่าอยู่ขั้นไหน<img src="img/ex/aiot-s12-01-state-machine.webp" alt="เครื่องสถานะสามสถานะ" style="width:100%;margin-top:6px;border-radius:6px;filter:none">คาบ 3 · กิจกรรม 4</div>
<div style="flex:1;height:88%;background:#ede7f6;border-top:5px solid #5e35b1;border-radius:10px 10px 0 0;padding:6px;font-size:.56em;line-height:1.25"><b style="font-size:1.25em">5 เทียบเส้นฐาน</b><br>"ปกติ" แต่ละที่ไม่เท่ากัน · แลก: ต้องเก็บข้อมูลก่อน<img src="img/ex/aiot-s07-01-imu-vibration-monitor.webp" alt="การสั่นเป็นกี่เท่าของเส้นฐาน" style="width:100%;margin-top:6px;border-radius:6px;filter:none">ลองเล่นถัดไป</div>
<div style="flex:1;height:100%;background:#fff3e0;border-top:5px solid #ef6c00;border-radius:10px 10px 0 0;padding:6px;font-size:.56em;line-height:1.25"><b style="font-size:1.25em">6 AI + ประตู</b><br>รูปแบบซับซ้อนเกินเขียนกฎเอง · แลก: ต้องตอบ "ไม่แน่ใจ" ได้<img src="img/ex/hmi-ai-cough-monitor.webp" alt="โมเดลนับเสียงไอ" style="width:100%;margin-top:6px;border-radius:6px;filter:none"><b>วันนี้</b></div>
</div>

<div class="credit">ภาพจาก BENTO Emulator</div>

---

## ลองเล่น ขั้น 3: ต้องเห็นติดกันกี่รอบถึงจะเชื่อ

<div class="play">
<div>
<div class="shot tall"><img src="img/ex/aiot-s12-02-confirm-n.webp" alt="จอเทียบเชื่อทันทีกับยืนยันสามรอบ และจำนวนครั้งที่เปลี่ยน"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=aiot-s12-02-confirm-n" target="_blank">aiot-s12-02-confirm-n</a> (ไฟล์นี้สร้างค่าเอง รันใน Emulator ได้ทันที)</div>
</div>
<div>
<ol class="steps">
<li><span>เปิด <a href="https://ide.bentoedge.com/?example=aiot-s12-02-confirm-n" target="_blank"><code>aiot-s12-02-confirm-n</code></a> (<b>Examples</b> → <b>Search examples...</b> → การ์ด → <b>Open in Python</b>)<br>กด <b>Run on Emulator</b></span></li>
<li><span>ดูป้ายซ้าย "เชื่อทันที" กับป้ายขวา "ยืนยัน 3 รอบ" ตอนค่ากระโดดวูบเดียว</span></li>
<li><span>นับว่าป้ายไหนเปลี่ยนบ่อยกว่า</span></li>
<li><span>อ่าน <code>CONFIRM_N = 3</code> กับ <code>LOOP_MS = 250</code> แล้วคิดว่าช้าไปกี่วินาที</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ค่ากระโดดวูบเดียว ป้ายซ้ายแดง ป้ายขวายังเขียว ราคาที่จ่ายคือช้าลง 3 × 250 ms = 0.75 วินาที · AI วันนี้ใช้ขั้นนี้ในรูป K ใน N คือต้องเห็น K ครั้งจาก N ผลล่าสุด <b>ไม่ต้องติดกัน</b> (ไฟล์นี้นับติดกัน ต่างจากไฟล์ AI)</div>
</div>
</div>

---

## กรองก่อนตัดสิน: สัญญาณรบกวนมี 3 รูป

<div class="fig">
<svg viewBox="0 0 1000 285" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:330px" role="img" aria-label="สัญญาณรบกวนสามรูป แกว่งรอบค่าจริงแก้ด้วย EMA หนามสั้นแก้ด้วย Median ฐานเลื่อนแก้ด้วยการลบเส้นฐาน">
<rect x="12" y="10" width="306" height="270" rx="12" fill="#f7f9fb" stroke="#cfd8dc"/>
<text x="20" y="36" font-size="18" font-weight="700" fill="#263238">แกว่งรอบค่าจริง</text>
<text x="20" y="58" font-size="13" fill="#78909c">ลูกบิด · คะแนน AI</text>
<polyline points="20.0,147.0 26.2,142.5 32.3,127.2 38.5,146.4 44.7,144.7 50.9,141.3 57.0,158.2 63.2,144.5 69.4,139.5 75.5,132.7 81.7,162.0 87.9,153.3 94.0,162.2 100.2,132.0 106.4,136.9 112.6,164.2 118.7,124.7 124.9,125.5 131.1,138.5 137.2,140.1 143.4,159.4 149.6,165.4 155.7,143.8 161.9,163.5 168.1,158.0 174.3,155.8 180.4,164.7 186.6,146.5 192.8,147.5 198.9,130.6 205.1,144.2 211.3,139.1 217.4,145.0 223.6,138.2 229.8,146.8 236.0,154.3 242.1,124.1 248.3,124.2 254.5,130.7 260.6,136.3 266.8,152.8 273.0,156.4 279.1,153.9 285.3,163.1 291.5,133.8 297.7,149.2 303.8,130.4 310.0,149.8" fill="none" stroke="#b0bec5" stroke-width="2.5"/>
<polyline points="20.0,147.0 26.2,146.1 32.3,142.3 38.5,143.1 44.7,143.4 50.9,143.0 57.0,146.1 63.2,145.8 69.4,144.5 75.5,142.1 81.7,146.1 87.9,147.6 94.0,150.5 100.2,146.8 106.4,144.8 112.6,148.7 118.7,143.9 124.9,140.2 131.1,139.9 137.2,139.9 143.4,143.8 149.6,148.1 155.7,147.3 161.9,150.5 168.1,152.0 174.3,152.8 180.4,155.2 186.6,153.4 192.8,152.3 198.9,147.9 205.1,147.2 211.3,145.6 217.4,145.5 223.6,144.0 229.8,144.6 236.0,146.5 242.1,142.0 248.3,138.5 254.5,136.9 260.6,136.8 266.8,140.0 273.0,143.3 279.1,145.4 285.3,148.9 291.5,145.9 297.7,146.5 303.8,143.3 310.0,144.6" fill="none" stroke="#1565c0" stroke-width="4"/>
<rect x="20" y="238" width="20" height="5" fill="#1565c0"/><text x="46" y="246" font-size="13" fill="#37474f">EMA</text>
<text x="20" y="270" font-size="15" font-weight="700" fill="#124e78">แก้ด้วย EMA</text>
<g><animateMotion dur="8s" repeatCount="indefinite" path="M0 0 H294" keyPoints="0;1;1" keyTimes="0;0.92;1" calcMode="linear"/><rect x="20" y="64" width="334" height="162" fill="#fff" opacity=".82"/><line x1="20" y1="64" x2="20" y2="226" stroke="#124e78" stroke-width="2" stroke-dasharray="5 5"/></g>
<rect x="342" y="10" width="306" height="270" rx="12" fill="#f7f9fb" stroke="#cfd8dc"/>
<text x="350" y="36" font-size="18" font-weight="700" fill="#263238">หนามสั้น ๆ</text>
<text x="350" y="58" font-size="13" fill="#78909c">สายหลวม · ไฟกระชาก</text>
<polyline points="350.0,140.9 356.2,141.9 362.3,149.5 368.5,147.6 374.7,141.3 380.9,145.3 387.0,140.7 393.2,145.9 399.4,148.8 405.5,143.8 411.7,142.5 417.9,147.1 424.0,148.7 430.2,146.5 436.4,140.8 442.6,142.7 448.7,148.4 454.9,147.3 461.1,76.0 467.2,149.0 473.4,142.3 479.6,147.9 485.7,144.5 491.9,145.5 498.1,147.8 504.3,142.9 510.4,148.3 516.6,143.7 522.8,148.5 528.9,145.7 535.1,147.6 541.3,147.1 547.4,140.8 553.6,142.3 559.8,82.0 566.0,141.5 572.1,147.6 578.3,146.0 584.5,141.8 590.6,143.7 596.8,148.6 603.0,140.6 609.1,147.6 615.3,147.2 621.5,142.5 627.7,146.5 633.8,146.8 640.0,148.8" fill="none" stroke="#b0bec5" stroke-width="2.5"/>
<polyline points="350.0,140.9 356.2,141.1 362.3,142.8 368.5,143.7 374.7,143.2 380.9,143.7 387.0,143.1 393.2,143.6 399.4,144.7 405.5,144.5 411.7,144.1 417.9,144.7 424.0,145.5 430.2,145.7 436.4,144.7 442.6,144.3 448.7,145.1 454.9,145.6 461.1,131.7 467.2,135.1 473.4,136.6 479.6,138.8 485.7,140.0 491.9,141.1 498.1,142.4 504.3,142.5 510.4,143.7 516.6,143.7 522.8,144.6 528.9,144.8 535.1,145.4 541.3,145.7 547.4,144.7 553.6,144.2 559.8,131.8 566.0,133.7 572.1,136.5 578.3,138.4 584.5,139.1 590.6,140.0 596.8,141.7 603.0,141.5 609.1,142.7 615.3,143.6 621.5,143.4 627.7,144.0 633.8,144.6 640.0,145.4" fill="none" stroke="#ffa726" stroke-width="4" stroke-dasharray="6 5"/>
<polyline points="350.0,141.9 356.2,141.9 362.3,141.9 368.5,145.3 374.7,145.3 380.9,145.3 387.0,145.3 393.2,145.3 399.4,143.8 405.5,145.9 411.7,147.1 417.9,146.5 424.0,146.5 430.2,146.5 436.4,146.5 442.6,146.5 448.7,142.7 454.9,147.3 461.1,147.3 467.2,147.3 473.4,144.5 479.6,145.5 485.7,145.5 491.9,145.5 498.1,145.5 504.3,145.5 510.4,147.8 516.6,145.7 522.8,147.6 528.9,147.1 535.1,147.1 541.3,145.7 547.4,142.3 553.6,141.5 559.8,141.5 566.0,142.3 572.1,141.8 578.3,143.7 584.5,146.0 590.6,143.7 596.8,143.7 603.0,147.2 609.1,147.2 615.3,146.5 621.5,146.8 627.7,146.8 633.8,146.5 640.0,146.8" fill="none" stroke="#2e7d32" stroke-width="4"/>
<rect x="350" y="238" width="20" height="5" fill="#ffa726"/><text x="376" y="246" font-size="13" fill="#37474f">EMA ยังโดนดึง</text>
<rect x="500" y="238" width="20" height="5" fill="#2e7d32"/><text x="526" y="246" font-size="13" fill="#37474f">Median</text>
<text x="350" y="270" font-size="15" font-weight="700" fill="#124e78">แก้ด้วย Median</text>
<g><animateMotion dur="8s" repeatCount="indefinite" path="M0 0 H294" keyPoints="0;1;1" keyTimes="0;0.92;1" calcMode="linear"/><rect x="350" y="64" width="334" height="162" fill="#fff" opacity=".82"/><line x1="350" y1="64" x2="350" y2="226" stroke="#124e78" stroke-width="2" stroke-dasharray="5 5"/></g>
<rect x="672" y="10" width="306" height="270" rx="12" fill="#f7f9fb" stroke="#cfd8dc"/>
<text x="680" y="36" font-size="18" font-weight="700" fill="#263238">ฐานเลื่อน</text>
<text x="680" y="58" font-size="13" fill="#78909c">แดดเช้า-บ่าย · ตัวเซนเซอร์อุ่น</text>
<polyline points="680.0,177.5 686.2,173.4 692.3,174.3 698.5,171.0 704.7,171.3 710.9,169.7 717.0,165.5 723.2,167.3 729.4,165.6 735.5,162.7 741.7,165.7 747.9,164.8 754.0,159.1 760.2,158.6 766.4,160.9 772.6,160.1 778.7,155.7 784.9,153.4 791.1,156.7 797.2,151.1 803.4,150.4 809.6,150.9 815.7,150.9 821.9,151.7 828.1,151.0 834.3,144.3 840.4,147.5 846.6,143.6 852.8,145.2 858.9,140.7 865.1,107.9 871.3,108.6 877.4,108.2 883.6,103.8 889.8,106.6 896.0,137.5 902.1,134.4 908.3,131.6 914.5,131.9 920.6,132.8 926.8,127.8 933.0,131.0 939.1,131.0 945.3,128.4 951.5,126.2 957.7,127.4 963.8,125.6 970.0,123.3" fill="none" stroke="#b0bec5" stroke-width="2.5"/>
<polyline points="680.0,210.5 686.2,207.5 692.3,209.5 698.5,207.4 704.7,208.8 710.9,208.3 717.0,205.2 723.2,208.1 729.4,207.6 735.5,205.8 741.7,209.9 747.9,210.1 754.0,205.5 760.2,206.1 766.4,209.5 772.6,209.9 778.7,206.6 784.9,205.4 791.1,209.8 797.2,205.3 803.4,205.7 809.6,207.4 815.7,208.5 821.9,210.4 828.1,210.8 834.3,205.2 840.4,209.6 846.6,206.8 852.8,209.5 858.9,206.1 865.1,174.4 871.3,176.2 877.4,176.9 883.6,173.7 889.8,177.6 896.0,209.6 902.1,207.6 908.3,205.9 914.5,207.3 920.6,209.3 926.8,205.5 933.0,209.8 939.1,210.9 945.3,209.4 951.5,208.3 957.7,210.6 963.8,209.9 970.0,208.8" fill="none" stroke="#6a1b9a" stroke-width="4"/>
<rect x="680" y="238" width="20" height="5" fill="#6a1b9a"/><text x="706" y="246" font-size="13" fill="#37474f">ค่า − เส้นฐาน</text>
<text x="680" y="270" font-size="15" font-weight="700" fill="#124e78">แก้ด้วยการลบเส้นฐาน</text>
<g><animateMotion dur="8s" repeatCount="indefinite" path="M0 0 H294" keyPoints="0;1;1" keyTimes="0;0.92;1" calcMode="linear"/><rect x="680" y="64" width="334" height="162" fill="#fff" opacity=".82"/><line x1="680" y1="64" x2="680" y2="226" stroke="#124e78" stroke-width="2" stroke-dasharray="5 5"/></g>
</svg>
</div>

ถ้าตัดสินจากค่าดิบ เราก็กำลังตัดสินจากสัญญาณรบกวน ต้องกรองให้ตรงรูปก่อน คะแนนของ AI ก็แกว่งแบบรูปซ้ายเหมือนกัน

<div class="credit">เส้นในภาพเป็นตัวอย่าง</div>

---

## ลองเล่น: การสั่นวัดเป็น "กี่เท่าของเส้นฐาน"

<div class="play">
<div>
<div class="shot tall"><img src="img/ex/aiot-s07-01-imu-vibration-monitor.webp" alt="จอเฝ้าการสั่นของเครื่องจักร กราฟ RMS เส้นเกณฑ์สองเส้น และกี่เท่าของเส้นฐาน"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=aiot-s07-01-imu-vibration-monitor" target="_blank">aiot-s07-01-imu-vibration-monitor</a></div>
</div>
<div>
<ol class="steps">
<li><span>เปิด <a href="https://ide.bentoedge.com/?example=aiot-s07-01-imu-vibration-monitor" target="_blank"><code>aiot-s07-01-imu-vibration-monitor</code></a> (<b>Examples</b> → <b>Search examples...</b> → การ์ด → <b>Open in Python</b>)<br>กด <b>Run on Emulator</b></span></li>
<li><span>ปล่อยให้เก็บเส้นฐาน 3 หน้าต่างแรกก่อน</span></li>
<li><span>ในแผง <b>HW</b> กด <b>Shake</b><br>ดูเส้น RMS กับตัวเลขขวามือ</span></li>
<li><span>อ่านกับดักบนหัวไฟล์: เส้นฐานต้องเก็บตอนเครื่องเดินปกติ</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ตัวเลขบอกเป็น "กี่เท่าของเส้นฐาน" ไม่ใช่ค่าดิบ จึงเทียบข้ามเครื่องได้ · ค่าเฉลี่ยของการสั่นเป็นศูนย์ จึงต้องใช้ RMS (ยกกำลังสอง หาค่าเฉลี่ย แล้วถอดราก)</div>
</div>
</div>

---

## สามระดับ + ช่องว่าง: ใกล้พอแล้ว ไม่ต้องสั่ง

<div class="fig">
<svg viewBox="0 0 1000 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:330px" role="img" aria-label="ตัวควบคุมสามระดับมีช่องกลางที่ไม่สั่งอะไร เหมือนช่องไม่แน่ใจของ AI ระหว่าง enter กับ confirm">
<text x="110" y="22" font-size="18" font-weight="700" fill="#263238" text-anchor="middle">ระดับน้ำในถัง</text>
<rect x="70" y="40" width="80" height="230" rx="10" fill="#eceff1" stroke="#90a4ae" stroke-width="2"/>
<rect x="70" y="115" width="80" height="70" fill="#fff59d" opacity=".8"/>
<rect x="170" y="58" width="170" height="40" rx="10" fill="#fff" stroke="#ef9a9a" stroke-width="2"/>
<g opacity="0"><animate attributeName="opacity" dur="11s" repeatCount="indefinite" calcMode="discrete" values="0;0;0;0;0;0;1;1;0;0;0" keyTimes="0.000;0.100;0.200;0.300;0.400;0.500;0.600;0.700;0.800;0.900;1.000"/><rect x="170" y="58" width="170" height="40" rx="10" fill="#ef9a9a"/></g>
<text x="255" y="84" font-size="17" font-weight="700" fill="#263238" text-anchor="middle">ปิดลง</text>
<rect x="170" y="130" width="170" height="40" rx="10" fill="#fff" stroke="#fff176" stroke-width="2"/>
<g opacity="0"><animate attributeName="opacity" dur="11s" repeatCount="indefinite" calcMode="discrete" values="0;0;1;1;1;1;0;0;1;0;0" keyTimes="0.000;0.100;0.200;0.300;0.400;0.500;0.600;0.700;0.800;0.900;1.000"/><rect x="170" y="130" width="170" height="40" rx="10" fill="#fff176"/></g>
<text x="255" y="156" font-size="17" font-weight="700" fill="#263238" text-anchor="middle">หยุด</text>
<rect x="170" y="208" width="170" height="40" rx="10" fill="#fff" stroke="#90caf9" stroke-width="2"/>
<g opacity="0"><animate attributeName="opacity" dur="11s" repeatCount="indefinite" calcMode="discrete" values="1;1;0;0;0;0;0;0;0;1;1" keyTimes="0.000;0.100;0.200;0.300;0.400;0.500;0.600;0.700;0.800;0.900;1.000"/><rect x="170" y="208" width="170" height="40" rx="10" fill="#90caf9"/></g>
<text x="255" y="234" font-size="17" font-weight="700" fill="#263238" text-anchor="middle">เปิดเพิ่ม</text>
<g><animateTransform attributeName="transform" type="translate" dur="11s" repeatCount="indefinite" values="0 90;0 90;0 65;0 65;0 25;0 25;0 0;0 0;0 -25;0 -25;0 10;0 10;0 -60;0 -60;0 -80;0 -80;0 -10;0 -10;0 80;0 80;0 90" keyTimes="0;0.070;0.100;0.170;0.200;0.270;0.300;0.370;0.400;0.470;0.500;0.570;0.600;0.670;0.700;0.770;0.800;0.870;0.900;0.970;1.000"/><path d="M52 150 h116" stroke="#124e78" stroke-width="5"/><circle cx="110" cy="150" r="11" fill="#124e78"/></g>
<text x="600" y="22" font-size="18" font-weight="700" fill="#263238" text-anchor="middle">คะแนน AI</text>
<rect x="560" y="40" width="80" height="230" rx="10" fill="#eceff1" stroke="#90a4ae" stroke-width="2"/>
<rect x="560" y="115" width="80" height="70" fill="#fff59d" opacity=".8"/>
<rect x="660" y="58" width="170" height="40" rx="10" fill="#fff" stroke="#ef9a9a" stroke-width="2"/>
<g opacity="0"><animate attributeName="opacity" dur="11s" repeatCount="indefinite" calcMode="discrete" values="0;0;0;0;0;0;1;1;0;0;0" keyTimes="0.000;0.100;0.200;0.300;0.400;0.500;0.600;0.700;0.800;0.900;1.000"/><rect x="660" y="58" width="170" height="40" rx="10" fill="#ef9a9a"/></g>
<text x="745" y="84" font-size="17" font-weight="700" fill="#263238" text-anchor="middle">ใช่</text>
<rect x="660" y="130" width="170" height="40" rx="10" fill="#fff" stroke="#ffcc80" stroke-width="2"/>
<g opacity="0"><animate attributeName="opacity" dur="11s" repeatCount="indefinite" calcMode="discrete" values="0;0;1;1;1;1;0;0;1;0;0" keyTimes="0.000;0.100;0.200;0.300;0.400;0.500;0.600;0.700;0.800;0.900;1.000"/><rect x="660" y="130" width="170" height="40" rx="10" fill="#ffcc80"/></g>
<text x="745" y="156" font-size="17" font-weight="700" fill="#263238" text-anchor="middle">ไม่แน่ใจ</text>
<rect x="660" y="208" width="170" height="40" rx="10" fill="#fff" stroke="#a5d6a7" stroke-width="2"/>
<g opacity="0"><animate attributeName="opacity" dur="11s" repeatCount="indefinite" calcMode="discrete" values="1;1;0;0;0;0;0;0;0;1;1" keyTimes="0.000;0.100;0.200;0.300;0.400;0.500;0.600;0.700;0.800;0.900;1.000"/><rect x="660" y="208" width="170" height="40" rx="10" fill="#a5d6a7"/></g>
<text x="745" y="234" font-size="17" font-weight="700" fill="#263238" text-anchor="middle">ไม่ใช่</text>
<g><animateTransform attributeName="transform" type="translate" dur="11s" repeatCount="indefinite" values="0 90;0 90;0 65;0 65;0 25;0 25;0 0;0 0;0 -25;0 -25;0 10;0 10;0 -60;0 -60;0 -80;0 -80;0 -10;0 -10;0 80;0 80;0 90" keyTimes="0;0.070;0.100;0.170;0.200;0.270;0.300;0.370;0.400;0.470;0.500;0.570;0.600;0.670;0.700;0.770;0.800;0.870;0.900;0.970;1.000"/><path d="M542 150 h116" stroke="#124e78" stroke-width="5"/><circle cx="600" cy="150" r="11" fill="#124e78"/></g>
<text x="110" y="292" font-size="14" fill="#78909c" text-anchor="middle">แถบเหลือง = ใกล้พอแล้ว</text>
<text x="600" y="292" font-size="14" fill="#78909c" text-anchor="middle">enter ถึง confirm</text>
<path d="M395 150 H470" stroke="#90a4ae" stroke-width="3" stroke-dasharray="6 5"/><text x="432" y="138" font-size="15" fill="#546e7a" text-anchor="middle">ความคิดเดียวกัน</text>
</svg>
</div>

ตัวควบคุมที่ดีต้องรู้ว่า "ใกล้พอแล้ว" ช่องกลางกันวาล์วสั่นไปมา · AI ก็มีช่องกลางเหมือนกัน คือ "ไม่แน่ใจ" ไม่สั่งอะไร ให้คนไปดู

---

## ลองเล่น: ช่องกลางของเสียงเด็กร้อง

<div class="play">
<div>
<div class="shot tall"><img src="img/ex/hmi-ai-baby-cry-watch.webp" alt="จอเฝ้าฟังเสียงเด็กร้อง ร้องไห้ ร้องมา 5 วินาที ยังไม่ถึง 20 วินาที"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=hmi-ai-baby-cry-watch" target="_blank">hmi-ai-baby-cry-watch</a></div>
</div>
<div>
<ol class="steps">
<li><span>เปิด <a href="https://ide.bentoedge.com/?example=hmi-ai-baby-cry-watch" target="_blank"><code>hmi-ai-baby-cry-watch</code></a> (<b>Examples</b> → <b>Search examples...</b> → การ์ด → <b>Open in Python</b>)<br>ปล่อย <code>SCENE_IP = ""</code> ว่างไว้<br>กด <b>Run on Emulator</b></span></li>
<li><span>ดูบรรทัด "ร้องมา __ วินาที" กับ "ยังไม่ถึง 20 วินาที"</span></li>
<li><span>หา <code>ALERT_MS</code> กับ <code>END_MS</code> ใต้ <code># ===== ตั้งค่า</code></span></li>
<li><span>ตอบ: ร้อง 10 วินาทีแล้วเงียบ จอควรทำอะไร</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ร้องแล้วแต่ยังไม่นานพอ คือช่องกลาง ยังไม่เตือน · เงียบนานพอจึงนับว่าจบรอบร้อง</div>
</div>
</div>

---

## ประตูความมั่นใจ: ใช่ ไม่แน่ใจ หรือไม่ใช่

<div class="fig">
<svg viewBox="0 0 1000 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:360px" role="img" aria-label="คะแนน AI เข้ามาทีละผล ประตูดู 5 ผลล่าสุด ถึง confirm ครบ 3 ครั้งจึงตอบใช่ ระหว่างนั้นตอบไม่แน่ใจ">
<line x1="110" y1="130" x2="690" y2="130" stroke="#2e7d32" stroke-width="2.5" stroke-dasharray="8 6"/>
<line x1="110" y1="180" x2="690" y2="180" stroke="#ef6c00" stroke-width="2.5" stroke-dasharray="8 6"/>
<g font-size="15" font-weight="700" text-anchor="end"><text x="104" y="135" fill="#2e7d32">confirm 65</text><text x="104" y="185" fill="#ef6c00">enter 40</text></g>
<line x1="110" y1="260" x2="690" y2="260" stroke="#90a4ae" stroke-width="2"/>
<rect x="130" y="224" width="32" height="36" rx="4" fill="#b0bec5"/>
<text x="146" y="218" font-size="13" fill="#37474f" text-anchor="middle">18</text>
<rect x="176" y="200" width="32" height="60" rx="4" fill="#b0bec5"/>
<text x="192" y="194" font-size="13" fill="#37474f" text-anchor="middle">30</text>
<rect x="222" y="168" width="32" height="92" rx="4" fill="#ffa726"/>
<text x="238" y="162" font-size="13" fill="#37474f" text-anchor="middle">46</text>
<rect x="268" y="116" width="32" height="144" rx="4" fill="#43a047"/>
<text x="284" y="110" font-size="13" fill="#37474f" text-anchor="middle">72</text>
<rect x="314" y="150" width="32" height="110" rx="4" fill="#ffa726"/>
<text x="330" y="144" font-size="13" fill="#37474f" text-anchor="middle">55</text>
<rect x="360" y="120" width="32" height="140" rx="4" fill="#43a047"/>
<text x="376" y="114" font-size="13" fill="#37474f" text-anchor="middle">70</text>
<rect x="406" y="98" width="32" height="162" rx="4" fill="#43a047"/>
<text x="422" y="92" font-size="13" fill="#37474f" text-anchor="middle">81</text>
<rect x="452" y="106" width="32" height="154" rx="4" fill="#43a047"/>
<text x="468" y="100" font-size="13" fill="#37474f" text-anchor="middle">77</text>
<rect x="498" y="164" width="32" height="96" rx="4" fill="#ffa726"/>
<text x="514" y="158" font-size="13" fill="#37474f" text-anchor="middle">48</text>
<rect x="544" y="194" width="32" height="66" rx="4" fill="#b0bec5"/>
<text x="560" y="188" font-size="13" fill="#37474f" text-anchor="middle">33</text>
<rect x="590" y="216" width="32" height="44" rx="4" fill="#b0bec5"/>
<text x="606" y="210" font-size="13" fill="#37474f" text-anchor="middle">22</text>
<rect x="636" y="230" width="32" height="30" rx="4" fill="#b0bec5"/>
<text x="652" y="224" font-size="13" fill="#37474f" text-anchor="middle">15</text>
<text x="400" y="284" font-size="14" fill="#546e7a" text-anchor="middle">คะแนนของคลาสไอ ผลใหม่ทุก 100 ms (POLL_MS)</text>
<g><animateMotion dur="12s" repeatCount="indefinite" path="M0 0 H556" keyPoints="0;1;1" keyTimes="0;0.92;1" calcMode="linear"/><rect x="126" y="40" width="596" height="222" fill="#fff" opacity=".82"/><line x1="126" y1="40" x2="126" y2="262" stroke="#124e78" stroke-width="2" stroke-dasharray="5 5"/></g>
<g><animateTransform attributeName="transform" type="translate" dur="12s" repeatCount="indefinite" calcMode="discrete" values="0 0;0 0;0 0;0 0;0 0;0 0;46 0;92 0;138 0;184 0;230 0;276 0;322 0" keyTimes="0;0.046;0.123;0.199;0.276;0.353;0.429;0.506;0.583;0.659;0.736;0.813;0.889"/><rect x="123" y="36" width="230" height="232" rx="10" fill="none" stroke="#124e78" stroke-width="3"/><text x="128" y="30" font-size="14" font-weight="700" fill="#124e78">N = 5 ผลล่าสุด</text></g>
<text x="860" y="40" font-size="17" font-weight="700" fill="#263238" text-anchor="middle">คำตอบของประตู</text>
<rect x="760" y="60" width="200" height="48" rx="24" fill="#fff" stroke="#e53935" stroke-width="2.5"/>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" calcMode="discrete" values="0;0;0;0;0;0;0;1;1;1;1;0;0" keyTimes="0;0.046;0.123;0.199;0.276;0.353;0.429;0.506;0.583;0.659;0.736;0.813;0.889"/><rect x="760" y="60" width="200" height="48" rx="24" fill="#e53935"/></g>
<text x="860" y="91" font-size="20" font-weight="700" fill="#263238" text-anchor="middle">ใช่</text>
<rect x="760" y="122" width="200" height="48" rx="24" fill="#fff" stroke="#fb8c00" stroke-width="2.5"/>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" calcMode="discrete" values="0;0;0;1;1;1;1;0;0;0;0;0;0" keyTimes="0;0.046;0.123;0.199;0.276;0.353;0.429;0.506;0.583;0.659;0.736;0.813;0.889"/><rect x="760" y="122" width="200" height="48" rx="24" fill="#fb8c00"/></g>
<text x="860" y="153" font-size="20" font-weight="700" fill="#263238" text-anchor="middle">ไม่แน่ใจ</text>
<rect x="760" y="184" width="200" height="48" rx="24" fill="#fff" stroke="#43a047" stroke-width="2.5"/>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" calcMode="discrete" values="0;1;1;0;0;0;0;0;0;0;0;1;1" keyTimes="0;0.046;0.123;0.199;0.276;0.353;0.429;0.506;0.583;0.659;0.736;0.813;0.889"/><rect x="760" y="184" width="200" height="48" rx="24" fill="#43a047"/></g>
<text x="860" y="215" font-size="20" font-weight="700" fill="#263238" text-anchor="middle">ไม่ใช่</text>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" calcMode="discrete" values="0;1;1;1;0;0;0;0;0;0;0;0;0" keyTimes="0;0.046;0.123;0.199;0.276;0.353;0.429;0.506;0.583;0.659;0.736;0.813;0.889"/><text x="860" y="270" font-size="16" fill="#124e78" text-anchor="middle">ถึง confirm 0 จาก 5 · ต้อง K = 3</text></g>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" calcMode="discrete" values="0;0;0;0;1;1;0;0;0;0;0;0;1" keyTimes="0;0.046;0.123;0.199;0.276;0.353;0.429;0.506;0.583;0.659;0.736;0.813;0.889"/><text x="860" y="270" font-size="16" fill="#124e78" text-anchor="middle">ถึง confirm 1 จาก 5 · ต้อง K = 3</text></g>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" calcMode="discrete" values="0;0;0;0;0;0;1;0;0;0;0;1;0" keyTimes="0;0.046;0.123;0.199;0.276;0.353;0.429;0.506;0.583;0.659;0.736;0.813;0.889"/><text x="860" y="270" font-size="16" fill="#124e78" text-anchor="middle">ถึง confirm 2 จาก 5 · ต้อง K = 3</text></g>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" calcMode="discrete" values="0;0;0;0;0;0;0;1;0;1;1;0;0" keyTimes="0;0.046;0.123;0.199;0.276;0.353;0.429;0.506;0.583;0.659;0.736;0.813;0.889"/><text x="860" y="270" font-size="16" fill="#124e78" text-anchor="middle">ถึง confirm 3 จาก 5 · ต้อง K = 3</text></g>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" calcMode="discrete" values="0;0;0;0;0;0;0;0;1;0;0;0;0" keyTimes="0;0.046;0.123;0.199;0.276;0.353;0.429;0.506;0.583;0.659;0.736;0.813;0.889"/><text x="860" y="270" font-size="16" fill="#124e78" text-anchor="middle">ถึง confirm 4 จาก 5 · ต้อง K = 3</text></g>
</svg>
</div>

คะแนนสูงครั้งเดียวยังไม่ใช่เหตุการณ์ ต้องได้คะแนนถึงเกณฑ์ confirm ครบ K ครั้งใน N ผลล่าสุด ระหว่างรอ ให้ตอบว่า "ไม่แน่ใจ"

<div class="credit">K N จากบรรทัด 69 และ enter 40 / confirm 65 จาก <code>DEF_TH</code> บรรทัด 72 ของ <a href="https://ide.bentoedge.com/?example=hmi-ai-cough-monitor" target="_blank">hmi-ai-cough-monitor</a> · <code>DEF_TH</code> เป็นเกณฑ์สำรอง บอร์ดอ่านเกณฑ์ของโมเดลก่อน (บรรทัด 258) · คะแนนในภาพเป็นตัวอย่าง</div>

---

## ลองเล่น: หา K, N และ DEF_TH ในจอนับเสียงไอ

<div class="play">
<div>
<div class="shot tall"><img src="img/ex/hmi-ai-cough-monitor.webp" alt="จอนับเสียงไอ สถานะไอ ยืนยันที่ 65% คะแนน 97%"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=hmi-ai-cough-monitor" target="_blank">hmi-ai-cough-monitor</a> (ตัวที่โค้ชสาธิต)</div>
</div>
<div>
<ol class="steps">
<li><span>เปิด <a href="https://ide.bentoedge.com/?example=hmi-ai-cough-monitor" target="_blank"><code>hmi-ai-cough-monitor</code></a> (<b>Examples</b> → <b>Search examples...</b> → การ์ด → <b>Open in Python</b>)<br>กด <b>Run on Emulator</b></span></li>
<li><span>หาบรรทัด 69 <code>K, N = 3, 5</code> และบรรทัด 72 <code>DEF_TH = (40, 65, 30)</code></span></li>
<li><span>ดูสถานะบนจอ สามแบบ: เงียบ · เหมือนเสียงไอ · ไอ !</span></li>
<li><span>จับคู่สามสถานะกับ ไม่ใช่ · ไม่แน่ใจ · ใช่</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> "ยืนยันที่ 65%" บนจอคือเกณฑ์ confirm ช่วง "เหมือนเสียงไอ" คือไม่แน่ใจ ซึ่งมีอยู่ในทุกแถว AI · <code>K, N = 3, 5</code> อ่านว่า ถึงเกณฑ์ 3 ครั้งใน 5 ผลล่าสุด ไม่ต้องติดกัน · <code>DEF_TH</code> เป็นแค่ค่าสำรอง บอร์ดใช้เกณฑ์ของโมเดลก่อน</div>
</div>
</div>

<div class="warn">ผลของ AI ใน Emulator เป็นผลจำลอง ผลบนบอร์ดจริงอาจต่างจากภาพ จดตามที่เห็นจริงบนบอร์ดของเรา · บน Eva Kit เฟิร์มแวร์ 1.13.2 จอขึ้นชื่อโมเดล Cough Detection และ Motion Detection</div>

---

## หัวใจของโค้ด: เรียกโมเดลในบอร์ด สี่คำสั่ง

<div class="cols">
<div>

```python
# hmi-ai-cough-monitor (ย่อ ตัด try/except)
MODEL = "Cough Detection"   # ชื่อต้องตรงเป๊ะ
def find_model():           # ① หาจากชื่อ ไม่ใช้เลขลำดับ
    for m in edge_ai.models():
        if m["name"] == MODEL:
            return m
    return None

edge_ai.select(m["index"])  # โหลดและเริ่ม (ได้ถึง 15 วินาที)
...
finally:
    edge_ai.stop()          # ③ คืนแกน AI เสมอ
```

</div>
<div>

```python
r = edge_ai.result()
if not r or r["label"] is None or r["seq"] == S["rseq"]:
    return                  # ② ไม่มีผลใหม่ อย่านับซ้ำ
S["rseq"] = r["seq"]
sc = r["scores"]            # คะแนนทุกคลาส 0.0-1.0
e = 0                       # คลาส 0 = ไม่มีเหตุการณ์
for c in range(1, len(sc)):
    if sc[c] > sc[e] or not e:
        e = c
p = int(sc[e] * 100 + 0.5)  # คะแนนเป็น %
```

<div class="anim-in">
<p>① เลขลำดับของโมเดลเปลี่ยนได้เมื่อติดตั้งตัวใหม่ ชื่อไม่เปลี่ยน</p>
<p>② ถ้า <code>seq</code> เท่าเดิมแปลว่าเป็นผลเก่า ถ้านับซ้ำ ไอครั้งเดียวจะกลายเป็นหลายครั้ง</p>
<p>③ บอร์ดรันโมเดลได้ทีละตัว ถ้าไม่ <code>stop()</code> ตัวเดิม ตัวถัดไปจะไม่ทำงาน</p>
</div>

</div>
</div>

---

## แถว Edge AI ไหนใช้บน Eva Kit ได้

<div class="tiles anim-in" style="grid-template-columns:repeat(5,1fr);gap:10px">
<div class="tile"><img src="img/ex/hmi-ai-cough-monitor.webp" alt="จอนับเสียงไอ"><b class="t">ไอ · ไมค์</b><a href="https://ide.bentoedge.com/?example=hmi-ai-cough-monitor" target="_blank"><code>hmi-ai-cough-monitor</code></a><br>กิจกรรม 1, 4 · มากับเฟิร์มแวร์</div>
<div class="tile"><img src="img/ex/hmi-ai-gesture-lamp.webp" alt="จอไฟด้วยท่าทาง"><b class="t">ท่าทาง · IMU</b><a href="https://ide.bentoedge.com/?example=hmi-ai-gesture-lamp" target="_blank"><code>hmi-ai-gesture-lamp</code></a><br>กิจกรรม 2, 4 · มากับเฟิร์มแวร์</div>
<div class="tile"><img src="img/ex/hmi-ai-baby-cry-watch.webp" alt="จอเสียงเด็กร้อง"><b class="t">เด็กร้อง · ไมค์</b><a href="https://ide.bentoedge.com/?example=hmi-ai-baby-cry-watch" target="_blank"><code>hmi-ai-baby-cry-watch</code></a><br>กิจกรรม 4, เพิ่มเติม B · มากับเฟิร์มแวร์</div>
<div class="tile"><img src="img/ex/hmi-ai-machine-vibration.webp" alt="จอสุขภาพเครื่องจักร"><b class="t">เครื่องจักร · IMU</b><a href="https://ide.bentoedge.com/?example=hmi-ai-machine-vibration" target="_blank"><code>hmi-ai-machine-vibration</code></a><br>เพิ่มเติม A · ต้องติดตั้งจาก Edge AI Store ก่อน (<code>BUILTIN = False</code> บรรทัด 71)</div>
<div class="tile" style="background:#eceff1;border-color:#cfd8dc"><img src="img/ex/hmi-ai-fall-watch.webp" alt="จอเฝ้าระวังการล้ม"><b class="t" style="color:#607d8b">ไม่ใช้วันนี้</b><a href="https://ide.bentoedge.com/?example=hmi-ai-fall-watch" target="_blank"><code>hmi-ai-fall-watch</code></a><br>ต้องติดตั้งโมเดล FallDetection จาก Store และ Emulator ยังไม่มีโมเดลนี้</div>
</div>

<div class="warn">แถว <code>hmi-ai-*</code> ใช้ได้เฉพาะ Eva Kit (บน reTerminal ไม่มีให้เลือก) · แถว <code>devkit-1x-edge-ai-*</code> เป็นของ Dev Kit เปิดอ่านใน Emulator ได้เท่านั้น ไม่มีขั้นลงมือบนบอร์ด · ทุกแถวเป็นสาธิตการสอน ไม่ใช่อุปกรณ์การแพทย์ ไม่ใช่ระบบป้องกันเครื่องจักร</div>

<div class="credit">ภาพจาก BENTO Emulator</div>

---

## แลกกัน: ยืนยันมาก ตอบช้า ทดสอบด้วยตาราง ไม่ใช่ความรู้สึก

<div class="cols">
<div class="c55">

| | AI ตอบ **ใช่** | AI ตอบ **ไม่แน่ใจ** | AI ตอบ **ไม่ใช่** |
|---|---|---|---|
| **เหตุการณ์จริง** (ไอ 10 ครั้ง) | <span style="color:#2e7d32;font-weight:700">จับได้</span> | ให้คนไปดู | <span style="color:#c62828;font-weight:700">พลาด</span> |
| **ไม่ใช่เหตุการณ์** (พูด ตบมือ 10 ครั้ง) | <span style="color:#c62828;font-weight:700">เตือนผิด</span> | ให้คนไปดู | <span style="color:#2e7d32;font-weight:700">ถูก</span> |

<div class="tip">ทดสอบห่างกันครั้งละ 3 วินาที ให้กลับเป็น "ไม่ใช่" ก่อน · เปลี่ยนทีละอย่าง (K, N <b>หรือ</b> เกณฑ์) แล้ววัดใหม่</div>

</div>
<div>

| K, N | เตือนผิด | ตอบช้าลงอย่างน้อย |
|---|---|---|
| 1, 1 | มาก | ~1 ผล |
| 3, 5 | น้อยลง | 3 × 100 ms |
| 5, 5 | น้อยที่สุด | 5 × 100 ms |

<div class="think">หน้างานของเรา <b>พลาด</b> กับ <b>เตือนผิด</b> อันไหนแพงกว่า ห้องผู้ป่วย: พลาดแพงกว่า · เครื่องที่หยุดแล้วเสียเงิน: เตือนผิดแพงกว่า</div>

</div>
</div>

<div class="warn">ระบบหยุดฉุกเฉินของเครื่องจักร <b>อยู่ที่เครื่องเสมอ</b> ไม่อยู่ที่จอหรือ AI (หัวไฟล์ <a href="https://ide.bentoedge.com/?example=hmi-ai-machine-vibration" target="_blank"><code>hmi-ai-machine-vibration</code></a>)</div>

---

## อะไรออกจากบอร์ด: ชี้ได้ในโค้ด และเห็นได้บนจอ

<div class="cols">
<div class="c45">
<div class="shot"><img src="img/guide/farm_ai.webp" alt="BENTO Scene เปิดข้อความผล AI หนึ่งแถว ช่อง v boot seq t0 age sid m e drop และ src ของข้อมูลจำลอง"></div>
<div class="credit">ภาพจาก BENTO Scene · คู่มือ BENTO Scene ภาค Secure Edge AI · แถวนี้เป็นข้อมูลจำลองของ Scene (มีช่อง src เป็น test ซึ่งบอร์ดจริงไม่ส่ง) รูปแบบเดียวกับ ai_payload()</div>
</div>
<div>

```python
# - Sent: only the class and the score (cough or quiet, a percent) and
#   a counter. The microphone audio never leaves the board.
#   ส่งเฉพาะชื่อคลาสกับคะแนน เสียงจากไมโครโฟนไม่ออกจากบอร์ด

def ai_payload(seq, mid, ci, t_ms, pct, dur, eid):
    # one event row [model, class, onset ms, peak %, length ms, id]
    return json.dumps({"v": 2, "boot": S["boot"], "seq": seq,
                       "t0": 0, "age": 0, "sid": None, "m": [mid],
                       "e": [[0, ci, t_ms, pct, dur, eid]],
                       "drop": 0})
```

<div class="anim-in">
<p>ในข้อความมีแค่รหัสโมเดล คลาส เวลา คะแนน ความยาว และเลขเหตุการณ์ ไม่มีเสียง ไม่มีชื่อคน</p>
<p>broker เป็น MQTT ธรรมดาในเครือข่ายปิดของ Scene จึงห้ามชี้ไป broker สาธารณะ</p>
</div>

</div>
</div>

---

<!-- _class: sec -->

<div class="when">0:50 – 2:05 · ลงมือ กิจกรรม 1 → 4</div>

# กิจกรรมของวันนี้

<div class="lead">ทำคนเดียวได้ทุกกิจกรรม AI จะตอบผิดบ้างเป็นเรื่องปกติ จดตามที่เห็นจริง ตารางที่มีเลขจริงบอกได้มากกว่าคำว่า "ใช้ได้"</div>

<div class="flow"><b>กิจกรรม 1<br>นับเสียงไอ</b><i>→</i><b>กิจกรรม 2<br>วาดวงเปิดไฟ</b><i>→</i><b>กิจกรรม 3<br>วัดประตูด้วยเลข</b><i>→</i><b>กิจกรรม 4<br>ปรับให้หน้างาน</b><i>→</i><b>งานรวม<br>สร้างประตูสามทาง</b></div>

<div class="budget"><span>คลิปเสียงไอ / เด็กร้องในมือถือ <b>เปิดเบา ๆ ใกล้ไมค์</b></span><span>บอร์ดรันโมเดลได้ <b>ทีละตัว</b></span><span>บอร์ดยังไม่พร้อม: ใช้ <b>Run on Emulator</b> ทุกกิจกรรม</span><span>ติดขัด: ใบงานข้อ 8</span></div>

<div class="tip"><b>ก่อนเริ่มทุกกิจกรรม</b> ใช้แท็บ IDE ที่ขวาบนขึ้น <b>Connected</b> เปิดตัวอย่างด้วย <b>Examples</b> → พิมพ์ชื่อใน <b>Search examples...</b> → คลิกการ์ด → <b>Open in Python</b> · <b>Program to Device</b> ถามว่าแทนที่โปรแกรมเดิมไหม กด <b>Replace</b> · ลิงก์ในสไลด์เปิดแท็บใหม่ที่ยังไม่ Connect ใช้ดูโค้ดหรือรันใน Emulator เท่านั้น · รอ 2-7 วินาทีให้ตัวอย่างโหลด ถ้ายังขึ้น "No examples match" ให้รอแล้วดูอีกครั้ง</div>

<div class="chal"><b>ท้าทาย:</b> ใครได้ "เตือนผิด" น้อยที่สุดใน 10 ครั้ง โดยยังจับเหตุการณ์จริงได้ครบ?</div>

---

## กิจกรรม 1 นับเสียงไอด้วยโมเดลในบอร์ด

<div class="play">
<div>
<div class="shot"><img src="img/ex/hmi-ai-cough-monitor.webp" alt="จอนับเสียงไอ ชื่อโมเดล Cough Detection คะแนน และตัวนับครั้ง"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=hmi-ai-cough-monitor" target="_blank">hmi-ai-cough-monitor</a> · ใช้จริง: ตึกผู้ป่วยนับเสียงไอรายโซน (ภารกิจ Scene <code>ai_cough_trend</code> ตัวอย่างของภารกิจคือ <code>hmi-healthcare-scene-mid</code> อ่านและรันใน Emulator เท่านั้น ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10)</div>
</div>
<div>
<p><b>เปิด</b> <a href="https://ide.bentoedge.com/?example=hmi-ai-cough-monitor" target="_blank"><code>hmi-ai-cough-monitor</code></a> ในแท็บที่ขึ้น <b>Connected</b> (<b>Examples</b> → <b>Open in Python</b>)</p>
<ol class="steps">
<li><span>ปล่อยบรรทัด 1 <code>SCENE_IP = ""</code> ว่างไว้<br>บรรทัด 66 แก้ <code>CLIENT</code> ลงท้ายเลขโต๊ะ</span></li>
<li><span>กด <b>Run on Emulator</b><br>ควรเห็นจอจำลองขึ้น "โมเดลบนบอร์ด: Cough Detection"</span></li>
<li><span><b>ถ้าบอร์ดพร้อม</b> กด <b>Program to Device</b> (ถามว่าแทนที่ กด <b>Replace</b>)<br>รอจอบอร์ดขึ้น "โมเดลบนบอร์ด: Cough Detection" (ถึงราว 15 วินาที)</span></li>
<li><span><b>ถ้าบอร์ดพร้อม</b> ไอ (หรือเปิดคลิปเสียงไอ) 5 ครั้ง แล้วพูดปกติ 5 ครั้ง ดูตัวเลข "ครั้ง"<br>ไอครบ 5 ครั้งใน 1 นาที แถบแดง "ไอถี่" จะขึ้น (ปุ่ม "รับทราบ" ปิดได้)</span></li>
<li><span>อ่านส่วน <code># SECURITY</code> บนหัวไฟล์ จดว่าอะไรส่ง อะไรไม่ออกจากบอร์ด</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ชื่อโมเดลบนจอ · ตัวเลข "ครั้ง" เดินตอนไอ ไม่เดินตอนพูดปกติ (หรือจดได้ว่าเดินผิดกี่ครั้ง) · ตอบได้ว่าเสียงจากไมค์ออกจากบอร์ดไหม</div>
</div>
</div>

<div class="tip"><b>บอร์ดยังไม่พร้อม</b> ทำข้อ 1, 2, 5 บน Emulator ดูแผง <b>EDGE AI</b> (ป้าย จำลอง / SIM) ผลเป็นผลจำลอง · "ไม่พบโมเดล" แปลว่าบอร์ดไม่มีโมเดลชื่อนี้ แจ้งโค้ช · "คะแนนไอ %" คือคะแนนของคลาสไอ ไม่ใช่ความดัง</div>

---

## กิจกรรม 2 วาดวงในอากาศเพื่อเปิดไฟ

<div class="play">
<div>
<div class="shot"><img src="img/ex/hmi-ai-gesture-lamp.webp" alt="จอไฟด้วยท่าทาง ไฟเปิด คะแนนท่า และท่าล่าสุด"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=hmi-ai-gesture-lamp" target="_blank">hmi-ai-gesture-lamp</a> (โมเดล Motion Detection: นิ่ง · วาดวง · เขย่า) · ใช้จริง: สั่งโคมไฟโดยไม่แตะ ไฟในตัวอย่างอยู่บนจอ</div>
</div>
<div>
<p><b>เปิด</b> <a href="https://ide.bentoedge.com/?example=hmi-ai-gesture-lamp" target="_blank"><code>hmi-ai-gesture-lamp</code></a> ในแท็บที่ขึ้น <b>Connected</b> (<b>Examples</b> → <b>Open in Python</b>)</p>
<ol class="steps">
<li><span>บรรทัด 67 แก้ <code>CLIENT</code> ลงท้ายเลขโต๊ะ<br>กด <b>Run on Emulator</b> ควรเห็นข้อความ "วาดวงในอากาศเพื่อสลับ" และ "โมเดลบนบอร์ด: Motion Detection"</span></li>
<li><span><b>ถ้าบอร์ดพร้อม</b> กด <b>Program to Device</b> (ถามว่าแทนที่ กด <b>Replace</b>) รอจนจอบอร์ดขึ้นหน้าจอ<br>ถือบอร์ด (ระวังสาย USB) วาดวงในอากาศ 1 รอบ</span></li>
<li><span><b>ถ้าบอร์ดพร้อม</b> เขย่าบอร์ด 5 วินาที ไฟ <b>ไม่</b> สลับ<br>แล้ววางนิ่ง 10 วินาที</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> วาดวง 1 รอบ ไฟบนจอสลับ 1 ครั้ง ตัวนับเดินขึ้น · เขย่าไฟไม่สลับ · วาดวง 3 รอบ ไฟสลับ 3 ครั้ง</div>
</div>
</div>

<div class="tip"><b>บอร์ดยังไม่พร้อม</b> ใน Emulator แตะปุ่ม "สลับไฟ (แตะ)" บนจอ ไฟเปิดปิดด้วยมือ (ไม่นับเป็นท่า) แล้วดูผลท่าจากแผง <b>EDGE AI</b> (จำลอง / SIM) · วาดวงช้า ๆ ใหญ่ ๆ ราว 1 วินาทีต่อรอบ · <code>K, N = 3, 5</code> (บรรทัด 70) คือถึงเกณฑ์ 3 ครั้งใน 5 ผลล่าสุด ไม่ต้องติดกัน · เขย่าไม่ใช่คำสั่ง โปรแกรมจึงไม่ทำอะไร ซึ่งเป็นคำตอบที่ถูก</div>

---

## กิจกรรม 3 (เปิดไฟล์): คัดลอกไฟล์ของคอร์สจาก GitHub ไปวางใน BENTO IDE

<div class="play">
<div>
<div class="shot"><img src="img/course/s03-copy-raw.webp" alt="บน หน้าไฟล์ s04_confidence_gate.py บน GitHub ไอคอน Copy raw file ข้างปุ่ม Raw ล่าง BENTO IDE แท็บ Python และบรรทัด 1 หลังวาง" style="max-height:420px"></div>
<div class="credit">ภาพจาก GitHub และ BENTO IDE ใน Chrome · เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<div class="tip"><b>ข้ามได้</b> ถ้าไฟล์ <code>s04_confidence_gate.py</code> อยู่ใน BENTO IDE แล้ว ข้ามไปขั้นถัดไป (คาบ 3 เราคัดลอกไฟล์จาก GitHub แบบนี้มาแล้ว)</div>

<ol class="steps">
<li><span>เปิดลิงก์ <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s04-eva-edge-ai/examples/s04_confidence_gate.py" target="_blank"><code>s04_confidence_gate.py</code></a> บน GitHub<br>กดไอคอน <b>Copy raw file</b> ข้างปุ่ม <b>Raw</b> มุมขวาบนของกรอบโค้ด</span></li>
<li><span>ใน BENTO IDE กดแท็บ <b>Python</b> (ป้าย MICROPYTHON ขึ้น Editable)</span></li>
<li><span>คลิกในตัวแก้โค้ด<br>กด Ctrl+A (Mac ⌘A)<br>กด Ctrl+V (Mac ⌘V) วางทับทั้งไฟล์</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> บรรทัด 1 ขึ้น <code># s04_confidence_gate.py</code> และไฟล์ยาว 223 บรรทัด</div>
<div class="tip">ไฟล์นี้เป็นของคอร์ส ไม่มีใน Examples · วางโดยไม่กด Ctrl+A ก่อน โค้ดเก่าจะค้างปนอยู่ในไฟล์</div>
</div>
</div>

---

## กิจกรรม 3 วัดประตูความมั่นใจด้วยตัวเลข

<div class="play">
<div>
<div class="shot"><img src="img/course/s03-gate.webp" alt="จอ s04_confidence_gate.py ใน BENTO Emulator: หัวจอ eva-00 ชื่อโมเดล Cough Detection ช่อง AI ตอบว่า ตัวนับ ใช่ ไม่แน่ใจ ไม่ใช่ และบรรทัด K=3 N=5" style="max-height:230px"></div>
<div class="credit">ภาพจาก BENTO Emulator (PSoC Edge Eval Kit) · <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s04-eva-edge-ai/examples/s04_confidence_gate.py" target="_blank">s04_confidence_gate.py</a> ผล AI ในภาพเป็นผลจำลอง</div>

| K, N | จริง 10: ใช่ / ไม่แน่ใจ / ไม่ใช่ | ไม่ใช่ 10: ใช่ / ไม่แน่ใจ / ไม่ใช่ |
|---|---|---|
| 3, 5 | __ / __ / __ | __ / __ / __ |
| 1, 1 | __ / __ / __ | __ / __ / __ |

<div class="see"><b>ควรเห็น</b> แถว "ออกจากบอร์ด: {...}" บนจอ (และบรรทัด JSON เดียวกันใน <b>TERMINAL</b> ทุก 3 วินาที) · ตัวนับ ใช่ / ไม่แน่ใจ / ไม่ใช่ ขึ้นตามคำตอบ · ตารางครบด้วยเลขที่เห็นจริง และบอกได้ว่า "เตือนผิด" เปลี่ยนไปเท่าไรเมื่อเปลี่ยน K, N</div>

</div>
<div>
<p><b>เปิด</b> <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s04-eva-edge-ai/examples/s04_confidence_gate.py" target="_blank"><code>s04_confidence_gate.py</code></a> วางลงแท็บ <b>Python</b> ตามหน้าก่อน (Copy raw file → Ctrl+A → Ctrl+V)</p>
<ol class="steps">
<li><span>บรรทัด 26 แก้ <code>DEVICE_ID</code> เป็นเลขโต๊ะ กด <b>Run on Emulator</b><br><b>ถ้าบอร์ดพร้อม</b> กด <b>Program to Device</b> (ถามว่าแทนที่ กด <b>Replace</b>) แตะปุ่ม <b>Console</b> สีเขียวมุมขวาล่างของจอบอร์ด ดูรายชื่อโมเดลจริง ถ้าไม่ตรง แก้ <code>WANT</code> (บรรทัด 29–30) แล้วส่งอีกครั้ง</span></li>
<li><span><b>ถ้าบอร์ดพร้อม</b> ทดสอบเหตุการณ์จริง 10 ครั้ง แล้วไม่ใช่เหตุการณ์ 10 ครั้ง (พูด ตบมือ เคาะโต๊ะ) จดช่อง "AI ตอบว่า" ทุกครั้ง</span></li>
<li><span>บรรทัด 31 ตั้ง <code>K, N = 1, 1</code> กด <b>Run on Emulator</b> (ถ้าบอร์ดพร้อม กด <b>Program to Device</b>) แล้วทำซ้ำข้อ 2</span></li>
</ol>
</div>
</div>

<div class="tip"><b>บอร์ดยังไม่พร้อม</b> ใช้ Emulator จดตารางเหมือนกัน ผลเป็นผลจำลอง ให้เขียนกำกับ "จำลอง" ท้ายตาราง · ข้อความแรกใน TERMINAL อาจหายหลังส่งโปรแกรม ดูที่จอบอร์ด หรือกด Ctrl+C แล้ว Run ใหม่ บรรทัดที่ขึ้นทีหลังคือค่าที่ใช้ · ไม่แน่ใจ คือคะแนนถึง enter แล้ว แต่ยังไม่ถึง confirm ครบ K ครั้ง (ฟังก์ชัน <code>gate()</code>) · เว้น 3 วินาทีระหว่างครั้ง</div>

---

## หัวใจของโค้ด กิจกรรม 3 และงานรวม: `gate()` สามทาง

<div class="cols">
<div class="c55">

```python
# s04_confidence_gate.py
# ---- 3) ลอจิกตัดสินใจ (ประตูความมั่นใจ - ไม่แตะฮาร์ดแวร์) ----
def gate(history, enter_at, confirm_at):
    if not history:
        return NO
    hits = 0
    for p in history:            # ① N ผลล่าสุด
        if p >= confirm_at:
            hits += 1
    if hits >= K:                # ② ครบ K จึงตอบใช่
        return YES
    if history[-1] >= enter_at:  # ③ ได้ยินแต่ยังไม่พอ
        return UNSURE
    return NO
```

</div>
<div>

<div class="anim-in">
<p>① <code>history</code> เก็บคะแนน N ผลล่าสุด ผลเก่าหลุดออกเอง</p>
<p>② ครบ K ครั้งที่ถึง confirm จึงเชื่อ เวลาที่ช้าลง ≈ K × <code>POLL_MS</code> ขึ้นไป</p>
<p>③ ช่องกลางนี้แหละที่งานรวมต้องตัดสินว่าหน้างานจะทำอะไร</p>
</div>

<div class="cap">ไฟล์ของคอร์ส · ลอกแบบ edge_ai ทั้งชุดจาก <a href="https://ide.bentoedge.com/?example=hmi-ai-cough-monitor" target="_blank">hmi-ai-cough-monitor</a> แต่ตัดเหลือเรื่องเดียว: คำตอบสามทาง</div>

</div>
</div>

---

## กิจกรรม 4 ปรับ AI ให้เข้ากับหน้างานของฉัน

<div class="play">
<div>
<div class="shot"><img src="img/ex/hmi-ai-baby-cry-watch.webp" alt="จอเสียงเด็กร้อง ร้องมากี่วินาที" style="max-height:220px"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=hmi-ai-baby-cry-watch" target="_blank">hmi-ai-baby-cry-watch</a></div>

| แถว | ตัวเลขที่ลองแก้ |
|---|---|
| [`hmi-ai-cough-monitor`](https://ide.bentoedge.com/?example=hmi-ai-cough-monitor) | บรรทัด 76 `ALERT_N, ALERT_MS = 5, 60000` |
| [`hmi-ai-baby-cry-watch`](https://ide.bentoedge.com/?example=hmi-ai-baby-cry-watch) | บรรทัด 78 `ALERT_MS` · บรรทัด 73 `END_MS` |
| [`hmi-ai-gesture-lamp`](https://ide.bentoedge.com/?example=hmi-ai-gesture-lamp) | บรรทัด 70 `K, N = 3, 5` |

</div>
<div>
<p><b>เปิด</b> 1 แถวที่ใกล้หน้างานที่สุด ในแท็บที่ขึ้น <b>Connected</b> (<b>Examples</b> → <b>Open in Python</b>)</p>
<ol class="steps">
<li><span>หาตัวเลขในส่วน <code># ===== ตั้งค่า</code> ที่หน้างานของเราควรต่างไป</span></li>
<li><span>แก้ตัวเลขนั้น แล้วกด <b>Run on Emulator</b> ดูพฤติกรรมเปลี่ยน<br><b>ถ้าบอร์ดพร้อม</b> กด <b>Program to Device</b> (ถามว่าแทนที่ กด <b>Replace</b>) แล้วทดสอบบนบอร์ดจริง</span></li>
<li><span>หา <code>ai_payload()</code> (cough บรรทัด 117) แล้วจดทุกช่องที่ส่งออก (<code>m</code> <code>e</code> <code>seq</code> ...) ว่าคืออะไร</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> พฤติกรรมบนจอเปลี่ยนตามตัวเลขที่แก้ (เด็กร้อง: แถบแดงขึ้นเมื่อร้องเกิน <code>ALERT_MS</code> = 20 วินาที) · มีเหตุผล 1 ประโยคที่อ้างหน้างานจริง · ชี้ใน <code>ai_payload()</code> ได้ว่าไม่มีเสียงหรือค่าดิบในข้อความ</div>
</div>
</div>

<div class="tip"><b>บอร์ดยังไม่พร้อม</b> ข้อ 2 ทำบน Emulator ได้ทั้งหมด ผลเป็นผลจำลอง · ใช้จริง: จอเฝ้าห้องเด็กเตือนพ่อแม่ (Scene <code>ai_baby_cry</code> ใช้ตัวอย่างชื่อ <code>hmi-living-scene-mid</code> อ่านและรันใน Emulator เท่านั้น ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10) · ① ถามตัวเองว่า "ถ้าเตือนบ่อยไป คนหน้างานจะทำอะไร" ② <code>5, 60000</code> แปลว่า 5 ครั้งใน 60 วินาที ③ ดูคอมเมนต์ <code># one event row [model, class, onset ms, peak %, length ms, id]</code></div>

---

## งานรวม: สร้าง AI ที่ตอบว่าไม่แน่ใจได้ ให้หน้างานฉัน

<div class="cols">
<div class="c55">
<div class="boss">

**ระดับ 5** · ต่อจาก [`s04_confidence_gate.py`](https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s04-eva-edge-ai/examples/s04_confidence_gate.py) + วิธีคุมไฟจาก [`s03_field_watch.py`](https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s03-eva-sense/examples/s03_field_watch.py)

1. เลือกโมเดลที่ตรงกับหน้างาน (แก้ `WANT` คงไว้สองบรรทัด)
2. "ไม่แน่ใจ" ที่หน้างานฉันต้องทำอะไร: เติม `action(verdict)` ใต้บรรทัด 110 คืน เงียบ / ให้คนไปดู / เตือน
3. ไฟ LED 3 แบบ (แก้จากล่างขึ้นบน): ดับไฟใต้บรรทัด 214<br>เรียก `show_leds()` ใต้บรรทัด 202<br>เติมฟังก์ชัน `show_leds()` ใต้บรรทัด 94 (เจ็ดจุดเรียงในใบงาน)
4. กด **Run on Emulator** ดูว่าไม่มี error แล้ว **ถ้าบอร์ดพร้อม** กด **Program to Device** ทดสอบ 20 ครั้ง จากนั้นเลือก K, N พร้อมคำนวณว่าช้าลงอย่างน้อยกี่ ms
5. อ่านบรรทัด JSON ใน **TERMINAL** (ทุก 3 วินาที) แล้วเขียนหนึ่งบรรทัด: "สิ่งที่ออกจากบอร์ดคือ ___ สิ่งที่ไม่ออกคือ ___"

**ควรเห็น:** ① ไฟ 3 แบบแสดง 3 คำตอบถูก (บนบอร์ดถ้าพร้อม) ② ตาราง 20 ครั้งเป็นเลขที่เห็นจริง ③ K, N พร้อมเหตุผลและเวลาที่ช้าลง 1 ประโยค ④ บรรทัดความเป็นส่วนตัวตรงกับ `summary()`

**บอร์ดยังไม่พร้อม:** ทำข้อ 1 ถึง 4 และข้อ 5 บน Emulator ไฟ LED ดูได้เมื่อมีบอร์ด · ข้อความแรกใน TERMINAL อาจหายหลังส่งโปรแกรม ดูที่จอบอร์ด หรือกด Ctrl+C แล้ว Run ใหม่ ผลจำลองเขียนกำกับ "จำลอง"

</div>
</div>
<div>
<div class="fig">
<svg viewBox="0 0 440 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:330px" role="img" aria-label="ไฟสามแบบบนบอร์ดตามคำตอบของประตู">
<rect x="10" y="10" width="420" height="310" rx="16" fill="#1e5631"/>
<text x="220" y="44" font-size="19" font-weight="700" fill="#fff" text-anchor="middle">Eva Kit ของเรา</text>
<g font-size="18" font-weight="700" fill="#fff">
<g opacity=".25"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" calcMode="discrete" values=".25;.25;1;.25" keyTimes="0;0.33;0.66;1"/><circle cx="70" cy="100" r="24" fill="#e53935"/></g>
<text x="110" y="107">ใช่ = ไฟเตือนติด</text>
<g opacity=".25"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" calcMode="discrete" values=".25;1;.4;1;.25;.25" keyTimes="0;0.33;0.41;0.5;0.58;1"/><circle cx="70" cy="180" r="24" fill="#ffb300"/></g>
<text x="110" y="187">ไม่แน่ใจ = อีกดวง กะพริบช้า</text>
<circle cx="70" cy="260" r="24" fill="#263238" stroke="#90a4ae" stroke-width="3"/>
<text x="110" y="267">ไม่ใช่ = ไฟดับ</text>
</g>
</svg>
</div>
<div class="tip">① ช้าลง ≈ K × <code>POLL_MS</code> ขึ้นไป ② สั่งไฟในจังหวะวาดจอ ไฟ "ไม่แน่ใจ" จึงกะพริบได้ ③ เทียบ <code>step()</code> ใน <a href="https://ide.bentoedge.com/?example=hmi-ai-cough-monitor" target="_blank"><code>hmi-ai-cough-monitor</code></a></div>
</div>
</div>

---

## ติดตั้งโมเดลจาก Local Edge AI Store

<div class="play">
<div>
<div class="shot"><img src="img/course/s03-store.webp" alt="หน้า Local Edge AI Store กรอบ 2 Sign in with GitHub กรอบ 3 Connect a board กรอบ 4 ตัวกรอง IMU / motion กรอบ 5 ปุ่ม Deploy ของการ์ด Anomalous Vibration" style="max-height:420px"></div>
<div class="credit">ภาพจาก Local Edge AI Store ใน Chrome ตอนยังไม่ต่อบอร์ด · เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<ol class="steps">
<li><span>BENTO IDE กด <b>Disconnect</b> (พอร์ตหนึ่งใช้ได้ทีละหน้าเว็บ)</span></li>
<li><span>เปิด <b>edgeai-store.tesaiot.dev</b> ใน Chrome<br>กด <b>Sign in with GitHub</b> มุมขวาบน (ต้องมีบัญชี)</span></li>
<li><span>เสียบ<b>เฉพาะบอร์ดที่จะติดตั้ง</b><br>กด <b>Connect a board</b><br>เลือกพอร์ต KitProg3</span></li>
<li><span>แถบ SENSOR ทางซ้ายกด <b>IMU / motion</b></span></li>
<li><span>การ์ด <b>Anomalous Vibration</b> กด <b>Deploy →</b><br>กด <b>Deploy</b> ในหน้าต่างยืนยัน</span></li>
<li><span>รอราว 25 วินาทีจนขึ้น <b>Loaded onto the board</b> (บอร์ดรีสตาร์ทเอง)<br>กด <b>Close</b> (ไม่ต้องกด reset)<br>กลับไป BENTO IDE กด <b>Connect</b> อีกครั้ง</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> รันตัวอย่างใหม่แล้วจอขึ้นชื่อโมเดล ไม่ใช่ "ไม่พบโมเดล"</div>
<div class="tip"><b>บอร์ดยังไม่พร้อม</b> เปิด <code>hmi-ai-machine-vibration</code> กด <b>Run on Emulator</b> ได้เลย ไม่ต้องติดตั้ง · ตัวอย่างนี้ตั้ง <code>BUILTIN = False</code> (บรรทัด 71) จึงต้องมีโมเดลจาก Store บนบอร์ดจริง</div>
</div>
</div>

---

## ความสามารถเพิ่มเติม (ไม่บังคับ) ทำเพิ่มถ้าเสร็จเร็ว

<div class="cols">
<div>
<div class="shot"><img src="img/ex/hmi-ai-machine-vibration.webp" alt="จอสุขภาพเครื่องจักรจากการสั่น คะแนนผิดปกติ"></div>
<div class="quest"><b class="lv">เพิ่มเติม A</b> หมอฟังเครื่องจักร · ใช้จริง: โรงงานเตือนให้ซ่อม (Scene <code>ai_motor_advisory</code> ดูข้อความใต้ภาพ) · ติดตั้งโมเดลจาก Store ก่อน แล้วรัน <a href="https://ide.bentoedge.com/?example=hmi-ai-machine-vibration" target="_blank"><code>hmi-ai-machine-vibration</code></a> (<b>ถ้าบอร์ดพร้อม</b> ติดบนพัดลมตั้งโต๊ะ)<br><b>ควรเห็น:</b> คะแนนผิดปกติต่างกันชัด ระหว่างพัดลมปกติกับพัดลมที่ติดเทปถ่วงใบพัด<br><b>บอร์ดยังไม่พร้อม:</b> Run on Emulator (ผลจำลอง)</div>
</div>
<div>
<div class="shot"><img src="img/ex/hmi-ai-baby-cry-watch.webp" alt="จอเสียงเด็กร้องกับปุ่มรับทราบ"></div>
<div class="quest"><b class="lv">เพิ่มเติม B</b> เด็กร้องนานแค่ไหน · ใช้จริง: เตือนพ่อแม่เมื่อเด็กร้องนาน (Scene <code>ai_baby_cry</code> ดูข้อความใต้ภาพ) · ส่ง <a href="https://ide.bentoedge.com/?example=hmi-ai-baby-cry-watch" target="_blank"><code>hmi-ai-baby-cry-watch</code></a> ลงบอร์ด (<b>ถ้าบอร์ดพร้อม</b>) เปิดคลิปเด็กร้อง 25 วินาที<br><b>ควรเห็น:</b> แถบแดงขึ้นหลังร้องเกิน 20 วินาที แตะ "รับทราบ" แล้วปิด และเล่าได้ว่าทำไม "รับทราบ" ไม่เท่ากับ "หายแล้ว"<br><b>บอร์ดยังไม่พร้อม:</b> Run on Emulator ดู "ร้องมา __ วินาที"</div>
</div>
</div>

<div class="credit" style="padding-right:60px">ภาพจาก BENTO Emulator<br><code>ai_motor_advisory</code> (<code>hmi-industry-scene-mid</code>) และ <code>ai_baby_cry</code> (<code>hmi-living-scene-mid</code>) ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 อ่านและรันใน Emulator เท่านั้น</div>

---

## Design Thinking: Empathize → สรุปสิ่งที่ได้ยิน

<div class="dt">

**ใบงาน:** `design-thinking/dt-1-empathize_th.md` · ถอดบทสัมภาษณ์ลงแผนที่ความรู้สึก (empathy map)

</div>

<div class="cols">
<div>

| **พูด** (คำพูดจริง) | **คิด** |
|---|---|
| | |
| **ทำ** | **รู้สึก** |
| | |

</div>
<div>

- วงกลม 1 ช่วงที่คนหน้างาน **รู้ช้า** หรือต้องเดินไปดูเอง เราจะใช้ต่อในคาบ 5 (Define)
- ถามเพิ่ม: ถ้ามี AI ช่วยฟังเสียงหรือจับการเคลื่อนไหวแทน **ยอมให้อะไรออกจากหน้างาน และไม่ยอมอะไร?**

<div class="warn">ไม่จดชื่อ เบอร์ หรือข้อมูลที่ระบุตัวคนได้</div>

</div>
</div>

---

## ผสมจริง + จำลอง (ถามไว้ก่อน): เลือกอุปกรณ์ใน Scene ที่คำตอบของ AI จะแทนได้

<div class="quest"><b class="lv">ผสมจริง + จำลอง</b> ตั้งคำถามที่จะใช้ในคาบ 11 และ 13<br><b>ทำ:</b> เปิด Scene ระบบของสายตัวเอง เลือก 1 อุปกรณ์ที่ผลของ AI (คลาสกับคะแนน) อาจมาแทนหรือไปสั่งได้ จดว่าแทนอะไร และสั่งอะไร<br><b>ผ่านเมื่อ:</b> เขียนได้ 1 บรรทัด และบอกได้ว่าถ้า AI ตอบ "ไม่แน่ใจ" อุปกรณ์นั้นควรทำอะไร</div>

<div class="tip">ป้าย <b>จริง</b> / <b>จำลอง</b> และคอลัมน์ <b>ที่มา</b> บอกว่าค่ามาจากไหน ขั้นเต็มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/HYBRID_th.md" target="_blank">ผสมจริง + จำลอง</a> ขั้น D (แทน gateway หรือ PLC) จะมาทีหลัง</div>

---

## สนามของฉัน: หาว่า AI ช่วยภารกิจของฉันตรงไหน

<div class="quest"><b class="lv">หน้างานของกลุ่ม</b> เห็นว่าผล AI ในบอร์ดเข้าไปอยู่ในการตัดสินของหน้างานอย่างไร<br><b>ทำ:</b> 1) ใน IDE เปิดตัวอย่างของกลุ่ม (ตารางในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/MY_SCENE_th.md" target="_blank">สนามของฉัน</a>) ด้วย <b>Open in Python</b> 2) ในแผง <b>OUTLINE</b> หา <code>on_ai_…()</code> 3) ถ้ามี อ่านว่าผล AI แบบไหนทำให้เตือน 4) ถ้าไม่มี เขียนว่าโมเดลของวันนี้ช่วยภารกิจของฉันตรงไหน และประตูความมั่นใจควรตั้งเท่าไร<br><b>ควรเห็น:</b> คำอธิบาย 3 ประโยค เชื่อมผล AI กับภารกิจ และค่าความมั่นใจที่เลือก<br><b>หมายเหตุ:</b> ตัวอย่างในภาพ <code>hmi-farm-scene-mid</code> เป็นของ Dev Kit ค้นบน Eva Kit ไม่เจอ เปิดอ่านด้วยลิงก์ใน Emulator ได้</div>

<div class="duo"><figure><img src="img/course/myscene-s04-code.webp" alt="on_ai_pump_advisory ใน OUTLINE และเงื่อนไขผล AI" style="max-height:235px"></figure><figure><img src="img/course/myscene-s04-mission.webp" alt="ภารกิจ AI เตือนว่าปั๊มผิดปกติ แต่ไม่หยุดปั๊มเอง" style="max-height:235px"></figure></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Scene 0.6.9 ฟาร์มผัก · ซ้าย ① ฟังก์ชันใน OUTLINE ② ผล AI ที่ทำให้เตือน · ขวา ① ภารกิจที่ฟังก์ชันนี้ตอบ</div>

---

<!-- clip:begin -->
## คลิปประจำสัปดาห์ที่ 4: คลิปความรู้

<div class="clip"><b>โค้ชสุ่มให้คุณ 1 หัวข้อจากการ์ดข้างล่าง</b> ทำคลิป ยาวไม่เกิน 2:00 นาที · แนะนำแนวตั้ง 9:16 (แนวนอนก็ได้) อธิบายให้เพื่อนเข้าใจ แล้วส่งที่ space.bentoedge.com ส่งก่อนคาบ 5 หัวข้อหนึ่งมีคนได้ 3–4 คนรวมคุณ จึงต้องยกตัวอย่างจากหน้างานของตัวเอง คลิปจะได้ไม่ซ้ำกัน</div>

<div class="cards clipcards anim-in">
<div class="card" style="background:#124e78"><b>a1 AI ในบอร์ดตอบเป็นคลาสกับคะแนน</b>โมเดลในบอร์ดส่งอะไรออกมาทุกรอบ คะแนนต่างจากความดังอย่างไร และทำไมคะแนนสูงครั้งเดียวยังไม่ใช่เหตุการณ์<span class="where">อ่านที่ สไลด์ "หัวใจของโค้ด: เรียกโมเดลในบอร์ด สี่คำสั่ง" และ <code>hmi-ai-cough-monitor</code></span></div>
<div class="card" style="background:#6a1b9a"><b>a2 ประตูความมั่นใจ: ใช่ ไม่แน่ใจ ไม่ใช่</b>คะแนนต้องถึง confirm กี่ครั้งใน N ผลล่าสุดถึงตอบว่าใช่ ช่วงไหนตอบไม่แน่ใจ และหน้างานของคุณควรทำอะไรตอนที่ AI ไม่แน่ใจ<span class="where">อ่านที่ สไลด์ "ประตูความมั่นใจ", <code>s04_confidence_gate.py</code> และ <code>hmi-ai-gesture-lamp</code></span></div>
<div class="card" style="background:#00695c"><b>a3 ยืนยันมาก ตอบช้า: ทดสอบด้วยตาราง</b>ตาราง 20 ครั้งแยกจับได้ พลาด และเตือนผิดอย่างไร หน้างานของคุณพลาดกับเตือนผิดอันไหนแพงกว่า และเลือก K, N จากตัวเลขอย่างไร<span class="where">อ่านที่ สไลด์ "แลกกัน: ยืนยันมาก ตอบช้า" กับกิจกรรม 3 และงานรวมในใบงาน</span></div>
<div class="card" style="background:#bf360c"><b>a4 อะไรออกจากบอร์ด: Edge AI กับความเป็นส่วนตัว</b>ทำไมเสียงดิบกับค่า IMU ดิบอยู่ในบอร์ด ส่งออกแค่ชื่อคลาสกับคะแนน และชี้ในโค้ดได้อย่างไรว่าอะไรออกไปบ้าง<span class="where">อ่านที่ สไลด์ "อะไรออกจากบอร์ด" และฟังก์ชัน ai_payload() ใน <code>hmi-ai-cough-monitor</code></span></div>
</div>

<div class="tip"><b>เล่า 3 เรื่อง</b> ① มันคืออะไร ② มีประโยชน์อย่างไร ③ เทคนิคง่าย ๆ ที่ช่วยให้เข้าใจ เช่น เปรียบเทียบกับของใกล้ตัว<br>ห้ามมีรหัส Wi-Fi รหัสผ่าน หรือข้อมูลส่วนตัวของคนอื่น <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/clips/README_th.md" target="_blank">อ่านกติกาเต็ม</a></div>

---

<!-- clip:end -->

<!-- video:u3LdI00902o -->
## การบ้าน ดูวิดีโอ: Understanding Thresholds in Machine Learning

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/u3LdI00902o" title="Understanding Thresholds in Machine Learning" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>Understanding Thresholds in Machine Learning</b><br>ช่อง Science Buddies · ราว 6 นาที<br><a href="https://www.youtube.com/watch?v=u3LdI00902o" target="_blank" rel="noopener">youtube.com/watch?v=u3LdI00902o</a></p>
<p><b>ดูอะไร:</b> สังเกตว่าการขยับเกณฑ์ความมั่นใจ ทำให้จับผิดน้อยลงแต่พลาดของจริงมากขึ้น</p>
<p><b>ดูแล้วตอบ:</b> ถ้าโมเดลตอบว่าใช่ด้วยความมั่นใจ 0.55 เราควรตอบว่าใช่ ไม่ใช่ หรือไม่แน่ใจ และเพราะอะไร</p>
</div>
</div>

---

<!-- /video:u3LdI00902o -->

<!-- video:BApzsgq32mM -->
## การบ้าน ดูวิดีโอ: How to Use Machine Learning for Predictive Maintenance

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/BApzsgq32mM" title="How to Use Machine Learning for Predictive Maintenance" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>How to Use Machine Learning for Predictive Maintenance</b><br>ช่อง RealPars · ราว 6 นาที<br><a href="https://www.youtube.com/watch?v=BApzsgq32mM" target="_blank" rel="noopener">youtube.com/watch?v=BApzsgq32mM</a></p>
<p><b>ดูอะไร:</b> ดูว่าเครื่องจักรที่เริ่มเสียจะสั่นต่างจากเส้นฐานของตอนปกติ</p>
<p><b>ดูแล้วตอบ:</b> บนบอร์ดของเรา เราจะเก็บเส้นฐานของการสั่นตอนปกติอย่างไร ก่อนตัดสินว่าผิดปกติ</p>
</div>
</div>

---

<!-- /video:BApzsgq32mM -->

## สรุปท้ายคาบ (5 นาที)

<div class="cols">
<div>

```
s04 | กิจกรรม _ | มั่นใจ _/5 | ติด: ___ | ต่อไป: ___
```

**กฎหนึ่งบรรทัดของวันนี้**

<ul class="anim-in">
<li>ใช้ขั้นที่ <b>ต่ำที่สุด</b> ของบันไดที่ได้ผล AI คือขั้นสุดท้าย</li>
<li>หาโมเดลจาก <b>ชื่อ</b> และคืนแกน AI ใน <code>finally</code></li>
<li>คะแนนครั้งเดียวยังไม่ใช่เหตุการณ์ ใช้ <b>K ใน N</b></li>
<li><b>ไม่แน่ใจ</b> คือช่องกลาง ต้องมีที่ไปในหน้างาน</li>
<li>ส่งออกจากบอร์ดแค่ <b>คลาส + คะแนน</b></li>
</ul>

</div>
<div class="c40">

<div class="goal">

**ก่อนคาบ 5**
- ส่งคลิปสัปดาห์ที่ 4 ที่ space.bentoedge.com
- สัมภาษณ์คนหน้างานให้เสร็จ + empathy map
- ถาม Wi-Fi ที่บอร์ดใช้ได้ (ไม่ต้อง login ผ่านหน้าเว็บ)

</div>

<div class="shot"><img src="img/ex/aiot-s10-03-connect-and-publish.webp" alt="จอบันไดสามขั้น WiFi broker publish ของคาบ 5" style="max-height:190px"></div>
<div class="credit">ภาพจาก BENTO Emulator · คาบ 5 ส่งข้อมูลออกเน็ต</div>

</div>
</div>

---

<!-- _class: sec -->

# เจอกันคาบ 5

<div class="lead">คาบหน้า: ส่งข้อมูลผ่าน Wi-Fi → MQTT → MQTTs และเช็กว่าข้อความถึงจริง เพราะส่งแล้วยังไม่ได้แปลว่าถึง</div>
