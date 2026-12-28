---
marp: true
theme: default
paginate: true
transition: fade
header: "ชุดเก่า ไม่ใช้อ้างอิง · [สไลด์ชุดปัจจุบัน](v2-s06.html) · [หน้าหลักคอร์ส](../index.html#s06)"
title: "คาบที่ 6 จอหน้างาน reTerminal และ HMI Studio: Embedded Systems Integration"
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
/* ---- รอบตัด 12-07: ศัพท์ ด่าน การบ้าน บันได LVGL ---- */
.miss { background:#fff3e0; border-left:6px solid #ef6c00; border-radius:8px; padding:.2em .7em; margin:.3em 0; font-size:.74em; color:#5d4037; }
.lad { display:flex; gap:6px; margin:.1em 0 .35em; }
.lad div { flex:1; border-radius:8px; padding:3px 6px; font-size:.5em; line-height:1.25; background:#eceff1; color:#455a64; border-top:4px solid #b0bec5; }
.lad div.on { background:#e0f2f1; color:#004d40; border-top-color:#00897b; font-weight:700; }
.vocab { display:grid; grid-template-columns:repeat(5,1fr); gap:10px; margin-top:.3em; }
.vocab div { background:#f6f8fa; border:1px solid #cfd8dc; border-radius:12px; padding:8px 10px; font-size:.66em; line-height:1.35; }
.vocab b { display:block; font-size:1.3em; color:#124e78; margin:.25em 0 .15em; }
.vocab img, .vocab svg { width:100%; height:150px; object-fit:contain; background:#0d1117; border-radius:8px; filter:none; }
.ticks { list-style:none; padding:0; margin:.3em 0; font-size:.86em; }
.ticks li { display:flex; gap:12px; align-items:flex-start; margin:.45em 0; }
.ticks li::before { content:""; flex:0 0 26px; height:26px; border:3px solid #124e78; border-radius:5px; background:#fff; margin-top:2px; }
.hw { display:grid; grid-template-columns:repeat(3,1fr); gap:14px; }
.hw > div { background:#f3f6fb; border:1px solid #d6deea; border-radius:10px; padding:8px; font-size:.58em; line-height:1.35; }
.hw iframe { width:100%; height:170px; border-radius:6px; }
.hw p { margin:.2em 0; }
.qs { display:grid; grid-template-columns:repeat(6,1fr); gap:8px; margin:.1em 0 .3em; }
.qs div { background:#f4f8fc; border:2px solid #124e78; border-radius:10px; padding:4px 6px; font-size:.5em; line-height:1.3; }
.qs b { display:block; font-size:1.15em; color:#124e78; }
.qs svg { height:34px; width:auto; display:block; margin:.15em 0; }
.lv3 { display:grid; grid-template-columns:repeat(3,1fr); gap:10px; }
.lv3 figure { margin:0; } .lv3 img { width:100%; max-height:190px; object-fit:contain; background:#0d1117; border-radius:8px; border:1px solid #cfd8dc; filter:none; }
.lv3 figcaption { font-size:.55em; }
/* ---- กล่องสว่างบนสไลด์พื้นเข้ม และเลขหน้า ---- */
section.sec .dots, section.sec .dots p, section.sec .goal, section.sec .goal p, section.sec .goal li { color:#263238; }
section.sec .dots code, section.sec .goal code { background:#263238; color:#ffe082; }
section.sec::after { color:#fff; }
section.sec .credit { color:#e3f2fd; } section.sec .credit code { color:#263238; }
</style>

<!-- _class: cover -->
<!-- _paginate: false -->

![bg right:44% vertical contain](img/ex/hmi-industry-scene-basic.webp)
![bg contain](img/guide/hmi-industry-3level-reterminal.webp)

# คาบ 06 จอหน้างานบน reTerminal

## Smart HMI และ HMI Studio

> **ถามก่อนว่าใครดูจอ และดูแล้วจะตัดสินใจอะไร แล้วค่อยเลือกวิดเจ็ต**

Embedded Systems Integration คาบ 6 จาก 15

---

## วันนี้ทำอะไร

<div class="think" style="margin-top:0"><b>ทำไม:</b> คนหน้างานมักเหลือบดูจอแล้วตัดสินใจเลย จอที่ขึ้น 0 ตอนสายข้อมูลขาด ทำให้เขาเชื่อว่าถังว่างจริง วันนี้เราทำจอที่อ่านออกเร็ว โดยใช้ "ทดสอบ 3 วินาที" ที่คอร์สตั้งขึ้นเอง (ไม่ใช่มาตรฐาน) และบอกตรง ๆ ว่าค่าไหนเป็นค่าจำลอง</div>

<div class="tiles anim-in" style="grid-template-columns:repeat(3,1fr);gap:8px">
<div class="tile" style="display:flex;gap:8px"><img src="img/ex/hmi-industry-scene-basic.webp" alt="จอสายบรรจุขวด PET ความเร็วสาย 131 ขวดต่อนาที" style="width:120px;height:auto;flex:none;object-fit:contain;background:#0d1117;align-self:flex-start"><div><b class="t">กิจกรรม 1 รันจอโรงงาน อ่านใน 3 วินาที</b><code>hmi-industry-scene-basic</code><br>ใช้จริง: หัวหน้าสายบรรจุขวดเห็นลมอัดตกก่อนเครื่องหยุด</div></div>
<div class="tile" style="display:flex;gap:8px"><img src="img/ex/hmi-elder-care-scene-basic.webp" alt="จอบ้านพักผู้สูงอายุ เรียกที่ยังเปิด" style="width:120px;height:auto;flex:none;object-fit:contain;background:#0d1117;align-self:flex-start"><div><b class="t">กิจกรรม 2 รันจอของสายงานเรา</b>แถว <code>hmi-*-scene-basic</code><br>ใช้จริง: เจ้าหน้าที่เหลือบดูแล้วรู้ว่ามีเรียกค้างไหม</div></div>
<div class="tile" style="display:flex;gap:8px"><img src="img/course/s05-studio-overview.webp" alt="HMI Studio เปิดจอบ้านพักผู้สูงอายุ" style="width:120px;height:auto;flex:none;object-fit:contain;background:#0d1117;align-self:flex-start"><div><b class="t">กิจกรรม 3 แต่งจอใน HMI Studio</b>คลิกแก้ ไม่ต้องพิมพ์ตำแหน่ง<br>ใช้จริง: ปรับคำและสีให้ตรงหน้างานจริง</div></div>
<div class="tile" style="display:flex;gap:8px"><img src="img/course/s05-studio-widgets.webp" alt="HMI Studio เพิ่มปุ่ม btn_call และป้าย lbl_call" style="width:120px;height:auto;flex:none;object-fit:contain;background:#0d1117;align-self:flex-start"><div><b class="t">กิจกรรม 4 ปุ่มที่แตะแล้วป้ายเปลี่ยน</b>เหตุการณ์แบบไม่เขียนโค้ด<br>ใช้จริง: ปุ่ม "แจ้งหัวหน้ากะ"</div></div>
<div class="tile" style="display:flex;gap:8px"><img src="img/guide/hmi_check_allpass.webp" alt="รายงานตรวจ BENTO App บน E17.py ข้อ 1 ถึง 9 PASS (ข้อ 3 N/A) ข้อ 10 ถึง 13 ตรวจตอนรัน" style="width:120px;height:auto;flex:none;object-fit:contain;background:#0d1117;align-self:flex-start"><div><b class="t">งานรวม ตรวจจอ 13 ข้อ</b>และทดสอบ 3 วินาทีกับเพื่อน<br>ใช้จริง: ตรวจจอก่อนส่งมอบให้ลูกค้า</div></div>
<div class="tile" style="display:flex;gap:8px"><img src="img/guide/hmi-industry-3level-reterminal.webp" alt="จอโรงงาน 3 ระดับ ภาพรวมโรงงาน" style="width:120px;height:auto;flex:none;object-fit:contain;background:#0d1117;align-self:flex-start"><div><b class="t">ลองเล่น LVGL ขั้น 5</b>จอ 3 ระดับ กล่อง แท็บ สี ไทย เสียง<br>ใช้จริง: หาเครื่องที่หยุดได้ในไม่กี่วินาที</div></div>
</div>

---

## วันนี้ทำอะไร (ต่อ)

<div class="tip"><b>เริ่มตรงไหนก็ได้</b> ชอบลงมือ: เปิด <a href="https://ide.bentoedge.com/?example=hmi-industry-scene-basic" target="_blank"><code>hmi-industry-scene-basic</code></a> กด <b>Open in Python</b> แล้วกด <b>Program to Device</b> (บอร์ดมีปัญหา: <b>Run on Emulator</b>)<br>ชอบอ่านหลัก: อ่านหน้า "ลองเล่น: Python สั่ง LVGL วาด ถ้ามาถามช้า จอจะตอบช้า" ก่อน<br>ชอบดูตัวอย่าง: ดูภาพกิจกรรม 1 แล้วบอกตัวเองว่าจอนี้ตอบคำถามอะไรให้คนหน้างาน</div>

<div class="timeline">
<div style="flex:20;background:#546e7a"><b>0:00</b>คลิปเพื่อน</div>
<div style="flex:20;background:#8e24aa"><b>0:20</b>ปูพื้น + ลองเล่น</div>
<div style="flex:70;background:#2e7d32"><b>0:40</b>ลงมือ กิจกรรม 1 → 3</div>
<div style="flex:10;background:#ff9f1c"><b>1:50</b>พัก</div>
<div style="flex:20;background:#1e88e5"><b>2:00</b>กิจกรรม 4</div>
<div style="flex:25;background:#c62828"><b>2:20</b>งานรวม</div>
<div style="flex:15;background:#37474f"><b>2:45</b>ด่าน + สรุป</div>
</div>

<div class="credit">ทุกขั้นทำบน reTerminal ของเราได้ ติดแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย ใบงาน sessions/s06-reterminal-hmi/README.md</div>

<div class="shot"><img src="img/steps/s06/s06-p3-answer-crop.webp" alt="จอสายบรรจุขวด PET ตัวเลขใหญ่สุดคือความเร็วสาย 131 ขวดต่อนาที จาก 133 มีแถบดีและเสีย" style="max-height:190px"></div>
<div class="credit">ภาพจาก BENTO Emulator, hmi-industry-scene-basic: ตัวเลขใหญ่สุดคือความเร็วสาย 131 จาก 133 ขวดต่อนาที ใต้ตัวเลขมีแถบ ดี 12015 และ เสีย 0.8 %</div>

---

## คำศัพท์ 5 คำ

<div class="vocab anim-in">
<div><img src="img/ex/aiot-s04-01-first-widgets.webp" alt="จอ widget ตัวแรก ปุ่มทักทายและลาก่อน"><b>วิดเจ็ต</b>ชิ้นบนจอ เช่น ป้าย ปุ่ม แถบ สร้างครั้งเดียวตอนเริ่ม แล้วส่งไปเฉพาะค่าที่เปลี่ยน</div>
<div><img src="img/steps/s06/s06-p4-vocab-dots.webp" alt="จอถัง T-1 กับปุ่มเปิดปิดปั๊ม จาก Emulator A ที่ปุ่ม B ที่ตัวเลข 38 %"><b>ui.poll()</b>ถามคิวการแตะทุกรอบลูป ถ้าไม่ถาม แตะจอแล้วเงียบ จอดูเหมือนค้าง</div>
<div><svg viewBox="0 0 200 110" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" role="img" aria-label="ป้ายอยู่ในการ์ด พิกัดของป้ายนับจากมุมการ์ด"><rect x="8" y="8" width="184" height="94" rx="6" fill="#1b232c" stroke="#455a64"/><rect x="40" y="30" width="140" height="64" rx="8" fill="#263241" stroke="#4a9eff" stroke-width="2"/><text x="14" y="24" font-size="11" fill="#90a4ae">จอ</text><text x="46" y="46" font-size="11" fill="#4a9eff">การ์ด (พ่อ)</text><rect x="58" y="56" width="90" height="24" rx="4" fill="#e8eaed"/><text x="103" y="72" font-size="11" fill="#1b232c" text-anchor="middle">ป้าย (ลูก)</text><path d="M40 30 L58 56" stroke="#ffd54f" stroke-width="2" stroke-dasharray="3 2"/></svg><b>กล่อง (parent=)</b>วิดเจ็ตที่เป็นพ่อ ลูกนับพิกัดจากมุมของพ่อ ไม่ใช่มุมจอ</div>
<div><img src="img/guide/hmi-industry-3level-reterminal.webp" alt="จอภาพรวมโรงงาน มีหมุดบนเครื่อง"><b>ลำดับชั้นของจอ</b>ภาพรวม → สาย → หน้าเครื่อง แตะหมุดเพื่อลงลึก แต่ละชั้นตอบคำถามคนละระดับ</div>
<div><img src="img/course/s05-studio-markers.webp" alt="ตัวแก้ไข บรรทัด HMI Studio edits start"><b>บรรทัดเครื่องหมาย</b>ช่วงในโค้ดที่ HMI Studio เขียนเองทุกครั้ง แก้ด้วยมือในช่วงนี้แล้วจะถูกเขียนทับ</div>
</div>

<div class="dots">

A `ui.poll()` → ถามคิวการแตะทุกรอบลูป ปุ่ม "เปิด/ปิดปั๊ม" (ภาพ A) จึงตอบเมื่อแตะ ถ้าไม่ถาม แตะแล้วเงียบ
B `pct.text("%d %%" % V["level"])` → สั่งป้ายเฉพาะค่าที่เปลี่ยน ตัวเลข "38 %" กลางวงแหวน (ภาพ B) จึงเปลี่ยนตามระดับน้ำ

</div>

<div class="tip">อย่าสับสนกับระดับจอของทั้งคอร์ส: Scene ภาพรวมหน้างาน (L1) จอของ Eva Kit (L2) หน้าเซนเซอร์ตัวเดียว (L3) และ serial (L4) เป็นจอคนละเครื่อง ส่วน 3 ระดับวันนี้คือหน้าที่ซ้อนกันในจอ reTerminal จอเดียว</div>

---

## reTerminal อยู่ตรงไหน: สายโซ่จาก Eva Kit ถึงจอหน้างาน

<div class="cols">
<div class="c60">
<div class="fig">
<svg viewBox="0 0 700 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:330px" role="img" aria-label="สายโซ่ ปุ่ม ลูกบิด ไมค์ ลำโพง ไป Eva Kit ไป broker ไป reTerminal ไป BENTO Scene วันนี้ใช้ reTerminal">
<g text-anchor="middle">
<rect x="10" y="40" width="120" height="110" rx="12" fill="#eceff1" stroke="#78909c" stroke-width="3"/><text x="70" y="70" font-size="17" font-weight="700" fill="#455a64">I/O</text><text x="70" y="96" font-size="14" fill="#37474f">ปุ่ม ลูกบิด</text><text x="70" y="118" font-size="14" fill="#37474f">ไมค์ ลำโพง</text>
<rect x="170" y="40" width="140" height="110" rx="12" fill="#e3f2fd" stroke="#1e88e5" stroke-width="3"/><text x="240" y="76" font-size="18" font-weight="700" fill="#1565c0">Eva Kit</text><text x="240" y="102" font-size="14" fill="#37474f">อุปกรณ์ภาคสนาม</text><text x="240" y="124" font-size="14" fill="#37474f">คาบ 3 ถึง 5</text>
<rect x="350" y="40" width="130" height="110" rx="12" fill="#f3e5f5" stroke="#8e24aa" stroke-width="3"/><text x="415" y="82" font-size="18" font-weight="700" fill="#6a1b9a">broker</text><text x="415" y="108" font-size="14" fill="#37474f">MQTT คาบ 5</text>
<g><animate attributeName="opacity" dur="2.4s" repeatCount="indefinite" values="1;.55;1"/><rect x="514" y="30" width="176" height="130" rx="16" fill="none" stroke="#4db6ac" stroke-width="10"/></g>
<rect x="514" y="30" width="176" height="130" rx="16" fill="#e0f2f1" stroke="#00897b" stroke-width="4"/><text x="602" y="70" font-size="19" font-weight="700" fill="#00695c">reTerminal</text><text x="602" y="98" font-size="14" fill="#37474f">จอ HMI หน้างาน</text><text x="602" y="122" font-size="15" font-weight="700" fill="#00695c">วันนี้ 853x480</text>
<rect x="514" y="220" width="176" height="90" rx="12" fill="#ede7f6" stroke="#5e35b1" stroke-width="3"/><text x="602" y="258" font-size="18" font-weight="700" fill="#4527a0">BENTO Scene</text><text x="602" y="284" font-size="14" fill="#37474f">หน้างานจำลอง คาบ 9</text>
</g>
<g stroke="#455a64" stroke-width="3" fill="#455a64"><path d="M132 95 H164"/><path d="M164 95 l-9 -6 v12z"/><path d="M312 95 H344"/><path d="M344 95 l-9 -6 v12z"/><path d="M482 95 H508"/><path d="M508 95 l-9 -6 v12z"/></g>
<path d="M602 162 V214" stroke="#5e35b1" stroke-width="3" stroke-dasharray="6 5"/>
<g><animateMotion dur="3s" repeatCount="indefinite" path="M140 95 H505"/><circle r="7" fill="#1e88e5"/></g>
<text x="300" y="200" font-size="15" fill="#37474f" text-anchor="middle">วันนี้: จอ reTerminal ใช้ค่าจำลอง (ป้าย SIM)</text>
<text x="300" y="226" font-size="15" fill="#37474f" text-anchor="middle">คาบ 7: ค่าจริงจาก Eva Kit วิ่งมาขึ้นจอนี้</text>
</svg>
</div>
</div>
<div>
<div class="shot"><img src="img/course/rt_board_hmi-industry-scene-basic.webp" alt="จอ reTerminal บน BENTO Emulator สายบรรจุขวด PET ความเร็วสาย 132 ป้าย SIM"></div>
<div class="credit">จอ reTerminal บน BENTO Emulator รัน hmi-industry-scene-basic ตอน SCENE_IP ยังว่าง</div>
<ul style="font-size:.72em">
<li>จอ 5 นิ้ว ใช้งานเป็น <b>853x480</b></li>
<li>ต่อ IDE ด้วย <b>PIN</b> ผ่าน Wi-Fi ไม่ใช่สาย USB</li>
<li>มี MQTT และ Modbus TCP (คาบ 7)</li>
</ul>
</div>
</div>

---

<!-- _class: sec -->
<!-- nopic-ok: หน้าตารางเตรียมตัว ภาพของทั้งสามแถวอยู่หน้าลองเล่นถัดไป -->
<!-- dense-ok: ตารางเตรียมตัว 3 ภาพ ตารางเดียวแยกไม่ได้ -->

<div class="when">0:20 – 0:40 ปูพื้น + ลองเล่น</div>

# ปูพื้นก่อนลงมือ: สามภาพที่ต้องมีในหัว

<div class="anim-in">
<table class="prep" style="width:100%;table-layout:fixed;border-collapse:collapse;font-size:.66em;line-height:1.3;color:#fff">
<thead><tr><th style="width:17%">ภาพ</th><th style="width:27%">โค้ชทำ (1 นาที)</th><th style="width:29%">ผู้เรียนลอง (3 นาที)</th><th style="width:27%">ได้อะไร</th></tr></thead>
<tbody>
<tr><td><b>1 Python สั่ง LVGL วาด</b></td><td>ชี้ภาพ: Python ฝากคำสั่ง GFX task วาด ถามห้องว่า "ถ้าลืมเรียก <code>ui.poll()</code> แตะจอแล้วจะเป็นอย่างไร"</td><td>ใน <code>tiny-tank</code> แก้ <code>sleep_ms(50)</code> เป็น <code>3000</code> แล้วแตะปุ่มปั๊ม ดูจอตอบช้า</td><td>จอที่ "ค้าง" มักเกิดจากโปรแกรมหลับนานหรือลืม <code>ui.poll()</code> ก่อนไปโทษบอร์ด</td></tr>
<tr><td><b>2 เลือกวิดเจ็ตจากคำถาม</b></td><td>ชี้คำถาม 6 ข้อของคนยืนดู แล้วถามว่า "ตัวเลขสำคัญในเกมอยู่มุมไหน ในจอโรงงานล่ะ"</td><td>รัน <code>hmi-logistics-scene-basic</code> ดู 30 วินาที จดว่าตัวเลขไหนอยู่ที่เดิมตลอด</td><td>เลือกวิดเจ็ตตามสิ่งที่คนดูอยากรู้ และวางตัวเลขสำคัญไว้ที่เดิมทุกจอ</td></tr>
<tr><td><b>3 LVGL ขั้น 5 จอ 3 ระดับ</b></td><td>แตะหมุดบนจอโรงงาน 3 ระดับให้ดู ถามว่า "จอเดียวใส่ 6 เครื่องได้อย่างไรโดยตัวหนังสือไม่ชนกัน"</td><td>รัน <code>hmi-industry-3level-reterminal</code> แตะหมุดลงลึกถึงหน้าเครื่อง แล้วแตะ <b>&lt; กลับ</b></td><td>แบ่งจอเป็นกล่องและหน้า ใช้สีเทากับค่าปกติ เก็บสีเด่นไว้ให้ของผิดปกติ</td></tr>
</tbody></table>
<p style="font-size:.8em;margin-top:.5em">ทวนจากคาบ 2: reTerminal จับคู่กับ BENTO IDE ตัวเดิมได้แล้ว ป้าย <b>SIM</b> บนจอแปลว่ายังใช้ค่าจำลอง วิดีโอ 3 เรื่องอยู่หน้า "การบ้าน"</p>
</div>

---

## ลองเล่น: Python สั่ง LVGL วาด ถ้ามาถามช้า จอจะตอบช้า

<div class="cols">
<div>
<div class="shot"><img src="img/ex/tiny-tank.webp" alt="จอถัง T-1 กับปั๊ม P-1 วงโค้งระดับน้ำ ปุ่มเปิดปิดปั๊ม ป้าย SIM" style="max-height:300px"></div>
<div class="credit">ภาพจาก BENTO Emulator, <a href="https://ide.bentoedge.com/?example=tiny-tank" target="_blank"><code>tiny-tank</code></a></div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทายก่อนรัน:</b> ถ้าโปรแกรมหลับ 3 วินาทีทุกรอบ แตะปุ่มแล้วเกิดอะไร</div>
<div class="fig">
<svg viewBox="0 0 560 170" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:160px" role="img" aria-label="Python บน CM33 ฝากคำสั่งผ่านคิวให้ GFX task บน CM55 ซึ่งแตะ LVGL คนเดียว การแตะจอเข้าคิวรอ ui.poll">
<rect x="6" y="10" width="220" height="150" rx="12" fill="#e3f2fd" stroke="#1e88e5" stroke-width="3"/>
<text x="116" y="36" font-size="16" font-weight="700" fill="#1565c0" text-anchor="middle">Python ของเรา (CM33)</text>
<g font-size="13" fill="#0d47a1" font-family="monospace"><text x="18" y="64">w = ui.Label(...)</text><text x="18" y="92">if v != old: w.text(v)</text><text x="18" y="120">for e in ui.poll():</text></g>
<text x="18" y="148" font-size="12" fill="#37474f">① สร้างครั้งเดียว ② ส่งเมื่อเปลี่ยน ③ ถามทุกรอบ</text>
<rect x="334" y="10" width="220" height="150" rx="12" fill="#e0f2f1" stroke="#00897b" stroke-width="3"/>
<text x="444" y="36" font-size="16" font-weight="700" fill="#00695c" text-anchor="middle">GFX task (CM55)</text>
<text x="444" y="60" font-size="13" fill="#37474f" text-anchor="middle">งานเดียวที่แตะ LVGL</text>
<rect x="364" y="72" width="160" height="40" rx="6" fill="#1b232c"/><text x="444" y="98" font-size="15" fill="#fff" text-anchor="middle">จอ วาดและจำ</text>
<g fill="#fff" stroke="#80cbc4" stroke-width="2"><rect x="364" y="124" width="34" height="22" rx="4"/><rect x="402" y="124" width="34" height="22" rx="4"/><rect x="440" y="124" width="34" height="22" rx="4"/><rect x="478" y="124" width="34" height="22" rx="4"/></g>
<path d="M228 60 H328" stroke="#1e88e5" stroke-width="3"/><path d="M328 60 l-10 -6 v12z" fill="#1e88e5"/>
<path d="M332 135 H232" stroke="#00897b" stroke-width="3"/><path d="M232 135 l10 -6 v12z" fill="#00897b"/>
<text x="280" y="52" font-size="12" fill="#1565c0" text-anchor="middle">คำสั่ง (IPC)</text><text x="280" y="128" font-size="12" fill="#00695c" text-anchor="middle">แตะรอในคิว</text>
<g><animateMotion dur="2.4s" repeatCount="indefinite" path="M236 70 H324"/><rect x="-9" y="-6" width="18" height="12" rx="2" fill="#1e88e5"/></g>
</svg>
</div>
<div class="tip">LVGL ไม่ปลอดภัยเมื่อหลายงานเรียกพร้อมกัน จึงให้ GFX task บน CM55 แตะคนเดียว Python ฝากคำสั่งเข้าคิว</div>
</div>
</div>

---

## ลองเล่น (1/3): เลือกบอร์ด แล้วเปิด tiny-tank

<div class="play">
<div>
<div class="shot"><img src="img/steps/s06/s06-st-tank1b.webp" alt="ปุ่ม Welcome บนแถบบน เลข 1 ; ปุ่มกากบาทปิดหน้าต่าง Welcome เลข 4 ; ลูกศรขวาของแถวการ์ดบอร์ด เลข 2 ; การ์ด BENTO RPi (reTerminal) เลข 3 ; หน้าต่างที่เปิดหลังกดลิงก์ tiny-tank เลข 5 ที่ชื่อ เลข 6 ที่ปุ่ม Open in Python" style="max-height:560px"></div>
<div class="credit">ภาพจาก BENTO IDE เลขในภาพตรงกับเลขขั้น · เลข 5 = หน้าต่างที่เปิดหลังกดลิงก์</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Welcome</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าต่าง Welcome ขอบขวา กด <b>›</b> จนเห็นการ์ด reTerminal (จาก Eva Kit 2 ครั้ง)</span></li>
<li><span>ใน <b>BENTO IDE</b> กดการ์ด <b>BENTO RPi (reTerminal)</b></span></li>
<li><span>ใน <b>BENTO IDE</b> มุมขวาบนของหน้าต่าง กด <b>×</b></span></li>
<li><span>ในเบราว์เซอร์ หน้าคอร์สนี้ กดลิงก์ <a href="https://ide.bentoedge.com/?example=tiny-tank" target="_blank"><code>tiny-tank</code></a></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าต่างตัวอย่าง กด <b>Open in Python</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> โค้ดขึ้นในแท็บ <b>Python</b> บรรทัดแรกคือ <code>SCENE_IP = ""</code></div>
</div>
</div>

---

## ลองเล่น (2/3): ส่งลงบอร์ด แล้วแตะปุ่ม

<div class="play">
<div>
<div class="shot"><img src="img/steps/s06/s06-st-tank2.webp" alt="ปุ่ม Program to Device ของ BENTO IDE เลข 1 ; หน้าต่าง Upload Successful ของ reTerminal ปุ่ม OK เลข 2 ; จอ reTerminal จริง ปุ่ม เปิด/ปิดปั๊ม เลข 3" style="max-height:560px"></div>
<div class="credit">ปุ่มและหน้าต่าง Upload Successful ถ่ายจาก BENTO IDE ตอนต่อ reTerminal จริง (reTerminal ไม่ถาม Replace ครั้งแรกถาม PIN ก่อน) จอล่างคือ reTerminal จริง</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>Program to Device</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าต่าง <b>Upload Successful</b> กด <b>OK</b></span></li>
<li><span>ที่จอ <b>reTerminal</b> แตะปุ่ม <b>เปิด/ปิดปั๊ม</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ข้อความข้างไฟเปลี่ยนเป็น "ปั๊ม P-1: เดิน" ทันที</div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> IDE ขึ้นการ์ดขอ PIN: ยังไม่จับคู่ ทำ <a href="#26">กิจกรรม 1 ขั้น 2 (สไลด์ 26)</a> แล้วกลับมาหน้านี้ · บอร์ดมีปัญหา: <b>Run on Emulator</b></div>
</div>
</div>

---

## ลองเล่น (3/3): ให้โปรแกรมหลับ 3 วินาที

<div class="play">
<div>
<div class="shot"><img src="img/steps/s06/s06-st-tank3.webp" alt="บรรทัด time.sleep_ms(50) ในตัวแก้ไข เลข 1 ; ปุ่ม Program to Device ของ BENTO IDE เลข 2 ; หน้าต่าง Upload Successful ของ reTerminal ปุ่ม OK เลข 3 ; จอ tiny-tank ใน Emulator ปุ่ม เปิด/ปิดปั๊ม เลข 4 ; บรรทัด time.sleep_ms(3000) ที่แก้กลับ เลข 5" style="max-height:540px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator · ปุ่มและหน้าต่าง Upload Successful ถ่ายจาก BENTO IDE ตอนต่อ reTerminal จริง (reTerminal ไม่ถาม Replace ครั้งแรกถาม PIN ก่อน)</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> บรรทัดสุดท้าย แก้ <code>50</code> เป็น <code>3000</code></span></li>
<li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>Program to Device</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าต่าง <b>Upload Successful</b> กด <b>OK</b></span></li>
<li><span>ที่จอ <b>reTerminal</b> แตะปุ่มอีกครั้ง แล้วนับในใจ</span></li>
<li><span>ใน <b>BENTO IDE</b> บรรทัดสุดท้าย แก้ <code>3000</code> กลับเป็น <code>50</code></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอตอบช้า การแตะรอในคิวจนกว่า <code>ui.poll()</code> รอบถัดไป</div>
<div class="dots">

① `time.sleep_ms(3000)` → ④ แตะแล้วคำข้างปุ่มเปลี่ยนช้าได้ถึง 3 วินาที

</div>
</div>
</div>

---

## ลองเล่น: เลือกวิดเจ็ตจากคำถามของคนที่ยืนดู แล้วหา HUD ในจอห้องเย็น

<div class="qs anim-in">
<div><b>ตอนนี้เท่าไร?</b><svg viewBox="0 0 120 34"><text x="2" y="28" font-size="28" font-weight="700" fill="#124e78">131</text></svg><code>ui.Label</code> ตัวใหญ่ ใส่หน่วย</div>
<div><b>ปลอดภัยไหม?</b><svg viewBox="0 0 120 34"><rect x="2" y="12" width="116" height="10" rx="5" fill="#cfd8dc"/><rect x="2" y="12" width="70" height="10" rx="5" fill="#78909c"/><path d="M96 4 V30" stroke="#c62828" stroke-width="3"/></svg><code>ui.Bar</code> <code>ui.Arc</code> + เส้นเกณฑ์</div>
<div><b>เปิดหรือปิด?</b><svg viewBox="0 0 120 34"><circle cx="16" cy="17" r="12" fill="#90a4ae"/><text x="36" y="24" font-size="18" font-weight="700" fill="#455a64">เดิน</text></svg><code>ui.Led</code> + คำ อย่าใช้สีอย่างเดียว</div>
<div><b>แนวโน้ม?</b><svg viewBox="0 0 120 34"><polyline points="2,30 22,26 42,27 62,18 82,15 102,8 118,5" fill="none" stroke="#78909c" stroke-width="3"/></svg><code>ui.Chart</code> สเกลแคบพอเห็นการขยับ</div>
<div><b>ต้องทำอะไร?</b><svg viewBox="0 0 120 34"><rect x="2" y="3" width="116" height="28" rx="7" fill="#1e88e5"/><text x="60" y="23" font-size="13" font-weight="700" fill="#fff" text-anchor="middle">รับทราบเตือน</text></svg><code>ui.Button</code> + ยืนยัน</div>
<div><b>ยังสดไหม?</b><svg viewBox="0 0 120 34"><rect x="2" y="6" width="34" height="22" rx="4" fill="#ffb020"/><text x="19" y="22" font-size="11" font-weight="700" fill="#1b232c" text-anchor="middle">SIM</text><rect x="42" y="6" width="36" height="22" rx="4" fill="#90a4ae"/><text x="60" y="22" font-size="11" font-weight="700" fill="#1b232c" text-anchor="middle">LIVE</text><rect x="84" y="6" width="34" height="22" rx="4" fill="#ef6c00"/><text x="101" y="22" font-size="10" font-weight="700" fill="#fff" text-anchor="middle">LOST</text></svg>ข้อมูลขาด จอบอกว่าไม่รู้</div>
</div>

<div class="cols">
<div class="c40">
<div class="shot"><img src="img/ex/hmi-logistics-scene-basic.webp" alt="จอห้องเย็นบางนา-ตราด อุณหภูมิ -23.0 ตัวใหญ่ขวาบน" style="max-height:200px"></div>
<div class="credit">ภาพจาก BENTO Emulator, <a href="https://ide.bentoedge.com/?example=hmi-logistics-scene-basic" target="_blank"><code>hmi-logistics-scene-basic</code></a></div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทายก่อนรัน:</b> ในเกม คะแนนกับชีวิตอยู่มุมเดิมเสมอ (HUD) ในจอห้องเย็น อะไรจะเป็น "คะแนน"</div>
</div>
</div>

---

## ลองเล่น หา HUD (1/2): ส่งจอห้องเย็นลง reTerminal

<div class="play">
<div>
<div class="shot"><img src="img/steps/s06/s06-st-logi1.webp" alt="หน้าต่างที่เปิดหลังกดลิงก์ hmi-logistics-scene-basic เลข 1 ที่ชื่อ เลข 2 ที่ปุ่ม Open in Python ; ปุ่ม Program to Device ของ BENTO IDE เลข 3 ; หน้าต่าง Upload Successful ของ reTerminal ปุ่ม OK เลข 4" style="max-height:560px"></div>
<div class="credit">ปุ่มและหน้าต่าง Upload Successful ถ่ายจาก BENTO IDE ตอนต่อ reTerminal จริง (reTerminal ไม่ถาม Replace ครั้งแรกถาม PIN ก่อน) · เลข 1 = หน้าต่างที่เปิดหลังกดลิงก์</div>
</div>
<div>
<ol class="steps">
<li><span>ในเบราว์เซอร์ หน้าคอร์สนี้ กดลิงก์ <a href="https://ide.bentoedge.com/?example=hmi-logistics-scene-basic" target="_blank"><code>hmi-logistics-scene-basic</code></a></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าต่างตัวอย่าง กด <b>Open in Python</b></span></li>
<li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>Program to Device</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าต่าง <b>Upload Successful</b> กด <b>OK</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอ reTerminal ขึ้นจอห้องเย็น</div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> ขึ้นหน้าต่าง <b>Replace the code in the editor?</b> กดปุ่มม่วง <b>เปิด Smart HMI: …</b> (โค้ดเดิมเก็บในประวัติ) · บอร์ดมีปัญหา: <b>Run on Emulator</b></div>
</div>
</div>

---

## ลองเล่น หา HUD (2/2): อ่านจอ 30 วินาที

<div class="play">
<div>
<div class="shot"><img src="img/steps/s06/s06-st-logi2.webp" alt="จอห้องเย็น เลข 1 ที่ตัวเลขอุณหภูมิใหญ่ เลข 2 ที่แถบล่าง" style="max-height:420px"></div>
<div class="credit">ภาพจาก BENTO Emulator โปรแกรมเดียวกับที่รันบน reTerminal</div>
</div>
<div>
<ol class="steps">
<li><span>ที่จอ <b>reTerminal</b> ดู 30 วินาที จดตัวเลขใหญ่ที่อยู่ที่เดิมตลอด</span></li>
<li><span>ที่จอ <b>reTerminal</b> หาแถบล่าง: ป้าย SIM และตัวนับ OK WARN ALARM</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> อุณหภูมิห้องเย็นตัวใหญ่ไม่ย้ายที่ ค่าปกติสีหม่น ป้ายสถานะอยู่แถบล่าง</div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> จอเป็น 800x480: Welcome ยังเป็น Eva Kit กลับไปเลือก <b>BENTO RPi (reTerminal)</b></div>
</div>
</div>

---

## ลองเล่น LVGL ขั้น 5: จอ 3 ระดับ แตะหมุดแล้วลงลึก

<div class="lad">
<div>1 ป้ายกับเกจ<br>คาบ 2</div><div>2 แตะจอกับของจริง<br>คาบ 3</div><div>3 อ่านเร็ว วาดเป็นรอบ<br>คาบ 4</div><div>4 จอไม่ค้างตอนส่งเน็ต<br>คาบ 5</div><div class="on">5 กล่อง แท็บ สี ไทย เสียง<br>วันนี้</div><div>6 ยืนยันก่อนสั่งเครื่อง<br>คาบ 7</div>
</div>

<div class="lv3">
<figure><img src="img/steps/s06/s06-isa101-l1.webp" alt="ระดับ 1 ภาพรวมโรงงาน หมุดบนเครื่อง และ OEE ตัวใหญ่ขวาบน"><figcaption>① ภาพรวมโรงงาน: ทั้งโรงงานปกติไหม</figcaption></figure>
<figure><img src="img/steps/s06/s06-isa101-l2.webp" alt="ระดับ 2 สายพาน L-3 ห้าสถานี"><figcaption>② สาย: สถานีไหนช้า</figcaption></figure>
<figure><img src="img/steps/s06/s06-isa101-l3.webp" alt="ระดับ 3 หน้าเครื่อง เกจ กราฟ และเตือน"><figcaption>③ หน้าเครื่อง: เครื่องนี้เป็นอะไร ต้องทำอะไร</figcaption></figure>
</div>

<div class="think" style="margin:.2em 0"><b>ทายก่อนรัน:</b> จอ 853x480 จอเดียว จะให้ดูทั้งโรงงานและรายละเอียด 6 เครื่องได้อย่างไร</div>

---

## จอ 3 ระดับ (1/2): ส่งลง reTerminal

<div class="play">
<div>
<div class="shot"><img src="img/steps/s06/s06-st-lv1.webp" alt="หน้าต่างที่เปิดหลังกดลิงก์ hmi-industry-3level-reterminal เลข 1 ที่ชื่อ เลข 2 ที่ปุ่ม Open in Python ; ปุ่ม Program to Device ของ BENTO IDE เลข 3 ; หน้าต่าง Upload Successful ของ reTerminal ปุ่ม OK เลข 4" style="max-height:560px"></div>
<div class="credit">ปุ่มและหน้าต่าง Upload Successful ถ่ายจาก BENTO IDE ตอนต่อ reTerminal จริง (reTerminal ไม่ถาม Replace ครั้งแรกถาม PIN ก่อน) · เลข 1 = หน้าต่างที่เปิดหลังกดลิงก์</div>
</div>
<div>
<ol class="steps">
<li><span>ในเบราว์เซอร์ หน้าคอร์สนี้ กดลิงก์ <a href="https://ide.bentoedge.com/?example=hmi-industry-3level-reterminal" target="_blank"><code>hmi-industry-3level-reterminal</code></a></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าต่างตัวอย่าง กด <b>Open in Python</b></span></li>
<li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>Program to Device</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าต่าง <b>Upload Successful</b> กด <b>OK</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอ reTerminal ขึ้น "สายบรรจุขวด PET ภาพรวมโรงงาน"</div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> ไม่มีภาพโรงงาน: การ์ดใน <b>Welcome</b> ไม่ใช่ reTerminal · บอร์ดมีปัญหา: <b>Run on Emulator</b></div>
</div>
</div>

---

## จอ 3 ระดับ (2/2): แตะหมุดแล้วลงลึก

<div class="play">
<div>
<div class="shot"><img src="img/steps/s06/s06-st-lv2.webp" alt="ระดับ 1 ภาพรวมโรงงาน หมุด PRESS 01 เลข 1 ; ระดับ 2 สายพาน L-3 หมุด CNC 1-2 เลข 2 ; ระดับ 3 หน้าเครื่อง CNC 1-2 ปุ่ม กลับ เลข 3" style="max-height:560px"></div>
<div class="credit">ภาพจาก BENTO Emulator โปรแกรมเดียวกับที่รันบน reTerminal</div>
</div>
<div>
<ol class="steps">
<li><span>ที่จอ <b>reTerminal</b> แตะหมุด <b>PRESS 01</b></span></li>
<li><span>ที่จอ <b>reTerminal</b> แตะหมุด <b>CNC 1-2</b></span></li>
<li><span>ที่จอ <b>reTerminal</b> มุมขวาบน แตะ <b>&lt; กลับ</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ทุกระดับมีหน้าของตัวเอง สีฟ้าสดคือของที่แตะได้ เตือนมีทั้งสีและรูปทรง</div>
</div>
</div>

---

## LVGL ขั้น 5: กล่อง แท็บ สี ไทย และเสียง (Eva Kit)

<div class="cols">
<div class="c40">
<div class="shot"><img src="img/course/rt_board_hmi-industry-scene-basic.webp" alt="จอ reTerminal บน BENTO Emulator ป้ายไทย ค่าปกติสีเทา ป้าย SIM สีเหลือง" style="max-height:190px"></div>
<div class="credit">จอ reTerminal บน BENTO Emulator: ป้ายไทยขึ้นครบ ค่าปกติเป็นสีเทา สีเหลืองใช้กับป้าย SIM</div>
<div class="fig">
<svg viewBox="0 0 420 150" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:150px" role="img" aria-label="ต้นไม้ของจอ จอมีการ์ดกับแท็บ ป้ายอยู่ในการ์ดหรือหน้าแท็บ พิกัดนับจากพ่อ">
<rect x="160" y="6" width="100" height="30" rx="6" fill="#1b232c"/><text x="210" y="26" font-size="13" fill="#fff" text-anchor="middle">จอ ui.screen()</text>
<rect x="30" y="58" width="150" height="30" rx="6" fill="#263241" stroke="#4a9eff"/><text x="105" y="78" font-size="12" fill="#e3f2fd" text-anchor="middle">การ์ด ui.Panel</text>
<rect x="240" y="58" width="150" height="30" rx="6" fill="#263241" stroke="#4a9eff"/><text x="315" y="78" font-size="12" fill="#e3f2fd" text-anchor="middle">หน้าแท็บ add_tab()</text>
<rect x="30" y="112" width="150" height="30" rx="6" fill="#e8eaed"/><text x="105" y="132" font-size="12" fill="#1b232c" text-anchor="middle">ป้าย parent=card</text>
<rect x="240" y="112" width="150" height="30" rx="6" fill="#e8eaed"/><text x="315" y="132" font-size="12" fill="#1b232c" text-anchor="middle">ป้าย parent=page</text>
<g stroke="#90a4ae" stroke-width="2"><path d="M190 36 L105 58"/><path d="M230 36 L315 58"/><path d="M105 88 V112"/><path d="M315 88 V112"/></g>
<g opacity="0"><animate attributeName="opacity" dur="3s" repeatCount="indefinite" values="0;1;1;0" keyTimes="0;0.2;0.8;1"/><text x="210" y="104" font-size="11" fill="#e65100" text-anchor="middle">x y นับจากมุมพ่อ</text></g>
</svg>
</div>
</div>
<div>
<table style="font-size:.6em;width:100%">
<thead><tr><th>แนวคิด</th><th>ลองที่ไหน</th><th>โมดูล ui ทำได้แค่ไหน</th></tr></thead>
<tbody>
<tr><td><b>กล่อง (parent=)</b></td><td>Eva Kit: <a href="https://ide.bentoedge.com/?example=aiot-s04-14-container-coordinates" target="_blank"><code>aiot-s04-14-container-coordinates</code></a> ป้าย 3 ใบพิมพ์ x=24 y=56 เหมือนกัน แต่ขึ้นคนละที่</td><td>ส่ง Panel หรือหน้าแท็บให้ <code>parent=</code></td></tr>
<tr><td><b>แท็บ หลายหน้า</b></td><td>Eva Kit: <a href="https://ide.bentoedge.com/?example=aiot-s04-10-tabview-second-screen" target="_blank"><code>aiot-s04-10-tabview-second-screen</code></a> reTerminal: จอ 3 ระดับหน้าที่แล้ว</td><td><code>ui.Tabview</code> กับ <code>add_tab()</code> หรือล้างจอแล้วสร้างหน้าใหม่</td></tr>
<tr><td><b>จานสีสถานะ</b></td><td>กิจกรรม 1 ขั้น 1 (แก้ <code>AIR_LOW</code>)</td><td>ตั้งสีทีละชิ้นด้วย <code>.color()</code></td></tr>
<tr><td><b>ภาษาไทย</b></td><td>ภาพจอ reTerminal ทางซ้าย</td><td>เลือกได้แค่ขนาดด้วย <code>value=</code> ไทยใช้ 20 ขึ้นไป</td></tr>
<tr><td><b>เสียงตอบรับ (ลำโพง)</b></td><td>Eva Kit: <a href="https://ide.bentoedge.com/?example=aiot-s04-05-sound-feedback" target="_blank"><code>aiot-s04-05-sound-feedback</code></a> แตะ <b>ยืนยัน</b> ได้ยินเสียง ตัวนับบนจอเดิน</td><td><code>ui.sfx()</code> และ <code>ui.tone()</code> ดังเฉพาะตอนสถานะเปลี่ยน reTerminal ไม่มีลำโพงในตัว (USB ยังไม่ทดสอบ)</td></tr>
</tbody></table>
</div>
</div>

---

## LVGL ขั้น 5: กล่อง แท็บ สี ไทย และเสียง (Eva Kit) (ต่อ)

<div class="tip">สีเทา = ปกติ สีเด่นเฉพาะตอนผิดปกติ เตือนใช้สีคู่กับรูปทรงและคำ คนตาบอดสีจึงอ่านได้ เสียงตอบรับช่วยคนที่มองจอไม่ถนัดรู้ว่าเครื่องรับคำสั่งแล้ว</div>
<div class="no">โมดูล <code>ui</code> ที่เราใช้ไม่มี style, flex/grid, lv_timer และการเลือกฟอนต์ ของเหล่านี้อยู่ในหน้าจอของเฟิร์มแวร์ที่เขียนด้วย C วันนี้รู้เป็นแนวคิด มือเราใช้ <code>.color()</code> <code>parent=</code> และลูปที่มี <code>ui.poll()</code></div>

<div class="shot"><img src="img/steps/s06/s06-p11-color-crop.webp" alt="มุมขวาล่างของจอสายบรรจุขวด สายเดินสีเขียว ตัวหนังสือสีแดง OK WARN ALARM และปุ่มส่งสถานะสีเทา" style="max-height:150px"></div>
<div class="credit">ภาพจาก BENTO Emulator, hmi-industry-scene-basic: จอนี้ใช้สีเขียว (สายเดิน) และสีแดง (OK 12) แม้ตอนปกติ จึงยังไม่ตรงหลัก "สีเด่นเฉพาะตอนผิดปกติ" ข้างบน สีมาคู่กับคำเสมอ ส่วนปุ่มส่งสถานะเป็นสีเทา</div>

---

## LVGL ต่อลำโพง (1/3): เลือก Eva Kit แล้วเปิดตัวอย่าง

<div class="play">
<div>
<div class="shot"><img src="img/steps/s06/s06-st-snd1.webp" alt="ปุ่ม Welcome บนแถบบน เลข 1 ; ปุ่มกากบาทปิดหน้าต่าง Welcome เลข 3 ; การ์ด PSoC Edge Eval Kit เลข 2 ; หน้าต่างตัวอย่าง aiot-s04-05-sound-feedback เลข 4 ที่ชื่อ เลข 5 ที่ปุ่ม Open in Python" style="max-height:560px"></div>
<div class="credit">ภาพจาก BENTO IDE เลขในภาพตรงกับเลขขั้น · เลข 4 = หน้าต่างที่เปิดหลังกดลิงก์</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Welcome</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กดการ์ด <b>PSoC Edge Eval Kit</b></span></li>
<li><span>ใน <b>BENTO IDE</b> มุมขวาบนของหน้าต่าง กด <b>×</b></span></li>
<li><span>ในเบราว์เซอร์ หน้าคอร์สนี้ กดลิงก์ <a href="https://ide.bentoedge.com/?example=aiot-s04-05-sound-feedback" target="_blank"><code>aiot-s04-05-sound-feedback</code></a></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าต่างตัวอย่าง กด <b>Open in Python</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> โค้ด "เสียงตอบรับตอนแตะปุ่ม" ขึ้นในแท็บ <b>Python</b></div>
</div>
</div>

---

## LVGL ต่อลำโพง (2/3): ต่อ Eva Kit แล้วส่งโปรแกรม

<div class="boardcheck" style="background:#fff3e0;border-left:6px solid #ef6c00;border-radius:6px;padding:.1em .5em;margin:.1em 0;font-size:.6em"><b>เช็กก่อนต่อ:</b> จอบอร์ด › BENTO Playground ยังมีโปรแกรมเก่า? ลบก่อน (ถังขยะ › Tap again)</div>

<div class="play">
<div>
<div class="shot"><img src="img/steps/s06/s06-st-snd2.webp" alt="ปุ่ม Connect มุมขวาบน เลข 1 ; หน้าต่างเลือกพอร์ตของ Chrome แถว KitProg3 เลข 2 ; หน้าต่างเลือกพอร์ต ปุ่ม Connect เลข 3 ; ปุ่ม Program to Device เลข 4 ; หน้าต่างถาม Replace on the board ปุ่ม Replace เลข 5 ; หน้าต่าง Upload Successful ปุ่ม OK เลข 6" style="max-height:530px"></div>
<div class="credit">ภาพจาก BENTO IDE ใน Chrome ตอนต่อ Eva Kit จริง</div>
</div>
<div>
<p style="font-size:.74em">ก่อนเริ่ม เสียบ Eva Kit เข้าโน้ตบุ๊กด้วยสาย USB</p>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> มุมขวาบน กด <b>Connect</b></span></li>
<li><span>ในเบราว์เซอร์ หน้าต่างพอร์ตของ Chrome กดแถว <b>KitProg3</b></span></li>
<li><span>ในเบราว์เซอร์ หน้าต่างเดียวกัน กด <b>Connect</b></span></li>
<li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>Program to Device</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าต่าง <b>Replace … on the board?</b> กด <b>Replace</b> (ไม่ขึ้นก็ข้าม)</span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าต่าง <b>Upload Successful</b> กด <b>OK</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> มุมบนของ IDE ขึ้น <b>Connected</b> แล้วจอ Eva Kit ขึ้นปุ่ม 3 ปุ่ม</div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> ไม่มีแถว KitProg3: ตรวจสาย USB · บอร์ดมีปัญหา: <b>Run on Emulator</b></div>
</div>
</div>

---

## LVGL ต่อลำโพง (3/3): แตะปุ่มบนจอ ฟังเสียง

<div class="play">
<div>
<div class="shot"><img src="img/steps/s06/s06-st-snd3.webp" alt="จอเสียงตอบรับ เลข 1 ปุ่ม ยืนยัน เลข 2 ปุ่ม ปฏิเสธ เลข 3 ปุ่ม ไล่โน้ต เลข 4 ตัวนับ" style="max-height:430px"></div>
<div class="credit">ภาพจาก BENTO Emulator ก่อนแตะ จอเดียวกับบน Eva Kit</div>
</div>
<div>
<ol class="steps">
<li><span>ที่จอ <b>Eva Kit</b> แตะ <b>ยืนยัน</b></span></li>
<li><span>ที่จอ <b>Eva Kit</b> แตะ <b>ปฏิเสธ</b></span></li>
<li><span>ที่จอ <b>Eva Kit</b> แตะ <b>ไล่โน้ต</b></span></li>
<li><span>ที่จอ <b>Eva Kit</b> ดูกรอบตัวนับกับเสียงล่าสุด</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ทุกครั้งที่แตะ มีเสียงจากบอร์ด และตัวนับเพิ่ม</div>
<div class="think"><b>เทคนิค LVGL</b> <code>ui.Button</code> ส่ง event เข้า <code>ui.poll()</code> แล้วโค้ดเรียก <code>ui.sfx</code> หรือ <code>ui.tone</code> ตัวนับบนจอเป็นพยาน ตัวนับเดินแต่เงียบแปลว่าปัญหาอยู่ที่ลำโพง</div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> ตัวนับเดินแต่เงียบ: ตรวจลำโพงและระดับเสียง ตัวนับไม่เดิน: กด <b>Program to Device</b> ใหม่</div>
</div>
</div>

---

<!-- _class: sec -->
<!-- nopic-ok: หน้าขึ้นช่วงกิจกรรม -->

<div class="when">0:40 – 1:50 ลงมือ กิจกรรม 1 → 3</div>

# กิจกรรมของวันนี้

<div class="lead">ทำคนเดียวได้ทุกกิจกรรมบน reTerminal ของตัวเอง (บอร์ดมีปัญหา: Run on Emulator) ติดเกิน 5 นาที ดูกล่อง "ถ้าไม่เห็นแบบนี้" ก่อน แล้วค่อยเรียกโค้ช</div>

<div class="flow"><b>กิจกรรม 1<br>จอโรงงาน</b><i>→</i><b>กิจกรรม 2<br>จอสายงานเรา</b><i>→</i><b>กิจกรรม 3<br>แต่งใน Studio</b><i>→</i><b>กิจกรรม 4<br>ปุ่ม + .zip</b><i>→</i><b>งานรวม<br>ตรวจ 13 ข้อ</b></div>

<div class="budget"><span>บอร์ด <b>reTerminal</b> (เลือกที่ Welcome)</span><span>ชื่อ <b>ret-&lt;เลขโต๊ะ&gt;</b></span><span><b>SCENE_IP = ""</b> วันนี้ขึ้น SIM</span><span><b>CLIENT</b> ไม่เกิน 23 ตัว</span></div>

<div class="chal"><b>ท้าทาย:</b> จอของใครให้เพื่อนตอบ "ตอนนี้ปกติไหม" ถูกภายใน 3 วินาที โดยไม่ต้องอธิบายเลย?</div>

---

## กิจกรรม 1 ขั้น 1 (1/3): กลับมาที่ reTerminal แล้วเปิดจอโรงงาน

<div class="play">
<div>
<div class="shot"><img src="img/steps/s06/s06-st-a1a.webp" alt="ปุ่ม Welcome บนแถบบน เลข 1 ; ปุ่มกากบาทปิดหน้าต่าง Welcome เลข 4 ; ลูกศรขวาของแถวการ์ดบอร์ด เลข 2 ; การ์ด BENTO RPi (reTerminal) เลข 3 ; หน้าต่างที่เปิดหลังกดลิงก์ hmi-industry-scene-basic เลข 5 ที่ชื่อ เลข 6 ที่ปุ่ม Open in Python" style="max-height:560px"></div>
<div class="credit">ภาพจาก BENTO IDE เลขในภาพตรงกับเลขขั้น · เลข 5 = หน้าต่างที่เปิดหลังกดลิงก์</div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทายก่อนรัน:</b> ตัวเลขไหนใหญ่ที่สุด และอะไรจะมีสี</div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> แถบบน กด <b>Welcome</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าต่าง Welcome ขอบขวา กด <b>›</b> 2 ครั้ง จนเห็นการ์ด reTerminal (เห็นแล้วไม่ต้องกด)</span></li>
<li><span>ใน <b>BENTO IDE</b> กดการ์ด <b>BENTO RPi (reTerminal)</b></span></li>
<li><span>ใน <b>BENTO IDE</b> มุมขวาบนของหน้าต่าง กด <b>×</b></span></li>
<li><span>ในเบราว์เซอร์ หน้าคอร์สนี้ กดลิงก์ <a href="https://ide.bentoedge.com/?example=hmi-industry-scene-basic" target="_blank"><code>hmi-industry-scene-basic</code></a></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าต่างตัวอย่าง กด <b>Open in Python</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> โค้ดขึ้นในแท็บ <b>Python</b> บรรทัดแรกคือ <code>SCENE_IP = ""</code></div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> หน้าต่างตัวอย่างยังโหลดอยู่ รอจนปุ่ม Open in Python ขึ้น</div>
</div>
</div>

---

## กิจกรรม 1 ขั้น 1 (2/3): ส่งลงบอร์ด แล้วอ่านใน 3 วินาที

<div class="play">
<div>
<div class="shot"><img src="img/steps/s06/s06-st-a1b.webp" alt="ปุ่ม Program to Device ของ BENTO IDE เลข 1 ; หน้าต่าง Upload Successful ของ reTerminal ปุ่ม OK เลข 2 ; จอ reTerminal บน BENTO Emulator สายบรรจุขวด เลข 3 ที่ความเร็วสาย" style="max-height:560px"></div>
<div class="credit">ปุ่มและหน้าต่าง Upload Successful ถ่ายจาก BENTO IDE ตอนต่อ reTerminal จริง (reTerminal ไม่ถาม Replace ครั้งแรกถาม PIN ก่อน) จอล่างคือ BENTO Emulator (reTerminal)</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>Program to Device</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าต่าง <b>Upload Successful</b> กด <b>OK</b></span></li>
<li><span>ที่จอ <b>reTerminal</b> มอง 3 วินาที แล้วหันหน้าหนี ตอบ: กี่ขวดต่อนาที ปกติไหม จริงหรือจำลอง</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ตัวเลขใหญ่สุดคือความเร็วสาย ป้าย SIM สีเหลืองมุมล่างซ้าย</div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> IDE ขึ้นการ์ดขอ PIN: ยังไม่จับคู่ ทำขั้น 2 ก่อน · บอร์ดมีปัญหา: <b>Run on Emulator</b></div>
</div>
</div>

---

## กิจกรรม 1 ขั้น 1 (3/3): แก้เกณฑ์ลม 1 จุด

<div class="play">
<div>
<div class="shot"><img src="img/steps/s06/s06-st-a1c.webp" alt="บรรทัด AIR_LOW = 5.5 เลข 1 ; ปุ่ม Program to Device ของ BENTO IDE เลข 2 ; หน้าต่าง Upload Successful ของ reTerminal ปุ่ม OK เลข 3 ; จอโรงงานใน Emulator หลังแก้ เลข 4 ที่บรรทัดโต๊ะสะสมและลมสีเหลือง ; บรรทัด AIR_LOW = 7.0 ที่แก้กลับ เลข 5" style="max-height:560px"></div>
<div class="credit">ภาพจาก BENTO IDE และ BENTO Emulator · ปุ่มและหน้าต่าง Upload Successful ถ่ายจาก BENTO IDE ตอนต่อ reTerminal จริง (reTerminal ไม่ถาม Replace ครั้งแรกถาม PIN ก่อน)</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> ใต้ <code># ===== ตั้งค่า =====</code> แก้ <code>AIR_LOW = 5.5</code> เป็น <code>7.0</code></span></li>
<li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>Program to Device</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าต่าง <b>Upload Successful</b> กด <b>OK</b></span></li>
<li><span>ที่จอ <b>reTerminal</b> ดูบรรทัด "โต๊ะสะสม … ลม … bar"</span></li>
<li><span>ใน <b>BENTO IDE</b> บรรทัดเดิม แก้ <code>7.0</code> กลับเป็น <code>5.5</code></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> บรรทัดลมเป็นสีเหลือง เพราะลมจำลองราว 6.6 bar ต่ำกว่าเกณฑ์ใหม่</div>
<div class="dots">

① `AIR_LOW = 7.0` → ④ บรรทัดลมเปลี่ยนเป็นสีเหลือง

</div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> ไม่เหลือง: แก้แล้วกด <b>Program to Device</b> ใหม่หรือยัง</div>
</div>
</div>

---

## กิจกรรม 1 ขั้น 2: จับคู่ reTerminal กับ BENTO IDE ด้วย PIN

<div class="play">
<div>
<div class="shot"><img src="img/steps/s06/s06-st-pair1b.webp" alt="หน้าแรกของ reTerminal เลข 1 ที่แถว Wi-Fi เลข 2 ที่ไอคอน Settings ปิดชื่อสถานที่และเลขที่อยู่ด้วยกล่องดำ ; หน้า Settings ของ reTerminal แถบซ้าย แถว BENTO IDE เลข 3 ; ปุ่ม Program to Device ของ BENTO IDE เลข 4 ; ที่ควรเห็น การ์ด Program your BENTO RPi ช่อง PIN ปิดด้วยกล่องดำ" style="max-height:560px"></div>
<div class="credit">ภาพจากจอ reTerminal จริงและ BENTO IDE ปิดข้อมูลส่วนตัวด้วยกล่องดำ</div>
</div>
<div>
<div class="tip" style="margin-top:0"><b>ข้ามได้</b> ถ้าจับคู่ไว้แล้วตั้งแต่คาบ 2 ไปขั้น 3 เลย</div>
<ol class="steps">
<li><span>ที่จอ <b>reTerminal</b> หน้าแรก ดูแถว <b>Wi-Fi</b> ต้องต่อวงเดียวกับโน้ตบุ๊ก</span></li>
<li><span>ที่จอ <b>reTerminal</b> หน้าแรก แตะ <b>Settings</b></span></li>
<li><span>ที่จอ <b>reTerminal</b> แถบซ้าย แตะ <b>BENTO IDE</b></span></li>
<li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>Program to Device</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> IDE ขึ้นการ์ด <b>Program your BENTO RPi</b> พร้อม PIN (ภาพล่าง)</div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> ยังไม่ต่อ Wi-Fi: แตะปุ่ม <b>Wi-Fi</b> มุมขวาบนของ reTerminal ให้โค้ชช่วย</div>
</div>
</div>

---

## กิจกรรม 1 ขั้น 2: จับคู่ reTerminal กับ BENTO IDE ด้วย PIN (ต่อ)

<div class="play">
<div>
<div class="shot"><img src="img/steps/s06/s06-st-pair2b.webp" alt="ช่อง PIN from BENTO IDE และแป้นตัวเลขบน reTerminal เลข 1 ; หน้าต่าง Enter your BENTO PIN เลข 2 ที่แป้นตัวเลข เลข 3 ที่ปุ่ม OK ; การ์ด Is this your board? ปุ่ม Yes เลข 4 ชื่อบอร์ดปิดด้วยกล่องดำ ; หน้าต่าง Upload Successful ของ reTerminal ปุ่ม OK เลข 5" style="max-height:560px"></div>
<div class="credit">ภาพจากจอ reTerminal จริงและ BENTO IDE ปิดข้อมูลส่วนตัวด้วยกล่องดำ</div>
</div>
<div>
<ol class="steps">
<li><span>ที่จอ <b>reTerminal</b> พิมพ์ PIN ที่ IDE โชว์ ลงช่อง <b>PIN from BENTO IDE</b></span></li>
<li><span>ที่จอ <b>reTerminal</b> หน้าต่าง <b>Enter your BENTO PIN</b> ใส่ BENTO PIN ที่โค้ชบอก</span></li>
<li><span>ที่จอ <b>reTerminal</b> แตะ <b>OK</b></span></li>
<li><span>ใน <b>BENTO IDE</b> การ์ด <b>Is this your board?</b> กด <b>Yes</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าต่าง <b>Upload Successful</b> กด <b>OK</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> โปรแกรมรันบน reTerminal ครั้งต่อไปขึ้นแค่ <b>Upload Successful</b></div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> PIN หมดอายุ: กด <b>Program to Device</b> ใหม่ ไม่จด PIN ลงใบงานหรือคลิป</div>
</div>
</div>

---

## กิจกรรม 1 ขั้น 3: ส่งจอโรงงานลง reTerminal แล้วดูจอบอร์ด

<div class="play">
<div>
<div class="shot"><img src="img/steps/s06/s06-st-a13.webp" alt="ปุ่ม Program to Device ของ BENTO IDE เลข 1 ; หน้าต่าง Upload Successful ของ reTerminal ปุ่ม OK เลข 2 ; จอ reTerminal บน BENTO Emulator เลข 3 ที่ป้าย SIM" style="max-height:560px"></div>
<div class="credit">ปุ่มและหน้าต่าง Upload Successful ถ่ายจาก BENTO IDE ตอนต่อ reTerminal จริง (reTerminal ไม่ถาม Replace ครั้งแรกถาม PIN ก่อน) จอล่างคือ BENTO Emulator (reTerminal)</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>Program to Device</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าต่าง <b>Upload Successful</b> กด <b>OK</b></span></li>
<li><span>ที่จอ <b>reTerminal</b> หาป้าย <b>SIM จับคู่ BENTO IDE ใน Scene</b> มุมล่างซ้าย แล้วอ่านป้ายไทยให้ครบ</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอสายบรรจุขวดบน reTerminal ตัวเลขใหญ่อยู่ที่เดิม ป้ายไทยอ่านออก</div>
<div class="dots">

<b>ทำเอง:</b> ในตัวแก้ไข กด <b>Ctrl+F</b> (Mac: <b>Cmd+F</b>) พิมพ์ <code>สายบรรจุขวด PET</code> กด Enter แก้เป็นชื่อสายของเรา แล้ว <b>Program to Device</b> อีกรอบ

</div>
<div class="shot"><img src="img/steps/s06/s06-st-find.webp" alt="ช่องค้นหาในตัวแก้ไขของ BENTO IDE คำ สายบรรจุขวด PET ถูกไฮไลต์" style="max-height:100px"></div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> IDE ไปหน้าขอ PIN: ยังไม่จับคู่ ทำขั้น 2 ก่อน · บอร์ดมีปัญหา: <b>Run on Emulator</b></div>
</div>
</div>

---

## หัวใจของโค้ด กิจกรรม 1 และ 2: หัวโปรแกรม (ค่าเชื่อมต่อ 5 บรรทัด + PREFIX) และสั่งจอเฉพาะค่าที่เปลี่ยน

<div class="cols">
<div>

```python
SCENE_IP = ""  # จับคู่กับ Scene แล้ว ว่างไว้ · ยังไม่จับคู่ วาง 5 บรรทัด
BROKER = SCENE_IP
BROKER_PORT = 1884
PLC_HOST = SCENE_IP
PLC_PORT = 5020
PREFIX = "industry/"
...
# ===== ตั้งค่า =====
CLIENT = "bento-industry-basic"  # ชื่อบอร์ดบน broker (ห้ามซ้ำ)
```

```python
def show(w, key, s, al=False):  # ข้อความ (al = เตือนจริง: ไม่ปิดบัง)
    ...
    if SHOWN.get(key) != s:
        SHOWN[key] = s
        w.text(s)
```

</div>
<div class="c40">
<div class="shot"><img src="img/steps/s06/s06-p18-header-dots.webp" alt="จอ reTerminal สายบรรจุขวด PET ตัวอักษร A ที่ป้าย SIM ล่างซ้าย ตัวอักษร B ที่บรรทัดโต๊ะสะสมและลม" style="max-height:170px"></div>
<div class="credit">ภาพจาก BENTO Emulator (reTerminal) ที่รัน hmi-industry-scene-basic โดย SCENE_IP ว่าง</div>

<div class="dots">

A `SCENE_IP = ""` → ว่าง จอจึงใช้ค่าจำลอง และขึ้นป้าย SIM สีเหลืองล่างซ้าย อ่านว่า "SIM จับคู่ BENTO IDE ใน Scene" ค่าจริงมาคาบ 9
B `show(w, key, s)` → สั่งจอเฉพาะเมื่อข้อความเปลี่ยน เช่น บรรทัด "โต๊ะสะสม 22 % ลม 6.7 bar" ถ้าลบ `if` จอยังถูก แต่บอร์ดทำงานหนักเปล่า ๆ

</div>

<p style="font-size:.78em">ทุกแถวเขียนบนกริด 792x398 แล้วขยายเต็มจอ (<code>ui.width()</code> บรรทัด 238 ของตัวอย่างเต็ม) ใช้ได้ทั้ง Eva Kit 800x480 และ reTerminal 853x480 ห้ามเดา IP เพราะ IP ที่ไม่มีเครื่องอยู่ทำบอร์ดค้างนาน และ <code>CLIENT</code> ห้ามซ้ำในห้อง ตั้งเป็น <code>ret-&lt;เลขโต๊ะ&gt;</code></p>
</div>
</div>

---

## จอแย่ vs จอดี: จอเดียวรวมทุกอย่าง กับจอ 3 ระดับ

<div class="duo">
<figure><img src="img/steps/s06/s06-pvg-poor.webp" alt="จอ hmi-industry-scene-basic ทุกค่าอยู่บนจอเดียว กรอบ ① ครอบทั้งจอ"><figcaption><b>ก่อน</b> <code>hmi-industry-scene-basic</code> จอเดียวรวมทุกอย่าง ถ้ามีเรื่องผิดปกติต้องไล่อ่านทีละค่าว่าเครื่องไหน</figcaption></figure>
<figure><img src="img/guide/hmi-industry-3level-reterminal.webp" alt="จอ hmi-industry-3level-reterminal ระดับภาพรวมโรงงาน แผนที่ไอโซเมตริกมีหมุดเครื่อง และการ์ด OEE ทางขวา"><figcaption><b>หลัง</b> <a href="https://ide.bentoedge.com/?example=hmi-industry-3level-reterminal" target="_blank"><code>hmi-industry-3level-reterminal</code></a> ภาพรวม → สาย → หน้าเครื่อง (แนว ISA-101) ภาพนี้คือระดับภาพรวม ค่อยลงรายละเอียดทีละระดับ</figcaption></figure>
</div>

<div class="chal" style="margin-top:.4em"><b>คุยกับเพื่อนข้างโต๊ะ:</b> อันไหนที่โรงงาน/SME ยอมจ่าย เพราะอะไร</div>

<div class="goal"><b>ลองคิดต่อ (ข้อสันนิษฐาน ไม่ใช่ข้อเท็จจริง):</b> หาเครื่องที่หยุดได้ในไม่กี่วินาที เวลาสายหยุดสั้นลง. เห็นด้วยไหม เพราะอะไร</div>

<div class="tip"><b>มูลค่าของจอ</b> หัวหน้าสายของโรงงานบรรจุขวด SME ยืนดูจอ reTerminal ข้างสาย จอ 3 ระดับที่อ่านออกใน 3 วินาทีพาเดินไปหาเครื่องที่หยุดได้ถูกตัว แทนไล่อ่านทีละค่าบนจอเดียว ประหยัดเวลาหาจุดเสีย และลดการสั่งผิดเครื่อง</div>

<div class="tip"><b>ลองต่อเอง:</b> จอ "ก่อน" ยังใช้สีเขียวกับคำ "สายเดิน" ถ้าทำให้ตอนปกติเป็นสีเทา จอจะดีขึ้นไหม จดคำตอบไว้ใช้ตอนแต่งจอในกิจกรรม 3</div>

---

## กิจกรรม 2 ขั้น 1: เลือกแถว Smart HMI ตามสายงานของเรา

<div class="trio" style="grid-template-columns:repeat(3,1fr);gap:10px 14px">
<figure><img src="img/ex/hmi-industry-scene-basic.webp" alt="จอสายบรรจุขวด" style="max-height:180px"><figcaption><b>โรงงาน</b> <a href="https://ide.bentoedge.com/?example=hmi-industry-scene-basic" target="_blank"><code>hmi-industry-scene-basic</code></a> → <code>air_low</code>, <a href="https://ide.bentoedge.com/?example=hmi-machine-control-scene-basic" target="_blank"><code>hmi-machine-control-scene-basic</code></a></figcaption></figure>
<figure><img src="img/ex/hmi-water-supply-scene-basic.webp" alt="จอโรงผลิตน้ำประปา" style="max-height:180px"><figcaption><b>ฟาร์ม / น้ำ</b> <a href="https://ide.bentoedge.com/?example=hmi-water-supply-scene-basic" target="_blank"><code>hmi-water-supply-scene-basic</code></a>, <a href="https://ide.bentoedge.com/?example=hmi-farm-scene-basic" target="_blank"><code>hmi-farm-scene-basic</code></a> (reTerminal เท่านั้น)</figcaption></figure>
<figure><img src="img/ex/hmi-elder-care-scene-basic.webp" alt="จอบ้านพักผู้สูงอายุ" style="max-height:180px"><figcaption><b>ผู้สูงอายุ / สุขภาพ</b> <a href="https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic" target="_blank"><code>hmi-elder-care-scene-basic</code></a> → <code>med_cabinet</code></figcaption></figure>
<figure><img src="img/ex/hmi-building-scene-basic.webp" alt="จออาคารสำนักงาน" style="max-height:180px"><figcaption><b>อาคาร / พลังงาน / เมือง</b> <a href="https://ide.bentoedge.com/?example=hmi-building-scene-basic" target="_blank"><code>hmi-building-scene-basic</code></a> → <code>server_room_hot</code>, <a href="https://ide.bentoedge.com/?example=hmi-energy-scene-basic" target="_blank"><code>hmi-energy-scene-basic</code></a> → <code>overvoltage</code>, <a href="https://ide.bentoedge.com/?example=hmi-city-ops-scene-basic" target="_blank"><code>hmi-city-ops-scene-basic</code></a> → <code>ambulance_route</code></figcaption></figure>
<figure><img src="img/ex/hmi-pos-scene-basic.webp" alt="จอร้านกาแฟ" style="max-height:180px"><figcaption><b>คีออสก์ / คลัง / ปลอดภัย</b> <a href="https://ide.bentoedge.com/?example=hmi-pos-scene-basic" target="_blank"><code>hmi-pos-scene-basic</code></a> → <code>fridge_door</code>, <a href="https://ide.bentoedge.com/?example=hmi-logistics-scene-basic" target="_blank"><code>hmi-logistics-scene-basic</code></a> → <code>man_trap</code>, <a href="https://ide.bentoedge.com/?example=hmi-security-scene-basic" target="_blank"><code>hmi-security-scene-basic</code></a> → <code>supervisory</code></figcaption></figure>
<div class="tip" style="font-size:.9em;align-self:center">ทุกแถวมีเลย์เอาต์ reTerminal 853x480 เลือกแถวที่ใกล้หน้างานที่เราไปสัมภาษณ์มาที่สุด สายโรงงานเลือก <code>hmi-machine-control-scene-basic</code> ได้ ลูกศร → คือภารกิจ BENTO Scene ของแถว ใช้คาบ 9</div>
</div>

<div class="credit">ภาพจาก BENTO Emulator ชั้น Smart HMI ใน Example Explorer</div>

---

## กิจกรรม 2 ขั้น 2 (1/2): เปิดแถวของเรา แล้วตั้ง CLIENT

<div class="play">
<div>
<div class="shot"><img src="img/steps/s06/s06-st-a22a.webp" alt="หน้าต่างที่เปิดหลังกดลิงก์ hmi-elder-care-scene-basic เลข 1 ที่ชื่อ เลข 2 ที่ปุ่ม Open in Python ; หน้าต่าง Replace the code in the editor ปุ่มม่วง เลข 3 ; บรรทัดในตัวแก้ไขของ BENTO IDE ที่ต้องแก้หรือหา เลข 4" style="max-height:560px"></div>
<div class="credit">ภาพจาก BENTO IDE เลขในภาพตรงกับเลขขั้น · เลข 1 = หน้าต่างที่เปิดหลังกดลิงก์</div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทายก่อนรัน:</b> คนที่ยืนดูจอแถวนี้คือใคร เขาอยากรู้อะไร 3 ข้อ</div>
<ol class="steps">
<li><span>ในเบราว์เซอร์ หน้าคอร์สนี้ กดลิงก์แถวที่เลือก (ในภาพคือ <a href="https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic" target="_blank"><code>hmi-elder-care-scene-basic</code></a>)</span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าต่างตัวอย่าง กด <b>Open in Python</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ขึ้นหน้าต่าง <b>Replace the code in the editor?</b> กดปุ่มม่วง <b>เปิด Smart HMI: …</b> (ไม่ขึ้นก็ข้าม)</span></li>
<li><span>ใน <b>BENTO IDE</b> ใต้ <code># ===== ตั้งค่า =====</code> แก้เป็น <code>CLIENT = "ret-&lt;เลขโต๊ะ&gt;"</code></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> <code>SCENE_IP = ""</code> ยังว่าง และ <code>CLIENT = "ret-07"</code> (โต๊ะ 07) ชื่อเดียวกับชื่อบอร์ดตอนจับคู่ใน Scene</div>
</div>
</div>

---

## กิจกรรม 2 ขั้น 2 (2/2): ส่งลงบอร์ด แล้วจดว่าวิดเจ็ตไหนตอบอะไร

<div class="play">
<div>
<div class="shot"><img src="img/steps/s06/s06-st-a22b.webp" alt="ปุ่ม Program to Device ของ BENTO IDE เลข 1 ; หน้าต่าง Upload Successful ของ reTerminal ปุ่ม OK เลข 2" style="max-height:330px"></div>
<div class="shot"><img src="img/steps/s06/s06-st-a22c.webp" alt="จอ reTerminal บน BENTO Emulator แถวบ้านพักผู้สูงอายุ เลข 3 ที่ตัวเลขเรียกที่ยังเปิด" style="max-height:220px"></div>
<div class="credit">ปุ่มและหน้าต่าง Upload Successful ถ่ายจาก BENTO IDE ตอนต่อ reTerminal จริง (reTerminal ไม่ถาม Replace ครั้งแรกถาม PIN ก่อน) ภาพล่างคือ BENTO Emulator (reTerminal)</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>Program to Device</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าต่าง <b>Upload Successful</b> กด <b>OK</b></span></li>
<li><span>ที่จอ <b>reTerminal</b> ดูจอ แล้วจดในสมุด: ใครยืนดู จอตอบ 3 คำถามอะไร วิดเจ็ตไหนตอบข้อไหน</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอขึ้นป้าย <b>SIM จับคู่ BENTO IDE ใน Scene</b> <b>ผ่านเมื่อ</b> ชี้บนจอได้ว่าวิดเจ็ตไหนตอบคำถามไหน</div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> ขึ้น SIM ถูกแล้วสำหรับวันนี้ อย่าเดา IP ใส่เอง · บอร์ดมีปัญหา: <b>Run on Emulator</b></div>
</div>
</div>

---

## ใน HMI Studio มีอะไร

<div class="flow" style="margin-top:0"><b>Open in<br>HMI Studio</b><i>→</i><b>แท็บ<br>ออกแบบ</b><i>→</i><b>สีหลัก<br>ของแอป</b><i>→</i><b>Emulator<br>ใน Studio</b><i>→</i><b>Program<br>to Device</b></div>

<div class="cols">
<div class="c55">
<div class="shot"><img src="img/course/s05-studio-overview.webp" alt="HMI Studio เปิดแถว hmi-elder-care-scene-basic บนบอร์ด BENTO RPi (reTerminal) แถบซ้าย ภาพจอ ช่อง BENTO Flow และแผงขวาแท็บ ออกแบบ กับ เหตุการณ์" style="max-height:330px"></div>
<div class="credit">ภาพจาก BENTO IDE, BENTO HMI Studio (Beta) เปิดแถว hmi-elder-care-scene-basic: ภาพจอ (ซ้าย) BENTO Flow (กลาง) แผงคุณสมบัติ (ขวา)</div>
</div>
<div>
<ul class="anim-in" style="font-size:.74em">
<li>Studio เขียนโค้ดส่วนหน้าจอให้ ส่วนรับส่งข้อมูลยังเป็นโค้ดของเรา</li>
<li><b>213 แม่แบบ</b> ในนั้น <b>86</b> มีเลย์เอาต์ reTerminal 853x480</li>
<li><b>34 ชนิดวิดเจ็ต</b> วางซ้อนเป็นชั้นได้ ชั้นบนสุดทับชั้นล่าง</li>
<li>แผงขวาสองแท็บ: <b>ออกแบบ</b> และ <b>เหตุการณ์</b></li>
<li><b>Emulator</b> (แถบบนของ Studio) เขียน <code>main.py</code> ลงตัวแก้ไขแล้วรัน</li>
</ul>
<div class="warn"><b>ข้อจำกัดที่ Studio เตือน</b><br>มุมซ้ายบนบอร์ดใช้เปิดแถบระบบ ห้ามวางปุ่ม<br>ไทยใช้ขนาด 20 ขึ้นไป ป้ายละราว 126 ไบต์ ไทยตัวละ 3 ไบต์<br>ป้ายไทยแสดง ° ไม่ได้ แยก °C เป็นป้ายเอง<br>วิดเจ็ตไม่เกิน 64 ชิ้นต่อจอ ข้อความ MQTT ไม่เกิน 255 ไบต์</div>
<div class="no">แม่แบบ Ambient ไม่มีเลย์เอาต์ reTerminal ใน Studio ให้ใช้แถว Smart HMI</div>
</div>
</div>

---

## บรรทัดเครื่องหมาย: Studio ดูแลตรงไหน ของเราตรงไหน

<div class="cols">
<div>

```python
SCENE_IP = ""                 # ของเรา: หัวโปรแกรม บรรทัด 1–6
# >>> HMI Studio: edits start  (บรรทัด 7)
#   ตำแหน่ง ขนาด สี ข้อความ ที่แก้ใน Studio
# <<< HMI Studio: edits end
...
CLIENT = "ret-07"             # ของเรา
...
# >>> HMI Studio: added widgets start
#   ชิ้นที่เพิ่ม และเหตุการณ์ของมัน
# <<< HMI Studio: added widgets end
...
while True:                   # ของเรา: ui.poll() ทุกรอบ
```

<div class="warn">แก้ด้วยมือระหว่างเครื่องหมาย การสร้างโค้ดครั้งต่อไปจะเขียนทับ</div>

</div>
<div class="c45">
<div class="shot"><img src="img/steps/s06/s06-p35-zoom.webp" alt="บน: ตัวแก้ไขบรรทัด 1 ถึง 7 B คือบรรทัด 7 edits start ล่างซ้าย: หัวจอใน Emulator มี C ล่างขวา: ป้าย SIM มี A" style="max-height:240px"></div>
<div class="credit">ภาพจาก BENTO IDE, hmi-elder-care-scene-basic หลังกด Emulator ใน Studio แล้วปิด Studio: บรรทัด 7 คือ <code>edits start</code></div>
<div class="dots">

A `SCENE_IP = ""` → ว่าง จอจึงขึ้นป้าย "SIM จับคู่ BENTO IDE ใน Scene" สีเหลืองล่างซ้าย (ภาพ A)
B `# >>> HMI Studio: edits start` → ในภาพนี้คือบรรทัด 7 เริ่มช่วงที่ Studio เขียนให้ แก้ด้วยมือในช่วงนี้จะถูกเขียนทับ
C `_BENTO_EDITS = {8: ("Label", (21, 9, -1, -1), ...` → ตำแหน่ง x 21 y 9 ของป้ายหัวจอ ผลคือ "บ้านพักผู้สูงอายุ โต๊ะ 07" มุมซ้ายบน

</div>

<div class="think">ค่าที่โปรแกรมเปลี่ยนเองตอนรัน (เวลา ค่าเซนเซอร์ สถานะ) แก้ใน Studio ไม่ได้ ต้องแก้ในโค้ดนอกเครื่องหมาย</div>
</div>
</div>

---

## กิจกรรม 3 ขั้น 1: เปิดแถวเดิมใน HMI Studio

<div class="play">
<div>
<div class="shot"><img src="img/steps/s06/s06-st-a31.webp" alt="หน้าต่างที่เปิดหลังกดลิงก์ hmi-elder-care-scene-basic เลข 1 ที่ชื่อ เลข 2 ที่ปุ่ม Open in HMI Studio ; กล่อง Welcome back มุมขวาบน ปุ่มกากบาท เลข 3 ; แถบบนของ Studio ชื่อบอร์ด BENTO RPi (reTerminal) เลข 4" style="max-height:560px"></div>
<div class="credit">ภาพจาก BENTO IDE เลขในภาพตรงกับเลขขั้น · เลข 1 = หน้าต่างที่เปิดหลังกดลิงก์</div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทายก่อนเปิด:</b> จอใน Studio จะเหมือนจอที่เพิ่งรันไหม</div>
<ol class="steps">
<li><span>ในเบราว์เซอร์ หน้าคอร์สนี้ <a href="#31">สไลด์ 31</a> กดลิงก์แถวเดียวกับกิจกรรม 2</span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าต่างตัวอย่าง กด <b>Open in HMI Studio</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Welcome back — your code is restored</b> กด <b>×</b> (อย่ากด <b>Start fresh</b>)</span></li>
<li><span>ใน <b>BENTO IDE</b> แถบบนของ Studio ดูชื่อบอร์ด ต้องเป็น <b>BENTO RPi (reTerminal)</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ภาพจอกลาง Studio เป็นแถวที่เลือก</div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> ไม่มีปุ่ม Open in HMI Studio: แถวนั้นไม่มีแม่แบบ ใช้แถว Smart HMI · บอร์ดไม่ตรง: เลือกใน <b>Welcome</b> ก่อน</div>
</div>
</div>

---

## กิจกรรม 3 ขั้น 2 (1/2): แก้คำและตำแหน่ง

<div class="play">
<div>
<div class="shot"><img src="img/steps/s06/s06-st-a32a.webp" alt="ภาพจอใน Studio ป้ายหัวจอ เลข 1 ; แผงขวา หัวข้อ เนื้อหา ช่อง ข้อความ เลข 2 ; แผงขวา หัวข้อ ตำแหน่งและขนาด ช่อง x เลข 3" style="max-height:560px"></div>
<div class="credit">ภาพจาก BENTO IDE เลขในภาพตรงกับเลขขั้น</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> บนภาพจอของ Studio คลิกป้ายหัวจอ</span></li>
<li><span>ใน <b>BENTO IDE</b> แผงขวา ช่อง <b>ข้อความ</b> พิมพ์คำของหน้างานเรา</span></li>
<li><span>ใน <b>BENTO IDE</b> แผงขวา ช่อง <b>x</b> พิมพ์เลขใหม่ เช่น <code>32</code></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ภาพจอเปลี่ยนตามทันที</div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> ช่องที่ขึ้น <b>โปรแกรมกำหนด</b> แก้ใน Studio ไม่ได้ เลือกชิ้นอื่น</div>
</div>
</div>

---

## กิจกรรม 3 ขั้น 2 (2/2): เปลี่ยนสีหลักของแอป

<div class="play">
<div>
<div class="shot"><img src="img/steps/s06/s06-st-a32b.webp" alt="ภาพจอใน Studio พื้นว่างแถวล่าง เลข 1 ; แผงขวา หัวข้อ หน้าจอ ช่อง สีหลักของแอป เลข 2 ; ชุดสีหลัก เลข 3" style="max-height:560px"></div>
<div class="credit">ภาพจาก BENTO IDE เลขในภาพตรงกับเลขขั้น</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> บนภาพจอ คลิกที่ว่างแถวล่าง (เลิกเลือกชิ้น)</span></li>
<li><span>ใน <b>BENTO IDE</b> แผงขวา กดช่อง <b>สีหลักของแอป</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ในชุด <b>สีหลัก</b> กดสีที่ชอบ 1 สี</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> สีเน้นบนภาพจอเปลี่ยน</div>
<div class="tip">เลือกสีให้สงบ สีเด่นเก็บไว้ให้ของผิดปกติ</div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> แผงขวาไม่ขึ้นหัวข้อ <b>หน้าจอ</b>: คลิกที่ว่างบนภาพจออีกครั้ง</div>
</div>
</div>

---

## กิจกรรม 3 ขั้น 3 (1/2): ให้ Studio เขียนโค้ดลงตัวแก้ไข

<div class="play">
<div>
<div class="shot"><img src="img/steps/s06/s06-st-a33a.webp" alt="ปุ่ม Emulator ของ Studio เลข 1 ; หน้าต่าง ตัวแก้ไขมีโค้ดอยู่แล้ว ปุ่ม แทนที่ด้วย เลข 2 ; ปุ่มกากบาทปิด Studio ข้างแผง Emulator เลข 3 ; บรรทัด HMI Studio edits start ในตัวแก้ไข เลข 4" style="max-height:560px"></div>
<div class="credit">ภาพจาก BENTO IDE เลขในภาพตรงกับเลขขั้น</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> แถบบนของ Studio กด <b>Emulator</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าขึ้นหน้าต่าง <b>ตัวแก้ไขมีโค้ดอยู่แล้ว</b> กด <b>แทนที่ด้วย …</b> (ไม่ขึ้น ทำข้อถัดไป)</span></li>
<li><span>ใน <b>BENTO IDE</b> แถบบนของ Studio กด <b>×</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ในโค้ด หาบรรทัด <code># &gt;&gt;&gt; HMI Studio: edits start</code></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> มีบรรทัดเครื่องหมายคู่ start กับ end</div>
<div class="dots">

① คำ สี และ x ที่แก้ → ④ Studio เขียนไว้ระหว่างบรรทัดเครื่องหมาย

</div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> หาไม่เจอ: ค้นคำว่า <code>HMI Studio:</code></div>
</div>
</div>

---

## กิจกรรม 3 ขั้น 3 (2/2): ตั้ง CLIENT อีกครั้ง แล้วส่งลงบอร์ด

<div class="play">
<div>
<div class="shot"><img src="img/steps/s06/s06-st-a33b.webp" alt="บรรทัด CLIENT ใต้ ตั้งค่า เลข 1 ; ปุ่ม Program to Device ของ BENTO IDE เลข 2 ; หน้าต่าง Upload Successful ของ reTerminal ปุ่ม OK เลข 3" style="max-height:560px"></div>
<div class="credit">ภาพจาก BENTO IDE · ปุ่มและหน้าต่าง Upload Successful ถ่ายจาก BENTO IDE ตอนต่อ reTerminal จริง (reTerminal ไม่ถาม Replace ครั้งแรกถาม PIN ก่อน)</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> ใต้ <code># ===== ตั้งค่า =====</code> แก้เป็น <code>CLIENT = "ret-&lt;เลขโต๊ะ&gt;"</code></span></li>
<li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>Program to Device</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าต่าง <b>Upload Successful</b> กด <b>OK</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอ reTerminal แสดงสิ่งที่แก้ <b>ผ่านเมื่อ</b> บอกได้ว่าบรรทัดไหน Studio เขียน บรรทัดไหนของเรา</div>
<div class="tip"><code>CLIENT</code> กลับเป็นค่าแม่แบบ เพราะ Studio แทนโค้ดทั้งไฟล์</div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> บอร์ดมีปัญหา: <b>Run on Emulator</b></div>
</div>
</div>

---

<!-- _class: brk -->

# พัก 10 นาที

กลับมาแล้วต่อกิจกรรม 4: ปุ่มที่แตะแล้วป้ายเปลี่ยน
<!-- nopic-ok: หน้าพัก -->

---

## กิจกรรม 4 ขั้น 1 (1/2): เพิ่มปุ่ม แล้วตั้งชื่อ

<div class="play">
<div>
<div class="shot"><img src="img/steps/s06/s06-st-a41a.webp" alt="ปุ่ม HMI บนแถบเครื่องมือของ IDE เลข 1 ; กล่อง Welcome back ปุ่มกากบาท เลข 2 ; แถบซ้าย ปุ่ม วิดเจ็ต เลข 3 ; รายการวิดเจ็ต ปุ่ม ui.Button เลข 4 ; แผงขวา ช่อง ชื่อตัวแปร เป็น btn_call เลข 5" style="max-height:560px"></div>
<div class="credit">ภาพจาก BENTO IDE เลขในภาพตรงกับเลขขั้น</div>
</div>
<div>
<p style="font-size:.74em">เลือก 1 คำถามจากสมุดกิจกรรม 2 ที่จอยังไม่ตอบ</p>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>HMI</b> (BENTO HMI Studio)</span></li>
<li><span>ใน <b>BENTO IDE</b> กล่อง <b>Welcome back — your code is restored</b> กด <b>×</b> (ไม่ขึ้นก็ข้าม)</span></li>
<li><span>ใน <b>BENTO IDE</b> แถบซ้ายของ Studio กด <b>วิดเจ็ต</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ในรายการ กด <b>ปุ่ม</b></span></li>
<li><span>ใน <b>BENTO IDE</b> แผงขวา ช่อง <b>ชื่อตัวแปร</b> พิมพ์ <code>btn_call</code></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ปุ่มใหม่ขึ้นบนภาพจอ</div>
</div>
</div>

---

## กิจกรรม 4 ขั้น 1 (2/2): เพิ่มป้าย แล้วตั้งชื่อ

<div class="play">
<div>
<div class="shot"><img src="img/steps/s06/s06-st-a41b.webp" alt="รายการวิดเจ็ต ข้อความ เลข 1 ; แผงขวา ช่อง ชื่อตัวแปร เป็น lbl_call เลข 2 ; แถบซ้าย ปุ่ม ชั้น และรายชื่อ lbl_call btn_call เลข 3" style="max-height:560px"></div>
<div class="credit">ภาพจาก BENTO IDE เลขในภาพตรงกับเลขขั้น</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> ในรายการวิดเจ็ต กด <b>ข้อความ</b></span></li>
<li><span>ใน <b>BENTO IDE</b> แผงขวา ช่อง <b>ชื่อตัวแปร</b> พิมพ์ <code>lbl_call</code></span></li>
<li><span>ใน <b>BENTO IDE</b> แถบซ้าย กด <b>ชั้น</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> แผง <b>ชั้น</b> มีชื่อ <code>btn_call</code> กับ <code>lbl_call</code></div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> ชิ้นใหม่ซ้อนกัน: แก้ x y อย่าวางทับป้ายสถานะ</div>
</div>
</div>

---

## กิจกรรม 4 ขั้น 2 (1/2): สั่งว่าแตะปุ่มแล้วป้ายไหนเปลี่ยน

<div class="play">
<div>
<div class="shot"><img src="img/steps/s06/s06-st-a42a.webp" alt="แผง ชั้น แถว btn_call เลข 1 ; แผงขวา แท็บ เหตุการณ์ เลข 2 ปุ่ม เมื่อแตะ เลข 3 ; การ์ดเหตุการณ์ ปุ่ม หรือตั้งเอง เลข 4 ; ช่อง เลือกชิ้น เลข 5 ; ช่องเลือกชิ้นที่เลือก lbl_call แล้ว เลข 6" style="max-height:560px"></div>
<div class="credit">ภาพจาก BENTO IDE เลขในภาพตรงกับเลขขั้น</div>
</div>
<div>
<div class="think" style="margin-top:0"><b>ทายก่อนตั้ง:</b> ถ้าป้ายไม่มีชื่อ เหตุการณ์จะเลือกมันได้ไหม</div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> แผง <b>ชั้น</b> กด <code>btn_call</code></span></li>
<li><span>ใน <b>BENTO IDE</b> แผงขวา กดแท็บ <b>เหตุการณ์</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>+ เมื่อแตะ</b></span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>หรือตั้งเอง</b> (ไม่มี: กด <b>+ เพิ่มสิ่งที่ทำ</b>)</span></li>
<li><span>ใน <b>BENTO IDE</b> กดช่อง <b>เลือกชิ้น…</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ในรายการ กด <code>lbl_call</code></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> การ์ดขึ้นช่อง <b>แสดงข้อความเป็น</b> ให้อัตโนมัติ</div>
</div>
</div>

---

## กิจกรรม 4 ขั้น 2 (2/2): พิมพ์ข้อความ แล้วลองแตะ

<div class="play">
<div>
<div class="shot"><img src="img/steps/s06/s06-st-a42b.webp" alt="ช่องพิมพ์ข้อความใต้ แสดงข้อความเป็น เลข 1 ; ปุ่ม Emulator ของ Studio เลข 2 ; หน้าต่าง ตัวแก้ไขมีโค้ดอยู่แล้ว ปุ่ม แทนที่ด้วย เลข 3 ; จอ Emulator แตะปุ่มแล้วป้ายขึ้น แจ้งแล้ว รอหัวหน้ากะ เลข 4 ที่ปุ่ม" style="max-height:560px"></div>
<div class="credit">ภาพจาก BENTO IDE เลขในภาพตรงกับเลขขั้น</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> ช่องใต้ <b>แสดงข้อความเป็น</b> พิมพ์ข้อความใหม่</span></li>
<li><span>ใน <b>BENTO IDE</b> แถบบนของ Studio กด <b>Emulator</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ถ้าขึ้นหน้าต่าง <b>ตัวแก้ไขมีโค้ดอยู่แล้ว</b> กด <b>แทนที่ด้วย …</b> (ไม่ขึ้น ทำข้อถัดไป)</span></li>
<li><span>ใน <b>BENTO IDE</b> แผง <b>BENTO Emulator</b> ของ Studio แตะปุ่มที่เพิ่ม</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ป้ายเปลี่ยนเป็นข้อความที่ตั้ง</div>
<!-- emu-ok: Studio ทดสอบเหตุการณ์บน Emulator -->
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> ไม่เปลี่ยน: ป้ายยังไม่มีชื่อ หรือยังไม่ได้กด <b>Emulator</b> ใหม่</div>
</div>
</div>

---

## กิจกรรม 4 ขั้น 3 (1/2): ดูโค้ดของชิ้นที่เพิ่ม

<div class="play">
<div>
<div class="shot"><img src="img/steps/s06/s06-st-a43a.webp" alt="ปุ่มกากบาทปิด Studio เลข 1 ; บรรทัด HMI Studio added widgets start เลข 2" style="max-height:420px"></div>
<div class="credit">ภาพจาก BENTO IDE เลขในภาพตรงกับเลขขั้น</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> แถบบนของ Studio กด <b>×</b></span></li>
<li><span>ใน <b>BENTO IDE</b> เลื่อนโค้ดลงล่างสุด หา <code># &gt;&gt;&gt; HMI Studio: added widgets start</code></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ชิ้นที่เพิ่มอยู่ใต้บรรทัดนี้ <b>ผ่านเมื่อ</b> บอกได้ว่าวิดเจ็ตนี้ตอบคำถามข้อไหน</div>
<div class="dots">

① `added widgets start` → ② ปุ่มกับป้ายใหม่บนจอมาจากโค้ดช่วงนี้

</div>
</div>
</div>

---

## กิจกรรม 4 ขั้น 3 (2/2): เก็บงานเป็น .zip

<div class="play">
<div>
<div class="shot"><img src="img/steps/s06/s06-st-a43b2.webp" alt="ปุ่ม HMI บนแถบเครื่องมือของ IDE เลข 1 ; ปุ่ม บันทึก บนแถบของ Studio เลข 2 ; หน้าต่างบันทึกของ macOS ช่อง Save As เลข 3 ปุ่ม Save เลข 4" style="max-height:500px"></div>
<div class="credit">หน้าต่างบันทึกในภาพเป็นของ macOS บน Windows หน้าตาต่างกัน</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>HMI</b></span></li>
<li><span>ใน <b>BENTO IDE</b> แถบบนของ Studio กด <b>บันทึก</b></span></li>
<li><span>ในเบราว์เซอร์ หน้าต่างบันทึกของ Chrome พิมพ์ชื่อ <code>s06_ret-&lt;เลขโต๊ะ&gt;.zip</code></span></li>
<li><span>ในเบราว์เซอร์ หน้าต่างเดียวกัน กด <b>Save</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> แถบล่างขึ้น <b>บันทึกแล้ว</b> พร้อมชื่อไฟล์ .zip</div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> ห้ามใส่รหัสผ่านลงไฟล์ · เก็บไฟล์ไว้ใช้คาบ 7 ถึง 8</div>
</div>
</div>

---

## กิจกรรม 4 ขั้น 4: ส่งงานของเราลง reTerminal แล้วแตะปุ่ม

<div class="play">
<div>
<div class="shot"><img src="img/steps/s06/s06-st-a44.webp" alt="ปุ่มกากบาทปิด Studio เลข 1 ; บรรทัด CLIENT ใต้ ตั้งค่า เลข 2 ; ปุ่ม Program to Device ของ BENTO IDE เลข 3 ; หน้าต่าง Upload Successful ของ reTerminal ปุ่ม OK เลข 4 ; ปุ่มที่เพิ่ม แตะแล้วป้ายขึ้น แจ้งแล้ว รอหัวหน้ากะ เลข 5" style="max-height:540px"></div>
<div class="credit">ภาพปุ่มถ่ายจาก BENTO Emulator · ปุ่มและหน้าต่าง Upload Successful ถ่ายจาก BENTO IDE ตอนต่อ reTerminal จริง (reTerminal ไม่ถาม Replace ครั้งแรกถาม PIN ก่อน)</div>
</div>
<div>
<div class="tip" style="margin-top:0">โค้ชส่งงานของผู้เรียน 1 คนให้ดูก่อน แล้วทุกคนส่งงานของตัวเองลง reTerminal ของตัวเอง</div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> แถบบนของ Studio กด <b>×</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ใต้ <code># ===== ตั้งค่า =====</code> แก้เป็น <code>CLIENT = "ret-&lt;เลขโต๊ะ&gt;"</code></span></li>
<li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>Program to Device</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าต่าง <b>Upload Successful</b> กด <b>OK</b></span></li>
<li><span>ที่จอ <b>reTerminal</b> แตะปุ่มที่เพิ่ม</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ป้ายบนจอ reTerminal เปลี่ยนเป็นข้อความที่ตั้ง</div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> ไม่เปลี่ยน: กด <b>Program to Device</b> ใหม่ · บอร์ดมีปัญหา: แตะปุ่มบนจอ <b>Emulator</b> ของ Studio</div>
</div>
</div>

---

<!-- _class: sec -->

<div class="when">2:20 – 2:45 งานรวม (ระดับ 5)</div>

# งานรวม: ตรวจจอก่อนส่งมอบ

<div class="lead">ตรวจตามรายการเดียวกันทุกครั้ง เพราะความจำของเราพลาดได้</div>

<div class="flow"><b>เปิด main.py</b><i>→</i><b>ตรวจข้อ 1–9<br>ใส่เลขบรรทัด</b><i>→</i><b>แก้ 1 ข้อ</b><i>→</i><b>ทดสอบ<br>3 วินาที</b><i>→</i><b>เล่าให้โค้ช<br>60 วินาที</b></div>

<div class="shot"><img src="img/steps/s06/s06-p34-gap-v2.webp" alt="หัวโปรแกรมในตัวแก้ไข A ครอบบรรทัด 2 ถึง 6 B ที่บรรทัด 1 SCENE_IP" style="max-height:230px"></div>
<div class="credit">ภาพจาก BENTO IDE ไฟล์ตัวอย่าง hmi-elder-care-scene-basic ไม่ใช่ main.py ของผู้เรียน</div>

<div class="dots">

A `BROKER` … `PREFIX` → บรรทัด 2 ถึง 6 คือ 5 บรรทัดของข้อ 1
B `SCENE_IP = ""` → บรรทัด 1 ที่อยู่เครื่อง Scene ตอนนี้ว่าง

</div>

---
## มาตรฐาน Smart HMI 13 ข้อ

<div class="cols">
<div style="font-size:.76em">

**ข้อ 1–9 ตรวจจากโค้ด (วันนี้)**
1. บรรทัดตั้งค่าครบ 5 บรรทัด
2. ทุก topic เป็น `PREFIX` + หัวข้อที่ระบบมี
3. ข้อความที่ส่งไม่เกิน 255 ไบต์
4. อ่านข้อความหลัง `subscribe` ทุกครั้ง
5. ยังไม่มีข้อมูลแรก จอบอก "No data yet"
6. ไม่ส่งค่าจำลองเหมือนค่าจริง
7. ไม่มีรหัสผ่านในโค้ด
8. มีบรรทัด `# SECURITY:`
9. ข้อความถึงผู้ใช้เรียกว่า BENTO App

**ข้อ 10–13 ตอนรันกับ Scene (คาบ 9 ถึง 11)** ต่อได้ ค่าเปลี่ยนตาม Scene คำสั่งได้คำตอบรับ เหตุขัดข้องทำให้เตือน

</div>
<div class="c45">
<div class="shot"><img src="img/steps/s06/s06-p32-check-dots.webp" alt="รายงานตรวจ BENTO App ข้อ 1 ถึง 9 PASS ข้อ 3 N/A A ที่ข้อ 2 B ที่ข้อ 4 C ที่ข้อ 8" style="max-height:230px"></div>
<div class="credit">ภาพจากเมนูตรวจ BENTO App ของ BENTO Scene (ไฟล์ E17.py ที่แก้ให้ผ่าน)</div>

<div class="dots">

A `PREFIX` → ข้อ 2 ทุกหัวข้อที่รับหรือส่งเป็น PREFIX + หัวข้อที่ระบบมี รายงานขึ้น PASS
B `subscribe` → ข้อ 4 อ่านข้อความหลัง subscribe ทุกครั้ง รายงานขึ้น PASS
C `# SECURITY:` → ข้อ 8 มีบรรทัดแนวทางความปลอดภัย รายงานขึ้น PASS

</div>
</div>
</div>

---
## มาตรฐาน Smart HMI 13 ข้อ: ทดสอบ 3 วินาที (ต่อ)

<div class="cols">
<div class="c45">
<div class="fig">
<svg viewBox="0 0 560 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:260px" role="img" aria-label="ทดสอบ 3 วินาที เปิดจอให้เพื่อนดูสามวินาที แล้วปิด ถามว่าตอนนี้ปกติไหม และต้องทำอะไร">
<image href="img/ex/hmi-elder-care-scene-basic.webp" x="0" y="0" width="300" height="180"/>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.33;0.34;0.96;1"/><rect x="0" y="0" width="300" height="180" fill="#0b1426"/><text x="150" y="98" font-size="20" font-weight="700" fill="#90a4ae" text-anchor="middle">ปิดจอแล้ว</text></g>
<g font-size="48" font-weight="700" text-anchor="middle" fill="#ffd54f" paint-order="stroke" stroke="#0b1426" stroke-width="6">
<g><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="1;1;0;0" keyTimes="0;0.11;0.111;1"/><text x="266" y="166">3</text></g>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.111;0.112;0.22;0.221;1"/><text x="266" y="166">2</text></g>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.221;0.222;0.33;0.331;1"/><text x="266" y="166">1</text></g>
</g>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.4;0.41;0.96;1"/><rect x="320" y="10" width="236" height="56" rx="12" fill="#e3f2fd" stroke="#1e88e5" stroke-width="3"/><text x="438" y="46" font-size="20" font-weight="700" fill="#1565c0" text-anchor="middle">ตอนนี้ปกติไหม?</text></g>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.52;0.53;0.96;1"/><rect x="320" y="80" width="236" height="56" rx="12" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/><text x="438" y="116" font-size="20" font-weight="700" fill="#e65100" text-anchor="middle">ต้องทำอะไร?</text></g>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.66;0.67;0.96;1"/><text x="280" y="226" font-size="17" fill="#37474f" text-anchor="middle">ตอบผิด = จอยังไม่ชัด</text><text x="280" y="256" font-size="17" fill="#37474f" text-anchor="middle">แก้ 1 จุด แล้วทดสอบซ้ำ</text></g>
</svg>
</div>
</div>
<div class="c45">
<div class="shot"><img src="img/ex/hmi-elder-care-scene-basic.webp" alt="จอบ้านพักผู้สูงอายุจาก Emulator ที่ใช้เปิดให้เพื่อนดู 3 วินาที" style="max-height:200px"></div>
<div class="credit">จอที่เปิดให้เพื่อนดู 3 วินาทีในแอนิเมชันซ้าย ภาพจาก BENTO Emulator, hmi-elder-care-scene-basic</div>
<div class="tip"><b>ทดสอบ 3 วินาที</b> เปิดจอให้เพื่อนดู 3 วินาทีแล้วปิด ถาม "ตอนนี้ปกติไหม และต้องทำอะไร" จุดที่แก้แล้วดีขึ้นทันที: ตัวเลขสำคัญใหญ่ขึ้น สีเตือนเฉพาะของที่ผิดปกติ คำคู่กับไฟ ป้าย SIM / LIVE ที่เดิมทุกหน้า</div>
</div>
</div>

---

## งานรวม: ตรวจจอของฉันตามมาตรฐาน Smart HMI 13 ข้อ

<div class="play">
<div>
<div class="shot"><img src="img/steps/s06/s06-st-sum1.webp" alt="แท็บ Python บนแถบบน เลข 1 ; เลขบรรทัดในตัวแก้ไข เลข 2 ; ตัวอย่างจุดที่ตรวจ ข้อ 8 บรรทัด # SECURITY: เลข 3 ; ปุ่ม Program to Device ของ BENTO IDE เลข 4 ; หน้าต่าง Upload Successful ของ reTerminal ปุ่ม OK เลข 5 ; จอ reTerminal หลังแก้ เลข 6" style="max-height:540px"></div>
<div class="credit">ภาพโค้ดและจอเป็นแถวตัวอย่าง hmi-elder-care-scene-basic · reTerminal ไม่ถาม Replace</div>
</div>
<div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> แถบบน กดแท็บ <b>Python</b></span></li>
<li><span>ใน <b>BENTO IDE</b> ตรวจข้อ 1–9 จด<b>เลขบรรทัด</b>ลงตารางในใบงาน หัวข้อ <b>งานรวม</b></span></li>
<li><span>ใน <b>BENTO IDE</b> แก้ข้อที่ไม่ผ่าน 1 จุด เช่น C ข้อ 8 <code># SECURITY:</code> (ผ่านหมด: ทดสอบ 3 วินาทีกับเพื่อน แล้วแก้จอ 1 จุด)</span></li>
<li><span>ใน <b>BENTO IDE</b> แถบเครื่องมือ กด <b>Program to Device</b></span></li>
<li><span>ใน <b>BENTO IDE</b> หน้าต่าง <b>Upload Successful</b> กด <b>OK</b></span></li>
<li><span>ที่จอ <b>reTerminal</b> ดูจุดที่แก้ แล้วเล่าให้โค้ช 60 วินาที</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอเห็นจุดที่แก้ <b>ผ่านเมื่อ</b> ตาราง 9 ข้อมีเลขบรรทัด เพื่อนตอบ 3 วินาทีถูก (ข้อ 10–13 เขียนว่าจะพิสูจน์ด้วยอะไร)</div>
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> หาหลักฐานไม่เจอ ค้น <code>SECURITY</code> <code>PREFIX</code> <code>No data yet</code> · บอร์ดมีปัญหา: <b>Run on Emulator</b></div>
</div>
</div>

---

## งานรวม: ปลายทางของการตรวจ

<div class="shot"><img src="img/guide/hmi_check_allpass.webp" alt="รายงานตรวจ BENTO App ตามมาตรฐาน บน E17.py หัวรายงาน ผ่านทุกข้อที่ตรวจได้ ข้อ 1 ถึง 9 PASS ข้อ 3 N/A ข้อ 10 ถึง 13 ตรวจตอนรัน" style="max-height:440px"></div>
<div class="credit">ปลายทาง: ข้อ 1–9 ผ่านครบ (ข้อ 3 ขึ้น N/A เพราะโปรแกรมนี้ไม่ส่งข้อความไป Scene ข้อ 10–13 ตรวจตอนรัน) ภาพจากเมนูตรวจ BENTO App ของ BENTO Scene บนไฟล์ E17.py ที่แก้ให้ผ่าน (เราใช้เมนูนี้คาบ 9)</div>

---

## ด่านของคาบ: โค้ชติ๊ก 3 ข้อ

<ul class="ticks">
<li><span><b>ด่าน 0 (ช่วงลองเล่น)</b> แก้ <code>tiny-tank</code> ให้หลับ 3 วินาที แล้วอธิบายได้ว่าทำไมแตะแล้วจอตอบช้า (หน้า "ลองเล่น: Python สั่ง LVGL วาด ถ้ามาถามช้า จอจะตอบช้า")</span></li>
<li><span><b>กิจกรรม 1 ถึง 3</b> จอแถวของเรารันบน reTerminal หลังแก้ใน Studio และชี้บรรทัดเครื่องหมายได้ว่าส่วนไหนของใคร (บอร์ดมีปัญหา: Run on Emulator)</span></li>
<li><span><b>งานรวม</b> ตาราง 13 ข้อ ข้อ 1–9 มีเลขบรรทัดครบ และเพื่อนตอบทดสอบ 3 วินาทีถูก</span></li>
</ul>

<div class="cols">
<div>
<div class="goal"><b>แฟ้มหลักฐาน 3 ชิ้น</b><br>1. ภาพจอ Emulator หรือจอ reTerminal หลังแก้ (ปิดชื่ออุปกรณ์ด้วยกล่องทึบ)<br>2. บรรทัดที่แก้ และบรรทัดเครื่องหมายของ Studio<br>3. คำอธิบาย 2 บรรทัดว่าวิดเจ็ตที่เพิ่มตอบคำถามข้อไหน</div>
</div>
<div>
<div class="shot"><img src="img/steps/s06/s06-p34-board-tank.webp" alt="จอ reTerminal ของ tiny-tank ถัง T-1 กับปั๊ม P-1 ระดับน้ำ 27 เปอร์เซ็นต์ ป้าย SIM" style="max-height:130px"></div>
<div class="credit">ภาพจอ tiny-tank ที่ใช้ในด่าน 0: ป้าย SIM มุมขวาบน</div>
<div class="coach"><b>ไปต่อ 1 ข้อ</b> ข้อไหนยังไม่ผ่าน โค้ชเขียน 1 บรรทัดในแฟ้มหลักฐาน ว่าคาบหน้าควรลองอะไรเพิ่ม</div>
</div>
</div>

---

## ความสามารถเพิ่มเติม (ไม่บังคับ) ทำเพิ่มถ้าเสร็จเร็ว

<div class="tiles" style="grid-template-columns:repeat(3,1fr);gap:8px">
<div class="tile"><img src="img/ex/rt-keys-was-pressed.webp" alt="จอ rt-keys-was-pressed ไฟ USR STA_RED STA_GREEN กับปุ่ม F1 F2 F3" style="height:104px"><b class="t">A ปุ่ม F1 ของ reTerminal</b><a href="https://ide.bentoedge.com/?example=rt-keys-was-pressed" target="_blank"><code>rt-keys-was-pressed</code></a> อ่านว่า <code>was_pressed()</code> ต่างจาก <code>is_pressed()</code> อย่างไร ทำไมคนใส่ถุงมือชอบปุ่มจริง</div>
<div class="tile"><img src="img/ex/hmi-water-supply-scene-basic.webp" alt="จอโรงผลิตน้ำประปา" style="height:104px"><b class="t">B จอเดียวกันบน Eva Kit</b>Welcome เลือก <b>PSoC Edge Eval Kit</b> เปิดแถวเดิม (ไม่ใช่ฟาร์ม โรงงาน เครื่องจักร) แล้ว Open in HMI Studio บอก 2 จุดที่เลย์เอาต์ต่าง</div>
<div class="tile"><img src="img/ex/aiot-s04-01-first-widgets.webp" alt="จอ widget ตัวแรก ปุ่มทักทายและลาก่อน" style="height:104px"><b class="t">C LVGL ด้วยมือ (Eva Kit)</b><a href="https://ide.bentoedge.com/?example=aiot-s04-01-first-widgets" target="_blank"><code>aiot-s04-01-first-widgets</code></a> เพิ่มวิดเจ็ตเอง 1 ชิ้น ชี้บรรทัดสร้างกับบรรทัดอัปเดต</div>
<div class="tile"><img src="img/ex/hmi-environment-air-quality.webp" alt="จอสถานีคุณภาพอากาศ AQI จาก PM2.5" style="height:104px"><b class="t">D จอคุณภาพอากาศ</b><a href="https://ide.bentoedge.com/?example=hmi-environment-air-quality" target="_blank"><code>hmi-environment-air-quality</code></a> คนเดินผ่านอ่านอะไรก่อน สี คำ หรือตัวเลข แตะปุ่มสลับคำแนะนำของกลุ่มเสี่ยง</div>
<div class="tile"><img src="img/ex/hmi-ambient-dune.webp" alt="จอเนินทรายเต็มจอ นาฬิกา ประโยคไทยและอังกฤษ" style="height:104px"><b class="t">E จอบรรยากาศ แก้ประโยคของเรา</b><a href="https://ide.bentoedge.com/?example=hmi-ambient-dune" target="_blank"><code>hmi-ambient-dune</code></a> แก้แถวกลาง <code>LINES[1]</code> เป็นประโยคของตัวเอง reTerminal ไม่มีลูกบิด จึงใช้แถวกลางเสมอ</div>
<div class="tile" style="background:#fff8e1;border-color:#ffe082"><b class="t">F ลองต่อเอง: เมนูภาษาไทย (Eva Kit)</b><a href="https://ide.bentoedge.com/?example=devii-s02-thai-menu&board=ifx.psoc_edge_e84.eval_epc2" target="_blank"><code>devii-s02-thai-menu</code></a> หน้าตั้งค่าเกมที่มีปุ่ม dropdown และ checkbox ในไฟล์มีช่อง "เติม:" 2 จุด ลองเติมให้ครบ แล้วดูว่าป้ายไทยบนจอขึ้นครบทุกชิ้นไหม</div>
</div>

---

## ความสามารถเพิ่มเติม (ไม่บังคับ) ทำเพิ่มถ้าเสร็จเร็ว (ต่อ)

<div class="tip"><b>ส่งลง reTerminal:</b> ทุกตัวอย่างในหน้านี้ส่งลงได้ด้วย <b>Program to Device</b> หลังจับคู่ในกิจกรรม 1 (ยกเว้น B, C และ F ที่ใช้ Eva Kit) ภาพจอบอร์ดและสิ่งที่ควรเห็นอยู่ในใบงาน</div>

<div class="shot"><img src="img/steps/s06/s06-p36-board-pos.webp" alt="จอร้านกาแฟ hmi-pos-scene-basic บน reTerminal ป้าย SIM" style="max-height:220px"></div>
<div class="credit">ตัวอย่างจอที่ส่งลง reTerminal ได้: hmi-pos-scene-basic ขึ้นป้าย SIM จับคู่ BENTO IDE ใน Scene มุมล่างซ้าย</div>

---

## สนามของฉัน (1/2): แก้คำใน HMI Studio

<div class="play">
<div>
<div class="shot"><img src="img/steps/s06/s06-st-my1.webp" alt="ภาพจอใน Studio คลิกป้ายหัวจอ เลข 1 ; แผงขวา ช่อง ข้อความ เลข 2 ; ปุ่ม Emulator ของ Studio เลข 3 ; บรรทัด HMI Studio edits start เลข 4 ; บรรทัด _BENTO_EDITS ที่มีคำที่แก้ เลข 5 ; แผง OUTLINE รายการ on_curtain_stop() เลข 6 ; โค้ดของฟังก์ชันที่ OUTLINE พาไป" style="max-height:540px"></div>
<div class="credit">ภาพใช้ hmi-machine-control-scene-mid บน reTerminal ให้ใช้แถว -basic ของกลุ่มเรา</div>
</div>
<div>
<div class="tip" style="margin-top:0">เปิดแถว <code>-basic</code> ของกลุ่มเราใน Studio แบบ "กิจกรรม 3 ขั้น 1" ก่อน หลังขั้น 3 กด <b>แทนที่ด้วย …</b> และ <b>×</b> ตามภาพ "กิจกรรม 3 ขั้น 3 (1/2)"</div>
<ol class="steps">
<li><span>ใน <b>BENTO IDE</b> บนจอกลางของ Studio คลิกป้ายหัวจอ</span></li>
<li><span>ใน <b>BENTO IDE</b> ช่อง <b>ข้อความ</b> พิมพ์คำของหน้างานเรา</span></li>
<li><span>ใน <b>BENTO IDE</b> แถบบนของ Studio กด <b>Emulator</b></span></li>
<li><span>ใน <b>BENTO IDE</b> แท็บ <b>Python</b> หาบรรทัด <code># &gt;&gt;&gt; HMI Studio: edits start</code></span></li>
<li><span>ใน <b>BENTO IDE</b> ดู <code>_BENTO_EDITS</code> ว่ามีคำที่แก้</span></li>
<li><span>ใน <b>BENTO IDE</b> แผง <b>OUTLINE</b> ด้านขวา กด <code>on_&lt;id ของภารกิจ&gt;()</code></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ฟังก์ชันของภารกิจอยู่นอกช่วงที่ Studio เขียน จึงไม่ถูกทับ</div>
<!-- emu-ok: แก้จอใน Studio แล้วลองบน Emulator -->
</div>
</div>

---

## สนามของฉัน (2/2): ต่อ Emulator กับ Scene แล้วเริ่มภารกิจ

<div class="play">
<div>
<div class="shot"><img src="img/steps/s06/s06-st-my2.webp" alt="แผง ต่อบอร์ด ของ BENTO Scene เลข 1 ; บรรทัดบนสุดของโค้ดใน BENTO IDE เลข 2 และ 3 (ภาพนี้ถ่ายตอนยังวาง 5 บรรทัด ตอนนี้ปล่อย SCENE_IP ว่างไว้) ; ปุ่ม Run on Emulator เลข 4 ; แท็บ ภารกิจ เลข 5 ปุ่ม เริ่ม เลข 6" style="max-height:540px"></div>
<div class="credit">ภาพ Scene และโค้ดเป็นระบบตัวอย่าง ของกลุ่มเราค่าต่างกันได้</div>
</div>
<div>
<div class="tip" style="margin-top:0">Scene กับ IDE อยู่เครื่องเดียวกัน (ใช้ Emulator): ไม่ต้องวาง 5 บรรทัด ไม่ต้องพิมพ์ <code>127.0.0.1</code> เอง<br>ยังไม่ได้จับคู่: TERMINAL ขึ้น <code>CONNACK refused rc=5</code></div>
<ol class="steps">
<li><span>ใน <b>BENTO Scene</b> เปิดระบบของกลุ่ม</span></li>
<li><span>Scene ต้องเปิดระบบตรงกับตัวอย่าง · ถ้าจับคู่ครั้งล่าสุดไม่ใช่ระบบนี้: ถ้า Scene แชร์ให้บอร์ดอยู่แล้ว ไม่ต้องเปลี่ยนการเชื่อมต่อ จับคู่ได้เลย ถ้ายังไม่แชร์ ให้ตั้งเป็น <b>เครื่องนี้เท่านั้น</b> ก่อน › กด <b>จับคู่ BENTO IDE</b> › ปล่อย <code>SCENE_IP</code> ว่าง (ขั้นเต็มอยู่ในคาบ 1 กิจกรรม 1)</span></li>
<li><span>ใน <b>BENTO IDE</b> ดูบรรทัด 1 ยังเป็น <code>SCENE_IP = ""</code> ไม่ต้องแก้</span></li>
<li><span>ใน <b>BENTO IDE</b> กด <b>Run on Emulator</b></span></li>
<li><span>ใน <b>BENTO Scene</b> กดแท็บ <b>ภารกิจ</b> อ่าน <b>ก่อนเริ่ม:</b></span></li>
<li><span>ใน <b>BENTO Scene</b> ที่ภารกิจของเรา กด <b>เริ่ม</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอ Emulator ขึ้น <b>LIVE</b> แล้ว Scene ตัดสินภารกิจ</div>
<!-- emu-ok: Scene mode-1 teaching -->
<div class="miss"><b>ถ้าไม่เห็นแบบนี้:</b> ยังขึ้น SIM: เบราว์เซอร์นี้ยังไม่ได้จับคู่ · ภารกิจโรงงานเริ่มไม่ได้: เปิดสวิตช์ 0 และ 1 ในแผงรีจิสเตอร์ PLC แท็บ <b>สวิตช์</b></div>
</div>
</div>

---

## สนามของฉัน: ผลภารกิจ และงานต่อยอด

<div class="shot"><img src="img/steps/s06/s06-p59-result.webp" alt="ที่ควรเห็น หน้าผลภารกิจ ผ่านครบทุกข้อ" style="max-height:180px"></div>
<div class="credit">ที่ควรเห็น: ผลภารกิจ โค้ชเฉลยบนจอ (ภาพจาก Scene 0.6.9 หน้าตารุ่นใหม่อาจต่างเล็กน้อย)</div>

<table style="font-size:.68em;width:100%">
<tbody>
<tr><td><b>ผสมจริง + จำลอง ขั้น A</b></td><td>หลังจอขึ้น <b>LIVE</b> เลือก 2 ค่าบนจอ ดูคอลัมน์ <b>ที่มา</b> ในแผงข้อความ MQTT แล้วเขียนว่าในงานจริงควรมาจากบอร์ดตัวไหน</td></tr>
<tr><td><b>โบรกเกอร์ห้องเรียน</b></td><td>ใช้ตามคาบ 5 (TLS พอร์ต <code>8886</code>) วันนี้จอ reTerminal ยังต่อผ่าน Scene ที่จับคู่ ไม่ต้องพิมพ์ broker</td></tr>
<tr><td><b>Design Thinking</b></td><td>ขั้น Define (ต่อ) ใน <code>dt-2-define_th.md</code>: เขียน 3 คำถามที่คนหน้างานอยากรู้จากจอภายใน 3 วินาที ข้างแต่ละข้อใส่วิดเจ็ตและค่าที่ต้องมาจาก Eva Kit (คาบ 7 ใช้ต่อ)</td></tr>
</tbody></table>

---

## ติดขัด? 5 อาการที่เจอบ่อย

| อาการ | ลองทำ |
|---|---|
| Emulator เป็น 800x480 | หน้า Welcome ยังเป็น Eva Kit ให้เลือก reTerminal แล้วเปิดตัวอย่างใหม่ |
| reTerminal ไม่รับ PIN | พิมพ์ที่ Settings › BENTO IDE ช่อง PIN from BENTO IDE ขอ PIN ใหม่ และอยู่วง Wi-Fi เดียวกัน |
| Studio บอกว่าบอร์ดไม่ตรง | เลือกบอร์ดใน IDE ให้ตรงกับ Studio ก่อนสร้างโค้ด |
| เหตุการณ์ไม่ทำงาน | ชิ้นต้องมีชื่อ กด Emulator ใน Studio ใหม่ และลูปต้องเรียก `ui.poll()` |
| ภาษาไทยถูกตัด หรือ ° เป็นกล่อง | ป้ายละราว 126 ไบต์ ย่อข้อความ และแยก °C เป็นป้ายของตัวเอง |

<div class="cols">
<div class="c40"><div class="shot"><img src="img/steps/s06/s06-p38-poll-dots.webp" alt="จอ tiny-tank จาก Emulator A ที่ปุ่ม เปิด/ปิดปั๊ม" style="max-height:150px"></div></div>
<div>

<div class="dots">

A `ui.poll()` → ถ้าลูปไม่เรียก แตะปุ่ม "เปิด/ปิดปั๊ม" แล้วเงียบ จอดูเหมือนค้าง

</div>

</div>
</div>

<div class="no">แก้ระหว่างบรรทัดเครื่องหมายแล้วหาย: ส่วนนั้น Studio ดูแล ย้ายไปแก้ใน Studio หรือนอกเครื่องหมาย</div>

---

## การบ้าน

<!-- nopic-ok: หน้าการบ้าน มีวิดีโอฝังอยู่ -->

<div class="hw">
<div>
<!-- video:nX-tG7l99jo -->
<iframe src="https://www.youtube.com/embed/nX-tG7l99jo" title="reTerminal | The Next Generation of Human Machine Interface with You" loading="lazy" frameborder="0" allowfullscreen></iframe>
<p><b>reTerminal | The Next Generation of Human Machine Interface with You</b> ช่อง Seeed Studio ราว 2 นาที<br><a href="https://www.youtube.com/watch?v=nX-tG7l99jo" target="_blank" rel="noopener">youtube.com/watch?v=nX-tG7l99jo</a></p>
<p><b>ดูแล้วตอบ:</b> ปุ่มจริงด้านล่างจอ reTerminal เหมาะกับคำสั่งแบบไหนมากกว่าการแตะจอ</p>
<!-- /video:nX-tG7l99jo -->
</div>
<div>
<!-- video:5GEvFF8pGlc -->
<iframe src="https://www.youtube.com/embed/5GEvFF8pGlc" title="What is High-Performance HMI?" loading="lazy" frameborder="0" allowfullscreen></iframe>
<p><b>What is High-Performance HMI?</b> ช่อง RealPars ราว 10 นาที<br><a href="https://www.youtube.com/watch?v=5GEvFF8pGlc" target="_blank" rel="noopener">youtube.com/watch?v=5GEvFF8pGlc</a></p>
<p><b>ดูแล้วตอบ:</b> ถ้าจอ reTerminal ของเรามีสีสดทุกปุ่ม คนหน้างานจะเห็นสัญญาณเตือนได้ช้าลงเพราะอะไร</p>
<!-- /video:5GEvFF8pGlc -->
</div>
<div>
<!-- video:HCrCrpF7mUo -->
<iframe src="https://www.youtube.com/embed/HCrCrpF7mUo" title="High-Performance HMI Design Basics" loading="lazy" frameborder="0" allowfullscreen></iframe>
<p><b>High-Performance HMI Design Basics</b> ช่อง RealPars ราว 8 นาที<br><a href="https://www.youtube.com/watch?v=HCrCrpF7mUo" target="_blank" rel="noopener">youtube.com/watch?v=HCrCrpF7mUo</a></p>
<p><b>ดูแล้วตอบ:</b> บนจอของเรา สิ่งไหนต้องเห็นเป็นอย่างแรกใน 3 วินาที และวางไว้ตรงไหน</p>
<!-- /video:HCrCrpF7mUo -->
</div>
</div>

---

## การบ้าน (ต่อ): คลิปประจำสัปดาห์

<!-- nopic-ok: หน้าการบ้าน การ์ดคลิปเป็นข้อความ -->

<!-- dense-ok: ชุดการ์ดคลิป 4 ใบ สร้างโดย tools/add_clips.py เป็นชุดเดียว แยกไม่ได้ -->
<!-- clip:begin -->
<div class="clip" style="font-size:.66em"><b>คลิปความรู้สัปดาห์ที่ 6:</b> โค้ชสุ่มให้ 1 หัวข้อจากการ์ด ยาวไม่เกิน 2:00 นาที แนะนำแนวตั้ง 9:16 ส่งที่ space.bentoedge.com ก่อนคาบ 7 ยกตัวอย่างจากหน้างานของตัวเอง ห้ามมีรหัส Wi-Fi รหัสผ่าน หรือข้อมูลส่วนตัวของคนอื่น <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/clips/README_th.md" target="_blank">อ่านกติกาเต็ม</a></div>

<div class="cards clipcards anim-in" style="font-size:.74em">
<div class="card" style="background:#124e78"><b>a1 LVGL: สร้างครั้งเดียว ส่งเฉพาะค่าที่เปลี่ยน</b>ทำไมสร้างวิดเจ็ตครั้งเดียวตอนเริ่ม แล้วในลูปส่งค่าใหม่เฉพาะตอนที่ค่าเปลี่ยน และถ้าสร้างใหม่ทุกรอบจอจะเป็นอย่างไร<span class="where">อ่านที่ สไลด์ "ลองเล่น: Python สั่ง LVGL วาด ถ้ามาถามช้า จอจะตอบช้า" และ <code>aiot-s04-01-first-widgets</code></span></div>
<div class="card" style="background:#6a1b9a"><b>a2 ui.poll() ทุกรอบ</b>การแตะจอไปรอในคิวของ LVGL อย่างไร ทำไมลืมเรียก ui.poll() แล้วจอดูเหมือนค้าง และทำไม Python มาถามช้า จอก็ตอบช้า<span class="where">อ่านที่ สไลด์ "ลองเล่น: Python สั่ง LVGL วาด ถ้ามาถามช้า จอจะตอบช้า" และ <code>tiny-tank</code></span></div>
<div class="card" style="background:#00695c"><b>a3 บรรทัดเครื่องหมายของ HMI Studio</b>ส่วนไหนใน main.py ที่ Studio เขียนใหม่ทุกครั้งที่กดปุ่ม Emulator ใน Studio ส่วนไหนเป็นของเรา และถ้าแก้ผิดฝั่งจะเกิดอะไร<span class="where">อ่านที่ สไลด์ "บรรทัดเครื่องหมาย: Studio ดูแลตรงไหน ของเราตรงไหน" และกิจกรรม 3 ในใบงาน</span></div>
<div class="card" style="background:#bf360c"><b>a4 จอที่อ่านออกใน 3 วินาที</b>เลือกวิดเจ็ตจากคำถามของคนที่ยืนดูอย่างไร และเลือกอธิบายมาตรฐาน Smart HMI 1 ถึง 2 ข้อว่าช่วยคนหน้างานตรงไหน<span class="where">อ่านที่ สไลด์ "ลองเล่น: เลือกวิดเจ็ตจากคำถามของคนที่ยืนดู แล้วหา HUD ในจอห้องเย็น" และ "มาตรฐาน Smart HMI 13 ข้อ"</span></div>
</div>

<!-- clip:end -->

---

## สรุปท้ายคาบ (5 นาที)

<div class="cols">
<div>

```
s06 | กิจกรรม _ | มั่นใจ _/5 | ติด: ___ | ต่อไป: ___
```

**กฎหนึ่งบรรทัดของวันนี้**

<ul class="anim-in">
<li>เลือกวิดเจ็ตจาก <b>คำถามของคนดู</b></li>
<li>สร้างครั้งเดียว สั่งเฉพาะ <b>ค่าที่เปลี่ยน</b></li>
<li>เรียก <b>ui.poll()</b> ทุกรอบ</li>
<li><b>สีเทา</b> คือปกติ สีเด่นเฉพาะของผิดปกติ</li>
<li>ระหว่างเครื่องหมาย <b>Studio ดูแล</b></li>
<li>ข้อมูลขาด จอบอก <b>ไม่รู้</b> ไม่ใช่ 0</li>
</ul>

</div>
<div class="c40">

<div class="coach">

**โค้ชสุ่มถาม 1 ข้อ**
1. ระหว่างบรรทัดเครื่องหมายใครดูแล
2. ทำไมสั่ง `.text()` เฉพาะตอนค่าเปลี่ยน
3. ป้าย SIM บอกอะไรกับคนหน้างาน

</div>

<div class="shot"><img src="img/steps/s06/s06-p41-sum-dots.webp" alt="จอบ้านพักผู้สูงอายุจาก Emulator A ที่ตัวเลขเรียกที่ยังเปิด B ที่ปุ่มรับทราบเตือน C ที่ป้าย SIM" style="max-height:150px"></div>

<div class="dots">

A `.text(s)` เฉพาะตอนค่าเปลี่ยน → เลขใหญ่ "เรียกที่ยังเปิด" ถูกสั่งใหม่เมื่อค่าเปลี่ยนเท่านั้น
B `ui.poll()` → ปุ่ม "รับทราบเตือน" ตอบการแตะ เพราะลูปถามทุกรอบ
C `SCENE_IP = ""` → ป้าย SIM ล่างซ้ายบอกว่ายังเป็นค่าจำลอง

</div>


</div>
</div>

---

<!-- _class: sec -->

# เจอกันคาบ 7

<div class="lead">คาบหน้า: reTerminal คุยกับ PLC ด้วย Modbus TCP และรับค่าจาก Eva Kit ทาง MQTT มาขึ้นจอที่เราแต่งวันนี้</div>

<!-- nopic-ok: หน้าปิดคาบ -->
<div class="goal">

**ก่อนคาบ 7** ทำหน้า "การบ้าน" (วิดีโอ และคลิป) เก็บ `s06_ret-<เลขโต๊ะ>.zip` เขียนคำถาม 3 ข้อใน `dt-2-define_th.md`

</div>
