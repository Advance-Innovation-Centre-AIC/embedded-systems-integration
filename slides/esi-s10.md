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

![bg right:44% vertical contain](img/ex/hmi-machine-control-scene-mid.webp)
![bg contain](img/guide/mission_tab_pass.webp)

# คาบ 10 ภารกิจของหน้างาน + ปรับ Smart HMI

## ให้ Scene ตัดสิน แล้วปรับจอให้คนหน้างานใช้ได้จริง

> **แก้จอทีละอย่าง แล้วให้ Scene ตรวจซ้ำทุกครั้ง**

<span class="dev scene">BENTO Scene</span> <span class="dev ret">reTerminal</span> <span class="dev eva">Eva Kit</span> (ความสามารถเพิ่มเติม)

Embedded Systems Integration · คาบ 10 / 15

---

## วันนี้เราจะได้อะไร

| ภาพ | วันนี้ทำอะไร | ใช้จริงที่ไหน |
|---|---|---|
| <img src="img/ex/hmi-machine-control-scene-mid.webp" alt="จอเครื่องอัด PR-1 ของตัวอย่าง hmi-machine-control-scene-mid" style="height:40px;filter:none"> | **โค้ชสาธิต ม่านแสงทำให้เครื่องอัดหยุด** · <code>hmi-machine-control-scene-mid</code> (อ่านใน Emulator เท่านั้น) | ม่านแสงหน้าเครื่องอัดถูกบัง เครื่องต้องหยุดก่อนมือคนถึง |
| <img src="img/course/rt_board_hmi-pos-scene-basic.webp" alt="จอ reTerminal ร้านกาแฟสาขา ตัวอย่าง hmi-pos-scene-basic ที่ลงบอร์ดจริง ป้ายมุมล่างซ้ายเป็น SIM" style="height:40px;filter:none"> | **กิจกรรม 1 ก่อนเริ่ม ลง <code>hmi-pos-scene-basic</code> บน reTerminal** (ไม่มีบอร์ดใช้ Emulator) | ร้านกาแฟดูสถานะร้านบนจอหน้าร้านได้เลย |
| <img src="img/course/s10-pos-door-unchanged.webp" alt="แท็บภารกิจของ Scene ขึ้น ผ่าน ภารกิจประตูตู้แช่เปิดค้าง" style="height:40px;filter:none"> | **กิจกรรม 1 รันตัวอย่างของสายเรา แล้วอ่านผลที่ Scene ตัดสิน** · เช่น <code>hmi-pos-scene-mid</code> (ภารกิจ <code>fridge_door</code>) | ร้านกาแฟรู้ว่าตู้แช่เปิดค้างก่อนนมเสีย |
| <img src="img/course/s10-pos-door-edit.webp" alt="แท็บภารกิจของ Scene ขึ้น Fail เพราะชื่อคำเตือนสะกดผิดหนึ่งตัวอักษร" style="height:40px;filter:none"> | **กิจกรรม 1 ต่อ ทำให้ภารกิจไม่ผ่านด้วยการแก้ชื่อคำเตือน 1 ตัวอักษร** · <code>hmi-pos-scene-basic</code> | ชื่อเตือนผิดตัวเดียว ระบบเฝ้าระวังก็มองไม่เห็นเหตุ |
| <img src="img/guide/bs_modbus.webp" alt="ฟาร์มผักกับแผงรีจิสเตอร์ PLC แท็บค่าวัด" style="height:40px;filter:none"> | **กิจกรรม 2 อ่านค่า PLC ให้ตรงกันสามที่** · <code>modbus-register-browser</code> (อ่านใน Emulator เท่านั้น) | ช่างเทียบตัวเลขบนจอกับตู้ PLC ก่อนเชื่อตัวเลข |
| <img src="img/guide/hmi_check_fixed.webp" alt="รายงานตรวจ BENTO App ตามมาตรฐาน 13 ข้อ" style="height:40px;filter:none"> | **กิจกรรม 3 ตรวจจอตามรายการ 13 ข้อ** | ตรวจจอก่อนส่งมอบให้ลูกค้า |
| <img src="img/guide/ide_first-project_shots_studio-s13.webp" alt="HMI Studio แก้หน้าจอแล้วกด Emulator" style="height:40px;filter:none"> | **กิจกรรม 4 ปรับจอใน HMI Studio** แล้วให้ Scene ตรวจซ้ำ (งานรวมของคาบ) | คนหน้างานอ่านตัวเลขสำคัญได้จากอีกฝั่งห้อง |

<div class="timeline">
<div style="flex:20;background:#546e7a"><b>0:00</b>คลิปเพื่อน<br>สุ่มถามสด</div>
<div style="flex:30;background:#5e35b1"><b>0:20</b>โค้ชสาธิต<br>ม่านแสง + PLC</div>
<div style="flex:45;background:#1e88e5"><b>0:50</b>กิจกรรม 1–2<br>ภารกิจ · Modbus</div>
<div style="flex:10;background:#ff9f1c"><b>1:35</b>พัก</div>
<div style="flex:35;background:#00897b"><b>1:45</b>กิจกรรม 3–4<br>13 ข้อ · Studio</div>
<div style="flex:25;background:#c62828"><b>2:20</b>งานรวม<br>ผ่านทั้งคู่</div>
<div style="flex:15;background:#37474f"><b>2:45</b>สรุป</div>
</div>

<div class="credit">ภาพภารกิจจาก BENTO Scene 0.7.3 · ลงบอร์ด reTerminal ทำเองได้ถ้ามีบอร์ด · ขั้นต่อ Scene จริงบนบอร์ดและต่อ PLC โค้ชสาธิต (สำรอง: Emulator) · ตัวอย่างที่ Eva ไม่มีอ่านใน Emulator เท่านั้น · ใบงาน sessions/s10-scene-missions/README.md</div>

---

## เริ่มตรงไหนดี เลือกประตูที่ถนัด

<div class="trio anim-in">
<figure><img src="img/ex/hmi-machine-control-scene-mid.webp" alt="จอ hmi-machine-control-scene-mid เครื่องอัด PR-1"><figcaption style="font-size:.8em"><b>ลงมือก่อน</b> เปิด <a href="https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid" target="_blank"><code>hmi-machine-control-scene-mid</code></a> กด <b>Open in Python</b> แล้วกด Run on Emulator ได้เลย ยังไม่มี Scene ก็รันได้ (ป้าย SIM) · อ่านใน Emulator เท่านั้น: ตัวอย่างนี้เป็นของ Dev Kit ไม่ขึ้นในช่องค้นหาของ Eva ให้เปิดด้วยลิงก์</figcaption></figure>
<figure><svg viewBox="0 0 480 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" role="img" aria-label="ภาษาสถานะ สี่ระดับ" style="background:#fff;border-radius:8px;border:1px solid #cfd8dc;width:100%;max-height:300px">
<text x="240" y="40" font-size="24" font-weight="700" fill="#263238" text-anchor="middle">ภาษาสถานะ</text>
<rect x="40" y="64" width="150" height="42" rx="21" fill="#2e7d32"/><text x="115" y="93" font-size="20" font-weight="700" fill="#fff" text-anchor="middle">ปกติ</text><text x="210" y="92" font-size="18" fill="#37474f">ติดนิ่ง</text>
<rect x="40" y="120" width="150" height="42" rx="21" fill="#f9a825"/><text x="115" y="149" font-size="20" font-weight="700" fill="#fff" text-anchor="middle">เฝ้าดู</text><text x="210" y="148" font-size="18" fill="#37474f">ติดนิ่ง</text>
<rect x="40" y="176" width="150" height="42" rx="21" fill="#ef6c00"/><text x="115" y="205" font-size="20" font-weight="700" fill="#fff" text-anchor="middle">เตือน</text><text x="210" y="204" font-size="18" fill="#37474f">กะพริบช้า</text>
<rect x="40" y="232" width="150" height="42" rx="21" fill="#c62828"/><text x="115" y="261" font-size="20" font-weight="700" fill="#fff" text-anchor="middle">อันตราย</text><text x="210" y="260" font-size="18" fill="#37474f">กะพริบเร็ว</text>
</svg><figcaption style="font-size:.8em"><b>อ่านหลักก่อน</b> อ่านหน้า "ภาษาสถานะ" หน้าเดียวพอ แล้วค่อยเริ่มกิจกรรม 1</figcaption></figure>
<figure><div style="overflow:hidden;height:200px;border-radius:8px;background:#0d1117"><img src="img/guide/mission_tab_pass.webp" alt="แท็บภารกิจขึ้นผ่านครบทุกข้อ" style="display:block;max-width:none;max-height:none;height:auto;width:1000px;margin:-533px 0 0 -567px;border:0;border-radius:0;object-fit:fill"></div><figcaption style="font-size:.8em"><b>ดูตัวอย่างก่อน</b> ปลายทางของวันนี้: แท็บภารกิจขึ้น <b>ผ่าน</b> กับจอที่คุณปรับเอง</figcaption></figure>
</div>

<div class="tip">ก่อนส่งจอให้ใครช่วยแก้: ชี้ให้ดูได้ว่า 3 บรรทัดที่ทำให้ภารกิจผ่านอยู่ตรงไหน (หน้าโค้ดวันนี้ติดเลข ① ② ③ ไว้ให้แล้ว)</div>

<div class="no">ติดแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย</div>

---

## ทำไมต้องมีกรรมการสองคน

<div class="duo">
<figure><div style="overflow:hidden;height:230px;border-radius:8px;background:#0d1117"><img src="img/guide/mission_tab_pass.webp" alt="แท็บภารกิจของ Scene ขึ้นผ่านครบทุกข้อ" style="display:block;max-width:none;width:1380px;height:auto;max-height:none;margin:-736px 0 0 -782px;border:0;border-radius:0;object-fit:fill;background:none"></div><figcaption><b>กรรมการ 1: ภารกิจ</b> ตอนเครื่องเสีย จอเตือนทันเวลาไหม</figcaption></figure>
<figure><div style="overflow:hidden;height:230px;border-radius:8px;background:#0d1117"><img src="img/guide/hmi_check_first.webp" alt="รายงานตรวจ BENTO App ตามมาตรฐาน ข้อที่ PASS และ FAIL" style="display:block;max-width:none;width:620px;height:auto;max-height:none;margin:-20px 0 0 -10px;border:0;border-radius:0;object-fit:fill;background:none"></div><figcaption><b>กรรมการ 2: มาตรฐาน 13 ข้อ</b> โค้ดไม่ส่งค่าจำลองแทนค่าจริง ไม่ฝังรหัสผ่าน</figcaption></figure>
</div>

<div class="warn">จอที่แสดง<b>ค่าค้างเหมือนค่าปกติ</b> คือปัญหาความปลอดภัยของคนหน้าเครื่อง · ข้อมูลหายต้องขึ้น "ไม่ทราบ" <b>ห้ามขึ้น 0</b></div>

<div class="credit">ภาพจาก BENTO Scene · คู่มือ BENTO Scene บทที่ 5 และตอนที่ 21 ตรวจจอตามมาตรฐาน Smart HMI 13 ข้อ</div>

---

<!-- _class: sec -->

<div class="when">0:20 – 0:50 · โค้ชสาธิต + ลองเล่น</div>

# ปูพื้นก่อนลงมือ: กรรมการตรวจอะไร และจอต้องบอกสถานะอย่างไร

<div class="anim-in">
<table class="prep" style="width:100%;table-layout:fixed;border-collapse:collapse;font-size:.64em;line-height:1.3;color:#fff">
<thead><tr><th style="width:17%">ภาพ</th><th style="width:27%">โค้ชทำ (1 นาที)</th><th style="width:29%">ผู้เรียนลอง (3 นาที)</th><th style="width:27%">ได้อะไร</th></tr></thead>
<tbody>
<tr><td><b>1 ภารกิจตรวจอย่างไร</b></td><td>ชี้กราฟนับเวลา บอกว่าภารกิจดูข้อความที่บอร์ดส่ง ไม่ได้ดูว่าจอสวยไหม</td><td>เลือก <b>ถังน้ำเล็ก</b> กด ×10 กด <b>ถังน้ำเกือบหมด</b> แล้วหาแถว <code>tiny/pump/cmd</code> ในแผงข้อความ</td><td>รู้ว่าภารกิจนับจากข้อความที่บอร์ดส่งทันเวลา จึงแก้ที่การส่ง ไม่ใช่แต่งจอเพิ่ม</td></tr>
<tr><td><b>2 ชื่อคำเตือนที่บอร์ดส่ง</b></td><td>เปิด <code>hmi-machine-control-scene-mid</code> ชี้ <code>send()</code> ที่ใส่ชื่อคำเตือนลงข้อความ</td><td>เปิดแท็บ <b>ภารกิจ</b> กด <b>เริ่ม</b> แล้วอ่านบรรทัด <b>ค่าตอนตัดสิน</b></td><td>รู้ว่าจอเตือนอย่างเดียวไม่พอ ต้องส่งชื่อคำเตือนด้วย และดูค่าตอนตัดสินเมื่อผลไม่ตรงที่คิด</td></tr>
<tr><td><b>3 ภาษาสถานะ</b></td><td>ชี้ภาพสี จังหวะ คำ เสียง ถามห้องว่าคนตาบอดสีอ่านจอนี้ได้ไหม</td><td>เปิด <code>hmi-machine-control-scene-mid</code> ใน Emulator หาคำบอกสถานะทุกคำบนจอ จดว่าแต่ละคำใช้สีอะไร</td><td>ออกแบบจอให้บอกสถานะด้วยคำและจังหวะด้วย ไม่พึ่งสีอย่างเดียว</td></tr>
<tr><td><b>4 รีจิสเตอร์ PLC</b></td><td>ชี้ภาพบอร์ดถาม PLC ทีละครั้ง ได้ 599 หาร 10 เป็น 59.9 % แล้วสาธิตเปิดเซิร์ฟเวอร์ Modbus</td><td>เลือก <b>ฟาร์มผัก</b> เปิดแผงรีจิสเตอร์ PLC แท็บ <b>ค่าวัด</b> อ่านแถว <b>ระดับถัง</b> หาร 10 เทียบกับการ์ด</td><td>อ่านค่าจาก PLC แล้วแปลงเป็นหน่วยจริงได้ ก่อนเชื่อตัวเลขบนจอ</td></tr>
<tr><td><b>5 13 ข้อ + HMI Studio</b></td><td>เปิดรายงานตรวจ 13 ข้อ ชี้ข้อ 1–9 อ่านจากโค้ด ข้อ 10–13 ต้องรันจริง</td><td>เปิด <code>hmi-industry-scene-basic</code> หาบรรทัด <code>PREFIX</code> กับ <code>send()</code> ที่ตอบข้อ 2 และข้อ 6</td><td>รู้ก่อนส่งงานว่าข้อไหนตรวจจากโค้ดได้ ข้อไหนต้องรันจริง และแก้จอใน HMI Studio โดยโค้ดของเรายังอยู่</td></tr>
</tbody></table>
<p style="font-size:.8em;margin-top:.5em">รวมราว 20 นาที · วิดีโอ 3 เรื่อง (ม่านแสง สีของ HMI การจัดการสัญญาณเตือน) ดูเป็นการบ้าน</p>
</div>

---

## Scene ตรวจภารกิจอย่างไร: นับเวลาจากเงื่อนไข

<div class="fig">
<svg viewBox="0 0 1100 360" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:400px" role="img" aria-label="Scene ตรวจภารกิจถังน้ำเล็ก: ระดับลงถึง 20 เปอร์เซ็นต์ เริ่มนับ 30 วินาที บอร์ดสั่งเปิดปั๊มทัน ข้อ 1 ผ่าน ระดับถึง 80 เริ่มนับ 10 วินาที บอร์ดสั่งปิดทัน ข้อ 2 ผ่าน และน้ำไม่ถึง 100">
<rect x="60" y="10" width="720" height="320" rx="10" fill="#f7f9fb" stroke="#cfd8dc"/>
<path d="M80 60 H760" stroke="#c62828" stroke-width="2" stroke-dasharray="8 6"/><text x="754" y="54" font-size="15" fill="#c62828" text-anchor="end" font-weight="700">100 % ห้ามถึง</text>
<path d="M80 112 H760" stroke="#ef6c00" stroke-width="2" stroke-dasharray="8 6"/><text x="754" y="106" font-size="15" fill="#ef6c00" text-anchor="end" font-weight="700">80 %</text>
<path d="M80 268 H760" stroke="#1565c0" stroke-width="2" stroke-dasharray="8 6"/><text x="754" y="262" font-size="15" fill="#1565c0" text-anchor="end" font-weight="700">20 %</text>
<text x="72" y="34" font-size="15" fill="#546e7a">ระดับน้ำ tiny/tank</text>
<polyline points="80,184.8 200,268.0 230,283.6 300,286.2 330,273.2 580,112.0 610,101.6 640,104.2 760,122.4" fill="none" stroke="#1e88e5" stroke-width="4"/>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.168;0.178;0.980;0.990;1"/><rect x="200" y="40" width="100" height="270" fill="#1565c0" fill-opacity=".08"/><text x="250.0" y="300" font-size="14" fill="#1565c0" text-anchor="middle" font-weight="700">นับ 30 วิ</text></g>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.699;0.709;0.980;0.990;1"/><rect x="580" y="40" width="60" height="270" fill="#ef6c00" fill-opacity=".08"/><text x="610.0" y="300" font-size="14" fill="#ef6c00" text-anchor="middle" font-weight="700">นับ 10 วิ</text></g>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.307;0.317;0.980;0.990;1"/><path d="M300 272 V226" stroke="#2e7d32" stroke-width="3"/><rect x="238" y="194" width="124" height="30" rx="6" fill="#e8f5e9" stroke="#2e7d32" stroke-width="2"/><text x="300" y="215" font-size="14" font-family="monospace" fill="#1b5e20" text-anchor="middle">{"on":1}</text></g>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.782;0.792;0.980;0.990;1"/><path d="M640 90 V44" stroke="#2e7d32" stroke-width="3"/><rect x="578" y="12" width="124" height="30" rx="6" fill="#e8f5e9" stroke="#2e7d32" stroke-width="2"/><text x="640" y="33" font-size="14" font-family="monospace" fill="#1b5e20" text-anchor="middle">{"on":0}</text></g>
<text x="300" y="352" font-size="14" fill="#2e7d32" text-anchor="middle">บอร์ดส่ง tiny/pump/cmd</text>
<g><animateMotion dur="12s" repeatCount="indefinite" path="M0 0 H680" keyPoints="0;1;1" keyTimes="0;0.95;1" calcMode="linear"/><path d="M80 14 V326" stroke="#124e78" stroke-width="2" stroke-dasharray="5 5"/></g>
<rect x="800" y="10" width="290" height="320" rx="12" fill="#1c232c"/>
<text x="816" y="40" font-size="16" font-weight="700" fill="#e6edf3">แท็บ ภารกิจ · กำลังตรวจ</text>
<text x="816" y="86" font-size="15" fill="#e6edf3">ข้อ 1 เปิดปั๊มใน 30 วิ</text>
<g opacity="1"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="1;1;0;0" keyTimes="0;0.168;0.178;1"/><rect x="816" y="96" width="120" height="28" rx="14" fill="#37474f" stroke="#b0bec5"/><text x="876" y="115" font-size="14" fill="#b0bec5" text-anchor="middle" font-weight="700">รอเงื่อนไข</text></g>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.168;0.178;0.307;0.317;1"/><rect x="816" y="96" width="120" height="28" rx="14" fill="#4e342e" stroke="#ffb74d"/><text x="876" y="115" font-size="14" fill="#ffb74d" text-anchor="middle" font-weight="700">กำลังนับ</text></g>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.307;0.317;0.980;0.990;1"/><rect x="816" y="96" width="120" height="28" rx="14" fill="#1b5e20" stroke="#a5d6a7"/><text x="876" y="115" font-size="14" fill="#a5d6a7" text-anchor="middle" font-weight="700">ผ่าน</text></g>
<text x="816" y="156" font-size="15" fill="#e6edf3">ข้อ 2 ปิดปั๊มใน 10 วิ</text>
<g opacity="1"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="1;1;0;0" keyTimes="0;0.699;0.709;1"/><rect x="816" y="166" width="120" height="28" rx="14" fill="#37474f" stroke="#b0bec5"/><text x="876" y="185" font-size="14" fill="#b0bec5" text-anchor="middle" font-weight="700">รอเงื่อนไข</text></g>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.699;0.709;0.782;0.792;1"/><rect x="816" y="166" width="120" height="28" rx="14" fill="#4e342e" stroke="#ffb74d"/><text x="876" y="185" font-size="14" fill="#ffb74d" text-anchor="middle" font-weight="700">กำลังนับ</text></g>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.782;0.792;0.980;0.990;1"/><rect x="816" y="166" width="120" height="28" rx="14" fill="#1b5e20" stroke="#a5d6a7"/><text x="876" y="185" font-size="14" fill="#a5d6a7" text-anchor="middle" font-weight="700">ผ่าน</text></g>
<text x="816" y="226" font-size="15" fill="#e6edf3">ข้อ 3 ห้ามถึง 100 %</text>
<g opacity="1"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="1;1;0;0" keyTimes="0;0.950;0.960;1"/><rect x="816" y="236" width="120" height="28" rx="14" fill="#263238" stroke="#90caf9"/><text x="876" y="255" font-size="14" fill="#90caf9" text-anchor="middle" font-weight="700">เฝ้าดู</text></g>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.950;0.960;0.980;0.990;1"/><rect x="816" y="236" width="120" height="28" rx="14" fill="#1b5e20" stroke="#a5d6a7"/><text x="876" y="255" font-size="14" fill="#a5d6a7" text-anchor="middle" font-weight="700">ผ่าน</text></g>
<g opacity="0"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.950;0.960;0.980;0.990;1"/><rect x="816" y="276" width="258" height="38" rx="8" fill="#1b5e20"/><text x="945" y="301" font-size="17" font-weight="700" fill="#fff" text-anchor="middle">ผ่าน ครบทุกข้อ</text></g>
</svg>
</div>

ภารกิจไม่ได้ดูว่าจอสวยไหม ดูว่า**ข้อความที่บอร์ดส่ง**มาทันเวลาหลังเงื่อนไขเป็นจริงหรือเปล่า

---

## ลองเล่น: ตรวจภารกิจด้วยมือ ยังไม่ต้องมีบอร์ด

<div class="play">
<div>
<div class="shot tall"><img src="img/guide/bs_mission.webp" alt="ถังน้ำเล็กตอนเหตุถังน้ำเกือบหมดกำลังเกิด การ์ดถังเป็นสีแดง" style="max-height:420px"></div>
<div class="credit">ภาพจาก BENTO Scene · คู่มือ BENTO Scene บทที่ 5 "ลองทำ 3 นาที"</div>
</div>
<div>
<p><b>ก่อนเริ่ม</b> เปิดโปรแกรม BENTO Scene</p>
<ol class="steps">
<li><span>กด <b>เปลี่ยนระบบ</b> แล้วเลือก <b>ถังน้ำเล็ก</b><br>เปิดสวิตช์ <b>แผงช่าง</b><br>กด ×10</span></li>
<li><span>กด <b>ถังน้ำเกือบหมด</b><br>เริ่มจับเวลา 30 วินาที</span></li>
<li><span>ดูการ์ดปั๊ม และหาแถว <code>tiny/pump/cmd</code> ในแผงข้อความ</span></li>
<li><span>ครบ 30 วินาที กด <b>รีเซ็ตระบบ</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ไม่มีแถว <code>tiny/pump/cmd</code> เลย การ์ดปั๊มยังเขียน "หยุด รอคำสั่งจากบอร์ด" แปลว่าข้อ 1 <b>ไม่ผ่าน</b> ซึ่งถูกต้องเมื่อยังไม่มี BENTO App</div>
<div class="tip">ตรวจภารกิจที่ ×10 ได้ (ราว 1–2 นาที) แต่บอร์ดต้องสั่งปิดทันทีที่ถึง 80 % เพราะที่ ×10 น้ำจาก 80 ถึง 100 % ใช้แค่ราว 7 วินาที</div>
</div>
</div>

---

## ภารกิจระดับกลางตรวจ "ชื่อคำเตือน" ที่บอร์ดส่ง

<div class="fig"><img src="img/guide/gateway_status_th.svg" alt="บอร์ดตัดสินเอง แล้วรายงานทาง gateway/status Scene รับรายงาน ภารกิจอ่านชื่อคำเตือน" style="max-height:200px;background:#fff;width:100%;object-fit:contain"></div>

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
</div>
</div>
</div>

<div class="credit">คู่มือ BENTO Scene "บอร์ดตัดสิน แล้วรายงานทาง gateway/status" · send() (อ่านใน Emulator เท่านั้น) ใน <a href="https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid" target="_blank">hmi-machine-control-scene-mid</a></div>

---

## ลองเล่น: ให้ Scene ตรวจให้ แล้วอ่าน "ค่าตอนตัดสิน"

<div class="play">
<div>
<div class="shot"><img src="img/course/s09-speed.webp" alt="แท็บภารกิจของ Scene 0.6.7 ขึ้นว่า ภารกิจของระบบนี้เขียนสำหรับ ×10 ตอนนี้ระบบเดินที่ ×1 พร้อมปุ่ม ใช้ ×10 และปุ่มเริ่ม" style="max-height:170px"></div>
<div style="overflow:hidden;width:584px;height:214px;border-radius:10px;border:1px solid #cfd8dc;margin-top:10px"><img src="img/guide/mission_tab_pass.webp" alt="แท็บภารกิจผ่านครบทุกข้อใน 1 นาที 0 วินาที" style="display:block;max-width:none;width:1380px;margin:-736px 0 0 -782px;filter:none"></div>
<div class="credit">บน: Scene 0.6.7 ถังน้ำเล็กที่เดิน ×1 ขณะภารกิจเขียนสำหรับ ×10 (① แท็บภารกิจและปุ่ม ใช้ ×N ② เริ่ม) · ล่าง: ภารกิจผ่าน (ขยายจากแท็บภารกิจ)</div>
</div>
<div>
<ol class="steps">
<li><span>เปิดแผงเหตุขัดข้อง แล้วกดแท็บ <b>ภารกิจ</b><br>ถ้าแท็บขึ้นว่า "ภารกิจของระบบนี้เขียนสำหรับ ×N …" กดปุ่ม <b>ใช้ ×N</b> ก่อน</span></li>
<li><span>กด <b>เริ่ม</b> หัวแท็บขึ้น "กำลังตรวจ" (ระหว่างตรวจเปลี่ยนความเร็วไม่ได้ จึงต้องตั้งก่อน)</span></li>
<li><span>ดูแต่ละข้อ: รอเงื่อนไข → กำลังนับ → ผ่าน หรือ ไม่ผ่าน</span></li>
<li><span>อ่านบรรทัด <b>ค่าตอนตัดสิน</b> ถ้าผลต่างจากที่คิด</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ระหว่างตรวจ ปุ่มความเร็วกดไม่ได้ · กดรีเซ็ตกลางทาง ผลเป็น <b>ยังตัดสินไม่ได้</b> (ไม่ใช่ ไม่ผ่าน) กด <b>ตรวจอีกครั้ง</b></div>
</div>
</div>

---

## ภาษาสถานะ: สถานะเดียว สี จังหวะ คำ และเสียงตรงกันทุกช่องทาง

<div class="fig">
<svg viewBox="0 0 1100 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:370px" role="img" aria-label="ภาษาสถานะสี่ระดับ ปกติ เฝ้าดู เตือน อันตราย แต่ละระดับมีสี จังหวะไฟ คำ และเสียงของตัวเอง">
<text x="20" y="76" font-size="17" font-weight="700" fill="#455a64">สี + คำ</text>
<text x="20" y="166" font-size="17" font-weight="700" fill="#455a64">จังหวะไฟ</text>
<text x="20" y="256" font-size="17" font-weight="700" fill="#455a64">เสียง</text>
<rect x="140" y="20" width="220" height="290" rx="14" fill="#e8f5e9" stroke="#2e7d32" stroke-width="3"/>
<rect x="160" y="46" width="180" height="48" rx="24" fill="#2e7d32"/><text x="250" y="78" font-size="24" font-weight="700" fill="#fff" text-anchor="middle">ปกติ</text>
<circle cx="200" cy="160" r="24" fill="#2e7d32"/>
<text x="236" y="166" font-size="17" fill="#37474f">ติดนิ่ง</text>
<text x="250" y="246" font-size="15" fill="#37474f" text-anchor="middle">ดัง good ตอนกลับมาปกติ</text>
<rect x="380" y="20" width="220" height="290" rx="14" fill="#fff8e1" stroke="#f9a825" stroke-width="3"/>
<rect x="400" y="46" width="180" height="48" rx="24" fill="#f9a825"/><text x="490" y="78" font-size="24" font-weight="700" fill="#fff" text-anchor="middle">เฝ้าดู</text>
<circle cx="440" cy="160" r="24" fill="#f9a825"/>
<text x="476" y="166" font-size="17" fill="#37474f">ติดนิ่ง</text>
<text x="490" y="246" font-size="15" fill="#37474f" text-anchor="middle">เงียบ</text>
<rect x="620" y="20" width="220" height="290" rx="14" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/>
<rect x="640" y="46" width="180" height="48" rx="24" fill="#ef6c00"/><text x="730" y="78" font-size="24" font-weight="700" fill="#fff" text-anchor="middle">เตือน</text>
<g><animate attributeName="opacity" dur="1.6s" repeatCount="indefinite" values="1;1;0.12;0.12" keyTimes="0;0.5;0.55;1"/><circle cx="680" cy="160" r="24" fill="#ef6c00"/></g>
<text x="716" y="166" font-size="17" fill="#37474f">กะพริบช้า</text>
<text x="730" y="246" font-size="15" fill="#37474f" text-anchor="middle">ดังครั้งเดียวตอนแย่ลง</text>
<rect x="860" y="20" width="220" height="290" rx="14" fill="#ffebee" stroke="#c62828" stroke-width="3"/>
<rect x="880" y="46" width="180" height="48" rx="24" fill="#c62828"/><text x="970" y="78" font-size="24" font-weight="700" fill="#fff" text-anchor="middle">อันตราย</text>
<g><animate attributeName="opacity" dur="0.6s" repeatCount="indefinite" values="1;1;0.12;0.12" keyTimes="0;0.5;0.55;1"/><circle cx="920" cy="160" r="24" fill="#c62828"/></g>
<text x="956" y="166" font-size="17" fill="#37474f">กะพริบเร็ว</text>
<text x="970" y="246" font-size="15" fill="#37474f" text-anchor="middle">ดังซ้ำไม่ถี่กว่าทุก 10 วิ</text>
<text x="970" y="272" font-size="14" fill="#c62828" text-anchor="middle">กดรับทราบให้เงียบได้</text>
<text x="970" y="294" font-size="14" fill="#c62828" text-anchor="middle">แต่ไฟยังอยู่จนต้นเหตุหาย</text>
</svg>
</div>

ยิ่งรุนแรงยิ่งเร่ง ไม่พึ่งสีอย่างเดียว คนตาบอดสีอ่านจังหวะกับคำได้ · เตือนถี่เกินไป คนจะเลิกฟัง

---

## ลองเล่น: หาภาษาสถานะบนจอตัวอย่างระดับกลาง

<div class="play">
<div>
<div class="shot"><img src="img/ex/hmi-machine-control-scene-mid.webp" alt="จอเครื่องอัด PR-1 มีคำบอกสถานะ ปกติ กำลังอัด แผนที่ไม่ตรง และปุ่มเตือน"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid" target="_blank">hmi-machine-control-scene-mid</a> ยังไม่ต่อ Scene</div>
</div>
<div>
<p><b>ก่อนเริ่ม</b> BENTO IDE เลือกบอร์ด <b>BENTO RPi (reTerminal)</b> อยู่ (ที่ <b>Welcome</b> ตามคาบ 8) · ต้องเปิดตัวอย่างจากลิงก์หรือกด <b>Open in Python</b> เสมอ ถ้าวางโค้ดลงช่องแก้โค้ดตรง ๆ แล้วกด Run on Emulator จะขึ้น <code>KeyError: picture 'mci_d0'</code></p>
<ol class="steps">
<li><span>เปิดลิงก์ <a href="https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid" target="_blank"><code>hmi-machine-control-scene-mid</code></a> (อ่านใน Emulator เท่านั้น: ตัวนี้เป็นของ Dev Kit ไม่ขึ้นในช่องค้นหาของ Eva เปิดด้วยลิงก์นี้เลย)<br>กด <b>Open in Python</b><br>กด <b>Run on Emulator</b></span></li>
<li><span>หาคำบอกสถานะบนจอทุกคำ (มุมบน การ์ดน้ำมัน การ์ด PLC ปุ่มแถวล่าง) จดว่าแต่ละคำใช้สีอะไร</span></li>
<li><span>ถ้าคนตาบอดสีดูจอนี้ ยังอ่านสถานะออกไหม</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ทุกสถานะมีคำกำกับ เช่น <b>ปกติ</b> สีเขียว <b>SIM  Set SCENE_IP first</b> สีเหลือง <b>แผนที่ไม่ตรง (another map)</b> สีส้ม กิจกรรม 4 เราจะใช้หลักนี้ปรับจอของเราเอง</div>
</div>
</div>

---

## PLC ไม่ส่งค่ามาเอง บอร์ดต้องถามทุกครั้ง

<div class="duo">
<figure><img src="img/guide/fnd_modbus_th.svg" alt="บอร์ดถาม PLC ใน Scene Unit 1 FC4 ที่อยู่ 3 ได้คำตอบ 599" style="background:#fff;max-height:280px"><figcaption>คำขอหนึ่งครั้ง คำตอบหนึ่งครั้ง · 599 ÷ 10 = 59.9 %</figcaption></figure>
<figure><img src="img/guide/fnd_registers_th.svg" alt="แผนที่รีจิสเตอร์สี่ชนิดของ PLC ในฟาร์มผัก" style="background:#fff;max-height:280px"><figcaption>รีจิสเตอร์ 4 ชนิด ที่อยู่เริ่มจาก 0 · Coil 1 กับ Holding 1 เป็นคนละช่อง</figcaption></figure>
</div>

<div class="warn">Modbus TCP ไม่มีการล็อกอินในตัว ใครเข้าถึงพอร์ตได้ก็สั่งได้ ตัวอย่างส่วนใหญ่ในคาบนี้อ่านอย่างเดียว ส่วน <code>hmi-farm-scene-mid</code> (บรรทัด 542) <code>hmi-machine-control-scene-mid</code> (บรรทัด 762 และ 784 สั่ง coil 0 ปั๊ม HPU) และ <code>modbus-tank-pump</code> (บรรทัด 223 และ 225) เขียนได้เมื่อเปิดช่วงที่เขียนได้ ระบบหยุดฉุกเฉินอยู่ที่ตัวเครื่องเสมอ</div>

<div class="credit">คู่มือ BENTO Scene พื้นฐานที่ 4 (PLC และ Modbus TCP) และ 5 (รีจิสเตอร์สี่ชนิด)</div>

---

## ลองเล่น: เปิดแผงรีจิสเตอร์ PLC ของฟาร์มผัก

<div class="play" style="grid-template-columns:.8fr 1.2fr">
<div>
<div style="overflow:hidden;width:338px;height:440px;border-radius:10px;border:1px solid #cfd8dc;margin:0 auto"><img src="img/guide/bs_modbus.webp" alt="แผงรีจิสเตอร์ PLC แท็บค่าวัด ระดับถัง 599 ความหมาย 59.9 เปอร์เซ็นต์" style="display:block;max-width:none;width:1440px;margin:-154px 0 0 -1087px;filter:none"></div>
<div class="credit">ภาพจาก BENTO Scene (ขยายจากแผงรีจิสเตอร์) · เลขพอร์ตในภาพเป็นของเครื่องที่ถ่าย</div>
</div>
<div>
<ol class="steps">
<li><span>กด <b>เปลี่ยนระบบ</b> แล้วเลือก <b>ฟาร์มผัก</b><br>ดูจุดข้างคำว่า PLC ต้องเป็นสีเขียว (แผงรีจิสเตอร์ขึ้น "ระบบนี้ไม่มี PLC หรือยังไม่ได้เปิดเซิร์ฟเวอร์ Modbus" = ทำหน้าถัดไปข้อ 1–3 ก่อน)</span></li>
<li><span>เปิดสวิตช์ <b>แผงช่าง</b> แล้วหาแผงรีจิสเตอร์ PLC<br>กดแท็บ <b>ค่าวัด</b> (Input, FC4)</span></li>
<li><span>อ่านแถว <b>ระดับถัง</b> ชี้เมาส์ที่ชื่อเพื่อดูชื่อเดิม</span></li>
<li><span>หาร 10 แล้วเทียบกับการ์ด <b>ถังน้ำ T-101</b> บนภาพ</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ในภาพ ระดับถัง = <b>599</b> คอลัมน์ความหมายเขียน 59.9 % ตรงกับการ์ดถัง · การ์ด <b>บอร์ดอ่าน PLC</b> ยังเป็น 0 ครั้ง เพราะยังไม่มีบอร์ดถาม</div>
</div>
</div>

---

## เปิดเซิร์ฟเวอร์ Modbus ให้ reTerminal (1/2): เลือกระบบ แล้วเปิดสวิตช์

<div class="play" style="grid-template-columns:1.9fr 1fr">
<div>
<div class="shot"><img src="img/course/s09-modbus-on.webp" alt="บน ปุ่มตั้งค่ามุมขวาบน ล่าง หน้าตั้งค่า การเชื่อมต่อ ความปลอดภัย ช่องระบบเปิดรายการอยู่ ช่องยังขึ้นสายการผลิตบรรจุขวด PET ทั้งที่เปิดส่วนเครื่องจักรโรงงานอยู่ และแถวสวิตช์เปิดเซิร์ฟเวอร์ Modbus ของระบบนี้ที่ยังปิด" style="max-height:380px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 ที่แชร์แล้ว เปิดระบบส่วนเครื่องจักรโรงงานอยู่ · บน: ปุ่มมุมขวาบนของหน้าต่าง · ล่าง: สวิตช์ก่อนเปิด · เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<ol class="steps">
<li><span>กด <b>ตั้งค่า</b> มุมขวาบน แล้วเลือก <b>การเชื่อมต่อ</b> › <b style="white-space:nowrap">ความปลอดภัย</b><br>เลื่อนลงถึง <b>การเข้าถึง Modbus</b></span></li>
<li><span>ช่อง <b>ระบบ</b> เลือกระบบของเรา (ช่องนี้ไม่เปลี่ยนตามระบบที่เปิดอยู่ ต้องเลือกเอง ในภาพช่องยังค้างที่สายบรรจุขวด PET)</span></li>
<li><span>เปิดสวิตช์ <b>เปิดเซิร์ฟเวอร์ Modbus ของระบบนี้</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ระบบเริ่มใหม่ <b>เวลาในระบบ</b> กลับไปที่ 08:00 · จะให้ reTerminal อ่าน PLC ทำต่อหน้าถัดไป</div>
</div>
</div>

<div class="tip"><b>ขั้นของบอร์ด</b> หน้านี้ทำที่ Scene อย่างเดียว ทำได้ทุกคน · ส่วนที่ให้ reTerminal ถาม PLC โค้ชสาธิต · <b>ไม่มีบอร์ด</b> อ่านใน Emulator เท่านั้น: ตัวอย่างขึ้นป้าย SIM (ค่าจำลอง) ใช้อ่านโค้ดและหน้าจอได้</div>

<div class="tip">Scene ที่แชร์แบบเฉพาะที่จับคู่<b>ปิดเซิร์ฟเวอร์ Modbus ไว้</b>จนกว่าเจ้าของจะเปิด · <code>modbus</code> มีบนทุกบอร์ด (ผู้ถามอย่างเดียว) คอร์สนี้ให้ reTerminal ถาม PLC</div>

---

## เปิดเซิร์ฟเวอร์ Modbus ให้ reTerminal (2/2): เพิ่ม IP ของ reTerminal

<div class="play" style="grid-template-columns:1.7fr 1fr">
<div>
<div class="shot"><img src="img/course/s09-modbus-ip.webp" alt="บนซ้าย รายการเครื่องที่เชื่อมต่อได้มี IP ที่ถูกปิดไว้กับปุ่มลบ และช่องเพิ่มที่อยู่กับปุ่มเพิ่ม บนขวา ปุ่มปิดหน้าตั้งค่า ล่างซ้าย หน้าต่างยืนยันว่าเป็นเจ้าของ ช่องรหัสลับของเจ้าของ ปุ่มยืนยันและยกเลิก ล่างขวา แผงต่อบอร์ดมีช่อง Modbus TCP และ Unit ID และไอคอนคัดลอกของกล่อง 5 บรรทัด" style="max-height:430px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 ระบบส่วนเครื่องจักรโรงงาน · บนซ้าย: หลังกดยืนยัน · ล่างซ้าย: หน้าต่างที่ขึ้นหลังกดเพิ่ม · ล่างขวา: แผงต่อบอร์ดหลังกด ✕ · IP ในภาพถูกปิดไว้ · พอร์ตในภาพ (5020) เป็นของเครื่องที่ถ่าย ของคุณอาจต่างไป · เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 3">
<li><span>ช่อง <b>เพิ่มที่อยู่</b> ใส่ IP ของ reTerminal › กด <b>เพิ่ม</b></span></li>
<li><span>หน้าต่าง <b>ยืนยันว่าเป็นเจ้าของ</b> ใส่ <b>รหัสลับของเจ้าของ</b> (ที่ตั้งตอนแชร์ Scene) › กด <b>ยืนยัน</b> (ยืนยันแล้วใช้ได้ 5 นาที)</span></li>
<li><span>รายการ <b>เครื่องที่เชื่อมต่อได้</b> ขึ้น IP นั้นพร้อมปุ่ม <b>ลบ</b></span></li>
<li><span>กด ✕</span></li>
<li><span>ที่แผง <b>ต่อบอร์ด</b> ดูว่ามีช่อง <b>Modbus TCP</b> และ <b>Unit ID</b> แล้ว<br>กดไอคอน <b>คัดลอก</b> ของกล่อง 5 บรรทัดใหม่ (ก่อนเปิดเป็น <code>PLC_PORT = 0</code>) กล่องโดนตัดก็ยังคัดลอกครบ 5 บรรทัด</span></li>
</ol>
</div>
</div>

<div class="tip"><b>ไม่มีบอร์ด</b> ข้ามหน้านี้ได้ (IP ที่เพิ่มเป็นของ reTerminal ที่โค้ชใช้สาธิต) แล้วอ่านใน Emulator เท่านั้น ตัวอย่างขึ้นป้าย SIM</div>

<div class="tip">ลืมเพิ่ม IP: Scene ปฏิเสธ แล้วขึ้นการ์ดพร้อมปุ่ม <b>อนุญาตที่อยู่นี้</b> · พอร์ตคือเลขในช่อง Modbus TCP (เท่ากับ <code>PLC_PORT</code> ในกล่อง) ไม่ใช่ 502</div>

---

## มาตรฐาน 13 ข้อ: ข้อ 1–9 อ่านจากโค้ด ข้อ 10–13 ต้องรันจริง

<div class="cols">
<div class="c55">
<div style="overflow:hidden;width:567px;height:287px;border-radius:10px;border:1px solid #cfd8dc"><img src="img/guide/hmi_check_fixed.webp" alt="รายงานตรวจ ข้อ 1 ถึง 5 PASS และ FAIL" style="display:block;max-width:none;width:594px;margin:-28px 0 0 -14px;filter:none"></div>
<div style="overflow:hidden;width:567px;height:126px;border-radius:10px;border:1px solid #cfd8dc;margin-top:8px"><img src="img/guide/hmi_check_fixed.webp" alt="รายงานตรวจ ข้อ 9 PASS ข้อ 10 ถึง 13 ตรวจตอนรัน" style="display:block;max-width:none;width:594px;margin:-644px 0 0 -14px;filter:none"></div>
<div class="credit">ภาพจาก BENTO Scene · ไฟล์ › ตรวจ BENTO App ตามมาตรฐาน… (ขยายจากรายงานจริง)</div>
</div>
<div>
<div class="anim-in">
<p style="font-size:.78em"><b style="color:#2e7d32">PASS</b> · <b style="color:#c62828">FAIL</b> · N/A อ่านจากโค้ด แต่ละข้อที่ FAIL บอกเลขบรรทัดให้</p>
<p style="font-size:.78em"><b>ตรวจตอนรัน</b> แปลว่าโค้ดไม่พอ ต้องรันบนบอร์ดจริง แล้วเก็บหลักฐานเอง</p>
<p style="font-size:.78em">ข้อ 10 ชื่อขึ้นในรายการบอร์ด · 11 ค่าบนจอเปลี่ยนตาม Scene · 12 ทุกคำสั่งได้คำตอบ · 13 เกิดเหตุแล้วเตือนตามคาด</p>
</div>
<div class="warn"><b>ตรวจตอนรัน</b> ยังไม่ใช่ <b>ผ่าน</b> โปรแกรมที่ผ่านข้อ 1–9 ครบ ยังส่งมอบไม่ได้จนกว่าจะรันจริงและผ่านภารกิจ</div>
</div>
</div>

---

## หัวใจของโค้ด: บรรทัดไหนทำให้ข้อไหนผ่าน

<div class="cols">
<div>

```python
# hmi-industry-scene-basic (ตัดบางบรรทัด) เลขท้ายคือเลขบรรทัดจริง
PLC_HOST = SCENE_IP          # 4   ข้อ 1: บรรทัด Connect ครบ 5 (บรรทัด 1-5)
PREFIX = "industry/"         # 6   ① ข้อ 2: ทุกหัวข้อขึ้นต้นด้วย PREFIX
T_LINE = PREFIX + "line/status"   # 89

mqtt.subscribe(T_LINE)       # 293
listen()                     # 294 ② ข้อ 4: อ่านก่อน subscribe ถัดไป

def send():                  # 529
    if not L["live"]:        # 530 ③ ข้อ 6: ไม่ส่งค่าจำลองไป Scene
        show(note_lbl, "note", "จำลองอยู่ ไม่ส่งค่าจำลองให้ Scene")  # 531
        return
```

</div>
<div class="c40">
<div class="anim-in">
<p>① topic ที่ต่อสตริงหลายชั้นจนอ่านจากโค้ดไม่ได้ ข้อ 2 จะ FAIL ใช้ <code>PREFIX + "&lt;หัวข้อ&gt;"</code> ตรง ๆ</p>
<p>② ช่องรับข้อความมีช่องเดียว อ่านก่อน subscribe ตัวถัดไป</p>
<p>③ ข้อ 5: ป้ายเริ่มต้นต้องมีทั้ง "ยังไม่มีข้อมูล / No data yet" (ตัวอย่างนี้บรรทัด 719)</p>
</div>
</div>
</div>

<div class="credit"><a href="https://ide.bentoedge.com/?example=hmi-industry-scene-basic" target="_blank">hmi-industry-scene-basic</a> (อ่านใน Emulator เท่านั้น: ไม่ขึ้นในช่องค้นหาของ Eva เปิดด้วยลิงก์) · คู่มือฯ ตอนที่ 21 ขั้น 21.13 และ 21.25</div>

---

## HMI Studio: แก้หน้าจอด้วยการคลิก โค้ดของเรายังอยู่

<div class="anim-in" style="display:grid;grid-template-columns:repeat(4,1fr);gap:12px">
<figure style="margin:0"><img src="img/guide/ide_first-project_shots_studio-s1.webp" alt="HMI Studio หน้าต่างเริ่มจากแม่แบบ" style="filter:none;border-radius:8px;width:100%;height:150px;object-fit:cover;object-position:0 0"><figcaption>ปุ่ม <b>BENTO HMI Studio</b> เริ่มจากแม่แบบ · ตัวอย่างใช้ <b>Open in HMI Studio</b></figcaption></figure>
<figure style="margin:0"><img src="img/guide/ide_first-project_shots_studio-s3.webp" alt="วางวงโค้งบนจอ" style="filter:none;border-radius:8px;width:100%;height:150px;object-fit:cover;object-position:40% 40%"><figcaption>วางวิดเจ็ต ปรับขนาด สีตามโทเคน</figcaption></figure>
<figure style="margin:0"><img src="img/guide/ide_first-project_shots_studio-s7.webp" alt="เหตุการณ์ของปุ่ม เมื่อแตะเรียกฟังก์ชันของเรา" style="filter:none;border-radius:8px;width:100%;height:150px;object-fit:cover;object-position:100% 30%"><figcaption>เหตุการณ์ "เมื่อแตะ → เรียกฟังก์ชันของฉัน"</figcaption></figure>
<figure style="margin:0"><img src="img/guide/ide_first-project_shots_studio-s13.webp" alt="แก้หน้าจอแล้วกด Emulator จอใน Emulator เปลี่ยนตาม" style="filter:none;border-radius:8px;width:100%;height:150px;object-fit:cover;object-position:100% 40%"><figcaption>กด <b>Emulator</b> ใน Studio จอเปลี่ยน โค้ดของเรายังอยู่</figcaption></figure>
</div>

<div class="cols">
<div>

```python
PREFIX = "..."      # บรรทัดที่วางจาก Scene อยู่ครบ
# >>> HMI Studio: edits start
...   # สิ่งที่แก้ใน Studio: Studio เขียนส่วนนี้ใหม่ทุกครั้ง
# <<< HMI Studio: edits end

def tapped():   # ของเรา: MQTT Modbus กฎ อยู่นอกบรรทัดเครื่องหมาย
    ...
```

</div>
<div class="c40">
<div class="tip"><b>Save project</b> เก็บเป็น <code>.zip</code> ไว้ใช้คาบ 11 · ภาษาไทยใช้ตัวอักษร 20 px ขึ้นไป</div>
</div>
</div>

<div class="credit">ภาพจาก BENTO IDE · คู่มือฯ ส่วนที่ 2 "โปรเจกต์แรกด้วย HMI Studio" ขั้น s1 s3 s7 s13</div>

---

<!-- _class: sec -->

<div class="when">0:50 – 2:45 · ลงมือ กิจกรรม 1 → 4 → งานรวม</div>

# กิจกรรมของวันนี้

<div class="lead">ภารกิจไม่ผ่านรอบแรกเป็นเรื่องปกติ อ่าน "ค่าตอนตัดสิน" ก่อน แล้วแก้ทีละจุด จะรู้ต้นเหตุเร็วกว่าการเดา</div>

<div class="flow"><b>กิจกรรม 1<br>รันภารกิจแรก<br>+ ลองพัง</b><i>→</i><b>กิจกรรม 2<br>อ่านค่า PLC</b><i>→</i><b>กิจกรรม 3<br>ตรวจ 13 ข้อ</b><i>→</i><b>กิจกรรม 4<br>ปรับจอใน Studio</b><i>→</i><b>งานรวม<br>ผ่านทั้งคู่</b></div>

<div class="budget"><span>ทำคนเดียว <b>ทุกกิจกรรม</b></span><span>ใบงาน <b>sessions/s10-scene-missions/</b></span><span>ติดขัด: ใบงานข้อ 8</span></div>

---

## เลือกสายของเรา (1/2): ตัวอย่างระดับกลางที่ Eva และ reTerminal เปิดได้

<style scoped>table{font-size:.72em} td,th{padding:2px 8px} td img{height:28px !important}</style>

<div class="tip" style="font-size:.7em"><b>ผลที่โค้ชรันจริง</b> คือภารกิจของระบบเดียวกันกับตัว basic ใน Emulator (Scene 0.7.3) · <b>ตัว mid แถวที่ไม่ได้เขียนผลไว้</b> โค้ชเฉลยบนจอ · <code>ai_cough_trend</code> กับ <code>stale_gauge</code> ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 (อ่านและรันใน Emulator เท่านั้น)</div>

| จอ | ตัวอย่างระดับกลาง | ภารกิจ | ผลที่โค้ชรันจริง |
|---|---|---|---|
| <img src="img/ex/hmi-logistics-scene-mid.webp" alt="จอห้องเย็น" style="height:34px;filter:none"> | [`hmi-logistics-scene-mid`](https://ide.bentoedge.com/?example=hmi-logistics-scene-mid) | `man_trap` คนติดในห้องแช่แข็ง | ผ่าน · แก้ชื่อแล้วไม่ผ่าน |
|  | [`hmi-pos-scene-mid`](https://ide.bentoedge.com/?example=hmi-pos-scene-mid) | `fridge_door` ประตูตู้แช่เปิดค้าง | ผ่าน · แก้ชื่อแล้วไม่ผ่าน |
|  | [`hmi-security-scene-mid`](https://ide.bentoedge.com/?example=hmi-security-scene-mid) | `supervisory` วาล์วสปริงเกอร์ปิด · `fire_sequence` | supervisory ผ่าน · fire_sequence โค้ชเฉลยบนจอ |
|  | [`hmi-fuel-station-scene-mid`](https://ide.bentoedge.com/?example=hmi-fuel-station-scene-mid) | `order_fuel` | โค้ชเฉลยบนจอ |
| <img src="img/ex/hmi-elder-care-scene-mid.webp" alt="จอบ้านพักผู้สูงอายุ" style="height:34px;filter:none"> | [`hmi-elder-care-scene-mid`](https://ide.bentoedge.com/?example=hmi-elder-care-scene-mid) | `med_cabinet` ตู้ยาเปิดค้าง | ผ่าน |
| <img src="img/ex/hmi-healthcare-scene-mid.webp" alt="จอหอผู้ป่วย" style="height:34px;filter:none"> | [`hmi-healthcare-scene-mid`](https://ide.bentoedge.com/?example=hmi-healthcare-scene-mid) | `fridge_excursion` · `ai_cough_trend` | `ai_cough_trend` ผ่าน · fridge_excursion โค้ชเฉลยบนจอ |
|  | [`hmi-medical-devices-scene-mid`](https://ide.bentoedge.com/?example=hmi-medical-devices-scene-mid) | `pressor_handover` | โค้ชเฉลยบนจอ |
| <img src="img/ex/hmi-city-ops-scene-mid.webp" alt="จอศูนย์ปฏิบัติการเมือง" style="height:34px;filter:none"> | [`hmi-city-ops-scene-mid`](https://ide.bentoedge.com/?example=hmi-city-ops-scene-mid) | `ambulance_route` รถพยาบาล · `street_flood` | ambulance_route ผ่าน · แก้ชื่อแล้วไม่ผ่าน · street_flood โค้ชเฉลยบนจอ |
|  | [`hmi-building-scene-mid`](https://ide.bentoedge.com/?example=hmi-building-scene-mid) | `server_room_hot` ห้องเซิร์ฟเวอร์ร้อน | ผ่าน · แก้ชื่อแล้วไม่ผ่าน |
|  | [`hmi-energy-scene-mid`](https://ide.bentoedge.com/?example=hmi-energy-scene-mid) | `overvoltage` แรงดันไฟสูง | ผ่าน · แก้ชื่อแล้วไม่ผ่าน |
|  | [`hmi-environment-scene-mid`](https://ide.bentoedge.com/?example=hmi-environment-scene-mid) | `pm_alert` ฝุ่น PM2.5 · `stale_gauge` | `stale_gauge` ผ่าน · pm_alert โค้ชเฉลยบนจอ |
| <img src="img/ex/hmi-datacenter-scene-mid.webp" alt="จอห้องเซิร์ฟเวอร์" style="height:34px;filter:none"> | [`hmi-datacenter-scene-mid`](https://ide.bentoedge.com/?example=hmi-datacenter-scene-mid) | `hot_spot` จุดร้อนห้องเครื่อง | โค้ชเฉลยบนจอ |

<div class="no" style="font-size:.7em">ไม่ใช้ทำกิจกรรม: <code>desat_escalation</code> · <code>defrost_mask</code> · <code>tou_dispatch</code> · <code>hmi-cpap-scene-*</code></div>

---

## เลือกสายของเรา (2/2): อ่านใน Emulator เท่านั้น

<style scoped>table{font-size:.7em} td,th{padding:2px 8px}</style>

<div class="warn" style="font-size:.78em">ตัวอย่างข้างล่างเป็นของ Dev Kit หรือต้องใช้ Modbus ซึ่งไม่มีบน Eva · <b>อ่านใน Emulator เท่านั้น</b> ไม่ใช่ขั้นลงบอร์ดของใคร (reTerminal: โค้ชสาธิต)</div>

| จอ | ตัวอย่าง | ภารกิจ | ผลที่โค้ชรันจริง |
|---|---|---|---|
| <img src="img/ex/hmi-machine-control-scene-mid.webp" alt="จอเครื่องอัด" style="height:34px;filter:none"> | [`hmi-machine-control-scene-mid`](https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid) | `curtain_stop` ม่านแสงถูกบัง | โค้ชเฉลยบนจอ |
| <img src="img/ex/hmi-farm-scene-mid.webp" alt="จอฟาร์มผัก" style="height:34px;filter:none"> | [`hmi-farm-scene-mid`](https://ide.bentoedge.com/?example=hmi-farm-scene-mid) | `fail_safe_soil` · `auto_fill` · `plc_offline` · `valve_stuck` | ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 |
|  | [`hmi-industry-scene-mid`](https://ide.bentoedge.com/?example=hmi-industry-scene-mid) | `air_low` ลมอัดตก · `ai_motor_advisory` · `drive_trip` · `oee_unknown` | `ai_motor_advisory` · `drive_trip` · `oee_unknown` ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 · `air_low` ตัว basic ผ่าน แก้ชื่อแล้วไม่ผ่าน ตัว mid โค้ชเฉลยบนจอ |
| | [`hmi-living-scene-mid`](https://ide.bentoedge.com/?example=hmi-living-scene-mid) | `ai_baby_cry` AI ได้ยินเสียงลูกร้อง | ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 |
| <img src="img/ex/modbus-register-browser.webp" alt="จอตารางรีจิสเตอร์" style="height:34px;filter:none"> | [`modbus-register-browser`](https://ide.bentoedge.com/?example=modbus-register-browser) | อ่านรีจิสเตอร์ (ไม่มีภารกิจ) | อ่านอย่างเดียว |
| <img src="img/ex/modbus-tank-pump.webp" alt="จอสถานีสูบน้ำ" style="height:34px;filter:none"> | [`modbus-tank-pump`](https://ide.bentoedge.com/?example=modbus-tank-pump) | เติมน้ำผ่าน PLC (เขียน coil บรรทัด 223) | เขียนได้เมื่อเปิดช่วงที่เขียนได้ |

<div class="tip">หน้างานจริงไม่ตรงกับระบบไหนเลย: ทำกิจกรรม 1–3 กับระบบที่ใกล้ที่สุด แล้วเลือก <b>กิจกรรมทางเลือก</b> สร้างหน้างานของทีมเองแทนกิจกรรม 4</div>

---

## ลงตัวอย่างบน reTerminal (1/2): จับคู่ BENTO IDE กับบอร์ด

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div>
<div class="duo">
<figure><img src="img/course/rt_step2_ide_pin_card_masked.webp" alt="การ์ด Program your BENTO RPi ใน IDE บอกให้เปิด Settings > BENTO IDE บนบอร์ด แล้วใส่รหัส PIN 6 หลัก (ปิดไว้) หมดอายุใน 2 นาที" style="max-height:150px"><figcaption style="font-size:.7em">ขั้น 2 การ์ดใน IDE</figcaption></figure>
<figure><img src="img/course/rt_step1_settings_bento_ide.webp" alt="จอ reTerminal หน้า Settings เมนู BENTO IDE มีช่องใส่ PIN from BENTO IDE หกช่อง และปุ่มตัวเลข" style="max-height:150px"><figcaption style="font-size:.7em">ขั้น 3 Settings › BENTO IDE</figcaption></figure>
<figure><img src="img/course/rt_step3_board_pin_pad_empty.webp" alt="จอ reTerminal ถาม Enter your BENTO PIN พร้อมปุ่มตัวเลข ช่องว่าง" style="max-height:150px"><figcaption style="font-size:.7em">ขั้น 4 PIN ของเจ้าของบอร์ด</figcaption></figure>
<figure><img src="img/course/rt_step4_is_this_your_board_masked.webp" alt="การ์ดใน IDE ถามว่า Is this your board? มีปุ่ม No และ Yes ชื่อบอร์ดถูกปิดไว้" style="max-height:150px"><figcaption style="font-size:.7em">ขั้น 5 Is this your board?</figcaption></figure>
</div>
<div class="credit">ภาพจาก BENTO IDE และจอ reTerminal จริง · เลขรหัสและชื่อบอร์ดในภาพถูกปิดไว้</div>
</div>
<div>
<ol class="steps">
<li><span>ใน BENTO IDE ที่ <b>Welcome</b> เลือกการ์ด <b>BENTO RPi (reTerminal)</b> กด <b>Examples</b> ค้น <code>hmi-pos-scene-basic</code> กด <b>Open in Python</b></span></li>
<li><span>กด <b>Program to Device</b> IDE ขึ้นการ์ด <b>Program your BENTO RPi</b> พร้อมรหัส PIN 6 หลัก หมดอายุใน 2 นาที</span></li>
<li><span>ที่จอ reTerminal เปิด <b>Settings</b> เลือก <b>BENTO IDE</b> แตะตัวเลขใส่รหัสจากการ์ด</span></li>
<li><span>จอ reTerminal ถาม <b>Enter your BENTO PIN</b> ใส่ PIN ของเจ้าของบอร์ดเอง (โค้ชบอก ไม่ต้องจดลงใบงานหรือถ่ายภาพ) แล้วกด <b>OK</b></span></li>
<li><span>IDE ขึ้นการ์ด <b>Is this your board?</b> ถ้าใช่บอร์ดของเรากด <b>Yes</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> การ์ด <b>Is this your board?</b> ขึ้นใน IDE หลังใส่ PIN บนบอร์ดครบ</div>
<div class="tip"><b>ไม่มีบอร์ด</b> ข้ามสองหน้านี้ ใช้ <b>Run on Emulator</b> กับตัวอย่างเดียวกัน กิจกรรม 1 ทำต่อได้ทุกขั้น</div>
</div>
</div>

---

## ลงตัวอย่างบน reTerminal (2/2): ดูจอบอร์ดกับ TERMINAL

<div class="play" style="grid-template-columns:1.2fr 1fr">
<div>
<div class="shot"><img src="img/course/rt_board_hmi-pos-scene-basic.webp" alt="จอ reTerminal ตัวอย่าง hmi-pos-scene-basic ร้านกาแฟสาขา มีตัวเลขรอนานสุด นาที ปุ่มส่งสถานะและรับทราบ ป้ายมุมล่างซ้าย SIM Set SCENE_IP first" style="max-height:300px"></div>
<div class="credit">ภาพจากจอ reTerminal จริง ตัวอย่าง hmi-pos-scene-basic หลัง Program to Device · ป้ายมุมล่างซ้าย SIM = ยังไม่ได้ใส่ที่อยู่ Scene จอใช้ค่าจำลอง</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 5">
<li><span>ดูแผง <b>TERMINAL</b> ใน IDE รอจนขึ้น <b>Upload Successful</b> แล้วเปิดจอ reTerminal</span></li>
<li><span>ดูป้ายมุมล่างซ้ายของจอ reTerminal ว่าเป็น <b>SIM  Set SCENE_IP first</b></span></li>
<li><span>อ่านบรรทัด <b>Picture memory</b> ใน TERMINAL บอกขนาดภาพที่จอนี้ใช้</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> TERMINAL ขึ้น <b>Upload Successful</b> และไม่มี <code>Traceback</code> · จอ reTerminal ขึ้นร้านกาแฟสาขาตามภาพ ป้ายมุมล่างซ้ายเป็น SIM</div>
<div class="tip">จับคู่แล้ว ลงตัวอย่างอื่นต่อในคาบเดียวกันได้ด้วย <b>Program to Device</b> ไม่ต้องจับคู่ใหม่ · TERMINAL อาจไม่โชว์บรรทัดแรก ๆ หลัง <code>Restarted MicroPython</code> ให้ดูที่จอบอร์ด หรือกด <b>Ctrl+C</b> แล้ว Run ใหม่</div>
<div class="coach"><b>โค้ชสาธิต</b> ขั้นที่ต่อ Scene จริงบน reTerminal (ป้ายเป็น <b>LIVE</b>) อยู่ในกิจกรรม 1 ข้อ 4</div>
</div>
</div>

---

## กิจกรรม 1 (1/3) ต่อ Emulator เข้ากับระบบ: รันตัวอย่างของสายเรา

<div class="play" style="grid-template-columns:.8fr 1.2fr">
<div>
<div class="shot"><img src="img/course/s10-pos-board-connected.webp" alt="แผงต่อบอร์ดของ Scene ขึ้นชื่อบอร์ด bento-pos-basic พร้อมคำว่า Connected" style="max-height:430px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.3 (หน้าจอภาษาอังกฤษ) ตัวอย่าง hmi-pos-scene-basic รันใน Emulator · ท้ายชื่อบอร์ดเป็นรหัสสุ่ม ของคุณจะต่างไป</div>
</div>
<div>
<p><b>ก่อนเริ่ม</b> เลือกตัวอย่างระดับกลางของสายเราจากตารางหน้าก่อน (ตัวที่ Eva เปิดได้) · ตัวอื่นอ่านใน Emulator เท่านั้น</p>
<ol class="steps">
<li><span>ใน BENTO IDE กด <b>Examples</b> ค้น id ของสายเรา กด <b>Open in Python</b></span></li>
<li><span>ที่ Scene กด <b>เปลี่ยนระบบ</b> เลือกระบบของสายเรา แผง <b>ต่อบอร์ด</b> กด <b>▸ วิธีต่อบอร์ดใหม่</b> แล้วกดไอคอน <b>คัดลอก</b> ของกล่อง 5 บรรทัด</span></li>
<li><span>ใน IDE เลือกบรรทัด 1–6 ตั้งแต่ <code>SCENE_IP = ""</code> ถึง <code>PREFIX = "…"</code> แล้ววางทับ กด <b>Run on Emulator</b></span></li>
<li><span><b>โค้ชสาธิต (ต่อ Scene จริงบน reTerminal ที่จับคู่แล้ว)</b> กด <b>Program to Device</b> รอจนป้ายมุมจอเป็น <b>LIVE</b> (ลงตัวอย่างเปล่าที่ยังเป็น SIM ทำเองได้ตามสองหน้าก่อน)</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> แผง <b>ต่อบอร์ด</b> ของ Scene ขึ้นชื่อบอร์ดของตัวอย่าง (ในภาพ <code>bento-pos-basic-…</code>) พร้อมคำว่า <b>Connected</b> · ถ้าลงบอร์ด ป้ายมุมจอ reTerminal เป็น LIVE</div>
<div class="tip"><b>ไม่มีบอร์ด</b> ทำขั้น 1–3 ด้วย Emulator แล้วข้ามขั้น 4 ผลของ Scene ในหน้าถัดไปได้เหมือนกัน</div>
</div>
</div>

---

## กิจกรรม 1 (2/3) ให้ Scene ตัดสินภารกิจแรก

<div class="play">
<div>
<div class="shot"><img src="img/course/s10-pos-door-unchanged.webp" alt="แท็บภารกิจของ Scene ขึ้น Pass every check held in 31.7 s ภารกิจ Chiller door left open" style="max-height:330px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.3 (หน้าจอภาษาอังกฤษ) · โค้ชรัน <code>hmi-pos-scene-basic</code> ใน Emulator ที่ ×10 · "Pass" = ผ่าน</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>บนจอตัวอย่าง แตะ <b>ส่งสถานะ</b> 1 ครั้งตอนระบบปกติ (ถ้ามีปุ่ม)</span></li>
<li><span>ที่ Scene เปิดแผงเหตุขัดข้อง แล้วกดแท็บ <b>ภารกิจ</b> เลือกภารกิจของสายเราตามตาราง<br>กด <b>ใช้ ×N</b> ถ้าขึ้น แล้วกด <b>เริ่ม</b></span></li>
<li><span>ดูแต่ละข้อจนสรุปผล อ่านบรรทัด <b>ค่าตอนตัดสิน</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> การ์ดสรุปขึ้นผลอย่างใดอย่างหนึ่ง: <b>ผ่าน</b> · <b>ไม่ผ่าน</b> · <b>ยังตัดสินไม่ได้</b> · ตัวอย่างจริงของโค้ช (<code>hmi-pos-scene-basic</code> ภารกิจ <code>fridge_door</code>) ขึ้นว่าผ่านทุกข้อใน 31.7 วินาที · ตัว mid ของสายเรา: โค้ชเฉลยบนจอ</div>
<div class="boss"><b>ผ่านเมื่อ:</b> จดผลที่ขึ้นจริง และบอกชื่อคำเตือนที่บอร์ดส่งไป <code>&lt;คำนำหน้า&gt;gateway/status</code> ได้ (แผงข้อความ ตัวกรอง บอร์ด)</div>
</div>
</div>

<div class="tip">① ยังตัดสินไม่ได้ แปลว่ามีการกดรีเซ็ตระบบหรือหยุดเวลาระหว่างตรวจ ② ไม่ผ่าน ให้เปิดแถว <code>gateway/status</code> ดูชื่อคำเตือน ③ หัวไฟล์ตัวอย่างเขียนชื่อคำเตือนที่ส่งไว้</div>

---

## กิจกรรม 1 (3/3) ทำให้ภารกิจไม่ผ่านด้วยการแก้ชื่อคำเตือน 1 ตัวอักษร

<div class="play">
<div>
<div class="shot"><img src="img/course/s10-pos-door-edit.webp" alt="แท็บภารกิจของ Scene ขึ้น Fail step 1 the board reports the alarm fridge_door_open did not happen within 4 system min และ Values then gateway.status.alarms has fridge_door_open เป็น false" style="max-height:330px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.3 (หน้าจอภาษาอังกฤษ) · โค้ชแก้แล้วรันจริงใน Emulator · "Fail" = ไม่ผ่าน · "Values then" = ค่าตอนตัดสิน</div>
</div>
<div>
<ol class="steps">
<li><span>เปิด <a href="https://ide.bentoedge.com/?example=hmi-pos-scene-basic" target="_blank"><code>hmi-pos-scene-basic</code></a> กด <b>Open in Python</b> วาง 5 บรรทัดจาก Scene ทับบรรทัด 1–6 กด <b>Run on Emulator</b> แล้วให้ภารกิจ <code>fridge_door</code> ตัดสินก่อน 1 ครั้งโดยยังไม่แก้</span></li>
<li><span>แก้บรรทัด 394 จาก <code>a.append("fridge_door_open")</code> เป็น <code>a.append("fridge_door_opn")</code> (ตัวอักษร e หายไป 1 ตัว)</span></li>
<li><span>กด <b>Run on Emulator</b> อีกครั้ง ที่ Scene กด <b>เริ่ม</b> ภารกิจ <code>fridge_door</code> ใหม่ อ่านบรรทัด <b>ค่าตอนตัดสิน</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> การ์ดขึ้น <b>ไม่ผ่าน</b> ข้อ 1 และค่าตอนตัดสินบอกว่า <code>gateway.status.alarms</code> ไม่มี <code>fridge_door_open</code> · แถบบนของ Scene ขึ้นชื่อที่สะกดผิด <code>fridge_door_opn</code> · <b>ไม่มีบอร์ด</b> ขั้นนี้ใช้ Emulator อยู่แล้ว ไม่ต้องใช้บอร์ด</div>
</div>
</div>

<div class="tip">โค้ชแก้ชื่อแล้วรันจริงแล้วได้ไม่ผ่านอีก 5 ตัว (ใช้ตัว basic ของระบบเดียวกัน): <code>grid_overvoltage</code>→<code>grid_overvolt</code> · <code>air_low</code>→<code>air_lo</code> · <code>srv_temp_high</code>→<code>srv_temp_hi</code> · <code>man_trap_FZ2</code>→<code>man_trap_FZ3</code> (บรรทัด 554 ของ <code>hmi-logistics-scene-basic</code>) · <code>{"route":</code>→<code>{"rte":</code> (บรรทัด 675 ของ <code>hmi-city-ops-scene-basic</code>) · ค้นชื่อด้วย Ctrl+F · ส่วน supervisory (security) กับ med_cabinet (elder care) ไม่มีผลแก้ชื่อที่ใช้ได้ อย่าใช้สองตัวนี้ทำกิจกรรมนี้</div>

---

## กิจกรรม 2 อ่านค่า PLC ให้ตรงกันสามที่

<div class="play">
<div>
<div class="shot"><img src="img/course/s09-plc-connect.webp" alt="แผงต่อบอร์ดของ Scene หลังเปิดเซิร์ฟเวอร์ Modbus จุด PLC สีเขียว ช่อง Modbus TCP 5020 ช่อง Unit ID 1 และกล่อง 5 บรรทัดที่มี PLC_PORT = 5020" style="max-height:200px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 ระบบส่วนเครื่องจักรโรงงาน หลังเปิดเซิร์ฟเวอร์ Modbus · IP ในภาพถูกปิดไว้ · พอร์ตในภาพเป็นของเครื่องที่ถ่าย ของคุณอาจต่างไป · เลข 1 ตรงกับขั้น 1 ทางขวา</div>
<div class="duo">
<figure><img src="img/ex/modbus-tank-pump.webp" alt="จอ modbus-tank-pump สถานีสูบน้ำ ระดับน้ำ 51.8 เปอร์เซ็นต์"><figcaption><a href="https://ide.bentoedge.com/?example=modbus-tank-pump" target="_blank"><code>modbus-tank-pump</code></a> (ฟาร์มผัก)</figcaption></figure>
<figure><img src="img/ex/modbus-register-browser.webp" alt="จอ modbus-register-browser ตารางรีจิสเตอร์ทุกแถว"><figcaption><a href="https://ide.bentoedge.com/?example=modbus-register-browser" target="_blank"><code>modbus-register-browser</code></a> (สายบรรจุขวด PET)</figcaption></figure>
</div>
<div class="credit">ภาพจาก BENTO Emulator · register-browser อ่านอย่างเดียว · tank-pump เขียนเมื่อแตะปุ่ม (ต้องเปิดช่วงรีจิสเตอร์ที่เขียนได้)<br>ตัวอย่าง Modbus ทุกตัวอ่านใน Emulator เท่านั้น ไม่ขึ้นในช่องค้นหาของ Eva ให้เปิดด้วยลิงก์ · modbus-tank-pump บน Eva จะขึ้น "ui: create failed" เพราะหน่วยความจำภาพไม่พอ</div>
</div>
<div>
<ol class="steps">
<li><span>ที่ Scene เปิดระบบที่มี PLC (ฟาร์มผักหรือสายบรรจุขวด PET) จุดข้างคำว่า PLC ต้องเป็นสีเขียว ดู <b>Modbus TCP</b> และ <b>Unit ID</b> (<code>PLC_PORT</code> ในกล่อง 5 บรรทัดเท่ากับช่อง Modbus TCP)</span></li>
<li><span>แผงรีจิสเตอร์ → <b>ค่าวัด</b> → ช่องระดับถังหรือขวดดี หาร 10 แล้วเทียบกับการ์ดบนภาพ</span></li>
<li><span>ใน BENTO IDE เปิดตัวอย่าง Modbus (ภาพล่าง) กด <b>Open in Python</b> กด <b>Run on Emulator</b> อ่านโค้ดและหน้าจอ (ป้าย SIM = ค่าจำลอง)</span></li>
<li><span><b>ถ้าบอร์ดพร้อม (โค้ชสาธิตกับ reTerminal)</b> วางกล่อง 5 บรรทัดทับบรรทัด 1–6 กด <b>Program to Device</b></span></li>
<li><span>เล่นเหตุ 1 อย่าง (เช่น ถังน้ำต่ำ) กด <b>รีเซ็ตระบบ</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ตาราง 3 แถว (ก่อนเหตุ หลังเหตุ หลังรีเซ็ต) × 2 คอลัมน์ (การ์ด · แผง ÷10) ต่างกันไม่เกิน 0.1 · ถ้าลงบอร์ด มีคอลัมน์ที่ 3 คือจอ reTerminal และการ์ด <b>บอร์ดอ่าน PLC</b> นับเพิ่ม · <b>ไม่มีบอร์ด</b> ข้ามขั้น 4 ใช้สองคอลัมน์ที่เหลือ</div>
</div>
</div>

<div class="tip">① ขึ้น SIM หรือ "PLC ไม่ตอบ" แปลว่ายังไม่เปิดเซิร์ฟเวอร์ Modbus ยังไม่เพิ่ม IP reTerminal หรือ 5 บรรทัดเก่า (<code>PLC_PORT = 0</code>) · "another map" แปลว่าต่อถึง PLC ของระบบอื่น ② จุด PLC สีเทา แปลว่าไม่มี PLC หรือ PLC ถูกตั้งเงียบ ③ สายที่ไม่มี PLC ฝึกกับฟาร์มผักแล้วกลับมาระบบตัวเอง</div>

---

## กิจกรรม 3 ตรวจจอตามมาตรฐาน 13 ข้อ

<div class="play">
<div>
<div class="shot"><img src="img/course/s09-download-py.webp" alt="แถบเครื่องมือแถวที่สองของ BENTO IDE บอร์ด reTerminal: Program to Device, Install BENTO, ไอคอน Download .py เลข 1" style="max-height:80px"></div>
<div style="overflow:hidden;width:600px;height:330px;border-radius:10px;border:1px solid #cfd8dc;margin-top:8px"><img src="img/guide/hmi_check_first.webp" alt="รายงานตรวจครั้งแรก ผลรวมยังไม่ผ่าน มีข้อ PASS FAIL และตรวจตอนรัน" style="display:block;max-width:none;width:636px;margin:-24px 0 0 -18px;filter:none"></div>
<div class="credit">บน: BENTO IDE เลข 1 ตรงกับขั้น 1 · ล่าง: ภาพจาก BENTO Scene รายงานตรวจครั้งแรกของโปรแกรมตัวอย่างในคู่มือ</div>
</div>
<div>
<ol class="steps">
<li><span>ใน BENTO IDE เปิดตัวอย่างจากกิจกรรม 1<br>กดไอคอน <b>Download .py</b> (ขวาของ Install BENTO) ได้ <code>main.py</code></span></li>
<li><span>ที่ Scene (ระบบเดียวกัน) เลือกเมนู <b>ไฟล์ › ตรวจ BENTO App ตามมาตรฐาน…</b><br>เลือกไฟล์ <code>main.py</code></span></li>
<li><span>อ่าน 13 แถว แล้วเลือก 2 ข้อที่ PASS หาบรรทัดในโค้ด</span></li>
</ol>
<div class="see"><b>ผ่านเมื่อ</b> มีภาพผลตรวจ จด 2 ข้อพร้อมเลขบรรทัด และตอบได้ว่าทำไม "ตรวจตอนรัน" ไม่ใช่ "ผ่าน"</div>
</div>
</div>

<div class="tip">① ข้อ 2 ขึ้นผลแปลก แปลว่าเปิดระบบผิดก่อนกดตรวจ ② ผลไม่เปลี่ยนหลังแก้ แปลว่าเลือกไฟล์เก่า ให้ดูชื่อไฟล์บรรทัดบนสุด</div>

---

## กิจกรรม 4 ปรับจอให้คนหน้างานใน HMI Studio

<div class="play">
<div>
<div class="shot"><img src="img/course/s09-studio-edit.webp" alt="HMI Studio บอร์ด BENTO RPi (reTerminal) จอเครื่องอัด PR-1 เลข 2 ป้ายหัวจอที่เลือก เลข 3 ช่องข้อความในแผงขวา เลข 4 ปุ่ม Emulator บนแถบของ Studio" style="max-height:330px"></div>
<div class="credit">ภาพจาก BENTO IDE (HMI Studio) เปิด hmi-machine-control-scene-mid (อ่านใน Emulator เท่านั้น) · เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<ol class="steps">
<li><span>เลือกการเปลี่ยน 1 อย่างจากประโยคปัญหาคาบ 9<br>กด <b>Examples</b> เลือกตัวอย่างจากกิจกรรม 1<br>กด <b>Open in HMI Studio</b> (จอ 853×480 ขึ้นเอง)</span></li>
<li><span>คลิกชิ้นที่จะเปลี่ยนบนจอ</span></li>
<li><span>แก้ที่แผงขวา เช่นช่อง <b>ข้อความ</b> หรือ x y</span></li>
<li><span>กด <b>Emulator</b> บนแถบของ Studio (บรรทัดที่วางจาก Scene ยังอยู่) แล้วทดสอบกับเหตุเดิม<br><b>ถ้าบอร์ดพร้อม (โค้ชสาธิต)</b> กด <b>Program to Device</b></span></li>
<li><span>กด <b>Download .py</b> แล้วที่ Scene กด <b>ตรวจอีกไฟล์</b><br>กด <b>Save Project</b> เก็บ <code>.zip</code> ไว้คาบ 11</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอใน Emulator เปลี่ยนตามที่แก้ และบรรทัด 1–6 ที่วางจาก Scene ยังอยู่ · <b>ไม่มีบอร์ด</b> ใช้ผลบน Emulator แทน<br><b>ผ่านเมื่อ</b> มีภาพจอก่อน/หลัง ผลตรวจครั้งที่สองไม่มีข้อไหนแย่ลง และบอกได้ 1 ประโยคว่าแก้เพื่อใคร</div>
</div>
</div>

<div class="tip">ไอเดีย: ขยายตัวเลขให้เห็นจากอีกฝั่งห้อง · ย้ายคำเตือนขึ้นบนสุด · ใช้คำของหน้างาน · ใส่ป้าย "ยังไม่มีข้อมูล / No data yet" · ใช้ภาษาสถานะ</div>

---

## ไม่มีระบบตรงกับหน้างาน? เริ่มจากสำเนาที่ใกล้ที่สุด

<div class="trio anim-in">
<figure><img src="img/guide/w7_31_track_farm.webp" alt="ระบบฟาร์มผัก มีบ่อน้ำ โรงสูบน้ำ ถังสูง และโรงคัดบรรจุ"><figcaption><b>บ่อเลี้ยงปลา</b> ← สำเนา<b>ฟาร์มผัก</b><br>+ เครื่องตีน้ำบ่อปลา · เครื่องให้อาหารปลา · ทุ่นวัดคุณภาพน้ำ</figcaption></figure>
<figure><img src="img/guide/w7_35_track_shop.webp" alt="ระบบศูนย์กระจายสินค้าห้องเย็น มีห้องเย็น ลานโหลด และตู้ล็อกเกอร์พัสดุ"><figcaption><b>ร้านแพ็กของขาย</b> ← สำเนา<b>ศูนย์กระจายสินค้าห้องเย็น</b><br>+ โรงคัดบรรจุ · สายพานลำเลียง · เครื่องอ่านบาร์โค้ด</figcaption></figure>
<figure><img src="img/guide/w7_30_track_factory.webp" alt="ระบบส่วนเครื่องจักรโรงงาน มีเครื่องอัดไฮดรอลิกหลังม่านแสงและเครื่องกัด CNC"><figcaption><b>ติดตามแม่พิมพ์ข้ามสถานี</b> ← สำเนา<b>ส่วนเครื่องจักรโรงงาน</b><br>+ เครื่องฉีดพลาสติก · เครื่องอ่าน RFID สถานีละตัว</figcaption></figure>
</div>

<div class="tip">สำเนาพาภารกิจและเหตุขัดข้องของต้นแบบมาด้วย ตัวอย่างระดับกลางของสายจึงยังใช้ได้ ส่วนฉากเปล่าต้องเริ่มเองทุกอย่าง</div>

<div class="credit">ภาพจาก BENTO Scene</div>

---

## ลองเล่น: สองสำเนาจากต้นแบบเดียว

<div class="play">
<div>
<div class="shot tall"><img src="img/guide/p7_farm_s1.webp" alt="หน้าต่างสร้างโปรเจกต์ Scene ใหม่ ข้อ 1 เริ่มจาก ข้อ 2 อุตสาหกรรม ข้อ 3 ขนาด ข้อ 4 ชื่อ" style="max-height:390px"></div>
<div class="credit">ภาพจาก BENTO Scene · หน้าต่างสร้างโปรเจกต์ Scene ใหม่ (ในภาพเลือกฉากเปล่า วันนี้เลือกข้อถัดลงมา) · คู่มือฯ บทที่ 11 "ลองทำ 3 นาที"</div>
</div>
<div>
<ol class="steps">
<li><span><b>ไฟล์ › โปรเจกต์ Scene ใหม่…</b> (Shift+Cmd+N · Windows: Shift+Ctrl+N)</span></li>
<li><span>เลือก <b>เริ่มจากระบบที่มีอยู่</b> แล้วเลือกถังน้ำเล็ก<br>ตั้งชื่อ ถังน้ำของฉัน / My Tank<br>กด <b>สร้าง</b></span></li>
<li><span>จด<b>คำนำหน้าหัวข้อ</b>ในแผงต่อบอร์ด</span></li>
<li><span>สร้างซ้ำด้วยค่าเดิม แล้วจดอีกครั้ง</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> คำนำหน้าขึ้นต้น <code>myta</code> ทั้งคู่ แต่ 4 ตัวท้ายไม่เหมือนกัน และมีไฟล์ <code>my-tank.bentoscene</code> กับ <code>my-tank-2.bentoscene</code> โปรเจกต์ใหม่จึงต้องได้ 5 บรรทัดใหม่ทุกครั้ง</div>
</div>
</div>

---

## กิจกรรมทางเลือก (แทนกิจกรรม 4): สร้างหน้างานของทีมเอง

<div class="play">
<div>
<div class="shot"><img src="img/guide/p7_farm_s7.webp" alt="โหมดสร้าง เลือกบ่อน้ำ PD-1 แผงเพิ่มอุปกรณ์ขึ้นที่มุมขวาล่าง" style="max-height:380px"></div>
<div class="credit">ภาพจาก BENTO Scene · โหมดสร้าง เลือกบ่อน้ำ PD-1 แล้วแผง <b>เพิ่มอุปกรณ์</b> ขึ้นที่มุมขวาล่าง · คู่มือฯ บทที่ 12–13</div>
</div>
<div>
<ol class="steps">
<li><span><b>ทั้งทีม</b> สร้างสำเนา 1 ไฟล์ → <b>Cmd+S</b> (Windows: Ctrl+S) → ส่ง <code>.bentoscene</code> ให้เพื่อน</span></li>
<li><span><b>งานของฉัน</b> เปิดบนเครื่องตัวเอง → <b>B</b> → วางชิ้นของจุดที่ฉันดูแล → <b>Enter</b> ตั้งชื่อ</span></li>
<li><span>เลือกชิ้นเดียว → <b>เพิ่มอุปกรณ์</b> ติ๊ก 1 ตัว → <b>B</b> → <b>Cmd+S</b></span></li>
<li><span>คัดลอก 5 บรรทัดใหม่ เลือกบรรทัด 1–6 วางทับ → <b>Run on Emulator</b> · ถ้าบอร์ดพร้อม (โค้ชสาธิต): จับคู่ reTerminal ใหม่ → <b>LIVE</b></span></li>
</ol>
<div class="see"><b>ผ่านเมื่อ</b> แถบบนเป็นชื่อหน้างานของทีม · ชิ้นของฉันมีแถวใน <b>อุปกรณ์และเซนเซอร์ที่ผูก</b> · บอกได้ว่าคนหน้างานต้องรู้อะไรจากจุดนั้น · <b>ไม่มีบอร์ด</b> ใช้ Emulator ได้ครบทุกขั้น</div>
</div>
</div>

<div class="tip">① หาชิ้นไม่เจอ ให้เลือก <b>ทุกอุตสาหกรรม</b> หรือพิมพ์ aerator · barcode · rfid ② ต่อไม่ได้ เพราะคำนำหน้าเปลี่ยน ต้องจับคู่ใหม่ ③ PLC ขึ้น SIM ให้เปิดเซิร์ฟเวอร์ Modbus ของสำเนา · งานรวมทำบนหน้างานของทีมด้วยจอจากกิจกรรม 1</div>

---

## งานรวม (ระดับ 5): ผ่านกรรมการทั้งสองคน

<div class="play">
<div>
<div style="overflow:hidden;width:584px;height:214px;border-radius:10px;border:1px solid #cfd8dc"><img src="img/guide/mission_tab_pass.webp" alt="แท็บภารกิจผ่านครบทุกข้อ" style="display:block;max-width:none;width:1380px;margin:-736px 0 0 -782px;filter:none"></div>
<div style="overflow:hidden;width:584px;height:126px;border-radius:10px;border:1px solid #cfd8dc;margin-top:10px"><img src="img/guide/hmi_check_fixed.webp" alt="รายงานตรวจ ข้อ 10 ถึง 13 ตรวจตอนรัน" style="display:block;max-width:none;width:612px;margin:-664px 0 0 -14px;filter:none"></div>
<div class="credit">ภาพจาก BENTO Scene · หลักฐานที่ต้องมี: ภารกิจผ่าน และข้อ 10–13 ที่ต้องพิสูจน์ตอนรัน</div>
</div>
<div>
<ol class="steps">
<li><span>กด <b>Run on Emulator</b> กับจอที่ปรับแล้ว (ถ้าบอร์ดพร้อม โค้ชสาธิต: <b>Program to Device</b> ลง reTerminal รอป้าย <b>LIVE</b>)</span></li>
<li><span>แตะ <b>ส่งสถานะ</b> 1 ครั้ง<br>กด <b>ใช้ ×N</b> ถ้าขึ้น<br>กด <b>เริ่ม</b> ภารกิจเดิมอีกครั้ง</span></li>
<li><span>ถ่ายวิดีโอ 10 วินาทีตอนจอเปลี่ยนเป็นเตือน</span></li>
<li><span>เขียนหลักฐานข้อ 10–13 ว่าแต่ละข้อพิสูจน์ด้วยอะไร</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ภารกิจตัดสินซ้ำกับจอที่ปรับแล้ว · ผลของตัวเราเทียบกับก่อนแก้ได้ · <b>ไม่มีบอร์ด</b> ใช้ Emulator ได้ครบ</div>
<div class="boss"><b>ผ่านเมื่อ:</b> ผลภารกิจหลังแก้ไม่แย่ลงกว่าก่อนแก้ (ผ่านเหมือนเดิม หรืออธิบายจากค่าตอนตัดสินว่าไม่ผ่านเพราะอะไร) · ผลตรวจ 13 ข้อสองครั้ง (ก่อน/หลังแก้) · หลักฐานข้อ 10–13 อย่างน้อย 3 ข้อ</div>
</div>
</div>

<div class="tip">① เคยผ่านแต่ตอนนี้ไม่ผ่าน แปลว่าการแก้ไปลบส่วนที่ส่งคำเตือน ให้เทียบโค้ดนอกบรรทัดเครื่องหมาย Studio ② จอเตือนแต่ไม่ผ่าน แปลว่าจอแสดงแต่ไม่ส่ง <code>gateway/status</code></div>

---

## ความสามารถเพิ่มเติม (ไม่บังคับ) ทำเพิ่มถ้าเสร็จเร็ว

<div class="trio">
<figure><img src="img/guide/l22_switch.webp" alt="สวิตช์แสดงภาพและการ์ด AI ที่ส่งมาทาง MQTT ในตัวจำลองอุปกรณ์"><figcaption><b>เพิ่มเติม 1</b> ตัวจำลองอุปกรณ์: ติ๊กแสดงภาพและการ์ด AI อ่านแท็ก จำลอง / ทดสอบ / ลิงก์ยังไม่ยืนยัน แล้วปิดสวิตช์</figcaption></figure>
<figure><img src="img/guide/l23_rule_preview_b31.webp" alt="กฎสถานะของชิ้น ระดับมากกว่าหรือเท่ากับ 90 เป็นสีแดง ปุ่มดูตัวอย่าง"><figcaption><b>เพิ่มเติม 2</b> กฎสถานะของชิ้นในสำเนาระบบ เช่น <code>ระดับ ≥ 90 → แดง</code> อธิบายว่าทำไมไม่มีเสียง</figcaption></figure>
<figure><img src="img/guide/l23_lamp_alarm.webp" alt="ถังน้ำขึ้นสีที่เลือกเมื่อค่าถึงเกณฑ์"><figcaption>กฎเปลี่ยนแค่สีในภาพ เสียงจริงมาจากหัวข้อ <b>เตือน</b> ของชิ้นกับปุ่มกระดิ่ง</figcaption></figure>
</div>

<div class="quest"><b class="lv">เพิ่มเติม 3</b> ภารกิจยาก (อ่านใน Emulator เท่านั้น ตัวอย่างของ Dev Kit): <code>fail_safe_soil</code> (ฟาร์ม ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 โดยตัวอย่างคือ <code>hmi-farm-scene-mid</code>) หรือม่านแสงที่ ×1 กับ ×10 (โรงงาน ผลตัดสิน: โค้ชเฉลยบนจอ) · <b class="lv">เพิ่มเติม 4</b> <span class="dev eva">Eva Kit</span> จับคู่ Eva Kit (คาบ 9 เพิ่มเติม 1) แล้วรันตัวอย่าง basic ที่ขึ้นในช่องค้นหาของ Eva (ยกเว้น <code>hmi-farm-scene-basic</code> กับ <code>hmi-healthcare-scene-basic</code> ที่ซ่อนบน Eva และ <code>hmi-industry-scene-basic</code> ที่ต้องเปิดด้วยลิงก์) แล้วดูว่าภารกิจนับข้อความจากบอร์ดไหน · ไม่มี Eva: ทำใน Emulator</div>

<div class="credit">ภาพจาก BENTO Scene · คู่มือฯ ส่วนที่ 3 บทที่ 19 22 23 · สำเนาระบบมีคำนำหน้าของตัวเอง ต้องคัดลอก 5 บรรทัดและจับคู่ใหม่</div>

---

## ผสมจริง + จำลอง ขั้น B: บอร์ดจริงสั่งอุปกรณ์จำลอง

<div class="quest"><b class="lv">ผสมจริง + จำลอง</b> เห็นว่าบอร์ดจริงสั่ง PLC จำลองได้ และ Scene เป็นคนตัดสิน<br><b>ทำ:</b> ใช้ภารกิจของกลุ่มจากสนามของฉัน (เช่น <code>auto_fill</code> ที่เติมถังผ่าน PLC จำลอง อ่านใน Emulator เท่านั้น ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 โดยตัวอย่างคือ <code>hmi-farm-scene-mid</code>) เขียน 3 บรรทัด: ใครสั่ง ใครทำ ใครตัดสิน<br><b>ผ่านเมื่อ:</b> ตอบครบ 3 บรรทัด และแนบภาพการ์ดผลของภารกิจ (ผ่านหรือไม่ผ่านก็ได้ พร้อมค่าตอนตัดสิน)</div>

<div class="tip">ป้าย <b>จริง</b> / <b>จำลอง</b> และคอลัมน์ <b>ที่มา</b> บอกว่าค่ามาจากไหน ขั้นเต็มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/HYBRID_th.md" target="_blank">ผสมจริง + จำลอง</a> ขั้น D (แทน gateway หรือ PLC) จะมาทีหลัง</div>

---

## สนามของฉัน: ภารกิจของกลุ่มบน reTerminal

<div class="cols"><div>

<div class="quest"><b class="lv">หน้างานของกลุ่ม</b> ภารกิจของกลุ่มตัวเองผ่านบน reTerminal ที่จับคู่แล้ว<br><b>ทำ:</b> 4 ขั้นของสนามของฉันกับตัวอย่างระดับกลางของกลุ่ม ใช้วิธีของกิจกรรม 1 ไม่ผ่านให้อ่าน <b>ค่าตอนตัดสิน</b> แล้วแก้ <code>on_&lt;id&gt;()</code> ทีละจุด<br><b>ผ่านเมื่อ:</b> ภาพแท็บภารกิจขึ้นผ่าน หรือบอกได้ว่าตกเพราะอะไร</div>

<div class="tip">สี่ขั้นทุกคาบ: ① ทายจากการ์ดภารกิจ ② คลิก <code>on_&lt;id&gt;()</code> ในแผง OUTLINE แล้วรันบนบอร์ดหรือ Emulator ที่ต่อ Scene ③ แก้ให้เป็นของฉัน ④ ให้ภารกิจตัดสิน ตารางกลุ่มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/MY_SCENE_th.md" target="_blank">สนามของฉัน</a></div>

</div><div class="c40">
<div class="shot"><img src="img/course/myscene-2.webp" alt="แผงต่อบอร์ดขึ้นบอร์ด bento-mc-mid และแท็บภารกิจขึ้นผ่าน" style="max-height:400px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 ② บอร์ดของเรา ③ ผลของภารกิจ</div>
</div></div>

---

## ติดขัด? อาการที่เจอบ่อย

| อาการ | ลองทำ |
|---|---|
| ยังตัดสินไม่ได้ | อย่ากดรีเซ็ตระบบหรือหยุดเวลาระหว่างตรวจ → ตรวจอีกครั้ง |
| ไม่ผ่าน: บอร์ดรายงานไว้แล้วก่อนเริ่ม | แตะ ส่งสถานะ ตอนปกติก่อนกดเริ่ม |
| ม่านแสง: "เริ่มไม่ได้ ต้องให้เครื่องอัดทำงานอยู่ก่อน…" หรือ not within 3 s | เครื่องอัดยังไม่เดิน แท็บ สวิตช์: เปิด ปั๊มเปิด แล้ว Cycle req ก่อนเริ่ม · เปิดแล้วยังนิ่ง ให้รีเซ็ตระบบ |
| ภารกิจไม่ผ่าน ทั้งที่จอเตือน | จอแสดงอย่างเดียว ไม่ส่ง `gateway/status` หรือชื่อคำเตือนไม่ตรง |
| ตัวอย่าง Modbus ค้าง SIM | ดูช่อง ระบบ ว่าเป็นระบบของเรา · เปิดเซิร์ฟเวอร์ Modbus + เพิ่ม IP reTerminal แล้วคัดลอก 5 บรรทัดใหม่ |
| ค่าในรีจิสเตอร์ไม่ตรงการ์ด 10 เท่า | ช่องนั้นเก็บเป็นสิบเท่า หาร 10 |
| ใส่ 502 แล้วต่อไม่ได้ | Scene ไม่ใช้ 502 ใช้ `PLC_PORT` จากกล่อง 5 บรรทัด (เช่น 5020) |
| กด Emulator ใน Studio แล้วโค้ดของเราหาย | เลือก "แทนที่ด้วย …" ไป โค้ดเดิมอยู่ใน ประวัติ / History · เขียนนอกช่วง <code># >>> HMI Studio</code> |
| บอร์ดหลุดตอนส่งคำสั่งใหม่ | หัวข้อคำสั่งของตัวอย่างระดับกลางยังไม่ได้ติ๊กตอนจับคู่ → จับคู่ใหม่ |

<div class="warn">ตัวอย่างส่วนใหญ่ในคาบนี้อ่าน PLC อย่างเดียว (ฟาร์ม machine-control และ tank-pump เขียน coil ได้) ระบบหยุดฉุกเฉินและอินเตอร์ล็อกอยู่ที่ตัวเครื่อง ไม่ย้ายมาเป็นปุ่มบนจอ</div>

---

## Design Thinking: จากปัญหาสู่ต้นแบบ

<div class="cols">
<div>
<div class="dt">

- การแก้ในกิจกรรม 4 ต้องมาจากประโยคปัญหาคาบ 9: "แก้ __ เพราะคนหน้างาน __"
- ภารกิจผ่านแปลว่าจอเตือนทันตามเกณฑ์ของ Scene ถ้ายังช้าไปสำหรับคนหน้างานจริง จดไว้เป็นโจทย์ MVP
- เริ่มเติม `dt-4-prototype_th.md` ข้อ 1 (ผังข้อมูล) ด้วยดินสอ: Scene → reTerminal ตอนนี้มี topic อะไรบ้าง

</div>
<div class="tip">คาบ 11 เราจะเอา Eva Kit และ IoT App ของคาบ 8 เข้ามาในผังนี้ เป็นต้นแบบ v0</div>
</div>
<div class="c40">
<div class="fig"><img src="img/guide/fnd_bigpicture_th.svg" alt="ผังข้อมูล ใครส่งอะไรให้ใคร Scene ส่งค่า บอร์ดส่งคำสั่งกลับ" style="background:#fff;max-height:280px;width:100%;object-fit:contain"></div>
<div class="credit">ผังข้อมูลหน้าตาแบบนี้ เริ่มจากกล่องและลูกศรเท่าที่มีจริงวันนี้</div>
</div>
</div>

---

<!-- clip:begin -->
## คลิปประจำสัปดาห์ที่ 10: คลิปลงมือ

<div class="clip"><b>โจทย์</b> ให้ภารกิจของ Scene ตัดสินว่าจอของคุณผ่าน: ภารกิจตรวจอะไร คุณจับค่าในแผงรีจิสเตอร์ PLC กับการ์ดบนภาพอย่างไร และปรับจออะไรใน HMI Studio เพื่อคนหน้างานโดยผลตรวจ 13 ข้อไม่แย่ลง ทำคลิป ยาวไม่เกิน 2:00 นาที · แนะนำแนวตั้ง 9:16 (แนวนอนก็ได้) ส่งที่ space.bentoedge.com ส่งก่อนคาบ 11</div>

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

<!-- video:KRP1hmwmsbI -->
## การบ้าน ดูวิดีโอ: Machine Safety: Banner Light Curtains Principles of Operations

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/KRP1hmwmsbI" title="Machine Safety: Banner Light Curtains Principles of Operations" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>Machine Safety: Banner Light Curtains Principles of Operations</b><br>ช่อง Banner Engineering · ราว 4 นาที<br><a href="https://www.youtube.com/watch?v=KRP1hmwmsbI" target="_blank" rel="noopener">youtube.com/watch?v=KRP1hmwmsbI</a></p>
<p><b>ดูอะไร:</b> ดูว่าลำแสงที่ถูกบังทำให้เครื่องหยุดทันที ก่อนมือคนจะถึงจุดอันตราย</p>
<p><b>ดูแล้วตอบ:</b> เมื่อม่านแสงถูกบัง จอของเราต้องบอกอะไร และใครเป็นคนสั่งให้เครื่องกลับมาทำงานได้</p>
</div>
</div>

---

<!-- /video:KRP1hmwmsbI -->

<!-- video:AWrz6hwF5eE -->
## การบ้าน ดูวิดีโอ: High-Performance HMI Colors | Palettes and Inspiration

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/AWrz6hwF5eE" title="High-Performance HMI Colors | Palettes and Inspiration" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>High-Performance HMI Colors | Palettes and Inspiration</b><br>ช่อง RealPars · ราว 7 นาที<br><a href="https://www.youtube.com/watch?v=AWrz6hwF5eE" target="_blank" rel="noopener">youtube.com/watch?v=AWrz6hwF5eE</a></p>
<p><b>ดูอะไร:</b> สังเกตว่าสีแต่ละสีมีความหมายเดียวทั้งจอ ไม่ใช้สีเตือนเพื่อความสวย</p>
<p><b>ดูแล้วตอบ:</b> สถานะเตือนของเราใช้สี คำ และเสียงตรงกันทุกช่องทางแล้วหรือยัง ตรงไหนยังขัดกัน</p>
</div>
</div>

---

<!-- /video:AWrz6hwF5eE -->

<!-- video:1JnchSrDH1M -->
## การบ้าน ดูวิดีโอ: Alarm Management Overview

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/1JnchSrDH1M" title="Alarm Management Overview" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>Alarm Management Overview</b><br>ช่อง Yokogawa: Industrial Automation · ราว 3 นาที<br><a href="https://www.youtube.com/watch?v=1JnchSrDH1M" target="_blank" rel="noopener">youtube.com/watch?v=1JnchSrDH1M</a></p>
<p><b>ดูอะไร:</b> ฟังว่าสัญญาณเตือนที่มากเกินไปทำให้คนพลาดเรื่องสำคัญ</p>
<p><b>ดูแล้วตอบ:</b> สัญญาณเตือนแต่ละอันบนจอของเรา บอกให้คนหน้างานทำอะไรต่อ ถ้าไม่มีคำตอบ ควรเป็นสัญญาณเตือนไหม</p>
</div>
</div>

---

<!-- /video:1JnchSrDH1M -->

## สรุปท้ายคาบ (5 นาที)

```
s10 | กิจกรรม _/5 | มั่นใจ _/5 | ภารกิจ ____ ผล ____ | 13 ข้อ: PASS _ FAIL _ | ติด: ________ | คาบหน้าจะลอง: ________
```

<div class="cols">
<div>

**วันนี้ได้อะไร**

<div class="anim-in">
<p>ภารกิจตรวจ<b>ชื่อคำเตือน</b>ที่บอร์ดส่ง ภายในเวลา</p>
<p>ภาษาสถานะ: สี จังหวะ คำ เสียง ตรงกันทุกช่องทาง</p>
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
