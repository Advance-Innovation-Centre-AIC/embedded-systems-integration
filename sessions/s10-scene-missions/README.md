# คาบที่ 10 ภารกิจของหน้างาน: ให้ Scene ตัดสิน แล้วปรับจอให้คนหน้างานใช้ได้จริง

> **ชุดเก่า ไม่ใช้อ้างอิง** · ชุดปัจจุบันของคาบ 10: [สไลด์](../../slides/v2-s10.html) · [ใบงาน](../../worksheets/v2-s10.md)

- **หลักสูตร:** Embedded Systems Integration
- **คาบที่:** 10 จาก 15 ใช้เวลา 3 ชั่วโมง
- **อุปกรณ์:** BENTO Scene บนโน้ตบุ๊ก, reTerminal และ Eva Kit (ความสามารถเพิ่มเติม)
- **สไลด์:** [slides/esi-s10.html](../../slides/esi-s10.html)

<!-- glance -->

<img src="../../slides/img/ex/hmi-machine-control-scene-mid.webp" alt="ภาพหน้าจอของจริงที่เกี่ยวกับคาบนี้" width="560">

**ตอนจบคาบ เราจะได้:** จอหน้างานที่ผ่านภารกิจที่ Scene ตัดสินผลเอง

| ชอบลงมือก่อน | ชอบอ่านหลักก่อน | ชอบดูตัวอย่างก่อน |
|---|---|---|
| เปิด [`hmi-machine-control-scene-mid`](https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid) จากลิงก์ (อ่านใน Emulator เท่านั้น: ตัวอย่างนี้เป็นของ Dev Kit ไม่ขึ้นในช่องค้นหาของ Eva) กด Open in Python แล้วกด Run on Emulator <!-- emu-ok: Emulator-only example --> | อ่านหน้า "ภาษาสถานะ" ในสไลด์ก่อน แล้วค่อยเริ่มกิจกรรม 1 | ดูภาพด้านบน แล้วบอกตัวเองว่าจอนี้ตอบคำถามอะไรให้คนหน้างาน |

ติดตรงไหนแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย
<!-- /glance -->

> หลักของคาบนี้: **แก้จอทีละอย่าง แล้วให้ Scene ตรวจซ้ำทุกครั้ง** (ภารกิจ และมาตรฐาน 13 ข้อ)

## 1. เมื่อจบคาบ ทำอะไรได้

- **LO1** ลงตัวอย่างระดับกลาง (`-scene-mid`) ของสายตัวเองบน reTerminal ด้วย Program to Device (ตัวอย่างที่เป็นของ Dev Kit อ่านใน Emulator เท่านั้น) แล้วให้ภารกิจ 1 ข้อของ Scene ตัดสิน และอ่านผลกับ **ค่าตอนตัดสิน** ได้
- **LO1b** ทำให้ภารกิจ **ไม่ผ่าน** ด้วยการแก้ชื่อคำเตือน 1 ตัวอักษร แล้วบอกได้ว่าทำไมจึงไม่ผ่าน
- **LO2** อ่านแผงรีจิสเตอร์ PLC ของ Scene แล้วจับคู่ค่าในรีจิสเตอร์กับการ์ดค่าบนภาพได้ (หารสิบกลับได้ถูก)
- **LO3** อ่านค่า PLC ของ Scene จาก reTerminal ผ่าน Modbus TCP ได้ (พอร์ตดูจากแผงต่อบอร์ด เช่น 5020)
- **LO4** ตรวจ BENTO App ด้วยเมนู **ตรวจ BENTO App ตามมาตรฐาน** ของ Scene (13 ข้อ) และชี้บรรทัดที่ทำให้ข้อหนึ่งผ่านได้
- **LO5** ปรับ Smart HMI ของสายตัวเองใน HMI Studio 1 อย่างเพื่อคนหน้างาน แล้วตรวจซ้ำว่าผลไม่แย่ลง
- **LO6** (ความสามารถเพิ่มเติม 1–2) ใช้ตัวจำลองอุปกรณ์ และกฎสถานะของชิ้น อธิบายได้ว่าต่างจากสัญญาณเตือนจริงอย่างไร

### คำศัพท์ 5 คำ
| คำ | ความหมาย |
|---|---|
| ชื่อคำเตือน | คำสั้นที่บอร์ดใส่ในรายการ `alarms` ของ `gateway/status` เช่น `fridge_door_open` ภารกิจตรวจจากชื่อนี้ |
| ค่าตอนตัดสิน | บรรทัดในการ์ดภารกิจที่บอกว่า Scene เห็นค่าอะไรตอนตัดสิน อ่านก่อนเดาว่าทำไมไม่ผ่าน |
| ภาษาสถานะ | สี จังหวะไฟ คำ และเสียงบอกสถานะเดียวกัน ค่าปกติเป็นสีเทา สีมีไว้บอกสิ่งผิดปกติ |
| รีจิสเตอร์ PLC | ช่องตัวเลขในตู้ PLC บางช่องเก็บเป็นสิบเท่า เลข 599 ในช่องระดับถังคือ 59.9 % |
| ตรวจตอนรัน | ข้อ 10–13 ของมาตรฐานที่อ่านจากโค้ดไม่ได้ ต้องรันจริงแล้วเก็บหลักฐานเอง ยังไม่ใช่ ผ่าน |

**สายโซ่ของวันนี้:** จอ reTerminal (ลงด้วย Program to Device) อ่านค่าจาก Scene ทาง MQTT และรีจิสเตอร์ทาง Modbus ตัดสินเอง เตือนบนจอด้วยภาษาสถานะ แล้วส่งชื่อคำเตือนกลับทาง `<คำนำหน้า>gateway/status` ภารกิจของ Scene ตรวจว่าชื่อนั้นมาทันเวลาไหม (กรรมการ 1) ส่วนเมนูตรวจ 13 ข้ออ่านไฟล์ `main.py` ของเรา (กรรมการ 2) โหมดของวันนี้คือการ์ด **Emulator บนเครื่องเดียวกัน** ในตัวช่วยตั้งค่าของ Scene (ภารกิจตัดสินบน Emulator) ส่วนบอร์ดจริงทำตามหัวข้อ [ต่อบอร์ดจริงเข้า Scene](#real-board) (ลองแล้วจริงบน Eva Kit และ reTerminal)

<img src="../../slides/img/steps/s10/s10-crop-chain.webp" alt="การ์ดภารกิจผ่านของ Scene คู่กับจอ reTerminal ร้านกาแฟที่ขึ้นป้าย SIM" width="720">

*ซ้าย: การ์ดภารกิจของ Scene ขวา: จอ reTerminal ของ hmi-pos-scene-basic*

## 2. จังหวะ 3 ชั่วโมง (โค้ชกับนักกีฬา)

| เวลา | ช่วง | ใครทำอะไร |
|---|---|---|
| 0:00 | ดูคลิปเพื่อนและโค้ชสุ่มถามสด | เปิดคลิปลงมือของคาบ 9 สัก 2–3 คลิป ถามคนละ 1 ข้อ |
| 0:10 | ปูพื้นก่อนลงมือ 2 ภาพ (โค้ชทำ 1 นาที ผู้เรียนลอง 3 นาที) | ① ทวนใน 1 หน้า: โค้ชชี้ตาราง 5 เรื่องจากคาบ 6, 7 และ 9 ผู้เรียนเปิด Scene ที่ใช้ในคาบ 9 กด ถังน้ำเกือบหมด ที่ ×10 แล้วหาแถว `tiny/pump/cmd` ② ชื่อคำเตือนที่บอร์ดส่ง: โค้ชเปิด `hmi-machine-control-scene-mid` ชี้ `send()` ผู้เรียนกดเริ่มภารกิจแล้วอ่านค่าตอนตัดสิน |
| 0:25 | ลงมือ: กิจกรรม 1 แล้วกิจกรรม 2 | ทำคนเดียว ก่อนกิจกรรม 2 มีลองเล่นแผงรีจิสเตอร์ PLC และเปิดเซิร์ฟเวอร์ Modbus พัก 10 นาทีหลังกิจกรรม 2 |
| 1:35 | ลงมือ: กิจกรรม 3 แล้วกิจกรรม 4 | ก่อนกิจกรรม 4 มีลองเล่นภาษาสถานะ (LVGL ขั้น 8 ต่อ) และคุยจอแย่ vs จอดี 10 นาที วิดีโอ 3 เรื่อง (ม่านแสง สีของ HMI การจัดการสัญญาณเตือน) ดูเป็นการบ้าน |
| 2:20 | งานรวม และด่านของคาบ | จอที่ปรับเองผ่านภารกิจ และผลตรวจ 13 ข้อไม่แย่ลง แล้วโค้ชติ๊กด่านของคาบ 3 ข้อ |
| 2:45 | สรุปท้ายคาบ | บันทึก 1 บรรทัด และรับโจทย์คลิปสัปดาห์นี้ |

## 3. เตรียมสนาม (ทำก่อนเริ่มกิจกรรม)

- [ ] Scene เปิดบนโน้ตบุ๊กและ BENTO IDE ต่อ Emulator ได้ (ภารกิจของ Scene ตัดสินบน Emulator ส่วนจอ reTerminal ลงด้วย Program to Device)
- [ ] จะต่อบอร์ดจริงเข้า Scene (ไม่บังคับ ภารกิจตัดสินบน Emulator): ทำตามหัวข้อ [ต่อบอร์ดจริงเข้า Scene](#real-board) (ลองแล้วจริงบน Eva Kit และ reTerminal)
- [ ] รู้ตัวอย่างระดับกลางของสายตัวเอง (ตาราง 4.0)
- [ ] **reTerminal:** จับคู่ BENTO IDE กับบอร์ดด้วย BENTO PIN แล้วลง `hmi-pos-scene-basic` (ทำครั้งเดียวต่อคาบ บอร์ดมีปัญหา: ข้ามได้ ใช้ Emulator กับตัวอย่างเดียวกัน ขั้นนี้สอนเต็มในคาบ 6 สไลด์ "กิจกรรม 1 ขั้น 2: จับคู่ reTerminal กับ BENTO IDE ด้วย PIN")
  - ทำตามหัวข้อ [1ข ลง reTerminal ทีละคลิก](#rt-steps) โดยค้น `hmi-pos-scene-basic`

     <img src="../../slides/img/course/rt_board_hmi-pos-scene-basic.webp" alt="จอ reTerminal ตัวอย่าง hmi-pos-scene-basic ร้านกาแฟสาขา ป้ายมุมล่างซ้าย SIM" width="480">
     
     *ภาพจาก BENTO Emulator (reTerminal) ป้ายมุมล่างซ้าย SIM = ยังไม่ได้ใส่ที่อยู่ Scene*
  - **ควรเห็น:** TERMINAL ขึ้น **Upload Successful** และไม่มี `Traceback` จอ reTerminal ขึ้นร้านกาแฟสาขาตามภาพ ป้ายมุมล่างซ้ายเป็น **SIM  จับคู่ BENTO IDE ใน Scene** TERMINAL มีบรรทัด **Picture memory** บอกขนาดภาพ
  - จับคู่แล้ว ลงตัวอย่างอื่นต่อในคาบเดียวกันได้ด้วย **Program to Device** ไม่ต้องจับคู่ใหม่ TERMINAL อาจไม่โชว์บรรทัดแรก ๆ หลัง `Restarted MicroPython` ให้ดูที่จอบอร์ด หรือกด **Ctrl+C** แล้ว Program to Device ใหม่
- [ ] **ทุกคนก่อนกิจกรรม 2 (ทำที่ Scene อย่างเดียว ไม่ต้องมีบอร์ด):** เปิด **เซิร์ฟเวอร์ Modbus** ของระบบที่มี PLC (ส่วนเครื่องจักร ฟาร์มผัก หรือสายบรรจุขวด PET) ถ้ายังไม่เปิด กล่อง 5 บรรทัดจะให้ `PLC_PORT = 0` (ขั้นเดิมจากคาบ 7 สไลด์ "เพิ่มเติม A: ต่อ Scene เปิด Modbus ให้ reTerminal")
  - ทำตามหัวข้อ [เปิดเซิร์ฟเวอร์ Modbus ทีละคลิก](#modbus-on) ใต้รายการนี้
- [ ] บอร์ดจริง: จับคู่บอร์ดใหม่ถ้าตัวอย่างระดับกลางส่งคำสั่งที่ยังไม่ได้ติ๊ก (ดูหัวไฟล์ของตัวอย่าง เช่น `machine_control/press/order`, `elder/alarm/ack`, `logistics/haccp/ack`)

<a id="modbus-on"></a>

### เปิดเซิร์ฟเวอร์ Modbus ทีละคลิก (ทำก่อนกิจกรรม 2)

**1.** ใน **BENTO Scene** มุมขวาบน กด **ตั้งค่า**

<img src="../../slides/img/steps/s10/st-set_btn-1.webp" alt="ปุ่ม ตั้งค่า มุมขวาบน เลข 1" width="560">

**2.** ใน **BENTO Scene** หน้าตั้งค่า เมนูซ้าย กด **การเชื่อมต่อ**

<img src="../../slides/img/steps/s10/st-set_conn-2.webp" alt="เมนู การเชื่อมต่อ เลข 2" width="560">

**3.** ใน **BENTO Scene** เมนูย่อย กด **ความปลอดภัย**

<img src="../../slides/img/steps/s10/st-set_sec-3.webp" alt="เมนูย่อย ความปลอดภัย เลข 3" width="560">

**4.** ใน **BENTO Scene** เลื่อนลงถึง **การเข้าถึง Modbus**

<img src="../../slides/img/steps/s10/st-mb_head-4.webp" alt="หัวข้อ การเข้าถึง Modbus เลข 4" width="560">

**5.** ใน **BENTO Scene** ช่อง **ระบบ** เลือกระบบของเรา (ช่องนี้ไม่เปลี่ยนตามระบบที่เปิดอยู่)

<img src="../../slides/img/steps/s10/st-mb_system-5.webp" alt="ช่อง ระบบ เลข 5" width="560">

**6.** ใน **BENTO Scene** เปิดสวิตช์ **เปิดเซิร์ฟเวอร์ Modbus ของระบบนี้**

<img src="../../slides/img/steps/s10/st-mb_switch-6.webp" alt="สวิตช์ เปิดเซิร์ฟเวอร์ Modbus ของระบบนี้ เลข 6" width="560">

**7.** ใน **BENTO Scene** ช่อง **เพิ่มที่อยู่** พิมพ์ IP ของ reTerminal

<img src="../../slides/img/steps/s10/st-mb_ip-7.webp" alt="ช่อง เพิ่มที่อยู่ เลข 7" width="560">

**8.** ใน **BENTO Scene** ข้างช่อง กด **เพิ่ม**

<img src="../../slides/img/steps/s10/st-mb_add-8.webp" alt="ปุ่ม เพิ่ม เลข 8" width="560">

**9.** ใน **BENTO Scene** กล่อง **ยืนยันว่าเป็นเจ้าของ** ใส่ **รหัสลับของเจ้าของ**

<img src="../../slides/img/steps/s10/st-mb_secret-9.webp" alt="ช่อง รหัสลับของเจ้าของ เลข 9" width="560">

**10.** ใน **BENTO Scene** กด **ยืนยันตัวตน** (ใช้ได้ 5 นาที)

<img src="../../slides/img/steps/s10/st-mb_confirm-10.webp" alt="ปุ่ม ยืนยันตัวตน เลข 10" width="560">

**11.** ใน **BENTO Scene** ดูรายการ **เครื่องที่เชื่อมต่อได้** ต้องมี IP นั้น

<img src="../../slides/img/steps/s10/st-mb_list-11.webp" alt="รายการ เครื่องที่เชื่อมต่อได้ พร้อมปุ่มลบ เลข 11" width="560">

**12.** ใน **BENTO Scene** มุมขวาบนของหน้าตั้งค่า กด ✕

<img src="../../slides/img/steps/s10/st-mb_close-12.webp" alt="ปุ่มปิดหน้าตั้งค่า เลข 12" width="560">

**13.** ใน **BENTO Scene** แผง **ต่อบอร์ด** ดูช่อง **Modbus TCP** และ **Unit ID**

<img src="../../slides/img/steps/s10/st-plc_port-13.webp" alt="ช่อง Modbus TCP และ Unit ID เลข 13" width="560">

**14.** ใน **BENTO Scene** กดไอคอนคัดลอกของกล่อง 5 บรรทัดใหม่

<img src="../../slides/img/steps/s10/st-plc_copy-14.webp" alt="ไอคอนคัดลอกกล่อง 5 บรรทัดที่มี PLC_PORT เลข 14" width="560">

*ภาพจาก BENTO Scene · IP ถูกปิดไว้ · พอร์ตในภาพเป็นของเครื่องที่ถ่าย*

- **ควรเห็น:** หลังข้อ 6 **เวลาในระบบ** กลับไปที่ 08:00 และ `PLC_PORT` ในกล่องเท่ากับช่อง Modbus TCP ไม่ใช่ 0
- **บอร์ดมีปัญหา:** ทำแค่ข้อ 1–6 แล้วอ่านตัวอย่างใน Emulator ซึ่งขึ้นป้าย SIM (ค่าจำลอง)

> **ระวังเรื่อง Modbus:** Modbus TCP ไม่มีการล็อกอินในตัว ใครเข้าถึงพอร์ตได้ก็สั่งได้ [`modbus-register-browser`](https://ide.bentoedge.com/?example=modbus-register-browser) และ `modbus-line-overview` **อ่านอย่างเดียว** ส่วน [`hmi-machine-control-scene-mid`](https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid) สั่ง coil 0 (ปั๊ม HPU) ที่บรรทัด 1062 (หยุดปั๊มเองเมื่อน้ำมันเกิน 69 C) และ 1091 (ผู้ควบคุมแตะ) [`hmi-farm-scene-mid`](https://ide.bentoedge.com/?example=hmi-farm-scene-mid) เขียน coil 1 (ปั๊มเติม) ที่บรรทัด 853 เมื่อถังถึง 20 % เปิดและ 57 % ปิด และ [`modbus-tank-pump`](https://ide.bentoedge.com/?example=modbus-tank-pump) เขียนเมื่อแตะปุ่มปั๊มหรือ − + (บรรทัด 313 และ 315) การเขียนจากบอร์ดต้องเปิด **ช่วงรีจิสเตอร์ที่เขียนได้** ก่อน ระบบหยุดฉุกเฉินอยู่ที่ตัวเครื่องเสมอ ไม่ย้ายมาเป็นปุ่มบนจอ

## 4. กิจกรรมของวันนี้ (ทำคนเดียวได้ทุกกิจกรรม)

ระดับของวันนี้ (0–5) คือกิจกรรมสูงสุดที่ผ่าน บันทึกไว้ตอนสรุปท้ายคาบ ติดเกิน 5 นาที ดูหัวข้อ "ติดขัด?" ท้ายใบงานฉบับเว็บ แล้วค่อยเรียกโค้ช

ภารกิจไม่ผ่านในรอบแรกเป็นเรื่องปกติ ให้อ่านบรรทัด **ค่าตอนตัดสิน** ในแท็บภารกิจก่อน แล้วแก้ทีละจุด

ทุกกิจกรรมเริ่มด้วย **ทาย** 1 ประโยคก่อนรัน แล้วรัน อ่าน แก้ 1 จุด และทำเอง ทุกกิจกรรมมีขั้นทีละคลิกพร้อมภาพ ส่วนจะแก้อะไรบนจอ เราเลือกเอง ทุกขั้นในสไลด์มีกล่อง **ถ้าไม่เห็นแบบนี้** บอกสาเหตุที่พบบ่อยและวิธีแก้

### 4.0 ตารางสายอุตสาหกรรม: ภารกิจ Modbus และตัวอย่างระดับกลาง

หาแถวของสายตัวเองแถวเดียว แล้วจด id ตัวอย่างกับชื่อภารกิจ แถวอื่นไม่ต้องอ่าน

**ผลที่โค้ชรันจริง** (Scene 0.7.3 ใน Emulator) คือภารกิจของระบบเดียวกันกับตัว **basic** ที่ไม่แก้โค้ด ผ่านทั้ง 8 ภารกิจ (`overvoltage`, `fridge_door`, `air_low`, `server_room_hot`, `man_trap`, `ambulance_route`, `supervisory`, `med_cabinet`) และเมื่อแก้ชื่อคำเตือน 1 ตัวอักษรแล้วไม่ผ่านจริง 6 ภารกิจ (ทุกตัวยกเว้น `supervisory` กับ `med_cabinet` ที่ไม่มีผลแก้ชื่อที่ใช้ได้) **ตัว mid และภารกิจที่ไม่อยู่ในรายการนี้ "รันเองแล้วจด"** คือรันแล้วจดผลที่การ์ดสรุป ให้โค้ชตรวจ ยกเว้นภารกิจที่ตารางข้างล่างเขียนผลไว้ ซึ่งผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 ตามตัวอย่างในแถวนั้น (`ai_cough_trend`, `stale_gauge`, `ai_baby_cry`, `ai_motor_advisory`, `drive_trip`, `oee_unknown`, `fail_safe_soil`, `auto_fill`, `plc_offline`, `valve_stuck`)

**ตัวอย่างที่ Eva และ reTerminal เปิดได้** (ขึ้นในช่องค้นหาของบอร์ด Eva ได้ เปิดด้วยลิงก์ได้ทุกตัว):

| สาย | ตัวอย่างระดับกลาง | ภารกิจ (id ในไฟล์ระบบ) | ผลที่โค้ชรันจริง |
|---|---|---|---|
| ห้องเย็นและคลัง | [`hmi-logistics-scene-mid`](https://ide.bentoedge.com/?example=hmi-logistics-scene-mid) | `man_trap` คนติดในห้องแช่แข็ง (บรรทัดที่ส่งชื่อของตัว basic: 558) | ผ่าน, แก้ `man_trap_FZ2`→`man_trap_FZ3` แล้วไม่ผ่าน |
| ร้านค้า | [`hmi-pos-scene-mid`](https://ide.bentoedge.com/?example=hmi-pos-scene-mid) | `fridge_door` ประตูตู้แช่เปิดค้าง (ตัว basic: บรรทัด 622) | ผ่าน, แก้ `fridge_door_open`→`fridge_door_opn` แล้วไม่ผ่าน |
| ความปลอดภัย | [`hmi-security-scene-mid`](https://ide.bentoedge.com/?example=hmi-security-scene-mid) | `supervisory` วาล์วสปริงเกอร์ปิด, `fire_sequence` | supervisory ผ่าน (ไม่มีผลแก้ชื่อ), fire_sequence รันเองแล้วจด |
| ปั๊มน้ำมัน | [`hmi-fuel-station-scene-mid`](https://ide.bentoedge.com/?example=hmi-fuel-station-scene-mid) | `order_fuel` แก๊สโซฮอล์ 95 ต่ำกว่า 20 % | รันเองแล้วจด |
| ผู้สูงอายุ | [`hmi-elder-care-scene-mid`](https://ide.bentoedge.com/?example=hmi-elder-care-scene-mid) | `med_cabinet` ตู้ยาเปิดค้าง | ผ่าน (ไม่มีผลแก้ชื่อ) |
| สุขภาพ | [`hmi-healthcare-scene-mid`](https://ide.bentoedge.com/?example=hmi-healthcare-scene-mid), [`hmi-medical-devices-scene-mid`](https://ide.bentoedge.com/?example=hmi-medical-devices-scene-mid) | `fridge_excursion` ตู้ยาเกิน 8 °C, `pressor_handover` ยาใกล้หมดตอนส่งเวร, `ai_cough_trend` (ของ `hmi-healthcare-scene-mid`) | `ai_cough_trend` ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 (อ่านและรันใน Emulator เท่านั้น), ภารกิจที่เหลือ รันเองแล้วจด |
| เมือง | [`hmi-city-ops-scene-mid`](https://ide.bentoedge.com/?example=hmi-city-ops-scene-mid) | `ambulance_route` รถพยาบาลต้องเปิดเส้นทางพิเศษ, `street_flood` | ambulance_route ผ่าน, แก้ `{"route":`→`{"rte":` (ตัว basic: บรรทัด 925) แล้วไม่ผ่าน, street_flood รันเองแล้วจด |
| อาคาร | [`hmi-building-scene-mid`](https://ide.bentoedge.com/?example=hmi-building-scene-mid) | `server_room_hot` ห้องเซิร์ฟเวอร์ร้อน | ผ่าน, แก้ `srv_temp_high`→`srv_temp_hi` แล้วไม่ผ่าน |
| พลังงาน | [`hmi-energy-scene-mid`](https://ide.bentoedge.com/?example=hmi-energy-scene-mid) | `overvoltage` อินเวอร์เตอร์ตัดเพราะแรงดันสูง | ผ่าน, แก้ `grid_overvoltage`→`grid_overvolt` แล้วไม่ผ่าน |
| สิ่งแวดล้อม | [`hmi-environment-scene-mid`](https://ide.bentoedge.com/?example=hmi-environment-scene-mid) | `pm_alert` เตือนฝุ่น PM2.5, `stale_gauge` ข้อมูลค้างต้องบอกว่าค้าง | `stale_gauge` ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 (อ่านและรันใน Emulator เท่านั้น), `pm_alert` รันเองแล้วจด |
| ห้องเซิร์ฟเวอร์ | [`hmi-datacenter-scene-mid`](https://ide.bentoedge.com/?example=hmi-datacenter-scene-mid) | `hot_spot` แอร์ห้องเครื่องเสีย ต้องรายงานจุดร้อน | รันเองแล้วจด |

<img src="../../slides/img/steps/s10/s10-crop-half-b.webp" alt="จอระดับกลางของศูนย์ปฏิบัติการเมือง และห้องเซิร์ฟเวอร์" width="640">

*จอ mid บน Emulator: city-ops และ datacenter*

**อ่านใน Emulator เท่านั้น** (เป็นตัวอย่างของ Dev Kit หรือต้องใช้ Modbus ซึ่งไม่มีบน Eva ห้ามลงบน Eva Kit ตัวอย่าง Modbus ลง reTerminal ได้ตามกิจกรรม 2 ส่วนตัวอย่างของ Dev Kit อ่านใน Emulator เท่านั้น):

| สาย | ตัวอย่าง | ภารกิจ | ผลที่โค้ชรันจริง |
|---|---|---|---|
| โรงงานและเครื่องจักร | [`hmi-machine-control-scene-mid`](https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid) (ระบบ ส่วนเครื่องจักร มี PLC เครื่องอัด unit 1) | `curtain_stop` ม่านแสงถูกบัง เครื่องอัดต้องหยุด | รันเองแล้วจด |
| ฟาร์มและบ่อปลา | [`hmi-farm-scene-mid`](https://ide.bentoedge.com/?example=hmi-farm-scene-mid) (ระบบ ฟาร์มผัก มี PLC ถังน้ำ unit 1) | `fail_safe_soil`, `auto_fill`, `plc_offline`, `valve_stuck` | ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 |
| สายบรรจุขวด | [`hmi-industry-scene-mid`](https://ide.bentoedge.com/?example=hmi-industry-scene-mid) | `air_low` ลมอัดตก, `ai_motor_advisory`, `drive_trip`, `oee_unknown` | `ai_motor_advisory`, `drive_trip`, `oee_unknown` ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10, `air_low` ตัว basic ผ่าน แก้ `air_low`→`air_lo` แล้วไม่ผ่าน ตัว mid รันเองแล้วจด |
| บ้านและเด็กเล็ก | [`hmi-living-scene-mid`](https://ide.bentoedge.com/?example=hmi-living-scene-mid) | `ai_baby_cry` AI ได้ยินเสียงลูกร้อง ส่งแจ้งเตือนพ่อแม่ | ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 |
| Modbus (กิจกรรม 2) | [`modbus-register-browser`](https://ide.bentoedge.com/?example=modbus-register-browser) (อ่านอย่างเดียว), `modbus-line-overview` (อ่านอย่างเดียว), [`modbus-tank-pump`](https://ide.bentoedge.com/?example=modbus-tank-pump) (เขียน coil บรรทัด 313) | ไม่มีภารกิจของตัวเอง | อ่านใน Emulator เท่านั้น |

<img src="../../slides/img/steps/s10/s10-crop-readonly.webp" alt="จอฟาร์มผัก สายบรรจุขวด และเครื่องอัด" width="720">

*จอบน Emulator: farm (mid), industry (basic), machine-control (mid)*

**ไม่ใช้ทำกิจกรรม:** `desat_escalation` (healthcare และ medical devices), `defrost_mask` (logistics), `tou_dispatch` (energy), `hmi-cpap-scene-*`

ตัวอย่างระดับกลางที่ Eva เปิดได้อาจไม่ขึ้นในช่องค้นหาทุกตัว ให้เปิดด้วยลิงก์ในตาราง ต้องเปิดตัวอย่างจากลิงก์หรือกด **Open in Python** เสมอ ถ้าวางโค้ดลงช่องแก้โค้ดตรง ๆ แล้วกดรัน จะขึ้น `KeyError: picture 'mci_d0'` `modbus-tank-pump` บน Eva จะขึ้น "ui: create failed" เพราะหน่วยความจำภาพไม่พอ

โค้ดที่ตอบแต่ละภารกิจอยู่ในฟังก์ชันชื่อ `on_<id ของภารกิจ>()` ของตัวอย่าง เช่น `on_curtain_stop()` (บรรทัด 951 ของ `hmi-machine-control-scene-mid`) ใน IDE คลิกชื่อฟังก์ชันในแผง **OUTLINE** ทางขวาของตัวแก้โค้ด เพื่อไปที่ฟังก์ชันของภารกิจที่เลือก

> เปลี่ยนระบบใน Scene แล้ว คำนำหน้าหัวข้อเปลี่ยน ต้องคัดลอก 5 บรรทัดใหม่ และอาจต้องจับคู่บอร์ดใหม่ ทำกิจกรรม 2 เสร็จให้กลับมาที่ระบบของสายตัวเอง
> หน้างานจริงของทีมไม่ตรงกับระบบไหนในตารางเลย เช่น บ่อเลี้ยงปลา ร้านแพ็กของขาย หรือการติดตามแม่พิมพ์ข้ามสถานี ไม่เป็นไร ทำกิจกรรม 1–3 กับระบบที่ใกล้ที่สุดไปก่อน แล้วเลือก **กิจกรรมทางเลือก: สร้างหน้างานของทีมเอง** แทนกิจกรรม 4 ได้

### กิจกรรม 1 รันตัวอย่างของสายเรา แล้วให้ Scene ตัดสินภารกิจแรก
- **เป้า:** ตัวอย่างระดับกลางของสายตัวเองรันและต่อกับ Scene ได้ และอ่านผลของภารกิจ 1 ข้อได้
- **ทาย:** จับคู่ BENTO IDE แล้วกด Run on Emulator แผง **ต่อบอร์ด** ของ Scene จะขึ้นอะไร และถ้าไม่แตะ **ส่งสถานะ** ก่อนกดเริ่ม ภารกิจจะตัดสินว่าอะไร
- **ใช้จริงที่ไหน:** ร้านกาแฟต้องรู้ว่าตู้แช่เปิดค้างก่อนนมเสีย คนเฝ้าระบบเห็นผลจากการ์ดภารกิจแทนการเดา
- **ตัวอย่าง:** id จากตารางส่วนที่ Eva เปิดได้ (ตัวอย่างจริงที่โค้ชรัน: `hmi-pos-scene-basic` ภารกิจ `fridge_door`)
- **ทำ:**

#### 1ก ต่อ Emulator เข้ากับระบบ แล้วรันตัวอย่างของสายเรา

**1.** ใน **BENTO IDE** หน้า **Welcome** กดการ์ด **BENTO RPi (reTerminal)**

<img src="../../slides/img/steps/s10/st-rt_card-1.webp" alt="การ์ด BENTO RPi (reTerminal) ในหน้า Welcome เลข 1" width="560">

**2.** ใน **BENTO IDE** หน้า **Welcome** มุมขวาบน กด **×**

<img src="../../slides/img/steps/s10/st-rt_close-2.webp" alt="ปุ่มปิดหน้าต่าง Welcome เลข 2" width="560">

**3.** ใน **BENTO IDE** เปิดลิงก์ตัวอย่างระดับกลางของสายเรา (หน้า "เลือกสายของเรา") ตรวจชื่อสาย

<img src="../../slides/img/steps/s10/st-ide_title-3.webp" alt="หัวหน้าต่างตัวอย่างที่เปิดจากลิงก์ เลข 3" width="560">

**4.** ใน **BENTO IDE** หน้าต่างตัวอย่าง กด **Open in Python**

<img src="../../slides/img/steps/s10/st-ide_open-4.webp" alt="ปุ่ม Open in Python ของหน้าต่างตัวอย่าง เลข 4" width="560">

**ถ้าขึ้นกล่อง Replace the code in the editor?** กดปุ่มสีม่วง **Open …**

<img src="../../slides/img/steps9/s02/replace-box.webp" alt="กล่องถามว่าจะแทนโค้ดในช่องไหม ปุ่มสีม่วง Open" width="420">

**5.** ใน **BENTO Scene** แถบบนซ้าย กด **เปลี่ยนระบบ**

<img src="../../slides/img/steps/s10/st-sc_change-5.webp" alt="ปุ่ม เปลี่ยนระบบ เลข 5" width="560">

**6.** ใน **BENTO Scene** รายการระบบ กดระบบของสายเรา

<img src="../../slides/img/steps/s10/st-sc_syslist-6.webp" alt="รายการระบบของ Scene เลข 6" width="560">

**7.** ใน **BENTO Scene** ถ้า Scene แชร์ให้บอร์ดอยู่แล้ว ไม่ต้องเปลี่ยนการเชื่อมต่อ จับคู่ได้เลย ถ้ายังไม่แชร์ ให้ตั้งเป็น **เครื่องนี้เท่านั้น** ก่อน › กด **จับคู่ BENTO IDE** › กด **คัดลอก** ที่แถว **IDE บนเครื่องนี้** (ขั้นเต็มอยู่ในคาบ 1 กิจกรรม 1 · Scene ต้องเปิดระบบตรงกับตัวอย่าง)

<img src="../../slides/img/course/s01-pair-scene.webp" alt="หน้าต่าง จับคู่ BENTO IDE ของ Scene และปุ่มคัดลอก" width="560">

**8.** ใน **BENTO IDE** ปุ่ม **BENTO Scene** › วางในช่อง **ข้อความ QR** › **จับคู่ · Pair**

<img src="../../slides/img/course/s01-pair-ide.webp" alt="การ์ดเชื่อมต่อ BENTO Scene ใน IDE หลังจับคู่แล้ว" width="560">

**9.** ใน **BENTO IDE** ดูบรรทัด 1 ยังเป็น `SCENE_IP = ""` ไม่ต้องแก้

<img src="../../slides/img/steps/s10/st-ide_sel-9.webp" alt="บรรทัดบนสุดของโค้ด บรรทัด 1 เป็น SCENE_IP ว่าง เลข 9" width="560">

**10.** ใน **BENTO IDE** ไม่ต้องวาง 5 บรรทัด IDE ใส่ที่อยู่และพอร์ตให้เองตอนกด **Run on Emulator**

<img src="../../slides/img/steps/s10/st-ide_paste-10.webp" alt="บรรทัดบนสุดของโค้ด เลข 10 (ภาพนี้ถ่ายตอนยังวาง 5 บรรทัด ตอนนี้ปล่อย SCENE_IP ว่างไว้)" width="560">

**11.** ใน **BENTO IDE** แถบบน กด **Run on Emulator** <!-- emu-ok: c ภารกิจและการทดลองของคาบรันบน Emulator -->

<img src="../../slides/img/steps/s10/st-ide_run-11.webp" alt="ปุ่มรันบน Emulator บนแถบของ BENTO IDE เลข 11" width="560">

**12.** ใน **Chrome** ถ้ามีกล่องขอต่ออุปกรณ์ในเครือข่าย กด **Allow**

<img src="../../slides/img/steps/s10/st-chrome_allow-12.webp" alt="กล่องของ Chrome ขอเข้าถึงอุปกรณ์ในเครือข่าย ปุ่ม Allow เลข 12" width="560">

*ภาพจาก BENTO IDE, BENTO Scene, Chrome · หน้าต่างตัวอย่างในภาพเป็นของสายผู้สูงอายุ ของเราขึ้นชื่อสายเรา*

<img src="../../slides/img/course/s10-pos-board-connected.webp" alt="แผงต่อบอร์ดของ Scene ขึ้นชื่อบอร์ด bento-pos-basic พร้อมคำว่า Connected" width="300">

*ต่อได้แล้วจะขึ้นชื่อบอร์ดกับ Connected ภาพจาก BENTO Scene 0.7.3 ตัวอย่างรันใน Emulator ท้ายชื่อบอร์ดเป็นรหัสสุ่ม*

<a id="rt-steps"></a>

#### 1ข ลง reTerminal ทีละคลิก

**1.** ใน **BENTO IDE** หน้า **Welcome** กดการ์ด **BENTO RPi (reTerminal)**

<img src="../../slides/img/steps/s10/st-rt_card-1.webp" alt="การ์ด BENTO RPi (reTerminal) ในหน้า Welcome เลข 1" width="560">

**2.** ใน **BENTO IDE** หน้า **Welcome** มุมขวาบน กด **×**

<img src="../../slides/img/steps/s10/st-rt_close-2.webp" alt="ปุ่มปิดหน้าต่าง Welcome เลข 2" width="560">

**3.** ใน **BENTO IDE** แถบเครื่องมือ กด **Examples**

<img src="../../slides/img/steps/s10/st-rt_examples-3.webp" alt="ปุ่ม Examples บนแถบเครื่องมือ เลข 3" width="560">

**4.** ใน **BENTO IDE** ช่องค้นหา พิมพ์ id ตัวอย่างที่ลง reTerminal ได้

<img src="../../slides/img/steps/s10/st-rt_search-4.webp" alt="ช่องค้นหาตัวอย่าง เลข 4" width="560">

**5.** ใน **BENTO IDE** กดการ์ดตัวอย่างนั้น

<img src="../../slides/img/steps/s10/st-rt_excard-5.webp" alt="การ์ดตัวอย่าง เลข 5" width="560">

**6.** ใน **BENTO IDE** กด **Open in Python**

<img src="../../slides/img/steps/s10/st-rt_open-6.webp" alt="ปุ่ม Open in Python เลข 6" width="560">

**ถ้าขึ้นกล่อง Replace the code in the editor?** กดปุ่มสีม่วง **Open …**

<img src="../../slides/img/steps9/s02/replace-box.webp" alt="กล่องถามว่าจะแทนโค้ดในช่องไหม ปุ่มสีม่วง Open" width="420">

**7.** ใน **BENTO Scene** แผง **ต่อบอร์ด** กดไอคอนคัดลอกของกล่อง 5 บรรทัด

<img src="../../slides/img/steps/s10/st-sc_copy-7.webp" alt="ไอคอนคัดลอกของกล่อง 5 บรรทัด เลข 7" width="560">

**8.** ใน **BENTO IDE** ช่องโค้ด ลากเลือกบรรทัด 1–6 ตั้งแต่ `SCENE_IP = ""` ถึง `PREFIX = "…"`

<img src="../../slides/img/steps/s10/st-rt_sel-8.webp" alt="บรรทัด 1 ถึง 6 ที่เลือกในช่องโค้ด เลข 8" width="560">

**9.** ใน **BENTO IDE** วาง 5 บรรทัดจากแผง **ต่อบอร์ด** (คัดลอกในข้อ 7) ทับบรรทัด 1–6 ตรวจ: บรรทัด 1 ขึ้นต้น `BROKER =` มี `PREFIX` บรรทัดเดียว

<img src="../../slides/img/steps/s10/st-rt_pasted-9.webp" alt="5 บรรทัดที่วางแล้ว บรรทัดแรกเป็น BROKER เลข 9" width="560">

**10.** ใน **BENTO IDE** แถบเครื่องมือ กด **Program to Device**

<img src="../../slides/img/steps/s10/st-rt_ptd-10.webp" alt="ปุ่ม Program to Device เลข 10" width="560">

**11.** ใน **BENTO IDE** อ่าน PIN ใช้ครั้งเดียวบนการ์ด ไปพิมพ์บน reTerminal (**Settings** › **BENTO IDE**)

<img src="../../slides/img/steps/s10/st-rt_pin-11.webp" alt="การ์ด Program your BENTO RPi ที่มี PIN ถูกปิดไว้ เลข 11" width="560">

**12.** ที่จอ **reTerminal** หน้า **Settings** แตะ **BENTO IDE**

<img src="../../slides/img/steps/s10/st-rt_tab-12.webp" alt="แท็บ BENTO IDE ในหน้า Settings ของ reTerminal เลข 12" width="560">

**13.** ที่จอ **reTerminal** แตะตัวเลข ใส่ PIN จากการ์ดในช่อง **PIN from BENTO IDE**

<img src="../../slides/img/steps/s10/st-rt_type-13.webp" alt="ช่อง PIN from BENTO IDE และแป้นตัวเลข เลข 13" width="560">

**14.** ที่จอ **reTerminal** กล่อง **Enter your BENTO PIN** ใส่ PIN เจ้าของบอร์ด (โค้ชบอก ห้ามจดหรือถ่าย)

<img src="../../slides/img/steps/s10/st-rt_bpin-14.webp" alt="กล่อง Enter your BENTO PIN เลข 14" width="560">

**15.** ที่จอ **reTerminal** แตะ **OK**

<img src="../../slides/img/steps/s10/st-rt_ok-15.webp" alt="ปุ่ม OK ของกล่อง PIN เลข 15" width="560">

**16.** ใน **BENTO IDE** การ์ด **Is this your board?** เป็นเครื่องเรา กด **Yes**

<img src="../../slides/img/steps/s10/st-rt_yes-16.webp" alt="การ์ด Is this your board ปุ่ม Yes เลข 16" width="560">

**17.** ใน **BENTO IDE** กล่อง **Upload Successful** กด **OK**

<img src="../../slides/img/steps/s10/st-upok-17.webp" alt="ปุ่ม OK ของ Upload Successful เลข 17" width="560">

*ภาพจาก BENTO IDE, BENTO Scene, จอ reTerminal · id ในช่องค้นหาของภาพเป็นตัวอย่างหนึ่ง ใช้ id ของเรา · PIN ถูกปิดไว้ · ชื่อเครื่องถูกปิดไว้*

จับคู่ครั้งเดียวต่อคาบ จับคู่แล้วข้ามข้อ 11–16 ป้ายมุมจอเป็น **SIM** จนกว่าจะต่อ Scene: หัวข้อ [ต่อบอร์ดจริงเข้า Scene](#real-board) (ลองแล้วจริงบน Eva Kit และ reTerminal)

<img src="../../slides/img/steps/s10/s10-crop-rt-sim-label.webp" alt="มุมล่างของจอ reTerminal ขึ้นป้าย SIM" width="480">

*ป้าย SIM = ยังไม่ได้ต่อ Scene (จอ hmi-pos-scene-basic เป็นตัวแทนของทุกสาย)*

<img src="../../slides/img/steps/s10/s10-rt-f1-scene.webp" alt="BENTO Scene ชิ้น reTerminal ของคุณ ปุ่ม F1 เป็น 1 ไฟ USR เป็น 1" width="360">

<img src="../../slides/img/steps/s10/s10-rt-f1-unit.webp" alt="จอ reTerminal ขึ้น linked ปุ่ม F1 สีเขียว หัวข้อ esi/rt1/state" width="480">

*สองภาพนี้เมื่อต่อ Scene แล้ว: ผลของ esi-reterminal-board-to-scene ตัวอย่างอื่นหน้าตาต่างกัน*

#### 1ค ให้ Scene ตัดสินภารกิจแรก

**1.** ใน **Emulator** บนจอตัวอย่าง แตะ **ส่งสถานะ** 1 ครั้งตอนระบบปกติ (ถ้ามีปุ่ม)

<img src="../../slides/img/steps/s10/st-emu_send-1.webp" alt="ปุ่ม ส่งสถานะ บนจอตัวอย่าง เลข 1" width="560">

**2.** ใน **BENTO Scene** แผงล่างขวา กดแท็บ **ภารกิจ**

<img src="../../slides/img/steps/s10/st-ms_tab-2.webp" alt="แท็บ ภารกิจ เลข 2" width="560">

**3.** ใน **BENTO Scene** ถ้าขึ้นปุ่ม **ใช้ ×N** กดปุ่มนั้น

<img src="../../slides/img/steps/s10/st-ms_speed-3.webp" alt="ปุ่ม ใช้ ×N เลข 3" width="560">

**4.** ใน **BENTO Scene** ภารกิจของสายเรา กด **เริ่ม**

<img src="../../slides/img/steps/s10/st-ms_start-4.webp" alt="ปุ่ม เริ่ม ของภารกิจ เลข 4" width="560">

**5.** ใน **BENTO Scene** รอดูแต่ละข้อจนการ์ดสรุปผล

<img src="../../slides/img/steps/s10/st-card_pass-5.webp" alt="การ์ดสรุปผลภารกิจ Pass เลข 5" width="560">

**6.** ใน **BENTO Scene** อ่านบรรทัด **ค่าตอนตัดสิน**

<img src="../../slides/img/steps/s10/st-card_values-6.webp" alt="บรรทัดค่าตอนตัดสิน Values then เลข 6" width="560">

*ภาพจาก BENTO Emulator, BENTO Scene · จอในภาพเป็นของ hmi-pos-scene-basic · ภารกิจในภาพเป็นของระบบอื่น ปุ่มอยู่ที่เดียวกัน · การ์ดในภาพเป็นหน้าจอภาษาอังกฤษของ fridge_door · การ์ดในภาพเป็นหน้าจอภาษาอังกฤษ*

<img src="../../slides/img/course/s10-pos-door-unchanged.webp" alt="แท็บภารกิจของ Scene ขึ้น Pass every check held in 31.7 s ภารกิจ Chiller door left open" width="640">

*ภาพจาก BENTO Scene 0.7.3 โค้ชรัน `hmi-pos-scene-basic` ใน Emulator ที่ ×10 Pass = ผ่าน*

บอร์ดส่งชื่อคำเตือนอย่างไร (`send()` ของ `hmi-machine-control-scene-mid` บรรทัด 1154–1158):

```python
# A "alarms": a = ชื่อคำเตือน   B msg = ข้อความที่ส่ง
msg = {"board": CLIENT, "n": L["n"], "alarms": a, "cnc2": cnc2(),
       "bar": int(V["bar"]), "oil": _rnd(V["oil"], 1)}
```

<img src="../../slides/img/steps/s10/s10-crop-dots-send.webp" alt="การ์ดภารกิจไม่ผ่าน ตัว A ที่ชื่อคำเตือนที่รอ ตัว B ที่ค่าตอนตัดสิน" width="640">

*A ชื่อใน `"alarms": a` คือชื่อที่การ์ดภารกิจรอ B `msg` ไป `gateway/status` แล้ว Scene อ่านเป็นค่าตอนตัดสิน (ภาพการ์ด fridge_door เป็นตัวแทน)*
- **ควรเห็น:** แผง **ต่อบอร์ด** ขึ้นชื่อบอร์ดของตัวอย่างพร้อมคำว่า **Connected** และการ์ดภารกิจสรุปผลอย่างใดอย่างหนึ่ง: **ผ่าน**, **ไม่ผ่าน**, **ยังตัดสินไม่ได้** ตัวอย่างจริงของโค้ช (`hmi-pos-scene-basic` ภารกิจ `fridge_door`) ผ่านทุกข้อใน 31.7 วินาที ส่วนตัว mid ของสายเรา: รันเองแล้วจด
- **บอร์ดมีปัญหา:** ทำ 1ก และ 1ค ด้วย Emulator ได้ครบ ข้าม 1ข
- **ผ่านเมื่อ:** จดผลที่ขึ้นจริง และอธิบายได้ว่าบอร์ดส่งคำเตือนชื่ออะไรไปที่ `<คำนำหน้า>gateway/status` (ดูได้ในแผงข้อความ MQTT ตัวกรอง บอร์ด) และชี้ฟังก์ชัน `on_<id ของภารกิจ>()` ที่ตัดสินเรื่องนี้ในโค้ดได้
- **ติดขัด:** ไม่ผ่าน ให้เปิดแถว `gateway/status` ดูว่าชื่อคำเตือนตรงกับที่ภารกิจตรวจไหม หัวไฟล์ของตัวอย่างทุกตัวเขียนชื่อคำเตือนที่ส่งไว้ (เช่น บรรทัด 16 ของ `hmi-pos-scene-mid`)

#### ถ้า Scene ไม่รับ Emulator: จับคู่ BENTO IDE

**ถ้าเห็นแบบนี้:** Scene ขึ้น "… (BENTO IDE) เชื่อมต่อไม่ได้: IDE ต้องส่งรหัสเข้าร่วมหรือชื่อผู้ใช้และรหัสผ่านมาด้วย Scene ไม่รับหน้า IDE ที่ไม่มีรหัสเมื่อแชร์ในเครือข่าย" หรือจอ Emulator ค้าง `SIM  เปิด Scene หรือจับคู่` (เคยจับคู่แล้ว ข้อความลงท้ายด้วย "ใหม่") และ TERMINAL ขึ้น `CONNACK refused rc=5`

Scene ที่ตั้งรหัสลับแล้วรับเฉพาะ IDE ที่จับคู่ เปลี่ยนกลับเป็น **เครื่องนี้เท่านั้น** ก็ยังไม่รับ · BENTO IDE จำการจับคู่ครั้งล่าสุดเท่านั้น เปลี่ยนไปใช้อีกระบบ หรือกลับมาจากระบบอื่นที่จับคู่ไว้ ให้จับคู่ใหม่ (เปลี่ยนเบราว์เซอร์ก็ต้องจับคู่ใหม่)

**1.** ใน **BENTO Scene** ใต้แถบบน กดป้าย **ตั้งรหัสแล้ว** (หรือ **แชร์แล้ว**)

<img src="../../slides/img/steps9/pair/p01.webp" alt="เลข 1 ป้าย เครื่องนี้เท่านั้น ตั้งรหัสแล้ว" width="480">

**2.** ใน **BENTO Scene** หน้าต่าง **แชร์และจับคู่** กด **จับคู่ BENTO IDE**

<img src="../../slides/img/steps9/pair/p02.webp" alt="เลข 2 ปุ่ม จับคู่ BENTO IDE" width="480">

**3.** ใน **BENTO Scene** ดูรหัส 9 ตัว เปิดหน้าต่างนี้ค้างไว้

<img src="../../slides/img/steps9/pair/p03.webp" alt="เลข 3 รหัส 9 ตัว ปิดทึบ" width="480">

**4.** ใน **BENTO IDE** แถบเครื่องมือ กด **BENTO Scene**

<img src="../../slides/img/steps9/pair/p04.webp" alt="เลข 4 ปุ่ม BENTO Scene" width="480">

**5.** ใน **BENTO IDE** กด **ใช้ 127.0.0.1**

<img src="../../slides/img/steps9/pair/p05.webp" alt="เลข 5 ปุ่ม ใช้ 127.0.0.1" width="480">

**6.** ใน **BENTO IDE** ช่อง **รหัส 9 ตัว** พิมพ์รหัสจากข้อ 3

<img src="../../slides/img/steps9/pair/p06.webp" alt="เลข 6 ช่องรหัส 9 ตัว" width="480">

**7.** ใน **BENTO IDE** กด **จับคู่ · Pair**

<img src="../../slides/img/steps9/pair/p07.webp" alt="เลข 7 ปุ่ม จับคู่ Pair" width="480">

**8.** ใน **BENTO IDE** เมื่อขึ้น **จับคู่กับ … แล้ว** กด **ปิด · Close**

<img src="../../slides/img/steps9/pair/p08.webp" alt="เลข 8 ปุ่ม ปิด Close" width="480">

**9.** ใน **BENTO IDE** หัวแผง Emulator กด **■ Stop**

<img src="../../slides/img/steps9/pair/p09.webp" alt="เลข 9 ปุ่ม Stop" width="480">

**10.** ใน **BENTO IDE** กด **▶ Run on Emulator** <!-- emu-ok: จับคู่ BENTO IDE ใช้กับ Emulator เท่านั้น -->

<img src="../../slides/img/steps9/pair/p10.webp" alt="เลข 10 ปุ่มรันจอจำลอง" width="480">

ถ้า Chrome ขึ้นกล่องขอสิทธิ์ต่อกับเครื่องนี้ กด **Allow** · รหัสใช้ได้ 10 นาที ใช้ครั้งเดียว

**ควรเห็น:** จอ Emulator ขึ้น **LIVE** และแผง **ต่อบอร์ด** ของ Scene ขึ้นบอร์ดว่า **ต่ออยู่**

### กิจกรรม 1 ต่อ ทำให้ภารกิจไม่ผ่านด้วยการแก้ชื่อคำเตือน 1 ตัวอักษร
- **เป้า:** เห็นว่าชื่อคำเตือนที่บอร์ดส่งผิดตัวเดียว ภารกิจก็ตัดสินว่าไม่ผ่าน
- **ทาย:** ชื่อคำเตือนหายไป 1 ตัวอักษร จอยังเตือนอยู่ไหม แล้วภารกิจจะตัดสินว่าอะไร
- **ใช้จริงที่ไหน:** ระบบเฝ้าระวังที่ชื่อเหตุไม่ตรงกัน จะมองไม่เห็นเหตุจริง ทั้งที่จอยังขึ้นเตือนอยู่
- **ตัวอย่าง:** [`hmi-pos-scene-basic`](https://ide.bentoedge.com/?example=hmi-pos-scene-basic) ภารกิจ `fridge_door` (โค้ชแก้แล้วรันจริงใน Emulator)
- **ทำ:**

**1.** ใน **BENTO IDE** หน้า **Welcome** กดการ์ด **BENTO RPi (reTerminal)**

<img src="../../slides/img/steps/s10/st-rt_card-1.webp" alt="การ์ด BENTO RPi (reTerminal) ในหน้า Welcome เลข 1" width="560">

**2.** ใน **BENTO IDE** หน้า **Welcome** มุมขวาบน กด **×**

<img src="../../slides/img/steps/s10/st-rt_close-2.webp" alt="ปุ่มปิดหน้าต่าง Welcome เลข 2" width="560">

**3.** ใน **BENTO IDE** เปิดลิงก์ [`hmi-pos-scene-basic`](https://ide.bentoedge.com/?example=hmi-pos-scene-basic)

<img src="../../slides/img/steps/s10/st-ide_title-3.webp" alt="หัวหน้าต่างตัวอย่างที่เปิดจากลิงก์ เลข 3" width="560">

**4.** ใน **BENTO IDE** หน้าต่างตัวอย่าง กด **Open in Python**

<img src="../../slides/img/steps/s10/st-ide_open-4.webp" alt="ปุ่ม Open in Python ของหน้าต่างตัวอย่าง เลข 4" width="560">

**ถ้าขึ้นกล่อง Replace the code in the editor?** กดปุ่มสีม่วง **Open …**

<img src="../../slides/img/steps9/s02/replace-box.webp" alt="กล่องถามว่าจะแทนโค้ดในช่องไหม ปุ่มสีม่วง Open" width="420">

**5.** ใน **BENTO Scene** แถบบนซ้าย กด **เปลี่ยนระบบ**

<img src="../../slides/img/steps/s10/st-sc_change-5.webp" alt="ปุ่ม เปลี่ยนระบบ เลข 5" width="560">

**6.** ใน **BENTO Scene** รายการระบบ เลื่อนหาแล้วกด **ร้านกาแฟสาขา**

<img src="../../slides/img/steps/s10/st-sc_sysfind-6.webp" alt="หัวรายการระบบของ Scene เลข 6" width="560">

**7.** ใน **BENTO Scene** และ **BENTO IDE** จับคู่ใหม่หลังเปิดร้านกาแฟสาขา: ถ้า Scene แชร์ให้บอร์ดอยู่แล้ว ไม่ต้องเปลี่ยนการเชื่อมต่อ จับคู่ได้เลย ถ้ายังไม่แชร์ ให้ตั้งเป็น **เครื่องนี้เท่านั้น** ก่อน › กด **จับคู่ BENTO IDE** › ปล่อย `SCENE_IP` ว่าง (ขั้นเต็มอยู่ในคาบ 1 กิจกรรม 1)

<img src="../../slides/img/course/s01-pair-ide.webp" alt="การ์ดเชื่อมต่อ BENTO Scene ใน IDE หลังจับคู่แล้ว เลข 7" width="560">

**8.** ใน **BENTO IDE** ดูบรรทัด 1 ยังเป็น `SCENE_IP = ""` ไม่ต้องแก้

<img src="../../slides/img/steps/s10/st-ide_sel-8.webp" alt="บรรทัดบนสุดของโค้ด บรรทัด 1 เป็น SCENE_IP ว่าง เลข 8" width="560">

**9.** ใน **BENTO IDE** ไม่ต้องวาง 5 บรรทัด IDE ใส่ที่อยู่และพอร์ตให้เองตอนกด **Run on Emulator**

<img src="../../slides/img/steps/s10/st-ide_paste-9.webp" alt="บรรทัดบนสุดของโค้ด เลข 9 (ภาพนี้ถ่ายตอนยังวาง 5 บรรทัด ตอนนี้ปล่อย SCENE_IP ว่างไว้)" width="560">

**10.** ใน **BENTO IDE** แถบบน กด **Run on Emulator** <!-- emu-ok: c ภารกิจและการทดลองของคาบรันบน Emulator -->

<img src="../../slides/img/steps/s10/st-ide_run-10.webp" alt="ปุ่มรันบน Emulator บนแถบของ BENTO IDE เลข 10" width="560">

**11.** ใน **BENTO Scene** ภารกิจ `fridge_door` กด **เริ่ม** ตัดสิน 1 รอบก่อนแก้

<img src="../../slides/img/steps/s10/st-ms_start-11.webp" alt="ปุ่ม เริ่ม ของภารกิจ เลข 11" width="560">

**12.** ใน **BENTO IDE** บรรทัด 622 (หาด้วย Ctrl+F) แก้ `"fridge_door_open"` เป็น `"fridge_door_opn"`

<img src="../../slides/img/steps/s10/st-alarm_line-12.webp" alt="บรรทัดโค้ดที่ใส่ชื่อคำเตือน เลข 12" width="560">

**13.** ใน **BENTO IDE** แถบบน กด **Run on Emulator** <!-- emu-ok: c ภารกิจและการทดลองของคาบรันบน Emulator -->

<img src="../../slides/img/steps/s10/st-ide_run-13.webp" alt="ปุ่มรันบน Emulator บนแถบของ BENTO IDE เลข 13" width="560">

**14.** ใน **BENTO Scene** การ์ดภารกิจ กดเริ่มภารกิจ `fridge_door` อีกครั้ง

<img src="../../slides/img/steps/s10/st-card_again-14.webp" alt="ปุ่มเริ่มภารกิจอีกครั้งบนการ์ด เลข 14" width="560">

**15.** ใน **BENTO Scene** อ่านบรรทัด **ค่าตอนตัดสิน**

<img src="../../slides/img/steps/s10/st-card_values-15.webp" alt="บรรทัดค่าตอนตัดสิน Values then เลข 15" width="560">

*ภาพจาก BENTO IDE, BENTO Scene · หน้าต่างตัวอย่างในภาพเป็นของสายผู้สูงอายุ ของเราขึ้นชื่อสายเรา · แถวร้านกาแฟสาขาอยู่ถัดลงไป ไม่อยู่ในภาพ · ภารกิจในภาพเป็นของระบบอื่น ปุ่มอยู่ที่เดียวกัน · การ์ดในภาพเป็นหน้าจอภาษาอังกฤษ*

เลขบรรทัดของ `a.append("fridge_door_open")` คือ 396 (ไม่ได้วาง 5 บรรทัด เลขจึงไม่เลื่อน ถ้าวางไปแล้วจะเป็น 395)

<img src="../../slides/img/course/s10-pos-door-edit.webp" alt="แท็บภารกิจของ Scene ขึ้น Fail step 1 the board reports the alarm fridge_door_open did not happen within 4 system min และ Values then gateway.status.alarms has fridge_door_open เป็น false" width="560">

*ภาพจาก BENTO Scene 0.7.3 โค้ชรันใน Emulator Fail = ไม่ผ่าน Values then = ค่าตอนตัดสิน*

- **ควรเห็น:** การ์ดขึ้น **ไม่ผ่าน** ข้อ 1 ค่าตอนตัดสินบอกว่า `gateway.status.alarms` ไม่มี `fridge_door_open` และแถบบนของ Scene ขึ้นชื่อที่สะกดผิด `fridge_door_opn`
- **บอร์ดมีปัญหา:** ไม่กระทบขั้นนี้ ภารกิจตัดสินบน Emulator อยู่แล้ว
- **ผ่านเมื่อ:** ได้ภาพการ์ดไม่ผ่านของตัวเอง และบอก 1 ประโยคว่าทำไมจอที่ยังเตือนอยู่ถึงไม่ผ่านภารกิจ
- **ลองกับสายอื่น (โค้ชแก้แล้วรันจริงใน Emulator กับตัว basic ของระบบเดียวกัน ได้ไม่ผ่านทุกตัว):** `grid_overvoltage`→`grid_overvolt` (energy), `air_low`→`air_lo` (industry), `srv_temp_high`→`srv_temp_hi` (building), `man_trap_FZ2`→`man_trap_FZ3` (logistics บรรทัด 797 ของ `hmi-logistics-scene-basic`), `{"route":`→`{"rte":` (city ops บรรทัด 925 ของ `hmi-city-ops-scene-basic`) ค้นชื่อด้วย Ctrl+F (เลขบรรทัดเป็นของตัวอย่างที่ไม่ได้วาง 5 บรรทัด) ส่วน `supervisory` (security) กับ `med_cabinet` (elder care) ไม่มีผลแก้ชื่อที่ใช้ได้ อย่าใช้สองตัวนี้ทำกิจกรรมนี้
- **ติดขัด:** ยังขึ้นผ่าน แปลว่า Emulator ยังรันโค้ดเก่า กด **Run on Emulator** ใหม่ก่อนกด **เริ่ม** <!-- emu-ok: c ภารกิจของขั้นนี้ตัดสินบน Emulator -->

### กิจกรรม 2 อ่านค่า PLC ให้ตรงกันสามที่
- **เป้า:** อ่านค่าเดียวกันได้สามที่ คือการ์ดบนภาพ แผงรีจิสเตอร์ PLC และจอ reTerminal ที่อ่านผ่าน Modbus (บอร์ดมีปัญหา: สองที่แรก)
- **ใช้จริงที่ไหน:** ช่างเทียบตัวเลขบนจอกับตู้ PLC ก่อนเชื่อตัวเลข รู้ว่าช่องไหนเก็บเป็นสิบเท่า
- **ทาย:** หลังเล่นเหตุถังน้ำต่ำ ค่าในแผงรีจิสเตอร์กับการ์ดบนภาพจะเปลี่ยนพร้อมกันไหม
- **ก่อนเริ่ม:** [เปิดเซิร์ฟเวอร์ Modbus ทีละคลิก](#modbus-on)
- **ลองเล่นก่อน:** เปิดแผงรีจิสเตอร์ PLC ของฟาร์มผัก ทายว่าระดับถัง 599 การ์ดถังจะเขียนเท่าไร

**1.** ใน **BENTO Scene** แถบบนซ้าย กด **เปลี่ยนระบบ**

<img src="../../slides/img/steps/s10/st-sc_change-1.webp" alt="ปุ่ม เปลี่ยนระบบ เลข 1" width="560">

**2.** ใน **BENTO Scene** รายการระบบ กด **ฟาร์มผัก**

<img src="../../slides/img/steps/s10/st-sc_syslist-2.webp" alt="รายการระบบของ Scene เลข 2" width="560">

**3.** ใน **BENTO Scene** แถบสถานะ ดูจุดหน้าคำว่า **PLC** ต้องเขียว

<img src="../../slides/img/steps/s10/st-plc_dot-3.webp" alt="จุด PLC บนแถบสถานะ เลข 3" width="560">

**4.** ใน **BENTO Scene** แถบบน เปิดสวิตช์ **แผงช่าง**

<img src="../../slides/img/steps/s10/st-plc_tech-4.webp" alt="สวิตช์ แผงช่าง เลข 4" width="560">

**5.** ใน **BENTO Scene** แผงรีจิสเตอร์ PLC กดแท็บ **ค่าวัด**

<img src="../../slides/img/steps/s10/st-plc_tab-5.webp" alt="แท็บ ค่าวัด ของแผงรีจิสเตอร์ เลข 5" width="560">

**6.** ใน **BENTO Scene** อ่านแถว **ระดับถัง**

<img src="../../slides/img/steps/s10/st-plc_row-6.webp" alt="แถว ระดับถัง ในแผงรีจิสเตอร์ เลข 6" width="560">

**7.** ใน **BENTO Scene** ชี้เมาส์ที่ชื่อแถว ดูชื่อเดิม

<img src="../../slides/img/steps/s10/st-plc_name-7.webp" alt="ชื่อรีจิสเตอร์ที่ให้ชี้เมาส์ เลข 7" width="560">

**8.** ใน **BENTO Scene** หารค่าด้วย 10 เทียบการ์ด **ถังน้ำ T-101** บนภาพ

<img src="../../slides/img/steps/s10/st-plc_card-8.webp" alt="การ์ดถังน้ำ T-101 เลข 8" width="560">

*ภาพจาก BENTO Scene · ภาพบอกจุดที่ชี้ ไม่มีกล่องชื่อเดิม*

<img src="../../slides/img/guide/bs_modbus.webp" alt="หน้าต่าง Scene ระบบฟาร์มผัก แผงรีจิสเตอร์ PLC ด้านขวา และการ์ดถังน้ำ T-101" width="720">

*ช่องระดับถัง 594 ในแผงรีจิสเตอร์ = 59.4 % บนการ์ดถัง T-101 (เลขของคุณจะต่าง) พอร์ตในภาพเป็นของเครื่องที่ถ่าย*

- **ตัวอย่าง:** [`modbus-register-browser`](https://ide.bentoedge.com/?example=modbus-register-browser) กับระบบสายบรรจุขวด PET หรือ [`modbus-tank-pump`](https://ide.bentoedge.com/?example=modbus-tank-pump) กับระบบฟาร์มผัก (ไม่ขึ้นในช่องค้นหาของ Eva ห้ามลง Eva Kit ลง reTerminal ได้ตามขั้นด้านล่าง) เปิดเซิร์ฟเวอร์ Modbus ของระบบนั้นก่อน
- **ทำ:**

**1.** ใน **BENTO Scene** เปิดระบบที่มี PLC จุดหน้าคำว่า **PLC** ต้องเขียว

<img src="../../slides/img/steps/s10/st-plc_dot-1.webp" alt="จุด PLC บนแถบสถานะ เลข 1" width="560">

**2.** ใน **BENTO Scene** แผง **ต่อบอร์ด** จดช่อง **Modbus TCP** และ **Unit ID**

<img src="../../slides/img/steps/s10/st-plc_port-2.webp" alt="ช่อง Modbus TCP และ Unit ID เลข 2" width="560">

**3.** ใน **BENTO Scene** แผงรีจิสเตอร์ PLC กดแท็บ **ค่าวัด**

<img src="../../slides/img/steps/s10/st-plc_tab-3.webp" alt="แท็บ ค่าวัด ของแผงรีจิสเตอร์ เลข 3" width="560">

**4.** ใน **BENTO Scene** อ่านช่องระดับถังหรือขวดดี หาร 10 เทียบการ์ดบนภาพ

<img src="../../slides/img/steps/s10/st-plc_row-4.webp" alt="แถว ระดับถัง ในแผงรีจิสเตอร์ เลข 4" width="560">

**5.** ใน **BENTO IDE** เปิดลิงก์ [`modbus-register-browser`](https://ide.bentoedge.com/?example=modbus-register-browser) (ฟาร์มผักใช้ [`modbus-tank-pump`](https://ide.bentoedge.com/?example=modbus-tank-pump))

<img src="../../slides/img/steps/s10/st-mod_title-5.webp" alt="หัวหน้าต่างตัวอย่าง modbus-register-browser เลข 5" width="560">

**6.** ใน **BENTO IDE** หน้าต่างตัวอย่าง กด **Open in Python**

<img src="../../slides/img/steps/s10/st-mod_open-6.webp" alt="ปุ่ม Open in Python ของตัวอย่าง Modbus เลข 6" width="560">

**ถ้าขึ้นกล่อง Replace the code in the editor?** กดปุ่มสีม่วง **Open …**

<img src="../../slides/img/steps9/s02/replace-box.webp" alt="กล่องถามว่าจะแทนโค้ดในช่องไหม ปุ่มสีม่วง Open" width="420">

**7.** ใน **BENTO Scene** แผง **ต่อบอร์ด** กดไอคอนคัดลอกของกล่อง 5 บรรทัด

<img src="../../slides/img/steps/s10/st-plc_copy-7.webp" alt="ไอคอนคัดลอกกล่อง 5 บรรทัดที่มี PLC_PORT เลข 7" width="560">

**8.** ใน **BENTO IDE** ช่องโค้ด ลากเลือกบรรทัด 1–6 ตั้งแต่ `SCENE_IP = ""` ถึง `PREFIX = "…"`

<img src="../../slides/img/steps/s10/st-rt_sel-8.webp" alt="บรรทัด 1 ถึง 6 ที่เลือกในช่องโค้ด เลข 8" width="560">

**9.** ใน **BENTO IDE** วาง 5 บรรทัดจากแผง **ต่อบอร์ด** (คัดลอกในข้อ 7) ทับบรรทัด 1–6 ตรวจ: บรรทัด 1 ขึ้นต้น `BROKER =` มี `PREFIX` บรรทัดเดียว

<img src="../../slides/img/steps/s10/st-rt_pasted-9.webp" alt="5 บรรทัดที่วางแล้ว บรรทัดแรกเป็น BROKER เลข 9" width="560">

**10.** ใน **BENTO IDE** แถบเครื่องมือ กด **Program to Device**

<img src="../../slides/img/steps/s10/st-rt_ptd-10.webp" alt="ปุ่ม Program to Device เลข 10" width="560">

**11.** ใน **BENTO IDE** อ่าน PIN ใช้ครั้งเดียวบนการ์ด ไปพิมพ์บน reTerminal (**Settings** › **BENTO IDE**)

<img src="../../slides/img/steps/s10/st-rt_pin-11.webp" alt="การ์ด Program your BENTO RPi ที่มี PIN ถูกปิดไว้ เลข 11" width="560">

**12.** ที่จอ **reTerminal** หน้า **Settings** แตะ **BENTO IDE**

<img src="../../slides/img/steps/s10/st-rt_tab-12.webp" alt="แท็บ BENTO IDE ในหน้า Settings ของ reTerminal เลข 12" width="560">

**13.** ที่จอ **reTerminal** แตะตัวเลข ใส่ PIN จากการ์ดในช่อง **PIN from BENTO IDE**

<img src="../../slides/img/steps/s10/st-rt_type-13.webp" alt="ช่อง PIN from BENTO IDE และแป้นตัวเลข เลข 13" width="560">

**14.** ที่จอ **reTerminal** กล่อง **Enter your BENTO PIN** ใส่ PIN เจ้าของบอร์ด (โค้ชบอก ห้ามจดหรือถ่าย)

<img src="../../slides/img/steps/s10/st-rt_bpin-14.webp" alt="กล่อง Enter your BENTO PIN เลข 14" width="560">

**15.** ที่จอ **reTerminal** แตะ **OK**

<img src="../../slides/img/steps/s10/st-rt_ok-15.webp" alt="ปุ่ม OK ของกล่อง PIN เลข 15" width="560">

**16.** ใน **BENTO IDE** การ์ด **Is this your board?** เป็นเครื่องเรา กด **Yes**

<img src="../../slides/img/steps/s10/st-rt_yes-16.webp" alt="การ์ด Is this your board ปุ่ม Yes เลข 16" width="560">

**17.** ใน **BENTO IDE** กล่อง **Upload Successful** กด **OK**

<img src="../../slides/img/steps/s10/st-upok-17.webp" alt="ปุ่ม OK ของ Upload Successful เลข 17" width="560">

**18.** ที่จอ **reTerminal** อ่านค่าเดียวกัน การ์ด **บอร์ดอ่าน PLC** ใน Scene นับเพิ่ม

<img src="../../slides/img/steps/s10/st-mod_screen-18.webp" alt="จอ modbus-register-browser ตารางรีจิสเตอร์ เลข 18" width="560">

**19.** ใน **BENTO Scene** แผงช่าง กดเหตุขัดข้อง 1 อย่าง จดค่าอีกรอบ

<img src="../../slides/img/steps/s10/st-faults-19.webp" alt="ปุ่มเหตุขัดข้องในแผงช่าง เลข 19" width="560">

**20.** ใน **BENTO Scene** กด **รีเซ็ตระบบ** จดค่าอีกรอบ

<img src="../../slides/img/steps/s10/st-reset-20.webp" alt="ปุ่ม รีเซ็ตระบบ เลข 20" width="560">

*ภาพจาก BENTO Scene, BENTO IDE, จอ reTerminal, BENTO Emulator · พอร์ตในภาพเป็นของเครื่องที่ถ่าย · PIN ถูกปิดไว้ · ชื่อเครื่องถูกปิดไว้ · จอตัวอย่าง Modbus ถ่ายจาก Emulator ที่อยู่ถูกปิดไว้ · เหตุในภาพเป็นของระบบที่ถ่าย*

จับคู่แล้วในคาบนี้ ข้ามข้อ 11–16

<img src="../../slides/img/ex/modbus-register-browser.webp" alt="จอตัวอย่าง modbus-register-browser ตารางรีจิสเตอร์ของ PLC" width="420">

*`modbus-register-browser` (สายบรรจุขวด PET) บน Emulator*

<img src="../../slides/img/ex/modbus-tank-pump.webp" alt="จอตัวอย่าง modbus-tank-pump สถานีสูบน้ำ T-201" width="420">

*`modbus-tank-pump` (ฟาร์มผัก) บน Emulator*

- **ควรเห็น:** ในภาพลองเล่น (ฟาร์มผัก) ระดับถัง = 599 และคอลัมน์ความหมายเขียน 59.9 % ตรงกับการ์ดถัง, หลังเล่นเหตุและรีเซ็ต ทั้งสองที่เปลี่ยนไปด้วยกัน, จอ reTerminal ตรงกับสองที่แรก และการ์ด **บอร์ดอ่าน PLC** นับเพิ่ม
- **บอร์ดมีปัญหา:** กด **Run on Emulator** กับตัวอย่าง Modbus อ่านโค้ดและหน้าจอ (ป้าย SIM = ค่าจำลอง) แทนข้อ 10–17 ทำตารางสองคอลัมน์ (การ์ด, แผง ÷10) แทน
- **ผ่านเมื่อ:** ตารางในสมุด 3 แถว คือก่อนเหตุ หลังเหตุ และหลังรีเซ็ต แต่ละแถวมีค่าจากการ์ดกับแผงรีจิสเตอร์ ÷10 ต่างกันไม่เกิน 0.1 (และค่าจากจอ reTerminal)
- **ติดขัด:** จอขึ้น SIM หรือ "PLC ไม่ตอบ: เปิด Modbus ใน Scene แล้วหรือยัง" แปลว่าเซิร์ฟเวอร์ Modbus ยังปิด ยังไม่ได้เพิ่ม IP ของ reTerminal หรือยังใช้ 5 บรรทัดเก่าที่ `PLC_PORT = 0`

  <img src="../../slides/img/steps/s10/s10-crop-modbus-allow.webp" alt="การ์ดของ Scene ปฏิเสธการต่อ Modbus มีปุ่ม อนุญาตที่อยู่นี้" width="430">

  *ขึ้นการ์ดนี้ = ยังไม่ได้เพิ่ม IP ของ reTerminal*

### กิจกรรม 3 ตรวจจอตามมาตรฐาน 13 ข้อ ดูเฉพาะข้อที่เปลี่ยน
- **เป้า:** รู้ว่าตัวอย่างระดับกลางของสายเราได้ผลต่างจากที่ตรวจเองในคาบ 6 ข้อไหน และชี้บรรทัดได้ ความหมายของทั้ง 13 ข้อเรียนเต็มแล้วในคาบ 6 (สไลด์ "มาตรฐาน Smart HMI 13 ข้อ" และ "งานรวม: ตรวจจอของฉันตามมาตรฐาน Smart HMI 13 ข้อ") วันนี้ไม่ทวนทีละข้อ
- **ทาย:** ตัว mid ของสายเราจะได้ผลต่างจากตัว basic ที่ตรวจในคาบ 6 ข้อไหน
- **ทำ:**

**1.** ใน **BENTO IDE** (ตัวอย่างจากกิจกรรม 1) แถบเครื่องมือ กดไอคอน **Download .py** ได้ `main.py`

<img src="../../slides/img/steps/s10/st-dl_py-1.webp" alt="ไอคอน Download .py บนแถบเครื่องมือ เลข 1" width="560">

**2.** ใน **BENTO Scene** (ระบบเดียวกัน) แถบบน กด **ไฟล์**

<img src="../../slides/img/steps/s10/st-file_btn-2.webp" alt="ปุ่ม ไฟล์ บนแถบบน เลข 2" width="560">

**3.** ใน **BENTO Scene** เมนู กด **ตรวจ BENTO App ตามมาตรฐาน…**

<img src="../../slides/img/steps/s10/st-file_check-3.webp" alt="เมนู ตรวจ BENTO App ตามมาตรฐาน เลข 3" width="560">

**4.** ใน **BENTO Scene** หน้าต่างเลือกไฟล์ เลือก `main.py` ตรวจชื่อไฟล์บนรายงาน

<img src="../../slides/img/steps/s10/st-rep_head-4.webp" alt="หัวรายงานตรวจ บอกชื่อไฟล์ที่เลือก เลข 4" width="560">

**5.** ใน **BENTO Scene** รายงาน วงข้อที่ผลต่างจากคาบ 6 และข้อ 10–13

<img src="../../slides/img/steps/s10/st-rep_rows-5.webp" alt="แถวผล PASS FAIL ของรายงาน เลข 5" width="560">

**6.** ใน **BENTO IDE** ช่องโค้ด หาบรรทัดของ 2 ข้อนั้น จดเลขบรรทัด

<img src="../../slides/img/steps/s10/st-mc_code-6.webp" alt="ช่องโค้ดของ BENTO IDE พร้อมเลขบรรทัด เลข 6" width="560">

*ภาพจาก BENTO IDE, BENTO Scene · ไม่มีภาพหน้าต่างเลือกไฟล์ ภาพแสดงหัวรายงานที่ได้ (ของ E17.py) · รายงานในภาพเป็นของ E17.py · โค้ดในภาพเป็นตัวแทน*

ตัวอย่าง: ข้อ 2 คือบรรทัด `PREFIX = ...`

<img src="../../slides/img/steps/s10/s10-crop-dots-check26.webp" alt="รายงานตรวจ ตัว A ที่ข้อ 2 ตัว B ที่ข้อ 6" width="480">

*A บรรทัด `PREFIX = "industry/"` เกี่ยวกับข้อ 2: ทุกหัวข้อต้องขึ้นต้นด้วยค่านี้ B `if not L["live"]:` เกี่ยวกับข้อ 6: ไม่ส่งค่าจำลองไป Scene (รายงานของ E17.py ระบบ industry เป็นตัวแทน)*

บรรทัดจาก `hmi-industry-scene-basic` (ตัว mid เลขบรรทัดต่างไป ให้ค้นชื่อแทน):

```python
T_LINE = PREFIX + "line/status"  # 170  ข้อ 2 แบบที่อ่านจากโค้ดได้
mqtt.subscribe(PREFIX + t)       # 582 A ข้อ 2 แบบเดียวกับที่รายงานอ่านไม่ได้
listen()                         # 568 B ข้อ 4 อ่านก่อน subscribe ถัดไป
    if not L["live"]:            # 820 C ข้อ 6 ไม่ส่งค่าจำลองไป Scene
```

<img src="../../slides/img/steps/s10/s10-crop-dots-check246.webp" alt="รายงานตรวจ ข้อ 2 FAIL ข้อ 4 PASS ข้อ 6 FAIL ตัวอักษร A ถึง C" width="640">

*A `PREFIX + t` และ `*args` ตัวตรวจอ่านไม่ได้ ข้อ 2 จึง FAIL B `listen()` ทำให้ข้อ 4 PASS C ส่งโดยไม่มีตัวบอกว่าต่ออยู่ ข้อ 6 จึง FAIL (เลขบรรทัดในภาพเป็นของ E17.py)*

- **ใช้จริงที่ไหน:** ตรวจจอตามรายการก่อนส่งมอบให้ลูกค้า
- **ควรเห็น:** รายงาน 13 แถว แต่ละแถวขึ้น PASS, FAIL, N/A หรือ ตรวจตอนรัน
- **ผ่านเมื่อ:** มีภาพผลตรวจ จดได้ 2 ข้อพร้อมเลขบรรทัด และตอบได้ว่าทำไม **ตรวจตอนรัน ไม่ใช่ ผ่าน**
- **ติดขัด:** ผลไม่เปลี่ยนหลังแก้ แปลว่าเลือกไฟล์ดาวน์โหลดเก่า ดูชื่อไฟล์บรรทัดบนสุด

ข้อที่วันนี้เปลี่ยนจากคาบ 6: ข้อ 10–13 ตรวจตอนรัน คาบ 6 เขียนได้แค่ว่า "จะพิสูจน์ด้วยอะไร" วันนี้ภารกิจของ Scene เป็นหลักฐานได้จริง

| ข้อ | ตรวจอะไร | วันนี้พิสูจน์ด้วย |
|---|---|---|
| 10 | ต่อได้ และขึ้นในรายการบอร์ดที่ต่ออยู่ | แผงต่อบอร์ดขึ้นชื่อบอร์ดพร้อม Connected (กิจกรรม 1) |
| 11 | ค่าที่ผูกไว้ทุกค่าเปลี่ยนบนจอเมื่อ Scene เปลี่ยน | ตาราง 3 แถวของกิจกรรม 2 หรือจอเปลี่ยนตอนเล่นเหตุ |
| 12 | ทุกคำสั่งที่ส่งได้รับการตอบรับจาก Scene | แถวคำสั่งกับคำตอบในแผงข้อความ MQTT |
| 13 | เมื่อเกิดเหตุขัดข้องตามที่ระบบกำหนด สัญญาณเตือนทำงานตามที่คาดไว้ | การ์ดภารกิจผ่าน และวิดีโอ 10 วินาทีของงานรวม |

### ภาษาสถานะ (LVGL ขั้น 8 ต่อ)
- **หลัก:** สถานะเดียว สี จังหวะไฟ คำ และเสียงต้องตรงกันทุกช่องทาง ค่าปกติเป็นสีเทา สีมีไว้บอกสิ่งผิดปกติ และต้องมีคำหรือรูปทรงกำกับเสมอ (ต่อจากคาบ 9 สไลด์ "LVGL ขั้น 8: ลำดับจอ 3 ระดับ และเตือนด้วยรูปทรงคู่สี") ยิ่งรุนแรงยิ่งเร่ง เตือนถี่เกินไป คนจะเลิกฟัง

  | ระดับ | สี + คำ | จังหวะไฟ | เสียง |
  |---|---|---|---|
  | ปกติ | เทา | ติดนิ่ง | ดัง good ตอนกลับมาปกติ |
  | เฝ้าดู | เหลือง | ติดนิ่ง | เงียบ |
  | เตือน | ส้ม | กะพริบช้า | ดังครั้งเดียวตอนแย่ลง |
  | อันตราย | แดง | กะพริบเร็ว | ดังซ้ำไม่ถี่กว่าทุก 10 วิ กดรับทราบให้เงียบได้ แต่ไฟยังอยู่จนต้นเหตุหาย |

  <img src="../../slides/img/steps/s10/s10-crop-mc-bottom.webp" alt="แถวล่างของจอเครื่องอัดระดับกลาง มีคำกำกับสถานะ" width="720">

  *ทุกสีมีคำกำกับ: ปกติ, PLC จำลอง (hmi-machine-control-scene-mid บน Emulator)*

- **ทำได้ด้วย `ui` ที่เรามี:** `.color()` ข้อความของป้าย และเสียง ส่วน style, flex/grid, `lv_timer` และการเลือกฟอนต์ของ LVGL ตัวเต็ม `ui` ไม่มี ให้ดูเป็นแนวคิดจากแผนภาพในสไลด์
- **ใครวาดจอ:** ลูป Python บนแกน CM33 แค่ฝากคำสั่งลงคิว งานวาดจอบนแกน CM55 แตะ LVGL คนเดียว ส่ง `gateway/status` เสร็จแล้วกลับมา `ui.poll()` ทันที ลูปที่รอเน็ตนานทำให้จอไม่ตอบแตะ
- **ลองเล่น:** หาคำบอกสถานะบนจอตัวอย่างระดับกลาง (อ่านใน Emulator เท่านั้น ตัว mid บน reTerminal ยังไม่ได้ลอง)
  - **ทาย:** คนตาบอดสีดูจอนี้แล้ว จะยังอ่านสถานะออกไหม

**1.** ใน **BENTO IDE** หน้า **Welcome** กดการ์ด **BENTO RPi (reTerminal)**

<img src="../../slides/img/steps/s10/st-rt_card-1.webp" alt="การ์ด BENTO RPi (reTerminal) ในหน้า Welcome เลข 1" width="560">

**2.** ใน **BENTO IDE** หน้า **Welcome** มุมขวาบน กด **×**

<img src="../../slides/img/steps/s10/st-rt_close-2.webp" alt="ปุ่มปิดหน้าต่าง Welcome เลข 2" width="560">

**3.** ใน **BENTO IDE** เปิดลิงก์ [`hmi-machine-control-scene-mid`](https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid)

<img src="../../slides/img/steps/s10/st-ide_title-3.webp" alt="หัวหน้าต่างตัวอย่างที่เปิดจากลิงก์ เลข 3" width="560">

**4.** ใน **BENTO IDE** หน้าต่างตัวอย่าง กด **Open in Python**

<img src="../../slides/img/steps/s10/st-ide_open-4.webp" alt="ปุ่ม Open in Python ของหน้าต่างตัวอย่าง เลข 4" width="560">

**ถ้าขึ้นกล่อง Replace the code in the editor?** กดปุ่มสีม่วง **Open …**

<img src="../../slides/img/steps9/s02/replace-box.webp" alt="กล่องถามว่าจะแทนโค้ดในช่องไหม ปุ่มสีม่วง Open" width="420">

**5.** ใน **BENTO IDE** แถบบน กด **Run on Emulator** <!-- emu-ok: c ภารกิจและการทดลองของคาบรันบน Emulator -->

<img src="../../slides/img/steps/s10/st-ide_run-5.webp" alt="ปุ่มรันบน Emulator บนแถบของ BENTO IDE เลข 5" width="560">

**6.** ใน **Emulator** มุมบนของจอ จดคำบอกสถานะกับสี

<img src="../../slides/img/steps/s10/st-mc_words-6.webp" alt="คำบอกสถานะมุมบนของจอเครื่องอัด เลข 6" width="560">

**7.** ใน **Emulator** การ์ดน้ำมันและการ์ด PLC จดคำกับสี

<img src="../../slides/img/steps/s10/st-mc_colors-7.webp" alt="การ์ดค่ากับคำสถานะและสี เลข 7" width="560">

**8.** ใน **Emulator** ปุ่มแถวล่าง วงคำที่สีขัดกับหลัก "ปกติเป็นสีเทา"

<img src="../../slides/img/steps/s10/st-mc_buttons-8.webp" alt="ปุ่มแถวล่างของจอเครื่องอัด เลข 8" width="560">

*ภาพจาก BENTO IDE, BENTO Emulator · หน้าต่างตัวอย่างในภาพเป็นของสายผู้สูงอายุ ของเราขึ้นชื่อสายเรา · จอในภาพเป็นสถานะปกติ*

- **ควรเห็น:** ทุกสถานะมีคำกำกับ เช่น **ปกติ** สีเขียว **SIM** ตามด้วยข้อความสีเหลือง **PLC จำลอง** สีเหลือง เก็บคำที่สีขัดหลักไว้ใช้ในกิจกรรม 4

<img src="../../slides/img/ex/hmi-machine-control-scene-mid.webp" alt="จอเครื่องอัด PR-1 มีคำบอกสถานะ ปกติ กำลังอัด PLC จำลอง และปุ่มเตือน" width="640">

*จอที่ใช้หาคำบอกสถานะ ยังไม่ต่อ Scene*

### จอแย่ vs จอดี
- **ก่อน:** [`hmi-machine-control-scene-basic`](https://ide.bentoedge.com/?example=hmi-machine-control-scene-basic) ชุดพื้นฐาน จอเครื่องอัดที่ต่อ Scene ได้
- **หลัง:** [`hmi-machine-control-scene-mid`](https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid) ชุดกลาง ข้อมูลชุดเดียวกัน มีคำกำกับทุกสถานะ และมีภารกิจระดับกลาง `curtain_stop` ให้ Scene ตัดสิน (ตัว mid อ่านใน Emulator เท่านั้น ตัว basic ค้นไม่เจอบน Eva Kit ให้เปิดด้วยลิงก์)

  <img src="../../slides/img/steps/s10/s10-pvg-poor.webp" alt="จอเครื่องอัดชุดพื้นฐาน มีกรอบ A รอบทั้งจอ" width="520">

  *ก่อน (basic): กรอบ A คือทั้งจอ วงจุดที่คนหน้าเครื่องอ่านยากเอง*

  <img src="../../slides/img/steps/s10/s10-pvg-good.webp" alt="จอเครื่องอัดชุดกลาง มีกรอบ A รอบทั้งจอ" width="520">

  *หลัง (mid): ข้อมูลชุดเดียวกัน มีคำกำกับทุกสถานะ*

- **คุยกับเพื่อน 1 นาที:** อันไหนที่โรงงาน/SME ยอมจ่าย เพราะอะไร สายอื่นเทียบตัว basic กับตัว mid ของสายตัวเอง เช่น `hmi-pos-scene-basic` กับ `hmi-pos-scene-mid`
- **ลองคิดต่อ (ข้อสันนิษฐาน ไม่ใช่ข้อเท็จจริง):** ขายเป็นแพ็กเกจระดับได้ ลูกค้าเริ่มจากชุดพื้นฐานแล้วอัปเกรด. เห็นด้วยไหม เพราะอะไร
### กิจกรรม 4 ปรับจอให้คนหน้างาน: HMI Studio
- **เป้า:** เปลี่ยนจอ 1 อย่างจากประโยคปัญหาใน Design Thinking คาบ 9 (คนหน้างานต้องรู้อะไร ภายในเวลาเท่าไร) ด้วยภาษาสถานะ เช่น ค่าปกติเป็นสีเทา คำเตือนขึ้นบนสุด ตัวเลขใหญ่พอให้อ่านจากอีกฝั่งห้อง ใช้คำของหน้างาน หรือใส่ป้าย "ยังไม่มีข้อมูล / No data yet" ตอนเริ่ม แล้วให้ Scene ตรวจซ้ำ
- **ทาย:** แก้จอใน Studio แล้ว 5 บรรทัดที่วางจาก Scene จะยังอยู่ไหม
- **ทำ:** (ใช้ตัวอย่างจากกิจกรรม 1 หรือตัว basic ของสายตัวเอง ใช้ Studio ไม่คล่อง ทวนที่คาบ 6 สไลด์ "กิจกรรม 3 ขั้น 1: เปิดแถวเดิมใน HMI Studio" และ "บรรทัดเครื่องหมาย: Studio ดูแลตรงไหน ของเราตรงไหน")

**1.** ใน **BENTO IDE** หน้าต่างตัวอย่างของกิจกรรม 1 (เปิดจากลิงก์เดิม) กด **Open in HMI Studio**

<img src="../../slides/img/steps/s10/st-ide_studio-1.webp" alt="ปุ่ม Open in HMI Studio ของหน้าต่างตัวอย่าง เลข 1" width="560">

**2.** ใน **HMI Studio** บนจอ คลิกชิ้นที่จะแก้

<img src="../../slides/img/steps/s10/st-studio2-2.webp" alt="ชิ้นบนจอที่เลือกใน HMI Studio เลข 2" width="560">

**3.** ใน **HMI Studio** แผงขวา แก้ 1 อย่าง

<img src="../../slides/img/steps/s10/st-studio3-3.webp" alt="แผงแก้ค่าด้านขวา เลข 3" width="560">

**4.** ใน **HMI Studio** แถบบน กด **Emulator** ทดสอบกับเหตุเดิม

<img src="../../slides/img/steps/s10/st-studio4-4.webp" alt="ปุ่ม Emulator บนแถบของ Studio เลข 4" width="560">

**5.** ใน **HMI Studio** กดปิด กลับมาที่ช่องโค้ด

<img src="../../slides/img/steps/s10/st-studio_close-5.webp" alt="ปุ่มปิด HMI Studio เลข 5" width="560">

**6.** ใน **BENTO IDE** แถบเครื่องมือ กดไอคอน **Download .py**

<img src="../../slides/img/steps/s10/st-dl_py-6.webp" alt="ไอคอน Download .py บนแถบเครื่องมือ เลข 6" width="560">

**7.** ใน **BENTO Scene** ท้ายรายงาน กด **ตรวจอีกไฟล์**

<img src="../../slides/img/steps/s10/st-rep_again-7.webp" alt="ปุ่ม ตรวจอีกไฟล์ เลข 7" width="560">

**8.** ใน **BENTO Scene** เลือกไฟล์ใหม่ เทียบผลกับครั้งแรก

<img src="../../slides/img/steps/s10/st-rep_head-8.webp" alt="หัวรายงานตรวจ บอกชื่อไฟล์ที่เลือก เลข 8" width="560">

**9.** ใน **BENTO IDE** แถบเครื่องมือ กด **Save Project** เก็บ `.zip` ไว้คาบ 11

<img src="../../slides/img/steps/s10/st-rt_zip-9.webp" alt="ไอคอน Save Project บนแถบเครื่องมือ เลข 9" width="560">

**10.** ใน **BENTO IDE** แถบเครื่องมือ กด **Program to Device**

<img src="../../slides/img/steps/s10/st-rt_ptd-10.webp" alt="ปุ่ม Program to Device เลข 10" width="560">

**11.** ใน **BENTO IDE** อ่าน PIN ใช้ครั้งเดียวบนการ์ด ไปพิมพ์บน reTerminal (**Settings** › **BENTO IDE**)

<img src="../../slides/img/steps/s10/st-rt_pin-11.webp" alt="การ์ด Program your BENTO RPi ที่มี PIN ถูกปิดไว้ เลข 11" width="560">

**12.** ที่จอ **reTerminal** หน้า **Settings** แตะ **BENTO IDE**

<img src="../../slides/img/steps/s10/st-rt_tab-12.webp" alt="แท็บ BENTO IDE ในหน้า Settings ของ reTerminal เลข 12" width="560">

**13.** ที่จอ **reTerminal** แตะตัวเลข ใส่ PIN จากการ์ดในช่อง **PIN from BENTO IDE**

<img src="../../slides/img/steps/s10/st-rt_type-13.webp" alt="ช่อง PIN from BENTO IDE และแป้นตัวเลข เลข 13" width="560">

**14.** ที่จอ **reTerminal** กล่อง **Enter your BENTO PIN** ใส่ PIN เจ้าของบอร์ด (โค้ชบอก ห้ามจดหรือถ่าย)

<img src="../../slides/img/steps/s10/st-rt_bpin-14.webp" alt="กล่อง Enter your BENTO PIN เลข 14" width="560">

**15.** ที่จอ **reTerminal** แตะ **OK**

<img src="../../slides/img/steps/s10/st-rt_ok-15.webp" alt="ปุ่ม OK ของกล่อง PIN เลข 15" width="560">

**16.** ใน **BENTO IDE** การ์ด **Is this your board?** เป็นเครื่องเรา กด **Yes**

<img src="../../slides/img/steps/s10/st-rt_yes-16.webp" alt="การ์ด Is this your board ปุ่ม Yes เลข 16" width="560">

**17.** ใน **BENTO IDE** กล่อง **Upload Successful** กด **OK**

<img src="../../slides/img/steps/s10/st-upok-17.webp" alt="ปุ่ม OK ของ Upload Successful เลข 17" width="560">

*ภาพจาก BENTO IDE, HMI Studio, BENTO Scene, จอ reTerminal · หน้าต่างตัวอย่างในภาพเป็นของสายผู้สูงอายุ ของเราขึ้นชื่อสายเรา · จอในภาพเป็นของตัวอย่างอื่น · ไม่มีภาพหน้าต่างเลือกไฟล์ ภาพแสดงหัวรายงานที่ได้ (ของ E17.py) · PIN ถูกปิดไว้ · ชื่อเครื่องถูกปิดไว้*

<img src="../../slides/img/steps/s10/s10-crop-mc-bignum.webp" alt="ส่วนบนของจอเครื่องอัด ตัวเลขแรงดันขนาดใหญ่" width="720">

*ตัวอย่างตัวเลขใหญ่ที่อ่านจากไกลได้ (Emulator)*

- **ใช้จริงที่ไหน:** ขยายตัวเลขสำคัญให้คนหน้างานอ่านได้จากอีกฝั่งห้อง
- **ลงบอร์ด reTerminal:** ข้อ 10–17 (จับคู่แล้วข้ามข้อ 11–16) แล้วทดสอบกับเหตุขัดข้องเดิม บอร์ดมีปัญหา: กด **Run on Emulator** ใช้ผลบน Emulator
- **ผ่านเมื่อ:** มีภาพจอก่อนและหลังแก้ ผลตรวจครั้งที่สองไม่มีข้อไหนแย่ลง และบอกได้ 1 ประโยคว่าแก้เพื่อใคร
- **ติดขัด:** 5 บรรทัดหาย แปลว่าเลือก "แทนที่ด้วย … (เก็บโค้ดเดิมไว้ในประวัติ)" ไป ให้วาง 5 บรรทัดจาก Scene ใหม่ ตัวอย่างไม่มีปุ่ม Open in HMI Studio ให้ใช้ตัว basic ของสายตัวเอง หรือแก้ข้อความในโค้ดตรง ๆ

### กิจกรรมทางเลือก (แทนกิจกรรม 4): สร้างหน้างานของทีมเอง
- **เป้า:** ทีมมีโปรเจกต์ Scene ที่ใกล้หน้างานจริง และในนั้นมีชิ้นของฉัน 1 ชิ้นที่มีอุปกรณ์ผูกอยู่
- **ทำ:** เรียนด้วยกันทั้งทีมได้ แต่ชิ้นที่วางและบอร์ดที่ต่อต้องเป็นงานของแต่ละคน เริ่มจากสำเนาของระบบตามตารางนี้ (ลองเล่น [สองสำเนาจากต้นแบบเดียว](#two-copies) ก่อนได้)

| หน้างานจริงแบบนี้ | เริ่มจากสำเนาของ | ชิ้นที่ค้นเจอในโหมดสร้าง | ตัวอย่างที่ใช้ |
|---|---|---|---|
| บ่อเลี้ยงปลาที่มีเครื่องตีน้ำและเครื่องให้อาหาร | ฟาร์มผัก (มี บ่อน้ำ PD-1 อยู่แล้ว) | เครื่องตีน้ำบ่อปลา, เครื่องให้อาหารปลาอัตโนมัติ และทุ่นวัดคุณภาพน้ำ (ออกซิเจนในน้ำ) | [`hmi-farm-scene-mid`](https://ide.bentoedge.com/?example=hmi-farm-scene-mid) (อ่านใน Emulator เท่านั้น) |
| ร้านแพ็กของขาย มีออเดอร์และการส่งต่อกะ | ศูนย์กระจายสินค้าห้องเย็น | โรงคัดบรรจุ, สายพานลำเลียง และเครื่องอ่านบาร์โค้ด | [`hmi-logistics-scene-mid`](https://ide.bentoedge.com/?example=hmi-logistics-scene-mid) |
| ติดตามแม่พิมพ์ข้ามสถานีในโรงงาน | ส่วนเครื่องจักรโรงงาน | เครื่องฉีดพลาสติก และเครื่องอ่าน RFID (สถานีละ 1 ตัว) | [`hmi-machine-control-scene-mid`](https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid) (อ่านใน Emulator เท่านั้น) |

**1.** ใน **BENTO Scene** (ทั้งทีมทำ 1 ไฟล์) แถบบน กด **ไฟล์**

<img src="../../slides/img/steps/s10/st-file_btn-1.webp" alt="ปุ่ม ไฟล์ บนแถบบน เลข 1" width="560">

**2.** ใน **BENTO Scene** เมนู กด **โปรเจกต์ Scene ใหม่…**

<img src="../../slides/img/steps/s10/st-file_new-2.webp" alt="เมนู โปรเจกต์ Scene ใหม่ เลข 2" width="560">

**3.** ใน **BENTO Scene** ข้อ 1 เลือก **เริ่มจากระบบที่มีอยู่** ไม่ใช่ฉากเปล่า

<img src="../../slides/img/steps/s10/st-np_copy-3.webp" alt="ตัวเลือก เริ่มจากระบบที่มีอยู่ เลข 3" width="560">

**4.** ใน **BENTO Scene** เลือกระบบต้นแบบตามตาราง

<img src="../../slides/img/steps/s10/st-np_pick-4.webp" alt="ช่องเลือกระบบต้นแบบ เลข 4" width="560">

**5.** ใน **BENTO Scene** ช่องชื่อไทย พิมพ์ชื่อหน้างานของทีม

<img src="../../slides/img/steps/s10/st-np_th-5.webp" alt="ช่องชื่อภาษาไทย เลข 5" width="560">

**6.** ใน **BENTO Scene** ช่องชื่ออังกฤษ พิมพ์ชื่อเดียวกันเป็นอังกฤษ

<img src="../../slides/img/steps/s10/st-np_en-6.webp" alt="ช่องชื่อภาษาอังกฤษ เลข 6" width="560">

**7.** ใน **BENTO Scene** กด **สร้าง**

<img src="../../slides/img/steps/s10/st-np_create-7.webp" alt="ปุ่ม สร้าง เลข 7" width="560">

**8.** ใน **BENTO Scene** แถบบน กด **สร้าง** (หรือปุ่ม B)

<img src="../../slides/img/steps/s10/st-bm_enter-8.webp" alt="ปุ่ม สร้าง บนแถบบน เลข 8" width="560">

**9.** ใน **BENTO Scene** วางชิ้นที่ทั้งทีมเห็นว่าต้องมี

<img src="../../slides/img/steps/s10/st-bm_place-9.webp" alt="ชิ้นที่กำลังวางในโหมดสร้าง เลข 9" width="560">

**10.** ใน **BENTO Scene** กด B ออกจากโหมดสร้าง

<img src="../../slides/img/steps/s10/st-bm_exit-10.webp" alt="แถบโหมดสร้าง ปุ่มออก เลข 10" width="560">

**11.** ใน **BENTO Scene** เมนู **ไฟล์** บันทึก (Ctrl+S (Mac ⌘S))

<img src="../../slides/img/steps/s10/st-file_save-11.webp" alt="เมนู บันทึก เลข 11" width="560">

**12.** ใน **BENTO Scene** (เครื่องของฉัน) เมนู **ไฟล์** เลือก **เปิด…** ไฟล์ของทีม

<img src="../../slides/img/steps/s10/st-file_open-12.webp" alt="เมนู เปิด เลข 12" width="560">

**13.** ใน **BENTO Scene** แถบบน กด **สร้าง** (หรือปุ่ม B)

<img src="../../slides/img/steps/s10/st-bm_enter-13.webp" alt="ปุ่ม สร้าง บนแถบบน เลข 13" width="560">

**14.** ใน **BENTO Scene** วาง 1 ชิ้นของจุดที่ฉันดูแล

<img src="../../slides/img/steps/s10/st-bm_place-14.webp" alt="ชิ้นที่กำลังวางในโหมดสร้าง เลข 14" width="560">

**15.** ใน **BENTO Scene** กด Enter ตั้งชื่อชิ้นเป็นคำของหน้างาน

<img src="../../slides/img/steps/s10/st-bm_name-15.webp" alt="ช่องชื่อชิ้นที่ตั้งแล้ว เลข 15" width="560">

**16.** ใน **BENTO Scene** คลิกชิ้นนั้นให้เลือกไว้ชิ้นเดียว

<img src="../../slides/img/steps/s10/st-bm_select-16.webp" alt="ชิ้นที่เลือกไว้ชิ้นเดียว เลข 16" width="560">

**17.** ใน **BENTO Scene** แผง **เพิ่มอุปกรณ์** มุมขวาล่าง ติ๊ก 1 ตัว

<img src="../../slides/img/steps/s10/st-bm_tick-17.webp" alt="ช่องติ๊กอุปกรณ์ เลข 17" width="560">

**18.** ใน **BENTO Scene** กด **เพิ่มที่เลือก**

<img src="../../slides/img/steps/s10/st-bm_add-18.webp" alt="ปุ่ม เพิ่มที่เลือก เลข 18" width="560">

**19.** ใน **BENTO Scene** กด B ออกจากโหมดสร้าง

<img src="../../slides/img/steps/s10/st-bm_exit-19.webp" alt="แถบโหมดสร้าง ปุ่มออก เลข 19" width="560">

**20.** ใน **BENTO Scene** กด Ctrl+S (Mac ⌘S)

<img src="../../slides/img/steps/s10/st-bm_save-20.webp" alt="ปุ่มบันทึกในโหมดสร้าง เลข 20" width="560">

**21.** ใน **BENTO Scene** แผง **ต่อบอร์ด** คัดลอก 5 บรรทัดของสำเนา (คำนำหน้าเปลี่ยนแล้ว)

<img src="../../slides/img/steps/s10/st-sc_copy-21.webp" alt="ไอคอนคัดลอกของกล่อง 5 บรรทัด เลข 21" width="560">

**22.** ใน **BENTO IDE** เปิดลิงก์ตัวอย่างในตาราง

<img src="../../slides/img/steps/s10/st-ide_title-22.webp" alt="หัวหน้าต่างตัวอย่างที่เปิดจากลิงก์ เลข 22" width="560">

**23.** ใน **BENTO IDE** หน้าต่างตัวอย่าง กด **Open in Python**

<img src="../../slides/img/steps/s10/st-ide_open-23.webp" alt="ปุ่ม Open in Python ของหน้าต่างตัวอย่าง เลข 23" width="560">

**ถ้าขึ้นกล่อง Replace the code in the editor?** กดปุ่มสีม่วง **Open …**

<img src="../../slides/img/steps9/s02/replace-box.webp" alt="กล่องถามว่าจะแทนโค้ดในช่องไหม ปุ่มสีม่วง Open" width="420">

**24.** ใน **BENTO IDE** ช่องโค้ด ลากเลือกบรรทัด 1–6 ตั้งแต่ `SCENE_IP = ""` ถึง `PREFIX = "…"`

<img src="../../slides/img/steps/s10/st-ide_sel-24.webp" alt="บรรทัด 1 ถึง 6 ที่เลือกในช่องโค้ด เลข 24" width="560">

**25.** ใน **BENTO IDE** วาง 5 บรรทัดจากแผง **ต่อบอร์ด** (คัดลอกในข้อ 21) ทับบรรทัด 1–6 ตรวจ: บรรทัด 1 ขึ้นต้น `BROKER =` มี `PREFIX` บรรทัดเดียว

<img src="../../slides/img/steps/s10/st-ide_paste-25.webp" alt="5 บรรทัดที่วางแล้ว บรรทัดแรกเป็น BROKER เลข 25" width="560">

**26.** ใน **BENTO Scene** บอร์ดจริง: จับคู่ตามหน้า **ต่อบอร์ดจริงเข้า Scene** ติ๊กหัวข้อของสำเนา (เส้นทางนี้ยังไม่ได้ลองกับสำเนา)

<img src="../../slides/img/steps/s10/st-pair_topic-26.webp" alt="กรอบติ๊กหัวข้อในหน้าต่างจับคู่บอร์ด เลข 26" width="560">

*ภาพจาก BENTO Scene, BENTO IDE · ภาพจากหน้าต่างสร้างโปรเจกต์ ตัวเลือกที่ติ๊กในภาพอาจต่างจากของเรา · ระบบที่เลือกในภาพเป็นตัวอย่าง · ชื่อในภาพเป็นตัวอย่าง · ชิ้นในภาพเป็นตัวอย่าง · หน้าต่างตัวอย่างในภาพเป็นของสายผู้สูงอายุ ของเราขึ้นชื่อสายเรา · หัวข้อในภาพเป็นของระบบ บอร์ดจริงในซีน*

<a id="two-copies"></a>

#### ลองเล่น: สองสำเนาจากต้นแบบเดียว

- **ทาย:** สร้างสำเนาจากต้นแบบเดียวกันสองครั้ง คำนำหน้าหัวข้อจะเหมือนกันไหม

**1.** ใน **BENTO Scene** แถบบน กด **ไฟล์**

<img src="../../slides/img/steps/s10/st-file_btn-1.webp" alt="ปุ่ม ไฟล์ บนแถบบน เลข 1" width="560">

**2.** ใน **BENTO Scene** เมนู กด **โปรเจกต์ Scene ใหม่…**

<img src="../../slides/img/steps/s10/st-file_new-2.webp" alt="เมนู โปรเจกต์ Scene ใหม่ เลข 2" width="560">

**3.** ใน **BENTO Scene** ข้อ 1 เลือก **เริ่มจากระบบที่มีอยู่**

<img src="../../slides/img/steps/s10/st-np_copy-3.webp" alt="ตัวเลือก เริ่มจากระบบที่มีอยู่ เลข 3" width="560">

**4.** ใน **BENTO Scene** เลือกระบบ **ถังน้ำเล็ก**

<img src="../../slides/img/steps/s10/st-np_pick-4.webp" alt="ช่องเลือกระบบต้นแบบ เลข 4" width="560">

**5.** ใน **BENTO Scene** ช่องชื่อไทย พิมพ์ `ถังน้ำของฉัน`

<img src="../../slides/img/steps/s10/st-np_th-5.webp" alt="ช่องชื่อภาษาไทย เลข 5" width="560">

**6.** ใน **BENTO Scene** ช่องชื่ออังกฤษ พิมพ์ `My Tank`

<img src="../../slides/img/steps/s10/st-np_en-6.webp" alt="ช่องชื่อภาษาอังกฤษ เลข 6" width="560">

**7.** ใน **BENTO Scene** กด **สร้าง**

<img src="../../slides/img/steps/s10/st-np_create-7.webp" alt="ปุ่ม สร้าง เลข 7" width="560">

**8.** ใน **BENTO Scene** แผง **ต่อบอร์ด** จด **คำนำหน้าหัวข้อ** (ภาพเป็นของระบบอื่นจึงเห็น `tiny/` ของเราขึ้นต้น `myta`)

<img src="../../slides/img/steps/s10/st-sc_prefix-8.webp" alt="ช่อง คำนำหน้าหัวข้อ ในแผงต่อบอร์ด เลข 8" width="560">

**9.** ใน **BENTO Scene** กด **ไฟล์** อีกครั้ง แล้วทำข้อ 2–7 ซ้ำด้วยค่าเดิม

<img src="../../slides/img/steps/s10/st-file_btn-9.webp" alt="ปุ่ม ไฟล์ บนแถบบน เลข 9" width="560">

**10.** ใน **BENTO Scene** จดคำนำหน้าของสำเนาที่สอง (ภาพช่องเดียวกัน ค่าของเราขึ้นต้น `myta` และ 4 ตัวท้ายต่างจากข้อ 8)

<img src="../../slides/img/steps/s10/st-sc_prefix-10.webp" alt="ช่อง คำนำหน้าหัวข้อ ในแผงต่อบอร์ด เลข 10" width="560">

*ภาพจาก BENTO Scene · ภาพจากหน้าต่างสร้างโปรเจกต์ ตัวเลือกที่ติ๊กในภาพอาจต่างจากของเรา · ระบบที่เลือกในภาพเป็นตัวอย่าง · ชื่อในภาพเป็นตัวอย่าง*

- **ควรเห็น:** คำนำหน้าขึ้นต้น `myta` ทั้งคู่ แต่ 4 ตัวท้ายไม่เหมือนกัน และมีไฟล์ `my-tank.bentoscene` กับ `my-tank-2.bentoscene`

- **ควรเห็น:** แถบบนของ Scene เป็นชื่อหน้างานของทีม ชิ้นของฉันอยู่ในภาพ
- **บอร์ดมีปัญหา:** ใช้ Emulator ได้ครบทุกขั้น
- **ผ่านเมื่อ:** กล่องระบบที่แถบบนเป็นชื่อหน้างานของทีม ชิ้นของฉันอยู่ในภาพ และหัวข้อ **อุปกรณ์และเซนเซอร์ที่ผูก** ของชิ้นนั้นมีแถวใหม่ reTerminal ขึ้นในรายการบอร์ดของโปรเจกต์นี้ และบอกได้ 1 ประโยคว่าคนหน้างานต้องรู้อะไรจากจุดนั้น
- **ติดขัด:** หาชิ้นไม่เจอ แปลว่าช่องกรองยังเลือกอุตสาหกรรมของระบบต้นแบบอยู่ เปลี่ยนเป็น **ทุกอุตสาหกรรม** หรือพิมพ์ชื่ออังกฤษ เช่น aerator, barcode, rfid

### งานรวม (ระดับ 5): จอของฉันผ่านกรรมการทั้งสองคน
- **เป้า:** จอที่ปรับในกิจกรรม 4 ยังผ่านภารกิจจากกิจกรรม 1 และผลตรวจ 13 ข้อไม่แย่ลง
- **ทำ:** ทำกิจกรรมทางเลือกมา ให้ทำบนหน้างานของทีม ใช้จอจากกิจกรรม 1 แทนจอจากกิจกรรม 4 ภารกิจเดิมติดมากับสำเนาแล้ว ผลตรวจ 13 ข้อครั้งแรกคือของกิจกรรม 3 ครั้งที่สองตรวจบนหน้างานของทีม

**1.** ใน **BENTO IDE** (จอที่ปรับแล้ว) กด **Program to Device** ลง reTerminal

<img src="../../slides/img/steps/s10/st-rt_ptd-1.webp" alt="ปุ่ม Program to Device เลข 1" width="560">

**2.** ใน **BENTO IDE** อ่าน PIN ใช้ครั้งเดียวบนการ์ด ไปพิมพ์บน reTerminal (**Settings** › **BENTO IDE**)

<img src="../../slides/img/steps/s10/st-rt_pin-2.webp" alt="การ์ด Program your BENTO RPi ที่มี PIN ถูกปิดไว้ เลข 2" width="560">

**3.** ที่จอ **reTerminal** หน้า **Settings** แตะ **BENTO IDE**

<img src="../../slides/img/steps/s10/st-rt_tab-3.webp" alt="แท็บ BENTO IDE ในหน้า Settings ของ reTerminal เลข 3" width="560">

**4.** ที่จอ **reTerminal** แตะตัวเลข ใส่ PIN จากการ์ดในช่อง **PIN from BENTO IDE**

<img src="../../slides/img/steps/s10/st-rt_type-4.webp" alt="ช่อง PIN from BENTO IDE และแป้นตัวเลข เลข 4" width="560">

**5.** ที่จอ **reTerminal** กล่อง **Enter your BENTO PIN** ใส่ PIN เจ้าของบอร์ด (โค้ชบอก ห้ามจดหรือถ่าย)

<img src="../../slides/img/steps/s10/st-rt_bpin-5.webp" alt="กล่อง Enter your BENTO PIN เลข 5" width="560">

**6.** ที่จอ **reTerminal** แตะ **OK**

<img src="../../slides/img/steps/s10/st-rt_ok-6.webp" alt="ปุ่ม OK ของกล่อง PIN เลข 6" width="560">

**7.** ใน **BENTO IDE** การ์ด **Is this your board?** เป็นเครื่องเรา กด **Yes**

<img src="../../slides/img/steps/s10/st-rt_yes-7.webp" alt="การ์ด Is this your board ปุ่ม Yes เลข 7" width="560">

**8.** ใน **BENTO IDE** กล่อง **Upload Successful** กด **OK**

<img src="../../slides/img/steps/s10/st-upok-8.webp" alt="ปุ่ม OK ของ Upload Successful เลข 8" width="560">

**9.** ใน **BENTO IDE** แถบบน กด **Run on Emulator** <!-- emu-ok: c ภารกิจและการทดลองของคาบรันบน Emulator -->

<img src="../../slides/img/steps/s10/st-ide_run-9.webp" alt="ปุ่มรันบน Emulator บนแถบของ BENTO IDE เลข 9" width="560">

**10.** ใน **Emulator** แตะ **ส่งสถานะ** 1 ครั้ง (ถ้ามีปุ่ม)

<img src="../../slides/img/steps/s10/st-emu_send-10.webp" alt="ปุ่ม ส่งสถานะ บนจอตัวอย่าง เลข 10" width="560">

**11.** ใน **BENTO Scene** แท็บภารกิจ ถ้าขึ้น **ใช้ ×N** กดปุ่มนั้น

<img src="../../slides/img/steps/s10/st-ms_speed-11.webp" alt="ปุ่ม ใช้ ×N เลข 11" width="560">

**12.** ใน **BENTO Scene** ภารกิจเดิม กด **เริ่ม**

<img src="../../slides/img/steps/s10/st-ms_start-12.webp" alt="ปุ่ม เริ่ม ของภารกิจ เลข 12" width="560">

**13.** ที่จอตัวอย่าง ถ่ายวิดีโอ 10 วินาทีตอนคำสถานะเปลี่ยนเป็นเตือน

<img src="../../slides/img/steps/s10/st-mc_words-13.webp" alt="คำบอกสถานะมุมบนของจอเครื่องอัด เลข 13" width="560">

**14.** ใน **BENTO Scene** รายงานข้อ 10–13 เขียนว่าแต่ละข้อพิสูจน์ด้วยอะไร

<img src="../../slides/img/steps/s10/st-rep_runtime-14.webp" alt="แถวข้อ 10 ถึง 13 ตรวจตอนรัน เลข 14" width="560">

*ภาพจาก BENTO IDE, จอ reTerminal, BENTO Emulator, BENTO Scene · PIN ถูกปิดไว้ · ชื่อเครื่องถูกปิดไว้ · จอในภาพเป็นของ hmi-pos-scene-basic · ภารกิจในภาพเป็นของระบบอื่น ปุ่มอยู่ที่เดียวกัน · จอในภาพเป็นสถานะปกติ · รายงานในภาพเป็นของ E17.py*

จับคู่แล้วในคาบนี้ ข้ามข้อ 2–7 ป้าย **LIVE** ขึ้นเมื่อบอร์ดต่อ Scene แล้ว บอร์ดมีปัญหา: ข้ามข้อ 1–8 ตรวจ 13 ข้อทั้งสองครั้งบน Scene รุ่นเดียวกัน

<img src="../../slides/img/guide/mission_tab_pass.webp" alt="หน้าต่าง Scene แท็บภารกิจขึ้นผ่านครบทุกข้อ" width="720">

*หลักฐานที่ 1: แท็บภารกิจ (มุมขวาล่าง) ขึ้นผ่าน*

<img src="../../slides/img/guide/hmi_check_fixed.webp" alt="รายงานตรวจ BENTO App ข้อ 1 ถึง 9 ผลจากโค้ด ข้อ 10 ถึง 13 ตรวจตอนรัน" width="480">

*หลักฐานที่ 2: รายงาน 13 ข้อ ข้อ 10–13 ต้องพิสูจน์ตอนรัน*

**ทายก่อน:** ตัวอย่างดิบไม่ผ่านข้อ 1 จนกว่าจะวาง 5 บรรทัด ข้อ 7 (`username=` กับ `password=` แบบระบุชื่อ) ไม่ผ่านทั้งก่อนและหลังวางในตัวอย่าง Scene ทุกสาย ข้อ 2 (topic ต่อด้วยตัวแปร) ก็เช่นกันในหลายตัวอย่าง รวมทั้ง `hmi-pos-scene-basic` บางสายไม่ผ่านข้ออื่นด้วย จดผลของตัวอย่างก่อนแก้ไว้เทียบ ข้อที่ไม่ผ่านตั้งแต่ก่อนแก้ไม่ใช่เราทำพัง

<img src="../../slides/img/steps/s10/s10-crop-dots-check12.webp" alt="รายงานตรวจ ตัว A ที่ข้อ 1 FAIL ตัว B ที่ข้อ 2 FAIL" width="640">

*A ไม่มีบรรทัด `PLC_HOST` ข้อ 1 ไม่ผ่านจนกว่าจะวาง 5 บรรทัด B หัวข้อที่ต่อสตริง ตัวตรวจอ่านไม่ได้ ข้อ 2 ไม่ผ่าน*

- **ควรเห็น:** ภารกิจตัดสินซ้ำกับจอที่ปรับแล้ว และเทียบผลกับก่อนแก้ได้ (บอร์ดมีปัญหา: ใช้ Emulator ได้ครบ)
- **ผ่านเมื่อ:** ผลภารกิจหลังแก้ไม่แย่ลงกว่าก่อนแก้ (ผ่านเหมือนเดิม หรืออธิบายจากค่าตอนตัดสินว่าไม่ผ่านเพราะอะไร) มีผลตรวจ 13 ข้อสองครั้ง ก่อนและหลังแก้ และมีหลักฐานข้อ 10–13 อย่างน้อย 3 ข้อ
- **ติดขัด:** ภารกิจเคยผ่านแต่ตอนนี้ไม่ผ่าน แปลว่าการแก้ไปลบส่วนที่ส่งคำเตือน ให้เทียบโค้ดนอกบรรทัดเครื่องหมายของ Studio

### ด่านของคาบ (โค้ชติ๊ก 3 ข้อ)
- **ด่าน 0** (ต้นงานลงมือ): แผง **ต่อบอร์ด** ของ Scene ขึ้นชื่อบอร์ดของตัวอย่างสายตัวเองพร้อมคำว่า **Connected** (กิจกรรม 1)
- [ ] **ด่าน 1** การ์ดภารกิจขึ้นผลของสายตัวเอง ชี้ชื่อคำเตือนในแถว `gateway/status` ได้ และทำให้ไม่ผ่านด้วยการแก้ 1 ตัวอักษร (กิจกรรม 1)
- [ ] **ด่าน 2** ตาราง 3 แถวของค่า PLC การ์ดกับแผง ÷10 ต่างกันไม่เกิน 0.1 (กิจกรรม 2)
- [ ] **ด่าน 3** ภาพจอก่อน/หลังแก้ ผลตรวจครั้งที่สองไม่มีข้อไหนแย่ลง และภารกิจเดิมตัดสินซ้ำกับจอใหม่ (กิจกรรม 4 และงานรวม)

<img src="../../slides/img/steps/s10/s10-crop-pass-fail.webp" alt="การ์ดภารกิจผ่านคู่กับการ์ดไม่ผ่านของภารกิจเดียวกัน" width="760">

*ด่าน 1 ต้องมีทั้งสองการ์ด: ผ่าน (ซ้าย) และไม่ผ่านหลังแก้ชื่อ (ขวา)*

ติดเกิน 5 นาที อ่านกล่อง "ถ้าไม่เห็นแบบนี้" ท้ายหน้าสไลด์ ถามเพื่อนข้าง ๆ แล้วค่อยเรียกโค้ช ข้อไหนยังไม่ผ่าน โค้ชเขียน "ไปต่อ 1 ข้อ" ให้หนึ่งบรรทัด **แฟ้มหลักฐานของคาบนี้ 3 ชิ้น:** ภาพการ์ดภารกิจ (ผ่านและไม่ผ่าน) ตาราง 3 แถวของค่า PLC และภาพจอก่อน/หลังพร้อมผลตรวจ 13 ข้อสองครั้ง (ปิดชื่อบอร์ดและ IP ด้วยกล่องทึบ)

### ผสมจริง + จำลอง ขั้น B: บอร์ดจริงสั่งอุปกรณ์จำลอง
- **เป้า:** เห็นว่าบอร์ดจริงสั่ง PLC จำลองได้ และ Scene เป็นคนตัดสิน
- **ทำ:** ใช้ภารกิจของกลุ่มจากสนามของฉัน (เช่น `auto_fill` ที่เติมถังผ่าน PLC จำลอง อ่านใน Emulator เท่านั้น ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 โดยตัวอย่างคือ `hmi-farm-scene-mid`) เขียน 3 บรรทัด: ใครสั่ง ใครทำ ใครตัดสิน
- **ผ่านเมื่อ:** ตอบครบ 3 บรรทัด และแนบภาพการ์ดผลของภารกิจ (ผ่านหรือไม่ผ่านก็ได้ พร้อมค่าตอนตัดสิน)

  <img src="../../slides/img/steps/s10/s10-crop-farm-plc.webp" alt="หน้าต่าง Scene ระบบฟาร์มผัก มีแผงรีจิสเตอร์ PLC จำลอง" width="640">

  *PLC จำลองของฟาร์มผัก*

- **อ่านต่อ:** [ผสมจริง + จำลอง](../../tracks/HYBRID_th.md)

<a id="real-board"></a>

### ต่อบอร์ดจริงเข้า Scene (ลองแล้วจริงบน Eva Kit และ reTerminal)

ลองแล้วจริงบน Eva Kit และ reTerminal (ขั้นภาพเป็นของ Eva Kit) ภารกิจยังตัดสินบน Emulator ปุ่ม **จับคู่ BENTO IDE** ช่วยเฉพาะ Emulator ไม่ใช่บอร์ดจริง โน้ตบุ๊กกับบอร์ดอยู่ Wi-Fi เดียวกัน  บทบาท **เกตเวย์** ใช้ไม่ได้ Scene จะตัดการเชื่อมต่อบอร์ด

#### ก่อนเริ่ม: โหลด 2 อย่าง

**1.** ใน **Chrome** กดลิงก์ [**ไฟล์ Scene**](https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/esi-board-live.bentoscene)

<sub>https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/esi-board-live.bentoscene</sub>

<img src="../../slides/img/steps9/s02/rbp-1.webp" alt="เลข 1 ชื่อไฟล์ esi-board-live.bentoscene" width="560">

**2.** ใน **Chrome** หน้า GitHub กดปุ่ม **Download raw file** (ลูกศรลง ขวาสุด)

<img src="../../slides/img/steps9/s02/rbp-2.webp" alt="เลข 2 ใต้ปุ่ม Download raw file" width="560">

**ควรเห็น** ไฟล์ `esi-board-live.bentoscene` (ราว 17 KB) อยู่ใน Downloads

**3.** ใน **Chrome** กดลิงก์ [**โปรแกรม Eva**](https://ide.bentoedge.com/?example=esi-eva-board-to-scene&board=ifx.psoc_edge_e84.eval_epc2) (รอโหลดราว 15 วินาที ถ้ามีหน้าข้อตกลง กดยอมรับก่อน)

<img src="../../slides/img/steps9/s02/rbp-3.webp" alt="เลข 3 หน้าต่างตัวอย่าง Eva Kit" width="560">

#### ก: เปิดระบบ แล้วแชร์ในเครือข่าย

**1.** ใน **BENTO Scene** กด **Ctrl+O** (Mac **⌘O**) หรือเมนู **ไฟล์** › **เปิด…**

<img src="../../slides/img/steps9/s02/rb-open.webp" alt="เลข 1 เมนู เปิด… ใต้ปุ่ม ไฟล์" width="560">

**2.** ใน **BENTO Scene** หน้าต่างเลือกไฟล์ โฟลเดอร์ **Downloads** เลือก `esi-board-live.bentoscene` กด **Open**

<img src="../../slides/img/steps/s10/rb-02.webp" alt="เลข 2 ปุ่ม Open" width="560">

- **ควรเห็น:** ระบบชื่อ บอร์ดจริงในซีน มีชิ้น Eva Kit และ reTerminal

**3.** ใน **BENTO Scene** แผงซ้าย กล่องเหลือง กด **ตั้งค่าความปลอดภัย**

<img src="../../slides/img/steps/s10/rb-03.webp" alt="เลข 3 ลิงก์ ตั้งค่าความปลอดภัย" width="560">

**4.** ใน **BENTO Scene** หน้าตั้งค่า รายการซ้าย กด **เครือข่าย**

<img src="../../slides/img/steps/s10/rb-04.webp" alt="เลข 4 แท็บ เครือข่าย" width="560">

- **ควรเห็น:** หน้า ความปลอดภัย แล้วหน้า เครือข่าย

**5.** ใน **BENTO Scene** หน้าตั้งค่า เลื่อนลง เลือก **ทุกเครื่องในเครือข่าย**

<img src="../../slides/img/steps/s10/rb-05.webp" alt="เลข 5 ตัวเลือก ทุกเครื่องในเครือข่าย" width="560">

**6.** ใน **BENTO Scene** หน้าตั้งค่า กด **บันทึกและเริ่มโบรกเกอร์กับ PLC ใหม่**

<img src="../../slides/img/steps/s10/rb-06.webp" alt="เลข 6 ปุ่มบันทึกและเริ่มใหม่" width="560">

- **ควรเห็น:** ตัวเลือก ทุกเครื่องในเครือข่าย ถูกเลือก แล้วมีกล่องให้ตั้งรหัสลับ

**7.** ใน **BENTO Scene** กล่องกลางจอ ช่อง **รหัสลับ** พิมพ์รหัสลับของเรา (12 ตัวขึ้นไป)

<img src="../../slides/img/steps/s10/rb-07.webp" alt="เลข 7 ช่องรหัสลับ" width="560">

**8.** ใน **BENTO Scene** ช่อง **พิมพ์ซ้ำ** พิมพ์รหัสเดิมอีกครั้ง

<img src="../../slides/img/steps/s10/rb-08.webp" alt="เลข 8 ช่องพิมพ์ซ้ำ" width="560">

**9.** ใน **BENTO Scene** กล่องเดียวกัน กด **ตั้งรหัสลับและล็อกเลย**

<img src="../../slides/img/steps/s10/rb-09.webp" alt="เลข 9 ปุ่ม ตั้งรหัสลับและล็อกเลย" width="560">

- **ควรเห็น:** กล่อง แชร์ในเครือข่ายนี้เลยไหม

> **จากนี้ Emulator ต้องจับคู่ BENTO IDE ก่อน** · BENTO IDE จำการจับคู่ครั้งล่าสุดเท่านั้น เปลี่ยนไปใช้อีกระบบ หรือกลับมาจากระบบอื่นที่จับคู่ไว้ ให้จับคู่ใหม่ (เมื่อ Scene ไม่รับ ดูหัวข้อ "ถ้า Scene ไม่รับ Emulator")

**10.** ใน **BENTO Scene** กล่องกลางจอ กด **แชร์ตอนนี้**

<img src="../../slides/img/steps/s10/rb-10.webp" alt="เลข 10 ปุ่ม แชร์ตอนนี้" width="560">

**11.** ใน **BENTO Scene** หน้าตั้งค่า มุมขวาบน กด **×**

<img src="../../slides/img/steps/s10/rb-11.webp" alt="เลข 11 ปุ่มปิดหน้าตั้งค่า" width="560">

- **ควรเห็น:** แถบบนขึ้น แชร์แล้ว · เฉพาะที่จับคู่

#### ข: จับคู่บอร์ด

**12.** ใน **BENTO Scene** แถบบน กด **แชร์แล้ว · เฉพาะที่จับคู่**

<img src="../../slides/img/steps/s10/rb-12.webp" alt="เลข 12 ป้าย แชร์แล้ว" width="560">

**13.** ใน **BENTO Scene** กล่อง แชร์และจับคู่ กด **จับคู่บอร์ด**

<img src="../../slides/img/steps/s10/rb-13.webp" alt="เลข 13 ปุ่ม จับคู่บอร์ด" width="560">

- **ควรเห็น:** กล่อง จับคู่บอร์ด

**14.** ใน **BENTO Scene** ช่อง **ชื่อบอร์ด** พิมพ์ `bento-eva-board` (ต้องตรงกับ `CLIENT` ในโปรแกรม)

<img src="../../slides/img/steps/s10/rb-14.webp" alt="เลข 14 ช่องชื่อบอร์ด" width="560">

**15.** ใน **BENTO Scene** ช่อง **บทบาท** เลือก **ผู้ควบคุม (สั่งงานได้)**

<img src="../../slides/img/steps/s10/rb-15.webp" alt="เลข 15 ช่องบทบาทเลือกผู้ควบคุม" width="560">

- **ควรเห็น:** ชื่อ bento-eva-board บทบาท ผู้ควบคุม

**16.** ใน **BENTO Scene** กรอบหัวข้อ ติ๊ก `esi/eva1/state`

<img src="../../slides/img/steps/s10/rb-16.webp" alt="เลข 16 ช่องติ๊กหัวข้อของบอร์ด" width="560">

**17.** ใน **BENTO Scene** มุมล่างของกล่อง กด **สร้างรหัส**

<img src="../../slides/img/steps/s10/rb-17.webp" alt="เลข 17 ปุ่ม สร้างรหัส" width="560">

**ถ้าไม่เห็นแบบนี้:** หน้าต่างรหัสปิดก่อนพิมพ์รหัสในข้อ 28 เสร็จ (รุ่น 0.7.4 ปิดเมื่อคลิกนอกหน้าต่าง) ให้ทำข้อ 12–17 ใหม่ (กด จับคู่บอร์ด › สร้างรหัส)

- **ควรเห็น:** รหัสใช้ครั้งเดียว กับเวลานับถอยหลัง 10 นาที ห้ามถ่ายหรือส่งต่อรหัส

#### ค: เปิดโปรแกรมใน BENTO IDE

ค้นใน **Examples** แล้วขึ้น 0 examples แปลว่าเลือกบอร์ดอื่นอยู่ ใช้ลิงก์ในก่อนเริ่มจะเปิดได้เลย

**18.** ใน **BENTO IDE** แท็บจากก่อนเริ่ม ข้อ 3 มุมล่างของกล่องตัวอย่าง กด **Open in Python**

<img src="../../slides/img/steps9/s02/rbi-18.webp" alt="เลข 18 ปุ่ม Open in Python" width="560">

**ถ้าขึ้นกล่อง Replace the code in the editor?** กดปุ่มสีม่วง **Open …**

<img src="../../slides/img/steps9/s02/replace-box.webp" alt="กล่องถามว่าจะแทนโค้ดในช่องไหม ปุ่มสีม่วง Open" width="420">

**19.** ใน **BENTO IDE** แถบบน กด **Welcome**

<img src="../../slides/img/steps9/s02/rbi-19.webp" alt="เลข 19 ปุ่ม Welcome บนแถบบน" width="560">

**20.** ใน **BENTO IDE** หน้าเลือกบอร์ด กดการ์ด **PSoC Edge Eval Kit**

<img src="../../slides/img/steps9/s02/rbi-20.webp" alt="เลข 20 การ์ด PSoC Edge Eval Kit" width="560">

**21.** ใน **BENTO IDE** หน้าเดียวกัน มุมขวาบน กด **×**

<img src="../../slides/img/steps9/s02/rbi-21.webp" alt="เลข 21 ปุ่มปิดหน้าเลือกบอร์ด" width="560">

**22.** ใน **BENTO IDE** ดูมุมล่างซ้าย ต้องเป็น **PSoC Edge Eval Kit**

<img src="../../slides/img/steps9/s02/rbi-22.webp" alt="เลข 22 ชื่อบอร์ดมุมล่างซ้าย" width="560">

**23.** ใน **BENTO IDE** ดูช่องโค้ด บรรทัด 1 ต้องเป็น `SCENE_IP = ""`

<img src="../../slides/img/steps9/s02/rbi-23.webp" alt="เลข 23 บรรทัดแรกของโค้ด" width="560">

#### ง: บอร์ดใส่รหัส

> **เช็กก่อนต่อบอร์ด:** ที่จอบอร์ด หน้า Home › การ์ด **BENTO Playground** ถ้ายังมีโปรแกรมเก่ารันอยู่ ให้ลบก่อน
> - กดปุ่มถังขยะที่แถวบนของหน้า (ถ้าขึ้น **Tap again** ให้กดซ้ำ)
> - ถ้าโปรแกรมเต็มจอ ให้แตะมุมซ้ายบนของจอ › **Delete** › **Tap again**
>
> บอร์ดจะเริ่มใหม่เอง ถ้าข้ามขั้นนี้ TERMINAL จะขึ้น `[MQTT] Connecting to …` เองทั้งที่ยังไม่ได้รันอะไร

**24.** ใน **BENTO IDE** เสียบสาย USB แล้วกด **Connect** มุมขวาบน

<img src="../../slides/img/steps/s10/rb-24.webp" alt="เลข 24 ปุ่ม Connect" width="560">

**25.** ใน **BENTO IDE** หน้าต่างของเบราว์เซอร์ เลือก **KitProg3 CMSIS-DAP**

<img src="../../slides/img/steps/s10/rb-25.webp" alt="เลข 25 รายการ KitProg3" width="560">

- **ควรเห็น:** รายการพอร์ตมี KitProg3 ถูกเลือก

**26.** ใน **BENTO IDE** หน้าต่างเดียวกัน กด **Connect**

<img src="../../slides/img/steps/s10/rb-26.webp" alt="เลข 26 ปุ่ม Connect ในหน้าต่าง" width="560">

**ควรเห็น:** TERMINAL ขึ้น `Connected to PSoC Edge E84` (ยังไม่ขึ้น อย่าเพิ่งทำข้อ 28)

**27.** ใน **BENTO IDE** ช่องใต้ TERMINAL พิมพ์บรรทัดในกล่องโค้ด แล้ว Enter

```python
import mqtt
```

<img src="../../slides/img/steps/s10/rb-27.webp" alt="เลข 27 ช่องพิมพ์คำสั่ง import mqtt" width="560">

- **ควรเห็น:** แถบบนขึ้น Connected และ TERMINAL รับคำสั่ง

**28.** ใน **BENTO IDE** ช่องเดิม พิมพ์บรรทัดในกล่องโค้ด แล้ว Enter

```python
mqtt.pair("รหัสจากข้อ 17", "IP เครื่อง Scene")
```

**รหัสจากข้อ 17** = ตัวอักษรใหญ่ในกล่อง จับคู่บอร์ด ของ Scene (พิมพ์เอง · รุ่น 0.7.5 ขึ้นไปมีปุ่มคัดลอกด้วย) · **IP เครื่อง Scene** = แผง **ต่อบอร์ด** ช่อง **IP เครื่องนี้**

<img src="../../slides/img/steps9/pair/a-code.webp" alt="A รหัส 9 ตัว ปิดทึบ" width="420">

**A** = รหัส 9 ตัวนี้ → ใส่แทน **รหัสจากข้อ 17**

<img src="../../slides/img/steps9/pair/b-ip.webp" alt="B ช่อง IP เครื่องนี้ ปิดทึบ" width="300">

**B** = ใส่แทน **IP เครื่อง Scene**

<img src="../../slides/img/steps/s10/rb-28.webp" alt="เลข 28 ช่องพิมพ์คำสั่ง mqtt.pair ปิดรหัสและ IP" width="560">

รหัสดูจากกล่องรหัสของข้อ 17 ส่วน IP ดูที่แผง **ต่อบอร์ด** ช่อง **IP เครื่องนี้**

- **ควรเห็น:** Scene ขึ้นกล่อง บอร์ดขอเข้าร่วม

**ถ้าเห็นแบบนี้:** ถ้า TERMINAL ขึ้น `[REPL→Emulator] ไม่ได้เชื่อมต่อบอร์ด` หรือ `no attribute 'pair'` = ยังไม่ได้ต่อบอร์ด ทำข้อ 24–26 (Connect → KitProg3) จนเห็น `Connected to PSoC Edge E84` แล้วทำข้อ 27–28 ใหม่ เกิน 10 นาทีแล้ว ให้สร้างรหัสใหม่ใน Scene ก่อน

**29.** ใน **BENTO Scene** กล่อง บอร์ดขอเข้าร่วม ตรวจชื่อ แล้วกด **รับบอร์ดนี้**

<img src="../../slides/img/steps/s10/rb-29.webp" alt="เลข 29 ปุ่ม รับบอร์ดนี้" width="560">

TERMINAL ใน BENTO IDE ขึ้น `[PAIR] paired as 'bento-eva-board'`

<img src="../../slides/img/steps/s10/rb-pair-result.webp" alt="TERMINAL ขึ้น PAIR paired as bento-eva-board ปิด IP และรหัส" width="560">

**30.** ใน **BENTO Scene** กล่องรหัส กด **เสร็จ**

<img src="../../slides/img/steps/s10/rb-30.webp" alt="เลข 30 ปุ่ม เสร็จ" width="560">

- **ควรเห็น:** กล่องปิด บอร์ดอยู่ในรายการบอร์ดของแผง ต่อบอร์ด

#### จ: ใส่ 5 บรรทัด แล้วส่งลงบอร์ด

**31.** ใน **BENTO Scene** แผง **ต่อบอร์ด** กดไอคอนคัดลอกของกล่อง 5 บรรทัด (ไม่เห็นกล่อง ให้กาง **▸ วิธีต่อบอร์ดใหม่**)

<img src="../../slides/img/steps/s10/rb-31.webp" alt="เลข 31 ไอคอนคัดลอก 5 บรรทัด" width="560">

*ภาพใช้พอร์ต 18830 ของเครื่องทดลอง ของคุณมักเป็น 1883 ใช้ค่าจากเครื่องตัวเอง*

**32.** ใน **BENTO IDE** ช่องโค้ด ลากเลือกบรรทัด 1–6 ตั้งแต่ `SCENE_IP = ""` ถึง `PREFIX = "esi/"`

<img src="../../slides/img/steps/s10/rb-32.webp" alt="เลข 32 บรรทัด 1 ถึง 6 ที่เลือก" width="560">

- **ควรเห็น:** บรรทัด 1–6 ถูกเลือกครบ

**33.** ใน **BENTO IDE** วาง 5 บรรทัดที่คัดลอกในข้อ 31 ทับ ตรวจ: บรรทัด 1 ขึ้นต้น `BROKER =` และมี `PREFIX` บรรทัดเดียว

<img src="../../slides/img/steps/s10/rb-33.webp" alt="เลข 33 5 บรรทัดที่วางแล้ว" width="560">

<a id="ptd"></a>

**34.** ใน **BENTO IDE** แถบเครื่องมือ กด **Program to Device**

<img src="../../slides/img/steps/s10/rb-34.webp" alt="เลข 34 ปุ่ม Program to Device" width="560">

- **ควรเห็น:** IDE ถามเรื่อง Replace หรือเริ่มส่งทันที

**35.** ใน **BENTO IDE** กล่อง **Replace … on the board?** กด **Replace** (ขึ้นเมื่อบอร์ดมีโปรแกรมอยู่แล้ว ไม่ขึ้นก็ข้ามไปข้อ 36)

<img src="../../slides/img/steps/s10/rb-35.webp" alt="เลข 35 ปุ่ม Replace" width="560">

**36.** ใน **BENTO IDE** กล่อง **Upload Successful** กด **OK**

<img src="../../slides/img/steps/s10/rb-36.webp" alt="เลข 36 ปุ่ม OK ของ Upload Successful" width="560">

- **ควรเห็น:** กล่องปิด โปรแกรมรันบนบอร์ดแล้ว

**37.** ใน **BENTO Scene** ดูชิ้น **บอร์ด Eva Kit ของคุณ** แล้วเอียงบอร์ดจริง

<img src="../../slides/img/steps/s10/rb-37.webp" alt="เลข 37 ชิ้นบอร์ด Eva Kit ที่ค่าตามบอร์ด" width="560">

- **ควรเห็น:** บอร์ดในรายการมีจุดเขียว ค่าบนชิ้นเปลี่ยนตามบอร์ด (แผงซ้ายอาจยังขึ้น ต่อแล้ว รอค่าแรก ไม่ต้องรอ)

**ถ้าเห็นแบบนี้:** ชิ้นในฉากขึ้นออฟไลน์หลังราว 30 นาที = โปรแกรมหยุดเองตามที่ออกแบบ กดปุ่ม **RESET** บนบอร์ด (หรือ **Program to Device** อีกครั้ง)

**ถ้าไม่เห็นแบบนี้:** Scene ตัดการเชื่อมต่อ (ภาพล่าง) แปลว่าบทบาทหรือหัวข้อผิด จับคู่ใหม่ตั้งแต่ข้อ 13 โปรแกรมอื่น: ชื่อ = `CLIENT` และติ๊กหัวข้อที่โปรแกรมนั้นส่ง

<img src="../../slides/img/steps/s10/rb-90.webp" alt="ข้อความของ Scene ว่าตัดการเชื่อมต่อบอร์ดเพราะส่งนอกสิทธิ์" width="560">

#### ฉ: reTerminal จับคู่ด้วยโปรแกรม 2 บรรทัด (ลองแล้วจริง)

**ห้ามพิมพ์ใน TERMINAL — reTerminal ไม่รันบรรทัดที่พิมพ์ขณะโปรแกรมทำงาน และไม่ขึ้นข้อความเตือน**

**ถ้าเห็นแบบนี้:** โปรแกรมกำลังรัน พิมพ์หลัง `>>>` ได้แต่ไม่เกิดอะไรขึ้น

```text
Restarted MicroPython to run main.py
>>>
```

ก่อนเริ่ม: ทำข้อ 1–17 ใน Scene เหมือน Eva Kit เปลี่ยน 2 อย่าง: ชื่อบอร์ด `bento-rt-board` ติ๊ก `esi/rt1/state` จึงส่งเป็นโปรแกรมแทนการพิมพ์

**ก่อนเริ่ม: โหลดไฟล์ Scene** (โหลดแล้วข้ามได้)

**1.** ใน **Chrome** กดลิงก์ [**ไฟล์ Scene**](https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/esi-board-live.bentoscene)

<sub>https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/esi-board-live.bentoscene</sub>

<img src="../../slides/img/steps9/s02/rbp-1.webp" alt="เลข 1 ชื่อไฟล์ esi-board-live.bentoscene บนหน้า GitHub" width="560">

**2.** ใน **Chrome** หน้า GitHub กดปุ่ม **Download raw file** (ลูกศรลง ขวาสุด)

<img src="../../slides/img/steps9/s02/rbp-2.webp" alt="เลข 2 ใต้ปุ่ม Download raw file" width="560">

**ควรเห็น** ไฟล์ `esi-board-live.bentoscene` (ราว 17 KB) อยู่ใน Downloads

**38.** ใน **BENTO IDE** แถบบน กด **Welcome**

<img src="../../slides/img/steps/s10/st-welcome-38.webp" alt="ปุ่ม Welcome บนแถบบน เลข 38" width="560">

**39.** ใน **BENTO IDE** หน้าเลือกบอร์ด กดการ์ด **BENTO RPi (reTerminal)**

<img src="../../slides/img/steps/s10/st-rt_card-39.webp" alt="การ์ด BENTO RPi (reTerminal) ในหน้า Welcome เลข 39" width="560">

**40.** ใน **BENTO IDE** หน้า **Welcome** มุมขวาบน กด **×**

<img src="../../slides/img/steps/s10/st-rt_close-40.webp" alt="ปุ่มปิดหน้าต่าง Welcome เลข 40" width="560">

**ควรเห็น:** หน้าเลือกบอร์ดปิดแล้ว IDE ขึ้นหน้า **Blocks** (ช่องโค้ดตอนนี้ยังพิมพ์ไม่ได้)

**41.** ใน **BENTO IDE** แถบบน กด **Python**

<img src="../../slides/img/steps/s10/st-rt_python-41.webp" alt="ปุ่ม Python บนแถบบน เลข 41" width="560">

**ควรเห็น** หัวช่องโค้ดขึ้น **MICROPYTHON** และ **Editable**

<img src="../../slides/img/steps/s10/st-rt_pyhdr.webp" alt="หัวช่องโค้ดขึ้น MICROPYTHON และ Editable" width="420">

**42.** ใน **BENTO IDE** คลิกในช่องโค้ด (ไม่ใช่ TERMINAL) ใช้คีย์ Ctrl+A (Mac ⌘A)

<img src="../../slides/img/steps/s10/st-rt_all-42.webp" alt="ช่องโค้ดที่เลือกทั้งหมด เลข 42" width="560">

**43.** ใน **BENTO IDE** ช่องโค้ด พิมพ์ 2 บรรทัดในกล่องโค้ดทับ

```python
import mqtt
print(mqtt.pair("รหัสจากข้อ 17", "IP เครื่อง Scene"))
```

**รหัสจากข้อ 17** = ตัวอักษรใหญ่ในกล่อง จับคู่บอร์ด ของ Scene (พิมพ์เอง) · **IP เครื่อง Scene** = แผง **ต่อบอร์ด** ช่อง **IP เครื่องนี้**

<img src="../../slides/img/steps9/pair/a-code.webp" alt="A รหัส 9 ตัว ปิดทึบ" width="420">

**A** = รหัส 9 ตัวนี้ → ใส่แทน **รหัสจากข้อ 17**

<img src="../../slides/img/steps9/pair/b-ip.webp" alt="B ช่อง IP เครื่องนี้ ปิดทึบ" width="300">

**B** = ใส่แทน **IP เครื่อง Scene**

<img src="../../slides/img/steps/s10/st-rt_two-43.webp" alt="ช่องโค้ดหลังพิมพ์ 2 บรรทัด import mqtt และ print mqtt.pair เลข 43" width="560">

**44.** ใน **BENTO IDE** แถบเครื่องมือ กด **Program to Device**

<img src="../../slides/img/steps/s10/st-rt_ptd-44.webp" alt="ปุ่ม Program to Device เลข 44" width="560">

**45.** ใน **BENTO IDE** กล่อง **Upload Successful** กด **OK** (ครั้งแรก IDE ถาม PIN ก่อน: หน้า "กิจกรรม 1 ขั้น 1 บนเครื่องจริง" ข้อ 11–16)

<img src="../../slides/img/steps/s10/st-upok-45.webp" alt="ปุ่ม OK ของ Upload Successful เลข 45" width="560">

**46.** ใน **BENTO Scene** กล่อง **บอร์ดขอเข้าร่วม** ตรวจชื่อ `bento-rt-board` กด **รับบอร์ดนี้** ภายใน 2 นาทีหลังข้อ 44

<img src="../../slides/img/steps/s10/st-sc_accept-46.webp" alt="ปุ่ม รับบอร์ดนี้ เลข 46" width="560">

**47.** ใน **BENTO Scene** กล่องรหัส กด **เสร็จ**

<img src="../../slides/img/steps/s10/st-sc_done-47.webp" alt="ปุ่ม เสร็จ เลข 47" width="560">

**ควรเห็น:** TERMINAL ขึ้นบรรทัดที่มี `device_id` และ Scene ขึ้น **บอร์ดขอเข้าร่วม** → กด **รับบอร์ดนี้** ภายใน 2 นาที

**48.** ใน **BENTO IDE** แถบเครื่องมือ กด **Examples**

<img src="../../slides/img/steps/s10/st-rt_examples-48.webp" alt="ปุ่ม Examples บนแถบเครื่องมือ เลข 48" width="560">

**49.** ใน **BENTO IDE** ช่องค้นหา พิมพ์ `esi-reterminal-board-to-scene`

<img src="../../slides/img/steps/s10/st-rt_search-49.webp" alt="ช่องค้นหาตัวอย่าง เลข 49" width="560">

**50.** ใน **BENTO IDE** กดการ์ดตัวอย่างนั้น

<img src="../../slides/img/steps/s10/st-rt_excard-50.webp" alt="การ์ดตัวอย่าง เลข 50" width="560">

**51.** ใน **BENTO IDE** กด **Open in Python**

<img src="../../slides/img/steps/s10/st-rt_open-51.webp" alt="ปุ่ม Open in Python เลข 51" width="560">

**52.** ใน **BENTO IDE** กล่อง **Replace the code in the editor?** กดปุ่มสีม่วง **Open …**

<img src="../../slides/img/steps/s10/st-rt_replace-52.webp" alt="ปุ่มสีม่วง Open เลข 52" width="560">

**53.** ใน **BENTO Scene** แผง **ต่อบอร์ด** กดไอคอนคัดลอกของกล่อง 5 บรรทัด

<img src="../../slides/img/steps/s10/st-sc_copy-53.webp" alt="ไอคอนคัดลอกของกล่อง 5 บรรทัด เลข 53" width="560">

**54.** ใน **BENTO IDE** ช่องโค้ด ลากเลือกบรรทัด 1–6 ตั้งแต่ `SCENE_IP = ""` ถึง `PREFIX = "…"`

<img src="../../slides/img/steps/s10/st-rt_sel-54.webp" alt="บรรทัด 1 ถึง 6 ที่เลือกในช่องโค้ด เลข 54" width="560">

**55.** ใน **BENTO IDE** วาง 5 บรรทัดจากแผง **ต่อบอร์ด** (คัดลอกในข้อ 53) ทับบรรทัด 1–6 ตรวจ: บรรทัด 1 ขึ้นต้น `BROKER =` มี `PREFIX` บรรทัดเดียว

<img src="../../slides/img/steps/s10/st-rt_pasted-55.webp" alt="5 บรรทัดที่วางแล้ว บรรทัดแรกเป็น BROKER เลข 55" width="560">

**56.** ใน **BENTO IDE** แถบเครื่องมือ กด **Program to Device** อีกครั้ง

<img src="../../slides/img/steps/s10/st-rt_ptd-56.webp" alt="ปุ่ม Program to Device เลข 56" width="560">

**57.** ใน **BENTO IDE** กล่อง **Upload Successful** กด **OK**

<img src="../../slides/img/steps/s10/st-upok-57.webp" alt="ปุ่ม OK ของ Upload Successful เลข 57" width="560">

**58.** ที่เครื่อง **reTerminal** กดปุ่ม **F1** ค้างไว้ ดูจอและชิ้นใน Scene

<img src="../../slides/img/steps/s10/st-rt_f1-58.webp" alt="จอ reTerminal ปุ่ม F1 ติด เลข 58 ตัวอักษร A คำว่า linked ตัวอักษร B ชิ้น reTerminal ใน Scene ปุ่ม F1 เป็น 1" width="560">

**ถ้าเห็นแบบนี้:** ชิ้นในฉากขึ้นออฟไลน์หลังราว 30 นาที = โปรแกรมหยุดเองตามที่ออกแบบ กด **Program to Device** อีกครั้ง

*ภาพจาก BENTO IDE, BENTO Scene, จอ reTerminal · ภาพจากการลองบน Eva Kit ของเราขึ้นชื่อ bento-rt-board · ภาพจากการลองบน Eva Kit · id ในช่องค้นหาของภาพเป็นตัวอย่างหนึ่ง ใช้ id ของเรา · จอตอนกดปุ่มจริงที่ตัวเครื่อง*

- **ควรเห็น:** หลังข้อ 58 จอ reTerminal ขึ้น **linked** ชิ้น **reTerminal ของคุณ** ใน Scene ขึ้น ปุ่ม F1 **1** และ ไฟ USR **1**

<img src="../../slides/img/steps/s10/s10-rt-f1-scene.webp" alt="BENTO Scene ชิ้น reTerminal ของคุณ ปุ่ม F1 เป็น 1 ไฟ USR เป็น 1" width="360">

<img src="../../slides/img/steps/s10/s10-rt-f1-unit.webp" alt="จอ reTerminal ขึ้น linked ปุ่ม F1 สีเขียว หัวข้อ esi/rt1/state" width="480">

*ภาพจากการลองจริง 1 รอบ: BENTO IDE ส่งลง reTerminal แล้วต่อ BENTO Scene*

**ถ้าไม่เห็นแบบนี้ (reTerminal):** จอไม่ขึ้น linked แปลว่าจับคู่ไม่ผ่านหรือหัวข้อผิด จับคู่ใหม่ตั้งแต่ข้อ 13

### สนามของฉัน: ภารกิจของกลุ่ม
- **เป้า:** ภารกิจของกลุ่มตัวเอง (ไม่ใช่ภารกิจตัวอย่างของโค้ช) ผ่าน (ตัดสินบน Emulator)
- **ทำ:** ทำครบ 4 ขั้นในหน้า [สนามของฉัน](../../tracks/MY_SCENE_th.md) กับตัวอย่างระดับกลางของกลุ่ม (ลง reTerminal ด้วย Program to Device ภารกิจตัดสินบน Emulator) ใช้วิธีของกิจกรรม 1 ถ้าไม่ผ่าน อ่านบรรทัด **ค่าตอนตัดสิน** แล้วแก้ `on_<id ของภารกิจ>()` ทีละจุด

- **ผ่านเมื่อ:** ภาพแท็บภารกิจของกลุ่มขึ้น **ผ่าน** หรือขึ้น **ไม่ผ่าน** พร้อมคำอธิบายจากบรรทัด **ค่าตอนตัดสิน** ว่าตกเพราะอะไร
- **ติดขัด:** กลุ่ม C และ D ไม่มีภารกิจ Modbus ใช้ภารกิจในตารางของหน้าสนามของฉันได้เลย

### ความสามารถเพิ่มเติม (ไม่บังคับ)
- **เพิ่มเติม 1: ตัวจำลองอุปกรณ์** กดปุ่ม **ตัวจำลองอุปกรณ์** ท้ายแถบสถานะ ติ๊ก **แสดงภาพและการ์ด AI ที่ส่งมาทาง MQTT** หาป้ายที่มีผล AI ในระบบของสายตัวเอง อ่านแท็ก **จำลอง / ทดสอบ / ลิงก์ยังไม่ยืนยัน** แล้วอธิบายว่าทำไมผล AI ที่มาทาง MQTT ธรรมดายังเชื่อไม่ได้เต็มที่ ปิดสวิตช์เมื่อเสร็จ

  <img src="../../slides/img/guide/l22_switch.webp" alt="สวิตช์ แสดงภาพและการ์ด AI ที่ส่งมาทาง MQTT ถูกติ๊กอยู่" width="560">

  *สวิตช์ของเพิ่มเติม 1*

- **เพิ่มเติม 2: กฎสถานะของชิ้น** ทำสำเนาระบบตามกิจกรรมทางเลือกข้อ 1 (ระบบที่มากับแอปบันทึกได้เป็นสำเนาเท่านั้น) เข้าโหมด **สร้าง** (แป้น B) เลือกชิ้นหนึ่ง ใส่กฎ เช่น `ระดับ ≥ 90 → แดง` กด ดูตัวอย่าง แล้ว + เพิ่มเงื่อนไข บันทึกด้วย Ctrl+S (Mac ⌘S) แล้วอธิบายว่ากฎเปลี่ยนแค่สี ส่วนเสียงเตือนจริงมาจากหัวข้อ **เตือน** ของชิ้นและปุ่มกระดิ่ง **สำเนามีคำนำหน้าหัวข้อของตัวเอง** บอร์ดต้องคัดลอก 5 บรรทัดและจับคู่ใหม่

  <img src="../../slides/img/guide/l23_rule_preview_b31.webp" alt="กฎ ระดับ มากกว่าเท่ากับ 90 เปลี่ยนเป็นแดง มีปุ่มดูตัวอย่าง และข้อความ แค่เปลี่ยนสี ไม่เตือน" width="360">

  *กฎเปลี่ยนแค่สี ไม่เตือน*

  <img src="../../slides/img/guide/l23_lamp_alarm.webp" alt="หน้าต่าง Scene สำเนาระบบของฉัน" width="640">

  *สำเนาระบบมีคำนำหน้าหัวข้อของตัวเอง (ดูหัวข้อ tiny2/ ในแผงข้อความ MQTT)*

- **เพิ่มเติม 3: ภารกิจยาก** สายฟาร์มลอง `fail_safe_soil` (เซนเซอร์ดินไม่ส่งข้อมูล ต้องหยุดรดน้ำ) กับ [`hmi-farm-scene-mid`](https://ide.bentoedge.com/?example=hmi-farm-scene-mid) ส่วนสายโรงงานลอง ม่านแสง ซ้ำที่ ×1 และ ×10 แล้วเทียบผล (สองตัวอย่างนี้อ่านใน Emulator เท่านั้น `fail_safe_soil` ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 โดยตัวอย่างคือ `hmi-farm-scene-mid` ส่วนม่านแสง ผลตัดสิน: รันเองแล้วจด)
- **เพิ่มเติม 4: Eva Kit ดูภารกิจ** ต่อ Eva Kit ตามหัวข้อ [ต่อบอร์ดจริงเข้า Scene](#real-board) (ลองแล้วจริงบน Eva Kit และ reTerminal) แล้วรันตัวอย่าง basic ของสายตัวเองบน Eva Kit (เลือกตัวที่ขึ้นในช่องค้นหาของ Eva ยกเว้น `hmi-farm-scene-basic` กับ `hmi-healthcare-scene-basic` ที่ซ่อนบน Eva และ `hmi-industry-scene-basic` ที่ต้องเปิดด้วยลิงก์) ดูว่าภารกิจนับข้อความจากบอร์ดไหน บอร์ดมีปัญหา: ทำใน Emulator
- **ลองต่อเอง:** [`aiot-s04-16-swipe-scroll-focus`](https://ide.bentoedge.com/?example=aiot-s04-16-swipe-scroll-focus) ปัด เลื่อน และโฟกัสบนจอสัมผัส กด **Open in Python** แล้ว **Program to Device** ลง Eva Kit แล้ว **Replace** (ถ้า IDE ถาม) และ **OK** ที่ **Upload Successful** ([ภาพ 3 ขั้นจาก Eva Kit](#ptd)) (บอร์ดมีปัญหา: **Run on Emulator**) จดว่าจอตอบการปัดกับการแตะต่างกันอย่างไร

### การบ้าน
- **วิดีโอ 3 เรื่อง** (ลิงก์อยู่ในสไลด์หน้า "การบ้าน: ดูวิดีโอ 3 เรื่อง แล้วตอบเรื่องละ 1 ข้อ"): Machine Safety: Banner Light Curtains Principles of Operations ดูแล้วตอบว่าเมื่อม่านแสงถูกบัง จอของเราต้องบอกอะไร และใครเป็นคนสั่งให้เครื่องกลับมาทำงานได้, High-Performance HMI Colors ดูแล้วตอบว่าสถานะเตือนของเราใช้สี คำ และเสียงตรงกันทุกช่องทางแล้วหรือยัง, Alarm Management Overview ดูแล้วตอบว่าสัญญาณเตือนแต่ละอันบนจอของเราบอกให้คนหน้างานทำอะไรต่อ
- **Design Thinking:** ตามหัวข้อ 5
- **คลิปลงมือ 1 เรื่อง:** ตามหัวข้อ 6

## 5. Design Thinking สัปดาห์นี้

ขั้น: ต่อจาก Empathize คาบ 9 ไปสู่ต้นแบบ ใช้ใบงาน [design-thinking/dt-1-empathize_th.md](../../design-thinking/dt-1-empathize_th.md) และเตรียม [dt-4-prototype_th.md](../../design-thinking/dt-4-prototype_th.md)

- การแก้ในกิจกรรม 4 ต้องมาจากประโยคปัญหาที่เขียนในคาบ 9 จดว่า "แก้ __ เพราะคนหน้างาน __"
- ภารกิจที่ผ่านบอกว่าจอเตือนทันตามเกณฑ์ของ Scene ถ้าภารกิจผ่านแต่ยังช้าไปสำหรับคนหน้างานจริง ให้จดไว้เป็นโจทย์ของ MVP
- เริ่มเติมข้อ 1 (ผังข้อมูล) ของ dt-4 ด้วยดินสอ: ตอนนี้ข้อมูลจาก Scene ไป reTerminal มี topic อะไรบ้าง

## 6. คลิปประจำสัปดาห์ (ส่งก่อนคาบถัดไป)

**คลิปลงมือ** คาบนี้ใช้ภารกิจ แผงรีจิสเตอร์ PLC และเมนูตรวจ 13 ข้อของ Scene ทั้งหมดเป็นงานลงมือกับเครื่องมือของ Scene

**โจทย์:** ให้ภารกิจของ Scene ตัดสินว่าจอของคุณผ่าน: ภารกิจตรวจอะไร คุณจับค่าในแผงรีจิสเตอร์ PLC กับการ์ดบนภาพอย่างไร และปรับจออะไรใน HMI Studio เพื่อคนหน้างานโดยผลตรวจ 13 ข้อไม่แย่ลง

เล่าให้เพื่อนที่ยังไม่เคยทำฟัง 4 เรื่อง

1. **ทำอะไรให้รันได้** บน BENTO Emulator บนบอร์ด หรือใน Scene ให้เพื่อนเห็นผลที่ได้
2. **คิดอย่างไร** ทำไมเลือกทางนี้ และลองอะไรก่อน
3. **ติดตรงไหน** อาการที่เห็นจริง เช่น ข้อความบนจอหรือใน TERMINAL
4. **แก้อย่างไร** ลองอะไรแล้วอะไรได้ผล ครั้งหน้าจะทำอย่างไร

- ยาวไม่เกิน 2:00 นาที · แนะนำแนวตั้ง 9:16 (แนวนอนก็ได้)
- ส่งที่ [space.bentoedge.com](https://space.bentoedge.com) ด้วยบัญชี @go.buu.ac.th (วิธีโพสต์: สไลด์คาบ 1 และ [clips/README_th.md](../../clips/README_th.md))
- สิ่งที่ห้ามมีในคลิปมีเท่านี้: รหัส Wi-Fi ความลับ (รหัสผ่าน PIN รหัสจับคู่ รหัสกลุ่ม โทเคน) และข้อมูลส่วนตัวของคนอื่น
- กติกาเต็มและวิธีสุ่ม: [clips/README_th.md](../../clips/README_th.md)

## 7. สรุปท้ายคาบ (5 นาที)

จดกิจกรรมที่ผ่าน (0–5) ความมั่นใจ (1–5) ติดตรงไหน 1 ประโยค และพรุ่งนี้จะลองอะไร

```
s10 | กิจกรรม _/5 | มั่นใจ _/5 | ภารกิจ ____ ผล ____ | 13 ข้อ: PASS _ FAIL _ | ติด: ________ | คาบหน้าจะลอง: ________
```

<img src="../../slides/img/steps/s10/s10-crop-dots-summary.webp" alt="ตัว A ที่การ์ดภารกิจ ตัว B ที่หัวรายงานตรวจ" width="760">

*A เติม `ภารกิจ ____ ผล ____` จากการ์ดภารกิจ B นับ `13 ข้อ: PASS _ FAIL _` จากรายงานตรวจ*

## 8. ติดขัด?

| อาการ | ลองทำ |
|---|---|
| ภารกิจขึ้น ยังตัดสินไม่ได้ | ระหว่างตรวจมีการกด รีเซ็ตระบบ หรือ หยุด ในกลุ่มความเร็ว กด ตรวจอีกครั้ง |
| ไม่ผ่าน: บอร์ดรายงานไว้แล้วก่อนเริ่มเหตุขัดข้อง | แตะ ส่งสถานะ 1 ครั้งตอนระบบปกติ ก่อนกด เริ่ม |
| ม่านแสง: กดเริ่มแล้วขึ้น "เริ่มไม่ได้ ต้องให้เครื่องอัดทำงานอยู่ก่อน…" (Scene 0.6.5 ขึ้นไป) | เปิดสวิตช์ 0 ปั๊มเปิด แล้วสวิตช์ 1 Cycle req ในแท็บ สวิตช์ ก่อน |
| ม่านแสง: ไม่ผ่าน "light_curtain_trip not within 3 s" | เครื่องอัดไม่ได้ทำงานก่อนเริ่มภารกิจ เปิด coil 0 ปั๊มเปิด แล้ว coil 1 Cycle req ในแท็บ สวิตช์ ของแผงรีจิสเตอร์ รอจนเครื่องอัดเดิน แล้วเริ่มใหม่ |
| ภารกิจไม่ผ่าน ทั้งที่จอเตือน | จอแสดงอย่างเดียว ไม่ได้ส่ง `gateway/status` หรือชื่อคำเตือนไม่ตรง |
| ตัวอย่าง Modbus ขึ้น SIM | ใน การเข้าถึง Modbus ดูช่อง ระบบ ว่าเป็นระบบของเรา (ช่องนี้ไม่เปลี่ยนตามระบบที่เปิดอยู่) เปิดเซิร์ฟเวอร์ Modbus ของระบบนี้ และเพิ่ม IP ของ reTerminal แล้วคัดลอก 5 บรรทัดใหม่ (ก่อนเปิด `PLC_PORT = 0`) |
| ค่าในรีจิสเตอร์ไม่ตรงการ์ด 10 เท่า | ช่องนั้นเก็บเป็นสิบเท่า หาร 10 |
| ใส่ 502 แล้วต่อไม่ได้ | Scene ไม่ใช้ 502 ใช้ค่า `PLC_PORT` จากกล่อง 5 บรรทัดในแผงต่อบอร์ด (เช่น 5020) |
| ตรวจ 13 ข้อแล้วข้อ 2 แปลก | เปิดระบบให้ตรงกับโปรแกรมก่อนกดตรวจ |
| กด Emulator ใน Studio แล้วโค้ดที่แก้เองหาย | ถ้าเลือก "แทนที่ด้วย …" โค้ดเดิมอยู่ใน **ประวัติ / History** มุมขวาบนของตัวแก้ไข และอย่าแก้บรรทัดระหว่าง `# >>> HMI Studio` กับ `# <<< HMI Studio` ด้วยมือ เพราะ Studio เขียนช่วงนี้ใหม่ทุกครั้ง ให้เขียนโค้ดของเราไว้นอกช่วงนั้น |
| บอร์ดหลุดตอนส่งคำสั่งใหม่ | หัวข้อคำสั่งของตัวอย่างระดับกลางยังไม่ได้ติ๊กตอนจับคู่ จับคู่ใหม่ |
| แผงรีจิสเตอร์ PLC ขึ้น "ระบบนี้ไม่มี PLC หรือยังไม่ได้เปิดเซิร์ฟเวอร์ Modbus" | เปิดเซิร์ฟเวอร์ Modbus ตามหัวข้อ [เปิดเซิร์ฟเวอร์ Modbus ทีละคลิก](#modbus-on) ก่อน 5 บรรทัดที่คัดลอกในคาบ 9 ยังเป็น `PLC_PORT = 0` ต้องคัดลอกใหม่หลังเปิด |
| เปิดเซิร์ฟเวอร์ Modbus แล้ว **เวลาในระบบ** กลับไปที่ 08:00 | เป็นเรื่องปกติ ระบบเริ่มใหม่เมื่อเปิดสวิตช์นี้ |
| ไม่รู้ว่า **รหัสลับของเจ้าของ** คืออะไร | คือรหัสที่ตั้งตอนแชร์ Scene ยืนยันแล้วใช้ได้ 5 นาที |
| Scene ขึ้นการ์ดพร้อมปุ่ม **อนุญาตที่อยู่นี้** | ลืมเพิ่ม IP ของ reTerminal Scene จึงปฏิเสธ เพิ่ม IP ตามเตรียมสนามข้อ 4 |
| ไม่รู้ว่าจะคัดลอก 5 บรรทัดตรงไหน หรือกล่องโดนตัดเหลือ 1–2 บรรทัด | แผง **ต่อบอร์ด** กด **▸ วิธีต่อบอร์ดใหม่** เลื่อนแผงลงจนเห็นกล่องโค้ด 5 บรรทัด ไอคอน **คัดลอก** มุมขวาบนของกล่องคัดลอกครบ 5 บรรทัด ไอคอนข้าง IP คัดลอกแค่ IP อยากเห็นทั้งกล่อง ให้ปิดสวิตช์ **แผงช่าง** ชั่วคราว |
| ม่านแสง: เปิดสวิตช์ทั้งสองแล้วเครื่องอัดยังนิ่ง | ปุ่มหยุดฉุกเฉิน การ์ดกั้น หรือการล็อกยังไม่ปกติ กด **รีเซ็ตระบบ** แล้วเปิดสวิตช์ใหม่ (Scene 0.6.9 ขึ้นไปไม่ยอมเริ่มขณะเครื่องถูกหยุดค้างด้วยเหตุเหล่านี้) บรรทัด **ก่อนเริ่ม:** ใต้ชื่อภารกิจบอกวิธีปลดล็อก คือล้างเหตุขัดข้อง OSSD ก่อน แล้วเปิดสวิตช์ 2 **รีเซ็ตเตือน** แล้วปิด |
| หาภารกิจในแท็บภารกิจไม่เจอ | ชื่อบนจอตรงกับความหมายในตาราง 4.0 บรรทัด **เริ่มด้วย …** ใต้ชื่อบอกเหตุที่จะเล่น |
| ม่านแสง: ข้อแรกผ่านแล้ว แต่ผลรวมยังไม่ขึ้น | รอราว 1 นาที ข้อสองเฝ้าดูว่าเครื่องไม่อัดต่อระหว่างม่านถูกบัง |
| กดเปลี่ยนความเร็วระหว่างตรวจไม่ได้ | เป็นเรื่องปกติ ระหว่างตรวจเปลี่ยนความเร็วไม่ได้ ถ้าขึ้น ยังตัดสินไม่ได้ ให้กด ตรวจอีกครั้ง |
| จอ machine-control ขึ้น "PLC แผนที่ไม่ตรง (another map)" | ต่อถึง PLC ของระบบอื่น เปิดระบบส่วนเครื่องจักรแล้วคัดลอก 5 บรรทัดของระบบนั้นใหม่ |
| จุด PLC ในแผงต่อบอร์ดเป็นสีเทา | ระบบไม่มี PLC หรือเหตุ PLC ถูกตั้งเป็น เงียบ |
| สับสนเลขที่อยู่ของรีจิสเตอร์ | ที่อยู่เริ่มจาก 0 ทุกตาราง Coil 1 กับ Holding 1 เป็นคนละช่อง |
| อยากให้บอร์ดเขียน Coil หรือ Holding เอง | เพิ่ม **ช่วงรีจิสเตอร์ที่เขียนได้** ในการเข้าถึง Modbus ระวัง: ช่วงกำหนดตามเลขที่อยู่ ไม่แยกตาราง เปิด 0–1 ให้ Coil ก็เปิด Holding 0–1 (เช่น ความเร็ว INCH) ไปด้วย เปิดเฉพาะที่บอร์ดต้องเขียนจริง ๆ การคลิกจากหน้าต่าง Scene ไม่ต้องใช้ช่วงนี้ |
| สายโรงงาน: ใต้ข้อ 13 ของผลตรวจขึ้น "ไม่ได้ตรวจภารกิจ curtain_stop …" | เป็นเรื่องปกติบน Scene 0.6.9 ขึ้นไป การตรวจเปิดสำเนาของระบบเองโดยสวิตช์ของเครื่องอัดปิดอยู่และไม่สั่งสวิตช์ให้ เปิดสวิตช์ในหน้าต่าง Scene ก็ไม่ช่วย ข้อ 13 ตัดสินจากภารกิจอื่นของระบบ ม่านแสงพิสูจน์ด้วยแท็บภารกิจในกิจกรรม 1 |
| IDE ขึ้นป้ายเหลือง "บอร์ดที่เลือกเปิดตัวอย่างนี้ด้วย Open in HMI Studio ไม่ได้" | กด **Open in HMI Studio** อีกครั้ง Studio เปิดจอขนาด 853×480 ของ reTerminal เอง ไม่ต้องเลือกเลย์เอาต์ |
| แผงขวาของ Studio ขึ้น "ชิ้นนี้เป็นของโปรแกรมแม่แบบ" | ชิ้นของตัวอย่างแก้ได้เฉพาะบางช่อง |
| ตัวอักษรไทยบนจอเล็ก อ่านยาก | ใช้ตัวอักษร 20 px ขึ้นไป แก้ทีละอย่าง ตรวจซ้ำทุกครั้ง |
| แผงเพิ่มอุปกรณ์ขึ้น **ไม่มีอุปกรณ์แนะนำสำหรับชิ้นนี้** | ใช้ **ผูกอุปกรณ์หรือเซนเซอร์** กับค่าที่ระบบมีอยู่แล้ว หรือเลือกชิ้นอื่น |
| บอร์ดต่อโปรเจกต์ของทีมไม่ได้ | โปรเจกต์ได้คำนำหน้าใหม่ และการจับคู่ใช้ได้กับระบบที่เปิดอยู่ตอนจับคู่เท่านั้น คัดลอก 5 บรรทัดจากเครื่องตัวเองแล้วจับคู่ใหม่ |
| ค่า PLC ในโปรเจกต์ของทีมขึ้น SIM | สำเนาเริ่มด้วยเซิร์ฟเวอร์ Modbus ปิด เปิดให้โปรเจกต์นี้ตามเตรียมสนามข้อ 3 |
