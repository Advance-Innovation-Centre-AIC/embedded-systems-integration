# คาบที่ 13 สปรินต์ MVP และการทดสอบกับผู้ใช้: ทำให้ครบระดับ 1 แล้วให้คนอื่นลองใช้จริง

- **หลักสูตร:** Embedded Systems Integration
- **คาบที่:** 13 จาก 15 ใช้เวลา 3 ชั่วโมง
- **อุปกรณ์:** Eva Kit, reTerminal, BENTO Scene บนโน้ตบุ๊ก และ Mobile App
- **สไลด์:** [slides/esi-s13.html](../../slides/esi-s13.html)

<!-- glance -->
<img src="../../slides/img/ex/hmi-logistics-scene-basic.webp" alt="ภาพหน้าจอของจริงที่เกี่ยวกับคาบนี้" width="560">

**ตอนจบคาบ เราจะได้:** MVP ระดับ 1 ที่คนจริงได้ลองใช้แล้ว

| ชอบลงมือก่อน | ชอบอ่านหลักก่อน | ชอบดูตัวอย่างก่อน |
|---|---|---|
| ใน **BENTO IDE** เปิด `aiot-s12-06-sense-decide-act-report` กด **Open in Python** แล้วกด **Program to Device** ลง Eva Kit (บอร์ดมีปัญหา: กด **▶ Run on Emulator**) | อ่านหน้า "ทดสอบกับผู้ใช้" ในสไลด์ก่อน แล้วค่อยเริ่มกิจกรรม 1 | ดูหัวข้อ "จอแย่ vs จอดี" ในใบงานนี้ |

ติดตรงไหนแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย
<!-- /glance -->

> หลักของคาบนี้: **ผู้ใช้กดผิด ให้แก้ที่จอของเรา**

วันนี้มีสองงาน ทำ MVP ให้ครบระดับ 1 แล้วให้คนอื่นลองใช้ ตอนทดสอบเราจะอยากเข้าไปช่วยมาก ให้นั่งเงียบแล้วจดไว้ก่อน ที่เขากดผิดหรือลังเลคือสิ่งที่เราอยากเห็น เพราะมันบอกว่าจอตรงไหนยังไม่ชัด

## วันนี้จะทำอะไร

| ภาพ | วันนี้ทำอะไร | ใช้จริงที่ไหน |
|---|---|---|
| <img src="../../slides/img/ex/hmi-logistics-scene-basic.webp" alt="จอห้องเย็น" height="46"> | **โค้ชสาธิต ทดสอบกับผู้ใช้สด 10 นาที** กับ `hmi-logistics-scene-basic` (ภารกิจ `man_trap`) | คนติดในห้องแช่แข็ง หัวหน้ากะต้องอ่านจอแล้วรู้ว่าทำอะไรต่อ |
| <img src="../../slides/img/course/s13-mission-supervisory-pass.webp" alt="การ์ดภารกิจ Scene ขึ้น Pass" height="46"> | **กิจกรรม 1 เช็กค่าเดียวกันครบ 4 ชิ้น แล้วให้ Scene ตัดสินภารกิจของสายเรา** ดูโครงใน `aiot-s12-06-sense-decide-act-report` แล้วใช้จอพื้นฐานของสาย เช่น `hmi-security-scene-basic` (ภารกิจ `supervisory`) | โรงงานต้องแจ้งก่อนเข้ากะว่าวาล์วสปริงเกอร์ปิดอยู่ |
| <img src="../../slides/img/ex/aiot-s12-02-confirm-n.webp" alt="ป้ายเชื่อทันทีกับยืนยัน 3 รอบ" height="46"> | **กิจกรรม 2 กันเตือนผิดด้วยการยืนยัน N รอบ** กับ `aiot-s12-02-confirm-n` และ `aiot-s12-01-state-machine` | ค่าเซนเซอร์สะดุดวูบเดียว ห้องเย็นไม่ควรเตือนผิด |
| <img src="../../slides/img/ex/hmi-elder-care-scene-basic.webp" alt="จอบ้านพักผู้สูงอายุ" height="46"> | **กิจกรรม 3–4 เขียนสคริปต์ 3 งาน แล้วให้เพื่อนต่างสายลองจริง** จอของเพื่อน เช่น `hmi-elder-care-scene-basic` (ภารกิจ `med_cabinet`) | ตู้ยาเปิดค้าง ผู้ดูแลต้องรู้เอง โดยไม่ต้องถามคนทำจอ |
| <img src="../../slides/img/ex/aiot-s12-07-spangroup-event-log.webp" alt="แถบบันทึกเหตุการณ์บนจอ" height="46"> | **LVGL ขั้น 10 บันทึกเหตุการณ์บนจอ** กับ `aiot-s12-07-spangroup-event-log` | ผู้ใช้ย้อนดูได้ว่าอะไรเกิดก่อนหลัง โดยไม่ต้องถามคนทำจอ |
| – | **ถ้ามีเวลา ส่งค่า Eva แทนเซนเซอร์ความชื้นดิน 1 ตัว** ระบบฟาร์มผักของ Scene ขั้น C (Eva Kit เท่านั้น) | ฟาร์มเริ่มจากเซนเซอร์จริงตัวเดียว ที่เหลือยังจำลอง |
| <img src="../../slides/img/steps/s13/s13-crop-confirm-code.webp" alt="on_curtain_stop ที่แก้ให้นับรอบ" height="46"> | **ถ้ามีเวลา ใส่ยืนยัน N รอบใน `on_<id>()` แล้วดูว่าภารกิจของสายเรายังทันเวลา** (ผลของสายเรา โค้ชเฉลยบนจอ) | เตือนช้าลงเท่าไรจึงยังทันเวลาที่ภารกิจกำหนด |

ทางหลักของทุกกิจกรรมคือบอร์ดจริง ทุกคนมี Eva Kit และ reTerminal Eva Kit ลงด้วย **Program to Device** reTerminal จับคู่กับ **BENTO IDE** ด้วย PIN และจับคู่กับ **BENTO Scene** ด้วยรหัสของ Scene (คนละเรื่องกัน) Scene บนโน้ตบุ๊กจึงรับค่าจากบอร์ด โค้ดเดิม เปลี่ยนแค่ 5 บรรทัดบนสุด การลงจอพื้นฐานของเพื่อนบน reTerminal ทำเองได้ (ดูกิจกรรม 4) บอร์ดมีปัญหา: ใช้ BENTO Emulator ต่อ Scene บนเครื่องเดียวกัน (การ์ด **Emulator บนเครื่องเดียวกัน** ในตัวช่วยตั้งค่าของ Scene) กับไฟล์เดียวกัน

## 1. เมื่อจบคาบ ทำอะไรได้
- **LO1** สาธิตเส้นทางข้อมูลครบ 4 ชิ้น (จาก Eva Kit ผ่าน Scene และ reTerminal ไปถึง Mobile App) และคำสั่งกลับ 1 คำสั่ง ตามเช็กลิสต์ระดับ 1 ของ [โจทย์ MVP](../../project/MVP_BRIEF_th.md)
- **LO2** เพิ่มกฎยืนยัน N รอบให้การตัดสินบน Eva Kit และพิสูจน์ด้วยกรณี "ไม่ควรเตือน"
- **LO3** เขียนสคริปต์ทดสอบ 3 งานด้วยภาษาของผู้ใช้ และทดสอบกับผู้ใช้ 1 คนโดยไม่ชี้ไม่ใบ้
- **LO4** แยกสิ่งที่เห็นออกจากการตีความ แล้วแก้ MVP 1 จุดจากผลทดสอบ และทดสอบซ้ำ

MVP นี้ต่อยอดเป็นโปรเจกต์จบหรือโปรเจกต์ที่ทำงานได้ (ถามผู้ดูแลโปรเจกต์ก่อน) ชิ้น Eva Kit จะใช้ผล Edge AI จากคาบ 4 ก็ได้ เช่น [`hmi-ai-cough-monitor`](https://ide.bentoedge.com/?example=hmi-ai-cough-monitor)

## 2. จังหวะ 3 ชั่วโมง (โค้ชกับนักกีฬา)
| เวลา | ช่วง | ใครทำอะไร |
|---|---|---|
| 0:00 | ดูคลิปเพื่อนและโค้ชสุ่มถามสด | เปิดคลิปลงมือของคาบ 12 สัก 2 คลิป โค้ชถาม "ตอนนี้ MVP ขาดชิ้นไหน" (ด่าน 0) |
| 0:10 | ปูพื้นก่อนลงมือ 4 ภาพ ภาพละราว 4 นาที (โค้ชทำ 1 นาที ผู้เรียนลอง 3 นาที) ภาพ 4 มีทดสอบสด 10 นาที | ① MVP ครบทั้งสาย: ชี้สายโซ่ I/O ไป Eva Kit ไป Scene ไป reTerminal และ Mobile App ผู้เรียนเปิดแอปของคาบ 12 ดูป้ายหัวแอป แล้วอ่านเช็กลิสต์ 6 ข้อ ติ๊กในใจว่าขาดข้อไหน ② ไล่จากต้นทาง: ใน BENTO IDE เปิด [`hmi-security-scene-basic`](https://ide.bentoedge.com/?example=hmi-security-scene-basic) (หรือจอพื้นฐานของสายตัวเอง) กด Program to Device ลง Eva Kit แล้วที่จอ Eva Kit อ่านป้ายมุมซ้ายล่างว่า SIM หรือ LIVE เหมือนคาบ 9 (บอร์ดมีปัญหา: กด Run on Emulator) ③ ยืนยัน N รอบ: ผู้เรียนเปิดไฟล์ Eva ของตัวเอง หาบรรทัดที่จะใส่ตัวนับ แล้วคิดว่าจะตั้ง N เท่าไร (ป้ายสองใบ `aiot-s12-02-confirm-n` ดูมาแล้วในคาบ 4) ④ ทดสอบกับผู้ใช้: โค้ชให้อาสาสมัครลอง [`hmi-logistics-scene-basic`](https://ide.bentoedge.com/?example=hmi-logistics-scene-basic) ผู้เรียนทายก่อนว่าเขาจะลังเลตรงไหน ดูสด 10 นาที แล้วจดว่าตรงไหนลังเลหรือแตะผิด วิดีโอ 3 คลิป ดูเป็นการบ้าน |
| 0:35 | ลงมือ: กิจกรรม 1, 2 และ 3 ตามลำดับ | สปรินต์ให้ครบระดับ 1, กันเตือนผิด และเขียนสคริปต์ทดสอบ (พัก 10 นาทีตอน 1:40) |
| 1:50 | ลงมือ: กิจกรรม 4 | จับคู่ต่างสายทดสอบกันคนละ 15 นาที (กลุ่มสามคน คนละ 10 นาที) |
| 2:20 | งานรวม | แก้ 1 จุดจากผลทดสอบ แล้วให้ผู้ทดสอบลองงานเดิมอีกรอบ |
| 2:45 | สรุปท้ายคาบ | บันทึกระดับ ความมั่นใจ สถานะ 3 บรรทัด และสิ่งที่ผู้ใช้สอนเรา |

## 3. เตรียมสนาม (ทำก่อนเริ่มกิจกรรม)
- [ ] Scene ตั้งระบบของสายเราแล้ว

  ทำตามกิจกรรม 1 ขั้น 14, 15, 17 และ 18 (เลขในภาพคือเลขขั้นของกิจกรรม 1)

  **ขั้น 14** ใน **BENTO Scene** แถบบน กด **เปลี่ยนระบบ**

  <img src="../../slides/img/steps/s13/s13-a1-14.webp" alt="ภาพขั้น 14: Scene ปุ่มเปลี่ยนระบบ (เลข 14)" width="720">

  *เลข 14 = Scene ปุ่มเปลี่ยนระบบ*

  **ขั้น 15** ใน **BENTO Scene** กล่อง **เลือกระบบ** กดชื่อระบบของสายเรา (ตารางชื่อระบบใต้ขั้นนี้)

  <img src="../../slides/img/steps/s13/s13-a1-15.webp" alt="ภาพขั้น 15: Scene รายการเลือกระบบ แถวศูนย์กระจายสินค้าห้องเย็น (เลข 15)" width="720">

  *เลข 15 = Scene รายการเลือกระบบ แถวศูนย์กระจายสินค้าห้องเย็น*

  > **ชื่อระบบของแต่ละสาย** ห้องเย็น: ศูนย์กระจายสินค้าห้องเย็น · รักษาความปลอดภัย: ระบบความปลอดภัยโรงงานในนิคม EEC · โรงงาน: สายการผลิตบรรจุขวด PET · อาคาร: สำนักงาน ชั้น 7 · พลังงาน: บ้านโซลาร์และแบตเตอรี่ · ร้าน: ร้านกาแฟสาขา · ฟาร์ม: ฟาร์มผัก · การแพทย์: หอผู้ป่วยวิกฤตอายุรกรรม 8 เตียง

  **ขั้น 17** ใน **BENTO Scene** แผงซ้าย **ต่อบอร์ด** กด **▸ วิธีต่อบอร์ดใหม่** (เฉพาะตอนพับอยู่)

  <img src="../../slides/img/steps/s13/s13-a1-17.webp" alt="ภาพขั้น 17: Scene แผงต่อบอร์ด หัวข้อวิธีต่อบอร์ดใหม่ (เลข 17)" width="720">

  *เลข 17 = Scene แผงต่อบอร์ด หัวข้อวิธีต่อบอร์ดใหม่*

  **ขั้น 18** ใน **BENTO Scene** แผงซ้าย อ่านช่อง **คำนำหน้าหัวข้อ** จดไว้ คือ PREFIX ของเรา

  <img src="../../slides/img/steps/s13/s13-a1-18.webp" alt="ภาพขั้น 18: Scene ช่องคำนำหน้าหัวข้อ (เลข 18)" width="720">

  *เลข 18 = Scene ช่องคำนำหน้าหัวข้อ (ระบบตัวอย่าง ขึ้น tiny/)*

- [ ] มีไฟล์ Eva ของเรา (`s11_eva_field_node.py` ที่แก้แล้ว) และไฟล์ reTerminal ของเรา (จอฐาน + `s11_reterminal_eva_link.py`) จากคาบ 11 วาง 5 บรรทัดจากแผงต่อบอร์ดแล้ว
- [ ] แอปของคาบ 12 เปิดโหมด scene ค้างไว้บนโน้ตบุ๊ก Scene
- [ ] เซฟสำเนาไฟล์ที่รันได้ล่าสุดของทุกชิ้น (`v_ok`) ก่อนแก้อะไรวันนี้
- [ ] หัวไฟล์มีบรรทัด "ของที่ฉันทำเอง" ตามแบบใน [โจทย์ MVP ข้อ 5](../../project/MVP_BRIEF_th.md)
- [ ] เปิด [สคริปต์ทดสอบกับผู้ใช้](../../project/USER_TEST_SCRIPT_th.md) และ [ใบงาน DT ขั้น 5](../../design-thinking/dt-5-test_th.md)
- [ ] นัดคนหน้างานจริงไว้แล้ว ถ้าจะทดสอบนอกห้อง (โทรวิดีโอได้)
- [ ] reTerminal และ Eva Kit อยู่ Wi-Fi วงเดียวกับโน้ตบุ๊ก Scene แชร์แล้ว reTerminal จับคู่แล้ว (คาบ 9) ใน **BENTO Scene** ป้ายใต้แถบบนเขียน **แชร์แล้ว** Eva Kit จับคู่แล้ว (คาบ 11) และแอปคาบ 12 ขึ้นป้าย **ส่งต่อให้ reTerminal: เปิด**

## 4. กิจกรรมของวันนี้ (ทำคนเดียวได้ทุกกิจกรรม)
กิจกรรมที่ผ่านคือระดับของวันนี้ (0–5) จดไว้ตอนสรุปท้ายคาบ ติดเกิน 5 นาที ดูหัวข้อ "ติดขัด?" ท้ายใบงานฉบับเว็บ แล้วค่อยเรียกโค้ช ทุกกิจกรรมทำตามจังหวะ ทาย รัน อ่าน แก้ 1 จุด แล้วทำเอง

### ด่านของคาบ (โค้ชติ๊ก)
- [ ] **ด่าน 0** บอกโค้ชได้ว่า MVP ของเราตอนนี้ขาดชิ้นไหน และจะต่อให้เสร็จอย่างไร (ต้นคาบ)
- [ ] **ด่าน 1** แถว `…/telemetry` ของเราขึ้นในแผงข้อความ MQTT ช่อง **ที่มา** เป็น **บอร์ด** และการ์ดภารกิจของสายสรุปผลแล้ว (กิจกรรม 1)
- [ ] **ด่าน 2** สาธิต 2 กรณี ค่าเกินวูบเดียวไม่เตือน ค่าเกินต่อเนื่องเตือน แล้วตอบเป็นตัวเลขว่าเตือนช้าลงกี่วินาที (กิจกรรม 2)
- [ ] **ด่าน 3** ใบงาน `dt-5-test_th.md` มีผลครบ 3 งาน คำพูดของผู้ทดสอบอย่างน้อย 2 ประโยค และงานที่แก้แล้ว รอบ 2 สำเร็จหรือเร็วขึ้น (กิจกรรม 4 และงานรวม)

  <img src="../../slides/img/steps/s11/s11-live-4-mqtt-source-column.webp" alt="แผงข้อความ MQTT เลข 1 หัวคอลัมน์ที่มา เลข 2 แถวที่ที่มาเป็นบอร์ด เลข 3 แถวที่ Scene สร้างเอง" width="720">

  *ภาพจากคาบ 11 หัวข้อของเราจะต่างออกไป ① คอลัมน์ **ที่มา** ② แถวที่บอร์ดส่งขึ้น **บอร์ด** (แบบนี้คือผ่านด่าน 1) ③ แถวที่ Scene สร้างเองขึ้น **Scene** กับป้าย **จำลอง***


**เช็กลิสต์ระดับ 1 ทั้ง 6 ข้อ** (จาก [โจทย์ MVP](../../project/MVP_BRIEF_th.md)) ติ๊กเองระหว่างคาบ:
- [ ] ① ครบ 4 ชิ้น ข้อมูลวิ่ง 1 เส้นทาง (กิจกรรม 1 ขั้น 1–41)
- [ ] ② คำสั่งกลับ 1 คำสั่ง (กิจกรรม 1 ขั้น 42–44 บนบอร์ดจริง บอร์ดมีปัญหาใช้ `?mode=demo` ในขั้น 37)
- [ ] ③ client id และชื่อบอร์ดไม่ซ้ำ (กิจกรรม 1 ขั้น 19)
- [ ] ④ ไม่มี Scene จอยังรันโหมด SIM (กิจกรรม 1 ขั้น 35 ป้ายมุมซ้ายล่าง)
- [ ] ⑤ ของที่ฉันทำเองอย่างน้อย 3 อย่าง (กิจกรรม 2 กับงานรวมนับได้ 2 อย่าง)
- [ ] ⑥ หลักฐาน Design Thinking ครบ (กิจกรรม 3–4 ใบงาน dt-5)

ข้อไหนยังไม่ผ่าน โค้ชเขียน "ไปต่อ 1 ข้อ" ให้หนึ่งบรรทัด แฟ้มหลักฐานของคาบนี้มี 3 ชิ้น: ภาพการ์ดภารกิจที่สรุปผล ใบงาน dt-5 ที่จดแล้ว (ใช้บทบาท ไม่ใส่ชื่อ) และภาพจอก่อนกับหลังแก้ 1 จุด ถ้ามีโค้ดส่วนที่ไม่ได้เขียนเอง ชี้ให้โค้ชดูได้ว่า 3 บรรทัดสำคัญทำอะไร

### คำศัพท์ 5 คำ
| คำ | ความหมาย |
|---|---|
| MVP ระดับ 1 | ค่าเดียวกันผ่านครบ 4 ชิ้น และสั่งกลับได้ 1 คำสั่ง |
| ยืนยัน N รอบ | ค่าต้องเกินติดกัน N ครั้งจึงเตือน ค่าวูบครั้งเดียวไม่นับ |
| จุดพังแรก | ชิ้นแรกนับจากต้นทางที่ค่าไม่มาถึง แก้ตรงนี้ก่อน ชิ้นหลังจากนั้นยังไม่ต้องดู |
| สคริปต์ทดสอบ | งาน 3 งานที่ยื่นให้ผู้ใช้ทีละงาน เขียนด้วยคำของผู้ใช้ |
| บันทึกเหตุการณ์ | แถบบนจอที่บอกเวลาและเหตุ ผู้ใช้ย้อนดูได้ว่าอะไรเกิดก่อนหลัง |

### กิจกรรม 1 เช็กลิสต์ระดับ 1: ค่าเดียวกันครบ 4 ชิ้น
- **เป้า:** ข้อมูลผ่านครบ 4 ชิ้นอย่างน้อย 1 เส้นทาง และส่งคำสั่งกลับได้ 1 คำสั่ง
- **ก่อนเริ่ม:** Scene เปิดอยู่ มีไฟล์ Eva ของเรา (`s11_eva_field_node.py` ที่แก้แล้ว) และไฟล์ reTerminal ของเรา (จอฐาน + `s11_reterminal_eva_link.py`) จากคาบ 11
- **ทาย:** แถวของเราจะขึ้นต้นด้วยอะไร และช่อง **ที่มา** จะเขียนว่าอะไร
- **ดูโครง (ไม่บังคับ):** [`aiot-s12-06-sense-decide-act-report`](https://ide.bentoedge.com/?example=aiot-s12-06-sense-decide-act-report&board=ifx.psoc_edge_e84.eval_epc2) แสดงโครง วัด ตัดสิน สั่ง รายงาน ในไฟล์เดียว ไม่ต่อ Scene

  <img src="../../slides/img/ex/aiot-s12-06-sense-decide-act-report.webp" alt="จอตัวอย่างวัด ตัดสิน สั่ง รายงาน อุณหภูมิจำลองและสถานะพัดลม" width="640">

  *แถบบนบอกขั้น 1 วัด 2 ตัดสิน 3 สั่ง 4 รายงาน ภาพจาก BENTO Emulator*

- **ทำ:**

  **ต่อ Eva Kit** (บอร์ดมีปัญหา: ข้ามขั้น 5–8 แล้วกด **▶ Run on Emulator** แทนขั้น 9–11)

  **ขั้น 1** ใน **BENTO IDE** แถบบน กด **Welcome**

  <img src="../../slides/img/steps/s13/s13-a1-01.webp" alt="ภาพขั้น 1: BENTO IDE แถบบน ปุ่ม Welcome (เลข 1)" width="720">

  *เลข 1 = BENTO IDE แถบบน ปุ่ม Welcome*

  **ขั้น 2** ใน **BENTO IDE** หน้า Welcome กดการ์ด **PSoC Edge Eval Kit** (หน้าต่างยังค้าง กด ✕)

  <img src="../../slides/img/steps/s13/s13-a1-02.webp" alt="ภาพขั้น 2: หน้า Welcome การ์ด PSoC Edge Eval Kit (เลข 2)" width="720">

  *เลข 2 = หน้า Welcome การ์ด PSoC Edge Eval Kit*

  **ขั้น 3** ใน **BENTO IDE** คลิกในช่องโค้ด แล้วกด Ctrl+A (Mac ⌘A) ตามด้วย Delete ให้ช่องว่าง

  <img src="../../slides/img/steps/s13/s13-a1-03.webp" alt="ภาพขั้น 3: BENTO IDE เลือกโค้ดทั้งหมดก่อนลบ (เลข 3)" width="720">

  *เลข 3 = BENTO IDE เลือกโค้ดทั้งหมดก่อนลบ*

  **ขั้น 4** บนโน้ตบุ๊ก ลากไฟล์ Eva ของเรา (`main.py` ที่ Download .py ไว้ หรือ `s11_eva_field_node.py`) จากโฟลเดอร์ Downloads มาวางในช่องโค้ดที่ว่าง ตรวจ: บรรทัด 1 ขึ้นต้น `BROKER =` และมี `PREFIX` บรรทัดเดียว หัวไฟล์มีชื่อ `s11_eva_field_node.py`

  <img src="../../slides/img/steps/s13/s13-a1-04.webp" alt="ภาพขั้น 4: ช่องโค้ดว่าง ที่วางไฟล์ (เลข 4)" width="720">

  *เลข 4 = ช่องโค้ดว่าง ที่วางไฟล์*

  <img src="../../slides/img/steps/s13/s13-a1-04-b.webp" alt="ภาพขั้น 4: ไฟล์ Eva หลังวาง บรรทัด 1 BROKER (เลข 4)" width="720">

  *เลข 4 = ไฟล์ Eva หลังวาง บรรทัด 1 BROKER*

  > **หาไฟล์ Eva ของเราไม่เจอ:** ใน **Chrome** เปิด [`s11_eva_field_node.py`](https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/examples/s11_eva_field_node.py) กดปุ่ม **Copy raw file** วางในช่องโค้ดที่ว่าง แล้ววาง 5 บรรทัดจาก Scene ทับบรรทัด 1–6 (วิธีอยู่ที่ "ชิ้นไหนยังไม่ขึ้น" ในกิจกรรม 1)

  > **เช็กก่อนต่อบอร์ด:** ที่จอบอร์ด หน้า Home › การ์ด **BENTO Playground** ถ้ายังมีโปรแกรมเก่ารันอยู่ ให้ลบก่อน
  > - กดปุ่มถังขยะที่แถวบนของหน้า (ถ้าขึ้น **Tap again** ให้กดซ้ำ)
  > - ถ้าโปรแกรมเต็มจอ ให้แตะมุมซ้ายบนของจอ › **Delete** › **Tap again**
  >
  > บอร์ดจะเริ่มใหม่เอง ถ้าข้ามขั้นนี้ TERMINAL จะขึ้น `[MQTT] Connecting to …` เองทั้งที่ยังไม่ได้รันอะไร

  **ขั้น 5** ที่บอร์ด **Eva Kit** เสียบสาย USB เข้าช่อง **KitProg3** (ภาพจาก KIT_PSE84_EVAL user guide ของ Infineon)

  <img src="../../slides/img/steps/s13/s13-a1-05.webp" alt="ภาพขั้น 5: บอร์ด Eva Kit ช่อง USB KitProg3 มุมซ้ายบน (เลข 5)" width="720">

  *เลข 5 = บอร์ด Eva Kit ช่อง USB KitProg3 มุมซ้ายบน*

  **ขั้น 6** ใน **BENTO IDE** มุมขวาบน กด **Connect** (ต่อค้างอยู่แล้ว ข้าม 3 ขั้นนี้ได้)

  <img src="../../slides/img/steps/s13/s13-a1-06.webp" alt="ภาพขั้น 6: BENTO IDE ปุ่ม Connect (เลข 6)" width="720">

  *เลข 6 = BENTO IDE ปุ่ม Connect*

  **ขั้น 7** ใน **Chrome** กล่องที่เด้งขึ้น เลือก **KitProg3 CMSIS-DAP**

  <img src="../../slides/img/steps/s13/s13-a1-07.webp" alt="ภาพขั้น 7: กล่องเลือกพอร์ตของ Chrome แถว KitProg3 CMSIS-DAP (เลข 7)" width="720">

  *เลข 7 = กล่องเลือกพอร์ตของ Chrome แถว KitProg3 CMSIS-DAP*

  **ขั้น 8** ใน **Chrome** กล่องเดิม กด **Connect**

  <img src="../../slides/img/steps/s13/s13-a1-08.webp" alt="ภาพขั้น 8: กล่องเลือกพอร์ต ปุ่ม Connect (เลข 8)" width="720">

  *เลข 8 = กล่องเลือกพอร์ต ปุ่ม Connect*

  **ขั้น 9** ใน **BENTO IDE** แถบบน กด **Program to Device**

  <img src="../../slides/img/steps/s13/s13-a1-09.webp" alt="ภาพขั้น 9: BENTO IDE ปุ่ม Program to Device (เลข 9)" width="720">

  *เลข 9 = BENTO IDE ปุ่ม Program to Device*

  **ขั้น 10** ใน **BENTO IDE** กล่อง **Replace … on the board?** กด **Replace** (ไม่ขึ้นกล่อง ข้ามได้)

  <img src="../../slides/img/steps/s13/s13-a1-10.webp" alt="ภาพขั้น 10: กล่อง Replace on the board ปุ่ม Replace (เลข 10)" width="720">

  *เลข 10 = กล่อง Replace on the board ปุ่ม Replace*

  **ขั้น 11** ใน **BENTO IDE** กล่อง **Upload Successful** กด **OK**

  <img src="../../slides/img/steps/s13/s13-a1-11.webp" alt="ภาพขั้น 11: กล่อง Upload Successful ปุ่ม OK (เลข 11)" width="720">

  *เลข 11 = กล่อง Upload Successful ปุ่ม OK*

  **ขั้น 12** ที่จอ **Eva Kit** รอป้ายเป็น **LIVE**

  <img src="../../slides/img/steps/s13/s13-a1-12.webp" alt="ภาพขั้น 12: จอ Eva ป้าย LIVE มุมขวาบน ถ่ายจาก Emulator (เลข 12)" width="720">

  *เลข 12 = จอ Eva ป้าย LIVE มุมขวาบน ถ่ายจาก Emulator (จอจาก Emulator)*

  **หาข้อความของเราใน Scene**

  **ขั้น 13** สลับไปหน้าต่าง **BENTO Scene**

  <img src="../../slides/img/steps/s13/s13-a1-13.webp" alt="ภาพขั้น 13: หน้าต่าง BENTO Scene (เลข 13)" width="720">

  *เลข 13 = หน้าต่าง BENTO Scene*

  **ขั้น 14** ใน **BENTO Scene** แถบบน กด **เปลี่ยนระบบ**

  <img src="../../slides/img/steps/s13/s13-a1-14.webp" alt="ภาพขั้น 14: Scene ปุ่มเปลี่ยนระบบ (เลข 14)" width="720">

  *เลข 14 = Scene ปุ่มเปลี่ยนระบบ*

  **ขั้น 15** ใน **BENTO Scene** กล่อง **เลือกระบบ** กดชื่อระบบของสายเรา (ตารางชื่อระบบใต้ขั้นนี้)

  <img src="../../slides/img/steps/s13/s13-a1-15.webp" alt="ภาพขั้น 15: Scene รายการเลือกระบบ แถวศูนย์กระจายสินค้าห้องเย็น (เลข 15)" width="720">

  *เลข 15 = Scene รายการเลือกระบบ แถวศูนย์กระจายสินค้าห้องเย็น*

  > **ชื่อระบบของแต่ละสาย** ห้องเย็น: ศูนย์กระจายสินค้าห้องเย็น · รักษาความปลอดภัย: ระบบความปลอดภัยโรงงานในนิคม EEC · โรงงาน: สายการผลิตบรรจุขวด PET · อาคาร: สำนักงาน ชั้น 7 · พลังงาน: บ้านโซลาร์และแบตเตอรี่ · ร้าน: ร้านกาแฟสาขา · ฟาร์ม: ฟาร์มผัก · การแพทย์: หอผู้ป่วยวิกฤตอายุรกรรม 8 เตียง

  **ขั้น 16** ใน **BENTO Scene** แถบบน กดสวิตช์ **แผงช่าง**

  <img src="../../slides/img/steps/s13/s13-a1-16.webp" alt="ภาพขั้น 16: Scene ปุ่มแผงช่าง (เลข 16)" width="720">

  *เลข 16 = Scene ปุ่มแผงช่าง*

  **ขั้น 17** ใน **BENTO Scene** แผงซ้าย **ต่อบอร์ด** กด **▸ วิธีต่อบอร์ดใหม่** (เฉพาะตอนพับอยู่)

  <img src="../../slides/img/steps/s13/s13-a1-17.webp" alt="ภาพขั้น 17: Scene แผงต่อบอร์ด หัวข้อวิธีต่อบอร์ดใหม่ (เลข 17)" width="720">

  *เลข 17 = Scene แผงต่อบอร์ด หัวข้อวิธีต่อบอร์ดใหม่*

  **ขั้น 18** ใน **BENTO Scene** แผงซ้าย อ่านช่อง **คำนำหน้าหัวข้อ** จดไว้ คือ PREFIX ของเรา

  <img src="../../slides/img/steps/s13/s13-a1-18.webp" alt="ภาพขั้น 18: Scene ช่องคำนำหน้าหัวข้อ (เลข 18)" width="720">

  *เลข 18 = Scene ช่องคำนำหน้าหัวข้อ (ระบบตัวอย่าง ขึ้น tiny/)*

  **ขั้น 19** ใน **BENTO Scene** แผงซ้าย ใต้ **บอร์ด** ต้องมีชื่อ Eva ของเรา 1 แถว

  <img src="../../slides/img/steps/s13/s13-a1-19.webp" alt="ภาพขั้น 19: Scene หัวข้อบอร์ด แถวบอร์ดที่ต่อแล้ว (เลข 19)" width="720">

  *เลข 19 = Scene หัวข้อบอร์ด แถวบอร์ดที่ต่อแล้ว*

  **ขั้น 20** ใน **BENTO Scene** แผง **ข้อความ MQTT** ฝั่ง **ที่เน้นดู** กด **+ หัวข้อ**

  <img src="../../slides/img/steps/s13/s13-a1-20.webp" alt="ภาพขั้น 20: Scene แผงข้อความ MQTT ปุ่ม + หัวข้อ (เลข 20)" width="720">

  *เลข 20 = Scene แผงข้อความ MQTT ปุ่ม + หัวข้อ*

  **ขั้น 21** ใน **BENTO Scene** ช่อง **กรองหัวข้อ** พิมพ์ PREFIX ที่จดไว้ แล้วกด Enter

  <img src="../../slides/img/steps/s13/s13-a1-21.webp" alt="ภาพขั้น 21: Scene ช่องกรองหัวข้อ (เลข 21)" width="720">

  *เลข 21 = Scene ช่องกรองหัวข้อ*

  ควรเห็นแถว `…/telemetry` ช่อง **ที่มา** เป็น **บอร์ด** (ใช้ Emulator ชื่อบอร์ดจะลงท้าย `127.0.0.1`)

  **ต่อ reTerminal** (บอร์ดมีปัญหา: กด **▶ Run on Emulator** แทนขั้น 26–34)

  > reTerminal ยังไม่เคยจับคู่กับ Scene (คนละเรื่องกับ PIN ของ IDE): ทำหัวข้อ "จับคู่ reTerminal กับ BENTO Scene" ก่อน
>
  > PIN มี 2 ตัวไม่เหมือนกัน PIN ในกล่องของ IDE หมดอายุใน 2 นาที ส่วน BENTO PIN เป็นของเจ้าของบอร์ด ต้องได้จากโค้ช ไม่จดลงใบงาน

  **ขั้น 22** ใน **BENTO IDE** แถบบน กด **Welcome**

  <img src="../../slides/img/steps/s13/s13-a1-22.webp" alt="ภาพขั้น 22: BENTO IDE แถบบน ปุ่ม Welcome (เลข 22)" width="720">

  *เลข 22 = BENTO IDE แถบบน ปุ่ม Welcome*

  **ขั้น 23** ใน **BENTO IDE** หน้า Welcome กดการ์ด **BENTO RPi (reTerminal)**

  <img src="../../slides/img/steps/s13/s13-a1-23.webp" alt="ภาพขั้น 23: หน้า Welcome การ์ด BENTO RPi reTerminal (เลข 23)" width="720">

  *เลข 23 = หน้า Welcome การ์ด BENTO RPi reTerminal*

  **ขั้น 24** ใน **BENTO IDE** คลิกในช่องโค้ด แล้วกด Ctrl+A (Mac ⌘A) ตามด้วย Delete ให้ช่องว่าง

  <img src="../../slides/img/steps/s13/s13-a1-24.webp" alt="ภาพขั้น 24: BENTO IDE เลือกโค้ดทั้งหมดก่อนลบ (เลข 24)" width="720">

  *เลข 24 = BENTO IDE เลือกโค้ดทั้งหมดก่อนลบ*

  **ขั้น 25** บนโน้ตบุ๊ก ลากไฟล์ reTerminal ของเรา (จอฐาน + `s11_reterminal_eva_link.py` ที่ Download .py ไว้) มาวางในช่องโค้ดที่ว่าง ตรวจ: บรรทัด 1 ขึ้นต้น `BROKER =` และมี `PREFIX` บรรทัดเดียว

  <img src="../../slides/img/steps/s13/s13-a1-25.webp" alt="ภาพขั้น 25: ช่องโค้ดว่างของ reTerminal ที่วางไฟล์ (เลข 25)" width="720">

  *เลข 25 = ช่องโค้ดว่างของ reTerminal ที่วางไฟล์*

  <img src="../../slides/img/steps/s13/s13-a1-25-b.webp" alt="ภาพขั้น 25: ไฟล์ reTerminal หลังวาง บรรทัด 1 BROKER (เลข 25)" width="720">

  *เลข 25 = ไฟล์ reTerminal หลังวาง บรรทัด 1 BROKER*

  **ขั้น 26** ใน **BENTO IDE** แถบบน กด **Program to Device** กล่อง **Program your BENTO RPi** ไม่เด้ง ข้ามไปขั้น 34

  <img src="../../slides/img/steps/s13/s13-a1-26.webp" alt="ภาพขั้น 26: BENTO IDE ปุ่ม Program to Device (เลข 26)" width="720">

  *เลข 26 = BENTO IDE ปุ่ม Program to Device*

  **ขั้น 27** ที่จอ **reTerminal** หน้าหลัก กด **Settings** (PIN หมดอายุใน 2 นาที ทำต่อเลย)

  <img src="../../slides/img/steps/s13/s13-a1-27.webp" alt="ภาพขั้น 27: หน้าหลัก reTerminal ไอคอน Settings (เลข 27)" width="720">

  *เลข 27 = หน้าหลัก reTerminal ไอคอน Settings*

  **ขั้น 28** ที่จอ **reTerminal** แผงซ้าย กด **BENTO IDE**

  <img src="../../slides/img/steps/s13/s13-a1-28.webp" alt="ภาพขั้น 28: จอ reTerminal หน้า Settings แถว BENTO IDE (เลข 28)" width="720">

  *เลข 28 = จอ reTerminal หน้า Settings แถว BENTO IDE*

  **ขั้น 29** ใน **BENTO IDE** อ่าน PIN กลางกล่อง **Program your BENTO RPi**

  <img src="../../slides/img/steps/s13/s13-a1-29.webp" alt="ภาพขั้น 29: การ์ดใน IDE ตำแหน่ง PIN ที่ปิดไว้ (เลข 29)" width="720">

  *เลข 29 = การ์ดใน IDE ตำแหน่ง PIN ที่ปิดไว้*

  **ขั้น 30** ที่จอ **reTerminal** พิมพ์ PIN นั้นในช่อง **PIN from BENTO IDE** ด้วยแป้นตัวเลขด้านขวา

  <img src="../../slides/img/steps/s13/s13-a1-30.webp" alt="ภาพขั้น 30: จอ reTerminal ช่องใส่ PIN (เลข 30)" width="720">

  *เลข 30 = จอ reTerminal ช่องใส่ PIN*

  **ขั้น 31** ที่จอ **reTerminal** กล่อง **Enter your BENTO PIN** เจ้าของบอร์ดพิมพ์ BENTO PIN ของตัวเอง

  <img src="../../slides/img/steps/s13/s13-a1-31.webp" alt="ภาพขั้น 31: จอ reTerminal กล่อง Enter your BENTO PIN (เลข 31)" width="720">

  *เลข 31 = จอ reTerminal กล่อง Enter your BENTO PIN*

  **ขั้น 32** ที่จอ **reTerminal** กล่องเดิม กด **OK**

  <img src="../../slides/img/steps/s13/s13-a1-32.webp" alt="ภาพขั้น 32: กล่อง Enter your BENTO PIN ปุ่ม OK (เลข 32)" width="720">

  *เลข 32 = กล่อง Enter your BENTO PIN ปุ่ม OK*

  **ขั้น 33** ใน **BENTO IDE** กล่อง **Is this your board?** กด **Yes**

  <img src="../../slides/img/steps/s13/s13-a1-33.webp" alt="ภาพขั้น 33: กล่อง Is this your board ปุ่ม Yes (เลข 33)" width="720">

  *เลข 33 = กล่อง Is this your board ปุ่ม Yes*

  **ขั้น 34** ใน **BENTO IDE** กล่อง **Upload Successful** กด **OK** (reTerminal ไม่มีกล่อง Replace)

  <img src="../../slides/img/steps/s13/s13-a1-34.webp" alt="ภาพขั้น 34: กล่อง Upload Successful ปุ่ม OK (เลข 34)" width="720">

  *เลข 34 = กล่อง Upload Successful ปุ่ม OK*

  **ขั้น 35** ที่จอ **reTerminal** อ่านป้ายมุมซ้ายล่าง (SIM หรือ LIVE) และแถว **OK WARN ALARM**

  <img src="../../slides/img/steps/s13/s13-a1-35.webp" alt="ภาพขั้น 35: จอ reTerminal จริง ป้ายและแถว OK WARN ALARM (เลข 35)" width="720">

  *เลข 35 = จอ reTerminal จริง ป้ายและแถว OK WARN ALARM*

  **แอปและคำสั่งกลับ** (บอร์ดมีปัญหา: ในขั้น 37 เปิด `?mode=demo` รอแถบแดง กด **รับทราบเตือน** แล้ว **ตกลง** บอร์ดทดลองในแอปเป็นคนตอบ)

  **ขั้น 36** ใน **Chrome** บนโน้ตบุ๊ก Scene กด **+** เปิดแท็บใหม่ (แท็บ BENTO IDE เปิดค้างไว้)

  <img src="../../slides/img/steps/s13/s13-a1-36.webp" alt="ภาพขั้น 36: แถบแท็บของ Chrome ปุ่ม + แท็บใหม่ (เลข 36)" width="720">

  *เลข 36 = แถบแท็บของ Chrome ปุ่ม + แท็บใหม่*

  **ขั้น 37** ใน **Chrome** แท็บใหม่ พิมพ์ `http://localhost:8000/?mode=scene` ในช่องที่อยู่ แล้ว Enter (หน้าไม่ขึ้น: ในเทอร์มินัลที่โฟลเดอร์ my-app พิมพ์ `py -m http.server 8000` (Mac ใช้ `python3` แทน `py`) แล้วโหลดหน้าใหม่)

  <img src="../../slides/img/steps/s13/s13-a1-37.webp" alt="ภาพขั้น 37: ช่องที่อยู่ของ Chrome พิมพ์ที่อยู่แอป (เลข 37)" width="720">

  *เลข 37 = ช่องที่อยู่ของ Chrome พิมพ์ที่อยู่แอป*

  **ขั้น 38** ในแอป ตรวจป้าย **ต่อแล้ว** และ **ส่งต่อให้ reTerminal: เปิด** แล้วเทียบค่ากับจอ

  <img src="../../slides/img/steps/s13/s13-a1-38.webp" alt="ภาพขั้น 38: หัวแอป ป้ายการเชื่อมต่อ ต่อแล้ว (เลข 38)" width="720">

  *เลข 38 = หัวแอป ป้ายการเชื่อมต่อ ต่อแล้ว*

  <img src="../../slides/img/steps/s13/s13-a1-38-b.webp" alt="ภาพขั้น 38: หัวแอป ป้ายส่งต่อให้ reTerminal (เลข 38)" width="720">

  *เลข 38 = หัวแอป ป้ายส่งต่อให้ reTerminal*

  **ขั้น 39** ใน **Chrome** กด **×** บนแท็บแอป **หน้างานของฉัน** (ไม่ใช่แท็บ BENTO IDE) ปิดเฉพาะแท็บแอป

  <img src="../../slides/img/steps/s13/s13-a1-39.webp" alt="ภาพขั้น 39: แถบแท็บของ Chrome แท็บแอป (เลข 39)" width="720">

  *เลข 39 = แถบแท็บของ Chrome แท็บแอป*

  <img src="../../slides/img/steps/s13/s13-a1-39-b.webp" alt="ภาพขั้น 39: ปุ่ม × บนแท็บแอป ภาพขยาย (เลข 39)" width="720">

  *เลข 39 = ปุ่ม × บนแท็บแอป ภาพขยาย*

  **ขั้น 40** ที่จอ **reTerminal** รอ 10 วินาที ต้องขึ้น **Eva: ข้อมูลขาด**

  <img src="../../slides/img/steps/s13/s13-a1-40.webp" alt="ภาพขั้น 40: จอ reTerminal ป้าย Eva: ข้อมูลขาด (เลข 40)" width="720">

  *เลข 40 = ป้าย Eva: ข้อมูลขาด บนจอ reTerminal (จาก Emulator)*

  **ขั้น 41** ใน **Chrome** กด Ctrl+Shift+T (Mac ⌘⇧T) แท็บแอปจะกลับมา

  <img src="../../slides/img/steps/s13/s13-a1-41.webp" alt="ภาพขั้น 41: หน้าแอปหลังเปิดแท็บกลับ (เลข 41)" width="720">

  *เลข 41 = หน้าแอปหลังเปิดแท็บกลับ*

  **ขั้น 42** ที่ **Eva Kit** หมุนลูกบิดถึงระดับอันตราย

  <img src="../../slides/img/steps/s13/s13-a1-42.webp" alt="ภาพขั้น 42: ลูกบิดบนแผง HW ของ Emulator ใช้แทนภาพบอร์ด (เลข 42)" width="720">

  *เลข 42 = ลูกบิดบนแผง HW ของ Emulator ใช้แทนภาพบอร์ด (ลูกบิดบน Emulator)*

  **ขั้น 43** ในแอป กด **รับทราบเตือน** (หรือกด F1 บน reTerminal)

  <img src="../../slides/img/steps/s13/s13-a1-43.webp" alt="ภาพขั้น 43: แอป ปุ่มรับทราบเตือน (เลข 43)" width="720">

  *เลข 43 = แอป ปุ่มรับทราบเตือน*

  **ขั้น 44** ในแอป กล่องยืนยัน กด **ตกลง** ใต้ปุ่มขึ้น "บอร์ดรับแล้ว คำสั่ง #n"

  <img src="../../slides/img/steps/s13/s13-a1-44.webp" alt="ภาพขั้น 44: กล่องยืนยันของแอป ปุ่มตกลง (เลข 44)" width="720">

  *เลข 44 = กล่องยืนยันของแอป ปุ่มตกลง (โหมดทดลอง)*

  **ชิ้นไหนยังไม่ขึ้น** ไล่จากต้นทางตามขั้น 1–21 ก่อน ยังต่อไม่ได้ ตั้ง `BROKER = ""` ในไฟล์ของชิ้นนั้นให้รันโหมด SIM ไปก่อน แล้วต่อกลับทีละชิ้นตามชุดนี้ (เริ่มนับขั้น 1 ใหม่ เหมือนในสไลด์):

  **ขั้น 1** ใน **BENTO Scene** แผงซ้าย **ต่อบอร์ด** กด **▸ วิธีต่อบอร์ดใหม่** (เฉพาะตอนพับอยู่)

  <img src="../../slides/img/steps/s13/s13-ch-01.webp" alt="ภาพขั้น 1: Scene แผงต่อบอร์ด หัวข้อวิธีต่อบอร์ดใหม่ (เลข 1)" width="720">

  *เลข 1 = Scene แผงต่อบอร์ด หัวข้อวิธีต่อบอร์ดใหม่*

  **ขั้น 2** ใน **BENTO Scene** เลื่อนแผงซ้ายลง กดไอคอน **คัดลอก** มุมขวาบนของกล่อง 5 บรรทัด

  <img src="../../slides/img/steps/s13/s13-ch-02.webp" alt="ภาพขั้น 2: Scene ไอคอนคัดลอกของกล่อง 5 บรรทัด (เลข 2)" width="720">

  *เลข 2 = Scene ไอคอนคัดลอกของกล่อง 5 บรรทัด*

  **ขั้น 3** สลับไปหน้าต่าง **BENTO IDE**

  <img src="../../slides/img/steps/s13/s13-ch-03.webp" alt="ภาพขั้น 3: หน้าต่าง BENTO IDE ก่อนวาง (เลข 3)" width="720">

  *เลข 3 = หน้าต่าง BENTO IDE ก่อนวาง (ภาพขั้น 3–6 มาจากคนละไฟล์ ดูเฉพาะตำแหน่ง)*

  **ขั้น 4** ใน **BENTO IDE** ช่องโค้ด ลากเลือกตั้งแต่บรรทัด 1 ถึงบรรทัด `PREFIX` (บรรทัด 1 เป็น `SCENE_IP` หรือ `BROKER` ก็ได้)

  <img src="../../slides/img/steps/s13/s13-ch-04.webp" alt="ภาพขั้น 4: BENTO IDE เลือกบรรทัด 1 ถึง 6 (เลข 4)" width="720">

  *เลข 4 = BENTO IDE เลือกบรรทัด 1 ถึง 6*

  **ขั้น 5** ใน **BENTO IDE** กด Ctrl+V (Mac ⌘V) วาง 5 บรรทัดจากแผง **ต่อบอร์ด** (ขั้น 2) ทับที่เลือกไว้ ตรวจ: บรรทัด 1 ขึ้นต้น `BROKER =` และมี `PREFIX` บรรทัดเดียว

  <img src="../../slides/img/steps/s13/s13-ch-05.webp" alt="ภาพขั้น 5: BENTO IDE หลังวาง 5 บรรทัด (เลข 5)" width="720">

  *เลข 5 = BENTO IDE หลังวาง 5 บรรทัด (ภาพเป็นระบบตัวอย่างจึงเห็น tiny/ ของเราเป็นคำนำหน้าของสาย)*

  **ขั้น 6** ใน **BENTO IDE** แถบบน กด **Program to Device**

  <img src="../../slides/img/steps/s13/s13-ch-06.webp" alt="ภาพขั้น 6: BENTO IDE ปุ่ม Program to Device (เลข 6)" width="720">

  *เลข 6 = BENTO IDE ปุ่ม Program to Device*

  **ขั้น 7** ใน **BENTO IDE** กล่อง **Replace … on the board?** กด **Replace** (ไม่ขึ้นกล่อง ข้ามได้ · reTerminal ไม่มีกล่องนี้)

  <img src="../../slides/img/steps/s13/s13-ch-07.webp" alt="ภาพขั้น 7: กล่อง Replace on the board ปุ่ม Replace (เลข 7)" width="720">

  *เลข 7 = กล่อง Replace on the board ปุ่ม Replace*

  **ขั้น 8** ใน **BENTO IDE** กล่อง **Upload Successful** กด **OK**

  <img src="../../slides/img/steps/s13/s13-ch-08.webp" alt="ภาพขั้น 8: กล่อง Upload Successful ปุ่ม OK (เลข 8)" width="720">

  *เลข 8 = กล่อง Upload Successful ปุ่ม OK*

  **ขั้น 9** ที่จอ **Eva Kit** อ่านป้ายสถานะ **SIM** หรือ **LIVE**

  <img src="../../slides/img/steps/s13/s13-ch-09.webp" alt="ภาพขั้น 9: จอ Eva ป้าย LIVE (เลข 9)" width="720">

  *เลข 9 = จอ Eva ป้าย LIVE (จอ Eva จาก Emulator)*

  | ชิ้น | เห็นอะไร | เห็นแล้ว |
  |---|---|---|
  | Eva Kit | ข้อความของเราใน **แผงข้อความ MQTT** ของ Scene มี topic ขึ้นต้นด้วย PREFIX (ไฟล์คาบ 11 ส่งทุก 5 วินาที) | ☐ |
  | Scene | ชื่อบอร์ดของเราขึ้นใต้หัวข้อ **บอร์ด** ในแผง **ต่อบอร์ด** ไม่ซ้ำกับเพื่อน | ☐ |
  | reTerminal | ค่าจาก Eva Kit บนจอ และป้ายเปลี่ยนเมื่อข้อมูลหาย | ☐ |
  | Mobile App | ค่าเดียวกับจอ และกดรับทราบจากแอปโหมด scene บนโน้ตบุ๊ก Scene แล้วบอร์ดตอบ | ☐ |

  **ให้ Scene ตัดสินภารกิจของสายเรา (ขั้นนี้ใช้ Emulator ที่ต่อ Scene)**

  **ขั้น 1** ใน **BENTO IDE** แถบบน กด **Examples**

  <img src="../../slides/img/steps/s13/s13-mi-01.webp" alt="ภาพขั้น 1: BENTO IDE ปุ่ม Examples (เลข 1)" width="720">

  *เลข 1 = BENTO IDE ปุ่ม Examples*

  **ขั้น 2** ใน **BENTO IDE** พิมพ์ชื่อจอของสาย (ตารางจอพื้นฐานด้านล่าง) ในช่องค้นหา

  <img src="../../slides/img/steps/s13/s13-mi-02.webp" alt="ภาพขั้น 2: BENTO IDE ช่องค้นหาตัวอย่าง (เลข 2)" width="720">

  *เลข 2 = BENTO IDE ช่องค้นหาตัวอย่าง*

  **ขั้น 3** ใน **BENTO IDE** กดการ์ดจอนั้น

  <img src="../../slides/img/steps/s13/s13-mi-03.webp" alt="ภาพขั้น 3: การ์ดตัวอย่างจอของสาย (เลข 3)" width="720">

  *เลข 3 = การ์ดตัวอย่างจอของสาย*

  **ขั้น 4** ใน **BENTO IDE** กด **Open in Python** (ถ้าขึ้นกล่อง **แทนที่โค้ดในตัวแก้ไข?** กดปุ่มม่วง **เปิด …**)

  <img src="../../slides/img/steps/s13/s13-mi-04.webp" alt="ภาพขั้น 4: ปุ่ม Open in Python (เลข 4)" width="720">

  *เลข 4 = ปุ่ม Open in Python*

  **ขั้น 5** สลับไปหน้าต่าง **BENTO Scene**

  <img src="../../slides/img/steps/s13/s13-mi-05.webp" alt="ภาพขั้น 5: หน้าต่าง BENTO Scene (เลข 5)" width="720">

  *เลข 5 = หน้าต่าง BENTO Scene*

  **ขั้น 6** ใน **BENTO Scene** จับคู่ BENTO IDE (จับคู่ครั้งเดียวต่อระบบ เปลี่ยนระบบต้องจับคู่ใหม่ · Scene ต้องเปิดระบบตรงกับตัวอย่าง): ตั้ง **เครื่องนี้เท่านั้น** › กด **จับคู่ BENTO IDE** › กด **คัดลอก** ที่แถว **IDE บนเครื่องนี้** (ขั้นเต็มอยู่ในคาบ 1 กิจกรรม 1)

  <img src="../../slides/img/course/s01-pair-scene.webp" alt="หน้าต่างจับคู่ BENTO IDE ของ Scene เลข 1 รหัส 9 ตัวกับเวลาที่ใช้ได้อีก เลข 2 คิวอาร์ เลข 3 รายการที่อยู่สำหรับคัดลอก แถวล่างสุดคือ IDE บนเครื่องนี้" width="420">

  *หน้าต่าง จับคู่ BENTO IDE ใน Scene*

  **ขั้น 7** สลับกลับไปหน้าต่าง **BENTO IDE**

  <img src="../../slides/img/steps/s13/s13-mi-08.webp" alt="ภาพขั้น 7: หน้าต่าง BENTO IDE ก่อนวาง (เลข 7)" width="720">

  *เลข 7 = หน้าต่าง BENTO IDE ก่อนวาง*

  **ขั้น 8** ใน **BENTO IDE** ปุ่ม **BENTO Scene** บนแถบเครื่องมือ › วางในช่อง **ข้อความ QR** › **จับคู่ · Pair**

  <img src="../../slides/img/course/s01-pair-ide.webp" alt="การ์ดเชื่อมต่อ BENTO Scene ใน IDE หลังจับคู่แล้ว เลข 1 ปุ่มตรวจการเชื่อมต่อ เลข 2 ชื่อ Scene ที่จับคู่และ PREFIX เลข 3 ปุ่มเปิดใน Scene" width="420">

  *การ์ด เชื่อมต่อ BENTO Scene หลังจับคู่แล้ว*

  **ขั้น 9** ใน **BENTO IDE** ดูบรรทัด 1 ยังเป็น `SCENE_IP = ""` ไม่ต้องแก้

  <img src="../../slides/img/steps/s13/s13-mi-09.webp" alt="ภาพขั้น 9: BENTO IDE บรรทัด 1 ถึง 6 เริ่มที่ SCENE_IP (เลข 9)" width="720">

  *เลข 9 = บรรทัดบนสุดของโค้ด (ภาพนี้ถ่ายตอนลากเลือกไว้ ไม่ต้องเลือก)*

  **ขั้น 10** ไม่ต้องวาง 5 บรรทัดจาก Scene IDE ใส่ที่อยู่และพอร์ตให้เองตอนกด **Run on Emulator** อย่าพิมพ์ IP หรือ `localhost` เอง

  **ขั้น 11** ใน **BENTO IDE** มุมขวาบนของช่องโค้ด กด **▶ Run on Emulator** <!-- emu-ok: Scene mode-1 teaching -->

  <img src="../../slides/img/steps/s13/s13-mi-11.webp" alt="ภาพขั้น 11: BENTO IDE ปุ่ม Run on Emulator (เลข 11)" width="720"> <!-- emu-ok: ภารกิจของสายตัดสินจาก Emulator ที่ต่อ Scene -->

  *เลข 11 = BENTO IDE ปุ่ม Run on Emulator* <!-- emu-ok: ภารกิจของสายตัดสินจาก Emulator ที่ต่อ Scene -->

  **ขั้น 12** ใน **Chrome** ถ้าเด้งถาม **Access other apps and services on this device** กด **Allow**

  <img src="../../slides/img/steps/s13/s13-mi-12.webp" alt="ภาพขั้น 12: กล่องขออนุญาตของ Chrome ปุ่ม Allow (เลข 12)" width="720">

  *เลข 12 = กล่องขออนุญาตของ Chrome ปุ่ม Allow*

  **ขั้น 13** ที่จอ **Emulator** ตอนระบบปกติ แตะ **ส่งสถานะ** 1 ครั้ง (ถ้ามีปุ่ม)

  <img src="../../slides/img/steps/s13/s13-mi-13.webp" alt="ภาพขั้น 13: จอ Emulator ป้าย LIVE ต่อ Scene แล้ว ปุ่มส่งสถานะ (เลข 13)" width="720">

  *เลข 13 = จอ Emulator ปุ่มส่งสถานะ (ภาพ: BENTO Emulator ต่อตัวจำลอง Scene ป้ายขึ้น LIVE)*

  **ขั้น 14** สลับไปหน้าต่าง **BENTO Scene** (แผงล่างยังไม่ขึ้น กด **แผงช่าง**)

  <img src="../../slides/img/steps/s13/s13-mi-14.webp" alt="ภาพขั้น 14: Scene ปุ่มแผงช่าง (เลข 14)" width="720">

  *เลข 14 = Scene ปุ่มแผงช่าง*

  **ขั้น 15** ใน **BENTO Scene** แผงล่าง กดแท็บ **ภารกิจ**

  <img src="../../slides/img/steps/s13/s13-mi-15.webp" alt="ภาพขั้น 15: Scene แท็บภารกิจ (เลข 15)" width="720">

  *เลข 15 = Scene แท็บภารกิจ*

  **ขั้น 16** ใน **BENTO Scene** กดชื่อภารกิจของสาย (คอลัมน์ **ชื่อภารกิจบนจอ** ในตารางจอพื้นฐานด้านล่าง)

  <img src="../../slides/img/steps/s13/s13-mi-16.webp" alt="ภาพขั้น 16: Scene รายการภารกิจ ในภาพชี้ภารกิจแรกของห้องเย็น (เลข 16)" width="720">

  *เลข 16 = Scene รายการภารกิจ ในภาพชี้ภารกิจแรกของห้องเย็น*

  **ขั้น 17** ใน **BENTO Scene** กด **ใช้ ×10** (ถ้าขึ้น)

  <img src="../../slides/img/steps/s13/s13-mi-17.webp" alt="ภาพขั้น 17: Scene ปุ่มใช้ ×10 (เลข 17)" width="720">

  *เลข 17 = Scene ปุ่มใช้ ×10*

  **ขั้น 18** ใน **BENTO Scene** กด **เริ่ม**

  <img src="../../slides/img/steps/s13/s13-mi-18.webp" alt="ภาพขั้น 18: Scene ปุ่มเริ่ม (เลข 18)" width="720">

  *เลข 18 = Scene ปุ่มเริ่ม*

  **ขั้น 19** ใน **BENTO Scene** ดูแต่ละข้อจนการ์ดสรุปผลขึ้น

  <img src="../../slides/img/steps/s13/s13-mi-19.webp" alt="ภาพขั้น 19: การ์ดภารกิจของ Scene สรุปผ่าน ภารกิจคนติดในห้องแช่แข็ง (เลข 19)" width="720">

  *เลข 19 = การ์ดภารกิจของ Scene สรุปผ่าน ภารกิจคนติดในห้องแช่แข็ง*

  หลังขั้น 11 ควรเห็นใน TERMINAL `[emulator] connected to the real broker`

  **ควรเห็น:** การ์ดสรุปผลอย่างใดอย่างหนึ่ง ผ่าน, ไม่ผ่าน หรือยังตัดสินไม่ได้ (ยังตัดสินไม่ได้ แปลว่ามีการรีเซ็ต หยุดเวลา หรือเปลี่ยนความเร็วระหว่างตรวจ ไม่ใช่ไม่ผ่าน)

  | จอพื้นฐาน | ภารกิจ | ชื่อภารกิจบนจอ | ผลที่โค้ชรันกับตัวอย่างที่ไม่แก้โค้ดใน Emulator (Scene 0.7.3) |
  |---|---|---|---|
  | `hmi-logistics-scene-basic` | `man_trap` | คนติดในห้องแช่แข็ง | ผ่านทุกข้อ ในภาพขึ้น 0.1 วินาที (เวลาระบบ) |
  | `hmi-security-scene-basic` | `supervisory` | วาล์วสปริงเกอร์ปิด ต้องแจ้งก่อนเข้ากะ | ผ่านทุกข้อ ในภาพขึ้น 1.6 วินาที |
  | `hmi-industry-scene-basic` | `air_low` | ลมอัดตก | ผ่าน |
  | `hmi-building-scene-basic` | `server_room_hot` | เฝ้าห้องเซิร์ฟเวอร์ | ผ่าน |
  | `hmi-energy-scene-basic` | `overvoltage` | แจ้งเตือนอินเวอร์เตอร์ตัดเพราะแรงดันสูง | ผ่าน |
  | `hmi-pos-scene-basic` | `fridge_door` | ประตูตู้แช่เปิดค้าง | ผ่าน |
  | `hmi-farm-scene-basic` (Eva Kit: รันบน Emulator), `hmi-medical-devices-scene-basic`, สายอื่น | ภารกิจของสาย |  | โค้ชเฉลยบนจอ |

  <img src="../../slides/img/course/s13-mission-man-trap-pass.webp" alt="แท็บภารกิจของ Scene ขึ้น Pass every check held in 0.1 s ภารกิจ Person trapped in a freezer" width="720">

  *ห้องเย็น `man_trap` ผ่านทุกข้อ (Pass = ผ่าน) ภาพจาก BENTO Scene 0.7.3 หน้าจอภาษาอังกฤษ*

  <img src="../../slides/img/course/s13-mission-supervisory-pass.webp" alt="แท็บภารกิจของ Scene ขึ้น Pass every check held in 1.6 s ภารกิจ Report a closed sprinkler valve" width="720">

  *รักษาความปลอดภัย `supervisory` ผ่านทุกข้อ ภาพจาก BENTO Scene 0.7.3 หน้าจอภาษาอังกฤษ*

- **ผ่านเมื่อ:** โค้ชเห็นค่าเดียวกันบน 3 ที่ คือแผง MQTT จอ reTerminal และแอปโหมด scene คำสั่งรับทราบ 1 คำสั่งจากแอปบนโน้ตบุ๊ก Scene หรือจอ reTerminal ทำให้บอร์ดจริงเปลี่ยน และการ์ดภารกิจของสายสรุปผลแล้ว
- **ผ่านเมื่อ (บอร์ดมีปัญหา):** โค้ชเห็นค่าเดียวกันบน 3 ที่ คือแผง MQTT จอ reTerminal ใน Emulator และแอปโหมด scene ขั้น 37 แบบ `?mode=demo` ขึ้น "บอร์ดรับแล้ว" และการ์ดภารกิจของสายสรุปผลแล้ว
- **ถ้าไม่เห็นแบบนี้:** ชิ้นถัดไปไม่เห็นค่า มักเป็น PREFIX หรือ topic ที่ส่งกับที่ subscribe สะกดไม่ตรงกัน (ลืม `/` ท้าย PREFIX) ไล่จากต้นทาง Eva ไป Scene ก่อน อย่าเริ่มที่มือถือ ไม่ผ่านภารกิจ ให้เปิดแถว `gateway/status` ในแผงข้อความ ดูชื่อคำเตือนที่บอร์ดส่ง

### กิจกรรม 2 กันเตือนผิด: ยืนยัน N รอบ (`aiot-s12-02-confirm-n`)
- **เป้า:** ค่ากระโดดวูบเดียวต้องไม่ทำให้จอเตือน
- **ทาย:** ค่ากระโดดวูบเดียว ป้ายซ้ายกับป้ายขวาจะต่างกันอย่างไร
- **ทำ:** (บอร์ดมีปัญหา: แทนขั้น 7–12 กด **▶ Run on Emulator** รอช่องสถานะมุมขวาบนของ Emulator ขึ้น **done**)

  **ขั้น 1** ใน **BENTO IDE** แถบบน กด **Welcome**

  <img src="../../slides/img/steps/s13/s13-a2-01.webp" alt="ภาพขั้น 1: BENTO IDE แถบบน ปุ่ม Welcome (เลข 1)" width="720">

  *เลข 1 = BENTO IDE แถบบน ปุ่ม Welcome*

  **ขั้น 2** ใน **BENTO IDE** หน้า Welcome กดการ์ด **PSoC Edge Eval Kit** (หน้าต่างยังค้าง กด ✕)

  <img src="../../slides/img/steps/s13/s13-a2-02.webp" alt="ภาพขั้น 2: หน้า Welcome การ์ด PSoC Edge Eval Kit (เลข 2)" width="720">

  *เลข 2 = หน้า Welcome การ์ด PSoC Edge Eval Kit*

  **ขั้น 3** ใน **BENTO IDE** แถบบน กด **Examples**

  <img src="../../slides/img/steps/s13/s13-a2-03.webp" alt="ภาพขั้น 3: BENTO IDE ปุ่ม Examples (เลข 3)" width="720">

  *เลข 3 = BENTO IDE ปุ่ม Examples*

  **ขั้น 4** ใน **BENTO IDE** พิมพ์ `aiot-s12-02-confirm-n` ในช่องค้นหา

  <img src="../../slides/img/steps/s13/s13-a2-04.webp" alt="ภาพขั้น 4: ช่องค้นหาตัวอย่าง (เลข 4)" width="720">

  *เลข 4 = ช่องค้นหาตัวอย่าง*

  **ขั้น 5** ใน **BENTO IDE** กดการ์ดตัวอย่างนั้น

  <img src="../../slides/img/steps/s13/s13-a2-05.webp" alt="ภาพขั้น 5: การ์ดตัวอย่าง confirm-n (เลข 5)" width="720">

  *เลข 5 = การ์ดตัวอย่าง confirm-n*

  **ขั้น 6** ใน **BENTO IDE** กด **Open in Python** (ถ้าขึ้นกล่อง **แทนที่โค้ดในตัวแก้ไข?** กดปุ่มม่วง **เปิด …**)

  <img src="../../slides/img/steps/s13/s13-a2-06.webp" alt="ภาพขั้น 6: ปุ่ม Open in Python (เลข 6)" width="720">

  *เลข 6 = ปุ่ม Open in Python*

  > **เช็กก่อนต่อบอร์ด:** ที่จอบอร์ด หน้า Home › การ์ด **BENTO Playground** ถ้ายังมีโปรแกรมเก่ารันอยู่ ให้ลบก่อน
  > - กดปุ่มถังขยะที่แถวบนของหน้า (ถ้าขึ้น **Tap again** ให้กดซ้ำ)
  > - ถ้าโปรแกรมเต็มจอ ให้แตะมุมซ้ายบนของจอ › **Delete** › **Tap again**
  >
  > บอร์ดจะเริ่มใหม่เอง ถ้าข้ามขั้นนี้ TERMINAL จะขึ้น `[MQTT] Connecting to …` เองทั้งที่ยังไม่ได้รันอะไร

  **ขั้น 7** ใน **BENTO IDE** มุมขวาบน กด **Connect** (ต่อค้างอยู่แล้ว ข้าม 3 ขั้นนี้ได้)

  <img src="../../slides/img/steps/s13/s13-a2-07.webp" alt="ภาพขั้น 7: BENTO IDE ปุ่ม Connect (เลข 7)" width="720">

  *เลข 7 = BENTO IDE ปุ่ม Connect*

  **ขั้น 8** ใน **Chrome** กล่องที่เด้งขึ้น เลือก **KitProg3 CMSIS-DAP**

  <img src="../../slides/img/steps/s13/s13-a2-08.webp" alt="ภาพขั้น 8: กล่องเลือกพอร์ตของ Chrome แถว KitProg3 CMSIS-DAP (เลข 8)" width="720">

  *เลข 8 = กล่องเลือกพอร์ตของ Chrome แถว KitProg3 CMSIS-DAP*

  **ขั้น 9** ใน **Chrome** กล่องเดิม กด **Connect**

  <img src="../../slides/img/steps/s13/s13-a2-09.webp" alt="ภาพขั้น 9: กล่องเลือกพอร์ต ปุ่ม Connect (เลข 9)" width="720">

  *เลข 9 = กล่องเลือกพอร์ต ปุ่ม Connect*

  **ขั้น 10** ใน **BENTO IDE** แถบบน กด **Program to Device**

  <img src="../../slides/img/steps/s13/s13-a2-10.webp" alt="ภาพขั้น 10: BENTO IDE ปุ่ม Program to Device (เลข 10)" width="720">

  *เลข 10 = BENTO IDE ปุ่ม Program to Device*

  **ขั้น 11** ใน **BENTO IDE** กล่อง **Replace … on the board?** กด **Replace** (ไม่ขึ้นกล่อง ข้ามได้)

  <img src="../../slides/img/steps/s13/s13-a2-11.webp" alt="ภาพขั้น 11: กล่อง Replace on the board ปุ่ม Replace (เลข 11)" width="720">

  *เลข 11 = กล่อง Replace on the board ปุ่ม Replace*

  **ขั้น 12** ใน **BENTO IDE** กล่อง **Upload Successful** กด **OK**

  <img src="../../slides/img/steps/s13/s13-a2-12.webp" alt="ภาพขั้น 12: กล่อง Upload Successful ปุ่ม OK (เลข 12)" width="720">

  *เลข 12 = กล่อง Upload Successful ปุ่ม OK*

  <img src="../../slides/img/ex/aiot-s12-02-confirm-n.webp" alt="ป้ายเชื่อทันทีเปลี่ยนแล้ว 6 ครั้ง ป้ายยืนยัน 3 รอบเปลี่ยนแล้ว 1 ครั้ง" width="720">

  *ภาพท้ายรอบ: ป้ายซ้ายเปลี่ยน 6 ครั้ง ป้ายขวาเปลี่ยน 1 ครั้ง ภาพจาก BENTO Emulator*

  ดูเพิ่ม [`aiot-s12-01-state-machine`](https://ide.bentoedge.com/?example=aiot-s12-01-state-machine) สามสถานะ OK, WARN และ ALERT

  **ขั้น 13** ที่จอ **Eva Kit** ดูป้ายสองใบตอนค่าวูบ อ่าน **เปลี่ยนแล้ว** ใต้ป้ายท้ายรอบ

  <img src="../../slides/img/steps/s13/s13-a2-13.webp" alt="ภาพขั้น 13: จอตัวอย่างใน Emulator ตัวเลขเปลี่ยนแล้วใต้ป้ายสองใบ (เลข 13)" width="720">

  *เลข 13 = จอตัวอย่างใน Emulator ตัวเลขเปลี่ยนแล้วใต้ป้ายสองใบ*

  **ขั้น 14** **อ่าน** ใน **BENTO IDE** โค้ดตัวอย่าง บรรทัด 87–88 (ตัวนับ) และ 104–112 (ครบ N จึงเปลี่ยน)

  <img src="../../slides/img/steps/s13/s13-a2-14.webp" alt="ภาพขั้น 14: โค้ดตัวอย่าง บรรทัด pending และ streak (เลข 14)" width="720">

  *เลข 14 = โค้ดตัวอย่าง บรรทัด pending และ streak*

  <img src="../../slides/img/steps/s13/s13-a2-14-b.webp" alt="ภาพขั้น 14: โค้ดตัวอย่าง บรรทัดที่เปลี่ยนเมื่อครบ CONFIRM_N (เลข 14)" width="720">

  *เลข 14 = โค้ดตัวอย่าง บรรทัดที่เปลี่ยนเมื่อครบ CONFIRM_N*

  <img src="../../slides/img/steps/s13/s13-crop-confirm-markers.webp" alt="A ป้ายยืนยัน 3 รอบ B แถบ streak C จำนวนครั้งที่เปลี่ยนแล้ว" width="720">

  ***A** `CONFIRM_N = 3` (บรรทัด 16) คือป้าย "ยืนยัน 3 รอบ" **B** `streak += 1` (บรรทัด 104) ทำให้แถบ streak ยาวขึ้น **C** `changes += 1` (บรรทัด 112) ทำให้ "เปลี่ยนแล้ว" เพิ่ม 1 (ในไฟล์เราคือ `V["level"] = new` และไฟล์เราไม่มีป้ายเหล่านี้)*

  **ขั้น 15** ใน **BENTO IDE** คลิกในช่องโค้ด แล้วกด Ctrl+A (Mac ⌘A) ตามด้วย Delete ให้ช่องว่าง

  <img src="../../slides/img/steps/s13/s13-a2-15.webp" alt="ภาพขั้น 15: BENTO IDE เลือกโค้ดทั้งหมดก่อนลบ (เลข 15)" width="720">

  *เลข 15 = BENTO IDE เลือกโค้ดทั้งหมดก่อนลบ*

  **ขั้น 16** บนโน้ตบุ๊ก ลากไฟล์ Eva ของเรา (`main.py` ที่ Download .py ไว้ หรือ `s11_eva_field_node.py`) จากโฟลเดอร์ Downloads มาวางในช่องโค้ดที่ว่าง ตรวจ: บรรทัด 1 ขึ้นต้น `BROKER =` และมี `PREFIX` บรรทัดเดียว หัวไฟล์มีชื่อ `s11_eva_field_node.py`

  <img src="../../slides/img/steps/s13/s13-a2-16.webp" alt="ภาพขั้น 16: ช่องโค้ดว่าง ที่วางไฟล์ (เลข 16)" width="720">

  *เลข 16 = ช่องโค้ดว่าง ที่วางไฟล์*

  <img src="../../slides/img/steps/s13/s13-a2-16-b.webp" alt="ภาพขั้น 16: ไฟล์ Eva หลังวาง บรรทัด 1 BROKER (เลข 16)" width="720">

  *เลข 16 = ไฟล์ Eva หลังวาง บรรทัด 1 BROKER*

  > **หาไฟล์ Eva ของเราไม่เจอ:** ใน **Chrome** เปิด [`s11_eva_field_node.py`](https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s11-scene-integration/examples/s11_eva_field_node.py) กดปุ่ม **Copy raw file** วางในช่องโค้ดที่ว่าง แล้ววาง 5 บรรทัดจาก Scene ทับบรรทัด 1–6 (วิธีอยู่ที่ "ชิ้นไหนยังไม่ขึ้น" ในกิจกรรม 1)

  **ขั้น 17** **แก้ ก** ใน **BENTO IDE** ลากเลือกทั้งบรรทัด `V["level"] = judge(...)` ตั้งแต่ขอบซ้ายสุด (ราวบรรทัด 377)

  <img src="../../slides/img/steps/s13/s13-a2-17.webp" alt="ภาพขั้น 17: ไฟล์ Eva เลือกบรรทัด judge (เลข 17)" width="720">

  *เลข 17 = ไฟล์ Eva เลือกบรรทัด judge*

  **ขั้น 18** ใน **BENTO IDE** กด Ctrl+V (Mac ⌘V) วางโค้ด**กล่อง ก** (คัดลอกจากกล่องโค้ดด้านล่าง) ตรวจ: บรรทัด `new = judge(` เยื้องเท่าบรรทัด `old =` ด้านบน

  <img src="../../slides/img/steps/s13/s13-a2-18.webp" alt="ภาพขั้น 18: ไฟล์ Eva หลังวางกล่อง ก (เลข 18)" width="720">

  *เลข 18 = ไฟล์ Eva หลังวางกล่อง ก*

  **กล่อง ก** (ขั้น 18) กดปุ่มคัดลอกของกล่องนี้ แล้ววางทับบรรทัด `V["level"] = judge(...)` ที่เลือกไว้ (ราวบรรทัด 377) ตรวจ: `new = judge(` เยื้องเท่า `old =`

  ```python
          new = judge(V["value"], old, V["warn"])
          if new == pending:
              streak += 1
          else:
              pending, streak = new, 1
          if streak >= CONFIRM_N:
              V["level"] = new
  ```

  **ขั้น 19** **แก้ ข** ใน **BENTO IDE** เลื่อนขึ้น ลากเลือกทั้งบรรทัด `while True:` ของลูปหลัก (ราวบรรทัด 364 ติดขอบซ้าย)

  <img src="../../slides/img/steps/s13/s13-a2-19.webp" alt="ภาพขั้น 19: ไฟล์ Eva เลือกบรรทัด while True (เลข 19)" width="720">

  *เลข 19 = ไฟล์ Eva เลือกบรรทัด while True*

  **ขั้น 20** ใน **BENTO IDE** กด Ctrl+V (Mac ⌘V) วางโค้ด**กล่อง ข** ตรวจ: `CONFIRM_N` และ `while True:` ชิดขอบซ้าย ตั้ง N เอง เขียนเหตุผลในหัวไฟล์

  <img src="../../slides/img/steps/s13/s13-a2-20.webp" alt="ภาพขั้น 20: ไฟล์ Eva หลังวางกล่อง ข (เลข 20)" width="720">

  *เลข 20 = ไฟล์ Eva หลังวางกล่อง ข*

  **กล่อง ข** (ขั้น 20) กดปุ่มคัดลอกของกล่องนี้ แล้ววางทับบรรทัด `while True:` ที่เลือกไว้ (ราวบรรทัด 364) ตรวจ: `while True:` มี 1 บรรทัดตรงนั้น ชิดขอบซ้าย

  ```python
  CONFIRM_N = 3              # ช้าลง 3 x READ_MS
  pending, streak = 0, 0
  while True:
  ```

  ตั้ง N เอง คำนวณว่าเตือนช้าลงกี่วินาที (N × รอบอ่านค่า ไฟล์คาบ 11 อ่านทุก 500 ms ตาม `READ_MS`) แล้วเขียนเหตุผลของ N ในหัวไฟล์

  **ขั้น 21** ใน **BENTO IDE** แถบบน กด **Program to Device**

  <img src="../../slides/img/steps/s13/s13-a2-21.webp" alt="ภาพขั้น 21: BENTO IDE ปุ่ม Program to Device (เลข 21)" width="720">

  *เลข 21 = BENTO IDE ปุ่ม Program to Device*

  **ขั้น 22** ใน **BENTO IDE** กล่อง **Replace … on the board?** กด **Replace** (ไม่ขึ้นกล่อง ข้ามได้)

  <img src="../../slides/img/steps/s13/s13-a2-22.webp" alt="ภาพขั้น 22: กล่อง Replace on the board ปุ่ม Replace (เลข 22)" width="720">

  *เลข 22 = กล่อง Replace on the board ปุ่ม Replace*

  **ขั้น 23** ใน **BENTO IDE** กล่อง **Upload Successful** กด **OK**

  <img src="../../slides/img/steps/s13/s13-a2-23.webp" alt="ภาพขั้น 23: กล่อง Upload Successful ปุ่ม OK (เลข 23)" width="720">

  *เลข 23 = กล่อง Upload Successful ปุ่ม OK*

  **ขั้น 24** **ทำ** ที่ **Eva Kit** หมุนลูกบิดข้ามเกณฑ์แล้วรีบหมุนกลับ จอต้องไม่เตือน หมุนค้าง จอต้องเตือน

  <img src="../../slides/img/steps/s13/s13-a2-24.webp" alt="ภาพขั้น 24: ลูกบิดบนแผง HW ของ Emulator ใช้แทนภาพบอร์ด (เลข 24)" width="720">

  *เลข 24 = ลูกบิดบนแผง HW ของ Emulator ใช้แทนภาพบอร์ด (ลูกบิดบน Emulator)*

  บอร์ดมีปัญหา: ในขั้น 24 กด **▶ Run on Emulator** แล้วหมุนลูกบิดที่แผง **HW** ของ Emulator

- **ควรเห็น:** ตัวอย่าง `aiot-s12-02-confirm-n` มีป้ายสองใบ ใบซ้ายเปลี่ยนตามค่าวูบเดียว ใบขวารอครบ N รอบ
- **ผ่านเมื่อ:** สาธิต 2 กรณีให้โค้ชดู ค่าเกินวูบเดียวต้องไม่เตือน ค่าเกินต่อเนื่องต้องเตือน และตอบได้ว่า "ช้าไปกี่วินาที"
- **ถ้าไม่เห็นแบบนี้:** วูบห่าง ๆ 3 ครั้งแล้วจอเตือน แปลว่าตัวนับไม่รีเซ็ตเมื่อค่ากลับมาปกติ ดูตัวแปร streak ในตัวอย่าง

### กิจกรรม 3 เขียนสคริปต์ทดสอบ 3 งาน
- **เป้า:** งาน 3 งานที่ผู้ใช้จริงต้องทำ เขียนด้วยภาษาของผู้ใช้
- **ทาย:** คำไหนในงานของเราที่ผู้ใช้จะไม่เข้าใจ
- **ทำ:** ใช้ [สคริปต์ทดสอบกับผู้ใช้ ข้อ 3](../../project/USER_TEST_SCRIPT_th.md)

  **ขั้น 1** บนโน้ตบุ๊ก ใน VS Code เปิด `project/USER_TEST_SCRIPT_th.md` ข้อ 3 เขียนงาน 1 **อ่านสถานะ** เช่น "ตอนนี้ห้องแช่แข็งปกติไหม"

  <img src="../../slides/img/steps/s13/s13-a3-01.webp" alt="ภาพขั้น 1: สคริปต์ทดสอบ แถวงาน 1 (เลข 1)" width="720">

  *เลข 1 = สคริปต์ทดสอบ แถวงาน 1*

  **ขั้น 2** บนโน้ตบุ๊ก เขียนงาน 2 **รับมือเหตุ** "ถ้าคุณเป็นหัวหน้ากะ ตอนนี้จะทำอะไร" ก่อนยื่นงาน หมุนลูกบิด **Eva Kit** ให้ถึงระดับอันตราย

  <img src="../../slides/img/steps/s13/s13-a3-02.webp" alt="ภาพขั้น 2: สคริปต์ทดสอบ แถวงาน 2 (เลข 2)" width="720">

  *เลข 2 = สคริปต์ทดสอบ แถวงาน 2*

  **ขั้น 3** บนโน้ตบุ๊ก เขียนงาน 3 **สั่งจากไกล** "สมมติคุณอยู่ที่ออฟฟิศ ใช้แอปนี้รับทราบเหตุ" ยื่นแอปโหมด scene ให้ผู้ทดสอบ

  <img src="../../slides/img/steps/s13/s13-a3-03.webp" alt="ภาพขั้น 3: สคริปต์ทดสอบ แถวงาน 3 (เลข 3)" width="720">

  *เลข 3 = สคริปต์ทดสอบ แถวงาน 3*

  **ขั้น 4** บนโน้ตบุ๊ก อ่านทวนหาคำเทคนิค เขียนเป็นคำของผู้ใช้ แล้วซ้อมพูดเปิดกับเพื่อน 1 รอบ

  <img src="../../slides/img/steps/s13/s13-a3-04.webp" alt="ภาพขั้น 4: สคริปต์ทดสอบ ส่วนพูดเปิด (เลข 4)" width="720">

  *เลข 4 = สคริปต์ทดสอบ ส่วนพูดเปิด*

  บอร์ดมีปัญหา: ในขั้น 2 ทำให้เกิดเหตุที่แผง **HW** ของ Emulator ตัวอย่างเหตุ: `man_trap` ของ `hmi-logistics-scene-basic` ในขั้น 3 บอร์ดไม่ตอบ ให้เขียนงานไว้ก่อน

  <img src="../../slides/img/ex/hmi-logistics-scene-basic.webp" alt="จอห้องเย็นที่ผู้ทดสอบเห็น" width="720">

  *ผู้ทดสอบเห็นแค่จอนี้ ไม่เห็นโค้ด ภาพจาก BENTO Emulator*

  <img src="../../slides/img/steps/s13/s13-crop-app-ack.webp" alt="ปุ่มรับทราบเตือน และข้อความบอร์ดรับแล้ว คำสั่ง #1" width="480">

  *งาน 3: ผู้ทดสอบกด **รับทราบเตือน** แล้วเห็น "บอร์ดรับแล้ว" ภาพจากแม่แบบ Mobile App โหมดทดลอง ข้อมูลจำลอง*

- **ผ่านเมื่อ:** โค้ชอ่านงาน 3 งานแล้วไม่มีคำเทคนิค และทุกงานวัดผลได้ทั้งสำเร็จหรือไม่สำเร็จ และเวลาที่ใช้
- **ถ้าไม่เห็นแบบนี้:** ถามตัวเองว่า "ผู้ใช้ของเราพูดคำนี้ไหม" หรือให้เพื่อนต่างสายอ่าน

### กิจกรรม 4 ทดสอบจริงกับผู้ใช้ 1 คน
- **เป้า:** ได้บันทึกการทดสอบจริง 3 งาน
- **ทาย:** ผู้ทดสอบจะติดที่งานไหน
- **ทำ:** (B คือเจ้าของชุดที่ถูกทดสอบ A คือผู้ใช้ บอร์ดมีปัญหา: เปิดจอของสายใน Emulator แทน)

  **ขั้น 1** บนโน้ตบุ๊ก ใบงาน dt-5: จับคู่**ต่างสาย** คนละ 15 นาที (สามคนวนกัน คนละ 10 นาที)

  <img src="../../slides/img/steps/s13/s13-a4-01.webp" alt="ภาพขั้น 1: ใบงาน dt-5 ช่องผู้ทดสอบ (เลข 1)" width="720">

  *เลข 1 = ใบงาน dt-5 ช่องผู้ทดสอบ*

  **ขั้น 2** ที่จอ **reTerminal** B ตรวจว่าจอที่จะทดสอบขึ้นแล้ว (ยังไม่ขึ้น ทำหัวข้อ "ลงจอของเพื่อนต่างสายบน reTerminal" ก่อน)

  <img src="../../slides/img/steps/s13/s13-a4-02.webp" alt="ภาพขั้น 2: จอ reTerminal ที่ผู้ทดสอบเห็น (เลข 2)" width="720">

  *เลข 2 = จอ reTerminal ที่ผู้ทดสอบเห็น*

  **ขั้น 3** ที่จอ **Eva Kit** B ตรวจว่าโปรแกรม Eva รันอยู่ ป้ายเป็น **LIVE** หรือ **SIM**

  <img src="../../slides/img/steps/s13/s13-a4-03.webp" alt="ภาพขั้น 3: จอ Eva ป้ายสถานะ (เลข 3)" width="720">

  *เลข 3 = จอ Eva ป้ายสถานะ (จอจาก Emulator)*

  **ขั้น 4** ใน **BENTO Scene** B ตรวจป้ายใต้แถบบนเขียน **แชร์แล้ว** และระบบที่เปิดอยู่เป็นของสาย

  <img src="../../slides/img/steps/s13/s13-a4-04.webp" alt="ภาพขั้น 4: Scene ป้ายแชร์แล้ว (เลข 4)" width="720">

  *เลข 4 = Scene ป้ายแชร์แล้ว*

  **ขั้น 5** ในแอป (โหมด scene) B ดูว่าหน้าแอปค้างอยู่ แล้วให้ A นั่งหน้าจอ

  <img src="../../slides/img/steps/s13/s13-a4-05.webp" alt="ภาพขั้น 5: หน้าแอปโหมด scene (เลข 5)" width="720">

  *เลข 5 = หน้าแอปโหมด scene*

  **ขั้น 6** บนโน้ตบุ๊ก B พูดเปิดตามสคริปต์ ยื่นงาน 1, 2, 3 ทีละงาน ไม่ชี้ ไม่ใบ้ ไม่แก้ตัว

  <img src="../../slides/img/steps/s13/s13-a4-06.webp" alt="ภาพขั้น 6: สคริปต์ทดสอบ ตารางงาน 3 งาน (เลข 6)" width="720">

  *เลข 6 = สคริปต์ทดสอบ ตารางงาน 3 งาน*

  **ขั้น 7** บนโน้ตบุ๊ก B จดลง `dt-5-test_th.md`: สำเร็จไหม เวลา ลังเลตรงไหน **คำพูดคำต่อคำ** ครบเวลาแล้วสลับบทบาท

  <img src="../../slides/img/steps/s13/s13-a4-07.webp" alt="ภาพขั้น 7: ใบงาน dt-5 ตารางจดผล (เลข 7)" width="720">

  *เลข 7 = ใบงาน dt-5 ตารางจดผล*

  ตัวอย่างจอของเพื่อนต่างสาย: `hmi-elder-care-scene-basic`

  <img src="../../slides/img/ex/hmi-elder-care-scene-basic.webp" alt="จอตัวอย่างบ้านพักผู้สูงอายุ" width="720">

  *ตัวอย่างจอของเพื่อนต่างสาย เราไม่เคยเห็น เหมือนผู้ใช้จริง ภาพจาก BENTO Emulator*

  <img src="../../slides/img/steps/s13/s13-crop-elder-alarm-panel.webp" alt="จอบ้านพักผู้สูงอายุฝั่งขวา จำนวนเรียกที่ยังเปิดและปุ่มรับทราบเตือน" width="360"> <img src="../../slides/img/course/app-acked.webp" alt="แอปรับทราบแล้ว บอร์ดรับแล้ว" width="240">

  *ซ้าย: จุดบนจอที่ผู้ทดสอบมักลังเล (เรียกที่ยังเปิด และปุ่ม **รับทราบเตือน**) ขวา: งาน 3 รับทราบจากแอป (โหมดทดลอง ข้อมูลจำลอง)*

- **ผ่านเมื่อ:** ใบงาน DT ขั้น 5 มีผลครบ 3 งาน และมีคำพูดของผู้ทดสอบอย่างน้อย 2 ประโยค
- **ถ้าไม่เห็นแบบนี้:** ถ้าอยากช่วย ให้ถามกลับว่า "คุณคิดว่ามันทำอะไร" ถ้าผู้ใช้ติดเกิน 2 นาที พูดว่า "ไม่เป็นไร ไปงานต่อไป" แล้วจดว่างานไหนติด

#### ลงจอของเพื่อนต่างสายบน reTerminal
- **เป้า:** ลงจอพื้นฐานของเพื่อนบน reTerminal ให้ผู้ใช้ลอง (บอร์ดมีปัญหา: เลือกบอร์ด **BENTO RPi (reTerminal)** แล้วกด **▶ Run on Emulator**)
- **ทำ:**

  > PIN มี 2 ตัวไม่เหมือนกัน PIN ในกล่องของ IDE หมดอายุใน 2 นาที ส่วน BENTO PIN เป็นของเจ้าของบอร์ด ต้องได้จากโค้ช ไม่จดลงใบงาน

  **ขั้น 1** ใน **BENTO IDE** แถบบน กด **Welcome**

  <img src="../../slides/img/steps/s13/s13-rt-01.webp" alt="ภาพขั้น 1: BENTO IDE แถบบน ปุ่ม Welcome (เลข 1)" width="720">

  *เลข 1 = BENTO IDE แถบบน ปุ่ม Welcome*

  **ขั้น 2** ใน **BENTO IDE** หน้า Welcome กดการ์ด **BENTO RPi (reTerminal)**

  <img src="../../slides/img/steps/s13/s13-rt-02.webp" alt="ภาพขั้น 2: หน้า Welcome การ์ด BENTO RPi reTerminal (เลข 2)" width="720">

  *เลข 2 = หน้า Welcome การ์ด BENTO RPi reTerminal*

  **ขั้น 3** ใน **BENTO IDE** แถบบน กด **Examples**

  <img src="../../slides/img/steps/s13/s13-rt-03.webp" alt="ภาพขั้น 3: BENTO IDE ปุ่ม Examples (เลข 3)" width="720">

  *เลข 3 = BENTO IDE ปุ่ม Examples*

  **ขั้น 4** ใน **BENTO IDE** กดการ์ด `hmi-elder-care-scene-basic` (พิมพ์ชื่อในช่องค้นหาได้)

  <img src="../../slides/img/steps/s13/s13-rt-04.webp" alt="ภาพขั้น 4: การ์ดตัวอย่าง elder care (เลข 4)" width="720">

  *เลข 4 = การ์ดตัวอย่าง elder care*

  **ขั้น 5** ใน **BENTO IDE** กด **Open in Python** (ถ้าขึ้นกล่อง **แทนที่โค้ดในตัวแก้ไข?** กดปุ่มม่วง **เปิด …**)

  <img src="../../slides/img/steps/s13/s13-rt-05.webp" alt="ภาพขั้น 5: ปุ่ม Open in Python (เลข 5)" width="720">

  *เลข 5 = ปุ่ม Open in Python*

  **ขั้น 6** ใน **BENTO IDE** แถบบน กด **Program to Device** กล่อง **Program your BENTO RPi** ไม่เด้ง ข้ามไปขั้น 14

  <img src="../../slides/img/steps/s13/s13-rt-06.webp" alt="ภาพขั้น 6: BENTO IDE ปุ่ม Program to Device (เลข 6)" width="720">

  *เลข 6 = BENTO IDE ปุ่ม Program to Device*

  **ขั้น 7** ที่จอ **reTerminal** หน้าหลัก กด **Settings** (PIN หมดอายุใน 2 นาที ทำต่อเลย)

  <img src="../../slides/img/steps/s13/s13-rt-07.webp" alt="ภาพขั้น 7: หน้าหลัก reTerminal ไอคอน Settings (เลข 7)" width="720">

  *เลข 7 = หน้าหลัก reTerminal ไอคอน Settings*

  **ขั้น 8** ที่จอ **reTerminal** แผงซ้าย กด **BENTO IDE**

  <img src="../../slides/img/steps/s13/s13-rt-08.webp" alt="ภาพขั้น 8: จอ reTerminal หน้า Settings แถว BENTO IDE (เลข 8)" width="720">

  *เลข 8 = จอ reTerminal หน้า Settings แถว BENTO IDE*

  **ขั้น 9** ใน **BENTO IDE** อ่าน PIN กลางกล่อง **Program your BENTO RPi**

  <img src="../../slides/img/steps/s13/s13-rt-09.webp" alt="ภาพขั้น 9: การ์ดใน IDE ตำแหน่ง PIN ที่ปิดไว้ (เลข 9)" width="720">

  *เลข 9 = การ์ดใน IDE ตำแหน่ง PIN ที่ปิดไว้*

  **ขั้น 10** ที่จอ **reTerminal** พิมพ์ PIN นั้นในช่อง **PIN from BENTO IDE** ด้วยแป้นตัวเลขด้านขวา

  <img src="../../slides/img/steps/s13/s13-rt-10.webp" alt="ภาพขั้น 10: จอ reTerminal ช่องใส่ PIN (เลข 10)" width="720">

  *เลข 10 = จอ reTerminal ช่องใส่ PIN*

  **ขั้น 11** ที่จอ **reTerminal** กล่อง **Enter your BENTO PIN** เจ้าของบอร์ดพิมพ์ BENTO PIN ของตัวเอง

  <img src="../../slides/img/steps/s13/s13-rt-11.webp" alt="ภาพขั้น 11: จอ reTerminal กล่อง Enter your BENTO PIN (เลข 11)" width="720">

  *เลข 11 = จอ reTerminal กล่อง Enter your BENTO PIN*

  **ขั้น 12** ที่จอ **reTerminal** กล่องเดิม กด **OK**

  <img src="../../slides/img/steps/s13/s13-rt-12.webp" alt="ภาพขั้น 12: กล่อง Enter your BENTO PIN ปุ่ม OK (เลข 12)" width="720">

  *เลข 12 = กล่อง Enter your BENTO PIN ปุ่ม OK*

  **ขั้น 13** ใน **BENTO IDE** กล่อง **Is this your board?** กด **Yes**

  <img src="../../slides/img/steps/s13/s13-rt-13.webp" alt="ภาพขั้น 13: กล่อง Is this your board ปุ่ม Yes (เลข 13)" width="720">

  *เลข 13 = กล่อง Is this your board ปุ่ม Yes*

  **ขั้น 14** ใน **BENTO IDE** กล่อง **Upload Successful** กด **OK** (reTerminal ไม่มีกล่อง Replace)

  <img src="../../slides/img/steps/s13/s13-rt-14.webp" alt="ภาพขั้น 14: กล่อง Upload Successful ปุ่ม OK (เลข 14)" width="720">

  *เลข 14 = กล่อง Upload Successful ปุ่ม OK*

  **ขั้น 15** ที่จอ **reTerminal** ตรวจว่าจอตัวอย่างขึ้น และมีแถว **OK WARN ALARM**

  <img src="../../slides/img/steps/s13/s13-rt-15.webp" alt="ภาพขั้น 15: จอ reTerminal จริง (เลข 15)" width="720">

  *เลข 15 = จอ reTerminal จริง*

  ภาพจากบอร์ดจริงที่คอร์สมีตอนนี้คือ `hmi-elder-care-scene-basic` ตัวเดียว ตัวอย่างอื่นลงแล้วจอไม่ขึ้น ถามโค้ช

- **ควรเห็น:** จอ reTerminal ขึ้นจอบ้านพักผู้สูงอายุ ป้ายมุมซ้ายล่างเป็น `SIM  จับคู่ BENTO IDE ใน Scene` (ยังไม่ได้ใส่ที่อยู่ Scene จอจึงวิ่งด้วยค่าจำลอง)


- **ถ้าไม่เห็นแบบนี้:** PIN หมดอายุก่อนพิมพ์เสร็จ ใน **BENTO IDE** กด **Program to Device** ใหม่เพื่อขอการ์ดใบใหม่ ไม่จดหรือถ่ายรูปเลข PIN ไว้ในใบงาน

#### จับคู่ reTerminal กับ BENTO Scene (ถ้ายังไม่เคย)
- **เป้า:** Scene รับค่าและคำสั่งจาก reTerminal ของเรา (คนละเรื่องกับ PIN ของ IDE)
- **ทำ:**

  reTerminal ที่มีโปรแกรมรันอยู่ พิมพ์ `mqtt.pair` ใน TERMINAL แล้วไม่เกิดอะไร จึงส่งเป็นโปรแกรม 2 บรรทัด

  **ขั้น 1** ใน **BENTO Scene** ใต้แถบบน กดป้าย **แชร์แล้ว · เฉพาะที่จับคู่**

  <img src="../../slides/img/steps/s13/s13-sp-01.webp" alt="ภาพขั้น 1: Scene ป้ายแชร์แล้ว (เลข 1)" width="720">

  *เลข 1 = Scene ป้ายแชร์แล้ว*

  **ขั้น 2** ใน **BENTO Scene** กล่อง **แชร์และจับคู่** กด **จับคู่บอร์ด**

  <img src="../../slides/img/steps/s13/s13-sp-02.webp" alt="ภาพขั้น 2: Scene ปุ่มจับคู่บอร์ด (เลข 2)" width="720">

  *เลข 2 = Scene ปุ่มจับคู่บอร์ด*

  **ขั้น 3** ใน **BENTO Scene** ช่อง **ชื่อบอร์ด** พิมพ์ชื่อเดียวกับ `CLIENT` ในโค้ด reTerminal ของเรา

  <img src="../../slides/img/steps/s13/s13-sp-03.webp" alt="ภาพขั้น 3: Scene ช่องชื่อบอร์ด (เลข 3)" width="720">

  *เลข 3 = Scene ช่องชื่อบอร์ด (ในภาพเป็นชื่อตัวอย่าง ret-07)*

  **ขั้น 4** ใน **BENTO Scene** ช่อง **บทบาท** เลือก **ผู้ควบคุม (สั่งงานได้)**

  <img src="../../slides/img/steps/s13/s13-sp-04.webp" alt="ภาพขั้น 4: Scene ช่องบทบาท (เลข 4)" width="720">

  *เลข 4 = Scene ช่องบทบาท*

  **ขั้น 5** ใน **BENTO Scene** ติ๊กหัวข้อของบอร์ดเรา (คาบ 11: `<PREFIX>gateway/status` และหัวข้อคำสั่งของสาย)

  <img src="../../slides/img/steps/s13/s13-sp-05.webp" alt="ภาพขั้น 5: Scene ช่องติ๊กหัวข้อ (เลข 5)" width="720">

  *เลข 5 = Scene ช่องติ๊กหัวข้อ (หัวข้อของระบบตัวอย่าง)*

  **ขั้น 6** ใน **BENTO Scene** กด **สร้างรหัส** (รหัสใช้ได้ 10 นาที)

  <img src="../../slides/img/steps/s13/s13-sp-06.webp" alt="ภาพขั้น 6: Scene ปุ่มสร้างรหัส (เลข 6)" width="720">

  *เลข 6 = Scene ปุ่มสร้างรหัส*

  **ขั้น 7** ใน **BENTO IDE** คลิกในช่องโค้ด แล้วกด Ctrl+A (Mac ⌘A) ตามด้วย Delete ให้ช่องว่าง

  <img src="../../slides/img/steps/s13/s13-sp-07.webp" alt="ภาพขั้น 7: BENTO IDE เลือกโค้ดทั้งหมดก่อนลบ (เลข 7)" width="720">

  *เลข 7 = BENTO IDE เลือกโค้ดทั้งหมดก่อนลบ*

  **ขั้น 8** ใน **BENTO IDE** พิมพ์ 2 บรรทัด `import mqtt` และ `print(mqtt.pair("รหัส", "IP"))` ใช้รหัสกับ IP บนแผ่นรหัสของ Scene

  <img src="../../slides/img/steps/s13/s13-sp-08.webp" alt="ภาพขั้น 8: ช่องโค้ดว่าง ที่พิมพ์ 2 บรรทัด (เลข 8)" width="720">

  *เลข 8 = ช่องโค้ดว่าง ที่พิมพ์ 2 บรรทัด*

  **ขั้น 9** ใน **BENTO IDE** แถบบน กด **Program to Device**

  <img src="../../slides/img/steps/s13/s13-sp-09.webp" alt="ภาพขั้น 9: BENTO IDE ปุ่ม Program to Device (เลข 9)" width="720">

  *เลข 9 = BENTO IDE ปุ่ม Program to Device*

  **ขั้น 10** ใน **BENTO IDE** กล่อง **Upload Successful** กด **OK** (reTerminal ไม่มีกล่อง Replace)

  <img src="../../slides/img/steps/s13/s13-sp-10.webp" alt="ภาพขั้น 10: กล่อง Upload Successful ปุ่ม OK (เลข 10)" width="720">

  *เลข 10 = กล่อง Upload Successful ปุ่ม OK*

  **ขั้น 11** ใน **BENTO Scene** กล่อง **บอร์ดขอเข้าร่วม** ตรวจชื่อ แล้วกด **รับเข้า**

  <img src="../../slides/img/steps/s13/s13-sp-11.webp" alt="ภาพขั้น 11: Scene ปุ่มรับเข้า (เลข 11)" width="720">

  *เลข 11 = Scene ปุ่มรับเข้า (บอร์ดอีกตัว)*

  **ขั้น 12** ใน **BENTO Scene** แผ่นรหัส กด **เสร็จ**

  <img src="../../slides/img/steps/s13/s13-sp-12.webp" alt="ภาพขั้น 12: Scene ปุ่มเสร็จ (เลข 12)" width="720">

  *เลข 12 = Scene ปุ่มเสร็จ*

  **ขั้น 13** ใน **BENTO IDE** คลิกในช่องโค้ด แล้วกด Ctrl+A (Mac ⌘A) ตามด้วย Delete ให้ช่องว่าง

  <img src="../../slides/img/steps/s13/s13-sp-13.webp" alt="ภาพขั้น 13: BENTO IDE เลือกโค้ดทั้งหมดก่อนลบ (เลข 13)" width="720">

  *เลข 13 = BENTO IDE เลือกโค้ดทั้งหมดก่อนลบ*

  **ขั้น 14** บนโน้ตบุ๊ก ลากไฟล์ reTerminal ของเรา (จอฐาน + `s11_reterminal_eva_link.py` ที่ Download .py ไว้) มาวางในช่องโค้ดที่ว่าง ตรวจ: บรรทัด 1 ขึ้นต้น `BROKER =` และมี `PREFIX` บรรทัดเดียว

  <img src="../../slides/img/steps/s13/s13-sp-14.webp" alt="ภาพขั้น 14: ช่องโค้ดว่างของ reTerminal ที่วางไฟล์ (เลข 14)" width="720">

  *เลข 14 = ช่องโค้ดว่างของ reTerminal ที่วางไฟล์*

  <img src="../../slides/img/steps/s13/s13-sp-14-b.webp" alt="ภาพขั้น 14: ไฟล์ reTerminal หลังวาง บรรทัด 1 BROKER (เลข 14)" width="720">

  *เลข 14 = ไฟล์ reTerminal หลังวาง บรรทัด 1 BROKER*

  **ขั้น 15** ใน **BENTO IDE** แถบบน กด **Program to Device**

  <img src="../../slides/img/steps/s13/s13-sp-15.webp" alt="ภาพขั้น 15: BENTO IDE ปุ่ม Program to Device (เลข 15)" width="720">

  *เลข 15 = BENTO IDE ปุ่ม Program to Device*

  **ขั้น 16** ใน **BENTO IDE** กล่อง **Upload Successful** กด **OK**

  <img src="../../slides/img/steps/s13/s13-sp-16.webp" alt="ภาพขั้น 16: กล่อง Upload Successful ปุ่ม OK (เลข 16)" width="720">

  *เลข 16 = กล่อง Upload Successful ปุ่ม OK*

- **ควรเห็น:** ใน **BENTO Scene** ใต้ **บอร์ด** มีชื่อ reTerminal ของเรา และจอ reTerminal ขึ้นป้าย **LIVE**

### งานรวม (ระดับ 5): แก้ 1 จุด แล้วทดสอบซ้ำ
- **เป้า:** แสดงว่าหลังแก้แล้ว ผู้ใช้ทำงานเดิมได้สำเร็จหรือเร็วขึ้น
- **ทำ:** (บอร์ดมีปัญหา: แทนขั้น 14–16 กด **▶ Run on Emulator**)

  ใช้จอของเราเอง: ลากไฟล์จอของเรามาวางในช่องโค้ดแทนขั้น 4–7 แก้จุดของเรา แล้วทำต่อตั้งแต่ขั้น 9

  **ขั้น 1** บนโน้ตบุ๊ก เขียนตาราง เห็นอะไร แปลว่าอะไร จะแก้อะไร ลง `project/USER_TEST_SCRIPT_th.md` ข้อ 6 เลือกแถวที่ติดนานที่สุด

  <img src="../../slides/img/steps/s13/s13-fx-01.webp" alt="ภาพขั้น 1: สคริปต์ทดสอบ ข้อ 6 ตารางแก้ (เลข 1)" width="720">

  *เลข 1 = สคริปต์ทดสอบ ข้อ 6 ตารางแก้*

  **ขั้น 2** ใน **BENTO IDE** แถบบน กด **Welcome**

  <img src="../../slides/img/steps/s13/s13-fx-02.webp" alt="ภาพขั้น 2: BENTO IDE แถบบน ปุ่ม Welcome (เลข 2)" width="720">

  *เลข 2 = BENTO IDE แถบบน ปุ่ม Welcome*

  **ขั้น 3** ใน **BENTO IDE** หน้า Welcome กดการ์ดบอร์ดที่จอเราใช้ (**PSoC Edge Eval Kit** หรือ **BENTO RPi (reTerminal)**)

  <img src="../../slides/img/steps/s13/s13-fx-03.webp" alt="ภาพขั้น 3: หน้า Welcome การ์ด PSoC Edge Eval Kit (เลข 3)" width="720">

  *เลข 3 = หน้า Welcome การ์ด PSoC Edge Eval Kit*

  <img src="../../slides/img/steps/s13/s13-fx-03-b.webp" alt="ภาพขั้น 3: หน้า Welcome การ์ด BENTO RPi reTerminal (เลข 3)" width="720">

  *เลข 3 = หน้า Welcome การ์ด BENTO RPi reTerminal*

  **ขั้น 4** ใน **BENTO IDE** แถบบน กด **Examples**

  <img src="../../slides/img/steps/s13/s13-fx-04.webp" alt="ภาพขั้น 4: BENTO IDE ปุ่ม Examples (เลข 4)" width="720">

  *เลข 4 = BENTO IDE ปุ่ม Examples*

  **ขั้น 5** ใน **BENTO IDE** พิมพ์ `hmi-logistics-scene-basic` ในช่องค้นหา

  <img src="../../slides/img/steps/s13/s13-fx-05.webp" alt="ภาพขั้น 5: ช่องค้นหาตัวอย่าง (เลข 5)" width="720">

  *เลข 5 = ช่องค้นหาตัวอย่าง*

  **ขั้น 6** ใน **BENTO IDE** กดการ์ดตัวอย่างนั้น

  <img src="../../slides/img/steps/s13/s13-fx-06.webp" alt="ภาพขั้น 6: การ์ดตัวอย่าง logistics (เลข 6)" width="720">

  *เลข 6 = การ์ดตัวอย่าง logistics*

  **ขั้น 7** ใน **BENTO IDE** กด **Open in Python** (ถ้าขึ้นกล่อง **แทนที่โค้ดในตัวแก้ไข?** กดปุ่มม่วง **เปิด …**)

  <img src="../../slides/img/steps/s13/s13-fx-07.webp" alt="ภาพขั้น 7: ปุ่ม Open in Python (เลข 7)" width="720">

  *เลข 7 = ปุ่ม Open in Python*

  **ขั้น 8** ใน **BENTO IDE** บรรทัด 182 `label("เตือนเกิน -18", ...)` แก้ `20, T3` เป็น `24, T1`

  <img src="../../slides/img/steps/s13/s13-fx-08.webp" alt="ภาพขั้น 8: โค้ดบรรทัด 182 (เลข 8)" width="720">

  *เลข 8 = โค้ดบรรทัด 182*

  **ขั้น 9** ใน **BENTO Scene** แผงซ้าย **ต่อบอร์ด** กด **▸ วิธีต่อบอร์ดใหม่** (เฉพาะตอนพับอยู่)

  <img src="../../slides/img/steps/s13/s13-fx-09.webp" alt="ภาพขั้น 9: Scene แผงต่อบอร์ด หัวข้อวิธีต่อบอร์ดใหม่ (เลข 9)" width="720">

  *เลข 9 = Scene แผงต่อบอร์ด หัวข้อวิธีต่อบอร์ดใหม่*

  **ขั้น 10** ใน **BENTO Scene** เลื่อนแผงซ้ายลง กดไอคอน **คัดลอก** มุมขวาบนของกล่อง 5 บรรทัด

  <img src="../../slides/img/steps/s13/s13-fx-10.webp" alt="ภาพขั้น 10: Scene ไอคอนคัดลอกของกล่อง 5 บรรทัด (เลข 10)" width="720">

  *เลข 10 = Scene ไอคอนคัดลอกของกล่อง 5 บรรทัด*

  **ขั้น 11** สลับไปหน้าต่าง **BENTO IDE**

  <img src="../../slides/img/steps/s13/s13-fx-11.webp" alt="ภาพขั้น 11: หน้าต่าง BENTO IDE ก่อนวาง (เลข 11)" width="720">

  *เลข 11 = หน้าต่าง BENTO IDE ก่อนวาง*

  **ขั้น 12** ใน **BENTO IDE** ช่องโค้ด ลากเลือกบรรทัด 1–6 (`SCENE_IP = ""` ถึง `PREFIX = "…"`)

  <img src="../../slides/img/steps/s13/s13-fx-12.webp" alt="ภาพขั้น 12: BENTO IDE เลือกบรรทัด 1 ถึง 6 (เลข 12)" width="720">

  *เลข 12 = BENTO IDE เลือกบรรทัด 1 ถึง 6*

  **ขั้น 13** ใน **BENTO IDE** กด Ctrl+V (Mac ⌘V) วาง 5 บรรทัดจากแผง **ต่อบอร์ด** (ขั้น 10) ทับบรรทัด 1–6 ตรวจ: บรรทัด 1 ขึ้นต้น `BROKER =` และมี `PREFIX` บรรทัดเดียว

  <img src="../../slides/img/steps/s13/s13-fx-13.webp" alt="ภาพขั้น 13: BENTO IDE หลังวาง 5 บรรทัด (เลข 13)" width="720">

  *เลข 13 = BENTO IDE หลังวาง 5 บรรทัด (ภาพเป็นระบบตัวอย่างจึงเห็น tiny/ ของเราเป็นคำนำหน้าของสาย)*

  **ขั้น 14** ใน **BENTO IDE** แถบบน กด **Program to Device**

  <img src="../../slides/img/steps/s13/s13-fx-14.webp" alt="ภาพขั้น 14: BENTO IDE ปุ่ม Program to Device (เลข 14)" width="720">

  *เลข 14 = BENTO IDE ปุ่ม Program to Device*

  **ขั้น 15** ใน **BENTO IDE** กล่อง **Replace … on the board?** กด **Replace** (ไม่ขึ้นกล่อง ข้ามได้)

  <img src="../../slides/img/steps/s13/s13-fx-15.webp" alt="ภาพขั้น 15: กล่อง Replace on the board ปุ่ม Replace (เลข 15)" width="720">

  *เลข 15 = กล่อง Replace on the board ปุ่ม Replace*

  **ขั้น 16** ใน **BENTO IDE** กล่อง **Upload Successful** กด **OK**

  <img src="../../slides/img/steps/s13/s13-fx-16.webp" alt="ภาพขั้น 16: กล่อง Upload Successful ปุ่ม OK (เลข 16)" width="720">

  *เลข 16 = กล่อง Upload Successful ปุ่ม OK*

  **ขั้น 17** ที่จอ**บอร์ด** ดูจุดที่แก้ (ป้ายเตือนเกิน -18 ใหญ่และสว่างขึ้น)

  <img src="../../slides/img/steps/s13/s13-fx-17.webp" alt="ภาพขั้น 17: จอ Emulator ป้ายเตือนเกินหลังแก้ (เลข 17)" width="720">

  *เลข 17 = จอ Emulator ป้ายเตือนเกินหลังแก้ (จาก Emulator)*

  **ขั้น 18** ใน **BENTO Scene** แผง **ข้อความ MQTT** ดูว่าค่าของเรายังขึ้น

  <img src="../../slides/img/steps/s13/s13-fx-18.webp" alt="ภาพขั้น 18: Scene แถวข้อความใต้ตัวกรองหัวข้อ (เลข 18)" width="720">

  *เลข 18 = Scene แถวข้อความใต้ตัวกรองหัวข้อ (ภาพมีแต่แถวของ Scene ของเราต้องมีแถวที่ ที่มา เป็น บอร์ด)*

  **ขั้น 19** บนโน้ตบุ๊ก ให้ผู้ทดสอบทำงานเดิมอีกรอบ จับเวลา จดใบงาน dt-5 ข้อ 2 ช่อง **ใช้เวลา** เป็น "รอบ 1 / รอบ 2"

  <img src="../../slides/img/steps/s13/s13-fx-19.webp" alt="ภาพขั้น 19: ใบงาน dt-5 ช่องใช้เวลา (เลข 19)" width="720">

  *เลข 19 = ใบงาน dt-5 ช่องใช้เวลา*

  ลิงก์ของขั้น 1, 5 และ 19: [สคริปต์ทดสอบ ข้อ 6](../../project/USER_TEST_SCRIPT_th.md) [`hmi-logistics-scene-basic`](https://ide.bentoedge.com/?example=hmi-logistics-scene-basic) [ใบงาน dt-5](../../design-thinking/dt-5-test_th.md) แก้แอป ให้โหลดหน้าแอปใหม่

  | เห็นอะไร | แปลว่าอะไร | จะแก้อะไร |
  |---|---|---|
  | มองหาเกณฑ์เตือนนาน ถามว่า "เตือนที่กี่องศา" | ป้าย **เตือนเกิน -18** ตัวเล็กสีจาง | บรรทัด 182 `20, T3` เป็น `24, T1` |
  | แตะป้ายสถานะ 3 ครั้ง | ป้ายดูเหมือนปุ่ม | ป้ายเป็นแถบสีเรียบ ปุ่มจริงมีขอบ |
  | "สีเหลืองนี่เสียหรือยัง" | สีไม่บอกความหมาย | เพิ่มคำ "เฝ้าระวัง" ข้างสี |

  *ตารางตัวอย่าง แถวแรกทำตามได้จริงในขั้น 8*

- **ควรเห็น:** งานที่เคยติด ทำได้ในรอบที่ 2 (ดูเวลาในใบงาน)
- **ผ่านเมื่อ:** งานที่เคยไม่สำเร็จหรือช้า สำเร็จหรือเร็วขึ้นในรอบที่ 2 และชี้บรรทัดที่แก้ให้โค้ชดูได้ (นับเป็นของที่ฉันทำเอง 1 อย่าง)
- **ถ้าไม่เห็นแบบนี้:** ไม่รู้จะแก้อะไร เลือกจุดที่ผู้ทดสอบลังเลนานที่สุด แล้วแก้ขนาด สี หรือคำของป้ายตรงนั้น 1 บรรทัดแบบแถวแรกของตาราง รอบ 2 ยังช้าเท่าเดิม แปลว่าแก้ผิดจุด กลับไปดูคำพูดคำต่อคำในใบงาน

### จอแย่ vs จอดี: หาเกณฑ์เตือนไม่เจอ กับจอที่แก้ 1 จุดแล้วจับเวลาซ้ำ
- **ก่อน:** `hmi-logistics-scene-basic` ตามตัวอย่าง จุดที่อ่านยาก: ป้าย **เตือนเกิน -18** ตัวเล็กสีจาง สมมติว่าผู้ทดสอบหาไม่เจอ
- **หลัง:** แก้ 1 จุด บรรทัด 182 `20, T3` เป็น `24, T1` แล้วใน **BENTO IDE** กด **Program to Device** ทำเองได้ (บอร์ดมีปัญหา: **▶ Run on Emulator**) จากนั้นให้ผู้ทดสอบทำงานเดิมแล้วจับเวลาซ้ำ
- **หลัก:** ภาพคู่นี้คอร์สทำขึ้นเป็นตัวอย่าง ไม่ใช่ผลทดสอบจริง เวลารอบ 1 กับรอบ 2 ต้องมาจากการจับเวลาของเราเอง ไม่ใช่ความรู้สึกว่า "ดูดีขึ้น" ถ้าจุดที่แก้เป็นเรื่องสี ให้ค่าปกติเป็นสีเทา ใช้สีเฉพาะตอนผิดปกติ และมีคำกำกับข้างสีเสมอ
- **คำถาม:** อันไหนที่โรงงาน/SME ยอมจ่าย เพราะอะไร
- **ลองคิดต่อ (ข้อสันนิษฐาน ไม่ใช่ข้อเท็จจริง):** เวลาทำงานที่สั้นลงต่อกะ ซึ่งเป็นตัวเลขที่เอาไปเสนอขายได้. เห็นด้วยไหม เพราะอะไร

<img src="../../slides/img/steps/s13/s13-pvg-poor.webp" alt="ก่อนแก้ กรอบ A ครอบทั้งจอ ป้ายเตือนเกิน -18 ตัวเล็กสีจาง" width="720">

*ก่อน: กรอบ A คือทั้งจอ ลองหาป้าย **เตือนเกิน -18** ใต้แถบอุณหภูมิ ตัวเล็กสีจาง*

<img src="../../slides/img/steps/s13/s13-pvg-good.webp" alt="หลังแก้บรรทัด 182 กรอบ A ครอบทั้งจอ ป้ายเตือนเกิน -18 ใหญ่และสว่างขึ้น" width="720">

*หลัง: กรอบ A คือทั้งจอเดิม ป้าย **เตือนเกิน -18** ใหญ่และสว่างขึ้น*

### LVGL ขั้น 10: บันทึกเหตุการณ์บนจอ และกันแตะพลาดตอนมือเปียก
- **เป้า:** ทำให้ผู้ทดสอบย้อนดูได้ว่าอะไรเกิดก่อนหลัง และบอกระดับด้วยเส้นใต้ ไม่ใช่สีอย่างเดียว
- **ทำ:** (บอร์ดมีปัญหา: แทนขั้น 6–11 กด **▶ Run on Emulator**)

  **ขั้น 1** ใน **BENTO IDE** แถบบน กด **Welcome** ดูว่าเลือก **PSoC Edge Eval Kit**

  <img src="../../slides/img/steps/s13/s13-lv-01.webp" alt="ภาพขั้น 1: ปุ่ม Welcome (เลข 1)" width="720">

  *เลข 1 = ปุ่ม Welcome*

  **ขั้น 2** ใน **BENTO IDE** แถบบน กด **Examples**

  <img src="../../slides/img/steps/s13/s13-lv-02.webp" alt="ภาพขั้น 2: BENTO IDE ปุ่ม Examples (เลข 2)" width="720">

  *เลข 2 = BENTO IDE ปุ่ม Examples*

  **ขั้น 3** ใน **BENTO IDE** พิมพ์ [`aiot-s12-07-spangroup-event-log`](https://ide.bentoedge.com/?example=aiot-s12-07-spangroup-event-log) ในช่องค้นหา

  <img src="../../slides/img/steps/s13/s13-lv-03.webp" alt="ภาพขั้น 3: ช่องค้นหาตัวอย่าง event log (เลข 3)" width="720">

  *เลข 3 = ช่องค้นหาตัวอย่าง event log*

  **ขั้น 4** ใน **BENTO IDE** กดการ์ดตัวอย่างนั้น

  <img src="../../slides/img/steps/s13/s13-lv-04.webp" alt="ภาพขั้น 4: การ์ดตัวอย่าง event log (เลข 4)" width="720">

  *เลข 4 = การ์ดตัวอย่าง event log*

  **ขั้น 5** ใน **BENTO IDE** กด **Open in Python** (ถ้าขึ้นกล่อง **แทนที่โค้ดในตัวแก้ไข?** กดปุ่มม่วง **เปิด …**)

  <img src="../../slides/img/steps/s13/s13-lv-05.webp" alt="ภาพขั้น 5: ปุ่ม Open in Python (เลข 5)" width="720">

  *เลข 5 = ปุ่ม Open in Python*

  > **เช็กก่อนต่อบอร์ด:** ที่จอบอร์ด หน้า Home › การ์ด **BENTO Playground** ถ้ายังมีโปรแกรมเก่ารันอยู่ ให้ลบก่อน
  > - กดปุ่มถังขยะที่แถวบนของหน้า (ถ้าขึ้น **Tap again** ให้กดซ้ำ)
  > - ถ้าโปรแกรมเต็มจอ ให้แตะมุมซ้ายบนของจอ › **Delete** › **Tap again**
  >
  > บอร์ดจะเริ่มใหม่เอง ถ้าข้ามขั้นนี้ TERMINAL จะขึ้น `[MQTT] Connecting to …` เองทั้งที่ยังไม่ได้รันอะไร

  **ขั้น 6** ใน **BENTO IDE** มุมขวาบน กด **Connect** (ต่อค้างอยู่แล้ว ข้าม 3 ขั้นนี้ได้)

  <img src="../../slides/img/steps/s13/s13-lv-06.webp" alt="ภาพขั้น 6: BENTO IDE ปุ่ม Connect (เลข 6)" width="720">

  *เลข 6 = BENTO IDE ปุ่ม Connect*

  **ขั้น 7** ใน **Chrome** กล่องที่เด้งขึ้น เลือก **KitProg3 CMSIS-DAP**

  <img src="../../slides/img/steps/s13/s13-lv-07.webp" alt="ภาพขั้น 7: กล่องเลือกพอร์ตของ Chrome แถว KitProg3 CMSIS-DAP (เลข 7)" width="720">

  *เลข 7 = กล่องเลือกพอร์ตของ Chrome แถว KitProg3 CMSIS-DAP*

  **ขั้น 8** ใน **Chrome** กล่องเดิม กด **Connect**

  <img src="../../slides/img/steps/s13/s13-lv-08.webp" alt="ภาพขั้น 8: กล่องเลือกพอร์ต ปุ่ม Connect (เลข 8)" width="720">

  *เลข 8 = กล่องเลือกพอร์ต ปุ่ม Connect*

  **ขั้น 9** ใน **BENTO IDE** แถบบน กด **Program to Device**

  <img src="../../slides/img/steps/s13/s13-lv-09.webp" alt="ภาพขั้น 9: BENTO IDE ปุ่ม Program to Device (เลข 9)" width="720">

  *เลข 9 = BENTO IDE ปุ่ม Program to Device*

  **ขั้น 10** ใน **BENTO IDE** กล่อง **Replace … on the board?** กด **Replace** (ไม่ขึ้นกล่อง ข้ามได้)

  <img src="../../slides/img/steps/s13/s13-lv-10.webp" alt="ภาพขั้น 10: กล่อง Replace on the board ปุ่ม Replace (เลข 10)" width="720">

  *เลข 10 = กล่อง Replace on the board ปุ่ม Replace*

  **ขั้น 11** ใน **BENTO IDE** กล่อง **Upload Successful** กด **OK**

  <img src="../../slides/img/steps/s13/s13-lv-11.webp" alt="ภาพขั้น 11: กล่อง Upload Successful ปุ่ม OK (เลข 11)" width="720">

  *เลข 11 = กล่อง Upload Successful ปุ่ม OK*

  <img src="../../slides/img/ex/aiot-s12-07-spangroup-event-log.webp" alt="จอบันทึกเหตุการณ์ บรรทัดแรก 3 s ปกติ เริ่มทำงาน รอบส่ง 5 วินาที" width="640">

  *ตอนเริ่ม จอมีบรรทัดแรกบรรทัดเดียว ภาพจาก BENTO Emulator*

  **ขั้น 12** ที่จอ **Eva Kit** **ทาย** หรี่ตาดู บรรทัดไหนยังโดด แล้วรอราว 1 นาทีให้บรรทัดเพิ่ม

  <img src="../../slides/img/steps/s13/s13-lv-12.webp" alt="ภาพขั้น 12: จอบันทึกเหตุการณ์ใน Emulator (เลข 12)" width="720">

  *เลข 12 = จอบันทึกเหตุการณ์ใน Emulator (จาก Emulator)*

  **ขั้น 13** ใน **BENTO IDE** **อ่าน** `log.pen(...)` มีผลกับท่อนที่เติมหลังจากนั้น ไม่ใช่ท่อนเดิม

  <img src="../../slides/img/steps/s13/s13-lv-13.webp" alt="ภาพขั้น 13: โค้ดบรรทัด log.pen (เลข 13)" width="720">

  *เลข 13 = โค้ดบรรทัด log.pen*

  <img src="../../slides/img/steps/s13/s13-crop-eventlog-markers.webp" alt="แถวบันทึกเหตุการณ์ A เวลาสีจาง B คำระดับสีเขียว C เนื้อความสีปกติ" width="720">

  ***A** `log.pen(COL_DIM)` ทำให้เวลาเป็นสีจาง **B** `log.pen(color)` ทำให้คำระดับ "ปกติ" เป็นสีเขียว (`decor` ใน `log.add_span(level, 24, decor)` ขีดเส้นใต้เฉพาะแถวเฝ้าระวังกับผิดปกติ) **C** `log.pen(COL_TEXT)` ทำให้เนื้อความกลับเป็นสีปกติ*

  **ขั้น 14** ใน **BENTO IDE** **แก้ 1 จุด** บรรทัด 94 `add_span` ท่อนที่สอง เอา `decor` ออก

  <img src="../../slides/img/steps/s13/s13-lv-14.webp" alt="ภาพขั้น 14: โค้ดบรรทัด add_span ที่มี decor (เลข 14)" width="720">

  *เลข 14 = โค้ดบรรทัด add_span ที่มี decor*

  **ขั้น 15** ใน **BENTO IDE** แถบบน กด **Program to Device**

  <img src="../../slides/img/steps/s13/s13-lv-15.webp" alt="ภาพขั้น 15: BENTO IDE ปุ่ม Program to Device (เลข 15)" width="720">

  *เลข 15 = BENTO IDE ปุ่ม Program to Device*

  **ขั้น 16** ใน **BENTO IDE** กล่อง **Replace … on the board?** กด **Replace** (ไม่ขึ้นกล่อง ข้ามได้)

  <img src="../../slides/img/steps/s13/s13-lv-16.webp" alt="ภาพขั้น 16: กล่อง Replace on the board ปุ่ม Replace (เลข 16)" width="720">

  *เลข 16 = กล่อง Replace on the board ปุ่ม Replace*

  **ขั้น 17** ใน **BENTO IDE** กล่อง **Upload Successful** กด **OK**

  <img src="../../slides/img/steps/s13/s13-lv-17.webp" alt="ภาพขั้น 17: กล่อง Upload Successful ปุ่ม OK (เลข 17)" width="720">

  *เลข 17 = กล่อง Upload Successful ปุ่ม OK*

  **ขั้น 18** ที่จอ **Eva Kit** ดูว่าเหลือแค่สีบอกระดับ

  <img src="../../slides/img/steps/s13/s13-lv-18.webp" alt="ภาพขั้น 18: จอบันทึกเหตุการณ์ใน Emulator (เลข 18)" width="720">

  *เลข 18 = จอหลังเอา decor ออก ไม่มีเส้นใต้ (จาก Emulator)*

- **ควรเห็น:** บรรทัดใหม่ขึ้นทีละบรรทัด จอเก็บแค่ 5 บรรทัดล่าสุด เวลาเป็นตัวเล็กสีจาง คำ เฝ้าระวัง กับ ผิดปกติ มีเส้นใต้

- **มือเปียก:** ตัวอย่าง [`aiot-s05-02-capsense-menu-wet-hand`](https://ide.bentoedge.com/?example=aiot-s05-02-capsense-menu-wet-hand&board=ifx.psoc_edge_e84.eval_epc2) น้ำบนแผ่นสัมผัสถูกอ่านเป็นนิ้วแตะค้าง ไฟล์นับรอบที่แตะค้าง ถ้าถึงเกณฑ์ จอขึ้น "แตะค้างผิดปกติ เช็ดแผ่นสัมผัส" และไฟ LED ติด (ลองเองในความสามารถเพิ่มเติม)
- **ข้อจำกัดของ `ui`:** สองตัวอย่างนี้ใช้คำสั่ง `ui` ที่เรามี (SpanGroup ป้าย แถบ และเสียง) ส่วน style, flex/grid, `lv_timer` และการเลือกฟอนต์ของ LVGL ตัวเต็ม `ui` ไม่มี ดูเป็นแนวคิดจากแผนภาพในสไลด์

### ส่งค่า Eva แทนเซนเซอร์ 1 ตัว (ผสมจริง + จำลอง ขั้น C)
- **เป้า:** ค่าจริงจาก Eva ขึ้นแทนเซนเซอร์ 1 ตัวในระบบ ตัวอื่นยังจำลอง
- **ทำ:** ทำตามขั้น C ในหน้า [ผสมจริง + จำลอง](../../tracks/HYBRID_th.md) (ฟาร์มผัก ความชื้นดิน) ส่ง `{"soil": ค่า}` ไปหัวข้อ `farm/field/soil1` แล้วใน **BENTO Scene** กด **ใช้ค่าจากบอร์ด** ที่แถว **ความชื้นดิน** กับดัก: คีย์ต้องเป็น `soil` ไม่ใช่ `moisture` ถ้าผิดอุปกรณ์ค้าง **รอบอร์ด**
- **บอร์ดมีปัญหา:** ขั้นนี้ต้องใช้ Eva Kit จริง ให้อ่านขั้น C ในหน้า HYBRID

- **ควรเห็น:** ตัวนับขึ้น `จำลอง 3 · รอบอร์ด 0 · รับจากบอร์ดแล้ว 1` และเกจขึ้น **จริง** (ภาพถ่ายส่งโค้ช) ผ่านเมื่อส่งภาพถ่ายให้โค้ชได้ สายอื่นเลือกเซนเซอร์ที่จดไว้ในคาบ 3 และถามโค้ชหาคีย์ของระบบ
- **อ่านต่อ:** [ผสมจริง + จำลอง](../../tracks/HYBRID_th.md)

### ใช้โบรกเกอร์ห้องเรียน broker.bentoedge.com
- **เป้า:** รู้ว่า MVP ใช้ broker ของ Scene
- **ทำ:** Eva Kit และ reTerminal ใช้ broker ของ Scene ที่จับคู่ ตามเดิม ไม่ต้องพิมพ์ broker โบรกเกอร์ห้องเรียน ทางหลักบนโบรกเกอร์ห้องเรียนคือ TLS พอร์ต `8886` (ใบรับรองสาธารณะ ไม่ต้องติดตั้งไฟล์) ใช้ได้กับ Eva Kit ส่วน reTerminal โมดูล MQTT ใช้พอร์ต `1884` (ไม่เข้ารหัส) โค้ชบอกค่าที่ใช้ Eva Kit ต้องเฟิร์มแวร์ 1.13.4 ขึ้นไป และต่อได้เฉพาะ `broker.bentoedge.com` โฮสต์อื่นยังขึ้น `no CA from pairing` เฟิร์มแวร์เก่ากว่านั้นและ reTerminal ใช้ทางสำรองพอร์ต `1884` (ไม่เข้ารหัส ใช้เฉพาะรหัสห้องเรียน) รูปแบบเต็มอยู่ในลิงก์ "ค่าที่ต้องใช้" ด้านล่าง
- **ผ่านเมื่อ:** บอกได้ว่า MVP ต่อ broker ของ Scene
- **อ่านต่อ:** [ค่าที่ต้องใช้ topic และเมื่อต่อไม่ได้](../../tracks/CLASS_BROKER_th.md)

### ใส่ยืนยัน N รอบใน `on_<id>()` แล้วดูว่าภารกิจของสายเรายังทันเวลา
- **เป้า:** ใส่การยืนยัน N รอบของกิจกรรม 2 ลงใน `on_<id ของภารกิจ>()` แล้วดูว่ายังทันเวลาที่ภารกิจกำหนด
- **ทำ:**
  - ขั้น 1: อ่านข้อของภารกิจที่ขึ้นต้นว่า **ภายใน … วินาที** จดเวลาที่ภารกิจให้
  - ขั้น 2: แก้ `on_<id ของภารกิจ>()` ให้นับรอบที่เงื่อนไขเป็นจริงติดกัน และคืน `True` เมื่อครบ N รอบ แบบในภาพ (N = 2)
  - ขั้น 3: ใน **BENTO IDE** กด **▶ Run on Emulator** (ต่อ Scene ตามกิจกรรม 1 ภารกิจ ขั้น 5–12) แล้วใน **BENTO Scene** แท็บ **ภารกิจ** กด **เริ่ม** (กลุ่ม A เปิดสวิตช์ 0 และ 1 ของ PLC ก่อน) <!-- emu-ok: ภารกิจของสายตัดสินจาก Emulator ที่ต่อ Scene -->
  - ขั้น 4: ลองเพิ่ม N แล้วรันซ้ำ หา N ที่มากที่สุดที่ยังผ่าน

  <img src="../../slides/img/steps/s13/s13-crop-confirm-code.webp" alt="A on_curtain_stop ที่แก้ให้นับ lc_n แล้วคืน True เมื่อเห็นม่านถูกบัง 2 รอบติด B การ์ดภารกิจม่านแสงถูกบัง ผ่าน ข้อภายใน 3 วินาที" width="720">

  ***A** `on_curtain_stop()` นับรอบ คืน `True` เมื่อม่านถูกบัง 2 รอบติด **B** การ์ดภารกิจยังผ่าน: `light_curtain_trip` ผ่านที่ 1.5 วินาที (ให้ภายใน 3 วินาที) ภาพตัวอย่างจากสายเครื่องจักร บน BENTO Scene 0.7.4 ใช้ดูหน้าตาเท่านั้น ไม่ใช่ผลจากบอร์ดจริง*

- **ควรเห็น:** การ์ดภารกิจขึ้นผลอย่างใดอย่างหนึ่ง ผ่าน, ไม่ผ่าน หรือยังตัดสินไม่ได้ ผลของสายเราโค้ชเฉลยบนจอ ขั้นนี้ใช้ Emulator อยู่แล้ว ไม่ต้องใช้บอร์ด
- **ผ่านเมื่อ:** ภาพโค้ดที่แก้ ภาพผลภารกิจ และบอกได้ว่า N เท่าไรที่เริ่มไม่ทันเวลา เพราะอะไร
- **ติดขัด:** กด **เริ่ม** แล้วภารกิจไม่เริ่มนับ ถ้าเครื่องอัดเคยถูกล็อก ให้สลับสวิตช์ **Cycle req** ในแผงรีจิสเตอร์ PLC ใหม่หนึ่งครั้ง

### ความสามารถเพิ่มเติม (ไม่บังคับ) และลองต่อเอง
- **บันทึกเหตุการณ์บนจอของ MVP เรา:** ใช้แบบจาก [`aiot-s12-07-spangroup-event-log`](https://ide.bentoedge.com/?example=aiot-s12-07-spangroup-event-log) ทำแถบบันทึกเหตุการณ์ (เวลาและเหตุ) บนจอของเราเอง เพื่อให้ผู้ใช้ย้อนดูได้ว่าเกิดอะไรก่อนหลัง
- **ลองต่อเอง: เมนูสัมผัสสองปุ่มกับมือเปียก** ตัวอย่าง [`aiot-s05-02-capsense-menu-wet-hand`](https://ide.bentoedge.com/?example=aiot-s05-02-capsense-menu-wet-hand&board=ifx.psoc_edge_e84.eval_epc2) ใน **BENTO IDE** กด **Program to Device** ลง Eva Kit แตะ CAP1 กับ CAP2 บนบอร์ด เลื่อนเมนู (บอร์ดมีปัญหา: แตะที่แผง **HW** ของ Emulator) แล้วอ่านหัวไฟล์ว่าทำไมน้ำบนแผ่นสัมผัสทำให้เครื่องคิดว่ามีนิ้วแตะค้าง ใช้จริง: แผงตู้กดน้ำหรือเครื่องล้างจานที่ต้องเช็ดได้ทั้งแผง

  <img src="../../slides/img/ex/aiot-s05-02-capsense-menu-wet-hand.webp" alt="จอเมนูสัมผัสสองปุ่ม CAP1 เลื่อนขึ้น CAP2 เลื่อนลง ตัวนับแตะค้าง 0 / 40" width="640">

  *เมนูสี่รายการ และตัวนับ **แตะค้างมาแล้วกี่รอบ** ภาพจาก BENTO Emulator*


### การบ้าน: ดูวิดีโอ 3 เรื่อง แล้วตอบเรื่องละ 1 ข้อ
| วิดีโอ | ดูแล้วตอบ |
|---|---|
| [Michael Seibel - How to Plan an MVP](https://www.youtube.com/watch?v=1hHMwLxN6EM) ช่อง Y Combinator ราว 14 นาที | ระดับ 1 ของเราตัดอะไรออกได้อีก โดยยังพิสูจน์ได้ว่าค่าผ่านครบ 4 ชิ้น |
| [Usability Test Facilitation: 6 Mistakes to Avoid](https://www.youtube.com/watch?v=LKaCtvvhbcg) ช่อง NNgroup ราว 6 นาที | ตอนผู้ใช้ติด เราควรพูดอะไร และไม่ควรพูดอะไร |
| [Usability Testing 101](https://www.youtube.com/watch?v=n8MnoJyl3W4) ช่อง NNgroup ราว 2 นาที | งานที่เราจะให้ผู้ใช้ลองทำกับ MVP ของเรา 1 งาน คืออะไร และเราจะดูอะไรระหว่างเขาทำ |

## 5. Design Thinking สัปดาห์นี้
ขั้น: **Test** ใช้ใบงาน [`design-thinking/dt-5-test_th.md`](../../design-thinking/dt-5-test_th.md) และสคริปต์ [`project/USER_TEST_SCRIPT_th.md`](../../project/USER_TEST_SCRIPT_th.md)

วันนี้ทำให้ครบ 1 รอบ: ทดสอบ สังเกต แก้ แล้วทดสอบซ้ำ
ถ้ามีเวลาในสัปดาห์ ทดสอบกับคนหน้างานจริงอีก 1 คน

## 6. คลิปประจำสัปดาห์ (ส่งก่อนคาบถัดไป)

**คลิปลงมือ** คาบนี้ทำ MVP ให้ครบระดับ 1 แล้วให้ผู้ใช้จริงลอง งานหลักคือลงมือแก้จากสิ่งที่เห็นตอนทดสอบ

**โจทย์:** MVP ครบ 4 ชิ้นกับผู้ใช้คนแรก: ผู้ทดสอบทำอะไรไม่ได้หรือพูดอะไร 1 อย่าง คุณแยกสิ่งที่เห็นออกจากสิ่งที่ตีความอย่างไร แก้จุดไหน และทดสอบซ้ำแล้วเป็นอย่างไร

เล่าให้เพื่อนที่ยังไม่เคยทำฟัง 4 เรื่อง

1. **ทำอะไรให้รันได้** บนบอร์ดจริงหรือใน Scene ให้เพื่อนเห็นผลที่ได้ (บอร์ดมีปัญหา: BENTO Emulator)
2. **คิดอย่างไร** ทำไมเลือกทางนี้ และลองอะไรก่อน
3. **ติดตรงไหน** อาการที่เห็นจริง เช่น ข้อความบนจอหรือใน TERMINAL
4. **แก้อย่างไร** ลองอะไรแล้วอะไรได้ผล ครั้งหน้าจะทำอย่างไร

- ยาวไม่เกิน 2:00 นาที · แนะนำแนวตั้ง 9:16 (แนวนอนก็ได้)
- ส่งที่ [space.bentoedge.com](https://space.bentoedge.com) ด้วยบัญชี @go.buu.ac.th (วิธีโพสต์: สไลด์คาบ 1 และ [clips/README_th.md](../../clips/README_th.md))
- สิ่งที่ห้ามมีในคลิปมีเท่านี้: รหัส Wi-Fi ความลับ (รหัสผ่าน PIN รหัสจับคู่ รหัสกลุ่ม โทเคน) และข้อมูลส่วนตัวของคนอื่น
- กติกาเต็มและวิธีสุ่ม: [clips/README_th.md](../../clips/README_th.md)

## 7. สรุปท้ายคาบ (5 นาที)
จดกิจกรรมที่ผ่าน (0–5) ความมั่นใจ (1–5) และผู้ใช้สอนอะไรเรา 1 ประโยค แล้วเขียนสถานะงาน 3 บรรทัด
- **ทำแล้ว:** 1 บรรทัด
- **ติดอยู่:** 1 บรรทัด
- **ต่อไป:** 1 บรรทัด (คาบหน้าจะทำให้อะไรเสถียรขึ้น)

## 8. ติดขัด?
| อาการ | ลองทำ |
|---|---|
| Scene ไม่เห็นข้อความจาก Eva Kit | เทียบ `BROKER` `BROKER_PORT` และ `PREFIX` บนสุดของไฟล์กับกล่อง 5 บรรทัดในแผง **ต่อบอร์ด** ต้องตรงทุกตัว (พอร์ตต่างกันในแต่ละเครื่อง ดูจากแผงต่อบอร์ด) ไม่ตรง: ใน **BENTO Scene** คัดลอกกล่อง 5 บรรทัดนั้นใหม่ แล้วใน **BENTO IDE** ลากเลือกตั้งแต่บรรทัด `BROKER =` ถึง `PREFIX =` ในไฟล์ แล้ววาง 5 บรรทัดนั้นทับ (ตรวจ: บรรทัด 1 ขึ้นต้น `BROKER =` และมีบรรทัด `PREFIX` บรรทัดเดียว) และอย่าพิมพ์ IP เอง เพราะ IP ผิดทำให้ MQTT ค้างนาน |
| บอร์ดต่อติดแล้วหลุดสลับกันกับของเพื่อน | สาเหตุคือ client id ซ้ำ บอร์ดที่จับคู่แล้วต่อด้วย `client_id=None` และใช้ชื่อที่จับคู่เป็น client id (กติกาข้อ 4 ในตาราง 4.0 ของใบงานคาบ 11) ส่วนตัวที่ไม่จับคู่ เช่น แอป ห้ามซ้ำกับตัวอื่นและยาวไม่เกิน 23 ไบต์ ดูตัวอย่าง [`aiot-s10-07-disconnect-frees-id`](https://ide.bentoedge.com/?example=aiot-s10-07-disconnect-frees-id) |
| จอ reTerminal ขึ้นป้าย SIM เหลือง | `BROKER` ยังว่าง (ยังไม่ได้วาง 5 บรรทัดจากแผงต่อบอร์ด) หรือยังต่อ Scene ไม่ได้ จอยังใช้ทดสอบกับผู้ใช้ได้ |
| ผู้ทดสอบทำงาน 1 ไม่ได้เลย | จดไว้ นี่คือสิ่งที่ต้องแก้เป็นข้อแรก |
| ไม่มีคนหน้างานจริง | ทดสอบกับเพื่อนต่างสายวันนี้ แล้วโทรวิดีโอกับคนหน้างานระหว่างสัปดาห์ |
| กฎยืนยัน N รอบทำให้เตือนช้าเกินไป | ลด N หรืออ่านค่าถี่ขึ้น (ลด `READ_MS`) แล้วบอกเหตุผลด้วยตัวเลข |
| reTerminal ไม่เห็นค่าของ Eva Kit | เปิดหน้าแอปโหมด scene ของคาบ 12 ค้างไว้บนโน้ตบุ๊ก Scene ปิดหน้านี้เมื่อไร reTerminal จะไม่เห็นค่าของ Eva Kit แล้วใน **BENTO Scene** ตรวจว่า reTerminal จับคู่แล้วเป็น **ผู้ควบคุม** ติ๊กหัวข้อของบอร์ดแล้ว และชื่อตรงกับ `CLIENT` ในโค้ด (หัวข้อ "จับคู่ reTerminal กับ BENTO Scene") |
| ไม่เห็นแผงข้อความ MQTT ใน Scene | ใน **BENTO Scene** เปิดสวิตช์ **แผงช่าง** ที่แถบบนก่อน แผงนี้จึงขึ้น |
| วางแล้วได้แค่ IP บรรทัดเดียว | ใช้ไอคอน **คัดลอก** มุมขวาบนของกล่อง 5 บรรทัด ไอคอนข้าง IP คัดลอกแค่ IP |
| ไฟล์ที่ยังไม่เคยวาง 5 บรรทัด เช่น `s11_eva_field_node.py` | ใน **BENTO Scene** คัดลอกกล่อง 5 บรรทัดจากแผง **ต่อบอร์ด** แล้วใน **BENTO IDE** ลากเลือกบรรทัด 1–6 (ตั้งแต่ `SCENE_IP = ""` ถึง `PREFIX = "…"`) แล้ววาง 5 บรรทัดนั้นทับ ตรวจ: บรรทัด 1 ขึ้นต้น `BROKER =` และมีบรรทัด `PREFIX` บรรทัดเดียว |
| กดรับทราบจากมือถือทางสะพานแล้วบอร์ดไม่ตอบ | มือถือทางสะพานอ่านอย่างเดียว กดจากแอปโหมด scene บนโน้ตบุ๊ก Scene หรือกด F1 บน reTerminal |
| ไล่แล้วยังหาไม่เจอว่า topic ผิดตรงไหน | เทียบกับตาราง topic ใน [ใบงาน DT ขั้น 4](../../design-thinking/dt-4-prototype_th.md) หรือให้เพื่อนสายเดียวกันดู |
| เขียนงานในสคริปต์แล้วยังมีคำเทคนิค | ดูตัวอย่างงานของสายห้องเย็นในสคริปต์ หรือให้เพื่อนต่างสายอ่าน ถ้าเขาไม่เข้าใจ ให้เขียนใหม่ |
| เหลือสามคน จับคู่ทดสอบไม่ลงตัว | เวียนกันเป็นวง A ไป B ไป C แล้ววนกลับ A คนละ 10 นาที |
| มีคนหน้างานจริงมาให้ทดสอบ | ทดสอบกับเขาแทนเพื่อนต่างสาย |
| ระหว่างทดสอบอยากเข้าไปช่วย หรือจดไม่ทัน | ดูข้อ "ห้าม" ในสคริปต์ และให้เพื่อนสายเดียวกันเป็นคนจดแทน |

<img src="../../slides/img/ex/aiot-s10-07-disconnect-frees-id.webp" alt="ตัวอย่างบอกลาให้ถูกวิธีแล้วกลับมาใหม่ ชื่อว่างทันทีหลังบอกลา" width="640">

*client id ซ้ำ: ตัวอย่าง `aiot-s10-07-disconnect-frees-id` บอกลา (`disconnect()`) แล้วชื่อเดิมต่อกลับได้ ภาพจาก BENTO Emulator*
