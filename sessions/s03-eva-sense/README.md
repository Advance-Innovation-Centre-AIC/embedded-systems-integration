# คาบที่ 3 Eva Kit อ่าน ตัดสิน ลงมือ ในลูปเดียวที่ทำหลายงานต่างรอบเวลา

> **ชุดเก่า ไม่ใช้อ้างอิง** · ชุดปัจจุบันของคาบ 3: [สไลด์](../../slides/v2-s03.html) · [ใบงาน](../../worksheets/v2-s03.md)

- **หลักสูตร:** Embedded Systems Integration
- **คาบที่:** 3 จาก 15 ใช้เวลา 3 ชั่วโมง
- **อุปกรณ์:** Eva Kit และ BENTO IDE บนโน้ตบุ๊ก (บอร์ดมีปัญหา: BENTO Emulator)
- **สไลด์:** [slides/esi-s03.html](../../slides/esi-s03.html)

<!-- glance -->
<img src="../../slides/img/ex/aiot-s05-03-pot-setpoint-deadband.webp" alt="ภาพหน้าจอของจริงที่เกี่ยวกับคาบนี้" width="560">

**ตอนจบคาบ เราจะได้:** อุปกรณ์ภาคสนามตัวแรกบน Eva Kit ที่อ่านค่า ตัดสินใจ และเตือนเองได้

| ชอบลงมือก่อน | ชอบอ่านหลักก่อน | ชอบดูตัวอย่างก่อน |
|---|---|---|
| ไปขั้นของ ลองเล่น 3 (ค้น `ticks_ms` ใน Examples) แล้วกด **Program to Device** (บอร์ดมีปัญหา: กด **Run on Emulator**) | อ่านหน้า "ลูปเดียว หลายงาน" ในสไลด์ก่อน แล้วค่อยเริ่มกิจกรรม 1 | ดูภาพด้านบน แล้วบอกตัวเองว่าจอนี้ตอบคำถามอะไรให้คนหน้างาน |

ติดตรงไหนแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย
<!-- /glance -->

> หลักของคาบนี้: **อ่าน (Sense) → ตัดสิน (Decide) → ลงมือ (Act)** และในลูปห้ามมี `sleep` ยาว ถ้าลูปหลับ 5 วินาที บอร์ดจะไม่เห็นการกดปุ่มเลยตลอด 5 วินาทีนั้น

## ภารกิจของวันนี้

**เรื่องเดียวของวันนี้:** อ่านเซนเซอร์ → ตัดสิน → ลงมือ ในลูปเดียวที่ไม่หลับยาว ทุกกิจกรรมใช้ตัวอย่างใน BENTO IDE ที่มี id กำกับ ขั้นที่ส่งลงบอร์ดมีบรรทัด **บอร์ดมีปัญหา** ให้ทำต่อใน Emulator แผง **HW**

| ทำอะไร (ตัวอย่างที่ใช้) | ควรเห็น | ใช้จริงตรงไหน |
|---|---|---|
| **1 กดปุ่มแล้วนับ ให้ไฟตามทุกครั้งที่กด** [`aiot-s01-11-lights-and-a-button`](https://ide.bentoedge.com/?example=aiot-s01-11-lights-and-a-button) | กดค้างครั้งเดียว ตัวนับขึ้น 1 | ปุ่มเรียกลิฟต์ นับ "กี่ครั้ง" ไม่ใช่ "นานแค่ไหน" |
| **2 จอสั่งของจริง และของจริงขึ้นจอ** [`aiot-lvgl-sec2-eva-ex06-hw-led-control`](https://ide.bentoedge.com/?example=aiot-lvgl-sec2-eva-ex06-hw-led-control&board=ifx.psoc_edge_e84.eval_epc2), [`aiot-lvgl-sec2-eva-ex07-hw-button-status`](https://ide.bentoedge.com/?example=aiot-lvgl-sec2-eva-ex07-hw-button-status&board=ifx.psoc_edge_e84.eval_epc2), [`aiot-lvgl-sec2-eva-ex11-capsense-hardware`](https://ide.bentoedge.com/?example=aiot-lvgl-sec2-eva-ex11-capsense-hardware&board=ifx.psoc_edge_e84.eval_epc2) | แตะ ON บนจอ ไฟจริงติด และกดปุ่มจริง ป้ายบนจอเปลี่ยน | ปุ่มบนจอสั่งไฟหน้าเครื่อง ไฟสถานะบนจอตามปุ่มจริง |
| **3 วัดเสียงห้อง และจับเวลาลูปที่เดินช้า** [`aiot-s08-02-mic-sound-level-meter`](https://ide.bentoedge.com/?example=aiot-s08-02-mic-sound-level-meter), [`aiot-s01-07-ticks-and-beat`](https://ide.bentoedge.com/?example=aiot-s01-07-ticks-and-beat) | ป้าย ห้องเงียบ / มีเสียง และช้าสะสมโตทุกรอบ | เครื่องวัดเสียงโรงงาน ปุ่มหยุดฉุกเฉินที่ลูปหลับจนไม่ตอบ |
| **4 กดปุ่มระหว่างลูปส่งข้อมูล และจัดสถานะ 3 ระดับ** [`aiot-s10-05-send-every-5s-still-listen`](https://ide.bentoedge.com/?example=aiot-s10-05-send-every-5s-still-listen), [`aiot-s12-01-state-machine`](https://ide.bentoedge.com/?example=aiot-s12-01-state-machine) และต่อยอดภารกิจ Scene `room_hot` ห้องร้อนเกิน 30 °C ต้องเตือน (ทำต่อในหัวข้อภารกิจ My Room) | กดทุกครั้งถูกนับ และป้ายเปลี่ยน OK → WARN → ALERT | ป้ายเตือนเหลือง/แดงของห้องเซิร์ฟเวอร์ |
| **งานรวม ประกอบอุปกรณ์ที่ฟังเสียงเครื่อง ตัดสิน เตือน และรอรับทราบ** [`s03_field_watch.py`](examples/s03_field_watch.py) (ไฟล์ของคอร์ส) | ปกติ → เฝ้าดู → เตือน! กดรับทราบแล้วไฟนิ่ง | เฝ้าเสียงมอเตอร์หรือปั๊มตอนไม่มีคนอยู่ |

## 1. เมื่อจบคาบ ทำอะไรได้

- **LO1** อ่านปุ่ม แผ่นสัมผัส CapSense ลูกบิด IMU และไมโครโฟนบน Eva Kit ด้วย MicroPython ได้ และบอกได้ว่าแต่ละตัวให้ข้อมูล "รูปแบบ" แบบไหน
- **LO2** นับการกดปุ่มด้วย "ขอบขาลง" (edge) ไม่ใช่ "ระดับ" (level) และอธิบายได้ว่าทำไมกดค้างครั้งเดียวต้องนับเป็นหนึ่ง
- **LO3** เขียนลูปเดียวที่ทำหลายงานต่างรอบเวลาด้วย `time.ticks_ms()` กับ `time.ticks_diff()` โดยไม่มี `sleep` ยาว
- **LO4** แยกโค้ดเป็น "ลอจิกตัดสินใจ" (ฟังก์ชันตัดสิน) ที่ไม่แตะฮาร์ดแวร์ และใช้เครื่องสถานะ (state machine) สามสถานะพร้อม hysteresis
- **LO5** อธิบายได้ว่าเฟิร์มแวร์ BENTO สำหรับ Eva Kit ทำงานบน FreeRTOS: มีงานเบื้องหลังหลายงานเดินพร้อมกัน (อ่านเซนเซอร์ วาดจอ Wi-Fi) และโปรแกรม Python ของเราเป็นอีกงานหนึ่ง
- **LO6** ให้จอบน Eva Kit สั่งของจริง (แตะปุ่มบนจอแล้วไฟจริงติด) และให้ของจริงขึ้นจอ (กดปุ่มจริงแล้วป้ายบนจอเปลี่ยน) ด้วยโมดูล `ui` และบอกได้ว่าทำไมงาน GFX เป็นงานเดียวที่วาดจอ

## 2. จังหวะ 3 ชั่วโมง (โค้ชกับนักกีฬา)

| เวลา | ช่วง | ใครทำอะไร |
|---|---|---|
| 0:00 | ดูคลิปเพื่อน 2 คลิป และโค้ชสุ่มถามสด | โค้ชถามคนในคลิป 1 คำถาม |
| 0:10 | กิจกรรม 0: ต่อบอร์ดจริงเข้า Scene แล้วดูสายโซ่ และจอแย่ vs จอดี | ทุกคนต่อบอร์ดของตัวเองจนการ์ดใน Scene ขยับ · ลองเล่น 1–3 ทำมาก่อนคาบ (ยังไม่ได้ทำ: ทำต่อหลังกิจกรรม 0 ก่อนกิจกรรม 1) |
| 0:45 | ลงมือ: กิจกรรม 1, 2, 3 และ 4 ตามลำดับ | ทำคนเดียว กิจกรรม 1 บอกทุกขั้น ยิ่งไปท้าย ๆ ยิ่งบอกน้อยลง ถ้าติดเกิน 5 นาทีให้ใช้คำใบ้ทีละขั้น |
| 2:05 | พัก 10 นาที | |
| 2:15 | งานรวม: อุปกรณ์ภาคสนามตัวแรก | [`s03_field_watch.py`](examples/s03_field_watch.py) |
| 2:45 | ด่านของคาบ และสรุปท้ายคาบ | โค้ชติ๊กด่าน 3 ข้อ แล้วบันทึก 1 บรรทัด |

## 3. เตรียมสนาม (ทำก่อนเริ่มกิจกรรม)

- [ ] เปิด BENTO IDE ที่ `https://ide.bentoedge.com/` ด้วย Chrome หรือ Edge กด **Welcome** คลิกการ์ด **PSoC Edge Eval Kit** แล้วกด **Connect** เลือกพอร์ต **KitProg3** จนขึ้น **Connected** (ละเอียดใน [คาบ 2](../s02-kickoff/README.md) ข้อ 3)
- [ ] แตะการ์ด **Playground** บนหน้าหลักของบอร์ด
- [ ] ใน Emulator แผง **Virtual Hardware Console** ใต้จอจำลองในแผง **BENTO EMULATOR** มี **POTEN** **USER BTN 1** **CAPSENSE** และ **TILT** ให้กดแทนของจริง ถ้าไม่ขึ้นเองกด **HW** ที่หัวแผง
- [ ] ทำทุกกิจกรรมบนบอร์ด: กด **Program to Device** บอร์ดมีปัญหา: กด **Run on Emulator** แล้วใช้แผง **HW**

### คำศัพท์ 5 คำของวันนี้

| คำ | ความหมาย |
|---|---|
| ขอบ (edge) | ตอนที่ปุ่มเพิ่งเปลี่ยนจากปล่อยเป็นกด นับครั้งจากตรงนี้ ไม่นับทุกรอบที่กดอยู่ |
| deadband | ค่าขยับน้อยกว่าช่วงนี้ถือว่าไม่ขยับ จึงไม่ต้องส่งค่าใหม่ |
| timer ในลูป | ทุกรอบถามด้วย `ticks_diff` ว่าถึงนัดหรือยัง ไม่หลับรอ |
| event | สิ่งที่เกิดบนจอ เช่น แตะปุ่ม เลื่อนแถบ โปรแกรมอ่านจาก `ui.poll()` |
| hysteresis | เกณฑ์เปิดกับเกณฑ์ปิดแยกกัน ค่าแกว่งใกล้เส้นแล้วสถานะไม่สลับรัว |

**ชื่อปุ่มชื่อเดียว:** **USER BTN 1** ในแผง **HW** ของ Emulator คือปุ่ม `gpio.button(0)` ในโค้ด บางจอเรียกปุ่มนี้ว่า `SW2` หรือ USER Button 1 ทั้งหมดคือปุ่มเดียวกัน

> โค้ช: ตรวจชื่อในแผง HW ของ Emulator จริงก่อนเริ่มคาบ (ชื่อไฟและแผ่นสัมผัส) แล้วบอกห้องตามที่เห็นบนจอวันนั้น

### กิจกรรม 0: ต่อบอร์ดจริงเข้า Scene (ในห้อง)

**ทำไมเริ่มที่นี่:** บอร์ดอยู่ที่ห้องเรียน จึงทำตอนต้นคาบในห้อง · **สำเร็จเมื่อ:** การ์ดบอร์ดของฉันใน Scene ค่าเปลี่ยนตามมือ

**ที่บ้านต้องทำมาแล้ว:** [ลองเล่น 1–3](#pre) ด้วย Emulator · ยังไม่ได้ทำ: ทำต่อหลังกิจกรรม 0 ก่อนกิจกรรม 1 <!-- emu-ok: ทำที่บ้าน -->

สำหรับ Eva Kit (ลองแล้วจริง) ภารกิจยังตัดสินบน Emulator ปุ่ม **จับคู่ BENTO IDE** ช่วยเฉพาะ Emulator ไม่ใช่บอร์ดจริง โน้ตบุ๊กกับบอร์ดอยู่ Wi-Fi เดียวกัน (บอร์ดยังไม่เคยต่อ Wi-Fi ดู [คาบ 5](../s05-mqtt-mqtts/README.md)) · มี reTerminal ใช้ขั้นใน [คาบ 10](../s10-scene-missions/README.md#real-board) · บทบาท **เกตเวย์** ใช้ไม่ได้ Scene จะตัดการเชื่อมต่อบอร์ด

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

> **จากนี้ Emulator ต้องจับคู่ BENTO IDE ก่อน** · BENTO IDE จำการจับคู่ครั้งล่าสุดเท่านั้น เปลี่ยนไปใช้อีกระบบ หรือกลับมาจากระบบอื่นที่จับคู่ไว้ ให้จับคู่ใหม่ (เมื่อ Scene ไม่รับ ดูหัวข้อ "ถ้า Scene ไม่รับ Emulator" ใน[ใบงานคาบ 2](../s02-kickoff/README.md) กิจกรรม 4)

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

**ปุ่มและสัมผัสบนบอร์ด:** กดค้างไว้ 2–3 วินาที (บอร์ดส่งค่าวินาทีละครั้ง กดสั้นการ์ดอาจไม่ทันเห็น)

**ถ้าไม่เห็นแบบนี้:** Scene ตัดการเชื่อมต่อ (ภาพล่าง) แปลว่าบทบาทหรือหัวข้อผิด จับคู่ใหม่ตั้งแต่ข้อ 13 โปรแกรมอื่น: ชื่อ = `CLIENT` และติ๊กหัวข้อที่โปรแกรมนั้นส่ง

<img src="../../slides/img/steps/s10/rb-90.webp" alt="ข้อความของ Scene ว่าตัดการเชื่อมต่อบอร์ดเพราะส่งนอกสิทธิ์" width="560">

เสร็จแล้วเลิกแชร์ Scene: ขั้นพร้อมภาพอยู่ใน [คาบ 9](../s09-scene-user/README.md)

#### กิจกรรม 0 ต่อบอร์ดจริงเข้า Scene: reTerminal

**ห้ามพิมพ์ใน TERMINAL — reTerminal ไม่รันบรรทัดที่พิมพ์ขณะโปรแกรมทำงาน และไม่ขึ้นข้อความเตือน**

**ถ้าเห็นแบบนี้:** พิมพ์หลัง `>>>` ได้ แต่ไม่มีอะไรเกิดขึ้น = โปรแกรมกำลังรันอยู่

```text
Restarted MicroPython to run main.py
>>>
```

ใน **BENTO Scene** ใช้ข้อ **1–17** ของบล็อกต่อบอร์ดจริง (Eva Kit) ข้างบน เปลี่ยน 2 อย่าง: ชื่อบอร์ด `bento-rt-board` และติ๊กหัวข้อ `esi/rt1/state` บทบาท **ผู้ควบคุม** เหมือนเดิม ค้างกล่องรหัสไว้ (รหัสใช้ได้ 10 นาที) แล้วทำข้อ 1–26 ต่อไปนี้ ไม่ต้องต่อสาย USB

<img src="../../slides/img/steps9/s02/rtn-pair.webp" alt="กล่องจับคู่บอร์ด ชื่อ bento-rt-board บทบาทผู้ควบคุม ติ๊ก esi/rt1/state" width="480">

**ก่อนเริ่ม: โหลดไฟล์ Scene** (โหลดแล้วข้ามได้)

**1.** ใน **Chrome** กดลิงก์ [**ไฟล์ Scene**](https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/esi-board-live.bentoscene)

<sub>https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/esi-board-live.bentoscene</sub>

<img src="../../slides/img/steps9/s02/rbp-1.webp" alt="เลข 1 ชื่อไฟล์ esi-board-live.bentoscene บนหน้า GitHub" width="560">

**2.** ใน **Chrome** หน้า GitHub กดปุ่ม **Download raw file** (ลูกศรลง ขวาสุด)

<img src="../../slides/img/steps9/s02/rbp-2.webp" alt="เลข 2 ใต้ปุ่ม Download raw file" width="560">

**ควรเห็น** ไฟล์ `esi-board-live.bentoscene` (ราว 17 KB) อยู่ใน Downloads

**แล้วเริ่มขั้นของ reTerminal**

**1.** ใน **BENTO IDE** หน้า **Welcome** กดการ์ด **BENTO RPi (reTerminal)**

<img src="../../slides/img/steps9/s02/rtn-01.webp" alt="เลข 1 ภาพจุดที่ทำในข้อ 1" width="560">

**2.** ใน **BENTO IDE** หน้า **Welcome** มุมขวาบน กด **×**

<img src="../../slides/img/steps9/s02/rtn-02.webp" alt="เลข 2 ภาพจุดที่ทำในข้อ 2" width="560">

**ควรเห็น:** หน้าเลือกบอร์ดปิดแล้ว IDE ขึ้นหน้า **Blocks** (ช่องโค้ดตอนนี้ยังพิมพ์ไม่ได้)

**ถ้าเห็นแบบนี้:** ไม่เห็นหน้า Welcome ตอนเริ่มข้อ 1: กดปุ่ม **Welcome** บนแถบบน

**3.** ใน **BENTO IDE** แถบบน กด **Python**

<img src="../../slides/img/steps9/s02/rtn-03.webp" alt="เลข 3 ภาพจุดที่ทำในข้อ 3" width="560">

**4.** ใน **BENTO IDE** คลิกในช่องโค้ด (ไม่ใช่ TERMINAL) ใช้คีย์ Ctrl+A (Mac ⌘A)

<img src="../../slides/img/steps9/s02/rtn-04.webp" alt="เลข 4 ภาพจุดที่ทำในข้อ 4" width="560">

**ควรเห็น:** หัวช่องโค้ดขึ้น **MICROPYTHON** และ **Editable** โค้ดในช่องถูกเลือกทั้งหมด

**5.** ใน **BENTO IDE** ช่องโค้ด พิมพ์ 2 บรรทัดในกล่องโค้ดทับ

```python
import mqtt
print(mqtt.pair("รหัสจากข้อ 17", "IP เครื่อง Scene"))
```

**รหัสจากข้อ 17** = ตัวอักษรใหญ่ในกล่อง จับคู่บอร์ด ของ Scene (ข้อ 17 ของบล็อกต่อบอร์ดจริง พิมพ์เอง) · **IP เครื่อง Scene** = แผง **ต่อบอร์ด** ช่อง **IP เครื่องนี้**

<img src="../../slides/img/steps9/pair/a-code.webp" alt="A รหัส 9 ตัว ปิดทึบ" width="420">

**A** = รหัส 9 ตัวนี้ → ใส่แทน **รหัสจากข้อ 17**

<img src="../../slides/img/steps9/pair/b-ip.webp" alt="B ช่อง IP เครื่องนี้ ปิดทึบ" width="300">

**B** = ใส่แทน **IP เครื่อง Scene**

<img src="../../slides/img/steps9/s02/rtn-05.webp" alt="เลข 5 ภาพจุดที่ทำในข้อ 5" width="560">

**ควรเห็น:** ช่องโค้ดเหลือ 2 บรรทัด มีรหัสและ IP ของคุณแทนข้อความไทย

**6.** ใน **BENTO IDE** แถบเครื่องมือ กด **Program to Device**

<img src="../../slides/img/steps9/s02/rtn-06.webp" alt="เลข 6 ภาพจุดที่ทำในข้อ 6" width="560">

**7.** ใน **BENTO IDE** กล่อง **Program your BENTO RPi** อ่านรหัส 6 หลัก (ใช้ในข้อ 8 ภายใน 2 นาที)

<img src="../../slides/img/steps9/s02/rtn-07.webp" alt="เลข 7 ภาพจุดที่ทำในข้อ 7" width="560">

**8.** ที่จอ **reTerminal** หน้า **Settings › BENTO IDE** พิมพ์รหัส 6 หลักจากข้อ 7

<img src="../../slides/img/steps9/s02/rtn-08.webp" alt="เลข 8 ภาพจุดที่ทำในข้อ 8" width="560">

**ถ้าเห็นแบบนี้:** เครื่องขึ้น **Connected** อยู่แล้ว: กด **Disconnect** ก่อน · ครั้งต่อไปไม่ถามรหัส ข้ามข้อ 7–10

**9.** ที่จอ **reTerminal** กล่อง **Enter your BENTO PIN** พิมพ์ PIN ของเครื่อง แล้วกด **OK**

<img src="../../slides/img/steps9/s02/rtn-09.webp" alt="เลข 9 ภาพจุดที่ทำในข้อ 9" width="560">

**10.** ใน **BENTO IDE** กล่อง **Is this your board?** ตรวจชื่อเครื่อง กด **Yes**

<img src="../../slides/img/steps9/s02/rtn-10.webp" alt="เลข 10 ภาพจุดที่ทำในข้อ 10" width="560">

**11.** ใน **BENTO IDE** กล่อง **Upload Successful** กด **OK** แล้วไปที่ Scene ทันที

<img src="../../slides/img/steps9/s02/rtn-11.webp" alt="เลข 11 ภาพจุดที่ทำในข้อ 11" width="560">

**12.** ใน **BENTO Scene** กล่อง **บอร์ดขอเข้าร่วม** ตรวจชื่อ `bento-rt-board` กด **รับบอร์ดนี้** ภายใน 2 นาทีหลังข้อ 11

<img src="../../slides/img/steps9/s02/rtn-12.webp" alt="เลข 12 ภาพจุดที่ทำในข้อ 12" width="560">

**13.** ใน **BENTO IDE** ช่อง TERMINAL ดูบรรทัดที่มี `'device_id': 'bento-rt-board'`

<img src="../../slides/img/steps9/s02/rtn-13.webp" alt="เลข 13 ภาพจุดที่ทำในข้อ 13" width="560">

**ควรเห็น:** TERMINAL ขึ้นบรรทัดที่มี `device_id` = จับคู่สำเร็จ

**ถ้าเห็นแบบนี้:** ไม่มีบรรทัด `device_id`: รหัสผิด หมดอายุ ใช้ไปแล้ว หรือไม่ได้กดรับบอร์ดนี้ใน 2 นาที สร้างรหัสใหม่ใน Scene แล้วทำข้อ 4–12 อีกรอบ · ขึ้นชื่ออื่น เช่น `rpi-01`: ชื่อบอร์ดใน Scene ไม่ใช่ `bento-rt-board` จับคู่ใหม่

**14.** ใน **BENTO Scene** กล่องรหัส กด **เสร็จ**

<img src="../../slides/img/steps9/s02/rtn-14.webp" alt="เลข 14 ภาพจุดที่ทำในข้อ 14" width="560">

**15.** ใน **BENTO IDE** แถบเครื่องมือ กด **Examples** (รอรายการโหลด)

<img src="../../slides/img/steps9/s02/rtn-15.webp" alt="เลข 15 ภาพจุดที่ทำในข้อ 15" width="560">

**16.** ใน **BENTO IDE** ช่องค้นหา พิมพ์ `esi-reterminal-board-to-scene`

<img src="../../slides/img/steps9/s02/rtn-16.webp" alt="เลข 16 ภาพจุดที่ทำในข้อ 16" width="560">

**17.** ใน **BENTO IDE** กดการ์ดตัวอย่างนั้น

<img src="../../slides/img/steps9/s02/rtn-17.webp" alt="เลข 17 ภาพจุดที่ทำในข้อ 17" width="560">

**18.** ใน **BENTO IDE** หน้าต่างตัวอย่าง กด **Open in Python**

<img src="../../slides/img/steps9/s02/rtn-18.webp" alt="เลข 18 ภาพจุดที่ทำในข้อ 18" width="560">

**19.** ใน **BENTO IDE** กล่อง **Replace the code in the editor?** กดปุ่มสีม่วง **Open …**

<img src="../../slides/img/steps9/s02/rtn-19.webp" alt="เลข 19 ภาพจุดที่ทำในข้อ 19" width="560">

**ควรเห็น:** โค้ดตัวอย่างขึ้นในช่อง Python

**20.** ใน **BENTO Scene** แผง **ต่อบอร์ด** กดไอคอนคัดลอกของกล่อง 5 บรรทัด

<img src="../../slides/img/steps9/s02/rtn-20.webp" alt="เลข 20 ภาพจุดที่ทำในข้อ 20" width="560">

**21.** ใน **BENTO IDE** ช่องโค้ด ลากเลือกบรรทัด 1–6 (`SCENE_IP` ถึง `PREFIX`)

<img src="../../slides/img/steps9/s02/rtn-21.webp" alt="เลข 21 ภาพจุดที่ทำในข้อ 21" width="560">

**22.** ใน **BENTO IDE** ช่องโค้ด วางด้วย Ctrl+V (Mac ⌘V)

<img src="../../slides/img/steps9/s02/rtn-22.webp" alt="เลข 22 ภาพจุดที่ทำในข้อ 22" width="560">

**ควรเห็น:** บรรทัด 1 ขึ้นต้น `BROKER =` และ `BROKER_PORT` ตรงกับกล่อง 5 บรรทัดของ Scene (เลขในภาพเป็นของเครื่องทดสอบ)

**23.** ใน **BENTO IDE** แถบเครื่องมือ กด **Program to Device**

<img src="../../slides/img/steps9/s02/rtn-23.webp" alt="เลข 23 ภาพจุดที่ทำในข้อ 23" width="560">

**24.** ใน **BENTO IDE** กล่อง **Upload Successful** กด **OK**

<img src="../../slides/img/steps9/s02/rtn-24.webp" alt="เลข 24 ภาพจุดที่ทำในข้อ 24" width="560">

**25.** ที่เครื่อง **reTerminal** กดปุ่ม **F1** ค้างไว้ ดูจอ

<img src="../../slides/img/steps9/s02/rtn-25.webp" alt="เลข 25 ภาพจุดที่ทำในข้อ 25" width="560">

**26.** ใน **BENTO Scene** ดูชิ้น **reTerminal ของคุณ**

<img src="../../slides/img/steps9/s02/rtn-26.webp" alt="เลข 26 ภาพจุดที่ทำในข้อ 26" width="560">

**ควรเห็น:** จอ reTerminal ขึ้น **linked** ปุ่ม F1 สีเขียว และชิ้นใน Scene ขึ้น ปุ่ม F1 **1** ไฟ USR **1**

**ถ้าเห็นแบบนี้:** ชิ้นในฉากขึ้นออฟไลน์หลังราว 30 นาที = โปรแกรมหยุดเองตามที่ออกแบบ กด **Program to Device** อีกครั้ง

**ถ้าเห็นแบบนี้:** จอขึ้น `จับคู่ BENTO IDE ใน Scene` `เปิด Scene หรือจับคู่` หรือ `Scene ไม่ตอบ`: ยังไม่ได้จับคู่ หรือ 5 บรรทัดไม่ตรง ตรวจ `BROKER` และ `BROKER_PORT` แล้ว Program to Device ใหม่

*ภาพจากการลองจริงบน reTerminal กับ BENTO IDE และ BENTO Scene 0.7.4 กล่องดำคือข้อมูลที่ปิดไว้*

### สายโซ่วันนี้: I/O → Eva Kit → จอ Eva

ปุ่ม ลูกบิด แถบสัมผัส IMU และไมค์ ส่งค่าเข้าโปรแกรม Python ของเราบนแกน CM33 โปรแกรมเรียก `ui.*` เพื่อฝากคำสั่งจอข้าม IPC ไปให้งาน GFX บนแกน CM55 ซึ่งเป็นงานเดียวที่แตะ LVGL แล้ววาดจอ LVGL ให้แตะได้ทีละงาน เฟิร์มแวร์ BENTO เคยล้ม (HardFault) เพราะมีงานอื่นสร้าง widget นอกงาน GFX จอแบ่งเป็นระดับ: Scene ทั้งโรงงาน = L1 (คาบ 5 ขึ้นไป) หน้าหลักของ Eva = L2 หน้าเซนเซอร์เดียว = L3 และ TERMINAL = L4

<img src="../../slides/img/dots/s03/p13-eva-hw.webp" alt="จอ Eva Kit กับแผง HW ของตัวอย่าง button-press" width="640">

<img src="../../slides/img/dots/s03/p14-eva-screen.webp" alt="จอ LVGL ที่งาน GFX วาด" width="640">

ภาพบน: จอ Eva กับแผง HW ② คือปุ่ม USER BTN 1 ที่โปรแกรมอ่าน ภาพล่าง: จอที่งาน GFX วาด ② ช่อง BTN0 ขึ้น TOUCHED

### จอแย่ vs จอดี

เทียบจอสองแบบของตัวอย่างเดียวกัน [`aiot-s08-02-mic-sound-level-meter`](https://ide.bentoedge.com/?example=aiot-s08-02-mic-sound-level-meter)

- **จอดี (L3):** รันตัวอย่างตามเดิม เห็นแถบ ตัวเลขใหญ่ กราฟตามเวลา และป้ายสองสี เขียว = มีเสียง เทา = ห้องเงียบ (`QUIET = 35` บรรทัด 26)

  <img src="../../slides/img/dots/s03/p15-mic-dots.webp" alt="จอดีของเครื่องวัดเสียง มีกราฟ ตัวเลข และแถบ" width="640">

  A `ch.set_next(0, lv)` กราฟเส้นตามเวลา B `seg.text(str(lv))` เลขความดังตอนนี้ C `bar.value(lv)` แถบ

- **จอแย่ (L4 TERMINAL):** แก้เพื่อเทียบเท่านั้น ทำตามขั้นข้างล่าง

1. ใน **BENTO IDE** กด **Examples**
2. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `Sound level meter`
3. ใน **BENTO IDE** คลิกการ์ด **เครื่องวัดระดับเสียงในห้อง (Sound level meter)**
4. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python**

<img src="../../slides/img/steps9/s03/bad-0.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดเครื่องวัดระดับเสียง เลข 4 ปุ่ม Open in Python" width="720">

5. ใน **BENTO IDE** ลากคลุมตั้งแต่ `ch` บรรทัด 86 ถึงท้ายบรรทัด 88
6. ใน **BENTO IDE** พิมพ์ `print(lv)` ทับ
7. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
8. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**

<img src="../../slides/img/steps9/s03/bad-1.webp" alt="เลข 5 ลากคลุมบรรทัด 86 ถึง 88 เลข 6 ที่เดียวกันสำหรับพิมพ์ทับ เลข 7 ปุ่ม Program to Device เลข 8 ปุ่ม Replace" width="720">

9. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
10. ใน **BENTO IDE** ดู TERMINAL จนเห็นเลขเลื่อนลงมาเรื่อย ๆ

<img src="../../slides/img/steps9/s03/bad-2.webp" alt="เลข 9 ปุ่ม OK ใต้ Upload Successful เลข 10 TERMINAL ที่พิมพ์เลขล้วน" width="720">

**ควรเห็น** เลขล้วน ไม่มีหน่วย ไม่มีสี เลื่อนผ่านเร็ว เทียบกับจอดีแล้วเปิดตัวอย่างใหม่

**ถ้าไม่เห็นแบบนี้:** บอร์ดมีปัญหา: กด **▶ Run on Emulator** กับไฟล์เดียวกัน


  <img src="../../slides/img/steps/s03/s03-pvg-poor.webp" alt="จอแย่ TERMINAL พิมพ์เลขล้วนทุกรอบ" width="640">

  วงในภาพคือจุดที่อ่านยาก: เลขล้วน ไม่มีหน่วย ไม่มีสี

กฎจอหน้างาน: ให้กราฟอยู่คู่ตัวเลข และใช้สีบอกสถานะ ไม่ใช่ตกแต่ง จอเฝ้าเครื่องจริงมักให้ตอนปกติเป็นสีเทา แล้วใช้สีเฉพาะตอนผิดปกติ

- **คำถาม:** อันไหนที่โรงงาน/SME ยอมจ่าย เพราะอะไร
- **ลองคิดต่อ (ข้อสันนิษฐาน ไม่ใช่ข้อเท็จจริง):** ลูกค้าจ่ายเพื่อรู้ทันทีว่าตอนนี้มีเสียงหรือเงียบ โดยไม่ต้องอ่านเลข เห็นด้วยไหม เพราะอะไร

### อ่านโค้ดให้เป็น: Eva Kit ให้ข้อมูล 4 รูปแบบ

| รูปแบบ | ตัวอย่างบน Eva Kit | อ่านอย่างไร |
|---|---|---|
| เหตุการณ์ (ห้ามพลาด) | ปุ่มผู้ใช้ `gpio.button(0)` และปุ่มสัมผัส `btn0` `btn1` | อ่านถี่ ๆ แล้วจับ **ขอบ** ตอนเปลี่ยนจากปล่อยเป็นกด |
| ระดับ (เปลี่ยนช้า) | ลูกบิด `pot` 0–100 % และแถบสัมผัส `slider` | อ่านห่างได้ |
| เวกเตอร์ | IMU `bmi270` ax ay az (m/s²) gx gy gz | อ่านทุกแกนพร้อมกันในคำสั่งเดียว |
| สตรีม | ไมโครโฟน | ให้เฟิร์มแวร์ย่อเหลือเลขเดียว `mic.level()` 0–100 |

> แกนจอ (CM55) **อ่านเซนเซอร์อยู่แล้วทุก 200 ms** เราแค่ขอด้วย `sensors.snapshot()` อย่าเรียก `sensors.init()` หรือ `sensors.scan()`

### ทุกไฟล์ใหม่ของคอร์สนี้มี 5 ส่วนเรียงเหมือนกัน

| ส่วนในโค้ด | มีอะไร |
|---|---|
| `# ---- 1) ตั้งค่า (แก้ได้) ----` | ตัวเลขที่แก้ได้ เกณฑ์ เวลา ชื่ออุปกรณ์ |
| `# ---- 2) ฮาร์ดแวร์ ----` | อ่านเซนเซอร์ สั่งไฟ (ส่วนอ่านและลงมือ) |
| `# ---- 3) ลอจิกตัดสินใจ ----` | ฟังก์ชันตัดสินล้วน ๆ ไม่แตะฮาร์ดแวร์ ทดสอบได้โดยไม่มีบอร์ด |
| `# ---- 4) หน้าจอ ----` | สร้าง widget ครั้งเดียว และฟังก์ชันอัปเดตค่า |
| `# ---- 5) โปรแกรมหลัก ----` | ลูปที่ต่อทุกส่วนเข้าด้วยกัน |

## 4. กิจกรรมของวันนี้ (ทำคนเดียวได้ทุกกิจกรรม)

เลขกิจกรรมที่ผ่านคือระดับของวันนี้ (0–5) จดไว้ตอนสรุปท้ายคาบ

จดค่าจริงจากบอร์ดของตัวเองทุกครั้ง ถึงไม่ตรงกับที่คาดก็จดไว้ ติดเกิน 5 นาที ดูหัวข้อ "ติดขัด?" ท้ายใบงานฉบับเว็บ แล้วค่อยเรียกโค้ช

**เปิดตัวอย่างอย่างไร:** ทุกกิจกรรมมีขั้นพร้อมภาพ เปิดตัวอย่างด้วย **Examples** ในแท็บที่ต่อบอร์ดอยู่ คำว่า "ส่งลงบอร์ด" คือกด **Program to Device** [`hmi-machine-control-scene-mid`](https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid) เป็นตัวอย่างเฉพาะ Dev Kit เปิดจากลิงก์เพื่ออ่านใน Emulator เท่านั้น ห้ามส่งลง Eva Kit

### LVGL ต่อ GPIO: จอกับไฟจริง

1. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
2. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `Lights and a button`
3. ใน **BENTO IDE** คลิกการ์ด **หลอดไฟกับปุ่มจริงตัวแรก (Lights and a button)**
4. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง

<img src="../../slides/img/steps9/s03/lvgl-gpio-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" width="720">

5. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
6. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
7. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**

<img src="../../slides/img/steps9/s03/lvgl-gpio-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful" width="720">

8. ที่**บอร์ด** ดูไฟวิ่งทีละดวง พร้อมเลขดวงและชื่อไฟบนจอ แล้วดูแถบความสว่าง
9. ที่**บอร์ด** เมื่อจอรอปุ่ม กดปุ่มตามชื่อที่จอบอก ดูตัวนับ **กดไปแล้ว (ครั้ง)**

<img src="../../slides/img/steps9/s03/lvgl-gpio-3.webp" alt="เลข 8 จอไฟจริง เลข 9 ปุ่ม USER BTN1 (SW2) บน Eva Kit" width="720">

**ควรเห็น** ไฟบนบอร์ดกับ widget บนจอเปลี่ยนพร้อมกัน

**ถ้าไม่เห็นแบบนี้:** จอนิ่ง ตัวนับไม่ขยับ กด **Program to Device** ใหม่ แล้วกดปุ่มตามที่จอบอกชื่อ

### LVGL ต่อไมค์: เสียงขึ้นกราฟ

1. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
2. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `Sound level meter`
3. ใน **BENTO IDE** คลิกการ์ด **เครื่องวัดระดับเสียงในห้อง (Sound level meter)**
4. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง

<img src="../../slides/img/steps9/s03/lvgl-mic-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" width="720">

5. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
6. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
7. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**

<img src="../../slides/img/steps9/s03/lvgl-mic-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful" width="720">

8. ที่**บอร์ด** พูดใส่บอร์ด ดูกราฟ แถบ และตัวเลขความดังขยับพร้อมกัน
9. ที่**จอ** หยุดพูด ดูค่าตกลงเอง ส่วน **ดังที่สุดที่เจอ** ค้างค่าสูงสุด

<img src="../../slides/img/steps9/s03/lvgl-mic-3.webp" alt="เลข 8 เครื่องวัดระดับเสียง เลข 9 ค่าสูงสุดบนจอ" width="720">

**ควรเห็น** กราฟ แถบ และตัวเลข 0 ถึง 100 ขยับพร้อมกัน ห้องเงียบแล้วตกลงมาเอง

**ถ้าไม่เห็นแบบนี้:** ตัวเลขไม่ขยับเมื่อพูด พูดให้ใกล้บอร์ดและดังขึ้น หรือกด **Program to Device** ใหม่

### กิจกรรม 1 กดปุ่มแล้วนับ ให้ไฟตามทุกครั้งที่กด
- **เป้า:** สั่ง LED และอ่านปุ่มจริงจาก Python และนับการกดด้วยขอบขาลง
- **ใช้จริง:** ปุ่มเรียกลิฟต์ต้องนับ "กี่ครั้ง" ไม่ใช่ "กดนานแค่ไหน"
- **ทายก่อนรัน:** กดค้าง 3 วินาที 1 ครั้ง ตัวนับจะขึ้นเท่าไร
- **ทำ:**

1. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
2. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `Lights and a button`
3. ใน **BENTO IDE** คลิกการ์ด **หลอดไฟกับปุ่มจริงตัวแรก (Lights and a button)**
4. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง

<img src="../../slides/img/steps9/s03/act1a-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" width="720">

5. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
6. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
7. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
8. ที่**จอ** ดูท่าที่ 1 ไฟวิ่ง และท่าที่ 2 ไล่ความสว่าง

<img src="../../slides/img/steps9/s03/act1a-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 จอไฟจริงกับปุ่มจริง" width="720">

> **บน Eva ปุ่มนี้คือ USER BTN 1 (SW2)** อย่ากด SW1 = RESET

9. ที่**บอร์ด** ท่าที่ 3 กด **USER BTN 1** ค้าง 3 วินาที 1 ครั้ง แล้วกดสั้น ๆ 5 ครั้ง
10. ใน **BENTO IDE** หาบรรทัด `if down != was_down:` นี่คือการจับขอบ

<img src="../../slides/img/steps9/s03/act1a-3.webp" alt="เลข 9 ปุ่ม USER BTN1 (SW2) บน Eva Kit เลข 10 บรรทัดจับขอบ" width="720">

**แบบฝึกไฟเลื่อน (แก้จากล่างขึ้นบน)**

1. ใน **BENTO IDE** บรรทัด 215 แก้ `SHOW` เป็น `cur`
2. ใน **BENTO IDE** ลบบรรทัด 206 (`leds[SHOW].off()`)
3. ใน **BENTO IDE** แทนบรรทัด 201 ด้วยสามบรรทัด `leds[cur].off()` · `cur = (cur + 1) % n_leds` · `leds[cur].on()` (เยื้องเท่าบรรทัดเดิม)
4. ใน **BENTO IDE** ใต้บรรทัด 182 เติม `cur = SHOW` (เยื้องเท่าบรรทัดบน)

<img src="../../slides/img/steps9/s03/act1b-1.webp" alt="เลข 1 บรรทัด 215 เลข 2 บรรทัด 206 เลข 3 บรรทัด 201 เลข 4 บรรทัด 182" width="720">

5. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
6. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
7. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
8. ที่**บอร์ด** กด **USER BTN 1** หลายครั้ง ดูไฟเลื่อน

<img src="../../slides/img/steps9/s03/act1b-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 ปุ่ม USER BTN1 (SW2) บน Eva Kit" width="720">

- **ควรเห็น:** ท่าที่ 1 ไฟวิ่งทีละดวง ท่าที่ 3 กดค้าง 1 ครั้ง ตัวนับขึ้น 1
- **บอร์ดมีปัญหา:** กด **Run on Emulator** แล้วกด **USER BTN 1** ในแผง **HW** ตัวอย่างนี้ไม่พิมพ์อะไรใน TERMINAL ผลอยู่ที่จอและไฟ
- **ผ่านเมื่อ:** กดค้าง 1 ครั้งตัวนับขึ้น 1 ไม่ใช่หลายสิบ และหลังแก้ ทุกการกดไฟเลื่อนไปดวงถัดไป (บนบอร์ด หรือในแผง **HW** ของ Emulator)
- **ติดขัด:** ไม่รู้จะเลื่อน `cur` อย่างไร ใช้ `cur = (cur + 1) % n_leds`

### กิจกรรม 2 จอสั่งของจริง และของจริงขึ้นจอ (LVGL ขั้น 2)
- **เป้า:** ให้ event จากจอสั่ง LED จริง และให้ปุ่มกับแถบสัมผัสจริงขึ้นจอ ใช้แค่คำสั่งของโมดูล `ui` ที่รันได้จริงบน Eva Kit จอนี้เป็น L3 หน้าอุปกรณ์เดียว
- **ใช้จริง:** ปุ่มบนจอสั่งไฟหน้าเครื่อง และไฟสถานะบนจอที่ตามปุ่มจริง
- **ทายก่อนรัน:** แตะปุ่ม ON บนจอ ไฟดวงไหนติด และโปรแกรมรู้ได้อย่างไรว่ามีคนแตะ
- **ทำ:**

**จอสั่งไฟ**

1. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
2. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `HW LED Control`
3. ใน **BENTO IDE** คลิกการ์ด **ปุ่มและสไลเดอร์คุมไฟจริง (HW LED Control, Eva Kit)**
4. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง

<img src="../../slides/img/steps9/s03/act2a-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" width="720">

5. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
6. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
7. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
8. ที่**จอ** แตะ **ON** ดูไฟจริงติด
9. ที่**จอ** แตะ **OFF** ดูไฟจริงดับ
10. ที่**จอ** เลื่อนแถบ ดูไฟจริงหรี่ตาม

<img src="../../slides/img/steps9/s03/act2a-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 ปุ่ม ON เลข 9 ปุ่ม OFF เลข 10 แถบเลื่อน" width="720">

**ปุ่มจริงขึ้นจอ**

1. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
2. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `HW Button Status`
3. ใน **BENTO IDE** คลิกการ์ด **สถานะปุ่มจริงบนจอ (HW Button Status, Eva Kit)**
4. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง

<img src="../../slides/img/steps9/s03/act2b-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" width="720">

5. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
6. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
7. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
<img src="../../slides/img/steps9/s03/act2b-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful" width="720">

8. ที่**บอร์ด** กด **USER BTN 1** ดูป้าย **PRESSED / Released**
9. ที่**บอร์ด** แตะแผ่น CAPSENSE (บนจอชื่อ CapSense BTN0) ดูป้าย **PRESSED / Released**

<img src="../../slides/img/steps9/s03/act2b-3.webp" alt="เลข 8 ปุ่ม USER BTN1 (SW2) บน Eva Kit ตัวอักษร A จอ (BENTO Emulator) ป้าย USER Button 1 ขึ้น PRESSED เลข 9 แผ่น CAPSENSE BTN0 ตัวอักษร B ป้าย CapSense BTN0 ขึ้น PRESSED" width="720">

**อ่านโค้ด**

1. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
2. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `HW LED Control`
3. ใน **BENTO IDE** คลิกการ์ด **ปุ่มและสไลเดอร์คุมไฟจริง (HW LED Control, Eva Kit)**
4. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง

<img src="../../slides/img/steps9/s03/act2c-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" width="720">

5. ใน **BENTO IDE** หาบรรทัด 138–143: รับ `clicked` และ `value_changed` จาก `ui.poll()`
6. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
7. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `HW Button Status`
8. ใน **BENTO IDE** คลิกการ์ด **สถานะปุ่มจริงบนจอ (HW Button Status, Eva Kit)**

<img src="../../slides/img/steps9/s03/act2c-2.webp" alt="เลข 5 บรรทัดรับ event เลข 6 ปุ่ม Examples เลข 7 ช่อง Search examples เลข 8 การ์ดของตัวอย่าง" width="720">

9. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง
10. ใน **BENTO IDE** หาบรรทัด 125–126: อ่านปุ่มทุกรอบ แล้วแก้จอเฉพาะตอนค่าเปลี่ยน

<img src="../../slides/img/steps9/s03/act2c-3.webp" alt="เลข 9 ปุ่ม Open in Python เลข 10 บรรทัดอ่านปุ่ม" width="720">

**ทำเอง: เทียบสองไฟล์**

1. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
2. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `CapSense Hardware`
3. ใน **BENTO IDE** คลิกการ์ด **ปุ่มสัมผัสจริงคุมไฟ (CapSense Hardware, Eva Kit)**
4. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง

<img src="../../slides/img/steps9/s03/act2d-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" width="720">

5. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
6. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
7. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
8. ที่**บอร์ด** ลากแถบสัมผัส แล้วปล่อยนิ้ว จดว่าไฟทำอย่างไร

<img src="../../slides/img/steps9/s03/act2d-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 โซนสัมผัส CAPSENSE บน Eva Kit" width="720">

9. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
10. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `CapSense dimmer`
11. ใน **BENTO IDE** คลิกการ์ด **สไลเดอร์สัมผัสหรี่ไฟ (CapSense dimmer)**
12. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง

<img src="../../slides/img/steps9/s03/act2d-3.webp" alt="เลข 9 ปุ่ม Examples เลข 10 ช่อง Search examples เลข 11 การ์ดของตัวอย่าง เลข 12 ปุ่ม Open in Python" width="720">

13. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
14. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
15. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**

<img src="../../slides/img/steps9/s03/act2d-4.webp" alt="เลข 13 ปุ่ม Program to Device เลข 14 ปุ่ม Replace เลข 15 ปุ่ม OK ใต้ Upload Successful" width="720">

16. ที่**บอร์ด** ลากแบบเดียวกัน แล้วปล่อยนิ้ว
17. ใน **BENTO IDE** เลื่อนไปบรรทัด 166 `led.hold(…)` บรรทัดนี้ทำให้ไฟค้างตามค่า

<img src="../../slides/img/steps9/s03/act2d-5.webp" alt="เลข 16 โซนสัมผัส CAPSENSE บน Eva Kit เลข 17 โค้ดของ capsense dimmer" width="720">

- **ควรเห็น:** แตะจอแล้วไฟจริงติด กดปุ่มจริงแล้วป้ายบนจอเปลี่ยน
- **ผ่านเมื่อ:** ชี้ได้ว่าบรรทัดไหนรับ event จากจอ บรรทัดไหนอ่านของจริงขึ้นจอ และอธิบายผลการปล่อยนิ้วของสองไฟล์ได้
- **ติดขัด:** ไฟติดผิดดวง ให้เลือกดวงจากชื่อ ไม่ใช่จากเลข ดวงที่ชื่อ RGB_RED บน Eva เป็นสีน้ำเงิน จอหยุดรับปุ่มเพราะตัวอย่างรันครบเวลาแล้ว ให้กด **Program to Device** ใหม่ (บอร์ดมีปัญหา: กด **Run on Emulator** ใหม่)
- **อยากเห็นสองทางบนจอเดียว:** ลอง [`aiot-lvgl-sec2-eva-ex09-hw-gpio-dashboard`](https://ide.bentoedge.com/?example=aiot-lvgl-sec2-eva-ex09-hw-gpio-dashboard&board=ifx.psoc_edge_e84.eval_epc2)
- **ย้ายมาจากกิจกรรมเดิม:** ขั้นหมุนลูกบิดและตั้ง `DEAD_PCT = 0` อยู่ในหน้า "ลองเล่น 2 ลูกบิดคือเลขที่สั่นตลอด" ของสไลด์แล้ว (แก้บรรทัด 35 เป็น `DEAD_PCT = 0` กด **Program to Device** อีกครั้ง (บอร์ดมีปัญหา: **Run on Emulator**) แล้วเทียบ "รายงานจริง" ตอน `DEAD_PCT = 2.0` กับ `0` ตอนมือไม่ได้แตะ)

### กิจกรรม 3 วัดเสียงห้อง และจับเวลาลูปที่เดินช้า
- **เป้า:** อ่านเสียงเป็นตัวเลขเดียว และเห็นว่า `sleep_ms()` แปลว่า "หลับอย่างน้อยเท่านี้" ไม่ใช่ "รอบละเท่านี้"
- **ใช้จริง:** เครื่องวัดเสียงโรงงาน และปุ่มหยุดฉุกเฉินที่ลูปหลับจนไม่ตอบ
- **ทายก่อนรัน:** ห้องเงียบของโต๊ะเรากับโต๊ะข้าง ๆ ได้เลขเท่ากันไหม
- **ทำ:**

**ไฟล์ที่ 1 วัดเสียงห้อง (วัดห้องได้บนบอร์ดเท่านั้น)**

1. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
2. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `Sound level meter`
3. ใน **BENTO IDE** คลิกการ์ด **เครื่องวัดระดับเสียงในห้อง (Sound level meter)**
4. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง

<img src="../../slides/img/steps9/s03/act3a-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" width="720">

5. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
6. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
7. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
8. ที่**จอ** ทั้งโต๊ะเงียบ 10 วินาที จดระดับที่เห็นบ่อยสุด ทำ 3 ครั้งเอาค่าสูงสุด

<img src="../../slides/img/steps9/s03/act3a-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 ระดับเสียงห้องเงียบ" width="720">

9. ที่**จอ** จดระดับตอนพูดปกติ และตอนตบมือ
10. ใน **BENTO IDE** บรรทัด 26 แก้ `QUIET = 35` เป็นค่าห้องเงียบของโต๊ะ บวกเผื่อเล็กน้อย
11. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน

<img src="../../slides/img/steps9/s03/act3a-3.webp" alt="เลข 9 ระดับเสียงตอนพูด เลข 10 บรรทัด QUIET เลข 11 ปุ่ม Program to Device" width="720">

12. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
13. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**

<img src="../../slides/img/steps9/s03/act3a-4.webp" alt="เลข 12 ปุ่ม Replace เลข 13 ปุ่ม OK ใต้ Upload Successful" width="720">

**ไฟล์ที่ 2 จับเวลาลูป**

1. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
2. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `ticks_ms`
3. ใน **BENTO IDE** คลิกการ์ด **คาบ 01 · 07. ticks_ms กับคาบจริงของลูป**
4. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง

<img src="../../slides/img/steps9/s03/act3b-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" width="720">

5. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
6. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
7. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
8. ที่**จอ** ดู **ช้าสะสม** ท่าที่ 1 กับท่าที่ 2

<img src="../../slides/img/steps9/s03/act3b-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 ช้าสะสม" width="720">

9. ใน **BENTO IDE** บรรทัด 18 แก้ `SWITCH_AT = 20` เป็น `SWITCH_AT = 41` (ไม่เปลี่ยนท่า) แล้วจดคำทำนายช้าสะสมก่อนรัน
10. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
11. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**

<img src="../../slides/img/steps9/s03/act3b-3.webp" alt="เลข 9 บรรทัด SWITCH_AT เลข 10 ปุ่ม Program to Device เลข 11 ปุ่ม Replace" width="720">

12. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
13. ที่**จอ** จดช้าสะสมตอนจบ เทียบกับที่ทำนาย

<img src="../../slides/img/steps9/s03/act3b-4.webp" alt="เลข 12 ปุ่ม OK ใต้ Upload Successful เลข 13 ช้าสะสมตอนจบ" width="720">

  | | เงียบ | พูดปกติ | ตบมือ | ช้าสะสมที่ทำนาย | ช้าสะสมจริง |
  |---|---|---|---|---|---|
  | บอร์ดของฉัน | | | | | |

- **ควรเห็น:** แถบและเลข 0–100 ขยับตามเสียง เงียบแล้วตกลงเอง ช้าสะสมท่าที่ 1 โตทุกรอบ ท่าที่ 2 หยุดโต
- **บอร์ดมีปัญหา:** ไฟล์แรกกด **Run on Emulator** แล้วหมุน **POTEN** แทนเสียง (เกินครึ่ง = ดัง) ใช้ฝึกขั้น 2–4 เท่านั้น เลขนี้ไม่ใช่เสียงห้อง เอาไปเทียบกับโต๊ะอื่นไม่ได้ ข้อ 3 ให้ลองเกณฑ์อื่นแล้วดูว่าต้องหมุน POTEN ถึงไหนป้ายจึงเปลี่ยน ไฟล์ที่สองไม่ใช้เซนเซอร์ รันใน Emulator ได้เลย ตัวเลขช้าสะสมอาจต่างจากบอร์ด จดว่าได้จากที่ไหน ถ้า TERMINAL ไม่มีบรรทัดแรก ๆ ที่โปรแกรมพิมพ์ (ช่วงหลัง Restarted MicroPython อาจหาย) ให้ดูที่จอบอร์ด หรือกด Ctrl+C แล้ว Run ซ้ำ
- **ผ่านเมื่อ:** ป้ายสลับระหว่าง "ห้องเงียบ" กับ "มีเสียง" ได้ถูกตามเสียงของโต๊ะตัวเอง (บอร์ด) หรือตามเกณฑ์ที่ตั้งเมื่อหมุน POTEN (Emulator) และตารางช้าสะสมมีทั้งค่าที่ทำนายกับค่าจริง พร้อมจดว่าได้จากบอร์ดหรือ Emulator
- **ติดขัด:** ทำนายไม่ออก ช้าสะสมราว ส่วนเกินต่อรอบ × จำนวนรอบ ดูคำใบ้ท้ายไฟล์

### กิจกรรม 4 กดปุ่มระหว่างลูปส่งข้อมูล และจัดสถานะ 3 ระดับ
- **เป้า:** ทำสองงานที่รอบเวลาต่างกันในลูปเดียวโดยไม่พลาดการกดปุ่ม และแยก "ค่าที่วัด" ออกจาก "สถานะที่ตัดสิน"
- **ใช้จริง:** ป้ายเตือนเหลือง/แดงของห้องเซิร์ฟเวอร์ ต่อยอดภารกิจ Scene `room_hot` (ห้องร้อนเกิน 30 °C ต้องเตือน) ทำต่อในหัวข้อภารกิจ My Room ถัดไป
- **ทำ:**

**ลูปหลับนาน ปุ่มหายไหม**

1. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
2. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `ส่งทุก 5 วิ`
3. ใน **BENTO IDE** คลิกการ์ด **คาบ 10 · 05. ส่งทุก 5 วิ โดยไม่หยุดฟังคำสั่ง**
4. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง

<img src="../../slides/img/steps9/s03/act4a-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" width="720">

5. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
6. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
7. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
8. ที่**บอร์ด** กด **USER BTN 1** 10 ครั้งระหว่างรอ จด **รับได้ __ ครั้ง**

<img src="../../slides/img/steps9/s03/act4a-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 ปุ่ม USER BTN1 (SW2) บน Eva Kit" width="720">

9. ใน **BENTO IDE** บรรทัด 38 แก้ `LOOP_MS = 100` เป็น `LOOP_MS = 5000`
10. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
11. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**

<img src="../../slides/img/steps9/s03/act4a-3.webp" alt="เลข 9 บรรทัด LOOP_MS เลข 10 ปุ่ม Program to Device เลข 11 ปุ่ม Replace" width="720">

12. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
13. ที่**บอร์ด** กด 10 ครั้งเท่าเดิม จดแล้วไปต่อ ไม่ต้องรอจบ

<img src="../../slides/img/steps9/s03/act4a-4.webp" alt="เลข 12 ปุ่ม OK ใต้ Upload Successful เลข 13 ปุ่ม USER BTN1 (SW2) บน Eva Kit และจอตอน LOOP_MS = 5000 รับ 0 จาก 10 ครั้ง" width="720">

**สลับลำดับเงื่อนไข**

1. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
2. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `เครื่องสถานะ`
3. ใน **BENTO IDE** คลิกการ์ด **Capstone · คาบ 12 · 01. เครื่องสถานะ OK / WARN / ALERT**
4. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง

<img src="../../slides/img/steps9/s03/act4b-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" width="720">

5. ใน **BENTO IDE** ลากเลือกบรรทัด 37–38 (`if value > WARN_LIMIT:` กับ `return "WARN"`)
6. ใน **BENTO IDE** กด **Ctrl+X** (Mac **⌘X**) ตัดสองบรรทัดนั้น
7. ใน **BENTO IDE** คลิกหน้าคำว่า `if` ของบรรทัด 35 กด **Ctrl+V** (Mac **⌘V**) แล้วจัดเยื้องให้ตรงบรรทัดอื่น
8. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน

<img src="../../slides/img/steps9/s03/act4b-2.webp" alt="เลข 5 บรรทัด 37 ถึง 38 เลข 6 ตัดสองบรรทัด เลข 7 บรรทัด 35 เลข 8 ปุ่ม Program to Device" width="720">

9. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
10. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
11. ที่**จอ** รอจนกราฟถึงจุดสูงสุด ดูว่าป้ายขึ้น **ALERT** ไหม
12. ใน **BENTO IDE** กด **Ctrl+Z** (Mac **⌘Z**) จนบรรทัดกลับที่เดิม

<img src="../../slides/img/steps9/s03/act4b-3.webp" alt="เลข 9 ปุ่ม Replace เลข 10 ปุ่ม OK ใต้ Upload Successful เลข 11 ป้ายสถานะ เลข 12 ย้อนกลับ" width="720">

  | LOOP_MS | กดไป | บอร์ดรับได้ |
  |---|---|---|
  | 100 | 10 | |
  | 5000 | 10 | |

- **ควรเห็น:** `LOOP_MS = 100` รับการกดเกือบทุกครั้ง `5000` รับน้อยลงมาก ป้ายสถานะเปลี่ยน OK → WARN → ALERT ตามกราฟ (ตอนสลับลำดับเงื่อนไข จะไม่ขึ้น ALERT)
- **บอร์ดมีปัญหา:** กด **Run on Emulator** แล้วกด **USER BTN 1** ในแผง **HW** 10 ครั้ง (ไฟล์สองใช้ค่าจำลองในโค้ดอยู่แล้ว) ถ้า TERMINAL ไม่มีบรรทัดแรก ๆ ที่โปรแกรมพิมพ์ (ช่วงหลัง Restarted MicroPython อาจหาย) ให้ดูที่จอบอร์ด หรือกด Ctrl+C แล้ว Run ซ้ำ
- **ผ่านเมื่อ:** ตารางมีเลขจริงสองแถว และบนจอ state machine ที่แก้ลำดับผิด ไม่เคยขึ้น ALERT แล้วแก้กลับให้ถูก
- **ติดขัด:** อ่านโค้ด timer ไม่ออก `t_last` เก็บว่าทำครั้งล่าสุดเมื่อไร ไม่ได้สั่งให้หลับ

### กิจกรรม 4 (ต่อ) ภารกิจ My Room: เปิดตัวอย่างที่ผูกกับภารกิจ แล้วอ่านผลที่การ์ดใน Scene
- **เป้า:** รันตัวอย่างที่ผูกกับภารกิจ แล้วอ่านผลที่การ์ดภารกิจใน Scene
- **ใช้จริง:** `room_hot` เทอร์โมสตัทที่ต้องไม่เตือนจากค่าเดียวที่กระโดด, `plant_water` แจ้งเตือนความชื้นดินในเรือนกระจกหรือต้นไม้ในออฟฟิศ และ `stuffy_air` เตือนเปิดหน้าต่างเมื่อ CO2 สูง
- **ทำ:** ทำทีละภารกิจ เริ่มจาก `room_hot`

**เตรียมห้องใน Scene**

1. บน **คอมพิวเตอร์** เปิดแอป **BENTO Scene** รอจนเห็นแถบบน
2. ใน **BENTO Scene** กด **เปลี่ยนระบบ**

<img src="../../slides/img/steps9/s03/room1-1.webp" alt="เลข 1 หน้าต่างแอป BENTO Scene เลข 2 ปุ่ม เปลี่ยนระบบ" width="720">

3. ใน **BENTO Scene** เลื่อนรายการ แล้วคลิก **ห้องของฉัน**
4. ใน **BENTO Scene** กดสวิตช์ **แผงช่าง** ที่แถบบน ปล่อยความเร็วไว้ที่ **×10**

<img src="../../slides/img/steps9/s03/room1-2.webp" alt="เลข 3 แถว ห้องของฉัน ในรายการเลือกระบบ เลข 4 ปุ่ม แผงช่าง" width="720">

**แชร์ Scene ก่อนจับคู่ (ทำครั้งเดียว ต่อจากขั้น 4):**

5. ใน **BENTO Scene** กดป้าย **เครื่องนี้เท่านั้น** บนแถบสถานะ (ป้ายขึ้น **แชร์แล้ว** อยู่แล้ว ข้ามขั้น 5–11)
6. ใน **BENTO Scene** กด **ตั้งรหัสลับแล้วแชร์ในเครือข่ายนี้**
7. ใน **BENTO Scene** ช่อง **รหัสลับ** พิมพ์อย่างน้อย 12 ตัวอักษร (อย่าใช้รหัสจริงของตัวเอง)
8. ใน **BENTO Scene** ช่อง **พิมพ์ซ้ำ** พิมพ์รหัสเดิม

<img src="../../slides/img/steps9/s03/room-share-1.webp" alt="เลข 5 ป้าย เครื่องนี้เท่านั้น เลข 6 ปุ่มตั้งรหัสลับแล้วแชร์ เลข 7 ช่องรหัสลับ เลข 8 ช่องพิมพ์ซ้ำ" width="720">

9. ใน **BENTO Scene** กด **ตั้งรหัสลับและล็อกเลย**
> **จากนี้ Emulator ต้องจับคู่ BENTO IDE ก่อน** · BENTO IDE จำการจับคู่ครั้งล่าสุดเท่านั้น เปลี่ยนไปใช้อีกระบบ หรือกลับมาจากระบบอื่นที่จับคู่ไว้ ให้จับคู่ใหม่ (ขั้นพร้อมภาพ: [คาบ 2](../../slides/esi-s02.html#45))

10. ใน **BENTO Scene** อ่านคำเตือน แล้วกด **แชร์ตอนนี้**
11. ใน **BENTO Scene** อ่านบรรทัด **แชร์แล้ว · เฉพาะที่จับคู่**

<img src="../../slides/img/steps9/s03/room-share-2.webp" alt="เลข 9 ปุ่มตั้งรหัสลับและล็อกเลย เลข 10 ปุ่มแชร์ตอนนี้ เลข 11 บรรทัดแชร์แล้ว" width="720">

**จับคู่ IDE กับ Scene:**

1. ใน **BENTO Scene** กดป้าย **แชร์แล้ว** ใต้แถบบน
2. ใน **BENTO Scene** กด **จับคู่ BENTO IDE**
3. ใน **BENTO Scene** แถว **IDE บนเครื่องนี้** กด **คัดลอก** (ข้อความนี้คือกุญแจเข้าห้อง ห้ามส่งต่อ)

<img src="../../slides/img/steps9/s03/room2-1.webp" alt="เลข 1 ป้าย แชร์แล้ว เลข 2 ปุ่ม จับคู่ BENTO IDE เลข 3 ปุ่ม คัดลอก แถว IDE บนเครื่องนี้" width="720">

4. ใน **BENTO IDE** กดปุ่ม **BENTO Scene** บนแถบเครื่องมือ
5. ใน **BENTO IDE** คลิกช่อง **QR text** แล้ววาง (**Ctrl+V** / **⌘V**)
6. ใน **BENTO IDE** กด **จับคู่ · Pair**

<img src="../../slides/img/steps9/s03/room2-2.webp" alt="เลข 4 ปุ่ม BENTO Scene เลข 5 ช่อง QR text เลข 6 ปุ่ม จับคู่" width="720">

**รันแล้วอ่านผล**

1. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
2. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `หน้าต่างยามเย็น`
3. ใน **BENTO IDE** คลิกการ์ด **Smart HMI: หน้าต่างยามเย็น**
4. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง

<img src="../../slides/img/steps9/s03/room3-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" width="720">

5. ใน **BENTO IDE** กด **▶ Run on Emulator** <!-- emu-ok: ภารกิจตัดสินบน Emulator -->
6. ใน **Chrome** หน้าต่าง **Access other apps and services on this device** กด **Allow**
7. ใน **BENTO Scene** แผงล่างขวา กดแท็บ **ภารกิจ**

<img src="../../slides/img/steps9/s03/room3-2.webp" alt="เลข 5 ปุ่ม รันบน Emulator เลข 6 ปุ่ม Allow ในหน้าต่างขออนุญาตของ Chrome เลข 7 แท็บ ภารกิจ ของ ห้องของฉัน" width="720">

8. ใน **BENTO Scene** การ์ด **ห้องร้อนเกิน 30 °C ต้องเตือน** กด **▷ เริ่ม** แล้วรอ
9. ใน **BENTO Scene** อ่านแถบผล (ที่ ×10 ใช้เวลาราว 1 นาที 12 วินาที)

<img src="../../slides/img/steps9/s03/room3-3.webp" alt="เลข 8 ปุ่ม เริ่ม ของการ์ด ห้องร้อนเกิน 30 °C เลข 9 แถบผล ผ่าน" width="720">

ภารกิจอีกสองข้อ ทำขั้นเดิม เปลี่ยนเป็นตัวอย่างและการ์ดภารกิจของแถวนั้นในตาราง

  | ภารกิจใน Scene | เปิดตัวอย่างนี้ | บอร์ดต้องรายงาน | ผลที่ Scene ตัดสิน |
  |---|---|---|---|
  | `room_hot` ห้องร้อนเกิน 30 °C ต้องเตือน | [`hmi-ambient-evening`](https://ide.bentoedge.com/?example=hmi-ambient-evening) | `room_too_hot` | ผ่าน |
  | `plant_water` ต้นไม้ขาดน้ำ ต้องบอกให้รดน้ำ | [`hmi-ambient-nature-lake`](https://ide.bentoedge.com/?example=hmi-ambient-nature-lake) | `plant_dry` | ผ่าน |
  | `stuffy_air` CO2 เกิน 1200 ppm ต้องบอกให้เปิดหน้าต่าง | [`hmi-ambient-nature-lake`](https://ide.bentoedge.com/?example=hmi-ambient-nature-lake) | `co2_high` | ผ่าน |

- **ควรเห็น:** การ์ดของภารกิจนั้นขึ้น **ผ่าน**
- **บอร์ดมีปัญหา:** ไม่ต้องรอบอร์ด ทางนี้รันบน Emulator อยู่แล้ว
- ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 แล้วการ์ดของภารกิจนั้นขึ้นผ่าน
- **ติดขัด:** การ์ดไม่ขึ้นผ่าน ตรวจว่าเปิดตัวอย่างที่ตรงกับแถวในตาราง และยังไม่ได้แก้ข้อความในไฟล์

### งานรวม: ประกอบอุปกรณ์ภาคสนามตัวแรก ที่ฟังเสียงเครื่องจักร ตัดสิน เตือน และรอรับทราบ (ระดับ 5)
- **เป้า:** ประกอบทุกอย่างของวันนี้เป็นอุปกรณ์ภาคสนามหนึ่งตัวที่หน้างานใช้ได้จริง
- **ใช้จริง:** เฝ้าเสียงมอเตอร์หรือปั๊มตอนไม่มีคนอยู่ ไฟล์ของคอร์ส `s03_field_watch.py` ต่อยอดจาก `aiot-s10-05-send-every-5s-still-listen` และ `aiot-s12-01-state-machine`

<img src="../../slides/img/steps/s03/s03-p26-gap.webp" alt="จองานรวมสามสถานะ" width="640">

ภาพ ① ใช้โค้ดตามไฟล์ ภาพ ② ③ ถ่ายหลังแก้ให้เกณฑ์ต่างจากลูกบิด POTEN

- **ทำ:**

**ก. คัดลอกไฟล์ของคอร์ส**

1. ใน **Chrome** เปิดลิงก์ [`s03_field_watch.py`](https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s03-eva-sense/examples/s03_field_watch.py) บน GitHub
2. ใน **Chrome** กดไอคอน **Copy raw file** ข้างปุ่ม Raw
3. ใน **BENTO IDE** กดแท็บ **Python**

<img src="../../slides/img/steps9/s03/copy-1.webp" alt="เลข 1 ไฟล์ s03_field_watch.py บน GitHub เลข 2 ไอคอน Copy raw file เลข 3 แท็บ Python" width="720">

4. ใน **BENTO IDE** คลิกในตัวแก้โค้ด
5. ใน **BENTO IDE** กด **Ctrl+A** (Mac **⌘A**) เลือกทั้งไฟล์
6. ใน **BENTO IDE** กด **Ctrl+V** (Mac **⌘V**) วางทับ

<img src="../../slides/img/steps9/s03/copy-2.webp" alt="เลข 4 ตัวแก้โค้ด เลข 5 เลือกทั้งไฟล์ เลข 6 บรรทัด 1 หลังวาง" width="720">

**ข. ตั้งเลขโต๊ะ ส่งลงบอร์ด แล้วรับทราบการเตือน**

1. ใน **BENTO IDE** บรรทัด 21 แก้ `DEVICE_ID = "eva-00"` เป็นเลขโต๊ะ เช่น `"eva-07"`
2. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
3. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
4. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**

<img src="../../slides/img/steps9/s03/fw1-1.webp" alt="เลข 1 บรรทัด DEVICE_ID เลข 2 ปุ่ม Program to Device เลข 3 ปุ่ม Replace เลข 4 ปุ่ม OK ใต้ Upload Successful" width="720">

5. ที่**บอร์ด** หมุนลูกบิดตั้งเกณฑ์ ทำเสียงให้ขึ้น **เฝ้าดู** แล้ว **เตือน!**
6. ที่**บอร์ด** กดปุ่มที่จอบอกในบรรทัด **กด …** ไฟหยุดกะพริบ

<img src="../../slides/img/steps9/s03/fw1-2.webp" alt="เลข 5 ลูกบิด POTEN บน Eva Kit เลข 6 ปุ่ม USER BTN1 (SW2) บน Eva Kit" width="720">

**ค. เทียบ HYST 0 กับ 5**

1. ใน **BENTO IDE** บรรทัด 24 แก้ `HYST = 5` เป็น `HYST = 0`
2. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
3. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
4. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**

<img src="../../slides/img/steps9/s03/fw2-1.webp" alt="เลข 1 บรรทัด HYST เลข 2 ปุ่ม Program to Device เลข 3 ปุ่ม Replace เลข 4 ปุ่ม OK ใต้ Upload Successful" width="720">

5. ที่**จอ** ทำให้ป้ายสลับ **ปกติ** กับ **เฝ้าดู** แล้วแตะปุ่ม **Console** สีเขียว
6. ที่**จอ** นับบรรทัด **ปกติ -&gt; เฝ้าดู** ใน 30 วินาที จดลงตาราง
7. ใน **BENTO IDE** แก้กลับเป็น `HYST = 5`
8. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน

<img src="../../slides/img/steps9/s03/fw2-2.webp" alt="เลข 5 จอที่ป้ายสลับ เลข 6 บรรทัดใน Console เลข 7 บรรทัด HYST เลข 8 ปุ่ม Program to Device" width="720">

9. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
10. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
11. ที่**จอ** นับซ้ำที่ตำแหน่งเดิม จดลงตาราง

<img src="../../slides/img/steps9/s03/fw2-3.webp" alt="เลข 9 ปุ่ม Replace เลข 10 ปุ่ม OK ใต้ Upload Successful เลข 11 นับซ้ำ" width="720">

**ง. เปลี่ยนเป็นวัดการสั่น** ฟังก์ชันที่ต้องวาง:

```python
def read_vibration():
    # ความเร่งที่ต่างจากแรงโน้มถ่วง 9.8 แปลงเป็น 0-100 (ตัวคูณ 20 ปรับได้)
    try:
        ax, ay, az, _, _, _ = sensors.bmi270.motion()
    except OSError:
        return 0
    g = (ax * ax + ay * ay + az * az) ** 0.5
    return min(100, int(abs(g - 9.8) * 20))
```

1. ใน **BENTO IDE** บรรทัด 142 แก้ `level = mic.level()` เป็น `level = read_vibration()`
2. ใน **BENTO IDE** ใต้บรรทัด 64 วางฟังก์ชัน `read_vibration` จากกล่องโค้ดด้านบน (ห้ามแตะส่วน 3)
3. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
4. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**

<img src="../../slides/img/steps9/s03/fw3-1.webp" alt="เลข 1 บรรทัด 142 เลข 2 บรรทัด 64 เลข 3 ปุ่ม Program to Device เลข 4 ปุ่ม Replace" width="720">

5. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
6. ที่**บอร์ด** เขย่าบอร์ดแทนการทำเสียง
7. ใน **BENTO IDE** บรรทัด 27 แก้ `DRAW_MS = 500` เป็น `DRAW_MS = 5000`
8. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน

<img src="../../slides/img/steps9/s03/fw3-2.webp" alt="เลข 5 ปุ่ม OK ใต้ Upload Successful เลข 6 บอร์ด Eva Kit เลข 7 บรรทัด DRAW_MS เลข 8 ปุ่ม Program to Device" width="720">

9. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
10. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
11. ที่**บอร์ด** กดปุ่มรับทราบ ดูว่ารับทันทีไหม แล้วบอกเหตุผล

<img src="../../slides/img/steps9/s03/fw3-3.webp" alt="เลข 9 ปุ่ม Replace เลข 10 ปุ่ม OK ใต้ Upload Successful เลข 11 ปุ่ม USER BTN1 (SW2) บน Eva Kit" width="720">

- **ควรเห็น:** หลังส่งลงบอร์ดในข้อ ข จอขึ้น "เฝ้าเครื่องด้วยเสียง" และ TERMINAL พิมพ์บรรทัด `{"id": ...}` ทุก 3 วินาทีโดยไม่มี error
- **บอร์ดมีปัญหา:** กด **Run on Emulator** แทน **Program to Device** ใส่ `#` หน้าบรรทัด 152 `warn_at = read_setpoint(warn_at)` เกณฑ์จะค้างที่ 50 / 70 แล้วใช้ POTEN เป็นเสียง ข้อ ง ใช้ **TILT** หรือ Shake ในแผง **HW** แทนการเขย่า ถ้า TERMINAL ไม่มีบรรทัดแรก ๆ ที่โปรแกรมพิมพ์ (ช่วงหลัง Restarted MicroPython อาจหาย) ให้ดูที่จอบอร์ด หรือกด Ctrl+C แล้ว Run ซ้ำ
- **ผ่านเมื่อ (บอร์ด ฉบับเต็ม):** โค้ชเห็นบนบอร์ดจริงครบ 3 อย่าง ① สามสถานะเปลี่ยนตามเสียงหรือการสั่นพร้อมไฟจริง ② กดปุ่มรับทราบแล้วไฟหยุดกะพริบ ③ ตาราง HYST 0 กับ 5 มีเลขจริง และนักกีฬาชี้ได้ว่าตอนเปลี่ยนเซนเซอร์ ส่วน 3) ไม่ได้ถูกแก้เลย
- **ผ่านเมื่อ (Emulator):** ① ป้ายเปลี่ยนครบสามสถานะตาม POTEN ② กด USER BTN 1 แล้วป้ายขึ้น (รับทราบ) ③ ตาราง HYST 0 กับ 5 นับจาก Console และเขียนว่าได้จาก Emulator และชี้ได้ว่าส่วน 3) ไม่ได้ถูกแก้
- **ติดขัด:** ใน Emulator สถานะค้างที่ ปกติ แปลว่ายังไม่ได้ใส่ `#` หน้าบรรทัด 152

### สนามของฉัน: เลือกเซนเซอร์ของ Eva Kit ที่แทนอุปกรณ์หน้างาน
- **เป้า:** รู้ว่าภารกิจตัดสินจากค่าอะไร และเซนเซอร์ตัวไหนบน Eva Kit แทนค่านั้นได้

**ทำ:** กลุ่ม A เปิด [`hmi-machine-control-scene-mid`](https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid) จากลิงก์ เป็นตัวอย่างเฉพาะ Dev Kit ค้นจาก Eva ไม่เจอ อ่านโค้ดและลองใน Emulator เท่านั้น ห้ามส่งลงบอร์ด Eva ตารางกลุ่มอยู่ในหน้า [สนามของฉัน](../../tracks/MY_SCENE_th.md)

1. ใน **BENTO IDE** การ์ดตัวอย่างของกลุ่ม (เปิดจากลิงก์ id ในตาราง สนามของฉัน) กด **Open in Python**
2. ใน **BENTO IDE** แผง **OUTLINE** เลื่อนลง คลิก `on_curtain_stop()` (กลุ่มอื่นใช้ `on_<id ภารกิจของกลุ่ม>()`)
3. ใน **BENTO IDE** อ่านบรรทัดใต้ `def` จดค่าที่ใช้ตัดสิน เช่น `L["lc"]` คือสถานะม่านแสง
4. ใน **BENTO IDE** กด **▶ Run on Emulator** <!-- emu-ok: ภารกิจสนามของฉันทำบน Emulator -->

<img src="../../slides/img/steps9/s03/mine-1.webp" alt="เลข 1 ปุ่ม Open in Python เลข 2 on_curtain_stop ในแผง OUTLINE เลข 3 บรรทัด return เลข 4 ปุ่มรันบน Emulator" width="720">

5. ใน **BENTO Emulator** แผง **HW** ลองขยับตัวที่จะใช้แทน: ลูกบิด **POTEN** (A), **CAPSENSE** (B) หรือ **TILT** (C)
6. ใน **BENTO Scene** กด **เปลี่ยนระบบ** ที่แถบบน
7. ใน **BENTO Scene** เลื่อนรายการ คลิกแถวระบบของกลุ่มตามตาราง สนามของฉัน (ภาพคือแถว ฟาร์มผัก)
8. Scene ต้องเปิดระบบตรงกับตัวอย่าง · ถ้าจับคู่ครั้งล่าสุดไม่ใช่ระบบนี้: ถ้า Scene แชร์ให้บอร์ดอยู่แล้ว ไม่ต้องเปลี่ยนการเชื่อมต่อ จับคู่ได้เลย ถ้ายังไม่แชร์ ให้ตั้งเป็น **เครื่องนี้เท่านั้น** ก่อน › กด **จับคู่ BENTO IDE** › ปล่อย `SCENE_IP` ว่าง (ขั้นเต็มอยู่ในคาบ 1 กิจกรรม 1)
9. ไม่ต้องคัดลอกกล่อง 5 บรรทัด กล่องนี้ใช้กับบอร์ดจริง

<img src="../../slides/img/steps9/s03/mine-2.webp" alt="เลข 5 ลูกบิด POTEN เลข 6 ปุ่ม เปลี่ยนระบบ เลข 7 แถวระบบในรายการ เลข 8 หัวข้อวิธีต่อบอร์ดใหม่ เลข 9 กล่อง 5 บรรทัดสำหรับบอร์ดจริง ไม่ต้องคัดลอก" width="720">

10. ใน **BENTO IDE** ดูบรรทัด 1 ยังเป็น `SCENE_IP = ""` ไม่ต้องแก้
11. ไม่ต้องวาง 5 บรรทัด IDE ใส่ที่อยู่และพอร์ตให้เองตอนกด **Run on Emulator**
12. ใน **BENTO IDE** กด **▶ Run on Emulator** อีกครั้ง <!-- emu-ok: ภารกิจสนามของฉันทำบน Emulator -->
13. ใน **Chrome** หน้าต่าง **Access other apps and services on this device** กด **Allow**

ระหว่างจอขึ้น SIM ค่าใน `on_*()` มาจากตัวสร้างค่าจำลอง ขยับ POTEN ยังไม่เปลี่ยนค่า ทำขั้น 8–13 ก่อน

<img src="../../slides/img/steps9/s03/mine-3.webp" alt="เลข 10 และ 11 บรรทัดบนสุดของโค้ด (ภาพนี้ถ่ายตอนยังวาง 5 บรรทัด ตอนนี้ปล่อย SCENE_IP ว่างไว้) เลข 12 ปุ่มรันบน Emulator เลข 13 ปุ่ม Allow" width="720">

14. ใน **BENTO Scene** แผงล่างขวา กดแท็บ **ภารกิจ**
15. ใน **BENTO Scene** การ์ดภารกิจของกลุ่ม กด **▷ เริ่ม** แล้วรอ (ภาพเป็นการ์ดภารกิจห้อง)

<img src="../../slides/img/steps9/s03/mine-4.webp" alt="เลข 14 แท็บ ภารกิจ เลข 15 ปุ่ม เริ่ม" width="720">

ผลของภารกิจ โค้ชเฉลยบนจอ ตัวอย่างการ์ดที่ผ่านแล้ว:

<img src="../../slides/img/dots/s03/p45b-missions.webp" alt="แท็บ ภารกิจ ใน BENTO Scene การ์ดภารกิจขึ้น ผ่าน" width="640">

- **ผ่านเมื่อ:** ตาราง 3 ช่อง ค่าในโค้ด, อุปกรณ์จริงในหน้างาน และเซนเซอร์ Eva Kit ที่แทน พร้อมภาพแท็บภารกิจ
- **ติดขัด:** Emulator ยังขึ้น SIM แปลว่าเบราว์เซอร์นี้ยังไม่ได้จับคู่กับ Scene หรือยังไม่ได้กด Allow ใน Chrome ถ้าจับคู่ครั้งล่าสุดไม่ใช่ระบบนี้: ถ้า Scene แชร์ให้บอร์ดอยู่แล้ว ไม่ต้องเปลี่ยนการเชื่อมต่อ จับคู่ได้เลย ถ้ายังไม่แชร์ ให้ตั้งเป็น **เครื่องนี้เท่านั้น** ก่อน › กด **จับคู่ BENTO IDE** › ปล่อย `SCENE_IP` ว่าง (ขั้นเต็มอยู่ในคาบ 1 กิจกรรม 1)

**ต่อในสนามของฉัน 3 บรรทัด:**

1. ผสมจริง + จำลอง: เปิด Scene ระบบของสายตัวเอง เลือกการ์ดเซนเซอร์ 1 ตัวที่ค่าจาก Eva วันนี้แทนได้ แล้วเขียน 1 บรรทัด เช่น "ค่า … จาก Eva แทนเซนเซอร์ … (หน่วย …)" ขั้นเต็มอยู่คาบ 5 และหน้า [ผสมจริง + จำลอง](../../tracks/HYBRID_th.md)
2. คำถามสัมภาษณ์คนหน้างาน: "รู้ได้อย่างไรว่าเครื่อง ห้อง หรือคนผิดปกติ ใช้ตา หู หรือมือ" (ข้อ 5)
3. กราฟ flow rate: flow = ระดับที่เปลี่ยน ÷ เวลา ลองคิดจากระดับถังของ [`tiny-tank`](https://ide.bentoedge.com/?example=tiny-tank) แล้ววาดด้วย `ui.Chart`

### ความสามารถเพิ่มเติม (ไม่บังคับ) สำหรับคนที่ทำเสร็จก่อน
- **เพิ่มเติม A ยืนยัน N รอบก่อนเปลี่ยนสถานะ:** เปิด [`aiot-s12-02-confirm-n`](https://ide.bentoedge.com/?example=aiot-s12-02-confirm-n) แล้วเพิ่มการยืนยัน 3 รอบให้ `judge()` ของงานรวม ใช้จริง: ห้องร้อนต้องไม่เตือนเพราะค่าเดียวที่กระโดด (ภารกิจ Scene `room_hot` ทำจริงในหัวข้อภารกิจ My Room)
  - **ผ่านเมื่อ:** ตบมือครั้งเดียวไม่ทำให้ขึ้น "เตือน!" แต่เสียงดังต่อเนื่องยังเตือน
- **เพิ่มเติม B ตรวจการล้ม:** รัน [`aiot-s06-02-imu-fall-detection`](https://ide.bentoedge.com/?example=aiot-s06-02-imu-fall-detection) ปล่อยบอร์ดลงเบาะนุ่ม (บอร์ดมีปัญหา ใช้ **TILT** กับ Shake ในแผง **HW**) ใช้จริง: นาฬิกาเตือนผู้สูงอายุล้ม
  - **ผ่านเมื่อ:** อธิบายได้ว่าทำไมต้องตรวจสามขั้น "ตกอิสระ กระแทก และนิ่ง" ตามลำดับ ดูแรงกระแทกอย่างเดียวไม่พอ
- **เพิ่มเติม C เตือนฝุ่น PM2.5:** เปิด [`s03_pm25_alert.py`](examples/s03_pm25_alert.py) แล้ววางทับในแท็บ **Python** แบบเดียวกับงานรวม ลูกบิดแทนเซนเซอร์ฝุ่น ไฟล์จัดระดับ 1–5 ตามเกณฑ์ดัชนีคุณภาพอากาศของกรมควบคุมมลพิษ ชุดเดียวกับ [`hmi-environment-air-quality`](https://ide.bentoedge.com/?example=hmi-environment-air-quality) ทำแบบฝึกท้ายไฟล์ 3 ข้อ หมุนลูกบิดเริ่มจาก 0 เสมอ

  <img src="../../slides/img/dots/s03/p43-pm-dots.webp" alt="จอเตือนฝุ่น ค่าเฉลี่ยและระดับ" width="520">

  A `judge(avg, level)` ฝุ่นตอนนี้ / เฉลี่ย B `band_of(pm)` ป้ายระดับ (ลูกบิดครึ่งทาง = 75.0 มคก./ลบ.ม.)

  - เกณฑ์ PM2.5 เฉลี่ย 24 ชั่วโมง (มคก./ลบ.ม.): 0–15 ดีมาก, 15.1–25 ดี, 25.1–37.5 ปานกลาง, 37.6–75 เริ่มมีผลกระทบต่อสุขภาพ และเกิน 75 มีผลกระทบต่อสุขภาพ ไฟล์นี้ย่อเหลือ 30 วินาทีให้เห็นผลในห้อง
  - **ผ่านเมื่อ:** โค้ชเห็นบนบอร์ดจริงว่าหมุนลูกบิดจาก 0 ขึ้นสุดเร็ว ๆ แล้วระดับค่อย ๆ ไต่ขึ้นตามค่าเฉลี่ย ไม่กระโดดถึงระดับ 5 ทันที และนักกีฬาบอกได้ว่าค่าเฉลี่ยยาวช่วยอะไรและเสียอะไร พร้อมตาราง HYST 0 กับ 2 ที่มีเลขจริง

### ลองต่อเอง: ตัวอย่างเปิดโลกของคาบนี้ (ไม่บังคับ)
- [`aiot-s05-02-capsense-menu-wet-hand`](https://ide.bentoedge.com/?example=aiot-s05-02-capsense-menu-wet-hand&board=ifx.psoc_edge_e84.eval_epc2) เมนูสี่รายการที่เลื่อนด้วยปุ่มสัมผัสสองปุ่ม และตอบกลับทุกครั้งด้วยจอ ไฟ และเสียง ลองตอบว่า น้ำบนแผ่นสัมผัสทำให้เครื่องคิดว่ามีนิ้วแตะค้าง ไฟล์นี้รู้ได้อย่างไร
- [`aiot-lvgl-sec2-eva-ex09-hw-gpio-dashboard`](https://ide.bentoedge.com/?example=aiot-lvgl-sec2-eva-ex09-hw-gpio-dashboard&board=ifx.psoc_edge_e84.eval_epc2) แผงเดียวที่มีทั้งสองทาง ลองตอบว่าในลูปเดียว ไฟล์นี้ทำอะไรก่อนหลัง
- โจทย์คิดต่อ แสงเป็นบิต: ไฟเปิดแทน 1 ไฟปิดแทน 0 ถ้าบอร์ดหนึ่งกะพริบไฟเป็นจังหวะ อีกบอร์ดที่มีเซนเซอร์แสงจะถอดกลับเป็นข้อความได้อย่างไร ยังไม่มีตัวอย่างสำเร็จรูปใน IDE วาดแผนลงใบงานพอ

<a id="pre"></a>

## เตรียมตัวก่อนคาบ 3: ลองเล่น 1–3 ด้วย Emulator

<!-- emu-ok: ทำที่บ้าน ไม่มีบอร์ด -->
ทำที่บ้านก่อนคาบ ในห้องไม่สอนซ้ำ · ไม่มีบอร์ด: เปิดตัวอย่างตามขั้น แล้วกด **▶ Run on Emulator** แทนขั้น Connect, Program to Device, Replace และ Upload Successful · ที่บอร์ดและที่จอ = แผง **HW** และจอจำลอง <!-- emu-ok: ทำที่บ้าน -->

**ลองเล่น 1 ปุ่มเดียว (`button-press`)**

1. ใน **BENTO IDE** หน้า **Welcome** คลิกการ์ด **PSoC Edge Eval Kit** (ถ้าแถบล่างซ้ายขึ้นชื่อนี้แล้ว ข้ามขั้นนี้และขั้นถัดไป)
2. ใน **BENTO IDE** กด **×** มุมขวาบนของหน้า Welcome

> **เช็กก่อนต่อบอร์ด:** ที่จอบอร์ด หน้า Home › การ์ด **BENTO Playground** ถ้ายังมีโปรแกรมเก่ารันอยู่ ให้ลบก่อน
> - กดปุ่มถังขยะที่แถวบนของหน้า (ถ้าขึ้น **Tap again** ให้กดซ้ำ)
> - ถ้าโปรแกรมเต็มจอ ให้แตะมุมซ้ายบนของจอ › **Delete** › **Tap again**
>
> บอร์ดจะเริ่มใหม่เอง ถ้าข้ามขั้นนี้ TERMINAL จะขึ้น `[MQTT] Connecting to …` เองทั้งที่ยังไม่ได้รันอะไร

3. ใน **BENTO IDE** กด **Connect** มุมขวาบน (ถ้าขึ้น **Connected** แล้ว ข้ามไปขั้น Examples)
4. ใน **Chrome** หน้าต่างเลือกพอร์ต คลิกแถว **KitProg3 CMSIS-DAP**

<img src="../../slides/img/steps9/s03/play1-1.webp" alt="เลข 1 การ์ด PSoC Edge Eval Kit เลข 2 ปุ่มกากบาทปิดหน้า Welcome เลข 3 ปุ่ม Connect เลข 4 แถว KitProg3 CMSIS-DAP" width="720">

5. ใน **Chrome** กดปุ่ม **Connect** ของหน้าต่างนั้น
6. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
7. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `Button Press`
8. ใน **BENTO IDE** คลิกการ์ด **กดปุ่มแล้วไฟติด (Button Press Check)**

<img src="../../slides/img/steps9/s03/play1-2.webp" alt="เลข 5 ปุ่ม Connect ในหน้าต่างเลือกพอร์ต เลข 6 ปุ่ม Examples เลข 7 ช่อง Search examples เลข 8 การ์ดของตัวอย่าง" width="720">

9. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง
10. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
11. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
12. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**

<img src="../../slides/img/steps9/s03/play1-3.webp" alt="เลข 9 ปุ่ม Open in Python เลข 10 ปุ่ม Program to Device เลข 11 ปุ่ม Replace เลข 12 ปุ่ม OK ใต้ Upload Successful" width="720">

13. ที่**บอร์ด** กด **USER BTN 1** (SW2) ค้างไว้ ดูไฟ RGB แล้วปล่อย
14. ใน **BENTO IDE** หาบรรทัด 10–11 ที่เรียก `is_pressed()` แล้วคิดต่อ: ถ้าจะนับครั้ง ต้องจำค่าอะไรของรอบก่อน

<img src="../../slides/img/steps9/s03/play1-4.webp" alt="เลข 13 ปุ่ม USER BTN1 (SW2) บน Eva Kit เลข 14 บรรทัด 10 ถึง 11" width="720">

**ลองเล่น 2 ลูกบิด (`aiot-s05-03-pot-setpoint-deadband`)**

1. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
2. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `Pot setpoint`
3. ใน **BENTO IDE** คลิกการ์ด **ลูกบิดตั้งค่าพร้อมแถบตาย (Pot setpoint with dead-band)**
4. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง

<img src="../../slides/img/steps9/s03/play2-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" width="720">

5. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
6. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
7. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
8. ที่**บอร์ด** หมุน **POTEN** ช้า ๆ แล้วปล่อยมือ ดูเส้นค่าดิบกับเส้นขั้นบันได

<img src="../../slides/img/steps9/s03/play2-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 ลูกบิด POTEN บน Eva Kit" width="720">

9. ที่**จอ** จดบรรทัด **อ่าน __ ครั้ง / รายงาน __ ครั้ง**
10. ใน **BENTO IDE** บรรทัด 35 แก้ `DEAD_PCT = 2.0` เป็น `DEAD_PCT = 0`
11. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
12. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**

<img src="../../slides/img/steps9/s03/play2-3.webp" alt="เลข 9 บรรทัดนับจำนวนครั้ง เลข 10 บรรทัด DEAD_PCT เลข 11 ปุ่ม Program to Device เลข 12 ปุ่ม Replace" width="720">

13. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
14. ที่**จอ** ไม่แตะลูกบิด ดูจำนวน **รายงาน** อีกครั้ง

<img src="../../slides/img/steps9/s03/play2-4.webp" alt="เลข 13 ปุ่ม OK ใต้ Upload Successful เลข 14 จำนวนครั้งที่รายงาน" width="720">

**ลองเล่น 3 ลูปเดียว หลายงาน**

1. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
2. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `ticks_ms`
3. ใน **BENTO IDE** คลิกการ์ด **คาบ 01 · 07. ticks_ms กับคาบจริงของลูป**
4. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง

<img src="../../slides/img/steps9/s03/play3a-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" width="720">

5. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
6. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
7. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
8. ที่**จอ** ดูเลข **ช้าสะสม** ท่าที่ 1 (หลับ 200 ms ทุกรอบ) แล้วท่าที่ 2 (หักเวลางานก่อนหลับ)

<img src="../../slides/img/steps9/s03/play3a-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 จอช้าสะสม" width="720">

**ลองเล่น 3 ฟังปุ่มระหว่างรอ**

1. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
2. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `ส่งทุก 5 วิ`
3. ใน **BENTO IDE** คลิกการ์ด **คาบ 10 · 05. ส่งทุก 5 วิ โดยไม่หยุดฟังคำสั่ง**
4. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง

<img src="../../slides/img/steps9/s03/play3b-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" width="720">

5. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
6. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
7. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**

<img src="../../slides/img/steps9/s03/play3b-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful" width="720">

8. ที่**บอร์ด** กด **USER BTN 1** (SW2) ระหว่างรอส่ง
9. ที่**จอ** เทียบเลขรอบลูปกับเลขที่ส่งแล้ว

<img src="../../slides/img/steps9/s03/play3b-3.webp" alt="เลข 8 ปุ่ม USER BTN1 (SW2) บน Eva Kit เลข 9 เลขรอบลูปและเลขที่ส่ง" width="720">

## 5. Design Thinking สัปดาห์นี้

ขั้น **Empathize (ต่อ)** ใช้ใบงาน `design-thinking/dt-1-empathize_th.md`

- สัมภาษณ์คนหน้างานให้เสร็จก่อนคาบ 5 (ถ้ายังไม่ได้นัด นัดให้ได้ภายในสัปดาห์นี้)
- เพิ่มคำถาม 1 ข้อจากคาบนี้: "**ตอนนี้รู้ได้อย่างไรว่าเครื่อง/ห้อง/คนผิดปกติ ใช้ตา หู หรือมือ?**"
- คำตอบใช้เลือกว่า Eva Kit ควรใช้เซนเซอร์ตัวไหนแทนตา หู หรือมือของเขา
- จดคำพูดจริง ไม่จดชื่อหรือข้อมูลที่ระบุตัวคนได้

## 6. คลิปประจำสัปดาห์ (ส่งก่อนคาบถัดไป)

**คลิปความรู้** คาบนี้ตั้งอยู่บนเทคนิคเขียน MicroPython สำหรับบอร์ด เช่น ขอบขาลง timer ในลูป และเครื่องสถานะ ซึ่งหลายคนยังไม่เคยเรียน

โค้ชสุ่มหัวข้อให้คุณ 1 ข้อจากตารางนี้ แล้วประกาศผลให้ทั้งห้อง รวมคุณ 2–3 คนจะได้หัวข้อเดียวกัน แต่ละคนยกตัวอย่างจากหน้างานของตัวเอง คลิปจึงไม่ซ้ำกัน

| หัวข้อ | อธิบายอะไร | อ่านที่ |
|---|---|---|
| **a1** ปุ่มกับลูกบิด: edge detection และเผื่อ deadband | ทำไมกดค้างครั้งเดียวต้องนับเป็นหนึ่ง และทำไมลูกบิดที่สั่นตลอดต้องมี deadband ก่อนส่งค่า | สไลด์ "ปุ่มเดียว อ่านได้ 3 แบบ" และ "ลูกบิดคือเลขที่สั่นตลอด", `aiot-s01-11-lights-and-a-button` และ `aiot-s05-03-pot-setpoint-deadband` |
| **a2** ลูปเดียว หลาย timer | ทำไมใช้ time.ticks_ms() กับ time.ticks_diff() แทน sleep ยาว และสองงานที่รอบเวลาต่างกันอยู่ในลูปเดียวโดยไม่พลาดการกดปุ่มได้อย่างไร | สไลด์ "ลูปเดียว หลายงาน: เช็กเวลา ไม่ sleep รอ", `aiot-s01-07-ticks-and-beat` และ `aiot-s10-05-send-every-5s-still-listen` |
| **a3** แยกลอจิกตัดสินใจออกจากฮาร์ดแวร์: เครื่องสถานะกับ hysteresis | ทำไมฟังก์ชันตัดสินไม่แตะฮาร์ดแวร์ สามสถานะเปลี่ยนกันเมื่อไร และสองเกณฑ์กันไฟเตือนติดดับรัวได้อย่างไร | สไลด์ "แยกลอจิกตัดสินใจออกจากฮาร์ดแวร์" กับ "Hysteresis ใช้สองเกณฑ์" และ `aiot-s12-01-state-machine` |
| **a4** FreeRTOS: บอร์ดมีหลายงานเดินพร้อมกันอยู่แล้ว | เฟิร์มแวร์ของ Eva Kit มีงานอะไรเดินอยู่ โปรแกรม Python ของเราเป็นอีกงานหนึ่ง และลูปหลาย timer ที่ผลัดกันทำต่างจากตัวจัดตารางของ FreeRTOS อย่างไร | สไลด์ "สะพานไป FreeRTOS" และท่าที่ 1 กับท่าที่ 2 ใน `aiot-s01-07-ticks-and-beat` |
| **a5** ค่าเฉลี่ยกับค่าทันที: AQI ของไทยคิดจาก PM2.5 อย่างไร | ทำไมดัชนีคุณภาพอากาศของไทยใช้ PM2.5 เฉลี่ย 24 ชั่วโมงแทนค่าทันที ห้าระดับแบ่งที่ค่าไหน และค่าเฉลี่ยยาวทำให้เตือนช้าลงเท่าไร | สไลด์ "ความสามารถเพิ่มเติม C: เตือนฝุ่น PM2.5", `examples/s03_pm25_alert.py` และ `hmi-environment-air-quality` |

เล่าหัวข้อที่ได้ให้เพื่อนฟัง 3 เรื่อง

1. **มันคืออะไร** อธิบายหัวข้อที่ได้ด้วยคำของคุณเอง
2. **มีประโยชน์อย่างไร** ใช้ทำอะไรในหน้างานหรือสายที่คุณสนใจ ยกตัวอย่างจริง 1 อย่าง
3. **เทคนิคง่าย ๆ ที่ช่วยให้เข้าใจ** เปรียบเทียบกับของใกล้ตัว วาดภาพ หรือวิธีจำที่คุณใช้เอง

- ยาวไม่เกิน 2:00 นาที · แนะนำแนวตั้ง 9:16 (แนวนอนก็ได้)
- ส่งที่ [space.bentoedge.com](https://space.bentoedge.com) ด้วยบัญชี @go.buu.ac.th (วิธีโพสต์: สไลด์คาบ 1 และ [clips/README_th.md](../../clips/README_th.md))
- สิ่งที่ห้ามมีในคลิปมีเท่านี้: รหัส Wi-Fi ความลับ (รหัสผ่าน PIN รหัสจับคู่ รหัสกลุ่ม โทเคน) และข้อมูลส่วนตัวของคนอื่น
- กติกาเต็มและวิธีสุ่ม: [clips/README_th.md](../../clips/README_th.md)

## 7. ด่านของคาบ และสรุปท้ายคาบ (5 นาที)

**ด่าน 0 (กิจกรรม 0):** การ์ดบอร์ดจริงของฉันใน **Scene** ค่าเปลี่ยนตามมือ โชว์เพื่อน 1 คน

**ด่านของคาบ (โค้ชติ๊ก 3 ข้อ)**

- [ ] **ขอบ:** กดค้าง 1 ครั้ง ตัวนับขึ้น 1 และชี้บรรทัด `if down != was_down:` ได้ (กิจกรรม 1)
- [ ] **จอกับของจริง:** แตะจอแล้วไฟติด กดปุ่มจริงแล้วป้ายบนจอเปลี่ยน และชี้บรรทัดที่รับ event ได้ (กิจกรรม 2)
- [ ] **ลูปไม่หลับยาว:** ตาราง LOOP_MS 100 กับ 5000 มีเลขจริง และบอกได้ว่าทำไม 5000 พลาดการกด (กิจกรรม 4)

<img src="../../slides/img/dots/s03/p49-ex07.webp" alt="จอ ex07 ปุ่มจริงขับป้ายบนจอ" width="640">

ข้อจอกับของจริง: ② ป้าย USER Button 1 บนจอขึ้น PRESSED ตอนกดปุ่มจริง

**แฟ้มหลักฐาน 3 ชิ้น**

1. ภาพจองานรวม (Emulator หรือบอร์ด) ที่ป้ายขึ้น เฝ้าดู หรือ เตือน!
2. ตาราง LOOP_MS และตาราง HYST 0 กับ 5 พร้อมบอกว่าได้จากบอร์ดหรือ Emulator
3. คำอธิบาย 2 บรรทัดว่าทำไมสองเกณฑ์สลับน้อยกว่า

**ไปต่อ 1 ข้อ:** โค้ชเขียน 1 บรรทัดในแฟ้มหลักฐาน ว่าคาบหน้าควรลองอะไรเพิ่ม

**สรุปท้ายคาบ**


กิจกรรมที่ผ่าน (0–5), ความมั่นใจ (1–5), ติดตรงไหน 1 ประโยค และพรุ่งนี้จะลองอะไร

```
s03 | กิจกรรม _ | มั่นใจ _/5 | ติด: ____________ | ต่อไป: ____________
```

## 8. ติดขัด?

| อาการ | ลองทำ |
|---|---|
| กดปุ่มค้างครั้งเดียว ตัวนับขึ้นหลายสิบ | นับเฉพาะขอบ: จำค่ารอบก่อน (`was_down`) แล้วนับตอน `down and not was_down` |
| กดปุ่มแล้วบอร์ดไม่รู้ตัวบางครั้ง | มี `sleep` ยาวในลูป ให้แยกเป็นหลาย timer ด้วย `ticks_diff` |
| ชื่อปุ่มบนแผ่นวงจรไม่ตรงกับในโค้ด | ยึดชื่อจาก `btn.name()` เสมอ บน Eva `gpio.button(0).name()` คือ "USER Button 1" และ `gpio.button(1)` คือ "USER Button 2" ส่วนไฟ `gpio.led(0)`, `led(1)` และ `led(2)` ชื่อ LED1, LED2 และ RGB_RED (ดวงสุดท้ายต่อกับขาสีน้ำเงิน) |
| ชื่อไฟ `RGB_RED` แต่เห็นสีน้ำเงิน | ชื่อในเฟิร์มแวร์ไม่ตรงกับสีจริงบน Eva Kit ใช้ดวงที่มองเห็นได้ ไม่ต้องสนสี |
| `OSError` จาก `sensors.snapshot()` ช่วงแรก | หลังรีเซ็ตแกนเซนเซอร์ยังไม่พร้อมราว 13–16 วินาที ดัก `except OSError` แล้วลองรอบหน้า |
| `sensors.init()` ได้ `OSError` | บน Eva ไม่ต้องเรียก |
| ไมค์ขึ้นสูงตลอด | ห้องดัง ให้ลด `SENS` และตั้งเกณฑ์จากค่าห้องเงียบของโต๊ะตัวเอง |
| ลบเวลาด้วย `t2 - t1` แล้วได้เลขแปลก | ใช้ `time.ticks_diff(t2, t1)` เสมอ ตัวนับ ticks นับแล้ววนกลับ |
| `AttributeError` กับ `machine.PWM` หรือ `machine.ADC` | บอร์ดนี้ไม่มีสองตัวนั้น ใช้ `gpio.led().brightness()` หรือ `hold()` และ `sensors.snapshot()` แทน |
| เปิดตัวอย่างจากลิงก์ id ในใบงานแล้วส่งลงบอร์ดไม่ได้ | ลิงก์เปิด IDE แท็บใหม่ที่ยังไม่ได้ Connect ใช้ดูโค้ดหรือลองบน Emulator เท่านั้น ส่งลงบอร์ดให้เปิดผ่าน **Examples** ในแท็บที่ Connect ไว้ |
| `sensors.scan()` ได้ `OSError` | เฟิร์มแวร์ตั้งใจทำไว้ กันการแย่งบัสจนบอร์ดค้าง แกนจอ (CM55) อ่านเซนเซอร์ทุก 200 ms อยู่แล้ว ใช้ `sensors.snapshot()` แทน |
| ไม่เข้าใจว่าโค้ดกันกดค้างอย่างไร (กิจกรรม 1) | ดูบรรทัด `if down != was_down:` |
| ค่าดิบของลูกบิดขยับทั้งที่ไม่มีใครแตะ | เป็นเรื่องปกติ ลูกบิดเป็นเลข ADC ที่สั่นนิดหน่อยตลอด |
| ใช้ `slider() == 0` เช็กว่าปล่อยนิ้ว | อย่าเชื่อแบบนั้น ดูกับดักบนหัวไฟล์ `aiot-s05-01-capsense-dimmer` |
| ไม่แน่ใจว่าสลับลำดับ WARN กับ ALERT แล้วจะเกิดอะไร | อ่านกับดักบนหัวไฟล์ `aiot-s12-01-state-machine` |
| อยากรู้ว่า `read_vibration()` คิดการสั่นอย่างไร | อ่าน IMU ด้วย `sensors.bmi270.motion()` แบบเดียวกับ [`aiot-s07-01-imu-vibration-monitor`](https://ide.bentoedge.com/?example=aiot-s07-01-imu-vibration-monitor&board=ifx.psoc_edge_e84.eval_epc2) การสั่นคือขนาดความเร่งที่ต่างจากแรงโน้มถ่วง 9.8 แปลงเป็น 0–100 เปิดตัวอย่างนั้นดูวิธีคิด RMS |
| ระดับ PM2.5 กระโดดถึงระดับ 5 ทันที (เพิ่มเติม C) | เริ่มหมุนลูกบิดจาก 0 เสมอ ถ้าเริ่มที่ครึ่งทาง ค่า 75.0 อยู่ปลายระดับ 4 พอดี ค่าใหม่ค่าเดียวก็ข้ามเส้นแล้ว |
