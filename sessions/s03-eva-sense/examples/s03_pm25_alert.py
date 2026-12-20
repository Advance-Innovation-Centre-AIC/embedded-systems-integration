# s03_pm25_alert.py - เตือนฝุ่น PM2.5 ด้วยดัชนีคุณภาพอากาศของไทย  [ชุดเก่า ไม่ใช้อ้างอิง]
# คาบ 03 · ความสามารถเพิ่มเติม C · Embedded Systems Integration
#
# ใช้กับ    : Eva Kit (บน BENTO Emulator หมุน POTEN แทนเซนเซอร์ฝุ่น)
# ทำอะไร    : ลูกบิด 0-100 % = ฝุ่น 0-150 มคก./ลบ.ม. (Eva Kit ไม่มีเซนเซอร์ฝุ่น)
#             เฉลี่ยค่าย้อนหลัง แล้วจัดระดับตามเกณฑ์ของกรมควบคุมมลพิษ
#             (ดัชนีคุณภาพอากาศของไทย 2566 ช่วงเดียวกับ hmi-environment-air-quality)
#             ระดับขึ้นทันที ลงเมื่อฝุ่นลดลงพ้นเส้นอีก HYST เท่านั้น
#             ไฟ LED บนบอร์ดบอกระดับ · รายงาน JSON ทุก 5 วินาที (คาบ 5 ส่งขึ้น MQTT)
# ทำไมเฉลี่ย : AQI ของไทยคิดจาก PM2.5 เฉลี่ย 24 ชั่วโมง ไฟล์นี้ย่อเหลือ 30 วินาที
#             ให้เห็นผลในห้อง ค่าทันทีกระโดดได้ ค่าเฉลี่ยตามช้ากว่า
# แบบโค้ดที่ลอกมา (Explorer id):
#             ช่วงฝุ่นและสูตรเทียบเชิงเส้น       <- hmi-environment-air-quality
#             โครงไฟล์ ไฟตามสถานะ หลาย timer     <- s03_field_watch.py (งานรวม)
#             ลูกบิดตั้งค่า                     <- aiot-s05-03-pot-setpoint-deadband

import time, json, ui, lcd, gpio, sensors

# ---- 1) ตั้งค่า (แก้ได้) ----
DEVICE_ID = "eva-00"     # แก้เป็นเลขโต๊ะของตัวเอง ห้ามใช้ชื่อจริงหรือรหัสประจำตัว
PM_FULL = 150            # ลูกบิดสุด = ฝุ่นเท่านี้ มคก./ลบ.ม.
AVG_N = 30               # เฉลี่ยกี่ค่า (เก็บค่าละวินาที = 30 วินาที แทน 24 ชั่วโมง)
HYST = 2.0               # ฝุ่นต้องลดลงพ้นเส้นอีกเท่านี้ ระดับจึงลด
SAMPLE_MS = 1000         # timer 1: เก็บค่าฝุ่นเข้าค่าเฉลี่ย
DRAW_MS = 500            # timer 2: วาดจอ
REPORT_MS = 5000         # timer 3: รายงาน (วันนี้พิมพ์ คาบ 5 ส่งขึ้น MQTT)
LOOP_MS = 20             # หนึ่งรอบลูปพักเท่านี้ ต้องสั้นกว่าทุก timer
RUN_MS = 180000          # เดินสามนาทีแล้วจบเอง

# เกณฑ์ PM2.5 เฉลี่ย 24 ชม. (มคก./ลบ.ม.) ของระดับ 1-4 เกินปลายช่วงสุดท้ายคือระดับ 5
PM_LO = (0, 15.1, 25.1, 37.6)
PM_HI = (15.0, 25.0, 37.5, 75.0)
AQI_LO = (0, 26, 51, 101)
AQI_HI = (25, 50, 100, 200)
NAMES = ("ดีมาก", "ดี", "ปานกลาง", "เริ่มมีผลกระทบต่อสุขภาพ",
         "มีผลกระทบต่อสุขภาพ")
TIPS = ("ทำกิจกรรมกลางแจ้งได้ตามปกติ", "ทำกิจกรรมกลางแจ้งได้ตามปกติ",
        "ลดเวลาออกกำลังกายกลางแจ้งที่ใช้แรงมาก",
        "ใส่หน้ากาก จำกัดเวลากิจกรรมกลางแจ้ง",
        "ทุกคนงดกิจกรรมกลางแจ้ง")
COLS = (0x3BA7E5, 0x30A46C, 0xF5C542, 0xF28C28, 0xE5484D)  # ฟ้า เขียว เหลือง ส้ม แดง

LED_OK, LED_WARN, LED_ALERT = 1, 2, 0   # ดัชนีไฟ แบบเดียวกับ s03_field_watch.py
COL_TEXT, COL_DIM, COL_CARD = 0xE8EAED, 0x9AA3AF, 0x171B22
COL_INFO = 0x4A9EFF


# ---- 2) ฮาร์ดแวร์ (อ่าน + สั่ง) ----
def read_pm(last):
    # ลูกบิด 0-100 % เป็นฝุ่น · แกนเซนเซอร์ยังไม่พร้อม = ใช้ค่าเดิม
    try:
        s = sensors.snapshot()
    except OSError:
        return last
    if "pot" in s:
        return s["pot"]["percent"] * PM_FULL / 100
    return last


def show_leds(level, blink_on):
    # ระดับ 1-2 ดวง LED_OK · 3 ดวง LED_WARN · 4 ดวง LED_ALERT ติดนิ่ง · 5 LED_ALERT กะพริบ
    for n in (LED_OK, LED_WARN, LED_ALERT):
        gpio.led(n).off()
    if level >= 4:
        if blink_on:
            gpio.led(LED_ALERT).on()
    elif level == 3:
        gpio.led(LED_ALERT).on()
    elif level == 2:
        gpio.led(LED_WARN).on()
    else:
        gpio.led(LED_OK).on()


# ---- 3) ลอจิกตัดสินใจ (ตัดสิน - ไม่แตะฮาร์ดแวร์ ทดสอบได้โดยไม่มีบอร์ด) ----
def band_of(pm):
    # ระดับ 0-4 (แสดงเป็น 1-5): นับว่าเกินปลายช่วงไปกี่ช่วง
    b = 0
    for hi in PM_HI:
        if pm > hi:
            b += 1
    return b


def aqi_of(pm):
    # เทียบเชิงเส้นในช่วงของตัวเอง · ระดับ 5 ไม่มีค่าบนสุด จึงคืน None
    b = band_of(pm)
    if b == 4:
        return None
    slope = (AQI_HI[b] - AQI_LO[b]) / (PM_HI[b] - PM_LO[b])
    return int(slope * (pm - PM_LO[b]) + AQI_LO[b] + 0.5)


def judge(avg, level):
    # ขึ้นทันที · ลงเมื่อแม้บวก HYST แล้วก็ยังอยู่ช่วงต่ำกว่า
    up = band_of(avg)
    if up > level:
        return up
    down = band_of(avg + HYST)
    if down < level:
        return down
    return level


def mean(xs):
    return sum(xs) / len(xs) if xs else 0


def report_line(now_pm, avg, level):
    # ส่งค่าสรุป ไม่ส่งทุกค่าที่อ่าน
    return json.dumps({"id": DEVICE_ID, "pm_now": round(now_pm, 1),
                       "pm_avg": round(avg, 1), "aqi": aqi_of(avg),
                       "level": level + 1})


# ---- 4) หน้าจอ ----
ui.screen()
time.sleep_ms(200)
ui.Label("เตือนฝุ่น PM2.5 - " + DEVICE_ID, x=20, y=12, color=COL_TEXT,
         value=24)
ui.Panel(x=20, y=52, w=652, h=136, color=COL_CARD, min=COL_DIM, max=12,
         value=1)
ui.Label("AQI", x=36, y=60, color=COL_DIM, value=20)
seg = ui.Seg7(text="--", x=36, y=90, w=150, h=56, color=COL_INFO)
ui.Label("ฝุ่นตอนนี้ / เฉลี่ย", x=220, y=60, color=COL_DIM, value=20)
lbl_pm = ui.Label("--", x=220, y=96, color=COL_TEXT, value=28)
lbl_level = ui.Label(" ", x=36, y=146, color=COL_TEXT, value=24)
chart = ui.Chart(x=20, y=198, w=652, h=104, color=COL_CARD, min=0,
                 max=PM_FULL)
s_now = chart.add_series(COL_DIM)
s_avg = chart.add_series(COL_INFO)
lbl_tip = ui.Label(" ", x=20, y=314, color=COL_TEXT, value=20)
lbl_note = ui.Label("หมุน POTEN จาก 0 ขึ้นสุดเร็ว ๆ", x=20,
                    y=346, color=COL_DIM, value=20)
ui.poll()


def draw(now_pm, avg, level):
    a = aqi_of(avg)
    seg.text(">200" if a is None else str(a))
    lbl_pm.text("%.1f / %.1f" % (now_pm, avg))
    lbl_level.text("ระดับ %d %s" % (level + 1, NAMES[level]))
    lbl_level.color(COLS[level])
    lbl_tip.text(TIPS[level])
    chart.set_next(s_now, int(min(now_pm, PM_FULL)))   # กราฟรับจำนวนเต็ม
    chart.set_next(s_avg, int(min(avg, PM_FULL)))


# ---- 5) โปรแกรมหลัก ----
lcd.clear()
lcd.console("<h2>เตือนฝุ่น PM2.5</h2>")
now_pm, level = 0.0, 0
samples = []
t0 = time.ticks_ms()
t_sample = t_draw = t_report = t0

try:
    while time.ticks_diff(time.ticks_ms(), t0) < RUN_MS:
        now = time.ticks_ms()
        now_pm = read_pm(now_pm)

        # timer 1: เก็บค่าเข้าค่าเฉลี่ย แล้วตัดสินจากค่าเฉลี่ย ไม่ใช่ค่าทันที
        if time.ticks_diff(now, t_sample) >= SAMPLE_MS:
            t_sample = now
            samples.append(now_pm)
            if len(samples) > AVG_N:
                samples.pop(0)
            new = judge(mean(samples), level)
            if new != level:
                lcd.print("ระดับ", level + 1, "->", new + 1, "เฉลี่ย",
                          "%.1f" % mean(samples))
                level = new
            show_leds(level, (now // 250) % 2 == 0)

        # timer 2: วาดจอ
        if time.ticks_diff(now, t_draw) >= DRAW_MS:
            t_draw = now
            draw(now_pm, mean(samples), level)

        # timer 3: รายงาน
        if time.ticks_diff(now, t_report) >= REPORT_MS:
            t_report = now
            print(report_line(now_pm, mean(samples), level))

        ui.poll()
        time.sleep_ms(LOOP_MS)
finally:
    for n in (LED_OK, LED_WARN, LED_ALERT):
        gpio.led(n).off()

lbl_note.text("จบรอบ " + str(RUN_MS // 1000) + " วินาที")
ui.poll()

# ----- แบบฝึก (ความสามารถเพิ่มเติม C) -----
# 1) หมุนลูกบิดจากศูนย์ไปสุดทันที นับวินาทีจนระดับขึ้นเป็น 5 แล้วลองตั้ง
#    AVG_N = 5 ทำซ้ำ ค่าเฉลี่ยยาวช่วยอะไร และทำให้เสียอะไร
# 2) หมุนให้ค่าเฉลี่ยค้างใกล้ 37.5 ตั้ง HYST = 0 แล้ว HYST = 2 นับใน Console
#    ว่าระดับสลับกี่ครั้งใน 30 วินาที
# 3) ทดสอบลอจิกตัดสินใจโดยไม่ใช้บอร์ด: ใต้ส่วน 3 เพิ่ม
#    print(band_of(15.0), band_of(15.1), aqi_of(37.5), aqi_of(80))
#    รันแล้วเทียบกับเกณฑ์บนหัวไฟล์ (ควรได้ 0 1 100 None) แล้วลบบรรทัดนั้นออก
