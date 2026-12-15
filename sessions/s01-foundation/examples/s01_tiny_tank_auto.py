SCENE_IP = ""  # ใส่ IP ของเครื่องที่รัน BENTO Scene
BROKER = SCENE_IP
BROKER_PORT = 1884
PLC_HOST = SCENE_IP
PLC_PORT = 5020
PREFIX = "tiny/"
# ^ 5 บรรทัดบน: วางทับด้วยค่าจากแผง "Connect a board" ของ BENTO Scene
# s01_tiny_tank_auto.py - ถังน้ำเล็กที่บอร์ดสั่งปั๊มเองเมื่อน้ำต่ำ (คาบ 1 กิจกรรม 3 เฉลย)
# ตั้งต้นจากตัวอย่าง tiny-tank ใน BENTO IDE เพิ่มแค่สองส่วนที่มีป้าย "เพิ่มในคาบ 1"
#   1) ฟังก์ชัน auto() กับเส้น LOW HIGH  2) เรียก auto() ทุก 1 วินาทีในลูป
# ผ่านภารกิจ "เติมน้ำให้ถัง แล้วปิดปั๊มก่อนน้ำล้น" ของถังน้ำเล็ก: เปิดภายใน 30 วินาทีหลังน้ำถึง 20 %
#   ปิดภายใน 10 วินาทีหลังน้ำถึง 80 % และน้ำต้องไม่ถึง 100 % (ใช้ >= ไม่ใช้ == เพราะค่าอาจกระโดดข้าม 80)
# รันบน BENTO Emulator หรือ Eva Kit · SCENE_IP ว่าง = SIM (ถังจำลองในบอร์ด)
# Emulator ต่อ Scene บนเครื่องเดียวกัน: จับคู่ BENTO IDE (คาบ 1 กิจกรรม 1 · เปลี่ยนระบบแล้ว ต้องกด จับคู่ BENTO IDE ใหม่) ปล่อย SCENE_IP ว่าง แล้วกด Run on Emulator
BROKER_USER = ""   # ว่าง = ไม่ล็อกอิน (Scene) / empty = no login
BROKER_PASS = ""   # BENTO Edge Broker: ใส่ username กับรหัสจากบัตร
# BENTO Edge Broker ต้องล็อกอิน: ใส่ BROKER_USER และ BROKER_PASS เอง
# รหัสผ่านอยู่บนบัตรของคุณ อย่าส่งโค้ดที่ใส่รหัสแล้วให้ใคร
# Edge Broker needs a login: type BROKER_USER and BROKER_PASS. The
# password is on your card. Never share code that holds it.
# โปรเจกต์แรก: ถัง T-1 กับปั๊ม P-1 (first project: tank T-1, pump P-1)
# เกจระดับน้ำ ปุ่มเปิด/ปิดปั๊ม ไฟสถานะปั๊ม ป้าย SIM/LIVE
# ไม่มี Modbus ในโปรเจกต์นี้: PLC_HOST, PLC_PORT ไม่ได้ใช้
# ภารกิจของ Scene: on_first_fill() คือปุ่มเปิด/ปิดปั๊ม (the Scene mission is
# answered by on_first_fill(), the pump button)
import time, json, ui
try:
    import mqtt
except ImportError:          # บอร์ดนี้ไม่มี MQTT: ค่าจำลองตลอด
    mqtt = None

def broker_connect(link_id):
    if BROKER_USER:
        link = mqtt.connect(BROKER, BROKER_PORT, client_id=link_id,
                            username=BROKER_USER, password=BROKER_PASS)
    else:
        link = mqtt.connect(BROKER, BROKER_PORT, client_id=link_id)
    return link
if not BROKER:  # SCENE_IP ว่าง: ไม่ต่อ (IP ที่ไม่มีอยู่ทำบอร์ดค้าง)
    print("ตั้งค่า SCENE_IP ก่อน / Set SCENE_IP first")

CLIENT = "bento-tiny-tank"
T_TANK = PREFIX + "tank"            # {"level": 0-100, "pump": 0|1}
T_CMD = PREFIX + "pump/cmd"         # {"on": 0|1}
T_STATE = PREFIX + "pump/state"     # {"on": 0|1}
ON_C, OFF_C = 0x3DDC84, 0x5C6670    # ไฟปั๊ม: เดิน / หยุด
SIM_C, LIVE_C = 0xFFB020, 0x3DDC84   # ป้าย SIM / LIVE
LOST_C = 0xFF795A                    # ป้าย LOST: เกตเวย์หลุด
T1, T2 = 0xF2F5F7, 0xA9B4BE         # ตัวอักษรบนพื้นมืด

if hasattr(ui, "mode"):
    ui.mode(ui.FULLSCREEN)
W, H = 792, 398
if hasattr(ui, "width"):
    W, H = ui.width(), ui.height()


def sx(v):
    return v * W // 792


def sy(v):
    return v * H // 398


ui.screen()
ui.Label("ถัง T-1 กับปั๊ม P-1", sx(100), sy(20), value=28,
         color=T1)
tag = ui.Label("SIM", sx(660), sy(24), value=20, color=SIM_C)
gauge = ui.Arc(None, sx(100), sy(80), sx(220), sx(220), 0x3A7BD5,
               0, 100, 0)
pct = ui.Label("--", sx(180), sy(160), value=28, color=T1)
ui.Label("ระดับน้ำ %", sx(160), sy(320), value=20, color=T2)
lamp = ui.Panel(None, sx(420), sy(110), 40, 40, OFF_C, OFF_C, 20, 0)
word = ui.Label("ปั๊ม P-1: --", sx(480), sy(116), value=20,
                color=T1)
btn = ui.Button("เปิด/ปิดปั๊ม", sx(420), sy(190), sx(240), sy(64),
                0x0079A5, value=20)
note = ui.Label(" ", sx(420), sy(280), value=20, color=T2)

V = {"level": 40, "run": 0, "cmd": 0}  # run จริง, cmd ที่สั่ง
L = {"link": False, "live": False, "n": 0, "lost": False}
early = []   # ข้อความที่อ่านทันทีหลัง subscribe: ใช้ก่อน


def read_now():
    # บอร์ดเก็บข้อความที่ยังไม่อ่านได้ 1 ข้อความ: อ่านเลยหลัง subscribe
    time.sleep_ms(300)
    m = mqtt.get_message()
    if m:
        early.append(m)


def link():
    if mqtt is None or not BROKER:
        return
    try:
        # paired with Scene: the board logs in as itself
        paired = hasattr(mqtt, "paired") and mqtt.paired()
        link_id = None if paired else CLIENT
        L["link"] = (mqtt.connect(tls=True) if type(paired) is dict and paired.get("tls_port") else broker_connect(link_id))
        if L["link"]:
            if L["lost"]:    # ต่อใหม่ได้: subscribe ใหม่ทุกครั้งด้านล่าง
                L["lost"] = False
                note.text("ต่อเกตเวย์ใหม่แล้ว")
            mqtt.subscribe(T_TANK)
            read_now()
            mqtt.subscribe(T_STATE)
            read_now()
    except OSError:          # ต่อ broker ไม่ได้: SIM ต่อไป
        L["link"] = False


def check_link():            # ทุก 1 วินาที: ยังต่ออยู่ไหม
    if L["link"] and not mqtt.is_connected():
        L["link"] = False    # broker รีสตาร์ต/หลุด: SIM แล้วต่อใหม่
        L["live"] = False
        L["lost"] = True
        note.text("เกตเวย์หลุด gateway lost")


def num(d, key, old):
    v = d.get(key)
    if isinstance(v, (int, float)):
        return int(v)
    return old


def listen():
    if not L["link"]:
        return
    for i in range(6):
        m = early.pop(0) if early else mqtt.get_message()
        if not m:
            break
        try:
            d = json.loads(m[1])
        except ValueError:   # ข้อความขาด (เกิน 255 B) ข้ามไป
            continue
        if not isinstance(d, dict):
            continue
        if m[0] == T_TANK:
            V["level"] = num(d, "level", V["level"])
            V["run"] = num(d, "pump", V["run"])  # ปั๊มเดินจริงไหม
            L["live"] = True
        elif m[0] == T_STATE:
            V["cmd"] = num(d, "on", V["cmd"])    # แค่รับคำสั่งแล้ว
            note.text("สั่งแล้ว: เปิด" if V["cmd"] else "สั่งแล้ว: ปิด")
            L["live"] = True


def simulate():              # ยังไม่มีค่าจริง: ถังจำลอง
    if V["run"]:
        V["level"] = min(100, V["level"] + 2)
    else:
        V["level"] = max(0, V["level"] - 1)


def on_first_fill():
    # Mission "Fill the tank, then stop the pump before it overflows":
    # one tap switches the pump. Tap when the level is low (20 % or
    # less) to start it, tap again when it is high (80 % or more).
    want = 0 if V["cmd"] else 1
    if L["live"] and L["link"]:
        L["n"] += 1
        try:
            mqtt.publish(T_CMD, json.dumps({"on": want}))
            note.text("ส่งคำสั่ง #%d แล้ว" % L["n"])
        except OSError:
            note.text("ส่งไม่ได้")
    else:
        V["run"] = V["cmd"] = want  # SIM: สั่งปั๊มจำลอง
        note.text("จำลองอยู่ ไม่ได้ส่งจริง")


# ---- เพิ่มในคาบ 1: บอร์ดตัดสินเองจากระดับน้ำ ----
LOW, HIGH = 20, 80           # ถึง LOW หรือต่ำกว่า เปิดปั๊ม · ถึง HIGH หรือสูงกว่า ปิดปั๊ม (เกณฑ์ของภารกิจ)


def auto():
    # เปิดเมื่อต่ำ ปิดเมื่อสูง ระหว่างสองเส้นไม่สั่งอะไร ปั๊มจึงไม่ติดดับรัว
    if V["level"] <= LOW and not V["cmd"]:
        on_first_fill()      # ใช้ทางส่งคำสั่งเดิมของปุ่ม: สั่งเปิด
    elif V["level"] >= HIGH and V["cmd"]:
        on_first_fill()      # สั่งปิด


def draw():
    gauge.value(V["level"])
    pct.text("%d %%" % V["level"])
    lamp.color(ON_C if V["run"] else OFF_C)  # ไฟ = tiny/tank
    word.text("ปั๊ม P-1: เดิน" if V["run"] else "ปั๊ม P-1: หยุด")
    if L["live"]:
        tag.text("LIVE")
        tag.color(LIVE_C)
    elif L["lost"]:
        tag.text("LOST")
        tag.color(LOST_C)
    else:
        tag.text("SIM")
        tag.color(SIM_C)


CONNECT_RETRY_MS = 10000  # ไม่มี broker: SIM แล้วต่อใหม่ทุก 10 วินาที
link()
t_draw = time.ticks_ms()
t_link = t_draw
while True:
    gone = time.ticks_diff(time.ticks_ms(), t_link)
    if mqtt and not L["link"] and gone >= CONNECT_RETRY_MS:
        t_link = time.ticks_ms()
        link()
    for e in ui.poll():
        if e["handle"] == btn.id() and e["type"] == "clicked":
            on_first_fill()
    listen()
    now = time.ticks_ms()
    if time.ticks_diff(now, t_draw) >= 1000:
        t_draw = now
        check_link()
        if not L["live"]:
            simulate()
        auto()               # เรียกฟังก์ชัน auto() ทุก 1 วินาที (เพิ่มในคาบ 1)
        draw()
    time.sleep_ms(50)
