---
marp: true
theme: default
paginate: true
transition: fade
header: "[หน้าหลักคอร์ส](../index.html#s05)"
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

## วันนี้เราจะได้อะไร

<div class="five anim-in">
<figure><img src="img/ex/aiot-s02-01-wifi-first-connect.webp" alt="จอ Eva Kit แสดงสถานะต่อ Wi-Fi สำเร็จ เวลาที่ใช้ต่อ และ IP"><figcaption><b>กิจกรรม 1 ต่อ Wi-Fi ให้บอร์ดได้ IP</b><br><code>aiot-s02-01-wifi-first-connect</code><br>ใช้จริง: เครื่องวัดในห้องเย็นต้องออกเน็ตได้ก่อนจะส่งค่า</figcaption></figure>
<figure><img src="img/ex/aiot-s10-01-topic-design.webp" alt="จอต้นไม้ของ topic สีเขียว publish ได้ สีส้ม wildcard"><figcaption><b>กิจกรรม 2 ตั้งชื่อ topic และรูปข้อความ</b><br><code>aiot-s10-01-topic-design</code> · <code>aiot-s10-02-payload-shape</code><br>ใช้จริง: ห้องเย็นหลายสาขา อ่านชื่อ topic ก็รู้ว่าค่ามาจากสาขาไหน</figcaption></figure>
<figure><img src="img/ex/aiot-s10-03-connect-and-publish.webp" alt="จอ Eva Kit ไล่ป้ายสามขั้น WiFi broker publish เป็นสีเขียว"><figcaption><b>กิจกรรม 3 ส่งค่าขึ้น broker</b><br><code>aiot-s10-03-connect-and-publish</code><br>ใช้จริง: เปิดดูอุณหภูมิห้องเย็นจากมือถือ</figcaption></figure>
<figure><img src="img/ex/aiot-s10-06-sent-is-not-delivered.webp" alt="จอเทียบจำนวนที่ publish บอกว่าส่ง กับที่วนกลับมาจริง"><figcaption><b>กิจกรรม 4 รับคำสั่ง และนับว่าถึงจริงกี่ใบ</b><br><code>aiot-s10-04-subscribe-command</code> · <code>aiot-s10-06-sent-is-not-delivered</code><br>ใช้จริง: สั่งปั๊มจากไกล แล้วต้องรู้ว่าคำสั่งไปถึงจริง</figcaption></figure>
<figure><img src="img/guide/tls_status.webp" alt="หน้าตั้งค่าความปลอดภัยของ BENTO Scene ตารางสถานะ TLS"><figcaption><b>งานรวม ล็อกสายด้วย MQTTS</b><br>Scene ถังน้ำเล็ก (<code>tiny/</code>)<br>ใช้จริง: ข้อมูลถังน้ำในโรงงาน คนในวง Wi-Fi เดียวกันดักอ่านไม่ออก</figcaption></figure>
</div>

<div class="timeline">
<div style="flex:20;background:#546e7a"><b>0:00</b>คลิปเพื่อน<br>สุ่มถามสด</div>
<div style="flex:30;background:#8e24aa"><b>0:20</b>โค้ชสาธิต<br>ปูพื้น + ลองเล่น</div>
<div style="flex:75;background:#2e7d32"><b>0:50</b>ลงมือ<br>กิจกรรม 1 → 4</div>
<div style="flex:10;background:#ff9f1c"><b>2:05</b>พัก</div>
<div style="flex:25;background:#c62828"><b>2:15</b>งานรวม<br>MQTTs</div>
<div style="flex:10;background:#f9a825"><b>2:40</b>DT<br>Define</div>
<div style="flex:10;background:#37474f"><b>2:50</b>สรุปท้ายคาบ</div>
</div>

<div class="tip">ไม่มีบอร์ดหรือ Wi-Fi วันนี้: กิจกรรม 2 รันบน Emulator ได้เลย ส่วนกิจกรรม 3–4 และงานรวมให้ทำหน้า "ถ้าบอร์ดหรือ Wi-Fi ไม่พร้อม" (Emulator + Scene ถังน้ำเล็ก <code>tiny-tank</code>)</div>

<div class="credit">ภาพจาก BENTO Emulator และ BENTO Scene · ใบงาน sessions/s05-mqtt-mqtts/README.md</div>

---

## เริ่มตรงไหนดี เลือกประตูที่ถนัด

<div class="trio anim-in">
<figure><img src="img/ex/aiot-s10-01-topic-design.webp" alt="จอต้นไม้ของ topic"><figcaption style="font-size:.8em"><b>ลงมือก่อน</b> เปิด <a href="https://ide.bentoedge.com/?example=aiot-s10-01-topic-design" target="_blank"><code>aiot-s10-01-topic-design</code></a> กด <b>Open in Python</b> แล้วกด <b>▶ Run on Emulator</b> ไฟล์นี้ไม่ต่อเน็ต ครั้งแรกที่เปิด IDE จะมีหน้า EULA ให้กดยอมรับก่อน</figcaption></figure>
<figure><img src="img/guide/fnd_pubsub_th.svg" alt="แผนผัง publish และ subscribe ผ่านโบรกเกอร์" style="background:#fff"><figcaption style="font-size:.8em"><b>อ่านหลักก่อน</b> อ่านหน้า 6 "broker ส่งต่อตามชื่อ topic" หน้าเดียวพอ แล้วค่อยลงมือ</figcaption></figure>
<figure><img src="img/ex/aiot-s10-06-sent-is-not-delivered.webp" alt="จอผลลัพธ์ บอกว่าส่ง 10 กลับมาจริง 10"><figcaption style="font-size:.8em"><b>ดูตัวอย่างก่อน</b> ปลายทางของวันนี้: บอกว่าส่ง 10 ใบ กลับมาจริง 10 ใบ</figcaption></figure>
</div>

<div class="tip">ก่อนส่งงาน ชี้ให้เพื่อนดูได้ว่า 3 บรรทัดสำคัญทำอะไร (หน้าโค้ดวันนี้ติดเลข ① ② ③ ไว้ให้แล้ว)</div>

<div class="no">ติดแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย</div>

---

## ทำไมต้องสนใจ: กราฟที่หายไปครึ่งคืน

<div class="fig">
<svg viewBox="0 0 1000 240" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:300px" role="img" aria-label="กราฟอุณหภูมิห้องเย็นที่ขาดหายไปสามชั่วโมง ทั้งที่รายงานว่าส่งสำเร็จ 100 เปอร์เซ็นต์">
<rect x="585" y="34" width="225" height="166" fill="#ffebee"/>
<text x="697" y="66" font-size="21" font-weight="700" fill="#c62828" text-anchor="middle">หายไป 3 ชั่วโมง</text>
<polyline points="60,137 75,137 90,139 105,143 120,146 135,146 150,142 165,137 180,131 195,128 210,127 225,126 240,124 255,119 270,112 285,107 300,105 315,106 330,109 345,111 360,112 375,110 390,110 405,113 420,118 435,126 450,131 465,135 480,135 495,135 510,136 525,140 540,144 555,147 570,146 585,141" fill="none" stroke="#1e88e5" stroke-width="4"/>
<polyline points="810,108 825,108 840,112 855,119 870,126 885,130 900,132 915,132 930,133 945,136 960,141" fill="none" stroke="#1e88e5" stroke-width="4"/>
<line x1="60" y1="200" x2="960" y2="200" stroke="#90a4ae" stroke-width="2"/>
<g font-size="16" fill="#546e7a" text-anchor="middle"><text x="60" y="226">18:00</text><text x="285" y="226">21:00</text><text x="510" y="226">00:00</text><text x="735" y="226">03:00</text><text x="960" y="226">06:00</text></g>
<rect x="70" y="10" width="310" height="44" rx="8" fill="#e8f5e9" stroke="#2e7d32" stroke-width="3"/>
<text x="225" y="40" font-size="21" font-weight="700" fill="#2e7d32" text-anchor="middle">รายงาน: ส่งสำเร็จ 100%</text>
<text x="70" y="84" font-size="16" fill="#546e7a">อุณหภูมิห้องเย็น ส่งทุก 5 วินาที</text>
</svg>
</div>

<div class="think">

โค้ดนับ True จาก `publish()` ซึ่งนับแค่ว่าส่งออกจากบอร์ด ไม่ได้นับว่าถึงปลายทาง และทุกใบวิ่งบนพอร์ตธรรมดา ใครในวง Wi-Fi ก็อ่านได้ วันนี้เราจะแก้ทั้งสองเรื่อง

</div>

<div class="credit">เรื่องเล่าจากหัวไฟล์ <a href="https://ide.bentoedge.com/?example=aiot-s10-06-sent-is-not-delivered" target="_blank">aiot-s10-06-sent-is-not-delivered</a></div>

---

<!-- _class: sec -->

<div class="when">0:20 – 0:50 · โค้ชสาธิต + ลองเล่น</div>

# ปูพื้นก่อนลงมือ: ห้าภาพที่ต้องมีในหัว

<div class="anim-in">
<table class="prep" style="width:100%;table-layout:fixed;border-collapse:collapse;font-size:.7em;line-height:1.3;color:#fff">
<thead><tr><th style="width:17%">ภาพ</th><th style="width:27%">โค้ชทำ (1 นาที)</th><th style="width:29%">ผู้เรียนลอง (3 นาที)</th><th style="width:27%">ได้อะไร</th></tr></thead>
<tbody>
<tr><td><b>1 broker กับ topic</b></td><td>ชี้ภาพ broker ถามห้องว่า "สะกด topic ผิดตัวเดียว ข้อความไปไหน"</td><td>เปิด BENTO Scene เลือกถังน้ำเล็ก เปิดแผงช่าง กด ×10 แล้ววาดต้นไม้ topic ทำซ้ำกับฟาร์มผัก</td><td>อ่านชื่อ topic ของระบบจริงได้ และรู้ว่า topic ผิดตัวเดียว ข้อความหายเงียบ</td></tr>
<tr><td><b>2 publish กับ subscribe</b></td><td>ชี้ภาพห้าขั้นที่บอร์ดสั่งเปิดปั๊ม ถามห้องว่า "retained ใช้กับคำสั่งได้ไหม"</td><td>ใน Scene กด หยุดส่งข้อมูล ที่แถว เซนเซอร์หยุดส่ง นับ 20 วินาที ดู <code>tiny/tank</code> หาย แต่ topic อื่นยังมา</td><td>รู้ว่าผู้รับไม่ถูกแจ้งตอนผู้ส่งเงียบ ต้องให้โปรแกรมจับเวลาเอง</td></tr>
<tr><td><b>3 JSON ในข้อความ</b></td><td>ชี้ภาพข้อความ <code>tiny/tank</code> ปีกกา คีย์ ค่า</td><td>คลิกแถว <code>tiny/tank</code> ใน Scene อ่าน <code>level</code> กับ <code>pump</code> แล้วนับไบต์</td><td>อ่านข้อความ JSON ได้ และนับขนาดก่อนส่งให้อยู่ในเพดานของบอร์ด</td></tr>
<tr><td><b>4 ส่งเมื่อเปลี่ยน + ส่งว่ายังอยู่</b></td><td>ชี้เส้นในภาพ ถามห้องว่า "ค่านิ่งมานาน ปลายทางรู้ได้อย่างไรว่าบอร์ดยังอยู่"</td><td>เปิด <code>aiot-s12-04-heartbeat-and-alert</code> บน Emulator ดู beat เดินแม้ค่าไม่เปลี่ยน และ alert ขึ้นตอนข้ามเส้นแดง</td><td>ส่งเฉพาะตอนค่าเปลี่ยนได้ โดยปลายทางยังแยก "ค่านิ่ง" ออกจาก "บอร์ดดับ"</td></tr>
<tr><td><b>5 ท่อเปิด ท่อปิดผนึก</b></td><td>ชี้ภาพเทียบ MQTT ซองเปิดกับ MQTTS ท่อปิดผนึก ถามว่า "TLS ให้อะไรสองอย่าง"</td><td>ใน Scene ดูกรอบสีเหลืองบนแผงต่อบอร์ด กดลิงก์ตั้งค่าความปลอดภัย อ่านแถวโหมดโบรกเกอร์ กับโหมด TLS</td><td>ดูได้เองว่าตอนนี้เข้ารหัสอยู่หรือยัง ก่อนส่งข้อมูลจริงออกไป</td></tr>
</tbody></table>
<p style="font-size:.8em;margin-top:.5em">รวมราว 20 นาที · วิดีโอ 3 เรื่อง ดูเป็นการบ้าน</p>
</div>

---

## broker ส่งต่อตามชื่อ topic ให้ทุกเครื่องที่แจ้งรับไว้

<div class="fig">
<svg viewBox="0 0 1100 400" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:410px" role="img" aria-label="Eva Kit publish ไป broker.bentoedge.com แล้ว broker ถ่ายสำเนาให้ผู้ที่ subscribe ตรง topic ในพื้นที่ที่มีสิทธิ์เท่านั้น">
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

ผู้ส่งไม่รู้ว่าใครรับ ผู้รับไม่รู้ว่าใครส่ง รู้จักกันแค่ broker กับชื่อ topic · สะกด topic ผิดตัวเดียว หรือส่งนอกพื้นที่ของเรา ข้อความถูกทิ้งแบบเงียบ ๆ

<div class="no"><b>ทำไมไม่ใช้ broker สาธารณะที่ใครก็ใช้ได้</b>: ใครก็อ่านข้อความเราได้ ไม่มีบัญชี · ห้องเราใช้ <code>broker.bentoedge.com</code> มีบัญชีและพื้นที่ของแต่ละคน</div>

---

## ลองเล่น: อ่าน topic จากหน้าจอ Scene (ไม่ต้องมีบอร์ด)

<div class="play">
<div>
<div class="shot tall"><img src="img/guide/bs_window.webp" alt="หน้าต่าง BENTO Scene ระบบถังน้ำเล็ก พร้อมแผงข้อความ MQTT"></div>
<div class="credit">ภาพจาก BENTO Scene · คู่มือ BENTO Scene พื้นฐานที่ 1</div>
</div>
<div>
<p><b>ก่อนเริ่ม</b> เปิดโปรแกรม <b>BENTO Scene</b> บนโน้ตบุ๊ก</p>
<ol class="steps">
<li><span><b>เปลี่ยนระบบ</b> › <b>ถังน้ำเล็ก</b></span></li>
<li><span>เปิดสวิตช์ <b>แผงช่าง</b> ที่แถบด้านบน</span></li>
<li><span>กดปุ่มความเร็ว <b>×10</b></span></li>
<li><span>รอ 30 วินาที แล้วกดปุ่มหยุด (สองขีด) ที่หัวแผง <b>ข้อความ MQTT</b></span></li>
<li><span>วาดต้นไม้จาก topic ที่ไม่ซ้ำกันทุกตัว อ่านจากซ้ายไปขวา</span></li>
<li><span>กดปุ่มหยุดอีกครั้ง ให้รายการเดินต่อ</span></li>
<li><span><b>เปลี่ยนระบบ</b> › <b>ฟาร์มผัก</b></span></li>
<li><span>ทำซ้ำขั้น 4 และ 5 กับฟาร์มผัก</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ถังน้ำเล็กขึ้นต้น <code>tiny/</code> ทุกชื่อ เช่น <code>tiny/tank</code> ส่วนฟาร์มผักแตกกิ่งยาวกว่า เช่น <code>farm/gh/light/gl1</code></div>
</div>
</div>

<div class="tip">ไม่เห็นแผง <b>ข้อความ MQTT</b>: สวิตช์ <b>แผงช่าง</b> ยังปิดอยู่ เปิดสวิตช์ก่อน</div>

---

## publish ส่งเข้า topic ส่วน subscribe ขอรับทุกข้อความของ topic

<div class="fig"><img src="img/guide/fnd_pubsub_th.svg" alt="ใครส่ง ใครรับ เมื่อบอร์ดสั่งเปิดปั๊ม ผ่านโบรกเกอร์ห้าขั้น" style="max-height:440px"></div>

<div class="tip"><b>retained</b> คือปักหมุดข้อความล่าสุดไว้หนึ่งข้อความ คนมาทีหลังได้ทันที ใช้กับสถานะเท่านั้น ห้ามใช้กับคำสั่ง</div>

<div class="credit">คู่มือ BENTO Scene พื้นฐานที่ 2</div>

---

## ลองเล่น: ผู้รับไม่รู้ว่าผู้ส่งเงียบไป

<div class="play">
<div>
<div class="shot tall"><img src="img/guide/bs_board.webp" alt="BENTO Scene ถังน้ำเล็ก มีแผงเหตุขัดข้องและแถวเซนเซอร์หยุดส่ง"></div>
<div class="credit">ภาพจาก BENTO Scene · คู่มือ BENTO Scene พื้นฐานที่ 2</div>
</div>
<div>
<p><b>ก่อนเริ่ม</b> ใน Scene เลือก <b>ถังน้ำเล็ก</b> เปิดสวิตช์ <b>แผงช่าง</b> และกด <b>×10</b> (ทำไว้แล้วในหน้า "อ่าน topic จากหน้าจอ Scene")</p>
<ol class="steps">
<li><span>ดูแถว <code>tiny/tank</code> ในแผง <b>ข้อความ MQTT</b> เพิ่มทุก 2 วินาที</span></li>
<li><span>ในแผง <b>เหตุขัดข้อง</b> แถว <b>เซนเซอร์หยุดส่ง</b> กดช่องเลือก เปลี่ยน <code>sim</code> เป็น <b>ถังน้ำ</b></span></li>
<li><span>กด <b>หยุดส่งข้อมูล</b></span></li>
<li><span>นับ 20 วินาที: <code>tiny/tank</code> ไม่มาเลย แต่ <code>tiny/vib/vb1</code> ยังมา</span></li>
<li><span>กด <b>ส่งข้อมูลต่อ</b> (ปุ่มเดิมที่เปลี่ยนชื่อ) เพราะเหตุนี้ไม่หยุดเอง หรือกด <b>รีเซ็ตระบบ</b> มุมขวาบนของแผงเหตุขัดข้อง</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ระหว่างที่เงียบ ไม่มีใครแจ้งใคร ผู้รับได้แค่ความเงียบ โปรแกรมของเราจึงต้องจับเวลาเอง</div>
</div>
</div>

<div class="tip">ถ้า <code>tiny/tank</code> ยังมาอยู่: ยังไม่ได้กด <b>หยุดส่งข้อมูล</b> หรือช่องเลือกยังไม่ใช่ <b>ถังน้ำ</b></div>

---

## JSON: topic บอกว่าเรื่องอะไร ตัวข้อความบอกค่า

<div class="fig"><img src="img/guide/fnd_json_tank_th.svg" alt="ส่วนประกอบของข้อความ tiny/tank: วงเล็บปีกกา คีย์ และค่า" style="max-height:400px"></div>

คีย์สะกดผิด ผู้รับหาไม่เจอและไม่มีใครเตือน · Eva Kit รับข้อความยาวสุด 512 ไบต์ · อักษรไทยตัวละ 3 ไบต์

<div class="credit">คู่มือ BENTO Scene พื้นฐานที่ 3</div>

---

## ลองเล่น: เปิดข้อความจริงหนึ่งแถว แล้วนับไบต์

<div class="play">
<div>
<div class="shot tall"><img src="img/guide/bs_log_row.webp" alt="BENTO Scene เปิดกล่องข้อความ tiny/tank หนึ่งข้อความ"></div>
<div class="credit">ภาพจาก BENTO Scene · คู่มือ BENTO Scene พื้นฐานที่ 3</div>
</div>
<div>
<p><b>ก่อนเริ่ม</b> ใน Scene เลือก <b>ถังน้ำเล็ก</b> เปิดสวิตช์ <b>แผงช่าง</b> และกด <b>×10</b></p>
<ol class="steps">
<li><span>คลิกแถว <code>tiny/tank</code> บนสุดในแผง <b>ข้อความ MQTT</b></span></li>
<li><span>อ่าน <code>level</code> กับ <code>pump</code> ในกล่องที่เปิดขึ้น</span></li>
<li><span>เทียบกับการ์ด <b>ถังน้ำ T-1</b></span></li>
<li><span>นับตัวอักษรรวมวงเล็บ เครื่องหมายคำพูด และจุลภาค (ตัวละ 1 ไบต์)</span></li>
<li><span>กด Esc ปิดกล่อง</span></li>
<li><span>ตอบว่า <code>{"level":15,"pump":1}</code> แปลว่าอะไร</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ระดับน้ำสองหลักได้ 21 ไบต์ ต่ำกว่าเพดาน 255 ไบต์ที่คอร์สใช้กับข้อความถึง Scene มาก (Eva Kit เองรับได้ถึง 512) · <code>{"level":15,"pump":1}</code> คือน้ำเหลือ 15 % และปั๊มกำลังเดิน</div>
</div>
</div>

<div class="tip">แถวเลื่อนหนีจนคลิกไม่ทัน: กดปุ่มหยุด (สองขีด) ที่หัวแผง <b>ข้อความ MQTT</b> ก่อน แล้วค่อยคลิกแถว</div>

---

## ส่งเมื่อเปลี่ยน + ส่งว่ายังอยู่: วัดถี่ได้ ไม่ต้องส่งทุกครั้ง

<div class="fig">
<svg viewBox="0 0 1100 360" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:400px" role="img" aria-label="ค่าที่วัด จุดที่ส่งเมื่อค่าเปลี่ยน และ heartbeat ที่ส่งตามรอบเวลา">
<rect x="60" y="20" width="1000" height="190" rx="10" fill="#f7f9fb" stroke="#cfd8dc"/>
<text x="76" y="44" font-size="16" fill="#546e7a">ค่าที่วัด (วัดถี่ทุกรอบ)</text>
<rect x="70" y="126.8" width="245" height="24" fill="#2e7d32" opacity=".10"/>
<rect x="360" y="68.1" width="272" height="24" fill="#2e7d32" opacity=".10"/>
<rect x="660" y="108.0" width="200" height="24" fill="#2e7d32" opacity=".10"/>
<text x="150" y="169" font-size="14" fill="#2e7d32">แถบจาง = ช่วงที่ไม่ต้องส่ง</text>
<polyline points="70,138.8 76,140.3 82,140.4 88,140.1 94,140.9 100,142.6 106,143.8 112,142.9 118,140.5 124,138.3 130,137.8 136,138.5 142,138.8 148,138.1 154,137.3 160,138.0 166,140.4 172,142.8 178,143.5 184,142.4 190,141.0 196,140.6 202,141.0 208,140.7 214,138.8 220,136.7 226,136.1 232,137.5 238,139.8 244,141.0 250,140.9 256,140.6 262,141.5 268,143.0 274,143.4 280,141.9 286,139.2 292,137.4 298,137.5 304,134.5 310,128.8 316,122.2 322,115.9 328,111.1 334,107.6 340,103.6 346,97.5 352,89.8 358,82.3 364,80.1 370,80.4 376,79.8 382,77.9 388,76.3 394,76.5 400,78.5 406,80.8 412,81.7 418,81.3 424,81.0 430,81.9 436,83.0 442,82.8 448,80.7 454,78.0 460,76.8 466,77.4 472,78.7 478,79.0 484,78.5 490,78.6 496,80.3 502,82.7 508,84.0 514,83.1 520,81.0 526,79.6 532,79.6 538,79.8 544,79.0 550,77.3 556,76.2 562,77.2 568,79.7 574,81.8 580,82.2 586,81.5 592,81.2 598,82.0 604,82.7 610,81.8 616,79.3 622,79.0 628,84.5 634,91.7 640,99.1 646,105.4 652,111.0 658,117.5 664,121.4 670,123.4 676,123.9 682,122.3 688,120.0 694,118.9 700,119.1 706,119.3 712,118.4 718,117.0 724,116.6 730,118.3 736,121.0 742,122.7 748,122.5 754,121.5 760,121.2 766,121.8 772,122.1 778,120.7 784,118.1 790,116.3 796,116.6 802,118.3 808,119.8 814,119.9 820,119.6 826,120.4 832,122.3 838,123.8 844,123.4 850,121.2 856,119.0" fill="none" stroke="#1e88e5" stroke-width="3"/>
<g stroke="#c62828" stroke-width="4"><path d="M851 109 l18 18 M869 109 l-18 18"/></g>
<text x="860" y="100" font-size="16" font-weight="700" fill="#c62828" text-anchor="middle">บอร์ดดับ</text>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.000;0.004;1"/><circle cx="70" cy="138.8" r="7" fill="#2e7d32"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.225;0.229;1"/><circle cx="315" cy="123.3" r="7" fill="#2e7d32"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.239;0.243;1"/><circle cx="330" cy="109.9" r="7" fill="#2e7d32"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.253;0.257;1"/><circle cx="345" cy="98.6" r="7" fill="#2e7d32"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.266;0.270;1"/><circle cx="360" cy="80.1" r="7" fill="#2e7d32"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.516;0.520;1"/><circle cx="632" cy="89.2" r="7" fill="#2e7d32"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.529;0.533;1"/><circle cx="646" cy="105.4" r="7" fill="#2e7d32"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.542;0.546;1"/><circle cx="660" cy="120.0" r="7" fill="#2e7d32"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.129;0.133;1"/><circle cx="210" cy="140.2" r="8" fill="#fff" stroke="#607d8b" stroke-width="4"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.395;0.399;1"/><circle cx="500" cy="81.9" r="8" fill="#fff" stroke="#607d8b" stroke-width="4"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.670;0.674;1"/><circle cx="800" cy="117.7" r="8" fill="#fff" stroke="#607d8b" stroke-width="4"/></g>
<text x="60" y="246" font-size="16" fill="#37474f" font-weight="700">ใบที่ส่งจริง</text>
<line x1="170" y1="240" x2="1050" y2="240" stroke="#b0bec5" stroke-width="2"/>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.225;0.229;1"/><rect x="309" y="230" width="12" height="20" rx="2" fill="#2e7d32"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.239;0.243;1"/><rect x="324" y="230" width="12" height="20" rx="2" fill="#2e7d32"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.253;0.257;1"/><rect x="339" y="230" width="12" height="20" rx="2" fill="#2e7d32"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.266;0.270;1"/><rect x="354" y="230" width="12" height="20" rx="2" fill="#2e7d32"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.516;0.520;1"/><rect x="626" y="230" width="12" height="20" rx="2" fill="#2e7d32"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.529;0.533;1"/><rect x="640" y="230" width="12" height="20" rx="2" fill="#2e7d32"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.542;0.546;1"/><rect x="654" y="230" width="12" height="20" rx="2" fill="#2e7d32"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.129;0.133;1"/><rect x="204" y="230" width="12" height="20" rx="2" fill="#90a4ae"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.395;0.399;1"/><rect x="494" y="230" width="12" height="20" rx="2" fill="#90a4ae"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.670;0.674;1"/><rect x="794" y="230" width="12" height="20" rx="2" fill="#90a4ae"/></g>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.799;0.803;1"/><rect x="933" y="229" width="14" height="22" rx="2" fill="none" stroke="#c62828" stroke-width="2.5" stroke-dasharray="4 3"/></g>
<text x="60" y="300" font-size="16" fill="#37474f" font-weight="700">ปลายทาง</text>
<text x="170" y="300" font-size="16" fill="#546e7a">เห็นใบ heartbeat ตามรอบ = ค่านิ่ง แต่บอร์ดยังอยู่</text>
<g opacity="0"><animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.813;0.817;1"/><rect x="700" y="278" width="352" height="34" rx="8" fill="#ffebee" stroke="#c62828" stroke-width="2"/><text x="876" y="301" font-size="16" font-weight="700" fill="#c62828" text-anchor="middle">heartbeat ไม่มาตามรอบ = บอร์ดมีปัญหา</text></g>
<g font-size="15" fill="#37474f"><circle cx="560" cy="40" r="7" fill="#2e7d32"/><text x="574" y="45">ส่งเพราะค่าเปลี่ยนเกินช่วง</text><circle cx="820" cy="40" r="7" fill="#fff" stroke="#607d8b" stroke-width="4"/><text x="834" y="45">ส่งว่ายังอยู่ (heartbeat)</text></g>
<g><animateMotion dur="10s" repeatCount="indefinite" path="M0 0 H980" keyPoints="0;1;1" keyTimes="0;0.9;1" calcMode="linear"/><line x1="70" y1="24" x2="70" y2="320" stroke="#124e78" stroke-width="2" stroke-dasharray="5 5"/></g>
</svg>
</div>

ค่านิ่งก็ยังส่ง heartbeat ตามรอบเวลา ปลายทางจึงแยกได้ว่า "ค่านิ่ง" หรือ "บอร์ดดับ"

---

## ลองเล่น: heartbeat กับ alert เดินคนละ timer

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-s12-04-heartbeat-and-alert.webp" alt="จอ Emulator นับ beat alert และใบที่ถูกกลั้นไว้ พร้อมกราฟและเส้นเกณฑ์สีแดง"></div>
<div class="credit">ภาพจาก BENTO Emulator</div>
</div>
<div>
<ol class="steps">
<li><span>เปิดลิงก์ <a href="https://ide.bentoedge.com/?example=aiot-s12-04-heartbeat-and-alert" target="_blank"><code>aiot-s12-04-heartbeat-and-alert</code></a> (ครั้งแรกที่เปิด IDE จะมีหน้า EULA ให้กดยอมรับก่อน)</span></li>
<li><span>กด <b>Open in Python</b></span></li>
<li><span>กด <b>▶ Run on Emulator</b> (ไฟล์นี้ไม่ต่อเน็ต ไม่ต้องมีบอร์ด)</span></li>
<li><span>ดูเลข <b>beat</b> เดินตามรอบเวลา แม้ค่าไม่เปลี่ยน</span></li>
<li><span>ดูเลข <b>alert</b> ขึ้นเฉพาะตอนค่าข้ามเส้นแดง ข้ามซ้ำเร็วเกินไปจะถูก <b>กลั้นไว้</b></span></li>
<li><span>เปิดลิ้นชัก Console ดูทุกใบที่ส่งออกจริง</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> beat มาเรื่อย ๆ ส่วน alert มาเป็นครั้งคราว ภาพนี้จบที่ beat 2 · alert 1 · กลั้นไว้ 1</div>
</div>
</div>

<div class="tip">กด <b>▶ Run on Emulator</b> แล้วไม่มีอะไรขึ้น: ตรวจว่าเปิดไฟล์ด้วย <b>Open in Python</b> แล้ว และอยู่แท็บ <b>Python</b></div>

---

## ท่อสองแบบ: MQTT ซองเปิด กับ MQTTS ท่อปิดผนึก

<div class="fig">
<svg viewBox="0 0 1100 440" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:430px" role="img" aria-label="ข้อความเดียวกันบนพอร์ตธรรมดาถูกคนในวง Wi-Fi อ่านออก ส่วนบนพอร์ต TLS อ่านไม่ออก">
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

TLS ให้สองอย่าง: เข้ารหัสทางเดิน และตรวจว่าปลายทางเป็นตัวจริง · ค่าที่วัดผิดตั้งแต่ต้น ไปถึงก็ยังผิด · กิจกรรม 3 ของเราใช้ท่อปิดผนึกนี้แล้ว: <code>broker.bentoedge.com</code> พอร์ต 8886

---

## ของจริง: คำสั่งเดียวกัน ดักได้จากสองพอร์ต

<div class="fig"><img src="img/guide/tls_wire_th.svg" alt="ไบต์ที่บันทึกได้จากพอร์ต 1883 อ่านหัวข้อและคำสั่งออก ส่วนพอร์ต 8883 เห็นแค่ application_data" style="max-height:500px"></div>

ในภาพ: พอร์ตธรรมดา 1883 อ่านออกทุกตัว ส่วนพอร์ต TLS (ในภาพคือ 8883) อ่านไม่ออกเลย

<div class="credit">คู่มือ BENTO Scene ตอนที่ 10 · ไบต์จริงที่คัดลอกจากการเชื่อมต่อบนเครื่องเดียวกัน</div>

---

## ลองเล่น: Scene บอกเองว่าตอนนี้เข้ารหัสหรือยัง

<div class="play">
<div>
<div class="shot tall"><img src="img/course/s04-security.webp" alt="บน แผงต่อบอร์ดของ Scene กรอบสีเหลือง MQTT เปิดเฉพาะเครื่องนี้ (ไม่เข้ารหัส) และลิงก์ตั้งค่าความปลอดภัย ล่าง หน้าตั้งค่า การเชื่อมต่อ ความปลอดภัย แถวโหมดโบรกเกอร์และโหมด TLS"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.7 ถังน้ำเล็กที่ยังไม่แชร์ · บน: แผงต่อบอร์ด · ล่าง: หน้าที่ลิงก์เปิด · เลขในภาพตรงกับขั้นทางขวา · ภาพจาก Scene รุ่นเก่า ชื่อปุ่มอาจต่างเล็กน้อย</div>
</div>
<div>
<p><b>ก่อนเริ่ม</b> ใน Scene เลือก <b>ถังน้ำเล็ก</b> และเปิดสวิตช์ <b>แผงช่าง</b> (Scene ต้องยังไม่ได้แชร์ ถ้าแชร์แล้วจะไม่เห็นกรอบสีเหลือง)</p>
<ol class="steps">
<li><span>ดู<b>กรอบสีเหลือง</b>บนแผงต่อบอร์ด อ่านว่าใครต่อได้ และเข้ารหัสไหม (กรอบเป็นสีเหลืองเฉพาะตอนที่ Scene ยังไม่แชร์)</span></li>
<li><span>กดลิงก์ <b>ตั้งค่าความปลอดภัย</b> ในกรอบ</span></li>
<li><span>อ่านแถว <b>โหมดโบรกเกอร์</b> กับ <b>โหมด TLS</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> โหมดโบรกเกอร์ขึ้น "… ยังเป็น MQTT แบบธรรมดา ไม่เข้ารหัส" และโหมด TLS ขึ้น "ปิดอยู่" · งานรวมเราจะมาเปิดแถวนี้เอง</div>
<div class="tip">ไม่เห็นกรอบสีเหลือง: Scene แชร์แล้ว หรือแผง <b>ต่อบอร์ด</b> ยังไม่ขึ้น (เปิดสวิตช์ <b>แผงช่าง</b>)</div>
<div class="warn">ใช้ Scene บนเครือข่ายห้องแล็บเท่านั้น อย่าเปิดพอร์ตของ Scene ออกอินเทอร์เน็ต</div>
</div>
</div>

---

<!-- _class: sec -->

<div class="when">0:50 – 2:05 · ลงมือ กิจกรรม 1 → 4</div>

# กิจกรรมของวันนี้

<div class="lead">ทำคนเดียวได้ทุกกิจกรรม กิจกรรม 3–4 ต้องเห็นข้อความของตัวเองที่ตัวรับ และส่งสำเนาเข้า <code>class/&lt;รหัสรุ่น&gt;/</code> ให้โค้ชเห็นบนจอรวม</div>

<div class="flow"><b>กิจกรรม 1<br>Wi-Fi</b><i>→</i><b>กิจกรรม 2<br>topic + payload</b><i>→</i><b>กิจกรรม 3<br>publish</b><i>→</i><b>กิจกรรม 4<br>subscribe + echo</b><i>→</i><b>งานรวม<br>MQTTs</b></div>

<div class="budget"><span>ชื่ออุปกรณ์ <b>eva-&lt;เลขโต๊ะ&gt;</b></span><span>broker <b>broker.bentoedge.com</b> TLS <b>8886</b></span><span>ชื่อผู้ใช้ <b>/me</b> รหัสผ่านบนบัตร</span><span>topic <b>bento/&lt;ชื่อผู้ใช้&gt;/eva-&lt;เลขโต๊ะ&gt;/…</b></span><span>ติดขัด: ใบงานข้อ 8</span></div>

<div class="chal"><b>ท้าทาย:</b> payload ของหน้างานใครเล็กที่สุด แต่เพื่อนอ่านแล้วเข้าใจทุกคีย์โดยไม่ต้องถาม?</div>

---
## กิจกรรม 1 (1/2) ต่อ Wi-Fi ครั้งแรก: เปิดไฟล์และใส่ Wi-Fi

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-s02-01-wifi-first-connect.webp" alt="จอ Eva Kit แสดงสถานะต่อสำเร็จ เวลาที่ใช้ต่อ และ IP"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=aiot-s02-01-wifi-first-connect" target="_blank">aiot-s02-01-wifi-first-connect</a></div>
<div class="warn">รหัส Wi-Fi อยู่บนบอร์ดเท่านั้น ห้ามติดไปในไฟล์ที่ commit คลิป ภาพหน้าจอ หรือแชตกลุ่ม</div>
</div>
<div>
<p><b>ก่อนเริ่ม</b> ใน BENTO IDE กด <b>Connect</b> ต่อ Eva Kit ไว้แล้ว (คาบ 2)</p>
<ol class="steps">
<li><span>เปิดลิงก์ <a href="https://ide.bentoedge.com/?example=aiot-s02-01-wifi-first-connect" target="_blank"><code>aiot-s02-01-wifi-first-connect</code></a><br>รอ 2-7 วินาทีให้ตัวอย่างโหลด ถ้ายังขึ้น "No examples match" ให้รอแล้วดูอีกครั้ง</span></li>
<li><span>กด <b>Open in Python</b></span></li>
<li><span>บนบอร์ด เปิดการ์ด <b>Wi-Fi Setting</b> แล้วต่อ Wi-Fi ที่จะใช้ก่อน (Hotspot มือถือของทีม หรือวงที่โค้ชบอก) (แตะ Scan เลือกวง แตะ Connect พิมพ์รหัส แตะเครื่องหมายถูก)</span></li>
<li><span>ที่บรรทัด 17 พิมพ์ชื่อวง Wi-Fi ที่บอร์ดใช้ได้ (Hotspot มือถือของทีม หรือวงที่โค้ชบอก) ใน <code>WIFI_SSID</code></span></li>
<li><span>ที่บรรทัด 18 พิมพ์รหัสของวง Wi-Fi นั้นใน <code>WIFI_PASS</code></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> แท็บ Python บรรทัด 1 คือ <code># 01_wifi_first_connect.py</code> · <b>ผ่านเมื่อ</b> บรรทัด 17 กับ 18 เป็นของ Wi-Fi ที่บอร์ดใช้แล้ว<br><b>ไม่มีบอร์ดหรือ Wi-Fi:</b> ทำขั้น 1–2 แล้วไปหน้า "ถ้าบอร์ดหรือ Wi-Fi ไม่พร้อม"</div>
</div>
</div>

---
## กิจกรรม 1 (2/2) ต่อ Wi-Fi ครั้งแรก: รัน อ่านผล และเก็บกวาด

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-s02-01-wifi-first-connect.webp" alt="จอ Eva Kit แสดงสถานะต่อสำเร็จ เวลาที่ใช้ต่อ และ IP"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=aiot-s02-01-wifi-first-connect" target="_blank">aiot-s02-01-wifi-first-connect</a></div>
</div>
<div>
<ol class="steps" style="counter-reset:st 5">
<li><span>ตรวจว่าอยู่แท็บ <b>Python</b> (ถ้าอยู่แท็บ Blocks ปุ่ม Program to Device จะขึ้น "No code to program")</span></li>
<li><span>กด <b>Program to Device</b> (ถ้าบอร์ดมีโปรแกรม C อยู่ จะถามว่า Replace โปรเจกต์ไหม และไฟล์ของโปรเจกต์นั้นจะถูกลบ)</span></li>
<li><span>บูตครั้งแรกรอประมาณ 40 วินาที ข้อความ OPTIGA TIMEOUT ไม่ใช่ error ของโปรแกรมคุณ รอจนป้าย "กำลังต่อ" สีส้มขึ้น แล้วจอนิ่งจนเวลากับ IP ขึ้น</span></li>
<li><span>จดเวลาที่ใช้ต่อ (ms) และ IP จากจอบอร์ด<br>ถ้าบอร์ดต่อ Wi-Fi อยู่แล้ว จะได้ 0 ms นี่ปกติ ให้จด 0 ms ตามที่เห็น พร้อม IP</span></li>
<li><span>ที่บรรทัด 18 แก้รหัสกลับเป็นตัวยึดเดิมทันที</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ป้าย "กำลังต่อ" สีส้มก่อน แล้วจอนิ่ง จากนั้นเวลาที่ใช้ต่อ (ms) กับ IP ขึ้นตัวใหญ่ · <b>ผ่านเมื่อ</b> จอบอร์ดจริงแสดง IP ของวงห้อง (ไม่ใช่ <code>0.0.0.0</code>) และเวลาที่ใช้ต่อ และสำเนาบน IDE ไม่มีรหัสจริงค้างอยู่แล้ว<br><b>ไม่มีบอร์ดหรือ Wi-Fi:</b> ดูภาพจอด้านซ้าย แล้วไปหน้า "ถ้าบอร์ดหรือ Wi-Fi ไม่พร้อม"</div>
</div>
</div>

<div class="tip">① จอนิ่งได้ถึงราว 85 วินาที ยังไม่ได้ค้าง รอก่อน ② ตอนยังไม่ต่อ wifi.ip() คืน <code>"0.0.0.0"</code> ซึ่ง <code>if</code> ถือว่าจริง ③ Authentication Failed คือรหัสผิด · Network Not Found คืออยู่นอกระยะ</div>

---
## กิจกรรม 2 (1/2) ตั้งชื่อ topic ก่อนส่ง

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-s10-01-topic-design.webp" alt="จอต้นไม้ของ topic สีเขียว publish ได้ สีส้ม wildcard" style="max-height:215px"></div>
<div class="credit">ภาพจาก BENTO Emulator · ไฟล์นี้ไม่ต่อเน็ต รันได้ทันที</div>
</div>
<div>
<p><b>ก่อนเริ่ม</b> มีชื่อผู้ใช้ของฉันจากหน้า <code>broker.bentoedge.com/me</code> (เช่น <code>user07</code>) และ IDE กด <b>Connect</b> ต่อ Eva Kit ไว้แล้ว</p>
<ol class="steps">
<li><span>เปิดลิงก์ <a href="https://ide.bentoedge.com/?example=aiot-s10-01-topic-design" target="_blank"><code>aiot-s10-01-topic-design</code></a></span></li>
<li><span>กด <b>Open in Python</b></span></li>
<li><span>ที่บรรทัด 16 พิมพ์ชื่อผู้ใช้ของฉันใน <code>USERNAME</code> (<code>ROOT = "bento"</code> ตั้งให้แล้ว)</span></li>
<li><span>กด <b>Program to Device</b></span></li>
<li><span>ดูจอบอร์ด: topic ที่ publish ได้ (เขียว) กับ wildcard (ส้ม)</span></li>
<li><span>เขียน topic 4 ตัวของหน้างานที่เลือกลงใบงาน</span></li>
<li><span>เขียน wildcard 2 ตัวที่ฝั่งรับจะใช้ลงใบงาน</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> การ์ดเขียว 4 แถว <code>bento / ชื่อผู้ใช้ / telemetry · event · status · command</code> และการ์ดส้ม 2 แถว wildcard · <b>ผ่านเมื่อ</b> ใบงานมี topic ของหน้างานฉันครบ 4 ตัว<br><b>ไม่มีบอร์ด:</b> กด <b>▶ Run on Emulator</b> แทน <b>Program to Device</b> ไฟล์นี้ไม่ต่อเน็ต จอเหมือนกัน</div>
</div>
</div>

<div class="tip">① wildcard ใช้ตอน subscribe เท่านั้น ใส่ตอน publish จะไม่มีใครได้รับ ② จอขึ้นแต่ชื่อผู้ใช้ตัวยึด: ยังไม่ได้แก้บรรทัด 16 หรือลืมกด <b>Program to Device</b> ③ อ่านกับดักบนหัวไฟล์</div>

---
## กิจกรรม 2 (2/2) ตั้งรูปข้อความ (payload) ก่อนส่ง

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-s10-02-payload-shape.webp" alt="จอเทียบขนาด payload สามแบบเป็นไบต์" style="max-height:215px"></div>
<div class="credit">ภาพจาก BENTO Emulator · ไฟล์นี้ไม่ต่อเน็ต รันได้ทันที</div>
</div>
<div>
<ol class="steps">
<li><span>เปิดลิงก์ <a href="https://ide.bentoedge.com/?example=aiot-s10-02-payload-shape" target="_blank"><code>aiot-s10-02-payload-shape</code></a></span></li>
<li><span>กด <b>Open in Python</b></span></li>
<li><span>ที่บรรทัด 22 พิมพ์ชื่อผู้ใช้ของฉันใน <code>USERNAME</code> (ใช้ตัวอักษรอังกฤษสั้น ๆ)</span></li>
<li><span>กด <b>Program to Device</b></span></li>
<li><span>ดูแท่งสามแท่ง แล้วจดขนาดไบต์ของแต่ละแบบจากจอบอร์ด</span></li>
<li><span>แก้ <code>good</code> บรรทัด 48–51 เป็น payload ของหน้างาน มี <code>id</code> มีหน่วย ตัวเลขเป็นตัวเลข</span></li>
<li><span>กด <b>Program to Device</b> อีกครั้ง แล้วจดขนาดใหม่ลงตาราง 4 แถวของใบงาน</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> แท่งสามแท่ง หลวมเกินไป · แน่นเกินไป · พอดี แต่ละแท่งมีขนาดเป็นไบต์ · <b>ผ่านเมื่อ</b> ตารางในใบงานครบ 4 แถว พร้อมขนาดไบต์ที่อ่านจากจอ<br><b>ไม่มีบอร์ด:</b> กด <b>▶ Run on Emulator</b> แทน ไฟล์นี้ไม่ต่อเน็ต อ่านขนาดไบต์จากจอ Emulator</div>
</div>
</div>

<div class="tip">① <code>"25.5"</code> ที่มีเครื่องหมายคำพูดเป็นสตริง dashboard จึงวาดกราฟไม่ได้ ② ใส่ชื่อผู้ใช้ยาวหรือเป็นไทย แท่ง "พอดี" จะยาวเกินจริง ③ อ่านกับดักบนหัวไฟล์</div>

---
## กิจกรรม 3 (1/2) ส่งขึ้น broker: เตรียมตัวรับและแก้ค่า

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-s10-03-connect-and-publish.webp" alt="จอบันไดสามขั้น WiFi broker publish และตัวนับใบที่ส่ง"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=aiot-s10-03-connect-and-publish" target="_blank">aiot-s10-03-connect-and-publish</a></div>
</div>
<div>
<p><b>ก่อนเริ่ม</b> มีชื่อผู้ใช้จากหน้า <code>/me</code> และรหัสผ่านบนบัตร (ลืมรหัส: กด <b>ขอรหัสผ่าน MQTT ใหม่</b> ที่หน้า <code>/me</code> รหัสใหม่แสดงครั้งเดียว รหัสเก่าใช้ไม่ได้ทันที) และ IDE กด <b>Connect</b> ต่อ Eva Kit ไว้แล้ว</p>
<ol class="steps">
<li><span>เปิด MQTT Explorer บนโน้ตบุ๊ก</span></li>
<li><span>ตั้งการเชื่อมต่อ: Host <code>broker.bentoedge.com</code> พอร์ต <code>8886</code> เปิด Encryption (tls)</span></li>
<li><span>ใส่ชื่อผู้ใช้จาก <code>/me</code> และรหัสผ่านบนบัตร</span></li>
<li><span>กด Connect</span></li>
<li><span>Subscribe <code>bento/&lt;ชื่อผู้ใช้&gt;/#</code> แล้วเปิดตัวรับค้างไว้</span></li>
<li><span>ใน IDE เปิดลิงก์ <a href="https://ide.bentoedge.com/?example=aiot-s10-03-connect-and-publish" target="_blank"><code>aiot-s10-03-connect-and-publish</code></a></span></li>
<li><span>กด <b>Open in Python</b></span></li>
<li><span>ที่บรรทัด 18 พิมพ์ชื่อผู้ใช้ใน <code>USERNAME</code></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> MQTT Explorer ขึ้นสถานะเชื่อมต่อ ยังเงียบเพราะบอร์ดยังไม่ส่ง · <b>ผ่านเมื่อ</b> subscribe แล้ว และบรรทัด 18 ไม่ใช่ตัวยึดเดิม<br><b>ไม่มีบอร์ด Wi-Fi หรือบัญชี:</b> โค้ชสาธิตกิจกรรม 3 บนโปรเจกเตอร์ แล้วทำหน้า "ถ้าบอร์ดหรือ Wi-Fi ไม่พร้อม"</div>
</div>
</div>

<div class="tip">Connect ไม่ติดที่ MQTT Explorer: ชื่อผู้ใช้หรือรหัสผ่านผิด หรือยังไม่ได้เปิด Encryption (tls) หรือ Wi-Fi ปิดพอร์ต 8886</div>

---
## กิจกรรม 3 (2/2) ส่งขึ้น broker: รัน ตรวจ และเก็บกวาด

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-s10-03-connect-and-publish.webp" alt="จอบันไดสามขั้น WiFi broker publish และตัวนับใบที่ส่ง"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=aiot-s10-03-connect-and-publish" target="_blank">aiot-s10-03-connect-and-publish</a></div>
</div>
<div>
<ol class="steps">
<li><span>ที่บรรทัด 19 พิมพ์รหัสผ่านบนบัตรใน <code>PASSWORD</code></span></li>
<li><span>ที่บรรทัด 22 พิมพ์ชื่อวง Wi-Fi ที่บอร์ดใช้ได้ (Hotspot มือถือของทีม หรือวงที่โค้ชบอก) ใน <code>WIFI_SSID</code> และที่บรรทัด 23 พิมพ์รหัสวงนั้นใน <code>WIFI_PASS</code></span></li>
<li><span>กด <b>Program to Device</b></span></li>
<li><span>ดูป้ายสามขั้นบนจอบอร์ดไล่เป็นสีเขียว</span></li>
<li><span>ดูที่ตัวรับ: ข้อความ 10 ใบ <code>count</code> เรียง 1 ถึง 10</span></li>
<li><span>ส่งสำเนาให้โค้ช: แก้บรรทัด 26 เป็น <code>TOPIC = "class/&lt;รหัสรุ่น&gt;/" + USERNAME + "/telemetry"</code><br><code>&lt;รหัสรุ่น&gt;</code> ดูที่ /me ผิดแล้วข้อความถูกทิ้งเงียบ ๆ</span></li>
<li><span>กด <b>Program to Device</b> อีกรอบ เมื่อโค้ชบอก</span></li>
<li><span>แก้บรรทัด 19 และ 23 กลับเป็นตัวยึดเดิมทันที</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ป้าย WiFi · broker · publish เขียวทีละขั้น ตัวรับขึ้น JSON (<code>id</code> <code>count</code> <code>uptime_s</code>) ใบละ 2 วินาที · <b>ผ่านเมื่อ</b> ครบ 10 ข้อความ <code>count</code> 1 ถึง 10 ไม่ข้าม และโค้ชเห็นสำเนาบนจอรวม<br><b>ไม่มีบอร์ด Wi-Fi หรือบัญชี:</b> ทำหน้า "ถ้าบอร์ดหรือ Wi-Fi ไม่พร้อม"</div>
</div>
</div>

<div class="tip">① ป้ายขั้น 2 แดง: ชื่อผู้ใช้ รหัสผ่าน หรือ broker สะกดผิด หรือ Wi-Fi ปิดพอร์ต 8886 ② <code>client_id</code> ซ้ำเพื่อน สองบอร์ดเตะกันหลุด ③ ต่อได้แต่ตัวรับเงียบ: topic อยู่นอกพื้นที่ ④ ไฟล์ตั้ง <code>tls=True</code> (บรรทัด 96) ให้แล้ว ⑤ เฟิร์มแวร์ต่ำกว่า 1.13.4: ใช้ทางสำรอง <code>port=1884</code> (ใบงาน)</div>

---

## หัวใจของโค้ด กิจกรรม 1 และ 3: สามบรรทัดที่ต้องอธิบายได้

<div class="cols">
<div>

```python
# aiot-s02-01 / aiot-s10-03
st_wifi.text("1) WiFi        กำลังต่อ " + WIFI_SSID)
ui.poll()                    # ① ป้ายขึ้นจอก่อน
if not wifi.connect(WIFI_SSID, WIFI_PASS):  # บล็อกได้ ~85 วิ
    st_wifi.text("1) WiFi        ต่อไม่ได้")
    raise Stop
st_wifi.text("1) WiFi        IP " + wifi.ip())
```

<div class="shot"><img src="img/ex/aiot-s10-03-connect-and-publish.webp" alt="ป้ายสามขั้นขึ้นจอก่อนบรรทัดที่บล็อก" style="max-height:230px"></div>
<div class="credit">① บนจอจริง: ป้ายแต่ละขั้นขึ้นก่อนบรรทัดที่บล็อก · ภาพจาก BENTO Emulator</div>

</div>
<div>

```python
# aiot-s10-03 (broker.bentoedge.com: TLS พอร์ต 8886)
ok = mqtt.connect(BROKER, PORT, tls=True,   # PORT = 8886
                  client_id=CLIENT_ID,   # ② ห้ามซ้ำเพื่อน
                  username=USERNAME, password=PASSWORD,
                  keepalive=60)
try:
    sent = mqtt.publish(TOPIC, json.dumps(payload))
except OSError:      # ③ ยังไม่ต่อ = โยน OSError ไม่ใช่คืน False
    break
# finally:
mqtt.disconnect()    # ปิดทุกครั้ง แม้ถูกหยุดกลางทาง
```

<div class="anim-in">
<p>① ระหว่าง <code>connect()</code> จอไม่ขยับเลย ป้ายบอกคนดูว่าบอร์ดยังทำงานอยู่</p>
<p>② <code>client_id</code> ซ้ำ broker จะเตะตัวเก่าออก สองบอร์ดผลัดกันหลุด</p>
<p>③ <code>True</code> แปลว่าส่งออกจากบอร์ดแล้ว ยังไม่แปลว่าถึง</p>
</div>

</div>
</div>


---

## ก่อนกิจกรรม 4: คำสั่งที่ไม่มีคำตอบ คือคำสั่งที่ยังไม่สำเร็จ

<div class="fig"><img src="img/guide/fnd_cmd_ack_tank_th.svg" alt="สามขั้นของคำสั่งที่ตรวจผลได้: ส่งคำสั่ง รอคำตอบ ดูผลจริง" style="max-height:400px"></div>

`publish()` คืน True คือขั้นแรกเท่านั้น กิจกรรม 4 เราจะนับของที่กลับมาจริงให้เห็นกับตา

<div class="credit">คู่มือ BENTO Scene พื้นฐานที่ 8</div>

---
## กิจกรรม 4 (1/4) รับคำสั่งกลับ: เปิดและรันตัวรับคำสั่ง

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-s10-04-subscribe-command.webp" alt="จอรอคำสั่งจากข้างนอก แสดง topic ที่เฝ้าอยู่และคำสั่งล่าสุด" style="max-height:215px"></div>
<div class="credit">ภาพจาก BENTO Emulator</div>
</div>
<div>
<p><b>ก่อนเริ่ม</b> MQTT Explorer ยังต่อ broker ค้างไว้จากกิจกรรม 3 และ IDE กด <b>Connect</b> ต่อ Eva Kit ไว้แล้ว</p>
<ol class="steps">
<li><span>เปิดลิงก์ <a href="https://ide.bentoedge.com/?example=aiot-s10-04-subscribe-command" target="_blank"><code>aiot-s10-04-subscribe-command</code></a></span></li>
<li><span>กด <b>Open in Python</b></span></li>
<li><span>ที่บรรทัด 21 พิมพ์ชื่อผู้ใช้ใน <code>USERNAME</code></span></li>
<li><span>ที่บรรทัด 22 พิมพ์รหัสผ่านบนบัตรใน <code>PASSWORD</code></span></li>
<li><span>ที่บรรทัด 24 พิมพ์ชื่อวง Wi-Fi ที่บอร์ดใช้ได้ (Hotspot มือถือของทีม หรือวงที่โค้ชบอก) ใน <code>WIFI_SSID</code></span></li>
<li><span>ที่บรรทัด 25 พิมพ์รหัสของวง Wi-Fi นั้นใน <code>WIFI_PASS</code></span></li>
<li><span>กด <b>Program to Device</b></span></li>
<li><span>รอไฟ MQTT มุมขวาบนของจอบอร์ดเป็นสีเขียว</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอขึ้น "กำลังรอคำสั่ง" มีจุดวิ่งและเลข "รอบที่" เพิ่มขึ้นเรื่อย ๆ · <b>ผ่านเมื่อ</b> ไฟ MQTT บนจอบอร์ดเป็นสีเขียว บอร์ดกำลังรอคำสั่งที่ topic <code>bento/&lt;ชื่อผู้ใช้&gt;/command</code> (บรรทัด 31 ตั้งให้แล้ว)<br><b>ไม่มีบอร์ด Wi-Fi หรือบัญชี:</b> ไปหน้า "ถ้าบอร์ดหรือ Wi-Fi ไม่พร้อม" ดู <code>tiny/pump/cmd</code> คำสั่งที่บอร์ดส่ง</div>
</div>
</div>

<div class="tip">ไฟ MQTT ไม่เขียว: ชื่อผู้ใช้หรือรหัสผ่านผิด หรือ Wi-Fi ปิดพอร์ต 8886 ตรวจบรรทัด 21 และ 22 ก่อน</div>

---
## กิจกรรม 4 (2/4) รับคำสั่งกลับ: ส่งคำสั่งจากโน้ตบุ๊ก

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-s10-04-subscribe-command.webp" alt="จอรอคำสั่งจากข้างนอก แสดง topic ที่เฝ้าอยู่และคำสั่งล่าสุด" style="max-height:215px"></div>
<div class="credit">ภาพจาก BENTO Emulator</div>
</div>
<div>
<ol class="steps">
<li><span>ดูจอบอร์ดก่อน ต้องขึ้น "กำลังรอคำสั่ง" (subscribe แล้ว) ส่งคำสั่งหลังจากนี้เท่านั้น ข้อความที่ส่งก่อนหน้านี้บอร์ดไม่ได้รับ</span></li>
<li><span>ที่ MQTT Explorer เปิดช่อง Publish ตั้ง topic เป็น <code>bento/&lt;ชื่อผู้ใช้&gt;/command</code></span></li>
<li><span>ส่ง <code>{"cmd":"count"}</code> 1 ครั้ง ดูป้าย "คำสั่งล่าสุดที่ได้รับ" บนจอบอร์ด</span></li>
<li><span>ส่ง <code>{"cmd":"count"}</code> อีก 2 ครั้ง (รวม 3 ครั้ง)</span></li>
<li><span>ส่ง <code>{"cmd":"beep"}</code> 1 ครั้ง</span></li>
<li><span>ส่ง <code>hello</code> 1 ครั้ง (ไม่ใช่ JSON)</span></li>
<li><span>ที่ IDE แก้บรรทัด 22 และ 25 กลับเป็นตัวยึดเดิมทันที</span></li>
</ol>
<p>ส่งจาก Terminal ของ Mac หรือ Linux ก็ได้ (คำสั่งอยู่ในใบงาน)</p>
<div class="see"><b>ควรเห็น</b> <code>count</code> → ป้ายเป็น count เลขใหญ่ +1 (3 ครั้งได้ 3) · <code>beep</code> → ป้ายเป็น beep เลขเป็น 4 · <code>hello</code> → ป้ายแดง "ไม่รู้จัก:" และโปรแกรมไม่ตาย · <b>ผ่านเมื่อ</b> โค้ชเห็น "คำสั่งล่าสุด" เปลี่ยนตามที่ส่ง<br><b>ไม่มีบอร์ด Wi-Fi หรือบัญชี:</b> ทำหน้า "ถ้าบอร์ดหรือ Wi-Fi ไม่พร้อม"</div>
</div>
</div>

<div class="tip">① payload เป็น <code>bytes</code> ต้อง <code>.decode()</code> ② บอร์ดเงียบ: topic ที่ส่งต้องตรงกับ <code>TOPIC_CMD</code> ทุกชั้น และเป็นบัญชีเดียวกัน (topic นอกพื้นที่ถูกทิ้งเงียบ ๆ)</div>

---
## กิจกรรม 4 (3/4) นับว่าถึงจริงกี่ใบ: รอบปกติ

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-s10-06-sent-is-not-delivered.webp" alt="จอเทียบ publish บอกว่าสำเร็จ กับที่เดินทางกลับมาถึงจริง" style="max-height:215px"></div>
<div class="credit">ภาพจาก BENTO Emulator</div>
</div>
<div>
<ol class="steps">
<li><span>เปิดลิงก์ <a href="https://ide.bentoedge.com/?example=aiot-s10-06-sent-is-not-delivered" target="_blank"><code>aiot-s10-06-sent-is-not-delivered</code></a></span></li>
<li><span>กด <b>Open in Python</b></span></li>
<li><span>ที่บรรทัด 21 และ 22 พิมพ์ Wi-Fi ที่บอร์ดใช้ได้ใน <code>WIFI_SSID</code> และ <code>WIFI_PASS</code></span></li>
<li><span>ที่บรรทัด 25 พิมพ์ชื่อผู้ใช้ใน <code>USERNAME</code></span></li>
<li><span>ที่บรรทัด 26 พิมพ์รหัสผ่านบนบัตรใน <code>PASSWORD</code></span></li>
<li><span>กด <b>Program to Device</b> (topic บรรทัด 33 คือ <code>bento/&lt;ชื่อผู้ใช้&gt;/echo</code> ตั้งให้แล้ว ไฟล์รอ 1 วินาทีหลัง subscribe)</span></li>
<li><span>รอจอขึ้น "ต่างกัน … ใบ" แล้วจดเลขซ้าย (บอกว่าส่งแล้ว) และเลขขวา (กลับมาจริง) ลงตาราง</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> เลขซ้าย (publish บอกว่าสำเร็จ) กับเลขขวา (กลับมาจริง) และ "ต่างกัน … ใบ" เขียวถ้าครบ แดงถ้าไม่ครบ · <b>ผ่านเมื่อ</b> ตารางมีเลขรอบปกติ<br><b>ไม่มีบอร์ด Wi-Fi หรือบัญชี:</b> ดูภาพจอด้านซ้าย (ส่ง 10 กลับมา 10) แล้วทำหน้า "ถ้าบอร์ดหรือ Wi-Fi ไม่พร้อม"</div>
</div>
</div>

<div class="tip">จอขึ้น "ปฏิเสธ": ตรวจชื่อผู้ใช้ที่หน้า /me และรหัสผ่านบนบัตร (ยังเป็นตัวยึดเดิมหรือเปล่า)</div>

---
## กิจกรรม 4 (4/4) นับว่าถึงจริงกี่ใบ: รอบถูกรบกวน

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-s10-06-sent-is-not-delivered.webp" alt="จอเทียบ publish บอกว่าสำเร็จ กับที่เดินทางกลับมาถึงจริง" style="max-height:215px"></div>
<div class="credit">ภาพจาก BENTO Emulator</div>
</div>
<div>
<ol class="steps">
<li><span>ที่บรรทัด 34 แก้เป็น <code>N = 60</code></span></li>
<li><span>ที่บรรทัด 21 และ 22 เปลี่ยนเป็นชื่อกับรหัสของ Hotspot มือถือตัวเอง</span></li>
<li><span>กด <b>Program to Device</b></span></li>
<li><span>พอเลขซ้ายถึงราว 10 ปิด Hotspot บนมือถือ</span></li>
<li><span>รอจอสรุป แล้วจดเลขซ้ายกับขวาลงแถว "ถูกรบกวน"</span></li>
<li><span>ที่บรรทัด 21 และ 22 ใส่ Wi-Fi ที่บอร์ดใช้กลับ แล้วกด <b>Program to Device</b></span></li>
<li><span>แก้บรรทัด 22 และ 26 กลับเป็นตัวยึดเดิมทันที</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอสรุปขึ้น "ต่างกัน … ใบ" · ถ้าเป็น 0 แปลว่าปิด Hotspot ช้าไป ทำรอบนี้ใหม่ · <b>ผ่านเมื่อ</b> ตารางมีเลขสองรอบ<br><b>ไม่มี Hotspot หรือบอร์ด:</b> โค้ชสาธิตรอบนี้บนโปรเจกเตอร์ นักเรียนจดเลขจากจอโค้ช</div>
</div>
</div>

<div class="tip">ต่อ Hotspot ไม่ได้: บาง Hotspot ปิดพอร์ต 8886 ถามโค้ช หรือถ้าเลขซ้ายเดินเร็วจนปิด Hotspot ไม่ทัน: เพิ่ม N เป็นค่ามากขึ้น</div>

---

## หัวใจของโค้ด กิจกรรม 4: ฟังให้ทัน แล้วนับของที่กลับมา

<div class="cols">
<div>

```python
# aiot-s10-04-subscribe-command
mqtt.subscribe(TOPIC_CMD)
while True:
    msg = mqtt.get_message()   # ① ถามทุกรอบ ห้ามหลับยาว
    if msg is not None:
        topic, raw = msg       # raw เป็น bytes
        try:
            cmd = json.loads(raw.decode())
        except ValueError:     # ② คนส่งมั่วได้เสมอ
            cmd = {}
    ui.poll()
    time.sleep_ms(LOOP_MS)
```

</div>
<div>

```python
# aiot-s10-06-sent-is-not-delivered (ย่อ)
mqtt.subscribe(TOPIC_ECHO)     # ฟัง topic ของตัวเอง
for i in range(1, N + 1):
    if mqtt.publish(TOPIC_ECHO, json.dumps({"seq": i})):
        claimed += 1           # "เราบอกว่าส่งแล้ว"
    t0 = time.ticks_ms()
    while time.ticks_diff(time.ticks_ms(), t0) < 400:
        if mqtt.get_message() is not None:
            seen += 1          # ③ "กลับมาจริง"
        time.sleep_ms(20)
```

</div>
</div>

<div class="tip">① ข้อความใหม่ทับของเก่าเงียบ ๆ ถ้าถามไม่ทัน ② ข้อความที่ไม่ใช่ JSON ต้องไม่ทำให้โปรแกรมตาย ③ <code>claimed ≠ seen</code> เมื่อไร ป้ายผลต่างจะเป็นสีแดง</div>

---

## ถ้าบอร์ดหรือ Wi-Fi ไม่พร้อม: ทำแทนบน Emulator กับ Scene

<div class="play">
<div>
<div class="shot"><img src="img/course/s00-ide-live.webp" alt="BENTO IDE: บรรทัด 1 ถึง 5 ที่วางจาก Scene ปุ่ม Run on Emulator ป้าย LIVE บนจอจำลอง และข้อความ connected to the real broker" style="max-height:330px"></div>
<div class="credit">ภาพจาก BENTO IDE + BENTO Emulator (คาบ 1) · เลขในภาพ ① บรรทัดที่วางทับ ② Run on Emulator ③ ป้าย LIVE ④ ข้อความ connected · ใช้แทนกิจกรรม 3–4 และงานรวมเมื่อบอร์ด Wi-Fi หรือบัญชี broker ไม่พร้อม</div>
</div>
<div>
<p><b>ก่อนเริ่ม</b> ตัวอย่าง <a href="https://ide.bentoedge.com/?example=tiny-tank" target="_blank"><code>tiny-tank</code></a> ส่งและรับ topic จริงกับ Scene บนโน้ตบุ๊กเครื่องเดียวกัน ไม่ใช้ Wi-Fi ห้อง ไม่ใช้บัญชี broker</p>
<ol class="steps">
<li><span>Scene: <b>ถังน้ำเล็ก</b> · <b>×10</b> · เปิด <b>แผงช่าง</b> · แผง <b>ต่อบอร์ด</b> กด <b>▸ วิธีต่อบอร์ดใหม่</b> · คัดลอก 5 บรรทัด (ขั้นละเอียดอยู่ในคาบ 1 กิจกรรม 1)</span></li>
<li><span>IDE: เปิด <code>tiny-tank</code> › <b>Open in Python</b> · ลากเลือกบรรทัด 1–5 แล้ววางทับ</span></li>
<li><span>กด <b>Run on Emulator</b> · Chrome ถาม Access other apps and services กด <b>Allow</b></span></li>
<li><span>รอป้ายมุมขวาบนของจอจำลองเป็น <b>LIVE</b> แล้วแตะ <b>เปิด/ปิดปั๊ม</b> (ก่อน Stop แตะปิดปั๊มก่อน)</span></li>
<li><span>ที่ Scene ดูแผง <b>ข้อความ MQTT</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> <code>tiny/tank</code> Scene ส่ง <code>{"level":…,"pump":…}</code> · <code>tiny/pump/cmd</code> บอร์ดส่ง <code>{"on":…}</code> · <code>tiny/pump/state</code> Scene ตอบกลับ คำสั่งกับคำตอบมาเป็นคู่</div>
</div>
</div>

<div class="tip">ภารกิจ <b>เติมน้ำให้ถัง แล้วปิดปั๊มก่อนน้ำล้น</b> (<code>first_fill</code>) ของถังน้ำเล็ก: ตัวอย่างที่ยังไม่แก้ และไม่มีใครแตะปุ่มปั๊ม Scene ตัดสิน <b>ไม่ผ่าน</b> (ปั๊มไม่เปิดภายใน 30 วินาทีหลังระดับ ≤ 20) วิธีทำให้ผ่านอยู่ในคาบ 1</div>

---

<!-- _class: sec -->

<div class="when">2:15 – 2:40 · งานรวม (ระดับ 5) · Eva Kit เท่านั้น</div>

# งานรวม · ล็อกสายด้วย MQTTs

<div class="lead">วันนี้เราขึ้นบันไดขั้น 2 คือโหมด TLS ของ BENTO Scene บนโน้ตบุ๊กของตัวเอง</div>

<img src="img/guide/fnd_ladder_th.svg" alt="บันไดการป้องกันห้าขั้นของ BENTO Scene" style="max-height:400px;background:#fff;border-radius:12px;padding:6px">

<div class="credit" style="color:#e3f2fd">คู่มือ BENTO Scene บทเรียนที่ 0</div>

---

## แผนที่พอร์ตของวันนี้: ใครคุยกับใคร ทางไหน

<div class="fig">
<svg viewBox="0 0 1100 420" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:420px" role="img" aria-label="Eva Kit ต่อ broker.bentoedge.com ทาง TLS พอร์ต 8886 (กิจกรรม 3 และ 4) และต่อ Scene ทางพอร์ต TLS ซึ่งเท่ากับพอร์ต MQTT บวก 7000 ส่วน reTerminal ก่อนรุ่น 2.3.3 ต่อ Scene ทางพอร์ต MQTT ธรรมดาในวง LAN ปิด">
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

reTerminal ก่อน 2.3.3 ไม่มี TLS ใช้ MQTT ธรรมดาในวง LAN ปิดของ Scene · 2.3.3 ขึ้นไปต่อ TLS ได้หลังจับคู่ · เลขพอร์ตจริงดูที่ Scene แสดง

---

## งานรวม ขั้น 1: แชร์ Scene ในเครือข่ายของห้อง

<div class="play" style="grid-template-columns:1.4fr 1fr">
<div>
<div class="shot"><img src="img/course/s04-share.webp" alt="ซ้าย ป้ายเครื่องนี้เท่านั้น หน้าต่างแชร์และจับคู่ และหน้าต่างตั้งรหัสลับของเจ้าของ ขวา หน้าต่างแชร์ในเครือข่ายนี้เลยไหม และป้ายแชร์แล้ว เฉพาะที่จับคู่ กับ IP เครื่องนี้" style="max-height:440px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.7 ถังน้ำเล็ก เปิดแผงช่าง · ซ้าย ① ถึง ④ ขวา ⑤ ⑥ · IP ในภาพถูกปิดไว้ · เลขในภาพตรงกับขั้นทางขวา · ภาพจาก Scene รุ่นเก่า ชื่อปุ่มอาจต่างเล็กน้อย</div>
</div>
<div>
<ol class="steps">
<li><span>1.1 เปิดโปรแกรม <b>BENTO Scene</b> บนโน้ตบุ๊ก<br>1.2 กด <b>เปลี่ยนระบบ</b> › <b>ถังน้ำเล็ก</b><br>1.3 เปิดสวิตช์ <b>แผงช่าง</b><br>1.4 กดป้าย <b>เครื่องนี้เท่านั้น</b></span></li>
<li><span>หน้าต่าง <b>แชร์และจับคู่</b> กด <b>ตั้งรหัสลับแล้วแชร์ในเครือข่ายนี้</b></span></li>
<li><span>3.1 พิมพ์รหัสลับเอง 12 ตัวอักษรขึ้นไป ในช่อง <b>รหัสลับ</b><br>3.2 พิมพ์รหัสเดิมซ้ำในช่อง <b>พิมพ์ซ้ำ</b> (จำไว้เอง ห้ามจดลงไฟล์ที่ส่งงาน)</span></li>
<li><span>กด <b>ตั้งรหัสลับและล็อกเลย</b> ป้ายเปลี่ยนเป็น <b>เครื่องนี้เท่านั้น · ตั้งรหัสแล้ว</b></span></li>
<li><span>5.1 หน้าต่าง <b>แชร์ในเครือข่ายนี้เลยไหม</b> กด <b>แชร์ตอนนี้</b> (ไม่ใช่ <b>ไว้ทีหลัง</b>)<br>5.2 รอ Scene เริ่มโบรกเกอร์ใหม่</span></li>
<li><span>ดูป้ายต้องเป็น <b>แชร์แล้ว · เฉพาะที่จับคู่</b> และ <b>IP เครื่องนี้</b> บนแผงต่อบอร์ดต้องไม่ใช่ 127.0.0.1</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> กรอบบนแผงต่อบอร์ดไม่เป็นสีเหลืองแล้ว และขึ้น "แชร์แล้ว · เฉพาะที่จับคู่: เฉพาะอุปกรณ์ที่จับคู่แล้วต่อได้"</div>
</div>
</div>

---

## งานรวม ขั้น 2: เปิด TLS ก่อนจับคู่

<div class="play" style="grid-template-columns:1.4fr 1fr">
<div>
<div class="shot"><img src="img/course/s04-tls-on.webp" alt="บน ปุ่มตั้งค่ามุมขวาบน ล่าง หน้าตั้งค่า การเชื่อมต่อ ความปลอดภัย เลือก TLS ฝั่งโบรกเกอร์ ปุ่มบันทึกและเริ่มโบรกเกอร์ใหม่ และสถานะ TLS แถวตอนนี้ขึ้นเปิด TLS ฝั่งโบรกเกอร์" style="max-height:400px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.7 หลังกดบันทึก · บน: ปุ่มมุมขวาบนของหน้าต่าง · พอร์ตในภาพ (8883) เป็นของเครื่องที่ถ่าย ของคุณอาจต่างไป · เลขในภาพตรงกับขั้นทางขวา · ภาพจาก Scene รุ่นเก่า ชื่อปุ่มอาจต่างเล็กน้อย</div>
<div class="tip">ต้องใช้ Eva Kit 1.13.2 ขึ้นไปเมื่อจับคู่ตอนโหมด TLS ของโบรกเกอร์เปิด (Scene 0.6.7 ไม่รับรุ่นเก่ากว่า) · บอร์ดที่เคยจับคู่ตอน Scene เปิดโหมด TLS ด้วยเฟิร์มแวร์รุ่นเก่า ถอนสิทธิ์แล้วจับคู่ใหม่ · ขั้นจับคู่เองยังไม่เข้ารหัส จับคู่บนเครือข่ายของห้องที่ไว้ใจได้</div>
</div>
<div>
<ol class="steps">
<li><span>กด <b>ตั้งค่า</b> มุมขวาบน</span></li>
<li><span>2.1 กด <b>การเชื่อมต่อ</b> › <b>ความปลอดภัย</b><br>2.2 เลื่อนลงผ่านหลายหัวข้อ ถึง <b>โหมด TLS ของโบรกเกอร์</b></span></li>
<li><span>เลือก <b>TLS ฝั่งโบรกเกอร์</b></span></li>
<li><span>กด <b>บันทึกและเริ่มโบรกเกอร์ใหม่</b></span></li>
<li><span>ดูหัวข้อ <b>สถานะ TLS</b> แถว <b>ตอนนี้</b> ต้องขึ้น <b>เปิด TLS ฝั่งโบรกเกอร์</b><br>(แถว <b>พอร์ต MQTT ผ่าน TLS</b> คือพอร์ต MQTT บวก 7000 ต่างกันทุกเครื่อง ไม่ต้องพิมพ์ลงไฟล์)</span></li>
<li><span>กด ✕</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> แถว <b>ตอนนี้</b> ในหัวข้อ <b>สถานะ TLS</b> ขึ้น <b>เปิด TLS ฝั่งโบรกเกอร์</b> · ยังไม่ขึ้น: ยังไม่ได้กด <b>บันทึกและเริ่มโบรกเกอร์ใหม่</b> กดอีกครั้งแล้วดูแถวนี้อีกที</div>
</div>
</div>

---

## งานรวม ขั้น 3: จับคู่ Eva Kit (สร้างรหัส)

<div class="play" style="grid-template-columns:1fr 1.15fr">
<div>
<div class="shot"><img src="img/course/s04-pair.webp" alt="บน หน้าต่างแชร์และจับคู่ ปุ่มจับคู่บอร์ด ล่าง แบบฟอร์มจับคู่บอร์ด ช่องชื่อบอร์ด ชนิดอุปกรณ์ บทบาท และปุ่มสร้างรหัส" style="max-height:470px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.7 ที่แชร์แล้ว · บน: หน้าต่างแชร์และจับคู่ · ล่าง: จับคู่บอร์ด · เลขในภาพตรงกับขั้นทางขวา · ภาพจาก Scene รุ่นเก่า ชื่อปุ่มอาจต่างเล็กน้อย</div>
</div>
<div>
<ol class="steps">
<li><span>1.1 กดป้าย <b>แชร์แล้ว · เฉพาะที่จับคู่</b> หน้าต่าง <b>แชร์และจับคู่</b> ขึ้น<br>1.2 กด <b>จับคู่บอร์ด</b></span></li>
<li><span>ในช่อง <b>ชื่อบอร์ด</b> แก้ <code>dk-01</code> เป็น <code>eva-&lt;เลขโต๊ะ&gt;</code> (เช่น <code>eva-07</code>)</span></li>
<li><span>ดู <b>ชนิดอุปกรณ์</b> เป็น <b>บอร์ด BENTO</b> และ <b>บทบาท</b> เป็น <b>เซนเซอร์ (ส่งค่าอย่างเดียว)</b> (ค่าเริ่มต้นถูกแล้ว ไม่ต้องแก้)</span></li>
<li><span>กด <b>สร้างรหัส</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> แผ่นรหัสจับคู่บอร์ดขึ้นรหัสหนึ่งชุด (หน้าถัดไป) · ไม่มีปุ่ม <b>จับคู่บอร์ด</b>: ป้ายยังเป็น <b>เครื่องนี้เท่านั้น</b> กลับไปแชร์ Scene ในขั้น 1 ก่อน</div>
<div class="tip">ช่อง <b>เครือข่ายนี้เป็นของฉัน</b> ไม่ต้องติ๊ก Scene จะได้ถามให้กด <b>รับเข้า</b> ก่อน (หน้าถัดไป) · รหัสใช้ได้ครั้งเดียว ภายใน 10 นาที</div>
</div>
</div>

---

## งานรวม ขั้น 3 (ต่อ 1): ใส่รหัสที่ TERMINAL ของ IDE

<div class="play" style="grid-template-columns:1.3fr 1fr">
<div>
<div class="shot"><img src="img/course/s04-pair-join.webp" alt="ซ้าย แผ่นรหัสจับคู่บอร์ด กรอบเตือนเฟิร์มแวร์ รหัส ที่อยู่สำหรับบอร์ดบน Wi-Fi และปุ่มเสร็จ ขวา การ์ดบอร์ดขอเข้าร่วม ชื่ออุปกรณ์ eva-07 และปุ่มรับเข้า"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.7 ที่เปิด TLS แล้ว · ซ้าย: แผ่นรหัส (รหัส คิวอาร์ IP และลายนิ้วมือ CA ถูกปิดไว้) · ขวา: การ์ดจากบอร์ดทดสอบ (mock) ที่ส่งคำขอแทน Eva Kit จริง · ขั้น ② ทำที่ TERMINAL จึงไม่มีในภาพ · ภาพจาก Scene รุ่นเก่า ชื่อปุ่มอาจต่างเล็กน้อย</div>
</div>
<div>
<ol class="steps">
<li><span>แผ่นรหัสขึ้นรหัส และที่อยู่ <code>IP:พอร์ต</code> บนบรรทัด <b>… สำหรับบอร์ดบน Wi-Fi นี้</b></span></li>
<li><span>2.1 ใน BENTO IDE (กด <b>Connect</b> ต่อ Eva Kit อยู่) กดปุ่ม <b>Terminal</b><br>2.2 พิมพ์บรรทัดแรก <code>import mqtt</code> แล้วกด Enter<br>2.3 พิมพ์บรรทัดที่สอง โดยใส่รหัส IP และพอร์ตจากแผ่นรหัสแทนค่าในเครื่องหมายคำพูด แล้วกด Enter</span></li>
</ol>

```python
import mqtt
mqtt.pair("<รหัสจาก Scene>", "<IP จากแผ่นรหัส>", 8090, timeout_ms=120000)
```

<div class="tip">8090 เป็นตัวอย่าง ใช้พอร์ตบนแผ่นรหัส · เปิด TLS อยู่ แผ่นรหัสเตือนว่าเฟิร์มแวร์ก่อน Eva 1.13.2 ต้องอัปเดตก่อนจับคู่ · รหัสหมดอายุแล้วกด <b>สร้างรหัสใหม่</b></div>
</div>
</div>

---
## งานรวม ขั้น 3 (ต่อ 2): เช็กบอร์ดแล้วกดรับเข้า

<div class="play" style="grid-template-columns:1.3fr 1fr">
<div>
<div class="shot"><img src="img/course/s04-pair-join.webp" alt="ซ้าย แผ่นรหัสจับคู่บอร์ด กรอบเตือนเฟิร์มแวร์ รหัส ที่อยู่สำหรับบอร์ดบน Wi-Fi และปุ่มเสร็จ ขวา การ์ดบอร์ดขอเข้าร่วม ชื่ออุปกรณ์ eva-07 และปุ่มรับเข้า"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.7 ที่เปิด TLS แล้ว · ซ้าย: แผ่นรหัส (รหัส คิวอาร์ IP และลายนิ้วมือ CA ถูกปิดไว้) · ขวา: การ์ดจากบอร์ดทดสอบ (mock) ที่ส่งคำขอแทน Eva Kit จริง · ขั้น ② ทำที่ TERMINAL จึงไม่มีในภาพ · ภาพจาก Scene รุ่นเก่า ชื่อปุ่มอาจต่างเล็กน้อย</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 2">
<li><span>3.1 การ์ด <b>บอร์ดขอเข้าร่วม</b> ขึ้น ตรวจ <b>ชื่ออุปกรณ์</b> และ <b>ที่อยู่ IP</b> ว่าเป็นบอร์ดของเรา<br>3.2 กด <b>รับเข้า</b></span></li>
<li><span>เมื่อการ์ดปิด (แผ่นรหัสยังเปิดอยู่) กด <b>เสร็จ</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> การ์ด <b>บอร์ดขอเข้าร่วม</b> ขึ้นหลังพิมพ์สองบรรทัดที่ TERMINAL · การ์ดไม่ขึ้น: รหัสหมดอายุ (10 นาที) หรือเกินเวลารอ กด <b>สร้างรหัสใหม่</b> แล้วพิมพ์ใหม่</div>
</div>
</div>

---

## งานรวม ขั้น 4 (เปิดไฟล์): คัดลอกไฟล์ของคอร์สจาก GitHub ไปวางใน BENTO IDE

<div class="play">
<div>
<div class="shot"><img src="img/course/s04-copy-raw.webp" alt="บน หน้าไฟล์ s05_scene_tls_publish.py บน GitHub ไอคอน Copy raw file ข้างปุ่ม Raw ล่าง BENTO IDE แท็บ Python และบรรทัด 1 หลังวาง" style="max-height:420px"></div>
<div class="credit">ภาพจาก GitHub และ BENTO IDE ใน Chrome · เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<ol class="steps">
<li><span>1.1 เปิดลิงก์ <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s05-mqtt-mqtts/examples/s05_scene_tls_publish.py" target="_blank"><code>s05_scene_tls_publish.py</code></a><br>1.2 กดไอคอน <b>Copy raw file</b> ข้างปุ่ม <b>Raw</b> มุมขวาบนของกรอบโค้ด</span></li>
<li><span>ใน BENTO IDE กดแท็บ <b>Python</b> (ป้าย MICROPYTHON ขึ้น Editable)</span></li>
<li><span>3.1 คลิกในตัวแก้โค้ด<br>3.2 กด Ctrl+A (Mac ⌘A) เลือกทั้งไฟล์<br>3.3 กด Ctrl+V (Mac ⌘V) วางทับ</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> บรรทัด 1 ขึ้น <code># s05_scene_tls_publish.py</code> ไฟล์ยาว 169 บรรทัด และบรรทัด 37 คือ <code>SCENE_IP = ""</code> (หน้าถัดไปวาง IP ที่บรรทัดนี้)</div>
<div class="tip">ไฟล์นี้เป็นของคอร์ส ไม่มีใน Examples · วางโดยไม่กด Ctrl+A ก่อน โค้ดเก่าจะค้างปนอยู่ในไฟล์</div>
</div>
</div>

---

## งานรวม ขั้น 4–6: ส่งจริงผ่านพอร์ต TLS

<div class="play" style="grid-template-columns:.62fr 1.38fr">
<div>
<div class="shot"><img src="img/guide/tls_boards.webp" alt="แผงต่อบอร์ดของ Scene มีป้าย TLS ข้างชื่อการเชื่อมต่อ" style="max-height:430px"></div>
<div class="credit">ภาพจาก BENTO Scene · ป้าย TLS ข้างชื่อแปลว่าเข้ารหัสแล้ว · ในภาพคือบอร์ดทดสอบ tls-watch บน Scene ที่ยังไม่แชร์ ของคุณจะเป็น eva-&lt;เลขโต๊ะ&gt;</div>
</div>
<div>

```python
# sessions/s05-mqtt-mqtts/examples/s05_scene_tls_publish.py
SCENE_IP = ""          # บรรทัด 37: IP โน้ตบุ๊กที่เปิด Scene (ว่าง = SIM)
PREFIX = "tiny/"       # บรรทัด 39: ถังน้ำเล็ก ไม่ต้องแก้
DESK = "00"            # บรรทัด 40: เลขโต๊ะ 2 หลัก
TOPIC = PREFIX + "dev/" + DEVICE + "/telemetry"  # พื้นที่ของบอร์ดเอง
if not (hasattr(mqtt, "paired") and mqtt.paired()):  # ①
    show_link("LOST")
ok = mqtt.connect(tls=True)   # ② ที่อยู่ พอร์ต CA จากที่จับคู่ · อยู่ใน try
mqtt.publish(TOPIC, payload)                         # ③ ทุก 5 วินาที
```

<ol class="steps" style="counter-reset:st 3">
<li><span>4.1 ที่ Scene แผง <b>ต่อบอร์ด</b> กด <b>▸ วิธีต่อบอร์ดใหม่</b> (ถ้ายังพับอยู่)<br>4.2 กดไอคอนคัดลอกข้าง <b>IP</b><br>4.3 ใน IDE (แท็บ <b>Python</b> ที่วางไฟล์ไว้แล้ว) บรรทัด 37 วาง IP ระหว่าง <code>""</code><br>4.4 บรรทัด 40 แก้ <code>DESK</code> เป็นเลขโต๊ะ<br>4.5 กด <b>Program to Device</b> (ถ้าบอร์ดมีโปรแกรม C อยู่ จะถาม Replace และไฟล์โปรเจกต์นั้นถูกลบ)</span></li>
<li><span>ตอบสามข้อลงใบงาน (หน้าถัดไป)</span></li>
<li><span>reTerminal ก่อน 2.3.3: จบแล้วตั้ง <b>โหมด TLS ของโบรกเกอร์</b> กลับเป็น <b>ปิด</b> แล้วกด <b>บันทึกและเริ่มโบรกเกอร์ใหม่</b> (2.3.3 ขึ้นไปเปิดค้างได้)</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> (ถ้าบอร์ดพร้อม) จอ Eva Kit ขึ้น <b>LIVE</b> พอร์ต TLS และเลขส่งสำเร็จเดินขึ้นอย่างน้อย 5 ครั้ง แผงข้อความ MQTT ของ Scene เห็น <code>tiny/dev/eva-&lt;เลขโต๊ะ&gt;/telemetry</code> แผงต่อบอร์ดมีป้าย <b>TLS</b> ข้างชื่อ และถ้าส่งนอกพื้นที่ <code>dev/&lt;ชื่อบอร์ด&gt;/</code> Scene ตัดทันที ถ้าจอยังไม่ขึ้น LIVE: รอ 5 ถึง 10 วินาทีให้ส่งรอบแรก ถ้ายังไม่ขึ้นตรวจ IP ที่บรรทัด 37 และว่าแผ่นรหัสจับคู่สำเร็จแล้ว<br><b>ไม่มีบอร์ด:</b> ขั้น 1–3 ทำที่ Scene ได้เลย ขั้น 4–6 โค้ชสาธิตบนโปรเจกเตอร์ แล้วตอบสามข้อจากหน้า "ท่อสองแบบ" กับ "ของจริง: คำสั่งเดียวกัน ดักได้จากสองพอร์ต"</div>

</div>
</div>

---

## งานรวม ขั้น 5: ตอบสามข้อ

<div class="cols">
<div class="c55">
<div class="shot"><img src="img/guide/tls_term_watch.svg" alt="mosquitto_sub กับ ca.pem อ่านข้อความผ่านพอร์ต TLS ได้" style="background:#fff;max-height:300px"></div>
<div class="shot"><img src="img/guide/tls_term_noca.svg" alt="mosquitto_sub ที่ไม่ใช้ ca.pem ต่อไม่ได้" style="background:#fff;max-height:80px"></div>
<div class="credit">ภาพประกอบข้อ (ก) ไม่ต้องทำตาม · คู่มือ BENTO Scene ตอนที่ 10 · บน: มี CA ของ Scene อ่านได้ทุกบรรทัด · ล่าง: ไม่มี CA ตรวจตัวจริงไม่ผ่าน ต่อไม่ได้</div>
</div>
<div>

<div class="boss">

**(ก)** MQTT กับ MQTTs ต่างกันอย่างไร 3 ข้อ (พอร์ต การเข้ารหัส การตรวจว่าคุยกับปลายทางตัวจริง)
**(ข)** MQTTs **กันไม่ได้** อะไร (ค่าที่วัดผิดตั้งแต่ต้น ก็ยังผิดเหมือนเดิมเมื่อไปถึงปลายทาง)
**(ค)** reTerminal รุ่นก่อน 2.3.3 กับรุ่น 2.3.3 ขึ้นไป ต่อ Scene ต่างกันอย่างไรเรื่อง TLS

</div>

<div class="think">

**ถ้าบอร์ดยังต่อ TLS ไม่ได้:** จดข้อความบนจอ Eva Kit และที่ TERMINAL แล้วเรียกโค้ช · จอขึ้น "จับคู่ตอน TLS ปิด" แปลว่าจับคู่ก่อนเปิด TLS ต้องถอนสิทธิ์แล้วจับคู่ใหม่

</div>

</div>
</div>

---

## ความสามารถเพิ่มเติม (ไม่บังคับ) ทำเพิ่มถ้าเสร็จเร็ว

<div class="cols">
<div>
<div class="shot"><img src="img/ex/aiot-s12-03-reconnect-backoff.webp" alt="จอหลุดแล้วต่อใหม่แบบเว้นระยะ พร้อมกราฟระยะรอ" style="max-height:290px"></div>
<div class="quest"><b class="lv">เพิ่มเติม A</b> ต่อใหม่แบบเว้นระยะเมื่อสายหลุด · <a href="https://ide.bentoedge.com/?example=aiot-s12-03-reconnect-backoff" target="_blank"><code>aiot-s12-03-reconnect-backoff</code></a> → <b>Open in Python</b> · บรรทัด 22–23 เป็น Hotspot มือถือ · 26 <code>USERNAME</code> · 27 <code>PASSWORD</code> → <b>Program to Device</b> · ขึ้น online แล้วปิด Hotspot ราว 30 วินาทีจึงเปิดใหม่ · แก้บรรทัด 23, 27 กลับเป็นตัวยึด<br><b>ผ่านเมื่อ:</b> จอแสดงระยะรอ 2000 → 4000 → 8000 ms และกลับเป็นค่าเริ่มต้นทันทีที่ต่อได้</div>
<div class="credit">ภาพจาก BENTO Emulator</div>
</div>
<div>
<div class="quest"><b class="lv">เพิ่มเติม B</b> ส่งค่าจากอุปกรณ์ภาคสนามคาบ 3 · วาง <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s03-eva-sense/examples/s03_field_watch.py" target="_blank"><code>s03_field_watch.py</code></a> ทั้งไฟล์ (ปุ่มคัดลอกข้าง <b>Raw</b>) · บรรทัด 21 <code>DEVICE_ID = "eva-&lt;เลขโต๊ะ&gt;"</code> · เติม <code>import mqtt</code> กับบรรทัด <code>mqtt.connect(...)</code> ใต้บรรทัด 18 · บรรทัด 172 เปลี่ยน <code>print(report_line(...))</code> เป็น <code>mqtt.publish("bento/&lt;ชื่อผู้ใช้&gt;/eva-&lt;เลขโต๊ะ&gt;/telemetry", report_line(...))</code> และให้ <code>mqtt.connect(...)</code> เป็น <code>broker.bentoedge.com</code> <code>port=8886</code> <code>tls=True</code> พร้อมบัญชีจาก <code>/me</code> (ขั้นละเอียดในใบงาน)<br><b>ผ่านเมื่อ:</b> ตัวรับบนโน้ตบุ๊กเห็นข้อความทุก 3 วินาที และ <code>state</code> เปลี่ยนตามเสียง</div>
</div>
</div>

---

## Design Thinking ขั้น 2: Define

<div class="dt">

**ใบงาน:** `design-thinking/dt-2-define_th.md` · จาก empathy map คาบ 4 เลือก **ผู้ใช้หนึ่งคน** กับ **ช่วงเวลาที่รู้ช้าหนึ่งช่วง**

</div>

<div class="cols">
<div>

**Point of View (1 ประโยค)**
> [ผู้ใช้] ต้องการ [สิ่งที่ต้องการ เขียนเป็นกริยา] เพราะ [สิ่งที่ได้ยินจากเขาเอง]

ตัวอย่าง: "คนเลี้ยงปลาที่ต้องตื่นมาดูบ่อตอนดึก ต้องการรู้ว่าออกซิเจนเริ่มตกก่อนปลาลอยหัว เพราะครั้งล่าสุดรู้ตอนเช้าก็สายไปแล้ว"

</div>
<div>

**How Might We (3 ข้อ)** ขึ้นต้นด้วย "เราจะ...ได้อย่างไร"
- วงกลม 1 ข้อที่จะพาไปคาบ 8 (Ideate)
- เขียนว่าข้อความ MQTT ตัวแรกของระบบนี้จะเป็น **topic** อะไร **payload** อะไร

<div class="warn">หลังคำว่า ต้องการ ให้เขียนเป็นกริยา ไม่ใช่ "อยากได้แอป" และห้ามใส่ชื่อจริงของคนที่สัมภาษณ์ ใช้ตำแหน่งงานแทน</div>

</div>
</div>

---

## แยกค่าจริงจาก Eva ออกจากค่าจำลองของ Scene (ผสมจริง + จำลอง ขั้น A)

<div class="quest"><b class="lv">ผสมจริง + จำลอง</b> แยกแถวที่ Eva ส่งจริงออกจากแถวที่ Scene จำลอง<br><b>ทำ:</b> ตอนงานรวมส่งค่าเข้า Scene แล้ว เปิดแผงข้อความ MQTT ฝั่งขวา <b>ที่เน้นดู</b> กด <b>+ ที่มา</b> พิมพ์ <code>บอร์ด</code> กด Enter แล้วลบชิปนั้น ทำซ้ำด้วย <code>scene</code><br><b>ผ่านเมื่อ:</b> บอกได้ว่าแถวไหนค่าจริงจาก Eva และแถวไหน Scene จำลอง</div>

<div class="tip">ป้าย <b>จริง</b> / <b>จำลอง</b> และคอลัมน์ <b>ที่มา</b> บอกว่าค่ามาจากไหน ขั้นเต็มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/HYBRID_th.md" target="_blank">ผสมจริง + จำลอง</a> ขั้น D (แทน gateway หรือ PLC) จะมาทีหลัง</div>

---

## ใช้โบรกเกอร์ห้องเรียน broker.bentoedge.com

<div class="quest"><b class="lv">โบรกเกอร์ห้องเรียน</b> ส่งและรับข้อความบน broker ที่มีรหัสผ่านและพื้นที่ของตัวเอง (ต่างจาก broker สาธารณะที่ใครก็อ่านได้) ทำก่อนกิจกรรม 3 เพื่อรู้ว่าบัญชีใช้ได้<br><b>ทำ:</b> เตรียมชื่อผู้ใช้จาก <code>/me</code> กับรหัสผ่านบนบัตรก่อน แล้วเปิด MQTT Explorer ต่อ <code>broker.bentoedge.com</code> พอร์ต <code>8886</code> เปิด Encryption (tls) และตรวจใบรับรอง ชื่อผู้ใช้ <code>&lt;ชื่อผู้ใช้&gt;</code> รหัสผ่าน <code>&lt;รหัสผ่านของฉัน&gt;</code> subscribe <code>bento/&lt;ชื่อผู้ใช้&gt;/#</code> และ <code>class/&lt;รหัสรุ่น&gt;/#</code> แล้วส่งข้อความไป <code>bento/&lt;ชื่อผู้ใช้&gt;/test</code> จากนั้นส่งไป <code>class/&lt;รหัสรุ่น&gt;/x</code> (ไม่มาเพราะ ACL ทิ้งเงียบ) เทียบกับ <code>class/&lt;รหัสรุ่น&gt;/&lt;ชื่อผู้ใช้&gt;/x</code> (มา) กิจกรรม 3 และ 4 ใช้ broker และบัญชีเดียวกันนี้<br><b>ควรเห็น</b> สองข้อความแรกขึ้นในตัวรับ ข้อความที่ส่งไป <code>class/&lt;รหัสรุ่น&gt;/x</code> ไม่ขึ้นเลย และไม่มีข้อผิดพลาด<br><b>ผ่านเมื่อ:</b> เห็นข้อความของตัวเองใน <code>bento/&lt;ชื่อผู้ใช้&gt;/test</code> และ <code>class/&lt;รหัสรุ่น&gt;/&lt;ชื่อผู้ใช้&gt;/x</code> แต่ไม่เห็น <code>class/&lt;รหัสรุ่น&gt;/x</code> และอธิบายได้ว่าเพราะอะไร</div>

<div class="tip">ทางหลักคือ TLS พอร์ต <code>8886</code> (ใบรับรองสาธารณะ ไม่ต้องติดตั้งไฟล์) Eva Kit ต้องเฟิร์มแวร์ 1.13.4 ขึ้นไป และต่อได้เฉพาะ <code>broker.bentoedge.com</code> เฟิร์มแวร์เก่ากว่านั้นและ reTerminal ใช้ทางสำรองพอร์ต <code>1884</code> (ไม่เข้ารหัส ใช้เฉพาะรหัสห้องเรียน) ถ้า MQTT Explorer ต่อไม่ได้ ใช้ <code>mosquitto_sub</code> กับ <code>mosquitto_pub</code> แทน หน้าเว็บใช้ <code>wss</code> <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/CLASS_BROKER_th.md" target="_blank">ค่าที่ต้องใช้ topic และเมื่อต่อไม่ได้</a></div>

---

## วาดต้นไม้ topic ของหน้างานฉัน (สนามของฉัน)

<div class="quest"><b class="lv">หน้างานของกลุ่ม</b> อ่านได้ว่าข้อมูลของหน้างานวิ่งผ่าน topic ไหน และบอร์ดรายงานภารกิจไปที่ไหน<br><b>ทำ:</b> ทำขั้น 2 แล้วกดหยุดแผงข้อความ MQTT จด topic ของระบบกลุ่ม วาดเป็นต้นไม้ ชี้ว่า <code>on_&lt;id ของภารกิจ&gt;()</code> ใช้ค่าจาก topic ไหน และบอร์ดส่งผลไปที่ <code>&lt;คำนำหน้า&gt;gateway/status</code><br><b>ผ่านเมื่อ:</b> ภาพต้นไม้ topic ที่วงจุดที่ภารกิจใช้ และภาพแท็บภารกิจ</div>

<div class="tip">สี่ขั้นทุกคาบ: ① ทายจากการ์ดภารกิจ ② คลิก <code>on_&lt;id&gt;()</code> ในแผง OUTLINE แล้วรันบน Emulator ที่ต่อ Scene ③ แก้ให้เป็นของฉัน ④ ให้ภารกิจตัดสิน ตารางกลุ่มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/MY_SCENE_th.md" target="_blank">สนามของฉัน</a></div>

<div class="shot"><img src="img/course/myscene-mqtt.webp" alt="แผงข้อความ MQTT ของส่วนเครื่องจักรโรงงานที่กดหยุดแล้ว เลข 1 คอลัมน์หัวข้อ เลข 2 ปุ่มหยุด" style="max-height:210px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 ① คอลัมน์หัวข้อ (หัวข้อยาวถูกตัดท้าย คลิกแถวเพื่อดูเต็ม) ② ปุ่มหยุดรายการ · ภาพจาก Scene รุ่นเก่า ชื่อปุ่มอาจต่างเล็กน้อย</div>

---

<!-- clip:begin -->
## คลิปประจำสัปดาห์ที่ 5: คลิปความรู้

<div class="clip"><b>โค้ชสุ่มให้คุณ 1 หัวข้อจากการ์ดข้างล่าง</b> ทำคลิป ยาวไม่เกิน 2:00 นาที · แนะนำแนวตั้ง 9:16 (แนวนอนก็ได้) อธิบายให้เพื่อนเข้าใจ แล้วส่งที่ space.bentoedge.com ส่งก่อนคาบ 6 หัวข้อหนึ่งมีคนได้ 3–4 คนรวมคุณ จึงต้องยกตัวอย่างจากหน้างานของตัวเอง คลิปจะได้ไม่ซ้ำกัน</div>

<div class="cards clipcards anim-in">
<div class="card" style="background:#124e78"><b>a1 ตั้งชื่อ topic และ payload JSON</b>broker ส่งต่อตามชื่อ topic อย่างไร ชื่อแบบ ราก/อุปกรณ์/ชนิด ช่วยอะไร และทำไม payload ควรเล็ก คงที่ มีหน่วย และมีชื่ออุปกรณ์<span class="where">อ่านที่ สไลด์ "broker ส่งต่อตามชื่อ topic" และ "JSON: topic บอกว่าเรื่องอะไร", <code>aiot-s10-01-topic-design</code> และ <code>aiot-s10-02-payload-shape</code></span></div>
<div class="card" style="background:#6a1b9a"><b>a2 publish, subscribe และ retained</b>ผู้รับได้ข้อความเมื่อไร ทำไมคนที่ subscribe ทีหลังไม่เห็นข้อความเก่า และทำไม retained ใช้กับสถานะได้ แต่ห้ามใช้กับคำสั่ง<span class="where">อ่านที่ สไลด์ "publish ส่งเข้า topic" และพื้นฐานที่ 2 ในใบงานคาบ 1</span></div>
<div class="card" style="background:#00695c"><b>a3 ส่งแล้วไม่ได้แปลว่าถึง</b>ทำไม publish() คืน True แต่ข้อความอาจไม่ถึง QoS 0 สัญญาอะไรกับเรา และทำไมคำสั่งต้องรอคำตอบกลับก่อนเชื่อว่าสำเร็จ<span class="where">อ่านที่ สไลด์ "คำสั่งที่ไม่มีคำตอบ คือคำสั่งที่ยังไม่สำเร็จ" และ <code>aiot-s10-06-sent-is-not-delivered</code></span></div>
<div class="card" style="background:#bf360c"><b>a4 MQTT ซองเปิด กับ MQTTs ท่อปิดผนึก</b>TLS กันอะไรได้และกันอะไรไม่ได้ และ reTerminal ก่อนกับหลังรุ่น 2.3.3 ต่างกันอย่างไรเรื่อง TLS<span class="where">อ่านที่ สไลด์ "ท่อสองแบบ" กับ "แผนที่พอร์ตของวันนี้" และงานรวมในใบงาน</span></div>
</div>

<div class="tip"><b>เล่า 3 เรื่อง</b> ① มันคืออะไร ② มีประโยชน์อย่างไร ③ เทคนิคง่าย ๆ ที่ช่วยให้เข้าใจ เช่น เปรียบเทียบกับของใกล้ตัว<br>ห้ามมีรหัส Wi-Fi รหัสผ่าน หรือข้อมูลส่วนตัวของคนอื่น <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/clips/README_th.md" target="_blank">อ่านกติกาเต็ม</a></div>

---

<!-- clip:end -->

<!-- video:Ct5s4gXefn4 -->
## การบ้าน ดูวิดีโอ: MQTT Retained messages | MQTT Essentials Part 9

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/Ct5s4gXefn4" title="MQTT Retained messages | MQTT Essentials Part 9" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>MQTT Retained messages | MQTT Essentials Part 9</b><br>ช่อง HiveMQ · ราว 5 นาที<br><a href="https://www.youtube.com/watch?v=Ct5s4gXefn4" target="_blank" rel="noopener">youtube.com/watch?v=Ct5s4gXefn4</a></p>
<p><b>ดูอะไร:</b> สังเกตว่าผู้รับที่เพิ่งต่อเข้ามา ได้ค่าล่าสุดทันทีโดยไม่ต้องรอรอบถัดไป</p>
<p><b>ดูแล้วตอบ:</b> หัวข้อไหนในระบบเราควรตั้ง retain และหัวข้อไหนไม่ควร</p>
</div>
</div>

---

<!-- /video:Ct5s4gXefn4 -->

<!-- video:hvhtJORsE5Y -->
## การบ้าน ดูวิดีโอ: MQTT QoS - Quality of Service | MQTT Essentials Part 7

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/hvhtJORsE5Y" title="MQTT QoS - Quality of Service | MQTT Essentials Part 7" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>MQTT QoS - Quality of Service | MQTT Essentials Part 7</b><br>ช่อง HiveMQ · ราว 6 นาที<br><a href="https://www.youtube.com/watch?v=hvhtJORsE5Y" target="_blank" rel="noopener">youtube.com/watch?v=hvhtJORsE5Y</a></p>
<p><b>ดูอะไร:</b> ดูความต่างของ QoS 0, 1, 2 ว่าแต่ละระดับรับประกันอะไร และแลกกับอะไร</p>
<p><b>ดูแล้วตอบ:</b> ข้อความสั่งหยุดปั๊มควรใช้ QoS ระดับไหน และข้อความค่าอุณหภูมิทุกวินาทีควรใช้ระดับไหน</p>
</div>
</div>

---

<!-- /video:hvhtJORsE5Y -->

<!-- video:j9QmMEWmcfo -->
## การบ้าน ดูวิดีโอ: SSL, TLS, HTTPS Explained

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/j9QmMEWmcfo" title="SSL, TLS, HTTPS Explained" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>SSL, TLS, HTTPS Explained</b><br>ช่อง ByteByteGo · ราว 6 นาที<br><a href="https://www.youtube.com/watch?v=j9QmMEWmcfo" target="_blank" rel="noopener">youtube.com/watch?v=j9QmMEWmcfo</a></p>
<p><b>ดูอะไร:</b> ดูขั้นตอนที่ใบรับรองและ CA ช่วยยืนยันว่าเราคุยกับเซิร์ฟเวอร์ตัวจริง</p>
<p><b>ดูแล้วตอบ:</b> ตอนบอร์ดต่อ MQTTs กับ broker บอร์ดเช็กอะไรก่อนจะเชื่อว่าเป็น broker ตัวจริง</p>
</div>
</div>

---

<!-- /video:j9QmMEWmcfo -->

## สรุปท้ายคาบ (5 นาที)

<div class="cols">
<div>

```
s05 | กิจกรรม _ | มั่นใจ _/5 | ติด: ___ | ต่อไป: ___
```

**กฎหนึ่งบรรทัดของวันนี้**

<ul class="anim-in">
<li>ป้ายขึ้น <b>ก่อน</b> บรรทัดที่บล็อก</li>
<li>topic: <b>ราก / อุปกรณ์ / ชนิด</b> · wildcard เฉพาะ subscribe</li>
<li><b>นับของที่กลับมา</b> ไม่ใช่ True ของตัวเอง</li>
<li>ส่งเมื่อเปลี่ยน แต่ <b>ส่งว่ายังอยู่</b> ด้วย</li>
<li>ความลับ <b>อยู่บนบอร์ด</b> ไม่อยู่ในไฟล์หรือคลิป</li>
<li>MQTTs วันนี้ใช้บน <b>Eva Kit</b> · reTerminal 2.3.3 ขึ้นไปต่อ TLS ได้หลังจับคู่ (คาบ 9)</li>
</ul>

</div>
<div class="c40">

<div class="goal">

**ก่อนคาบ 6**
- ส่งคลิปสัปดาห์ที่ 5 ที่ space.bentoedge.com
- Point of View + HMW ใน `dt-2-define_th.md`
- เปิด reTerminal ให้ต่อ Wi-Fi ห้องไว้

</div>

</div>
</div>

---

<!-- _class: sec -->

# เจอกันคาบ 6

<div class="lead">คาบหน้า: ทำจอหน้างานบน reTerminal ด้วย HMI Studio ตามแนว Smart HMI แล้ว Eva Kit จะส่งค่าให้จอนี้อย่างไร</div>
