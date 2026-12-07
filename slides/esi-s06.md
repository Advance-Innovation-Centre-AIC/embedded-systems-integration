---
marp: true
theme: default
paginate: true
transition: fade
header: "[หน้าหลักคอร์ส](../index.html#s06)"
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

![bg right:44% vertical contain](img/ex/hmi-elder-care-scene-basic.webp)
![bg contain](img/guide/hmi-industry-3level-reterminal.webp)

# คาบ 06 จอหน้างานบน reTerminal

## Smart HMI และ HMI Studio

> **ถามก่อนว่าใครดูจอ และดูแล้วจะตัดสินใจอะไร แล้วค่อยเลือกวิดเจ็ต**

Embedded Systems Integration · คาบ 6 / 15

---

## วันนี้เราจะได้อะไร

| ภาพ | วันนี้ทำอะไร | ใช้จริงที่ไหน |
|---|---|---|
| <img src="img/course/rt_board_hmi-ambient-dune.webp" alt="จอเนินทรายบน reTerminal" style="height:40px;filter:none"> | **ต่อ reTerminal กับ IDE** ด้วย PIN 6 หลัก แล้วส่งจอลงบอร์ด (กิจกรรม 1) | ช่างส่งโปรแกรมลงจอหน้างานทางเครือข่าย |
| <img src="img/ex/hmi-ambient-dune.webp" alt="จอบรรยากาศเนินทราย" style="height:40px;filter:none"> | **กิจกรรม 1 รันจอบรรยากาศ** แล้วแก้ประโยคของเรา · <code>hmi-ambient-dune</code> | จอล็อบบี้หรือร้านกาแฟ บอกเวลาและคำต้อนรับ |
| <img src="img/ex/hmi-industry-scene-basic.webp" alt="จอสายบรรจุขวด" style="height:40px;filter:none"> | **กิจกรรม 2 เลือกและรันจอหน้างาน** ของสายงานเรา · เช่น <code>hmi-industry-scene-basic</code> (ภารกิจ <code>air_low</code>) | ผู้คุมสายบรรจุขวดเห็นลมอัดตกก่อนเครื่องหยุด |
| <img src="img/course/s05-studio-overview.webp" alt="HMI Studio เปิดจอบ้านพักผู้สูงอายุ" style="height:40px;filter:none"> | **กิจกรรม 3 แต่งจอใน HMI Studio** ไม่ต้องพิมพ์ตำแหน่งเอง | ปรับคำและสีให้ตรงหน้างานจริง |
| <img src="img/course/s05-studio-widgets.webp" alt="HMI Studio เพิ่มปุ่ม btn_call และป้าย lbl_call" style="height:40px;filter:none"> | **กิจกรรม 4 เพิ่มปุ่มที่แตะแล้วป้ายเปลี่ยน** · <code>hmi-elder-care-scene-basic</code> (ภารกิจ <code>med_cabinet</code>) | ปุ่ม "แจ้งหัวหน้ากะ" บนจอบ้านพักผู้สูงอายุ |
| <img src="img/guide/hmi_check_fixed.webp" alt="รายงานตรวจ BENTO App ข้อ 1 ถึง 9 ผ่าน" style="height:40px;filter:none"> | **งานรวม ตรวจจอตามรายการ 13 ข้อ** | ตรวจจอก่อนส่งมอบให้ลูกค้า |

<div class="timeline">
<div style="flex:20;background:#546e7a"><b>0:00</b>คลิปเพื่อน<br>สุ่มถามสด</div>
<div style="flex:30;background:#00897b"><b>0:20</b>โค้ชสาธิต<br>ปูพื้น + ลองเล่น</div>
<div style="flex:60;background:#1e88e5"><b>0:50</b>กิจกรรม 1 → 2 → 3</div>
<div style="flex:10;background:#ff9f1c"><b>1:50</b>พัก</div>
<div style="flex:20;background:#8e24aa"><b>2:00</b>กิจกรรม 4<br>เหตุการณ์</div>
<div style="flex:25;background:#c62828"><b>2:20</b>งานรวม<br>13 ข้อ</div>
<div style="flex:15;background:#37474f"><b>2:45</b>DT<br>สรุปท้ายคาบ</div>
</div>

<div class="credit">ทำบน BENTO Emulator ได้ทุกขั้น · ขั้นส่งลง reTerminal ทำเองได้ ถ้าบอร์ดไม่พร้อมใช้ Emulator · ใบงาน sessions/s06-reterminal-hmi/README.md</div>

---

## เริ่มตรงไหนดี เลือกประตูที่ถนัด

<div class="trio anim-in">
<figure><img src="img/ex/hmi-ambient-dune.webp" alt="จอบรรยากาศเนินทราย"><figcaption style="font-size:.8em"><b>ลงมือก่อน</b> เปิด <a href="https://ide.bentoedge.com/?example=hmi-ambient-dune" target="_blank"><code>hmi-ambient-dune</code></a> แล้วกด <b>Run on Emulator</b> ได้เลย</figcaption></figure>
<figure><svg viewBox="0 0 400 240" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="background:#fff;border:1px solid #cfd8dc;border-radius:8px" role="img" aria-label="Python สั่ง LVGL วาด">
<rect x="14" y="40" width="150" height="160" rx="12" fill="#e3f2fd" stroke="#1e88e5" stroke-width="3"/>
<text x="89" y="80" font-size="20" font-weight="700" fill="#1565c0" text-anchor="middle">Python</text>
<text x="89" y="108" font-size="15" fill="#37474f" text-anchor="middle">สั่ง</text>
<rect x="236" y="40" width="150" height="160" rx="12" fill="#e0f2f1" stroke="#00897b" stroke-width="3"/>
<text x="311" y="80" font-size="20" font-weight="700" fill="#00695c" text-anchor="middle">LVGL</text>
<text x="311" y="108" font-size="15" fill="#37474f" text-anchor="middle">วาดและจำ</text>
<path d="M166 100 H232" stroke="#1e88e5" stroke-width="4"/><path d="M222 92 l12 8 l-12 8z" fill="#1e88e5"/>
<path d="M234 160 H168" stroke="#00897b" stroke-width="4"/><path d="M178 152 l-12 8 l12 8z" fill="#00897b"/>
<text x="200" y="146" font-size="13" fill="#00695c" text-anchor="middle">poll()</text>
</svg><figcaption style="font-size:.8em"><b>อ่านหลักก่อน</b> อ่านหน้า "Python สั่ง LVGL วาด" หน้าเดียว แล้วค่อยเริ่มกิจกรรม 1</figcaption></figure>
<figure><img src="img/ex/hmi-industry-scene-basic.webp" alt="จอสายบรรจุขวด ตัวเลข 131 ตัวใหญ่"><figcaption style="font-size:.8em"><b>ดูตัวอย่างก่อน</b> ดูจอนี้ แล้วบอกตัวเองว่ามันตอบคำถามอะไรให้คนหน้างาน</figcaption></figure>
</div>

<div class="tip">ก่อนส่งงาน ชี้ให้เพื่อนดูได้ว่า 3 บรรทัดสำคัญทำอะไร (สร้างวิดเจ็ต · สั่งเมื่อค่าเปลี่ยน · <code>ui.poll()</code>)</div>

<div class="no">ติดแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย</div>

---

## ทำไมต้องสนใจ: จอที่ขึ้น 0 ตอนข้อมูลหาย

<div class="fig">
<svg viewBox="0 0 1100 330" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:360px" role="img" aria-label="สายข้อมูลขาด จอหนึ่งขึ้น 0 เปอร์เซ็นต์เหมือนค่าจริง อีกจอบอกว่าขาดการติดต่อและค่าล่าสุดเมื่อไร">
<rect x="20" y="115" width="180" height="96" rx="14" fill="#e3f2fd" stroke="#1e88e5" stroke-width="4"/>
<text x="110" y="156" font-size="21" font-weight="700" fill="#1565c0" text-anchor="middle">หัววัดระดับน้ำ</text>
<text x="110" y="184" font-size="15" fill="#37474f" text-anchor="middle">ส่งทุก 2 วินาที</text>
<g fill="none" stroke="#90a4ae" stroke-width="4"><path d="M200 163 H300 C340 163 340 85 380 85 H420"/><path d="M200 163 H300 C340 163 340 240 380 240 H420"/></g>
<g opacity="1"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="1;1;0;0" keyTimes="0;0.4;0.41;1"/>
<g><animateMotion dur="1.3s" repeatCount="indefinite" path="M200 163 H300 C340 163 340 85 380 85 H420"/><circle r="8" fill="#1e88e5"/></g>
<g><animateMotion dur="1.3s" repeatCount="indefinite" path="M200 163 H300 C340 163 340 240 380 240 H420"/><circle r="8" fill="#1e88e5"/></g>
</g>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.4;0.41;1"/>
<rect x="232" y="138" width="40" height="50" fill="#fff"/><path d="M236 145 l30 36 M266 145 l-30 36" stroke="#c62828" stroke-width="6"/>
<text x="252" y="222" font-size="17" font-weight="700" fill="#c62828" text-anchor="middle">สายขาด</text>
</g>
<rect x="420" y="20" width="330" height="130" rx="14" fill="#1b232c" stroke="#455a64" stroke-width="3"/>
<text x="440" y="50" font-size="16" fill="#b0bec5">ระดับน้ำ ถัง T-1</text>
<g><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="1;1;0;0" keyTimes="0;0.4;0.41;1"/><text x="585" y="118" font-size="56" font-weight="700" fill="#fff" text-anchor="middle">62 %</text></g>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.4;0.41;1"/><text x="585" y="118" font-size="56" font-weight="700" fill="#fff" text-anchor="middle">0 %</text></g>
<rect x="420" y="175" width="330" height="130" rx="14" fill="#1b232c" stroke="#455a64" stroke-width="3"/>
<text x="440" y="205" font-size="16" fill="#b0bec5">ระดับน้ำ ถัง T-1</text>
<g><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="1;1;0;0" keyTimes="0;0.4;0.41;1"/><text x="585" y="273" font-size="56" font-weight="700" fill="#fff" text-anchor="middle">62 %</text></g>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.4;0.41;1"/>
<text x="520" y="273" font-size="56" font-weight="700" fill="#607d8b" text-anchor="middle">--</text>
<rect x="590" y="226" width="140" height="34" rx="8" fill="#ef6c00"/><text x="660" y="250" font-size="18" font-weight="700" fill="#fff" text-anchor="middle">LOST</text>
<text x="660" y="286" font-size="15" fill="#ffcc80" text-anchor="middle">ล่าสุด 10:48</text>
</g>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.47;0.48;1"/>
<text x="780" y="78" font-size="22" font-weight="700" fill="#c62828">ผิด: ดูเหมือนค่าจริง</text>
<text x="780" y="108" font-size="17" fill="#37474f">คนเชื่อว่าถังว่าง แล้วตัดสินใจผิด</text>
</g>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.55;0.56;1"/>
<text x="780" y="233" font-size="22" font-weight="700" fill="#2e7d32">ถูก: บอกว่าไม่รู้</text>
<text x="780" y="263" font-size="17" fill="#37474f">และบอกว่าค่าล่าสุดมาเมื่อไร</text>
</g>
</svg>
</div>

<div class="think">คนหน้างานเหลือบดูจอ 2–3 วินาทีแล้วตัดสินใจเลย ในหน้างานที่เราไปสัมภาษณ์มา เขาเหลือบดูอะไรบ่อยที่สุด</div>

<div class="credit">ตรวจจอตามมาตรฐาน Smart HMI 13 ข้อ · คู่มือ BENTO Scene และ Smart HMI ตอนที่ 21</div>

---

## reTerminal อยู่ตรงไหนในระบบของเรา

<div class="cols">
<div class="c55">
<div class="fig">
<svg viewBox="0 0 620 380" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:380px" role="img" aria-label="สี่อุปกรณ์ของคอร์ส วันนี้ใช้ reTerminal เป็นจอหน้างาน">
<g fill="none" stroke="#cfd8dc" stroke-width="4" stroke-dasharray="8 7"><path d="M310 190 L120 70"/><path d="M310 190 L500 70"/><path d="M310 190 L120 320"/><path d="M310 190 L500 320"/></g>
<g opacity=".45" text-anchor="middle">
<rect x="20" y="30" width="200" height="80" rx="14" fill="#ede7f6" stroke="#5e35b1" stroke-width="3"/><text x="120" y="66" font-size="19" font-weight="700" fill="#4527a0">BENTO Scene</text><text x="120" y="92" font-size="15" fill="#37474f">หน้างานจำลอง · คาบ 9</text>
<rect x="400" y="30" width="200" height="80" rx="14" fill="#e3f2fd" stroke="#1e88e5" stroke-width="3"/><text x="500" y="66" font-size="19" font-weight="700" fill="#1565c0">Eva Kit</text><text x="500" y="92" font-size="15" fill="#37474f">ภาคสนาม · คาบ 7</text>
<rect x="20" y="280" width="200" height="80" rx="14" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/><text x="120" y="316" font-size="19" font-weight="700" fill="#e65100">Mobile App</text><text x="120" y="342" font-size="15" fill="#37474f">ผู้จัดการ · คาบ 12</text>
<rect x="400" y="280" width="200" height="80" rx="14" fill="#eceff1" stroke="#78909c" stroke-width="3"/><text x="500" y="316" font-size="19" font-weight="700" fill="#455a64">PLC</text><text x="500" y="342" font-size="15" fill="#37474f">Modbus TCP · คาบ 7</text>
</g>
<g><animate attributeName="opacity" dur="2.4s" repeatCount="indefinite" values="1;.55;1"/><rect x="190" y="125" width="240" height="130" rx="18" fill="none" stroke="#4db6ac" stroke-width="10"/></g>
<rect x="190" y="125" width="240" height="130" rx="18" fill="#e0f2f1" stroke="#00897b" stroke-width="4"/>
<rect x="215" y="148" width="190" height="60" rx="6" fill="#1b232c"/><text x="310" y="186" font-size="20" font-weight="700" fill="#80cbc4" text-anchor="middle">853 x 480</text>
<text x="310" y="238" font-size="21" font-weight="700" fill="#00695c" text-anchor="middle">reTerminal · วันนี้</text>
</svg>
</div>
</div>
<div>
<div class="shot"><img src="img/guide/ide_export_ide_th_21_rt_panel_running_a.webp" alt="จอ reTerminal จริง แอปรันอยู่ ขึ้น BENTO IDE connected และ SIM not wired"></div>
<div class="credit">จอ reTerminal จริง: ต่อ BENTO IDE แล้ว ขึ้น SIM จนกว่าจะต่อสาย · คู่มือ BENTO Scene</div>
<ul style="font-size:.74em">
<li>จอ 5 นิ้ว ใช้งานเป็น <b>853x480</b></li>
<li>ต่อ IDE ด้วย <b>PIN 6 หลัก</b> ผ่าน Wi-Fi ไม่ใช่สาย USB</li>
<li>MQTT ธรรมดา (เฟิร์มแวร์ 2.3.3 ขึ้นไปต่อ TLS กับ Scene ที่จับคู่แล้ว) · มี Modbus TCP</li>
</ul>
</div>
</div>

---

<!-- video:nX-tG7l99jo -->
## ดูวิดีโอ: reTerminal | The Next Generation of Human Machine Interface with You

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/nX-tG7l99jo" title="reTerminal | The Next Generation of Human Machine Interface with You" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>reTerminal | The Next Generation of Human Machine Interface with You</b><br>ช่อง Seeed Studio · ราว 2 นาที<br><a href="https://www.youtube.com/watch?v=nX-tG7l99jo" target="_blank" rel="noopener">youtube.com/watch?v=nX-tG7l99jo</a></p>
<p><b>ดูอะไร:</b> ดูตัวเครื่องจริง ปุ่ม จอ และพอร์ตรอบตัว ก่อนเราเริ่มเขียนจอ</p>
<p><b>ดูแล้วตอบ:</b> ปุ่มจริงด้านล่างจอ reTerminal เหมาะกับคำสั่งแบบไหนมากกว่าการแตะจอ</p>
</div>
</div>

---

<!-- /video:nX-tG7l99jo -->

<!-- _class: sec -->

<div class="when">0:20 – 0:50 · โค้ชสาธิต + ลองเล่น</div>

# ปูพื้นก่อนลงมือ: สี่ภาพที่ต้องมีในหัว

<div class="anim-in">
<table class="prep" style="width:100%;table-layout:fixed;border-collapse:collapse;font-size:.66em;line-height:1.3;color:#fff">
<thead><tr><th style="width:17%">ภาพ</th><th style="width:27%">โค้ชทำ (1 นาที)</th><th style="width:29%">ผู้เรียนลอง (3 นาที)</th><th style="width:27%">ได้อะไร</th></tr></thead>
<tbody>
<tr><td><b>1 โต๊ะช่างสามโซน</b></td><td>ชี้ภาพสามโซน เขียน · ลอง · ติดตั้ง ถามห้องว่า "ที่รันบนโน้ตบุ๊กแล้ว จะเป็นโค้ดเดียวกับที่ลงบอร์ดไหม"</td><td>เปิด <code>tiny-tank</code> กด Run on Emulator อ่านข้อความใน TERMINAL แล้วกด Stop</td><td>ลองโค้ดบนโน้ตบุ๊กได้ก่อนแตะบอร์ด แล้วส่งโค้ดเดิมลง reTerminal ได้เลย</td></tr>
<tr><td><b>2 Python สั่ง LVGL วาด</b></td><td>ชี้ภาพสองลอจิก (Python สั่ง · LVGL วาด) ถามห้องว่า "ถ้าลืมเรียก <code>ui.poll()</code> แตะจอแล้วจะเป็นอย่างไร"</td><td>แตะปุ่มเปิด/ปิดปั๊มใน <code>tiny-tank</code> แก้ <code>sleep_ms(50)</code> เป็น <code>3000</code> แล้วแตะอีกครั้ง ดูจอตอบช้า</td><td>รู้ว่าจอที่ "ค้าง" มักเกิดจากโปรแกรมหลับนานหรือลืม <code>ui.poll()</code> ก่อนไปโทษบอร์ด</td></tr>
<tr><td><b>3 เลือกวิดเจ็ตจากคำถาม</b></td><td>ชี้คำถามของคนยืนดู 6 ข้อ แล้วถามว่า "ถ้าเขาถามว่าค่านี้ยังสดไหม จะวางอะไรบนจอ"</td><td>เปิด <code>hmi-industry-scene-basic</code> รัน มองจอ 3 วินาที หันหน้าหนี แล้วตอบว่ากี่ขวดต่อนาที ปกติไหม ค่าจริงหรือจำลอง</td><td>เลือกวิดเจ็ตตามสิ่งที่คนดูอยากรู้ และทดสอบได้ว่าจอของเราอ่านรู้เรื่องใน 3 วินาที</td></tr>
<tr><td><b>4 HUD ในเกม = HMI หน้างาน</b></td><td>วางจอเกมคู่กับจอ reTerminal ถามห้องว่า "ตัวเลขสำคัญอยู่มุมไหนทั้งสองจอ"</td><td>เปิด <code>hmi-logistics-scene-basic</code> รัน ดู 30 วินาที จดว่าตัวเลขไหนอยู่ที่เดิมตลอด และหาแถบล่าง</td><td>วางตัวเลขสำคัญไว้ที่เดิมทุกจอ คนหน้างานเงยหน้ามาก็หาเจอ ไม่ต้องไล่อ่าน</td></tr>
</tbody></table>
<p style="font-size:.8em;margin-top:.5em">รวมราว 16 นาที · วิดีโอ High-Performance HMI Design Basics ดูเป็นการบ้าน</p>
</div>

---

## โต๊ะช่างสามโซน: เขียน ลอง และติดตั้ง ด้วยโค้ดชุดเดียว

<div class="fig">
<svg viewBox="0 0 1100 360" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:370px" role="img" aria-label="โค้ดชุดเดียวกันจากตัวแก้โค้ด ไปรันใน Emulator และส่งลง reTerminal ด้วย PIN">
<defs><g id="s05-doc"><rect x="-20" y="-24" width="40" height="48" rx="4" fill="#fff" stroke="#124e78" stroke-width="3"/><path d="M-11 -10 h22 M-11 0 h22 M-11 10 h14" stroke="#124e78" stroke-width="3"/></g></defs>
<text x="20" y="34" font-size="20" font-weight="700" fill="#124e78">① เขียน · ตัวแก้โค้ด</text>
<rect x="20" y="50" width="320" height="250" rx="12" fill="#0d1117" stroke="#30363d" stroke-width="3"/>
<g font-family="monospace" font-size="16"><text x="40" y="90" fill="#8b949e">main.py</text><text x="40" y="130" fill="#79c0ff">SCENE_IP = ""</text><text x="40" y="160" fill="#79c0ff">CLIENT = "bento-care-07"</text><text x="40" y="200" fill="#ff7b72">while True:</text><text x="60" y="230" fill="#e6edf3">ui.poll()</text><text x="60" y="260" fill="#e6edf3">time.sleep_ms(50)</text></g>
<g fill="none" stroke-width="4"><path d="M342 120 C 460 120 470 95 600 95" stroke="#1e88e5"/><path d="M342 240 C 460 240 470 270 600 270" stroke="#00897b"/></g>
<g font-size="16" font-weight="700" paint-order="stroke" stroke="#fff" stroke-width="6"><text x="380" y="92" fill="#1565c0">Run on Emulator · Ctrl+Enter</text><text x="370" y="300" fill="#00695c">Program to Device · PIN 6 หลัก</text></g>
<text x="600" y="34" font-size="20" font-weight="700" fill="#1565c0">② ลอง · BENTO Emulator</text>
<rect x="600" y="48" width="260" height="140" rx="10" fill="#1b232c" stroke="#1e88e5" stroke-width="4"/>
<text x="730" y="180" font-size="13" fill="#90a4ae" text-anchor="middle">1280x720 บนโน้ตบุ๊ก</text>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.3;0.31;0.96;1"/>
<path d="M650 140 a40 40 0 1 1 70 0" fill="none" stroke="#4fc3f7" stroke-width="8"/><text x="685" y="128" font-size="17" font-weight="700" fill="#fff" text-anchor="middle">38 %</text><rect x="760" y="62" width="58" height="26" rx="5" fill="#ffb020"/><text x="789" y="81" font-size="15" font-weight="700" fill="#1b232c" text-anchor="middle">SIM</text></g>
<text x="600" y="214" font-size="20" font-weight="700" fill="#00695c">③ ติดตั้ง · reTerminal</text>
<rect x="600" y="228" width="260" height="124" rx="14" fill="#cfd8dc" stroke="#78909c" stroke-width="3"/>
<g fill="#90a4ae"><rect x="625" y="222" width="22" height="8" rx="2"/><rect x="655" y="222" width="22" height="8" rx="2"/><rect x="685" y="222" width="22" height="8" rx="2"/><rect x="715" y="222" width="22" height="8" rx="2"/></g>
<rect x="616" y="242" width="228" height="96" rx="6" fill="#1b232c"/>
<g><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="1;1;0;0;1" keyTimes="0;0.76;0.77;0.96;1"/><text x="730" y="298" font-size="18" font-weight="700" fill="#80cbc4" text-anchor="middle">BENTO</text></g>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.76;0.77;0.96;1"/>
<path d="M660 326 a34 34 0 1 1 60 0" fill="none" stroke="#4fc3f7" stroke-width="7"/><text x="690" y="316" font-size="15" font-weight="700" fill="#fff" text-anchor="middle">38 %</text><rect x="770" y="252" width="54" height="24" rx="5" fill="#ffb020"/><text x="797" y="270" font-size="14" font-weight="700" fill="#1b232c" text-anchor="middle">SIM</text></g>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.38;0.39;0.96;1"/>
<rect x="890" y="200" width="190" height="66" rx="10" fill="#fff" stroke="#124e78" stroke-width="3"/><text x="985" y="226" font-size="14" fill="#546e7a" text-anchor="middle">IDE ให้ PIN</text><text x="985" y="254" font-size="24" font-weight="700" font-family="monospace" fill="#124e78" text-anchor="middle">••• •••</text></g>
<g opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.8;0.81;0.96;1"/>
<rect x="890" y="282" width="190" height="44" rx="10" fill="#e8f5e9" stroke="#2e7d32" stroke-width="3"/><text x="985" y="310" font-size="17" font-weight="700" fill="#2e7d32" text-anchor="middle">ส่งสำเร็จ 100%</text></g>
<g opacity="0"><use href="#s05-doc"/><animateMotion dur="8s" repeatCount="indefinite" path="M342 120 C 460 120 470 95 600 95" keyPoints="0;0;1;1" keyTimes="0;0.06;0.3;1" calcMode="linear"/><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.05;0.06;0.3;0.31;1"/></g>
<g opacity="0"><use href="#s05-doc"/><animateMotion dur="8s" repeatCount="indefinite" path="M342 240 C 460 240 470 270 600 270" keyPoints="0;0;1;1" keyTimes="0;0.5;0.76;1" calcMode="linear"/><animate attributeName="opacity" dur="8s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.49;0.5;0.76;0.77;1"/></g>
</svg>
</div>

สิ่งที่รันใน Emulator คือสิ่งที่จะลงบอร์ดเมื่อกด Program to Device · reTerminal กับโน้ตบุ๊กต้องอยู่ <b>Wi-Fi วงเดียวกัน</b>

<div class="credit">คู่มือ BENTO Scene พื้นฐานที่ 7 ปุ่มของ BENTO IDE ที่ต้องรู้</div>

---

## ลองเล่น: รอบเดียวครบสามโซน (ยังไม่ต้องมีบอร์ด)

<div class="play">
<div>
<div class="shot"><img src="img/guide/ide_own_ed30_ide_toolbar_th.webp" alt="แถบเครื่องมือของ BENTO IDE: Program to Device, Save Project, Examples, BENTO Emulator, BENTO HMI Studio"></div>
<div class="credit">ภาพจาก BENTO IDE · คู่มือ BENTO Scene พื้นฐานที่ 7</div>
</div>
<div>
<ol class="steps">
<li><span>เปิด <a href="https://ide.bentoedge.com/?example=tiny-tank" target="_blank"><code>tiny-tank</code></a> จากลิงก์ แล้วกด <b>Open in Python</b> (ถ้าค้นไม่เจอ ให้เปิดด้วยลิงก์)<br><small>ครั้งแรกที่เปิด IDE จะมีหน้า EULA ให้กดยอมรับก่อน รอ 2-7 วินาทีให้ตัวอย่างโหลด</small></span></li>
<li><span>กด <b>Run on Emulator</b> ที่หัวตัวแก้ไข <b>MICROPYTHON</b></span></li>
<li><span>อ่านข้อความใน <b>TERMINAL</b> ด้านล่าง</span></li>
<li><span>กด <b>■ Stop</b> ในแผง <b>BENTO EMULATOR</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> Emulator ขึ้นป้าย <b>SIM</b> และ Terminal ขึ้น "ตั้งค่า SCENE_IP ก่อน / Set SCENE_IP first" ถูกแล้ว เพราะวันนี้ยังไม่ต่อ Scene</div>
<div class="tip">ตอนต่อ reTerminal จริง ให้คลิกการ์ด <b>BENTO RPi (reTerminal)</b> ที่ Welcome ก่อนเปิดตัวอย่างของเรา แล้ว IDE จะซ่อนปุ่ม Flash Firmware ให้ เพราะ reTerminal อัปเดตจาก Settings ของตัวเอง</div>
</div>
</div>

---

## Python สั่ง LVGL วาด: สองลอจิกตัดสินใจในบอร์ดเดียว

<div class="fig">
<svg viewBox="0 0 1100 380" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:380px" role="img" aria-label="Python ส่งคำสั่งอัปเดตเฉพาะค่าที่เปลี่ยนไปให้ LVGL ส่วนการแตะจอเข้าคิว รอให้ Python เรียก ui.poll">
<rect x="20" y="30" width="420" height="320" rx="16" fill="#e3f2fd" stroke="#1e88e5" stroke-width="4"/>
<text x="40" y="66" font-size="21" font-weight="700" fill="#1565c0">ลอจิกตัดสินใจ 1 · Python ของเรา (สั่ง)</text>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;1;1;0;0" keyTimes="0;0.01;0.26;0.27;1"/><rect x="36" y="146" width="390" height="40" rx="6" fill="#bbdefb"/></g>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.68;0.69;0.88;0.89;1"/><rect x="36" y="222" width="390" height="40" rx="6" fill="#bbdefb"/></g>
<g font-family="monospace" font-size="17" fill="#0d47a1"><text x="48" y="114">w = ui.Label(...)</text><text x="48" y="172">if v != old: w.text(v)</text><text x="48" y="248">for e in ui.poll():</text></g>
<g font-size="15" fill="#37474f"><text x="48" y="136">① สร้างครั้งเดียวตอนเริ่ม</text><text x="48" y="206">② ส่งเฉพาะค่าที่เปลี่ยนจริง</text><text x="48" y="282">③ ถามทุกรอบ ไม่มี callback</text></g>
<rect x="660" y="30" width="420" height="320" rx="16" fill="#e0f2f1" stroke="#00897b" stroke-width="4"/>
<text x="680" y="66" font-size="21" font-weight="700" fill="#00695c">ลอจิกตัดสินใจ 2 · LVGL (วาดและจำ)</text>
<rect x="690" y="86" width="360" height="150" rx="10" fill="#1b232c"/>
<text x="712" y="118" font-size="15" fill="#90a4ae">อุณหภูมิห้อง</text>
<g><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="1;1;0;0" keyTimes="0;0.26;0.27;1"/><text x="712" y="176" font-size="44" font-weight="700" fill="#fff">30.9 C</text></g>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1" keyTimes="0;0.26;0.27;1"/><text x="712" y="176" font-size="44" font-weight="700" fill="#fff">31.2 C</text></g>
<rect x="912" y="168" width="118" height="50" rx="10" fill="#1e88e5"/><text x="971" y="200" font-size="19" font-weight="700" fill="#fff" text-anchor="middle">ปั๊ม</text>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.4;0.41;0.5;0.51;1"/><circle cx="975" cy="194" r="22" fill="none" stroke="#ffd54f" stroke-width="6"/></g>
<text x="690" y="270" font-size="15" fill="#37474f">คิวเหตุการณ์ (16 ช่อง)</text>
<g fill="#fff" stroke="#80cbc4" stroke-width="2"><rect x="690" y="282" width="52" height="34" rx="5"/><rect x="748" y="282" width="52" height="34" rx="5"/><rect x="806" y="282" width="52" height="34" rx="5"/><rect x="864" y="282" width="52" height="34" rx="5"/><rect x="922" y="282" width="52" height="34" rx="5"/><rect x="980" y="282" width="52" height="34" rx="5"/></g>
<path d="M442 120 H656" stroke="#1e88e5" stroke-width="4"/><path d="M644 112 l14 8 l-14 8z" fill="#1e88e5"/>
<path d="M656 300 H446" stroke="#00897b" stroke-width="4"/><path d="M458 292 l-14 8 l14 8z" fill="#00897b"/>
<g font-size="16" font-weight="700"><text x="549" y="106" fill="#1565c0" text-anchor="middle">คำสั่ง: สร้าง · อัปเดต</text><text x="549" y="334" fill="#00695c" text-anchor="middle">เหตุการณ์: รอ Python มาถาม</text></g>
<g opacity="0"><animateMotion dur="9s" repeatCount="indefinite" path="M442 120 H656" keyPoints="0;0;1;1" keyTimes="0;0.04;0.26;1" calcMode="linear"/><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.03;0.04;0.26;0.27;1"/><rect x="-36" y="-16" width="72" height="32" rx="6" fill="#1e88e5"/><text y="6" font-size="16" font-weight="700" fill="#fff" text-anchor="middle">31.2</text></g>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.46;0.47;0.7;0.71;1"/><rect x="692" y="284" width="48" height="30" rx="5" fill="#ffd54f"/><text x="716" y="304" font-size="12" font-weight="700" fill="#37474f" text-anchor="middle">แตะ</text></g>
<g opacity="0"><animateMotion dur="9s" repeatCount="indefinite" path="M690 300 H450" keyPoints="0;0;1;1" keyTimes="0;0.7;0.88;1" calcMode="linear"/><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.69;0.7;0.88;0.89;1"/><rect x="0" y="-15" width="48" height="30" rx="5" fill="#ffd54f"/><text x="24" y="5" font-size="12" font-weight="700" fill="#37474f" text-anchor="middle">แตะ</text></g>
</svg>
</div>

LVGL คือส่วนที่วาดจอในบอร์ด เราสร้างวิดเจ็ตครั้งเดียว ส่งไปเฉพาะค่าที่เปลี่ยน และเรียก <code>ui.poll()</code> ทุกรอบ ถ้าลืมเรียก แตะแล้วจะเงียบ จอดูเหมือนค้าง

---

## ลองเล่น: ถ้า Python มาถามช้า จอจะตอบช้า

<div class="play">
<div>
<div class="shot"><img src="img/ex/tiny-tank.webp" alt="จอถัง T-1 กับปั๊ม P-1 วงโค้งระดับน้ำ ปุ่มเปิดปิดปั๊ม ป้าย SIM"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=tiny-tank" target="_blank">tiny-tank</a> ภาพจากการรันใน Emulator</div>
</div>
<div>
<ol class="steps">
<li><span>ต่อจากหน้าที่แล้ว <a href="https://ide.bentoedge.com/?example=tiny-tank" target="_blank"><code>tiny-tank</code></a> ยังเปิดอยู่ กด <b>Run on Emulator</b></span></li>
<li><span>แตะปุ่ม <b>เปิด/ปิดปั๊ม</b> บนจอ Emulator ดูไฟปั๊มกับคำ "ปั๊ม P-1: เดิน"</span></li>
<li><span>บรรทัดสุดท้ายของโปรแกรม แก้ <code>time.sleep_ms(50)</code> เป็น <code>3000</code></span></li>
<li><span>กด <b>Run on Emulator</b> อีกครั้ง แล้วแตะ <b>เปิด/ปิดปั๊ม</b> อีกครั้ง</span></li>
<li><span>แก้ <code>3000</code> กลับเป็น <code>50</code></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> รอบแรกจอตอบทันที บรรทัดล่างขึ้น "จำลองอยู่ ไม่ได้ส่งจริง" · พอหลับ 3 วินาที การแตะต้องรอในคิวจนกว่า <code>ui.poll()</code> รอบถัดไป</div>
</div>
</div>

---

## เลือกวิดเจ็ตจากคำถามของคนที่ยืนดู ไม่ใช่จากความสวย

<div class="trio anim-in" style="grid-template-columns:repeat(3,1fr);gap:18px;font-size:1.08em;margin-top:.6em">
<div class="quest"><b>ตอนนี้เท่าไร?</b><br><span style="font-size:2em;font-weight:700;color:#124e78">131</span> ขวด/นาที<br><code>ui.Label</code> ตัวใหญ่ · ใส่หน่วยเสมอ</div>
<div class="quest"><b>อยู่ในช่วงปลอดภัยไหม?</b><br><svg viewBox="0 0 200 60" style="height:70px;width:auto;margin:.2em 0"><rect x="5" y="22" width="190" height="16" rx="8" fill="#cfd8dc"/><rect x="5" y="22" width="120" height="16" rx="8" fill="#546e7a"/><path d="M160 12 V48" stroke="#c62828" stroke-width="4"/></svg><br><code>ui.Bar</code> <code>ui.Arc</code> + เส้นเกณฑ์</div>
<div class="quest"><b>เปิดอยู่หรือปิด?</b><br><svg viewBox="0 0 200 60" style="height:70px;width:auto;margin:.2em 0"><circle cx="30" cy="30" r="20" fill="#2e7d32"/><text x="64" y="38" font-size="24" font-weight="700" fill="#2e7d32">เดิน</text></svg><br><code>ui.Led</code> + คำ · อย่าใช้สีอย่างเดียว</div>
<div class="quest"><b>แนวโน้มเป็นอย่างไร?</b><br><svg viewBox="0 0 200 60" style="height:70px;width:auto;margin:.2em 0"><polyline points="5,50 35,44 65,46 95,34 125,30 155,18 195,12" fill="none" stroke="#1e88e5" stroke-width="4"/></svg><br><code>ui.Chart</code> · สเกลแคบพอเห็นการขยับ</div>
<div class="quest"><b>ต้องทำอะไร?</b><br><svg viewBox="0 0 200 60" style="height:70px;width:auto;margin:.2em 0"><rect x="5" y="8" width="190" height="44" rx="10" fill="#1e88e5"/><text x="100" y="38" font-size="20" font-weight="700" fill="#fff" text-anchor="middle">รับทราบเตือน</text></svg><br><code>ui.Button</code> + ยืนยัน</div>
<div class="quest"><b>ค่านี้ยังสดไหม?</b><br><svg viewBox="0 0 200 60" style="height:70px;width:auto;margin:.2em 0"><rect x="5" y="14" width="56" height="32" rx="6" fill="#ffb020"/><text x="33" y="37" font-size="17" font-weight="700" fill="#1b232c" text-anchor="middle">SIM</text><rect x="70" y="14" width="60" height="32" rx="6" fill="#3ddc84"/><text x="100" y="37" font-size="17" font-weight="700" fill="#1b232c" text-anchor="middle">LIVE</text><rect x="139" y="14" width="56" height="32" rx="6" fill="#ef6c00"/><text x="167" y="37" font-size="16" font-weight="700" fill="#fff" text-anchor="middle">LOST</text></svg><br>ข้อมูลขาด บอกว่าไม่รู้</div>
</div>

<div class="credit">สีตามแนว ISA-101</div>

---

## ลองเล่น: อ่านจอโรงงานใน 3 วินาที

<div class="play">
<div>
<div class="shot"><img src="img/ex/hmi-industry-scene-basic.webp" alt="จอสายบรรจุขวด PET L-1 ความเร็วสาย 131 ขวดต่อนาที ป้าย SIM NO BROKER"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=hmi-industry-scene-basic" target="_blank">hmi-industry-scene-basic</a></div>
</div>
<div>
<ol class="steps">
<li><span>ที่หน้าต่าง <b>Welcome</b> เลือกการ์ด <b>BENTO RPi (reTerminal)</b> (ถ้าเลือกไว้แล้ว ข้ามได้)</span></li>
<li><span>เปิดลิงก์ <a href="https://ide.bentoedge.com/?example=hmi-industry-scene-basic" target="_blank"><code>hmi-industry-scene-basic</code></a> แล้วกด <b>Open in Python</b></span></li>
<li><span>กด <b>Run on Emulator</b> ที่หัวตัวแก้ไข</span></li>
<li><span>มองจอ 3 วินาที แล้วหันหน้าหนี</span></li>
<li><span>ตอบ: ตอนนี้ผลิตกี่ขวดต่อนาที · ปกติไหม · ค่าจริงหรือจำลอง</span></li>
<li><span>หันกลับมา ชี้วิดเจ็ตที่ตอบแต่ละข้อ</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ตัวเลขใหญ่สุดคือความเร็วสาย (ภาพนี้ 131 จากเป้า 133) · แถบใต้ตัวเลขบอกว่าใกล้เป้า · ป้าย <b>SIM</b> มุมล่างซ้ายบอกว่ายังเป็นค่าจำลอง</div>
</div>
</div>

---

## HUD ในเกมก็คือ HMI หน้างาน ตอบ "ตอนนี้เป็นอย่างไร" ในครึ่งวินาที

<div class="duo anim-in">
<figure><svg viewBox="0 0 560 315" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="background:#101820;border-radius:8px;max-height:300px" role="img" aria-label="หน้าจอเกม คะแนนซ้ายบน ชีวิตขวาบน ข่าวใหญ่กลางจอ">
<text x="18" y="36" font-size="22" font-weight="700" fill="#fff">Score 1250</text>
<g fill="#4fc3f7"><path d="M470 18 l12 22 h-24z"/><path d="M500 18 l12 22 h-24z"/><path d="M530 18 l12 22 h-24z"/></g>
<text x="280" y="36" font-size="20" font-weight="700" fill="#ffd54f" text-anchor="middle">0:42</text>
<g><animate attributeName="opacity" dur="4s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.4;0.45;0.9;1"/><text x="280" y="170" font-size="44" font-weight="700" fill="#ff5252" text-anchor="middle">GAME OVER</text></g>
<g fill="#66bb6a"><circle cx="120" cy="250" r="10"/><circle cx="380" cy="120" r="10"/><circle cx="460" cy="230" r="10"/></g>
<rect x="240" y="270" width="80" height="20" rx="6" fill="#ffb74d"/>
</svg><figcaption><b>เกม</b> คะแนนมุมเดิม · ชีวิตมุมเดิม · ข่าวใหญ่กลางจอ</figcaption></figure>
<figure><img src="img/guide/hmi-industry-3level-reterminal.webp" alt="จอ reTerminal สายการผลิต ภาพรวมโรงงาน OEE 70.5 ตัวใหญ่ขวาบน"><figcaption><b>หน้างาน</b> OEE (ประสิทธิภาพรวมของเครื่องจักร) ตัวใหญ่มุมเดิม · ปกติสีเรียบ · ผิดปกติค่อยมีสีเด่น</figcaption></figure>
</div>

<div class="tip">กฎเดียวกัน: ตัวเลขสำคัญอยู่ที่เดิมเสมอ · อัปเดตเฉพาะตอนค่าเปลี่ยน · สีแดงมีความหมายเดียว</div>

<div class="credit">ภาพขวาเป็นจอ reTerminal</div>

---

## ลองเล่น: หา HUD ในจอห้องเย็น

<div class="play">
<div>
<div class="shot"><img src="img/ex/hmi-logistics-scene-basic.webp" alt="จอห้องเย็นบางนา-ตราด อุณหภูมิ -23.0 ตัวใหญ่ขวาบน"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=hmi-logistics-scene-basic" target="_blank">hmi-logistics-scene-basic</a></div>
</div>
<div>
<ol class="steps">
<li><span>เปิดลิงก์ <a href="https://ide.bentoedge.com/?example=hmi-logistics-scene-basic" target="_blank"><code>hmi-logistics-scene-basic</code></a> แล้วกด <b>Open in Python</b> (Welcome ยังเป็น <b>BENTO RPi (reTerminal)</b>)</span></li>
<li><span>กด <b>Run on Emulator</b> ที่หัวตัวแก้ไข</span></li>
<li><span>ดู 30 วินาที จดว่าตัวเลขไหน <b>อยู่ที่เดิม</b> ตลอด</span></li>
<li><span>หาแถบล่าง: ป้าย SIM และตัวนับ OK · WARN · ALARM</span></li>
<li><span>เทียบกับ HUD ในเกม: อะไรคือ "คะแนน" อะไรคือ "ชีวิต"</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> อุณหภูมิห้องเย็นตัวใหญ่มุมขวาบนไม่ย้ายที่ · ค่าปกติใช้สีหม่น · ป้ายสถานะอยู่แถบล่างทุกจอในแถว Smart HMI</div>
</div>
</div>

---

<!-- _class: sec -->

<div class="when">0:50 – 1:50 · ลงมือ กิจกรรม 1 → 3</div>

# กิจกรรมของวันนี้

<div class="lead">ทำคนเดียวได้ทุกกิจกรรมบน BENTO Emulator · ขั้นส่งลง reTerminal ของกิจกรรม 1 และ 2 ทำเอง ส่วนงานที่แต่งใน Studio โค้ชสาธิต · ติดเกิน 5 นาที ใช้คำใบ้ทีละขั้นก่อน แล้วค่อยเรียกโค้ช</div>

<div class="flow"><b>กิจกรรม 1<br>รันจอบรรยากาศ</b><i>→</i><b>กิจกรรม 2<br>เลือกจอสายงาน</b><i>→</i><b>กิจกรรม 3<br>แต่งใน Studio</b><i>→</i><b>กิจกรรม 4<br>เพิ่มปุ่ม + .zip</b><i>→</i><b>งานรวม<br>ตรวจ 13 ข้อ</b></div>

<div class="budget"><span>บอร์ด <b>reTerminal</b> (เลือกที่ Welcome)</span><span>ชื่อ <b>ret-&lt;เลขโต๊ะ&gt;</b></span><span><b>SCENE_IP = ""</b> วันนี้ขึ้น SIM</span><span><b>CLIENT</b> ≤ 23 ตัว</span></div>

<div class="chal"><b>ท้าทาย:</b> จอของใครให้เพื่อนตอบ "ตอนนี้ปกติไหม" ถูกภายใน 3 วินาที โดยไม่ต้องอธิบายเลย?</div>

---

## กิจกรรม 1 (1/3) รันจอบรรยากาศ และแก้ประโยคของเรา

<div class="play">
<div>
<div class="shot"><img src="img/ex/hmi-ambient-dune.webp" alt="จอเนินทรายเต็มจอ timer 10:48 ประโยคไทย เงาโค้งของเนินทรายยามบ่าย"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=hmi-ambient-dune" target="_blank">hmi-ambient-dune</a> · ใช้จริง: จอล็อบบี้หรือร้านกาแฟ บอกเวลาและคำต้อนรับ</div>
</div>
<div>
<p><b>เปิด</b> ลิงก์ <a href="https://ide.bentoedge.com/?example=hmi-ambient-dune" target="_blank"><code>hmi-ambient-dune</code></a> แล้วกด <b>Open in Python</b> (ถ้า IDE ให้เลือกบอร์ด กด <b>›</b> แล้วคลิกการ์ด <b>BENTO RPi (reTerminal)</b>) · ภาพอื่น: <code>sky-stars</code> <code>nature-lake</code> <code>city-night</code> <code>season-spring</code></p>
<ol class="steps">
<li><span>กด <b>Run on Emulator</b> ที่หัวตัวแก้ไข ดูภาพเต็มจอ</span></li>
<li><span>หาทูเพิล <code>LINES</code> ใต้ <code>MONTHS</code> ตอนต้นไฟล์ แก้แถวกลาง <code>LINES[1]</code> เป็นประโยคของตัวเอง (ทั้งไทยและอังกฤษ)</span></li>
<li><span>กด <b>Run on Emulator</b> อีกครั้ง</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอ Emulator เป็นภาพเต็มจอ มีนาฬิกา และประโยคที่แก้ขึ้นทั้งไทยและอังกฤษ</div>
<div class="tip">ขั้นส่งลง reTerminal อยู่สองหน้าถัดไป · ถ้าบอร์ดไม่พร้อม ผลของจออยู่ที่ Emulator ในขั้น 3</div>
</div>
</div>

---

## กิจกรรม 1 (2/3) ต่อ reTerminal กับ BENTO IDE ด้วย PIN 6 หลัก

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
<div class="credit">ภาพจาก BENTO IDE และจอ reTerminal · ซ่อน PIN และชื่ออุปกรณ์แล้ว · อย่าให้เห็น PIN ในคลิปประจำสัปดาห์</div>
</div>
<div>
<ol class="steps">
<li><span>ต่อ reTerminal เข้า Wi-Fi วงเดียวกับโน้ตบุ๊ก (<b>Settings › Wi-Fi</b>) ดูว่า <code>hmi-ambient-dune</code> เปิดอยู่ในแท็บ <b>Python</b></span></li>
<li><span>กด <b>Program to Device</b> IDE ขึ้นการ์ด <b>Program your BENTO RPi</b> พร้อม PIN 6 หลัก หมดอายุใน 2 นาที (ภาพ A)</span></li>
<li><span>ที่ reTerminal เปิด <b>Settings › BENTO IDE</b> พิมพ์ PIN 6 หลักจากการ์ดลงช่อง <b>PIN from BENTO IDE</b> (ภาพ B)</span></li>
<li><span>reTerminal ถาม <b>Enter your BENTO PIN</b> (ภาพ C) ใส่ BENTO PIN ของเจ้าของเครื่อง โค้ชเป็นผู้แจ้ง ไม่จดลงใบงานหรือคลิป</span></li>
<li><span>กลับมาที่ IDE การ์ด <b>Is this your board?</b> ขึ้น กด <b>Yes</b> (ภาพ D)</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> การ์ด <b>Is this your board?</b> ขึ้นใน IDE หลังใส่ BENTO PIN ที่ reTerminal</div>
<div class="tip">PIN หมดอายุ ให้กด <b>Program to Device</b> ใหม่เพื่อขอ PIN ใหม่ · จับคู่ครั้งเดียวต่อคาบ กิจกรรมถัดไปส่งลงบอร์ดได้เลย · บอร์ดไม่พร้อม: กลับไปดูผลที่ Emulator (หน้า 1/3)</div>
</div>
</div>

---

## กิจกรรม 1 (3/3) ส่ง hmi-ambient-dune ลง reTerminal และดูจอบอร์ด

<div class="play">
<div>
<div class="shot"><img src="img/course/rt_board_hmi-ambient-dune.webp" alt="จอ reTerminal เนินทราย นาฬิกา ประโยค ลมทะเลทรายพัดเงียบงัน และป้าย SIM" style="max-height:330px"></div>
<div class="credit">ภาพจากจอ reTerminal จริง · <a href="https://ide.bentoedge.com/?example=hmi-ambient-dune" target="_blank">hmi-ambient-dune</a> · ภาพนี้ส่งไฟล์ที่ยังไม่แก้ประโยค</div>
</div>
<div>
<ol class="steps">
<li><span>หลังกด <b>Yes</b> ดูช่อง <b>TERMINAL</b> ของ IDE ถ้าโปรแกรมยังไม่ขึ้นบอร์ด กด <b>Program to Device</b> อีกครั้ง</span></li>
<li><span>มองจอ reTerminal จนเห็นภาพเนินทราย</span></li>
<li><span>ถ้าแก้ <code>LINES[1]</code> ไว้แล้ว ดูว่าประโยคกลางบนจอเป็นประโยคของเราหรือยัง</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> IDE ขึ้น <b>Upload Successful</b> บอร์ดรันโปรแกรม · TERMINAL ขึ้นบรรทัด <code>Checking the pictures on the board...</code> · จอ reTerminal ขึ้นภาพเนินทราย นาฬิกา ประโยคกลาง และป้าย <b>SIM</b> ด้านบน (ภาพ)</div>
<div class="tip">reTerminal ไม่มีลูกบิด จอจึงใช้ประโยคแถวกลาง <code>LINES[1]</code> เสมอ · บอร์ดไม่พร้อม: ใช้จอ Emulator ในขั้น 3 ของหน้า 1/3</div>
</div>
</div>

---

## หัวใจของโค้ด กิจกรรม 1: ประโยคมาจากไหน และทำไมสั่งเฉพาะตอนเปลี่ยน

<div class="cols">
<div>

```python
# hmi-ambient-dune
LINES = (("เงาโค้งของเนินทรายยามบ่าย", "The curve of a dune at noon"),
         ("ลมทะเลทรายพัดเงียบงัน", "A quiet desert wind"),
         ("ทรายอุ่นใต้ฟ้ากว้าง", "Warm sand under a wide sky"))
...
n = knob()               # ① ไม่มีลูกบิด = None
m = 1 if n is None else min(2, int(n) * 3 // 101)
if m != mood:            # ② เปลี่ยนเมื่อไรค่อยสั่ง
    mood = m
    put(th, "text", LINES[m][0])
    put(en, "text", LINES[m][1])
```

```python
SEEN = {}
def put(w, how, v):      # ③ สั่งจอเฉพาะเมื่อค่าเปลี่ยน
    if SEEN.get((id(w), how)) != v:
        SEEN[(id(w), how)] = v
        getattr(w, how)(v)
```

</div>
<div class="c40">
<div class="shot"><img src="img/ex/hmi-ambient-dune.webp" alt="ประโยคไทยและอังกฤษบนจอเนินทราย" style="max-height:200px"></div>
<div class="anim-in">
<p>① reTerminal ไม่มีลูกบิด จึงได้แถวกลาง <code>LINES[1]</code> เสมอ</p>
<p>② ค่าไม่เปลี่ยน ไม่ต้องรบกวน LVGL</p>
<p>③ ถ้าลบ <code>if</code> ทิ้ง จอยังถูก แต่บอร์ดทำงานหนักเปล่า ๆ</p>
</div>
</div>
</div>

---

## กิจกรรม 2 เลือกแถว Smart HMI ตามสายงานของเรา

<div class="trio" style="grid-template-columns:repeat(3,1fr);gap:10px 14px">
<figure><img src="img/ex/hmi-industry-scene-basic.webp" alt="จอสายบรรจุขวด" style="max-height:180px"><figcaption><b>โรงงาน</b> <a href="https://ide.bentoedge.com/?example=hmi-industry-scene-basic" target="_blank"><code>hmi-industry-scene-basic</code></a> → <code>air_low</code> · <a href="https://ide.bentoedge.com/?example=hmi-machine-control-scene-basic" target="_blank"><code>hmi-machine-control-scene-basic</code></a></figcaption></figure>
<figure><img src="img/ex/hmi-water-supply-scene-basic.webp" alt="จอโรงผลิตน้ำประปา" style="max-height:180px"><figcaption><b>ฟาร์ม / น้ำ</b> <a href="https://ide.bentoedge.com/?example=hmi-water-supply-scene-basic" target="_blank"><code>hmi-water-supply-scene-basic</code></a> · <a href="https://ide.bentoedge.com/?example=hmi-farm-scene-basic" target="_blank"><code>hmi-farm-scene-basic</code></a> (reTerminal เท่านั้น)</figcaption></figure>
<figure><img src="img/ex/hmi-elder-care-scene-basic.webp" alt="จอบ้านพักผู้สูงอายุ" style="max-height:180px"><figcaption><b>ผู้สูงอายุ / สุขภาพ</b> <a href="https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic" target="_blank"><code>hmi-elder-care-scene-basic</code></a> → <code>med_cabinet</code></figcaption></figure>
<figure><img src="img/ex/hmi-building-scene-basic.webp" alt="จออาคารสำนักงาน" style="max-height:180px"><figcaption><b>อาคาร / พลังงาน / เมือง</b> <a href="https://ide.bentoedge.com/?example=hmi-building-scene-basic" target="_blank"><code>hmi-building-scene-basic</code></a> → <code>server_room_hot</code> · <a href="https://ide.bentoedge.com/?example=hmi-energy-scene-basic" target="_blank"><code>hmi-energy-scene-basic</code></a> → <code>overvoltage</code> · <a href="https://ide.bentoedge.com/?example=hmi-city-ops-scene-basic" target="_blank"><code>hmi-city-ops-scene-basic</code></a> → <code>ambulance_route</code></figcaption></figure>
<figure><img src="img/ex/hmi-pos-scene-basic.webp" alt="จอร้านกาแฟ" style="max-height:180px"><figcaption><b>คีออสก์ / คลัง / ปลอดภัย</b> <a href="https://ide.bentoedge.com/?example=hmi-pos-scene-basic" target="_blank"><code>hmi-pos-scene-basic</code></a> → <code>fridge_door</code> · <a href="https://ide.bentoedge.com/?example=hmi-logistics-scene-basic" target="_blank"><code>hmi-logistics-scene-basic</code></a> → <code>man_trap</code> · <a href="https://ide.bentoedge.com/?example=hmi-security-scene-basic" target="_blank"><code>hmi-security-scene-basic</code></a> → <code>supervisory</code></figcaption></figure>
<div class="tip" style="font-size:.9em;align-self:center">ทุกแถวมีเลย์เอาต์ reTerminal 853x480 · เลือกแถวที่ใกล้หน้างานที่เราไปสัมภาษณ์มาที่สุด · ลูกศร → คือภารกิจ BENTO Scene ของแถว ใช้คาบ 9 · แถวฟาร์มบน Eva Kit ถูกซ่อน</div>
</div>

<div class="credit">ภาพจาก BENTO Emulator · ชั้น Smart HMI ใน Example Explorer</div>

---

## กิจกรรม 2 เลือกและรันจอหน้างานของสายงานเรา

<div class="play">
<div>
<div class="shot"><img src="img/ex/hmi-elder-care-scene-basic.webp" alt="จอบ้านพักผู้สูงอายุ 20 เตียง เรียกที่ยังเปิด 0 ป้าย SIM Set SCENE_IP first"></div>
<div class="credit">ภาพจาก BENTO Emulator · <a href="https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic" target="_blank">hmi-elder-care-scene-basic</a> (ภารกิจ <code>med_cabinet</code>) · ใช้จริง: เจ้าหน้าที่เหลือบดูจอแล้วรู้ใน 3 วินาทีว่ามีเรียกค้างไหม</div>
<div class="duo">
<figure><img src="img/course/rt_board_hmi-industry-scene-basic.webp" alt="จอ reTerminal สายบรรจุขวด ความเร็วสาย ป้าย SIM" style="max-height:105px"><figcaption style="font-size:.55em">จอ reTerminal แถวโรงงาน</figcaption></figure>
<figure><img src="img/course/rt_board_hmi-pos-scene-basic.webp" alt="จอ reTerminal ร้านกาแฟ รอนานสุด ป้าย SIM" style="max-height:105px"><figcaption style="font-size:.55em">จอ reTerminal แถวร้านกาแฟ</figcaption></figure>
</div>
</div>
<div>
<p><b>ก่อนเริ่ม</b> เลือกแถวจากหน้าที่แล้ว เปิดลิงก์ของแถวนั้น</p>
<ol class="steps">
<li><span>กด <b>Open in Python</b></span></li>
<li><span>บรรทัดแรก <code>SCENE_IP = ""</code> ปล่อยว่างไว้ ไม่ต้องแก้ (วันนี้ยังไม่ต่อ Scene)</span></li>
<li><span>แก้ <code>CLIENT</code> ให้ลงท้ายเลขโต๊ะ ยาวไม่เกิน 23 ตัว เช่น <code>"bento-care-07"</code></span></li>
<li><span>กด <b>Run on Emulator</b> ดูจอ</span></li>
<li><span>กด <b>Program to Device</b> ส่งแถวนี้ลง reTerminal (จับคู่ไว้แล้วในกิจกรรม 1) แล้วมองจอบอร์ด</span></li>
<li><span>จดในสมุด: ใครยืนดูจอ · จอตอบ 3 คำถามอะไร · วิดเจ็ตไหนตอบข้อไหน</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอ Emulator ขึ้นป้าย <b>SIM สีเหลือง</b> · บอร์ด: IDE ขึ้น <b>Upload Successful</b> จอ reTerminal ขึ้นจอของแถวนั้นพร้อมป้าย <b>SIM Set SCENE_IP first</b> (ภาพซ้าย) · <b>ผ่านเมื่อ</b> ชี้บนจอได้ว่าวิดเจ็ตไหนตอบคำถามไหน</div>
<div class="tip">บอร์ดไม่พร้อม: ดูป้าย SIM บน Emulator แทน</div>
</div>
</div>

<div class="tip">① ขึ้น SIM ถูกแล้วสำหรับวันนี้ อย่าเดา IP ใส่เอง ② <code>CLIENT</code> อยู่ใต้หัวข้อ <code># ===== ตั้งค่า =====</code> ③ ดูหน้า "เลือกวิดเจ็ตจากคำถาม"</div>

---

## หัวใจของโค้ด กิจกรรม 2: หัวโปรแกรม 5 บรรทัด และกริดที่ย่อขยายตามจอ

<div class="cols">
<div>

```python
SCENE_IP = ""   # ว่าง = SIM ไม่ต่อใคร
BROKER = SCENE_IP
BROKER_PORT = 1884
PLC_HOST = SCENE_IP
PLC_PORT = 5020
PREFIX = "elder/"
BROKER_USER = ""   # ว่าง = ต่อ Scene แบบเดิม ไม่ล็อกอิน
BROKER_PASS = ""   # ใส่เมื่อต่อ broker.bentoedge.com เท่านั้น
...                 # ใต้ # ===== ตั้งค่า =====
CLIENT = "bento-care-07"   # ≤ 23 ตัว ห้ามซ้ำในห้อง
```

```python
W, H = 792, 398              # กริดออกแบบ
if hasattr(ui, "width"):
    W, H = ui.width(), ui.height()
def sx(v): return v * W // 792
def sy(v): return v * H // 398
```

</div>
<div class="c40">
<div class="shot"><img src="img/guide/ide_export_ide_th_21_rt_panel_running_a.webp" alt="จอ reTerminal จริง ขึ้นจำลอง ยังไม่ต่อสาย SIM not wired" style="max-height:170px"></div>
<div class="credit">จอ reTerminal จริงตอน SCENE_IP ว่าง</div>
<div class="anim-in">
<p><b>SIM</b> ใช้ค่าจำลอง และลองต่อใหม่ทุก 10 วินาที · ค่าจริงมาคาบ 9</p>
<p><b>ห้ามเดา IP</b> IP ที่ไม่มีเครื่องอยู่ทำบอร์ดค้างนาน</p>
<p>เขียนบนกริด 792x398 ครั้งเดียว ได้ทั้ง Eva Kit <b>800x480</b> และ reTerminal <b>853x480</b></p>
</div>
</div>
</div>

---

## ขีดจำกัดที่ต้องรู้ก่อนวาด

<div class="fig">
<svg viewBox="0 0 1100 380" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:380px" role="img" aria-label="จอ 853x480 พร้อมป้ายบอกขีดจำกัด: มุมซ้ายบนห้ามวางปุ่ม วิดเจ็ตไม่เกิน 64 ชิ้น ภาษาไทย 20 พิกเซลขึ้นไป ป้ายละ 126 ไบต์ องศาแยกป้าย">
<rect x="40" y="30" width="600" height="338" rx="14" fill="#1b232c" stroke="#455a64" stroke-width="4"/>
<g><animate attributeName="opacity" dur="2s" repeatCount="indefinite" values="1;.35;1"/><rect x="44" y="34" width="120" height="70" fill="#c62828" opacity=".55"/></g>
<text x="104" y="76" font-size="15" font-weight="700" fill="#fff" text-anchor="middle">แถบระบบ</text>
<text x="200" y="140" font-size="20" fill="#b0bec5">ระดับน้ำ ถัง T-1</text>
<text x="200" y="230" font-size="76" font-weight="700" fill="#fff">62</text><text x="290" y="230" font-size="30" fill="#b0bec5">%</text>
<text x="420" y="160" font-size="40" font-weight="700" fill="#fff">25.3</text><text x="532" y="140" font-size="22" fill="#b0bec5">°C</text>
<rect x="200" y="280" width="260" height="52" rx="10" fill="#1e88e5"/><text x="330" y="314" font-size="20" font-weight="700" fill="#fff" text-anchor="middle">รับทราบเตือน</text>
<text x="340" y="362" font-size="14" fill="#78909c" text-anchor="middle">853 x 480</text>
<g font-size="17" fill="#37474f">
<path d="M166 68 H680" stroke="#c62828" stroke-width="2" stroke-dasharray="5 4"/><text x="690" y="74" font-weight="700" fill="#c62828">มุมซ้ายบน: บอร์ดใช้เปิดแถบระบบ ห้ามวางปุ่ม</text>
<path d="M562 140 H680" stroke="#ef6c00" stroke-width="2" stroke-dasharray="5 4"/><text x="690" y="146" font-weight="700" fill="#e65100">ป้ายไทยแสดง ° ไม่ได้ · แยก °C เป็นป้ายเอง</text>
<path d="M420 134 L560 206 H680" fill="none" stroke="#1565c0" stroke-width="2" stroke-dasharray="5 4"/><text x="690" y="212" font-weight="700" fill="#1565c0">ไทยใช้ 20 px ขึ้นไป (20 24 28)</text>
<text x="690" y="262">ป้ายละ ≈ 126 ไบต์ · ไทยตัวละ 3 ไบต์</text>
<text x="690" y="300">วิดเจ็ตไม่เกิน <tspan font-weight="700">64 ชิ้น</tspan> ต่อจอ</text>
<text x="690" y="338">ข้อความ MQTT ถึง Scene ≤ 255 ไบต์</text>
</g>
</svg>
</div>

อ่านป้ายทางขวาให้ครบก่อนวางวิดเจ็ตชิ้นแรก แล้วเช็กจอของเรากับทุกข้อ

<div class="credit">ข้อความเตือนของ HMI Studio และคอมเมนต์ในแถว Smart HMI ของ Example Explorer</div>

---

<!-- _class: sec -->

<div class="when">กิจกรรม 3 (ในช่วง 0:50 – 1:50) และกิจกรรม 4 (2:00 – 2:20)</div>

# BENTO HMI Studio (Beta): คลิกจัดจอแทนพิมพ์ตำแหน่ง

<div class="lead">Studio เขียนโค้ดส่วนหน้าจอให้ ส่วนรับส่งข้อมูลยังเป็นโค้ดของเรา</div>

<div class="flow"><b>Open in<br>HMI Studio</b><i>→</i><b>แท็บ<br>ออกแบบ</b><i>→</i><b>สีหลัก<br>ของแอป</b><i>→</i><b>Emulator<br>ใน Studio</b><i>→</i><b>Program<br>to Device</b></div>

---

## ใน HMI Studio มีอะไร

<div class="cols">
<div class="c60">
<div class="shot"><img src="img/course/s05-studio-overview.webp" alt="HMI Studio เปิดแถว hmi-elder-care-scene-basic บนบอร์ด BENTO RPi (reTerminal): แถบซ้าย วิดเจ็ต ชั้น ภาพจอทางซ้าย ช่อง BENTO Flow ตรงกลาง และแผงขวาแท็บ ออกแบบ กับ เหตุการณ์" style="max-height:400px"></div>
<div class="credit">ภาพจาก BENTO IDE · HMI Studio ตอนเปิดแถว hmi-elder-care-scene-basic บนบอร์ด BENTO RPi (reTerminal) ในเบราว์เซอร์ที่เพิ่งเปิดครั้งแรก: ภาพจอ (ซ้าย) BENTO Flow (กลาง) แผงคุณสมบัติ (ขวา)</div>
</div>
<div>
<ul class="anim-in" style="font-size:.8em">
<li><b>213 แม่แบบ</b> · <b>86</b> มีเลย์เอาต์ reTerminal 853x480</li>
<li><b>34 ชนิดวิดเจ็ต</b> วางซ้อนเป็นชั้นได้ ชั้นบนสุดทับชั้นล่าง</li>
<li>แผงขวาสองแท็บ: <b>ออกแบบ</b> (ข้อความ ตำแหน่งและขนาด สี) และ <b>เหตุการณ์</b></li>
<li><b>สีหลักของแอป</b> เลือกจากชุดสีที่บอร์ดแสดงได้ตรง</li>
<li><b>เหตุการณ์</b> แบบไม่เขียนโค้ด: เมื่อแตะ → ให้ป้ายแสดงข้อความ</li>
<li><b>Emulator</b> (แถบบนของ Studio) เขียน <code>main.py</code> ลงตัวแก้ไขของ IDE แล้วรันบน Emulator</li>
</ul>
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
CLIENT = "bento-care-07"      # ของเรา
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
<div class="shot"><img src="img/course/s05-studio-markers.webp" alt="ตัวแก้ไขของ BENTO IDE หลังปิด Studio บรรทัด 7 คือ # >>> HMI Studio: edits start และ Emulator รันจอบ้านพักผู้สูงอายุที่แก้หัวจอแล้ว" style="max-height:250px"></div>
<div class="credit">ภาพจาก BENTO IDE · hmi-elder-care-scene-basic หลังกด Emulator ใน Studio แล้วปิด Studio: บรรทัด 7 คือ <code>edits start</code> และ Emulator รันหัวจอที่แก้</div>
<div class="think">ค่าที่โปรแกรมเปลี่ยนเองตอนรัน (เวลา ค่าเซนเซอร์ สถานะ) แก้ใน Studio ไม่ได้ ต้องแก้ในโค้ดนอกเครื่องหมาย</div>
</div>
</div>

---

## กิจกรรม 3 (1/3): เปิดแถวเดิมใน HMI Studio

<div class="play">
<div>
<div class="shot"><img src="img/course/s05-studio-open.webp" alt="หน้าต่างตัวอย่าง hmi-elder-care-scene-basic กรอบ 1 ปุ่ม Open in HMI Studio กรอบ 2 ปุ่มปิดของกล่อง ยินดีต้อนรับกลับ กรอบ 3 ชื่อบอร์ด BENTO RPi (reTerminal) บนแถบบนของ Studio" style="max-height:420px"></div>
<div class="credit">ภาพจาก BENTO IDE · เปิดลิงก์แถวเดิมหลังทำกิจกรรม 2 · เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<ol class="steps">
<li><span>เปิดลิงก์แถวเดียวกับกิจกรรม 2 หน้าต่างตัวอย่างขึ้น<br>กด <b>Open in HMI Studio</b></span></li>
<li><span>กล่อง <b>ยินดีต้อนรับกลับ</b> ขึ้นมุมขวาบน (กล่องนี้บังปุ่มบนแถบของ Studio)<br>กด <b>×</b> ปิด (อย่ากด เริ่มใหม่)</span></li>
<li><span>ชื่อบอร์ดบนแถบบนของ Studio ต้องเป็น <b>BENTO RPi (reTerminal)</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ด้านล่างขึ้น "เปิด … แล้ว" และภาพจอทางซ้ายเป็นแถวที่เลือก</div>
<div class="tip">ปุ่ม Open in HMI Studio ขึ้นเฉพาะตัวอย่างที่มีแม่แบบใน Studio · Studio บอกว่าบอร์ดไม่ตรง: เลือกบอร์ดใน IDE ให้ตรงก่อน</div>
</div>
</div>

---

## กิจกรรม 3 (2/3): แต่งจอในแท็บ ออกแบบ

<div class="play">
<div>
<div class="shot"><img src="img/course/s05-studio-design.webp" alt="HMI Studio คลิกป้ายหัวจอแล้ว กรอบ 1 ป้ายบนภาพจอและแท็บ ออกแบบ กรอบ 2 ช่อง ข้อความ กรอบ 3 ช่อง x y ในหัวข้อ ตำแหน่งและขนาด" style="max-height:300px"></div>
<div class="shot"><img src="img/course/s05-studio-accent.webp" alt="กด Esc แล้วแผงขวาขึ้น หน้าจอ กรอบ 4 ช่อง สีหลักของแอป และชุดสี สีหลัก" style="max-height:170px"></div>
<div class="credit">ภาพจาก BENTO IDE · HMI Studio แถว hmi-elder-care-scene-basic บน BENTO RPi (reTerminal) · เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<ol class="steps">
<li><span>คลิกป้ายหัวจอบนภาพจอ แผงขวาเปิดแท็บ <b>ออกแบบ</b></span></li>
<li><span>หัวข้อ <b>เนื้อหา</b> แก้ข้อความในช่อง <b>ข้อความ</b></span></li>
<li><span>หัวข้อ <b>ตำแหน่งและขนาด</b> แก้ <b>x</b> หรือ <b>y</b> (ชิ้นของแม่แบบมีแค่สองช่องนี้)</span></li>
<li><span>กด <b>Esc</b> (ไม่เลือกชิ้นไหน) แผงขวาขึ้นหัวข้อ <b>หน้าจอ</b><br>กดช่อง <b>สีหลักของแอป</b><br>เลือก 1 สีจากชุด <b>สีหลัก</b></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> ภาพจอเปลี่ยนตามทันที</div>
<div class="tip">ช่องที่ขึ้น <b>โปรแกรมกำหนด</b> คือค่าที่โปรแกรมเปลี่ยนเองตอนรัน แก้ใน Studio ไม่ได้</div>
</div>
</div>

---

## กิจกรรม 3 (3/3): ให้ Studio เขียนโค้ดลงตัวแก้ไข

<div class="play">
<div>
<div class="shot"><img src="img/course/s05-studio-code.webp" alt="กรอบ 1 ปุ่ม Emulator ของ Studio กรอบ 2 ปุ่ม แทนที่ด้วย ในหน้าต่าง ตัวแก้ไขมีโค้ดอยู่แล้ว กรอบ 3 ปุ่มปิด Studio และบรรทัด 7 # >>> HMI Studio: edits start กรอบ 4 ปุ่ม Program to Device" style="max-height:440px"></div>
<div class="credit">ภาพจาก BENTO IDE · สามภาพเรียงตามลำดับที่เห็น · เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<ol class="steps">
<li><span>กด <b>Emulator</b> ที่แถบบนของ Studio</span></li>
<li><span>หน้าต่าง <b>ตัวแก้ไขมีโค้ดอยู่แล้ว</b> กด <b>แทนที่ด้วย …</b> (เก็บโค้ดเดิมไว้ในประวัติ)</span></li>
<li><span>กด <b>✕</b> มุมขวาบนของ Studio ปิด Studio<br>ในตัวแก้ไขหา <code># &gt;&gt;&gt; HMI Studio: edits start</code> (บรรทัด 7)</span></li>
<li><span>ใต้ <code># ===== ตั้งค่า =====</code> แก้ <code>CLIENT</code> ให้ลงท้ายเลขโต๊ะอีกครั้ง<br>กด <b>Run on Emulator</b> ดูจออีกรอบ</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอ Emulator แสดงสิ่งที่แก้ และเห็นบรรทัดเครื่องหมายทั้งสองในตัวแก้ไข · <b>ผ่านเมื่อ</b> ชี้บรรทัดเครื่องหมายได้ และบอกได้ว่าส่วนไหนของใคร</div>
<div class="tip"><b>โค้ชสาธิต</b> ถ้าบอร์ดพร้อม: กด <b>Program to Device</b> ส่งงานของนักกีฬา 1 คนลง reTerminal · ไม่พร้อม: ใช้จอ Emulator</div>
<div class="tip">แทนที่แล้ว <code>CLIENT</code> กลับเป็นค่าของแม่แบบ จึงต้องแก้ใหม่ · ค้นคำว่า <code>HMI Studio:</code> ในตัวแก้ไข</div>
</div>
</div>

---

<!-- _class: brk -->

# พัก 10 นาที

กลับมาแล้วต่อกิจกรรม 4: เหตุการณ์แบบไม่เขียนโค้ด

---

## ตั้งเหตุการณ์: แตะปุ่ม → ป้ายเปลี่ยนข้อความ

<div class="cols">
<div class="c55">
<div class="shot"><img src="img/course/s05-studio-event.webp" alt="แผงขวาของ HMI Studio สามขั้น กรอบ 1 แท็บ เหตุการณ์ และ + เมื่อแตะ กรอบ 2 ปุ่ม หรือตั้งเอง กรอบ 3 ช่องเลือกชิ้น lbl_call กรอบ 4 แสดงข้อความเป็น และช่องพิมพ์ข้อความ" style="max-height:330px"></div>
<div class="credit">ภาพจาก BENTO IDE · แผงขวาของ btn_call บนแถว hmi-elder-care-scene-basic เรียงซ้ายไปขวา · เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<div class="fig">
<svg viewBox="0 0 440 250" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" style="max-height:250px" role="img" aria-label="แตะปุ่มแจ้งหัวหน้ากะ แล้วป้ายเปลี่ยนเป็นแจ้งแล้ว">
<rect x="10" y="10" width="420" height="230" rx="14" fill="#1b232c"/>
<rect x="40" y="40" width="220" height="60" rx="12" fill="#1e88e5"/><text x="150" y="78" font-size="21" font-weight="700" fill="#fff" text-anchor="middle">แจ้งหัวหน้ากะ</text>
<g opacity="0"><animate attributeName="opacity" dur="5s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.25;0.26;0.38;0.39;1"/><circle cx="150" cy="70" r="30" fill="none" stroke="#ffd54f" stroke-width="7"/></g>
<text x="40" y="150" font-size="16" fill="#90a4ae">ป้าย lbl_call</text>
<g><animate attributeName="opacity" dur="5s" repeatCount="indefinite" values="1;1;0;0;1" keyTimes="0;0.4;0.41;0.95;1"/><text x="40" y="196" font-size="26" font-weight="700" fill="#b0bec5">ยังไม่มีใครแจ้ง</text></g>
<g opacity="0"><animate attributeName="opacity" dur="5s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.4;0.41;0.95;1"/><text x="40" y="196" font-size="26" font-weight="700" fill="#3ddc84">แจ้งแล้ว รอหัวหน้ากะ</text></g>
</svg>
</div>
<ol class="steps" style="font-size:.74em;list-style:decimal;padding-left:1.2em">
<li>แผง <b>ชั้น</b> คลิกปุ่มที่มีชื่อ (<code>btn_call</code>)<br>แผงขวากดแท็บ <b>เหตุการณ์</b> แล้วกด <b>+ เมื่อแตะ</b></li>
<li>กด <b>หรือตั้งเอง</b> (ไม่มีปุ่มนี้ กด <b>+ เพิ่มสิ่งที่ทำ</b>)</li>
<li>ช่อง <b>เลือกชิ้น…</b> เลือกป้าย <code>lbl_call</code></li>
<li>ช่องถัดไปเลือก <b>แสดงข้อความเป็น</b> (หรือ <b>แสดง/ซ่อน</b>)<br>พิมพ์ข้อความใหม่ในช่องที่ขึ้น<br>กด <b>Emulator</b> แล้วแตะปุ่มบนจอ Emulator</li>
</ol>
</div>
</div>

---

## กิจกรรม 4 (1/2) เพิ่มวิดเจ็ตและตั้งเหตุการณ์แบบไม่เขียนโค้ด

<div class="play">
<div>
<div class="shot"><img src="img/course/s05-studio-widgets.webp" alt="HMI Studio กรอบ 2 ปุ่ม วิดเจ็ต ที่แถบซ้าย และรายการ ปุ่ม กับ ข้อความ กรอบ 3 ช่อง ชื่อตัวแปร lbl_call" style="max-height:330px"></div>
<div class="credit">ภาพจาก BENTO IDE · HMI Studio แถว hmi-elder-care-scene-basic บน BENTO RPi (reTerminal) · เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<p><b>ก่อนเริ่ม</b> Studio ยังเปิดอยู่จากกิจกรรม 3 (ปิดไปแล้ว กด <b>BENTO HMI Studio</b> บนแถบเครื่องมือของ IDE)</p>
<ol class="steps">
<li><span>เลือก 1 คำถามจากสมุดกิจกรรม 2 ที่จอยังไม่ตอบ</span></li>
<li><span>แถบซ้ายกด <b>วิดเจ็ต</b><br>กด <b>ปุ่ม</b> 1 ครั้ง แล้วกด <b>ข้อความ</b> 1 ครั้ง (ชิ้นใหม่วางกลางจอ ย้ายด้วย x y)</span></li>
<li><span>เลือกแต่ละชิ้น ตั้ง <b>ชื่อตัวแปร</b> เช่น <code>btn_call</code> และ <code>lbl_call</code></span></li>
</ol>
<div class="see"><b>ควรเห็น</b> จอทางซ้ายมีปุ่มกับป้ายใหม่ และแผง <b>ชั้น</b> มีชื่อ <code>btn_call</code> กับ <code>lbl_call</code> หน้าถัดไปต่อด้วยขั้น 4 และ 5</div>
</div>
</div>

<div class="tip">① ชิ้นต้องมีชื่อ ไม่อย่างนั้นเหตุการณ์ใช้ชิ้นนั้นไม่ได้ ② อย่าวางทับป้ายสถานะหรือมุมซ้ายบน</div>

---

## กิจกรรม 4 (2/2) ทดสอบการแตะ และเก็บงานเป็น .zip

<div class="play">
<div>
<div class="shot"><img src="img/course/s05-studio-save.webp" alt="HMI Studio กรอบ 5 ปุ่ม บันทึก บนแถบบน และข้อความ บันทึกแล้ว พร้อมชื่อไฟล์ zip" style="max-height:200px"></div>
<div class="credit">ภาพจาก BENTO IDE · HMI Studio แถว hmi-elder-care-scene-basic บน BENTO RPi (reTerminal) · เลขในภาพตรงกับขั้นทางขวา</div>
</div>
<div>
<ol class="steps" start="4">
<li><span>4.1 ตั้งเหตุการณ์ของ <code>btn_call</code> ตามหน้า "ตั้งเหตุการณ์" ก่อนหน้า<br>4.2 กด <b>Emulator</b> ที่แถบบนของ Studio (ถ้าหน้าต่าง <b>ตัวแก้ไขมีโค้ดอยู่แล้ว</b> ขึ้น กด <b>แทนที่ด้วย …</b>) แล้วแตะปุ่มบนจอ Emulator<br>4.3 กด <b>✕</b> ปิด Studio ใต้ <code># ===== ตั้งค่า =====</code> แก้ <code>CLIENT</code> ให้ลงท้ายเลขโต๊ะ<br>4.4 ค้น <code>added widgets start</code> ชิ้นที่เพิ่มอยู่ในช่วงนี้<br>4.5 <b>โค้ชสาธิต</b> ถ้าบอร์ดพร้อม: กด <b>Program to Device</b> แล้วแตะปุ่มบนจอ reTerminal ให้ดู · บอร์ดไม่พร้อม: ใช้จอ Emulator ในข้อ 4.2</span></li>
<li><span>5.1 กลับไป Studio (<b>BENTO HMI Studio</b> บนแถบเครื่องมือ) กด <b>บันทึก</b> ที่แถบบน<br>5.2 Chrome ถามที่เก็บไฟล์ ตั้งชื่อ <code>s06_ret-&lt;เลขโต๊ะ&gt;.zip</code> แล้วกดบันทึก</span></li>
</ol>
<div class="see"><b>ควรเห็น</b> แตะปุ่มบนจอ Emulator แล้วป้ายเปลี่ยน · Studio ขึ้น <b>บันทึกแล้ว</b> พร้อมชื่อไฟล์ .zip · <b>ผ่านเมื่อ</b> บอกได้ว่าวิดเจ็ตนี้ตอบคำถามข้อไหน</div>
</div>
</div>

<div class="tip">① แตะแล้วป้ายไม่เปลี่ยน: ชิ้นยังไม่มีชื่อ หรือยังไม่ได้กด <b>Emulator</b> ใน Studio ใหม่ ② เก็บไฟล์ .zip ไว้ คาบ 7–8 ใช้ต่อ · ห้ามมีรหัสผ่านในโค้ด</div>

---

<!-- _class: sec -->

<div class="when">2:20 – 2:45 · งานรวม (ระดับ 5)</div>

# งานรวม · ตรวจจอก่อนส่งมอบ

<div class="lead">ตรวจตามรายการเดียวกันทุกครั้ง เพราะความจำของเราพลาดได้</div>

<div class="flow"><b>เปิด main.py</b><i>→</i><b>ตรวจข้อ 1–9<br>ใส่เลขบรรทัด</b><i>→</i><b>แก้ 1 ข้อ</b><i>→</i><b>ทดสอบ<br>3 วินาที</b><i>→</i><b>เล่าให้โค้ช<br>60 วินาที</b></div>

---

## มาตรฐาน Smart HMI 13 ข้อ

<div class="cols">
<div style="font-size:.78em">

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

**ข้อ 10–13 ตอนรันกับ Scene (คาบ 9–11)** ต่อได้ · ค่าเปลี่ยนตาม Scene · คำสั่งได้คำตอบรับ · เหตุขัดข้องทำให้เตือน

</div>
<div class="c45">
<div class="duo">
<figure><img src="img/guide/hmi_check_first.webp" alt="รายงานตรวจ BENTO App มีข้อ FAIL" style="max-height:330px"><figcaption>ตรวจครั้งแรก มี FAIL</figcaption></figure>
<figure><img src="img/guide/hmi_check_fixed.webp" alt="รายงานหลังแก้ ข้อ 1 และ 5 เป็น PASS" style="max-height:330px"><figcaption>แก้ข้อ 1 กับ 5 แล้ว PASS</figcaption></figure>
</div>
<div class="credit">ภาพจาก BENTO Scene · เมนูตรวจ BENTO App ตามมาตรฐาน (เราใช้คาบ 9)</div>
</div>
</div>

---

<!-- video:5GEvFF8pGlc -->
## ดูวิดีโอ: What is High-Performance HMI?

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/5GEvFF8pGlc" title="What is High-Performance HMI?" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>What is High-Performance HMI?</b><br>ช่อง RealPars · ราว 10 นาที<br><a href="https://www.youtube.com/watch?v=5GEvFF8pGlc" target="_blank" rel="noopener">youtube.com/watch?v=5GEvFF8pGlc</a></p>
<p><b>ดูอะไร:</b> สังเกตว่าจอที่ดีใช้สีเทาเป็นพื้น แล้วเก็บสีเด่นไว้ให้สิ่งที่ผิดปกติ</p>
<p><b>ดูแล้วตอบ:</b> ถ้าจอ reTerminal ของเรามีสีสดทุกปุ่ม คนหน้างานจะเห็นสัญญาณเตือนได้ช้าลงเพราะอะไร</p>
</div>
</div>

---

<!-- /video:5GEvFF8pGlc -->

## ทดสอบ 3 วินาที

<div class="fig">
<svg viewBox="0 0 1100 340" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" font-family="sans-serif" style="max-height:340px" role="img" aria-label="เปิดจอให้เพื่อนดูสามวินาที แล้วปิด ถามว่าตอนนี้ปกติไหม และต้องทำอะไร">
<image href="img/ex/hmi-elder-care-scene-basic.webp" x="20" y="10" width="540" height="324"/>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.33;0.34;0.96;1"/><rect x="20" y="10" width="540" height="324" fill="#0b1426"/><text x="290" y="182" font-size="26" font-weight="700" fill="#90a4ae" text-anchor="middle">ปิดจอแล้ว</text></g>
<g font-size="64" font-weight="700" text-anchor="middle" fill="#ffd54f" paint-order="stroke" stroke="#0b1426" stroke-width="8">
<g><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="1;1;0;0" keyTimes="0;0.11;0.111;1"/><text x="500" y="300">3</text></g>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.111;0.112;0.22;0.221;1"/><text x="500" y="300">2</text></g>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;0.221;0.222;0.33;0.331;1"/><text x="500" y="300">1</text></g>
</g>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.4;0.41;0.96;1"/><rect x="600" y="40" width="470" height="70" rx="14" fill="#e3f2fd" stroke="#1e88e5" stroke-width="3"/><text x="835" y="86" font-size="28" font-weight="700" fill="#1565c0" text-anchor="middle">ตอนนี้ปกติไหม?</text></g>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.52;0.53;0.96;1"/><rect x="600" y="130" width="470" height="70" rx="14" fill="#fff3e0" stroke="#ef6c00" stroke-width="3"/><text x="835" y="176" font-size="28" font-weight="700" fill="#e65100" text-anchor="middle">ต้องทำอะไร?</text></g>
<g opacity="0"><animate attributeName="opacity" dur="9s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;0.66;0.67;0.96;1"/><text x="835" y="250" font-size="20" fill="#37474f" text-anchor="middle">ตอบผิด = จอยังไม่ชัด</text><text x="835" y="282" font-size="20" fill="#37474f" text-anchor="middle">แก้ 1 จุด แล้วทดสอบซ้ำ</text></g>
</svg>
</div>

<div class="tip">จุดที่มักแก้แล้วดีขึ้นทันที: ตัวเลขสำคัญใหญ่ขึ้น · สีเตือนเฉพาะของที่ผิดปกติ · คำคู่กับไฟ · ป้าย SIM / LIVE ที่เดิมทุกหน้า</div>

<div class="credit">Design Thinking ขั้น Test ขนาดเล็ก ทำได้ทุกสัปดาห์ · ภาพจอจาก BENTO Emulator</div>

---

## งานรวม: ตรวจจอของฉันตามมาตรฐาน Smart HMI 13 ข้อ

<div class="cols">
<div>
<div class="boss">

1. ใน BENTO IDE กดแท็บ **Python** เปิด `main.py` ของงานกิจกรรม 4
2. กรอกตารางข้อ 1–9: ผ่าน/ไม่ผ่าน + **เลขบรรทัด** ที่เป็นหลักฐาน
3. ข้อ 10–13 เขียนว่า "จะพิสูจน์ด้วยอะไร" ตอนต่อ Scene
4. แก้ 1 ข้อที่ไม่ผ่าน หรือถ้าผ่านหมด ทำ **ทดสอบ 3 วินาที** แล้วแก้จอ 1 จุด
5. กด **Run on Emulator** ดูจอหลังแก้ (บอร์ดพร้อม: โค้ชส่งงานของนักกีฬา 1 คนลง reTerminal ให้ดู)
6. เล่าให้โค้ชฟัง 60 วินาที

**ควรเห็น:** จอ Emulator แสดงจุดที่แก้

**ผ่านเมื่อ:** ตาราง 9 ข้อครบพร้อมเลขบรรทัด การแก้ 1 จุดเห็นผลบนจอ Emulator และเพื่อนตอบคำถาม 3 วินาทีถูก

</div>
<div class="tip">① ข้อที่มักหลุดคือของที่เราเพิ่มเอง ② ค้นคำว่า <code>SECURITY</code> <code>PREFIX</code> <code>No data yet</code> ③ ตรวจตารางสลับกับเพื่อน</div>
</div>
<div class="c40">
<div class="shot"><img src="img/guide/hmi_check_fixed.webp" alt="รายงานตรวจหลังแก้ ข้อ 1 ถึง 9 PASS" style="max-height:420px"></div>
<div class="credit">ปลายทาง: ข้อ 1–9 เป็น PASS · ภาพจาก BENTO Scene</div>
</div>
</div>

---

## ความสามารถเพิ่มเติม (ไม่บังคับ) ทำเพิ่มถ้าเสร็จเร็ว

<div class="trio">
<figure><img src="img/ex/rt-keys-was-pressed.webp" alt="จอ rt-keys-was-pressed ไฟ USR STA_RED STA_GREEN กับปุ่ม F1 F2 F3"><figcaption><b>เพิ่มเติม A ปุ่ม F1</b> เปิด <a href="https://ide.bentoedge.com/?example=rt-keys-was-pressed" target="_blank"><code>rt-keys-was-pressed</code></a> กด Run on Emulator แล้วอ่านโค้ด · <code>was_pressed()</code> ต่างจาก <code>is_pressed()</code> อย่างไร ทำไมคนใส่ถุงมือชอบปุ่มจริง (ส่งลงบอร์ดดูจอได้ตามเพิ่มเติม E · ปุ่ม F1 F2 F3 กับไฟมีบน reTerminal จริง ขั้นกดปุ่มจริงโค้ชนำทำ: กดปุ่มแล้วอ่านว่าจอขึ้นอะไร)</figcaption></figure>
<figure><img src="img/ex/hmi-water-supply-scene-basic.webp" alt="จอโรงผลิตน้ำประปา"><figcaption><b>เพิ่มเติม B จอเดียวกันบน Eva</b> ที่ Welcome คลิก <b>PSoC Edge Eval Kit</b> เปิดลิงก์แถวเดิม แล้ว Open in HMI Studio อีกครั้ง (800x480) บอก 2 จุดที่เลย์เอาต์ต่าง · อย่าใช้แถวฟาร์ม โรงงาน หรือเครื่องจักรบน Eva (ค้นไม่เจอ)</figcaption></figure>
<figure><img src="img/ex/aiot-s04-01-first-widgets.webp" alt="จอ widget ตัวแรก ปุ่มทักทายและลาก่อน"><figcaption><b>เพิ่มเติม C LVGL ด้วยมือ</b> เปิด <a href="https://ide.bentoedge.com/?example=aiot-s04-01-first-widgets" target="_blank"><code>aiot-s04-01-first-widgets</code></a> (Eva Kit) เพิ่มวิดเจ็ตเอง 1 ชิ้น ชี้บรรทัดสร้าง (ครั้งเดียว) กับบรรทัดอัปเดต (ทุกรอบ) · ส่งลง reTerminal ได้ ดูเพิ่มเติม E</figcaption></figure>
</div>

<div class="credit">ภาพจาก BENTO Emulator · ความสามารถเพิ่มเติมไม่นับระดับ ทำได้หลังผ่านงานรวมแล้ว</div>

---

## ความสามารถเพิ่มเติม D: จอคุณภาพอากาศ บอกค่าฝุ่นให้คนอ่านทันที

<div class="cols">
<div>
<div class="shot"><img src="img/ex/hmi-environment-air-quality.webp" alt="จอสถานีคุณภาพอากาศ AQI ของไทยจาก PM2.5 พร้อมคำแนะนำ" style="max-height:330px"></div>
<div class="credit">ภาพจาก BENTO IDE · <a href="https://ide.bentoedge.com/?example=hmi-environment-air-quality" target="_blank">hmi-environment-air-quality</a></div>
</div>
<div class="c40">
<div class="anim-in">
<p style="font-size:.8em">เปิด <a href="https://ide.bentoedge.com/?example=hmi-environment-air-quality" target="_blank"><code>hmi-environment-air-quality</code></a> → <b>Open in Python</b> (ไม่ขึ้นตัวอย่าง: กด <b>Examples</b> พิมพ์ชื่อนี้ในช่อง <b>Search examples...</b> แล้วคลิกการ์ด) → เว้น <code>SCENE_IP = ""</code> แล้วกด <b>Run on Emulator</b> (ส่งลง reTerminal เองได้ ดูเพิ่มเติม E) · ยังไม่ต่อ Scene = ค่าจำลอง (SIM) · reTerminal ไม่มีลูกบิด ค่าฝุ่นสุ่มเดินเอง · อยากหมุนเอง: Run on Emulator บอร์ด Eva Kit หมุน <b>POTEN</b> ในแผง Virtual Hardware Console (ไม่ขึ้น กด <b>HW</b>)</p>
<p style="font-size:.8em">AQI ของไทยจาก PM2.5 เฉลี่ย 24 ชม. ตามเกณฑ์กรมควบคุมมลพิษ บอกด้วย <b>สี คำ และคำแนะนำ</b></p>
<p style="font-size:.8em">แตะปุ่มกลุ่มผู้อ่าน สลับคำแนะนำของคนทั่วไปกับกลุ่มเสี่ยง</p>
</div>
<div class="quest"><b>ผ่านเมื่อ:</b> บอกได้ว่าคนเดินผ่านจออ่านอะไรก่อน (สี คำ หรือตัวเลข) และทำไมแยกคำแนะนำตามกลุ่มผู้อ่าน</div>
</div>
</div>

---

## ความสามารถเพิ่มเติม E: ส่งตัวอย่างลง reTerminal แล้วดูจอจริง

<p style="font-size:.8em;margin:.1em 0">ทำหลังจับคู่แล้วในกิจกรรม 1 · ขั้นเดียวกันทุกตัว: เปิดตัวอย่างด้วย <b>Open in Python</b> (เลือกการ์ด <b>BENTO RPi (reTerminal)</b> ที่ Welcome) แล้วกด <b>Program to Device</b> · บอร์ดไม่พร้อม: กด <b>Run on Emulator</b> ดูจอเดียวกัน</p>

<div class="trio" style="grid-template-columns:repeat(4,1fr);gap:10px">
<figure><img src="img/course/rt_board_aiot-s04-01-first-widgets.webp" alt="จอ reTerminal widget ตัวแรก ตัวนับแตะ 0 ปุ่ม ทักทาย และ ลาก่อน" style="max-height:150px"><figcaption style="font-size:.62em"><code>aiot-s04-01-first-widgets</code> ควรเห็น จอ widget ตัวแรก ตัวนับ <b>0</b> ปุ่ม <b>ทักทาย</b> และ <b>ลาก่อน</b> · TERMINAL ไม่พิมพ์อะไรของตัวอย่างเอง</figcaption></figure>
<figure><img src="img/course/rt_board_tiny-tank.webp" alt="จอ reTerminal ถัง T-1 กับปั๊ม P-1 วงโค้งระดับน้ำ ปุ่มเปิดปิดปั๊ม ป้าย SIM" style="max-height:150px"><figcaption style="font-size:.62em"><code>tiny-tank</code> ควรเห็น ถัง T-1 วงโค้งระดับน้ำ <b>ปั๊ม P-1: หยุด</b> ปุ่ม <b>เปิด/ปิดปั๊ม</b> และป้าย <b>SIM</b> · TERMINAL ไม่พิมพ์อะไรของตัวอย่างเอง</figcaption></figure>
<figure><img src="img/course/rt_board_rt-keys-was-pressed.webp" alt="จอ reTerminal กดหนึ่งครั้ง สลับไฟหนึ่งครั้ง ไฟกลมสามดวง USR STA_RED STA_GREEN และตัวนับกด TOP" style="max-height:150px"><figcaption style="font-size:.62em"><code>rt-keys-was-pressed</code> ควรเห็น ไฟกลมสามดวง <b>USR</b> <b>STA_RED</b> <b>STA_GREEN</b> ป้าย <b>กด F1 F2 F3</b> และ <b>กด TOP แล้ว 0 ครั้ง</b> · แตะที่จอแล้วตัวนับ กด TOP เพิ่มขึ้น · ขั้นกดปุ่ม F1 F2 F3 จริง โค้ชนำทำ</figcaption></figure>
<figure><img src="img/course/rt_board_hmi-environment-air-quality.webp" alt="จอ reTerminal สถานีคุณภาพอากาศ AQI จาก PM2.5 ปุ่มประชาชนทั่วไปและกลุ่มเสี่ยง ป้าย SIM" style="max-height:150px"><figcaption style="font-size:.62em"><code>hmi-environment-air-quality</code> ควรเห็น AQI จาก PM2.5 พร้อมคำและคำแนะนำ ปุ่ม <b>ประชาชนทั่วไป</b> กับ <b>กลุ่มเสี่ยง</b> และป้าย <b>SIM</b> · IDE ขึ้นบรรทัดขนาดภาพ</figcaption></figure>
</div>

<div class="tip">ทุกตัว IDE ขึ้น <b>Upload Successful</b> และบอร์ดรันโปรแกรม · จอที่มีป้าย SIM ใช้ค่าจำลอง ตัวเลขในภาพอาจต่างจากของเรา · ภาพจากจอ reTerminal จริง ซ่อนข้อมูลส่วนตัวแล้ว</div>

---

## Design Thinking สัปดาห์นี้: คำถามของคนหน้าจอ

<div class="cols">
<div>
<div class="dt">

**ขั้น Define (ต่อ)** · `design-thinking/dt-2-define_th.md`

1. เขียน **3 คำถามที่คนหน้างานอยากรู้จากจอ ภายใน 3 วินาที**
2. ข้างแต่ละคำถาม: วิดเจ็ตที่จะตอบ · ค่าที่ต้องรู้ · มาจากอุปกรณ์ไหน
3. ค่าที่ต้องมาจาก <span class="dev eva">Eva Kit</span> จดแยกไว้ คาบ 7 จะส่งมาที่ <span class="dev ret">reTerminal</span> จริง

</div>

| คำถามของคนหน้าจอ | วิดเจ็ต | มาจาก |
|---|---|---|
| ถังจะหมดก่อนกะจบไหม | Arc + "อีกราว ... ชม." | Eva (ลูกบิดแทนเซนเซอร์) |
| ห้องไหนกดเรียก | Led + ชื่อห้อง | Eva (แผ่นสัมผัส) |

</div>
<div class="c40">
<div class="shot"><img src="img/ex/hmi-elder-care-scene-basic.webp" alt="จอบ้านพักผู้สูงอายุ ตอบคำถามเรียกที่ยังเปิด" style="max-height:230px"></div>
<div class="credit">ตัวอย่าง: จอนี้ตอบ "ยังมีใครรอความช่วยเหลือไหม" ด้วยตัวเลขใหญ่ขวาบน</div>
</div>
</div>

---

## ผสมจริง + จำลอง ขั้น A: อ่านที่มาของค่าบนจอ reTerminal

<div class="quest"><b class="lv">ผสมจริง + จำลอง</b> อ่านจอหน้างานโดยรู้ว่าค่าแต่ละค่ามาจากไหน<br><b>ทำ:</b> หลังจอขึ้น <b>LIVE</b> แล้ว เลือก 2 ค่าบนจอ หาแถวของแต่ละค่าในแผงข้อความ MQTT ดูคอลัมน์ <b>ที่มา</b> แล้วเขียนว่าในงานจริงค่านั้นควรมาจากบอร์ดตัวไหน<br><b>ผ่านเมื่อ:</b> ตาราง 2 แถว: ค่า · ที่มาตอนนี้ (Scene จำลอง) · บอร์ดที่จะมาแทนในงานจริง</div>

<div class="tip">ป้าย <b>จริง</b> / <b>จำลอง</b> และคอลัมน์ <b>ที่มา</b> บอกว่าค่ามาจากไหน ขั้นเต็มอยู่ในหน้า <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/HYBRID_th.md" target="_blank">ผสมจริง + จำลอง</a> ขั้น D (แทน gateway หรือ PLC) จะมาทีหลัง</div>

---

## ใช้โบรกเกอร์ห้องเรียน broker.bentoedge.com

<div class="quest"><b class="lv">โบรกเกอร์ห้องเรียน</b> รู้ว่าจอ reTerminal ไม่ต้องพิมพ์ broker<br><b>ทำ:</b> จอ reTerminal ต่อผ่าน Scene ที่จับคู่ (สนามของฉัน) ไม่ต้องพิมพ์ broker โบรกเกอร์ห้องเรียน: ทดสอบโมดูล MQTT ของ reTerminal แล้ว (พอร์ต 1884 ไม่มี TLS) แต่คาบนี้ยังใช้ทางจับคู่กับ Scene<br><b>ผ่านเมื่อ:</b> บอกได้ว่าค่าของจอมาจาก broker ของ Scene</div>

<div class="tip">ทางหลักคือ TLS พอร์ต <code>8886</code> (ใบรับรองสาธารณะ ไม่ต้องติดตั้งไฟล์) ใช้ได้กับ Eva Kit · reTerminal โมดูล MQTT ใช้พอร์ต <code>1884</code> (ไม่เข้ารหัส) โค้ชบอกค่าที่ใช้ · Eva Kit ต้องเฟิร์มแวร์ 1.13.4 ขึ้นไป เฉพาะ <code>broker.bentoedge.com</code> เก่ากว่านั้นใช้ทางสำรอง <code>1884</code> (ไม่เข้ารหัส) <code>mosquitto</code> และ Python (paho 2) ใช้ได้ทั้งสองพอร์ต ส่วน MQTT Explorer ให้ใช้ทางจับคู่กับ Scene ตามเดิม หน้าเว็บใช้ <code>wss</code> <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/CLASS_BROKER_th.md" target="_blank">ค่าที่ต้องใช้ topic และเมื่อต่อไม่ได้</a></div>

---

## แต่งจอของหน้างานฉันใน HMI Studio (สนามของฉัน)

<div class="duo"><figure><img src="img/course/myscene-s06-studio.webp" alt="HMI Studio ป้ายหัวจอ ช่องข้อความ ปุ่ม Emulator" style="max-height:200px"></figure><figure><img src="img/course/myscene-s06-marks.webp" alt="ช่วงที่ HMI Studio เขียนเองใน Python" style="max-height:200px"></figure><figure><img src="img/course/myscene-s06-handler.webp" alt="on_curtain_stop อยู่นอกช่วงของ Studio" style="max-height:120px"></figure><figure><img src="img/course/myscene-s06-result.webp" alt="หน้าผลภารกิจหลังแก้จอ (ภาพจาก Scene 0.6.9)" style="max-height:120px"></figure></div>

<div class="tip">① คลิกป้ายหัวจอ ② แก้ช่องข้อความเป็นคำของหน้างาน ③ กด Emulator ④–⑤ ช่องที่ Studio เขียนเองใน Python ⑥ <code>on_&lt;id&gt;()</code> อยู่นอกช่วงนั้น ⑦ ดูผลภารกิจ (โค้ชเฉลยบนจอ) · ขั้นเต็มในใบงานคาบ 6</div>

<div class="credit">ภาพจาก BENTO HMI Studio, BENTO IDE และ BENTO Scene 0.6.9 ส่วนเครื่องจักรโรงงาน (<code>hmi-machine-control-scene-mid</code> เป็นตัวอย่างของ Dev Kit ดูใน Emulator เท่านั้น ใช้แถว <code>-basic</code> ของกลุ่มเรา)</div>

---

<!-- clip:begin -->
## คลิปประจำสัปดาห์ที่ 6: คลิปความรู้

<div class="clip"><b>โค้ชสุ่มให้คุณ 1 หัวข้อจากการ์ดข้างล่าง</b> ทำคลิป ยาวไม่เกิน 2:00 นาที · แนะนำแนวตั้ง 9:16 (แนวนอนก็ได้) อธิบายให้เพื่อนเข้าใจ แล้วส่งที่ space.bentoedge.com ส่งก่อนคาบ 7 หัวข้อหนึ่งมีคนได้ 3–4 คนรวมคุณ จึงต้องยกตัวอย่างจากหน้างานของตัวเอง คลิปจะได้ไม่ซ้ำกัน</div>

<div class="cards clipcards anim-in">
<div class="card" style="background:#124e78"><b>a1 LVGL: สร้างครั้งเดียว ส่งเฉพาะค่าที่เปลี่ยน</b>ทำไมสร้างวิดเจ็ตครั้งเดียวตอนเริ่ม แล้วในลูปส่งค่าใหม่เฉพาะตอนที่ค่าเปลี่ยน และถ้าสร้างใหม่ทุกรอบจอจะเป็นอย่างไร<span class="where">อ่านที่ สไลด์ "Python สั่ง LVGL วาด: สองลอจิกตัดสินใจในบอร์ดเดียว" และ <code>aiot-s04-01-first-widgets</code></span></div>
<div class="card" style="background:#6a1b9a"><b>a2 ui.poll() ทุกรอบ</b>การแตะจอไปรอในคิวของ LVGL อย่างไร ทำไมลืมเรียก ui.poll() แล้วจอดูเหมือนค้าง และทำไม Python มาถามช้า จอก็ตอบช้า<span class="where">อ่านที่ สไลด์ "ถ้า Python มาถามช้า จอจะตอบช้า" และ <code>tiny-tank</code></span></div>
<div class="card" style="background:#00695c"><b>a3 บรรทัดเครื่องหมายของ HMI Studio</b>ส่วนไหนใน main.py ที่ Studio เขียนใหม่ทุกครั้งที่กดปุ่ม Emulator ใน Studio ส่วนไหนเป็นของเรา และถ้าแก้ผิดฝั่งจะเกิดอะไร<span class="where">อ่านที่ สไลด์ "บรรทัดเครื่องหมาย: Studio ดูแลตรงไหน ของเราตรงไหน" และกิจกรรม 3 ในใบงาน</span></div>
<div class="card" style="background:#bf360c"><b>a4 จอที่อ่านออกใน 3 วินาที</b>เลือกวิดเจ็ตจากคำถามของคนที่ยืนดูอย่างไร และเลือกอธิบายมาตรฐาน Smart HMI 1 ถึง 2 ข้อว่าช่วยคนหน้างานตรงไหน<span class="where">อ่านที่ สไลด์ "เลือกวิดเจ็ตจากคำถามของคนที่ยืนดู" และ "มาตรฐาน Smart HMI 13 ข้อ"</span></div>
</div>

<div class="tip"><b>เล่า 3 เรื่อง</b> ① มันคืออะไร ② มีประโยชน์อย่างไร ③ เทคนิคง่าย ๆ ที่ช่วยให้เข้าใจ เช่น เปรียบเทียบกับของใกล้ตัว<br>ห้ามมีรหัส Wi-Fi รหัสผ่าน หรือข้อมูลส่วนตัวของคนอื่น <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/clips/README_th.md" target="_blank">อ่านกติกาเต็ม</a></div>

---

<!-- clip:end -->

## ติดขัด? 5 อาการที่เจอบ่อย

| อาการ | ลองทำ |
|---|---|
| Emulator เป็น 800x480 | หน้า Welcome ยังเป็น Eva Kit ให้เลือก reTerminal แล้วเปิดตัวอย่างใหม่ |
| reTerminal ไม่รับ PIN | พิมพ์ที่ Settings › BENTO IDE ช่อง PIN from BENTO IDE ขอ PIN ใหม่ และอยู่วง Wi-Fi เดียวกัน |
| Studio บอกว่าบอร์ดไม่ตรง | เลือกบอร์ดใน IDE ให้ตรงกับ Studio ก่อนสร้างโค้ด |
| เหตุการณ์ไม่ทำงาน | ชิ้นต้องมีชื่อ กด Emulator ใน Studio ใหม่ และลูปต้องเรียก `ui.poll()` |
| ภาษาไทยถูกตัด / ° เป็นกล่อง | ป้ายละ ≈ 126 ไบต์ ย่อข้อความ และแยก °C เป็นป้ายของตัวเอง |

<div class="no">แก้ระหว่างบรรทัดเครื่องหมายแล้วหาย: ส่วนนั้น Studio ดูแล ย้ายไปแก้ใน Studio หรือนอกเครื่องหมาย</div>

---

<!-- video:HCrCrpF7mUo -->
## การบ้าน ดูวิดีโอ: High-Performance HMI Design Basics

<div class="vid">
<iframe width="400" height="225" src="https://www.youtube.com/embed/HCrCrpF7mUo" title="High-Performance HMI Design Basics" loading="lazy" frameborder="0" allowfullscreen></iframe>
<div>
<p><b>High-Performance HMI Design Basics</b><br>ช่อง RealPars · ราว 8 นาที<br><a href="https://www.youtube.com/watch?v=HCrCrpF7mUo" target="_blank" rel="noopener">youtube.com/watch?v=HCrCrpF7mUo</a></p>
<p><b>ดูอะไร:</b> ดูว่าการจัดลำดับข้อมูลบนจอ ช่วยให้คนมองแล้วรู้สถานะได้ในไม่กี่วินาที</p>
<p><b>ดูแล้วตอบ:</b> บนจอของเรา สิ่งไหนต้องเห็นเป็นอย่างแรกใน 3 วินาที และวางไว้ตรงไหน</p>
</div>
</div>

---

<!-- /video:HCrCrpF7mUo -->

## สรุปท้ายคาบ (5 นาที)

<div class="cols">
<div>

```
s06 | กิจกรรม _ | มั่นใจ _/5 | ติด: ___ | ต่อไป: ___
```

**กฎหนึ่งบรรทัดของวันนี้**

<ul class="anim-in">
<li>เลือกวิดเจ็ตจาก <b>คำถามของคนดู</b></li>
<li>สร้างครั้งเดียว · สั่งเฉพาะ <b>ค่าที่เปลี่ยน</b></li>
<li>เรียก <b>ui.poll()</b> ทุกรอบ</li>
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

<div class="goal">

**ก่อนคาบ 7** ส่งคลิปที่ space.bentoedge.com · เก็บ `s06_ret-<เลขโต๊ะ>.zip` · คำถาม 3 ข้อใน `dt-2-define_th.md`

</div>

</div>
</div>

---

<!-- _class: sec -->

# เจอกันคาบ 7

<div class="lead">คาบหน้า: reTerminal คุยกับ PLC ด้วย Modbus TCP และรับค่าจาก Eva Kit ทาง MQTT มาขึ้นจอที่เราแต่งวันนี้</div>
