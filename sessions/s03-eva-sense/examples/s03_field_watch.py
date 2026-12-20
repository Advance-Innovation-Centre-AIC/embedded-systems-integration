# s03_field_watch.py - อุปกรณ์ภาคสนามตัวแรก: ฟังเสียงเครื่องจักร ตัดสิน เตือน รับทราบ  [ชุดเก่า ไม่ใช้อ้างอิง]
# คาบ 03 · งานรวม · Embedded Systems Integration
#
# ใช้กับ    : Eva Kit (บน BENTO Emulator หมุน POTEN และใช้แผง HW แทนเสียง)
# ทำอะไร    : ไมค์ฟังเสียงเครื่องจักร (0-100) · ลูกบิดตั้งเกณฑ์เตือน
#             สามสถานะ ปกติ / เฝ้าดู / เตือน มี hysteresis
#             ไฟ LED บนบอร์ดบอกสถานะ · กดปุ่มผู้ใช้ = รับทราบการเตือน
# รอบเวลา  : ลูปเดียว สี่ timer ไม่มี sleep ยาว
#             อ่านทุก 50 ms · ตัดสินทุก 200 ms · วาดจอทุก 500 ms · รายงานทุก 3 วินาที
# แบบโค้ดที่ลอกมา (Explorer id):
#             mic.start / mic.level / mic.stop     <- aiot-s08-02-mic-sound-level-meter
#             sensors.snapshot() ดัก OSError        <- aiot-s01-12-every-sense-at-once
#             gpio.led / gpio.button ขอบขาลง        <- aiot-s01-11-lights-and-a-button
#             หลายรอบเวลาด้วย ticks_diff             <- aiot-s10-05-send-every-5s-still-listen
#             ฟังก์ชันตัดสินแยกจากฮาร์ดแวร์           <- aiot-s12-01-state-machine
#             ไฟจริงตามสถานะ + finally ดับไฟ        <- aiot-s12-06-sense-decide-act-report

import time, json, ui, lcd, gpio, sensors, mic

# ---- 1) ตั้งค่า (แก้ได้) ----
DEVICE_ID = "eva-00"     # แก้เป็นเลขโต๊ะของตัวเอง ห้ามใช้ชื่อจริงหรือรหัสประจำตัว
SENS = 3                 # ความไวไมค์ 1-5
ALERT_GAP = 20           # เตือนเมื่อดังกว่าเกณฑ์เฝ้าดูอีกเท่านี้
HYST = 5                 # hysteresis: ต้องเบาลงกว่าเกณฑ์เท่านี้จึงยอมลดสถานะ
READ_MS = 50             # timer 1: อ่านไมค์ ปุ่ม
DECIDE_MS = 200          # timer 2: ตัดสิน
DRAW_MS = 500            # timer 3: วาดจอ
REPORT_MS = 3000         # timer 4: รายงาน (วันนี้พิมพ์ ยังไม่ส่ง MQTT - คาบ 5)
LOOP_MS = 10             # หนึ่งรอบลูปพักเท่านี้ ต้องสั้นกว่าทุก timer
RUN_MS = 120000          # เดินสองนาทีแล้วจบเอง

LED_OK, LED_WARN, LED_ALERT = 1, 2, 0   # ดัชนีไฟ แบบเดียวกับ aiot-s07-01-imu-vibration-monitor
OK, WARN, ALERT = 0, 1, 2
NAMES = ("ปกติ", "เฝ้าดู", "เตือน!")

COL_TEXT, COL_DIM, COL_CARD = 0xE8EAED, 0x9AA3AF, 0x171B22
COL_OK, COL_WARN, COL_BAD, COL_INFO = 0x30A46C, 0xF5A623, 0xE5484D, 0x4A9EFF
STATE_COL = (COL_OK, COL_WARN, COL_BAD)


# ---- 2) ฮาร์ดแวร์ (อ่าน + สั่ง) ----
def read_setpoint(last):
    # ลูกบิด 0-100 % = เกณฑ์เฝ้าดู · แกนเซนเซอร์ยังไม่พร้อม = ใช้ค่าเดิม
    try:
        s = sensors.snapshot()
    except OSError:
        return last
    if "pot" in s:
        return int(s["pot"]["percent"])
    return last


def show_leds(state, blink_on):
    # ดวงเดียวที่ติด = สถานะเดียว · เตือนที่ยังไม่รับทราบ = กะพริบ
    for n in (LED_OK, LED_WARN, LED_ALERT):
        gpio.led(n).off()
    if state == ALERT:
        if blink_on:
            gpio.led(LED_ALERT).on()
    elif state == WARN:
        gpio.led(LED_WARN).on()
    else:
        gpio.led(LED_OK).on()


# ---- 3) ลอจิกตัดสินใจ (ตัดสิน - ไม่แตะฮาร์ดแวร์ ทดสอบได้โดยไม่มีบอร์ด) ----
def judge(level, state, warn_at):
    alert_at = warn_at + ALERT_GAP
    # ขึ้น: ไล่จากเข้มที่สุดลงมา (กับดักของ aiot-s12-01-state-machine)
    if level > alert_at:
        return ALERT
    if level > warn_at and state == OK:
        return WARN
    # ลง: ต้องเบาลงกว่าเกณฑ์อีก HYST ก่อน ไม่งั้นค่าที่แกว่งรอบเกณฑ์จะสลับถี่
    if state == ALERT and level < alert_at - HYST:
        return WARN if level > warn_at - HYST else OK
    if state == WARN and level < warn_at - HYST:
        return OK
    return state


def report_line(level, warn_at, state, acked):
    # ส่งเฉพาะตัวเลขสรุป ไม่ส่งเสียงดิบ - เสียงไม่ออกจากบอร์ด
    return json.dumps({"id": DEVICE_ID, "level": level, "warn_at": warn_at,
                       "state": state, "ack": 1 if acked else 0})


# ---- 4) หน้าจอ ----
ui.screen()
time.sleep_ms(200)
ui.Label("เฝ้าเครื่องด้วยเสียง - " + DEVICE_ID, x=20, y=12,
         color=COL_TEXT, value=24)
ui.Panel(x=20, y=52, w=652, h=120, color=COL_CARD, min=COL_DIM, max=12,
         value=1)
ui.Label("ความดังตอนนี้", x=36, y=60, color=COL_DIM, value=20)
seg = ui.Seg7(text="0", x=36, y=90, w=150, h=56, color=COL_INFO)
ui.Label("เกณฑ์เฝ้าดู (ลูกบิด)", x=220, y=60, color=COL_DIM, value=20)
lbl_set = ui.Label("--", x=220, y=96, color=COL_TEXT, value=28)
ui.Label("สถานะ", x=460, y=60, color=COL_DIM, value=20)
lbl_state = ui.Label(NAMES[OK], x=460, y=96, color=COL_OK, value=28)
chart = ui.Chart(x=20, y=184, w=652, h=120, color=COL_CARD, min=0, max=100)
s_level = chart.add_series(COL_INFO)
s_warn = chart.add_series(COL_WARN)
s_alert = chart.add_series(COL_BAD)
lbl_note = ui.Label("กด SW2 เพื่อรับทราบการเตือน", x=20, y=316,
                    color=COL_DIM, value=20)
lbl_clock = ui.Label("รอบลูป 0", x=20, y=348, color=COL_DIM, value=20)
ui.poll()


def draw(level, warn_at, state, acked, loops):
    seg.text(str(level))
    lbl_set.text(str(warn_at) + " / " + str(warn_at + ALERT_GAP))
    lbl_state.text(NAMES[state] + (" (รับทราบ)" if acked else ""))
    lbl_state.color(STATE_COL[state])
    chart.set_next(s_level, level)
    chart.set_next(s_warn, min(warn_at, 100))
    chart.set_next(s_alert, min(warn_at + ALERT_GAP, 100))
    lbl_clock.text("รอบลูป " + str(loops))


# ---- 5) โปรแกรมหลัก ----
lcd.clear()
lcd.console("<h2>เฝ้าเครื่องด้วยเสียง</h2>")
btn = gpio.button(0)
lbl_note.text("กด " + btn.name() + " เพื่อรับทราบการเตือน")
was_down = False
level, warn_at, state, acked = 0, 50, OK, False
loops = 0
t0 = time.ticks_ms()
t_read = t_decide = t_draw = t_report = t0

mic.start(sens=SENS)
try:
    while time.ticks_diff(time.ticks_ms(), t0) < RUN_MS:
        loops += 1
        now = time.ticks_ms()

        # timer 1: อ่าน - ถี่ที่สุด เพราะการกดสั้น ๆ ต้องไม่หลุด
        if time.ticks_diff(now, t_read) >= READ_MS:
            t_read = now
            level = mic.level()
            down = btn.is_pressed()
            if down and not was_down and state == ALERT and not acked:
                acked = True
                lcd.print("<span class=ok>รับทราบการเตือนแล้ว</span>")
            was_down = down

        # timer 2: ตัดสิน
        if time.ticks_diff(now, t_decide) >= DECIDE_MS:
            t_decide = now
            warn_at = read_setpoint(warn_at)
            new = judge(level, state, warn_at)
            if new != state:
                lcd.print(NAMES[state], "->", NAMES[new], "ที่ระดับ", level)
                if new == ALERT:
                    acked = False        # เตือนรอบใหม่ ต้องรับทราบใหม่
                state = new
            blink = (now // 250) % 2 == 0 or acked
            show_leds(state, blink)

        # timer 3: วาดจอ - ช้ากว่าการอ่าน ตาคนตามไม่ทันอยู่แล้ว
        if time.ticks_diff(now, t_draw) >= DRAW_MS:
            t_draw = now
            draw(level, warn_at, state, acked, loops)

        # timer 4: รายงาน - ห่างที่สุด (คาบ 5 จะเปลี่ยน print เป็น mqtt.publish)
        if time.ticks_diff(now, t_report) >= REPORT_MS:
            t_report = now
            print(report_line(level, warn_at, state, acked))

        ui.poll()
        time.sleep_ms(LOOP_MS)
finally:
    mic.stop()
    for n in (LED_OK, LED_WARN, LED_ALERT):
        gpio.led(n).off()

lbl_note.text("จบรอบ - ลูปไป " + str(loops) + " รอบ")
ui.poll()
lcd.print("จบ ลูป", loops, "รอบ ใน", RUN_MS // 1000, "วินาที")

# ----- แบบฝึก (งานรวม) -----
# 1) ตั้ง HYST = 0 แล้วทำเสียงให้แกว่งรอบเกณฑ์ นับใน Console ว่าสถานะสลับกี่ครั้ง
#    ใน 30 วินาที เทียบกับ HYST = 5
# 2) เปลี่ยน "ฟังเสียง" เป็น "รู้สึกการสั่น" จาก IMU โดยแก้ส่วน 2 กับบรรทัด
#    level = ... เท่านั้น (ดูวิธีอ่าน bmi270 ใน aiot-s07-01-imu-vibration-monitor)
#    ส่วน 3 ลอจิกตัดสินใจ ไม่ต้องแก้เลย
# 3) ตั้ง DRAW_MS = 5000 แล้วกดปุ่มตอนเตือน บอร์ดยังรับทราบทันทีไหม เพราะอะไร
