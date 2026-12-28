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
# TESAIoT Dev Kit ของคุณใน BENTO Scene: จอบอร์ดแสดงค่าจริงทุกตัว และค่าเดียวกันไปขึ้นที่ชิ้นของบอร์ดใน Scene
# ส่งขึ้น 4 หัวข้อทุก SEND_MS (และทันทีเมื่อ "เตือน" หรือไฟดวงใดเปลี่ยน):
#   <PREFIX>dk1/state   บอร์ดเอง: pot tilt mic btn warning devices online
#   <PREFIX>dk1/env     อุณหภูมิ ความชื้น ความดันอากาศ
#   <PREFIX>dk1/motion  ไจโร สนามแม่เหล็ก เรดาร์ และการเคลื่อนไหว
#   <PREFIX>dk1/io      ไฟ led1 led2 led_r led_g led_b (led_on = ติดอย่างน้อยหนึ่งดวง) ปุ่ม SW5 SW6 CapSense ลูกบิด VR2-4
# ไฟตามมือ: กด USER = สลับ LED1 ; ลูกบิด VR1 เกินเกณฑ์ = RGB แดง ; ค้างกด SW6 = เขียว ; ค้างกด SW5 = น้ำเงิน ; เขย่าบอร์ด = LED2
#   <PREFIX>dk1/gpio    ขา header P13.0 P13.3 P13.4 P13.5 P13.6 P13.7 (1 = ปล่อยลอย, 0 = ต่อ GND)
# ปิดการอ่านขา header: ตั้ง READ_HEADER = False ถ้าโปรแกรมของคุณใช้ขาเหล่านี้เป็นเอาต์พุต
# (การอ่านจะตั้งขาเป็นอินพุต pull-up ทับค่าที่โปรแกรมของคุณขับอยู่)
# อ่านไม่ได้ = ไม่ส่ง key นั้น (ไม่ส่งค่าปลอม) ไม่มี Scene: จอยังทำงานปกติ ป้ายสายเป็น NO BROKER
import time, json, math, ui, gpio, sensors
try:
    import mqtt
except ImportError:
    mqtt = None
try:
    import mic
except ImportError:
    mic = None
try:
    import pots
except ImportError:
    pots = None
try:
    import buttons
except ImportError:
    buttons = None
try:
    import header
except ImportError:
    header = None

# ===== สัญญากับชิ้นของบอร์ดใน Scene: แก้ที่นี่ที่เดียว =====
# คืนรายการ (หัวข้อ, dict ที่จะส่งเป็น JSON) ข้อความละไม่เกิน 255 B (ยาวเกินบอร์ดตัดทิ้ง)
# ตัวเลข 0/1 เท่านั้น ห้าม true/false ; ค่า None = อ่านไม่ได้ = ไม่ใส่ key
def put(obj, key, val):
    if val is not None:
        obj[key] = val


def contract(v):
    """v = ค่าที่อ่านได้ทั้งหมด -> [(หัวข้อ, dict), ...]"""
    st = {"online": 1}
    for k in ("warning", "devices", "pot", "tilt", "mic", "btn"):
        put(st, k, v[k])
    env = {}
    for k in ("temperature", "humidity", "pressure"):
        put(env, k, v[k])
    mo = {}
    for k in ("gyro_x", "gyro_y", "gyro_z", "tilt_x", "tilt_y", "shake",
              "heading", "mag", "presence", "motion"):
        put(mo, k, v[k])
    io = {}
    for k in ("led_on", "led1", "led2", "led_r", "led_g", "led_b", "btn1", "btn2", "cap0", "cap1",
              "slider", "pot2", "pot3", "pot4"):
        put(io, k, v[k])
    gp = {}
    if READ_HEADER:
        for k in HDR_KEYS:
            put(gp, k, v[k])
    out = [(PREFIX + "dk1/state", st)]
    for name, obj in (("env", env), ("motion", mo), ("io", io), ("gpio", gp)):
        if obj:                      # ไม่มี key เลย = ไม่ส่งหัวข้อนั้น
            out.append((PREFIX + "dk1/" + name, obj))
    return out

# ===== ตั้งค่า (แก้ได้) =====
CLIENT = "bento-dk-board"    # ชื่อบอร์ดบน broker (ห้ามซ้ำกับบอร์ดอื่น)
WARN_POT = 70                # ลูกบิด VR1 ถึงเท่านี้ % = เตือน
LOOP_MS = 100                # อ่านค่าเร็วและวาดทุก 100 ms
SLOW_MS = 1000               # อ่านค่าช้า (อุณหภูมิ ความดัน เรดาร์ ฯลฯ) ทุก 1 วินาที
IMU_MS = 200                 # ไจโร + เข็มทิศ ทุก 200 ms ให้เห็นขยับตามมือ
SEND_MS = 1000               # ส่งซ้ำทุก 1 วินาที
RETRY_MS = 10000             # ต่อ broker ไม่ได้: ลองใหม่ทุก 10 วินาที
RUN_MS = 1800000             # ทำงาน 30 นาทีแล้วจบ
MOVE_ACCEL = 1.5             # m/s^2 ที่ต่างจากแรงโน้มถ่วง = เคลื่อนไหว
MOVE_GYRO = 30.0             # องศา/วินาที ที่เกินนี้ = เคลื่อนไหว
G = 9.80665
READ_HEADER = False         # True = อ่านขา header P13.x ด้วย (ดูคำเตือนบนหัวไฟล์) ; ค่าเริ่มต้น False = ไม่แตะขา ไม่มีแถว P13 บนจอ
# header.gpio_in(0..5) = P13.0 P13.3 P13.4 P13.5 P13.6 P13.7 (ดู mod_qwa309_header.c)
HDR_KEYS = ("p13_0", "p13_3", "p13_4", "p13_5", "p13_6", "p13_7")
# แม่เหล็ก: เฟิร์มแวร์เก่าหาร raw ด้วย 14.55 (XY) และ 9.0 (Z) อย่างเดียว ส่วนสูตรของ Bosch
# (BMM350_SensorAPI update_default_coefiecents) = 1e6/2^20 / (sens*INA*ADC*LUT) :
#   XY 0.0070700 uT/LSB, Z 0.0071750 uT/LSB  -> ตัวคูณแก้ของเฟิร์มแวร์เก่า
MAG_FIX_XY = 0.10287        # = 0.0070700 * 14.55
MAG_FIX_Z = 0.06457         # = 0.0071750 * 9.0
mag_old = None              # เฟิร์มแวร์เก่าไหม: ยังไม่รู้ ดูตอนอ่านค่าได้ครั้งแรก
MAG_BASE_N = 3              # เฉลี่ย 3 ค่าแรกเป็นค่าตอนเริ่มโปรแกรม
CAL_SPAN_UT = 50.0          # เข็มทิศพร้อมเมื่อช่วงกว้างของ X และ Y (min..max) ทั้งคู่ >= นี้ (uT) สนามแนวนอนไทย ~40 uT

# ===== สี =====
BG, CARD, EDGE = 0x101018, 0x181C21, 0x293442
T1, T2 = 0xE7EFF7, 0x9CA6B5
OK, WARN, BAD, ACC = 0x39BA84, 0xF7B642, 0xF7615A, 0x4A9EFF


def clamp(v, lo, hi):
    return lo if v < lo else hi if v > hi else v


# ===== ไฟบนบอร์ด: หาตำแหน่งจากชื่อ ไม่เดา =====
def led_index(name):
    try:
        names = gpio.board_info()["led_names"]
        return names.index(name)
    except Exception:
        return None


IDX = {"1": led_index("LED1"), "2": led_index("LED2"),
       "r": led_index("RGB_RED"), "g": led_index("RGB_GREEN"),
       "b": led_index("RGB_BLUE")}
LEDS = {k: (gpio.led(i) if i is not None else None) for k, i in IDX.items()}
led_red = LEDS["r"]
for _o in LEDS.values():                              # เริ่มจากดับทุกดวง
    if _o is not None:
        try:
            _o.off()
        except Exception:
            pass
led_cmd = {"1": 0, "2": 0, "r": 0, "g": 0, "b": 0}   # สิ่งที่โปรแกรมสั่งล่าสุด


def led_set(key, on):
    """สั่งไฟดวงหนึ่ง (เฉพาะเมื่อค่าเปลี่ยน) ; ไม่มีดวงนี้บนบอร์ด = ไม่ทำอะไร"""
    o = LEDS[key]
    on = 1 if on else 0
    if o is None or led_cmd[key] == on:
        return
    try:
        o.on() if on else o.off()
        led_cmd[key] = on
    except Exception:
        pass
btn_user = gpio.button(0)
if mic is not None:
    try:
        mic.start()
    except Exception:
        mic = None


try:                                # CapSense อ่านได้เมื่อเปิดสวิตช์ SW12 แล้วเริ่มบอร์ดใหม่: ลองครั้งเดียวตอนเริ่ม
    sensors.capsense.read()
    CAP_OK = True
except Exception:
    CAP_OK = False


def led_state(i):
    if i is None:
        return None
    try:
        return 1 if gpio.led(i).value() else 0
    except Exception:
        return None


V = {}
for _k in HDR_KEYS:
    V[_k] = None
for _k in ("tilt_x", "tilt_y", "shake", "heading", "led1", "led2", "pot", "tilt", "mic", "btn", "temperature", "humidity", "pressure",
           "gyro_x", "gyro_y", "gyro_z", "mag", "presence", "motion",
           "led_on", "led_r", "led_g", "led_b", "btn1", "btn2", "cap0",
           "cap1", "slider", "pot2", "pot3", "pot4"):
    V[_k] = None
V["warning"] = None
V["devices"] = 0
mag_base = None                 # ค่าแม่เหล็ก (uT) ตอนเริ่มโปรแกรม
mag_first = []
mag_min = [1e9, 1e9]            # min/max ของ X, Y (uT หลังแก้ตัวคูณ) นับตั้งแต่เริ่มโปรแกรม
mag_max = [-1e9, -1e9]
cal_pct = 0                     # ความคืบหน้าการหมุน 0-100 (แกนที่ช่วงน้อยกว่า / CAL_SPAN_UT)
acc = [None, None, None]        # m/s^2 ล่าสุด ใช้คำนวณ motion
gyr = [None, None, None]


def read_fast():
    """ทุก LOOP_MS: ปุ่ม ลูกบิด CapSense ความเอียง ไมค์"""
    n = 0
    try:
        if pots is not None and pots.ready():
            raw = pots.read_all()          # VR1..VR4 12 บิต 0..4095
            p = [clamp(int(round(r * 100 / 4095)), 0, 100) for r in raw]
            V["pot"], V["pot2"], V["pot3"], V["pot4"] = p[0], p[1], p[2], p[3]
            n += 1
        else:
            V["pot"] = V["pot2"] = V["pot3"] = V["pot4"] = None
    except Exception:
        V["pot"] = V["pot2"] = V["pot3"] = V["pot4"] = None
    try:
        if not CAP_OK:
            raise OSError
        b0, b1 = sensors.capsense.buttons()
        V["cap0"], V["cap1"] = 1 if b0 else 0, 1 if b1 else 0
        V["slider"] = clamp(int(sensors.capsense.slider()), 0, 100)
        n += 1
    except Exception:
        V["cap0"] = V["cap1"] = V["slider"] = None
    try:
        ax, ay, az = sensors.bmi270.acceleration()
        acc[0], acc[1], acc[2] = ax, ay, az
        # pitch (องศา) -90..90: นอนราบ = 0 ; ทศนิยม 1 ตำแหน่ง
        V["tilt"] = round(math.degrees(math.atan2(
            ax, math.sqrt(ay * ay + az * az))), 1)
        V["tilt_x"] = V["tilt"]                          # tilt_x = pitch (เดียวกับ tilt)
        V["tilt_y"] = round(math.degrees(math.atan2(
            ay, math.sqrt(ax * ax + az * az))), 1)       # tilt_y = roll
        V["shake"] = round(abs(math.sqrt(ax * ax + ay * ay + az * az) - G), 1)
        n += 1
    except Exception:
        V["tilt"] = V["tilt_x"] = V["tilt_y"] = V["shake"] = None
        acc[0] = None
    try:
        V["mic"] = clamp(int(mic.level()), 0, 100)
        n += 1
    except Exception:
        V["mic"] = None
    try:
        V["btn"] = 1 if btn_user.is_pressed() else 0
        n += 1
    except Exception:
        V["btn"] = None
    try:
        s6, s5 = buttons.read()            # SW6 = index 0, SW5 = index 1
        V["btn1"], V["btn2"] = 1 if s6 else 0, 1 if s5 else 0
        n += 1
    except Exception:
        V["btn1"] = V["btn2"] = None
    V["led1"] = led_state(IDX["1"])
    V["led2"] = led_state(IDX["2"])
    V["led_r"] = led_state(IDX["r"])
    V["led_g"] = led_state(IDX["g"])
    V["led_b"] = led_state(IDX["b"])
    on = [x for x in (V["led1"], V["led2"], V["led_r"], V["led_g"], V["led_b"])
          if x is not None]
    V["led_on"] = (1 if any(on) else 0) if on else None   # ไฟบนบอร์ดติดอย่างน้อยหนึ่งดวง
    return n


COMPASS_DIRS = ("N", "NE", "E", "SE", "S", "SW", "W", "NW")
CAL_OK = False       # เข็มทิศสอบเทียบแล้ว (cal_status()['valid'])
try:                 # เริ่มสอบเทียบใหม่: หมุนบอร์ดบนโต๊ะช้า ๆ ครบ 1 รอบ (ราว 10 วินาที)
    sensors.bmm350.cal_reset()
except Exception:
    pass


def mag_is_old():
    # เฟิร์มแวร์เก่า: ค่า = จำนวนนับ / 14.55 (แกน Z / 9.0) คูณกลับได้จำนวนเต็ม
    # เฟิร์มแวร์ใหม่: ค่าเป็น uT จริง คูณกลับแล้วมีเศษ
    for _ in range(4):
        x, y, z = sensors.bmm350.magnetic()
        for n in (x * 14.55, y * 14.55, z * 9.0):
            if abs(n - round(n)) > 0.1:
                return False
        time.sleep_ms(50)
    return True


def mag_middle():
    # เฟิร์มแวร์เก่าอ่านได้ค่าผิดเป็นบางครั้ง อ่านสามครั้งติดกันแล้วใช้ค่ากลาง
    # ของแต่ละแกน ค่าผิดค่าเดียวจึงไม่มีผล
    reads = [sensors.bmm350.magnetic() for _ in range(3)]
    return [sorted(axis)[1] for axis in zip(*reads)]


def read_mag():
    """magnetic(): mag = |B - B ตอนเริ่ม| (uT) และ min/max ของ X, Y สำหรับด่านเข็มทิศ"""
    global mag_base, cal_pct, mag_old
    try:
        if mag_old is None:
            mag_old = mag_is_old()
        mx, my, mz = mag_middle()
        if mag_old:                                             # แก้ตัวคูณเป็น uT ตามสูตร Bosch
            mx, my, mz = mx * MAG_FIX_XY, my * MAG_FIX_XY, mz * MAG_FIX_Z
        for a, val in ((0, mx), (1, my)):
            if val < mag_min[a]:
                mag_min[a] = val
            if val > mag_max[a]:
                mag_max[a] = val
        span = min(mag_max[0] - mag_min[0], mag_max[1] - mag_min[1])
        cal_pct = int(clamp(span * 100 / CAL_SPAN_UT, 0, 100))
        # เฟิร์มแวร์เก่าไม่ได้หักค่าเยื้องของชิป: ค่าเต็มไม่ใช่สนามโลก จึงส่ง "ขนาดที่เปลี่ยนจากตอนเริ่ม" (uT)
        if mag_base is None:
            mag_first.append((mx, my, mz))
            if len(mag_first) >= MAG_BASE_N:
                k = len(mag_first)
                mag_base = (sum(t[0] for t in mag_first) / k,
                            sum(t[1] for t in mag_first) / k,
                            sum(t[2] for t in mag_first) / k)
            V["mag"] = None
            return 0
        dx, dy, dz = mx - mag_base[0], my - mag_base[1], mz - mag_base[2]
        V["mag"] = round(math.sqrt(dx * dx + dy * dy + dz * dz), 1)
        return 1
    except Exception:
        V["mag"] = None
        return 0


def read_imu():
    """ทุก IMU_MS: ไจโร, motion, เข็มทิศ (heading() ป้อนตัวอย่างให้การสอบเทียบเอง)"""
    global CAL_OK
    n = 0
    try:
        gx, gy, gz = sensors.bmi270.gyroscope()                 # องศา/วินาที
        V["gyro_x"], V["gyro_y"], V["gyro_z"] = (
            round(gx, 1), round(gy, 1), round(gz, 1))
        gyr[0], gyr[1], gyr[2] = gx, gy, gz
        n += 1
    except Exception:
        V["gyro_x"] = V["gyro_y"] = V["gyro_z"] = None
        gyr[0] = None
    # motion = ค่าที่คำนวณเอง (firmware ไม่มี flag นี้): ต้องมีไจโรหรือเร่งที่อ่านได้
    if acc[0] is not None or gyr[0] is not None:
        m = 0
        if acc[0] is not None:
            a = math.sqrt(acc[0] ** 2 + acc[1] ** 2 + acc[2] ** 2)
            if abs(a - G) > MOVE_ACCEL:
                m = 1
        if gyr[0] is not None:
            g = math.sqrt(gyr[0] ** 2 + gyr[1] ** 2 + gyr[2] ** 2)
            if g > MOVE_GYRO:
                m = 1
        V["motion"] = m
    else:
        V["motion"] = None
    n += read_mag()
    try:
        h = sensors.bmm350.heading()            # 0 = เหนือ ; เรียกซ้ำ = ตัวอย่างสอบเทียบ
        CAL_OK = bool(sensors.bmm350.cal_status()["valid"])
        # ส่ง heading เฉพาะเมื่อสอบเทียบแล้ว: เฟิร์มแวร์บอก valid (รุ่นเก่าบอกเร็วเกิน ที่ ~1.5 uT) และ
        # โปรแกรมเห็นช่วงกว้าง X, Y >= CAL_SPAN_UT ทั้งคู่ (หมุนครบรอบจริง) ก่อนนั้นค่ามีอคติ
        V["heading"] = int(round(h)) % 360 if (CAL_OK and cal_pct >= 100) else None
        n += 1
    except Exception:
        V["heading"] = None
        CAL_OK = None                           # เซนเซอร์อ่านไม่ได้: จอแสดง "--"
    return n


def read_slow():
    """ทุก SLOW_MS: เซนเซอร์ที่อ่านช้าหรือผ่านแกนอื่น"""
    n = 0
    try:
        t, h = sensors.sht40.temperature_humidity()
        V["temperature"], V["humidity"] = round(t, 1), round(h, 1)
        n += 1
    except Exception:
        V["temperature"] = V["humidity"] = None
    try:
        V["pressure"] = round(sensors.dps368.pressure(), 1)     # hPa
        n += 1
    except Exception:
        V["pressure"] = None
    if READ_HEADER and header is not None:
        try:
            for i, k in enumerate(HDR_KEYS):
                V[k] = 1 if header.gpio_in(i) else 0
            n += 1
        except Exception:
            for k in HDR_KEYS:
                V[k] = None
    try:
        V["presence"] = 1 if sensors.radar()["presence"] else 0
        n += 1
    except Exception:
        V["presence"] = None
    return n


# ===== จอ: ตารางค่าเรียบง่าย (กริด 792x398) ค่าเดียวกับที่ส่ง =====
ui.screen()
time.sleep_ms(200)
ui.Panel(x=0, y=0, w=792, h=398, color=BG, min=BG, max=0, value=0)
ui.Label("Dev Kit -> BENTO Scene", x=16, y=6, color=T1, value=24)
link_l = ui.Label("NO BROKER" if not BROKER else "connecting...",
                  x=470, y=10, color=WARN, value=20, w=310)
ui.Panel(x=8, y=42, w=384, h=290, color=CARD, min=EDGE, max=12, value=1)
ui.Panel(x=400, y=42, w=384, h=290, color=CARD, min=EDGE, max=12, value=1)
# แถวละหนึ่งค่า ป้ายชัดทีละตัว (แถว Cap ขึ้นเมื่ออ่าน CapSense ได้เท่านั้น)
LEFT = ["pot", "pot2", "pot3", "pot4", "sw6", "sw5", "btn", "tilt", "mic", "led"]
if CAP_OK:
    LEFT.append("cap")
if READ_HEADER:
    LEFT.append("hdr")
RIGHT = ["temp", "hum", "press", "gyro", "shake", "compass", "mag", "radar",
         "move", "warn", "dev"]
ROW = 26
cells = {}
for i, k in enumerate(LEFT):
    cells[k] = ui.Label("", x=18, y=46 + i * ROW, color=T1, value=20, w=370)
for i, k in enumerate(RIGHT):
    cells[k] = ui.Label("", x=410, y=46 + i * ROW, color=T1, value=20, w=370)
sent_l = ui.Label("sent 0", x=16, y=340, color=T2, value=20, w=760)
topic_l = ui.Label("", x=16, y=368, color=T2, value=20, w=760)
ui.poll()


def f(x, fmt, unit=""):
    return "--" if x is None else (fmt.format(x) + unit)


def draw():
    cells["pot"].text("VR1 knob   " + f(V["pot"], "{}", " %"))
    cells["pot2"].text("VR2 knob   " + f(V["pot2"], "{}", " %"))
    cells["pot3"].text("VR3 knob   " + f(V["pot3"], "{}", " %"))
    cells["pot4"].text("VR4 knob   " + f(V["pot4"], "{}", " %"))
    cells["sw6"].text("SW6        " + f(V["btn1"], "{}"))
    cells["sw5"].text("SW5        " + f(V["btn2"], "{}"))
    cells["btn"].text("USER btn   " + f(V["btn"], "{}"))
    cells["tilt"].text("Tilt X Y   {} {} deg".format(
        f(V["tilt_x"], "{:+.0f}"), f(V["tilt_y"], "{:+.0f}")))
    cells["mic"].text("Mic        " + f(V["mic"], "{}", " /100"))
    cells["led"].text("LED 1 2 r g b  {} {} {} {} {}".format(
        f(V["led1"], "{}"), f(V["led2"], "{}"), f(V["led_r"], "{}"),
        f(V["led_g"], "{}"), f(V["led_b"], "{}")))
    if CAP_OK:
        cells["cap"].text("Cap {} {}  slider {}".format(
            f(V["cap0"], "{}"), f(V["cap1"], "{}"), f(V["slider"], "{}")))
    if READ_HEADER:
        cells["hdr"].text("P13 0 3-7  " + " ".join(f(V[k], "{}") for k in HDR_KEYS))
    cells["temp"].text("Temp       " + f(V["temperature"], "{:.1f}", " C"))
    cells["hum"].text("Humidity   " + f(V["humidity"], "{:.1f}", " %"))
    cells["press"].text("Pressure   " + f(V["pressure"], "{:.1f}", " hPa"))
    cells["gyro"].text("Gyro {} {} {}".format(
        f(V["gyro_x"], "{:.0f}"), f(V["gyro_y"], "{:.0f}"),
        f(V["gyro_z"], "{:.0f}")))
    cells["shake"].text("Shake      " + f(V["shake"], "{:.1f}", " m/s2"))
    if V["heading"] is not None:
        cells["compass"].text("Compass {} deg {}".format(
            V["heading"], COMPASS_DIRS[int((V["heading"] + 22.5) // 45) % 8]))
    else:
        cells["compass"].text("Compass: --" if CAL_OK is None else
                              "Compass: rotate {} %".format(cal_pct))
    cells["mag"].text("Mag change " + f(V["mag"], "{:.1f}", " uT"))
    cells["radar"].text("Radar presence " + f(V["presence"], "{}"))
    cells["move"].text("Motion     " + f(V["motion"], "{}"))
    cells["warn"].text("warning: {}".format("--" if V["warning"] is None else V["warning"]))
    cells["warn"].color(BAD if V["warning"] else T1)
    cells["dev"].text("devices: {}".format(V["devices"]))


# ===== วนลูป =====
link_up = False
last_try = -RETRY_MS
last_sent = 0
last_slow = -SLOW_MS
last_imu = -IMU_MS
n_imu = 0
prev_sig = None
prev_msig = None
last_msent = 0
usr_prev = 0
n_sent = 0
n_lost = 0
n_fast = n_slow = 0
t0 = time.ticks_ms()


def broker_connect(link_id):
    if BROKER_USER:
        link = mqtt.connect(BROKER, BROKER_PORT, tls=BROKER_TLS,
                            client_id=link_id, username=BROKER_USER,
                            password=BROKER_PASS)
    else:
        link = mqtt.connect(BROKER, BROKER_PORT, tls=BROKER_TLS,
                            client_id=link_id)
    return link


def connect():
    # paired with Scene: the board logs in as itself
    paired = hasattr(mqtt, "paired") and mqtt.paired()
    link_id = None if paired else CLIENT
    if type(paired) is dict and paired.get("tls_port"):
        return mqtt.connect(tls=True)
    return broker_connect(link_id)



if not BROKER:  # SCENE_IP ว่าง: ยังไม่ต่อ
    print("จับคู่ BENTO IDE หรือวาง 5 บรรทัด · Pair or paste 5")
print("Dev Kit -> Scene started. BROKER:", BROKER or "(none)")
try:
    while time.ticks_diff(time.ticks_ms(), t0) < RUN_MS:
        now = time.ticks_ms()
        ui.poll()
        n_fast = read_fast()
        if time.ticks_diff(now, last_slow) >= SLOW_MS:
            last_slow = now
            n_slow = read_slow()
        if time.ticks_diff(now, last_imu) >= IMU_MS:
            last_imu = now
            n_imu = read_imu()
        V["devices"] = n_fast + n_slow + n_imu
        V["warning"] = None if V["pot"] is None else 1 if V["pot"] >= WARN_POT else 0
        # ไฟตามมือ: กด USER สลับ LED1 ; ลูกบิดเกินเกณฑ์ = แดง ; SW6 = เขียว (ค้างกด) ;
        # SW5 = น้ำเงิน (ค้างกด) ; เขย่าบอร์ด (motion) = LED2
        u = V["btn"]
        if u == 1 and usr_prev == 0:
            led_set("1", not led_cmd["1"])
        usr_prev = usr_prev if u is None else u   # อ่านปุ่มไม่ได้: จำค่าเดิม
        led_set("r", V["warning"])
        led_set("g", V["btn1"] == 1)
        led_set("b", V["btn2"] == 1)
        led_set("2", V["motion"] == 1)
        draw()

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
            sig = (V["warning"], V["led1"], V["led2"], V["led_r"], V["led_g"],
                   V["led_b"])
            if link_up and (sig != prev_sig or
                            time.ticks_diff(now, last_sent) >= SEND_MS):
                try:
                    for topic, obj in contract(V):
                        body = json.dumps(obj)
                        if len(body) > 255:
                            n_lost += 1
                            topic_l.text("too long: " + topic)
                            continue
                        if mqtt.publish(topic, body):
                            n_sent += 1
                            topic_l.text(topic)
                        else:
                            n_lost += 1
                    prev_sig = sig
                    last_sent = now
                    sent_l.text("sent {}  lost {}".format(n_sent, n_lost))
                except OSError:
                    link_up = False
                    link_l.text("link lost, retry 10s")
                    link_l.color(BAD)
            # หมุน/เอียง/เขย่า: ส่งหัวข้อ motion ทันที (ไม่เกินทุก IMU_MS) ให้ Scene ขยับตามมือ
            msig = (V["heading"], round(V["tilt_x"] or 0), round(V["tilt_y"] or 0),
                    round((V["shake"] or 0) * 2), V["motion"])
            if (link_up and msig != prev_msig and
                    time.ticks_diff(now, last_msent) >= IMU_MS):
                try:
                    for topic, obj in contract(V):
                        if topic.endswith("/motion"):
                            body = json.dumps(obj)
                            if len(body) <= 255 and mqtt.publish(topic, body):
                                n_sent += 1
                    prev_msig = msig
                    last_msent = now
                except OSError:
                    link_up = False
        time.sleep_ms(LOOP_MS)
finally:
    for _o in LEDS.values():
        if _o is not None:
            try:
                _o.off()
            except Exception:
                pass
    # mqtt ไม่มี last-will: ก่อนจบบอกเองว่าออฟไลน์ (ถอดสายกลางคันทำไม่ได้)
    if link_up:
        try:
            mqtt.publish(PREFIX + "dk1/state", '{"online":0}')
        except OSError:
            pass
print("Dev Kit -> Scene done. sent", n_sent, "lost", n_lost)
