# eva_field_node.py - อุปกรณ์ภาคสนาม: Eva Kit วัดค่าแล้วส่งให้จอหน้างาน
# คาบ 07 (ใช้ต่อในคาบ 08) · คู่กับ reterminal_panel.py บน reTerminal
#
# ใช้กับ : Eva Kit (เฟิร์มแวร์ BENTO สำหรับ Eva Kit (MicroPython))
# แบบ API : ลอกรูปแบบจากตัวอย่างใน Example Explorer
#           aiot-s10-08-real-sensor-leaves-the-board (snapshot + publish)
#           aiot-s12-03-reconnect-backoff (wifi.is_connected + ต่อใหม่)
#           aiot-s09-04-ping-two-targets (wifi.ping คืน ms หรือ -1)
#           tiny-tank (get_message + json.loads ในกรอบ try)
# ทำอะไร : ลูกบิด POTEN = ระดับ (%) ของหน้างาน เช่น น้ำในถัง ดินชื้น
#           แตะแผ่นสัมผัส = ปุ่มเรียก ส่ง JSON ไป bento/<ชื่อผู้ใช้>/eva-<โต๊ะ>/field
#           ส่งทุก 2 วินาที และส่งทันทีเมื่อปุ่มเรียกเปลี่ยน
#           ฟังคำว่า "รับทราบ" จากจอหน้างานที่ bento/<ชื่อผู้ใช้>/eva-<โต๊ะ>/ack
# Wi-Fi  : บอร์ดต่อ Wi-Fi จากการตั้งค่าของบอร์ดเอง ไม่มีชื่อวงหรือรหัสในไฟล์นี้
# Broker : broker.bentoedge.com ต่อแบบเข้ารหัส (TLS) พอร์ต 8886 ด้วยบัญชีของตัวเองจาก https://broker.bentoedge.com/me
#           ต้องเฟิร์มแวร์ Eva Kit 1.13.4 ขึ้นไป ถ้าเก่ากว่านั้นใช้ทางสำรอง: พอร์ต 1884 และลบ tls=True (ไม่เข้ารหัส ใช้รหัสห้องเรียนเท่านั้น)
# ระวัง  : ห้ามส่งข้อมูลจริงหรือข้อมูลส่วนตัว ห้ามพิมพ์รหัสผ่านลงในไฟล์นี้

import json
import time
import ui
import gpio
import sensors
try:
    import wifi
except ImportError:          # บอร์ดนี้ไม่มี wifi: ทำงานแบบ SIM
    wifi = None
try:
    import mqtt
except ImportError:          # บอร์ดนี้ไม่มี MQTT: ทำงานแบบ SIM
    mqtt = None

# ---- 1) ตั้งค่า (แก้ได้) ----
BROKER = "broker.bentoedge.com"  # โบรกเกอร์ห้องเรียน (ว่าง = SIM ไม่ต่อใคร)
BROKER_PORT = 8886           # 8886 = เข้ารหัส TLS (ทางหลัก) · ทางสำรองไม่เข้ารหัส = 1884
PREFIX = "bento/"            # ต่อท้ายด้วยชื่อผู้ใช้ของเราตอนรัน (bento/<ชื่อผู้ใช้>/)
DESK = "00"                  # เลขโต๊ะของฉัน 2 หลัก (ห้ามใช้ชื่อจริงหรือรหัสประจำตัว)
PING_FIRST = True            # ทดสอบก่อนต่อ เฉพาะ BROKER ที่เป็นเลข IP
READ_MS = 200                # วัดถี่ได้ ไม่กวนใคร
SEND_MS = 2000               # ส่งห่าง broker จำกัดความเร็วต่อการเชื่อมต่อ
RETRY_MS = 10000             # ต่อไม่ได้: ลองใหม่ทุก 10 วินาที
ACK_LED = 2                  # ไฟบนบอร์ดที่ติดเมื่อจอหน้างานรับทราบ
ACK_SHOW_MS = 3000           # ไฟรับทราบติดนานเท่าไร
# ---- โบรกเกอร์ห้องเรียน (ทางหลัก ดู tracks/CLASS_BROKER_th.md) ----
# True = ชื่อผู้ใช้ (จาก /me) กับรหัสผ่าน (บนบัตร) พิมพ์บนจอตอนรัน ไม่เก็บลงไฟล์ และล้างรหัสออกจากหน่วยความจำหลังต่อติด
# (False = SIM ไม่ต่อใคร) ทดสอบบน Eva Kit จริงแล้ว (4 ธ.ค. เฟิร์มแวร์ 1.13.4 TLS พอร์ต 8886): ต่อได้ ส่งค่าทุก 2 วินาที รหัสผิดลองครั้งเดียวแล้วขึ้นข้อความ ส่วนฟอร์มพิมพ์บัญชีบนจอยังไม่ได้ทดสอบบนบอร์ด
USE_CLASS_BROKER = True
# ใช้เฉพาะเมื่อพิมพ์บนจอไม่ได้ (ไม่มี ui.Keyboard หรือแป้นพิมพ์พิมพ์ตัวเลขไม่ได้ เช่น reTerminal runtime 2.3.5-1) ถ้าใส่ทั้งสองค่าไว้ โปรแกรมข้ามฟอร์มบนจอ ถ้าพิมพ์บนจอได้ปล่อยว่างไว้
# คำเตือน: ถ้าพิมพ์รหัสลงในไฟล์ ห้าม commit ห้ามส่งหรือแชร์ไฟล์ และต้องลบรหัสออกเมื่อเลิกคลาส
CLASS_USER = ""              # เช่น <ชื่อผู้ใช้> (พิมพ์เล็ก)
CLASS_PASSWORD = ""

DEVICE = "eva-" + DESK
T_FIELD = PREFIX + DEVICE + "/field"   # Eva -> จอ
T_ACK = PREFIX + DEVICE + "/ack"       # จอ -> Eva

COL_TEXT, COL_DIM = 0xE8EAED, 0x9AA3AF
COL_CARD = 0x171B22
COL_OK, COL_WARN, COL_BAD = 0x30A46C, 0xF5A623, 0xE5484D


# ---- 2) ฮาร์ดแวร์ ----
def read_field():
    """-> (level 0-100, call 0/1) หรือ None ถ้ารอบนี้ยังไม่มีค่า"""
    try:
        s = sensors.snapshot()   # ค่าทุกเซนเซอร์จากเวลาเดียวกัน
    except OSError:              # ช่วงแรกหลังรีเซ็ตยังไม่พร้อม เป็นเรื่องปกติ
        return None
    if "pot" not in s:
        return None
    level = int(s["pot"]["percent"])
    call = 0
    if "capsense" in s:
        c = s["capsense"]
        call = 1 if (c["btn0"] or c["btn1"]) else 0
    return level, call


def ack_light(on):
    if on:
        gpio.led(ACK_LED).on()
    else:
        gpio.led(ACK_LED).off()


# ---- 3) ลอจิกตัดสินใจ (ตัดสินใจ) ----
def need_send(now, last_at, call, last_call):
    # ส่งเมื่อปุ่มเรียกเปลี่ยน (เหตุการณ์) หรือครบรอบ (บอกว่ายังอยู่)
    if call != last_call:
        return True
    return time.ticks_diff(now, last_at) >= SEND_MS


def ip_ok():
    # ทดสอบเลข IP ก่อน: IP ผิดทำให้ MQTT ค้างนาน · ชื่อโฮสต์ไม่ ping (หลายเครื่องไม่ตอบ ping)
    if not PING_FIRST or wifi is None or not BROKER.replace(".", "").isdigit():
        return True
    try:
        return wifi.ping(BROKER, 2000) >= 0   # -1 = ไม่ตอบ
    except ValueError:           # ชื่อโฮสต์ ping ไม่ได้: ข้ามไปต่อเลย
        return True


# ---- โบรกเกอร์ห้องเรียน: พิมพ์ชื่อผู้ใช้กับรหัสผ่านบนจอ ----
CRED = {"user": CLASS_USER, "pw": CLASS_PASSWORD}
LOGIN_FAIL = "ต่อไม่ได้ รหัสผิดหรือไม่มีสิทธิ์ รันใหม่"   # ไม่เกิน 126 ไบต์ (ขีดจำกัด .text()) รหัสผิด ถูกเปลี่ยน หรือไม่มีสิทธิ์ แล้วรันใหม่เพื่อพิมพ์อีกครั้ง ไม่ลองซ้ำเอง


def ask_login():
    """ฟอร์มสองช่อง แป้นพิมพ์เดียว (รูปแบบเดียวกับตัวอย่าง aiot-s09-11) ไม่พิมพ์รหัสลงคอนโซล"""
    if CRED["pw"] or not (hasattr(ui, "Keyboard") and hasattr(ui, "Textarea")):
        return               # ใส่ค่าคงที่ไว้แล้ว หรือไม่มีแป้นพิมพ์: ใช้ค่าคงที่ข้างบน (ดูคำเตือน)
    ui.screen()
    ui.Label("บัญชีโบรกเกอร์ห้องเรียน", x=24, y=8, color=COL_TEXT, value=28)
    ui.Label("ชื่อผู้ใช้", x=24, y=48, color=COL_DIM, value=20)
    ta_user = ui.Textarea(text="", x=24, y=72, w=328, h=88, color=COL_TEXT)
    ui.Label("รหัสผ่าน", x=384, y=48, color=COL_DIM, value=20)
    ta_pw = ui.Textarea(text="", x=384, y=72, w=304, h=88, color=COL_TEXT)
    ta_pw.prop(ui.PROP_PASSWORD, 1)      # โหมดดาว
    ta_user.listen("focused")
    ta_pw.listen("focused")
    kb = ui.Keyboard(x=24, y=176, w=440, h=192, color=COL_TEXT)
    kb.bind(ta_user)
    kb.listen("ready", "cancel")
    go = ui.Button("เชื่อมต่อ", x=496, y=280, w=192, h=88, color=COL_OK, value=24)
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
    T_FIELD = PREFIX + DEVICE + "/field"
    T_ACK = PREFIX + DEVICE + "/ack"
else:
    BROKER = ""              # ไม่ใช้โบรกเกอร์ห้องเรียน: SIM ไม่ต่อใคร


# ---- 4) หน้าจอ ----
ui.screen()
ui.Label("อุปกรณ์ภาคสนาม " + DEVICE, x=20, y=12, color=COL_TEXT, value=24)
led_link = ui.Led(x=606, y=12, w=18, h=18, color=COL_OK, value=0)
lbl_link = ui.Label("SIM", x=636, y=8, color=COL_WARN, value=20)
ui.Panel(x=20, y=56, w=320, h=150, color=COL_CARD, min=COL_DIM, max=12,
         value=1)
ui.Label("ระดับ (ลูกบิด POTEN)", x=36, y=68, color=COL_DIM, value=20)
seg_level = ui.Seg7(text="--", x=36, y=100, w=200, h=80, color=COL_TEXT)
ui.Panel(x=360, y=56, w=312, h=150, color=COL_CARD, min=COL_DIM, max=12,
         value=1)
ui.Label("ปุ่มเรียก (แผ่นสัมผัส)", x=376, y=68, color=COL_DIM, value=20)
led_call = ui.Led(x=376, y=110, w=48, h=48, color=COL_BAD, value=0)
lbl_call = ui.Label("ว่าง", x=440, y=120, color=COL_TEXT, value=24)
lbl_topic = ui.Label(T_FIELD, x=20, y=224, color=COL_DIM, value=20)
lbl_sent = ui.Label("ส่งแล้ว 0 ครั้ง", x=20, y=256, color=COL_TEXT, value=20)
lbl_ack = ui.Label(" ", x=20, y=288, color=COL_OK, value=20)
lbl_note = ui.Label(" ", x=20, y=330, color=COL_DIM, value=20)
ui.poll()


def show_link(state):        # SIM / LIVE / LOST บนจอเสมอ
    led_link.value(1 if state == "LIVE" else 0)
    lbl_link.text(state)
    lbl_link.color(COL_OK if state == "LIVE" else COL_WARN)


# ---- 5) โปรแกรมหลัก ----
L = {"on": False, "tried": 0, "n": 0, "ack_at": 0, "acked": False}


def link():
    if mqtt is None or not BROKER:
        show_link("SIM")
        lbl_note.text("BROKER ว่าง = SIM ไม่ส่งจริง")
        return
    if USE_CLASS_BROKER and not CRED["pw"]:
        show_link("LOST")
        lbl_note.text(LOGIN_FAIL)
        return
    if wifi is not None and not wifi.is_connected():
        # บนบอร์ดจริงให้ต่อ Wi-Fi ที่การ์ด Wi-Fi Setting ก่อน ส่วนใน BENTO Emulator
        # จะรายงานว่าไม่มี Wi-Fi แต่ยังต่อ broker ได้ จึงลองต่อต่อไป ถ้าไม่ได้จะลองใหม่เอง
        lbl_note.text("ยังไม่ต่อ Wi-Fi: ตั้งที่การ์ด Wi-Fi Setting")
    if not ip_ok():
        lbl_note.text("ping " + BROKER + " ไม่ตอบ ตรวจ IP กับโค้ชก่อน")
        show_link("LOST")
        return
    lbl_note.text("กำลังต่อ " + BROKER)
    ui.poll()
    try:
        # รูปแบบที่ทดสอบแล้ว: tls เป็นคีย์เวิร์ดอย่างเดียว (ทางสำรองพอร์ต 1884: ลบ tls=True)
        ok = mqtt.connect(broker=BROKER, port=BROKER_PORT,
                          username=CRED["user"], password=CRED["pw"], tls=True)
        L["on"] = bool(ok) and mqtt.is_connected()
        if L["on"]:
            CRED["pw"] = ""      # ล้างรหัสออกจากหน่วยความจำหลังต่อติด
            mqtt.subscribe(T_ACK)
            show_link("LIVE")
            lbl_note.text("ต่อแล้ว ส่งทุก %d วินาที" % (SEND_MS // 1000))
        else:
            show_link("LOST")
            lbl_note.text("broker ปฏิเสธ ตรวจพอร์ตและ client id")
            if USE_CLASS_BROKER:
                CRED["pw"] = ""      # รหัสผิด: ไม่ลองซ้ำ ให้พิมพ์ใหม่
                lbl_note.text(LOGIN_FAIL)
    except OSError:
        L["on"] = False
        show_link("LOST")
        lbl_note.text("ต่อ broker ไม่ได้ จะลองใหม่ใน 10 วินาที")
        if USE_CLASS_BROKER:
            CRED["pw"] = ""
            lbl_note.text(LOGIN_FAIL)


def listen():
    if not L["on"]:
        return
    for i in range(6):           # อ่านข้อความที่ค้าง ไม่เกิน 6 ต่อรอบ
        try:
            m = mqtt.get_message()
        except OSError:
            L["on"] = False
            return
        if not m:
            return
        try:
            d = json.loads(m[1])  # บอร์ด BENTO: json.loads รับ bytes ได้ (แบบ tiny-tank)
        except ValueError:       # ไม่ใช่ JSON: ข้ามไป
            continue
        if m[0] == T_ACK and isinstance(d, dict):
            lbl_ack.text("จอหน้างานรับทราบแล้ว #%s" % d.get("ack", "?"))
            L["ack_at"] = time.ticks_ms()
            L["acked"] = True
            ack_light(True)


def send(level, call):
    payload = json.dumps({"dev": DEVICE, "n": L["n"] + 1,
                          "level": level, "call": call})
    if not L["on"]:
        return
    try:
        mqtt.publish(T_FIELD, payload)   # ข้อความสั้นกว่า 255 ไบต์
        L["n"] += 1
        lbl_sent.text("ส่งแล้ว %d ครั้ง" % L["n"])
    except OSError:              # สายหลุดกลางทาง: จอต้องบอก
        L["on"] = False
        show_link("LOST")
        lbl_note.text("ส่งไม่ออก สายหลุด")


link()
L["tried"] = time.ticks_ms()
last_at = time.ticks_ms()
last_call = -1
while True:
    now = time.ticks_ms()
    if not L["on"] and time.ticks_diff(now, L["tried"]) >= RETRY_MS:
        L["tried"] = now
        link()
    if L["on"] and not mqtt.is_connected():
        L["on"] = False
        show_link("LOST")
    v = read_field()
    if v is not None:
        level, call = v
        seg_level.text(str(level))
        led_call.value(call)
        lbl_call.text("มีคนกดเรียก" if call else "ว่าง")
        if need_send(now, last_at, call, last_call):
            send(level, call)
            last_at, last_call = now, call
    listen()
    if L["acked"] and time.ticks_diff(now, L["ack_at"]) >= ACK_SHOW_MS:
        L["acked"] = False
        ack_light(False)
    ui.poll()                    # เรียกทุกรอบ ไม่งั้นจอค้าง
    time.sleep_ms(READ_MS)
