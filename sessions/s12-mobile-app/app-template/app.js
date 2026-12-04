// app.js - Mobile App ฝั่งผู้จัดการ (แม่แบบคาบ 12 Embedded Systems Integration)
//
// ทำอะไร  : ฟังค่าจากอุปกรณ์หน้างาน (Eva Kit) ทาง MQTT ผ่าน WebSocket แสดงบนมือถือ
//           เตือนเมื่ออันตราย บอกเมื่อบอร์ดเงียบ และส่งคำสั่งที่ปลอดภัย 1 คำสั่ง (รับทราบ)
//           พร้อมหน้าต่างยืนยัน แล้วรอคำตอบจากบอร์ด
// สัญญา   : ตรงกับ sessions/s11-scene-integration/README.md ตาราง 4.1
//           <PREFIX>dev/<DEVICE>/telemetry  บอร์ด -> แอป  {"dev","seq",<VALUE_KEY>,"lvl","alarms"}
//           <PREFIX>dev/<DEVICE>/cmd        แอป -> บอร์ด  {"cmd":"ack","id":n}
//           <PREFIX>dev/<DEVICE>/ack        บอร์ด -> แอป  {"id":n,"ok":0|1,"why":"..."}
//           โหมด scene แอปส่งต่อให้ reTerminal (RET) ด้วย ดูส่วน 7:
//           telemetry -> <PREFIX>dev/<RET>/in/eva · ack -> <PREFIX>dev/<RET>/in/ack
//           <PREFIX>dev/<RET>/out/cmd -> <PREFIX>dev/<DEVICE>/cmd
// เปิดแบบนี้: index.html?mode=demo   (ไม่ต่อเน็ต ข้อมูลทดลอง)
//           index.html?mode=scene&device=eva-07&prefix=elder/&ret=ret-07
//           index.html?mode=class   (โบรกเกอร์ห้องเรียน wss ต้องตั้ง CLASS_USER แอปถามรหัสผ่านตอนต่อ)
//           ลองธีมกับภาพหลักโดยไม่แก้ไฟล์: index.html?mode=demo&theme=farm&visual=tank
// ไม่มีรหัสผ่านในไฟล์นี้ และห้ามใส่ · broker สาธารณะใครก็อ่านและส่งได้ ห้ามส่งของลับ
//
// ต่อยอดได้ (เขียนเองหรือใช้ AI ช่วย) แต่ต้องอธิบายได้ทุก topic และทุกคำสั่งที่แอปใช้
// บันทึกการใช้ AI (เติมเอง): ส่วนไหน ใช้เครื่องมืออะไร ตัวเองแก้อะไรต่อ
//   - ...

"use strict";

// ===== 1) ตั้งค่า (แก้ได้) ===================================================
const CONFIG = {
  TITLE: "หน้างานของฉัน",          // ชื่อบนหัวแอป ใช้คำของหน้างาน
  PREFIX: "elder/",                // คำนำหน้าหัวข้อของระบบใน Scene (มี / ปิดท้าย)
  DEVICE: "eva-07",                // ชื่อบอร์ด Eva Kit (เลขโต๊ะ ไม่ใช่ชื่อจริงหรือรหัสประจำตัว)
  RET: "ret-07",                   // ชื่อที่จับคู่ของ reTerminal ที่แอปส่งต่อค่าของ Eva Kit ให้
  RELAY: true,                     // โหมด scene: ส่งต่อข้อความระหว่าง Eva Kit กับ reTerminal (ส่วน 7)
  VALUE_KEY: "level",              // คีย์ใน telemetry ต้องตรงกับฝั่ง Eva Kit
  VALUE_TH: "ค่าที่วัด",             // ชื่อค่าบนจอ
  UNIT: "%",
  LEVEL_TH: ["ปกติ", "เฝ้าระวัง", "อันตราย"],
  // หน้าตา: เลือกให้เข้ากับหน้างานของเรา
  THEME: "care",                   // farm | factory | care | coldchain (สีทั้งแอป อยู่ใน style.css)
  VISUAL: "gauge",                 // gauge = หน้าปัดครึ่งวง · tank = ถัง ของเหลวขึ้นลงตามค่า
  MIN: 0, MAX: 100,                // สเกลของหน้าปัด ถัง และกราฟ
  WARN_AT: 70, DANGER_AT: 85,      // เส้นเกณฑ์บนจอ ต้องตรงกับเกณฑ์ฝั่ง Eva Kit (บอร์ดเป็นคนตัดสิน lvl)
                                   // ถ้ายิ่งต่ำยิ่งอันตราย (น้ำในถังน้อย ดินแห้ง) ให้ DANGER_AT น้อยกว่า WARN_AT เช่น 30 กับ 15
  STALE_S: 15,                     // ไม่ได้ยินบอร์ดเกินนี้ = ขาดการติดต่อ
  ACK_WAIT_MS: 5000,               // รอคำตอบของคำสั่งนานสุดเท่านี้
  CMD_GAP_MS: 1200,                // ส่งคำสั่งห่างกันอย่างน้อยเท่านี้ (บอร์ดมีช่องรับข้อความช่องเดียว)
  MAX_PAYLOAD_B: 255,              // ข้อความถึงบอร์ดยาวไม่เกิน 255 ไบต์
  HISTORY: 60,                     // จำค่าล่าสุดกี่ค่าไว้วาดเส้น
  SCENE_TOPICS: [],                // หัวข้อของหน้างานที่อยากเห็นดิบ ๆ เช่น ["elder/alarms"] (ไม่บังคับ)
  DEFAULT_MODE: "demo",
  BROKERS: {
    // ทดลอง: ไม่ต่อเน็ต สร้างค่าปลอมที่ดูออกว่าปลอม
    demo: { name: "ทดลอง (ไม่ต่อเน็ต)", url: "", root: "" },
    // Scene บนโน้ตบุ๊กเครื่องนี้: เปิดหน้าแอปจาก http://localhost บนเครื่องที่รัน Scene
    // พอร์ต = พอร์ต MQTT ในแผงต่อบอร์ด + 6200 (เช่น 1884 -> 8084) path /mqtt
    scene: { name: "Scene บนเครื่องนี้", url: "ws://127.0.0.1:8084/mqtt", root: "" },
    // สะพานของ Scene ไป broker สาธารณะ (ตั้งค่า › การเชื่อมต่อ › โบรกเกอร์ภายนอก)
    // ใส่ที่อยู่ wss ของ broker ที่ Scene ตั้งไว้ และรหัสกลุ่ม ต้องตรวจกับหน้าจอ Scene ก่อนใช้
    bridge: { name: "สะพาน Scene → broker สาธารณะ", url: "", root: "bento/<รหัสกลุ่ม>/" },
    // broker สาธารณะสำหรับทดสอบที่บ้าน (ใครก็อ่านและส่งได้)
    public: { name: "broker สาธารณะ (ทดสอบ)", url: "wss://broker.hivemq.com:8884/mqtt", root: "" },
    // โบรกเกอร์ห้องเรียน (ต้องมีชื่อผู้ใช้กับรหัสผ่านจากอาจารย์) ส่งและฟังได้เฉพาะใต้ bento/<ชื่อผู้ใช้>/
    // root ถูกเติมชื่อผู้ใช้ให้ตอนเริ่ม (ดู CLASS_USER) ห้ามใส่รหัสผ่านในไฟล์นี้ แอปจะถามตอนต่อ
    class: { name: "โบรกเกอร์ห้องเรียน", url: "wss://broker.bentoedge.com/mqtt", root: "" },
  },
  // สวิตช์เดียว: true = เริ่มที่โหมด class (host พอร์ต TLS ชื่อผู้ใช้ รหัสผ่าน และ topic นำหน้าเปลี่ยนพร้อมกัน)
  USE_CLASS_BROKER: false,
  // ชื่อผู้ใช้ = 51445964-<รหัสผู้เรียน> (พิมพ์เล็ก a-z 0-9 _ เท่านั้น) แก้เป็นของตัวเอง
  CLASS_USER: "51445964-<รหัสผู้เรียน>",
};

// ===== 2) ตัวช่วยเล็ก ๆ =======================================================
const $ = (id) => document.getElementById(id);
const DEVICE_RE = /^[A-Za-z0-9_-]{1,23}$/;   // กติกาชื่ออุปกรณ์ของ Scene
const PREFIX_RE = /^[a-z0-9_-]+\/$/;         // พิมพ์เล็ก มี / ปิดท้าย
const THEMES = ["farm", "factory", "care", "coldchain"];   // ต้องมีชื่อเดียวกันใน style.css
const VISUALS = ["gauge", "tank"];

function num(v) { return (typeof v === "number" && Number.isFinite(v)) ? v : null; }
function str(v, max) { return typeof v === "string" ? v.slice(0, max || 40) : ""; }
function hhmmss(d) { return d.toTimeString().slice(0, 8); }
function bytes(s) { return new TextEncoder().encode(s).length; }

// ค่าจากที่อยู่หน้าเว็บทับ CONFIG ได้ (ตรวจรูปแบบก่อนใช้เสมอ)
const qs = new URLSearchParams(location.search);
const MODE = (qs.get("mode") in CONFIG.BROKERS) ? qs.get("mode")
  : (CONFIG.USE_CLASS_BROKER ? "class" : CONFIG.DEFAULT_MODE);
const DEVICE = DEVICE_RE.test(qs.get("device") || "") ? qs.get("device") : CONFIG.DEVICE;
const RET = DEVICE_RE.test(qs.get("ret") || "") ? qs.get("ret") : CONFIG.RET;
const PREFIX = PREFIX_RE.test(qs.get("prefix") || "") ? qs.get("prefix") : CONFIG.PREFIX;
const THEME = THEMES.includes(qs.get("theme")) ? qs.get("theme") : CONFIG.THEME;
const VISUAL = VISUALS.includes(qs.get("visual")) ? qs.get("visual") : CONFIG.VISUAL;
const BROKER = CONFIG.BROKERS[MODE];
// โบรกเกอร์ห้องเรียนรับเฉพาะ bento/<ชื่อผู้ใช้>/# จึงต้องเติมชื่อผู้ใช้เป็น topic นำหน้า (placeholder ยังมี "<" = ยังไม่ได้ตั้ง)
const CLASS_USER_RE = /^[a-z0-9_]{1,24}-[a-z0-9_]{1,24}$/;
if (MODE === "class") BROKER.root = CLASS_USER_RE.test(CONFIG.CLASS_USER) ? "bento/" + CONFIG.CLASS_USER + "/" : "<ชื่อผู้ใช้>/";

// ช่วงเกณฑ์ไว้ระบายสี คิดครั้งเดียวจาก CONFIG แล้วใช้ทั้งหน้าปัด ถัง และกราฟ
// เป็นค่าในหน่วยของเรา: [{lvl:1, lo, hi} = แถบเฝ้าระวัง, {lvl:2, lo, hi} = แถบอันตราย]
const LOW_IS_BAD = CONFIG.DANGER_AT < CONFIG.WARN_AT;
const ZONES = LOW_IS_BAD
  ? [{ lvl: 1, lo: CONFIG.DANGER_AT, hi: CONFIG.WARN_AT }, { lvl: 2, lo: CONFIG.MIN, hi: CONFIG.DANGER_AT }]
  : [{ lvl: 1, lo: CONFIG.WARN_AT, hi: CONFIG.DANGER_AT }, { lvl: 2, lo: CONFIG.DANGER_AT, hi: CONFIG.MAX }];

// ค่า -> สัดส่วน 0..1 บนสเกล MIN..MAX (เกินสเกลก็ติดขอบ ไม่ล้นออกนอกภาพ)
function frac(v) {
  const f = (v - CONFIG.MIN) / ((CONFIG.MAX - CONFIG.MIN) || 1);
  return Math.min(1, Math.max(0, f));
}

// ระดับจากค่า ใช้ในโหมดทดลองเท่านั้น ของจริงบอร์ดเป็นคนบอก lvl มาใน telemetry
function levelOf(v) {
  const past = (t) => LOW_IS_BAD ? v <= t : v >= t;
  return past(CONFIG.DANGER_AT) ? 2 : past(CONFIG.WARN_AT) ? 1 : 0;
}

const SVGNS = "http://www.w3.org/2000/svg";
function svgEl(tag, attrs, parent) {
  const el = document.createElementNS(SVGNS, tag);
  for (const k in attrs) el.setAttribute(k, attrs[k]);
  parent.append(el);
  return el;
}

// ===== 3) หัวข้อ (สร้างที่เดียว ใช้ทั้งไฟล์) =====================================
// บอร์ดที่จับคู่กับ Scene มีพื้นที่ของตัวเอง <PREFIX>dev/<ชื่อที่จับคู่>/ ส่งหรือฟังนอกพื้นที่นี้ Scene ตัดทันที
function topics() {
  const eva = BROKER.root + PREFIX + "dev/" + DEVICE + "/";
  const ret = BROKER.root + PREFIX + "dev/" + RET + "/";
  return { tele: eva + "telemetry", cmd: eva + "cmd", ack: eva + "ack",
    retEva: ret + "in/eva", retAck: ret + "in/ack", retCmd: ret + "out/cmd" };
}
const T = topics();

// ===== 4) สถานะของแอป ========================================================
const S = {
  client: null,
  value: null, lvl: null, alarms: [], seq: null,
  lastAt: 0,               // เวลาได้ยินบอร์ดล่าสุด (ms)
  history: [],             // ค่าล่าสุดไว้วาดเส้น
  nextId: 1,               // id ของคำสั่งถัดไป
  pending: null,           // คำสั่งที่รอคำตอบ {id, timer, at}
  lastSend: 0,
  alarmOn: false,
};

// ===== 5) หน้าจอ =============================================================
function setChip(id, text, kind) {      // kind: ok | warn | bad
  $(id).textContent = text;
  $(id).dataset.kind = kind;
}
function setConn(text, kind) { setChip("conn", text, kind); setRelay(kind === "ok"); }

function setMsg(text, kind) {
  $("cmdMsg").textContent = text;
  $("cmdMsg").dataset.kind = kind || "";
}

function addLog(text) {
  const li = document.createElement("li");
  const t = document.createElement("span");
  t.className = "t";
  t.textContent = hhmmss(new Date());
  const m = document.createElement("span");
  m.textContent = text;                 // textContent เสมอ ห้ามใส่ข้อความจาก MQTT เป็น HTML
  li.append(t, m);
  $("log").prepend(li);
  while ($("log").children.length > 40) $("log").lastChild.remove();
}

// วาดส่วนที่ไม่เปลี่ยนของภาพหลักครั้งเดียวตอนเริ่ม: แถบเกณฑ์ ขีดสเกล เส้นระดับบนถัง
function setupHero() {
  $("valueCard").dataset.visual = VISUAL;
  const arc = "M8 128 A112 112 0 0 1 232 128";           // วงนอกของหน้าปัด (แถบเกณฑ์)
  for (const z of ZONES) {
    const a = frac(z.lo) * 100, len = (frac(z.hi) - frac(z.lo)) * 100;
    svgEl("path", { d: arc, pathLength: 100, class: "g-zone z" + z.lvl,
      "stroke-dasharray": "0 " + a.toFixed(2) + " " + len.toFixed(2) + " 200" }, $("gZones"));
  }
  for (let i = 0; i <= 10; i++) {                          // ขีดทุก 10% ของสเกล
    const th = Math.PI * (1 - i / 10);
    const c = Math.cos(th), s = Math.sin(th);
    svgEl("line", { class: "g-tick", x1: 120 + 74 * c, y1: 128 - 74 * s, x2: 120 + 80 * c, y2: 128 - 80 * s }, $("gTicks"));
  }
  $("gMin").textContent = String(CONFIG.MIN);
  $("gMax").textContent = String(CONFIG.MAX);
  for (const t of [CONFIG.WARN_AT, CONFIG.DANGER_AT]) {   // เส้นประบอกเกณฑ์บนถัง
    const y = (186 - 168 * frac(t)).toFixed(1);
    const z = t === CONFIG.DANGER_AT ? 2 : 1;
    svgEl("line", { class: "t-mark z" + z, x1: 16, x2: 96, y1: y, y2: y }, $("tMarks"));
    svgEl("text", { class: "t-lab", x: 104, y: Number(y) + 4 }, $("tMarks")).textContent = String(t);
  }
}

function drawHero() {                   // ขยับเข็ม แถบสี และระดับในถังตามค่าล่าสุด
  const f = S.value === null ? 0 : frac(S.value);
  $("gValue").style.strokeDashoffset = (100 - f * 100).toFixed(2);
  $("gNeedle").style.transform = "rotate(" + (f * 180).toFixed(1) + "deg)";
  $("tLiquid").style.transform = "translateY(" + ((1 - f) * 168).toFixed(1) + "px)";
}

function drawSpark() {                  // เส้นค่าล่าสุดแบบ SVG ไม่ต้องใช้ไลบรารี
  const h = S.history;
  const line = $("sparkLine");
  const W = 320, TOP = 8, BOT = 122;
  // สเกลคงที่ MIN..MAX จะได้เทียบกับแถบเกณฑ์ได้ ถ้าค่าหลุดสเกลค่อยขยายให้เห็น
  const lo = Math.min(CONFIG.MIN, ...h), hi = Math.max(CONFIG.MAX, ...h);
  const yOf = (v) => BOT - ((v - lo) / ((hi - lo) || 1)) * (BOT - TOP);
  const bands = $("sparkBands");
  bands.replaceChildren();
  for (const z of ZONES) {
    svgEl("rect", { class: "s-band z" + z.lvl, x: 0, width: W, y: yOf(z.hi), height: Math.max(0, yOf(z.lo) - yOf(z.hi)) }, bands);
  }
  for (const t of [CONFIG.WARN_AT, CONFIG.DANGER_AT]) {
    const z = t === CONFIG.DANGER_AT ? 2 : 1;
    svgEl("line", { class: "s-line z" + z, x1: 0, x2: W, y1: yOf(t), y2: yOf(t) }, bands);
    svgEl("text", { class: "s-lab", x: 4, y: yOf(t) - 4 }, bands).textContent = String(t);
  }
  $("sparkScale").textContent = "สเกล " + lo + "–" + hi + " " + CONFIG.UNIT;
  $("sparkEmpty").style.display = h.length < 2 ? "" : "none";
  if (h.length < 2) {
    line.setAttribute("points", "");
    $("sparkArea").setAttribute("d", "");
    return;
  }
  const pts = h.map((v, i) => {         // เต็มความกว้างเสมอ ค่าใหม่สุดอยู่ขวามือ
    const x = (i / (h.length - 1)) * W;
    return x.toFixed(1) + "," + yOf(v).toFixed(1);
  });
  line.setAttribute("points", pts.join(" "));
  $("sparkArea").setAttribute("d", "M0," + BOT + " L" + pts.join(" L") + " L" + W + "," + BOT + " Z");
  const dot = $("sparkDot");
  dot.setAttribute("cx", String(W));
  dot.setAttribute("cy", yOf(h[h.length - 1]).toFixed(1));
  dot.style.fill = S.lvl === null ? "" : "var(--" + ["ok", "warn", "bad"][S.lvl] + "-g)";
  $("sparkRange").textContent = Math.min(...h) + "–" + Math.max(...h) + " " + CONFIG.UNIT;
}

function drawValue() {
  $("value").textContent = S.value === null ? "--" : String(S.value);
  const lvl = S.lvl;
  const card = $("valueCard");
  card.dataset.lvl = lvl === null ? "" : String(lvl);
  $("level").textContent = lvl === null ? "ยังไม่มีข้อมูล" : (CONFIG.LEVEL_TH[lvl] || "ไม่ทราบ");
  $("alarms").textContent = S.alarms.length ? "คำเตือน: " + S.alarms.join(", ") : "ไม่มีคำเตือน";
  drawHero();
  drawSpark();
}

function drawAge() {                    // ทุก 1 วินาที: ค่าสดหรือเงียบไปแล้ว
  const who = MODE === "demo" ? "บอร์ดจำลอง" : DEVICE;
  if (!S.lastAt) {
    $("age").textContent = "ยังไม่ได้ยินบอร์ด";
    setChip("board", "รอ " + who, "warn");
    return;
  }
  const s = Math.round((Date.now() - S.lastAt) / 1000);
  const stale = s > CONFIG.STALE_S;
  $("age").textContent = stale ? "ขาดการติดต่อ " + s + " วินาที (ค่าเก่า)" : "อัปเดต " + s + " วินาทีที่แล้ว";
  $("valueCard").classList.toggle("stale", stale);
  setChip("board", stale ? who + " · เงียบ" : who + " · ส่งค่าอยู่", stale ? "bad" : "ok");
}

function alarm(on, why) {
  if (on === S.alarmOn) return;
  S.alarmOn = on;
  $("alarm").hidden = !on;
  document.body.classList.toggle("alarming", on);   // ปุ่มรับทราบเปลี่ยนเป็นสีแดงระหว่างมีเหตุ
  if (!on) return;
  $("alarmText").textContent = "อันตราย: " + why + " · แตะ รับทราบ เมื่อมีคนไปดูแล้ว";
  if (navigator.vibrate) navigator.vibrate([300, 150, 300]);
  notify("อันตรายที่ " + DEVICE, why);
}

// แจ้งเตือนของเครื่อง (ทำงานเมื่อเปิดแอปอยู่หรืออยู่เบื้องหลัง) ไม่ใช่ push จากเซิร์ฟเวอร์
function notify(title, body) {
  if (!("Notification" in window) || Notification.permission !== "granted") return;
  if (navigator.serviceWorker && navigator.serviceWorker.ready) {
    navigator.serviceWorker.ready.then((reg) => reg.showNotification(title, { body, tag: "esi-alarm" }))
      .catch(() => {});
  }
}

// ===== 6) ข้อความเข้า ========================================================
function onTelemetry(d) {
  const v = num(d[CONFIG.VALUE_KEY]);
  const lvl = num(d.lvl);
  if (v === null || lvl === null || lvl < 0 || lvl > 2) return;   // ไม่ใช่ข้อความของสัญญานี้
  S.value = v;
  S.lvl = lvl;
  S.seq = num(d.seq);
  S.alarms = Array.isArray(d.alarms) ? d.alarms.slice(0, 5).map((a) => str(a, 30)) : [];
  S.lastAt = Date.now();
  S.history.push(v);
  while (S.history.length > CONFIG.HISTORY) S.history.shift();
  drawValue();
  drawAge();
  alarm(lvl === 2 && S.alarms.length > 0, S.alarms.join(", ") || CONFIG.LEVEL_TH[2]);
}

function onAck(d) {
  const id = num(d.id);
  if (!S.pending || id !== S.pending.id) return;                  // ไม่ใช่คำตอบของคำสั่งที่เรารอ
  clearTimeout(S.pending.timer);
  const ms = Date.now() - S.pending.at;
  if (d.ok === 1) {
    setMsg("บอร์ดรับแล้ว คำสั่ง #" + id + " (" + ms + " ms)", "ok");
    addLog("คำสั่ง #" + id + " บอร์ดรับแล้ว");
  } else {
    setMsg("บอร์ดปฏิเสธคำสั่ง #" + id + ": " + str(d.why, 40), "bad");
    addLog("คำสั่ง #" + id + " ถูกปฏิเสธ");
  }
  S.pending = null;
  $("ack").disabled = false;
}

function onMessage(topic, payload) {
  if (payload.length > 4096) return;                              // ก้อนใหญ่ผิดปกติ ไม่อ่าน
  let d = null;
  try { d = JSON.parse(new TextDecoder("utf-8").decode(payload)); } catch (e) { return; }
  if (!d || typeof d !== "object" || Array.isArray(d)) return;
  relay(topic, payload);                                          // ส่งต่อเฉพาะ JSON ที่อ่านได้
  if (topic === T.tele) onTelemetry(d);
  else if (topic === T.ack) onAck(d);
  else if (CONFIG.SCENE_TOPICS.some((t) => BROKER.root + t === topic)) {
    $("scene").textContent = topic.replace(BROKER.root, "") + " " + JSON.stringify(d).slice(0, 200);
  }
}

// ===== 7) ตัวส่งต่อให้ reTerminal (relay) ทำงานเฉพาะโหมด scene ====================
// reTerminal ฟังได้แค่พื้นที่ของตัวเอง จึงฟังหัวข้อของ Eva Kit ตรง ๆ ไม่ได้
// แอปนี้เปิดบนโน้ตบุ๊ก Scene ต่อทาง 127.0.0.1 จึงฟังและส่งได้ทุกหัวข้อ เลยรับหน้าที่ส่งต่อ
// ปิดหน้าแอป = reTerminal ไม่เห็น Eva Kit · ไม่ฟังหัวข้อที่ตัวเองส่ง (กันวนไม่รู้จบ)
// ห้ามส่งต่อลง dev/<ชื่อ>/status หรือ dev/<ชื่อ>/alert เพราะ Scene อ่านสองหัวข้อนี้เป็นรายงานของบอร์ดเอง
const RELAY_ON = CONFIG.RELAY && MODE === "scene";
const RELAY = {                                 // รับจากหัวข้อซ้าย -> ส่งต่อไปหัวข้อขวา
  [T.tele]: T.retEva,                           // ค่าของ Eva Kit -> reTerminal
  [T.ack]: T.retAck,                            // คำตอบของ Eva Kit -> reTerminal
  [T.retCmd]: T.cmd,                            // คำสั่งจาก reTerminal -> Eva Kit
};

function relay(topic, payload) {
  if (!RELAY_ON || !(topic in RELAY) || payload.length > CONFIG.MAX_PAYLOAD_B) return;
  S.client.publish(RELAY[topic], payload, { qos: 0, retain: false });
  if (topic === T.retCmd) addLog("ส่งต่อคำสั่งจาก " + RET + " ไป " + DEVICE);
}

function setRelay(live) {                       // ป้ายบนหัวแอป: ตัวส่งต่อทำงานอยู่ไหม
  if (MODE !== "scene") return;                 // โหมดอื่นไม่ส่งต่อ ป้ายซ่อนไว้
  $("relay").hidden = false;
  if (!RELAY_ON) { setChip("relay", "ส่งต่อให้ reTerminal: ปิด", "warn"); return; }
  setChip("relay", "ส่งต่อให้ reTerminal: เปิด (" + RET + ")", live ? "ok" : "warn");
}

// ===== 8) ต่อ broker ==========================================================
function connect() {
  if (MODE === "demo") { startDemo(); return; }
  if (!BROKER.url || BROKER.root.includes("<")) {
    setConn(MODE === "class" ? "ตั้ง CLASS_USER ใน app.js ให้ครบ (พิมพ์เล็กทั้งหมด)" : "ยังไม่ได้ตั้งที่อยู่ broker ของโหมดนี้ใน app.js", "bad");
    return;
  }
  if (typeof window.mqtt === "undefined") { setConn("โหลด mqtt.js ไม่ได้ เช็กเน็ตแล้วโหลดหน้าใหม่", "bad"); return; }
  // client id สุ่มท้ายเสมอ ไม่ชนกับบอร์ด และไม่เกิน 23 ไบต์
  const rand = Math.random().toString(16).slice(2, 8).padEnd(6, "0");
  const clientId = ("app-" + DEVICE).slice(0, 16) + "-" + rand;
  const opts = {
    clientId, clean: true, keepalive: 30, connectTimeout: 10000,
    reconnectPeriod: 3000, resubscribe: false, protocolVersion: 4,
  };
  if (MODE === "class") {
    // รหัสผ่านถามตอนต่อด้วยช่องแบบ password (ไม่โชว์ตัวอักษร) เก็บในตัวแปรนี้เท่านั้น ไม่เขียนลงไฟล์ ไม่ commit ไม่ใส่ในลิงก์
    askPassword(CONFIG.CLASS_USER).then((pw) => {
      if (!pw) { setConn("ยังไม่ได้ใส่รหัสผ่านโบรกเกอร์ห้องเรียน โหลดหน้าใหม่แล้วลองอีกครั้ง", "bad"); return; }
      opts.username = CONFIG.CLASS_USER;
      opts.password = pw;
      opts.reconnectPeriod = 5000;   // ต่อใหม่ไม่ถี่กว่า 12 ครั้งต่อนาที (เกิน 15 ครั้งต่อนาที โดนแบน 5 นาที)
      openLink(opts);
    });
    return;
  }
  openLink(opts);
}

// ช่องใส่รหัสผ่าน: <input type=password> ในกล่องโต้ตอบ ไม่โชว์รหัสบนจอฉาย (window.prompt โชว์ตัวอักษร)
function askPassword(user) {
  return new Promise((resolve) => {
    const dlg = document.createElement("dialog");
    dlg.style.cssText = "max-width:min(92vw,360px);border-radius:12px;padding:16px;border:1px solid currentColor";
    const form = document.createElement("form");
    form.addEventListener("submit", (ev) => { ev.preventDefault(); dlg.close("ok"); });   // Enter ในช่องรหัส = ต่อ
    const label = document.createElement("label");
    label.textContent = "รหัสผ่านโบรกเกอร์ห้องเรียนของ " + user;
    label.style.display = "block";
    const input = document.createElement("input");
    input.type = "password";
    input.autocomplete = "off";
    input.style.cssText = "display:block;width:100%;box-sizing:border-box;margin:10px 0;padding:8px;font-size:16px";
    const ok = document.createElement("button");
    ok.textContent = "ต่อ";
    ok.type = "submit";
    ok.value = "ok";
    const cancel = document.createElement("button");
    cancel.textContent = "ยกเลิก";
    cancel.value = "cancel";
    cancel.type = "button";
    cancel.style.marginLeft = "8px";
    cancel.onclick = () => dlg.close("cancel");
    form.append(label, input, ok, cancel);
    dlg.append(form);
    dlg.addEventListener("close", () => {
      const pw = dlg.returnValue === "ok" ? input.value : "";
      input.value = "";
      dlg.remove();
      resolve(pw);
    });
    document.body.append(dlg);
    try { dlg.showModal(); } catch (e) {   // เบราว์เซอร์เก่า (เช่น iOS ก่อน 15.4) ไม่มี showModal
      dlg.remove();
      setConn("เบราว์เซอร์นี้ถามรหัสผ่านไม่ได้ ใช้ Chrome หรือ Safari รุ่นใหม่", "bad");
      resolve("");
      return;
    }
    input.focus();
  });
}

function openLink(opts) {
  setConn("กำลังต่อ " + BROKER.name + "...", "warn");
  const c = window.mqtt.connect(BROKER.url, opts);
  S.client = c;
  c.on("connect", () => {
    const list = [T.tele, T.ack].concat(RELAY_ON ? [T.retCmd] : [], CONFIG.SCENE_TOPICS.map((t) => BROKER.root + t));
    c.subscribe(list, { qos: 0 }, (err) => {                        // หัวข้อเต็มทีละหัวข้อ ไม่ใช้ #
      setConn(err ? "subscribe ไม่ได้" : "ต่อแล้ว · " + BROKER.name, err ? "bad" : "ok");
    });
  });
  c.on("reconnect", () => setConn("หลุด กำลังต่อใหม่...", "warn"));
  c.on("offline", () => setConn(navigator.onLine === false ? "ไม่มีเน็ต" : "หลุด กำลังต่อใหม่...", "warn"));
  c.on("error", (e) => {
    const m = String(e && e.message || e);
    if (MODE === "class" && /auth|bad user|password/i.test(m)) {   // รหัสผ่านหรือชื่อผู้ใช้ผิด: หยุด อย่าวนต่อซ้ำ
      c.end(true);
      setConn("ชื่อผู้ใช้หรือรหัสผ่านไม่ถูก ตรวจแล้วโหลดหน้าใหม่ (ถามอาจารย์ถ้ารหัสหาย)", "bad");
      return;
    }
    setConn("ต่อไม่ได้: " + m.slice(0, 60), "bad");
  });
  c.on("message", onMessage);
}

// ===== 9) คำสั่งที่ปลอดภัย 1 คำสั่ง: รับทราบ ======================================
function sendAck() {
  if (S.pending) { setMsg("รอคำตอบของคำสั่งก่อนหน้าอยู่", "warn"); return; }
  if (Date.now() - S.lastSend < CONFIG.CMD_GAP_MS) { setMsg("ส่งถี่เกินไป รอสักครู่", "warn"); return; }
  if (MODE !== "demo" && !(S.client && S.client.connected)) { setMsg("ยังไม่ได้ต่อ broker ไม่ได้ส่ง", "bad"); return; }
  // สะพานของ Scene ส่งค่าออกอย่างเดียว คำสั่งจากข้างนอกไม่ถึงบอร์ด: บอกตรง ๆ แทนการรอคำตอบที่ไม่มีวันมา
  if (MODE === "bridge") { setMsg("โหมดสะพานอ่านอย่างเดียว กดรับทราบจากแอปบนโน้ตบุ๊ก Scene", "warn"); return; }
  const id = S.nextId;
  S.nextId = S.nextId % 999 + 1;   // แอปใช้ id 1-999 reTerminal ใช้ 1001 ขึ้นไป คำตอบจึงไม่สลับเจ้าของ
  const obj = { cmd: "ack", id };
  const text = JSON.stringify(obj);
  if (bytes(text) > CONFIG.MAX_PAYLOAD_B) { setMsg("ข้อความยาวเกิน 255 ไบต์", "bad"); return; }
  // ยืนยันก่อนส่งทุกครั้ง: คนต้องรู้ว่ากำลังสั่งอะไร ไปที่ไหน
  const ok = window.confirm("ส่ง \"รับทราบเตือน\" ไปที่ " + DEVICE + "?\n\nหัวข้อ: " + T.cmd + "\nข้อมูล: " + text +
    "\n\nรับทราบ = มีคนไปดูแล้ว ไม่ใช่ปิดเหตุ");
  if (!ok) { setMsg("ยกเลิก ไม่ได้ส่ง", ""); return; }
  S.lastSend = Date.now();
  S.pending = { id, at: Date.now(), timer: setTimeout(() => {
    setMsg("ไม่มีคำตอบใน " + CONFIG.ACK_WAIT_MS / 1000 + " วินาที อย่าเชื่อว่าสำเร็จ ลองดูที่จอหน้างาน", "bad");
    addLog("คำสั่ง #" + id + " ไม่มีคำตอบ");
    S.pending = null;
    $("ack").disabled = false;
  }, CONFIG.ACK_WAIT_MS) };
  $("ack").disabled = true;
  setMsg("ส่งคำสั่ง #" + id + " แล้ว รอบอร์ดตอบ...", "warn");
  addLog("ส่ง " + text);
  if (MODE === "demo") { demoAck(id); return; }
  S.client.publish(T.cmd, text, { qos: 0, retain: false });       // ไม่ retain คำสั่งค้างไว้ใน broker
}

// ===== 10) โหมดทดลอง: ค่าปลอมที่ดูออกว่าปลอม ========================================
let demoTick = 0, demoAcked = true;
function startDemo() {
  setConn("ทดลอง · ข้อมูลปลอม ไม่ได้ต่อบอร์ด", "warn");
  $("demoBanner").hidden = false;
  const span = CONFIG.MAX - CONFIG.MIN;
  setInterval(() => {
    demoTick += 1;
    // แกว่งขึ้นลงช่วง 15–95% ของสเกล สเกลแคบ (เช่นอุณหภูมิห้องเย็น) ปัดทศนิยม 1 ตำแหน่ง
    const raw = CONFIG.MIN + span * (0.55 + 0.40 * Math.sin(demoTick / 6));
    const v = span >= 20 ? Math.round(raw) : Math.round(raw * 10) / 10;
    const lvl = levelOf(v);
    if (lvl < 2) demoAcked = false;
    const alarms = (lvl === 2 && !demoAcked) ? ["value_high"] : [];
    onTelemetry({ dev: DEVICE, seq: demoTick, [CONFIG.VALUE_KEY]: v, lvl, alarms });
  }, 2000);
}
function demoAck(id) {
  setTimeout(() => { demoAcked = true; onAck({ id, ok: 1, why: "acked" }); }, 400);
}

// ===== 11) เริ่มแอป =========================================================
function start() {
  document.documentElement.dataset.theme = THEME;
  for (const u of document.querySelectorAll(".themeUse")) u.setAttribute("href", "#t-" + THEME);
  const deep = getComputedStyle(document.documentElement).getPropertyValue("--deep").trim();
  if (deep) document.querySelector('meta[name="theme-color"]').setAttribute("content", deep);
  document.title = CONFIG.TITLE;
  $("title").textContent = CONFIG.TITLE;
  $("valueName").textContent = CONFIG.VALUE_TH + " (" + CONFIG.UNIT + ")";
  $("unit").textContent = CONFIG.UNIT;
  $("device").textContent = DEVICE + " · " + PREFIX + " · " + BROKER.name;
  $("topics").textContent = "ฟัง " + T.tele + " และ " + T.ack + " · สั่งที่ " + T.cmd +
    (RELAY_ON ? " · ส่งต่อให้ " + RET + " ที่ " + T.retEva + " และ " + T.retAck + " · รับคำสั่งจาก " + T.retCmd : "");
  $("ack").addEventListener("click", sendAck);
  $("notifyBtn").addEventListener("click", () => {
    if (!("Notification" in window)) { setMsg("เบราว์เซอร์นี้ไม่มีการแจ้งเตือน", "warn"); return; }
    Notification.requestPermission().then((p) => setMsg(p === "granted" ? "เปิดการแจ้งเตือนแล้ว" : "ไม่ได้อนุญาตการแจ้งเตือน", ""));
  });
  setupHero();
  drawValue();
  drawAge();
  setInterval(drawAge, 1000);
  connect();
  // service worker ทำงานได้เฉพาะ https หรือ http://localhost
  if ("serviceWorker" in navigator && window.isSecureContext) {
    navigator.serviceWorker.register("sw.js").catch(() => {});
  }
}

start();
