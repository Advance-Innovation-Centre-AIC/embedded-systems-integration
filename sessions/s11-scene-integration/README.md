# คาบที่ 11 รวมทีมในสนาม: เอา IoT App ของฉันเข้า BENTO Scene จนได้ต้นแบบ v0

- **หลักสูตร:** Embedded Systems Integration
- **คาบที่:** 11 จาก 15 ใช้เวลา 3 ชั่วโมง
- **อุปกรณ์:** Eva Kit, reTerminal และ BENTO Scene บนโน้ตบุ๊ก กิจกรรม 1 ทำบน BENTO Emulator ต่อ Scene บนเครื่องเดียวกัน กิจกรรมอื่นลงบอร์ดของตัวเองด้วย Program to Device ส่วนขั้นที่ต่อ Scene และรับค่า Eva Kit บน reTerminal จริงเป็นโค้ชสาธิต (บอร์ดมีปัญหา: Run on Emulator ได้ทุกขั้น ส่วนการรับค่า Eva Kit บน reTerminal จริงโค้ชสาธิตเท่านั้น ไม่มีภาพสำรอง)
- **ไฟล์ Scene ของกิจกรรม 1:** [esi-board-live.bentoscene](esi-board-live.bentoscene) (ระบบ "บอร์ดจริงในซีน" มีชิ้น Eva Kit กับ reTerminal วางไว้แล้ว)
- **สไลด์:** [slides/esi-s11.html](../../slides/esi-s11.html)

<!-- glance -->
<img src="../../slides/img/ex/hmi-datacenter-scene-mid.webp" alt="ภาพหน้าจอของจริงที่เกี่ยวกับคาบนี้" width="560">

*ตัวอย่างจอหน้างานสายศูนย์ข้อมูล ป้าย **SIM Set SCENE_IP first** แปลว่ายังไม่ได้ต่อ Scene*

**ตอนจบคาบ เราจะได้:** ต้นแบบ v0 ที่ชี้ได้ว่าข้อความวิ่งจาก Eva Kit ผ่าน Scene ไปถึงจอ reTerminal และคำสั่งวิ่งกลับมาทางหัวข้อไหน (ลงบอร์ดจริงด้วย Program to Device บอร์ดมีปัญหา: ทำบน BENTO Emulator ได้ทุกขั้น)

| ชอบลงมือก่อน | ชอบอ่านหลักก่อน | ชอบดูตัวอย่างก่อน |
|---|---|---|
| วาง `examples/s11_eva_field_node.py` ในแท็บ Python แล้วกด Program to Device ลง Eva Kit (บอร์ดมีปัญหา: Run on Emulator) | อ่านหน้า "กติกาชื่อ topic" ในสไลด์ก่อน แล้วค่อยเริ่มกิจกรรม 1 | ดูภาพด้านบน แล้วบอกตัวเองว่าจอนี้ตอบคำถามอะไรให้คนหน้างาน |

ติดตรงไหนแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย
<!-- /glance -->

> หลักของคาบนี้: **ตั้งชื่อ topic ตามกติกาเดียวกันทุกบอร์ด** ตั้งผิดตัวเดียว ข้อความหายเงียบ

คาบ 8 เราทำ IoT App ตัวแรก (Eva Kit กับ reTerminal) บนโบรกเกอร์ห้องเรียน `broker.bentoedge.com` (topic ขึ้นต้น `bento/<ชื่อผู้ใช้>/`)
วันนี้ย้ายทั้งชุดเข้าหน้างานจำลองของสายตัวเอง Eva Kit เป็นอุปกรณ์หน้างาน reTerminal เป็นจอหน้างาน Scene เป็นหน้างาน เมื่อทั้งสามขึ้นพร้อมกัน เราได้ **ต้นแบบ v0**

เริ่มคาบด้วยของที่เห็นกับตาก่อน: เปิดไฟล์ Scene ที่มีชิ้น Eva Kit กับ reTerminal วางไว้ แล้วรันตัวอย่างบน Emulator ให้ค่าลูกบิดกับปุ่ม F1 ไปขึ้นบนชิ้นทันที จากนั้นค่อยเรียนกติกาของหน้างานและรวมเป็นต้นแบบ v0

วันนี้ส่วนใหญ่จะติดกันที่ชื่อ topic กับสิทธิ์ตอนจับคู่ เป็นเรื่องปกติของการย้ายเข้าหน้างาน ลองดูก่อนนะ ถ้าติด เปิดแผงข้อความ MQTT แล้วเราค่อย ๆ ไล่ด้วยกันทีละแถว

## 1. เมื่อจบคาบ ทำอะไรได้

- **LO0** วางชิ้น `board.evakit` และ `board.reterminal` ใน Scene แล้วให้ค่าจากตัวอย่างบน Emulator ไปขึ้นบนชิ้น และบอกได้ว่าแถวไหนในแผงข้อความ MQTT มาจาก **บอร์ด** แถวไหน Scene สร้างเอง
- **LO1** ตรวจและแก้ topic ของ IoT App ตัวเองตามกติกาของ Scene ได้ครบ 7 ข้อ (คำนำหน้า, `sys/` ที่สงวนไว้, ตัวพิมพ์, ความยาว, client id ไม่เกิน 23 ไบต์, พอร์ต Modbus ตามแผงต่อบอร์ด, สิทธิ์ตอนจับคู่)
- **LO2** ให้ Eva Kit ส่งค่าจากลูกบิดไปที่ `<PREFIX>dev/<ชื่อบอร์ด>/telemetry` และรับคำสั่งที่ `.../cmd` แล้วตอบที่ `.../ack`
- **LO3** ให้ reTerminal แสดงค่าจาก Eva Kit คู่กับค่าของหน้างาน และส่งคำสั่งที่ปลอดภัย 1 คำสั่งไป Eva Kit ได้ ผ่านหน้า Mobile App ที่ส่งต่อข้อความบนโน้ตบุ๊ก Scene (ฝั่ง reTerminal จริงโค้ชสาธิต ผู้เรียนลองบน Emulator)
- **LO4** ใช้ภารกิจของ Scene ตรวจซ้ำหลังรวมระบบ (ตาราง 4.2) และพิสูจน์ได้ว่าผลตรวจ 13 ข้อไม่แย่ลง
- **LO5** วาดผังข้อมูลและตาราง topic ของต้นแบบ v0 (Design Thinking ขั้น Prototype)

## 2. จังหวะ 3 ชั่วโมง (โค้ชกับนักกีฬา)

| เวลา | ช่วง | ใครทำอะไร |
|---|---|---|
| 0:00 | ดูคลิปเพื่อนและโค้ชสุ่มถามสด | เปิดคลิปลงมือของคาบ 10 สัก 2–3 คลิป ถามคนละ 1 ข้อ |
| 0:10 | ลงมือทันที: กิจกรรม 1 วางบอร์ดใน Scene แล้วดูค่าสด | ทำคนเดียวบน BENTO Emulator กับ Scene เครื่องเดียวกัน ไม่ต้องจับคู่ ไม่ต้องใช้บอร์ด |
| 0:45 | ปูพื้นก่อนกิจกรรม 2–4 รวม 4 ภาพ ภาพละราว 4 นาที (โค้ชทำ 1 นาที ผู้เรียนลอง 3 นาที) | ① client id ห้ามซ้ำ: ผู้เรียนเปิด `aiot-s10-07-disconnect-frees-id` พิมพ์ `USERNAME` `PASSWORD` ของบัญชีห้องเรียนที่บรรทัด 21–22 (ก่อนบันทึกหรือส่งงานคืนเป็นข้อความเดิม) กด Program to Device ลง Eva Kit ดูว่าชื่อว่างเมื่อไร (บอร์ดมีปัญหา: Run on Emulator) ② สิทธิ์ตอนจับคู่ Modbus และ subscribe: ผู้เรียนดูฟอร์มจับคู่ แล้วตอบว่าหัวข้อไหนต้องติ๊ก และทำไม Eva Kit อ่าน PLC ไม่ได้ ③ สัญญาหัวข้อ v0: ไล่ข้อความบนผังหนึ่งรอบ ④ หัวใจของโค้ด: โค้ชรัน `examples/s11_eva_field_node.py` บน Eva Kit คู่กับ reTerminal หมุนลูกบิดให้เตือน แล้วกด F1 รับทราบ ให้ดูข้อความวิ่งในแผงข้อความ MQTT (ถ้าบอร์ดไม่พร้อม โค้ชรันบน BENTO Emulator ดูป้ายและแผงข้อความที่ Emulator แสดงได้ ส่วนข้อความข้ามบอร์ดต้องใช้บอร์ดจริง) ผู้เรียนตอบว่าทำไมใช้หัวข้อเต็มแทน wildcard วิดีโอ MQTT 3 เรื่อง ดูเป็นการบ้าน |
| 1:05 | ลงมือ: กิจกรรม 2 | ทำคนเดียว พัก 10 นาทีหลังกิจกรรม 2 |
| 1:45 | ลงมือ: กิจกรรม 3 และ 4 | ขั้นบน reTerminal จริงโค้ชสาธิต |
| 2:20 | งานรวม: ต้นแบบ v0 | สาธิตให้โค้ชดู 2 นาที |
| 2:35 | จอแย่ vs จอดี และ LVGL ขั้น 9 | เทียบจอที่ขึ้นเลขค้างโดยไม่บอก กับจอที่บอกว่าค่ายังส่งออกไม่ได้ แล้วเติมใบงาน dt-4 |
| 2:45 | สรุปท้ายคาบ | ด่านของคาบ บันทึก 1 บรรทัด และรับโจทย์คลิปสัปดาห์นี้ |

## 3. เตรียมสนาม (ทำก่อนเริ่มกิจกรรม)

- [ ] ไฟล์ [esi-board-live.bentoscene](esi-board-live.bentoscene) อยู่ในเครื่องที่รัน Scene (กิจกรรม 1) อย่าแตกหรือแก้ไฟล์นี้
- [ ] เปิด BENTO IDE ได้ และหาตัวอย่าง `esi-eva-board-to-scene` กับ `esi-reterminal-board-to-scene` ใน Examples (กิจกรรม 1) หาไม่เจอ ใช้ไฟล์ [eva-board-to-scene.py](eva-board-to-scene.py) กับ [reterminal-board-to-scene.py](reterminal-board-to-scene.py) ในโฟลเดอร์นี้แทน
- [ ] โค้ด IoT App ของตัวเองจากคาบ 8 (ฝั่ง Eva Kit และฝั่ง reTerminal) เปิดได้ใน BENTO IDE
- [ ] โปรเจกต์ HMI Studio ที่บันทึกในคาบ 10 (`.zip`) หรือตัวอย่าง `-scene-basic` หรือ `-scene-mid` ของสายตัวเอง
- [ ] Scene แชร์แล้ว เปิดระบบของสายตัวเอง (หรือหน้างานของทีมจากคาบ 10) ส่วน reTerminal จับคู่เป็นผู้ควบคุมโดยโค้ช (สาธิต) reTerminal มีปัญหา: ใช้บอร์ด **BENTO RPi (reTerminal)** ใน BENTO Emulator แทน
- [ ] โน้ตบุ๊ก Scene มี Python 3 (`python3 --version`) และโฟลเดอร์ [`sessions/s12-mobile-app/app-template/`](../s12-mobile-app/app-template/) สำหรับกิจกรรม 3
- [ ] Eva Kit มีเฟิร์มแวร์ BENTO สำหรับ Eva Kit (MicroPython) รุ่นปัจจุบัน และต่อ Wi-Fi วงเดียวกับโน้ตบุ๊กจากการ์ด **Wi-Fi Setting** บนจอบอร์ด Eva Kit มีปัญหา: ใช้บอร์ด **PSoC Edge Eval Kit** ใน BENTO Emulator แทน
- [ ] ชื่อบอร์ด: `eva-<เลขโต๊ะ>` และ `ret-<เลขโต๊ะ>`
- [ ] ใน Scene กด **แผงช่าง** (รูปประแจ) ที่แถบบนหนึ่งครั้ง แผงข้อความ MQTT จะขึ้นล่างซ้าย (ปิดอยู่ตอนเปิดครั้งแรก)
- [ ] พิมพ์ใบงาน [design-thinking/dt-4-prototype_th.md](../../design-thinking/dt-4-prototype_th.md) หรือเปิดไว้

## 4. กิจกรรมของวันนี้ (ทำคนเดียวได้ทุกกิจกรรม)

กิจกรรมที่ผ่านคือระดับของวันนี้ (0–5) จดไว้ตอนสรุปท้ายคาบ ติดเกิน 5 นาที ดูหัวข้อ "ติดขัด?" ท้ายใบงานฉบับเว็บ แล้วค่อยเรียกโค้ช กิจกรรม 1 ทำบน BENTO Emulator ต่อ Scene บนเครื่องเดียวกัน กิจกรรม 2 ขั้นจับคู่และส่งค่าทำบน Eva Kit ของตัวเอง บอร์ดมีปัญหา: Run on Emulator

### ด่านของคาบ (โค้ชติ๊ก)
- [ ] **ด่าน 1** เปิดไฟล์ `esi-board-live.bentoscene` ใน Scene แล้วโค้ชเห็นเลข **ปุ่มหมุน (%)** บนชิ้น Eva Kit เปลี่ยนตามลูกบิดของ Emulator และแถว `esi/rt1/state` ที่ช่อง **ที่มา** เป็น **บอร์ด** (กิจกรรม 1)
- [ ] **ด่าน 2** ตาราง topic ในใบงาน dt-4 ข้อ 2 ติ๊กผ่านครบ 7 กติกา และบอกได้ว่า telemetry ของเราคือ `<PREFIX>dev/<ชื่อ>/telemetry` (กิจกรรม 2)
- [ ] **ด่าน 3** ชี้เส้นทาง 6 ขั้นของต้นแบบ v0 บนผังได้ครบ และป้าย Eva ขึ้น **Eva: ข้อมูลขาด** ตอนปิดหน้าแอปส่งต่อ (งานรวม บอร์ดมีปัญหา: ชี้บนผังพอ)

ข้อไหนยังไม่ผ่าน โค้ชเขียน "ไปต่อ 1 ข้อ" ให้หนึ่งบรรทัด แฟ้มหลักฐานของคาบนี้มี 3 ชิ้น: ภาพ Scene ที่ชิ้น Eva Kit ขึ้นค่าลูกบิด (ปิดชื่อเครื่องด้วยกล่องทึบ) ตาราง topic ที่ติ๊กครบ และผังเส้นทาง 6 ขั้นของต้นแบบ v0

### คำศัพท์ 5 คำ
| คำ | ความหมาย |
|---|---|
| ชิ้น | ของบนพื้นของ Scene ที่แทนอุปกรณ์จริง ชนิด `board.evakit` คือ Eva Kit ชนิด `board.reterminal` คือ reTerminal |
| topic | ชื่อที่อยู่ของข้อความ เช่น `esi/eva1/state` ตัวพิมพ์ต่างกันก็เป็นคนละ topic |
| client id | ชื่อของบอร์ดตอนต่อ broker ห้ามซ้ำกับบอร์ดอื่น ยาวไม่เกิน 23 ไบต์ |
| ที่มา | ช่องในแผงข้อความ MQTT บอกว่าแถวนั้นมาจาก **บอร์ด** หรือ **Scene** สร้างเอง (ป้าย **จำลอง**) |
| ข้อมูลเก่า | ค่าที่หยุดอัปเดตแล้ว จอต้องบอกให้รู้ ห้ามแสดงเหมือนค่าปกติ |

### กิจกรรม 1 วางบอร์ดใน Scene แล้วดูค่าสด (Eva Kit และ reTerminal)
- **เป้า:** ค่าลูกบิดของ Eva Kit และปุ่ม F1 ของ reTerminal จากตัวอย่างบน BENTO Emulator ไปขึ้นบนชิ้นบอร์ดใน Scene ให้เห็นกับตา กิจกรรมนี้ยังไม่ต้องใช้กติกาในตาราง 4.0
- **ทาง:** โหมด 1 ของคาบ 9 (Emulator บนเครื่องเดียวกัน) ทางหลัก**ไม่จับคู่ BENTO IDE** (มีทางเลือกจับคู่หลังขั้น 4 ใช้กับ Emulator เท่านั้น โหมด 1 ใช้กับบอร์ดจริงไม่ได้) ใช้ไฟล์ [esi-board-live.bentoscene](esi-board-live.bentoscene) ซึ่งผูกชิ้น Eva Kit ไว้กับหัวข้อ `esi/eva1/state` และชิ้น reTerminal ไว้กับ `esi/rt1/state`
- **ทาย:** ก่อนมีโปรแกรมไหนส่งข้อความมา การ์ดค่าของสองชิ้นจะขึ้นเลขอะไร หมุนลูกบิดเกิน 70 แล้วชิ้น Eva Kit จะเปลี่ยนอย่างไร
- **ทำ:**
  1) บันทึกงานที่เปิดอยู่ใน Scene ก่อน แล้วกด **ไฟล์** › **เปิด…** เลือก `esi-board-live.bentoscene` กด **เปิด** (อย่าดับเบิลคลิกไฟล์จาก Finder หรือ File Explorer)

     <img src="../../slides/img/steps/s11/s11-open-file.webp" alt="เลข 1 เมนู ไฟล์ เปิด เลข 2 ไฟล์ esi-board-live.bentoscene เลข 3 ปุ่ม Open" width="720">

     *① กด **ไฟล์ › เปิด…** ② เลือก `esi-board-live.bentoscene` ③ กด **Open** (ภาพจาก Linux กล่องเลือกไฟล์บน Mac และ Windows หน้าตาต่างกัน)*

  2) หาชิ้น Eva Kit: ที่แท็บ **อุปกรณ์** ด้านล่าง ① พิมพ์ `Evaluation` ในช่องค้น (ไม่เห็นแถบนี้ กด **B**) ② การ์ด **บอร์ด PSoC Edge Evaluation Kit** คือชิ้นนี้ ③ คลิกชิ้น Eva Kit บนพื้น ④ แผงขวาบรรทัด **ชนิด** เป็น `board.evakit` และ **รหัสในไฟล์** เป็น `eva1`

     <img src="../../slides/img/steps/s11/s11-place-1-palette-eva.webp" alt="เลข 1 ช่องค้น Evaluation เลข 2 การ์ดบอร์ด เลข 3 ชิ้น Eva Kit บนพื้น เลข 4 ชนิด board.evakit" width="720">

     *① พิมพ์ในช่องค้น ② การ์ดที่เจอ ③ คลิกชิ้นบนพื้น ④ แผงขวาบอกชนิด `board.evakit`*

  3) หาชิ้น reTerminal: ① พิมพ์ `reTerminal` ② การ์ด **เกตเวย์ BENTO IIoT (reTerminal)** ที่มีป้าย TESAIoT (ไม่ใช่ **จอ reTerminal (เกตเวย์ HMI)**) ③ คลิกชิ้น reTerminal ④ **ชนิด** เป็น `board.reterminal` และ **รหัสในไฟล์** เป็น `rt1`

     <img src="../../slides/img/steps/s11/s11-place-2-palette-reterminal.webp" alt="เลข 1 ช่องค้น reTerminal เลข 2 การ์ดเกตเวย์ เลข 3 ชิ้น reTerminal ป้ายไม่ส่งข้อมูล เลข 4 ชนิด board.reterminal" width="720">

     *① พิมพ์ในช่องค้น ② การ์ดที่มีป้าย TESAIoT ③ คลิกชิ้นบนพื้น ④ แผงขวาบอกชนิด `board.reterminal`*

  4) เลือกโหมด 1 แล้วคัดลอก 5 บรรทัด
     - **4.1** ใน **BENTO Scene** แถบบนด้านขวา กด **ตั้งค่า**
     - **4.2** ในหน้าตั้งค่า กด **การเชื่อมต่อ**
     - **4.3** กด **เครือข่าย**
     - **4.4** กด **เปิดตัวช่วยตั้งค่า**
     - **4.5** ในกล่อง **ตัวช่วยตั้งค่า** กดการ์ด **Emulator บนเครื่องเดียวกัน**
     - **4.6** กด **✕** มุมขวาบนของกล่อง (หน้าตั้งค่ายังเปิดอยู่ ให้ปิดด้วย)
     - **4.7** ใน **BENTO Scene** แผงซ้าย **ต่อบอร์ด** กด **▸ วิธีต่อบอร์ดใหม่**
     - **4.8** เลื่อนแผงซ้ายลงจนเห็นกล่องโค้ด 5 บรรทัด
     - **4.9** กดไอคอน **คัดลอก** มุมขวาบนของกล่องโค้ด
     - **ควรเห็น:** กล่องโค้ดมี 5 บรรทัด ตั้งแต่ `BROKER` ถึง `PREFIX` (คัดลอกไว้แล้ว ใช้ในขั้น 5 และ 6)

     <img src="../../slides/img/steps/s09/s09-modes-1-emulator.webp" alt="ตัวช่วยตั้งค่า เลข 1 การ์ด Emulator บนเครื่องเดียวกัน เลข 2 ป้ายผ่าน เลข 3 BROKER = 127.0.0.1" width="600">

     *① เลือกการ์ดนี้ ② ป้าย **ผ่าน** แปลว่าพร้อม ③ โปรแกรมบน Emulator ใช้ `BROKER = 127.0.0.1`*

     > **ทางเลือก (Scene 0.7.4 ขึ้นไป, Emulator เท่านั้น): จับคู่ Emulator แทนการวาง 5 บรรทัด**
     > - ก) ใน **BENTO Scene** ที่ตั้งรหัสลับแล้ว (คาบ 9) ใต้แถบบน กดป้าย **แชร์แล้ว** หน้าต่าง **แชร์และจับคู่** เปิดขึ้น
     > - ข) ในหน้าต่างนั้น แถวปุ่มด้านบน กด **จับคู่ BENTO IDE**
     > - ค) ในหน้าต่างที่ขึ้น คัดลอกข้อความ QR (ห้ามโพสต์หรือส่งภาพต่อ)
     > - ง) สลับไป **BENTO IDE**
     > - จ) ใน **BENTO IDE** แถบเครื่องมือด้านบน กดปุ่ม **BENTO Scene**
     > - ฉ) คลิกช่อง **QR text** แล้ววางข้อความ QR ที่คัดลอกในข้อ ค
     > - ช) กด **Pair**
     > - ซ) ใน **BENTO IDE** แถบบน กด **Welcome**
     > - ฌ) กดการ์ด **PSoC Edge Eval Kit**
     > - ญ) แถบเครื่องมือด้านบน กด **Examples**
     > - ฎ) พิมพ์ `esi-eva-board-to-scene` ในช่องค้น
     > - ฏ) กด **Open in Python** (ไม่ต้องวางบรรทัดใด)
     > - ฐ) เหนือช่องโค้ด กด **▶ Run on Emulator**
     > - ฑ) ใน **BENTO Emulator** แผง **Virtual Hardware Console** ลากลูกบิด POTEN
     > - **ควรเห็น:** ใน **BENTO Scene** ชิ้น **Eva Kit** ขยับตามลูกบิด
     >
     > <img src="../../slides/img/steps/s09/s09-p24e-shared-on-0073.webp" alt="หน้าต่าง Sharing and pairing เลข 1 ข้างปุ่ม Pair BENTO IDE" width="480">
     >
     > *① ปุ่ม **จับคู่ BENTO IDE** ของข้อ ข (ภาพเป็นจอภาษาอังกฤษ ปุ่มชื่อ **Pair BENTO IDE**)*
     >
     > ชิ้นค้าง 0: ดูว่า Scene เป็นรุ่น 0.7.4 ขึ้นไป หรือจับคู่ใหม่ที่ข้อ ก–ช บอร์ดจริงใช้ทางนี้ไม่ได้ ให้ทำตามการ์ดจับคู่ของคาบ 9

  5) รันตัวอย่าง Eva Kit บน Emulator <!-- emu-ok: Scene mode-1 teaching -->
     - **5.1** สลับไป **BENTO IDE**
     - **5.2** ใน **BENTO IDE** แถบบน กด **Welcome**
     - **5.3** กดการ์ด **PSoC Edge Eval Kit** (ถ้ายังไม่เลือก ลิงก์ขึ้น "Pick your board first")
     - **5.4** แถบเครื่องมือด้านบน กด **Examples**
     - **5.5** พิมพ์ [`esi-eva-board-to-scene`](https://ide.bentoedge.com/?example=esi-eva-board-to-scene) ในช่องค้น
     - **5.6** กด **Open in Python** (หาไม่เจอ: คัดลอกทั้งไฟล์ [`sessions/s11-scene-integration/eva-board-to-scene.py`](eva-board-to-scene.py) วางแทนโค้ดในแท็บ **Python** แล้วกลับไปคัดลอก 5 บรรทัดในข้อ 4.9 ใหม่)
     - **5.7** ใน **BENTO IDE** แท็บ **Python** ลากเลือกบรรทัด 1–6 (`SCENE_IP = ""` ถึง `PREFIX = "esi/"`)
     - **5.8** กด **Cmd+V** (Windows: Ctrl+V) วาง 5 บรรทัดที่คัดลอกจาก **BENTO Scene** ในข้อ 4.9 ทับ (เช็ก: บรรทัด 1 ขึ้นต้น `BROKER =` และมี `PREFIX` บรรทัดเดียว)
     - **5.9** เหนือช่องโค้ด กด **▶ Run on Emulator**
     - **5.10** ใน **BENTO Emulator** แผง **Virtual Hardware Console** หมุน POTEN ไป 50
     - **5.11** หมุนต่อให้เกิน 70
     - **ควรเห็น:** จอ Emulator ขึ้น **linked** และใน **BENTO Scene** เลขบนชิ้น Eva Kit ตามลูกบิด

     <img src="../../slides/img/steps/s11/s11-real-eva-emulator-pot50.webp" alt="Emulator Eva Kit สถานะ linked เลข 1 ที่ Pot 50 เปอร์เซ็นต์" width="480">

     *① หลังรันแล้วหมุน POTEN ไป 50 การ์ด **Pot** บนจอขึ้น 50 %*

     <img src="../../slides/img/steps/s11/s11-real-eva-pot50.webp" alt="ซ้าย Emulator Pot 50 เลข 1 ขวา Scene ชิ้น Eva Kit Knob 50 เลข 2" width="720">

     *`"pot": v["pot"]` ในโค้ดส่งค่าเดียวกันไปสองที่: ① **Pot 50 %** บนจอ ② **Knob (%) 50** บนชิ้น (จอไทยชื่อ **ปุ่มหมุน (%)**)*

     <img src="../../slides/img/steps/s11/s11-real-eva-pot91-warning.webp" alt="เลข 1 Pot 91 เลข 2 warning: 1 เลข 3 ชิ้น Eva Kit ใน Scene มีสามเหลี่ยมเตือน" width="720">

     *`v["warning"] = 1 if v["pot"] >= WARN_POT else 0`: ① Pot 91 % เกินเกณฑ์ ② จอขึ้น **warning: 1** ③ ชิ้นใน Scene ขึ้น Knob 91 กับสามเหลี่ยมเตือน*

  6) รันตัวอย่าง reTerminal บน Emulator แล้วกด F1 <!-- emu-ok: Scene mode-1 teaching -->
     - **6.1** ใน **BENTO IDE** แถบบน กด **Welcome**
     - **6.2** กดการ์ด **BENTO RPi (reTerminal)**
     - **6.3** แถบเครื่องมือด้านบน กด **Examples**
     - **6.4** พิมพ์ [`esi-reterminal-board-to-scene`](https://ide.bentoedge.com/?example=esi-reterminal-board-to-scene) ในช่องค้น
     - **6.5** กด **Open in Python** (หาไม่เจอ: คัดลอกทั้งไฟล์ [`sessions/s11-scene-integration/reterminal-board-to-scene.py`](reterminal-board-to-scene.py) วางแทน แล้วกลับไปคัดลอก 5 บรรทัดในข้อ 4.9 ใหม่)
     - **6.6** ใน **BENTO IDE** แท็บ **Python** ลากเลือกบรรทัด 1–6 (`SCENE_IP = ""` ถึง `PREFIX = "esi/"`)
     - **6.7** กด **Cmd+V** (Windows: Ctrl+V) วาง 5 บรรทัดที่คัดลอกจาก **BENTO Scene** ในข้อ 4.9 ทับ (คลิปบอร์ดเปลี่ยนแล้วให้คัดลอกใหม่ เช็ก: บรรทัด 1 ขึ้นต้น `BROKER =` และมี `PREFIX` บรรทัดเดียว)
     - **6.8** เหนือช่องโค้ด กด **▶ Run on Emulator**
     - **6.9** ใน **BENTO Emulator** แผง **Virtual Hardware Console** แถว USER BUTTONS กด **F1** ค้างไว้
     - **6.10** สลับไป **BENTO Scene**
     - **6.11** ใน **BENTO Scene** แถบบน กด **แผงช่าง** (รูปประแจ ถ้าแผงข้อความ MQTT ยังไม่ขึ้น)
     - **ควรเห็น:** ชิ้น reTerminal ขึ้นค่า F1 และแผงข้อความ MQTT ล่างซ้ายมีแถว `esi/rt1/state`

     <img src="../../slides/img/steps/s11/s11-real-rt-idle.webp" alt="ซ้าย Emulator reTerminal USR LED off เลข 1 ขวา Scene USR LED 0 เลข 2" width="720">

     *ก่อนกด F1: ① **USR LED: off** บนจอ ② **USR LED 0** บนชิ้น*

     <img src="../../slides/img/steps/s11/s11-real-rt-f1-usrled.webp" alt="เลข 1 ปุ่ม F1 เลข 2 USR LED on เลข 3 Key F1 1 เลข 4 USR LED 1" width="720">

     *① กด **F1** ค้าง ② จอขึ้น **USR LED: on** ③ ชิ้นขึ้น **Key F1 1** ④ และ **USR LED 1***

     <img src="../../slides/img/steps/s11/s11-live-4-mqtt-source-column.webp" alt="แผงข้อความ MQTT เลข 1 ช่องที่มา เลข 2 แถวบอร์ด เลข 3 แถว Scene จำลอง" width="720">

     *① ช่อง **ที่มา** ② แถว `esi/rt1/state` มาจาก **บอร์ด** ③ แถว `esi/rt1/seen` มาจาก **Scene** ป้าย **จำลอง***

  7) **อ่าน:** หา `contract()` ในตัวอย่าง Eva Kit คีย์ `pot` คือเลขบนการ์ด **ปุ่มหมุน** ส่งไปที่ `esi/eva1/state` **แก้ 1 จุด:** แก้ `WARN_POT = 70` เป็น 50 ทายก่อนว่าเตือนจะขึ้นที่เท่าไร แล้วรันใหม่ **ลองแล้วจด:** กด **Stop** ที่ตัวอย่าง Eva Kit แล้วจดว่าชิ้น Eva ใน Scene ขึ้นอะไร ค้างเลขเดิม หรือบอกว่าออฟไลน์ (ใช้ต่อในหัวข้อ "จอแย่ vs จอดี" ตอนผู้สอนลองบน Emulator ชิ้นค้างเลขสุดท้าย ไม่ขึ้นออฟไลน์)
  8) **ทำเอง (หน้างานของทีม):** **ไฟล์ › เปิดล่าสุด** เลือกหน้างานของทีมจากคาบ 10 (ยังไม่มี ใช้ **ถังน้ำของฉัน** ไฟล์ที่เพื่อนส่งมาใช้ **ไฟล์ › เปิด…**) กด **B** ค้น `Evaluation` แล้วลากการ์ดลงจุดที่ Eva Kit ของฉันแทนในหน้างานจริง กด **Enter** ตั้งชื่อให้มีชื่อบอร์ด เช่น `ทุ่นวัดน้ำ eva-07` ข้างบ่อ, `จุดแพ็ก eva-07` ที่สายพาน หรือ `RFID สถานี 2 eva-07` แล้วกด **B** ออก กด **Cmd+S** (Windows: Ctrl+S) ดูข้อความ **บันทึกโปรเจกต์แล้ว** จากนั้นกด **เปลี่ยนระบบ** เลือก **ฟาร์มผัก** แล้ว **ไฟล์ › เปิดล่าสุด** กลับมาที่โปรเจกต์เดิม หน้างานที่ต้องสแกน เช่น ออเดอร์ หรือแม่พิมพ์ ใช้ลูกบิดหรือปุ่มบน Eva Kit แทนไปก่อน แล้วจดในใบงาน dt-4 ข้อ 4 ว่าเป็นของที่ยังปลอม

     <img src="../../slides/img/guide/p7_machine-control_s7.webp" alt="โหมดสร้างของหน้างานเครื่องจักร แถบอุปกรณ์อยู่ด้านล่าง" width="720">

     *โหมดสร้าง (กด **B**): แถบ **อุปกรณ์** ด้านล่างคือที่ค้นและลากการ์ดลงหน้างาน (ภาพจาก Scene รุ่นก่อน)*

     <img src="../../slides/img/guide/bs_pjmenu_b20.webp" alt="เมนูไฟล์ของ Scene มีโปรเจกต์ Scene ใหม่ เปิด และเปิดล่าสุด" width="720">

     *เมนู **ไฟล์**: **เปิดล่าสุด** ใช้เปิดหน้างานของทีมกลับมา (ภาพจาก Scene รุ่นก่อน)*
- **ควรเห็น:** หลังเปิดไฟล์ ชิ้น Eva Kit กับ reTerminal อยู่บนพื้น การ์ดค่าทุกช่องเป็น 0 ป้ายข้างชิ้น reTerminal เขียน **ไม่ส่งข้อมูล** หลังรันตัวอย่าง Eva Kit ช่อง **Pot** บนจอกับ **ปุ่มหมุน (%)** บนชิ้นเป็นเลขเดียวกัน เกิน 70 ช่อง Scene บนจอขึ้น **warning: 1** และชิ้นมีสามเหลี่ยมเตือนสีเหลือง ไมค์ขึ้น **--** บนจอ Emulator และ **เสียง (%) 0** บนชิ้น เป็นปกติ กด F1 ค้างแล้วชิ้น reTerminal ขึ้น **ปุ่ม F1 1** และ **ไฟ USR 1** แผงข้อความ MQTT มีแถว `esi/rt1/state` ที่ช่อง **ที่มา** เป็น **บอร์ด** และแถว `esi/rt1/seen` เป็น **Scene** ป้าย **จำลอง** (ป้าย **Simulated** ในแผงซ้ายยังไม่เปลี่ยนตาม ให้ดูช่อง **ที่มา**) หน้างานของทีมเปิดกลับมาแล้วชิ้นยังอยู่ คำนำหน้าหัวข้อยังเป็นค่าเดิม
- **ผ่านเมื่อ:** โค้ชเห็นเลขบนชิ้น Eva Kit เปลี่ยนตามลูกบิด และผู้เรียนชี้ได้ว่าแถวไหนมาจาก **บอร์ด** แถวไหน Scene สร้างเอง
- **ติดขัด:** ชิ้นค้าง 0 ทั้งที่รันตัวอย่างแล้ว (ทางหลัก) คัดลอก 5 บรรทัดจากแผง **ต่อบอร์ด** (ขั้น 4) ใหม่ แล้ววางทับตั้งแต่บรรทัด `BROKER =` ถึง `PREFIX =` (ยังไม่เคยวาง: บรรทัด 1–6 `SCENE_IP = ""` ถึง `PREFIX = "esi/"`) เช็ก: บรรทัด 1 ขึ้นต้น `BROKER =` และมี `PREFIX` บรรทัดเดียว ใช้ทางเลือกจับคู่ ดูท้ายกล่องทางเลือก จอตัวอย่างขึ้น **NO BROKER** แปลว่ายังไม่ได้วาง 5 บรรทัด อย่าแก้ **รหัสในไฟล์** ของชิ้น เพราะหัวข้อ MQTT จะเปลี่ยนตาม ชิ้นที่ลากลงเองในหน้างานของทีมยังไม่ผูกกับหัวข้อ ค่าจึงไม่ขึ้น เป็นเรื่องปกติของวันนี้
<!-- coach: เส้นทางบอร์ดจริงเข้า Scene มากับ Scene 0.7.4 -->
- **ยังไม่ได้ลองในห้อง:** ขั้นคัดลอก 5 บรรทัดในโหมด 1 กับไฟล์นี้ และผลเมื่อกด Stop ถ้าเห็นต่างจากที่เขียน จดบอกโค้ช ไฟล์นี้ใช้ถึงกิจกรรม 1 เท่านั้น

### 4.0 กติกา 7 ข้อของหน้างาน (ใช้กิจกรรม 2 ถึงงานรวม)

เปิดตารางนี้ค้างไว้ได้เลย Scene ไม่ได้บอกเราทุกครั้งว่าตั้งชื่อผิด บางข้อพลาดแล้วแค่ไม่มีข้อความมาเฉย ๆ

| # | กติกา | ตัวอย่างถูก | ตัวอย่างผิด |
|---|---|---|---|
| 1 | ทุก topic ขึ้นต้นด้วย `PREFIX` ของระบบ มี `/` ปิดท้าย | `elder/dev/eva-07/telemetry` | `bento/team07/telemetry` |
| 2 | `<PREFIX>sys/` สงวนไว้ให้ Scene และรายงานของบอร์ดเอง ห้ามตั้ง topic ของเราขึ้นต้นด้วย `sys/` | `elder/dev/eva-07/ack` | `elder/sys/eva-07/ack` |
| 3 | ตัวอักษรอังกฤษพิมพ์เล็ก ตัวเลข ขีดล่าง ไม่เว้นวรรค<br>topic ไม่เกิน 127 ไบต์<br>ข้อความถึงบอร์ดไม่เกิน 255 ไบต์ | `do_mgl` | `DO mg/L` |
| 4 | บอร์ดที่จับคู่แล้ว: client id **ต้องเท่ากับชื่อที่จับคู่** (ส่ง `client_id=None` แล้วบอร์ดใช้ชื่อนั้นเอง)<br>ตัวที่ไม่จับคู่ เช่น แอป: ห้ามซ้ำและห้ามเป็นชื่อบอร์ด<br>ทุกตัวไม่เกิน 23 ไบต์ ใช้ A-Z a-z 0-9 `_` `-` | จับคู่เป็น `eva-07` แล้วต่อด้วย `client_id=None` | จับคู่เป็น `eva-07` แต่ต่อด้วย `client_id="elder-eva-07"` (Scene ไม่ให้เข้า) |
| 5 | Modbus TCP ใช้พอร์ตตาม `PLC_PORT` ในกล่อง 5 บรรทัดของแผงต่อบอร์ด (แต่ละเครื่องต่างกัน เช่น 5020) ต้นแบบ v0 ให้ reTerminal เป็นผู้อ่าน PLC (Eva Kit ไม่มี Modbus ใช้ MQTT อย่างเดียว) | `PLC_PORT` ตามกล่อง เช่น `5020` | `PLC_PORT = 502` |
| 6 | บอร์ดที่จับคู่ส่งได้เฉพาะในพื้นที่ของตัวเอง `<PREFIX>dev/<ชื่อที่จับคู่>/…` ส่วน `gateway/status` และคำสั่งของชุดต้องจับคู่เป็น **ผู้ควบคุม** และติ๊กหัวข้อนั้น ส่งนอกนี้ถูกตัดทันที | reTerminal ส่งคำสั่งที่ `elder/dev/ret-07/out/cmd` และติ๊ก `elder/gateway/status` | reTerminal ส่ง `elder/dev/eva-07/cmd` (พื้นที่ของ Eva Kit) |
| 7 | subscribe ได้เฉพาะพื้นที่ของตัวเองและหัวข้อของระบบ ฟังพื้นที่ของบอร์ดอื่นถูกตัดทันที ใช้หัวข้อเต็มทีละหัวข้อ และอย่า subscribe หัวข้อที่ตัวเองส่ง | `mqtt.subscribe(T_EVA)` (`elder/dev/ret-07/in/eva`) | reTerminal `mqtt.subscribe("elder/dev/eva-07/telemetry")` หรือ `mqtt.subscribe("elder/#")` |

> ที่มา: หัวไฟล์ [`hmi-datacenter-scene-mid`](https://ide.bentoedge.com/?example=hmi-datacenter-scene-mid) ("ไม่ subscribe หัวข้อที่เราส่ง")

### 4.1 สัญญาหัวข้อของต้นแบบ v0 (ทุกสายใช้รูปเดียวกัน)

บอร์ดที่จับคู่กับ Scene มีพื้นที่ของตัวเองคือ `<PREFIX>dev/<ชื่อที่จับคู่>/` ส่งและฟังได้ในนี้ บวก `gateway/status` ของผู้ควบคุม และหัวข้อของระบบ แต่ฟังพื้นที่ของบอร์ดอื่นไม่ได้ reTerminal จึงฟัง Eva Kit ตรง ๆ ไม่ได้
เราให้หน้า Mobile App ที่เปิดบนโน้ตบุ๊ก Scene เป็นตัวส่งต่อ หน้านี้ต่อ Scene ทาง 127.0.0.1 ของเครื่องเดียวกัน Scene จึงให้ฟังและส่งได้ทุกหัวข้อ

| หัวข้อ | ใครส่งถึงใคร | ข้อมูล (JSON ไม่เกิน 255 ไบต์) |
|---|---|---|
| `<PREFIX>dev/<eva>/telemetry` | Eva Kit ส่งถึง Mobile App | `{"dev":"eva-07","seq":12,"level":73,"lvl":1,"alarms":[]}` |
| `<PREFIX>dev/<eva>/cmd` | Mobile App ส่งถึง Eva Kit (ปุ่มของแอปเอง หรือคำสั่งที่ส่งต่อจาก reTerminal) | `{"cmd":"ack","id":5}` หรือ `{"cmd":"set","warn":60,"id":6}` |
| `<PREFIX>dev/<eva>/ack` | Eva Kit ส่งถึง Mobile App | `{"id":5,"ok":1,"why":"acked"}` |
| `<PREFIX>dev/<ret>/in/eva` | Mobile App ส่งถึง reTerminal (สำเนา telemetry ของ Eva Kit) | เหมือน telemetry |
| `<PREFIX>dev/<ret>/in/ack` | Mobile App ส่งถึง reTerminal (สำเนา ack ของ Eva Kit) | เหมือน ack |
| `<PREFIX>dev/<ret>/out/cmd` | reTerminal ส่งถึง Mobile App ซึ่งส่งต่อไป `<PREFIX>dev/<eva>/cmd` | `{"cmd":"ack","id":5}` |
| หัวข้อของระบบ เช่น `elder/alarms` | Scene ส่งถึง reTerminal | ตามหัวไฟล์ของตัวอย่างสายตัวเอง |
| `<PREFIX>gateway/status` | reTerminal ส่งถึง Scene (ภารกิจตรวจ) | `{"board":…,"n":…,"alarms":[…]}` ตามตัวอย่างของสาย |

> `<eva>` และ `<ret>` คือชื่อที่จับคู่ เช่น `eva-07` และ `ret-07`
> **reTerminal เห็น Eva Kit เฉพาะตอนที่หน้าแอปเปิดค้างอยู่บนโน้ตบุ๊ก Scene** ปิดหน้าแอปเมื่อไร ค่าของ Eva Kit บน reTerminal หยุดเปลี่ยนทันที

> **เรื่องความปลอดภัยที่ต้องรู้:** โปรแกรมใดก็ได้บนโน้ตบุ๊ก Scene ที่ต่อทาง 127.0.0.1 ส่งข้อความแทนบอร์ดไหนก็ได้ เพราะ Scene ไม่ตรวจว่าใครเป็นใครบนเครื่องของตัวเอง แบบนี้พอสำหรับห้องแล็บ แต่ใช้กับหน้างานจริงไม่ได้ หน้างานจริงต้องรู้ทุกครั้งว่าข้อความมาจากใคร

### 4.2 ตารางสายอุตสาหกรรม: Eva Kit วัดอะไร reTerminal แสดงอะไร

| สาย | Eva Kit วัดอะไร (อิงตัวอย่าง) | `VALUE_KEY` ที่แนะนำ | reTerminal: จอฐาน | ภารกิจของ Scene ที่ใช้ตรวจซ้ำ |
|---|---|---|---|---|
| โรงงานและเครื่องจักร | การสั่นจาก IMU [`aiot-s07-01-imu-vibration-monitor`](https://ide.bentoedge.com/?example=aiot-s07-01-imu-vibration-monitor) (เพิ่มเติม: Edge AI [`hmi-ai-machine-vibration`](https://ide.bentoedge.com/?example=hmi-ai-machine-vibration)) | `vib_rms` | [`hmi-machine-control-scene-mid`](https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid) หรือจอ Studio จากคาบ 10 | `air_low` ของ `hmi-industry-scene-basic` ผ่านแล้ว, `curtain_stop` ดูผลกับโค้ช |
| ฟาร์มและบ่อปลา | ลูกบิดแทนหัววัดออกซิเจนในน้ำ ([`hmi-farm-fish-pond`](https://ide.bentoedge.com/?example=hmi-farm-fish-pond)) | `soil_pct` หรือ `do_pct` | [`hmi-farm-scene-mid`](https://ide.bentoedge.com/?example=hmi-farm-scene-mid) | `fail_safe_soil` ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 |
| ดูแลผู้สูงอายุและสุขภาพ | การล้มจาก IMU [`aiot-s06-02-imu-fall-detection`](https://ide.bentoedge.com/?example=aiot-s06-02-imu-fall-detection) หรือเสียงไอ [`hmi-ai-cough-monitor`](https://ide.bentoedge.com/?example=hmi-ai-cough-monitor) | `fall` หรือ `tilt_deg` | [`hmi-healthcare-scene-mid`](https://ide.bentoedge.com/?example=hmi-healthcare-scene-mid), [`hmi-medical-devices-scene-basic`](https://ide.bentoedge.com/?example=hmi-medical-devices-scene-basic) หรือ [`hmi-elder-care-scene-mid`](https://ide.bentoedge.com/?example=hmi-elder-care-scene-mid) | `med_cabinet` ของ `hmi-elder-care-scene-basic` ผ่านแล้ว, `ai_cough_trend` ของ `hmi-healthcare-scene-mid` ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10, `stale_not_normal` ของ `hmi-healthcare-scene-mid` ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 |
| อาคาร พลังงาน และเมือง | ระดับเสียงจากไมค์ [`aiot-s08-02-mic-sound-level-meter`](https://ide.bentoedge.com/?example=aiot-s08-02-mic-sound-level-meter), ลูกบิดแทน CO2 หรือลูกบิดแทนฝุ่น PM2.5 (เกณฑ์จากความสามารถเพิ่มเติม C ของคาบ 3 [`s03_pm25_alert.py`](../s03-eva-sense/examples/s03_pm25_alert.py) ส่งค่าเฉลี่ย ไม่ใช่ค่าทันที) | `noise_db` `co2_ppm` หรือ `pm25` | [`hmi-city-ops-scene-mid`](https://ide.bentoedge.com/?example=hmi-city-ops-scene-mid), [`hmi-environment-scene-mid`](https://ide.bentoedge.com/?example=hmi-environment-scene-mid), [`hmi-datacenter-scene-mid`](https://ide.bentoedge.com/?example=hmi-datacenter-scene-mid), [`hmi-energy-scene-basic`](https://ide.bentoedge.com/?example=hmi-energy-scene-basic) หรือ [`hmi-building-scene-basic`](https://ide.bentoedge.com/?example=hmi-building-scene-basic) | `overvoltage` ของ `hmi-energy-scene-basic` และ `server_room_hot` ของ `hmi-building-scene-basic` ผ่านแล้ว, `stale_gauge` ของ `hmi-environment-scene-mid` ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10, `meter_comm` ของ `hmi-building-scene-basic` ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10, `sec_retained` ของ `hmi-energy-scene-basic` ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 |
| คลังสินค้า ความปลอดภัย และร้านค้า | ลูกบิดแทนอุณหภูมิห้องเย็น ([`aiot-s10-08-real-sensor-leaves-the-board`](https://ide.bentoedge.com/?example=aiot-s10-08-real-sensor-leaves-the-board)) หรือการเอียงกล่องจาก IMU | `temp_c` หรือ `tilt_deg` | [`hmi-logistics-scene-mid`](https://ide.bentoedge.com/?example=hmi-logistics-scene-mid), [`hmi-security-scene-mid`](https://ide.bentoedge.com/?example=hmi-security-scene-mid), [`hmi-pos-scene-basic`](https://ide.bentoedge.com/?example=hmi-pos-scene-basic) หรือ [`hmi-fuel-station-scene-mid`](https://ide.bentoedge.com/?example=hmi-fuel-station-scene-mid) | `fridge_door` ของ `hmi-pos-scene-basic` ผ่านแล้ว, `order_fuel` ดูผลกับโค้ช |

> **อ่านตารางนี้:** คำว่า "ผ่านแล้ว" หมายถึงรันตัวอย่างระดับพื้นฐานของสายนั้นเดี่ยว ๆ ใน BENTO Emulator โดยไม่แก้โค้ดแล้วการ์ดภารกิจขึ้นผ่าน (ภารกิจของคาบ 10) ส่วนภารกิจที่เขียนว่า "ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10" หมายถึงรันตัวอย่างของแถวนั้นจาก Explorer ใน Emulator ที่ ×10 โดยไม่แก้โค้ด (ตัว mid อ่านและรันใน Emulator เท่านั้น) ส่วนภารกิจที่เขียนว่า "ดูผลกับโค้ช" และผลเมื่อรวมกับ Eva Kit กับ reTerminal จริง ให้ดูผลบนจอ Scene กับโค้ช ห้ามเดาว่าจะผ่าน
>
> **ตัวอย่างที่ใช้เซนเซอร์หรือ AI ในตาราง** (`aiot-s06-02`, `aiot-s07-01`, `aiot-s08-02`, `aiot-s10-08`, `hmi-ai-*`) ใช้ได้บน **Eva Kit เท่านั้น** reTerminal ไม่มีเซนเซอร์ในตัว Eva Kit ไม่มีเซนเซอร์อุณหภูมิหรือความชื้น จึงใช้ลูกบิดแทน และต้องให้จอบอกว่ายังไม่มีผลจนกว่าผลแรกจะมา บอกที่มาของผลทุกครั้ง
>
> **จอฐานฝั่ง reTerminal:** `hmi-machine-control-scene-mid`, `hmi-farm-scene-mid` และ `hmi-industry-scene-basic` ค้นไม่เจอใน Examples บน Eva Kit (เปิดบน reTerminal หรือ BENTO Emulator ด้วยลิงก์) `hmi-farm-scene-basic` ถูกซ่อนบน Eva Kit เพราะหน่วยความจำภาพ
>
> หน้างานของทีมจากคาบ 10 ใช้ทำทุกกิจกรรมวันนี้ได้ วางชิ้น Eva Kit ของตัวเองตามขั้น 8 ของกิจกรรม 1 ก่อน แล้วเปิดโปรเจกต์นั้นไว้ตลอดจนจบงานรวม

### กิจกรรม 2 ตรวจชื่อ topic ตามกติกา 7 ข้อ แล้วส่งค่าลูกบิดของ Eva Kit เข้า Scene
- **เป้า:** IoT App จากคาบ 8 ผ่านกติกา 7 ข้อ แล้ว Eva Kit ส่งค่าจากลูกบิดเข้า Scene ของฉันและรับคำสั่งได้ (ใช้ [`examples/s11_eva_field_node.py`](examples/s11_eva_field_node.py) ซึ่งยืมวิธีอ่านลูกบิดจาก [`aiot-s10-08-real-sensor-leaves-the-board`](https://ide.bentoedge.com/?example=aiot-s10-08-real-sensor-leaves-the-board) ลูกบิดมีบน Eva Kit เท่านั้น reTerminal ไม่มี)
- **ทาย:** หัวข้อ telemetry ของบอร์ดเราจะชื่ออะไร เขียนลงใบงานก่อนรัน
- **ทำ (ตรวจชื่อ ไม่ต้องใช้บอร์ด):**
  1) เปิดโค้ด IoT App คาบ 8 ของตัวเอง จดทุกบรรทัดที่มี `publish(` `subscribe(` `client_id=` และ `PLC_PORT` ลงตารางข้อ 2 ของใบงาน dt-4 แล้วเทียบกับตาราง 4.0 ทีละแถว
  2) ชื่อที่ไม่ผ่าน เขียนใหม่ตามรูปในตาราง 4.1 ทวนได้จาก [`aiot-s10-01-topic-design`](https://ide.bentoedge.com/?example=aiot-s10-01-topic-design) และ [`aiot-s10-02-payload-shape`](https://ide.bentoedge.com/?example=aiot-s10-02-payload-shape) (ใน **BENTO IDE** แถบเครื่องมือด้านบน กด **Program to Device** ลง Eva Kit ดูผลที่จอบอร์ด บอร์ดมีปัญหา: เหนือช่องโค้ด กด **▶ Run on Emulator**) นับ client id ทีละตัวอักษร ต้องไม่เกิน 23
- **ทำ (ส่งค่าจาก Eva Kit ก่อนต่อ Scene):**
  3) นำไฟล์ของ Eva Kit เข้า IDE
     - **3.1** เปิด [`examples/s11_eva_field_node.py`](examples/s11_eva_field_node.py) (หรือ IoT App ฝั่ง Eva ที่แก้แล้ว)
     - **3.2** คัดลอกทั้งไฟล์
     - **3.3** ใน **BENTO IDE** กดแท็บ **Python** ด้านบน
     - **3.4** คลิกในช่องโค้ด กด **Cmd+A** (Windows: Ctrl+A)
     - **3.5** กด **Cmd+V** (Windows: Ctrl+V) วางแทนโค้ดทั้งหมด (เช็ก: บรรทัด 1 ขึ้นต้น `SCENE_IP =`)
     - **3.6** แก้ส่วน `1) ตั้งค่า` คือ `DEVICE`, `VALUE_KEY`, `VALUE_TH`, `UNIT` และเกณฑ์ ให้ตรงกับสายของตัวเอง (ตาราง 4.2)
     - **ควรเห็น:** โค้ดในแท็บ **Python** เป็นไฟล์ของ Eva Kit ที่แก้ส่วน 1 แล้ว
  4) ลงบอร์ด Eva Kit (ยังไม่ต้องวาง 5 บรรทัด ถ้ายังไม่ได้ต่อบอร์ด ทำข้อ 5.1–5.6 ก่อน)
     - **4.1** ใน **BENTO IDE** แถบเครื่องมือด้านบนซ้าย กด **Program to Device** (บอร์ดมีปัญหา: เลือกบอร์ด **PSoC Edge Eval Kit** แล้วกด **▶ Run on Emulator**)
     - **4.2** ที่บอร์ด **Eva Kit** หมุนลูกบิด POTEN ให้ข้าม 70 (บอร์ดมีปัญหา: หมุนที่แผง **Virtual Hardware Console**)
     - **4.3** หมุนต่อให้ข้าม 85
     - **4.4** ที่จอ **Eva Kit** แตะ **รับทราบเตือน**
     - **ควรเห็น:** จอ Eva Kit ป้ายมุมขวาบน **SIM** เลขใหญ่ตามลูกบิด หลังแตะขึ้น "อันตราย (รับทราบแล้ว)"

     <img src="../../slides/img/ex/aiot-s10-08-real-sensor-leaves-the-board.webp" alt="จอ aiot-s10-08 บน Emulator แสดงค่าที่วัดและจำนวนครั้งที่ส่ง" width="480">

     *จอของ `aiot-s10-08` ตัวอย่างที่ไฟล์เรายืมวิธีอ่านลูกบิด ไม่ใช่จอของ `s11_eva_field_node.py` (จอเราต้องขึ้น **SIM** และเลขตามลูกบิด)*
- **ทำ (จับคู่บอร์ด):** ตั้งแต่ขั้นนี้เปลี่ยนทาง บอร์ดจริงใช้โหมด 1 ไม่ได้ (โหมด 1 ต่อได้เฉพาะในเครื่องเดียวกัน) ต้องแชร์ Scene (โหมด 2 บอร์ดจริงใน Wi-Fi เดียวกัน) แล้ว **จับคู่บอร์ด** ด้วยการ์ดจับคู่ บอร์ดจริงที่จับคู่แล้วส่งใต้ `<PREFIX>dev/<ชื่อที่จับคู่>/` (ไฟล์กิจกรรม 1 คือ `esi/dev/<ชื่อ>/`) ชิ้นของกิจกรรม 1 จึงค้าง 0 ค่าของขั้นนี้ดูที่แผงข้อความ MQTT
  5) ต่อ Eva Kit กับ IDE
     - **5.1** เสียบสาย USB จากโน้ตบุ๊กเข้า **Eva Kit**
     - **5.2** ใน **BENTO IDE** แถบบน กด **Welcome**
     - **5.3** กดการ์ด **PSoC Edge Eval Kit** (คือ Eva Kit)
     - **5.4** กด **✕** มุมขวาบนของหน้าต่าง
     - **5.5** แถบบนขวา กด **Connect**
     - **5.6** ในกล่องเลือกพอร์ตของเบราว์เซอร์ เลือก **KitProg3** แล้วยืนยัน
     - **ควรเห็น:** ป้าย **ยังไม่ได้เชื่อมต่อ** ข้างปุ่ม **Connect** เปลี่ยนเป็นต่อแล้ว
  6) จับคู่ Eva Kit กับ Scene
     - **6.1** สลับไป **BENTO Scene**
     - **6.2** ใน **BENTO Scene** ใต้แถบบน กดป้าย **แชร์แล้ว**

     <img src="../../slides/img/steps/s11/s11-crop-share-now.webp" alt="กล่อง แชร์ในเครือข่ายนี้เลยไหม เลข 1 ปุ่ม แชร์ตอนนี้" width="480">

     *① ถ้า Scene ถามกล่องนี้ กด **แชร์ตอนนี้** ก่อนจับคู่*

     - **6.3** ในหน้าต่าง **แชร์และจับคู่** กด **จับคู่บอร์ด**
     - **6.4** ในกล่อง **จับคู่บอร์ด** ช่อง **ชื่อบอร์ด** พิมพ์ `eva-<เลขโต๊ะ>`
     - **6.5** ช่อง **บทบาท** เลือก **เซนเซอร์ (ส่งค่าอย่างเดียว)** (ไม่ต้องติ๊กหัวข้อ)
     - **6.6** กด **สร้างรหัส**
     - **6.7** สลับไป **BENTO IDE**
     - **6.8** ใน **BENTO IDE** แผง **TERMINAL** ด้านล่าง ถ้าไม่เห็น `>>>` กด **Stop**
     - **6.9** ในช่องพิมพ์ของ **TERMINAL** พิมพ์ `import mqtt` แล้วกด Enter
     - **6.10** พิมพ์บรรทัด `mqtt.pair(...)` ด้านล่าง แทน `<พอร์ตบนแผ่นจับคู่>` ด้วยเลขพอร์ตที่แผ่นจับคู่ของ Scene แสดง (ช่วง 8090–8099) แล้วกด Enter

     ```python
     import mqtt
     mqtt.pair("<รหัสจาก Scene>", "<IP ของเครื่องที่เปิด Scene>", <พอร์ตบนแผ่นจับคู่>, timeout_ms=120000)
     ```
     - **6.11** สลับไป **BENTO Scene**
     - **6.12** ใน **BENTO Scene** เมื่อ Scene ถาม กด **รับเข้า**
     - **ควรเห็น:** TERMINAL ของ IDE ขึ้น `[PAIR] paired as` ตามด้วยชื่อบอร์ด และ Scene มีชื่อบอร์ดในรายการ **บอร์ด**

     <img src="../../slides/img/steps/s11/s11-crop2-boards-list.webp" alt="รายการบอร์ดของ Scene เลข 1 ที่แถว eva-weather" width="360">

     *① แถวบอร์ดที่จับคู่แล้วในรายการ **บอร์ด** (ภาพจากระบบอากาศ ของเราต้องขึ้นชื่อ `eva-<เลขโต๊ะ>`)*
  7) วาง 5 บรรทัดแล้วลง Eva Kit
     - **7.1** ใน **BENTO Scene** แผงซ้าย **ต่อบอร์ด** กด **▸ วิธีต่อบอร์ดใหม่** (ถ้าพับอยู่)
     - **7.2** กดไอคอน **คัดลอก** มุมขวาบนของกล่องโค้ด 5 บรรทัด
     - **7.3** สลับไป **BENTO IDE**
     - **7.4** ใน **BENTO IDE** แท็บ **Python** (ไฟล์จากขั้น 3) ลากเลือกบรรทัด 1–6 ตั้งแต่ `SCENE_IP = ""` ถึง `PREFIX = "…"`
     - **7.5** กด **Cmd+V** (Windows: Ctrl+V) วาง 5 บรรทัดที่คัดลอกจาก **BENTO Scene** ในข้อ 7.2 ทับ (เช็ก: บรรทัด 1 ขึ้นต้น `BROKER =` และมี `PREFIX` บรรทัดเดียว Eva Kit ไม่อ่าน PLC ค่า `PLC_PORT` เป็นเท่าไรก็ได้)
     - **7.6** แถบเครื่องมือด้านบนซ้าย กด **Program to Device**
     - **ควรเห็น:** จอ **Eva Kit** เปลี่ยนป้ายจาก **SIM** เป็น **LIVE**
  8) ดูข้อความใน Scene
     - **8.1** สลับไป **BENTO Scene**
     - **8.2** ใน **BENTO Scene** แถบบน กด **แผงช่าง** (ถ้าแผงข้อความ MQTT ยังไม่ขึ้น)
     - **8.3** แผง **ข้อความ MQTT** ล่างซ้าย แถวปุ่มด้านบน กด **บอร์ด**
     - **8.4** ที่บอร์ด **Eva Kit** หมุนลูกบิดให้ข้ามเกณฑ์
     - **ควรเห็น:** แถว `<PREFIX>dev/eva-…/telemetry` และค่า `lvl` เปลี่ยน
- **ควรเห็น:** ตาราง topic ในใบงาน dt-4 ข้อ 2 ครบทุกหัวข้อที่โค้ดใช้และติ๊กผ่านครบ 7 กติกา ก่อนต่อ Scene ป้ายมุมขวาบนเป็น **SIM** เลขใหญ่ตามลูกบิด ข้าม 70 สถานะขึ้น เฝ้าระวัง ข้าม 85 ขึ้น อันตราย แตะ **รับทราบเตือน** แล้วขึ้น "อันตราย (รับทราบแล้ว)" เมื่อทำกับบอร์ด แถว telemetry มาจาก **บอร์ด** ทุกราว 5 วินาที และมาทันทีเมื่อระดับเปลี่ยน ป้ายบนจอบอร์ดเป็น **LIVE**
- **ผ่านเมื่อ:** โค้ชสุ่มชี้ 2 แถวในตาราง topic แล้วผู้เรียนบอกได้ว่าใครส่ง ใครรับ สถานะเปลี่ยนครบ 3 ระดับตามลูกบิด และบอกได้ว่าหัวข้อ telemetry ของบอร์ดเราคือ `<PREFIX>dev/<ชื่อที่จับคู่>/telemetry` (อ่านจากบรรทัดบนจอ)
- **ติดขัด:** topic ที่สร้างจากการต่อสตริงหลายชั้น ให้พิมพ์ออกมาดูด้วย `print()` บนบอร์ดจริงค้าง SIM แปลว่ายังไม่ได้วาง 5 บรรทัด หรือวางโดยไม่เลือกบรรทัด 1–6 บรรทัดเดิม `BROKER = SCENE_IP` จึงทับค่าใหม่ (แก้: วาง 5 บรรทัดจากขั้น 7 ทับตั้งแต่บรรทัด `BROKER =` ถึง `PREFIX =` ที่เหลือซ้ำให้เหลือชุดเดียว เช็กว่าบรรทัด 1 ขึ้นต้น `BROKER =` และมี `PREFIX` บรรทัดเดียว) หรือ Eva Kit ยังไม่อยู่ Wi-Fi วงเดียวกัน บอร์ดถูกปฏิเสธทั้งที่เคยต่อได้ แปลว่ายังจับคู่ไว้กับระบบเดิม จับคู่ใหม่ขณะเปิดโปรเจกต์ของทีม

### กิจกรรม 3 ดูค่าของ Eva Kit บนจอ reTerminal และสั่งรับทราบ 1 คำสั่ง
- **เป้า:** จอหน้างานแสดงค่าจากอุปกรณ์หน้างาน และคนหน้างานกด F1 รับทราบเตือนของอุปกรณ์ได้
- **ทำ:** ขั้น 1, 3, 4, 5 ทำที่โน้ตบุ๊กได้ ขั้น 2 และขั้น 6 โค้ชสาธิตบน reTerminal จริง ใช้โปรเจกต์ HMI Studio จากคาบ 10 หรือตัวอย่าง `-scene-*` ของสายตัวเอง (เช่น [`hmi-elder-care-scene-basic`](https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic)) (ใช้ฟังก์ชัน `link()` `listen()` `take()` ที่มีอยู่แล้ว) และหน้าแอปส่งต่อ [`app-template/`](../s12-mobile-app/app-template/) ของคาบ 12 (ส่วน 7 ของ `app.js`)
  1) เปิดหน้าแอปส่งต่อบน **โน้ตบุ๊กเครื่องที่รัน Scene**
     - **1.1** บนโน้ตบุ๊กเครื่องที่รัน Scene คัดลอกโฟลเดอร์ `sessions/s12-mobile-app/app-template/` ของรีโปคอร์สเป็น `my-app` (macOS: ใน Terminal `cd` ไปโฟลเดอร์รีโป พิมพ์ `rsync -a sessions/s12-mobile-app/app-template/ my-app/` Windows: คัดลอกใน File Explorer แล้วเปลี่ยนชื่อ)
     - **1.2** ใน **BENTO Scene** แผงซ้าย **ต่อบอร์ด** กด **▸ วิธีต่อบอร์ดใหม่** (ถ้าพับอยู่) ดูบรรทัด **WebSocket:** ใต้กล่อง 5 บรรทัด เช่น `ws://<IP เครื่องนี้>:8083/mqtt`
     - **1.3** เปิด `my-app/app.js` ในโปรแกรมแก้ข้อความ หาบรรทัด `scene:` แก้ `url` ให้ตรงกับบรรทัด **WebSocket:**
     - **1.4** ถ้าเปลี่ยน `VALUE_KEY` ในกิจกรรม 2 ให้แก้บรรทัด `VALUE_KEY:` ในไฟล์เดียวกันเป็นคีย์เดียวกัน
     - **1.5** บันทึกไฟล์
     - **1.6** ใน Terminal (Windows: PowerShell) เข้าโฟลเดอร์ `my-app`
     - **1.7** พิมพ์ `python3 -m http.server 8000` (Windows: `py -m http.server 8000`) แล้วกด Enter
     - **1.8** ใน Chrome เปิด `http://localhost:8000/?mode=scene&prefix=elder/&device=eva-07&ret=ret-07` (ใช้คำนำหน้าและชื่อที่จับคู่ของตัวเอง)
     - **ควรเห็น:** ป้ายบนหัวแอปขึ้น **ส่งต่อให้ reTerminal: เปิด** เปิดหน้านี้ค้างไว้จนจบงานรวม

     <img src="../../slides/img/course/s10-relay-pair.webp" alt="แผงต่อบอร์ดของ Scene เลข 1 บรรทัด WebSocket และฟอร์มจับคู่บอร์ด เลข 2 บทบาทผู้ควบคุมกับหัวข้อ farm/gateway/status" width="720">

     *① บรรทัด **WebSocket:** คือค่าที่ใส่ใน `url` ของ `app.js` (ขั้น 1) ② ฟอร์มจับคู่แบบ **ผู้ควบคุม** กับหัวข้อที่ติ๊ก (ขั้น 2) ภาพจาก Scene 0.6.9 ระบบฟาร์ม IP ถูกปิดไว้*
  2) (โค้ชสาธิต) จับคู่ reTerminal เป็นผู้ควบคุม
     - **2.1** ใน **BENTO Scene** ใต้แถบบน กดป้าย **แชร์แล้ว**
     - **2.2** ในหน้าต่าง **แชร์และจับคู่** กด **จับคู่บอร์ด**
     - **2.3** ช่อง **ชื่อบอร์ด** พิมพ์ `ret-<เลขโต๊ะ>`
     - **2.4** ช่อง **บทบาท** เลือก **ผู้ควบคุม (สั่งงานได้)**
     - **2.5** ในกล่อง **ให้บอร์ดสั่งงานที่หัวข้อเหล่านี้ได้** ดูว่า `<PREFIX>gateway/status` ติ๊กอยู่
     - **2.6** ติ๊กหัวข้อคำสั่งที่ตัวอย่างของสายส่ง (ดูหัวไฟล์ เช่น `elder/alarm/ack`) หัวข้อของ Eva ทั้งสามไม่ต้องติ๊ก
     - **2.7** กด **สร้างรหัส** แล้วโค้ชนำรหัสบนการ์ดจับคู่ไปใส่ที่ reTerminal
     - **ควรเห็น:** ชื่อ reTerminal และ Eva Kit อยู่ในรายการ **บอร์ด** พร้อมกัน (จับคู่ไว้ไม่ครบหัวข้อ ให้จับคู่ใหม่)

     <img src="../../slides/img/steps/s11/s11-crop-relay-ticks.webp" alt="รายการหัวข้อให้ติ๊ก เลข 2 ที่ farm/gateway/status" width="600">

     *② `gateway/status` ติ๊กไว้ให้แล้ว หัวข้อคำสั่งของตัวอย่างต้องติ๊กเอง (ภาพจากระบบฟาร์ม)*
  3) ลงจอฐานบน reTerminal ก่อน
     - **3.1** ถ้ายังไม่เคยจับคู่ BENTO IDE กับ reTerminal ในคาบนี้ ทำตามหน้า "จับคู่ reTerminal กับ BENTO IDE ด้วย PIN" (กิจกรรม 1 ขั้น 2) ของคาบ 6 (PIN จากการ์ดใน IDE ใส่บน reTerminal ที่ **Settings** › **BENTO IDE** PIN ของเจ้าของบอร์ดโค้ชบอก ตอบ **Yes** ที่ **Is this your board?**)
     - **3.2** ใน **BENTO IDE** แถบบน กด **Welcome**
     - **3.3** กดการ์ด **BENTO RPi (reTerminal)**
     - **3.4** แถบเครื่องมือด้านบน กด **Examples**
     - **3.5** พิมพ์ `hmi-elder-care-scene-basic` (หรือตัวอย่างของสายตัวเอง) ในช่องค้น
     - **3.6** กด **Open in Python**
     - **3.7** แถบเครื่องมือด้านบนซ้าย กด **Program to Device** (บอร์ดมีปัญหา: เหนือช่องโค้ด กด **▶ Run on Emulator**)

       <img src="../../slides/img/course/rt_board_hmi-elder-care-scene-basic.webp" alt="จอ reTerminal บ้านพักผู้สูงอายุ 20 เตียง ปุ่มรับทราบเตือน ป้าย SIM Set SCENE_IP first" width="720">

       *ภาพจากจอ reTerminal จริงหลัง Program to Device ป้ายมุมล่างซ้าย SIM = ยังไม่ได้ใส่ที่อยู่ Scene ข้อความบนชิปประตูซ้อนกับไอคอนในจอนี้*
     - **ควรเห็น:** TERMINAL ขึ้น **Upload Successful** และไม่มี `Traceback` จอ reTerminal ขึ้นบ้านพักผู้สูงอายุ 20 เตียง ตามภาพ ขั้นนี้ลงจอฐานเท่านั้น ขั้นวางโค้ดรับค่า Eva Kit อยู่ขั้น 4 และการรับค่า Eva Kit จริงเป็นโค้ชสาธิต (ขั้น 6) บอร์ดมีปัญหา: ใน **BENTO IDE** เหนือช่องโค้ด กด **▶ Run on Emulator** กับตัวอย่างเดียวกันแล้วไปขั้น 4
  4) วางโค้ดรับค่า Eva เหนือลูปหลัก
     - **4.1** เปิด [`s11_reterminal_eva_link.py`](examples/s11_reterminal_eva_link.py)
     - **4.2** คัดลอกทั้งไฟล์
     - **4.3** ใน **BENTO IDE** ในตัวอย่างจากขั้น 3 คลิกต้นบรรทัด `while True:` ของลูปหลัก (ชิดซ้าย ใกล้ท้ายไฟล์ อยู่นอกช่วงที่ HMI Studio เขียนเสมอ)
     - **4.4** กด Enter ให้มีบรรทัดว่างด้านบน แล้วคลิกบรรทัดว่างนั้น
     - **4.5** กด **Cmd+V** (Windows: Ctrl+V) วางทั้งไฟล์ที่คัดลอกในข้อ 4.2 (ไม่ทับบรรทัดเดิม)
     - **4.6** แก้ `ret-07` ในสามบรรทัด `T_EVA` `T_EVA_ACK` `T_EVA_CMD` (บรรทัด 14–16 ของไฟล์ link) เป็นชื่อที่จับคู่ของ reTerminal ตัวเอง
     - **4.7** ถ้าเปลี่ยน `VALUE_KEY` ในกิจกรรม 2 ให้แก้ `d.get("level")` (บรรทัด 41 ของไฟล์ link) เป็นคีย์เดียวกัน
     - **ควรเห็น:** หัวไฟล์ link อยู่เหนือ `while True:` และ IDE ไม่มีบรรทัดแดง

     <img src="../../slides/img/steps/s11/s11-crop2-link-lines.webp" alt="โค้ดสามบรรทัด เลข 1 T_EVA เลข 2 T_EVA_ACK เลข 3 T_EVA_CMD" width="720">

     *① `T_EVA` รับค่า Eva ② `T_EVA_ACK` รับผลตอบ ③ `T_EVA_CMD` ส่งคำสั่งถึง Eva แก้ `ret-07` ทั้งสามบรรทัด (เลขบรรทัดในภาพเป็นของตัวอย่างหลังวางแล้ว ของเราต่างได้)*
  5) ลง reTerminal แล้วลองปุ่ม F1
     - **5.1** ใน **BENTO IDE** ตั้ง `EVA_XY` ให้ป้าย Eva อยู่ในที่ว่างของจอ (เครื่องจักร `(640, 130)` บ้านพักผู้สูงอายุ `(280, 14)`)
     - **5.2** แถบเครื่องมือด้านบนซ้าย กด **Program to Device** (บอร์ดมีปัญหา: เหนือช่องโค้ด กด **▶ Run on Emulator**)
     - **5.3** ที่ **reTerminal** กดปุ่ม **F1**
     - **ควรเห็น:** ป้าย Eva ขึ้น "Eva: ไม่ได้ส่ง ไม่มีลิงก์" แปลว่า F1 ทำงานแล้ว
     - บอร์ดมีปัญหา: ลองบน BENTO Emulator แทนได้ (บอร์ด **BENTO RPi (reTerminal)**) ปุ่ม **F1** อยู่ในแผง **Virtual Hardware Console** แถว USER BUTTONS

       <img src="../../slides/img/course/s10-f1-emu.webp" alt="BENTO Emulator เลข 1 หัวไฟล์ link เลข 2 ป้าย Eva ไม่ได้ส่ง ไม่มีลิงก์ เลข 3 ปุ่ม F1" width="720">

       *① โค้ด link ที่วางไว้ ② ป้าย "Eva: ไม่ได้ส่ง ไม่มีลิงก์" บนจอ ③ ปุ่ม **F1** ที่กดแล้วป้ายนี้ขึ้น*
  6) (โค้ชสาธิต) รับค่าจาก Eva Kit
     - **6.1** ใน **BENTO IDE** แถบเครื่องมือด้านบนซ้าย กด **Program to Device** ลง reTerminal
     - **6.2** ที่ **Eva Kit** หมุนลูกบิดให้ถึงอันตราย (85 ขึ้นไป)
     - **6.3** ที่ **reTerminal** กดปุ่ม **F1** (ปุ่มรับทราบบนจอยังเป็นของ Scene)
     - **ควรเห็น:** ป้าย Eva บน reTerminal ขึ้นคำตอบค้าง 5 วินาที เช่น "Eva รับแล้ว #1001"
- **ควรเห็น (โค้ชสาธิต):** หมุนลูกบิดแล้วป้าย Eva บน reTerminal เปลี่ยนตามค่า หมุนต่อจนถึงอันตรายที่ค่า 85 ขึ้นไป แล้วกด F1 Eva Kit ขึ้น "อันตราย (รับทราบแล้ว)" และแผงข้อความ MQTT มีแถว `…/ret-07/out/cmd`, `…/eva-07/cmd`, `…/eva-07/ack` และ `…/ret-07/in/ack` ตามลำดับ ที่ `id` ตรงกัน
- **บอร์ดมีปัญหา (Emulator และภาพสำรอง):** ทำขั้น 3–5 โดยเลือกบอร์ด **BENTO RPi (reTerminal)** แล้วใน **BENTO IDE** กด **▶ Run on Emulator** จากนั้นใน **BENTO Emulator** กด **F1** ป้าย Eva ขึ้น "Eva: ไม่ได้ส่ง ไม่มีลิงก์" (ภาพด้านบน) ตอนไม่มีหน้าแอปส่งต่อ ป้ายนี้จะกลับเป็น "Eva: ข้อมูลขาด" ตามโค้ดใน `draw()` ของไฟล์ link ภาพ Emulator ของป้าย "Eva: ข้อมูลขาด" (ไม่มี broker) อยู่ใต้ข้อนี้ ส่วนจอ reTerminal ที่ขึ้นค่าจริงจาก Eva Kit ต้องใช้บอร์ดจริงกับ Scene ไม่มีภาพสำรอง

  <img src="../../slides/img/steps/s11/s11-coach-eva-missing.webp" alt="จอ reTerminal บน Emulator ป้าย Eva: ข้อมูลขาด ใต้เลข 0" width="480">

  *ไม่มี broker จึงไม่มีค่าจาก Eva: ป้ายใต้เลข 0 ขึ้น "Eva: ข้อมูลขาด"*

- **ผ่านเมื่อ:** กด F1 บน reTerminal (หรือใน Emulator) แล้วป้าย Eva ขึ้นข้อความตามภาพ ไฟล์ link ไม่มีบรรทัดแดงใน IDE และอธิบายได้ว่าแถว `out/cmd` → `cmd` → `ack` → `in/ack` แต่ละแถวใครส่งให้ใคร
- **ติดขัด:** ป้าย Eva ไม่ขยับ ดูป้ายบนหัวแอปส่งต่อก่อนว่าเป็น **เปิด** และ `ret=` ตรงกับชื่อที่จับคู่ของ reTerminal แล้วเทียบชื่อหัวข้อตัวต่อตัวกับแถวในแผงข้อความ MQTT

### กิจกรรม 4 ตรวจซ้ำด้วยภารกิจของ Scene หลังรวมระบบ
- **เป้า:** การรวมระบบไม่ทำให้ของเดิมพัง ของที่เพิ่มเข้ามามักทำให้ลูปช้าลงโดยเราไม่รู้ตัว จึงให้กรรมการตรวจซ้ำ
- **ทำ:**
  1) ให้ Eva Kit และ reTerminal LIVE พร้อมกัน ทำก่อนเริ่มแบบคาบ 10 (แตะ **ส่งสถานะ** ถ้ามีปุ่ม สายโรงงาน `curtain_stop` เปิด coil 0 แล้ว coil 1 ในแท็บ **สวิตช์** แล้วรอเครื่องอัดเดิน และกด **ใช้ ×N** ถ้าขึ้น) แล้วเปิดแผง **เหตุขัดข้อง** แท็บ **ภารกิจ** (ถ้าความเร็วไม่ตรง กด **ใช้ ×N**) และกด **เริ่ม** ที่ภารกิจของสายตัวเองในตาราง 4.2 (ขั้นนี้ใช้ Eva Kit และ reTerminal จริงพร้อมกัน ให้โค้ชช่วย บอร์ดมีปัญหา: ทำแบบคาบ 10: รันตัวอย่างระดับพื้นฐานที่ "ผ่านแล้ว" ในตาราง 4.2 บน Emulator แล้วกด **เริ่ม**)

     <img src="../../slides/img/guide/rb_eva_local_08.webp" alt="แท็บภารกิจของ Scene ขึ้นผ่าน ขณะมีบอร์ดสองตัวในรายการ" width="720">

     *ขวาล่างคือแท็บ **ภารกิจ** ที่ขึ้น **ผ่าน** ซ้ายคือรายการบอร์ด (ภาพตัวอย่างจากระบบสภาพอากาศ ผลที่ใช้ตัดสินคือผลบน Emulator)*
  2) สายที่มี PLC (โรงงาน ฟาร์ม): ดูการ์ด **บอร์ดอ่าน PLC** ใน Scene ว่า reTerminal ยังอ่าน Modbus อยู่ระหว่างภารกิจ
  3) ในไฟล์ Eva Kit ลากเลือกตั้งแต่บรรทัด `# SECURITY: ความปลอดภัย / Security` ถึง `#   Teaching demo only.` (บรรทัด 30–41 ของไฟล์ต้นฉบับ หลังวาง 5 บรรทัดเลื่อนขึ้น 1 บรรทัด) แล้ววางทับด้วยบล็อก `# SECURITY:` จากหัวไฟล์ตัวอย่างระดับกลางของสายตัวเองให้ตรงคำต่อคำ ตัดบรรทัดไม่เกิน 72 ตัวอักษรด้วย `#   ` (เช็ก: มี `# SECURITY:` บล็อกเดียว และบรรทัด `import time, json, ui` ยังอยู่ใต้บล็อก)
  4) ใน IDE กด **Download .py** ทีละโปรแกรม (reTerminal และ Eva Kit) แล้วที่ Scene กด **ไฟล์ › ตรวจ BENTO App ตามมาตรฐาน…** เลือกทีละไฟล์

     <img src="../../slides/img/guide/hmi_check_fixed.webp" alt="รายงานตรวจ BENTO App ตามมาตรฐาน 13 ข้อ มีแถว PASS FAIL และตรวจตอนรัน" width="480">

     *รายงานตัวอย่างของโปรแกรมที่ยังไม่ผ่าน: ข้อ 1–9 ขึ้น **PASS** หรือ **FAIL** พร้อมเหตุผล ข้อ 10–13 ตรวจตอนรัน*
- **ควรเห็น:** การ์ดภารกิจขึ้นผลพร้อมเหตุผล ภารกิจที่ "ผ่านแล้ว" ในตาราง 4.2 (เช่น `fridge_door` ของ `hmi-pos-scene-basic`) ขึ้น **ผ่าน** เมื่อรันตัวอย่างเดี่ยว ๆ ใน Emulator ส่วนผลตอนมี Eva Kit กับ reTerminal จริงอยู่ในระบบ และผลของภารกิจที่เขียนว่า "ดูผลกับโค้ช" ให้ดูบนจอ Scene กับโค้ช ถ้าการ์ดขึ้น ยังตัดสินไม่ได้ (เช่นเพราะรีเซ็ตหรือเปลี่ยนความเร็วระหว่างตรวจ) นั่นไม่ใช่ ไม่ผ่าน ให้กด เริ่ม ใหม่
- **ผ่านเมื่อ:** ผลตรวจ 13 ข้อของไฟล์ reTerminal ไม่แย่กว่าคาบ 10 ยกเว้นข้อ 2 ซึ่งต้องเขียนเหตุผลลงใบงาน และไฟล์ Eva Kit ผ่านข้อ 1, 6, 7 และ 8 (ขั้น 3–4 ไม่ต้องใช้บอร์ด)
- **ติดขัด:** ภารกิจเคยผ่านแต่ตอนนี้ไม่ผ่าน มักเป็นเพราะโค้ดที่เพิ่มทำให้ลูปช้า อ่าน MQTT ไม่ทัน ให้เรียก `listen()` หลัง subscribe ทุกครั้ง และอย่า sleep นาน

### งานรวม (ระดับ 5): สาธิตต้นแบบ v0 สามชิ้นพร้อมกัน
- **เป้า:** สาธิตให้โค้ชดูภายใน 2 นาทีว่าข้อมูลวิ่งครบวงของหน้างาน
- **ทำ:** ซ้อมคนเดียวก่อน 1 รอบพร้อมจับเวลา แล้วสาธิตตามลำดับนี้ โดยเปิดแผงข้อความ MQTT ไว้ตลอด
  1) Scene ทั้งระบบเดิน reTerminal และ Eva Kit ขึ้น LIVE (ทั้งสองชื่ออยู่ในรายการบอร์ด) และหน้าแอปส่งต่อขึ้น **ส่งต่อให้ reTerminal: เปิด**

     <img src="../../slides/img/guide/rb_eva_local_03.webp" alt="รายการบอร์ดของ Scene มีบอร์ดสองตัวต่ออยู่พร้อมกัน" width="600">

     *รายการ **บอร์ด** ต้องมีทั้งสองชื่อ (ภาพตัวอย่างจากระบบอากาศ IP ถูกปิดไว้)*
  2) ทำให้เกิดเหตุ 2 ทาง: เหตุขัดข้องใน Scene (กดปุ่มเหตุในแผง **เหตุขัดข้อง**) **และ** หมุนลูกบิดบน Eva Kit จนอันตราย เลือกเหตุที่เห็นผลเร็ว เช่น ม่านแสงถูกบัง (สายโรงงาน)

     <img src="../../slides/img/steps/s11/s11-p29-gap.webp" alt="เลข 1 แผงข้อความ MQTT เลข 2 ปุ่มเหตุม่านแสงถูกบัง" width="720">

     *① แผงข้อความ MQTT เปิดไว้ตลอด ② กดปุ่มเหตุ แล้วดูแถวข้อความใน ① (ภาพตอนยังไม่มีบอร์ดต่อ)*
  3) reTerminal แสดงทั้งสองเหตุ คนหน้างานแตะรับทราบเตือนของ Scene และกด F1 รับทราบเตือนของ Eva แล้ว Eva Kit ตอบ `ack`
  4) ปิดแท็บหน้าแอปส่งต่อ 10 วินาที ป้าย Eva บน reTerminal ต้องขึ้น **Eva: ข้อมูลขาด** แล้วกด Cmd+Shift+T (Windows: Ctrl+Shift+T) เปิดแท็บกลับ
  5) กด **รีเซ็ตระบบ** ทุกจอกลับปกติ
  6) ชี้ในใบงาน dt-4 ว่าแต่ละขั้นวิ่งผ่านหัวข้อไหน
- **ควรเห็น:** reTerminal ขึ้นทั้งสองเหตุ และแผงข้อความ MQTT มีแถว `ack` จาก Eva Kit ตอนปิดหน้าแอปส่งต่อ ป้าย Eva ขึ้น **Eva: ข้อมูลขาด** ไม่ใช่ปกติ และไม่ใช่ 0 (ตรงกับภารกิจ `stale_gauge` ซึ่งผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 โดยตัวอย่างคือ `hmi-environment-scene-mid` และ `stale_not_normal` ซึ่งผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 โดยตัวอย่างคือ `hmi-healthcare-scene-mid` ส่วน `fail_safe_soil` ของฟาร์มคือดินเงียบแล้วต้องหยุดรดน้ำ ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 โดยตัวอย่างคือ `hmi-farm-scene-mid`)
- **บอร์ดมีปัญหา:** ทำเหตุขัดข้องในแผง **เหตุขัดข้อง** และดูผลบนจอ Scene กับ BENTO Emulator (บอร์ด PSoC Edge Eval Kit กับ BENTO RPi (reTerminal)) แล้วชี้เส้นทางข้อมูลของทั้ง 6 ขั้นบนผังในใบงาน dt-4 ว่าวิ่งผ่านหัวข้อไหน ขั้นที่ต้องใช้ reTerminal จริง (ค่าจาก Eva Kit บนจอ และแถว `out/cmd` → `cmd` → `ack` → `in/ack`) โค้ชสาธิตเท่านั้น ไม่มีภาพสำรอง
- **ผ่านเมื่อ:** โค้ชเห็นครบ 6 ขั้นภายใน 2 นาที (หรือชี้เส้นทางครบบนผังถ้าบอร์ดมีปัญหา) และใบงาน dt-4 ข้อ 1 ข้อ 2 และเช็กลิสต์ v0 ข้อ 1, 2, 3, 5 ติ๊กครบ ข้อ Mobile App ทำคาบ 12
- **ติดขัด:** ขั้นไหนพัง ให้บอกโค้ชว่าพังตรงไหนและเห็นจากแถวไหนในแผงข้อความ MQTT

### จอแย่ vs จอดี: เลขค้างที่ไม่บอก กับจอที่บอกว่าค่ายังออกไม่ได้ (LVGL ขั้น 9)

<img src="../../slides/img/steps/s11/s11-pvg-poor.webp" alt="ก่อน เลข 1 จอ Eva Kit ขึ้น 25 เลข 2 จอ reTerminal ขึ้น 80 ไม่มีป้ายสถานะ" width="720">

*ก่อน: ① Eva Kit ขึ้น 25 ② reTerminal ขึ้น 80 ไม่มีจอไหนบอกว่าเลขไหนเก่า (ภาพประกอบจากตัวอย่างที่ตัดป้ายบอกสายออก ไม่ใช่ตัวอย่างต้นฉบับ)*

<img src="../../slides/img/steps/s11/s11-pvg-good.webp" alt="หลัง เลข 1 net offline และตัวนับส่งไม่ออก เลข 2 MQTT ออฟไลน์" width="600">

*หลัง: [`aiot-s12-05-hmi-survives-offline`](https://ide.bentoedge.com/?example=aiot-s12-05-hmi-survives-offline) ① **net: offline** กับตัวนับ **ส่งไม่ออก** บอกว่าค่ายังออกไม่ได้ ② **MQTT: ออฟไลน์***

- **LVGL ขั้น 9:** ค่าเดินทาง Eva Kit → reTerminal → Scene ทุกจอต้องบอกได้ว่าค่าที่เห็นยังสดอยู่ไหม ในโมดูล `ui` ทำได้ด้วยป้ายข้อความกับ `.color()` ที่เปลี่ยนเฉพาะตอนค่าเก่า ค่าปกติเป็นสีเทา ห้ามขึ้น 0 ให้ขึ้น "ไม่ทราบ" หรือ "ยังไม่มีข้อมูล"
- **ลอง:** ใน **BENTO IDE** เปิดตัวอย่างข้างบน แถบเครื่องมือด้านบนซ้าย กด **Program to Device** ลง Eva Kit (บอร์ดมีปัญหา: เหนือช่องโค้ด กด **▶ Run on Emulator**) ลากแถบ แล้วอ่านหัวไฟล์ว่าเส้นฟ้า (ค่าบนจอ) กับเส้นเขียว (ค่าที่ส่งออกไปจริง) ต่างกันอย่างไร เทียบกับที่จดตอนกด Stop ในกิจกรรม 1
- **ถามตัวเอง:** อันไหนที่โรงงาน/SME ยอมจ่าย เพราะอะไร
- **ลองคิดต่อ (ข้อสันนิษฐาน ไม่ใช่ข้อเท็จจริง):** ไม่มีใครตัดสินใจจากเลขเก่าโดยไม่รู้ตัว. เห็นด้วยไหม เพราะอะไร
- **ที่มา:** ตัวเลขจากผู้ผลิต: ABB (2017) เขียนว่าผู้ควบคุมที่ใช้จอแบบ high-performance HMI มีโอกาสเห็นความผิดปกติก่อนสัญญาณเตือนมากกว่าราว 5 เท่า โดยอ้างงานวิจัยที่ไม่ระบุชื่อ

### ผสมจริง + จำลอง ขั้น B: สั่งเครื่องจำลองด้วย Eva Kit
- **เป้า:** บอร์ด Eva สั่งอุปกรณ์จำลองของระบบ
- **ทำ:** ภารกิจกลุ่มเครื่องจักร `curtain_stop` (ดูผลกับโค้ช) ใช้ Eva Kit สั่งเครื่องจำลองหยุด ส่วนสายอื่นหาภารกิจที่ Eva สั่งได้ในตารางสนามของฉัน แล้วชี้ว่าอุปกรณ์ไหนในระบบเป็นของจำลอง บอร์ดมีปัญหา: ใช้ Eva Kit ใน BENTO Emulator แทนแล้วดูป้ายอุปกรณ์ในแผงต่อบอร์ดกับโค้ช

  <img src="../../slides/img/steps/s11/s11-crop-curtain-mission.webp" alt="การ์ดภารกิจม่านแสงถูกบัง เลข 2 ขึ้นผ่าน" width="600">

  *② แถวผลของภารกิจ `curtain_stop` ตัวอย่างตอนขึ้น **ผ่าน***

- **ผ่านเมื่อ:** ชี้ได้ว่าอุปกรณ์ไหนถูกสั่ง และป้ายอุปกรณ์นั้นยังเป็น **จำลอง**
- **อ่านต่อ:** [ผสมจริง + จำลอง](../../tracks/HYBRID_th.md)

### ใช้โบรกเกอร์ห้องเรียน broker.bentoedge.com
- **เป้า:** รู้ว่าคาบนี้ใช้ broker ของ Scene ที่จับคู่
- **ทำ:** Eva Kit และ reTerminal ใช้ broker ของ Scene ที่จับคู่ ตามเดิม ไม่ต้องพิมพ์ broker โบรกเกอร์ห้องเรียน หน้าแอปคาบ 12 ใช้โหมด `class` ได้ ทางหลักบนโบรกเกอร์ห้องเรียนคือ TLS พอร์ต `8886` (ใบรับรองสาธารณะ ไม่ต้องติดตั้งไฟล์) ใช้ได้กับ Eva Kit ส่วน reTerminal โมดูล MQTT ใช้พอร์ต `1884` (ไม่เข้ารหัส) โค้ชบอกค่าที่ใช้ ฝั่ง Eva Kit ต้องเฟิร์มแวร์ 1.13.4 ขึ้นไป และต่อได้เฉพาะ `broker.bentoedge.com` โฮสต์อื่นยังขึ้น `no CA from pairing` เฟิร์มแวร์เก่ากว่านั้นและ reTerminal ใช้ทางสำรองพอร์ต `1884` (ไม่เข้ารหัส ใช้เฉพาะรหัสห้องเรียน) รูปแบบเต็มอยู่ในลิงก์ "ค่าที่ต้องใช้" ด้านล่าง ไฟล์ `s11_eva_field_node.py` มีสวิตช์ `USE_CLASS_BROKER` (ค่าเริ่มต้น `False` = จับคู่กับ Scene ตามเดิม) ถ้าจะลอง (ต้องเฟิร์มแวร์ Eva Kit 1.13.4 ขึ้นไป):
  - **1.1** ใน **BENTO IDE** แท็บ **Python** (ไฟล์ `s11_eva_field_node.py`) ตั้ง `USE_CLASS_BROKER = True`
  - **1.2** แถบเครื่องมือด้านบนซ้าย กด **Program to Device**
  - **1.3** ที่จอ **Eva Kit** ในฟอร์ม **บัญชีโบรกเกอร์ห้องเรียน** แตะช่อง **ชื่อผู้ใช้** พิมพ์ชื่อที่หน้า `/me` แสดง
  - **1.4** แตะช่อง **รหัสผ่าน** พิมพ์รหัสบนบัตร (รหัสหาย กด **ขอรหัสผ่าน MQTT ใหม่** ที่ `/me` รหัสใหม่แสดงครั้งเดียว รหัสเก่าใช้ไม่ได้)
  - **1.5** แตะ **เชื่อมต่อ**
  - **ควรเห็น:** บอร์ดต่อ `broker.bentoedge.com` ด้วย TLS พอร์ต `8886` และส่งเข้า `bento/<ชื่อผู้ใช้>/elder/dev/<ชื่อบอร์ด>/...` ถ้ารหัสผิด จอขึ้น "ต่อไม่ได้ รหัสผิดหรือไม่มีสิทธิ์ รันใหม่" (ลองได้ครั้งเดียวต่อรหัสที่พิมพ์ ให้กด **Program to Device** ใหม่)
- **ผ่านเมื่อ:** บอกได้ว่าข้อมูลของทีมวิ่งผ่าน broker ไหน
- **บอร์ดมีปัญหา:** ข้ามส่วนนี้ได้ กิจกรรม 2 บน BENTO Emulator ไม่ต้องใช้ broker
- **อ่านต่อ:** [ค่าที่ต้องใช้ topic และเมื่อต่อไม่ได้](../../tracks/CLASS_BROKER_th.md)

### สนามของฉัน: ทำภารกิจของกลุ่ม
- **เป้า:** รันตัวอย่างของกลุ่มบน BENTO Emulator (หรือบนบอร์ดถ้าพร้อม) แล้วให้ภารกิจตัดสิน
- **ทำ:** ทำ 4 ขั้นในหน้า [สนามของฉัน](../../tracks/MY_SCENE_th.md) กลุ่ม A และ B ใช้ตัวอย่างระดับพื้นฐาน (`-scene-basic`) กลุ่ม C และ D ใช้ระดับกลาง กลุ่ม A เปิดสวิตช์ 0 และ 1 ในแผงรีจิสเตอร์ PLC ก่อนเริ่ม `curtain_stop` ตัวอย่างของกลุ่ม A (`hmi-machine-control-scene-basic`) ค้นไม่เจอใน Examples บน Eva Kit และของกลุ่ม B (`hmi-farm-scene-basic`) ถูกซ่อนบน Eva Kit เพราะหน่วยความจำภาพ ให้เปิดด้วยลิงก์ `?example=` แล้วรันบน Emulator (ลิงก์เปิดเป็นแท็บใหม่ แท็บนั้นไม่ได้ Connected กับบอร์ด) ภารกิจตัดสินผลบน Emulator ส่วนผลบนบอร์ดจริงดูกับโค้ช

  <img src="../../slides/img/course/myscene-s11-eva-mc.webp" alt="เลข 1 แถวบอร์ด bento-mc-basic ต่ออยู่ เลข 2 ม่านแสงถูกบัง เครื่องอัดต้องหยุด ผ่าน ครบทุกข้อใน 1 นาที 0 วินาที" width="440"> <img src="../../slides/img/course/myscene-s11-eva-farm.webp" alt="เลข 1 แถวบอร์ด bento-farm-basic ต่ออยู่ เลข 2 เซนเซอร์ดินไม่ส่งข้อมูล ผ่าน ครบทุกข้อใน 14.3 วินาที" width="440">

  *ตัวอย่างหน้าตาผลภารกิจ ① บอร์ดของเราในแผงต่อบอร์ด ② ผลภารกิจ ซ้าย: กลุ่ม A `curtain_stop` ขวา: กลุ่ม B ภารกิจเซนเซอร์ดินไม่ส่งข้อมูล ภาพจาก BENTO Scene 0.6.9 (รุ่นเก่ากว่าที่ใช้ในห้อง) IP ถูกปิดไว้*

- **ควรเห็น:** ชื่อบอร์ดของเราขึ้นในแผงต่อบอร์ด และการ์ดภารกิจขึ้นผลพร้อมเหตุผล
- **ผ่านเมื่อ:** มีภาพผลภารกิจพร้อมเหตุผลของกลุ่มตัวเอง
- **ติดขัด:** กลุ่ม A ภารกิจไม่เริ่มนับ ดูว่าเปิดสวิตช์ 0 และ 1 ของ PLC แล้วหรือยัง

### ความสามารถเพิ่มเติม (ไม่บังคับ)
- **เพิ่มเติม 1: ผล AI ขึ้นป้ายของ Scene** (Eva Kit เท่านั้น `hmi-ai-*` ซ่อนบน reTerminal) ส่งผล Edge AI ของ Eva Kit ไปที่ `<PREFIX>device/<รหัสบอร์ด>/ai/inference` ตามรูปแบบใน `ai_topic()` และ `ai_payload()` ของ [`hmi-ai-machine-vibration`](https://ide.bentoedge.com/?example=hmi-ai-machine-vibration) แล้วเปิดสวิตช์ในหน้าต่าง **ตัวจำลองอุปกรณ์** ให้การ์ด AI ขึ้น ป้ายต้องขึ้นแท็ก **ลิงก์ยังไม่ยืนยัน** อธิบายได้ว่าทำไม
- **เพิ่มเติม 2: รู้เมื่อ Eva Kit เงียบ** ให้ reTerminal ขึ้น "Eva Kit ขาดการติดต่อ" เมื่อไม่มี telemetry เกิน 15 วินาที ลองถอดสาย Eva Kit ดู (บอร์ดมีปัญหา: กด Stop ที่แท็บ Emulator ของ Eva) ภารกิจที่ตรงเรื่องนี้คือ `stale_gauge` (`hmi-environment-scene-mid`), `stale_not_normal` (`hmi-healthcare-scene-mid`) และ `fail_safe_soil` (ฟาร์ม ดินเงียบต้องหยุดรดน้ำ) `stale_gauge` กับ `fail_safe_soil` ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 ส่วน `stale_not_normal` (`hmi-healthcare-scene-mid`) ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 อิง [`aiot-s12-04-heartbeat-and-alert`](https://ide.bentoedge.com/?example=aiot-s12-04-heartbeat-and-alert) และ [`aiot-s12-05-hmi-survives-offline`](https://ide.bentoedge.com/?example=aiot-s12-05-hmi-survives-offline)
- **เพิ่มเติม 3: คำสั่งที่สอง** เพิ่มปุ่มตั้งเกณฑ์ `{"cmd":"set","warn":60,"id":n}` พร้อมหน้าต่างยืนยันก่อนส่ง อิง [`aiot-s04-13-confirm-before-acting`](https://ide.bentoedge.com/?example=aiot-s04-13-confirm-before-acting) และแสดงผลจาก `.../ack` ว่า Eva Kit รับหรือปฏิเสธ
- **ลองต่อเอง:** [`hmi-appliances-scene-basic`](https://ide.bentoedge.com/?example=hmi-appliances-scene-basic) ใน **BENTO IDE** แถบเครื่องมือด้านบนซ้าย กด **Program to Device** ลง Eva Kit หรือ reTerminal (บอร์ดมีปัญหา: **Run on Emulator**) แล้วดูว่าหน้างานเครื่องใช้ไฟฟ้าส่งค่าอะไรเข้า Scene และวางชิ้นของ Eva Kit ไว้ตรงไหนได้บ้าง

  <img src="../../slides/img/steps/s11/s11-crop-appliances-example.webp" alt="จอตัวอย่าง hmi-appliances-scene-basic ห้องซักผ้าและห้อง 101" width="600">

  *จอของตัวอย่าง ป้ายล่างซ้าย **SIM NO BROKER** แปลว่ายังไม่ได้ต่อ Scene (ที่อยู่ถูกปิดด้วยกล่องทึบ)*


## 5. Design Thinking สัปดาห์นี้

ขั้น: **Prototype** ใช้ใบงาน [design-thinking/dt-4-prototype_th.md](../../design-thinking/dt-4-prototype_th.md)

1. ข้อ 1 ผังข้อมูล: เติมชื่อ topic จริงจากตาราง 4.1 ลงในผัง (ช่อง Mobile App วันนี้ใส่หน้าที่ส่งต่อ ส่วนหน้าจอของผู้จัดการเติมในคาบ 12)
2. ข้อ 2 ตาราง topic: ใช้ตารางจากกิจกรรม 2
3. ข้อ 3 เช็กลิสต์ v0: ติ๊กตามที่สาธิตในงานรวม
4. ข้อ 4 สิ่งที่ยังปลอมอยู่ เช่น ลูกบิดแทนเซนเซอร์จริง ภารกิจของ Scene แทนเหตุจริง ผล Edge AI ที่ยืมจากตัวอย่าง (ถ้าใช้) ตัวส่งต่อบนโน้ตบุ๊ก Scene ที่ไม่มีใครตรวจตัวตน ของปลอมใช้ได้ในต้นแบบ แต่ต้องเขียนไว้ให้ครบ
5. เขียน 1 ประโยค: "ต้นแบบ v0 ของฉันช่วย __(คน)__ ให้รู้ __(อะไร)__ ได้เร็วขึ้นจาก __ เป็น __"

## 6. คลิปประจำสัปดาห์ (ส่งก่อนคาบถัดไป)

**คลิปลงมือ** คาบนี้รวม Eva Kit, reTerminal และแอปเข้า Scene จนได้ต้นแบบ v0 งานหลักคือทำให้ทุกชิ้นรันด้วยกันจริง

**โจทย์:** ต้นแบบ v0 ของคุณ: ค่าจาก Eva Kit ไปถึงจอ reTerminal ผ่าน Scene และคำสั่ง 1 คำสั่งกลับไปถึงบอร์ดจนได้ ack เล่าว่าคุณตรวจ topic ตามกติกา 7 ข้ออย่างไร และ topic ตัวไหนเคยผิดกติกา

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

จดกิจกรรมที่ผ่าน (0–5) ความมั่นใจ (1–5) ติดตรงไหน 1 ประโยค และคาบหน้าจะลองอะไร

```
s11 | กิจกรรม _/5 | มั่นใจ _/5 | v0: Eva ☐ reTerminal ☐ Scene ☐ ภารกิจ ☐ | ติด: ________ | คาบหน้าจะลอง: ________
```

## 8. ติดขัด?

| อาการ | ลองทำ |
|---|---|
| ต่อ TLS ไม่ได้ และ TERMINAL ขึ้น `tls: this Scene needs a client certificate; run mqtt.enrol() first` | Scene เปิดโหมด mTLS อยู่ บอร์ดต้องมีใบรับรองของตัวเองก่อน ทำขั้น `mqtt.enrol()` ในความสามารถเพิ่มเติมของคาบ 14 พร้อมผู้สอน หรือเปลี่ยนโหมดกลับเป็น TLS ฝั่งโบรกเกอร์ (ไฟล์ของคอร์สจับ error นี้ไว้และขึ้นแค่ "ต่อ TLS ไม่ได้" จึงต้องดูข้อความเต็มที่ TERMINAL) |
| Eva Kit ต่อไม่ได้หลังเปิดหรือปิดโหมด TLS ของ Scene หรือขึ้น `tls: no CA from pairing` | บอร์ดจำโหมด TLS ตอนจับคู่ไว้ ถอนสิทธิ์บอร์ดใน Scene แล้วจับคู่ใหม่ในโหมดที่จะใช้ |
| Eva Kit ค้าง SIM | ยังไม่ได้วาง 5 บรรทัด (กิจกรรม 2 ขั้น 7) หรือ Eva Kit ไม่อยู่ Wi-Fi วงเดียวกัน ให้ลองต่อจากการ์ด Wi-Fi Setting ใหม่ |
| กิจกรรม 1: ชิ้น Eva Kit หรือ reTerminal ค้าง 0 ทั้งที่รันตัวอย่างแล้ว | ทางหลัก: คัดลอก 5 บรรทัดจากแผง **ต่อบอร์ด** (ขั้น 4) ใหม่ วางทับตั้งแต่บรรทัด `BROKER =` ถึง `PREFIX =` (ยังไม่เคยวาง: บรรทัด 1–6) เช็กว่าบรรทัด 1 ขึ้นต้น `BROKER =` และมี `PREFIX` บรรทัดเดียว รันใหม่<br>ทางเลือกจับคู่ Emulator: ต้องเป็น Scene 0.7.4 ขึ้นไป หรือจับคู่ใหม่<br>บอร์ดจริง: ใช้กิจกรรม 1 ไม่ได้ เมื่อจับคู่แล้วค่าไปที่ `<PREFIX>dev/<ชื่อ>/` ให้ดูแผงข้อความ MQTT |
| กิจกรรม 1: จอตัวอย่างขึ้น **NO BROKER** | ยังไม่ได้วาง 5 บรรทัดจากแผง **ต่อบอร์ด** หรือ Scene ยังไม่แชร์ ทำขั้น 4–5 ของกิจกรรม 1 ใหม่ |
| กิจกรรม 1: หาไฟล์ `esi-board-live.bentoscene` ไม่เจอ หรือเปิดแล้วไม่มีชิ้นบอร์ด | ดาวน์โหลดไฟล์จากโฟลเดอร์ใบงานคาบ 11 ใหม่ แล้วเปิดด้วย **ไฟล์** › **เปิด…** ใน Scene อย่าดับเบิลคลิกจาก Finder หรือ File Explorer เพราะยังไม่มีใครลองทางนั้น |
| สองบอร์ดผลัดกันหลุด | client id ซ้ำ ดูกติกาข้อ 4 |
| Eva Kit ต่อได้ แต่หลุดตอนส่งแถวแรก | หัวข้ออยู่นอกพื้นที่ของบอร์ด ต้องขึ้นต้นด้วย `<PREFIX>dev/<ชื่อที่จับคู่>/` ถ้าตรงแล้วยังหลุด จดข้อความในแผงต่อบอร์ด แจ้งโค้ช |
| reTerminal ไม่เห็นค่าจาก Eva Kit | หน้าแอปส่งต่อบนโน้ตบุ๊ก Scene ปิดอยู่ หรือป้ายไม่ใช่ **เปิด**<br>`ret=` ไม่ตรงกับชื่อที่จับคู่ของ reTerminal<br>สะกด topic ไม่ตรงตัวต่อตัว<br>subscribe ก่อนต่อสำเร็จ<br>ลืม `listen()` หลัง subscribe |
| reTerminal หลุดทันทีหลัง subscribe | ฟังพื้นที่ของบอร์ดอื่น เช่น `…/dev/eva-07/telemetry` ให้ฟัง `…/dev/ret-07/in/eva` แทน (กติกาข้อ 7) |
| แตะรับทราบหรือกด F1 แล้ว reTerminal หลุด | ส่งนอกพื้นที่ของตัวเอง เช่น `…/dev/eva-07/cmd` ให้ส่งที่ `…/dev/ret-07/out/cmd` หรือยังไม่ได้ติ๊กหัวข้อคำสั่งของตัวอย่าง (เช่น `elder/alarm/ack`) ตอนจับคู่ แทน (กติกาข้อ 6) |
| ได้ `.../cmd` แต่ไม่มี `.../ack` | Eva Kit ไม่ได้ subscribe `.../cmd` หรือ JSON ผิด (ดู `L["bad"]`) |
| ภารกิจเคยผ่านแต่ตอนนี้ไม่ผ่าน | ลูปช้าลงจนอ่านข้อความไม่ทัน หรือฟังก์ชันส่งคำเตือนเดิมถูกลบ |
| อยากให้ Eva Kit อ่าน PLC เอง | ทำไม่ได้ Eva Kit ไม่มี Modbus (ตัวอย่าง Modbus รันบน reTerminal เท่านั้นในคอร์สนี้) ให้ reTerminal อ่าน PLC แล้ว Eva Kit ส่งค่าทาง MQTT ตามบทบาทในตาราง 4.1 |
| ค่าบนจอเป็น 0 ตอนข้อมูลหาย | อย่าแสดง 0 ให้ขึ้น "ไม่ทราบ" หรือ "ยังไม่มีข้อมูล / No data yet" |
| ไม่แน่ใจว่า client id ของบอร์ดที่จับคู่แล้วคืออะไร | คือชื่อที่จับคู่ เช่น `eva-07` (ไฟล์ส่ง `client_id=None` หลังจับคู่) ส่วน `elder-eva-07` ใช้ตอนยังไม่จับคู่เท่านั้น `PREFIX[:-1]` (คำนำหน้าที่ตัด `/` ออก) ใช้ทำ client id ตอนยังไม่จับคู่เท่านั้น |
| ไม่รู้ชื่อที่จับคู่ของบอร์ดจากในโค้ด | Eva Kit อ่านได้จาก `mqtt.paired()["device_id"]` ส่วนบน reTerminal `mqtt.paired()` คืนแค่ True/False ชื่ออยู่ในผลที่ `mqtt.pair()` คืนมา |
| ส่งผล AI ในพื้นที่ `dev/` แล้ว Scene ไม่เห็น | ผล AI เป็นข้อยกเว้นเดียวของพื้นที่ `dev/` Scene ฟังที่ `<PREFIX>device/<รหัส>/ai/inference` เท่านั้น (ดู [`hmi-ai-machine-vibration`](https://ide.bentoedge.com/?example=hmi-ai-machine-vibration)) |
| ไม่เห็นแอปส่งต่อลง `dev/<ชื่อ>/status` หรือ `dev/<ชื่อ>/alert` | ถูกแล้ว Scene อ่านสองหัวข้อนี้เป็นรายงานของบอร์ดเอง และแอปไม่ฟังหัวข้อที่ตัวเองส่ง ข้อความจึงไม่วนซ้ำ |
| บอร์ดต่อไม่ได้หลังเปิดไฟล์ `.bentoscene` ที่เพื่อนส่งมา | ไฟล์ไม่พาค่าเครือข่ายและรหัสผ่านมาด้วย คัดลอก 5 บรรทัดจากแผงต่อบอร์ดของเครื่องตัวเอง วางทับตั้งแต่บรรทัด `BROKER =` ถึง `PREFIX =` (ยังไม่เคยวาง: บรรทัด 1–6) เช็กว่าบรรทัด 1 ขึ้นต้น `BROKER =` และมี `PREFIX` บรรทัดเดียว แล้วตั้งรายการที่ขึ้นหลังคำว่า **ตั้งใหม่:** |
| reTerminal อ่าน PLC ในโปรเจกต์ของทีมไม่ได้ | สำเนาเริ่มด้วยเซิร์ฟเวอร์ Modbus ปิด เปิดให้โปรเจกต์นี้และเพิ่ม IP ของ reTerminal |
| หน้างานต้องสแกน QR หรือบาร์โค้ด (ออเดอร์ แม่พิมพ์) | Eva Kit ไม่มีโมเดลอ่าน QR หรือบาร์โค้ด การสแกนจริงจะใช้กล้องมือถือใน Mobile App ของเราในคาบ 12 แล้วส่งรหัสที่อ่านได้เข้า MQTT วันนี้ใช้ลูกบิดหรือปุ่มบน Eva Kit แทน |
| ขึ้น `AttributeError` ที่คำว่า pair | เฟิร์มแวร์ยังไม่ใช่รุ่นปัจจุบัน ให้โค้ชช่วยอัปเดตเฟิร์มแวร์ Eva Kit แล้วจับคู่ใหม่ (Scene ที่แชร์แบบเฉพาะที่จับคู่ไม่รับบอร์ดที่ยังไม่จับคู่) |
| ไม่แน่ใจว่าต้องตั้ง TLS เองไหม | ไม่ต้อง ไฟล์ดู `mqtt.paired()["tls_port"]` ถ้าจับคู่ตอน Scene เปิดโหมด TLS ค่านี้ไม่ใช่ 0 ไฟล์จะต่อด้วย `mqtt.connect(tls=True)` ใช้พอร์ตและ CA จากที่จับคู่ไว้ ถ้าจับคู่ตอน TLS ปิด (ทางของวันนี้) ค่าเป็น 0 ไฟล์ต่อพอร์ตธรรมดาตามเดิม |
| Eva Kit ต่อ MQTT ไม่ได้ เมื่อจับคู่กับ Scene 0.6.9 ขึ้นไปตอนโหมด TLS ของโบรกเกอร์เปิดอยู่ | ต้องใช้ Eva Kit 1.13.2 ขึ้นไป อัปเดตเฟิร์มแวร์ก่อนแล้วจึงจับคู่ บอร์ดที่จับคู่ไว้แล้วใช้ต่อได้ ส่วนขั้นจับคู่เองยังไม่เข้ารหัสในเฟิร์มแวร์ทุกรุ่นที่ออกแล้ว |
| บอร์ดเคยจับคู่ตอน Scene เปิดโหมด TLS ด้วยเฟิร์มแวร์ก่อน 1.13.2 | รหัสของบอร์ดอาจเคยวิ่งทางพอร์ตที่ไม่เข้ารหัส หลังอัปเดตเป็น 1.13.2 ให้ถอนสิทธิ์บอร์ดนั้นแล้วจับคู่ใหม่เพื่อได้รหัสชุดใหม่ |
| เปลี่ยน **โหมด TLS ของโบรกเกอร์** (ตั้งค่า › การเชื่อมต่อ › ความปลอดภัย) หลังจับคู่แล้ว | บอร์ดจำโหมดตอนจับคู่ไว้ ถ้าจับคู่ตอนปิดแล้ว Scene เปิดทีหลัง บอร์ดยังไม่มี CA ถ้าจับคู่ตอนเปิดแล้ว Scene ปิดทีหลัง เฟิร์มแวร์ใหม่จะต่อไม่ได้ ให้ถอนสิทธิ์บอร์ดแล้วจับคู่ใหม่ |
| ไม่รู้ว่าถอนสิทธิ์บอร์ดตรงไหน | กดชิป **แชร์แล้ว · เฉพาะที่จับคู่** → **แชร์และจับคู่** → หัวข้อ **บอร์ดและเบราว์เซอร์ที่จับคู่แล้ว** กด **ถอนสิทธิ์** ที่แถวของบอร์ด แล้วกด **กดอีกครั้งเพื่อถอนสิทธิ์** → **จับคู่บอร์ด** → **สร้างรหัส** แล้วจับคู่ใหม่ที่ TERMINAL |
| ไม่รู้ว่าจะคัดลอก 5 บรรทัดตรงไหน | แผง **ต่อบอร์ด** กด **▸ วิธีต่อบอร์ดใหม่** เลื่อนแผงลงจนเห็นกล่องโค้ด 5 บรรทัด กดไอคอน **คัดลอก** มุมขวาบนของกล่อง ไอคอนข้าง IP คัดลอกแค่ IP |
| หน้าแอปส่งต่อต่อ WebSocket ไม่ได้ | ใช้ `url` ตามบรรทัด **WebSocket:** ของเครื่องตัวเอง Scene ที่แชร์แล้วขึ้น IP ของเครื่องนี้ พอร์ต 8083 ในตัวอย่างใช้เมื่อพอร์ต MQTT เป็น 1883 ของคุณอาจต่างไป ใต้บรรทัดนี้ Scene บอกว่าหน้าเว็บจากเครื่องนี้ (localhost พอร์ตใดก็ได้) ใช้ WebSocket ได้ หน้าเว็บอื่นถูกปฏิเสธ |
| ป้ายขึ้น "Eva None% …" | ยังไม่ได้แก้ `d.get("level")` (บรรทัด 41 ของไฟล์ link) เป็นคีย์ที่เปลี่ยนในกิจกรรม 2 |
| ไม่แน่ใจว่าตัวอย่างของสายใช้กับไฟล์ link ได้ไหม | ตัวอย่าง `-scene-basic` และ `-scene-mid` ทุกตัวมีฟังก์ชัน `label()` `show()` `take()` `link()` `draw()` `listen()` ที่ไฟล์นี้ใช้ ไฟล์ครอบ `take()` `link()` `draw()` เดิมไว้ ไม่ต้องแก้ข้างในตัวอย่าง ช่วง `# >>> HMI Studio: edits start` … `edits end` อยู่ใกล้หัวไฟล์ ส่วน `while True:` อยู่ท้ายไฟล์ |
| ป้ายของ Scene ไม่ขึ้น STALE ระหว่างคาบ | ป้ายของ Scene ขึ้น STALE เมื่อ Scene เงียบเกิน `STALE_MS` ของตัวอย่าง ซึ่งตั้งไว้ 5 นาที อยากเห็นในคาบให้ลดค่านี้ชั่วคราว ค่าจาก Eva เก็บแยกใน `E` จึงไม่เปลี่ยนป้าย LIVE หรือ STALE ของ Scene ป้าย Eva ยังเดินต่อและ F1 ยังใช้ได้ |
| คำตอบของ Eva ไม่ขึ้นบนบรรทัดข้อความของตัวอย่าง | ถูกแล้ว ตัวอย่างเขียนบรรทัดนั้นทับทุกรอบวาด คำตอบจึงขึ้นบนป้าย Eva ค้าง 5 วินาที |
| กด F1 แล้ว Eva Kit ขึ้นแค่ "คำสั่ง #1001: acked" บนบรรทัดล่าง | ยังไม่ถึงอันตราย หมุนลูกบิดถึง 85 ขึ้นไปก่อนกด F1 |
| อยากเห็นแบบส่งคำสั่งที่ดี | ดูแบบ `ack()` ใน [`hmi-elder-care-scene-basic`](https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic) ส่งพร้อม `id` และบอกบนจอว่ารอผล |
| ตรวจ 13 ข้อแล้วข้อ 2 FAIL เพราะ topic สร้างตอนรัน | ดูว่าขึ้นต้นด้วย `PREFIX +` จริง |
| ตรวจ 13 ข้อแล้วข้อ 5 FAIL | แก้ป้ายเริ่มต้นให้มีทั้ง "ยังไม่มีข้อมูล / No data yet" |
| ไฟล์ Eva Kit ข้อ 1 หรือข้อ 3 ไม่ผ่าน | ข้อ 1 ผ่านเมื่อวาง 5 บรรทัดค่าคงที่จากแผงต่อบอร์ดแล้ว ข้อ 3 Scene วัดตอนบอร์ด LIVE ข้อความของ Eva Kit ต้องยาวไม่เกิน 255 ไบต์ |
| เหตุที่เลือกใช้เวลานานเกิน 2 นาที | เหตุที่ค่อย ๆ ไต่ขึ้น เช่น น้ำมันไฮดรอลิกร้อนเกิน ใช้เวลานานเกิน 2 นาทีที่ความเร็ว ×1 เลือกเหตุที่เห็นผลเร็ว เช่น ม่านแสงถูกบัง |
