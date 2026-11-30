---
marp: true
theme: default
paginate: true
transition: fade
header: "[หน้าหลักคอร์ส](../index.html#s00)"
title: "คาบ 00 ปูพื้นก่อนลงมือ · Embedded Systems Integration"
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

![bg right:46% contain](img/guide/bs_window.webp)

# คาบ 00 ปูพื้นก่อนลงมือ

## วงจรแรกบนโน้ตบุ๊กของเรา: BENTO Scene + BENTO Emulator

> **ข้อความวิ่งผ่าน broker ตามชื่อ topic · PLC ตอบเมื่อถูกถามเท่านั้น**

Embedded Systems Integration · คาบ 0 · สัปดาห์แรก · 3 ชั่วโมง · Scene + BENTO Emulator แล้วปิดท้ายด้วย Eva Kit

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

<div class="credit">ภาพจาก BENTO Scene และ BENTO Emulator · คู่มือ BENTO Scene พื้นฐานที่ 2, 4 · ใบงาน sessions/s00-foundation/README.md</div>

---

## เริ่มตรงไหนดี เลือกประตูที่ถนัด

<div class="trio anim-in">
<figure><img src="img/ex/tiny-tank.webp" alt="จอถัง T-1 กับปั๊ม P-1"><figcaption style="font-size:.8em"><b>ลงมือก่อน</b> เปิด <a href="https://ide.bentoedge.com/?example=tiny-tank" target="_blank"><code>tiny-tank</code></a> แล้วกด Run on Emulator ได้เลย ไม่ต้องมีบอร์ด</figcaption></figure>
<figure><img src="img/guide/fnd_pubsub_th.svg" alt="แผนผัง publish และ subscribe ผ่านโบรกเกอร์" style="background:#fff"><figcaption style="font-size:.8em"><b>อ่านหลักก่อน</b> อ่านหน้า "ภาพใหญ่ในภาพเดียว" ก่อน แล้วไล่ทีละเรื่อง</figcaption></figure>
<figure><img src="img/guide/bs_board.webp" alt="Scene ขณะบอร์ดสั่งปั๊ม P-1 ให้เดิน"><figcaption style="font-size:.8em"><b>ดูตัวอย่างก่อน</b> บอร์ดสั่งปั๊ม Scene ตอบกลับ ทุกเรื่องของวันนี้อยู่ในจอนี้</figcaption></figure>
</div>

<div class="tip">ถ้าใช้เครื่องมือ AI ช่วยอ่าน: ก่อนไปคาบ 1 เล่าภาพใหญ่ให้เพื่อนฟังได้ด้วยคำของตัวเอง โดยไม่เปิดโน้ต</div>

<div class="no">ติดตั้ง Scene ไม่ทันก็เริ่มได้ ภาพทุกภาพคือสิ่งที่ควรเห็น และกิจกรรม 3 กับงานรวมทำได้โดยไม่มี Scene · ติดแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย</div>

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

## กิจกรรม 1 · วงจรแรก: BENTO Emulator ต่อ BENTO Scene บนเครื่องเดียวกัน

<div class="play">
<div>
<div class="shot"><div style="position:relative;width:fit-content;margin:0 auto"><img src="img/course/s00-scene-connect.webp" alt="Scene ถังน้ำเล็ก แผงต่อบอร์ดเปิดวิธีต่อบอร์ดใหม่ เห็น IP 127.0.0.1 ปุ่มคัดลอก พอร์ต MQTT และคำนำหน้า tiny/" style="max-height:400px"><svg viewBox="0 0 1440 900" preserveAspectRatio="none" aria-hidden="true" style="position:absolute;left:0;top:0;width:100%;height:100%;max-height:none;overflow:visible"><g fill="none" stroke="#1E78FF" stroke-width="3"><rect vector-effect="non-scaling-stroke" x="180" y="38" width="262" height="52" rx="10"/><rect vector-effect="non-scaling-stroke" x="990" y="42" width="100" height="44" rx="10"/><rect vector-effect="non-scaling-stroke" x="365" y="141" width="104" height="27" rx="10"/><rect vector-effect="non-scaling-stroke" x="26" y="302" width="266" height="240" rx="10"/><rect vector-effect="non-scaling-stroke" x="26" y="548" width="266" height="50" rx="10"/></g><g><circle fill="#1E78FF" cx="170" cy="40" r="22"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="170" y="50" font-size="28">1</text><circle fill="#1E78FF" cx="980" cy="44" r="22"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="980" y="54" font-size="28">1</text><circle fill="#1E78FF" cx="355" cy="140" r="22"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="355" y="150" font-size="28">1</text><circle fill="#1E78FF" cx="18" cy="300" r="22"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="18" y="310" font-size="28">2</text><circle fill="#1E78FF" cx="18" cy="573" r="22"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="18" y="583" font-size="28">4</text></g></svg></div></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.6 · ① ระบบ ถังน้ำเล็ก · แผงช่าง · เครื่องนี้เท่านั้น ② <b>วิธีต่อบอร์ดใหม่</b> ปุ่มคัดลอกอยู่ขวาของ IP ④ ชื่อบอร์ดจำลองขึ้นใต้ <b>บอร์ด</b> · ขั้น ③ ทำใน BENTO IDE · พอร์ตในภาพเป็นของเครื่องที่ถ่าย</div>
</div>
<div>
<ol class="steps">
<li><span>Scene: <b>ถังน้ำเล็ก</b> · เปิด <b>แผงช่าง</b> · ใครเชื่อมต่อได้ = <b>เครื่องนี้เท่านั้น</b></span></li>
<li><span>แผง <b>ต่อบอร์ด</b> (ซ้ายบน) กด <b>▸ วิธีต่อบอร์ดใหม่</b> → กดปุ่มคัดลอกขวาของ <code>127.0.0.1</code> ได้ 5 บรรทัด</span></li>
<li><span><b>BENTO IDE</b>: เปิด <a href="https://ide.bentoedge.com/?example=tiny-tank" target="_blank"><code>tiny-tank</code></a> วางทับ 5 บรรทัดบนสุด · <b>Run on Emulator</b></span></li>
<li><span>Chrome ถาม "Access other apps and services on this device" กด <b>Allow</b> · ป้าย SIM → <b>LIVE</b> · ชื่อบอร์ดจำลองขึ้นใต้ <b>บอร์ด</b> · แตะ <b>เปิด/ปิดปั๊ม</b></span></li>
</ol>
<div class="see"><b>ผ่านเมื่อ</b> ชี้ได้ว่า <code>tiny/tank</code> Scene ส่ง · <code>tiny/pump/cmd</code> บอร์ดส่ง · <code>tiny/pump/state</code> Scene ตอบ และการ์ด P-1 เปลี่ยนตาม</div>
</div>
</div>

<div class="tip">ก่อนกด Allow TERMINAL ขึ้น <code>could not reach 127.0.0.1</code> · แตะแล้วขึ้น "จำลองอยู่ ไม่ได้ส่งจริง" แปลว่ายังไม่ LIVE · Stop แล้วปั๊มใน Scene ยังเดินตามคำสั่งล่าสุด กดรีเซ็ตระบบ</div>

---

## กิจกรรม 2 · เซนเซอร์เงียบไป บอร์ดรู้ไหม

<div class="shot"><img src="img/course/s00-silent.webp" alt="ซ้าย Scene ขณะเซนเซอร์ถังน้ำหยุดส่ง การ์ดถังขึ้น 63 เปอร์เซ็นต์ ขวาจอจำลองยังขึ้น LIVE ค้างที่ 75 เปอร์เซ็นต์" style="max-height:255px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.6 (ซ้าย) และ BENTO Emulator (ขวา) ถ่ายพร้อมกันระหว่างที่ถังน้ำหยุดส่ง</div>

<div class="play">
<div>
<ol class="steps">
<li><span>แผง <b>เหตุขัดข้อง</b> แถว <b>เซนเซอร์หยุดส่ง</b> เปลี่ยน <code>sim</code> เป็น <b>ถังน้ำ</b> กด <b>หยุดส่งข้อมูล</b></span></li>
<li><span>ดูการ์ด <b>ถัง T-1</b> ใน Scene: ตัวเลขยังเปลี่ยน (63 %)</span></li>
<li><span>ดูจอจำลอง: ยัง <b>LIVE</b> ตัวเลขค้างที่ 75 %</span></li>
<li><span>ครบ 20 วินาทีกด <b>ส่งข้อมูลต่อ</b> ตัวเลขบนจอจำลองเดินต่อ</span></li>
</ol>
</div>
<div>
<div class="see"><b>ตอบให้ได้</b> ทำไมจอจำลองยังบอก LIVE ทั้งที่ไม่ได้ข้อมูลมา 20 วินาที</div>
<div class="tip">บอร์ดรู้แค่สิ่งที่ได้รับ ไม่มีข้อความมา = ไม่มีอะไรเปลี่ยน ไม่มีใครแจ้ง โปรแกรมต้องจำเวลาของข้อความล่าสุดเอง (คาบ 2 และ 4)</div>
</div>
</div>

---

## กิจกรรม 3 · เติมโค้ดสองที่ (ตัวอย่างยังไม่มี): บอร์ดสั่งปั๊มเอง

<div class="play">
<div>

<p style="font-size:.72em;margin:0 0 .2em"><b>ที่ 1</b> คลิกบรรทัดว่าง 149 (เหนือ <code>def draw():</code> บรรทัด 150) แล้ววาง</p>

```python
LOW, HIGH = 20, 80

def auto():
    if V["level"] <= LOW and not V["cmd"]:
        tapped()       # สั่งเปิด
    elif V["level"] >= HIGH and V["cmd"]:
        tapped()       # สั่งปิด
```

<p style="font-size:.72em;margin:.5em 0 .2em"><b>ที่ 2</b> ในลูปท้ายไฟล์ คลิกหน้าคำ <code>draw()</code> ที่อยู่ใต้ <code>simulate()</code> วางบรรทัดนี้ แล้วกด Enter</p>

```python
auto()  # เรียกฟังก์ชัน auto() ทุก 1 วินาที
```

</div>
<div>
<div class="shot"><img src="img/course/s00-auto-eva.webp" alt="จอถัง T-1 ปั๊ม P-1 เดินเองหลังน้ำลดถึงเส้นล่าง" style="max-height:200px"></div>
<div class="credit">ภาพจาก BENTO Emulator · ไม่มีใครแตะ ปั๊มเปิดเองหลังน้ำลดถึงเส้นล่าง</div>
<div class="see"><b>ผ่านเมื่อ</b> แท็บ <b>ภารกิจ</b> → <b>เติมน้ำให้ถัง แล้วปิดปั๊มก่อนน้ำล้น</b> → เริ่ม (ตอนปั๊มหยุด) → <b>ผ่าน</b> · เปิดภายใน 30 วินาทีหลัง 20 % · ปิดภายใน 10 วินาทีหลัง 80 % · ไม่ถึง 100 %</div>
<div class="credit">เฉลย <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s00-foundation/examples/s00_tiny_tank_auto.py" target="_blank">examples/s00_tiny_tank_auto.py</a> · คัดลอกทั้งไฟล์ต้องวาง 5 บรรทัดของ Scene ทับบนสุดอีกครั้ง</div>
</div>
</div>

---

## กิจกรรม 4 · PLC และ Modbus TCP บนฟาร์มผัก

<div class="play">
<div>
<div class="shot"><img src="img/guide/farm_plc.webp" alt="BENTO Scene ฟาร์มผัก พร้อมแผงรีจิสเตอร์ PLC" style="max-height:380px"></div>
<div class="credit">ภาพจาก BENTO Scene · คู่มือ BENTO Scene พื้นฐานที่ 4</div>
</div>
<div>
<ol class="steps">
<li><span>เปลี่ยนระบบเป็น <b>ฟาร์มผัก</b> (ถังน้ำเล็กไม่มี PLC)</span></li>
<li><span>ทำ <b>ลองเล่น · PLC ตัดสินใจเอง</b> (พื้นฐานที่ 4)</span></li>
<li><span>ทำ <b>ลองเล่น · ยกค่าตั้งแล้วดูไฟ tank_high</b> (พื้นฐานที่ 5)</span></li>
</ol>
<div class="see"><b>ผ่านเมื่อ</b> บอกได้ว่าเปิด Coil <code>pump_run</code> แล้วทำไมปั๊มหยุดเองที่ 60 % และอ่าน 599 จาก Input 3 เป็นหน่วยจริงได้</div>
</div>
</div>

---

## งานรวม · โปรแกรมเดียวกันบน Eva Kit

<div class="play">
<div>
<div class="shot"><img src="img/course/s00-auto-eva.webp" alt="จอ Eva Kit ถัง T-1 ป้าย SIM ปั๊มเปิดเอง" style="max-height:300px"></div>
<div class="credit">ภาพจาก BENTO Emulator โปรไฟล์ Eva Kit · บนบอร์ดจริงจอเดียวกันขึ้นป้าย SIM ถังจำลองในบอร์ด</div>
</div>
<div>
<ol class="steps">
<li><span>เสียบ Eva Kit · IDE กด <b>Connect</b> เลือก <b>KitProg3</b> จนขึ้น Connected</span></li>
<li><span>ไฟล์จากกิจกรรม 3 → <b>Program to Device</b> (ถามแทนที่ กด Replace)</span></li>
<li><span>ดูปั๊มจำลองเปิดปิดเองระหว่าง 20 กับ 80</span></li>
</ol>
<div class="see"><b>ผ่านเมื่อ</b> อธิบายได้ว่าทำไมบอร์ดขึ้น SIM ทั้งที่ Emulator ขึ้น LIVE: <code>127.0.0.1</code> คือเครื่องตัวเอง สำหรับ Eva Kit คือตัวบอร์ด ไม่ใช่โน้ตบุ๊ก</div>
<div class="tip">ให้บอร์ดจริงต่อ Scene ต้องแชร์ Scene ในเครือข่ายและจับคู่บอร์ด เราทำในคาบ 8</div>
</div>
</div>

---

## ความสามารถเพิ่มเติม · วงจรเดียวกันด้วย Flow

<div class="play">
<div>
<div class="shot"><img src="img/guide/ide_first-project_shots_flow-live-on.webp" alt="BENTO IDE เส้นทาง Flow สร้างโค้ดถัง T-1 แล้วรันบน Emulator ขึ้น LIVE ต่อ broker ของ Scene ทาง WebSocket" style="max-height:380px"></div>
<div class="credit">ภาพจาก BENTO IDE · คู่มือ BENTO Scene ส่วนที่ 2 "โปรเจกต์แรกใน BENTO Flow" · Terminal บอกว่าต่อ broker จริงทาง WebSocket</div>
</div>
<div>
<div class="quest"><b class="lv">เพิ่มเติม A</b> แท็บ <b>Flow</b> ทำถัง T-1 กับปั๊ม P-1 ด้วยการ์ดและสาย ตามคู่มือส่วนที่ 2<br><b>ผ่านเมื่อ:</b> จอจาก Flow ต่อ Scene แล้วสั่งปั๊มได้ และชี้ได้ว่าการ์ดใบไหน publish</div>
<div class="quest"><b class="lv">เพิ่มเติม B</b> ทำ <b>ลองเล่น · วาดแผนผัง topic</b> ของฟาร์มผัก (พื้นฐานที่ 1)<br><b>ผ่านเมื่อ:</b> แผนผังบอกได้ว่าแต่ละ topic ใครส่ง ใครควรฟัง</div>
</div>
</div>

---

<!-- _class: sec -->

<div class="when">ราว 50 นาที · อ่านภาพ + ลองเล่น</div>

# อ่านประกอบ: เก้าเรื่องจากคู่มือ BENTO Scene

<div class="anim-in">
<div class="flow"><b>0<br>ล็อกหรือยัง</b><i>→</i><b>1–3<br>MQTT</b><i>→</i><b>4–5<br>PLC Modbus</b><i>→</i><b>6–7<br>ปุ่ม Scene IDE</b><i>→</i><b>8<br>คำสั่งตรวจผลได้</b></div>
<div class="lead">ทุกเรื่องมีหน้า "ลองเล่น" ราว 3 นาที บน BENTO Scene หรือ BENTO IDE ไม่ต้องใช้บอร์ด</div>
<p>ภาพและแบบฝึกยกมาจากคู่มือ BENTO Scene ส่วนที่ 1 · เลขพอร์ตในภาพเป็นของเครื่องที่ถ่ายภาพ ของเราจะต่างไป</p>
</div>

---

## บทเรียนที่ 0: ระบบที่ทำงานได้ ยังไม่ได้แปลว่าล็อกแล้ว

<div class="fig"><img src="img/guide/fnd_ladder_th.svg" alt="บันไดการป้องกันห้าขั้น แถว 0 คือสภาพที่ยังไม่ได้ตั้งรหัสลับของเจ้าของ" style="max-height:410px"></div>

ขั้น 0 คือไม่ถามตัวตน ไม่มีรหัสผ่าน ไม่เข้ารหัส · Scene ที่เพิ่งติดตั้งรับเฉพาะเครื่องนี้

<div class="credit">คู่มือ BENTO Scene บทเรียนที่ 0 ภาพที่ 2</div>

---

## ลองเล่น · Scene ของเราล็อกขั้นไหนแล้ว

<div class="play">
<div>
<div class="shot"><img src="img/guide/set_security.webp" alt="ตั้งค่า › การเชื่อมต่อ › ความปลอดภัย" style="max-height:430px"></div>
<div class="credit">ภาพจาก BENTO Scene · คู่มือ BENTO Scene บทเรียนที่ 0 ภาพที่ 1</div>
</div>
<div>
<ol class="steps">
<li><span>อ่านกรอบสีเหลืองบนแผง <b>ต่อบอร์ด</b> ซ้ายบน</span></li>
<li><span><b>ตั้งค่า</b> › <b>การเชื่อมต่อ</b> › <b>ความปลอดภัย</b></span></li>
<li><span>อ่านแถว รับการเชื่อมต่อจาก · โหมด TLS · Modbus TCP</span></li>
<li><span>เทียบกับบันได: ขั้นนี้พิสูจน์อะไร มีใน Scene แล้วหรือยัง</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> รับจากเครื่องนี้เท่านั้น (127.0.0.1) · TLS ยังปิด · Modbus ไม่ยืนยันตัวตน วันนี้ดูอย่างเดียว</div>
</div>
</div>

---

## พื้นฐานที่ 1 · broker ถ่ายสำเนาให้ทุกเครื่องที่แจ้งรับ topic นั้นไว้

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

<div class="credit">แนวคิดจากคู่มือ BENTO Scene พื้นฐานที่ 1 (ตู้ไปรษณีย์กลางของหมู่บ้าน)</div>

---

## พื้นฐานที่ 1 · อ่านชื่อ topic จากซ้ายไปขวา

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
<li><code>+</code> แทนหนึ่งชั้น <code>#</code> แทนที่เหลือ ใช้ตอน subscribe เท่านั้น</li>
</ul>
</div>
</div>

<div class="credit">คู่มือ BENTO Scene พื้นฐานที่ 1 ภาพที่ 4</div>

---

## ลองเล่น · วาดแผนผัง topic จากหน้าจอ Scene

<div class="play">
<div>
<div class="shot"><div style="position:relative;width:fit-content;margin:0 auto"><img src="img/guide/bs_window.webp" alt="สามที่ที่บอกชื่อ topic: แผงต่อบอร์ด การ์ด และแผงข้อความ MQTT" style="max-height:420px"><svg viewBox="0 0 2160 1861" preserveAspectRatio="none" aria-hidden="true" style="position:absolute;left:0;top:0;width:100%;height:100%;max-height:none;overflow:visible"><g fill="none" stroke="#1E78FF" stroke-width="3" stroke-linejoin="round"><rect vector-effect="non-scaling-stroke" x="239" y="419" width="199" height="80" rx="14.9"/><rect vector-effect="non-scaling-stroke" x="1211" y="541" width="272" height="46" rx="14.9"/><rect vector-effect="non-scaling-stroke" x="283" y="1495" width="268" height="247" rx="14.9"/><rect vector-effect="non-scaling-stroke" x="185" y="1495" width="90" height="247" rx="14.9"/></g><g><circle fill="#1E78FF" cx="463.5" cy="393.5" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="463.5" y="405.3" font-size="33.5">1</text><circle fill="#1E78FF" cx="1185.5" cy="515.5" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="1185.5" y="527.3" font-size="33.5">2</text><circle fill="#1E78FF" cx="576.5" cy="1469.5" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="576.5" y="1481.3" font-size="33.5">3</text><circle fill="#1E78FF" cx="140.0" cy="1520.0" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="140.0" y="1531.8" font-size="33.5">4</text></g></svg></div></div>
<div class="credit">ภาพจาก BENTO Scene · คู่มือ BENTO Scene พื้นฐานที่ 1 ภาพที่ 3 · ① คำนำหน้าหัวข้อ ② การ์ดบอกทาง <code>tiny/tank</code> ③ คอลัมน์หัวข้อ ④ ที่มา</div>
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

## พื้นฐานที่ 2 · publish ส่งเข้า topic · subscribe ขอรับทุกข้อความของ topic

<div class="fig"><img src="img/guide/fnd_pubsub_th.svg" alt="ใครส่ง ใครรับ เมื่อบอร์ดสั่งเปิดปั๊ม ห้าขั้น" style="max-height:430px"></div>

ผู้ส่งไม่รู้ว่าใครรับ ผู้รับไม่รู้ว่าใครส่ง · ต่อโบรกเกอร์ใหม่เมื่อไร ต้อง subscribe ใหม่ทุกครั้ง

<div class="credit">คู่มือ BENTO Scene พื้นฐานที่ 2 ภาพที่ 5</div>

---

## พื้นฐานที่ 2 · retained คือข้อความที่ปักหมุดไว้หนึ่งข้อความ

<div class="fig"><img src="img/guide/fnd_retained_th.svg" alt="บอร์ดที่เปิดเครื่องทีหลังได้ค่าล่าสุดทันที" style="max-height:400px"></div>

<div class="warn">ใช้ retained กับ<b>สถานะ</b>เท่านั้น ถ้า <code>{"on":1}</code> ที่ <code>tiny/pump/cmd</code> เป็น retained ปั๊มถูกสั่งเปิดทุกครั้งที่มีใครต่อใหม่</div>

<div class="credit">คู่มือ BENTO Scene พื้นฐานที่ 2 ภาพที่ 7</div>

---

## ลองเล่น · ผู้รับไม่รู้ว่าผู้ส่งเงียบไป

<div class="play">
<div>
<div class="shot"><div style="position:relative;width:fit-content;margin:0 auto"><img src="img/guide/bs_board.webp" alt="หน้าต่าง Scene ถังน้ำเล็ก: แผงข้อความ MQTT แถวเซนเซอร์หยุดส่ง และปุ่มรีเซ็ตระบบ" style="max-height:420px"><svg viewBox="0 0 2160 1848" preserveAspectRatio="none" aria-hidden="true" style="position:absolute;left:0;top:0;width:100%;height:100%;max-height:none;overflow:visible"><g fill="none" stroke="#1E78FF" stroke-width="3" stroke-linejoin="round"><rect vector-effect="non-scaling-stroke" x="17" y="1560" width="1191" height="205" rx="14.9"/><rect vector-effect="non-scaling-stroke" x="1673" y="1650" width="448" height="68" rx="14.9"/><rect vector-effect="non-scaling-stroke" x="1945" y="1486" width="190" height="50" rx="14.9"/></g><g><circle fill="#1E78FF" cx="40" cy="1535" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="40" y="1546.8" font-size="33.5">1</text><circle fill="#1E78FF" cx="1180" cy="1535" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="1180" y="1546.8" font-size="33.5">3</text><circle fill="#1E78FF" cx="1647.5" cy="1743.5" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="1647.5" y="1755.3" font-size="33.5">2</text><circle fill="#1E78FF" cx="1920" cy="1511" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="1920" y="1522.8" font-size="33.5">4</text></g></svg></div></div>
<div class="credit">ภาพจาก BENTO Scene · คู่มือ BENTO Scene พื้นฐานที่ 2 ภาพที่ 6 · เลขในภาพตรงกับขั้นทางขวา: ① ③ แผงข้อความ MQTT ② เซนเซอร์หยุดส่ง ④ รีเซ็ตระบบ · ภาพถ่ายตอนบอร์ดอื่นสั่งปั๊มอยู่ การลองนี้ไม่ได้สั่งปั๊ม</div>
</div>
<div>
<ol class="steps">
<li><span>ถังน้ำเล็กที่ ×10 · ดูแถว <code>tiny/tank</code> เพิ่มทุก 2 วินาที</span></li>
<li><span>แผง <b>เหตุขัดข้อง</b> แถว <b>เซนเซอร์หยุดส่ง</b> เปลี่ยน <code>sim</code> เป็น <b>ถังน้ำ</b> กด <b>หยุดส่งข้อมูล</b></span></li>
<li><span>นับ 20 วินาที: <code>tiny/tank</code> ไม่มา แต่ <code>tiny/vib/vb1</code> ยังมา</span></li>
<li><span>เหตุนี้ไม่หยุดเอง กด <b>ส่งข้อมูลต่อ</b> หรือ <b>รีเซ็ตระบบ</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ไม่มีใครแจ้งใคร ผู้รับได้แค่ความเงียบ โปรแกรมบอร์ดจึงต้องจับเวลาเอง</div>
</div>
</div>

---

## พื้นฐานที่ 3 · JSON: topic บอกว่าเรื่องอะไร ตัวข้อความบอกค่า

<div class="fig"><img src="img/guide/fnd_json_tank_th.svg" alt="ส่วนประกอบของข้อความ tiny/tank: วงเล็บปีกกา คีย์ และค่า" style="max-height:380px"></div>

คีย์ต้องอยู่ในเครื่องหมายคำพูดเสมอ และถ้าสะกดคีย์ผิดจะไม่มีใครเตือน · Eva Kit รับข้อความยาวสุด 512 ไบต์ อักษรไทยใช้ตัวละ 3 ไบต์

<div class="credit">คู่มือ BENTO Scene พื้นฐานที่ 3 ภาพที่ 8</div>

---

## ลองเล่น · เปิดข้อความจริงหนึ่งแถว แล้วนับไบต์

<div class="play">
<div>
<div class="shot"><div style="position:relative;width:fit-content;margin:0 auto"><img src="img/guide/bs_log_row.webp" alt="เปิดข้อความ tiny/tank หนึ่งข้อความ" style="max-height:420px"><svg viewBox="0 0 2160 1864" preserveAspectRatio="none" aria-hidden="true" style="position:absolute;left:0;top:0;width:100%;height:100%;max-height:none;overflow:visible"><g fill="none" stroke="#1E78FF" stroke-width="3" stroke-linejoin="round"><rect vector-effect="non-scaling-stroke" x="397" y="1239" width="226" height="74" rx="14.9"/><rect vector-effect="non-scaling-stroke" x="403" y="1312" width="808" height="150" rx="14.9"/><rect vector-effect="non-scaling-stroke" x="1070" y="1460" width="144" height="61" rx="14.9"/><rect vector-effect="non-scaling-stroke" x="1159" y="1237" width="61" height="58" rx="14.9"/></g><g><circle fill="#1E78FF" cx="670.0" cy="1277.0" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="670.0" y="1288.8" font-size="33.5">1</text><circle fill="#1E78FF" cx="1000.0" cy="1385.0" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="1000.0" y="1396.8" font-size="33.5">2</text><circle fill="#1E78FF" cx="1106.0" cy="1557.0" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="1106.0" y="1568.8" font-size="33.5">3</text><circle fill="#1E78FF" cx="1127.0" cy="1266.0" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="1127.0" y="1277.8" font-size="33.5">4</text></g></svg></div></div>
<div class="credit">ภาพจาก BENTO Scene · คู่มือ BENTO Scene พื้นฐานที่ 3 ภาพที่ 9 · ① เวลา ที่มา topic ② ตัวข้อความ ③ คัดลอก ④ ปิด</div>
</div>
<div>
<ol class="steps">
<li><span>คลิกแถว <code>tiny/tank</code> บนสุดในแผงข้อความ MQTT</span></li>
<li><span>อ่าน <code>level</code> กับ <code>pump</code> เทียบกับการ์ด <b>ถังน้ำ T-1</b></span></li>
<li><span>นับตัวอักษรรวมวงเล็บ เครื่องหมายคำพูด จุลภาค (ตัวละ 1 ไบต์)</span></li>
<li><span>กด Esc แล้วแปล <code>{"level":15,"pump":1}</code></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ระดับน้ำสองหลักได้ 21 ไบต์ · <code>{"level":15,"pump":1}</code> คือน้ำเหลือ 15 % และปั๊มกำลังเดิน</div>
</div>
</div>

---

## พื้นฐานที่ 4 · Modbus TCP: ถามหนึ่งครั้ง ตอบหนึ่งครั้ง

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

<div class="credit">แนวคิดจากคู่มือ BENTO Scene พื้นฐานที่ 4 (โทรถามพนักงานคลังสินค้า)</div>

---

## พื้นฐานที่ 4 · คำขอบอกสี่อย่าง PLC ของ Scene ตอบเจ็ดรหัส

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

## ลองเล่น · PLC ตัดสินใจเอง

<div class="play">
<div>
<div class="shot"><div style="position:relative;width:fit-content;margin:0 auto"><img src="img/guide/farm_plc.webp" alt="ฟาร์มผัก: สิ่งที่เกี่ยวกับ PLC บนหน้าจอ" style="max-height:420px"><svg viewBox="0 0 2160 1925" preserveAspectRatio="none" aria-hidden="true" style="position:absolute;left:0;top:0;width:100%;height:100%;max-height:none;overflow:visible"><g fill="none" stroke="#1E78FF" stroke-width="3" stroke-linejoin="round"><rect vector-effect="non-scaling-stroke" x="41" y="349" width="399" height="102" rx="14.9"/><rect vector-effect="non-scaling-stroke" x="41" y="444" width="399" height="160" rx="14.9"/><rect vector-effect="non-scaling-stroke" x="1395" y="964" width="202" height="114" rx="14.9"/><rect vector-effect="non-scaling-stroke" x="1231" y="1728" width="891" height="128" rx="14.9"/></g><g><circle fill="#1E78FF" cx="465.5" cy="323.5" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="465.5" y="335.3" font-size="33.5">1</text><circle fill="#1E78FF" cx="465.5" cy="629.5" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="465.5" y="641.2" font-size="33.5">2</text><circle fill="#1E78FF" cx="1622.5" cy="938.5" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="1622.5" y="950.3" font-size="33.5">3</text><circle fill="#1E78FF" cx="1205.5" cy="1702.5" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="1205.5" y="1714.3" font-size="33.5">4</text></g></svg></div></div>
<div class="credit">ภาพจาก BENTO Scene · คู่มือ BENTO Scene พื้นฐานที่ 4 ภาพที่ 10 · ① IP = <code>PLC_HOST</code> ② พอร์ต Modbus 5020 Unit ID 1 ③ บอร์ดอ่าน PLC ④ เหตุของ PLC</div>
</div>
<div>
<ol class="steps">
<li><span><b>เปลี่ยนระบบ</b> → <b>ฟาร์มผัก</b> · กด <b>×60</b> · เปิด <b>แผงช่าง</b></span></li>
<li><span>แผงเหตุขัดข้อง กด <b>ถังน้ำต่ำ</b> ถังเหลือราว 18.6 %</span></li>
<li><span>แผง <b>รีจิสเตอร์ PLC</b> แท็บ <b>สวิตช์</b> คลิกแถว 1 <code>pump_run</code></span></li>
<li><span>ดูปั๊มเติมน้ำ P-2 เดิน แล้วหยุดเองที่ 60 %</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> Coil 1 คือการอนุญาต ไม่ใช่คำสั่งให้เดินตลอด PLC หยุดเองเมื่อถึงค่าตั้ง <code>level_sp</code> 600 = 60.0 %</div>
</div>
</div>

---

## พื้นฐานที่ 5 · รีจิสเตอร์สี่ชนิด แยกตารางกัน และเริ่มนับจาก 0

<div class="fig"><img src="img/guide/fnd_registers_th.svg" alt="แผนที่รีจิสเตอร์ของ PLC ในฟาร์มผัก ตัวหนาคือช่องที่ฟาร์มผักใช้" style="max-height:420px"></div>

เทียบง่ายๆ Coil คือสวิตช์ Discrete คือไฟสถานะ Input คือหน้าปัด Holding คือปุ่มหมุนตั้งค่า · <code>tank_level</code> 599 คือ 59.9 %

<div class="credit">คู่มือ BENTO Scene พื้นฐานที่ 5 ภาพที่ 13</div>

---

## ลองเล่น · ยกค่าตั้งแล้วดูไฟ tank_high

<div class="play">
<div>
<div class="shot"><div style="position:relative;width:fit-content;margin:0 auto"><img src="img/guide/farm_plc.webp" alt="แผงรีจิสเตอร์ PLC ของฟาร์มผัก ที่แท็บ ค่าวัด" style="max-height:420px"><svg viewBox="0 0 2160 1925" preserveAspectRatio="none" aria-hidden="true" style="position:absolute;left:0;top:0;width:100%;height:100%;max-height:none;overflow:visible"><g fill="none" stroke="#1E78FF" stroke-width="3" stroke-linejoin="round"><rect vector-effect="non-scaling-stroke" x="1650" y="288" width="469" height="79" rx="14.9"/><rect vector-effect="non-scaling-stroke" x="1647" y="360" width="220" height="42" rx="14.9"/><rect vector-effect="non-scaling-stroke" x="1632" y="400" width="505" height="499" rx="14.9"/><rect vector-effect="non-scaling-stroke" x="1647" y="244" width="188" height="42" rx="14.9"/><rect vector-effect="non-scaling-stroke" x="1647" y="209" width="158" height="42" rx="14.9"/><rect vector-effect="non-scaling-stroke" x="499" y="649" width="273" height="140" rx="14.9"/><rect vector-effect="non-scaling-stroke" x="1333" y="653" width="231" height="110" rx="14.9"/></g><g><circle fill="#1E78FF" cx="2001.8" cy="252.0" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="2001.8" y="263.8" font-size="33.5">1</text><circle fill="#1E78FF" cx="1611.0" cy="370.5" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="1611.0" y="382.3" font-size="33.5">2</text><circle fill="#1E78FF" cx="1606.5" cy="924.5" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="1606.5" y="936.2" font-size="33.5">3</text><circle fill="#1E78FF" cx="1860.5" cy="218.5" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="1860.5" y="230.3" font-size="33.5">4</text><circle fill="#1E78FF" cx="1621.5" cy="183.5" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="1621.5" y="195.3" font-size="33.5">5</text><circle fill="#1E78FF" cx="473.5" cy="623.5" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="473.5" y="635.3" font-size="33.5">6</text><circle fill="#1E78FF" cx="1297.0" cy="708.0" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="1297.0" y="719.8" font-size="33.5">7</text></g></svg></div></div>
<div class="credit">ภาพจาก BENTO Scene · คู่มือ BENTO Scene พื้นฐานที่ 5 ภาพที่ 12 · ① แท็บค่าตั้ง ค่าวัด สถานะ สวิตช์ ③ ตาราง ⑦ การ์ดถัง = Input 3 ÷ 10</div>
</div>
<div>
<ol class="steps">
<li><span>แท็บ <b>สวิตช์</b> ดูว่า <code>pump_run</code> เป็น 1 (ถ้ายังเป็น 0 คลิกที่แถว)</span></li>
<li><span>แท็บ <b>ค่าตั้ง</b> ดับเบิลคลิก <code>level_sp</code> พิมพ์ 950 กด Enter</span></li>
<li><span>แท็บ <b>สถานะ</b> รอ <code>tank_high</code> เป็น 1 แล้วลองคลิกมัน</span></li>
<li><span>คืนค่า <code>level_sp</code> 600 และ <code>pump_run</code> 0 เอง</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ค่าตั้งเปลี่ยนพฤติกรรม PLC ทันที · Discrete มาจากระบบ แก้จากแผงไม่ได้ · รีเซ็ตระบบไม่คืนค่ารีจิสเตอร์</div>
</div>
</div>

---

## พื้นฐานที่ 6 · ปุ่มเกือบทุกปุ่มกดลองได้ ยกเว้นสามอย่าง

<div class="shot"><div style="position:relative;width:fit-content;margin:0 auto"><img src="img/guide/bs_board_b35.webp" alt="แถวใต้แถบบน ปุ่มดูภาพอยู่ครบในแถว" style="max-height:150px"><svg viewBox="0 0 2160 255" preserveAspectRatio="none" aria-hidden="true" style="position:absolute;left:0;top:0;width:100%;height:100%;max-height:none;overflow:visible"><g fill="none" stroke="#1E78FF" stroke-width="3" stroke-linejoin="round"><rect vector-effect="non-scaling-stroke" x="17" y="107" width="202" height="48" rx="14.9"/><rect vector-effect="non-scaling-stroke" x="231" y="107" width="84" height="48" rx="14.9"/><rect vector-effect="non-scaling-stroke" x="345" y="105" width="178" height="52" rx="14.9"/><rect vector-effect="non-scaling-stroke" x="1355" y="105" width="56" height="52" rx="14.9"/><rect vector-effect="non-scaling-stroke" x="1404" y="105" width="56" height="52" rx="14.9"/><rect vector-effect="non-scaling-stroke" x="1453" y="105" width="88" height="52" rx="14.9"/><rect vector-effect="non-scaling-stroke" x="1469" y="105" width="88" height="52" rx="14.9"/><rect vector-effect="non-scaling-stroke" x="1551" y="103" width="162" height="56" rx="14.9"/><rect vector-effect="non-scaling-stroke" x="1705" y="103" width="148" height="56" rx="14.9"/><rect vector-effect="non-scaling-stroke" x="1849" y="103" width="289" height="56" rx="14.9"/></g><g><circle fill="#1E78FF" cx="168.5" cy="71.0" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="168.5" y="82.8" font-size="33.5">1</text><circle fill="#1E78FF" cx="273.0" cy="188.0" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="273.0" y="199.8" font-size="33.5">2</text><circle fill="#1E78FF" cx="434.0" cy="72.0" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="434.0" y="83.8" font-size="33.5">3</text><circle fill="#1E78FF" cx="1383.0" cy="190.0" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="1383.0" y="201.8" font-size="33.5">4</text><circle fill="#1E78FF" cx="1432.0" cy="72.0" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="1432.0" y="83.8" font-size="33.5">5</text><circle fill="#1E78FF" cx="1519.0" cy="69.0" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="1519.0" y="80.8" font-size="33.5">6</text><circle fill="#1E78FF" cx="1491.0" cy="193.0" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="1491.0" y="204.8" font-size="33.5">7</text><circle fill="#1E78FF" cx="1632.0" cy="192.0" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="1632.0" y="203.8" font-size="33.5">8</text><circle fill="#1E78FF" cx="1779.0" cy="70.0" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="1779.0" y="81.8" font-size="33.5">9</text><circle fill="#1E78FF" cx="1993.0" cy="70.0" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="1993.0" y="81.8" font-size="33.5">10</text></g></svg></div></div>

<div class="cols" style="margin-top:.4em">
<div style="font-size:.7em;line-height:1.5">

① โบรกเกอร์ MQTT ② PLC ③ ปกติทั้งหมด (ความน่าเชื่อถืออุปกรณ์) ④ ซูมออก ⑤ ซูมเข้า ⑥ หมุนซ้าย Q ⑦ หมุนขวา E ⑧ มุมเริ่มต้น ⑨ ดูทั้งระบบ ⑩ ป้าย ทั้งหมด เฉพาะค่า ซ่อน (แป้น L)

</div>
<div class="c45">
<div class="warn"><b>กดแล้วมีผลจริง</b> ① บันทึกหน้าตั้งค่าเครือข่าย บอร์ดหลุด ② ปิดแท็บ ระบบหยุด ③ รีเซ็ตระบบ ไม่คืนค่ารีจิสเตอร์</div>
</div>
</div>

<div style="margin-top:.6em;font-size:.82em"><b>แป้นลัดที่ใช้บ่อย</b> &nbsp; <span class="kbd">L</span> ป้าย &nbsp; <span class="kbd">Q</span> <span class="kbd">E</span> หมุนภาพ &nbsp; <span class="kbd">B</span> โหมดสร้าง &nbsp; <span class="kbd">Cmd+1</span> <span class="kbd">Cmd+2</span> <span class="kbd">Cmd+3</span> พับแผงซ้าย ล่าง ขวา &nbsp; <span class="kbd">Esc</span> ปิดกล่อง</div>

<div class="credit">ภาพจาก BENTO Scene · คู่มือ BENTO Scene พื้นฐานที่ 6 ภาพที่ 14</div>

---

## ลองเล่น · หาปุ่มจากงานที่ต้องทำ โดยไม่ดูตาราง

<div class="play">
<div>
<div class="shot"><img src="img/guide/bs_board.webp" alt="หน้าต่าง BENTO Scene ถังน้ำเล็กเมื่อเปิดแผงช่าง" style="max-height:420px"></div>
<div class="credit">ภาพจาก BENTO Scene · คู่มือ BENTO Scene พื้นฐานที่ 2 ภาพที่ 6</div>
</div>
<div>
<ol class="steps">
<li><span>ให้การ์ดเหลือแค่ตัวเลข</span></li>
<li><span>หมุนภาพไปมุมที่ 3 แล้วกลับมุมเริ่มต้น</span></li>
<li><span>หยุดรายการข้อความ แล้วเปิด <code>tiny/tank</code> หนึ่งแถว</span></li>
<li><span>พับแผงทั้งสามด้วยแป้นลัด แล้วกางกลับ</span></li>
<li><span>เล่น <b>ปั๊มค้าง ไม่ยอมเดิน</b> แล้ว <b>รีเซ็ตระบบ</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> แป้น L · แป้น E สองครั้ง · ปุ่มสองขีด · Cmd+1 Cmd+2 Cmd+3 · ปุ่มเหตุเปลี่ยนสีแล้วกลับปกติ</div>
</div>
</div>

---

## พื้นฐานที่ 7 · BENTO IDE คือโต๊ะช่างสามโซน: เขียน · ลอง · ติดตั้ง

<div class="shot"><div style="position:relative;width:fit-content;margin:0 auto"><img src="img/guide/ide_export_ide_th_03_editor_main_py.webp" alt="BENTO IDE: แถบบน ตัวแก้โค้ด และ Terminal" style="max-height:400px"><svg viewBox="0 0 1600 1000" preserveAspectRatio="none" aria-hidden="true" style="position:absolute;left:0;top:0;width:100%;height:100%;max-height:none;overflow:visible"><g fill="none" stroke="#1E78FF" stroke-width="3" stroke-linejoin="round"><rect vector-effect="non-scaling-stroke" x="541" y="5" width="312" height="44" rx="13.8"/><rect vector-effect="non-scaling-stroke" x="1071" y="9" width="92" height="36" rx="13.8"/><rect vector-effect="non-scaling-stroke" x="1359" y="5" width="234" height="44" rx="13.8"/><rect vector-effect="non-scaling-stroke" x="1085" y="91" width="200" height="40" rx="13.8"/><rect vector-effect="non-scaling-stroke" x="2" y="752" width="1596" height="219" rx="13.8"/></g><g><circle fill="#1E78FF" cx="619.0" cy="82.3" r="23.0"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="619.0" y="93.3" font-size="31.0">1</text><circle fill="#1E78FF" cx="1047.4" cy="68.6" r="23.0"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="1047.4" y="79.5" font-size="31.0">2</text><circle fill="#1E78FF" cx="1417.5" cy="82.3" r="23.0"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="1417.5" y="93.3" font-size="31.0">3</text><circle fill="#1E78FF" cx="1308.6" cy="154.6" r="23.0"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="1308.6" y="165.5" font-size="31.0">4</text><circle fill="#1E78FF" cx="401.0" cy="718.7" r="23.0"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="401.0" y="729.6" font-size="31.0">5</text></g></svg></div></div>

<div style="font-size:.72em">① Flow Blocks Python C ② Welcome เลือกบอร์ดก่อน ③ Connect ④ Compile · Run on Emulator ⑤ TERMINAL · โค้ดชุดเดียวกันทั้งสามโซน</div>

<div class="credit">ภาพจาก BENTO IDE · คู่มือ BENTO Scene พื้นฐานที่ 7 ภาพที่ 15</div>

---

## ลองเล่น · รอบเดียวครบสามโซน (ไม่ต้องมีบอร์ด ไม่ต้องเปิด Scene)

<div class="play">
<div>
<div class="shot"><div style="position:relative;width:fit-content;margin:0 auto"><img src="img/guide/ide_own_ed30_ide_toolbar_th.webp" alt="แถบเครื่องมือของ BENTO IDE" style="max-height:70px"><svg viewBox="0 0 1440 150" preserveAspectRatio="none" aria-hidden="true" style="position:absolute;left:0;top:0;width:100%;height:100%;max-height:none;overflow:visible"><g fill="none" stroke="#1E78FF" stroke-width="3" stroke-linejoin="round"><rect vector-effect="non-scaling-stroke" x="5" y="55" width="162" height="38" rx="12.4"/><rect vector-effect="non-scaling-stroke" x="195" y="55" width="125" height="39" rx="12.4"/><rect vector-effect="non-scaling-stroke" x="337" y="57" width="90" height="34" rx="12.4"/><rect vector-effect="non-scaling-stroke" x="555" y="57" width="132" height="34" rx="12.4"/><rect vector-effect="non-scaling-stroke" x="869" y="57" width="142" height="34" rx="12.4"/><line vector-effect="non-scaling-stroke" x1="167.0" y1="55.0" x2="475.9" y2="50.0"/><line vector-effect="non-scaling-stroke" x1="320.0" y1="94.0" x2="451.0" y2="98.6"/></g><g><circle fill="#1E78FF" cx="496.6" cy="49.7" r="20.7"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="496.6" y="59.5" font-size="27.9">1</text><circle fill="#1E78FF" cx="471.7" cy="99.3" r="20.7"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="471.7" y="109.1" font-size="27.9">2</text><circle fill="#1E78FF" cx="359.5" cy="121.0" r="20.7"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="359.5" y="130.8" font-size="27.9">3</text><circle fill="#1E78FF" cx="717.0" cy="74.0" r="20.7"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="717.0" y="83.8" font-size="27.9">4</text><circle fill="#1E78FF" cx="1041.0" cy="74.0" r="20.7"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="1041.0" y="83.8" font-size="27.9">5</text></g></svg></div></div>
<div style="height:10px"></div>
<div class="shot"><div style="position:relative;width:fit-content;margin:0 auto"><img src="img/guide/ide_export_ide_th_06_emulator_live.webp" alt="Emulator กำลังรัน BENTO App ที่ส่งออกจาก Scene" style="max-height:300px"><svg viewBox="0 0 1600 1000" preserveAspectRatio="none" aria-hidden="true" style="position:absolute;left:0;top:0;width:100%;height:100%;max-height:none;overflow:visible"><g fill="none" stroke="#1E78FF" stroke-width="3" stroke-linejoin="round"><rect vector-effect="non-scaling-stroke" x="1038" y="96" width="523" height="44" rx="13.8"/><rect vector-effect="non-scaling-stroke" x="939" y="190" width="600" height="370" rx="13.8"/><circle cx="1572" cy="117" r="20"/><line vector-effect="non-scaling-stroke" x1="1557.9" y1="102.9" x2="1514.8" y2="59.8"/></g><g><circle fill="#1E78FF" cx="1004.7" cy="107.0" r="23.0"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="1004.7" y="117.9" font-size="31.0">1</text><circle fill="#1E78FF" cx="905.7" cy="375.0" r="23.0"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="905.7" y="385.9" font-size="31.0">2</text><circle fill="#1E78FF" cx="1498.5" cy="43.5" r="23.0"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="1498.5" y="54.4" font-size="31.0">3</text></g></svg></div></div>
<div class="credit">ภาพจาก BENTO IDE · คู่มือ BENTO Scene พื้นฐานที่ 7 ภาพที่ 16–17</div>
</div>
<div>
<ol class="steps">
<li><span><b>Welcome</b> เลือก Eva Kit (ยังไม่ต้องเสียบบอร์ด)</span></li>
<li><span><b>Examples</b> ค้น <a href="https://ide.bentoedge.com/?example=tiny-tank" target="_blank"><code>tiny-tank</code></a> แล้วเปิด</span></li>
<li><span><b>Compile</b> แล้ว <b>Run on Emulator</b> (Ctrl+Enter)</span></li>
<li><span><b>Stop</b> แล้ว <b>Save Project</b> ได้ .zip</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> คอมไพล์ผ่านพร้อมขนาดเป็นไบต์ · จอขึ้นป้าย SIM · Terminal ขึ้น <code>Set SCENE_IP first</code> ถูกแล้ว ยังไม่ได้ต่อ Scene</div>
</div>
</div>

---

## พื้นฐานที่ 8 · คำสั่งที่ไม่มีคำตอบ คือคำสั่งที่ยังไม่สำเร็จ

<div class="fig"><img src="img/guide/fnd_cmd_ack_tank_th.svg" alt="สามขั้นของคำสั่งที่ตรวจผลได้: ส่งคำสั่ง รอคำตอบ ดูผลจริง" style="max-height:340px"></div>

<div class="cols">
<div><div class="warn">คำสั่ง<b>ห้าม</b>เป็น retained</div></div>
<div><div class="think">บอร์ดเป็นชั้นป้องกันที่<b>สอง</b> ปุ่มหยุดฉุกเฉินต้องทำงานได้โดยไม่มีบอร์ด</div></div>
</div>

<div class="credit">คู่มือ BENTO Scene พื้นฐานที่ 8 ภาพที่ 18</div>

---

## ลองเล่น · คำตอบที่หลอกตา: ปั๊มตอบว่าเปิด แต่ระดับน้ำลดลง

<div class="play">
<div>
<div class="shot"><div style="position:relative;width:fit-content;margin:0 auto"><img src="img/guide/bs_window.webp" alt="กรอบสีเหลืองบอกว่าตอนนี้ใครเชื่อมต่อได้ และเข้ารหัสหรือไม่" style="max-height:420px"><svg viewBox="0 0 2160 1861" preserveAspectRatio="none" aria-hidden="true" style="position:absolute;left:0;top:0;width:100%;height:100%;max-height:none;overflow:visible"><g fill="none" stroke="#1E78FF" stroke-width="3" stroke-linejoin="round"><rect vector-effect="non-scaling-stroke" x="42" y="211" width="397" height="120" rx="14.9"/></g><g><circle fill="#1E78FF" cx="471.0" cy="271.0" r="24.8"/><text fill="#fff" font-weight="700" text-anchor="middle" font-family="sans-serif" x="471.0" y="282.8" font-size="33.5">1</text></g></svg></div></div>
<div class="credit">ภาพจาก BENTO Scene · คู่มือ BENTO Scene พื้นฐานที่ 8 ภาพที่ 19 · ① กรอบสีเหลือง: MQTT เปิดเฉพาะเครื่องนี้ และไม่เข้ารหัส</div>
</div>
<div>
<ol class="steps">
<li><span>ถังน้ำเล็กที่ ×10 · เปิด <b>แผงช่าง</b> · อ่านกรอบสีเหลือง</span></li>
<li><span>กด <b>ปั๊มค้าง ไม่ยอมเดิน</b></span></li>
<li><span>ดู <code>tiny/pump/state</code> และ <code>level</code> ใน <code>tiny/tank</code></span></li>
<li><span>กด <b>รีเซ็ตระบบ</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ถ้าบอร์ดสั่งเปิดไว้ คำตอบยังเป็น <code>{"on":1}</code> แต่ <code>level</code> ลดลง โปรแกรมที่ดูผลจริงเท่านั้นที่เตือนได้</div>
</div>
</div>

---

## เรื่องไหนลงลึกต่อในคาบไหน

<div class="cards anim-in">
<div class="card" style="background:#546e7a"><b>คาบ 1 · คาบ 5</b>7 ปุ่มของ BENTO IDE<br>Program to Device ครั้งแรก · HMI Studio</div>
<div class="card" style="background:#ef6c00"><b>คาบ 4</b>1 topic · 2 publish/subscribe<br>3 JSON · 8 คำสั่งที่ตรวจผลได้ + MQTTs (MQTT แบบเข้ารหัส)</div>
<div class="card" style="background:#124e78"><b>คาบ 6</b>4 PLC และ Modbus TCP<br>5 รีจิสเตอร์สี่ชนิด บน reTerminal</div>
<div class="card" style="background:#5e35b1"><b>คาบ 8</b>0 บทเรียนที่ 0<br>6 ปุ่มและแผงของ Scene · จับคู่บอร์ด</div>
</div>

<div class="timeline" style="margin-top:1em">
<div style="flex:1;background:#2e7d32"><b>คาบ 0</b>ภาพใหญ่ เก้าเรื่อง</div>
<div style="flex:1;background:#546e7a"><b>คาบ 1</b>ปุ่ม IDE จริง</div>
<div style="flex:1;background:#ef6c00"><b>คาบ 4</b>MQTT MQTTs</div>
<div style="flex:1;background:#546e7a"><b>คาบ 5</b>HMI Studio</div>
<div style="flex:1;background:#124e78"><b>คาบ 6</b>Modbus TCP</div>
<div style="flex:1;background:#5e35b1"><b>คาบ 8</b>ลงมือ Scene</div>
</div>

<div class="goal">เจอคำไหนในคาบหน้าแล้วนึกไม่ออก กลับมาเปิดหน้า "ภาพใหญ่ในภาพเดียว" ของคาบนี้ได้เสมอ</div>

<div class="credit">ทุกคาบใช้คำเดียวกับคู่มือ BENTO Scene</div>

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

<div class="goal">ตอบได้ 7 ข้อขึ้นไป พร้อมสำหรับคาบ 1 · ยังไม่ได้ ไม่เป็นไร ทุกข้อมีคาบลงลึกรออยู่</div>

---

<!-- clip:begin -->
## คลิปประจำสัปดาห์ที่ 0 · คลิปลงมือ

<div class="clip"><b>โจทย์</b> เล่าให้เพื่อนที่ยังไม่เคยเปิด Scene ฟังว่าคุณต่อ <a href="https://ide.bentoedge.com/?example=tiny-tank" target="_blank">tiny-tank</a> บน BENTO Emulator เข้า Scene ได้อย่างไร แถวไหนในแผงข้อความ MQTT ที่บอกว่าคำสั่งไปถึงแล้ว และเติมโค้ดตรงไหนให้ปั๊มเปิดเองเมื่อน้ำต่ำ · 2–3 นาที แนวตั้ง 9:16 ส่งก่อนคาบ 1</div>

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
<div class="shot"><img src="img/guide/bs_board.webp" alt="Scene ถังน้ำเล็กขณะบอร์ดจำลองต่ออยู่และสั่งปั๊ม P-1 ให้เดิน" style="max-height:250px;background:#fff"></div>
<div class="credit">ภาพจากคู่มือ: บอร์ดจำลองต่อ Scene บนเครื่องเดียวกัน</div>
</div>
</div>

<div class="tip">ทุกคลิปมีแก่นที่พูดถูก ตัวอย่างจากสายของคุณ และประโยคปิด "สิ่งที่ฉันเพิ่งเข้าใจ" หรือ "สิ่งที่ยังสงสัย" · ใช้เครื่องมือ AI ทำภาพ เสียง บทได้ · ห้ามมีรหัส Wi-Fi ความลับ หรือข้อมูลส่วนตัวของคนอื่น · <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/clips/README_th.md" target="_blank">กติกาเต็ม</a></div>

---

<!-- clip:end -->

<!-- videos:begin -->
## ดูเพิ่ม: วิดีโอสั้นช่วยให้เห็นภาพ (1/2)

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/jTeJxQFD8Ak" title="What is MQTT | MQTT Essentials Part 1" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>What is MQTT | MQTT Essentials Part 1</b><br>ช่อง HiveMQ · ราว 6 นาที<br><a href="https://www.youtube.com/watch?v=jTeJxQFD8Ak" target="_blank" rel="noopener">youtube.com/watch?v=jTeJxQFD8Ak</a></p>
<p><b>ดูอะไร:</b> ดูว่า broker นั่งอยู่ตรงกลาง แล้วผู้ส่งกับผู้รับไม่ต้องรู้จักกันเลย</p>
<p><b>ดูแล้วตอบ:</b> ถ้าบอร์ดของเราส่งค่าอุณหภูมิขึ้น broker แล้วมีสามแอปอยากอ่าน บอร์ดต้องส่งกี่ครั้ง เพราะอะไร</p>
</div>
</div>
<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/ReTtgzN-Dmc" title="What is a PLC? (90 sec)" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>What is a PLC? (90 sec)</b><br>ช่อง RealPars · ราว 2 นาที<br><a href="https://www.youtube.com/watch?v=ReTtgzN-Dmc" target="_blank" rel="noopener">youtube.com/watch?v=ReTtgzN-Dmc</a></p>
<p><b>ดูอะไร:</b> สังเกตวงจร อ่านอินพุต คิด สั่งเอาต์พุต ที่ PLC ทำซ้ำไม่หยุด</p>
<p><b>ดูแล้วตอบ:</b> PLC ในหน้างานของเราทำหน้าที่อะไร และทำไมโรงงานยังไว้ใจ PLC มากกว่าบอร์ดทดลอง</p>
</div>
</div>

---

## ดูเพิ่ม: วิดีโอสั้นช่วยให้เห็นภาพ (2/2)

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/cj3h3Fb10QY" title="What is JSON? (Explained in 5 minutes)" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>What is JSON? (Explained in 5 minutes)</b><br>ช่อง Hostinger Academy · ราว 6 นาที<br><a href="https://www.youtube.com/watch?v=cj3h3Fb10QY" target="_blank" rel="noopener">youtube.com/watch?v=cj3h3Fb10QY</a></p>
<p><b>ดูอะไร:</b> ดูว่า JSON คือคู่ชื่อกับค่า ที่ทั้งคนและโปรแกรมอ่านได้</p>
<p><b>ดูแล้วตอบ:</b> ลองเขียนข้อความ JSON หนึ่งก้อนที่บอกชื่ออุปกรณ์ ค่าที่วัด และหน่วย ให้คนอื่นอ่านแล้วเข้าใจทันที</p>
</div>
</div>

---

<!-- videos:end -->

## สรุปท้ายคาบ (5 นาที)

<div class="cols">
<div>

```
s00 | ลองเล่น _/9 | ทบทวน _/9 | มั่นใจ _/5 | ยังงง: ___ | คาบ 1 จะถาม: ___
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

**ก่อนคาบ 1**
- ทำกิจกรรมที่ยังค้างให้ครบ
- ตอบทบทวน 9 ข้อ
- ส่งคลิปลงมือของคาบนี้
- เตรียม reTerminal กับสายที่ส่งข้อมูลได้

</div>

</div>
</div>

---

<!-- _class: sec -->

# เจอกันคาบ 1

<div class="lead">คาบหน้า: จอ Smart HMI ตัวแรกบน Eva Kit และ reTerminal ต่อจากวงจรที่เราเพิ่งทำวันนี้</div>
