# คาบที่ 8 งานรวมใหญ่ปิดช่วงที่ 1: IoT App ตัวแรกของฉัน (Eva Kit กับ reTerminal)

> **ชุดเก่า ไม่ใช้อ้างอิง** · ชุดปัจจุบันของคาบ 8: [สไลด์](../../slides/v2-s08.html) · [ใบงาน](../../worksheets/v2-s08.md)

- **หลักสูตร:** Embedded Systems Integration
- **คาบที่:** 8 จาก 15 ใช้เวลา 3 ชั่วโมง
- **อุปกรณ์:** Eva Kit, BENTO IDE กับ HMI Studio และ BENTO Emulator บนโน้ตบุ๊ก, โบรกเกอร์ห้องเรียน `broker.bentoedge.com` และ reTerminal ของผู้เรียนเอง (ได้มาตั้งแต่คาบ 2) มีภาพสำรองให้ดู ถ้าบอร์ดไม่พร้อมทุกขั้นของ reTerminal ทำบน Emulator ได้
- **สไลด์:** [slides/esi-s08.html](../../slides/esi-s08.html)

<!-- glance -->
<img src="../../slides/img/ex/tiny-tank.webp" alt="ภาพหน้าจอของจริงที่เกี่ยวกับคาบนี้" width="560">

**ตอนจบคาบ เราจะได้:** IoT App ตัวแรกของเรา คือ Eva Kit ที่ส่งค่าของเราขึ้น broker กับจอหน้างานที่รับค่าและให้คนรับทราบกลับ สาธิตจบได้ใน 3 นาที (จอรันบน Emulator หรือบน reTerminal ของเราเอง)

| ชอบลงมือก่อน | ชอบอ่านหลักก่อน | ชอบดูตัวอย่างก่อน |
|---|---|---|
| เปิดคู่ไฟล์ของคาบ 7 แล้วแก้ทีละจุด | อ่านหน้า "ทวนก่อนสร้าง: เครื่องสถานะ" และ "ทวนก่อนสร้าง: แผนที่หกคาบ" ในสไลด์ก่อน แล้วค่อยเริ่มกิจกรรม 1 | ดูภาพด้านบน แล้วบอกตัวเองว่าจอนี้ตอบคำถามอะไรให้คนหน้างาน |

ติดตรงไหนแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย
<!-- /glance -->

> หลักของคาบนี้: **ทุกบรรทัดที่ส่ง ต้องอธิบายได้และแก้ได้ต่อหน้าโค้ช**

## 1. เมื่อจบคาบ ทำอะไรได้

- **LO1** ใช้ Crazy 8s คิดไอเดีย 8 แบบจากโจทย์ Design Thinking ของตัวเอง แล้วเลือก 1 ไอเดียด้วยเกณฑ์ที่เขียนไว้ (ขั้น Ideate)
- **LO2** แก้อุปกรณ์ภาคสนาม (Eva Kit) ให้ส่งค่าจริงที่ตอบโจทย์ของตัวเอง (ค่าเซนเซอร์ หรือผล Edge AI) ไปที่ `broker.bentoedge.com` (พื้นที่ topic ของตัวเอง)
- **LO3** สร้างจอหน้างานที่ออกแบบใน HMI Studio รันบน Emulator (ส่งลง reTerminal ของเราเอง) และรับค่าจาก Eva Kit ของตัวเอง
- **LO4** สาธิตระบบ 3 นาที ชี้ 3 จุดในโค้ดที่เขียนหรือแก้เอง และแก้สด 1 จุดตามที่โค้ชขอภายใน 2 นาที
- **LO5** วางแผนก่อนเริ่มช่วงที่ 2 ด้วยรายการตรวจของตัวเอง
- **LO6** ตั้งงบ widget ของจอตัวเองก่อนวาด และบอกได้ว่าจอแบบไหนที่ลูกค้ายอมจ่าย (LVGL ขั้น 7)

### วันนี้ทำอะไร และใช้จริงที่ไหน

| ภาพ | ทำอะไร | ตัวอย่างหรือภารกิจ | ใช้จริงที่ไหน |
|---|---|---|---|
| <img src="../../slides/img/ex/aiot-s01-12-every-sense-at-once.webp" alt="จอ Eva Kit อ่านทุกเซนเซอร์ในคำสั่งเดียว" width="120"> | กิจกรรม 1 คิดไอเดีย 8 แบบ แล้วเลือกหนึ่ง | [`aiot-s01-12-every-sense-at-once`](https://ide.bentoedge.com/?example=aiot-s01-12-every-sense-at-once&board=ifx.psoc_edge_e84.eval_epc2) (Eva Kit เท่านั้น) | ทีมผลิตภัณฑ์คัดไอเดียก่อนลงทุนสร้างจริง |
| <img src="../../slides/img/ex/aiot-s10-08-real-sensor-leaves-the-board.webp" alt="จอ Eva Kit ค่าจริงจากโต๊ะนี้ออกไปหาคนอื่น" width="120"> | กิจกรรม 2 ส่งค่าจริงของ Eva ขึ้น broker | [`aiot-s10-08-real-sensor-leaves-the-board`](https://ide.bentoedge.com/?example=aiot-s10-08-real-sensor-leaves-the-board&board=ifx.psoc_edge_e84.eval_epc2) (Eva Kit เท่านั้น) | ค่าจากเซนเซอร์หน้างานขึ้นระบบกลางให้คนที่อยู่ไกลเห็น (วันนี้ลูกบิดแทนค่าที่ Eva ไม่มี) |
| <img src="../../slides/img/steps/s07/s07-p30-ret-plain.webp" alt="จอ reTerminal ค่าจาก eva-00 ป้าย LIVE วงโค้ง 50 เปอร์เซ็นต์" width="120"> | กิจกรรม 3 ต่อจอรับค่า แล้วเปลี่ยนเป็นคำของหน้างาน | `reterminal_panel.py` (แบบจาก [`tiny-tank`](https://ide.bentoedge.com/?example=tiny-tank), ภารกิจ Scene `first_fill`) | คนเฝ้าถังมองจอครั้งเดียวรู้ว่าต้องไปเปิดปั๊มไหม |
| <img src="../../slides/img/guide/ide_first-project_shots_studio-s9.webp" alt="HMI Studio เขียนโค้ดแล้วรันจอใน Emulator" width="120"> | กิจกรรม 4 ออกแบบจอใน HMI Studio | ไฟล์ของกิจกรรม 3 | ช่างปรับคำและสีจอให้ตรงหน้างาน โดยไม่ต้องจัดตำแหน่งเอง |
| <img src="../../slides/img/steps/s08/s08-p02-eva-field.webp" alt="จอ Eva Kit อุปกรณ์ภาคสนาม ป้าย LIVE ส่งแล้ว 18 ครั้ง" width="120"> | งานรวม สาธิตครบสาย 3 นาที | `eva_field_node.py` + `reterminal_panel.py` | รายงานก่อนส่งมอบว่าค่าถึงจอ เตือนเมื่อข้ามเกณฑ์ และคนหน้างานรับทราบกลับถึงอุปกรณ์ |
| <img src="../../slides/img/ex/tiny-tank.webp" alt="จอถังน้ำ วงโค้งระดับน้ำ ปุ่ม และป้ายสถานะ" width="120"> | สนามของฉัน ให้ Scene ตรวจงานของเรา | ภารกิจ `first_fill` ([`tiny-tank`](https://ide.bentoedge.com/?example=tiny-tank)) และ `auto_fill` ([`hmi-farm-scene-mid`](https://ide.bentoedge.com/?example=hmi-farm-scene-mid) ดูใน Emulator เท่านั้น ไม่มีขา Eva) | ทดสอบกับหน้างานจำลองก่อนไปติดตั้งจริง ผล `auto_fill` ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 ผล `first_fill` โค้ชเฉลยบนจอ |

ขั้นที่ใช้ reTerminal จริง โค้ชทำให้ดูก่อน แล้วทุกคนทำบน reTerminal ของตัวเอง ถ้าบอร์ดไม่พร้อม ทำบน BENTO Emulator ได้ และมีภาพสำรองในกิจกรรม 3

<img src="../../slides/img/steps/s08/s08-p03-four-jobs.webp" alt="จอ Eva ส่งค่าออกไป (ซ้าย) และจอ reTerminal ป้ายขาด (ขวา)" width="760">

## 2. จังหวะ 3 ชั่วโมง (วันนี้เป็นวันสาธิต จังหวะต่างจากปกติ)

| เวลา | ช่วง | ใครทำอะไร |
|---|---|---|
| 0:00 | ดูคลิปเพื่อนและโค้ชสุ่มถามสด (10 นาที) | เปิดคลิปความรู้ของคาบ 7 จากคนละหัวข้อ 2 คลิป แล้วถาม 1 ข้อต่อคน |
| 0:10 | โค้ชอธิบายกติกางานรวม (ลำดับสาธิต เกณฑ์ 20 คะแนน สิ่งที่โค้ชจะขอแก้สด) แล้วปูพื้นก่อนลงมือ 3 ภาพ ภาพละราว 4 นาที (โค้ชทำ 1 นาที ผู้เรียนลอง 3 นาที) | ① ทวนก่อนสร้าง เครื่องสถานะ: โค้ชชี้ป้าย SIM → LIVE → ขาด ผู้เรียนเปิด `reterminal_panel.py` ของคาบ 7 หา `STALE_MS` กับ `judge()` แล้วทายว่าถ้าเช็กระดับก่อนเช็กว่าข้อมูลขาด ตอน Eva เงียบจอจะขึ้นอะไร (ลำดับตรวจจากเข้มสุดเรียนในคาบ 3 แล้ว) ② จอแย่ vs จอดี: ผู้เรียนเปิด [`dash-ctrl-full`](https://ide.bentoedge.com/?example=dash-ctrl-full&board=ifx.psoc_edge_e84.eval_epc2) มองจอ 3 วินาที หันหนี แล้วตอบว่าลูกบิดอยู่ที่เท่าไร ③ LVGL ขั้น 7 งบ widget: ผู้เรียนเขียนงบจอของตัวเองลงใบงาน จอเดียวกี่ชิ้น ชิ้นไหนตัดได้ วิดีโอ Crazy 8s และ State Machines ดูเป็นการบ้าน |
| 0:25 | Ideate: Crazy 8s แล้วเลือก 1 | กิจกรรม 1 (ทำคนเดียว 20 นาที) |
| 0:45 | สปรินต์สร้าง | กิจกรรม 2, 3 และ 4 ตามลำดับ (ยืดเส้น 5 นาทีราว 1:20) โดยโค้ชเดินดูทีละโต๊ะ |
| 2:00 | รอบสาธิต (งานรวม) | คนละ 3 นาที และแก้สด 1 จุดที่โค้ชขอ ไม่เกิน 2 นาที เรียงตามเลขโต๊ะ ส่วนคนที่ยังไม่ถึงคิวขัดเกลางานต่อ รอบนี้ทันราว 10 คน คนที่ไม่ทันคิวสาธิตต้นคาบ 9 ด้วยเกณฑ์เดียวกัน (ช่วงต้นของคาบ 9 กันเวลาไว้ให้แล้ว) |
| 2:52 | สรุปท้ายคาบ และรายการทบทวนก่อนเข้าช่วงที่ 2 | บันทึกท้ายคาบ 1 บรรทัด |

### ทวนก่อนสร้าง: เครื่องสถานะ และค่าที่ Eva วัดได้

<img src="../../slides/img/steps/s08/s08-p09-live-and-stale.webp" alt="จอ reTerminal เครื่องเดียวกัน ป้าย LIVE ค่า 50 (ซ้าย) และป้ายขาดหลังค่าหยุดมา (ขวา)" width="760">

ป้ายมีได้ทีละสถานะเดียว: SIM เป็น LIVE เมื่อได้ค่าแรก และเป็น ขาด เมื่อไม่มีค่าใหม่นานเกิน `STALE_MS`

<img src="../../slides/img/steps/s08/s08-p10-snapshot-keys.webp" alt="ค่าจาก snapshot ขึ้นบนจอ Eva (Emulator) อักษร A ถึง D" width="700">

**A** `sensors.snapshot()` อ่านครั้งเดียวได้ทุกช่อง **B** `s["pot"]["percent"]` ขึ้นช่อง pot **C** `["capsense"]` ขึ้นช่องปุ่มกับแถบเลื่อน **D** `["bmi270"]["ax"]` ขึ้นช่อง IMU

### จอแย่ vs จอดี และงบ widget (LVGL ขั้น 7)

| ก่อน | หลัง | ลองคิดต่อ (ข้อสันนิษฐาน) |
|---|---|---|
| [`dash-ctrl-full`](https://ide.bentoedge.com/?example=dash-ctrl-full&board=ifx.psoc_edge_e84.eval_epc2) การ์ด 4 ใบ (ไฟ ปุ่ม แผ่นสัมผัส ลูกบิด) รวม 28 ชิ้นบนจอเดียว | [`aiot-lvgl-sec3-eva-ex08-real-dashboard`](https://ide.bentoedge.com/?example=aiot-lvgl-sec3-eva-ex08-real-dashboard&board=ifx.psoc_edge_e84.eval_epc2) 3 แท็บ ADC Accel Gyro แท็บละเรื่อง | จอที่คนหน้างานมองแวบเดียวแล้วรู้ว่าต้องทำอะไร โดยไม่ต้องอบรม |

<img src="../../slides/img/steps/s08/s08-pvg-poor.webp" alt="จอ dash-ctrl-full ทุก widget บนจอเดียว กรอบ 1 ครอบทั้งจอ" width="400"> <img src="../../slides/img/steps/s08/s08-pvg-good.webp" alt="จอ 3 แท็บ ADC Accel Gyro กรอบ 1 ครอบทั้งจอ" width="400">

กรอบ ① คือพื้นที่ที่ตาต้องกวาด: ซ้าย 28 ชิ้นพร้อมกัน ขวาแท็บละเรื่อง

- **สีเทา = ปกติ** สีมีไว้บอกสิ่งที่ผิดปกติเท่านั้น
- **ระดับของจอ:** Scene ทั้งหน้างาน = L1, จอหลักของ Eva = L2, หน้าค่าเซนเซอร์หนึ่งตัว = L3, serial ใน TERMINAL = L4
- **งบ widget:** ตั้งจำนวนชิ้นบนจอเดียวเองก่อนวาด จอของเราในกิจกรรม 4 ใช้ 9 ชิ้น จึงตั้งงบของฉันไว้ 12 ซึ่งต้องไม่เกินงบของคอร์ส ตัวอย่าง [`aiot-s04-06-layout-budget`](https://ide.bentoedge.com/?example=aiot-s04-06-layout-budget) บอกว่างบของคอร์สคือ 32 ชิ้นต่อหน้า และเพดานเฟิร์มแวร์ของ Eva คือ 64 (เกินแล้วได้ `RuntimeError`) เกินงบให้แยกเรื่องไปอีกแท็บหรืออีกหน้า
- โมดูล `ui` ไม่มี style, flex/grid, `lv_timer` และการเลือกฟอนต์ของ LVGL ตัวเต็ม เราจัดตำแหน่งด้วย HMI Studio แทน
- **ถามตัวเอง:** อันไหนที่โรงงาน/SME ยอมจ่าย เพราะอะไร

#### ลองจอรวม: ส่ง dash-ctrl-full ลง Eva Kit (1/3)

1. ใน **BENTO IDE** แถบบนสุด กด **Welcome**
2. ใน **BENTO IDE** กดการ์ด **PSoC Edge Eval Kit**
3. ใน **BENTO IDE** มุมขวาบนของกล่อง กด **✕**

<img src="../../slides/img/steps/s08/s08-st-pickeva.webp" alt="ปุ่ม Welcome เลข 1 การ์ด PSoC Edge Eval Kit เลข 2 ปุ่มปิด เลข 3" width="760">

*ในภาพ: ปุ่ม Welcome เลข 1 การ์ด PSoC Edge Eval Kit เลข 2 ปุ่มปิด เลข 3*

**ควรเห็น** แถบล่างของ IDE ขึ้นชื่อ **PSoC Edge Eval Kit**

#### ลองจอรวม: ส่ง dash-ctrl-full ลง Eva Kit (2/3)

1. ใน **Chrome** กดลิงก์ [`dash-ctrl-full`](https://ide.bentoedge.com/?example=dash-ctrl-full&board=ifx.psoc_edge_e84.eval_epc2)
2. ใน **BENTO IDE** ด้านล่างของการ์ดตัวอย่าง กด **Open in Python**

<img src="../../slides/img/steps/s08/s08-st-pop-dash.webp" alt="การ์ดตัวอย่าง dash-ctrl-full ที่ขึ้นหลังกดลิงก์ เลข 1 ปุ่ม Open in Python เลข 2" width="760">

*ในภาพ: การ์ดตัวอย่าง dash-ctrl-full ที่ขึ้นหลังกดลิงก์ เลข 1 ปุ่ม Open in Python เลข 2*

**ควรเห็น** ตัวแก้ไขมีโค้ดของ `dash-ctrl-full`

#### ลองจอรวม: ส่ง dash-ctrl-full ลง Eva Kit (3/3)

> **เช็กก่อนต่อบอร์ด:** ที่จอบอร์ด หน้า Home › การ์ด **BENTO Playground** ถ้ายังมีโปรแกรมเก่ารันอยู่ ให้ลบก่อน
> - กดปุ่มถังขยะที่แถวบนของหน้า (ถ้าขึ้น **Tap again** ให้กดซ้ำ)
> - ถ้าโปรแกรมเต็มจอ ให้แตะมุมซ้ายบนของจอ › **Delete** › **Tap again**
>
> บอร์ดจะเริ่มใหม่เอง ถ้าข้ามขั้นนี้ TERMINAL จะขึ้น `[MQTT] Connecting to …` เองทั้งที่ยังไม่ได้รันอะไร

1. ใน **BENTO IDE** มุมขวาบน กด **Connect**
2. ใน **Chrome** กล่องเลือกพอร์ต คลิกแถว **KitProg3**
3. ใน **Chrome** กล่องเดียวกัน กด **Connect**
4. ใน **BENTO IDE** แถบเครื่องมือ กด **Program to Device**
5. ใน **BENTO IDE** ถ้าขึ้นกล่อง **Replace … on the board?** กด **Replace** (ไม่ขึ้นก็ข้าม)
6. ใน **BENTO IDE** กล่อง **Upload Successful** กด **OK**

<img src="../../slides/img/steps/s08/s08-st7-eva3.webp" alt="ปุ่ม Connect เลข 1 แถว KitProg3 เลข 2 ปุ่ม Connect ของกล่อง เลข 3 ปุ่ม Program to Device เลข 4 ปุ่ม Replace เลข 5 ปุ่ม OK เลข 6" width="760">

*ในภาพ: ปุ่ม Connect เลข 1 แถว KitProg3 เลข 2 ปุ่ม Connect ของกล่อง เลข 3 ปุ่ม Program to Device เลข 4 ปุ่ม Replace เลข 5 ปุ่ม OK เลข 6*

**ควรเห็น** จอ Eva ขึ้นการ์ด 4 ใบ มอง 3 วินาที หันหนี แล้วตอบว่าลูกบิดอยู่ที่เท่าไร

### LVGL ต่อจอ: งบการรีเฟรชของแดชบอร์ดจริง


#### LVGL ต่อจอ: งบการรีเฟรชของแดชบอร์ดจริง

1. ใน **BENTO IDE** แถบบนสุด กด **Welcome**
2. ใน **BENTO IDE** กดการ์ด **PSoC Edge Eval Kit**
3. ใน **BENTO IDE** มุมขวาบนของกล่อง กด **✕**

<img src="../../slides/img/steps/s08/s08-st-pickeva.webp" alt="ปุ่ม Welcome เลข 1 การ์ด PSoC Edge Eval Kit เลข 2 ปุ่มปิด เลข 3" width="760">

*ในภาพ: ปุ่ม Welcome เลข 1 การ์ด PSoC Edge Eval Kit เลข 2 ปุ่มปิด เลข 3*

**ควรเห็น** แถบล่างของ IDE ขึ้นชื่อ **PSoC Edge Eval Kit**

#### LVGL ต่อจอ: งบการรีเฟรชของแดชบอร์ดจริง (ต่อ 1)

1. ใน **Chrome** กดลิงก์ [`aiot-lvgl-sec3-eva-ex08-real-dashboard`](https://ide.bentoedge.com/?example=aiot-lvgl-sec3-eva-ex08-real-dashboard&board=ifx.psoc_edge_e84.eval_epc2)
2. ใน **BENTO IDE** ด้านล่างของการ์ดตัวอย่าง กด **Open in Python**

<img src="../../slides/img/steps/s08/s08-st-pop-ex08.webp" alt="การ์ดตัวอย่าง aiot-lvgl-sec3-eva-ex08-real-dashboard ที่ขึ้นหลังกดลิงก์ เลข 1 ปุ่ม Open in Python เลข 2" width="760">

*ในภาพ: การ์ดตัวอย่าง aiot-lvgl-sec3-eva-ex08-real-dashboard ที่ขึ้นหลังกดลิงก์ เลข 1 ปุ่ม Open in Python เลข 2*

**ควรเห็น** ตัวแก้ไขมีโค้ดแดชบอร์ดสามแท็บ

#### LVGL ต่อจอ: งบการรีเฟรชของแดชบอร์ดจริง (ต่อ 2)

> **เช็กก่อนต่อบอร์ด:** ที่จอบอร์ด หน้า Home › การ์ด **BENTO Playground** ถ้ายังมีโปรแกรมเก่ารันอยู่ ให้ลบก่อน
> - กดปุ่มถังขยะที่แถวบนของหน้า (ถ้าขึ้น **Tap again** ให้กดซ้ำ)
> - ถ้าโปรแกรมเต็มจอ ให้แตะมุมซ้ายบนของจอ › **Delete** › **Tap again**
>
> บอร์ดจะเริ่มใหม่เอง ถ้าข้ามขั้นนี้ TERMINAL จะขึ้น `[MQTT] Connecting to …` เองทั้งที่ยังไม่ได้รันอะไร

1. ใน **BENTO IDE** มุมขวาบน กด **Connect**
2. ใน **Chrome** กล่องเลือกพอร์ต คลิกแถว **KitProg3**
3. ใน **Chrome** กล่องเดียวกัน กด **Connect**
4. ใน **BENTO IDE** แถบเครื่องมือ กด **Program to Device**
5. ใน **BENTO IDE** ถ้าขึ้นกล่อง **Replace … on the board?** กด **Replace** (ไม่ขึ้นก็ข้าม)
6. ใน **BENTO IDE** กล่อง **Upload Successful** กด **OK**

<img src="../../slides/img/steps/s08/s08-st7-eva3.webp" alt="ปุ่ม Connect เลข 1 แถว KitProg3 เลข 2 ปุ่ม Connect ของกล่อง เลข 3 ปุ่ม Program to Device เลข 4 ปุ่ม Replace เลข 5 ปุ่ม OK เลข 6" width="760">

*ในภาพ: ปุ่ม Connect เลข 1 แถว KitProg3 เลข 2 ปุ่ม Connect ของกล่อง เลข 3 ปุ่ม Program to Device เลข 4 ปุ่ม Replace เลข 5 ปุ่ม OK เลข 6*

**ควรเห็น** จอ Eva ขึ้นแท็บ ADC Accel Gyro

#### LVGL ต่อจอ: งบการรีเฟรชของแดชบอร์ดจริง (ต่อ 3)

1. ที่จอ **Eva Kit** แถบบนของจอ แตะแท็บ **ADC**
2. ที่บอร์ด **Eva Kit** หมุนลูกบิด **POTEN** แล้วดูแถบ ADC บนจอ (เลข 2) ขยับตาม ไม่ต้องลากแถบบนจอ

<img src="../../slides/img/steps/s08/s08-p13b-tabs-bar-before-after.webp" alt="แท็บ ADC เลข 1 แถบ ADC และตัวเลขโวลต์ก่อนและหลังหมุนลูกบิด เลข 2" width="760">

*ในภาพ: แท็บ ADC เลข 1 แถบ ADC และตัวเลขโวลต์ก่อนและหลังหมุนลูกบิด เลข 2*

**ควรเห็น** แถบและตัวเลขโวลต์ขยับตามลูกบิดโดยไม่กระตุก

> **จอไม่ขยับ:** ตัวอย่างรันครบเวลาแล้วหยุด ทำหน้า (ต่อ 2) ขั้น 4–6 ใหม่

**อ่าน** โค้ดท้ายไฟล์ นับว่ามี widget กี่ชิ้นถูกอัปเดตต่อรอบลูป: ____


- **ควรเห็น:** แถบและตัวเลขโวลต์ขยับตามลูกบิดโดยไม่กระตุก
- **ติดขัด:** จอไม่ขยับ กด **Program to Device** ใหม่ ตัวอย่างรันครบเวลาแล้วจะหยุด

## 3. เตรียมสนาม (ทำก่อนเริ่มกิจกรรม)

- [ ] Eva Kit ต่อสาย USB และต่อ Wi-Fi ของห้องที่การ์ด **Wi-Fi Setting** ส่วน reTerminal ของแต่ละคนต่อ IDE ด้วย PIN ตามคาบ 6 (ไม่พร้อม ใช้ภาพสำรองและ Emulator)
- [ ] บัญชีโบรกเกอร์ห้องเรียนพร้อมใช้: ดูชื่อผู้ใช้ที่ <https://broker.bentoedge.com/me> ส่วนรหัสผ่านใช้รหัสบนบัตรที่ผู้สอนแจก ถ้าไม่ได้รับบัตร บัตรหาย หรือลืม กด **ขอรหัสผ่าน MQTT ใหม่** ที่หน้านั้น (ดู [ค่าที่ต้องใช้](../../tracks/CLASS_BROKER_th.md)) เก็บรหัสไว้กับตัว **ไม่พิมพ์ลงไฟล์** (ยกเว้น reTerminal จริง ดูกิจกรรม 3) ใช้ชื่อผู้ใช้ `<ชื่อผู้ใช้>` (พิมพ์เล็ก) ทั้ง Eva และ reTerminal ต้องใช้บัญชีเดียวกัน เพราะ topic ขึ้นต้น `bento/<ชื่อผู้ใช้>/` เหมือนกัน ส่งแต่ค่าทดสอบ ห้ามข้อมูลส่วนตัวของใคร
- [ ] คู่ไฟล์จากคาบ 7 ที่รันได้แล้ว [`../s07-modbus-link/examples/eva_field_node.py`](../s07-modbus-link/examples/eva_field_node.py) และ [`../s07-modbus-link/examples/reterminal_panel.py`](../s07-modbus-link/examples/reterminal_panel.py) ยังไม่ผ่านกิจกรรม 3 ของคาบ 7 ให้ทำก่อน
- [ ] ไฟล์ .zip ของจอจากคาบ 6 และแผนที่การเดินทางของข้อมูลจากคาบ 7
- [ ] ใบงาน `design-thinking/dt-2-define_th.md` และ [`design-thinking/dt-3-ideate_th.md`](../../design-thinking/dt-3-ideate_th.md) ฉบับเปล่า
- [ ] กระดาษ A4 1 แผ่นกับปากกาเมจิก

## 4. กิจกรรมของวันนี้ (ทำคนเดียวได้ทุกกิจกรรม)

ระดับของวันนี้ (0–5) คือกิจกรรมสูงสุดที่ผ่าน งานรวมวันนี้เป็น **งานรวมใหญ่** ให้คะแนนแยก คิดเป็น 15% ตามเกณฑ์ของหลักสูตร ไม่ต้องทำให้ใหญ่ ทำให้ครบสายและอธิบายได้ก่อน ติดเกิน 5 นาที ดูหัวข้อ "ติดขัด?" ท้ายใบงานฉบับเว็บ แล้วค่อยเรียกโค้ช

### ด่านของคาบ (โค้ชติ๊ก)

- **ด่าน 0 (ต้นคาบ):** เปิด `eva_field_node.py` ของคาบ 7 กด **Program to Device** ลง Eva Kit และ `reterminal_panel.py` ลง reTerminal (ครั้งแรกใส่ BENTO PIN) แล้วโชว์เพื่อน 1 คนว่าทั้งสองจอขึ้นป้าย SIM หรือ LIVE **บอร์ดมีปัญหา: Run on Emulator** ทีละไฟล์ ป้ายเป็น SIM

<img src="../../slides/img/steps/s08/s08-p05a-two-screens.webp" alt="จอ Eva (ซ้าย) และจอ reTerminal (ขวา) จาก Emulator ป้าย LIVE ค่า 50 ทั้งคู่" width="760">

- [ ] **ด่าน 1:** กระดาษ 8 ช่อง ตารางคะแนน 3 ไอเดีย และประโยคเดียวที่ใช้ของที่ Eva วัดได้จริง (กิจกรรม 1)
- [ ] **ด่าน 2:** จอจาก HMI Studio รับค่าได้ (SIM หรือ LIVE) แตะ **รับทราบ** แล้วบรรทัดล่างเปลี่ยน (กิจกรรม 3 และ 4)
- [ ] **ด่าน 3:** สาธิต 3 นาทีต่อหน้าทั้งห้อง ชี้ 3 จุดในโค้ดที่แก้เอง และแก้สด 1 จุดภายใน 2 นาที (งานรวม)

<img src="../../slides/img/steps/s08/s08-p05b-ack-line.webp" alt="จอ reTerminal หลังแตะรับทราบ ปุ่มรับทราบ อักษร A บรรทัดล่าง ส่งรับทราบ #1 ไปที่ eva-00 อักษร B" width="480">

**A** `acknowledge()` ทำงานเมื่อแตะ **รับทราบ** คำรับทราบวิ่งกลับถึง Eva **B** `note.text(...)` เปลี่ยนบรรทัดล่างเป็น ส่งรับทราบ #1 ไปที่ eva-00

ท้ายคาบโค้ชเขียน "ไปต่อ 1 ข้อ" ลงแฟ้มหลักฐานของเรา (ภาพจอ บรรทัดที่แก้ และคำอธิบาย 2 บรรทัด)

#### ด่าน 0: เอาคู่ไฟล์คาบ 7 ลงสองบอร์ด (ต่อ 1/9 Eva เลือกบอร์ด คัดลอกไฟล์)

1. ใน **BENTO IDE** แถบบนสุด กด **Welcome**
2. ใน **BENTO IDE** กดการ์ด **PSoC Edge Eval Kit**
3. ใน **BENTO IDE** มุมขวาบนของกล่อง กด **✕**
4. ใน **Chrome** กดลิงก์ [`eva_field_node.py`](https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s07-modbus-link/examples/eva_field_node.py) ดูชื่อไฟล์บนหน้า
5. ใน **Chrome** ขวาบนของช่องโค้ด กดไอคอน **Copy raw file**

<img src="../../slides/img/steps/s08/s08-st7-eva1.webp" alt="ปุ่ม Welcome เลข 1 การ์ด PSoC Edge Eval Kit เลข 2 ปุ่มปิด เลข 3 ชื่อไฟล์ eva_field_node.py เลข 4 ไอคอน Copy raw file เลข 5" width="760">

*ในภาพ: ปุ่ม Welcome เลข 1 การ์ด PSoC Edge Eval Kit เลข 2 ปุ่มปิด เลข 3 ชื่อไฟล์ eva_field_node.py เลข 4 ไอคอน Copy raw file เลข 5*

**ควรเห็น** ไอคอนคัดลอกเปลี่ยนเป็นเครื่องหมายถูก

#### ด่าน 0: เอาคู่ไฟล์คาบ 7 ลงสองบอร์ด (ต่อ 2/9 Eva วางไฟล์)

6. ใน **BENTO IDE** คลิกในช่องโค้ด กด **Ctrl+A** (Mac ⌘A)
7. ใน **BENTO IDE** กด **Ctrl+V** (Mac ⌘V) วางไฟล์จากขั้น 5 หน้าก่อน
8. ใน **BENTO IDE** บรรทัด 37 `DESK = "00"` พิมพ์เลขโต๊ะ 2 หลัก

<img src="../../slides/img/steps/s08/s08-st7-eva2.webp" alt="โค้ดถูกเลือกทั้งไฟล์ เลข 6 บรรทัดแรกหลังวาง เลข 7 บรรทัด DESK เลข 8" width="760">

*ในภาพ: โค้ดถูกเลือกทั้งไฟล์ เลข 6 บรรทัดแรกหลังวาง เลข 7 บรรทัด DESK เลข 8*

**ควรเห็น** บรรทัด 1 ขึ้นต้น `# eva_field_node.py`

#### ด่าน 0: เอาคู่ไฟล์คาบ 7 ลงสองบอร์ด (ต่อ 3/9 Eva ต่อบอร์ดแล้วส่ง)

> **เช็กก่อนต่อบอร์ด:** ที่จอบอร์ด หน้า Home › การ์ด **BENTO Playground** ถ้ายังมีโปรแกรมเก่ารันอยู่ ให้ลบก่อน
> - กดปุ่มถังขยะที่แถวบนของหน้า (ถ้าขึ้น **Tap again** ให้กดซ้ำ)
> - ถ้าโปรแกรมเต็มจอ ให้แตะมุมซ้ายบนของจอ › **Delete** › **Tap again**
>
> บอร์ดจะเริ่มใหม่เอง ถ้าข้ามขั้นนี้ TERMINAL จะขึ้น `[MQTT] Connecting to …` เองทั้งที่ยังไม่ได้รันอะไร

1. ใน **BENTO IDE** มุมขวาบน กด **Connect**
2. ใน **Chrome** กล่องเลือกพอร์ต คลิกแถว **KitProg3**
3. ใน **Chrome** กล่องเดียวกัน กด **Connect**
4. ใน **BENTO IDE** แถบเครื่องมือ กด **Program to Device**
5. ใน **BENTO IDE** ถ้าขึ้นกล่อง **Replace … on the board?** กด **Replace** (ไม่ขึ้นก็ข้าม)
6. ใน **BENTO IDE** กล่อง **Upload Successful** กด **OK**

<img src="../../slides/img/steps/s08/s08-st7-eva3.webp" alt="ปุ่ม Connect เลข 1 แถว KitProg3 เลข 2 ปุ่ม Connect ของกล่อง เลข 3 ปุ่ม Program to Device เลข 4 ปุ่ม Replace เลข 5 ปุ่ม OK เลข 6" width="760">

*ในภาพ: ปุ่ม Connect เลข 1 แถว KitProg3 เลข 2 ปุ่ม Connect ของกล่อง เลข 3 ปุ่ม Program to Device เลข 4 ปุ่ม Replace เลข 5 ปุ่ม OK เลข 6*

**ควรเห็น** กล่อง Upload Successful แล้วจอ Eva ขึ้นฟอร์ม **บัญชีโบรกเกอร์ห้องเรียน**

#### ด่าน 0: เอาคู่ไฟล์คาบ 7 ลงสองบอร์ด (ต่อ 4/9 Eva ใส่บัญชีบนจอ)

1. ที่จอ **Eva Kit** แตะช่อง **ชื่อผู้ใช้**
2. ที่จอ **Eva Kit** แป้นพิมพ์บนจอ พิมพ์ชื่อผู้ใช้บนบัตร
3. ที่จอ **Eva Kit** แตะช่อง **รหัสผ่าน**
4. ที่จอ **Eva Kit** พิมพ์รหัสผ่านบนบัตร
5. ที่จอ **Eva Kit** แตะ **เชื่อมต่อ**
6. ที่จอ **Eva Kit** ดูป้ายขวาบน

<img src="../../slides/img/steps/s08/s08-st7-eva4.webp" alt="ช่องชื่อผู้ใช้ เลข 1 แป้นพิมพ์ เลข 2 ช่องรหัสผ่าน เลข 3 แป้นพิมพ์ เลข 4 ปุ่มเชื่อมต่อ เลข 5 ป้าย LIVE เลข 6" width="760">

*ในภาพ: ช่องชื่อผู้ใช้ เลข 1 แป้นพิมพ์ เลข 2 ช่องรหัสผ่าน เลข 3 แป้นพิมพ์ เลข 4 ปุ่มเชื่อมต่อ เลข 5 ป้าย LIVE เลข 6*

**ควรเห็น** ป้าย **LIVE**

#### ด่าน 0: เอาคู่ไฟล์คาบ 7 ลงสองบอร์ด (ต่อ 5/9 เปิด IDE อีกแท็บ เลือก reTerminal)

> **ก่อนขั้น 1** ใน **Chrome** กด **Ctrl+T** (Mac ⌘T) เปิดแท็บใหม่ พิมพ์ `ide.bentoedge.com` แล้วกด Enter (แท็บเดิมของ Eva เปิดทิ้งไว้)

<img src="../../slides/img/steps/s08/s08-tx-newtab.webp" alt="แท็บใหม่ A ช่องที่อยู่พิมพ์ ide.bentoedge.com B" width="600">

*ในภาพ: A แท็บใหม่ B ช่องที่อยู่ที่พิมพ์ ide.bentoedge.com แล้ว (ยังไม่กด Enter)*

1. ใน **BENTO IDE** (แท็บใหม่) แถบบนสุด กด **Welcome**
2. ใน **BENTO IDE** ช่อง **Search boards...** พิมพ์ `reTerminal`
3. ใน **BENTO IDE** กดการ์ด **BENTO RPi (reTerminal)**
4. ใน **BENTO IDE** มุมขวาบนของกล่อง กด **✕**

<img src="../../slides/img/steps/s08/s08-st7-pickrt.webp" alt="ปุ่ม Welcome เลข 1 ช่องค้นหา เลข 2 การ์ด BENTO RPi เลข 3 ปุ่มปิด เลข 4" width="760">

*ในภาพ: ปุ่ม Welcome เลข 1 ช่องค้นหา เลข 2 การ์ด BENTO RPi เลข 3 ปุ่มปิด เลข 4*

**ควรเห็น** แถบล่างของ IDE ขึ้น **BENTO RPi (reTerminal)**

#### ด่าน 0: เอาคู่ไฟล์คาบ 7 ลงสองบอร์ด (ต่อ 6/9 วางไฟล์ reTerminal)

1. ใน **Chrome** กดลิงก์ [`reterminal_panel.py`](https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s07-modbus-link/examples/reterminal_panel.py) ดูชื่อไฟล์บนหน้า
2. ใน **Chrome** ขวาบนของช่องโค้ด กดไอคอน **Copy raw file**
3. ใน **BENTO IDE** แถบล่าง ตรวจชื่อบอร์ด **BENTO RPi (reTerminal)**
4. ใน **BENTO IDE** คลิกในช่องโค้ด กด **Ctrl+A** (Mac ⌘A)
5. ใน **BENTO IDE** กด **Ctrl+V** (Mac ⌘V) วางไฟล์จากขั้น 2
6. ใน **BENTO IDE** บรรทัด 30 `DESK` พิมพ์เลขเดียวกับ Eva

<img src="../../slides/img/steps/s08/s08-st7-ret2.webp" alt="ชื่อไฟล์ เลข 1 ไอคอน Copy raw file เลข 2 ชื่อบอร์ด เลข 3 โค้ดถูกเลือก เลข 4 บรรทัดแรกหลังวาง เลข 5 บรรทัด DESK เลข 6" width="760">

*ในภาพ: ชื่อไฟล์ เลข 1 ไอคอน Copy raw file เลข 2 ชื่อบอร์ด เลข 3 โค้ดถูกเลือก เลข 4 บรรทัดแรกหลังวาง เลข 5 บรรทัด DESK เลข 6*

**ควรเห็น** บรรทัด 1 ขึ้นต้น `# reterminal_panel.py`

#### ด่าน 0: เอาคู่ไฟล์คาบ 7 ลงสองบอร์ด (ต่อ 7/9 ใส่บัญชีในไฟล์ แล้วส่ง)

1. ใน **BENTO IDE** บรรทัด 40 `CLASS_USER` พิมพ์ชื่อผู้ใช้บนบัตร
2. ใน **BENTO IDE** บรรทัด 41 `CLASS_PASSWORD` พิมพ์รหัสผ่านบนบัตร
3. ใน **BENTO IDE** แถบเครื่องมือ กด **Program to Device**
4. ใน **BENTO IDE** กล่อง **Upload Successful** กด **OK** (ขอ PIN: ทำหน้า 8/9 ก่อน)

<img src="../../slides/img/steps/s08/s08-st7-ret3.webp" alt="บรรทัด CLASS_USER เลข 1 บรรทัด CLASS_PASSWORD เลข 2 ปุ่ม Program to Device เลข 3 ปุ่ม OK เลข 4" width="760">

*ในภาพ: บรรทัด CLASS_USER เลข 1 บรรทัด CLASS_PASSWORD เลข 2 ปุ่ม Program to Device เลข 3 ปุ่ม OK เลข 4*

**ควรเห็น** จอ reTerminal ป้าย **LIVE** เมื่อ Eva ส่งอยู่ (จับคู่แล้ว จบด่าน 0)

> reTerminal พิมพ์ตัวเลขบนจอไม่ได้ จึงใส่บัญชีในไฟล์ **ห้ามแชร์ไฟล์** เลิกคลาสให้ลบออก

#### ด่าน 0: เอาคู่ไฟล์คาบ 7 ลงสองบอร์ด (ต่อ 8/9 จับคู่ครั้งแรก: หา PIN)

1. ที่จอ **reTerminal** หน้าแรก ดูแถว **Wi-Fi** ต้องวงเดียวกับโน้ตบุ๊ก
2. ที่จอ **reTerminal** หน้าแรก แตะ **Settings**
3. ที่จอ **reTerminal** แถบซ้าย แตะ **BENTO IDE**
4. ใน **BENTO IDE** อ่านเลข PIN บนการ์ด **Program your BENTO RPi**

<img src="../../slides/img/steps/s08/s08-st6-pair1.webp" alt="แถว Wi-Fi บนจอ reTerminal เลข 1 ปุ่ม Settings เลข 2 เมนู BENTO IDE เลข 3 เลข PIN บนการ์ดขอ PIN เลข 4" width="760">

*ในภาพ: แถว Wi-Fi บนจอ reTerminal เลข 1 ปุ่ม Settings เลข 2 เมนู BENTO IDE เลข 3 เลข PIN บนการ์ดขอ PIN เลข 4*

**ควรเห็น** ช่อง **PIN from BENTO IDE** บนจอ reTerminal

#### ด่าน 0: เอาคู่ไฟล์คาบ 7 ลงสองบอร์ด (ต่อ 9/9 จับคู่: พิมพ์ PIN)

1. ที่จอ **reTerminal** พิมพ์ PIN ที่ IDE โชว์ ลงช่อง **PIN from BENTO IDE**
2. ที่จอ **reTerminal** หน้าต่าง **Enter your BENTO PIN** พิมพ์ BENTO PIN ที่โค้ชบอก
3. ที่จอ **reTerminal** แตะ **OK**
4. ใน **BENTO IDE** การ์ด **Is this your board?** กด **Yes**
5. ใน **BENTO IDE** กด **Program to Device** อีกครั้ง
6. ใน **BENTO IDE** กล่อง **Upload Successful** กด **OK**

<img src="../../slides/img/steps/s08/s08-st6-pair2.webp" alt="ช่อง PIN from BENTO IDE เลข 1 หน้าต่าง BENTO PIN เลข 2 ปุ่ม OK เลข 3 ปุ่ม Yes เลข 4" width="760">

*ในภาพ: ช่อง PIN from BENTO IDE เลข 1 หน้าต่าง BENTO PIN เลข 2 ปุ่ม OK เลข 3 ปุ่ม Yes เลข 4*

<img src="../../slides/img/steps/s08/s08-st-pd-5.webp" alt="ปุ่ม Program to Device เลข 5" width="760">

*ในภาพ: ปุ่ม Program to Device เลข 5*

<img src="../../slides/img/steps/s08/s08-st-upok-6.webp" alt="กล่อง Upload Successful ปุ่ม OK เลข 6" width="760">

*ในภาพ: กล่อง Upload Successful ปุ่ม OK เลข 6*

**ควรเห็น** จอ reTerminal ป้าย **LIVE** เมื่อ Eva ส่งอยู่

### คำศัพท์ 5 คำของวันนี้

| คำ | ความหมาย |
|---|---|
| ครบสาย | ค่าเดินจากเซนเซอร์ ผ่าน Eva และ broker ไปถึงจอหน้างาน แล้วคำรับทราบเดินกลับมาถึง Eva |
| ข้อมูลขาด (`STALE_MS`) | ไม่มีค่าใหม่นานเกิน `STALE_MS` จอต้องบอกว่าขาด ไม่ค้างค่าเก่าไว้ |
| รับทราบ (ack) | คนหน้างานแตะปุ่ม แล้วข้อความวิ่งกลับไปบอกอุปกรณ์ว่ามีคนเห็นแล้ว |
| งบ widget | จำนวนชิ้นบนจอเดียวที่เราตั้งเองก่อนวาด ต้องไม่เกินงบของคอร์ส 32 เกินงบให้แยกเป็นแท็บหรือหน้าใหม่ |
| งานวาดจอ (GFX) | บน Eva มีงานเดียวที่วาดจอ ชื่อ GFX โค้ดของเราแค่ส่งคำสั่งไปให้ ลูปต้องเรียก `ui.poll()` ทุกรอบ ถ้าลูปค้างรอ broker จอก็ค้างด้วย |

### กิจกรรม 1 คิดไอเดีย 8 แบบ แล้วเลือกหนึ่ง
- **เป้า:** ได้ไอเดีย IoT App ตัวแรกที่ตอบโจทย์ของตัวเอง และทำทันในวันนี้ด้วยของที่มีจริง
- **ทำ:** ใช้ใบงาน [`design-thinking/dt-3-ideate_th.md`](../../design-thinking/dt-3-ideate_th.md)

#### กิจกรรม 1 ดูว่า Eva วัดอะไรได้

1. ใน **BENTO IDE** แถบบนสุด กด **Welcome**
2. ใน **BENTO IDE** กดการ์ด **PSoC Edge Eval Kit**
3. ใน **BENTO IDE** มุมขวาบนของกล่อง กด **✕**

<img src="../../slides/img/steps/s08/s08-st-pickeva.webp" alt="ปุ่ม Welcome เลข 1 การ์ด PSoC Edge Eval Kit เลข 2 ปุ่มปิด เลข 3" width="760">

*ในภาพ: ปุ่ม Welcome เลข 1 การ์ด PSoC Edge Eval Kit เลข 2 ปุ่มปิด เลข 3*

**ควรเห็น** แถบล่างของ IDE ขึ้นชื่อ **PSoC Edge Eval Kit**

> **ทาย** Eva วัดได้กี่อย่างบนจอเดียว จดตัวเลขไว้

#### กิจกรรม 1 ดูว่า Eva วัดอะไรได้ (ต่อ 1)

1. ใน **Chrome** กดลิงก์ [`aiot-s01-12-every-sense-at-once`](https://ide.bentoedge.com/?example=aiot-s01-12-every-sense-at-once&board=ifx.psoc_edge_e84.eval_epc2)
2. ใน **BENTO IDE** ด้านล่างของการ์ดตัวอย่าง กด **Open in Python**

<img src="../../slides/img/steps/s08/s08-st-pop-s0112.webp" alt="การ์ดตัวอย่าง aiot-s01-12-every-sense-at-once ที่ขึ้นหลังกดลิงก์ เลข 1 ปุ่ม Open in Python เลข 2" width="760">

*ในภาพ: การ์ดตัวอย่าง aiot-s01-12-every-sense-at-once ที่ขึ้นหลังกดลิงก์ เลข 1 ปุ่ม Open in Python เลข 2*

**ควรเห็น** ตัวแก้ไขมีโค้ดอ่านทุกเซนเซอร์

#### กิจกรรม 1 ดูว่า Eva วัดอะไรได้ (ต่อ 2)

> **เช็กก่อนต่อบอร์ด:** ที่จอบอร์ด หน้า Home › การ์ด **BENTO Playground** ถ้ายังมีโปรแกรมเก่ารันอยู่ ให้ลบก่อน
> - กดปุ่มถังขยะที่แถวบนของหน้า (ถ้าขึ้น **Tap again** ให้กดซ้ำ)
> - ถ้าโปรแกรมเต็มจอ ให้แตะมุมซ้ายบนของจอ › **Delete** › **Tap again**
>
> บอร์ดจะเริ่มใหม่เอง ถ้าข้ามขั้นนี้ TERMINAL จะขึ้น `[MQTT] Connecting to …` เองทั้งที่ยังไม่ได้รันอะไร

1. ใน **BENTO IDE** มุมขวาบน กด **Connect**
2. ใน **Chrome** กล่องเลือกพอร์ต คลิกแถว **KitProg3**
3. ใน **Chrome** กล่องเดียวกัน กด **Connect**
4. ใน **BENTO IDE** แถบเครื่องมือ กด **Program to Device**
5. ใน **BENTO IDE** ถ้าขึ้นกล่อง **Replace … on the board?** กด **Replace** (ไม่ขึ้นก็ข้าม)
6. ใน **BENTO IDE** กล่อง **Upload Successful** กด **OK**

<img src="../../slides/img/steps/s08/s08-st7-eva3.webp" alt="ปุ่ม Connect เลข 1 แถว KitProg3 เลข 2 ปุ่ม Connect ของกล่อง เลข 3 ปุ่ม Program to Device เลข 4 ปุ่ม Replace เลข 5 ปุ่ม OK เลข 6" width="760">

*ในภาพ: ปุ่ม Connect เลข 1 แถว KitProg3 เลข 2 ปุ่ม Connect ของกล่อง เลข 3 ปุ่ม Program to Device เลข 4 ปุ่ม Replace เลข 5 ปุ่ม OK เลข 6*

**ควรเห็น** จอเดียวแสดง IMU แผ่นสัมผัส ลูกบิด นับแล้วเทียบกับที่ทาย

  2. อ่านคำถาม HMW ข้อที่ชอบที่สุดจากขั้น Define
  3. พับกระดาษเป็น 8 ช่อง จับเวลา **ช่องละ 1 นาที** เขียน 1 ไอเดียต่อช่อง ทุกช่องมี "Eva วัดอะไร" และ "จอบอกใคร"

     <img src="../../slides/img/steps/s08/s08-p14-what-eva-measures.webp" alt="ค่าที่ Eva วัดได้จริง IMU CapSense ลูกบิด" width="600">

  4. คัดเหลือ 3 ให้คะแนนตามตารางในใบงาน เพิ่มเกณฑ์ข้อที่ 4: **ทำทันใน 75 นาทีด้วยคู่ไฟล์คาบ 7** (1–5)
  5. เขียนประโยคเดียว: "IoT App ของฉันช่วย ___ (ใคร) ให้รู้ ___ (อะไร) ทันที เมื่อ ___ (เหตุการณ์)"

     <img src="../../slides/img/steps/s08/s08-p16-real-values.webp" alt="ตัวอย่างค่าจริงส่งออกบนจอ Emulator เลข 30.0 มาจากลูกบิด" width="560">

     เลข 30.0 มาจากลูกบิด POTEN ที่เล่นบทอุณหภูมิ (Eva ไม่มีเซนเซอร์อุณหภูมิที่ Python อ่านได้)
- **ควรเห็น:** ขั้น 1 จอเดียวแสดงค่าเซนเซอร์ของ Eva (IMU แผ่นสัมผัส ลูกบิด) ขั้น 3–5 กระดาษ 8 ช่อง ตารางคะแนน 3 ไอเดีย และประโยคเดียว
- **ผ่านเมื่อ:** โค้ชเห็นกระดาษ 8 ช่องครบ ตารางคะแนน 3 ไอเดีย และประโยคเดียวของไอเดียที่เลือก ซึ่งใช้ของที่ Eva วัดได้จริง
- **ติดขัด:** ติดที่ช่อง 3–4 เป็นเรื่องปกติ เปลี่ยนคนหน้างาน (เวรกลางคืน เจ้าของ ช่างซ่อม) แล้วคิดต่อ

### กิจกรรม 2 ส่งค่าจริงของ Eva ขึ้น broker
- **เป้า:** Eva Kit ส่งค่าที่ไอเดียของเราต้องใช้ แทนค่าเดิมของไฟล์ตัวอย่าง
- **ก่อนเริ่ม:** Eva ต่อ BENTO IDE อยู่ (**Welcome** เลือก **PSoC Edge Eval Kit** แล้วกด **Connect** เลือก **KitProg3** ตามคาบ 7) และตัวแก้ไขมี `eva_field_node.py` ของคาบ 7
- **ทำ:** แก้ `eva_field_node.py` ของตัวเองจากคาบ 7 (แบบ API จาก [`aiot-s10-08-real-sensor-leaves-the-board`](https://ide.bentoedge.com/?example=aiot-s10-08-real-sensor-leaves-the-board&board=ifx.psoc_edge_e84.eval_epc2) ตัวอย่างนั้นใช้ลูกบิดแทนอุณหภูมิ เพราะ Eva ไม่มีเซนเซอร์อุณหภูมิ) เลขบรรทัดนับจากไฟล์คาบ 7 ที่ยังไม่แก้

     <img src="../../slides/img/ex/aiot-s10-08-real-sensor-leaves-the-board.webp" alt="จอ Eva Kit ค่าจริงจากโต๊ะนี้ออกไปหาคนอื่น" width="560">


#### กิจกรรม 2 ส่งค่าจริงของ Eva ขึ้น broker

1. ใน **BENTO IDE** (แท็บ Eva) บรรทัด 63–76 `read_field()` แก้ให้คืนค่าที่ไอเดียต้องใช้
2. ใน **BENTO IDE** บรรทัด 248–249 ใน `send()` แก้คีย์ JSON ให้สั้น รวมไม่เกิน 255 ไบต์

<img src="../../slides/img/steps/s08/s08-st-eva-l63.webp" alt="ฟังก์ชัน read_field ในตัวแก้ไข เลข 1" width="760">

*ในภาพ: ฟังก์ชัน read_field ในตัวแก้ไข เลข 1*

<img src="../../slides/img/steps/s08/s08-st-eva-l248.webp" alt="บรรทัด payload ใน send เลข 2" width="760">

*ในภาพ: บรรทัด payload ใน send เลข 2*

**ควรเห็น** ยังไม่ต้องส่ง แก้ป้ายต่อหน้าถัดไป

> **ทาย** ถ้า `read_field()` คืนค่าแถบเลื่อนแทนลูกบิด เลขบนจอ Eva จะขยับตามมือตรงไหน

#### กิจกรรม 2 ส่งค่าจริงของ Eva ขึ้น broker (ต่อ 1)

1. ใน **BENTO IDE** บรรทัด 157 และ 161 แก้ข้อความป้ายให้บอกว่าวัดอะไร
2. ใน **BENTO IDE** บรรทัด 47 ตรวจว่าเป็น `USE_CLASS_BROKER = True`

<img src="../../slides/img/steps/s08/s08-st-eva-l157.webp" alt="สองบรรทัดป้าย ui.Label เลข 1" width="760">

*ในภาพ: สองบรรทัดป้าย ui.Label เลข 1*

<img src="../../slides/img/steps/s08/s08-st-eva-l47.webp" alt="บรรทัด USE_CLASS_BROKER เลข 2" width="760">

*ในภาพ: บรรทัด USE_CLASS_BROKER เลข 2*

**ควรเห็น** สองจุดแก้แล้ว เฟิร์มแวร์ Eva ต้อง 1.13.4 ขึ้นไป (ต่อ TLS พอร์ต 8886)

#### กิจกรรม 2 ส่งค่าจริงของ Eva ขึ้น broker (ต่อ 2 ส่งลง Eva)

> **เช็กก่อนต่อบอร์ด:** ที่จอบอร์ด หน้า Home › การ์ด **BENTO Playground** ถ้ายังมีโปรแกรมเก่ารันอยู่ ให้ลบก่อน
> - กดปุ่มถังขยะที่แถวบนของหน้า (ถ้าขึ้น **Tap again** ให้กดซ้ำ)
> - ถ้าโปรแกรมเต็มจอ ให้แตะมุมซ้ายบนของจอ › **Delete** › **Tap again**
>
> บอร์ดจะเริ่มใหม่เอง ถ้าข้ามขั้นนี้ TERMINAL จะขึ้น `[MQTT] Connecting to …` เองทั้งที่ยังไม่ได้รันอะไร

1. ใน **BENTO IDE** มุมขวาบน กด **Connect**
2. ใน **Chrome** กล่องเลือกพอร์ต คลิกแถว **KitProg3**
3. ใน **Chrome** กล่องเดียวกัน กด **Connect**
4. ใน **BENTO IDE** แถบเครื่องมือ กด **Program to Device**
5. ใน **BENTO IDE** ถ้าขึ้นกล่อง **Replace … on the board?** กด **Replace** (ไม่ขึ้นก็ข้าม)
6. ใน **BENTO IDE** กล่อง **Upload Successful** กด **OK**

<img src="../../slides/img/steps/s08/s08-st7-eva3.webp" alt="ปุ่ม Connect เลข 1 แถว KitProg3 เลข 2 ปุ่ม Connect ของกล่อง เลข 3 ปุ่ม Program to Device เลข 4 ปุ่ม Replace เลข 5 ปุ่ม OK เลข 6" width="760">

*ในภาพ: ปุ่ม Connect เลข 1 แถว KitProg3 เลข 2 ปุ่ม Connect ของกล่อง เลข 3 ปุ่ม Program to Device เลข 4 ปุ่ม Replace เลข 5 ปุ่ม OK เลข 6*

**ควรเห็น** จอ Eva ขึ้นฟอร์ม **บัญชีโบรกเกอร์ห้องเรียน** ใส่บัญชีตามหน้า "ด่าน 0" (4/9) ขั้น 1–5

#### กิจกรรม 2 ส่งค่าจริงของ Eva ขึ้น broker (ต่อ 3)

1. ที่บอร์ด **Eva Kit** หมุนลูกบิด **POTEN**
2. ที่จอ **reTerminal** ดูวงโค้งขยับตาม
3. ที่บอร์ด **Eva Kit** แตะแผ่นสัมผัส
4. ที่จอ **reTerminal** ดูไฟ **ปุ่มเรียก**

<img src="../../slides/img/steps/s08/s08-st7-flow.webp" alt="ลูกบิด POTEN (ภาพจากแผงจำลอง) เลข 1 วงโค้งบนจอ reTerminal เลข 2 แผ่นสัมผัส เลข 3 ไฟปุ่มเรียก เลข 4" width="760">

*ในภาพ: ลูกบิด POTEN (ภาพจากแผงจำลอง) เลข 1 วงโค้งบนจอ reTerminal เลข 2 แผ่นสัมผัส เลข 3 ไฟปุ่มเรียก เลข 4*

ในภาพเป็นแผงจำลองบอร์ดใน Emulator บนบอร์ด Eva Kit จริง หมุนลูกบิด POTEN และแตะแผ่นสัมผัสบนบอร์ด

<img src="../../slides/img/steps/s08/s08-p02-eva-field.webp" alt="จอ Eva ป้าย LIVE ค่า 50 ส่งแล้ว 18 ครั้ง" width="760">

*ในภาพ: จอ Eva ป้าย LIVE ค่า 50 ส่งแล้ว 18 ครั้ง*

**ควรเห็น** จอ Eva ป้าย **LIVE** "ส่งแล้ว n ครั้ง" เพิ่มทุก 2 วินาที · **ผ่านเมื่อ** อธิบายได้ว่า `read_field()` อ่านอะไร

> **ไม่เห็นแบบนี้:** กลับไปไฟล์คาบ 7 แก้ทีละบรรทัด ถ้าจำนวนค่าที่คืนเปลี่ยน แก้ `level, call = v` (บรรทัด 276) ด้วย

#### กิจกรรม 2 ส่งค่าจริงของ Eva ขึ้น broker (ต่อ 4 บอร์ดมีปัญหา: ใช้ Emulator)

1. ใน **BENTO IDE** บรรทัด 47 แก้เป็น `USE_CLASS_BROKER = False`
2. ใน **BENTO IDE** บอร์ดมีปัญหา: เหนือช่องโค้ด กด **▶ Run on Emulator**
3. ใน **Emulator** แผง **HW** หมุนลูกบิด **POTEN**

<img src="../../slides/img/steps/s08/s08-st-eva-l47-1.webp" alt="บรรทัด USE_CLASS_BROKER เลข 1" width="760">

*ในภาพ: บรรทัด USE_CLASS_BROKER เลข 1*

<img src="../../slides/img/steps/s08/s08-st-run-2.webp" alt="ปุ่ม ▶ รันบน Emulator เลข 2" width="760">

*ในภาพ: ปุ่ม ▶ รันบน Emulator เลข 2*

<img src="../../slides/img/steps/s08/s08-st-knob-3.webp" alt="ลูกบิด POTEN ในแผง HW เลข 3" width="760">

*ในภาพ: ลูกบิด POTEN ในแผง HW เลข 3*

**ควรเห็น** ป้าย **SIM** เลขขยับตามลูกบิด (เลือก **PSoC Edge Eval Kit** ไว้แล้วจากด่าน 0)

ถ้าค่าที่ `read_field()` คืนเปลี่ยนจำนวนหรือชนิด แก้บรรทัด 275–279 ในลูปหลักด้วย (`level, call = v` และป้ายที่แสดงค่า)

<img src="../../slides/img/steps/s08/s08-p20-snapshot-level-send.webp" alt="จอ Eva สองช่องจาก snapshot อักษร A เลขระดับ อักษร B บรรทัดส่งแล้ว อักษร C" width="600">

**A** `sensors.snapshot()` เติมทั้งสองช่องจากเวลาเดียวกัน **B** `int(s["pot"]["percent"])` คือเลขใหญ่ช่องระดับ **C** `json.dumps(...)` ส่งแต่ละครั้ง บรรทัด ส่งแล้ว n ครั้ง เพิ่มขึ้น

- **ควรเห็น:** บนบอร์ดป้ายมุมจอ Eva เป็น **LIVE** ค่าขยับตามลูกบิด และตัวนับ "ส่งแล้ว n ครั้ง" เดินขึ้นทุก 2 วินาที (ถ้าใช้ Emulator แทน ป้าย **SIM** ค่าขยับตามลูกบิด)
- **ผ่านเมื่อ:** ข้อ "ควรเห็น" ครบ (บนบอร์ดหรือ Emulator) และอธิบายได้ว่า `read_field()` อ่านอะไร มาจากเซนเซอร์ไหน
- **ติดขัด:** ไม่รู้ชื่อคีย์ของ `sensors.snapshot()` ใช้ `s["pot"]["percent"]`, `s["capsense"]["btn0"]` `["btn1"]` `["slider"]` และ `s["bmi270"]["ax"]` `["ay"]` `["az"]`

### กิจกรรม 3 ต่อจอรับค่า แล้วเปลี่ยนเป็นคำของหน้างาน
- **เป้า:** จอหน้างานรับค่าจาก Eva ของตัวเองและใช้คำของหน้างานจริง (แบบ API จาก [`tiny-tank`](https://ide.bentoedge.com/?example=tiny-tank) ภารกิจ Scene `first_fill`)
- **ก่อนเริ่ม:** ตัวแก้ไขมี `reterminal_panel.py` ของคาบ 7 และ **Welcome** เลือก **BENTO RPi (reTerminal)** ไว้ส่งลงบอร์ด (หรือรันบน Emulator)
- **ทำ:** แก้ `reterminal_panel.py` ของตัวเองจากคาบ 7

#### กิจกรรม 3 ต่อจอรับค่า แล้วเปลี่ยนเป็นคำของหน้างาน

1. ใน **BENTO IDE** (แท็บ reTerminal) ฟังก์ชัน `listen()` บรรทัด 195 ลงมา แก้ให้อ่านคีย์ใหม่จากกิจกรรม 2
2. ใน **BENTO IDE** บรรทัด 143 พิมพ์หัวจอเป็นคำของหน้างาน

<img src="../../slides/img/steps/s08/s08-st-ret-l195.webp" alt="ฟังก์ชัน listen ในตัวแก้ไข เลข 1" width="760">

*ในภาพ: ฟังก์ชัน listen ในตัวแก้ไข เลข 1*

<img src="../../slides/img/steps/s08/s08-st-ret-l143.webp" alt="บรรทัดหัวจอ เลข 2" width="760">

*ในภาพ: บรรทัดหัวจอ เลข 2*

**ควรเห็น** สองจุดแก้แล้ว

> **ทาย** ถ้า Eva เงียบนานเกิน `STALE_MS` บรรทัดคำบอกจะขึ้นอะไร

#### กิจกรรม 3 ต่อจอรับค่า แล้วเปลี่ยนเป็นคำของหน้างาน (ต่อ 1)

3. ใน **BENTO IDE** บรรทัด 70 พิมพ์คำเมื่อข้อมูลขาด
4. ใน **BENTO IDE** บรรทัด 72 พิมพ์คำเมื่อต่ำเกิน
5. ใน **BENTO IDE** บรรทัด 74 พิมพ์คำเมื่อสูงเกิน
6. ใน **BENTO IDE** ท้ายบรรทัด 31 พิมพ์เหตุผลของตัวเลขเป็นคอมเมนต์

<img src="../../slides/img/steps/s08/s08-st-ret-l67.webp" alt="บรรทัด 70 เลข 3 บรรทัด 72 เลข 4 บรรทัด 74 เลข 5" width="760">

*ในภาพ: บรรทัด 70 เลข 3 บรรทัด 72 เลข 4 บรรทัด 74 เลข 5*

<img src="../../slides/img/steps/s08/s08-st-ret-l31.webp" alt="บรรทัด LOW HIGH เลข 6" width="760">

*ในภาพ: บรรทัด LOW HIGH เลข 6*

**ควรเห็น** คำบอกบนจอเป็นภาษาของคนหน้างาน

#### กิจกรรม 3 ต่อจอรับค่า แล้วเปลี่ยนเป็นคำของหน้างาน (ต่อ 2 เกณฑ์ แล้วส่ง)

7. ใน **BENTO IDE** บรรทัด 32 แก้ `STALE_MS`
8. ใน **BENTO IDE** บรรทัด 31 แก้ `LOW, HIGH`
9. ใน **BENTO IDE** แถบเครื่องมือ กด **Program to Device**
10. ใน **BENTO IDE** กล่อง **Upload Successful** กด **OK**

<img src="../../slides/img/steps/s08/s08-st-ret-710.webp" alt="บรรทัด STALE_MS เลข 7 บรรทัด LOW HIGH เลข 8 ปุ่ม Program to Device เลข 9 ปุ่ม OK เลข 10" width="760">

*ในภาพ: บรรทัด STALE_MS เลข 7 บรรทัด LOW HIGH เลข 8 ปุ่ม Program to Device เลข 9 ปุ่ม OK เลข 10*

**ควรเห็น** เกินเกณฑ์แล้วคำเตือนของเราขึ้น ให้เพื่อนมองจอ 3 วินาที ตอบว่าปกติไหม ต้องทำอะไร · **ผ่านเมื่อ** เพื่อนตอบถูก

#### กิจกรรม 3 ต่อจอรับค่า แล้วเปลี่ยนเป็นคำของหน้างาน (ต่อ 3 ถอด Eva และรับทราบ)

1. ที่บอร์ด **Eva Kit** ถอดสาย USB ให้ Eva เงียบ
2. ที่จอ **reTerminal** ดูป้ายขวาบนจนขึ้น **ขาด**
3. ที่บอร์ด **Eva Kit** เสียบสาย USB กลับ
4. ที่จอ **Eva Kit** แตะช่อง **ชื่อผู้ใช้** ใส่บัญชีใหม่ แล้วเชื่อมต่อ
5. ที่จอ **reTerminal** รอป้าย **LIVE**
6. ที่จอ **reTerminal** แตะ **รับทราบ**

<img src="../../slides/img/steps/s08/s08-st7-act4.webp" alt="สาย USB ช่อง KITPROG3 ของ Eva Kit (ถอด) เลข 1 ป้ายขาด เลข 2 สาย USB ช่อง KITPROG3 (เสียบกลับ) เลข 3 ช่องชื่อผู้ใช้บนจอ Eva เลข 4 ป้าย LIVE เลข 5 ปุ่มรับทราบ เลข 6" width="760">

*ในภาพ: สาย USB ช่อง KITPROG3 ของ Eva Kit (ถอด) เลข 1 ป้ายขาด เลข 2 สาย USB ช่อง KITPROG3 (เสียบกลับ) เลข 3 ช่องชื่อผู้ใช้บนจอ Eva เลข 4 ป้าย LIVE เลข 5 ปุ่มรับทราบ เลข 6 (ภาพจาก BENTO Emulator และภาพบอร์ดจาก KIT_PSE84_EVAL user guide (Infineon))*

**ควรเห็น** ถอดแล้วป้าย **ขาด** แตะแล้วบรรทัดล่างขึ้น **ส่งรับทราบ #n**

> **มูลค่าของจอ** เวรกลางคืนหรือช่างในโรงงาน SME รู้ใน 3 วินาทีว่าค่าบนจอยังเชื่อได้ไหม

#### กิจกรรม 3 ต่อจอรับค่า แล้วเปลี่ยนเป็นคำของหน้างาน (ต่อ 4 บอร์ดมีปัญหา: ใช้ Emulator)

1. ใน **BENTO IDE** บรรทัด 37 แก้เป็น `USE_CLASS_BROKER = False`
2. ใน **BENTO IDE** บอร์ดมีปัญหา: เหนือช่องโค้ด กด **▶ Run on Emulator**

<img src="../../slides/img/steps/s08/s08-st-ret-l37.webp" alt="บรรทัด USE_CLASS_BROKER เลข 1" width="760">

*ในภาพ: บรรทัด USE_CLASS_BROKER เลข 1*

<img src="../../slides/img/steps/s08/s08-st-run-2.webp" alt="ปุ่ม ▶ รันบน Emulator เลข 2" width="760">

*ในภาพ: ปุ่ม ▶ รันบน Emulator เลข 2*

**ควรเห็น** ป้าย **SIM** ระดับขยับเอง แตะ **รับทราบ** ขึ้น "จำลองอยู่ ไม่ได้ส่งจริง"

ทดสอบ 3 วินาทีกับเพื่อน 1 คน

<img src="../../slides/img/steps/s08/s08-p24-normal-and-stale.webp" alt="จอ reTerminal ขึ้นปกติ อักษร A (ซ้าย) ค่าล่าสุด อักษร B และข้อมูลขาด อักษร C (ขวา)" width="760">

**A** `LOW, HIGH` ระดับอยู่ในช่วงนี้ จอซ้ายขึ้น ปกติ **B** `STALE_MS` ค่าเก่ากว่านี้ถือว่าขาด **C** `judge()` เช็กข้อมูลขาดก่อนอย่างอื่น จอขวาจึงขึ้น ข้อมูลขาด

- **ควรเห็น:** บน Emulator ป้ายเป็น **SIM** และระดับขยับเอง หรือเป็น **LIVE** เมื่อต่อ broker ติดและ Eva กำลังส่ง ค่าเกินเกณฑ์แล้วคำเตือนของเราขึ้น แตะ **รับทราบ** แล้วบรรทัดล่างขึ้น "จำลองอยู่ ไม่ได้ส่งจริง" (SIM) หรือ "ส่งรับทราบ #n" (LIVE) ถ้า LIVE แล้วถอด Eva ป้ายเปลี่ยนเป็น "ขาด"

  <img src="../../slides/img/steps/s07/s07-p30-ret-plain.webp" alt="จอ reTerminal ค่าจาก eva-00 ป้าย LIVE วงโค้ง 50 เปอร์เซ็นต์ ปุ่มรับทราบ" width="380"> <img src="../../slides/img/steps/s08/s08-ret-stale-plain.webp" alt="จอ reTerminal ป้ายขาด ข้อความข้อมูลขาด ไปดูที่หน้างาน" width="380">

  *ภาพสำรอง ถ่ายจาก BENTO Emulator: LIVE (ซ้าย) และ ขาด (ขวา)*
- **ซ้อมส่งตัวอย่างเล็กลง reTerminal จริง ก่อนส่งงานของเรา (ทำบน reTerminal ของเรา):** โค้ชทำให้ดูก่อน เป็นเส้นทางเดียวกับตอนส่งงานของเราลงบอร์ด

#### ซ้อมส่งตัวอย่างเล็กลง reTerminal จริง ก่อนส่งงานของเรา

1. ใน **BENTO IDE** แถบบน กด **Welcome**
2. ใน **BENTO IDE** หน้าต่าง Welcome กดลูกศร **›** จนเห็นการ์ด reTerminal
3. ใน **BENTO IDE** กดการ์ด **BENTO RPi (reTerminal)**
4. ใน **BENTO IDE** มุมขวาบนของหน้าต่าง กด **×**
5. ใน **Chrome** กดลิงก์ [`tiny-tank`](https://ide.bentoedge.com/?example=tiny-tank)
6. ใน **BENTO IDE** หน้าต่างตัวอย่าง กด **Open in Python**

<img src="../../slides/img/steps/s08/s08-st6-tank1.webp" alt="ปุ่ม Welcome เลข 1 ลูกศร เลข 2 การ์ด reTerminal เลข 3 ปุ่มปิด เลข 4 การ์ดตัวอย่าง tiny-tank เลข 5 ปุ่ม Open in Python เลข 6" width="760">

*ในภาพ: ปุ่ม Welcome เลข 1 ลูกศร เลข 2 การ์ด reTerminal เลข 3 ปุ่มปิด เลข 4 การ์ดตัวอย่าง tiny-tank เลข 5 ปุ่ม Open in Python เลข 6*

**ควรเห็น** ตัวแก้ไขมีโค้ด `tiny-tank`

#### ซ้อมส่งตัวอย่างเล็กลง reTerminal จริง ก่อนส่งงานของเรา (ต่อ)

7. ใน **BENTO IDE** แถบเครื่องมือ กด **Program to Device** (ถ้าขอ PIN ทำหน้า "ด่าน 0" 8/9)
8. ใน **BENTO IDE** กล่อง **Upload Successful** กด **OK**
9. ที่จอ **reTerminal** ดูจอ (TERMINAL ไม่มีข้อความของตัวอย่างนี้)

<img src="../../slides/img/steps/s08/s08-st-pd-7.webp" alt="ปุ่ม Program to Device เลข 7" width="760">

*ในภาพ: ปุ่ม Program to Device เลข 7*

<img src="../../slides/img/steps/s08/s08-st-upok-8.webp" alt="กล่อง Upload Successful ปุ่ม OK เลข 8" width="760">

*ในภาพ: กล่อง Upload Successful ปุ่ม OK เลข 8*

<img src="../../slides/img/steps/s08/s08-st-tank-9.webp" alt="จอ tiny-tank บน reTerminal จริง เลข 9" width="760">

*ในภาพ: จอ tiny-tank บน reTerminal จริง เลข 9*

**ควรเห็น** วงโค้งระดับน้ำ **ปั๊ม P-1: หยุด** ปุ่ม **เปิด/ปิดปั๊ม** ป้าย **SIM**

  - **ควรเห็น:** IDE ขึ้น **Upload Successful** และโปรแกรมทำงานบนบอร์ด จอ reTerminal ขึ้นวงโค้งระดับน้ำ ข้อความ **ปั๊ม P-1: หยุด** ปุ่ม **เปิด/ปิดปั๊ม** และป้าย **SIM**


  - **บอร์ดมีปัญหา: Run on Emulator** ตัวอย่างเดิม แล้วดูจอเดียวกันบน Emulator
- **ลงบอร์ด reTerminal:** กด **Program to Device** ส่งงานของเราลงบอร์ด (ห้ามแชร์ไฟล์ที่ใส่บัญชี ลบเมื่อเลิกคลาส) **บอร์ดมีปัญหา:** ดูภาพสำรองด้านบนและจอ Emulator ในขั้น 5

  <img src="../../slides/img/steps/s08/s08-p22-stale-panel.webp" alt="จอ reTerminal ป้ายขาด ค่าล่าสุดเมื่อ 13 วินาทีก่อน รอ eva-00" width="560">

  จอ LIVE แล้วถอด Eva ต้องเปลี่ยนเป็นแบบนี้

- **ผ่านเมื่อ:** จอขึ้นคำของหน้างานเรา (บน Emulator หรือบน reTerminal ที่โค้ชสาธิต) เกินเกณฑ์แล้วคำเตือนขึ้น และเพื่อนดูจอ 3 วินาทีแล้วตอบถูกว่า "ปกติไหม ต้องทำอะไร"
- **ติดขัด:** ค่าไม่มา ให้ดูว่า `DESK` ในสองไฟล์ตรงกันไหม และสองบอร์ดใช้ชื่อผู้ใช้เดียวกัน (topic นำหน้าเป็น `bento/<ชื่อผู้ใช้>/`)

<img src="../../slides/img/steps/s08/s08-p22-stale-panel.webp" alt="จอ reTerminal ป้ายขาด ข้อมูลขาด ไปดูที่หน้างาน" width="760">

*จอ reTerminal ป้ายขาด ข้อมูลขาด ไปดูที่หน้างาน*

### กิจกรรม 4 ออกแบบจอใน HMI Studio
- **เป้า:** จอหน้างานที่ออกแบบใน HMI Studio (ไม่ใช่วางตำแหน่งด้วยมือ) และยังรับค่าจาก Eva ได้
- **ก่อนเริ่ม:** ตัวแก้ไขมี `reterminal_panel.py` ที่รันบน Emulator ได้แล้วจากกิจกรรม 3
- **ทำ:**

#### กิจกรรม 4 ขั้น 1: เก็บสำเนา เปิด Studio จอว่าง แล้ววางวิดเจ็ต 9 ชื่อ

1. ใน **BENTO IDE** คลิกในช่องโค้ด กด **Ctrl+A** (Mac ⌘A)
2. ใน **BENTO IDE** กด **Ctrl+C** (Mac ⌘C)
3. ในแอป **TextEdit** หรือ **Notepad** หน้าว่าง กด **Ctrl+V** (Mac ⌘V)

<img src="../../slides/img/steps/s08/s08-st-copyall.webp" alt="ช่องโค้ดของ reterminal_panel.py เลข 1 และกดคัดลอกที่เดิม เลข 2" width="760">

*ในภาพ: ช่องโค้ดของ reterminal_panel.py เลข 1 และกดคัดลอกที่เดิม เลข 2*

<img src="../../slides/img/steps/s08/s08-st-textpad.webp" alt="โค้ดที่วางเก็บในโปรแกรมจดข้อความ เลข 3" width="760">

*ในภาพ: โค้ดที่วางเก็บในโปรแกรมจดข้อความ เลข 3*

**ควรเห็น** สำเนาจบที่ `time.sleep_ms(50)` สำเนานี้ใช้ในขั้น 3

#### กิจกรรม 4 ขั้น 1: เก็บสำเนา เปิด Studio จอว่าง แล้ววางวิดเจ็ต 9 ชื่อ (ต่อ 1)

1. ใน **BENTO IDE** แถบเครื่องมือ กด **BENTO HMI Studio** (บอร์ด reTerminal)
2. ใน **HMI Studio** กล่อง **เริ่มจากแม่แบบ** กดการ์ด **เริ่มจากจอว่าง**

<img src="../../slides/img/steps/s08/s08-st-studio-1.webp" alt="ปุ่ม BENTO HMI Studio เลข 1" width="760">

*ในภาพ: ปุ่ม BENTO HMI Studio เลข 1*

<img src="../../slides/img/steps/s08/s08-st-blank-2.webp" alt="การ์ดเริ่มจากจอว่าง เลข 2" width="760">

*ในภาพ: การ์ดเริ่มจากจอว่าง เลข 2*

**ควรเห็น** จอว่าง แถบบนขึ้น **BENTO RPi (reTerminal)**

#### กิจกรรม 4 ขั้น 1: เก็บสำเนา เปิด Studio จอว่าง แล้ววางวิดเจ็ต 9 ชื่อ (ต่อ 2)

1. ใน **HMI Studio** แถบซ้าย กด **วิดเจ็ต**
2. ใน **HMI Studio** รายการวิดเจ็ต กดชนิดตามตาราง
3. ใน **HMI Studio** แท็บ **ออกแบบ** ช่อง **ชื่อตัวแปร** พิมพ์ชื่อ

<img src="../../slides/img/steps/s08/s08-st-palette.webp" alt="ปุ่มวิดเจ็ต เลข 1 รายการวิดเจ็ต เลข 2" width="760">

*ในภาพ: ปุ่มวิดเจ็ต เลข 1 รายการวิดเจ็ต เลข 2*

<img src="../../slides/img/steps/s08/s08-st-name-3.webp" alt="ช่องชื่อตัวแปร เลข 3" width="760">

*ในภาพ: ช่องชื่อตัวแปร เลข 3*

**ควรเห็น** ทำขั้น 2–3 ซ้ำจนครบ 9 ชื่อ: `tag gauge pct state lamp word btn seen note`

#### กิจกรรม 4 ขั้น 1: เก็บสำเนา เปิด Studio จอว่าง แล้ววางวิดเจ็ต 9 ชื่อ (ต่อ 3 ขนาดไฟ lamp)

4. ใน **HMI Studio** เลือก `lamp` อยู่ ช่อง **กว้าง** พิมพ์ `40`
5. ใน **HMI Studio** ช่อง **สูง** พิมพ์ `40`

<img src="../../slides/img/steps/s08/s08-st-wh-45.webp" alt="ช่องกว้าง เลข 4 ช่องสูง เลข 5 (ภาพเลือกปุ่มอยู่ ช่องอยู่ตำแหน่งเดียวกัน)" width="760">

*ในภาพ: ช่องกว้าง เลข 4 ช่องสูง เลข 5 (ภาพเลือกปุ่มอยู่ ช่องอยู่ตำแหน่งเดียวกัน)*

ในภาพเป็นปุ่ม `btn` ที่เลือกอยู่ (160×56) เมื่อเลือก `lamp` ช่องกว้างและสูงอยู่ตำแหน่งเดียวกัน

**ควรเห็น** ไฟ `lamp` เป็นสี่เหลี่ยมเล็กขนาด 40×40

#### กิจกรรม 4 ขั้น 2: ตั้งเหตุการณ์ 4 อย่าง แล้วส่งโค้ดลงตัวแก้ไข

1. ใน **HMI Studio** บนจอกลาง คลิกปุ่ม `btn`
2. ใน **HMI Studio** แผงขวา กดแท็บ **เหตุการณ์**
3. ใน **HMI Studio** กด **+ เมื่อแตะ**
4. ใน **HMI Studio** กด **+ เรียกฟังก์ชันของฉัน**

<img src="../../slides/img/steps/s08/s08-st-ev-1.webp" alt="ตำแหน่งที่กดหรือพิมพ์ เลข 1 เลข 2 เลข 3 เลข 4" width="760">

*ในภาพ: ตำแหน่งที่กดหรือพิมพ์ เลข 1 เลข 2 เลข 3 เลข 4*

**ควรเห็น** แถว `btn` มี **เรียกฟังก์ชันของฉัน**

#### กิจกรรม 4 ขั้น 2: ตั้งเหตุการณ์ 4 อย่าง แล้วส่งโค้ดลงตัวแก้ไข (ต่อ 1)

5. ใน **HMI Studio** ช่อง `my_func` พิมพ์ `on_tap`
6. ใน **HMI Studio** คลิกที่ว่างบนจอดำ ทางซ้ายของปุ่ม (ไม่โดนปุ่ม `btn`)
7. ใน **HMI Studio** กดปุ่ม **Esc** (แผงขวาเป็นของหน้าจอ)
8. ใน **HMI Studio** กด **+ เมื่อ เริ่ม**

<img src="../../slides/img/steps/s08/s08-st-ev-2.webp" alt="ช่อง my_func เลข 5 ที่ว่างบนจอดำ ทางซ้ายของปุ่ม เลข 6 จอที่ถูกเลือกแล้ว เลข 7 ปุ่ม + เมื่อ เริ่ม เลข 8" width="760">

*ในภาพ: ช่อง my_func เลข 5 ที่ว่างบนจอดำ ทางซ้ายของปุ่ม เลข 6 จอที่ถูกเลือกแล้ว เลข 7 ปุ่ม + เมื่อ เริ่ม เลข 8*

**ควรเห็น** หน้าจอมีแถว **เมื่อ เริ่ม**

#### กิจกรรม 4 ขั้น 2: ตั้งเหตุการณ์ 4 อย่าง แล้วส่งโค้ดลงตัวแก้ไข (ต่อ 2)

9. ใน **HMI Studio** กด **+ เรียกฟังก์ชันของฉัน**
10. ใน **HMI Studio** ช่อง `my_func` พิมพ์ `on_start`
11. ใน **HMI Studio** ล่างแผง กด **+ เมื่อ ทุก 1 วินาที**
12. ใน **HMI Studio** ช่องวินาที แก้ `1` เป็น `0.1`

<img src="../../slides/img/steps/s08/s08-st-ev-3.webp" alt="ตำแหน่งที่กดหรือพิมพ์ เลข 9 เลข 10 เลข 11 เลข 12" width="760">

*ในภาพ: ตำแหน่งที่กดหรือพิมพ์ เลข 9 เลข 10 เลข 11 เลข 12*

**ควรเห็น** `on_start` ครบ และมีแถว **ทุก 0.1 วินาที**

#### กิจกรรม 4 ขั้น 2: ตั้งเหตุการณ์ 4 อย่าง แล้วส่งโค้ดลงตัวแก้ไข (ต่อ 3)

13. ใน **HMI Studio** กด **+ เรียกฟังก์ชันของฉัน**
14. ใน **HMI Studio** ช่อง `my_func` พิมพ์ `on_listen`
15. ใน **HMI Studio** ล่างแผง กด **+ เมื่อ ทุก 1 วินาที**
16. ใน **HMI Studio** กด **+ เรียกฟังก์ชันของฉัน** (คงเลข 1)

<img src="../../slides/img/steps/s08/s08-st-ev-4.webp" alt="ตำแหน่งที่กดหรือพิมพ์ เลข 13 เลข 14 เลข 15 เลข 16" width="760">

*ในภาพ: ตำแหน่งที่กดหรือพิมพ์ เลข 13 เลข 14 เลข 15 เลข 16*

**ควรเห็น** `on_listen` ครบ และมีแถว **ทุก 1 วินาที**

#### กิจกรรม 4 ขั้น 2: ตั้งเหตุการณ์ 4 อย่าง แล้วส่งโค้ดลงตัวแก้ไข (ต่อ 4)

17. ใน **HMI Studio** ช่อง `my_func` พิมพ์ `on_tick`
18. ใน **HMI Studio** แถบบน กด **Emulator**
19. ใน **HMI Studio** กล่อง **ตัวแก้ไขมีโค้ดอยู่แล้ว** กด **แทนที่ทั้งโปรแกรม**
20. ใน **HMI Studio** มุมขวาบนของ Studio กด **✕**

<img src="../../slides/img/steps/s08/s08-st-ev-5.webp" alt="ตำแหน่งที่กดหรือพิมพ์ เลข 17 เลข 18 เลข 19 เลข 20" width="760">

*ในภาพ: ตำแหน่งที่กดหรือพิมพ์ เลข 17 เลข 18 เลข 19 เลข 20*

**ควรเห็น** ตัวแก้ไขมีบรรทัด `# >>> HMI Studio: screen start`

#### กิจกรรม 4 ขั้น 3: วางส่วนของเรา แล้วรันจอจาก Studio

1. ใน **BENTO IDE** คลิกต้นบรรทัด 1
2. ใน **BENTO IDE** กดปุ่ม **Enter** 3 ครั้ง
3. ใน **BENTO IDE** คลิกต้นบรรทัด 1 กด **Ctrl+V** (Mac ⌘V) วาง **ก้อน A** ที่คัดลอกตามกล่องล่าง
4. ใน **BENTO IDE** คลิกบรรทัดว่างเหนือ `# >>> HMI Studio: screen start` กด **Ctrl+V** (Mac ⌘V) วาง **ก้อน B**

<img src="../../slides/img/steps/s08/s08-st-paste.webp" alt="บรรทัด screen start ก่อนวาง เลข 1 เลข 2 เลข 3 เลข 4" width="760">

*ในภาพ: บรรทัด screen start ก่อนวาง เลข 1 เลข 2 เลข 3 เลข 4*

**ควรเห็น** บรรทัด 1 คือ `import time, json, ui` และบรรทัดเหนือ `# >>> HMI Studio: screen start` คือท้าย `draw()`

> **คัดลอกก้อนจากสำเนาของขั้น 1** (TextEdit หรือ Notepad) คลิกหน้าบรรทัดแรก เลื่อนลงถึงบรรทัดสุดท้าย กด Shift ค้างแล้วคลิกท้ายบรรทัดนั้น กด **Ctrl+C** (Mac ⌘C)
> - **ก้อน A** (ก่อนขั้น 3) ราวบรรทัด 16–138: `import time, json, ui` ถึง `BROKER = ""` (บรรทัดก่อน `ui.screen()`)
> - **ก้อน B** (ก่อนขั้น 4) ราวบรรทัด 158–265: `V = {"level": 50` ถึงท้าย `draw()` คือ `tag.color(ALARM)` (บรรทัดก่อน `link()` ที่ชิดซ้าย)
>
> ยึดข้อความต้น–ท้าย ไม่ยึดเลขบรรทัด เพราะไฟล์ที่แก้ในกิจกรรม 3 เลขบรรทัดเลื่อนได้

<img src="../../slides/img/steps/s08/s08-tx-blockA.webp" alt="ก้อน A บรรทัดแรก เลข 1 บรรทัดสุดท้าย เลข 2" width="600">

*ในภาพ: ก้อน A เลข 1 คลิกหน้าบรรทัดแรก เลข 2 Shift+คลิกท้ายบรรทัดสุดท้าย*

<img src="../../slides/img/steps/s08/s08-tx-blockB.webp" alt="ก้อน B บรรทัดแรก เลข 1 บรรทัดสุดท้าย เลข 2" width="600">

*ในภาพ: ก้อน B เลข 1 คลิกหน้าบรรทัดแรก เลข 2 Shift+คลิกท้ายบรรทัดสุดท้าย*

#### กิจกรรม 4 ขั้น 3: วางส่วนของเรา แล้วรันจอจาก Studio (ต่อ 1 เติม on_start on_listen)

5. ใน **BENTO IDE** ใต้ `def on_start(e):` ลากเลือกบรรทัด `pass  # เขียนโค้ดของคุณในฟังก์ชันนี้` แล้วพิมพ์ทับด้วยบรรทัดใต้ `def` ในกล่อง **ขั้น 5**

   **ขั้น 5** ฟังก์ชันหลังพิมพ์ (บรรทัด `def` มีอยู่แล้ว)

   ```python
   def on_start(e):
       link()
   ```

6. ใน **BENTO IDE** ใต้ `def on_listen(e):` ลากเลือกบรรทัด `pass  # เขียนโค้ดของคุณในฟังก์ชันนี้` แล้วพิมพ์ทับด้วยบรรทัดใต้ `def` ในกล่อง **ขั้น 6**

   **ขั้น 6** ฟังก์ชันหลังพิมพ์

   ```python
   def on_listen(e):
       listen()
       if f1_tapped():
           acknowledge()
   ```

<img src="../../slides/img/steps/s08/s08-st-stubs.webp" alt="ฟังก์ชัน on_start เลข 5 on_listen เลข 6 on_tick เลข 7 on_tap เลข 8 ใต้ screen end" width="760">

*ในภาพ: ฟังก์ชัน on_start เลข 5 on_listen เลข 6 on_tick เลข 7 on_tap เลข 8 ใต้ screen end*

**ควรเห็น** `on_start` และ `on_listen` ไม่เหลือ `pass` บรรทัดใต้ `def` ย่อหน้าเข้า 4 ช่อง

#### กิจกรรม 4 ขั้น 3: วางส่วนของเรา แล้วรันจอจาก Studio (ต่อ 2 เติม on_tick on_tap)

7. ใน **BENTO IDE** ใต้ `def on_tick(e):` ลากเลือกบรรทัด `pass  # เขียนโค้ดของคุณในฟังก์ชันนี้` แล้วพิมพ์ทับด้วยบรรทัดใต้ `def` ในกล่อง **ขั้น 7**

   **ขั้น 7** ฟังก์ชันหลังพิมพ์

   ```python
   def on_tick(e):          # ทุก 1 วินาที
       check_link()
       if mqtt and BROKER and not L["link"]:
           L["retry"] = L.get("retry", 0) + 1
           # ต่อใหม่ทุก 10 วินาที แทนบรรทัด 273–276 ของไฟล์คาบ 7
           if L["retry"] >= RETRY_MS // 1000:
               L["retry"] = 0
               link()
       if not L["live"]:
           simulate()
       draw()
   ```

8. ใน **BENTO IDE** ใต้ `def on_tap(e):` ลากเลือกบรรทัด `pass  # เขียนโค้ดของคุณในฟังก์ชันนี้` แล้วพิมพ์ทับด้วยบรรทัดใต้ `def` ในกล่อง **ขั้น 8**

   **ขั้น 8** ฟังก์ชันหลังพิมพ์

   ```python
   def on_tap(e):
       acknowledge()
   ```

<img src="../../slides/img/steps/s08/s08-st-stubs.webp" alt="ฟังก์ชัน on_start เลข 5 on_listen เลข 6 on_tick เลข 7 on_tap เลข 8 ใต้ screen end" width="760">

*ในภาพ: ฟังก์ชัน on_start เลข 5 on_listen เลข 6 on_tick เลข 7 on_tap เลข 8 ใต้ screen end*

**ควรเห็น** ฟังก์ชันละชุดเดียวครบ 4 ไม่เหลือ `pass`

#### กิจกรรม 4 ขั้น 3: วางส่วนของเรา แล้วรันจอจาก Studio (ต่อ 3 ส่ง และเก็บงาน)

1. ใน **BENTO IDE** แถบเครื่องมือ กด **Program to Device**
2. ใน **BENTO IDE** กล่อง **Upload Successful** กด **OK**

<img src="../../slides/img/steps/s08/s08-st-pd-1.webp" alt="ปุ่ม Program to Device เลข 1" width="760">

*ในภาพ: ปุ่ม Program to Device เลข 1*

<img src="../../slides/img/steps/s08/s08-st-upok-2.webp" alt="กล่อง Upload Successful ปุ่ม OK เลข 2" width="760">

*ในภาพ: กล่อง Upload Successful ปุ่ม OK เลข 2*

**ควรเห็น** จอรับค่า (SIM หรือ LIVE) แตะ **รับทราบ** แล้วบรรทัดล่างเปลี่ยน (บอร์ดมีปัญหา: ทำหน้า "กิจกรรม 3" ต่อ 4 ขั้น 2)

#### กิจกรรม 4 ขั้น 3: วางส่วนของเรา แล้วรันจอจาก Studio (ต่อ 4 เก็บ .zip)

1. ใน **BENTO IDE** แถบเครื่องมือ กด **HMI**
2. ใน **HMI Studio** แถบบน กด **บันทึก**
3. ใน **Chrome** หน้าต่างบันทึก พิมพ์ `s08_ret-<โต๊ะ>.zip`
4. ใน **Chrome** หน้าต่างเดียวกัน กด **Save**

<img src="../../slides/img/steps/s08/s08-st6-a43b.webp" alt="ปุ่ม HMI เลข 1 ปุ่มบันทึก เลข 2 ช่องชื่อไฟล์ (ภาพใช้ชื่อของคาบ 6) เลข 3 ปุ่ม Save เลข 4" width="760">

*ในภาพ: ปุ่ม HMI เลข 1 ปุ่มบันทึก เลข 2 ช่องชื่อไฟล์ (ภาพใช้ชื่อของคาบ 6) เลข 3 ปุ่ม Save เลข 4*

ในภาพเป็นชื่อไฟล์ของคาบ 6 คาบนี้พิมพ์ `s08_ret-<โต๊ะ>.zip`

**ควรเห็น** มีไฟล์ .zip ในเครื่อง · **ผ่านเมื่อ** จอจาก Studio รับค่า แตะรับทราบได้ และมีไฟล์ .zip

> **จอไม่ขยับ:** ชื่อวิดเจ็ตไม่ตรง หรือวางส่วนของเรา **ใน** เครื่องหมายของ Studio ให้ย้ายขึ้นเหนือ `screen start` เวลาไม่พอ สาธิตด้วยไฟล์ของกิจกรรม 3 (เกณฑ์ "จอ" ไม่เต็ม)

ถ้าเลือกวิดเจ็ตต่างชนิดจากไฟล์คาบ 7 (เช่น ใช้ `ui.Led` แทนแผ่นสี) แก้บรรทัดใน `draw()` ให้ตรงชนิด เช่น `lamp.value(1)` แทน `lamp.color(...)`

- **ควรเห็น:** จอ Emulator เป็นจอที่ออกแบบใน Studio ป้าย SIM หรือ LIVE แตะ **รับทราบ** แล้วบรรทัดล่างเปลี่ยน
- **ลงบอร์ด reTerminal:** กด **Program to Device** ส่งงานของเราลงบอร์ด **บอร์ดมีปัญหา:** ใช้จอ Emulator ในขั้น 11
- **ผ่านเมื่อ:** จอมาจาก Studio มีบรรทัด `# >>> HMI Studio: screen start` ในโค้ด รับค่า (SIM หรือ LIVE จาก Eva) แตะปุ่มแล้วขึ้นบรรทัดรับทราบ และมีไฟล์ .zip
- **ติดขัด:** จอไม่ขยับ ดูว่าชื่อวิดเจ็ตใน Studio ตรงกับชื่อที่ฟังก์ชันของเราใช้

### งานรวม (ระดับ 5): สาธิต IoT App ตัวแรกของฉัน 3 นาที
- **เป้า:** สาธิตระบบให้โค้ชดู และอธิบายได้ทุกชิ้นที่ส่ง
- **ทำ (ลำดับสาธิต 3 นาที):**

  | เวลา | ทำอะไร |
  |---|---|
  | 0:00–0:30 | ปัญหาและคนหน้างาน: ใคร ติดอะไร (คำพูดจริงจากการสัมภาษณ์ 1 ประโยค ไม่บอกชื่อ) |
  | 0:30–1:30 | สาธิตสด: ทำอะไรกับ Eva แล้วจอ reTerminal เปลี่ยน ทำให้ข้ามเกณฑ์แล้วจอเตือน ถอด Eva แล้วจอขึ้น "ข้อมูลขาด" แตะรับทราบแล้ว Eva ได้รับ |
  | 1:30–2:30 | โค้ดของฉัน: ชี้ **3 จุดที่เขียนหรือแก้เอง** (อย่างน้อย 1 จุดฝั่ง Eva และ 1 จุดฝั่ง reTerminal) และบอกว่าทำไม |
  | 2:30–3:00 | จะต่อยอดเป็น MVP อย่างไรในคาบ 9–15 (Scene และ Mobile App) |

  <img src="../../slides/img/steps/s08/s08-p31-demo-panels.webp" alt="จอ Eva (ซ้าย) และจอ reTerminal หลังแตะรับทราบ (ขวา)" width="760">

  แล้ว **แก้สด 1 จุด** ที่โค้ชขอ ภายใน 2 นาที เช่น เปลี่ยนเกณฑ์เตือน เปลี่ยนคำบนจอ เปลี่ยน `SEND_MS` แล้วบอกผลต่อ broker หรือเปลี่ยน `STALE_MS`
- **ก่อนถึงคิว:** โชว์เพื่อน 1 คน 60 วินาที และตรวจจอตามหน้า "มาตรฐาน Smart HMI 13 ข้อ" ในสไลด์คาบ 6 (ไม่ต้องทำใหม่ทั้ง 13 ข้อ ดูเฉพาะข้อที่จอเราเปลี่ยน)
- **ถ้า reTerminal ไม่พร้อม:** สาธิตฝั่งจอบน Emulator (ป้าย SIM ค่าจำลองเดินเอง) แล้วเล่าสี่ขั้นด้วยภาพสำรองในกิจกรรม 3 โค้ชบอกวิธีให้คะแนนข้อ 1 หน้าห้อง
- **ผ่านเมื่อ:** ทำครบสายต่อหน้าโค้ช ชี้ 3 จุดที่แก้เองได้ แก้สดสำเร็จภายใน 2 นาที และได้คะแนนตามเกณฑ์ด้านล่างอย่างน้อย 12 / 20
- **ติดขัด:** ระบบล่มตอนสาธิต บอกโค้ชว่าล่มตรงไหน ดูจากป้าย SIM/LIVE/ขาด แล้วสาธิตใหม่ได้ 1 ครั้งท้ายรอบ

#### เกณฑ์งานรวมใหญ่ (20 คะแนน)

| เกณฑ์ | 0 | 2 | 4 |
|---|---|---|---|
| **1. ทำงานครบสาย** | ไม่ต่อ หรือค่าจำลอง | LIVE แต่ขาดบางส่วน (ไม่มีคำรับทราบ หรือไม่บอกข้อมูลขาด) | Eva ส่งถึง reTerminal แบบ LIVE เตือนเมื่อข้ามเกณฑ์ บอกข้อมูลขาด และรับทราบกลับถึง Eva |
| **2. ตอบโจทย์คนหน้างาน** | ไม่เชื่อมกับโจทย์ DT | เชื่อมแต่จอยังใช้คำของตัวอย่าง | จอใช้คำของหน้างาน ผ่านทดสอบ 3 วินาที ค่าที่ Eva ส่งตอบคำถามของคนหน้าจอ |
| **3. จอจาก Studio + ซื่อสัตย์ + ปลอดภัย** | ไม่มีป้ายสถานะ หรือมีรหัสผ่านในโค้ด | มีป้าย SIM/LIVE แต่จอไม่ได้มาจาก Studio | จอจาก Studio มีป้าย SIM/LIVE/ขาด ครบ client id ไม่ซ้ำ ไม่มีรหัสในโค้ด ข้อความ < 255 ไบต์ |
| **4. อธิบายโค้ดได้** | อธิบายบรรทัดที่ส่งไม่ได้ | ชี้จุดที่แก้ได้ แต่ตอบคำถามสุ่มไม่ได้ | ชี้ 3 จุดที่แก้เองพร้อมเหตุผล และตอบคำถามสุ่ม 1 ข้อเรื่องบรรทัดใดก็ได้ในไฟล์ |
| **5. แก้สดได้** | แก้ไม่ได้ | แก้ได้แต่เกิน 2 นาที หรือต้องมีคนช่วย | แก้เองสำเร็จภายใน 2 นาที และบอกผลที่คาดไว้ก่อนส่งลงบอร์ด |

<img src="../../slides/img/steps/s08/s08-p33-three-points.webp" alt="จอ Eva (ซ้าย) ช่องระดับ อักษร A และจอ reTerminal (ขวา) คำตัดสิน อักษร B ปุ่มรับทราบ อักษร C" width="760">

**A** `read_field()` ค่าที่ Eva อ่านขึ้นช่องระดับและส่งออก **B** `judge()` ตัดสินคำบนจอ reTerminal **C** `acknowledge()` ปุ่มรับทราบส่งคำตอบถึง Eva

> ทุกบรรทัดที่ส่งต้องอธิบายได้ ถ้าอธิบายบรรทัดที่ส่งไม่ได้ เกณฑ์ข้อ 4 ได้ 0
> เกณฑ์ข้อ 4 และ 5 รวมกัน 8 คะแนน มากกว่าข้อ 1 ที่ดูแค่ว่าระบบทำงาน

### ผสมจริง + จำลอง ขั้น A และ B: Eva จริง ที่เหลือใน Scene ยังจำลอง
- **เป้า:** งานรวมใหญ่ใช้บอร์ดจริงแค่สองตัว ส่วนที่เหลือของระบบยังเป็นของจำลอง
- **ทำ:** ตอนทำงานรวม เขียนลงใบงาน 2 บรรทัด: ค่าที่ Eva ส่งเป็น **จริง** ส่วนค่าอื่นของระบบเป็น **จำลอง** ดูที่คอลัมน์ **ที่มา**
- **ผ่านเมื่อ:** บอกได้ว่าระบบของตัวเองมีกี่ค่าที่จริงและกี่ค่าที่จำลอง
- **อ่านต่อ:** [ผสมจริง + จำลอง](../../tracks/HYBRID_th.md)

### ใช้โบรกเกอร์ห้องเรียน broker.bentoedge.com
- **เป้า:** งานรวมของเราส่งข้อมูลผ่านโบรกเกอร์ห้องเรียน ที่แต่ละคนมีพื้นที่ topic ของตัวเอง

**ทำ:** บัญชี รหัสผ่าน และกติกา topic ใช้ตามหน้า "ใช้โบรกเกอร์ห้องเรียน broker.bentoedge.com" ในสไลด์คาบ 5 คาบนี้จำแค่ 3 ข้อ

1. ในคู่ไฟล์คาบ 7 ตั้ง `USE_CLASS_BROKER = True` บน Eva พิมพ์ชื่อผู้ใช้ `<ชื่อผู้ใช้>` กับรหัสผ่านบนจอ (ไม่เก็บลงไฟล์) ส่วน reTerminal จริงใส่ `CLASS_USER` กับ `CLASS_PASSWORD` ในไฟล์ตามหน้า "ด่าน 0" 7/9 ทั้งสองบอร์ดใช้บัญชีเดียวกัน
2. topic ขึ้นต้น `bento/<ชื่อผู้ใช้>/` ส่งแต่ค่าทดสอบ ห้ามข้อมูลส่วนตัวของใคร
3. Eva Kit ใช้ TLS พอร์ต `8886` (เฟิร์มแวร์ Eva Kit 1.13.4 ขึ้นไป เก่ากว่านั้นใช้ทางสำรองพอร์ต `1884`) ส่วน reTerminal ใช้พอร์ต `1884` ไม่เข้ารหัส จึงใช้เฉพาะรหัสห้องเรียนนี้ ห้ามใช้รหัสเดียวกับที่อื่น

- **ผ่านเมื่อ:** บอกได้ว่าข้อมูลของงานตัวเองอยู่บน broker ไหน topic อะไร และใครอ่านได้บ้าง
- **อ่านต่อ:** [ค่าที่ต้องใช้ topic และเมื่อต่อไม่ได้](../../tracks/CLASS_BROKER_th.md)

### สนามของฉัน: ทำให้ IoT App ผ่านภารกิจของหน้างาน
- **เป้า:** ให้ Scene ตรวจ IoT App ตัวแรกด้วยภารกิจของหน้างานกลุ่ม 1 ข้อ เช่น `first_fill` (ตัวอย่าง [`tiny-tank`](https://ide.bentoedge.com/?example=tiny-tank)) หรือ `auto_fill` (ตัวอย่าง [`hmi-farm-scene-mid`](https://ide.bentoedge.com/?example=hmi-farm-scene-mid) อ่านและรันใน Emulator เท่านั้น ไม่มีขา Eva ผ่านเมื่อรันจาก Explorer ที่ความเร็ว x10)
- **ทำ:** ทำครบ 4 ขั้นกับ IoT App ของตัวเอง บน BENTO Emulator ที่ต่อ Scene ของกลุ่ม วิธีทำทีละขั้นและตารางกลุ่มอยู่ในหน้า [สนามของฉัน](../../tracks/MY_SCENE_th.md)
- **ภารกิจตัดสินบน Emulator · บอร์ดจริงใช้โหมด 1 ไม่ได้ ต้องใช้ Scene ที่แชร์แล้วและจับคู่บอร์ด (โหมด 2)**
- **ต่อ Emulator เข้ากับ Scene ก่อน** (โหมด 1: Scene กับ IDE อยู่โน้ตบุ๊กเครื่องเดียวกัน):

#### สนามของฉัน: ต่อ Emulator เข้ากับ Scene ของกลุ่ม

1. ใน **BENTO Scene** แถบบน เปิดสวิตช์ **แผงช่าง**

<img src="../../slides/img/steps/s08/s08-st-tech-1.webp" alt="สวิตช์แผงช่างบนแถบบนของ Scene เลข 1" width="760">

*ในภาพ: สวิตช์แผงช่างบนแถบบนของ Scene เลข 1*

**ควรเห็น** แผง **ต่อบอร์ด** ขึ้นด้านซ้าย

#### สนามของฉัน: ต่อ Emulator เข้ากับ Scene ของกลุ่ม (ต่อ 1)

1. ใน **BENTO Scene** และ **BENTO IDE** เปิดระบบนี้ใน Scene ก่อน · ถ้าจับคู่ครั้งล่าสุดไม่ใช่ระบบนี้: ถ้า Scene แชร์ให้บอร์ดอยู่แล้ว ไม่ต้องเปลี่ยนการเชื่อมต่อ จับคู่ได้เลย ถ้ายังไม่แชร์ ให้ตั้งเป็น **เครื่องนี้เท่านั้น** ก่อน › กด **จับคู่ BENTO IDE** › ปล่อย `SCENE_IP` ว่าง (ขั้นเต็มอยู่ในคาบ 1 กิจกรรม 1 · Scene ต้องเปิดระบบตรงกับตัวอย่าง)
2. สลับไปหน้าต่าง **BENTO IDE** ที่เปิดตัวอย่างของกลุ่ม
3. ใน **BENTO IDE** ดูบรรทัด 1 ยังเป็น `SCENE_IP = ""` ไม่ต้องแก้
4. ใน **BENTO IDE** ไม่ต้องวาง 5 บรรทัดจาก Scene (5 บรรทัดใช้กับบอร์ดจริง)

<img src="../../slides/img/course/s01-pair-ide.webp" alt="การ์ดเชื่อมต่อ BENTO Scene ใน IDE หลังจับคู่แล้ว เลข 1 ปุ่มตรวจการเชื่อมต่อ เลข 2 ชื่อ Scene ที่จับคู่และ PREFIX เลข 3 ปุ่มเปิดใน Scene" width="420">

*ในภาพ: การ์ด เชื่อมต่อ BENTO Scene ใน IDE หลังจับคู่แล้ว*

**ควรเห็น** การ์ด **เชื่อมต่อ BENTO Scene** ขึ้น **จับคู่กับ … แล้ว** และบรรทัด 1 ยังเป็น `SCENE_IP = ""`

#### สนามของฉัน: ต่อ Emulator เข้ากับ Scene ของกลุ่ม (ต่อ 2)

5. ใน **BENTO IDE** เหนือช่องโค้ด กด **▶ Run on Emulator** <!-- emu-ok: ภารกิจสนามของฉันรันบน Emulator ที่ต่อ Scene บนเครื่องเดียวกัน (โหมด 1) -->
6. ใน **Chrome** ถ้าถาม "Access other apps and services on this device" กด **Allow**
7. สลับไป **BENTO Scene** แผง **ต่อบอร์ด** ดูหัวข้อ **บอร์ด**

<img src="../../slides/img/steps/s08/s08-st7-conn2.webp" alt="ปุ่ม ▶ รันบน Emulator เลข 5 ปุ่ม Allow เลข 6 รายชื่อบอร์ดใน Scene เลข 7" width="760">

*ในภาพ: ปุ่ม ▶ รันบน Emulator เลข 5 ปุ่ม Allow เลข 6 รายชื่อบอร์ดใน Scene เลข 7*

**ควรเห็น** ชื่อบอร์ดจาก Emulator ขึ้นใน Scene

#### สนามของฉัน: ให้ภารกิจตัดสิน

1. ใน **BENTO IDE** แผง **OUTLINE** ด้านขวา คลิก `on_first_fill()`
2. ใน **BENTO Scene** แผงล่าง กดแท็บ **ภารกิจ**
3. ใน **BENTO Scene** ที่ภารกิจของเรา กด **เริ่ม**

<img src="../../slides/img/steps/s08/s08-st-outline-1.webp" alt="แผง OUTLINE ใน IDE แถว on_first_fill เลข 1" width="760">

*ในภาพ: แผง OUTLINE ใน IDE แถว on_first_fill เลข 1*

<img src="../../slides/img/steps/s08/s08-st-mission-23.webp" alt="แท็บภารกิจ เลข 2 ปุ่มเริ่ม เลข 3" width="760">

*ในภาพ: แท็บภารกิจ เลข 2 ปุ่มเริ่ม เลข 3*

**ควรเห็น** ผลตัดสิน (ผ่าน ไม่ผ่าน ยังตัดสินไม่ได้) พร้อมข้อที่ตรวจ ผลของภารกิจที่ยังไม่เคยเห็น โค้ชเฉลยบนจอ · **ผ่านเมื่อ** เก็บภาพแท็บภารกิจ บอกเหตุผลได้ 1 บรรทัด และมี `on_<id ของภารกิจ>()` ที่เป็นของฉัน

  <img src="../../slides/img/steps/s08/s08-p35a-mission-header.webp" alt="แท็บภารกิจของ Scene ภารกิจของ tiny-tank และปุ่มเริ่ม" width="700">

  <img src="../../slides/img/steps/s08/s08-p35b-mission-verdict.webp" alt="การ์ดภารกิจใน Scene อักษร A แถวผลตัดสิน อักษร B (ตัวอย่าง tiny-tank)" width="700">

  **A** การ์ดภารกิจ `first_fill` คือสิ่งที่ Scene จะตรวจ **B** แถวผลบอกว่าโค้ด `on_<id>()` ของเราทำได้ไหม เช่น ไม่ผ่าน พร้อมข้อที่ไม่เกิด

  <img src="../../slides/img/steps/s08/s08-p41-myscene-result.webp" alt="ผลภารกิจ ผ่าน ครบทุกข้อ พร้อมข้อที่ตรวจ" width="700">

  *หน้าตาของผลที่ต้องส่ง (ภาพจาก BENTO Scene ส่วนเครื่องจักรโรงงาน)*

- **ควรเห็น:** แท็บภารกิจของ Scene ขึ้นผลตัดสิน (ผ่าน ไม่ผ่าน หรือยังตัดสินไม่ได้) พร้อมข้อที่ตรวจ ผลของภารกิจที่ยังไม่เคยเห็นในห้อง โค้ชเฉลยบนจอ
- **ผ่านเมื่อ:** เก็บภาพแท็บภารกิจ อ่านผลตัดสินแล้วบอกเหตุผลได้ 1 บรรทัด และมีโค้ดฟังก์ชัน `on_<id ของภารกิจ>()` ที่เป็นของฉัน
- **ติดขัด:** Emulator ยังขึ้น SIM แปลว่ายังไม่ได้ต่อ Scene ของกลุ่ม (ทำ 3 ขั้นด้านบนใหม่) หรือยังไม่ได้กด Allow ใน Chrome

<img src="../../slides/img/steps/s08/s08-p35b-mission-verdict.webp" alt="การ์ดภารกิจใน Scene อักษร A แถวผลตัดสิน อักษร B" width="760">

*A การ์ดภารกิจ B แถวผลตัดสินใน Scene*

### ความสามารถเพิ่มเติม (ไม่บังคับ)
- **เพิ่มเติม A ผล Edge AI ขึ้นจอหน้างาน:** Eva ส่งชื่อคลาสและ % จากโมเดลของคาบ 4 (แบบ `poll_ai()` ใน [`hmi-ai-machine-vibration`](https://ide.bentoedge.com/?example=hmi-ai-machine-vibration) หรือ [`hmi-ai-cough-monitor`](https://ide.bentoedge.com/?example=hmi-ai-cough-monitor) สองตัวอย่างนี้ใช้ได้เฉพาะ Eva Kit) จอหน้างานแสดงคลาสและเตือนเมื่อความมั่นใจต่ำว่า "ไม่แน่ใจ"
  **ผ่านเมื่อ:** จอหน้างานเปลี่ยนตามผล AI จริงบน Eva และมีสถานะ "ไม่แน่ใจ"
- **เพิ่มเติม B PLC บนจอเดียวกัน:** เพิ่มค่าจาก PLC จำลองแบบ [`modbus-tank-pump`](https://ide.bentoedge.com/?example=modbus-tank-pump) 1 ค่าลงจอเดียวกับค่าจาก Eva (ไม่มีขา Eva: Modbus อ่านบนจอ reTerminal เท่านั้น ดูใน Emulator โปรไฟล์ reTerminal โค้ชสาธิตบนบอร์ด)
  **ผ่านเมื่อ:** จอเดียวแสดงทั้งค่าจาก MQTT และจาก Modbus พร้อมป้ายบอกว่าค่าไหนมาจากไหน

<img src="../../slides/img/ex/hmi-ai-machine-vibration.webp" alt="จอสุขภาพเครื่องจักรจาก AI (เพิ่มเติม A)" width="400"> <img src="../../slides/img/ex/modbus-tank-pump.webp" alt="จอสถานีสูบน้ำ Modbus (เพิ่มเติม B)" width="400">

## 5. Design Thinking สัปดาห์นี้

ขั้นนี้คือ **Ideate** ใช้ใบงาน [design-thinking/dt-3-ideate_th.md](../../design-thinking/dt-3-ideate_th.md)

- ทำในกิจกรรม 1: Crazy 8s คัดเหลือ 3 ให้คะแนน แล้วเขียนไอเดียที่เลือก
- เขียนสิ่งที่ "ต้องมี" ใน MVP ไม่เกิน 3 อย่าง และสิ่งที่ "ไว้ทีหลัง"
- หลังสาธิต เติมท้ายใบงาน 2 บรรทัด: คำติจากโค้ชหรือเพื่อน 1 ข้อ และสิ่งที่จะเปลี่ยนก่อนคาบ 11 (Prototype v0)
- ไอเดียที่เลือกวันนี้จะเป็นจุดเริ่มของ **MVP** ในช่วงที่ 2 (ต่อกับ BENTO Scene คาบ 9–11 และ Mobile App คาบ 12)

## 6. คลิปประจำสัปดาห์ (ส่งก่อนคาบถัดไป)

**คลิปลงมือ** คาบนี้เป็นวันสาธิตปิดช่วงที่ 1 ทุกคนต่อ Eva Kit กับ reTerminal ให้ทำงานด้วยกัน เรื่องที่ควรเล่าจึงเป็นทางที่คุณทำให้ระบบรันได้

**โจทย์:** IoT App ตัวแรกของคุณ: Eva Kit ส่งค่าอะไร จอ reTerminal บอกอะไรกับคนหน้างาน คุณเลือกไอเดียนี้จาก Crazy 8s เพราะอะไร และตอนต่อสองบอร์ดเข้าหากันติดตรงไหน

<img src="../../slides/img/guide/hmi-farm-3level-reterminal.webp" alt="ภาพตัวอย่าง จอ reTerminal ที่แสดงค่าจากภาคสนาม" width="480">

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

กิจกรรมที่ผ่าน (0–5), ความมั่นใจ (1–5), ติดตรงไหน 1 ประโยค และพรุ่งนี้จะลองอะไร

```
s08 | กิจกรรม _ | มั่นใจ _/5 | งานรวม __/20 | ติด: ____________ | ต่อไป: ____________
```

<img src="../../slides/img/steps/s08/s08-p39a-stale-rule.webp" alt="จอ reTerminal ป้ายขาด ค่าล่าสุดเมื่อ 13 วินาทีก่อน อักษร A ข้อมูลขาด ไปดูที่หน้างาน อักษร B" width="560">

**A** `STALE_MS` ค่าเก่าเกินนี้ป้ายเป็น ขาด **B** `judge()` เช็กข้อมูลขาดก่อน จอจึงขึ้น ข้อมูลขาด ไปดูที่หน้างาน

### การบ้าน: ดูวิดีโอ 2 เรื่อง แล้วตอบเรื่องละ 1 ข้อ

| วิดีโอ | ดูแล้วตอบ |
|---|---|
| [Design Sprint Crazy 8s - Generate design ideas FAST](https://www.youtube.com/watch?v=yz4g87XapQ0) ช่อง AJ&Smart ราว 2 นาที | ทำไมจับเวลาช่องละ 1 นาที แทนที่จะคิดให้ดีทีละไอเดีย และจากแปดไอเดียของเรา ข้อไหนตอบปัญหาผู้ใช้ได้ตรงที่สุด |
| [Understanding State Machines, Part 1: What Are They?](https://www.youtube.com/watch?v=-Yicg2TTMPs) ช่อง MATLAB ราว 3 นาที | จอของเรามีสถานะอะไรบ้าง และเหตุการณ์ไหนพาจากสถานะหนึ่งไปอีกสถานะ |

### รายการตรวจก่อนเริ่มช่วงที่ 2

- [ ] **เก็บงานไว้ 2 ที่:** กด **บันทึก** (Save Project) ทั้งสองบอร์ด ตั้งชื่อ `s08_eva-<โต๊ะ>.zip` และ `s08_ret-<โต๊ะ>.zip` เก็บในเครื่องและที่เก็บออนไลน์ของตัวเอง

  <img src="../../slides/img/steps/s08/s08-p39b-save-project.webp" alt="ปุ่ม บันทึก ในแถบของ Studio" width="420">

- [ ] **ส่งคลิป** "IoT App ตัวแรกของฉัน" ที่ space.bentoedge.com ก่อนคาบ 9
- [ ] **ใบงาน Design Thinking** ขั้น Empathize, Define และ Ideate ครบ (ใช้ต่อในครึ่งหลัง)

[ ] **ทบทวน 7 คาบด้วยคำถามข้อละหนึ่งประโยค** (ถ้าตอบไม่ได้ เปิดใบงานคาบนั้น):

1. ทำไมบน Eva Kit ต้องอ่านเซนเซอร์ด้วย `sensors.snapshot()` และทำไมโปรแกรมต้องเรียก `ui.poll()` ทุกรอบ
2. งานหลายอย่างบนบอร์ดเดียว (วัดถี่ ส่งห่าง ฟังคำสั่ง) จัดรอบเวลาด้วย `time.ticks_ms()` อย่างไร และต่างจากการ `sleep` ยาว ๆ อย่างไร
3. ผล Edge AI ที่ความมั่นใจต่ำ จอควรบอกอะไร
4. MQTT กับ MQTTs ต่างกันอย่างไร และ reTerminal รุ่นก่อน 2.3.3 กับ 2.3.3 ขึ้นไปต่อ Scene ต่างกันอย่างไร
5. หลัก 3 ข้อของ LVGL ที่ใช้ทุกจอ และบรรทัดเครื่องหมายของ HMI Studio มีไว้ทำอะไร
6. รีจิสเตอร์ 4 ชนิดของ Modbus อ่านและเขียนด้วยอะไร และทำไม PLC ของ Scene ไม่ใช้พอร์ต 502 (พอร์ตจริงดูจากแผงต่อบอร์ด)
7. client id ซ้ำกันเกิดอะไรขึ้น และทำไมโบรกเกอร์ห้องเรียนต้องมีชื่อผู้ใช้กับรหัสผ่าน

- [ ] **เตรียมครึ่งหลัง:** ตรวจว่า BENTO Scene ที่ติดตั้งตั้งแต่คาบ 5 เปิดได้และเป็นรุ่นล่าสุด (ทำ 4 ขั้นใต้รายการนี้) ชาร์จโน้ตบุ๊ก และเก็บ Eva Kit กับ reTerminal ในกล่อง ไม่ถอดชิ้นส่วน
- [ ] **ความปลอดภัยของข้อมูล:** ลบรหัสผ่านหรือ IP ที่เผลอพิมพ์ไว้ในไฟล์ก่อนส่งหรือแชร์ใด ๆ

**ตรวจว่า BENTO Scene เป็นรุ่นล่าสุด**

1. ใน **BENTO Scene** แถบบน กด **ตั้งค่า**

   <img src="../../slides/img/steps/s08/s08-st-upd-1.webp" alt="เลข 1 ปุ่ม ตั้งค่า บนแถบบน" width="640">

   เห็น: หน้าต่าง **ตั้งค่า**

2. ใน **BENTO Scene** แถบซ้ายของหน้าต่าง กด **เกี่ยวกับ**

   <img src="../../slides/img/steps/s08/s08-st-upd-2.webp" alt="เลข 2 เมนู เกี่ยวกับ" width="320">

   เห็น: หัวข้อย่อยใต้ **เกี่ยวกับ**

3. ใน **BENTO Scene** ใต้ **เกี่ยวกับ** กด **อัปเดตซอฟต์แวร์**

   <img src="../../slides/img/steps/s08/s08-st-upd-3.webp" alt="เลข 3 เมนู อัปเดตซอฟต์แวร์" width="320">

   เห็น: หน้า **อัปเดตซอฟต์แวร์**

4. ใน **BENTO Scene** กด **ตรวจหาอัปเดต**

   <img src="../../slides/img/steps/s08/s08-st-upd-4.webp" alt="เลข 4 ปุ่ม ตรวจหาอัปเดต" width="640">

   เห็น: แถว **รุ่นที่ใช้อยู่** และ **สถานะ** ถ้ามีรุ่นใหม่ อัปเดตตามที่หน้าจอบอก

## 8. ติดขัด?

| อาการ | ลองทำ |
|---|---|
| Crazy 8s คิดไม่ออกเกิน 4 ช่อง | เปลี่ยนคนหน้างาน (คนเวรดึก เจ้าของ ช่างซ่อม ญาติ) แล้วถามว่า "เขาอยากรู้อะไรเป็นอย่างแรก" |
| ไอเดียต้องใช้เซนเซอร์ที่ Eva ไม่มี (อุณหภูมิ ก๊าซ น้ำ) | ใช้ลูกบิดแทน และบอกบนจอว่าเป็นค่าแทน จดเซนเซอร์จริงไว้ใน "ไว้ทีหลัง" |
| แก้ `read_field()` แล้ว Eva ส่งไม่ออก | ข้อความยาวเกิน 255 ไบต์ หรือ `json.dumps` เจอค่าที่ไม่ใช่ตัวเลขหรือข้อความ ให้ปัดทศนิยมและย่อชื่อคีย์ |
| จอจาก Studio ไม่ขยับ | ชื่อวิดเจ็ตใน Studio ไม่ตรงกับชื่อในฟังก์ชัน หรือเหตุการณ์ "ทุก … วินาที" ของหน้าจอยังไม่ได้ตั้ง (ดูช่อง **เจ้าของเหตุการณ์** ใต้จอ ต้องมี 4 แถว) |
| ส่งโค้ดจาก Studio แล้วส่วนตั้งค่าของเราหาย | ส่วนของเราต้องอยู่ **นอก** บรรทัดเครื่องหมาย (วางเหนือ `# >>> HMI Studio: screen start`) |
| ระบบล่มตอนสาธิต | ดูป้าย SIM/LIVE/ขาด บนทั้งสองจอ บอกโค้ชว่าขาดตรงไหน แล้วขอสาธิตใหม่ 1 ครั้งท้ายรอบ |
| โบรกเกอร์ไม่ตอบเป็นพัก ๆ หรือส่งแล้วช้า | `SEND_MS` อย่าต่ำกว่า 1000 ส่งเมื่อค่าเปลี่ยน และส่งว่ายังอยู่ ตามคู่ไฟล์คาบ 7 (โบรกเกอร์ห้องเรียนจำกัด 10 ข้อความ/วินาทีต่อการเชื่อมต่อ) |
| ต่อโบรกเกอร์ไม่ได้ (`False` หรือ not authorised) หรือส่งแล้วจอไม่ขยับ | เช็กชื่อผู้ใช้ (พิมพ์เล็ก) รหัสผ่านบนบัตร และ topic ขึ้นต้น `bento/<ชื่อผู้ใช้>/` ตรงตัว ดูตาราง "ต่อไม่ได้" ใน [ค่าที่ต้องใช้](../../tracks/CLASS_BROKER_th.md) อย่าลองรหัสวนซ้ำ ๆ |
| ไม่รู้ว่า Eva วัดอะไรได้บ้าง | ดูหน้า "ทวนก่อนสร้าง: แผนที่หกคาบ" ในสไลด์ |
| เปลี่ยนคนหน้างานแล้วยังคิดไอเดียไม่ออก | เล่าโจทย์ให้เพื่อนฟัง 30 วินาที แล้วให้เพื่อนเสนอ 1 ไอเดีย |
| อยากส่งผล Edge AI แต่ไม่รู้วิธีอ่าน | ดูฟังก์ชัน `poll_ai()` ใน [`hmi-ai-machine-vibration`](https://ide.bentoedge.com/?example=hmi-ai-machine-vibration) ที่อ่าน `edge_ai.result()` แล้วใช้ `r["label"]` |
| แก้ `read_field()` แล้วโปรแกรมพัง | กลับไปไฟล์คาบ 7 ที่รันได้ แล้วแก้ทีละบรรทัด |
| เพิ่มป้ายใหม่บน reTerminal แล้วค่าไม่เปลี่ยน | ป้ายใหม่สร้างครั้งเดียว แล้วสั่ง `.text()` ใน `draw()` |
| ไม่แน่ใจว่าต้องแก้จุดไหนบ้างเมื่อเพิ่มค่าใหม่ | ดูภาพสี่จุดที่ต้องแก้ ในหน้า "งานรวม: สายสนามของสายงานฉัน เพิ่มค่าใหม่ 1 ค่า แล้ววาดแผนที่ของข้อมูล" ของสไลด์คาบ 7 |
| ชื่อบอร์ดที่แถบของ Studio ไม่ใช่ BENTO RPi (reTerminal) | Studio ใช้บอร์ดเดียวกับ IDE เลือกบอร์ดที่ **Welcome** แล้วทำขั้น 3 ของกิจกรรม 4 ใหม่ |
| กล่อง **เริ่มจากแม่แบบ** ไม่ขึ้น | กด **แม่แบบ** ที่แถบของ Studio |
| ตั้งชื่อฟังก์ชันเหตุการณ์เอง | ให้ขึ้นต้น `on_` เพื่อไม่ให้ชนกับฟังก์ชันในไฟล์คาบ 7 |
| อยากเปลี่ยนสีจอใน Studio | ก่อนกด **Emulator** คลิกพื้นสีเทานอกจอ แท็บ **ออกแบบ** ช่อง **สีหลักของแอป** |
| `V = {` ไปอยู่ในฟังก์ชัน `judge()` | อย่ากด Enter ต่อท้ายช่วงแรกแล้ววางเลย ตัวแก้ไขจะเยื้องบรรทัดใหม่ 4 ช่องตาม `return` ให้วางช่วงที่สอง (จากสำเนาในขั้น 2) ที่บรรทัดว่างที่อยู่ติดเหนือ `# >>> HMI Studio: screen start` |
| ไม่แน่ใจว่าคัดลอกครบช่วงไหม | ช่วงแรกคือ import ส่วน 1) ตั้งค่า ส่วน 2) ฮาร์ดแวร์ และส่วน 3) ลอจิกตัดสินใจ ช่วงที่สองคือ `V` `L` และฟังก์ชัน `link` `check_link` `listen` `simulate` `acknowledge` `draw` ส่วน 4) หน้าจอไม่ต้องคัดลอก เพราะ Studio สร้างวิดเจ็ตและลูปให้แล้ว |
| อยากแก้ชิ้นที่อยู่ระหว่างบรรทัดเครื่องหมาย | ห้ามแก้ในบรรทัดระหว่างเครื่องหมาย แก้ใน Studio แล้วส่งโค้ดลงตัวแก้ไขอีกครั้ง |
| ทำกิจกรรม 4 ไม่ทันรอบสาธิต | ใช้ `reterminal_panel.py` จากกิจกรรม 3 สาธิตงานรวมได้ แต่เกณฑ์ "จอ" ได้ไม่เต็ม |
| ยังไม่ได้ซ้อมก่อนถึงคิวสาธิต | ซ้อมพูดกับเพื่อน 1 รอบ และเปิดไฟล์ไว้ที่บรรทัดที่จะชี้ล่วงหน้า |
