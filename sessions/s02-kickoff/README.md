# คาบที่ 2 เปิดสนาม: บอร์ดสองตัวของเรา กับหน้างานจริงหนึ่งที่

- **หลักสูตร:** Embedded Systems Integration
- **คาบที่:** 2 จาก 15 ใช้เวลา 3 ชั่วโมง
- **อุปกรณ์:** BENTO IDE บนโน้ตบุ๊ก กับบอร์ดของเรา Eva Kit และ reTerminal (บอร์ดมีปัญหา: BENTO Emulator)
- **สไลด์:** [slides/esi-s02.html](../../slides/esi-s02.html)

<!-- glance -->
<img src="../../slides/img/ex/hmi-elder-care-scene-basic.webp" alt="ภาพหน้าจอของจริงที่เกี่ยวกับคาบนี้" width="560">

**ตอนจบคาบ เราจะได้:** จอ Smart HMI ตัวแรกรันบนบอร์ดของเรา และแผนที่สี่ชิ้นของหน้างานที่เราสนใจ

| ชอบลงมือก่อน | ชอบอ่านหลักก่อน | ชอบดูตัวอย่างก่อน |
|---|---|---|
| เริ่มที่กิจกรรม 1 ขั้น 2 หมุนลูกบิด ทำตามขั้นที่มีภาพ (บอร์ดมีปัญหา: กด Run on Emulator กับไฟล์เดียวกัน) | อ่านหน้า "สี่ชิ้นของระบบ" ในสไลด์ก่อน แล้วค่อยเริ่มกิจกรรม 1 | ดูภาพด้านบน แล้วบอกตัวเองว่าจอนี้ตอบคำถามอะไรให้คนหน้างาน |

ติดตรงไหนแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย
<!-- /glance -->

> หลักของคาบนี้: **สายโซ่ 4 ขั้น** เซนเซอร์ → Eva Kit → จอ → BENTO Scene ก่อนเขียนโค้ดให้รู้ก่อนว่าโปรแกรมของเรารันอยู่กล่องไหน

## ภารกิจของวันนี้

**เรื่องเดียวของวันนี้:** เซนเซอร์ของ Eva ขึ้นจอ แล้วต่อเป็นสายโซ่ถึง Scene

ทางหลักคือบอร์ดของเรา Eva Kit กด **Program to Device** และ reTerminal ใส่ BENTO PIN บอร์ดมีปัญหา: Run on Emulator (ภารกิจ ในข้อ 4 หมายถึงโจทย์ที่ BENTO Scene ตั้งให้บอร์ดตอบ)

| ภารกิจ | ทำอะไร (เครื่องมือ) | เห็นอะไรเมื่อเสร็จ | ใช้ได้จริงตรงไหน |
|---|---|---|---|
| 1 | จอคือต้นไม้ของ object: Hello World แล้วให้ลูกบิดขับเกจ และแตะแผ่นสัมผัส (ส่งลง Eva Kit บอร์ดมีปัญหา: BENTO Emulator) | เกจและตัวเลขบนจอขยับตามมือเรา | ปุ่มหมุนและแถบสัมผัสบนเครื่องใช้ไฟฟ้า |
| 2 | ตัวช่วยตั้งค่าของ Scene: หาว่าคาบ 1 ใช้แบบไหน (BENTO Scene) | ชี้การ์ด **Emulator บนเครื่องเดียวกัน** ได้ และรู้ว่าทำไม Eva ขึ้น SIM | เลือกวิธีต่อให้ถูกก่อนไปหน้างาน |
| 3 | จอบ้านพักผู้สูงอายุ จับคู่ reTerminal แล้วส่งลงจอ (บอร์ดมีปัญหา: Emulator) | เห็นป้าย SIM และบอกได้ว่าแปลว่าอะไร | จอหน้างานที่คนดูแลมองเห็นตลอด |
| 4 | หลังพัก: Emulator = บอร์ด ต่อเข้า Scene = หน้างาน แล้วให้ภารกิจตัดสิน (BENTO Scene แท็บ **ภารกิจ**) | ผ่าน ไม่ผ่าน หรือ ยังตัดสินไม่ได้ และรู้ว่าตัวเลขมาจากบอร์ดหรือ Scene จำลอง | โจทย์ที่หน้างานจำลองตั้งให้บอร์ดตอบ เช่น แรงดันสูงต้องเตือน |

## 1. เมื่อจบคาบ ทำอะไรได้

- **LO1** เปิดตัวอย่างจาก Example Explorer แล้วส่งลง Eva Kit ด้วย **Program to Device** ได้เอง (บอร์ดมีปัญหา: รันใน BENTO Emulator)
- **LO2** อธิบายได้ว่าหน้าจอคือต้นไม้ของ widget และลูปเปลี่ยนค่าของชิ้นเดิม (`arc.value(p)`) แทนการสร้างใหม่
- **LO3** เทียบจอตัวเลขดิบกับจอที่มีเกจ แล้วบอกได้ว่าลูกค้าจ่ายเงินให้จอไหน เพราะอะไร
- **LO4** ชี้การ์ด **Emulator บนเครื่องเดียวกัน** ในตัวช่วยตั้งค่าของ Scene และอธิบายว่าคำว่า SIM บนจอแปลว่าอะไร
- **LO5** วาดสายโซ่ 4 กล่องของหน้างานหนึ่งที่ที่ตัวเองสนใจ และนัดสัมภาษณ์คนหน้างานจริง 1 คน (Design Thinking ขั้น Empathize)

## 2. จังหวะ 3 ชั่วโมง (โค้ชกับนักกีฬา)

| เวลา | ช่วง | ใครทำอะไร |
|---|---|---|
| 0:00 | คลิปเพื่อน | โค้ชเปิดคลิปความรู้ของคาบ 1 จำนวน 2 คลิป แล้วถามคนในคลิป 1 คำถาม |
| 0:10 | เตรียมสนาม และด่าน 0 | ทุกคนทำข้อ 3 จนครบ แล้วโชว์เพื่อน 1 คนว่ากด Program to Device ส่งลง Eva Kit ได้ (บอร์ดมีปัญหา: กด Run on Emulator) |
| 0:25 | ปูพื้นก่อนลงมือ 4 ภาพ (โค้ชทำ 1 นาที ผู้เรียนลอง 3 นาที) | ① ต่อจากคาบ 1: ทายว่า `127.0.0.1` คือเครื่องไหน ② สี่ชิ้นของระบบ และสายโซ่ ③ หัวใจดวงเดียว: หาสี่จังหวะใน `hmi-ambient-evening` ④ จอคือต้นไม้ของ object |
| 0:45 | ลงมือ: กิจกรรม 1, หน้า "จอแย่ vs จอดี", กิจกรรม 2 และ 3 | ทำคนเดียว ติดเกิน 5 นาที อ่านกล่อง "ถ้าไม่เห็นแบบนี้" ท้ายหน้าก่อน (กิจกรรม 3 โค้ชแจ้ง BENTO PIN ให้ทีละคน) |
| 2:00 | พัก 10 นาที | |
| 2:10 | กิจกรรม 4 และงานรวม: สายโซ่ของหน้างานฉัน | ทำคนเดียว แล้วเล่าให้โค้ชฟัง 60 วินาที โค้ชติ๊กด่านของคาบ |
| 2:45 | เรื่องจากหน้างาน และสรุปท้ายคาบ | โค้ชเล่า 1 เรื่องจริงที่รู้ช้าแล้วเสียหาย ผู้เรียนบันทึก 1 บรรทัด แล้วทุกคนเลือกหัวข้อคลิปของตัวเอง ใครบอกโค้ชก่อนได้ก่อน |

## 3. เตรียมสนาม (ทำก่อนเริ่มกิจกรรม)

**กล่องที่ได้:** Eva Kit 1 ตัวและ reTerminal 1 ตัวต่อคน ถ้าบอร์ดมีปัญหา ใช้ Run on Emulator ก็เริ่มกิจกรรมได้

1. ใน **Chrome** หรือ Edge เปิด `https://ide.bentoedge.com/`
2. ใน **BENTO IDE** หน้าต่างข้อตกลง กด **ยอมรับ** (ขึ้นครั้งแรกครั้งเดียว)
3. ใน **BENTO IDE** หน้า Welcome คลิกการ์ด **PSoC Edge Eval Kit** (คือ Eva Kit ไม่ใช่การ์ดซ้ายสุด)
4. ใน **BENTO IDE** กด **×** มุมขวาบนของหน้า Welcome

<img src="../../slides/img/steps9/s02/prep.webp" alt="เลข 1 ช่องที่อยู่ของ Chrome เลข 2 ปุ่ม ยอมรับ ในข้อตกลง เลข 3 การ์ด PSoC Edge Eval Kit เลข 4 ปุ่มกากบาทปิดหน้า Welcome" width="720">

**ควรเห็น** หน้าเขียนโค้ด แถบล่างซ้ายมีคำว่า **PSoC Edge Eval Kit**

**ถ้าไม่เห็นแบบนี้:** ไม่เห็นหน้า Welcome กดปุ่ม **Welcome** ที่แถบบนสุด

1. ที่บอร์ด **Eva Kit** เสียบสาย USB-C เข้าช่อง **KitProg3 USB** (มุมซ้ายบน) อีกด้านเสียบโน้ตบุ๊ก
2. ใน **BENTO IDE** กด **Connect** มุมขวาบน
3. ใน **Chrome** หน้าต่างเลือกพอร์ต คลิกแถว **KitProg3 CMSIS-DAP**
4. ใน **Chrome** กดปุ่ม **Connect** ของหน้าต่างนั้น

<img src="../../slides/img/steps9/s02/connect.webp" alt="เลข 1 ช่อง KitProg3 USB บน Eva Kit (ภาพจากคู่มือ Infineon KIT_PSE84_EVAL) เลข 2 ปุ่ม Connect มุมขวาบน เลข 3 แถว KitProg3 CMSIS-DAP ในหน้าต่างเลือกพอร์ต เลข 4 ปุ่ม Connect ในหน้าต่างเลือกพอร์ต" width="720">

**ควรเห็น** ป้ายข้างปุ่ม Connect ขึ้น **Connected · PSoC Edge Eval Kit**

**ถ้าไม่เห็นแบบนี้:** บอร์ดมีปัญหา ใช้ **Run on Emulator** แทน · reTerminal ไม่ต้องกด Connect เสียบไฟแล้วรอหน้า BENTO · ถ้าโค้ชสั่ง Flash ทำตามขั้น Flash ในใบงาน

- [ ] จอ Eva Kit ต้องขึ้นหน้าหลัก "BENTO Make Anything." มีการ์ด **Sensor Dashboard**, **Controls**, **Edge AI** ปัดขวาจะเจอ **Wi-Fi Setting** และ **Playground**
- [ ] แตะการ์ด **Controls** แตะปุ่ม CAPSENSE ให้วงกลมเปลี่ยนจาก IDLE เป็น ACTIVE แล้วลากนิ้วบนสไลเดอร์ ถ้าไม่ขยับเลย แจ้งโค้ช
- [ ] ลงเฟิร์มแวร์ใหม่เฉพาะเมื่อโค้ชบอก ปุ่ม **Flash this board →** อยู่ในหน้า Welcome ขั้นอยู่ในหัวข้อ "ลงเฟิร์มแวร์ใหม่" ท้ายใบงานฉบับเว็บ
- [ ] reTerminal: เสียบไฟ รอหน้า BENTO ขึ้น
- [ ] ถ้า reTerminal ยังไม่ได้ตั้ง ทำตามหน้าตั้งค่าครั้งแรก (Wi-Fi วันเวลา)
- [ ] จดลงสมุด: ชื่อบอร์ดของฉันคือ `eva-<เลขโต๊ะ>` และ `ret-<เลขโต๊ะ>` (ใช้เลขโต๊ะ **ไม่ใช้ชื่อจริงหรือรหัสประจำตัว**)

### ของบน Eva Kit ที่จะได้เจอในค่ายฝึก (คาบ 2–5)

| ของบนบอร์ด | ในโค้ด | ตัวอย่างที่ใช้ |
|---|---|---|
| ไฟ LED หลายดวง | `gpio.led(n)` และ `gpio.num_leds()` | [`blink-led`](https://ide.bentoedge.com/?example=blink-led), [`aiot-s01-11-lights-and-a-button`](https://ide.bentoedge.com/?example=aiot-s01-11-lights-and-a-button) |
| ปุ่มผู้ใช้ 1 ปุ่ม (บนแผ่นวงจรพิมพ์ SW2) | `gpio.button(0)` ส่วนชื่อจริงให้ถาม `.name()` | [`button-press`](https://ide.bentoedge.com/?example=button-press) |
| เซนเซอร์ความเคลื่อนไหว BMI270 (IMU) | `sensors.snapshot()["bmi270"]` | [`aiot-s01-12-every-sense-at-once`](https://ide.bentoedge.com/?example=aiot-s01-12-every-sense-at-once) |
| แผ่นสัมผัส CapSense 2 ปุ่มและแถบเลื่อน | `sensors.snapshot()["capsense"]` | [`aiot-s05-01-capsense-dimmer`](https://ide.bentoedge.com/?example=aiot-s05-01-capsense-dimmer) |
| ลูกบิด (POTEN) | `sensors.snapshot()["pot"]` | [`aiot-s05-03-pot-setpoint-deadband`](https://ide.bentoedge.com/?example=aiot-s05-03-pot-setpoint-deadband) |
| ไมโครโฟน | `mic.start()` และ `mic.level()` | คาบ 3 และ 4 |
| จอสัมผัส 800x480 | `ui.*` | ทุกตัวอย่าง |

> **Eva Kit ไม่มีเซนเซอร์อุณหภูมิที่ Python อ่านได้** ตัวอย่างที่โชว์อุณหภูมิบน Eva ใช้ค่าจำลองและบอกบนจอว่าเป็นค่าจำลอง

## 4. กิจกรรมของวันนี้ (ทำคนเดียวได้ทุกกิจกรรม)

### ด่านของคาบ (โค้ชติ๊ก)

- **ด่าน 0 (ต้นคาบ):** โชว์เพื่อน 1 คนว่า BENTO IDE ของเราเปิดตัวอย่างแล้วกด **Program to Device** ส่งลง Eva Kit ได้ (บอร์ดมีปัญหา: กด **Run on Emulator**)
- [ ] **ด่าน 1** หมุนลูกบิดแล้วเกจบนจอขยับตาม และชี้บรรทัด `arc.value(p)` ในโค้ดได้ (กิจกรรม 1)
- [ ] **ด่าน 2** ชี้การ์ด **Emulator บนเครื่องเดียวกัน** ในตัวช่วยตั้งค่า แล้วบอกว่าทำไมคาบ 1 จอ Eva ขึ้น SIM (กิจกรรม 2)
- [ ] **ด่าน 3** แผ่นสายโซ่ 4 กล่องของหน้างานฉัน ทุกกล่องเขียนของจริง ไม่ใช่ "วัดค่า" ลอย ๆ (งานรวม)

### คำศัพท์ 5 คำของวันนี้

| คำ | ความหมาย |
|---|---|
| widget | ชิ้นหนึ่งบนจอ เช่น ป้าย เกจ ปุ่ม |
| screen (หน้าจอ) | รากของต้นไม้ ทุก widget อยู่ใต้หน้าจอ |
| parent (ตัวแม่) | ชิ้นที่ครอบชิ้นอื่น ตำแหน่งของลูกนับจากแม่ |
| event | สิ่งที่เกิดขึ้น เช่น แตะจอ ซึ่ง `ui.poll()` ส่งให้ลูปของเรา |
| SIM | ป้ายบอกว่าจอใช้ค่าจำลอง ยังไม่ได้รับค่าจาก Scene |

**เปิดตัวอย่างอย่างไร:** แต่ละกิจกรรมมีขั้นพร้อมภาพอยู่แล้ว ทำตามลำดับ ตัวอย่างที่ค้นใน **Examples** ได้ ให้เปิดในแท็บเดิมที่ต่อบอร์ดอยู่ ตัวอย่างที่ต้องเปิดจากลิงก์จะได้แท็บใหม่ที่ยังไม่ได้ Connect ถ้าวางโค้ดลงช่องแก้โค้ดตรง ๆ จะขึ้น `KeyError: picture 'mci_d0'` ให้เปิดใหม่ด้วย **Open in Python**

### ต่อจากคาบ 1: Emulator ขึ้น LIVE แต่ Eva ขึ้น SIM

1. ใน **BENTO IDE** ดูภาพนี้: บรรทัด `SCENE_IP` ของโปรแกรมถังน้ำคาบ 1 (ไม่ต้องเปิดไฟล์)
2. **จอ** Eva Kit ขึ้น **SIM** แต่ Emulator ขึ้น **LIVE** ทายว่า `127.0.0.1` บนบอร์ดคือเครื่องไหน จดไว้

<img src="../../slides/img/steps9/s02/predict.webp" alt="เลข 1 บรรทัด SCENE_IP ในโปรแกรมถังน้ำ เลข 2 จอ Eva Kit ถังน้ำที่ขึ้น SIM" width="720">

**ควรเห็น** บรรทัด `SCENE_IP` และคำทายที่จดไว้ (เฉลยในกิจกรรม 2)

**ถ้าไม่เห็นแบบนี้:** ไม่มีไฟล์ถังน้ำของคาบ 1 ขอไฟล์เฉลยจากโค้ช · ไม่ใส่รหัส Wi-Fi หรือรหัสผ่านจริงในไฟล์ที่จะแชร์

### หัวใจดวงเดียว: วัด → ตัดสิน → ทำ → โชว์ (จอหน้าต่างยามเย็น)

1. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
2. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `หน้าต่างยามเย็น`
3. ใน **BENTO IDE** คลิกการ์ด **Smart HMI: หน้าต่างยามเย็น**

<img src="../../slides/img/steps9/s02/heart-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง" width="720">

4. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง
5. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
6. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**

<img src="../../slides/img/steps9/s02/heart-2.webp" alt="เลข 4 ปุ่ม Open in Python เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace" width="720">

**ถ้าขึ้นกล่อง Replace the code in the editor?** กดปุ่มสีม่วง **Open …**

<img src="../../slides/img/steps9/s02/replace-box.webp" alt="กล่องถามว่าจะแทนโค้ดในช่องไหม ปุ่มสีม่วง Open" width="420">

7. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
8. ที่**จอ** Eva Kit แตะไอคอนโคมไฟ ดูคำว่า **ไฟ ปิด** เปลี่ยน
9. ใน **BENTO IDE** หา `while True:` ใกล้ท้ายไฟล์ จับคู่ `ui.poll()` `knob()` `set_lamp()` `put()` กับ วัด ตัดสิน ทำ โชว์

<img src="../../slides/img/steps9/s02/heart-3.webp" alt="เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 ปุ่มโคมไฟบนจอ เลข 9 ลูป while True ในโค้ด" width="720">

**ควรเห็น** ทั้งสี่อย่างอยู่ในลูปเดียว แตะหรือหมุนเมื่อไร รอบถัดไปก็เห็นผล

**ถ้าไม่เห็นแบบนี้:** บอร์ดมีปัญหา: **Run on Emulator** แล้วแตะโคมไฟบนจอจำลอง

### กิจกรรม 1 จอคือต้นไม้ของ object: Hello World แล้วให้ลูกบิดขับเกจ (LVGL ขั้น 1)
- **เป้า:** เห็นว่าจอคือต้นไม้ของ widget ที่มีหน้าจอเป็นราก และเซนเซอร์ของ Eva เปลี่ยนค่าของ widget เดิมตามมือเรา
- **แนวคิด:** โค้ด Python ของเราบนแกน CM33 ฝากคำสั่งให้งานวาดจอ (GFX) บนแกน CM55 ซึ่งเป็นงานเดียวที่แตะ LVGL เพราะ LVGL ให้หลายงานแตะพร้อมกันไม่ได้ โมดูล `ui` ที่เราใช้สร้าง widget และเปลี่ยนค่าได้ ส่วน style, flex/grid, timer และการเลือกฟอนต์ของ LVGL ตัวเต็มไม่มีใน `ui` เราเรียนเป็นแนวคิดในคาบหลัง
- **ขั้น 1 ทายก่อนรัน Hello World แล้วนับชิ้นบนจอ:**
1. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
2. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `Hello World`
3. ใน **BENTO IDE** คลิกการ์ด **01. Hello World**
4. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง

<img src="../../slides/img/steps9/s02/hello-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" width="720">

**ถ้าขึ้นกล่อง Replace the code in the editor?** กดปุ่มสีม่วง **Open …**

<img src="../../slides/img/steps9/s02/replace-box.webp" alt="กล่องถามว่าจะแทนโค้ดในช่องไหม ปุ่มสีม่วง Open" width="420">

5. ใน **BENTO IDE** **ทาย**: นับ `ui.Label(` ในโค้ด จดว่าจอจะมีข้อความกี่บรรทัด
6. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
7. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
8. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**

<img src="../../slides/img/steps9/s02/hello-2.webp" alt="เลข 5 บรรทัด ui.Label ในโค้ด เลข 6 ปุ่ม Program to Device เลข 7 ปุ่ม Replace เลข 8 ปุ่ม OK ใต้ Upload Successful" width="720">

9. ที่**จอ** Eva Kit นับข้อความ เทียบกับที่ทาย
10. ใน **BENTO IDE** บรรทัด 28 `t = "Hello BUU!"` ดับเบิลคลิกคำ **BUU**
11. ใน **BENTO IDE** พิมพ์ `Table 07` (เลขโต๊ะเรา) บรรทัดต้องเป็น `t = "Hello Table 07!"`
12. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน

<img src="../../slides/img/steps9/s02/hello-3.webp" alt="เลข 9 จอ Hello World เลข 10 บรรทัด Hello BUU ในโค้ด เลข 11 พิมพ์ทับคำที่เลือก เลข 12 ปุ่ม Program to Device" width="720">

13. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
14. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**

<img src="../../slides/img/steps9/s02/hello-4.webp" alt="เลข 13 ปุ่ม Replace เลข 14 ปุ่ม OK ใต้ Upload Successful" width="720">

**ควรเห็น** พื้นสีน้ำเงิน ข้อความหลายบรรทัด (ในโค้ดมี 6 ป้าย แต่แถบส้มท้ายตัวอย่างทับบรรทัดที่ 4 จอจึงเห็น 5 ข้อความ ให้นับเฉพาะป้ายก่อนลูป `ui.poll`) ข้อความกลางจอเปลี่ยนตามที่แก้ TERMINAL ขึ้น `ex01_hello_world: done - widgets stay on screen`

- **ขั้น 2 หมุนลูกบิดให้เกจบนจอขยับตาม:**
1. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
2. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `Arc Gauge`
3. ใน **BENTO IDE** คลิกการ์ด **หน้าปัดวงแหวนตามลูกบิด (Arc Gauge, Eva Kit)**
4. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง

<img src="../../slides/img/steps9/s02/arc-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" width="720">

**ถ้าขึ้นกล่อง Replace the code in the editor?** กดปุ่มสีม่วง **Open …**

<img src="../../slides/img/steps9/s02/replace-box.webp" alt="กล่องถามว่าจะแทนโค้ดในช่องไหม ปุ่มสีม่วง Open" width="420">

5. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
6. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
7. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
8. ที่**บอร์ด** หมุนลูกบิด **POTEN** จากซ้ายสุดไปขวาสุด

<img src="../../slides/img/steps9/s02/arc-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 ลูกบิด POTEN บน Eva Kit" width="720">

9. ใน **BENTO IDE** แผง **OUTLINE** คลิก `read_raw()` อ่านว่าค่าดิบ 0–4095 ถูกแปลงเป็น 0–100 อย่างไร
10. ใน **BENTO IDE** บรรทัด 19 `COL_ARC` ดับเบิลคลิกค่า `0x00BCD4`
11. ใน **BENTO IDE** พิมพ์ `0x9E9E9E` (สีเทา)
12. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน

<img src="../../slides/img/steps9/s02/arc-3.webp" alt="เลข 9 read_raw() ในแผง OUTLINE เลข 10 บรรทัด COL_ARC เลข 11 พิมพ์ค่าใหม่ เลข 12 ปุ่ม Program to Device" width="720">

13. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
14. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**

<img src="../../slides/img/steps9/s02/arc-4.webp" alt="เลข 13 ปุ่ม Replace เลข 14 ปุ่ม OK ใต้ Upload Successful" width="720">

**ควรเห็น** เกจและเลขเปอร์เซ็นต์กลางวงขยับตามลูกบิด หลังแก้ เกจเป็นสีเทา ตัวอย่างเดิน 2 นาทีแล้วจบ

**ถ้าไม่เห็นแบบนี้:** บอร์ดมีปัญหา: **Run on Emulator** กด **HW** หมุน **POTEN**

- **ขั้น 3 แตะแผ่นสัมผัส แล้วจดว่าตัวเลขไหนเปลี่ยน:**
1. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
2. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `Card Dashboard`
3. ใน **BENTO IDE** คลิกการ์ด **CapSense Card Dashboard**
4. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง

<img src="../../slides/img/steps9/s02/cap-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" width="720">

**ถ้าขึ้นกล่อง Replace the code in the editor?** กดปุ่มสีม่วง **Open …**

<img src="../../slides/img/steps9/s02/replace-box.webp" alt="กล่องถามว่าจะแทนโค้ดในช่องไหม ปุ่มสีม่วง Open" width="420">

5. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
6. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
7. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
8. ที่**บอร์ด** แตะแผ่น CAPSENSE ทีละปุ่ม

<img src="../../slides/img/steps9/s02/cap-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 แผ่นสัมผัส CAPSENSE บน Eva Kit" width="720">

9. ที่**บอร์ด** เลื่อนนิ้วบนแถบสัมผัสจากซ้ายไปขวา
10. ที่**จอ**บอร์ด **ทำเอง**: จดว่าแตะอะไรแล้วตัวเลขไหนเปลี่ยน

<img src="../../slides/img/steps9/s02/cap-3.webp" alt="เลข 9 โซนสัมผัส CAPSENSE บน Eva Kit เลข 10 ตัวนับ Touch Events" width="720">

**ควรเห็น** CapSense Card มีป้าย BTN 0 BTN 1 แถบ SLIDER POSITION และตัวนับ Touch Events ที่ตอบเมื่อแตะ

**ถ้าไม่เห็นแบบนี้:** TERMINAL ควรขึ้น `Source: CapSense` โปรแกรมนี้ไม่หยุดเอง

- **ผ่านเมื่อ:** บอกได้ว่าเซนเซอร์ตัวไหนของ Eva ทำให้ตัวเลขไหนบนจอเปลี่ยน และชี้บรรทัด `arc.value(p)` ได้
- **ถ้าไม่เห็นแบบนี้:** Hello World จบใน 2 วินาทีแต่ภาพยังค้างบนจอ นั่นคือปกติ ขึ้น `SyntaxError` หลังแก้ ดูว่าเครื่องหมายคำพูดครบสองข้าง เกจไม่ขยับ ดูว่าหมุน POTEN (บน Emulator เปิดแผง HW ก่อน) บนบอร์ด ข้อความแรกใน TERMINAL อาจหายหลังส่งโปรแกรม ดูที่จอบอร์ด หรือกด Ctrl+C แล้ว Run ใหม่

### จอแย่ vs จอดี: ออกแบบจอต่างกัน อ่านต่างกัน
- **ก่อน:** [`dash-capsense`](https://ide.bentoedge.com/?example=dash-capsense) ตัวเลขดิบ คนต้องเดินมาอ่านแล้วคิดเองว่าปกติไหม
- **หลัง:** [`aiot-lvgl-sec3-eva-ex02-arc-gauge`](https://ide.bentoedge.com/?example=aiot-lvgl-sec3-eva-ex02-arc-gauge) กับ [`hmi-farm-fish-pond`](https://ide.bentoedge.com/?example=hmi-farm-fish-pond) เกจ เลขใหญ่ และคำบอกสถานะ
- **สีเทา = ปกติ** สีมีไว้บอกสิ่งที่ผิดปกติเท่านั้น
- **ระดับของจอ:** Scene ทั้งหน้างาน = L1 จอหลักของ Eva = L2 หน้าค่าเซนเซอร์หนึ่งตัว = L3 ช่อง TERMINAL = L4 ตัวเลขดิบเหมาะกับ L3 และ L4 ของช่าง ไม่ใช่จอที่คนหน้างานมองทั้งวัน
- **ตอบ:** อันไหนที่โรงงาน/SME ยอมจ่าย เพราะอะไร
- **ลองคิดต่อ (ข้อสันนิษฐาน ไม่ใช่ข้อเท็จจริง):** มองจากอีกฝั่งบ่อก็รู้ว่าออกซิเจนปกติไหม ไม่ต้องเดินไปอ่าน. เห็นด้วยไหม เพราะอะไร
- ตัวเลขจากผู้ผลิต: ABB (2017) เขียนว่าผู้ควบคุมที่ใช้จอแบบ high-performance HMI มีโอกาสเห็นความผิดปกติก่อนสัญญาณเตือนมากกว่าราว 5 เท่า โดยอ้างงานวิจัยที่ไม่ระบุชื่อ

### กิจกรรม 2 เปิดตัวช่วยตั้งค่าของ Scene แล้วหาว่าคาบ 1 ใช้แบบไหน
- **เป้า:** เฉลยคำทายจากหน้า "ต่อจากคาบ 1: Emulator ขึ้น LIVE แต่ Eva ขึ้น SIM" ด้วยเครื่องมือจริง
- **ทำ:**

1. ใน **BENTO Scene** กด **ตั้งค่า** มุมขวาบน
2. ใน **BENTO Scene** เมนูซ้าย กด **การเชื่อมต่อ**
3. ใน **BENTO Scene** ใต้เมนูนั้น กด **เครือข่าย**

<img src="../../slides/img/steps9/s02/wiz-1.webp" alt="เลข 1 ปุ่ม ตั้งค่า มุมขวาบน เลข 2 เมนู การเชื่อมต่อ เลข 3 เมนู เครือข่าย" width="720">

4. ใน **BENTO Scene** หัวหน้าต่าง กด **ตัวช่วยตั้งค่า**
5. ใน **BENTO Scene** อ่านการ์ดแรก **Emulator บนเครื่องเดียวกัน**

<img src="../../slides/img/steps9/s02/wiz-2.webp" alt="เลข 4 ปุ่ม ตัวช่วยตั้งค่า เลข 5 การ์ด Emulator บนเครื่องเดียวกัน" width="720">

6. ใน **BENTO Scene** ดูเส้น `127.0.0.1` ในการ์ด: นี่คือ **โหมด 1** ที่คาบ 1 ใช้ วาดเส้นทางลงกระดาษ
7. ใน **BENTO Scene** กด **×** ปิดหน้าต่าง โดยยังไม่กด **เลือก**

<img src="../../slides/img/steps9/s02/wiz-3.webp" alt="เลข 6 เส้น 127.0.0.1 ในการ์ด เลข 7 ปุ่มกากบาทปิดหน้าต่าง" width="720">

**ควรเห็น** การ์ด ① เขียน Scene กับ Emulator อยู่ในเครื่องเดียวกัน จึงตอบได้ว่าบน Eva Kit `127.0.0.1` คือตัวบอร์ดเอง ที่นั่นไม่มี Scene จอจึงขึ้น SIM

**ถ้าไม่เห็นแบบนี้:** การ์ด ② **บอร์ดจริงใน Wi-Fi เดียวกัน** และ ③ **ห้องร่วม** วันนี้จำแค่ชื่อ ใช้จริงในคาบ 5 และคาบ 9

- การ์ด ② **บอร์ดจริงใน Wi-Fi เดียวกัน** และ ③ **ห้องร่วม** วันนี้จำแค่ชื่อ ใช้จริงในคาบ 5 และคาบ 9
- **ผ่านเมื่อ:** ชี้การ์ด ① ได้ และบอกได้ว่าทำไมคาบ 1 จอ Eva ขึ้น SIM
- **ถ้าไม่เห็นแบบนี้:** ไม่เจอปุ่ม ให้อ่านการ์ด ① จากภาพด้านบนแล้วเรียกโค้ช

### กิจกรรม 3 จอบ้านพักผู้สูงอายุ: จับคู่ reTerminal กับ BENTO IDE
- **ตัวอย่าง:** [`hmi-elder-care-scene-basic`](https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic)
- **เป้า:** เห็นจอของตัวอย่างและป้าย SIM บน reTerminal รู้ว่าใช้ BENTO IDE ตัวเดิม ต่างแค่การ์ดบอร์ดกับขั้นจับคู่ด้วย PIN
- **บอร์ดมีปัญหา:** เปิดตัวอย่างด้วย **Open in Python** กด **Run on Emulator** หาคำว่า **SIM** 3 จุดบนจอ (การ์ดโมเดล บรรทัดล่างซ้าย บรรทัดอุปกรณ์ล่างขวา)
- **ทางหลัก reTerminal:**

1. ใน **BENTO IDE** กด **Welcome** ที่แถบบน
2. ใน **BENTO IDE** หน้า Welcome กดลูกศร **›** ด้านขวาของการ์ดบอร์ด
3. ใน **BENTO IDE** คลิกการ์ด **BENTO RPi (reTerminal)**
4. ใน **BENTO IDE** กด **Examples**

<img src="../../slides/img/steps9/s02/rt-1.webp" alt="เลข 1 ปุ่ม Welcome เลข 2 ปุ่มลูกศรเลื่อนการ์ดบอร์ด เลข 3 การ์ด BENTO RPi (reTerminal) เลข 4 ปุ่ม Examples" width="720">

5. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `บ้านพักผู้สูงอายุ`
6. ใน **BENTO IDE** คลิกการ์ด **Smart HMI: บ้านพักผู้สูงอายุ + BENTO Scene แบบพื้นฐาน**
7. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง
8. ใน **BENTO IDE** กด **Program to Device**

<img src="../../slides/img/steps9/s02/rt-2.webp" alt="เลข 5 ช่อง Search examples เลข 6 การ์ดของตัวอย่าง เลข 7 ปุ่ม Open in Python เลข 8 ปุ่ม Program to Device" width="720">

**ถ้าขึ้นกล่อง Replace the code in the editor?** กดปุ่มสีม่วง **Open …**

<img src="../../slides/img/steps9/s02/replace-box.webp" alt="กล่องถามว่าจะแทนโค้ดในช่องไหม ปุ่มสีม่วง Open" width="420">

9. ใน **BENTO IDE** ดูการ์ด PIN ที่ขึ้น (หมดอายุใน 2 นาที)
10. ที่ **reTerminal** หน้า **Settings** แตะเมนู **BENTO IDE**
11. ที่ **reTerminal** ใช้แป้นตัวเลขพิมพ์ PIN จากการ์ดในขั้นก่อน
12. ที่ **reTerminal** หน้าต่าง **Enter your BENTO PIN** ใส่ BENTO PIN ที่โค้ชแจ้ง

<img src="../../slides/img/steps9/s02/rt-3.webp" alt="เลข 9 การ์ด PIN ใน IDE เลข 10 เมนู BENTO IDE ในหน้า Settings เลข 11 ช่อง PIN from BENTO IDE บน reTerminal เลข 12 ช่อง BENTO PIN บน reTerminal" width="720">

13. ที่ **reTerminal** หน้าต่างเดิม แตะ **OK**
14. ใน **BENTO IDE** การ์ด **Is this your board?** กด **Yes**

<img src="../../slides/img/steps9/s02/rt-4.webp" alt="เลข 13 ปุ่ม OK บน reTerminal เลข 14 ปุ่ม Yes ใน IDE" width="720">

**ถ้าไม่เห็นแบบนี้:** ก่อนเริ่ม reTerminal ต้องอยู่ Wi-Fi วงเดียวกับโน้ตบุ๊ก · PIN หมดอายุ กด **Program to Device** ใหม่ · ไม่จด BENTO PIN ลงใบงานหรือคลิป

1. ใน **BENTO IDE** หน้าต่าง **Upload Successful** กด **OK**
2. ที่**จอ** reTerminal หาป้าย **SIM** แล้วบอกเพื่อนข้าง ๆ ว่าแปลว่าอะไร

<img src="../../slides/img/steps9/s02/rt-sim.webp" alt="เลข 1 หน้าต่าง Upload Successful เลข 2 ป้าย SIM บนจอ reTerminal" width="720">

**ควรเห็น** จอบ้านพักผู้สูงอายุ 20 เตียง บน Emulator คำว่า SIM ขึ้น 3 จุด (การ์ดโมเดล บรรทัดล่างซ้าย บรรทัดอุปกรณ์ล่างขวา) บน reTerminal ป้าย **SIM Set SCENE_IP first** อยู่มุมล่างซ้าย IDE ขึ้น **Upload Successful** และ `Checking the pictures on the board...`

**ถ้าไม่เห็นแบบนี้:** **SIM** ถูกแล้วสำหรับวันนี้ ยังไม่ได้ต่อ Scene จอใช้ค่าจำลอง · บอร์ดมีปัญหา: **Run on Emulator**

**กลับมาที่บอร์ด Eva Kit ก่อนทำต่อ:**

3. ใน **BENTO IDE** กด **Welcome** ที่แถบบน
4. ใน **BENTO IDE** คลิกการ์ด **PSoC Edge Eval Kit** (ไม่เห็นการ์ด กดลูกศร ‹)

<img src="../../slides/img/steps9/s02/rt-back.webp" alt="เลข 3 ปุ่ม Welcome เลข 4 การ์ด PSoC Edge Eval Kit" width="720">

**ควรเห็น** IDE กลับเป็น PSoC Edge Eval Kit กิจกรรม 4 กด **Run on Emulator** จอจำลองจะเป็นจอ Eva Kit <!-- emu-ok: Scene mode-1 teaching -->

- **ผ่านเมื่อ:** บอกได้ว่าป้าย SIM แปลว่าอะไร ถ้ามี reTerminal บอกได้ว่าขั้นไหนต่างจากส่งลง Eva (การ์ดบอร์ด กับ PIN) ไม่ต้องรอให้จับคู่เสร็จ
- **ถ้าไม่เห็นแบบนี้:** PIN หมดอายุใน 2 นาที กด **Program to Device** ใหม่เพื่อขอ PIN ใหม่ หลังใส่ PIN ของ IDE แล้ว reTerminal จะถาม BENTO PIN ของเจ้าของเครื่อง (โค้ชเป็นผู้แจ้ง) ใส่แล้วจึงขึ้นการ์ด Is this your board? ป้ายประตูทับไอคอนเล็กน้อยบนจอ reTerminal เหมือนในภาพ ไม่ใช่เพราะเราทำผิด

### กิจกรรม 4 Emulator = บอร์ด, Scene = หน้างาน: ต่อ ดูที่มา แล้วให้ภารกิจตัดสิน (หลังพัก 2:10)
- **เป้า:** Emulator = บอร์ด ส่งค่าเข้า Scene = หน้างาน แล้ว Scene ตรวจว่าบอร์ดตอบถูกไหม (กล่อง 2 → 4 ของสายโซ่)
- **ทำ (1) ต่อ Emulator เข้ากับบ้านโซลาร์ (วางโค้ดสำเร็จรูป 5 บรรทัด ไม่ต้องเขียนเอง):** <!-- emu-ok: Scene mode-1 teaching -->

1. ใน **BENTO Scene** กด **เปลี่ยนระบบ** มุมซ้ายบน
2. ใน **BENTO Scene** คลิก **บ้านโซลาร์และแบตเตอรี่**
3. ใน **BENTO Scene** แผง **ต่อบอร์ด** ด้านซ้าย กด **▸ วิธีต่อบอร์ดใหม่**
4. ใน **BENTO Scene** กดไอคอน **คัดลอก** ของกล่อง 5 บรรทัด

<img src="../../slides/img/steps9/s02/link-1.webp" alt="เลข 1 ปุ่ม เปลี่ยนระบบ เลข 2 รายการ บ้านโซลาร์และแบตเตอรี่ เลข 3 หัวข้อ วิธีต่อบอร์ดใหม่ เลข 4 ไอคอนคัดลอกของกล่อง 5 บรรทัด" width="720">

5. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
6. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `บ้านโซลาร์`
7. ใน **BENTO IDE** คลิกการ์ด **Smart HMI: บ้านโซลาร์ + BENTO Scene แบบพื้นฐาน (Solar home + BENTO Scene, Basic)**
8. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง

<img src="../../slides/img/steps9/s02/link-2.webp" alt="เลข 5 ปุ่ม Examples เลข 6 ช่อง Search examples เลข 7 การ์ดของตัวอย่าง เลข 8 ปุ่ม Open in Python" width="720">

**ถ้าขึ้นกล่อง Replace the code in the editor?** กดปุ่มสีม่วง **Open …**

<img src="../../slides/img/steps9/s02/replace-box.webp" alt="กล่องถามว่าจะแทนโค้ดในช่องไหม ปุ่มสีม่วง Open" width="420">

9. ใน **BENTO IDE** ลากเลือก **บรรทัด 1–6** (`SCENE_IP = ""` ถึง `PREFIX = "…"`)
10. ใน **BENTO IDE** วาง 5 บรรทัดที่คัดลอกจาก Scene (ขั้น 4) ทับ ด้วย Ctrl+V หรือ ⌘V แล้วเช็ก: บรรทัด 1 ขึ้นต้น `BROKER =` และมี `PREFIX` บรรทัดเดียว
11. ใน **BENTO IDE** กด **▶ Run on Emulator** <!-- emu-ok: ภารกิจตัดสินบน Emulator -->
12. ใน **Chrome** หน้าต่าง **Access other apps and services on this device** กด **Allow**

<img src="../../slides/img/steps9/s02/link-3.webp" alt="เลข 9 บรรทัด 1 ถึง 6 ที่ต้องเลือก เลข 10 หลังวาง บรรทัด 1 ถึง 5 ในตัวแก้โค้ด เลข 11 ปุ่ม รันบน Emulator เลข 12 ปุ่ม Allow ในหน้าต่างขออนุญาตของ Chrome" width="720">

**ควรเห็น** ป้าย **LIVE** บนจอจำลอง และแผง **ต่อบอร์ด** ของ Scene ขึ้นบอร์ด `bento-energy-basic` ว่า **ต่ออยู่**

**ถ้าไม่เห็นแบบนี้:** ยังเป็น **SIM** แปลว่ายังไม่ได้กด Allow หรือเลือกไม่ครบบรรทัด 1–6 ก่อนวาง ขั้นเต็มอยู่ในหน้า [ผสมจริง + จำลอง](https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/tracks/HYBRID_th.md) · TERMINAL ขึ้น `rc=5`: Scene ตั้งรหัสลับไว้ ดูหัวข้อ "ถ้า Scene ไม่รับ Emulator" ด้านล่าง

#### ดูเฉพาะข้อความของบอร์ด: กรองหัวข้อ

**1.** ใน **BENTO Scene** แถบบน กด **แผงช่าง** (แผงล่างขึ้นอยู่แล้ว ข้ามขั้นนี้)

<img src="../../slides/img/steps9/s02a4/f1.webp" alt="เลข 1" width="520">

**2.** ใน **BENTO Scene** แผง **ข้อความ MQTT** กดแท็บ **ค่าล่าสุดต่อหัวข้อ**

<img src="../../slides/img/steps9/s02a4/f2.webp" alt="เลข 2" width="520">

**3.** ใน **BENTO Scene** ช่อง **กรองหัวข้อ** พิมพ์ `energy/gateway/status` แล้ว Enter

<img src="../../slides/img/steps9/s02a4/f3.webp" alt="เลข 3" width="520">

<img src="../../slides/img/steps9/s02a4/f4.webp" alt="A แถวเดียวจากบอร์ด" width="720">

**ควรเห็น:** เหลือแถวเดียว (A) ที่มา = **บอร์ด** ช่อง **ข้อมูล** มี `"board": "bento-energy-basic"` · เอาตัวกรองออก: **ล้างทั้งหมด** · ไม่เห็นช่อง ข้อมูล: กดปุ่ม **−** ของรายการ **ทั้งหมด** ฝั่งซ้าย

#### ถ้า Scene ไม่รับ Emulator: จับคู่ BENTO IDE ครั้งเดียว

**ถ้าเห็นแบบนี้:** Scene ขึ้น "… (BENTO IDE) เชื่อมต่อไม่ได้: IDE ต้องส่งรหัสเข้าร่วมหรือชื่อผู้ใช้และรหัสผ่านมาด้วย Scene ไม่รับหน้า IDE ที่ไม่มีรหัสเมื่อแชร์ในเครือข่าย" หรือจอ Emulator ค้าง `SIM NO BROKER` และ TERMINAL ขึ้น `CONNACK refused rc=5`

Scene ที่ตั้งรหัสลับแล้วรับเฉพาะ IDE ที่จับคู่ เปลี่ยนกลับเป็น **เครื่องนี้เท่านั้น** ก็ยังไม่รับ · จับคู่ 1 ครั้งต่อเบราว์เซอร์ (เปลี่ยนระบบใน Scene แล้วถูกปฏิเสธอีก ให้จับคู่ใหม่)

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


- **ทำ (2) ตัวเลขบนหน้างานมาจากไหน:**

1. ใน **BENTO Scene** แถบบน กด **แผงช่าง** (แผงล่างขึ้นอยู่แล้ว ข้ามขั้นนี้)
2. ใน **BENTO Scene** แผง **ข้อความ MQTT** ด้านล่าง กดตัวกรอง **บอร์ด**
3. ใน **BENTO Scene** กดตัวกรอง **ทั้งหมด**

<img src="../../slides/img/steps9/s02/src-1.webp" alt="เลข 1 ปุ่ม แผงช่าง เลข 2 ตัวกรอง บอร์ด แถวมาจากบอร์ด หัวข้อ energy/gateway/status เลข 3 ตัวกรอง ทั้งหมด แถวจาก Scene มีป้าย จำลอง" width="480">

**ควรเห็น** กด **บอร์ด**: ทุกแถวมาจาก **บอร์ด** หัวข้อเดียว `energy/gateway/status` ทุก 10 วินาที คือรายการเตือนและแบต % ที่ Emulator ส่ง · กด **ทั้งหมด**: แถว **Scene** ป้าย **จำลอง** เช่น `energy/meter/smk1` `energy/ac/ac4/state` คือค่ามิเตอร์และแอร์ที่ Scene สร้างเอง

โค้ดที่ส่ง: `watch()` เรียก `status()` เมื่อรายการเตือนเปลี่ยนหรือครบ 10 วินาที แล้ว `send()` ส่งไป `energy/gateway/status`

**ถ้าไม่เห็นแบบนี้:** ตัวกรอง **บอร์ด** ว่าง รอ 10 วินาที ยังว่าง ดูป้าย **LIVE** บนจอจำลอง

- **ทำ (3) ภารกิจ: Scene ตรวจว่าบอร์ดตอบถูกไหม:**

1. ใน **BENTO Scene** แผงล่างขวา กดแท็บ **ภารกิจ**
2. ใน **BENTO Scene** อ่านการ์ด **แจ้งเตือนอินเวอร์เตอร์ตัดเพราะแรงดันสูง**: ชื่อ = สิ่งที่บอร์ดต้องทำ · **เริ่มด้วย** = เหตุที่ Scene จะทำให้เกิด
3. ใน **BENTO Scene** การ์ดเดียวกัน กด **▷ เริ่ม** แล้วไม่แตะอะไร

<img src="../../slides/img/steps9/s02/src-2.webp" alt="เลข 1 แท็บ ภารกิจ เลข 2 การ์ดแจ้งเตือนอินเวอร์เตอร์ตัดเพราะแรงดันสูง เลข 3 ปุ่ม ▷ เริ่ม ของการ์ดเดียวกัน" width="720">

4. ใน **BENTO Scene** แผงล่างขวา อ่านแถบผล และบรรทัดใต้แถบ

<img src="../../slides/img/steps9/s02/src-3.webp" alt="อินเวอร์เตอร์ตัดขายไฟ แรงดันที่เสาไฟ 254.0 V และเลข 4 แถบผล ผ่าน" width="720">

**ควรเห็น** แรงดันกริดสูง อินเวอร์เตอร์ตัดขายไฟ บอร์ดรายงาน `grid_overvoltage` ภารกิจขึ้น **ผ่าน** โดยไม่แก้โค้ด (เวลาที่ใช้อาจต่างจากภาพ)

#### โค้ดส่วนไหนทำให้ภารกิจผ่าน

**1.** ใน **BENTO IDE** คลิกในช่องโค้ด

<img src="../../slides/img/steps9/s02a4/c1.webp" alt="เลข 1 ช่องโค้ด" width="520">

**2.** ใน **BENTO IDE** กด ⌘F (Ctrl+F)

<img src="../../slides/img/steps9/s02a4/c2.webp" alt="เลข 2 กล่องค้นหาที่เปิดขึ้น" width="520">

**3.** ใน **BENTO IDE** กล่องค้นหา พิมพ์ `def on_overvoltage` แล้ว Enter

<img src="../../slides/img/steps9/s02a4/c3.webp" alt="เลข 3 กล่องค้นหา" width="520">

**4.** ใน **BENTO IDE** อ่าน 2 บรรทัดใต้ชื่อฟังก์ชัน (ปิดกล่องค้นหาด้วย Esc)

<img src="../../slides/img/steps9/s02a4/c4.webp" alt="เลข 4 สองบรรทัดใน on_overvoltage" width="520">

**สายโซ่ของภารกิจนี้:** `on_overvoltage()` จดว่าอินเวอร์เตอร์ตัด หรือแรงดันเกิน 253 V → `alarms()` ใส่ชื่อ `grid_overvoltage` → `status()` เรียก `send()` → หัวข้อ `energy/gateway/status` → ภารกิจใน Scene ขึ้น **ผ่าน**


| ผล | แปลว่า |
|---|---|
| **ผ่าน** | บอร์ดทำครบทุกข้อ |
| **ไม่ผ่าน** | บอร์ดทำไม่ครบหรือตอบผิด |
| **ยังตัดสินไม่ได้** | ถูกขัดกลางทาง กด **ตรวจอีกครั้ง** |

- **ผ่านเมื่อ:** ชี้ได้ 1 แถวที่มาจากบอร์ดและ 1 แถวที่ Scene จำลอง แล้วอ่านผลภารกิจและบอกความต่างของผลสามแบบได้

- **อ่านต่อ:** [ผสมจริง + จำลอง](../../tracks/HYBRID_th.md)

### ต่อบอร์ดจริงเข้า Scene (มีบอร์ดในมือ)

สำหรับ Eva Kit (ลองแล้วจริง) ภารกิจยังตัดสินบน Emulator ปุ่ม **จับคู่ BENTO IDE** ช่วยเฉพาะ Emulator ไม่ใช่บอร์ดจริง โน้ตบุ๊กกับบอร์ดอยู่ Wi-Fi เดียวกัน (บอร์ดยังไม่เคยต่อ Wi-Fi ดู [คาบ 5](../s05-mqtt-mqtts/README.md)) · มี reTerminal ใช้ขั้นใน [คาบ 10](../s10-scene-missions/README.md#real-board) · บทบาท **เกตเวย์** ใช้ไม่ได้ Scene จะตัดการเชื่อมต่อบอร์ด

#### ก่อนเริ่ม: โหลด 2 อย่าง

**1.** ใน **Chrome** กดลิงก์ [**ไฟล์ Scene**](https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/esi-board-live.bentoscene)

<sub>https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/esi-board-live.bentoscene</sub>

<img src="../../slides/img/steps9/s02/rbp-1.webp" alt="เลข 1 ชื่อไฟล์ esi-board-live.bentoscene" width="560">

**2.** ใน **Chrome** หน้า GitHub กดปุ่ม **Download raw file** (ลูกศรลง ขวาสุด)

<img src="../../slides/img/steps9/s02/rbp-2.webp" alt="เลข 2 ใต้ปุ่ม Download raw file" width="560">

**ควรเห็น** ไฟล์ `esi-board-live.bentoscene` (ราว 17 KB) อยู่ใน Downloads

**3.** ใน **Chrome** กดลิงก์ [**โปรแกรม Eva**](https://ide.bentoedge.com/?example=esi-eva-board-to-scene) (รอโหลดราว 15 วินาที ถ้ามีหน้าข้อตกลง กดยอมรับก่อน)

<img src="../../slides/img/steps9/s02/rbp-3.webp" alt="เลข 3 หน้าต่างตัวอย่าง Eva Kit" width="560">

#### ก: เปิดระบบ แล้วแชร์ในเครือข่าย

**1.** ใน **BENTO Scene** กด **⌘O** (Windows: **Ctrl+O**) หรือเมนู **ไฟล์** › **เปิด…**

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

> **จากนี้ Emulator ต้องจับคู่ BENTO IDE ก่อน 1 ครั้งต่อเบราว์เซอร์** (เมื่อ Scene ไม่รับ ดูหัวข้อ "ถ้า Scene ไม่รับ Emulator")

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

**29.** ใน **BENTO Scene** กล่อง บอร์ดขอเข้าร่วม ตรวจชื่อ แล้วกด **รับเข้า**

<img src="../../slides/img/steps/s10/rb-29.webp" alt="เลข 29 ปุ่ม รับเข้า" width="560">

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

**ปุ่มและสัมผัสบนบอร์ด:** กดค้างไว้ 2–3 วินาที (บอร์ดส่งค่าวินาทีละครั้ง กดสั้นการ์ดอาจไม่ทันเห็น)

**ถ้าไม่เห็นแบบนี้:** Scene ตัดการเชื่อมต่อ (ภาพล่าง) แปลว่าบทบาทหรือหัวข้อผิด จับคู่ใหม่ตั้งแต่ข้อ 13 โปรแกรมอื่น: ชื่อ = `CLIENT` และติ๊กหัวข้อที่โปรแกรมนั้นส่ง

<img src="../../slides/img/steps/s10/rb-90.webp" alt="ข้อความของ Scene ว่าตัดการเชื่อมต่อบอร์ดเพราะส่งนอกสิทธิ์" width="560">

เสร็จแล้วเลิกแชร์ Scene: ขั้นพร้อมภาพอยู่ใน [คาบ 9](../s09-scene-user/README.md)

#### ต่อบอร์ดจริงเข้า Scene: reTerminal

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

**4.** ใน **BENTO IDE** คลิกในช่องโค้ด (ไม่ใช่ TERMINAL) ใช้คีย์ Cmd+A (Windows: Ctrl+A)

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

**12.** ใน **BENTO Scene** กล่อง **บอร์ดขอเข้าร่วม** ตรวจชื่อ `bento-rt-board` กด **รับเข้า** ภายใน 2 นาทีหลังข้อ 11

<img src="../../slides/img/steps9/s02/rtn-12.webp" alt="เลข 12 ภาพจุดที่ทำในข้อ 12" width="560">

**13.** ใน **BENTO IDE** ช่อง TERMINAL ดูบรรทัดที่มี `'device_id': 'bento-rt-board'`

<img src="../../slides/img/steps9/s02/rtn-13.webp" alt="เลข 13 ภาพจุดที่ทำในข้อ 13" width="560">

**ควรเห็น:** TERMINAL ขึ้นบรรทัดที่มี `device_id` = จับคู่สำเร็จ

**ถ้าเห็นแบบนี้:** ไม่มีบรรทัด `device_id`: รหัสผิด หมดอายุ ใช้ไปแล้ว หรือไม่ได้กดรับเข้าใน 2 นาที สร้างรหัสใหม่ใน Scene แล้วทำข้อ 4–12 อีกรอบ · ขึ้นชื่ออื่น เช่น `rpi-01`: ชื่อบอร์ดใน Scene ไม่ใช่ `bento-rt-board` จับคู่ใหม่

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

**22.** ใน **BENTO IDE** ช่องโค้ด วางด้วย Cmd+V (Windows: Ctrl+V)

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

**ถ้าเห็นแบบนี้:** จอขึ้น `no link, retry`: ยังไม่ได้จับคู่ หรือ 5 บรรทัดไม่ตรง ตรวจ `BROKER` และ `BROKER_PORT` แล้ว Program to Device ใหม่

*ภาพจากการลองจริงบน reTerminal กับ BENTO IDE และ BENTO Scene 0.7.4 กล่องดำคือข้อมูลที่ปิดไว้*

### สร้างฉากของตัวเอง (มีบอร์ดในมือ)

- **ทาง A (แนะนำ)** เปิดไฟล์วิชา เพิ่มชิ้นของเรา แล้วบันทึกเป็นชื่อใหม่ ได้ครบ 5 ค่า
- **ทาง B** เริ่มจากฉากเปล่า ลากชิ้นบอร์ดเอง ผูกค่าทีละค่า (รุ่น 0.7.5 ขึ้นไปได้หลายค่า)

**จุดที่พลาดง่าย** ตอนจับคู่: ชื่อ = `bento-eva-board` บทบาท = **ผู้ควบคุม** และติ๊กหัวข้อของบอร์ด · อย่าปิดหน้าต่างรหัสจนพิมพ์รหัสลงบอร์ดเสร็จ

**ถ้าเห็นแบบนี้:** บอร์ดที่จับคู่เป็น **เซนเซอร์** หรือใช้ชื่ออื่น จะไม่มีค่าขึ้นบนการ์ด และ Scene ไม่ฟ้อง ให้กด **แชร์แล้ว · เฉพาะที่จับคู่** › **ถอนสิทธิ์** (กดสองครั้ง) แล้วจับคู่ใหม่

<img src="../../slides/img/steps9/s02/own-see.webp" alt="ชิ้นบอร์ด Eva Kit แสดงครบ 5 ค่า" width="560">

*ภาพจากการทดลองด้วยโปรแกรมจำลองบอร์ด*

#### ทาง A (แนะนำ): เริ่มจากไฟล์วิชา

เริ่ม: ทำข้อ 1–2 ของบล็อกต่อบอร์ดจริง (เปิด `esi-board-live.bentoscene`) ก่อน ยังไม่มีไฟล์: กดลิงก์ [**ไฟล์ Scene**](https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/esi-board-live.bentoscene) แล้วกดปุ่ม **Download raw file**

<sub>https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/esi-board-live.bentoscene</sub>

**1.** ใน **BENTO Scene** แถบบน กด **สร้าง**

<img src="../../slides/img/steps9/s02/own-a1.webp" alt="เลข 1 ปุ่ม สร้าง บนแถบบน" width="560">

**2.** ใน **BENTO Scene** แถบชิ้นส่วนด้านล่าง กดชิ้นที่อยากเพิ่ม (ในภาพ: เซนเซอร์ความเข้มแสง)

<img src="../../slides/img/steps9/s02/own-a2.webp" alt="เลข 2 ชิ้นในแถบชิ้นส่วนด้านล่าง" width="560">

**3.** ใน **BENTO Scene** พื้นฉาก กดหนึ่งครั้งเพื่อวาง

<img src="../../slides/img/steps9/s02/own-a3.webp" alt="เลข 3 ชิ้นที่วางบนพื้น" width="560">

**4.** ใน **BENTO Scene** ใช้คีย์ **Esc** ให้ชิ้นหลุดจากเมาส์

<img src="../../slides/img/steps9/s02/own-a4.webp" alt="เลข 4 ชิ้นที่ยังถูกเลือกในแถบชิ้นส่วน" width="560">

**5.** ใน **BENTO Scene** แถบบน กด **ไฟล์**

<img src="../../slides/img/steps9/s02/own-a5.webp" alt="เลข 5 ปุ่ม ไฟล์" width="560">

**6.** ใน **BENTO Scene** เมนู กด **บันทึกเป็น…**

<img src="../../slides/img/steps9/s02/own-a6.webp" alt="เลข 6 เมนู บันทึกเป็น" width="560">

**7.** ใน **BENTO Scene** หน้าต่างบันทึก ช่อง **Name** พิมพ์ `my-boards`

<img src="../../slides/img/steps9/s02/own-a7.webp" alt="เลข 7 ช่องชื่อไฟล์" width="560">

**8.** ใน **BENTO Scene** หน้าต่างบันทึก กด **Save**

<img src="../../slides/img/steps9/s02/own-a8.webp" alt="เลข 8 ปุ่ม Save" width="560">

**9.** ใน **BENTO Scene** แถบบน กด **ออกจากโหมดสร้าง**

<img src="../../slides/img/steps9/s02/own-a9.webp" alt="เลข 9 ปุ่ม ออกจากโหมดสร้าง" width="560">

จากนั้นทำข้อ 3–37 ของบล็อกต่อบอร์ดจริง (ติ๊ก `esi/eva1/state`) · reTerminal: ชื่อ `bento-rt-board` ติ๊ก `esi/rt1/state`

**ปุ่มและสัมผัสบนบอร์ด:** กดค้างไว้ 2–3 วินาที (บอร์ดส่งค่าวินาทีละครั้ง กดสั้นการ์ดอาจไม่ทันเห็น)

#### ทาง B: เริ่มจากฉากเปล่า

รุ่น 0.7.5 ขึ้นไป ชิ้นเดียวแสดงได้หลายค่าจากหัวข้อเดียวกัน (ขั้นด้านล่างผูก ลูกบิด และ เอียง) ถ้าใช้ 0.7.4 อัปเดตเป็น 0.7.5 ก่อน · ชิ้น reTerminal ในฉากเปล่ายังไม่ได้ลอง

**1.** ใน **BENTO Scene** แถบบน กด **ไฟล์**

<img src="../../slides/img/steps9/s02/own-b1.webp" alt="เลข 1 ปุ่ม ไฟล์" width="560">

**2.** ใน **BENTO Scene** เมนู กด **โปรเจกต์ Scene ใหม่…**

<img src="../../slides/img/steps9/s02/own-b2.webp" alt="เลข 2 เมนู โปรเจกต์ Scene ใหม่" width="560">

**3.** ใน **BENTO Scene** หน้าต่างสร้างโปรเจกต์ กด **ฉากเปล่า (พร้อมต่อบอร์ด)**

<img src="../../slides/img/steps9/s02/own-b3.webp" alt="เลข 3 ตัวเลือก ฉากเปล่า" width="560">

**4.** ใน **BENTO Scene** เลื่อนลง ช่อง **ชื่อไทย** พิมพ์ `myboards`

<img src="../../slides/img/steps9/s02/own-b4.webp" alt="เลข 4 ช่องชื่อไทย" width="560">

**5.** ใน **BENTO Scene** ช่อง **ชื่ออังกฤษ** พิมพ์ `myboards`

<img src="../../slides/img/steps9/s02/own-b5.webp" alt="เลข 5 ช่องชื่ออังกฤษ" width="560">

**6.** ใน **BENTO Scene** ช่อง **คำนำหน้าหัวข้อ MQTT** พิมพ์ `mine`

<img src="../../slides/img/steps9/s02/own-b6.webp" alt="เลข 6 ช่องคำนำหน้าหัวข้อ" width="560">

**7.** ใน **BENTO Scene** มุมล่างของหน้าต่าง กด **สร้าง**

<img src="../../slides/img/steps9/s02/own-b7.webp" alt="เลข 7 ปุ่ม สร้าง ของหน้าต่าง" width="560">

**8.** ใน **BENTO Scene** แถบบน กด **สร้าง** (เข้าโหมดสร้าง)

<img src="../../slides/img/steps9/s02/own-b8.webp" alt="เลข 8 ปุ่ม สร้าง บนแถบบน" width="560">

**9.** ใน **BENTO Scene** แถบชิ้นส่วนด้านล่าง ช่องค้นหา พิมพ์ `evaluation`

<img src="../../slides/img/steps9/s02/own-b9.webp" alt="เลข 9 ช่องค้นหาชิ้นส่วน" width="560">

**10.** ใน **BENTO Scene** ใต้ช่องค้นหา กด **ดูทุกอุตสาหกรรม**

<img src="../../slides/img/steps9/s02/own-b10.webp" alt="เลข 10 ลิงก์ ดูทุกอุตสาหกรรม" width="560">

**11.** ใน **BENTO Scene** กดชิ้น **บอร์ด PSoC Edge Evaluation Kit**

<img src="../../slides/img/steps9/s02/own-b11.webp" alt="เลข 11 ชิ้น บอร์ด PSoC Edge Evaluation Kit" width="560">

**12.** ใน **BENTO Scene** พื้นฉาก กดหนึ่งครั้งเพื่อวาง

<img src="../../slides/img/steps9/s02/own-b12.webp" alt="เลข 12 ชิ้นบอร์ดบนพื้น" width="560">

**13.** ใน **BENTO Scene** ใช้คีย์ **Esc** ให้ชิ้นหลุดจากเมาส์

<img src="../../slides/img/steps9/s02/own-b13.webp" alt="เลข 13 ชิ้นที่ยังถูกเลือกในแถบชิ้นส่วน" width="560">

**14.** ใน **BENTO Scene** แผงขวา เลื่อนลงล่างสุด ถึงกล่อง **ระบบของคุณเอง**

<img src="../../slides/img/steps9/s02/own-b14.webp" alt="เลข 14 กล่อง ระบบของคุณเอง" width="560">

**15.** ใน **BENTO Scene** ช่อง **จุดของชิ้นนี้** เลือก **ปุ่มหมุน (%)**

<img src="../../slides/img/steps9/s02/own-b15.webp" alt="เลข 15 ตัวเลือก ปุ่มหมุน" width="560">

**ถ้าไม่เห็นแบบนี้:** ช่อง จุดของชิ้นนี้ ไม่มี ปุ่มหมุน = Scene เก่ากว่า 0.7.5 ให้อัปเดตก่อน

**16.** ใน **BENTO Scene** ช่องหัวข้อ พิมพ์ `eva1/state`

<img src="../../slides/img/steps9/s02/own-b16.webp" alt="เลข 16 ช่องหัวข้อ" width="560">

**17.** ใน **BENTO Scene** ช่องชื่อคีย์ พิมพ์ `pot`

<img src="../../slides/img/steps9/s02/own-b17.webp" alt="เลข 17 ช่องชื่อคีย์" width="560">

**18.** ใน **BENTO Scene** กล่องเดียวกัน กด **เชื่อมต่อ**

<img src="../../slides/img/steps9/s02/own-b18.webp" alt="เลข 18 ปุ่ม เชื่อมต่อ" width="560">

**19.** ใน **BENTO Scene** แผงขวา เลื่อนลงล่างสุดอีกครั้ง ถึงกล่องเดิม (ช่องว่างใหม่)

<img src="../../slides/img/steps9/s02/own-b19.webp" alt="เลข 19 กล่อง ระบบของคุณเอง อีกครั้ง" width="560">

**20.** ใน **BENTO Scene** ช่อง **จุดของชิ้นนี้** เลือก **เอียง (องศา)**

<img src="../../slides/img/steps9/s02/own-b20.webp" alt="เลข 20 ตัวเลือก เอียง" width="560">

**21.** ใน **BENTO Scene** ช่องหัวข้อ พิมพ์ `eva1/state` เหมือนเดิม

<img src="../../slides/img/steps9/s02/own-b21.webp" alt="เลข 21 ช่องหัวข้อ" width="560">

**22.** ใน **BENTO Scene** ช่องชื่อคีย์ พิมพ์ `tilt`

<img src="../../slides/img/steps9/s02/own-b22.webp" alt="เลข 22 ช่องชื่อคีย์" width="560">

**23.** ใน **BENTO Scene** กล่องเดียวกัน กด **เชื่อมต่อ**

<img src="../../slides/img/steps9/s02/own-b23.webp" alt="เลข 23 ปุ่ม เชื่อมต่อ" width="560">

**24.** ใน **BENTO Scene** แถบบน กดรูป**แผ่นดิสก์** (บันทึก)

<img src="../../slides/img/steps9/s02/own-b24.webp" alt="เลข 24 ปุ่มบันทึกรูปแผ่นดิสก์" width="560">

**25.** ใน **BENTO Scene** แถบบน กด **ออกจากโหมดสร้าง**

<img src="../../slides/img/steps9/s02/own-b25.webp" alt="เลข 25 ปุ่ม ออกจากโหมดสร้าง" width="560">

**26.** ใน **BENTO Scene** ทำข้อ 3–15 ของบล็อกต่อบอร์ดจริงก่อน แล้วติ๊ก `mine/eva1/state` อย่างเดียว

<img src="../../slides/img/steps9/s02/own-b26.webp" alt="เลข 26 ช่องติ๊กหัวข้อ mine/eva1/state" width="560">

หลังข้อ 26 ทำข้อ 17–36 ของบล็อกต่อบอร์ดจริงให้เสร็จ

**ควรเห็น:** การ์ดเหนือชิ้นแสดง **ปุ่มหมุน (%)** และ **เอียง (องศา)** หมุนลูกบิดหรือเอียงบอร์ดแล้วเลขเปลี่ยน

**ปุ่มและสัมผัสบนบอร์ด:** กดค้างไว้ 2–3 วินาที (บอร์ดส่งค่าวินาทีละครั้ง กดสั้นการ์ดอาจไม่ทันเห็น)

<img src="../../slides/img/steps9/s02/own-card.webp" alt="การ์ดของชิ้นแสดงปุ่มหมุน 73 และเอียง 12.5" width="460">

*ภาพขั้น 14–25 และการ์ดจาก BENTO Scene 0.7.5 ค่าในการ์ดส่งจากโปรแกรมจำลองบอร์ด*

ข้อ 33 ของบล็อกต่อบอร์ดจริงต้องได้ `PREFIX = "mine/"` · บรรทัด "ต่อแล้ว รอค่าแรก" อาจค้างอยู่ ไม่ต้องรอ

### งานรวม: สายโซ่ 4 กล่องของหน้างานที่ฉันสนใจ (ระดับ 5)
- **เป้า:** วางบอร์ดในมือลงในหน้างานจริงหนึ่งที่ ก่อนเริ่มสร้างอะไร

**ทำ:**

1. เลือกหน้างานจริง 1 ที่ (โรงงาน ฟาร์ม บ่อปลา บ้านพักผู้สูงอายุ อาคาร ร้านค้า คลังสินค้า ...)
2. วาด 4 กล่องเรียงกันบนกระดาษหนึ่งหน้า ใต้กล่องเขียนของจริงของหน้างานนี้:
   - **1 เซนเซอร์:** วัดอะไร (ใช้ได้เฉพาะของที่ Eva มีจริงจากกิจกรรม 1)
   - **2 Eva Kit:** ติดไว้ตรงไหน ตัดสินอะไร
   - **3 จอ:** จอ Eva หรือ reTerminal ใครยืนดู ดูอะไร กดอะไร
   - **4 BENTO Scene:** หน้างานจำลองมีเครื่องอะไร ถังอะไร ห้องอะไร
   - วาด Mobile App (ผู้จัดการ) เป็นกล่องเสริมข้าง Scene ได้
3. เขียนใต้เส้นว่าคาบ 1 ใช้โหมดไหน (โหมด 1 การ์ด **Emulator บนเครื่องเดียวกัน**)
4. เลือกแถวที่ใกล้หน้างานนี้ที่สุดจากตาราง 8 แถวใน "เพิ่มเติม 7" วางชื่อแถวไว้ข้างแผนที่ (รันจริงคาบ 9–10)
5. เลือกเซนเซอร์ Eva 1 ตัวที่แทนค่าหลักของหน้างาน แล้วจดลงตาราง 3 ช่อง:

   | เซนเซอร์บน Eva Kit | ให้ค่าแบบไหน | แทนอะไรในหน้างานของฉัน (ตัวอย่าง เลือกเองได้) |
   |---|---|---|
   | ลูกบิด POTEN | ค่าต่อเนื่อง 0–100 | ค่าจากหัววัด เช่น ออกซิเจนในบ่อปลา (ตัวอย่างบ่อปลาใช้ลูกบิดแทนหัววัดจริง) |
   | เอียงและสั่น (IMU BMI270) | มุมเอียง ความสั่น | เครื่องจักรสั่นผิดปกติ หรือของที่ถูกเอียง |
   | ปุ่มสัมผัส CAPSENSE ซ้าย / ขวา | กด หรือ ไม่กด | สวิตช์ ประตูเปิด/ปิด ปุ่มเรียก |
   | แถบสัมผัส (slider) | ตำแหน่ง 0–100 | ตัวปรับค่า เช่น ความเร็ว หรือระดับ |

6. เล่าให้โค้ชฟัง 60 วินาที

- **ผ่านเมื่อ:** โค้ชเห็นสายโซ่ครบ 4 กล่อง ทุกกล่องมีคำตอบที่เฉพาะเจาะจง ไม่ใช่ "วัดค่า" ลอย ๆ Eva Kit ทำงานที่ Eva ทำได้จริง บอกโหมดที่ใช้ เลือกแถวที่ใกล้หน้างานแล้ว และบอกได้ว่าเซนเซอร์ Eva ตัวไหนแทนค่าอะไรในหน้างานของเรา
- **ติดขัด:** นึกไม่ออกว่าจะใส่อะไรในกล่อง ดูตัวอย่างในสไลด์ "ทำงานรวม" แล้วถามตัวเองว่า "ถ้าเน็ตหลุด ใครเดือดร้อนก่อน"

### ความสามารถเพิ่มเติม (ไม่บังคับ) สำหรับคนที่ทำเสร็จก่อน
- **เพิ่มเติม บ่อปลาของตัวเอง: ลูกบิดแทนหัววัดออกซิเจน และกฎสูง-ต่ำเดียวกับถังน้ำคาบ 1** (ย้ายมาจากกิจกรรมหลักเดิม เพราะกฎสูง-ต่ำซ้ำกับถังน้ำคาบ 1)

**ไม่มีบอร์ด (ทำที่บ้าน):** กด **Run on Emulator** แล้วหมุนลูกบิด **POTEN** ในแผง **HW** ลงจนออกซิเจนต่ำกว่า 4 เครื่องตีน้ำเปิดและไฟ **RGB** ในแผงติด หมุนขึ้นเกิน 6 เครื่องตีน้ำปิด <!-- emu-ok: ทางทำที่บ้านเมื่อไม่มีบอร์ด -->

  - **ทำ:**

1. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
2. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `Fish Pond`
3. ใน **BENTO IDE** คลิกการ์ด **Smart HMI: บ่อปลาอัจฉริยะ (Fish Pond)**
4. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง

<img src="../../slides/img/steps9/s02/fish-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" width="720">

**ถ้าขึ้นกล่อง Replace the code in the editor?** กดปุ่มสีม่วง **Open …**

<img src="../../slides/img/steps9/s02/replace-box.webp" alt="กล่องถามว่าจะแทนโค้ดในช่องไหม ปุ่มสีม่วง Open" width="420">

5. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
6. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
7. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
8. ที่**บอร์ด** หมุน **POTEN** ช้า ๆ ดูเลขออกซิเจนบนจอ

<img src="../../slides/img/steps9/s02/fish-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 ลูกบิด POTEN บน Eva Kit" width="720">

9. ที่**บอร์ด** หมุนให้ออกซิเจนต่ำกว่า **4** ดูเครื่องตีน้ำเปิดเอง
10. ที่**บอร์ด** หมุนให้สูงเกิน **6** ดูเครื่องตีน้ำปิด

<img src="../../slides/img/steps9/s02/fish-3.webp" alt="เลข 9 หมุนลูกบิดลง เลข 10 หมุนลูกบิดขึ้น" width="720">

**ควรเห็น** เครื่องตีน้ำเปิดตอนออกซิเจนต่ำ ปิดตอนสูง · เทียบ `LO = 4` `HI = 6` (บรรทัด 28–29) กับถังน้ำคาบ 1

**ถ้าไม่เห็นแบบนี้:** กดปุ่มเครื่องตีน้ำเองแล้วลูกบิดไม่คุมอีก ให้ติ๊ก อัตโนมัติ ใหม่ · คำสถานะ ปลอดภัย/ต่ำ ใช้เกณฑ์ตายตัว ไม่ตาม `LO`


- ทำให้ออกซิเจนต่ำกว่า 4 ดูเครื่องตีน้ำเปิดเอง แล้วหมุนให้สูงเกิน 6 ดูเครื่องตีน้ำปิด แตะปุ่มเครื่องตีน้ำ 1 ครั้ง แล้วแตะ **ให้อาหารตอนนี้**
- เทียบกับไฟล์ถังน้ำของคาบ 1: `LOW, HIGH = 20, 80` กับ `LO = 4` `HI = 6` (ไฟล์บ่อปลา บรรทัด 28–29) เปิดตอนต่ำ ปิดตอนสูง
- เขียนทำนาย: ถ้าแก้ `HI` เป็น 8 เครื่องตีน้ำจะปิดตอนออกซิเจนเท่าไร แล้วแก้ ส่งใหม่ ดูว่าตรงไหม (คำสถานะ ปลอดภัย/ต่ำ ใช้เกณฑ์ตายตัว ไม่ตาม `LO` ดูที่เครื่องตีน้ำ ถ้ากดปุ่มเครื่องตีน้ำเอง ลูกบิดจะไม่คุมอีก ติ๊ก อัตโนมัติ ใหม่)
  - **ควรเห็น:** เลขต่ำกว่า 5.0 คำเปลี่ยนเป็น "เริ่มต่ำ ปลาเครียด" ต่ำกว่า 3.0 เป็น "ต่ำมาก ปลาลอยหัว" เครื่องตีน้ำเปิดเมื่อต่ำกว่า `LO` ปิดเมื่อเกิน `HI` ระหว่างสองเส้นไม่สั่งอะไร เหมือนปั๊มถังน้ำของคาบ 1 แตะให้อาหารแล้วการ์ดขึ้น "กำลังให้อาหาร" ราว 5 วินาที (แถวบ่อปลาไม่มีหัว Scene)
  - **ผ่านเมื่อ:** ทำนายค่าปิดหลังแก้ `HI` แล้วผลตรงกับที่ทำนาย
- **เพิ่มเติม 7 Smart HMI ตัวแรกของแถวที่ฉันสนใจ (โหมด SIM):** เลือก 1 แถวจากตารางใต้ขั้นตอนนี้

**ไม่มีบอร์ด (ทำที่บ้าน):** กด **Run on Emulator** แล้วหาคำว่า **SIM** 3 จุดบนจอ Emulator ไม่ต้องใช้แผง **HW** ทั้ง 8 แถวขึ้น SIM เหมือนกัน <!-- emu-ok: ทางทำที่บ้านเมื่อไม่มีบอร์ด -->

1. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
2. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ชื่อแถวที่สนใจ เช่น `บ้านพักผู้สูงอายุ`
3. ใน **BENTO IDE** คลิกการ์ด **การ์ดของแถวที่เลือก**
4. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง

<img src="../../slides/img/steps9/s02/x7-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" width="720">

**ถ้าขึ้นกล่อง Replace the code in the editor?** กดปุ่มสีม่วง **Open …**

<img src="../../slides/img/steps9/s02/replace-box.webp" alt="กล่องถามว่าจะแทนโค้ดในช่องไหม ปุ่มสีม่วง Open" width="420">

5. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
6. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
7. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
8. ที่**จอ** Eva Kit หาคำว่า **SIM**

<img src="../../slides/img/steps9/s02/x7-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 คำว่า SIM บนจอ" width="720">

`CLIENT = "..."` คือชื่อบอร์ดบนโบรกเกอร์ ห้ามซ้ำกัน ยังไม่เห็นบนจอตอนเป็น SIM (ตัวอย่างในภาพคือแถวผู้สูงอายุ)

9. ใน **BENTO IDE** บรรทัด 72 `CLIENT` คลิกหน้าเครื่องหมายคำพูดปิดของ `bento-care-basic`
10. ใน **BENTO IDE** พิมพ์ `-07` (เลขโต๊ะเรา)
11. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
12. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**

<img src="../../slides/img/steps9/s02/x7-3.webp" alt="เลข 9 บรรทัด CLIENT ในโค้ด เลข 10 พิมพ์เลขโต๊ะต่อท้าย เลข 11 ปุ่ม Program to Device เลข 12 ปุ่ม Replace" width="720">

13. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
14. ที่**จอ** จด 3 อย่างที่คนหน้างานเห็น และ 1 ปุ่มที่กดได้

<img src="../../slides/img/steps9/s02/x7-4.webp" alt="เลข 13 ปุ่ม OK ใต้ Upload Successful เลข 14 จอของแถวที่เลือก" width="720">

  - **ผ่านเมื่อ:** รันแถวที่เลือกได้ เห็น SIM และตอบได้ว่า "ถ้าใส่ SCENE_IP แล้ว จอนี้จะไปฟังข้อมูลจากใคร"

  | สายงาน | id ใน Explorer |
  |---|---|
  | โรงงานและเครื่องจักร | [`hmi-industry-scene-basic`](https://ide.bentoedge.com/?example=hmi-industry-scene-basic) (ตัวอย่าง Modbus สำหรับ reTerminal ค้นจากบอร์ด Eva ไม่เจอ ให้เปิดด้วยลิงก์นี้) |
  | ฟาร์มและบ่อปลา | [`hmi-farm-fish-pond`](https://ide.bentoedge.com/?example=hmi-farm-fish-pond) (แถวนี้ไม่มี `CLIENT` ให้แก้เกณฑ์ออกซิเจน `LO` `HI` ได้) |
  | ผู้สูงอายุและสุขภาพ | [`hmi-elder-care-scene-basic`](https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic) |
  | อาคาร, พลังงาน และเมือง | [`hmi-building-scene-basic`](https://ide.bentoedge.com/?example=hmi-building-scene-basic), [`hmi-energy-scene-basic`](https://ide.bentoedge.com/?example=hmi-energy-scene-basic), [`hmi-city-ops-scene-basic`](https://ide.bentoedge.com/?example=hmi-city-ops-scene-basic) |
  | คีออสก์, คลังสินค้า และความปลอดภัย | [`hmi-pos-scene-basic`](https://ide.bentoedge.com/?example=hmi-pos-scene-basic), [`hmi-logistics-scene-basic`](https://ide.bentoedge.com/?example=hmi-logistics-scene-basic), [`hmi-security-scene-basic`](https://ide.bentoedge.com/?example=hmi-security-scene-basic) |

- **เพิ่มเติม 3 ส่งไฟกะพริบลงบอร์ด:**

**ไม่มีบอร์ด (ทำที่บ้าน):** กด **Run on Emulator** แล้วดูไฟ **RGB** ในแผง **HW** แถว STATUS LEDS ติดดับสลับแล้วจบ (ในแผงเป็นสีแดง บนบอร์ด Eva จริงเป็นสีน้ำเงิน) <!-- emu-ok: ทางทำที่บ้านเมื่อไม่มีบอร์ด -->

1. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
2. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `Blink LED`
3. ใน **BENTO IDE** คลิกการ์ด **ไฟกะพริบ (Blink LED)**
4. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง

<img src="../../slides/img/steps9/s02/x3-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" width="720">

**ถ้าขึ้นกล่อง Replace the code in the editor?** กดปุ่มสีม่วง **Open …**

<img src="../../slides/img/steps9/s02/replace-box.webp" alt="กล่องถามว่าจะแทนโค้ดในช่องไหม ปุ่มสีม่วง Open" width="420">

5. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
6. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
7. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
8. ที่**บอร์ด** ดูไฟสีน้ำเงินกะพริบ สลับ 10 ครั้งแล้วจบ

<img src="../../slides/img/steps9/s02/x3-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 ไฟ RGB" width="720">

**ควรเห็น** ไฟกะพริบ อยากให้เร็วขึ้น แก้ `0.5` เป็น `0.1` ที่บรรทัด 12 แล้วส่งใหม่

**ถ้าไม่เห็นแบบนี้:** ปุ่มสีจาง แปลว่ายังไม่ **Connect**

**ลองต่อเอง: จอเนินทราย** ([`hmi-ambient-dune`](https://ide.bentoedge.com/?example=hmi-ambient-dune))

1. ใน **BENTO IDE** แถวปุ่มที่สอง กด **Examples**
2. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `hmi-ambient-dune`
3. ใน **BENTO IDE** คลิกการ์ด **Smart HMI: นาฬิกาเนินทราย (Ambient Dune)**
4. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง

<img src="../../slides/img/steps9/s02/dune-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดนาฬิกาเนินทราย เลข 4 ปุ่ม Open in Python" width="720">

**ถ้าขึ้นกล่อง Replace the code in the editor?** กดปุ่มสีม่วง **Open …**

<img src="../../slides/img/steps9/s02/replace-box.webp" alt="กล่องถามว่าจะแทนโค้ดในช่องไหม ปุ่มสีม่วง Open" width="420">

5. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
6. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
7. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**

<img src="../../slides/img/steps9/s02/dune-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful" width="720">

*ภาพขั้น 5–7: หน้าต่างในภาพมาจากโปรแกรมอื่น ตำแหน่งปุ่มเหมือนกัน*

**ควรเห็น** จอเนินทรายบน Eva Kit จากนั้นในช่องโค้ดหา `while True:` แล้วชี้ วัด ตัดสิน ทำ โชว์ ของจอนี้

**ไม่มีบอร์ด (ทำที่บ้าน):** กด **Run on Emulator** จอเนินทรายขึ้นพร้อมป้าย SIM แล้วชี้ วัด ตัดสิน ทำ โชว์ จาก `while True:` เหมือนเดิม <!-- emu-ok: ทางทำที่บ้านเมื่อไม่มีบอร์ด -->


**เพิ่มเติม 1 ขยับเซนเซอร์ Eva ทุกตัว แล้วจดว่าค่าไหนเปลี่ยน:**

**ไม่มีบอร์ด (ทำที่บ้าน):** กด **Run on Emulator** แล้วในแผง **HW** ลากลูกบอล **TILT · BMI270** ไปด้านข้าง กดค้าง **CAP1** แล้ว **CAP2** เลื่อน **SLIDER** และหมุน **POTEN** สุดซ้ายไปสุดขวา ทีละอย่าง จดเลขบนจอ Emulator ลงตารางได้ครบ 4 แถว <!-- emu-ok: ทางทำที่บ้านเมื่อไม่มีบอร์ด -->

1. เปิด [`aiot-s01-12-every-sense-at-once`](https://ide.bentoedge.com/?example=aiot-s01-12-every-sense-at-once)
2. แก้บรรทัด 24 `RUN_MS = 30000` เป็น `RUN_MS = 120000` ให้เดิน 2 นาทีแทน 30 วินาที
3. กด **Program to Device** (ถามว่าแทนที่ กด **Replace** ครั้งแรกเท่านั้น) รอค่าชุดแรกขึ้นบนจอ Eva (หลังเสียบไฟใหม่อาจรอถึงราว 13 วินาที)
4. เอียงบอร์ด แตะแผ่นสัมผัส เลื่อนนิ้วบนแถบ หมุนลูกบิด ทีละอย่าง แล้วกรอกตารางข้างล่าง

  | ทำอะไรกับบอร์ด | ค่าไหนขยับ | ตัวเลขก่อนและหลัง |
  |---|---|---|
  | จากวางราบเป็นตะแคง | | |
  | แตะปุ่มสัมผัสซ้ายและขวา | | |
  | เลื่อนนิ้วบนแถบสัมผัส | | |
  | หมุนลูกบิดจากสุดซ้ายไปสุดขวา | | |

- **ผ่านเมื่อ:** ตารางครบทุกแถวด้วยเลขจริง **ติดขัด:** จอขึ้น "จบแล้ว" ก่อนกรอกเสร็จ กด Program to Device อีกครั้ง อยากดูมุมเอียงบนหน้าปัด เปิด [`dash-tilt-angle`](https://ide.bentoedge.com/?example=dash-tilt-angle)

- **เพิ่มเติม 2 ถามบอร์ดว่ามีอะไร:** เปิด [`aiot-s01-10-board-knows-itself`](https://ide.bentoedge.com/?example=aiot-s01-10-board-knows-itself) ด้วย **Open in Python** แล้วกด **Program to Device** ผ่านเมื่อบอกได้ว่าบอร์ดมี LED กี่ดวง ปุ่มกี่ปุ่ม และ `machine` ของบอร์ดนี้ไม่มีคำสั่งใดที่โค้ดจากอินเทอร์เน็ตชอบเรียก
  - **ไม่มีบอร์ด (ทำที่บ้าน):** กด **Run on Emulator** ไม่ต้องใช้แผง **HW** จอ Emulator บอกจำนวน LED ปุ่ม และสิ่งที่ `machine` มี ช่อง **TERMINAL** พิมพ์ชุดเดียวกัน (Emulator ตอบตามบอร์ดจำลอง เทียบกับบอร์ดจริงในคาบ) <!-- emu-ok: ทางทำที่บ้านเมื่อไม่มีบอร์ด -->
- **เพิ่มเติม 4 หาข้อความที่ขึ้นในสามที่:** เปิด [`aiot-s01-01-first-line`](https://ide.bentoedge.com/?example=aiot-s01-01-first-line) แตะการ์ด **Playground** บนจอบอร์ด กด **Program to Device** แล้วหาข้อความในสามที่: ป้ายบนจอบอร์ด ลิ้นชัก Console (แตะปุ่ม **Console** สีเขียวมุมขวาล่างของจอบอร์ด) และช่อง **TERMINAL** ใต้ตัวแก้โค้ดของ BENTO IDE **ติดขัด:** จอดำหรือเงียบ แปลว่ายังไม่ได้อยู่หน้า Playground แตะการ์ด Playground ก่อน แล้วส่งใหม่
  - **ไม่มีบอร์ด (ทำที่บ้าน):** กด **Run on Emulator** (Emulator เปิดหน้า Playground ให้เอง ไม่ต้องแตะการ์ด) อ่านป้ายบนจอ Emulator แตะปุ่ม **☰** สีเขียวมุมขวาล่างของจอเพื่อเปิดลิ้นชัก Console แล้วดูช่อง **TERMINAL** ครบสามที่ <!-- emu-ok: ทางทำที่บ้านเมื่อไม่มีบอร์ด -->
- **เพิ่มเติม 6 จอบรรยากาศบนบอร์ด:** เปิด [`hmi-ambient-evening`](https://ide.bentoedge.com/?example=hmi-ambient-evening) ปล่อย `SCENE_IP = ""` ว่างไว้ กด **Program to Device** รอจนจอ Eva ขึ้นภาพ แตะโคมไฟบนจอ Eva ดูไฟ LED ดวงจริงบนบอร์ด แล้วแก้ประโยคไทยในแถวใดแถวหนึ่งของ `LINES` (บรรทัด 63–65) เป็นประโยคของตัวเอง ส่งอีกครั้ง หมุนลูกบิดจนประโยคนั้นขึ้นจอ ผ่านเมื่อแตะโคมไฟแล้ว LED บนบอร์ดเปิด/ปิดตาม และประโยคที่แก้ขึ้นจอ (ทุกแถวใน `LINES` มีสองภาษา)
  - **ไม่มีบอร์ด (ทำที่บ้าน):** กด **Run on Emulator** แล้วคลิกป้าย **ไฟ ปิด** บนจอ Emulator ไฟ **RGB** ในแผง **HW** ติด คลิกอีกครั้งดับ <!-- emu-ok: ทางทำที่บ้านเมื่อไม่มีบอร์ด -->

**เพิ่มเติม 8 เลือกภารกิจของแถวตัวเอง แล้วอ่านภารกิจ:**

**ไม่มีบอร์ด (ทำที่บ้าน):** ขั้นนี้ใช้ Emulator อยู่แล้ว ถ้ายังไม่วาง 5 บรรทัดจาก Scene จอขึ้น SIM ได้เลย <!-- emu-ok: ทางทำที่บ้านเมื่อไม่มีบอร์ด -->

1. เลือกกลุ่มของเราจากตารางในหน้า [สนามของฉัน](../../tracks/MY_SCENE_th.md)
2. ใน Scene เปิดระบบของกลุ่ม แผงล่างขวากดแท็บ **ภารกิจ** เลือกภารกิจ 1 ข้อ อ่านชื่อ บรรทัด **เริ่มด้วย …** และหมายเหตุ **ก่อนเริ่ม:**
3. ใน IDE เปิดตัวอย่างของกลุ่ม (ตัวอย่างบน Eva Kit ในตาราง) ด้วย **Open in Python** ในแผง **OUTLINE** คลิก `on_<id ของภารกิจ>()`
4. ใน IDE วาง 5 บรรทัดที่คัดลอกจากแผง **ต่อบอร์ด** ของ Scene ทับบรรทัด 1–6 (เช็ก: บรรทัด 1 ขึ้นต้น `BROKER =` และมี `PREFIX` บรรทัดเดียว) แล้วกด **Run on Emulator** (วิธีเดียวกับกิจกรรม 4 ตอน (1) <!-- emu-ok: Scene mode-1 teaching -->) ก่อนส่งลงบอร์ด คืน `SCENE_IP = ""` แล้วกด **Program to Device** ให้ Eva Kit รันโหมด SIM
- **ผ่านเมื่อ:** ภาพแท็บภารกิจที่เลือก และชื่อฟังก์ชัน `on_<id ของภารกิจ>()` ที่ตอบภารกิจนั้น (ตัวอย่างระดับ basic ของทั้ง 8 แถว ไม่แก้โค้ดแล้วภารกิจขึ้น **ผ่าน**) **ติดขัด:** Emulator ยังขึ้น SIM แปลว่ายังไม่ได้วาง 5 บรรทัด หรือยังไม่ได้กด Allow ใน Chrome

- **เพิ่มเติม 9 ลูกบิดเลือกสี:** เปิด [`ui-potentiometer-rgb`](https://ide.bentoedge.com/?example=ui-potentiometer-rgb) ด้วย **Open in Python** กด **Program to Device** แล้วหมุนลูกบิดบน Eva Kit **ควรเห็น:** จอขึ้น `Source: Potentiometer` เลข **POT** และสีเปลี่ยนตามลูกบิด **ผ่านเมื่อ:** บอกได้ว่าลูกบิดกี่ % ได้สีอะไร อย่างน้อย 2 ตำแหน่ง
  - **ไม่มีบอร์ด (ทำที่บ้าน):** กด **Run on Emulator** แล้วหมุนลูกบิด **POTEN** ในแผง **HW** (ภาพ A) จอ Emulator เปลี่ยนสีตาม เช่น 50 % เป็นสีฟ้าอมเขียว `#00FFFF` <!-- emu-ok: ทางทำที่บ้านเมื่อไม่มีบอร์ด -->

<img src="../../slides/img/steps9/s02/x9-emu.webp" alt="ภาพ A ลูกบิด POTEN ในแผง HW ของ BENTO Emulator ที่ 50 เปอร์เซ็นต์" width="420">

<img src="../../slides/img/steps9/s02/x9-eva.webp" alt="ภาพ B จอ Eva Kit จริงขึ้น Source: Potentiometer ที่ลูกบิด 0 เปอร์เซ็นต์ เป็นสีแดง" width="420">

## 5. สนามของฉัน: Design Thinking สัปดาห์นี้

ขั้น **Empathize** ใช้ใบงาน `design-thinking/dt-1-empathize_th.md` วิดีโอสองเรื่องอยู่ในหน้า "การบ้าน" ของสไลด์

- เลือกคน 1 คนที่ **ทำงานอยู่หน้างานจริง** ในสายงานที่สนใจ (พนักงานโรงงาน ช่างซ่อมบำรุง เกษตรกร คนเลี้ยงปลา ผู้ดูแลผู้สูงอายุ พยาบาล ช่างอาคาร พนักงานคลังสินค้า เจ้าของร้าน ...)
- นัดคุย 20–30 นาทีก่อนคาบ 5 (โทร วิดีโอคอล หรือไปหน้างานจริงก็ได้)

ถาม "เรื่องที่เกิดขึ้นจริงครั้งล่าสุด" ไม่ถาม "อยากได้อะไร" เช่น

1. เล่าวันทำงานเมื่อวานให้ฟังหน่อย ช่วงไหนเหนื่อยที่สุด
2. ครั้งล่าสุดที่มีอะไรเสียหรือผิดปกติ รู้ได้อย่างไร รู้ช้าไปกี่นาที
3. ตอนนี้ต้องเดินไปดูอะไรด้วยตาตัวเองบ้าง วันละกี่รอบ
4. ถ้าอยู่ไกลจากหน้างาน อยากรู้เรื่องอะไรเป็นอย่างแรก
5. เคยลองใช้อุปกรณ์หรือแอปอะไรแล้วเลิกใช้ เพราะอะไร

- จดคำพูดจริง (quote) อย่างน้อย 3 ประโยค **ห้ามจดชื่อ เบอร์ หรือข้อมูลที่ระบุตัวคนได้ลงในรีโปหรือคลิป** ใช้ "พนักงานซ่อมบำรุง โรงงาน A" แทน

## 6. คลิปประจำสัปดาห์ที่ 2: ผสมวิดเจ็ตกับฮาร์ดแวร์ (ส่งก่อนคาบถัดไป)

**คลิปความรู้** คาบนี้เริ่มใช้บอร์ดกับจอ LVGL แล้ว วิดเจ็ตเดี่ยวง่ายเกินไป คลิปจึงให้แต่ละคนเลือกตัวอย่าง 2 ตัวในหัวข้อที่ได้ แล้วสอนหลักการและเทคนิคเบื้องหลังโค้ดให้คนทั่วไปที่ยังไม่รู้เรื่องนี้เข้าใจ

โค้ชสุ่มหัวข้อให้คุณ 1 ข้อจากตารางนี้ แล้วประกาศผลให้ทั้งห้อง รวมคุณ 3–4 คนจะได้หัวข้อเดียวกัน แต่ละคนยกตัวอย่างจากหน้างานของตัวเอง คลิปจึงไม่ซ้ำกัน เลือกตัวอย่าง 2 ตัวจากหัวข้อที่ได้ คนในหัวข้อเดียวกันต่างกันที่คู่ตัวอย่าง และเทคนิคหรือกับดักที่แต่ละคนอธิบาย

| หัวข้อ | ลวดลาย | ทิศทาง | ตัวอย่างให้เลือก | เทคนิค | กับดักมือใหม่ |
|---|---|---|---|---|---|
| **b1** จอสั่งฮาร์ดแวร์ (UI → HW) | แตะหรือเลื่อนบนจอ แล้ว Eva Kit ทำงานจริง เหตุการณ์ clicked, toggled, value_changed → gpio.led เปิด ปิด หรือหรี่ และ ui.tone | จอ → บอร์ด สั่งงาน | [ตอนที่ 2 · UI→HW · 03. LED Control (Eva Kit)](https://ide.bentoedge.com/?example=aiot-lvgl-sec2-eva-ex03-led-control) · [สวิตช์สลับไฟบนจอ (Switch Toggle, Eva Kit)](https://ide.bentoedge.com/?example=aiot-lvgl-sec2-eva-ex04-switch-toggle) · [ปุ่มและสไลเดอร์คุมไฟจริง (HW LED Control, Eva Kit)](https://ide.bentoedge.com/?example=aiot-lvgl-sec2-eva-ex06-hw-led-control) · [เสียงตอบรับตอนแตะปุ่ม (Sound feedback)](https://ide.bentoedge.com/?example=aiot-s04-05-sound-feedback) | เช็ก ev["handle"] ว่าเป็นวิดเจ็ตตัวไหน · แปลง 0–255 เป็น 0–100 % | ลืมเช็ก ev["handle"] แล้วปุ่มไหนถูกกดก็ทำงานเหมือนกันหมด |
| **b2** ฮาร์ดแวร์ขึ้นหน้าปัด (HW → ค่าเดียวบนจอ) | เซนเซอร์หรือปุ่มจริงหนึ่งตัวขับวิดเจ็ตหนึ่งตัว ลูกบิด → Arc, เอียงบอร์ด → Arc หรือ Scale, BMM350 → Compass + Seg7, ปุ่มจริง → Led | บอร์ด → จอ แสดงผล | [หน้าปัดวงแหวนตามลูกบิด (Arc Gauge, Eva Kit)](https://ide.bentoedge.com/?example=aiot-lvgl-sec3-eva-ex02-arc-gauge) · [วงแหวนบอกมุมเอียงซ้ายขวา (Arc Roll Indicator)](https://ide.bentoedge.com/?example=aiot-lvgl-sec3-ex09-arc-roll) · [หน้าปัดเข็มบอกมุมก้มเงย (Scale Pitch Indicator)](https://ide.bentoedge.com/?example=aiot-lvgl-sec3-ex10-scale-pitch) · [เข็มทิศพร้อมตัวเลของศา (Compass readout)](https://ide.bentoedge.com/?example=aiot-s08-06-compass-readout) · [สถานะปุ่มจริงบนจอ (HW Button Status, Eva Kit)](https://ide.bentoedge.com/?example=aiot-lvgl-sec2-eva-ex07-hw-button-status) | แปลงช่วงดิบเป็นมุมหรือ 0–100 · อัปเดตเฉพาะตอนค่าเปลี่ยน (เข็มทิศ: เกิน 1 องศา) · Seg7 ใช้ .text() ส่วน .value() เงียบ | Seg7 ต้องใช้ .text() ถ้าใช้ .value() จะเงียบ ไม่ขึ้นตัวเลขและไม่มี error |
| **b3** ค่าตามเวลา (HW → Chart และ Bar) | เก็บค่าจากเซนเซอร์ซ้ำ ๆ แล้ววาดเป็นเส้นหรือแถบ ความเร่ง ไจโร และระดับเสียง | บอร์ด → จอ แสดงผลตามเวลา | [กราฟความเร่ง XYZ จาก BMI270 (Accelerometer Chart)](https://ide.bentoedge.com/?example=aiot-lvgl-sec3-ex03-accel-chart) · [Gyroscope 3-Axis Chart](https://ide.bentoedge.com/?example=dash-gyro-chart) · [เครื่องวัดระดับเสียงในห้อง (Sound level meter)](https://ide.bentoedge.com/?example=aiot-s08-02-mic-sound-level-meter) | add_series สร้างเส้นข้อมูล · อัตราเก็บค่ากับความกว้างกราฟ · ปรับสเกลให้พอดี min/max ของกราฟ | ช่วง min/max ของกราฟต้องครอบช่วงค่าเซนเซอร์ ไม่งั้นเส้นติดขอบกราฟ |
| **b4** วงปิดและหลายหน้าจอ | สัมผัสเข้า แล้วจอและ LED ตอบกลับ และเซนเซอร์หลายตัวบนหลายแท็บ แถบสัมผัส CAPSENSE → Seg7 + Bar + LED, Tabview สามแท็บ | สัมผัส → จอ + LED และเซนเซอร์หลายตัว → แท็บ | [สไลเดอร์สัมผัสหรี่ไฟ (CapSense dimmer)](https://ide.bentoedge.com/?example=aiot-s05-01-capsense-dimmer) · [แดชบอร์ดสามแท็บจากเซนเซอร์จริง (Real Sensor Dashboard, Eva Kit)](https://ide.bentoedge.com/?example=aiot-lvgl-sec3-eva-ex08-real-dashboard) | คงค่าล่าสุดไว้เมื่อยกนิ้วออก · จัดหน้าจอด้วยแท็บ | ตอนยกนิ้วค่าดิบติดลบได้ ถ้าใช้ตรง ๆ จอและ LED จะกระโดด ต้องค้างระดับล่าสุดไว้ |

คนดูคือคนทั่วไปที่ยังไม่รู้เรื่องนี้ ไม่ใช่เฉพาะเพื่อนในห้อง คลิปยาวไม่เกิน 2:00 นาที เล่าเป็นเรื่องให้คนฟังเข้าใจ ตามลำดับนี้

1. คลิปนี้ช่วยให้เข้าใจอะไร บอกตั้งแต่ต้น ชื่อคลิปคือสิ่งที่คนดูจะเข้าใจ เป็นคำง่าย ๆ เช่น "แตะปุ่มบนจอแล้วไฟจริงติดได้อย่างไร" คนดูคือคนทั่วไปที่ไม่มีพื้นฐาน
2. ทำงานอย่างไร สร้างวิดเจ็ต → อัปเดตค่า → รับเหตุการณ์หรืออ่านฮาร์ดแวร์ ชี้บรรทัดโค้ดคู่กับสิ่งที่เปลี่ยนบนจอ อธิบายศัพท์เทคนิคทุกคำให้เข้าใจง่าย
3. เทคนิคและข้อผิดพลาด เขียนอย่างไรให้ทำงานดี และมือใหม่มักพลาดตรงไหน ตามที่การ์ดบอก
4. สรุป ตอนนี้คนดูเข้าใจอะไรแล้ว ใน 1–2 ประโยค

ภาพในคลิปคือหน้าจอของตัวอย่างที่กำลังรัน จาก Emulator หรือ Eva Kit ใช้ประกอบคำอธิบาย

เกณฑ์ตรวจ 4 ข้อ ตัดสินโดยให้คนที่ไม่มีพื้นฐานดูแล้วเข้าใจ

- [ ] บอกตั้งแต่ต้นว่าช่วยให้เข้าใจอะไร ชัดสำหรับคนที่ไม่มีพื้นฐาน
- [ ] สามขั้นชี้ทั้งบรรทัดโค้ดและสิ่งที่เปลี่ยนบนจอ ศัพท์ทุกคำมีคำอธิบาย
- [ ] เทคนิคและข้อผิดพลาดถูกต้อง
- [ ] สรุปได้ว่าคนดูเข้าใจอะไรแล้ว

- ยาวไม่เกิน 2:00 นาที · แนะนำแนวตั้ง 9:16 (แนวนอนก็ได้)
- ส่งที่ [space.bentoedge.com](https://space.bentoedge.com) ด้วยบัญชี @go.buu.ac.th (วิธีโพสต์: สไลด์คาบ 1 และ [clips/README_th.md](../../clips/README_th.md))
- ห้ามมีรหัส Wi-Fi รหัสผ่าน PIN ชื่อจริง หรือ IP ในคลิป ข้อห้ามมีเท่านี้: รหัสลับ (รหัสผ่าน PIN รหัสจับคู่ โทเคน) และข้อมูลส่วนตัวของคนอื่น
- กติกาเต็มและวิธีสุ่ม: [clips/README_th.md](../../clips/README_th.md)

## 7. สรุปท้ายคาบ (5 นาที)

เมื่อจบคาบนี้
1. ฉันบอกได้ว่าจอคือต้นไม้ของ widget และลูปแก้ค่าของชิ้นเดิมด้วย `arc.value(p)`
2. ฉันหมุนลูกบิดหรือแตะแถบสัมผัสแล้วเห็นตัวเลขบนจอเปลี่ยนตามมือ และบอกได้ว่าจอแบบไหนที่ลูกค้ายอมจ่าย
3. ฉันชี้การ์ด Emulator บนเครื่องเดียวกัน ในตัวช่วยตั้งค่า และบอกได้ว่าทำไม Eva ขึ้น SIM
4. ฉันอ่านการ์ดภารกิจของ Scene แยกผล ผ่าน ไม่ผ่าน ยังตัดสินไม่ได้ ได้ และบอกได้ว่าตัวเลขมาจากบอร์ดหรือ Scene จำลอง

กิจกรรมที่ผ่าน (0–5), ความมั่นใจ (1–5), ติดตรงไหน 1 ประโยค และพรุ่งนี้จะลองอะไร

ส่งเป็นบรรทัดเดียวในกลุ่มของคลาส (หรือแบบฟอร์มที่โค้ชแจก):

```
s02 | กิจกรรม _ | มั่นใจ _/5 | ติด: ____________ | ต่อไป: ____________
```

## 8. ติดขัด?

| อาการ | ลองทำ |
|---|---|
| ปุ่ม Program to Device เป็นสีเทา | ยังไม่ได้ Connect ให้กด Connect แล้วเลือกพอร์ต KitProg3 |
| Chrome ไม่เห็นพอร์ตของบอร์ด | ดูว่าเสียบช่อง KitProg3 ตามที่โค้ชชี้<br>เปลี่ยนสาย USB-C เป็นสายที่ส่งข้อมูลได้<br>เปลี่ยนพอร์ตบนเครื่อง<br>ใช้ Chrome หรือ Edge เท่านั้น |
| ส่งสำเร็จ 100% แต่จอบอร์ดเงียบ | แตะการ์ด **Playground** บนหน้าหลักของบอร์ดก่อน แล้วส่งใหม่ |
| จอบอร์ดค้างหรือดำหลังส่ง | ถอดสายทุกเส้นราว 10 วินาที แล้วเสียบใหม่ |
| Hello World จบแล้วแต่ภาพยังค้างบนจอ | ปกติ ตัวอย่างคงจอไว้ 2 วินาทีแล้วจบ widget ยังอยู่บนจอ |
| ไม่เจอปุ่ม **เปิดตัวช่วยตั้งค่า** ใน Scene | กด **ตั้งค่า** › **การเชื่อมต่อ** › **เครือข่าย** ก่อน ยังไม่เจอ อ่านการ์ด ① จากภาพในกิจกรรม 2 แล้วเรียกโค้ช |
| ขึ้น `OSError` ตอนอ่านเซนเซอร์ช่วงแรก | หลังรีเซ็ต แกนที่อ่านเซนเซอร์ยังไม่พร้อมราว 13–16 วินาที ตัวอย่างดักไว้แล้ว รอสักครู่ |
| เรียก `sensors.init()` แล้วได้ `OSError` | บน Eva Kit ไม่ต้องเรียก บัสเซนเซอร์เป็นของแกนจอ ใช้ `sensors.snapshot()` แทน |
| `MemoryError` หรือโปรแกรมใหญ่ส่งไม่ลง | Eva Kit มีเพดานหน่วยความจำของโปรแกรม เลือกแถวที่เล็กกว่า หรือกด RESET แล้วส่งใหม่ |
| Smart HMI ขึ้นคำว่า SIM | ถูกต้องสำหรับวันนี้ เพราะ `SCENE_IP` ว่าง จอจึงยังไม่ได้ต่อ Scene ห้ามเดา IP เพราะ IP ที่ไม่มีอยู่ทำให้บอร์ดค้างนาน |
| reTerminal ไม่ยอมรับ PIN | ดูว่าพิมพ์ PIN ที่ Settings › BENTO IDE และ PIN ยังไม่หมดอายุ หรือกด Program to Device ใหม่เพื่อขอ PIN ใหม่ |
| โค้ชบอกให้ลงเฟิร์มแวร์ใหม่ | ทำตามหัวข้อ **ลงเฟิร์มแวร์ใหม่ (เฉพาะเมื่อโค้ชบอก)** ใต้ตารางนี้ |
| IDE ให้เลือกบอร์ดครั้งแรก | คลิกการ์ด **PSoC Edge Eval Kit** คือ Eva Kit อย่าเลือกการ์ด Dev Kit ที่ถูกเน้นไว้เป็นค่าแรก |
| กดลิงก์ id ในใบงานแล้วได้ IDE แท็บใหม่ที่ยังไม่ได้ Connect | สาย USB ใช้ได้ทีละแท็บ ใช้ลิงก์ไว้ดูโค้ดหรือลองบน Emulator งานบนบอร์ดให้เปิดจาก **Examples** ในแท็บที่ Connect ไว้ |
| ไม่เห็นแผง Virtual Hardware Console ใต้จอจำลอง | กด **HW** ที่หัวแผง BENTO EMULATOR |
| ค่า `az` ราว 9.8 ตอนวางบอร์ดราบ | คือแรงโน้มถ่วง ไม่ใช่ค่าผิด |
| ไม่แน่ใจว่าค่าไหนขยับในเพิ่มเติม 1 | ดูคอมเมนต์ "ใบ้" ท้ายไฟล์ |
| เปิดตัวอย่างแล้ว IDE ยังไม่เปลี่ยนเป็นบอร์ด reTerminal | ที่ **Welcome** คลิกการ์ด **BENTO RPi (reTerminal)** ก่อนเปิดตัวอย่าง เปิดตัวอย่างแล้วบอร์ดของ IDE ไม่เปลี่ยนตามให้เอง |

### ลงเฟิร์มแวร์ใหม่ (เฉพาะเมื่อโค้ชบอก)

1. ใน **BENTO IDE** กด **Welcome** ที่แถบบน
2. ใน **BENTO IDE** คลิกการ์ด **PSoC Edge Eval Kit**
3. ใน **BENTO IDE** แผง **BENTO Firmware — PSoC Edge Eval Kit** กด **Flash this board**
4. ใน **BENTO IDE** หน้าต่าง **Remote Flash** กดชื่อระบบของเครื่องคุณ (**macOS**, **Windows** หรือ **Linux**) เพื่อดาวน์โหลด **TESAIoT Programmer**

<img src="../../slides/img/steps9/s02/fw-1.webp" width="720" alt="ขั้น 1 ถึง 4: ปุ่ม Welcome การ์ด PSoC Edge Eval Kit ปุ่ม Flash this board และปุ่ม macOS">

5. ใน **คอมพิวเตอร์** ติดตั้งไฟล์ที่ดาวน์โหลดมา
6. ใน **คอมพิวเตอร์** เปิดโปรแกรม **TESAIoT Programmer**
7. ที่**บอร์ด** เสียบสาย USB เข้าช่อง KitProg3
8. ใน **TESAIoT Programmer** สลับเป็นโหมด **Remote** แล้วเปิดโปรแกรมทิ้งไว้

<img src="../../slides/img/steps9/s02/fw-2.webp" width="720" alt="ขั้น 5 ถึง 8: คำแนะนำติดตั้ง หน้าต่าง TESAIoT Programmer ปุ่ม Remote และช่อง USB ของบอร์ด">

9. ใน **BENTO IDE** กด **I’m ready**
10. ใน **TESAIoT Programmer** ใส่รหัสจากช่อง **SESSION** ที่หน้า IDE แสดง ลงในช่อง **XXXX-XXXX** แล้วกด **Connect**
11. ใน **BENTO IDE** เมื่อปุ่มล่างเปลี่ยนจาก **Waiting for Programmer to pair…** เป็น **Flash this board** กดปุ่มนั้น แล้วรอ **Flash complete**
12. ที่**บอร์ด** ถอดสายทุกเส้น รอราว 10 วินาที
13. ที่**บอร์ด** เสียบสายกลับ

<img src="../../slides/img/steps9/s02/fw-3.webp" width="720" alt="ขั้น 9 ถึง 13: ปุ่ม I’m ready ช่องใส่รหัสใน TESAIoT Programmer ปุ่มล่างของหน้าต่าง และสาย USB">

ผลที่ควรเห็น: ในหน้าต่าง Remote Flash ขึ้น **Flash complete** หลังเสียบสายกลับ จอบอร์ดติดอีกครั้ง

