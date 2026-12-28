SCENE_IP = ""  # Emulator: ว่างไว้ แล้วจับคู่ BENTO IDE · บอร์ด: วาง 5 บรรทัด  [ชุดเก่า ไม่ใช้อ้างอิง]
BROKER = SCENE_IP
BROKER_PORT = 1883
PLC_HOST = SCENE_IP
PLC_PORT = 0
PREFIX = "esi/"
# ^ 6 บรรทัดบน: บอร์ดจริงเท่านั้น · Emulator ไม่ต้องวาง ให้จับคู่ BENTO IDE
# ค่าเชื่อมต่อข้างบนต้องตรงกับ BENTO Scene เครื่องที่คุณใช้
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
if mic is not None:
    try:
        mic.start()              # mic.level() ก่อน start = OSError 'mic is not started'
    except Exception:
        mic = None

# ===== สัญญากับชิ้น Eva ใน Scene: แก้ที่นี่ที่เดียว =====
# หัวข้อและเนื้อความที่บอร์ดส่ง (ยาวเกิน 255 B บอร์ดตัดทิ้ง จึงต้องสั้น)
def contract(v):
    """v = ค่าที่อ่านได้ทั้งหมด -> (หัวข้อ, dict ที่จะส่งเป็น JSON)"""
    # ตัวเลข 0/1 เท่านั้น ห้าม true/false ; ค่าที่อ่านไม่ได้ (None) ไม่ใส่ key
    obj, v["online"] = {}, 1
    for k in ("warning", "devices", "online", "pot", "touch", "tilt",
              "btn", "mic"):
        if v[k] is not None:
            obj[k] = v[k]
    out = [(PREFIX + "eva1/state", obj)]
    # ค่าที่เหลือ ไปขึ้นชิ้นเซนเซอร์ข้างบอร์ด: ค่าที่อ่านไม่ได้ (None) ไม่ใส่ key
    mo = {}
    for k in ("gyro_x", "gyro_y", "gyro_z", "tilt_x", "tilt_y", "shake"):
        if v[k] is not None:
            mo[k] = v[k]
    io = {}
    for k in ("led1", "led2", "led_r", "btn1", "btn2", "cap0", "cap1", "slider"):
        if v[k] is not None:
            io[k] = v[k]
    if mo:
        out.append((PREFIX + "eva1/motion", mo))
    if io:
        out.append((PREFIX + "eva1/io", io))
    return out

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


# ===== อ่านค่าจากบอร์ด (อ่านไม่ได้ = None: ไม่ส่งค่านั้น จอขึ้น --) =====
def led_index(name):
    try:
        return gpio.board_info()["led_names"].index(name)
    except Exception:
        return None


# Eva: LED1, LED2 และ LED3 (ชื่อในเฟิร์มแวร์ RGB_RED) ควบคุมจาก Python ได้ 3 ดวง
LED_IDX = {"1": led_index("LED1"), "2": led_index("LED2"),
           "r": led_index("RGB_RED")}
LEDS = {k: (gpio.led(i) if i is not None else None) for k, i in LED_IDX.items()}
led_cmd = {"1": 0, "2": 0, "r": 0}
for _o in LEDS.values():                    # เริ่มจากดับทุกดวง
    if _o is not None:
        try:
            _o.off()
        except Exception:
            pass


def led_set(key, on):
    o = LEDS[key]
    on = 1 if on else 0
    if o is None or led_cmd[key] == on:
        return
    try:
        o.on() if on else o.off()
        led_cmd[key] = on
    except Exception:
        pass


def led_state(key):
    o = LEDS[key]
    if o is None:
        return None
    try:
        return 1 if o.value() else 0
    except Exception:
        return None


usr_prev = 0
btn_user = gpio.button(0)
try:
    btn_2 = gpio.button(1)       # ปุ่มที่สองของ Eva (BENTO_GPIO_USER_BTN2=1)
except Exception:
    btn_2 = None


def read_all():
    v = {"cap0": None, "cap1": None, "touch": None, "slider": None, "pot": None,
         "mic": None, "tilt": None, "btn": None, "devices": 0,
         "gyro_x": None, "gyro_y": None, "gyro_z": None,
         "tilt_x": None, "tilt_y": None, "shake": None,
         "btn1": None, "btn2": None, "led_r": None,
         "led1": None, "led2": None}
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
        v["tilt_x"] = v["tilt"]                          # tilt_x = pitch (เดียวกับ tilt)
        v["tilt_y"] = round(math.degrees(math.atan2(
            ay, math.sqrt(ax * ax + az * az))), 1)       # tilt_y = roll
        v["shake"] = round(abs(math.sqrt(ax * ax + ay * ay + az * az)
                               - 9.80665), 1)            # m/s^2 ที่ต่างจากแรงโน้มถ่วง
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
    try:
        gx, gy, gz = sensors.bmi270.gyroscope()        # องศา/วินาที
        v["gyro_x"], v["gyro_y"], v["gyro_z"] = (
            round(gx, 1), round(gy, 1), round(gz, 1))
    except Exception:
        pass
    v["btn1"] = v["btn"]                                # ปุ่ม USER ตัวแรก
    try:
        v["btn2"] = 1 if btn_2.is_pressed() else 0
    except Exception:
        pass
    v["devices"] = n
    v["warning"] = None if v["pot"] is None else 1 if v["pot"] >= WARN_POT else 0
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
cap_l = ui.Label("touch --", x=18, y=82, color=T1, value=20)
slider_bar = ui.Bar(x=18, y=118, w=226, h=18, min=0, max=100, value=0,
                    color=C_CAP)
slider_l = ui.Label("slider --%", x=18, y=142, color=T2, value=20)

card(266, 46, 250, 130, "Pot", C_POT)
pot_l = ui.Label("-- %", x=276, y=82, color=T1, value=24)
pot_bar = ui.Bar(x=276, y=118, w=226, h=18, min=0, max=100, value=0,
                 color=C_POT)
ui.Label("warn at " + str(WARN_POT) + "%", x=276, y=142, color=T2, value=20)

card(524, 46, 260, 130, "IMU tilt X Y", C_IMU)
tilt_l = ui.Label("X --  Y -- deg", x=534, y=78, color=T1, value=24)
tilt_bar = ui.Bar(x=534, y=112, w=236, h=18, min=0, max=90, value=0,
                  color=C_IMU)
shake_l = ui.Label("shake --", x=534, y=138, color=T2, value=20)

# บน Emulator ไมค์แสดง "--" (ไม่มีไมค์) บนบอร์ดจริงจะเห็นค่า
card(8, 186, 250, 130, "Mic level", C_MIC)
mic_l = ui.Label("--", x=18, y=222, color=T1, value=24)
mic_bar = ui.Bar(x=18, y=258, w=226, h=18, min=0, max=100, value=0,
                 color=C_MIC)

card(266, 186, 250, 130, "USER BTN1 / BTN2 + LED", ACC)
btn_l = ui.Label("USER BTN1: --", x=276, y=214, color=T1, value=20)
btn2_l = ui.Label("USER BTN2: --", x=276, y=242, color=T1, value=20)
led_l = ui.Label("LED 1 2 3: - - -", x=276, y=272, color=T2, value=20)

card(524, 186, 260, 130, "Scene", OK)
warn_l = ui.Label("warning: --", x=534, y=222, color=T1, value=24)
dev_l = ui.Label("devices: 0", x=534, y=258, color=T2, value=20)

sent_l = ui.Label("sent 0", x=16, y=330, color=T2, value=20, w=380)
extra_l = ui.Label("gyro --", x=400, y=330, color=T2, value=20, w=384)
topic_l = ui.Label("", x=16, y=360, color=T2, value=20, w=660)
ui.poll()

# ===== วนลูป =====
link_up = False
last_try = -RETRY_MS
last_sent = 0
prev_sig = None
n_sent = 0
n_lost = 0
t0 = time.ticks_ms()


def connect():
    # paired with Scene: the board logs in as itself
    paired = hasattr(mqtt, "paired") and mqtt.paired()
    link_id = None if paired else CLIENT
    if type(paired) is dict and paired.get("tls_port"):
        return mqtt.connect(tls=True)
    if BROKER_USER:
        return mqtt.connect(BROKER, BROKER_PORT, tls=BROKER_TLS,
                            client_id=link_id, username=BROKER_USER,
                            password=BROKER_PASS, keepalive=60)
    return mqtt.connect(BROKER, BROKER_PORT, tls=BROKER_TLS,
                        client_id=link_id, keepalive=60)



if not BROKER:  # SCENE_IP ว่าง: ยังไม่ต่อ
    print("จับคู่ BENTO IDE หรือวาง 5 บรรทัด · Pair or paste 5")
print("Eva -> Scene started. BROKER:", BROKER or "(none)")
try:
    while time.ticks_diff(time.ticks_ms(), t0) < RUN_MS:
        now = time.ticks_ms()
        ui.poll()
        v = read_all()

        # --- จอ ---
        cap_l.text("touch --" if v["cap0"] is None else "B0:{} B1:{}".format(
            "ON" if v["cap0"] else "---", "ON" if v["cap1"] else "---"))
        slider_bar.value(v["slider"] or 0)
        slider_l.text("slider {}%".format("--" if v["slider"] is None else v["slider"]))
        pot_l.text("{} %".format("--" if v["pot"] is None else v["pot"]))
        pot_bar.value(v["pot"] or 0)
        tilt_l.text("X {}  Y {} deg".format(
            "--" if v["tilt_x"] is None else "{:+.0f}".format(v["tilt_x"]),
            "--" if v["tilt_y"] is None else "{:+.0f}".format(v["tilt_y"])))
        tilt_bar.value(clamp(int(abs(v["tilt"] or 0)), 0, 90))
        shake_l.text("shake " + ("--" if v["shake"] is None
                                 else "{:.1f} m/s2".format(v["shake"])))
        mic_l.text("--" if v["mic"] is None else str(v["mic"]))
        mic_bar.value(v["mic"] or 0)
        btn_l.text("USER BTN1: " + ("--" if v["btn"] is None else "PRESSED" if v["btn"] else "released"))
        btn2_l.text("USER BTN2: " + ("--" if v["btn2"] is None else
                                     ("PRESSED" if v["btn2"] else "released")))
        # ไฟตามมือ: กด USER BTN1 สลับ LED1 ; ค้างกด USER BTN2 = LED2 ; ลูกบิดเกินเกณฑ์ = LED3 (RGB_RED)
        if v["btn"] == 1 and usr_prev == 0:
            led_set("1", not led_cmd["1"])
        usr_prev = usr_prev if v["btn"] is None else v["btn"]
        led_set("2", v["btn2"] == 1)
        led_set("r", v["warning"])
        v["led1"], v["led2"], v["led_r"] = (
            led_state("1"), led_state("2"), led_state("r"))
        led_l.text("LED 1 2 3: {} {} {}".format(
            *["-" if x is None else x for x in (v["led1"], v["led2"], v["led_r"])]))
        warn_l.text("warning: {}".format("--" if v["warning"] is None else v["warning"]))
        warn_l.color(BAD if v["warning"] else T1)
        dev_l.text("devices: {}".format(v["devices"]))
        extra_l.text("gyro {} {} {}".format(
            "--" if v["gyro_x"] is None else int(v["gyro_x"]),
            "--" if v["gyro_y"] is None else int(v["gyro_y"]),
            "--" if v["gyro_z"] is None else int(v["gyro_z"])))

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
            sig = (v["warning"], v["led1"], v["led2"], v["led_r"])
            if link_up and (sig != prev_sig or
                            time.ticks_diff(now, last_sent) >= SEND_MS):
                try:
                    for topic, obj in contract(v):
                        body = json.dumps(obj)
                        if len(body) > 255:
                            n_lost += 1
                            continue
                        if mqtt.publish(topic, body):
                            n_sent += 1
                        else:
                            n_lost += 1
                        topic_l.text(topic)
                    prev_sig = sig
                    last_sent = now
                    sent_l.text("sent {}  lost {}".format(n_sent, n_lost))
                except OSError:
                    link_up = False
                    link_l.text("link lost, retry 10s")
                    link_l.color(BAD)
        time.sleep_ms(LOOP_MS)
finally:
    for _o in LEDS.values():
        if _o is not None:
            try:
                _o.off()
            except Exception:
                pass
    # Eva mqtt ไม่มี last-will: ก่อนจบบอกเองว่าออฟไลน์ (ถอดสายกลางคันทำไม่ได้)
    if link_up:
        try:
            mqtt.publish(PREFIX + "eva1/state", '{"online":0}')
        except OSError:
            pass
print("Eva -> Scene done. sent", n_sent, "lost", n_lost)
