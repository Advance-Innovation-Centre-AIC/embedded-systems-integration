# reterminal_panel.py - จอหน้างาน: reTerminal ฟังค่าจาก Eva Kit แล้วบอกคนหน้างาน
# คาบ 07 (ใช้ต่อในคาบ 08) · คู่กับ eva_field_node.py บน Eva Kit
#
# ใช้กับ : reTerminal (จอ 853x480 เต็มจอ) และ BENTO Emulator
# แบบ API : ลอกรูปแบบจากตัวอย่างใน Example Explorer
#           tiny-tank (ui.Arc, ui.Panel เป็นไฟ, mqtt.connect/subscribe/
#           get_message, ป้าย SIM/LIVE, ต่อใหม่ทุก 10 วินาที, กริด 792x398)
#           rt-keys-was-pressed (ปุ่ม F1 ของ reTerminal ด้วย gpio.button)
# ทำอะไร : subscribe bento/<ชื่อผู้ใช้>/eva-<โต๊ะ>/field แสดงระดับ % และปุ่มเรียก
#           ค่าไม่มาเกิน 6 วินาที = ป้าย "ข้อมูลขาด" ห้ามโชว์ค่าเก่าเหมือนปกติ
#           แตะ "รับทราบ" หรือกด F1 = ส่ง {"ack": n} ไป bento/<ชื่อผู้ใช้>/eva-<โต๊ะ>/ack
# MQTT   : broker.bentoedge.com พอร์ต 1884 ไม่เข้ารหัส เพราะโมดูล mqtt ของ reTerminal ไม่มี TLS
#           คำเตือน: พอร์ตนี้ส่งรหัสผ่านแบบไม่เข้ารหัส ใช้เฉพาะรหัสห้องเรียนบนบัตร
#           ห้ามใช้รหัสส่วนตัว และอย่าต่อบน Wi-Fi สาธารณะที่ไม่ไว้ใจ

import time, json, ui
try:
    import mqtt
except ImportError:          # บอร์ดนี้ไม่มี MQTT: ค่าจำลองตลอด
    mqtt = None
try:
    import gpio
except ImportError:          # ไม่มีปุ่มจริง: ใช้ปุ่มบนจออย่างเดียว
    gpio = None

# ---- 1) ตั้งค่า (แก้ได้) ----
BROKER = "broker.bentoedge.com"  # โบรกเกอร์ห้องเรียน (ว่าง = SIM ไม่ต่อใคร)
BROKER_PORT = 1884           # 1884 = ไม่เข้ารหัส (reTerminal ไม่มี TLS)
PREFIX = "bento/"            # ต่อท้ายด้วยชื่อผู้ใช้ของเราตอนรัน (bento/<ชื่อผู้ใช้>/)
DESK = "00"                  # เลขโต๊ะของ Eva Kit ที่จะฟัง (2 หลัก)
LOW, HIGH = 20, 80           # ต่ำกว่า LOW หรือสูงกว่า HIGH = เตือน
STALE_MS = 6000              # ไม่มีค่าใหม่นานเท่านี้ = ข้อมูลขาด
RETRY_MS = 10000             # ต่อไม่ได้: ลองใหม่ทุก 10 วินาที
# ---- โบรกเกอร์ห้องเรียน (ทางหลัก ดู tracks/CLASS_BROKER_th.md) ----
# True = ชื่อผู้ใช้ (จาก /me) กับรหัสผ่าน (บนบัตร) พิมพ์บนจอตอนรัน ไม่เก็บลงไฟล์ และล้างรหัสออกจากหน่วยความจำหลังต่อติด
# (False = SIM ไม่ต่อใคร) reTerminal ยังไม่ได้ทดสอบเต็มชุด ที่วัดแล้วคือการต่อพอร์ต 1884 ด้วยชื่อผู้ใช้กับรหัสผ่าน
USE_CLASS_BROKER = True
# ใช้เฉพาะเมื่อพิมพ์บนจอไม่ได้ (ไม่มี ui.Keyboard หรือแป้นพิมพ์พิมพ์ตัวเลขไม่ได้ เช่น reTerminal runtime 2.3.5-1) ถ้าใส่ทั้งสองค่าไว้ โปรแกรมข้ามฟอร์มบนจอ ถ้าพิมพ์บนจอได้ปล่อยว่างไว้
# คำเตือน: ถ้าพิมพ์รหัสลงในไฟล์ ห้าม commit ห้ามส่งหรือแชร์ไฟล์ และต้องลบรหัสออกเมื่อเลิกคลาส
CLASS_USER = ""              # เช่น <ชื่อผู้ใช้> (พิมพ์เล็ก)
CLASS_PASSWORD = ""

EVA = "eva-" + DESK
CLIENT = "bento-esi-ret-" + DESK   # client id ต้องไม่ซ้ำใครในห้อง (ไม่เกิน 23 ไบต์)
T_FIELD = PREFIX + EVA + "/field"      # {"dev","n","level","call"}
T_ACK = PREFIX + EVA + "/ack"          # {"ack": n}

BG, CARD = 0x101C29, 0x182431           # พื้นจอ การ์ด (ธีมมืดหม่น)
T1, T2, T3 = 0xE7EBEF, 0xA5B2BD, 0x848E9C
OK, WARN, ALARM = 0x39BA84, 0xFFBA00, 0xFF4163
OFF_C = 0x5C6670

# ---- 2) ฮาร์ดแวร์ ----
F1 = None                    # ปุ่ม F1 ใต้จอ reTerminal (ปุ่มที่ 0)
if gpio is not None and hasattr(gpio, "num_buttons"):
    if gpio.num_buttons() > 0:
        F1 = gpio.button(0)


def f1_tapped():             # True ครั้งเดียวต่อการกดหนึ่งครั้ง
    if F1 is None or not hasattr(F1, "was_pressed"):
        return False
    return F1.was_pressed()


# ---- 3) ลอจิกตัดสินใจ (ตัดสินใจ) ----
def judge(level, fresh):
    """-> (คำ, สี) ที่คนหน้างานต้องเห็น"""
    if not fresh:
        return "ข้อมูลขาด ไปดูที่หน้างาน", WARN
    if level < LOW:
        return "ต่ำเกินเกณฑ์", ALARM
    if level > HIGH:
        return "สูงเกินเกณฑ์", ALARM
    return "ปกติ", OK


# ---- 4) หน้าจอ ----
if hasattr(ui, "mode"):
    ui.mode(ui.FULLSCREEN)
W, H = 792, 398
if hasattr(ui, "width"):
    W, H = ui.width(), ui.height()


def sx(v):                   # x บนกริด 792 เป็น x บนจอจริง
    return v * W // 792


def sy(v):                   # y บนกริด 398 เป็น y บนจอจริง
    return v * H // 398


# ---- โบรกเกอร์ห้องเรียน: พิมพ์ชื่อผู้ใช้กับรหัสผ่านบนจอ ----
CRED = {"user": CLASS_USER, "pw": CLASS_PASSWORD}
LOGIN_FAIL = "ต่อไม่ได้ รหัสผิดหรือไม่มีสิทธิ์ รันใหม่"   # ไม่เกิน 126 ไบต์ (ขีดจำกัด .text()) รหัสผิด ถูกเปลี่ยน หรือไม่มีสิทธิ์ แล้วรันใหม่เพื่อพิมพ์อีกครั้ง ไม่ลองซ้ำเอง


def ask_login():
    """ฟอร์มสองช่อง แป้นพิมพ์เดียว (รูปแบบเดียวกับตัวอย่าง aiot-s09-11) ไม่พิมพ์รหัสลงคอนโซล"""
    if CRED["pw"] or not (hasattr(ui, "Keyboard") and hasattr(ui, "Textarea")):
        return               # ใส่ค่าคงที่ไว้แล้ว หรือไม่มีแป้นพิมพ์: ใช้ค่าคงที่ข้างบน (ดูคำเตือน)
    ui.screen()
    ui.Panel(None, 0, 0, W, H, BG, BG, 0)
    ui.Label("บัญชีโบรกเกอร์ห้องเรียน", x=sx(24), y=sy(8), color=T1, value=28)
    ui.Label("ชื่อผู้ใช้", x=sx(24), y=sy(48), color=T2, value=20)
    ta_user = ui.Textarea(text="", x=sx(24), y=sy(72), w=sx(328), h=sy(88), color=T1)
    ui.Label("รหัสผ่าน", x=sx(384), y=sy(48), color=T2, value=20)
    ta_pw = ui.Textarea(text="", x=sx(384), y=sy(72), w=sx(304), h=sy(88), color=T1)
    ta_pw.prop(ui.PROP_PASSWORD, 1)      # โหมดดาว
    ta_user.listen("focused")
    ta_pw.listen("focused")
    kb = ui.Keyboard(x=sx(24), y=sy(176), w=sx(440), h=sy(192), color=T1)
    kb.bind(ta_user)
    kb.listen("ready", "cancel")
    go = ui.Button("เชื่อมต่อ", x=sx(496), y=sy(280), w=sx(192), h=sy(88), color=OK, value=24)
    fields = {ta_user.id(): ta_user, ta_pw.id(): ta_pw}
    while True:
        for ev in ui.poll():
            if ev["type"] == "focused" and ev["handle"] in fields:
                kb.bind(fields[ev["handle"]])
            elif ev["type"] == "clicked" and ev["handle"] == go.id():
                user = ta_user.text().strip().lower()
                pw = ta_pw.text().strip()
                if user and pw:
                    CRED["user"] = user
                    CRED["pw"] = pw
                    return
        time.sleep_ms(50)


if USE_CLASS_BROKER:
    ask_login()
    PREFIX = "bento/" + CRED["user"] + "/"
    T_FIELD = PREFIX + EVA + "/field"
    T_ACK = PREFIX + EVA + "/ack"
else:
    BROKER = ""              # ไม่ใช้โบรกเกอร์ห้องเรียน: SIM ไม่ต่อใคร


ui.screen()
ui.Panel(None, 0, 0, W, H, BG, BG, 0)
ui.Label("จอหน้างาน: ค่าจาก " + EVA, sx(100), sy(20), value=28, color=T1)
tag = ui.Label("SIM", sx(680), sy(24), value=20, color=WARN)
gauge = ui.Arc(None, sx(100), sy(80), sx(220), sx(220), 0x3A7BD5,
               0, 100, 0)
pct = ui.Label("--", sx(176), sy(160), value=28, color=T1)
ui.Label("ระดับ %", sx(170), sy(320), value=20, color=T2)
state = ui.Label("รอค่าแรก", sx(420), sy(80), value=28, color=T2)
lamp = ui.Panel(None, sx(420), sy(140), 40, 40, OFF_C, OFF_C, 20, 0)
word = ui.Label("ปุ่มเรียก: --", sx(480), sy(146), value=20, color=T1)
btn = ui.Button("รับทราบ", sx(420), sy(200), sx(240), sy(64),
                0x0079A5, value=20)
seen = ui.Label(" ", sx(420), sy(290), value=20, color=T3)
note = ui.Label(" ", sx(420), sy(330), value=20, color=T3)

# ---- 5) โปรแกรมหลัก ----
V = {"level": 50, "call": 0, "n": 0, "at": time.ticks_ms()}
L = {"link": False, "live": False, "acks": 0, "note": ""}   # note: wait / rx / lost = บรรทัดสถานะล่าง


def link():
    if mqtt is None or not BROKER:
        return
    if USE_CLASS_BROKER and not CRED["pw"]:
        note.text(LOGIN_FAIL)
        return
    try:
        # reTerminal ไม่มี TLS: ไม่ใส่ tls (พอร์ต 1884 ไม่เข้ารหัส)
        L["link"] = mqtt.connect(BROKER, BROKER_PORT, client_id=CLIENT,
                                 username=CRED["user"], password=CRED["pw"])
        if L["link"]:
            CRED["pw"] = ""      # ล้างรหัสออกจากหน่วยความจำหลังต่อติด
            mqtt.subscribe(T_FIELD)
            note.text("ต่อ broker แล้ว รอ " + EVA)
            L["note"] = "wait"
        elif USE_CLASS_BROKER:
            CRED["pw"] = ""      # รหัสผิด: ไม่ลองซ้ำ ให้พิมพ์ใหม่
            note.text(LOGIN_FAIL)
    except OSError:          # ต่อ broker ไม่ได้: SIM ต่อไป
        L["link"] = False
        if USE_CLASS_BROKER:
            CRED["pw"] = ""
            note.text(LOGIN_FAIL)


def check_link():            # ทุก 1 วินาที: ยังต่ออยู่ไหม
    if L["link"] and not mqtt.is_connected():
        L["link"] = False
        L["live"] = False
        L["note"] = ""
        note.text("broker หลุด จะลองใหม่")


def listen():
    if not L["link"]:
        return
    for i in range(6):       # อ่านข้อความที่ค้าง ไม่เกิน 6 ต่อรอบ
        m = mqtt.get_message()
        if not m:
            break
        try:
            d = json.loads(m[1])  # บอร์ด BENTO: json.loads รับ bytes ได้ (แบบ tiny-tank)
        except ValueError:   # ข้อความขาดหรือไม่ใช่ JSON: ข้ามไป
            continue
        if m[0] != T_FIELD or not isinstance(d, dict):
            continue
        lv = d.get("level")
        if isinstance(lv, (int, float)):
            V["level"] = int(lv)
            V["call"] = 1 if d.get("call") else 0
            V["n"] = d.get("n", 0)
            V["at"] = time.ticks_ms()
            L["live"] = True


def simulate():              # ยังไม่มีค่าจริง: Eva จำลอง
    V["level"] = (V["level"] + 3) % 100
    V["call"] = 1 if V["level"] > 90 else 0
    V["at"] = time.ticks_ms()


def acknowledge():
    L["acks"] += 1
    if L["live"] and L["link"]:
        try:
            mqtt.publish(T_ACK, json.dumps({"ack": L["acks"]}))
            note.text("ส่งรับทราบ #%d ไปที่ %s" % (L["acks"], EVA))
        except OSError:
            note.text("ส่งไม่ได้")
    else:
        note.text("จำลองอยู่ ไม่ได้ส่งจริง")


def draw():
    age = time.ticks_diff(time.ticks_ms(), V["at"])
    fresh = age < STALE_MS
    words, colour = judge(V["level"], fresh)
    if fresh:
        gauge.value(V["level"])
        pct.text("%d %%" % V["level"])
    else:
        gauge.value(0)       # ข้อมูลขาด: ล้างวงโค้งด้วย ไม่ให้ค่าเก่าดูเหมือนค่าปกติ
        pct.text("-- %")
    state.text(words)
    state.color(colour)
    lamp.color(ALARM if (fresh and V["call"]) else OFF_C)
    word.text("ปุ่มเรียก: มีคนกด" if V["call"] else "ปุ่มเรียก: ว่าง")
    seen.text("ค่าล่าสุดเมื่อ %d วินาทีก่อน" % (age // 1000))
    if L["link"]:            # บรรทัดล่างบอกตามที่รับค่าอยู่จริง เขียนใหม่เมื่อสถานะเปลี่ยนเท่านั้น (ข้อความรับทราบอยู่ต่อจนกว่าจะเปลี่ยน)
        want = "rx" if (L["live"] and fresh) else ("lost" if L["live"] else "wait")
        if want != L["note"]:
            L["note"] = want
            note.text({"rx": "รับค่าจาก " + EVA + " อยู่",
                       "lost": "ค่าขาด รอ " + EVA,
                       "wait": "ต่อ broker แล้ว รอ " + EVA}[want])
    if not L["live"]:
        tag.text("SIM")
        tag.color(WARN)
    elif fresh:
        tag.text("LIVE")
        tag.color(OK)
    else:
        tag.text("ขาด")
        tag.color(ALARM)


link()
t_draw = time.ticks_ms()
t_link = t_draw
while True:
    now = time.ticks_ms()
    if mqtt and BROKER and not L["link"]:
        if time.ticks_diff(now, t_link) >= RETRY_MS:
            t_link = now
            link()
    for e in ui.poll():
        if e["handle"] == btn.id() and e["type"] == "clicked":
            acknowledge()
    if f1_tapped():
        acknowledge()
    listen()
    if time.ticks_diff(now, t_draw) >= 1000:
        t_draw = now
        check_link()
        if not L["live"]:
            simulate()
        draw()
    time.sleep_ms(50)
