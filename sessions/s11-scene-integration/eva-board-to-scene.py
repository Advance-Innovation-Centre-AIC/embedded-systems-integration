SCENE_IP = ""  # จับคู่กับ Scene แล้ว ว่างไว้ · ยังไม่จับคู่ วาง 5 บรรทัด
BROKER = SCENE_IP
BROKER_PORT = 1883
PLC_HOST = SCENE_IP
PLC_PORT = 0
PREFIX = "esi/"
# ^ ยังไม่จับคู่: คัดลอก 5 บรรทัดจาก panel "ต่อบอร์ด" ใน BENTO Scene
# ค่าเชื่อมต่อข้างบนต้องตรงกับ BENTO Scene เครื่องที่คุณใช้
BROKER_USER = ""   # ว่าง = ไม่ล็อกอิน (Scene) / empty = no login
BROKER_PASS = ""   # ห้องร่วม: ใส่ชื่อผู้ใช้กับรหัสจากผู้สอน อย่าส่งโค้ดที่ใส่รหัสแล้วให้ใคร
BROKER_TLS = False  # True เมื่อต่อผ่านห้องร่วมแบบเข้ารหัส / True for a shared room over TLS
# Eva Kit ของคุณใน BENTO Scene: จอบอร์ดแสดงค่าจริง และค่าเดียวกันไปขึ้นที่ชิ้น Eva ใน Scene
# อ่าน CapSense, ลูกบิด pot, IMU (เอียง ความเร่ง การหมุน), เข็มทิศ,
# ไมค์, ปุ่ม USER 2 ปุ่ม และ LED
# CapSense บน Eva Kit: ใช้เฟิร์มแวร์ Eva MicroPython (Eva Game ได้ OSError)
# แล้วส่งขึ้น <PREFIX>eva1/state ทุก SEND_MS (และทันทีเมื่อ "เตือน" เปลี่ยน)
# เตือน (warning) = ลูกบิดถึง WARN_POT เปอร์เซ็นต์ ไฟแดงบนบอร์ดติดตาม
# ไม่มี Scene: จอทำงานปกติ ป้ายบอกเหตุผล
import time, math, ui, gpio, sensors
try:
    import mqtt
except ImportError:
    mqtt = None
# จับคู่กับ Scene แล้ว: ใช้ที่อยู่และพอร์ตที่บอร์ดจำไว้ ไม่ต้องวางอะไร
# Paired with Scene: the address and port the board keeps are used
TRIED = 0                    # ต่อไม่ติดกี่ครั้งแล้ว (ต่อได้ = 0)
paired = hasattr(mqtt, "paired") and mqtt.paired()
if BROKER_USER:              # ใส่ username เอง: ใช้ค่าที่พิมพ์เท่านั้น
    pass
elif type(paired) is dict and BROKER in ("", paired["host"]):
    if not BROKER or BROKER_PORT == 1883:   # พอร์ตอื่นที่พิมพ์เอง: คงไว้
        BROKER_PORT = paired["port"]
    BROKER = paired["host"]
    PLC_HOST = PLC_HOST or BROKER
elif paired is True and not BROKER:   # reTerminal ไม่บอกที่อยู่
    BROKER = True
del paired                   # อ่านแล้ว คืนหน่วยความจำ
try:
    import mic
except ImportError:
    mic = None

# ===== สัญญากับชิ้น Eva ใน Scene: แก้ที่นี่ที่เดียว =====
# หัวข้อและเนื้อความที่บอร์ดส่ง (ยาวเกิน 255 B บอร์ดตัดทิ้ง จึงต้องสั้น)
# ค่าเสริม: บอร์ดหรือเฟิร์มแวร์ที่อ่านไม่ได้ จะไม่ส่ง key นั้น
EXTRA = ("cap0", "cap1", "slider", "btn2", "led1", "led2", "led3",
         "ax", "ay", "az", "gx", "gy", "gz", "head")


def contract(v):
    """v = ค่าที่อ่านได้ทั้งหมด -> (หัวข้อ, dict ที่จะส่งเป็น JSON)"""
    # ตัวเลข 0/1 เท่านั้น ห้าม true/false ; ค่า None = pack() ไม่ส่ง key นั้น
    obj = {"warning": v["warning"], "devices": v["devices"], "online": 1,
           "pot": v["pot"], "touch": v["touch"], "tilt": v["tilt"],
           "btn": v["btn"]}
    if v["mic"] is not None:
        obj["mic"] = v["mic"]
    for k in EXTRA:
        if v.get(k) is not None:
            obj[k] = v[k]
    return PREFIX + "eva1/state", obj


def pack(obj):
    """JSON แบบไม่มีช่องว่าง ทศนิยม 1 ตำแหน่ง เพื่อให้ไม่เกิน 255 B"""
    out = []
    for k in obj:
        x = obj[k]
        x = "%.1f" % x if isinstance(x, float) else x
        if x is not None:    # อ่านไม่ได้: ไม่ส่ง key นี้ (ไม่ใช่ส่ง 0)
            out.append('"%s":%s' % (k, x))
    return "{" + ",".join(out) + "}"

# ===== ตั้งค่า (แก้ได้) =====
CLIENT = "bento-eva-board"   # ชื่อบอร์ดบน broker (ห้ามซ้ำกับบอร์ดอื่น)
WARN_POT = 70                # ลูกบิดถึงเท่านี้ % = เตือน
LOOP_MS = 100                # อ่านและวาดทุก 100 ms
SEND_MS = 1000               # ส่งซ้ำทุก 1 วินาที
RETRY_MS = 10000             # เวลารอก่อนลองใหม่ (scene_connect ตั้ง)
RUN_MS = 1800000             # ทำงาน 30 นาทีแล้วจบ

# ===== สี =====
BG, CARD, EDGE = 0x101018, 0x181C21, 0x293442
T1, T2 = 0xE7EFF7, 0x9CA6B5
OK, WARN, BAD, ACC = 0x39BA84, 0xF7B642, 0xF7615A, 0x4A9EFF
C_CAP, C_POT, C_IMU, C_MIC = 0x00BCD4, 0x8BC34A, 0x4CAF50, 0xE040FB


def clamp(v, lo, hi):
    return lo if v < lo else hi if v > hi else v


# ===== อ่านค่าจากบอร์ด (อ่านไม่ได้ = None: ไม่ส่งค่านั้น จอขึ้น --) =====
led_red = gpio.led(0)
btn_user = gpio.button(0)
try:
    btn_user2 = gpio.button(1)  # ปุ่ม USER ที่ 2 (เฟิร์มแวร์ Eva รุ่นใหม่)
except Exception:
    btn_user2 = None
leds = []
for i in range(3):
    try:
        leds.append(("led" + str(i + 1), gpio.led(i)))
    except Exception:
        pass
# ไมค์ต้องเปิดก่อนจึงอ่านได้
try:
    mic.start()
except Exception:
    mic = None


def read_all():
    v = {"touch": None, "pot": None, "mic": None, "tilt": None, "btn": None,
         "devices": 0}
    n = 0
    try:
        b0, b1 = sensors.capsense.buttons()
        v["cap0"], v["cap1"] = 1 if b0 else 0, 1 if b1 else 0
        v["touch"] = 1 if (b0 or b1) else 0
        n += 1
    except Exception:
        pass
    try:
        v["slider"] = clamp(int(sensors.capsense.slider()), 0, 100)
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
        v["ax"], v["ay"], v["az"] = float(ax), float(ay), float(az)
        n += 1
    except Exception:
        pass
    try:
        gx, gy, gz = sensors.bmi270.gyroscope()
        v["gx"], v["gy"], v["gz"] = int(gx), int(gy), int(gz)
    except Exception:
        pass
    try:
        v["head"] = int(sensors.bmm350.heading()) % 360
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
    if btn_user2 is not None:
        try:
            v["btn2"] = 1 if btn_user2.is_pressed() else 0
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
NB = "...ต่อ Scene" if BROKER else "จับคู่ BENTO IDE ใน Scene"
link_l = ui.Label(NB,
                  x=470, y=12, color=WARN, value=20, w=310)


def card(x, y, w, h, title, col):
    ui.Panel(x=x, y=y, w=w, h=h, color=CARD, min=col, max=12, value=1)
    ui.Label(title, x=x + 10, y=y + 4, color=col, value=20)


card(8, 46, 250, 130, "CapSense", C_CAP)
cap_l = ui.Label("touch --", x=18, y=82, color=T1, value=20)
slider_bar = ui.Bar(x=18, y=118, w=226, h=18, min=0, max=100, value=0,
                    color=C_CAP)
slider_bar.color(C_CAP)
slider_l = ui.Label("slider --%", x=18, y=142, color=T2, value=20)

card(266, 46, 250, 130, "Pot", C_POT)
pot_l = ui.Label("-- %", x=276, y=82, color=T1, value=24)
pot_bar = ui.Bar(x=276, y=118, w=226, h=18, min=0, max=100, value=0,
                 color=C_POT)
pot_bar.color(C_POT)
ui.Label("warn at " + str(WARN_POT) + "%", x=276, y=142, color=T2, value=20)

card(524, 46, 260, 130, "IMU tilt", C_IMU)
tilt_l = ui.Label("-- deg", x=534, y=82, color=T1, value=24)
tilt_bar = ui.Bar(x=534, y=118, w=236, h=18, min=0, max=90, value=0,
                  color=C_IMU)
tilt_bar.color(C_IMU)
head_l = ui.Label("compass --", x=534, y=142, color=T2, value=20)

# บน Emulator ค่าไมค์เป็นค่าจำลอง บนบอร์ดจริงเป็นเสียงจริง
card(8, 186, 250, 130, "Mic level", C_MIC)
mic_l = ui.Label("--", x=18, y=222, color=T1, value=24)
mic_bar = ui.Bar(x=18, y=258, w=226, h=18, min=0, max=100, value=0,
                 color=C_MIC)
mic_bar.color(C_MIC)

card(266, 186, 250, 130, "Button + LED", ACC)
btn_l = ui.Label("USER: --", x=276, y=216, color=T1, value=20)
btn2_l = ui.Label("USER 2: --", x=276, y=244, color=T1, value=20)
led_l = ui.Label("LED red: off", x=276, y=274, color=T2, value=20)

card(524, 186, 260, 130, "Scene", OK)
warn_l = ui.Label("warning: --", x=534, y=222, color=T1, value=24)
dev_l = ui.Label("devices: 0", x=534, y=258, color=T2, value=20)

sent_l = ui.Label("sent 0", x=16, y=330, color=T2, value=20, w=600)
topic_l = ui.Label(" ", x=16, y=360, color=T2, value=20, w=660)
ui.poll()

# ===== วนลูป =====
link_up = False
last_try = time.ticks_add(time.ticks_ms(), 300 - RETRY_MS)  # จอขึ้นก่อน
last_sent = 0
prev_warn = -1
n_sent = 0
n_lost = 0
t0 = time.ticks_ms()


def broker_connect(link_id):
    if BROKER_USER:
        link = mqtt.connect(BROKER, BROKER_PORT, tls=BROKER_TLS,
                            client_id=link_id, username=BROKER_USER,
                            password=BROKER_PASS, keepalive=60)
    elif BROKER is True:     # reTerminal ที่จับคู่แล้ว: ต่อตามที่จำไว้
        link = mqtt.connect()
    else:
        link = mqtt.connect(BROKER, BROKER_PORT, tls=BROKER_TLS,
                            client_id=link_id, keepalive=60)
    return link


def scene_connect(link_id):  # เงียบ: ลองใหม่หลัง 10 30 แล้วทุก 60 วิ
    global RETRY_MS, TRIED, NB
    RETRY_MS, TRIED = (10, 30, 60)[min(TRIED, 2)] * 1000, TRIED + 1
    NB = "ต่อไม่ได้ ลองใหม่ %d วิ" % (RETRY_MS // 1000)  # ถ้า connect โยน OSError
    time.sleep_ms(100)       # ให้จอวาด "...ต่อ Scene" ก่อน connect บล็อก
    t = time.ticks_ms()
    paired = hasattr(mqtt, "paired") and mqtt.paired()
    # พิมพ์ชื่อ ที่อยู่ หรือพอร์ตอื่นเอง: ต่อตามที่พิมพ์ ไม่ใช้ TLS ที่จับคู่
    tls = type(paired) is dict and not BROKER_USER and (
        BROKER == paired["host"] and paired.get("tls_port")
        and BROKER_PORT in (paired["port"], paired["tls_port"]))
    link = mqtt.connect(tls=True) if tls else broker_connect(link_id)
    t = time.ticks_diff(time.ticks_ms(), t)
    if link:
        RETRY_MS, TRIED, NB = 10000, 0, "ลองใหม่ 10 วิ"  # ใช้ตอนหลุด
        return link
    if t < 2500 and not BROKER_USER:  # ตอบทันที: ลองใหม่ทุก 10 วิ
        RETRY_MS, TRIED = 10000, 0
    if t >= 2500:            # เงียบจนหมดเวลา: เครื่องปิด หรือคนละวง
        NB = "Scene ไม่ตอบ รอ %d วิ" % (RETRY_MS // 1000)
    elif BROKER_USER:        # ตอบทันทีว่าไม่รับ
        NB = "ตรวจชื่อ รหัส และพอร์ต"
    elif type(paired) is dict and not tls and (
            BROKER == paired["host"] and BROKER_PORT != paired["port"]):
        NB = "พอร์ตไม่ตรง จับคู่ใหม่"
    else:                    # Scene ปิดอยู่ หรือไม่รู้จักบอร์ดนี้
        NB = "เปิด Scene หรือจับคู่" + ("ใหม่" if paired else "")
    RETRY_MS += t            # นับเวลารอจากตอนที่ connect จบ
    return link


def connect():
    # paired with Scene: the board logs in as itself
    paired = hasattr(mqtt, "paired") and mqtt.paired()
    link_id = None if paired else CLIENT
    return scene_connect(link_id)
if not BROKER:  # ยังไม่จับคู่ และ SCENE_IP ว่าง: ไม่ต่อ
    print("จับคู่ BENTO IDE หรือวาง 5 บรรทัด · Pair or paste 5")
print("Eva -> Scene started. BROKER:", BROKER or "(none)")
try:
    while time.ticks_diff(time.ticks_ms(), t0) < RUN_MS:
        now = time.ticks_ms()
        ui.poll()
        v = read_all()

        # --- จอ ---
        b0 = "ON" if v.get("cap0") else "---"
        b1 = "ON" if v.get("cap1") else "---"
        cap_l.text("B0:{} B1:{}".format(b0, b1) if "cap0" in v else "touch --")
        slider_bar.value(v.get("slider", 0))
        slider_l.text("slider {}%".format(v.get("slider", "--")))
        pot_l.text("{} %".format("--" if v["pot"] is None else v["pot"]))
        pot_bar.value(v["pot"] or 0)
        tilt_l.text("-- deg" if v["tilt"] is None else "%+.1f deg" % v["tilt"])
        tilt_bar.value(clamp(int(abs(v["tilt"] or 0)), 0, 90))
        head_l.text("compass " + (str(v["head"]) + " deg" if "head" in v
                                  else "--"))
        mic_l.text("--" if v["mic"] is None else str(v["mic"]))
        mic_bar.value(v["mic"] or 0)
        btn_l.text("USER: " + ("--" if v["btn"] is None else "PRESSED" if v["btn"] else "released"))
        # เฟิร์มแวร์รุ่นเก่าไม่มีปุ่มที่ 2 หรืออ่านไม่ได้: "--"
        state = "PRESSED" if v.get("btn2") else "released"
        btn2_l.text("USER 2: " + (state if "btn2" in v else "--"))
        if v["warning"]:
            led_red.on()
        else:
            led_red.off()
        led_l.text("LED red: " + ("on" if v["warning"] else "off"))
        for key, one in leds:
            try:
                v[key] = 1 if one.value() else 0
            except Exception:
                pass
        warn_l.text("warning: {}".format("--" if v["warning"] is None else v["warning"]))
        warn_l.color(BAD if v["warning"] else T1)
        dev_l.text("devices: {}".format(v["devices"]))

        # --- ส่งขึ้น Scene ---
        if BROKER and mqtt is not None:
            if not link_up and time.ticks_diff(now, last_try) >= RETRY_MS:
                last_try = now
                link_l.text("...ต่อ Scene")
                link_l.color(WARN)
                try:
                    link_up = bool(connect())
                except OSError:
                    link_up = False
                link_l.text("linked" if link_up else NB)
                link_l.color(OK if link_up else WARN)
            if link_up and (v["warning"] != prev_warn or
                            time.ticks_diff(now, last_sent) >= SEND_MS):
                topic, obj = contract(v)
                body = pack(obj)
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
                    link_up, last_try = False, now
                    link_l.text("link lost  " + NB)
                    link_l.color(BAD)
        time.sleep_ms(LOOP_MS)
finally:
    led_red.off()
    if mic is not None:
        try:
            mic.stop()
        except Exception:
            pass
    # Eva mqtt ไม่มี last-will: ก่อนจบบอกเองว่าออฟไลน์ (ถอดสายกลางคันทำไม่ได้)
    if link_up:
        try:
            mqtt.publish(PREFIX + "eva1/state", '{"online":0}')
        except OSError:
            pass
print("Eva -> Scene done. sent", n_sent, "lost", n_lost)
