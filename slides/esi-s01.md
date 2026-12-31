---
marp: true
theme: default
paginate: true
transition: fade
header: "[หน้าหลักคอร์ส](../index.html#s01)"
title: "คาบที่ 1 ปูพื้นก่อนลงมือ: Embedded Systems Integration"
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
</style>

<!-- _class: cover -->
<!-- _paginate: false -->

![bg right:46% contain](img/course/s00-thumb.webp)

# คาบ 01 ปูพื้นก่อนลงมือ

## วงจรแรกบนโน้ตบุ๊กของเรา: BENTO Scene + BENTO Emulator

> **ข้อความวิ่งผ่าน broker ตามชื่อ topic · PLC ตอบเมื่อถูกถามเท่านั้น**

Embedded Systems Integration · คาบ 1 · สัปดาห์แรก · 3 ชั่วโมง · Scene + BENTO Emulator แล้วปิดท้ายด้วย Eva Kit

<p style="font-size:.7em">เปิด BENTO IDE ครั้งแรก เบราว์เซอร์ภาษาไทยเห็นชื่อปุ่มส่วนใหญ่เป็นไทย เบราว์เซอร์ภาษาอื่นเห็นเป็นอังกฤษ เปลี่ยนได้ที่ปุ่ม <b>Help</b> แล้วกด <b>TH</b> หรือ <b>EN</b> หน้าต่างที่เปิดอยู่ให้ปิดแล้วเปิดใหม่</p>


---

## วันนี้เราจะได้อะไร

<div class="trio anim-in">
<figure><img src="img/guide/bs_board.webp" alt="BENTO Scene ถังน้ำเล็กขณะบอร์ดจำลองต่ออยู่และสั่งปั๊ม P-1"><figcaption style="font-size:.74em"><b>วงจรแรก</b> <a href="https://ide.bentoedge.com/?example=tiny-tank" target="_blank"><code>tiny-tank</code></a> บน BENTO Emulator ต่อ Scene บนเครื่องเดียวกัน แล้วสั่งปั๊ม</figcaption></figure>
<figure><img src="img/course/s00-auto-eva.webp" alt="จอถัง T-1 ที่ปั๊มเปิดเองเมื่อน้ำต่ำ ป้าย SIM"><figcaption style="font-size:.74em"><b>เติมโค้ด</b> ให้บอร์ดสั่งปั๊มเองจนผ่านภารกิจของ Scene แล้วส่งลง Eva Kit</figcaption></figure>
<figure><img src="img/guide/farm_plc.webp" alt="BENTO Scene ฟาร์มผัก พร้อมแผงรีจิสเตอร์ PLC"><figcaption style="font-size:.74em"><b>PLC</b> เห็นกับตาว่า PLC ตัดสินใจเอง บอร์ดแค่ตั้งค่าและเฝ้าดู</figcaption></figure>
</div>

<div class="timeline">
<div style="flex:15;background:#546e7a"><b>0:00</b>เปิดคอร์ส</div>
<div style="flex:20;background:#c62828"><b>0:15</b>เตรียม<br>บท 0</div>
<div style="flex:30;background:#ef6c00"><b>0:35</b>กิจกรรม 1<br>วงจรแรก</div>
<div style="flex:25;background:#ad1457"><b>1:05</b>กิจกรรม 2</div>
<div style="flex:10;background:#78909c"><b>1:30</b>พัก</div>
<div style="flex:30;background:#124e78"><b>1:40</b>กิจกรรม 3<br>เติมโค้ด</div>
<div style="flex:20;background:#5e35b1"><b>2:10</b>กิจกรรม 4<br>PLC</div>
<div style="flex:15;background:#c62828"><b>2:30</b>งานรวม<br>Eva Kit</div>
<div style="flex:15;background:#2e7d32"><b>2:45</b>สรุป</div>
</div>

<div class="credit">ภาพจาก BENTO Scene และ BENTO Emulator · คู่มือ BENTO Scene พื้นฐานที่ 2, 4 · ใบงาน sessions/s01-foundation/README.md</div>

---

## เริ่มตรงไหนดี เลือกประตูที่ถนัด

<div class="trio anim-in">
<figure><img src="img/ex/tiny-tank.webp" alt="จอถัง T-1 กับปั๊ม P-1"><figcaption style="font-size:.8em"><b>ลงมือก่อน</b> เปิด <a href="https://ide.bentoedge.com/?example=tiny-tank" target="_blank"><code>tiny-tank</code></a> แล้วกด Run on Emulator ได้เลย ไม่ต้องมีบอร์ด</figcaption></figure>
<figure><img src="img/guide/fnd_pubsub_th.svg" alt="แผนผัง publish และ subscribe ผ่านโบรกเกอร์" style="background:#fff"><figcaption style="font-size:.8em"><b>อ่านหลักก่อน</b> อ่านหน้า "ภาพใหญ่ในภาพเดียว" ก่อน แล้วไล่ทีละเรื่อง</figcaption></figure>
<figure><img src="img/guide/bs_board.webp" alt="Scene ขณะบอร์ดสั่งปั๊ม P-1 ให้เดิน"><figcaption style="font-size:.8em"><b>ดูตัวอย่างก่อน</b> บอร์ดสั่งปั๊ม Scene ตอบกลับ ทุกเรื่องของวันนี้อยู่ในจอนี้</figcaption></figure>
</div>

<div class="tip">ถ้าใช้เครื่องมือ AI ช่วยอ่าน: ก่อนไปคาบ 2 เล่าภาพใหญ่ให้เพื่อนฟังได้ด้วยคำของตัวเอง โดยไม่เปิดโน้ต</div>

<div class="no">ขั้นติดตั้ง Scene: <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/guides/install-bento-scene.md">ติดตั้ง BENTO Scene</a> (ตัวติดตั้งรับจากโค้ชใน Creative & Sharing Space) · คอร์สนี้ใช้ <b>BENTO Scene 0.9.8 ขึ้นไป</b> · ติดตั้งรุ่นเก่าไว้แล้ว: โปรแกรมแจ้ง <b>มีอัปเดต</b> เอง หรือเปิด <b>ตั้งค่า</b> › <b>เกี่ยวกับ</b> › <b>อัปเดตซอฟต์แวร์</b> › <b>ตรวจหาอัปเดต</b> แล้วทำตามจอ · ติดตั้งไม่ทันก็เริ่มได้ ภาพทุกภาพคือสิ่งที่ควรเห็น และงานรวมทำได้โดยไม่มี Scene · ติดแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย</div>

---

## ภาพใหญ่ในภาพเดียว: เลขในวงคือเรื่องที่ 0–8

<div class="fig">
<svg viewBox="0 0 1100 430" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:430px" role="img" aria-label="ภาพใหญ่: BENTO IDE ส่งโปรแกรมลงบอร์ด บอร์ดคุยกับโบรกเกอร์ MQTT และ PLC ใน BENTO Scene">
<defs><g id="s00-dot"><circle r="9" fill="#ef6c00"/></g></defs>
<rect x="20" y="30" width="250" height="150" rx="16" fill="#eceff1" stroke="#455a64" stroke-width="3"/>
<text x="145" y="72" font-size="23" font-weight="700" fill="#263238" text-anchor="middle">BENTO IDE</text>
<text x="145" y="102" font-size="16" fill="#37474f" text-anchor="middle">เขียนโค้ด · ลองใน Emulator</text>
<text x="145" y="128" font-size="16" fill="#37474f" text-anchor="middle">ในเบราว์เซอร์ Chrome / Edge</text>
<circle cx="262" cy="36" r="17" fill="#1E78FF"/><text x="262" y="42" font-size="18" font-weight="700" fill="#fff" text-anchor="middle">7</text>
<path d="M145 182 V246" stroke="#455a64" stroke-width="4" marker-end="url(#s00-arr)"/>
<defs><marker id="s00-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#455a64"/></marker></defs>
<text x="156" y="222" font-size="15" font-weight="700" fill="#455a64">Program to Device</text>
<rect x="20" y="252" width="250" height="140" rx="16" fill="#e3f2fd" stroke="#1e88e5" stroke-width="3"/>
<text x="145" y="300" font-size="23" font-weight="700" fill="#1565c0" text-anchor="middle">บอร์ดของเรา</text>
<text x="145" y="330" font-size="16" fill="#37474f" text-anchor="middle">Eva Kit · reTerminal</text>
<text x="145" y="356" font-size="15" fill="#37474f" text-anchor="middle">ตั้งค่า · เฝ้าดู · สั่งงาน</text>
<rect x="420" y="12" width="665" height="405" rx="22" fill="#f3effa" stroke="#5e35b1" stroke-width="3"/>
<text x="446" y="46" font-size="21" font-weight="700" fill="#4527a0">BENTO Scene บนโน้ตบุ๊ก · หน้างานจำลอง</text>
<circle cx="1052" cy="38" r="17" fill="#1E78FF"/><text x="1052" y="44" font-size="18" font-weight="700" fill="#fff" text-anchor="middle">6</text><text x="1030" y="43" font-size="14" fill="#4527a0" text-anchor="end">ปุ่มและแผง</text>
<rect x="455" y="72" width="270" height="140" rx="14" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/>
<text x="590" y="110" font-size="21" font-weight="700" fill="#e65100" text-anchor="middle">โบรกเกอร์ MQTT</text>
<text x="590" y="138" font-size="15" fill="#37474f" text-anchor="middle">ส่งต่อข้อความตามชื่อ topic</text>
<text x="590" y="162" font-size="14" font-family="monospace" fill="#37474f" text-anchor="middle">tiny/tank {"level":47}</text>
<circle cx="495" cy="192" r="17" fill="#1E78FF"/><text x="495" y="198" font-size="18" font-weight="700" fill="#fff" text-anchor="middle">1</text><circle cx="535" cy="192" r="17" fill="#1E78FF"/><text x="535" y="198" font-size="18" font-weight="700" fill="#fff" text-anchor="middle">2</text><circle cx="575" cy="192" r="17" fill="#1E78FF"/><text x="575" y="198" font-size="18" font-weight="700" fill="#fff" text-anchor="middle">3</text>
<rect x="455" y="250" width="270" height="140" rx="14" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/>
<text x="590" y="288" font-size="21" font-weight="700" fill="#e65100" text-anchor="middle">PLC จำลอง</text>
<text x="590" y="316" font-size="15" fill="#37474f" text-anchor="middle">ตัดสินใจเองวนเป็นรอบ</text>
<text x="590" y="340" font-size="15" fill="#37474f" text-anchor="middle">Coil · Discrete · Input · Holding</text>
<circle cx="495" cy="370" r="17" fill="#1E78FF"/><text x="495" y="376" font-size="18" font-weight="700" fill="#fff" text-anchor="middle">4</text><circle cx="535" cy="370" r="17" fill="#1E78FF"/><text x="535" y="376" font-size="18" font-weight="700" fill="#fff" text-anchor="middle">5</text>
<rect x="770" y="72" width="285" height="318" rx="14" fill="#fff" stroke="#b39ddb" stroke-width="3"/>
<text x="912" y="110" font-size="20" font-weight="700" fill="#4527a0" text-anchor="middle">อุปกรณ์จำลอง</text>
<g font-size="16" fill="#37474f" text-anchor="middle"><text x="912" y="150">ถัง T-1 · ปั๊ม P-1</text><text x="912" y="178">ฟาร์มผัก: ถัง T-101 · ปั๊ม P-2</text><text x="912" y="206">การ์ดค่า · เหตุขัดข้อง</text></g>
<path d="M770 140 H727" stroke="#b39ddb" stroke-width="3"/><path d="M770 320 H727" stroke="#b39ddb" stroke-width="3"/>
<path d="M272 290 C 340 290, 380 150, 453 150" fill="none" stroke="#ef6c00" stroke-width="4"/>
<path d="M272 350 C 340 350, 380 320, 453 320" fill="none" stroke="#124e78" stroke-width="4" stroke-dasharray="9 6"/>
<text x="322" y="262" font-size="15" font-weight="700" fill="#e65100" text-anchor="middle">MQTT</text>
<text x="340" y="378" font-size="14" font-weight="700" fill="#124e78" text-anchor="middle">Modbus TCP</text>
<text x="340" y="398" font-size="13" fill="#124e78" text-anchor="middle">ถาม 1 ตอบ 1 · reTerminal</text>
<rect x="292" y="40" width="118" height="100" rx="10" fill="#ffebee" stroke="#c62828" stroke-width="2" stroke-dasharray="5 4"/>
<text x="351" y="68" font-size="13" fill="#c62828" text-anchor="middle">ทุกเส้นถามว่า</text>
<text x="351" y="88" font-size="13" font-weight="700" fill="#c62828" text-anchor="middle">ใครต่อได้</text>
<text x="351" y="107" font-size="13" font-weight="700" fill="#c62828" text-anchor="middle">เข้ารหัสไหม</text>
<text x="351" y="126" font-size="13" font-weight="700" fill="#c62828" text-anchor="middle">คำสั่งมีคำตอบไหม</text>
<circle cx="304" cy="40" r="14" fill="#1E78FF"/><text x="304" y="46" font-size="18" font-weight="700" fill="#fff" text-anchor="middle">0</text><circle cx="398" cy="40" r="14" fill="#1E78FF"/><text x="398" y="46" font-size="18" font-weight="700" fill="#fff" text-anchor="middle">8</text>
<g><use href="#s00-dot"/><animateMotion dur="4s" repeatCount="indefinite" path="M453 150 C 380 150, 340 290, 272 290"/></g>
<g><use href="#s00-dot"/><animateMotion dur="4s" begin="2s" repeatCount="indefinite" path="M272 290 C 340 290, 380 150, 453 150"/></g>
</svg>
</div>

คาบต่อจากนี้จะหยิบทีละเส้นในภาพนี้มาลงมือทำจริง

<div class="credit">สรุปจากคู่มือ BENTO Scene ส่วนที่ 1 ปูพื้นก่อนลงมือ</div>

---

<!-- _class: sec -->

# ลงมือ: กิจกรรมของวันนี้

<div class="lead">ทุกอย่างอยู่บนโน้ตบุ๊กเครื่องเดียว Scene เป็นหน้างานจำลอง BENTO Emulator เป็นบอร์ดจำลอง คุยกันผ่าน broker ของ Scene บนเครื่องนี้</div>

---

## กิจกรรม 1 (1/3) วงจรแรก ฝั่ง Scene: จับคู่ BENTO IDE

<div class="play">
<div>
<div class="shot"><img src="img/course/s01-pair-scene.webp" alt="หน้าต่างจับคู่ BENTO IDE ของ Scene เลข 1 ช่องให้โปรแกรมใน BENTO IDE แทนอุปกรณ์ (ปล่อยตามเดิม) เลข 2 รหัส 9 ตัวกับเวลาที่ใช้ได้อีก เลข 3 รายการที่อยู่สำหรับคัดลอก แถวล่างสุดคือ IDE บนเครื่องนี้" style="max-height:400px"></div>
<div class="credit">หน้าต่าง จับคู่ BENTO IDE ของ Scene · ① ช่องแทนอุปกรณ์ ปล่อยเป็น ไม่แทนอุปกรณ์ใด ② รหัส 9 ตัว ③ แถวให้กดคัดลอก (เลขพอร์ตในภาพเป็นของเครื่องทดลอง) · ทำใหม่เมื่อเปลี่ยนเบราว์เซอร์ · BENTO IDE จำการจับคู่ครั้งล่าสุดเท่านั้น เปลี่ยนไปใช้อีกระบบ หรือกลับมาจากระบบอื่นที่จับคู่ไว้ ให้จับคู่ใหม่ · ถ้าการ์ดใน IDE ยังขึ้นว่าจับคู่แล้ว กด <b>เลิกจับคู่ · Forget</b> ก่อน</div>
</div>
<div>
<ol class="steps">
<li><span>Scene: <b>ถังน้ำเล็ก</b> · กด <b>×10</b> · เปิด <b>แผงช่าง</b></span></li>
<li><span>ตั้งค่า › การเชื่อมต่อ › เครือข่าย › ใครเชื่อมต่อได้ › เลือก <b>เครื่องนี้เท่านั้น</b> › กด <b>บันทึกและเริ่มโบรกเกอร์กับ PLC ใหม่</b></span></li>
<li><span>กดป้ายใต้แถบบน (<b>เครื่องนี้เท่านั้น</b>) › <b>แชร์และจับคู่</b> › <b>จับคู่ BENTO IDE</b> › กด <b>คัดลอก</b> ในแถว <b>127.0.0.1:8083 · IDE บนเครื่องนี้</b> (ไม่ใช่ปุ่มข้างบรรทัด <code>bento-pair</code> ยาว) แล้ว<b>อย่าปิดหน้านี้จนวางใน IDE เสร็จ</b></span></li>
</ol>
<div class="tip">เครื่องที่เพิ่งติดตั้ง: กด <b>ตั้งรหัสลับแล้วแชร์ในเครือข่ายนี้</b> › รหัสลับ 2 ช่อง (อย่างน้อย 12 ตัว) › <b>ตั้งรหัสลับ</b> › <b>ยังไม่แชร์</b> › กดป้าย <b>เครื่องนี้เท่านั้น · ตั้งรหัสแล้ว</b> › <b>จับคู่ BENTO IDE</b> · อย่าปิดหน้าจับคู่จนวางใน IDE เสร็จ (ปิดก่อนจะขึ้น <code>Scene ไม่รับรหัสนี้ (ใช้แล้วหรือหมดอายุ)</code>)</div>
<div class="see"><b>ต่อไป</b> เปิดตัวอย่างใน BENTO IDE (หน้าถัดไป) แล้ววางข้อความที่คัดลอกไว้ (หน้า 3/3)</div>
</div>
</div>



---

## กิจกรรม 1 (2/3): เปิดตัวอย่าง tiny-tank ใน BENTO IDE

<div class="play">
<div>
<div class="shot"><img src="img/course/s00-open-example.webp" alt="ซ้าย หน้าต่างตัวอย่าง tiny-tank ปุ่ม Open in Python ขวา หน้าต่างเลือกบอร์ด การ์ด PSoC Edge Eval Kit" style="max-height:430px"></div>
<div class="credit">ภาพจาก BENTO IDE ใน Chrome ที่เพิ่งเปิดครั้งแรก · เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<ol class="steps">
<li><span><b>เลือกบอร์ดในหน้า Welcome ก่อน</b> แล้วเปิดลิงก์ <a href="https://ide.bentoedge.com/?example=tiny-tank" target="_blank"><code>tiny-tank</code></a> ครั้งแรกจะขึ้นกล่องข้อตกลง (EULA) กดยอมรับก่อน ไม่อย่างนั้นใช้ IDE ไม่ได้</span></li>
<li><span>หน้าต่างตัวอย่างขึ้น กด <b>Open in Python</b> (ถ้าถาม <b>แทนที่โค้ดในตัวแก้ไข?</b> กดปุ่มม่วง <b>เปิด …</b>)<br>รอ 2-7 วินาทีให้ตัวอย่างโหลด ถ้ายังขึ้น "No examples match" ให้รอแล้วดูอีกครั้ง</span></li>
<li><span>ถ้า IDE ให้เลือกบอร์ด (ครั้งแรกในเบราว์เซอร์นี้) คลิกการ์ด <b>PSoC Edge Eval Kit</b> คือ Eva Kit ของเรา</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> โค้ดขึ้นในแท็บ Python บรรทัด 1 คือ <code>SCENE_IP = ""</code></div>
<div class="tip">อย่าเลือก TESAIoT Dev Kit ที่ถูกเน้นไว้เป็นค่าแรก ถ้าเลือกผิด กด <b>Welcome</b> (ขวาบน) แล้วเลือกใหม่</div>
</div>
</div>

---

## กิจกรรม 1 (3/3) วงจรแรก ฝั่ง BENTO IDE: จับคู่ รัน แล้วดู LIVE

<div class="play">
<div>
<div class="shot"><img src="img/course/s01-pair-ide.webp" alt="การ์ดเชื่อมต่อ BENTO Scene ใน IDE หลังจับคู่แล้ว เลข 1 ปุ่มตรวจการเชื่อมต่อ เลข 2 ชื่อ Scene ที่จับคู่และ PREFIX เลข 3 ปุ่มเปิดใน Scene" style="max-height:390px"></div>
<div class="credit">การ์ด เชื่อมต่อ BENTO Scene หลังจับคู่แล้ว · ① ตรวจการเชื่อมต่อ ② ชื่อ Scene ที่จับคู่ ③ เปิดใน Scene · PREFIX ในภาพ (farm/) มาจากอีกระบบ ของคุณจะไม่เหมือน</div>
</div>
<div>
<ol class="steps">
<li><span>ปุ่ม <b>BENTO Scene</b> บนแถบเครื่องมือ › วางในช่อง <b>ข้อความ QR</b> (หน้าจับคู่ใน Scene ยังเปิดอยู่) › <b>จับคู่ · Pair</b> (ถ้าเบราว์เซอร์ถามเรื่องอุปกรณ์ในเครือข่าย ให้กดอนุญาต)</span></li>
<li><span>ในโค้ด: ปล่อย <code>SCENE_IP = ""</code> ว่างไว้ ไม่ต้องวาง 5 บรรทัด · กด <b>Run on Emulator</b> · Chrome ถาม "Access other apps and services on this device" กด <b>Allow</b></span></li>
<li><span>ป้ายมุมขวาบนของจอจำลองเปลี่ยนจาก SIM เป็น <b>LIVE</b> (เลขขยับอย่างเดียวยังเป็นค่าจำลอง ให้ดูคำว่า LIVE)</span></li>
<li><span>TERMINAL ขึ้น <code>[Scene] เติมค่าของ … ให้รอบนี้</code> แล้วแตะ <b>เปิด/ปิดปั๊ม</b></span></li>
</ol>
<div class="see"><b>ผ่านเมื่อ</b> ชี้ในแผงข้อความ MQTT ของ Scene ได้ว่า <code>tiny/tank</code> Scene ส่ง · <code>tiny/pump/cmd</code> บอร์ดส่ง · <code>tiny/pump/state</code> Scene ตอบ</div>
<div class="tip">อย่าพิมพ์ 127.0.0.1 เอง: ปล่อย <code>SCENE_IP = ""</code> แล้วจับคู่ พิมพ์เองได้ <code>could not reach … nothing answered</code> · เปลี่ยนเบราว์เซอร์ หน้าต่างส่วนตัว หรือล้างข้อมูลเว็บ ต้องจับคู่ใหม่ · จับคู่ได้สองทาง: วางข้อความ QR (หน้านี้) หรือพิมพ์รหัส 9 ตัว (คาบ 2) · เผลอกด Block ดูหน้าถัดไป · ขึ้น <b>จับคู่ BENTO IDE ใน Scene</b> = ยังไม่ได้จับคู่</div>
</div>
</div>

---

## ถ้าเผลอกด Block ใน Chrome

<div class="play">
<div>
<div class="shot"><img src="img/course/s00-chrome-reallow.webp" alt="Chrome กดไอคอนซ้ายของช่องที่อยู่ เปิดหน้าต่าง ide.bentoedge.com มีสวิตช์ Apps on device และป้าย SIM บนจอจำลอง" style="max-height:390px"></div>
<div class="credit">ภาพจาก Chrome 149 + BENTO IDE ขณะสิทธิ์ถูก Block · เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<ol class="steps">
<li><span>คลิกไอคอน<b>ซ้ายสุดของช่องที่อยู่</b> (View site information)</span></li>
<li><span>เปิดสวิตช์ <b>Apps on device</b></span></li>
<li><span>รอราว 12 วินาที ป้ายเปลี่ยนจาก SIM เป็น <b>LIVE</b> เอง ไม่ต้องโหลดหน้าใหม่</span></li>
</ol>
<div class="see"><b>อาการ</b> หลังกด Block ป้ายค้าง SIM และ TERMINAL ขึ้น <code>could not reach 127.0.0.1 (websocket error)</code></div>
<div class="tip">ข้อความใน TERMINAL ของ IDE ยังเรียกชื่อเดิมว่า Local network ให้ใช้ชื่อที่ Chrome แสดงจริง: <b>Apps on device</b> (ใน Site settings ก็ชื่อนี้ ส่วน Local network ไม่เกี่ยวกับ Scene บนเครื่องเดียวกัน)</div>
</div>
</div>

---

## กิจกรรม 2: เซนเซอร์เงียบไป บอร์ดรู้ไหม

<div class="play">
<div>
<div class="shot"><img src="img/course/s00-silent.webp" alt="เลข 1 แถวเซนเซอร์หยุดส่งเลือกถังน้ำ เลข 2 การ์ดถังน้ำ T-1 ใน Scene 28 เปอร์เซ็นต์ เลข 3 จอจำลองยัง LIVE ค้างที่ 73 เปอร์เซ็นต์" style="max-height:440px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.9.4 (① ②) และ BENTO Emulator (③) ถ่ายคนละรอบ</div>
</div>
<div>
<ol class="steps">
<li><span>แผง <b>เหตุขัดข้อง</b> แถว <b>เซนเซอร์หยุดส่ง</b> เปลี่ยน <code>sim</code> เป็น <b>ถังน้ำ</b> (ชิป <b>เซนเซอร์ระดับน้ำค้าง</b> ต้องไม่ติด) กด <b>หยุดส่งข้อมูล</b> (กดแล้วปุ่มเดียวกันเปลี่ยนเป็น <b>ส่งข้อมูลต่อ</b> อย่างในภาพ)</span></li>
<li><span>ดูการ์ด <b>ถังน้ำ T-1</b> ใน Scene: ตัวเลขยังเปลี่ยน</span></li>
<li><span>ดูจอจำลอง: ยัง <b>LIVE</b> แต่ตัวเลขค้างที่ค่าเดิม</span></li>
<li><span>ครบ 20 วินาทีกด <b>ส่งข้อมูลต่อ</b> ตัวเลขบนจอจำลองเดินต่อ</span></li>
</ol>
<div class="see"><b>ตอบให้ได้</b> ทำไมจอจำลองยังบอก LIVE ทั้งที่ไม่ได้ข้อมูลมา 20 วินาที</div>
<div class="tip">บอร์ดรู้แค่สิ่งที่ได้รับ ไม่มีข้อความมา = ไม่มีอะไรเปลี่ยน ไม่มีใครแจ้ง โปรแกรมต้องจำเวลาของข้อความล่าสุดเอง (คาบ 3 ป้าย STALE)</div>
</div>
</div>

---

## กิจกรรม 3 (1/2) เติมโค้ดสองที่ (ตัวอย่างยังไม่มี): บอร์ดสั่งปั๊มเอง

<div class="play">
<div>

<p style="font-size:.72em;margin:0 0 .2em"><b>ที่ 1</b> คลิกบรรทัดว่างที่อยู่ติดเหนือ <code>def draw():</code> แล้ววาง (<code>def draw():</code> ต้องยังอยู่บรรทัดของมันเอง)</p>

```python
LOW, HIGH = 20, 80

def auto():
    if V["level"] <= LOW and not V["cmd"]:
        on_first_fill()   # สั่งเปิด
    elif V["level"] >= HIGH and V["cmd"]:
        on_first_fill()   # สั่งปิด
```

<p style="font-size:.72em;margin:.5em 0 .2em"><b>ที่ 2</b> ในลูปท้ายไฟล์ คลิกหน้าคำ <code>draw()</code> ที่อยู่ใต้ <code>simulate()</code> วางบรรทัดนี้ แล้วกด Enter</p>

```python
auto()  # เรียกฟังก์ชัน auto() ทุก 1 วินาที
```

</div>
<div>
<ol class="steps">
<li><span>กด <b>Stop</b> ในแผง Emulator</span></li>
<li><span>วาง <b>ที่ 1</b> บนบรรทัดว่างติดเหนือ <code>def draw():</code></span></li>
<li><span>วาง <b>ที่ 2</b> หน้า <code>draw()</code> ใต้ <code>simulate()</code> แล้วกด Enter</span></li>
<li><span>กด <b>Run on Emulator</b> อีกครั้ง ไม่ต้องแตะปุ่มบนจอจำลอง</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ในแผงข้อความ MQTT แถว <code>tiny/pump/cmd</code> จาก<b>บอร์ด</b>ขึ้นเองเมื่อน้ำถึง 20 % และ 80 %</div>
<div class="credit">เฉลย <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s01-foundation/examples/s01_tiny_tank_auto.py" target="_blank">examples/s01_tiny_tank_auto.py</a> · คัดลอกทั้งไฟล์ได้ บรรทัด 1 ยังเป็น <code>SCENE_IP = ""</code> ไม่ต้องแก้</div>
<div class="credit"><a href="#49">ดูภาพประกอบทีละข้อ หน้า 49</a></div>
</div>
</div>


---

## กิจกรรม 3 (2/2): ให้ภารกิจของ Scene ตัดสิน

<div class="play">
<div>
<div class="shot"><img src="img/course/s00-mission.webp" alt="Scene แท็บภารกิจ: เติมน้ำให้ถัง แล้วปิดปั๊มก่อนน้ำล้น ผ่านครบทุกข้อใน 1 นาที 0 วินาที" style="max-height:390px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.9.4 ตอนภารกิจผ่าน · เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<ol class="steps">
<li><span>แผงเหตุขัดข้อง กดแท็บ <b>ภารกิจ (1)</b></span></li>
<li><span>เลือก <b>เติมน้ำให้ถัง แล้วปิดปั๊มก่อนน้ำล้น</b> กด <b>เริ่ม</b> ตอนปั๊มหยุดอยู่ (ภาพนี้ตรวจเสร็จแล้ว ปุ่มจึงเป็น ตรวจอีกครั้ง)</span></li>
<li><span>ไม่ต้องแตะอะไร รอราว 1–2 นาทีที่ ×10 ผลรวมขึ้น <b>ผ่าน</b></span></li>
<li><span>อ่านแต่ละข้อ</span></li>
</ol>
<div class="see"><b>ผ่านเมื่อ</b> ผลรวมขึ้น ผ่าน<span style="display:block;font-size:.85em;margin-top:.3em">ข้อ 1 เปิดปั๊มภายใน 30 วินาทีหลังน้ำลงถึง 20 %<br>ข้อ 2 ปิดปั๊มภายใน 10 วินาทีหลังน้ำถึง 80 %<br>ข้อ 3 น้ำไม่ถึง 100 % ขึ้น <b>เฝ้าดู</b> ไปจนจบ เป็นเรื่องปกติ</span></div>
</div>
</div>

---

## กิจกรรม 4 (1/2): เปิดเซิร์ฟเวอร์ Modbus ของฟาร์มผักก่อน

<div class="play">
<div>
<div class="shot"><img src="img/course/s00-modbus-on.webp" alt="หน้าตั้งค่าของ Scene: การเชื่อมต่อ ความปลอดภัย การเข้าถึง Modbus ระบบฟาร์มผัก สวิตช์เปิดเซิร์ฟเวอร์ Modbus" style="max-height:400px"></div>
<div class="credit">ภาพจาก BENTO Scene · คู่มือ BENTO Scene · เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<p style="font-size:.8em;margin:0 0 .4em">ก่อนเริ่ม: กด <b>เปลี่ยนระบบ</b> เลือก <b>ฟาร์มผัก</b> แล้วเปิด <b>แผงช่าง</b></p>
<ol class="steps">
<li><span>กด <b>ตั้งค่า</b> (ขวาบน)</span></li>
<li><span>เมนู <b>การเชื่อมต่อ</b> → <b>ความปลอดภัย</b> แล้วเลื่อนลงถึง <b>การเข้าถึง Modbus</b></span></li>
<li><span>ช่อง <b>ระบบ</b> เลือกฟาร์มผัก (บางเครื่องขึ้นเป็น <code>bento.farm.smart_farm</code>)</span></li>
<li><span>เปิดสวิตช์ <b>เปิดเซิร์ฟเวอร์ Modbus ของระบบนี้</b> แล้วกด ✕ ปิดหน้าตั้งค่า</span></li>
</ol>
<div class="see"><b>ทำไม</b> Scene ที่เพิ่งติดตั้งปิดเซิร์ฟเวอร์ Modbus ไว้ แผงรีจิสเตอร์ PLC จะขึ้นว่า "ระบบนี้ไม่มี PLC หรือยังไม่ได้เปิดเซิร์ฟเวอร์ Modbus" จนกว่าจะเปิด</div>
</div>
</div>

---

## กิจกรรม 4 (2/2): ให้ PLC เติมน้ำ แล้วดูว่ามันหยุดเอง

<div class="play">
<div>
<div class="shot"><img src="img/course/s00-farm-coil.webp" alt="ฟาร์มผัก: เปลี่ยนระบบ แผงช่าง ปุ่มถังน้ำต่ำ แท็บสวิตช์ของ PLC สวิตช์ทำงานปั๊ม การ์ดปั๊มเติมน้ำ P-2 และถัง T-101" style="max-height:400px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.9.4 ถัง T-101 ถึง 60 % ปั๊ม P-2 หยุดเองทั้งที่แถว 1 ยังเป็น 1 · เลข 1, 3, 4 ตรงกับขั้นทางขวา (ปุ่มถังน้ำต่ำอยู่ในแท็บเหตุขัดข้อง)</div>
</div>
<div>
<ol class="steps">
<li><span>ระบบ <b>ฟาร์มผัก</b> · <b>แผงช่าง</b> เปิดอยู่ · กด <b>×60</b></span></li>
<li><span>แผงเหตุขัดข้อง กด <b>ถังน้ำต่ำ</b> ถัง T-101 ลดเหลือราว 18 %</span></li>
<li><span>แผงรีจิสเตอร์ PLC แท็บ <b>สวิตช์</b> คลิกสวิตช์แถว 1 <b>ทำงานปั๊ม</b> ให้เป็น 1</span></li>
<li><span>ภายในราว 1 วินาที <b>ปั๊มเติมน้ำ P-2</b> เดิน 40 L/min ถัง T-101 ขึ้นจนปั๊มหยุดเองที่ราว 60 % (ราว 10 วินาทีที่ ×60)</span></li>
</ol>
<div class="see"><b>ผ่านเมื่อ</b> บอกได้ว่าทำไมปั๊มหยุดเองที่ 60 % ทั้งที่สวิตช์ทำงานปั๊มยังเป็น 1 (สวิตช์คือ "อนุญาตให้เดิน" ส่วน PLC ตัดสินเองจากค่าตั้ง 60 %)</div>
<div class="tip">ข้าม ถังน้ำต่ำ ไป ปั๊มจะไม่เดิน เพราะ PLC เติมเมื่อน้ำต่ำกว่า 58 % เท่านั้น</div>
</div>
</div>

---

## งานรวม: โปรแกรมเดียวกันบน Eva Kit

<div class="boardcheck" style="background:#fff3e0;border-left:6px solid #ef6c00;border-radius:6px;padding:.1em .5em;margin:.1em 0;font-size:.6em"><b>เช็กก่อนต่อ:</b> จอบอร์ด › BENTO Playground ยังมีโปรแกรมเก่า? ลบก่อน (ถังขยะ › Tap again)</div>

<div class="play">
<div>
<div class="shot"><img src="img/course/s00-to-eva.webp" alt="BENTO IDE ปุ่ม Welcome Connect Save Project Program to Device และจอจำลองของ PSoC Edge Eval Kit" style="max-height:390px"></div>
<div class="credit">ภาพจาก BENTO IDE · เลขในภาพตรงกับขั้นทางขวา · บนบอร์ดจริงจอเดียวกันขึ้นป้าย SIM</div>
</div>
<div>
<ol class="steps">
<li><span><b>Save Project</b> ก่อน · <b>Welcome</b> เลือก <b>PSoC Edge Eval Kit</b> · เสียบสาย · กด <b>Connect</b> (ขวาบน) เลือก <b>KitProg3</b></span></li>
<li><span>เปิดแท็บ <b>Python</b> ก่อน (ถ้าอยู่แท็บ Blocks จะขึ้น "No code to program") แล้วกด <b>Program to Device</b></span></li>
<li><span>ถ้าถาม "Replace ...?" แปลว่าบอร์ดมีโปรแกรมเดิมอยู่ กด <b>Replace</b> ไฟล์ของโปรแกรมเดิมจะถูกลบ · รอ <b>Upload Successful</b> แล้วกด <b>OK</b></span></li>
<li><span>รอประมาณ 40 วินาทีตอนบูตครั้งแรก ข้อความ <code>OPTIGA TIMEOUT</code> ไม่ใช่ error ของโปรแกรมคุณ</span></li>
<li><span>ดูปั๊มจำลองเปิดปิดเองระหว่าง 20 กับ 80</span></li>
</ol>
<div class="see"><b>ผ่านเมื่อ</b> อธิบายได้ว่าทำไมบอร์ดขึ้น SIM ทั้งที่ Emulator ขึ้น LIVE: <code>SCENE_IP</code> ว่าง IDE เติมค่าให้เฉพาะตอน Run on Emulator บอร์ดจริงจึงไม่รู้ว่า Scene อยู่ไหน</div>
<div class="tip">ให้บอร์ดจริงต่อ Scene ต้องแชร์ Scene ในเครือข่ายและจับคู่บอร์ด เราทำต้นคาบ 3</div>
</div>
</div>

---

## บอร์ดจริง Eva Kit: ของที่จะได้จับ อยู่ตรงไหน

<div class="fig"><img src="img/steps/s01/eva-kit-parts.svg" alt="PSoC Edge E8 Evaluation Kit: 1 ช่อง USB KitProg3 (J8) มุมซ้ายบน · 2 ลูกบิด POT · 3 ปุ่มสัมผัส CAPSENSE ใต้จอ · 4 ปุ่ม USER BTN1 (SW2) มุมซ้ายล่าง" style="display:block;width:100%;max-height:560px;object-fit:contain;margin:0 auto"></div>

---

## ความสามารถเพิ่มเติม: สำหรับคนที่เสร็จก่อนเพื่อน

<div class="quest"><b class="lv">เพิ่มเติม A</b> ทำกิจกรรมไหนเสร็จแล้ว กดชื่อหน้าในแถวของกิจกรรมนั้น ทำตามขั้นในหน้านั้นราว 3 นาที<br><b>ผ่านเมื่อ:</b> เห็นผลตรงกับช่อง <b>ควรเห็น</b> ของหน้านั้น</div>

<div style="font-size:.8em">

| ทำเสร็จแล้ว | ไปหน้าลองเล่น |
|---|---|
| เตรียมสนาม | [หน้า 20 Scene ของเราล็อกขั้นไหนแล้ว](#20), [หน้า 38 หาปุ่มจากงานที่ต้องทำ](#38) และ [หน้า 40 รอบเดียวครบสามโซน](#40) |
| กิจกรรม 1 วงจรแรก | [หน้า 24 วาดแผนผัง topic จากหน้าจอ Scene](#24) |
| กิจกรรม 2 เซนเซอร์เงียบ | [หน้า 27 ผู้รับไม่รู้ว่าผู้ส่งเงียบไป](#27) |
| กิจกรรม 3 บอร์ดสั่งปั๊มเอง | [หน้า 30 เปิดข้อความจริงหนึ่งแถว แล้วนับไบต์](#30) และ [หน้า 42 คำตอบที่หลอกตา](#42) |
| กิจกรรม 4 PLC ฟาร์มผัก | [หน้า 34 PLC ตัดสินใจเอง](#34) และ [หน้า 36 ยกค่าตั้งแล้วดูไฟ ถังสูง](#36) |

</div>

<div class="quest"><b class="lv">เพิ่มเติม B</b> ทำ <a href="#24">หน้า 24</a> ให้ครบขั้น 4 คือวาดแผนผัง topic ของ <b>ฟาร์มผัก</b> ต่อจากถังน้ำเล็ก<br><b>ผ่านเมื่อ:</b> ชี้บนแผนผังได้ว่าฟาร์มผักแบ่งเป็นส่วนใดบ้าง เช่น <code>farm/field</code> และ <code>farm/gh</code></div>

---

<!-- _class: sec -->

<div class="when">อ่านคู่กับกิจกรรม · ทุกเรื่องมีลองเล่นราว 3 นาที</div>

# พื้นฐาน 9 เรื่อง: ความรู้ที่อยู่เบื้องหลังกิจกรรม

<div class="anim-in" style="font-size:.78em">
<div style="display:grid;grid-template-columns:15em 1fr;gap:0;max-width:44em;border:1px solid rgba(255,255,255,.35);border-radius:8px;overflow:hidden"><div style="padding:.28em .7em;font-weight:700;background:rgba(255,255,255,.15)">ก่อนทำ</div><div style="padding:.28em .7em;font-weight:700;background:rgba(255,255,255,.15)">อ่านพื้นฐานที่</div><div style="padding:.28em .7em;border-top:1px solid rgba(255,255,255,.25)">เตรียมสนาม</div><div style="padding:.28em .7em;border-top:1px solid rgba(255,255,255,.25)">0 ล็อกหรือยัง · 6 ปุ่มของ Scene · 7 ปุ่มของ IDE</div><div style="padding:.28em .7em;border-top:1px solid rgba(255,255,255,.25)">กิจกรรม 1 วงจรแรก</div><div style="padding:.28em .7em;border-top:1px solid rgba(255,255,255,.25)">1 broker และ topic · 2 publish กับ subscribe</div><div style="padding:.28em .7em;border-top:1px solid rgba(255,255,255,.25)">กิจกรรม 2 เซนเซอร์เงียบ</div><div style="padding:.28em .7em;border-top:1px solid rgba(255,255,255,.25)">2 retained · 3 JSON</div><div style="padding:.28em .7em;border-top:1px solid rgba(255,255,255,.25)">กิจกรรม 3 บอร์ดสั่งปั๊มเอง</div><div style="padding:.28em .7em;border-top:1px solid rgba(255,255,255,.25)">3 JSON · 8 คำสั่งต้องตรวจผลได้</div><div style="padding:.28em .7em;border-top:1px solid rgba(255,255,255,.25)">กิจกรรม 4 PLC ฟาร์มผัก</div><div style="padding:.28em .7em;border-top:1px solid rgba(255,255,255,.25)">4 Modbus TCP · 5 รีจิสเตอร์สี่ชนิด</div></div>
<p>แต่ละเรื่องมีหน้าอธิบาย แล้วตามด้วยหน้า <b>ลองเล่น</b> บน Scene หรือ IDE ไม่ต้องใช้บอร์ด · ลองเล่นที่ยังไม่ได้ทำในคาบ ใช้เป็นความสามารถเพิ่มเติม หรือทำก่อนอัดคลิป · เลขพอร์ตในภาพเป็นของเครื่องที่ถ่าย ของเราจะต่างไป</p>
</div>

---

## บทเรียนที่ 0: ระบบที่ทำงานได้ ยังไม่ได้แปลว่าล็อกแล้ว

<div class="fig"><img src="img/guide/fnd_ladder_th.svg" alt="บันไดการป้องกันห้าขั้น แถว 0 คือสภาพที่ยังไม่ได้ตั้งรหัสลับของเจ้าของ" style="max-height:410px"></div>

ขั้น 0 คือไม่ถามตัวตน ไม่มีรหัสผ่าน ไม่เข้ารหัส · Scene ที่เพิ่งติดตั้งรับเฉพาะเครื่องนี้

<div class="credit">คู่มือ BENTO Scene บทเรียนที่ 0 ภาพที่ 2</div>

---

## ลองเล่น: Scene ของเราล็อกขั้นไหนแล้ว

<div class="play">
<div>
<div class="shot"><img src="img/course/s00-lock.webp" alt="ตั้งค่า › การเชื่อมต่อ › ความปลอดภัย" style="max-height:420px"></div>
<div class="credit">ภาพจาก BENTO Scene · คู่มือ BENTO Scene · เลขในภาพตรงกับขั้นทางขวา: ① กรอบสีเหลือง ② ปุ่มตั้งค่าขวาบน → การเชื่อมต่อ → ความปลอดภัย ③ แถวรับการเชื่อมต่อจาก · Modbus TCP · โหมด TLS</div>
</div>
<div>
<ol class="steps">
<li><span>อ่านกรอบ (เหลืองหรือเทา) บนแผง <b>ต่อบอร์ด</b> ซ้ายบน ก่อนเปิดตั้งค่า (ในภาพหน้าต่างตั้งค่าบังกรอบไว้บางส่วน)</span></li>
<li><span><b>ตั้งค่า</b> › <b>การเชื่อมต่อ</b> › <b>ความปลอดภัย</b></span></li>
<li><span>อ่านแถว รับการเชื่อมต่อจาก · โหมด TLS · Modbus TCP</span></li>
<li><span>เทียบกับบันได: ขั้นนี้พิสูจน์อะไร มีใน Scene แล้วหรือยัง</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> รับจากเครื่องนี้เท่านั้น (127.0.0.1) · TLS ยังปิด · Modbus ไม่ยืนยันตัวตน วันนี้ดูอย่างเดียว</div>
</div>
</div>

---

## พื้นฐานที่ 1: broker ถ่ายสำเนาให้ทุกเครื่องที่แจ้งรับ topic นั้นไว้

<div class="fig">
<svg viewBox="0 0 1100 380" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:400px" role="img" aria-label="Scene publish tiny/tank ไปที่โบรกเกอร์ โบรกเกอร์ถ่ายสำเนาให้เฉพาะผู้ที่ subscribe ตรง topic">
<defs><g id="s00-env"><rect x="-22" y="-15" width="44" height="30" rx="4" fill="#fff" stroke="#ef6c00" stroke-width="3"/><path d="M-22 -15 L0 3 L22 -15" fill="none" stroke="#ef6c00" stroke-width="3"/></g></defs>
<g fill="none" stroke-width="3" stroke-dasharray="7 6"><path d="M232 190 H438" stroke="#90a4ae"/><path d="M682 172 L818 70" stroke="#90a4ae"/><path d="M682 190 H818" stroke="#90a4ae"/><path d="M682 208 L818 310" stroke="#cfd8dc"/></g>
<rect x="20" y="128" width="210" height="124" rx="16" fill="#ede7f6" stroke="#5e35b1" stroke-width="4"/>
<g text-anchor="middle"><text x="125" y="168" font-size="21" font-weight="700" fill="#4527a0">BENTO Scene</text><text x="125" y="196" font-size="16" fill="#37474f">แทนถัง T-1</text><text x="125" y="222" font-size="15" fill="#37474f">publish ทุก 2 วินาที</text></g>
<text x="335" y="176" font-size="15" font-family="monospace" font-weight="700" fill="#e65100" text-anchor="middle">tiny/tank</text>
<rect x="440" y="110" width="240" height="160" rx="18" fill="#fff3e0" stroke="#ef6c00" stroke-width="4"/>
<g opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.35;0.36;0.46;1"/><rect x="433" y="103" width="254" height="174" rx="22" fill="none" stroke="#ef6c00" stroke-width="8"/></g>
<g text-anchor="middle"><text x="560" y="160" font-size="21" font-weight="700" fill="#e65100">โบรกเกอร์ MQTT</text><text x="560" y="190" font-size="16" fill="#37474f">ไม่รู้ว่าใครอยู่ที่ไหน</text><text x="560" y="216" font-size="16" fill="#37474f">ถ่ายสำเนาให้ทุกคน</text><text x="560" y="240" font-size="16" fill="#37474f">ที่แจ้งไว้ล่วงหน้า</text></g>
<g text-anchor="middle">
<rect x="820" y="22" width="265" height="98" rx="14" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/>
<g opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.75;0.76;0.96;1"/><rect x="820" y="22" width="265" height="98" rx="14" fill="#e8f5e9" stroke="#2e7d32" stroke-width="3"/><text x="952" y="108" font-size="15" font-weight="700" fill="#2e7d32">ได้รับแล้ว</text></g>
<text x="952" y="52" font-size="17" font-weight="700" fill="#e65100">บอร์ดของเรา</text>
<text x="952" y="80" font-size="14" font-family="monospace" fill="#37474f">subscribe tiny/tank</text>
<rect x="820" y="142" width="265" height="98" rx="14" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/>
<g opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.75;0.76;0.96;1"/><rect x="820" y="142" width="265" height="98" rx="14" fill="#e8f5e9" stroke="#2e7d32" stroke-width="3"/><text x="952" y="228" font-size="15" font-weight="700" fill="#2e7d32">ได้รับแล้ว # แทนทุกชั้นที่เหลือ</text></g>
<text x="952" y="172" font-size="17" font-weight="700" fill="#e65100">จอ reTerminal</text>
<text x="952" y="200" font-size="14" font-family="monospace" fill="#37474f">subscribe tiny/#</text>
<rect x="820" y="262" width="265" height="98" rx="14" fill="#eceff1" stroke="#b0bec5" stroke-width="3"/>
<text x="952" y="292" font-size="17" font-weight="700" fill="#607d8b">บอร์ดที่สะกดผิด</text>
<text x="952" y="318" font-size="14" font-family="monospace" fill="#607d8b">subscribe tiny/Tank</text>
<text x="952" y="344" font-size="14" fill="#78909c">ตัวพิมพ์ต่าง ไม่ได้อะไรเลย</text>
</g>
<g opacity="0"><use href="#s00-env"/><text y="-24" font-size="15" font-family="monospace" fill="#e65100" text-anchor="middle">{"level":47,"pump":0}</text><animateMotion dur="6s" repeatCount="indefinite" path="M232 190 H438" keyPoints="0;0;1;1" keyTimes="0;0.05;0.35;1" calcMode="linear"/><animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.04;0.05;0.35;0.37;1"/></g>
<g opacity="0"><use href="#s00-env"/><animateMotion dur="6s" repeatCount="indefinite" path="M682 172 L818 70" keyPoints="0;0;1;1" keyTimes="0;0.46;0.74;1" calcMode="linear"/><animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.45;0.46;0.74;0.76;1"/></g>
<g opacity="0"><use href="#s00-env"/><animateMotion dur="6s" repeatCount="indefinite" path="M682 190 H818" keyPoints="0;0;1;1" keyTimes="0;0.46;0.74;1" calcMode="linear"/><animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.45;0.46;0.74;0.76;1"/></g>
</svg>
</div>

topic คือที่อยู่บนซอง เขียนจากใหญ่ไปเล็ก · สะกดผิดตัวเดียว ข้อความไปที่อื่นโดยไม่มีอะไรเตือน

---

<!-- video:jTeJxQFD8Ak -->
## ดูวิดีโอ: What is MQTT | MQTT Essentials Part 1

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/jTeJxQFD8Ak" title="What is MQTT | MQTT Essentials Part 1" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>What is MQTT | MQTT Essentials Part 1</b><br>ช่อง HiveMQ · ราว 6 นาที<br><a href="https://www.youtube.com/watch?v=jTeJxQFD8Ak" target="_blank" rel="noopener">youtube.com/watch?v=jTeJxQFD8Ak</a></p>
<p><b>ดูอะไร:</b> ดูว่า broker นั่งอยู่ตรงกลาง แล้วผู้ส่งกับผู้รับไม่ต้องรู้จักกันเลย</p>
<p><b>ดูแล้วตอบ:</b> ถ้าบอร์ดของเราส่งค่าอุณหภูมิขึ้น broker แล้วมีสามแอปอยากอ่าน บอร์ดต้องส่งกี่ครั้ง เพราะอะไร</p>
</div>
</div>

---

<!-- /video:jTeJxQFD8Ak -->

## พื้นฐานที่ 1: อ่านชื่อ topic จากซ้ายไปขวา

<div class="cols">
<div class="c60">
<div class="fig"><img src="img/guide/fnd_topic_tree_th.svg" alt="แผนผัง topic ของถังน้ำเล็ก" style="max-height:440px"></div>
</div>
<div>
<ul class="anim-in" style="font-size:.86em">
<li>แบ่งชั้นด้วย <code>/</code> ซ้ายสุดกว้างที่สุด</li>
<li><code>tiny/Tank</code> กับ <code>tiny/tank</code> คนละ topic</li>
<li>พิมพ์เล็ก ตัวเลข ขีดล่าง ไม่เว้นวรรค</li>
<li>บอร์ดตัดชื่อที่ยาวเกิน 127 ไบต์</li>
<li><code>+</code> แทนหนึ่งชั้น <code>#</code> แทนทุกชั้นที่เหลือ ใช้ตอน subscribe เท่านั้น</li>
</ul>
<table style="font-size:.6em;margin-top:.4em;width:100%;table-layout:fixed">
<tr><th>subscribe</th><th>ได้รับ</th><th>ไม่ได้รับ</th></tr>
<tr><td><code>tiny/+</code></td><td><code>tiny/tank</code></td><td><code>tiny/vib/vb1</code></td></tr>
<tr><td><code>tiny/+/state</code></td><td><code>tiny/pump/state</code></td><td><code>tiny/pump/cmd</code></td></tr>
<tr><td><code>tiny/#</code></td><td>ทุกตัวใต้ <code>tiny/</code></td><td>topic ของ <code>farm/</code></td></tr>
</table>
</div>
</div>

<div class="credit">คู่มือ BENTO Scene พื้นฐานที่ 1 ภาพที่ 4</div>

---

## ลองเล่น: วาดแผนผัง topic จากหน้าจอ Scene

<div class="play">
<div>
<div class="shot"><img src="img/course/s00-topics.webp" alt="ที่ต่าง ๆ ที่บอกชื่อ topic: แผงต่อบอร์ด การ์ด และแผงข้อความ MQTT" style="max-height:420px"></div>
<div class="credit">ภาพจาก BENTO Scene · คู่มือ BENTO Scene · เลขในภาพตรงกับขั้นทางขวา: ① ระบบ ถังน้ำเล็ก · ×10 · แผงช่าง ② ปุ่มหยุด (สองขีด) ③ คอลัมน์หัวข้อ ④ เปลี่ยนระบบ</div>
</div>
<div>
<ol class="steps">
<li><span><b>ถังน้ำเล็ก</b> · เปิด <b>แผงช่าง</b> · กด <b>×10</b></span></li>
<li><span>รอ 30 วินาที กดปุ่มหยุด (สองขีด) ที่หัวแผง <b>ข้อความ MQTT</b></span></li>
<li><span>จดทุก topic ที่ไม่ซ้ำ วาดเป็นต้นไม้</span></li>
<li><span>กดหยุดอีกครั้ง <b>เปลี่ยนระบบ</b> เป็น <b>ฟาร์มผัก</b> แล้วทำซ้ำ</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ทุกชื่อขึ้นต้น <code>tiny/</code> · ฟาร์มผักแตกกิ่งยาวกว่า เช่น <code>farm/gh/light/gl1</code></div>
</div>
</div>

---

## พื้นฐานที่ 2: publish ส่งเข้า topic ส่วน subscribe ขอรับทุกข้อความของ topic

<div class="fig"><img src="img/guide/fnd_pubsub_th.svg" alt="ใครส่ง ใครรับ เมื่อบอร์ดสั่งเปิดปั๊ม ห้าขั้น" style="max-height:430px"></div>

ผู้ส่งไม่รู้ว่าใครรับ ผู้รับไม่รู้ว่าใครส่ง · ต่อโบรกเกอร์ใหม่เมื่อไร ต้อง subscribe ใหม่ทุกครั้ง

<div class="credit">คู่มือ BENTO Scene พื้นฐานที่ 2 ภาพที่ 5</div>

---

## พื้นฐานที่ 2: retained คือข้อความที่ปักหมุดไว้หนึ่งข้อความ

<div class="fig"><img src="img/guide/fnd_retained_th.svg" alt="บอร์ดที่เปิดเครื่องทีหลังได้ค่าล่าสุดทันที" style="max-height:400px"></div>

<div class="warn">ใช้ retained กับ<b>สถานะ</b>เท่านั้น ถ้า <code>{"on":1}</code> ที่ <code>tiny/pump/cmd</code> เป็น retained ปั๊มถูกสั่งเปิดทุกครั้งที่มีใครต่อใหม่</div>

<div class="credit">คู่มือ BENTO Scene พื้นฐานที่ 2 ภาพที่ 7</div>

---

## ลองเล่น: ผู้รับไม่รู้ว่าผู้ส่งเงียบไป

<div class="play">
<div>
<div class="shot"><div style="position:relative;width:fit-content;margin:0 auto"><img src="img/guide/bs_board.webp" alt="หน้าต่าง Scene ถังน้ำเล็ก: แผงข้อความ MQTT แถวเซนเซอร์หยุดส่ง และปุ่มรีเซ็ตระบบ" style="max-height:420px"><svg viewBox="0 0 2160 1848" preserveAspectRatio="none" aria-hidden="true" style="position:absolute;left:0;top:0;width:100%;height:100%;max-height:none;overflow:visible"><g fill="none" stroke="#1E78FF" stroke-width="3" stroke-linejoin="round"><rect vector-effect="non-scaling-stroke" x="31" y="1544" width="943" height="232" rx="14.9"/><rect vector-effect="non-scaling-stroke" x="1586" y="1620" width="522" height="60" rx="14.9"/><rect vector-effect="non-scaling-stroke" x="1848" y="1422" width="178" height="56" rx="14.9"/></g><g><circle fill="#1E78FF" cx="360" cy="1521" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="360" y="1532.8" font-size="33.5">1</text><circle fill="#1E78FF" cx="846" cy="1521" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="846" y="1532.8" font-size="33.5">3</text><circle fill="#1E78FF" cx="1562" cy="1651" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="1562" y="1662.8" font-size="33.5">2</text><circle fill="#1E78FF" cx="1822" cy="1450" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="1822" y="1461.8" font-size="33.5">4</text></g></svg></div></div>
<div class="credit">ภาพจาก BENTO Scene · คู่มือ BENTO Scene พื้นฐานที่ 2 ภาพที่ 6 · เลขในภาพตรงกับขั้นทางขวา: ① ③ แผงข้อความ MQTT ② เซนเซอร์หยุดส่ง ④ รีเซ็ตระบบ · ภาพถ่ายตอนบอร์ดอื่นสั่งปั๊มอยู่ การลองนี้ไม่ได้สั่งปั๊ม</div>
</div>
<div>
<ol class="steps">
<li><span>ถังน้ำเล็กที่ ×10 · ดูแถว <code>tiny/tank</code> เพิ่มทุก 2 วินาที</span></li>
<li><span>แผง <b>เหตุขัดข้อง</b> แถว <b>เซนเซอร์หยุดส่ง</b> เปลี่ยน <code>sim</code> เป็น <b>ถังน้ำ</b> (ชิป <b>เซนเซอร์ระดับน้ำค้าง</b> ต้องไม่ติด) กด <b>หยุดส่งข้อมูล</b> (กดแล้วปุ่มเดียวกันเปลี่ยนเป็น <b>ส่งข้อมูลต่อ</b> อย่างในภาพ)</span></li>
<li><span>นับ 20 วินาที: <code>tiny/tank</code> ไม่มา แต่ <code>tiny/vib/vb1</code> ยังมา</span></li>
<li><span>เหตุนี้ไม่หยุดเอง กด <b>ส่งข้อมูลต่อ</b> หรือ <b>รีเซ็ตระบบ</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ไม่มีใครแจ้งใคร ผู้รับได้แค่ความเงียบ โปรแกรมบอร์ดจึงต้องจับเวลาเอง</div>
</div>
</div>

---

## พื้นฐานที่ 3 JSON: topic บอกว่าเรื่องอะไร ตัวข้อความบอกค่า

<div class="fig"><img src="img/guide/fnd_json_tank_th.svg" alt="ส่วนประกอบของข้อความ tiny/tank: วงเล็บปีกกา คีย์ และค่า" style="max-height:380px"></div>

คีย์ต้องอยู่ในเครื่องหมายคำพูดเสมอ และถ้าสะกดคีย์ผิดจะไม่มีใครเตือน · Eva Kit รับข้อความยาวสุด 512 ไบต์ อักษรไทยใช้ตัวละ 3 ไบต์

<div class="credit">คู่มือ BENTO Scene พื้นฐานที่ 3 ภาพที่ 8</div>

---

<!-- video:cj3h3Fb10QY -->
## ดูวิดีโอ: What is JSON? (Explained in 5 minutes)

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/cj3h3Fb10QY" title="What is JSON? (Explained in 5 minutes)" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>What is JSON? (Explained in 5 minutes)</b><br>ช่อง Hostinger Academy · ราว 6 นาที<br><a href="https://www.youtube.com/watch?v=cj3h3Fb10QY" target="_blank" rel="noopener">youtube.com/watch?v=cj3h3Fb10QY</a></p>
<p><b>ดูอะไร:</b> ดูว่า JSON คือคู่ชื่อกับค่า ที่ทั้งคนและโปรแกรมอ่านได้</p>
<p><b>ดูแล้วตอบ:</b> ลองเขียนข้อความ JSON หนึ่งก้อนที่บอกชื่ออุปกรณ์ ค่าที่วัด และหน่วย ให้คนอื่นอ่านแล้วเข้าใจทันที</p>
</div>
</div>

---

<!-- /video:cj3h3Fb10QY -->

## ลองเล่น: เปิดข้อความจริงหนึ่งแถว แล้วนับไบต์

<div class="play">
<div>
<div class="shot"><img src="img/course/s00-bytes.webp" alt="เปิดข้อความ tiny/tank หนึ่งข้อความ" style="max-height:420px"></div>
<div class="credit">ภาพจาก BENTO Scene · คู่มือ BENTO Scene · เลขในภาพตรงกับขั้นทางขวา: ① แถว tiny/tank บนสุด ② ค่าในหน้าต่างเทียบกับการ์ดถัง T-1 ③ นับตัวอักษรของข้อความ ④ ปิดหน้าต่าง (หรือกด Esc)</div>
</div>
<div>
<ol class="steps">
<li><span>คลิกแถว <code>tiny/tank</code> บนสุดในแผงข้อความ MQTT</span></li>
<li><span>อ่าน <code>level</code> กับ <code>pump</code> เทียบกับการ์ด <b>ถังน้ำ T-1</b> (เลขอาจต่างกันเล็กน้อย การ์ดเปลี่ยนทุก 2 วินาที)</span></li>
<li><span>นับตัวอักษรรวมวงเล็บ เครื่องหมายคำพูด จุลภาค (ตัวละ 1 ไบต์)</span></li>
<li><span>กด Esc แล้วแปล <code>{"level":15,"pump":1}</code></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ระดับน้ำสองหลักได้ 21 ไบต์ · <code>{"level":15,"pump":1}</code> คือน้ำเหลือ 15 % และปั๊มกำลังเดิน</div>
</div>
</div>

---

## พื้นฐานที่ 4 Modbus TCP: ถามหนึ่งครั้ง ตอบหนึ่งครั้ง

<div class="fig">
<svg viewBox="0 0 1100 390" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:400px" role="img" aria-label="บอร์ดถาม PLC ด้วย FC4 อ่าน Input 3 ได้ 599 แล้วสั่ง FC5 เปิด Coil 1 PLC ตอบว่าทำแล้ว">
<defs><g id="s00-q1"><rect x="-130" y="-18" width="260" height="36" rx="8" fill="#1e88e5"/><text y="6" font-size="16" font-weight="700" fill="#fff" text-anchor="middle">FC4 · Input 3 · 1 ช่อง</text></g><g id="s00-a1"><rect x="-37" y="-18" width="73" height="36" rx="8" fill="#ef6c00"/><text y="6" font-size="16" font-weight="700" fill="#fff" text-anchor="middle">[599]</text></g><g id="s00-q2"><rect x="-114" y="-18" width="227" height="36" rx="8" fill="#1e88e5"/><text y="6" font-size="16" font-weight="700" fill="#fff" text-anchor="middle">FC5 · Coil 1 = เปิด</text></g><g id="s00-a2"><rect x="-42" y="-18" width="84" height="36" rx="8" fill="#ef6c00"/><text y="6" font-size="16" font-weight="700" fill="#fff" text-anchor="middle">ทำแล้ว</text></g></defs>
<rect x="20" y="100" width="270" height="190" rx="16" fill="#e3f2fd" stroke="#1e88e5" stroke-width="4"/>
<g text-anchor="middle"><text x="155" y="142" font-size="22" font-weight="700" fill="#1565c0">บอร์ดของเรา</text><text x="155" y="168" font-size="16" fill="#37474f">client ผู้ถาม</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.41;0.42;0.96;1"/><text x="155" y="214" font-size="19" font-weight="700" fill="#2e7d32" text-anchor="middle">599 ÷ 10 = 59.9 %</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.86;0.87;0.97;1"/><text x="155" y="252" font-size="17" font-weight="700" fill="#2e7d32" text-anchor="middle">Coil 1 เปิดแล้ว</text></g>
<path d="M292 160 H758" stroke="#90a4ae" stroke-width="3" stroke-dasharray="8 6" fill="none"/>
<path d="M758 236 H292" stroke="#90a4ae" stroke-width="3" stroke-dasharray="8 6" fill="none"/>
<text x="525" y="120" font-size="15" fill="#37474f" text-anchor="middle">คำขอ: Unit ID · รหัสฟังก์ชัน · ที่อยู่ · จำนวนช่อง</text>
<text x="525" y="282" font-size="15" fill="#37474f" text-anchor="middle">คำตอบ: ค่าที่ขอ หรือ exception</text>
<rect x="760" y="40" width="320" height="300" rx="16" fill="#fff3e0" stroke="#ef6c00" stroke-width="4"/>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.19;0.2;0.28;1"/><rect x="753" y="33" width="334" height="314" rx="20" fill="none" stroke="#ef6c00" stroke-width="8"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.65;0.66;0.74;1"/><rect x="753" y="33" width="334" height="314" rx="20" fill="none" stroke="#ef6c00" stroke-width="8"/></g>
<g text-anchor="middle"><text x="920" y="80" font-size="22" font-weight="700" fill="#e65100">PLC ใน Scene</text><text x="920" y="106" font-size="16" fill="#37474f">server ผู้ตอบ · Unit ID 1</text></g>
<rect x="785" y="128" width="270" height="44" rx="8" fill="#fff" stroke="#ffcc80" stroke-width="2"/>
<text x="800" y="157" font-size="16" fill="#37474f">Input 3 <tspan font-family="monospace">tank_level</tspan></text>
<text x="1040" y="157" font-size="18" font-weight="700" fill="#e65100" text-anchor="end">599</text>
<rect x="785" y="186" width="270" height="44" rx="8" fill="#fff" stroke="#ffcc80" stroke-width="2"/>
<text x="800" y="215" font-size="16" fill="#37474f">Coil 1 <tspan font-family="monospace">pump_run</tspan></text>
<g><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="1;1;0;0" keyTimes="0;0.66;0.67;1"/><text x="1040" y="216" font-size="18" font-weight="700" fill="#607d8b" text-anchor="end">0</text></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.66;0.67;1"/><text x="1040" y="216" font-size="18" font-weight="700" fill="#2e7d32" text-anchor="end">1</text></g>
<text x="920" y="268" font-size="14" fill="#795548" text-anchor="middle">ตัดสินใจเองวนเป็นรอบ</text>
<text x="920" y="290" font-size="14" fill="#795548" text-anchor="middle">บอร์ดตั้งค่าและเฝ้าดู</text>
<g opacity="0"><use href="#s00-q1"/><animateMotion dur="10s" repeatCount="indefinite" path="M400 160 H650" keyPoints="0;0;1;1" keyTimes="0;0.04;0.2;1" calcMode="linear"/><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.03;0.04;0.2;0.22;1"/></g>
<g opacity="0"><use href="#s00-a1"/><animateMotion dur="10s" repeatCount="indefinite" path="M650 236 H400" keyPoints="0;0;1;1" keyTimes="0;0.28;0.42;1" calcMode="linear"/><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.27;0.28;0.42;0.44;1"/></g>
<g opacity="0"><use href="#s00-q2"/><animateMotion dur="10s" repeatCount="indefinite" path="M400 160 H650" keyPoints="0;0;1;1" keyTimes="0;0.5;0.66;1" calcMode="linear"/><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.49;0.5;0.66;0.68;1"/></g>
<g opacity="0"><use href="#s00-a2"/><animateMotion dur="10s" repeatCount="indefinite" path="M650 236 H400" keyPoints="0;0;1;1" keyTimes="0;0.74;0.86;1" calcMode="linear"/><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.73;0.74;0.86;0.88;1"/></g>
</svg>
</div>

PLC ไม่เคยโทรหาใครก่อน · Modbus TCP ไม่ถามว่าใครโทรมา ใครรู้ที่อยู่ก็สั่งได้

---

<!-- video:ReTtgzN-Dmc -->
## ดูวิดีโอ: What is a PLC? (90 sec)

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/ReTtgzN-Dmc" title="What is a PLC? (90 sec)" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>What is a PLC? (90 sec)</b><br>ช่อง RealPars · ราว 2 นาที<br><a href="https://www.youtube.com/watch?v=ReTtgzN-Dmc" target="_blank" rel="noopener">youtube.com/watch?v=ReTtgzN-Dmc</a></p>
<p><b>ดูอะไร:</b> สังเกตวงจร อ่านอินพุต คิด สั่งเอาต์พุต ที่ PLC ทำซ้ำไม่หยุด</p>
<p><b>ดูแล้วตอบ:</b> PLC ในหน้างานของเราทำหน้าที่อะไร และทำไมโรงงานยังไว้ใจ PLC มากกว่าบอร์ดทดลอง</p>
</div>
</div>

---

<!-- /video:ReTtgzN-Dmc -->

## พื้นฐานที่ 4: คำขอบอกสี่อย่าง PLC ของ Scene ตอบเจ็ดรหัส

<div class="cols">
<div class="c55">
<div class="fig"><img src="img/guide/fnd_modbus_th.svg" alt="บอร์ดอ่านระดับน้ำจาก PLC หนึ่งครั้ง" style="max-height:330px"></div>
</div>
<div>

| รหัส | ทำอะไร |
|---|---|
| FC1 · FC2 | อ่าน Coil · อ่าน Discrete input |
| FC3 · FC4 | อ่าน Holding · อ่าน Input register |
| FC5 · FC6 | เขียน Coil · เขียน Holding หนึ่งช่อง |
| FC16 | เขียน Holding หลายช่องติดกัน |

<div class="tip">โมดูล <code>modbus</code> มีบนทุกบอร์ด รวม Eva Kit (เป็นผู้ถามอย่างเดียว) ในคอร์สนี้ให้ reTerminal เป็นผู้ถาม PLC · BENTO Emulator เมื่อเลือก Eva Kit ยังไม่มีโมดูลนี้</div>

</div>
</div>

<div class="credit">คู่มือ BENTO Scene พื้นฐานที่ 4 ภาพที่ 11</div>

---

## ลองเล่น: PLC ตัดสินใจเอง

<div class="play">
<div>
<div class="shot"><img src="img/course/s00-plc.webp" alt="ฟาร์มผัก: สิ่งที่เกี่ยวกับ PLC บนหน้าจอ" style="max-height:420px"></div>
<div class="credit">ภาพจาก BENTO Scene · คู่มือ BENTO Scene · เลขในภาพตรงกับขั้นทางขวา: ① เปลี่ยนระบบ · ×60 · แผงช่าง ② ถังน้ำต่ำ ③ แท็บสวิตช์ ④ การ์ดปั๊มเติมน้ำ P-2 กับถัง T-101</div>
</div>
<div>
<p style="font-size:.75em;margin:0 0 .3em">ต้องเปิดเซิร์ฟเวอร์ Modbus ของฟาร์มผักก่อน (กิจกรรม 4 หน้า 1/2) ไม่อย่างนั้นแผงรีจิสเตอร์ว่าง · บนจอเป็นชื่อไทย เช่น Coil 1 <code>pump_run</code> คือแถว 1 ทำงานปั๊ม</p>
<ol class="steps">
<li><span><b>เปลี่ยนระบบ</b> → <b>ฟาร์มผัก</b> · กด <b>×60</b> · เปิด <b>แผงช่าง</b></span></li>
<li><span>แผงเหตุขัดข้อง กด <b>ถังน้ำต่ำ</b> ถัง T-101 ลดเหลือราว 18 %</span></li>
<li><span>แผง <b>รีจิสเตอร์ PLC</b> แท็บ <b>สวิตช์</b> คลิกสวิตช์แถว 1 <b>ทำงานปั๊ม</b> (<code>pump_run</code>)</span></li>
<li><span>ดูปั๊มเติมน้ำ P-2 เดิน แล้วหยุดเองที่ 60 %</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> Coil 1 คือการอนุญาต ไม่ใช่คำสั่งให้เดินตลอด PLC หยุดเองเมื่อถึงค่าตั้ง <b>Level sp</b> (<code>level_sp</code>) 600 = 60.0 %</div>
</div>
</div>

---

## พื้นฐานที่ 5: รีจิสเตอร์สี่ชนิด แยกตารางกัน และเริ่มนับจาก 0

<div class="fig"><img src="img/guide/fnd_registers_th.svg" alt="แผนที่รีจิสเตอร์ของ PLC ในฟาร์มผัก ตัวหนาคือช่องที่ฟาร์มผักใช้" style="max-height:420px"></div>

เทียบง่ายๆ Coil คือสวิตช์ Discrete คือไฟสถานะ Input คือหน้าปัด Holding คือปุ่มหมุนตั้งค่า · <code>tank_level</code> (บนจอชื่อ ระดับถัง) 599 คือ 59.9 %

<div class="credit">คู่มือ BENTO Scene พื้นฐานที่ 5 ภาพที่ 13</div>

---

## ลองเล่น: ยกค่าตั้งแล้วดูไฟ ถังสูง

<div class="play">
<div>
<div class="shot"><img src="img/course/s00-setpoint.webp" alt="แผงรีจิสเตอร์ PLC ของฟาร์มผัก แท็บค่าตั้ง ดับเบิลคลิกเลข 600 ของแถว ค่าที่ตั้งระดับ แล้วกลายเป็นช่องพิมพ์" style="max-height:420px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.9.4 ขณะดับเบิลคลิกเลข 600 · ① แท็บสวิตช์ ② แท็บค่าตั้งและช่องพิมพ์ของ ค่าที่ตั้งระดับ ③ แท็บสถานะ</div>
</div>
<div>
<p style="font-size:.75em;margin:0 0 .3em">ต้องเปิดเซิร์ฟเวอร์ Modbus ของฟาร์มผักก่อน (กิจกรรม 4 หน้า 1/2) ไม่อย่างนั้นแผงรีจิสเตอร์ว่าง · บนจอเป็นชื่อไทย เช่น Coil 1 <code>pump_run</code> คือแถว 1 ทำงานปั๊ม</p>
<ol class="steps">
<li><span>แท็บ <b>สวิตช์</b> ดูว่าแถว 1 <b>ทำงานปั๊ม</b> เป็น 1 (ถ้ายังเป็น 0 คลิกสวิตช์)</span></li>
<li><span>แท็บ <b>ค่าตั้ง</b> ดับเบิลคลิกเลข 600 ของแถว 1 <b>ค่าที่ตั้งระดับ</b> (<code>Level sp</code>) พิมพ์ 950 แล้วกด <b>Enter</b> (คลิกที่อื่นแทน Enter ค่าไม่บันทึก)</span></li>
<li><span>แท็บ <b>สถานะ</b> รอแถว 2 <b>ถังสูง</b> เป็น 1 (น้ำถึง 90 %) แล้วลองคลิกสวิตช์ของมัน</span></li>
<li><span>คืนค่า <b>ค่าที่ตั้งระดับ</b> เป็น 600 และแถว <b>ทำงานปั๊ม</b> เป็น 0 เอง</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ค่าตั้งเปลี่ยนพฤติกรรม PLC ทันที · Discrete มาจากระบบ แก้จากแผงไม่ได้ · รีเซ็ตระบบไม่คืนค่ารีจิสเตอร์</div>
</div>
</div>

---

## พื้นฐานที่ 6: ปุ่มเกือบทุกปุ่มกดลองได้ ยกเว้นสามอย่าง

<div class="shot"><div style="position:relative;width:fit-content;margin:0 auto 1.1em"><img src="img/guide/bs_board_b35.webp" alt="แถวใต้แถบบน ปุ่มดูภาพอยู่ครบในแถว" style="max-height:150px"><svg viewBox="0 0 1200 96" preserveAspectRatio="none" aria-hidden="true" style="position:absolute;left:0;top:0;width:100%;height:100%;max-height:none;overflow:visible"><g fill="none" stroke="#1E78FF" stroke-width="2" stroke-linejoin="round"><rect vector-effect="non-scaling-stroke" x="16" y="57" width="53" height="27" rx="8"/><rect vector-effect="non-scaling-stroke" x="74" y="57" width="39" height="27" rx="8"/><rect vector-effect="non-scaling-stroke" x="125" y="57" width="105" height="27" rx="8"/><rect vector-effect="non-scaling-stroke" x="650" y="57" width="21" height="27" rx="8"/><rect vector-effect="non-scaling-stroke" x="680" y="57" width="21" height="27" rx="8"/><rect vector-effect="non-scaling-stroke" x="710" y="57" width="21" height="27" rx="8"/><rect vector-effect="non-scaling-stroke" x="741" y="57" width="21" height="27" rx="8"/><rect vector-effect="non-scaling-stroke" x="770" y="57" width="32" height="27" rx="8"/><rect vector-effect="non-scaling-stroke" x="805" y="57" width="32" height="27" rx="8"/><rect vector-effect="non-scaling-stroke" x="842" y="57" width="120" height="27" rx="8"/></g><g><circle fill="#1E78FF" cx="42.5" cy="98" r="13"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="42.5" y="104" font-size="17">1</text><circle fill="#1E78FF" cx="93.5" cy="98" r="13"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="93.5" y="104" font-size="17">2</text><circle fill="#1E78FF" cx="177.5" cy="98" r="13"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="177.5" y="104" font-size="17">3</text><circle fill="#1E78FF" cx="660.5" cy="98" r="13"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="660.5" y="104" font-size="17">4</text><circle fill="#1E78FF" cx="690.5" cy="98" r="13"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="690.5" y="104" font-size="17">5</text><circle fill="#1E78FF" cx="720.5" cy="98" r="13"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="720.5" y="104" font-size="17">6</text><circle fill="#1E78FF" cx="751.5" cy="98" r="13"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="751.5" y="104" font-size="17">7</text><circle fill="#1E78FF" cx="786" cy="98" r="13"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="786" y="104" font-size="17">8</text><circle fill="#1E78FF" cx="821" cy="98" r="13"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="821" y="104" font-size="17">9</text><circle fill="#1E78FF" cx="902" cy="98" r="13"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="902" y="104" font-size="17">10</text></g></svg></div></div>

<div class="cols" style="margin-top:.4em">
<div style="font-size:.7em;line-height:1.5">

① MQTT (โบรกเกอร์) ② PLC ③ ปกติทั้งหมด (ความน่าเชื่อถืออุปกรณ์) ④ ซูมออก ⑤ ซูมเข้า ⑥ หมุนซ้าย Q ⑦ หมุนขวา E ⑧ มุมเริ่มต้น ⑨ ดูทั้งระบบ ⑩ ป้าย: ปุ่มไอคอน 3 ปุ่ม = แสดง เฉพาะค่า ซ่อน (แป้น L)

</div>
<div class="c45">
<div class="warn"><b>กดแล้วมีผลจริง</b> ① บันทึกหน้าตั้งค่าเครือข่าย บอร์ดหลุด ② ปิดแท็บ ระบบหยุด ③ รีเซ็ตระบบ ไม่คืนค่ารีจิสเตอร์</div>
</div>
</div>

<div style="margin-top:.6em;font-size:.82em"><b>แป้นลัดที่ใช้บ่อย</b> &nbsp; <span class="kbd">L</span> ป้าย &nbsp; <span class="kbd">Q</span> <span class="kbd">E</span> หมุนภาพ &nbsp; <span class="kbd">B</span> โหมดสร้าง &nbsp; <span class="kbd">Ctrl+1</span> <span class="kbd">Ctrl+2</span> <span class="kbd">Ctrl+3</span> พับแผงซ้าย ล่าง ขวา (Mac: <span class="kbd">Cmd+1</span> <span class="kbd">Cmd+2</span> <span class="kbd">Cmd+3</span> ซ้าย ล่าง ขวา) &nbsp; <span class="kbd">Esc</span> ปิดกล่อง</div>

<div class="credit">ภาพจาก BENTO Scene · คู่มือ BENTO Scene พื้นฐานที่ 6 ภาพที่ 14</div>

---

## ลองเล่น: หาปุ่มจากงานที่ต้องทำ โดยไม่ดูตาราง

<div class="play">
<div>
<div class="shot"><img src="img/course/s00-buttons.webp" alt="หน้าต่าง BENTO Scene ถังน้ำเล็กเมื่อเปิดแผงช่าง" style="max-height:420px"></div>
<div class="credit">ภาพจาก BENTO Scene · คู่มือ BENTO Scene · เลขในภาพตรงกับขั้นทางขวา: ① ป้าย แสดง · เฉพาะค่า · ซ่อน ② หมุนภาพ · มุมเริ่มต้น ③ ปุ่มหยุดกับแถว tiny/tank ④ ปุ่มพับแผง (หรือแป้นลัด) ⑤ ปั๊มค้าง กับ รีเซ็ตระบบ</div>
</div>
<div>
<ol class="steps">
<li><span>ให้การ์ดเหลือแค่ตัวเลข</span></li>
<li><span>หมุนภาพไปมุมที่ 3 แล้วกลับมุมเริ่มต้น</span></li>
<li><span>หยุดรายการข้อความ แล้วเปิด <code>tiny/tank</code> หนึ่งแถว</span></li>
<li><span>พับแผงทั้งสามด้วยแป้นลัด แล้วกางกลับ</span></li>
<li><span>เล่น <b>ปั๊มค้าง ไม่ยอมเดิน</b> แล้ว <b>รีเซ็ตระบบ</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> แป้น L · แป้น E สองครั้ง · ปุ่มสองขีด · Ctrl+1 Ctrl+2 Ctrl+3 (Mac: Cmd+1 Cmd+2 Cmd+3) · ปุ่มเหตุเปลี่ยนสีแล้วกลับปกติ</div>
</div>
</div>

---

## พื้นฐานที่ 7 BENTO IDE คือโต๊ะช่างสามโซน: เขียน ลอง และติดตั้ง

<div class="shot"><div style="position:relative;width:fit-content;margin:0 auto"><img src="img/guide/ide_export_ide_th_03_editor_main_py.webp" alt="BENTO IDE: แถบบน ตัวแก้โค้ด และ Terminal" style="max-height:400px"><svg viewBox="0 0 1600 1000" preserveAspectRatio="none" aria-hidden="true" style="position:absolute;left:0;top:0;width:100%;height:100%;max-height:none;overflow:visible"><g fill="none" stroke="#1E78FF" stroke-width="3" stroke-linejoin="round"><rect vector-effect="non-scaling-stroke" x="541" y="5" width="312" height="44" rx="13.8"/><rect vector-effect="non-scaling-stroke" x="1071" y="9" width="92" height="36" rx="13.8"/><rect vector-effect="non-scaling-stroke" x="1359" y="5" width="234" height="44" rx="13.8"/><rect vector-effect="non-scaling-stroke" x="1085" y="91" width="200" height="40" rx="13.8"/><rect vector-effect="non-scaling-stroke" x="2" y="752" width="1596" height="219" rx="13.8"/></g><g><circle fill="#1E78FF" cx="619.0" cy="82.3" r="23.0"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="619.0" y="93.3" font-size="31.0">1</text><circle fill="#1E78FF" cx="1047.4" cy="68.6" r="23.0"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="1047.4" y="79.5" font-size="31.0">2</text><circle fill="#1E78FF" cx="1417.5" cy="82.3" r="23.0"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="1417.5" y="93.3" font-size="31.0">3</text><circle fill="#1E78FF" cx="1308.6" cy="154.6" r="23.0"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="1308.6" y="165.5" font-size="31.0">4</text><circle fill="#1E78FF" cx="401.0" cy="718.7" r="23.0"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="401.0" y="729.6" font-size="31.0">5</text></g></svg></div></div>

<div style="font-size:.72em">① Flow Blocks Python C ② Welcome เลือกบอร์ดก่อน ③ Connect ④ Compile · Run on Emulator ⑤ TERMINAL · โค้ดชุดเดียวกันทั้งสามโซน</div>

<div class="credit">ภาพจาก BENTO IDE · คู่มือ BENTO Scene พื้นฐานที่ 7 ภาพที่ 15</div>

---

## ลองเล่น: รอบเดียวครบสามโซน (ไม่ต้องมีบอร์ด ไม่ต้องเปิด Scene)

<div class="play">
<div>
<div class="shot"><img src="img/course/s00-ide-zones.webp" alt="BENTO IDE ขณะรัน tiny-tank บน Emulator ปุ่ม Welcome Examples Compile Run on Emulator Stop และ Save Project" style="max-height:400px"></div>
<div class="credit">ภาพจาก BENTO IDE · เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<ol class="steps">
<li><span><b>Welcome</b> เลือก <b>PSoC Edge Eval Kit</b> (ยังไม่ต้องเสียบบอร์ด)</span></li>
<li><span><b>เลือกบอร์ดในหน้า Welcome ก่อน</b> แล้ว<b>Examples</b> ค้น <a href="https://ide.bentoedge.com/?example=tiny-tank" target="_blank"><code>tiny-tank</code></a> แล้วกด <b>Open in Python</b> (ถ้าถามแทนที่โค้ด กดปุ่มม่วง <b>เปิด …</b>)</span></li>
<li><span><b>Compile</b> แล้ว <b>Run on Emulator</b> (Ctrl+Enter)</span></li>
<li><span><b>Stop</b> แล้ว <b>Save Project</b> ได้ .zip</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> คอมไพล์ผ่านพร้อมขนาดเป็นไบต์ · จอขึ้นป้าย SIM · Terminal ขึ้น <code>จับคู่ BENTO IDE หรือวาง 5 บรรทัด · Pair or paste 5</code> ถูกแล้ว ยังไม่ได้ต่อ Scene</div>
</div>
</div>

---

## พื้นฐานที่ 8: คำสั่งที่ไม่มีคำตอบ คือคำสั่งที่ยังไม่สำเร็จ

<div class="fig"><img src="img/guide/fnd_cmd_ack_tank_th.svg" alt="สามขั้นของคำสั่งที่ตรวจผลได้: ส่งคำสั่ง รอคำตอบ ดูผลจริง" style="max-height:340px"></div>

<div class="cols">
<div><div class="warn">คำสั่ง<b>ห้าม</b>เป็น retained</div></div>
<div><div class="think">บอร์ดเป็นชั้นป้องกันที่<b>สอง</b> ปุ่มหยุดฉุกเฉินต้องทำงานได้โดยไม่มีบอร์ด</div></div>
</div>

<div class="credit">คู่มือ BENTO Scene พื้นฐานที่ 8 ภาพที่ 18</div>

---

## ลองเล่น คำตอบที่หลอกตา: ปั๊มตอบว่าเปิด แต่ระดับน้ำลดลง

<div class="play">
<div>
<div class="shot"><img src="img/course/s00-trick.webp" alt="กรอบสีเหลืองบอกว่าตอนนี้ใครเชื่อมต่อได้ และเข้ารหัสหรือไม่" style="max-height:420px"></div>
<div class="credit">ภาพจาก BENTO Scene · คู่มือ BENTO Scene · เลขในภาพตรงกับขั้นทางขวา: ① กรอบสีเหลือง ② ปั๊มค้าง ไม่ยอมเดิน ③ แผงข้อความ MQTT ④ รีเซ็ตระบบ</div>
</div>
<div>
<ol class="steps">
<li><span>ถังน้ำเล็กที่ ×10 · เปิด <b>แผงช่าง</b> · อ่านกรอบบนแผง <b>ต่อบอร์ด</b></span></li>
<li><span>กด <b>ปั๊มค้าง ไม่ยอมเดิน</b></span></li>
<li><span>ดู <code>tiny/pump/state</code> และ <code>level</code> ใน <code>tiny/tank</code> (แถว state ขึ้นเมื่อบอร์ดสั่งปั๊ม ภาพนี้ถ่ายตอนไม่มีบอร์ด จึงยังไม่มี)</span></li>
<li><span>กด <b>รีเซ็ตระบบ</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ถ้าบอร์ดสั่งเปิดไว้ คำตอบยังเป็น <code>{"on":1}</code> แต่ <code>level</code> ลดลง โปรแกรมที่ดูผลจริงเท่านั้นที่เตือนได้</div>
</div>
</div>

---

## เรื่องไหนลงลึกต่อในคาบไหน

<div class="cards anim-in">
<div class="card" style="background:#546e7a"><b>คาบ 2 · คาบ 4</b>7 ปุ่มของ BENTO IDE<br>Program to Device ครั้งแรก · HMI Studio</div>
<div class="card" style="background:#ef6c00"><b>คาบ 3 · 5 · 6</b>1 topic · 2 publish/subscribe · 3 JSON (คาบ 3)<br>8 คำสั่งที่ตรวจผลได้ (คาบ 5) · MQTTs (คาบ 6)</div>
<div class="card" style="background:#124e78"><b>คาบ 8–9</b>4 PLC และ Modbus TCP<br>5 รีจิสเตอร์สี่ชนิด บน reTerminal</div>
<div class="card" style="background:#5e35b1"><b>คาบ 3</b>0 บทเรียนที่ 0<br>6 ปุ่มและแผงของ Scene · จับคู่บอร์ด</div>
</div>

<div class="timeline" style="margin-top:1em">
<div style="flex:1;background:#2e7d32"><b>คาบ 1</b>ภาพใหญ่ เก้าเรื่อง</div>
<div style="flex:1;background:#546e7a"><b>คาบ 2</b>ปุ่ม IDE จริง</div>
<div style="flex:1;background:#5e35b1"><b>คาบ 3</b>จับคู่ + MQTT</div>
<div style="flex:1;background:#546e7a"><b>คาบ 4</b>HMI Studio</div>
<div style="flex:1;background:#ef6c00"><b>คาบ 6</b>MQTTs</div>
<div style="flex:1;background:#124e78"><b>คาบ 8–9</b>Modbus TCP</div>
</div>

<div class="goal">เจอคำไหนในคาบหน้าแล้วนึกไม่ออก กลับมาเปิดหน้า "ภาพใหญ่ในภาพเดียว" ของคาบนี้ได้เสมอ</div>

<div class="credit">ทุกคาบใช้คำชุดนี้</div>

---

## ทบทวนตัวเอง 9 ข้อ (เฉลยท้ายใบงาน)

<div class="tiles anim-in" style="grid-template-columns:repeat(3,1fr)">
<div class="tile"><b class="t">0 · Scene ใหม่</b>รับการเชื่อมต่อจากใคร กรอบไหนบอก</div>
<div class="tile"><b class="t">1 · tiny/Tank</b>ต่อได้ แต่ทำไมไม่ได้ข้อความเลย</div>
<div class="tile"><b class="t">2 · ต่อใหม่</b>ทำไมต้อง subscribe ใหม่ทุกครั้ง</div>
<div class="tile"><b class="t">3 · JSON</b><code>{"level":15,"pump":1}</code> แปลว่า? ยาวกี่ไบต์</div>
<div class="tile"><b class="t">4 · PLC</b>Coil 1 เปิดอยู่ ทำไมปั๊มหยุดเอง</div>
<div class="tile"><b class="t">5 · รีจิสเตอร์</b>อ่านได้ 599 จอแสดงเท่าไร ใช้ FC ไหน</div>
<div class="tile"><b class="t">6 · Scene</b>สามอย่างที่กดแล้วมีผลจริง</div>
<div class="tile"><b class="t">7 · IDE</b>Run on Emulator ต่างจาก Program to Device อย่างไร</div>
<div class="tile"><b class="t">8 · คำสั่ง</b>สามขั้นอะไร ขั้นไหนจับปั๊มค้างได้</div>
</div>

<div class="goal">ตอบได้ 7 ข้อขึ้นไป พร้อมสำหรับคาบ 2 · ยังไม่ได้ ไม่เป็นไร ทุกข้อมีคาบลงลึกรออยู่</div>

---

<!-- clip:begin -->
## คลิปประจำสัปดาห์ที่ 1: คลิปความรู้

<div class="clip"><b>โค้ชสุ่มให้คุณ 1 หัวข้อจากการ์ดข้างล่าง</b> ทำคลิป ยาวไม่เกิน 2:00 นาที · แนะนำแนวตั้ง 9:16 (แนวนอนก็ได้) อธิบายให้เพื่อนเข้าใจ แล้วส่งที่ space.bentoedge.com รอบ "สัปดาห์ที่ 1" ปิดพุธ 9 ธ.ค. 13:00 หัวข้อหนึ่งมีคนได้ 2–3 คนรวมคุณ จึงต้องยกตัวอย่างจากหน้างานของตัวเอง คลิปจะได้ไม่ซ้ำกัน</div>

<div class="cards clipcards anim-in" style="grid-template-columns:repeat(5,1fr)">
<div class="card" style="background:#124e78"><b>a1 IP address กับ port: 5 บรรทัดจาก Scene บอกอะไร</b>ที่อยู่ IP บอกว่าเป็นเครื่องไหน พอร์ตบอกว่าเป็นโปรแกรมไหนในเครื่องนั้น ทำไม 127.0.0.1 คือเครื่องตัวเอง ทำไม MQTT กับ Modbus ใช้คนละพอร์ต และทำไม Eva Kit ที่ใช้ 127.0.0.1 จึงขึ้น SIM<span class="where">อ่านที่ สไลด์ "กิจกรรม 1 (1/3)" และ "งานรวม: โปรแกรมเดียวกันบน Eva Kit"</span></div>
<div class="card" style="background:#6a1b9a"><b>a2 MQTT: broker, topic, publish และ subscribe</b>ทำไมบอร์ดกับ Scene ไม่ส่งถึงกันตรง ๆ แต่ผ่าน broker และ tiny/tank, tiny/pump/cmd, tiny/pump/state ใครส่ง ใครรับ<span class="where">อ่านที่ สไลด์ "พื้นฐานที่ 1" กับ "พื้นฐานที่ 2" และกิจกรรม 1</span></div>
<div class="card" style="background:#00695c"><b>a3 MQTT กับ MQTTS: TLS เพิ่มอะไรให้</b>ป้าย "ไม่เข้ารหัส" ใน Scene หมายความว่าอะไร คนในเครือข่ายเดียวกันเห็นอะไรได้บ้าง TLS ป้องกันอะไร และอะไรที่ TLS ไม่ได้ป้องกัน<span class="where">อ่านที่ สไลด์ "บทเรียนที่ 0" และ "ลองเล่น: Scene ของเราล็อกขั้นไหนแล้ว"</span></div>
<div class="card" style="background:#bf360c"><b>a4 PLC กับรีจิสเตอร์สี่ชนิด</b>PLC ต่างจากบอร์ดของเราอย่างไร Coil Discrete Input และ Holding ต่างกันตรงไหน และทำไม Coil 1 คือการอนุญาตให้ปั๊มเดิน ไม่ใช่คำสั่งให้เดินตลอด<span class="where">อ่านที่ สไลด์ "พื้นฐานที่ 5" และกิจกรรม 4</span></div>
<div class="card" style="background:#455a64"><b>a5 Modbus TCP: ถามหนึ่งครั้ง ตอบหนึ่งครั้ง</b>คำขอ Modbus บอกอะไรบ้าง function code คืออะไร ทำไมที่อยู่เริ่มจาก 0 และทำไมระดับถัง 599 คือ 59.9 %<span class="where">อ่านที่ สไลด์ "พื้นฐานที่ 4" ทั้งสองหน้า</span></div>
</div>

<div class="tip"><b>เล่า 3 เรื่อง</b> ① มันคืออะไร ② มีประโยชน์อย่างไร ③ เทคนิคง่าย ๆ ที่ช่วยให้เข้าใจ เช่น เปรียบเทียบกับของใกล้ตัว<br>ห้ามมีรหัส Wi-Fi รหัสผ่าน หรือข้อมูลส่วนตัวของคนอื่น <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/clips/README_th.md" target="_blank">อ่านกติกาเต็ม</a></div>

---

## ส่งคลิปที่ Creative & Sharing Space

<style scoped>
.prow{display:flex;gap:14px;align-items:flex-start;margin-top:.3em}
.pstep{flex:1 1 0;min-width:0;text-align:center}
.pn{display:inline-flex;width:1.6em;height:1.6em;border-radius:50%;background:#124e78;color:#fff;font-weight:700;align-items:center;justify-content:center;margin-bottom:.25em}
.pstep img{display:block;margin:0 auto;max-height:330px;max-width:100%;border-radius:12px;border:1px solid #cfd8dc}
.phone-empty{margin:0 auto;height:330px;width:196px;border:2px dashed #90a4ae;border-radius:16px}
.pslot{height:330px;display:flex;align-items:center;justify-content:center}
.pcap{font-size:.72em;line-height:1.3;margin-top:.45em;text-align:left}
.pdead{margin-top:.4em;font-size:.8em;text-align:center}
</style>

<div class="prow">
<div class="pstep"><div class="pn">1</div><div class="pslot"><img src="img/course/space-signin.webp" alt="หน้าแรกของ space.bentoedge.com บนมือถือ มีปุ่ม เข้าสู่ระบบด้วย Google"></div><div class="pcap"><b>เข้าสู่ระบบ</b> ด้วยบัญชี @go.buu.ac.th</div></div>
<div class="pstep"><div class="pn">2</div><div class="pslot"><img src="img/course/space-home.webp" alt="ปุ่ม + โพสต์คลิป บนการ์ดของรอบงาน"></div><div class="pcap">กด <b>+ โพสต์คลิป</b> ในรอบสัปดาห์ที่ 1</div></div>
<div class="pstep"><div class="pn">3</div><div class="pslot"><img src="img/course/space-pick.webp" alt="หน้า เลือกคลิป ขั้น 1/3 มีปุ่ม เลือกคลิปจากเครื่อง และข้อความ ยาวไม่เกิน 2:00 ไฟล์ไม่เกิน 500 MB"></div><div class="pcap"><b>เลือกคลิป</b> ยาวไม่เกิน <b>2:00</b> ไม่เกิน <b>500 MB</b></div></div>
<div class="pstep"><div class="pn">4</div><div class="pslot"><img src="img/course/space-cover.webp" alt="หน้า เลือกภาพปก มีแถบเลื่อนหาภาพในคลิป และปุ่ม ยกเลิก กับ ใช้ภาพนี้เป็นภาพปก"></div><div class="pcap"><b>เลือกภาพปก</b> ไม่เลือก ระบบเลือกให้เอง</div></div>
<div class="pstep"><div class="pn">5</div><div class="pslot"><img src="img/course/space-react.webp" alt="หน้าดูคลิปในรอบสัปดาห์ที่ 1 ของ space.bentoedge.com"></div><div class="pcap"><b>ดูคลิปในรอบ</b> กดให้เพื่อนตามเกณฑ์ 3 ครั้ง/เกณฑ์/รอบ (ภาพตัวอย่าง ปุ่มเกณฑ์อยู่บรรทัดล่าง)</div></div>
</div>

<div class="see pdead"><b>รอบ สัปดาห์ที่ 1 ปิดพุธ 9 ธ.ค. 13:00</b> · โพสต์ทันเวลา = คะแนนงาน · ให้ reaction = คะแนนโบนัส</div>
<div class="pdead">ดูคลิปเพื่อนแล้วกดให้ตามเกณฑ์ <b>ไอเดียเด็ด · ใช้ได้จริง · เล่าเข้าใจ</b> ได้ <b>3 ครั้ง/เกณฑ์/รอบ</b> · กดให้คลิปตัวเองไม่ได้</div>

---

<!-- clip:end -->

## สรุปท้ายคาบ (5 นาที)

<div class="cols">
<div>

```
s01 | ลองเล่น _/9 | ทบทวน _/9 | มั่นใจ _/5 | ยังงง: ___ | คาบ 2 จะถาม: ___
```

**กฎหนึ่งบรรทัดของวันนี้**

<ul class="anim-in">
<li>ระบบที่ทำงานได้ <b>ยังไม่ได้แปลว่าล็อกแล้ว</b></li>
<li>topic คือที่อยู่ <b>สะกดผิดตัวเดียวก็เงียบ</b></li>
<li>ต่อใหม่ <b>subscribe ใหม่</b> · retained ใช้กับ <b>สถานะ</b> เท่านั้น</li>
<li>PLC <b>ตอบเมื่อถูกถาม</b> และตัดสินใจเอง</li>
<li>คำสั่ง: <b>ส่ง · รอคำตอบ · ดูผลจริง</b></li>
</ul>

</div>
<div class="c40">

<div class="goal">

**ก่อนคาบ 2**
- ทำกิจกรรมที่ยังค้างให้ครบ
- ตอบทบทวน 9 ข้อ
- ส่งคลิปที่ space.bentoedge.com (รอบ สัปดาห์ที่ 1 · ปิดพุธ 9 ธ.ค. 13:00)
- เตรียม reTerminal กับสายที่ส่งข้อมูลได้

</div>

</div>
</div>

---

<!-- _class: sec -->

# เจอกันคาบ 2

<div class="lead">คาบหน้า: จอ Smart HMI ตัวแรกบน Eva Kit และ reTerminal ต่อจากวงจรที่เราเพิ่งทำวันนี้</div>

---

<style scoped>section{font-size:20px}</style>

## ภาคผนวก: ภาพประกอบกิจกรรม 3 (1/2)

<div class="play">
<div>
<div class="shot"><img src="img/course/s01-k-auto.webp" alt="โค้ดที่ 1 ที่วางแล้ว: LOW, HIGH = 20, 80 และฟังก์ชัน auto() อยู่ติดเหนือ def draw()" style="max-height:200px"></div>
<div class="credit">ข้อ 2: <b>ที่ 1</b> อยู่ติดเหนือ <code>def draw():</code></div>
<div class="shot"><img src="img/course/s01-k-loop.webp" alt="ท้ายไฟล์: simulate() แล้ว auto() แล้ว draw()" style="max-height:100px"></div>
<div class="credit">ข้อ 3: <code>auto()</code> อยู่ใต้ <code>simulate()</code> และอยู่หน้า <code>draw()</code></div>
</div>
<div>
<div class="shot"><img src="img/course/s01-k-screen.webp" alt="จอจำลองขึ้น LIVE ระดับน้ำ 39 % ปั๊ม P-1 เดิน สั่งแล้ว: เปิด" style="max-height:200px"></div>
<div class="credit">ข้อ 4: จอขึ้น <b>LIVE</b> · ภาพจาก BENTO Emulator ไม่ใช่บอร์ดจริง</div>
<div class="shot"><img src="img/course/s01-k-rows.webp" alt="ข้อความ MQTT ใน BENTO Scene สองแถว tiny/pump/cmd ที่มาจากบอร์ด" style="max-height:130px"></div>
<div class="credit">ควรเห็น: แถว <code>tiny/pump/cmd</code> จาก<b>บอร์ด</b></div>
</div>
</div>

<div class="credit"><a href="#11">กลับไปหน้า 11</a></div>
