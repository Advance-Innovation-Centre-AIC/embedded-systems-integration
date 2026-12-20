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
# reTerminal ของคุณใน BENTO Scene: จอบอร์ดแสดงปุ่ม F1 F2 F3 O กับไฟ USR
# และสถานะเดียวกันไปขึ้นที่ชิ้น reTerminal ใน Scene
# กดปุ่มใดก็ได้ ไฟ USR ติด แล้วส่งขึ้น <PREFIX>rt1/state ทุก SEND_MS
# (และทันทีเมื่อปุ่มหรือไฟเปลี่ยน)
# ไม่มี Scene: จอยังทำงานปกติ ป้ายสายเป็น NO BROKER
import time, json, ui, gpio
try:
    import mqtt
except ImportError:
    mqtt = None

# ===== สัญญากับชิ้น reTerminal ใน Scene: แก้ที่นี่ที่เดียว =====
# ส่งเฉพาะ key ที่อ่านได้จริง (CPU กับ PLC ไม่มีบนบอร์ดนี้ จึงไม่ส่ง)
# ตัวเลข 0/1 เท่านั้น ห้าม true/false ; ยาวเกิน 255 B บอร์ดตัดทิ้ง
def contract(v):
    """v = ค่าที่อ่านได้ -> (หัวข้อ, dict ที่จะส่งเป็น JSON)"""
    return PREFIX + "rt1/state", {
        "connected_devices": 1,
        "scan_cycle_time": v["scan_ms"],
        "usr_led": v["led"],
        "key_f1": v["keys"][0],
        "key_f2": v["keys"][1],
        "key_f3": v["keys"][2],
        "key_o": v["keys"][3],
        "online": 1,
    }

# ===== ตั้งค่า (แก้ได้) =====
CLIENT = "bento-rt-board"    # ชื่อบอร์ดบน broker (ห้ามซ้ำกับบอร์ดอื่น)
LED_ANY = 0                  # ไฟ USR ติดเมื่อกดปุ่มใดก็ได้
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

led = gpio.led(LED_ANY)
btns = [gpio.button(i) for i in range(4)]


def connect():
    if BROKER_USER:
        return mqtt.connect(BROKER, BROKER_PORT, client_id=CLIENT,
                            username=BROKER_USER, password=BROKER_PASS)
    return mqtt.connect(BROKER, BROKER_PORT, client_id=CLIENT)


# ===== วนลูป =====
link_up = False
last_try = -RETRY_MS
last_sent = 0
prev = None
n_sent = 0
scan_ms = 0.0
t0 = time.ticks_ms()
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
        v = {"keys": keys_now, "led": any_key, "scan_ms": scan_ms}

        state = (tuple(keys_now), any_key)
        if state != prev:
            for i in range(4):
                keys[i].color(HOT if keys_now[i] else KEY)
            led_l.text("USR LED: " + ("on" if any_key else "off"))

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
                topic, obj = contract(v)
                try:
                    mqtt.publish(topic, json.dumps(obj))
                    n_sent += 1
                    last_sent = now
                    sent_l.text("sent {}".format(n_sent))
                    topic_l.text(topic)
                except OSError:
                    link_up = False
                    link_l.text("link lost, retry 10s")
                    link_l.color(BAD)
        prev = state
        time.sleep_ms(LOOP_MS)
        # รอบอ่านจริง (ms) ส่งเป็น scan_cycle_time ของชิ้นใน Scene
        scan_ms = round(float(time.ticks_diff(time.ticks_ms(), now)), 1)
finally:
    led.off()
    if link_up:
        try:
            mqtt.publish(PREFIX + "rt1/state", '{"online":0}')
        except OSError:
            pass
print("reTerminal -> Scene done. sent", n_sent)
