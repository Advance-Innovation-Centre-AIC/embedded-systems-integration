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
# reTerminal ของคุณใน BENTO Scene: จอบอร์ดแสดงปุ่ม F1 F2 F3 O กับไฟ USR
# และสถานะเดียวกันไปขึ้นที่ชิ้น reTerminal ใน Scene
# กดปุ่มใดก็ได้ ไฟ USR ติด แล้วส่งขึ้น <PREFIX>rt1/state ทุก SEND_MS
# (และทันทีเมื่อปุ่มหรือไฟเปลี่ยน)
# ไม่มี Scene: จอยังทำงานปกติ ป้ายสายเป็น NO BROKER
import time, json, ui, gpio, sensors
try:
    import sense
except ImportError:
    sense = None
try:
    import mqtt
except ImportError:
    mqtt = None

# ===== สัญญากับชิ้น reTerminal ใน Scene: แก้ที่นี่ที่เดียว =====
# ส่งเฉพาะ key ที่อ่านได้จริง (PLC ไม่มีบนบอร์ดนี้ จึงไม่ส่ง) ค่า None = อ่านไม่ได้ = ไม่ใส่ key
# ตัวเลข 0/1 เท่านั้น ห้าม true/false ; ยาวเกิน 255 B บอร์ดตัดทิ้ง
def motion_obj(v):
    """esi/rt1/motion: tilt_x = roll, tilt_y = pitch (sense.tilt(), องศา จากท่าตอนเริ่ม),
    shake = |ความเร่ง - 9.81| m/s^2 ทศนิยม 1 ตำแหน่ง, motion = shake เกินเกณฑ์ 0/1"""
    mo = {}
    for k in ("motion", "tilt_x", "tilt_y", "shake"):
        if v[k] is not None:
            mo[k] = v[k]
    return mo


def contract(v):
    """v = ค่าที่อ่านได้ -> [(หัวข้อ, dict ที่จะส่งเป็น JSON), ...]"""
    st = {
        "connected_devices": v["devices"],
        "scan_cycle_time": v["scan_ms"],
        "usr_led": v["led"],
        "key_f1": v["keys"][0],
        "key_f2": v["keys"][1],
        "key_f3": v["keys"][2],
        "key_o": v["keys"][3],
        "online": 1,
    }
    if v["cpu"] is not None:
        st["cpu_usage"] = v["cpu"]
    out = [(PREFIX + "rt1/state", st)]
    # ค่าที่เหลือ ไปขึ้นชิ้นเซนเซอร์ข้างบอร์ด
    io = {}
    for k in ("sta_red", "sta_green"):
        if v[k] is not None:
            io[k] = v[k]
    if io:
        out.append((PREFIX + "rt1/io", io))
    if v["lux"] is not None:
        out.append((PREFIX + "rt1/env", {"lux": v["lux"]}))
    mo = motion_obj(v)
    if mo:
        out.append((PREFIX + "rt1/motion", mo))
    return out

# ===== ตั้งค่า (แก้ได้) =====
CLIENT = "bento-rt-board"    # ชื่อบอร์ดบน broker (ห้ามซ้ำกับบอร์ดอื่น)
LED_ANY = 0                  # ไฟ USR ติดเมื่อกดปุ่มใดก็ได้
SLOW_MS = 1000               # อ่านแสง / CPU ทุก 1 วินาที
IMU_MS = 200                 # อ่านการเอียง / เขย่า (LIS3DH) ทุก 200 ms ให้เห็นขยับทันที
MOVE_SHAKE = 2.5             # shake เกินนี้ = เคลื่อนไหว (บอร์ดจริงวางนิ่งอ่าน 0.8-1.0: LIS3DH ขนาด 10.77 แทน 9.81) ยังไม่ยืนยันกับการเขย่าจริง
LOOP_MS = 50                 # อ่านปุ่มทุก 50 ms
SEND_MS = 1000               # ส่งซ้ำทุก 1 วินาที
RETRY_MS = 10000             # ต่อ broker ไม่ได้: ลองใหม่ทุก 10 วินาที
RUN_MS = 1800000             # ทำงาน 30 นาทีแล้วจบ

# ===== สี =====
BG, BODY, KEY, HOT = 0x2B2F33, 0x1E2124, 0x4A5056, 0x3FB984
T1, T2, WARN, BAD = 0xF0F2F4, 0xB8BEC4, 0xF2C230, 0xF7615A

# ===== จอ: เต็มจอ ย่อขยายจากกริด 792x398 =====
ui.mode(ui.FULLSCREEN)
W, H = ui.width(), ui.height()


def sx(v):
    return v * W // 792


def sy(v):
    return v * H // 398


def panel(x, y, w, h, c, r=12):
    return ui.Panel(None, sx(x), sy(y), sx(w), sy(h), c, c, r)


def label(s, x, y, v=20, c=T2):  # ไทยใช้ขนาด 20 ขึ้นไป
    return ui.Label(s, sx(x), sy(y), value=v, color=c)


ui.screen()
panel(0, 0, 792, 398, BG, 0)
label("reTerminal -> BENTO Scene", 24, 14, 24, T1)
link_l = label("NO BROKER" if not BROKER else "connecting...", 470, 18, 20, WARN)
panel(96, 70, 600, 220, BODY, 24)
names = ["F1", "F2", "F3", "O"]
keys = []
xs = (150, 280, 410, 540)
for i in range(4):
    keys.append(panel(xs[i], 120, 100, 80, KEY, 12))
    label(names[i], xs[i] + 36, 146, 24, T1)
led_l = label("USR LED: off", 120, 224, 20, T2)
sent_l = label("sent 0", 24, 310, 20, T2)
topic_l = label("", 24, 345, 20, T2)

lux_l = label("LUX --", 120, 258, 20, T2)
imu_l = label("IMU tilt -- --  shake --", 300, 258, 20, T2)
cpu_l = None                 # แสดงเฉพาะเมื่ออ่าน /proc/stat ได้ (บอร์ดจริง: sandbox มองไม่เห็น จึงไม่มีป้าย)

led = gpio.led(LED_ANY)
# reTerminal มี 3 ไฟ: USR (0), STA_RED (1), STA_GREEN (2) (gpio.board_info ของเครื่องจริง)
sta = {}
for _k, _i in (("red", 1), ("green", 2)):
    try:
        sta[_k] = gpio.led(_i)
        sta[_k].off()
    except Exception:
        sta[_k] = None
sta_cmd = {"red": 0, "green": 0}
keys_prev = [0, 0, 0, 0]


def sta_state(k):
    try:
        return 1 if sta[k].value() else 0
    except Exception:
        return None
btns = [gpio.button(i) for i in range(4)]


_cpu_prev = [None, None]


def read_cpu():
    """CPU % จาก /proc/stat ระหว่างสองครั้งที่อ่าน (อ่านไม่ได้ = None)"""
    try:
        f = open("/proc/stat")
        p = f.readline().split()
        f.close()
        vals = [int(x) for x in p[1:9]]
        idle = vals[3] + vals[4]
        total = sum(vals)
    except Exception:
        return None
    last_t, last_i = _cpu_prev
    _cpu_prev[0], _cpu_prev[1] = total, idle
    if last_t is None or total == last_t:
        return None
    return max(0, min(100, int(round(100 * (1 - (idle - last_i) / (total - last_t))))))


def read_slow(v):
    """ทุก SLOW_MS: แสง LTR-303, การเขย่าจาก LIS3DH, CPU"""
    try:
        v["lux"] = int(round(sensors.ltr303.lux()))
    except Exception:
        v["lux"] = None
    v["cpu"] = read_cpu()
    n = 1                                   # ปุ่มกับไฟ USR ของบอร์ดเอง
    n += (v["lux"] is not None) + (v["tilt_x"] is not None)
    v["devices"] = n


def read_imu(v):
    """ทุก IMU_MS: tilt (roll, pitch) และ shake จาก LIS3DH ผ่านโมดูล sense"""
    try:
        roll, pitch = sense.tilt()                  # องศา จากท่าที่วางตอนเริ่มอ่าน
        v["tilt_x"], v["tilt_y"] = round(roll, 1), round(pitch, 1)
    except Exception:
        v["tilt_x"] = v["tilt_y"] = None
    try:
        sh = sense.shake()
        v["shake"] = round(sh, 1)
        v["motion"] = 1 if sh > MOVE_SHAKE else 0
    except Exception:
        v["shake"] = v["motion"] = None


def broker_connect(link_id):
    if BROKER_USER:
        link = mqtt.connect(BROKER, BROKER_PORT, client_id=link_id,
                            username=BROKER_USER, password=BROKER_PASS)
    else:
        link = mqtt.connect(BROKER, BROKER_PORT, client_id=link_id)
    return link


def connect():
    # paired with Scene: the board logs in as itself
    paired = hasattr(mqtt, "paired") and mqtt.paired()
    link_id = None if paired else CLIENT
    if type(paired) is dict and paired.get("tls_port"):
        return mqtt.connect(tls=True)
    return broker_connect(link_id)



# ===== วนลูป =====
link_up = False
last_try = -RETRY_MS
last_sent = 0
last_slow = -SLOW_MS
slow = {"lux": None, "motion": None, "cpu": None, "devices": 1,
        "tilt_x": None, "tilt_y": None, "shake": None}
last_imu = -IMU_MS
imu_sent = None
last_motion_sent = 0
prev = None
n_sent = 0
scan_ms = 0.0
t0 = time.ticks_ms()
if not BROKER:  # SCENE_IP ว่าง: ยังไม่ต่อ
    print("จับคู่ BENTO IDE หรือวาง 5 บรรทัด · Pair or paste 5")
print("reTerminal -> Scene started. BROKER:", BROKER or "(none)")
try:
    while time.ticks_diff(time.ticks_ms(), t0) < RUN_MS:
        now = time.ticks_ms()
        ui.poll()
        keys_now = [1 if b.is_pressed() else 0 for b in btns]
        any_key = 1 if any(keys_now) else 0
        if any_key:
            led.on()
        else:
            led.off()
        # F1 กด = สลับ STA_RED ; F2 กด = สลับ STA_GREEN (ทุกปุ่มทำให้ USR ติดตอนกดค้าง)
        for _i, _k in ((0, "red"), (1, "green")):
            if keys_now[_i] and not keys_prev[_i] and sta[_k] is not None:
                sta_cmd[_k] = 0 if sta_cmd[_k] else 1
                try:
                    sta[_k].on() if sta_cmd[_k] else sta[_k].off()
                except Exception:
                    pass
        keys_prev = keys_now
        if time.ticks_diff(now, last_slow) >= SLOW_MS:
            last_slow = now
            read_slow(slow)
            lux_l.text("LUX " + ("--" if slow["lux"] is None
                                 else "{} lx".format(slow["lux"])))
            if slow["cpu"] is not None:
                if cpu_l is None:
                    cpu_l = label("cpu --", 480, 224, 20, T2)
                cpu_l.text("cpu {}%".format(slow["cpu"]))
        if time.ticks_diff(now, last_imu) >= IMU_MS:
            last_imu = now
            read_imu(slow)
            imu_l.text("IMU tilt {} {}  shake {}".format(
                "--" if slow["tilt_x"] is None else "{:+.0f}".format(slow["tilt_x"]),
                "--" if slow["tilt_y"] is None else "{:+.0f}".format(slow["tilt_y"]),
                "--" if slow["shake"] is None else "{:.1f}".format(slow["shake"])))
        v = {"keys": keys_now, "led": any_key, "scan_ms": scan_ms,
             "lux": slow["lux"], "motion": slow["motion"], "cpu": slow["cpu"],
             "tilt_x": slow["tilt_x"], "tilt_y": slow["tilt_y"],
             "shake": slow["shake"],
             "devices": slow["devices"],
             "sta_red": sta_state("red") if sta["red"] else None,
             "sta_green": sta_state("green") if sta["green"] else None}

        state = (tuple(keys_now), any_key, v["sta_red"], v["sta_green"])
        if state != prev:
            for i in range(4):
                keys[i].color(HOT if keys_now[i] else KEY)
            led_l.text("USR {}  RED {}  GREEN {}".format(
                "on" if any_key else "off",
                "--" if v["sta_red"] is None else v["sta_red"],
                "--" if v["sta_green"] is None else v["sta_green"]))

        if BROKER and mqtt is not None:
            if not link_up and time.ticks_diff(now, last_try) >= RETRY_MS:
                last_try = now
                try:
                    link_up = bool(connect())
                except OSError:
                    link_up = False
                link_l.text("linked" if link_up else "no link, retry 10s")
                link_l.color(HOT if link_up else WARN)
            if link_up and (state != prev or
                            time.ticks_diff(now, last_sent) >= SEND_MS):
                try:
                    for topic, obj in contract(v):
                        body = json.dumps(obj)
                        if len(body) <= 255:
                            mqtt.publish(topic, body)
                            n_sent += 1
                            topic_l.text(topic)
                    last_sent = now
                    sent_l.text("sent {}".format(n_sent))
                except OSError:
                    link_up = False
                    link_l.text("link lost, retry 10s")
                    link_l.color(BAD)
            # การเอียง/เขย่าเปลี่ยน: ส่งหัวข้อ motion ทันที (ไม่เกินทุก IMU_MS)
            sig = (round(slow["tilt_x"] or 0), round(slow["tilt_y"] or 0),
                   round((slow["shake"] or 0) * 2))
            if (link_up and sig != imu_sent and
                    time.ticks_diff(now, last_motion_sent) >= IMU_MS):
                try:
                    mo = motion_obj(v)
                    if mo:
                        mqtt.publish(PREFIX + "rt1/motion", json.dumps(mo))
                        n_sent += 1
                    imu_sent = sig
                    last_motion_sent = now
                except OSError:
                    link_up = False
        prev = state
        time.sleep_ms(LOOP_MS)
        # รอบอ่านจริง (ms) ส่งเป็น scan_cycle_time ของชิ้นใน Scene
        scan_ms = round(float(time.ticks_diff(time.ticks_ms(), now)), 1)
finally:
    led.off()
    for _o in sta.values():
        if _o is not None:
            try:
                _o.off()
            except Exception:
                pass
    if link_up:
        try:
            mqtt.publish(PREFIX + "rt1/state", '{"online":0}')
        except OSError:
            pass
print("reTerminal -> Scene done. sent", n_sent)
