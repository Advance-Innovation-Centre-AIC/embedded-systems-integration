---
marp: true
theme: default
paginate: true
transition: fade
header: "[หน้าหลักคอร์ส](../index.html#s10)"
title: "คาบ 10 เอา IoT App เข้า Scene · Embedded Systems Integration"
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

# คาบ 10 รวมทีมในสนาม: IoT App ของฉันเข้า Scene

## Eva Kit + reTerminal + BENTO Scene → ต้นแบบ v0

> **ตั้งชื่อ topic ตามกติกาเดียวกันทุกบอร์ด ตั้งผิดตัวเดียว ข้อความหายเงียบ**

<span class="dev eva">Eva Kit</span> <span class="dev ret">reTerminal</span> <span class="dev scene">BENTO Scene</span>

Embedded Systems Integration · คาบ 10 / 14

---

## วันนี้เราจะได้อะไร

<div class="anim-in" style="display:grid;grid-template-columns:repeat(4,1fr);gap:12px">
<figure style="margin:0"><img src="img/ex/aiot-s10-01-topic-design.webp" alt="จอต้นไม้ของ topic สีเขียว publish ได้ สีส้ม wildcard" style="filter:none;border-radius:8px;width:100%;height:180px;object-fit:contain;background:#0d1117"><figcaption style="font-size:.66em"><b>กิจกรรม 1</b> topic ทุกตัวผ่านกติกา 7 ข้อ</figcaption></figure>
<figure style="margin:0"><img src="img/guide/rb_eva_local_03.webp" alt="แผงต่อบอร์ดของ Scene มีบอร์ดสองตัวขึ้นพร้อมกัน" style="filter:none;border-radius:8px;width:100%;height:180px;object-fit:contain;background:#0d1117"><figcaption style="font-size:.66em"><b>กิจกรรม 2</b> Eva Kit ขึ้นในรายการบอร์ดคู่กับ reTerminal</figcaption></figure>
<figure style="margin:0"><img src="img/ex/hmi-elder-care-scene-basic.webp" alt="จอบ้านพักผู้สูงอายุ ปุ่มรับทราบเตือน" style="filter:none;border-radius:8px;width:100%;height:180px;object-fit:contain;background:#0d1117"><figcaption style="font-size:.66em"><b>กิจกรรม 3</b> reTerminal เห็นค่าจาก Eva และแตะรับทราบได้</figcaption></figure>
<figure style="margin:0"><div style="overflow:hidden;height:180px;border-radius:8px;background:#0d1117"><img src="img/guide/rb_eva_local_08.webp" alt="แท็บภารกิจขึ้นผ่านครบทุกข้อขณะมีบอร์ดสองตัว" style="display:block;max-width:none;width:1100px;margin:-484px 0 0 -692px;filter:none"></div><figcaption style="font-size:.66em"><b>กิจกรรม 4 + งานรวม</b> รวมแล้วภารกิจเดิมยังผ่าน</figcaption></figure>
</div>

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

<div class="credit">ภาพจาก BENTO Emulator และ BENTO Scene · ใบงาน sessions/s10-scene-integration/README.md</div>

---

## เริ่มตรงไหนดี เลือกประตูที่ถนัด

<div class="trio anim-in">
<figure><img src="img/ex/aiot-s10-08-real-sensor-leaves-the-board.webp" alt="จอ aiot-s10-08-real-sensor-leaves-the-board ค่าจริงจากโต๊ะนี้ออกไปหาคนอื่น"><figcaption style="font-size:.8em"><b>ลงมือก่อน</b> เปิด <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s10-scene-integration/examples/s10_eva_field_node.py" target="_blank"><code>examples/s10_eva_field_node.py</code></a> ตั้ง <code>SCENE_IP</code> แล้วส่งลง Eva Kit (ภาพนี้คือ <code>aiot-s10-08</code> ที่ไฟล์ของเรายืมวิธีอ่านลูกบิดมา)</figcaption></figure>
<figure><img src="img/guide/fnd_topic_tree_th.svg" alt="แผนผัง topic ของถังน้ำเล็ก" style="background:#fff"><figcaption style="font-size:.8em"><b>อ่านหลักก่อน</b> อ่านหน้า "กติกาชื่อ topic" หน้าเดียวพอ แล้วค่อยเริ่มกิจกรรม 1</figcaption></figure>
<figure><img src="img/ex/hmi-datacenter-scene-mid.webp" alt="จอศูนย์ข้อมูลห้องควบคุม"><figcaption style="font-size:.8em"><b>ดูตัวอย่างก่อน</b> ดูจอนี้แล้วบอกตัวเองว่ามันตอบคำถามอะไรให้คนหน้างาน วันนี้จอของเราจะมีค่าจาก Eva Kit เพิ่ม</figcaption></figure>
</div>

<div class="tip">ถ้าใช้เครื่องมือ AI ช่วยเขียน: ก่อนส่ง ชี้ให้เพื่อนดูได้ว่า 3 บรรทัดที่สร้าง topic ส่ง และตอบคำสั่งอยู่ตรงไหน (หน้าโค้ดวันนี้ติดเลข ① ② ③ ไว้ให้แล้ว)</div>

<div class="no">ติดแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย</div>

---

## ทำไมย้ายเข้าหน้างานแล้วพัง: ข้อความหายแบบไม่มีใครเตือน

<div class="fig">
<svg viewBox="0 0 1100 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:330px" role="img" aria-label="ข้อความที่สะกดชื่อ topic ผิดในพื้นที่ของบอร์ดไปถึง broker แล้วหายเงียบ ส่วนข้อความที่ตั้งชื่อตามกติกาไปถึง Mobile App บนโน้ตบุ๊ก Scene">
<g fill="none" stroke-width="3" stroke-dasharray="7 6" stroke="#90a4ae"><path d="M230 90 H440"/><path d="M230 210 H440"/><path d="M660 210 H850"/><path d="M660 90 H780" stroke="#ef9a9a"/></g>
<rect x="20" y="40" width="210" height="220" rx="16" fill="#e3f2fd" stroke="#1e88e5" stroke-width="4"/><text x="125" y="140" font-size="21" font-weight="700" fill="#1565c0" text-anchor="middle">Eva Kit</text><text x="125" y="166" font-size="15" fill="#37474f" text-anchor="middle">IoT App คาบ 7</text>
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

บน `broker.hivemq.com` ตั้งชื่ออะไรก็ได้ ใครก็ส่งได้ หน้างานจริงให้บอร์ดที่จับคู่ส่งได้เฉพาะใน**พื้นที่ของตัวเอง** `elder/dev/eva-07/…` ส่งนอกพื้นที่ถูกตัดทันที แต่สะกดผิดในพื้นที่ตัวเอง ไม่มีใครเตือน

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
<rect x="418" y="284" width="264" height="56" rx="10" fill="#fff" stroke="#7e57c2" stroke-width="2"/><text x="550" y="318" font-size="16" font-weight="700" fill="#4527a0" text-anchor="middle">PLC · Modbus 5020</text><text x="550" y="370" font-size="14" font-weight="700" fill="#e65100" text-anchor="middle">ปิดหน้าแอป = reTerminal ไม่เห็น Eva</text>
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

<div class="credit">สัญญาหัวข้อ v0 จากใบงานข้อ 4.1 · แนวคิดจากคู่มือ BENTO Scene "ใครส่งอะไรให้ใคร"</div>

---

<!-- _class: sec -->

<div class="when">0:20 – 0:50 · โค้ชสาธิตครบวง + ลองเล่น</div>

# ปูพื้นก่อนลงมือ: กติกาของหน้างาน และของที่สร้างครั้งเดียว

<div class="anim-in">
<div class="flow"><b>กติกาชื่อ topic<br>ข้อ 1–3</b><i>→</i><b>client id<br>≤ 23 ไบต์</b><i>→</i><b>ชุดหมุนเวียน<br>สร้างครั้งเดียว</b><i>→</i><b>สิทธิ์ตอนจับคู่<br>ข้อ 6</b><i>→</i><b>Modbus + subscribe<br>ข้อ 5 และ 7</b></div>
<div class="lead">โค้ชรัน <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s10-scene-integration/examples/s10_eva_field_node.py" target="_blank">s10_eva_field_node.py</a> บน Eva Kit คู่กับ reTerminal และหน้าแอปส่งต่อบนโน้ตบุ๊ก Scene หมุนลูกบิดให้เตือน แล้วกด F1 บน reTerminal รับทราบ ให้ดูข้อความวิ่งครบวงในแผงข้อความ MQTT</div>
<p>แนวคิดจากคู่มือ BENTO Scene (จับคู่บอร์ด กติกาชื่อ topic) และคอร์สเกมคาบพิเศษ (ชุดหมุนเวียน)</p>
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

## ลองเล่น · อ่านรูปชื่อ topic จากแผงข้อความจริง

<div class="play">
<div>
<div style="overflow:hidden;width:589px;height:308px;border-radius:10px;border:1px solid #cfd8dc"><img src="img/guide/mission_tab_running.webp" alt="แผงข้อความ MQTT แถว tiny/tank tiny/pump/state และ tiny/device/vb1/ai" style="display:block;max-width:none;width:1080px;margin:-574px 0 0 -13px;filter:none"></div>
<div class="credit">ภาพจาก BENTO Scene (ขยายจากแผงข้อความ MQTT ของถังน้ำเล็ก)</div>
</div>
<div>
<ol class="steps">
<li><span>Scene → ระบบของสายตัวเอง · อ่าน <b>คำนำหน้าหัวข้อ</b> ในแผงต่อบอร์ด</span></li>
<li><span>แผงข้อความ กดปุ่มสองขีด แล้วไล่อ่านคอลัมน์หัวข้อ</span></li>
<li><span>หาแถว <code>tiny/device/vb1/ai/…</code> (ผล AI ของบอร์ด)</span></li>
<li><span>เทียบกับ topic ใน IoT App คาบ 7 ของเรา</span></li>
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

<div class="credit"><a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s10-scene-integration/examples/s10_eva_field_node.py" target="_blank">examples/s10_eva_field_node.py</a> · คู่มือฯ ส่วนที่ 3 บทที่ 7 ต่อบอร์ด</div>

---

## ชุดหมุนเวียน (object pool): สร้างครั้งเดียว ยืมแล้วคืน ไม่สร้างใหม่ระหว่างเล่น

<div class="fig">
<svg viewBox="0 0 1100 280" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:300px" role="img" aria-label="ชุดหมุนเวียนแปดช่อง สร้างครั้งเดียว ยืมแล้วช่องเป็นสีส้ม คืนแล้วกลับเป็นสีเขียว">
<rect x="30" y="196" width="112" height="64" rx="10" fill="#e8f5e9" stroke="#2e7d32" stroke-width="3"/>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.040;0.050;0.500;0.510;1"/><rect x="30" y="196" width="112" height="64" rx="10" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/><text x="86" y="235" font-size="15" font-weight="700" fill="#e65100" text-anchor="middle">ยืมอยู่</text></g>
<text x="86" y="182" font-size="14" fill="#546e7a" text-anchor="middle">ช่อง 1</text>
<g opacity="0"><animateMotion dur="8s" repeatCount="indefinite" path="M86 190 L86 20" keyPoints="0;0;1;1" keyTimes="0;0.040;0.500;1" calcMode="linear"/><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.040;0.050;0.490;0.500;1"/><rect x="-14" y="-14" width="28" height="28" rx="6" fill="#ef6c00"/></g>
<rect x="162" y="196" width="112" height="64" rx="10" fill="#e8f5e9" stroke="#2e7d32" stroke-width="3"/>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.120;0.130;0.380;0.390;1"/><rect x="162" y="196" width="112" height="64" rx="10" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/><text x="218" y="235" font-size="15" font-weight="700" fill="#e65100" text-anchor="middle">ยืมอยู่</text></g>
<text x="218" y="182" font-size="14" fill="#546e7a" text-anchor="middle">ช่อง 2</text>
<g opacity="0"><animateMotion dur="8s" repeatCount="indefinite" path="M218 190 L218 20" keyPoints="0;0;1;1" keyTimes="0;0.120;0.380;1" calcMode="linear"/><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.120;0.130;0.370;0.380;1"/><rect x="-14" y="-14" width="28" height="28" rx="6" fill="#ef6c00"/></g>
<rect x="294" y="196" width="112" height="64" rx="10" fill="#e8f5e9" stroke="#2e7d32" stroke-width="3"/>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.200;0.210;0.700;0.710;1"/><rect x="294" y="196" width="112" height="64" rx="10" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/><text x="350" y="235" font-size="15" font-weight="700" fill="#e65100" text-anchor="middle">ยืมอยู่</text></g>
<text x="350" y="182" font-size="14" fill="#546e7a" text-anchor="middle">ช่อง 3</text>
<g opacity="0"><animateMotion dur="8s" repeatCount="indefinite" path="M350 190 L350 20" keyPoints="0;0;1;1" keyTimes="0;0.200;0.700;1" calcMode="linear"/><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.200;0.210;0.690;0.700;1"/><rect x="-14" y="-14" width="28" height="28" rx="6" fill="#ef6c00"/></g>
<rect x="426" y="196" width="112" height="64" rx="10" fill="#e8f5e9" stroke="#2e7d32" stroke-width="3"/>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.300;0.310;0.560;0.570;1"/><rect x="426" y="196" width="112" height="64" rx="10" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/><text x="482" y="235" font-size="15" font-weight="700" fill="#e65100" text-anchor="middle">ยืมอยู่</text></g>
<text x="482" y="182" font-size="14" fill="#546e7a" text-anchor="middle">ช่อง 4</text>
<g opacity="0"><animateMotion dur="8s" repeatCount="indefinite" path="M482 190 L482 20" keyPoints="0;0;1;1" keyTimes="0;0.300;0.560;1" calcMode="linear"/><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.300;0.310;0.550;0.560;1"/><rect x="-14" y="-14" width="28" height="28" rx="6" fill="#ef6c00"/></g>
<rect x="558" y="196" width="112" height="64" rx="10" fill="#e8f5e9" stroke="#2e7d32" stroke-width="3"/>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.440;0.450;0.860;0.870;1"/><rect x="558" y="196" width="112" height="64" rx="10" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/><text x="614" y="235" font-size="15" font-weight="700" fill="#e65100" text-anchor="middle">ยืมอยู่</text></g>
<text x="614" y="182" font-size="14" fill="#546e7a" text-anchor="middle">ช่อง 5</text>
<g opacity="0"><animateMotion dur="8s" repeatCount="indefinite" path="M614 190 L614 20" keyPoints="0;0;1;1" keyTimes="0;0.440;0.860;1" calcMode="linear"/><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.440;0.450;0.850;0.860;1"/><rect x="-14" y="-14" width="28" height="28" rx="6" fill="#ef6c00"/></g>
<rect x="690" y="196" width="112" height="64" rx="10" fill="#e8f5e9" stroke="#2e7d32" stroke-width="3"/>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.560;0.570;0.800;0.810;1"/><rect x="690" y="196" width="112" height="64" rx="10" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/><text x="746" y="235" font-size="15" font-weight="700" fill="#e65100" text-anchor="middle">ยืมอยู่</text></g>
<text x="746" y="182" font-size="14" fill="#546e7a" text-anchor="middle">ช่อง 6</text>
<g opacity="0"><animateMotion dur="8s" repeatCount="indefinite" path="M746 190 L746 20" keyPoints="0;0;1;1" keyTimes="0;0.560;0.800;1" calcMode="linear"/><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.560;0.570;0.790;0.800;1"/><rect x="-14" y="-14" width="28" height="28" rx="6" fill="#ef6c00"/></g>
<rect x="822" y="196" width="112" height="64" rx="10" fill="#e8f5e9" stroke="#2e7d32" stroke-width="3"/>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.660;0.670;0.940;0.950;1"/><rect x="822" y="196" width="112" height="64" rx="10" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/><text x="878" y="235" font-size="15" font-weight="700" fill="#e65100" text-anchor="middle">ยืมอยู่</text></g>
<text x="878" y="182" font-size="14" fill="#546e7a" text-anchor="middle">ช่อง 7</text>
<g opacity="0"><animateMotion dur="8s" repeatCount="indefinite" path="M878 190 L878 20" keyPoints="0;0;1;1" keyTimes="0;0.660;0.940;1" calcMode="linear"/><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.660;0.670;0.930;0.940;1"/><rect x="-14" y="-14" width="28" height="28" rx="6" fill="#ef6c00"/></g>
<rect x="954" y="196" width="112" height="64" rx="10" fill="#e8f5e9" stroke="#2e7d32" stroke-width="3"/>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.740;0.750;0.920;0.930;1"/><rect x="954" y="196" width="112" height="64" rx="10" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/><text x="1010" y="235" font-size="15" font-weight="700" fill="#e65100" text-anchor="middle">ยืมอยู่</text></g>
<text x="1010" y="182" font-size="14" fill="#546e7a" text-anchor="middle">ช่อง 8</text>
<g opacity="0"><animateMotion dur="8s" repeatCount="indefinite" path="M1010 190 L1010 20" keyPoints="0;0;1;1" keyTimes="0;0.740;0.920;1" calcMode="linear"/><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.740;0.750;0.910;0.920;1"/><rect x="-14" y="-14" width="28" height="28" rx="6" fill="#ef6c00"/></g>
</svg>
</div>

<div class="anim-in" style="display:grid;grid-template-columns:repeat(3,1fr);gap:12px;font-size:.7em">
<div class="quest">ในเกม: กระสุน 8 นัด สร้างตอนเริ่ม · บนบอร์ด: <b>วิดเจ็ตบนจอ</b>สร้างครั้งเดียว แล้วเปลี่ยนแค่ข้อความ</div>
<div class="quest">ในเกม: ยืม-คืนนัดว่าง · บนบอร์ด: <b>client id เดิม</b>ทุกครั้งที่ต่อใหม่ และบอกลาก่อนออก</div>
<div class="quest">ในเกม: ชุดเต็ม ยิงไม่ออก · บนบอร์ด: <b>ช่องรับข้อความมีช่องเดียว</b> อ่านให้ทันทุกรอบ</div>
</div>

<div class="credit">แนวคิดจากคอร์สเกมบนบอร์ด คาบพิเศษ (ชุดหมุนเวียน: บนบอร์ดหน่วยความจำมีจำกัด จองครั้งเดียว ยืม-คืน)</div>

---

## ลองเล่น · ชื่อเดิมกลับมาใช้ได้เมื่อบอกลาก่อนออก

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-s10-07-disconnect-frees-id.webp" alt="จอ aiot-s10-07 ออกกลางคันแล้วกลับมาใหม่ ห้าขั้น และชื่อ eva-team03 ว่างทันทีที่ส่งบอกลา"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=aiot-s10-07-disconnect-frees-id" target="_blank">aiot-s10-07-disconnect-frees-id</a></div>
</div>
<div>
<ol class="steps">
<li><span>Example Explorer → <a href="https://ide.bentoedge.com/?example=aiot-s10-07-disconnect-frees-id" target="_blank"><code>aiot-s10-07-disconnect-frees-id</code></a> → Run on Emulator</span></li>
<li><span>อ่านห้าบรรทัดบนจอ: ต่อ ส่ง ตัด ต่อกลับชื่อเดิม ส่งหลังตัด</span></li>
<li><span>อ่านบรรทัดล่าง ชื่อว่างเมื่อไร</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> "ชื่อ … ว่างทันทีหลังบอกลา" (<code>disconnect()</code>) แล้วต่อกลับด้วยชื่อเดิมได้ · ไม่ต้องตั้งชื่อใหม่ทุกครั้ง แบบเดียวกับยืม-คืนของชุดหมุนเวียน</div>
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

## Modbus อยู่ที่ reTerminal · subscribe ทีละหัวข้อ (ข้อ 5 และ 7)

<div class="cols">
<div class="c45">
<div class="fig"><img src="img/guide/skill_a2_th.svg" alt="wildcard รับคำสั่งของบอร์ดเองกลับมา subscribe clinic/+ แล้ว publish clinic/ack ได้ข้อความตัวเองกลับมา" style="background:#fff;max-height:250px;width:100%;object-fit:contain"></div>
<div class="credit">คู่มือ BENTO Scene ทักษะ A2 · wildcard จับคำสั่งของคุณเองด้วย</div>
</div>
<div>

```python
# Eva Kit: ไม่อ่าน PLC ในต้นแบบนี้ -> PLC_PORT = 0
# reTerminal (ตัวอย่างระดับกลาง)
PL["c"] = modbus.TCP(PLC_HOST, port=PLC_PORT,
                     unit=PLC_UNIT, timeout=1.0)

mqtt.subscribe(T_EVA)       # หัวข้อเต็ม ไม่ใช้ elder/#
listen()                    # อ่านก่อน subscribe ถัดไป
mqtt.subscribe(T_EVA_ACK)
```

<div class="anim-in">
<p><b>ข้อ 5</b> Modbus 5020–5029 อ่านจาก reTerminal เท่านั้น ชุดที่ไม่มี PLC ใช้ <code>PLC_PORT = 0</code></p>
<p><b>ข้อ 7</b> ฟังได้เฉพาะพื้นที่ตัวเองกับหัวข้อของระบบ ใช้หัวข้อเต็ม และไม่ subscribe หัวข้อที่ตัวเองส่ง</p>
</div>

</div>
</div>

<div class="credit"><a href="https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid" target="_blank">hmi-machine-control-scene-mid</a> · หัวไฟล์ <a href="https://ide.bentoedge.com/?example=hmi-datacenter-scene-mid" target="_blank">hmi-datacenter-scene-mid</a> · คู่มือฯ ตอนที่ 31</div>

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
# link() ใน s10_eva_field_node.py (ย่อ)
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
# s10_reterminal_eva_link.py: วางก่อน while True
T_EVA = PREFIX + "dev/ret-07/in/eva"    # แอปส่งต่อค่า Eva มา
T_EVA_CMD = PREFIX + "dev/ret-07/out/cmd"

_scene_take = take
def take(topic, d):        # ค่า Eva แยกไว้ ไม่แตะ LIVE ของ Scene
    if topic == T_EVA:
        E["v"] = d.get("level")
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

<div class="flow"><b>กิจกรรม 1<br>ตรวจสัญญา</b><i>→</i><b>กิจกรรม 2<br>Eva เข้าหน้างาน</b><i>→</i><b>กิจกรรม 3<br>reTerminal เห็น Eva</b><i>→</i><b>กิจกรรม 4<br>ภารกิจยังผ่าน</b><i>→</i><b>งานรวม<br>v0</b></div>

<div class="budget"><span>ชื่อบอร์ด <b>eva-&lt;เลขโต๊ะ&gt;</b> · <b>ret-&lt;เลขโต๊ะ&gt;</b></span><span>ใบงาน <b>sessions/s10-scene-integration/</b></span><span>ติดขัด: ใบงานข้อ 8</span></div>

---

## สายของฉัน: Eva วัดอะไร reTerminal แสดงอะไร

| Eva | สาย · <span class="dev eva">Eva Kit</span> วัด (อิงตัวอย่าง) | `VALUE_KEY` | <span class="dev ret">reTerminal</span> จอฐาน |
|---|---|---|---|
| <img src="img/ex/aiot-s07-01-imu-vibration-monitor.webp" alt="จอเฝ้าการสั่นของเครื่องจักร" style="height:48px;filter:none"> | โรงงาน: การสั่น [`aiot-s07-01-imu-vibration-monitor`](https://ide.bentoedge.com/?example=aiot-s07-01-imu-vibration-monitor) | `vib_rms` | [`hmi-machine-control-scene-mid`](https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid) |
| <img src="img/ex/hmi-farm-fish-pond.webp" alt="จอบ่อปลา" style="height:48px;filter:none"> | ฟาร์ม: ลูกบิดแทนความชื้นดิน / ออกซิเจน [`hmi-farm-fish-pond`](https://ide.bentoedge.com/?example=hmi-farm-fish-pond) | `soil_pct` · `do_pct` | [`hmi-farm-scene-mid`](https://ide.bentoedge.com/?example=hmi-farm-scene-mid) |
| <img src="img/ex/aiot-s06-02-imu-fall-detection.webp" alt="จอตรวจการล้ม" style="height:48px;filter:none"> | ดูแลคน: การล้ม [`aiot-s06-02-imu-fall-detection`](https://ide.bentoedge.com/?example=aiot-s06-02-imu-fall-detection) · ไอ [`hmi-ai-cough-monitor`](https://ide.bentoedge.com/?example=hmi-ai-cough-monitor) | `fall` · `tilt_deg` | [`hmi-healthcare-scene-mid`](https://ide.bentoedge.com/?example=hmi-healthcare-scene-mid) · [`hmi-medical-devices-scene-basic`](https://ide.bentoedge.com/?example=hmi-medical-devices-scene-basic) |
| <img src="img/ex/aiot-s08-02-mic-sound-level-meter.webp" alt="จอวัดระดับเสียง" style="height:48px;filter:none"> | อาคาร: เสียง [`aiot-s08-02-mic-sound-level-meter`](https://ide.bentoedge.com/?example=aiot-s08-02-mic-sound-level-meter) · ลูกบิดแทน CO2 | `noise_db` · `co2_ppm` | `hmi-<ชุด>-scene-mid` / `-basic` จากคาบ 9 |
| <img src="img/ex/aiot-s10-08-real-sensor-leaves-the-board.webp" alt="จอค่าจริงออกจากบอร์ด" style="height:48px;filter:none"> | คลัง/ร้าน: ลูกบิดแทนอุณหภูมิ [`aiot-s10-08-real-sensor-leaves-the-board`](https://ide.bentoedge.com/?example=aiot-s10-08-real-sensor-leaves-the-board) | `temp_c` · `tilt_deg` | [`hmi-logistics-scene-mid`](https://ide.bentoedge.com/?example=hmi-logistics-scene-mid) · [`hmi-pos-scene-basic`](https://ide.bentoedge.com/?example=hmi-pos-scene-basic) |

<div class="no">ตัวอย่าง Edge AI ส่วนใหญ่ทดสอบใน Emulator เท่านั้น จอต้องบอก "ยังไม่มีผล" จนกว่าผลแรกจะมา และบอกที่มาทุกครั้ง</div>

<div class="tip">สร้างหน้างานของทีมไว้แล้วในคาบ 9: ทำทุกกิจกรรมวันนี้บนหน้างานของทีมได้ ดูหน้า <b>กิจกรรมทางเลือก</b> ก่อนเริ่มกิจกรรม 2</div>

---

## กิจกรรม 1 อุ่นเครื่อง · ตรวจสัญญาของ IoT App ตัวเอง

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-s10-01-topic-design.webp" alt="จอต้นไม้ของ topic" style="max-height:215px"></div>
<div class="shot"><img src="img/ex/aiot-s10-02-payload-shape.webp" alt="จอเทียบขนาด payload" style="max-height:215px"></div>
<div class="credit">ภาพจาก BENTO Emulator · ทวนวิธีตั้งชื่อจากคาบ 4 สองไฟล์นี้ไม่ต่อเน็ต</div>
</div>
<div>
<p><b>เปิด</b> โค้ด IoT App คาบ 7 ของตัวเอง</p>
<ol class="steps">
<li><span>จดทุก <code>publish(</code> <code>subscribe(</code> <code>client_id=</code> <code>PLC_PORT</code> ลงใบงาน dt-4 ข้อ 2</span></li>
<li><span>เทียบกติกา 7 ข้อทีละแถว ติ๊กผ่านหรือไม่ผ่าน</span></li>
<li><span>เขียนชื่อใหม่ทุกตัวที่ไม่ผ่าน ตามสัญญา v0</span></li>
<li><span>นับความยาว client id ทีละตัวอักษร</span></li>
</ol>
<div class="see"><b>ผ่านเมื่อ</b> ตาราง topic ครบทุกหัวข้อที่โค้ดใช้ ทุกแถวผ่าน 7 กติกา และโค้ชสุ่มชี้ 2 แถวแล้วบอกได้ว่าใครส่ง ใครรับ</div>
</div>
</div>

<div class="tip">① topic ที่ต่อสตริงหลายชั้น ให้ <code>print()</code> ออกมาดู ② <code>PREFIX[:-1]</code> คือคำนำหน้าที่ตัด <code>/</code> ท้ายออก ③ ลอกรูปจากตารางสัญญา v0</div>

---

## ลองเล่น · บันทึกแล้วเปิดกลับมา คำนำหน้ายังเดิม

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
<li><span>เปิดโปรเจกต์ของทีม (หรือ ถังน้ำของฉัน) → <b>B</b> → วางต้นไม้ 1 ต้น → <b>B</b></span></li>
<li><span><b>Cmd+S</b></span></li>
<li><span><b>เปลี่ยนระบบ</b> → ฟาร์มผัก</span></li>
<li><span><b>ไฟล์ › เปิดล่าสุด</b> → เลือกโปรเจกต์เดิม</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ขึ้น <b>บันทึกโปรเจกต์แล้ว</b> · โปรเจกต์กลับมาพร้อมต้นไม้ และคำนำหน้าหัวข้อยังเป็นค่าเดิม โค้ดที่วาง 5 บรรทัดไว้จึงไม่ต้องแก้</div>
</div>
</div>

---

## กิจกรรมทางเลือก (ก่อนกิจกรรม 2) · ต้นแบบ v0 บนหน้างานของทีม

<div class="play">
<div>
<div class="shot"><img src="img/guide/p7_machine-control_s7.webp" alt="โหมดสร้างของส่วนเครื่องจักรโรงงานของฉัน เลือกปั๊มลม AC-1 แผงเพิ่มอุปกรณ์ขึ้นที่มุมขวาล่าง" style="max-height:390px"></div>
<div class="credit">ภาพจาก BENTO Scene · โหมดสร้างของ ส่วนเครื่องจักรโรงงานของฉัน เลือกปั๊มลม AC-1 แล้วแผง <b>เพิ่มอุปกรณ์</b> ขึ้นที่มุมขวาล่าง</div>
</div>
<div>
<ol class="steps">
<li><span><b>ไฟล์ › เปิดล่าสุด</b> → หน้างานของทีม → แชร์</span></li>
<li><span><b>งานของฉัน:</b> กด <b>B</b> → วางชิ้นตรงจุดที่ Eva Kit แทน → <b>Enter</b> ตั้งชื่อให้มี <code>eva-07</code> → <b>Cmd+S</b></span></li>
<li><span>กิจกรรม 2 ถึงงานรวมบนโปรเจกต์นี้: จับคู่ใหม่ · 5 บรรทัดใหม่ · client id ต้องเท่ากับชื่อที่จับคู่ใหม่ (ไฟล์ใช้ <code>client_id=None</code>)</span></li>
<li><span>ภารกิจที่ต้องยังผ่าน คือภารกิจที่ติดมากับสำเนา</span></li>
</ol>
<div class="see"><b>ผ่านเมื่อ</b> Eva Kit และ reTerminal อยู่ในรายการบอร์ดของหน้างานทีม · แถว <code>…dev/eva-…/telemetry</code> มาจากบอร์ด · ชี้ชิ้นที่มีชื่อบอร์ดของตัวเองแล้วบอกได้ว่าแทนอะไร</div>
</div>
</div>

<div class="tip">สแกนออเดอร์หรือแม่พิมพ์: Eva Kit ไม่มีโมเดลอ่าน QR · คาบ 11 ใช้กล้องมือถือใน Mobile App ส่งรหัสเข้า MQTT · วันนี้ใช้ลูกบิดหรือปุ่มแทน แล้วจดใน dt-4 ข้อ 4 ว่ายังปลอม</div>

---

## กิจกรรม 2 Eva Kit เป็นอุปกรณ์หน้างาน

<div class="play">
<div>
<div style="overflow:hidden;width:333px;height:204px;border-radius:10px;border:1px solid #cfd8dc;margin:0 auto"><img src="img/guide/rb_eva_local_08.webp" alt="รายการบอร์ดในแผงต่อบอร์ด bento-weather-basic ต่ออยู่ และ eva-weather ต่อแล้ว" style="display:block;max-width:none;width:2040px;margin:-348px 0 0 -24px;filter:none"></div>
<div class="credit">ภาพจาก BENTO Scene (ขยายจากรายการ บอร์ด) · ผ่านแล้วต้องเห็นชื่อ Eva Kit ของคุณตรงนี้</div>
<div class="shot"><img src="img/ex/aiot-s10-08-real-sensor-leaves-the-board.webp" alt="จออ่านค่าจริงจากลูกบิดแล้วส่งออก" style="max-height:180px"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=aiot-s10-08-real-sensor-leaves-the-board" target="_blank">aiot-s10-08-real-sensor-leaves-the-board</a> ที่ไฟล์ของเรายืมวิธีอ่านลูกบิดมา</div>
</div>
<div>
<p><b>เปิด</b> <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s10-scene-integration/examples/s10_eva_field_node.py" target="_blank"><code>examples/s10_eva_field_node.py</code></a></p>
<ol class="steps">
<li><span><b>จับคู่บอร์ด</b> <code>eva-&lt;เลขโต๊ะ&gt;</code> <b>เซนเซอร์</b> ไม่ต้องติ๊ก → TERMINAL <code>mqtt.pair(..., timeout_ms=120000)</code> → <b>รับเข้า</b></span></li>
<li><span>แก้ส่วน 1: <code>DEVICE</code> <code>VALUE_KEY</code> <code>VALUE_TH</code> <code>UNIT</code> และเกณฑ์ ตามสาย</span></li>
<li><span>วาง 5 บรรทัด → Program to Device → <b>SIM → LIVE</b></span></li>
<li><span>ตัวกรอง <b>บอร์ด</b> หาแถว <code>…/telemetry</code> หมุนลูกบิดข้ามเกณฑ์ ดู <code>lvl</code></span></li>
</ol>
<div class="see"><b>ผ่านเมื่อ</b> telemetry มาจาก<b>บอร์ด</b>ทุกราว 5 วินาที และทันทีเมื่อระดับเปลี่ยน · ชื่อ Eva Kit ขึ้นในรายการบอร์ด</div>
</div>
</div>

<div class="tip">① ค้าง SIM แปลว่า <code>SCENE_IP</code> ว่าง หรือ Wi-Fi คนละวง ② หลุดตอนส่งแถวแรก แปลว่าหัวข้ออยู่นอก <code>dev/&lt;ชื่อที่จับคู่&gt;/</code> ③ <code>AttributeError</code> คำว่า pair แปลว่าเฟิร์มแวร์ยังเก่า</div>

---

## กิจกรรม 3 reTerminal เห็น Eva Kit และสั่งได้ 1 คำสั่ง

<div class="play">
<div>
<div class="shot"><img src="img/ex/hmi-elder-care-scene-basic.webp" alt="จอบ้านพักผู้สูงอายุ ปุ่มรับทราบเตือน" style="max-height:230px"></div>
<div style="overflow:hidden;width:540px;height:150px;border-radius:10px;border:1px solid #cfd8dc;margin:.3em auto 0"><img src="img/guide/rb_reterminal_local_04.webp" alt="รายการหัวข้อที่ให้บอร์ดสั่งงานได้ ติ๊กหัวข้อคำสั่ง" style="display:block;max-width:none;width:1200px;margin:-462px 0 0 -330px;filter:none"></div>
<div class="credit">บน: แบบ ack() ใน <a href="https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic" target="_blank">hmi-elder-care-scene-basic</a> (BENTO Emulator) · ล่าง: สิทธิ์ผู้ควบคุมจากคาบ 8 ใช้ต่อได้ ไม่ต้องติ๊กเพิ่ม (BENTO Scene)</div>
</div>
<div>
<ol class="steps">
<li><span>โน้ตบุ๊ก Scene เปิดหน้าแอปส่งต่อ <code>?mode=scene&amp;device=eva-07&amp;ret=ret-07</code> ป้าย <b>ส่งต่อให้ reTerminal: เปิด</b></span></li>
<li><span>reTerminal ไม่ต้องจับคู่ใหม่ · เพิ่ม <code>T_EVA</code> <code>T_EVA_CMD</code> <code>T_EVA_ACK</code> (พื้นที่ <code>dev/ret-07/</code>) การ subscribe, <code>take()</code> และปุ่มรับทราบ</span></li>
<li><span>วางการ์ดค่าจาก Eva ใน HMI Studio → Generate</span></li>
<li><span>วาง <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s10-scene-integration/examples/s10_reterminal_eva_link.py" target="_blank"><code>s10_reterminal_eva_link.py</code></a> ก่อน <code>while True</code> → หมุนลูกบิดถึงอันตราย → กด <b>F1</b> บน reTerminal</span></li>
</ol>
<div class="see"><b>ผ่านเมื่อ</b> การ์ดเปลี่ยนภายใน 5 วินาที · หมุนถึงอันตราย (85 ขึ้นไป) แล้วกด F1 Eva ขึ้น "อันตราย (รับทราบแล้ว)" · แผงข้อความมี <code>out/cmd</code> → <code>cmd</code> → <code>ack</code> → <code>in/ack</code> ที่ <code>id</code> ตรงกัน</div>
</div>
</div>

<div class="tip">① การ์ดไม่ขยับ แปลว่าหน้าแอปส่งต่อปิดอยู่ หรือสะกด topic ไม่ตรงตัวต่อตัว ② หลุดตอนแตะ แปลว่าส่งนอกพื้นที่ตัวเอง ให้ใช้ <code>…/ret-07/out/cmd</code> ③ ดูแบบ <code>ack()</code> ใน <a href="https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic" target="_blank"><code>hmi-elder-care-scene-basic</code></a></div>

---

## กิจกรรม 4 รวมแล้วกรรมการยังให้ผ่าน

<div class="play">
<div>
<div style="overflow:hidden;width:563px;height:178px;border-radius:10px;border:1px solid #cfd8dc"><img src="img/guide/rb_eva_local_08.webp" alt="แท็บภารกิจผ่านครบทุกข้อใน 0.6 วินาที บอร์ดรายงานสัญญาณเตือน storm" style="display:block;max-width:none;width:1560px;margin:-686px 0 0 -982px;filter:none"></div>
<div style="overflow:hidden;width:563px;height:126px;border-radius:10px;border:1px solid #cfd8dc;margin-top:10px"><img src="img/guide/hmi_check_fixed.webp" alt="รายงานตรวจ ข้อ 9 ถึง 13" style="display:block;max-width:none;width:590px;margin:-628px 0 0 -14px;filter:none"></div>
<div class="credit">ภาพจาก BENTO Scene · บน: ภารกิจผ่านตอนมีสองบอร์ด (ระบบสภาพอากาศในคู่มือ) · ล่าง: รายงานตรวจ 13 ข้อ</div>
</div>
<div>
<ol class="steps">
<li><span>Eva + reTerminal LIVE พร้อมกัน → <b>เริ่ม</b> ภารกิจเดิมคาบ 9</span></li>
<li><span>ชุดที่มี PLC: การ์ด <b>บอร์ดอ่าน PLC</b> ยังนับเพิ่มระหว่างภารกิจ</span></li>
<li><span>ตรวจ 13 ข้อ ทั้งไฟล์ reTerminal และไฟล์ Eva Kit</span></li>
</ol>
<div class="see"><b>ผ่านเมื่อ</b> ภารกิจ<b>ผ่าน</b>ขณะ Eva ส่งค่าอยู่ · 13 ข้อของ reTerminal ไม่แย่กว่าคาบ 9 (ยกเว้นข้อ 2: หัวข้อ dev/ ของบอร์ดเอง) · ไฟล์ Eva ผ่านข้อ 1, 6, 7, 8 (ข้อ 8: ลอกบล็อก <code># SECURITY:</code> ของสายตัวเอง) · ข้อ 3 วัดตอน LIVE</div>
</div>
</div>

<div class="tip">① เคยผ่านแต่ตอนนี้ไม่ผ่าน มักเพราะลูปช้าจนอ่าน MQTT ไม่ทัน เรียก <code>listen()</code> หลัง subscribe ทุกครั้ง อย่า sleep นาน ② ข้อ 2 FAIL แปลว่า topic ไม่ได้ขึ้นต้นด้วย <code>PREFIX +</code> ③ ข้อ 5 FAIL แปลว่าป้ายเริ่มต้นไม่มี "ยังไม่มีข้อมูล / No data yet"</div>

---

## งานรวม (ระดับ 5) · ต้นแบบ v0 สามชิ้นขึ้นพร้อมกัน

<div class="play">
<div>
<div class="fig">
<svg viewBox="0 0 1100 400" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:240px" role="img" aria-label="ต้นแบบ v0: ทุกข้อความผ่านโน้ตบุ๊ก Scene Eva Kit ส่ง telemetry ถึง Mobile App แอปส่งสำเนาต่อให้ reTerminal ที่ in/eva reTerminal ส่งคำสั่งที่ out/cmd แอปส่งต่อเป็น cmd ของ Eva Kit Eva Kit ตอบ ack แอปส่งต่อที่ in/ack reTerminal รายงาน gateway/status ให้ Scene และอ่าน PLC">
<g fill="none" stroke-width="3" stroke-dasharray="7 6"><path d="M418 100 H270" stroke="#90a4ae"/><path d="M270 128 H418" stroke="#90a4ae"/><path d="M418 180 H270" stroke="#ffb74d"/><path d="M418 213 H270" stroke="#ffb74d"/><path d="M270 246 H418" stroke="#ffb74d"/><path d="M270 312 H418" stroke="#b39ddb"/><path d="M830 180 H682" stroke="#90a4ae"/><path d="M682 213 H830" stroke="#90a4ae"/><path d="M830 246 H682" stroke="#90a4ae"/></g>
<rect x="20" y="76" width="250" height="276" rx="16" fill="#e0f2f1" stroke="#00897b" stroke-width="4"/><text x="145" y="180" font-size="22" font-weight="700" fill="#00695c" text-anchor="middle">reTerminal</text><text x="145" y="206" font-size="15" fill="#37474f" text-anchor="middle">จอหน้างาน</text><text x="145" y="250" font-size="15" fill="#37474f" text-anchor="middle">รวมค่า ให้คนสั่ง</text><text x="145" y="274" font-size="15" fill="#37474f" text-anchor="middle">รายงาน Scene</text>
<rect x="400" y="16" width="300" height="372" rx="16" fill="#ede7f6" stroke="#5e35b1" stroke-width="4"/><text x="550" y="46" font-size="20" font-weight="700" fill="#4527a0" text-anchor="middle">โน้ตบุ๊ก BENTO Scene</text><text x="550" y="72" font-size="14" fill="#37474f" text-anchor="middle">หน้างาน + กรรมการ</text>
<rect x="418" y="86" width="264" height="56" rx="10" fill="#fff" stroke="#7e57c2" stroke-width="2"/><text x="550" y="120" font-size="16" font-weight="700" fill="#4527a0" text-anchor="middle">broker · ภารกิจ</text>
<rect x="418" y="158" width="264" height="110" rx="10" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/><text x="550" y="194" font-size="17" font-weight="700" fill="#e65100" text-anchor="middle">Mobile App ส่งต่อ</text><text x="550" y="222" font-size="14" fill="#37474f" text-anchor="middle">ค่าและคำตอบของ Eva → reTerminal</text><text x="550" y="246" font-size="14" fill="#37474f" text-anchor="middle">คำสั่งของ reTerminal → Eva</text>
<rect x="418" y="284" width="264" height="56" rx="10" fill="#fff" stroke="#7e57c2" stroke-width="2"/><text x="550" y="318" font-size="16" font-weight="700" fill="#4527a0" text-anchor="middle">PLC · Modbus 5020</text><text x="550" y="370" font-size="14" font-weight="700" fill="#e65100" text-anchor="middle">ปิดหน้าแอป = reTerminal ไม่เห็น Eva</text>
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
<div class="shot"><img src="img/guide/rb_eva_local_03.webp" alt="บอร์ดสองตัวขึ้นในรายการพร้อมกัน" style="max-height:170px"></div>
<div class="credit">สาธิต 2 นาที เปิดแผงข้อความ MQTT ไว้ตลอด · ภาพจาก BENTO Scene</div>
</div>
<div>
<ol class="steps">
<li><span>Scene เดิน · reTerminal LIVE · Eva LIVE (สองชื่อในรายการบอร์ด) · หน้าแอปส่งต่อ <b>เปิด</b></span></li>
<li><span>เกิดเหตุ 2 ทาง: เหตุขัดข้องใน Scene ที่เห็นผลเร็ว (เช่น ม่านแสง) <b>และ</b>หมุนลูกบิดบน Eva จนอันตราย</span></li>
<li><span>reTerminal แสดงทั้งสองเหตุ แตะรับทราบของ Scene และกด F1 ของ Eva แล้ว Eva ตอบ <code>ack</code></span></li>
<li><span>รีเซ็ตระบบ ทุกจอกลับปกติ · ชี้ใน dt-4 ว่าแต่ละขั้นวิ่งผ่านหัวข้อไหน</span></li>
</ol>
<div class="boss"><b>ผ่านเมื่อ:</b> ครบทุกขั้นใน 2 นาที และ dt-4 ข้อ 1, 2 และเช็กลิสต์ v0 ข้อ 1, 2, 3, 5</div>
</div>
</div>

<div class="tip">① ซ้อมคนเดียว 1 รอบพร้อมจับเวลา ② ขั้นไหนพัง บอกได้ว่าพังตรงไหนและเห็นจากแถวไหน ยังนับว่าเข้าใจระบบ ③ ให้เพื่อนสายเดียวกันช่วยดูแผงข้อความระหว่างซ้อม</div>

---

## ความสามารถเพิ่มเติม (ไม่บังคับ) ทำเพิ่มถ้าเสร็จเร็ว

<div class="trio">
<figure><img src="img/ex/hmi-ai-machine-vibration.webp" alt="จอสุขภาพเครื่องจักรจากการสั่น"><figcaption><b>เพิ่มเติม 1</b> <span class="dev eva">Eva</span> ผล AI ขึ้นป้าย: ส่งไป <code>&lt;PREFIX&gt;device/&lt;รหัส&gt;/ai/inference</code> ตาม <code>ai_payload()</code> เปิดสวิตช์ในตัวจำลองอุปกรณ์ อธิบายแท็ก <b>ลิงก์ยังไม่ยืนยัน</b></figcaption></figure>
<figure><img src="img/ex/aiot-s12-04-heartbeat-and-alert.webp" alt="จอ heartbeat และ alert"><figcaption><b>เพิ่มเติม 2</b> <span class="dev ret">reTerminal</span> รู้เมื่อ Eva เงียบ: ไม่มี telemetry เกิน 15 วินาที ขึ้น "Eva Kit ขาดการติดต่อ" (อิง <code>aiot-s12-04</code> และ <code>aiot-s12-05</code>)</figcaption></figure>
<figure><img src="img/ex/aiot-s04-13-confirm-before-acting.webp" alt="จอสั่งของจริงต้องยืนยันก่อน"><figcaption><b>เพิ่มเติม 3</b> คำสั่งที่สอง <code>{"cmd":"set","warn":60,"id":n}</code> พร้อมหน้าต่างยืนยันก่อนส่ง แสดงผลจาก <code>…/ack</code></figcaption></figure>
</div>

<div class="quest"><b class="lv">เพิ่มเติม 4</b> ภารกิจของหน้างานเอง: ทำตามความสามารถเพิ่มเติม 5 ของคาบ 9 บนหน้างานของทีม แล้วกด <b>เริ่ม</b> ขณะ Eva Kit ส่งค่าอยู่ ภารกิจต้องยังผ่าน</div>

<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=hmi-ai-machine-vibration" target="_blank">hmi-ai-machine-vibration</a> · <a href="https://ide.bentoedge.com/?example=aiot-s12-04-heartbeat-and-alert" target="_blank">aiot-s12-04-heartbeat-and-alert</a> · <a href="https://ide.bentoedge.com/?example=aiot-s04-13-confirm-before-acting" target="_blank">aiot-s04-13-confirm-before-acting</a></div>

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
| อยากให้ Eva อ่าน PLC เอง | ได้ แต่ v0 ให้ reTerminal อ่าน และต้องเพิ่ม IP ของ Eva ในการเข้าถึง Modbus |

<div class="warn">ข้อมูลหาย จอต้องขึ้น "ไม่ทราบ" หรือ "ยังไม่มีข้อมูล / No data yet" <b>ห้ามขึ้น 0</b></div>

---

## Design Thinking: Prototype

<div class="cols">
<div>
<div class="dt">

ใบงาน `design-thinking/dt-4-prototype_th.md`

1. **ผังข้อมูล:** เติมชื่อ topic จริง (วันนี้ Mobile App ทำหน้าที่ส่งต่อ ส่วนจอผู้จัดการไว้คาบ 11)
2. **ตาราง topic:** ใช้ตารางจากกิจกรรม 1
3. **เช็กลิสต์ v0:** ติ๊กตามที่สาธิตในงานรวม
4. **สิ่งที่ยังปลอมอยู่:** ลูกบิดแทนเซนเซอร์ · ภารกิจแทนเหตุจริง · ผล AI ยังทดสอบใน Emulator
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
## คลิปประจำสัปดาห์ที่ 10 · คลิปลงมือ

<div class="clip"><b>โจทย์</b> ต้นแบบ v0 ของคุณ: ค่าจาก Eva Kit ไปถึงจอ reTerminal ผ่าน Scene และคำสั่ง 1 คำสั่งกลับไปถึงบอร์ดจนได้ ack เล่าว่าคุณตรวจ topic ตามกติกา 7 ข้ออย่างไร และ topic ตัวไหนเคยผิดกติกา · 2–3 นาที แนวตั้ง 9:16 ส่งก่อนคาบ 11</div>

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

<div class="tip">ทุกคลิปมีแก่นที่พูดถูก ตัวอย่างจากสายของคุณ และประโยคปิด "สิ่งที่ฉันเพิ่งเข้าใจ" หรือ "สิ่งที่ยังสงสัย" · ใช้เครื่องมือ AI ทำภาพ เสียง บทได้ · ห้ามมีรหัส Wi-Fi ความลับ หรือข้อมูลส่วนตัวของคนอื่น · <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/clips/README_th.md" target="_blank">กติกาเต็ม</a></div>

---

<!-- clip:end -->

<!-- videos:begin -->
## ดูเพิ่ม: วิดีโอสั้นช่วยให้เห็นภาพ (1/2)

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/juq_l70Vg1w" title="MQTT Topic Best Practices | MQTT Essentials Part 6" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>MQTT Topic Best Practices | MQTT Essentials Part 6</b><br>ช่อง HiveMQ · ราว 6 นาที<br><a href="https://www.youtube.com/watch?v=juq_l70Vg1w" target="_blank" rel="noopener">youtube.com/watch?v=juq_l70Vg1w</a></p>
<p><b>ดูอะไร:</b> ดูหลักตั้งชื่อ topic เป็นลำดับชั้น ไม่มีช่องว่าง และไม่ขึ้นต้นด้วย /</p>
<p><b>ดูแล้วตอบ:</b> ชื่อ topic ของทีมเราอ่านแล้วรู้ไหมว่ามาจากหน้างานไหน อุปกรณ์ไหน และเป็นค่าอะไร</p>
</div>
</div>
<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/2EsrWOFPmc4" title="MQTT Keep Alive And Client Takeover | MQTT Essentials Part 11" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>MQTT Keep Alive And Client Takeover | MQTT Essentials Part 11</b><br>ช่อง HiveMQ · ราว 6 นาที<br><a href="https://www.youtube.com/watch?v=2EsrWOFPmc4" target="_blank" rel="noopener">youtube.com/watch?v=2EsrWOFPmc4</a></p>
<p><b>ดูอะไร:</b> สังเกตว่า client id ซ้ำกันทำให้ตัวที่ต่อก่อนโดนเตะออก</p>
<p><b>ดูแล้วตอบ:</b> ถ้าสองบอร์ดในห้องใช้ client id เดียวกัน อาการที่เราจะเห็นในแผงข้อความคืออะไร</p>
</div>
</div>

---

## ดูเพิ่ม: วิดีโอสั้นช่วยให้เห็นภาพ (2/2)

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/mmq4zAJjO-I" title="MQTT 5: Request Response Pattern | MQTT 5 Essentials part 8" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>MQTT 5: Request Response Pattern | MQTT 5 Essentials part 8</b><br>ช่อง HiveMQ · ราว 5 นาที<br><a href="https://www.youtube.com/watch?v=mmq4zAJjO-I" target="_blank" rel="noopener">youtube.com/watch?v=mmq4zAJjO-I</a></p>
<p><b>ดูอะไร:</b> ดูรูปแบบส่งคำสั่งไปหัวข้อหนึ่ง แล้วรอคำตอบรับในอีกหัวข้อหนึ่ง</p>
<p><b>ดูแล้วตอบ:</b> คำสั่งของเราจะรู้ได้อย่างไรว่าปลายทางรับแล้วและทำแล้ว ไม่ใช่แค่ส่งถึง broker</p>
</div>
</div>

---

<!-- videos:end -->

## สรุปท้ายคาบ (5 นาที)

```
s10 | กิจกรรม _/5 | มั่นใจ _/5 | v0: Eva ☐ reTerminal ☐ Scene ☐ ภารกิจ ☐ | ติด: ________ | คาบหน้าจะลอง: ________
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

**คาบหน้า (คาบ 11)**

**Mobile App ฝั่งผู้จัดการ:** เว็บแอปบนมือถือที่รับค่าจริงจากหัวข้อของเรา และสั่งได้ 1 คำสั่งอย่างปลอดภัย

<div class="tip">ก่อนคาบหน้า: เขียนว่าผู้จัดการของหน้างานเราอยากรู้อะไร 3 อย่าง</div>

</div>
</div>
