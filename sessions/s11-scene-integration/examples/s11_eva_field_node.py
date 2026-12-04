SCENE_IP = ""  # ใส่ IP ของเครื่องที่รัน BENTO Scene (ว่าง = SIM ไม่ต่อ)
BROKER = SCENE_IP
BROKER_PORT = 1884
PLC_HOST = SCENE_IP
PLC_PORT = 0  # คอร์สนี้ให้ reTerminal อ่าน PLC
PREFIX = "elder/"
# ^ 6 บรรทัดบน: เลือกทั้ง 6 บรรทัด แล้ววางทับด้วยกล่อง 5 บรรทัดจากแผง "ต่อบอร์ด" ของ BENTO Scene
#
# s11_eva_field_node.py - BENTO App ของ Eva Kit: อุปกรณ์หน้างานใน BENTO Scene
# คาบ 11 Embedded Systems Integration (ต้นแบบ v0)
#
# ทำอะไร   : อ่านค่า 1 ค่าจากบอร์ด (ลูกบิด POTEN แทนเซนเซอร์จริงของสาย)
#            ตัดสินระดับ ปกติ / เฝ้าระวัง / อันตราย แล้วส่งไป Scene
#            <PREFIX>dev/<ชื่อที่จับคู่>/telemetry  ทุก SEND_MS และทันทีเมื่อระดับเปลี่ยน
#            รับคำสั่งจาก <PREFIX>dev/<ชื่อที่จับคู่>/cmd แล้วตอบที่ .../ack
#            คำสั่งที่รับ: {"cmd":"ack","id":n} รับทราบเตือน
#                         {"cmd":"set","warn":n,"id":n} ตั้งเกณฑ์เฝ้าระวังใหม่ 10-90
# จับคู่    : บทบาท เซนเซอร์ (ส่งค่าอย่างเดียว) ไม่ต้องติ๊กหัวข้อ บอร์ดที่จับคู่ส่งและฟังได้
#            เฉพาะพื้นที่ของตัวเอง <PREFIX>dev/<ชื่อที่จับคู่>/... ออกนอกพื้นที่นี้ Scene ตัดทันที
#            reTerminal เห็นค่านี้ผ่านหน้า Mobile App ที่ส่งต่อบนโน้ตบุ๊ก Scene (ใบงานคาบ 11 ข้อ 4.1)
# ยังไม่มี Scene: ใช้ค่าจากลูกบิดตามปกติ แต่ไม่ต่อ broker ป้าย SIM สีเหลือง
# เปลี่ยนเป็นของสายตัวเอง: แก้ส่วน 1 (ชื่อค่า หน่วย เกณฑ์) และ read_value() ในส่วน 2
#
# อิงตัวอย่างใน Example Explorer (ใช้ API ตามนี้):
#   hmi-elder-care-scene-basic  5 บรรทัด, link(), listen(), ui.Button + ui.poll()
#   hmi-ai-machine-vibration    mqtt.paired()["device_id"] = ชื่อที่จับคู่
#   aiot-s10-08-real-sensor-leaves-the-board  sensors.snapshot()["pot"]["percent"]
#   aiot-s10-04-subscribe-command             รับคำสั่ง JSON แล้วตรวจก่อนทำ
#
# SECURITY: ความปลอดภัย / Security
# - ไม่มีรหัสผ่านหรือรหัส Wi-Fi ในไฟล์นี้ บอร์ดต่อ Wi-Fi จากการ์ด Wi-Fi Setting
#   และจับคู่กับ Scene ด้วย mqtt.pair ที่ TERMINAL
#   No password or Wi-Fi key in this file.
#   Pair the board with mqtt.pair.
# - รับเฉพาะคำสั่งที่รู้จัก ตรวจช่วงค่าก่อนทำ คำสั่งอื่นตอบ ok 0 และไม่ทำอะไร
#   Accept only known commands, check ranges first, refuse the rest.
# - บอร์ดนี้เตือนคนเท่านั้น ไม่สั่งเครื่องจักรหรืออุปกรณ์การแพทย์ใด ๆ
#   This board only warns people.
#   It never drives a machine or a medical device.
# - สาธิตการสอน ไม่ใช่ระบบความปลอดภัยหรืออุปกรณ์การแพทย์จริง
#   Teaching demo only.
import time, json, ui
import sensors
try:
    import mqtt
except ImportError:          # บอร์ดนี้ไม่มี MQTT: ค่าจากบอร์ดอย่างเดียว
    mqtt = None

# ---- โบรกเกอร์ห้องเรียน (ทางเลือกของคาบนี้ ดู tracks/CLASS_BROKER_th.md) ----
# False = จับคู่กับ Scene ตามเดิม (SCENE_IP) · True = ต่อ broker.bentoedge.com ด้วย TLS พอร์ต 8886
# ชื่อผู้ใช้ (จาก /me) กับรหัสผ่าน (บนบัตร) พิมพ์บนจอตอนรัน ไม่เก็บลงไฟล์ และล้างรหัสออกจากหน่วยความจำหลังต่อติด
# ทดสอบใน BENTO Emulator แล้ว 4 ธ.ค. (ต่อผ่าน WebSocket ไม่ได้ผ่าน TLS พอร์ต 8886) ไฟล์นี้ทั้งไฟล์ยังไม่ได้ทดสอบบนบอร์ดจริง
# บรรทัดต่อ TLS ทดสอบบน Eva Kit จริงแล้ว (ไฟล์คาบ 7) ต้องเฟิร์มแวร์ Eva Kit 1.13.4 ขึ้นไป
USE_CLASS_BROKER = False
# ใช้เฉพาะเมื่อพิมพ์บนจอไม่ได้ ถ้าใส่ทั้งสองค่าไว้ โปรแกรมข้ามฟอร์ม ถ้าพิมพ์บนจอได้ปล่อยว่างไว้
# คำเตือน: ถ้าพิมพ์รหัสลงในไฟล์ ห้าม commit ห้ามส่งหรือแชร์ไฟล์ และต้องลบรหัสออกเมื่อเลิกคลาส
CLASS_USER = ""              # ชื่อผู้ใช้ตามที่หน้า /me แสดง (พิมพ์เล็ก)
CLASS_PASSWORD = ""
CRED = {"user": CLASS_USER, "pw": CLASS_PASSWORD}
LOGIN_FAIL = "ต่อไม่ได้ รหัสผิดหรือไม่มีสิทธิ์ รันใหม่"   # ไม่เกิน 126 ไบต์ (ขีดจำกัด .text()) ลองครั้งเดียวต่อหนึ่งรหัสที่พิมพ์


def ask_login():
    """ฟอร์มสองช่อง แป้นพิมพ์เดียว ไม่พิมพ์รหัสลงคอนโซล"""
    if CRED["pw"] or not (hasattr(ui, "Keyboard") and hasattr(ui, "Textarea")):
        return               # ใส่ค่าคงที่ไว้แล้ว หรือไม่มีแป้นพิมพ์: ใช้ค่าคงที่ข้างบน (ดูคำเตือน)
    ui.screen()
    ui.Label("บัญชีโบรกเกอร์ห้องเรียน", x=24, y=8, color=0xE8EAED, value=28)
    ui.Label("ชื่อผู้ใช้", x=24, y=48, color=0x9AA3AF, value=20)
    ta_user = ui.Textarea(text="", x=24, y=72, w=328, h=88, color=0xE8EAED)
    ui.Label("รหัสผ่าน", x=384, y=48, color=0x9AA3AF, value=20)
    ta_pw = ui.Textarea(text="", x=384, y=72, w=304, h=88, color=0xE8EAED)
    ta_pw.prop(ui.PROP_PASSWORD, 1)      # โหมดดาว
    ta_user.listen("focused")
    ta_pw.listen("focused")
    kb = ui.Keyboard(x=24, y=176, w=440, h=192, color=0xE8EAED)
    kb.bind(ta_user)
    kb.listen("ready", "cancel")
    go = ui.Button("เชื่อมต่อ", x=496, y=280, w=192, h=88, color=0x30A46C, value=24)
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
    BROKER = "broker.bentoedge.com"
    BROKER_PORT = 8886
    PREFIX = "bento/" + CRED["user"] + "/elder/"   # หัวข้อเต็ม bento/<ชื่อผู้ใช้>/elder/dev/<ชื่อบอร์ด>/...
if not BROKER:  # SCENE_IP ว่าง: ไม่ต่อ (IP ที่ไม่มีอยู่ทำบอร์ดค้าง)
    print("ตั้งค่า SCENE_IP ก่อน / Set SCENE_IP first")


# ---- 1) ตั้งค่า (แก้ได้) ----
DEVICE = "eva-07"            # ชื่อบอร์ดของฉัน (ใช้เลขโต๊ะ ห้ามใช้ชื่อจริงหรือรหัสประจำตัว)
CLIENT = PREFIX[:-1] + "-" + DEVICE   # เช่น elder-eva-07 (ไม่เกิน 23 ตัว)
VALUE_KEY = "level"          # ชื่อคีย์ใน JSON ตัวพิมพ์เล็ก เช่น level vib_rms do_mgl
VALUE_TH = "ค่าที่วัด"         # ชื่อบนจอ ใช้คำของหน้างาน
UNIT = "%"
WARN_AT = 70                 # ถึงค่านี้ = เฝ้าระวัง
ALARM_AT = 85                # ถึงค่านี้ = อันตราย
HYST = 5                     # ต้องลดต่ำกว่าเกณฑ์ HYST หน่วยก่อนจึงลดระดับ (hysteresis)
ALARM_NAME = "value_high"    # ชื่อคำเตือนที่ส่ง ตัวพิมพ์เล็ก ไม่มีวรรค
LOOP_MS = 100                # อ่านจอและ MQTT ทุก 0.1 วินาที (ช่องรับข้อความมีช่องเดียว)
READ_MS = 500                # อ่านค่าทุก 0.5 วินาที
SEND_MS = 5000               # ส่งค่าทุก 5 วินาที (และทันทีเมื่อระดับเปลี่ยน)
RETRY_MS = 10000             # ต่อ broker ไม่ได้: ลองใหม่ทุก 10 วินาที
MAX_B = 255                  # ข้อความถึง Scene ยาวไม่เกิน 255 ไบต์

LEVEL_TH = ("ปกติ", "เฝ้าระวัง", "อันตราย")
BG, CARD, T1, T2 = 0x101018, 0x181C21, 0xE7EFF7, 0x9CA6B5
OK, WARN, ALARM, SIM_C = 0x39BA84, 0xF7B642, 0xF7615A, 0xFFB020
LEVEL_C = (OK, WARN, ALARM)

V = {"value": None, "level": 0, "acked": True, "warn": WARN_AT}
L = {"on": False, "live": False, "try": 0, "seq": 0, "sent": 0,
     "who": DEVICE, "bad": 0}
T = {}                       # ชื่อหัวข้อ สร้างใหม่เมื่อรู้ชื่อที่จับคู่


def make_topics(who):        # พื้นที่ของบอร์ดเอง PREFIX + dev/<ชื่อที่จับคู่>/ (ส่งนอกนี้ Scene ตัด)
    base = PREFIX + "dev/" + who + "/"
    T["tele"] = base + "telemetry"   # บอร์ดส่ง: ค่า ระดับ คำเตือน
    T["cmd"] = base + "cmd"          # บอร์ดรับ: คำสั่งจาก Mobile App (รวมคำสั่งของ reTerminal ที่แอปส่งต่อมา)
    T["ack"] = base + "ack"          # บอร์ดส่ง: ผลของคำสั่ง (id เดียวกับคำสั่ง)


make_topics(DEVICE)
if not USE_CLASS_BROKER and len(CLIENT) > 23:   # โหมดโบรกเกอร์ห้องเรียนไม่ใช้ CLIENT
    print("CLIENT ยาวเกิน 23 ตัว ย่อ DEVICE / CLIENT longer than 23")


# ---- 2) ฮาร์ดแวร์ ----
def read_value():  # ค่าจริงจากบอร์ด 0-100 หรือ None ถ้ารอบนี้อ่านไม่ได้
    try:
        snap = sensors.snapshot()
    except OSError:
        return None
    if "pot" in snap:        # ลูกบิด POTEN แทนเซนเซอร์ของสาย (บน Emulator หมุนที่แผง HW)
        return snap["pot"]["percent"]
    return None


# ---- 3) ลอจิกตัดสินใจ (ตัดสินใจ) : ไม่แตะฮาร์ดแวร์ ไม่แตะ MQTT ----
def judge(v, old, warn_at):  # ระดับใหม่ 0/1/2 พร้อม hysteresis
    if v is None:
        return old
    if v >= ALARM_AT:
        return 2
    if old == 2 and v > ALARM_AT - HYST:
        return 2
    if v >= warn_at:
        return 1
    if old >= 1 and v > warn_at - HYST:
        return 1
    return 0


def alarms(level, acked):    # รายการคำเตือนที่ส่ง (ภารกิจและ reTerminal อ่านชื่อนี้)
    if level == 2 and not acked:
        return [ALARM_NAME]
    return []


def handle(d):  # คำสั่ง JSON -> (ok, เหตุผล) ตรวจก่อนทำทุกครั้ง
    c = d.get("cmd")
    if c == "ack":
        V["acked"] = True
        return 1, "acked"
    if c == "set":
        w = d.get("warn")
        if type(w) is int and 10 <= w <= 90 and w < ALARM_AT:
            V["warn"] = w
            return 1, "warn=%d" % w
        return 0, "warn 10-90 only"
    return 0, "unknown cmd"


# ---- 4) หน้าจอ ----
ui.screen()
ui.Panel(x=0, y=0, w=800, h=480, color=BG, min=BG, max=1, value=1)
head = ui.Label("อุปกรณ์หน้างาน " + DEVICE, x=20, y=12, color=T1, value=24)
tag = ui.Label("SIM", x=700, y=12, color=SIM_C, value=24)
ui.Panel(x=20, y=56, w=360, h=180, color=CARD, min=T2, max=12, value=1)
ui.Label(VALUE_TH + " (" + UNIT + ")", x=36, y=66, color=T2, value=20)
seg = ui.Seg7(text="--", x=36, y=100, w=220, h=96, color=OK)
ui.Panel(x=400, y=56, w=380, h=180, color=CARD, min=T2, max=12, value=1)
lamp = ui.Led(x=416, y=70, w=40, h=40, color=ALARM, value=0)  # ติด = มีเตือน
state = ui.Label("ยังไม่มีข้อมูล / No data yet", x=468, y=76, color=T1, value=24)
rule = ui.Label("", x=416, y=128, color=T2, value=20)
ack_btn = ui.Button("รับทราบเตือน", 416, 168, 340, 52, CARD, value=20)
topic_lbl = ui.Label(T["tele"], x=20, y=256, color=T2, value=20)
link_lbl = ui.Label("BENTO App: ยังไม่ต่อ Scene", x=20, y=288, color=T2, value=20)
note = ui.Label(" ", x=20, y=320, color=T2, value=20)
SHOWN = {}


def show(w, key, s):  # เขียนจอเฉพาะเมื่อเปลี่ยน
    if SHOWN.get(key) != s:
        SHOWN[key] = s
        w.text(s)


def tint(w, key, c):
    if SHOWN.get(key) != c:
        SHOWN[key] = c
        w.color(c)


def draw():
    lv = V["level"]
    if V["value"] is None:
        show(state, "st", "ยังไม่มีข้อมูล / No data yet")
        return
    show(seg, "seg", "%d" % V["value"])
    tint(seg, "segc", LEVEL_C[lv])
    on = 1 if lv > 0 else 0
    if SHOWN.get("lamp") != on:      # Led: สีตั้งตอนสร้าง เปลี่ยนแค่ติด/ดับ
        SHOWN["lamp"] = on
        lamp.value(on)
    text = LEVEL_TH[lv]
    if lv == 2 and V["acked"]:
        text = text + " (รับทราบแล้ว)"
    show(state, "st", text)
    show(rule, "rule", "เฝ้าระวัง %d - อันตราย %d %s" % (V["warn"], ALARM_AT, UNIT))
    if L["live"]:
        show(tag, "tag", "LIVE")
        tint(tag, "tagc", OK)
        where = "ต่อ broker ห้องเรียนแล้ว" if USE_CLASS_BROKER else "BENTO App: ต่อ Scene แล้ว"
        show(link_lbl, "link", "%s ส่ง %d ครั้ง" % (where, L["sent"]))
    else:
        show(tag, "tag", "SIM")
        tint(tag, "tagc", SIM_C)


# ---- 5) โปรแกรมหลัก ----
def link():  # ต่อ broker (ไม่ติด: ลองใหม่ทุก RETRY_MS)
    if mqtt is None or not BROKER:
        return
    if L["on"]:
        L["on"] = mqtt.is_connected()
        if not L["on"]:      # หลุด: รอ RETRY_MS ก่อนลองใหม่
            L["live"] = False
            L["try"] = time.ticks_ms()
        return
    if time.ticks_diff(time.ticks_ms(), L["try"]) < RETRY_MS:
        return
    L["try"] = time.ticks_ms()
    show(link_lbl, "link", "...ต่อ " + BROKER)  # connect บล็อกได้
    try:
        # จับคู่แล้ว: บอร์ดเข้าระบบด้วยชื่อที่จับคู่ และหัวข้อใช้ชื่อนั้น
        if USE_CLASS_BROKER:
            if not CRED["pw"]:       # ลองแล้วหรือหลุดแล้ว: ไม่ลองซ้ำเอง ให้รันใหม่แล้วพิมพ์อีกครั้ง
                show(note, "note", LOGIN_FAIL)
                return
            # รูปแบบที่ทดสอบแล้ว: tls เป็นคีย์เวิร์ดอย่างเดียว (ทางสำรองพอร์ต 1884: BROKER_PORT = 1884 และลบ tls=True)
            L["on"] = mqtt.connect(broker=BROKER, port=BROKER_PORT,
                                   username=CRED["user"], password=CRED["pw"], tls=True)
            CRED["pw"] = ""          # ล้างรหัสออกจากหน่วยความจำ
            if not L["on"]:
                show(note, "note", LOGIN_FAIL)
        else:
            p = hasattr(mqtt, "paired") and mqtt.paired()
            link_id = None if p else CLIENT
            if p and type(p) is dict and p.get("device_id"):
                L["who"] = p["device_id"]
                make_topics(L["who"])
                show(head, "head", "อุปกรณ์หน้างาน " + L["who"])   # หัวจอบอกชื่อที่จับคู่จริง
                show(topic_lbl, "topic", T["tele"])
            # จับคู่ตอน Scene เปิด TLS: tls_port ไม่ใช่ 0 ต้องต่อ TLS เสมอ
            # (ต้องใช้ Eva Kit 1.13.2 ขึ้นไป Scene 0.6.7 ไม่รับรุ่นเก่ากว่าที่จับคู่ตอนโหมด TLS ของโบรกเกอร์เปิด)
            # (ใช้ host พอร์ต และ CA จากที่จับคู่ ห้ามส่งรหัสทางพอร์ตธรรมดา)
            if type(p) is dict and p.get("tls_port"):
                L["on"] = mqtt.connect(tls=True)
            else:
                L["on"] = mqtt.connect(BROKER, BROKER_PORT, client_id=link_id)
        if L["on"]:
            mqtt.subscribe(T["cmd"])   # หัวข้อเดียว ไม่ใช้ wildcard
            listen()
            L["live"] = True
            send(True)
    except OSError:          # ไม่มี Wi-Fi หรือ broker ไม่ตอบ
        L["on"] = False
        L["live"] = False
        if USE_CLASS_BROKER:
            CRED["pw"] = ""      # ลองครั้งเดียวต่อหนึ่งรหัส
            show(note, "note", LOGIN_FAIL)
    except ValueError:       # tls=True ใช้ได้เฉพาะกับ Scene ที่จับคู่ไว้
        L["on"] = False
        L["live"] = False
        show(note, "note", "TLS ใช้ได้หลังจับคู่กับ Scene เท่านั้น")


def publish(topic, obj):  # ส่งเมื่อมีลิงก์ และยาวไม่เกิน MAX_B
    if not L["on"]:
        return False
    s = json.dumps(obj)
    if len(s) > MAX_B:
        show(note, "note", "ไม่ส่ง: ข้อความยาวเกิน %d B" % MAX_B)
        return False
    try:
        mqtt.publish(topic, s)
        return True
    except OSError:
        L["on"] = False
        L["live"] = False
        return False


def send(now_too):  # ส่งค่าจริงเท่านั้น ยังไม่มีค่าแรก = ไม่ส่ง
    if not L["live"] or V["value"] is None:
        return
    L["seq"] += 1
    msg = {"dev": L["who"], "seq": L["seq"], VALUE_KEY: V["value"],
           "lvl": V["level"], "alarms": alarms(V["level"], V["acked"])}
    if publish(T["tele"], msg):
        L["sent"] += 1


def listen():  # อ่านข้อความที่ค้าง ไม่เกิน 4 ต่อรอบ
    if not L["on"]:
        return
    for i in range(4):
        try:
            m = mqtt.get_message()
        except OSError:
            L["on"] = False
            return
        if m is None:
            return
        try:
            d = json.loads(m[1])
        except ValueError:   # ไม่ใช่ JSON: ไม่ทำอะไร
            L["bad"] += 1
            continue
        if type(d) is dict and m[0] == T["cmd"]:
            ok, why = handle(d)
            cid = d.get("id")
            if type(cid) is not int:
                cid = 0
            publish(T["ack"], {"id": cid, "ok": ok, "why": why})
            show(note, "note", "คำสั่ง #%d: %s" % (cid, why))
            send(True)


def local_ack():  # แตะบนจอ: รับทราบที่ตัวเครื่อง
    V["acked"] = True
    show(note, "note", "รับทราบที่เครื่อง")
    send(True)


start = time.ticks_ms()
read_at = start - READ_MS
sent_at = start
while True:
    for e in ui.poll():
        if e["type"] == "clicked" and e["handle"] == ack_btn.id():
            local_ack()
    link()
    listen()
    now = time.ticks_ms()
    if time.ticks_diff(now, read_at) >= READ_MS:
        read_at = now
        v = read_value()
        if v is not None:
            V["value"] = int(v)
        old = V["level"]
        V["level"] = judge(V["value"], old, V["warn"])
        if V["level"] == 2 and old < 2:
            V["acked"] = False           # อันตรายรอบใหม่ ต้องมีคนรับทราบใหม่
        if V["level"] != old:
            send(True)                   # ระดับเปลี่ยน: ส่งทันที
            sent_at = now
        draw()
    if time.ticks_diff(now, sent_at) >= SEND_MS:
        sent_at = now
        send(False)
    time.sleep_ms(LOOP_MS)
