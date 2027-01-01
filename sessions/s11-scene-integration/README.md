# คาบที่ 11 รวมทีมในสนาม: เอา IoT App ของฉันเข้า BENTO Scene จนได้ต้นแบบ v0

> **ชุดเก่า ไม่ใช้อ้างอิง** · ชุดปัจจุบันของคาบ 11: [สไลด์](../../slides/v2-s11.html) · [ใบงาน](../../worksheets/v2-s11.md)

- **หลักสูตร:** Embedded Systems Integration
- **คาบที่:** 11 จาก 15 ใช้เวลา 3 ชั่วโมง
- **อุปกรณ์:** Eva Kit, reTerminal และ BENTO Scene บนโน้ตบุ๊ก กิจกรรม 1 ทำบน BENTO Emulator ต่อ Scene บนเครื่องเดียวกัน กิจกรรมอื่นลงบอร์ดของตัวเองด้วย Program to Device ส่วนขั้นที่ต่อ Scene และรับค่า Eva Kit บน reTerminal จริงเป็นโค้ชสาธิต (บอร์ดมีปัญหา: Run on Emulator ได้ทุกขั้น ส่วนการรับค่า Eva Kit บน reTerminal จริงโค้ชสาธิตเท่านั้น ไม่มีภาพสำรอง)
- **ไฟล์ Scene ของกิจกรรม 1:** [esi-board-live.bentoscene](esi-board-live.bentoscene) (ระบบ "บอร์ดจริงในซีน" มีชิ้น Eva Kit กับ reTerminal วางไว้แล้ว)
- **สไลด์:** [slides/esi-s11.html](../../slides/esi-s11.html)

<!-- glance -->
<img src="../../slides/img/ex/hmi-datacenter-scene-mid.webp" alt="ภาพหน้าจอของจริงที่เกี่ยวกับคาบนี้" width="560">

*ตัวอย่างจอหน้างานสายศูนย์ข้อมูล ป้าย **SIM จับคู่ BENTO IDE ใน Scene** แปลว่ายังไม่ได้ต่อ Scene*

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
| 0:10 | ลงมือทันที: กิจกรรม 1 วางบอร์ดใน Scene แล้วดูค่าสด | ทำคนเดียวบน BENTO Emulator กับ Scene เครื่องเดียวกัน จับคู่ BENTO IDE ไม่ต้องใช้บอร์ด |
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
- [ ] โน้ตบุ๊ก Scene มี Python 3 (`py --version` · Mac: `python3 --version`) และโฟลเดอร์ [`sessions/s12-mobile-app/app-template/`](../s12-mobile-app/app-template/) สำหรับกิจกรรม 3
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
- **ทาง:** โหมด 1 ของคาบ 9 (Emulator บนเครื่องเดียวกัน) จับคู่ BENTO IDE หลังขั้น 12 ไม่ต้องวาง 5 บรรทัด (ใช้กับ Emulator เท่านั้น โหมด 1 ใช้กับบอร์ดจริงไม่ได้) ใช้ไฟล์ [esi-board-live.bentoscene](esi-board-live.bentoscene) ซึ่งผูกชิ้น Eva Kit ไว้กับหัวข้อ `esi/eva1/state` และชิ้น reTerminal ไว้กับ `esi/rt1/state`
- **ทาย:** ก่อนมีโปรแกรมไหนส่งข้อความมา การ์ดค่าของสองชิ้นจะขึ้นเลขอะไร หมุนลูกบิดเกิน 70 แล้วชิ้น Eva Kit จะเปลี่ยนอย่างไร

**ทำ:**

**ก่อนเริ่ม: โหลดไฟล์ Scene** (บน GitHub หรือจากสไลด์)

**1.** ใน **Chrome** กดลิงก์ [**ไฟล์ Scene**](https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/esi-board-live.bentoscene)

<sub>https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/esi-board-live.bentoscene</sub>

<img src="../../slides/img/steps9/s02/rbp-1.webp" alt="เลข 1 ชื่อไฟล์ esi-board-live.bentoscene บนหน้า GitHub" width="560">

**2.** ใน **Chrome** หน้า GitHub กดปุ่ม **Download raw file** (ลูกศรลง ขวาสุด)

<img src="../../slides/img/steps9/s02/rbp-2.webp" alt="เลข 2 ใต้ปุ่ม Download raw file" width="560">

**ควรเห็น** ไฟล์ `esi-board-live.bentoscene` (ราว 17 KB) อยู่ใน Downloads

1) บันทึกงานที่เปิดอยู่ใน Scene ก่อน แล้วกด **ไฟล์** › **เปิด…** เลือก `esi-board-live.bentoscene` กด **เปิด** (อย่าดับเบิลคลิกไฟล์จาก File Explorer หรือ Finder)

   <img src="../../slides/img/steps/s11/s11-r5-open-file.webp" alt="เลข 1 เมนู ไฟล์ เปิด เลข 2 ไฟล์ esi-board-live.bentoscene เลข 3 ปุ่ม Open" width="720">

   *① กด **ไฟล์ › เปิด…** ② เลือก `esi-board-live.bentoscene` ③ กด **Open** (ภาพจาก Linux กล่องเลือกไฟล์บน Windows และ Mac หน้าตาต่างกัน)*

2) หาชิ้น Eva Kit: ที่แท็บ **อุปกรณ์** ด้านล่าง A พิมพ์ `Evaluation` ในช่องค้น (ไม่เห็นแถบนี้ กดแป้น <kbd>B</kbd> บนคีย์บอร์ด) B การ์ด **บอร์ด PSoC Edge Evaluation Kit** คือชิ้นนี้ C คลิกชิ้น Eva Kit บนพื้น D แผงขวาบรรทัด **ชนิด** เป็น `board.evakit` และ **รหัสในไฟล์** เป็น `eva1`

   <img src="../../slides/img/steps/s11/s11-r8-place-1-lettered.webp" alt="จุด A ช่องค้น Evaluation จุด B การ์ดบอร์ด จุด C ชิ้น Eva Kit บนพื้น จุด D ชนิด board.evakit" width="720">

   *A พิมพ์ในช่องค้น B การ์ดที่เจอ C คลิกชิ้นบนพื้น D แผงขวาบอกชนิด `board.evakit`*

3) หาชิ้น reTerminal: A พิมพ์ `reTerminal` B การ์ด **เกตเวย์ BENTO IIoT (reTerminal)** ที่มีป้าย TESAIoT (ไม่ใช่ **จอ reTerminal (เกตเวย์ HMI)**) C คลิกชิ้น reTerminal D **ชนิด** เป็น `board.reterminal` และ **รหัสในไฟล์** เป็น `rt1`

   <img src="../../slides/img/steps/s11/s11-r8-place-2-lettered.webp" alt="จุด A ช่องค้น reTerminal จุด B การ์ดเกตเวย์ จุด C ชิ้น reTerminal ที่เลือก จุด D ชนิด board.reterminal" width="720">

   *A พิมพ์ในช่องค้น B การ์ดที่มีป้าย TESAIoT C คลิกชิ้นบนพื้น D แผงขวาบอกชนิด `board.reterminal`*

#### 4) เลือกโหมด 1 แล้วจับคู่ BENTO IDE (ขั้น 5–12)

<b>แล้วเตรียมทาง</b> เลือกโหมด Emulator แล้วจับคู่ BENTO IDE

**5.** ใน <b>Scene</b> แถบบนขวา กด <b>ตั้งค่า</b>

<img src="../../slides/img/steps/s11/s11-r5-st-m1-05.webp" alt="เลข 5 ปุ่ม ตั้งค่า" width="720">

*เลข 5: ปุ่ม ตั้งค่า*

**6.** ใน <b>Scene</b> หน้าตั้งค่า แถบซ้าย กด <b>การเชื่อมต่อ</b>

<img src="../../slides/img/steps/s11/s11-r5-st-m1-06.webp" alt="เลข 6 เมนู การเชื่อมต่อ" width="720">

*เลข 6: เมนู การเชื่อมต่อ*

**7.** ใน <b>Scene</b> ใต้หัวข้อนั้น กด <b>เครือข่าย</b>

<img src="../../slides/img/steps/s11/s11-r5-st-m1-07.webp" alt="เลข 7 เมนู เครือข่าย" width="720">

*เลข 7: เมนู เครือข่าย*

**8.** ใน <b>Scene</b> มุมบนของหน้าตั้งค่า กด <b>ตัวช่วยตั้งค่า</b>

<img src="../../slides/img/steps/s11/s11-r5-st-m1-08.webp" alt="เลข 8 ปุ่ม ตัวช่วยตั้งค่า" width="720">

*เลข 8: ปุ่ม ตัวช่วยตั้งค่า*

**9.** ใน <b>Scene</b> กล่องตัวช่วย กดการ์ด <b>Emulator บนเครื่องเดียวกัน</b>

<img src="../../slides/img/steps/s11/s11-r5-st-m1-09.webp" alt="เลข 9 การ์ด Emulator บนเครื่องเดียวกัน" width="720">

*เลข 9: การ์ด Emulator บนเครื่องเดียวกัน*

**10.** ใน <b>Scene</b> กด <b>✕</b> ปิดกล่องตัวช่วย แล้วปิดหน้าตั้งค่า

<img src="../../slides/img/steps/s11/s11-r5-st-m1-10.webp" alt="เลข 10 ปุ่มกากบาทของตัวช่วย" width="720">

*เลข 10: ปุ่มกากบาทของตัวช่วย*

**11.** ใน <b>Scene</b> ไม่ต้องเปิด <b>▸ วิธีต่อบอร์ดใหม่</b> และไม่ต้องคัดลอกกล่อง 5 บรรทัด กล่องนี้ใช้กับบอร์ดจริง

<img src="../../slides/img/steps/s11/s11-r5-st-m1-11.webp" alt="เลข 11 หัวข้อ วิธีต่อบอร์ดใหม่ (สำหรับบอร์ดจริง ไม่ต้องกด)" width="720">

*เลข 11: หัวข้อ วิธีต่อบอร์ดใหม่*

**12.** ทำหัวข้อ จับคู่ BENTO IDE ถัดไป (ขั้น 1–6) BENTO IDE จำการจับคู่ครั้งล่าสุดเท่านั้น เปลี่ยนไปใช้อีกระบบ หรือกลับมาจากระบบอื่นที่จับคู่ไว้ ให้จับคู่ใหม่

<img src="../../slides/img/steps/s11/s11-r8-st-m1-12.webp" alt="เลข 12 กล่อง 5 บรรทัดสำหรับบอร์ดจริง ไม่ต้องคัดลอก" width="720">

*เลข 12: ไอคอนคัดลอกของกล่อง 5 บรรทัด*

> <b>ควรเห็น</b> ป้ายใต้แถบบนของ Scene เป็น <b>เครื่องนี้เท่านั้น</b> (หรือ <b>แชร์แล้ว · เฉพาะที่จับคู่</b> ถ้าคงการแชร์ไว้)

#### จับคู่ BENTO IDE <!-- emu-ok: pairing gives the address to the Emulator only -->

<b>ทางหลักของ Emulator</b> ไม่ต้องวาง 5 บรรทัด ทางนี้ใช้กับ <b>Emulator</b> เท่านั้น บอร์ดจริงมีหน้าของตัวเอง · BENTO IDE จำการจับคู่ครั้งล่าสุดเท่านั้น เปลี่ยนไปใช้อีกระบบ หรือกลับมาจากระบบอื่นที่จับคู่ไว้ ให้จับคู่ใหม่

**ก่อนขั้น 1** ใน <b>Scene</b>: ถ้า Scene แชร์ให้บอร์ดอยู่แล้ว ไม่ต้องเปลี่ยนการเชื่อมต่อ จับคู่ได้เลย (ใช้บอร์ดจริงด้วย ให้คงการแชร์ไว้) ถ้ายังไม่แชร์ ให้ตั้งเป็น <b>เครื่องนี้เท่านั้น</b> ก่อน (ตั้งค่า › การเชื่อมต่อ › เครือข่าย › ใครเชื่อมต่อได้ › <b>เครื่องนี้เท่านั้น</b> › <b>บันทึกและเริ่มโบรกเกอร์กับ PLC ใหม่</b>)

**1.** ใน <b>Scene</b> ที่ตั้งรหัสลับแล้ว (คาบ 9) ใต้แถบบน กดป้าย (<b>เครื่องนี้เท่านั้น · ตั้งรหัสแล้ว</b> หรือ <b>แชร์แล้ว</b>)

<img src="../../slides/img/steps/s11/s11-r5-st-emp-01.webp" alt="เลข 1 ป้าย แชร์แล้ว" width="720">

*เลข 1: ป้าย แชร์แล้ว*

**2.** ใน <b>Scene</b> หน้าต่าง <b>แชร์และจับคู่</b> กด <b>จับคู่ BENTO IDE</b> (ไม่มีปุ่มนี้: กด <b>ตั้งรหัสลับแล้วแชร์ในเครือข่ายนี้</b> › ตั้งรหัสลับ › กด <b>ไว้ทีหลัง</b> แล้วกด <b>จับคู่ BENTO IDE</b>)

<img src="../../slides/img/steps/s11/s11-r5-st-emp-02.webp" alt="เลข 2 ปุ่ม จับคู่ BENTO IDE" width="720">

*เลข 2: ปุ่ม จับคู่ BENTO IDE*

**3.** ใน <b>Scene</b> กด <b>คัดลอก</b> ที่แถว <b>IDE บนเครื่องนี้</b> (ห้ามโพสต์หรือส่งภาพต่อ)

<img src="../../slides/img/steps/s11/s11-r5-st-emp-03.webp" alt="เลข 3 ปุ่มคัดลอกข้อความจับคู่ รหัสถูกปิดทึบ" width="720">

*เลข 3: ปุ่มคัดลอกข้อความจับคู่ รหัสถูกปิดทึบ*

**4.** ใน <b>BENTO IDE</b> แถบเครื่องมือบน กดปุ่ม <b>BENTO Scene</b>

<img src="../../slides/img/steps/s11/s11-r5-st-emp-04.webp" alt="เลข 4 ปุ่ม BENTO Scene ใน IDE" width="720">

*เลข 4: ปุ่ม BENTO Scene ใน IDE*

**5.** ใน <b>BENTO IDE</b> วางข้อความที่คัดลอกในขั้น 3 ลงช่อง <b>ข้อความ QR · QR text</b>

<img src="../../slides/img/steps/s11/s11-r5-st-emp-05.webp" alt="เลข 5 ช่อง ข้อความ QR" width="720">

*เลข 5: ช่อง ข้อความ QR*

**6.** ใน <b>BENTO IDE</b> กด <b>จับคู่ · Pair</b>

<img src="../../slides/img/steps/s11/s11-r5-st-emp-06.webp" alt="เลข 6 ปุ่ม จับคู่ Pair" width="720">

*เลข 6: ปุ่ม จับคู่ Pair*

**7.** ใน <b>BENTO IDE</b> เปิด <code>esi-eva-board-to-scene</code> (ใช้ขั้น 1–7 ของกิจกรรม 1 (3/5) ที่อยู่ถัดไป) จบที่ <b>Open in Python</b>

<img src="../../slides/img/steps/s11/s11-r5-st-emp-07.webp" alt="เลข 7 ปุ่ม Open in Python" width="720">

*เลข 7: ปุ่ม Open in Python*

**8.** ใน <b>BENTO IDE</b> ไม่ต้องวางบรรทัดใด กด <b>Run on Emulator</b> <!-- emu-ok: โหมดที่ Emulator เป็นทางหลัก -->

<img src="../../slides/img/steps/s11/s11-r5-st-emp-08.webp" alt="เลข 8 ปุ่ม Run on Emulator" width="720"> <!-- emu-ok: โหมดที่ Emulator เป็นทางหลัก -->

*เลข 8: ปุ่ม Run on Emulator* <!-- emu-ok: โหมดที่ Emulator เป็นทางหลัก -->

**9.** ใน <b>Chrome</b> ครั้งแรกถ้าขึ้นกล่องขอสิทธิ์ กด <b>Allow</b>

<img src="../../slides/img/steps/s11/s11-r5-p-emp-09.webp" alt="เลข 9 ปุ่ม Allow ในกล่องของ Chrome" width="720">

*เลข 9: ปุ่ม Allow ในกล่องของ Chrome*

**10.** ใน <b>Emulator</b> แผง <b>Virtual Hardware Console</b> ลากลูกบิด <b>POTEN</b>

<img src="../../slides/img/steps/s11/s11-r5-p-emp-10.webp" alt="เลข 10 ลูกบิด POTEN" width="720">

*เลข 10: ลูกบิด POTEN*

<img src="../../slides/img/steps/s11/s11-r5-real-eva-pot50.webp" alt="จอ Emulator ลูกบิด 50 และชิ้น Eva Kit ใน Scene ขึ้น Knob 50" width="720">

*ภาพจาก BENTO Emulator (ซ้าย) และ Scene (ขวา) ลูกบิด 50*

> <b>ควรเห็น</b> ชิ้น <b>Eva Kit</b> ใน Scene ขยับตามลูกบิด

> <b>ถ้าไม่เห็นแบบนี้:</b> ชิ้นค้าง 0 ดูว่า Scene เป็นรุ่น 0.9.5 ขึ้นไป หรือจับคู่ใหม่ที่ข้อ 1–6 บอร์ดจริงใช้ทางนี้ไม่ได้ ให้ทำหน้า "กิจกรรม 1 บอร์ดจริง"

#### 5) รันตัวอย่าง Eva Kit บน Emulator แล้วหมุนลูกบิด <!-- emu-ok: Scene mode-1 teaching -->

**ค่าบนการ์ด Eva Kit ใน Scene** ตัวอย่าง `esi-eva-board-to-scene` ส่ง JSON ขึ้น `esi/eva1/state` ทุก 1 วินาที (ไม่เกิน 255 B) การ์ดของชิ้น Eva Kit มี 19 บรรทัด แถวบนสุดคือ ปุ่มหมุน กับ สัมผัส (การ์ดย่อเหลือแถวนี้) ที่เหลือเรียงเป็นกลุ่ม: ปุ่มและ CapSense, ไฟ LED, การเคลื่อนไหว

| บรรทัดบนการ์ด (ไทย / English) | key ใน JSON | ค่า | มาจาก |
|---|---|---|---|
| ปุ่มหมุน (%) / Knob (%) | `pot` | 0–100 | ลูกบิด |
| สัมผัส / Touch | `touch` | 0/1 | แตะ CapSense ปุ่มใดปุ่มหนึ่ง |
| สไลเดอร์ (%) / Slider (%) | `slider` | 0–100 | แถบเลื่อน CapSense |
| สัมผัส 0, สัมผัส 1 / Touch 0, Touch 1 | `cap0`, `cap1` | 0/1 | ปุ่ม CapSense แต่ละปุ่ม |
| ปุ่ม / Button | `btn` | 0/1 | ปุ่ม USER BTN 1 |
| ปุ่ม 2 / Button 2 | `btn2` | 0/1 | ปุ่ม USER BTN 2 (เฟิร์มแวร์ Eva รุ่นเก่าไม่ส่ง key นี้) |
| เสียง (%) / Mic (%) | `mic` | 0–100 | ไมค์ |
| ไฟ LED1–LED3 / LED1–LED3 | `led1`, `led2`, `led3` | 0/1 | ไฟ LED 3 ดวงบนบอร์ด (LED1 ติดเมื่อเตือน) |
| เอียง (องศา) / Tilt (deg) | `tilt` | -90–90 | มุมก้มเงยจาก IMU BMI270 |
| เข็มทิศ (องศา) / Heading (deg) | `head` | 0–359 | เข็มทิศ BMM350 (ยังไม่ได้ปรับเทียบ) |
| ax, ay, az (m/s²) | `ax`, `ay`, `az` | m/s² | ความเร่ง BMI270 |
| gx, gy, gz (องศา/วิ / deg/s) | `gx`, `gy`, `gz` | องศา/วินาที | การหมุน BMI270 |

**ปุ่มและสัมผัสบนบอร์ด:** กดค้างไว้ 2–3 วินาที (บอร์ดส่งค่าวินาทีละครั้ง กดสั้นการ์ดอาจไม่ทันเห็น)

`warning`, `devices`, `online` ไม่ขึ้นเป็นบรรทัด แต่ขึ้นบนชิ้นเอง (สามเหลี่ยมเตือน, ป้ายออนไลน์) key ที่บอร์ดยังไม่เคยส่งจะค้างที่ 0 บนการ์ด 0 แบบนี้แปลว่ายังไม่ได้รับค่า ไม่ใช่ค่าที่วัดได้ ส่วน key ที่เคยส่งแล้วหยุดส่ง (เช่นอ่านเซนเซอร์ไม่ได้กลางทาง) การ์ดค้างที่ค่าสุดท้าย Scene ส่งค่าที่รับแล้วกลับที่ `esi/eva1/seen` (8 key เดิม) และ `esi/eva1/seen2` (14 key ใหม่) ในสองหัวข้อนี้ key ที่ยังไม่เคยได้รับก็เป็น 0 เช่นกัน บอร์ดไม่ต้องอ่านสองหัวข้อนี้

ไฟ LED2 / LED3 เป็น 0 เพราะตัวอย่างนี้สั่งเฉพาะ LED1 ลองเพิ่มบรรทัดในกล่องใต้ `led_red = gpio.led(0)` ในโปรแกรม รันใหม่ แล้วดูการ์ดเปลี่ยน

```python
gpio.led(1).on()
```

**1.** ใน <b>BENTO IDE</b> แถบบน กด <b>Welcome</b>

<img src="../../slides/img/steps/s11/s11-r5-st-eva-01.webp" alt="เลข 1 ปุ่ม Welcome" width="720">

*เลข 1: ปุ่ม Welcome*

**2.** ใน <b>BENTO IDE</b> กดการ์ด <b>PSoC Edge Eval Kit</b>

<img src="../../slides/img/steps/s11/s11-r5-st-eva-02.webp" alt="เลข 2 การ์ด PSoC Edge Eval Kit" width="720">

*เลข 2: การ์ด PSoC Edge Eval Kit*

**3.** ใน <b>BENTO IDE</b> กด <b>✕</b> ปิดหน้าต่าง

<img src="../../slides/img/steps/s11/s11-r5-st-eva-03.webp" alt="เลข 3 ปุ่มปิดหน้าต่าง" width="720">

*เลข 3: ปุ่มปิดหน้าต่าง*

**4.** ใน <b>BENTO IDE</b> แถบเครื่องมือบน กด <b>Examples</b>

<img src="../../slides/img/steps/s11/s11-r5-st-eva-04.webp" alt="เลข 4 ปุ่ม Examples" width="720">

*เลข 4: ปุ่ม Examples*

**5.** ใน <b>BENTO IDE</b> ช่องค้น พิมพ์ <a href="https://ide.bentoedge.com/?example=esi-eva-board-to-scene&board=ifx.psoc_edge_e84.eval_epc2" target="_blank"><code>esi-eva-board-to-scene</code></a>

<img src="../../slides/img/steps/s11/s11-r5-st-eva-05.webp" alt="เลข 5 ช่องค้นตัวอย่าง" width="720">

*เลข 5: ช่องค้นตัวอย่าง*

**6.** ใน <b>BENTO IDE</b> กดการ์ดตัวอย่าง

<img src="../../slides/img/steps/s11/s11-r5-st-eva-06.webp" alt="เลข 6 การ์ดตัวอย่าง" width="720">

*เลข 6: การ์ดตัวอย่าง*

**7.** ใน <b>BENTO IDE</b> กด <b>Open in Python</b>

<img src="../../slides/img/steps/s11/s11-r5-st-eva-07.webp" alt="เลข 7 ปุ่ม Open in Python" width="720">

*เลข 7: ปุ่ม Open in Python*

**8.** ใน <b>BENTO IDE</b> ดูบรรทัด 1 ยังเป็น <code>SCENE_IP = ""</code> ไม่ต้องแก้

<img src="../../slides/img/steps/s11/s11-r5-st-eva-08.webp" alt="เลข 8 บรรทัด 1–6 เริ่มที่ SCENE_IP (ภาพถ่ายตอนลากเลือกไว้ ไม่ต้องเลือก)" width="720">

*เลข 8: บรรทัด 1–6 ที่เลือก*

**9.** ไม่ต้องวาง 5 บรรทัด เบราว์เซอร์นี้จับคู่ BENTO IDE แล้ว (หน้า จับคู่ BENTO IDE) IDE ใส่ที่อยู่และพอร์ตให้เองตอนกด <b>Run on Emulator</b>

<img src="../../slides/img/steps/s11/s11-r5-st-eva-09.webp" alt="เลข 9 บรรทัดบนสุดของโค้ด (ภาพนี้ถ่ายตอนยังวาง 5 บรรทัด ตอนนี้ปล่อย SCENE_IP ว่างไว้)" width="720">

*เลข 9: ภาพนี้ถ่ายตอนยังวาง 5 บรรทัด ตอนนี้ปล่อย `SCENE_IP` ว่างไว้*

**10.** ใน <b>BENTO IDE</b> เหนือช่องโค้ด กด <b>Run on Emulator</b> <!-- emu-ok: โหมดที่ Emulator เป็นทางหลัก -->

<img src="../../slides/img/steps/s11/s11-r5-st-eva-10.webp" alt="เลข 10 ปุ่มรันจอจำลอง" width="720"> <!-- emu-ok: โหมดที่ Emulator เป็นทางหลัก -->

*เลข 10: ปุ่ม Run on Emulator* <!-- emu-ok: โหมดที่ Emulator เป็นทางหลัก -->

**11.** ใน <b>Chrome</b> ครั้งแรกถ้าขึ้นกล่องขอสิทธิ์ กด <b>Allow</b>

<img src="../../slides/img/steps/s11/s11-r5-p-eva-11.webp" alt="เลข 11 ปุ่ม Allow" width="720">

*เลข 11: ปุ่ม Allow*

**12.** ใน <b>Emulator</b> แผง <b>Virtual Hardware Console</b> หมุน <b>POTEN</b> ไป 50

<img src="../../slides/img/steps/s11/s11-r5-p-eva-12.webp" alt="เลข 12 ลูกบิด POTEN ที่ 50 (ภาพถ่ายก่อนจับคู่ จอจึงขึ้น จับคู่ BENTO IDE ใน Scene ของเราหลังจับคู่ต้องไม่ขึ้นป้ายนี้)" width="720">

*เลข 12: ลูกบิด POTEN ที่ 50 (ภาพถ่ายก่อนจับคู่ จอจึงขึ้น "จับคู่ BENTO IDE ใน Scene" ของเราหลังจับคู่ต้องไม่ขึ้นป้ายนี้)*

**13.** ใน <b>Emulator</b> หมุนลูกบิดต่อให้เกิน 70

<img src="../../slides/img/steps/s11/s11-r5-p-eva-13.webp" alt="เลข 13 ลูกบิด POTEN เกิน 70 (ภาพถ่ายก่อนจับคู่ จอจึงขึ้น จับคู่ BENTO IDE ใน Scene ของเราหลังจับคู่ต้องไม่ขึ้นป้ายนี้)" width="720">

*เลข 13: ลูกบิด POTEN เกิน 70 (ภาพถ่ายก่อนจับคู่ จอจึงขึ้น "จับคู่ BENTO IDE ใน Scene" ของเราหลังจับคู่ต้องไม่ขึ้นป้ายนี้)*

<img src="../../slides/img/steps/s11/s11-r4-eva-nobroker.webp" alt="จอตัวอย่าง Eva Kit บน Emulator ป้าย จับคู่ BENTO IDE ใน Scene" width="720">

*จับคู่ BENTO IDE ใน Scene คือจอทำงาน แต่ยังไม่ได้ต่อ Scene*

> <b>ถ้าไม่เห็นแบบนี้:</b> จอขึ้น <b>จับคู่ BENTO IDE ใน Scene</b> แปลว่าเบราว์เซอร์นี้ยังไม่ได้จับคู่ · ขึ้น <b>เปิด Scene หรือจับคู่ใหม่</b> แปลว่า Scene ปิดอยู่ หรือกด <b>Block</b> ที่ Chrome (แก้: ทำ 6 ขั้นด้านล่าง) ชิ้นค้าง 0 ให้จับคู่ BENTO IDE ใหม่ และปล่อย <code>SCENE_IP = ""</code> ว่าง หาตัวอย่างไม่เจอ: คัดลอก <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/eva-board-to-scene.py" target="_blank"><code>eva-board-to-scene.py</code></a> (GitHub ของคอร์ส คาบ 11) วางในแท็บ <b>Python</b>

**แก้เมื่อกด Block ใน Chrome**

1. ใน **Chrome** กดไอคอนซ้ายช่องที่อยู่

   <img src="../../slides/img/steps/s11/s11-st-net-1.webp" alt="เลข 1 ไอคอนซ้ายช่องที่อยู่" width="640">

   เห็น: เมนูของเว็บเปิด

2. ใน **Chrome** ในเมนูที่เปิด กด **Site settings**

   <img src="../../slides/img/steps/s11/s11-st-net-2.webp" alt="เลข 2 เมนู Site settings" width="640">

   เห็น: หน้า Settings ของเว็บ IDE

3. ใน **Chrome** หน้า Settings ล่างสุด แถว **Local network** กดช่องข้างแถวนั้น

   <img src="../../slides/img/steps/s11/s11-st-net-3.webp" alt="เลข 3 ช่องของแถว Local network" width="640">

   เห็น: รายการ Ask Allow Block

4. ใน **Chrome** ในรายการที่เปิด กด **Allow**

   <img src="../../slides/img/steps/s11/s11-st-net-4.webp" alt="เลข 4 รายการ Allow" width="640">

   เห็น: ช่องเขียน **Allow**

5. ใน **Chrome** กดแท็บ **BENTO AI IDE**

   <img src="../../slides/img/steps/s11/s11-st-net-5.webp" alt="เลข 5 แท็บ BENTO AI IDE" width="640">

   เห็น: แถบ Reload this page

6. ใน **Chrome** แถบใต้ช่องที่อยู่ กด **Reload**

   <img src="../../slides/img/steps/s11/s11-st-net-6.webp" alt="เลข 6 ปุ่ม Reload" width="640">

   เห็น: หน้า IDE โหลดใหม่

*ภาพจาก Chrome ภาษาอังกฤษ ในภาพช่องยังเป็น Ask ของคุณอาจเป็น Block บางรุ่นชื่อแถวว่า Local network access ถ้า Scene อยู่เครื่องเดียวกันและใช้ `127.0.0.1` ตั้งแถว Apps on device แบบเดียวกัน*

<img src="../../slides/img/steps/s11/s11-r5-real-eva-pot50.webp" alt="ซ้าย Emulator Eva Kit Pot 50 เปอร์เซ็นต์ จุด A ขวา Scene ชิ้น Eva Kit Knob 50 จุด B" width="720">

*ภาพจาก BENTO Emulator (ซ้าย) และ Scene (ขวา): A **Pot 50 %** บนจอ B **Knob (%) 50** บนชิ้น*

<img src="../../slides/img/steps/s11/s11-r5-real-eva-pot91-warning.webp" alt="ซ้าย Emulator Pot 91 จุด A และ warning: 1 จุด B ขวา Scene Knob 91 กับสามเหลี่ยมเตือน จุด C" width="720">

*ภาพจาก BENTO Emulator (ซ้าย) และ Scene (ขวา): A Pot 91 B **warning: 1** C สามเหลี่ยมเตือนบนชิ้น*

#### ถ้า Scene ไม่รับ Emulator: จับคู่ BENTO IDE

**ถ้าเห็นแบบนี้:** Scene ขึ้น "… (BENTO IDE) เชื่อมต่อไม่ได้: IDE ต้องส่งรหัสเข้าร่วมหรือชื่อผู้ใช้และรหัสผ่านมาด้วย Scene ไม่รับหน้า IDE ที่ไม่มีรหัสเมื่อแชร์ในเครือข่าย" หรือจอ Emulator ค้าง `เปิด Scene หรือจับคู่` (เคยจับคู่แล้ว ข้อความลงท้ายด้วย "ใหม่") และ TERMINAL ขึ้น `CONNACK refused rc=5`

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

#### 6) รันตัวอย่าง reTerminal บน Emulator แล้วกด F1 <!-- emu-ok: Scene mode-1 teaching -->

**1.** ใน <b>BENTO IDE</b> แถบบน กด <b>Welcome</b>

<img src="../../slides/img/steps/s11/s11-r5-st-eva-01.webp" alt="เลข 1 ปุ่ม Welcome" width="720">

*เลข 1: ปุ่ม Welcome*

**2.** ใน <b>BENTO IDE</b> กดการ์ด <b>BENTO RPi (reTerminal)</b>

<img src="../../slides/img/steps/s11/s11-r5-st-rt-02.webp" alt="เลข 2 การ์ด BENTO RPi (reTerminal)" width="720">

*เลข 2: การ์ด BENTO RPi (reTerminal)*

**3.** ใน <b>BENTO IDE</b> กด <b>✕</b> ปิดหน้าต่าง

<img src="../../slides/img/steps/s11/s11-r5-st-rt-03.webp" alt="เลข 3 ปุ่มปิดหน้าต่าง" width="720">

*เลข 3: ปุ่มปิดหน้าต่าง*

**4.** ใน <b>BENTO IDE</b> แถบเครื่องมือบน กด <b>Examples</b>

<img src="../../slides/img/steps/s11/s11-r5-st-eva-04.webp" alt="เลข 4 ปุ่ม Examples" width="720">

*เลข 4: ปุ่ม Examples*

**5.** ใน <b>BENTO IDE</b> ช่องค้น พิมพ์ <a href="https://ide.bentoedge.com/?example=esi-reterminal-board-to-scene" target="_blank"><code>esi-reterminal-board-to-scene</code></a>

<img src="../../slides/img/steps/s11/s11-r5-st-rt-05.webp" alt="เลข 5 ช่องค้นตัวอย่าง" width="720">

*เลข 5: ช่องค้นตัวอย่าง*

**6.** ใน <b>BENTO IDE</b> กดการ์ดตัวอย่าง

<img src="../../slides/img/steps/s11/s11-r5-st-rt-06.webp" alt="เลข 6 การ์ดตัวอย่าง reTerminal" width="720">

*เลข 6: การ์ดตัวอย่าง reTerminal*

**7.** ใน <b>BENTO IDE</b> กด <b>Open in Python</b>

<img src="../../slides/img/steps/s11/s11-r5-st-rt-07.webp" alt="เลข 7 ปุ่ม Open in Python" width="720">

*เลข 7: ปุ่ม Open in Python*

**8.** ใน <b>BENTO IDE</b> ดูบรรทัด 1 ยังเป็น <code>SCENE_IP = ""</code> ไม่ต้องแก้

<img src="../../slides/img/steps/s11/s11-r5-st-rt-08.webp" alt="เลข 8 บรรทัด 1–6 ของตัวอย่าง เริ่มที่ SCENE_IP" width="720">

*เลข 8: บรรทัด 1–6 ของตัวอย่าง*

**9.** ไม่ต้องวาง 5 บรรทัด เบราว์เซอร์นี้จับคู่ BENTO IDE แล้ว (หน้า จับคู่ BENTO IDE) IDE ใส่ที่อยู่และพอร์ตให้เองตอนกด <b>Run on Emulator</b>

<img src="../../slides/img/steps/s11/s11-r5-st-eva-09.webp" alt="เลข 9 บรรทัดบนสุดของโค้ด (ภาพจากไฟล์ Eva Kit ถ่ายตอนยังวาง 5 บรรทัด ตอนนี้ปล่อย SCENE_IP ว่างไว้)" width="720">

*เลข 9: บรรทัดบนสุดของโค้ด (ภาพจากไฟล์ Eva Kit ถ่ายตอนยังวาง 5 บรรทัด ตอนนี้ปล่อย `SCENE_IP` ว่างไว้)*

**10.** ใน <b>BENTO IDE</b> กด <b>Run on Emulator</b> <!-- emu-ok: โหมดที่ Emulator เป็นทางหลัก -->

<img src="../../slides/img/steps/s11/s11-r5-st-eva-10.webp" alt="เลข 10 ปุ่ม Run on Emulator (ภาพจากไฟล์ Eva Kit)" width="720"> <!-- emu-ok: โหมดที่ Emulator เป็นทางหลัก -->

*เลข 10: ปุ่ม Run on Emulator (ภาพจากไฟล์ Eva Kit)* <!-- emu-ok: โหมดที่ Emulator เป็นทางหลัก -->

**11.** ใน <b>Emulator</b> แผง <b>Virtual Hardware Console</b> กด <b>F1</b> ค้างไว้

<img src="../../slides/img/steps/s11/s11-r5-st-rt-11.webp" alt="เลข 11 ปุ่ม F1 ในแผง Virtual Hardware Console (ภาพถ่ายก่อนจับคู่ จอจึงขึ้น จับคู่ BENTO IDE ใน Scene ของเราหลังจับคู่ต้องไม่ขึ้นป้ายนี้)" width="720">

*เลข 11: ปุ่ม F1 ในแผง Virtual Hardware Console (ภาพถ่ายก่อนจับคู่ จอจึงขึ้น "จับคู่ BENTO IDE ใน Scene" ของเราหลังจับคู่ต้องไม่ขึ้นป้ายนี้)*

**12.** ใน <b>Scene</b> แถบบน กด <b>แผงช่าง</b> แล้วดูแผงข้อความ MQTT

<img src="../../slides/img/steps/s11/s11-r5-st-rt-12.webp" alt="เลข 12 ปุ่ม แผงช่าง" width="720">

*เลข 12: ปุ่ม แผงช่าง*

<img src="../../slides/img/steps/s11/s11-r5-real-rt-idle.webp" alt="ซ้าย Emulator reTerminal linked USR LED off ขวา Scene ชิ้น reTerminal USR LED 0 ก่อนกด F1" width="720">

*ก่อนกด F1: A **USR LED: off** B **USR LED 0***

<img src="../../slides/img/steps/s11/s11-r5-real-rt-f1-usrled.webp" alt="ซ้าย Emulator reTerminal กด F1 จุด A USR LED: on จุด B ขวา Scene ชิ้น reTerminal Key F1 1 จุด C USR LED 1 จุด D" width="720">

*A กด **F1** B **USR LED: on** C **Key F1 1** D **USR LED 1***

<img src="../../slides/img/steps/s11/s11-r8-live-4-esi.webp" alt="แผงข้อความ MQTT จุด A ช่องที่มา จุด B แถวบอร์ด จุด C แถว Scene" width="720">

*จุด A ช่อง **ที่มา** จุด B แถว `esi/rt1/state` จาก **บอร์ด** จุด C แถวที่ Scene สร้างเอง*

#### บอร์ดจริง: Eva Kit ของฉันขยับชิ้นใน Scene

<b>ก่อนเริ่ม</b> เปิด <code>esi-board-live.bentoscene</code> ใน Scene Eva Kit ต่อ Wi-Fi วงเดียวกับโน้ตบุ๊ก (การ์ด <b>Wi-Fi Setting</b> บนจอบอร์ด) เสียบ USB

**1.** ใน <b>Scene</b> แผงซ้าย กล่องเหลือง กด <b>ตั้งค่าความปลอดภัย</b>

<img src="../../slides/img/steps/s11/s11-r5-st-rb-01.webp" alt="เลข 1 ลิงก์ ตั้งค่าความปลอดภัย" width="720">

*เลข 1: ลิงก์ ตั้งค่าความปลอดภัย*

**2.** ใน <b>Scene</b> แถบซ้ายของหน้าตั้งค่า กด <b>เครือข่าย</b>

<img src="../../slides/img/steps/s11/s11-r5-st-rb-02.webp" alt="เลข 2 เมนู เครือข่าย" width="720">

*เลข 2: เมนู เครือข่าย*

**3.** ใน <b>Scene</b> เลื่อนลง เลือก <b>ทุกเครื่องในเครือข่าย</b>

<img src="../../slides/img/steps/s11/s11-r5-st-rb-03.webp" alt="เลข 3 ตัวเลือก ทุกเครื่องในเครือข่าย" width="720">

*เลข 3: ตัวเลือก ทุกเครื่องในเครือข่าย*

**4.** ใน <b>Scene</b> กด <b>บันทึกและเริ่มโบรกเกอร์กับ PLC ใหม่</b>

<img src="../../slides/img/steps/s11/s11-r5-st-rb-04.webp" alt="เลข 4 ปุ่มบันทึกและเริ่มใหม่" width="720">

*เลข 4: ปุ่มบันทึกและเริ่มใหม่*

**5.** ใน <b>Scene</b> ช่อง <b>รหัสลับ</b> พิมพ์รหัสของเรา 12 ตัวขึ้นไป

**6.** ใน <b>Scene</b> ช่อง <b>พิมพ์ซ้ำ</b> พิมพ์รหัสเดิม

**7.** ใน <b>Scene</b> กด <b>ตั้งรหัสลับและล็อกเลย</b>

<img src="../../slides/img/steps/s11/s11-r5-st-rb-05.webp" alt="เลข 5 เลข 6 เลข 7 ช่องรหัสลับ ช่องพิมพ์ซ้ำ ปุ่มตั้งรหัสลับ" width="720">

*เลข 5 เลข 6 เลข 7: ช่องรหัสลับ ช่องพิมพ์ซ้ำ ปุ่มตั้งรหัสลับ*

> **จากนี้ Emulator ต้องจับคู่ BENTO IDE ก่อน** · BENTO IDE จำการจับคู่ครั้งล่าสุดเท่านั้น เปลี่ยนไปใช้อีกระบบ หรือกลับมาจากระบบอื่นที่จับคู่ไว้ ให้จับคู่ใหม่ (เมื่อ Scene ไม่รับ ดูหัวข้อ "ถ้า Scene ไม่รับ Emulator")

**8.** ใน <b>Scene</b> กด <b>แชร์ตอนนี้</b>

<img src="../../slides/img/steps/s11/s11-r5-st-rb-08.webp" alt="เลข 8 ปุ่ม แชร์ตอนนี้" width="720">

*เลข 8: ปุ่ม แชร์ตอนนี้*

**9.** ใน <b>Scene</b> กด <b>✕</b> ปิดหน้าตั้งค่า

<img src="../../slides/img/steps/s11/s11-r5-st-rb-09.webp" alt="เลข 9 ปุ่มกากบาทของหน้าตั้งค่า" width="720">

*เลข 9: ปุ่มกากบาทของหน้าตั้งค่า*

**10.** ใน <b>Scene</b> ใต้แถบบน กดป้าย <b>แชร์แล้ว · เฉพาะที่จับคู่</b>

<img src="../../slides/img/steps/s11/s11-r5-st-rb-10.webp" alt="เลข 10 ป้าย แชร์แล้ว" width="720">

*เลข 10: ป้าย แชร์แล้ว*

**11.** ใน <b>Scene</b> กด <b>จับคู่บอร์ด</b>

<img src="../../slides/img/steps/s11/s11-r5-st-rb-11.webp" alt="เลข 11 ปุ่ม จับคู่บอร์ด" width="720">

*เลข 11: ปุ่ม จับคู่บอร์ด*

**12.** ใน <b>Scene</b> ช่อง <b>ชื่อบอร์ด</b> พิมพ์ <code>bento-eva-board</code> (ตรงกับ <code>CLIENT</code> ในโปรแกรม)

**13.** ใน <b>Scene</b> ช่อง <b>บทบาท</b> เลือก <b>ผู้ควบคุม (สั่งงานได้)</b>

**14.** ใน <b>Scene</b> ติ๊ก <code>esi/eva1/state</code> ช่องเดียว

**15.** ใน <b>Scene</b> กด <b>สร้างรหัส</b>

<img src="../../slides/img/steps/s11/s11-r5-st-rb-12.webp" alt="เลข 12 เลข 13 เลข 14 เลข 15 ชื่อบอร์ด บทบาทผู้ควบคุม หัวข้อ esi/eva1/state และปุ่มสร้างรหัส" width="720">

*เลข 12 เลข 13 เลข 14 เลข 15: ชื่อบอร์ด บทบาทผู้ควบคุม หัวข้อ esi/eva1/state และปุ่มสร้างรหัส*

> **เช็กก่อนต่อบอร์ด:** ที่จอบอร์ด หน้า Home › การ์ด **BENTO Playground** ถ้ายังมีโปรแกรมเก่ารันอยู่ ให้ลบก่อน
> - กดปุ่มถังขยะที่แถวบนของหน้า (ถ้าขึ้น **Tap again** ให้กดซ้ำ)
> - ถ้าโปรแกรมเต็มจอ ให้แตะมุมซ้ายบนของจอ › **Delete** › **Tap again**
>
> บอร์ดจะเริ่มใหม่เอง ถ้าข้ามขั้นนี้ TERMINAL จะขึ้น `[MQTT] Connecting to …` เองทั้งที่ยังไม่ได้รันอะไร

**16.** ใน <b>BENTO IDE</b> (เสียบสาย USB แล้ว เลือกบอร์ด Eval Kit) กด <b>Connect</b>

<img src="../../slides/img/steps/s11/s11-r5-st-rb-16.webp" alt="เลข 16 ปุ่ม Connect" width="720">

*เลข 16: ปุ่ม Connect*

**17.** ใน <b>Chrome</b> กล่องเลือกพอร์ต เลือก <b>KitProg3</b>

<img src="../../slides/img/steps/s11/s11-r5-st-rb-17.webp" alt="เลข 17 พอร์ต KitProg3" width="720">

*เลข 17: พอร์ต KitProg3*

**18.** ใน <b>Chrome</b> กล่องเดิม กด <b>Connect</b>

<img src="../../slides/img/steps/s11/s11-r5-st-rb-18.webp" alt="เลข 18 ปุ่ม Connect ในกล่องพอร์ต" width="720">

*เลข 18: ปุ่ม Connect ในกล่องพอร์ต*

**19.** ใน <b>BENTO IDE</b> ช่องล่างของ <b>TERMINAL</b> พิมพ์ <code>import mqtt</code> แล้ว Enter

<img src="../../slides/img/steps/s11/s11-r5-st-rb-19.webp" alt="เลข 19 พิมพ์ import mqtt ใน TERMINAL" width="720">

*เลข 19: พิมพ์ import mqtt ใน TERMINAL*

**20.** ใน <b>Scene</b> แผ่นรหัส กดปุ่ม <b>คัดลอกบรรทัด</b> (ได้ 2 บรรทัด) แล้วใน <b>BENTO IDE</b> วาง กด Home (Mac: ⌘+←) ถ้าเห็น <code>import mqtt mqtt.pair</code> ติดกัน พิมพ์ <code>;</code> หลัง <code>import mqtt</code> แล้ว Enter

<img src="../../slides/img/steps/s11/s11-r5-st-rb-20.webp" alt="เลข 20 บรรทัด mqtt.pair รหัสและ IP ปิดทึบ" width="720">

*เลข 20: บรรทัด mqtt.pair รหัสและ IP ปิดทึบ*

**21.** ใน <b>Scene</b> การ์ด <b>บอร์ดขอเข้าร่วม</b> ตรวจชื่อ แล้วกด <b>รับบอร์ดนี้</b>

<img src="../../slides/img/steps/s11/s11-r5-st-rb-21.webp" alt="เลข 21 ปุ่ม รับบอร์ดนี้" width="720">

*เลข 21: ปุ่ม รับบอร์ดนี้*

**22.** ใน <b>Scene</b> แผ่นรหัส กด <b>เสร็จ</b>

<img src="../../slides/img/steps/s11/s11-r5-st-rb-22.webp" alt="เลข 22 ปุ่ม เสร็จ" width="720">

*เลข 22: ปุ่ม เสร็จ*

**23.** ใน <b>Scene</b> แผง <b>ต่อบอร์ด</b> กดไอคอน <b>คัดลอก</b> ของกล่อง 5 บรรทัด

<img src="../../slides/img/steps/s11/s11-r8-st-rb-23.webp" alt="เลข 23 ไอคอนคัดลอกกล่อง 5 บรรทัด" width="720">

*เลข 23: ไอคอนคัดลอกกล่อง 5 บรรทัด*

**24.** ใน <b>BENTO IDE</b> เปิด <code>esi-eva-board-to-scene</code> ใหม่ (กิจกรรม 1 (3/5) ขั้น 4–7) จบที่ <b>Open in Python</b>

<img src="../../slides/img/steps/s11/s11-r5-p-rb-24.webp" alt="เลข 24 ปุ่ม Open in Python" width="720">

*เลข 24: ปุ่ม Open in Python*

**25.** ใน <b>BENTO IDE</b> ลากเลือกบรรทัด 1–6 (<code>SCENE_IP = ""</code> ถึง <code>PREFIX = "esi/"</code>)

<img src="../../slides/img/steps/s11/s11-r5-p-rb-25.webp" alt="เลข 25 บรรทัด 1–6 ที่เลือก" width="720">

*เลข 25: บรรทัด 1–6 ที่เลือก*

**26.** ใน <b>BENTO IDE</b> Ctrl+V (Mac ⌘V) วาง 5 บรรทัดจากขั้น 23 ทับ เช็ก: บรรทัด 1 ขึ้นต้น <code>BROKER =</code> และมี <code>PREFIX</code> บรรทัดเดียว

<img src="../../slides/img/steps/s11/s11-r5-p-rb-26s.webp" alt="เลข 26 5 บรรทัดที่วางแล้ว" width="720">

*เลข 26: 5 บรรทัดที่วางแล้ว*

**27.** ใน <b>BENTO IDE</b> บนซ้าย กด <b>Program to Device</b>

<img src="../../slides/img/steps/s11/s11-r5-p-rb-27.webp" alt="เลข 27 ปุ่ม Program to Device" width="720">

*เลข 27: ปุ่ม Program to Device*

**28.** ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b>

<img src="../../slides/img/steps/s11/s11-r5-p-rb-28.webp" alt="เลข 28 ปุ่ม Replace" width="720">

*เลข 28: ปุ่ม Replace*

**29.** ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b>

<img src="../../slides/img/steps/s11/s11-r5-p-rb-29.webp" alt="เลข 29 ปุ่ม OK" width="720">

*เลข 29: ปุ่ม OK*

<img src="../../slides/img/steps/s11/s11-p-rb-pair-result.webp" alt="TERMINAL หลังจับคู่ ขึ้น PAIR paired as bento-eva-board" width="720">

*หลังขั้น 22: <code>[PAIR] paired as 'bento-eva-board'</code>*

<img src="../../slides/img/steps/s11/s11-p-rb-live.webp" alt="Scene ชิ้น Eva Kit ขึ้นค่าจากบอร์ดจริง จุดเขียว" width="720">

*หลังขั้น 29: จุดเขียว ค่าบนชิ้นตามบอร์ด*

<img src="../../slides/img/steps/s11/s11-st-rb-90.webp" alt="Scene ปฏิเสธบอร์ดที่จับคู่ด้วยบทบาทผิด" width="720">

*ตัวอย่างที่ผิด: บทบาท <b>เกตเวย์</b> ถูกปฏิเสธ*

> <b>ควรเห็น</b> หมุนลูกบิดบน Eva Kit ค่าบนชิ้นเปลี่ยนตาม แถวซ้ายอาจยังเขียน "ต่อแล้ว รอค่าแรก" ดูที่ชิ้น

> <b>ถ้าเห็นแบบนี้</b> ชิ้นในฉากขึ้นออฟไลน์หลังราว 30 นาที = โปรแกรมหยุดเองตามที่ออกแบบ กดปุ่ม <b>RESET</b> บนบอร์ด (หรือ <b>Program to Device</b> อีกครั้ง)

> <b>ปุ่มและสัมผัสบนบอร์ด:</b> กดค้างไว้ 2–3 วินาที (บอร์ดส่งค่าวินาทีละครั้ง กดสั้นการ์ดอาจไม่ทันเห็น)

> <b>ถ้าไม่เห็นแบบนี้:</b> ถูกปฏิเสธ: จับคู่ใหม่ บทบาท <b>ผู้ควบคุม</b> และชื่อต้องเป็น <code>bento-eva-board</code> <code>cannot reach</code>: Wi-Fi คนละวง หรือบรรทัดไม่ครบ: กด <b>คัดลอกบรรทัด</b> ใหม่แล้ววางอีกครั้ง

#### บอร์ดจริง: reTerminal ของฉันขยับชิ้นใน Scene

<b>ก่อนเริ่ม</b> ทำขั้นแชร์ (บอร์ดจริง Eva Kit ขั้น 1–9) แล้ว reTerminal ต่อ Wi-Fi วงเดียวกัน ถ้าจับคู่ IDE กับ reTerminal แล้ว (คาบ 6) ข้ามขั้น 7–13 ถ้าขั้น 6 ขึ้นกล่อง <b>แทนที่โค้ดในตัวแก้ไข?</b> กดปุ่มม่วง

**1.** ใน <b>BENTO IDE</b> หน้า <b>Welcome</b> กดการ์ด <b>BENTO RPi (reTerminal)</b>

<img src="../../slides/img/steps/s11/s11-r5-rtr-01.webp" alt="เลข 1 การ์ด BENTO RPi" width="720">

*เลข 1: การ์ด BENTO RPi*

**2.** ใน <b>BENTO IDE</b> กด <b>✕</b> ปิดหน้าต่าง

<img src="../../slides/img/steps/s11/s11-r5-rtr-02.webp" alt="เลข 2 ปุ่มปิดหน้าต่าง" width="720">

*เลข 2: ปุ่มปิดหน้าต่าง*

**3.** ใน <b>BENTO IDE</b> กด <b>Examples</b>

<img src="../../slides/img/steps/s11/s11-r5-rtr-03.webp" alt="เลข 3 ปุ่ม Examples" width="720">

*เลข 3: ปุ่ม Examples*

**4.** ใน <b>BENTO IDE</b> ช่องค้น พิมพ์ <a href="https://ide.bentoedge.com/?example=esi-reterminal-board-to-scene" target="_blank"><code>esi-reterminal-board-to-scene</code></a>

<img src="../../slides/img/steps/s11/s11-r5-rtr-04.webp" alt="เลข 4 ช่องค้นตัวอย่าง" width="720">

*เลข 4: ช่องค้นตัวอย่าง*

**5.** ใน <b>BENTO IDE</b> กดการ์ดตัวอย่าง

<img src="../../slides/img/steps/s11/s11-r5-rtr-05.webp" alt="เลข 5 การ์ดตัวอย่าง" width="720">

*เลข 5: การ์ดตัวอย่าง*

**6.** ใน <b>BENTO IDE</b> กด <b>Open in Python</b>

<img src="../../slides/img/steps/s11/s11-r5-rtr-06.webp" alt="เลข 6 ปุ่ม Open in Python" width="720">

*เลข 6: ปุ่ม Open in Python*

**7.** ใน <b>BENTO IDE</b> กด <b>Program to Device</b>

<img src="../../slides/img/steps/s11/s11-r5-rtr-07.webp" alt="เลข 7 ปุ่ม Program to Device" width="720">

*เลข 7: ปุ่ม Program to Device*

**8.** ที่จอ <b>reTerminal</b> เปิด <b>Settings</b> › <b>BENTO IDE</b>

<img src="../../slides/img/steps/s11/s11-r5-rtr-08.webp" alt="เลข 8 เมนู BENTO IDE บน reTerminal" width="720">

*เลข 8: เมนู BENTO IDE บน reTerminal*

**9.** ที่จอ <b>reTerminal</b> พิมพ์ PIN จากการ์ดใน IDE ลงช่อง <b>PIN from BENTO IDE</b>

<img src="../../slides/img/steps/s11/s11-r6-rtr-pin-card.webp" alt="จุด A การ์ด PIN ใน IDE (ปิดทึบ)" width="720">

*A: การ์ด PIN ใน IDE (ปิดทึบ)*

<img src="../../slides/img/steps/s11/s11-r5-rtr-09b.webp" alt="เลข 9 ช่อง PIN บน reTerminal" width="720">

*เลข 9: ช่อง PIN บน reTerminal*

**10.** ที่จอ <b>reTerminal</b> ช่อง <b>Enter your BENTO PIN</b> พิมพ์ BENTO PIN ของเครื่อง (โค้ชบอก)

<img src="../../slides/img/steps/s11/s11-r5-rtr-10.webp" alt="เลข 10 ช่อง BENTO PIN" width="720">

*เลข 10: ช่อง BENTO PIN*

**11.** ที่จอ <b>reTerminal</b> แตะ <b>OK</b>

<img src="../../slides/img/steps/s11/s11-r5-rtr-11.webp" alt="เลข 11 ปุ่ม OK" width="720">

*เลข 11: ปุ่ม OK*

**12.** ใน <b>BENTO IDE</b> การ์ด <b>Is this your board?</b> กด <b>Yes</b>

<img src="../../slides/img/steps/s11/s11-r5-rtr-12.webp" alt="เลข 12 ปุ่ม Yes" width="720">

*เลข 12: ปุ่ม Yes*

**13.** ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b>

<img src="../../slides/img/steps/s11/s11-r5-rtr-13.webp" alt="เลข 13 ปุ่ม OK" width="720">

*เลข 13: ปุ่ม OK*

**14.** ใน <b>Scene</b> ใต้แถบบน กดป้าย <b>แชร์แล้ว · เฉพาะที่จับคู่</b>

<img src="../../slides/img/steps/s11/s11-r5-rtr-14.webp" alt="เลข 14 ป้าย แชร์แล้ว" width="720">

*เลข 14: ป้าย แชร์แล้ว*

**15.** ใน <b>Scene</b> กด <b>จับคู่บอร์ด</b>

<img src="../../slides/img/steps/s11/s11-r5-rtr-15.webp" alt="เลข 15 ปุ่ม จับคู่บอร์ด" width="720">

*เลข 15: ปุ่ม จับคู่บอร์ด*

**16.** ใน <b>Scene</b> ช่อง <b>ชื่อบอร์ด</b> พิมพ์ <code>bento-rt-board</code>

<img src="../../slides/img/steps/s11/s11-r5-rtr-16a.webp" alt="เลข 16 เลข 17 ชื่อกับบทบาท (ภาพของ Eva Kit)" width="720">

*เลข 16 เลข 17: ชื่อกับบทบาท (ภาพของ Eva Kit)*

**17.** ใน <b>Scene</b> ช่อง <b>บทบาท</b> เลือก <b>ผู้ควบคุม (สั่งงานได้)</b>

**18.** ใน <b>Scene</b> ถ้าช่อง <code>esi/eva1/state</code> ติ๊กอยู่ (เช่นในภาพ) กดช่องนั้นเอาติ๊กออก

<img src="../../slides/img/steps/s11/s11-r7-rtr-18b.webp" alt="เลข 18 เลข 19 เลข 20 เอาติ๊ก esi/eva1/state ออก ติ๊ก esi/rt1/state แล้วกดสร้างรหัส" width="720">

*เลข 18 เลข 19 เลข 20: เอาติ๊ก esi/eva1/state ออก ติ๊ก esi/rt1/state แล้วกดสร้างรหัส*

**19.** ใน <b>Scene</b> ติ๊ก <code>esi/rt1/state</code> ให้เหลือติ๊กช่องเดียว

**20.** ใน <b>Scene</b> กด <b>สร้างรหัส</b>

reTerminal ที่มีโปรแกรมรันอยู่ พิมพ์ <code>mqtt.pair</code> ใน TERMINAL แล้วไม่เกิดอะไร จึงส่งเป็นโปรแกรม 2 บรรทัด (รหัสใช้ได้ 10 นาที)

**21.** ใน <b>BENTO IDE</b> คลิกในช่องโค้ด

<img src="../../slides/img/steps/s11/s11-r7-rtr-21.webp" alt="เลข 21 ช่องโค้ด" width="720">

*เลข 21: ช่องโค้ด*

**22.** ใน <b>BENTO IDE</b> กด Ctrl+A (Mac ⌘A) เลือกโค้ดทั้งหมด

<img src="../../slides/img/steps/s11/s11-r7-rtr-22.webp" alt="เลข 22 โค้ดถูกเลือกทั้งหมด" width="720">

*เลข 22: โค้ดถูกเลือกทั้งหมด*

**23.** ใน <b>Scene</b> แผ่นรหัส กดปุ่ม <b>คัดลอกบรรทัด</b> (ได้ 2 บรรทัด) แล้ววางใน <b>BENTO IDE</b>

<img src="../../slides/img/steps/s11/s11-r7-rtr-23.webp" alt="เลข 23 บรรทัด 1" width="720">

*เลข 23: บรรทัด 1*

**24.** ใน <b>BENTO IDE</b> บรรทัด 2 เติม <code>print(</code> หน้า <code>mqtt.pair</code> และ <code>)</code> ท้ายบรรทัด

<img src="../../slides/img/steps/s11/s11-r7-rtr-24.webp" alt="เลข 24 2 บรรทัด ก่อนเติมรหัสกับ IP" width="720">

*เลข 24: 2 บรรทัด ก่อนเติมรหัสกับ IP*

**25.** ใน <b>BENTO IDE</b> กด <b>Program to Device</b>

<img src="../../slides/img/steps/s11/s11-r7-rtr-25.webp" alt="เลข 25 ปุ่ม Program to Device" width="720">

*เลข 25: ปุ่ม Program to Device*

**26.** ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b>

<img src="../../slides/img/steps/s11/s11-r7-rtr-26.webp" alt="เลข 26 ปุ่ม OK" width="720">

*เลข 26: ปุ่ม OK*

**27.** ใน <b>Scene</b> การ์ด <b>บอร์ดขอเข้าร่วม</b> กด <b>รับบอร์ดนี้</b>

<img src="../../slides/img/steps/s11/s11-r7-rtr-27.webp" alt="เลข 27 ปุ่ม รับบอร์ดนี้ (ภาพของ Eva Kit)" width="720">

*เลข 27: ปุ่ม รับบอร์ดนี้ (ภาพของ Eva Kit)*

**28.** ใน <b>Scene</b> แผ่นรหัส กด <b>เสร็จ</b>

<img src="../../slides/img/steps/s11/s11-r7-rtr-28.webp" alt="เลข 28 ปุ่ม เสร็จ (ภาพของ Eva Kit)" width="720">

*เลข 28: ปุ่ม เสร็จ (ภาพของ Eva Kit)*

**29.** ใน <b>BENTO IDE</b> กด <b>Examples</b>

<img src="../../slides/img/steps/s11/s11-r7-rtr-29.webp" alt="เลข 29 ปุ่ม Examples" width="720">

*เลข 29: ปุ่ม Examples*

**30.** ใน <b>BENTO IDE</b> ช่องค้น พิมพ์ <a href="https://ide.bentoedge.com/?example=esi-reterminal-board-to-scene" target="_blank"><code>esi-reterminal-board-to-scene</code></a>

<img src="../../slides/img/steps/s11/s11-r7-rtr-30.webp" alt="เลข 30 ช่องค้นตัวอย่าง" width="720">

*เลข 30: ช่องค้นตัวอย่าง*

**31.** ใน <b>BENTO IDE</b> กดการ์ดตัวอย่าง

<img src="../../slides/img/steps/s11/s11-r7-rtr-31.webp" alt="เลข 31 การ์ดตัวอย่าง" width="720">

*เลข 31: การ์ดตัวอย่าง*

**32.** ใน <b>BENTO IDE</b> กด <b>Open in Python</b>

<img src="../../slides/img/steps/s11/s11-r7-rtr-32.webp" alt="เลข 32 ปุ่ม Open in Python" width="720">

*เลข 32: ปุ่ม Open in Python*

**33.** ใน <b>BENTO IDE</b> กล่อง <b>แทนที่โค้ดในตัวแก้ไข?</b> กดปุ่มม่วง <b>เปิด …</b>

<img src="../../slides/img/steps/s11/s11-r7-rtr-33.webp" alt="เลข 33 กล่องแทนที่โค้ด ปุ่มม่วง" width="720">

*เลข 33: กล่องแทนที่โค้ด ปุ่มม่วง*

**34.** ใน <b>Scene</b> แผง <b>ต่อบอร์ด</b> กดไอคอน <b>คัดลอก</b> ของกล่อง 5 บรรทัด

<img src="../../slides/img/steps/s11/s11-r8-rtr-34.webp" alt="เลข 34 ไอคอนคัดลอก" width="720">

*เลข 34: ไอคอนคัดลอก*

**35.** ใน <b>BENTO IDE</b> ลากเลือกบรรทัด 1–6 (<code>SCENE_IP = ""</code> ถึง <code>PREFIX = "esi/"</code>)

<img src="../../slides/img/steps/s11/s11-r7-rtr-35.webp" alt="เลข 35 บรรทัด 1–6 ที่เลือก" width="720">

*เลข 35: บรรทัด 1–6 ที่เลือก*

**36.** ใน <b>BENTO IDE</b> Ctrl+V (Mac ⌘V) วาง 5 บรรทัดจากขั้น 34 ทับ เช็ก: บรรทัด 1 ขึ้นต้น <code>BROKER =</code> และมี <code>PREFIX</code> บรรทัดเดียว

<img src="../../slides/img/steps/s11/s11-r7-rtr-36.webp" alt="เลข 36 5 บรรทัดที่วางแล้ว" width="720">

*เลข 36: 5 บรรทัดที่วางแล้ว*

**37.** ใน <b>BENTO IDE</b> บนซ้าย กด <b>Program to Device</b>

<img src="../../slides/img/steps/s11/s11-r7-rtr-37.webp" alt="เลข 37 ปุ่ม Program to Device" width="720">

*เลข 37: ปุ่ม Program to Device*

**38.** ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b>

<img src="../../slides/img/steps/s11/s11-r7-rtr-38.webp" alt="เลข 38 ปุ่ม OK" width="720">

*เลข 38: ปุ่ม OK*

<img src="../../slides/img/steps/s11/s11-r2-unit-linked.webp" alt="จอ reTerminal ขึ้น linked และ USR LED off ก่อนกด F1" width="720">

*จอ reTerminal: <b>linked</b>*

<img src="../../slides/img/steps/s11/s11-r2-piece-before.webp" alt="ชิ้น reTerminal ใน Scene ไฟ USR 0 ปุ่ม F1 0" width="720">

*ชิ้นใน Scene ก่อนกด*

<img src="../../slides/img/steps/s11/s11-r2-unit-f1.webp" alt="จอ reTerminal ขณะกด F1 ช่อง F1 สีเขียว USR LED on" width="720">

*กด F1 ค้าง: <b>USR LED: on</b>*

<img src="../../slides/img/steps/s11/s11-r2-piece-f1.webp" alt="ชิ้น reTerminal ใน Scene ไฟ USR 1 ปุ่ม F1 1" width="720">

*ชิ้น: <b>ปุ่ม F1 1</b> <b>ไฟ USR 1</b>*

> <b>ควรเห็น</b> จอ reTerminal ขึ้น <b>linked</b> และชิ้นใน Scene ขึ้น <b>รอบสแกน (ms)</b> กดปุ่ม <b>F1</b> ของ reTerminal ค้าง: จอขึ้น <b>USR LED: on</b> และชิ้นขึ้น <b>ปุ่ม F1 1</b> <b>ไฟ USR 1</b>

> <b>ถ้าเห็นแบบนี้</b> ชิ้นในฉากขึ้นออฟไลน์หลังราว 30 นาที = โปรแกรมหยุดเองตามที่ออกแบบ กด <b>Program to Device</b> อีกครั้ง

> <b>ถ้าไม่เห็นแบบนี้:</b> จอไม่ขึ้น linked: เรียกโค้ช บอร์ดมีปัญหา: ใช้ทาง Emulator ของกิจกรรม 1 (4/5)

#### 8) ทำเอง: วางชิ้น Eva Kit ในหน้างานของทีม แล้วบันทึก

<b>เป้า</b> หน้างานของทีม (คาบ 10) มีชิ้น Eva Kit ชื่อ <code>eva-07</code> บันทึกแล้วเปิดกลับมายังอยู่ ชิ้นที่วางเองยังไม่ผูกกับหัวข้อ ค่าจึงไม่ขึ้น

**1.** ใน <b>Scene</b> แถบบน กด <b>ไฟล์</b>

<img src="../../slides/img/steps/s11/s11-r8-team-01.webp" alt="เลข 1 ปุ่ม ไฟล์" width="720">

*เลข 1: ปุ่ม ไฟล์*

**2.** ใน <b>Scene</b> เมนูนั้น เลือก <b>เปิดล่าสุด</b>

<img src="../../slides/img/steps/s11/s11-r8-team-02.webp" alt="เลข 2 เปิดล่าสุด" width="720">

*เลข 2: เปิดล่าสุด*

**3.** ใน <b>Scene</b> หน้าต่าง <b>เปิดล่าสุด</b> เลือกหน้างานของทีม (ยังไม่มี ใช้ <b>ถังน้ำของฉัน</b>)

<img src="../../slides/img/steps/s11/s11-r8-team-03.webp" alt="เลข 3 หน้างานของทีม" width="720">

*เลข 3: หน้างานของทีม*

**4.** ใน <b>Scene</b> แถบบน กด <b>สร้าง</b>

<img src="../../slides/img/steps/s11/s11-r8-team-04.webp" alt="เลข 4 ปุ่ม สร้าง" width="720">

*เลข 4: ปุ่ม สร้าง*

**5.** ใน <b>Scene</b> ช่องค้นด้านล่าง พิมพ์ <code>Evaluation</code>

<img src="../../slides/img/steps/s11/s11-r8-team-05.webp" alt="เลข 5 ช่องค้น" width="720">

*เลข 5: ช่องค้น*

**6.** ใน <b>Scene</b> ถ้าขึ้น <b>ไม่พบ</b> กด <b>ดูทุกอุตสาหกรรม</b>

<img src="../../slides/img/steps/s11/s11-r8-team-06.webp" alt="เลข 6 ดูทุกอุตสาหกรรม" width="720">

*เลข 6: ดูทุกอุตสาหกรรม*

**7.** ใน <b>Scene</b> กดการ์ด <b>บอร์ด PSoC Edge Evaluation Kit</b>

<img src="../../slides/img/steps/s11/s11-r8-team-07.webp" alt="เลข 7 การ์ด Eva Kit" width="720">

*เลข 7: การ์ด Eva Kit*

**8.** ใน <b>Scene</b> เลื่อนเมาส์ไปจุดที่ Eva Kit แทน แล้วคลิกวาง

<img src="../../slides/img/steps/s11/s11-r8-team-08.webp" alt="เลข 8 จุดวางชิ้น" width="720">

*เลข 8: จุดวางชิ้น*

**9.** ใน <b>Scene</b> แผงขวา ช่อง <b>ชื่อไทย</b> พิมพ์ <code>eva-07</code>

<img src="../../slides/img/steps/s11/s11-r8-team-09.webp" alt="เลข 9 ช่อง ชื่อไทย" width="720">

*เลข 9: ช่อง ชื่อไทย*

**10.** ใน <b>Scene</b> แถบบน (ยังอยู่ในโหมดสร้าง) กดไอคอน <b>บันทึก</b>

<img src="../../slides/img/steps/s11/s11-r8-team-10.webp" alt="เลข 10 ไอคอนบันทึก" width="720">

*เลข 10: ไอคอนบันทึก*

**11.** ใน <b>Scene</b> ถ้าขึ้น <b>ยังไม่ได้ตั้งโฟลเดอร์</b> กด <b>เลือกโฟลเดอร์สำหรับสำเนา</b> (ไม่ขึ้น ข้ามไปข้อ 15)

<img src="../../slides/img/steps/s11/s11-r8-team-11.webp" alt="เลข 11 ปุ่ม เลือกโฟลเดอร์สำหรับสำเนา" width="720">

*เลข 11: ปุ่ม เลือกโฟลเดอร์สำหรับสำเนา*

**12.** ใน <b>Scene</b> หน้าต่างเลือกโฟลเดอร์ คลิกโฟลเดอร์ของทีม

<img src="../../slides/img/steps/s11/s11-r8-team-12.webp" alt="เลข 12 โฟลเดอร์ของทีม" width="720">

*เลข 12: โฟลเดอร์ของทีม*

**13.** ใน <b>Scene</b> หน้าต่างเลือกโฟลเดอร์ กด <b>Open</b>

<img src="../../slides/img/steps/s11/s11-r8-team-13.webp" alt="เลข 13 ปุ่ม Open" width="720">

*เลข 13: ปุ่ม Open*

**14.** ใน <b>Scene</b> ช่องตั้งชื่อสำเนา กด <b>บันทึกเป็นสำเนา</b>

<img src="../../slides/img/steps/s11/s11-r8-team-14.webp" alt="เลข 14 ปุ่ม บันทึกเป็นสำเนา" width="720">

*เลข 14: ปุ่ม บันทึกเป็นสำเนา*

**15.** ใน <b>Scene</b> แถบบน กด <b>ออกจากโหมดสร้าง</b>

<img src="../../slides/img/steps/s11/s11-r8-team-15.webp" alt="เลข 15 ออกจากโหมดสร้าง" width="720">

*เลข 15: ออกจากโหมดสร้าง*

**16.** ใน <b>Scene</b> แถบบน กด <b>เปลี่ยนระบบ</b>

<img src="../../slides/img/steps/s11/s11-r8-team-16.webp" alt="เลข 16 ปุ่ม เปลี่ยนระบบ" width="720">

*เลข 16: ปุ่ม เปลี่ยนระบบ*

**17.** ใน <b>Scene</b> รายการ เลือกระบบอื่นที่ไม่ใช่ระบบที่เปิดอยู่ (ออกจากงานของทีมก่อนลองเปิดกลับ ถ้าทำข้อ 11–14 รายการมีเฉพาะระบบในโฟลเดอร์ของทีม เช่น <b>ถังน้ำเล็ก (สำเนา)</b> ถ้าไม่ได้ทำ ใช้ <b>ฟาร์มผัก</b>)

<img src="../../slides/img/steps/s11/s11-r8-team-17f.webp" alt="เลข 17 ระบบอื่นในโฟลเดอร์ของทีม (ทำข้อ 11–14 แล้ว)" width="720">

*เลข 17: ระบบอื่นในโฟลเดอร์ของทีม (ทำข้อ 11–14 แล้ว)*

**18.** ใน <b>Scene</b> แถบบน กด <b>ไฟล์</b>

<img src="../../slides/img/steps/s11/s11-r8-team-18.webp" alt="เลข 18 ปุ่ม ไฟล์" width="720">

*เลข 18: ปุ่ม ไฟล์*

**19.** ใน <b>Scene</b> เมนูนั้น เลือก <b>เปิดล่าสุด</b>

<img src="../../slides/img/steps/s11/s11-r8-team-19.webp" alt="เลข 19 เปิดล่าสุด" width="720">

*เลข 19: เปิดล่าสุด*

**20.** ใน <b>Scene</b> หน้าต่าง <b>เปิดล่าสุด</b> เลือกโปรเจกต์ของทีม

<img src="../../slides/img/steps/s11/s11-r8-team-20.webp" alt="เลข 20 โปรเจกต์ของทีม" width="720">

*เลข 20: โปรเจกต์ของทีม*

<img src="../../slides/img/steps/s11/s11-r4-team-piece.webp" alt="Scene มีชิ้นบอร์ด Eva Kit ชื่อ eva-07" width="720">

*ชิ้นที่วางและตั้งชื่อ eva-07 (ผังในภาพคือถังน้ำ)*

> <b>ควรเห็น</b> หลังเปิดกลับ ชิ้นยังอยู่ และคำนำหน้าหัวข้อยังเป็นค่าเดิม <b>ผ่านเมื่อ</b> ชี้ชิ้นของตัวเองแล้วบอกได้ว่าแทนอะไรในหน้างานจริง

> <b>ถ้าไม่เห็นแบบนี้:</b> เปิดกลับแล้วชิ้นหาย แปลว่ายังไม่ได้บันทึก ทำข้อ 10–14 ใหม่ ถ้าทำข้อ 11–14 สำเนาจะไม่อยู่ใน <b>เปิดล่าสุด</b> เปิดกลับจาก <b>เปลี่ยนระบบ</b> ที่ชื่อลงท้าย (สำเนา) ถ้ารายการมีระบบเดียว (ของเราเอง) ข้ามข้อ 16–20 ไฟล์ <code>esi-board-live.bentoscene</code> ใช้ถึงกิจกรรม 1 เท่านั้น กิจกรรม 2 ถึงงานรวมทำบนโปรเจกต์ทีม ต้องจับคู่ใหม่และวาง 5 บรรทัดของโปรเจกต์นี้


- **ควรเห็น:** หลังเปิดไฟล์ ชิ้น Eva Kit กับ reTerminal อยู่บนพื้น การ์ดค่าทุกช่องเป็น 0 (ยังไม่ได้รับค่า ไม่ใช่ค่าที่วัดได้) ป้ายข้างชิ้น reTerminal เขียน **ไม่ส่งข้อมูล** หลังรันตัวอย่าง Eva Kit ช่อง **Pot** บนจอกับ **ปุ่มหมุน (%)** บนชิ้นเป็นเลขเดียวกัน เกิน 70 ช่อง Scene บนจอขึ้น **warning: 1** และชิ้นมีสามเหลี่ยมเตือนสีเหลือง ช่อง **เสียง (%)** บนชิ้นขยับเองตามไมค์ (บน Emulator เป็นค่าจำลอง) การ์ดของชิ้น Eva Kit มีครบ 19 ค่าตามตารางในข้อ 5 กด F1 ค้างแล้วชิ้น reTerminal ขึ้น **ปุ่ม F1 1** และ **ไฟ USR 1** แผงข้อความ MQTT มีแถว `esi/rt1/state` ที่ช่อง **ที่มา** เป็น **บอร์ด** และแถว `esi/rt1/seen` เป็น **Scene** ป้าย **จำลอง** โดย `cpu_usage` กับ `plc_connections` ในแถวนี้เป็น 0 เพราะบอร์ดไม่ได้ส่ง ไม่ใช่ค่าที่วัดได้ (ป้าย **Simulated** ในแผงซ้ายยังไม่เปลี่ยนตาม ให้ดูช่อง **ที่มา**) หน้างานของทีมเปิดกลับมาแล้วชิ้นยังอยู่ คำนำหน้าหัวข้อยังเป็นค่าเดิม
- **ผ่านเมื่อ:** โค้ชเห็นเลขบนชิ้น Eva Kit เปลี่ยนตามลูกบิด และผู้เรียนชี้ได้ว่าแถวไหนมาจาก **บอร์ด** แถวไหน Scene สร้างเอง
- **ติดขัด:** ชิ้นค้าง 0 ทั้งที่รันตัวอย่างแล้ว ดูว่าบรรทัด 1 ยังเป็น `SCENE_IP = ""` (ถ้าวาง 5 บรรทัดหรือพิมพ์ IP ไว้ ให้เปิดตัวอย่างใหม่) แล้วจับคู่ BENTO IDE ใหม่ (หัวข้อ จับคู่ BENTO IDE) จอตัวอย่างขึ้น **จับคู่ BENTO IDE ใน Scene** แปลว่าเบราว์เซอร์นี้ยังไม่ได้จับคู่ อย่าแก้ **รหัสในไฟล์** ของชิ้น เพราะหัวข้อ MQTT จะเปลี่ยนตาม ชิ้นที่ลากลงเองในหน้างานของทีมยังไม่ผูกกับหัวข้อ ค่าจึงไม่ขึ้น เป็นเรื่องปกติของวันนี้
<!-- coach: เส้นทางบอร์ดจริงเข้า Scene มากับ Scene 0.7.4 -->
- **ถ้าเห็นต่างจากที่เขียน** (ตอนคัดลอก 5 บรรทัดในโหมด 1 หรือกด Stop) จดบอกโค้ช ไฟล์นี้ใช้ถึงกิจกรรม 1 เท่านั้น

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
| โรงงานและเครื่องจักร | การสั่นจาก IMU [`aiot-s07-01-imu-vibration-monitor`](https://ide.bentoedge.com/?example=aiot-s07-01-imu-vibration-monitor&board=ifx.psoc_edge_e84.eval_epc2) (เพิ่มเติม: Edge AI [`hmi-ai-machine-vibration`](https://ide.bentoedge.com/?example=hmi-ai-machine-vibration)) | `vib_rms` | [`hmi-machine-control-scene-mid`](https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid) หรือจอ Studio จากคาบ 10 | `air_low` ของ `hmi-industry-scene-basic` ผ่านแล้ว, `curtain_stop` ดูผลกับโค้ช |
| ฟาร์มและบ่อปลา | ลูกบิดแทนหัววัดออกซิเจนในน้ำ ([`hmi-farm-fish-pond`](https://ide.bentoedge.com/?example=hmi-farm-fish-pond)) | `soil_pct` หรือ `do_pct` | [`hmi-farm-scene-mid`](https://ide.bentoedge.com/?example=hmi-farm-scene-mid) | `fail_safe_soil` ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 |
| ดูแลผู้สูงอายุและสุขภาพ | การล้มจาก IMU [`aiot-s06-02-imu-fall-detection`](https://ide.bentoedge.com/?example=aiot-s06-02-imu-fall-detection) หรือเสียงไอ [`hmi-ai-cough-monitor`](https://ide.bentoedge.com/?example=hmi-ai-cough-monitor) | `fall` หรือ `tilt_deg` | [`hmi-healthcare-scene-mid`](https://ide.bentoedge.com/?example=hmi-healthcare-scene-mid), [`hmi-medical-devices-scene-basic`](https://ide.bentoedge.com/?example=hmi-medical-devices-scene-basic) หรือ [`hmi-elder-care-scene-mid`](https://ide.bentoedge.com/?example=hmi-elder-care-scene-mid) | `med_cabinet` ของ `hmi-elder-care-scene-basic` ผ่านแล้ว, `ai_cough_trend` ของ `hmi-healthcare-scene-mid` ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10, `stale_not_normal` ของ `hmi-healthcare-scene-mid` ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 |
| อาคาร พลังงาน และเมือง | ระดับเสียงจากไมค์ [`aiot-s08-02-mic-sound-level-meter`](https://ide.bentoedge.com/?example=aiot-s08-02-mic-sound-level-meter), ลูกบิดแทน CO2 หรือลูกบิดแทนฝุ่น PM2.5 (เกณฑ์จากความสามารถเพิ่มเติม C ของคาบ 3 [`s03_pm25_alert.py`](../s03-eva-sense/examples/s03_pm25_alert.py) ส่งค่าเฉลี่ย ไม่ใช่ค่าทันที) | `noise_db` `co2_ppm` หรือ `pm25` | [`hmi-city-ops-scene-mid`](https://ide.bentoedge.com/?example=hmi-city-ops-scene-mid), [`hmi-environment-scene-mid`](https://ide.bentoedge.com/?example=hmi-environment-scene-mid), [`hmi-datacenter-scene-mid`](https://ide.bentoedge.com/?example=hmi-datacenter-scene-mid), [`hmi-energy-scene-basic`](https://ide.bentoedge.com/?example=hmi-energy-scene-basic) หรือ [`hmi-building-scene-basic`](https://ide.bentoedge.com/?example=hmi-building-scene-basic) | `overvoltage` ของ `hmi-energy-scene-basic` และ `server_room_hot` ของ `hmi-building-scene-basic` ผ่านแล้ว, `stale_gauge` ของ `hmi-environment-scene-mid` ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10, `meter_comm` ของ `hmi-building-scene-basic` ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10, `sec_retained` ของ `hmi-energy-scene-basic` ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 |
| คลังสินค้า ความปลอดภัย และร้านค้า | ลูกบิดแทนอุณหภูมิห้องเย็น ([`aiot-s10-08-real-sensor-leaves-the-board`](https://ide.bentoedge.com/?example=aiot-s10-08-real-sensor-leaves-the-board&board=ifx.psoc_edge_e84.eval_epc2)) หรือการเอียงกล่องจาก IMU | `temp_c` หรือ `tilt_deg` | [`hmi-logistics-scene-mid`](https://ide.bentoedge.com/?example=hmi-logistics-scene-mid), [`hmi-security-scene-mid`](https://ide.bentoedge.com/?example=hmi-security-scene-mid), [`hmi-pos-scene-basic`](https://ide.bentoedge.com/?example=hmi-pos-scene-basic) หรือ [`hmi-fuel-station-scene-mid`](https://ide.bentoedge.com/?example=hmi-fuel-station-scene-mid) | `fridge_door` ของ `hmi-pos-scene-basic` ผ่านแล้ว, `order_fuel` ดูผลกับโค้ช |

> **อ่านตารางนี้:** คำว่า "ผ่านแล้ว" หมายถึงรันตัวอย่างระดับพื้นฐานของสายนั้นเดี่ยว ๆ ใน BENTO Emulator โดยไม่แก้โค้ดแล้วการ์ดภารกิจขึ้นผ่าน (ภารกิจของคาบ 10) ส่วนภารกิจที่เขียนว่า "ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10" หมายถึงรันตัวอย่างของแถวนั้นจาก Explorer ใน Emulator ที่ ×10 โดยไม่แก้โค้ด (ตัว mid อ่านและรันใน Emulator เท่านั้น) ส่วนภารกิจที่เขียนว่า "ดูผลกับโค้ช" และผลเมื่อรวมกับ Eva Kit กับ reTerminal จริง ให้ดูผลบนจอ Scene กับโค้ช ห้ามเดาว่าจะผ่าน
>
> **ตัวอย่างที่ใช้เซนเซอร์หรือ AI ในตาราง** (`aiot-s06-02-imu-fall-detection`, `aiot-s07-01-imu-vibration-monitor`, `aiot-s08-02-mic-sound-level-meter`, `aiot-s10-08-real-sensor-leaves-the-board`, `hmi-ai-*`) ใช้ได้บน **Eva Kit เท่านั้น** reTerminal ไม่มีเซนเซอร์ในตัว Eva Kit ไม่มีเซนเซอร์อุณหภูมิหรือความชื้น จึงใช้ลูกบิดแทน และต้องให้จอบอกว่ายังไม่มีผลจนกว่าผลแรกจะมา บอกที่มาของผลทุกครั้ง
>
> **จอฐานฝั่ง reTerminal:** `hmi-machine-control-scene-mid`, `hmi-farm-scene-mid` และ `hmi-industry-scene-basic` ค้นไม่เจอใน Examples บน Eva Kit (เปิดบน reTerminal หรือ BENTO Emulator ด้วยลิงก์) `hmi-farm-scene-basic` ถูกซ่อนบน Eva Kit เพราะหน่วยความจำภาพ
>
> หน้างานของทีมจากคาบ 10 ใช้ทำทุกกิจกรรมวันนี้ได้ วางชิ้น Eva Kit ของตัวเองตามขั้น 8 ของกิจกรรม 1 ก่อน แล้วเปิดโปรเจกต์นั้นไว้ตลอดจนจบงานรวม

### กิจกรรม 2 ตรวจชื่อ topic ตามกติกา 7 ข้อ แล้วส่งค่าลูกบิดของ Eva Kit เข้า Scene
- **เป้า:** IoT App จากคาบ 8 ผ่านกติกา 7 ข้อ แล้ว Eva Kit ส่งค่าจากลูกบิดเข้า Scene ของฉันและรับคำสั่งได้ (ใช้ [`examples/s11_eva_field_node.py`](examples/s11_eva_field_node.py) ซึ่งยืมวิธีอ่านลูกบิดจาก [`aiot-s10-08-real-sensor-leaves-the-board`](https://ide.bentoedge.com/?example=aiot-s10-08-real-sensor-leaves-the-board&board=ifx.psoc_edge_e84.eval_epc2) ลูกบิดมีบน Eva Kit เท่านั้น reTerminal ไม่มี)
- **ทาย:** หัวข้อ telemetry ของบอร์ดเราจะชื่ออะไร เขียนลงใบงานก่อนรัน
#### (1/4) ตรวจชื่อ ไม่ต้องใช้บอร์ด

<b>ก่อนเริ่ม</b> เปิดโค้ด IoT App คาบ 8 ของตัวเองใน BENTO IDE (ฝั่ง Eva Kit และฝั่ง reTerminal) และใบงาน <code>design-thinking/dt-4-prototype_th.md</code> (ภาพเป็นไฟล์ตัวอย่างของคาบนี้ ใช้ชี้ว่าหาบรรทัดแบบไหน)

**1.** ใน <b>BENTO IDE</b> หาบรรทัด <code>publish(</code> จดหัวข้อลงตารางข้อ 2 ของใบงาน dt-4

<img src="../../slides/img/steps/s11/s11-r5-st-top-01.webp" alt="เลข 1 บรรทัด publish" width="720">

*เลข 1: บรรทัด publish*

**2.** ใน <b>BENTO IDE</b> หาบรรทัด <code>subscribe(</code> จดหัวข้อ แล้วติ๊กกติกา 7 ข้อทีละแถว

<img src="../../slides/img/steps/s11/s11-r5-st-top-02.webp" alt="เลข 2 บรรทัด subscribe" width="720">

*เลข 2: บรรทัด subscribe*

**3.** ใน <b>BENTO IDE</b> ชื่อที่ไม่ผ่าน แก้ตามหน้า "สัญญาหัวข้อของ v0" (ทวน: <code>aiot-s10-01-topic-design</code> <code>aiot-s10-02-payload-shape</code>)

<img src="../../slides/img/steps/s11/s11-r5-p-top-03.webp" alt="เลข 3 บรรทัดที่สร้างชื่อหัวข้อ" width="720">

*เลข 3: บรรทัดที่สร้างชื่อหัวข้อ*

**4.** ใน <b>BENTO IDE</b> หา <code>client_id=</code> กับ <code>PLC_PORT</code> จดค่า และนับตัวอักษรของ client id

<img src="../../slides/img/steps/s11/s11-r5-st-top-04.webp" alt="เลข 4 บรรทัด client_id" width="720">

*เลข 4: บรรทัด client_id*

<img src="../../slides/img/steps/s11/s11-r8-live-4-esi.webp" alt="แผงข้อความ MQTT จุด A ช่องที่มา จุด B แถวบอร์ด จุด C แถว Scene" width="720">

*ภาพจากกิจกรรม 1: คอลัมน์ หัวข้อ คือชื่อที่ต้องอยู่ในตาราง*

> <b>ควรเห็น</b> ตาราง topic ครบทุกหัวข้อที่โค้ดใช้ ทุกแถวติ๊กผ่าน 7 กติกา <b>ผ่านเมื่อ</b> โค้ชสุ่มชี้ 2 แถวแล้วบอกได้ว่าใครส่ง ใครรับ

> <b>ถ้าไม่เห็นแบบนี้:</b> topic ที่ต่อสตริงหลายชั้น ให้ <code>print()</code> ออกมาดู <code>PREFIX[:-1]</code> คือคำนำหน้าที่ตัด <code>/</code> ท้ายออก ผล AI อยู่ที่ <code>device/</code> ซึ่ง Scene ฟังที่นั่นที่เดียว

#### (2/4) ส่งค่าจาก Eva Kit ก่อนต่อ Scene

<b>ทาย</b> หมุนลูกบิดเกิน 85 แล้วแตะรับทราบ สถานะบนจอจะเขียนว่าอะไร

**1.** ใน <b>เบราว์เซอร์</b> เปิดลิงก์ <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/examples/s11_eva_field_node.py" target="_blank" style="text-decoration:underline"><code>s11_eva_field_node.py</code></a> (GitHub ของคอร์ส คาบ 11 โฟลเดอร์ <b>examples</b>) กดไอคอน <b>Copy raw file</b>

<img src="../../slides/img/steps/s11/s11-r5-st-fld-01.webp" alt="เลข 1 ปุ่มคัดลอกไฟล์" width="720">

*เลข 1: ปุ่มคัดลอกไฟล์*

**2.** ใน <b>BENTO IDE</b> กดแท็บ <b>Python</b>

<img src="../../slides/img/steps/s11/s11-r5-st-fld-02.webp" alt="เลข 2 แท็บ Python" width="720">

*เลข 2: แท็บ Python*

**3.** ใน <b>BENTO IDE</b> คลิกในโค้ด แป้น <b>Ctrl+A</b> (Mac <b>⌘A</b>)

<img src="../../slides/img/steps/s11/s11-r5-st-fld-03.webp" alt="เลข 3 คลิกในโค้ด" width="720">

*เลข 3: คลิกในโค้ด*

**4.** ใน <b>BENTO IDE</b> Ctrl+V (Mac ⌘V) วางไฟล์จากขั้น 1 ทับทั้งหมด (เช็ก: บรรทัด 1 ขึ้นต้น <code>SCENE_IP =</code>)

<img src="../../slides/img/steps/s11/s11-r5-p-fld-04.webp" alt="เลข 4 หัวไฟล์หลังวาง" width="720">

*เลข 4: หัวไฟล์หลังวาง*

**5.** ใน <b>BENTO IDE</b> ส่วน 1 แก้ <code>DEVICE = "eva-&lt;เลขโต๊ะ&gt;"</code> <code>VALUE_KEY</code> ตามสายในหน้า <b>สายของฉัน</b> <code>VALUE_TH</code> <code>UNIT</code> เป็นคำของหน้างาน (เกณฑ์ 70 และ 85 ใช้ค่าเดิมได้)

<img src="../../slides/img/steps/s11/s11-r5-p-fld-05.webp" alt="เลข 5 บรรทัด DEVICE" width="720">

*เลข 5: บรรทัด DEVICE*

> **เช็กก่อนต่อบอร์ด:** ที่จอบอร์ด หน้า Home › การ์ด **BENTO Playground** ถ้ายังมีโปรแกรมเก่ารันอยู่ ให้ลบก่อน
> - กดปุ่มถังขยะที่แถวบนของหน้า (ถ้าขึ้น **Tap again** ให้กดซ้ำ)
> - ถ้าโปรแกรมเต็มจอ ให้แตะมุมซ้ายบนของจอ › **Delete** › **Tap again**
>
> บอร์ดจะเริ่มใหม่เอง ถ้าข้ามขั้นนี้ TERMINAL จะขึ้น `[MQTT] Connecting to …` เองทั้งที่ยังไม่ได้รันอะไร

**6.** ใน <b>BENTO IDE</b> (เสียบ USB บอร์ด Eva Kit แล้ว) กด <b>Connect</b>

<img src="../../slides/img/steps/s11/s11-r5-st-fld-06.webp" alt="เลข 6 ปุ่ม Connect" width="720">

*เลข 6: ปุ่ม Connect*

**7.** ใน <b>Chrome</b> กล่องเลือกพอร์ต เลือก <b>KitProg3</b>

<img src="../../slides/img/steps/s11/s11-r5-st-fld-07.webp" alt="เลข 7 พอร์ต KitProg3" width="720">

*เลข 7: พอร์ต KitProg3*

**8.** ใน <b>Chrome</b> กล่องเดิม กด <b>Connect</b>

<img src="../../slides/img/steps/s11/s11-r5-st-fld-08.webp" alt="เลข 8 ปุ่ม Connect ในกล่อง" width="720">

*เลข 8: ปุ่ม Connect ในกล่อง*

**9.** ใน <b>BENTO IDE</b> กด <b>Program to Device</b> ยังไม่ต้องวาง 5 บรรทัด (บอร์ดมีปัญหา: <b>Run on Emulator</b>)

<img src="../../slides/img/steps/s11/s11-r8-fld-09.webp" alt="เลข 9 ปุ่ม Program to Device (บรรทัด 1 ยังเป็น SCENE_IP =)" width="720">

*เลข 9: ปุ่ม Program to Device (บรรทัด 1 ยังเป็น SCENE_IP =)*

**10.** ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b>

<img src="../../slides/img/steps/s11/s11-r5-p-fld-10.webp" alt="เลข 10 ปุ่ม Replace" width="720">

*เลข 10: ปุ่ม Replace*

**11.** ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b>

<img src="../../slides/img/steps/s11/s11-r5-p-fld-11.webp" alt="เลข 11 ปุ่ม OK" width="720">

*เลข 11: ปุ่ม OK*

**12.** ที่บอร์ด <b>Eva Kit</b> หมุนลูกบิด POTEN ให้เกิน 70

<img src="../../slides/img/steps/s11/s11-r5-p-fld-12.webp" alt="เลข 12 ลูกบิดเกิน 70 (ภาพจาก Emulator)" width="720">

*เลข 12: ลูกบิดเกิน 70 (ภาพจาก Emulator)*

**13.** ที่บอร์ด <b>Eva Kit</b> หมุนต่อให้เกิน 85

**14.** ที่จอ <b>Eva Kit</b> แตะ <b>รับทราบเตือน</b>

<img src="../../slides/img/steps/s11/s11-r5-p-fld-13.webp" alt="เลข 13 เลข 14 ลูกบิดเกิน 85 และปุ่มรับทราบเตือน (ภาพจาก Emulator)" width="720">

*เลข 13 เลข 14: ลูกบิดเกิน 85 และปุ่มรับทราบเตือน (ภาพจาก Emulator)*

<img src="../../slides/img/steps/s11/s11-r5-field-sim75.webp" alt="จออุปกรณ์หน้างาน eva-07 ค่า 75 เฝ้าระวัง ป้าย SIM มีจุด A B C" width="720">

<img src="../../slides/img/steps/s11/s11-r4-field-sim93.webp" alt="จอเดียวกันค่า 93 อันตราย" width="720">

A `DEVICE = "eva-07"` → หัวจอ "อุปกรณ์หน้างาน eva-07" และชื่อในหัวข้อ<br>
B `VALUE_TH` `UNIT` → ชื่อการ์ด "ค่าที่วัด (%)"<br>
C `WARN_AT = 70` `ALARM_AT = 85` → บรรทัดเกณฑ์ และสถานะ เฝ้าระวัง / อันตราย

> <b>ควรเห็น</b> ป้ายมุมขวาบนเป็น <b>SIM</b> (ไม่ต่อ Scene) สถานะ <b>ปกติ</b> → <b>เฝ้าระวัง</b> → <b>อันตราย</b> หลังแตะรับทราบขึ้น "อันตราย (รับทราบแล้ว)" <b>ผ่านเมื่อ</b> บอกได้ว่า telemetry ของเราคือ `<PREFIX>dev/<ชื่อ>/telemetry`

> <b>ถ้าไม่เห็นแบบนี้:</b> ไม่มีลูกบิด แปลว่าเลือกบอร์ดผิด ต้องเป็น <b>PSoC Edge Eval Kit</b> (reTerminal ไม่มีลูกบิด)

#### (3/4) จับคู่ Eva Kit กับ Scene

<b>บอกก่อน</b> บทบาท <b>เซนเซอร์</b> ส่งใต้ `<PREFIX>dev/<ชื่อ>/` เห็นค่าในแผงข้อความ MQTT เท่านั้น <b>ชิ้นในผังไม่ขยับ</b> (อยากให้ชิ้นขยับ ใช้หน้า "กิจกรรม 1 บอร์ดจริง")
<b>ก่อนเริ่ม</b> Eva Kit ต่อ Wi-Fi วงเดียวกับโน้ตบุ๊ก (การ์ด <b>Wi-Fi Setting</b>) ยัง <b>Connect</b> อยู่จากหน้า (2/4) ขั้น 6–8 Scene ขึ้น <b>แชร์แล้ว</b> บอร์ดมีปัญหา: ใช้ผลจากหน้า (2/4)

**1.** ใน <b>Scene</b> ใต้แถบบน กดป้าย <b>แชร์แล้ว</b>

<img src="../../slides/img/steps/s11/s11-r5-st-pair-01.webp" alt="เลข 1 ป้าย แชร์แล้ว" width="720">

*เลข 1: ป้าย แชร์แล้ว*

**2.** ใน <b>Scene</b> กด <b>จับคู่บอร์ด</b>

<img src="../../slides/img/steps/s11/s11-r5-st-pair-02.webp" alt="เลข 2 ปุ่ม จับคู่บอร์ด" width="720">

*เลข 2: ปุ่ม จับคู่บอร์ด*

**3.** ใน <b>Scene</b> ช่อง <b>ชื่อบอร์ด</b> พิมพ์ `eva-<เลขโต๊ะ>`

**4.** ใน <b>Scene</b> ช่อง <b>บทบาท</b> เลือก <b>เซนเซอร์ (ส่งค่าอย่างเดียว)</b>

**5.** ใน <b>Scene</b> กด <b>สร้างรหัส</b>

<img src="../../slides/img/steps/s11/s11-r5-st-pair-03.webp" alt="เลข 3 เลข 4 เลข 5 ชื่อบอร์ด บทบาทเซนเซอร์ ปุ่มสร้างรหัส" width="720">

*เลข 3 เลข 4 เลข 5: ชื่อ บทบาท สร้างรหัส (ในภาพชื่อ dk-01 ของเราพิมพ์ eva-เลขโต๊ะ)*

**6.** ใน <b>BENTO IDE</b> ช่องล่างของ <b>TERMINAL</b> พิมพ์ <code>import mqtt</code> แล้ว Enter (ไม่เห็น `>>>` ให้ <b>Stop</b> ก่อน)

<img src="../../slides/img/steps/s11/s11-r5-st-pair-06.webp" alt="เลข 6 พิมพ์ import mqtt" width="720">

*เลข 6: พิมพ์ import mqtt*

**7.** ใน <b>Scene</b> แผ่นรหัส กดปุ่ม <b>คัดลอกบรรทัด</b> (ได้ 2 บรรทัด) แล้วใน <b>BENTO IDE</b> วาง กด Home (Mac: ⌘+←) ถ้าเห็น <code>import mqtt mqtt.pair</code> ติดกัน พิมพ์ <code>;</code> หลัง <code>import mqtt</code> แล้ว Enter

<img src="../../slides/img/steps/s11/s11-r5-st-pair-07.webp" alt="เลข 7 บรรทัด mqtt.pair ปิดทึบ (ในภาพพิมพ์สองค่า)" width="720">

*เลข 7: บรรทัด mqtt.pair (ในภาพพิมพ์สองค่า ของเราวางจาก Scene ตามขั้น 7)*

**8.** ใน <b>Scene</b> เมื่อ Scene ถาม กด <b>รับบอร์ดนี้</b>

<img src="../../slides/img/steps/s11/s11-r5-st-pair-08.webp" alt="เลข 8 ปุ่ม รับบอร์ดนี้ (ภาพจากรอบผู้ควบคุม การ์ดของคุณขึ้นเซนเซอร์)" width="720">

*เลข 8: ปุ่ม รับบอร์ดนี้ (ในภาพเป็นรอบผู้ควบคุม ชื่อ bento-eva-board ของเราขึ้น eva-เลขโต๊ะ บทบาทเซนเซอร์)*

<img src="../../slides/img/steps/s11/s11-p-rb-pair-result.webp" alt="TERMINAL ขึ้น PAIR paired as ที่อยู่ปิดทึบ" width="720">

*ภาพเลข 3–5 ชื่อในภาพ dk-01 ภาพเลข 7 พิมพ์สองค่า ภาพเลข 8 มาจากรอบจับคู่ผู้ควบคุม ชื่อ bento-eva-board ของคุณใช้ชื่อ eva-เลขโต๊ะ วางจาก Scene บทบาทเซนเซอร์*

> <b>ควรเห็น</b> TERMINAL ขึ้นบรรทัด <code>[PAIR] paired as</code> ตามด้วยชื่อบอร์ด ชื่อ Eva Kit ขึ้นในรายการบอร์ด

> <b>ถ้าไม่เห็นแบบนี้:</b> ① <code>pair: wrong or expired code</code> กด <b>สร้างรหัสใหม่</b> ใน Scene แล้วพิมพ์ใหม่ ② <code>pair: cannot reach the Scene</code> ตรวจ IP และ Wi-Fi วงเดียวกัน รหัสหมดอายุใน 10 นาที ③ <code>AttributeError</code> คำว่า pair แปลว่าเฟิร์มแวร์ยังเก่า

#### (4/4) ส่งค่าของ Eva Kit เข้า Scene

**1.** ใน <b>Scene</b> แผง <b>ต่อบอร์ด</b> กด <b>▸ วิธีต่อบอร์ดใหม่</b> (ถ้าพับอยู่)

<img src="../../slides/img/steps/s11/s11-r8-send-01.webp" alt="เลข 1 หัวข้อ วิธีต่อบอร์ดใหม่" width="720">

*เลข 1: หัวข้อ วิธีต่อบอร์ดใหม่*

**2.** ใน <b>Scene</b> กดไอคอน <b>คัดลอก</b> ของกล่อง 5 บรรทัด

<img src="../../slides/img/steps/s11/s11-r8-send-02.webp" alt="เลข 2 ไอคอนคัดลอก ระบบบ้านพักผู้สูงอายุ (elder/) IP ปิดทึบ" width="720">

*เลข 2: ไอคอนคัดลอก ระบบบ้านพักผู้สูงอายุ (elder/) IP ปิดทึบ*

**3.** ใน <b>BENTO IDE</b> (ไฟล์จากกิจกรรม 2 (2/4)) ลากเลือกบรรทัด 1–6 <code>SCENE_IP = ""</code> ถึง <code>PREFIX = "…"</code>

<img src="../../slides/img/steps/s11/s11-r8-send-03.webp" alt="เลข 3 บรรทัด 1–6 ที่เลือก ไฟล์ s11_eva_field_node.py" width="720">

*เลข 3: บรรทัด 1–6 ที่เลือก ไฟล์ s11_eva_field_node.py*

**4.** ใน <b>BENTO IDE</b> Ctrl+V (Mac ⌘V) วาง 5 บรรทัดจากขั้น 2 ทับ เช็ก: บรรทัด 1 ขึ้นต้น <code>BROKER =</code> และมี <code>PREFIX</code> บรรทัดเดียว

<img src="../../slides/img/steps/s11/s11-r8-send-04.webp" alt="เลข 4 5 บรรทัดที่วางแล้ว PREFIX elder/ IP ปิดทึบ" width="720">

*เลข 4: 5 บรรทัดที่วางแล้ว PREFIX elder/ IP ปิดทึบ*

**5.** ใน <b>BENTO IDE</b> กด <b>Program to Device</b> รอจอ Eva Kit เปลี่ยนจาก <b>SIM</b> เป็น <b>LIVE</b>

<img src="../../slides/img/steps/s11/s11-r8-send-05.webp" alt="เลข 5 ปุ่ม Program to Device (PREFIX elder/ IP ปิดทึบ)" width="720">

*เลข 5: ปุ่ม Program to Device (PREFIX elder/ IP ปิดทึบ)*

**6.** ใน <b>BENTO IDE</b> ถ้าถาม <b>Replace … on the board?</b> กด <b>Replace</b>

<img src="../../slides/img/steps/s11/s11-r5-p-send-06.webp" alt="เลข 6 ปุ่ม Replace" width="720">

*เลข 6: ปุ่ม Replace*

**7.** ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b>

<img src="../../slides/img/steps/s11/s11-r5-p-send-07.webp" alt="เลข 7 ปุ่ม OK" width="720">

*เลข 7: ปุ่ม OK*

**8.** ใน <b>Scene</b> แถบบน กด <b>แผงช่าง</b> (ถ้าแผงข้อความ MQTT ยังไม่ขึ้น)

<img src="../../slides/img/steps/s11/s11-r5-p-send-08.webp" alt="เลข 8 ปุ่ม แผงช่าง" width="720">

*เลข 8: ปุ่ม แผงช่าง*

**9.** ใน <b>Scene</b> แผง <b>ข้อความ MQTT</b> กดตัวกรอง <b>บอร์ด</b>

<img src="../../slides/img/steps/s11/s11-r5-p-send-09.webp" alt="เลข 9 ตัวกรอง บอร์ด" width="720">

*เลข 9: ตัวกรอง บอร์ด*

**10.** ใน <b>Scene</b> หาแถว <code>…/telemetry</code> แล้วหมุนลูกบิดบน Eva Kit ดู <code>lvl</code> เปลี่ยน

<img src="../../slides/img/steps/s11/s11-r5-p-send-10.webp" alt="เลข 10 แถวข้อความ (ภาพจากระบบถังน้ำ หัวข้อของคุณต่างกัน)" width="720">

*เลข 10: แถวข้อความ (ภาพจากระบบถังน้ำ หัวข้อของคุณต่างกัน)*

**11.** ใน <b>BENTO IDE</b> กด <b>Download .py</b> (ไอคอนไฟล์ลูกศรลง) เก็บไฟล์ Eva Kit ไว้ตรวจในกิจกรรม 4 (ได้ <code>main.py</code> ในโฟลเดอร์ Downloads)

<img src="../../slides/img/steps/s11/s11-r8-send-11.webp" alt="เลข 11 ปุ่ม Download .py ไฟล์ Eva Kit (elder/)" width="720">

*เลข 11: ปุ่ม Download .py ไฟล์ Eva Kit (elder/)*

<img src="../../slides/img/steps/s11/s11-r4-field-live.webp" alt="จออุปกรณ์หน้างาน eva-07 ป้าย LIVE" width="720">

<img src="../../slides/img/steps/s11/s11-r5-p-send-10.webp" alt="แผงข้อความมีแถวจากบอร์ด" width="720">

*บน: จอบอร์ดเมื่อต่อแล้ว (ภาพรอบโบรกเกอร์ห้องเรียน) ล่าง: แถวจากบอร์ด (ภาพจากระบบถังน้ำ) หัวข้อของคุณต่างกัน*

> <b>ควรเห็น</b> telemetry มาจาก<b>บอร์ด</b>ทุกราว 5 วินาที และทันทีเมื่อระดับเปลี่ยน ป้ายบนจอบอร์ดเป็น <b>LIVE</b> ชิ้นในผังไม่ขยับ (บทบาทเซนเซอร์)

> <b>ถ้าไม่เห็นแบบนี้:</b> ① ค้าง SIM แปลว่ายังไม่ได้วาง 5 บรรทัด (หรือไม่ได้เลือกบรรทัด 1–6) หรือ Wi-Fi คนละวง ② หลุดตอนส่งแถวแรก แปลว่าหัวข้ออยู่นอก `dev/<ชื่อที่จับคู่>/`


- **ควรเห็น:** ตาราง topic ในใบงาน dt-4 ข้อ 2 ครบทุกหัวข้อที่โค้ดใช้และติ๊กผ่านครบ 7 กติกา ก่อนต่อ Scene ป้ายมุมขวาบนเป็น **SIM** เลขใหญ่ตามลูกบิด ข้าม 70 สถานะขึ้น เฝ้าระวัง ข้าม 85 ขึ้น อันตราย แตะ **รับทราบเตือน** แล้วขึ้น "อันตราย (รับทราบแล้ว)" เมื่อทำกับบอร์ด แถว telemetry มาจาก **บอร์ด** ทุกราว 5 วินาที และมาทันทีเมื่อระดับเปลี่ยน ป้ายบนจอบอร์ดเป็น **LIVE**
- **ผ่านเมื่อ:** โค้ชสุ่มชี้ 2 แถวในตาราง topic แล้วผู้เรียนบอกได้ว่าใครส่ง ใครรับ สถานะเปลี่ยนครบ 3 ระดับตามลูกบิด และบอกได้ว่าหัวข้อ telemetry ของบอร์ดเราคือ `<PREFIX>dev/<ชื่อที่จับคู่>/telemetry` (อ่านจากบรรทัดบนจอ)
- **ติดขัด:** topic ที่สร้างจากการต่อสตริงหลายชั้น ให้พิมพ์ออกมาดูด้วย `print()` บนบอร์ดจริงค้าง SIM แปลว่ายังไม่ได้วาง 5 บรรทัด หรือวางโดยไม่เลือกบรรทัด 1–6 บรรทัดเดิม `BROKER = SCENE_IP` จึงทับค่าใหม่ (แก้: วาง 5 บรรทัดจาก (4/4) ขั้น 2 ทับตั้งแต่บรรทัด `BROKER =` ถึง `PREFIX =` ที่เหลือซ้ำให้เหลือชุดเดียว เช็กว่าบรรทัด 1 ขึ้นต้น `BROKER =` และมี `PREFIX` บรรทัดเดียว) หรือ Eva Kit ยังไม่อยู่ Wi-Fi วงเดียวกัน บอร์ดถูกปฏิเสธทั้งที่เคยต่อได้ แปลว่ายังจับคู่ไว้กับระบบเดิม จับคู่ใหม่ขณะเปิดโปรเจกต์ของทีม

### กิจกรรม 3 ดูค่าของ Eva Kit บนจอ reTerminal และสั่งรับทราบ 1 คำสั่ง
- **เป้า:** จอหน้างานแสดงค่าจากอุปกรณ์หน้างาน และคนหน้างานกด F1 รับทราบเตือนของอุปกรณ์ได้
#### (1/4) เปิดหน้าแอปส่งต่อ แล้วตรวจการจับคู่ reTerminal

<b>ก่อนเริ่ม</b> ทำบนโน้ตบุ๊กเครื่องที่รัน Scene มี Python 3 Scene ขึ้น <b>แชร์แล้ว</b> เปิดเทอร์มินัลที่โฟลเดอร์: Windows พิมพ์ <code>cmd</code> ในช่องที่อยู่ของโฟลเดอร์, บน Mac ใช้เมนูคลิกขวาของโฟลเดอร์ <b>New Terminal at Folder</b> ยังไม่มีไฟล์ของคอร์ส: ทำ 3 ขั้นต่อไปนี้ก่อน (ภาพขั้น 1 ของกิจกรรมคือโฟลเดอร์เดียวกันบน GitHub)

1. ใน **Chrome** เปิด [GitHub ของคอร์ส](https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration)

   <img src="../../slides/img/steps/s11/s11-st-zip-1.webp" alt="เลข 1 ชื่อคลังของคอร์ส" width="640">

   เห็น: หน้า embedded-systems-integration

2. ใน **Chrome** กดปุ่ม **Code**

   เห็น: เมนูเปิด

3. ใน **Chrome** ในเมนูที่เปิด กด **Download ZIP**

   <img src="../../slides/img/steps/s11/s11-st-zip-23.webp" alt="เลข 2 ปุ่ม Code เลข 3 เมนู Download ZIP" width="404">

   เห็น: ได้ไฟล์ ZIP ในโฟลเดอร์ดาวน์โหลด

ดาวน์โหลดเสร็จ แตกไฟล์ ZIP แล้วเปิดเทอร์มินัลในโฟลเดอร์นั้น

**เริ่มกิจกรรม**

**1.** ใน <b>File Explorer</b> (Mac: <b>Finder</b>) คัดลอก <code>sessions/s12-mobile-app/app-template/</code> เป็น <code>my-app</code>

<img src="../../slides/img/steps/s11/s11-r5-st-relay-01.webp" alt="เลข 1 โฟลเดอร์ app-template" width="720">

*เลข 1: โฟลเดอร์ app-template*

**2.** ใน <b>Scene</b> แผง <b>ต่อบอร์ด</b> จดบรรทัด <b>WebSocket:</b> ใต้กล่อง 5 บรรทัด

<img src="../../slides/img/steps/s11/s11-r5-st-relay-02.webp" alt="เลข 2 บรรทัด WebSocket" width="720">

*เลข 2: บรรทัด WebSocket*

**3.** ใน <b>แอป VS Code</b> (หรือโปรแกรมแก้ข้อความอื่น) เปิด <code>my-app/app.js</code> แก้ <code>url</code> ของบรรทัด <code>scene:</code> ตามขั้น 2 แล้วบันทึก

<img src="../../slides/img/steps/s11/s11-r5-st-relay-03.webp" alt="เลข 3 ไฟล์ app.js" width="720">

*เลข 3: ไฟล์ app.js*

**4.** ใน <b>เทอร์มินัล</b> ที่โฟลเดอร์ <code>my-app</code> พิมพ์ <code>py -m http.server 8000</code> (Mac: <code>python3 -m http.server 8000</code>)

<img src="../../slides/img/steps/s11/s11-r6-term-04.webp" alt="เลข 4 คำสั่ง python3 -m http.server 8000 ในเทอร์มินัล" width="720">

*เลข 4: คำสั่งในเทอร์มินัล*

**5.** ใน <b>Chrome</b> เปิด `http://localhost:8000/?mode=scene&prefix=<คำนำหน้า>&device=eva-07&ret=ret-07` ค้างไว้จนจบงานรวม

<img src="../../slides/img/steps/s11/s11-r6-chrome-addr-05.webp" alt="เลข 5 ช่องที่อยู่ของ Chrome" width="720">

*เลข 5: ช่องที่อยู่ (คำนำหน้าในภาพเป็นตัวอย่าง)*

**6.** ใน <b>Scene</b> (โค้ชสาธิต) จับคู่ reTerminal ทางโปรแกรม 2 บรรทัด (กิจกรรม 1 บอร์ดจริง) บทบาท <b>ผู้ควบคุม</b> ติ๊ก `<PREFIX>gateway/status` และหัวข้อคำสั่งของสาย

<img src="../../slides/img/steps/s11/s11-r5-st-relay-06.webp" alt="เลข 6 บทบาท ผู้ควบคุม (ในภาพติ๊กหัวข้ออื่น ให้ติ๊กตามขั้น 6)" width="720">

*เลข 6: บทบาท ผู้ควบคุม (ในภาพติ๊กหัวข้ออื่น ให้ติ๊กตามขั้น 6)*

<img src="../../slides/img/steps/s11/s11-r6-app-header.webp" alt="ป้ายหัวแอป จุด A ส่งต่อให้ reTerminal เปิด" width="720">

*ภาพหัวแอปบนโน้ตบุ๊ก A คือป้าย ส่งต่อให้ reTerminal (ภาพจับคู่ขั้น 6 ติ๊กหัวข้ออื่น ให้ติ๊กตามข้อความ)*

> <b>ควรเห็น</b> ป้ายบนหัวแอปเขียน <b>ส่งต่อให้ reTerminal: เปิด</b> (โค้ชสาธิต) ชื่อ reTerminal และ Eva Kit อยู่ในรายการบอร์ดพร้อมกัน

> <b>ถ้าไม่เห็นแบบนี้:</b> ป้ายเขียน <b>ปิด</b> ตรวจว่า <code>http.server</code> ยังรันอยู่ และ <code>url</code> ตรงกับบรรทัด <b>WebSocket:</b> ติ๊กหัวข้อไม่ครบ reTerminal จะถูกตัดตอนกดสั่ง ให้จับคู่ใหม่

#### (2/4) ลงจอฐานบน reTerminal ก่อนต่อ Eva

ถ้าจับคู่ IDE กับ reTerminal แล้ว (คาบ 6) ข้ามขั้น 8–12 ถ้าขั้น 6 ขึ้นกล่อง <b>แทนที่โค้ดในตัวแก้ไข?</b> กดปุ่มม่วง

**1.** ใน <b>BENTO IDE</b> หน้า <b>Welcome</b> กดการ์ด <b>BENTO RPi (reTerminal)</b>

<img src="../../slides/img/steps/s11/s11-r5-base-01.webp" alt="เลข 1 การ์ด BENTO RPi" width="720">

*เลข 1: การ์ด BENTO RPi*

**2.** ใน <b>BENTO IDE</b> กด <b>✕</b> ปิดหน้าต่าง

<img src="../../slides/img/steps/s11/s11-r5-base-02.webp" alt="เลข 2 ปุ่มปิดหน้าต่าง" width="720">

*เลข 2: ปุ่มปิดหน้าต่าง*

**3.** ใน <b>BENTO IDE</b> กด <b>Examples</b>

<img src="../../slides/img/steps/s11/s11-r5-base-03.webp" alt="เลข 3 ปุ่ม Examples" width="720">

*เลข 3: ปุ่ม Examples*

**4.** ใน <b>BENTO IDE</b> ช่องค้น พิมพ์ <a href="https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic" target="_blank"><code>hmi-elder-care-scene-basic</code></a>

<img src="../../slides/img/steps/s11/s11-r5-base-04.webp" alt="เลข 4 ช่องค้นตัวอย่าง" width="720">

*เลข 4: ช่องค้นตัวอย่าง*

**5.** ใน <b>BENTO IDE</b> กดการ์ดตัวอย่าง

<img src="../../slides/img/steps/s11/s11-r5-base-05.webp" alt="เลข 5 การ์ดตัวอย่าง" width="720">

*เลข 5: การ์ดตัวอย่าง*

**6.** ใน <b>BENTO IDE</b> กด <b>Open in Python</b>

<img src="../../slides/img/steps/s11/s11-r5-base-06.webp" alt="เลข 6 ปุ่ม Open in Python" width="720">

*เลข 6: ปุ่ม Open in Python*

**7.** ใน <b>BENTO IDE</b> กด <b>Program to Device</b>

<img src="../../slides/img/steps/s11/s11-r5-base-07.webp" alt="เลข 7 ปุ่ม Program to Device" width="720">

*เลข 7: ปุ่ม Program to Device*

**8.** ที่จอ <b>reTerminal</b> เปิด <b>Settings</b> › <b>BENTO IDE</b>

<img src="../../slides/img/steps/s11/s11-r5-base-08.webp" alt="เลข 8 เมนู BENTO IDE บน reTerminal" width="720">

*เลข 8: เมนู BENTO IDE บน reTerminal*

**9.** ที่จอ <b>reTerminal</b> พิมพ์ PIN จากการ์ดใน IDE ลงช่อง <b>PIN from BENTO IDE</b>

<img src="../../slides/img/steps/s11/s11-r6-base-pin-card.webp" alt="จุด A การ์ด PIN ใน IDE (ปิดทึบ)" width="720">

*A: การ์ด PIN ใน IDE (ปิดทึบ)*

<img src="../../slides/img/steps/s11/s11-r5-base-09b.webp" alt="เลข 9 ช่อง PIN บน reTerminal" width="720">

*เลข 9: ช่อง PIN บน reTerminal*

**10.** ที่จอ <b>reTerminal</b> ช่อง <b>Enter your BENTO PIN</b> พิมพ์ BENTO PIN ของเครื่อง (โค้ชบอก)

<img src="../../slides/img/steps/s11/s11-r5-base-10.webp" alt="เลข 10 ช่อง BENTO PIN" width="720">

*เลข 10: ช่อง BENTO PIN*

**11.** ที่จอ <b>reTerminal</b> แตะ <b>OK</b>

<img src="../../slides/img/steps/s11/s11-r5-base-11.webp" alt="เลข 11 ปุ่ม OK" width="720">

*เลข 11: ปุ่ม OK*

**12.** ใน <b>BENTO IDE</b> การ์ด <b>Is this your board?</b> กด <b>Yes</b>

<img src="../../slides/img/steps/s11/s11-r5-base-12.webp" alt="เลข 12 ปุ่ม Yes" width="720">

*เลข 12: ปุ่ม Yes*

**13.** ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b>

<img src="../../slides/img/steps/s11/s11-r5-base-13.webp" alt="เลข 13 ปุ่ม OK" width="720">

*เลข 13: ปุ่ม OK*

<img src="../../slides/img/course/rt_board_hmi-elder-care-scene-basic.webp" alt="จอ reTerminal ตัวอย่างบ้านพักผู้สูงอายุ มีปุ่มรับทราบเตือน ป้าย SIM" width="720">

*จอ reTerminal ตัวอย่างบ้านพักผู้สูงอายุ มีปุ่มรับทราบเตือน ป้าย SIM จับคู่ BENTO IDE ใน Scene*

> <b>ควรเห็น</b> TERMINAL ไม่มี <code>Traceback</code> จอ reTerminal ขึ้นตามภาพ ป้ายมุมล่างซ้าย <b>SIM  จับคู่ BENTO IDE ใน Scene</b>

> <b>ถ้าไม่เห็นแบบนี้:</b> บอร์ดมีปัญหา: กด <b>Run on Emulator</b> แล้วทำต่อหน้าถัดไปได้

#### (3/4) วางโค้ดรับค่า Eva Kit เหนือ while True

**1.** ใน <b>เบราว์เซอร์</b> เปิดลิงก์ <a href="https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/examples/s11_reterminal_eva_link.py" target="_blank" style="text-decoration:underline"><code>s11_reterminal_eva_link.py</code></a> (GitHub ของคอร์ส คาบ 11 โฟลเดอร์ <b>examples</b>) กดไอคอน <b>Copy raw file</b>

<img src="../../slides/img/steps/s11/s11-r5-st-link-01.webp" alt="เลข 1 ปุ่มคัดลอกไฟล์บน GitHub" width="720">

*เลข 1: ปุ่มคัดลอกไฟล์บน GitHub*

**2.** ใน <b>BENTO IDE</b> คลิกต้นบรรทัด <code>while True:</code> ของลูปหลัก (ใกล้ท้ายไฟล์ นอกส่วนของ HMI Studio)

**3.** ใน <b>BENTO IDE</b> แป้น <b>Enter</b> ให้มีบรรทัดว่างด้านบน แล้ววางเคอร์เซอร์ที่บรรทัดว่างนั้น

<img src="../../slides/img/steps/s11/s11-r5-st-link-02.webp" alt="เลข 2 เลข 3 บรรทัด while True" width="720">

*เลข 2 เลข 3: บรรทัด while True*

**4.** ใน <b>BENTO IDE</b> Ctrl+V (Mac ⌘V) วางทั้งไฟล์จากขั้น 1 ในบรรทัดว่าง (แทรก ไม่ทับบรรทัดเดิม) เช็ก: หัวไฟล์ link อยู่เหนือ <code>while True:</code>

<img src="../../slides/img/steps/s11/s11-r5-st-link-04.webp" alt="เลข 4 หัวไฟล์ link ที่วางแล้ว" width="720">

*เลข 4: หัวไฟล์ link ที่วางแล้ว (ในภาพเริ่มที่บรรทัด 1266)*

**5.** ใน <b>BENTO IDE</b> แก้ <code>ret-07</code> สามบรรทัด (บรรทัด 14–16 ของไฟล์ link หลังวางคือ 1279–1281) เป็นชื่อ reTerminal ของเรา

<img src="../../slides/img/steps/s11/s11-r5-st-link-05.webp" alt="เลข 5 สามบรรทัด T_EVA" width="720">

*เลข 5: สามบรรทัด T_EVA (บรรทัด 1279–1281)*

**6.** ใน <b>BENTO IDE</b> ถ้าเปลี่ยน <code>VALUE_KEY</code> แก้ <code>d.get("level")</code> (บรรทัด 41 ของไฟล์ link) ให้ตรง

<img src="../../slides/img/steps/s11/s11-r5-st-link-06.webp" alt="เลข 6 บรรทัด d.get level" width="720">

*เลข 6: บรรทัด d.get level*

<img src="../../slides/img/course/s10-f1-emu.webp" alt="IDE และ Emulator เลข 1 หัวไฟล์ link เลข 2 ป้าย Eva เลข 3 ปุ่ม F1" width="720">

① ไฟล์ link (ขึ้นต้นด้วย `T_EVA = PREFIX + "dev/ret-07/in/eva"`) อยู่เหนือ `while True:` → รับหัวข้อของ Eva<br>
② `eva_lbl = label(...)` → ป้าย Eva บนจอ (ภาพนี้ยังไม่มีลิงก์)<br>
③ `F1 = gpio.button(0)` → ปุ่ม F1 ส่งรับทราบ

> <b>ควรเห็น</b> หัวไฟล์ link อยู่เหนือ <code>while True:</code> และไม่มีบรรทัดแดงใน IDE

> <b>ถ้าไม่เห็นแบบนี้:</b> วางผิดที่ (ในช่วงที่ HMI Studio เขียน) โค้ดหายตอนเปิดโปรเจกต์ซ้ำ ให้วางใหม่เหนือ <code>while True:</code> ของลูปหลักเท่านั้น

```python
T_EVA = PREFIX + "dev/ret-07/in/eva"
T_EVA_ACK = PREFIX + "dev/ret-07/in/ack"
T_EVA_CMD = PREFIX + "dev/ret-07/out/cmd"
```

#### (4/4) ลงบอร์ด reTerminal แล้วดูโค้ชสาธิต

**1.** ใน <b>Scene</b> แผง <b>ต่อบอร์ด</b> กดไอคอน <b>คัดลอก</b> ของกล่อง 5 บรรทัด

<img src="../../slides/img/steps/s11/s11-r8-xy-01.webp" alt="เลข 1 ไอคอนคัดลอก ระบบบ้านพักผู้สูงอายุ (elder/) IP ปิดทึบ คำนำหน้าของคุณตามโปรเจกต์ทีม" width="720">

*เลข 1: ไอคอนคัดลอก ระบบบ้านพักผู้สูงอายุ (elder/) IP ปิดทึบ คำนำหน้าของคุณตามโปรเจกต์ทีม*

**2.** ใน <b>BENTO IDE</b> ลากเลือกบรรทัด 1–6 (<code>SCENE_IP = ""</code> ถึง <code>PREFIX = "…"</code>)

<img src="../../slides/img/steps/s11/s11-r5-xy-02.webp" alt="เลข 2 บรรทัด 1–6 ที่เลือก" width="720">

*เลข 2: บรรทัด 1–6 ที่เลือก*

**3.** ใน <b>BENTO IDE</b> Ctrl+V (Mac ⌘V) วาง 5 บรรทัดจากขั้น 1 ทับ เช็ก: บรรทัด 1 ขึ้นต้น <code>BROKER =</code> และมี <code>PREFIX</code> บรรทัดเดียว

<img src="../../slides/img/steps/s11/s11-r8-xy-03.webp" alt="เลข 3 5 บรรทัดที่วางแล้ว PREFIX elder/ IP ปิดทึบ" width="720">

*เลข 3: 5 บรรทัดที่วางแล้ว PREFIX elder/ IP ปิดทึบ*

**4.** ใน <b>BENTO IDE</b> แก้ <code>EVA_XY</code> ให้ป้าย Eva อยู่ที่ว่าง (เครื่องจักร <code>(640, 130)</code>, บ้านพักผู้สูงอายุ <code>(280, 14)</code>)

<img src="../../slides/img/steps/s11/s11-r5-xy-04.webp" alt="เลข 4 บรรทัด EVA_XY" width="720">

*เลข 4: บรรทัด EVA_XY*

**5.** ใน <b>BENTO IDE</b> กด <b>Program to Device</b> ลง reTerminal (บอร์ดมีปัญหา: <b>Run on Emulator</b>)

<img src="../../slides/img/steps/s11/s11-r8-xy-05.webp" alt="เลข 5 ปุ่ม Program to Device (PREFIX elder/ IP ปิดทึบ)" width="720">

*เลข 5: ปุ่ม Program to Device (PREFIX elder/ IP ปิดทึบ)*

**6.** ใน <b>BENTO IDE</b> กล่อง <b>Upload Successful</b> กด <b>OK</b>

<img src="../../slides/img/steps/s11/s11-r5-xy-06.webp" alt="เลข 6 ปุ่ม OK" width="720">

*เลข 6: ปุ่ม OK*

**7.** ที่บอร์ด <b>reTerminal</b> กดปุ่ม <b>F1</b> ป้าย Eva ขึ้น "ส่งรับทราบ Eva #…" (ยังไม่ต่อ Scene หรือใน Emulator ขึ้น "Eva: ไม่ได้ส่ง ไม่มีลิงก์")

<img src="../../slides/img/steps/s11/s11-r5-xy-07.webp" alt="เลข 7 ปุ่ม F1 (ภาพจาก Emulator)" width="720">

*เลข 7: ปุ่ม F1 (ภาพจาก Emulator)*

**8.** (โค้ชสาธิต) ที่บอร์ด <b>Eva Kit</b> หมุนลูกบิดถึงอันตราย (85 ขึ้นไป)

<img src="../../slides/img/steps/s11/s11-r5-xy-08.webp" alt="เลข 8 ลูกบิดเกิน 85 (ภาพจาก Emulator)" width="720">

*เลข 8: ลูกบิดเกิน 85 (ภาพจาก Emulator)*

**9.** (โค้ชสาธิต) ที่บอร์ด <b>reTerminal</b> กดปุ่ม <b>F1</b>

<img src="../../slides/img/steps/s11/s11-r5-xy-09.webp" alt="เลข 9 ปุ่ม F1 (ภาพจาก Emulator)" width="720">

*เลข 9: ปุ่ม F1 (ภาพจาก Emulator)*

<img src="../../slides/img/course/s10-f1-emu.webp" alt="BENTO Emulator reTerminal หัวไฟล์ link ป้าย Eva: ไม่ได้ส่ง ไม่มีลิงก์ และปุ่ม F1" width="720">

*BENTO Emulator reTerminal หัวไฟล์ link ป้าย Eva: ไม่ได้ส่ง ไม่มีลิงก์ และปุ่ม F1*

> <b>ควรเห็น</b> <b>ผ่านเมื่อ</b> กด F1 แล้วป้ายขึ้น "ส่งรับทราบ Eva #…" (ไม่มีลิงก์: ขึ้นตามภาพ จาก Emulator) และไฟล์ link ไม่มีบรรทัดแดง <b>โค้ชสาธิต:</b> ป้าย Eva เปลี่ยนตามค่า กด F1 แล้ว Eva ขึ้น "อันตราย (รับทราบแล้ว)" แผงข้อความมี <code>out/cmd</code> → <code>cmd</code> → <code>ack</code> → <code>in/ack</code> ที่ <code>id</code> ตรงกัน

> <b>ถ้าไม่เห็นแบบนี้:</b> ป้าย Eva ไม่ขยับ: หน้าแอปส่งต่อปิด หรือ topic สะกดไม่ตรง หลุดตอนแตะ: ให้ใช้ <code>…/ret-07/out/cmd</code>


- **ควรเห็น (โค้ชสาธิต):** หมุนลูกบิดแล้วป้าย Eva บน reTerminal เปลี่ยนตามค่า หมุนต่อจนถึงอันตรายที่ค่า 85 ขึ้นไป แล้วกด F1 Eva Kit ขึ้น "อันตราย (รับทราบแล้ว)" และแผงข้อความ MQTT มีแถว `…/ret-07/out/cmd`, `…/eva-07/cmd`, `…/eva-07/ack` และ `…/ret-07/in/ack` ตามลำดับ ที่ `id` ตรงกัน
- **บอร์ดมีปัญหา (Emulator และภาพสำรอง):** ทำ (3/4) และ (4/4) โดยเลือกบอร์ด **BENTO RPi (reTerminal)** แล้วใน **BENTO IDE** กด **▶ Run on Emulator** จากนั้นใน **BENTO Emulator** กด **F1** ป้าย Eva ขึ้น "Eva: ไม่ได้ส่ง ไม่มีลิงก์" (ภาพด้านบน) ตอนไม่มีหน้าแอปส่งต่อ ป้ายนี้จะกลับเป็น "Eva: ข้อมูลขาด" ตามโค้ดใน `draw()` ของไฟล์ link ส่วนจอ reTerminal ที่ขึ้นค่าจริงจาก Eva Kit ต้องใช้บอร์ดจริงกับ Scene ไม่มีภาพสำรอง

- **ผ่านเมื่อ:** กด F1 บน reTerminal ที่ต่อ Scene แล้วป้าย Eva ขึ้น "ส่งรับทราบ Eva #…" (ใน Emulator ที่ไม่มีลิงก์ ขึ้นข้อความตามภาพ) ไฟล์ link ไม่มีบรรทัดแดงใน IDE และอธิบายได้ว่าแถว `out/cmd` → `cmd` → `ack` → `in/ack` แต่ละแถวใครส่งให้ใคร
- **ติดขัด:** ป้าย Eva ไม่ขยับ ดูป้ายบนหัวแอปส่งต่อก่อนว่าเป็น **เปิด** และ `ret=` ตรงกับชื่อที่จับคู่ของ reTerminal แล้วเทียบชื่อหัวข้อตัวต่อตัวกับแถวในแผงข้อความ MQTT

### กิจกรรม 4 ตรวจซ้ำด้วยภารกิจของ Scene หลังรวมระบบ
- **เป้า:** การรวมระบบไม่ทำให้ของเดิมพัง ของที่เพิ่มเข้ามามักทำให้ลูปช้าลงโดยเราไม่รู้ตัว จึงให้กรรมการตรวจซ้ำ
#### ภารกิจตัดสินบน Emulator

<b>เป้า</b> รวมระบบแล้วภารกิจของสายยังผ่าน และผลตรวจ 13 ข้อไม่แย่กว่าคาบ 10 <b>ภารกิจตัดสินบน Emulator เท่านั้น</b> ไม่ใช้บอร์ดจริง

**1.** ใน <b>BENTO IDE</b> แถบบน กด <b>Welcome</b>

<img src="../../slides/img/steps/s11/s11-r5-st-eva-01.webp" alt="เลข 1 ปุ่ม Welcome" width="720">

*เลข 1: ปุ่ม Welcome*

**2.** ใน <b>BENTO IDE</b> กดการ์ด <b>BENTO RPi (reTerminal)</b>

<img src="../../slides/img/steps/s11/s11-r5-st-rt-02.webp" alt="เลข 2 การ์ด BENTO RPi (reTerminal)" width="720">

*เลข 2: การ์ด BENTO RPi (reTerminal)*

**3.** ใน <b>BENTO IDE</b> กด <b>✕</b> ปิดหน้าต่าง

<img src="../../slides/img/steps/s11/s11-r5-st-rt-03.webp" alt="เลข 3 ปุ่มปิดหน้าต่าง" width="720">

*เลข 3: ปุ่มปิดหน้าต่าง*

**4.** ใน <b>BENTO IDE</b> แถบเครื่องมือบน กด <b>Examples</b>

<img src="../../slides/img/steps/s11/s11-r5-st-eva-04.webp" alt="เลข 4 ปุ่ม Examples" width="720">

*เลข 4: ปุ่ม Examples*

**5.** ใน <b>BENTO IDE</b> ช่องค้น พิมพ์ <a href="https://ide.bentoedge.com/?example=hmi-pos-scene-basic" target="_blank"><code>hmi-pos-scene-basic</code></a> (หรือตัวอย่างภารกิจของสายเรา)

<img src="../../slides/img/steps/s11/s11-r8-mis-05.webp" alt="เลข 5 ช่องค้นตัวอย่าง" width="720">

*เลข 5: ช่องค้นตัวอย่าง*

**6.** ใน <b>BENTO IDE</b> กดการ์ดตัวอย่าง <code>hmi-pos-scene-basic</code> (หัวการ์ด <b>Smart HMI: ร้านกาแฟสาขา…</b>)

<img src="../../slides/img/steps/s11/s11-r8-mis-06.webp" alt="เลข 6 การ์ดตัวอย่าง ร้านกาแฟสาขา" width="720">

*เลข 6: การ์ดตัวอย่าง ร้านกาแฟสาขา*

**7.** ใน <b>BENTO IDE</b> กด <b>Open in Python</b>

<img src="../../slides/img/steps/s11/s11-r8-mis-07.webp" alt="เลข 7 ปุ่ม Open in Python" width="720">

*เลข 7: ปุ่ม Open in Python*

**8.** ใน <b>Scene</b> ระบบร้านกาแฟสาขาเปิดอยู่ ถ้า Scene แชร์ให้บอร์ดอยู่แล้ว ไม่ต้องเปลี่ยนการเชื่อมต่อ จับคู่ได้เลย ถ้ายังไม่แชร์ ให้ตั้งเป็น <b>เครื่องนี้เท่านั้น</b> ก่อน › กด <b>จับคู่ BENTO IDE</b> › กด <b>คัดลอก</b> ที่แถว <b>IDE บนเครื่องนี้</b> (Scene ต้องเปิดระบบตรงกับตัวอย่าง ขั้นเต็มอยู่ในหัวข้อ จับคู่ BENTO IDE)

<img src="../../slides/img/course/s01-pair-scene.webp" alt="เลข 8 หน้าต่าง จับคู่ BENTO IDE ของ Scene" width="720">

*เลข 8: ปุ่ม จับคู่ BENTO IDE และปุ่ม คัดลอก*

**9.** ใน <b>BENTO IDE</b> ปุ่ม <b>BENTO Scene</b> › วางในช่อง <b>ข้อความ QR</b> › <b>จับคู่ · Pair</b>

<img src="../../slides/img/course/s01-pair-ide.webp" alt="เลข 9 การ์ดเชื่อมต่อ BENTO Scene ใน IDE หลังจับคู่แล้ว" width="720">

*เลข 9: การ์ด เชื่อมต่อ BENTO Scene หลังจับคู่*

**10.** ใน <b>BENTO IDE</b> ดูบรรทัด 1 ยังเป็น <code>SCENE_IP = ""</code> ไม่ต้องแก้

<img src="../../slides/img/steps/s11/s11-r8-mis-10.webp" alt="เลข 10 บรรทัดบนสุดของโค้ด บรรทัด 1 เป็น SCENE_IP ว่าง" width="720">

*เลข 10: บรรทัดบนสุดของโค้ด*

**11.** ใน <b>BENTO IDE</b> ไม่ต้องวาง 5 บรรทัด IDE ใส่ที่อยู่และพอร์ตให้เองตอนกด <b>Run on Emulator</b>

<img src="../../slides/img/steps/s11/s11-r8-mis-11.webp" alt="เลข 11 บรรทัดบนสุดของโค้ด (ภาพนี้ถ่ายตอนยังวาง 5 บรรทัด ตอนนี้ปล่อย SCENE_IP ว่างไว้)" width="720">

*เลข 11: ภาพนี้ถ่ายตอนยังวาง 5 บรรทัด ตอนนี้ปล่อย `SCENE_IP` ว่างไว้*

**12.** ใน <b>BENTO IDE</b> เหนือช่องโค้ด กด <b>Run on Emulator</b> <!-- emu-ok: โหมดที่ Emulator เป็นทางหลัก -->

<img src="../../slides/img/steps/s11/s11-r8-mis-12.webp" alt="เลข 12 ปุ่ม Run on Emulator ไฟล์ร้านกาแฟสาขาเปิดอยู่" width="720"> <!-- emu-ok: โหมดที่ Emulator เป็นทางหลัก -->

*เลข 12: ปุ่ม Run on Emulator ไฟล์ร้านกาแฟสาขาเปิดอยู่* <!-- emu-ok: โหมดที่ Emulator เป็นทางหลัก -->

**13.** ใน <b>Scene</b> แผงล่างขวา กดแท็บ <b>ภารกิจ</b>

<img src="../../slides/img/steps/s11/s11-r8-mis-13.webp" alt="เลข 13 แท็บ ภารกิจ" width="720">

*เลข 13: แท็บ ภารกิจ*

**14.** ใน <b>Scene</b> กด <b>เริ่ม</b> ที่ภารกิจของสาย (ถ้าขึ้น <b>ใช้ ×N</b> ให้กดก่อน)

<img src="../../slides/img/steps/s11/s11-r8-mis-14.webp" alt="เลข 14 ปุ่ม เริ่ม" width="720">

*เลข 14: ปุ่ม เริ่ม*

**15.** ใน <b>BENTO IDE</b> กด <b>Download .py</b> (ไอคอนไฟล์ลูกศรลง) ได้ไฟล์ reTerminal (ไฟล์ Eva Kit ดาวน์โหลดแล้วในกิจกรรม 2 (4/4) ขั้น 11)

<img src="../../slides/img/steps/s11/s11-r8-mis-15.webp" alt="เลข 15 ปุ่ม Download .py" width="720">

*เลข 15: ปุ่ม Download .py*

**16.** ใน <b>Scene</b> แถบบน กด <b>ไฟล์</b>

<img src="../../slides/img/steps/s11/s11-r8-mis-16.webp" alt="เลข 16 ปุ่ม ไฟล์" width="720">

*เลข 16: ปุ่ม ไฟล์*

**17.** ใน <b>Scene</b> เมนู เลือก <b>ตรวจ BENTO App ตามมาตรฐาน…</b>

<img src="../../slides/img/steps/s11/s11-r8-mis-17.webp" alt="เลข 17 ตรวจ BENTO App" width="720">

*เลข 17: ตรวจ BENTO App*

**18.** ใน <b>Scene</b> หน้าต่างเลือกไฟล์ ที่โฟลเดอร์ <b>Downloads</b> คลิกไฟล์ที่ <b>Modified</b> ใหม่สุด (ไฟล์ reTerminal จากขั้น 15 ชื่อ <code>main (1).py</code> เพราะ <code>main.py</code> ที่เก่ากว่าคือไฟล์ Eva Kit)

<img src="../../slides/img/steps/s11/s11-r8-mis2-18.webp" alt="เลข 18 แถวไฟล์ main (1).py ใหม่สุด ในโฟลเดอร์ Downloads" width="720">

*เลข 18: แถวไฟล์ main (1).py ใหม่สุด ในโฟลเดอร์ Downloads*

**19.** ใน <b>Scene</b> หน้าต่างเลือกไฟล์ มุมขวาล่าง กด <b>Open</b>

<img src="../../slides/img/steps/s11/s11-r8-mis2-19.webp" alt="เลข 19 ปุ่ม Open" width="720">

*เลข 19: ปุ่ม Open*

**20.** ใน <b>Scene</b> อ่านหัวรายงาน ต้องขึ้นชื่อไฟล์จากขั้น 18 (ในภาพ <code>main (1).py</code>) (ไฟล์ Eva Kit: ทำขั้น 16–20 ซ้ำ ขั้น 18 ใช้ <code>main.py</code>) ไฟล์ตัวอย่าง <code>hmi-pos-scene-basic</code> หลังขั้น 11 ขึ้น <b>ยังไม่ผ่าน</b> 3 ข้อ: ข้อ 1 เพราะบรรทัด 2 และ 4 ใส่ตัวแปร <code>SCENE_IP</code> แต่ตัวตรวจต้องการข้อความในเครื่องหมายคำพูด (จับคู่แล้ว IDE ใส่ที่อยู่ให้ตอนรัน จึงไม่ต้องแก้) ข้อ 2 เพราะบรรทัด 832 ต่อชื่อหัวข้อด้วยตัวแปร <code>PREFIX + n</code> ตัวตรวจจึงไม่รู้ชื่อจริง (ข้อนี้ยกเว้นได้ เขียนเหตุผลลงใบงาน) ข้อ 7 เพราะบรรทัด 74 ส่ง <code>username=</code> และ <code>password=</code> แบบระบุชื่อ ซึ่งบางบอร์ดไม่รับ

<img src="../../slides/img/steps/s11/s11-r8-mis2-20.webp" alt="เลข 20 หัวรายงาน main (1).py ระบบ pos ยังไม่ผ่าน (ภาพจากรุ่นก่อน ขึ้น FAIL เฉพาะข้อ 2 และ 7)" width="720">

*เลข 20: หัวรายงาน main (1).py ระบบ pos ยังไม่ผ่าน (ภาพจากรุ่นก่อน ขึ้น FAIL เฉพาะข้อ 2 และ 7)*

<img src="../../slides/img/guide/hmi_check_fixed.webp" alt="รายงานตรวจ BENTO App ตามมาตรฐาน 13 ข้อ มีแถว PASS และ FAIL" width="720">

*รายงานตรวจ BENTO App ตามมาตรฐาน 13 ข้อ มีแถว PASS และ FAIL*

> <b>ควรเห็น</b> การ์ดภารกิจขึ้นผลพร้อมเหตุผล <b>ยังตัดสินไม่ได้</b> ไม่ใช่ ไม่ผ่าน กด <b>เริ่ม</b> ใหม่ <b>ผ่านเมื่อ</b> สิ่งที่เราแก้ไม่ทำให้มีข้อที่ไม่ผ่านเพิ่ม ไฟล์ที่ยังไม่แก้ก็ไม่ผ่านบางข้ออยู่แล้ว: <b>reTerminal</b> (<code>hmi-pos-scene-basic</code>) ข้อ 1, 2, 7 ตามขั้น 20 · <b>Eva Kit</b> (วาง 5 บรรทัดแล้ว เปิดระบบ <b>บ้านพักผู้สูงอายุ</b>) ข้อ 2 ชื่อ topic เป็นตัวแปร ข้อ 7 ส่ง <code>username=</code> <code>password=</code> แบบระบุชื่อ ข้อ 8 บล็อก <code># SECURITY:</code> ไม่มีข้อความของระบบนี้ ส่วนข้อ 1 และ 6 ต้องผ่าน จดข้อที่ไม่ผ่านและเหตุผลลงใบงาน

> <b>ถ้าไม่เห็นแบบนี้:</b> ① เคยผ่านแต่ตอนนี้ไม่ผ่าน มักเพราะลูปช้าจนอ่าน MQTT ไม่ทัน เรียก <code>listen()</code> หลัง subscribe ทุกครั้ง ② ข้อ 2 FAIL แปลว่าตัวตรวจอ่านชื่อ topic ไม่ออก ชื่อต้องเป็น <code>PREFIX + "ข้อความในเครื่องหมายคำพูด"</code> ถ้าต่อด้วยตัวแปร (เช่น <code>PREFIX + n</code>) หรือไม่ขึ้นต้นด้วย <code>PREFIX</code> จะ FAIL ตัวอย่างที่ยังไม่แก้ก็ขึ้นแบบนี้ได้ ③ ข้อ 5 ไม่ผ่าน ให้อ่านเหตุผลใต้ข้อ: ไม่มีข้อความ "ยังไม่มีข้อมูล / No data yet" หรือโค้ดส่ง <code>gateway/status</code> ได้ก่อนได้รับข้อมูลแรก


- **ควรเห็น:** การ์ดภารกิจขึ้นผลพร้อมเหตุผล ภารกิจที่ "ผ่านแล้ว" ในตาราง 4.2 (เช่น `fridge_door` ของ `hmi-pos-scene-basic`) ขึ้น **ผ่าน** เมื่อรันตัวอย่างเดี่ยว ๆ ใน Emulator ภารกิจไม่ตัดสินกับบอร์ดจริง ถ้าการ์ดขึ้น ยังตัดสินไม่ได้ (เช่นรีเซ็ตหรือเปลี่ยนความเร็วระหว่างตรวจ) ไม่ใช่ ไม่ผ่าน ให้กด เริ่ม ใหม่
- **ผ่านเมื่อ:** สิ่งที่เราแก้ไม่ทำให้มีข้อที่ไม่ผ่านเพิ่ม เทียบกับไฟล์ที่ยังไม่แก้ และจดข้อที่ไม่ผ่านพร้อมเหตุผลลงใบงาน (ขั้น 15–20 ไม่ต้องใช้บอร์ด) ไฟล์ที่ยังไม่แก้ก็ไม่ผ่านบางข้ออยู่แล้ว:
  - **reTerminal** `hmi-pos-scene-basic` ไม่ผ่านข้อ 1, 2 และ 7 เหตุผลอยู่ในขั้น 20 ตัวอย่างของสายอื่นอาจไม่ผ่านข้อ 4, 5, 6 หรือ 8 ด้วย ให้ตรวจตัวอย่างที่ยังไม่แก้ก่อน 1 ครั้งแล้วจดไว้เทียบ
  - **Eva Kit** ไฟล์ที่วาง 5 บรรทัดแล้ว (ตรวจขณะเปิดระบบ บ้านพักผู้สูงอายุ) ข้อ 1 และ 6 ต้องผ่าน ส่วนที่ไม่ผ่านคือข้อ 2 เพราะชื่อ topic เป็นตัวแปร ข้อ 7 เพราะส่ง <code>username=</code> <code>password=</code> แบบระบุชื่อ ซึ่งบางบอร์ดไม่รับ และข้อ 8 เพราะบล็อก `# SECURITY:` ของไฟล์ไม่มีข้อความความปลอดภัย 3 ข้อของระบบนี้
  - ถ้าตรวจไฟล์ reTerminal ที่วางไฟล์ link จากกิจกรรม 3 แล้ว ข้อ 2 และข้อ 5 จะไม่ผ่านทุกสาย แม้ตัวอย่างเดิมจะผ่าน (ข้อ 2 มีบรรทัด `dev/<ชื่อ reTerminal ของเรา>/…` เพิ่ม) สองข้อนี้มาจากไฟล์ link ของบทเรียน ไม่นับว่าเราทำพัง
- **ติดขัด:** ภารกิจเคยผ่านแต่ตอนนี้ไม่ผ่าน มักเป็นเพราะโค้ดที่เพิ่มทำให้ลูปช้า อ่าน MQTT ไม่ทัน ให้เรียก `listen()` หลัง subscribe ทุกครั้ง และอย่า sleep นาน

### งานรวม (ระดับ 5): สาธิตต้นแบบ v0 สามชิ้นพร้อมกัน
- **เป้า:** สาธิตให้โค้ชดูภายใน 2 นาทีว่าข้อมูลวิ่งครบวงของหน้างาน
- **ทำ:** ซ้อมคนเดียวก่อน 1 รอบพร้อมจับเวลา แล้วสาธิตตามลำดับนี้ โดยเปิดแผงข้อความ MQTT ไว้ตลอด

**1.** ก่อนจับเวลา: Scene เดิน, reTerminal LIVE, Eva LIVE (สองชื่อในรายการบอร์ด), หน้าแอปส่งต่อ <b>เปิด</b>, แผงข้อความ MQTT เปิดไว้

**2.** ใน <b>Scene</b> แผง <b>เหตุขัดข้อง</b> กดเหตุที่เห็นผลเร็ว (เช่น ม่านแสง)

<img src="../../slides/img/steps/s11/s11-r5-p29-gap.webp" alt="Scene แผงช่าง เลข 1 แผงข้อความ MQTT เลข 2 เหตุขัดข้องม่านแสงถูกบังขณะแท่นอัดลงที่กดแล้ว" width="720">

*เลข 1 แผงข้อความ MQTT เลข 2 เหตุขัดข้อง*

**3.** ที่บอร์ด <b>Eva Kit</b> หมุนลูกบิดจนอันตราย

<img src="../../slides/img/steps/s11/s11-r5-st-demo-03.webp" alt="เลข 3 ลูกบิด Eva (ภาพจาก Emulator)" width="720">

*เลข 3: ลูกบิด Eva*

**4.** บนจอ reTerminal แตะรับทราบของ Scene

<img src="../../slides/img/steps/s11/s11-r5-st-demo-04.webp" alt="เลข 4 ปุ่มรับทราบบนจอ reTerminal" width="720">

*เลข 4: ปุ่มรับทราบบนจอ reTerminal*

**5.** ที่ <b>reTerminal</b> กดปุ่ม <b>F1</b> รับทราบเหตุของ Eva

<img src="../../slides/img/steps/s11/s11-r8-st-demo-05.webp" alt="เลข 5 ปุ่ม F1 ของ reTerminal (ภาพจาก Emulator)" width="720">

*เลข 5: ปุ่ม F1 ของ reTerminal (ภาพจาก Emulator)*

**6.** ใน <b>Chrome</b> ปิดแท็บหน้าแอปส่งต่อ 10 วินาที ป้าย Eva บน reTerminal ขึ้น <b>Eva: ข้อมูลขาด</b> (ไม่ใช่ปกติ และไม่ใช่ 0)

<img src="../../slides/img/steps/s11/s11-r8-demo-06b.webp" alt="เลข 6 ปุ่ม ✕ ท้ายแท็บหน้าแอปส่งต่อ" width="720">

*เลข 6: ปุ่ม ✕ ท้ายแท็บหน้าแอปส่งต่อ*

ขั้น 6 ตรงกับภารกิจ <code>stale_gauge</code> <code>stale_not_normal</code> <code>fail_safe_soil</code>, <code>stale_gauge</code> กับ <code>fail_safe_soil</code> ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10, <code>stale_not_normal</code> ของ <code>hmi-healthcare-scene-mid</code> ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10

**7.** ใน <b>Chrome</b> เปิดแท็บกลับ (Ctrl+Shift+T, Mac ⌘⇧T) ป้าย Eva กลับมา

<img src="../../slides/img/steps/s11/s11-r8-demo-07.webp" alt="เลข 7 แท็บหน้าแอปส่งต่อที่เปิดกลับมา" width="720">

*เลข 7: แท็บหน้าแอปส่งต่อที่เปิดกลับมา*

**8.** ใน <b>Scene</b> กด <b>รีเซ็ตระบบ</b> ทุกจอกลับปกติ

<img src="../../slides/img/steps/s11/s11-r8-demo-08.webp" alt="เลข 8 ปุ่ม รีเซ็ตระบบ" width="720">

*เลข 8: ปุ่ม รีเซ็ตระบบ*

**9.** ใน <b>Scene</b> แผงข้อความ MQTT ชี้ในใบงาน dt-4 ว่าแต่ละขั้นวิ่งผ่านหัวข้อไหน

<img src="../../slides/img/steps/s11/s11-r8-demo-09.webp" alt="เลข 9 แถวข้อความ (ภาพจากระบบบ้านพักผู้สูงอายุ หัวข้อของคุณต่างกัน)" width="720">

*เลข 9: แถวข้อความ (ภาพจากระบบบ้านพักผู้สูงอายุ หัวข้อของคุณต่างกัน)*

- **ควรเห็น:** reTerminal ขึ้นทั้งสองเหตุ และแผงข้อความ MQTT มีแถว `ack` จาก Eva Kit ตอนปิดหน้าแอปส่งต่อ ป้าย Eva ขึ้น **Eva: ข้อมูลขาด** ไม่ใช่ปกติ และไม่ใช่ 0 (ตรงกับภารกิจ `stale_gauge` ซึ่งผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 โดยตัวอย่างคือ `hmi-environment-scene-mid` และ `stale_not_normal` ซึ่งผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 โดยตัวอย่างคือ `hmi-healthcare-scene-mid` ส่วน `fail_safe_soil` ของฟาร์มคือดินเงียบแล้วต้องหยุดรดน้ำ ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 โดยตัวอย่างคือ `hmi-farm-scene-mid`)
- **บอร์ดมีปัญหา:** ทำเหตุขัดข้องในแผง **เหตุขัดข้อง** และดูผลบนจอ Scene กับ BENTO Emulator (บอร์ด PSoC Edge Eval Kit กับ BENTO RPi (reTerminal)) แล้วชี้เส้นทางข้อมูลของทั้ง 6 ขั้นบนผังในใบงาน dt-4 ว่าวิ่งผ่านหัวข้อไหน ขั้นที่ต้องใช้ reTerminal จริง (ค่าจาก Eva Kit บนจอ และแถว `out/cmd` → `cmd` → `ack` → `in/ack`) โค้ชสาธิตเท่านั้น ไม่มีภาพสำรอง
- **ผ่านเมื่อ:** โค้ชเห็นครบ 6 ขั้นภายใน 2 นาที (หรือชี้เส้นทางครบบนผังถ้าบอร์ดมีปัญหา) และใบงาน dt-4 ข้อ 1 ข้อ 2 และเช็กลิสต์ v0 ข้อ 1, 2, 3, 5 ติ๊กครบ ข้อ Mobile App ทำคาบ 12
- **ติดขัด:** ขั้นไหนพัง ให้บอกโค้ชว่าพังตรงไหนและเห็นจากแถวไหนในแผงข้อความ MQTT

### จอแย่ vs จอดี: เลขค้างที่ไม่บอก กับจอที่บอกว่าค่ายังออกไม่ได้ (LVGL ขั้น 9)

<img src="../../slides/img/steps/s11/s11-r8-pvg-poor.webp" alt="ก่อน จุด A จอ Eva Kit ขึ้น 25 จุด B จอ reTerminal ขึ้น 100 ไม่มีป้ายสถานะ" width="720">

*ก่อน: จุด A Eva Kit ขึ้น 25 จุด B reTerminal ขึ้น 100 ไม่มีจอไหนบอกว่าเลขไหนเก่า (ภาพประกอบจากตัวอย่างที่ตัดป้ายบอกสายออก ไม่ใช่ตัวอย่างต้นฉบับ)*

<img src="../../slides/img/steps/s11/s11-r5-pvg-good.webp" alt="หลัง จุด A net offline และตัวนับส่งไม่ออก จุด B MQTT ออฟไลน์" width="600">

*หลัง: [`aiot-s12-05-hmi-survives-offline`](https://ide.bentoedge.com/?example=aiot-s12-05-hmi-survives-offline) A **net: offline** กับตัวนับ **ส่งไม่ออก** บอกว่าค่ายังออกไม่ได้ B **MQTT: ออฟไลน์***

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
  - **1.1** ใน **BENTO IDE** แท็บ **Python** (ไฟล์ `s11_eva_field_node.py`) บรรทัด 54 ตั้ง `USE_CLASS_BROKER = True`
  - **1.2** แถบเครื่องมือด้านบนซ้าย กด **Program to Device**
  - **1.3** ที่จอ **Eva Kit** ในฟอร์ม **บัญชีโบรกเกอร์ห้องเรียน** แตะช่อง **ชื่อผู้ใช้** พิมพ์ชื่อที่หน้าบัญชีห้องเรียนของคุณแสดง (วิธีเปิดอยู่ในลิงก์ "ค่าที่ต้องใช้" ด้านล่าง)
  - **1.4** แตะช่อง **รหัสผ่าน** พิมพ์รหัสบนบัตร (รหัสหาย กด **ขอรหัสผ่าน MQTT ใหม่** ที่หน้าบัญชีเดียวกัน รหัสใหม่แสดงครั้งเดียว รหัสเก่าใช้ไม่ได้)
  - **1.5** แตะ **เชื่อมต่อ**
  - **ควรเห็น:** บอร์ดต่อ `broker.bentoedge.com` ด้วย TLS พอร์ต `8886` และส่งเข้า `bento/<ชื่อผู้ใช้>/elder/dev/<ชื่อบอร์ด>/...` ถ้ารหัสผิด จอขึ้น "ต่อไม่ได้ รหัสผิดหรือไม่มีสิทธิ์ รันใหม่" (ลองได้ครั้งเดียวต่อรหัสที่พิมพ์ ให้กด **Program to Device** ใหม่)
- **ผ่านเมื่อ:** บอกได้ว่าข้อมูลของทีมวิ่งผ่าน broker ไหน
- **บอร์ดมีปัญหา:** ข้ามส่วนนี้ได้ กิจกรรม 2 บน BENTO Emulator ไม่ต้องใช้ broker
- **อ่านต่อ:** [ค่าที่ต้องใช้ topic และเมื่อต่อไม่ได้](../../tracks/CLASS_BROKER_th.md)

### สนามของฉัน: ทำภารกิจของกลุ่ม
- **เป้า:** รันตัวอย่างของกลุ่มบน BENTO Emulator แล้วให้ภารกิจตัดสิน (ไม่ใช้บอร์ดจริง)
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

  *จอของตัวอย่าง ป้ายล่างซ้าย **SIM** แปลว่ายังไม่ได้ต่อ Scene ข้อความหลัง SIM บอกเหตุผล เช่น "เปิด Scene หรือจับคู่" (ในภาพ: จับคู่ BENTO IDE ใน Scene)*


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
| Eva Kit ค้าง SIM | ยังไม่ได้วาง 5 บรรทัด (กิจกรรม 2 (4/4) ขั้น 2) หรือ Eva Kit ไม่อยู่ Wi-Fi วงเดียวกัน ให้ลองต่อจากการ์ด Wi-Fi Setting ใหม่ |
| กิจกรรม 1: ชิ้น Eva Kit หรือ reTerminal ค้าง 0 ทั้งที่รันตัวอย่างแล้ว | Emulator: ปล่อย `SCENE_IP = ""` ว่าง (ถ้าวาง 5 บรรทัดหรือพิมพ์ IP ไว้ ให้เปิดตัวอย่างใหม่) แล้วจับคู่ BENTO IDE ใหม่ Scene ต้องเป็นรุ่น 0.9.5 ขึ้นไป รันใหม่<br>บอร์ดจริง: ใช้กิจกรรม 1 ไม่ได้ เมื่อจับคู่แล้วค่าไปที่ `<PREFIX>dev/<ชื่อ>/` ให้ดูแผงข้อความ MQTT |
| กิจกรรม 1: จอตัวอย่างขึ้น **จับคู่ BENTO IDE ใน Scene** หรือ **เปิด Scene หรือจับคู่** | เบราว์เซอร์นี้ยังไม่ได้จับคู่ หรือ Scene ไม่รับการจับคู่เดิม (TERMINAL ขึ้น `CONNACK refused rc=5`) ทำหัวข้อ จับคู่ BENTO IDE · ขึ้น `Scene refused pack: manifest is for …` = Scene เปิดคนละระบบกับตัวอย่าง ปล่อย `SCENE_IP = ""` ว่าง แล้วรันใหม่ |
| กิจกรรม 1: หาไฟล์ `esi-board-live.bentoscene` ไม่เจอ หรือเปิดแล้วไม่มีชิ้นบอร์ด | ดาวน์โหลดไฟล์จากโฟลเดอร์ใบงานคาบ 11 ใหม่ แล้วเปิดด้วย **ไฟล์** › **เปิด…** ใน Scene อย่าดับเบิลคลิกจาก File Explorer หรือ Finder |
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
| ไม่รู้ว่าถอนสิทธิ์บอร์ดตรงไหน | กดชิป **แชร์แล้ว · เฉพาะที่จับคู่** → **แชร์และจับคู่** → หัวข้อ **บอร์ดและเบราว์เซอร์ที่จับคู่แล้ว** กด **ถอนสิทธิ์** ที่แถวของบอร์ด แล้วกด **กดอีกครั้งเพื่อถอนสิทธิ์** → **จับคู่บอร์ด** → **สร้างรหัส** แล้วจับคู่ใหม่ตามบอร์ด: **Eva Kit** กดปุ่ม **คัดลอกบรรทัด** (ได้ 2 บรรทัด) แล้ววางใน TERMINAL ของ BENTO IDE (ติดกันเป็นบรรทัดเดียว: พิมพ์ `;` หลัง `import mqtt`); **reTerminal** ส่งโปรแกรม 2 บรรทัดด้วย **Program to Device** แล้วใน Scene กด **รับบอร์ดนี้** (กิจกรรม 1 บอร์ดจริง reTerminal ขั้น 21–28) |
| ไม่รู้ว่าจะคัดลอก 5 บรรทัดตรงไหน | แผง **ต่อบอร์ด** กด **▸ วิธีต่อบอร์ดใหม่** เลื่อนแผงลงจนเห็นกล่องโค้ด 5 บรรทัด กดไอคอน **คัดลอก** มุมขวาบนของกล่อง ไอคอนข้าง IP คัดลอกแค่ IP |
| หน้าแอปส่งต่อต่อ WebSocket ไม่ได้ | ใช้ `url` ตามบรรทัด **WebSocket:** ของเครื่องตัวเอง Scene ที่แชร์แล้วขึ้น IP ของเครื่องนี้ พอร์ต 8083 ในตัวอย่างใช้เมื่อพอร์ต MQTT เป็น 1883 ของคุณอาจต่างไป ใต้บรรทัดนี้ Scene บอกว่าหน้าเว็บจากเครื่องนี้ (localhost พอร์ตใดก็ได้) ใช้ WebSocket ได้ หน้าเว็บอื่นถูกปฏิเสธ |
| ป้ายขึ้น "Eva None% …" | ยังไม่ได้แก้ `d.get("level")` (บรรทัด 41 ของไฟล์ link) เป็นคีย์ที่เปลี่ยนในกิจกรรม 2 |
| ไม่แน่ใจว่าตัวอย่างของสายใช้กับไฟล์ link ได้ไหม | ตัวอย่าง `-scene-basic` และ `-scene-mid` ทุกตัวมีฟังก์ชัน `label()` `show()` `take()` `link()` `draw()` `listen()` ที่ไฟล์นี้ใช้ ไฟล์ครอบ `take()` `link()` `draw()` เดิมไว้ ไม่ต้องแก้ข้างในตัวอย่าง ช่วง `# >>> HMI Studio: edits start` … `edits end` อยู่ใกล้หัวไฟล์ ส่วน `while True:` อยู่ท้ายไฟล์ |
| ป้ายของ Scene ไม่ขึ้น STALE ระหว่างคาบ | ป้ายของ Scene ขึ้น STALE เมื่อ Scene เงียบเกิน `STALE_MS` ของตัวอย่าง ซึ่งตั้งไว้ 5 นาที อยากเห็นในคาบให้ลดค่านี้ชั่วคราว ค่าจาก Eva เก็บแยกใน `E` จึงไม่เปลี่ยนป้าย LIVE หรือ STALE ของ Scene ป้าย Eva ยังเดินต่อและ F1 ยังใช้ได้ |
| คำตอบของ Eva ไม่ขึ้นบนบรรทัดข้อความของตัวอย่าง | ถูกแล้ว ตัวอย่างเขียนบรรทัดนั้นทับทุกรอบวาด คำตอบจึงขึ้นบนป้าย Eva ค้าง 5 วินาที |
| กด F1 แล้ว Eva Kit ขึ้นแค่ "คำสั่ง #1001: acked" บนบรรทัดล่าง | ยังไม่ถึงอันตราย หมุนลูกบิดถึง 85 ขึ้นไปก่อนกด F1 |
| อยากเห็นแบบส่งคำสั่งที่ดี | ดูแบบ `ack()` ใน [`hmi-elder-care-scene-basic`](https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic) ส่งพร้อม `id` และบอกบนจอว่ารอผล |
| ตรวจ 13 ข้อแล้วข้อ 2 FAIL เพราะ topic สร้างตอนรัน | ตัวตรวจอ่านได้เฉพาะ `PREFIX + "ข้อความในเครื่องหมายคำพูด"` ถ้าส่วนหลัง `PREFIX +` เป็นตัวแปร (เช่น `PREFIX + n`) ให้เขียนชื่อเต็มทีละหัวข้อ หรือเขียนเหตุผลลงใบงาน ตัวอย่าง `hmi-pos-scene-basic` และไฟล์ Eva Kit ที่ยังไม่แก้ก็ไม่ผ่านข้อนี้ ถ้าตัวอย่างเดิมไม่ผ่านอยู่แล้ว ไม่ใช่เราทำพัง |
| ตรวจ 13 ข้อแล้วข้อ 5 FAIL | อ่านเหตุผลใต้ข้อ 5 ถ้าบอกว่าไม่มีข้อความ ให้แก้ป้ายเริ่มต้นให้มีทั้ง "ยังไม่มีข้อมูล / No data yet" ถ้าบอกว่าส่ง `gateway/status` ก่อนได้รับข้อมูลแรก ให้เทียบกับตัวอย่างเดิม ถ้าเดิมก็ไม่ผ่าน จดเหตุผลลงใบงาน ถ้าเดิมผ่าน ให้ย้อนดูส่วนที่เราแก้ (วางไฟล์ link แล้วข้อนี้จะไม่ผ่านทุกสาย) |
| ไฟล์ Eva Kit ข้อ 1 หรือข้อ 3 ไม่ผ่าน | ข้อ 1 ผ่านเมื่อวาง 5 บรรทัดค่าคงที่จากแผงต่อบอร์ดแล้ว ข้อ 3 Scene วัดตอนบอร์ด LIVE ข้อความของ Eva Kit ต้องยาวไม่เกิน 255 ไบต์ |
| เหตุที่เลือกใช้เวลานานเกิน 2 นาที | เหตุที่ค่อย ๆ ไต่ขึ้น เช่น น้ำมันไฮดรอลิกร้อนเกิน ใช้เวลานานเกิน 2 นาทีที่ความเร็ว ×1 เลือกเหตุที่เห็นผลเร็ว เช่น ม่านแสงถูกบัง |
