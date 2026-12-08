---
marp: true
theme: default
paginate: true
transition: fade
header: "[หน้าหลักคอร์ส](../index.html#s10)"
title: "คาบที่ 10 ภารกิจ Scene และ Smart HMI: Embedded Systems Integration"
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
.vocab { display:grid; grid-template-columns:repeat(5,1fr); gap:12px; }
.vocab .tile img { height:110px; }
.vocab .tile svg { width:100%; height:110px; background:#fff; border-radius:8px; }
.hw3 .vid { padding:6px 8px; margin:.3em 0; }
.hw3 .vid iframe { width:208px; height:117px; }
.hw3 .vid div { font-size:.62em; }
</style>

<!-- _class: cover -->
<!-- _paginate: false -->

![bg right:44% vertical contain](img/ex/hmi-machine-control-scene-mid.webp)
![bg contain](img/guide/mission_tab_pass.webp)

# คาบ 10 ภารกิจของหน้างาน + ปรับ Smart HMI

## ให้ Scene ตัดสิน แล้วปรับจอให้คนหน้างานใช้ได้จริง

> **แก้จอทีละอย่าง แล้วให้ Scene ตรวจซ้ำทุกครั้ง**

<span class="dev scene">BENTO Scene</span> <span class="dev ret">reTerminal</span> <span class="dev eva">Eva Kit</span> (ความสามารถเพิ่มเติม)

Embedded Systems Integration คาบ 10 / 15

---

## วันนี้ทำอะไร

<div class="think" style="margin-top:0;font-size:.76em"><b>ทำไม:</b> ร้านกาแฟตั้งจอเตือนตู้แช่ไว้ จอขึ้นเตือนจริง แต่ระบบเฝ้าระวังไม่เห็นเหตุ เพราะชื่อคำเตือนที่บอร์ดส่งสะกดผิดตัวเดียว วันนี้จอของเรามีกรรมการสองคน: <b>ภารกิจ</b> ของ Scene ดูว่าบอร์ดเตือนทันเวลาไหม และ<b>มาตรฐาน Smart HMI 13 ข้อ</b> ดูว่าโค้ดไม่ส่งค่าจำลองแทนค่าจริงและไม่ฝังรหัสผ่าน</div>

<div class="shot"><img src="img/steps/s10/s10-crop-fail-banner.webp" alt="การ์ดภารกิจของ Scene ขึ้น Fail เพราะบอร์ดไม่ได้รายงานชื่อคำเตือน fridge_door_open" style="max-height:100px"></div>
<div class="credit">ภาพจาก BENTO Scene การ์ดภารกิจ fridge_door ของ hmi-pos-scene-basic (ร้านกาแฟ)</div>

---

## วันนี้ทำอะไร (ต่อ)

<div class="tiles anim-in" style="grid-template-columns:repeat(3,1fr);gap:8px">
<div class="tile" style="display:flex;gap:8px"><img src="img/course/s10-pos-door-unchanged.webp" alt="แท็บภารกิจของ Scene ขึ้นผ่าน ภารกิจประตูตู้แช่เปิดค้าง" style="width:120px;height:auto;flex:none;object-fit:contain;background:#0d1117;align-self:flex-start"><div><b class="t">กิจกรรม 1 ให้ Scene ตัดสิน แล้วทำให้ไม่ผ่าน</b>ตัวอย่างระดับกลางของสายเรา เช่น <code>hmi-pos-scene-mid</code><br>ใช้จริง: ร้านกาแฟรู้ว่าตู้แช่เปิดค้างก่อนนมเสีย</div></div>
<div class="tile" style="display:flex;gap:8px"><img src="img/guide/bs_modbus.webp" alt="ฟาร์มผักกับแผงรีจิสเตอร์ PLC แท็บค่าวัด" style="width:120px;height:auto;flex:none;object-fit:contain;background:#0d1117;align-self:flex-start"><div><b class="t">กิจกรรม 2 อ่านค่า PLC ให้ตรงกันสามที่</b><code>modbus-register-browser</code> (อ่านใน Emulator เท่านั้น)<br>ใช้จริง: ช่างเทียบตัวเลขบนจอกับตู้ PLC ก่อนเชื่อตัวเลข</div></div>
<div class="tile" style="display:flex;gap:8px"><img src="img/guide/hmi_check_fixed.webp" alt="รายงานตรวจ BENTO App ตามมาตรฐาน 13 ข้อ" style="width:120px;height:auto;flex:none;object-fit:contain;background:#0d1117;align-self:flex-start"><div><b class="t">กิจกรรม 3 ตรวจจอ เฉพาะข้อที่เปลี่ยน</b>เมนูตรวจ 13 ข้อของ Scene<br>ใช้จริง: ตรวจจอก่อนส่งมอบให้ลูกค้า</div></div>
<div class="tile" style="display:flex;gap:8px"><img src="img/course/s09-studio-edit.webp" alt="HMI Studio จอเครื่องอัด PR-1" style="width:120px;height:auto;flex:none;object-fit:contain;background:#0d1117;align-self:flex-start"><div><b class="t">กิจกรรม 4 ปรับจอใน HMI Studio</b>ใช้ภาษาสถานะกับจอของสายเรา<br>ใช้จริง: คนหน้างานอ่านตัวเลขสำคัญได้จากอีกฝั่งห้อง</div></div>
<div class="tile" style="background:#fff8e1;border-color:#ffe082"><b class="t">งานรวม ผ่านกรรมการทั้งสองคน</b>จอที่ปรับเองผ่านภารกิจเดิม และผลตรวจครั้งที่สองไม่แย่ลง<br>ใช้จริง: ส่งมอบจอพร้อมหลักฐานว่าเตือนทันเวลา</div>
<div class="tile" style="display:flex;gap:8px"><img src="img/ex/hmi-machine-control-scene-mid.webp" alt="จอเครื่องอัด PR-1 ของตัวอย่าง hmi-machine-control-scene-mid" style="width:120px;height:auto;flex:none;object-fit:contain;background:#0d1117;align-self:flex-start"><div><b class="t">โค้ชสาธิต ม่านแสงหยุดเครื่องอัด</b><code>hmi-machine-control-scene-mid</code> (อ่านใน Emulator เท่านั้น)<br>ใช้จริง: เครื่องต้องหยุดก่อนมือคนถึง</div></div>
</div>

---

## วันนี้ทำอะไร (ต่อ 2)

<div class="tip" style="font-size:.7em"><b>เริ่มตรงไหนก็ได้</b> ชอบลงมือ: เปิด <a href="https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid" target="_blank"><code>hmi-machine-control-scene-mid</code></a> กด <b>Open in Python</b> แล้ว <b>Run on Emulator</b> ได้เลย ยังไม่มี Scene ก็รันได้ (ป้าย SIM)<br>ชอบอ่านหลัก: อ่านหน้า "LVGL ขั้น 8 ต่อ: ภาษาสถานะ สี จังหวะ คำ และเสียงตรงกันทุกช่องทาง" ก่อน<br>ชอบดูตัวอย่าง: ปลายทางของวันนี้อยู่ในหน้า "งานรวม (ระดับ 5): ผ่านกรรมการทั้งสองคน"</div>
<!-- emu-ok: a ตัวอย่าง mid เป็นของ Dev Kit ไม่มีบนบอร์ดของผู้เรียน อ่านใน Emulator เท่านั้น -->

<div class="timeline">
<div style="flex:10;background:#546e7a"><b>0:00</b>คลิปเพื่อน</div>
<div style="flex:15;background:#5e35b1"><b>0:10</b>ปูพื้น</div>
<div style="flex:60;background:#1e88e5"><b>0:25</b>กิจกรรม 1 → 2 ภารกิจ และ PLC</div>
<div style="flex:10;background:#ff9f1c"><b>1:25</b>พัก</div>
<div style="flex:45;background:#00897b"><b>1:35</b>กิจกรรม 3 → 4 ตรวจ และ Studio</div>
<div style="flex:25;background:#c62828"><b>2:20</b>งานรวม + ด่าน</div>
<div style="flex:15;background:#37474f"><b>2:45</b>สรุป</div>
</div>

<p style="font-size:.7em;margin:.3em 0"><b>ลงบอร์ด reTerminal</b> ทำเองทุกกิจกรรม รวมขั้นต่อ Scene จนป้ายเป็น <b>LIVE</b> และต่อ PLC บอร์ดมีปัญหา: Run on Emulator (โค้ชสาธิตเฉพาะตอนบอร์ดของคุณใช้ไม่ได้)</p>

<div class="credit">ภาพภารกิจจาก BENTO Scene 0.7.3 ตัวอย่างที่ Eva ไม่มีอ่านใน Emulator เท่านั้น ใบงาน sessions/s10-scene-missions/README.md</div>

<div class="shot"><img src="img/steps/s10/s10-crop-run-toolbar.webp" alt="แถบปุ่ม Compile กับ Run on Emulator ของ BENTO IDE ที่ใช้รันตัวอย่าง" style="max-height:100px"></div>
<div class="credit">ภาพจาก BENTO IDE แถบ Run on Emulator ของตัวอย่าง hmi-machine-control-scene-mid</div>

---

## คำศัพท์ 5 คำ

<div class="vocab">
<div class="tile"><img src="img/guide/gateway_status_th.svg" alt="บอร์ดตัดสินเอง แล้วรายงานทาง gateway/status" style="background:#fff;object-fit:contain"><b class="t">ชื่อคำเตือน</b>คำสั้นที่บอร์ดใส่ในรายการ <code>alarms</code> ของ <code>gateway/status</code> เช่น <code>fridge_door_open</code> ภารกิจตรวจจากชื่อนี้</div>
<div class="tile"><img src="img/course/s10-pos-door-edit.webp" alt="การ์ดภารกิจไม่ผ่าน มีบรรทัดค่าตอนตัดสิน" style="object-fit:contain;background:#1c232c"><b class="t">ค่าตอนตัดสิน</b>บรรทัดในการ์ดภารกิจที่บอกว่า Scene เห็นค่าอะไรตอนตัดสิน อ่านก่อนเดาว่าทำไมไม่ผ่าน</div>
<div class="tile"><svg viewBox="0 0 200 110" role="img" aria-label="ป้ายสถานะสี่ระดับ ปกติสีเทา เฝ้าดูสีเหลือง เตือนสีส้ม อันตรายสีแดง"><rect x="10" y="10" width="85" height="38" rx="19" fill="#78909c"/><text x="52" y="35" font-size="16" font-weight="700" fill="#fff" text-anchor="middle">ปกติ</text><rect x="105" y="10" width="85" height="38" rx="19" fill="#f9a825"/><text x="147" y="35" font-size="16" font-weight="700" fill="#fff" text-anchor="middle">เฝ้าดู</text><rect x="10" y="60" width="85" height="38" rx="19" fill="#ef6c00"/><text x="52" y="85" font-size="16" font-weight="700" fill="#fff" text-anchor="middle">เตือน</text><rect x="105" y="60" width="85" height="38" rx="19" fill="#c62828"/><text x="147" y="85" font-size="16" font-weight="700" fill="#fff" text-anchor="middle">อันตราย</text></svg><b class="t">ภาษาสถานะ</b>สี จังหวะไฟ คำ และเสียงบอกสถานะเดียวกัน ค่าปกติเป็นสีเทา สีมีไว้บอกสิ่งผิดปกติ</div>
<div class="tile"><img src="img/guide/fnd_registers_th.svg" alt="รีจิสเตอร์สี่ตารางของ PLC" style="background:#fff;object-fit:contain"><b class="t">รีจิสเตอร์ PLC</b>ช่องตัวเลขในตู้ PLC บางช่องเก็บเป็นสิบเท่า เลข 599 ในช่องระดับถังคือ 59.9 %</div>
<div class="tile"><img src="img/guide/hmi_check_fixed.webp" alt="รายงานตรวจ BENTO App ตามมาตรฐาน 13 ข้อ"><b class="t">ตรวจตอนรัน</b>ข้อ 10–13 ของมาตรฐานที่อ่านจากโค้ดไม่ได้ ต้องรันจริงแล้วเก็บหลักฐานเอง ยังไม่ใช่ ผ่าน</div>
</div>

<div class="credit">ภาพจาก BENTO Scene และแผนภาพของคอร์ส</div>

<div class="shot"><img src="img/steps/s10/s10-crop-dots-vocab.webp" alt="การ์ดภารกิจไม่ผ่าน เลข 1 ที่ชื่อคำเตือน fridge_door_open เลข 2 ที่บรรทัดค่าตอนตัดสิน" style="max-height:100px"></div>
<div class="credit">ภาพจาก BENTO Scene การ์ดภารกิจ fridge_door ของ hmi-pos-scene-basic (ร้านกาแฟ) เป็นตัวแทน ชื่อคำเตือนในภาพคือ fridge_door_open</div>
<div class="dots">

① `fridge_door_open` → ชื่อที่การ์ดภารกิจรอ (ภาพ ①)
② `alarms` → ค่าตอนตัดสินอ่านจากรายการนี้ (ภาพ ②)

</div>

---

## สายโซ่ของวันนี้: Scene ตัดสินภารกิจ จอ reTerminal รายงานกลับ

<div class="fig">
<svg viewBox="0 0 1100 430" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:400px" role="img" aria-label="สายโซ่ของคอร์ส I/O ไป Eva Kit ไปจอ reTerminal แล้วไป BENTO Scene วันนี้ทำสองกล่องท้าย Scene ส่งค่าทาง MQTT และรีจิสเตอร์ทาง Modbus ไปจอ จอตัดสินเองแล้วส่งชื่อคำเตือนทาง gateway/status กลับไป ภารกิจของ Scene ตรวจว่าชื่อมาทันเวลาไหม และการตรวจ 13 ข้ออ่านไฟล์ main.py">
<rect x="10" y="2" width="1080" height="56" rx="12" fill="#f4f8fc" stroke="#cfd8dc"/>
<g font-size="15" font-weight="700" text-anchor="middle">
<rect x="20" y="10" width="240" height="40" rx="8" fill="#f5f5f5" stroke="#b0bec5" stroke-width="2" stroke-dasharray="5 4"/><text x="140" y="36" fill="#90a4ae">I/O ปุ่ม ลูกบิด เซนเซอร์</text>
<rect x="290" y="10" width="240" height="40" rx="8" fill="#f5f5f5" stroke="#b0bec5" stroke-width="2" stroke-dasharray="5 4"/><text x="410" y="36" fill="#90a4ae">Eva Kit (เพิ่มเติม 4)</text>
<rect x="560" y="10" width="240" height="40" rx="8" fill="#e0f2f1" stroke="#00897b" stroke-width="2.5"/><text x="680" y="36" fill="#00695c">จอ HMI บน reTerminal</text>
<rect x="830" y="10" width="250" height="40" rx="8" fill="#ede7f6" stroke="#5e35b1" stroke-width="2.5"/><text x="955" y="36" fill="#4527a0">BENTO Scene หน้างาน</text>
</g>
<g stroke-width="3"><path d="M262 30 H286" stroke="#b0bec5"/><path d="M532 30 H556" stroke="#b0bec5"/><path d="M802 30 H826" stroke="#455a64"/></g>
<text x="1080" y="78" font-size="13" fill="#124e78" text-anchor="end">กรอบทึบ = ส่วนที่ทำวันนี้</text>
<rect x="20" y="95" width="360" height="235" rx="16" fill="#e0f2f1" stroke="#00897b" stroke-width="4"/>
<text x="200" y="130" font-size="20" font-weight="700" fill="#00695c" text-anchor="middle">จอ reTerminal</text>
<text x="200" y="154" font-size="14" fill="#37474f" text-anchor="middle">วันนี้ลงบอร์ดจริง หรือรันใน Emulator</text>
<text x="40" y="190" font-size="16" fill="#263238">① อ่านค่า แล้วตัดสินเอง</text>
<text x="40" y="220" font-size="16" fill="#263238">② จอเตือนด้วยภาษาสถานะ</text>
<text x="40" y="250" font-size="16" fill="#263238">③ ส่งชื่อคำเตือนกลับไป</text>
<rect x="40" y="266" width="320" height="44" rx="8" fill="#fff" stroke="#00897b"/>
<text x="200" y="294" font-size="14" font-family="monospace" fill="#00695c" text-anchor="middle">"alarms": ["fridge_door_open"]</text>
<rect x="720" y="95" width="360" height="235" rx="16" fill="#ede7f6" stroke="#5e35b1" stroke-width="4"/>
<text x="900" y="130" font-size="20" font-weight="700" fill="#4527a0" text-anchor="middle">BENTO Scene</text>
<text x="740" y="166" font-size="16" fill="#263238">เล่นเหตุ เช่น ประตูตู้แช่เปิดค้าง</text>
<text x="740" y="194" font-size="16" fill="#263238">PLC จำลองตอบ Modbus TCP</text>
<rect x="740" y="214" width="320" height="96" rx="10" fill="#fff" stroke="#c62828" stroke-width="3"/>
<text x="900" y="242" font-size="17" font-weight="700" fill="#c62828" text-anchor="middle">กรรมการ 1 ภารกิจ</text>
<text x="900" y="268" font-size="14" fill="#37474f" text-anchor="middle">ชื่อที่ต้องการมาภายในเวลาไหม</text>
<text x="900" y="294" font-size="14" font-weight="700" fill="#37474f" text-anchor="middle">ผ่าน / ไม่ผ่าน / ยังตัดสินไม่ได้</text>
<g fill="none" stroke-width="4"><path d="M718 150 H384" stroke="#5e35b1"/><path d="M384 270 H718" stroke="#00897b" stroke-dasharray="9 7"/></g>
<path d="M396 142 L384 150 L396 158" fill="none" stroke="#5e35b1" stroke-width="4"/><path d="M706 262 L718 270 L706 278" fill="none" stroke="#00897b" stroke-width="4"/>
<text x="551" y="138" font-size="14" fill="#4527a0" text-anchor="middle">ค่าทาง MQTT และรีจิสเตอร์ทาง Modbus</text>
<text x="551" y="300" font-size="14" font-family="monospace" fill="#00695c" text-anchor="middle">&lt;คำนำหน้า&gt;gateway/status</text>
<g><animateMotion dur="3s" repeatCount="indefinite" path="M400 270 H700"/><rect x="-34" y="-12" width="68" height="24" rx="5" fill="#00897b"/><text y="5" font-size="12" font-weight="700" fill="#fff" text-anchor="middle">alarms</text></g>
<rect x="20" y="350" width="520" height="70" rx="12" fill="#fff8e1" stroke="#f9a825" stroke-width="3"/>
<text x="280" y="378" font-size="17" font-weight="700" fill="#e65100" text-anchor="middle">กรรมการ 2 มาตรฐาน Smart HMI 13 ข้อ</text>
<text x="280" y="404" font-size="14" fill="#37474f" text-anchor="middle">Scene อ่านไฟล์ main.py ของเรา ข้อ 10–13 ต้องรันจริง</text>
<text x="570" y="378" font-size="15" fill="#124e78">โหมดของวันนี้: <tspan font-weight="700">Emulator บนเครื่องเดียวกัน</tspan></text>
<text x="570" y="404" font-size="15" fill="#124e78">ทางบอร์ด: <tspan font-weight="700">บอร์ดจริงใน Wi-Fi เดียวกัน</tspan> (ทำเอง)</text>
</svg>
</div>

<div class="shot"><img src="img/steps/s10/s10-crop-chain.webp" alt="การ์ดภารกิจผ่านของ Scene คู่กับจอ reTerminal ร้านกาแฟที่ขึ้นป้าย SIM" style="max-height:110px"></div>
<div class="credit">ภาพจาก BENTO Scene การ์ดภารกิจ และจอ reTerminal ของ hmi-pos-scene-basic</div>

---

## สายโซ่ของวันนี้: Scene ตัดสินภารกิจ จอ reTerminal รายงานกลับ (ต่อ)

<div class="warn">จอที่แสดง<b>ค่าค้างเหมือนค่าปกติ</b> คือปัญหาความปลอดภัยของคนหน้าเครื่อง ข้อมูลหายต้องขึ้น "ไม่ทราบ" <b>ห้ามขึ้น 0</b></div>

<div class="credit">ชื่อโหมดตามการ์ดในตัวช่วยตั้งค่าของ Scene (คาบ 9) ภารกิจไม่ได้ดูจอ ดูข้อความที่บอร์ดส่ง</div>

<!-- nopic-ok: คำเตือนข้อความล้วนเรื่องค่าค้างกับค่า 0 ยังไม่มีภาพจับจริงในคลังที่แสดงจอขึ้นคำว่า ไม่ทราบ -->

---

<!-- _class: sec -->

<div class="when">0:10 – 0:25 ปูพื้น แล้วลงมือกิจกรรม 1 เลย</div>

# ปูพื้นก่อนลงมือ: ภารกิจตรวจอะไร

<div class="anim-in">
<table class="prep" style="width:100%;table-layout:fixed;border-collapse:collapse;font-size:.66em;line-height:1.3;color:#fff">
<thead><tr><th style="width:17%">ภาพ</th><th style="width:27%">โค้ชทำ (1 นาที)</th><th style="width:29%">ผู้เรียนลอง (3 นาที)</th><th style="width:27%">ได้อะไร</th></tr></thead>
<tbody>
<tr><td><img src="img/guide/mission_tab_running.webp" alt="แท็บภารกิจระหว่างตรวจ" style="height:54px;filter:none;border-radius:4px"><br><b>1 ทวนใน 1 หน้า</b></td><td>ชี้ตาราง 5 เรื่องจากคาบ 6, 7 และ 9 ทวนว่าคาบ 9 ภารกิจถังน้ำเล็กขึ้น ไม่ผ่าน เพราะไม่มีบอร์ดสั่งปั๊มทัน</td><td>เปิด Scene ที่ใช้ในคาบ 9 เลือก <b>ถังน้ำเล็ก</b> กด ×10 กด <b>ถังน้ำเกือบหมด</b> แล้วหาแถว <code>tiny/pump/cmd</code> ในแผงข้อความ</td><td>ภารกิจดูข้อความที่บอร์ดส่ง ไม่ได้ดูว่าจอสวยไหม</td></tr>
<tr><td><img src="img/guide/gateway_status_th.svg" alt="บอร์ดรายงานทาง gateway/status" style="height:54px;background:#fff;filter:none;border-radius:4px"><br><b>2 ชื่อคำเตือนที่บอร์ดส่ง</b></td><td>เปิด <code>hmi-machine-control-scene-mid</code> ชี้ <code>send()</code> ที่ใส่ชื่อคำเตือนลงข้อความ</td><td>เปิดแท็บ <b>ภารกิจ</b> กด <b>เริ่ม</b> แล้วอ่านบรรทัด <b>ค่าตอนตัดสิน</b></td><td>จอเตือนอย่างเดียวไม่พอ ต้องส่งชื่อคำเตือนด้วย</td></tr>
</tbody></table>
<p style="font-size:.8em;margin-top:.5em">รวมราว 10 นาที แล้วเริ่มกิจกรรม 1 ทันที ส่วนรีจิสเตอร์ PLC ภาษาสถานะ และ 13 ข้อ มีหน้าลองเล่นสั้น ๆ ก่อนกิจกรรมที่ใช้ วิดีโอ 3 เรื่องอยู่ในหน้า การบ้าน</p>
</div>

<div class="shot"><img src="img/steps/s10/s10-crop-pass-banner.webp" alt="การ์ดภารกิจประตูตู้แช่ ขึ้น Pass every check held" style="max-height:100px"></div>
<div class="credit">ภาพจาก BENTO Scene การ์ดภารกิจ fridge_door ของ hmi-pos-scene-basic (ร้านกาแฟ)</div>

---

## ทวนจากคาบ 6, 7 และ 9: 5 เรื่องที่วันนี้ใช้ต่อ

<div style="font-size:.64em">

| | เรื่อง | จำไว้ 1 บรรทัด | วันนี้ใช้ที่ |
|---|---|---|---|
| <img src="img/guide/mission_tab_running.webp" alt="แท็บภารกิจระหว่างตรวจ" style="height:44px;filter:none"> | **ภารกิจนับเวลาจากเงื่อนไข** (คาบ 9) | ภารกิจดูว่า<b>ข้อความที่บอร์ดส่ง</b>มาทันเวลาหลังเงื่อนไขเป็นจริงไหม คาบ 9 ถังน้ำเล็กได้ <b>ไม่ผ่าน</b> เพราะไม่มีแถว <code>tiny/pump/cmd</code> ที่ ×10 น้ำจาก 80 ถึง 100 % ใช้แค่ราว 7 วินาที | กิจกรรม 1 |
| <img src="img/course/rt_board_hmi-pos-scene-basic.webp" alt="จอ reTerminal ร้านกาแฟสาขา ป้าย SIM" style="height:44px;filter:none"> | **ลงตัวอย่างบน reTerminal** (คาบ 6 และ 9) | <b>Program to Device</b> ใส่ PIN จากการ์ดที่ <b>Settings › BENTO IDE</b> บนบอร์ด ทำครั้งเดียวต่อคาบ ขั้นเต็มอยู่ที่คาบ 6 หน้า "กิจกรรม 1 ขั้น 2: จับคู่ reTerminal กับ BENTO IDE ด้วย PIN" | กิจกรรม 1 ขั้น 1 |
| <img src="img/guide/fnd_modbus_th.svg" alt="บอร์ดถาม PLC ตอบ" style="height:44px;filter:none;background:#fff"> | **บอร์ดถาม PLC ตอบ** (คาบ 7) | PLC ไม่ส่งค่ามาเอง ถาม 1 ครั้ง ตอบ 1 ครั้ง 599 ÷ 10 = 59.9 % ที่อยู่เริ่มจาก 0 Modbus TCP ไม่มีการล็อกอินในตัว ระบบหยุดฉุกเฉินอยู่ที่ตัวเครื่องเสมอ | กิจกรรม 2 |

</div>

<div class="credit">ภาพ: แท็บภารกิจถังน้ำเล็ก จอ hmi-pos-scene-basic แผงต่อบอร์ดคาบ 9 ขั้นเต็มอยู่ในสไลด์ของคาบนั้น</div>

<div class="shot"><img src="img/steps/s10/s10-crop-recap-three.webp" alt="แท็บภารกิจ จอ reTerminal ร้านกาแฟ และแผงต่อบอร์ดของ Scene ตามลำดับสามเรื่องที่ทวน" style="max-height:100px"></div>

---

## ทวนจากคาบ 6, 7 และ 9: 5 เรื่องที่วันนี้ใช้ต่อ (ต่อ)

<div style="font-size:.64em">

| | เรื่อง | จำไว้ 1 บรรทัด | วันนี้ใช้ที่ |
|---|---|---|---|
| <img src="img/guide/hmi_check_first.webp" alt="รายงานตรวจ 13 ข้อ" style="height:44px;filter:none"> | **มาตรฐาน Smart HMI 13 ข้อ** (คาบ 6) | ข้อ 1–9 อ่านจากโค้ด ข้อ 10–13 ตรวจตอนรัน ความหมายทุกข้ออยู่ที่คาบ 6 หน้า "มาตรฐาน Smart HMI 13 ข้อ" วันนี้ Scene ตรวจให้ในรายงานเดียว แล้วเราดูเฉพาะข้อที่ผลเปลี่ยน | กิจกรรม 3 |
| <img src="img/guide/ide_first-project_shots_studio-s13.webp" alt="HMI Studio แก้หน้าจอแล้วกด Emulator" style="height:44px;filter:none"> | **HMI Studio** (คาบ 6 และ 8) | Studio เขียนใหม่เฉพาะช่วง <code># &gt;&gt;&gt; HMI Studio</code> ถึง <code># &lt;&lt;&lt; HMI Studio</code> โค้ดของเราอยู่นอกช่วงนั้น ทวนที่คาบ 6 หน้า "บรรทัดเครื่องหมาย: Studio ดูแลตรงไหน ของเราตรงไหน" | กิจกรรม 4 |

</div>

<div class="credit">ภาพจาก BENTO Scene จอ reTerminal จริง และ BENTO IDE ขั้นเต็มของแต่ละเรื่องอยู่ในสไลด์ของคาบนั้น</div>

<div class="shot"><img src="img/steps/s10/s10-crop-dots-studio-report.webp" alt="เลข 1 ที่ปุ่มใน HMI Studio เลข 2 ที่หัวรายงานตรวจ BENTO App" style="max-height:120px"></div>
<div class="credit">ภาพ: HMI Studio ตัวอย่าง Bangkok weather · รายงานตรวจของ E17.py (ระบบ industry) เป็นตัวแทน</div>
<div class="dots">

① `# >>> HMI Studio` → Studio เขียนใหม่เฉพาะช่วงนี้ เมื่อแก้ปุ่ม (ภาพ ①)
② `# <<< HMI Studio` → ปลายช่วง นอกช่วงเป็นของเรา ผลตรวจดูในรายงาน (ภาพ ②)

</div>

---

## ภารกิจระดับกลางตรวจ "ชื่อคำเตือน" ที่บอร์ดส่ง

<div class="fig"><img src="img/guide/gateway_status_th.svg" alt="บอร์ดตัดสินเอง แล้วรายงานทาง gateway/status Scene รับรายงาน ภารกิจอ่านชื่อคำเตือน" style="max-height:260px;background:#fff;width:100%;object-fit:contain"></div>
<div class="credit">ภาพ: แผนภาพ gateway/status ของคู่มือ BENTO Scene</div>

---

## ภารกิจระดับกลางตรวจ "ชื่อคำเตือน" ที่บอร์ดส่ง (ต่อ)

<div class="cols">
<div>

```python
# send() ใน hmi-machine-control-scene-mid บรรทัด 847-848
msg = {"board": CLIENT, "n": L["n"], "alarms": a, "cnc2": cnc2(),  # ① ชื่อคำเตือน
       "bar": int(V["bar"]), "oil": _rnd(V["oil"], 1)}
```

</div>
<div class="c45">
<div class="anim-in">
<p>① ภารกิจดูว่า <b>ชื่อ</b>ที่ต้องการอยู่ใน <code>alarms</code> ภายในเวลาไหม</p>
<p>② ถ้าจอเตือนอย่างเดียวแต่ไม่ส่ง <code>gateway/status</code> ภารกิจจะไม่ผ่าน</p>
<p>③ แตะ <b>ส่งสถานะ</b> 1 ครั้งตอนปกติก่อนกดเริ่ม</p>
<p>④ ที่แท็บ <b>ภารกิจ</b> (เหมือนคาบ 9) กด <b>เริ่ม</b> ถ้าขึ้น <b>ใช้ ×N</b> กดก่อน แล้วอ่านบรรทัด <b>ค่าตอนตัดสิน</b> ถ้าผลต่างจากที่คิด</p>
</div>
</div>
</div>

<div class="credit">คู่มือ BENTO Scene "บอร์ดตัดสิน แล้วรายงานทาง gateway/status" send() (อ่านใน Emulator เท่านั้น) ใน <a href="https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid" target="_blank">hmi-machine-control-scene-mid</a></div>

<div class="shot"><img src="img/steps/s10/s10-crop-dots-send.webp" alt="การ์ดภารกิจไม่ผ่าน เลข 1 ที่ชื่อคำเตือนที่รอ เลข 2 ที่ค่าตอนตัดสิน gateway.status.alarms" style="max-height:140px"></div>
<div class="credit">ภาพจาก BENTO Scene การ์ดภารกิจ fridge_door ของ hmi-pos-scene-basic (ร้านกาแฟ) เป็นตัวแทน โค้ดข้างบนเป็นของเครื่องอัด ชื่อคำเตือนในภาพคือ fridge_door_open</div>
<div class="dots">

① `"alarms": a` → ชื่อในรายการนี้คือชื่อที่การ์ดภารกิจรอ (ภาพ ①)
② `msg = {` → ข้อความนี้ไป `gateway/status` แล้ว Scene อ่านเป็นค่าตอนตัดสิน (ภาพ ②)

</div>

---

<!-- _class: sec -->

<div class="when">0:25 – 2:45 ลงมือ กิจกรรม 1 → 4 → งานรวม</div>

# กิจกรรมของวันนี้

<div class="lead">ทุกกิจกรรมเริ่มด้วย ทาย 1 ประโยค แล้วรัน อ่าน แก้ 1 จุด และทำเอง กิจกรรม 1 บอกทุกขั้น แล้วค่อย ๆ เหลือแค่คำใบ้ จนกิจกรรม 4 บอกแค่เป้า ภารกิจไม่ผ่านรอบแรกเป็นเรื่องปกติ อ่าน "ค่าตอนตัดสิน" ก่อน แล้วแก้ทีละจุด</div>

<div class="flow"><b>กิจกรรม 1<br>รันภารกิจแรก<br>+ ลองพัง</b><i>→</i><b>กิจกรรม 2<br>อ่านค่า PLC</b><i>→</i><b>กิจกรรม 3<br>ตรวจข้อที่เปลี่ยน</b><i>→</i><b>กิจกรรม 4<br>ปรับจอใน Studio</b><i>→</i><b>งานรวม<br>ผ่านทั้งคู่</b></div>

<div class="budget"><span>ทำคนเดียว <b>ทุกกิจกรรม</b> บน Emulator</span><span>ใบงาน <b>sessions/s10-scene-missions/</b></span><span>ติดขัด: กล่อง <b>ถ้าไม่เห็นแบบนี้</b> ท้ายหน้า</span></div>

<!-- nopic-ok: หน้าคั่นหัวข้อกิจกรรม มีแต่แผนผังลำดับ ไม่มีจอให้จับ -->

---

<style scoped>table{font-size:.72em} td,th{padding:2px 8px} td img{height:28px !important}</style>

## เลือกสายของเรา (1/2): ตัวอย่างระดับกลางที่เปิดบน Emulator ได้ทุกคน

<div class="tip" style="font-size:.6em"><b>หาแถวของสายตัวเองแถวเดียว</b> แล้วจด id ตัวอย่างกับชื่อภารกิจ <b>ผลที่โค้ชรันจริง</b> คือภารกิจของระบบเดียวกันกับตัว basic ใน Emulator (Scene 0.7.3) <b>ตัว mid แถวที่ไม่ได้เขียนผลไว้</b> "รันเองแล้วจด" = รันแล้วจดผลที่การ์ดสรุป ให้โค้ชตรวจ ส่วน <code>ai_cough_trend</code> กับ <code>stale_gauge</code> ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 (อ่านและรันใน Emulator เท่านั้น)</div>

<div class="shot"><img src="img/steps/s10/s10-crop-lines-a.webp" alt="จอตัวอย่างของสายร้านกาแฟ ห้องเย็น บ้านพักผู้สูงอายุ หอผู้ป่วย และศูนย์เมือง บน Emulator" style="max-height:130px"></div>
<div class="credit">ภาพจอ: pos (basic) logistics elder-care healthcare city-ops (mid) จาก Emulator</div>

---
<style scoped>table{font-size:.72em} td,th{padding:2px 8px} td img{height:28px !important}</style>

## เลือกสายของเรา (1/2): ตัวอย่างระดับกลางที่เปิดบน Emulator ได้ทุกคน (ต่อ)

| จอ | ตัวอย่างระดับกลาง | ภารกิจ | ผลที่โค้ชรันจริง |
|---|---|---|---|
| <img src="img/ex/hmi-logistics-scene-mid.webp" alt="จอห้องเย็น" style="height:34px;filter:none"> | [`hmi-logistics-scene-mid`](https://ide.bentoedge.com/?example=hmi-logistics-scene-mid) | `man_trap` คนติดในห้องแช่แข็ง | ผ่าน แก้ชื่อแล้วไม่ผ่าน |
|  | [`hmi-pos-scene-mid`](https://ide.bentoedge.com/?example=hmi-pos-scene-mid) | `fridge_door` ประตูตู้แช่เปิดค้าง | ผ่าน แก้ชื่อแล้วไม่ผ่าน |
|  | [`hmi-security-scene-mid`](https://ide.bentoedge.com/?example=hmi-security-scene-mid) | `supervisory` วาล์วสปริงเกอร์ปิด, `fire_sequence` | supervisory ผ่าน, fire_sequence รันเองแล้วจด |
|  | [`hmi-fuel-station-scene-mid`](https://ide.bentoedge.com/?example=hmi-fuel-station-scene-mid) | `order_fuel` | รันเองแล้วจด |
| <img src="img/ex/hmi-elder-care-scene-mid.webp" alt="จอบ้านพักผู้สูงอายุ" style="height:34px;filter:none"> | [`hmi-elder-care-scene-mid`](https://ide.bentoedge.com/?example=hmi-elder-care-scene-mid) | `med_cabinet` ตู้ยาเปิดค้าง | ผ่าน |
| <img src="img/ex/hmi-healthcare-scene-mid.webp" alt="จอหอผู้ป่วย" style="height:34px;filter:none"> | [`hmi-healthcare-scene-mid`](https://ide.bentoedge.com/?example=hmi-healthcare-scene-mid) | `fridge_excursion`, `ai_cough_trend` | `ai_cough_trend` ผ่าน, fridge_excursion รันเองแล้วจด |

<div class="shot"><img src="img/steps/s10/s10-crop-half-a.webp" alt="จอ mid ของห้องเย็น บ้านพักผู้สูงอายุ และหอผู้ป่วย" style="max-height:130px"></div>
<div class="credit">ภาพจอ mid จาก Emulator: logistics, elder-care, healthcare (แถว pos, security, fuel ไม่มีภาพจอในคลัง)</div>

---
<style scoped>table{font-size:.72em} td,th{padding:2px 8px} td img{height:28px !important}</style>

## เลือกสายของเรา (1/2): ตัวอย่างระดับกลางที่เปิดบน Emulator ได้ทุกคน (ต่อ 2)

| จอ | ตัวอย่างระดับกลาง | ภารกิจ | ผลที่โค้ชรันจริง |
|---|---|---|---|
|  | [`hmi-medical-devices-scene-mid`](https://ide.bentoedge.com/?example=hmi-medical-devices-scene-mid) | `pressor_handover` | รันเองแล้วจด |
| <img src="img/ex/hmi-city-ops-scene-mid.webp" alt="จอศูนย์ปฏิบัติการเมือง" style="height:34px;filter:none"> | [`hmi-city-ops-scene-mid`](https://ide.bentoedge.com/?example=hmi-city-ops-scene-mid) | `ambulance_route` รถพยาบาล, `street_flood` | ambulance_route ผ่าน แก้ชื่อแล้วไม่ผ่าน, street_flood รันเองแล้วจด |
|  | [`hmi-building-scene-mid`](https://ide.bentoedge.com/?example=hmi-building-scene-mid) | `server_room_hot` ห้องเซิร์ฟเวอร์ร้อน | ผ่าน แก้ชื่อแล้วไม่ผ่าน |
|  | [`hmi-energy-scene-mid`](https://ide.bentoedge.com/?example=hmi-energy-scene-mid) | `overvoltage` แรงดันไฟสูง | ผ่าน แก้ชื่อแล้วไม่ผ่าน |
|  | [`hmi-environment-scene-mid`](https://ide.bentoedge.com/?example=hmi-environment-scene-mid) | `pm_alert` ฝุ่น PM2.5, `stale_gauge` | `stale_gauge` ผ่าน, pm_alert รันเองแล้วจด |
| <img src="img/ex/hmi-datacenter-scene-mid.webp" alt="จอห้องเซิร์ฟเวอร์" style="height:34px;filter:none"> | [`hmi-datacenter-scene-mid`](https://ide.bentoedge.com/?example=hmi-datacenter-scene-mid) | `hot_spot` จุดร้อนห้องเครื่อง | รันเองแล้วจด |

<div class="shot"><img src="img/steps/s10/s10-crop-half-b.webp" alt="จอ mid ของศูนย์ปฏิบัติการเมือง และห้องเซิร์ฟเวอร์" style="max-height:130px"></div>
<div class="credit">ภาพจอ mid จาก Emulator: city-ops, datacenter (แถว medical-devices, building, energy, environment ไม่มีภาพจอในคลัง)</div>

---

<style scoped>table{font-size:.72em} td,th{padding:2px 8px} td img{height:28px !important}</style>

## เลือกสายของเรา (1/2): ตัวอย่างระดับกลางที่เปิดบน Emulator ได้ทุกคน (ต่อ 3)

<div class="no" style="font-size:.7em">ไม่ใช้ทำกิจกรรม: <code>desat_escalation</code>, <code>defrost_mask</code>, <code>tou_dispatch</code>, <code>hmi-cpap-scene-*</code></div>

<!-- nopic-ok: รายการตัวอย่างที่ไม่ใช้ทำกิจกรรม ไม่มีภาพที่ใช้ได้จริง -->

---

<style scoped>table{font-size:.7em} td,th{padding:2px 8px}</style>

## เลือกสายของเรา (2/2): อ่านใน Emulator เท่านั้น

<div class="warn" style="font-size:.78em">ตัวอย่างข้างล่างเป็นของ Dev Kit หรือต้องใช้ Modbus ซึ่งไม่มีบน Eva <b>อ่านใน Emulator เท่านั้น</b> ไม่ใช่ขั้นลงบอร์ดของใคร (reTerminal: โค้ชสาธิต)</div>

<div class="shot"><img src="img/steps/s10/s10-crop-readonly.webp" alt="จอฟาร์มผัก โรงงาน และเครื่องอัด ที่อ่านใน Emulator เท่านั้น" style="max-height:150px"></div>
<div class="credit">ภาพจอ: farm (mid) industry (basic) machine-control (mid) จาก Emulator</div>

---

<style scoped>table{font-size:.7em} td,th{padding:2px 8px}</style>

## เลือกสายของเรา (2/2): อ่านใน Emulator เท่านั้น (ต่อ)

| จอ | ตัวอย่าง | ภารกิจ | ผลที่โค้ชรันจริง |
|---|---|---|---|
| <img src="img/ex/hmi-machine-control-scene-mid.webp" alt="จอเครื่องอัด" style="height:34px;filter:none"> | [`hmi-machine-control-scene-mid`](https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid) | `curtain_stop` ม่านแสงถูกบัง | รันเองแล้วจด |
| <img src="img/ex/hmi-farm-scene-mid.webp" alt="จอฟาร์มผัก" style="height:34px;filter:none"> | [`hmi-farm-scene-mid`](https://ide.bentoedge.com/?example=hmi-farm-scene-mid) | `fail_safe_soil`, `auto_fill`, `plc_offline`, `valve_stuck` | ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 |
|  | [`hmi-industry-scene-mid`](https://ide.bentoedge.com/?example=hmi-industry-scene-mid) | `air_low` ลมอัดตก, `ai_motor_advisory`, `drive_trip`, `oee_unknown` | `ai_motor_advisory`, `drive_trip`, `oee_unknown` ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 ส่วน `air_low` ตัว basic ผ่าน แก้ชื่อแล้วไม่ผ่าน ตัว mid รันเองแล้วจด |
| | [`hmi-living-scene-mid`](https://ide.bentoedge.com/?example=hmi-living-scene-mid) | `ai_baby_cry` AI ได้ยินเสียงลูกร้อง | ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 |
| <img src="img/ex/modbus-register-browser.webp" alt="จอตารางรีจิสเตอร์" style="height:34px;filter:none"> | [`modbus-register-browser`](https://ide.bentoedge.com/?example=modbus-register-browser) | อ่านรีจิสเตอร์ (ไม่มีภารกิจ) | อ่านอย่างเดียว |
| <img src="img/ex/modbus-tank-pump.webp" alt="จอสถานีสูบน้ำ" style="height:34px;filter:none"> | [`modbus-tank-pump`](https://ide.bentoedge.com/?example=modbus-tank-pump) | เติมน้ำผ่าน PLC (เขียน coil บรรทัด 223) | เขียนได้เมื่อเปิดช่วงที่เขียนได้ |

<div class="shot"><img src="img/steps/s10/s10-crop-modbus-pair.webp" alt="จอตารางรีจิสเตอร์และจอสถานีสูบน้ำ ของตัวอย่าง Modbus บน Emulator" style="max-height:110px"></div>
<div class="credit">ภาพจาก Emulator ตัวอย่าง modbus-register-browser และ modbus-tank-pump</div>

---

<style scoped>table{font-size:.7em} td,th{padding:2px 8px}</style>

## เลือกสายของเรา (2/2): อ่านใน Emulator เท่านั้น (ต่อ 2)

<div class="tip">หน้างานจริงไม่ตรงกับระบบไหนเลย: ทำกิจกรรม 1–3 กับระบบที่ใกล้ที่สุด แล้วเลือก <b>กิจกรรมทางเลือก</b> สร้างหน้างานของทีมเองแทนกิจกรรม 4</div>

<div class="shot"><img src="img/steps/s10/s10-crop-site-create.webp" alt="โหมดสร้างของ Scene เลือกชิ้นส่วนมาวางสร้างหน้างานของทีมเอง" style="max-height:170px"></div>
<div class="credit">ภาพจาก BENTO Scene โหมดสร้างของระบบเครื่องอัด เป็นตัวแทนการสร้างหน้างาน</div>

---

## กิจกรรม 1 ขั้น 1: ต่อ Emulator เข้ากับระบบ แล้วรันตัวอย่างของสายเรา

<div class="play" style="grid-template-columns:.75fr 1.25fr">
<div>
<div class="shot"><img src="img/course/s10-pos-board-connected.webp" alt="แผงต่อบอร์ดของ Scene ขึ้นชื่อบอร์ด bento-pos-basic พร้อมคำว่า Connected" style="max-height:400px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.3 (หน้าจอภาษาอังกฤษ) ตัวอย่าง hmi-pos-scene-basic รันใน Emulator ท้ายชื่อบอร์ดเป็นรหัสสุ่ม ของคุณจะต่างไป</div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทาย:</b> วาง 5 บรรทัดจาก Scene แล้วกด Run แผง <b>ต่อบอร์ด</b> ของ Scene จะขึ้นอะไร</div>
<ol class="steps">
<li><span>ใน BENTO IDE กด <b>Examples</b> ค้น id ตัวอย่างระดับกลางของสายเรา (ตัวระดับกลางเป็นของ Dev Kit ไม่ขึ้นในช่องค้นของ Eva ใช้ลิงก์ของสาย) กด <b>Open in Python</b></span></li>
<li><span>ที่ Scene กด <b>เปลี่ยนระบบ</b> เลือกระบบของสายเรา แผง <b>ต่อบอร์ด</b> กด <b>▸ วิธีต่อบอร์ดใหม่</b> แล้วกดไอคอน <b>คัดลอก</b> ของกล่อง 5 บรรทัด</span></li>
<li><span>ใน IDE เลือกบรรทัด 1–6 ตั้งแต่ <code>SCENE_IP = ""</code> ถึง <code>PREFIX = "…"</code> วางกล่องที่คัดลอกในข้อ 2 ทับ (ตรวจ: บรรทัดแรกขึ้นต้น <code>BROKER =</code> และมี <code>PREFIX</code> บรรทัดเดียว) แล้วกด <b>Run on Emulator</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> แผง <b>ต่อบอร์ด</b> ขึ้นชื่อบอร์ดของตัวอย่าง (ในภาพ <code>bento-pos-basic-…</code>) พร้อมคำว่า <b>Connected</b></div>
<!-- emu-ok: c ต่อ Emulator เข้า Scene ภารกิจของคาบตัดสินบน Emulator -->
</div>
</div>

---

## กิจกรรม 1 ขั้น 1: ต่อ Emulator เข้ากับระบบ แล้วรันตัวอย่างของสายเรา (ต่อ)

<div class="hasb"><b>ลงบอร์ด reTerminal:</b> <b>Program to Device</b> › <b>Replace</b> (ถ้าถาม) › <b>OK</b> ที่ <b>Upload Successful</b> (สองคลิกท้ายเห็นบน Eva Kit) จับคู่ PIN ครั้งเดียวต่อคาบ ป้าย <b>SIM</b> จนกว่าจะต่อ Scene: หน้า <b>ต่อบอร์ดจริงเข้า Scene</b></div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ① แผงไม่ขึ้นชื่อบอร์ด แปลว่าวางทับไม่ครบบรรทัด 1–6 หรือเปลี่ยนระบบหลังคัดลอก ให้คัดลอก 5 บรรทัดใหม่ ② IDE ขึ้น <code>KeyError: picture</code> เช่น <code>'mci_d0'</code> แปลว่าวางโค้ดลงช่องแก้โค้ดตรง ๆ ให้เปิดตัวอย่างใหม่จากลิงก์หรือกด <b>Open in Python</b></div>

<div class="shot"><img src="img/steps/s10/s10-crop-rt-sim-label.webp" alt="มุมล่างของจอ reTerminal ขึ้นป้าย SIM Set SCENE_IP first จนกว่าจะต่อ Scene" style="max-height:100px"></div>
<div class="credit">ภาพจอ reTerminal ตัวอย่าง hmi-pos-scene-basic ขึ้นป้าย SIM เป็นตัวแทนของทุกสาย</div>

---

## กิจกรรม 1 ขั้น 2: ให้ Scene ตัดสินภารกิจแรก

<div class="play">
<div>
<div class="shot"><img src="img/course/s10-pos-door-unchanged.webp" alt="แท็บภารกิจของ Scene ขึ้น Pass every check held in 31.7 s ภารกิจ Chiller door left open" style="max-height:300px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.3 (หน้าจอภาษาอังกฤษ) โค้ชรัน <code>hmi-pos-scene-basic</code> ใน Emulator ที่ ×10 "Pass" = ผ่าน</div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทาย:</b> ถ้าไม่แตะ <b>ส่งสถานะ</b> ก่อนกดเริ่ม ภารกิจจะตัดสินว่าอะไร</div>
<ol class="steps" style="counter-reset:st 3">
<li><span>บนจอตัวอย่าง แตะ <b>ส่งสถานะ</b> 1 ครั้งตอนระบบปกติ (ถ้ามีปุ่ม)</span></li>
<li><span>ที่ Scene เปิดแผงเหตุขัดข้อง แล้วกดแท็บ <b>ภารกิจ</b> เลือกภารกิจของสายเราตามตาราง<br>กด <b>ใช้ ×N</b> ถ้าขึ้น แล้วกด <b>เริ่ม</b></span></li>
<li><span>ดูแต่ละข้อจนสรุปผล อ่านบรรทัด <b>ค่าตอนตัดสิน</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> การ์ดสรุปขึ้นผลอย่างใดอย่างหนึ่ง: <b>ผ่าน</b>, <b>ไม่ผ่าน</b> หรือ <b>ยังตัดสินไม่ได้</b> ตัวอย่างจริงของโค้ช (<code>hmi-pos-scene-basic</code> ภารกิจ <code>fridge_door</code>) ขึ้นว่าผ่านทุกข้อใน 31.7 วินาที ตัว mid ของสายเรา: รันเองแล้วจด</div>
<div class="boss"><b>ผ่านเมื่อ:</b> จดผลที่ขึ้นจริง และบอกชื่อคำเตือนที่บอร์ดส่งไป <code>&lt;คำนำหน้า&gt;gateway/status</code> ได้ (แผงข้อความ ตัวกรอง บอร์ด)</div>
</div>
</div>

---

## กิจกรรม 1 ขั้น 2: ให้ Scene ตัดสินภารกิจแรก (ต่อ)

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ① ยังตัดสินไม่ได้ แปลว่ามีการกดรีเซ็ตระบบหรือหยุดเวลาระหว่างตรวจ ② ไม่ผ่าน ให้เปิดแถว <code>gateway/status</code> ดูชื่อคำเตือน ③ หัวไฟล์ตัวอย่างเขียนชื่อคำเตือนที่ส่งไว้</div>

<div class="shot"><img src="img/steps/s10/s10-crop-values-then.webp" alt="บรรทัดค่าตอนตัดสิน gateway.status.alarms ในการ์ดภารกิจ" style="max-height:100px"></div>
<div class="credit">ภาพจาก BENTO Scene การ์ดภารกิจ fridge_door ของ hmi-pos-scene-basic (ร้านกาแฟ) เป็นตัวแทนของทุกสาย</div>

---

## กิจกรรม 1 ขั้น 3: ทำให้ภารกิจไม่ผ่านด้วยการแก้ชื่อคำเตือน 1 ตัวอักษร

<div class="play">
<div>
<div class="shot"><img src="img/course/s10-pos-door-edit.webp" alt="แท็บภารกิจของ Scene ขึ้น Fail step 1 the board reports the alarm fridge_door_open did not happen within 4 system min และ Values then gateway.status.alarms has fridge_door_open เป็น false" style="max-height:300px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.3 (หน้าจอภาษาอังกฤษ) โค้ชแก้แล้วรันจริงใน Emulator "Fail" = ไม่ผ่าน "Values then" = ค่าตอนตัดสิน</div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทาย:</b> ชื่อคำเตือนหายไป 1 ตัวอักษร จอยังเตือนอยู่ไหม แล้วภารกิจจะตัดสินว่าอะไร</div>
<ol class="steps">
<li><span><b>เลือกบอร์ดในหน้า Welcome ก่อน</b> แล้วเปิด <a href="https://ide.bentoedge.com/?example=hmi-pos-scene-basic" target="_blank"><code>hmi-pos-scene-basic</code></a> กด <b>Open in Python</b> วาง 5 บรรทัดที่คัดลอกจาก Scene (ขั้น 1 ข้อ 2) ทับบรรทัด 1–6 (บรรทัดแรกเป็น <code>BROKER =</code> มี <code>PREFIX</code> บรรทัดเดียว) กด <b>Run on Emulator</b> แล้วให้ภารกิจ <code>fridge_door</code> ตัดสินก่อน 1 ครั้งโดยยังไม่แก้</span></li>
<li><span>บรรทัด 393 หลังวาง (ค้นด้วย Ctrl+F) แก้ <code>a.append("fridge_door_open")</code> เป็น <code>a.append("fridge_door_opn")</code> (ตัวอักษร e หายไป 1 ตัว)</span></li>
<li><span>กด <b>Run on Emulator</b> อีกครั้ง ที่ Scene กด <b>เริ่ม</b> ภารกิจ <code>fridge_door</code> ใหม่ อ่านบรรทัด <b>ค่าตอนตัดสิน</b></span></li>
</ol>
<!-- emu-ok: c ภารกิจตัดสินบน Emulator (ภารกิจของคาบตัดสินบน Emulator) -->
<div class="see"><b>ควรเห็น</b> การ์ดขึ้น <b>ไม่ผ่าน</b> ข้อ 1 และค่าตอนตัดสินบอกว่า <code>gateway.status.alarms</code> ไม่มี <code>fridge_door_open</code> แถบบนของ Scene ขึ้นชื่อที่สะกดผิด <code>fridge_door_opn</code></div>
</div>
</div>

---

## กิจกรรม 1 ขั้น 3: ทำให้ภารกิจไม่ผ่านด้วยการแก้ชื่อคำเตือน 1 ตัวอักษร (ต่อ)

<div class="tip" style="font-size:.7em"><b>ทำเอง:</b> โค้ชแก้ชื่อแล้วรันจริงแล้วได้ไม่ผ่านอีก 5 ตัว (ใช้ตัว basic ของระบบเดียวกัน): <code>grid_overvoltage</code>→<code>grid_overvolt</code>, <code>air_low</code>→<code>air_lo</code>, <code>srv_temp_high</code>→<code>srv_temp_hi</code>, <code>man_trap_FZ2</code>→<code>man_trap_FZ3</code> (บรรทัด 554 ของ <code>hmi-logistics-scene-basic</code>), <code>{"route":</code>→<code>{"rte":</code> (บรรทัด 675 ของ <code>hmi-city-ops-scene-basic</code>) ค้นชื่อด้วย Ctrl+F (เลขบรรทัดเป็นของก่อนวาง)</div>

<!-- emu-ok: c ภารกิจตัดสินบน Emulator (ภารกิจของคาบตัดสินบน Emulator) -->
<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ยังขึ้นผ่าน แปลว่า Emulator ยังรันโค้ดเก่า กด <b>Run on Emulator</b> ใหม่ก่อนกด <b>เริ่ม</b> ส่วน supervisory (security) กับ med_cabinet (elder care) ไม่มีผลแก้ชื่อที่ใช้ได้ อย่าใช้สองตัวนี้ทำขั้นนี้</div>

<div class="shot"><img src="img/steps/s10/s10-crop-run-toolbar.webp" alt="ปุ่ม Run on Emulator ใน BENTO IDE กดใหม่ก่อนกดเริ่มภารกิจ" style="max-height:100px"></div>
<div class="credit">ภาพจาก BENTO IDE ตัวอย่าง hmi-machine-control-scene-mid ปุ่ม Run on Emulator</div>

---

## ลองเล่น: เปิดแผงรีจิสเตอร์ PLC ของฟาร์มผัก

<div class="play" style="grid-template-columns:.8fr 1.2fr">
<div>
<div style="overflow:hidden;width:338px;height:440px;border-radius:10px;border:1px solid #cfd8dc;margin:0 auto"><img src="img/guide/bs_modbus.webp" alt="แผงรีจิสเตอร์ PLC แท็บค่าวัด ระดับถัง 599 ความหมาย 59.9 เปอร์เซ็นต์" style="display:block;max-width:none;width:1440px;margin:-154px 0 0 -1087px;filter:none"></div>
<div class="credit">ภาพจาก BENTO Scene (ขยายจากแผงรีจิสเตอร์) เลขพอร์ตในภาพเป็นของเครื่องที่ถ่าย</div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทาย:</b> ช่องระดับถังเขียน 599 การ์ดถังบนภาพจะเขียนว่าเท่าไร</div>
<ol class="steps">
<li><span>กด <b>เปลี่ยนระบบ</b> แล้วเลือก <b>ฟาร์มผัก</b><br>ดูจุดข้างคำว่า PLC ต้องเป็นสีเขียว</span></li>
<li><span>เปิดสวิตช์ <b>แผงช่าง</b> แล้วหาแผงรีจิสเตอร์ PLC<br>กดแท็บ <b>ค่าวัด</b> (Input, FC4)</span></li>
<li><span>อ่านแถว <b>ระดับถัง</b> ชี้เมาส์ที่ชื่อเพื่อดูชื่อเดิม</span></li>
<li><span>หาร 10 แล้วเทียบกับการ์ด <b>ถังน้ำ T-101</b> บนภาพ</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ในภาพ ระดับถัง = <b>599</b> คอลัมน์ความหมายเขียน 59.9 % ตรงกับการ์ดถัง การ์ด <b>บอร์ดอ่าน PLC</b> ยังเป็น 0 ครั้ง เพราะยังไม่มีบอร์ดถาม</div>
</div>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> แผงรีจิสเตอร์ขึ้น "ระบบนี้ไม่มี PLC หรือยังไม่ได้เปิดเซิร์ฟเวอร์ Modbus" ให้ทำข้อ 1–3 ของหน้าถัดไปก่อน</div>

---

## เปิดเซิร์ฟเวอร์ Modbus ให้ reTerminal: ขั้นเดิมจากคาบ 7

<div class="play" style="grid-template-columns:1.3fr 1fr">
<div>
<div class="shot"><img src="img/course/s09-modbus-on.webp" alt="บน ปุ่มตั้งค่ามุมขวาบน ล่าง หน้าตั้งค่า การเชื่อมต่อ ความปลอดภัย ช่องระบบเปิดรายการอยู่ และแถวสวิตช์เปิดเซิร์ฟเวอร์ Modbus ของระบบนี้ที่ยังปิด เลข 1 ถึง 3" style="max-height:195px"></div>
<div class="shot"><img src="img/course/s09-modbus-ip.webp" alt="รายการเครื่องที่เชื่อมต่อได้ ช่องเพิ่มที่อยู่ ปุ่มปิดหน้าตั้งค่า หน้าต่างยืนยันว่าเป็นเจ้าของ และแผงต่อบอร์ดที่มีช่อง Modbus TCP และ Unit ID เลข 4 ถึง 8" style="max-height:225px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 IP ในภาพถูกปิดไว้ พอร์ตในภาพ (5020) เป็นของเครื่องที่ถ่าย เลขในภาพตรงกับขั้นทางขวา ทำครั้งแรกในคาบ 7 หน้า "เพิ่มเติม A: ต่อ Scene เปิด Modbus ให้ reTerminal"</div>
</div>
<div>
<ol class="steps" style="font-size:.72em">
<li><span><b>ตั้งค่า</b> มุมขวาบน › <b>การเชื่อมต่อ</b> › <b>ความปลอดภัย</b> › เลื่อนถึง <b>การเข้าถึง Modbus</b></span></li>
<li><span>ช่อง <b>ระบบ</b> เลือกระบบของเราเอง (ช่องนี้ไม่เปลี่ยนตามระบบที่เปิดอยู่)</span></li>
<li><span>เปิดสวิตช์ <b>เปิดเซิร์ฟเวอร์ Modbus ของระบบนี้</b></span></li>
<li><span>ลงบอร์ด reTerminal: ช่อง <b>เพิ่มที่อยู่</b> ใส่ IP ของ reTerminal › <b>เพิ่ม</b></span></li>
<li><span><b>ยืนยันว่าเป็นเจ้าของ</b>: ใส่ <b>รหัสลับของเจ้าของ</b> › <b>ยืนยัน</b> (ใช้ได้ 5 นาที)</span></li>
<li><span>รายการ <b>เครื่องที่เชื่อมต่อได้</b> ขึ้น IP นั้น</span></li>
<li><span>กด ✕</span></li>
<li><span>แผง <b>ต่อบอร์ด</b> มีช่อง <b>Modbus TCP</b> และ <b>Unit ID</b> กดไอคอน <b>คัดลอก</b> ของกล่อง 5 บรรทัดใหม่</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> หลังข้อ 3 <b>เวลาในระบบ</b> กลับไปที่ 08:00 และ <code>PLC_PORT</code> ในกล่องเท่ากับช่อง Modbus TCP ไม่ใช่ 0</div>
</div>
</div>

---

## เปิดเซิร์ฟเวอร์ Modbus ให้ reTerminal: ขั้นเดิมจากคาบ 7 (ต่อ)

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ① Scene ขึ้นการ์ดพร้อมปุ่ม <b>อนุญาตที่อยู่นี้</b> แปลว่าลืมข้อ 4 ② ใช้พอร์ตเลขในช่อง Modbus TCP ไม่ใช่ 502 ③ <b>บอร์ดมีปัญหา: Run on Emulator</b> ทำแค่ข้อ 1–3 แล้วอ่านตัวอย่างใน Emulator ซึ่งขึ้นป้าย SIM (ค่าจำลอง)</div>

<div class="shot"><img src="img/steps/s10/s10-crop-modbus-allow.webp" alt="การ์ดของ Scene ที่ขึ้นปุ่ม อนุญาตที่อยู่นี้ เมื่อมีเครื่องใหม่ต่อเข้า Modbus" style="max-height:140px"></div>
<div class="credit">ภาพจาก BENTO Scene ระบบฟาร์มผัก การ์ดไม่ให้เครื่องใหม่ต่อ Modbus</div>

---

## กิจกรรม 2 อ่านค่า PLC ให้ตรงกันสามที่

<div class="play">
<div>
<div class="shot"><img src="img/course/s09-plc-connect.webp" alt="แผงต่อบอร์ดของ Scene หลังเปิดเซิร์ฟเวอร์ Modbus จุด PLC สีเขียว ช่อง Modbus TCP 5020 ช่อง Unit ID 1 และกล่อง 5 บรรทัดที่มี PLC_PORT = 5020" style="max-height:190px"></div>
<div class="duo">
<figure><img src="img/ex/modbus-tank-pump.webp" alt="จอ modbus-tank-pump สถานีสูบน้ำ ระดับน้ำ 51.8 เปอร์เซ็นต์" style="max-height:150px"><figcaption><a href="https://ide.bentoedge.com/?example=modbus-tank-pump" target="_blank"><code>modbus-tank-pump</code></a> (ฟาร์มผัก)</figcaption></figure>
<figure><img src="img/ex/modbus-register-browser.webp" alt="จอ modbus-register-browser ตารางรีจิสเตอร์ทุกแถว" style="max-height:150px"><figcaption><a href="https://ide.bentoedge.com/?example=modbus-register-browser" target="_blank"><code>modbus-register-browser</code></a> (สายบรรจุขวด PET)</figcaption></figure>
</div>
<div class="credit">บน: BENTO Scene 0.6.9 IP ในภาพถูกปิดไว้ เลข 1 ตรงกับคำใบ้ 1 ล่าง: BENTO Emulator ตัวอย่าง Modbus ไม่ใช้กับ Eva Kit (<code>modbus-tank-pump</code> ขึ้น "ui: create failed" หน่วยความจำภาพไม่พอ)</div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทาย:</b> หลังเล่นเหตุถังน้ำต่ำ ค่าในแผงกับการ์ดจะเปลี่ยนพร้อมกันไหม</div>
<ol class="steps">
<li><span>Scene: ระบบที่มี PLC จุด PLC สีเขียว จด <b>Modbus TCP</b> และ <b>Unit ID</b></span></li>
<li><span>แผงรีจิสเตอร์ › <b>ค่าวัด</b> › ช่องระดับถังหรือขวดดี ÷10 เทียบการ์ด</span></li>
<li><span>IDE: เปิดตัวอย่าง Modbus › <b>Open in Python</b> › วาง 5 บรรทัดที่คัดลอกจากแผง <b>ต่อบอร์ด</b> ทับบรรทัด 1–6 (เหลือ <code>PREFIX</code> บรรทัดเดียว) › <b>Program to Device</b> ลง reTerminal (ครั้งแรกใส่ BENTO PIN) การ์ด <b>บอร์ดอ่าน PLC</b> นับเพิ่ม <b>บอร์ดมีปัญหา: Run on Emulator</b></span></li>
<li><span>เล่นเหตุ 1 อย่าง แล้วกด <b>รีเซ็ตระบบ</b> จดค่าทั้งสามช่วง</span></li>
</ol>
<div class="see"><b>ผ่านเมื่อ</b> ตาราง 3 แถว (ก่อนเหตุ หลังเหตุ หลังรีเซ็ต) × 2 คอลัมน์ (การ์ด, แผง ÷10) ต่างกันไม่เกิน 0.1</div>
</div>
</div>

---

## กิจกรรม 2 อ่านค่า PLC ให้ตรงกันสามที่ (ต่อ)

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ① ขึ้น SIM หรือ "PLC ไม่ตอบ" แปลว่ายังไม่เปิดเซิร์ฟเวอร์ Modbus หรือใช้ 5 บรรทัดเก่า (<code>PLC_PORT = 0</code>) "another map" แปลว่าต่อถึง PLC ของระบบอื่น ② จุด PLC สีเทา แปลว่าไม่มี PLC หรือ PLC ถูกตั้งเงียบ ③ สายที่ไม่มี PLC ฝึกกับฟาร์มผักแล้วกลับมาระบบตัวเอง</div>

<div class="shot"><img src="img/steps/s10/s10-crop-plc-panel.webp" alt="แผงรีจิสเตอร์ PLC ของ Scene เมื่อต่อ PLC ได้ ไม่ขึ้น SIM" style="max-height:170px"></div>
<div class="credit">ภาพจาก BENTO Scene ระบบฟาร์มผัก แผงรีจิสเตอร์ PLC</div>

<div class="tip" style="font-size:.66em"><b>Program to Device มี 3 ขั้น</b> กดปุ่ม › <b>Replace</b> ถ้า IDE ถาม › <b>OK</b> ที่ <b>Upload Successful</b> (ภาพจาก Eva Kit ข้อ 33–35 ของ reTerminal ยังไม่มีภาพ)</div>
<div style="display:flex;gap:8px;justify-content:center;align-items:center"><img src="img/steps/s10/rb-33.webp" alt="ปุ่ม Program to Device" style="max-height:105px;max-width:32%"><img src="img/steps/s10/rb-34.webp" alt="ปุ่ม Replace" style="max-height:105px;max-width:32%"><img src="img/steps/s10/rb-35.webp" alt="ปุ่ม OK ของ Upload Successful" style="max-height:105px;max-width:32%"></div>

---
## กิจกรรม 3 ตรวจจอตามมาตรฐาน 13 ข้อ ดูเฉพาะข้อที่เปลี่ยน

<div class="play">
<div>
<div class="shot"><img src="img/course/s09-download-py.webp" alt="แถบเครื่องมือแถวที่สองของ BENTO IDE บอร์ด reTerminal: Program to Device, Install BENTO, ไอคอน Download .py เลข 1" style="max-height:100px"></div>
<div class="credit">BENTO IDE เลข 1 ตรงกับคำใบ้ 1 </div>
<div class="shot"><img src="img/steps/s10/s10-crop-dots-check26.webp" alt="รายงานตรวจครั้งแรก เลข 1 ที่ข้อ 2 เลข 2 ที่ข้อ 6" style="max-height:130px"></div>
<div class="credit">ภาพ: รายงานตรวจของ E17.py (ระบบ industry) เป็นตัวแทน</div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทาย:</b> ตัว mid ของสายเราจะได้ผลต่างจากตัว basic ที่ตรวจในคาบ 6 ข้อไหน</div>
<ol class="steps">
<li><span>IDE: ตัวอย่างจากกิจกรรม 1 › <b>Download .py</b> ได้ <code>main.py</code></span></li>
<li><span>Scene (ระบบเดียวกัน): <b>ไฟล์ › ตรวจ BENTO App ตามมาตรฐาน…</b> › เลือก <code>main.py</code></span></li>
<li><span>วงเฉพาะข้อที่ผลต่างจากคาบ 6 และข้อ 10–13 แล้วหาบรรทัดในโค้ด 2 ข้อ</span></li>
</ol>

<div class="see"><b>ควรเห็น</b> ข้อ 1–13 ขึ้น PASS / FAIL ข้อ 10–13 ขึ้น "ตรวจตอนรัน" · <b>ผ่านเมื่อ</b> มีภาพผล จด 2 ข้อพร้อมเลขบรรทัด และบอกได้ว่าทำไม "ตรวจตอนรัน" ไม่ใช่ "ผ่าน"</div>
</div>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ① ข้อ 2 ขึ้นผลแปลก แปลว่าเปิดระบบผิดก่อนกดตรวจ ② ผลไม่เปลี่ยนหลังแก้ แปลว่าเลือกไฟล์เก่า ดูชื่อไฟล์บรรทัดบนสุด ความหมายทั้ง 13 ข้ออยู่ที่คาบ 6 หน้า "มาตรฐาน Smart HMI 13 ข้อ" </div>

<div class="dots">

① `PREFIX = "industry/"` → ข้อ 2 ในรายงาน: ทุกหัวข้อต้องขึ้นต้นด้วยค่านี้ (ภาพ ①)
② `if not L["live"]:` → ข้อ 6 ในรายงาน: ไม่ส่งค่าจำลองไป Scene (ภาพ ②)

</div>

---
## กิจกรรม 3 ตรวจจอตามมาตรฐาน 13 ข้อ ดูเฉพาะข้อที่เปลี่ยน (ต่อ)

<div class="play">
<div>
<div class="shot"><img src="img/steps/s10/s10-crop-dots-check246.webp" alt="รายงานตรวจครั้งแรกของ E17.py ข้อ 2 ถึง 6 เลข 1 ข้างข้อ 2 FAIL ชี้บรรทัด 54 และ 46 หัวข้ออ่านจากโค้ดไม่ได้ เลข 2 ข้างข้อ 4 PASS เลข 3 ข้างข้อ 6 FAIL บรรทัด 46 ส่งโดยไม่มีตัวบอกว่าต่ออยู่" style="max-height:260px"></div>
<div class="credit">ภาพ: รายงานตรวจของ E17.py (ระบบ industry) เลขบรรทัดในรายงานเป็นของ E17.py ไม่ใช่ของตัวอย่าง</div>
</div>
<div>
<p style="font-size:.62em;margin:.1em 0">บรรทัดจาก <code>hmi-industry-scene-basic</code> ไฟล์ mid ของสายคุณมีเลขบรรทัดต่างออกไป ให้ค้นชื่อฟังก์ชันแทน</p>

```python
T_LINE = PREFIX + "line/status"  # 89  ข้อ 2 แบบที่อ่านจากโค้ดได้
mqtt.subscribe(PREFIX + t)       # 308 ข้อ 2 แบบเดียวกับ "PREFIX + t" ในรายงาน
listen()                         # 294 ข้อ 4 อ่านก่อน subscribe ถัดไป
    if not L["live"]:            # 530 ข้อ 6 ไม่ส่งค่าจำลองไป Scene
```

<div class="dots">

① ข้อ 2 FAIL เพราะบรรทัด 54 และ 46 ของ E17.py ต่อหัวข้อแบบ `PREFIX + t` และ `*args` ตัวตรวจอ่านไม่ได้ ในตัวอย่างค้น `PREFIX + t` (ภาพ ①)
② `listen()` → ข้อ 4 PASS (ภาพ ②)
③ ข้อ 6 FAIL เพราะบรรทัด 46 ของ E17.py ส่งโดยไม่มีตัวบอกว่าต่ออยู่ ในตัวอย่างคือ `if not L["live"]:` (ภาพ ③)

</div>
</div>
</div>

---

## LVGL ขั้น 8 ต่อ: ภาษาสถานะ สี จังหวะ คำ และเสียงตรงกันทุกช่องทาง

<div class="fig">
<svg viewBox="0 0 1100 250" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:230px" role="img" aria-label="ภาษาสถานะสี่ระดับ ปกติสีเทาติดนิ่ง เฝ้าดูสีเหลืองติดนิ่ง เตือนสีส้มกะพริบช้า อันตรายสีแดงกะพริบเร็ว แต่ละระดับมีคำและเสียงของตัวเอง">
<text x="20" y="62" font-size="17" font-weight="700" fill="#455a64">สี + คำ</text>
<text x="20" y="132" font-size="17" font-weight="700" fill="#455a64">จังหวะไฟ</text>
<text x="20" y="200" font-size="17" font-weight="700" fill="#455a64">เสียง</text>
<rect x="140" y="10" width="220" height="230" rx="14" fill="#eceff1" stroke="#78909c" stroke-width="3"/>
<rect x="160" y="34" width="180" height="44" rx="22" fill="#78909c"/><text x="250" y="64" font-size="23" font-weight="700" fill="#fff" text-anchor="middle">ปกติ</text>
<circle cx="200" cy="126" r="22" fill="#78909c"/><text x="234" y="132" font-size="17" fill="#37474f">ติดนิ่ง</text>
<text x="250" y="200" font-size="15" fill="#37474f" text-anchor="middle">ดัง good ตอนกลับมาปกติ</text>
<rect x="380" y="10" width="220" height="230" rx="14" fill="#fff8e1" stroke="#f9a825" stroke-width="3"/>
<rect x="400" y="34" width="180" height="44" rx="22" fill="#f9a825"/><text x="490" y="64" font-size="23" font-weight="700" fill="#fff" text-anchor="middle">เฝ้าดู</text>
<circle cx="440" cy="126" r="22" fill="#f9a825"/><text x="474" y="132" font-size="17" fill="#37474f">ติดนิ่ง</text>
<text x="490" y="200" font-size="15" fill="#37474f" text-anchor="middle">เงียบ</text>
<rect x="620" y="10" width="220" height="230" rx="14" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/>
<rect x="640" y="34" width="180" height="44" rx="22" fill="#ef6c00"/><text x="730" y="64" font-size="23" font-weight="700" fill="#fff" text-anchor="middle">เตือน</text>
<g><animate attributeName="opacity" dur="1.6s" repeatCount="indefinite" values="1;1;0.12;0.12" keyTimes="0;0.5;0.55;1"/><circle cx="680" cy="126" r="22" fill="#ef6c00"/></g>
<text x="714" y="132" font-size="17" fill="#37474f">กะพริบช้า</text>
<text x="730" y="200" font-size="15" fill="#37474f" text-anchor="middle">ดังครั้งเดียวตอนแย่ลง</text>
<rect x="860" y="10" width="220" height="230" rx="14" fill="#ffebee" stroke="#c62828" stroke-width="3"/>
<rect x="880" y="34" width="180" height="44" rx="22" fill="#c62828"/><text x="970" y="64" font-size="23" font-weight="700" fill="#fff" text-anchor="middle">อันตราย</text>
<g><animate attributeName="opacity" dur="0.6s" repeatCount="indefinite" values="1;1;0.12;0.12" keyTimes="0;0.5;0.55;1"/><circle cx="920" cy="126" r="22" fill="#c62828"/></g>
<text x="956" y="132" font-size="17" fill="#37474f">กะพริบเร็ว</text>
<text x="970" y="186" font-size="15" fill="#37474f" text-anchor="middle">ดังซ้ำไม่ถี่กว่าทุก 10 วิ</text>
<text x="970" y="210" font-size="13" fill="#c62828" text-anchor="middle">กดรับทราบให้เงียบได้</text>
<text x="970" y="228" font-size="13" fill="#c62828" text-anchor="middle">แต่ไฟยังอยู่จนต้นเหตุหาย</text>
</svg>
</div>

<div class="shot"><img src="img/steps/s10/s10-crop-mc-bottom.webp" alt="จอเครื่องอัด ปุ่มสถานะและการ์ดค่าที่ใช้สีเทาเป็นค่าปกติ" style="max-height:140px"></div>
<div class="credit">ภาพจาก Emulator ตัวอย่าง hmi-machine-control-scene-mid</div>

---

## LVGL ขั้น 8 ต่อ: ภาษาสถานะ สี จังหวะ คำ และเสียงตรงกันทุกช่องทาง (ต่อ)

<div class="cols">
<div class="c40">
<svg viewBox="0 0 470 170" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" role="img" aria-label="ลูป Python บนแกน CM33 ฝากคำสั่งลงคิว งานวาดจอบนแกน CM55 เป็นตัวเดียวที่แตะ LVGL" style="background:#fff;border-radius:8px;border:1px solid #cfd8dc;max-height:170px">
<rect x="10" y="20" width="140" height="70" rx="10" fill="#e3f2fd" stroke="#1e88e5" stroke-width="3"/><text x="80" y="50" font-size="15" font-weight="700" fill="#1565c0" text-anchor="middle">ลูป Python</text><text x="80" y="72" font-size="13" fill="#37474f" text-anchor="middle">แกน CM33</text>
<rect x="185" y="35" width="90" height="40" rx="8" fill="#eceff1" stroke="#78909c" stroke-width="2"/><text x="230" y="61" font-size="14" fill="#37474f" text-anchor="middle">คิวคำสั่ง</text>
<rect x="310" y="20" width="150" height="70" rx="10" fill="#ede7f6" stroke="#5e35b1" stroke-width="3"/><text x="385" y="50" font-size="15" font-weight="700" fill="#4527a0" text-anchor="middle">งานวาดจอ</text><text x="385" y="72" font-size="13" fill="#37474f" text-anchor="middle">CM55 แตะ LVGL คนเดียว</text>
<path d="M150 55 H182" stroke="#455a64" stroke-width="3"/><path d="M275 55 H307" stroke="#455a64" stroke-width="3"/>
<g><animateMotion dur="2.4s" repeatCount="indefinite" path="M150 55 H307"/><circle r="6" fill="#1e88e5"/></g>
<text x="235" y="122" font-size="14" fill="#37474f" text-anchor="middle">ส่ง gateway/status เสร็จแล้วกลับมา ui.poll() ทันที</text>
<text x="235" y="148" font-size="14" fill="#c62828" text-anchor="middle">ลูปที่รอเน็ตนาน ทำให้จอไม่ตอบแตะ</text>
</svg>
</div>
<div>
<div class="no" style="font-size:.64em;margin-top:0">ภาษาสถานะในคอร์สนี้ทำด้วยคำสั่ง <code>ui</code> ที่เรามี เช่น <code>.color()</code> ข้อความของป้าย และเสียง ส่วน style, flex/grid, <code>lv_timer</code> และการเลือกฟอนต์ของ LVGL ตัวเต็ม <code>ui</code> ไม่มี ดูเป็นแนวคิดจากแผนภาพนี้<br>ค่าปกติเป็นสีเทา สีมีไว้บอกสิ่งผิดปกติ และต้องมีคำหรือรูปทรงกำกับเสมอ (ต่อจากคาบ 9 หน้า "LVGL ขั้น 8: ลำดับจอ 3 ระดับ และเตือนด้วยรูปทรงคู่สี") ยิ่งรุนแรงยิ่งเร่ง เตือนถี่เกินไป คนจะเลิกฟัง</div>
<div class="tip" style="font-size:.66em">จอระดับกลาง <code>hmi-machine-control-scene-mid</code> ต่อจากตัว basic มีคำกำกับทุกสถานะและมีภารกิจระดับกลาง <code>curtain_stop</code> (อ่านใน Emulator เท่านั้น ตัว mid บน reTerminal ยังไม่ได้ลอง)</div>
</div>
</div>

<div class="shot"><img src="img/steps/s10/s10-crop-mc-left.webp" alt="จอเครื่องอัดระดับกลาง มีคำกำกับทุกสถานะ" style="max-height:150px"></div>
<div class="credit">ภาพจาก Emulator ตัวอย่าง hmi-machine-control-scene-mid</div>

---

## ลองเล่น: หาภาษาสถานะบนจอตัวอย่างระดับกลาง

<div class="play">
<div>
<div class="shot"><img src="img/ex/hmi-machine-control-scene-mid.webp" alt="จอเครื่องอัด PR-1 มีคำบอกสถานะ ปกติ กำลังอัด แผนที่ไม่ตรง และปุ่มเตือน"></div>
<div class="credit">ภาพจาก BENTO Emulator <a href="https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid" target="_blank">hmi-machine-control-scene-mid</a> ยังไม่ต่อ Scene</div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทาย:</b> คนตาบอดสีดูจอนี้แล้ว จะยังอ่านสถานะออกไหม</div>
<ol class="steps">
<li><span><b>เลือกบอร์ดในหน้า Welcome ก่อน</b> แล้วเปิดลิงก์ <a href="https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid" target="_blank"><code>hmi-machine-control-scene-mid</code></a> (ตัวนี้เป็นของ Dev Kit ไม่ขึ้นในช่องค้นหาของ Eva) กด <b>Open in Python</b> แล้ว <b>Run on Emulator</b></span></li>
<li><span>หาคำบอกสถานะบนจอทุกคำ (มุมบน การ์ดน้ำมัน การ์ด PLC ปุ่มแถวล่าง) จดว่าแต่ละคำใช้สีอะไร</span></li>
<li><span>วงคำที่ใช้สีขัดกับหลัก "ปกติเป็นสีเทา" เก็บไว้เป็นตัวเลือกของกิจกรรม 4</span></li>
</ol>
<!-- emu-ok: a ตัวอย่าง mid เป็นของ Dev Kit ไม่มีบนบอร์ดของผู้เรียน อ่านใน Emulator เท่านั้น -->
<div class="see"><b>ควรเห็น</b> ทุกสถานะมีคำกำกับ เช่น <b>ปกติ</b> สีเขียว <b>SIM</b> ตามด้วยข้อความสีเหลือง <b>แผนที่ไม่ตรง (another map)</b> สีส้ม</div>
</div>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> IDE ต้องเลือกบอร์ด <b>BENTO RPi (reTerminal)</b> อยู่ (ที่ <b>Welcome</b> ตามคาบ 8) และต้องเปิดตัวอย่างจากลิงก์หรือกด <b>Open in Python</b> เสมอ วางโค้ดลงช่องแก้โค้ดตรง ๆ จะขึ้น <code>KeyError: picture 'mci_d0'</code></div>

---

## จอแย่ vs จอดี: ชุดพื้นฐาน กับชุดกลางของเครื่องอัด

<div class="duo">
<figure><img src="img/steps/s10/s10-pvg-poor.webp" alt="จอ hmi-machine-control-scene-basic บน Emulator ชุดพื้นฐาน กรอบ ① ครอบทั้งจอ" style="max-height:260px"><figcaption style="font-size:.6em"><b>ก่อน</b> <code>hmi-machine-control-scene-basic</code> ชุดพื้นฐาน จอเครื่องอัดที่ต่อ Scene ได้ กรอบ ① คือทั้งจอ ให้วงจุดที่คนหน้าเครื่องอ่านยากเองบนภาพ</figcaption></figure>
<figure><img src="img/steps/s10/s10-pvg-good.webp" alt="จอ hmi-machine-control-scene-mid บน Emulator ชุดกลาง กรอบ ① ครอบทั้งจอ" style="max-height:260px"><figcaption style="font-size:.6em"><b>หลัง</b> <code>hmi-machine-control-scene-mid</code> ชุดกลาง ข้อมูลชุดเดียวกัน มีคำกำกับทุกสถานะ และมีภารกิจระดับกลางให้ Scene ตัดสิน</figcaption></figure>
</div>

<div class="think"><b>อันไหนที่โรงงาน/SME ยอมจ่าย เพราะอะไร</b> คุยกับเพื่อนข้างตัว 1 นาที แล้วตอบเป็นประโยคเดียว สายอื่นเทียบตัว basic กับตัว mid ของสายตัวเอง เช่น <code>hmi-pos-scene-basic</code> กับ <code>hmi-pos-scene-mid</code></div>

<div class="goal"><b>ลองคิดต่อ (ข้อสันนิษฐาน ไม่ใช่ข้อเท็จจริง):</b> ขายเป็นแพ็กเกจระดับได้ ลูกค้าเริ่มจากชุดพื้นฐานแล้วอัปเกรด เห็นด้วยไหม เพราะอะไร</div>

<div class="credit">ภาพจาก BENTO Emulator ทั้งสองจอเป็นตัวอย่างของระบบส่วนเครื่องจักรโรงงาน ตัว mid อ่านใน Emulator เท่านั้น ตัว basic ค้นไม่เจอบน Eva Kit ให้เปิดด้วยลิงก์</div>

---

## กิจกรรม 4 ปรับจอให้คนหน้างานใน HMI Studio

<div class="play">
<div>
<div class="shot"><img src="img/course/s09-studio-edit.webp" alt="HMI Studio บอร์ด BENTO RPi (reTerminal) จอเครื่องอัด PR-1 เลข 2 ป้ายหัวจอที่เลือก เลข 3 ช่องข้อความในแผงขวา เลข 4 ปุ่ม Emulator บนแถบของ Studio" style="max-height:300px"></div>
<div class="credit">ภาพจาก BENTO IDE (HMI Studio) เปิด hmi-machine-control-scene-mid (อ่านใน Emulator เท่านั้น) เลขในภาพตรงกับคำใบ้ทางขวา</div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทาย:</b> แก้จอใน Studio แล้ว 5 บรรทัดที่วางจาก Scene จะยังอยู่ไหม</div>
<p style="font-size:.78em;margin:.2em 0"><b>เป้า</b> เปลี่ยนจอ 1 อย่างตามประโยคปัญหาคาบ 9 ด้วยภาษาสถานะ เช่น ค่าปกติเป็นสีเทา คำเตือนขึ้นบนสุด ตัวเลขใหญ่พอให้อ่านจากอีกฝั่งห้อง แล้วให้ Scene ตรวจซ้ำ</p>
<p style="font-size:.7em;margin:.2em 0"><b>คำใบ้</b> ① ตัวอย่างจากกิจกรรม 1 › <b>Open in HMI Studio</b> ② คลิกชิ้นบนจอ ③ แก้ที่แผงขวา ④ <b>Emulator</b> บนแถบของ Studio ทดสอบกับเหตุเดิม ⑤ <b>Download .py</b> › ที่ Scene กด <b>ตรวจอีกไฟล์</b> แล้ว <b>Save Project</b> เก็บ <code>.zip</code> ไว้คาบ 11<br>ใช้ Studio ไม่คล่อง ดูคาบ 6 หน้า "กิจกรรม 3 ขั้น 1: เปิดแถวเดิมใน HMI Studio"</p>
<div class="see"><b>ผ่านเมื่อ</b> มีภาพจอก่อน/หลัง ผลตรวจครั้งที่สองไม่มีข้อไหนแย่ลง และบอกได้ 1 ประโยคว่าแก้เพื่อใคร</div>
<div class="hasb"><b>ลงบอร์ด reTerminal</b> กด <b>Program to Device</b> ลง reTerminal (ครั้งแรกใส่ BENTO PIN) แล้วทดสอบกับเหตุเดิม <b>บอร์ดมีปัญหา:</b> Run on Emulator ใช้ผลบน Emulator</div>
</div>
</div>

---

## กิจกรรม 4 ปรับจอให้คนหน้างานใน HMI Studio (ต่อ)

<div class="tip"><b>มูลค่าของจอ</b> คนที่มองจอเครื่องอัดนี้คือช่างคุมเครื่องและหัวหน้ากะในโรงงานชิ้นส่วนหรือ SME เมื่อเครื่องหยุดกะทันหัน จอที่เตือนบนสุดด้วยคำสั้นและตัวเลขใหญ่ ช่วยให้รู้ว่าต้องทำอะไรก่อน ลดเวลาไล่หาจุดเสีย และลดการกดผิดปุ่ม</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ① 5 บรรทัดหาย แปลว่าเลือก "แทนที่ด้วย …" ไป โค้ดเดิมอยู่ใน ประวัติ / History แล้ววาง 5 บรรทัดจาก Scene ใหม่ ② แผงขวาขึ้น "ชิ้นนี้เป็นของโปรแกรมแม่แบบ" ชิ้นของตัวอย่างแก้ได้เฉพาะบางช่อง ให้เลือกชิ้นอื่น</div>

<div class="shot"><img src="img/steps/s10/s10-crop-mc-bignum.webp" alt="ส่วนบนของจอเครื่องอัด คำเตือนสั้นกับตัวเลขแรงดันตัวใหญ่" style="max-height:110px"></div>
<div class="credit">ภาพจาก Emulator ตัวอย่าง hmi-machine-control-scene-mid</div>

<div class="tip" style="font-size:.66em"><b>Program to Device มี 3 ขั้น</b> กดปุ่ม › <b>Replace</b> ถ้า IDE ถาม › <b>OK</b> ที่ <b>Upload Successful</b> (ภาพจาก Eva Kit ข้อ 33–35 ของ reTerminal ยังไม่มีภาพ)</div>
<div style="display:flex;gap:8px;justify-content:center;align-items:center"><img src="img/steps/s10/rb-33.webp" alt="ปุ่ม Program to Device" style="max-height:105px;max-width:32%"><img src="img/steps/s10/rb-34.webp" alt="ปุ่ม Replace" style="max-height:105px;max-width:32%"><img src="img/steps/s10/rb-35.webp" alt="ปุ่ม OK ของ Upload Successful" style="max-height:105px;max-width:32%"></div>

---

## ลองเล่น: สองสำเนาจากต้นแบบเดียว

<div class="play">
<div>
<div class="shot tall"><img src="img/guide/p7_farm_s1.webp" alt="หน้าต่างสร้างโปรเจกต์ Scene ใหม่ ข้อ 1 เริ่มจาก ข้อ 2 อุตสาหกรรม ข้อ 3 ขนาด ข้อ 4 ชื่อ" style="max-height:370px"></div>
<div class="credit">ภาพจาก BENTO Scene หน้าต่างสร้างโปรเจกต์ Scene ใหม่ (ในภาพเลือกฉากเปล่า วันนี้เลือกข้อถัดลงมา) คู่มือฯ บทที่ 11 "ลองทำ 3 นาที"</div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทาย:</b> สร้างสำเนาจากต้นแบบเดียวกันสองครั้ง คำนำหน้าหัวข้อจะเหมือนกันไหม</div>
<ol class="steps">
<li><span><b>ไฟล์ › โปรเจกต์ Scene ใหม่…</b> (Shift+Cmd+N หรือบน Windows ใช้ Shift+Ctrl+N)</span></li>
<li><span>เลือก <b>เริ่มจากระบบที่มีอยู่</b> แล้วเลือกถังน้ำเล็ก<br>ตั้งชื่อ ถังน้ำของฉัน / My Tank<br>กด <b>สร้าง</b></span></li>
<li><span>จด<b>คำนำหน้าหัวข้อ</b>ในแผงต่อบอร์ด</span></li>
<li><span>สร้างซ้ำด้วยค่าเดิม แล้วจดอีกครั้ง</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> คำนำหน้าขึ้นต้น <code>myta</code> ทั้งคู่ แต่ 4 ตัวท้ายไม่เหมือนกัน และมีไฟล์ <code>my-tank.bentoscene</code> กับ <code>my-tank-2.bentoscene</code> โปรเจกต์ใหม่จึงต้องได้ 5 บรรทัดใหม่ทุกครั้ง</div>
</div>
</div>

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> หน้าต่างไม่มีตัวเลือก <b>เริ่มจากระบบที่มีอยู่</b> ให้ดูข้อ 1 ของหน้าต่าง (ในภาพเลือกฉากเปล่าไว้) แล้วเลือกข้อถัดลงมา</div>

---

## กิจกรรมทางเลือก (แทนกิจกรรม 4): สร้างหน้างานของทีมเอง

<div class="play">
<div>
<div class="shot"><img src="img/guide/p7_farm_s7.webp" alt="โหมดสร้าง เลือกบ่อน้ำ PD-1 แผงเพิ่มอุปกรณ์ขึ้นที่มุมขวาล่าง" style="max-height:330px"></div>
<div class="credit">ภาพจาก BENTO Scene โหมดสร้าง เลือกบ่อน้ำ PD-1 แผง <b>เพิ่มอุปกรณ์</b> อยู่มุมขวาล่าง คู่มือฯ บท 12–13</div>
</div>
<div>
<p style="font-size:.72em;margin:0 0 .2em"><b>เริ่มจากสำเนาที่ใกล้ที่สุด</b> บ่อเลี้ยงปลา ← ฟาร์มผัก, ร้านแพ็กของขาย ← ศูนย์กระจายสินค้าห้องเย็น, ติดตามแม่พิมพ์ข้ามสถานี ← ส่วนเครื่องจักรโรงงาน สำเนาพาภารกิจและเหตุขัดข้องมาด้วย</p>
<ol class="steps">
<li><span><b>ทั้งทีม</b> สร้างสำเนา 1 ไฟล์ → <b>Cmd+S</b> (Windows: Ctrl+S) → ส่ง <code>.bentoscene</code> ให้เพื่อน</span></li>
<li><span><b>งานของฉัน</b> เปิดบนเครื่องตัวเอง → <b>B</b> → วางชิ้นของจุดที่ฉันดูแล → <b>Enter</b> ตั้งชื่อ</span></li>
<li><span>เลือกชิ้นเดียว → <b>เพิ่มอุปกรณ์</b> ติ๊ก 1 ตัว → <b>B</b> → <b>Cmd+S</b></span></li>
<li><span>บอร์ดจริง: ทำตามหน้า <b>ต่อบอร์ดจริงเข้า Scene</b> กับสำเนานี้ (ลองแล้วจริงบน Eva Kit และ reTerminal) ติ๊กหัวข้อและคัดลอก 5 บรรทัดของสำเนา <b>บอร์ดมีปัญหา: Run on Emulator</b></span></li>
</ol>
<div class="see"><b>ผ่านเมื่อ</b> แถบบนเป็นชื่อหน้างานของทีม ชิ้นของฉันมีแถวใน <b>อุปกรณ์และเซนเซอร์ที่ผูก</b> บอกได้ว่าคนหน้างานต้องรู้อะไรจากจุดนั้น <b>บอร์ดมีปัญหา</b> ใช้ Emulator ได้ครบทุกขั้น</div>
</div>
</div>

---

## กิจกรรมทางเลือก (แทนกิจกรรม 4): สร้างหน้างานของทีมเอง (ต่อ)

<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ① หาชิ้นไม่เจอ ให้เลือก <b>ทุกอุตสาหกรรม</b> หรือพิมพ์ aerator, barcode, rfid ② ต่อไม่ได้ เพราะคำนำหน้าเปลี่ยน ต้องจับคู่ใหม่ ③ PLC ขึ้น SIM ให้เปิดเซิร์ฟเวอร์ Modbus ของสำเนา งานรวมทำบนหน้างานของทีมด้วยจอจากกิจกรรม 1</div>

<div class="shot"><img src="img/steps/s10/s10-crop-catalog.webp" alt="รายการชิ้นส่วนในโหมดสร้างของ Scene ที่ค้นหาและกรองตามอุตสาหกรรม" style="max-height:130px"></div>
<div class="credit">ภาพจาก BENTO Scene โหมดสร้างของระบบเครื่องอัด รายการชิ้นส่วน</div>

---

## งานรวม (ระดับ 5): ผ่านกรรมการทั้งสองคน

<div class="play">
<div>
<div style="overflow:hidden;width:584px;height:214px;border-radius:10px;border:1px solid #cfd8dc"><img src="img/guide/mission_tab_pass.webp" alt="แท็บภารกิจผ่านครบทุกข้อ" style="display:block;max-width:none;width:1380px;margin:-736px 0 0 -782px;filter:none"></div>
<div style="overflow:hidden;width:584px;height:126px;border-radius:10px;border:1px solid #cfd8dc;margin-top:10px"><img src="img/guide/hmi_check_fixed.webp" alt="รายงานตรวจ ข้อ 10 ถึง 13 ตรวจตอนรัน" style="display:block;max-width:none;width:612px;margin:-664px 0 0 -14px;filter:none"></div>
<div class="credit">ภาพจาก BENTO Scene หลักฐาน: ภารกิจผ่าน และข้อ 10–13 ที่ต้องพิสูจน์ตอนรัน</div>
</div>
<div>
<ol class="steps">
<li><span>ลงบอร์ด reTerminal: กด <b>Program to Device</b> กับจอที่ปรับแล้ว (ป้าย <b>LIVE</b> ขึ้นเมื่อบอร์ดต่อ Scene แล้ว)</span></li>
<li><span>ภารกิจตัดสินบน Emulator กด <b>Run on Emulator</b> แล้วแตะ <b>ส่งสถานะ</b> 1 ครั้ง<br>กด <b>ใช้ ×N</b> ถ้าขึ้น<br>กด <b>เริ่ม</b> ภารกิจเดิมอีกครั้ง</span></li>
<li><span>ถ่ายวิดีโอ 10 วินาทีตอนจอเปลี่ยนเป็นเตือน</span></li>
<li><span>เขียนหลักฐานข้อ 10–13 ว่าแต่ละข้อพิสูจน์ด้วยอะไร</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ภารกิจตัดสินซ้ำกับจอที่ปรับแล้ว ผลของตัวเราเทียบกับก่อนแก้ได้ <b>บอร์ดมีปัญหา</b> ใช้ Emulator ได้ครบ</div>
<div class="boss"><b>ผ่านเมื่อ:</b> ผลภารกิจหลังแก้ไม่แย่ลงกว่าก่อนแก้ (ผ่านเหมือนเดิม หรืออธิบายจากค่าตอนตัดสินว่าไม่ผ่านเพราะอะไร) ผลตรวจ 13 ข้อสองครั้ง (ก่อน/หลังแก้) และหลักฐานข้อ 10–13 อย่างน้อย 3 ข้อ</div>
</div>
</div>

<!-- emu-ok: c ภารกิจตัดสินบน Emulator (ภารกิจของคาบตัดสินบน Emulator) -->
<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> ① เคยผ่านแต่ตอนนี้ไม่ผ่าน แปลว่าการแก้ไปลบส่วนที่ส่งคำเตือน ให้เทียบโค้ดนอกบรรทัดเครื่องหมาย Studio ② จอเตือนแต่ไม่ผ่าน แปลว่าจอแสดงแต่ไม่ส่ง <code>gateway/status</code></div>

---

## งานรวม (ระดับ 5): ผ่านกรรมการทั้งสองคน (ต่อ)

<div class="think" style="font-size:.7em"><b>ทายก่อน</b> ตัวอย่างดิบไม่ผ่านข้อ 1 จนกว่าจะวาง 5 บรรทัด ส่วนข้อ 2 และ 7 ไม่ผ่านทั้งก่อนและหลังวาง (ข้อ 2: topic ต่อสตริง อ่านจากโค้ดไม่ได้ ข้อ 7: <code>mqtt.connect</code> ส่ง <code>username=</code> กับ <code>password=</code> แบบระบุชื่อ) โค้ดสองแบบนี้ถูกต้อง แต่ตัวตรวจ Scene รุ่นนี้ยังไม่รู้จัก จึงไม่ใช่เราทำพัง</div>

<div class="shot"><img src="img/steps/s10/s10-crop-dots-check12.webp" alt="รายงานตรวจ BENTO App ตามมาตรฐานของ E17.py เลข 1 ข้างข้อ 1 FAIL ไม่มีบรรทัด PLC_HOST และ PLC_PORT เลข 2 ข้างข้อ 2 FAIL" style="max-height:150px"></div>
<div class="credit">ภาพ: รายงานตรวจของ E17.py (ระบบ industry) เป็นตัวแทน</div>
<div class="dots">

① `PLC_HOST` → ข้อ 1 ไม่ผ่านจนกว่าจะวาง 5 บรรทัด (ภาพ ①)
② `topic` → ข้อ 2 หัวข้อต่อสตริง อ่านจากโค้ดไม่ได้ (ภาพ ②)

</div>

<div class="tip" style="font-size:.66em"><b>Program to Device มี 3 ขั้น</b> กดปุ่ม › <b>Replace</b> ถ้า IDE ถาม › <b>OK</b> ที่ <b>Upload Successful</b> (ภาพจาก Eva Kit ข้อ 33–35 ของ reTerminal ยังไม่มีภาพ)</div>
<div style="display:flex;gap:8px;justify-content:center;align-items:center"><img src="img/steps/s10/rb-33.webp" alt="ปุ่ม Program to Device" style="max-height:105px;max-width:32%"><img src="img/steps/s10/rb-34.webp" alt="ปุ่ม Replace" style="max-height:105px;max-width:32%"><img src="img/steps/s10/rb-35.webp" alt="ปุ่ม OK ของ Upload Successful" style="max-height:105px;max-width:32%"></div>

---

## ด่านของคาบ: โค้ชติ๊ก ด่าน 0 ถึง 3

<div class="think"><b>ด่าน 0 (ต้นงานลงมือ)</b> แผง <b>ต่อบอร์ด</b> ของ Scene ขึ้นชื่อบอร์ดของตัวอย่างสายตัวเองพร้อมคำว่า <b>Connected</b> (กิจกรรม 1 ขั้น 1)</div>

<ul class="gate">
<li><span><b>ด่าน 1</b> การ์ดภารกิจขึ้นผลของสายตัวเอง ชี้ชื่อคำเตือนในแถว <code>gateway/status</code> ได้ และทำให้ไม่ผ่านด้วยการแก้ 1 ตัวอักษร (กิจกรรม 1)</span></li>
<li><span><b>ด่าน 2</b> ตาราง 3 แถวของค่า PLC การ์ดกับแผง ÷10 ต่างกันไม่เกิน 0.1 (กิจกรรม 2)</span></li>
<li><span><b>ด่าน 3</b> ภาพจอก่อน/หลังแก้ ผลตรวจครั้งที่สองไม่มีข้อไหนแย่ลง และภารกิจเดิมตัดสินซ้ำกับจอใหม่ (กิจกรรม 4 และงานรวม)</span></li>
</ul>

<div class="coach"><b>ติดเกิน 5 นาที</b> ① อ่านกล่อง "ถ้าไม่เห็นแบบนี้" ท้ายหน้า ② ถามเพื่อนข้าง ๆ ③ ยกมือเรียกโค้ช<br><b>ผ่านหรือไม่</b> โค้ชดูจากจอของคุณ ข้อไหนยังไม่ผ่าน โค้ชเขียน "ไปต่อ 1 ข้อ" ให้หนึ่งบรรทัด<br>ไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย</div>

<div class="tip"><b>แฟ้มหลักฐานของคาบนี้ 3 ชิ้น:</b> ภาพการ์ดภารกิจ (ผ่านและไม่ผ่าน) ตาราง 3 แถวของค่า PLC และภาพจอก่อน/หลังพร้อมผลตรวจ 13 ข้อสองครั้ง (ปิดชื่อบอร์ดและ IP ด้วยกล่องทึบ)</div>

<div class="shot"><img src="img/steps/s10/s10-crop-pass-fail.webp" alt="การ์ดภารกิจผ่านและการ์ดภารกิจไม่ผ่าน ของหลักฐานแฟ้มคาบ" style="max-height:100px"></div>
<div class="credit">ภาพ: การ์ด hmi-pos-scene-basic ผ่าน/ไม่ผ่าน</div>

---

## ความสามารถเพิ่มเติม (ไม่บังคับ) และลองต่อเอง

<div class="trio">
<figure><img src="img/guide/l22_switch.webp" alt="สวิตช์แสดงภาพและการ์ด AI ที่ส่งมาทาง MQTT ในตัวจำลองอุปกรณ์" style="max-height:120px"><figcaption><b>เพิ่มเติม 1</b> ตัวจำลองอุปกรณ์: ติ๊กแสดงภาพและการ์ด AI อ่านแท็ก จำลอง / ทดสอบ / ลิงก์ยังไม่ยืนยัน แล้วปิดสวิตช์</figcaption></figure>
<figure><img src="img/guide/l23_rule_preview_b31.webp" alt="กฎสถานะของชิ้น ระดับมากกว่าหรือเท่ากับ 90 เป็นสีแดง ปุ่มดูตัวอย่าง" style="max-height:120px"><figcaption><b>เพิ่มเติม 2</b> กฎสถานะของชิ้นในสำเนาระบบ เช่น <code>ระดับ ≥ 90 → แดง</code> อธิบายว่าทำไมไม่มีเสียง</figcaption></figure>
<figure><img src="img/guide/l23_lamp_alarm.webp" alt="ถังน้ำขึ้นสีที่เลือกเมื่อค่าถึงเกณฑ์" style="max-height:120px"><figcaption>กฎเปลี่ยนแค่สีในภาพ เสียงจริงมาจากหัวข้อ <b>เตือน</b> ของชิ้นกับปุ่มกระดิ่ง</figcaption></figure>
</div>

<div class="quest" style="font-size:.7em"><b class="lv">เพิ่มเติม 3</b> ภารกิจยาก (อ่านใน Emulator เท่านั้น ตัวอย่างของ Dev Kit): <code>fail_safe_soil</code> (ฟาร์ม ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 โดยตัวอย่างคือ <code>hmi-farm-scene-mid</code>) หรือม่านแสงที่ ×1 กับ ×10 (โรงงาน ผลตัดสิน: รันเองแล้วจด) <b class="lv">เพิ่มเติม 4</b> <span class="dev eva">Eva Kit</span> ต่อ Eva Kit ตามหน้า <b>ต่อบอร์ดจริงเข้า Scene</b> แล้วรันตัวอย่าง basic ที่ขึ้นในช่องค้นหาของ Eva (ยกเว้น <code>hmi-farm-scene-basic</code> กับ <code>hmi-healthcare-scene-basic</code> ที่ซ่อนบน Eva และ <code>hmi-industry-scene-basic</code> ที่ต้องเปิดด้วยลิงก์) แล้วดูว่าภารกิจนับข้อความจากบอร์ดไหน ไม่มี Eva: ทำใน Emulator</div>

---

## ความสามารถเพิ่มเติม (ไม่บังคับ) และลองต่อเอง (ต่อ)

<div class="quest" style="font-size:.7em"><b class="lv">ผสมจริง + จำลอง ขั้น B</b> เห็นว่าบอร์ดจริงสั่ง PLC จำลองได้ และ Scene เป็นคนตัดสิน <b>ทำ:</b> ใช้ภารกิจของกลุ่มจากสนามของฉัน (เช่น <code>auto_fill</code> ที่เติมถังผ่าน PLC จำลอง อ่านใน Emulator เท่านั้น ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 โดยตัวอย่างคือ <code>hmi-farm-scene-mid</code>) เขียน 3 บรรทัด: ใครสั่ง ใครทำ ใครตัดสิน <b>ผ่านเมื่อ:</b> ตอบครบ 3 บรรทัด และแนบภาพการ์ดผลของภารกิจ (ผ่านหรือไม่ผ่านก็ได้ พร้อมค่าตอนตัดสิน) ช่อง <b>ที่มา</b> ในแผงข้อความบอกว่าค่ามาจาก <b>บอร์ด</b> หรือ <b>Scene</b> ขั้นเต็มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/HYBRID_th.md" target="_blank">ผสมจริง + จำลอง</a></div>

<div class="quest" style="font-size:.7em;background:#f1f8e9;border-color:#7cb342"><b class="lv" style="background:#558b2f">ลองต่อเอง</b> <a href="https://ide.bentoedge.com/?example=aiot-s04-16-swipe-scroll-focus" target="_blank"><code>aiot-s04-16-swipe-scroll-focus</code></a> ปัด เลื่อน และโฟกัสบนจอสัมผัส กด <b>Open in Python</b> แล้ว <b>Program to Device</b> ลง Eva Kit (<b>บอร์ดมีปัญหา: Run on Emulator</b>) จดว่าจอตอบการปัดกับการแตะต่างกันอย่างไร</div>

<div class="credit">ภาพจาก BENTO Scene คู่มือฯ ส่วนที่ 3 บทที่ 19 22 23 สำเนาระบบมีคำนำหน้าของตัวเอง ต้องคัดลอก 5 บรรทัดและจับคู่ใหม่</div>

<div class="shot"><img src="img/steps/s10/s10-crop-farm-plc.webp" alt="หน้างานฟาร์มผักใน Scene พร้อมแผงรีจิสเตอร์ PLC และแผงข้อความ MQTT" style="max-height:170px"></div>
<div class="credit">ภาพจาก BENTO Scene ระบบฟาร์มผัก (PLC จำลอง)</div>

---

## ความสามารถเพิ่มเติม (ไม่บังคับ) และลองต่อเอง (ต่อ 2)

<div class="tip" style="font-size:.66em"><b>Program to Device มี 3 ขั้น</b> กดปุ่ม › <b>Replace</b> ถ้า IDE ถาม › <b>OK</b> ที่ <b>Upload Successful</b> (ภาพจาก Eva Kit ข้อ 33–35 ของ reTerminal ยังไม่มีภาพ)</div>
<div style="display:flex;gap:8px;justify-content:center;align-items:center"><img src="img/steps/s10/rb-33.webp" alt="ปุ่ม Program to Device" style="max-height:105px;max-width:32%"><img src="img/steps/s10/rb-34.webp" alt="ปุ่ม Replace" style="max-height:105px;max-width:32%"><img src="img/steps/s10/rb-35.webp" alt="ปุ่ม OK ของ Upload Successful" style="max-height:105px;max-width:32%"></div>

---

## ต่อบอร์ดจริงเข้า Scene ก: เปิดระบบ แล้วแชร์ในเครือข่าย

<div class="tip"><b>ลองแล้วจริงบน Eva Kit และ reTerminal</b> (ขั้นภาพเป็นของ Eva Kit) ภารกิจยังตัดสินบน Emulator ปุ่ม <b>จับคู่ BENTO IDE</b> ช่วยเฉพาะ Emulator ไม่ใช่บอร์ดจริง โน้ตบุ๊กกับบอร์ดอยู่ Wi-Fi เดียวกัน โหลดไฟล์ <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/esi-board-live.bentoscene" target="_blank"><code>esi-board-live.bentoscene</code></a> ก่อน</div>

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-01.webp" alt="เลข 1 ปุ่ม ไฟล์ บนแถบบน" style="max-height:220px"></div>
<ol class="steps" style="counter-reset:st 0"><li><span>ใน <b>BENTO Scene</b> แถบบน กด <b>ไฟล์</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-02.webp" alt="เลข 2 ปุ่ม Open" style="max-height:220px"></div>
<ol class="steps" style="counter-reset:st 1"><li><span>ใน <b>BENTO Scene</b> หน้าต่างเลือกไฟล์ เลือก <code>esi-board-live.bentoscene</code> กด <b>Open</b></span></li></ol>
</div>
</div>
<div class="see"><b>ควรเห็น</b> ระบบชื่อ บอร์ดจริงในซีน มีชิ้น Eva Kit และ reTerminal</div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene ก: เปิดระบบ แล้วแชร์ในเครือข่าย (ต่อ)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-03.webp" alt="เลข 3 ลิงก์ ตั้งค่าความปลอดภัย" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 2"><li><span>ใน <b>BENTO Scene</b> แผงซ้าย กล่องเหลือง กด <b>ตั้งค่าความปลอดภัย</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-04.webp" alt="เลข 4 แท็บ เครือข่าย" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 3"><li><span>ใน <b>BENTO Scene</b> หน้าตั้งค่า รายการซ้าย กด <b>เครือข่าย</b></span></li></ol>
</div>
</div>
<div class="see"><b>ควรเห็น</b> หน้า ความปลอดภัย แล้วหน้า เครือข่าย</div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene ก: เปิดระบบ แล้วแชร์ในเครือข่าย (ต่อ 2)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-05.webp" alt="เลข 5 ตัวเลือก ทุกเครื่องในเครือข่าย" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 4"><li><span>ใน <b>BENTO Scene</b> หน้าตั้งค่า เลื่อนลง เลือก <b>ทุกเครื่องในเครือข่าย</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-06.webp" alt="เลข 6 ปุ่มบันทึกและเริ่มใหม่" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 5"><li><span>ใน <b>BENTO Scene</b> หน้าตั้งค่า กด <b>บันทึกและเริ่มโบรกเกอร์กับ PLC ใหม่</b></span></li></ol>
</div>
</div>
<div class="see"><b>ควรเห็น</b> ตัวเลือก ทุกเครื่องในเครือข่าย ถูกเลือก แล้วมีกล่องให้ตั้งรหัสลับ</div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene ก: เปิดระบบ แล้วแชร์ในเครือข่าย (ต่อ 3)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-07.webp" alt="เลข 7 ช่องรหัสลับ" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 6"><li><span>ใน <b>BENTO Scene</b> กล่องกลางจอ พิมพ์รหัสลับของเรา (12 ตัวขึ้นไป) ทั้งช่อง <b>รหัสลับ</b> และ <b>พิมพ์ซ้ำ</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-08.webp" alt="เลข 8 ปุ่ม ตั้งรหัสลับและล็อกเลย" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 7"><li><span>ใน <b>BENTO Scene</b> กล่องเดียวกัน กด <b>ตั้งรหัสลับและล็อกเลย</b></span></li></ol>
</div>
</div>
<div class="see"><b>ควรเห็น</b> กล่อง แชร์ในเครือข่ายนี้เลยไหม</div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene ก: เปิดระบบ แล้วแชร์ในเครือข่าย (ต่อ 4)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-09.webp" alt="เลข 9 ปุ่ม แชร์ตอนนี้" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 8"><li><span>ใน <b>BENTO Scene</b> กล่องกลางจอ กด <b>แชร์ตอนนี้</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-10.webp" alt="เลข 10 ปุ่มปิดหน้าตั้งค่า" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 9"><li><span>ใน <b>BENTO Scene</b> หน้าตั้งค่า มุมขวาบน กด <b>×</b></span></li></ol>
</div>
</div>
<div class="see"><b>ควรเห็น</b> แถบบนขึ้น แชร์แล้ว · เฉพาะที่จับคู่</div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene ข: จับคู่บอร์ด

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-11.webp" alt="เลข 11 ป้าย แชร์แล้ว" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 10"><li><span>ใน <b>BENTO Scene</b> แถบบน กด <b>แชร์แล้ว · เฉพาะที่จับคู่</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-12.webp" alt="เลข 12 ปุ่ม จับคู่บอร์ด" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 11"><li><span>ใน <b>BENTO Scene</b> กล่อง แชร์และจับคู่ กด <b>จับคู่บอร์ด</b></span></li></ol>
</div>
</div>
<div class="see"><b>ควรเห็น</b> กล่อง จับคู่บอร์ด</div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene ข: จับคู่บอร์ด (ต่อ)

<div class="warn">บทบาท <b>เกตเวย์</b> ใช้ไม่ได้ Scene จะตัดการเชื่อมต่อบอร์ด</div>

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-13.webp" alt="เลข 13 ช่องชื่อบอร์ด" style="max-height:220px"></div>
<ol class="steps" style="counter-reset:st 12"><li><span>ใน <b>BENTO Scene</b> ช่อง <b>ชื่อบอร์ด</b> พิมพ์ <code>bento-eva-board</code> (ต้องตรงกับ <code>CLIENT</code> ในโปรแกรม)</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-14.webp" alt="เลข 14 ช่องบทบาทเลือกผู้ควบคุม" style="max-height:220px"></div>
<ol class="steps" style="counter-reset:st 13"><li><span>ใน <b>BENTO Scene</b> ช่อง <b>บทบาท</b> เลือก <b>ผู้ควบคุม (สั่งงานได้)</b></span></li></ol>
</div>
</div>
<div class="see"><b>ควรเห็น</b> ชื่อ bento-eva-board บทบาท ผู้ควบคุม</div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene ข: จับคู่บอร์ด (ต่อ 2)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-15.webp" alt="เลข 15 ช่องติ๊กหัวข้อของบอร์ด" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 14"><li><span>ใน <b>BENTO Scene</b> กรอบหัวข้อ ติ๊ก <code>esi/eva1/state</code></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-16.webp" alt="เลข 16 ปุ่ม สร้างรหัส" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 15"><li><span>ใน <b>BENTO Scene</b> มุมล่างของกล่อง กด <b>สร้างรหัส</b></span></li></ol>
</div>
</div>
<div class="see"><b>ควรเห็น</b> รหัสใช้ครั้งเดียว กับเวลานับถอยหลัง 10 นาที ห้ามถ่ายหรือส่งต่อรหัส</div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene ค: เปิดโปรแกรมใน BENTO IDE

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-17.webp" alt="เลข 17 การ์ด PSoC Edge Eval Kit" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 16"><li><span>ใน <b>BENTO IDE</b> หน้า Welcome กดการ์ด <b>PSoC Edge Eval Kit</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-18.webp" alt="เลข 18 ปุ่มปิด Welcome" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 17"><li><span>ใน <b>BENTO IDE</b> หน้า Welcome มุมขวาบน กด <b>×</b></span></li></ol>
</div>
</div>
<div class="see"><b>ควรเห็น</b> หน้าทำงานของ Eva Kit</div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene ค: เปิดโปรแกรมใน BENTO IDE (ต่อ)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-19.webp" alt="เลข 19 ปุ่ม Examples" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 18"><li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>Examples</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-20.webp" alt="เลข 20 ช่องค้นตัวอย่าง" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 19"><li><span>ใน <b>BENTO IDE</b> ช่องค้นซ้ายบน พิมพ์ <code>esi-eva-board-to-scene</code></span></li></ol>
</div>
</div>
<div class="see"><b>ควรเห็น</b> การ์ดตัวอย่างเหลือใบเดียว</div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene ค: เปิดโปรแกรมใน BENTO IDE (ต่อ 2)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-21.webp" alt="เลข 21 การ์ดตัวอย่าง" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 20"><li><span>ใน <b>BENTO IDE</b> กดการ์ด <b>Eva Kit ส่งค่าจริงขึ้น BENTO Scene</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-22.webp" alt="เลข 22 ปุ่ม Open in Python" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 21"><li><span>ใน <b>BENTO IDE</b> มุมล่างของกล่องตัวอย่าง กด <b>Open in Python</b></span></li></ol>
</div>
</div>
<div class="see"><b>ควรเห็น</b> โค้ดเปิดในแท็บ Python บรรทัดแรกเป็น SCENE_IP</div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene ง: บอร์ดใส่รหัส

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-23.webp" alt="เลข 23 ปุ่ม Connect" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 22"><li><span>ใน <b>BENTO IDE</b> เสียบสาย USB แล้วกด <b>Connect</b> มุมขวาบน</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-24.webp" alt="เลข 24 รายการ KitProg3" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 23"><li><span>ใน <b>BENTO IDE</b> หน้าต่างของเบราว์เซอร์ เลือก <b>KitProg3 CMSIS-DAP</b></span></li></ol>
</div>
</div>
<div class="see"><b>ควรเห็น</b> รายการพอร์ตมี KitProg3 ถูกเลือก</div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene ง: บอร์ดใส่รหัส (ต่อ)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-25.webp" alt="เลข 25 ปุ่ม Connect ในหน้าต่าง" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 24"><li><span>ใน <b>BENTO IDE</b> หน้าต่างเดียวกัน กด <b>Connect</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-26.webp" alt="เลข 26 ช่องพิมพ์คำสั่ง import mqtt" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 25"><li><span>ใน <b>BENTO IDE</b> ช่องพิมพ์ใต้ TERMINAL พิมพ์ <code>import mqtt</code> กด Enter</span></li></ol>
</div>
</div>
<div class="see"><b>ควรเห็น</b> แถบบนขึ้น Connected และ TERMINAL รับคำสั่ง</div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene ง: บอร์ดใส่รหัส (ต่อ 2)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-27.webp" alt="เลข 27 ช่องพิมพ์คำสั่ง mqtt.pair ปิดรหัสและ IP" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 26"><li><span>ใน <b>BENTO IDE</b> ช่องเดิม พิมพ์ <code>mqtt.pair("รหัสจากข้อ 16", "IP เครื่อง Scene")</code> กด Enter</span></li></ol>
</div>
<div>
<div class="tip">รหัสดูจากกล่องรหัสของข้อ 16 ส่วน IP ดูที่แผง <b>ต่อบอร์ด</b> ช่อง <b>IP เครื่องนี้</b></div>

<div class="shot"><img src="img/steps/s10/rb-pair-result.webp" alt="TERMINAL ขึ้น PAIR paired as bento-eva-board ปิด IP และรหัส" style="max-height:150px"></div>

<div class="see">หลังข้อ 28 TERMINAL ขึ้น <code>[PAIR] paired as 'bento-eva-board'</code></div>
</div>
</div>
<div class="see"><b>ควรเห็น</b> Scene ขึ้นกล่อง บอร์ดขอเข้าร่วม</div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene ง: บอร์ดใส่รหัส (ต่อ 3)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-28.webp" alt="เลข 28 ปุ่ม รับเข้า" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 27"><li><span>ใน <b>BENTO Scene</b> กล่อง บอร์ดขอเข้าร่วม ตรวจชื่อ แล้วกด <b>รับเข้า</b></span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-29.webp" alt="เลข 29 ปุ่ม เสร็จ" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 28"><li><span>ใน <b>BENTO Scene</b> กล่องรหัส กด <b>เสร็จ</b></span></li></ol>
</div>
</div>
<div class="see"><b>ควรเห็น</b> กล่องปิด บอร์ดอยู่ในรายการบอร์ดของแผง ต่อบอร์ด</div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene จ: ใส่ 5 บรรทัด แล้วส่งลงบอร์ด

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-30.webp" alt="เลข 30 ไอคอนคัดลอก 5 บรรทัด" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 29"><li><span>ใน <b>BENTO Scene</b> แผง <b>ต่อบอร์ด</b> กดไอคอนคัดลอกของกล่อง 5 บรรทัด (ไม่เห็นกล่อง ให้กาง <b>▸ วิธีต่อบอร์ดใหม่</b>)</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-31.webp" alt="เลข 31 บรรทัด 1 ถึง 6 ที่เลือก" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 30"><li><span>ใน <b>BENTO IDE</b> ช่องโค้ด ลากเลือกบรรทัด 1–6 ตั้งแต่ <code>SCENE_IP = ""</code> ถึง <code>PREFIX = "esi/"</code></span></li></ol>
</div>
</div>
<div class="see"><b>ควรเห็น</b> บรรทัด 1–6 ถูกเลือกครบ</div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้ ภาพข้อ 30 ใช้พอร์ต 18830 ของเครื่องทดลอง ของคุณมักเป็น 1883 ใช้ค่าจากเครื่องตัวเอง</div>

---

## ต่อบอร์ดจริงเข้า Scene จ: ใส่ 5 บรรทัด แล้วส่งลงบอร์ด (ต่อ)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-32.webp" alt="เลข 32 5 บรรทัดที่วางแล้ว" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 31"><li><span>ใน <b>BENTO IDE</b> วาง 5 บรรทัดที่คัดลอกในข้อ 30 ทับ ตรวจ: บรรทัด 1 ขึ้นต้น <code>BROKER =</code> และมี <code>PREFIX</code> บรรทัดเดียว</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-33.webp" alt="เลข 33 ปุ่ม Program to Device" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 32"><li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>Program to Device</b></span></li></ol>
</div>
</div>
<div class="see"><b>ควรเห็น</b> IDE ถามเรื่อง Replace หรือเริ่มส่งทันที</div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene จ: ใส่ 5 บรรทัด แล้วส่งลงบอร์ด (ต่อ 2)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-34.webp" alt="เลข 34 ปุ่ม Replace" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 33"><li><span>ใน <b>BENTO IDE</b> กล่อง <b>Replace … on the board?</b> กด <b>Replace</b> (ขึ้นเมื่อบอร์ดมีโปรแกรมอยู่แล้ว ไม่ขึ้นก็ข้ามไปข้อ 35)</span></li></ol>
</div>
<div>
<div class="shot"><img src="img/steps/s10/rb-35.webp" alt="เลข 35 ปุ่ม OK ของ Upload Successful" style="max-height:330px"></div>
<ol class="steps" style="counter-reset:st 34"><li><span>ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b></span></li></ol>
</div>
</div>
<div class="see"><b>ควรเห็น</b> กล่องปิด โปรแกรมรันบนบอร์ดแล้ว</div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene จ: ใส่ 5 บรรทัด แล้วส่งลงบอร์ด (ต่อ 3)

<div class="play" style="grid-template-columns:1fr 1fr;gap:14px;align-items:start">
<div>
<div class="shot"><img src="img/steps/s10/rb-36.webp" alt="เลข 36 ชิ้นบอร์ด Eva Kit ที่ค่าตามบอร์ด" style="max-height:220px"></div>
<ol class="steps" style="counter-reset:st 35"><li><span>ใน <b>BENTO Scene</b> ดูชิ้น <b>บอร์ด Eva Kit ของคุณ</b> แล้วเอียงบอร์ดจริง</span></li></ol>
</div>
<div>
<div class="ifnot"><b>ถ้าไม่เห็นแบบนี้:</b> Scene ตัดการเชื่อมต่อ (ภาพล่าง) แปลว่าบทบาทหรือหัวข้อผิด จับคู่ใหม่ตั้งแต่ข้อ 12 โปรแกรมอื่น: ชื่อ = <code>CLIENT</code> และติ๊กหัวข้อที่โปรแกรมนั้นส่ง</div>

<div class="shot"><img src="img/steps/s10/rb-90.webp" alt="ข้อความของ Scene ว่าตัดการเชื่อมต่อบอร์ดเพราะส่งนอกสิทธิ์" style="max-height:90px"></div>
</div>
</div>
<div class="see"><b>ควรเห็น</b> บอร์ดในรายการมีจุดเขียว ค่าบนชิ้นเปลี่ยนตามบอร์ด (แผงซ้ายอาจยังขึ้น ต่อแล้ว รอค่าแรก ไม่ต้องรอ)</div>
<div class="credit">ภาพจากการลองจริงบน Eva Kit กับ BENTO Scene 0.7.4 กล่องดำ = ข้อมูลที่ปิดไว้</div>

---

## ต่อบอร์ดจริงเข้า Scene ฉ: reTerminal (ลองแล้วจริง)

<div class="tip">ใช้ข้อ 11–16 และ 28–29 เหมือนกัน เปลี่ยน 2 อย่าง: ชื่อบอร์ด <code>bento-rt-board</code> ติ๊ก <code>esi/rt1/state</code> โปรแกรมคือ <code>esi-reterminal-board-to-scene</code> บนเครื่องสั่ง <code>mqtt.pair</code> แบบเดียวกับข้อ 27</div>

<div style="display:flex;gap:12px;justify-content:center;align-items:flex-start"><img src="img/steps/s10/rb-rt-scene.webp" alt="BENTO Scene ชิ้น reTerminal แสดงรอบสแกนจากเครื่องจริง บอร์ด bento-rt-board อยู่ในรายการ ปิด IP" style="max-height:270px;max-width:55%"><img src="img/steps/s10/rb-rt-screen.webp" alt="จอ reTerminal ขึ้น linked และหัวข้อ esi/rt1/state" style="max-height:270px;max-width:43%"></div>

<div class="see"><b>ควรเห็น</b> จอ reTerminal ขึ้น <b>linked</b> ชิ้น reTerminal ใน Scene มีรอบสแกนจากเครื่องจริง</div>

<div class="warn"><b>ยังไม่มีภาพ (ยังไม่ได้ลอง):</b> ขั้นใน BENTO IDE ของ reTerminal ได้แก่ จับคู่ IDE ด้วย PIN, สั่ง <code>mqtt.pair</code>, วาง 5 บรรทัด และ <b>Program to Device</b> ตอนลองส่งโปรแกรมลงเครื่องทาง SSH</div>

---

## สนามของฉัน: ภารกิจของกลุ่ม

<div class="cols"><div>

<div class="quest"><b class="lv">หน้างานของกลุ่ม</b> ภารกิจของกลุ่มตัวเองผ่าน (ตัดสินบน Emulator)<br><b>ทำ:</b> 4 ขั้นของสนามของฉันกับตัวอย่างระดับกลางของกลุ่ม ใช้วิธีของกิจกรรม 1 ไม่ผ่านให้อ่าน <b>ค่าตอนตัดสิน</b> แล้วแก้ <code>on_&lt;id&gt;()</code> ทีละจุด<br><b>ผ่านเมื่อ:</b> ภาพแท็บภารกิจขึ้นผ่าน หรือบอกได้ว่าตกเพราะอะไร</div>

<div class="tip">สี่ขั้นทุกคาบ: ① ทายจากการ์ดภารกิจ ② คลิก <code>on_&lt;id&gt;()</code> ในแผง OUTLINE แล้วรันบน Emulator ที่ต่อ Scene ③ แก้ให้เป็นของฉัน ④ ให้ภารกิจตัดสิน ตารางกลุ่มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/MY_SCENE_th.md" target="_blank">สนามของฉัน</a></div>

</div><div class="c40">
<div class="shot"><img src="img/course/myscene-2.webp" alt="แผงต่อบอร์ดขึ้นบอร์ด bento-mc-mid และแท็บภารกิจขึ้นผ่าน" style="max-height:400px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 (รุ่นก่อน ภาพนี้ยังไม่ตั้งรหัสลับ ของเราต้องตั้ง) ② บอร์ดของเรา ③ ผลของภารกิจ</div>
</div></div>

---

<!-- clip:begin -->
## คลิปประจำสัปดาห์ที่ 10: คลิปลงมือ

<div class="clip"><b>โจทย์</b> ให้ภารกิจของ Scene ตัดสินว่าจอของคุณผ่าน: ภารกิจตรวจอะไร คุณจับค่าในแผงรีจิสเตอร์ PLC กับการ์ดบนภาพอย่างไร และปรับจออะไรใน HMI Studio เพื่อคนหน้างานโดยผลตรวจ 13 ข้อไม่แย่ลง ทำคลิป ยาวไม่เกิน 2:00 นาที แนะนำแนวตั้ง 9:16 (แนวนอนก็ได้) ส่งที่ space.bentoedge.com ส่งก่อนคาบ 11</div>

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
<div class="shot"><img src="img/guide/rb_reterminal_local_10.webp" alt="BENTO Scene ตอนบอร์ดจับคู่แล้ว และภารกิจผ่านครบทุกข้อ" style="max-height:250px;background:#fff"></div>
<div class="credit">ภาพตัวอย่าง: ภารกิจของ Scene ผ่านครบทุกข้อ</div>
</div>
</div>

<div class="tip"><b>เล่าครบ 4 เรื่องในการ์ดข้างบน</b><br>ห้ามมีรหัส Wi-Fi รหัสผ่าน หรือข้อมูลส่วนตัวของคนอื่น <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/clips/README_th.md" target="_blank">อ่านกติกาเต็ม</a></div>

---

<!-- clip:end -->

## ติดขัด? อาการที่เจอบ่อย

| อาการ | ลองทำ |
|---|---|
| ยังตัดสินไม่ได้ | อย่ากดรีเซ็ตระบบหรือหยุดเวลาระหว่างตรวจ → ตรวจอีกครั้ง |
| ไม่ผ่าน: บอร์ดรายงานไว้แล้วก่อนเริ่ม | แตะ ส่งสถานะ ตอนปกติก่อนกดเริ่ม |
| ม่านแสง: "เริ่มไม่ได้ ต้องให้เครื่องอัดทำงานอยู่ก่อน…" หรือ not within 3 s | เครื่องอัดยังไม่เดิน แท็บ สวิตช์: เปิด ปั๊มเปิด แล้ว Cycle req ก่อนเริ่ม เปิดแล้วยังนิ่ง ให้รีเซ็ตระบบ |
| ภารกิจไม่ผ่าน ทั้งที่จอเตือน | จอแสดงอย่างเดียว ไม่ส่ง `gateway/status` หรือชื่อคำเตือนไม่ตรง |
| ตัวอย่าง Modbus ค้าง SIM | ดูช่อง ระบบ ว่าเป็นระบบของเรา เปิดเซิร์ฟเวอร์ Modbus + เพิ่ม IP reTerminal แล้วคัดลอก 5 บรรทัดใหม่ |

<div class="shot"><img src="img/steps/s10/s10-crop-mission-running.webp" alt="แท็บภารกิจของ Scene ระหว่างตรวจ มีเงื่อนไขทีละข้อ" style="max-height:150px"></div>
<div class="credit">ภาพจาก BENTO Scene แท็บภารกิจ ถังน้ำเล็ก</div>

---

## ติดขัด? อาการที่เจอบ่อย (ต่อ)

| อาการ | ลองทำ |
|---|---|
| ค่าในรีจิสเตอร์ไม่ตรงการ์ด 10 เท่า | ช่องนั้นเก็บเป็นสิบเท่า หาร 10 |
| ใส่ 502 แล้วต่อไม่ได้ | Scene ไม่ใช้ 502 ใช้ `PLC_PORT` จากกล่อง 5 บรรทัด (เช่น 5020) |
| กด Emulator ใน Studio แล้วโค้ดของเราหาย | เลือก "แทนที่ด้วย …" ไป โค้ดเดิมอยู่ใน ประวัติ / History เขียนนอกช่วง <code># >>> HMI Studio</code> |
| บอร์ดหลุดตอนส่งคำสั่งใหม่ | หัวข้อคำสั่งของตัวอย่างระดับกลางยังไม่ได้ติ๊กตอนจับคู่ → จับคู่ใหม่ |

<div class="warn">ตัวอย่างส่วนใหญ่ในคาบนี้อ่าน PLC อย่างเดียว (ฟาร์ม machine-control และ tank-pump เขียน coil ได้) ระบบหยุดฉุกเฉินและอินเตอร์ล็อกอยู่ที่ตัวเครื่อง ไม่ย้ายมาเป็นปุ่มบนจอ</div>

<div class="shot"><img src="img/steps/s10/s10-crop-register-table.webp" alt="จอตารางรีจิสเตอร์ของตัวอย่าง modbus-register-browser บน Emulator" style="max-height:140px"></div>
<div class="credit">ภาพจาก Emulator ตัวอย่าง modbus-register-browser</div>

---

## การบ้าน: ดูวิดีโอ 3 เรื่อง แล้วตอบเรื่องละ 1 ข้อ

<div class="hw3">
<!-- video:KRP1hmwmsbI -->
<div class="vid">
<iframe width="208" height="117" src="https://www.youtube.com/embed/KRP1hmwmsbI" title="Machine Safety: Banner Light Curtains Principles of Operations" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>Machine Safety: Banner Light Curtains Principles of Operations</b> ช่อง Banner Engineering ราว 4 นาที <a href="https://www.youtube.com/watch?v=KRP1hmwmsbI" target="_blank" rel="noopener">youtube.com/watch?v=KRP1hmwmsbI</a></p>
<p><b>ดูแล้วตอบ:</b> เมื่อม่านแสงถูกบัง จอของเราต้องบอกอะไร และใครเป็นคนสั่งให้เครื่องกลับมาทำงานได้</p>
</div>
</div>
<!-- /video:KRP1hmwmsbI -->
<!-- video:AWrz6hwF5eE -->
<div class="vid">
<iframe width="208" height="117" src="https://www.youtube.com/embed/AWrz6hwF5eE" title="High-Performance HMI Colors | Palettes and Inspiration" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>High-Performance HMI Colors | Palettes and Inspiration</b> ช่อง RealPars ราว 7 นาที <a href="https://www.youtube.com/watch?v=AWrz6hwF5eE" target="_blank" rel="noopener">youtube.com/watch?v=AWrz6hwF5eE</a></p>
<p><b>ดูแล้วตอบ:</b> สถานะเตือนของเราใช้สี คำ และเสียงตรงกันทุกช่องทางแล้วหรือยัง ตรงไหนยังขัดกัน</p>
</div>
</div>
<!-- /video:AWrz6hwF5eE -->
<!-- video:1JnchSrDH1M -->
<div class="vid">
<iframe width="208" height="117" src="https://www.youtube.com/embed/1JnchSrDH1M" title="Alarm Management Overview" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>Alarm Management Overview</b> ช่อง Yokogawa: Industrial Automation ราว 3 นาที <a href="https://www.youtube.com/watch?v=1JnchSrDH1M" target="_blank" rel="noopener">youtube.com/watch?v=1JnchSrDH1M</a></p>
<p><b>ดูแล้วตอบ:</b> สัญญาณเตือนแต่ละอันบนจอของเรา บอกให้คนหน้างานทำอะไรต่อ ถ้าไม่มีคำตอบ ควรเป็นสัญญาณเตือนไหม</p>
</div>
</div>
<!-- /video:1JnchSrDH1M -->
</div>

<!-- nopic-ok: หน้าการบ้านลิงก์วิดีโอ 3 เรื่อง ภาพคือวิดีโอฝังอยู่แล้ว -->

---

## การบ้าน: ดูวิดีโอ 3 เรื่อง แล้วตอบเรื่องละ 1 ข้อ (ต่อ)

<div class="dt" style="font-size:.66em"><b>Design Thinking: จากปัญหาสู่ต้นแบบ</b> การแก้ในกิจกรรม 4 ต้องมาจากประโยคปัญหาคาบ 9: "แก้ __ เพราะคนหน้างาน __" ภารกิจผ่านแปลว่าจอเตือนทันตามเกณฑ์ของ Scene ถ้ายังช้าไปสำหรับคนหน้างานจริง จดไว้เป็นโจทย์ MVP แล้วเริ่มเติม <code>dt-4-prototype_th.md</code> ข้อ 1 (ผังข้อมูล) ด้วยดินสอ: Scene → reTerminal ตอนนี้มี topic อะไรบ้าง คาบ 11 เราจะเอา Eva Kit และ IoT App ของคาบ 8 เข้ามาในผังนี้</div>

<div class="clip" style="font-size:.66em"><b>คลิปประจำสัปดาห์:</b> ทำคลิปตามโจทย์ในหน้า "คลิปประจำสัปดาห์ที่ 10: คลิปลงมือ" ส่งที่ space.bentoedge.com ก่อนคาบ 11</div>

<!-- nopic-ok: หน้าการบ้านต่อ เป็นข้อความโจทย์ ไม่มีจอให้จับ -->

---

## สรุปท้ายคาบ (5 นาที)

```
s10 | กิจกรรม _/5 | มั่นใจ _/5 | ภารกิจ ____ ผล ____ | 13 ข้อ: PASS _ FAIL _ | ติด: ________ | คาบหน้าจะลอง: ________
```

<div class="cols">
<div>

**วันนี้ได้อะไร**

<div class="anim-in">
<p>ภารกิจตรวจ<b>ชื่อคำเตือน</b>ที่บอร์ดส่ง ภายในเวลา</p>
<p>ภาษาสถานะ: สี จังหวะ คำ เสียง ตรงกันทุกช่องทาง ค่าปกติเป็นสีเทา</p>
<p>PLC ต้องถามทุกครั้ง บางช่องต้องหาร 10 และใช้พอร์ตจากแผงต่อบอร์ด</p>
<p>13 ข้อ: ข้อ 1–9 ตรวจจากโค้ด ข้อ 10–13 ต้องรันจริง</p>
</div>

</div>
<div class="c45">

**คาบหน้า (คาบ 11)**

เอา IoT App ของตัวเองจากคาบ 8 เข้า Scene ตามกติกา prefix/topic client id และพอร์ต Modbus จากแผงต่อบอร์ด จนได้ **ต้นแบบ v0**

<div class="tip">ก่อนคาบหน้า: เปิดโค้ด IoT App คาบ 8 จดทุก topic ที่ใช้</div>

</div>
</div>

<div class="shot"><img src="img/steps/s10/s10-crop-dots-summary.webp" alt="เลข 1 ข้างกล่อง Pass ของการ์ดภารกิจ Chiller door left open เลข 2 ข้างหัวรายงานตรวจ BENTO App ของ E17.py" style="max-height:110px"></div>
<div class="credit">ภาพ: การ์ดภารกิจ fridge_door ของ hmi-pos-scene-basic (ร้านกาแฟ) · รายงานตรวจของ E17.py</div>
<div class="dots">

① `ภารกิจ ____ ผล ____` → เติมจากการ์ดภารกิจ (ภาพ ①)
② `13 ข้อ: PASS _ FAIL _` → นับจากรายงานตรวจ (ภาพ ②)

</div>
