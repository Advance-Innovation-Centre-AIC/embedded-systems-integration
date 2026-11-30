# s04_scene_tls_publish.py - Eva Kit ส่งค่าเข้า BENTO Scene ผ่านพอร์ต TLS
# คาบ 04 ด่านบอส ทาง A · Scene บนโน้ตบุ๊กของตัวเองเป็น server
#
# ใช้กับ : Eva Kit (เฟิร์มแวร์ BENTO สำหรับ Eva Kit (MicroPython))
# แบบ API : ลอกรูปแบบจาก
#           hmi-*-scene-basic (mqtt.paired() แล้วต่อด้วย client_id=None)
#           คู่มือ BENTO Scene ตอนที่ 10 (โหมด TLS: พอร์ต MQTT + 7000
#           บอร์ดที่จับคู่ตอน Scene เปิด TLS เรียก mqtt.connect(tls=True)
#           ไม่ใส่ที่อยู่หรือพอร์ต บอร์ดใช้ที่อยู่ พอร์ต และ CA จากที่จับคู่)
#           s06 eva_field_node.py (ป้าย SIM/LIVE/LOST, ต่อใหม่ทุก 10 วินาที)
# ก่อนรัน : 1) Scene เปิดระบบ "ถังน้ำเล็ก" และแชร์ในเครือข่ายแล้ว
#           2) จับคู่ Eva Kit กับ Scene แล้ว (mqtt.pair ที่ TERMINAL, กด รับเข้า)
#              ชื่อบอร์ด eva-<DESK> บทบาท เซนเซอร์ (ส่งค่าอย่างเดียว)
#           3) Scene เปิดโหมด TLS แบบ server ที่ ตั้งค่า > การเชื่อมต่อ > ความปลอดภัย
#              ก่อนจับคู่ (จับคู่ตอน TLS ปิด บอร์ดไม่ได้พอร์ต TLS ต้องจับคู่ใหม่)
# ทำอะไร : อ่านลูกบิด POTEN ส่ง JSON ไป PREFIX + "dev/eva-<DESK>/telemetry" ทุก 5 วินาที
#           (บอร์ดที่จับคู่ส่งได้เฉพาะในพื้นที่ของตัวเอง <คำนำหน้า>dev/<ชื่อบอร์ด>/...
#           ส่งนอกพื้นที่นี้ Scene ตัดการเชื่อมต่อทันที)
# Wi-Fi  : บอร์ดต่อ Wi-Fi จากการ์ด Wi-Fi Setting ไม่มีชื่อวงหรือรหัสในไฟล์นี้
# กับดัก : TLS ทำให้คนกลางอ่านไม่ได้ ไม่ได้ทำให้ค่าที่วัดถูกขึ้น
#           ต่อ TLS ได้แต่หลุดทุกครั้งที่ส่ง = หัวข้ออยู่นอกพื้นที่ของบอร์ด

import json
import time
import ui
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
SCENE_IP = ""                # IP ของโน้ตบุ๊กที่เปิด Scene (ว่าง = SIM ไม่ต่อใคร)
#                              ที่อยู่และพอร์ต TLS ที่ใช้ต่อจริงมาจากการจับคู่ ไม่ต้องใส่
PREFIX = "tiny/"             # คัดลอกจากแผงต่อบอร์ดของ Scene หลังจับคู่
DESK = "00"                  # เลขโต๊ะของฉัน 2 หลัก (ห้ามใช้ชื่อจริงหรือรหัสประจำตัว)
SEND_MS = 5000               # ส่งห่าง วัดถี่
READ_MS = 200
RETRY_MS = 10000             # ต่อไม่ได้: ลองใหม่ทุก 10 วินาที

DEVICE = "eva-" + DESK
TOPIC = PREFIX + "dev/" + DEVICE + "/telemetry"   # พื้นที่ของบอร์ดเอง

COL_TEXT, COL_DIM = 0xE8EAED, 0x9AA3AF
COL_CARD = 0x171B22
COL_OK, COL_WARN, COL_BAD = 0x30A46C, 0xF5A623, 0xE5484D


# ---- 2) ฮาร์ดแวร์ ----
def read_level():
    """-> ลูกบิด 0-100 % หรือ None ถ้ารอบนี้ยังไม่มีค่า"""
    try:
        s = sensors.snapshot()
    except OSError:              # ช่วงแรกหลังรีเซ็ตยังไม่พร้อม
        return None
    if "pot" not in s:
        return None
    return int(s["pot"]["percent"])


# ---- 3) หน้าจอ ----
ui.screen()
ui.Label("ส่งเข้า Scene แบบเข้ารหัส", x=20, y=12, color=COL_TEXT, value=24)
led_link = ui.Led(x=606, y=12, w=18, h=18, color=COL_OK, value=0)
lbl_link = ui.Label("SIM", x=636, y=8, color=COL_WARN, value=20)
ui.Panel(x=20, y=56, w=320, h=150, color=COL_CARD, min=COL_DIM, max=12,
         value=1)
ui.Label("ลูกบิด POTEN (%)", x=36, y=68, color=COL_DIM, value=20)
seg_level = ui.Seg7(text="--", x=36, y=100, w=200, h=80, color=COL_TEXT)
ui.Panel(x=360, y=56, w=312, h=150, color=COL_CARD, min=COL_DIM, max=12,
         value=1)
ui.Label("ส่งสำเร็จ (ครั้ง)", x=376, y=68, color=COL_DIM, value=20)
seg_sent = ui.Seg7(text="0", x=376, y=100, w=160, h=80, color=COL_OK)
lbl_port = ui.Label("พอร์ต TLS: จากการจับคู่", x=20, y=224, color=COL_DIM,
                    value=20)
lbl_topic = ui.Label(TOPIC, x=20, y=256, color=COL_DIM, value=20)
lbl_note = ui.Label(" ", x=20, y=300, color=COL_DIM, value=20)
ui.poll()


def show_link(state):        # SIM / LIVE / LOST บนจอเสมอ
    led_link.value(1 if state == "LIVE" else 0)
    lbl_link.text(state)
    lbl_link.color(COL_OK if state == "LIVE" else COL_WARN)


# ---- 4) โปรแกรมหลัก ----
L = {"on": False, "tried": 0, "n": 0, "topic": TOPIC}


def link():
    if mqtt is None or not SCENE_IP:
        show_link("SIM")
        lbl_note.text("SCENE_IP ว่าง = SIM ไม่ส่งจริง")
        return
    if wifi is not None and not wifi.is_connected():
        lbl_note.text("ยังไม่ต่อ Wi-Fi: ตั้งที่การ์ด Wi-Fi Setting")
        return
    # TLS ใช้ CA ที่ได้ตอนจับคู่ บอร์ดที่ยังไม่จับคู่จึงต่อพอร์ตนี้ไม่ได้
    if not (hasattr(mqtt, "paired") and mqtt.paired()):
        show_link("LOST")
        lbl_note.text("ยังไม่จับคู่กับ Scene: ทำขั้นจับคู่ก่อน")
        return
    p = mqtt.paired()            # ใช้ชื่อที่จับคู่จริง ถ้าไม่ตรงกับ DESK Scene จะตัด
    if type(p) is dict and p.get("device_id"):
        L["topic"] = PREFIX + "dev/" + p["device_id"] + "/telemetry"
        lbl_topic.text(L["topic"])
    if type(p) is dict:
        if not p.get("tls_port"):   # จับคู่ตอน TLS ปิด: ไม่มีพอร์ต TLS
            show_link("LOST")
            lbl_note.text("จับคู่ตอน TLS ปิด: เปิด TLS แล้วจับคู่ใหม่")
            return
        lbl_port.text("พอร์ต %d - TLS" % p["tls_port"])
    lbl_note.text("กำลังต่อ Scene แบบ TLS")
    ui.poll()                    # connect บล็อกได้ ให้ป้ายขึ้นก่อน
    try:
        # ไม่ใส่ที่อยู่หรือพอร์ต: ใช้ค่าจากที่จับคู่ รหัสไม่วิ่งทางพอร์ตธรรมดา
        ok = mqtt.connect(tls=True)
        L["on"] = bool(ok) and mqtt.is_connected()
        if L["on"]:
            show_link("LIVE")
            lbl_note.text("ต่อแล้ว ส่งทุก %d วินาที" % (SEND_MS // 1000))
        else:
            show_link("LOST")
            lbl_note.text("Scene ปฏิเสธ: โหมด TLS เปิดหรือยัง")
    except (OSError, TypeError, ValueError):  # TypeError = ยังไม่รับ tls=
        # ValueError = tls=True ใช้ได้เฉพาะกับ Scene ที่จับคู่ไว้
        L["on"] = False
        show_link("LOST")
        lbl_note.text("ต่อ TLS ไม่ได้ จะลองใหม่ใน 10 วินาที")


def send(level):
    if not L["on"]:
        return
    payload = json.dumps({"board": DEVICE, "n": L["n"] + 1, "level": level})
    try:
        mqtt.publish(L["topic"], payload)
        L["n"] += 1
        seg_sent.text(str(L["n"]))
    except OSError:              # สายหลุดกลางทาง: จอต้องบอก
        L["on"] = False
        show_link("LOST")
        lbl_note.text("ส่งไม่ออก สายหลุด")


link()
L["tried"] = time.ticks_ms()
last_at = time.ticks_ms()
while True:
    now = time.ticks_ms()
    if not L["on"] and time.ticks_diff(now, L["tried"]) >= RETRY_MS:
        L["tried"] = now
        link()
    if L["on"] and not mqtt.is_connected():
        L["on"] = False
        show_link("LOST")
    level = read_level()
    if level is not None:
        seg_level.text(str(level))
        if time.ticks_diff(now, last_at) >= SEND_MS:
            send(level)
            last_at = now
    ui.poll()                    # เรียกทุกรอบ ไม่งั้นจอค้าง
    time.sleep_ms(READ_MS)
