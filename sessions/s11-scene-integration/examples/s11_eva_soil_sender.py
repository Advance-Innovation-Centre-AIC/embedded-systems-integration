# s11_eva_soil_sender.py - BENTO App ของ Eva Kit: ส่งความชื้นดินของจริงแทนค่าจำลองใน BENTO Scene
# เส้นทาง HYBRID ขั้น C (tracks/HYBRID_th.md) ระบบ "ฟาร์มผัก" อุปกรณ์ "ความชื้นดิน soil1"
#
# ทำอะไร   : อ่านลูกบิด POTEN (แทนเซนเซอร์ความชื้นดินจริง) แล้วส่ง
#            farm/field/soil1  {"soil": 41.5, "seq": 1}  ทุก 1.5 วินาที
#            คีย์ต้องเป็น soil ไม่ใช่ moisture
# จับคู่    : ชื่อบอร์ด farm-soil1 บทบาท เกตเวย์ (ส่งค่าแทนหลายโหนด) ติ๊ก ความชื้นดิน soil1
#            บนบอร์ดจับคู่ที่ TERMINAL ด้วย mqtt.pair ครั้งเดียว โปรแกรมอ่านที่อยู่ Scene
#            จากข้อมูลจับคู่เอง ไม่ต้องใส่ IP ในไฟล์
#
# SECURITY: ความปลอดภัย / Security
# - ไม่มีรหัสผ่าน รหัส Wi-Fi หรือ IP ในไฟล์นี้
#   No password, Wi-Fi key or IP address in this file.
# - บอร์ดนี้ส่งค่าอย่างเดียว ไม่รับคำสั่งและไม่สั่งอุปกรณ์ใด
#   This board only sends a value. It takes no commands.
# - สาธิตการสอน ไม่ใช่ระบบควบคุมการให้น้ำจริง
#   Teaching demo only.
import time, json, ui
import sensors
import mqtt

TOPIC = "farm/field/soil1"
SEND_MS = 1500               # ส่งทุก 1.5 วินาที
RETRY_MS = 10000             # ต่อไม่ได้: ลองใหม่ทุก 10 วินาที

ui.screen()
ui.Label("ความชื้นดิน soil1 (ลูกบิด POTEN)", x=20, y=12, color=0xE7EFF7, value=24)
seg = ui.Seg7(text="--", x=20, y=56, w=260, h=110, color=0x39BA84)
ui.Label("%", x=296, y=130, color=0x9CA6B5, value=24)
link_lbl = ui.Label("ยังไม่ต่อ Scene", x=20, y=190, color=0xFFB020, value=24)
sent_lbl = ui.Label(TOPIC, x=20, y=230, color=0x9CA6B5, value=20)

paired = mqtt.paired()       # ข้อมูลจับคู่ของบอร์ด หรือ None
if not paired:
    link_lbl.text("ยังไม่ได้จับคู่กับ Scene")
    print("ยังไม่ได้จับคู่ ดู tracks/HYBRID_th.md ขั้น C · Not paired with Scene yet")


def connect():               # True = ต่อได้
    try:
        if paired.get("tls_port"):   # Scene เปิด TLS: ใช้ที่อยู่และใบรับรองจากการจับคู่
            return mqtt.connect(tls=True)
        return mqtt.connect(paired["host"], paired["port"])
    except (OSError, ValueError):
        return False


def read_soil():             # 0-100 หรือ None ถ้ารอบนี้อ่านไม่ได้
    try:
        snap = sensors.snapshot()
    except OSError:
        return None
    if "pot" not in snap:    # บน Emulator หมุนลูกบิดที่แผง HW
        return None
    return round(float(snap["pot"]["percent"]), 1)


on = False
seq = 0
tried_at = time.ticks_add(time.ticks_ms(), -RETRY_MS)
sent_at = time.ticks_add(time.ticks_ms(), -SEND_MS)
while True:
    ui.poll()
    now = time.ticks_ms()
    if on and not mqtt.is_connected():
        on = False
        link_lbl.text("หลุดจาก Scene")
        link_lbl.color(0xFFB020)
    if paired and not on and time.ticks_diff(now, tried_at) >= RETRY_MS:
        tried_at = now
        on = connect()
        link_lbl.text("ต่อ Scene แล้ว: " + paired["device_id"] if on else "ต่อ Scene ไม่ได้ จะลองใหม่")
        link_lbl.color(0x39BA84 if on else 0xFFB020)
    if time.ticks_diff(now, sent_at) >= SEND_MS:
        sent_at = now
        soil = read_soil()
        if soil is not None:
            seg.text("%d" % soil)
            if on:
                try:
                    mqtt.publish(TOPIC, json.dumps({"soil": soil, "seq": seq + 1}))
                    seq += 1
                    sent_lbl.text(TOPIC + "  ส่งแล้ว %d ครั้ง" % seq)
                except OSError:
                    on = False
    time.sleep_ms(100)
