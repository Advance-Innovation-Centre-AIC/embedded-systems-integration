# คาบที่ 4 Edge AI บน Eva Kit: โมเดลเสียงและท่าทางในบอร์ด ที่ตอบได้ว่า "ไม่แน่ใจ"

> **ชุดเก่า ไม่ใช้อ้างอิง** · ชุดปัจจุบันของคาบ 4: [สไลด์](../../slides/v2-s04.html) · [ใบงาน](../../worksheets/v2-s04.md)

- **หลักสูตร:** Embedded Systems Integration
- **คาบที่:** 4 จาก 15 ใช้เวลา 3 ชั่วโมง
- **อุปกรณ์:** Eva Kit และ BENTO IDE บนโน้ตบุ๊ก (บอร์ดมีปัญหา: BENTO Emulator) (ตัวอย่าง `hmi-ai-*` ใช้ได้เฉพาะ Eva Kit ไม่มีให้เลือกบน reTerminal)
- **สไลด์:** [slides/esi-s04.html](../../slides/esi-s04.html)

<!-- glance -->
<img src="../../slides/img/ex/hmi-ai-cough-monitor.webp" alt="ภาพหน้าจอของจริงที่เกี่ยวกับคาบนี้" width="560">

**ตอนจบคาบ เราจะได้:** AI บนบอร์ดที่ตอบได้สามแบบ ใช่ ไม่แน่ใจ และไม่ใช่

| ชอบลงมือก่อน | ชอบอ่านหลักก่อน | ชอบดูตัวอย่างก่อน |
|---|---|---|
| เปิด `hmi-ai-cough-monitor` กด Open in Python แล้วกด **Program to Device** (บอร์ดมีปัญหา: กด **Run on Emulator**) | อ่านหน้า "ประตูความมั่นใจ" ในสไลด์ก่อน แล้วค่อยเริ่มกิจกรรม 1 | ดูภาพด้านบน แล้วบอกตัวเองว่าจอนี้ตอบคำถามอะไรให้คนหน้างาน |

ติดตรงไหนแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย
<!-- /glance -->

> หลักของคาบนี้: **AI ต้องตอบได้ว่า "ไม่แน่ใจ"** และส่งออกจากบอร์ดแค่ชื่อคลาสกับคะแนน

## วันนี้เราจะได้อะไร

| กิจกรรม | ใช้จริงที่ไหน | ตัวอย่าง / ภารกิจ Scene |
|---|---|---|
| **1** นับเสียงไอด้วยโมเดลในบอร์ด | ตึกผู้ป่วยนับเสียงไอรายโซน ไม่อัดเสียง ไม่จดชื่อ | [`hmi-ai-cough-monitor`](https://ide.bentoedge.com/?example=hmi-ai-cough-monitor), Scene `ai_cough_trend` |
| **2** ดูคลื่นเสียงบนจอ: รอบวาดและ ring buffer | ช่างเห็นว่าไมค์ได้ยินจริงก่อนเชื่อผล AI คลื่นอยู่บนจอเท่านั้น ไม่ออกจากบอร์ด | [`aiot-lvgl-sec3-ex14-audio-waveform`](https://ide.bentoedge.com/?example=aiot-lvgl-sec3-ex14-audio-waveform) |
| **3** วัดประตูความมั่นใจด้วยตัวเลข | ก่อนให้ AI เตือนคน ต้องรู้ว่ามันเตือนผิดกี่ครั้งใน 10 ครั้ง | [`s04_confidence_gate.py`](examples/s04_confidence_gate.py) (ไฟล์ของคอร์ส) |
| **4** ปรับตัวเลขให้เข้ากับหน้างาน | จอเฝ้าห้องเด็ก เตือนพ่อแม่เมื่อร้องนานเกินเกณฑ์ | [`hmi-ai-baby-cry-watch`](https://ide.bentoedge.com/?example=hmi-ai-baby-cry-watch), Scene `ai_baby_cry` |
| **เพิ่มเติม A** ฟังเครื่องจักรสั่นผิดปกติ | โรงงานเตือนให้ซ่อม แต่คนกับเครื่องเป็นผู้ตัดสินใจหยุด | [`hmi-ai-machine-vibration`](https://ide.bentoedge.com/?example=hmi-ai-machine-vibration), Scene `ai_motor_advisory` |
| **เพิ่มเติม C** วาดวงในอากาศเพื่อเปิดไฟ | สั่งโคมไฟโดยไม่ต้องแตะ เวลามือเปียกหรือใส่ถุงมือ (วันนี้เป็นไฟบนจอ) | [`hmi-ai-gesture-lamp`](https://ide.bentoedge.com/?example=hmi-ai-gesture-lamp) |
| (ไม่มีภาพ) | **งานรวม** สร้าง AI ที่ตอบว่าไม่แน่ใจได้ | อุปกรณ์หน้างานของฉัน ใช่ = เตือน, ไม่แน่ใจ = ให้คนไปดู, ไม่ใช่ = เงียบ | [`s04_confidence_gate.py`](examples/s04_confidence_gate.py) + ไฟ LED |

ทุกกิจกรรมเริ่มที่ **Program to Device** บอร์ดมีปัญหา: ทำบน **Run on Emulator** ได้ ผลของ AI บน Emulator เป็นผลจำลอง ภารกิจ Scene ข้างบนดูผลในคาบ 9, `ai_baby_cry` (`hmi-living-scene-mid`), `ai_motor_advisory` (`hmi-industry-scene-mid`), `ai_cough_trend` (`hmi-healthcare-scene-mid`) ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 อ่านและรันใน Emulator เท่านั้น ไม่ใช่ตัวอย่าง `hmi-ai-*` ในตาราง วันนี้ `SCENE_IP` ว่าง

## 1. เมื่อจบคาบ ทำอะไรได้

- **LO1** รันโมเดล Edge AI ที่อยู่ในบอร์ด (เสียงจากไมค์ และท่าทางจาก IMU) บน Eva Kit จริง และอ่านผลเป็น "คลาสกับคะแนน" ได้
- **LO2** อธิบายเกณฑ์สามขั้นของโมเดล (enter, confirm และ exit) และกติกา "K ใน N" (K ครั้งจาก N ผลล่าสุด ไม่ต้องติดกัน) ได้ ว่ากันเตือนผิดอย่างไร และทำให้ช้าลงเท่าไร
- **LO3** สร้างประตูความมั่นใจ (confidence gate) ที่ตอบได้สามแบบ คือ "ใช่" "ไม่แน่ใจ" หรือ "ไม่ใช่" และกำหนดว่าหน้างานต้องทำอะไรเมื่อ "ไม่แน่ใจ"
- **LO4** ทดสอบ AI ด้วยตัวเลขจริง (ตารางถูก/ผิด 20 ครั้ง) แทนการบอกว่า "ใช้ได้"
- **LO5** ชี้ในโค้ดได้ว่าข้อมูลอะไรออกจากบอร์ด และอธิบายได้ว่าทำไมเสียงดิบกับค่า IMU ดิบต้องอยู่ในบอร์ด (ความเป็นส่วนตัวและ PDPA)
- **LO6** อธิบายได้ว่าจอ Eva วาดเป็นรอบ กราฟเก็บแค่ N จุดล่าสุด (ring buffer) และมีงานเดียวที่แตะ LVGL

### คำศัพท์ 5 คำ

| คำ | ความหมาย |
|---|---|
| คลาสกับคะแนน | โมเดลตอบว่าเสียงนี้น่าจะเป็นอะไร (คลาส) และมั่นใจกี่เปอร์เซ็นต์ (คะแนน) คะแนนไม่ใช่ความดัง |
| K ใน N | ต้องได้คะแนนถึงเกณฑ์ K ครั้ง จาก N ผลล่าสุด ไม่ต้องติดกัน จึงเชื่อว่าเกิดเหตุการณ์ |
| ไม่แน่ใจ | ช่องกลาง: คะแนนถึงระดับได้ยิน (enter) แล้ว แต่ยังไม่ครบ K ครั้ง ไม่สั่งอะไร ให้คนไปดู |
| ring buffer | กราฟเก็บแค่ N จุดล่าสุด จุดใหม่เข้า จุดเก่าหลุดออกเอง หน่วยความจำจึงไม่โต |
| รอบวาดจอ (refresh) | จอวาดใหม่เป็นรอบ ไม่ใช่ทุกครั้งที่ค่าเปลี่ยน เช่น `hmi-ai-cough-monitor` อ่านผล AI ทุก 100 ms (`POLL_MS`) แต่วาดจอทุก 500 ms (`DRAW_MS`) |

## 2. จังหวะ 3 ชั่วโมง (โค้ชกับนักกีฬา)

| เวลา | ช่วง | ใครทำอะไร |
|---|---|---|
| 0:00 | ดูคลิปเพื่อนและโค้ชสุ่มถามสด | เปิดคลิปความรู้ของคาบ 3 สองคลิป แล้วถามว่า "ทำไมห้าม sleep ยาว" |
| 0:10 | ปูพื้นก่อนลงมือ 4 ภาพ ภาพละราว 4 นาที (โค้ชทำ 1 นาที ผู้เรียนลอง 3 นาที) | ① บันไดตัดสิน 6 ขั้น: โค้ชทวนว่าคาบ 3 ใช้ขั้น 1, 2 และ 4 ผู้เรียนเปิด `aiot-s12-02-confirm-n` เทียบป้าย เชื่อทันที กับ ยืนยัน 3 รอบ ② กรองก่อนตัดสิน: ผู้เรียนเปิด `aiot-s07-01-imu-vibration-monitor` รอเส้นฐานแล้วกด Shake ดูตัวเลขกี่เท่าของเส้นฐาน ③ สามระดับ + ช่องว่าง: ผู้เรียนเปิด `hmi-ai-baby-cry-watch` หา `ALERT_MS` กับ `END_MS` แล้วตอบว่าร้อง 10 วินาทีแล้วเงียบ จอควรทำอะไร ④ ประตูความมั่นใจ: โค้ชเปิด `hmi-ai-cough-monitor` บนบอร์ด (บอร์ดมีปัญหา: บน Emulator) ชี้ `K, N` กับ `DEF_TH` ผู้เรียนหาบรรทัด 118 กับ 121 แล้วจับคู่สามสถานะบนจอกับ ไม่ใช่, ไม่แน่ใจ, ใช่ จบด้วยหน้า "จอแย่ vs จอดี" วิดีโอทั้งหมดดูเป็นการบ้าน |
| 0:30 | ลงมือ: กิจกรรม 1, 2, 3 และ 4 ตามลำดับ | ทำคนเดียว ขั้นตอนบอกละเอียดในกิจกรรม 1 แล้วค่อย ๆ เหลือแค่คำใบ้จนถึงกิจกรรม 4 ส่วนกิจกรรม 3 ต้องทดสอบด้วยตัวเลขจริง |
| 2:00 | พัก 10 นาที | |
| 2:10 | งานรวม: AI ที่ตอบว่าไม่แน่ใจได้ ของหน้างานฉัน | [`s04_confidence_gate.py`](examples/s04_confidence_gate.py) กับไฟ LED แล้วโค้ชติ๊กด่านของคาบ 3 ข้อ |
| 2:45 | สรุปท้ายคาบ และเรื่องจากหน้างาน | บันทึก 1 บรรทัด ส่วน Design Thinking ทำแผนที่ความรู้สึกจากบทสัมภาษณ์ |

## 3. เตรียมสนาม (ทำก่อนเริ่มกิจกรรม)

- [ ] เปิด BENTO IDE ที่ `https://ide.bentoedge.com/` ด้วย Chrome หรือ Edge กด **Welcome** แล้วคลิกการ์ด **PSoC Edge Eval Kit** (คือ Eva Kit)
- [ ] กด **Connect** (ขวาบน) เลือกพอร์ต **KitProg3** จน IDE ขึ้น **Connected** (ละเอียดใน [คาบ 2](../s02-kickoff/README.md) ข้อ 3)
- [ ] แตะการ์ด **Playground** บนจอบอร์ด
- [ ] **คลิปเสียงตัวอย่าง** ในมือถือ: อัดเสียงไอของตัวเอง 5 ครั้ง และหาคลิปเสียงเด็กร้องยาวอย่างน้อย 25 วินาที (ค้น baby crying sound) ตอนทดสอบเปิดเบา ๆ ใกล้ไมค์บอร์ด
- [ ] หูฟัง (ถ้ามี) สำหรับฟังคลิปของเพื่อนตอนต้นคาบ

### โมเดล Edge AI ที่ใช้วันนี้

| Explorer id | โมเดล (ชื่อในบอร์ด) | อ่านจาก | ที่มาของโมเดล | หน้างาน |
|---|---|---|---|---|
| [`hmi-ai-cough-monitor`](https://ide.bentoedge.com/?example=hmi-ai-cough-monitor) | Cough Detection | ไมค์ | มากับเฟิร์มแวร์ | สุขภาพและผู้สูงอายุ |
| [`hmi-ai-gesture-lamp`](https://ide.bentoedge.com/?example=hmi-ai-gesture-lamp) | Motion Detection | IMU | มากับเฟิร์มแวร์ | บ้านและจอสั่งงานไร้สัมผัส |
| [`hmi-ai-baby-cry-watch`](https://ide.bentoedge.com/?example=hmi-ai-baby-cry-watch) | Baby Cry Detection | ไมค์ | มากับเฟิร์มแวร์ | บ้านและห้องเด็ก |
| [`hmi-ai-machine-vibration`](https://ide.bentoedge.com/?example=hmi-ai-machine-vibration) | AnomalousVibration | IMU | ติดตั้งจาก Local Edge AI Store ก่อน (`BUILTIN = False` บรรทัด 120) | โรงงานและเครื่องจักร |

### ติดตั้งโมเดลจาก Local Edge AI Store

โมเดลที่ไม่ได้มากับเฟิร์มแวร์ ติดตั้งจาก **Local Edge AI Store** ไม่ต้อง flash บอร์ดใหม่ ต้องมีบัญชี GitHub (แชร์แค่ชื่อสาธารณะและรูปของบัญชี)

1. ใน **BENTO IDE** กด **Disconnect** มุมขวาบน (สาย USB ใช้ได้ทีละหน้าเว็บ)
2. ใน **Chrome** เปิดลิงก์ [Local Edge AI Store](https://edgeai-store.tesaiot.dev)
3. ใน **Chrome** กด **Sign in with GitHub** มุมขวาบน (ต้องมีบัญชี)

> **เช็กก่อนต่อบอร์ด:** ที่จอบอร์ด หน้า Home › การ์ด **BENTO Playground** ถ้ายังมีโปรแกรมเก่ารันอยู่ ให้ลบก่อน
> - กดปุ่มถังขยะที่แถวบนของหน้า (ถ้าขึ้น **Tap again** ให้กดซ้ำ)
> - ถ้าโปรแกรมเต็มจอ ให้แตะมุมซ้ายบนของจอ › **Delete** › **Tap again**
>
> บอร์ดจะเริ่มใหม่เอง ถ้าข้ามขั้นนี้ TERMINAL จะขึ้น `[MQTT] Connecting to …` เองทั้งที่ยังไม่ได้รันอะไร

4. ที่**บอร์ด** เสียบสาย USB เฉพาะบอร์ดที่จะติดตั้ง ถอดบอร์ดอื่นออกก่อน

<img src="../../slides/img/steps9/s04/store-1.webp" alt="เลข 1 ปุ่ม Disconnect เลข 2 ชื่อหน้า Edge AI Store เลข 3 ปุ่ม Sign in with GitHub เลข 4 บอร์ดที่เสียบ USB" width="720">

5. ใน **Chrome** กด **Connect a board**
6. ใน **Chrome** หน้าต่างเลือกพอร์ต คลิกแถว **KitProg3 CMSIS-DAP**
7. ใน **Chrome** กดปุ่ม **Connect** ของหน้าต่างนั้น
8. ใน **Chrome** แถบ **SENSOR** ทางซ้าย กด **IMU / motion**

<img src="../../slides/img/steps9/s04/store-2.webp" alt="เลข 5 ปุ่ม Connect a board เลข 6 แถว KitProg3 CMSIS-DAP เลข 7 ปุ่ม Connect ในหน้าต่างเลือกพอร์ต เลข 8 ตัวกรอง IMU / motion" width="720">

*ภาพหน้าต่างเลือกพอร์ตถ่ายจากแท็บ IDE หน้าต่างของ Chrome ในหน้า Store หน้าตาเดียวกัน*

9. ใน **Chrome** การ์ด **Anomalous Vibration** กด **Deploy**
10. ใน **Chrome** หน้าต่าง **Deploy to your board?** ขึ้นมา กด **Deploy** (ภาพ 10 คือปุ่มชื่อเดียวกันบนการ์ด)
11. ที่**บอร์ด** รอราว 25 วินาที บอร์ดรีสตาร์ทเอง จอขึ้น Programming Mode ไม่ต้องกด reset
12. ใน **Chrome** เมื่อ Store ขึ้น **Loaded onto the board** ปิดแท็บ Store

<img src="../../slides/img/steps9/s04/store-3.webp" alt="เลข 9 ปุ่ม Deploy บนการ์ด เลข 10 ปุ่มชื่อ Deploy เลข 11 บอร์ดรีสตาร์ท เลข 12 ปุ่มปิดแท็บ Edge AI Store" width="720">

13. ใน **BENTO IDE** กด **Connect** มุมขวาบน (ถ้าขึ้น **Connected** แล้ว ข้ามขั้นนี้และสองขั้นถัดไป)
14. ใน **Chrome** หน้าต่างเลือกพอร์ต คลิกแถว **KitProg3 CMSIS-DAP**
15. ใน **Chrome** กดปุ่ม **Connect** ของหน้าต่างนั้น
16. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)

<img src="../../slides/img/steps9/s04/store-4.webp" alt="เลข 13 ปุ่ม Connect เลข 14 แถว KitProg3 CMSIS-DAP เลข 15 ปุ่ม Connect ในหน้าต่างเลือกพอร์ต เลข 16 ปุ่ม Examples" width="720">

17. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `hmi-ai-machine-vibration`
18. ใน **BENTO IDE** คลิกการ์ด **Smart HMI: สุขภาพเครื่องจักรจากการสั่น**
19. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง
20. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน

<img src="../../slides/img/steps9/s04/store-5.webp" alt="เลข 17 ช่อง Search examples เลข 18 การ์ดของตัวอย่าง เลข 19 ปุ่ม Open in Python เลข 20 ปุ่ม Program to Device" width="720">

21. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
22. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
23. ที่**จอ** ดูชื่อโมเดลที่ตัวอย่างใช้ ต้องไม่ขึ้น "ไม่พบโมเดล"
24. ใน **BENTO IDE** ถ้าใช้ `s04_confidence_gate.py` กับโมเดลนี้ แทนบรรทัด 29–30 ด้วย `WANT = ("AnomalousVibration", "Cough Detection",` `"Baby Cry Detection", "Motion Detection")`

<img src="../../slides/img/steps9/s04/store-6.webp" alt="เลข 21 ปุ่ม Replace เลข 22 ปุ่ม OK ใต้ Upload Successful เลข 23 จอสุขภาพเครื่องจักร เลข 24 บรรทัด WANT" width="720">

**ควรเห็น** รันตัวอย่างใหม่แล้วจอขึ้นชื่อโมเดล ถอดโมเดลออกด้วย **Unload from the board** ที่การ์ดเดิม

**ถ้าไม่เห็นแบบนี้:** บอร์ดมีปัญหา: เปิด `hmi-ai-machine-vibration` แล้วกด **▶ Run on Emulator** ได้เลย ไม่ต้องติดตั้ง

**ถอดโมเดลออก:** กด **Unload from the board** ที่การ์ดเดิม

> ทุกแถวเป็น **สาธิตการสอน** ไม่ใช่อุปกรณ์การแพทย์ ไม่ใช่ระบบป้องกันเครื่องจักร

## 4. กิจกรรมของวันนี้ (ทำคนเดียวได้ทุกกิจกรรม)

เลขกิจกรรมที่ผ่านคือระดับของวันนี้ (0–5) จดไว้ตอนสรุปท้ายคาบ AI ตอบผิดบ้างเป็นเรื่องปกติ จดตามที่เห็นจริง ติดเกิน 5 นาที ดูหัวข้อ "ติดขัด?" ท้ายใบงานฉบับเว็บ แล้วค่อยเรียกโค้ช

**วิธีเปิดตัวอย่างทุกกิจกรรม** (ใน IDE แท็บที่ขวาบนขึ้น **Connected**): กด **Examples** > พิมพ์ id ในช่อง **Search examples...** > คลิกการ์ด > กด **Open in Python** ถ้า **Program to Device** ถามว่าแทนที่โปรแกรมเดิมบนบอร์ดไหม ให้กด **Replace** ลิงก์ id ในใบงานเปิด IDE แท็บใหม่ที่ยังไม่ได้ Connect จึงใช้ดูโค้ดหรือลองบน Emulator เท่านั้น

ทุกกิจกรรมเริ่มที่ **Program to Device** ส่วนทางสำรองอยู่ในข้อ **บอร์ดมีปัญหา** (Run on Emulator) แต่ละกิจกรรมเริ่มด้วย **ทาย** 1 ประโยคก่อนรัน แล้ว รัน อ่าน แก้ 1 จุด และทำเอง ขั้นตอนบอกละเอียดในกิจกรรม 1 แล้วค่อย ๆ เหลือแค่คำใบ้จนถึงกิจกรรม 4

### ปูพื้นก่อนลงมือ: ลองเล่น 3 หน้า

**ต้องเห็นซ้ำกี่รอบถึงจะเชื่อ** (`aiot-s12-02-confirm-n`)

<img src="../../slides/img/ex/aiot-s12-02-confirm-n.webp" alt="เทียบเชื่อทันทีกับยืนยัน 3 รอบ" width="640">

<img src="../../slides/img/dots/s04/confirm-n-labels.webp" alt="จำนวนครั้งที่เปลี่ยนของสองวิธี" width="640">

เทียบเลข เปลี่ยนแล้ว ของ เชื่อทันที กับ ยืนยัน 3 รอบ

1. ใน **BENTO IDE** หน้า **Welcome** คลิกการ์ด **PSoC Edge Eval Kit** (ถ้าแถบล่างซ้ายขึ้นชื่อนี้แล้ว ข้ามขั้นนี้และขั้นถัดไป)
2. ใน **BENTO IDE** กด **×** มุมขวาบนของหน้า Welcome

> **เช็กก่อนต่อบอร์ด:** ที่จอบอร์ด หน้า Home › การ์ด **BENTO Playground** ถ้ายังมีโปรแกรมเก่ารันอยู่ ให้ลบก่อน
> - กดปุ่มถังขยะที่แถวบนของหน้า (ถ้าขึ้น **Tap again** ให้กดซ้ำ)
> - ถ้าโปรแกรมเต็มจอ ให้แตะมุมซ้ายบนของจอ › **Delete** › **Tap again**
>
> บอร์ดจะเริ่มใหม่เอง ถ้าข้ามขั้นนี้ TERMINAL จะขึ้น `[MQTT] Connecting to …` เองทั้งที่ยังไม่ได้รันอะไร

3. ใน **BENTO IDE** กด **Connect** มุมขวาบน (ถ้าขึ้น **Connected** แล้ว ข้ามขั้นนี้และสองขั้นถัดไป)
4. ใน **Chrome** หน้าต่างเลือกพอร์ต คลิกแถว **KitProg3 CMSIS-DAP**

<img src="../../slides/img/steps9/s04/play1-1.webp" alt="เลข 1 การ์ด PSoC Edge Eval Kit เลข 2 ปุ่มกากบาทปิดหน้า Welcome เลข 3 ปุ่ม Connect เลข 4 แถว KitProg3 CMSIS-DAP" width="720">

5. ใน **Chrome** กดปุ่ม **Connect** ของหน้าต่างนั้น
6. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
7. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `aiot-s12-02-confirm-n`
8. ใน **BENTO IDE** คลิกการ์ด **ยืนยัน N รอบก่อนเปลี่ยนสถานะ**

<img src="../../slides/img/steps9/s04/play1-2.webp" alt="เลข 5 ปุ่ม Connect ในหน้าต่างเลือกพอร์ต เลข 6 ปุ่ม Examples เลข 7 ช่อง Search examples เลข 8 การ์ดของตัวอย่าง" width="720">

9. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง
10. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
11. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
12. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**

<img src="../../slides/img/steps9/s04/play1-3.webp" alt="เลข 9 ปุ่ม Open in Python เลข 10 ปุ่ม Program to Device เลข 11 ปุ่ม Replace เลข 12 ปุ่ม OK ใต้ Upload Successful" width="720">

13. ที่**จอ** ดูป้ายซ้าย **เชื่อทันที** กับป้ายขวา **ยืนยัน 3 รอบ** นับว่าป้ายไหนเปลี่ยนบ่อยกว่า
14. ใน **BENTO IDE** อ่านบรรทัด 16 `CONFIRM_N = 3` กับบรรทัด 17 `LOOP_MS = 250` แล้วคิดว่าช้าไปกี่วินาที
15. ใน **BENTO IDE** แก้บรรทัด 16 เป็น `CONFIRM_N = 1`
16. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน

<img src="../../slides/img/steps9/s04/play1-4.webp" alt="เลข 13 ป้ายเชื่อทันทีกับยืนยัน 3 รอบ เลข 14 บรรทัด CONFIRM_N เลข 15 บรรทัดที่แก้ เลข 16 ปุ่ม Program to Device" width="720">

*(ภาพ: Emulator)*

17. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
18. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
19. ที่**จอ** ดูป้ายขวาอีกครั้ง ว่าเปลี่ยนบ่อยขึ้นไหม

<img src="../../slides/img/steps9/s04/play1-5.webp" alt="เลข 17 ปุ่ม Replace เลข 18 ปุ่ม OK ใต้ Upload Successful เลข 19 ป้ายขวาหลังแก้" width="720">

*(ภาพ: Emulator)*

**ถ้าไม่เห็นแบบนี้:** บอร์ดมีปัญหา: กด **▶ Run on Emulator** แทน แล้วหมุน กด หรือเขย่าในแผง **HW**

**การสั่นวัดเป็นกี่เท่าของเส้นฐาน** (`aiot-s07-01-imu-vibration-monitor`)

<img src="../../slides/img/ex/aiot-s07-01-imu-vibration-monitor.webp" alt="จอวัดการสั่นเทียบเส้นฐาน" width="640">

1. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
2. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `aiot-s07-01-imu-vibration-monitor`
3. ใน **BENTO IDE** คลิกการ์ด **เฝ้าการสั่นของเครื่องจักร (Vibration monitor)**
4. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง

<img src="../../slides/img/steps9/s04/play2-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" width="720">

5. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
6. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
7. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
8. ที่**บอร์ด** วางนิ่ง ๆ ให้จอเก็บเส้นฐาน 3 หน้าต่างแรก

<img src="../../slides/img/steps9/s04/play2-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 จอเก็บเส้นฐาน" width="720">

*(ภาพ: Emulator)*

9. ที่**บอร์ด** ยกขึ้นแล้วเขย่าเบา ๆ
10. ที่**จอ** ดูเส้น RMS กับตัวเลข **กี่เท่าของเส้นฐาน** ขวามือ
11. ใน **BENTO IDE** เลื่อนไปบรรทัด 12 อ่านกับดักเรื่องเส้นฐาน

<img src="../../slides/img/steps9/s04/play2-3.webp" alt="เลข 9 บอร์ด Eva Kit เลข 10 เส้น RMS และตัวเลขเท่าของเส้นฐาน เลข 11 บรรทัดกับดัก" width="720">

*(ภาพ: Emulator)*

**ควรเห็น** ตัวเลขบอกเป็น "กี่เท่าของเส้นฐาน" ไม่ใช่ค่าดิบ ค่าเฉลี่ยของการสั่นเป็นศูนย์ จึงใช้ RMS

**ถ้าไม่เห็นแบบนี้:** เขย่าก่อนเก็บเส้นฐานเสร็จ เส้นฐานจะสูงจนไม่มีอะไรเกิน รันใหม่แล้วปล่อยนิ่งก่อน บอร์ดมีปัญหา: กด **▶ Run on Emulator** แทน แล้วหมุน กด หรือเขย่าในแผง **HW**

**ช่องกลางของเสียงเด็กร้อง** (`hmi-ai-baby-cry-watch`)

<img src="../../slides/img/dots/s04/baby-cry-lines.webp" alt="การ์ดร้องไห้ บอกคะแนนและเวลาที่ร้อง" width="420">

<img src="../../slides/img/dots/s04/cough-gate-card.webp" alt="การ์ดเสียงไอ ยืนยันที่ 65 เปอร์เซ็นต์" width="420">

สองการ์ดบอกคะแนนกับเกณฑ์ยืนยันคนละบรรทัด: ได้ยินแล้วยังไม่พอ ต้องครบเกณฑ์ก่อนจอจึงตอบใช่

**ทำตาม: ช่องกลางของเสียงเด็กร้อง**

1. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
2. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `hmi-ai-baby-cry-watch`
3. ใน **BENTO IDE** คลิกการ์ด **Smart HMI: เฝ้าฟังเสียงเด็กร้อง**
4. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง

<img src="../../slides/img/steps9/s04/play3-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" width="720">

5. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
6. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
7. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
8. ที่**บอร์ด** เปิดคลิปเสียงเด็กร้องใกล้ไมค์ (ปล่อย `SCENE_IP` ว่างไว้)

<img src="../../slides/img/steps9/s04/play3-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 ไมค์บนบอร์ด" width="720">

9. ที่**จอ** ดูบรรทัด **ร้องมา __ วินาที** กับ **ยังไม่ถึง 20 วินาที**
10. ใน **BENTO IDE** เลื่อนไปบรรทัด 127 หา `ALERT_MS`
11. ใน **BENTO IDE** เลื่อนไปบรรทัด 122 หา `END_MS`
12. ที่**จอ** ทำนาย: ร้อง 10 วินาทีแล้วเงียบ จอควรทำอะไร จด 1 ประโยค

<img src="../../slides/img/steps9/s04/play3-3.webp" alt="เลข 9 บรรทัดเวลาที่ร้อง เลข 10 บรรทัด ALERT_MS เลข 11 บรรทัด END_MS เลข 12 การ์ดสถานะร้องไห้" width="720">

**ควรเห็น** ร้องแล้วแต่ยังไม่นานพอ คือช่องกลาง ยังไม่เตือน เงียบนานพอจึงนับว่าจบรอบร้อง AI ก็มีช่องกลางแบบนี้ คือ "ไม่แน่ใจ"

**ถ้าไม่เห็นแบบนี้:** บอร์ดมีปัญหา: กด **▶ Run on Emulator** แทน

**ทำตาม: สถานะสามแบบของเสียงไอ** (`hmi-ai-cough-monitor`)

1. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
2. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `hmi-ai-cough-monitor`
3. ใน **BENTO IDE** คลิกการ์ด **Smart HMI: เฝ้าฟังเสียงไอ**
4. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง

<img src="../../slides/img/steps9/s04/play4-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" width="720">

5. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
6. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
7. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**

<img src="../../slides/img/steps9/s04/play4-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful" width="720">

8. ใน **BENTO IDE** เลื่อนไปบรรทัด 118 อ่าน `K, N = 3, 5` และบรรทัด 121 `DEF_TH = (40, 65, 30)`
9. ที่**จอ** ดูสถานะมุมซ้ายบน: เงียบ, เหมือนเสียงไอ, ไอ ! แล้วจับคู่กับ ไม่ใช่, ไม่แน่ใจ, ใช่

<img src="../../slides/img/steps9/s04/play4-3.webp" alt="เลข 8 บรรทัด K, N เลข 9 สถานะของการ์ดเสียงไอ" width="720">

**ควรเห็น** "ยืนยันที่ 65%" บนจอคือเกณฑ์ confirm ส่วน `DEF_TH` เป็นค่าสำรอง บอร์ดใช้เกณฑ์ของโมเดลก่อน (`edge_ai.thresholds` บรรทัด 322)

**ถ้าไม่เห็นแบบนี้:** บอร์ดมีปัญหา: กด **▶ Run on Emulator** แทน

### จอแย่ vs จอดี (ก่อนเริ่มกิจกรรม 1)

<img src="../../slides/img/steps/s04/s04-pvg-poor.webp" alt="TERMINAL ของ BENTO IDE พิมพ์ชื่อคลาสอย่างเดียว" width="640"> <img src="../../slides/img/steps/s04/s04-pvg-good.webp" alt="จอ hmi-ai-cough-monitor บน Emulator มีคะแนน เกณฑ์ยืนยัน และสถานะไม่แน่ใจ" width="640">

- **จอแย่:** ฉบับที่พิมพ์ชื่อคลาสอย่างเดียวใน TERMINAL (ระดับ 4 ข้อความ serial) ไม่มีคะแนน ไม่มีเกณฑ์ ไม่เคยบอกว่าไม่แน่ใจ
- **จอดี:** [`hmi-ai-cough-monitor`](https://ide.bentoedge.com/?example=hmi-ai-cough-monitor) บนจอ Eva (ระดับ 2) มีคะแนน มีเกณฑ์ยืนยัน มีช่องกลางที่บอกว่ายังไม่แน่ใจ ตอนปกติจุดเป็นสีเทา สีแดงขึ้นเฉพาะตอนไอ
- **คำถาม:** อันไหนที่โรงงาน/SME ยอมจ่าย เพราะอะไร
- **ลองคิดต่อ (ข้อสันนิษฐาน ไม่ใช่ข้อเท็จจริง):** พยาบาลเชื่อจอ เพราะจอยอมรับเมื่อไม่แน่ใจ เตือนผิดน้อยลง. เห็นด้วยไหม เพราะอะไร
ระดับจอที่ใช้ทั้งคอร์ส: Scene = 1, จอ Eva = 2, หน้าเซนเซอร์ = 3, serial = 4

### กิจกรรม 1 นับเสียงไอด้วยโมเดลในบอร์ด
- **ตัวอย่าง:** [`hmi-ai-cough-monitor`](https://ide.bentoedge.com/?example=hmi-ai-cough-monitor) ใช้จริง: ตึกผู้ป่วยนับเสียงไอรายโซน (ภารกิจ Scene `ai_cough_trend` ตัวอย่างของภารกิจคือ `hmi-healthcare-scene-mid` อ่านและรันใน Emulator เท่านั้น ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10)
- **เป้า:** เห็น AI ในบอร์ดทำงาน และรู้ว่าผลของมันคือ "คลาสกับคะแนน"
- **ทาย:** พูดปกติใกล้ไมค์ ตัวเลข "ครั้ง" จะเดินไหม
- **ทำ:**

1. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
2. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `hmi-ai-cough-monitor`
3. ใน **BENTO IDE** คลิกการ์ด **Smart HMI: เฝ้าฟังเสียงไอ**
4. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง

<img src="../../slides/img/steps9/s04/act1-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" width="720">

5. ใน **BENTO IDE** ดูบรรทัด 1 `SCENE_IP = ""` ปล่อยว่างไว้
6. ใน **BENTO IDE** เลื่อนไปบรรทัด 115 แก้ `CLIENT` ให้ลงท้ายด้วยเลขโต๊ะ
7. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
8. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**

<img src="../../slides/img/steps9/s04/act1-2.webp" alt="เลข 5 บรรทัด SCENE_IP เลข 6 บรรทัด CLIENT เลข 7 ปุ่ม Program to Device เลข 8 ปุ่ม Replace" width="720">

9. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
10. ที่**จอ** รอจนขึ้น **โมเดลบนบอร์ด: Cough Detection** (ราว 15 วินาที)
11. ที่**บอร์ด** ไอใกล้ไมค์ หรือเปิดคลิปเสียงไอ 5 ครั้ง
12. ที่**บอร์ด** พูดปกติใกล้ไมค์ 5 ครั้ง

<img src="../../slides/img/steps9/s04/act1-3.webp" alt="เลข 9 ปุ่ม OK ใต้ Upload Successful เลข 10 ชื่อโมเดลบนบอร์ด เลข 11 ไมค์บนบอร์ด เลข 12 ไมค์บนบอร์ดตอนพูด" width="720">

13. ที่**จอ** จดตัวเลข **ครั้ง** ว่าเดินตอนไอกี่ครั้ง ตอนพูดกี่ครั้ง
14. ใน **BENTO IDE** เลื่อนไปบรรทัด 27 อ่านส่วน `# SECURITY` จดว่าอะไรส่ง อะไรไม่ออกจากบอร์ด

<img src="../../slides/img/steps9/s04/act1-4.webp" alt="เลข 13 ตัวนับครั้ง เลข 14 ส่วน SECURITY" width="720">

<img src="../../slides/img/dots/s04/cough-dots.webp" alt="A หาโมเดลจากชื่อ ไม่ใช้เลขลำดับ จอขึ้นชื่อโมเดล B r['seq'] == S['rseq'] ผลเก่าไม่ถูกนับซ้ำ เลข ครั้ง จึงไม่กระโดด C 'คะแนนไอ %d%%' % p คะแนนของคลาสไอ ไม่ใช่ความดัง" width="640">

A หาโมเดลจากชื่อ ไม่ใช้เลขลำดับ จอขึ้นชื่อโมเดล B `r["seq"] == S["rseq"]` ผลเก่าไม่ถูกนับซ้ำ เลข ครั้ง จึงไม่กระโดด C `"คะแนนไอ %d%%" % p` คะแนนของคลาสไอ ไม่ใช่ความดัง

- **ควรเห็น:** ชื่อโมเดลบนจอ ตัวเลข "ครั้ง" เดินขึ้นตอนไอ ไม่เดินตอนพูดปกติ (หรือจดได้ว่าเดินผิดกี่ครั้ง)
- **ผ่านเมื่อ:** เห็นชื่อโมเดลบนจอ และตอบได้ว่าเสียงจากไมค์ออกจากบอร์ดไหม
- **บอร์ดมีปัญหา:** กด **Run on Emulator** เปิดแผง **EDGE AI** ใต้จอจำลอง กด **Start** ที่ **Audio in** เลือก **Test siren** หรือ **Audio file** ที่โค้ชแจก ผลมาจากแผง EDGE AI (ป้าย จำลอง / SIM)
- **ติดขัด:** จอขึ้น "ไม่พบโมเดล" แปลว่าบอร์ดไม่มีโมเดลชื่อนี้ ให้แจ้งโค้ช

### LVGL ต่อเซนเซอร์: ลูกบิดกับ CAPSENSE

**ลูกบิดขับหน้าปัดวงแหวน** (`aiot-lvgl-sec3-eva-ex02-arc-gauge`)

1. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
2. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `Arc Gauge`
3. ใน **BENTO IDE** คลิกการ์ด **หน้าปัดวงแหวนตามลูกบิด (Arc Gauge, Eva Kit)**
4. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง

<img src="../../slides/img/steps9/s04/lvgl-pot-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" width="720">

5. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
6. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
7. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**

<img src="../../slides/img/steps9/s04/lvgl-pot-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful" width="720">

8. ที่**บอร์ด** หมุนลูกบิด **POTEN**
9. ที่**จอ** ดูส่วนโค้งกับเลขเปอร์เซ็นต์กลางวงขยับตาม

<img src="../../slides/img/steps9/s04/lvgl-pot-3.webp" alt="เลข 8 ลูกบิด POTEN บนบอร์ด เลข 9 วงโค้งและเลขเปอร์เซ็นต์" width="720">

*(ภาพ: Emulator)*

**ควรเห็น** เลข 0 ถึง 100 เปอร์เซ็นต์ตามตำแหน่งลูกบิด

**ถ้าไม่เห็นแบบนี้:** จอไม่ตามลูกบิด กด **Program to Device** ใหม่ บอร์ดมีปัญหา: กด **▶ Run on Emulator** แทน แล้วหมุน กด หรือเขย่าในแผง **HW**

**การแตะขับป้ายและแถบ** (`dash-capsense`)

1. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
2. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `Card Dashboard`
3. ใน **BENTO IDE** คลิกการ์ด **CapSense Card Dashboard**
4. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง

<img src="../../slides/img/steps9/s04/lvgl-caps-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" width="720">

5. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
6. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
7. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
8. ที่**บอร์ด** แตะแผ่นสัมผัส **CAPSENSE** ทีละปุ่ม

<img src="../../slides/img/steps9/s04/lvgl-caps-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 แผ่นสัมผัสสองปุ่ม" width="720">

9. ที่**จอ** ดูป้ายเปลี่ยนจาก **Released** เป็น **TOUCHED**
10. ที่**บอร์ด** เลื่อนนิ้วบนแถบสไลเดอร์
11. ที่**จอ** ดูแถบกับเลข % ขยับ และตัวนับ **Touch Events** เพิ่ม

<img src="../../slides/img/steps9/s04/lvgl-caps-3.webp" alt="เลข 9 ป้ายปุ่มสัมผัส เลข 10 แถบสไลเดอร์ เลข 11 แถบสไลเดอร์และตัวนับ" width="720">

**ควรเห็น** ป้ายปุ่มสองป้าย แถบตำแหน่ง และตัวนับเปลี่ยนตามนิ้ว

**ถ้าไม่เห็นแบบนี้:** ป้ายไม่เปลี่ยนเมื่อแตะ กด **Program to Device** ใหม่ บอร์ดมีปัญหา: กด **▶ Run on Emulator** แทน แล้วหมุน กด หรือเขย่าในแผง **HW**

### กิจกรรม 2 ดูคลื่นเสียงบนจอ: รอบวาดและ ring buffer
- **ตัวอย่าง:** [`aiot-lvgl-sec3-ex14-audio-waveform`](https://ide.bentoedge.com/?example=aiot-lvgl-sec3-ex14-audio-waveform) ใช้จริง: ช่างเห็นว่าไมค์ได้ยินจริงก่อนเชื่อผล AI คลื่นอยู่บนจอเท่านั้น ไม่ออกจากบอร์ด
- **เป้า:** เห็นสายโซ่ ไมค์ (I/O) → Eva Kit → จอของ Eva และอธิบายได้ว่าจอวาดเป็นรอบ กราฟเก็บแค่ N จุดล่าสุด และมีงานเดียวที่แตะ LVGL
- **ทาย:** ถ้าบอร์ดวาดกราฟรอบละ 500 ms แทน 80 ms คลื่นจะยังดูทันเสียงไหม
- **ทำ:**

1. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
2. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ `aiot-lvgl-sec3-ex14-audio-waveform`
3. ใน **BENTO IDE** คลิกการ์ด **รูปคลื่นเสียงจากไมค์ (Audio Waveform)**
4. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง

<img src="../../slides/img/steps9/s04/act2-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" width="720">

5. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
6. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
7. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
8. ที่**บอร์ด** พูดหรือตบมือใกล้ไมค์

<img src="../../slides/img/steps9/s04/act2-2.webp" alt="เลข 5 ปุ่ม Program to Device เลข 6 ปุ่ม Replace เลข 7 ปุ่ม OK ใต้ Upload Successful เลข 8 ไมค์บนบอร์ด" width="720">

9. ที่**จอ** ดูคลื่นกับแถบ **Level** ตอนเงียบเทียบตอนดัง
10. ที่**จอ** แตะปุ่ม **Pause**
11. ใน **BENTO IDE** เลื่อนไปบรรทัด 108 อ่าน `ch.prop(ui.PROP_CHART_POINTS, N)` (กราฟเก็บ 128 จุด)
12. ใน **BENTO IDE** เลื่อนไปบรรทัด 86 อ่าน `ch.set_next(0, MID + d)` (จุดใหม่เข้า จุดเก่าหลุด)

<img src="../../slides/img/steps9/s04/act2-3.webp" alt="เลข 9 คลื่นและแถบ Level บนจอ (BENTO Emulator) เลข 10 ปุ่ม Pause บนจอ เลข 11 บรรทัดจำนวนจุดกราฟ เลข 12 บรรทัดใส่จุดใหม่" width="720">

13. ใน **BENTO IDE** แก้บรรทัด 52 `LOOP_MS = 80` เป็น 500
14. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
15. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**

<img src="../../slides/img/steps9/s04/act2-4.webp" alt="เลข 13 บรรทัด LOOP_MS เลข 14 ปุ่ม Program to Device เลข 15 ปุ่ม Replace" width="720">

16. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
17. ที่**จอ** เทียบความลื่นของคลื่นกับรอบ 80 ms

<img src="../../slides/img/steps9/s04/act2-5.webp" alt="เลข 16 ปุ่ม OK ใต้ Upload Successful เลข 17 กราฟคลื่นบนจอ ใช้เป็นจุดดูเทียบความลื่น (BENTO Emulator)" width="720">

- **ควรเห็น:** จุดใหม่ดันจุดเก่าออก รอบ 500 ms คลื่นกระตุกตามเสียงไม่ทัน รอบ 80 ms ลื่นกว่า
- **ผ่านเมื่อ:** อธิบายได้ 2 ประโยค ว่า ring buffer คืออะไร และทำไม `LOOP_MS` เปลี่ยนความลื่นของจอ
- **ทำไมมีงานเดียวที่แตะจอ:** LVGL ไม่ปลอดภัยเมื่อหลายงานเรียกพร้อมกัน โมดูล `ui` บน CM33 จึงแค่ฝากคำสั่งเข้าคิว (IPC) ให้งานวาดจอบน CM55 ซึ่งเป็นงานเดียวที่เรียก LVGL ทีมที่ทำเฟิร์มแวร์เคยเจอบอร์ดค้าง (HardFault) เพราะสร้าง widget จากงานอื่น โมดูล `ui` ไม่มี style, flex/grid, lv_timer และการเลือกฟอนต์ วันนี้รู้เป็นแนวคิด
- **ติดขัด:** เส้นแบนนิ่ง แปลว่ายังไม่มีเสียงเข้า เลื่อนลูกบิดให้เกินครึ่ง ตัวอย่างหยุดเองเมื่อครบ 2 นาที (`RUN_MS`) กด Program to Device (หรือ Run on Emulator) ใหม่

### กิจกรรม 3 วัดประตูความมั่นใจด้วยตัวเลข: ใช่ ไม่แน่ใจ ไม่ใช่
- **ตัวอย่าง:** [`s04_confidence_gate.py`](examples/s04_confidence_gate.py) (ไฟล์ของคอร์ส) ใช้จริง: ก่อนให้ AI เตือนคน ต้องรู้ว่ามันเตือนผิดกี่ครั้งใน 10 ครั้ง
- **เป้า:** ทดสอบ AI ด้วยตัวเลข และเห็นว่าการยืนยันหลายรอบทำให้ตอบช้าลง
- **ทาย:** เปลี่ยนจาก K, N = 3, 5 เป็น 1, 1 แล้วเตือนผิดใน 10 ครั้งจะเพิ่มกี่ครั้ง เขียนตัวเลขไว้ก่อนวัด
- **ทำ:**

**ก. คัดลอกไฟล์ของคอร์ส**

1. ใน **Chrome** เปิดลิงก์ [`s04_confidence_gate.py`](https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s04-eva-edge-ai/examples/s04_confidence_gate.py) บน GitHub
2. ใน **Chrome** กดไอคอน **Copy raw file** ข้างปุ่ม Raw
3. ใน **BENTO IDE** กดแท็บ **Python**
4. ใน **BENTO IDE** คลิกในตัวแก้โค้ด

<img src="../../slides/img/steps9/s04/copy-1.webp" alt="เลข 1 หัวไฟล์บน GitHub เลข 2 ไอคอน Copy raw file เลข 3 แท็บ Python เลข 4 พื้นที่ตัวแก้โค้ด" width="720">

5. ใน **BENTO IDE** กด Ctrl+A (Mac ⌘A) เลือกโค้ดเดิมทั้งหมด
6. ใน **BENTO IDE** กด Ctrl+V (Mac ⌘V) วางทับ

<img src="../../slides/img/steps9/s04/copy-2.webp" alt="เลข 5 โค้ดเดิมในตัวแก้ เลข 6 บรรทัดแรกหลังวาง" width="720">

**ควรเห็น** บรรทัด 1 ขึ้น `# s04_confidence_gate.py` (ถ้าไฟล์นี้อยู่ใน IDE แล้ว ข้ามขั้นชุดนี้)

**ข. วัดด้วยตัวเลข**

1. ใน **BENTO IDE** แก้บรรทัด 26 `DEVICE_ID = "eva-00"` เป็นเลขโต๊ะ
2. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
3. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
4. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**

<img src="../../slides/img/steps9/s04/act3-1.webp" alt="เลข 1 บรรทัด DEVICE_ID เลข 2 ปุ่ม Program to Device เลข 3 ปุ่ม Replace เลข 4 ปุ่ม OK ใต้ Upload Successful" width="720">

5. ที่**จอ** ดูหัวจอ **ประตูความมั่นใจของ AI** กับช่อง **AI ตอบว่า**
6. ที่**จอ** แตะปุ่ม **Console** สีเขียวมุมขวาล่าง ดูบรรทัด "บอร์ดนี้มีโมเดล _ ตัว" กับรายชื่อ
7. ใน **BENTO IDE** ถ้าชื่อโมเดลไม่ตรง แก้ `WANT` บรรทัด 29–30 ให้ตรงที่เห็น คงไว้สองบรรทัด แล้วส่งใหม่
8. ที่**บอร์ด** ทำเหตุการณ์จริง (เช่นไอ) 10 ครั้ง เว้นครั้งละ 3 วินาที จดคำตอบลงตาราง

<img src="../../slides/img/steps9/s04/act3-2.webp" alt="เลข 5 หัวจอและช่องคำตอบ เลข 6 ปุ่ม Console สีเขียวบนจอประตูความมั่นใจ (ภาพจาก Emulator) เลข 7 บรรทัด WANT เลข 8 ไมค์บนบอร์ด" width="720">

9. ที่**บอร์ด** ทำสิ่งที่ไม่ใช่เหตุการณ์ (พูด ตบมือ เคาะโต๊ะ) 10 ครั้ง จดคำตอบ
10. ใน **BENTO IDE** แก้บรรทัด 31 เป็น `K, N = 1, 1`
11. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
12. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**

<img src="../../slides/img/steps9/s04/act3-3.webp" alt="เลข 9 ตัวนับคำตอบ เลข 10 บรรทัด K, N เลข 11 ปุ่ม Program to Device เลข 12 ปุ่ม Replace" width="720">

13. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
14. ที่**บอร์ด** ทดสอบ 10 + 10 ครั้งซ้ำ จดแถว K, N = 1, 1
15. ที่**จอ** ดูแถว **ออกจากบอร์ด:** (บรรทัดเดียวกับใน TERMINAL ทุก 3 วินาที)

<img src="../../slides/img/steps9/s04/act3-4.webp" alt="เลข 13 ปุ่ม OK ใต้ Upload Successful เลข 14 ไมค์บนบอร์ด และบรรทัด K และ N เลข 15 แถวออกจากบอร์ด" width="720">

  | K, N | เหตุการณ์จริง 10 ครั้ง: ใช่ / ไม่แน่ใจ / ไม่ใช่ | ไม่ใช่เหตุการณ์ 10 ครั้ง: ใช่ / ไม่แน่ใจ / ไม่ใช่ |
  |---|---|---|
  | 3, 5 | __ / __ / __ | __ / __ / __ |
  | 1, 1 | __ / __ / __ | __ / __ / __ |

<img src="../../slides/img/dots/s04/gate-verdict.webp" alt="A for p in history: นับคะแนนใน N ผลล่าสุด จอบอก K=3 N=5 B if hits >= K: ช่อง AI ตอบว่า จึงเป็น ใช่ C return UNSURE นับแยกในบรรทัด ใช่ / ไม่แน่ใจ / ไม่ใช่" width="472">

A `for p in history:` นับคะแนนใน N ผลล่าสุด จอบอก K=3 N=5 B `if hits >= K:` ช่อง AI ตอบว่า จึงเป็น ใช่ C `return UNSURE` นับแยกในบรรทัด ใช่ / ไม่แน่ใจ / ไม่ใช่

- **ควรเห็น:** ตัวนับ ใช่ / ไม่แน่ใจ / ไม่ใช่ ขึ้นตามคำตอบ และแถว "ออกจากบอร์ด: {...}" บนจอ
- **ผ่านเมื่อ:** ตารางครบด้วยเลขที่เห็นจริง และบอกได้ว่าจำนวนครั้งที่ไม่ใช่เหตุการณ์แต่ตอบใช่ เปลี่ยนไปเท่าไรเมื่อเปลี่ยน K, N
- **บอร์ดมีปัญหา:** ใช้ Emulator จดตารางเหมือนกัน ผลเป็นผลจำลอง เขียนกำกับ "จำลอง" ท้ายตาราง
- **ติดขัด:** ทดสอบติดกันเร็วไป ให้เว้นครั้งละ 3 วินาทีจนคำตอบกลับเป็น "ไม่ใช่" ก่อนครั้งถัดไป

### กิจกรรม 4 ปรับ AI ให้เข้ากับหน้างานของฉัน
- **ตัวอย่าง:** เลือก 1 แถว ใช้จริง: จอเฝ้าห้องเด็กเตือนพ่อแม่ (Scene `ai_baby_cry` ใช้ตัวอย่างชื่อ `hmi-living-scene-mid` อ่านและรันใน Emulator เท่านั้น ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10) หรือจอเฝ้าไอรายโซน (ภารกิจ Scene `ai_cough_trend` ตัวอย่างของภารกิจคือ `hmi-healthcare-scene-mid` อ่านและรันใน Emulator เท่านั้น ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10)
- **เป้า:** เปลี่ยนตัวเลขหนึ่งตัวในโปรแกรม AI ด้วยเหตุผลจากหน้างานจริงในบทสัมภาษณ์ และชี้ได้ว่าอะไรออกจากบอร์ด
- **ทำเอง (คำใบ้):**
- [`hmi-ai-cough-monitor`](https://ide.bentoedge.com/?example=hmi-ai-cough-monitor) บรรทัด 125 ค่า `ALERT_N, ALERT_MS` คือไอกี่ครั้งในกี่ ms จึงเตือน
- [`hmi-ai-baby-cry-watch`](https://ide.bentoedge.com/?example=hmi-ai-baby-cry-watch) บรรทัด 127 ค่า `ALERT_MS` คือร้องต่อเนื่องนานเกินกี่ ms จึงเตือน และบรรทัด 122 `END_MS` คือเงียบนานเท่าไรจึงนับว่าจบรอบร้อง
- [`hmi-ai-gesture-lamp`](https://ide.bentoedge.com/?example=hmi-ai-gesture-lamp) บรรทัด 119 ค่า `K, N`

1. ใน **BENTO IDE** กด **Examples** ที่แถวปุ่มที่สอง (แท็บเดิมที่ต่อบอร์ดอยู่)
2. ใน **BENTO IDE** ช่อง **Search examples...** พิมพ์ id ของแถวที่เลือกจากตาราง
3. ใน **BENTO IDE** คลิกการ์ดของตัวอย่างนั้น
4. ใน **BENTO IDE** หน้าตัวอย่าง กด **Open in Python** มุมขวาล่าง

<img src="../../slides/img/steps9/s04/act4-1.webp" alt="เลข 1 ปุ่ม Examples เลข 2 ช่อง Search examples เลข 3 การ์ดของตัวอย่าง เลข 4 ปุ่ม Open in Python" width="720">

5. ใน **BENTO IDE** แถวเสียงไอ: แก้บรรทัด 125 `ALERT_N, ALERT_MS` (ทำเฉพาะแถวที่เลือก)
6. ใน **BENTO IDE** แถวเด็กร้อง: แก้บรรทัด 127 `ALERT_MS` หรือบรรทัด 122 `END_MS`
7. ใน **BENTO IDE** แถวท่าทาง: แก้บรรทัด 119 `K, N = 3, 5`
8. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน

<img src="../../slides/img/steps9/s04/act4-2.webp" alt="เลข 5 บรรทัด ALERT_N เลข 6 บรรทัด ALERT_MS เลข 7 บรรทัด K, N เลข 8 ปุ่ม Program to Device" width="720">

9. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
10. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**
11. ที่**จอ** ดูว่าพฤติกรรมเปลี่ยนตามเลขที่แก้ จดเหตุผลจากหน้างาน 1 ประโยค
12. ใน **BENTO IDE** แถวเสียงไอบรรทัด 169 หา `ai_payload()` (แถวอื่นดูใน OUTLINE) จดทุกช่องที่ส่งออก

<img src="../../slides/img/steps9/s04/act4-3.webp" alt="เลข 9 ปุ่ม Replace เลข 10 ปุ่ม OK ใต้ Upload Successful เลข 11 จอตัวอย่างหลังแก้ เลข 12 ฟังก์ชัน ai_payload" width="720">

<img src="../../slides/img/dots/s04/farm-ai-mark.webp" alt="A 'm': [mid] มีแค่รหัสโมเดล B 'e': [[...]] มีแค่ตัวเลข ไม่มีเสียง ไม่มีชื่อคน (ข้อมูลจำลองของ Scene ฟาร์ม รูปแบบเดียวกับ ai_payload())" width="467">

A `"m": [mid]` มีแค่รหัสโมเดล B `"e": [[...]]` มีแค่ตัวเลข ไม่มีเสียง ไม่มีชื่อคน (ข้อมูลจำลองของ Scene ฟาร์ม รูปแบบเดียวกับ `ai_payload()`)

- **ควรเห็น:** พฤติกรรมบนจอเปลี่ยนตามตัวเลขที่แก้ (เด็กร้อง: แถบแดงขึ้นเมื่อร้องเกิน `ALERT_MS` = 20 วินาที)
- **ผ่านเมื่อ:** เล่าเหตุผล 1 ประโยคที่อ้างหน้างานจริง และชี้ใน `ai_payload()` ได้ว่าไม่มีเสียงหรือค่าดิบในข้อความ
- **บอร์ดมีปัญหา:** ข้อ 3 บน Emulator ทำได้ทั้งหมด ผลเป็นผลจำลอง
- **ติดขัด:** คิดเหตุผลไม่ออก ให้ถามตัวเองว่า "ถ้าเตือนบ่อยไป คนหน้างานจะทำอะไร"

### งานรวม: สร้าง AI ที่ตอบว่าไม่แน่ใจได้ ให้หน้างานฉัน (ระดับ 5)
- **ตัวอย่าง:** [`s04_confidence_gate.py`](examples/s04_confidence_gate.py) + ไฟ LED ใช้จริง: อุปกรณ์หน้างานของฉัน ใช่ = เตือน ไม่แน่ใจ = ให้คนไปดู ไม่ใช่ = เงียบ
- **เป้า:** ทำอุปกรณ์ภาคสนามที่ใช้ AI ในบอร์ดตัดสินสามทาง มีตัวเลขทดสอบยืนยัน และรันบนบอร์ดเมื่อบอร์ดพร้อม
- **ทำ:** ใช้ [`s04_confidence_gate.py`](examples/s04_confidence_gate.py) จากกิจกรรม 3 (คืนเป็น `K, N = 3, 5` ก่อน) แบบไฟมาจาก [`s03_field_watch.py`](../s03-eva-sense/examples/s03_field_watch.py) ของคาบ 3 ขั้น 2 และ 3 เติมโค้ดเจ็ดที่ตามตารางนี้ ทำ ก ถึง ช ตามลำดับ ซึ่งไล่จากล่างขึ้นบน เลขบรรทัดจะได้ไม่เลื่อน

  | ลำดับ | ที่ไหน | ทำอะไร |
  |---|---|---|
  | ก | ใต้บรรทัด 214 `pass` | เติมสองบรรทัดดับไฟ ย่อหน้าเท่ากับ `try:` บรรทัด 211 (โค้ด ก) |
  | ข | ใต้บรรทัด 202 `draw(pct, verdict, counts, last_line)` | เติม `show_leds(verdict, (now // 1000) % 2 == 0)` ย่อหน้าเท่ากัน |
  | ค | บรรทัด 197 `lcd.print(WORD[verdict], "->", WORD[new], pct, "%")` | เติม `, action(new)` ก่อนวงเล็บปิด ลิ้นชัก Console จะบอกว่าหน้างานต้องทำอะไร |
  | ง | ใต้บรรทัด 110 (บรรทัดว่างใต้ `gate()`) | เติมฟังก์ชัน `action()` (โค้ด ง) |
  | จ | ใต้บรรทัด 94 (บรรทัดว่างใต้ `read_result()`) | เติมฟังก์ชัน `show_leds()` (โค้ด จ) |
  | ฉ | ใต้บรรทัด 45 `WORD_COL = ...` | เติม `LED_OK, LED_WARN, LED_ALERT = 1, 2, 0` (ดัชนีไฟชุดเดียวกับ s03_field_watch.py บรรทัด 32) |
  | ช | บรรทัด 19 `import time, json, ui, lcd` | เติม `, gpio` ท้ายบรรทัด |

  ```python
  # โค้ด ก (ย่อหน้า 8 ช่อง เท่ากับ try: บรรทัด 211)
          for n in (LED_OK, LED_WARN, LED_ALERT):
              gpio.led(n).off()

  # โค้ด ง
  def action(verdict):
      # หน้างานของฉันทำอะไรกับแต่ละคำตอบ (แก้ข้อความให้ตรงหน้างาน)
      if verdict == YES:
          return "เตือน"
      if verdict == UNSURE:
          return "ให้คนไปดู"
      return "เงียบ"

  # โค้ด จ
  def show_leds(verdict, blink_on):
      # ใช่ = ไฟเตือนติด / ไม่แน่ใจ = อีกดวงกะพริบช้า / ไม่ใช่ = ดับหมด
      for n in (LED_OK, LED_WARN, LED_ALERT):
          gpio.led(n).off()
      if verdict == YES:
          gpio.led(LED_ALERT).on()
      elif verdict == UNSURE and blink_on:
          gpio.led(LED_WARN).on()
  ```

1. ใน **BENTO IDE** (ก) ใต้บรรทัด 214 `pass` เติมสองบรรทัดดับไฟ (โค้ด ก)
2. ใน **BENTO IDE** (ข) ใต้บรรทัด 202 เติม `show_leds(verdict, (now // 1000) % 2 == 0)`
3. ใน **BENTO IDE** (ค) บรรทัด 197 เติม `, action(new)` ก่อนวงเล็บปิด
4. ใน **BENTO IDE** (ง) ใต้บรรทัด 110 เติมฟังก์ชัน `action()` (โค้ด ง)

<img src="../../slides/img/steps9/s04/total-1.webp" alt="เลข 1 บรรทัด pass เลข 2 บรรทัด draw เลข 3 บรรทัด lcd.print เลข 4 บรรทัดว่างใต้ gate" width="720">

5. ใน **BENTO IDE** (จ) ใต้บรรทัด 94 เติมฟังก์ชัน `show_leds()` (โค้ด จ)
6. ใน **BENTO IDE** (ฉ) ใต้บรรทัด 45 เติม `LED_OK, LED_WARN, LED_ALERT = 1, 2, 0`
7. ใน **BENTO IDE** (ช) บรรทัด 19 เติม `, gpio` ท้ายบรรทัด
8. ใน **BENTO IDE** แก้ `WANT` (เดิมบรรทัด 29–30) เป็นโมเดลที่ตรงหน้างาน คงไว้สองบรรทัด

<img src="../../slides/img/steps9/s04/total-2.webp" alt="เลข 5 บรรทัดว่างใต้ read_result เลข 6 บรรทัด WORD_COL เลข 7 บรรทัด import เลข 8 บรรทัด WANT" width="720">

9. ใน **BENTO IDE** แก้ข้อความใน `action()` ว่า "ไม่แน่ใจ" ที่หน้างานต้องทำอะไร
10. ใน **BENTO IDE** กด **Program to Device** มุมซ้ายบน
11. ใน **BENTO IDE** ถ้าถาม **Replace … on the board?** กด **Replace**
12. ใน **BENTO IDE** รอ **Upload Successful** แล้วกด **OK**

<img src="../../slides/img/steps9/s04/total-3.webp" alt="เลข 9 ตำแหน่งฟังก์ชัน action เลข 10 ปุ่ม Program to Device เลข 11 ปุ่ม Replace เลข 12 ปุ่ม OK ใต้ Upload Successful" width="720">

13. ที่**บอร์ด** ทดสอบ 20 ครั้ง (เหตุการณ์จริง 10 ไม่ใช่เหตุการณ์ 10) ดูไฟ 3 แบบ แล้วตัดสินว่าจะใช้ K, N เท่าไร
14. ที่**จอ** คำนวณว่า K, N ที่จะใช้ทำให้ตอบช้าลงอย่างน้อยกี่ ms (K × `POLL_MS`)
15. ที่**จอ** อ่านแถว **ออกจากบอร์ด:** แล้วเขียน "สิ่งที่ออกจากบอร์ดคือ ___ สิ่งที่ไม่ออกคือ ___"

<img src="../../slides/img/steps9/s04/total-4.webp" alt="เลข 13 ไมค์บนบอร์ด เลข 14 บรรทัด K และ N เลข 15 แถวออกจากบอร์ด" width="720">

<img src="../../slides/img/dots/s04/gate-k.webp" alt="A K, N = 3, 5 ท้ายบรรทัดบนจอ B lbl_word.text(WORD[verdict]) คำเดียวกับที่ action(verdict) ของเราจะรับไป" width="472">

A `K, N = 3, 5` ท้ายบรรทัดบนจอ B `lbl_word.text(WORD[verdict])` คำเดียวกับที่ `action(verdict)` ของเราจะรับไป

- **ควรเห็น:** ไฟ 3 แบบบนบอร์ดแสดง 3 คำตอบ และ Emulator ไม่ขึ้น error
- **ผ่านเมื่อ:** ครบ 4 อย่าง ① ไฟแสดง 3 คำตอบถูก (ดูบนบอร์ดเมื่อพร้อม) ② ตาราง 20 ครั้งมีเลขที่เห็นจริง ③ เลือก K, N พร้อมเหตุผลและเวลาที่ช้าลง 1 ประโยค ④ บรรทัดความเป็นส่วนตัวตรงกับ `summary()` ในโค้ด
- **บอร์ดมีปัญหา:** ทำข้อ 1 ถึง 4, 6 และ 7 บน Emulator ผลเป็นผลจำลอง เขียนกำกับ "จำลอง" ไฟ LED ดูได้เมื่อมีบอร์ด
- **ติดขัด:** คำนวณเวลาที่ช้าลงไม่ออก ใช้ K × เวลาระหว่างผลของโมเดล ซึ่งอย่างน้อยคือ K × `POLL_MS`

### ด่านของคาบ (โค้ชติ๊ก 3 ข้อ)
- [ ] **ด่าน 0** (10 นาทีแรกของงานลงมือ): จอ `hmi-ai-cough-monitor` บน Emulator ขึ้น "โมเดลบนบอร์ด: Cough Detection" และชี้ได้ว่าตัวเลขไหนคือคะแนน
- [ ] **กิจกรรม 3:** ตาราง K, N สองแถวมีเลขที่เห็นจริงครบ และบอกได้ว่า "เตือนผิด" เปลี่ยนไปกี่ครั้งเมื่อเปลี่ยน K, N
- [ ] **งานรวม:** บอกได้ว่า "ไม่แน่ใจ" ที่หน้างานตัวเองทำอะไร และชี้ใน `ai_payload()` หรือ `summary()` ว่าออกจากบอร์ดแค่คลาสกับคะแนน

<img src="../../slides/img/dots/s04/gate-screen.webp" alt="จอประตูความมั่นใจที่โค้ชใช้ตรวจ" width="472">

**แฟ้มหลักฐาน 3 ชิ้น:** ภาพจอ (Emulator หรือบอร์ด) ที่ขึ้นคำตอบสามทาง, บรรทัดที่แก้, คำอธิบาย 2 บรรทัดว่าแก้ทำไม

**ไปต่อ 1 ข้อ:** โค้ชเขียน 1 บรรทัดในแฟ้มหลักฐาน

### ผสมจริง + จำลอง (ถามไว้ก่อน): เลือกอุปกรณ์ใน Scene ที่คำตอบของ AI จะแทนได้
- **เป้า:** ตั้งคำถามที่จะใช้ในคาบ 11 และ 13
- **ทำ:** เปิด Scene ระบบของสายตัวเอง เลือก 1 อุปกรณ์ที่ผลของ AI (คลาสกับคะแนน) อาจมาแทนหรือไปสั่งได้ จดว่าแทนอะไร และสั่งอะไร
- **ผ่านเมื่อ:** เขียนได้ 1 บรรทัด และบอกได้ว่าถ้า AI ตอบ "ไม่แน่ใจ" อุปกรณ์นั้นควรทำอะไร
- **อ่านต่อ:** [ผสมจริง + จำลอง](../../tracks/HYBRID_th.md)

### สนามของฉัน: หาว่า AI ช่วยภารกิจของฉันตรงไหน
- **เป้า:** เห็นว่าผล AI ในบอร์ดเข้าไปอยู่ในการตัดสินของหน้างานอย่างไร
- **ทำ:** ในตัวอย่างของกลุ่ม หาฟังก์ชันที่ขึ้นต้นด้วย `on_ai_` ในแผง **OUTLINE** ถ้ามี อ่านว่าผล AI แบบไหนทำให้เตือน เช่นใน `hmi-farm-scene-mid` (ของ Dev Kit ค้นบน Eva Kit ไม่เจอ เปิดอ่านด้วยลิงก์ใน Emulator) ฟังก์ชัน `on_ai_pump_advisory()` เตือนเมื่อโมเดล `pump_health` ตอบ `Anomaly` และความมั่นใจถึงเกณฑ์ `PUMP_PCT` ซึ่งเป็นคำตอบของภารกิจ **AI เตือนว่าปั๊มผิดปกติ แต่ไม่หยุดปั๊มเอง** ถ้าไม่มี เขียนว่าโมเดลของวันนี้ช่วยภารกิจของฉันตรงไหน และประตูความมั่นใจควรตั้งเท่าไร วิธีทำทีละขั้นและตารางกลุ่มอยู่ในหน้า [สนามของฉัน](../../tracks/MY_SCENE_th.md)

  <img src="../../slides/img/course/myscene-s04-code.webp" alt="BENTO IDE ตัวอย่าง hmi-farm-scene-mid A on_ai_pump_advisory ในแผง OUTLINE B ตัวฟังก์ชันที่ตรวจ model pump_health class Anomaly และ PUMP_PCT" width="640">

  <img src="../../slides/img/course/myscene-s04-mission.webp" alt="BENTO Scene ฟาร์มผัก แท็บภารกิจ A ภารกิจ AI เตือนว่าปั๊มผิดปกติ แต่ไม่หยุดปั๊มเอง เริ่มด้วย ปั๊มบูสเตอร์เกิดคาวิเทชัน 2 ข้อ" width="640">

  <img src="../../slides/img/dots/s04/myscene-mission.webp" alt="แถวภารกิจ AI เตือนปั๊มผิดปกติ" width="640">

  *ภาพจาก BENTO IDE และ BENTO Scene 0.7.4 ฟาร์มผัก A ฟังก์ชันใน OUTLINE B เงื่อนไขของผล AI และในแท็บภารกิจ A ภารกิจที่ฟังก์ชันนี้ตอบ*

- **ผ่านเมื่อ:** คำอธิบาย 3 ประโยค เชื่อมผล AI กับภารกิจ และค่าความมั่นใจที่เลือก
- **ทางแยก AI หรือ IoT:** เขียน 1 บรรทัดว่าภารกิจของฉันใช้ AI ในบอร์ด หรือส่งค่าออกเน็ต (คาบ 5 [`aiot-s10-03-connect-and-publish`](https://ide.bentoedge.com/?example=aiot-s10-03-connect-and-publish)) คาบ 13 ผล AI ของวันนี้จะเป็น 1 ใน 4 ชิ้นของ MVP
- **ติดขัด:** Emulator ยังขึ้น SIM แปลว่าเบราว์เซอร์นี้ยังไม่ได้จับคู่กับ Scene ของกลุ่ม หรือยังไม่ได้กด Allow ใน Chrome ถ้าจับคู่ครั้งล่าสุดไม่ใช่ระบบนี้: ถ้า Scene แชร์ให้บอร์ดอยู่แล้ว ไม่ต้องเปลี่ยนการเชื่อมต่อ จับคู่ได้เลย ถ้ายังไม่แชร์ ให้ตั้งเป็น **เครื่องนี้เท่านั้น** ก่อน › กด **จับคู่ BENTO IDE** › ปล่อย `SCENE_IP` ว่าง (ขั้นเต็มอยู่ในคาบ 1 กิจกรรม 1 · Scene ต้องเปิดระบบตรงกับตัวอย่าง) แล้วกด Run on Emulator ใหม่

### ความสามารถเพิ่มเติม (ไม่บังคับ) สำหรับคนที่ทำเสร็จก่อน
- **เพิ่มเติม A ฟังเครื่องจักรสั่นผิดปกติ (สายโรงงาน):** ใช้จริง: โรงงานเตือนให้ซ่อม (Scene `ai_motor_advisory` ใช้ตัวอย่างชื่อ `hmi-industry-scene-mid` อ่านและรันใน Emulator เท่านั้น ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10) ติดตั้งโมเดล Anomalous Vibration ตามหัวข้อ "ติดตั้งโมเดลจาก Local Edge AI Store" แล้วรัน [`hmi-ai-machine-vibration`](https://ide.bentoedge.com/?example=hmi-ai-machine-vibration) (ตั้ง `BUILTIN = False` บรรทัด 120 จึงต้องมีโมเดลจาก Store บนบอร์ด) ติดบอร์ดบนพัดลมตั้งโต๊ะ

  <img src="../../slides/img/ex/hmi-ai-machine-vibration.webp" alt="จอสุขภาพเครื่องจักรจากการสั่น" width="640">

  - **ควรเห็น:** คะแนนผิดปกติต่างกันชัดระหว่างพัดลมปกติกับพัดลมที่ติดเทปถ่วงใบพัดข้างเดียว
  - **บอร์ดมีปัญหา:** กด **Run on Emulator** ดูจอ "โมเดล AnomalousVibration ทำงานอยู่" ผลเป็นผลจำลอง
- **เพิ่มเติม B ลองต่อเอง: เด็กร้องนานแค่ไหน:** ใช้จริง: เตือนพ่อแม่เมื่อเด็กร้องนาน (Scene `ai_baby_cry` ใช้ตัวอย่างชื่อ `hmi-living-scene-mid` อ่านและรันใน Emulator เท่านั้น ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10) ส่ง [`hmi-ai-baby-cry-watch`](https://ide.bentoedge.com/?example=hmi-ai-baby-cry-watch) ลงบอร์ด เปิดคลิปเสียงเด็กร้องที่เตรียมไว้ (ข้อ 3) ต่อเนื่อง 25 วินาที

  <img src="../../slides/img/ex/hmi-ai-baby-cry-watch.webp" alt="จอเฝ้าฟังเสียงเด็กร้อง" width="640">

  - **ควรเห็น:** แถบแดงขึ้นหลังร้องเกิน 20 วินาที แตะ "รับทราบ" แล้วปิด และเล่าได้ว่าทำไม "รับทราบ" ไม่เท่ากับ "หายแล้ว"
  - **บอร์ดมีปัญหา:** กด **Run on Emulator** ดูบรรทัด "ร้องมา __ วินาที"

**เพิ่มเติม C วาดวงในอากาศเพื่อเปิดไฟ:** ใช้จริง: สั่งโคมไฟโดยไม่ต้องแตะ ไฟในตัวอย่างอยู่บนจอ เปิด [`hmi-ai-gesture-lamp`](https://ide.bentoedge.com/?example=hmi-ai-gesture-lamp)

<img src="../../slides/img/ex/hmi-ai-gesture-lamp.webp" alt="จอไฟควบคุมด้วยท่าทาง" width="640">

1. แก้บรรทัด 116 `CLIENT` ลงท้ายเลขโต๊ะ
2. กด **Program to Device** รอจนจอบอร์ดขึ้น "โมเดลบนบอร์ด: Motion Detection" (บอร์ดมีปัญหา: กด **Run on Emulator**)
3. ถือบอร์ด (ระวังสาย USB) วาดวงในอากาศ 1 รอบ ดูไฟบนจอสลับ
4. เขย่าบอร์ด 5 วินาที ไฟต้องไม่สลับ แล้ววางนิ่ง 10 วินาที
- **ควรเห็น:** วาดวง 1 รอบ ไฟบนจอสลับ 1 ครั้ง ตัวนับเดินขึ้น เขย่าแล้วไฟไม่สลับ วาดวง 3 ครั้ง ไฟสลับ 3 ครั้ง
- **บอร์ดมีปัญหา:** ใน Emulator แตะปุ่ม "สลับไฟ (แตะ)" บนจอ ไฟเปิดปิดด้วยมือ (ไม่นับเป็นท่า) แล้วดูผลท่าจากแผง **EDGE AI** (จำลอง / SIM)
- **ติดขัด:** วาดวงแล้วไฟไม่สลับ ให้วาดช้า ๆ ใหญ่ ๆ ประมาณ 1 วินาทีต่อรอบ

## 5. Design Thinking สัปดาห์นี้

ขั้น **Empathize → สรุปสิ่งที่ได้ยิน** ใช้ใบงาน `design-thinking/dt-1-empathize_th.md`

- ถอดบทสัมภาษณ์ลงแผนที่ความรู้สึก (empathy map) 4 ช่อง: พูด (จดคำพูดจริง), คิด, ทำ และรู้สึก
- วงกลม 1 ช่วงเวลาที่คนหน้างาน "รู้ช้า" หรือ "ต้องเดินไปดูเอง" ช่วงนี้จะใช้ต่อในคาบ 5 (Define)
- คำถามของคาบนี้: **ถ้ามี AI ช่วยฟังเสียงหรือจับการเคลื่อนไหวแทน คนหน้างานยอมให้ข้อมูลอะไรออกจากหน้างานบ้าง และไม่ยอมอะไร?**
- ไม่จดชื่อ เบอร์ หรือข้อมูลที่ระบุตัวคนได้

## 6. คลิปประจำสัปดาห์ (ส่งก่อนคาบถัดไป)

**คลิปความรู้** คาบนี้ตั้งอยู่บนหลักการตัดสินด้วย AI ในบอร์ด คือคะแนน ความมั่นใจ การทดสอบด้วยตัวเลข และความเป็นส่วนตัว ซึ่งต้องเข้าใจก่อนใช้กับหน้างานจริง

โค้ชสุ่มหัวข้อให้คุณ 1 ข้อจากตารางนี้ แล้วประกาศผลให้ทั้งห้อง รวมคุณ 3–4 คนจะได้หัวข้อเดียวกัน แต่ละคนยกตัวอย่างจากหน้างานของตัวเอง คลิปจึงไม่ซ้ำกัน

| หัวข้อ | อธิบายอะไร | อ่านที่ |
|---|---|---|
| **a1** AI ในบอร์ดตอบเป็นคลาสกับคะแนน | โมเดลในบอร์ดส่งอะไรออกมาทุกรอบ คะแนนต่างจากความดังอย่างไร และทำไมคะแนนสูงครั้งเดียวยังไม่ใช่เหตุการณ์ | สไลด์ "หัวใจของโค้ด: เรียกโมเดลในบอร์ด สี่คำสั่ง" และ `hmi-ai-cough-monitor` |
| **a2** ประตูความมั่นใจ: ใช่ ไม่แน่ใจ ไม่ใช่ | คะแนนต้องถึง confirm กี่ครั้งใน N ผลล่าสุดถึงตอบว่าใช่ ช่วงไหนตอบไม่แน่ใจ และหน้างานของคุณควรทำอะไรตอนที่ AI ไม่แน่ใจ | สไลด์ "ประตูความมั่นใจ", `s04_confidence_gate.py` และ `hmi-ai-gesture-lamp` |
| **a3** ยืนยันมาก ตอบช้า: ทดสอบด้วยตาราง | ตาราง 20 ครั้งแยกจับได้ พลาด และเตือนผิดอย่างไร หน้างานของคุณพลาดกับเตือนผิดอันไหนแพงกว่า และเลือก K, N จากตัวเลขอย่างไร | สไลด์ "แลกกัน: ยืนยันมาก ตอบช้า" กับกิจกรรม 3 และงานรวมในใบงาน |
| **a4** อะไรออกจากบอร์ด: Edge AI กับความเป็นส่วนตัว | ทำไมเสียงดิบกับค่า IMU ดิบอยู่ในบอร์ด ส่งออกแค่ชื่อคลาสกับคะแนน และชี้ในโค้ดได้อย่างไรว่าอะไรออกไปบ้าง | สไลด์ "อะไรออกจากบอร์ด" และฟังก์ชัน ai_payload() ใน `hmi-ai-cough-monitor` |

เล่าหัวข้อที่ได้ให้เพื่อนฟัง 3 เรื่อง

1. **มันคืออะไร** อธิบายหัวข้อที่ได้ด้วยคำของคุณเอง
2. **มีประโยชน์อย่างไร** ใช้ทำอะไรในหน้างานหรือสายที่คุณสนใจ ยกตัวอย่างจริง 1 อย่าง
3. **เทคนิคง่าย ๆ ที่ช่วยให้เข้าใจ** เปรียบเทียบกับของใกล้ตัว วาดภาพ หรือวิธีจำที่คุณใช้เอง

- ยาวไม่เกิน 2:00 นาที · แนะนำแนวตั้ง 9:16 (แนวนอนก็ได้)
- ส่งที่ [space.bentoedge.com](https://space.bentoedge.com) ด้วยบัญชี @go.buu.ac.th (วิธีโพสต์: สไลด์คาบ 1 และ [clips/README_th.md](../../clips/README_th.md))
- สิ่งที่ห้ามมีในคลิปมีเท่านี้: รหัส Wi-Fi ความลับ (รหัสผ่าน PIN รหัสจับคู่ รหัสกลุ่ม โทเคน) และข้อมูลส่วนตัวของคนอื่น
- กติกาเต็มและวิธีสุ่ม: [clips/README_th.md](../../clips/README_th.md)

## 7. สรุปท้ายคาบ (5 นาที)

กิจกรรมที่ผ่าน (0–5), ความมั่นใจ (1–5), ติดตรงไหน 1 ประโยค และพรุ่งนี้จะลองอะไร

```
s04 | กิจกรรม _ | มั่นใจ _/5 | ติด: ____________ | ต่อไป: ____________
```

## 8. ติดขัด?

| อาการ | ลองทำ |
|---|---|
| จอขึ้น "ไม่พบโมเดล ..." | บอร์ดไม่มีโมเดลชื่อนั้น ให้ดูรายชื่อจริงใน Console ของ `s04_confidence_gate.py` แล้วแก้ `WANT` ส่วนแถว Store ต้องติดตั้งโมเดลก่อน |
| "กำลังโหลด ..." ค้างนาน | การโหลดโมเดลใช้ได้ถึงราว 15 วินาที รอก่อน |
| "แกน AI ไม่ตอบ" | ถอดสายทุกเส้น 10 วินาที เสียบใหม่ แล้วส่งโปรแกรมใหม่ |
| โมเดลตัวที่สองไม่ทำงานหลังรันตัวแรก | ตัวอย่างก่อนหน้าอาจไม่ได้เรียก `edge_ai.stop()` ให้กดปุ่มรีเซ็ต SW1 บนบอร์ด Eva Kit แล้วส่งใหม่ |
| ไอแล้วไม่นับ แต่ตบมือนับ | จดลงตารางกิจกรรม 3 นั่นคือข้อมูลจริงของ AI ตัวนี้ในห้องนี้ ไม่ใช่ความผิดของเรา |
| ห้องดังจนทุกบอร์ดตอบ "ไม่แน่ใจ" | ทดสอบใกล้ไมค์ เปิดคลิปเบา ๆ หรือเปลี่ยนไปใช้ [`hmi-ai-gesture-lamp`](https://ide.bentoedge.com/?example=hmi-ai-gesture-lamp) (IMU ไม่ได้ยินเพื่อน) |
| `MemoryError` | แถว Smart HMI AI ใหญ่ ปิดโปรแกรมอื่น กดปุ่มรีเซ็ต SW1 บนบอร์ด Eva Kit แล้วส่งใหม่ |
| อยากให้ AI ส่งผลขึ้น Scene | ยังไม่ต้อง: ตั้ง `SCENE_IP` เมื่อต่อ Scene ในคาบ 9 ส่วนวันนี้ `SCENE_IP` ว่าง จึงไม่มีอะไรออกจากบอร์ดเลย |
| หัวไฟล์ตัวอย่าง AI เขียนว่า "ทดสอบใน Emulator เท่านั้น" | บน Eva Kit เฟิร์มแวร์ 1.13.2 `hmi-ai-cough-monitor` ขึ้น "โมเดลบนบอร์ด: Cough Detection" และ `hmi-ai-gesture-lamp` ขึ้น "โมเดลบนบอร์ด: Motion Detection" ผลการนับบนบอร์ดอาจต่างจาก Emulator จดผลตามที่เห็น |
| คะแนนใน Emulator ไม่ตรงกับบนบอร์ด | ผลใน Emulator เป็นผลจำลอง แผง **EDGE AI** มีป้าย จำลอง / SIM |
| Store ต่อบอร์ดอีกตัวเองโดยไม่ถาม | Chrome เคยอนุญาตพอร์ตให้ Store มาก่อน Store จึงต่อพอร์ตแรกที่เคยอนุญาตทันที ถอดบอร์ดอื่นออก ถ้าถอดไม่ได้ ให้ลบสิทธิ์พอร์ตของ Store ที่ไอคอนแม่กุญแจข้างช่อง URL |
| ติดตั้ง Anomalous Vibration แล้วจอยังขึ้น "ไม่พบโมเดล" | ชื่อในแค็ตตาล็อกของ Store คือ `AnomalousVibration` แต่หน้า Store เขียนว่าบอร์ดรายงานชื่อเป็นรหัสยาว (เช่น `a74ca1074086264d993cf533d55e81d8`) ดูชื่อที่บอร์ดรายงานจริงในลิ้นชัก Console แล้วใช้ชื่อนั้นแทน `AnomalousVibration` (ใน `hmi-ai-machine-vibration` ชื่อต้องตรงกับ `MODEL` บรรทัด 119 ถ้าไม่ตรงจอไม่มีผล ให้แก้ `WANT` ใน `s04_confidence_gate.py` ไม่ใช่ `MODEL`) |
| Store ขึ้น "Port open, no board answering" | บอร์ดไม่ได้เสีย โหลดหน้า Store ใหม่ |
| ไม่แน่ใจว่า "คะแนนไอ %" คืออะไร | เป็นคะแนนของคลาสไอ ไม่ใช่ความดัง |
| หาไม่เจอว่าอะไรถูกส่งออกจากบอร์ด (กิจกรรม 1) | ดูบรรทัด `ส่งเฉพาะชื่อคลาสกับคะแนน` ในหัวไฟล์ |
| วาดวงแล้วไฟยังไม่สลับทุกรอบ | `K, N = 3, 5` (บรรทัด 119) แปลว่าต้องเห็นท่าถึงเกณฑ์ 3 ครั้งใน 5 ผลล่าสุด ไม่ต้องติดกัน ลองถือบอร์ดในท่าเดียวกับเพื่อนที่ทำได้ |
| ไม่รู้ว่า "ไม่แน่ใจ" เกิดเมื่อไร | คะแนนถึง enter แต่ยังไม่ถึง confirm ครบ K ครั้ง ดูฟังก์ชัน `gate()` ในส่วน 3 ของไฟล์ |
| อ่าน `ALERT_N, ALERT_MS = 5, 60000` ไม่ออก | 5 ครั้งใน 60 วินาที (`hmi-ai-cough-monitor` บรรทัด 125) |
| `DEF_TH = (40, 65, 30)` คือเกณฑ์จริงของบอร์ดไหม | ไม่ใช่ เป็นค่าสำรองเมื่อโมเดลไม่บอกเกณฑ์ บอร์ดอ่านเกณฑ์ของโมเดลก่อน (`edge_ai.thresholds` ใน `read_th()` บรรทัด 322) |
| TERMINAL ไม่มีบรรทัดแรกที่คาดไว้ | ข้อความแรกใน TERMINAL อาจหายหลังส่งโปรแกรม ดูที่จอบอร์ด หรือกด Ctrl+C แล้ว Program to Device ใหม่ บรรทัดที่ขึ้นทีหลังคือค่าที่ใช้ |
| ไม่รู้ว่าแถวใน `e` ของ `ai_payload()` มีอะไร | ดูคอมเมนต์ `# one event row [model, class, onset ms, peak %, length ms, id]` |
| ไม่เข้าใจว่าทำไมไฟ "ไม่แน่ใจ" กะพริบได้ | ไฟถูกสั่งในจังหวะวาดจอทุก `DRAW_MS` |
| คลื่นในกิจกรรม 2 เป็นเส้นแบนนิ่ง | ยังไม่มีเสียงเข้า ใน Emulator เลื่อนลูกบิดในแผง **HW** ให้เกิน 50 % บนบอร์ดพูดหรือตบมือใกล้ไมค์ |
| กิจกรรม 2 กดปุ่มบนจอแล้วไม่มีอะไรเกิด | ตัวอย่างหยุดเองเมื่อครบ 2 นาที (`RUN_MS`) กด Program to Device (หรือ Run on Emulator) ใหม่ |
| ยังเขียนตัดสินสามทางไม่ออก | เทียบกับ `step()` ใน [`hmi-ai-cough-monitor`](https://ide.bentoedge.com/?example=hmi-ai-cough-monitor) ที่มีสามสถานะ คือ เงียบ, เหมือนเสียงไอ และไอ |
