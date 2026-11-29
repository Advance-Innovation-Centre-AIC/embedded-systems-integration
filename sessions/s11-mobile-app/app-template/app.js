// app.js - Mobile App ฝั่งผู้จัดการ (แม่แบบคาบ 11 Embedded Systems Integration)
//
// ทำอะไร  : ฟังค่าจากอุปกรณ์หน้างาน (Eva Kit) ทาง MQTT ผ่าน WebSocket แสดงบนมือถือ
//           เตือนเมื่ออันตราย บอกเมื่อบอร์ดเงียบ และส่งคำสั่งที่ปลอดภัย 1 คำสั่ง (รับทราบ)
//           พร้อมหน้าต่างยืนยัน แล้วรอคำตอบจากบอร์ด
// สัญญา   : ตรงกับ sessions/s10-scene-integration/README.md ตาราง 4.1
//           <PREFIX>device/<DEVICE>/telemetry  บอร์ด -> แอป  {"dev","seq",<VALUE_KEY>,"lvl","alarms"}
//           <PREFIX>device/<DEVICE>/cmd        แอป -> บอร์ด  {"cmd":"ack","id":n}
//           <PREFIX>device/<DEVICE>/ack        บอร์ด -> แอป  {"id":n,"ok":0|1,"why":"..."}
// เปิดแบบนี้: index.html?mode=demo   (ไม่ต่อเน็ต ข้อมูลทดลอง)
//           index.html?mode=scene&device=eva-07&prefix=elder/
// ไม่มีรหัสผ่านในไฟล์นี้ และห้ามใส่ broker สาธารณะใครก็อ่านและส่งได้ ห้ามส่งของลับ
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
  VALUE_KEY: "level",              // คีย์ใน telemetry ต้องตรงกับฝั่ง Eva Kit
  VALUE_TH: "ค่าที่วัด",             // ชื่อค่าบนจอ
  UNIT: "%",
  LEVEL_TH: ["ปกติ", "เฝ้าระวัง", "อันตราย"],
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
    scene: { name: "Scene บนเครื่องนี้", url: "ws://localhost:8084/mqtt", root: "" },
    // สะพานของ Scene ไป broker สาธารณะ (ตั้งค่า › การเชื่อมต่อ › โบรกเกอร์ภายนอก)
    // ใส่ที่อยู่ wss ของ broker ที่ Scene ตั้งไว้ และรหัสกลุ่ม ต้องตรวจกับหน้าจอ Scene ก่อนใช้
    bridge: { name: "สะพาน Scene → broker สาธารณะ", url: "", root: "bento/<รหัสกลุ่ม>/" },
    // broker สาธารณะสำหรับทดสอบที่บ้าน (ใครก็อ่านและส่งได้)
    public: { name: "broker สาธารณะ (ทดสอบ)", url: "wss://broker.hivemq.com:8884/mqtt", root: "" },
  },
};

// ===== 2) ตัวช่วยเล็ก ๆ =======================================================
const $ = (id) => document.getElementById(id);
const DEVICE_RE = /^[A-Za-z0-9_-]{1,23}$/;   // กติกาชื่ออุปกรณ์ของ Scene
const PREFIX_RE = /^[a-z0-9_-]+\/$/;         // พิมพ์เล็ก มี / ปิดท้าย

function num(v) { return (typeof v === "number" && Number.isFinite(v)) ? v : null; }
function str(v, max) { return typeof v === "string" ? v.slice(0, max || 40) : ""; }
function hhmmss(d) { return d.toTimeString().slice(0, 8); }
function bytes(s) { return new TextEncoder().encode(s).length; }

// ค่าจากที่อยู่หน้าเว็บทับ CONFIG ได้ (ตรวจรูปแบบก่อนใช้เสมอ)
const qs = new URLSearchParams(location.search);
const MODE = (qs.get("mode") in CONFIG.BROKERS) ? qs.get("mode") : CONFIG.DEFAULT_MODE;
const DEVICE = DEVICE_RE.test(qs.get("device") || "") ? qs.get("device") : CONFIG.DEVICE;
const PREFIX = PREFIX_RE.test(qs.get("prefix") || "") ? qs.get("prefix") : CONFIG.PREFIX;
const BROKER = CONFIG.BROKERS[MODE];

// ===== 3) หัวข้อ (สร้างที่เดียว ใช้ทั้งไฟล์) =====================================
function topics() {
  const base = BROKER.root + PREFIX + "device/" + DEVICE + "/";
  return { tele: base + "telemetry", cmd: base + "cmd", ack: base + "ack" };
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
function setConn(text, kind) {          // kind: ok | warn | bad
  $("conn").textContent = text;
  $("conn").dataset.kind = kind;
}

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

function drawSpark() {                  // เส้นค่าล่าสุดแบบ SVG ไม่ต้องใช้ไลบรารี
  const h = S.history;
  const line = $("sparkLine");
  if (h.length < 2) { line.setAttribute("points", ""); return; }
  const lo = Math.min(...h), hi = Math.max(...h);
  const span = (hi - lo) || 1;
  const pts = h.map((v, i) => {
    const x = (i / (CONFIG.HISTORY - 1)) * 300;
    const y = 70 - ((v - lo) / span) * 60;
    return x.toFixed(1) + "," + y.toFixed(1);
  });
  line.setAttribute("points", pts.join(" "));
  $("sparkRange").textContent = lo + "–" + hi + " " + CONFIG.UNIT;
}

function drawValue() {
  $("value").textContent = S.value === null ? "--" : String(S.value);
  const lvl = S.lvl;
  const card = $("valueCard");
  card.dataset.lvl = lvl === null ? "" : String(lvl);
  $("level").textContent = lvl === null ? "ยังไม่มีข้อมูล" : (CONFIG.LEVEL_TH[lvl] || "ไม่ทราบ");
  $("alarms").textContent = S.alarms.length ? "คำเตือน: " + S.alarms.join(", ") : "ไม่มีคำเตือน";
  drawSpark();
}

function drawAge() {                    // ทุก 1 วินาที: ค่าสดหรือเงียบไปแล้ว
  if (!S.lastAt) { $("age").textContent = "ยังไม่ได้ยินบอร์ด"; return; }
  const s = Math.round((Date.now() - S.lastAt) / 1000);
  const stale = s > CONFIG.STALE_S;
  $("age").textContent = stale ? "ขาดการติดต่อ " + s + " วินาที (ค่าเก่า)" : "อัปเดต " + s + " วินาทีที่แล้ว";
  $("valueCard").classList.toggle("stale", stale);
}

function alarm(on, why) {
  if (on === S.alarmOn) return;
  S.alarmOn = on;
  $("alarm").hidden = !on;
  if (!on) return;
  $("alarm").textContent = "อันตราย: " + why + " · แตะ รับทราบ เมื่อมีคนไปดูแล้ว";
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
  if (topic === T.tele) onTelemetry(d);
  else if (topic === T.ack) onAck(d);
  else if (CONFIG.SCENE_TOPICS.some((t) => BROKER.root + t === topic)) {
    $("scene").textContent = topic.replace(BROKER.root, "") + " " + JSON.stringify(d).slice(0, 200);
  }
}

// ===== 7) ต่อ broker ==========================================================
function connect() {
  if (MODE === "demo") { startDemo(); return; }
  if (!BROKER.url || BROKER.root.includes("<")) {
    setConn("ยังไม่ได้ตั้งที่อยู่ broker ของโหมดนี้ใน app.js", "bad");
    return;
  }
  if (typeof window.mqtt === "undefined") { setConn("โหลด mqtt.js ไม่ได้ เช็กเน็ตแล้วโหลดหน้าใหม่", "bad"); return; }
  // client id สุ่มท้ายเสมอ ไม่ชนกับบอร์ด และไม่เกิน 23 ไบต์
  const rand = Math.random().toString(16).slice(2, 8).padEnd(6, "0");
  const clientId = ("app-" + DEVICE).slice(0, 16) + "-" + rand;
  setConn("กำลังต่อ " + BROKER.name + "...", "warn");
  const c = window.mqtt.connect(BROKER.url, {
    clientId, clean: true, keepalive: 30, connectTimeout: 10000,
    reconnectPeriod: 3000, resubscribe: false, protocolVersion: 4,
  });
  S.client = c;
  c.on("connect", () => {
    const list = [T.tele, T.ack].concat(CONFIG.SCENE_TOPICS.map((t) => BROKER.root + t));
    c.subscribe(list, { qos: 0 }, (err) => {                        // หัวข้อเต็มทีละหัวข้อ ไม่ใช้ #
      setConn(err ? "subscribe ไม่ได้" : "ต่อแล้ว · " + BROKER.name, err ? "bad" : "ok");
    });
  });
  c.on("reconnect", () => setConn("หลุด กำลังต่อใหม่...", "warn"));
  c.on("offline", () => setConn(navigator.onLine === false ? "ไม่มีเน็ต" : "หลุด กำลังต่อใหม่...", "warn"));
  c.on("error", (e) => setConn("ต่อไม่ได้: " + String(e && e.message || e).slice(0, 60), "bad"));
  c.on("message", onMessage);
}

// ===== 8) คำสั่งที่ปลอดภัย 1 คำสั่ง: รับทราบ ======================================
function sendAck() {
  if (S.pending) { setMsg("รอคำตอบของคำสั่งก่อนหน้าอยู่", "warn"); return; }
  if (Date.now() - S.lastSend < CONFIG.CMD_GAP_MS) { setMsg("ส่งถี่เกินไป รอสักครู่", "warn"); return; }
  if (MODE !== "demo" && !(S.client && S.client.connected)) { setMsg("ยังไม่ได้ต่อ broker ไม่ได้ส่ง", "bad"); return; }
  const id = S.nextId++;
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

// ===== 9) โหมดทดลอง: ค่าปลอมที่ดูออกว่าปลอม =========================================
let demoTick = 0, demoAcked = true;
function startDemo() {
  setConn("ทดลอง · ข้อมูลปลอม ไม่ได้ต่อบอร์ด", "warn");
  $("demoBanner").hidden = false;
  setInterval(() => {
    demoTick += 1;
    const v = Math.round(55 + 40 * Math.sin(demoTick / 6));
    const lvl = v >= 85 ? 2 : v >= 70 ? 1 : 0;
    if (lvl < 2) demoAcked = false;
    const alarms = (lvl === 2 && !demoAcked) ? ["value_high"] : [];
    onTelemetry({ dev: DEVICE, seq: demoTick, [CONFIG.VALUE_KEY]: v, lvl, alarms });
  }, 2000);
}
function demoAck(id) {
  setTimeout(() => { demoAcked = true; onAck({ id, ok: 1, why: "acked" }); }, 400);
}

// ===== 10) เริ่มแอป =========================================================
function start() {
  document.title = CONFIG.TITLE;
  $("title").textContent = CONFIG.TITLE;
  $("valueName").textContent = CONFIG.VALUE_TH + " (" + CONFIG.UNIT + ")";
  $("device").textContent = DEVICE + " · " + PREFIX + " · " + BROKER.name;
  $("topics").textContent = "ฟัง " + T.tele + " และ " + T.ack + " · สั่งที่ " + T.cmd;
  $("ack").addEventListener("click", sendAck);
  $("notifyBtn").addEventListener("click", () => {
    if (!("Notification" in window)) { setMsg("เบราว์เซอร์นี้ไม่มีการแจ้งเตือน", "warn"); return; }
    Notification.requestPermission().then((p) => setMsg(p === "granted" ? "เปิดการแจ้งเตือนแล้ว" : "ไม่ได้อนุญาตการแจ้งเตือน", ""));
  });
  drawValue();
  setInterval(drawAge, 1000);
  connect();
  // service worker ทำงานได้เฉพาะ https หรือ http://localhost
  if ("serviceWorker" in navigator && window.isSecureContext) {
    navigator.serviceWorker.register("sw.js").catch(() => {});
  }
}

start();
