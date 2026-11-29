# Embedded Systems Integration

### หลักสูตร 14 คาบ · Eva Kit + reTerminal + BENTO Scene

ระบบสมองกลฝังตัวในหน้างานจริงมีหลายชิ้นทำงานร่วมกัน มีอุปกรณ์หน้างานที่วัดค่าและตัดสินใจ มีจอที่คนหน้างานใช้สั่งงาน มีระบบของโรงงาน ฟาร์ม หรือโรงพยาบาลที่ต้องรับส่งข้อมูลด้วย และมีแอปให้ผู้จัดการเปิดดูจากที่ไหนก็ได้

คอร์สนี้ให้ผู้เรียนแต่ละคน **ต่อทุกชิ้นเข้าด้วยกันเอง** ตั้งแต่ไฟกะพริบดวงแรก จนได้ MVP ที่ใช้แก้ปัญหาจริงในสายอุตสาหกรรมที่ตัวเองสนใจ เราจะต่อเพิ่มทีละชิ้นทุกสัปดาห์ ถ้าติดตรงไหน มีโค้ชและเพื่อนช่วยกันแกะ

---

## เรียนแบบโค้ชกับนักกีฬา

- **อาจารย์เป็นโค้ช ผู้เรียนเป็นนักกีฬา** ทุกคาบโค้ชสาธิตจากตัวอย่างจริงสั้นๆ แล้วผู้เรียนลงสนามเอง
- **ดูตัวอย่างก่อน แล้วค่อยเข้าใจหลักการ** ทุกหัวข้อเริ่มจากตัวอย่างที่รันได้ใน BENTO IDE
- **ด่านจากง่ายไปยาก** ทุกคาบมีด่าน 1–4 ด่านบอส และด่านลับ ทำคนเดียวได้ทุกด่าน
- **คลิปแนวตั้งทุกสัปดาห์** อธิบายเรื่องที่เรียนให้เพื่อนเข้าใจภายใน 2–3 นาที ใช้ AI ช่วยทำคลิปได้ แต่ต้องเห็นบอร์ดของตัวเองรันจริง ([กติกาคลิป](clips/README_th.md))
- **Design Thinking ตลอดหลักสูตร** 5 ขั้น คือ เข้าใจคนหน้างาน ตั้งโจทย์ คิดหลายทาง สร้างต้นแบบ และให้คนจริงลอง ([ใบงาน](design-thinking/))


## ภาพใหญ่: 4 ชิ้นที่ผู้เรียนต้องต่อให้ได้

```
 โน้ตบุ๊ก: BENTO Scene  = "หน้างานจำลอง" (โรงงาน ฟาร์ม โรงพยาบาล อาคาร คลังสินค้า ...)
        ▲  MQTT (พอร์ต 1884)  +  Modbus TCP (พอร์ต 5020)
        │
 reTerminal = จอ HMI / gateway หน้างาน   (Smart HMI · Modbus TCP · MQTT)
        ▲  MQTT  (คาบ 4–7 ผ่าน broker.hivemq.com · คาบ 8 ขึ้นไปผ่าน Scene)
        │
 Eva Kit    = อุปกรณ์หน้างาน              (เซนเซอร์ · Edge AI · MQTT / MQTTs)
        │
        ▼
 Mobile App = ฝั่งผู้จัดการ               (เว็บแอปบนมือถือที่ผู้เรียนทำเอง ดูค่าและสั่งงานจากระยะไกล)
```

ผู้เรียนทุกคนได้ **Eva Kit 1 ชุด และ reTerminal 1 ชุด** ของตัวเอง และรัน BENTO Scene บนโน้ตบุ๊กของตัวเอง

## เส้นทาง 14 คาบ

### ช่วงที่ 1 · ค่ายฝึก (คาบ 1–7)

| คาบ | หัวข้อ | ด่านบอส | Design Thinking |
|---|---|---|---|
| [1](sessions/s01-kickoff/) | เปิดสนาม: แกะกล่อง Eva Kit + reTerminal และภาพใหญ่ 4 ชิ้น | จอแรกบนบอร์ดของตัวเอง | Empathize |
| [2](sessions/s02-eva-sense/) | Eva Kit 1: MicroPython, เซนเซอร์, จังหวะเวลา | อ่าน → ตัดสิน → ลงมือ บนบอร์ด | |
| [3](sessions/s03-eva-edge-ai/) | Eva Kit 2: Edge AI บนบอร์ด | AI ที่ตอบว่า "ไม่แน่ใจ" ได้ | |
| [4](sessions/s04-mqtt-mqtts/) | ส่งข้อมูล: MQTT → MQTTs | Eva Kit ส่งค่าจริงแบบเข้ารหัส | Define |
| [5](sessions/s05-reterminal-hmi/) | reTerminal + Smart HMI + Ambient + HMI Studio | จอ HMI ของตัวเอง | |
| [6](sessions/s06-modbus-link/) | Modbus TCP บน reTerminal + เชื่อม Eva Kit → reTerminal | reTerminal แสดงค่าจาก Eva Kit และ PLC | |
| [7](sessions/s07-boss-first-iot-app/) | ด่านบอสใหญ่: IoT App ตัวแรกของฉัน | สาธิตปิดช่วงที่ 1 | Ideate |

### ช่วงที่ 2 · ลงแข่งจริง (คาบ 8–14)

| คาบ | หัวข้อ | Design Thinking |
|---|---|---|
| [8](sessions/s08-scene-user/) | เป็นผู้ใช้ BENTO Scene: จับคู่บอร์ด เล่นสายอุตสาหกรรมของตัวเอง | Empathize อีกรอบจากหน้างาน |
| [9](sessions/s09-scene-missions/) | ภารกิจ Scene และปรับ Smart HMI ของหน้างาน | |
| [10](sessions/s10-scene-integration/) | เอา IoT App ของตัวเองเข้า Scene → ต้นแบบ v0 | Prototype |
| [11](sessions/s11-mobile-app/) | Mobile App ฝั่งผู้จัดการ | |
| [12](sessions/s12-mvp-sprint/) | สปรินต์ MVP + ให้ผู้ใช้ลอง | Test |
| [13](sessions/s13-hardening/) | ทำให้เสถียรและปลอดภัย + ซ้อมสาธิต | |
| [14](sessions/s14-demo-day/) | Demo Day | |

สายอุตสาหกรรมให้เลือกอยู่ใน [tracks/](tracks/README_th.md) · โจทย์ MVP อยู่ใน [project/](project/MVP_BRIEF_th.md)

## เริ่มต้นใช้งาน

1. เปิด **BENTO IDE** ที่ <https://ide.bentoedge.com/> ด้วย Chrome หรือ Edge
2. เปิด **Example Explorer** แล้วค้นหาตัวอย่างตาม id ที่ใบงานบอก
3. ยังไม่มีบอร์ดอยู่ใกล้มือ? ลองใน **BENTO Emulator** ในเมนูของ BENTO IDE ก่อน
4. ต่อบอร์ดแล้วกด **Program to Device**
5. ติดตั้ง **BENTO Scene** บนโน้ตบุ๊กจากไฟล์ที่อาจารย์แจก ก่อนคาบ 4

## ในรีโปนี้มีอะไร

| โฟลเดอร์ | เนื้อหา |
|---|---|
| [`sessions/`](sessions/) | ใบงาน 14 คาบ แต่ละคาบมีด่าน ตัวอย่าง และคลิปประจำสัปดาห์ |
| [`slides/`](slides/) | สไลด์ประกอบแต่ละคาบ (เปิดไฟล์ `.html` ได้เลย) |
| [`clips/`](clips/README_th.md) | กติกาคลิปแนวตั้ง เกณฑ์ และหัวข้อแต่ละสัปดาห์ |
| [`design-thinking/`](design-thinking/) | ใบงาน Design Thinking 5 ขั้น |
| [`tracks/`](tracks/README_th.md) | สายอุตสาหกรรม × BENTO Scene × Smart HMI |
| [`project/`](project/MVP_BRIEF_th.md) | โจทย์ MVP ใบให้คะแนน Demo Day และสคริปต์ทดสอบกับผู้ใช้ |

สัญญาอนุญาต: [Apache License 2.0](LICENSE)


---

**BENTO : : Make Anything.**

© 2026 รองศาสตราจารย์ วิรุฬห์ ศรีบริรักษ์ · Advance Innovation Centre (AIC), วิศวกรรมระบบสมองกลฝังตัว ภาควิชาวิศวกรรมไฟฟ้า มหาวิทยาลัยบูรพา · BENTO & TESAIoT
