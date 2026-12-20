SCENE_IP = ""  # ใส่ IP ของเครื่องที่รัน BENTO Scene  [ชุดเก่า ไม่ใช้อ้างอิง]
BROKER = SCENE_IP
BROKER_PORT = 1883
PLC_HOST = SCENE_IP
PLC_PORT = 0
PREFIX = "esi/"
# ^ 5 บรรทัดบน: วางทับด้วยค่าจากแผง "Connect a board" ของ BENTO Scene
# วาง 5 บรรทัดจากแผง 'ต่อบอร์ด' ของ Scene ทับตรงนี้ (ค่าในไฟล์เป็นค่าเริ่มต้นของ Scene ตัวอย่างเท่านั้น)
BROKER_USER = ""   # ว่าง = ไม่ล็อกอิน (Scene) / empty = no login
BROKER_PASS = ""   # ห้องเรียนร่วม: ใส่ชื่อผู้ใช้กับรหัสจากผู้สอน อย่าส่งโค้ดที่ใส่รหัสแล้วให้ใคร
BROKER_TLS = False  # True เมื่อต่อผ่านห้องเรียนร่วมแบบเข้ารหัส / True for a shared room over TLS
# Eva Kit ของคุณใน BENTO Scene: จอบอร์ดแสดงค่าจริง และค่าเดียวกันไปขึ้นที่ชิ้น Eva ใน Scene
# อ่าน CapSense (2 ปุ่ม + แถบเลื่อน), ลูกบิด pot, เอียงจาก IMU, ระดับเสียงจากไมค์, ปุ่ม USER
# แล้วส่งขึ้น <PREFIX>eva1/state ทุก SEND_MS (และทันทีเมื่อ "เตือน" เปลี่ยน)
# เตือน (warning) = ลูกบิดถึง WARN_POT เปอร์เซ็นต์ ไฟแดงบนบอร์ดติดตาม
# ไม่มี Scene: จอยังทำงานปกติ ป้ายสายเป็น NO BROKER
import time, json, math, ui, gpio, sensors
try:
    import mqtt
except ImportError:
    mqtt = None
try:
    import mic
except ImportError:
    mic = None

# ===== สัญญากับชิ้น Eva ใน Scene: แก้ที่นี่ที่เดียว =====
# หัวข้อและเนื้อความที่บอร์ดส่ง (ยาวเกิน 255 B บอร์ดตัดทิ้ง จึงต้องสั้น)
def contract(v):
    """v = ค่าที่อ่านได้ทั้งหมด -> (หัวข้อ, dict ที่จะส่งเป็น JSON)"""
    # ตัวเลข 0/1 เท่านั้น ห้าม true/false ; ไมค์อ่านไม่ได้ = ไม่ส่ง key mic
    obj = {"warning": v["warning"], "devices": v["devices"], "online": 1,
           "pot": v["pot"], "touch": v["touch"], "tilt": v["tilt"],
           "btn": v["btn"]}
    if v["mic"] is not None:
        obj["mic"] = v["mic"]
    return PREFIX + "eva1/state", obj

# ===== ตั้งค่า (แก้ได้) =====
CLIENT = "bento-eva-board"   # ชื่อบอร์ดบน broker (ห้ามซ้ำกับบอร์ดอื่น)
WARN_POT = 70                # ลูกบิดถึงเท่านี้ % = เตือน
LOOP_MS = 100                # อ่านและวาดทุก 100 ms
SEND_MS = 1000               # ส่งซ้ำทุก 1 วินาที
RETRY_MS = 10000             # ต่อ broker ไม่ได้: ลองใหม่ทุก 10 วินาที
RUN_MS = 1800000             # ทำงาน 30 นาทีแล้วจบ

# ===== สี =====
BG, CARD, EDGE = 0x101018, 0x181C21, 0x293442
T1, T2 = 0xE7EFF7, 0x9CA6B5
OK, WARN, BAD, ACC = 0x39BA84, 0xF7B642, 0xF7615A, 0x4A9EFF
C_CAP, C_POT, C_IMU, C_MIC = 0x00BCD4, 0x8BC34A, 0x4CAF50, 0xE040FB


def clamp(v, lo, hi):
    return lo if v < lo else hi if v > hi else v


# ===== อ่านค่าจากบอร์ด (อ่านไม่ได้ = 0 และไม่นับเป็นอุปกรณ์) =====
led_red = gpio.led(0)
btn_user = gpio.button(0)


def read_all():
    v = {"cap0": 0, "cap1": 0, "touch": 0, "slider": 0, "pot": 0,
         "mic": None, "tilt": 0.0, "btn": 0, "devices": 0}
    n = 0
    try:
        b0, b1 = sensors.capsense.buttons()
        v["cap0"], v["cap1"] = 1 if b0 else 0, 1 if b1 else 0
        v["touch"] = 1 if (b0 or b1) else 0
        v["slider"] = clamp(int(sensors.capsense.slider()), 0, 100)
        n += 1
    except Exception:
        pass
    try:
        v["pot"] = clamp(int(sensors.pot.percent()), 0, 100)
        n += 1
    except Exception:
        pass
    try:
        ax, ay, az = sensors.bmi270.acceleration()
        # pitch (องศา) -90..90: นอนราบ = 0 ; ทศนิยม 1 ตำแหน่ง
        v["tilt"] = round(math.degrees(math.atan2(
            ax, math.sqrt(ay * ay + az * az))), 1)
        n += 1
    except Exception:
        pass
    try:
        v["mic"] = clamp(int(mic.level()), 0, 100)
        n += 1
    except Exception:
        pass
    try:
        v["btn"] = 1 if btn_user.is_pressed() else 0
        n += 1
    except Exception:
        pass
    v["devices"] = n
    v["warning"] = 1 if v["pot"] >= WARN_POT else 0
    return v


# ===== จอ (กริด 792x398) =====
ui.screen()
time.sleep_ms(200)
ui.Panel(x=0, y=0, w=792, h=398, color=BG, min=BG, max=0, value=0)
ui.Label("Eva Kit -> BENTO Scene", x=16, y=8, color=T1, value=24)
link_l = ui.Label("NO BROKER" if not BROKER else "connecting...",
                  x=470, y=12, color=WARN, value=20, w=310)


def card(x, y, w, h, title, col):
    ui.Panel(x=x, y=y, w=w, h=h, color=CARD, min=col, max=12, value=1)
    ui.Label(title, x=x + 10, y=y + 4, color=col, value=20)


card(8, 46, 250, 130, "CapSense", C_CAP)
cap_l = ui.Label("B0:--- B1:---", x=18, y=82, color=T1, value=20)
slider_bar = ui.Bar(x=18, y=118, w=226, h=18, min=0, max=100, value=0,
                    color=C_CAP)
slider_l = ui.Label("slider 0%", x=18, y=142, color=T2, value=20)

card(266, 46, 250, 130, "Pot", C_POT)
pot_l = ui.Label("0 %", x=276, y=82, color=T1, value=24)
pot_bar = ui.Bar(x=276, y=118, w=226, h=18, min=0, max=100, value=0,
                 color=C_POT)
ui.Label("warn at " + str(WARN_POT) + "%", x=276, y=142, color=T2, value=20)

card(524, 46, 260, 130, "IMU tilt", C_IMU)
tilt_l = ui.Label("0 deg", x=534, y=82, color=T1, value=24)
tilt_bar = ui.Bar(x=534, y=118, w=236, h=18, min=0, max=90, value=0,
                  color=C_IMU)

# บน Emulator ไมค์แสดง "--" (ไม่มีไมค์) บนบอร์ดจริงจะเห็นค่า
card(8, 186, 250, 130, "Mic level", C_MIC)
mic_l = ui.Label("0", x=18, y=222, color=T1, value=24)
mic_bar = ui.Bar(x=18, y=258, w=226, h=18, min=0, max=100, value=0,
                 color=C_MIC)

card(266, 186, 250, 130, "Button + LED", ACC)
btn_l = ui.Label("USER: released", x=276, y=222, color=T1, value=20)
led_l = ui.Label("LED red: off", x=276, y=258, color=T2, value=20)

card(524, 186, 260, 130, "Scene", OK)
warn_l = ui.Label("warning: 0", x=534, y=222, color=T1, value=24)
dev_l = ui.Label("devices: 0", x=534, y=258, color=T2, value=20)

sent_l = ui.Label("sent 0", x=16, y=330, color=T2, value=20, w=600)
topic_l = ui.Label("", x=16, y=360, color=T2, value=20, w=660)
ui.poll()

# ===== วนลูป =====
link_up = False
last_try = -RETRY_MS
last_sent = 0
prev_warn = -1
n_sent = 0
n_lost = 0
t0 = time.ticks_ms()


def connect():
    if BROKER_USER:
        return mqtt.connect(BROKER, BROKER_PORT, tls=BROKER_TLS,
                            client_id=CLIENT, username=BROKER_USER,
                            password=BROKER_PASS, keepalive=60)
    return mqtt.connect(BROKER, BROKER_PORT, tls=BROKER_TLS,
                        client_id=CLIENT, keepalive=60)


print("Eva -> Scene started. BROKER:", BROKER or "(none)")
try:
    while time.ticks_diff(time.ticks_ms(), t0) < RUN_MS:
        now = time.ticks_ms()
        ui.poll()
        v = read_all()

        # --- จอ ---
        cap_l.text("B0:{} B1:{}".format("ON" if v["cap0"] else "---",
                                        "ON" if v["cap1"] else "---"))
        slider_bar.value(v["slider"])
        slider_l.text("slider {}%".format(v["slider"]))
        pot_l.text("{} %".format(v["pot"]))
        pot_bar.value(v["pot"])
        tilt_l.text("{:+.1f} deg".format(v["tilt"]))
        tilt_bar.value(clamp(int(abs(v["tilt"])), 0, 90))
        mic_l.text("--" if v["mic"] is None else str(v["mic"]))
        mic_bar.value(v["mic"] or 0)
        btn_l.text("USER: " + ("PRESSED" if v["btn"] else "released"))
        if v["warning"]:
            led_red.on()
        else:
            led_red.off()
        led_l.text("LED red: " + ("on" if v["warning"] else "off"))
        warn_l.text("warning: {}".format(v["warning"]))
        warn_l.color(BAD if v["warning"] else T1)
        dev_l.text("devices: {}".format(v["devices"]))

        # --- ส่งขึ้น Scene ---
        if BROKER and mqtt is not None:
            if not link_up and time.ticks_diff(now, last_try) >= RETRY_MS:
                last_try = now
                try:
                    link_up = bool(connect())
                except OSError:
                    link_up = False
                link_l.text("linked" if link_up else "no link, retry 10s")
                link_l.color(OK if link_up else WARN)
            if link_up and (v["warning"] != prev_warn or
                            time.ticks_diff(now, last_sent) >= SEND_MS):
                topic, obj = contract(v)
                body = json.dumps(obj)
                try:
                    if mqtt.publish(topic, body):
                        n_sent += 1
                    else:
                        n_lost += 1
                    prev_warn = v["warning"]
                    last_sent = now
                    sent_l.text("sent {}  lost {}  ({} B)".format(
                        n_sent, n_lost, len(body)))
                    topic_l.text(topic)
                except OSError:
                    link_up = False
                    link_l.text("link lost, retry 10s")
                    link_l.color(BAD)
        time.sleep_ms(LOOP_MS)
finally:
    led_red.off()
    # Eva mqtt ไม่มี last-will: ก่อนจบบอกเองว่าออฟไลน์ (ถอดสายกลางคันทำไม่ได้)
    if link_up:
        try:
            mqtt.publish(PREFIX + "eva1/state", '{"online":0}')
        except OSError:
            pass
print("Eva -> Scene done. sent", n_sent, "lost", n_lost)
