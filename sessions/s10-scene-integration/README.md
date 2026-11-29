# คาบ 10 — รวมทีมในสนาม: เอา IoT App ของฉันเข้า BENTO Scene จนได้ต้นแบบ v0

**หลักสูตร:** Embedded Systems Integration · **คาบที่:** 10 / 14 · **เวลา:** 3 ชั่วโมง
**ใช้:** <span>Eva Kit</span> · <span>reTerminal</span> · <span>BENTO Scene บนโน้ตบุ๊ก</span>
**สไลด์:** [slides/esi-s10.html](../../slides/esi-s10.html)

<!-- glance -->
<img src="../../slides/img/ex/hmi-datacenter-scene-mid.webp" alt="ภาพหน้าจอของจริงที่เกี่ยวกับคาบนี้" width="560">

**ตอนจบคาบ เราจะได้:** ต้นแบบ v0 ที่ Eva Kit, reTerminal และ Scene ทำงานพร้อมกัน

| ชอบลงมือก่อน | ชอบอ่านหลักก่อน | ชอบดูตัวอย่างก่อน |
|---|---|---|
| เปิด `examples/s10_eva_field_node.py` แล้วตั้ง `SCENE_IP` | อ่านหน้า "กติกาชื่อ topic" ในสไลด์ก่อน แล้วค่อยเริ่มด่าน 1 | ดูภาพด้านบน แล้วบอกตัวเองว่าจอนี้ตอบคำถามอะไรให้คนหน้างาน |

ติดตรงไหนแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย
<!-- /glance -->



> คาถาประจำคาบ: **ตั้งชื่อ topic ตามกติกาเดียวกันทุกบอร์ด** ตั้งผิดตัวเดียว ข้อความหายเงียบ

คาบ 7 เราทำ IoT App ตัวแรก (Eva Kit + reTerminal) บน broker สาธารณะ `broker.hivemq.com`
วันนี้ย้ายทั้งชุดเข้าหน้างานจำลองของสายตัวเอง Eva Kit เป็นอุปกรณ์หน้างาน reTerminal เป็นจอหน้างาน Scene เป็นหน้างาน เมื่อทั้งสามขึ้นพร้อมกัน เราได้ **ต้นแบบ v0**

วันนี้ส่วนใหญ่จะติดกันที่ชื่อ topic กับสิทธิ์ตอนจับคู่ เป็นเรื่องปกติของการย้ายเข้าหน้างาน ลองดูก่อนนะ ถ้าติด เปิดแผงข้อความ MQTT แล้วเราค่อย ๆ ไล่ด้วยกันทีละแถว

## 1. เมื่อจบคาบ ทำอะไรได้

- **LO1** ตรวจและแก้ topic ของ IoT App ตัวเองตามกติกาของ Scene ได้ครบ 7 ข้อ (คำนำหน้า, `sys/` ที่สงวนไว้, ตัวพิมพ์, ความยาว, client id ไม่เกิน 23 ไบต์, Modbus 5020, สิทธิ์ตอนจับคู่)
- **LO2** ให้ Eva Kit ส่งค่าจริงไปที่ `<PREFIX>device/<ชื่อบอร์ด>/telemetry` และรับคำสั่งที่ `.../cmd` แล้วตอบที่ `.../ack`
- **LO3** ให้ reTerminal แสดงค่าจาก Eva Kit คู่กับค่าของหน้างาน และส่งคำสั่งที่ปลอดภัย 1 คำสั่งไป Eva Kit ได้
- **LO4** พิสูจน์ได้ว่าหลังรวมระบบ ภารกิจของคาบ 9 ยังผ่าน และผลตรวจ 13 ข้อไม่แย่ลง
- **LO5** วาดผังข้อมูลและตาราง topic ของต้นแบบ v0 (Design Thinking ขั้น Prototype)

## 2. จังหวะ 3 ชั่วโมง (โค้ชกับนักกีฬา)

| เวลา | ช่วง | ใครทำอะไร |
|---|---|---|
| 0:00 | ดูคลิปเพื่อน + โค้ชสุ่มถามสด | บันทึกการแข่ง #2 2–3 คลิป ถามคนละ 1 ข้อ |
| 0:20 | โค้ชสาธิตจากตัวอย่างจริง | โค้ชรัน `examples/s10_eva_field_node.py` บน Eva Kit คู่กับ reTerminal ที่ต่อ Scene แล้ว หมุนลูกบิดให้เตือน แล้วแตะรับทราบจาก reTerminal ให้ดูข้อความวิ่งในแผงข้อความ MQTT ครบวง |
| 0:50 | ลงสนาม: ด่าน 1 → 2 → 3 → 4 | ทำคนเดียว พัก 10 นาทีหลังด่าน 2 |
| 2:15 | ด่านบอส: ต้นแบบ v0 | สาธิตให้โค้ชดู 2 นาที |
| 2:35 | Design Thinking: Prototype | เติมใบงาน dt-4 |
| 2:45 | สรุปหลังเกม | บันทึก 1 บรรทัด + หัวข้อบันทึกการแข่งสัปดาห์นี้ |

## 3. เตรียมสนาม (ทำก่อนเริ่มด่าน)

- [ ] โค้ด IoT App ของตัวเองจากคาบ 7 (ฝั่ง Eva Kit และฝั่ง reTerminal) เปิดได้ใน BENTO IDE
- [ ] โปรเจกต์ HMI Studio ที่บันทึกในคาบ 9 (`.zip`) หรือตัวอย่าง `-scene-basic` / `-scene-mid` ของสายตัวเอง
- [ ] Scene แชร์แล้ว เปิดระบบของสายตัวเอง (หรือหน้างานของทีมจากด่านทางเลือกคาบ 9) reTerminal จับคู่เป็นผู้ควบคุม (คาบ 8)
- [ ] Eva Kit มีเฟิร์มแวร์ BENTO สำหรับ Eva Kit (MicroPython) รุ่นปัจจุบัน และต่อ Wi-Fi วงเดียวกับโน้ตบุ๊กจากการ์ด **Wi-Fi Setting** บนจอบอร์ด
- [ ] ชื่อบอร์ด: `eva-<เลขโต๊ะ>` และ `ret-<เลขโต๊ะ>`
- [ ] client id ของ Eva Kit ตั้งเป็น `<คำนำหน้าไม่มี />-eva-<เลขโต๊ะ>` เช่น `elder-eva-07`
- [ ] พิมพ์ใบงาน [design-thinking/dt-4-prototype_th.md](../../design-thinking/dt-4-prototype_th.md) หรือเปิดไว้

## 4. ด่านของวันนี้ (ทำคนเดียวได้ทุกด่าน)

ด่านที่ผ่านคือระดับของวันนี้ (0–5) จดไว้ตอนสรุปหลังเกม

### 4.0 กติกา 7 ข้อของหน้างาน (ใช้ทุกด่าน)

เปิดตารางนี้ค้างไว้ได้เลย Scene ไม่ได้บอกเราทุกครั้งว่าตั้งชื่อผิด บางข้อพลาดแล้วแค่ไม่มีข้อความมาเฉย ๆ

| # | กติกา | ตัวอย่างถูก | ตัวอย่างผิด |
|---|---|---|---|
| 1 | ทุก topic ขึ้นต้นด้วย `PREFIX` ของระบบ มี `/` ปิดท้าย | `elder/device/eva-07/telemetry` | `bento/team07/telemetry` |
| 2 | `<PREFIX>sys/` สงวนไว้ให้ Scene และรายงานของบอร์ดเอง ห้ามตั้ง topic ของเราขึ้นต้นด้วย `sys/` | `elder/device/eva-07/ack` | `elder/sys/eva-07/ack` |
| 3 | ตัวอักษรอังกฤษพิมพ์เล็ก ตัวเลข ขีดล่าง ไม่เว้นวรรค · topic ไม่เกิน 127 ไบต์ · ข้อความถึงบอร์ดไม่เกิน 255 ไบต์ | `do_mgl` | `DO mg/L` |
| 4 | client id = `<คำนำหน้า>-<อุปกรณ์>` ไม่เกิน 23 ไบต์ ใช้ A-Z a-z 0-9 `_` `-` · **ห้ามซ้ำกับบอร์ดอื่น** | `elder-eva-07` (12 ไบต์) | `medical_devices-eva-board-07` (28 ไบต์) |
| 5 | Modbus TCP พอร์ต **5020** (5020–5029 ตามแผงต่อบอร์ด) อ่านจาก reTerminal เท่านั้น Eva Kit ไม่มี `modbus` | `PLC_PORT = 5020` | `PLC_PORT = 502` |
| 6 | บอร์ดที่ส่งคำสั่งหรือ `gateway/status` ต้องจับคู่เป็น **ผู้ควบคุม** และติ๊กหัวข้อที่ส่ง ไม่อย่างนั้นถูกตัดเมื่อส่งครั้งแรก | ติ๊ก `elder/device/eva-07/cmd` ให้ reTerminal | ผู้อ่านอย่างเดียวแล้วส่งคำสั่ง |
| 7 | subscribe หัวข้อเต็มทีละหัวข้อ ไม่ใช้ wildcard บนบอร์ดที่จับคู่ และอย่า subscribe หัวข้อที่ตัวเองส่ง | `mqtt.subscribe(T_EVA)` | `mqtt.subscribe("elder/#")` |

> ที่มา: คู่มือ BENTO Scene และ Smart HMI (ฉบับภาษาไทย) ส่วนที่ 1 กติกาของชื่อ topic · ส่วนที่ 2 หัวข้อ ติดตั้งและเปิดครั้งแรก (พอร์ต) และ ต่อบอร์ดจริงครั้งแรก ขั้นที่ 5 · ส่วนที่ 3 บทที่ 7 ต่อบอร์ด · หัวไฟล์ [`hmi-datacenter-scene-mid`](https://ide.bentoedge.com/?example=hmi-datacenter-scene-mid) ("ไม่ subscribe หัวข้อที่เราส่ง")

### 4.1 สัญญาหัวข้อของต้นแบบ v0 (ทุกสายใช้รูปเดียวกัน)

| หัวข้อ | ใครส่ง → ใครรับ | ข้อมูล (JSON ไม่เกิน 255 ไบต์) |
|---|---|---|
| `<PREFIX>device/<eva>/telemetry` | Eva Kit → reTerminal, Mobile App | `{"dev":"eva-07","seq":12,"level":73,"lvl":1,"alarms":[]}` |
| `<PREFIX>device/<eva>/cmd` | reTerminal หรือ Mobile App → Eva Kit | `{"cmd":"ack","id":5}` หรือ `{"cmd":"set","warn":60,"id":6}` |
| `<PREFIX>device/<eva>/ack` | Eva Kit → ผู้ส่งคำสั่ง | `{"id":5,"ok":1,"why":"acked"}` |
| หัวข้อของระบบ เช่น `elder/alarms` | Scene → reTerminal | ตามหัวไฟล์ของตัวอย่างสายตัวเอง |
| `<PREFIX>gateway/status` | reTerminal → Scene (ภารกิจตรวจ) | `{"board":…,"n":…,"alarms":[…]}` ตามตัวอย่างของสาย |

> รูป `<PREFIX>device/<รหัสบอร์ด>/…` ตรงกับที่ Scene ใช้รับผล AI ของบอร์ด (`<PREFIX>device/<รหัส>/ai/inference` ใน [`hmi-ai-machine-vibration`](https://ide.bentoedge.com/?example=hmi-ai-machine-vibration)) ถ้าบอร์ดจับคู่แล้ว รหัสบอร์ดคือชื่อที่จับคู่ (`mqtt.paired()["device_id"]`)

### 4.2 ตารางสายอุตสาหกรรม: Eva Kit วัดอะไร reTerminal แสดงอะไร

| สาย | Eva Kit วัดอะไร (อิงตัวอย่าง) | `VALUE_KEY` ที่แนะนำ | reTerminal: จอฐาน | ภารกิจที่ต้องยังผ่าน |
|---|---|---|---|---|
| โรงงาน / เครื่องจักร | การสั่นจาก IMU [`aiot-s07-01-imu-vibration-monitor`](https://ide.bentoedge.com/?example=aiot-s07-01-imu-vibration-monitor) (ลับ: Edge AI [`hmi-ai-machine-vibration`](https://ide.bentoedge.com/?example=hmi-ai-machine-vibration)) | `vib_rms` | [`hmi-machine-control-scene-mid`](https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid) หรือจอ Studio จากคาบ 9 | `curtain_stop` |
| ฟาร์ม / บ่อปลา | ลูกบิดแทนความชื้นดินหรือออกซิเจนในน้ำ ([`hmi-farm-fish-pond`](https://ide.bentoedge.com/?example=hmi-farm-fish-pond)) | `soil_pct` หรือ `do_pct` | [`hmi-farm-scene-mid`](https://ide.bentoedge.com/?example=hmi-farm-scene-mid) / [`hmi-farm-scene-basic`](https://ide.bentoedge.com/?example=hmi-farm-scene-basic) | ภารกิจที่ผ่านในคาบ 9 |
| ดูแลผู้สูงอายุ / สุขภาพ | การล้มจาก IMU [`aiot-s06-02-imu-fall-detection`](https://ide.bentoedge.com/?example=aiot-s06-02-imu-fall-detection) · เสียงไอ [`hmi-ai-cough-monitor`](https://ide.bentoedge.com/?example=hmi-ai-cough-monitor) | `fall` หรือ `tilt_deg` | [`hmi-healthcare-scene-mid`](https://ide.bentoedge.com/?example=hmi-healthcare-scene-mid) · [`hmi-medical-devices-scene-basic`](https://ide.bentoedge.com/?example=hmi-medical-devices-scene-basic) · [`hmi-elder-care-scene-mid`](https://ide.bentoedge.com/?example=hmi-elder-care-scene-mid) | `desat_escalation` หรือ `pressor_handover` |
| อาคาร / พลังงาน / เมือง | ระดับเสียงจากไมค์ [`aiot-s08-02-mic-sound-level-meter`](https://ide.bentoedge.com/?example=aiot-s08-02-mic-sound-level-meter) · ลูกบิดแทน CO2 | `noise_db` หรือ `co2_ppm` | [`hmi-city-ops-scene-mid`](https://ide.bentoedge.com/?example=hmi-city-ops-scene-mid) · [`hmi-environment-scene-mid`](https://ide.bentoedge.com/?example=hmi-environment-scene-mid) · [`hmi-datacenter-scene-mid`](https://ide.bentoedge.com/?example=hmi-datacenter-scene-mid) · [`hmi-energy-scene-basic`](https://ide.bentoedge.com/?example=hmi-energy-scene-basic) · [`hmi-building-scene-basic`](https://ide.bentoedge.com/?example=hmi-building-scene-basic) | ภารกิจที่ผ่านในคาบ 9 |
| คลังสินค้า / ความปลอดภัย / ร้านค้า | ลูกบิดแทนอุณหภูมิห้องเย็น ([`aiot-s10-08-real-sensor-leaves-the-board`](https://ide.bentoedge.com/?example=aiot-s10-08-real-sensor-leaves-the-board)) · การเอียงกล่องจาก IMU | `temp_c` หรือ `tilt_deg` | [`hmi-logistics-scene-mid`](https://ide.bentoedge.com/?example=hmi-logistics-scene-mid) · [`hmi-security-scene-mid`](https://ide.bentoedge.com/?example=hmi-security-scene-mid) · [`hmi-pos-scene-basic`](https://ide.bentoedge.com/?example=hmi-pos-scene-basic) · [`hmi-fuel-station-scene-mid`](https://ide.bentoedge.com/?example=hmi-fuel-station-scene-mid) | `defrost_mask` หรือ `fridge_door` |

> ตัวอย่าง Edge AI ส่วนใหญ่ใน Explorer ทดสอบใน Emulator เท่านั้น ถ้าใช้ ต้องให้จอบอกว่ายังไม่มีผลจนกว่าผลแรกจะมา และบอกที่มาของผลทุกครั้ง
> สร้างหน้างานของทีมไว้แล้วในคาบ 9 ทำทุกด่านวันนี้บนหน้างานของทีมได้ อ่าน **ด่านทางเลือก: ต้นแบบ v0 บนหน้างานของทีม** ก่อนเริ่มด่าน 2

### ด่าน 1 อุ่นเครื่อง: ตรวจสัญญาของ IoT App ตัวเอง
- **เป้า:** รู้ว่า IoT App จากคาบ 7 ผิดกติกาข้อไหน ก่อนส่งลงหน้างาน แก้บนกระดาษตอนนี้ง่ายกว่าไปไล่หาตอนบอร์ดต่อแล้วเงียบ
- **เปิดตัวอย่าง:** โค้ด IoT App คาบ 7 ของตัวเอง · Example Explorer → [`aiot-s10-01-topic-design`](https://ide.bentoedge.com/?example=aiot-s10-01-topic-design) และ [`aiot-s10-02-payload-shape`](https://ide.bentoedge.com/?example=aiot-s10-02-payload-shape) (ทวนวิธีตั้งชื่อ)
- **ทำ:**
  1) จดทุกบรรทัดที่มี `publish(` `subscribe(` `client_id=` และ `PLC_PORT` ลงตารางข้อ 2 ของใบงาน dt-4
  2) เทียบกับกติกา 7 ข้อในตาราง 4.0 ทีละแถว ติ๊กว่าผ่านหรือไม่ผ่าน
  3) เขียนชื่อใหม่ทุกตัวที่ไม่ผ่าน ให้เป็นรูปตามตาราง 4.1
  4) นับความยาว client id ทีละตัวอักษร (ต้องไม่เกิน 23)
- **ผ่านเมื่อ:** ตาราง topic ในใบงาน dt-4 ข้อ 2 ครบทุกหัวข้อที่โค้ดใช้ ทุกแถวผ่าน 7 กติกา และโค้ชสุ่มชี้ 2 แถวแล้วผู้เรียนบอกได้ว่าใครส่ง ใครรับ
- **บันไดช่วยเหลือ:** ① topic ที่สร้างจากการต่อสตริงหลายชั้น ให้พิมพ์ออกมาดูด้วย `print()` ② `PREFIX[:-1]` คือคำนำหน้าที่ตัด `/` ท้ายออก ใช้ทำ client id ③ ดูตาราง 4.1 แล้วลอกรูปมาเลย

### ด่านทางเลือก (ทำก่อนด่าน 2): ต้นแบบ v0 บนหน้างานของทีม
- **ใครเลือกทางนี้:** คนที่สร้างหน้างานของทีมไว้ในด่านทางเลือกคาบ 9 ด่าน 2 ถึงด่านบอสยังเหมือนเดิมทุกข้อ ต่างกันแค่ทำบนโปรเจกต์ของทีม จะใช้ระบบที่มากับแอปต่อก็ได้เหมือนกัน
- **เป้า:** Eva Kit และ reTerminal ของฉันต่อเข้าหน้างานของทีม และในภาพมีชิ้นที่บอกว่า Eva Kit ของฉันวัดอยู่ตรงไหนของหน้างาน
- **เปิดตัวอย่าง:** ไฟล์ `.bentoscene` ของทีมจากคาบ 9 (ยังไม่มี ทำด่านทางเลือกของคาบ 9 ข้อ 1–2 ก่อน) · คู่มือฯ ส่วนที่ 3 บทที่ 13 เพิ่มอุปกรณ์ให้ชิ้นในภาพ และบทที่ 14 บันทึกและเปิดไฟล์ .bentoscene
- **ทำ:**
  1) **ไฟล์ › เปิดล่าสุด** เลือกหน้างานของทีม (ไฟล์ที่เพื่อนส่งมาใช้ **ไฟล์ › เปิด…**) แล้วแชร์ Scene ตามเดิม
  2) **งานของฉัน:** กด **B** วางชิ้นตรงจุดที่ Eva Kit ของฉันแทนในหน้างานจริง กด **Enter** ตั้งชื่อให้มีชื่อบอร์ด เช่น `ทุ่นวัดน้ำ eva-07` ข้างบ่อ · `จุดแพ็ก eva-07` ที่สายพาน · `RFID สถานี 2 eva-07` → กด **B** ออก → **Cmd+S**
  3) ทำด่าน 2 ถึงด่านบอสโดยเปิดโปรเจกต์นี้ไว้ตลอด จับคู่ทุกบอร์ดใหม่ วาง 5 บรรทัดของโปรเจกต์นี้ และตั้ง client id จากคำนำหน้าใหม่ที่ตัด `/` ออก เช่น `mytaq7k2-eva-07` (15 ไบต์ ไม่เกิน 23)
  4) ในด่าน 4 ภารกิจที่ต้องยังผ่านคือภารกิจที่ติดมากับสำเนา
- **ผ่านเมื่อ:** แถบบนเป็นชื่อหน้างานของทีม · Eva Kit และ reTerminal อยู่ในรายการบอร์ดพร้อมกัน · แผงข้อความ MQTT มีแถว `<คำนำหน้าใหม่>device/eva-…/telemetry` จาก **บอร์ด** · ชี้ชิ้นที่มีชื่อบอร์ดของตัวเองได้ และบอกได้ว่าค่าที่ Eva Kit ส่งแทนอะไรในหน้างานจริง
- **หน้างานที่ต้องสแกน (ออเดอร์ แม่พิมพ์):** Eva Kit ไม่มีโมเดลอ่าน QR หรือบาร์โค้ด การสแกนจริงจะใช้กล้องมือถือใน Mobile App ของเราในคาบ 11 แล้วส่งรหัสที่อ่านได้เข้า MQTT วันนี้ใช้ลูกบิดหรือปุ่มบน Eva Kit แทนไปก่อน และจดไว้ในใบงาน dt-4 ข้อ 4 ว่าเป็นของที่ยังปลอม
- **บันไดช่วยเหลือ:** ① บอร์ดต่อไม่ได้หลังเปิดไฟล์ที่เพื่อนส่งมา = ไฟล์ไม่พาค่าเครือข่ายและรหัสผ่านมาด้วย คัดลอก 5 บรรทัดจากแผงต่อบอร์ดของเครื่องตัวเอง และตั้งรายการที่ขึ้นหลังคำว่า **ตั้งใหม่:** ② บอร์ดถูกปฏิเสธทั้งที่เคยต่อได้ = ยังจับคู่ไว้กับระบบเดิม จับคู่ใหม่ขณะเปิดโปรเจกต์ของทีม ③ reTerminal อ่าน PLC ไม่ได้ = สำเนาเริ่มด้วยเซิร์ฟเวอร์ Modbus ปิด เปิดให้โปรเจกต์นี้และเพิ่ม IP ของ reTerminal

### ด่าน 2 Eva Kit เป็นอุปกรณ์หน้างาน
- **เป้า:** Eva Kit ส่งค่าจริงเข้า Scene ของฉัน และรับคำสั่งได้
- **เปิดตัวอย่าง:** [`examples/s10_eva_field_node.py`](examples/s10_eva_field_node.py) (หรือ IoT App ฝั่ง Eva ของตัวเองที่แก้ตามด่าน 1)
- **ทำ:**
  1) จับคู่ Eva Kit กับ Scene: Scene → **จับคู่บอร์ด** ชื่อ `eva-<เลขโต๊ะ>` บทบาท **ผู้ควบคุม** ติ๊กหัวข้อที่ Eva ส่ง (ถ้ามีในรายการ) → **สร้างรหัส** → TERMINAL ของ Eva Kit:
     ```python
     import mqtt
     mqtt.pair("<รหัสจาก Scene>", "<IP ของเครื่องที่เปิด Scene>", 8090, timeout_ms=120000)
     ```
     แล้วกด **รับเข้า** ใน Scene
  2) แก้ส่วน `1) ตั้งค่า` ของไฟล์ ได้แก่ `DEVICE`, `VALUE_KEY`, `VALUE_TH`, `UNIT` และเกณฑ์ ให้ตรงกับสายของตัวเอง (ตาราง 4.2)
  3) วาง 5 บรรทัดจากแผงต่อบอร์ดทับหัวไฟล์ (Eva Kit ไม่ใช้ PLC คง `PLC_PORT = 0` ได้)
  4) **Program to Device** ลง Eva Kit รอป้าย **SIM → LIVE**
  5) แผงข้อความ MQTT ตัวกรอง **บอร์ด** หาแถว `<PREFIX>device/eva-…/telemetry` หมุนลูกบิดให้ข้ามเกณฑ์ ดู `lvl` เปลี่ยน
- **ผ่านเมื่อ:** แถว telemetry มาจาก **บอร์ด** ทุกราว 5 วินาที และมาทันทีเมื่อระดับเปลี่ยน ชื่อ Eva Kit ขึ้นในรายการบอร์ด
- **บันไดช่วยเหลือ:** ① ค้าง SIM แปลว่า `SCENE_IP` ยังว่าง หรือ Eva Kit ยังไม่อยู่ Wi-Fi วงเดียวกัน ② ต่อได้แล้วหลุดตอนส่งแถวแรก แปลว่า Scene ไม่ให้สิทธิ์หัวข้อนี้ จดข้อความในแผงต่อบอร์ดแล้วบอกโค้ช ③ ขึ้น `AttributeError` ที่คำว่า pair แปลว่าเฟิร์มแวร์ยังไม่ใช่รุ่นปัจจุบัน ให้โค้ชช่วยต่อแบบพิมพ์ค่าเอง

### ด่าน 3 reTerminal เห็น Eva Kit และสั่งได้ 1 คำสั่ง
- **เป้า:** จอหน้างานแสดงค่าจากอุปกรณ์หน้างาน และคนหน้างานแตะรับทราบได้
- **เปิดตัวอย่าง:** โปรเจกต์ HMI Studio จากคาบ 9 หรือตัวอย่าง `-scene-*` ของสายตัวเอง (ใช้ฟังก์ชัน `link()` `listen()` `take()` ที่มีอยู่แล้ว)
- **ทำ:**
  1) จับคู่ reTerminal ใหม่ ติ๊ก `<PREFIX>device/eva-<เลขโต๊ะ>/cmd` เพิ่มจากหัวข้อเดิม
  2) เพิ่มโค้ดนอกบรรทัดเครื่องหมายของ HMI Studio (ตามแบบของตัวอย่าง Scene):
     ```python
     T_EVA = PREFIX + "device/eva-07/telemetry"   # ค่าจาก Eva Kit
     T_EVA_CMD = PREFIX + "device/eva-07/cmd"     # คำสั่งถึง Eva Kit
     T_EVA_ACK = PREFIX + "device/eva-07/ack"     # Eva Kit ตอบผล

     # ใน link() ต่อจาก subscribe เดิม
     mqtt.subscribe(T_EVA)
     listen()                  # อ่านก่อน subscribe ถัดไป
     mqtt.subscribe(T_EVA_ACK)

     # ใน take(topic, d)
     if topic == T_EVA:
         E["v"] = d.get("level")   # ใช้ VALUE_KEY เดียวกับฝั่ง Eva
         E["lvl"] = d.get("lvl")
         E["at"] = time.ticks_ms()

     # ปุ่มรับทราบ (ส่งเมื่อ LIVE เท่านั้น ไม่ส่งตอนจำลอง)
     L["n"] += 1
     mqtt.publish(T_EVA_CMD, json.dumps({"cmd": "ack", "id": L["n"]}))
     ```
  3) วางการ์ดหรือป้ายบนจอให้ค่าจาก Eva Kit (HMI Studio: วิดเจ็ต ข้อความ / วงโค้ง แล้ว Generate)
  4) Program to Device ลง reTerminal หมุนลูกบิดบน Eva Kit ให้ถึงอันตราย แล้วแตะรับทราบบน reTerminal
- **ผ่านเมื่อ:** หมุนลูกบิดแล้วการ์ดบน reTerminal เปลี่ยนภายใน 5 วินาที แตะรับทราบแล้ว Eva Kit ขึ้น "รับทราบแล้ว" และแผงข้อความ MQTT มีแถว `.../cmd` แล้วตามด้วย `.../ack` ที่ `id` ตรงกัน
- **บันไดช่วยเหลือ:** ① การ์ดไม่ขยับ มักเป็นเพราะชื่อหัวข้อสะกดไม่ตรงตัวต่อตัว ให้เทียบกับแถวในแผงข้อความ MQTT ② reTerminal หลุดตอนแตะ แปลว่ายังไม่ได้ติ๊กหัวข้อ `.../cmd` ตอนจับคู่ ③ ดูแบบ `ack()` ใน [`hmi-elder-care-scene-basic`](https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic) (ส่งพร้อม `id` และบอกบนจอว่ารอผล)

### ด่าน 4 รวมแล้วกรรมการยังให้ผ่าน
- **เป้า:** การรวมระบบไม่ทำให้ของเดิมพัง ของที่เพิ่มเข้ามามักทำให้ลูปช้าลงโดยเราไม่รู้ตัว ด่านนี้จึงให้กรรมการตรวจซ้ำ
- **เปิดตัวอย่าง:** ภารกิจจากคาบ 9 (ตาราง 4.2) · Scene เมนู **ไฟล์ › ตรวจ BENTO App ตามมาตรฐาน…**
- **ทำ:**
  1) ให้ Eva Kit และ reTerminal LIVE พร้อมกัน แล้วกด **เริ่ม** ภารกิจเดิมของคาบ 9
  2) สายที่มี PLC (โรงงาน ฟาร์ม): ดูการ์ด **บอร์ดอ่าน PLC** ใน Scene ว่า reTerminal ยังอ่าน Modbus ที่พอร์ต `PLC_PORT` (5020–5029) อยู่ระหว่างภารกิจ
  3) Download .py ของ reTerminal และของ Eva Kit แล้วตรวจ 13 ข้อทั้งสองไฟล์
- **ผ่านเมื่อ:** ภารกิจขึ้น **ผ่าน** ขณะที่ Eva Kit ส่งค่าอยู่ ผลตรวจ 13 ข้อของไฟล์ reTerminal ไม่แย่กว่าคาบ 9 และไฟล์ Eva Kit ผ่านข้อ 1, 3, 6, 7 และ 8
- **บันไดช่วยเหลือ:**
  ① ภารกิจเคยผ่านแต่ตอนนี้ไม่ผ่าน มักเป็นเพราะโค้ดที่เพิ่มทำให้ลูปช้า อ่าน MQTT ไม่ทัน (ช่องรับข้อความมีช่องเดียว) ให้เรียก `listen()` หลัง subscribe ทุกครั้ง และอย่า sleep นาน
  ② ข้อ 2 FAIL เพราะ topic สร้างตอนรัน ให้ดูว่าขึ้นต้นด้วย `PREFIX +` จริง
  ③ ข้อ 5 FAIL ให้แก้ป้ายเริ่มต้นให้มีทั้ง "ยังไม่มีข้อมูล / No data yet"

### ด่านบอส (ระดับ 5): ต้นแบบ v0 สามชิ้นขึ้นพร้อมกัน
- **เป้า:** สาธิตให้โค้ชดูภายใน 2 นาทีว่าข้อมูลวิ่งครบวงของหน้างาน
- **ทำ:** สาธิตตามลำดับนี้ โดยเปิดแผงข้อความ MQTT ไว้ตลอด
  1) Scene ทั้งระบบเดิน reTerminal และ Eva Kit ขึ้น LIVE (ทั้งสองชื่ออยู่ในรายการบอร์ด)
  2) ทำให้เกิดเหตุ 2 ทาง: เหตุขัดข้องใน Scene **และ** หมุนลูกบิดบน Eva Kit จนอันตราย
  3) reTerminal แสดงทั้งสองเหตุ คนหน้างานแตะรับทราบ แล้ว Eva Kit ตอบ `ack`
  4) รีเซ็ตระบบ ทุกจอกลับปกติ
  5) ชี้ในใบงาน dt-4 ว่าแต่ละขั้นวิ่งผ่านหัวข้อไหน
- **ผ่านเมื่อ:** โค้ชเห็นครบ 5 ขั้นภายใน 2 นาที และใบงาน dt-4 ข้อ 1 ข้อ 2 และเช็กลิสต์ v0 ข้อ 1, 2, 3, 5 ติ๊กครบ (ข้อ Mobile App ทำคาบ 11)
- **บันไดช่วยเหลือ:** ① ซ้อมคนเดียวก่อน 1 รอบพร้อมจับเวลา ② ถ้าขั้นไหนพัง ให้บอกว่าพังตรงไหนและเห็นจากแถวไหน (ยังนับว่าเข้าใจระบบ) ③ ถามเพื่อนสายเดียวกันให้ช่วยดูแผงข้อความระหว่างซ้อม

### ด่านลับ (ไม่บังคับ)
- **ลับ 1: ผล AI ขึ้นป้ายของ Scene** ส่งผล Edge AI ของ Eva Kit ไปที่ `<PREFIX>device/<รหัสบอร์ด>/ai/inference` ตามรูปแบบใน `ai_topic()` และ `ai_payload()` ของ [`hmi-ai-machine-vibration`](https://ide.bentoedge.com/?example=hmi-ai-machine-vibration) แล้วเปิดสวิตช์ในหน้าต่าง **ตัวจำลองอุปกรณ์** ให้การ์ด AI ขึ้น ป้ายต้องขึ้นแท็ก **ลิงก์ยังไม่ยืนยัน** อธิบายได้ว่าทำไม
- **ลับ 2: รู้เมื่อ Eva Kit เงียบ** ให้ reTerminal ขึ้น "Eva Kit ขาดการติดต่อ" เมื่อไม่มี telemetry เกิน 15 วินาที ลองถอดสาย Eva Kit ดู อิง [`aiot-s12-04-heartbeat-and-alert`](https://ide.bentoedge.com/?example=aiot-s12-04-heartbeat-and-alert) และ [`aiot-s12-05-hmi-survives-offline`](https://ide.bentoedge.com/?example=aiot-s12-05-hmi-survives-offline)
- **ลับ 3: คำสั่งที่สอง** เพิ่มปุ่มตั้งเกณฑ์ `{"cmd":"set","warn":60,"id":n}` พร้อมหน้าต่างยืนยันก่อนส่ง อิง [`aiot-s04-13-confirm-before-acting`](https://ide.bentoedge.com/?example=aiot-s04-13-confirm-before-acting) และแสดงผลจาก `.../ack` ว่า Eva Kit รับหรือปฏิเสธ
- **ลับ 4: ภารกิจของหน้างานเอง** ทำตามลับ 5 ของคาบ 9 บนหน้างานของทีม แล้วกด **เริ่ม** ขณะ Eva Kit ส่งค่าอยู่ ภารกิจต้องยังผ่าน และอธิบายได้ว่าแต่ละบรรทัดใน `pass_all` ตรวจอะไร

## 5. Design Thinking สัปดาห์นี้

ขั้น: **Prototype** · ใบงาน: [design-thinking/dt-4-prototype_th.md](../../design-thinking/dt-4-prototype_th.md)

1. ข้อ 1 ผังข้อมูล: เติมชื่อ topic จริงจากตาราง 4.1 ลงในผัง (ช่อง Mobile App เว้นไว้ก่อน เติมในคาบ 11)
2. ข้อ 2 ตาราง topic: ใช้ตารางจากด่าน 1
3. ข้อ 3 เช็กลิสต์ v0: ติ๊กตามที่สาธิตในด่านบอส
4. ข้อ 4 สิ่งที่ยังปลอมอยู่ เช่น ลูกบิดแทนเซนเซอร์จริง ภารกิจของ Scene แทนเหตุจริง ผล AI ยังทดสอบใน Emulator ของปลอมใช้ได้ในต้นแบบ แต่ต้องเขียนไว้ให้ครบ
5. เขียน 1 ประโยค: "ต้นแบบ v0 ของฉันช่วย __(คน)__ ให้รู้ __(อะไร)__ ได้เร็วขึ้นจาก __ เป็น __"

## 6. คลิปประจำสัปดาห์ (ส่งก่อนคาบถัดไป)

- **หัวข้อ:** บันทึกการแข่ง #3 (1–2 นาที) เรื่อง "ต้นแบบ v0 ของฉัน: ค่าจากหน้างานขึ้นจอ แล้วคำสั่งส่งกลับไปที่บอร์ด"
- **ต้องมีในคลิป:**
  - Eva Kit, reTerminal และ Scene ขึ้นพร้อมกันจริง
  - ชี้ topic 1 ตัวในแผงข้อความ MQTT แล้วอธิบายว่าใครส่งใครรับ
  - จุดที่ตัวเองแก้ 1 จุด เช่น ชื่อ topic ที่เคยผิดกติกา
- กติกาเต็มและเกณฑ์: [clips/README_th.md](../../clips/README_th.md)

## 7. สรุปหลังเกม (5 นาที)

จดด่านที่ผ่าน (0–5) ความมั่นใจ (1–5) ติดตรงไหน 1 ประโยค และคาบหน้าจะลองอะไร

```
s10 | ด่าน _/5 | มั่นใจ _/5 | v0: Eva ☐ reTerminal ☐ Scene ☐ ภารกิจ ☐ | ติด: ________ | คาบหน้าจะลอง: ________
```

## 8. ติดขัด?

| อาการ | ลองทำ |
|---|---|
| Eva Kit ค้าง SIM | `SCENE_IP` ว่าง · Eva Kit ไม่อยู่ Wi-Fi วงเดียวกัน · ลองต่อจากการ์ด Wi-Fi Setting ใหม่ |
| สองบอร์ดผลัดกันหลุด | client id ซ้ำ ดูกติกาข้อ 4 |
| Eva Kit ต่อได้ แต่หลุดตอนส่งแถวแรก | สิทธิ์ตอนจับคู่ไม่ครอบคลุมหัวข้อนี้ จดข้อความในแผงต่อบอร์ด แจ้งโค้ช |
| reTerminal ไม่เห็นค่าจาก Eva Kit | สะกด topic ไม่ตรงตัวต่อตัว · subscribe ก่อนต่อสำเร็จ · ลืม `listen()` หลัง subscribe |
| แตะรับทราบแล้ว reTerminal หลุด | ไม่ได้ติ๊กหัวข้อ `.../cmd` ตอนจับคู่ reTerminal |
| ได้ `.../cmd` แต่ไม่มี `.../ack` | Eva Kit ไม่ได้ subscribe `.../cmd` หรือ JSON ผิด (ดู `L["bad"]`) |
| ภารกิจเคยผ่านแต่ตอนนี้ไม่ผ่าน | ลูปช้าลงจนอ่านข้อความไม่ทัน · ฟังก์ชันส่งคำเตือนเดิมถูกลบ |
| ใส่ Modbus บน Eva Kit แล้ว `ImportError` | Eva Kit ไม่มี `modbus` ย้ายการอ่าน PLC ไปที่ reTerminal |
| ค่าบนจอเป็น 0 ตอนข้อมูลหาย | อย่าแสดง 0 ให้ขึ้น "ไม่ทราบ" หรือ "ยังไม่มีข้อมูล / No data yet" |
