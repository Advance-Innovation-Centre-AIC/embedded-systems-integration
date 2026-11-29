# s10_reterminal_eva_link.py - ให้จอ reTerminal เห็นค่าจาก Eva Kit (คาบ 10 ด่าน 3)
# วางต่อท้ายตัวอย่างระดับกลางของสายคุณ (เช่น hmi-elder-care-scene-basic
#   หรือ hmi-machine-control-scene-mid) ก่อนบรรทัด while True
#   นอกบรรทัดเครื่องหมายของ HMI Studio
# ครอบ take() link() draw() เดิมของตัวอย่างไว้ ไม่ต้องแก้ข้างในตัวอย่าง
# ค่าจาก Eva แยกเก็บใน E จึงไม่ไปเปลี่ยนป้าย LIVE / STALE ของ Scene
# หัวข้อทั้งสามอยู่ในพื้นที่ของ reTerminal เอง (dev/<ชื่อที่จับคู่>/...)
#   แอปบนโน้ตบุ๊ก Scene เป็นคนส่งต่อให้ (คาบ 10 ข้อ 4.1)
# F1 = รับทราบเตือนของ Eva Kit (ส่งเมื่อต่อ broker ได้เท่านั้น)

T_EVA = PREFIX + "dev/ret-07/in/eva"       # ค่าจาก Eva Kit (แอปส่งต่อมา)
T_EVA_ACK = PREFIX + "dev/ret-07/in/ack"   # Eva Kit ตอบผล (แอปส่งต่อมา)
T_EVA_CMD = PREFIX + "dev/ret-07/out/cmd"  # คำสั่งถึง Eva Kit
# ret-07 = ชื่อที่จับคู่ของ reTerminal ตัวนี้ แก้ทั้งสามบรรทัด
EVA_STALE_MS = 6000          # ไม่ได้ยิน Eva เกินนี้ = ข้อมูลขาด
LEVEL_TH = ("ปกติ", "เฝ้าระวัง", "อันตราย")
E = {"v": None, "lvl": 0, "at": 0, "acks": 0}  # ของ Eva แยกจาก L
# ตำแหน่งป้าย Eva บนจอ 853x480: เลือกที่ว่างของจอสายคุณ (ดูจาก Run on Emulator)
#   ส่วนเครื่องจักร (600, 14) · บ้านพักผู้สูงอายุ (280, 14)
EVA_XY = (600, 14)
eva_lbl = label("Eva Kit: ยังไม่มีข้อมูล", EVA_XY[0], EVA_XY[1])

F1 = None                    # ปุ่ม F1 ของ reTerminal
try:
    import gpio
    if gpio.num_buttons() > 0:
        F1 = gpio.button(0)
except (ImportError, AttributeError):
    F1 = None

_scene_take = take


def take(topic, d):  # ค่าของ Eva แยกไว้ ไม่นับเป็นค่าจาก Scene
    if topic == T_EVA:
        E["v"] = d.get("level")      # VALUE_KEY เดียวกับฝั่ง Eva
        E["lvl"] = d.get("lvl") or 0
        E["at"] = time.ticks_ms()
        return
    if topic == T_EVA_ACK:
        ok = "รับแล้ว" if d.get("ok") else "ไม่ทำ"
        show(note_lbl, "note", "Eva ตอบ #%s %s" % (d.get("id"), ok))
        return
    _scene_take(topic, d)


_scene_link = link


def link():  # เพิ่งต่อได้: ฟังหัวข้อของ Eva ในพื้นที่ตัวเอง
    was = L["on"]
    _scene_link()
    if L["on"] and not was:
        try:
            listen()                 # อ่านก่อน subscribe ถัดไป
            mqtt.subscribe(T_EVA)
            listen()
            mqtt.subscribe(T_EVA_ACK)
        except OSError:
            L["on"] = False


def ack_eva():  # ส่งรับทราบถึง Eva ผ่านแอปส่งต่อ
    if not L["on"]:
        show(note_lbl, "note", "ไม่ได้ส่ง ไม่มีลิงก์ broker")
        return
    E["acks"] += 1               # id 1001 ขึ้นไป แอปใช้ 1-999
    cmd = {"cmd": "ack", "id": 1000 + E["acks"]}
    try:
        mqtt.publish(T_EVA_CMD, json.dumps(cmd))
        show(note_lbl, "note", "ส่งรับทราบ Eva #%d" % cmd["id"])
    except OSError:
        L["on"] = False
        show(note_lbl, "note", "ส่งไม่ได้ ลิงก์หลุด")


_scene_draw = draw


def draw():  # วาดของเดิมก่อน แล้วค่าของ Eva
    _scene_draw()
    age = time.ticks_diff(time.ticks_ms(), E["at"])
    if E["at"] and age < EVA_STALE_MS:
        lvl = LEVEL_TH[min(int(E["lvl"]), 2)]
        show(eva_lbl, "eva", "Eva Kit %s %%  %s" % (E["v"], lvl))
    else:
        show(eva_lbl, "eva", "Eva Kit: ข้อมูลขาด")
    if F1 is not None and F1.was_pressed():
        ack_eva()
