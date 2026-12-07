---
marp: true
theme: default
paginate: true
transition: fade
header: "[หน้าหลักคอร์ส](../index.html#s09)"
title: "คาบที่ 9 เป็นผู้ใช้ BENTO Scene: Embedded Systems Integration"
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

![bg right:44% vertical contain](img/ex/hmi-industry-scene-basic.webp)
![bg contain](img/guide/rb_reterminal_local_08.webp)

# คาบ 09 ลงมือจริง: เป็นผู้ใช้ BENTO Scene

## ดูหน้างานก่อน แล้วค่อยต่อบอร์ด

> **Scene กดให้เสียได้ ไม่มีอะไรพังจริง แต่บอร์ดได้ข้อความแบบเดียวกับตอนเครื่องเสียจริง**

<span class="dev scene">BENTO Scene</span> <span class="dev ret">reTerminal</span> <span class="dev eva">Eva Kit</span> (ความสามารถเพิ่มเติม)

Embedded Systems Integration · คาบ 9 / 15

---

## วันนี้เราจะได้อะไร

| ภาพ | วันนี้ทำอะไร | ใช้จริงที่ไหน |
|---|---|---|
| <img src="img/guide/m_tiny_06_run_a_fault_th_dark.webp" alt="Scene ถังน้ำเล็ก เหตุปั๊มค้างทำงาน ปุ่มเหตุสีแดง" style="height:38px;filter:none"> | **โค้ชสาธิต เล่นเหตุปั๊มค้างบนถังน้ำเล็ก** · `tiny-tank` · ภารกิจ `first_fill` | ช่างเฝ้าถังน้ำเห็นว่าปั๊มไม่เดินก่อนน้ำหมด |
| <img src="img/ex/hmi-industry-scene-basic.webp" alt="จอสายบรรจุขวดของ hmi-industry-scene-basic" style="height:38px;filter:none"> | **กิจกรรม 1 เปิดหน้างานของสายฉัน** · เช่น `hmi-industry-scene-basic` | ผู้คุมสายบรรจุขวดดูทั้งสายในหน้าเดียว |
| <img src="img/guide/m_tiny_05_watch_the_mqtt_log_th_dark.webp" alt="แผงข้อความ MQTT และแผงเหตุขัดข้องของ Scene" style="height:38px;filter:none"> | **กิจกรรม 2 เล่นเหตุขัดข้องแล้วรีเซ็ต** · เหตุของสายตัวเอง | ซ้อมรับมือเครื่องเสียโดยไม่ต้องรอให้เสียจริง |
| <img src="img/course/s09-mission-air-low-pass.webp" alt="การ์ดภารกิจ air_low ขึ้น Pass every check held" style="height:38px;filter:none"> | **กิจกรรม 3 อ่านภารกิจที่ Scene ตรวจให้** · เช่น `air_low` `med_cabinet` | ใบตรวจรับงาน: ระบบต้องแจ้งเตือนภายในเวลาที่กำหนด |
| <img src="img/course/s08-pair-join.webp" alt="การ์ดบอร์ดขอเข้าร่วมและปุ่มรับเข้า" style="height:38px;filter:none"> | **กิจกรรม 4 ดูโค้ชจับคู่ reTerminal กับ Scene** (Emulator สำรอง) | ช่างลงทะเบียนจอหน้างาน รับเฉพาะเครื่องที่ผู้ดูแลกดรับเข้า |
| <img src="img/course/rt_board_hmi-elder-care-scene-basic.webp" alt="จอบ้านพักผู้สูงอายุของ hmi-elder-care-scene-basic บน reTerminal" style="height:38px;filter:none"> | **งานรวม ส่งจอ `hmi-<ชุด>-scene-basic` ลง reTerminal แล้วต่อ Scene ให้ป้ายขึ้น LIVE** · เช่น ภารกิจ `med_cabinet` | จอเคาน์เตอร์พยาบาลเตือนตู้ยาเปิดค้าง |
| <img src="img/ex/hmi-farm-fish-pond.webp" alt="จอบ่อปลาอัจฉริยะ ค่าออกซิเจนจำลอง" style="height:38px;filter:none"> | **เพิ่มเติม (Eva Kit) เปิดจอบ่อปลา** · `hmi-farm-fish-pond` ไม่ต่อ Scene | ฟาร์มปลาเฝ้าออกซิเจนในน้ำและสั่งเครื่องตีน้ำ |

<div class="timeline">
<div style="flex:20;background:#546e7a"><b>0:00</b>คลิปเพื่อน<br>+ ถามสด</div>
<div style="flex:30;background:#5e35b1"><b>0:20</b>โค้ชสาธิต<br>ปูพื้น + ลองเล่น</div>
<div style="flex:45;background:#1e88e5"><b>0:50</b>กิจกรรม 1–2<br>เปิด · เล่นเหตุ</div>
<div style="flex:10;background:#ff9f1c"><b>1:35</b>พัก</div>
<div style="flex:35;background:#00897b"><b>1:45</b>กิจกรรม 3–4<br>ภารกิจ · จับคู่</div>
<div style="flex:15;background:#c62828"><b>2:20</b>งานรวม<br>LIVE</div>
<div style="flex:10;background:#f9a825"><b>2:35</b>DT</div>
<div style="flex:15;background:#37474f"><b>2:45</b>สรุป<br>ท้ายคาบ</div>
</div>

<div class="credit">ภาพจาก BENTO Scene 0.7.3 (Emulator) BENTO Emulator และจอ reTerminal จริง (แถวงานรวม) · ทุกขั้นที่ใช้บอร์ดมี Emulator สำรอง · ใบงาน sessions/s09-scene-user/README.md</div>


---

## เริ่มตรงไหนดี เลือกประตูที่ถนัด

<div class="trio anim-in">
<figure><img src="img/ex/hmi-industry-scene-basic.webp" alt="จอ hmi-industry-scene-basic ป้าย SIM ยังไม่ต่อ Scene"><figcaption style="font-size:.8em"><b>ลงมือก่อน</b> เปิด <a href="https://ide.bentoedge.com/?example=hmi-industry-scene-basic" target="_blank"><code>hmi-industry-scene-basic</code></a> กด <b>Open in Python</b> แล้วกด <b>Run on Emulator</b> ได้เลย ยังไม่มี Scene ก็ขึ้นป้าย SIM</figcaption></figure>
<figure><img src="img/guide/farm_main_tech.webp" alt="หน้าต่าง BENTO Scene ระบบฟาร์มผัก เปิดแผงช่างครบ"><figcaption style="font-size:.8em"><b>อ่านหลักก่อน</b> อ่านหน้า "ปุ่มและแผงของ Scene" หน้าเดียวพอ แล้วค่อยเริ่มกิจกรรม 1</figcaption></figure>
<figure><img src="img/guide/rb_reterminal_local_08.webp" alt="จอ reTerminal ขึ้น LIVE"><figcaption style="font-size:.8em"><b>ดูตัวอย่างก่อน</b> ปลายทางของวันนี้: จอ reTerminal ขึ้น LIVE (ภาพนี้คือระบบสภาพอากาศ ของคุณเป็นจอของสายตัวเอง)</figcaption></figure>
</div>

<div class="tip">หน้าโค้ดวันนี้ติดเลข ① ② ③ ไว้ที่ 3 บรรทัดสำคัญ ชี้ให้เพื่อนดูได้ว่าแต่ละบรรทัดทำอะไร</div>

<div class="no">ติดแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย</div>

---

## ทำไมต้องมีหน้างานจำลอง

<div class="cols">
<div class="c55">
<div class="shot fit"><img src="img/guide/ep_tiny_tank_tank_low.webp" alt="ถังน้ำเล็กตอนเหตุถังน้ำเกือบหมดทำงาน การ์ดถังเป็นสีแดง"></div>
<div class="credit">ภาพจาก BENTO Scene · เหตุ "ถังน้ำเกือบหมด" ทำงาน การ์ดถังเป็นสีแดง</div>
</div>
<div>

ช่วงที่ 1 บอร์ดคุยกับโบรกเกอร์ห้องเรียน ค่าที่ส่งเราแต่งเอง หน้างานจริงมีเครื่องจักร PLC และคน และ**เสียได้ทุกเมื่อ**

Scene จำลองหน้างานไว้บนโน้ตบุ๊ก เรากดให้เสียได้ทุกสัปดาห์

<div class="think"><b>คิดก่อน:</b> ถ้า IoT App ของเราจากคาบ 8 ไปติดที่หน้างานจริงพรุ่งนี้ อะไรจะพังก่อน</div>

<div class="warn">ทุกค่าใน Scene เป็นค่าจำลอง ตัวอย่างทุกตัวเป็นงานสาธิตการสอน ไม่ใช่ระบบควบคุมหรืออุปกรณ์การแพทย์จริง</div>

</div>
</div>

---

<!-- video:CeTfBwwy4p4 -->
## ดูวิดีโอ: Digital Twins vs. Simulations – What’s the Difference?

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/CeTfBwwy4p4" title="Digital Twins vs. Simulations – What’s the Difference?" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>Digital Twins vs. Simulations – What’s the Difference?</b><br>ช่อง IMAGINiT Technologies · ราว 2 นาที<br><a href="https://www.youtube.com/watch?v=CeTfBwwy4p4" target="_blank" rel="noopener">youtube.com/watch?v=CeTfBwwy4p4</a></p>
<p><b>ดูอะไร:</b> แยกให้ออกว่าการจำลองทดสอบหนึ่งสถานการณ์ ส่วน digital twin ตามของจริงตลอดเวลา</p>
<p><b>ดูแล้วตอบ:</b> ทำไมเราควรลองเหตุขัดข้องในหน้างานจำลองก่อน แทนที่จะลองกับเครื่องจริง</p>
</div>
</div>

---

<!-- /video:CeTfBwwy4p4 -->

<!-- video:2hnoGo27uf8 -->
## ดูวิดีโอ: What is a Digital Twin?

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/2hnoGo27uf8" title="What is a Digital Twin?" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>What is a Digital Twin?</b><br>ช่อง IBM Technology · ราว 7 นาที<br><a href="https://www.youtube.com/watch?v=2hnoGo27uf8" target="_blank" rel="noopener">youtube.com/watch?v=2hnoGo27uf8</a></p>
<p><b>ดูอะไร:</b> ดูว่า digital twin คือของเสมือนที่รับข้อมูลจากของจริงและเปลี่ยนตามไปด้วย</p>
<p><b>ดูแล้วตอบ:</b> BENTO Scene ในคาบนี้ใกล้เคียง digital twin ตรงไหน และยังต่างจากของจริงตรงไหน</p>
</div>
</div>

---

<!-- /video:2hnoGo27uf8 -->

## 4 ชิ้นของเราในช่วงที่ 2

<div class="fig">
<svg viewBox="0 0 1100 350" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:390px" role="img" aria-label="BENTO Scene บนโน้ตบุ๊กส่งค่าให้ reTerminal reTerminal ส่งสถานะกลับ และอ่าน PLC ผ่าน Modbus ส่วน Eva Kit กับ Mobile App ต่อเข้ามาในคาบหลัง">
<defs><g id="s08-env"><rect x="-22" y="-15" width="44" height="30" rx="4" fill="#fff" stroke="#ef6c00" stroke-width="3"/><path d="M-22 -15 L0 3 L22 -15" fill="none" stroke="#ef6c00" stroke-width="3"/></g></defs>
<g fill="none" stroke-width="3" stroke-dasharray="7 6"><path d="M312 140 H428" stroke="#90a4ae"/><path d="M428 196 H312" stroke="#90a4ae"/><path d="M312 252 H428" stroke="#b39ddb"/><path d="M692 150 L798 100" stroke="#b0bec5"/><path d="M692 240 L798 270" stroke="#cfd8dc"/></g>
<rect x="20" y="40" width="290" height="270" rx="16" fill="#ede7f6" stroke="#5e35b1" stroke-width="4"/>
<text x="165" y="76" font-size="23" font-weight="700" fill="#4527a0" text-anchor="middle">BENTO Scene</text>
<text x="165" y="100" font-size="15" fill="#37474f" text-anchor="middle">บนโน้ตบุ๊ก = หน้างานจำลอง</text>
<rect x="38" y="116" width="254" height="56" rx="10" fill="#fff" stroke="#7e57c2" stroke-width="2"/><text x="165" y="140" font-size="17" font-weight="700" fill="#4527a0" text-anchor="middle">broker MQTT</text><text x="165" y="162" font-size="14" fill="#37474f" text-anchor="middle">พอร์ตตามแผงต่อบอร์ด เช่น 1884</text>
<rect x="38" y="224" width="254" height="56" rx="10" fill="#fff" stroke="#7e57c2" stroke-width="2"/><text x="165" y="248" font-size="17" font-weight="700" fill="#4527a0" text-anchor="middle">PLC จำลอง</text><text x="165" y="270" font-size="14" fill="#37474f" text-anchor="middle">Modbus TCP 5020–5029</text>
<rect x="430" y="90" width="260" height="190" rx="16" fill="#e0f2f1" stroke="#00897b" stroke-width="4"/>
<rect x="452" y="110" width="96" height="62" rx="6" fill="#0d1117"/><text x="500" y="148" font-size="16" font-weight="700" fill="#7ee787" text-anchor="middle">LIVE</text>
<text x="618" y="136" font-size="22" font-weight="700" fill="#00695c" text-anchor="middle">reTerminal</text><text x="618" y="160" font-size="15" fill="#37474f" text-anchor="middle">จอหน้างาน</text>
<text x="560" y="214" font-size="15" fill="#37474f" text-anchor="middle">รวมค่า ให้คนดู ให้คนสั่ง</text><text x="560" y="238" font-size="15" fill="#37474f" text-anchor="middle">แล้วรายงานกลับ Scene</text>
<rect x="512" y="250" width="96" height="24" rx="12" fill="#00897b"/><text x="560" y="267" font-size="14" font-weight="700" fill="#fff" text-anchor="middle">วันนี้</text>
<rect x="800" y="40" width="280" height="118" rx="14" fill="#e3f2fd" stroke="#1e88e5" stroke-width="3" stroke-dasharray="9 6"/><text x="940" y="76" font-size="21" font-weight="700" fill="#1565c0" text-anchor="middle">Eva Kit</text><text x="940" y="102" font-size="15" fill="#37474f" text-anchor="middle">อุปกรณ์หน้างาน</text><text x="940" y="132" font-size="14" fill="#546e7a" text-anchor="middle">ความสามารถเพิ่มเติมวันนี้ · เต็มตัวคาบ 11</text>
<rect x="800" y="214" width="280" height="118" rx="14" fill="#fff3e0" stroke="#ef6c00" stroke-width="3" stroke-dasharray="9 6"/><text x="940" y="250" font-size="21" font-weight="700" fill="#e65100" text-anchor="middle">Mobile App</text><text x="940" y="276" font-size="15" fill="#37474f" text-anchor="middle">ผู้จัดการ</text><text x="940" y="306" font-size="14" fill="#546e7a" text-anchor="middle">คาบ 12</text>
<g font-size="13" font-family="monospace" fill="#e65100" text-anchor="middle"><text x="370" y="128">tiny/tank</text><text x="370" y="222">gateway/status</text></g><text x="370" y="276" font-size="14" fill="#5e35b1" text-anchor="middle">Modbus</text>
<g opacity="0"><use href="#s08-env"/><animateMotion dur="6s" repeatCount="indefinite" path="M312 140 H428" keyPoints="0;0;1;1" keyTimes="0;0.040;0.360;1" calcMode="linear"/><animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.030;0.040;0.360;0.370;1"/></g>
<g opacity="0"><use href="#s08-env"/><animateMotion dur="6s" repeatCount="indefinite" path="M428 196 H312" keyPoints="0;0;1;1" keyTimes="0;0.520;0.840;1" calcMode="linear"/><animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.510;0.520;0.840;0.850;1"/></g>
<g opacity="0"><animateMotion dur="6s" repeatCount="indefinite" path="M428 252 H312" keyPoints="0;0;1;1" keyTimes="0;0.180;0.360;1" calcMode="linear"/><animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.170;0.180;0.360;0.370;1"/><circle r="9" fill="#7e57c2"/></g>
<g opacity="0"><animateMotion dur="6s" repeatCount="indefinite" path="M312 252 H428" keyPoints="0;0;1;1" keyTimes="0;0.400;0.580;1" calcMode="linear"/><animate attributeName="opacity" dur="6s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.390;0.400;0.580;0.590;1"/><circle r="9" fill="#b39ddb"/></g>
</svg>
</div>

Scene ไม่สั่งเครื่องเอง **บอร์ดของเราเป็นคนสั่ง** ยังไม่มีบอร์ด การ์ดปั๊มจะเขียนว่า "หยุด รอคำสั่งจากบอร์ด"

---

<!-- _class: sec -->

<div class="when">0:20 – 0:50 · โค้ชสาธิต + ลองเล่น บนถังน้ำเล็ก</div>

# ปูพื้นก่อนลงมือ: รู้จัก Scene ทีละปุ่ม

<div class="anim-in">
<table class="prep" style="width:100%;table-layout:fixed;border-collapse:collapse;font-size:.64em;line-height:1.3;color:#fff">
<thead><tr><th style="width:17%">ภาพ</th><th style="width:27%">โค้ชทำ (1 นาที)</th><th style="width:29%">ผู้เรียนลอง (3 นาที)</th><th style="width:27%">ได้อะไร</th></tr></thead>
<tbody>
<tr><td><b>1 หน้าต่าง 8 ส่วน</b></td><td>ชี้ภาพหน้าต่าง 8 ส่วน บอกว่าไม่ต้องจำ เจอปุ่มที่ไม่รู้จักค่อยกลับมาดู</td><td>เลือกระบบ <b>ถังน้ำเล็ก</b> กดแป้น L ให้การ์ดเหลือตัวเลข เปิด <b>แผงช่าง</b> แล้วคลิกแถว <code>tiny/tank</code></td><td>เจอปุ่มที่ต้องใช้ใน Scene ได้เอง ไม่ต้องไล่กดทีละปุ่ม</td></tr>
<tr><td><b>2 ใครต่อได้ (บทเรียนที่ 0)</b></td><td>ชี้ภาพ ถามห้องว่า "Scene ที่เพิ่งติดตั้ง รับใครต่อได้บ้าง"</td><td>อ่านกรอบสีเหลืองกับช่อง IP เครื่องนี้ แล้วกดป้าย <b>เครื่องนี้เท่านั้น</b> อ่านแผ่น <b>แชร์และจับคู่</b></td><td>ก่อนเปิดให้บอร์ดต่อ รู้ว่า Scene รับใครได้อยู่ จึงไม่เปิดให้คนแปลกหน้าสั่งงานโดยไม่รู้ตัว</td></tr>
<tr><td><b>3 การ์ดค่า + เหตุขัดข้อง</b></td><td>ชี้การ์ดถังน้ำ 3 บรรทัด ถามห้องว่าเลขนี้บอร์ดเห็นจริงหรือ Scene จำลอง</td><td>กดเหตุ <b>ปั๊มค้าง ไม่ยอมเดิน</b> ดูว่าการ์ดปั๊มกับแถว <code>tiny/tank</code> ค่าไหนเปลี่ยน แล้วกด <b>รีเซ็ตระบบ</b></td><td>รู้ว่าส่งคำสั่งแล้วยังไม่แปลว่าเครื่องทำตาม จึงเขียนโค้ดจับความไม่ตรงนี้ได้</td></tr>
<tr><td><b>4 ข้อความ MQTT + ภารกิจ</b></td><td>ชี้ปุ่มกรอง <b>บอร์ด</b> กับ <b>Scene</b> ในแผงข้อความ แล้วอ่านเงื่อนไขภารกิจเป็นภาษาคน</td><td>กด <b>×10</b> แล้ว <b>เริ่ม</b> ภารกิจทั้งที่ยังไม่มีบอร์ด ทายก่อนว่าจะได้ผลอะไร แล้วอ่าน <b>ค่าตอนตัดสิน</b></td><td>เปิดแผงข้อความดูได้ว่าบอร์ดส่งคำสั่งออกมาแล้วหรือยัง และรู้ว่าภารกิจตัดสินจากอะไร</td></tr>
<tr><td><b>5 ต่อบอร์ดด้วย 5 บรรทัด</b></td><td>เปิด <code>hmi-industry-scene-basic</code> ชี้กล่อง 5 บรรทัด แล้วจับคู่ reTerminal ให้ดูหนึ่งรอบ</td><td>แชร์ Scene ด้วยรหัสลับ แล้วกด <b>จับคู่บอร์ด</b> ตั้งชื่อ <code>ret-07</code> และกด <b>สร้างรหัส</b></td><td>ต่อบอร์ดเข้า Scene เองได้ และดูป้าย SIM หรือ LIVE ก็รู้ว่าค่าบนจอมาจากจริงหรือจำลอง</td></tr>
</tbody></table>
<p style="font-size:.8em;margin-top:.5em">รวมราว 20 นาที · วิดีโอ Hardware in the Loop Testing ดูเป็นการบ้าน</p>
</div>

---

## ปุ่มและแผงของ Scene: หน้าต่าง 8 ส่วน

<div class="fig">
<svg viewBox="0 0 1100 420" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:430px" role="img" aria-label="หน้าต่าง BENTO Scene แบ่งเป็นแปดส่วน ไล่สว่างทีละส่วน">
<rect x="0" y="0" width="1100" height="420" rx="14" fill="#11161d"/>
<rect x="20" y="8" width="1060" height="36" rx="8" fill="#1c232c" stroke="#3a4655" stroke-width="2"/>
<rect x="20" y="50" width="1060" height="24" rx="8" fill="#1c232c" stroke="#3a4655" stroke-width="2"/>
<rect x="20" y="80" width="200" height="196" rx="8" fill="#1c232c" stroke="#3a4655" stroke-width="2"/>
<rect x="228" y="80" width="644" height="196" rx="8" fill="#1c232c" stroke="#3a4655" stroke-width="2"/>
<rect x="880" y="80" width="200" height="96" rx="8" fill="#1c232c" stroke="#3a4655" stroke-width="2" stroke-dasharray="8 6"/>
<rect x="20" y="284" width="524" height="98" rx="8" fill="#1c232c" stroke="#3a4655" stroke-width="2" stroke-dasharray="8 6"/>
<rect x="552" y="284" width="528" height="98" rx="8" fill="#1c232c" stroke="#3a4655" stroke-width="2" stroke-dasharray="8 6"/>
<rect x="20" y="388" width="1060" height="22" rx="8" fill="#1c232c" stroke="#3a4655" stroke-width="2"/>
<path d="M420 250 L560 180 L740 250 L600 270 Z" fill="#24402a"/><rect x="600" y="150" width="46" height="70" rx="6" fill="#8fa3b8"/><rect x="520" y="200" width="60" height="18" rx="4" fill="#3d6fb4"/>
<rect x="250" y="96" width="150" height="58" rx="6" fill="#0d1117" stroke="#55606e"/><text x="260" y="118" font-size="15" fill="#9fb0c2">ถังน้ำ T-1</text><text x="260" y="144" font-size="22" font-weight="700" fill="#e6edf3">55 %</text>
<rect x="690" y="100" width="150" height="58" rx="6" fill="#0d1117" stroke="#55606e"/><text x="700" y="122" font-size="15" fill="#9fb0c2">ปั๊มน้ำ P-1</text><text x="700" y="148" font-size="22" font-weight="700" fill="#e6edf3">40 L/min</text>
<rect x="700" y="176" width="150" height="58" rx="6" fill="#0d1117" stroke="#55606e"/><text x="710" y="198" font-size="15" fill="#9fb0c2">VT-1</text><text x="710" y="224" font-size="22" font-weight="700" fill="#e6edf3">2.0 mm/s</text>
<rect x="36" y="300" width="480" height="8" rx="3" fill="#2a3440"/>
<rect x="36" y="315" width="480" height="8" rx="3" fill="#2a3440"/>
<rect x="36" y="330" width="480" height="8" rx="3" fill="#2a3440"/>
<rect x="568" y="318" width="156" height="24" rx="6" fill="#2a3440"/>
<rect x="738" y="318" width="156" height="24" rx="6" fill="#2a3440"/>
<rect x="908" y="318" width="156" height="24" rx="6" fill="#2a3440"/>
<rect x="736" y="318" width="156" height="24" rx="6" fill="#5c1f1f" stroke="#e57373"/>
<text x="890" y="214" font-size="16" fill="#ffb74d">เส้นประ = ซ่อนอยู่</text><text x="890" y="238" font-size="16" fill="#ffb74d">หลังสวิตช์ แผงช่าง</text>
<g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="1;1;1;0;0" keyTimes="0;0.004;0.121;0.125;1"/><rect x="17" y="5" width="1066" height="42" rx="10" fill="#ffd54f" fill-opacity=".16" stroke="#ffd54f" stroke-width="4"/></g>
<g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.125;0.129;0.246;0.250;1"/><rect x="17" y="47" width="1066" height="30" rx="10" fill="#ffd54f" fill-opacity=".16" stroke="#ffd54f" stroke-width="4"/></g>
<g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.250;0.254;0.371;0.375;1"/><rect x="17" y="77" width="206" height="202" rx="10" fill="#ffd54f" fill-opacity=".16" stroke="#ffd54f" stroke-width="4"/></g>
<g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.375;0.379;0.496;0.500;1"/><rect x="225" y="77" width="650" height="202" rx="10" fill="#ffd54f" fill-opacity=".16" stroke="#ffd54f" stroke-width="4"/></g>
<g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.500;0.504;0.621;0.625;1"/><rect x="877" y="77" width="206" height="102" rx="10" fill="#ffd54f" fill-opacity=".16" stroke="#ffd54f" stroke-width="4"/></g>
<g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.625;0.629;0.746;0.750;1"/><rect x="17" y="281" width="530" height="104" rx="10" fill="#ffd54f" fill-opacity=".16" stroke="#ffd54f" stroke-width="4"/></g>
<g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.750;0.754;0.871;0.875;1"/><rect x="549" y="281" width="534" height="104" rx="10" fill="#ffd54f" fill-opacity=".16" stroke="#ffd54f" stroke-width="4"/></g>
<g opacity="0"><animate attributeName="opacity" dur="16s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.875;0.879;0.996;1"/><rect x="17" y="385" width="1066" height="28" rx="10" fill="#ffd54f" fill-opacity=".16" stroke="#ffd54f" stroke-width="4"/></g>
<g><circle cx="1056" cy="26.0" r="12" fill="#ffd54f"/><text x="1056" y="31.0" font-size="15" font-weight="700" fill="#0b1426" text-anchor="middle">1</text><text x="1036" y="32.0" font-size="16" fill="#e6edf3" text-anchor="end">แถบบน: เปลี่ยนระบบ เวลา ความเร็ว แผงช่าง</text></g>
<g><circle cx="1056" cy="62.0" r="12" fill="#ffd54f"/><text x="1056" y="67.0" font-size="15" font-weight="700" fill="#0b1426" text-anchor="middle">2</text><text x="1036" y="68.0" font-size="16" fill="#e6edf3" text-anchor="end">แถบปุ่มดูภาพ: ซูม หมุน มุมเริ่มต้น ป้าย</text></g>
<g><circle cx="42" cy="254" r="14" fill="#ffd54f"/><text x="42" y="260" font-size="17" font-weight="700" fill="#0b1426" text-anchor="middle">3</text><text x="64" y="261" font-size="18" font-weight="700" fill="#e6edf3">แผงต่อบอร์ด</text></g>
<g><circle cx="250" cy="254" r="14" fill="#ffd54f"/><text x="250" y="260" font-size="17" font-weight="700" fill="#0b1426" text-anchor="middle">4</text><text x="272" y="261" font-size="18" font-weight="700" fill="#e6edf3">การ์ดค่า</text></g>
<g><circle cx="902" cy="154" r="14" fill="#ffd54f"/><text x="902" y="160" font-size="17" font-weight="700" fill="#0b1426" text-anchor="middle">5</text><text x="924" y="161" font-size="18" font-weight="700" fill="#e6edf3">รีจิสเตอร์ PLC</text></g>
<g><circle cx="42" cy="360" r="14" fill="#ffd54f"/><text x="42" y="366" font-size="17" font-weight="700" fill="#0b1426" text-anchor="middle">6</text><text x="64" y="367" font-size="18" font-weight="700" fill="#e6edf3">ข้อความ MQTT</text></g>
<g><circle cx="574" cy="360" r="14" fill="#ffd54f"/><text x="574" y="366" font-size="17" font-weight="700" fill="#0b1426" text-anchor="middle">7</text><text x="596" y="367" font-size="18" font-weight="700" fill="#e6edf3">เหตุขัดข้อง · ภารกิจ</text></g>
<g><circle cx="1056" cy="399.0" r="12" fill="#ffd54f"/><text x="1056" y="404.0" font-size="15" font-weight="700" fill="#0b1426" text-anchor="middle">8</text><text x="1036" y="405.0" font-size="16" fill="#e6edf3" text-anchor="end">แถบล่างสุด: อุปกรณ์ เว็บ PLC</text></g>
</svg>
</div>

ไม่ต้องจำทั้งหมด เจอปุ่มที่ไม่รู้จักค่อยกลับมาดู · ส่วน 5–7 ซ่อนอยู่หลังสวิตช์ **แผงช่าง** กดครั้งเดียวเห็นครบ

<div class="credit">คู่มือ BENTO Scene พื้นฐานที่ 6 · ส่วนที่ 3 บทที่ 1 หน้าต่างของ Scene</div>

---

## ลองเล่น: หาปุ่มจากงานใน 3 นาที (ถังน้ำเล็ก)

<div class="play">
<div>
<div class="shot tall"><img src="img/guide/m_tiny_05_watch_the_mqtt_log_th_dark.webp" alt="Scene ถังน้ำเล็ก เปิดแผงช่าง เห็นแผงข้อความ MQTT และแผงเหตุขัดข้อง"></div>
<div class="credit">ภาพจาก BENTO Scene · คู่มือ BENTO Scene พื้นฐานที่ 6 "ลองทำ 3 นาที"</div>
</div>
<div>
<p><b>ก่อนเริ่ม</b> เปิดโปรแกรม BENTO Scene (ติดตั้งแล้วตั้งแต่คาบ 5)</p>
<ol class="steps">
<li><span>กด <b>เปลี่ยนระบบ</b> แล้วเลือก <b>ถังน้ำเล็ก</b><br>กดแป้น <b>L</b> จนการ์ดเหลือแค่ตัวเลข</span></li>
<li><span>กดแป้น <b>E</b> สองครั้ง ภาพหมุนไปมุมที่ 3<br>กด <b>มุมเริ่มต้น</b></span></li>
<li><span>เปิดสวิตช์ <b>แผงช่าง</b><br>กดปุ่มสองขีดที่หัวแผงข้อความ<br>คลิกแถว <code>tiny/tank</code></span></li>
<li><span>กด Cmd+1 Cmd+2 Cmd+3 (Windows: Ctrl) พับแผงทั้งสาม<br>กดชุดเดิมซ้ำให้กางกลับ</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> การ์ดเหลือตัวเลข ภาพกลับมุมเดิม กล่องข้อความเต็มของ <code>tiny/tank</code> เปิดขึ้น (Esc ปิด)</div>
<div class="warn">มีผลจริง 3 อย่าง: บันทึกหน้าตั้งค่าเครือข่าย (บอร์ดหลุด) · ปิดแท็บ (ระบบหยุด) · รีเซ็ตระบบไม่คืนค่ารีจิสเตอร์ PLC</div>
</div>
</div>

---

## ใครต่อ Scene ได้บ้าง: บทเรียนที่ 0

<div class="fig">
<svg viewBox="0 0 1100 350" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:380px" role="img" aria-label="สามสภาพของ Scene: เครื่องนี้เท่านั้น บอร์ดต่อไม่ได้ แชร์เฉพาะที่จับคู่ รับเฉพาะบอร์ดที่จับคู่ และบทเรียนที่ 0 ใครก็ส่งได้">
<rect x="20" y="10" width="330" height="330" rx="16" fill="#e8f5e9" stroke="#2e7d32" stroke-width="3"/>
<text x="185" y="44" font-size="21" font-weight="700" fill="#2e7d32" text-anchor="middle">เครื่องนี้เท่านั้น</text><text x="185" y="68" font-size="14" fill="#37474f" text-anchor="middle">ค่าเริ่มต้น · IP 127.0.0.1</text>
<rect x="130" y="84" width="110" height="64" rx="6" fill="#37474f"/><rect x="138" y="91" width="94" height="48" rx="3" fill="#5e35b1"/><text x="185" y="121" font-size="15" font-weight="700" fill="#fff" text-anchor="middle">Scene</text><path d="M117 152 h136 l-9 9 h-118z" fill="#546e7a"/>
<path d="M50 205 H320" stroke="#2e7d32" stroke-width="7" stroke-dasharray="18 8"/>
<rect x="78" y="262" width="64" height="40" rx="6" fill="#fff" stroke="#455a64" stroke-width="2"/><rect x="88" y="270" width="44" height="18" rx="2" fill="#0d1117"/><text x="110" y="324" font-size="14" fill="#37474f" text-anchor="middle">บอร์ดในวง</text>
<rect x="228" y="262" width="64" height="40" rx="6" fill="#fff" stroke="#455a64" stroke-width="2"/><rect x="238" y="270" width="44" height="18" rx="2" fill="#0d1117"/><text x="260" y="324" font-size="14" fill="#37474f" text-anchor="middle">บอร์ดในวง</text>
<g opacity="0"><animateMotion dur="5s" repeatCount="indefinite" path="M110 258 L110 214" keyPoints="0;0;1;1" keyTimes="0;0.050;0.300;1" calcMode="linear"/><animate attributeName="opacity" dur="5s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.040;0.050;0.450;0.460;1"/><circle r="9" fill="#78909c"/></g>
<g opacity="0"><animate attributeName="opacity" dur="5s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.300;0.310;0.600;0.610;1"/><text x="110" y="236" font-size="15" font-weight="700" fill="#2e7d32" text-anchor="middle">เข้าไม่ได้</text></g>
<g opacity="0"><animateMotion dur="5s" repeatCount="indefinite" path="M260 258 L260 214" keyPoints="0;0;1;1" keyTimes="0;0.150;0.400;1" calcMode="linear"/><animate attributeName="opacity" dur="5s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.140;0.150;0.550;0.560;1"/><circle r="9" fill="#78909c"/></g>
<g opacity="0"><animate attributeName="opacity" dur="5s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.400;0.410;0.700;0.710;1"/><text x="260" y="236" font-size="15" font-weight="700" fill="#2e7d32" text-anchor="middle">เข้าไม่ได้</text></g>
<rect x="385" y="10" width="330" height="330" rx="16" fill="#e3f2fd" stroke="#1565c0" stroke-width="3"/>
<text x="550" y="44" font-size="21" font-weight="700" fill="#1565c0" text-anchor="middle">แชร์ · เฉพาะที่จับคู่</text><text x="550" y="68" font-size="14" fill="#37474f" text-anchor="middle">กิจกรรม 4 วันนี้</text>
<rect x="495" y="84" width="110" height="64" rx="6" fill="#37474f"/><rect x="503" y="91" width="94" height="48" rx="3" fill="#5e35b1"/><text x="550" y="121" font-size="15" font-weight="700" fill="#fff" text-anchor="middle">Scene</text><path d="M482 152 h136 l-9 9 h-118z" fill="#546e7a"/>
<path d="M415 205 H685" stroke="#1565c0" stroke-width="7" stroke-dasharray="18 8"/>
<rect x="443" y="262" width="64" height="40" rx="6" fill="#fff" stroke="#455a64" stroke-width="2"/><rect x="453" y="270" width="44" height="18" rx="2" fill="#0d1117"/><text x="475" y="324" font-size="14" fill="#37474f" text-anchor="middle">จับคู่แล้ว</text>
<rect x="593" y="262" width="64" height="40" rx="6" fill="#fff" stroke="#455a64" stroke-width="2"/><rect x="603" y="270" width="44" height="18" rx="2" fill="#0d1117"/><text x="625" y="324" font-size="14" fill="#37474f" text-anchor="middle">ไม่รู้จัก</text>
<g opacity="0"><animateMotion dur="5s" repeatCount="indefinite" path="M475 258 L530 160" keyPoints="0;0;1;1" keyTimes="0;0.050;0.550;1" calcMode="linear"/><animate attributeName="opacity" dur="5s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.040;0.050;0.550;0.560;1"/><circle r="9" fill="#2e7d32"/></g>
<g opacity="0"><animateMotion dur="5s" repeatCount="indefinite" path="M625 258 L625 214" keyPoints="0;0;1;1" keyTimes="0;0.150;0.400;1" calcMode="linear"/><animate attributeName="opacity" dur="5s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.140;0.150;0.550;0.560;1"/><circle r="9" fill="#78909c"/></g>
<g opacity="0"><animate attributeName="opacity" dur="5s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.400;0.410;0.700;0.710;1"/><text x="625" y="236" font-size="15" font-weight="700" fill="#1565c0" text-anchor="middle">เข้าไม่ได้</text></g>
<rect x="750" y="10" width="330" height="330" rx="16" fill="#ffebee" stroke="#c62828" stroke-width="3"/>
<text x="915" y="44" font-size="21" font-weight="700" fill="#c62828" text-anchor="middle">บทเรียนที่ 0</text><text x="915" y="68" font-size="14" fill="#37474f" text-anchor="middle">เปิดให้ทุกคน ไม่ถามตัวตน</text>
<rect x="860" y="84" width="110" height="64" rx="6" fill="#37474f"/><rect x="868" y="91" width="94" height="48" rx="3" fill="#5e35b1"/><text x="915" y="121" font-size="15" font-weight="700" fill="#fff" text-anchor="middle">Scene</text><path d="M847 152 h136 l-9 9 h-118z" fill="#546e7a"/>
<rect x="808" y="262" width="64" height="40" rx="6" fill="#fff" stroke="#455a64" stroke-width="2"/><rect x="818" y="270" width="44" height="18" rx="2" fill="#0d1117"/><text x="840" y="324" font-size="14" fill="#37474f" text-anchor="middle">บอร์ดของเรา</text>
<rect x="958" y="262" width="64" height="40" rx="6" fill="#fff" stroke="#455a64" stroke-width="2"/><rect x="968" y="270" width="44" height="18" rx="2" fill="#0d1117"/><text x="990" y="324" font-size="14" fill="#37474f" text-anchor="middle">ใครก็ได้</text>
<g opacity="0"><animateMotion dur="5s" repeatCount="indefinite" path="M840 258 L895 160" keyPoints="0;0;1;1" keyTimes="0;0.050;0.550;1" calcMode="linear"/><animate attributeName="opacity" dur="5s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.040;0.050;0.550;0.560;1"/><circle r="9" fill="#2e7d32"/></g>
<g opacity="0"><animateMotion dur="5s" repeatCount="indefinite" path="M990 258 L935 160" keyPoints="0;0;1;1" keyTimes="0;0.150;0.650;1" calcMode="linear"/><animate attributeName="opacity" dur="5s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.140;0.150;0.650;0.660;1"/><circle r="9" fill="#c62828"/></g>
<g opacity="0"><animate attributeName="opacity" dur="5s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.620;0.630;0.950;0.960;1"/><rect x="820" y="190" width="190" height="34" rx="8" fill="#fff" stroke="#c62828" stroke-width="2"/><text x="915" y="213" font-size="15" font-weight="700" fill="#c62828" text-anchor="middle">สั่งงานได้ทุกคน</text></g>
</svg>
</div>

Scene ที่เพิ่งติดตั้งรับเฉพาะเครื่องนี้ แชร์แล้วรับเฉพาะบอร์ดที่จับคู่ · **บทเรียนที่ 0** คือระบบที่เปิดให้ทุกคนในวงสั่งงานได้โดยไม่ถามตัวตน

<div class="credit">คู่มือ BENTO Scene บทเรียนที่ 0 และหลักคิดของหนังสือ</div>

---

## ลองเล่น: กรอบสีเหลืองบอกว่าตอนนี้ใครต่อได้

<div class="play">
<div>
<div style="overflow:hidden;width:400px;height:240px;border-radius:10px;border:1px solid #cfd8dc;margin:0 auto"><img src="img/guide/mission_tab_running.webp" alt="แผงต่อบอร์ด กรอบสีเหลือง MQTT เปิดเฉพาะเครื่องนี้ และ IP 127.0.0.1" style="display:block;max-width:none;width:1920px;margin:-147px 0 0 -22px;filter:none"></div>
<div style="margin-top:12px"><img src="img/guide/e29_share.webp" alt="แผ่นแชร์และจับคู่ ตอนนี้ใช้ได้เฉพาะเครื่องนี้ ปุ่มตั้งรหัสลับแล้วแชร์ในเครือข่ายนี้" style="filter:none;border-radius:8px;border:1px solid #cfd8dc;display:block"></div>
<div class="credit">ภาพจาก BENTO Scene (ขยายจากหน้าต่างจริง) · คู่มือ BENTO Scene บทเรียนที่ 0</div>
</div>
<div>
<ol class="steps">
<li><span>อ่าน<b>กรอบสีเหลือง</b>บนแผงต่อบอร์ด: ใครต่อได้ และเข้ารหัสไหม</span></li>
<li><span>ดูช่อง <b>IP เครื่องนี้</b> ถ้าเป็น <code>127.0.0.1</code> บอร์ดในวงยังต่อไม่ได้</span></li>
<li><span>กดป้าย <b>เครื่องนี้เท่านั้น</b> จะขึ้นแผ่น <b>แชร์และจับคู่</b> อ่านแผ่นนั้น (ยังไม่ต้องตั้งรหัส)<br>กด Esc ปิดแผ่น</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ตอนนี้ Scene รับเฉพาะเครื่องนี้ ซึ่งปลอดภัยแล้ว กิจกรรม 4 เราค่อยแชร์แบบ "เฉพาะที่จับคู่"</div>
<div class="warn">ใช้ Scene บนเครือข่ายห้องแล็บเท่านั้น อย่าเปิดพอร์ตของ Scene ออกอินเทอร์เน็ต</div>
</div>
</div>

---

## การ์ดค่า: อ่าน 3 บรรทัด

<div class="cols">
<div class="c55">
<div style="display:flex;flex-direction:column;gap:14px;align-items:center">
<div style="overflow:hidden;width:356px;height:158px;border-radius:10px;border:1px solid #cfd8dc"><img src="img/guide/mission_tab_running.webp" alt="การ์ดถังน้ำ T-1 55 เปอร์เซ็นต์ ส่งทุก 2 วินาทีทาง tiny/tank" style="display:block;max-width:none;width:2640px;margin:-387px 0 0 -1470px;filter:none"></div>
<div style="overflow:hidden;width:356px;height:150px;border-radius:10px;border:1px solid #cfd8dc"><img src="img/guide/m_tiny_06_run_a_fault_th_dark.webp" alt="การ์ดปั๊มน้ำ P-1 สั่งเปิดแล้ว แต่ปั๊มไม่หมุน" style="display:block;max-width:none;width:2640px;margin:-282px 0 0 -990px;filter:none"></div>
</div>
<div class="credit">ภาพจาก BENTO Scene (ขยายจากหน้าต่างจริง) · บน: ปกติ · ล่าง: ระหว่างเหตุปั๊มค้าง</div>
</div>
<div>
<ol class="steps" style="list-style:decimal;padding-left:1.2em;font-size:.9em">
<li><b>ชื่อกับรหัส</b> ถังน้ำ T-1</li>
<li><b>ค่าตัวใหญ่กับหน่วย</b> 55 %</li>
<li><b>เกณฑ์ สถานะ หรือที่มา</b> ส่งทุก 2 วินาทีทาง <code>tiny/tank</code></li>
</ol>
<p style="font-size:.85em">แป้น <b>L</b> วน แสดง / เฉพาะค่า / ซ่อน</p>
<div class="warn">การ์ดแสดงค่าที่ <b>Scene จำลอง</b> ไม่ใช่ค่าที่บอร์ดได้รับ บอร์ดหลุดการ์ดก็ยังขยับ ค่าที่บอร์ดเห็นจริงต้องดูที่จอบอร์ด</div>
</div>
</div>

---

## เหตุขัดข้อง: ส่งคำสั่งแล้ว ยังไม่แปลว่าเครื่องทำตาม

<div class="fig"><img src="img/guide/fnd_cmd_ack_tank_th.svg" alt="สามขั้นของคำสั่งที่ตรวจผลได้ ส่งคำสั่ง รอคำตอบ ดูผลจริง" style="max-height:330px;background:#fff"></div>

เหตุ **ปั๊มค้าง ไม่ยอมเดิน**: บอร์ดสั่ง `{"on":1}` แต่ `tiny/tank` ยังส่ง `"pump":0` BENTO App ของเราต้องจับความไม่ตรงนี้ให้ได้

<div class="credit">คู่มือ BENTO Scene พื้นฐานที่ 8 (คำสั่งที่ตรวจผลได้) · ส่วนที่ 3 บทที่ 4</div>

---

## ลองเล่น: เล่นเหตุปั๊มค้าง แล้วรีเซ็ต

<div class="play">
<div>
<div class="shot"><img src="img/guide/m_tiny_06_run_a_fault_th_dark.webp" alt="Scene ระหว่างเหตุปั๊มค้าง ปุ่มเหตุสีแดง หัวแผงเขียนเปิดอยู่ ปั๊มค้าง ไม่ยอมเดิน" style="max-height:250px"></div>
<div style="overflow:hidden;width:576px;height:192px;border-radius:10px;border:1px solid #cfd8dc;margin:.3em auto 0"><img src="img/guide/m_tiny_06_run_a_fault_th_dark.webp" alt="แผงเหตุขัดข้องขยาย ปุ่มปั๊มค้างไม่ยอมเดินเป็นสีแดง และปุ่มรีเซ็ตระบบมุมขวาบน" style="display:block;max-width:none;width:1200px;margin:-520px 0 0 -612px;filter:none"></div>
<div class="credit">ภาพจาก BENTO Scene · ล่างคือแผงเหตุขัดข้องที่ขยายจากภาพบน</div>
</div>
<div>
<ol class="steps">
<li><span>ถังน้ำเล็ก · เปิดสวิตช์ <b>แผงช่าง</b></span></li>
<li><span>แผง <b>เหตุขัดข้อง</b> กด <b>ปั๊มค้าง ไม่ยอมเดิน</b></span></li>
<li><span>ดูการ์ดปั๊ม และแถว <code>tiny/tank</code> ในแผงข้อความ ค่าไหนเปลี่ยน</span></li>
<li><span>กด <b>รีเซ็ตระบบ</b> มุมขวาบนของแผง</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ปุ่มเหตุเปลี่ยนสี หัวแผงเขียน "เปิดอยู่: ปั๊มค้าง ไม่ยอมเดิน" หลังรีเซ็ตทุกปุ่มกลับสีปกติ · ในภาพมีบอร์ดสั่งเปิดอยู่ การ์ดจึงเขียน "สั่งเปิดแล้ว แต่ปั๊มไม่หมุน"</div>
</div>
</div>

---

## แผงข้อความ MQTT: ที่แรกที่ต้องดู

<div class="cols">
<div class="c55">
<div style="overflow:hidden;width:589px;height:236px;border-radius:10px;border:1px solid #cfd8dc"><img src="img/guide/mission_tab_running.webp" alt="แผงข้อความ MQTT ปุ่มกรอง ทั้งหมด บอร์ด Scene ปุ่มหยุด และแถว tiny/tank" style="display:block;max-width:none;width:1080px;margin:-574px 0 0 -13px;filter:none"></div>
<div class="credit">ภาพจาก BENTO Scene (ขยายจากหน้าต่างจริง) · คู่มือฯ ส่วนที่ 3 บทที่ 6</div>
</div>
<div>

| ปุ่ม | ทำอะไร |
|---|---|
| **บอร์ด** | เฉพาะที่บอร์ดส่ง ใช้ตรวจว่าคำสั่งออกจากบอร์ดแล้ว |
| **Scene** | เฉพาะที่ Scene ส่ง |
| สองขีด | หยุดรายการไว้อ่าน |
| คลิกแถว | เปิดข้อความเต็ม กด **คัดลอก** ได้ |

</div>
</div>

ชื่อคีย์ต้องตรงทุกตัว `level` กับ `Level` คือคนละคีย์ · ข้อความที่ Scene ส่งให้บอร์ดยาวไม่เกิน 255 ไบต์

---

## ภารกิจ คือโจทย์ภาคปฏิบัติที่ Scene ตรวจให้

<div class="fig"><img src="img/guide/mission_levels_th.svg" alt="ภารกิจของถังน้ำเล็กบนแกนระดับน้ำ สามเงื่อนไขที่ต้องผ่านทั้งหมด" style="max-height:330px;background:#fff"></div>

แปลเป็นภาษาคน: น้ำลงถึง 20 % บอร์ดต้องเปิดปั๊มภายใน 30 วินาที ถึง 80 % ต้องปิดภายใน 10 วินาที และห้ามน้ำล้น · เวลาเป็น**วินาทีจริง**

<div class="credit">คู่มือ BENTO Scene ส่วนที่ 3 บทที่ 5 ภารกิจ (ภารกิจของถังน้ำเล็ก)</div>

---

## ลองเล่น: กดเริ่มภารกิจ ตอนที่ยังไม่มีบอร์ด

<div class="play" style="grid-template-columns:1.2fr 1fr">
<div>
<div class="shot"><img src="img/course/s08-mission-tiny.webp" alt="ถังน้ำเล็ก เลข 1 แท็บภารกิจ 1 และภารกิจเติมน้ำให้ถัง เลข 2 ปุ่ม x10 และปุ่มเริ่ม เลข 3 ข้อกำลังนับ รอเงื่อนไข เฝ้าดู เลข 4 ไม่ผ่านข้อ 1 ค่าตอนตัดสิน pump.on เท่ากับ 0 เลข 5 ปุ่มเล่น และผลยังตัดสินไม่ได้" style="max-height:470px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.7 ถังน้ำเล็ก ×10 ยังไม่มีบอร์ด · ④ ผลที่ 30 วินาที · ⑤ อีกรอบที่กดหยุดกลางทาง · เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<p><b>ก่อนเริ่ม</b> Scene เปิดระบบ <b>ถังน้ำเล็ก</b> และสวิตช์ <b>แผงช่าง</b> เปิดอยู่ (จากหน้าก่อน)</p>
<ol class="steps">
<li><span>เปิดแผงเหตุขัดข้อง แล้วกดแท็บ <b>ภารกิจ (1)</b><br>อ่านภารกิจ "เติมน้ำให้ถัง แล้วปิดปั๊มก่อนน้ำล้น" (<b>เริ่มด้วย ถังน้ำเกือบหมด · 3 ข้อ</b>)</span></li>
<li><span>กลุ่ม <b>ความเร็ว</b> กด <b>×10</b><br>กด <b>เริ่ม</b><br>ทายก่อนว่าไม่มีบอร์ดจะได้ผลอะไร</span></li>
<li><span>ระหว่างตรวจ ข้อ 1 <b>กำลังนับ</b> ข้อ 2 <b>รอเงื่อนไข</b> ข้อ 3 <b>เฝ้าดู</b></span></li>
<li><span>ที่ 30 วินาที ขึ้น <b>ไม่ผ่าน</b> ข้อ 1 · <b>ค่าตอนตัดสิน:</b> <code>pump.on = 0</code></span></li>
<li><span>กด <b>กลับไปที่รายการ</b><br>กด <b>เริ่ม</b> อีกรอบ<br>กด <b>หยุด</b> ในกลุ่มความเร็วกลางทาง ปุ่มขึ้นว่า <b>เล่น</b> ผลขึ้น <b>ยังตัดสินไม่ได้</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> <b>ไม่ผ่าน</b> เพราะไม่มีบอร์ดสั่งเปิดปั๊มทาง <code>tiny/pump/cmd</code> · <b>ยังตัดสินไม่ได้</b> คือหยุดเวลากลางทาง ไม่ใช่ ไม่ผ่าน (กด <b>รีเซ็ตระบบ</b> กลางทางก็ขึ้นแบบนี้) · ระหว่างตรวจ ×1 กับ ×60 กดไม่ได้</div>
<div class="tip">โค้ดของเราต้องเทียบ <code>&gt;= 80</code> ไม่ใช่ <code>== 80</code> เพราะระดับอาจกระโดดจาก 79 เป็น 83</div>
</div>
</div>

---

## ต่อบอร์ดด้วย 5 บรรทัด

<div class="cols">
<div class="c40">
<div class="shot"><img src="img/course/s08-connect.webp" alt="แผงต่อบอร์ดของฟาร์มผักที่แชร์แล้ว เลข 2 วิธีต่อบอร์ดใหม่ และกล่อง 5 บรรทัด BROKER ถึง PREFIX เลข 3 ไอคอนคัดลอกของกล่อง เลข 4 รายการบอร์ด ยังไม่มีบอร์ดต่อ" style="max-height:420px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.7 ฟาร์มผัก แชร์แล้ว ปิดแผงช่างไว้ กล่องจึงเห็นครบ 5 บรรทัด · IP ในภาพถูกปิดไว้ · พอร์ตในภาพเป็นของเครื่องที่ถ่าย ของคุณอาจต่างไป · เลขในภาพตรงกับข้อทางขวา</div>
</div>
<div>

```python
SCENE_IP = ""      # ว่าง = SIM ไม่ต่อ
BROKER = SCENE_IP
BROKER_PORT = 1884
PLC_HOST = SCENE_IP
PLC_PORT = 5020
PREFIX = "industry/"
# ^ เลือกบรรทัด 1–6 แล้ววางทับด้วยกล่องจากแผง ต่อบอร์ด
BROKER_USER = ""   # ว่าง = ต่อ Scene แบบเดิม ไม่ล็อกอิน
BROKER_PASS = ""   # ใส่เมื่อต่อ broker.bentoedge.com เท่านั้น
```

<div class="anim-in">
<p>② แผง <b>ต่อบอร์ด</b> กด <b>▸ วิธีต่อบอร์ดใหม่</b> แล้วเลื่อนแผงลงจนเห็นกล่อง 5 บรรทัด</p>
<p>③ กดไอคอน <b>คัดลอก</b> มุมขวาบนของกล่อง (ไอคอนข้าง IP คัดลอกแค่ IP) · กล่องโดนตัดเหลือ 1–2 บรรทัดก็ไม่เป็นไร ไอคอนนี้ยังคัดลอกครบ 5 บรรทัด (อยากเห็นทั้งกล่อง ปิดสวิตช์ <b>แผงช่าง</b> ชั่วคราว)</p>
<p>⑤ ใน BENTO IDE ลากเลือกบรรทัด 1–6 ของตัวอย่าง แล้ววางทับ (⑤ ไม่อยู่ในภาพ)</p>
<p>④ ต่อสำเร็จ ชื่อบอร์ดขึ้นใต้หัวข้อ <b>บอร์ด</b> แทน <b>ยังไม่มีบอร์ดต่อ</b> · ใช้ค่าจากเครื่องตัวเองเสมอ <code>127.0.0.1</code> บนบอร์ดจริงต่อไม่ได้ · ระบบที่ไม่มี PLC หรือยังปิด Modbus ได้ <code>PLC_PORT = 0</code></p>
</div>

</div>
</div>

<div class="credit">หัวไฟล์ <a href="https://ide.bentoedge.com/?example=hmi-industry-scene-basic" target="_blank">hmi-industry-scene-basic</a></div>

---

## พอร์ตที่ต้องรู้: ใครต่อ Scene ทางไหน

<div class="fig"><img src="img/guide/fnd_ports_th.svg" alt="บอร์ดต่อ MQTT พอร์ต 1883 Emulator ต่อ WebSocket 8083 ที่ /mqtt TLS 8883 Modbus 5020" style="max-height:390px;background:#fff"></div>

เลขในภาพเป็นตัวอย่าง ใช้เลขที่แผงต่อบอร์ดแสดง · Modbus ของ Scene คือ 5020–5029 **ไม่ใช้ 502** · จับคู่บอร์ดใช้พอร์ตในช่วง **8090–8099** ตามที่แผ่นจับคู่แสดง

<div class="credit">คู่มือ BENTO Scene ส่วนที่ 2 "พอร์ตที่แอปใช้"</div>

---

## จับคู่ reTerminal: 4 หน้าจอที่จะเห็น (1/3) แชร์ Scene

<div class="shot"><img src="img/course/s08-pair-share.webp" alt="เลข 1 ปุ่มตั้งรหัสลับแล้วแชร์ในเครือข่ายนี้ และปุ่มแชร์ตอนนี้ เลข 2 ฟอร์มจับคู่บอร์ด ret-07 บทบาทผู้ควบคุม สั่งงานได้ กล่องหัวข้อที่ไม่ติ๊กไว้ให้ และปุ่มสร้างรหัส" style="max-height:370px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 ฟาร์มผัก · ① คำถามแชร์ในเครือข่ายนี้ ② ฟอร์ม จับคู่บอร์ด (ในภาพจับคู่ Eva Kit เป็นเซนเซอร์ ของเราเลือกตามขั้น) · เลขในภาพตรงกับขั้นข้างล่าง</div>

<ol class="steps">
<li><span>กดป้าย <b>เครื่องนี้เท่านั้น</b><br>กด <b>ตั้งรหัสลับแล้วแชร์ในเครือข่ายนี้</b><br>ตั้งรหัสลับ ≥ 12 ตัว (เก็บไว้เอง)<br>กด <b>แชร์ตอนนี้</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ป้ายเปลี่ยนเป็น <b>แชร์แล้ว · เฉพาะที่จับคู่</b> แล้วจึงมีปุ่ม <b>จับคู่บอร์ด</b> · ป้ายยังไม่เปลี่ยน: รหัสลับสั้นกว่า 12 ตัว ตั้งใหม่ให้ยาวพอ</div>

---

## จับคู่ reTerminal: 4 หน้าจอที่จะเห็น (2/3) สร้างรหัสจับคู่

<div class="shot"><img src="img/course/s08-pair-share.webp" alt="เลข 1 ปุ่มตั้งรหัสลับแล้วแชร์ในเครือข่ายนี้ และปุ่มแชร์ตอนนี้ เลข 2 ฟอร์มจับคู่บอร์ด ret-07 บทบาทผู้ควบคุม สั่งงานได้ กล่องหัวข้อที่ไม่ติ๊กไว้ให้ และปุ่มสร้างรหัส" style="max-height:320px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 ฟาร์มผัก · ① คำถามแชร์ในเครือข่ายนี้ ② ฟอร์ม จับคู่บอร์ด (ในภาพจับคู่ Eva Kit เป็นเซนเซอร์ ของเราเลือกตามขั้น) · เลขในภาพตรงกับขั้นข้างล่าง</div>

<ol class="steps" style="counter-reset:st 1">
<li><span>กดป้าย <b>แชร์แล้ว</b> แล้วกด <b>จับคู่บอร์ด</b><br>ช่อง <b>ชื่อบอร์ด</b> พิมพ์ <code>ret-07</code><br>ช่อง <b>ชนิดอุปกรณ์</b> เลือก <b>บอร์ด BENTO</b><br>ช่อง <b>บทบาท</b> เลือก <b>ผู้ควบคุม (สั่งงานได้)</b><br>ติ๊กหัวข้อที่โปรแกรมส่งเอง (หัวข้อไม่ติ๊กไว้ให้)<br>เลื่อนลงกด <b>สร้างรหัส</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> แผ่น <b>จับคู่บอร์ด</b> ขึ้นรหัสใช้ครั้งเดียว กับ IP:พอร์ต (ใช้ในหน้าถัดไป)</div>

---

## จับคู่ reTerminal: 4 หน้าจอที่จะเห็น (3/3) ใส่รหัสที่ reTerminal

<div class="play" style="grid-template-columns:1.25fr 1fr">
<div>
<div class="shot"><img src="img/course/s08-pair-join.webp" alt="เลข 3 แผ่นรหัสจับคู่บอร์ดและปุ่มเสร็จ เลข 4 การ์ดบอร์ดขอเข้าร่วม และปุ่มรับเข้า" style="max-height:340px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 ฟาร์มผัก · ซ้าย: แผ่นรหัสจับคู่ (รหัส คิวอาร์ และ IP ถูกปิดไว้) · ขวา: การ์ดจาก Eva Kit จริง รหัสชิปและ IP ถูกปิดไว้ · เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<ol class="steps" style="counter-reset:st 2">
<li><span>อ่านรหัส (ใช้ครั้งเดียว) กับ IP:พอร์ตบนแผ่น <b>จับคู่บอร์ด</b><br>ที่ช่อง TERMINAL ของ BENTO IDE (ต่อ reTerminal กับ IDE แล้ว ดูหน้า &quot;ต่อ reTerminal กับ BENTO IDE ด้วย PIN&quot;) พิมพ์คำสั่งข้างล่าง ใส่รหัสและ IP:พอร์ตจากแผ่น</span></li>
<li><span>ที่การ์ด <b>บอร์ดขอเข้าร่วม</b> ตรวจ <b>ชื่ออุปกรณ์</b> กับ <b>ที่อยู่ IP</b><br>กด <b>รับเข้า</b> (การ์ดปิดเอง)<br>กด <b>เสร็จ</b> ที่แผ่นรหัส</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> การ์ด <b>บอร์ดขอเข้าร่วม</b> ขึ้นที่ Scene หลังพิมพ์ <code>mqtt.pair</code> (โค้ชสาธิต ภาพนี้คือภาพสำรอง) · ไม่ขึ้น: reTerminal ใช้ <code>timeout=120</code> ไม่ใช่ <code>timeout_ms</code></div>

```python
import mqtt
mqtt.pair("<รหัส>", "<IP>", <พอร์ตบนแผ่น>, timeout=120)
```

<div class="tip">reTerminal ใช้ <code>timeout=120</code> · Eva Kit ใช้ <code>timeout_ms=120000</code> · reTerminal ก่อน 2.3.3 อัปเดตก่อนถ้า Scene เปิด TLS · <b>บอร์ดไม่พร้อม</b> โค้ชสาธิตที่ Emulator ด้วย QR</div>
</div>
</div>

---

## SIM กับ LIVE: อ่านป้ายมุมจอ

<div class="fig">
<svg viewBox="0 0 1100 160" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:170px" role="img" aria-label="ป้ายมุมจอเปลี่ยนจาก SIM เป็น LIVE เมื่อต่อ Scene ได้ เป็น STALE เมื่อค่าเก่า และ LOST เมื่อหลุดจาก broker">
<rect x="30" y="20" width="200" height="72" rx="12" fill="#fff8e1" stroke="#f9a825" stroke-width="3"/><text x="130" y="52" font-size="24" font-weight="700" fill="#8d6e00" text-anchor="middle">SIM</text><text x="130" y="78" font-size="14" fill="#37474f" text-anchor="middle">ยังไม่มี Scene ใช้ค่าจำลอง</text>
<rect x="310" y="20" width="200" height="72" rx="12" fill="#e8f5e9" stroke="#2e7d32" stroke-width="3"/><text x="410" y="52" font-size="24" font-weight="700" fill="#1b5e20" text-anchor="middle">LIVE</text><text x="410" y="78" font-size="14" fill="#37474f" text-anchor="middle">ได้ค่าจริงจาก Scene</text>
<rect x="590" y="20" width="200" height="72" rx="12" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/><text x="690" y="52" font-size="24" font-weight="700" fill="#e65100" text-anchor="middle">STALE</text><text x="690" y="78" font-size="14" fill="#37474f" text-anchor="middle">ต่ออยู่ แต่ค่าเก่าเกินเวลา</text>
<rect x="870" y="20" width="200" height="72" rx="12" fill="#ffebee" stroke="#c62828" stroke-width="3"/><text x="970" y="52" font-size="24" font-weight="700" fill="#b71c1c" text-anchor="middle">LOST</text><text x="970" y="78" font-size="14" fill="#37474f" text-anchor="middle">หลุดจาก broker</text>
<path d="M236 56 H302" stroke="#90a4ae" stroke-width="3"/><path d="M294 49 L304 56 L294 63" fill="none" stroke="#90a4ae" stroke-width="3"/><text x="270.0" y="122" font-size="14" fill="#546e7a" text-anchor="middle">Scene แชร์ + 5 บรรทัดถูก</text>
<path d="M516 56 H582" stroke="#90a4ae" stroke-width="3"/><path d="M574 49 L584 56 L574 63" fill="none" stroke="#90a4ae" stroke-width="3"/><text x="550.0" y="122" font-size="14" fill="#546e7a" text-anchor="middle">ค่าไม่มาใหม่</text>
<path d="M796 56 H862" stroke="#90a4ae" stroke-width="3"/><path d="M854 49 L864 56 L854 63" fill="none" stroke="#90a4ae" stroke-width="3"/><text x="830.0" y="122" font-size="14" fill="#546e7a" text-anchor="middle">broker หลุด</text>
<g><animateMotion dur="8s" repeatCount="indefinite" path="M0 0 H840" keyPoints="0;0;0.333;0.333;0.667;0.667;1;1" keyTimes="0;0.22;0.25;0.47;0.5;0.72;0.75;1" calcMode="linear"/><rect x="22" y="12" width="216" height="88" rx="16" fill="none" stroke="#124e78" stroke-width="5"/></g>
</svg>
</div>

<div class="duo">
<figure><img src="img/ex/hmi-industry-scene-basic.webp" alt="จอตัวอย่างป้าย SIM NO BROKER"><figcaption>ยังไม่วาง 5 บรรทัด: ป้าย <b>SIM</b> ใช้ค่าจำลอง ลองต่อใหม่ทุก 10 วินาที</figcaption></figure>
<figure><img src="img/guide/rb_reterminal_local_09.webp" alt="จอ reTerminal ขึ้น LIVE BENTO Scene และส่งคำเตือนแล้ว"><figcaption>จับคู่แล้ว: ป้าย <b>LIVE</b> ค่ามาจาก Scene และส่งสถานะกลับได้</figcaption></figure>
</div>

<div class="credit">ภาพจาก BENTO Emulator และจอ reTerminal ในคู่มือ (ระบบสภาพอากาศ) · draw_link() บรรทัด 714 และ send() บรรทัด 529 ใน <a href="https://ide.bentoedge.com/?example=hmi-industry-scene-basic" target="_blank">hmi-industry-scene-basic</a></div>

---

## หัวใจของโค้ด: ตัวอย่างรู้เองว่าจับคู่แล้วหรือยัง

<div class="cols">
<div>

```python
# hmi-industry-scene-basic บรรทัด 288-294 (ย่อ)
paired = hasattr(mqtt, "paired") and mqtt.paired()   # ①
link_id = None if paired else CLIENT
L["on"] = bool(BROKER) and (mqtt.connect(tls=True) if type(paired) is dict
    and paired.get("tls_port") else broker_connect(link_id))
if L["on"]:
    mqtt.subscribe(T_LINE)
    listen()          # ② อ่านก่อน subscribe ถัดไป

def send():           # บรรทัด 529-532 (ย่อ)
    if not L["live"]: # ③ จำลองอยู่ ไม่ส่งค่าจำลอง
        return
```

</div>
<div class="c40">
<div class="anim-in">
<p>① จับคู่แล้ว บอร์ดเข้าระบบด้วยชื่อที่จับคู่ไว้ <b>ไม่ต้องแก้บรรทัด <code>mqtt.connect</code></b></p>
<p>② ช่องรับข้อความมีช่องเดียว อ่านให้ทันก่อน subscribe หัวข้อถัดไป</p>
<p>③ ยังเป็น SIM อยู่ จะไม่ส่งค่าปลอมไปหลอก Scene</p>
</div>
<div class="warn">จับคู่เป็น <b>ผู้อ่านอย่างเดียว</b> จะถูกตัดเมื่อส่งครั้งแรก · การส่งไป <code>gateway/status</code> นับเป็นคำสั่งด้วย</div>
</div>
</div>


---

<!-- _class: sec -->

<div class="when">0:50 – 2:20 · ลงมือ กิจกรรม 1 → 4 → งานรวม</div>

# กิจกรรมของวันนี้

<div class="lead">ทำคนเดียวได้ทุกกิจกรรม ติดเกิน 5 นาทีให้ไล่คำใบ้ทีละขั้นในใบงาน</div>

<div class="flow"><b>กิจกรรม 1<br>เปิดหน้างาน</b><i>→</i><b>กิจกรรม 2<br>ทำให้เสีย</b><i>→</i><b>กิจกรรม 3<br>อ่านภารกิจ</b><i>→</i><b>กิจกรรม 4<br>ดูโค้ชจับคู่ reTerminal</b><i>→</i><b>งานรวม<br>รันให้ขึ้น LIVE</b></div>

<div class="budget"><span>ชื่อบอร์ด <b>ret-&lt;เลขโต๊ะ&gt;</b> · <b>eva-&lt;เลขโต๊ะ&gt;</b></span><span>ใบงาน <b>sessions/s09-scene-user/</b></span><span>ติดขัด: ใบงานข้อ 8</span></div>

---

## สายของฉัน: วันนี้เปิดระบบไหน รันตัวอย่างไหน

| หน้างาน | สาย · ระบบใน Scene | <span class="dev ret">reTerminal</span> (งานรวม) | <span class="dev eva">Eva Kit</span> (เพิ่มเติม) |
|---|---|---|---|
| <img src="img/guide/w7_30_track_factory.webp" alt="ระบบส่วนเครื่องจักรโรงงานใน Scene" style="height:56px;filter:none"> | โรงงาน `industry/` `machine_control/` | [`hmi-industry-scene-basic`](https://ide.bentoedge.com/?example=hmi-industry-scene-basic) · [`hmi-machine-control-scene-basic`](https://ide.bentoedge.com/?example=hmi-machine-control-scene-basic) | [`hmi-ai-machine-vibration`](https://ide.bentoedge.com/?example=hmi-ai-machine-vibration) · สองตัวซ้ายค้นบน Eva ไม่เจอ ดูใน Emulator เท่านั้น |
| <img src="img/guide/w7_31_track_farm.webp" alt="ระบบฟาร์มผักใน Scene" style="height:56px;filter:none"> | ฟาร์ม `farm/` | [`hmi-farm-scene-basic`](https://ide.bentoedge.com/?example=hmi-farm-scene-basic) | [`hmi-farm-fish-pond`](https://ide.bentoedge.com/?example=hmi-farm-fish-pond) (ไม่ต่อ Scene) · `hmi-farm-scene-basic` ซ่อนบน Eva ดูใน Emulator เท่านั้น |
| <img src="img/guide/p7_elder-care_done.webp" alt="ระบบบ้านพักผู้สูงอายุใน Scene" style="height:56px;filter:none"> | ดูแลคน `elder/` `healthcare/` `medical_devices/` | [`hmi-elder-care-scene-basic`](https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic) · [`hmi-healthcare-scene-basic`](https://ide.bentoedge.com/?example=hmi-healthcare-scene-basic) · [`hmi-medical-devices-scene-basic`](https://ide.bentoedge.com/?example=hmi-medical-devices-scene-basic) | [`hmi-elder-care-scene-basic`](https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic) · [`hmi-medical-devices-scene-basic`](https://ide.bentoedge.com/?example=hmi-medical-devices-scene-basic) (`hmi-healthcare-scene-basic` ซ่อนบน Eva) |
| <img src="img/guide/w7_32_track_home.webp" alt="ระบบบ้านโซลาร์และแบตเตอรี่ใน Scene" style="height:56px;filter:none"> | อาคาร `building/` `energy/` `city/` `environment/` `dc/` | `hmi-<ชุด>-scene-basic` ของระบบนั้น | ตัวเดียวกัน |
| <img src="img/guide/w7_35_track_shop.webp" alt="ระบบศูนย์กระจายสินค้าใน Scene" style="height:56px;filter:none"> | คลัง/ร้าน `logistics/` `security/` `pos/` `fuelstation/` | `hmi-<ชุด>-scene-basic` ของระบบนั้น | ตัวเดียวกัน |

<div class="no">ไม่ใช้ทำกิจกรรม: [`hmi-industry-scene-mid`](https://ide.bentoedge.com/?example=hmi-industry-scene-mid) (Dev Kit เท่านั้น) · [`hmi-weather-scene-basic`](https://ide.bentoedge.com/?example=hmi-weather-scene-basic) · [`hmi-pet-scene-basic`](https://ide.bentoedge.com/?example=hmi-pet-scene-basic) · ตัวอย่างที่ใช้ Modbus บน Eva Kit (Modbus รันบน reTerminal เท่านั้น)</div>


---

## ภารกิจของสาย: Scene ตรวจอะไร และหาในโค้ดตรงไหน

<div style="font-size:.72em">

| ตัวอย่าง · ภารกิจ | Scene ตรวจว่าบอร์ดแจ้ง | บรรทัดในโค้ด | ผลจาก Emulator |
|---|---|---|---|
| `hmi-industry-scene-basic` · `air_low` | `air_low` ใน 15 วินาที | `on_air_low()` 442–444 | ผ่าน |
| `hmi-elder-care-scene-basic` · `med_cabinet` | `med_cabinet_open` ใน 2 นาทีในระบบ | `on_med_cabinet()` 619–621 | ผ่าน |
| `hmi-building-scene-basic` · `server_room_hot` | `srv_temp_high` ใน 2 นาทีในระบบ | 811–812 | ผ่าน |
| `hmi-building-scene-basic` · `meter_comm` | `meter_comm` ใน 2 นาทีในระบบ | `on_meter_comm()` 793 | ผ่าน |
| `hmi-energy-scene-basic` · `overvoltage` | `grid_overvoltage` ใน 10 นาทีในระบบ | `on_overvoltage()` 623–625 | ผ่าน |
| `hmi-energy-scene-basic` · `sec_retained` | `retained_command` ใน 2 นาทีในระบบ | `on_sec_retained()` 667 | ผ่าน |
| `hmi-city-ops-scene-basic` · `ambulance_route` | `tr.route == 2` ใน 2 นาทีในระบบ | `ROUTE_TH` 110 | ผ่าน |
| `hmi-logistics-scene-basic` · `man_trap` | `man_trap_FZ2` ใน 5 วินาที | `on_man_trap()` 552–554 | ผ่าน |
| `hmi-security-scene-basic` · `supervisory` | `sprinkler_valve_closed` ใน 2 นาทีในระบบ | `on_supervisory()` 519–521 | ผ่าน |
| `hmi-pos-scene-basic` · `fridge_door` | `fridge_door_open` ใน 4 นาทีในระบบ | `alarms()` 393–394 | ผ่าน |
| ตัวอย่างอื่น (farm, healthcare, medical-devices, machine-control, environment, datacenter, fuel-station) | ดูในแท็บภารกิจของ Scene | ค้นชื่อ alarm ในโค้ด | โค้ชเฉลยบนจอ |

</div>

<p style="margin:.2em 0"><img src="img/course/s09-mission-air-low-pass.webp" alt="การ์ดภารกิจ Compressed air low ขึ้น Pass every check held in 2.2 s และข้อ Within 15 s the board reports the alarm air_low" style="height:70px;filter:none"> <img src="img/course/s09-mission-med-cabinet-pass.webp" alt="การ์ดภารกิจ The medication cabinet is left open ขึ้น Pass every check held in 3.6 s" style="height:70px;filter:none"></p>
<div class="credit">ภาพจาก BENTO Scene 0.7.3 (Emulator, ×10) · ผลในตาราง: ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 ตัวอย่างไม่แก้ รอบเดียวต่อแถว · เลขบรรทัดคือบรรทัดในไฟล์ตัวอย่างนั้น · ผลบนบอร์ดจริง โค้ชเฉลยบนจอ</div>

---

## กิจกรรม 1 เปิดหน้างานของสายฉัน

<div class="play">
<div>
<div class="shot"><img src="img/guide/m_tiny_02_choose_tiny_tank_th_dark.webp" alt="รายการเปลี่ยนระบบพร้อมช่องค้นหา พิมพ์ชื่อระบบแล้วคลิก"></div>
<div class="credit">ภาพจาก BENTO Scene · กด เปลี่ยนระบบ แล้วพิมพ์ชื่อระบบในช่องค้นหา (ไทยหรืออังกฤษก็ได้)</div>
</div>
<div>
<ol class="steps">
<li><span>ตรวจลายนิ้วมือไฟล์ (macOS <code>shasum -a 256</code> · Windows <code>Get-FileHash</code>) เทียบ <code>SHA256SUMS</code> ให้ตรงทุกหลัก (ติดตั้งแล้วข้ามได้)</span></li>
<li><span>เปิด BENTO Scene</span></li>
<li><span>กด <b>เปลี่ยนระบบ</b> แล้วเลือกระบบของสายตัวเอง (ดูหน้า "สายของฉัน") เช่น สายโรงงาน เลือก PET Bottling Line</span></li>
<li><span>ที่แผง <b>ต่อบอร์ด</b> อ่าน <b>คำนำหน้าหัวข้อ</b> เช่น <code>industry/</code> หรือ <code>elder/</code></span></li>
<li><span>ชี้เมาส์ที่อุปกรณ์ 3 ชิ้น อ่านการ์ดค่า 3 บรรทัด</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> คำนำหน้าเดียวกับบรรทัด <code>PREFIX</code> (บรรทัดที่ 6) ของตัวอย่างสายตัวเอง เช่น <code>"industry/"</code> ใน <code>hmi-industry-scene-basic</code> · <b>ผ่านเมื่อ</b> บอกโค้ชได้ว่าคำนำหน้าคืออะไร และการ์ดทั้ง 3 ใบเขียนอะไร (ชื่อ ค่า เกณฑ์)</div>
</div>
</div>

<div class="tip">① การ์ดหายหมด ให้กดแป้น L ② ค่าไม่ขยับ = กดหยุดไว้ ปุ่มขึ้นว่า <b>เล่น</b> → กด <b>เล่น</b> <img src="img/course/s08-speed-pause.webp" alt="กลุ่มความเร็ว ซ้าย หยุดอยู่ ปุ่มซ้ายสุดเป็นเล่น ขวา เดินที่ x1 ปุ่มซ้ายสุดกลับเป็นหยุด" style="height:30px;vertical-align:middle;filter:none;border-radius:4px"> (หยุดอยู่ เวลากับค่าบนการ์ดไม่ขยับ แต่แถวข้อความ MQTT ยังเข้ามา) ③ macOS ไม่ยอมเปิด: System Settings › Privacy &amp; Security › Open Anyway</div>


---

## กิจกรรม 2 ทำให้หน้างานเสีย: เล่นเหตุแล้วรีเซ็ต

<div class="play">
<div>
<div class="shot"><img src="img/guide/m_tiny_05_watch_the_mqtt_log_th_dark.webp" alt="แผงข้อความ MQTT และแผงเหตุขัดข้องเปิดอยู่"></div>
<div class="credit">ภาพจาก BENTO Scene · แผงข้อความ MQTT (ล่างซ้าย) และแผงเหตุขัดข้อง (ล่างขวา)</div>
</div>
<div>
<ol class="steps">
<li><span>เปิดสวิตช์ <b>แผงช่าง</b></span></li>
<li><span>ที่แผงข้อความ กดตัวกรอง <b>Scene</b><br>คลิกแถวหนึ่ง จด topic 1 ตัว คีย์ 2 คีย์</span></li>
<li><span>ที่แผงเหตุขัดข้อง กด 1 ปุ่มของระบบตัวเอง เลือกเหตุที่ใกล้ภารกิจในหน้า "ภารกิจของสาย" ที่สุด (เช่น สายโรงงาน: ลมอัดตก คู่กับ <code>air_low</code>)<br>ดูการ์ดแดง และค่าในแถว topic เดิม</span></li>
<li><span>กด <b>รีเซ็ตระบบ</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ปุ่มเหตุขึ้นกรอบแดง การ์ดที่เกี่ยวข้องเป็นสีแดง ค่าในแถว topic เปลี่ยน หลังรีเซ็ตกลับปกติ · <b>ผ่านเมื่อ</b> สมุดมี <code>เหตุ __ → topic __ คีย์ __ เปลี่ยนจาก __ เป็น __</code> และระบบกลับปกติหลังรีเซ็ต</div>
</div>
</div>

<div class="tip">① ไม่เห็นแผงล่าง แปลว่าสวิตช์แผงช่างยังปิด ② รายการไม่เลื่อน แปลว่าปุ่มสองขีดค้างอยู่ ③ เลือกเหตุที่มีคำว่า ต่ำ สูง หรือ ค้าง จะเห็นตัวเลขชัดที่สุด</div>

---

## กิจกรรม 3 อ่านโจทย์ของกรรมการ: ภารกิจ

<div class="play">
<div>
<div class="shot"><img src="img/course/s08-mission-farm.webp" alt="ฟาร์มผัก เลข 1 แท็บภารกิจ 10 และภารกิจเติมน้ำอัตโนมัติ เริ่มด้วยถังน้ำต่ำ 3 ข้อ เลข 2 ปุ่ม x10 และปุ่มเริ่ม เลข 3 ข้อกำลังนับและรอเงื่อนไข เลข 4 ไม่ผ่านข้อ 1 และทุกข้อหลังเลื่อนแผงลง" style="max-height:450px"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 ฟาร์มผัก ×10 ยังไม่มีบอร์ด (ของคุณคือระบบของสายตัวเอง) · ซ้ายก่อนกดเริ่ม ขวาหลังกดเริ่ม · เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<ol class="steps">
<li><span>เปิดแผงเหตุขัดข้อง แล้วกดแท็บ <b>ภารกิจ (N)</b><br>เลือกภารกิจของสายตัวเองตามหน้า "ภารกิจของสาย" เช่น <code>air_low</code> อ่าน <b>เริ่มด้วย … · N ข้อ</b> (คลิกแถวไม่ขยาย ข้อย่อยขึ้นหลังกดเริ่ม)</span></li>
<li><span>ถ้าแท็บขึ้นว่า "ภารกิจของระบบนี้เขียนสำหรับ ×N …" กด <b>ใช้ ×N</b> (ภาพ: ฟาร์มผักที่ ×10 ไม่ขึ้น)<br>กด <b>เริ่ม</b> ตอนยังไม่มีบอร์ด</span></li>
<li><span>อ่านทุกข้อ: <b>ภายใน … หลัง …</b> · <b>ต้องไม่เกิด:</b> (ขึ้น <b>เฝ้าดู</b>) · แผงเตี้ย เลื่อนลงจนเห็นข้อสุดท้าย</span></li>
<li><span>เขียนเป็นภาษาคน 3 บรรทัด แบบถังน้ำเล็ก แล้วดูผล (ผลของสายตัวเอง: โค้ชเฉลยบนจอ ถังน้ำเล็กขึ้น <b>ไม่ผ่าน</b> เพราะไม่มีบอร์ดสั่งปั๊ม)</span></li>
<li><span>ถ้าสายอยู่ในตาราง: เปิดตัวอย่างของสาย กด <b>Run on Emulator</b> แล้วกด <b>เริ่ม</b> ภารกิจอีกรอบ (Scene เปิดอยู่)</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> สายที่มี <b>ผ่าน</b> ในตาราง ขึ้น <b>ผ่าน</b> (Scene 0.7.3 Emulator) สายอื่นโค้ชเฉลยบนจอ · <b>ผ่านเมื่อ</b> มีภาษาคน 3 บรรทัด และอธิบายได้ว่าทำไมขึ้น <b>ไม่ผ่าน</b> และ <b>ยังตัดสินไม่ได้</b> ต่างจาก ไม่ผ่าน อย่างไร</div>
</div>
</div>

<div class="tip">① <b>ภายใน … วินาที</b> นับวินาทีจริง · <b>ภายใน … นาทีในระบบ</b> นับเวลาของระบบ วงเล็บ (= …) คือเวลาจริงที่ความเร็วตอนนั้น ② ภารกิจส่วนใหญ่ตรวจคำเตือนที่บอร์ดส่งไป <code>&lt;คำนำหน้า&gt;gateway/status</code></div>

---

## กิจกรรม 4 (1/3) พาจอหน้างานเข้าระบบ: แชร์ Scene แล้วสร้างรหัส

<div class="play" style="grid-template-columns:1.45fr 1fr">
<div>
<div class="shot"><img src="img/course/s08-pair-share.webp" alt="เลข 1 ปุ่มตั้งรหัสลับแล้วแชร์ในเครือข่ายนี้ และปุ่มแชร์ตอนนี้ เลข 2 ฟอร์มจับคู่บอร์ด บทบาทผู้ควบคุม สั่งงานได้ กล่องหัวข้อที่ไม่ติ๊กไว้ให้ และปุ่มสร้างรหัส"></div>
<div class="credit">ภาพจาก BENTO Scene 0.6.9 · หัวข้อในภาพเป็นของฟาร์มผัก ของคุณคือ &lt;คำนำหน้า&gt;gateway/status · เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<ol class="steps">
<li><span>reTerminal ก่อน 2.3.3: ตรวจว่า <b>โหมด TLS ของโบรกเกอร์</b> <b>ปิด</b> อยู่<br>กดป้าย <b>เครื่องนี้เท่านั้น</b><br>กด <b>ตั้งรหัสลับแล้วแชร์ในเครือข่ายนี้</b> ตั้งรหัสลับ ≥ 12 ตัว (เก็บไว้เอง)<br>กด <b>แชร์ตอนนี้</b></span></li>
<li><span>กดป้าย <b>แชร์แล้ว</b> แล้วกด <b>จับคู่บอร์ด</b><br>ช่อง <b>ชื่อบอร์ด</b> พิมพ์ <code>ret-&lt;เลขโต๊ะ&gt;</code> เลือก <b>ผู้ควบคุม (สั่งงานได้)</b> ที่ช่อง <b>บทบาท</b><br>ติ๊ก <code>&lt;คำนำหน้า&gt;gateway/status</code> เอง (หัวข้อไม่ติ๊กไว้ให้)<br>เลื่อนลงกด <b>สร้างรหัส</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ป้ายเปลี่ยนเป็น <b>แชร์แล้ว · เฉพาะที่จับคู่</b> แล้วจึงมีปุ่ม <b>จับคู่บอร์ด</b> · ป้ายยังไม่เปลี่ยน: รหัสลับสั้นกว่า 12 ตัว ตั้งใหม่ให้ยาวพอ</div>
</div>
</div>

---

## กิจกรรม 4 (2/3) ต่อ reTerminal กับ BENTO IDE ด้วย PIN

<p style="font-size:.9em"><b>ทำครั้งเดียวต่อคาบ</b> ตอนส่งตัวอย่างลงบอร์ดครั้งแรก IDE จะขอให้จับคู่ก่อน</p>

<ol class="steps" style="font-size:.82em;margin:.1em 0;padding-left:1.3em">
<li><span>ที่หน้า <b>Welcome</b> ของ BENTO IDE กดการ์ด <b>BENTO RPi (reTerminal)</b> กด <b>Examples</b> ค้น <code>hmi-industry-scene-basic</code> (หรือตัวอย่างของสายตัวเอง) กด <b>Open in Python</b> แล้วกด <b>Program to Device</b></span></li>
</ol>

<div class="trio" style="grid-template-columns:repeat(4,1fr);gap:10px;font-size:.95em">
<figure><img src="img/course/rt_step2_ide_pin_card_masked.webp" alt="การ์ด Program your BENTO RPi ใน IDE บอกให้เปิด Settings BENTO IDE ที่ reTerminal และพิมพ์ PIN 6 หลัก ตัวเลขถูกปิดไว้" style="max-height:210px"><figcaption><b>① IDE</b> ขึ้นการ์ด <b>Program your BENTO RPi</b> พร้อม PIN 6 หลัก (หมดอายุใน 2 นาที)</figcaption></figure>
<figure><img src="img/course/rt_step1_settings_bento_ide.webp" alt="หน้า Settings BENTO IDE บน reTerminal มีช่องว่าง 6 ช่องสำหรับ PIN จาก IDE และแป้นตัวเลข" style="max-height:210px"><figcaption><b>② reTerminal</b> เปิด <b>Settings › BENTO IDE</b> พิมพ์ PIN 6 หลักจาก IDE</figcaption></figure>
<figure><img src="img/course/rt_step3_board_pin_pad_empty.webp" alt="หน้าจอ reTerminal Enter your BENTO PIN พร้อมแป้นตัวเลข ยังไม่มีตัวเลข" style="max-height:210px"><figcaption><b>③ reTerminal</b> ถาม <b>Enter your BENTO PIN</b> พิมพ์ PIN ของเจ้าของบอร์ด (โค้ชบอก) แล้วแตะ <b>OK</b></figcaption></figure>
<figure><img src="img/course/rt_step4_is_this_your_board_masked.webp" alt="การ์ด Is this your board? ใน IDE มีปุ่ม No และ Yes ชื่อบอร์ดถูกปิดไว้" style="max-height:210px"><figcaption><b>④ IDE</b> ถาม <b>Is this your board?</b> กด <b>Yes</b></figcaption></figure>
</div>

<div class="see" style="background:#e8f5e9;border-left:6px solid #2e7d32;border-radius:8px;padding:.25em .7em;margin-top:.4em;font-size:.78em"><b>ควรเห็น</b> TERMINAL ของ IDE ขึ้น <b>Upload Successful</b> และโปรแกรมทำงานบนบอร์ด จอ reTerminal ขึ้นหน้าจอของตัวอย่าง · <b>บอร์ดไม่พร้อม</b> กด <b>Run on Emulator</b> แล้วทำต่อที่หน้าถัดไปบน Emulator</div>

<div class="credit">ภาพจาก BENTO IDE และจอ reTerminal จริง (ตัวเลข PIN และชื่อบอร์ดถูกปิดไว้) · อย่าจด PIN ลงไฟล์ ใบงาน หรือภาพที่จะส่ง</div>

---

## กิจกรรม 4 (3/3) ดูโค้ชใส่รหัสที่ reTerminal แล้วกดรับเข้า

<div class="play" style="grid-template-columns:1.45fr 1fr">
<div>
<div class="shot"><img src="img/course/s08-pair-join.webp" alt="เลข 3 แผ่นรหัสจับคู่บอร์ดและปุ่มเสร็จ เลข 4 การ์ดบอร์ดขอเข้าร่วม และปุ่มรับเข้า" style="max-height:300px"></div>
<div class="credit">ภาพสำรองจาก BENTO Scene 0.6.9 · การ์ดข้อ 4 จาก Eva Kit จริง · เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<p><b>โค้ชสาธิตข้อ 1–2 บน reTerminal ของโค้ช</b> บอร์ดพร้อมแล้วทำตามได้ · ก่อนเริ่ม ต่อ reTerminal กับ BENTO IDE ให้เสร็จตามหน้าก่อนหน้า (PIN จาก IDE และ PIN ของเจ้าของบอร์ด) แล้วกด <b>Yes</b> ที่ <b>Is this your board?</b></p>
<ol class="steps" style="counter-reset:st 2">
<li><span>ที่ช่อง TERMINAL ของ BENTO IDE พิมพ์ <code>mqtt.pair(..., timeout=120)</code><br>ใส่รหัสและ IP:พอร์ตจากแผ่นรหัส</span></li>
<li><span>ที่ Scene กด <b>รับเข้า</b> ในการ์ด <b>บอร์ดขอเข้าร่วม</b><br>กด <b>เสร็จ</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ชื่อ <code>ret-&lt;เลขโต๊ะ&gt;</code> ขึ้นใน <b>บอร์ดและเบราว์เซอร์ที่จับคู่แล้ว</b> · <b>บอร์ดไม่พร้อม</b> ดูภาพนี้ และดูโค้ชจับคู่ที่ Emulator ด้วย QR บนแผ่นรหัส</div>
</div>
</div>

<div class="tip">① <code>cannot reach</code> แปลว่า Wi-Fi คนละวง หรือไฟร์วอลล์ของ Mac กันไว้ ② รหัสหมดอายุ ให้สร้างรหัสใหม่ ③ reTerminal ใช้ <code>timeout=</code> (วินาที) อย่าสลับกับ Eva Kit</div>


---

## งานรวม (ระดับ 5): ส่งจอลง reTerminal แล้วต่อ Scene ให้ขึ้น LIVE

<div class="play" style="grid-template-columns:.55fr 1.45fr">
<div>
<div class="shot"><img src="img/course/rt_board_hmi-industry-scene-basic.webp" alt="จอ hmi-industry-scene-basic สายบรรจุขวด PET บน reTerminal ป้ายล่างซ้าย SIM Set SCENE_IP first" style="max-height:120px"></div>
<div class="shot"><img src="img/guide/rb_reterminal_local_10.webp" alt="Scene ตอนบอร์ดจับคู่แล้วต่ออยู่ และภารกิจผ่านครบทุกข้อ" style="max-height:120px"></div>
<div class="credit">บน: จอ reTerminal จริงหลัง Program to Device ก่อนใส่ที่อยู่ Scene (ป้ายล่างซ้าย SIM Set SCENE_IP first) · ล่าง: ภาพจากคู่มือ BENTO Scene บอร์ดจับคู่แล้ว (ระบบสภาพอากาศ)</div>
</div>
<div>
<p style="font-size:.9em"><b>ก่อนเริ่ม</b> reTerminal จับคู่กับ Scene แล้ว และต่อ BENTO IDE อยู่</p>
<ol class="steps" style="font-size:.88em">
<li><span>ถ้ายังไม่ได้ส่งตัวอย่างลงบอร์ด ทำตามหน้า "ต่อ reTerminal กับ BENTO IDE ด้วย PIN": กด <b>Examples</b> ค้น <code>hmi-&lt;ชุด&gt;-scene-basic</code> ของสาย (id ตามหน้า "สายของฉัน") กด <b>Open in Python</b> แล้ว <b>Program to Device</b> จอจะขึ้นป้าย <b>SIM</b> ก่อน</span></li>
<li><span>ต่อ Scene (โค้ชสาธิตก่อน): ที่ Scene แผง <b>ต่อบอร์ด</b> กด <b>▸ วิธีต่อบอร์ดใหม่</b> กดไอคอน <b>คัดลอก</b> ของกล่อง ใน IDE ลากเลือกบรรทัด 1–6 แล้ววางทับ</span></li>
<li><span>กด <b>Program to Device</b> (ถ้าถาม <b>Replace main.py on the board?</b> กด Replace) แล้วรอป้ายมุมจอเปลี่ยน <b>SIM</b> เป็น <b>LIVE</b></span></li>
<li><span>แตะ <b>ส่งสถานะ</b> บนจอ ที่ Scene แผงข้อความ กดตัวกรอง <b>บอร์ด</b></span></li>
<li><span>เล่นเหตุจากกิจกรรม 2 ดูว่าจอเปลี่ยนตามไหม แล้วกด <b>รีเซ็ตระบบ</b></span></li>
</ol>
<div class="boss" style="font-size:.88em"><b>ควรเห็น (โค้ชเห็นครบ 3 = ผ่าน):</b> ป้าย LIVE บนจอ · ชื่อบอร์ดใต้หัวข้อ <b>บอร์ด</b> ในแผงต่อบอร์ด · แถว <code>gateway/status</code> ที่มาจากบอร์ด</div>
<div class="see" style="font-size:.88em"><b>บอร์ดไม่พร้อม</b> ข้อ 3 กด <b>Run on Emulator</b> แทน แล้วกด <b>เริ่ม</b> ภารกิจของสายที่ Scene ควรเห็น <b>ผ่าน</b> ถ้าสายอยู่ในหน้า "ภารกิจของสาย" (Scene 0.7.3 Emulator) สายอื่น โค้ชเฉลยบนจอ</div>
</div>
</div>

<div class="tip" style="font-size:.9em">① ค้าง SIM: 5 บรรทัดยังเก่า หรือ Scene ยังไม่แชร์ ② หลุดตอนแตะส่งสถานะ: จับคู่ไว้ไม่ใช่ผู้ควบคุม หรือไม่ได้ติ๊ก <code>gateway/status</code> ③ TERMINAL ไม่ขึ้นบรรทัดแรก ๆ หลัง Restarted MicroPython: ดูที่จอบอร์ด หรือกด Ctrl+C แล้ว Run อีกครั้ง ④ ใบงานข้อ 8</div>


---

## ความสามารถเพิ่มเติม (ไม่บังคับ) ทำเพิ่มถ้าเสร็จเร็ว

<div class="cols">
<div>
<div class="shot"><img src="img/guide/rb_eva_local_03.webp" alt="แผงต่อบอร์ดของ Scene มีบอร์ดสองตัวขึ้นพร้อมกัน" style="max-height:250px"></div>
<div class="quest"><b class="lv">เพิ่มเติม 1</b> <span class="dev eva">Eva Kit</span> เข้าหน้างานด้วย (โค้ชสาธิตก่อน) · <b>จับคู่บอร์ด</b> อีกครั้งชื่อ <code>eva-&lt;โต๊ะ&gt;</code> → <b>สร้างรหัส</b> (รหัสใช้ครั้งเดียว) → TERMINAL ของ Eva Kit <code>mqtt.pair(..., timeout_ms=120000)</code> → <b>รับเข้า</b> → เปิดตัวอย่างจากช่อง Eva Kit ในหน้า "สายของฉัน" วาง 5 บรรทัดแบบงานรวม ไม่ต้องแก้ <code>CLIENT</code><br><b>ควรเห็น:</b> บอร์ดสองตัวขึ้นในรายการพร้อมกัน · <b>Eva Kit ไม่พร้อม:</b> ดูภาพนี้ แล้ว <b>Run on Emulator</b> ตัวอย่างเดิมแทน</div>
</div>
<div>
<div style="overflow:hidden;width:508px;height:186px;border-radius:10px;border:1px solid #cfd8dc;margin:0 auto"><img src="img/guide/mission_tab_pass.webp" alt="แท็บภารกิจขึ้นผ่านครบทุกข้อ" style="display:block;max-width:none;width:1200px;margin:-640px 0 0 -680px;filter:none"></div>
<div class="quest"><b class="lv">เพิ่มเติม 2</b> <span class="dev scene">Scene</span> ให้ Scene ตัดสิน · กด ใช้ ×N ถ้าขึ้น แล้วกด เริ่ม ภารกิจจากกิจกรรม 3 ตอน reTerminal LIVE แล้วบอกได้ว่าตัวอย่าง basic ขาดคำเตือนอะไร (ผลของสายนอกตาราง: โค้ชเฉลยบนจอ)</div>
<div class="quest"><b class="lv">เพิ่มเติม 3</b> สลับ ×1 กับ ×10 จับเวลาว่าค่าหลักบนการ์ดเปลี่ยนเร็วขึ้นราวกี่เท่า เขียน 1 ประโยคว่าทำไมภารกิจที่ ×10 จบใน 1–2 นาที</div>
</div>
</div>

<div class="credit">ภาพจาก BENTO Scene · เพิ่มเติม 1: จับคู่ Eva Kit ไม่ได้ ให้จดข้อความที่ขึ้นไว้แล้วหยุด Scene ที่แชร์แบบเฉพาะที่จับคู่ไม่รับบอร์ดที่ยังไม่จับคู่</div>

---

## เพิ่มเติม 4 (Eva Kit) เปิดจอบ่อปลา ไม่ต่อ Scene

<div class="play">
<div>
<div class="duo"><figure><img src="img/course/eva-fish-2-open.webp" alt="การ์ดบ่อปลาอัจฉริยะใน Examples และปุ่ม Open in Python" style="max-height:200px"></figure><figure><img src="img/course/eva-fish-4-running.webp" alt="ขึ้น Upload Successful และ Your program is running on the board" style="max-height:200px"></figure></div>
<div class="credit">ภาพจาก BENTO IDE ที่ต่อ Eva Kit อยู่ · ตัวอย่าง <a href="https://ide.bentoedge.com/?example=hmi-farm-fish-pond" target="_blank"><code>hmi-farm-fish-pond</code></a></div>
</div>
<div>
<ol class="steps">
<li><span>ที่ BENTO IDE ต่อ Eva Kit ให้ป้ายเป็น <b>Connected</b> (Welcome › PSoC Edge Eval Kit › Connect › KitProg3)</span></li>
<li><span>กด <b>Examples</b> พิมพ์ <code>Fish Pond</code> คลิกการ์ด แล้วกด <b>Open in Python</b></span></li>
<li><span>กด <b>Program to Device</b> (ถ้าถาม Replace กด Replace)</span></li>
<li><span>หมุนลูกบิด POTEN แทนหัววัดออกซิเจน ดูค่าออกซิเจนบนจอ แล้วแตะ <b>ให้อาหารตอนนี้</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ขึ้น Upload Successful และโปรแกรมรันบนบอร์ด · TERMINAL หยุดที่ <code>&gt;&gt;&gt;</code> เพราะโปรแกรมนี้ไม่พิมพ์อะไร ผลอยู่ที่จอบอร์ด · จอนี้ไม่มีป้าย SIM/LIVE เพราะไม่ต่อ Scene · <b>Eva Kit ไม่พร้อม:</b> กด <b>Run on Emulator</b> แล้วหมุนลูกบิดในแผง 🔌 HW</div>
<div class="tip">ใช้จริง: ฟาร์มปลาเฝ้าออกซิเจนในน้ำและสั่งเครื่องตีน้ำ ค่า pH กับอุณหภูมิบนจอเป็นค่าจำลอง Eva Kit ไม่มีเซนเซอร์อุณหภูมิ</div>
</div>
</div>


---

## ผสมจริง + จำลอง ขั้น A: บอร์ดจริงอ่านเซนเซอร์จำลอง

<div class="quest"><b class="lv">ผสมจริง + จำลอง</b> reTerminal จริงอ่านค่าจากอุปกรณ์จำลองของ Scene<br><b>ทำ:</b> ฟาร์มผัก: ตัวอย่าง <code>hmi-farm-scene-basic</code> ฟังหัวข้อ <code>farm/field/soil1</code> ค่าอยู่ใต้คีย์ <code>soil</code> สายอื่นหา 1 ค่าที่ตัวอย่างของตัวเองอ่านจาก Scene แล้วจดหัวข้อกับคีย์<br><b>ควรเห็น:</b> แถว <code>farm/field/soil1</code> ในแผงข้อความ MQTT (<code>T_SOIL</code> บรรทัด 80 ของ <code>hmi-farm-scene-basic</code>) · <b>ผ่านเมื่อ:</b> ชี้ได้ว่าค่าดิน (หรือค่าของสายตัวเอง) บนจอ reTerminal มาจากหัวข้อไหน และเป็นของ <b>จำลอง</b> · <b>บอร์ดไม่พร้อม:</b> กด Run on Emulator ตัวอย่างเดียวกัน แล้วดูแถวเดียวกันในแผงข้อความ</div>

<div class="tip">ป้าย <b>จริง</b> / <b>จำลอง</b> และคอลัมน์ <b>ที่มา</b> บอกว่าค่ามาจากไหน ขั้นเต็มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/HYBRID_th.md" target="_blank">ผสมจริง + จำลอง</a> ขั้น D (แทน gateway หรือ PLC) จะมาทีหลัง</div>

---

## ใช้โบรกเกอร์ห้องเรียน broker.bentoedge.com

<div class="quest"><b class="lv">โบรกเกอร์ห้องเรียน</b> รู้ว่าบอร์ดและจอใช้ broker ของ Scene ที่จับคู่<br><b>ทำ:</b> Eva Kit และ reTerminal ใช้ broker ของ Scene ที่จับคู่ ตามเดิม ไม่ต้องพิมพ์ broker โบรกเกอร์ห้องเรียน<br><b>ผ่านเมื่อ:</b> บอกได้ว่าข้อมูลของงานผ่าน broker ของ Scene ที่จับคู่</div>

<div class="tip">ทางหลักคือ TLS พอร์ต <code>8886</code> (ใบรับรองสาธารณะ ไม่ต้องติดตั้งไฟล์) Eva Kit ต้องเฟิร์มแวร์ 1.13.4 ขึ้นไปและต่อได้เฉพาะ <code>broker.bentoedge.com</code> เก่ากว่านั้นใช้ทางสำรอง <code>1884</code> (ไม่เข้ารหัส) · reTerminal ใช้ทางสำรอง <code>1884</code> · <code>mosquitto</code> และ Python (paho 2) ใช้ได้ทั้งสองพอร์ต · ใช้ทางจับคู่กับ Scene ตามเดิม หน้าเว็บใช้ <code>wss</code> <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/CLASS_BROKER_th.md" target="_blank">ค่าที่ต้องใช้ topic และเมื่อต่อไม่ได้</a></div>

---

## สนามของฉัน: ภารกิจของกลุ่มบนบอร์ดจริงครั้งแรก

<div class="cols"><div>

<div class="quest"><b class="lv">หน้างานของกลุ่ม</b> ย้ายตัวอย่างของกลุ่มจาก Emulator ขึ้น reTerminal ที่จับคู่แล้ว<br><b>ทำ:</b> 4 ขั้นของสนามของฉัน แต่ใช้ 5 บรรทัดของ Scene ที่แชร์แล้ว (<code>BROKER</code> เป็น IP ของโน้ตบุ๊ก) กลุ่ม B ทำ <code>auto_fill</code> ได้ตั้งแต่คาบนี้ (ผลที่ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 เป็นของ <code>hmi-farm-scene-mid</code> อ่านและรันใน Emulator เท่านั้น ไม่ใช่ผลบน reTerminal)<br><b>ผ่านเมื่อ:</b> ชื่อ reTerminal ขึ้นในแผงต่อบอร์ด และมีภาพผลภารกิจพร้อมเหตุผล</div>

<div class="tip">สี่ขั้นทุกคาบ: ① ทายจากการ์ดภารกิจ ② คลิก <code>on_&lt;id&gt;()</code> ในแผง OUTLINE แล้วรันบนบอร์ดหรือ Emulator ที่ต่อ Scene ③ แก้ให้เป็นของฉัน ④ ให้ภารกิจตัดสิน ตารางกลุ่มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/MY_SCENE_th.md" target="_blank">สนามของฉัน</a></div>

</div><div class="c40">
<div class="shot"><img src="img/course/myscene-s09-ret.webp" alt="แถวบอร์ด bento-farm-mid และการ์ดผลภารกิจเติมน้ำอัตโนมัติ (ภาพตัวอย่างจาก Scene 0.6.9)" style="max-height:360px"></div>
<div class="credit">ภาพตัวอย่างหน้าตาการ์ดจาก BENTO Scene 0.6.9 ① แถวบอร์ดในแผงต่อบอร์ด ② การ์ดผลภารกิจ auto_fill · ผลของกลุ่มเรา โค้ชเฉลยบนจอ</div>
</div></div>

---

## ติดขัด? อาการที่เจอบ่อย

<div class="cols">
<div>

| อาการ | ลองทำ |
|---|---|
| IP เครื่องนี้ = `127.0.0.1` | ยังไม่แชร์ → กิจกรรม 4 ข้อ 1 |
| ค้าง SIM | 5 บรรทัดยังเก่า · Scene ไม่แชร์ · Wi-Fi คนละวง |
| แตะส่งสถานะแล้วหลุด | จับคู่เป็นผู้อ่านอย่างเดียว / ไม่ติ๊กหัวข้อ → จับคู่ใหม่ |
| เปลี่ยนระบบแล้วบอร์ดเงียบ | คำนำหน้าหัวข้อเปลี่ยน → คัดลอก 5 บรรทัดใหม่ |
| สองบอร์ดผลัดกันหลุด | ชื่อซ้ำ → จับคู่คนละชื่อ · บอร์ดไม่จับคู่: แก้ `CLIENT` |
| `AttributeError` คำว่า pair | อัปเดตแพ็กเกจ BENTO หรือเฟิร์มแวร์ |

</div>
<div class="c40">
<div class="shot"><img src="img/guide/w6_locked.webp" alt="Scene ที่แชร์แบบเฉพาะที่จับคู่ ที่อยู่ถูกปิดทับ" style="max-height:250px"></div>
<div class="credit">ภาพจาก BENTO Scene · แชร์แบบเฉพาะที่จับคู่แล้ว ช่อง IP ไม่ใช่ 127.0.0.1</div>
<div class="warn">อย่าใส่ IP ที่ไม่มีอยู่จริงในบอร์ด บอร์ดอาจค้างนานตอนต่อ MQTT ปล่อย <code>SCENE_IP = ""</code> ไว้จนกว่า Scene จะแชร์</div>
</div>
</div>

---

<!-- _class: sec -->

<div class="when">2:35 – 2:45 · Design Thinking</div>

# Empathize อีกรอบ จากมุมของหน้างาน

<div class="lead">รอบนี้ดูจากหน้างานใน Scene ที่เราเล่นเหตุขัดข้องเอง</div>

<div class="files one page">
<div class="fh">ใบงาน design-thinking/dt-1-empathize_th.md</div>
<div class="f">1. เลือกคนหน้างาน 1 บทบาท เช่น หัวหน้ากะ ผู้ดูแลเวรดึก เจ้าหน้าที่ศูนย์เมือง พนักงานห้องเย็น</div>
<div class="f">2. ตอนเล่นเหตุขัดข้อง ถามแทนเขา: รู้ตัวจากอะไร ต้องเดินไปไหน ต้องบอกใครต่อ</div>
<div class="f">3. เติม Empathy Map อีกชุด (พูด · ทำ · คิด · รู้สึก) แล้วเทียบกับคนที่สัมภาษณ์คาบ 2: เหมือน 1 ข้อ ต่าง 1 ข้อ</div>
<div class="f">4. ปัญหา MVP ใหม่ 1 ประโยค: "__(คน)__ ต้องรู้ __(อะไร)__ ภายใน __(เวลา)__ เพราะ __(ถ้าไม่รู้จะเกิดอะไร)__"</div>
</div>

---

<!-- clip:begin -->
## คลิปประจำสัปดาห์ที่ 9: คลิปความรู้

<div class="clip"><b>โค้ชสุ่มให้คุณ 1 หัวข้อจากการ์ดข้างล่าง</b> ทำคลิป ยาวไม่เกิน 2:00 นาที · แนะนำแนวตั้ง 9:16 (แนวนอนก็ได้) อธิบายให้เพื่อนเข้าใจ แล้วส่งที่ space.bentoedge.com ส่งก่อนคาบ 10 หัวข้อหนึ่งมีคนได้ 3–4 คนรวมคุณ จึงต้องยกตัวอย่างจากหน้างานของตัวเอง คลิปจะได้ไม่ซ้ำกัน</div>

<div class="cards clipcards anim-in">
<div class="card" style="background:#124e78"><b>a1 หน้างานจำลอง: ทำไมต้องลองกับ Scene ก่อนหน้างานจริง</b>หน้างานจำลองต่างจากหน้างานจริงตรงไหน ลองอะไรได้ที่หน้างานจริงลองไม่ได้ และอะไรที่หน้างานจำลองยังบอกไม่ได้<span class="where">อ่านที่ สไลด์ "ทำไมต้องมีหน้างานจำลอง"</span></div>
<div class="card" style="background:#6a1b9a"><b>a2 ใครต่อ Scene ได้บ้าง: เครื่องนี้เท่านั้น กับ แชร์เฉพาะที่จับคู่</b>สองสภาพนี้ต่างกันอย่างไร รหัสลับของเจ้าของใช้ทำอะไร และบทเรียนที่ 0 บอกอะไรเรื่องระบบที่ทำงานได้แต่ยังไม่ได้ล็อก<span class="where">อ่านที่ สไลด์ "ใครต่อ Scene ได้บ้าง: บทเรียนที่ 0"</span></div>
<div class="card" style="background:#00695c"><b>a3 การจับคู่บอร์ด: รหัสใช้ครั้งเดียว บทบาท และหัวข้อที่สั่งได้</b>ทำไมรหัสจับคู่ใช้ได้ครั้งเดียว บทบาทของบอร์ดกำหนดอะไร และตัวอย่างรู้เองได้อย่างไรว่าจับคู่แล้วหรือยัง<span class="where">อ่านที่ สไลด์ "จับคู่ reTerminal: 4 หน้าจอที่จะเห็น" และ "หัวใจของโค้ด"</span></div>
<div class="card" style="background:#bf360c"><b>a4 ภารกิจ: Scene ตรวจงานให้อย่างไร</b>ข้อแบบ "ภายใน … วินาที หลัง …" กับ "ต้องไม่เกิด" ต่างกันอย่างไร ทำไมต้องเดินที่ความเร็วที่ภารกิจเขียนไว้ (ปุ่ม ใช้ ×N) และภารกิจไม่ผ่านบอกอะไรเราได้บ้าง<span class="where">อ่านที่ สไลด์ "ภารกิจ คือโจทย์ภาคปฏิบัติที่ Scene ตรวจให้"</span></div>
</div>

<div class="tip"><b>เล่า 3 เรื่อง</b> ① มันคืออะไร ② มีประโยชน์อย่างไร ③ เทคนิคง่าย ๆ ที่ช่วยให้เข้าใจ เช่น เปรียบเทียบกับของใกล้ตัว<br>ห้ามมีรหัส Wi-Fi รหัสผ่าน หรือข้อมูลส่วนตัวของคนอื่น <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/clips/README_th.md" target="_blank">อ่านกติกาเต็ม</a></div>

---

<!-- clip:end -->

<!-- video:8vbf9MZMOCY -->
## การบ้าน ดูวิดีโอ: Hardware in the Loop Testing

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/8vbf9MZMOCY" title="Hardware in the Loop Testing" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>Hardware in the Loop Testing</b><br>ช่อง MATLAB · ราว 4 นาที<br><a href="https://www.youtube.com/watch?v=8vbf9MZMOCY" target="_blank" rel="noopener">youtube.com/watch?v=8vbf9MZMOCY</a></p>
<p><b>ดูอะไร:</b> ดูว่าบอร์ดควบคุมตัวจริงคุยกับโรงงานจำลอง เหมือนต่อกับเครื่องจริง</p>
<p><b>ดูแล้วตอบ:</b> ตอนส่งคำสั่งให้ปั๊มใน Scene เราจะเช็กอย่างไรว่าเครื่องทำตามจริง ไม่ใช่แค่ส่งออกไปแล้ว</p>
</div>
</div>

---

<!-- /video:8vbf9MZMOCY -->

## สรุปท้ายคาบ (5 นาที)

```
s09 | กิจกรรม _/5 | มั่นใจ _/5 | สาย ____ ระบบ ____ | ติด: ________ | คาบหน้าจะลอง: ________
```

<div class="cols">
<div>

**วันนี้ได้อะไร**

<div class="anim-in">
<p>Scene เป็นหน้างานจำลองที่กดให้เสียได้</p>
<p>การ์ดแสดงค่าที่ Scene จำลอง ค่าที่บอร์ดเห็นจริงดูจาก<b>ข้อความ MQTT</b></p>
<p>ภารกิจคือเกณฑ์ผ่านที่เขียนไว้ล่วงหน้า</p>
<p>Scene รับเฉพาะบอร์ดที่จับคู่ และให้สิทธิ์เท่าที่ติ๊กไว้</p>
</div>

</div>
<div class="c45">

**คาบหน้า (คาบ 10)**

ภารกิจระดับกลางของสายตัวเอง แผงรีจิสเตอร์ PLC และปรับ Smart HMI ใน HMI Studio ตามมาตรฐาน 13 ข้อ

<div class="tip">ก่อนคาบหน้า: เปิดแท็บภารกิจของระบบตัวเอง อ่านชื่อภารกิจและบรรทัด เริ่มด้วย … ให้ครบทุกข้อ</div>

</div>
</div>
