---
marp: true
theme: default
paginate: true
transition: fade
header: "[หน้าหลักคอร์ส](../index.html#s02)"
title: "คาบที่ 2 เปิดสนาม: Embedded Systems Integration"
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

![bg right:42% contain](img/ex/hmi-elder-care-scene-basic.webp)

# คาบ 02 เปิดสนาม

## บอร์ดสองตัวของเรา กับหน้างานจริงหนึ่งที่

> **สี่ชิ้นของทุกระบบ:** หน้างาน · จอหน้างาน · ภาคสนาม · ผู้จัดการ

Embedded Systems Integration · คาบ 2 / 15

---

## ดูย้อน: คาบ 1 เราทำอะไรไว้

<div class="trio anim-in">
<figure><img src="img/course/s00-ide-live.webp" alt="BENTO IDE รัน tiny-tank ใน Emulator ขึ้น LIVE"><figcaption style="font-size:.74em"><b>① วงจร</b> ถังน้ำใน Scene ต่อกับโปรแกรมใน Emulator ขึ้น LIVE</figcaption></figure>
<figure><img src="img/course/s00-mission.webp" alt="แท็บภารกิจของ Scene ตรวจปั๊ม"><figcaption style="font-size:.74em"><b>② ปั๊มสั่งเอง</b> เติม auto() ให้บอร์ดเปิดปั๊มที่ 20 ปิดที่ 80 แล้วให้ Scene ตรวจ</figcaption></figure>
<figure><img src="img/course/s00-auto-eva.webp" alt="จอ Eva Kit ถังน้ำ ป้าย SIM"><figcaption style="font-size:.74em"><b>③ บนบอร์ด</b> โปรแกรมเดียวกันขึ้นจอ Eva Kit ป้ายยังเป็น SIM</figcaption></figure>
</div>

<p style="font-size:1.1em;font-weight:600;margin:.4em 0">วันนี้เอา <b>เซนเซอร์จริงของ Eva</b> มาขับหน้าจอ แล้วเจอ <b>กฎสูง-ต่ำเดียวกับถังน้ำของคาบ 1</b> ในบ่อปลา</p>

<div class="see"><b>ควรเห็น</b> ไฟล์ถังน้ำของคาบ 1 ยังอยู่ในเครื่องเรา เปิดไว้ก่อนเริ่มกิจกรรม 2 ไม่มีไฟล์ ถามโค้ชขอไฟล์เฉลยของคาบ 1</div>

---

## วันนี้เราจะได้อะไร

<div class="trio anim-in">
<figure><img src="img/ex/aiot-lvgl-sec3-eva-ex02-arc-gauge.webp" alt="จอ Eva Kit หน้าปัดวงโค้งตามลูกบิด"><figcaption style="font-size:.74em"><b>กิจกรรม 1</b> ลูกบิดและแถบสัมผัสของ Eva ขับตัวเลขบนจอ</figcaption></figure>
<figure><img src="img/ex/hmi-farm-fish-pond.webp" alt="จอบ่อปลา ออกซิเจนในน้ำ เครื่องตีน้ำ"><figcaption style="font-size:.74em"><b>กิจกรรม 2</b> บ่อปลา กฎสูง-ต่ำเดียวกับถังน้ำของคาบ 1</figcaption></figure>
<figure><img src="img/course/myscene-card.webp" alt="แท็บภารกิจของ BENTO Scene"><figcaption style="font-size:.74em"><b>กิจกรรม 4</b> ภารกิจของ Scene หลังพักเที่ยง</figcaption></figure>
</div>

<div class="timeline">
<div style="flex:15;background:#546e7a"><b>0:00</b>คลิปคาบ 1</div>
<div style="flex:30;background:#1e88e5"><b>0:15</b>แกะกล่อง<br>เตรียมสนาม</div>
<div style="flex:15;background:#8e24aa"><b>0:45</b>โค้ช<br>สาธิต</div>
<div style="flex:60;background:#2e7d32"><b>1:00</b>ลงมือ<br>กิจกรรม 1 → 3</div>
<div style="flex:10;background:#ff9f1c"><b>2:00</b>พัก</div>
<div style="flex:30;background:#c62828"><b>2:10</b>ภารกิจ Scene<br>+ งานรวม</div>
<div style="flex:10;background:#f9a825"><b>2:40</b>DT</div>
<div style="flex:10;background:#37474f"><b>2:50</b>สรุปท้ายคาบ</div>
</div>

<div class="tip">ถ้าใช้เครื่องมือ AI ช่วยเขียน: ก่อนส่ง ชี้ให้เพื่อนดูได้ว่าสี่หน้าที่ วัด ตัดสิน สั่ง โชว์ อยู่ตรงไหนในไฟล์ · ติดแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย</div>

<div class="credit">ภาพจาก BENTO Emulator · ใบงาน sessions/s02-kickoff/README.md</div>

---

## ดูภารกิจของวันนี้ 4 ข้อ

<p style="font-size:1.05em;font-weight:600;margin:.3em 0">เรื่องเดียวของวันนี้: <b>เซนเซอร์จริงของ Eva ขับหน้าจอ</b> แล้วเจอ <b>กฎสูง-ต่ำเดียวกับถังน้ำของคาบ 1</b> และภารกิจของ Scene ตรวจว่าทำถูกไหม</p>

| | ทำอะไร (เครื่องมือ) | เห็นอะไรเมื่อเสร็จ | ใช้ได้จริงตรงไหน |
|---|---|---|---|
| <img src="img/ex/aiot-lvgl-sec3-eva-ex02-arc-gauge.webp" alt="หน้าปัดตามลูกบิด" style="height:44px;filter:none"> | **1 ลูกบิดและแถบสัมผัสของ Eva ขับตัวเลขบนจอ** (ส่งลงบอร์ดด้วย BENTO IDE) 25 นาที | หมุนหรือแตะ ตัวเลขและหน้าปัดบนจอเปลี่ยนตาม | ปุ่มหมุนและแถบสัมผัสบนเครื่องใช้ไฟฟ้า |
| <img src="img/ex/hmi-farm-fish-pond.webp" alt="จอบ่อปลา" style="height:44px;filter:none"> | **2 บ่อปลา: ลูกบิดแทนหัววัดออกซิเจน กฎสูง-ต่ำเดียวกับถังน้ำ** (Emulator หรือบอร์ด) 20 นาที | ออกซิเจนต่ำ เครื่องตีน้ำเปิด สูงพอ เครื่องตีน้ำปิด | ฟาร์มปลาตอนตีสาม ออกซิเจนในบ่อตก |
| <img src="img/course/rt_board_hmi-elder-care-scene-basic.webp" alt="จอบ้านพักผู้สูงอายุบน reTerminal" style="height:44px;filter:none"> | **3 จับคู่ reTerminal แล้วส่งโปรแกรมลงจอ: BENTO IDE ตัวเดิม เปลี่ยนแค่การ์ดบอร์ด** 15 นาที | จอ reTerminal ขึ้นจอบ้านพักผู้สูงอายุ มีป้าย SIM | จอหน้างานที่คนดูแลมองเห็นตลอด |
| <img src="img/course/myscene-card.webp" alt="แท็บภารกิจของ Scene" style="height:44px;filter:none"> | **4 ภารกิจของ Scene (หลังพัก 2:10)** อ่านการ์ดภารกิจและแยกผลสามแบบ | ผ่าน ไม่ผ่าน หรือ ยังตัดสินไม่ได้ และรู้ว่าตัวเลขมาจากจริงหรือจำลอง | โจทย์ที่หน้างานจำลองตั้งให้บอร์ดตอบ เช่น แรงดันสูงต้องเตือน |

<div class="credit">ภาพจาก BENTO Emulator และ BENTO Scene · ทำตามลำดับ 1 → 4 ติดข้อไหนเรียกโค้ช</div>

<div class="tip">reTerminal วันนี้จับคู่และส่งหนึ่งตัวอย่าง คาบ 6 ทำเต็มชุด · หน้างานทั้ง 8 แถวรันจริงคาบ 9–10</div>

---

## ทำไมต้องสนใจ: ตีสามที่บ่อปลา

<div class="fig">
<svg viewBox="0 0 1000 250" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:310px" role="img" aria-label="ออกซิเจนในบ่อปลาตกลงตอนดึกจนต่ำกว่าเกณฑ์ ไม่มีใครรู้จนเช้า">
<rect x="600" y="128" width="360" height="72" fill="#ffebee"/>
<line x1="60" y1="128" x2="960" y2="128" stroke="#c62828" stroke-width="2" stroke-dasharray="8 6"/>
<text x="70" y="120" font-size="15" fill="#c62828">เกณฑ์ที่ปลาเริ่มทรมาน</text>
<polyline points="60,52 150,56 240,64 330,76 420,92 510,110 600,128 690,150 780,168 870,175 960,178" fill="none" stroke="#1e88e5" stroke-width="5"/>
<text x="70" y="40" font-size="16" fill="#546e7a">ออกซิเจนละลายในน้ำ</text>
<line x1="60" y1="200" x2="960" y2="200" stroke="#90a4ae" stroke-width="2"/>
<g font-size="16" fill="#546e7a" text-anchor="middle"><text x="60" y="226">20:00</text><text x="240" y="226">22:00</text><text x="420" y="226">00:00</text><text x="600" y="226">02:00</text><text x="780" y="226">04:00</text><text x="960" y="226">06:00</text></g>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.66;0.68;1"/><text x="690" y="186" font-size="19" font-weight="700" fill="#c62828" text-anchor="middle">03:00 ปลาเริ่มลอยหัว</text></g>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.95;0.96;1"/><rect x="700" y="20" width="270" height="44" rx="8" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/><text x="835" y="49" font-size="18" font-weight="700" fill="#e65100" text-anchor="middle">คนเลี้ยงรู้ตอนเช้า สายไปแล้ว</text></g>
<g><animateMotion dur="8s" repeatCount="indefinite" path="M0 0 H900" keyPoints="0;1;1" keyTimes="0;0.96;1" calcMode="linear"/><line x1="60" y1="20" x2="60" y2="205" stroke="#124e78" stroke-width="2" stroke-dasharray="5 5"/></g>
</svg>
</div>

ไม่มีใครบอกคนเลี้ยงปลา เขาต้องตื่นมาเดินดูเอง โรงงาน บ้านพักผู้สูงอายุ และคลังสินค้าก็เจอแบบเดียวกัน ยิ่งรู้ช้ายิ่งเสียหาย การต่ออุปกรณ์หลายตัวให้บอกกันได้ทันเวลาคือ **Embedded Systems Integration**

<div class="think"><b>คิด 30 วินาที</b> หน้างานที่เราสนใจ มีอะไรที่ "รู้ช้า" อยู่บ้าง</div>

---

## คอร์สนี้เล่นอย่างไร: โค้ชกับนักกีฬา

<div class="cards">
<div class="card" style="background:#124e78"><b>โค้ช</b>สาธิตจากตัวอย่างจริงก่อน แล้วค่อยอธิบาย · เดินดูทุกโต๊ะ</div>
<div class="card" style="background:#2e7d32"><b>นักกีฬา</b>ลงมือเอง ทุกกิจกรรมทำคนเดียวได้ · ต้องอธิบายและแก้โค้ดเองได้</div>
<div class="card" style="background:#8e24aa"><b>หน้างานจริง</b>หน้างานหนึ่งที่ที่เลือกเอง · Design Thinking จนได้ MVP (ต้นแบบแรกที่ใช้งานได้จริง)</div>
<div class="card" style="background:#ef6c00"><b>ซ้อมทุกสัปดาห์</b>คลิปยาวไม่เกิน 2:00 นาที · บันทึกท้ายคาบ 1 บรรทัด</div>
</div>

<div class="anim-in" style="display:flex;align-items:flex-end;gap:8px;height:190px;margin-top:.5em">
<div style="flex:1;height:30%;background:#90caf9;border-radius:10px 10px 0 0;padding:6px 8px;font-size:.62em;line-height:1.25"><b>กิจกรรม 1</b><br>เซนเซอร์ขับจอ · ระดับ 1</div>
<div style="flex:1;height:44%;background:#64b5f6;border-radius:10px 10px 0 0;padding:6px 8px;font-size:.62em;line-height:1.25"><b>กิจกรรม 2</b><br>กฎสูง-ต่ำ · ระดับ 2</div>
<div style="flex:1;height:58%;background:#42a5f5;border-radius:10px 10px 0 0;padding:6px 8px;font-size:.62em;line-height:1.25;color:#fff"><b>กิจกรรม 4</b><br>ภารกิจ Scene · ระดับ 3</div>
<div style="flex:1;height:100%;background:#c62828;border-radius:10px 10px 0 0;padding:6px 8px;font-size:.62em;line-height:1.25;color:#fff"><b>งานรวม</b><br>รวมทุกอย่าง · ระดับ 5</div>
<div style="flex:1;height:50%;background:#eceff1;border:2px dashed #90a4ae;border-radius:10px 10px 0 0;padding:6px 8px;font-size:.62em;line-height:1.25"><b>ความสามารถเพิ่มเติม</b><br>ไม่บังคับ</div>
</div>

<div class="coach"><b>ติดเกิน 5 นาที</b> ① ใบ้ทิศในใบงาน ② ใบ้จุดในโค้ด ③ ถามเพื่อนข้าง ๆ ④ ยกมือเรียกโค้ช · <b>ผ่านเมื่อ</b> ดูจากสิ่งที่โค้ชเห็นบนบอร์ด คำว่า "เข้าใจแล้ว" ไม่นับ</div>

---

<!-- _class: sec -->

<div class="when">0:15 – 0:45 · แกะกล่อง + เตรียมสนาม</div>

# แกะกล่อง: บอร์ดสองตัว กับโต๊ะช่างหนึ่งโต๊ะ

<div class="anim-in">
<div class="flow"><b>Eva Kit<br>อุปกรณ์ภาคสนาม</b><i>→</i><b>reTerminal<br>จอหน้างาน</b><i>→</i><b>BENTO IDE<br>โต๊ะช่างสามโซน</b><i>→</i><b>ลองเล่น<br>รอบเดียวครบ</b><i>→</i><b>เตรียมสนาม<br>Connect KitProg3</b></div>
<div class="lead">รู้ว่าเสียบอะไร กดอะไร และอย่ากดอะไร ก่อนเริ่มกิจกรรมแรก</div>
<div class="budget"><span>แกะกล่อง <b>10</b> นาที</span><span>ต่อ IDE <b>15</b> นาที</span><span>จดชื่อบอร์ด <b>5</b> นาที</span></div>
</div>

---

## Eva Kit คืออุปกรณ์ภาคสนาม วัดอะไรได้บ้าง

<div class="cols">
<div class="c55">
<div class="shot"><img src="img/ex/aiot-s01-12-every-sense-at-once.webp" alt="จอ Eva Kit แสดงค่า IMU CapSense และลูกบิดพร้อมกัน"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=aiot-s01-12-every-sense-at-once" target="_blank">aiot-s01-12-every-sense-at-once</a> (กิจกรรม 3)</div>
</div>
<div>

| ของบนบอร์ด | ในโค้ด |
|---|---|
| ไฟ LED หลายดวง | `gpio.led(n)` |
| ปุ่มผู้ใช้ SW2 | `gpio.button(0)` |
| IMU BMI270 เอียง สั่น | `snapshot()["bmi270"]` |
| CapSense 2 ปุ่ม + แถบ | `snapshot()["capsense"]` |
| ลูกบิด POTEN | `snapshot()["pot"]` |
| ไมโครโฟน | `mic.level()` |
| จอสัมผัส 800x480 | `ui.*` |

<div class="warn">ไม่มีเซนเซอร์อุณหภูมิที่ Python อ่านได้ ตัวอย่างที่โชว์อุณหภูมิบน Eva ใช้ค่าจำลอง</div>

</div>
</div>

---

## reTerminal คือจอหน้างาน ส่วน Eva Kit อยู่ภาคสนาม

<div class="duo">
<figure><img src="img/guide/board_eva_th.svg" alt="Eva Kit ต่อ BENTO Scene ผ่าน LAN ส่งโปรแกรมทาง USB" style="background:#fff"><figcaption><b>Eva Kit</b> ส่งโปรแกรมทางสาย USB · MQTTs เรียนบนตัวนี้ (คาบ 5) · Modbus มี แต่คอร์สนี้ให้ reTerminal ถาม PLC</figcaption></figure>
<figure><img src="img/guide/board_reterminal_th.svg" alt="reTerminal ต่อ BENTO Scene มี Modbus ส่งโปรแกรมด้วย PIN 6 หลัก" style="background:#fff"><figcaption><b>reTerminal</b> จอ 853x480 ติดผนังหน้างาน · ต่อ IDE ด้วย PIN 6 หลัก · คุย PLC ด้วย Modbus TCP (คาบ 6–7)</figcaption></figure>
</div>

<div class="think">วันนี้ reTerminal <b>เปิดเครื่อง ตั้ง Wi-Fi และวันเวลา</b> ตามหน้าตั้งค่าครั้งแรก แล้ว <b>จับคู่กับ IDE</b> ในกิจกรรม 3</div>

<div class="credit">คู่มือ BENTO Scene ภาพบอร์ดแต่ละรุ่น</div>

---

## BENTO IDE คือโต๊ะช่างสามโซน: เขียน ลอง และติดตั้ง

<div class="fig">
<svg viewBox="0 0 1100 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:330px" role="img" aria-label="โค้ดชุดเดียวไปลองใน Emulator ด้วย Ctrl+Enter และไปบอร์ดจริงด้วย Program to Device">
<defs><g id="s01-doc"><rect x="-16" y="-20" width="32" height="40" rx="4" fill="#fff" stroke="#124e78" stroke-width="3"/><path d="M-9 -8 h18 M-9 0 h18 M-9 8 h12" stroke="#124e78" stroke-width="3"/></g></defs>
<rect x="20" y="20" width="310" height="230" rx="16" fill="#f3f6fb" stroke="#124e78" stroke-width="3"/>
<text x="175" y="52" font-size="22" font-weight="700" fill="#124e78" text-anchor="middle">1 เขียน</text>
<rect x="45" y="70" width="260" height="150" rx="8" fill="#0d1117"/>
<path d="M62 92 h90 M62 112 h150 M78 132 h120 M78 152 h80 M62 172 h130 M62 192 h60" stroke="#7ee787" stroke-width="7" stroke-linecap="round"/>
<path d="M170 92 h60 M240 132 h40" stroke="#ff7b72" stroke-width="7" stroke-linecap="round"/>
<rect x="420" y="20" width="290" height="230" rx="16" fill="#ede7f6" stroke="#5e35b1" stroke-width="3"/>
<text x="565" y="52" font-size="22" font-weight="700" fill="#4527a0" text-anchor="middle">2 ลอง · Emulator</text>
<rect x="445" y="70" width="240" height="150" rx="10" fill="#1b2430"/>
<circle cx="565" cy="145" r="24" fill="#455a64"/>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;0;1;0;1;0;0" keyTimes="0;0.27;0.30;0.33;0.36;0.39;0.42;0.45;1"/><circle cx="565" cy="145" r="24" fill="#e53935"/></g>
<text x="565" y="240" font-size="15" fill="#37474f" text-anchor="middle">บอร์ดจำลองบนจอ</text>
<rect x="790" y="20" width="290" height="230" rx="16" fill="#e8f5e9" stroke="#2e7d32" stroke-width="3"/>
<text x="935" y="52" font-size="22" font-weight="700" fill="#1b5e20" text-anchor="middle">3 ติดตั้ง · บอร์ดจริง</text>
<rect x="815" y="72" width="240" height="146" rx="10" fill="#1e5631"/>
<rect x="835" y="90" width="140" height="84" rx="4" fill="#0d1117"/>
<circle cx="1020" cy="110" r="14" fill="#455a64"/>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;0;1;0;1;0;0" keyTimes="0;0.82;0.85;0.88;0.91;0.94;0.97;0.99;1"/><circle cx="1020" cy="110" r="14" fill="#42a5f5"/></g>
<text x="935" y="240" font-size="15" fill="#37474f" text-anchor="middle">Eva Kit ผ่านสาย USB</text>
<g fill="none" stroke="#90a4ae" stroke-width="3" stroke-dasharray="7 6"><path d="M330 145 H420"/><path d="M175 250 V292 H935 V250"/></g>
<text x="375" y="128" font-size="14" font-weight="700" fill="#4527a0" text-anchor="middle">Ctrl+Enter</text>
<text x="555" y="318" font-size="17" font-weight="700" fill="#1b5e20" text-anchor="middle">Program to Device</text>
<g opacity="0"><use href="#s01-doc"/><animateMotion dur="8s" repeatCount="indefinite" path="M300 145 H440" keyPoints="0;0;1;1" keyTimes="0;0.05;0.25;1" calcMode="linear"/><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.04;0.05;0.25;0.27;1"/></g>
<g opacity="0"><use href="#s01-doc"/><animateMotion dur="8s" repeatCount="indefinite" path="M175 250 V292 H935 V235" keyPoints="0;0;1;1" keyTimes="0;0.52;0.80;1" calcMode="linear"/><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.51;0.52;0.80;0.82;1"/></g>
</svg>
</div>

<div class="shot"><img src="img/guide/ide_own_ed30_ide_toolbar_th.webp" alt="แถบเครื่องมือของ BENTO IDE ปุ่ม Program to Device Examples และ BENTO Emulator"></div>

โค้ดชุดเดียวกันทั้งสามโซน สิ่งที่รันใน Emulator คือสิ่งที่จะลงบอร์ด แต่จะลงบอร์ดเมื่อกด Program to Device เท่านั้น

<div class="credit">แถบเครื่องมือจริงจาก BENTO IDE</div>

---

## ลองเล่น: รอบเดียวครบสามโซน (ไม่ต้องมีบอร์ด)

<div class="play">
<div>
<div class="shot tall"><img src="img/course/s01-tryit.webp" alt="BENTO IDE เปิด blink-led บน PSoC Edge Eval Kit: ปุ่ม Welcome Examples Run on Emulator ปุ่ม HW ไฟ RGB ในแผง Virtual Hardware Console และบรรทัด 12 time.sleep(0.5)"></div>
<div class="credit">ภาพจาก BENTO IDE · blink-led บน PSoC Edge Eval Kit ใน BENTO Emulator</div>
</div>
<div>
<ol class="steps">
<li><span>เปิด <code>https://ide.bentoedge.com/</code> ด้วย Chrome หรือ Edge<br>กด <b>Welcome</b> (แถบบนสุด)<br>คลิกการ์ด <b>PSoC Edge Eval Kit</b> (คือ Eva Kit) แล้วกด <b>×</b> ปิดหน้า Welcome</span></li>
<li><span>กด <b>Examples</b><br>พิมพ์ <a href="https://ide.bentoedge.com/?example=blink-led" target="_blank"><code>blink-led</code></a> ในช่อง <b>Search examples...</b><br>คลิกการ์ด <code>blink-led</code><br>กด <b>Open in Python</b></span></li>
<li><span>กด <b>Run on Emulator</b> (เหนือตัวแก้โค้ด หรือ Ctrl+Enter)<br>ดูไฟ <b>RGB</b> ในแผง Virtual Hardware Console ใต้จอจำลอง (ไม่ขึ้นเอง กด <b>HW</b>)</span></li>
<li><span>ในตัวแก้โค้ด บรรทัด 12 แก้ <code>0.5</code> เป็น <code>0.1</code><br>กด <b>Run on Emulator</b> อีกครั้ง</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ไฟจำลองสลับเร็วขึ้น (ไฟล์นี้สลับ 10 ครั้งแล้วจบ) และยังไม่มีอะไรลงบอร์ดจริง จนกว่าจะกด Program to Device</div>
<div class="tip">หา Run on Emulator ไม่เจอ: ดูว่าอยู่แท็บ <b>Python</b> (แถบบนสุด) ปุ่มอยู่เหนือตัวแก้โค้ด ข้างปุ่ม Compile</div>
</div>
</div>

---

## เตรียมสนาม: ทำให้ครบก่อนเริ่มกิจกรรม

<div class="play">
<div>
<div class="shot"><img src="img/course/s01-board-pick.webp" alt="หน้า Welcome ของ BENTO IDE หลังคลิกการ์ด PSoC Edge Eval Kit กรอบ 2 คือการ์ด กรอบ 3 คือปุ่ม Flash this board ในแผง BENTO Firmware ของ PSoC Edge Eval Kit"></div>
<div class="credit">ภาพจาก BENTO IDE ใน Chrome ที่เพิ่งเปิดครั้งแรก · หลังคลิกการ์ด PSoC Edge Eval Kit แผง BENTO Firmware เปลี่ยนเป็นของ Eval Kit · เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<ol class="steps">
<li><span>เปิด <code>https://ide.bentoedge.com/</code> ด้วย <b>Chrome หรือ Edge</b></span></li>
<li><span>กด <b>Welcome</b> (แถบบนสุด)<br>คลิกการ์ด <b>PSoC Edge Eval Kit</b> (คือ Eva Kit) ไม่ใช่ Dev Kit ที่ถูกเน้นไว้</span></li>
<li><span>(ถ้าโค้ชบอก) กด <b>Flash this board →</b> ในหน้า Welcome<br>ทำตามหน้าต่าง Remote Flash (ขั้นละเอียดในใบงาน)<br>รอ <b>Flash complete</b> แล้วถอดสายทุกเส้น 10 วินาที</span></li>
<li><span>กด <b>×</b> ปิดหน้า Welcome<br>เสียบสาย USB-C เข้าช่อง KitProg3 (โค้ชชี้ให้ดู)<br>กด <b>Connect</b> (ขวาบน)<br>เลือก <b>KitProg3 CMSIS-DAP</b> ในหน้าต่างของ Chrome</span></li>
<li><span>เสียบไฟ reTerminal รอหน้า BENTO ขึ้น<br>ถ้าเพิ่งเปิดครั้งแรก ทำตามหน้าตั้งค่า (Wi-Fi วันเวลา)</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ป้ายข้างปุ่ม Connect ขึ้น <b>Connected · PSoC Edge Eval Kit</b></div>
<div class="see"><b>จดชื่อบอร์ด</b> <code>eva-&lt;เลขโต๊ะ&gt;</code> · <code>ret-&lt;เลขโต๊ะ&gt;</code> ใช้เลขโต๊ะ ไม่ใช้ชื่อจริงหรือรหัสประจำตัว</div>
</div>
</div>

<div class="warn">สายต้องส่ง <b>ข้อมูล</b> ได้ ไม่ใช่สายชาร์จอย่างเดียว ถ้า Chrome ไม่เห็นพอร์ต ลองเปลี่ยนสายก่อน</div>

---

<!-- _class: sec -->

<div class="when">0:45 – 1:00 · โค้ชสาธิต + ลองเล่น</div>

# ปูพื้นก่อนลงมือ: สามภาพที่ต้องมีในหัว

<div class="anim-in">
<table class="prep" style="width:100%;table-layout:fixed;border-collapse:collapse;font-size:.78em;line-height:1.3;color:#fff">
<thead><tr><th style="width:17%">ภาพ</th><th style="width:27%">โค้ชทำ (1 นาที)</th><th style="width:29%">ผู้เรียนลอง (3 นาที)</th><th style="width:27%">ได้อะไร</th></tr></thead>
<tbody>
<tr><td><b>1 สี่ชิ้นของระบบ</b></td><td>ชี้ภาพสี่บทบาท ถามห้องว่า "บอร์ดในมือเราอยู่ชิ้นไหน"</td><td>เปิด <code>hmi-farm-fish-pond</code> หมุน POTEN ดูออกซิเจนตก</td><td>ก่อนเขียนโค้ดบอกได้ว่าโปรแกรมนี้รันอยู่ที่ไหนในระบบ ไม่หลงว่าต้องแก้ที่ชิ้นไหน</td></tr>
<tr><td><b>2 หัวใจดวงเดียว</b></td><td>เปิด <code>hmi-ambient-evening</code> ชี้ลูป วัด→ตัดสิน→ทำ→โชว์ ในโค้ด</td><td>หาสี่จังหวะในโค้ดตัวอย่างเดียวกัน</td><td>อ่านโค้ดตัวอย่างไหนก็เจอโครงเดียวกัน เริ่มแก้ได้เร็ว</td></tr>
<tr><td><b>3 บทเรียนที่ 0</b></td><td>เปิด <code>hmi-elder-care-scene-basic</code> ชี้คำ SIM</td><td>หาคำ SIM สองจุด แล้วตอบว่า "ถ้าต่อจริง ข้อมูลไปหาใคร"</td><td>รู้ว่าทำงานได้ไม่ได้แปลว่าปลอดภัย และทำไมวันนี้ยังไม่ต่อใคร</td></tr>
</tbody></table>
<p style="font-size:.8em;margin-top:.5em">รวมราว 15 นาที · วิดีโอ IoT ดูเป็นการบ้าน</p>
</div>

---

## สี่ชิ้นของระบบ: ทุกระบบในคอร์สนี้มีสี่บทบาท

<div class="fig">
<svg viewBox="0 0 1000 340" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:400px" role="img" aria-label="Eva Kit ส่งค่าให้ reTerminal reTerminal คุย PLC และส่งต่อให้ Mobile App ทั้งหมดอยู่ในหน้างานจำลองของ BENTO Scene">
<defs><g id="s01-env"><rect x="-20" y="-13" width="40" height="26" rx="4" fill="#fff" stroke="#ef6c00" stroke-width="3"/><path d="M-20 -13 L0 2 L20 -13" fill="none" stroke="#ef6c00" stroke-width="3"/></g></defs>
<rect x="20" y="20" width="960" height="210" rx="20" fill="#f3eefb" stroke="#5e35b1" stroke-width="3"/>
<text x="40" y="52" font-size="20" font-weight="700" fill="#5e35b1">โน้ตบุ๊ก: BENTO Scene = หน้างานจำลอง (โรงงาน ฟาร์ม โรงพยาบาล ...)</text>
<rect x="60" y="80" width="250" height="120" rx="16" fill="#e3f2fd" stroke="#1e88e5" stroke-width="4"/>
<text x="185" y="122" text-anchor="middle" font-size="22" font-weight="700" fill="#1565c0">Eva Kit</text>
<text x="185" y="152" text-anchor="middle" font-size="16" fill="#37474f">อุปกรณ์ภาคสนาม</text>
<text x="185" y="178" text-anchor="middle" font-size="15" fill="#37474f">เซนเซอร์ + Edge AI</text>
<rect x="420" y="80" width="250" height="120" rx="16" fill="#e0f2f1" stroke="#00897b" stroke-width="4"/>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;0;0" keyTimes="0;0.28;0.31;0.36;1"/><rect x="413" y="73" width="264" height="134" rx="20" fill="none" stroke="#26a69a" stroke-width="8"/></g>
<text x="545" y="122" text-anchor="middle" font-size="22" font-weight="700" fill="#00695c">reTerminal</text>
<text x="545" y="152" text-anchor="middle" font-size="16" fill="#37474f">จอหน้างาน / เกตเวย์</text>
<text x="545" y="178" text-anchor="middle" font-size="15" fill="#37474f">Smart HMI · Modbus TCP</text>
<rect x="760" y="80" width="190" height="120" rx="16" fill="#ede7f6" stroke="#5e35b1" stroke-width="4"/>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;0;0" keyTimes="0;0.53;0.56;0.61;1"/><rect x="753" y="73" width="204" height="134" rx="20" fill="none" stroke="#7e57c2" stroke-width="8"/></g>
<text x="855" y="122" text-anchor="middle" font-size="20" font-weight="700" fill="#4527a0">PLC / เครื่อง</text>
<text x="855" y="152" text-anchor="middle" font-size="16" fill="#37474f">จำลองใน Scene</text>
<text x="855" y="178" text-anchor="middle" font-size="15" fill="#37474f">พอร์ตดูที่แผงต่อบอร์ด</text>
<rect x="320" y="262" width="450" height="60" rx="16" fill="#fff3e0" stroke="#ef6c00" stroke-width="4"/>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.84;0.86;0.96;1"/><rect x="313" y="255" width="464" height="74" rx="20" fill="none" stroke="#ffa726" stroke-width="8"/></g>
<text x="545" y="300" text-anchor="middle" font-size="20" font-weight="700" fill="#e65100">Mobile App = ผู้จัดการ (ดูและสั่งจากไกล)</text>
<g stroke="#90a4ae" stroke-width="3" fill="none" stroke-dasharray="7 6"><path d="M312 140 H418"/><path d="M672 140 H758"/><path d="M545 202 V260"/></g>
<text x="364" y="126" text-anchor="middle" font-size="14" fill="#37474f">MQTT</text>
<text x="714" y="126" text-anchor="middle" font-size="14" fill="#37474f">Modbus</text>
<text x="560" y="248" font-size="14" fill="#37474f">MQTT ผ่าน broker</text>
<g opacity="0"><use href="#s01-env"/><animateMotion dur="8s" repeatCount="indefinite" path="M300 140 H420" keyPoints="0;0;1;1" keyTimes="0;0.05;0.28;1" calcMode="linear"/><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.04;0.05;0.28;0.30;1"/></g>
<g opacity="0"><use href="#s01-env"/><animateMotion dur="8s" repeatCount="indefinite" path="M670 140 H760" keyPoints="0;0;1;1" keyTimes="0;0.36;0.53;1" calcMode="linear"/><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.35;0.36;0.53;0.55;1"/></g>
<g opacity="0"><use href="#s01-env"/><animateMotion dur="8s" repeatCount="indefinite" path="M545 202 V262" keyPoints="0;0;1;1" keyTimes="0;0.64;0.84;1" calcMode="linear"/><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.63;0.64;0.84;0.86;1"/></g>
</svg>
</div>

ก่อนเขียนโค้ด ถามก่อนว่าบอร์ดของเราอยู่ชิ้นไหน · วันนี้ใช้ Eva Kit กับ reTerminal · Scene ใช้แล้วในคาบ 1 ส่วนต่อบอร์ดจริงเข้า Scene อยู่ในคาบ 9 และ Mobile App คาบ 12

<div class="credit">วาดสำหรับคอร์สนี้ · เลขพอร์ตต่างกันทุกเครื่อง ดูที่แผงต่อบอร์ดของ Scene</div>

---

## ลองเล่น ตัวอย่างแผนที่: บ่อปลานิล

<div class="play">
<div>
<div class="shot tall"><img src="img/ex/hmi-farm-fish-pond.webp" alt="จอบ่อปลานิล วงออกซิเจน 5.0 สวิตช์เครื่องตีน้ำ และเวลาให้อาหาร"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=hmi-farm-fish-pond" target="_blank">hmi-farm-fish-pond</a> (แถวบ่อปลา)</div>
</div>
<div>
<ol class="steps">
<li><span>เปิด <a href="https://ide.bentoedge.com/?example=hmi-farm-fish-pond" target="_blank"><code>hmi-farm-fish-pond</code></a> (<b>Examples</b> → <b>Search examples...</b> → การ์ด → <b>Open in Python</b>) ตัวอย่างนี้ไม่มีบรรทัด <code>SCENE_IP</code> เพราะบ่อปลาไม่ต่อ Scene<br>เบราว์เซอร์ใหม่ IDE จะถามยอมรับเงื่อนไข (EULA) ให้กดยอมรับ แล้วถามเลือกบอร์ด ให้คลิกการ์ด <b>PSoC Edge Eval Kit</b> (คือ Eva Kit) ก่อนกด Open in Python<br>กด <b>Run on Emulator</b></span></li>
<li><span>กด <b>HW</b> เปิดแผง Virtual Hardware Console แล้วหมุนลูกบิด <b>POTEN</b> ช้า ๆ (ลูกบิดแทนหัววัดออกซิเจน)<br>ดูเลขใหญ่ วงกลม และคำใต้เลข</span></li>
<li><span>ลดลูกบิดจนเลขต่ำกว่า 4.0 แล้วดูการ์ดเครื่องตีน้ำ</span></li>
<li><span>แตะปุ่มเครื่องตีน้ำ 1 ครั้ง แล้วแตะ <b>ให้อาหารตอนนี้</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> เลขต่ำกว่า 5.0 คำเปลี่ยนเป็น "เริ่มต่ำ ปลาเครียด" ต่ำกว่า 3.0 เป็น "ต่ำมาก ปลาลอยหัว" ต่ำกว่า 4.0 เครื่องตีน้ำเปิดเองเพราะช่องตีน้ำอัตโนมัติถูกติ๊กอยู่ แตะปุ่มตีน้ำแล้วช่องนั้นถูกปลดติ๊ก (สั่งเอง) แตะให้อาหารแล้วการ์ดขึ้น "กำลังให้อาหาร" ราว 5 วินาที</div>
<div class="tip"><b>สังเกต</b> Scene ดูแลบ่อ เครื่องตีน้ำ และเครื่องให้อาหาร · reTerminal ดูออกซิเจนทุกบ่อ · Eva Kit ไม่มีหัววัดออกซิเจน จึงฟังเสียงมอเตอร์และวัดการสั่นแทน · Mobile App แจ้งเจ้าของเมื่อออกซิเจนต่ำ</div>
</div>
</div>

---

## หัวใจดวงเดียว: ทุกระบบวนรอบ วัด → ตัดสิน → ทำ → โชว์

<div class="fig">
<svg viewBox="0 0 1000 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:360px" role="img" aria-label="ลูปเดียววนผ่านวัด ตัดสิน ทำ โชว์ แล้วกลับมาวัดใหม่ทุกรอบ">
<g fill="none" stroke="#b0bec5" stroke-width="4"><path d="M120 100 H885 V235 H120 Z"/></g>
<g font-size="24" font-weight="700" text-anchor="middle">
<rect x="20" y="40" width="200" height="120" rx="18" fill="#e3f2fd" stroke="#1e88e5" stroke-width="4"/>
<g opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="1;1;0;0;1" keyTimes="0;0.05;0.08;0.96;1"/><rect x="13" y="33" width="214" height="134" rx="22" fill="none" stroke="#42a5f5" stroke-width="8"/></g>
<text x="120" y="92" fill="#1565c0">วัด</text><text x="120" y="122" font-size="17" font-weight="400" fill="#37474f">ลูกบิด · แตะจอ</text>
<rect x="270" y="40" width="220" height="120" rx="18" fill="#f3e5f5" stroke="#8e24aa" stroke-width="4"/>
<g opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.12;0.14;0.19;0.21;1"/><rect x="263" y="33" width="234" height="134" rx="22" fill="none" stroke="#ab47bc" stroke-width="8"/></g>
<text x="380" y="92" fill="#6a1b9a">ตัดสิน</text><text x="380" y="122" font-size="17" font-weight="400" fill="#37474f">เลือกคำบรรยาย 1 ใน 3</text>
<rect x="540" y="40" width="200" height="120" rx="18" fill="#e8f5e9" stroke="#2e7d32" stroke-width="4"/>
<g opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.26;0.28;0.33;0.35;1"/><rect x="533" y="33" width="214" height="134" rx="22" fill="none" stroke="#66bb6a" stroke-width="8"/></g>
<text x="640" y="92" fill="#1b5e20">ทำ</text><text x="640" y="122" font-size="17" font-weight="400" fill="#37474f">เปิด/ปิด LED โคมไฟ</text>
<rect x="790" y="40" width="190" height="120" rx="18" fill="#fff3e0" stroke="#ef6c00" stroke-width="4"/>
<g opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.40;0.42;0.47;0.49;1"/><rect x="783" y="33" width="204" height="134" rx="22" fill="none" stroke="#ffa726" stroke-width="8"/></g>
<text x="885" y="92" fill="#e65100">โชว์</text><text x="885" y="122" font-size="17" font-weight="400" fill="#37474f">วาดเฉพาะที่เปลี่ยน</text>
</g>
<text x="500" y="270" font-size="19" fill="#37474f" text-anchor="middle">while True: วนใหม่ทุกรอบ ไม่หยุดนั่งรอ</text>
<g><animateMotion dur="6s" repeatCount="indefinite" path="M120 100 H885 V235 H120 Z" calcMode="paced"/><circle cx="0" cy="0" r="11" fill="#124e78"/></g>
</svg>
</div>

เกมเรียก <code>update()</code> 30 ครั้งต่อวินาที เครื่องควบคุมในโรงงานก็วนแบบเดียวกัน ต่างกันแค่อะไรเข้า อะไรออก

---

## ดูโค้ชสาธิต: หาลูปเดียวในจอบรรยากาศ

<div class="play">
<div>
<div class="shot tall"><img src="img/ex/hmi-ambient-evening.webp" alt="จอหน้าต่างยามเย็น นาฬิกา คำบรรยาย และปุ่มโคมไฟ"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=hmi-ambient-evening" target="_blank">hmi-ambient-evening</a></div>
</div>
<div>
<ol class="steps">
<li><span>เปิด <a href="https://ide.bentoedge.com/?example=hmi-ambient-evening" target="_blank"><code>hmi-ambient-evening</code></a> (<b>Examples</b> → <b>Search examples...</b> → การ์ด → <b>Open in Python</b>)<br>บรรทัด 1 <code>SCENE_IP = ""</code> ปล่อยว่างไว้<br>กด <b>Run on Emulator</b></span></li>
<li><span>แตะไอคอนโคมไฟบนจอจำลอง<br>ดูโคมไฟบนจอเปลี่ยนเป็นเปิด</span></li>
<li><span>เลื่อนลงในตัวแก้โค้ดหา <code>while True:</code><br>ชี้ให้เจอ <code>ui.poll()</code> <code>knob()</code> <code>set_lamp()</code> <code>put()</code></span></li>
<li><span>จับคู่สี่บรรทัดนี้กับ วัด ตัดสิน ทำ โชว์</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ทั้งหมดอยู่ในลูปเดียว แตะหรือหมุนเมื่อไร รอบถัดไปก็เห็นผล ไฟล์นี้ส่งลงบอร์ดจริงได้ในข้อเพิ่มเติม 6 (ไม่บังคับ)</div>
</div>
</div>

---

## บทเรียนที่ 0: บอร์ดที่ทำงานได้ ยังไม่แปลว่าปลอดภัย

<div class="cols">
<div class="c55">
<div class="fig"><img src="img/guide/fnd_ladder_th.svg" alt="บันไดการป้องกันห้าขั้น แถว 0 คือยังไม่ล็อก" style="max-height:440px"></div>
</div>
<div>

<div class="anim-in">
<p><b>แถว 0</b> broker ที่ไม่ถามตัวตน ใครในวง Wi-Fi ก็อ่านและสั่งได้</p>
<p><b>วันนี้</b> จอ Smart HMI อยู่โหมด <b>SIM</b> ยังไม่ต่อใคร จึงยังไม่มีอะไรรั่ว</p>
<p><b>นิสัยแรก</b> ไม่ใส่รหัส Wi-Fi หรือรหัสผ่านจริงในโค้ดที่จะแชร์ ในคลิป หรือในแชตกลุ่ม</p>
<p><b>คาบ 5</b> เราขึ้นบันไดขั้น 2 (TLS) ด้วย MQTTs บน Eva Kit</p>
</div>

</div>
</div>

<div class="credit">คู่มือ BENTO Scene บทเรียนที่ 0 และหลักคิดของหนังสือ</div>

---

## ดูโค้ชสาธิต: โหมด SIM คือจอที่ยังไม่ต่อกับใคร

<div class="play">
<div>
<div class="shot tall"><img src="img/ex/hmi-elder-care-scene-basic.webp" alt="จอบ้านพักผู้สูงอายุในโหมด SIM"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic" target="_blank">hmi-elder-care-scene-basic</a> (ตัวที่โค้ชสาธิต)</div>
</div>
<div>
<ol class="steps">
<li><span>เปิด <a href="https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic" target="_blank"><code>hmi-elder-care-scene-basic</code></a> (<b>Examples</b> → <b>Search examples...</b> → การ์ด → <b>Open in Python</b>)<br>อ่านหกบรรทัดบนสุดของไฟล์</span></li>
<li><span>เห็น <code>SCENE_IP = ""</code> ปล่อยว่างไว้<br>กด <b>Run on Emulator</b></span></li>
<li><span>หาคำว่า <b>SIM</b> ในการ์ดสองใบของจอจำลอง (บรรทัดโมเดลกับบรรทัดอุปกรณ์)</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> คำว่า <b>SIM</b> เป็นตัวหนังสือธรรมดาในการ์ดสองใบ (บรรทัดโมเดลกับบรรทัดอุปกรณ์) มุมซ้ายล่างเป็นไอคอน Wi-Fi กับข้อความ "…ต่อ" ไม่มีป้ายสีเหลือง ค่าบนจอเป็นค่าจำลองที่ขยับเอง และโปรแกรมลองต่อใหม่ทุก 10 วินาที</div>
</div>
</div>

<div class="warn">ห้ามเดา IP ใส่ <code>SCENE_IP</code> IP ที่ไม่มีอยู่จริงทำให้บอร์ดค้างนาน ค่าจริงมาจากแผง <b>ต่อบอร์ด</b> (ซ้ายบน) ของ Scene แบบที่ทำในคาบ 1 ต่อบอร์ดจริงในคาบ 9</div>

---

<!-- _class: sec -->

<div class="when">1:00 – 2:40 · ลงมือ</div>

# กิจกรรมของวันนี้

<div class="lead">วันนี้เรื่องเดียว เซนเซอร์จริงของ Eva ขับหน้าจอ แล้วเจอกฎสูง-ต่ำเดียวกับถังน้ำของคาบ 1 ทำคนเดียวได้ทุกข้อ ข้อ 4 เป็นภารกิจของ Scene ทำหลังพัก</div>

<div class="flow"><b>กิจกรรม 1<br>เซนเซอร์ขับจอ</b><i>→</i><b>กิจกรรม 2<br>บ่อปลา กฎสูง-ต่ำ</b><i>→</i><b>กิจกรรม 3<br>จับคู่ reTerminal</b><i>→</i><b>กิจกรรม 4<br>ภารกิจของ Scene</b></div>

<div class="budget"><span>ชื่อบอร์ด <b>eva-&lt;เลขโต๊ะ&gt;</b></span><span>ส่งลงบอร์ด <b>Program to Device</b></span><span>พัก <b>2:00</b></span><span>ติดขัด: ใบงานข้อ 8</span></div>

<div class="tip"><b>ก่อนเริ่มทุกกิจกรรม</b> ใช้แท็บ IDE ที่ขวาบนขึ้น <b>Connected</b> เปิดตัวอย่างด้วย <b>Examples</b> → พิมพ์ชื่อใน <b>Search examples...</b> → คลิกการ์ด → <b>Open in Python</b> · ต้องเปิดตัวอย่างจากลิงก์หรือกด <b>Open in Python</b> เสมอ ถ้าวางโค้ดลงช่องแก้โค้ดตรง ๆ แล้วกด Run on Emulator จะขึ้น <code>KeyError: picture 'mci_d0'</code> · ลิงก์ในสไลด์เปิดแท็บใหม่ที่ยังไม่ Connect ใช้ดูโค้ดหรือรันใน Emulator เท่านั้น · <b>Program to Device</b> ถามว่าแทนที่โปรแกรมเดิมบนบอร์ดไหม กด <b>Replace</b> (ครั้งแรกเท่านั้น ครั้งต่อไปในคาบเดียวกันไม่ถามอีก) · ถ้ามีหน้าต่างคำถามขึ้นให้อ่านแล้วตอบก่อน (ระหว่างที่หน้าต่างรออยู่ กด Program ซ้ำไม่เกิดอะไร): <b>Replace</b> ปกติถ้าบอร์ดมีโปรแกรมอื่น · หน้าต่าง "รูปยังไม่ได้เก็บ" ที่ให้เลือก Continue แปลว่าเปิดตัวอย่างผิดทาง ให้กด Cancel แล้วกลับไปเปิดด้วย <b>Open in Python</b> · รอ 2-7 วินาทีให้ตัวอย่างโหลด ถ้ายังขึ้น "No examples match" ให้รอแล้วดูอีกครั้ง</div>

<div class="chal"><b>ถ้าบอร์ดยังไม่พร้อม:</b> กด Run on Emulator แล้วหมุนลูกบิดหรือแตะแถบสัมผัสในแผง HW ของ Emulator แทน</div>

---

## กิจกรรม 1 (1/2) หมุนลูกบิดให้หน้าปัดบนจอขยับตาม (15 นาที)

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-lvgl-sec3-eva-ex02-arc-gauge.webp" alt="จอ Eva Kit หน้าปัดวงโค้งตามลูกบิด" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=aiot-lvgl-sec3-eva-ex02-arc-gauge" target="_blank">aiot-lvgl-sec3-eva-ex02-arc-gauge</a></div>
</div>
<div>
<ol class="steps">
<li><span>เปิดจากลิงก์ <a href="https://ide.bentoedge.com/?example=aiot-lvgl-sec3-eva-ex02-arc-gauge" target="_blank"><code>aiot-lvgl-sec3-eva-ex02-arc-gauge</code></a> กด <b>Open in Python</b> แล้วกด <b>Connect</b> ในแท็บนั้น (ปิดแท็บ IDE อื่นก่อน สาย USB ใช้ได้ทีละแท็บ) กด <b>Program to Device</b> (ถามว่าแทนที่ กด <b>Replace</b>)</span></li>
<li><span>หมุนลูกบิดบนบอร์ดช้า ๆ จากสุดซ้ายไปสุดขวา</span></li>
<li><span>เปิดแผง <b>OUTLINE</b> หา <code>read_raw()</code> กับ <code>show_percent()</code> ดูว่าค่าดิบถูกแปลงเป็น 0–100 ก่อนส่งให้วงโค้ง</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> วงโค้งและตัวเลขเปอร์เซ็นต์กลางวงขยับตามลูกบิด ตัวอย่างทำงานราว 2 นาทีแล้วจบ</div>
</div>
</div>

<div class="tip"><b>ใช้ได้จริง</b> เกจระดับน้ำในถังหรือหน้าปัดความเร็วเครื่องจักรทำงานแบบเดียวกัน คือ อ่านค่า แปลงเป็นเปอร์เซ็นต์ แล้วส่งให้หน้าปัด · บอร์ดยังไม่พร้อม กด Run on Emulator แล้วหมุนลูกบิดในแผง HW · ข้อความแรกใน TERMINAL อาจหายหลังส่งโปรแกรม ดูที่จอบอร์ด หรือกด Ctrl+C แล้ว Run ใหม่ บรรทัดค่าที่ขึ้นทีหลังคือค่าที่ใช้</div>

---

## กิจกรรม 1 (2/2) แตะแผ่นสัมผัสและเลื่อนนิ้ว ให้จอบอกว่าแตะที่ไหน (10 นาที)

<div class="play">
<div>
<div class="shot"><img src="img/ex/dash-capsense.webp" alt="จอ Eva Kit CapSense Card ปุ่ม BTN 0 BTN 1 แถบ SLIDER POSITION และตัวนับ Touch Events" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=dash-capsense" target="_blank">dash-capsense</a></div>
</div>
<div>
<ol class="steps">
<li><span>เปิด <a href="https://ide.bentoedge.com/?example=dash-capsense" target="_blank"><code>dash-capsense</code></a> ด้วย <b>Open in Python</b> แล้วกด <b>Program to Device</b></span></li>
<li><span>แตะแผ่นสัมผัสสองแผ่นบนบอร์ดทีละแผ่น</span></li>
<li><span>เลื่อนนิ้วบนแถบสัมผัสจากซ้ายไปขวา</span></li>
<li><span>ดูบรรทัดล่างสุดของจอ ขึ้น <code>B0=… B1=… Slider=…%</code> ช่อง TERMINAL ขึ้น <code>Source: CapSense</code> (ข้อความคงที่ โปรแกรมนี้ไม่พิมพ์อะไรตอนแตะ ให้แตะแผ่นสัมผัสแล้วดูที่จอบอร์ด)</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอ Eva Kit เป็น CapSense Card มีป้าย BTN 0 BTN 1 แถบ SLIDER POSITION และตัวนับ Touch Events ให้แตะแล้วดูว่าจอตอบสนองอย่างไร</div>
</div>
</div>

<div class="tip"><b>ใช้ได้จริง</b> ปุ่มสัมผัสกับแถบเลื่อนหรี่ไฟบนเครื่องใช้ไฟฟ้า · โปรแกรมนี้ไม่หยุดเอง ไปข้อถัดไปส่งโปรแกรมใหม่ได้เลย · บอร์ดยังไม่พร้อม ใช้ CapSense ในแผง HW ของ Emulator · ข้อความแรกใน TERMINAL อาจหายหลังส่งโปรแกรม ดูที่จอบอร์ด หรือกด Ctrl+C แล้ว Run ใหม่ บรรทัดค่าที่ขึ้นทีหลังคือค่าที่ใช้</div>

---

## กิจกรรม 2 (ภาพ 1/2) ค้นบ่อปลาใน Examples แล้วเปิดเป็นโค้ด Python

<div class="duo"><figure><img src="img/course/eva-fish-1-card.webp" alt="① กด Examples พิมพ์ Fish Pond คลิกการ์ด Smart HMI: บ่อปลาอัจฉริยะ" style="max-height:300px"><figcaption>① กด Examples พิมพ์ Fish Pond คลิกการ์ด Smart HMI: บ่อปลาอัจฉริยะ</figcaption></figure><figure><img src="img/course/eva-fish-2-open.webp" alt="② แท็บ Screen คือภาพออกแบบของจอ (ไม่ใช่ภาพถ่ายบอร์ด) กด Open in Python" style="max-height:300px"><figcaption>② แท็บ Screen คือภาพออกแบบของจอ (ไม่ใช่ภาพถ่ายบอร์ด) กด Open in Python</figcaption></figure></div>

<div class="tip">ภาพจาก BENTO IDE ที่ต่อ Eva Kit อยู่ · ไม่เจอการ์ด ให้เปิดจากลิงก์ id ในหน้าถัดไป</div>

---

## กิจกรรม 2 (ภาพ 2/2) ส่งลง Eva แล้วดูผลที่จอบอร์ด

<div class="duo"><figure><img src="img/course/eva-fish-3-code.webp" alt="③ โค้ดขึ้นในตัวแก้โค้ด ป้ายขวาบนเป็น Connected กด Program to Device" style="max-height:300px"><figcaption>③ โค้ดขึ้นในตัวแก้โค้ด ป้ายขวาบนเป็น Connected กด Program to Device</figcaption></figure><figure><img src="img/course/eva-fish-4-running.webp" alt="④ ขึ้น Upload Successful และ Your program is running on the board กด OK" style="max-height:300px"><figcaption>④ ขึ้น Upload Successful และ Your program is running on the board กด OK</figcaption></figure></div>

<div class="tip">ภาพจาก BENTO IDE · ใน TERMINAL ขึ้น Restarted MicroPython to run main.py แล้วหยุดที่ &gt;&gt;&gt; เพราะโปรแกรมนี้ไม่พิมพ์อะไร ผลอยู่ที่จอบอร์ด · ถ้าบอร์ดมีโปรแกรมเดิมอยู่ จะมีหน้าต่างถามแทนที่ กด Replace</div>

---

## กิจกรรม 2 บ่อปลา: ลูกบิดแทนหัววัดออกซิเจน และกฎสูง-ต่ำเดียวกับถังน้ำคาบ 1 (20 นาที)

<div class="play">
<div>
<div class="shot"><img src="img/ex/hmi-farm-fish-pond.webp" alt="จอบ่อปลานิล ออกซิเจนในน้ำเป็นเลขใหญ่ เครื่องตีน้ำ และปุ่มให้อาหาร" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=hmi-farm-fish-pond" target="_blank">hmi-farm-fish-pond</a> (ไฟล์เดียวกับที่โค้ชสาธิต)</div>
</div>
<div>
<ol class="steps">
<li><span>เปิด <a href="https://ide.bentoedge.com/?example=hmi-farm-fish-pond" target="_blank"><code>hmi-farm-fish-pond</code></a> ด้วย <b>Open in Python</b> กด <b>Program to Device</b> (ถามว่าแทนที่ กด <b>Replace</b>) แล้วหมุนลูกบิดบนบอร์ด ดูเลขออกซิเจนเปลี่ยน<br><small>รอราว 35 วินาที (อัปโหลดรูปและไฟล์ <code>bento_assets</code>) จอบอร์ดว่างระหว่างโหลด · บอร์ดยังไม่พร้อม กด Run on Emulator แล้วหมุนลูกบิด POTEN ในแผง HW</small></span></li>
<li><span>ทำให้ออกซิเจนต่ำกว่า 4 ดูเครื่องตีน้ำเปิดเอง แล้วหมุนให้สูงเกิน 6 ดูเครื่องตีน้ำปิด</span></li>
<li><span>เทียบกับไฟล์ถังน้ำของคาบ 1: <code>LOW, HIGH = 20, 80</code> กับ <code>LO = 4</code> <code>HI = 6</code> (ไฟล์บ่อปลา บรรทัด 28–29) เปิดตอนต่ำ ปิดตอนสูง</span></li>
<li><span>เขียนทำนาย: ถ้าแก้ <code>HI</code> เป็น 8 เครื่องตีน้ำจะปิดตอนออกซิเจนเท่าไร แล้วแก้ กด Run อีกครั้ง ดูว่าตรงไหม (คำสถานะ ปลอดภัย/ต่ำ ใช้เกณฑ์ตายตัว ไม่ตาม <code>LO</code> ดูที่เครื่องตีน้ำ)</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> เลขออกซิเจนตามลูกบิด เครื่องตีน้ำเปิดเมื่อต่ำกว่า <code>LO</code> และปิดเมื่อเกิน <code>HI</code> ระหว่างสองเส้นไม่สั่งอะไร เหมือนปั๊มถังน้ำของคาบ 1</div>
</div>
</div>

<div class="tip"><b>ใช้ได้จริง</b> ฟาร์มปลาตอนตีสามออกซิเจนตก เครื่องตีน้ำต้องเปิดเอง · กฎสูง-ต่ำสองเส้นกันเครื่องติดดับรัว · ถ้ากดปุ่มเครื่องตีน้ำเอง ลูกบิดจะไม่คุมอีก ติ๊ก "อัตโนมัติ" ใหม่ · แถวบ่อปลาไม่มีหัว Scene</div>

---

## กิจกรรม 3 (1/2) จับคู่ reTerminal กับ BENTO IDE: ใช้ IDE ตัวเดิม เปลี่ยนแค่การ์ดบอร์ด

<div class="play">
<div>
<div class="duo">
<figure><img src="img/course/rt_step2_ide_pin_card_masked.webp" alt="การ์ด Program your BENTO RPi ใน IDE พร้อมช่อง PIN 6 หลักที่ถูกปิดไว้" style="max-height:165px"><figcaption style="font-size:.6em">ภาพ A · IDE ขึ้น PIN 6 หลัก</figcaption></figure>
<figure><img src="img/course/rt_step1_settings_bento_ide.webp" alt="จอ reTerminal หน้า Settings BENTO IDE ช่อง PIN from BENTO IDE ว่าง 6 ช่อง" style="max-height:165px"><figcaption style="font-size:.6em">ภาพ B · reTerminal Settings › BENTO IDE</figcaption></figure>
</div>
<div class="duo">
<figure><img src="img/course/rt_step3_board_pin_pad_empty.webp" alt="จอ reTerminal หน้าต่าง Enter your BENTO PIN ช่องยังว่าง" style="max-height:165px"><figcaption style="font-size:.6em">ภาพ C · reTerminal ถาม BENTO PIN</figcaption></figure>
<figure><img src="img/course/rt_step4_is_this_your_board_masked.webp" alt="การ์ด Is this your board? ใน IDE ปุ่ม No และ Yes" style="max-height:165px"><figcaption style="font-size:.6em">ภาพ D · IDE ถาม Is this your board?</figcaption></figure>
</div>
<div class="credit">ภาพจาก BENTO IDE และจอ reTerminal · ซ่อน PIN และชื่ออุปกรณ์แล้ว</div>
</div>
<div>
<ol class="steps">
<li><span>ต่อ reTerminal เข้า Wi-Fi วงเดียวกับโน้ตบุ๊ก ที่ <b>Welcome</b> กด <b>›</b> ข้างแถวการ์ด คลิกการ์ด <b>BENTO RPi (reTerminal)</b></span></li>
<li><span>กด <b>Examples</b> เปิด <a href="https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic" target="_blank"><code>hmi-elder-care-scene-basic</code></a> ด้วย <b>Open in Python</b></span></li>
<li><span>กด <b>Program to Device</b> IDE ขึ้นการ์ด <b>Program your BENTO RPi</b> พร้อม PIN 6 หลัก หมดอายุใน 2 นาที (ภาพ A)</span></li>
<li><span>ที่ reTerminal เปิด <b>Settings › BENTO IDE</b> พิมพ์ PIN 6 หลักจากการ์ดลงช่อง <b>PIN from BENTO IDE</b> (ภาพ B)</span></li>
<li><span>reTerminal ถาม <b>Enter your BENTO PIN</b> (ภาพ C) ใส่ BENTO PIN ของเจ้าของเครื่อง โค้ชเป็นผู้แจ้ง ไม่จดลงใบงานหรือคลิป</span></li>
<li><span>กลับมาที่ IDE การ์ด <b>Is this your board?</b> ขึ้น กด <b>Yes</b> (ภาพ D)</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> การ์ด <b>Is this your board?</b> ขึ้นใน IDE หลังใส่ BENTO PIN ที่ reTerminal · ส่วนอื่นเหมือนส่งลง Eva ต่างกันที่การ์ดบอร์ดกับขั้นจับคู่ด้วย PIN</div>
<div class="tip">PIN หมดอายุ ให้กด <b>Program to Device</b> ใหม่เพื่อขอ PIN ใหม่ · จับคู่ครั้งเดียวต่อคาบ · บอร์ดไม่พร้อม ข้ามไปกิจกรรม 4 แล้วดูจอเดียวกันบน Emulator</div>
</div>
</div>

---

## กิจกรรม 3 (2/2) ส่งโปรแกรมลง reTerminal และดูจอบอร์ด

<div class="play">
<div>
<div class="shot"><img src="img/course/rt_board_hmi-elder-care-scene-basic.webp" alt="จอ reTerminal บ้านพักผู้สูงอายุ 20 เตียง ป้าย SIM Set SCENE_IP first มุมล่างซ้าย" style="max-height:330px"></div>
<div class="credit">ภาพจากจอ reTerminal จริง · <a href="https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic" target="_blank">hmi-elder-care-scene-basic</a> · ซ่อนข้อมูลส่วนตัวแล้ว</div>
</div>
<div>
<ol class="steps">
<li><span>หลังกด <b>Yes</b> ดูช่อง <b>TERMINAL</b> ของ IDE ถ้าโปรแกรมยังไม่ขึ้นบอร์ด กด <b>Program to Device</b> อีกครั้ง</span></li>
<li><span>มองจอ reTerminal จนเห็นจอของตัวอย่าง</span></li>
<li><span>หาป้าย <b>SIM</b> มุมล่างซ้ายของจอ บอกเพื่อนข้าง ๆ ว่าแปลว่าอะไร</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> IDE ขึ้น <b>Upload Successful</b> บอร์ดรันโปรแกรม · TERMINAL ขึ้นบรรทัด <code>Checking the pictures on the board...</code> · จอ reTerminal ขึ้นจอบ้านพักผู้สูงอายุ 20 เตียง มีป้าย <b>SIM Set SCENE_IP first</b> (ภาพ)</div>
<div class="tip"><b>SIM</b> แปลว่ายังไม่ต่อ Scene จอใช้ค่าจำลอง · ป้ายประตูทับไอคอนเล็กน้อยบนจอ reTerminal เหมือนในภาพ ไม่ใช่เพราะเราทำผิด · บอร์ดไม่พร้อม: กด <b>Run on Emulator</b> ดูจอเดียวกันบน Emulator (หน้า "โหมด SIM") ได้</div>
</div>
</div>

---

## กิจกรรม 4 (1/3) อ่านการ์ดภารกิจของ Scene แล้วแยกผลสามแบบ

<div class="play">
<div>
<div class="shot"><img src="img/course/myscene-card.webp" alt="แท็บภารกิจ การ์ดภารกิจ ชื่อ บรรทัดเริ่มด้วย และหมายเหตุก่อนเริ่ม กับปุ่มเริ่ม" style="max-height:290px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 ส่วนเครื่องจักรโรงงาน · ใช้ดูหน้าตาการ์ด ชื่อปุ่มของรุ่นใหม่อาจต่างเล็กน้อย</div>
</div>
<div>
<ol class="steps">
<li><span>ใน Scene แผงล่างขวา กดแท็บ <b>ภารกิจ</b> เลือกภารกิจ 1 ข้อ</span></li>
<li><span>อ่านการ์ด: <b>ชื่อภารกิจ</b> · บรรทัด <b>เริ่มด้วย …</b> (เหตุที่ Scene เล่นให้) · หมายเหตุ <b>ก่อนเริ่ม:</b></span></li>
<li><span>จำผลสามแบบ <b>ผ่าน</b> = ทุกข้อที่ตรวจผ่าน · <b>ไม่ผ่าน</b> = บอร์ดตอบไม่ตรงเกณฑ์บางข้อ</span></li>
<li><span><b>ยังตัดสินไม่ได้</b> ไม่ใช่ ไม่ผ่าน แปลว่าการตรวจถูกขัดกลางทาง เช่น กดรีเซ็ต หยุดเวลา หรือเปลี่ยนความเร็ว ให้กดเริ่มใหม่</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> การ์ดภารกิจที่มีชื่อ บรรทัดเริ่มด้วย และก่อนเริ่ม · ตอบได้ว่าผลสามแบบต่างกันอย่างไร</div>
</div>
</div>

<div class="tip">ภารกิจ คือโจทย์ที่หน้างานจำลองตั้งให้บอร์ดตอบ เช่น แรงดันสูงต้องเตือน · คาบ 1 เราเห็นผลของภารกิจถังน้ำมาแล้ว ผลแบบ ไม่ผ่าน กับ ยังตัดสินไม่ได้ จะเจอเมื่อโค้ดตอบไม่ตรงเกณฑ์ หรือกดรีเซ็ตกลางการตรวจ</div>

---

## กิจกรรม 4 (2/3) ต่อ Emulator เข้ากับ Scene ด้วยบ้านโซลาร์ (ไม่แก้โค้ด)

<div class="play">
<div>
<div class="shot"><img src="img/ex/hmi-energy-scene-basic.webp" alt="จอบ้านโซลาร์ใน Emulator" style="max-height:270px"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=hmi-energy-scene-basic" target="_blank"><code>hmi-energy-scene-basic</code></a></div>
</div>
<div>
<ol class="steps">
<li><span>ใน Scene เปิดระบบพลังงาน (บ้านโซลาร์) แผง <b>ต่อบอร์ด</b> (ซ้ายบน) กด <b>วิธีต่อบอร์ดใหม่</b> แล้วกดไอคอน <b>คัดลอก</b> ที่กล่องโค้ด 5 บรรทัด</span></li>
<li><span>ใน IDE เปิด <a href="https://ide.bentoedge.com/?example=hmi-energy-scene-basic" target="_blank"><code>hmi-energy-scene-basic</code></a> ด้วย <b>Open in Python</b></span></li>
<li><span>ลากเลือกบรรทัด 1–5 (<code>SCENE_IP</code> ถึง <code>PLC_PORT</code>) แล้ววางทับ</span></li>
<li><span>กด <b>Run on Emulator</b> Chrome ถามขอเข้าถึงอุปกรณ์ในเครือข่าย กด <b>Allow</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ป้ายบนจอจำลองเปลี่ยนจาก <b>SIM</b> เป็น <b>LIVE</b> และบอร์ดจาก Emulator ขึ้นในแผงต่อบอร์ดของ Scene</div>
</div>
</div>

<div class="tip">วิธีเดียวกับที่ทำในคาบ 1 กับถังน้ำ ต่างที่ไฟล์ · ขั้นเต็มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/HYBRID_th.md" target="_blank">ผสมจริง + จำลอง</a></div>

---

## กิจกรรม 4 (3/3) ดูว่าตัวเลขมาจากไหน แล้วเริ่มภารกิจบ้านโซลาร์

<div class="play">
<div>
<div class="shot"><img src="img/course/myscene-result.webp" alt="ผลภารกิจ ผ่าน ครบทุกข้อ" style="max-height:200px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 ส่วนเครื่องจักรโรงงาน · ตัวอย่างหน้าตาผลภารกิจ ไม่ใช่ผลของบ้านโซลาร์</div>
</div>
<div>
<ol class="steps">
<li><span>ใน Scene กดสวิตช์ <b>แผงช่าง</b> เปิดแผง <b>ข้อความ MQTT</b> ดูคอลัมน์ <b>ที่มา</b> ว่าแถวไหนมาจาก <b>จริง</b> (บอร์ด) แถวไหนมาจาก <b>จำลอง</b> (Scene)</span></li>
<li><span>แท็บ <b>ภารกิจ</b> เลือก <b>แจ้งเตือนอินเวอร์เตอร์ตัดเพราะแรงดันสูง</b> อ่านชื่อ เริ่มด้วย และก่อนเริ่ม</span></li>
<li><span>กด <b>เริ่ม</b> โดยไม่แก้โค้ด และไม่แตะอะไรจนครบเวลา</span></li>
<li><span>อ่านผลและค่าที่ใช้ตัดสิน บอกว่าเป็น ผ่าน ไม่ผ่าน หรือ ยังตัดสินไม่ได้</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> การ์ดภารกิจขึ้นผลพร้อมค่าที่ใช้ตัดสิน และชี้ได้ 1 ค่าบนจอว่ามาจากไหน · ไม่แก้โค้ด ภารกิจนี้ขึ้น <b>ผ่าน</b></div>
</div>
</div>

<div class="tip">ที่มา ตอบคำถามที่หน้างานถามเสมอ "ตัวเลขนี้มาจากเครื่องจริงหรือค่าจำลอง" ก่อนเชื่อตัวเลข</div>

---

## ดูภาพรวม 8 หน้างานของคอร์ส กับบ่อปลา (เลือกจริงคาบ 9–10)

<div class="tiles anim-in" style="grid-template-columns:repeat(5,1fr);gap:10px">
<div class="tile"><img src="img/ex/hmi-industry-scene-basic.webp" alt="จอสายบรรจุขวดในโรงงาน"><b class="t">โรงงาน</b><a href="https://ide.bentoedge.com/?example=hmi-industry-scene-basic" target="_blank"><code>hmi-industry-scene-basic</code></a></div>
<div class="tile"><img src="img/ex/hmi-farm-fish-pond.webp" alt="จอบ่อปลานิล"><b class="t">บ่อปลา *</b><a href="https://ide.bentoedge.com/?example=hmi-farm-fish-pond" target="_blank"><code>hmi-farm-fish-pond</code></a></div>
<div class="tile"><img src="img/ex/hmi-elder-care-scene-basic.webp" alt="จอบ้านพักผู้สูงอายุ"><b class="t">ผู้สูงอายุ</b><a href="https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic" target="_blank"><code>hmi-elder-care-scene-basic</code></a></div>
<div class="tile"><img src="img/ex/hmi-building-scene-basic.webp" alt="จออาคารสำนักงาน"><b class="t">อาคาร</b><a href="https://ide.bentoedge.com/?example=hmi-building-scene-basic" target="_blank"><code>hmi-building-scene-basic</code></a></div>
<div class="tile"><img src="img/ex/hmi-energy-scene-basic.webp" alt="จอบ้านโซลาร์"><b class="t">พลังงาน</b><a href="https://ide.bentoedge.com/?example=hmi-energy-scene-basic" target="_blank"><code>hmi-energy-scene-basic</code></a></div>
<div class="tile"><img src="img/ex/hmi-city-ops-scene-basic.webp" alt="จอศูนย์ปฏิบัติการเมือง"><b class="t">เมือง</b><a href="https://ide.bentoedge.com/?example=hmi-city-ops-scene-basic" target="_blank"><code>hmi-city-ops-scene-basic</code></a></div>
<div class="tile"><img src="img/ex/hmi-pos-scene-basic.webp" alt="จอร้านกาแฟ"><b class="t">ร้านค้า</b><a href="https://ide.bentoedge.com/?example=hmi-pos-scene-basic" target="_blank"><code>hmi-pos-scene-basic</code></a></div>
<div class="tile"><img src="img/ex/hmi-logistics-scene-basic.webp" alt="จอห้องเย็นคลังสินค้า"><b class="t">คลังสินค้า</b><a href="https://ide.bentoedge.com/?example=hmi-logistics-scene-basic" target="_blank"><code>hmi-logistics-scene-basic</code></a></div>
<div class="tile"><img src="img/ex/hmi-security-scene-basic.webp" alt="จอป้อมยามโรงงาน"><b class="t">ความปลอดภัย</b><a href="https://ide.bentoedge.com/?example=hmi-security-scene-basic" target="_blank"><code>hmi-security-scene-basic</code></a></div>
</div>

<div class="cap">* บ่อปลาไม่มีหัว Scene และไม่มี <code>CLIENT</code> ให้แก้เกณฑ์ออกซิเจน <code>LO</code> <code>HI</code> แทน · ภาพจาก BENTO Emulator</div>

---

## ทำงานรวม: วาดแผนที่สี่บทบาท และเลือกเซนเซอร์ Eva ที่แทนค่าในหน้างานของฉัน

<div class="cols">
<div class="c55">
<div class="boss">

**ระดับ 5** · ทำคนเดียว · เล่าให้โค้ชฟัง 60 วินาที

1. เลือกหน้างานจริง 1 ที่
2. วาด 4 กล่อง + ลูกศร บนกระดาษหนึ่งหน้า (ถามตัวเองว่า "ถ้าเน็ตหลุด ใครเดือดร้อนก่อน")
3. เลือกแถวจากหน้าภาพรวม 8 แถวที่ใกล้หน้างานนี้ที่สุด วางภาพหรือชื่อแถวไว้ข้างแผนที่ (รันจริงคาบ 9–10)
4. เลือกเซนเซอร์ Eva 1 ตัวที่แทนค่าหลักของหน้างาน จดลงตารางด้านล่าง

**ผ่านเมื่อ:** แผนที่ครบ 4 กล่อง ทุกกล่องเฉพาะเจาะจง (ไม่ใช่ "วัดค่า" ลอย ๆ) Eva ทำงานที่ทำได้จริงจากกิจกรรม 1 เลือกแถวที่ใกล้หน้างานแล้ว และบอกได้ว่าเซนเซอร์ Eva ตัวไหนแทนค่าอะไรในหน้างานของเรา

</div>
| เซนเซอร์บน Eva Kit | แทนอะไรในหน้างานของฉัน (ตัวอย่าง) |
|---|---|
| ลูกบิด POTEN (0–100) | ค่าจากหัววัด เช่น ออกซิเจนในบ่อปลา (สไลด์บ่อปลาใช้ลูกบิดแทน) |
| เอียงและสั่น (IMU BMI270) | เครื่องจักรสั่นผิดปกติ หรือของที่ถูกเอียง |
| ปุ่มสัมผัส CAPSENSE ซ้าย / ขวา | สวิตช์ ประตูเปิด/ปิด ปุ่มเรียก |
| แถบสัมผัส (slider) | ตัวปรับค่า เช่น ความเร็ว หรือระดับ |
</div>
<div>
<div class="fig">
<svg viewBox="0 0 460 400" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:300px" role="img" aria-label="แบบร่างแผนที่สี่กล่อง">
<rect x="6" y="6" width="448" height="388" rx="10" fill="#fffdf5" stroke="#bcaaa4" stroke-width="2"/>
<g fill="none" stroke-width="3" stroke-dasharray="8 6"><rect x="24" y="24" width="412" height="96" rx="12" stroke="#5e35b1"/><rect x="24" y="150" width="190" height="110" rx="12" stroke="#1e88e5"/><rect x="246" y="150" width="190" height="110" rx="12" stroke="#00897b"/><rect x="100" y="292" width="260" height="84" rx="12" stroke="#ef6c00"/></g>
<g stroke="#90a4ae" stroke-width="3"><path d="M214 205 H246"/><path d="M341 262 L300 292"/><path d="M230 120 V150"/></g>
<g font-size="18" font-weight="700" text-anchor="middle"><text x="230" y="58" fill="#4527a0">Scene: หน้างานมีอะไร</text><text x="119" y="192" fill="#1565c0">Eva Kit</text><text x="341" y="192" fill="#00695c">reTerminal</text><text x="230" y="326" fill="#e65100">Mobile App</text></g>
<g font-size="15" fill="#546e7a" text-anchor="middle"><text x="230" y="88">เครื่อง ถัง ห้อง</text><text x="119" y="222">ติดตรงไหน วัดอะไร</text><text x="341" y="222">ใครดู กดอะไร</text><text x="230" y="354">อยู่ไหน อยากรู้อะไร</text></g>
</svg>
</div>

</div>
</div>

---

## Design Thinking ขั้น 1: Empathize

<div class="dt">

**ใบงาน:** `design-thinking/dt-1-empathize_th.md` · นัดคุยคนหน้างานจริง 1 คน 20–30 นาที ก่อนคาบ 5

</div>

<div class="cols">
<div>

**ถาม "เรื่องที่เกิดจริงครั้งล่าสุด"**
1. เล่าวันทำงานเมื่อวาน ช่วงไหนเหนื่อยสุด
2. ครั้งล่าสุดที่มีอะไรผิดปกติ รู้ได้อย่างไร รู้ช้ากี่นาที
3. ต้องเดินไปดูอะไรเอง วันละกี่รอบ
4. อยู่ไกลหน้างาน อยากรู้อะไรก่อน
5. เคยใช้อุปกรณ์หรือแอปอะไรแล้วเลิกใช้ เพราะอะไร

</div>
<div class="c40">

<div class="warn">

ไม่ถาม "อยากได้อะไร" · จดคำพูดจริงอย่างน้อย 3 ประโยค · **ไม่จดชื่อ เบอร์ หรือสิ่งที่ระบุตัวคนได้** ใช้ "ช่างซ่อมบำรุง โรงงาน A"

</div>

</div>
</div>

---

<!-- video:l0iJ7P2OtkU -->
## ดูวิดีโอ: Empathy

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/l0iJ7P2OtkU" title="Empathy" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>Empathy</b><br>ช่อง IDEO.org · ราว 1 นาที<br><a href="https://www.youtube.com/watch?v=l0iJ7P2OtkU" target="_blank" rel="noopener">youtube.com/watch?v=l0iJ7P2OtkU</a></p>
<p><b>ดูอะไร:</b> ดูว่าการเข้าใจผู้ใช้ทำได้ด้วยการไปเห็น ไปฟัง ไม่ใช่เดาเอาเอง</p>
<p><b>ดูแล้วตอบ:</b> ถ้าได้คุยกับคนคุมเครื่องจักร 5 นาที คำถามแรกที่เราจะถามคืออะไร</p>
</div>
</div>

---

<!-- /video:l0iJ7P2OtkU -->

<!-- video:ldYzbV0NDp8 -->
## ดูวิดีโอ: What is Design Thinking? | IDEO U

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/ldYzbV0NDp8" title="What is Design Thinking? | IDEO U" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>What is Design Thinking? | IDEO U</b><br>ช่อง IDEO U · ราว 2 นาที<br><a href="https://www.youtube.com/watch?v=ldYzbV0NDp8" target="_blank" rel="noopener">youtube.com/watch?v=ldYzbV0NDp8</a></p>
<p><b>ดูอะไร:</b> ฟังว่า Design Thinking เริ่มจากคน ไม่ได้เริ่มจากเทคโนโลยี</p>
<p><b>ดูแล้วตอบ:</b> ก่อนเลือกเซนเซอร์หรือบอร์ด เราต้องรู้อะไรเกี่ยวกับผู้ใช้หน้างานบ้าง</p>
</div>
</div>

---

<!-- /video:ldYzbV0NDp8 -->

## ความสามารถเพิ่มเติม (ไม่บังคับ) ทำเพิ่มถ้าเสร็จเร็ว

<div class="cols">
<div>
<div class="shot"><img src="img/ex/aiot-s01-10-board-knows-itself.webp" alt="จอบอร์ดตอบว่ามี LED 3 ดวง ปุ่ม 1 ปุ่ม และ machine ไม่มีคำสั่งใดบ้าง"></div>
<div class="credit">ภาพจาก BENTO Emulator</div>
</div>
<div>
<div class="quest"><b class="lv">เพิ่มเติม 2</b> ถามบอร์ดว่ามีอะไร · ส่ง <a href="https://ide.bentoedge.com/?example=aiot-s01-10-board-knows-itself" target="_blank"><code>aiot-s01-10-board-knows-itself</code></a> ลงบอร์ด<br><b>ควรเห็น:</b> บอกได้ว่า LED กี่ดวง ปุ่มกี่ปุ่ม และ <code>machine</code> ของบอร์ดนี้ไม่มีคำสั่งไหนที่โค้ดจากเน็ตชอบเรียก</div>
<div class="quest"><b class="lv">เพิ่มเติม 1</b> ทุกเซนเซอร์ในคำสั่งเดียว (หน้าถัดไป) · เอียงบอร์ดดูมุมบนหน้าปัดได้ด้วย <a href="https://ide.bentoedge.com/?example=dash-tilt-angle" target="_blank"><code>dash-tilt-angle</code></a></div>
<div class="quest"><b class="lv">เพิ่มเติม 9</b> ลูกบิดเลือกสี (ถ้าบอร์ดพร้อม) · <a href="https://ide.bentoedge.com/?example=ui-potentiometer-rgb" target="_blank"><code>ui-potentiometer-rgb</code></a> <b>ควรเห็น:</b> สีหมุนตามลูกบิด และบรรทัด <code>Hue=… RGB(…)</code> ในช่อง TERMINAL ทุกวินาที (ไม่แสดงเลขดิบของลูกบิด) · ไม่พบลูกบิด โปรแกรมกวาดสีจำลองให้ · บอร์ดยังไม่พร้อม กด Run on Emulator แล้วหมุนลูกบิดในแผง HW</div>
</div>
</div>

---

## เพิ่มเติม 1 (ไม่บังคับ) ขยับเซนเซอร์ Eva ทุกตัว แล้วจดว่าค่าไหนเปลี่ยน

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-s01-12-every-sense-at-once.webp" alt="จอแสดงค่า IMU CapSense ลูกบิด และตัวนับรอบ" style="max-height:250px"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=aiot-s01-12-every-sense-at-once" target="_blank">aiot-s01-12-every-sense-at-once</a></div>

| ทำอะไรกับบอร์ด | ค่าไหนขยับ | ก่อน → หลัง |
|---|---|---|
| วางราบ → ตะแคง | | |
| แตะปุ่มสัมผัสซ้าย / ขวา | | |
| เลื่อนนิ้วบนแถบ · หมุนลูกบิด | | |

</div>
<div>
<p><b>เปิด</b> <a href="https://ide.bentoedge.com/?example=aiot-s01-12-every-sense-at-once" target="_blank"><code>aiot-s01-12-every-sense-at-once</code></a> ในแท็บที่ขึ้น <b>Connected</b> (<b>Examples</b> → <b>Search examples...</b> → การ์ด → <b>Open in Python</b>)</p>
<ol class="steps">
<li><span>บรรทัด 24 แก้เป็น <code>RUN_MS = 120000</code> (เดิมเดินแค่ 30 วินาที)<br>กด <b>Program to Device</b><br>รอค่าชุดแรกขึ้นบนจอ Eva (อาจถึงราว 13 วินาที)</span></li>
<li><span>เอียงบอร์ด แตะแผ่นสัมผัส เลื่อนนิ้ว หมุนลูกบิด ทีละอย่าง ดูค่าที่ขยับบนจอ<br>กรอกตารางทีละแถว (จอขึ้น "จบแล้ว" ก่อนกรอกเสร็จ ให้กด <b>Program to Device</b> อีกครั้ง)</span></li>
</ol>
<div class="see"><b>ผ่านเมื่อ</b> ตารางครบด้วยเลขจริงจากบอร์ด และบอกได้ว่าค่าไหนบนจอขยับเมื่อเราทำอะไรกับบอร์ด</div>
</div>
</div>

<div class="tip"><b>ทำไมต้องจดตาราง</b> ค่าที่ขยับในตารางนี้ คือค่าชนิดเดียวกับที่อุปกรณ์จริงในหน้างานของเราจะส่ง ถามตัวเองว่าค่าไหนพอจะแทนระดับน้ำได้ งานรวมให้เลือกว่าตัวไหนแทนอะไร · ① <code>OSError</code> ช่วงแรกหลังรีเซ็ตเป็นเรื่องปกติ ไฟล์ดักไว้แล้ว ② <code>az</code> ราว 9.8 คือแรงโน้มถ่วงตอนวางราบ ③ บน Eva ไม่ต้องเรียก <code>sensors.init()</code></div>

---

## เพิ่มเติม 3 (ไม่บังคับ) ส่งไฟกะพริบลงบอร์ด 5 นาที

<div class="play">
<div>
<div class="shot"><img src="img/ex/blink-led.webp" alt="แผงฮาร์ดแวร์จำลอง ไฟ RGB ติด" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=blink-led" target="_blank">blink-led</a></div>
</div>
<div>
<p><b>ก่อนเริ่ม</b> แท็บ IDE ต้องขึ้น <b>Connected</b> เปิดตัวอย่างด้วย <b>Examples</b> → <b>Search examples...</b> → การ์ด → <b>Open in Python</b></p>
<ol class="steps">
<li><span>เปิด <a href="https://ide.bentoedge.com/?example=blink-led" target="_blank"><code>blink-led</code></a><br>กด <b>Run on Emulator</b><br>ดูไฟ RGB ในแผง Virtual Hardware Console (ไม่ขึ้นเอง กด <b>HW</b>) สลับ 10 ครั้งราว 5 วินาทีแล้วจบ</span></li>
<li><span>กด <b>Program to Device</b> (ถามว่าแทนที่โปรแกรมเดิมไหม กด <b>Replace</b> ถามครั้งแรกเท่านั้น ครั้งต่อไปในคาบเดียวกันไม่ถามอีก)<br>รอจนแถบความคืบหน้าจบ<br>ดูไฟสีน้ำเงินบนบอร์ดจริงกะพริบ</span></li>
</ol>
<div class="see"><b>ผ่านเมื่อ</b> ไฟสีน้ำเงินบนบอร์ดจริงกะพริบ (ข้อถัดไปอยู่หน้าต่อไป) อยากให้เร็วขึ้น แก้ <code>0.5</code> เป็น <code>0.1</code> ที่บรรทัด 12 แล้วกด Program to Device ใหม่</div>
</div>
</div>

<div class="tip">ปุ่ม Program to Device สีเทา แปลว่ายังไม่ Connect กด <b>Connect</b> (ขวาบน) ก่อน หรือถามเพื่อนข้าง ๆ</div>

---

## เพิ่มเติม 4 (ไม่บังคับ) หาข้อความที่ขึ้นในสามที่ 5 นาที

<div class="play">
<div>
<div class="shot"><img src="img/ex/aiot-s01-01-first-line.webp" alt="จอ Playground ขึ้นบรรทัดแรกบนจอบอร์ด" style="max-height:260px"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=aiot-s01-01-first-line" target="_blank">aiot-s01-01-first-line</a></div>
</div>
<div>
<ol class="steps">
<li><span>เปิด <a href="https://ide.bentoedge.com/?example=aiot-s01-01-first-line" target="_blank"><code>aiot-s01-01-first-line</code></a> (<b>Examples</b> → <b>Search examples...</b> → การ์ด → <b>Open in Python</b>)</span></li>
<li><span>แตะการ์ด <b>Playground</b> บนจอบอร์ด</span></li>
<li><span>กด <b>Program to Device</b> (ถามว่าแทนที่ กด <b>Replace</b> ครั้งแรกเท่านั้น)<br>รอจนแถบความคืบหน้าจบ</span></li>
<li><span>แตะปุ่ม <b>Console</b> สีเขียวมุมขวาล่างของจอบอร์ด</span></li>
</ol>
<div class="see"><b>ผ่านเมื่อ</b> ชี้ได้ว่าข้อความขึ้นที่ ① ป้ายบนจอ ② ลิ้นชัก Console บนจอบอร์ด ③ ช่อง TERMINAL ของ BENTO IDE</div>
</div>
</div>

<div class="tip">จอดำหรือเงียบ ให้แตะการ์ด Playground ก่อน แล้วกด Program to Device ใหม่</div>

---

## เพิ่มเติม 5 (ไม่บังคับ) อ่านโค้ดสามจุดที่ต้องอธิบายได้

<div class="cols">
<div>

```python
# blink-led
import gpio
import time
for i in range(10):
    gpio.led(2).toggle()   # ① ติดเป็นดับ ดับเป็นติด
    time.sleep(0.5)        # แก้เป็น 0.1 ได้
```

```python
# aiot-s01-01-first-line (ย่อ)
say = ui.Label("กำลังพิมพ์ลงลิ้นชัก Console...",
               x=24, y=56, color=COL_ACCENT, value=24)
ui.poll()                  # ปลายทาง 1 ป้ายบนจอ
lcd.clear()
lcd.print("สวัสดี บอร์ด PSoC Edge")  # ② ปลายทาง 2
print("บรรทัดนี้อยู่บนคอม ไม่ได้อยู่บนจอบอร์ด")  # ปลายทาง 3
```

</div>
<div>

```python
# tiny-tank หัวไฟล์
SCENE_IP = ""   # ③ ว่าง = โหมด SIM ไม่ต่อใคร
BROKER = SCENE_IP
BROKER_PORT = 1884
PLC_HOST = SCENE_IP
PLC_PORT = 5020
PREFIX = "tiny/"
# ^ 5 บรรทัดบน วางทับจาก Scene
BROKER_USER = ""   # ว่าง = ต่อ Scene แบบเดิม ไม่ล็อกอิน
BROKER_PASS = ""   # ใส่เมื่อต่อ broker.bentoedge.com เท่านั้น
# ... 
```

<div class="anim-in">
<p>① <code>gpio.led(2)</code> คือไฟ RGB ที่มีให้เห็นบนทุกบอร์ด บน Eva Kit ติดเป็นสีน้ำเงิน</p>
<p>② <code>lcd.print</code> ไปลิ้นชัก Console บนจอ ส่วน <code>print</code> ไปช่อง TERMINAL ของ IDE บนคอม</p>
<p>③ <code>SCENE_IP</code> ว่างจึงขึ้นป้าย SIM ไม่ต้องแก้อะไรในหัวไฟล์</p>
</div>

</div>
</div>

---

## เพิ่มเติม 6 (ไม่บังคับ) จอบรรยากาศ: Ambient บน Emulator และบนบอร์ด

<div class="play">
<div>
<div class="shot"><img src="img/ex/hmi-ambient-evening.webp" alt="จอหน้าต่างยามเย็น นาฬิกาใหญ่ คำบรรยายสองภาษา ปุ่มโคมไฟ"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=hmi-ambient-evening" target="_blank">hmi-ambient-evening</a> (ภาพอื่น: <a href="https://ide.bentoedge.com/?example=hmi-ambient-neon" target="_blank">hmi-ambient-neon</a>, <a href="https://ide.bentoedge.com/?example=hmi-ambient-dune" target="_blank">hmi-ambient-dune</a>)</div>
</div>
<div>
<p><b>ก่อนเริ่ม</b> แท็บ IDE ต้องขึ้น <b>Connected</b> เปิดตัวอย่างด้วย <b>Examples</b> → <b>Search examples...</b> → การ์ด → <b>Open in Python</b></p>
<ol class="steps">
<li><span>เปิด <a href="https://ide.bentoedge.com/?example=hmi-ambient-evening" target="_blank"><code>hmi-ambient-evening</code></a><br>อ่านบรรทัด 1 <code>SCENE_IP = ""</code> แล้วปล่อยว่างไว้</span></li>
<li><span>กด <b>Run on Emulator</b><br>แตะไอคอนโคมไฟบนจอจำลอง</span></li>
<li><span>กด <b>Program to Device</b> (ถามว่าแทนที่ กด <b>Replace</b> ครั้งแรกเท่านั้น) รอจนจอ Eva ขึ้นภาพ<br>แตะโคมไฟบนจอ Eva<br>ดู LED ดวงจริงบนบอร์ด</span></li>
<li><span>แก้ประโยคไทยในแถวหนึ่งของ <code>LINES</code> (บรรทัด 63–65) เป็นประโยคของตัวเอง<br>กด <b>Program to Device</b> อีกครั้ง<br>หมุนลูกบิดบนบอร์ดจนประโยคนั้นขึ้นจอ</span></li>
</ol>
<div class="see"><b>ผ่านเมื่อ</b> จอ Eva Kit ขึ้นภาพเต็มจอ แตะโคมไฟแล้ว LED บนบอร์ดเปิด/ปิดตาม และประโยคที่แก้ขึ้นจอเมื่อหมุนลูกบิด</div>
</div>
</div>

<div class="tip">① <code>SCENE_IP</code> ว่างไว้ถูกแล้ว ② ทุกแถวใน <code>LINES</code> มีสองภาษา (ไทย, อังกฤษ) ③ Eva ไม่มี SHT40 อุณหภูมิบนจอจึงเป็นค่าจำลอง</div>

---

## เพิ่มเติม 7 (ไม่บังคับ) Smart HMI ตัวแรกของแถวที่ฉันสนใจ: โหมด SIM

<div class="play">
<div>
<div class="shot"><img src="img/ex/hmi-elder-care-scene-basic.webp" alt="จอบ้านพักผู้สูงอายุในโหมด SIM"></div>
<div class="credit">ภาพจาก BENTO Emulator · แถวผู้สูงอายุ คำว่า SIM อยู่ในการ์ดสองใบ มุมซ้ายล่างเป็นไอคอน Wi-Fi กับ "…ต่อ"</div>
</div>
<div>
<p><b>ก่อนเริ่ม</b> แท็บ IDE ต้องขึ้น <b>Connected</b> เปิดแถวที่เลือกจากหน้าก่อนด้วย <b>Examples</b> → <b>Search examples...</b> → การ์ด → <b>Open in Python</b> (แถว <b>โรงงาน</b> เป็นตัวอย่าง Modbus ใช้กับ Dev Kit หรือ reTerminal บอร์ด Eva ค้นไม่เจอ ให้เลือก Dev Kit ในตัวกรองบอร์ด หรือเปิดด้วยลิงก์)</p>
<ol class="steps">
<li><span>กด <b>Run on Emulator</b><br>ดูคำว่า <b>SIM</b> ในการ์ดสองใบ (บรรทัดโมเดลกับบรรทัดอุปกรณ์) และค่าจำลองที่ขยับ</span></li>
<li><span>หาบรรทัด <code>CLIENT = "..."</code> ใต้ <code># ===== ตั้งค่า =====</code><br>แก้ให้ลงท้ายด้วยเลขโต๊ะ เช่น <code>"bento-care-basic-07"</code></span></li>
<li><span>กด <b>Program to Device</b> (ถามว่าแทนที่ กด <b>Replace</b> ครั้งแรกเท่านั้น)<br>รอจนจอ Eva ขึ้นหน้างานของแถวที่เลือก คำว่า SIM อยู่ในการ์ดสองใบ</span></li>
<li><span>จด 3 อย่างที่จอให้คนหน้างานเห็น<br>จด 1 ปุ่มที่กดได้</span></li>
</ol>
<div class="see"><b>ผ่านเมื่อ</b> บอร์ดรันแถวที่เลือก มีคำว่า SIM ในการ์ดสองใบ และตอบได้ว่า "ถ้าใส่ SCENE_IP แล้ว จอนี้จะไปฟังข้อมูลจากใคร"</div>
</div>
</div>

<div class="tip">① ข้อความ SIM ถูกแล้วสำหรับวันนี้ เราต่อ Scene จริงคาบ 9 ② <code>CLIENT</code> อยู่ใต้ <code># ===== ตั้งค่า</code> ③ ถามโค้ชว่าแถวไหนเหมาะกับสายงานของเรา</div>

---

## เพิ่มเติม 8 (ไม่บังคับ) เลือกภารกิจของแถวตัวเอง แล้วอ่านภารกิจ

<div class="cols"><div class="c40"><div class="quest"><b class="lv">หน้างานของกลุ่ม</b> รู้ว่ากลุ่มของเราใช้ระบบไหนใน Scene และภารกิจของฉันคืออะไร<br><b>ทำ:</b> 1) เลือกกลุ่มของเราจากตารางในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/MY_SCENE_th.md" target="_blank">สนามของฉัน</a> 2) ใน Scene เปิดระบบของกลุ่ม แผงล่างขวากดแท็บ <b>ภารกิจ</b> 3) เลือกภารกิจ 1 ข้อ อ่านชื่อ บรรทัด <b>เริ่มด้วย …</b> และหมายเหตุ <b>ก่อนเริ่ม:</b> 4) ใน IDE เปิดตัวอย่างของกลุ่ม (ตัวอย่างบน Eva Kit ในตาราง) ด้วย <b>Open in Python</b> 5) ในแผง <b>OUTLINE</b> ทางขวาของตัวแก้โค้ด คลิก <code>on_&lt;id ของภารกิจ&gt;()</code> 6) วาง 5 บรรทัดจากแผง <b>ต่อบอร์ด</b> ทับบรรทัด 1–5 แล้วกด <b>Run on Emulator</b> (วิธีเดียวกับกิจกรรม 4 ข้อ 4) 7) ก่อนส่งลงบอร์ด คืน <code>SCENE_IP = ""</code> แล้วกด <b>Program to Device</b> ให้ Eva Kit รันโหมด SIM<br><b>ผ่านเมื่อ:</b> ภาพแท็บภารกิจที่เลือก และชื่อฟังก์ชัน <code>on_&lt;id ของภารกิจ&gt;()</code> ที่ตอบภารกิจนั้น<br>เลือกภารกิจของแถวเรา ไม่ใช่ <code>first_fill</code> ที่ทำไปแล้วในคาบ 1 ตัวอย่างระดับ basic ของทั้ง 8 แถว ไม่แก้โค้ดแล้วภารกิจขึ้น <b>ผ่าน</b></div></div>
<div>
<div class="shot"><img src="img/course/myscene-card.webp" alt="แท็บภารกิจ การ์ดม่านแสงถูกบัง เครื่องอัดต้องหยุด บรรทัดเริ่มด้วย และหมายเหตุก่อนเริ่ม กับปุ่มเริ่ม" style="max-height:215px"></div>
<div class="duo"><figure><img src="img/course/myscene-board.webp" alt="แผงต่อบอร์ดขึ้นบอร์ด bento-mc-mid ต่ออยู่" style="max-height:150px"></figure><figure><img src="img/course/myscene-result.webp" alt="ผลภารกิจ ผ่าน ครบทุกข้อใน 1 นาที 0 วินาที" style="max-height:150px"></figure></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 ส่วนเครื่องจักรโรงงาน ① การ์ดภารกิจ: อ่านชื่อ บรรทัดเริ่มด้วย และก่อนเริ่ม ② บอร์ดจาก Emulator ขึ้นในแผงต่อบอร์ด ③ ผลหลังกดเริ่ม</div></div>
</div></div>

---

<!-- clip:begin -->
## คลิปประจำสัปดาห์ที่ 2: คลิปความรู้

<div class="clip"><b>โค้ชสุ่มให้คุณ 1 หัวข้อจากการ์ดข้างล่าง</b> ทำคลิป ยาวไม่เกิน 2:00 นาที · แนะนำแนวตั้ง 9:16 (แนวนอนก็ได้) อธิบายให้เพื่อนเข้าใจ แล้วส่งที่ space.bentoedge.com ส่งก่อนคาบ 3 หัวข้อหนึ่งมีคนได้ 3–4 คนรวมคุณ จึงต้องยกตัวอย่างจากหน้างานของตัวเอง คลิปจะได้ไม่ซ้ำกัน</div>

<div class="cards clipcards anim-in">
<div class="card" style="background:#124e78"><b>a1 จอหน้างาน (HMI) ในที่ทำงานจริงโชว์อะไร และทำไมต้องมี</b>หาตัวอย่างจอหน้างานจริง 1 ที่ เช่น โรงงาน ฟาร์ม หรือโรงพยาบาล ดูว่าจอโชว์อะไร ใครเป็นคนมอง ถ้าไม่มีจอนี้จะเกิดอะไรขึ้น แล้วเทียบกับจอ reTerminal ที่เรามี<span class="where">อ่านที่ สไลด์ "reTerminal คือจอหน้างาน" และกิจกรรม 3</span></div>
<div class="card" style="background:#6a1b9a"><b>a2 อุปกรณ์ภาคสนามกับจอหน้างาน: ทำไมแยกเป็นสองตัว</b>หาว่าระบบจริงวางอุปกรณ์วัดไว้ใกล้เครื่องและวางจอไว้ให้คนมอง ทำไมไม่รวมเป็นกล่องเดียว แล้วเทียบกับ Eva Kit และ reTerminal<span class="where">อ่านที่ สไลด์ "Eva Kit คืออุปกรณ์ภาคสนาม" และ "สี่ชิ้นของระบบ"</span></div>
<div class="card" style="background:#00695c"><b>a3 SIM กับ LIVE: ทำไมลองกับค่าจำลองก่อนต่อเครื่องจริง</b>หาตัวอย่างในงานจริงที่ทดสอบกับค่าจำลองก่อนต่อของจริง เช่น จำลองโรงงาน จำลองระบบไฟ ว่าช่วยลดความเสี่ยงอย่างไร แล้วเล่าว่าป้าย SIM กับ LIVE บนจอของเราบอกอะไร<span class="where">อ่านที่ สไลด์ "โหมด SIM คือจอที่ยังไม่ต่อกับใคร" และกิจกรรม 4</span></div>
<div class="card" style="background:#bf360c"><b>a4 เซนเซอร์ของหน้างานที่คุณสนใจ: วัดอะไร และ Eva ตัวไหนแทนได้</b>เลือกหน้างาน 1 ที่ หาว่าจริง ๆ ใช้เซนเซอร์ชนิดไหน วัดค่าอะไร ช่วงค่าเท่าไร แล้วเลือกว่าลูกบิดหรือแถบสัมผัสของ Eva ตัวไหนใช้แทนในห้องเรียนได้ดีที่สุด และแทนไม่ได้ตรงไหน<span class="where">อ่านที่ กิจกรรม 1 กับ "งานรวม" และข้อเพิ่มเติม 1</span></div>
</div>

<div class="tip"><b>เล่า 3 เรื่อง</b> ① มันคืออะไร ② มีประโยชน์อย่างไร ③ เทคนิคง่าย ๆ ที่ช่วยให้เข้าใจ เช่น เปรียบเทียบกับของใกล้ตัว<br>ห้ามมีรหัส Wi-Fi รหัสผ่าน หรือข้อมูลส่วนตัวของคนอื่น <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/clips/README_th.md" target="_blank">อ่านกติกาเต็ม</a></div>

---

<!-- clip:end -->

<!-- video:RfhgL6lJMj0 -->
## การบ้าน ดูวิดีโอ: IoT- Internet of Things : เรามาถึงจุดนี้ได้ยังไง

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/RfhgL6lJMj0" title="IoT- Internet of Things : เรามาถึงจุดนี้ได้ยังไง" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>IoT- Internet of Things : เรามาถึงจุดนี้ได้ยังไง</b><br>ช่อง กสทช. / NBTC Thailand · ราว 5 นาที<br><a href="https://www.youtube.com/watch?v=RfhgL6lJMj0" target="_blank" rel="noopener">youtube.com/watch?v=RfhgL6lJMj0</a></p>
<p><b>ดูอะไร:</b> เก็บภาพรวมว่าอุปกรณ์ เครือข่าย และแอป ต่อกันเป็นระบบ IoT ได้อย่างไร</p>
<p><b>ดูแล้วตอบ:</b> ในระบบของคอร์สนี้ ชิ้นไหนคืออุปกรณ์หน้างาน ชิ้นไหนคือจอ HMI และชิ้นไหนคือแอปมือถือ</p>
</div>
</div>

---

<!-- /video:RfhgL6lJMj0 -->

## สรุปท้ายคาบ (5 นาที)

<div class="cols">
<div>

```
s02 | กิจกรรม _ | มั่นใจ _/5 | ติด: ___ | ต่อไป: ___
```

**เมื่อจบคาบนี้**

<ol class="anim-in">
<li>ฉันหมุนลูกบิดหรือแตะแถบสัมผัสของ Eva แล้วเห็นตัวเลขบนจอเปลี่ยนตามมือฉัน</li>
<li>ฉันเห็นว่ากฎสูง-ต่ำของถังน้ำในคาบ 1 กับเครื่องตีน้ำในบ่อปลาเป็นกฎเดียวกัน และเปลี่ยนเกณฑ์แล้วทำนายผลได้</li>
<li>ฉันรู้ว่า reTerminal ใช้ BENTO IDE ตัวเดิม เปลี่ยนแค่การ์ดบอร์ด และจับคู่ด้วย PIN 6 หลัก</li>
<li>ฉันอ่านการ์ดภารกิจของ Scene แยกผล ผ่าน ไม่ผ่าน ยังตัดสินไม่ได้ ได้ และบอกได้ว่าตัวเลขมาจากจริงหรือจำลอง</li>
</ol>

</div>
<div class="c40">

<div class="goal">

**ก่อนคาบ 3**
- ส่งคลิปสัปดาห์ที่ 2 ที่ space.bentoedge.com
- นัดคนหน้างานที่จะสัมภาษณ์
- ลอง [`aiot-s01-11-lights-and-a-button`](https://ide.bentoedge.com/?example=aiot-s01-11-lights-and-a-button) ใน BENTO Emulator

</div>

</div>
</div>

---

<!-- _class: sec -->

# เจอกันคาบ 3

<div class="lead">คาบหน้า: อ่านปุ่ม สัมผัส ลูกบิด IMU ไมค์ บน Eva Kit และเขียนลูปเดียวที่ทำหลายงานต่างรอบเวลา</div>

<div class="chal"><b>การบ้านท้าทาย:</b> หาให้เจอว่าไฟดวงไหนบน Eva Kit ชื่อในโค้ดไม่ตรงกับสีจริง</div>
