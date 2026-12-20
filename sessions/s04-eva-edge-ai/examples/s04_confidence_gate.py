# s04_confidence_gate.py - ประตูความมั่นใจ: AI ในบอร์ดตอบได้สามแบบ ใช่ / ไม่แน่ใจ / ไม่ใช่  [ชุดเก่า ไม่ใช้อ้างอิง]
# คาบ 04 · กิจกรรม 3 และงานรวม · Embedded Systems Integration
#
# ใช้กับ    : Eva Kit (บน BENTO Emulator ใช้โมเดลจำลองของ BENTO Emulator)
# ทำอะไร    : หาโมเดล Edge AI ในบอร์ดจากชื่อ เริ่มโมเดล อ่านผลทุก 100 ms
#             แล้วตัดสินด้วยสองเกณฑ์ของโมเดลเอง (enter / confirm) กับกติกา K ใน N
#             คะแนนถึง confirm ครบ K ใน N ผลล่าสุด = "ใช่"
#             คะแนนถึง enter แต่ยังไม่ยืนยัน      = "ไม่แน่ใจ"
#             ต่ำกว่านั้น                         = "ไม่ใช่"
# ความเป็นส่วนตัว: สิ่งเดียวที่โปรแกรมนี้ยอมให้ออกจากบอร์ดคือบรรทัดสรุป
#             (เลขคลาส คะแนน คำตัดสิน) ที่พิมพ์ทุก 3 วินาที เสียงดิบและค่า IMU ดิบไม่ออก
#             วันนี้ยังไม่ส่ง MQTT - คาบ 5 จึงเปลี่ยน print เป็น publish
# แบบโค้ดที่ลอกมา (Explorer id):
#             edge_ai.models / select / thresholds / result / stop และการหาคลาสเหตุการณ์
#             ที่คะแนนสูงสุด (ข้ามคลาส 0) กับกติกา K ใน N     <- hmi-ai-cough-monitor
#             ui.poll() คืนรายการ event ของปุ่ม                <- hmi-ai-cough-monitor
#             หลายรอบเวลาด้วย ticks_diff                        <- aiot-s10-05-send-every-5s-still-listen

import time, json, ui, lcd
try:
    import edge_ai
except ImportError:          # บอร์ดนี้ไม่มีโมดูล Edge AI
    edge_ai = None

# ---- 1) ตั้งค่า (แก้ได้) ----
DEVICE_ID = "eva-00"         # เลขโต๊ะของตัวเอง ห้ามใช้ชื่อจริงหรือรหัสประจำตัว
# ลองหาโมเดลตามลำดับนี้ ใช้ตัวแรกที่บอร์ดมี (ชื่อต้องตรงเป๊ะ)
# AnomalousVibration มีเมื่อติดตั้งจาก Local Edge AI Store แล้ว (สายโรงงาน ย้ายขึ้นไปไว้หน้าสุด)
WANT = ("Cough Detection", "Baby Cry Detection", "Motion Detection",
        "AnomalousVibration")
K, N = 3, 5                  # ยืนยัน = ถึงเกณฑ์ confirm K ครั้งใน N ผลล่าสุด
DEF_TH = (40, 65, 30)        # enter confirm exit (%) ถ้าโมเดลไม่บอกเกณฑ์ของมันเอง
POLL_MS = 100                # อ่านผล AI
DRAW_MS = 500                # วาดจอ
REPORT_MS = 3000             # พิมพ์บรรทัดสรุป (สิ่งที่จะออกจากบอร์ด)
LOOP_MS = 20
RUN_MS = 180000              # สามนาทีแล้วจบเอง

YES, UNSURE, NO = 0, 1, 2
WORD = ("ใช่", "ไม่แน่ใจ", "ไม่ใช่")
WORD_EN = ("yes", "unsure", "no")

COL_TEXT, COL_DIM, COL_CARD = 0xE8EAED, 0x9AA3AF, 0x171B22
COL_OK, COL_WARN, COL_BAD, COL_INFO = 0x30A46C, 0xF5A623, 0xE5484D, 0x4A9EFF
WORD_COL = (COL_BAD, COL_WARN, COL_OK)   # "ใช่" = เจอเหตุการณ์ = สีเตือน


# ---- 2) ฮาร์ดแวร์ (โมเดล Edge AI ในบอร์ด) ----
def list_models():
    if edge_ai is None:
        return []
    try:
        return edge_ai.models()
    except Exception as e:
        print("อ่านรายชื่อโมเดลไม่ได้:", e)
        return []


def start_model(models):
    # หาจากชื่อ ไม่ใช้เลขลำดับ แล้วคืน (ชื่อ, index, เกณฑ์) หรือ None
    for name in WANT:
        for m in models:
            if m["name"] == name:
                try:
                    edge_ai.select(m["index"])
                except OSError as e:
                    print("เริ่มโมเดลไม่ได้:", name, e)
                    return None
                try:
                    t = edge_ai.thresholds(m["index"])
                    th = (t["enter"], t["confirm"])
                except Exception:
                    th = ([DEF_TH[0]] * 8, [DEF_TH[1]] * 8)
                return (name, m["index"], th)
    return None


def read_result(index, last_seq):
    # คืน (seq, คลาสเหตุการณ์, คะแนน %, ป้ายของโมเดล) เฉพาะผลใหม่ ไม่มี = None
    try:
        r = edge_ai.result()
    except OSError:
        return None
    if not r or r["label"] is None or r["seq"] == last_seq:
        return None
    if r.get("index", index) != index:
        return None
    sc = r["scores"]
    e = 0                    # คลาส 0 = ไม่มีเหตุการณ์ จึงหาเฉพาะคลาส 1 ขึ้นไป
    for c in range(1, len(sc)):
        if sc[c] > sc[e] or not e:
            e = c
    return (r["seq"], e, int(sc[e] * 100 + 0.5), str(r["label"]))


# ---- 3) ลอจิกตัดสินใจ (ประตูความมั่นใจ - ไม่แตะฮาร์ดแวร์) ----
def gate(history, enter_at, confirm_at):
    # history = คะแนนล่าสุดไม่เกิน N ค่า (ค่าท้ายสุดคือล่าสุด)
    if not history:
        return NO
    hits = 0
    for p in history:
        if p >= confirm_at:
            hits += 1
    if hits >= K:
        return YES
    if history[-1] >= enter_at:
        return UNSURE
    return NO


def summary(model, cls, pct, verdict):
    # บรรทัดเดียวที่ยอมให้ออกจากบอร์ด: ไม่มีเสียง ไม่มีค่าดิบ ไม่มีชื่อคน
    return json.dumps({"id": DEVICE_ID, "model": model, "cls": cls,
                       "pct": pct, "verdict": WORD_EN[verdict]})


# ---- 4) หน้าจอ ----
ui.screen()
time.sleep_ms(200)
ui.Label("ประตูความมั่นใจของ AI - " + DEVICE_ID, x=20, y=12,
         color=COL_TEXT, value=24)
lbl_model = ui.Label("กำลังหาโมเดล...", x=20, y=48, color=COL_DIM, value=20)
ui.Panel(x=20, y=80, w=652, h=120, color=COL_CARD, min=COL_DIM, max=12,
         value=1)
ui.Label("AI ตอบว่า", x=36, y=88, color=COL_DIM, value=20)
lbl_word = ui.Label("ไม่ใช่", x=36, y=120, color=COL_OK, value=28)
ui.Label("คะแนนล่าสุด", x=300, y=88, color=COL_DIM, value=20)
bar = ui.Bar(x=300, y=124, w=352, h=20, min=0, max=100, value=0)
bar.color(COL_INFO)
lbl_pct = ui.Label("0 %", x=300, y=156, color=COL_TEXT, value=20)
lbl_count = ui.Label("ใช่ 0 - ไม่แน่ใจ 0 - ไม่ใช่ 0", x=20, y=212,
                     color=COL_TEXT, value=20)
lbl_th = ui.Label("เกณฑ์ -", x=20, y=242, color=COL_DIM, value=20)
lbl_out = ui.Label("ออกจากบอร์ด: (ยังไม่มี)", x=20, y=272, color=COL_DIM,
                   value=20)
btn_reset = ui.Button("เริ่มนับใหม่", x=20, y=310, w=200, h=48,
                      color=COL_INFO, value=20)
ui.poll()


def draw(pct, verdict, counts, last_line):
    lbl_word.text(WORD[verdict])
    lbl_word.color(WORD_COL[verdict])
    bar.value(pct)
    lbl_pct.text(str(pct) + " %")
    lbl_count.text("ใช่ %d - ไม่แน่ใจ %d - ไม่ใช่ %d" % tuple(counts))
    if last_line:
        lbl_out.text("ออกจากบอร์ด: " + last_line[:60])


# ---- 5) โปรแกรมหลัก ----
lcd.clear()
lcd.console("<h2>ประตูความมั่นใจ</h2>")
models = list_models()
lcd.print("บอร์ดนี้มีโมเดล", len(models), "ตัว")
for m in models:
    lcd.print("-", m["name"])          # ชื่อจริงจากบอร์ด ใช้แก้ WANT ได้

picked = start_model(models)
if picked is None:
    lbl_model.text("ไม่พบโมเดลใน WANT - ดูรายชื่อใน Console แล้วแก้ WANT")
    lbl_model.color(COL_WARN)
    ui.poll()
else:
    name, index, th = picked
    lbl_model.text("โมเดลบนบอร์ด: " + name)
    ui.poll()
    history, seq, cls, pct = [], -1, 0, 0
    verdict = NO
    counts = [0, 0, 0]
    last_line = ""
    t0 = time.ticks_ms()
    t_poll = t_draw = t_report = t0
    try:
        while time.ticks_diff(time.ticks_ms(), t0) < RUN_MS:
            for e in ui.poll():
                if e["type"] == "clicked" and e["handle"] == btn_reset.id():
                    counts = [0, 0, 0]
                    lcd.print("เริ่มนับใหม่")
            now = time.ticks_ms()

            if time.ticks_diff(now, t_poll) >= POLL_MS:
                t_poll = now
                got = read_result(index, seq)
                if got:
                    seq, cls, pct, label = got
                    history.append(pct)
                    if len(history) > N:
                        history.pop(0)
                    enter_at, confirm_at = th[0][cls], th[1][cls]
                    lbl_th.text("คลาส %d (%s) - enter %d%% - confirm %d%% - K=%d N=%d"
                                % (cls, label[:12], enter_at, confirm_at, K, N))
                    new = gate(history, enter_at, confirm_at)
                    if new != verdict:
                        counts[new] += 1     # นับเฉพาะตอนคำตอบเปลี่ยน
                        lcd.print(WORD[verdict], "->", WORD[new], pct, "%")
                        verdict = new

            if time.ticks_diff(now, t_draw) >= DRAW_MS:
                t_draw = now
                draw(pct, verdict, counts, last_line)

            if time.ticks_diff(now, t_report) >= REPORT_MS:
                t_report = now
                last_line = summary(name, cls, pct, verdict)
                print(last_line)             # คาบ 5: mqtt.publish(TOPIC, last_line)

            time.sleep_ms(LOOP_MS)
    finally:
        try:
            edge_ai.stop()                   # คืนแกน AI ทุกครั้งที่จบ
        except OSError:
            pass
    lbl_model.text("จบรอบ - ใช่ %d - ไม่แน่ใจ %d - ไม่ใช่ %d" % tuple(counts))
    ui.poll()

# ----- แบบฝึก -----
# 1) ตั้ง K, N = 1, 1 แล้วทดสอบ 10 ครั้งด้วยเสียงที่ "ไม่ใช่" (พูด ตบมือ เคาะโต๊ะ)
#    นับว่า AI ตอบ "ใช่" ผิดกี่ครั้ง เทียบกับ K, N = 3, 5
# 2) ราคาของการยืนยัน: K, N = 3, 5 กับ POLL_MS = 100 ทำให้ตอบช้าลงอย่างน้อยกี่ ms
# 3) หน้างานของคุณ ถ้า AI "ไม่แน่ใจ" ควรทำอะไร: เงียบ / ขึ้นจอให้คนดู / เตือนเบา ๆ
#    เขียนลงส่วน 3 ลอจิกตัดสินใจ แล้วให้ส่วน 2 กับ 4 ไม่ต้องแก้
