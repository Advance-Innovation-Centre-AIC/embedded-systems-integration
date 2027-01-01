---
marp: true
theme: default
paginate: true
transition: fade
header: "ชุดเก่า ไม่ใช้อ้างอิง · [สไลด์ชุดปัจจุบัน](v2-s05.html) · [หน้าหลักคอร์ส](../index.html#s05)"
title: "คาบที่ 5 Eva Kit ส่งข้อมูลออกเน็ต: Embedded Systems Integration"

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
.five { display:grid; grid-template-columns:repeat(5,1fr); gap:10px; } .five figure { margin:0; } .five img { border-radius:8px; border:1px solid #cfd8dc; filter:none; width:100%; max-height:118px; object-fit:contain; background:#0d1117; } .five figcaption { font-size:.6em; line-height:1.28; } .five code { font-size:.8em; word-break:break-all; }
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

![bg right:44% vertical contain](img/ex/aiot-s10-03-connect-and-publish.webp)
![bg contain](img/guide/tls_status.webp)

# คาบ 05 Eva Kit ส่งข้อมูลออกเน็ต

## Wi-Fi → MQTT → MQTTs

> **`publish()` คืน True ยังไม่แปลว่าถึง ต้องดูฝั่งรับด้วย**

Embedded Systems Integration · คาบ 5 / 15

---

## วันนี้ทำอะไร: Eva Kit ส่งค่าขึ้น broker แล้วนับว่าถึงจริงกี่ใบ

<div class="five anim-in">
<figure><img src="img/ex/aiot-s02-01-wifi-first-connect.webp" alt="จอ Eva Kit แสดงสถานะต่อ Wi-Fi สำเร็จ เวลาที่ใช้ต่อ และ IP"><figcaption><b>กิจกรรม 1 ต่อ Wi-Fi ให้บอร์ดได้ IP</b><br><code>aiot-s02-01-wifi-first-connect</code><br>ใช้จริง: เครื่องวัดในห้องเย็นต้องออกเน็ตได้ก่อนจะส่งค่า</figcaption></figure>
<figure><img src="img/ex/aiot-s10-01-topic-design.webp" alt="จอต้นไม้ของ topic สีเขียว publish ได้ สีส้ม wildcard"><figcaption><b>กิจกรรม 2 ตั้งชื่อ topic และรูปข้อความ</b><br><code>aiot-s10-01-topic-design</code> · <code>aiot-s10-02-payload-shape</code><br>ใช้จริง: ห้องเย็นหลายสาขา อ่านชื่อ topic ก็รู้ว่าค่ามาจากสาขาไหน</figcaption></figure>
<figure><img src="img/ex/aiot-s10-03-connect-and-publish.webp" alt="จอ Eva Kit ไล่ป้ายสามขั้น WiFi broker publish เป็นสีเขียว"><figcaption><b>กิจกรรม 3 ส่งค่าขึ้น broker</b><br><code>aiot-s10-03-connect-and-publish</code><br>ใช้จริง: เปิดดูอุณหภูมิห้องเย็นจากมือถือ</figcaption></figure>
<figure><img src="img/ex/aiot-s10-06-sent-is-not-delivered.webp" alt="จอเทียบจำนวนที่ publish บอกว่าส่ง กับที่วนกลับมาจริง"><figcaption><b>กิจกรรม 4 รับคำสั่ง และนับว่าถึงจริงกี่ใบ</b><br><code>aiot-s10-04-subscribe-command</code> · <code>aiot-s10-06-sent-is-not-delivered</code><br>ใช้จริง: สั่งปั๊มจากไกล แล้วต้องรู้ว่าคำสั่งไปถึงจริง</figcaption></figure>
<figure><img src="img/guide/tls_status.webp" alt="หน้าตั้งค่าความปลอดภัยของ BENTO Scene ตารางสถานะ TLS"><figcaption><b>งานรวม ล็อกสายด้วย MQTTS</b><br>Scene ถังน้ำเล็ก (<code>tiny/</code>)<br>ใช้จริง: ข้อมูลถังน้ำในโรงงาน คนในวง Wi-Fi เดียวกันดักอ่านไม่ออก</figcaption></figure>
</div>

---

## วันนี้ทำอะไร: Eva Kit ส่งค่าขึ้น broker แล้วนับว่าถึงจริงกี่ใบ (ต่อ)

<div class="timeline">
<div style="flex:20;background:#546e7a"><b>0:00</b>คลิปเพื่อน<br>สุ่มถามสด</div>
<div style="flex:20;background:#8e24aa"><b>0:20</b>ปูพื้น<br>+ ลองเล่น</div>
<div style="flex:85;background:#2e7d32"><b>0:40</b>ลงมือ<br>กิจกรรม 1 → 4</div>
<div style="flex:10;background:#ff9f1c"><b>2:05</b>พัก</div>
<div style="flex:30;background:#c62828"><b>2:15</b>งานรวม<br>MQTTs</div>
<div style="flex:15;background:#37474f"><b>2:45</b>ด่าน<br>+ สรุป</div>
</div>

<p><b>สายโซ่ของคอร์ส:</b> เซนเซอร์ / I/O → Eva Kit → HMI บนบอร์ด → reTerminal → Scene ของอุตสาหกรรม (วันนี้อยู่ช่วง Eva Kit ส่งขึ้น broker)</p>

<div class="cols"><div class="c40">
<div class="shot"><img src="img/dots/s05/sent-vs-back.webp" alt="จอเทียบเลข publish บอกว่าสำเร็จ 10 กับเลขที่เดินทางกลับมาถึงจริง 10" style="max-height:150px"></div>
<div class="credit">ภาพจาก BENTO Emulator</div>
</div><div>
<div class="think"><b>ทำไม:</b> สมมติว่ารายงานบอกว่าส่งสำเร็จ แต่กราฟห้องเย็นหายไปช่วงหนึ่ง เพราะ <code>publish()</code> คืน True แปลแค่ว่าข้อความออกจากบอร์ดแล้ว และบนพอร์ตธรรมดา ใครในวง Wi-Fi ก็อ่านได้ วันนี้เราแก้ทั้งสองเรื่อง</div>
</div></div>

<div class="tip"><b>เริ่มตรงไหนก็ได้:</b> ชอบลงมือ เปิด <a href="https://ide.bentoedge.com/?example=aiot-s10-01-topic-design" target="_blank"><code>aiot-s10-01-topic-design</code></a> กด <b>Open in Python</b> แล้วกด <b>Program to Device</b> (บอร์ดมีปัญหา: <b>Run on Emulator</b>) · ชอบอ่านหลัก อ่านหน้า "broker ส่งต่อตามชื่อ topic" · ชอบดูตัวอย่าง ดูภาพซ้าย ส่ง 10 กลับมาจริง 10<br>ไม่มีบอร์ดหรือ Wi-Fi: กิจกรรม 2 รันบน Emulator ได้เลย กิจกรรม 3–4 และงานรวมทำหน้า "ถ้าบอร์ดหรือ Wi-Fi ไม่พร้อม" · ติดแล้วส่งข้อความหาโค้ชได้เลย</div>

---

<!-- _class: sec -->

<!-- nopic-ok: หน้าเปิดส่วน ปูพื้น (divider) -->

<div class="when">0:20 – 0:40 · ปูพื้น + ลองเล่น</div>

# ปูพื้นก่อนลงมือ: สองภาพที่ต้องมีในหัว

<div class="anim-in">
<table class="prep" style="width:100%;table-layout:fixed;border-collapse:collapse;font-size:.7em;line-height:1.3;color:#fff">
<thead><tr><th style="width:17%">ภาพ</th><th style="width:27%">โค้ชทำ (1 นาที)</th><th style="width:29%">ผู้เรียนลอง (3 นาที)</th><th style="width:27%">ได้อะไร</th></tr></thead>
<tbody>
<tr><td><b>1 broker ส่งต่อตามชื่อ topic</b></td><td>ทวนว่าคาบ 1 เราอ่าน topic กับ JSON ของ <code>tiny/tank</code> ใน Scene แล้ว ชี้ภาพ broker ของห้อง ถามว่า "ถ้า subscribe พื้นที่ของเพื่อน จะได้อะไร"</td><td>อ่านป้ายในภาพ: topic ของเราขึ้นต้นด้วย <code>bento/&lt;ผู้ใช้&gt;/</code> แล้วตอบว่าตัวรับที่ subscribe พื้นที่ของเพื่อนได้อะไร</td><td>รู้ว่าแต่ละคนมีพื้นที่ topic ของตัวเอง และ broker ของห้องต้องมีบัญชี</td></tr>
<tr><td><b>2 ส่งเมื่อเปลี่ยน + ส่งว่ายังอยู่</b></td><td>ถามห้องว่า "ค่านิ่งมานาน ปลายทางรู้ได้อย่างไรว่าบอร์ดยังอยู่"</td><td>เปิด <code>aiot-s12-04-heartbeat-and-alert</code> บน Emulator ดู beat เดินแม้ค่าไม่เปลี่ยน และ alert ขึ้นตอนข้ามเส้นแดง</td><td>ส่งเฉพาะตอนค่าเปลี่ยนได้ โดยปลายทางยังแยก "ค่านิ่ง" ออกจาก "บอร์ดดับ"</td></tr>
</tbody></table>
<p style="font-size:.8em;margin-top:.5em">รวมราว 8 นาที · เรื่องท่อเปิดกับท่อปิดผนึก (TLS) ย้ายไปเปิดงานรวม · วิดีโอ 3 เรื่องอยู่หน้า "การบ้าน"</p>
</div>

---

## broker ส่งต่อตามชื่อ topic ให้ทุกเครื่องที่แจ้งรับไว้

<div class="fig">
<svg viewBox="0 0 1100 400" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:250px" role="img" aria-label="Eva Kit publish ไป broker.bentoedge.com แล้ว broker ถ่ายสำเนาให้ผู้ที่ subscribe ตรง topic ในพื้นที่ที่มีสิทธิ์เท่านั้น">
<defs><g id="s04-env"><rect x="-24" y="-16" width="48" height="32" rx="4" fill="#fff" stroke="#ef6c00" stroke-width="3"/><path d="M-24 -16 L0 3 L24 -16" fill="none" stroke="#ef6c00" stroke-width="3"/></g></defs>
<g fill="none" stroke-width="3" stroke-dasharray="7 6"><path d="M222 200 H448" stroke="#90a4ae"/><path d="M692 180 L828 72" stroke="#90a4ae"/><path d="M692 200 H828" stroke="#90a4ae"/><path d="M692 220 L828 328" stroke="#cfd8dc"/></g>
<rect x="20" y="140" width="200" height="120" rx="16" fill="#e3f2fd" stroke="#1e88e5" stroke-width="4"/>
<rect x="38" y="160" width="70" height="46" rx="5" fill="#0d1117"/><path d="M46 174 h38 M46 185 h52 M46 196 h28" stroke="#30a46c" stroke-width="4"/>
<text x="166" y="186" font-size="22" font-weight="700" fill="#1565c0" text-anchor="middle">Eva Kit</text>
<text x="166" y="210" font-size="16" fill="#37474f" text-anchor="middle">eva-07</text>
<text x="120" y="244" font-size="16" fill="#37474f" text-anchor="middle">publish</text>
<text x="335" y="228" font-size="13" font-family="monospace" fill="#e65100" text-anchor="middle">bento/&lt;ผู้ใช้&gt;/</text><text x="335" y="246" font-size="13" font-family="monospace" fill="#e65100" text-anchor="middle">eva-07/telemetry</text>
<rect x="450" y="120" width="240" height="160" rx="18" fill="#ede7f6" stroke="#5e35b1" stroke-width="4"/><g opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="0;0;1;0;0" keyTimes="0;0.35;0.40;0.45;1"/><rect x="443" y="113" width="254" height="174" rx="22" fill="none" stroke="#7e57c2" stroke-width="8"/></g>
<g text-anchor="middle"><text x="570" y="176" font-size="19" font-weight="700" fill="#4527a0">broker.bentoedge.com</text><text x="570" y="204" font-size="16" fill="#37474f">TLS พอร์ต 8886</text><text x="570" y="232" font-size="16" fill="#37474f">ต้องมีบัญชี</text><text x="570" y="258" font-size="16" fill="#37474f">ถ่ายสำเนาตาม topic</text></g>
<g text-anchor="middle">
<rect x="830" y="20" width="260" height="104" rx="14" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/><g opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.74;0.76;0.95;1"/><rect x="830" y="20" width="260" height="104" rx="14" fill="#e8f5e9" stroke="#2e7d32" stroke-width="3"/></g>
<text x="960" y="50" font-size="17" font-weight="700" fill="#e65100">MQTT Explorer บนโน้ตบุ๊ก</text>
<text x="960" y="76" font-size="13" font-family="monospace" fill="#37474f">subscribe bento/&lt;ผู้ใช้&gt;/eva-07/#</text>
<text x="960" y="106" font-size="15" font-weight="700" fill="#2e7d32" opacity="0">ได้รับแล้ว<animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.75;0.76;0.95;1"/></text>
<rect x="830" y="150" width="260" height="104" rx="14" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/><g opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.74;0.76;0.95;1"/><rect x="830" y="150" width="260" height="104" rx="14" fill="#e8f5e9" stroke="#2e7d32" stroke-width="3"/></g>
<text x="960" y="180" font-size="17" font-weight="700" fill="#e65100">ตัวรับอีกตัวของฉัน</text>
<text x="960" y="206" font-size="13" font-family="monospace" fill="#37474f">subscribe bento/&lt;ผู้ใช้&gt;/+/telemetry</text>
<text x="960" y="236" font-size="15" font-weight="700" fill="#2e7d32" opacity="0">ได้รับแล้ว<animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.75;0.76;0.95;1"/></text>
<rect x="830" y="280" width="260" height="104" rx="14" fill="#eceff1" stroke="#b0bec5" stroke-width="3"/>
<text x="960" y="310" font-size="17" font-weight="700" fill="#607d8b">บัญชีของเพื่อน</text>
<text x="960" y="336" font-size="13" font-family="monospace" fill="#607d8b">subscribe bento/&lt;ผู้ใช้เพื่อน&gt;/#</text>
<text x="960" y="366" font-size="15" fill="#78909c">ไม่ใช่พื้นที่ของเขา ไม่ได้อะไรเลย</text>
</g>
<g opacity="0"><use href="#s04-env"/><text y="-24" font-size="15" font-family="monospace" fill="#e65100" text-anchor="middle">{"count":7}</text><animateMotion dur="6s" repeatCount="indefinite" path="M222 200 H448" keyPoints="0;0;1;1" keyTimes="0;0.05;0.35;1" calcMode="linear"/><animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.04;0.05;0.35;0.37;1"/></g>
<g opacity="0"><use href="#s04-env"/><animateMotion dur="6s" repeatCount="indefinite" path="M692 182 L828 74" keyPoints="0;0;1;1" keyTimes="0;0.45;0.74;1" calcMode="linear"/><animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.44;0.45;0.74;0.76;1"/></g>
<g opacity="0"><use href="#s04-env"/><animateMotion dur="6s" repeatCount="indefinite" path="M692 200 H828" keyPoints="0;0;1;1" keyTimes="0;0.45;0.74;1" calcMode="linear"/><animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.44;0.45;0.74;0.76;1"/></g>
</svg>
</div>

<div class="cols"><div class="c40">
<div class="shot"><img src="img/dots/s05/topic-publish-own.webp" alt="จอต้นไม้ของ topic แถว publish ได้ทั้งสี่ขึ้นต้นด้วย bento ตามด้วยชื่อผู้ใช้ (ปิดด้วยแถบดำ)" style="max-height:120px"></div>
<div class="credit">ภาพจาก BENTO Emulator · aiot-s10-01-topic-design</div>
</div><div>

วันนี้บอร์ดส่งไปที่ broker ของห้อง ที่ทุกคนมีบัญชีและพื้นที่ topic ของตัวเอง · ส่งนอกพื้นที่ของเรา ข้อความถูกทิ้งเงียบ ๆ

</div></div>

<div class="tip"><b>ทวนคาบ 1:</b> สะกด topic ผิดตัวเดียว ข้อความไปที่อื่นโดยไม่มีอะไรเตือน · retained ใช้กับสถานะเท่านั้น ห้ามใช้กับคำสั่ง · JSON ถึง Scene ไม่เกิน 255 ไบต์ (อักษรไทยตัวละ 3 ไบต์)<br><b>กฎของวันนี้:</b> ส่งเมื่อค่าเปลี่ยน และส่ง heartbeat ตามรอบเวลาด้วย ปลายทางจึงแยก "ค่านิ่ง" ออกจาก "บอร์ดดับ" ได้</div>

---

## ลองเล่น: heartbeat กับ alert เดินคนละ timer

<div class="think"><b>ทายก่อนรัน:</b> ถ้าค่าไม่ขยับเลยสิบวินาที บอร์ดจะส่งอะไรออกไปบ้างไหม</div>

<div class="shot"><img src="img/steps/s05/open-heart.webp" alt="BENTO IDE: เลข 1 การ์ด PSoC Edge Eval Kit ในหน้า Welcome · เลข 2 ลิงก์ตัวอย่างบนหน้านี้ · เลข 3 ปุ่ม Open in Python" style="max-height:340px"></div>
<div class="credit">ภาพจาก BENTO IDE · เลขในภาพ = เลขขั้น</div>

<div class="play" style="display:block">
<ol class="steps">
<li><span>IDE: หน้า <b>Welcome</b> คลิกการ์ด <b>PSoC Edge Eval Kit</b></span></li>
<li><span>Chrome: คลิกลิงก์สีน้ำเงินนี้ <a href="https://ide.bentoedge.com/?example=aiot-s12-04-heartbeat-and-alert" target="_blank" style="color:#0b57d0;text-decoration:underline"><code>aiot-s12-04-heartbeat-and-alert</code></a></span></li>
<li><span>IDE: กด <b>Open in Python</b> มุมขวาล่างของหน้าต่างตัวอย่าง</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> หน้าต่างตัวอย่างปิด โค้ดขึ้นในแท็บ <b>Python</b></div>
</div>
<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> ครั้งแรกที่เปิด IDE ต้องกดยอมรับหน้า EULA ก่อน</div>

---

## ลองเล่น: heartbeat กับ alert เดินคนละ timer (ต่อ)

<div class="play" style="grid-template-columns:1.2fr 1fr">
<div>
<div class="shot"><img src="img/steps/s05/h-run.webp" alt="BENTO IDE และจอจำลอง: เลข 4 ปุ่ม Program to Device · เลข 5 ช่อง beat · เลข 6 ช่อง alert · เลข 7 ปุ่มเปิด Console" style="max-height:420px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 3">
<li><span>IDE: กด <b>Program to Device</b> แถบบนซ้าย (ไฟล์นี้ไม่ต่อเน็ต) · บอร์ดมีปัญหา: <b>▶ Run on Emulator</b></span></li>
<li><span>จอ Eva Kit (ภาพ: Emulator): ดูเลข <b>beat</b> เดินตามรอบเวลา แม้ค่าไม่เปลี่ยน</span></li>
<li><span>จอ Eva Kit (ภาพ: Emulator): ดูเลข <b>alert</b> ขึ้นเฉพาะตอนค่าข้ามเส้นแดง ข้ามซ้ำเร็วเกินไปจะถูก <b>กลั้นไว้</b></span></li>
<li><span>จอ Eva Kit (ภาพ: Emulator): แตะปุ่มเขียวมุมขวาล่าง เปิดลิ้นชัก Console ดูทุกใบที่ส่งออกจริง</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> beat มาเรื่อย ๆ ส่วน alert มาเป็นครั้งคราว ภาพนี้จบที่ beat 2 · alert 1 · กลั้นไว้ 1</div>
</div>
</div>

---

<!-- _class: sec -->

<!-- nopic-ok: หน้าเปิดส่วน กิจกรรม (divider) -->

<div class="when">0:40 – 2:05 · ลงมือ กิจกรรม 1 → 4</div>

# กิจกรรมของวันนี้

<div class="lead">ทำคนเดียวได้ทุกกิจกรรม กิจกรรม 3–4 ต้องเห็นข้อความของตัวเองที่ตัวรับ และส่งสำเนาเข้า <code>class/&lt;รหัสรุ่น&gt;/</code> ให้โค้ชเห็นบนจอรวม</div>

<div class="flow"><b>กิจกรรม 1<br>Wi-Fi</b><i>→</i><b>กิจกรรม 2<br>topic + payload</b><i>→</i><b>กิจกรรม 3<br>publish</b><i>→</i><b>กิจกรรม 4<br>subscribe + echo</b><i>→</i><b>งานรวม<br>MQTTs</b></div>

<div class="budget"><span>ชื่ออุปกรณ์ <b>eva-&lt;เลขโต๊ะ&gt;</b></span><span>broker <b>broker.bentoedge.com</b> TLS <b>8886</b></span><span>ชื่อผู้ใช้ <b>/me</b> รหัสผ่านบนบัตร</span><span>topic <b>bento/&lt;ชื่อผู้ใช้&gt;/eva-&lt;เลขโต๊ะ&gt;/…</b></span><span>ติดขัด: ใบงานข้อ 8</span></div>

<div class="chal"><b>ท้าทาย:</b> payload ของหน้างานใครเล็กที่สุด แต่เพื่อนอ่านแล้วเข้าใจทุกคีย์โดยไม่ต้องถาม?</div>

---

## กิจกรรม 1 ขั้น 1: ต่อ Wi-Fi ครั้งแรก เปิดไฟล์และใส่ Wi-Fi

<div class="think"><b>ทายก่อนรัน:</b> ระหว่างบอร์ดกำลังต่อ Wi-Fi จอจะขยับหรือนิ่ง</div>

<div class="shot"><img src="img/dots/s05/wifi-status.webp" alt="จอสถานะต่อสำเร็จ เวลาที่ใช้ต่อ 2204 ms ชื่อ Wi-Fi และช่อง IP ถูกปิดไว้" style="max-height:300px"></div>
<div class="credit">ภาพจาก BENTO Emulator · aiot-s02-01-wifi-first-connect หลังต่อสำเร็จ (ชื่อ Wi-Fi และ IP ถูกปิดไว้) · แถวสถานะกับเวลา (ms) ขึ้นเมื่อการต่อจบแล้ว</div>

---

## กิจกรรม 1 ขั้น 1: ต่อ Wi-Fi ครั้งแรก เปิดไฟล์และใส่ Wi-Fi (ต่อ)

<div class="shot"><img src="img/steps/s05/open-wifi.webp" alt="BENTO IDE: เลข 1 การ์ด PSoC Edge Eval Kit ในหน้า Welcome · เลข 2 ลิงก์ตัวอย่างบนหน้านี้ · เลข 3 ปุ่ม Open in Python" style="max-height:340px"></div>
<div class="credit">ภาพจาก BENTO IDE · เลขในภาพ = เลขขั้น</div>

<div class="play" style="display:block">
<ol class="steps">
<li><span>IDE: หน้า <b>Welcome</b> คลิกการ์ด <b>PSoC Edge Eval Kit</b></span></li>
<li><span>Chrome: คลิกลิงก์สีน้ำเงินนี้ <a href="https://ide.bentoedge.com/?example=aiot-s02-01-wifi-first-connect" target="_blank" style="color:#0b57d0;text-decoration:underline"><code>aiot-s02-01-wifi-first-connect</code></a></span></li>
<li><span>IDE: กด <b>Open in Python</b> มุมขวาล่างของหน้าต่างตัวอย่าง</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> แท็บ Python บรรทัด 1 คือ <code># 01_wifi_first_connect.py</code></div>
</div>
<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> ขึ้น "No examples match" รอ 2-7 วินาทีให้ตัวอย่างโหลดแล้วดูอีกครั้ง</div>

---

## กิจกรรม 1 ขั้น 1: ต่อ Wi-Fi ครั้งแรก เปิดไฟล์และใส่ Wi-Fi (ต่อ 2)

<div class="play" style="grid-template-columns:1.5fr 1fr">
<div>
<div class="shot"><img src="img/steps/s05/eva-wifi-4-5.webp" alt="จอ Eva Kit จริง: เลข 4 เลขเฟิร์มแวร์ข้างคำว่า Make Anything. · เลข 5 ลูกศรปัดแถวการ์ด · เลข 7 ปุ่ม Scan" style="max-height:330px"></div>
<div class="credit">ภาพจากจอ Eva Kit จริง (หน้าแรก v1.13.4 · หน้า Wi-Fi v1.13.3) · การ์ด Wi-Fi Setting อยู่ทางขวา ปัดจึงเห็น</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 3">
<li><span>บอร์ด: อ่านเลขเฟิร์มแวร์มุมซ้ายบน ต้อง <b>v1.13.4</b> ขึ้นไป (ต่ำกว่านั้นแจ้งโค้ชให้อัปเดตก่อน)</span></li>
<li><span>บอร์ด: ปัดแถวการ์ดล่างจอ จากขวาไปซ้าย</span></li>
<li><span>บอร์ด: แตะการ์ด <b>Wi-Fi Setting</b></span></li>
<li><span>บอร์ด: แตะปุ่ม <b>Scan</b> ด้านล่างซ้าย</span></li>
</ol>
<div class="tip">วงที่ใช้: Hotspot มือถือของทีม หรือวงที่โค้ชบอก</div>
<div class="shot"><img src="img/steps/s05/eva-wifi-6.webp" alt="จอ Eva Kit จริง: เลข 6 การ์ด Wi-Fi Setting ในแถวการ์ด" style="max-height:170px"></div>
</div>
</div>

---

## กิจกรรม 1 ขั้น 1: ต่อ Wi-Fi ครั้งแรก เปิดไฟล์และใส่ Wi-Fi (ต่อ 3)

<div class="play" style="grid-template-columns:1.5fr 1fr">
<div>
<div class="shot"><img src="img/steps/s05/eva-wifi-6-9.webp" alt="จอ Eva Kit จริง: เลข 8 ชื่อวงในรายการ · เลข 9 ปุ่ม Connect · เลข 10 ช่องรหัสผ่าน · เลข 11 ปุ่มเครื่องหมายถูก" style="max-height:430px"></div>
<div class="credit">ภาพจากจอ Eva Kit จริง · ซ้ายก่อนแตะ Connect ขวาหลังแตะ · ชื่อวงและ IP ถูกปิดไว้</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 7">
<li><span>บอร์ด: แตะชื่อวงที่จะใช้ในรายการ</span></li>
<li><span>บอร์ด: แตะปุ่ม <b>Connect</b> ใต้ตารางด้านขวา</span></li>
<li><span>บอร์ด: พิมพ์รหัสของวงในช่อง <b>Enter password</b></span></li>
<li><span>บอร์ด: แตะปุ่มเครื่องหมายถูกสีเขียว</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 1 ขั้น 1: ต่อ Wi-Fi ครั้งแรก เปิดไฟล์และใส่ Wi-Fi (ต่อ 4)

<div class="shot"><img src="img/steps/s05/w-lines.webp" alt="ตัวแก้โค้ดของ BENTO IDE: เลข 12 บรรทัด 17 WIFI_SSID · เลข 13 บรรทัด 18 WIFI_PASS" style="max-height:200px"></div>
<div class="credit">ภาพจาก BENTO IDE · บรรทัด 17 และ 18</div>

<div class="play" style="display:block">
<ol class="steps" style="counter-reset:st 11">
<li><span>IDE: บรรทัด 17 พิมพ์ชื่อวงนั้นใน <code>WIFI_SSID</code></span></li>
<li><span>IDE: บรรทัด 18 พิมพ์รหัสของวงนั้นใน <code>WIFI_PASS</code></span></li>
</ol>
<div class="see"><b>ผ่านเมื่อ</b> บรรทัด 17 กับ 18 เป็นของ Wi-Fi ที่บอร์ดใช้แล้ว (ตั้งบนจอบอร์ดแล้วก็ยังต้องใส่ เพราะไฟล์สั่งต่อ Wi-Fi เองด้วยค่าสองบรรทัดนี้)<br><b>ไม่มีบอร์ดหรือ Wi-Fi:</b> ทำขั้น 1 ถึง 3 แล้วไปหน้า "ถ้าบอร์ดหรือ Wi-Fi ไม่พร้อม"</div>
</div>
<div class="warn">รหัส Wi-Fi พิมพ์ลงไฟล์เฉพาะตอนรัน แล้วแก้กลับเป็นตัวยึดเดิมของไฟล์นั้นก่อนเก็บ ห้ามติดไปในงานที่ส่ง คลิป ภาพหน้าจอ หรือแชตกลุ่ม</div>

---

## กิจกรรม 1 ขั้น 2: รัน อ่านผล และเก็บกวาด

<div class="boardcheck" style="background:#fff3e0;border-left:6px solid #ef6c00;border-radius:6px;padding:.1em .5em;margin:.1em 0;font-size:.6em"><b>เช็กก่อนต่อ:</b> จอบอร์ด › BENTO Playground ยังมีโปรแกรมเก่า? ลบก่อน (ถังขยะ › Tap again)</div>

<div class="shot"><img src="img/steps/s05/w-conn-1.webp" alt="BENTO IDE: เลข 1 แท็บ Python" style="max-height:100px"></div>
<div class="shot"><img src="img/steps/s05/w-conn-2.webp" alt="BENTO IDE: เลข 2 ปุ่ม Connect" style="max-height:100px"></div>
<div class="credit">ภาพจาก BENTO IDE · มุมบนของหน้า</div>

<div class="play" style="display:block">
<ol class="steps">
<li><span>IDE: กดแท็บ <b>Python</b> แถบบน</span></li>
<li><span>IDE: กดปุ่ม <b>Connect</b> มุมขวาบน</span></li>
</ol>
</div>
<div class="tip">อยู่แท็บ Blocks ปุ่ม Program to Device จะขึ้น "No code to program" · ต่ออยู่แล้วข้ามขั้น 2 ถึง 4</div>

---

## กิจกรรม 1 ขั้น 2: รัน อ่านผล และเก็บกวาด (ต่อ)

<div class="play" style="grid-template-columns:1.2fr 1fr">
<div>
<div class="shot"><img src="img/steps/s05/w-conn-34.webp" alt="หน้าต่างเลือกพอร์ตของ Chrome: เลข 3 แถว KitProg3 · เลข 4 ปุ่ม Connect" style="max-height:440px"></div>
<div class="credit">ภาพจาก Chrome · ชื่อเว็บถูกปิดไว้</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 2">
<li><span>Chrome: คลิกแถว <b>KitProg3</b> ในหน้าต่างเลือกพอร์ต</span></li>
<li><span>Chrome: กดปุ่ม <b>Connect</b> ของหน้าต่างนั้น</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 1 ขั้น 2: รัน อ่านผล และเก็บกวาด (ต่อ 2)

<div class="play" style="grid-template-columns:1fr 1fr">
<div>
<div class="shot"><img src="img/steps/s05/w-replace.webp" alt="หน้าต่าง Replace ของ BENTO IDE: เลข 6 ปุ่ม Replace" style="max-height:230px"></div>
<div class="shot"><img src="img/steps/s05/w-run.webp" alt="BENTO IDE และจอตัวอย่าง: เลข 5 ปุ่ม Program to Device · เลข 7 แถวสถานะ · เลข 8 เวลาที่ใช้ต่อ ms และ IP" style="max-height:250px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator · ชื่อโปรแกรมในหน้าต่าง Replace ของคุณจะต่างกัน</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>IDE: กด <b>Program to Device</b></span></li>
<li><span>IDE: ถ้าขึ้นหน้าต่าง <b>Replace … on the board?</b> กด <b>Replace</b> (ไม่ขึ้นก็ข้าม · โปรแกรม C บนบอร์ด: ไฟล์โปรเจกต์นั้นถูกลบ)</span></li>
<li><span>Eva Kit: รอป้าย "กำลังต่อ" สีส้ม แล้วจอนิ่ง (บูตแรกราว 40 วินาที · OPTIGA TIMEOUT ไม่ใช่ error ของคุณ)</span></li>
<li><span>จอ Eva Kit: จดเวลาที่ใช้ต่อ (ms) และ IP (ต่ออยู่แล้วได้ 0 ms ปกติ)</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 1 ขั้น 2: รัน อ่านผล และเก็บกวาด (ต่อ 3)

<div class="shot"><img src="img/steps/s05/w-revert.webp" alt="ตัวแก้โค้ดของ BENTO IDE: เลข 9 บรรทัด 18 WIFI_PASS" style="max-height:130px"></div>
<div class="credit">ภาพจาก BENTO IDE</div>

<div class="play" style="display:block">
<ol class="steps" style="counter-reset:st 8">
<li><span>IDE: บรรทัด 18 แก้รหัสกลับเป็นตัวยึดเดิมของไฟล์ทันที</span></li>
</ol>
<div class="see"><b>ผ่านเมื่อ</b> จอบอร์ดจริงแสดง IP ของวงห้อง (ไม่ใช่ <code>0.0.0.0</code>) และเวลาที่ใช้ต่อ และสำเนาบน IDE ไม่มีรหัสจริงค้าง<br><b>ไม่มีบอร์ดหรือ Wi-Fi:</b> ดูภาพจอของขั้น 8 แล้วไปหน้า "ถ้าบอร์ดหรือ Wi-Fi ไม่พร้อม"</div>
</div>
<div class="shot"><img src="img/dots/s05/wifi-title.webp" alt="หัวจอ ต่อ WiFi ครั้งแรกของคาบนี้" style="max-height:110px"></div>
<div class="credit">เช็กว่ารันถูกไฟล์: หัวจอขึ้น "ต่อ WiFi ครั้งแรกของคาบนี้"</div>

---

## กิจกรรม 1 ขั้น 2: รัน อ่านผล และเก็บกวาด (ต่อ 3)

<div class="shot"><img src="img/dots/s05/wifi-returned.webp" alt="บรรทัด กลับมาแล้ว connect() คืนค่า True และ is_connected() ตอบว่า True" style="max-height:160px"></div>
<div class="credit">ภาพจาก BENTO Emulator · aiot-s02-01-wifi-first-connect</div>
<p style="font-size:.78em"><b>ทำไมถึงเห็นแบบนี้:</b> บรรทัด "กลับมาแล้ว - connect() คืนค่า True" ขึ้นหลังการต่อจบเท่านั้น ระหว่างรอจอจึงนิ่ง</p>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> จอนิ่งได้ถึงราว 85 วินาที ยังไม่ได้ค้าง รอก่อน · การ์ด Wi-Fi ขึ้น Authentication Failed คือรหัสผิด Network Not Found คืออยู่นอกระยะ · ตอนยังไม่ต่อ <code>wifi.ip()</code> คืน <code>"0.0.0.0"</code> ซึ่ง <code>if</code> ถือว่าจริง</div>

---

## กิจกรรม 2 ขั้น 1: ตั้งชื่อ topic ก่อนส่ง

<div class="think"><b>ทายก่อนรัน:</b> ถ้าใส่ <code>#</code> ตอน publish ใครจะได้รับข้อความนั้น</div>

<div class="shot"><img src="img/dots/s05/topic-subscribe-only.webp" alt="การ์ดส้ม SUBSCRIBE เท่านั้น ห้ามใส่ใน publish พร้อม wildcard สองแถว (ชื่อผู้ใช้ปิดด้วยแถบดำ)" style="max-height:200px"></div>
<div class="credit">ภาพจาก BENTO Emulator · aiot-s10-01-topic-design: จอเขียนไว้เองว่า wildcard ใช้ตอน subscribe เท่านั้น</div>

---

## กิจกรรม 2 ขั้น 1: ตั้งชื่อ topic ก่อนส่ง (ต่อ)

<p><b>ก่อนเริ่ม</b> เตรียมชื่อผู้ใช้ของฉันจากหน้า <code>broker.bentoedge.com/me</code> · ไฟล์นี้ไม่ต่อเน็ต</p>

<div class="shot"><img src="img/steps/s05/open-topic.webp" alt="BENTO IDE: เลข 1 การ์ด PSoC Edge Eval Kit ในหน้า Welcome · เลข 2 ลิงก์ตัวอย่างบนหน้านี้ · เลข 3 ปุ่ม Open in Python" style="max-height:340px"></div>
<div class="credit">ภาพจาก BENTO IDE · เลขในภาพ = เลขขั้น</div>

<div class="play" style="display:block">
<ol class="steps">
<li><span>IDE: หน้า <b>Welcome</b> คลิกการ์ด <b>PSoC Edge Eval Kit</b></span></li>
<li><span>Chrome: คลิกลิงก์สีน้ำเงินนี้ <a href="https://ide.bentoedge.com/?example=aiot-s10-01-topic-design" target="_blank" style="color:#0b57d0;text-decoration:underline"><code>aiot-s10-01-topic-design</code></a></span></li>
<li><span>IDE: กด <b>Open in Python</b> มุมขวาล่างของหน้าต่างตัวอย่าง</span></li>
</ol>
</div>

---

## กิจกรรม 2 ขั้น 1: ตั้งชื่อ topic ก่อนส่ง (ต่อ 2)

<div class="shot"><img src="img/steps/s05/t-edit.webp" alt="BENTO IDE: เลข 4 บรรทัด 16 USERNAME · เลข 5 ปุ่ม Program to Device" style="max-height:170px"></div>
<div class="credit">ภาพจาก BENTO IDE</div>

<div class="play" style="display:block">
<ol class="steps" style="counter-reset:st 3">
<li><span>IDE: บรรทัด 16 พิมพ์ชื่อผู้ใช้ของฉันใน <code>USERNAME</code> (<code>ROOT = "bento"</code> ตั้งให้แล้ว)</span></li>
<li><span>IDE: กด <b>Program to Device</b> · บอร์ดมีปัญหา: <b>▶ Run on Emulator</b></span></li>
</ol>
</div>

---

## กิจกรรม 2 ขั้น 1: ตั้งชื่อ topic ก่อนส่ง (ต่อ 3)

<div class="play" style="grid-template-columns:1.2fr 1fr">
<div>
<div class="shot"><img src="img/steps/s05/t-screen.webp" alt="จอต้นไม้ของ topic: เลข 6 การ์ดเขียว publish ได้ · เลข 7 การ์ดส้ม wildcard" style="max-height:380px"></div>
<div class="credit">ภาพจาก BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 5">
<li><span>จอ Eva Kit (ภาพ: Emulator): ดูการ์ดเขียว topic ที่ publish ได้</span></li>
<li><span>จอ Eva Kit (ภาพ: Emulator): ดูการ์ดส้ม แล้วเขียน topic 4 ตัวของหน้างาน และ wildcard 2 ตัวลงใบงาน</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> การ์ดเขียว 4 แถว <code>telemetry · event · status · command</code> การ์ดส้ม 2 แถว · <b>ผ่านเมื่อ</b> ใบงานมี topic ครบ 4 ตัว</div>
</div>
</div>
<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> จอขึ้นแต่ชื่อผู้ใช้ตัวยึด แปลว่ายังไม่ได้แก้บรรทัด 16 หรือลืมกด <b>Program to Device</b> · wildcard ใช้ตอน subscribe เท่านั้น</div>

---

## กิจกรรม 2 ขั้น 2: ตั้งรูปข้อความ (payload) แล้วแก้ให้เป็นของหน้างาน

<div class="shot"><img src="img/steps/s05/open-payload.webp" alt="BENTO IDE: เลข 1 การ์ด PSoC Edge Eval Kit ในหน้า Welcome · เลข 2 ลิงก์ตัวอย่างบนหน้านี้ · เลข 3 ปุ่ม Open in Python" style="max-height:340px"></div>
<div class="credit">ภาพจาก BENTO IDE · เลขในภาพ = เลขขั้น</div>

<div class="play" style="display:block">
<ol class="steps">
<li><span>IDE: หน้า <b>Welcome</b> คลิกการ์ด <b>PSoC Edge Eval Kit</b></span></li>
<li><span>Chrome: คลิกลิงก์สีน้ำเงินนี้ <a href="https://ide.bentoedge.com/?example=aiot-s10-02-payload-shape" target="_blank" style="color:#0b57d0;text-decoration:underline"><code>aiot-s10-02-payload-shape</code></a></span></li>
<li><span>IDE: กด <b>Open in Python</b> มุมขวาล่างของหน้าต่างตัวอย่าง</span></li>
</ol>
</div>
<p>ไฟล์นี้ไม่ต่อเน็ต รันได้ทันที</p>

---

## กิจกรรม 2 ขั้น 2: ตั้งรูปข้อความ (payload) แล้วแก้ให้เป็นของหน้างาน (ต่อ)

<div class="play" style="grid-template-columns:1.2fr 1fr">
<div>
<div class="shot"><img src="img/steps/s05/p-edit.webp" alt="BENTO IDE และจอ payload: เลข 4 บรรทัด 22 USERNAME · เลข 5 ปุ่ม Program to Device · เลข 6 แท่งขนาดไบต์สามแบบ" style="max-height:430px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator · จอในภาพถ่ายตอน <code>USERNAME</code> = <code>myta</code>: ใบพอดี 54 ไบต์ ใบหลวม 70 ไบต์ ของเราต่างได้ตามความยาวชื่อ</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 3">
<li><span>IDE: บรรทัด 22 พิมพ์ชื่อผู้ใช้ใน <code>USERNAME</code> (อังกฤษสั้น ๆ)</span></li>
<li><span>IDE: กด <b>Program to Device</b> · บอร์ดมีปัญหา: <b>▶ Run on Emulator</b></span></li>
<li><span>จอ Eva Kit (ภาพ: Emulator): จดขนาดไบต์ของแท่งทั้งสาม</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 2 ขั้น 2: ตั้งรูปข้อความ (payload) แล้วแก้ให้เป็นของหน้างาน (ต่อ 2)

<div class="play" style="grid-template-columns:1.2fr 1fr">
<div>
<div class="shot"><img src="img/steps/s05/p-edit2.webp" alt="BENTO IDE และจอ payload: เลข 7 บรรทัด 49 · เลข 8 บรรทัด 51 · เลข 9 ปุ่ม Program to Device · เลข 10 ขนาดใบพอดี" style="max-height:430px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator · โค้ดหลังแก้แล้ว</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 6">
<li><span>IDE: บรรทัด 49 พิมพ์ต่อท้าย <code>"temp_c": 25.5,</code> (ห้ามลบ <code>count</code> บรรทัดล่าง ๆ ยังอ่าน)</span></li>
<li><span>IDE: บรรทัด 51 แก้ <code>"s"</code> เป็น <code>"C"</code></span></li>
<li><span>IDE: กด <b>Program to Device</b> อีกครั้ง</span></li>
<li><span>จอ Eva Kit (ภาพ: Emulator): จดขนาดใหม่ลงตาราง 4 แถวของใบงาน</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> หลังเติมอุณหภูมิ ใบพอดีหนัก 70 ไบต์ เท่าใบหลวม แต่บอกได้ 5 อย่าง ใบหลวมบอกแค่ 2 อย่าง<br><b>ผ่านเมื่อ</b> ตารางครบ 4 แถว พร้อมขนาดไบต์ที่อ่านจากจอ</div>
</div>
</div>
<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> <code>"25.5"</code> ที่มีเครื่องหมายคำพูดเป็นสตริง dashboard วาดกราฟไม่ได้ · Terminal ขึ้น <code>KeyError: count</code> แปลว่าลบ <code>count</code> ไป</div>

---

## สายโซ่ของวันนี้: Eva Kit ขึ้นโบรกเกอร์กลาง แบบการ์ด "ห้องร่วม" ของ Scene

<div class="cols">
<div class="c55">
<div class="fig">
<svg viewBox="0 0 620 400" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:340px" role="img" aria-label="สายโซ่ ลูกบิดและปุ่ม ไป Eva Kit ไป broker.bentoedge.com ซึ่งส่งต่อให้ MQTT Explorer และ Scene วันนี้ทำช่วง Eva Kit ถึงโบรกเกอร์">
<g text-anchor="middle">
<rect x="10" y="40" width="130" height="80" rx="12" fill="#f1f8e9" stroke="#7cb342" stroke-width="3"/>
<text x="75" y="74" font-size="17" font-weight="700" fill="#33691e">I/O</text><text x="75" y="98" font-size="14" fill="#37474f">ลูกบิด ปุ่ม ไมค์</text>
<rect x="10" y="170" width="130" height="90" rx="12" fill="#e3f2fd" stroke="#1e88e5" stroke-width="4"/>
<text x="75" y="206" font-size="19" font-weight="700" fill="#1565c0">Eva Kit</text><text x="75" y="230" font-size="13" fill="#37474f">จอของบอร์ด (L2)</text><text x="75" y="248" font-size="13" fill="#37474f">TERMINAL (L4)</text>
<rect x="225" y="160" width="190" height="110" rx="16" fill="#ede7f6" stroke="#5e35b1" stroke-width="4"/>
<text x="320" y="200" font-size="16" font-weight="700" fill="#4527a0">broker.bentoedge.com</text><text x="320" y="224" font-size="14" fill="#37474f">โบรกเกอร์กลาง</text><text x="320" y="246" font-size="14" fill="#37474f">TLS พอร์ต 8886</text>
<rect x="470" y="70" width="140" height="80" rx="12" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/>
<text x="540" y="104" font-size="15" font-weight="700" fill="#e65100">MQTT Explorer</text><text x="540" y="126" font-size="13" fill="#37474f">โน้ตบุ๊ก (ตัวรับ)</text>
<rect x="470" y="280" width="140" height="80" rx="12" fill="#ede7f6" stroke="#5e35b1" stroke-width="3"/>
<text x="540" y="314" font-size="15" font-weight="700" fill="#4527a0">BENTO Scene</text><text x="540" y="336" font-size="13" fill="#37474f">หน้างาน (L1)</text>
</g>
<g fill="none" stroke="#90a4ae" stroke-width="3"><path d="M75 120 V168"/><path d="M415 200 L468 120"/><path d="M415 235 L468 310" stroke-dasharray="7 6"/></g>
<path d="M142 215 H222" fill="none" stroke="#2e7d32" stroke-width="6"/>
<rect x="138" y="150" width="90" height="26" rx="13" fill="#2e7d32"/><text x="183" y="168" font-size="14" font-weight="700" fill="#fff" text-anchor="middle">วันนี้</text>
<g><animateMotion dur="2.4s" repeatCount="indefinite" path="M142 215 H222"/><circle r="7" fill="#1b5e20" stroke="#fff" stroke-width="2"/></g>
<text x="480" y="390" font-size="13" fill="#607d8b">เส้นประ: Scene ต่อแบบนี้ในคาบ 9</text>
</svg>
</div>
</div>
<div>
<div class="shot"><img src="img/steps/s09/s09-modes-3-room.webp" alt="หน้าต่างตัวช่วยตั้งค่าของ BENTO Scene คำถาม จะใช้แบบไหน การ์ดห้องร่วมถูกเลือก เลข 1" style="max-height:280px"></div>
<div class="credit">ภาพจาก BENTO Scene · ตัวช่วยตั้งค่า การ์ด ③ ห้องร่วม (เลข 1 ในภาพคือขั้นที่ 1 ของหน้านั้น ไม่ใช่เลขการ์ด)</div>
</div>
</div>

<div class="tip"><b>ดูเท่านั้น ยังไม่ต้องกด:</b> หน้าในภาพอยู่ใน Scene ที่ <b>ตั้งค่า</b> › <b>การเชื่อมต่อ</b> › <b>เครือข่าย</b> › <b>เปิดตัวช่วยตั้งค่า</b> จะเจอคำถาม <b>จะใช้แบบไหน?</b> กับการ์ดสามใบ คาบ 1 เราใช้ <b>Emulator บนเครื่องเดียวกัน</b> วันนี้บอร์ดกับตัวรับพบกันที่ <code>broker.bentoedge.com</code> ซึ่งเป็นแบบเดียวกับการ์ด ③ <b>ห้องร่วม</b>: หลายเครื่องพบกันที่โบรกเกอร์กลางบนอินเทอร์เน็ต ใช้เมื่อ Wi-Fi ไม่ให้เครื่องเห็นกัน · พอร์ตของห้องเราคือ 8886 (การ์ดเขียนค่าปกติไว้ 8883) · คาบ 9 จะกดการ์ดทั้งสามใบเอง</div>

---

## ใช้โบรกเกอร์ห้องเรียน broker.bentoedge.com

<div class="lead" style="background:#eef7f6;color:#124e78;border-left-color:#1aa39a;font-size:.84em">ส่งและรับข้อความบน broker ที่มีรหัสผ่านและพื้นที่ของตัวเอง ทำหน้านี้ก่อนกิจกรรม 3 เพื่อรู้ว่าบัญชีใช้ได้ กิจกรรม 3 และ 4 ใช้ broker และบัญชีเดียวกันนี้ คาบอื่นชี้กลับมาที่หน้านี้</div>

<div class="shot"><img src="img/dots/s05/ladder-mqtt.webp" alt="จอบันไดสามขั้น แถว broker ต่อแล้ว broker.bentoedge.com และ MQTT เชื่อมต่อแล้ว" style="max-height:260px"></div>
<div class="credit">ภาพจากตัวอย่าง aiot-s10-03-connect-and-publish (กิจกรรม 3) บน BENTO Emulator: บัญชีใช้ได้ บอร์ดจะขึ้น "ต่อแล้ว broker.bentoedge.com"</div>

---

## ใช้โบรกเกอร์ห้องเรียน broker.bentoedge.com (ต่อ)

<p style="font-size:.74em"><b>ก่อนเริ่ม</b> ชื่อผู้ใช้จากหน้า <code>/me</code> และรหัสผ่านบนบัตร (ลืมรหัส: กด <b>ขอรหัสผ่าน MQTT ใหม่</b> ที่หน้า <code>/me</code> รหัสใหม่แสดงครั้งเดียว รหัสเก่าใช้ไม่ได้ทันที)</p>

<div class="shot"><img src="img/steps/s05/me-conn-1-8.webp" alt="MQTT Explorer หน้าต่าง MQTT Connection: เลข 1 ปุ่ม + · เลข 2 ช่อง Host · เลข 3 สวิตช์ Encryption (tls) · เลข 4 สวิตช์ Validate certificate · เลข 5 ช่อง Port · เลข 6 ช่อง Username · เลข 7 ช่อง Password · เลข 8 ปุ่ม ADVANCED" style="max-height:270px"></div>
<div class="credit">ภาพจาก MQTT Explorer บน Linux · ที่อยู่ ชื่อผู้ใช้ และรหัสผ่านถูกปิดไว้</div>

<div class="play" style="display:block">
<ol class="steps" style="font-size:.72em">
<li><span>MQTT Explorer: กด <b>+</b> ข้าง <b>Connections</b></span></li>
<li><span>MQTT Explorer: ช่อง <b>Host</b> พิมพ์ <code>broker.bentoedge.com</code></span></li>
<li><span>MQTT Explorer: เปิดสวิตช์ <b>Encryption (tls)</b></span></li>
<li><span>MQTT Explorer: ดู <b>Validate certificate</b> ว่าเปิดอยู่</span></li>
<li><span>MQTT Explorer: ช่อง <b>Port</b> พิมพ์ <code>8886</code></span></li>
<li><span>MQTT Explorer: ช่อง <b>Username</b> พิมพ์ชื่อผู้ใช้ของฉัน</span></li>
<li><span>MQTT Explorer: ช่อง <b>Password</b> พิมพ์รหัสผ่านของฉัน</span></li>
<li><span>MQTT Explorer: กด <b>ADVANCED</b></span></li>
</ol>
</div>

---

## ใช้โบรกเกอร์ห้องเรียน broker.bentoedge.com (ต่อ 2)

<div class="play" style="grid-template-columns:1.3fr 1fr">
<div>
<div class="shot"><img src="img/steps/s05/me-sub-9-14.webp" alt="MQTT Explorer: เลข 9 ช่อง Topic ที่ใส่ bento · เลข 10 ปุ่ม ADD · เลข 11 ช่อง Topic ที่ใส่ class · เลข 12 ปุ่ม ADD อีกครั้ง · เลข 13 ปุ่ม BACK · เลข 14 ปุ่ม CONNECT" style="max-height:420px"></div>
<div class="credit">ภาพจาก MQTT Explorer บน Linux · ที่อยู่ ชื่อผู้ใช้ และรหัสผ่านถูกปิดไว้ · c00 คือรหัสรุ่นตัวอย่าง</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 8">
<li><span>MQTT Explorer: ช่อง <b>Topic</b> พิมพ์ <code>bento/&lt;ชื่อผู้ใช้&gt;/#</code></span></li>
<li><span>MQTT Explorer: กด <b>ADD</b></span></li>
<li><span>MQTT Explorer: ช่อง <b>Topic</b> พิมพ์ <code>class/&lt;รหัสรุ่น&gt;/#</code></span></li>
<li><span>MQTT Explorer: กด <b>ADD</b></span></li>
<li><span>MQTT Explorer: กด <b>BACK</b></span></li>
<li><span>MQTT Explorer: กด <b>CONNECT</b> แล้วเปิดค้างไว้ (ใช้ต่อในกิจกรรม 3 และ 4)</span></li>
</ol>
<div class="tip">ต้องเพิ่ม topic ใน <b>ADVANCED</b> ก่อนกด <b>CONNECT</b> หน้าหลักไม่มีช่อง subscribe</div>
</div>
</div>

---

## ใช้โบรกเกอร์ห้องเรียน broker.bentoedge.com (ต่อ 3)

<div class="play" style="grid-template-columns:1fr 1.15fr">
<div>
<div class="shot"><img src="img/steps/s05/me-pub-15-21.webp" alt="MQTT Explorer ส่วน Publish: เลข 15 ช่อง Topic · เลข 16 กล่องข้อความ · เลข 17 ปุ่ม PUBLISH · เลข 18 ช่อง Topic · เลข 19 ปุ่ม PUBLISH · เลข 20 ช่อง Topic · เลข 21 ปุ่ม PUBLISH" style="max-height:330px"></div>
<div class="credit">ภาพจาก MQTT Explorer บน Linux · ที่อยู่ ชื่อผู้ใช้ และรหัสผ่านถูกปิดไว้ · c00 คือรหัสรุ่นตัวอย่าง · ✕ สีแดงหน้า hello แค่บอกว่าไม่ใช่ JSON (ช่องตั้ง json ไว้แต่แรก) กด PUBLISH ส่งได้</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 14">
<li><span>MQTT Explorer: ส่วน <b>Publish</b> ช่อง <b>Topic</b> พิมพ์ <code>bento/&lt;ชื่อผู้ใช้&gt;/test</code></span></li>
<li><span>MQTT Explorer: กล่องข้อความพิมพ์ <code>hello</code></span></li>
<li><span>MQTT Explorer: กด <b>PUBLISH</b></span></li>
<li><span>MQTT Explorer: <b>Topic</b> แก้เป็น <code>class/&lt;รหัสรุ่น&gt;/&lt;ชื่อผู้ใช้&gt;/x</code></span></li>
<li><span>MQTT Explorer: กด <b>PUBLISH</b></span></li>
<li><span>MQTT Explorer: <b>Topic</b> แก้เป็น <code>class/&lt;รหัสรุ่น&gt;/x</code> (ไม่มีชื่อผู้ใช้ของเรา)</span></li>
<li><span>MQTT Explorer: กด <b>PUBLISH</b></span></li>
</ol>
</div>
</div>

---

## ใช้โบรกเกอร์ห้องเรียน broker.bentoedge.com (ต่อ 4)

<div class="see"><b>ผ่านเมื่อ</b> ครบขั้น 27 และอธิบายได้ว่าทำไม <code>class/&lt;รหัสรุ่น&gt;/x</code> หายเงียบ (ACL ทิ้ง ไม่มีข้อผิดพลาด)</div>

<div class="play" style="grid-template-columns:1fr 1.1fr">
<div>
<div class="shot"><img src="img/steps/s05/me-tree-22.webp" alt="MQTT Explorer ต้นไม้ด้านซ้าย: เลข 22 · เลข 23 · เลข 24 · เลข 25 · เลข 26 แถวที่กด · เลข 27 แถว x" style="max-height:290px"></div>
<div class="credit">ภาพจาก MQTT Explorer บน Linux · ที่อยู่ ชื่อผู้ใช้ และรหัสผ่านถูกปิดไว้ · ภาพ 23–26 กดแล้วจึงเป็น ▼ · x ของเราคือ hello</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 21;font-size:.64em">
<li><span>MQTT Explorer: ต้นไม้ด้านซ้าย กด ▶ หน้า <code>bento</code> (เป็น ▼ อยู่แล้ว ข้าม)</span></li>
<li><span>MQTT Explorer: กด ▶ หน้าชื่อผู้ใช้ของเรา ใต้ <code>bento</code></span></li>
<li><span>MQTT Explorer: กด ▶ หน้า <code>class</code></span></li>
<li><span>MQTT Explorer: กด ▶ หน้ารหัสรุ่น</span></li>
<li><span>MQTT Explorer: กด ▶ หน้าชื่อผู้ใช้ของเรา ใต้รหัสรุ่น</span></li>
<li><span>MQTT Explorer: ดูต้นไม้ด้านซ้าย มี <code>test</code> และ <code>x</code> ของเรา แต่ไม่มี <code>class/&lt;รหัสรุ่น&gt;/x</code></span></li>
</ol>
</div>
</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> ต่อไม่ติด: ตรวจชื่อผู้ใช้ รหัสผ่าน Encryption (tls) หรือ Wi-Fi ปิดพอร์ต 8886 · ไม่มีอะไรขึ้น: ตรวจตัวสะกด topic</div>

---

## ใช้โบรกเกอร์ห้องเรียน broker.bentoedge.com (ต่อ 5)

<div class="shot"><img src="img/dots/s05/ladder-rows.webp" alt="สามแถว WiFi broker ต่อแล้ว broker.bentoedge.com และ publish กำลังส่ง" style="max-height:150px"></div>
<div class="credit">ภาพจากตัวอย่าง aiot-s10-03-connect-and-publish (กิจกรรม 3) ที่ต่อ broker ห้องทาง TLS พอร์ต 8886</div>

<div class="no"><b>ทำไมไม่ใช้ broker สาธารณะที่ใครก็ใช้ได้</b>: ใครก็อ่านข้อความเราได้ ไม่มีบัญชี · ห้องเราใช้ <code>broker.bentoedge.com</code> มีบัญชีและพื้นที่ของแต่ละคน แม้เป็นของห้องก็ห้ามส่งข้อมูลจริงหรือข้อมูลส่วนตัวของใคร</div>
<div class="tip">ทางหลักคือ TLS พอร์ต <code>8886</code> (ใบรับรองสาธารณะ ไม่ต้องติดตั้งไฟล์) Eva Kit ต้องเฟิร์มแวร์ 1.13.4 ขึ้นไป และต่อได้เฉพาะ <code>broker.bentoedge.com</code> เฟิร์มแวร์เก่ากว่านั้นและ reTerminal ใช้ทางสำรองพอร์ต <code>1884</code> (ไม่เข้ารหัส ใช้เฉพาะรหัสห้องเรียน) ถ้า MQTT Explorer ต่อไม่ได้ ใช้ <code>mosquitto_sub</code> กับ <code>mosquitto_pub</code> แทน หน้าเว็บใช้ <code>wss</code> <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/CLASS_BROKER_th.md" target="_blank">ค่าที่ต้องใช้ topic และเมื่อต่อไม่ได้</a></div>

---

## กิจกรรม 3 ขั้น 1: ส่งขึ้น broker แก้ค่า รัน และนับ 10 ใบ

<div class="think"><b>ทายก่อนรัน:</b> ป้ายสามขั้นบนจอจะเขียวพร้อมกัน หรือทีละขั้น และขั้นไหนรอนานที่สุด</div>

<div class="shot"><img src="img/dots/s05/ladder-title.webp" alt="หัวจอ บันไดสามขั้นก่อนส่งได้ กับป้าย WiFi broker publish" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO Emulator · aiot-s10-03-connect-and-publish</div>

---

## กิจกรรม 3 ขั้น 1: ส่งขึ้น broker แก้ค่า รัน และนับ 10 ใบ (ต่อ)

<p><b>ก่อนเริ่ม</b> ตัวรับจากหน้า "ใช้โบรกเกอร์ห้องเรียน" ยังเปิดค้าง และ IDE ต่อ Eva Kit ไว้ (กิจกรรม 1 ขั้น 2)</p>

<div class="shot"><img src="img/steps/s05/open-pub.webp" alt="BENTO IDE: เลข 1 การ์ด PSoC Edge Eval Kit ในหน้า Welcome · เลข 2 ลิงก์ตัวอย่างบนหน้านี้ · เลข 3 ปุ่ม Open in Python" style="max-height:340px"></div>
<div class="credit">ภาพจาก BENTO IDE · เลขในภาพ = เลขขั้น</div>

<div class="play" style="display:block">
<ol class="steps">
<li><span>IDE: หน้า <b>Welcome</b> คลิกการ์ด <b>PSoC Edge Eval Kit</b></span></li>
<li><span>Chrome: คลิกลิงก์สีน้ำเงินนี้ <a href="https://ide.bentoedge.com/?example=aiot-s10-03-connect-and-publish" target="_blank" style="color:#0b57d0;text-decoration:underline"><code>aiot-s10-03-connect-and-publish</code></a></span></li>
<li><span>IDE: กด <b>Open in Python</b> มุมขวาล่างของหน้าต่างตัวอย่าง</span></li>
</ol>
</div>

---

## กิจกรรม 3 ขั้น 1: ส่งขึ้น broker แก้ค่า รัน และนับ 10 ใบ (ต่อ 2)

<div class="shot"><img src="img/steps/s05/pub-lines.webp" alt="ตัวแก้โค้ดของ BENTO IDE: เลข 4 บรรทัด 18 USERNAME · เลข 5 บรรทัด 19 PASSWORD · เลข 6 บรรทัด 22 WIFI_SSID · เลข 7 บรรทัด 23 WIFI_PASS" style="max-height:240px"></div>
<div class="credit">ภาพจาก BENTO IDE · กรอบส้มคือค่าที่ต้องแก้</div>

<div class="play" style="display:block">
<ol class="steps" style="counter-reset:st 3">
<li><span>IDE: บรรทัด 18 ใส่ชื่อผู้ใช้ใน <code>USERNAME</code></span></li>
<li><span>IDE: บรรทัด 19 ใส่รหัสผ่านใน <code>PASSWORD</code></span></li>
<li><span>IDE: บรรทัด 22 ใส่ชื่อ Wi-Fi ใน <code>WIFI_SSID</code></span></li>
<li><span>IDE: บรรทัด 23 ใส่รหัส Wi-Fi ใน <code>WIFI_PASS</code></span></li>
</ol>
</div>

---

## กิจกรรม 3 ขั้น 1: ส่งขึ้น broker แก้ค่า รัน และนับ 10 ใบ (ต่อ 3)

<div class="play" style="grid-template-columns:1.2fr 1fr">
<div>
<div class="shot"><img src="img/steps/s05/pub-run.webp" alt="BENTO IDE และจอบันไดสามขั้น: เลข 8 ปุ่ม Program to Device · เลข 9 ตัวนับ ส่งไปแล้วกี่ใบ" style="max-height:400px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 7">
<li><span>IDE: กด <b>Program to Device</b></span></li>
<li><span>จอ Eva Kit (ภาพ: Emulator): ดูตัวนับ <b>ส่งไปแล้วกี่ใบ</b> เดินถึง 10</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 3 ขั้น 1: ส่งขึ้น broker แก้ค่า รัน และนับ 10 ใบ (ต่อ 4)

<div class="shot"><img src="img/steps/s05/me-count-10.webp" alt="MQTT Explorer: เลข 10 แถว telemetry ในต้นไม้ · เลข 11 แถบ History ใต้ Value" style="max-height:300px"></div>
<div class="credit">ภาพจาก MQTT Explorer ของอีกการทดลอง: ต้นไม้ของคุณคือ bento › ชื่อผู้ใช้ › telemetry และแถวที่เลือกคือแถวของคุณ</div>

<div class="play" style="display:block">
<ol class="steps" style="counter-reset:st 9">
<li><span>MQTT Explorer: ต้นไม้ซ้าย คลิกแถว <code>telemetry</code></span></li>
<li><span>MQTT Explorer: ใต้ <b>Value</b> ดูแถบ <b>History</b> นับให้ครบ 10 ใบ</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ป้าย WiFi · broker · publish เขียวทีละขั้น ตัวรับขึ้น JSON (<code>id</code> <code>count</code> <code>uptime_s</code>) ใบละ 2 วินาที · <b>ผ่านเมื่อ</b> <code>count</code> 1 ถึง 10 ไม่ข้าม และโค้ชเห็นสำเนา</div>
</div>

---

## กิจกรรม 3 ขั้น 1: ส่งขึ้น broker แก้ค่า รัน และนับ 10 ใบ (ต่อ 5)

<div class="shot"><img src="img/steps/s05/pub-copy.webp" alt="BENTO IDE: เลข 12 บรรทัด 26 TOPIC · เลข 13 ปุ่ม Program to Device · เลข 14 บรรทัด 19 PASSWORD · เลข 15 บรรทัด 23 WIFI_PASS" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO IDE · กรอบส้มคือค่าที่ต้องแก้</div>

<div class="play" style="display:block">
<ol class="steps" style="counter-reset:st 11">
<li><span>IDE: บรรทัด 26 แก้เป็น <code>TOPIC = "class/&lt;รหัสรุ่น&gt;/" + USERNAME + "/telemetry"</code> เพื่อส่งสำเนาให้โค้ช (<code>&lt;รหัสรุ่น&gt;</code> ดูที่ /me)</span></li>
<li><span>IDE: กด <b>Program to Device</b> อีกรอบเมื่อโค้ชบอก</span></li>
<li><span>IDE: บรรทัด 19 แก้รหัสผ่านกลับเป็นตัวยึดเดิมของไฟล์ทันที</span></li>
<li><span>IDE: บรรทัด 23 แก้รหัส Wi-Fi กลับเป็นตัวยึดเดิมของไฟล์</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> (หลังขั้น 13) จอของโค้ชมีแถว <code>class/&lt;รหัสรุ่น&gt;/&lt;ชื่อผู้ใช้&gt;/telemetry</code> ของเรา<br><b>ไม่มีบอร์ด Wi-Fi หรือบัญชี:</b> ทำหน้า "ถ้าบอร์ดหรือ Wi-Fi ไม่พร้อม"</div>
</div>

---

## กิจกรรม 3 ขั้น 1: ส่งขึ้น broker แก้ค่า รัน และนับ 10 ใบ (ต่อ 6)

<div class="shot"><img src="img/dots/s05/sent-counter.webp" alt="ตัวนับ ส่งไปแล้วกี่ใบ 5 และแถบความคืบหน้าของ 10 ใบ" style="max-height:200px"></div>
<div class="credit">ภาพจาก BENTO Emulator · เลขนี้นับฝั่งบอร์ด ถ้าเลขเดินแต่ตัวรับเงียบ ให้ดู topic</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> ป้ายขั้น 2 แดง ชื่อผู้ใช้ รหัสผ่าน หรือ broker สะกดผิด หรือ Wi-Fi ปิดพอร์ต 8886 · ต่อได้แต่ตัวรับเงียบ topic อยู่นอกพื้นที่ · สองบอร์ดเตะกันหลุด <code>client_id</code> ซ้ำเพื่อน · เฟิร์มแวร์ต่ำกว่า 1.13.4 ใช้ทางสำรอง <code>port=1884</code> (ใบงาน)</div>

---

## หัวใจของโค้ด กิจกรรม 1 และ 3: สามบรรทัดที่ต้องอธิบายได้

<div class="cols">
<div>

```python
# aiot-s02-01 / aiot-s10-03
st_wifi.text("1) WiFi        กำลังต่อ " + WIFI_SSID)
ui.poll()                    # A ป้ายขึ้นจอก่อน
if not wifi.connect(WIFI_SSID, WIFI_PASS):  # บล็อกได้ ~85 วิ
    st_wifi.text("1) WiFi        ต่อไม่ได้")
    raise Stop
st_wifi.text("1) WiFi        IP " + wifi.ip())
```

<div class="shot"><img src="img/steps/s05/code-ladder.webp" alt="จอบันไดสามขั้น A ที่แถว WiFi B ที่แถว broker ต่อแล้ว C ที่ตัวนับส่งไปแล้วกี่ใบ" style="max-height:230px"></div>
<div class="credit">ตัวอักษร A B C ตรงกับกล่องเหลืองด้านขวา · ภาพจาก BENTO Emulator</div>

</div>
<div>

```python
# aiot-s10-03 (broker.bentoedge.com: TLS พอร์ต 8886)
ok = mqtt.connect(BROKER, PORT, tls=True,   # PORT = 8886
                  client_id=CLIENT_ID,   # B ห้ามซ้ำเพื่อน
                  username=USERNAME, password=PASSWORD,
                  keepalive=60)
try:
    sent = mqtt.publish(TOPIC, json.dumps(payload))
except OSError:      # C ยังไม่ต่อ = โยน OSError ไม่ใช่คืน False
    break
# finally:
mqtt.disconnect()    # ปิดทุกครั้ง แม้ถูกหยุดกลางทาง
```

<div class="dots">

A `st_wifi.text("1) WiFi        IP " + wifi.ip())` (บรรทัด 83) → แถว 1) WiFi ขึ้นเมื่อต่อ Wi-Fi จบ ระหว่างรอจอนิ่ง (ภาพ A)

B `st_broker.text("2) broker      ต่อแล้ว " + BROKER)` (บรรทัด 111) → ขึ้นหลัง connect สำเร็จ · client_id ซ้ำ สองบอร์ดผลัดกันหลุด (ภาพ B)

C `seg.text(str(done))` (บรรทัด 148) → เลข "ส่งไปแล้วกี่ใบ" นับ True ของ publish ยังไม่ใช่ใบที่ถึง (ภาพ C)

</div>

</div>
</div>

---

## ลองเล่น LVGL ขั้น 4: จอไม่ค้างระหว่างส่งเน็ต

<div class="shot"><img src="img/steps/s05/open-listen.webp" alt="BENTO IDE: เลข 1 การ์ด PSoC Edge Eval Kit ในหน้า Welcome · เลข 2 ลิงก์ตัวอย่างบนหน้านี้ · เลข 3 ปุ่ม Open in Python" style="max-height:340px"></div>
<div class="credit">ภาพจาก BENTO IDE · เลขในภาพ = เลขขั้น</div>

<div class="play" style="display:block">
<ol class="steps">
<li><span>IDE: หน้า <b>Welcome</b> คลิกการ์ด <b>PSoC Edge Eval Kit</b></span></li>
<li><span>Chrome: คลิกลิงก์สีน้ำเงินนี้ <a href="https://ide.bentoedge.com/?example=aiot-s10-05-send-every-5s-still-listen" target="_blank" style="color:#0b57d0;text-decoration:underline"><code>aiot-s10-05-send-every-5s-still-listen</code></a></span></li>
<li><span>IDE: กด <b>Open in Python</b> มุมขวาล่างของหน้าต่างตัวอย่าง</span></li>
</ol>
</div>
<div class="think"><b>ทายก่อนรัน:</b> ถ้าโปรแกรมหลับรอ 5 วินาทีระหว่างส่งแต่ละใบ กดปุ่มระหว่างนั้น บอร์ดจะรู้ไหม</div>

---

## ลองเล่น LVGL ขั้น 4: จอไม่ค้างระหว่างส่งเน็ต (ต่อ)

<div class="play" style="grid-template-columns:1.2fr 1fr">
<div>
<div class="shot"><img src="img/steps/s05/l-run.webp" alt="BENTO IDE และจอจำลอง: เลข 4 ปุ่ม Program to Device · เลข 5 เลขรอบลูป · เลข 6 เลขส่งแล้ว" style="max-height:420px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 3">
<li><span>IDE: กด <b>Program to Device</b> (ไม่ต่อเน็ต) · บอร์ดมีปัญหา: <b>▶ Run on Emulator</b></span></li>
<li><span>จอ Eva Kit (ภาพ: Emulator): ดูเลข <b>รอบลูป</b> วิ่งทุก 100 ms</span></li>
<li><span>จอ Eva Kit (ภาพ: Emulator): ดูเลข <b>ส่งแล้ว</b> ขยับทุก 5 วินาที</span></li>
</ol>
</div>
</div>

---

## ลองเล่น LVGL ขั้น 4: จอไม่ค้างระหว่างส่งเน็ต (ต่อ 2)

<div class="play" style="grid-template-columns:1fr 1.1fr">
<div>
<div class="shot"><img src="img/steps/s05/l-hw.webp" alt="BENTO Emulator ที่เปิดแผง HW: เลข 7 ปุ่ม HW · เลข 8 ปุ่ม USER BTN 1 · เลข 9 บรรทัด รับได้" style="max-height:440px"></div>
<div class="credit">ภาพจาก BENTO Emulator · บน Eva Kit จริง ปุ่มนี้พิมพ์ว่า SW2</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 6">
<li><span>Emulator: กด <b>HW</b> แถบบน (ใช้บอร์ดจริงข้ามขั้นนี้)</span></li>
<li><span>บอร์ด: กดปุ่ม <b>SW2</b> ระหว่างแท่งยังไม่เต็ม (Emulator: <b>USER BTN 1</b>)</span></li>
<li><span>จอ Eva Kit (ภาพ: Emulator): ดูบรรทัด <b>รับได้</b> ขึ้นทันที</span></li>
</ol>
</div>
</div>

---

## ลองเล่น LVGL ขั้น 4: จอไม่ค้างระหว่างส่งเน็ต (ต่อ 3)

<div class="play" style="grid-template-columns:1.2fr 1fr">
<div>
<div class="shot"><img src="img/steps/s05/l-edit.webp" alt="BENTO IDE และจอจำลอง: เลข 10 บรรทัด 38 LOOP_MS · เลข 11 ปุ่ม Program to Device · เลข 12 บรรทัด รับได้" style="max-height:430px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator · กรอบส้มคือเลขที่ต้องแก้</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 9">
<li><span>IDE: บรรทัด 38 แก้ <code>LOOP_MS = 100</code> เป็น <code>2000</code></span></li>
<li><span>IDE: กด <b>Program to Device</b> ใหม่</span></li>
<li><span>Eva Kit: กดปุ่ม <b>SW2</b> สั้น ๆ หลายครั้ง แล้วอ่านบรรทัด <b>รับได้</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> หลังแก้เป็น 2000 กดสั้น ๆ หลายครั้งไม่ติด เพราะลูปหลับอยู่ ไม่มีใครถาม</div>
</div>
</div>

---

## ลองเล่น LVGL ขั้น 4: จอไม่ค้างระหว่างส่งเน็ต (ต่อ 4)

<div class="fig">
<svg viewBox="0 0 1100 120" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:110px" role="img" aria-label="ลูป Python บน CM33 ฝากคำสั่งผ่านคิวไปให้ GFX task บน CM55 ซึ่งเป็นงานเดียวที่แตะ LVGL แล้ววาดจอ">
<rect x="10" y="14" width="420" height="92" rx="12" fill="#e3f2fd" stroke="#1e88e5" stroke-width="3"/>
<text x="220" y="42" font-size="18" font-weight="700" fill="#1565c0" text-anchor="middle">ลูป Python ของเรา (CM33)</text>
<text x="220" y="70" font-size="15" fill="#37474f" text-anchor="middle">อ่านปุ่ม · ถามข้อความเข้า · ถึงเวลาส่งหรือยัง</text>
<text x="220" y="94" font-size="15" fill="#37474f" text-anchor="middle"><tspan font-family="monospace">ui.poll()</tspan> แล้วหลับสั้น ๆ</text>
<path d="M432 60 H618" stroke="#5e35b1" stroke-width="4" fill="none"/><path d="M618 60 l-12 -8 v16z" fill="#5e35b1"/>
<text x="525" y="50" font-size="14" fill="#4527a0" text-anchor="middle">ฝากคำสั่งวาดผ่านคิว (IPC)</text>
<g><animateMotion dur="2s" repeatCount="indefinite" path="M440 72 H610"/><rect x="-10" y="-6" width="20" height="12" rx="2" fill="#7e57c2"/></g>
<rect x="622" y="14" width="300" height="92" rx="12" fill="#ede7f6" stroke="#5e35b1" stroke-width="3"/>
<text x="772" y="44" font-size="18" font-weight="700" fill="#4527a0" text-anchor="middle">GFX task (CM55)</text>
<text x="772" y="70" font-size="15" fill="#37474f" text-anchor="middle">งานเดียวที่แตะ LVGL</text>
<text x="772" y="94" font-size="15" fill="#37474f" text-anchor="middle">วาดจอ รับแตะ</text>
<path d="M924 60 H966" stroke="#90a4ae" stroke-width="4"/>
<rect x="968" y="24" width="122" height="72" rx="8" fill="#0d1117"/><text x="1029" y="66" font-size="16" fill="#e6edf3" text-anchor="middle">จอ</text>
</svg>
</div>

<div class="shot"><img src="img/steps/s05/listen-now.webp" alt="แถบเวลาตั้งแต่ใบล่าสุด และบรรทัดกดปุ่มระหว่างรอ รับได้ 0 ครั้ง" style="max-height:120px"></div>
<div class="credit">ภาพจาก BENTO Emulator · aiot-s10-05</div>

<div class="tip">LVGL ไม่ปลอดภัยเมื่อหลายงานเรียกพร้อมกัน บอร์ดจึงให้ GFX task บน CM55 แตะคนเดียว ทีม BENTO เคยเจอบอร์ดล้ม (HardFault) เพราะเรียกวาดจากนอก GFX task · ลองบน Eva Kit ต่อในหน้าถัดไป (ทำเพิ่ม)</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> กด SW2 แล้วเลขไม่ขึ้น ตรวจว่าโปรแกรมยังรันอยู่ โปรแกรมจบเองเมื่อครบ 600 รอบ กด <b>Program to Device</b> ใหม่ · บอร์ดมีปัญหา: <b>Run on Emulator</b> แล้วดูแถบบนขึ้น running</div>

---

## ลองเล่น (ทำเพิ่ม): แผงบนจอคุยกับ broker

<div class="shot"><img src="img/steps/s05/open-panel.webp" alt="BENTO IDE: เลข 1 การ์ด PSoC Edge Eval Kit ในหน้า Welcome · เลข 2 ลิงก์ตัวอย่างบนหน้านี้ · เลข 3 ปุ่ม Open in Python" style="max-height:300px"></div>
<div class="credit">ภาพจาก BENTO IDE · เลขในภาพ = เลขขั้น</div>

<div class="play" style="display:block">
<ol class="steps">
<li><span>IDE: หน้า <b>Welcome</b> คลิกการ์ด <b>PSoC Edge Eval Kit</b></span></li>
<li><span>Chrome: คลิกลิงก์สีน้ำเงินนี้ <a href="https://ide.bentoedge.com/?example=aiot-s04-17-panel-to-broker" target="_blank" style="color:#0b57d0;text-decoration:underline"><code>aiot-s04-17-panel-to-broker</code></a></span></li>
<li><span>IDE: กด <b>Open in Python</b></span></li>
</ol>
</div>

---

## ลองเล่น (ทำเพิ่ม): แผงบนจอคุยกับ broker (ต่อ 1)

<div class="shot"><img src="img/steps/s05/panel-lines.webp" alt="BENTO IDE: เลข 4 บรรทัด 22 USERNAME · เลข 5 บรรทัด 23 PASSWORD · เลข 6 บรรทัด 26 WIFI_SSID · เลข 7 บรรทัด 27 WIFI_PASS · เลข 8 ปุ่ม Program to Device" style="max-height:300px"></div>
<div class="credit">ภาพจาก BENTO IDE · กรอบส้มคือค่าที่ต้องแก้</div>

<div class="play" style="display:block">
<ol class="steps" style="counter-reset:st 3">
<li><span>IDE: บรรทัด 22 ใส่ชื่อผู้ใช้ใน <code>USERNAME</code></span></li>
<li><span>IDE: บรรทัด 23 ใส่รหัสผ่านใน <code>PASSWORD</code></span></li>
<li><span>IDE: บรรทัด 26 ใส่ชื่อ Wi-Fi ใน <code>WIFI_SSID</code></span></li>
<li><span>IDE: บรรทัด 27 ใส่รหัส Wi-Fi ใน <code>WIFI_PASS</code></span></li>
<li><span>IDE: กด <b>Program to Device</b> · บอร์ดมีปัญหา: <b>Run on Emulator</b></span></li>
</ol>
</div>

---

## ลองเล่น (ทำเพิ่ม): แผงบนจอคุยกับ broker (ต่อ 2)

<div class="shot"><img src="img/steps/s05/panel-cmd.webp" alt="จอจำลองและ MQTT Explorer: เลข 9 แถบค่าที่ตั้ง · เลข 10 ช่อง Topic · เลข 11 กล่องข้อความ · เลข 12 ปุ่ม PUBLISH" style="max-height:430px"></div>
<div class="credit">ภาพจาก BENTO Emulator และ MQTT Explorer (ข้อความในช่องของภาพมาจากกิจกรรมอื่น พิมพ์ตามขั้น)</div>

<div class="play" style="display:block">
<ol class="steps" style="counter-reset:st 8">
<li><span>บอร์ด: ลากแถบ <b>ค่าที่ตั้ง</b> บนจอ ระหว่างบอร์ดส่งขึ้น broker ทุก 2 วินาที</span></li>
<li><span>MQTT Explorer: ช่อง <b>Topic</b> พิมพ์ <code>bento/&lt;ชื่อผู้ใช้&gt;/cmd</code></span></li>
<li><span>MQTT Explorer: กล่องข้อความพิมพ์ <code>{"cmd":"set","v":80}</code></span></li>
<li><span>MQTT Explorer: กด <b>PUBLISH</b></span></li>
</ol>
</div>

---

## ลองเล่น (ทำเพิ่ม): แผงบนจอคุยกับ broker (ต่อ 3)

<div class="shot"><img src="img/steps/s05/panel-result.webp" alt="จอจำลองและ BENTO IDE: เลข 13 เลข 80 บนจอ · เลข 14 บรรทัด 23 PASSWORD · เลข 15 บรรทัด 27 WIFI_PASS" style="max-height:430px"></div>
<div class="credit">ภาพจาก BENTO Emulator และ BENTO IDE</div>

<div class="play" style="display:block">
<ol class="steps" style="counter-reset:st 12">
<li><span>จอ Eva Kit (ภาพ: Emulator): ดูแถบขยับเองไปที่ <b>80</b></span></li>
<li><span>IDE: บรรทัด 23 แก้รหัสผ่านกลับเป็นตัวยึดเดิมของไฟล์ทันที</span></li>
<li><span>IDE: บรรทัด 27 แก้รหัส Wi-Fi กลับเป็นตัวยึดเดิมของไฟล์</span></li>
</ol>
</div>

---

## กิจกรรม 4 ขั้น 1: รับคำสั่งกลับจากโน้ตบุ๊ก

<div class="think"><b>ทายก่อนส่ง:</b> ส่งข้อความที่ไม่ใช่ JSON ไปที่บอร์ด โปรแกรมจะตายไหม</div>

<div class="shot"><img src="img/dots/s05/cmd-last.webp" alt="จอรอคำสั่ง topic ที่เฝ้าอยู่ bento/&lt;ชื่อผู้ใช้&gt;/command (ชื่อผู้ใช้ปิดด้วยแถบดำ) และคำสั่งล่าสุดที่ได้รับ count" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO Emulator · aiot-s10-04-subscribe-command · แถบดำคือชื่อผู้ใช้ ของคุณคือ <code>bento/&lt;ชื่อผู้ใช้&gt;/command</code></div>

---

## กิจกรรม 4 ขั้น 1: รับคำสั่งกลับจากโน้ตบุ๊ก (ต่อ)

<div class="shot"><img src="img/steps/s05/open-sub.webp" alt="BENTO IDE: เลข 1 การ์ด PSoC Edge Eval Kit ในหน้า Welcome · เลข 2 ลิงก์ตัวอย่างบนหน้านี้ · เลข 3 ปุ่ม Open in Python" style="max-height:340px"></div>
<div class="credit">ภาพจาก BENTO IDE · เลขในภาพ = เลขขั้น</div>

<div class="play" style="display:block">
<ol class="steps">
<li><span>IDE: หน้า <b>Welcome</b> คลิกการ์ด <b>PSoC Edge Eval Kit</b></span></li>
<li><span>Chrome: คลิกลิงก์สีน้ำเงินนี้ <a href="https://ide.bentoedge.com/?example=aiot-s10-04-subscribe-command" target="_blank" style="color:#0b57d0;text-decoration:underline"><code>aiot-s10-04-subscribe-command</code></a></span></li>
<li><span>IDE: กด <b>Open in Python</b> มุมขวาล่างของหน้าต่างตัวอย่าง</span></li>
</ol>
</div>

---

## กิจกรรม 4 ขั้น 1: รับคำสั่งกลับจากโน้ตบุ๊ก (ต่อ 2)

<div class="shot"><img src="img/steps/s05/sub-lines.webp" alt="ตัวแก้โค้ดของ BENTO IDE: เลข 4 บรรทัด 21 USERNAME · เลข 5 บรรทัด 22 PASSWORD · เลข 6 บรรทัด 24 WIFI_SSID · เลข 7 บรรทัด 25 WIFI_PASS" style="max-height:230px"></div>
<div class="credit">ภาพจาก BENTO IDE</div>

<div class="play" style="display:block">
<ol class="steps" style="counter-reset:st 3">
<li><span>IDE: บรรทัด 21 ใส่ชื่อผู้ใช้ใน <code>USERNAME</code></span></li>
<li><span>IDE: บรรทัด 22 ใส่รหัสผ่านใน <code>PASSWORD</code></span></li>
<li><span>IDE: บรรทัด 24 ใส่ชื่อ Wi-Fi ใน <code>WIFI_SSID</code></span></li>
<li><span>IDE: บรรทัด 25 ใส่รหัส Wi-Fi ใน <code>WIFI_PASS</code></span></li>
</ol>
</div>

---

## กิจกรรม 4 ขั้น 1: รับคำสั่งกลับจากโน้ตบุ๊ก (ต่อ 3)

<div class="play" style="grid-template-columns:1.2fr 1fr">
<div>
<div class="shot"><img src="img/steps/s05/sub-run.webp" alt="BENTO IDE และจอรอคำสั่ง: เลข 8 ปุ่ม Program to Device · เลข 9 ไฟ MQTT · เลข 10 topic ที่เฝ้าอยู่" style="max-height:400px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator · แถบดำคือชื่อผู้ใช้</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 7">
<li><span>IDE: กด <b>Program to Device</b></span></li>
<li><span>จอ Eva Kit (ภาพ: Emulator): รอไฟ MQTT มุมขวาบนเขียว และ "กำลังรอคำสั่ง" (ส่งก่อนนี้บอร์ดไม่ได้รับ)</span></li>
<li><span>จอ Eva Kit (ภาพ: Emulator): อ่าน topic บรรทัดเขียว <code>bento/&lt;ชื่อผู้ใช้&gt;/command</code></span></li>
</ol>
</div>
</div>

---

## กิจกรรม 4 ขั้น 1: รับคำสั่งกลับจากโน้ตบุ๊ก (ต่อ 4)

<div class="play" style="grid-template-columns:1fr 1.1fr">
<div>
<div class="shot"><img src="img/steps/s05/me-cmd.webp" alt="MQTT Explorer ส่วน Publish: เลข 11 ช่อง Topic · เลข 12 ตัวเลือก json · เลข 13 กล่องข้อความ · เลข 14 ปุ่ม PUBLISH · เลข 15 กล่องข้อความ · เลข 16 ปุ่ม PUBLISH · เลข 18 กล่องข้อความ · เลข 19 ปุ่ม PUBLISH" style="max-height:330px"></div>
<div class="credit">ภาพจาก MQTT Explorer บน Linux · ชื่อผู้ใช้ถูกปิดไว้</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 10">
<li><span>MQTT Explorer: ส่วน <b>Publish</b> ช่อง <b>Topic</b> พิมพ์ topic จากขั้น 10</span></li>
<li><span>MQTT Explorer: เลือก <b>json</b></span></li>
<li><span>MQTT Explorer: กล่องข้อความพิมพ์ <code>{"cmd":"count"}</code></span></li>
<li><span>MQTT Explorer: กด <b>PUBLISH</b> ทีละครั้งรวม 3 ครั้ง ทุกครั้งเลขใหญ่บนจอบอร์ด +1</span></li>
<li><span>MQTT Explorer: กล่องข้อความแก้เป็น <code>{"cmd":"beep"}</code></span></li>
<li><span>MQTT Explorer: กด <b>PUBLISH</b> 1 ครั้ง</span></li>
</ol>
</div>
</div>

---

## กิจกรรม 4 ขั้น 1: รับคำสั่งกลับจากโน้ตบุ๊ก (ต่อ 5)

<div class="play" style="grid-template-columns:1fr 1.1fr">
<div>
<div class="shot"><img src="img/steps/s05/sub-result.webp" alt="จอรอคำสั่ง: เลข 17 เลขใหญ่ 4 และป้าย beep" style="max-height:340px"></div>
<div class="credit">ภาพจาก BENTO Emulator (โบรกเกอร์จำลองในเครื่องทดสอบ)</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 16">
<li><span>จอ Eva Kit (ภาพ: Emulator): ดูเลขใหญ่เป็น 4 และป้ายเป็น beep</span></li>
<li><span>MQTT Explorer: กล่องข้อความแก้เป็น <code>hello</code></span></li>
<li><span>MQTT Explorer: กด <b>PUBLISH</b> 1 ครั้ง</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> <code>hello</code> ขึ้นป้ายแดง "ไม่รู้จัก:" และโปรแกรมไม่ตาย · <b>ผ่านเมื่อ</b> โค้ชเห็น "คำสั่งล่าสุด" เปลี่ยนตามที่ส่ง</div>
</div>
</div>

---

## กิจกรรม 4 ขั้น 1: รับคำสั่งกลับจากโน้ตบุ๊ก (ต่อ 6)

<div class="shot"><img src="img/steps/s05/sub-revert.webp" alt="ตัวแก้โค้ดของ BENTO IDE: เลข 20 บรรทัด 22 PASSWORD · เลข 21 บรรทัด 25 WIFI_PASS" style="max-height:190px"></div>
<div class="credit">ภาพจาก BENTO IDE</div>

<div class="play" style="display:block">
<ol class="steps" style="counter-reset:st 19">
<li><span>IDE: บรรทัด 22 แก้รหัสผ่านกลับเป็นตัวยึดเดิมของไฟล์ทันที</span></li>
<li><span>IDE: บรรทัด 25 แก้รหัส Wi-Fi กลับเป็นตัวยึดเดิมของไฟล์</span></li>
</ol>
<div class="see">ส่งจาก Terminal ของ Mac หรือ Linux แทน MQTT Explorer ก็ได้ (ใบงาน)<br><b>ไม่มีบอร์ด Wi-Fi หรือบัญชี:</b> หน้า "ถ้าบอร์ดหรือ Wi-Fi ไม่พร้อม" ดู <code>tiny/pump/cmd</code> คำสั่งที่บอร์ดส่ง</div>
</div>

---

## กิจกรรม 4 ขั้น 1: รับคำสั่งกลับจากโน้ตบุ๊ก (ต่อ 7)

<div class="shot"><img src="img/dots/s05/cmd-topic.webp" alt="ช่อง topic ที่เฝ้าอยู่ bento/&lt;ชื่อผู้ใช้&gt;/command (ชื่อผู้ใช้ปิดด้วยแถบดำ)" style="max-height:160px"></div>
<div class="credit">ภาพจาก BENTO Emulator · topic ที่ส่งจาก MQTT Explorer ต้องตรงกับบรรทัดเขียวนี้ทุกชั้น (แถบดำคือชื่อผู้ใช้ ของคุณคือ <code>bento/&lt;ชื่อผู้ใช้&gt;/command</code>)</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> ไฟ MQTT ไม่เขียว ตรวจบรรทัด 21 และ 22 หรือ Wi-Fi ปิดพอร์ต 8886 · บอร์ดเงียบ topic ที่ส่งต้องตรงกับ <code>TOPIC_CMD</code> ทุกชั้น และเป็นบัญชีเดียวกัน</div>

---

## จอแย่ vs จอดี: "ส่งแล้ว" กับ "ถึงจริงกี่ใบ"

<div class="duo">
<figure><img src="img/steps/s05/s05-pvg-poor.webp" alt="จอ Emulator ของ aiot-s10-03 ขึ้นตัวนับ ส่งไปแล้วกี่ใบ และบรรทัดสถานะ broker ปฏิเสธ โดยไม่มีตัวเลขว่าถึงปลายทางกี่ใบ"><figcaption><b>จอแย่</b> <code>aiot-s10-03-connect-and-publish</code> มีตัวนับ "ส่งไปแล้วกี่ใบ" แต่ไม่มีเลขว่าถึงปลายทางกี่ใบ ข้อความ "ปฏิเสธ" อยู่ในบรรทัดเล็ก ๆ · ส่งแล้ว = ถึง?</figcaption></figure>
<figure><img src="img/steps/s05/s05-pvg-good.webp" alt="จอ Emulator ของ aiot-s10-06 MQTT: เชื่อมต่อแล้ว publish() บอกว่าสำเร็จ 9 เดินทางกลับมาถึงเรา 9 ต่างกัน 0 ใบ"><figcaption><b>จอดี</b> <a href="https://ide.bentoedge.com/?example=aiot-s10-06-sent-is-not-delivered" target="_blank"><code>aiot-s10-06-sent-is-not-delivered</code></a> นับว่าถึงจริงกี่ใบ วางสองเลขเทียบกัน (ภาพถ่ายกลางรอบจาก Emulator ที่ต่อ broker ทดสอบ ไม่ใช่ broker.bentoedge.com โดยแก้ 3 บรรทัดของตัวอย่างให้ชี้ broker ทดสอบ: BROKER กับพอร์ต, <code>mqtt.connect</code> แบบไม่ใช้ TLS และ topic หน้าจอไม่เปลี่ยน ปลายรอบจอจะกลับเป็นออฟไลน์)</figcaption></figure>
</div>

<div class="chal" style="margin-top:.4em"><b>คุยกับเพื่อนข้างโต๊ะ:</b> อันไหนที่โรงงาน/SME ยอมจ่าย เพราะอะไร</div>

<div class="tip"><b>มูลค่าของจอ</b> หัวหน้ากะห้องเย็นของ SME อาหารแช่แข็งดูจอนี้ตอนกราฟหายไป จอดีวางเลขส่งไปกับเลขถึงจริงไว้ข้างกัน เห็นใน 3 วินาทีว่าสายขาดที่ขั้นไหน แทนไล่เช็กทีละชั้น และไม่สั่งปั๊มซ้ำเพราะเชื่อว่าคำสั่งแรกถึงแล้ว</div>

---

## จอแย่ vs จอดี: "ส่งแล้ว" กับ "ถึงจริงกี่ใบ" (ต่อ)

<div class="shot"><img src="img/dots/s05/pvg-good-numbers.webp" alt="สองช่อง publish บอกว่าสำเร็จ 9 กับ เดินทางกลับมาถึงเรา 9 และ ต่างกัน 0 ใบ" style="max-height:230px"></div>
<div class="credit">ภาพจาก BENTO Emulator · จอดี ซูมที่สองเลขวางเทียบกัน</div>

<div class="goal"><b>ลองคิดต่อ (ข้อสันนิษฐาน ไม่ใช่ข้อเท็จจริง):</b> ข้อมูลไม่หายเงียบ ๆ ใบเสร็จและรายงานตรงกับของจริง. เห็นด้วยไหม เพราะอะไร</div>

<div class="tip"><b>ลองต่อเอง:</b> หลังทำกิจกรรม 4 ขั้น 2 เปิด <a href="https://ide.bentoedge.com/?example=aiot-s10-06-sent-is-not-delivered" target="_blank"><code>aiot-s10-06-sent-is-not-delivered</code></a> อีกครั้ง แล้วคิดว่าจะแก้จอนี้ 1 จุดอย่างไร ให้ตอนปกติจอเงียบเป็นสีเทา และใช้สีเฉพาะตอนเลขไม่ตรงกัน</div>

---

## กิจกรรม 4 ขั้น 2: นับว่าถึงจริงกี่ใบ รอบปกติ

<div class="shot"><img src="img/steps/s05/open-sent.webp" alt="BENTO IDE: เลข 1 การ์ด PSoC Edge Eval Kit ในหน้า Welcome · เลข 2 ลิงก์ตัวอย่างบนหน้านี้ · เลข 3 ปุ่ม Open in Python" style="max-height:340px"></div>
<div class="credit">ภาพจาก BENTO IDE · เลขในภาพ = เลขขั้น</div>

<div class="play" style="display:block">
<ol class="steps">
<li><span>IDE: หน้า <b>Welcome</b> คลิกการ์ด <b>PSoC Edge Eval Kit</b></span></li>
<li><span>Chrome: คลิกลิงก์สีน้ำเงินนี้ <a href="https://ide.bentoedge.com/?example=aiot-s10-06-sent-is-not-delivered" target="_blank" style="color:#0b57d0;text-decoration:underline"><code>aiot-s10-06-sent-is-not-delivered</code></a></span></li>
<li><span>IDE: กด <b>Open in Python</b> มุมขวาล่างของหน้าต่างตัวอย่าง</span></li>
</ol>
</div>
<p><b>เป้า</b> ให้บอร์ดส่งข้อความหาตัวเอง แล้วนับว่ากลับมาจริงกี่ใบ</p>

---

## กิจกรรม 4 ขั้น 2: นับว่าถึงจริงกี่ใบ รอบปกติ (ต่อ)

<div class="shot"><img src="img/steps/s05/s-lines.webp" alt="ตัวแก้โค้ดของ BENTO IDE: เลข 4 บรรทัด 21 WIFI_SSID · เลข 5 บรรทัด 22 WIFI_PASS · เลข 6 บรรทัด 25 USERNAME · เลข 7 บรรทัด 26 PASSWORD" style="max-height:230px"></div>
<div class="credit">ภาพจาก BENTO IDE</div>

<div class="play" style="display:block">
<ol class="steps" style="counter-reset:st 3">
<li><span>IDE: บรรทัด 21 ใส่ชื่อ Wi-Fi ใน <code>WIFI_SSID</code></span></li>
<li><span>IDE: บรรทัด 22 ใส่รหัส Wi-Fi ใน <code>WIFI_PASS</code></span></li>
<li><span>IDE: บรรทัด 25 ใส่ชื่อผู้ใช้ใน <code>USERNAME</code></span></li>
<li><span>IDE: บรรทัด 26 ใส่รหัสผ่านใน <code>PASSWORD</code></span></li>
</ol>
</div>

---

## กิจกรรม 4 ขั้น 2: นับว่าถึงจริงกี่ใบ รอบปกติ (ต่อ 2)

<div class="play" style="grid-template-columns:1.2fr 1fr">
<div>
<div class="shot"><img src="img/steps/s05/s-run.webp" alt="BENTO IDE และจอเทียบสองเลข: เลข 8 ปุ่ม Program to Device · เลข 9 บรรทัด ต่างกัน · เลข 10 เลขซ้าย · เลข 11 เลขขวา" style="max-height:400px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 7">
<li><span>IDE: กด <b>Program to Device</b></span></li>
<li><span>จอ Eva Kit (ภาพ: Emulator): รอจนขึ้น "ต่างกัน … ใบ"</span></li>
<li><span>จอ Eva Kit (ภาพ: Emulator): จดเลขซ้าย (บอกว่าส่งแล้ว) ลงตาราง</span></li>
<li><span>จอ Eva Kit (ภาพ: Emulator): จดเลขขวา (กลับมาจริง) ลงตาราง</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> "ต่างกัน … ใบ" เขียวถ้าครบ แดงถ้าไม่ครบ · <b>ผ่านเมื่อ</b> ตารางมีเลขรอบปกติ<br><b>ไม่มีบอร์ด Wi-Fi หรือบัญชี:</b> ดูภาพจอ (ส่ง 10 กลับมา 10) แล้วทำหน้า "ถ้าบอร์ดหรือ Wi-Fi ไม่พร้อม"</div>
</div>
</div>
<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> จอขึ้น "ปฏิเสธ" ตรวจชื่อผู้ใช้ที่หน้า /me และรหัสผ่านบนบัตร (ยังเป็นตัวยึดเดิมหรือเปล่า)</div>

---

## กิจกรรม 4 ขั้น 3: นับว่าถึงจริงกี่ใบ รอบถูกรบกวน

<p><b>เป้า</b> ทำให้เลขซ้ายกับเลขขวาไม่เท่ากันด้วยมือตัวเอง แล้วจดลงแถว "ถูกรบกวน"</p>

<div class="play" style="grid-template-columns:1.2fr 1fr">
<div>
<div class="shot"><img src="img/steps/s05/s3-edit.webp" alt="BENTO IDE: เลข 1 บรรทัด 34 N · เลข 2 บรรทัด 21 WIFI_SSID · เลข 3 บรรทัด 22 WIFI_PASS · เลข 4 ปุ่ม Program to Device" style="max-height:300px"></div>
<div class="credit">ภาพจาก BENTO IDE</div>
</div>
<div>
<ol class="steps">
<li><span>IDE: บรรทัด 34 แก้เป็น <code>N = 60</code></span></li>
<li><span>IDE: บรรทัด 21 ใส่ชื่อ Hotspot มือถือตัวเอง</span></li>
<li><span>IDE: บรรทัด 22 ใส่รหัส Hotspot</span></li>
<li><span>IDE: กด <b>Program to Device</b></span></li>
</ol>
</div>
</div>

---

## กิจกรรม 4 ขั้น 3: นับว่าถึงจริงกี่ใบ รอบถูกรบกวน (ต่อ)

<div class="play" style="grid-template-columns:1.2fr 1fr">
<div>
<div class="shot"><img src="img/steps/s05/s3-run.webp" alt="จอเทียบสองเลข: เลข 5 เลขซ้ายที่ใช้เป็นจังหวะปิด Hotspot · เลข 6 บรรทัดสรุป ต่างกัน" style="max-height:340px"></div>
<div class="credit">ภาพจาก BENTO Emulator กับโบรกเกอร์จำลองที่หยุดตอบกลางรอบ (N = 30) เลขของคุณจะต่างออกไป</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>มือถือ: พอเลขซ้ายบนจอบอร์ดถึงราว 10 ให้ปิด Hotspot</span></li>
<li><span>จอ Eva Kit (ภาพ: Emulator): รอบรรทัดสรุป "ต่างกัน … ใบ" แล้วจดลงตาราง</span></li>
</ol>
<div class="tip">ปุ่มเปิดปิด Hotspot ของมือถือแต่ละรุ่นอยู่ต่างกัน จึงไม่มีภาพ</div>
<div class="see"><b>ผ่านเมื่อ</b> ตารางมีเลขสองรอบ<br><b>ไม่มี Hotspot หรือบอร์ด:</b> โค้ชสาธิตรอบนี้บนโปรเจกเตอร์ ผู้เรียนจดเลขจากจอโค้ช</div>
</div>
</div>

---

## กิจกรรม 4 ขั้น 3: นับว่าถึงจริงกี่ใบ รอบถูกรบกวน (ต่อ 2)

<div class="shot"><img src="img/steps/s05/s3-clean.webp" alt="BENTO IDE: เลข 7 บรรทัด 21 WIFI_SSID · เลข 8 ปุ่ม Program to Device · เลข 9 บรรทัด 22 WIFI_PASS · เลข 10 บรรทัด 26 PASSWORD" style="max-height:220px"></div>
<div class="credit">ภาพจาก BENTO IDE</div>

<div class="play" style="display:block">
<ol class="steps" style="counter-reset:st 6">
<li><span>IDE: บรรทัด 21 และ 22 ใส่ Wi-Fi เดิมกลับ</span></li>
<li><span>IDE: กด <b>Program to Device</b></span></li>
<li><span>IDE: บรรทัด 22 แก้รหัส Wi-Fi กลับเป็นตัวยึดเดิมทันที</span></li>
<li><span>IDE: บรรทัด 26 แก้รหัสผ่านกลับเป็นตัวยึดเดิม</span></li>
</ol>
</div>
<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> ผลต่างเป็น 0 แปลว่าปิด Hotspot ช้าไป ทำรอบนี้ใหม่ · ต่อ Hotspot ไม่ได้ บาง Hotspot ปิดพอร์ต 8886 ถามโค้ช</div>

---

## หัวใจของโค้ด กิจกรรม 4: คำสั่งที่ไม่มีคำตอบ คือคำสั่งที่ยังไม่สำเร็จ

<div class="think"><b>ทวนคาบ 1:</b> ตรวจผลได้ = ส่ง · รอคำตอบ · ดูผลจริง <code>publish()</code> คืน True = ขั้นแรกเท่านั้น โค้ด 2 ชิ้นนี้ฟังให้ทัน แล้วนับของที่กลับมา</div>

<div class="cols">
<div>

```python
# aiot-s10-04-subscribe-command
mqtt.subscribe(TOPIC_CMD)
while True:
    msg = mqtt.get_message()   # A ถามทุกรอบ ห้ามหลับยาว
    if msg is not None:
        topic, raw = msg       # raw เป็น bytes
        try:
            cmd = json.loads(raw.decode())
        except ValueError:     # คนส่งมั่วได้เสมอ
            cmd = {}
    ui.poll()
    time.sleep_ms(LOOP_MS)
```

<div class="shot"><img src="img/steps/s05/code-cmd.webp" alt="จอรอคำสั่ง topic bento/&lt;ชื่อผู้ใช้&gt;/command (ชื่อผู้ใช้ปิดด้วยแถบดำ) A ที่คำสั่งล่าสุด count" style="max-height:100px"></div>

</div>
<div>

```python
# aiot-s10-06-sent-is-not-delivered (ย่อ)
mqtt.subscribe(TOPIC_ECHO)     # ฟัง topic ของตัวเอง
for i in range(1, N + 1):
    if mqtt.publish(TOPIC_ECHO, json.dumps({"seq": i})):
        claimed += 1           # B "เราบอกว่าส่งแล้ว"
    t0 = time.ticks_ms()
    while time.ticks_diff(time.ticks_ms(), t0) < 400:
        if mqtt.get_message() is not None:
            seen += 1          # C "กลับมาจริง"
        time.sleep_ms(20)
```

<div class="shot"><img src="img/steps/s05/code-claimed.webp" alt="B ที่ publish บอกว่าสำเร็จ 10 C ที่เดินทางกลับมาถึงเรา 10" style="max-height:100px"></div>

</div>
</div>

<div class="dots">

A `l_last.text("count")` (s10-04 บรรทัด 184) → ช่องคำสั่งล่าสุดขึ้น count เมื่อ get_message ได้ข้อความ ถามไม่ทัน ใบใหม่ทับใบเก่า (ภาพ A)

B `seg_claim.text(str(claimed))` (s10-06 บรรทัด 147) → เลขซ้าย "publish() บอกว่าสำเร็จ" (ภาพ B)

C `seg_seen.text(str(seen))` (บรรทัด 157) → เลขขวา "เดินทางกลับมาถึงเรา" ไม่เท่าเลขซ้ายเมื่อไร ผลต่างเป็นสีแดง (ภาพ C)

</div>

---

## ถ้าบอร์ดหรือ Wi-Fi ไม่พร้อม: ทำแทนบน Emulator กับ Scene

<div class="play" style="grid-template-columns:1.2fr 1fr">
<div>
<div class="shot"><img src="img/steps/s05/sc-fb-1-4.webp" alt="BENTO Scene: เลข 1 ปุ่มเปลี่ยนระบบ · เลข 2 ถังน้ำเล็ก · เลข 3 ความเร็ว x10 · เลข 4 สวิตช์แผงช่าง" style="max-height:400px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.4</div>
</div>
<div>
<p><b>ก่อนเริ่ม</b> ตัวอย่าง <code>tiny-tank</code> คุย topic จริงกับ Scene เครื่องเดียวกัน ไม่ใช้ Wi-Fi ห้องหรือบัญชี broker</p>
<ol class="steps">
<li><span>Scene: กด <b>เปลี่ยนระบบ</b> มุมบน</span></li>
<li><span>Scene: เลือก <b>ถังน้ำเล็ก</b></span></li>
<li><span>Scene: กด <b>×10</b></span></li>
<li><span>Scene: เปิดสวิตช์ <b>แผงช่าง</b></span></li>
</ol>
</div>
</div>

---

## ถ้าบอร์ดหรือ Wi-Fi ไม่พร้อม: ทำแทนบน Emulator กับ Scene (ต่อ)

<div class="play" style="grid-template-columns:1.2fr 1fr">
<div>
<div class="shot"><img src="img/course/s01-pair-scene.webp" alt="BENTO Scene หน้าต่างจับคู่ BENTO IDE: รหัสและปุ่มคัดลอก" style="max-height:400px"></div>
<div class="credit">ภาพจาก BENTO Scene</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 4">
<li><span>Scene: ถ้า Scene แชร์ให้บอร์ดอยู่แล้ว ไม่ต้องเปลี่ยนการเชื่อมต่อ จับคู่ได้เลย ถ้ายังไม่แชร์ ให้ตั้งเป็น <b>เครื่องนี้เท่านั้น</b> ก่อน › กด <b>จับคู่ BENTO IDE</b> (ขั้นเต็มอยู่ในคาบ 1 กิจกรรม 1 · Scene ต้องเปิดระบบตรงกับตัวอย่าง)</span></li>
<li><span>IDE: ปุ่ม <b>BENTO Scene</b> › วางในช่อง <b>ข้อความ QR</b> › <b>จับคู่ · Pair</b></span></li>
</ol>
</div>
</div>

---

## ถ้าบอร์ดหรือ Wi-Fi ไม่พร้อม: ทำแทนบน Emulator กับ Scene (ต่อ 2)

<div class="shot"><img src="img/steps/s05/open-tiny.webp" alt="BENTO IDE: เลข 7 การ์ด PSoC Edge Eval Kit ในหน้า Welcome · เลข 8 ลิงก์ tiny-tank บนหน้านี้ · เลข 9 ปุ่ม Open in Python" style="max-height:300px"></div>
<div class="credit">ภาพจาก BENTO IDE</div>

<div class="play" style="display:block">
<ol class="steps" style="counter-reset:st 6">
<li><span>IDE: หน้า <b>Welcome</b> คลิกการ์ด <b>PSoC Edge Eval Kit</b></span></li>
<li><span>Chrome: คลิกลิงก์สีน้ำเงินนี้ <a href="https://ide.bentoedge.com/?example=tiny-tank" target="_blank" style="color:#0b57d0;text-decoration:underline"><code>tiny-tank</code></a></span></li>
<li><span>IDE: กด <b>Open in Python</b></span></li>
</ol>
</div>

---

## ถ้าบอร์ดหรือ Wi-Fi ไม่พร้อม: ทำแทนบน Emulator กับ Scene (ต่อ 3)

<div class="play" style="grid-template-columns:1.2fr 1fr">
<div>
<div class="shot"><img src="img/steps/s05/fb-ide-9-10.webp" alt="ตัวแก้โค้ดของ BENTO IDE (ภาพนี้ถ่ายตอนยังวาง 5 บรรทัด ตอนนี้ปล่อย SCENE_IP ว่างไว้)" style="max-height:380px"></div>
<div class="credit">ภาพจาก BENTO IDE · IP ถูกปิดไว้</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 9">
<li><span>IDE: ดูบรรทัด 1 ยังเป็น <code>SCENE_IP = ""</code> ไม่ต้องแก้</span></li>
<li><span>IDE: ไม่ต้องวาง 5 บรรทัด IDE ใส่ที่อยู่และพอร์ตให้เองตอนกด <b>Run on Emulator</b></span></li>
</ol>
<div class="see"><b>ตรวจ:</b> บรรทัด 1 ยังเป็น <code>SCENE_IP = ""</code></div>
</div>
</div>

---

## ถ้าบอร์ดหรือ Wi-Fi ไม่พร้อม: ทำแทนบน Emulator กับ Scene (ต่อ 4)

<div class="play" style="grid-template-columns:1.2fr 1fr">
<div>
<div class="shot"><img src="img/steps/s05/fb-run-11.webp" alt="BENTO IDE: เลข 12 ปุ่ม Run on Emulator" style="max-height:70px"></div>
<div class="shot"><img src="img/steps/s05/allow-12.webp" alt="กล่องขออนุญาตของ Chrome: เลข 13 ปุ่ม Allow" style="max-height:300px"></div>
<div class="credit">ภาพจาก BENTO IDE ใน Chrome · ชื่อเว็บถูกปิดไว้</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 11">
<li><span>IDE: บอร์ดมีปัญหา: กด <b>▶ Run on Emulator</b></span></li>
<li><span>Chrome: ถาม <b>Access other apps and services on this device</b> ให้กด <b>Allow</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอจำลองเปิดทางขวาของ IDE</div>
</div>
</div>

---

## ถ้าบอร์ดหรือ Wi-Fi ไม่พร้อม: ทำแทนบน Emulator กับ Scene (ต่อ 5)

<div class="play" style="grid-template-columns:1.2fr 1fr">
<div>
<div class="shot"><img src="img/steps/s05/fb-emu-13-14.webp" alt="จอจำลอง: เลข 14 ป้าย LIVE · เลข 15 ปุ่มเปิด/ปิดปั๊ม" style="max-height:210px"></div>
<div class="credit">ภาพจาก BENTO Emulator</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 13">
<li><span>Emulator: รอป้ายมุมขวาบนของจอจำลองเป็น <b>LIVE</b></span></li>
<li><span>Emulator: แตะ <b>เปิด/ปิดปั๊ม</b> (ก่อน Stop แตะปิดปั๊มก่อน)</span></li>
</ol>
</div>
</div>

---

## ถ้าบอร์ดหรือ Wi-Fi ไม่พร้อม: ทำแทนบน Emulator กับ Scene (ต่อ 6)

<div class="play" style="grid-template-columns:1.2fr 1fr">
<div>
<div class="shot"><img src="img/steps/s05/fb-scene-log-15.webp" alt="BENTO Scene: เลข 16 แผงข้อความ MQTT" style="max-height:300px"></div>
<div class="credit">ภาพจาก BENTO Scene · แถวในภาพมีของระบบอื่นปนอยู่ ดูแถว tiny/</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 15">
<li><span>Scene: ดูแผง <b>ข้อความ MQTT</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> <code>tiny/tank</code> Scene ส่ง <code>{"level":…,"pump":…}</code> · <code>tiny/pump/cmd</code> บอร์ดส่ง <code>{"on":…}</code> · <code>tiny/pump/state</code> Scene ตอบกลับ คำสั่งกับคำตอบมาเป็นคู่</div>
</div>
</div>

---

## ถ้าบอร์ดหรือ Wi-Fi ไม่พร้อม: ทำแทนบน Emulator กับ Scene (ต่อ 7)

<div class="shot"><img src="img/dots/s05/mission-first-fill.webp" alt="แท็บภารกิจของถังน้ำเล็ก กติกาภายใน 30 วินาทีหลัง tank.level_pct ไม่เกิน 20 ปั๊มต้องเปิด" style="max-height:200px"></div>
<div class="credit">ภาพจาก BENTO Scene ถังน้ำเล็ก แท็บภารกิจ: Scene ตรวจตามกติกาในแถวเหล่านี้</div>

<div class="tip">ภารกิจ <b>เติมน้ำให้ถัง แล้วปิดปั๊มก่อนน้ำล้น</b> (<code>first_fill</code>) ของถังน้ำเล็ก: ตัวอย่างที่ยังไม่แก้ และไม่มีใครแตะปุ่มปั๊ม Scene ตัดสิน <b>ไม่ผ่าน</b> (ปั๊มไม่เปิดภายใน 30 วินาทีหลังระดับ ≤ 20) วิธีทำให้ผ่านอยู่ในคาบ 1</div>

---

<!-- _class: sec -->

<div class="when">2:15 – 2:45 · งานรวม (ระดับ 5) · Eva Kit เท่านั้น</div>

# งานรวม · ล็อกสายด้วย MQTTs

<div class="lead">วันนี้เราขึ้นบันไดขั้น 2 คือโหมด TLS ของ BENTO Scene บนโน้ตบุ๊กของตัวเอง</div>

<img src="img/guide/fnd_ladder_th.svg" alt="บันไดการป้องกันห้าขั้นของ BENTO Scene" style="max-height:400px;background:#fff;border-radius:12px;padding:6px">

<div class="credit" style="color:#e3f2fd">คู่มือ BENTO Scene บทเรียนที่ 0</div>

---

## ท่อสองแบบ: MQTT ซองเปิด กับ MQTTS ท่อปิดผนึก

<div class="cols">
<div class="c55">
<div class="fig">
<svg viewBox="0 0 1100 440" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:330px" role="img" aria-label="ข้อความเดียวกันบนพอร์ตธรรมดาถูกคนในวง Wi-Fi อ่านออก ส่วนบนพอร์ต TLS อ่านไม่ออก">
<text x="20" y="30" font-size="21" font-weight="700" fill="#e65100">MQTT ธรรมดา · ไม่เข้ารหัส (พอร์ตมาตรฐาน 1883)</text>
<path d="M192 100 H908" stroke="#ffb74d" stroke-width="4" stroke-dasharray="10 8"/>
<rect x="20" y="60" width="170" height="80" rx="14" fill="#e3f2fd" stroke="#1e88e5" stroke-width="4"/>
<text x="105" y="108" font-size="22" font-weight="700" fill="#1565c0" text-anchor="middle">Eva Kit</text>
<rect x="910" y="60" width="170" height="80" rx="14" fill="#ede7f6" stroke="#5e35b1" stroke-width="4"/>
<text x="995" y="96" font-size="20" font-weight="700" fill="#4527a0" text-anchor="middle">broker</text>
<text x="995" y="122" font-size="14" fill="#37474f" text-anchor="middle">พอร์ตธรรมดา</text>
<rect x="522" y="148" width="56" height="36" rx="4" fill="#37474f"/><path d="M512 188 h76 l-7 8 h-62z" fill="#546e7a"/><ellipse cx="550" cy="166" rx="16" ry="9" fill="#fff"/><circle cx="550" cy="166" r="5" fill="#37474f"/>
<text x="550" y="218" font-size="15" fill="#546e7a" text-anchor="middle">คนในวง Wi-Fi เดียวกัน</text>
<g opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.42;0.43;0.95;1"/>
<path d="M550 114 V146" stroke="#c62828" stroke-width="3" stroke-dasharray="5 4"/>
<rect x="600" y="146" width="300" height="60" rx="10" fill="#fff3e0" stroke="#e65100" stroke-width="2"/>
<text x="614" y="170" font-size="14" font-family="monospace" fill="#37474f">bento/&lt;ผู้ใช้&gt;/eva-07/telemetry</text>
<text x="614" y="195" font-size="17" font-weight="700" font-family="monospace" fill="#e65100">{"count":7}</text>
<text x="888" y="195" font-size="17" font-weight="700" fill="#c62828" text-anchor="end">อ่านออกหมด</text>
</g>
<g><rect x="-50" y="-16" width="100" height="32" rx="4" fill="#fff" stroke="#ef6c00" stroke-width="3"/><text y="6" font-size="14" font-family="monospace" fill="#e65100" text-anchor="middle">{"count":7}</text><animateMotion dur="6s" repeatCount="indefinite" path="M240 100 H860" keyPoints="0;0;1;1" keyTimes="0;0.05;0.8;1" calcMode="linear"/></g>
<text x="20" y="252" font-size="21" font-weight="700" fill="#2e7d32">MQTTS (TLS) · พอร์ต TLS ของ Scene = พอร์ต MQTT + 7000</text>
<rect x="192" y="296" width="716" height="48" rx="24" fill="#e8f5e9" stroke="#2e7d32" stroke-width="4"/>
<rect x="536" y="270" width="28" height="22" rx="4" fill="#2e7d32"/><path d="M542 270 v-7 a8 8 0 0 1 16 0 v7" fill="none" stroke="#2e7d32" stroke-width="4"/>
<rect x="20" y="280" width="170" height="80" rx="14" fill="#e3f2fd" stroke="#1e88e5" stroke-width="4"/>
<text x="105" y="328" font-size="22" font-weight="700" fill="#1565c0" text-anchor="middle">Eva Kit</text>
<rect x="910" y="280" width="170" height="80" rx="14" fill="#ede7f6" stroke="#5e35b1" stroke-width="4"/>
<text x="995" y="316" font-size="20" font-weight="700" fill="#4527a0" text-anchor="middle">server</text>
<text x="995" y="342" font-size="15" fill="#37474f" text-anchor="middle">BENTO Scene</text>
<rect x="900" y="372" width="190" height="34" rx="8" fill="#e8f5e9" stroke="#2e7d32" stroke-width="2"/><path d="M912 389 l6 6 l12 -13" fill="none" stroke="#2e7d32" stroke-width="3"/>
<text x="1004" y="395" font-size="15" font-weight="700" fill="#2e7d32" text-anchor="middle">ใบรับรองตรง: ตัวจริง</text>
<rect x="522" y="368" width="56" height="36" rx="4" fill="#37474f"/><path d="M512 408 h76 l-7 8 h-62z" fill="#546e7a"/><ellipse cx="550" cy="386" rx="16" ry="9" fill="#fff"/><circle cx="550" cy="386" r="5" fill="#37474f"/>
<text x="550" y="436" font-size="15" fill="#546e7a" text-anchor="middle">คนในวง Wi-Fi เดียวกัน</text>
<g opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.42;0.43;0.95;1"/>
<path d="M550 346 V366" stroke="#2e7d32" stroke-width="3" stroke-dasharray="5 4"/>
<rect x="600" y="366" width="280" height="50" rx="10" fill="#f1f8e9" stroke="#2e7d32" stroke-width="2"/>
<text x="614" y="388" font-size="14" font-family="monospace" fill="#37474f">17 03 03 00 19 91 b0 98 57</text>
<text x="866" y="408" font-size="16" font-weight="700" fill="#2e7d32" text-anchor="end">อ่านไม่ออก</text>
</g>
<g><rect x="-50" y="-14" width="100" height="28" rx="4" fill="#1b2a1f"/><text y="5" font-size="13" font-family="monospace" fill="#7ee787" text-anchor="middle">17 03 03 00</text><animateMotion dur="6s" repeatCount="indefinite" path="M240 320 H860" keyPoints="0;0;1;1" keyTimes="0;0.05;0.8;1" calcMode="linear"/></g>
</svg>
</div>
</div>
<div>
<div class="shot"><img src="img/guide/tls_wire_th.svg" alt="ไบต์ที่บันทึกได้จากพอร์ต 1883 อ่านหัวข้อและคำสั่งออก ส่วนพอร์ต 8883 เห็นแค่ application_data" style="max-height:300px;background:#fff"></div>
<div class="credit">ของจริง: คำสั่งเดียวกัน ดักได้จากสองพอร์ต · คู่มือ BENTO Scene ตอนที่ 10 · ไบต์จริงที่คัดลอกจากการเชื่อมต่อบนเครื่องเดียวกัน</div>
</div>
</div>

<div class="tip">ภาพขวา: พอร์ตธรรมดา 1883 อ่านออกทุกตัว ส่วนพอร์ต TLS (ในภาพคือ 8883) อ่านไม่ออกเลย · TLS ให้สองอย่าง เข้ารหัสทางเดิน และตรวจว่าปลายทางเป็นตัวจริง แต่ค่าที่วัดผิดตั้งแต่ต้น ไปถึงก็ยังผิด · กิจกรรม 3 ใช้ท่อปิดผนึกนี้แล้ว (<code>broker.bentoedge.com</code> พอร์ต 8886) งานรวมเปิดแถว TLS ของ Scene บนโน้ตบุ๊กเราเอง</div>

---

## งานรวม ขั้น 1: แชร์ Scene ในเครือข่ายของห้อง

<div class="play" style="grid-template-columns:1.2fr 1fr">
<div>
<div class="shot"><img src="img/steps/s05/sc-share-1-4.webp" alt="BENTO Scene: เลข 1 ชื่อโปรแกรม BENTO Scene · เลข 2 ปุ่มเปลี่ยนระบบ · เลข 3 ถังน้ำเล็ก · เลข 4 สวิตช์แผงช่าง · เลข 5 ป้าย เครื่องนี้เท่านั้น" style="max-height:430px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.4</div>
</div>
<div>
<ol class="steps">
<li><span>Scene: เปิดโปรแกรม <b>BENTO Scene</b> บนโน้ตบุ๊ก</span></li>
<li><span>Scene: กด <b>เปลี่ยนระบบ</b></span></li>
<li><span>Scene: เลือก <b>ถังน้ำเล็ก</b></span></li>
<li><span>Scene: เปิดสวิตช์ <b>แผงช่าง</b></span></li>
<li><span>Scene: กดป้าย <b>เครื่องนี้เท่านั้น</b></span></li>
</ol>
</div>
</div>

---

## งานรวม ขั้น 1: แชร์ Scene ในเครือข่ายของห้อง (ต่อ)

<div class="play" style="grid-template-columns:1.2fr 1fr">
<div>
<div class="shot"><img src="img/steps/s05/sc-share-5-8.webp" alt="หน้าต่างแชร์และจับคู่ของ BENTO Scene: เลข 6 ปุ่มตั้งรหัสลับแล้วแชร์ในเครือข่ายนี้ · เลข 7 ช่องรหัสลับ · เลข 8 ช่องพิมพ์ซ้ำ · เลข 9 ปุ่มตั้งรหัสลับและล็อกเลย" style="max-height:430px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.4</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 5">
<li><span>Scene: หน้าต่าง <b>แชร์และจับคู่</b> กด <b>ตั้งรหัสลับแล้วแชร์ในเครือข่ายนี้</b></span></li>
<li><span>Scene: ช่อง <b>รหัสลับ</b> พิมพ์รหัสเอง 12 ตัวอักษรขึ้นไป</span></li>
<li><span>Scene: ช่อง <b>พิมพ์ซ้ำ</b> ใส่รหัสเดิม (จำไว้เอง ห้ามจดลงไฟล์ที่ส่งงาน)</span></li>
<li><span>Scene: กด <b>ตั้งรหัสลับและล็อกเลย</b></span></li>
</ol>
<div class="tip" style="font-size:.64em"><b>จากนี้ Emulator ต้องจับคู่ BENTO IDE ก่อน</b> · BENTO IDE จำการจับคู่ครั้งล่าสุดเท่านั้น เปลี่ยนไปใช้อีกระบบ หรือกลับมาจากระบบอื่นที่จับคู่ไว้ ให้จับคู่ใหม่ (ขั้นพร้อมภาพ: <a href="esi-s02.html#45">คาบ 2</a>)</div>
</div>
</div>



---

## งานรวม ขั้น 1: แชร์ Scene ในเครือข่ายของห้อง (ต่อ 2)

<div class="play" style="grid-template-columns:1.2fr 1fr">
<div>
<div class="shot"><img src="img/steps/s05/sc-share-9-10.webp" alt="BENTO Scene: เลข 10 ปุ่มแชร์ตอนนี้ · เลข 11 ป้าย แชร์แล้ว เฉพาะที่จับคู่" style="max-height:400px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.4 · ที่อยู่เครื่องถูกปิดไว้</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 9">
<li><span>Scene: หน้าต่าง <b>แชร์ในเครือข่ายนี้เลยไหม</b> กด <b>แชร์ตอนนี้</b> (ไม่ใช่ <b>ไว้ทีหลัง</b>)</span></li>
<li><span>Scene: รอโบรกเกอร์เริ่มใหม่ จนป้ายเป็น <b>แชร์แล้ว · เฉพาะที่จับคู่</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> <b>IP เครื่องนี้</b> บนแผงต่อบอร์ดไม่ใช่ 127.0.0.1 และกรอบบนแผงไม่เป็นสีเหลืองแล้ว</div>
</div>
</div>

---

## งานรวม ขั้น 2: เปิด TLS ก่อนจับคู่

<div class="shot"><img src="img/steps/s05/tls-click-1.webp" alt="BENTO Scene: เลข 1 ปุ่มตั้งค่า" style="max-height:200px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.4</div>

<div class="play" style="display:block">
<ol class="steps">
<li><span>Scene: กด <b>ตั้งค่า</b> มุมขวาบน</span></li>
</ol>
</div>

---

## งานรวม ขั้น 2: เปิด TLS ก่อนจับคู่ (ต่อ)

<div class="shot"><img src="img/steps/s05/tls-click-2.webp" alt="BENTO Scene: เลข 2 เมนูความปลอดภัย ใต้การเชื่อมต่อ" style="max-height:370px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.4</div>

<div class="play" style="display:block">
<ol class="steps" style="counter-reset:st 1">
<li><span>Scene: เมนูซ้ายใต้ <b>การเชื่อมต่อ</b> กด <b>ความปลอดภัย</b></span></li>
</ol>
</div>

---

## งานรวม ขั้น 2: เปิด TLS ก่อนจับคู่ (ต่อ 2)

<div class="shot"><img src="img/steps/s05/tls-click-3.webp" alt="BENTO Scene: เลข 3 ตัวเลือก TLS ฝั่งโบรกเกอร์" style="max-height:370px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.3 · เลือกแล้วจุดเป็นสีส้ม</div>

<div class="play" style="display:block">
<ol class="steps" style="counter-reset:st 2">
<li><span>Scene: ที่หัวข้อ <b>โหมด TLS ของโบรกเกอร์</b> (ยังไม่เห็นให้เลื่อนลง) เลือก <b>TLS ฝั่งโบรกเกอร์</b></span></li>
</ol>
</div>

---

## งานรวม ขั้น 2: เปิด TLS ก่อนจับคู่ (ต่อ 3)

<div class="shot"><img src="img/steps/s05/tls-click-4.webp" alt="BENTO Scene: เลข 4 ปุ่มบันทึกและเริ่มโบรกเกอร์ใหม่" style="max-height:300px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.3</div>

<div class="play" style="display:block">
<ol class="steps" style="counter-reset:st 3">
<li><span>Scene: กด <b>บันทึกและเริ่มโบรกเกอร์ใหม่</b></span></li>
</ol>
</div>

<div class="tip">ต้องใช้ Eva Kit 1.13.2 ขึ้นไปเมื่อจับคู่ตอนโหมด TLS ของโบรกเกอร์เปิด (คนละเรื่องกับ 1.13.4 ที่ใช้ต่อโบรกเกอร์ห้องเรียน) (Scene 0.6.7 ไม่รับรุ่นเก่ากว่า) · บอร์ดที่เคยจับคู่ตอน Scene เปิดโหมด TLS ด้วยเฟิร์มแวร์รุ่นเก่า ถอนสิทธิ์แล้วจับคู่ใหม่ · ขั้นจับคู่เองยังไม่เข้ารหัส จับคู่บนเครือข่ายของห้องที่ไว้ใจได้</div>

---

## งานรวม ขั้น 2: เปิด TLS ก่อนจับคู่ (ต่อ 4)

<div class="shot"><img src="img/steps/s05/tls-now-5.webp" alt="BENTO Scene: เลข 5 แถวตอนนี้ เปิด TLS ฝั่งโบรกเกอร์" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO Scene</div>

<div class="play" style="display:block">
<ol class="steps" style="counter-reset:st 4">
<li><span>Scene: ดูหัวข้อ <b>สถานะ TLS</b> แถว <b>ตอนนี้</b> ต้องขึ้น <b>เปิด TLS ฝั่งโบรกเกอร์</b> (พอร์ตต่างกันทุกเครื่อง ในไฟล์ไม่ต้องใส่เลขพอร์ต)</span></li>
</ol>
<div class="see"><b>ยังไม่ขึ้น:</b> ยังไม่ได้กด <b>บันทึกและเริ่มโบรกเกอร์ใหม่</b> กดอีกครั้งแล้วดูแถวนี้อีกที</div>
</div>

---

## งานรวม ขั้น 2: เปิด TLS ก่อนจับคู่ (ต่อ 5)

<div class="shot"><img src="img/steps/s05/tls-close-6.webp" alt="BENTO Scene: เลข 6 ปุ่ม ✕" style="max-height:280px"></div>
<div class="credit">ภาพจาก BENTO Scene</div>

<div class="play" style="display:block">
<ol class="steps" style="counter-reset:st 5">
<li><span>Scene: กด <b>✕</b> ปิดหน้าตั้งค่า</span></li>
</ol>
</div>

---

## งานรวม ขั้น 3: จับคู่ Eva Kit (สร้างรหัส)

<div class="play" style="grid-template-columns:1.2fr 1fr">
<div>
<div class="shot"><img src="img/steps/s05/sc-pair-1-2.webp" alt="BENTO Scene: เลข 1 ป้าย แชร์แล้ว เฉพาะที่จับคู่ · เลข 2 ปุ่มจับคู่บอร์ด" style="max-height:400px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.4</div>
</div>
<div>
<ol class="steps">
<li><span>Scene: กดป้าย <b>แชร์แล้ว · เฉพาะที่จับคู่</b></span></li>
<li><span>Scene: หน้าต่าง <b>แชร์และจับคู่</b> กด <b>จับคู่บอร์ด</b></span></li>
</ol>
<div class="tip">ไม่มีปุ่ม <b>จับคู่บอร์ด</b>: ป้ายยังเป็น <b>เครื่องนี้เท่านั้น</b> กลับไปแชร์ Scene ในขั้น 1 ก่อน</div>
</div>
</div>

---

## งานรวม ขั้น 3: จับคู่ Eva Kit (สร้างรหัส) (ต่อ)

<div class="play" style="grid-template-columns:1.2fr 1fr">
<div>
<div class="shot"><img src="img/steps/s05/sc-pair-3-5.webp" alt="ฟอร์มจับคู่บอร์ดของ BENTO Scene: เลข 3 ช่องชื่อบอร์ด · เลข 4 ชนิดอุปกรณ์และบทบาท · เลข 5 ปุ่มสร้างรหัส" style="max-height:430px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.4</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 2">
<li><span>Scene: ช่อง <b>ชื่อบอร์ด</b> แก้ <code>dk-01</code> เป็น <code>eva-&lt;เลขโต๊ะ&gt;</code> (เช่น <code>eva-07</code>)</span></li>
<li><span>Scene: ดู <b>ชนิดอุปกรณ์</b> เป็น <b>บอร์ด BENTO</b> และ <b>บทบาท</b> เป็น <b>เซนเซอร์ (ส่งค่าอย่างเดียว)</b></span></li>
<li><span>Scene: กด <b>สร้างรหัส</b></span></li>
</ol>
<div class="tip">ช่อง <b>เครือข่ายนี้เป็นของฉัน</b> ไม่ต้องติ๊ก Scene จะได้ถามให้กด <b>รับบอร์ดนี้</b> ก่อน · รหัสใช้ได้ครั้งเดียว ภายใน 10 นาที</div>
</div>
</div>

---

## งานรวม ขั้น 3: จับคู่ Eva Kit (สร้างรหัส) (ต่อ 2)

<div class="play" style="grid-template-columns:1.2fr 1fr">
<div>
<div class="shot"><img src="img/steps/s05/sc-pair-sheet-6-7.webp" alt="แผ่นรหัสจับคู่ของ BENTO Scene: เลข 6 รหัสจับคู่ · เลข 7 ที่อยู่สำหรับบอร์ดบน Wi-Fi นี้" style="max-height:430px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.9.4 กับบอร์ดจำลอง · รหัสและที่อยู่ถูกปิดไว้</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 5">
<li><span>Scene: อ่านรหัสบนแผ่นรหัส</span></li>
<li><span>Scene: อ่านที่อยู่ <code>IP:พอร์ต</code> บรรทัด <b>… สำหรับบอร์ดบน Wi-Fi นี้</b></span></li>
</ol>
<div class="tip">แผ่นรหัสเตือน: เฟิร์มแวร์ก่อน Eva 1.13.2 ต้องอัปเดตก่อนจับคู่</div>
</div>
</div>

---

## งานรวม ขั้น 3 (ต่อ): ใส่รหัสที่ TERMINAL ของ IDE แล้วกดรับบอร์ดนี้

<div class="play" style="grid-template-columns:1.2fr 1fr">
<div>
<div class="shot"><img src="img/steps/s05/term-8-10.webp" alt="BENTO IDE: เลข 8 ปุ่ม Terminal · เลข 9 บรรทัด import mqtt · เลข 10 บรรทัด mqtt.pair" style="max-height:330px"></div>
<div class="credit">ภาพจาก BENTO IDE (ต่อบอร์ดอยู่)</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 7">
<li><span>IDE: (ต่อ Eva Kit อยู่) ถ้ายังไม่เห็นแถบ TERMINAL ด้านล่าง กดปุ่ม <b>Terminal</b></span></li>
<li><span>TERMINAL: พิมพ์ <code>import mqtt</code> แล้วกด Enter</span></li>
<li><span>Scene: กดปุ่ม <b>คัดลอกบรรทัด</b> (ได้ 2 บรรทัด) › TERMINAL: วาง กด Home (Mac: ⌘+←) ถ้าเห็น <code>import mqtt mqtt.pair</code> ติดกัน พิมพ์ <code>;</code> หลัง <code>import mqtt</code> แล้วกด Enter</span></li>
</ol>
</div>
</div>

```python
mqtt.pair("<รหัสจาก Scene>", "<IP จากแผ่นรหัส>")
```

<div class="dots">

<code>mqtt.pair(...)</code> → Scene ขึ้นการ์ด "บอร์ดขอเข้าร่วม" · ต้องกด "รับบอร์ดนี้" ภายใน 90 วินาที · Scene ใส่พอร์ตมาให้ในบรรทัดแล้ว · <b>Wi-Fi บล็อก → ใช้โบรกเกอร์ภายนอก (ดูคาบ 3 หน้า 34–37)</b>

</div>

---

## งานรวม ขั้น 3 (ต่อ): ใส่รหัสที่ TERMINAL ของ IDE แล้วกดรับบอร์ดนี้ (ต่อ)

<div class="play" style="grid-template-columns:1.4fr 1fr">
<div>
<div class="shot"><img src="img/steps/s05/sc-pair-card-11-12.webp" alt="การ์ดบอร์ดขอเข้าร่วม: เลข 11 ชื่ออุปกรณ์ · เลข 12 ปุ่มรับบอร์ดนี้" style="max-height:430px"></div>
<div class="credit">ภาพการ์ดถ่ายจาก BENTO Scene 0.9.4 กับบอร์ดจำลอง · ที่อยู่ถูกปิดไว้</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 10">
<li><span>Scene: ตรวจ <b>ชื่ออุปกรณ์</b> และ <b>ที่อยู่ IP</b> บนการ์ด <b>บอร์ดขอเข้าร่วม</b> ว่าเป็นบอร์ดของเรา</span></li>
<li><span>Scene: กด <b>รับบอร์ดนี้</b></span></li>
</ol>
<div class="tip">ภาพมาจากการทดลองอีกชุด การ์ดของเราต้องขึ้นชื่อ <code>eva-&lt;เลขโต๊ะ&gt;</code> และบทบาท <b>เซนเซอร์</b></div>
<div class="warn"><b>ถ้าไม่เห็นแบบนี้:</b> การ์ด <b>บอร์ดขอเข้าร่วม</b> ไม่ขึ้น: รหัสหมดอายุ (10 นาที) หรือเกินเวลารอ กด <b>สร้างรหัสใหม่</b> แล้วพิมพ์ใหม่</div>
</div>
</div>

---

## งานรวม ขั้น 3 (ต่อ): ใส่รหัสที่ TERMINAL ของ IDE แล้วกดรับบอร์ดนี้ (ต่อ 2)

<div class="shot"><img src="img/steps/s05/sc-pair-done-13.webp" alt="แผ่นรหัส: เลข 13 ปุ่มเสร็จ" style="max-height:300px"></div>
<div class="credit">ภาพจากบอร์ดจริงกับ BENTO Scene 0.7.4 · ที่อยู่ถูกปิดไว้</div>

<div class="play" style="display:block">
<ol class="steps" style="counter-reset:st 12">
<li><span>Scene: เมื่อการ์ดปิด กด <b>เสร็จ</b> บนแผ่นรหัส</span></li>
</ol>
</div>

---

## งานรวม ขั้น 4 (เปิดไฟล์): คัดลอกไฟล์ของคอร์สจาก GitHub ไปวางใน BENTO IDE

<div class="play" style="grid-template-columns:1.4fr 1fr">
<div>
<div class="shot"><img src="img/steps/s05/gh-1-2.webp" alt="หน้าไฟล์บน GitHub: เลข 1 ลิงก์ s05_scene_tls_publish.py บนหน้านี้ · เลข 2 ไอคอน Copy raw file" style="max-height:380px"></div>
<div class="credit">ภาพจาก GitHub</div>
</div>
<div>
<ol class="steps">
<li><span>Chrome: เปิดลิงก์ <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s05-mqtt-mqtts/examples/s05_scene_tls_publish.py" target="_blank"><code>s05_scene_tls_publish.py</code></a></span></li>
<li><span>Chrome: กดไอคอน <b>Copy raw file</b> ข้างปุ่ม <b>Raw</b> มุมขวาบนของกรอบโค้ด</span></li>
</ol>
<div class="tip">ไฟล์นี้เป็นของคอร์ส ไม่มีใน Examples</div>
</div>
</div>

---

## งานรวม ขั้น 4 (เปิดไฟล์): คัดลอกไฟล์ของคอร์สจาก GitHub ไปวางใน BENTO IDE (ต่อ)

<div class="play" style="grid-template-columns:1fr 1.1fr">
<div>
<div class="shot"><img src="img/steps/s05/gh-paste-3-6.webp" alt="BENTO IDE: เลข 3 แท็บ Python · เลข 4 ตัวแก้โค้ด · เลข 5 โค้ดที่เลือกทั้งไฟล์ · เลข 6 ไฟล์หลังวาง" style="max-height:440px"></div>
<div class="credit">ภาพจาก BENTO IDE</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 2">
<li><span>IDE: กดแท็บ <b>Python</b> (ป้าย MICROPYTHON ขึ้น Editable)</span></li>
<li><span>IDE: คลิกในตัวแก้โค้ด</span></li>
<li><span>IDE: กด Ctrl+A (Mac ⌘A) เลือกทั้งไฟล์</span></li>
<li><span>IDE: กด Ctrl+V (Mac ⌘V) วางทับ</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> บรรทัด 1 ขึ้น <code># s05_scene_tls_publish.py</code> ไฟล์ยาว 169 บรรทัด บรรทัด 37 คือ <code>SCENE_IP = ""</code></div>
</div>
</div>

---

## งานรวม ขั้น 4–6: ส่งจริงผ่านพอร์ต TLS

<div class="play" style="grid-template-columns:.62fr 1.38fr">
<div>
<div class="shot"><img src="img/steps/s05/code-tls.webp" alt="แผงต่อบอร์ดของ Scene A ที่ป้าย TLS ข้างชื่อ B ที่บรรทัด PREFIX tiny ในกล่องคัดลอก" style="max-height:330px"></div>
<div class="credit">ภาพจาก BENTO Scene · บอร์ดทดสอบ tls-watch บน Scene ที่ยังไม่แชร์ ของคุณจะเป็น eva-&lt;เลขโต๊ะ&gt;</div>
<div class="dots">

A `ok = mqtt.connect(tls=True)` (บรรทัด 122) → ป้าย TLS ข้างชื่อบอร์ดในแผงต่อบอร์ด (ภาพ A)

B `PREFIX = "tiny/"` (บรรทัด 39) → ค่าเดียวกับบรรทัด PREFIX ในกล่องคัดลอกของ Scene (ภาพ B)

</div>
</div>
<div>

```python
# sessions/s05-mqtt-mqtts/examples/s05_scene_tls_publish.py
SCENE_IP = ""          # บรรทัด 37: IP โน้ตบุ๊กที่เปิด Scene (ว่าง = SIM)
PREFIX = "tiny/"       # B บรรทัด 39: ถังน้ำเล็ก ไม่ต้องแก้
DESK = "00"            # บรรทัด 40: เลขโต๊ะ 2 หลัก
TOPIC = PREFIX + "dev/" + DEVICE + "/telemetry"  # พื้นที่ของบอร์ดเอง
if not (hasattr(mqtt, "paired") and mqtt.paired()):
    show_link("LOST")
ok = mqtt.connect(tls=True)   # A ที่อยู่ พอร์ต CA จากที่จับคู่ · อยู่ใน try
mqtt.publish(TOPIC, payload)                         # ทุก 5 วินาที
```

</div>
</div>

---

## งานรวม ขั้น 4–6: ส่งจริงผ่านพอร์ต TLS (ต่อ)

<div class="play" style="grid-template-columns:1.2fr 1fr">
<div>
<div class="shot"><img src="img/steps/s05/sc-tls-ip-7-8.webp" alt="BENTO Scene แผงต่อบอร์ด: เลข 7 บรรทัด วิธีต่อบอร์ดใหม่ · เลข 8 ไอคอนคัดลอก IP" style="max-height:420px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.4 · IP ถูกปิดไว้</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 6">
<li><span>Scene: แผง <b>ต่อบอร์ด</b> กด <b>▸ วิธีต่อบอร์ดใหม่</b> (ถ้ายังพับอยู่)</span></li>
<li><span>Scene: กดไอคอนคัดลอกข้าง <b>IP</b></span></li>
</ol>
</div>
</div>

---

## งานรวม ขั้น 4–6: ส่งจริงผ่านพอร์ต TLS (ต่อ 2)

<div class="play" style="grid-template-columns:1.2fr 1fr">
<div>
<div class="shot"><img src="img/steps/s05/t-ip.webp" alt="BENTO IDE: เลข 9 บรรทัด 37 SCENE_IP · เลข 10 บรรทัด 40 DESK · เลข 11 ปุ่ม Program to Device" style="max-height:230px"></div>
<div class="credit">ภาพจาก BENTO IDE</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 8">
<li><span>IDE: บรรทัด 37 วาง IP จากขั้น 8 ระหว่าง <code>""</code> (ตรวจ: เป็น <code>SCENE_IP = "&lt;ตัวเลข&gt;"</code> ไม่มีช่องว่าง)</span></li>
<li><span>IDE: บรรทัด 40 แก้ <code>DESK</code> เป็นเลขโต๊ะ</span></li>
<li><span>IDE: กด <b>Program to Device</b> (ถ้าบอร์ดมีโปรแกรม C อยู่ จะถาม Replace และไฟล์โปรเจกต์นั้นถูกลบ)</span></li>
</ol>
</div>
</div>
<div class="see"><b>ควรเห็น</b> (ถ้าบอร์ดพร้อม) จอ Eva Kit ขึ้น <b>LIVE</b> พอร์ต TLS และเลขส่งสำเร็จเดินขึ้นอย่างน้อย 5 ครั้ง แผงข้อความ MQTT ของ Scene เห็น <code>tiny/dev/eva-&lt;เลขโต๊ะ&gt;/telemetry</code> แผงต่อบอร์ดมีป้าย <b>TLS</b> ข้างชื่อ · ส่งนอกพื้นที่ <code>dev/&lt;ชื่อบอร์ด&gt;/</code> Scene ตัดทันที</div>

---

## งานรวม ขั้น 4–6: ส่งจริงผ่านพอร์ต TLS (ต่อ 3)

<p>ตอบสามข้อลงใบงาน (หน้าถัดไป)</p>

<div class="tip"><b>เฉพาะ reTerminal เฟิร์มแวร์ก่อน 2.3.3</b> (Eva Kit ข้ามกล่องนี้ และห้ามปิด TLS เพราะบอร์ดจะต่อไม่ได้): จบงานแล้ว ใน Scene ตั้ง <b>โหมด TLS ของโบรกเกอร์</b> กลับเป็น <b>ปิด</b> แล้วกด <b>บันทึกและเริ่มโบรกเกอร์ใหม่</b> · 2.3.3 ขึ้นไปเปิดค้างได้</div>

<div class="shot"><img src="img/dots/s05/tls-mode-options.webp" alt="ตัวเลือกโหมด ปิด TLS ฝั่งโบรกเกอร์ mTLS และปุ่มบันทึกและเริ่มโบรกเกอร์ใหม่" style="max-height:230px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.7.3 · สำหรับกล่อง reTerminal เท่านั้น</div>

<div class="warn"><b>ถ้าไม่เห็นแบบนี้ (หน้าก่อน):</b> จอยังไม่ขึ้น LIVE: รอ 5 ถึง 10 วินาทีให้ส่งรอบแรก ถ้ายังไม่ขึ้นตรวจ IP ที่บรรทัด 37 และว่าแผ่นรหัสจับคู่สำเร็จแล้ว</div>

<div class="tip"><b>ไม่มีบอร์ด:</b> ขั้น 1–2 ทำที่ Scene ได้เลย ขั้น 3–6 (จับคู่และส่งจริง) โค้ชสาธิตบนโปรเจกเตอร์ แล้วตอบสามข้อจากหน้า "ท่อสองแบบ" กับหน้าถัดไป</div>

---

## งานรวม ขั้น 5: ตอบสามข้อจากแผนที่พอร์ตของวันนี้

<div class="fig">
<svg viewBox="0 0 1100 420" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:230px" role="img" aria-label="Eva Kit ต่อ broker.bentoedge.com ทาง TLS พอร์ต 8886 (กิจกรรม 3 และ 4) และต่อ Scene ทางพอร์ต TLS ซึ่งเท่ากับพอร์ต MQTT บวก 7000 ส่วน reTerminal ก่อนรุ่น 2.3.3 ต่อ Scene ทางพอร์ต MQTT ธรรมดาในวง LAN ปิด">
<defs>
<path id="s04-p1" d="M222 125 C 480 125 600 60 838 60"/>
<path id="s04-p3" d="M222 195 C 480 195 600 330 838 330"/>
<path id="s04-p4" d="M222 355 C 480 355 600 380 838 380"/>
</defs>
<use href="#s04-p1" fill="none" stroke="#a5d6a7" stroke-width="14"/><use href="#s04-p1" fill="none" stroke="#2e7d32" stroke-width="4"/>
<use href="#s04-p3" fill="none" stroke="#a5d6a7" stroke-width="14"/><use href="#s04-p3" fill="none" stroke="#2e7d32" stroke-width="4"/>
<use href="#s04-p4" fill="none" stroke="#b0bec5" stroke-width="4" stroke-dasharray="10 8"/>
<g><animateMotion dur="2.8s" repeatCount="indefinite" path="M222 125 C 480 125 600 60 838 60"/><circle r="8" fill="#1b5e20" stroke="#fff" stroke-width="2"/></g>
<g><animateMotion dur="3.6s" repeatCount="indefinite" path="M222 195 C 480 195 600 330 838 330"/><circle r="8" fill="#1b5e20" stroke="#fff" stroke-width="2"/></g>
<g><animateMotion dur="3s" repeatCount="indefinite" path="M222 355 C 480 355 600 380 838 380"/><circle r="7" fill="#78909c"/></g>
<g font-size="17" font-weight="700" paint-order="stroke" stroke="#fff" stroke-width="6" stroke-linejoin="round">
<text x="540" y="70" fill="#2e7d32" text-anchor="middle">8886 · TLS · กิจกรรม 3–4</text>
<text x="360" y="286" fill="#2e7d32">TLS · พอร์ต MQTT + 7000 · งานรวม</text>
<text x="540" y="406" fill="#607d8b" text-anchor="middle">พอร์ต MQTT ธรรมดา · วง LAN ปิดของ Scene</text>
</g>
<g fill="#2e7d32"><rect x="332" y="270" width="20" height="16" rx="3"/><rect x="412" y="56" width="20" height="16" rx="3"/></g>
<g fill="none" stroke="#2e7d32" stroke-width="3"><path d="M336 270 v-5 a6 6 0 0 1 12 0 v5"/><path d="M416 56 v-5 a6 6 0 0 1 12 0 v5"/></g>
<g text-anchor="middle">
<rect x="20" y="100" width="200" height="120" rx="16" fill="#e3f2fd" stroke="#1e88e5" stroke-width="4"/>
<text x="120" y="150" font-size="23" font-weight="700" fill="#1565c0">Eva Kit</text>
<text x="120" y="178" font-size="15" fill="#37474f">ทุกกิจกรรม + งานรวม</text>
<rect x="20" y="310" width="200" height="90" rx="16" fill="#e0f2f1" stroke="#00897b" stroke-width="4"/>
<text x="120" y="350" font-size="21" font-weight="700" fill="#00695c">reTerminal</text>
<text x="120" y="378" font-size="15" fill="#37474f">ก่อน 2.3.3 ไม่มี TLS</text>
<rect x="840" y="15" width="245" height="90" rx="16" fill="#ede7f6" stroke="#5e35b1" stroke-width="4"/>
<text x="962" y="52" font-size="18" font-weight="700" fill="#4527a0">broker.bentoedge.com</text>
<text x="962" y="80" font-size="14" fill="#37474f">อินเทอร์เน็ต · ต้องมีบัญชี</text>
<rect x="840" y="300" width="245" height="110" rx="16" fill="#ede7f6" stroke="#5e35b1" stroke-width="4"/>
<text x="962" y="336" font-size="20" font-weight="700" fill="#4527a0">BENTO Scene</text>
<text x="962" y="362" font-size="15" fill="#37474f">บนโน้ตบุ๊ก</text>
<text x="962" y="388" font-size="14" fill="#37474f">TLS = พอร์ต MQTT + 7000</text>
</g>
</svg>
</div>

<div class="shot"><img src="img/dots/s05/tls-port-rows.webp" alt="ตารางสถานะ TLS แถวตอนนี้ เปิด TLS ฝั่งโบรกเกอร์ พอร์ต MQTT ผ่าน TLS 36501" style="max-height:110px"></div>
<div class="credit">ภาพจาก BENTO Scene · เครื่องนี้พอร์ต MQTT 29501 จึงได้พอร์ต TLS 36501 (บวก 7000) ของคุณดูที่ Scene ของคุณ</div>

---

## งานรวม ขั้น 5: ตอบสามข้อจากแผนที่พอร์ตของวันนี้ (ต่อ)

<div class="cols">
<div class="c55">

<div class="boss">

**(ก)** MQTT กับ MQTTs ต่างกันอย่างไร 3 ข้อ (พอร์ต การเข้ารหัส การตรวจว่าคุยกับปลายทางตัวจริง)
**(ข)** MQTTs **กันไม่ได้** อะไร (ค่าที่วัดผิดตั้งแต่ต้น ก็ยังผิดเหมือนเดิมเมื่อไปถึงปลายทาง)
**(ค)** reTerminal รุ่นก่อน 2.3.3 กับรุ่น 2.3.3 ขึ้นไป ต่อ Scene ต่างกันอย่างไรเรื่อง TLS

</div>

</div>
<div>

<div class="think">

**ถ้าบอร์ดยังต่อ TLS ไม่ได้:** จดข้อความบนจอ Eva Kit และที่ TERMINAL แล้วเรียกโค้ช · จอขึ้น "จับคู่ตอน TLS ปิด" แปลว่าจับคู่ก่อนเปิด TLS ต้องถอนสิทธิ์แล้วจับคู่ใหม่

</div>

<p style="font-size:.74em">reTerminal ก่อน 2.3.3 ไม่มี TLS ใช้ MQTT ธรรมดาในวง LAN ปิดของ Scene · 2.3.3 ขึ้นไปต่อ TLS ได้หลังจับคู่ · เลขพอร์ตจริงดูที่ Scene แสดง</p>

<div class="shot"><img src="img/dots/s05/tls-on-status.webp" alt="ปุ่มบันทึกและเริ่มโบรกเกอร์ใหม่ ตารางสถานะ TLS ตอนนี้ เปิด TLS ฝั่งโบรกเกอร์ พอร์ต 8883" style="max-height:170px"></div>
<div class="credit">ภาพจาก BENTO Scene · ข้อ (ก): พอร์ตและสถานะ TLS อ่านจากตารางนี้ · ภาพนี้จากอีกเครื่องที่ใช้พอร์ต MQTT 1883 จึงได้พอร์ต TLS 8883 (บวก 7000 เหมือนภาพหน้าก่อน) ของคุณดูที่ Scene ของคุณ</div>

</div>
</div>

---

## ความสามารถเพิ่มเติม (ไม่บังคับ) ทำเพิ่มถ้าเสร็จเร็ว

<div class="shot"><img src="img/ex/aiot-s12-03-reconnect-backoff.webp" alt="จอหลุดแล้วต่อใหม่แบบเว้นระยะ พร้อมกราฟระยะรอ" style="max-height:290px"></div>
<div class="quest"><b class="lv">เพิ่มเติม A</b> ต่อใหม่แบบเว้นระยะเมื่อสายหลุด · <a href="https://ide.bentoedge.com/?example=aiot-s12-03-reconnect-backoff" target="_blank"><code>aiot-s12-03-reconnect-backoff</code></a> → <b>Open in Python</b> · บรรทัด 22–23 เป็น Hotspot มือถือ · 26 <code>USERNAME</code> · 27 <code>PASSWORD</code> → <b>Program to Device</b> · ขึ้น online แล้วปิด Hotspot ราว 30 วินาทีจึงเปิดใหม่ · แก้บรรทัด 23, 27 กลับเป็นตัวยึด<br><b>ผ่านเมื่อ:</b> จอแสดงระยะรอ 2000 → 4000 → 8000 ms และกลับเป็นค่าเริ่มต้นทันทีที่ต่อได้</div>
<div class="credit">ภาพจาก BENTO Emulator</div>

---

## ความสามารถเพิ่มเติม (ไม่บังคับ) ทำเพิ่มถ้าเสร็จเร็ว (ต่อ)

<div class="shot"><img src="img/dots/s05/field-watch-state.webp" alt="จอเฝ้าเครื่องด้วยเสียง eva-00 ความดังตอนนี้ 3 เกณฑ์เฝ้าดู 50/70 สถานะ ปกติ" style="max-height:170px"></div>
<div class="credit">ภาพจาก BENTO Emulator · s03_field_watch.py (คาบ 3): ช่อง สถานะ คือค่า state ที่จะส่งขึ้น broker</div>

<div class="quest"><b class="lv">เพิ่มเติม B</b> ส่งค่าจากอุปกรณ์ภาคสนามคาบ 3 · วาง <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s03-eva-sense/examples/s03_field_watch.py" target="_blank"><code>s03_field_watch.py</code></a> ทั้งไฟล์ (ปุ่มคัดลอกข้าง <b>Raw</b>) · บรรทัด 21 <code>DEVICE_ID = "eva-&lt;เลขโต๊ะ&gt;"</code> · เติม <code>import mqtt</code> กับบรรทัด <code>mqtt.connect(...)</code> ใต้บรรทัด 18 · บรรทัดใต้ <code># timer 4</code> เปลี่ยน <code>print(report_line(...))</code> เป็น <code>mqtt.publish("bento/&lt;ชื่อผู้ใช้&gt;/eva-&lt;เลขโต๊ะ&gt;/telemetry", report_line(...))</code> และให้ <code>mqtt.connect(...)</code> เป็น <code>broker.bentoedge.com</code> <code>port=8886</code> <code>tls=True</code> พร้อมบัญชีจาก <code>/me</code> (ขั้นละเอียดในใบงาน)<br><b>ผ่านเมื่อ:</b> ตัวรับบนโน้ตบุ๊กเห็นข้อความทุก 3 วินาที และ <code>state</code> เปลี่ยนตามเสียง</div>

---

## แยกค่าจริงจาก Eva ออกจากค่าจำลองของ Scene (ผสมจริง + จำลอง ขั้น A)

<div class="quest"><b class="lv">ผสมจริง + จำลอง</b> แยกแถวที่ Eva ส่งจริงออกจากแถวที่ Scene จำลอง (ทำตอนงานรวมส่งค่าเข้า Scene อยู่)<br><b>ผ่านเมื่อ:</b> บอกได้ว่าแถวไหนค่าจริงจาก Eva และแถวไหน Scene จำลอง</div>

<div class="play" style="grid-template-columns:1.2fr 1fr">
<div>
<div class="shot"><img src="img/steps/s05/src-filter.webp" alt="BENTO Scene แผงข้อความ MQTT: เลข 1 ปุ่มบอร์ด · เลข 2 คอลัมน์ที่มา · เลข 3 ปุ่ม Scene · เลข 4 ปุ่มทั้งหมด" style="max-height:230px"></div>
<div class="credit">ภาพจาก BENTO Scene ของระบบอื่น ปุ่มอยู่ที่เดียวกันทุกระบบ</div>
</div>
<div>
<ol class="steps">
<li><span>Scene: แผง <b>ข้อความ MQTT</b> กดปุ่ม <b>บอร์ด</b></span></li>
<li><span>Scene: ดูคอลัมน์ <b>ที่มา</b> แถวที่เหลือคือค่าที่ Eva ส่งจริง</span></li>
<li><span>Scene: กดปุ่ม <b>Scene</b> แถวที่เหลือคือค่าที่ Scene จำลอง</span></li>
<li><span>Scene: กดปุ่ม <b>ทั้งหมด</b> ให้กลับมาเห็นครบ</span></li>
</ol>
</div>
</div>

<div class="tip">ป้าย <b>จริง</b> / <b>จำลอง</b> และคอลัมน์ <b>ที่มา</b> บอกว่าค่ามาจากไหน ขั้นเต็มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/HYBRID_th.md" target="_blank">ผสมจริง + จำลอง</a> ขั้น D (แทน gateway หรือ PLC) จะมาทีหลัง</div>

<div class="no">คาบอื่นชี้กลับมาที่หน้านี้ แถว "ผสมจริง + จำลอง" ในตารางสนามของฉันของแต่ละคาบใช้ขั้นเดียวกัน คือดูป้าย <b>จริง</b> / <b>จำลอง</b> กับคอลัมน์ <b>ที่มา</b> ก่อนเชื่อค่าบนจอ</div>

---

## ด่านของคาบ: โค้ชติ๊กให้ 3 ข้อ

<div class="quest" style="font-size:.95em;line-height:1.7">
☐ <b>ด่าน 0</b> รัน <code>aiot-s12-04-heartbeat-and-alert</code> บน Emulator แล้วชี้ได้ว่า beat กับ alert ต่างกันอย่างไร (หน้า "ลองเล่น: heartbeat กับ alert เดินคนละ timer")<br>
☐ <b>ด่าน 1</b> ตัวรับเห็น 10 ข้อความ <code>count</code> 1 ถึง 10 จากบอร์ดของตัวเอง และโค้ชเห็นสำเนาบนจอรวม (กิจกรรม 3) · ไม่มีบอร์ด: ชี้คู่คำสั่งกับคำตอบในแผง <b>ข้อความ MQTT</b> ของ Scene ได้<br>
☐ <b>ด่าน 2</b> ตารางนับมีเลขสองรอบ และพูดได้ใน 1 ประโยคว่าทำไม <code>publish()</code> คืน True แต่ข้อความไม่ถึง (กิจกรรม 4)
</div>

<div class="shot"><img src="img/dots/s05/gate-beat.webp" alt="จอ heartbeat กับ alert สถานะ OK ค่าตอนนี้ 1.0 beat 2 alert 1 กลั้นไว้ 1" style="max-height:120px"></div>
<div class="credit">ภาพจาก BENTO Emulator · ด่าน 0: ชี้ว่า beat กับ alert นับแยกกัน</div>

<div class="coach">โค้ชเดินดูจอจริงของแต่ละโต๊ะ ติ๊กในใบงาน ข้อไหนยังไม่ผ่าน เขียน "ไปต่อ 1 ข้อ" ให้หนึ่งบรรทัด</div>

<div class="tip"><b>แฟ้มหลักฐานของคาบนี้ 3 ชิ้น:</b> ภาพจอบอร์ด (ปิดชื่อผู้ใช้ด้วยกล่องทึบ) บรรทัดที่แก้ และคำอธิบาย 2 บรรทัดว่าแก้แล้วจอเปลี่ยนอย่างไร</div>

---

## คำศัพท์ 5 คำของวันนี้

<div class="five">
<figure><img src="img/guide/fnd_pubsub_th.svg" alt="แผนผัง publish และ subscribe ผ่านโบรกเกอร์" style="background:#fff"><figcaption><b>broker</b><br>ไปรษณีย์กลาง รับข้อความแล้วส่งสำเนาให้ทุกเครื่องที่แจ้งรับ topic นั้นไว้</figcaption></figure>
<figure><img src="img/ex/aiot-s10-01-topic-design.webp" alt="จอต้นไม้ของ topic"><figcaption><b>topic</b><br>ที่อยู่ของข้อความ เขียนเป็นชั้น เช่น <code>bento/&lt;ผู้ใช้&gt;/telemetry</code></figcaption></figure>
<figure><img src="img/ex/aiot-s10-02-payload-shape.webp" alt="จอเทียบขนาด payload สามแบบ"><figcaption><b>payload</b><br>เนื้อข้อความ ในคอร์สเป็น JSON เล็ก คงที่ มีหน่วย</figcaption></figure>
<figure><img src="img/guide/tls_status.webp" alt="หน้าตั้งค่าความปลอดภัยของ Scene ตารางสถานะ TLS"><figcaption><b>TLS</b><br>ท่อปิดผนึก เข้ารหัสทางเดินและตรวจว่าปลายทางเป็นตัวจริง</figcaption></figure>
<figure><img src="img/ex/aiot-s10-05-send-every-5s-still-listen.webp" alt="จอสองนาฬิกา รอบลูปกับส่งแล้ว"><figcaption><b>IPC</b><br>ทางส่งคำสั่งข้ามแกน Python บน CM33 ฝากคำสั่งวาดให้ CM55</figcaption></figure>
</div>

<div class="tip">ระดับจอที่ใช้ทั้งคอร์ส: Scene ภาพรวมหน้างาน (L1) · จอของ Eva Kit (L2) · หน้าเซนเซอร์ตัวเดียว (L3) · TERMINAL หรือหน้าวินิจฉัย (L4)</div>

---

<style scoped>
.hwrow { display:grid; grid-template-columns:repeat(3,1fr); gap:12px; }
.hwv iframe { width:100%; height:165px; border-radius:6px; }
.hwv p { font-size:.56em; line-height:1.35; margin:.2em 0; }
</style>

<!-- nopic-ok: การบ้าน วิดีโอ 3 เรื่อง -->

## การบ้าน: ดูวิดีโอ 3 เรื่อง วาดต้นไม้ topic และทำคลิป 1 เรื่อง

<div class="hwrow">
<!-- video:Ct5s4gXefn4 -->
<div class="hwv">
<iframe width="340" height="191" src="https://www.youtube.com/embed/Ct5s4gXefn4" title="MQTT Retained messages | MQTT Essentials Part 9" loading="lazy" frameborder="0" allowfullscreen></iframe>
<p><b>MQTT Retained messages | MQTT Essentials Part 9</b><br>ช่อง HiveMQ · ราว 5 นาที · <a href="https://www.youtube.com/watch?v=Ct5s4gXefn4" target="_blank" rel="noopener">youtube.com/watch?v=Ct5s4gXefn4</a><br><b>ดูแล้วตอบ:</b> หัวข้อไหนในระบบเราควรตั้ง retain และหัวข้อไหนไม่ควร</p>
</div>
<!-- /video:Ct5s4gXefn4 -->
<!-- video:hvhtJORsE5Y -->
<div class="hwv">
<iframe width="340" height="191" src="https://www.youtube.com/embed/hvhtJORsE5Y" title="MQTT QoS - Quality of Service | MQTT Essentials Part 7" loading="lazy" frameborder="0" allowfullscreen></iframe>
<p><b>MQTT QoS - Quality of Service | MQTT Essentials Part 7</b><br>ช่อง HiveMQ · ราว 6 นาที · <a href="https://www.youtube.com/watch?v=hvhtJORsE5Y" target="_blank" rel="noopener">youtube.com/watch?v=hvhtJORsE5Y</a><br><b>ดูแล้วตอบ:</b> ข้อความสั่งหยุดปั๊มควรใช้ QoS ระดับไหน และข้อความค่าอุณหภูมิทุกวินาทีควรใช้ระดับไหน</p>
</div>
<!-- /video:hvhtJORsE5Y -->
<!-- video:j9QmMEWmcfo -->
<div class="hwv">
<iframe width="340" height="191" src="https://www.youtube.com/embed/j9QmMEWmcfo" title="SSL, TLS, HTTPS Explained" loading="lazy" frameborder="0" allowfullscreen></iframe>
<p><b>SSL, TLS, HTTPS Explained</b><br>ช่อง ByteByteGo · ราว 6 นาที · <a href="https://www.youtube.com/watch?v=j9QmMEWmcfo" target="_blank" rel="noopener">youtube.com/watch?v=j9QmMEWmcfo</a><br><b>ดูแล้วตอบ:</b> ตอนบอร์ดต่อ MQTTs กับ broker บอร์ดเช็กอะไรก่อนจะเชื่อว่าเป็น broker ตัวจริง</p>
</div>
<!-- /video:j9QmMEWmcfo -->
</div>

---

## การบ้าน (ต่อ): สนามของฉัน 10 นาที

<!-- nopic-ok: การบ้าน สนามของฉัน -->

<div class="dt"><b>สนามของฉัน 10 นาที:</b> เปิด Scene ระบบของกลุ่ม กดหยุดแผงข้อความ MQTT จด topic วาดเป็นต้นไม้ แล้ววงจุดที่ <code>on_&lt;id ของภารกิจ&gt;()</code> ใช้ และ <code>&lt;คำนำหน้า&gt;gateway/status</code> ที่บอร์ดส่งผลไป (ขั้นทีละข้อในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/MY_SCENE_th.md" target="_blank">สนามของฉัน</a>)</div>

---

## การบ้าน (ต่อ): คลิปประจำสัปดาห์

<!-- nopic-ok: รายการการ์ดคลิป (clip list) -->

<!-- dense-ok: ชุดการ์ดคลิป 4 ใบ สร้างโดย tools/add_clips.py เป็นชุดเดียว แยกไม่ได้ -->
<!-- clip:begin -->
<div class="clip" style="font-size:.66em"><b>คลิปความรู้สัปดาห์ที่ 5:</b> โค้ชสุ่มให้ 1 หัวข้อจากการ์ด ยาวไม่เกิน 2:00 นาที แนะนำแนวตั้ง 9:16 ส่งที่ space.bentoedge.com ก่อนคาบ 6 ยกตัวอย่างจากหน้างานของตัวเอง ห้ามมีรหัส Wi-Fi รหัสผ่าน หรือข้อมูลส่วนตัวของคนอื่น <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/clips/README_th.md" target="_blank">อ่านกติกาเต็ม</a></div>

<div class="cards clipcards anim-in" style="font-size:.78em">
<div class="card" style="background:#124e78"><b>a1 ตั้งชื่อ topic และ payload JSON</b>broker ส่งต่อตามชื่อ topic อย่างไร ชื่อแบบ ราก/อุปกรณ์/ชนิด ช่วยอะไร และทำไม payload ควรเล็ก คงที่ มีหน่วย และมีชื่ออุปกรณ์<span class="where">อ่านที่ สไลด์ "broker ส่งต่อตามชื่อ topic", <code>aiot-s10-01-topic-design</code> และ <code>aiot-s10-02-payload-shape</code></span></div>
<div class="card" style="background:#6a1b9a"><b>a2 publish, subscribe และ retained</b>ผู้รับได้ข้อความเมื่อไร ทำไมคนที่ subscribe ทีหลังไม่เห็นข้อความเก่า และทำไม retained ใช้กับสถานะได้ แต่ห้ามใช้กับคำสั่ง<span class="where">อ่านที่ พื้นฐานที่ 2 ในใบงานคาบ 1 และแถบทวนคาบ 1 ในสไลด์ "broker ส่งต่อตามชื่อ topic"</span></div>
<div class="card" style="background:#00695c"><b>a3 ส่งแล้วไม่ได้แปลว่าถึง</b>ทำไม publish() คืน True แต่ข้อความอาจไม่ถึง QoS 0 สัญญาอะไรกับเรา และทำไมคำสั่งต้องรอคำตอบกลับก่อนเชื่อว่าสำเร็จ<span class="where">อ่านที่ สไลด์กิจกรรม 4 "คำสั่งที่ไม่มีคำตอบ คือคำสั่งที่ยังไม่สำเร็จ" และ <code>aiot-s10-06-sent-is-not-delivered</code></span></div>
<div class="card" style="background:#bf360c"><b>a4 MQTT ซองเปิด กับ MQTTs ท่อปิดผนึก</b>TLS กันอะไรได้และกันอะไรไม่ได้ และ reTerminal ก่อนกับหลังรุ่น 2.3.3 ต่างกันอย่างไรเรื่อง TLS<span class="where">อ่านที่ สไลด์ "ท่อสองแบบ" กับ "งานรวม ขั้น 5: ตอบสามข้อจากแผนที่พอร์ตของวันนี้" และงานรวมในใบงาน</span></div>
</div>

<!-- clip:end -->

---

## สรุปท้ายคาบ (5 นาที)

<div class="cols">
<div>

<p><code>s05 | กิจกรรม _ | มั่นใจ _/5 | ติด: ___ | ต่อไป: ___</code></p>

**กฎหนึ่งบรรทัดของวันนี้**

<ul class="anim-in">
<li>ป้ายขึ้น <b>ก่อน</b> บรรทัดที่บล็อก</li>
<li>topic: <b>ราก / อุปกรณ์ / ชนิด</b> · wildcard เฉพาะ subscribe</li>
<li><b>นับของที่กลับมา</b> ไม่ใช่ True ของตัวเอง</li>
<li>ส่งเมื่อเปลี่ยน แต่ <b>ส่งว่ายังอยู่</b> ด้วย</li>
<li>ความลับ <b>อยู่บนบอร์ด</b> ไม่อยู่ในไฟล์หรือคลิป</li>
<li>จอไม่ค้าง: ลูปถามว่า <b>ถึงเวลาหรือยัง</b> ไม่หลับยาว</li>
<li>MQTTs วันนี้ใช้บน <b>Eva Kit</b> · reTerminal 2.3.3 ขึ้นไปต่อ TLS ได้หลังจับคู่ (คาบ 9)</li>
</ul>

</div>
<div class="c40">

<div class="goal">

**ก่อนคาบ 6**
- ทำหน้า "การบ้าน" (วิดีโอ ต้นไม้ topic คลิป)
- Design Thinking ขั้น Define: Point of View 1 ประโยค + How Might We 3 ข้อ ใน `dt-2-define_th.md`
- เลือกทักษะหลัก 1 สาย (UI/LVGL, Edge AI, เครือข่าย, Modbus) ไว้ลงลึกในสนามของฉัน
- เปิด reTerminal ให้ต่อ Wi-Fi ห้องไว้

</div>

<div class="shot"><img src="img/dots/s05/sent-vs-back.webp" alt="สองเลขส่ง 10 กลับมา 10 ต่างกัน 0 ใบ" style="max-height:150px"></div>
<div class="credit">กฎ "นับของที่กลับมา" บนจอ · ภาพจาก BENTO Emulator</div>

</div>
</div>

---

<!-- _class: sec -->

<!-- nopic-ok: หน้าปิดคาบ (divider) -->

# เจอกันคาบ 6

<div class="lead">คาบหน้า: ทำจอหน้างานบน reTerminal ด้วย HMI Studio ตามแนว Smart HMI แล้ว Eva Kit จะส่งค่าให้จอนี้อย่างไร</div>
