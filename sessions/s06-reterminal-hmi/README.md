# คาบที่ 6 จอหน้างานบน reTerminal: Smart HMI และ HMI Studio

> **ชุดเก่า ไม่ใช้อ้างอิง** · ชุดปัจจุบันของคาบ 6: [สไลด์](../../slides/v2-s06.html) · [ใบงาน](../../worksheets/v2-s06.md)

- **หลักสูตร:** Embedded Systems Integration
- **คาบที่:** 6 จาก 15 ใช้เวลา 3 ชั่วโมง
- **อุปกรณ์:** BENTO IDE บนโน้ตบุ๊กกับ reTerminal ของตัวเอง (บอร์ดมีปัญหา: Run on Emulator), Eva Kit ใช้เฉพาะลองเล่น LVGL ขั้น 5 และความสามารถเพิ่มเติม
- **สไลด์:** [slides/esi-s06.html](../../slides/esi-s06.html)

<!-- glance -->
<img src="../../slides/img/ex/hmi-industry-scene-basic.webp" alt="ภาพหน้าจอของจริงที่เกี่ยวกับคาบนี้" width="560">

**ตอนจบคาบ เราจะได้:** จอ HMI ของเราเองที่ปรับหน้าตาใน HMI Studio และส่งลง reTerminal ของตัวเองด้วยการจับคู่ BENTO PIN

| ชอบลงมือก่อน | ชอบอ่านหลักก่อน | ชอบดูตัวอย่างก่อน |
|---|---|---|
| เปิด `hmi-industry-scene-basic` กด Open in Python แล้วกด Program to Device (บอร์ดมีปัญหา: Run on Emulator) | อ่านหน้า "ลองเล่น: Python สั่ง LVGL วาด ถ้ามาถามช้า จอจะตอบช้า" ในสไลด์ก่อน แล้วค่อยเริ่มกิจกรรม 1 | ดูภาพด้านบน แล้วบอกตัวเองว่าจอนี้ตอบคำถามอะไรให้คนหน้างาน |

ติดตรงไหนแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย
<!-- /glance -->

> หลักของคาบนี้: **ถามก่อนว่าใครดูจอ และดูแล้วจะตัดสินใจอะไร แล้วค่อยเลือกวิดเจ็ต**

## 1. เมื่อจบคาบ ทำอะไรได้

- **LO1** รันจอ Smart HMI บน reTerminal ได้เอง อ่านจอใน 3 วินาที จับคู่ reTerminal ด้วย PIN แล้วส่งลงจอด้วย **Program to Device** ได้ (บอร์ดมีปัญหา: Run on Emulator)
- **LO2** เปิดแถว Smart HMI ด้วย **Open in HMI Studio** แล้วเปลี่ยนตำแหน่ง ขนาด ข้อความ และสีหลักของแอป (จากชุดสีที่บอร์ดแสดงได้ตรง) ของจอขนาด 853x480 ได้
- **LO3** เพิ่มวิดเจ็ต 1 ชิ้นพร้อมเหตุการณ์แบบไม่เขียนโค้ด (เมื่อแตะ ให้ แสดงข้อความเป็น หรือ แสดง/ซ่อน) แล้วกด **Emulator** ใน Studio ให้ Studio เขียนโค้ดลงตัวแก้ไข
- **LO4** ชี้ใน `main.py` ได้ว่าส่วนไหน Studio เขียน (ระหว่างบรรทัดเครื่องหมาย `# >>> HMI Studio: ...` กับ `# <<< HMI Studio: ...`) และส่วนไหนเป็นของเรา
- **LO5** อธิบายหลักของ LVGL ที่ใช้ทุกจอได้ 3 ข้อ คือสร้างวิดเจ็ตครั้งเดียว สั่งจอเฉพาะค่าที่เปลี่ยน และเรียก `ui.poll()` ทุกรอบ และบอกได้ว่าจอ 3 ระดับ กล่อง (`parent=`) แท็บ สีสถานะ ภาษาไทย และเสียงตอบรับ ใช้ทำอะไร (LVGL ขั้น 5)
- **LO6** ตรวจจอของตัวเองด้วยรายการ **มาตรฐาน Smart HMI 13 ข้อ** (ข้อ 1–9 อ่านจากโค้ด) แล้วแก้ข้อที่ไม่ผ่านได้ 1 ข้อ

### วันนี้ทำอะไร และใช้จริงที่ไหน

| ทำอะไร | ตัวอย่างหรือภารกิจ | ใช้จริงที่ไหน |
|---|---|---|
| ลองเล่น LVGL ขั้น 5 จอ 3 ระดับ กล่อง แท็บ สี ไทย และเสียง | [`hmi-industry-3level-reterminal`](https://ide.bentoedge.com/?example=hmi-industry-3level-reterminal) และตัวอย่าง Eva Kit `aiot-s04-14-container-coordinates` `aiot-s04-10-tabview-second-screen` `aiot-s04-05-sound-feedback` | หัวหน้ากะหาเครื่องที่หยุดได้ในไม่กี่วินาที โดยไม่ต้องไล่อ่านทั้งจอ |
| กิจกรรม 1 รันจอโรงงาน อ่านใน 3 วินาที แก้ 1 จุด และส่งลง reTerminal (บอร์ดมีปัญหา: Run on Emulator) | [`hmi-industry-scene-basic`](https://ide.bentoedge.com/?example=hmi-industry-scene-basic) (ภารกิจ Scene `air_low`) การ์ด **BENTO RPi (reTerminal)** | ผู้คุมสายบรรจุขวดเหลือบดูจอ แล้วรู้ว่าลมอัดตกก่อนเครื่องหยุด (ทดสอบ 3 วินาทีเป็นเกณฑ์ของคอร์ส) |
| กิจกรรม 2 เลือกและรันจอหน้างานของสายงานเรา | แถว `hmi-*-scene-basic` ของสายงานเรา | เจ้าหน้าที่เหลือบดูจอแล้วรู้ใน 3 วินาทีว่ามีเรียกค้างไหม |
| กิจกรรม 3 แต่งจอใน HMI Studio | แถวเดียวกับกิจกรรม 2 | ปรับคำ ตำแหน่ง และสีของจอให้ตรงหน้างานจริง โดยไม่ต้องพิมพ์ตำแหน่งเอง |
| กิจกรรม 4 เพิ่มปุ่มที่แตะแล้วป้ายเปลี่ยน แล้วเก็บเป็น .zip | [`hmi-elder-care-scene-basic`](https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic) (ภารกิจ Scene `med_cabinet`) | ปุ่ม "แจ้งหัวหน้ากะ" บนจอบ้านพักผู้สูงอายุ ที่เจ้าหน้าที่แตะแล้วเห็นว่าแจ้งแล้ว |
| งานรวม ตรวจจอตามรายการ 13 ข้อ | จอจากกิจกรรม 4 | ตรวจจอก่อนส่งมอบให้ลูกค้า ด้วยรายการเดียวกันทุกครั้ง |

ภารกิจ Scene ของแต่ละสายงานอยู่ในตารางกิจกรรม 2 วันนี้ยังไม่ต่อ Scene (`SCENE_IP = ""`) ภารกิจใช้ต่อในคาบ 9

## 2. จังหวะ 3 ชั่วโมง (โค้ชกับนักกีฬา)

| เวลา | ช่วง | ใครทำอะไร |
|---|---|---|
| 0:00 | ดูคลิปเพื่อนและโค้ชสุ่มถามสด | เปิดคลิปความรู้ของคาบ 5 หัวข้อละ 1 คลิป ถามคนละ 1 ข้อ |
| 0:20 | ปูพื้นก่อนลงมือ 3 ภาพ ภาพละราว 4 นาที (โค้ชทำ 1 นาที ผู้เรียนลอง 3 นาที) | ① Python สั่ง LVGL วาด: ผู้เรียนแก้ `sleep_ms(50)` ใน `tiny-tank` เป็น `3000` แล้วแตะปั๊มดูจอตอบช้า ② เลือกวิดเจ็ตจากคำถาม: ผู้เรียนเปิด `hmi-logistics-scene-basic` หาตัวเลขที่อยู่ที่เดิมตลอด (HUD) ③ LVGL ขั้น 5: ผู้เรียนเปิด `hmi-industry-3level-reterminal` แตะหมุดลงลึก 3 ระดับ วิดีโอ 3 เรื่องดูเป็นการบ้าน |
| 0:40 | ลงมือ: กิจกรรม 1, 2 และ 3 ตามลำดับ | ทำคนเดียวบน reTerminal ของตัวเอง (โค้ชแจ้ง BENTO PIN ของเครื่องให้ทีละคน) บอร์ดมีปัญหา: ใช้ BENTO Emulator ติดเกิน 5 นาที ดูกล่อง "ถ้าไม่เห็นแบบนี้" ในสไลด์ |
| 1:50 | พัก 10 นาที | |
| 2:00 | กิจกรรม 4 | เหตุการณ์แบบไม่เขียนโค้ด และบันทึกโปรเจกต์ .zip |
| 2:20 | งานรวม | ตรวจจอ 13 ข้อ และทดสอบ 3 วินาทีกับเพื่อน |
| 2:45 | ด่านของคาบและสรุปท้ายคาบ | โค้ชติ๊ก 3 ข้อ ผู้เรียนบันทึกท้ายคาบ 1 บรรทัด การบ้านอยู่ในหัวข้อ "การบ้าน" |

## 3. เตรียมสนาม (ทำก่อนเริ่มกิจกรรม)

ส่วนของนักกีฬา (ทำบนโน้ตบุ๊ก):

- [ ] เปิด **BENTO IDE** ที่ `https://ide.bentoedge.com/` ด้วย Chrome หรือ Edge ครั้งแรกที่เปิด IDE จะมีหน้า EULA ให้กดยอมรับก่อน
- [ ] หน้า **Welcome** ของ IDE เลือกการ์ด **BENTO RPi (reTerminal)** (กดตามภาพในหัวข้อ "ลองเล่น (1/3)")
- [ ] จดชื่ออุปกรณ์ `ret-<เลขโต๊ะ>` ไว้ตั้ง `CLIENT` ใช้เลขโต๊ะ ไม่ใช้ชื่อจริงหรือรหัสประจำตัว
- [ ] เปิดใบงาน `design-thinking/dt-2-define_th.md` ของตัวเองไว้

ส่วนของ reTerminal (นักกีฬาทำกับเครื่องของตัวเอง ขั้นจับคู่ดูกิจกรรม 1):

- [ ] เสียบไฟ reTerminal รอหน้า BENTO ขึ้น แล้วต่อ Wi-Fi วงเดียวกับโน้ตบุ๊ก (หน้าแรกดูแถว **Wi-Fi** ยังไม่ต่อ: แตะปุ่ม Wi-Fi มุมขวาบน)
- [ ] ขอ BENTO PIN ของเครื่องจากโค้ช (โค้ชเป็นผู้แจ้ง ไม่จดลงใบงานหรือคลิป)

### reTerminal ต่างจาก Eva Kit ตรงไหน

| เรื่อง | reTerminal | Eva Kit |
|---|---|---|
| บทบาทในคอร์ส | จอหน้างานและเกตเวย์ | อุปกรณ์ภาคสนาม (เซนเซอร์และ Edge AI) |
| จอ | 5 นิ้ว ใช้งานเป็น 853x480 (BENTO Emulator แสดง 1280x720) | 800x480 |
| ต่อกับ IDE | PIN ผ่านเครือข่าย | สาย USB (KitProg3) |
| ปุ่มจริง | F1 F2 F3 O (และ TOP ในเฟิร์มแวร์ใหม่) | ปุ่มผู้ใช้และแผ่นสัมผัส CapSense |
| เซนเซอร์บนตัว | ไม่มี ตัวอย่างที่อ่านเซนเซอร์ใช้บน Eva Kit เท่านั้น | IMU BMI270 แม่เหล็ก BMM350 ลูกบิด แผ่นสัมผัส ไมโครโฟน (ไม่มีเซนเซอร์อุณหภูมิและความชื้น) |
| MQTT | ก่อน 2.3.3 ใช้แบบธรรมดาเท่านั้น ส่วน 2.3.3 ขึ้นไปใช้ MQTTs กับ Scene ที่จับคู่แล้วได้ | ธรรมดา และ MQTTs (`mqtt.connect(tls=True)` กับ Scene ที่จับคู่แล้ว หรือโมดูล `tesaiot` ดูคาบ 5) |
| Modbus TCP | มี (คาบ 7) ตัวอย่าง `modbus-*` รันบน reTerminal | ไม่มี |

## 4. กิจกรรมของวันนี้ (ทำคนเดียวได้ทุกกิจกรรม)

กิจกรรมสูงสุดที่ผ่านคือระดับของวันนี้ (0–5) จดไว้ตอนสรุปท้ายคาบ ติดเกิน 5 นาที ดูหัวข้อ "ติดขัด?" ท้ายใบงานฉบับเว็บ แล้วค่อยเรียกโค้ช

วิธีอ่านภาพ: เลขวงกลมในภาพตรงกับเลขขั้นใต้ภาพ ทำทีละเลข

### ปูพื้นก่อนลงมือ: ดูจอแล้วทาย

<img src="../../slides/img/steps/s06/s06-p4-vocab-dots.webp" alt="จอถังน้ำกับปุ่มปั๊ม มีตัวอักษร A และ B" width="640">

A `ui.poll()` ถามคิวการแตะทุกรอบ ปุ่ม เปิด/ปิดปั๊ม จึงตอบเมื่อแตะ B `pct.text(...)` สั่งป้ายเฉพาะค่าที่เปลี่ยน เลขกลางวงแหวนจึงตามระดับน้ำ

#### ลองเล่น (1/3): เลือกบอร์ด แล้วเปิด tiny-tank

<img src="../../slides/img/steps/s06/s06-st-tank1b.webp" alt="ปุ่ม Welcome บนแถบบน เลข 1 ; ปุ่มกากบาทปิดหน้าต่าง Welcome เลข 4 ; ลูกศรขวาของแถวการ์ดบอร์ด เลข 2 ; การ์ด BENTO RPi (reTerminal) เลข 3 ; หน้าต่างที่เปิดหลังกดลิงก์ tiny-tank เลข 5 ที่ชื่อ เลข 6 ที่ปุ่ม Open in Python" width="640">

*เลข 5 = หน้าต่างที่เปิดหลังกดลิงก์*

1. ใน **BENTO IDE** แถบบน กด **Welcome**
2. ใน **BENTO IDE** หน้าต่าง Welcome ขอบขวา กด **›** จนเห็นการ์ด reTerminal (จาก Eva Kit 2 ครั้ง)
3. ใน **BENTO IDE** กดการ์ด **BENTO RPi (reTerminal)**
4. ใน **BENTO IDE** มุมขวาบนของหน้าต่าง กด **×**
5. ในเบราว์เซอร์ หน้าคอร์สนี้ กดลิงก์ [`tiny-tank`](https://ide.bentoedge.com/?example=tiny-tank)
6. ใน **BENTO IDE** หน้าต่างตัวอย่าง กด **Open in Python**

- **ควรเห็น:** โค้ดขึ้นในแท็บ **Python** บรรทัดแรกคือ `SCENE_IP = ""`

#### ลองเล่น (2/3): ส่งลงบอร์ด แล้วแตะปุ่ม

<img src="../../slides/img/steps/s06/s06-st-tank2.webp" alt="ปุ่ม Program to Device ของ BENTO IDE เลข 1 ; หน้าต่าง Upload Successful ของ reTerminal ปุ่ม OK เลข 2 ; จอ reTerminal จริง ปุ่ม เปิด/ปิดปั๊ม เลข 3" width="640">

*ปุ่มและหน้าต่าง Upload Successful ถ่ายจาก BENTO IDE ตอนต่อ reTerminal จริง (reTerminal ไม่ถาม Replace ครั้งแรกถาม PIN ก่อน) จอล่างคือ reTerminal จริง*

1. ใน **BENTO IDE** แถบเครื่องมือ กด **Program to Device**
2. ใน **BENTO IDE** หน้าต่าง **Upload Successful** กด **OK**
3. ที่จอ **reTerminal** แตะปุ่ม **เปิด/ปิดปั๊ม**

- **ควรเห็น:** ข้อความข้างไฟเปลี่ยนเป็น "ปั๊ม P-1: เดิน" ทันที
- **ถ้าไม่เห็นแบบนี้:** IDE ขึ้นการ์ดขอ PIN: ยังไม่จับคู่ ทำ [กิจกรรม 1 ขั้น 2](#rt-pair) แล้วกลับมาตรงนี้ / บอร์ดมีปัญหา: **Run on Emulator**

#### ลองเล่น (3/3): ให้โปรแกรมหลับ 3 วินาที

<img src="../../slides/img/steps/s06/s06-st-tank3.webp" alt="บรรทัด time.sleep_ms(50) ในตัวแก้ไข เลข 1 ; ปุ่ม Program to Device ของ BENTO IDE เลข 2 ; หน้าต่าง Upload Successful ของ reTerminal ปุ่ม OK เลข 3 ; จอ tiny-tank ใน Emulator ปุ่ม เปิด/ปิดปั๊ม เลข 4 ; บรรทัด time.sleep_ms(3000) ที่แก้กลับ เลข 5" width="640">

*ภาพจาก BENTO IDE และ BENTO Emulator / ปุ่มและหน้าต่าง Upload Successful ถ่ายจาก BENTO IDE ตอนต่อ reTerminal จริง (reTerminal ไม่ถาม Replace ครั้งแรกถาม PIN ก่อน)*

1. ใน **BENTO IDE** บรรทัดสุดท้าย แก้ `50` เป็น `3000`
2. ใน **BENTO IDE** แถบเครื่องมือ กด **Program to Device**
3. ใน **BENTO IDE** หน้าต่าง **Upload Successful** กด **OK**
4. ที่จอ **reTerminal** แตะปุ่มอีกครั้ง แล้วนับในใจ
5. ใน **BENTO IDE** บรรทัดสุดท้าย แก้ `3000` กลับเป็น `50`

- **ควรเห็น:** จอตอบช้า การแตะรอในคิวจนกว่า `ui.poll()` รอบถัดไป

<img src="../../slides/img/ex/hmi-logistics-scene-basic.webp" alt="จอห้องเย็น" width="640">

หาตัวเลขและป้ายที่ลอยอยู่บนภาพห้องเย็น (HUD)

#### ลองเล่น หา HUD (1/2): ส่งจอห้องเย็นลง reTerminal

<img src="../../slides/img/steps/s06/s06-st-logi1.webp" alt="หน้าต่างที่เปิดหลังกดลิงก์ hmi-logistics-scene-basic เลข 1 ที่ชื่อ เลข 2 ที่ปุ่ม Open in Python ; ปุ่ม Program to Device ของ BENTO IDE เลข 3 ; หน้าต่าง Upload Successful ของ reTerminal ปุ่ม OK เลข 4" width="640">

*เลข 1 = หน้าต่างที่เปิดหลังกดลิงก์*

*ปุ่มและหน้าต่าง Upload Successful ถ่ายจาก BENTO IDE ตอนต่อ reTerminal จริง (reTerminal ไม่ถาม Replace ครั้งแรกถาม PIN ก่อน)*

1. ในเบราว์เซอร์ หน้าคอร์สนี้ กดลิงก์ [`hmi-logistics-scene-basic`](https://ide.bentoedge.com/?example=hmi-logistics-scene-basic)
2. ใน **BENTO IDE** หน้าต่างตัวอย่าง กด **Open in Python**
3. ใน **BENTO IDE** แถบเครื่องมือ กด **Program to Device**
4. ใน **BENTO IDE** หน้าต่าง **Upload Successful** กด **OK**

- **ควรเห็น:** จอ reTerminal ขึ้นจอห้องเย็น
- **ถ้าไม่เห็นแบบนี้:** ขึ้นหน้าต่าง **Replace the code in the editor?** กดปุ่มม่วง **เปิด Smart HMI: …** (โค้ดเดิมเก็บในประวัติ) / บอร์ดมีปัญหา: **Run on Emulator**

#### ลองเล่น หา HUD (2/2): อ่านจอ 30 วินาที

<img src="../../slides/img/steps/s06/s06-st-logi2.webp" alt="จอห้องเย็น เลข 1 ที่ตัวเลขอุณหภูมิใหญ่ เลข 2 ที่แถบล่าง" width="640">

*ภาพจาก BENTO Emulator โปรแกรมเดียวกับที่รันบน reTerminal*

1. ที่จอ **reTerminal** ดู 30 วินาที จดตัวเลขใหญ่ที่อยู่ที่เดิมตลอด
2. ที่จอ **reTerminal** หาแถบล่าง: ป้าย SIM และตัวนับ OK WARN ALARM

- **ควรเห็น:** อุณหภูมิห้องเย็นตัวใหญ่ไม่ย้ายที่ ค่าปกติสีหม่น ป้ายสถานะอยู่แถบล่าง
- **ถ้าไม่เห็นแบบนี้:** จอเป็น 800x480: Welcome ยังเป็น Eva Kit กลับไปเลือก **BENTO RPi (reTerminal)**

<img src="../../slides/img/steps/s06/s06-p11-color-crop.webp" alt="การ์ดสถานะสายการผลิตใช้สีคู่กับคำ" width="480">

สีมาคู่กับคำเสมอ จอนี้ยังใช้เขียวและแดงตอนปกติ จึงยังไม่ตรงหลักใช้สีเด่นเฉพาะตอนผิดปกติ

### ลองเล่น LVGL ขั้น 5: จอ 3 ระดับ แตะหมุดแล้วลงลึก
- **ตัวอย่าง:** [`hmi-industry-3level-reterminal`](https://ide.bentoedge.com/?example=hmi-industry-3level-reterminal)
- **ทายก่อนรัน:** จอ 853x480 จอเดียว จะให้ดูทั้งโรงงานและรายละเอียด 6 เครื่องได้อย่างไร
#### จอ 3 ระดับ (1/2): ส่งลง reTerminal

<img src="../../slides/img/steps/s06/s06-st-lv1.webp" alt="หน้าต่างที่เปิดหลังกดลิงก์ hmi-industry-3level-reterminal เลข 1 ที่ชื่อ เลข 2 ที่ปุ่ม Open in Python ; ปุ่ม Program to Device ของ BENTO IDE เลข 3 ; หน้าต่าง Upload Successful ของ reTerminal ปุ่ม OK เลข 4" width="640">

*เลข 1 = หน้าต่างที่เปิดหลังกดลิงก์*

*ปุ่มและหน้าต่าง Upload Successful ถ่ายจาก BENTO IDE ตอนต่อ reTerminal จริง (reTerminal ไม่ถาม Replace ครั้งแรกถาม PIN ก่อน)*

1. ในเบราว์เซอร์ หน้าคอร์สนี้ กดลิงก์ [`hmi-industry-3level-reterminal`](https://ide.bentoedge.com/?example=hmi-industry-3level-reterminal)
2. ใน **BENTO IDE** หน้าต่างตัวอย่าง กด **Open in Python**
3. ใน **BENTO IDE** แถบเครื่องมือ กด **Program to Device**
4. ใน **BENTO IDE** หน้าต่าง **Upload Successful** กด **OK**

- **ควรเห็น:** จอ reTerminal ขึ้น "สายบรรจุขวด PET ภาพรวมโรงงาน"
- **ถ้าไม่เห็นแบบนี้:** ไม่มีภาพโรงงาน: การ์ดใน **Welcome** ไม่ใช่ reTerminal / บอร์ดมีปัญหา: **Run on Emulator**

#### จอ 3 ระดับ (2/2): แตะหมุดแล้วลงลึก

<img src="../../slides/img/steps/s06/s06-st-lv2.webp" alt="ระดับ 1 ภาพรวมโรงงาน หมุด PRESS 01 เลข 1 ; ระดับ 2 สายพาน L-3 หมุด CNC 1-2 เลข 2 ; ระดับ 3 หน้าเครื่อง CNC 1-2 ปุ่ม กลับ เลข 3" width="640">

*ภาพจาก BENTO Emulator โปรแกรมเดียวกับที่รันบน reTerminal*

1. ที่จอ **reTerminal** แตะหมุด **PRESS 01**
2. ที่จอ **reTerminal** แตะหมุด **CNC 1-2**
3. ที่จอ **reTerminal** มุมขวาบน แตะ **&lt; กลับ**

- **ควรเห็น:** ทุกระดับมีหน้าของตัวเอง สีฟ้าสดคือของที่แตะได้ เตือนมีทั้งสีและรูปทรง

ระดับ 1: ทั้งโรงงานปกติไหม / ระดับ 2: สถานีไหนช้า / ระดับ 3: เครื่องนี้เป็นอะไร ต้องทำอะไร

- **แนวคิดของขั้น 5** (ลองบน Eva Kit ด้วยการ์ด **PSoC Edge Eval Kit** บอร์ดมีปัญหา: รันบน Emulator):

  | แนวคิด | ลองที่ไหน | โมดูล `ui` ทำได้แค่ไหน |
  |---|---|---|
  | กล่อง (`parent=`) | [`aiot-s04-14-container-coordinates`](https://ide.bentoedge.com/?example=aiot-s04-14-container-coordinates) ป้าย 3 ใบพิมพ์ x=24 y=56 เหมือนกัน แต่ขึ้นคนละที่ | ส่ง Panel หรือหน้าแท็บให้ `parent=` |
  | แท็บ หลายหน้า | [`aiot-s04-10-tabview-second-screen`](https://ide.bentoedge.com/?example=aiot-s04-10-tabview-second-screen) และจอ 3 ระดับด้านบน | `ui.Tabview` กับ `add_tab()` หรือล้างจอแล้วสร้างหน้าใหม่ |
  | จานสีสถานะ | กิจกรรม 1 (แก้ `AIR_LOW`) | ตั้งสีทีละชิ้นด้วย `.color()` |
  | ภาษาไทย | จอ reTerminal จริงในกิจกรรม 1 | เลือกได้แค่ขนาดด้วย `value=` ไทยใช้ 20 ขึ้นไป |
  | เสียงตอบรับ (ลำโพง) | Eva Kit: [`aiot-s04-05-sound-feedback`](https://ide.bentoedge.com/?example=aiot-s04-05-sound-feedback) แตะ **ยืนยัน** ได้ยินเสียง ตัวนับบนจอเดิน | `ui.sfx()` และ `ui.tone()` ดังเฉพาะตอนสถานะเปลี่ยน (ทำตามหัวข้อ "LVGL ต่อลำโพง" ด้านล่าง) |

  โมดูล `ui` ที่เราใช้ไม่มี style, flex/grid, lv_timer และการเลือกฟอนต์ ของเหล่านี้อยู่ในจอของเฟิร์มแวร์ที่เขียนด้วย C วันนี้รู้เป็นแนวคิด
- **ผ่านเมื่อ:** ลงไปถึงระดับ 3 แล้วกลับขึ้นมาได้ และบอกได้ว่าแต่ละระดับตอบคำถามอะไร

### LVGL ต่อลำโพง: แตะปุ่มแล้วฟังเสียง (Eva Kit)

#### LVGL ต่อลำโพง (1/3): เลือก Eva Kit แล้วเปิดตัวอย่าง

<img src="../../slides/img/steps/s06/s06-st-snd1.webp" alt="ปุ่ม Welcome บนแถบบน เลข 1 ; ปุ่มกากบาทปิดหน้าต่าง Welcome เลข 3 ; การ์ด PSoC Edge Eval Kit เลข 2 ; หน้าต่างตัวอย่าง aiot-s04-05-sound-feedback เลข 4 ที่ชื่อ เลข 5 ที่ปุ่ม Open in Python" width="640">

*เลข 4 = หน้าต่างที่เปิดหลังกดลิงก์*

1. ใน **BENTO IDE** แถบบน กด **Welcome**
2. ใน **BENTO IDE** กดการ์ด **PSoC Edge Eval Kit**
3. ใน **BENTO IDE** มุมขวาบนของหน้าต่าง กด **×**
4. ในเบราว์เซอร์ หน้าคอร์สนี้ กดลิงก์ [`aiot-s04-05-sound-feedback`](https://ide.bentoedge.com/?example=aiot-s04-05-sound-feedback)
5. ใน **BENTO IDE** หน้าต่างตัวอย่าง กด **Open in Python**

- **ควรเห็น:** โค้ด "เสียงตอบรับตอนแตะปุ่ม" ขึ้นในแท็บ **Python**

#### LVGL ต่อลำโพง (2/3): ต่อ Eva Kit แล้วส่งโปรแกรม

<img src="../../slides/img/steps/s06/s06-st-snd2.webp" alt="ปุ่ม Connect มุมขวาบน เลข 1 ; หน้าต่างเลือกพอร์ตของ Chrome แถว KitProg3 เลข 2 ; หน้าต่างเลือกพอร์ต ปุ่ม Connect เลข 3 ; ปุ่ม Program to Device เลข 4 ; หน้าต่างถาม Replace on the board ปุ่ม Replace เลข 5 ; หน้าต่าง Upload Successful ปุ่ม OK เลข 6" width="640">

*ภาพจาก BENTO IDE ใน Chrome ตอนต่อ Eva Kit จริง*

> **เช็กก่อนต่อบอร์ด:** ที่จอบอร์ด หน้า Home › การ์ด **BENTO Playground** ถ้ายังมีโปรแกรมเก่ารันอยู่ ให้ลบก่อน
> - กดปุ่มถังขยะที่แถวบนของหน้า (ถ้าขึ้น **Tap again** ให้กดซ้ำ)
> - ถ้าโปรแกรมเต็มจอ ให้แตะมุมซ้ายบนของจอ › **Delete** › **Tap again**
>
> บอร์ดจะเริ่มใหม่เอง ถ้าข้ามขั้นนี้ TERMINAL จะขึ้น `[MQTT] Connecting to …` เองทั้งที่ยังไม่ได้รันอะไร

1. ใน **BENTO IDE** มุมขวาบน กด **Connect**
2. ในเบราว์เซอร์ หน้าต่างพอร์ตของ Chrome กดแถว **KitProg3**
3. ในเบราว์เซอร์ หน้าต่างเดียวกัน กด **Connect**
4. ใน **BENTO IDE** แถบเครื่องมือ กด **Program to Device**
5. ใน **BENTO IDE** หน้าต่าง **Replace … on the board?** กด **Replace** (ไม่ขึ้นก็ข้าม)
6. ใน **BENTO IDE** หน้าต่าง **Upload Successful** กด **OK**

- **ควรเห็น:** มุมบนของ IDE ขึ้น **Connected** แล้วจอ Eva Kit ขึ้นปุ่ม 3 ปุ่ม
- **ถ้าไม่เห็นแบบนี้:** ไม่มีแถว KitProg3: ตรวจสาย USB / บอร์ดมีปัญหา: **Run on Emulator**

#### LVGL ต่อลำโพง (3/3): แตะปุ่มบนจอ ฟังเสียง

<img src="../../slides/img/steps/s06/s06-st-snd3.webp" alt="จอเสียงตอบรับ เลข 1 ปุ่ม ยืนยัน เลข 2 ปุ่ม ปฏิเสธ เลข 3 ปุ่ม ไล่โน้ต เลข 4 ตัวนับ" width="640">

*ภาพจาก BENTO Emulator ก่อนแตะ จอเดียวกับบน Eva Kit*

1. ที่จอ **Eva Kit** แตะ **ยืนยัน**
2. ที่จอ **Eva Kit** แตะ **ปฏิเสธ**
3. ที่จอ **Eva Kit** แตะ **ไล่โน้ต**
4. ที่จอ **Eva Kit** ดูกรอบตัวนับกับเสียงล่าสุด

- **ควรเห็น:** ทุกครั้งที่แตะ มีเสียงจากบอร์ด และตัวนับเพิ่ม
- **ถ้าไม่เห็นแบบนี้:** ตัวนับเดินแต่เงียบ: ตรวจลำโพงและระดับเสียง ตัวนับไม่เดิน: กด **Program to Device** ใหม่

### กิจกรรม 1 รันจอโรงงาน อ่านใน 3 วินาที แล้วแก้ 1 จุด
- **ตัวอย่าง:** [`hmi-industry-scene-basic`](https://ide.bentoedge.com/?example=hmi-industry-scene-basic) (ภารกิจ Scene `air_low` ใช้ต่อคาบ 9)
- **ใช้จริงที่ไหน:** ผู้คุมสายบรรจุขวดเหลือบดูจอ แล้วรู้ว่าลมอัดตกก่อนเครื่องหยุด (ทดสอบ 3 วินาทีเป็นเกณฑ์ของคอร์ส)
- **เป้า:** ส่งจอโรงงานลง reTerminal ของตัวเอง อ่านให้ออกใน 3 วินาที แก้เกณฑ์ 1 จุดแล้วดูสีเปลี่ยน (บอร์ดมีปัญหา: Run on Emulator)
- **ทายก่อนรัน:** ตัวเลขไหนบนจอจะใหญ่ที่สุด และอะไรบนจอจะมีสี
#### กิจกรรม 1 ขั้น 1 (1/3): กลับมาที่ reTerminal แล้วเปิดจอโรงงาน

<img src="../../slides/img/steps/s06/s06-st-a1a.webp" alt="ปุ่ม Welcome บนแถบบน เลข 1 ; ปุ่มกากบาทปิดหน้าต่าง Welcome เลข 4 ; ลูกศรขวาของแถวการ์ดบอร์ด เลข 2 ; การ์ด BENTO RPi (reTerminal) เลข 3 ; หน้าต่างที่เปิดหลังกดลิงก์ hmi-industry-scene-basic เลข 5 ที่ชื่อ เลข 6 ที่ปุ่ม Open in Python" width="640">

*เลข 5 = หน้าต่างที่เปิดหลังกดลิงก์*

1. ใน **BENTO IDE** แถบบน กด **Welcome**
2. ใน **BENTO IDE** หน้าต่าง Welcome ขอบขวา กด **›** 2 ครั้ง จนเห็นการ์ด reTerminal (เห็นแล้วไม่ต้องกด)
3. ใน **BENTO IDE** กดการ์ด **BENTO RPi (reTerminal)**
4. ใน **BENTO IDE** มุมขวาบนของหน้าต่าง กด **×**
5. ในเบราว์เซอร์ หน้าคอร์สนี้ กดลิงก์ [`hmi-industry-scene-basic`](https://ide.bentoedge.com/?example=hmi-industry-scene-basic)
6. ใน **BENTO IDE** หน้าต่างตัวอย่าง กด **Open in Python**

- **ควรเห็น:** โค้ดขึ้นในแท็บ **Python** บรรทัดแรกคือ `SCENE_IP = ""`
- **ถ้าไม่เห็นแบบนี้:** หน้าต่างตัวอย่างยังโหลดอยู่ รอจนปุ่ม Open in Python ขึ้น

#### กิจกรรม 1 ขั้น 1 (2/3): ส่งลงบอร์ด แล้วอ่านใน 3 วินาที

<img src="../../slides/img/steps/s06/s06-st-a1b.webp" alt="ปุ่ม Program to Device ของ BENTO IDE เลข 1 ; หน้าต่าง Upload Successful ของ reTerminal ปุ่ม OK เลข 2 ; จอ reTerminal บน BENTO Emulator สายบรรจุขวด เลข 3 ที่ความเร็วสาย" width="640">

*ปุ่มและหน้าต่าง Upload Successful ถ่ายจาก BENTO IDE ตอนต่อ reTerminal จริง (reTerminal ไม่ถาม Replace ครั้งแรกถาม PIN ก่อน) จอล่างคือ BENTO Emulator (reTerminal)*

1. ใน **BENTO IDE** แถบเครื่องมือ กด **Program to Device**
2. ใน **BENTO IDE** หน้าต่าง **Upload Successful** กด **OK**
3. ที่จอ **reTerminal** มอง 3 วินาที แล้วหันหน้าหนี ตอบ: กี่ขวดต่อนาที ปกติไหม จริงหรือจำลอง

- **ควรเห็น:** ตัวเลขใหญ่สุดคือความเร็วสาย ป้าย SIM สีเหลืองมุมล่างซ้าย
- **ถ้าไม่เห็นแบบนี้:** IDE ขึ้นการ์ดขอ PIN: ยังไม่จับคู่ ทำขั้น 2 ก่อน / บอร์ดมีปัญหา: **Run on Emulator**

<img src="../../slides/img/steps/s06/s06-p3-answer-crop.webp" alt="ตัวเลขความเร็วสาย" width="640">

คำตอบใน 3 วินาที: ตัวเลขใหญ่สุดคือความเร็วสาย ใต้เลขมีแถบ ดี และ เสีย

#### กิจกรรม 1 ขั้น 1 (3/3): แก้เกณฑ์ลม 1 จุด

<img src="../../slides/img/steps/s06/s06-st-a1c.webp" alt="บรรทัด AIR_LOW = 5.5 เลข 1 ; ปุ่ม Program to Device ของ BENTO IDE เลข 2 ; หน้าต่าง Upload Successful ของ reTerminal ปุ่ม OK เลข 3 ; จอโรงงานใน Emulator หลังแก้ เลข 4 ที่บรรทัดโต๊ะสะสมและลมสีเหลือง ; บรรทัด AIR_LOW = 7.0 ที่แก้กลับ เลข 5" width="640">

*ภาพจาก BENTO IDE และ BENTO Emulator / ปุ่มและหน้าต่าง Upload Successful ถ่ายจาก BENTO IDE ตอนต่อ reTerminal จริง (reTerminal ไม่ถาม Replace ครั้งแรกถาม PIN ก่อน)*

1. ใน **BENTO IDE** ใต้ `# ===== ตั้งค่า =====` แก้ `AIR_LOW = 5.5` เป็น `7.0`
2. ใน **BENTO IDE** แถบเครื่องมือ กด **Program to Device**
3. ใน **BENTO IDE** หน้าต่าง **Upload Successful** กด **OK**
4. ที่จอ **reTerminal** ดูบรรทัด "โต๊ะสะสม … ลม … bar"
5. ใน **BENTO IDE** บรรทัดเดิม แก้ `7.0` กลับเป็น `5.5`

- **ควรเห็น:** บรรทัดลมเป็นสีเหลือง เพราะลมจำลองราว 6.6 bar ต่ำกว่าเกณฑ์ใหม่
- **ถ้าไม่เห็นแบบนี้:** ไม่เหลือง: แก้แล้วกด **Program to Device** ใหม่หรือยัง

<img src="../../slides/img/steps/s06/s06-p18-header-dots.webp" alt="จอสายบรรจุขวด มีป้าย SIM และบรรทัดลม" width="640">

A `SCENE_IP = ""` ว่าง จอจึงใช้ค่าจำลองและขึ้นป้าย SIM B `show(w, key, s)` สั่งจอเฉพาะเมื่อข้อความเปลี่ยน

<a id="rt-pair"></a>

#### กิจกรรม 1 ขั้น 2: จับคู่ reTerminal กับ BENTO IDE ด้วย PIN

**ข้ามได้** ถ้าจับคู่ไว้แล้วตั้งแต่คาบ 2 ไปขั้น 3 เลย

<img src="../../slides/img/steps/s06/s06-st-pair1b.webp" alt="หน้าแรกของ reTerminal เลข 1 ที่แถว Wi-Fi เลข 2 ที่ไอคอน Settings ปิดชื่อสถานที่และเลขที่อยู่ด้วยกล่องดำ ; หน้า Settings ของ reTerminal แถบซ้าย แถว BENTO IDE เลข 3 ; ปุ่ม Program to Device ของ BENTO IDE เลข 4 ; ที่ควรเห็น การ์ด Program your BENTO RPi ช่อง PIN ปิดด้วยกล่องดำ" width="640">

*ภาพจากจอ reTerminal จริงและ BENTO IDE ปิดข้อมูลส่วนตัวด้วยกล่องดำ*

1. ที่จอ **reTerminal** หน้าแรก ดูแถว **Wi-Fi** ต้องต่อวงเดียวกับโน้ตบุ๊ก
2. ที่จอ **reTerminal** หน้าแรก แตะ **Settings**
3. ที่จอ **reTerminal** แถบซ้าย แตะ **BENTO IDE**
4. ใน **BENTO IDE** แถบเครื่องมือ กด **Program to Device**

- **ควรเห็น:** IDE ขึ้นการ์ด **Program your BENTO RPi** พร้อม PIN (ภาพล่าง)
- **ถ้าไม่เห็นแบบนี้:** ยังไม่ต่อ Wi-Fi: แตะปุ่ม **Wi-Fi** มุมขวาบนของ reTerminal ให้โค้ชช่วย

#### กิจกรรม 1 ขั้น 2: จับคู่ reTerminal กับ BENTO IDE ด้วย PIN (ต่อ)

<img src="../../slides/img/steps/s06/s06-st-pair2b.webp" alt="ช่อง PIN from BENTO IDE และแป้นตัวเลขบน reTerminal เลข 1 ; หน้าต่าง Enter your BENTO PIN เลข 2 ที่แป้นตัวเลข เลข 3 ที่ปุ่ม OK ; การ์ด Is this your board? ปุ่ม Yes เลข 4 ชื่อบอร์ดปิดด้วยกล่องดำ ; หน้าต่าง Upload Successful ของ reTerminal ปุ่ม OK เลข 5" width="640">

*ภาพจากจอ reTerminal จริงและ BENTO IDE ปิดข้อมูลส่วนตัวด้วยกล่องดำ*

1. ที่จอ **reTerminal** พิมพ์ PIN ที่ IDE โชว์ ลงช่อง **PIN from BENTO IDE**
2. ที่จอ **reTerminal** หน้าต่าง **Enter your BENTO PIN** ใส่ BENTO PIN ที่โค้ชบอก
3. ที่จอ **reTerminal** แตะ **OK**
4. ใน **BENTO IDE** การ์ด **Is this your board?** กด **Yes**
5. ใน **BENTO IDE** หน้าต่าง **Upload Successful** กด **OK**

- **ควรเห็น:** โปรแกรมรันบน reTerminal ครั้งต่อไปขึ้นแค่ **Upload Successful**
- **ถ้าไม่เห็นแบบนี้:** PIN หมดอายุ: กด **Program to Device** ใหม่ ไม่จด PIN ลงใบงานหรือคลิป

#### กิจกรรม 1 ขั้น 3: ส่งจอโรงงานลง reTerminal แล้วดูจอบอร์ด

<img src="../../slides/img/steps/s06/s06-st-a13.webp" alt="ปุ่ม Program to Device ของ BENTO IDE เลข 1 ; หน้าต่าง Upload Successful ของ reTerminal ปุ่ม OK เลข 2 ; จอ reTerminal บน BENTO Emulator เลข 3 ที่ป้าย SIM" width="640">

*ปุ่มและหน้าต่าง Upload Successful ถ่ายจาก BENTO IDE ตอนต่อ reTerminal จริง (reTerminal ไม่ถาม Replace ครั้งแรกถาม PIN ก่อน) จอล่างคือ BENTO Emulator (reTerminal)*

1. ใน **BENTO IDE** แถบเครื่องมือ กด **Program to Device**
2. ใน **BENTO IDE** หน้าต่าง **Upload Successful** กด **OK**
3. ที่จอ **reTerminal** หาป้าย **SIM จับคู่ BENTO IDE ใน Scene** มุมล่างซ้าย แล้วอ่านป้ายไทยให้ครบ

- **ควรเห็น:** จอสายบรรจุขวดบน reTerminal ตัวเลขใหญ่อยู่ที่เดิม ป้ายไทยอ่านออก
- **ถ้าไม่เห็นแบบนี้:** IDE ไปหน้าขอ PIN: ยังไม่จับคู่ ทำขั้น 2 ก่อน / บอร์ดมีปัญหา: **Run on Emulator**

- **ทำเอง:** ในตัวแก้ไข กด **Ctrl+F** (Mac: **Cmd+F**) พิมพ์ `สายบรรจุขวด PET` กด Enter แก้เป็นชื่อสายในหน้างานของเรา แล้วกด **Program to Device** อีกครั้ง

<img src="../../slides/img/steps/s06/s06-st-find.webp" alt="ช่องค้นหาในตัวแก้ไขของ BENTO IDE คำ สายบรรจุขวด PET ถูกไฮไลต์" width="520">

- **ผ่านเมื่อ:** ตอบคำถาม 3 วินาทีถูก บรรทัดลมเปลี่ยนสีหลังแก้ `AIR_LOW` และเล่าลำดับต่อ reTerminal ได้ 4 ขั้น (Program to Device, PIN ของ IDE, BENTO PIN ของเครื่อง, Is this your board?)
- **ติดขัด:** จอเป็น 800x480 แปลว่า Welcome ยังเป็น Eva Kit กลับไปเลือกการ์ดใหม่ PIN หมดอายุ กด **Program to Device** ใหม่เพื่อขอ PIN ใหม่ จับคู่ครั้งเดียวต่อคาบ กิจกรรมถัดไปส่งลงบอร์ดได้เลย

### จอแย่ vs จอดี: จอเดียวรวมทุกอย่าง กับจอ 3 ระดับ
- **ก่อน:** [`hmi-industry-scene-basic`](https://ide.bentoedge.com/?example=hmi-industry-scene-basic) จอเดียวรวมทุกอย่าง สายหยุดแล้วต้องไล่อ่านว่าเครื่องไหน
- **หลัง:** [`hmi-industry-3level-reterminal`](https://ide.bentoedge.com/?example=hmi-industry-3level-reterminal) ภาพรวม → สาย → หน้าเครื่อง (แนว ISA-101) หมุดที่ผิดปกติเท่านั้นที่มีสี
- **คุยกับเพื่อนข้างโต๊ะ:** อันไหนที่โรงงาน/SME ยอมจ่าย เพราะอะไร
- **ลองคิดต่อ (ข้อสันนิษฐาน ไม่ใช่ข้อเท็จจริง):** หาเครื่องที่หยุดได้ในไม่กี่วินาที เวลาสายหยุดสั้นลง. เห็นด้วยไหม เพราะอะไร
- **ลองต่อเอง:** จอ "ก่อน" ยังใช้สีเขียวกับคำ "สายเดิน" ถ้าทำให้ตอนปกติเป็นสีเทา จอจะดีขึ้นไหม จดคำตอบไว้ใช้ตอนแต่งจอในกิจกรรม 3

<img src="../../slides/img/steps/s06/s06-pvg-poor.webp" alt="จอเดียวรวมทุกอย่าง" width="640">

<img src="../../slides/img/guide/hmi-industry-3level-reterminal.webp" alt="จอ 3 ระดับ" width="640">

### กิจกรรม 2 เลือกและรันจอหน้างานของสายงานเรา
- **เป้า:** รันจอหน้างานหนึ่งแถวบน reTerminal ในโหมด SIM และอ่านว่าจอนี้ตอบคำถามอะไรของคนหน้างาน
- **ใช้จริงที่ไหน:** จอที่คนดูแลหน้างานเหลือบดูแล้วตัดสินใจ (คอร์สใช้ทดสอบ 3 วินาทีเป็นเกณฑ์ของตัวเอง) เช่น จอสายบรรจุขวดเตือนลมอัดตก จอบ้านพักผู้สูงอายุเตือนตู้ยาเปิดค้าง
เลือก 1 แถวจากตารางนี้ (คอลัมน์ภารกิจคือภารกิจ BENTO Scene ของแถวนั้น ใช้ต่อคาบ 9)

| สายงาน | id ใน Explorer | ภารกิจ Scene (คาบ 9) |
|---|---|---|
| โรงงานและเครื่องจักร | [`hmi-industry-scene-basic`](https://ide.bentoedge.com/?example=hmi-industry-scene-basic) | `air_low` ลมอัดตก |
| | [`hmi-machine-control-scene-basic`](https://ide.bentoedge.com/?example=hmi-machine-control-scene-basic) | ดูในหน้า Scene |
| ฟาร์มและน้ำ | [`hmi-water-supply-scene-basic`](https://ide.bentoedge.com/?example=hmi-water-supply-scene-basic), [`hmi-farm-scene-basic`](https://ide.bentoedge.com/?example=hmi-farm-scene-basic) | ดูในหน้า Scene |
| ผู้สูงอายุและสุขภาพ | [`hmi-elder-care-scene-basic`](https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic) | `med_cabinet` ตู้ยาเปิดค้างต้องเตือน |
| อาคาร พลังงาน และเมือง | [`hmi-building-scene-basic`](https://ide.bentoedge.com/?example=hmi-building-scene-basic) | `server_room_hot` เฝ้าห้องเซิร์ฟเวอร์ |
| | [`hmi-energy-scene-basic`](https://ide.bentoedge.com/?example=hmi-energy-scene-basic) | `overvoltage` อินเวอร์เตอร์ตัดเพราะแรงดันสูง |
| | [`hmi-city-ops-scene-basic`](https://ide.bentoedge.com/?example=hmi-city-ops-scene-basic) | `ambulance_route` เปิดเส้นทางรถพยาบาล |
| คีออสก์ คลังสินค้า และความปลอดภัย | [`hmi-pos-scene-basic`](https://ide.bentoedge.com/?example=hmi-pos-scene-basic) | `fridge_door` ประตูตู้แช่เปิดค้าง |
| | [`hmi-logistics-scene-basic`](https://ide.bentoedge.com/?example=hmi-logistics-scene-basic) | `man_trap` คนติดในห้องแช่แข็ง |
| | [`hmi-security-scene-basic`](https://ide.bentoedge.com/?example=hmi-security-scene-basic) | `supervisory` วาล์วสปริงเกอร์ปิด |

#### กิจกรรม 2 ขั้น 2 (1/2): เปิดแถวของเรา แล้วตั้ง CLIENT

<img src="../../slides/img/steps/s06/s06-st-a22a.webp" alt="หน้าต่างที่เปิดหลังกดลิงก์ hmi-elder-care-scene-basic เลข 1 ที่ชื่อ เลข 2 ที่ปุ่ม Open in Python ; หน้าต่าง Replace the code in the editor ปุ่มม่วง เลข 3 ; บรรทัดในตัวแก้ไขของ BENTO IDE ที่ต้องแก้หรือหา เลข 4" width="640">

*เลข 1 = หน้าต่างที่เปิดหลังกดลิงก์*

1. ในเบราว์เซอร์ หน้าคอร์สนี้ กดลิงก์แถวที่เลือก (ในภาพคือ [`hmi-elder-care-scene-basic`](https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic))
2. ใน **BENTO IDE** หน้าต่างตัวอย่าง กด **Open in Python**
3. ใน **BENTO IDE** ขึ้นหน้าต่าง **Replace the code in the editor?** กดปุ่มม่วง **เปิด Smart HMI: …** (ไม่ขึ้นก็ข้าม)
4. ใน **BENTO IDE** ใต้ `# ===== ตั้งค่า =====` แก้เป็น `CLIENT = "ret-<เลขโต๊ะ>"`

- **ควรเห็น:** `SCENE_IP = ""` ยังว่าง และ `CLIENT = "ret-07"` (โต๊ะ 07) ชื่อเดียวกับชื่อบอร์ดตอนจับคู่ใน Scene

#### กิจกรรม 2 ขั้น 2 (2/2): ส่งลงบอร์ด แล้วจดว่าวิดเจ็ตไหนตอบอะไร

<img src="../../slides/img/steps/s06/s06-st-a22b.webp" alt="ปุ่ม Program to Device ของ BENTO IDE เลข 1 ; หน้าต่าง Upload Successful ของ reTerminal ปุ่ม OK เลข 2" width="640">

<img src="../../slides/img/steps/s06/s06-st-a22c.webp" alt="จอ reTerminal บน BENTO Emulator แถวบ้านพักผู้สูงอายุ เลข 3 ที่ตัวเลขเรียกที่ยังเปิด" width="640">

*ปุ่มและหน้าต่าง Upload Successful ถ่ายจาก BENTO IDE ตอนต่อ reTerminal จริง (reTerminal ไม่ถาม Replace ครั้งแรกถาม PIN ก่อน) ภาพล่างคือ BENTO Emulator (reTerminal)*

1. ใน **BENTO IDE** แถบเครื่องมือ กด **Program to Device**
2. ใน **BENTO IDE** หน้าต่าง **Upload Successful** กด **OK**
3. ที่จอ **reTerminal** ดูจอ แล้วจดในสมุด: ใครยืนดู จอตอบ 3 คำถามอะไร วิดเจ็ตไหนตอบข้อไหน

- **ควรเห็น:** จอขึ้นป้าย **SIM จับคู่ BENTO IDE ใน Scene** **ผ่านเมื่อ** ชี้บนจอได้ว่าวิดเจ็ตไหนตอบคำถามไหน
- **ถ้าไม่เห็นแบบนี้:** ขึ้น SIM ถูกแล้วสำหรับวันนี้ อย่าเดา IP ใส่เอง / บอร์ดมีปัญหา: **Run on Emulator**

- **ผ่านเมื่อ:** reTerminal รันแถวที่เลือก มีป้าย **SIM สีเหลือง** และนักกีฬาชี้บนจอได้ว่าวิดเจ็ตไหนตอบคำถามไหน
- **ติดขัด:** ขึ้น SIM ถูกแล้วสำหรับวันนี้ อย่าเดา IP ใส่เอง

### กิจกรรม 3 แต่งจอใน HMI Studio โดยไม่พิมพ์ตำแหน่งเอง
- **ตัวอย่าง:** แถวเดียวกับกิจกรรม 2 (ตัวอย่างในภาพคือ [`hmi-elder-care-scene-basic`](https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic))
- **ใช้จริงที่ไหน:** ปรับคำ ตำแหน่ง และสีของจอให้ตรงหน้างานจริง โดยไม่ต้องพิมพ์ตำแหน่งเอง
- **เป้า:** ใช้ BENTO HMI Studio (Beta) แต่งจอของแถวจากกิจกรรม 2 แล้วให้ Studio เขียนโค้ดให้
#### กิจกรรม 3 ขั้น 1: เปิดแถวเดิมใน HMI Studio

<img src="../../slides/img/steps/s06/s06-st-a31.webp" alt="หน้าต่างที่เปิดหลังกดลิงก์ hmi-elder-care-scene-basic เลข 1 ที่ชื่อ เลข 2 ที่ปุ่ม Open in HMI Studio ; กล่อง Welcome back มุมขวาบน ปุ่มกากบาท เลข 3 ; แถบบนของ Studio ชื่อบอร์ด BENTO RPi (reTerminal) เลข 4" width="640">

*เลข 1 = หน้าต่างที่เปิดหลังกดลิงก์*

1. ในเบราว์เซอร์ หน้าคอร์สนี้ ตารางในกิจกรรม 2 กดลิงก์แถวเดียวกัน
2. ใน **BENTO IDE** หน้าต่างตัวอย่าง กด **Open in HMI Studio**
3. ใน **BENTO IDE** กล่อง **Welcome back — your code is restored** กด **×** (อย่ากด **Start fresh**)
4. ใน **BENTO IDE** แถบบนของ Studio ดูชื่อบอร์ด ต้องเป็น **BENTO RPi (reTerminal)**

- **ควรเห็น:** ภาพจอกลาง Studio เป็นแถวที่เลือก
- **ถ้าไม่เห็นแบบนี้:** ไม่มีปุ่ม Open in HMI Studio: แถวนั้นไม่มีแม่แบบ ใช้แถว Smart HMI / บอร์ดไม่ตรง: เลือกใน **Welcome** ก่อน

#### กิจกรรม 3 ขั้น 2 (1/2): แก้คำและตำแหน่ง

<img src="../../slides/img/steps/s06/s06-st-a32a.webp" alt="ภาพจอใน Studio ป้ายหัวจอ เลข 1 ; แผงขวา หัวข้อ เนื้อหา ช่อง ข้อความ เลข 2 ; แผงขวา หัวข้อ ตำแหน่งและขนาด ช่อง x เลข 3" width="640">

1. ใน **BENTO IDE** บนภาพจอของ Studio คลิกป้ายหัวจอ
2. ใน **BENTO IDE** แผงขวา ช่อง **ข้อความ** พิมพ์คำของหน้างานเรา
3. ใน **BENTO IDE** แผงขวา ช่อง **x** พิมพ์เลขใหม่ เช่น `32`

- **ควรเห็น:** ภาพจอเปลี่ยนตามทันที
- **ถ้าไม่เห็นแบบนี้:** ช่องที่ขึ้น **โปรแกรมกำหนด** แก้ใน Studio ไม่ได้ เลือกชิ้นอื่น

#### กิจกรรม 3 ขั้น 2 (2/2): เปลี่ยนสีหลักของแอป

<img src="../../slides/img/steps/s06/s06-st-a32b.webp" alt="ภาพจอใน Studio พื้นว่างแถวล่าง เลข 1 ; แผงขวา หัวข้อ หน้าจอ ช่อง สีหลักของแอป เลข 2 ; ชุดสีหลัก เลข 3" width="640">

1. ใน **BENTO IDE** บนภาพจอ คลิกที่ว่างแถวล่าง (เลิกเลือกชิ้น)
2. ใน **BENTO IDE** แผงขวา กดช่อง **สีหลักของแอป**
3. ใน **BENTO IDE** ในชุด **สีหลัก** กดสีที่ชอบ 1 สี

- **ควรเห็น:** สีเน้นบนภาพจอเปลี่ยน
- เลือกสีให้สงบ สีเด่นเก็บไว้ให้ของผิดปกติ
- **ถ้าไม่เห็นแบบนี้:** แผงขวาไม่ขึ้นหัวข้อ **หน้าจอ**: คลิกที่ว่างบนภาพจออีกครั้ง

#### กิจกรรม 3 ขั้น 3 (1/2): ให้ Studio เขียนโค้ดลงตัวแก้ไข

<img src="../../slides/img/steps/s06/s06-st-a33a.webp" alt="ปุ่ม Emulator ของ Studio เลข 1 ; หน้าต่าง ตัวแก้ไขมีโค้ดอยู่แล้ว ปุ่ม แทนที่ด้วย เลข 2 ; ปุ่มกากบาทปิด Studio ข้างแผง Emulator เลข 3 ; บรรทัด HMI Studio edits start ในตัวแก้ไข เลข 4" width="640">

1. ใน **BENTO IDE** แถบบนของ Studio กด **Emulator**
2. ใน **BENTO IDE** ถ้าขึ้นหน้าต่าง **ตัวแก้ไขมีโค้ดอยู่แล้ว** กด **แทนที่ด้วย …** (ไม่ขึ้น ทำข้อถัดไป)
3. ใน **BENTO IDE** แถบบนของ Studio กด **×**
4. ใน **BENTO IDE** ในโค้ด หาบรรทัด `# >>> HMI Studio: edits start`

- **ควรเห็น:** มีบรรทัดเครื่องหมายคู่ start กับ end
- **ถ้าไม่เห็นแบบนี้:** หาไม่เจอ: ค้นคำว่า `HMI Studio:`

<img src="../../slides/img/steps/s06/s06-p35-zoom.webp" alt="บน: ตัวแก้ไขบรรทัด 1 ถึง 7 B คือบรรทัด 7 edits start ล่างซ้าย: หัวจอใน Emulator มี C ล่างขวา: ป้าย SIM มี A" width="640">

A `SCENE_IP = ""` ป้าย SIM B `# >>> HMI Studio: edits start` เริ่มช่วงที่ Studio เขียน แก้มือในช่วงนี้จะถูกทับ C `_BENTO_EDITS` ตำแหน่งป้ายหัวจอ

#### กิจกรรม 3 ขั้น 3 (2/2): ตั้ง CLIENT อีกครั้ง แล้วส่งลงบอร์ด

<img src="../../slides/img/steps/s06/s06-st-a33b.webp" alt="บรรทัด CLIENT ใต้ ตั้งค่า เลข 1 ; ปุ่ม Program to Device ของ BENTO IDE เลข 2 ; หน้าต่าง Upload Successful ของ reTerminal ปุ่ม OK เลข 3" width="640">

*ภาพจาก BENTO IDE / ปุ่มและหน้าต่าง Upload Successful ถ่ายจาก BENTO IDE ตอนต่อ reTerminal จริง (reTerminal ไม่ถาม Replace ครั้งแรกถาม PIN ก่อน)*

1. ใน **BENTO IDE** ใต้ `# ===== ตั้งค่า =====` แก้เป็น `CLIENT = "ret-<เลขโต๊ะ>"`
2. ใน **BENTO IDE** แถบเครื่องมือ กด **Program to Device**
3. ใน **BENTO IDE** หน้าต่าง **Upload Successful** กด **OK**

- **ควรเห็น:** จอ reTerminal แสดงสิ่งที่แก้ **ผ่านเมื่อ** บอกได้ว่าบรรทัดไหน Studio เขียน บรรทัดไหนของเรา
- `CLIENT` กลับเป็นค่าแม่แบบ เพราะ Studio แทนโค้ดทั้งไฟล์
- **ถ้าไม่เห็นแบบนี้:** บอร์ดมีปัญหา: **Run on Emulator**

- **ผ่านเมื่อ:** จอ reTerminal (หรือจอ Emulator ของ Studio) แสดงหัวจอ ตำแหน่ง และสีที่แก้ และนักกีฬาชี้บรรทัดเครื่องหมายได้ พร้อมบอกว่าส่วนไหน Studio ดูแล ส่วนไหนเป็นโค้ดของเรา
- **ติดขัด:** กล่อง **Welcome back — your code is restored** ขึ้นมุมขวาบนและบังปุ่มบนแถบของ Studio กด **×** ปิดกล่อง อย่ากด **Start fresh**

### กิจกรรม 4 เพิ่มปุ่มที่แตะแล้วป้ายเปลี่ยน และเก็บงานเป็น .zip
- **ตัวอย่าง:** แถวจากกิจกรรม 2 (ตัวอย่างในภาพคือ [`hmi-elder-care-scene-basic`](https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic) ภารกิจ Scene `med_cabinet`)
- **ใช้จริงที่ไหน:** ปุ่ม "แจ้งหัวหน้ากะ" บนจอหน้างาน เจ้าหน้าที่แตะแล้วป้ายบอกว่าแจ้งแล้ว
- **เป้า:** เพิ่มวิดเจ็ต 1 ชิ้นที่ตอบคำถามของคนหน้างานที่จอเดิมยังไม่ตอบ และให้มันทำงานเมื่อแตะ
ใช้งานจากกิจกรรม 3 ก่อนเริ่ม เลือกคำถาม 1 ข้อจากสมุดกิจกรรม 2 ที่จอยังไม่ตอบ เช่น "ใครโทรหาหัวหน้ากะ"

#### กิจกรรม 4 ขั้น 1 (1/2): เพิ่มปุ่ม แล้วตั้งชื่อ

<img src="../../slides/img/steps/s06/s06-st-a41a.webp" alt="ปุ่ม HMI บนแถบเครื่องมือของ IDE เลข 1 ; กล่อง Welcome back ปุ่มกากบาท เลข 2 ; แถบซ้าย ปุ่ม วิดเจ็ต เลข 3 ; รายการวิดเจ็ต ปุ่ม ui.Button เลข 4 ; แผงขวา ช่อง ชื่อตัวแปร เป็น btn_call เลข 5" width="640">

1. ใน **BENTO IDE** แถบเครื่องมือ กด **HMI** (BENTO HMI Studio)
2. ใน **BENTO IDE** กล่อง **Welcome back — your code is restored** กด **×** (ไม่ขึ้นก็ข้าม)
3. ใน **BENTO IDE** แถบซ้ายของ Studio กด **วิดเจ็ต**
4. ใน **BENTO IDE** ในรายการ กด **ปุ่ม**
5. ใน **BENTO IDE** แผงขวา ช่อง **ชื่อตัวแปร** พิมพ์ `btn_call`

- **ควรเห็น:** ปุ่มใหม่ขึ้นบนภาพจอ

#### กิจกรรม 4 ขั้น 1 (2/2): เพิ่มป้าย แล้วตั้งชื่อ

<img src="../../slides/img/steps/s06/s06-st-a41b.webp" alt="รายการวิดเจ็ต ข้อความ เลข 1 ; แผงขวา ช่อง ชื่อตัวแปร เป็น lbl_call เลข 2 ; แถบซ้าย ปุ่ม ชั้น และรายชื่อ lbl_call btn_call เลข 3" width="640">

1. ใน **BENTO IDE** ในรายการวิดเจ็ต กด **ข้อความ**
2. ใน **BENTO IDE** แผงขวา ช่อง **ชื่อตัวแปร** พิมพ์ `lbl_call`
3. ใน **BENTO IDE** แถบซ้าย กด **ชั้น**

- **ควรเห็น:** แผง **ชั้น** มีชื่อ `btn_call` กับ `lbl_call`
- **ถ้าไม่เห็นแบบนี้:** ชิ้นใหม่ซ้อนกัน: แก้ x y อย่าวางทับป้ายสถานะ

#### กิจกรรม 4 ขั้น 2 (1/2): สั่งว่าแตะปุ่มแล้วป้ายไหนเปลี่ยน

<img src="../../slides/img/steps/s06/s06-st-a42a.webp" alt="แผง ชั้น แถว btn_call เลข 1 ; แผงขวา แท็บ เหตุการณ์ เลข 2 ปุ่ม เมื่อแตะ เลข 3 ; การ์ดเหตุการณ์ ปุ่ม หรือตั้งเอง เลข 4 ; ช่อง เลือกชิ้น เลข 5 ; ช่องเลือกชิ้นที่เลือก lbl_call แล้ว เลข 6" width="640">

1. ใน **BENTO IDE** แผง **ชั้น** กด `btn_call`
2. ใน **BENTO IDE** แผงขวา กดแท็บ **เหตุการณ์**
3. ใน **BENTO IDE** กด **+ เมื่อแตะ**
4. ใน **BENTO IDE** กด **หรือตั้งเอง** (ไม่มี: กด **+ เพิ่มสิ่งที่ทำ**)
5. ใน **BENTO IDE** กดช่อง **เลือกชิ้น…**
6. ใน **BENTO IDE** ในรายการ กด `lbl_call`

- **ควรเห็น:** การ์ดขึ้นช่อง **แสดงข้อความเป็น** ให้อัตโนมัติ

#### กิจกรรม 4 ขั้น 2 (2/2): พิมพ์ข้อความ แล้วลองแตะ

<img src="../../slides/img/steps/s06/s06-st-a42b.webp" alt="ช่องพิมพ์ข้อความใต้ แสดงข้อความเป็น เลข 1 ; ปุ่ม Emulator ของ Studio เลข 2 ; หน้าต่าง ตัวแก้ไขมีโค้ดอยู่แล้ว ปุ่ม แทนที่ด้วย เลข 3 ; จอ Emulator แตะปุ่มแล้วป้ายขึ้น แจ้งแล้ว รอหัวหน้ากะ เลข 4 ที่ปุ่ม" width="640">

1. ใน **BENTO IDE** ช่องใต้ **แสดงข้อความเป็น** พิมพ์ข้อความใหม่
2. ใน **BENTO IDE** แถบบนของ Studio กด **Emulator**
3. ใน **BENTO IDE** ถ้าขึ้นหน้าต่าง **ตัวแก้ไขมีโค้ดอยู่แล้ว** กด **แทนที่ด้วย …** (ไม่ขึ้น ทำข้อถัดไป)
4. ใน **BENTO IDE** แผง **BENTO Emulator** ของ Studio แตะปุ่มที่เพิ่ม

- **ควรเห็น:** ป้ายเปลี่ยนเป็นข้อความที่ตั้ง
- **ถ้าไม่เห็นแบบนี้:** ไม่เปลี่ยน: ป้ายยังไม่มีชื่อ หรือยังไม่ได้กด **Emulator** ใหม่

#### กิจกรรม 4 ขั้น 3 (1/2): ดูโค้ดของชิ้นที่เพิ่ม

<img src="../../slides/img/steps/s06/s06-st-a43a.webp" alt="ปุ่มกากบาทปิด Studio เลข 1 ; บรรทัด HMI Studio added widgets start เลข 2" width="640">

1. ใน **BENTO IDE** แถบบนของ Studio กด **×**
2. ใน **BENTO IDE** เลื่อนโค้ดลงล่างสุด หา `# >>> HMI Studio: added widgets start`

- **ควรเห็น:** ชิ้นที่เพิ่มอยู่ใต้บรรทัดนี้ **ผ่านเมื่อ** บอกได้ว่าวิดเจ็ตนี้ตอบคำถามข้อไหน

#### กิจกรรม 4 ขั้น 3 (2/2): เก็บงานเป็น .zip

<img src="../../slides/img/steps/s06/s06-st-a43b2.webp" alt="ปุ่ม HMI บนแถบเครื่องมือของ IDE เลข 1 ; ปุ่ม บันทึก บนแถบของ Studio เลข 2 ; หน้าต่างบันทึกของ macOS ช่อง Save As เลข 3 ปุ่ม Save เลข 4" width="640">

*หน้าต่างบันทึกในภาพเป็นของ macOS บน Windows หน้าตาต่างกัน*

1. ใน **BENTO IDE** แถบเครื่องมือ กด **HMI**
2. ใน **BENTO IDE** แถบบนของ Studio กด **บันทึก**
3. ในเบราว์เซอร์ หน้าต่างบันทึกของ Chrome พิมพ์ชื่อ `s06_ret-<เลขโต๊ะ>.zip`
4. ในเบราว์เซอร์ หน้าต่างเดียวกัน กด **Save**

- **ควรเห็น:** แถบล่างขึ้น **บันทึกแล้ว** พร้อมชื่อไฟล์ .zip
- **ถ้าไม่เห็นแบบนี้:** ห้ามใส่รหัสผ่านลงไฟล์ / เก็บไฟล์ไว้ใช้คาบ 7 ถึง 8

#### กิจกรรม 4 ขั้น 4: ส่งงานของเราลง reTerminal แล้วแตะปุ่ม

โค้ชส่งงานของผู้เรียน 1 คนให้ดูก่อน แล้วทุกคนส่งงานของตัวเองลง reTerminal ของตัวเอง

<img src="../../slides/img/steps/s06/s06-st-a44.webp" alt="ปุ่มกากบาทปิด Studio เลข 1 ; บรรทัด CLIENT ใต้ ตั้งค่า เลข 2 ; ปุ่ม Program to Device ของ BENTO IDE เลข 3 ; หน้าต่าง Upload Successful ของ reTerminal ปุ่ม OK เลข 4 ; ปุ่มที่เพิ่ม แตะแล้วป้ายขึ้น แจ้งแล้ว รอหัวหน้ากะ เลข 5" width="640">

*ภาพปุ่มถ่ายจาก BENTO Emulator / ปุ่มและหน้าต่าง Upload Successful ถ่ายจาก BENTO IDE ตอนต่อ reTerminal จริง (reTerminal ไม่ถาม Replace ครั้งแรกถาม PIN ก่อน)*

1. ใน **BENTO IDE** แถบบนของ Studio กด **×**
2. ใน **BENTO IDE** ใต้ `# ===== ตั้งค่า =====` แก้เป็น `CLIENT = "ret-<เลขโต๊ะ>"`
3. ใน **BENTO IDE** แถบเครื่องมือ กด **Program to Device**
4. ใน **BENTO IDE** หน้าต่าง **Upload Successful** กด **OK**
5. ที่จอ **reTerminal** แตะปุ่มที่เพิ่ม

- **ควรเห็น:** ป้ายบนจอ reTerminal เปลี่ยนเป็นข้อความที่ตั้ง
- **ถ้าไม่เห็นแบบนี้:** ไม่เปลี่ยน: กด **Program to Device** ใหม่ / บอร์ดมีปัญหา: แตะปุ่มบนจอ **Emulator** ของ Studio

- **ผ่านเมื่อ:** แตะปุ่มบน reTerminal (หรือ Emulator ของ Studio) แล้วป้ายเปลี่ยนตามที่ตั้ง มีไฟล์ .zip ในเครื่อง และอธิบายได้ว่าเลือกวิดเจ็ตนี้เพราะคำถามข้อไหน
- **ติดขัด:** ชิ้นที่ใช้ในเหตุการณ์ต้องมีชื่อ ไม่อย่างนั้น Studio ไม่ใส่ลงโปรแกรม

### งานรวม ตรวจจอของฉันตามมาตรฐาน Smart HMI 13 ข้อ (ระดับ 5)
- **ตัวอย่าง:** `main.py` ของกิจกรรม 4 (แถว `hmi-*-scene-basic` ที่เลือก) ข้อ 10–13 ตรวจกับภารกิจ Scene ของแถวนั้นในคาบ 9–11
- **ใช้จริงที่ไหน:** ตรวจจอก่อนส่งมอบให้ลูกค้า ด้วยรายการเดียวกันทุกครั้ง
- **เป้า:** ตรวจ 9 ข้อจากโค้ด แก้ 1 จุด และทดสอบ 3 วินาทีกับเพื่อน
#### งานรวม: ตรวจจอของฉันตามมาตรฐาน Smart HMI 13 ข้อ

<img src="../../slides/img/steps/s06/s06-st-sum1.webp" alt="แท็บ Python บนแถบบน เลข 1 ; เลขบรรทัดในตัวแก้ไข เลข 2 ; ตัวอย่างจุดที่ตรวจ ข้อ 8 บรรทัด # SECURITY: เลข 3 ; ปุ่ม Program to Device ของ BENTO IDE เลข 4 ; หน้าต่าง Upload Successful ของ reTerminal ปุ่ม OK เลข 5 ; จอ reTerminal หลังแก้ เลข 6" width="640">

*ภาพโค้ดและจอเป็นแถวตัวอย่าง hmi-elder-care-scene-basic / reTerminal ไม่ถาม Replace*

1. ใน **BENTO IDE** แถบบน กดแท็บ **Python**
2. ใน **BENTO IDE** ตรวจข้อ 1–9 จด**เลขบรรทัด**ลงตาราง "ตารางสำหรับขั้น 2" ด้านล่าง
3. ใน **BENTO IDE** แก้ข้อที่ไม่ผ่าน 1 จุด เช่น C ข้อ 8 `# SECURITY:` (ผ่านหมด: ทดสอบ 3 วินาทีกับเพื่อน แล้วแก้จอ 1 จุด)
4. ใน **BENTO IDE** แถบเครื่องมือ กด **Program to Device**
5. ใน **BENTO IDE** หน้าต่าง **Upload Successful** กด **OK**
6. ที่จอ **reTerminal** ดูจุดที่แก้ แล้วเล่าให้โค้ช 60 วินาที

- **ควรเห็น:** จอเห็นจุดที่แก้ **ผ่านเมื่อ** ตาราง 9 ข้อมีเลขบรรทัด เพื่อนตอบ 3 วินาทีถูก (ข้อ 10–13 เขียนว่าจะพิสูจน์ด้วยอะไร)
- **ถ้าไม่เห็นแบบนี้:** หาหลักฐานไม่เจอ ค้น `SECURITY` `PREFIX` `No data yet` / บอร์ดมีปัญหา: **Run on Emulator**

ตารางสำหรับขั้น 2 (ใส่เลขบรรทัดที่เป็นหลักฐาน):

| ข้อ | ตรวจอะไร (จากโค้ด) | ผ่าน/ไม่ผ่าน | บรรทัด |
|---|---|---|---|
| 1 | มีบรรทัดตั้งค่าครบ 5 บรรทัด (`BROKER` `BROKER_PORT` `PLC_HOST` `PLC_PORT` `PREFIX`) | | |
| 2 | ทุก topic ที่รับหรือส่ง ขึ้นต้นด้วย `PREFIX` | | |
| 3 | ข้อความที่ส่งยาวไม่เกิน 255 ไบต์ | | |
| 4 | อ่านข้อความหลัง `subscribe` ทุกครั้ง | | |
| 5 | ถ้ายังไม่ได้ข้อมูลแรก จอบอก "ยังไม่มีข้อมูล / No data yet" และไม่ส่งสถานะ | | |
| 6 | ไม่ส่งค่าจำลองออกไปเหมือนค่าจริง (SIM จนกว่าจะต่อจริง) | | |
| 7 | ไม่มีรหัสผ่านในโค้ด | | |
| 8 | มีบรรทัดแนวทางความปลอดภัย `# SECURITY:` | | |
| 9 | ข้อความถึงผู้ใช้เรียกโปรแกรมว่า BENTO App | | |

ข้อ 10–13 (ต่อได้และขึ้นในรายการบอร์ด, ค่าบนจอเปลี่ยนตาม Scene, ทุกคำสั่งได้คำตอบรับ, เหตุขัดข้องทำให้สัญญาณเตือนทำงาน) ตรวจตอนรันกับ BENTO Scene ในคาบ 9–11 วันนี้เขียนแค่ว่า "จะพิสูจน์ด้วยอะไร"

**ทดสอบ 3 วินาที**: เปิดจอให้เพื่อนดู 3 วินาทีแล้วปิด ถาม "ตอนนี้ปกติไหม และต้องทำอะไร" ถ้าตอบผิด แก้จอ 1 จุดแล้วทดสอบซ้ำ

<img src="../../slides/img/steps/s06/s06-p34-gap-v2.webp" alt="หัวโปรแกรมในตัวแก้ไข A ครอบบรรทัด 2 ถึง 6 B ที่บรรทัด 1 SCENE_IP" width="520">

A บรรทัด 2–6 คือ 5 บรรทัดของข้อ 1 (`BROKER` ถึง `PREFIX`) B บรรทัด 1 `SCENE_IP` ที่อยู่เครื่อง Scene (ภาพจากไฟล์ตัวอย่าง ไม่ใช่ `main.py` ของเรา)

<img src="../../slides/img/steps/s06/s06-p32-check-dots.webp" alt="รายงานตรวจ BENTO App" width="520">

A `PREFIX` ข้อ 2 B `subscribe` ข้อ 4 C `# SECURITY:` ข้อ 8

<img src="../../slides/img/guide/hmi_check_allpass.webp" alt="รายงานตรวจผ่านทุกข้อที่ตรวจได้" width="520">

- **ผ่านเมื่อ:** ตาราง 9 ข้อครบพร้อมเลขบรรทัด มีการแก้ 1 จุดที่เห็นผลบนจอ และเพื่อนตอบคำถาม 3 วินาทีถูก
- **ติดขัด:** หาหลักฐานไม่เจอ ค้นคำว่า `SECURITY` `PREFIX` `No data yet` ในตัวแก้ไข

### ผสมจริง + จำลอง ขั้น A: อ่านที่มาของค่าบนจอ reTerminal จากอุปกรณ์จำลองของ Scene
- **เป้า:** อ่านจอหน้างานโดยรู้ว่าค่าแต่ละค่ามาจากไหน
- **ทำ:** หลังจอขึ้น **LIVE** แล้ว เลือก 2 ค่าบนจอ หาแถวของแต่ละค่าในแผงข้อความ MQTT ดูคอลัมน์ **ที่มา** แล้วเขียนว่าในงานจริงค่านั้นควรมาจากบอร์ดตัวไหน
- **ผ่านเมื่อ:** ตาราง 2 แถว คอลัมน์ ค่า, ที่มาตอนนี้ (Scene พร้อมป้าย จำลอง), บอร์ดที่จะมาแทนในงานจริง
- **อ่านต่อ:** [ผสมจริง + จำลอง](../../tracks/HYBRID_th.md)

### ใช้โบรกเกอร์ห้องเรียน broker.bentoedge.com
- **เป้า:** อธิบายว่าจอ reTerminal ไม่ต้องพิมพ์ broker
- **ทำ:** คาบนี้จอ reTerminal ต่อผ่าน Scene ที่จับคู่ (สนามของฉัน) ไม่ต้องพิมพ์ broker เอง โบรกเกอร์ห้องเรียนใช้ตามคาบ 5 คือ TLS พอร์ต `8886` รายละเอียดและทางสำรองอยู่ในลิงก์ "ค่าที่ต้องใช้" ด้านล่าง
- **ผ่านเมื่อ:** บอกได้ว่าค่าของจอมาจาก broker ของ Scene
- **อ่านต่อ:** [ค่าที่ต้องใช้ topic และเมื่อต่อไม่ได้](../../tracks/CLASS_BROKER_th.md)

### แต่งจอของหน้างานฉันใน HMI Studio (สนามของฉัน)
- **เป้า:** แต่งจอให้ใช้คำของหน้างานโดยไม่ทำให้ภารกิจพัง
- **ทำ:** ใช้ตัวอย่างของกลุ่ม (แถว `-basic` ตามตารางกิจกรรม 2) ตารางกลุ่มอยู่ในหน้า [สนามของฉัน](../../tracks/MY_SCENE_th.md)

#### สนามของฉัน (1/2): แก้คำใน HMI Studio

เปิดแถว `-basic` ของกลุ่มเราใน Studio แบบ "กิจกรรม 3 ขั้น 1" ก่อน หลังขั้น 3 กด **แทนที่ด้วย …** และ **×** ตามภาพ "กิจกรรม 3 ขั้น 3 (1/2)"

<img src="../../slides/img/steps/s06/s06-st-my1.webp" alt="ภาพจอใน Studio คลิกป้ายหัวจอ เลข 1 ; แผงขวา ช่อง ข้อความ เลข 2 ; ปุ่ม Emulator ของ Studio เลข 3 ; บรรทัด HMI Studio edits start เลข 4 ; บรรทัด _BENTO_EDITS ที่มีคำที่แก้ เลข 5 ; แผง OUTLINE รายการ on_curtain_stop() เลข 6 ; โค้ดของฟังก์ชันที่ OUTLINE พาไป" width="640">

*ภาพใช้ hmi-machine-control-scene-mid บน reTerminal ให้ใช้แถว -basic ของกลุ่มเรา*

1. ใน **BENTO IDE** บนจอกลางของ Studio คลิกป้ายหัวจอ
2. ใน **BENTO IDE** ช่อง **ข้อความ** พิมพ์คำของหน้างานเรา
3. ใน **BENTO IDE** แถบบนของ Studio กด **Emulator**
4. ใน **BENTO IDE** แท็บ **Python** หาบรรทัด `# >>> HMI Studio: edits start`
5. ใน **BENTO IDE** ดู `_BENTO_EDITS` ว่ามีคำที่แก้
6. ใน **BENTO IDE** แผง **OUTLINE** ด้านขวา กด `on_<id ของภารกิจ>()`

- **ควรเห็น:** ฟังก์ชันของภารกิจอยู่นอกช่วงที่ Studio เขียน จึงไม่ถูกทับ

#### สนามของฉัน (2/2): ต่อ Emulator กับ Scene แล้วเริ่มภารกิจ

Scene กับ IDE อยู่เครื่องเดียวกัน (ใช้ Emulator): ไม่ต้องวาง 5 บรรทัด และไม่ต้องพิมพ์ `127.0.0.1` เอง เบราว์เซอร์ที่ยังไม่ได้จับคู่จะได้ `CONNACK refused rc=5`

<img src="../../slides/img/steps/s06/s06-st-my2.webp" alt="แผง ต่อบอร์ด ของ BENTO Scene เลข 1 ; บรรทัดบนสุดของโค้ดใน BENTO IDE เลข 2 และ 3 (ภาพนี้ถ่ายตอนยังวาง 5 บรรทัด ตอนนี้ปล่อย SCENE_IP ว่างไว้) ; ปุ่ม Run on Emulator เลข 4 ; แท็บ ภารกิจ เลข 5 ปุ่ม เริ่ม เลข 6" width="640"> <!-- emu-ok: Scene mode-1 teaching -->

*ภาพ Scene และโค้ดเป็นระบบตัวอย่าง ของกลุ่มเราค่าต่างกันได้*

1. ใน **BENTO Scene** เปิดระบบของกลุ่ม
2. Scene ต้องเปิดระบบตรงกับตัวอย่าง · ถ้าจับคู่ครั้งล่าสุดไม่ใช่ระบบนี้: ถ้า Scene แชร์ให้บอร์ดอยู่แล้ว ไม่ต้องเปลี่ยนการเชื่อมต่อ จับคู่ได้เลย ถ้ายังไม่แชร์ ให้ตั้งเป็น **เครื่องนี้เท่านั้น** ก่อน › กด **จับคู่ BENTO IDE** › ปล่อย `SCENE_IP` ว่าง (ขั้นเต็มอยู่ในคาบ 1 กิจกรรม 1)
3. ใน **BENTO IDE** ดูบรรทัด 1 ยังเป็น `SCENE_IP = ""` ไม่ต้องแก้
4. ใน **BENTO IDE** กด **Run on Emulator** <!-- emu-ok: Scene mode-1 teaching -->
5. ใน **BENTO Scene** กดแท็บ **ภารกิจ** อ่าน **ก่อนเริ่ม:**
6. ใน **BENTO Scene** ที่ภารกิจของเรา กด **เริ่ม**

- **ควรเห็น:** จอ Emulator ขึ้น **LIVE** แล้ว Scene ตัดสินภารกิจ
- **ถ้าไม่เห็นแบบนี้:** ยังขึ้น SIM: เบราว์เซอร์นี้ยังไม่ได้จับคู่ / ภารกิจโรงงานเริ่มไม่ได้: เปิดสวิตช์ 0 และ 1 ในแผงรีจิสเตอร์ PLC แท็บ **สวิตช์**

<img src="../../slides/img/steps/s06/s06-p59-result.webp" alt="ที่ควรเห็น หน้าผลภารกิจ ผ่านครบทุกข้อ" width="560">

*ที่ควรเห็น: ผลภารกิจ (ภาพจาก Scene 0.6.9 หน้าตารุ่นใหม่อาจต่างเล็กน้อย)*

- **ผ่านเมื่อ:** ภาพจอที่แก้ และโค้ชเฉลยผลภารกิจบนจอ (ผลในภาพตัวอย่างเป็นของ Scene 0.6.9 เท่านั้น)
- **ติดขัด:** Emulator ยังขึ้น SIM แปลว่าเบราว์เซอร์นี้ยังไม่ได้จับคู่ BENTO IDE (ดูขั้น 2 ของ [สนามของฉัน](../../tracks/MY_SCENE_th.md)) หรือในโค้ดมี IP ที่พิมพ์เอง ให้ปล่อย `SCENE_IP = ""` ว่าง ภารกิจโรงงานขึ้นว่าเริ่มไม่ได้ ให้เปิดสวิตช์ 0 และ 1 ในแผงรีจิสเตอร์ PLC แท็บ **สวิตช์** ก่อน

### ความสามารถเพิ่มเติม (ไม่บังคับ): ทำเพิ่มถ้าเสร็จเร็ว
ปุ่ม **Open in Python**, **Program to Device** และ **OK** กดตามภาพใน "ลองเล่น (1/3)" และ "ลองเล่น (2/3)" (Eva Kit ถ้าถาม **Replace … on the board?** กด **Replace**)

- **เพิ่มเติม A: ปุ่ม F1 ของ reTerminal** เปิด [`rt-keys-was-pressed`](https://ide.bentoedge.com/?example=rt-keys-was-pressed) กด **Open in Python** แล้วกด **Program to Device** ดูจอแผงไฟบน reTerminal (บอร์ดมีปัญหา: กด **Run on Emulator**) จากนั้นอ่านโค้ดเรื่อง `was_pressed()` ต่างจาก `is_pressed()` อย่างไร (ปุ่ม F1 F2 F3 และไฟบนตัวเครื่องมีเฉพาะบน reTerminal จริง ขั้นกดปุ่มจริงโค้ชนำทำ: กดปุ่มแล้วอ่านว่าจอขึ้นอะไร) **ผ่านเมื่อ:** อธิบายจากโค้ดได้ว่า `was_pressed()` เป็น True กี่ครั้งต่อการกดหนึ่งครั้ง และทำไมคนหน้างานที่ใส่ถุงมือชอบปุ่มจริงมากกว่าจอสัมผัส
- **เพิ่มเติม B: จอเดียวกันบน Eva Kit** เลือกแถวจากกิจกรรม 2 ที่ไม่ใช่ `hmi-farm-scene-basic`, `hmi-industry-scene-basic` และ `hmi-machine-control-scene-basic` (ค้นหาบน Eva Kit ไม่เจอ) เช่น [`hmi-water-supply-scene-basic`](https://ide.bentoedge.com/?example=hmi-water-supply-scene-basic) ที่หน้า **Welcome** คลิกการ์ด **PSoC Edge Eval Kit** (Eva Kit) แล้วเปิดลิงก์แถวเดิม กด **Open in HMI Studio** อีกครั้ง **ผ่านเมื่อ:** จอ Eva Kit รันแถวเดียวกัน และบอกได้ 2 จุดที่เลย์เอาต์ต่างกัน
- **เพิ่มเติม C: LVGL ด้วยมือ (Eva Kit)** ที่หน้า **Welcome** คลิกการ์ด **PSoC Edge Eval Kit** แล้วเปิด [`aiot-s04-01-first-widgets`](https://ide.bentoedge.com/?example=aiot-s04-01-first-widgets) กด **Open in Python** แล้วกด **Program to Device** ส่งลง Eva Kit (บอร์ดมีปัญหา: กด **Run on Emulator**) จากนั้นเติมบรรทัดสร้างวิดเจ็ตเอง 1 ชิ้น ต่อจากบรรทัดที่สร้างวิดเจ็ตชิ้นสุดท้าย **ผ่านเมื่อ:** ชี้ได้ว่าบรรทัดไหนสร้างวิดเจ็ต และบรรทัดไหนอัปเดตค่า
- **เพิ่มเติม D: จอคุณภาพอากาศ** เปิด [`hmi-environment-air-quality`](https://ide.bentoedge.com/?example=hmi-environment-air-quality) กด **Open in Python** เว้น `SCENE_IP = ""` ไว้ แล้วกด **Program to Device** ดูบน reTerminal (บอร์ดมีปัญหา: กด **Run on Emulator**) ว่าจอบอก AQI ของไทยด้วยสี คำ และคำแนะนำอย่างไร แล้วแตะปุ่มกลุ่มผู้อ่านสลับคำแนะนำของประชาชนทั่วไปกับกลุ่มเสี่ยง **ผ่านเมื่อ:** บอกได้ว่าคนเดินผ่านจออ่านอะไรก่อน และทำไมจอนี้แยกคำแนะนำตามกลุ่มผู้อ่าน
- **เพิ่มเติม E: จอบรรยากาศ แก้ประโยคของเรา** เปิด [`hmi-ambient-dune`](https://ide.bentoedge.com/?example=hmi-ambient-dune) กด **Open in Python** หาทูเพิล `LINES` ใต้ `MONTHS` ตอนต้นไฟล์ แก้แถวกลาง `LINES[1]` เป็นประโยคของตัวเอง ทั้งไทยและอังกฤษ แล้วกด **Program to Device** (บอร์ดมีปัญหา: กด **Run on Emulator**) (reTerminal ไม่มีลูกบิด จึงใช้แถวกลางเสมอ) **ผ่านเมื่อ:** จอ reTerminal (หรือจอ Emulator) แสดงประโยคที่แก้ทั้งไทยและอังกฤษ
- **เพิ่มเติม F: ลองต่อเอง เมนูภาษาไทย (Eva Kit)** เปิด [`devii-s02-thai-menu`](https://ide.bentoedge.com/?example=devii-s02-thai-menu&board=ifx.psoc_edge_e84.eval_epc2) หน้าตั้งค่าเกมที่มีปุ่ม dropdown และ checkbox ในไฟล์มีช่อง "เติม:" 2 จุด ลองเติมให้ครบ แล้วดูว่าป้ายไทยบนจอขึ้นครบทุกชิ้นไหม **ผ่านเมื่อ:** เติมครบ 2 จุดและจอรันได้
- **ส่งตัวอย่างลง reTerminal แล้วดูจอจริง** ทำหลังจับคู่แล้วในกิจกรรม 1 ใช้ได้กับ A, D, E และตัวอย่างด้านล่าง (B, C และ F ใช้ Eva Kit) เลือกการ์ด **BENTO RPi (reTerminal)** ที่ Welcome เปิดตัวอย่างด้วย **Open in Python** แล้วกด **Program to Device** **ควรเห็น:** IDE ขึ้น **Upload Successful** บอร์ดรันโปรแกรม และจอที่มีป้าย **SIM** ใช้ค่าจำลอง
  - [`hmi-ambient-dune`](https://ide.bentoedge.com/?example=hmi-ambient-dune) **ควรเห็น:** ภาพเนินทราย นาฬิกา ประโยคกลาง และป้าย **SIM** ด้านบน TERMINAL ขึ้นบรรทัด `Checking the pictures on the board...`
  - [`aiot-s04-01-first-widgets`](https://ide.bentoedge.com/?example=aiot-s04-01-first-widgets) **ควรเห็น:** จอ widget ตัวแรก ตัวนับ **0** ปุ่ม **ทักทาย** และ **ลาก่อน** TERMINAL ไม่พิมพ์อะไรของตัวอย่างเอง
  - [`tiny-tank`](https://ide.bentoedge.com/?example=tiny-tank) **ควรเห็น:** ถัง T-1 วงโค้งระดับน้ำ **ปั๊ม P-1: หยุด** ปุ่ม **เปิด/ปิดปั๊ม** และป้าย **SIM** TERMINAL ไม่พิมพ์อะไรของตัวอย่างเอง
  - [`rt-keys-was-pressed`](https://ide.bentoedge.com/?example=rt-keys-was-pressed) **ควรเห็น:** ไฟกลมสามดวง **USR** **STA_RED** **STA_GREEN** ป้าย **กด F1 F2 F3** และ **กด TOP แล้ว 0 ครั้ง** แตะที่จอแล้วตัวนับเพิ่มขึ้น
  - [`hmi-environment-air-quality`](https://ide.bentoedge.com/?example=hmi-environment-air-quality) **ควรเห็น:** AQI จาก PM2.5 พร้อมคำและคำแนะนำ ปุ่ม **ประชาชนทั่วไป** กับ **กลุ่มเสี่ยง** และป้าย **SIM** IDE ขึ้นบรรทัดขนาดภาพ

  <img src="../../slides/img/ex/hmi-ambient-dune.webp" alt="จอ BENTO Emulator เนินทราย นาฬิกา ประโยค ลมทะเลทรายพัดเงียบงัน และป้าย SIM" width="360">

  <img src="../../slides/img/ex/aiot-s04-01-first-widgets.webp" alt="จอ BENTO Emulator widget ตัวแรก ตัวนับแตะ 0 ปุ่ม ทักทาย และ ลาก่อน" width="360">

  <img src="../../slides/img/ex/tiny-tank.webp" alt="จอ BENTO Emulator ถัง T-1 กับปั๊ม P-1 วงโค้งระดับน้ำ ปุ่มเปิดปิดปั๊ม ป้าย SIM" width="360">

  <img src="../../slides/img/ex/rt-keys-was-pressed.webp" alt="จอ BENTO Emulator กดหนึ่งครั้ง สลับไฟหนึ่งครั้ง ไฟกลมสามดวง USR STA_RED STA_GREEN และตัวนับกด TOP" width="360">

  <img src="../../slides/img/ex/hmi-environment-air-quality.webp" alt="จอ BENTO Emulator สถานีคุณภาพอากาศ AQI จาก PM2.5 ปุ่มประชาชนทั่วไปและกลุ่มเสี่ยง ป้าย SIM" width="360">

<img src="../../slides/img/steps/s06/s06-p36-board-pos.webp" alt="จอร้านกาแฟบน reTerminal" width="640">

### ด่านของคาบ (โค้ชติ๊ก)
- [ ] **ด่าน 0** แก้ `tiny-tank` ให้หลับ 3 วินาที แล้วอธิบายได้ว่าทำไมแตะแล้วจอตอบช้า
- [ ] **ด่าน 1** (กิจกรรม 1 ถึง 3) จอแถวของเรารันบน reTerminal หลังแก้ใน Studio และชี้บรรทัดเครื่องหมายได้ว่าส่วนไหนของใคร (บอร์ดมีปัญหา: Run on Emulator)
- [ ] **ด่าน 2** (งานรวม) ตาราง 13 ข้อ ข้อ 1–9 มีเลขบรรทัดครบ และเพื่อนตอบทดสอบ 3 วินาทีถูก

ข้อไหนยังไม่ผ่าน โค้ชเขียน "ไปต่อ 1 ข้อ" ให้หนึ่งบรรทัด แฟ้มหลักฐานของคาบนี้มี 3 ชิ้น: ภาพจอ Emulator หรือจอ reTerminal หลังแก้ (ปิดชื่ออุปกรณ์ด้วยกล่องทึบ) บรรทัดที่แก้กับบรรทัดเครื่องหมายของ Studio และคำอธิบาย 2 บรรทัดว่าวิดเจ็ตที่เพิ่มตอบคำถามข้อไหน

<img src="../../slides/img/steps/s06/s06-p34-board-tank.webp" alt="จอ tiny-tank ป้าย SIM" width="480">

ด่าน 0 ใช้จอนี้ ป้าย SIM อยู่มุมขวาบน

### คำศัพท์ 5 คำ
| คำ | ความหมาย |
|---|---|
| วิดเจ็ต | ชิ้นบนจอ เช่น ป้าย ปุ่ม แถบ สร้างครั้งเดียวตอนเริ่ม แล้วส่งไปเฉพาะค่าที่เปลี่ยน |
| `ui.poll()` | ถามคิวการแตะทุกรอบลูป ถ้าไม่ถาม แตะจอแล้วเงียบ จอดูเหมือนค้าง |
| กล่อง (`parent=`) | วิดเจ็ตที่เป็นพ่อ ลูกนับพิกัดจากมุมของพ่อ ไม่ใช่มุมจอ |
| ลำดับชั้นของจอ | ภาพรวม → สาย → หน้าเครื่อง แตะหมุดเพื่อลงลึก แต่ละชั้นตอบคำถามคนละระดับ |
| บรรทัดเครื่องหมาย | ช่วงในโค้ดที่ HMI Studio เขียนเองทุกครั้ง แก้ด้วยมือในช่วงนี้แล้วจะถูกเขียนทับ |

อย่าสับสนกับระดับจอของทั้งคอร์ส: Scene ภาพรวมหน้างาน (L1) จอของ Eva Kit (L2) หน้าเซนเซอร์ตัวเดียว (L3) และ serial (L4) เป็นจอคนละเครื่อง ส่วน 3 ระดับวันนี้คือหน้าที่ซ้อนกันในจอ reTerminal จอเดียว

### การบ้าน
- **วิดีโอ 3 เรื่อง** (ลิงก์และคำถามอยู่ในสไลด์หน้า "การบ้าน"): reTerminal The Next Generation of Human Machine Interface with You ดูแล้วตอบว่าปุ่มจริงด้านล่างจอเหมาะกับคำสั่งแบบไหนมากกว่าการแตะจอ, What is High-Performance HMI? ดูแล้วตอบว่าถ้าจอของเรามีสีสดทุกปุ่ม คนหน้างานจะเห็นสัญญาณเตือนได้ช้าลงเพราะอะไร, High-Performance HMI Design Basics ดูแล้วตอบว่าบนจอของเรา สิ่งไหนต้องเห็นเป็นอย่างแรกใน 3 วินาที และวางไว้ตรงไหน
- **Design Thinking:** ตามหัวข้อ 5
- **คลิปความรู้ 1 เรื่อง:** ตามหัวข้อ 6

## 5. Design Thinking สัปดาห์นี้

ขั้นนี้คือ **Define (ต่อ)** ใช้ใบงาน [design-thinking/dt-2-define_th.md](../../design-thinking/dt-2-define_th.md)

- จากประโยคโจทย์ (Point of View) ของตัวเอง เขียน **3 คำถามที่คนหน้างานอยากรู้จากจอ ภายใน 3 วินาที** เช่น "ถังจะหมดก่อนกะจบไหม" "ห้องไหนกดเรียก" "เครื่องไหนต้องไปดูก่อน"
- ข้างคำถามแต่ละข้อ เขียนวิดเจ็ตที่จะตอบ และสิ่งที่ต้องรู้ก่อนวาดได้ (ค่าอะไร มาจากอุปกรณ์ไหน)
- ข้อมูลที่ต้องมาจาก Eva Kit จดแยกไว้ คาบ 7 จะส่งค่าเหล่านี้จาก Eva มาที่ reTerminal จริง

## 6. คลิปประจำสัปดาห์ (ส่งก่อนคาบถัดไป)

**คลิปความรู้** คาบนี้ตั้งอยู่บนหลักของ LVGL และการออกแบบจอหน้างาน ซึ่งเป็นเหตุผลเบื้องหลังทุกจอที่ HMI Studio สร้างให้

โค้ชสุ่มหัวข้อให้คุณ 1 ข้อจากตารางนี้ แล้วประกาศผลให้ทั้งห้อง รวมคุณ 3–4 คนจะได้หัวข้อเดียวกัน แต่ละคนยกตัวอย่างจากหน้างานของตัวเอง คลิปจึงไม่ซ้ำกัน

| หัวข้อ | อธิบายอะไร | อ่านที่ |
|---|---|---|
| **a1** LVGL: สร้างครั้งเดียว ส่งเฉพาะค่าที่เปลี่ยน | ทำไมสร้างวิดเจ็ตครั้งเดียวตอนเริ่ม แล้วในลูปส่งค่าใหม่เฉพาะตอนที่ค่าเปลี่ยน และถ้าสร้างใหม่ทุกรอบจอจะเป็นอย่างไร | สไลด์ "ลองเล่น: Python สั่ง LVGL วาด ถ้ามาถามช้า จอจะตอบช้า" และ `aiot-s04-01-first-widgets` |
| **a2** ui.poll() ทุกรอบ | การแตะจอไปรอในคิวของ LVGL อย่างไร ทำไมลืมเรียก ui.poll() แล้วจอดูเหมือนค้าง และทำไม Python มาถามช้า จอก็ตอบช้า | สไลด์ "ลองเล่น: Python สั่ง LVGL วาด ถ้ามาถามช้า จอจะตอบช้า" และ `tiny-tank` |
| **a3** บรรทัดเครื่องหมายของ HMI Studio | ส่วนไหนใน main.py ที่ Studio เขียนใหม่ทุกครั้งที่กดปุ่ม Emulator ใน Studio ส่วนไหนเป็นของเรา และถ้าแก้ผิดฝั่งจะเกิดอะไร | สไลด์ "บรรทัดเครื่องหมาย: Studio ดูแลตรงไหน ของเราตรงไหน" และกิจกรรม 3 ในใบงาน |
| **a4** จอที่อ่านออกใน 3 วินาที | เลือกวิดเจ็ตจากคำถามของคนที่ยืนดูอย่างไร และเลือกอธิบายมาตรฐาน Smart HMI 1 ถึง 2 ข้อว่าช่วยคนหน้างานตรงไหน | สไลด์ "ลองเล่น: เลือกวิดเจ็ตจากคำถามของคนที่ยืนดู แล้วหา HUD ในจอห้องเย็น" และ "มาตรฐาน Smart HMI 13 ข้อ" |

เล่าหัวข้อที่ได้ให้เพื่อนฟัง 3 เรื่อง

1. **มันคืออะไร** อธิบายหัวข้อที่ได้ด้วยคำของคุณเอง
2. **มีประโยชน์อย่างไร** ใช้ทำอะไรในหน้างานหรือสายที่คุณสนใจ ยกตัวอย่างจริง 1 อย่าง
3. **เทคนิคง่าย ๆ ที่ช่วยให้เข้าใจ** เปรียบเทียบกับของใกล้ตัว วาดภาพ หรือวิธีจำที่คุณใช้เอง

- ยาวไม่เกิน 2:00 นาที แนะนำแนวตั้ง 9:16 (แนวนอนก็ได้)
- ส่งที่ [space.bentoedge.com](https://space.bentoedge.com) ด้วยบัญชี @go.buu.ac.th (วิธีโพสต์: สไลด์คาบ 1 และ [clips/README_th.md](../../clips/README_th.md))
- สิ่งที่ห้ามมีในคลิปมีเท่านี้: รหัส Wi-Fi ความลับ (รหัสผ่าน PIN รหัสจับคู่ รหัสกลุ่ม โทเคน) และข้อมูลส่วนตัวของคนอื่น
- กติกาเต็มและวิธีสุ่ม: [clips/README_th.md](../../clips/README_th.md)

## 7. สรุปท้ายคาบ (5 นาที)

<img src="../../slides/img/steps/s06/s06-p41-sum-dots.webp" alt="จอบ้านพักผู้สูงอายุ มีตัวอักษร A B C" width="640">

A `.text(s)` สั่งเลขใหม่เฉพาะตอนค่าเปลี่ยน B `ui.poll()` ปุ่มรับทราบเตือนจึงตอบ C `SCENE_IP = ""` ป้าย SIM คือค่าจำลอง

กิจกรรมที่ผ่าน (0–5), ความมั่นใจ (1–5), ติดตรงไหน 1 ประโยค และพรุ่งนี้จะลองอะไร

```
s06 | กิจกรรม _ | มั่นใจ _/5 | ติด: ____________ | ต่อไป: ____________
```

## 8. ติดขัด?

<img src="../../slides/img/steps/s06/s06-p38-poll-dots.webp" alt="จอถังน้ำ ปุ่มปั๊ม" width="480">

A `ui.poll()` ถ้าลูปไม่เรียก แตะปุ่มแล้วเงียบ จอดูเหมือนค้าง


| อาการ | ลองทำ |
|---|---|
| แก้ `AIR_LOW` แล้วบรรทัดลมไม่เปลี่ยนสี | ดูว่าแก้ใต้ `# ===== ตั้งค่า =====` เป็น `7.0` แล้วกด Program to Device ใหม่หรือยัง (บอร์ดมีปัญหา: Run on Emulator ใหม่) ลมจำลองอยู่ราว 6.6 bar ค่าเกณฑ์ต้องสูงกว่านั้นบรรทัดจึงเหลือง |
| จอ 3 ระดับไม่มีหมุดหรือภาพโรงงาน | `hmi-industry-3level-reterminal` ทำไว้สำหรับ reTerminal ตรวจการ์ดที่ Welcome แล้วเปิดลิงก์ใหม่ |
| reTerminal ไม่ยอมรับ PIN | ดูว่าพิมพ์ที่ Settings › BENTO IDE ช่อง PIN from BENTO IDE และ PIN ยังไม่หมดอายุ ถ้าหมดให้กด Program to Device ใหม่เพื่อขอ PIN ใหม่ reTerminal กับโน้ตบุ๊กต้องอยู่วง Wi-Fi เดียวกัน |
| กด Program to Device แล้วไปหน้าขอ PIN | ยังไม่ได้จับคู่ ทำกิจกรรม 1 ขั้นจับคู่ด้วย PIN ก่อน |
| เปิดตัวอย่างแล้วจอใน Emulator เป็น 800x480 | หน้า Welcome ยังเลือก Eva Kit อยู่ กลับไปเลือก reTerminal แล้วเปิดตัวอย่างใหม่ |
| Studio บอกว่าบอร์ดของ Studio กับ IDE ไม่ตรงกัน | เลือกบอร์ดใน IDE ให้ตรงกับ Studio ก่อนกด Emulator ใน Studio |
| กด Emulator ใน Studio แล้วขึ้น ตัวแก้ไขมีโค้ดอยู่แล้ว | ตัวแก้ไขมีโค้ดที่แก้เอง กด แทนที่ด้วย … (โค้ดเดิมเก็บในประวัติ) แล้วแก้ `CLIENT` ใหม่ |
| แก้ค่าบางช่องใน Studio ไม่ได้ | ค่านั้นโปรแกรมของแม่แบบเปลี่ยนเองตอนรัน (เวลา ค่าเซนเซอร์ สถานะ) แก้ในโค้ดนอกบรรทัดเครื่องหมายแทน |
| เหตุการณ์ที่ตั้งไว้ไม่ทำงาน | ชิ้นที่ใช้ต้องมีชื่อ แก้แล้วต้องกด Emulator ใน Studio ใหม่ และโปรแกรมต้องเรียก `ui.poll()` ทุกรอบ |
| ข้อความภาษาไทยถูกตัด | ป้ายหนึ่งชิ้นรับได้ราว 126 ไบต์ ภาษาไทยตัวละ 3 ไบต์ (นับสระและวรรณยุกต์) ย่อหรือแบ่งเป็นสองป้าย |
| เห็นสี่เหลี่ยมแทน ° | ป้ายที่มีภาษาไทยแสดง ° ไม่ได้ เขียน C หรือแยก °C เป็นป้ายของตัวเอง |
| แก้ในบรรทัดระหว่างเครื่องหมายแล้วหาย | ส่วนนั้น Studio ดูแล การสร้างโค้ดครั้งต่อไปเขียนทับ ย้ายการแก้ไปทำใน Studio หรือนอกเครื่องหมาย |
| reTerminal ถามรหัส **BENTO PIN** ของเครื่อง (รหัสประจำเครื่อง) | โค้ชเป็นผู้แจ้ง ใส่แล้วจึงขึ้นการ์ด Is this your board? |
| IDE ภาษาไทยไม่มีการ์ด Is this your board? | การ์ดเดียวกันขึ้นเป็น ใช่บอร์ดของคุณไหม ยืนยันที่การ์ดนั้น |
| IDE ให้เลือกบอร์ดตอนเปิดตัวอย่างครั้งแรก | กดลูกศร **›** ทางขวาของแถวการ์ด แล้วคลิกการ์ด **BENTO RPi (reTerminal)** อย่าเลือกการ์ดแรกที่ถูกเน้นไว้ |
| อยากเปิดตัวอย่างจากใน IDE แทนลิงก์ | กด **Examples** พิมพ์ชื่อตัวอย่าง เช่น `hmi-industry-scene-basic` ในช่อง Search examples... แล้วกด **Open in Python** |
| อยากได้ภาพอื่นในเพิ่มเติม E | เปิด [`hmi-ambient-sky-stars`](https://ide.bentoedge.com/?example=hmi-ambient-sky-stars), [`hmi-ambient-nature-lake`](https://ide.bentoedge.com/?example=hmi-ambient-nature-lake), [`hmi-ambient-city-night`](https://ide.bentoedge.com/?example=hmi-ambient-city-night) หรือ [`hmi-ambient-season-spring`](https://ide.bentoedge.com/?example=hmi-ambient-season-spring) แทน |
| เพิ่มเติม E แก้ `LINES[0]` หรือ `LINES[2]` แล้วจอไม่เปลี่ยน | บอร์ดที่ไม่มีลูกบิดใช้แถวกลางเสมอ ดูบรรทัด `m = 1 if n is None else ...` แล้วแก้ `LINES[1]` แทน |
| ไม่รู้ว่าวิดเจ็ตไหนตอบคำถามไหน | ดูสไลด์ "ลองเล่น: เลือกวิดเจ็ตจากคำถามของคนที่ยืนดู แล้วหา HUD ในจอห้องเย็น" |
| หาปุ่ม **Open in HMI Studio** ไม่เจอ | อยู่ระหว่าง Open in Flow กับ Open in C และขึ้นเฉพาะตัวอย่างที่มีแม่แบบใน Studio |
| ช่องในแผงคุณสมบัติขึ้นว่า **โปรแกรมกำหนด** | ค่านั้นโปรแกรมของแม่แบบเปลี่ยนเองตอนรัน (เวลา ค่าเซนเซอร์ สถานะ) แก้ใน Studio ไม่ได้ แก้ในโค้ดนอกบรรทัดเครื่องหมายแทน |
| ชิ้นของแม่แบบแก้ได้แค่ **x** กับ **y** | ถูกแล้ว ชิ้นของแม่แบบมีแค่สองช่องนี้ในหัวข้อ **ตำแหน่งและขนาด** |
| หาบรรทัดเครื่องหมายของ Studio ไม่เจอ | ค้นคำว่า `HMI Studio:` ในตัวแก้ไข |
| ชิ้นใหม่ซ้อนกันกลางจอ | ชิ้นใหม่วางกลางจอและถูกเลือกไว้ ลากไปที่ว่าง หรือแก้ x y |
| อยากให้ป้ายโผล่หรือหายแทนการเปลี่ยนข้อความ | ในบรรทัด **ให้ …** ช่องถัดจาก **เลือกชิ้น…** เลือก **แสดง/ซ่อน** |
| ชิ้นที่เพิ่มบังชิ้นของแม่แบบ | ชิ้นที่เพิ่มจะอยู่เหนือชิ้นของแม่แบบเสมอ อย่าวางทับป้ายสถานะ และอย่าวางในมุมซ้ายบน เพราะบอร์ดใช้เปิดแถบของระบบตอนเต็มจอ |
| ตั้งเหตุการณ์แล้วไม่แน่ใจว่าถูก | ดูเฉลยการตั้งเหตุการณ์ในสไลด์ "กิจกรรม 4 ขั้น 2 (1/2): สั่งว่าแตะปุ่มแล้วป้ายไหนเปลี่ยน" |
| ชื่อไฟล์ที่ Chrome ตั้งให้เป็นชื่อแม่แบบ เช่น `บ้านพักผู้สูงอายุ-bento-scene-เคาน์เตอร์.zip` | เปลี่ยนเป็น `s06_ret-<เลขโต๊ะ>.zip` ก่อนกดบันทึก ไฟล์ .zip มีโค้ด ภาพ และงานออกแบบ |
| ตาราง 9 ข้อผ่านเกือบหมด ไม่รู้จะแก้ข้อไหน | แถว Smart HMI ใน Explorer ผ่านข้อ 1–9 มาแล้วเกือบทั้งหมด ข้อที่มักหลุดคือของที่เราเพิ่มเอง เช่น ข้อความที่ยาวเกิน หรือ topic ที่ไม่มี `PREFIX` |
| จอคุณภาพอากาศบน reTerminal ขึ้น SIM และค่าฝุ่นเดินเอง | ถูกแล้ว ยังไม่ต่อ Scene ทุกค่าเป็นค่าจำลอง และ reTerminal ไม่มีลูกบิด ค่าฝุ่นจึงสุ่มเดินเอง |
| อยากหมุนค่าฝุ่นเองในเพิ่มเติม D | เลือกบอร์ด Eva Kit กด Program to Device แล้วหมุน **POTEN** บนบอร์ด (บอร์ดมีปัญหา: Run on Emulator แล้วหมุน **POTEN** ในแผง Virtual Hardware Console ใต้จอจำลอง แผงไม่ขึ้นเอง กด **HW** ที่หัวแผง BENTO Emulator) POTEN ราว 10 % ได้ PM2.5 10 AQI ดีมาก ราว 90 % ได้ PM2.5 90 AQI เกิน 200 |
| แถวฟาร์มไม่ขึ้นเมื่อเลือก Eva Kit | แถวฟาร์มใช้บน reTerminal เท่านั้น บน Eva Kit ถูกซ่อน |
| ค้น `hmi-industry-scene-basic` หรือ `hmi-machine-control-scene-basic` บน Eva Kit ไม่เจอ | สองแถวนี้ใช้กับ reTerminal ที่หน้า Welcome เลือกการ์ด **BENTO RPi (reTerminal)** แล้วเปิดด้วยลิงก์ |
