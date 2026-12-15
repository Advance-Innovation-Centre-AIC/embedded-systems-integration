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
.lad { display:flex; gap:6px; margin:.1em 0 .35em; }
.lad div { flex:1; border-radius:8px; padding:3px 6px; font-size:.5em; line-height:1.25; background:#eceff1; color:#455a64; border-top:4px solid #b0bec5; }
.lad div.on { background:#ede7f6; color:#311b92; border-top-color:#5e35b1; font-weight:700; }
.lad div.ai { background:#fff3e0; color:#bf360c; border-top-color:#ef6c00; }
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

![bg right:42% contain](img/ex/hmi-ai-cough-monitor.webp)

# คาบ 04 Edge AI บน Eva Kit

## โมเดลเสียงและท่าทางในบอร์ด ที่ตอบได้ว่า "ไม่แน่ใจ"

> **AI ต้องตอบได้ว่า "ไม่แน่ใจ"** และส่งออกจากบอร์ดแค่คลาสกับคะแนน

Embedded Systems Integration คาบ 4 / 15

---

## วันนี้ทำอะไร

<div class="think" style="margin-top:0"><b>ทำไม:</b> ผู้ดูแล 1 คนฟังเสียงไอทุกห้องพร้อมกันไม่ได้ ถ้า AI เตือนผิดทุกคืน เขาจะปิดเสียงทิ้ง วันนี้เราทำ AI ที่ฟังในบอร์ด และกล้าตอบว่า "ไม่แน่ใจ"</div>

<div class="tiles anim-in" style="grid-template-columns:repeat(3,1fr);gap:8px">
<div class="tile" style="display:flex;gap:8px"><img src="img/ex/hmi-ai-cough-monitor.webp" alt="จอเฝ้าฟังเสียงไอ สถานะไอ คะแนน 97% และตัวนับครั้ง" style="width:120px;height:auto;flex:none;object-fit:contain;background:#0d1117;align-self:flex-start"><div><b class="t">กิจกรรม 1 นับเสียงไอด้วยโมเดลในบอร์ด</b><code>hmi-ai-cough-monitor</code><br>ใช้จริง: ตึกผู้ป่วยนับเสียงไอรายโซน ไม่อัดเสียง ไม่จดชื่อ</div></div>
<div class="tile" style="display:flex;gap:8px"><img src="img/dots/s04/s04-wave-letters.webp" alt="จอคลื่นเสียงจากไมค์ กราฟคลื่น แถบ Level และปุ่ม Pause" style="width:120px;height:auto;flex:none;object-fit:contain;background:#0d1117;align-self:flex-start"><div><b class="t">กิจกรรม 2 คลื่นเสียงบนจอ</b><code>aiot-lvgl-sec3-ex14-audio-waveform</code><br>ใช้จริง: ช่างเห็นว่าไมค์ได้ยินจริงก่อนเชื่อผล AI</div></div>
<div class="tile" style="display:flex;gap:8px"><img src="img/course/s03-gate.webp" alt="จอ s04_confidence_gate.py ช่อง AI ตอบว่า ตัวนับ ใช่ ไม่แน่ใจ ไม่ใช่ และบรรทัด K=3 N=5" style="width:120px;height:auto;flex:none;object-fit:contain;background:#0d1117;align-self:flex-start"><div><b class="t">กิจกรรม 3 วัดประตูความมั่นใจด้วยตัวเลข</b><code>s04_confidence_gate.py</code><br>ใช้จริง: รู้ก่อนว่า AI เตือนผิดกี่ครั้งใน 10 ครั้ง</div></div>
<div class="tile" style="display:flex;gap:8px"><img src="img/ex/hmi-ai-baby-cry-watch.webp" alt="จอเฝ้าฟังเสียงเด็กร้อง ร้องมา 5 วินาที ยังไม่ถึง 20 วินาที" style="width:120px;height:auto;flex:none;object-fit:contain;background:#0d1117;align-self:flex-start"><div><b class="t">กิจกรรม 4 ปรับตัวเลขให้เข้ากับหน้างาน</b><code>hmi-ai-baby-cry-watch</code><br>ใช้จริง: เตือนพ่อแม่เมื่อเด็กร้องนานเกินเกณฑ์</div></div>
<div class="tile" style="background:#fff8e1;border-color:#ffe082"><b class="t">งานรวม สร้าง AI ที่ตอบว่าไม่แน่ใจได้</b><code>s04_confidence_gate.py</code> + ไฟ LED<br>ใช่ = เตือน, ไม่แน่ใจ = ให้คนไปดู, ไม่ใช่ = เงียบ</div>
<div class="tile" style="display:flex;gap:8px"><img src="img/ex/hmi-ai-machine-vibration.webp" alt="จอสุขภาพเครื่องจักรจากการสั่น คะแนนผิดปกติ" style="width:120px;height:auto;flex:none;object-fit:contain;background:#0d1117;align-self:flex-start"><div><b class="t">เพิ่มเติม A, B, C</b>เครื่องจักรสั่น, เด็กร้อง, วาดวงเปิดไฟ<br>ทำถ้าเสร็จเร็ว</div></div>
</div>

---

## วันนี้ทำอะไร (ต่อ)

<div class="tip"><b>เริ่มตรงไหนก็ได้</b> ชอบลงมือ: เปิด <a href="https://ide.bentoedge.com/?example=hmi-ai-cough-monitor" target="_blank"><code>hmi-ai-cough-monitor</code></a> กด <b>Program to Device</b> ได้เลย<br>ชอบอ่านหลัก: อ่านหน้า "ประตูความมั่นใจ" ก่อน<br>ชอบดูตัวอย่าง: ดูภาพกิจกรรม 1 แล้วถามว่าจอนี้ตอบคำถามอะไรให้คนหน้างาน</div>

<div class="cols"><div class="c45"><div class="shot"><img src="img/dots/s04/ide-program.webp" alt="BENTO IDE เปิด hmi-ai-cough-monitor A ที่ปุ่ม Program to Device" style="max-height:170px"></div></div><div><p style="font-size:.74em">ภาพจาก BENTO IDE ตอนเปิด <code>hmi-ai-cough-monitor</code> A ปุ่ม <b>Program to Device</b> ซ้ายบน ปุ่มยังจางเพราะภาพนี้ยังไม่ได้ต่อบอร์ด ต่อบอร์ดแล้วปุ่มจึงกดได้</p></div></div>

<div class="timeline">
<div style="flex:10;background:#546e7a"><b>0:00</b>คลิปเพื่อน</div>
<div style="flex:20;background:#8e24aa"><b>0:10</b>ปูพื้น + ลองเล่น</div>
<div style="flex:90;background:#2e7d32"><b>0:30</b>ลงมือ กิจกรรม 1 → 4</div>
<div style="flex:10;background:#ff9f1c"><b>2:00</b>พัก</div>
<div style="flex:35;background:#c62828"><b>2:10</b>งานรวม</div>
<div style="flex:15;background:#37474f"><b>2:45</b>สรุป</div>
</div>

<div class="credit">ภาพจาก BENTO Emulator. ตัวอย่าง hmi-ai-* ใช้ได้เฉพาะ Eva Kit ทุกกิจกรรมเริ่มบน Emulator ได้ ภารกิจ Scene ดูผลในคาบ 9: <code>ai_baby_cry</code> (<code>hmi-living-scene-mid</code>), <code>ai_motor_advisory</code> (<code>hmi-industry-scene-mid</code>), <code>ai_cough_trend</code> (<code>hmi-healthcare-scene-mid</code>) ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 อ่านและรันใน Emulator เท่านั้น ไม่ใช่ตัวอย่าง hmi-ai-*</div>

---

## คำศัพท์ 5 คำ

<div class="vocab anim-in">
<div><img src="img/ex/hmi-ai-cough-monitor.webp" alt="จอนับเสียงไอ ป้ายคะแนนไอ 97%"><b>คลาสกับคะแนน</b>โมเดลตอบว่าเสียงนี้น่าจะเป็นอะไร (คลาส) และมั่นใจกี่เปอร์เซ็นต์ (คะแนน) คะแนนไม่ใช่ความดัง</div>
<div><img src="img/course/s03-gate.webp" alt="จอประตูความมั่นใจ บรรทัด K=3 N=5"><b>K ใน N</b>ต้องได้คะแนนถึงเกณฑ์ K ครั้ง จาก N ผลล่าสุด ไม่ต้องติดกัน จึงเชื่อว่าเกิดเหตุการณ์</div>
<div><svg viewBox="0 0 200 110" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" role="img" aria-label="สามคำตอบ ใช่ ไม่แน่ใจ ไม่ใช่"><g font-size="15" font-weight="700" text-anchor="middle"><rect x="40" y="8" width="120" height="28" rx="14" fill="#e53935"/><text x="100" y="27" fill="#fff">ใช่</text><rect x="40" y="41" width="120" height="28" rx="14" fill="#fb8c00"/><text x="100" y="60" fill="#fff">ไม่แน่ใจ</text><rect x="40" y="74" width="120" height="28" rx="14" fill="#90a4ae"/><text x="100" y="93" fill="#fff">ไม่ใช่</text></g></svg><b>ไม่แน่ใจ</b>ช่องกลาง: คะแนนถึงระดับได้ยิน (enter) แล้ว แต่ยังไม่ครบ K ครั้ง ไม่สั่งอะไร ให้คนไปดู</div>
<div><svg viewBox="0 0 200 110" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" role="img" aria-label="ring buffer จุดใหม่เข้าทางขวา จุดเก่าหลุดทางซ้าย"><g fill="#4a9eff"><rect x="30" y="40" width="16" height="30" rx="3" opacity=".35"/><rect x="50" y="40" width="16" height="30" rx="3" opacity=".5"/><rect x="70" y="40" width="16" height="30" rx="3" opacity=".65"/><rect x="90" y="40" width="16" height="30" rx="3" opacity=".8"/><rect x="110" y="40" width="16" height="30" rx="3"/><rect x="130" y="40" width="16" height="30" rx="3"/></g><rect x="160" y="40" width="16" height="30" rx="3" fill="#ff00ff"/><g font-size="12" fill="#e6edf3" text-anchor="middle"><text x="168" y="88">ใหม่</text><text x="20" y="88">เก่าหลุด</text></g><path d="M28 55 H6" stroke="#e6edf3" stroke-width="2"/></svg><b>ring buffer</b>กราฟเก็บแค่ N จุดล่าสุด จุดใหม่เข้า จุดเก่าหลุดออกเอง หน่วยความจำจึงไม่โต</div>
<div><svg viewBox="0 0 200 110" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" role="img" aria-label="อ่านทุก 100 ms วาดทุก 500 ms"><g stroke="#4a9eff" stroke-width="3"><path d="M20 30 V44 M36 30 V44 M52 30 V44 M68 30 V44 M84 30 V44 M100 30 V44 M116 30 V44 M132 30 V44 M148 30 V44 M164 30 V44 M180 30 V44"/></g><g stroke="#ffd54f" stroke-width="6"><path d="M20 66 V84 M100 66 V84 M180 66 V84"/></g><g font-size="12" fill="#e6edf3"><text x="20" y="22">อ่านผล AI ทุก 100 ms</text><text x="20" y="102">วาดจอทุก 500 ms</text></g></svg><b>รอบวาดจอ (refresh)</b>จอวาดใหม่เป็นรอบ ไม่ใช่ทุกครั้งที่ค่าเปลี่ยน อ่านเร็วได้ แต่วาดเท่าที่ตาคนอ่านทัน</div>
</div>

<div class="credit">ภาพซ้ายสองภาพจาก BENTO Emulator ตัวเลขในภาพขวาสุดมาจาก <code>POLL_MS</code> กับ <code>DRAW_MS</code> ของ <a href="https://ide.bentoedge.com/?example=hmi-ai-cough-monitor" target="_blank">hmi-ai-cough-monitor</a></div>

---

<!-- _class: sec -->

<div class="when">0:10 – 0:30 ปูพื้น + ลองเล่น</div>

<!-- dense-ok: ตารางเดียว 4 แถวของหน้าปูพื้น -->
<!-- nopic-ok: หน้าเปิดส่วนปูพื้น (divider) ภาพของแต่ละแถวอยู่หน้าลองเล่นถัดไป -->
# ปูพื้นก่อนลงมือ: สี่ภาพของการตัดสิน

<div class="anim-in">
<table class="prep" style="width:100%;table-layout:fixed;border-collapse:collapse;font-size:.66em;line-height:1.25;color:#fff">
<thead><tr><th style="width:17%">ภาพ</th><th style="width:27%">โค้ชทำ (1 นาที)</th><th style="width:29%">ผู้เรียนลอง (3 นาที)</th><th style="width:27%">ได้อะไร</th></tr></thead>
<tbody>
<tr><td><b>1 บันไดตัดสิน 6 ขั้น</b></td><td>ทวนว่าคาบ 3 ใช้ขั้น 1, 2 และ 4 แล้วถามห้องว่า "งานเราควรเริ่มที่ขั้นไหน"</td><td>เปิด <code>aiot-s12-02-confirm-n</code> ดูป้าย "เชื่อทันที" กับ "ยืนยัน 3 รอบ" ตอนค่ากระโดดวูบเดียว</td><td>เลือกขั้นต่ำสุดที่แก้ปัญหาได้ ยืนยันซ้ำกันเตือนผิด แลกกับตอบช้าลง</td></tr>
<tr><td><b>2 กรองก่อนตัดสิน</b></td><td>ชี้สัญญาณรบกวน 3 รูป ถามห้องว่า "ตัดสินจากค่าดิบ คือตัดสินจากอะไร"</td><td>เปิด <code>aiot-s07-01-imu-vibration-monitor</code> รอเส้นฐาน แล้วกด Shake ดูตัวเลข "กี่เท่าของเส้นฐาน"</td><td>วัดการสั่นเป็น "กี่เท่าของปกติ" เทียบข้ามเครื่องได้</td></tr>
<tr><td><b>3 สามระดับ + ช่องว่าง</b></td><td>ชี้ช่องกลางในภาพ ถามห้องว่า "ถ้าไม่แน่ใจ ควรสั่งอะไร"</td><td>เปิด <code>hmi-ai-baby-cry-watch</code> หา <code>ALERT_MS</code> กับ <code>END_MS</code></td><td>ยังไม่เตือนจนกว่าจะแน่ใจพอ ไม่ปลุกคนโดยไม่จำเป็น</td></tr>
<tr><td><b>4 ประตูความมั่นใจ</b></td><td>เปิด <code>hmi-ai-cough-monitor</code> บนบอร์ด (บอร์ดมีปัญหา: บน Emulator) ชี้ <code>K, N</code> กับ <code>DEF_TH</code></td><td>หาบรรทัด 69 กับ 72 แล้วจับคู่สามสถานะบนจอกับ ไม่ใช่, ไม่แน่ใจ, ใช่</td><td>อ่านผล AI เป็นสามคำตอบ และไม่เชื่อคะแนนสูงครั้งเดียว</td></tr>
</tbody></table>
<p style="font-size:.8em;margin-top:.5em">แต่ละภาพมีหน้าลองเล่นของตัวเองถัดไป วิดีโอทั้งหมดอยู่หน้า "การบ้าน" ท้ายคาบ</p>
</div>

---

## ลองเล่น ขั้น 3: ต้องเห็นซ้ำกี่รอบถึงจะเชื่อ

<div class="lad">
<div>1 เกณฑ์เดียว<br>คาบ 3</div><div>2 hysteresis<br>คาบ 3</div><div class="on">3 ต้องค้าง N รอบ<br>หน้านี้</div><div>4 เครื่องสถานะ<br>คาบ 3</div><div>5 เทียบเส้นฐาน<br>หน้าถัดไป</div><div class="ai">6 AI + ประตู<br>วันนี้</div>
</div>

<div class="shot"><img src="img/dots/s04/confirm-n-labels.webp" alt="ป้ายเชื่อทันที OK เปลี่ยนแล้ว 6 ป้ายยืนยัน 3 รอบ ALERT เปลี่ยนแล้ว 1 และกราฟค่าที่วัดได้" style="max-height:240px"></div>
<div class="credit">ภาพจาก BENTO Emulator, aiot-s12-02-confirm-n (ซูมจากภาพหน้าถัดไป)</div>

<p style="font-size:.8em"><b>ทำไมถึงเห็นแบบนี้:</b> ป้ายซ้ายเชื่อค่าทุกรอบ จึงเปลี่ยนแล้ว 6 ครั้ง ป้ายขวารอให้เกินเกณฑ์ 3 รอบก่อนจึงเปลี่ยน จึงเปลี่ยนแค่ 1 ครั้ง ค่ากระโดดวูบเดียวในกราฟไม่ทำให้ป้ายขวาเปลี่ยน</p>

---

## ลองเล่น ขั้น 3: ต้องเห็นซ้ำกี่รอบถึงจะเชื่อ (ต่อ)

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-s12-02-confirm-n.webp" alt="จอเทียบเชื่อทันทีกับยืนยันสามรอบ และจำนวนครั้งที่เปลี่ยน" style="max-height:300px"></div>
<div class="credit">ภาพจาก BENTO Emulator, <a href="https://ide.bentoedge.com/?example=aiot-s12-02-confirm-n" target="_blank">aiot-s12-02-confirm-n</a> (ไฟล์สร้างค่าเอง ไม่ต้องมีบอร์ด) ใช้ขั้นที่ต่ำที่สุดของบันไดที่ได้ผล</div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทาย:</b> ค่ากระโดดขึ้นวูบเดียวแล้วลง ป้ายไหนจะเปลี่ยนสี</div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> ค่ากระโดดมีแค่สองรอบในชุดค่า ถ้าพลาด กด <b>Stop</b> แล้วรันใหม่</div>
</div>
</div>

---

## ลองเล่น ขั้น 3 · ทำตาม

<div class="boardcheck" style="background:#fff3e0;border-left:6px solid #ef6c00;border-radius:8px;padding:.2em .6em;margin:.15em 0;font-size:.58em;line-height:1.35"><b>เช็คก่อนต่อบอร์ด:</b> ที่จอบอร์ด หน้า Home › การ์ด <b>BENTO Playground</b> ถ้ายังมีโปรแกรมเก่ารันอยู่ ให้ลบก่อน<br>· กดปุ่มถังขยะที่แถวบนของหน้า (ถ้าขึ้น <b>Tap again</b> ให้กดซ้ำ)<br>· ถ้าโปรแกรมเต็มจอ ให้แตะมุมซ้ายบนของจอ › <b>Delete</b> › <b>Tap again</b><br>บอร์ดจะเริ่มใหม่เอง ถ้าข้ามขั้นนี้ TERMINAL จะขึ้น <code>[MQTT] Connecting to …</code> เองทั้งที่ยังไม่ได้รันอะไร</div>

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/play1-1.webp" alt="เลข 1 การ์ด PSoC Edge Eval Kit เลข 2 ปุ่มกากบาทปิดหน้า Welcome เลข 3 ปุ่ม Connect เลข 4 แถว KitProg3 CMSIS-DAP" style="max-height:360px"></div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> หน้า <b>Welcome</b> คลิกการ์ด <b>PSoC Edge Eval Kit</b> (ถ้าแถบล่างซ้ายขึ้นชื่อนี้แล้ว ข้ามขั้นนี้และขั้นถัดไป)</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>×</b> มุมขวาบนของหน้า Welcome</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Connect</b> มุมขวาบน (ถ้าขึ้น <b>Connected</b> แล้ว ข้ามขั้นนี้และสองขั้นถัดไป)</span></li>
<li><span>ใน <b>Chrome</b> หน้าต่างเลือกพอร์ต คลิกแถว <b>KitProg3 CMSIS-DAP</b></span></li>
</ol>
</div>
</div>

---

## ลองเล่น ขั้น 3 · ทำตาม (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/play1-2.webp" alt="เลข 5 ปุ่ม Connect ในหน้าต่างเลือกพอร์ต เลข 6 ปุ่ม Examples เลข 7 ช่อง Search examples เลข 8 การ์ดของตัวอย่าง" style="max-height:360px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>Chrome</b> กดปุ่ม <b>Connect</b> ของหน้าต่างนั้น</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>aiot-s12-02-confirm-n</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>ยืนยัน N รอบก่อนเปลี่ยนสถานะ</b></span></li>
</ol>
</div>
</div>

---

## ลองเล่น ขั้น 3 · ทำตาม (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/play1-3.webp" alt="เลข 9 ปุ่ม Open in Python เลข 10 ปุ่ม Program to Device เลข 11 ปุ่ม Replace เลข 12 ปุ่ม OK ใต้ Upload Successful" style="max-height:360px"></div>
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

## ลองเล่น ขั้น 3 · ทำตาม (ต่อ 3)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/play1-4.webp" alt="เลข 13 ป้ายเชื่อทันทีกับยืนยัน 3 รอบ เลข 14 บรรทัด CONFIRM_N เลข 15 บรรทัดที่แก้ เลข 16 ปุ่ม Program to Device" style="max-height:360px"></div>
<div class="credit">(ภาพ: Emulator)</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 12">
<li><span>ที่<b>จอ</b> ดูป้ายซ้าย <b>เชื่อทันที</b> กับป้ายขวา <b>ยืนยัน 3 รอบ</b> นับว่าป้ายไหนเปลี่ยนบ่อยกว่า</span></li>
<li><span>ใน <b>BENTO IDE</b> อ่านบรรทัด 16 <code>CONFIRM_N = 3</code> กับบรรทัด 17 <code>LOOP_MS = 250</code> แล้วคิดว่าช้าไปกี่วินาที</span></li>
<li><span>ใน <b>BENTO IDE</b> แก้บรรทัด 16 เป็น <code>CONFIRM_N = 1</code></span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
</ol>
</div>
</div>

---

## ลองเล่น ขั้น 3 · ทำตาม (ต่อ 4)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/play1-5.webp" alt="เลข 17 ปุ่ม Replace เลข 18 ปุ่ม OK ใต้ Upload Successful เลข 19 ป้ายขวาหลังแก้" style="max-height:360px"></div>
<div class="credit">(ภาพ: Emulator)</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 16">
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>ที่<b>จอ</b> ดูป้ายขวาอีกครั้ง ว่าเปลี่ยนบ่อยขึ้นไหม</span></li>
</ol>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> บอร์ดมีปัญหา: กด <b>▶ Run on Emulator</b> แทน แล้วหมุน กด หรือเขย่าในแผง <b>HW</b></div>

---

## ลองเล่น: การสั่นวัดเป็น "กี่เท่าของเส้นฐาน"

<div class="fig">
<svg viewBox="0 0 1000 120" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:120px" role="img" aria-label="สัญญาณรบกวนสามรูป แกว่งรอบค่าจริงแก้ด้วย EMA หนามสั้นแก้ด้วย Median ฐานเลื่อนแก้ด้วยการลบเส้นฐาน">
<g font-family="sans-serif">
<rect x="10" y="6" width="320" height="108" rx="12" fill="#f7f9fb" stroke="#cfd8dc"/>
<polyline points="24,60 40,48 56,70 72,52 88,66 104,46 120,64 136,50 152,68 168,54 184,62 200,48 216,66 232,52 248,64 264,50 280,62 296,56 316,58" fill="none" stroke="#b0bec5" stroke-width="2.5"/>
<path d="M24 58 H316" stroke="#1565c0" stroke-width="4"/>
<text x="24" y="104" font-size="17" font-weight="700" fill="#124e78">แกว่งรอบค่าจริง: แก้ด้วย EMA</text>
<rect x="340" y="6" width="320" height="108" rx="12" fill="#f7f9fb" stroke="#cfd8dc"/>
<polyline points="354,60 380,58 406,62 432,60 458,20 470,60 496,58 522,62 548,60 574,16 586,60 612,58 646,60" fill="none" stroke="#b0bec5" stroke-width="2.5"/>
<path d="M354 60 H646" stroke="#2e7d32" stroke-width="4"/>
<text x="354" y="104" font-size="17" font-weight="700" fill="#124e78">หนามสั้น ๆ: แก้ด้วย Median</text>
<rect x="670" y="6" width="320" height="108" rx="12" fill="#f7f9fb" stroke="#cfd8dc"/>
<polyline points="684,74 720,70 756,66 792,62 828,56 864,52 900,48 936,44 976,40" fill="none" stroke="#b0bec5" stroke-width="2.5"/>
<path d="M684 62 H976" stroke="#6a1b9a" stroke-width="4"/>
<text x="684" y="104" font-size="17" font-weight="700" fill="#124e78">ฐานเลื่อน: ลบเส้นฐาน</text>
<g><animateMotion dur="8s" repeatCount="indefinite" path="M0 0 H970" keyPoints="0;1;1" keyTimes="0;0.92;1" calcMode="linear"/><line x1="16" y1="10" x2="16" y2="84" stroke="#124e78" stroke-width="2" stroke-dasharray="5 5"/></g>
</g>
</svg>
</div>

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-s07-01-imu-vibration-monitor.webp" alt="จอเฝ้าการสั่นของเครื่องจักร กราฟ RMS เส้นเกณฑ์สองเส้น และกี่เท่าของเส้นฐาน" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO Emulator, <a href="https://ide.bentoedge.com/?example=aiot-s07-01-imu-vibration-monitor" target="_blank">aiot-s07-01-imu-vibration-monitor</a> คะแนนของ AI ก็แกว่งแบบรูปซ้ายบน</div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทาย:</b> เครื่องสองเครื่องสั่นไม่เท่ากันตอนปกติ ตัวเลขแบบไหนเทียบกันได้</div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> กด Shake ก่อนเก็บเส้นฐานเสร็จ เส้นฐานจะสูงจนไม่มีอะไรเกิน กด <b>Stop</b> แล้วรันใหม่ ปล่อยนิ่งก่อน</div>
</div>
</div>

---

## ลองเล่น: การสั่น · ทำตาม

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/play2-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" style="max-height:360px"></div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>aiot-s07-01-imu-vibration-monitor</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>เฝ้าการสั่นของเครื่องจักร (Vibration monitor)</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
</ol>
</div>
</div>

---

## ลองเล่น: การสั่น · ทำตาม (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/play2-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 จอเก็บเส้นฐาน" style="max-height:360px"></div>
<div class="credit">(ภาพ: Emulator)</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>ที่<b>บอร์ด</b> วางนิ่ง ๆ ให้จอเก็บเส้นฐาน 3 หน้าต่างแรก</span></li>
</ol>
</div>
</div>

---

## ลองเล่น: การสั่น · ทำตาม (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/play2-3.webp" alt="เลข 9 บอร์ด Eva Kit เลข 10 เส้น RMS และตัวเลขเท่าของเส้นฐาน เลข 11 บรรทัดกับดัก" style="max-height:360px"></div>
<div class="credit">(ภาพ: Emulator)</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 8">
<li><span>ที่<b>บอร์ด</b> ยกขึ้นแล้วเขย่าเบา ๆ</span></li>
<li><span>ที่<b>จอ</b> ดูเส้น RMS กับตัวเลข <b>กี่เท่าของเส้นฐาน</b> ขวามือ</span></li>
<li><span>ใน <b>BENTO IDE</b> เลื่อนไปบรรทัด 12 อ่านกับดักเรื่องเส้นฐาน</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ตัวเลขบอกเป็น "กี่เท่าของเส้นฐาน" ไม่ใช่ค่าดิบ ค่าเฉลี่ยของการสั่นเป็นศูนย์ จึงใช้ RMS</div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> เขย่าก่อนเก็บเส้นฐานเสร็จ เส้นฐานจะสูงจนไม่มีอะไรเกิน รันใหม่แล้วปล่อยนิ่งก่อน บอร์ดมีปัญหา: กด <b>▶ Run on Emulator</b> แทน แล้วหมุน กด หรือเขย่าในแผง <b>HW</b></div>

---

## ลองเล่น: ช่องกลางของเสียงเด็กร้อง

<div class="play">
<div>
<div class="fig">
<svg viewBox="0 0 440 200" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:170px" role="img" aria-label="ตัวควบคุมสามระดับมีช่องกลางที่ไม่สั่งอะไร เหมือนช่องไม่แน่ใจของ AI">
<text x="60" y="18" font-size="15" font-weight="700" fill="#263238" text-anchor="middle">คะแนน AI</text>
<rect x="30" y="28" width="60" height="160" rx="8" fill="#eceff1" stroke="#90a4ae" stroke-width="2"/>
<rect x="30" y="80" width="60" height="50" fill="#ffe0b2"/>
<g><animateTransform attributeName="transform" type="translate" dur="9s" repeatCount="indefinite" values="0 60;0 10;0 -40;0 -40;0 10;0 60" keyTimes="0;0.2;0.4;0.6;0.8;1"/><path d="M18 105 h84" stroke="#124e78" stroke-width="5"/></g>
<g font-size="16" font-weight="700" text-anchor="middle">
<rect x="130" y="34" width="150" height="36" rx="18" fill="#e53935"/><text x="205" y="58" fill="#fff">ใช่: เตือน</text>
<rect x="130" y="88" width="150" height="36" rx="18" fill="#fb8c00"/><text x="205" y="112" fill="#fff">ไม่แน่ใจ: รอดู</text>
<rect x="130" y="142" width="150" height="36" rx="18" fill="#90a4ae"/><text x="205" y="166" fill="#fff">ไม่ใช่: เงียบ</text>
</g>
<text x="300" y="100" font-size="14" fill="#546e7a">เหมือนถังน้ำที่</text><text x="300" y="118" font-size="14" fill="#546e7a">มีช่อง "ใกล้พอแล้ว"</text><text x="300" y="136" font-size="14" fill="#546e7a">ไม่สั่งอะไร</text>
</svg>
</div>
<div class="shot"><img src="img/ex/hmi-ai-baby-cry-watch.webp" alt="จอเฝ้าฟังเสียงเด็กร้อง ร้องไห้ ร้องมา 5 วินาที ยังไม่ถึง 20 วินาที" style="max-height:220px"></div>
<div class="credit">ภาพจาก BENTO Emulator, <a href="https://ide.bentoedge.com/?example=hmi-ai-baby-cry-watch" target="_blank">hmi-ai-baby-cry-watch</a></div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทาย:</b> เด็กร้อง 10 วินาทีแล้วเงียบ จอควรเตือนพ่อแม่ไหม</div>
</div>
</div>

---

## ลองเล่น: ช่องกลางของเสียงเด็กร้อง · ทำตาม

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/play3-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" style="max-height:360px"></div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>hmi-ai-baby-cry-watch</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>Smart HMI: เฝ้าฟังเสียงเด็กร้อง</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
</ol>
</div>
</div>

---

## ลองเล่น: ช่องกลางของเสียงเด็กร้อง · ทำตาม (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/play3-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 ไมค์บนบอร์ด" style="max-height:360px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>ที่<b>บอร์ด</b> เปิดคลิปเสียงเด็กร้องใกล้ไมค์ (ปล่อย <code>SCENE_IP</code> ว่างไว้)</span></li>
</ol>
</div>
</div>

---

## ลองเล่น: ช่องกลางของเสียงเด็กร้อง · ทำตาม (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/play3-3.webp" alt="เลข 9 บรรทัดเวลาที่ร้อง เลข 10 บรรทัด ALERT_MS เลข 11 บรรทัด END_MS เลข 12 การ์ดสถานะร้องไห้" style="max-height:360px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 8">
<li><span>ที่<b>จอ</b> ดูบรรทัด <b>ร้องมา __ วินาที</b> กับ <b>ยังไม่ถึง 20 วินาที</b></span></li>
<li><span>ใน <b>BENTO IDE</b> เลื่อนไปบรรทัด 78 หา <code>ALERT_MS</code></span></li>
<li><span>ใน <b>BENTO IDE</b> เลื่อนไปบรรทัด 73 หา <code>END_MS</code></span></li>
<li><span>ที่<b>จอ</b> ทำนาย: ร้อง 10 วินาทีแล้วเงียบ จอควรทำอะไร จด 1 ประโยค</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ร้องแล้วแต่ยังไม่นานพอ คือช่องกลาง ยังไม่เตือน เงียบนานพอจึงนับว่าจบรอบร้อง AI ก็มีช่องกลางแบบนี้ คือ "ไม่แน่ใจ"</div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> บอร์ดมีปัญหา: กด <b>▶ Run on Emulator</b> แทน</div>

---

## ประตูความมั่นใจ: ใช่ ไม่แน่ใจ หรือไม่ใช่

<div class="fig">
<svg viewBox="0 0 1000 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:175px" role="img" aria-label="คะแนน AI เข้ามาทีละผล ประตูดู 5 ผลล่าสุด ถึง confirm ครบ 3 ครั้งจึงตอบใช่ ระหว่างนั้นตอบไม่แน่ใจ">
<line x1="110" y1="130" x2="690" y2="130" stroke="#c62828" stroke-width="2.5" stroke-dasharray="8 6"/>
<line x1="110" y1="180" x2="690" y2="180" stroke="#ef6c00" stroke-width="2.5" stroke-dasharray="8 6"/>
<g font-size="15" font-weight="700" text-anchor="end"><text x="104" y="135" fill="#c62828">confirm 65</text><text x="104" y="185" fill="#ef6c00">enter 40</text></g>
<line x1="110" y1="260" x2="690" y2="260" stroke="#90a4ae" stroke-width="2"/>
<rect x="130" y="224" width="32" height="36" rx="4" fill="#b0bec5"/>
<text x="146" y="218" font-size="13" fill="#37474f" text-anchor="middle">18</text>
<rect x="176" y="200" width="32" height="60" rx="4" fill="#b0bec5"/>
<text x="192" y="194" font-size="13" fill="#37474f" text-anchor="middle">30</text>
<rect x="222" y="168" width="32" height="92" rx="4" fill="#ffa726"/>
<text x="238" y="162" font-size="13" fill="#37474f" text-anchor="middle">46</text>
<rect x="268" y="116" width="32" height="144" rx="4" fill="#e53935"/>
<text x="284" y="110" font-size="13" fill="#37474f" text-anchor="middle">72</text>
<rect x="314" y="150" width="32" height="110" rx="4" fill="#ffa726"/>
<text x="330" y="144" font-size="13" fill="#37474f" text-anchor="middle">55</text>
<rect x="360" y="120" width="32" height="140" rx="4" fill="#e53935"/>
<text x="376" y="114" font-size="13" fill="#37474f" text-anchor="middle">70</text>
<rect x="406" y="98" width="32" height="162" rx="4" fill="#e53935"/>
<text x="422" y="92" font-size="13" fill="#37474f" text-anchor="middle">81</text>
<rect x="452" y="106" width="32" height="154" rx="4" fill="#e53935"/>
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
<rect x="760" y="184" width="200" height="48" rx="24" fill="#fff" stroke="#90a4ae" stroke-width="2.5"/>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" calcMode="discrete" values="0;1;1;0;0;0;0;0;0;0;0;1;1" keyTimes="0;0.046;0.123;0.199;0.276;0.353;0.429;0.506;0.583;0.659;0.736;0.813;0.889"/><rect x="760" y="184" width="200" height="48" rx="24" fill="#cfd8dc"/></g>
<text x="860" y="215" font-size="20" font-weight="700" fill="#263238" text-anchor="middle">ไม่ใช่</text>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" calcMode="discrete" values="0;1;1;1;0;0;0;0;0;0;0;0;0" keyTimes="0;0.046;0.123;0.199;0.276;0.353;0.429;0.506;0.583;0.659;0.736;0.813;0.889"/><text x="860" y="270" font-size="16" fill="#124e78" text-anchor="middle">ถึง confirm 0 จาก 5, ต้อง K = 3</text></g>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" calcMode="discrete" values="0;0;0;0;1;1;0;0;0;0;0;0;1" keyTimes="0;0.046;0.123;0.199;0.276;0.353;0.429;0.506;0.583;0.659;0.736;0.813;0.889"/><text x="860" y="270" font-size="16" fill="#124e78" text-anchor="middle">ถึง confirm 1 จาก 5, ต้อง K = 3</text></g>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" calcMode="discrete" values="0;0;0;0;0;0;1;0;0;0;0;1;0" keyTimes="0;0.046;0.123;0.199;0.276;0.353;0.429;0.506;0.583;0.659;0.736;0.813;0.889"/><text x="860" y="270" font-size="16" fill="#124e78" text-anchor="middle">ถึง confirm 2 จาก 5, ต้อง K = 3</text></g>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" calcMode="discrete" values="0;0;0;0;0;0;0;1;0;1;1;0;0" keyTimes="0;0.046;0.123;0.199;0.276;0.353;0.429;0.506;0.583;0.659;0.736;0.813;0.889"/><text x="860" y="270" font-size="16" fill="#124e78" text-anchor="middle">ถึง confirm 3 จาก 5, ต้อง K = 3</text></g>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" calcMode="discrete" values="0;0;0;0;0;0;0;0;1;0;0;0;0" keyTimes="0;0.046;0.123;0.199;0.276;0.353;0.429;0.506;0.583;0.659;0.736;0.813;0.889"/><text x="860" y="270" font-size="16" fill="#124e78" text-anchor="middle">ถึง confirm 4 จาก 5, ต้อง K = 3</text></g>
</svg>
</div>

<div class="cols"><div class="c40"><div class="shot"><img src="img/dots/s04/cough-gate-card.webp" alt="การ์ดสถานะ ไอ ! ยืนยันที่ 65% คะแนนไอ 97%" style="max-height:150px"></div><div class="credit">ภาพจาก BENTO Emulator, hmi-ai-cough-monitor: สถานะ "ไอ !" คือคำตอบ ใช่ ของประตู</div></div><div>
<div class="tip"><b>มูลค่าของจอ</b> พยาบาลหรือผู้ดูแลในตึกผู้ป่วยมองจอนับเสียงไอ จอที่ตอบ ใช่ ไม่แน่ใจ หรือไม่ใช่ แทนการเตือนจากเสียงเดียว ช่วยลดการวิ่งไปดูผิดห้องและลดสัญญาณเตือนเกินจริงจนคนเลิกเชื่อ</div>
</div></div>

---

## ประตูความมั่นใจ: ใช่ ไม่แน่ใจ หรือไม่ใช่ (ต่อ)

<div class="play">
<div>
<div class="shot"><img src="img/ex/hmi-ai-cough-monitor.webp" alt="จอนับเสียงไอ สถานะไอ ยืนยันที่ 65% คะแนน 97%" style="max-height:230px"></div>
<div class="credit">ภาพจาก BENTO Emulator, <a href="https://ide.bentoedge.com/?example=hmi-ai-cough-monitor" target="_blank">hmi-ai-cough-monitor</a> K N จากบรรทัด 69 และ enter 40 / confirm 65 จาก <code>DEF_TH</code> บรรทัด 72 คะแนนในภาพบนเป็นตัวอย่าง</div>
</div>
<div>
<p style="font-size:.78em;margin:0"><b>ลองเล่น: หา K, N และ DEF_TH ในจอนับเสียงไอ</b> คะแนนสูงครั้งเดียวยังไม่ใช่เหตุการณ์</p>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> ผลใน Emulator เป็นผลจำลอง ผลบนบอร์ดจริงอาจต่างจากภาพ จดตามที่เห็นจริง</div>
</div>
</div>

---

## ประตูความมั่นใจ · ทำตาม

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/play4-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" style="max-height:360px"></div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>hmi-ai-cough-monitor</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>Smart HMI: เฝ้าฟังเสียงไอ</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
</ol>
</div>
</div>

---

## ประตูความมั่นใจ · ทำตาม (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/play4-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful" style="max-height:360px"></div>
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

## ประตูความมั่นใจ · ทำตาม (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/play4-3.webp" alt="เลข 8 บรรทัด K, N เลข 9 สถานะของการ์ดเสียงไอ" style="max-height:260px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 7">
<li><span>ใน <b>BENTO IDE</b> เลื่อนไปบรรทัด 69 อ่าน <code>K, N = 3, 5</code> และบรรทัด 72 <code>DEF_TH = (40, 65, 30)</code></span></li>
<li><span>ที่<b>จอ</b> ดูสถานะมุมซ้ายบน: เงียบ, เหมือนเสียงไอ, ไอ ! แล้วจับคู่กับ ไม่ใช่, ไม่แน่ใจ, ใช่</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> "ยืนยันที่ 65%" บนจอคือเกณฑ์ confirm ส่วน <code>DEF_TH</code> เป็นค่าสำรอง บอร์ดใช้เกณฑ์ของโมเดลก่อน (บรรทัด 258)</div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> บอร์ดมีปัญหา: กด <b>▶ Run on Emulator</b> แทน</div>

---

## จอแย่ vs จอดี: ผล AI แบบไหนที่คนหน้างานเชื่อ

<div class="duo">
<figure><img src="img/steps/s04/s04-pvg-poor.webp" alt="TERMINAL ของ BENTO IDE พิมพ์ชื่อคลาสอย่างเดียวทีละบรรทัด ไม่มีคะแนน" style="max-height:270px"><figcaption style="font-size:.6em"><b>จอแย่</b> สำเนาของ <code>hmi-ai-cough-monitor</code> ที่ทำขึ้นเพื่อเทียบเท่านั้น (ใน <code>while True</code> เหลือบรรทัดเดียว <code>print(label)</code>) ผลใน TERMINAL (ระดับ 4) ขึ้นแค่ <code>cough</code> / <code>unlabelled</code> ไม่มีคะแนน ไม่มีเกณฑ์ ไม่เคยบอกว่าไม่แน่ใจ</figcaption></figure>
<figure><img src="img/steps/s04/s04-pvg-good.webp" alt="จอ hmi-ai-cough-monitor บน Emulator มีคะแนน เกณฑ์ยืนยัน และสถานะ เงียบ / เหมือนเสียงไอ / ไอ !" style="max-height:270px"><figcaption style="font-size:.6em"><b>จอดี (กรอบ A)</b> <code>hmi-ai-cough-monitor</code> บน BENTO Emulator (จอแบบเดียวกับที่จะขึ้นบนจอ Eva ระดับ 2) มีคะแนน มีเกณฑ์ยืนยัน มีช่องกลางที่บอกว่ายังไม่แน่ใจ ตอนปกติจุดเป็นสีเทา สีเหลืองเมื่อ "เหมือนเสียงไอ" สีแดงเมื่อไอถี่ครบ 5 ครั้งใน 1 นาที</figcaption></figure>
</div>

<div class="think"><b>อันไหนที่โรงงาน/SME ยอมจ่าย เพราะอะไร</b> คุยกับเพื่อนข้างตัว 1 นาที แล้วตอบเป็นประโยคเดียว</div>

<div class="goal"><b>ลองคิดต่อ (ข้อสันนิษฐาน ไม่ใช่ข้อเท็จจริง):</b> พยาบาลเชื่อจอ เพราะจอยอมรับเมื่อไม่แน่ใจ เตือนผิดน้อยลง. เห็นด้วยไหม เพราะอะไร</div>

<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator, ข้อมูลชุดเดียวกัน ต่างกันแค่วิธีแสดง ระดับจอ: Scene = 1, จอ Eva = 2, หน้าเซนเซอร์ = 3, serial = 4</div>

---

<!-- _class: sec -->

<div class="when">0:30 – 2:00 ลงมือ กิจกรรม 1 → 4</div>

<!-- nopic-ok: หน้าเปิดส่วนลงมือ (divider) ภาพอยู่ในหน้ากิจกรรมแต่ละหน้า -->
# กิจกรรมของวันนี้

<div class="lead">ทำคนเดียวได้ทุกกิจกรรม AI จะตอบผิดบ้างเป็นเรื่องปกติ จดตามที่เห็นจริง ตารางที่มีเลขจริงบอกได้มากกว่าคำว่า "ใช้ได้"</div>

<div class="flow"><b>กิจกรรม 1<br>นับเสียงไอ</b><i>→</i><b>กิจกรรม 2<br>คลื่นเสียงบนจอ</b><i>→</i><b>กิจกรรม 3<br>วัดประตูด้วยเลข</b><i>→</i><b>กิจกรรม 4<br>ปรับให้หน้างาน</b><i>→</i><b>งานรวม<br>สร้างประตูสามทาง</b></div>

<div class="budget"><span>ทุกกิจกรรมเริ่มที่ <b>Program to Device</b></span><span>บอร์ดรันโมเดลได้ <b>ทีละตัว</b></span><span>คลิปเสียงไอในมือถือ <b>เปิดเบา ๆ ใกล้ไมค์</b></span><span>บอร์ดมีปัญหา: <b>Run on Emulator</b></span><span>ติดขัด: ใบงานข้อ 8</span></div>

<div class="tip"><b>วิธีเปิดตัวอย่าง</b> <b>Examples</b> → พิมพ์ชื่อใน <b>Search examples...</b> → คลิกการ์ด → <b>Open in Python</b> รอ 2-7 วินาทีให้ตัวอย่างโหลด ถ้าขึ้น "No examples match" ให้รอแล้วดูอีกครั้ง<br>ใช้แท็บ IDE ที่ขวาบนขึ้น <b>Connected</b> กด <b>Program to Device</b> ถ้าถามว่าแทนที่โปรแกรมเดิมไหม กด <b>Replace</b> ลิงก์ในสไลด์เปิดแท็บใหม่ที่ยังไม่ Connect ใช้รันใน Emulator ได้</div>

<div class="chal"><b>ท้าทาย:</b> ใครได้ "เตือนผิด" น้อยที่สุดใน 10 ครั้ง โดยยังจับเหตุการณ์จริงได้ครบ?</div>

---

## กิจกรรม 1 นับเสียงไอด้วยโมเดลในบอร์ด

<div class="play">
<div>
<div class="shot"><img src="img/ex/hmi-ai-cough-monitor.webp" alt="จอนับเสียงไอ ชื่อโมเดล Cough Detection คะแนน และตัวนับครั้ง" style="max-height:300px"></div>
<div class="credit">ภาพจาก BENTO Emulator, <a href="https://ide.bentoedge.com/?example=hmi-ai-cough-monitor" target="_blank">hmi-ai-cough-monitor</a> ใช้จริง: ตึกผู้ป่วยนับเสียงไอรายโซน (ภารกิจ Scene <code>ai_cough_trend</code> ตัวอย่างของภารกิจคือ <code>hmi-healthcare-scene-mid</code> อ่านและรันใน Emulator เท่านั้น ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10)</div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทาย:</b> พูดปกติใกล้ไมค์ ตัวเลข "ครั้ง" จะเดินไหม</div>
</div>
</div>

---

## กิจกรรม 1 · ทำตาม

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/act1-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" style="max-height:360px"></div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>hmi-ai-cough-monitor</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>Smart HMI: เฝ้าฟังเสียงไอ</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 1 · ทำตาม (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/act1-2.webp" alt="เลข 5 บรรทัด SCENE_IP เลข 6 บรรทัด CLIENT เลข 7 ปุ่ม Program to Device เลข 8 ปุ่ม Replace" style="max-height:360px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> ดูบรรทัด 1 <code>SCENE_IP = ""</code> ปล่อยว่างไว้</span></li>
<li><span>ใน <b>BENTO IDE</b> เลื่อนไปบรรทัด 66 แก้ <code>CLIENT</code> ให้ลงท้ายด้วยเลขโต๊ะ</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
</ol>
</div>
</div>

---

## กิจกรรม 1 · ทำตาม (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/act1-3.webp" alt="เลข 9 ปุ่ม OK ใต้ Upload Successful เลข 10 ชื่อโมเดลบนบอร์ด เลข 11 ไมค์บนบอร์ด เลข 12 ไมค์บนบอร์ดตอนพูด" style="max-height:360px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 8">
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>ที่<b>จอ</b> รอจนขึ้น <b>โมเดลบนบอร์ด: Cough Detection</b> (ราว 15 วินาที)</span></li>
<li><span>ที่<b>บอร์ด</b> ไอใกล้ไมค์ หรือเปิดคลิปเสียงไอ 5 ครั้ง</span></li>
<li><span>ที่<b>บอร์ด</b> พูดปกติใกล้ไมค์ 5 ครั้ง</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 1 · ทำตาม (ต่อ 3)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/act1-4.webp" alt="เลข 13 ตัวนับครั้ง เลข 14 ส่วน SECURITY" style="max-height:260px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 12">
<li><span>ที่<b>จอ</b> จดตัวเลข <b>ครั้ง</b> ว่าเดินตอนไอกี่ครั้ง ตอนพูดกี่ครั้ง</span></li>
<li><span>ใน <b>BENTO IDE</b> เลื่อนไปบรรทัด 27 อ่านส่วน <code># SECURITY</code> จดว่าอะไรส่ง อะไรไม่ออกจากบอร์ด</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ชื่อโมเดลบนจอ ตัวเลข "ครั้ง" เดินขึ้นตอนไอ และตอบได้ว่าเสียงจากไมค์ออกจากบอร์ดไหม ไอครบ 5 ครั้งใน 1 นาที ข้อความแดง "ไอถี่" จะขึ้น</div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> บอร์ดมีปัญหา: กด <b>▶ Run on Emulator</b> เปิดแผง <b>EDGE AI</b> ใต้จอจำลอง กด <b>Start</b> ที่ <b>Audio in</b> (ผลเป็นผลจำลอง)</div>

---

## หัวใจของโค้ด: เรียกโมเดลในบอร์ด สี่คำสั่ง

<div class="cols">
<div>

```python
# hmi-ai-cough-monitor (ย่อ ตัด try/except)
MODEL = "Cough Detection"   # ชื่อต้องตรงเป๊ะ
def find_model():           # A หาจากชื่อ ไม่ใช้เลขลำดับ
    for m in edge_ai.models():
        if m["name"] == MODEL:
            return m
    return None

edge_ai.select(m["index"])  # โหลดและเริ่ม (ได้ถึง 15 วินาที)
...
finally:
    edge_ai.stop()          # C คืนแกน AI เสมอ
```

</div>
<div>

```python
r = edge_ai.result()
if not r or r["label"] is None or r["seq"] == S["rseq"]:
    return                  # B ไม่มีผลใหม่ อย่านับซ้ำ
S["rseq"] = r["seq"]
sc = r["scores"]            # คะแนนทุกคลาส 0.0-1.0
e = 0                       # คลาส 0 = ไม่มีเหตุการณ์
for c in range(1, len(sc)):
    if sc[c] > sc[e] or not e:
        e = c
p = int(sc[e] * 100 + 0.5)  # คะแนนเป็น %
```

<p style="font-size:.7em">C ในโค้ด: บอร์ดรันโมเดลได้ทีละตัว ถ้าไม่ <code>stop()</code> ตัวเดิม ตัวถัดไปจะไม่ทำงาน</p>

</div>
</div>

<div class="cols"><div class="c40"><div class="shot"><img src="img/dots/s04/cough-dots.webp" alt="จอนับเสียงไอ A ที่ชื่อโมเดล B ที่ตัวเลขครั้ง C ที่คะแนนไอ 97%" style="max-height:150px"></div></div><div>
<div class="dots">

A `m["name"] == MODEL and (b is not False if BUILTIN` (บรรทัด 250 ใน `for m in ms:`) → หาโมเดลจากชื่อ และเลือกตัวในบอร์ดหรือตัวที่ติดตั้งเองตาม `BUILTIN` เพราะเลขลำดับเปลี่ยนได้เมื่อติดตั้งตัวใหม่ เจอแล้วจอขึ้น "โมเดลบนบอร์ด: Cough Detection" (ภาพ A)
B `r["seq"] == S["rseq"]` (บรรทัด 431) → ผลเก่าไม่ถูกนับซ้ำ ตัวเลข "ครั้ง" จึงไม่กระโดดจากไอครั้งเดียว (ภาพ B)
C `show(score_lbl, "sc", "คะแนนไอ %d%%" % p)` (บรรทัด 477) → คะแนนของคลาสไอเป็น % ไม่ใช่ความดัง (ภาพ C)

</div>
</div></div>

---

## LVGL ขั้น 3: อ่านเร็ว วาดเป็นรอบ และมีงานเดียวที่แตะจอ

<div class="fig">
<svg viewBox="0 0 1000 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:250px" role="img" aria-label="สายโซ่ ไมค์ เข้า Eva Kit ลูป Python บน CM33 ฝากคำสั่งผ่านคิว IPC ให้งานวาดจอบน CM55 ซึ่งเป็นงานเดียวที่เรียก LVGL แล้วจอแสดงคลื่นเสียงและผล AI">
<g transform="translate(60 120)"><rect x="-16" y="-40" width="32" height="56" rx="16" fill="#546e7a"/><path d="M-26 0 a26 26 0 0 0 52 0 M0 26 V44 M-16 44 H16" fill="none" stroke="#546e7a" stroke-width="5"/></g>
<text x="60" y="196" font-size="16" fill="#37474f" text-anchor="middle">ไมค์ (I/O)</text>
<rect x="130" y="20" width="600" height="230" rx="18" fill="#e3f2fd" stroke="#1e88e5" stroke-width="3"/>
<text x="150" y="50" font-size="19" font-weight="700" fill="#1565c0">Eva Kit</text>
<rect x="160" y="70" width="210" height="120" rx="12" fill="#fff" stroke="#546e7a" stroke-width="2.5"/>
<text x="265" y="100" font-size="17" font-weight="700" fill="#263238" text-anchor="middle">ลูป Python (CM33)</text>
<text x="265" y="128" font-size="14" fill="#37474f" text-anchor="middle">อ่านไมค์ + ผล AI</text>
<text x="265" y="150" font-size="14" fill="#37474f" text-anchor="middle">ch.set_next() ฝากคำสั่ง</text>
<text x="265" y="172" font-size="14" fill="#37474f" text-anchor="middle">sleep_ms() ทุกรอบ</text>
<rect x="400" y="105" width="90" height="50" rx="8" fill="#fff8e1" stroke="#f5a623" stroke-width="2.5"/>
<text x="445" y="128" font-size="14" font-weight="700" fill="#e65100" text-anchor="middle">คิวคำสั่ง</text><text x="445" y="146" font-size="13" fill="#e65100" text-anchor="middle">(IPC)</text>
<rect x="520" y="70" width="190" height="120" rx="12" fill="#fff" stroke="#5e35b1" stroke-width="3"/>
<text x="615" y="100" font-size="17" font-weight="700" fill="#4527a0" text-anchor="middle">งานวาดจอ (CM55)</text>
<text x="615" y="128" font-size="14" fill="#37474f" text-anchor="middle">งานเดียวที่เรียก LVGL</text>
<text x="615" y="150" font-size="14" fill="#37474f" text-anchor="middle">กราฟ 128 จุดล่าสุด</text>
<text x="615" y="172" font-size="14" fill="#37474f" text-anchor="middle">(ring buffer)</text>
<g stroke="#455a64" stroke-width="3" fill="none"><path d="M92 120 H155"/><path d="M370 130 H396"/><path d="M490 130 H516"/><path d="M710 130 H790"/></g>
<g fill="#455a64"><path d="M155 120 l-10 -6 v12 z"/><path d="M396 130 l-10 -6 v12 z"/><path d="M516 130 l-10 -6 v12 z"/><path d="M790 130 l-10 -6 v12 z"/></g>
<g opacity="0"><animateMotion dur="5s" repeatCount="indefinite" path="M100 120 H160 M370 130 H790" keyPoints="0;1" keyTimes="0;1" calcMode="linear"/><animate attributeName="opacity" dur="5s" repeatCount="indefinite" values="0;1;1;0" keyTimes="0;0.05;0.9;1"/><circle r="7" fill="#ff00ff"/></g>
<rect x="795" y="70" width="190" height="120" rx="12" fill="#0d1117" stroke="#263238" stroke-width="3"/>
<polyline points="810,130 825,110 840,150 855,100 870,160 885,120 900,135 915,125 930,130 945,128 970,130" fill="none" stroke="#ff00ff" stroke-width="3"/>
<text x="890" y="178" font-size="13" fill="#e6edf3" text-anchor="middle">จอ Eva (ระดับ 2)</text>
<text x="160" y="232" font-size="15" fill="#263238">อ่านได้เร็ว แต่วาดเป็นรอบ: hmi-ai-cough-monitor อ่านผล AI ทุก 100 ms วาดจอทุก 500 ms</text>
<text x="20" y="290" font-size="16" fill="#263238">สายโซ่ของวันนี้: I/O (ไมค์) → Eva Kit → จอของ Eva แล้วคาบ 5 จึงส่งต่อขึ้นโบรกเกอร์</text>
</svg>
</div>

<div class="cols">
<div>
<div class="see" style="margin:0"><b>ทำไมต้องมีงานเดียว:</b> LVGL ไม่ปลอดภัยเมื่อหลายงานเรียกพร้อมกัน ทีมที่ทำเฟิร์มแวร์เคยเจอบอร์ดค้าง (HardFault) เพราะสร้าง widget จากงานอื่นที่ไม่ใช่งานวาดจอ โมดูล <code>ui</code> จึงแค่ฝากคำสั่งเข้าคิว</div>
</div>
<div>
<div class="no" style="margin:0">โมดูล <code>ui</code> ที่เราใช้ไม่มี style, flex/grid, lv_timer และการเลือกฟอนต์ สิ่งเหล่านี้อยู่ในหน้าจอของเฟิร์มแวร์ซึ่งเขียนด้วย C วันนี้รู้เป็นแนวคิด มือเราใช้ลูป + <code>sleep_ms()</code> แทนตัวจับเวลา</div>
</div>
<div style="flex:0 0 26%"><div class="shot"><img src="img/dots/s04/s04-wave-letters.webp" alt="จอคลื่นเสียงจากไมค์ ตอนเงียบกับตอนมีเสียง" style="max-height:120px"></div><div class="credit">ภาพจาก BENTO Emulator, aiot-lvgl-sec3-ex14-audio-waveform ผลของงานวาดจอ (กิจกรรม 2)</div></div>
</div>

---

## LVGL ต่อเซนเซอร์: ลูกบิดขับหน้าปัดวงแหวน

<style scoped>.think,.see,.warn{font-size:.68em}</style>

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-lvgl-sec3-eva-ex02-arc-gauge.webp" alt="จอ Eva Kit หน้าปัดวงแหวนและเลขเปอร์เซ็นต์กลางวง" style="max-height:190px"></div>
<div class="credit">ภาพจาก BENTO Emulator ตัวอย่าง <code>aiot-lvgl-sec3-eva-ex02-arc-gauge</code></div>
</div>
<div>
<div class="think"><b>เทคนิค LVGL</b> แปลงค่า ADC เป็น 0 ถึง 100 แล้วส่งให้ <code>ui.Arc</code> เฉพาะเมื่อค่าเปลี่ยน (<code>if p != prev</code>) ไม่วาดซ้ำโดยไม่จำเป็น</div>
</div>
</div>


---

## LVGL ลูกบิด · ทำตาม

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/lvgl-pot-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" style="max-height:360px"></div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>Arc Gauge</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>หน้าปัดวงแหวนตามลูกบิด (Arc Gauge, Eva Kit)</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
</ol>
</div>
</div>

---

## LVGL ลูกบิด · ทำตาม (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/lvgl-pot-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful" style="max-height:360px"></div>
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

## LVGL ลูกบิด · ทำตาม (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/lvgl-pot-3.webp" alt="เลข 8 ลูกบิด POTEN บนบอร์ด เลข 9 วงโค้งและเลขเปอร์เซ็นต์" style="max-height:260px"></div>
<div class="credit">(ภาพ: Emulator)</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 7">
<li><span>ที่<b>บอร์ด</b> หมุนลูกบิด <b>POTEN</b></span></li>
<li><span>ที่<b>จอ</b> ดูส่วนโค้งกับเลขเปอร์เซ็นต์กลางวงขยับตาม</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> เลข 0 ถึง 100 เปอร์เซ็นต์ตามตำแหน่งลูกบิด</div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> จอไม่ตามลูกบิด กด <b>Program to Device</b> ใหม่ บอร์ดมีปัญหา: กด <b>▶ Run on Emulator</b> แทน แล้วหมุน กด หรือเขย่าในแผง <b>HW</b></div>

---

## LVGL ต่อ CAPSENSE: การแตะขับป้ายและแถบ

<style scoped>.think,.see,.warn{font-size:.68em}</style>

<div class="play">
<div>
<div class="shot"><img src="img/ex/dash-capsense.webp" alt="จอ CapSense การ์ดปุ่มสัมผัสและแถบสไลเดอร์" style="max-height:190px"></div>
<div class="credit">ภาพจาก BENTO Emulator ตัวอย่าง <code>dash-capsense</code></div>
</div>
<div>
<div class="think"><b>เทคนิค LVGL</b> <code>ui.Panel</code> หนึ่งแผงต่อกลุ่มค่า (layout) ป้ายเปลี่ยนข้อความและสีตามสถานะด้วย <code>.text(...)</code> กับ <code>.color(...)</code> และ <code>ui.Bar</code> ตามตำแหน่งสไลเดอร์</div>
</div>
</div>


---

## LVGL CAPSENSE · ทำตาม

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/lvgl-caps-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" style="max-height:360px"></div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>Card Dashboard</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>CapSense Card Dashboard</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
</ol>
</div>
</div>

---

## LVGL CAPSENSE · ทำตาม (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/lvgl-caps-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 แผ่นสัมผัสสองปุ่ม" style="max-height:360px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>ที่<b>บอร์ด</b> แตะแผ่นสัมผัส <b>CAPSENSE</b> ทีละปุ่ม</span></li>
</ol>
</div>
</div>

---

## LVGL CAPSENSE · ทำตาม (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/lvgl-caps-3.webp" alt="เลข 9 ป้ายปุ่มสัมผัส เลข 10 แถบสไลเดอร์ เลข 11 แถบสไลเดอร์และตัวนับ" style="max-height:360px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 8">
<li><span>ที่<b>จอ</b> ดูป้ายเปลี่ยนจาก <b>Released</b> เป็น <b>TOUCHED</b></span></li>
<li><span>ที่<b>บอร์ด</b> เลื่อนนิ้วบนแถบสไลเดอร์</span></li>
<li><span>ที่<b>จอ</b> ดูแถบกับเลข % ขยับ และตัวนับ <b>Touch Events</b> เพิ่ม</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ป้ายปุ่มสองป้าย แถบตำแหน่ง และตัวนับเปลี่ยนตามนิ้ว</div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> ป้ายไม่เปลี่ยนเมื่อแตะ กด <b>Program to Device</b> ใหม่ บอร์ดมีปัญหา: กด <b>▶ Run on Emulator</b> แทน แล้วหมุน กด หรือเขย่าในแผง <b>HW</b></div>

---

## กิจกรรม 2 ดูคลื่นเสียงบนจอ: รอบวาดและ ring buffer

<div class="play">
<div>
<div class="shot"><img src="img/dots/s04/s04-wave-letters.webp" alt="BENTO Emulator รัน aiot-lvgl-sec3-ex14-audio-waveform กราฟคลื่นสีชมพู แถบ Level และปุ่ม Pause" style="max-height:300px"></div>
<div class="credit">ภาพจาก BENTO Emulator, <a href="https://ide.bentoedge.com/?example=aiot-lvgl-sec3-ex14-audio-waveform" target="_blank">aiot-lvgl-sec3-ex14-audio-waveform</a> ใช้จริง: ช่างเห็นว่าไมค์ได้ยินจริงก่อนเชื่อผล AI คลื่นอยู่บนจอเท่านั้น ไม่ออกจากบอร์ด</div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทาย:</b> ถ้าบอร์ดวาดกราฟรอบละ 500 ms แทน 80 ms คลื่นจะยังดูทันเสียงไหม</div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> ขึ้น <code>ImportError dsp</code> แปลว่าเลือกบอร์ด reTerminal ให้สลับเป็น Eva Kit เส้นแบนนิ่ง คือยังไม่มีเสียงเข้า ตัวอย่างหยุดเองเมื่อครบ 2 นาที (<code>RUN_MS</code>) กด Program to Device ใหม่</div>
</div>
</div>

---

## กิจกรรม 2 · ทำตาม

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/act2-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" style="max-height:360px"></div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>aiot-lvgl-sec3-ex14-audio-waveform</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>รูปคลื่นเสียงจากไมค์ (Audio Waveform)</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 2 · ทำตาม (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/act2-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 ไมค์บนบอร์ด" style="max-height:360px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>ที่<b>บอร์ด</b> พูดหรือตบมือใกล้ไมค์</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 2 · ทำตาม (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/act2-3.webp" alt="เลข 9 คลื่นและแถบ Level บนจอ (BENTO Emulator) เลข 10 ปุ่ม Pause บนจอ เลข 11 บรรทัดจำนวนจุดกราฟ เลข 12 บรรทัดใส่จุดใหม่" style="max-height:360px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 8">
<li><span>ที่<b>จอ</b> ดูคลื่นกับแถบ <b>Level</b> ตอนเงียบเทียบตอนดัง</span></li>
<li><span>ที่<b>จอ</b> แตะปุ่ม <b>Pause</b></span></li>
<li><span>ใน <b>BENTO IDE</b> เลื่อนไปบรรทัด 108 อ่าน <code>ch.prop(ui.PROP_CHART_POINTS, N)</code> (กราฟเก็บ 128 จุด)</span></li>
<li><span>ใน <b>BENTO IDE</b> เลื่อนไปบรรทัด 86 อ่าน <code>ch.set_next(0, MID + d)</code> (จุดใหม่เข้า จุดเก่าหลุด)</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 2 · ทำตาม (ต่อ 3)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/act2-4.webp" alt="เลข 13 บรรทัด LOOP_MS เลข 14 ปุ่ม Program to Device เลข 15 ปุ่ม Replace" style="max-height:360px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 12">
<li><span>ใน <b>BENTO IDE</b> แก้บรรทัด 52 <code>LOOP_MS = 80</code> เป็น 500</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
</ol>
</div>
</div>

---

## กิจกรรม 2 · ทำตาม (ต่อ 4)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/act2-5.webp" alt="เลข 16 ปุ่ม OK ใต้ Upload Successful เลข 17 กราฟคลื่นบนจอ ใช้เป็นจุดดูเทียบความลื่น (BENTO Emulator)" style="max-height:260px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 15">
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>ที่<b>จอ</b> เทียบความลื่นของคลื่นกับรอบ 80 ms</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จุดใหม่ดันจุดเก่าออก (ring buffer) รอบ 500 ms คลื่นกระตุกตามเสียงไม่ทัน รอบ 80 ms ลื่นกว่า</div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> เส้นแบนนิ่งแปลว่ายังไม่มีเสียงเข้า ตัวอย่างหยุดเองเมื่อครบ 2 นาที รันใหม่ บอร์ดมีปัญหา: กด <b>▶ Run on Emulator</b> แทน แล้วหมุน กด หรือเขย่าในแผง <b>HW</b></div>

---

## กิจกรรม 2 ดูคลื่นเสียงบนจอ: รอบวาดและ ring buffer (ต่อ)

<div class="shot"><img src="img/dots/s04/wave-quiet-loud.webp" alt="ซ้ายห้องเงียบ เส้นเกือบนิ่ง Level 1% ขวามีเสียง คลื่นเต็มกรอบ Level 59%" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO Emulator, aiot-lvgl-sec3-ex14-audio-waveform (ซูมจากภาพหน้าก่อน)</div>

<div class="tip">ห้องเงียบเส้นเกือบนิ่ง เสียงพูดคลื่นเต็มกรอบ<br><b>ทำไมถึงเห็นแบบนี้:</b> กราฟ A (เงียบ) กับ C (ดัง) วาดจุดล่าสุดของเสียงจากไมค์ เสียงดังขึ้นคลื่นจึงสูงขึ้น แถบ Level B กับ D ขึ้นตาม (ซ้าย 1% ขวา 59%)</div>

<div class="hasb"><b>บอร์ดมีปัญหา:</b> กด <b>Run on Emulator</b> แล้วในแผง <b>HW</b> เลื่อนลูกบิดให้เกินครึ่ง ดูคลื่นกับแถบ Level</div>

---

## แลกกัน: ยืนยันมาก ตอบช้า ทดสอบด้วยตาราง ไม่ใช่ความรู้สึก

<div class="cols">
<div class="c55">

| | AI ตอบ **ใช่** | AI ตอบ **ไม่แน่ใจ** | AI ตอบ **ไม่ใช่** |
|---|---|---|---|
| **เหตุการณ์จริง** (ไอ 10 ครั้ง) | <span style="color:#2e7d32;font-weight:700">จับได้</span> | ให้คนไปดู | <span style="color:#c62828;font-weight:700">พลาด</span> |
| **ไม่ใช่เหตุการณ์** (พูด ตบมือ 10 ครั้ง) | <span style="color:#c62828;font-weight:700">เตือนผิด</span> | ให้คนไปดู | <span style="color:#2e7d32;font-weight:700">ถูก</span> |

<div class="shot"><img src="img/dots/s04/gate-count.webp" alt="บรรทัดตัวนับ ใช่ 0 ไม่แน่ใจ 0 ไม่ใช่ 0 ในกรอบบน และบรรทัด K=3 N=5 ในกรอบล่าง" style="max-height:100px"></div>
<div class="credit">ตัวนับกิจกรรม 3 (Emulator) ใช้กรอกตารางนี้</div>

<div class="tip">ทดสอบห่างกันครั้งละ 3 วินาที ให้กลับเป็น "ไม่ใช่" ก่อน<br>เปลี่ยนทีละอย่าง (K, N <b>หรือ</b> เกณฑ์) แล้ววัดใหม่</div>

</div>
<div>

| K, N | เตือนผิด | ตอบช้าลงอย่างน้อย |
|---|---|---|
| 1, 1 | มาก | ~1 ผล |
| 3, 5 | น้อยลง | 3 × 100 ms |
| 5, 5 | น้อยที่สุด | 5 × 100 ms |

<div class="think">หน้างานของเรา <b>พลาด</b> กับ <b>เตือนผิด</b> อันไหนแพงกว่า ห้องผู้ป่วย: พลาดแพงกว่า เครื่องที่หยุดแล้วเสียเงิน: เตือนผิดแพงกว่า</div>

</div>
</div>

<div class="warn">ระบบหยุดฉุกเฉินของเครื่องจักร <b>อยู่ที่เครื่องเสมอ</b> ไม่อยู่ที่จอหรือ AI (หัวไฟล์ <a href="https://ide.bentoedge.com/?example=hmi-ai-machine-vibration" target="_blank"><code>hmi-ai-machine-vibration</code></a>)</div>

<div class="think"><b>ทายก่อนกิจกรรม 3:</b> เปลี่ยนจาก K, N = 3, 5 เป็น 1, 1 แล้วเตือนผิดใน 10 ครั้งจะเพิ่มกี่ครั้ง จดเลขไว้ก่อนวัด</div>

---

## กิจกรรม 3 · คัดลอกไฟล์ของคอร์ส

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/copy-1.webp" alt="เลข 1 หัวไฟล์บน GitHub เลข 2 ไอคอน Copy raw file เลข 3 แท็บ Python เลข 4 พื้นที่ตัวแก้โค้ด" style="max-height:360px"></div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>Chrome</b> เปิดลิงก์ <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s04-eva-edge-ai/examples/s04_confidence_gate.py" target="_blank"><code>s04_confidence_gate.py</code></a> บน GitHub</span></li>
<li><span>ใน <b>Chrome</b> กดไอคอน <b>Copy raw file</b> ข้างปุ่ม Raw</span></li>
<li><span>ใน <b>BENTO IDE</b> กดแท็บ <b>Python</b></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกในตัวแก้โค้ด</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 3 · คัดลอกไฟล์ของคอร์ส (ต่อ)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/copy-2.webp" alt="เลข 5 โค้ดเดิมในตัวแก้ เลข 6 บรรทัดแรกหลังวาง" style="max-height:260px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> กด Ctrl+A (Mac ⌘A) เลือกโค้ดเดิมทั้งหมด</span></li>
<li><span>ใน <b>BENTO IDE</b> กด Ctrl+V (Mac ⌘V) วางทับ</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> บรรทัด 1 ขึ้น <code># s04_confidence_gate.py</code> (ถ้าไฟล์นี้อยู่ใน IDE แล้ว ข้ามขั้นชุดนี้)</div>
</div>
</div>

---

## กิจกรรม 3 · วัดด้วยตัวเลข

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/act3-1.webp" alt="เลข 1 บรรทัด DEVICE_ID เลข 2 ปุ่ม Program to Device เลข 3 ปุ่ม Replace เลข 4 ปุ่ม OK ใต้ Upload Successful" style="max-height:360px"></div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> แก้บรรทัด 26 <code>DEVICE_ID = "eva-00"</code> เป็นเลขโต๊ะ</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
</ol>
</div>
</div>

---

## กิจกรรม 3 · วัดด้วยตัวเลข (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/act3-2.webp" alt="เลข 5 หัวจอและช่องคำตอบ เลข 6 ปุ่ม Console สีเขียวบนจอประตูความมั่นใจ (ภาพจาก Emulator) เลข 7 บรรทัด WANT เลข 8 ไมค์บนบอร์ด" style="max-height:360px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ที่<b>จอ</b> ดูหัวจอ <b>ประตูความมั่นใจของ AI</b> กับช่อง <b>AI ตอบว่า</b></span></li>
<li><span>ที่<b>จอ</b> แตะปุ่ม <b>Console</b> สีเขียวมุมขวาล่าง ดูบรรทัด "บอร์ดนี้มีโมเดล _ ตัว" กับรายชื่อ</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าชื่อโมเดลไม่ตรง แก้ <code>WANT</code> บรรทัด 29–30 ให้ตรงที่เห็น คงไว้สองบรรทัด แล้วส่งใหม่</span></li>
<li><span>ที่<b>บอร์ด</b> ทำเหตุการณ์จริง (เช่นไอ) 10 ครั้ง เว้นครั้งละ 3 วินาที จดคำตอบลงตาราง</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 3 · วัดด้วยตัวเลข (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/act3-3.webp" alt="เลข 9 ตัวนับคำตอบ เลข 10 บรรทัด K, N เลข 11 ปุ่ม Program to Device เลข 12 ปุ่ม Replace" style="max-height:360px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 8">
<li><span>ที่<b>บอร์ด</b> ทำสิ่งที่ไม่ใช่เหตุการณ์ (พูด ตบมือ เคาะโต๊ะ) 10 ครั้ง จดคำตอบ</span></li>
<li><span>ใน <b>BENTO IDE</b> แก้บรรทัด 31 เป็น <code>K, N = 1, 1</code></span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
</ol>
</div>
</div>

---

## กิจกรรม 3 · วัดด้วยตัวเลข (ต่อ 3)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/act3-4.webp" alt="เลข 13 ปุ่ม OK ใต้ Upload Successful เลข 14 ไมค์บนบอร์ด และบรรทัด K และ N เลข 15 แถวออกจากบอร์ด" style="max-height:360px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 12">
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>ที่<b>บอร์ด</b> ทดสอบ 10 + 10 ครั้งซ้ำ จดแถว K, N = 1, 1</span></li>
<li><span>ที่<b>จอ</b> ดูแถว <b>ออกจากบอร์ด:</b> (บรรทัดเดียวกับใน TERMINAL ทุก 3 วินาที)</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ตัวนับ ใช่ / ไม่แน่ใจ / ไม่ใช่ ขึ้นตามคำตอบ และตารางครบด้วยเลขที่เห็นจริง</div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> บอร์ดมีปัญหา: กด <b>▶ Run on Emulator</b> จดตารางเหมือนกัน เขียนกำกับ "จำลอง"</div>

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
    for p in history:            # A N ผลล่าสุด
        if p >= confirm_at:
            hits += 1
    if hits >= K:                # B ครบ K จึงตอบใช่
        return YES
    if history[-1] >= enter_at:  # C ได้ยินแต่ยังไม่พอ
        return UNSURE
    return NO
```

</div>
<div>

<div class="shot"><img src="img/dots/s04/gate-verdict.webp" alt="จอ s04_confidence_gate.py A ที่ K=3 N=5 B ที่ช่อง AI ตอบว่า ไม่ใช่ C ที่ตัวนับ" style="max-height:170px"></div>

<div class="dots">

A `for p in history:` (บรรทัด 102) → นับคะแนนใน N ผลล่าสุด ค่ามาจาก `K, N = 3, 5` (บรรทัด 31) จอบอก "K=3 N=5" (ภาพ A)
B `if hits >= K:` → `return YES` → ช่อง "AI ตอบว่า" เป็น ใช่ ช้าลง ≈ K × `POLL_MS` ขึ้นไป ภาพนี้ยังเป็น ไม่ใช่ (ภาพ B)
C `return UNSURE` → นับแยกในบรรทัด "ใช่ 0 - ไม่แน่ใจ 0 - ไม่ใช่ 0" ช่องกลางนี้งานรวมต้องตัดสินว่าทำอะไร (ภาพ C)

</div>

<div class="cap">ไฟล์ของคอร์ส ลอกแบบ edge_ai ทั้งชุดจาก <a href="https://ide.bentoedge.com/?example=hmi-ai-cough-monitor" target="_blank">hmi-ai-cough-monitor</a> แต่ตัดเหลือเรื่องเดียว: คำตอบสามทาง</div>

</div>
</div>

---

## อะไรออกจากบอร์ด: ชี้ได้ในโค้ด และเห็นได้บนจอ

<div class="cols">
<div class="c60">
<div class="fig">
<svg viewBox="0 0 1000 260" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:170px" role="img" aria-label="เสียงจากไมค์เข้าโมเดลในบอร์ด ผ่านประตูความมั่นใจ แล้วออกจากบอร์ดได้เฉพาะคลาสกับคะแนน เสียงดิบถูกกันไว้">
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
<text x="20" y="252" font-size="16" fill="#263238">วันนี้ SCENE_IP ว่าง จึงไม่มีอะไรออกจากบอร์ดเลย คาบ 9 ต่อ Scene แล้วจะออกเฉพาะกล่องเขียว</text>
</svg>
</div>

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

</div>
<div>
<div class="shot"><img src="img/dots/s04/farm-ai-mark.webp" alt="BENTO Scene ข้อความผล AI หนึ่งแถว A ที่ช่อง m B ที่ช่อง e" style="max-height:230px"></div>
<div class="credit">ภาพจาก BENTO Scene ข้อมูลจำลองของ Scene ฟาร์ม (ไม่ใช่จาก hmi-ai-cough-monitor) รูปแบบเดียวกับ ai_payload()</div>
<div class="dots">

A `"m": [mid],` (บรรทัด 121) → ช่อง m มีแค่รหัสโมเดล (ภาพ A)
B `"e": [[0, ci, t_ms, pct, dur, eid]],` (บรรทัด 122) → ช่อง e มีแค่ตัวเลข คลาส เวลา คะแนน ความยาว เลขเหตุการณ์ ไม่มีเสียง ไม่มีชื่อคน (ภาพ B)

</div>
<p style="font-size:.66em">broker เป็น MQTT ธรรมดาในเครือข่ายปิดของ Scene จึงห้ามชี้ไป broker สาธารณะ</p>
</div>
</div>

---

## กิจกรรม 4 ปรับ AI ให้เข้ากับหน้างานของฉัน

<div class="play">
<div>
<div class="shot"><img src="img/ex/hmi-ai-baby-cry-watch.webp" alt="จอเสียงเด็กร้อง ร้องมากี่วินาที" style="max-height:200px"></div>
<div class="credit">ภาพจาก BENTO Emulator, <a href="https://ide.bentoedge.com/?example=hmi-ai-baby-cry-watch" target="_blank">hmi-ai-baby-cry-watch</a></div>

| แถว | ตัวเลขที่ลองแก้ |
|---|---|
| [`hmi-ai-cough-monitor`](https://ide.bentoedge.com/?example=hmi-ai-cough-monitor) | บรรทัด 76 `ALERT_N, ALERT_MS = 5, 60000` |
| [`hmi-ai-baby-cry-watch`](https://ide.bentoedge.com/?example=hmi-ai-baby-cry-watch) | บรรทัด 78 `ALERT_MS` และบรรทัด 73 `END_MS` |
| [`hmi-ai-gesture-lamp`](https://ide.bentoedge.com/?example=hmi-ai-gesture-lamp) | บรรทัด 70 `K, N = 3, 5` |

</div>
<div>
<div class="goal" style="margin-top:0"><b>ทำเอง:</b> เปลี่ยนตัวเลข 1 ตัวด้วยเหตุผลจากหน้างานจริงในบทสัมภาษณ์ แล้วชี้ได้ว่าอะไรออกจากบอร์ด</div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> คิดเหตุผลไม่ออก ถามตัวเองว่า "ถ้าเตือนบ่อยไป คนหน้างานจะทำอะไร" <code>5, 60000</code> แปลว่า 5 ครั้งใน 60 วินาที</div>
</div>
</div>

---

## กิจกรรม 4 · ทำตาม

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/act4-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" style="max-height:360px"></div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ id ของแถวที่เลือกจากตาราง</span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ดของตัวอย่างนั้น</span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 4 · ทำตาม (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/act4-2.webp" alt="เลข 5 บรรทัด ALERT_N เลข 6 บรรทัด ALERT_MS เลข 7 บรรทัด K, N เลข 8 ปุ่ม Program to Device" style="max-height:360px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> แถวเสียงไอ: แก้บรรทัด 76 <code>ALERT_N, ALERT_MS</code> (ทำเฉพาะแถวที่เลือก)</span></li>
<li><span>ใน <b>BENTO IDE</b> แถวเด็กร้อง: แก้บรรทัด 78 <code>ALERT_MS</code> หรือบรรทัด 73 <code>END_MS</code></span></li>
<li><span>ใน <b>BENTO IDE</b> แถวท่าทาง: แก้บรรทัด 70 <code>K, N = 3, 5</code></span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 4 · ทำตาม (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/act4-3.webp" alt="เลข 9 ปุ่ม Replace เลข 10 ปุ่ม OK ใต้ Upload Successful เลข 11 จอตัวอย่างหลังแก้ เลข 12 ฟังก์ชัน ai_payload" style="max-height:360px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 8">
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>ที่<b>จอ</b> ดูว่าพฤติกรรมเปลี่ยนตามเลขที่แก้ จดเหตุผลจากหน้างาน 1 ประโยค</span></li>
<li><span>ใน <b>BENTO IDE</b> แถวเสียงไอบรรทัด 117 หา <code>ai_payload()</code> (แถวอื่นดูใน OUTLINE) จดทุกช่องที่ส่งออก</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> พฤติกรรมบนจอเปลี่ยนตามตัวเลขที่แก้ (เด็กร้อง: แถบแดงขึ้นเมื่อร้องเกิน <code>ALERT_MS</code>) และไม่มีเสียงหรือค่าดิบในข้อความ</div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> บอร์ดมีปัญหา: กด <b>▶ Run on Emulator</b> ทำได้ทั้งหมด ผลเป็นผลจำลอง</div>

---

## กิจกรรม 4 ปรับ AI ให้เข้ากับหน้างานของฉัน (ต่อ)

<div class="cols"><div class="c40"><div class="shot"><img src="img/dots/s04/farm-ai-row.webp" alt="BENTO Scene ข้อความผล AI หนึ่งแถว ช่อง m และ e" style="max-height:300px"></div><div class="credit">ภาพจาก BENTO Scene ข้อมูลจำลองของ Scene ฟาร์ม รูปแบบแถวเดียวกับที่ hmi-ai-* ส่ง</div></div><div>
<div class="tip">ทดสอบบนบอร์ดจริงหลังกด <b>Program to Device</b> ใช้จริง: จอเฝ้าห้องเด็กเตือนพ่อแม่ (Scene <code>ai_baby_cry</code> ใช้ตัวอย่างชื่อ <code>hmi-living-scene-mid</code> อ่านและรันใน Emulator เท่านั้น ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10) แถวใน <code>e</code> ดูคอมเมนต์ <code># one event row [model, class, onset ms, peak %, length ms, id]</code></div>
<p style="font-size:.74em"><b>ทำไมถึงเห็นแบบนี้:</b> ในภาพ แถวใน <code>e</code> เป็นตัวเลขหกตัวเรียงตามคอมเมนต์นี้ ไม่มีเสียงหรือค่าดิบปน</p>
</div></div>

---

## งานรวม · ทำตาม

**ระดับ 5** ต่อจาก `s04_confidence_gate.py` (คืนเป็น `K, N = 3, 5` ก่อน) แก้จากล่างขึ้นบน เลขบรรทัดจะได้ไม่เลื่อน โค้ด ก ง จ อยู่ในใบงาน

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/total-1.webp" alt="เลข 1 บรรทัด pass เลข 2 บรรทัด draw เลข 3 บรรทัด lcd.print เลข 4 บรรทัดว่างใต้ gate" style="max-height:360px"></div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> (ก) ใต้บรรทัด 214 <code>pass</code> เติมสองบรรทัดดับไฟ (โค้ด ก)</span></li>
<li><span>ใน <b>BENTO IDE</b> (ข) ใต้บรรทัด 202 เติม <code>show_leds(verdict, (now // 1000) % 2 == 0)</code></span></li>
<li><span>ใน <b>BENTO IDE</b> (ค) บรรทัด 197 เติม <code>, action(new)</code> ก่อนวงเล็บปิด</span></li>
<li><span>ใน <b>BENTO IDE</b> (ง) ใต้บรรทัด 110 เติมฟังก์ชัน <code>action()</code> (โค้ด ง)</span></li>
</ol>
</div>
</div>

---

## งานรวม · ทำตาม (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/total-2.webp" alt="เลข 5 บรรทัดว่างใต้ read_result เลข 6 บรรทัด WORD_COL เลข 7 บรรทัด import เลข 8 บรรทัด WANT" style="max-height:360px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>BENTO IDE</b> (จ) ใต้บรรทัด 94 เติมฟังก์ชัน <code>show_leds()</code> (โค้ด จ)</span></li>
<li><span>ใน <b>BENTO IDE</b> (ฉ) ใต้บรรทัด 45 เติม <code>LED_OK, LED_WARN, LED_ALERT = 1, 2, 0</code></span></li>
<li><span>ใน <b>BENTO IDE</b> (ช) บรรทัด 19 เติม <code>, gpio</code> ท้ายบรรทัด</span></li>
<li><span>ใน <b>BENTO IDE</b> แก้ <code>WANT</code> (เดิมบรรทัด 29–30) เป็นโมเดลที่ตรงหน้างาน คงไว้สองบรรทัด</span></li>
</ol>
</div>
</div>

---

## งานรวม · ทำตาม (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/total-3.webp" alt="เลข 9 ตำแหน่งฟังก์ชัน action เลข 10 ปุ่ม Program to Device เลข 11 ปุ่ม Replace เลข 12 ปุ่ม OK ใต้ Upload Successful" style="max-height:360px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 8">
<li><span>ใน <b>BENTO IDE</b> แก้ข้อความใน <code>action()</code> ว่า "ไม่แน่ใจ" ที่หน้างานต้องทำอะไร</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
</ol>
</div>
</div>

---

## งานรวม · ทำตาม (ต่อ 3)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/total-4.webp" alt="เลข 13 ไมค์บนบอร์ด เลข 14 บรรทัด K และ N เลข 15 แถวออกจากบอร์ด" style="max-height:360px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 12">
<li><span>ที่<b>บอร์ด</b> ทดสอบ 20 ครั้ง (เหตุการณ์จริง 10 ไม่ใช่เหตุการณ์ 10) ดูไฟ 3 แบบ แล้วตัดสินว่าจะใช้ K, N เท่าไร</span></li>
<li><span>ที่<b>จอ</b> คำนวณว่า K, N ที่จะใช้ทำให้ตอบช้าลงอย่างน้อยกี่ ms (K × <code>POLL_MS</code>)</span></li>
<li><span>ที่<b>จอ</b> อ่านแถว <b>ออกจากบอร์ด:</b> แล้วเขียน "สิ่งที่ออกจากบอร์ดคือ ___ สิ่งที่ไม่ออกคือ ___"</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ไฟ 3 แบบแสดง 3 คำตอบถูก ตาราง 20 ครั้งเป็นเลขจริง เลือก K, N พร้อมเหตุผล และบรรทัดความเป็นส่วนตัวตรงกับ <code>summary()</code></div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> บอร์ดมีปัญหา: กด <b>▶ Run on Emulator</b> ผลเป็นผลจำลอง เขียนกำกับ "จำลอง" ขึ้น error หลังเติมโค้ด ดูว่าเติมจากล่างขึ้นบนหรือยัง</div>

---

## งานรวม: สร้าง AI ที่ตอบว่าไม่แน่ใจได้ ให้หน้างานฉัน (ต่อ)

<div class="cols">
<div class="c60">
<div class="boss">


**ควรเห็น:** ① ไฟ 3 แบบแสดง 3 คำตอบถูก (บนบอร์ด) ② ตาราง 20 ครั้งเป็นเลขที่เห็นจริง ③ K, N พร้อมเหตุผลและเวลาที่ช้าลง 1 ประโยค ④ บรรทัดความเป็นส่วนตัวตรงกับ `summary()`

</div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> ขึ้น error หลังเติมโค้ด ดูว่าเติมจากล่างขึ้นบนหรือยัง เลขบรรทัดจะไม่เลื่อน บอร์ดมีปัญหา: ทำข้อ 1 ถึง 5 บน Emulator ผลจำลองเขียนกำกับ "จำลอง"</div>
<div class="dots">

A `lbl_out.text("ออกจากบอร์ด: " + last_line[:60])` (บรรทัด 149) → แถวนี้คือผลของ `summary()` มีแค่ id, verdict, pct, model (ภาพ A)
B `lbl_count.text("ใช่ %d - ไม่แน่ใจ %d - ไม่ใช่ %d" % tuple(counts))` (บรรทัด 147) → ตัวนับที่ใช้กรอกตาราง 20 ครั้ง (ภาพ B)

</div>
</div>
<div>
<div class="fig">
<svg viewBox="0 0 440 200" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:150px" role="img" aria-label="ไฟสามแบบบนบอร์ดตามคำตอบของประตู">
<rect x="10" y="10" width="420" height="180" rx="16" fill="#263238"/>
<g font-size="18" font-weight="700" fill="#fff">
<g opacity=".25"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" calcMode="discrete" values=".25;.25;1;.25" keyTimes="0;0.33;0.66;1"/><circle cx="60" cy="50" r="20" fill="#e53935"/></g>
<text x="96" y="57">ใช่ = ไฟเตือนติด</text>
<g opacity=".25"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" calcMode="discrete" values=".25;1;.4;1;.25;.25" keyTimes="0;0.33;0.41;0.5;0.58;1"/><circle cx="60" cy="100" r="20" fill="#ffb300"/></g>
<text x="96" y="107">ไม่แน่ใจ = อีกดวง กะพริบช้า</text>
<circle cx="60" cy="150" r="20" fill="#455a64" stroke="#90a4ae" stroke-width="3"/>
<text x="96" y="157">ไม่ใช่ = ไฟดับ</text>
</g>
</svg>
</div>
<div class="shot"><img src="img/dots/s04/gate-out.webp" alt="จอ s04_confidence_gate.py A ที่แถว ออกจากบอร์ด B ที่ตัวนับ C บรรทัด K และ N" style="max-height:100px"></div>
<div class="credit">ภาพจาก BENTO Emulator ก่อนเติมงานรวม</div>
</div>
</div>

---

## ด่านของคาบ: โค้ชติ๊ก 3 ข้อ

<ul class="ticks">
<li><span><b>ด่าน 0 (10 นาทีแรกของงานลงมือ)</b> จอ <code>hmi-ai-cough-monitor</code> บน Emulator ขึ้น "โมเดลบนบอร์ด: Cough Detection" และชี้ได้ว่าตัวเลขไหนคือคะแนน</span></li>
<li><span><b>กิจกรรม 3</b> ตาราง K, N สองแถวมีเลขที่เห็นจริงครบ และบอกได้ว่า "เตือนผิด" เปลี่ยนไปกี่ครั้งเมื่อเปลี่ยน K, N</span></li>
<li><span><b>งานรวม</b> บอกได้ว่า "ไม่แน่ใจ" ที่หน้างานตัวเองทำอะไร และชี้ใน <code>ai_payload()</code> หรือ <code>summary()</code> ว่าออกจากบอร์ดแค่คลาสกับคะแนน</span></li>
</ul>

<div class="cols">
<div>
<div class="goal"><b>แฟ้มหลักฐาน 3 ชิ้น</b><br>1. ภาพจอ (Emulator หรือบอร์ด) ที่ขึ้นคำตอบสามทาง<br>2. บรรทัดที่แก้ เช่น <code>K, N</code> หรือ <code>action()</code><br>3. คำอธิบาย 2 บรรทัดว่าแก้ทำไม</div>
<div class="shot"><img src="img/dots/s04/gate-screen.webp" alt="ตัวอย่างภาพหลักฐานชิ้นที่ 1 จอ s04_confidence_gate.py ช่อง AI ตอบว่า และตัวนับสามทาง" style="max-height:170px"></div>
<div class="credit">ตัวอย่างภาพหลักฐานชิ้นที่ 1: BENTO Emulator, s04_confidence_gate.py</div>
</div>
<div>
<div class="coach"><b>ไปต่อ 1 ข้อ</b> โค้ชเขียน 1 บรรทัดในแฟ้มหลักฐาน ว่าคาบหน้าควรลองอะไรเพิ่ม<br><br>ติดแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย</div>
</div>
</div>

---

## ติดตั้งโมเดลจาก Local Edge AI Store

<p style="font-size:.74em;margin:0">ใช้กับเพิ่มเติม A เท่านั้น <b>บนบอร์ดจริง:</b> ต้องล็อกอิน GitHub และต่อบอร์ดผ่าน USB (WebSerial) ไม่มีบอร์ดใช้ทาง Emulator ด้านล่าง</p>

<div class="shot"><img src="img/course/edgeai-store-top.webp" alt="หน้า Edge AI model catalog แถบ No board connected ปุ่ม Re-check และ Connect a board" style="max-height:300px"></div>
<div class="credit">ภาพจาก Local Edge AI Store ใน Chrome ตอนยังไม่ต่อบอร์ด</div>

<p style="font-size:.74em"><b>ทำไมถึงเห็นแบบนี้:</b> แถบในภาพขึ้น "No board connected" เพราะยังไม่ได้กด <b>Connect a board</b> หน้าถัดไปจึงเริ่มจาก Disconnect ใน IDE แล้วต่อบอร์ดกับหน้านี้</p>

---

## ติดตั้งโมเดล · ทำตาม

<div class="boardcheck" style="background:#fff3e0;border-left:6px solid #ef6c00;border-radius:8px;padding:.2em .6em;margin:.15em 0;font-size:.58em;line-height:1.35"><b>เช็คก่อนต่อบอร์ด:</b> ที่จอบอร์ด หน้า Home › การ์ด <b>BENTO Playground</b> ถ้ายังมีโปรแกรมเก่ารันอยู่ ให้ลบก่อน<br>· กดปุ่มถังขยะที่แถวบนของหน้า (ถ้าขึ้น <b>Tap again</b> ให้กดซ้ำ)<br>· ถ้าโปรแกรมเต็มจอ ให้แตะมุมซ้ายบนของจอ › <b>Delete</b> › <b>Tap again</b><br>บอร์ดจะเริ่มใหม่เอง ถ้าข้ามขั้นนี้ TERMINAL จะขึ้น <code>[MQTT] Connecting to …</code> เองทั้งที่ยังไม่ได้รันอะไร</div>

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/store-1.webp" alt="เลข 1 ปุ่ม Disconnect เลข 2 ชื่อหน้า Edge AI Store เลข 3 ปุ่ม Sign in with GitHub เลข 4 บอร์ดที่เสียบ USB" style="max-height:360px"></div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> กด <b>Disconnect</b> มุมขวาบน (สาย USB ใช้ได้ทีละหน้าเว็บ)</span></li>
<li><span>ใน <b>Chrome</b> เปิดลิงก์ <a href="https://edgeai-store.tesaiot.dev" target="_blank">Local Edge AI Store</a></span></li>
<li><span>ใน <b>Chrome</b> กด <b>Sign in with GitHub</b> มุมขวาบน (ต้องมีบัญชี)</span></li>
<li><span>ที่<b>บอร์ด</b> เสียบสาย USB เฉพาะบอร์ดที่จะติดตั้ง ถอดบอร์ดอื่นออกก่อน</span></li>
</ol>
</div>
</div>

---

## ติดตั้งโมเดล · ทำตาม (ต่อ 1)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/store-2.webp" alt="เลข 5 ปุ่ม Connect a board เลข 6 แถว KitProg3 CMSIS-DAP เลข 7 ปุ่ม Connect ในหน้าต่างเลือกพอร์ต เลข 8 ตัวกรอง IMU / motion" style="max-height:360px"></div>
<div class="credit">ภาพหน้าต่างเลือกพอร์ตถ่ายจากแท็บ IDE หน้าต่างของ Chrome ในหน้า Store หน้าตาเดียวกัน</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>ใน <b>Chrome</b> กด <b>Connect a board</b></span></li>
<li><span>ใน <b>Chrome</b> หน้าต่างเลือกพอร์ต คลิกแถว <b>KitProg3 CMSIS-DAP</b></span></li>
<li><span>ใน <b>Chrome</b> กดปุ่ม <b>Connect</b> ของหน้าต่างนั้น</span></li>
<li><span>ใน <b>Chrome</b> แถบ <b>SENSOR</b> ทางซ้าย กด <b>IMU / motion</b></span></li>
</ol>
</div>
</div>

---

## ติดตั้งโมเดล · ทำตาม (ต่อ 2)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/store-3.webp" alt="เลข 9 ปุ่ม Deploy บนการ์ด เลข 10 ปุ่มชื่อ Deploy เลข 11 บอร์ดรีสตาร์ท เลข 12 ปุ่มปิดแท็บ Edge AI Store" style="max-height:360px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 8">
<li><span>ใน <b>Chrome</b> การ์ด <b>Anomalous Vibration</b> กด <b>Deploy</b></span></li>
<li><span>ใน <b>Chrome</b> หน้าต่าง <b>Deploy to your board?</b> ขึ้นมา กด <b>Deploy</b> (ภาพ 10 คือปุ่มชื่อเดียวกันบนการ์ด)</span></li>
<li><span>ที่<b>บอร์ด</b> รอราว 25 วินาที บอร์ดรีสตาร์ทเอง จอขึ้น Programming Mode ไม่ต้องกด reset</span></li>
<li><span>ใน <b>Chrome</b> เมื่อ Store ขึ้น <b>Loaded onto the board</b> ปิดแท็บ Store</span></li>
</ol>
</div>
</div>

---

## ติดตั้งโมเดล · ทำตาม (ต่อ 3)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/store-4.webp" alt="เลข 13 ปุ่ม Connect เลข 14 แถว KitProg3 CMSIS-DAP เลข 15 ปุ่ม Connect ในหน้าต่างเลือกพอร์ต เลข 16 ปุ่ม Examples" style="max-height:360px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 12">
<li><span>ใน <b>BENTO IDE</b> กด <b>Connect</b> มุมขวาบน (ถ้าขึ้น <b>Connected</b> แล้ว ข้ามขั้นนี้และสองขั้นถัดไป)</span></li>
<li><span>ใน <b>Chrome</b> หน้าต่างเลือกพอร์ต คลิกแถว <b>KitProg3 CMSIS-DAP</b></span></li>
<li><span>ใน <b>Chrome</b> กดปุ่ม <b>Connect</b> ของหน้าต่างนั้น</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Examples</b> ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)</span></li>
</ol>
</div>
</div>

---

## ติดตั้งโมเดล · ทำตาม (ต่อ 4)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/store-5.webp" alt="เลข 17 ช่อง Search examples เลข 18 การ์ดของตัวอย่าง เลข 19 ปุ่ม Open in Python เลข 20 ปุ่ม Program to Device" style="max-height:360px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 16">
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>Search examples...</b> พิมพ์ <code>hmi-ai-machine-vibration</code></span></li>
<li><span>ใน <b>BENTO IDE</b> คลิกการ์ด <b>Smart HMI: สุขภาพเครื่องจักรจากการสั่น</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าตัวอย่าง กด <b>Open in Python</b> มุมขวาล่าง</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Program to Device</b> มุมซ้ายบน</span></li>
</ol>
</div>
</div>

---

## ติดตั้งโมเดล · ทำตาม (ต่อ 5)

<div class="play">
<div>
<div class="shot"><img src="img/steps9/s04/store-6.webp" alt="เลข 21 ปุ่ม Replace เลข 22 ปุ่ม OK ใต้ Upload Successful เลข 23 จอสุขภาพเครื่องจักร เลข 24 บรรทัด WANT" style="max-height:360px"></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 20">
<li><span>ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b></span></li>
<li><span>ใน <b>BENTO IDE</b> รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>ที่<b>จอ</b> ดูชื่อโมเดลที่ตัวอย่างใช้ ต้องไม่ขึ้น "ไม่พบโมเดล"</span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าใช้ <code>s04_confidence_gate.py</code> กับโมเดลนี้ แทนบรรทัด 29–30 ด้วย <code>WANT = ("AnomalousVibration", "Cough Detection",</code> <code>"Baby Cry Detection", "Motion Detection")</code></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> รันตัวอย่างใหม่แล้วจอขึ้นชื่อโมเดล ถอดโมเดลออกด้วย <b>Unload from the board</b> ที่การ์ดเดิม</div>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> บอร์ดมีปัญหา: เปิด <code>hmi-ai-machine-vibration</code> แล้วกด <b>▶ Run on Emulator</b> ได้เลย ไม่ต้องติดตั้ง</div>

---

## ความสามารถเพิ่มเติม (ไม่บังคับ) ทำเพิ่มถ้าเสร็จเร็ว

<div class="trio">
<div>
<div class="shot"><img src="img/ex/hmi-ai-machine-vibration.webp" alt="จอสุขภาพเครื่องจักรจากการสั่น คะแนนผิดปกติ" style="max-height:140px"></div>
<div class="quest" style="font-size:.6em"><b class="lv">เพิ่มเติม A</b> ฟังเครื่องจักรสั่นผิดปกติ (งานตรวจเครื่องจักร) ติดตั้งโมเดลจาก Store ก่อน แล้วรัน <a href="https://ide.bentoedge.com/?example=hmi-ai-machine-vibration" target="_blank"><code>hmi-ai-machine-vibration</code></a> (ติดบอร์ดบนพัดลมตั้งโต๊ะ)<br><b>ควรเห็น:</b> คะแนนผิดปกติต่างกันชัด ระหว่างพัดลมปกติกับพัดลมที่ติดเทปถ่วงใบพัด<br><b>บอร์ดมีปัญหา:</b> Run on Emulator (ผลจำลอง)</div>
</div>
<div>
<div class="shot"><img src="img/ex/hmi-ai-baby-cry-watch.webp" alt="จอเสียงเด็กร้องกับปุ่มรับทราบ" style="max-height:140px"></div>
<div class="quest" style="font-size:.6em"><b class="lv">เพิ่มเติม B ลองต่อเอง</b> เด็กร้องนานแค่ไหน ส่ง <a href="https://ide.bentoedge.com/?example=hmi-ai-baby-cry-watch" target="_blank"><code>hmi-ai-baby-cry-watch</code></a> ลงบอร์ด เปิดคลิปเด็กร้อง 25 วินาที<br><b>ควรเห็น:</b> แถบแดงขึ้นหลังร้องเกิน 20 วินาที แตะ "รับทราบ" แล้วปิด และเล่าได้ว่าทำไม "รับทราบ" ไม่เท่ากับ "หายแล้ว"<br><b>บอร์ดมีปัญหา:</b> Run on Emulator ดู "ร้องมา __ วินาที"</div>
</div>
</div>

<div class="credit" style="padding-right:60px">ภาพจาก BENTO Emulator, Scene <code>ai_motor_advisory</code> (<code>hmi-industry-scene-mid</code>) และ <code>ai_baby_cry</code> (<code>hmi-living-scene-mid</code>) ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 อ่านและรันใน Emulator เท่านั้น</div>

---

## ความสามารถเพิ่มเติม (ไม่บังคับ) ทำเพิ่มถ้าเสร็จเร็ว (ต่อ)

<div class="trio">
<div>
<div class="shot"><img src="img/ex/hmi-ai-gesture-lamp.webp" alt="จอไฟด้วยท่าทาง ไฟเปิด คะแนนท่า และท่าล่าสุด" style="max-height:140px"></div>
<div class="quest" style="font-size:.6em"><b class="lv">เพิ่มเติม C</b> วาดวงในอากาศเพื่อเปิดไฟ <a href="https://ide.bentoedge.com/?example=hmi-ai-gesture-lamp" target="_blank"><code>hmi-ai-gesture-lamp</code></a> บรรทัด 67 แก้ <code>CLIENT</code> ลงท้ายเลขโต๊ะ ส่งลงบอร์ด ควรเห็น "โมเดลบนบอร์ด: Motion Detection" ถือบอร์ด (ระวังสาย USB) วาดวง 1 รอบ แล้วเขย่า 5 วินาที แล้ววางนิ่ง 10 วินาที<br><b>ควรเห็น:</b> วาดวง 1 รอบ ไฟบนจอสลับ 1 ครั้ง เขย่าไฟไม่สลับ<br><b>บอร์ดมีปัญหา:</b> กด Run on Emulator แตะปุ่ม "สลับไฟ (แตะ)" บนจอ แล้วดูผลท่าจากแผง EDGE AI</div>
</div>
</div>

<div class="warn" style="font-size:.66em">แถว <code>hmi-ai-*</code> ใช้ได้เฉพาะ Eva Kit (บน reTerminal ไม่มีให้เลือก) ทุกแถวเป็นสาธิตการสอน ไม่ใช่อุปกรณ์การแพทย์ ไม่ใช่ระบบป้องกันเครื่องจักร วาดวงไม่ติด: วาดช้า ๆ ใหญ่ ๆ ราว 1 วินาทีต่อรอบ <code>K, N = 3, 5</code> คือถึงเกณฑ์ 3 ครั้งใน 5 ผลล่าสุด</div>

---

## สนามของฉัน: หาว่า AI ช่วยภารกิจของฉันตรงไหน

<div class="cols">
<div class="c55">
<div class="quest" style="font-size:.7em"><b class="lv">หน้างานของกลุ่ม</b> 1) ใน IDE เปิดตัวอย่างของกลุ่ม (ตารางในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/MY_SCENE_th.md" target="_blank">สนามของฉัน</a>) ด้วย <b>Open in Python</b> 2) ในแผง <b>OUTLINE</b> หา <code>on_ai_…()</code> 3) ถ้ามี อ่านว่าผล AI แบบไหนทำให้เตือน 4) ถ้าไม่มี เขียนว่าโมเดลของวันนี้ช่วยภารกิจของฉันตรงไหน และประตูความมั่นใจควรตั้งเท่าไร<br><b>ควรเห็น:</b> คำอธิบาย 3 ประโยค เชื่อมผล AI กับภารกิจ และค่าความมั่นใจที่เลือก</div>


</div>
<div>
<div class="shot"><img src="img/course/myscene-s04-code.webp" alt="on_ai_pump_advisory ใน OUTLINE และเงื่อนไขผล AI" style="max-height:175px"></div>
<div class="shot"><img src="img/course/myscene-s04-mission.webp" alt="ภารกิจ AI เตือนว่าปั๊มผิดปกติ แต่ไม่หยุดปั๊มเอง" style="max-height:175px"></div>
<div class="credit">ภาพบน: BENTO IDE เปิดโค้ด <code>hmi-farm-scene-mid</code> (ตัวอย่างของ Dev Kit เปิดอ่านด้วยลิงก์ใน Emulator ได้) A ฟังก์ชันใน OUTLINE B ผล AI ที่ทำให้เตือน · ภาพล่าง: รายการภารกิจในหน้าต่าง BENTO Scene 0.7.4 ฟาร์มผัก A ภารกิจที่ฟังก์ชันนี้ตอบ ยังไม่ได้กดเริ่ม · ทั้งสองภาพไม่มีบอร์ดต่ออยู่ ค่าจากบอร์ดยังไม่ขึ้นใน Scene ต่อบอร์ดเข้า Scene ทำในคาบ 9</div>
</div>
</div>

---
## สนามของฉัน: หาว่า AI ช่วยภารกิจของฉันตรงไหน (ต่อ)

| อีก 1 บรรทัด | ทำอะไร |
|---|---|
| ทางแยก AI หรือ IoT | ภารกิจของฉันใช้ AI ในบอร์ด หรือส่งค่าออกเน็ต (คาบ 5 <code>aiot-s10-03-connect-and-publish</code>) |
| ผสมจริง + จำลอง | เขียนแผน: เลือก 1 อุปกรณ์ใน Scene ที่ผล AI ของบอร์ดจะแทนได้ และถ้า "ไม่แน่ใจ" อุปกรณ์นั้นทำอะไร ต่อบอร์ดจริงเข้า Scene ในคาบ 9 ([ผสมจริง + จำลอง](https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/HYBRID_th.md)) |
| Design Thinking | ถอดบทสัมภาษณ์ลง empathy map (`design-thinking/dt-1-empathize_th.md`) วงกลม 1 ช่วงที่คนหน้างานรู้ช้า ไม่จดชื่อคน |

<div class="shot"><img src="img/dots/s04/myscene-mission.webp" alt="ภารกิจ AI เตือนว่าปั๊มผิดปกติ แต่ไม่หยุดปั๊มเอง" style="max-height:100px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.4 ฟาร์มผัก (ซูมจากภาพหน้าก่อน) แถวภารกิจ "AI เตือนว่าปั๊มผิดปกติ แต่ไม่หยุดปั๊มเอง" ในรายการ ยังไม่ได้กดเริ่ม ไม่มีบอร์ดต่ออยู่ ใช้เป็นตัวอย่างภารกิจตอนเขียนแถว "ผสมจริง + จำลอง"</div>

---

<!-- dense-ok: หน้าคลิปสร้างจาก tools/add_clips.py การ์ดหัวข้อชุดเดียว -->
<!-- nopic-ok: หน้ารายการหัวข้อคลิป (clip list) -->
<!-- clip:begin -->
## คลิปประจำสัปดาห์ที่ 4: คลิปความรู้

<div class="clip"><b>โค้ชสุ่มให้คุณ 1 หัวข้อจากการ์ดข้างล่าง</b> ทำคลิป ยาวไม่เกิน 2:00 นาที · แนะนำแนวตั้ง 9:16 (แนวนอนก็ได้) อธิบายให้เพื่อนเข้าใจ แล้วส่งที่ space.bentoedge.com ส่งก่อนคาบ 5 หัวข้อหนึ่งมีคนได้ 3–4 คนรวมคุณ จึงต้องยกตัวอย่างจากหน้างานของตัวเอง คลิปจะได้ไม่ซ้ำกัน</div>

<div class="cards clipcards anim-in">
<div class="card" style="background:#124e78"><b>a1 AI ในบอร์ดตอบเป็นคลาสกับคะแนน</b>โมเดลในบอร์ดส่งอะไรออกมาทุกรอบ คะแนนต่างจากความดังอย่างไร และทำไมคะแนนสูงครั้งเดียวยังไม่ใช่เหตุการณ์<span class="where">ดูที่ สไลด์ "หัวใจของโค้ด: เรียกโมเดลในบอร์ด สี่คำสั่ง" และ <code>hmi-ai-cough-monitor</code></span></div>
<div class="card" style="background:#6a1b9a"><b>a2 ประตูความมั่นใจ: ใช่ ไม่แน่ใจ ไม่ใช่</b>คะแนนต้องถึง confirm กี่ครั้งใน N ผลล่าสุดถึงตอบว่าใช่ ช่วงไหนตอบไม่แน่ใจ และหน้างานของคุณควรทำอะไรตอนที่ AI ไม่แน่ใจ<span class="where">อ่านที่ สไลด์ "ประตูความมั่นใจ", <code>s04_confidence_gate.py</code> และ <code>hmi-ai-gesture-lamp</code></span></div>
<div class="card" style="background:#00695c"><b>a3 ยืนยันมาก ตอบช้า: ทดสอบด้วยตาราง</b>ตาราง 20 ครั้งแยกจับได้ พลาด และเตือนผิดอย่างไร หน้างานของคุณพลาดกับเตือนผิดอันไหนแพงกว่า และเลือก K, N จากตัวเลขอย่างไร<span class="where">อ่านที่ สไลด์ "แลกกัน: ยืนยันมาก ตอบช้า" กับกิจกรรม 3 และงานรวมในใบงาน</span></div>
<div class="card" style="background:#bf360c"><b>a4 อะไรออกจากบอร์ด: Edge AI กับความเป็นส่วนตัว</b>ทำไมเสียงดิบกับค่า IMU ดิบอยู่ในบอร์ด ส่งออกแค่ชื่อคลาสกับคะแนน และชี้ในไฟล์ตัวอย่างได้อย่างไรว่าอะไรออกไปบ้าง<span class="where">อ่านที่ สไลด์ "อะไรออกจากบอร์ด" และฟังก์ชัน ai_payload() ใน <code>hmi-ai-cough-monitor</code></span></div>
</div>

<div class="tip"><b>เล่า 3 เรื่อง</b> ① มันคืออะไร ② มีประโยชน์อย่างไร ③ เทคนิคง่าย ๆ ที่ช่วยให้เข้าใจ เช่น เปรียบเทียบกับของใกล้ตัว<br>ห้ามมีรหัส Wi-Fi รหัสผ่าน หรือข้อมูลส่วนตัวของคนอื่น <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/clips/README_th.md" target="_blank">อ่านกติกาเต็ม</a></div>

---

<!-- clip:end -->
<!-- nopic-ok: หน้าการบ้าน (homework) วิดีโอสามคลิป -->

## การบ้าน

<div class="hw">
<div>
<!-- video:Y1qwcPqxkp0 -->
<iframe src="https://www.youtube.com/embed/Y1qwcPqxkp0" title="What is TinyML?" loading="lazy" frameborder="0" allowfullscreen></iframe>
<p><b>What is TinyML?</b> ช่อง Arm® ราว 6 นาที<br><a href="https://www.youtube.com/watch?v=Y1qwcPqxkp0" target="_blank" rel="noopener">youtube.com/watch?v=Y1qwcPqxkp0</a></p>
<p><b>ดูแล้วตอบ:</b> ทำไมการตัดสินที่บอร์ดจึงช่วยเรื่องความเป็นส่วนตัวในห้องผู้สูงอายุ</p>
<!-- /video:Y1qwcPqxkp0 -->
</div>
<div>
<!-- video:u3LdI00902o -->
<iframe src="https://www.youtube.com/embed/u3LdI00902o" title="Understanding Thresholds in Machine Learning" loading="lazy" frameborder="0" allowfullscreen></iframe>
<p><b>Understanding Thresholds in Machine Learning</b> ช่อง Science Buddies ราว 6 นาที<br><a href="https://www.youtube.com/watch?v=u3LdI00902o" target="_blank" rel="noopener">youtube.com/watch?v=u3LdI00902o</a></p>
<p><b>ดูแล้วตอบ:</b> ถ้าโมเดลตอบว่าใช่ด้วยความมั่นใจ 0.55 เราควรตอบว่าใช่ ไม่ใช่ หรือไม่แน่ใจ และเพราะอะไร</p>
<!-- /video:u3LdI00902o -->
</div>
<div>
<!-- video:BApzsgq32mM -->
<iframe src="https://www.youtube.com/embed/BApzsgq32mM" title="How to Use Machine Learning for Predictive Maintenance" loading="lazy" frameborder="0" allowfullscreen></iframe>
<p><b>How to Use Machine Learning for Predictive Maintenance</b> ช่อง RealPars ราว 6 นาที<br><a href="https://www.youtube.com/watch?v=BApzsgq32mM" target="_blank" rel="noopener">youtube.com/watch?v=BApzsgq32mM</a></p>
<p><b>ดูแล้วตอบ:</b> บนบอร์ดของเรา จะเก็บเส้นฐานของการสั่นตอนปกติอย่างไร ก่อนตัดสินว่าผิดปกติ</p>
<!-- /video:BApzsgq32mM -->
</div>
</div>

<div class="clip"><b>คลิปประจำสัปดาห์:</b> ทำคลิปตามหัวข้อที่โค้ชสุ่มให้จากหน้า "คลิปประจำสัปดาห์ที่ 4: คลิปความรู้" ส่งที่ space.bentoedge.com ก่อนคาบ 5</div>

---

## สรุปท้ายคาบ (5 นาที)

<div class="cols">
<div>

<p><code>s04 | กิจกรรม _ | มั่นใจ _/5 | ติด: ___ | ต่อไป: ___</code></p>

**กฎหนึ่งบรรทัดของวันนี้**

<ul class="anim-in">
<li>ใช้ขั้นที่ <b>ต่ำที่สุด</b> ของบันไดที่ได้ผล AI คือขั้นสุดท้าย</li>
<li>หาโมเดลจาก <b>ชื่อ</b> และคืนแกน AI ใน <code>finally</code></li>
<li>คะแนนครั้งเดียวยังไม่ใช่เหตุการณ์ ใช้ <b>K ใน N</b></li>
<li><b>ไม่แน่ใจ</b> คือช่องกลาง ต้องมีที่ไปในหน้างาน</li>
<li>จออ่านเร็วได้ แต่ <b>วาดเป็นรอบ</b> และมีงานเดียวที่แตะจอ</li>
<li>ส่งออกจากบอร์ดแค่ <b>คลาส + คะแนน</b></li>
</ul>

</div>
<div class="c40">

<div class="goal">

**ก่อนคาบ 5**
- ส่งคลิปสัปดาห์ที่ 4 ที่ space.bentoedge.com
- สัมภาษณ์คนหน้างานให้เสร็จ + empathy map
- ถาม Wi-Fi ที่บอร์ดใช้ได้ (ไม่ต้อง login ผ่านหน้าเว็บ)
- คาบ 13 ผล AI ของวันนี้จะเป็น 1 ใน 4 ชิ้นของ MVP

</div>

<div class="shot"><img src="img/ex/aiot-s10-03-connect-and-publish.webp" alt="จอบันไดสามขั้น WiFi broker publish ของคาบ 5" style="max-height:170px"></div>
<div class="credit">ภาพจาก BENTO Emulator คาบ 5 ส่งข้อมูลออกเน็ต</div>

</div>
</div>

---

<!-- _class: sec -->

<!-- nopic-ok: หน้าปิดคาบ (divider) -->
# เจอกันคาบ 5

<div class="lead">คาบหน้า: ส่งข้อมูลผ่าน Wi-Fi → MQTT → MQTTs และเช็กว่าข้อความถึงจริง เพราะส่งแล้วยังไม่ได้แปลว่าถึง</div>
