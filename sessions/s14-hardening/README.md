# คาบที่ 14 ทำให้เสถียรและปลอดภัย แล้วซ้อมสาธิต

> **ชุดเก่า ไม่ใช้อ้างอิง** · ชุดปัจจุบันของคาบ 14: [สไลด์](../../slides/v2-s14.html) · [ใบงาน](../../worksheets/v2-s14.md)

- **หลักสูตร:** Embedded Systems Integration
- **คาบที่:** 14 จาก 15 ใช้เวลา 3 ชั่วโมง
- **อุปกรณ์:** Eva Kit, reTerminal, BENTO Scene บนโน้ตบุ๊ก และ Mobile App
- **สไลด์:** [slides/esi-s14.html](../../slides/esi-s14.html)

<!-- glance -->
<img src="../../slides/img/ex/aiot-s12-05-hmi-survives-offline.webp" alt="ภาพหน้าจอของจริงที่เกี่ยวกับคาบนี้" width="560">

**ตอนจบคาบ เราจะได้:** MVP ที่หลุดแล้วต่อเองได้ และจอบอกได้เมื่อข้อมูลขาด

| ชอบลงมือก่อน | ชอบอ่านหลักก่อน | ชอบดูตัวอย่างก่อน |
|---|---|---|
| เปิด `aiot-s12-03-reconnect-backoff` กด Open in Python แล้วกด Program to Device ลง Eva Kit (บอร์ดมีปัญหา: กด Run on Emulator) | อ่านหน้า "heartbeat" ในสไลด์ก่อน แล้วค่อยเริ่มกิจกรรม 1 | ดูภาพด้านบน แล้วบอกตัวเองว่าจอนี้ตอบคำถามอะไรให้คนหน้างาน |

ติดตรงไหนแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย
<!-- /glance -->

> หลักของคาบนี้: **เน็ตหลุดได้ แต่จอต้องไม่ดับ**

## 1. เมื่อจบคาบ ทำอะไรได้
- **LO1** ตั้งชื่ออุปกรณ์และ client id ที่ไม่ชนกับใคร ตามกฎของ Scene และบอกได้ว่าถ้าชื่อซ้ำ broker จะทำอะไร
- **LO2** ทำให้ Eva Kit ต่อใหม่เองแบบถอยห่าง (backoff) และส่ง heartbeat แยกจาก alert
- **LO3** ทำให้จอ reTerminal ทำงานต่อได้ตอนเน็ตหลุด และบอกได้ว่าค่าบนจอ "สด" หรือ "ค้าง"
- **LO4** ส่งค่าจาก Eva Kit แบบ MQTTs อ่านแผงความปลอดภัยของ Scene และตรวจจอตามมาตรฐาน 13 ข้อ เฉพาะข้อที่เปลี่ยน
- **LO5** สาธิต MVP 5 นาทีต่อได้แม้มีเหตุขัดข้องกลางทาง
- **LO6** (LVGL ขั้น 11) อธิบายได้ว่าทำไมลูปจอต้องไม่รอเน็ต และทำไมภาพบนจอควรสร้างครั้งเดียวแล้วเปลี่ยนแค่ไอคอนกับสี

### คำศัพท์ 5 คำ
| คำ | ความหมาย |
|---|---|
| ถอยห่าง (backoff) | ต่อใหม่ไม่สำเร็จ รอนานขึ้นเท่าตัวจนถึงเพดาน ต่อได้แล้วกลับไปรอสั้นเท่าเดิม |
| heartbeat | ข้อความ "ยังอยู่" ที่ส่งตามรอบเวลาแม้ค่าไม่เปลี่ยน ฝั่งรับใช้นับว่าอีกฝั่งเงียบไปนานเท่าไร |
| ค่าค้าง | ค่าสุดท้ายที่ไม่อัปเดตแล้ว จอต้องบอกว่าค้าง และค้างมานานเท่าไร |
| client id | ชื่อที่บอร์ดใช้ต่อ broker ห้ามซ้ำกับใคร ถ้าซ้ำ broker เตะตัวเก่าออก |
| รับทราบ | ปุ่มที่ปิดแถบหรือเสียงเตือน ไม่ได้แก้ต้นเหตุ สถานะเตือนอยู่จนเหตุหายจริง |

**สายโซ่ของวันนี้:** I/O → Eva Kit → จอของบอร์ด และ Eva Kit → เราเตอร์ → BENTO Scene → จอ reTerminal กับ Mobile App วันนี้ดูว่าเมื่อเราเตอร์ดับ ทั้งสายเหลืออะไร ส่วนที่อยู่บนบอร์ด (I/O และจอของบอร์ด) ต้องทำงานต่อ (กิจกรรม 3) Eva Kit ถอยห่างแล้วต่อกลับเอง (กิจกรรม 2) ด้วยชื่อที่ไม่ชนใคร (กิจกรรม 1) ส่วนปลายทาง (จอ reTerminal และแอป) ต้องบอกว่าข้อมูลขาด ไม่ใช่โชว์ค่าเก่าเหมือนค่าสด (กิจกรรม 3) และช่องทางจาก Eva Kit ถึง Scene ต้องเข้ารหัส (กิจกรรม 4) โหมดของวันนี้คือการ์ด **บอร์ดจริงใน Wi-Fi เดียวกัน** ในตัวช่วยตั้งค่าของ Scene: ลง Eva Kit ด้วย **Program to Device** จับคู่ reTerminal ด้วย BENTO PIN แล้วถอดปลั๊กเราเตอร์ดูอาการเน็ตหลุดจริง (บอร์ดมีปัญหา: ใช้การ์ด **Emulator บนเครื่องเดียวกัน** ตัวอย่าง `aiot-s12-03-reconnect-backoff` และ `aiot-s12-05-hmi-survives-offline` ใน Emulator ต่อ broker ไม่ได้เพราะชื่อผู้ใช้ยังเป็นตัวยึด จึงเห็นอาการเน็ตหลุดโดยไม่ต้องถอดอะไร)

## 2. จังหวะ 3 ชั่วโมง (โค้ชกับนักกีฬา)
| เวลา | ช่วง | ใครทำอะไร |
|---|---|---|
| 0:00 | ดูคลิปเพื่อนและโค้ชสุ่มถามสด | เปิดคลิปลงมือของคาบ 13 (ผู้ใช้คนแรก) สัก 2–3 คลิป |
| 0:10 | ปูพื้นก่อนลงมือ 3 ภาพ ภาพละราว 4 นาที (โค้ชทำ 1 นาที ผู้เรียนลอง 3 นาที) | ก่อนเริ่ม ลงสำเนา `v_ok` จากคาบ 13 ลง Eva Kit แล้วจดจุดที่ผู้ใช้ลังเลมา 1 จุด ① ต่อใหม่แบบถอยห่าง: กิจกรรม 2 ขั้น 1–6 แล้วถอดปลั๊กเราเตอร์ ② heartbeat กับ alert: เทียบ `SEND_MS` ของ `s11_eva_field_node.py` กับ `EVA_STALE_MS` ของ `s11_reterminal_eva_link.py` (ค่าที่จอ reTerminal ใช้ตัดสินว่า "Eva: ข้อมูลขาด") ③ จอรอดเน็ตหลุด: กิจกรรม 3 ขั้น 1–5 |
| 0:25 | ลงมือ: กิจกรรม 1, 2 และ 3 ตามลำดับ | ชื่อและตัวตน ต่อใหม่แบบถอยห่าง และ heartbeat กับจอรอดเน็ตหลุด แล้วคุยจอแย่ vs จอดี และลองเล่นภาพบนจอ (LVGL ขั้น 11) |
| 1:30 | พัก 10 นาที | ก่อนลุก เซฟสำเนาที่รันได้ และจดว่ากิจกรรม 1–3 ผ่านกี่กิจกรรม |
| 1:40 | ลงมือ: กิจกรรม 4 | ลองเล่นรับทราบไม่เท่ากับแก้ แล้วทำความปลอดภัย: MQTTs บน Eva บทบาท และตรวจ 13 ข้อเฉพาะข้อที่เปลี่ยน |
| 2:20 | งานรวม และด่านของคาบ | ซ้อมสาธิต 5 นาที และซ้อมเหตุขัดข้อง (โค้ชสุ่มถอดของ 1 อย่าง) แล้วโค้ชติ๊กด่านของคาบ 3 ข้อ |
| 2:45 | สรุปท้ายคาบ | ระดับ ความมั่นใจ สถานะ 3 บรรทัด และรายการที่ต้องแก้ก่อน Demo Day วิดีโอ 3 เรื่องดูเป็นการบ้าน |

**ภาพของปูพื้น 3 ภาพ**

<img src="../../slides/img/ex/aiot-s12-03-reconnect-backoff.webp" alt="จอ Emulator ของ aiot-s12-03 สายตอนนี้ online ครั้งถัดไปรออีก 2000 ms และกราฟขั้นบันได" width="720">

*ภาพ 1: ตอนต่อได้ **สายตอนนี้** เป็น online และรอ 2000 ms*

<img src="../../slides/img/ex/aiot-s12-04-heartbeat-and-alert.webp" alt="จอ Emulator ของ aiot-s12-04 beat 2 alert 1 กลั้นไว้ 1" width="720">

*ภาพ 2: **beat** นับตามนาฬิกา **alert** นับตามเหตุการณ์*

<img src="../../slides/img/ex/aiot-s12-05-hmi-survives-offline.webp" alt="จอ Emulator ของ aiot-s12-05 สไลเดอร์ ป้าย net และตัวนับส่งไม่ออก" width="720">

*ภาพ 3: ภาพตอนต่อได้ (net: online ส่งไม่ออก 0) ตอนเน็ตหลุด ตัวนับนี้ไต่ขึ้น*

## 3. เตรียมสนาม (ทำก่อนเริ่มกิจกรรม)
- [ ] MVP ระดับ 1 รันได้ และเซฟสำเนาที่รันได้ล่าสุดของทุกชิ้นแล้ว
- [ ] Eva Kit ผ่านงานรวมคาบ 5 แล้ว (ทาง A จับคู่กับ Scene และต่อพอร์ต TLS ได้ หรือทาง B ซึ่งเป็นทางเลือก ตั้งค่า `tesaiot` กับ CE แล้ว)
- [ ] รู้ชื่ออุปกรณ์ (device id) ของตัวเองที่ไม่ซ้ำกับใคร
- [ ] Scene รุ่นเดียวกับที่จะใช้ใน Demo Day กด **เปลี่ยนระบบ** เลือกระบบของสายเราไว้แล้ว

[ ] ถ้าสายเราใช้ Modbus (reTerminal อ่าน PLC) จับคู่ reTerminal ด้วย BENTO PIN แล้วทำ 12 ขั้นนี้ ไม่มี reTerminal: ข้ามได้ ตัวอย่าง Modbus อ่านใน Emulator เท่านั้น

1. ใน **BENTO Scene** มุมขวาบน กด **ตั้งค่า**

   <img src="../../slides/img/steps/s14/s14-st-prep-01.webp" alt="ปุ่ม ตั้งค่า มุมขวาบนของ Scene เลข 1" width="540">

   เห็น: หน้าต่าง **ตั้งค่า**

2. ใน **BENTO Scene** เมนูซ้ายของหน้าต่าง กด **ความปลอดภัย**

   <img src="../../slides/img/steps/s14/s14-st-prep-02.webp" alt="เมนู ความปลอดภัย ใต้ การเชื่อมต่อ เลข 2" width="492">

   เห็น: หน้า **ความปลอดภัย**

3. ใน **BENTO Scene** เลื่อนลงถึง **การเข้าถึง Modbus** ช่อง **ระบบ** เลือกระบบของเรา

   <img src="../../slides/img/steps/s14/s14-st-prep-03.webp" alt="ช่อง ระบบ ใต้หัวข้อ การเข้าถึง Modbus เลข 3" width="492">

   เห็น: ชื่อระบบของเราในช่อง

4. ใน **BENTO Scene** เปิดสวิตช์ **เปิดเซิร์ฟเวอร์ Modbus ของระบบนี้**

   <img src="../../slides/img/steps/s14/s14-st-prep-04.webp" alt="สวิตช์ เปิดเซิร์ฟเวอร์ Modbus ของระบบนี้ เลข 4" width="552">

   เห็น: สวิตช์เป็นสีส้ม

5. ใน **BENTO Scene** ช่อง **เพิ่มที่อยู่** พิมพ์ IP ของ reTerminal

   <img src="../../slides/img/steps/s14/s14-st-prep-05.webp" alt="ช่อง เพิ่มที่อยู่ (ที่อยู่ตัวอย่างปิดไว้) เลข 5" width="492">

   เห็น: IP อยู่ในช่อง

6. ใน **BENTO Scene** ข้างช่องนั้น กด **เพิ่ม**

   <img src="../../slides/img/steps/s14/s14-st-prep-06.webp" alt="ปุ่ม เพิ่ม ข้างช่องที่อยู่ เลข 6" width="492">

   เห็น: หน้าต่างถามรหัสลับ

7. ใน **BENTO Scene** หน้าต่างยืนยัน พิมพ์รหัสลับของเจ้าของ

   <img src="../../slides/img/steps/s14/s14-st-prep-07.webp" alt="ช่องรหัสลับในหน้าต่างยืนยันว่าเป็นเจ้าของ เลข 7" width="372">

   เห็น: รหัสขึ้นเป็นจุด

8. ใน **BENTO Scene** หน้าต่างเดียวกัน กด **ยืนยันตัวตน**

   <img src="../../slides/img/steps/s14/s14-st-prep-08.webp" alt="ปุ่ม ยืนยันตัวตน เลข 8" width="372">

   เห็น: ที่อยู่ขึ้นใต้ **เครื่องที่เชื่อมต่อได้**

9. ใน **BENTO Scene** มุมขวาของหน้าต่าง กด **✕**

   <img src="../../slides/img/steps/s14/s14-st-prep-09.webp" alt="ปุ่มกากบาทปิดหน้าต่างตั้งค่า เลข 9" width="420">

   เห็น: กลับมาหน้าระบบ

10. ใน **BENTO Scene** แผงซ้าย **ต่อบอร์ด** กดไอคอนคัดลอกข้างกล่อง 5 บรรทัด

    <img src="../../slides/img/steps/s14/s14-st-prep-10.webp" alt="กล่อง 5 บรรทัดในแผง ต่อบอร์ด ปุ่มคัดลอกมุมขวา เลข 10" width="432">

    เห็น: ได้ 5 บรรทัด `BROKER` ถึง `PREFIX` ในคลิปบอร์ด · ภาพคือระบบฟาร์ม PREFIX ของคุณตามระบบที่เปิดอยู่ หลังเปิด Modbus แล้ว `PLC_PORT` ต้องไม่เป็น 0

11. ใน **BENTO IDE** ไฟล์จอ reTerminal ลากเลือกบรรทัด 1–6 (`SCENE_IP` ถึง `PREFIX`) ถ้าเคยวางแล้ว เลือก `BROKER` ถึง `PREFIX`

    <img src="../../slides/img/steps/s14/s14-st-prep-11.webp" alt="หกบรรทัดแรกถูกเลือกเป็นแถบสี เลข 11" width="640">

    เห็น: ช่วงที่เลือกเป็นแถบสี

12. ใน **BENTO IDE** กด **Ctrl+V** (Mac **⌘V**) วาง 5 บรรทัดจากขั้น 10

    <img src="../../slides/img/steps/s14/s14-st-prep-12.webp" alt="ห้าบรรทัดที่วางทับแล้วในตัวแก้โค้ด เลข 12" width="640">

    เห็น: บรรทัด 1 ขึ้นต้น `BROKER =` และมี `PREFIX` บรรทัดเดียว · ภาพคือระบบฟาร์ม ของคุณตามระบบที่เปิดอยู่

## 4. กิจกรรมของวันนี้ (ทำคนเดียวได้ทุกกิจกรรม)
กิจกรรมที่ผ่านคือระดับของวันนี้ (0–5) จดไว้ตอนสรุปท้ายคาบ

ไล่จากกิจกรรม 1 ขึ้นไป เพราะกิจกรรมหลังใช้ของจากกิจกรรมก่อน ติดเกิน 5 นาที อ่านกล่อง **ถ้าไม่เห็นแบบนี้** ท้ายหน้าสไลด์ หรือหัวข้อ "ติดขัด?" ท้ายใบงานนี้ แล้วเรียกโค้ชได้เลย

ทุกกิจกรรมเริ่มด้วย **ทาย** 1 ประโยคก่อนรัน แล้วรัน อ่าน แก้ 1 จุด และทำเองกับไฟล์ MVP กิจกรรม 1 บอกทุกขั้น กิจกรรม 2 และ 3 เหลือคำใบ้ กิจกรรม 4 บอกขั้นสั้น ๆ แล้วให้กรอกตารางเอง

เปิดตัวอย่างทุกตัวแบบเดียวกัน: กดลิงก์ กด **Open in Python** (ถ้า IDE ให้เลือกบอร์ด คลิกการ์ด **PSoC Edge Eval Kit (Eva Kit)**) แล้วกด **Program to Device** ลง Eva Kit (บอร์ดมีปัญหา: กด **Run on Emulator** กับไฟล์เดียวกัน)

ทุกขั้นลงบอร์ดจริงของเรา: Eva Kit ด้วย **Program to Device** และ reTerminal จับคู่ด้วย BENTO PIN ขั้นที่ใช้บอร์ดมีบรรทัด **บอร์ดมีปัญหา** บอกทางสำรองบน BENTO Emulator ตัวอย่างที่เป็นของ Dev Kit อ่านใน Emulator เท่านั้น (บอกไว้ที่ตัวอย่างนั้น)

**วันนี้จะทำอะไร**

| กิจกรรม | ตัวอย่างหรือภารกิจ | ใช้จริงที่ไหน |
|---|---|---|
| ปูพื้น 3 ภาพ: ถอยห่าง heartbeat และจอรอดเน็ตหลุด | [`aiot-s12-03-reconnect-backoff`](https://ide.bentoedge.com/?example=aiot-s12-03-reconnect-backoff) และ [`aiot-s12-05-hmi-survives-offline`](https://ide.bentoedge.com/?example=aiot-s12-05-hmi-survives-offline) | สถานีวัดที่เน็ตหลุดกลางคืน ต้องต่อกลับเองก่อนเช้า ไม่ต้องมีคนไปกดรีเซ็ต |
| 1 ตั้งชื่ออุปกรณ์ให้ไม่ชนกับใคร | [`aiot-s10-07-disconnect-frees-id`](https://ide.bentoedge.com/?example=aiot-s10-07-disconnect-frees-id) และภารกิจ `meter_comm` ใน [`hmi-building-scene-basic`](https://ide.bentoedge.com/?example=hmi-building-scene-basic) (ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10) | มิเตอร์ไฟสองตัวใช้เลขที่อยู่เดียวกันบนสาย RS-485 ได้ค่าที่ผิดแต่ดูเหมือนถูก |
| 2 ทำให้ Eva Kit ต่อใหม่เองแบบถอยห่าง | [`aiot-s12-03-reconnect-backoff`](https://ide.bentoedge.com/?example=aiot-s12-03-reconnect-backoff) | อุปกรณ์ที่กลับมาหลังเน็ตหลุดต้องรอแล้วค่อยต่อ ไม่รัวใส่ broker |
| 3 ส่ง heartbeat และทำให้จอรอดเน็ตหลุด | [`aiot-s12-04-heartbeat-and-alert`](https://ide.bentoedge.com/?example=aiot-s12-04-heartbeat-and-alert) และ [`aiot-s12-05-hmi-survives-offline`](https://ide.bentoedge.com/?example=aiot-s12-05-hmi-survives-offline) | หน้างานต้องรู้ว่าตัวเลขบนจอสดหรือค้าง |
| 4 ปิดช่องทางให้ปลอดภัย 4 ชั้น | [`aiot-s11-07-real-reading-over-tls`](https://ide.bentoedge.com/?example=aiot-s11-07-real-reading-over-tls&board=ifx.psoc_edge_e84.eval_epc2) (Eva Kit เท่านั้น) | กันคนกลางอ่านค่าที่ส่ง และตรวจจอก่อนส่งมอบ |
| ทำภารกิจที่เริ่มด้วยของพัง (สนามของฉัน) | `fail_safe_soil`, `plc_offline`, `meter_comm` และ `oee_unknown` (แต่ละข้อ ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 ตามตัวอย่างในตารางข้อ 4) | เซนเซอร์ดินเงียบต้องหยุดรดน้ำ PLC ไม่ตอบต้องเตือน ข้อมูลเครื่องหายต้องขึ้น OEE ไม่ทราบ ไม่ใช่ 0 |

### กิจกรรม 1 ตั้งชื่ออุปกรณ์ให้ไม่ชนกับใคร
- **เป้า:** ทุกชิ้นของ MVP มีชื่อที่ไม่ชนกับใคร และไม่มีความลับในโค้ด กติกาชื่อทวนจากคาบ 11 วันนี้จึงทำสั้น
- **ใช้จริงที่ไหน:** อุปกรณ์สองตัวที่ใช้ชื่อหรือเลขที่อยู่เดียวกันทำให้ข้อมูลสลับกันโดยไม่มีใครรู้ตัว (ภารกิจ `meter_comm` ในกิจกรรมสนามของฉันคือกรณีมิเตอร์ ID ซ้ำ ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 โดยตัวอย่างคือ `hmi-building-scene-basic`)
- **ทำไมชื่อต้องไม่ซ้ำ:** broker ให้ชื่อละหนึ่งที่ สองบอร์ดใช้ client id เดียวกัน ตัวใหม่เข้ามา ตัวเก่าถูกเตะออก แล้วตัวเก่าต่อใหม่ก็เตะอีกตัว วนไปเรื่อย ๆ ถ้าไม่เรียก `mqtt.disconnect()` ชื่อเดิมยังถูกจองจนครบ keepalive ความลับไม่อยู่ในโค้ด รหัส Wi-Fi ตั้งบนบอร์ดเท่านั้น
- **ตัวอย่าง:** [`aiot-s10-07-disconnect-frees-id`](https://ide.bentoedge.com/?example=aiot-s10-07-disconnect-frees-id) และ [`aiot-s10-01-topic-design`](https://ide.bentoedge.com/?example=aiot-s10-01-topic-design)
- **ทาย:** รันตัวอย่างซ้ำทันทีด้วยชื่อเดิม broker จะรับไหม

**ทำ:** ตัวอย่างนี้ต่อโบรกเกอร์ห้องเรียน ไม่ใช่ Scene เตรียมบัตรบัญชีและรหัส Wi-Fi ของห้อง

1. ใน **BENTO IDE** หน้าต่างเลือกบอร์ด คลิกการ์ด **PSoC Edge Eval Kit**

   <img src="../../slides/img/steps/s14/s14-st-a1-01.webp" alt="การ์ด PSoC Edge Eval Kit เลข 1" width="640">

   เห็น: แถบล่างสุดขึ้นชื่อ PSoC Edge Eval Kit

> **เช็กก่อนต่อบอร์ด:** ที่จอบอร์ด หน้า Home › การ์ด **BENTO Playground** ถ้ายังมีโปรแกรมเก่ารันอยู่ ให้ลบก่อน
> - กดปุ่มถังขยะที่แถวบนของหน้า (ถ้าขึ้น **Tap again** ให้กดซ้ำ)
> - ถ้าโปรแกรมเต็มจอ ให้แตะมุมซ้ายบนของจอ › **Delete** › **Tap again**
>
> บอร์ดจะเริ่มใหม่เอง ถ้าข้ามขั้นนี้ TERMINAL จะขึ้น `[MQTT] Connecting to …` เองทั้งที่ยังไม่ได้รันอะไร

2. ใน **BENTO IDE** มุมขวาบน กด **Connect**

   <img src="../../slides/img/steps/s14/s14-st-a1-02.webp" alt="ปุ่ม Connect มุมขวาบน เลข 2" width="640">

   เห็น: หน้าต่างเลือกพอร์ตของ Chrome

3. ใน **Chrome** หน้าต่างเลือกพอร์ต คลิกแถว **KitProg3 CMSIS-DAP**

   <img src="../../slides/img/steps/s14/s14-st-a1-03.webp" alt="แถว KitProg3 CMSIS-DAP เลข 3" width="576">

   เห็น: แถวถูกเลือก

   ไม่มีแถว KitProg3: ตรวจสาย USB ของบอร์ด

4. ใน **Chrome** หน้าต่างเดิม มุมขวาล่าง กด **Connect**

   <img src="../../slides/img/steps/s14/s14-st-a1-04.webp" alt="ปุ่ม Connect ในหน้าต่างเลือกพอร์ต เลข 4" width="604">

   เห็น: ป้าย **Disconnected** บนขวาของ IDE หายไป

5. ใน **BENTO IDE** เปิดลิงก์ [`aiot-s10-07-disconnect-frees-id`](https://ide.bentoedge.com/?example=aiot-s10-07-disconnect-frees-id)

   <img src="../../slides/img/steps/s14/s14-st-a1-05.webp" alt="การ์ดตัวอย่างใน BENTO IDE เลข 5" width="640">

   เห็น: การ์ดตัวอย่างชื่อนี้กลางจอ

6. ใน **BENTO IDE** ท้ายการ์ด กด **Open in Python**

   <img src="../../slides/img/steps/s14/s14-st-a1-06.webp" alt="ปุ่ม Open in Python ท้ายการ์ด เลข 6" width="640">

   เห็น: โค้ดอยู่ในแท็บ **Python**

   IDE ถามว่า **แทนที่โค้ดในตัวแก้ไข?** กดปุ่มสีม่วง **เปิด …** (โค้ดเก่าอยู่ใน ประวัติ / History)

7. ใน **BENTO IDE** บรรทัด 21 `USERNAME` พิมพ์ชื่อผู้ใช้บนบัตร

   <img src="../../slides/img/steps/s14/s14-st-a1-07.webp" alt="บรรทัด 21 USERNAME เลข 7" width="640">

   เห็น: ชื่ออยู่ในเครื่องหมายคำพูด

8. ใน **BENTO IDE** บรรทัด 22 `PASSWORD` พิมพ์รหัสผ่านบนบัตร

   <img src="../../slides/img/steps/s14/s14-st-a1-08.webp" alt="บรรทัด 22 PASSWORD เลข 8" width="640">

   เห็น: รหัสอยู่ในเครื่องหมายคำพูด

9. ใน **BENTO IDE** บรรทัด 24 `WIFI_SSID` พิมพ์ชื่อ Wi-Fi ของห้อง

   <img src="../../slides/img/steps/s14/s14-st-a1-09.webp" alt="บรรทัด 24 WIFI_SSID เลข 9" width="640">

   เห็น: ชื่อ Wi-Fi อยู่ในเครื่องหมายคำพูด

10. ใน **BENTO IDE** บรรทัด 25 `WIFI_PASS` พิมพ์รหัส Wi-Fi ของห้อง

    <img src="../../slides/img/steps/s14/s14-st-a1-10.webp" alt="บรรทัด 25 WIFI_PASS เลข 10" width="640">

    เห็น: รหัสอยู่ในเครื่องหมายคำพูด

11. ใน **BENTO IDE** แถบซ้ายบน กด **Program to Device**

    <img src="../../slides/img/steps/s14/s14-st-a1-11.webp" alt="ปุ่ม Program to Device เลข 11" width="640">

    เห็น: ช่อง TERMINAL ด้านล่างมีข้อความวิ่ง

12. ที่จอ **Eva Kit** รอดูรายการ 5 แถว

    <img src="../../slides/img/steps/s14/s14-st-a1-12.webp" alt="รายการ 5 แถวสีเขียว (ภาพจาก Emulator) เลข 12" width="640">

    เห็น: ทั้ง 5 แถวเป็นสีเขียว

13. ใน **BENTO IDE** แถบซ้ายบน กด **Program to Device** อีกครั้งทันที

    <img src="../../slides/img/steps/s14/s14-st-a1-13.webp" alt="ปุ่ม Program to Device เลข 13" width="640">

    เห็น: จอ Eva Kit เริ่มรายการใหม่

14. ที่จอ **Eva Kit** อ่านแถว **4) ต่อกลับชื่อเดิม**

    <img src="../../slides/img/steps/s14/s14-st-a1-14.webp" alt="แถว 4 ต่อกลับชื่อเดิม สำเร็จ (ภาพจาก Emulator) เลข 14" width="640">

    เห็น: **สำเร็จ** สีเขียวอีกครั้ง ชื่อเดิมว่างแล้ว

15. ใน **BENTO IDE** บรรทัด 22 พิมพ์ `รหัสผ่านบนบัตร` ทับรหัสจริง

    <img src="../../slides/img/steps/s14/s14-st-a1-15.webp" alt="บรรทัด 22 คืนเป็นข้อความตัวยึด เลข 15" width="640">

    เห็น: ไม่เหลือรหัสผ่านจริง

16. ใน **BENTO IDE** บรรทัด 25 พิมพ์ `<รหัสผ่านของห้องเรียน>` ทับรหัส Wi-Fi

    <img src="../../slides/img/steps/s14/s14-st-a1-16.webp" alt="บรรทัด 25 คืนเป็นข้อความตัวยึด เลข 16" width="640">

    เห็น: ไม่เหลือรหัส Wi-Fi จริง

**ตารางชื่อ 3 ชิ้น** (จดในสมุด ยาวไม่เกิน 23 ไบต์ ใช้ได้แค่ตัวอักษร ตัวเลข `_` และ `-`)

| ชิ้น | ชื่อของเรา | ดูหรือตั้งที่ไหน |
|---|---|---|
| Eva Kit | | ชื่อที่จับคู่ ในแผง **ต่อบอร์ด** ของ Scene (บอร์ดที่จับคู่ต่อด้วย `client_id=None`) |
| reTerminal | | ชื่อที่จับคู่ รายการเดียวกัน |
| Mobile App | | แม่แบบสร้างให้: `app-<ชื่อบอร์ด>-<เลขสุ่ม>` |

<img src="../../slides/img/steps/s14/s14-crop-tls-board-list.webp" alt="รายการบอร์ดที่ต่ออยู่ใน Scene ชื่อบอร์ดขึ้นตรงนี้ ที่อยู่ปิดด้วยกล่องทึบ" width="560">

*tls-watch เป็นบอร์ดตัวอย่าง ของเราจะขึ้นชื่อของเรา*

17. ใน **BENTO IDE** (เคอร์เซอร์อยู่ในช่องโค้ด) กด **Ctrl+F** (Mac **⌘F**)

    <img src="../../slides/img/steps/s14/s14-st-a1-17.webp" alt="ช่องค้นหาใต้โค้ด เลข 17" width="640">

    เห็น: ช่องค้นหาใต้โค้ด

18. ใน **BENTO IDE** ช่องค้นหา พิมพ์ `pass`

    <img src="../../slides/img/steps/s14/s14-st-a1-18.webp" alt="ช่องค้นหาพิมพ์ pass เลข 18" width="640">

    เห็น: คำที่พบถูกเน้นสี ไม่มีรหัสจริง

19. ใน **BENTO IDE** ช่องเดิม พิมพ์ `ssid` แทน

    <img src="../../slides/img/steps/s14/s14-st-a1-19.webp" alt="ช่องค้นหาช่องเดิม เลข 19" width="640">

    เห็น: ไม่มีชื่อ Wi-Fi จริง

ทำขั้น 17–19 กับโค้ดของทุกชิ้น และไม่มีชิ้นไหนส่งเข้า `<prefix>sys/` เอง

- **ควรเห็น:** จอ Eva Kit มีบรรทัด "ชื่อ … ว่างทันทีหลังบอกลา" และ "publish ตอนไม่ได้ต่อ = OSError ไม่ใช่ False"
- **บอร์ดมีปัญหา:** กด **Run on Emulator** กับไฟล์เดียวกัน แล้วดูบรรทัด 23 `CLIENT_ID` (ตัวเดียวใช้ทั้งสองรอบ) กับบรรทัด 140 (ต่อกลับด้วยชื่อเดิมหลัง `disconnect()`)
- **ผ่านเมื่อ:** ตารางชื่อครบ 3 ชิ้นไม่ซ้ำกัน ไม่มีรหัสผ่านในโค้ด และบอกเพื่อนได้ว่าทำไมต้องเรียก `mqtt.disconnect()` ก่อนเลิกใช้ชื่อ
- **ถ้าไม่เห็นแบบนี้:** แถว 1 ขึ้น "ต่อ broker ไม่ได้" ตรวจ 4 บรรทัดที่พิมพ์ เฟิร์มแวร์ Eva Kit ต้อง 1.13.4 ขึ้นไป บอร์ดที่จับคู่กับ Scene แบบ TLS จะต่อ Scene แทนและไม่ใช้บัญชีนี้

### กิจกรรม 2 ทำให้ Eva Kit ต่อใหม่เองแบบถอยห่าง (reconnect กับ backoff)
- **เป้า:** Eva Kit หลุดแล้วต่อใหม่เอง ไม่รัว และไม่รอนานเกินเมื่อกลับมาแล้ว
- **ใช้จริงที่ไหน:** อุปกรณ์ที่กลับมาหลังเน็ตหลุดต้องรอแล้วค่อยต่อ ถ้ารัวต่อพร้อมกันหลายตัว broker จะรับไม่ไหว
- **ตัวอย่าง:** [`aiot-s12-03-reconnect-backoff`](https://ide.bentoedge.com/?example=aiot-s12-03-reconnect-backoff) (ประกอบ [`aiot-s09-07-disconnect-rejoin`](https://ide.bentoedge.com/?example=aiot-s09-07-disconnect-rejoin))
- **ทาย:** ต่อไม่ได้เลย ครั้งที่ 7 จะรอกี่ ms

**ทำ:** ขั้น 1–11 ลองตัวอย่าง

1. ใน **BENTO IDE** เปิดลิงก์ [`aiot-s12-03-reconnect-backoff`](https://ide.bentoedge.com/?example=aiot-s12-03-reconnect-backoff)

   <img src="../../slides/img/steps/s14/s14-st-a2-01.webp" alt="การ์ดตัวอย่างใน BENTO IDE เลข 1" width="640">

   เห็น: การ์ดตัวอย่างชื่อนี้กลางจอ

2. ใน **BENTO IDE** ท้ายการ์ด กด **Open in Python**

   <img src="../../slides/img/steps/s14/s14-st-a2-02.webp" alt="ปุ่ม Open in Python ท้ายการ์ด เลข 2" width="640">

   เห็น: โค้ดอยู่ในแท็บ **Python**

3. ใน **BENTO IDE** แถบซ้ายบน กด **Program to Device**

   <img src="../../slides/img/steps/s14/s14-st-a2-03.webp" alt="ปุ่ม Program to Device เลข 3" width="640">

   เห็น: จอ Eva Kit ขึ้น ถอยห่างแล้วรีเซ็ต (บรรทัด 26–27 ไม่ต้องแก้)

4. ที่จอ **Eva Kit** อ่านช่อง **สายตอนนี้**

   <img src="../../slides/img/steps/s14/s14-st-a2-04.webp" alt="ช่อง สายตอนนี้ offline (ภาพจาก Emulator) เลข 4" width="586">

   เห็น: **offline** เพราะบัญชียังเป็นตัวยึด

5. ที่จอ **Eva Kit** ดูช่อง **ครั้งถัดไปรออีก (ms)**

   <img src="../../slides/img/steps/s14/s14-st-a2-05.webp" alt="ช่อง ครั้งถัดไปรออีก (ภาพจาก Emulator) เลข 5" width="586">

   เห็น: 2000 แล้ว 4000 แล้ว 8000

6. ที่จอ **Eva Kit** ดูกราฟด้านล่าง

   <img src="../../slides/img/steps/s14/s14-st-a2-06.webp" alt="กราฟขั้นบันได (ภาพจาก Emulator) เลข 6" width="586">

   เห็น: เส้นขั้นบันได สูงขึ้นทีละขั้น

7. ใน **BENTO IDE** อ่านบรรทัด 189 `backoff = min(backoff * 2, BACKOFF_MAX_MS)`

   <img src="../../slides/img/steps/s14/s14-st-a2-07.webp" alt="บรรทัด 189 คูณระยะสองเท่า เลข 7" width="640">

   เห็น: `backoff * 2` คือจุดคูณสอง

8. ใน **BENTO IDE** อ่านบรรทัด 182 `backoff = BACKOFF_START_MS`

   <img src="../../slides/img/steps/s14/s14-st-a2-08.webp" alt="บรรทัด 182 รีเซ็ตระยะ เลข 8" width="640">

   เห็น: `BACKOFF_START_MS` คือจุดรีเซ็ต

9. ใน **BENTO IDE** บรรทัด 37 `BACKOFF_MAX_MS` พิมพ์ `8000` แทน `60000`

   <img src="../../slides/img/steps/s14/s14-st-a2-09.webp" alt="บรรทัด 37 BACKOFF_MAX_MS เลข 9" width="640">

   เห็น: บรรทัด 37 เป็น 8000

10. ใน **BENTO IDE** แถบซ้ายบน กด **Program to Device** อีกครั้ง

    <img src="../../slides/img/steps/s14/s14-st-a2-10.webp" alt="ปุ่ม Program to Device เลข 10" width="640">

    เห็น: โปรแกรมเริ่มใหม่

11. ที่จอ **Eva Kit** ดู **ครั้งถัดไปรออีก (ms)** อีกรอบ

    <img src="../../slides/img/steps/s14/s14-st-a2-11.webp" alt="ช่อง ครั้งถัดไปรออีก ก่อนแก้ (ภาพจาก Emulator) เลข 11" width="586">

    เห็น: หยุดที่ 8000 (ภาพคือก่อนแก้)

**ทำเอง (ขั้น 12–22):** ไฟล์ Eva ของ MVP รอคงที่ `RETRY_MS` ใส่ 5 บรรทัดนี้ให้รอเพิ่มเท่าตัวและรีเซ็ต แก้จากล่างขึ้นบน เลขบรรทัดอาจเลื่อนตามไฟล์เรา ให้ยึดข้อความในบรรทัด

   ```python
   WAIT_MAX = 32000   # ใต้บรรทัด 117 เพดานของเรา
   # บรรทัด 127 เพิ่มในดิกต์ L: "wait": 2000
   # บรรทัด 256 เปลี่ยน RETRY_MS เป็น L["wait"]
   L["wait"] = min(L["wait"] * 2, WAIT_MAX)  # ใต้บรรทัด 258
   L["wait"] = 2000   # ใต้บรรทัด 287 ต่อได้แล้วรีเซ็ต
   ```

12. ใน **BENTO IDE** แท็บ **Python** คลิกในตัวแก้ เลือกทั้งหมดด้วย Ctrl+A (Mac ⌘A) แล้ววางโค้ดไฟล์ Eva ของ MVP เราทับ

    <img src="../../slides/img/steps/s14/s14-st-a2-12.webp" alt="ไฟล์ Eva ของ MVP ในแท็บ Python เลข 12" width="640">

    เห็น: เห็นโค้ดของ `s11_eva_field_node.py`

13. ใน **BENTO IDE** ใต้บรรทัด `if L["on"]:` (ราว 287) พิมพ์ `L["wait"] = 2000`

    <img src="../../slides/img/steps/s14/s14-st-a2-13.webp" alt="บรรทัด 287 if L on เลข 13" width="640">

    เห็น: ย่อหน้าเท่า `mqtt.subscribe`

14. ใน **BENTO IDE** ใต้ `L["try"] = time.ticks_ms()` (ราว 258) พิมพ์ `L["wait"] = min(L["wait"] * 2, WAIT_MAX)`

    <img src="../../slides/img/steps/s14/s14-st-a2-14.webp" alt="บรรทัด 258 ตั้งเวลาลองใหม่ เลข 14" width="640">

    เห็น: ย่อหน้าเท่าบรรทัดบน

15. ใน **BENTO IDE** บรรทัดที่มี `< RETRY_MS:` (ราว 256) พิมพ์ `L["wait"]` แทน `RETRY_MS`

    <img src="../../slides/img/steps/s14/s14-st-a2-15.webp" alt="บรรทัด 256 เทียบกับ RETRY_MS เลข 15" width="640">

    เห็น: บรรทัดเป็น `< L["wait"]:`

16. ใน **BENTO IDE** ในดิกต์ `L` ก่อน `}` (ราว 127) พิมพ์ `, "wait": 2000`

    <img src="../../slides/img/steps/s14/s14-st-a2-16.webp" alt="บรรทัด 127 ท้ายดิกต์ L เลข 16" width="640">

    เห็น: ดิกต์ `L` มีคีย์ `wait`

17. ใน **BENTO IDE** ใต้ `RETRY_MS = 10000` (ราว 117) พิมพ์ `WAIT_MAX = 32000`

    <img src="../../slides/img/steps/s14/s14-st-a2-17.webp" alt="บรรทัด 117 RETRY_MS เลข 17" width="640">

    เห็น: เพดานของเรา

18. ใน **BENTO IDE** แถบซ้ายบน กด **Program to Device**

    <img src="../../slides/img/steps/s14/s14-st-a2-18.webp" alt="ปุ่ม Program to Device เลข 18" width="640">

    เห็น: จอ Eva Kit ป้ายมุมขวาบน **LIVE**

19. ใน **BENTO Scene** ปิดแอป (ปุ่มปิดหน้าต่าง · Mac: **⌘Q**)

    <img src="../../slides/img/steps/s14/s14-st-a2-19.webp" alt="ปุ่มปิดหน้าต่าง BENTO Scene มุมขวาบน เลข 19" width="600">

    เห็น: หน้าต่าง Scene หายไป

20. ที่จอ **Eva Kit** รอ 30 วินาที ดูป้ายมุมขวาบน

    <img src="../../slides/img/steps/s14/s14-st-a2-20.webp" alt="ป้าย SIM บนจอ Eva (ภาพจาก Emulator) เลข 20" width="640">

    เห็น: **SIM** สีเหลือง บอกว่าไม่ได้ต่อ

21. ใน **เมนู Start** (Mac: **Finder**) ดับเบิลคลิก **BENTO Scene** เพื่อเปิดกลับ

    <img src="../../slides/img/steps/s14/s14-st-a2-21.webp" alt="แถว BENTO Scene ใน Finder โฟลเดอร์ Applications เลข 21" width="600">

    เห็น: ระบบเดิมของเรา

22. ที่จอ **Eva Kit** รอโดยไม่แตะอะไร

    <img src="../../slides/img/steps/s14/s14-st-a2-22.webp" alt="ป้ายมุมขวาบนของจอ Eva (ภาพจาก Emulator ตอน LIVE) เลข 22" width="640">

    เห็น: ป้ายกลับเป็น **LIVE** เอง (ภาพจาก BENTO Emulator)

- **ควรเห็น:** ตัวอย่าง: เลขรอไต่ขึ้นเอง แก้ขั้น 9 แล้วหยุดที่ 8000 ไฟล์ของเรา: ปิด Scene แล้ว **SIM** เปิดกลับแล้ว **LIVE** เอง
- **บอร์ดมีปัญหา:** กด **Run on Emulator** แทน **Program to Device** กับตัวอย่างและกับไฟล์ MVP
- **ผ่านเมื่อ:** บอกได้ว่าไฟล์ของเราคูณระยะที่บรรทัดไหน รีเซ็ตที่บรรทัดไหน และเพดานเท่าไรเพราะอะไร
- **ถ้าไม่เห็นแบบนี้:** ตัวอย่างขึ้น online แปลว่าใส่บัญชีจริงไว้ หรือบอร์ดจับคู่แบบ TLS อยู่ เลขค้างที่เพดานแม้ต่อได้แล้ว แปลว่าลืมขั้น 13 จอค้าง SIM ตลอด แปลว่าไฟล์ยังไม่มี 5 บรรทัดจาก Scene (คาบ 11)

### กิจกรรม 3 ส่ง heartbeat และทำให้จอรอดเน็ตหลุด
- **เป้า:** ฝั่งรับแยกได้ว่า "ปกติดี" กับ "ตายไปแล้ว" และจอหน้างานไม่ดับตามเน็ต
- **ใช้จริงที่ไหน:** คนหน้างานต้องรู้ว่าตัวเลขบนจอสดหรือค้าง จอที่ดับตามเน็ตทำให้ไม่เห็นแม้ค่าสุดท้าย
- **ตัวอย่าง:** [`aiot-s12-04-heartbeat-and-alert`](https://ide.bentoedge.com/?example=aiot-s12-04-heartbeat-and-alert), [`aiot-s12-05-hmi-survives-offline`](https://ide.bentoedge.com/?example=aiot-s12-05-hmi-survives-offline) และป้ายสถานะลิงก์ [`aiot-s09-06-link-panel-hmi`](https://ide.bentoedge.com/?example=aiot-s09-06-link-panel-hmi)
- **ทาย:** เน็ตหลุดแล้ว สไลเดอร์ยังลากได้ไหม

**ทำ:**

1. ใน **BENTO IDE** เปิดลิงก์ [`aiot-s12-05-hmi-survives-offline`](https://ide.bentoedge.com/?example=aiot-s12-05-hmi-survives-offline)

   <img src="../../slides/img/steps/s14/s14-st-a3-01.webp" alt="การ์ดตัวอย่างใน BENTO IDE เลข 1" width="640">

   เห็น: การ์ดตัวอย่างชื่อนี้กลางจอ

2. ใน **BENTO IDE** ท้ายการ์ด กด **Open in Python**

   <img src="../../slides/img/steps/s14/s14-st-a3-02.webp" alt="ปุ่ม Open in Python ท้ายการ์ด เลข 2" width="640">

   เห็น: โค้ดอยู่ในแท็บ **Python**

3. ใน **BENTO IDE** แถบซ้ายบน กด **Program to Device**

   <img src="../../slides/img/steps/s14/s14-st-a3-03.webp" alt="ปุ่ม Program to Device เลข 3" width="640">

   เห็น: จอ Eva Kit มีสไลเดอร์ (บรรทัด 31–32 ไม่ต้องแก้)

4. ที่จอ **Eva Kit** ลากสไลเดอร์

   <img src="../../slides/img/steps/s14/s14-st-a3-04.webp" alt="สไลเดอร์และค่าที่กำลังเฝ้าดู (ภาพจาก Emulator) เลข 4" width="640">

   เห็น: **ค่าที่กำลังเฝ้าดู** เปลี่ยนตาม

5. ที่จอ **Eva Kit** อ่านป้ายแดงด้านขวา

   <img src="../../slides/img/steps/s14/s14-st-a3-05.webp" alt="ป้าย net offline และ ส่งไม่ออก (ภาพจาก Emulator) เลข 5" width="640">

   เห็น: **net: offline** และ **ส่งไม่ออก** ไต่ขึ้น

6. ใน **BENTO IDE** อ่านบรรทัด 47 `SEND_EVERY_MS`

   <img src="../../slides/img/steps/s14/s14-st-a3-06.webp" alt="บรรทัด 47 SEND_EVERY_MS เลข 6" width="640">

   เห็น: ส่งทุก 3000 ms

7. ใน **BENTO IDE** เปิดลิงก์ [`aiot-s12-04-heartbeat-and-alert`](https://ide.bentoedge.com/?example=aiot-s12-04-heartbeat-and-alert)

   <img src="../../slides/img/steps/s14/s14-st-a3-07.webp" alt="การ์ดตัวอย่างใน BENTO IDE เลข 7" width="640">

   เห็น: การ์ดตัวอย่างชื่อนี้กลางจอ

8. ใน **BENTO IDE** ท้ายการ์ด กด **Open in Python**

   <img src="../../slides/img/steps/s14/s14-st-a3-08.webp" alt="ปุ่ม Open in Python ท้ายการ์ด เลข 8" width="640">

   เห็น: โค้ดอยู่ในแท็บ **Python**

9. ใน **BENTO IDE** แถบซ้ายบน กด **Program to Device**

   <img src="../../slides/img/steps/s14/s14-st-a3-09.webp" alt="ปุ่ม Program to Device เลข 9" width="640">

   เห็น: จอ Eva Kit มีกราฟกับเส้นแดง (ไฟล์นี้ไม่ต่อเน็ต)

10. ที่จอ **Eva Kit** ดูตัวนับ **beat** และ **alert**

    <img src="../../slides/img/steps/s14/s14-st-a3-10.webp" alt="ตัวนับ beat และ alert (ภาพจาก Emulator) เลข 10" width="640">

    เห็น: beat นับตามเวลา alert นับเมื่อข้ามเส้นแดง

11. ใน **BENTO IDE** อ่านบรรทัด 22 `HEARTBEAT_MS`

    <img src="../../slides/img/steps/s14/s14-st-a3-11.webp" alt="บรรทัด 22 HEARTBEAT_MS เลข 11" width="640">

    เห็น: timer ของ heartbeat แยกจาก `ALERT_GAP_MS`

**ทำเอง:** ในไฟล์ Eva ของ MVP ให้ heartbeat (ส่งตามรอบเวลา) กับ alert (ส่งตอนสถานะเปลี่ยน มีช่วงเว้น) ใช้ timer คนละตัว แบบขั้น 11 ไอเดีย watchdog: เก็บเวลารอบล่าสุดของลูปหลัก ถ้าลูปไม่เดินให้ขึ้นเตือน

**ดูตอนเน็ตหลุดจริง** (reTerminal จับคู่ด้วย PIN ไว้แล้ว ยังไม่เคย: คาบ 6 กิจกรรม 1 ขั้น 2)

12. ใน**เบราว์เซอร์** เปิด [`app.js`](https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s12-mobile-app/app-template/app.js#L42) อ่านบรรทัด 42 `STALE_S`

    <img src="../../slides/img/steps/s14/s14-st-a3-12.webp" alt="บรรทัด 42 STALE_S ในไฟล์ app.js เลข 12" width="640">

    เห็น: ค่าเดิม 15 ต้องมากกว่าคาบส่งของ Eva (เปลี่ยนคาบส่ง แก้ค่านี้ในแอปของเราด้วย)

13. ที่บอร์ด **Eva Kit** ดึงสาย USB ออก

    <img src="../../slides/img/steps/s14/s14-st-a3-13.webp" alt="สาย USB ที่ช่อง KITPROG3 ของบอร์ด Eva Kit เลข 13" width="490">

    เห็น: จอ Eva Kit ดับ

14. ที่เราเตอร์ที่**บอร์ด**ต่ออยู่ ถอดปลั๊ก

    <img src="../../slides/img/steps/s14/s14-st-a3-14.webp" alt="แอปขึ้น หลุด กำลังต่อใหม่ หลังเครือข่ายดับ (เราเตอร์ไม่อยู่ในภาพ) เลข 14" width="640">

    เห็น: เครือข่ายของกลุ่มดับ

15. ที่จอ **reTerminal** แตะหน้าจอ ดูข้อความข้างตัวเลข

    <img src="../../slides/img/steps/s14/s14-st-a3-15.webp" alt="ข้อความ Eva ข้อมูลขาด (ภาพจาก Emulator) เลข 15" width="470">

    เห็น: จอยังแตะได้ ขึ้น **Eva: ข้อมูลขาด**

16. ใน**แอป**บนโน้ตบุ๊กหรือมือถือ ดูใต้เกจ

    <img src="../../slides/img/steps/s14/s14-st-a3-16.webp" alt="ข้อความขาดการติดต่อใต้เกจ เลข 16" width="420">

    เห็น: **ขาดการติดต่อ … (ค่าเก่า)** สีจาง

- **ควรเห็น:** จอไม่ค้างแม้ส่งไม่ออก ตัวนับ **ส่งไม่ออก** ไต่ขึ้นทุก 3 วินาที เส้นเขียว (ส่งออกจริง) อยู่ที่พื้น
- **บอร์ดมีปัญหา:** กด **Run on Emulator** แทน **Program to Device** ขั้น 13–16 ดูจากภาพ
- **ผ่านเมื่อ:** ชี้ได้ว่าไฟล์ของเราใช้ timer คนละตัวสำหรับ heartbeat กับ alert และบอกได้ว่าค่าที่ค้างบนจอขึ้นข้อความอะไรเมื่อเน็ตหลุด
- **ถ้าไม่เห็นแบบนี้:** ป้าย net ขึ้น online แปลว่าใส่บัญชีจริงไว้ ให้กลับเป็นตัวยึด

### จอรอดเน็ตหลุด (LVGL ขั้น 11)
- **แนวคิด:** บน Eva Kit โปรแกรม Python ของเรารันบนแกน CM33 และไม่แตะ LVGL เอง แต่ส่งคำสั่งจอข้ามไปให้งานวาดจอ (GFX) บนแกน CM55 ซึ่งเป็นงานเดียวที่แตะ LVGL เพราะ LVGL ไม่รองรับหลายงานเรียกพร้อมกัน ในลูปของเรามีสองจังหวะ จังหวะจอ (ทุก 200 ms อ่านแตะด้วย `ui.poll()` แล้วแก้ตัวเลข) กับจังหวะเน็ต (ทุก 3 วินาที ส่ง MQTT ส่งไม่ออกก็นับแล้วเดินต่อ) ถ้าลูปรอเน็ตนาน คำสั่งจอจะไม่ออกและจอไม่ตอบแตะ
- **ดูในสไลด์:** หน้า "จอรอดเน็ตหลุด: ลูปจอแยกจากลูปเน็ต"

### จอแย่ vs จอดี
- **ก่อน:** ฉากเดียวกับ [`aiot-s12-05-hmi-survives-offline`](https://ide.bentoedge.com/?example=aiot-s12-05-hmi-survives-offline) แต่ยังไม่มีป้ายออฟไลน์ เน็ตหลุดแล้วจอค้างเงียบ ตัวเลขดูเหมือนยังสด

  <img src="../../slides/img/steps/s14/s14-pvg-poor.webp" alt="จอ aiot-s12-05 ฉบับตัดป้ายออฟไลน์ออก กรอบเลข 1 ครอบทั้งจอ" width="640">

  *กรอบ ① คือทั้งจอ: ไม่มีอะไรบอกว่าเน็ตหลุด (สำเนาที่แก้ในตัวแก้ไขเท่านั้น ตัดป้าย net ตัวนับ และป้าย MQTT ออก ตัวอย่างจริงไม่ถูกแก้)*

- **หลัง:** [`aiot-s12-05-hmi-survives-offline`](https://ide.bentoedge.com/?example=aiot-s12-05-hmi-survives-offline) กับ [`aiot-s12-03-reconnect-backoff`](https://ide.bentoedge.com/?example=aiot-s12-03-reconnect-backoff) จอรอด และบอกว่าส่งไม่ออกกับกำลังรอต่อใหม่

  <img src="../../slides/img/steps/s14/s14-pvg-good.webp" alt="จอ aiot-s12-05 ป้าย net offline สีแดง ตัวนับส่งไม่ออก กรอบเลข 1 ครอบทั้งจอ" width="640">

  *กรอบ ① คือทั้งจอ: **net: offline** สีแดงและ **ส่งไม่ออก** บอกว่าตัวเลขไม่สดแล้ว*

- **คุยกับเพื่อน 1 นาที:** อันไหนที่โรงงาน/SME ยอมจ่าย เพราะอะไร แล้วดูจอ MVP ของเราว่าตอนนี้อยู่ฝั่งไหน
- **ลองคิดต่อ (ข้อสันนิษฐาน ไม่ใช่ข้อเท็จจริง):** หน้างานไม่ต้องเรียกช่างเมื่อเราเตอร์รีบูต. เห็นด้วยไหม เพราะอะไร
- **มูลค่าของจอ:** เขียน 1 ประโยค ใครมองจอของทีมเรา (ตำแหน่ง) ในธุรกิจแบบไหน และจอที่บอกว่าข้อมูลขาดช่วยเขาประหยัดอะไร (เวลา การตัดสินใจผิด หรือการหยุดงาน) ถ้าใส่ตัวเลข ให้เขียนว่า "สมมติ"

### ภาพกับหน่วยความจำ (LVGL ขั้น 11 ต่อ)
- **แนวคิด:** ภาพ RGB565 ใช้ 2 ไบต์ต่อจุด ภาพ 24×24 ใช้ 1,152 ไบต์ ภาพ 128×128 ใช้ 32,768 ไบต์ (ราว 28 เท่า) ส่วนไอคอนในตัวส่งแค่ชื่อ จึงสร้างภาพครั้งเดียวนอกลูป แล้วเปลี่ยนแค่ไอคอนกับสีเมื่อสถานะเปลี่ยน สีเทาตอนปกติ ใช้สีเฉพาะตอนผิดปกติ โมดูล `ui` ไม่มี style ไม่มีการเลือกฟอนต์ และไม่มี lv timer
- **ทาย:** ป้ายสถานะเน็ตบนจอ ควรสร้างภาพใหม่ทุกครั้งที่สถานะเปลี่ยน หรือใช้ภาพเดิม

**ลองเล่น:** (IDE ให้เลือกบอร์ด: คลิกการ์ด **PSoC Edge Eval Kit**)

1. ใน **BENTO IDE** เปิดลิงก์ [`ui-image`](https://ide.bentoedge.com/?example=ui-image)

   <img src="../../slides/img/steps/s14/s14-st-ui-01.webp" alt="การ์ดตัวอย่างใน BENTO IDE เลข 1" width="640">

   เห็น: การ์ดตัวอย่างชื่อนี้กลางจอ

2. ใน **BENTO IDE** ท้ายการ์ด กด **Open in Python**

   <img src="../../slides/img/steps/s14/s14-st-ui-02.webp" alt="ปุ่ม Open in Python ท้ายการ์ด เลข 2" width="640">

   เห็น: โค้ดอยู่ในแท็บ **Python**

3. ใน **BENTO IDE** แถบซ้ายบน กด **Program to Device**

   <img src="../../slides/img/steps/s14/s14-st-ui-03.webp" alt="ปุ่ม Program to Device เลข 3" width="640">

   เห็น: จอ Eva Kit ขึ้นเมนู **Image Examples**

4. ที่จอ **Eva Kit** แตะ **7.Status Icons**

   <img src="../../slides/img/steps/s14/s14-st-ui-04.webp" alt="ปุ่ม 7.Status Icons (ภาพจาก Emulator) เลข 4" width="640">

   เห็น: ไอคอน check กับ cross

5. ที่จอ **Eva Kit** มุมล่างซ้าย แตะ **&lt; Menu**

   <img src="../../slides/img/steps/s14/s14-st-ui-05.webp" alt="ปุ่ม Menu (ภาพจาก Emulator) เลข 5" width="640">

   เห็น: กลับเมนู

6. ที่จอ **Eva Kit** แตะ **4.Switch Icons**

   <img src="../../slides/img/steps/s14/s14-st-ui-06.webp" alt="ปุ่ม 4.Switch Icons (ภาพจาก Emulator) เลข 6" width="640">

   เห็น: ภาพเดียว ไอคอนเปลี่ยนไปเรื่อย ๆ

7. ใน **BENTO IDE** เปิดลิงก์ [`aiot-widget-picture`](https://ide.bentoedge.com/?example=aiot-widget-picture)

   <img src="../../slides/img/steps/s14/s14-st-ui-07.webp" alt="การ์ดตัวอย่างใน BENTO IDE เลข 7" width="640">

   เห็น: การ์ดตัวอย่างชื่อนี้กลางจอ

8. ใน **BENTO IDE** ท้ายการ์ด กด **Open in Python**

   <img src="../../slides/img/steps/s14/s14-st-ui-08.webp" alt="ปุ่ม Open in Python ท้ายการ์ด เลข 8" width="640">

   เห็น: โค้ดอยู่ในแท็บ **Python**

9. ใน **BENTO IDE** แถบซ้ายบน กด **Program to Device**

   <img src="../../slides/img/steps/s14/s14-st-ui-09.webp" alt="ปุ่ม Program to Device เลข 9" width="640">

   เห็น: สามภาพ: อยู่นิ่ง หมุน ย่อขยาย

- **บอร์ดมีปัญหา:** กด **Run on Emulator** แทน **Program to Device**
- **จด 1 ข้อ:** `ui.Picture` ทำอะไรได้ที่ `ui.Image` ทำไม่ได้
- **ถ้าไม่เห็นแบบนี้:** ไม่มีภาพเลย แปลว่าชื่อไอคอนสะกดผิด ชื่อที่มีจริงอยู่ที่หัวไฟล์ `ui-image` บรรทัด 11–13

### กิจกรรม 4 ปิดช่องทางให้ปลอดภัย: MQTTs, แผงความปลอดภัย และมาตรฐาน 13 ข้อ
- **เป้า:** ช่องทางจาก Eva Kit เข้ารหัส รู้ว่าใครสั่งอะไรได้ และจอผ่านการตรวจก่อนส่งมอบ
- **ใช้จริงที่ไหน:** ค่าที่ส่งผ่าน Wi-Fi ร้านหรือโรงงานต้องไม่ถูกคนกลางอ่าน และจอต้องผ่านรายการตรวจก่อนส่งมอบให้ลูกค้า
- **ตัวอย่าง:** [`aiot-s11-07-real-reading-over-tls`](https://ide.bentoedge.com/?example=aiot-s11-07-real-reading-over-tls&board=ifx.psoc_edge_e84.eval_epc2) (Eva Kit เท่านั้น) และ [`aiot-s11-05-wait-for-connected`](https://ide.bentoedge.com/?example=aiot-s11-05-wait-for-connected)
- **ทาย:** ถ้าเข้ารหัสช่องแล้ว คนที่ได้กุญแจของจอ reTerminal ไปจะสั่งอะไรได้บ้าง
- **ทำ:** 4 ชั้น: ① MQTTs ② ใครอ่าน ใครสั่ง ③ แผงความปลอดภัย ④ ตรวจ 13 ข้อ

#### ① MQTTs บน Eva Kit
ทาง A: Eva Kit ต้องจับคู่กับ Scene **หลัง**เปิด TLS (คาบ 5 งานรวม) เฟิร์มแวร์ 1.13.2 ขึ้นไป

  1. ใน **BENTO Scene** มุมขวาบน กด **ตั้งค่า**

     <img src="../../slides/img/steps/s14/s14-st-a4-01.webp" alt="ปุ่ม ตั้งค่า มุมขวาบนของ Scene เลข 1" width="540">

     เห็น: หน้าต่าง **ตั้งค่า**

  2. ใน **BENTO Scene** เมนูซ้ายของหน้าต่าง กด **ความปลอดภัย**

     <img src="../../slides/img/steps/s14/s14-st-a4-02.webp" alt="เมนู ความปลอดภัย ใต้ การเชื่อมต่อ เลข 2" width="492">

     เห็น: หน้า **ความปลอดภัย**

  3. ใน **BENTO Scene** เลื่อนลงถึง **โหมด TLS ของโบรกเกอร์** เลือก **TLS ฝั่งโบรกเกอร์**

     <img src="../../slides/img/steps/s14/s14-st-a4-03.webp" alt="ตัวเลือก TLS ฝั่งโบรกเกอร์ เลข 3" width="640">

     เห็น: วงกลมหน้าตัวเลือกถูกเลือก

  4. ใน **BENTO Scene** ใต้กรอบโหมด กด **บันทึกและเริ่มโบรกเกอร์ใหม่**

     <img src="../../slides/img/steps/s14/s14-st-a4-04.webp" alt="ปุ่ม บันทึกและเริ่มโบรกเกอร์ใหม่ เลข 4" width="640">

     เห็น: หัวข้อ **สถานะ TLS** แถว **ตอนนี้** เป็น เปิด TLS

  5. ใน **BENTO Scene** มุมขวาของหน้าต่าง กด **✕**

     <img src="../../slides/img/steps/s14/s14-st-a4-05.webp" alt="ปุ่มกากบาทปิดหน้าต่างตั้งค่า เลข 5" width="420">

     เห็น: กลับมาหน้าระบบ

  **ทาง B (ทางเลือก ไม่ใช่ทางหลัก)** ใช้ CE ตั้งค่าคาบ 5 แล้ว: ทำขั้น 18–21 แทนขั้น 6–17

  6. ใน**เบราว์เซอร์** เปิด [`s05_scene_tls_publish.py`](https://github.com/Advance-Innovation-Centre-AIC/embedded-systems-integration/blob/main/sessions/s05-mqtt-mqtts/examples/s05_scene_tls_publish.py) กดไอคอน **Copy raw file**

     <img src="../../slides/img/steps/s14/s14-st-a4-06.webp" alt="ไอคอน Copy raw file ข้างปุ่ม Raw เลข 6" width="640">

     เห็น: โค้ดอยู่ในคลิปบอร์ด

  7. ใน **BENTO IDE** แท็บ **Python** คลิกกลางโค้ด

     <img src="../../slides/img/steps/s14/s14-st-a4-07.webp" alt="ช่องโค้ดในแท็บ Python เลข 7" width="640">

     เห็น: เคอร์เซอร์กะพริบ

  8. ใน **BENTO IDE** กด **Ctrl+A** (Mac **⌘A**)

     <img src="../../slides/img/steps/s14/s14-st-a4-08.webp" alt="โค้ดเก่าถูกเลือกทั้งหมดเป็นแถบสี เลข 8" width="640">

     เห็น: โค้ดเก่าถูกเลือกทั้งหมด

  9. ใน **BENTO IDE** กด **Ctrl+V** (Mac **⌘V**)

     <img src="../../slides/img/steps/s14/s14-st-a4-09.webp" alt="ไฟล์ s05 หลังวาง เลข 9" width="640">

     เห็น: บรรทัด 1 ขึ้นต้น `# s05_scene_tls_publish.py`

  10. ใน **BENTO Scene** แผง **ต่อบอร์ด** กด **วิธีต่อบอร์ดใหม่**

      <img src="../../slides/img/steps/s14/s14-st-a4-10.webp" alt="หัวข้อ วิธีต่อบอร์ดใหม่ ในแผง ต่อบอร์ด (IP ปิดไว้) เลข 10" width="360">

      เห็น: แผงกางออก เห็น IP เครื่องนี้ · ถ้าจอคุณมีป้าย **MQTT เปิดเฉพาะเครื่องนี้** บอร์ดจะต่อไม่ได้ ให้กด **ตั้งค่าความปลอดภัย** ในป้าย เปิดให้บอร์ดในเครือข่ายต่อ แล้วจับคู่ใหม่ (คาบ 11 กิจกรรม 2)

  11. ใน **BENTO Scene** ใต้ **IP เครื่องนี้** กดไอคอนคัดลอก

      <img src="../../slides/img/steps/s14/s14-st-a4-11.webp" alt="ไอคอนคัดลอกข้าง IP เครื่องนี้ (IP ปิดไว้) เลข 11" width="360">

      เห็น: ได้ IP เครื่องนี้ในคลิปบอร์ด

  12. ใน **BENTO IDE** บรรทัด 37 `SCENE_IP` คลิกระหว่าง `""`

      <img src="../../slides/img/steps/s14/s14-st-a4-12.webp" alt="บรรทัด 37 SCENE_IP เลข 12" width="640">

      เห็น: เคอร์เซอร์อยู่ระหว่างเครื่องหมายคำพูด

  13. ใน **BENTO IDE** กด **Ctrl+V** (Mac **⌘V**)

      <img src="../../slides/img/steps/s14/s14-st-a4-13.webp" alt="บรรทัด 37 ที่จะวาง IP เลข 13" width="640">

      เห็น: IP อยู่ในเครื่องหมายคำพูด

  14. ใน **BENTO IDE** บรรทัด 40 `DESK` พิมพ์เลขโต๊ะ 2 หลักแทน `00`

      <img src="../../slides/img/steps/s14/s14-st-a4-14.webp" alt="บรรทัด 40 DESK เลข 14" width="640">

      เห็น: ตรงกับชื่อที่จับคู่ `eva-<เลขโต๊ะ>`

  15. ใน **BENTO IDE** แถบซ้ายบน กด **Program to Device**

      <img src="../../slides/img/steps/s14/s14-st-a4-15.webp" alt="ปุ่ม Program to Device เลข 15" width="640">

      เห็น: จอ Eva Kit เริ่มทำงาน

  16. ที่จอ **Eva Kit** อ่านป้ายและบรรทัดสถานะ

      <img src="../../slides/img/steps/s14/s14-st-a4-16.webp" alt="จอ Eva Kit ป้าย LIVE และพอร์ต TLS เลข 16" width="640">

      เห็น: **LIVE** และ **พอร์ต … - TLS** (เลขพอร์ตในภาพเป็นของเครื่องทดสอบ ของคุณอาจต่างกัน)

  17. ใน **BENTO Scene** แผง **ต่อบอร์ด** ดูรายการบอร์ดที่ต่ออยู่

      <img src="../../slides/img/steps/s14/s14-st-a4-17.webp" alt="ป้าย TLS ข้างชื่อบอร์ดตัวอย่าง เลข 17" width="432">

      เห็น: ป้าย **TLS** ข้างชื่อบอร์ดของเรา

  **ทาง B (ทางเลือก ไม่ใช่ทางหลัก)** (ใช้ CE ตั้งค่าคาบ 5 แล้ว): ขั้น 18–21 แทนขั้น 6–17

  18. ใน **BENTO IDE** เปิดลิงก์ [`aiot-s11-07-real-reading-over-tls`](https://ide.bentoedge.com/?example=aiot-s11-07-real-reading-over-tls&board=ifx.psoc_edge_e84.eval_epc2)

      <img src="../../slides/img/steps/s14/s14-st-a4-18.webp" alt="การ์ดตัวอย่างใน BENTO IDE เลข 18" width="640">

      เห็น: การ์ดตัวอย่างชื่อนี้กลางจอ

  19. ใน **BENTO IDE** ท้ายการ์ด กด **Open in Python**

      <img src="../../slides/img/steps/s14/s14-st-a4-19.webp" alt="ปุ่ม Open in Python ท้ายการ์ด เลข 19" width="640">

      เห็น: โค้ดอยู่ในแท็บ **Python**

  20. ใน **BENTO IDE** แถบซ้ายบน กด **Program to Device**

      <img src="../../slides/img/steps/s14/s14-st-a4-20.webp" alt="ปุ่ม Program to Device เลข 20" width="640">

      เห็น: จอ Eva Kit เริ่มทำงาน (ต้องตั้งค่าคาบ 5 ทาง B แล้ว)

  21. ที่จอ **Eva Kit** อ่านป้ายสถานะ

      <img src="../../slides/img/steps/s14/s14-st-a4-21.webp" alt="ป้ายสถานะของ aiot-s11-07 (ภาพจาก Emulator) เลข 21" width="640">

      เห็น: **ช่องเข้ารหัสพร้อม** (ภาพคือตอนยังไม่ตั้งค่า)

#### ② ใครอ่าน ใครสั่ง
กรอกตารางของ 4 ชิ้นเอง แถวแรกเป็นตัวอย่าง

  | ชิ้น | อ่านอะไร | สั่งอะไรได้ |
  |---|---|---|
  | Eva Kit | คำสั่งของตัวเอง 1 topic | ส่งค่าและ heartbeat |
  | reTerminal | | |
  | Mobile App | | |
  | Scene | | |

  กรอกเสร็จแล้วเทียบกับ **กติกาของคอร์ส** (ให้สิทธิ์เท่าที่ชิ้นนั้นต้องใช้ ไม่ใช่ผลวัด): reTerminal อ่านทุก topic ของสาย สั่งได้เรื่องเดียวที่จำเป็น เช่น รับทราบ Mobile App อ่านค่าสรุปและเตือน มือถือทางสะพานอ่านอย่างเดียว คำสั่งรับทราบส่งจากแอปโหมด scene บนโน้ตบุ๊ก Scene หรือจากจอ reTerminal ส่วน Scene เห็นทุกอย่างและสั่งได้ตามบทบาทเจ้าของ

<img src="../../slides/img/steps/s14/s14-crop-ack-button.webp" alt="จอที่อ่านเป็นหลัก มีปุ่มสั่งปุ่มเดียวคือรับทราบเตือน" width="480">

*ตัวอย่างจอที่อ่านเป็นหลัก: สั่งได้ปุ่มเดียวคือ **รับทราบเตือน***

#### ③ แผงความปลอดภัย: รับทราบ ไม่เท่ากับ แก้
**ทาย:** กดรับทราบแล้ว ปุ่มโล่จะหายแดงไหม

  1. ใน **BENTO Scene** แถบบน กด **เปลี่ยนระบบ**

     <img src="../../slides/img/steps/s14/s14-st-ack-01.webp" alt="ปุ่ม เปลี่ยนระบบ เลข 1" width="640">

     เห็น: รายการระบบ

  2. ใน **BENTO Scene** รายการระบบ คลิก **ถังน้ำเล็ก**

     <img src="../../slides/img/steps/s14/s14-st-ack-02.webp" alt="รายการ ถังน้ำเล็ก เลข 2" width="624">

     เห็น: ฉากถังน้ำเล็ก

  3. ใน **BENTO Scene** แถบบน กด **แผงช่าง**

     <img src="../../slides/img/steps/s14/s14-st-ack-03.webp" alt="ปุ่ม แผงช่าง เลข 3" width="480">

     เห็น: แผง **เหตุขัดข้อง** ขวาล่าง

  4. ใน **BENTO Scene** แผง **เหตุขัดข้อง** กด **ใบรับรองดิจิทัลของ VT-1 หมดอายุ**

     <img src="../../slides/img/steps/s14/s14-st-ack-04.webp" alt="ปุ่ม ใบรับรองดิจิทัลของ VT-1 หมดอายุ เลข 4" width="540">

     เห็น: แถบเตือนเหนือภาพ

  5. ใน **BENTO Scene** ท้ายแถบเตือน กด **รับทราบ**

     <img src="../../slides/img/steps/s14/s14-st-ack-05.webp" alt="ปุ่ม รับทราบ ท้ายแถบเตือน เลข 5" width="640">

     เห็น: แถบเตือนหาย

  6. ใน **BENTO Scene** แถวใต้แถบบน กดปุ่มโล่ข้าง **PLC**

     <img src="../../slides/img/steps/s14/s14-st-ack-06.webp" alt="ปุ่มโล่ 1 อันตราย และแผงความน่าเชื่อถือ เลข 6" width="480">

     เห็น: โล่ยังแดง **1 อันตราย** แผงความน่าเชื่อถือเปิดขวา

  ปุ่มรับทราบปิดแถบหรือเสียงได้ แต่สถานะเตือนต้องอยู่จนเหตุหายจริง

#### ④ ตรวจ 13 ข้อ เฉพาะข้อที่เปลี่ยน

  1. ใน **BENTO IDE** แท็บ **Python** วางโค้ดจอ reTerminal ของเรา

     <img src="../../slides/img/steps/s14/s14-st-c13-01.webp" alt="ไฟล์จอ reTerminal ในแท็บ Python เลข 1" width="640">

     เห็น: โค้ดจอของเราเต็มช่อง

  2. ใน **BENTO IDE** ทางขวาของ Program to Device กด **Download .py**

     <img src="../../slides/img/steps/s14/s14-st-c13-02.webp" alt="ปุ่ม Download .py เลข 2" width="640">

     เห็น: ได้ไฟล์ `main.py`

     แถบแคบ: ปุ่มเหลือแต่ไอคอนลูกศรลง ชี้เมาส์แล้วขึ้น ดาวน์โหลดไฟล์ที่เปิดอยู่

  3. ใน **BENTO Scene** แถบบน กด **ไฟล์**

     <img src="../../slides/img/steps/s14/s14-st-c13-03.webp" alt="ปุ่ม ไฟล์ บนแถบบน เลข 3" width="480">

     เห็น: เมนูเปิดลง (เปิดระบบของสายเราไว้ก่อน)

  4. ใน **BENTO Scene** เมนู **ไฟล์** กด **ตรวจ BENTO App ตามมาตรฐาน…**

     <img src="../../slides/img/steps/s14/s14-st-c13-04.webp" alt="เมนู ตรวจ BENTO App ตามมาตรฐาน ในเมนู ไฟล์ เลข 4" width="480">

     เห็น: หน้าต่างเลือกไฟล์

  5. ใน **BENTO Scene** หน้าต่างเลือกไฟล์ ดับเบิลคลิก `main.py`

     <img src="../../slides/img/steps/s14/s14-st-c13-05.webp" alt="เลือก main.py ในหน้าต่างเลือกไฟล์ หัวรายงานขึ้นชื่อ main.py เลข 5" width="640">

     เห็น: รายงานขึ้น ชื่อไฟล์อยู่หัวรายงาน

  6. ใน **BENTO Scene** รายงาน อ่านแถว **FAIL** ทีละข้อ

     <img src="../../slides/img/steps/s14/s14-st-c13-06.webp" alt="แถว FAIL ในรายงาน เลข 6" width="640">

     เห็น: ใต้ข้อที่ FAIL บอกบรรทัดที่พบ

  7. ใน **BENTO IDE** แก้ 1 ข้อตามที่รายงานบอก

     <img src="../../slides/img/steps/s14/s14-st-c13-07.webp" alt="ช่องโค้ดที่จะแก้ เลข 7" width="640">

     เห็น: ข้อ 8 ต้องมีบล็อก `# SECURITY:` ถ้ารายงานบอกว่าขาดข้อ ให้คัดลอกข้อความหลังคำว่า "ไม่ตรงคำต่อคำ:" มาใส่ในบล็อก ทั้งไทยและอังกฤษ (เปลี่ยนภาษาของ Scene แล้วตรวจซ้ำ จะเห็นอีกภาษา) บรรทัดแรกของข้อขึ้นต้นด้วย `# -` บรรทัดถัดไปและข้อความอังกฤษขึ้นต้นด้วย `#` แล้วเว้น 3 ช่อง แต่ละบรรทัดไม่เกิน 72 ตัวอักษร

  8. ใน **BENTO IDE** กด **Download .py** อีกครั้ง

     <img src="../../slides/img/steps/s14/s14-st-c13-08.webp" alt="ปุ่ม Download .py อีกครั้ง เลข 8" width="640">

     เห็น: ได้ไฟล์ใหม่

  9. ใน **BENTO Scene** หน้ารายงาน กด **ตรวจอีกไฟล์**

     <img src="../../slides/img/steps/s14/s14-st-c13-09.webp" alt="ปุ่ม ตรวจอีกไฟล์ ท้ายรายงาน เลข 9" width="640">

     เห็น: หน้าต่างเลือกไฟล์

  10. ใน **BENTO Scene** หน้าต่างเลือกไฟล์ ดับเบิลคลิกไฟล์ใหม่

      <img src="../../slides/img/steps/s14/s14-st-c13-10.webp" alt="เลือกไฟล์ใหม่ รายงานรอบใหม่ข้อ 8 เป็น PASS เลข 10" width="640">

      เห็น: ข้อที่แก้เป็น **PASS**

- **บอร์ดมีปัญหา:** เปิด [`aiot-s11-07-real-reading-over-tls`](https://ide.bentoedge.com/?example=aiot-s11-07-real-reading-over-tls&board=ifx.psoc_edge_e84.eval_epc2) กด **Run on Emulator** อ่านบรรทัด 99–107 ส่วนขั้นที่ทำใน Scene กับ IDE ไม่ใช้บอร์ด
- **ผ่านเมื่อ:** ตารางบทบาทกรอกครบ 4 แถว ผลตรวจ 13 ข้อ: ข้อที่ตัวอย่างเดิมผ่าน ไฟล์ของเราต้องยังผ่าน (ถ้าวางไฟล์ link ของคาบ 11 ไว้ ไม่นับข้อ 2 และ 5) ใต้ข้อ 7 ไม่มีบรรทัด "มีรหัสผ่าน โทเคน หรือกุญแจอยู่ในโค้ด" (บรรทัด `username=` กับ `password=` ขึ้นได้ ตัวอย่าง Scene ก็ขึ้น) ในโค้ดมีบล็อก `# SECURITY:` และอธิบายได้ว่าป้ายเข้ารหัสสองแบบมาจากไหน โดยชี้ป้าย **TLS** ข้างชื่อ Eva Kit ในแผงต่อบอร์ดของ Scene (ทาง A) หรือป้าย "ช่องเข้ารหัสพร้อม" บนจอ Eva Kit (ทาง B) ให้โค้ชดู

  <img src="../../slides/img/steps/s14/s14-crop-check-sec.webp" alt="รายงานตรวจ ข้อ 7 PASS ข้อ 8 FAIL เลข 1 ที่ข้อ 8" width="720">

  *① ข้อ 8 มองหาบล็อก `# SECURITY:` และข้อความความปลอดภัยของระบบที่เปิดอยู่ ขาดอย่างใดอย่างหนึ่งจะ FAIL (ภาพจาก Scene รุ่นก่อน)*

- **ถ้าไม่เห็นแบบนี้:** ไม่เห็นกลุ่มโหมด TLS ให้เลื่อนลงใต้กลุ่ม การเชื่อมต่อ ไม่มีป้าย TLS แปลว่าจับคู่ก่อนเปิดโหมด TLS ให้ถอนสิทธิ์แล้วจับคู่ใหม่ (คาบ 11 กิจกรรม 2) ข้อ 2 FAIL แปลว่า topic ไม่ใช่ PREFIX + topic ของระบบ หรือเปิดระบบผิดก่อนตรวจ ไม่มีปุ่ม **ใบรับรองดิจิทัลของ VT-1 หมดอายุ** แปลว่ายังไม่ได้เลือก **ถังน้ำเล็ก** หรือยังไม่ได้เปิด **แผงช่าง**

### ซ้อมสาธิต 5 นาทีและซ้อมเหตุขัดข้อง (งานรวม ระดับ 5)
ของพังตอนซ้อมวันนี้ดีกว่าพังครั้งแรกต่อหน้ากรรมการ

- **เป้า:** สาธิต 5 นาทีตามลำดับของ Demo Day และไปต่อได้เมื่อมีของพัง

**ทำ:** พอของพัง พูด 4 ประโยค: บอกสิ่งที่เห็น ("ตอนนี้ Scene ปิดไป") ชี้ว่าระบบรู้ตัว ("จอขึ้นออฟไลน์ ค่านี้ค้างมา … วินาที") บอกว่าระบบทำอะไรต่อ ("Eva กำลังลองต่อใหม่ โดยรอนานขึ้นทีละเท่า") แล้วไปต่อ ลำดับสาธิตตาม [โจทย์ MVP ข้อ 8](../../project/MVP_BRIEF_th.md) การ์ดเหตุขัดข้อง: ปิด Scene ถอดไฟ Eva Kit ปิด Wi-Fi ของมือถือ หรือการ์ดเปล่า

1. บนโน้ตบุ๊กหรือมือถือ เริ่มอัดจอ แล้วรันเส้นทางเต็มหนึ่งรอบ

   <img src="../../slides/img/guide/bs_window.webp" alt="จอ Scene ที่จะอัด" width="640">

   เห็น: ได้คลิปสำรองในเครื่อง

2. บนโน้ตบุ๊ก ใน **System Settings** › **Wi-Fi** (Windows: **Settings** หน้า **Network & internet**) กดสวิตช์ **Wi-Fi** ให้ปิด

   <img src="../../slides/img/steps/s14/s14-st-demo-02.webp" alt="สวิตช์ Wi-Fi ในหน้า System Settings ของ Mac เลข 2" width="640">

   เห็น: สวิตช์ **Wi-Fi** เป็นสีเทา

3. บนโน้ตบุ๊ก ใน **File Explorer** (Mac: **Finder**) ดับเบิลคลิกไฟล์คลิปที่อัดไว้

   <img src="../../slides/img/steps/s14/s14-st-demo-03.webp" alt="ไฟล์ คลิปสำรอง.mov ในหน้าต่าง Finder เลข 3" width="640">

   เห็น: เล่นได้โดยไม่ใช้เน็ต

4. จัดจอ Scene reTerminal Eva Kit และแอปให้เห็นพร้อมกัน จับเวลา 5:00

   <img src="../../slides/img/steps/s14/s14-st-demo-04.webp" alt="หน้าต่าง Scene หนึ่งในจอที่ต้องเห็น เลข 4" width="640">

   เห็น: เพื่อนต่างสายเห็นครบทุกจอ

5. ที่จอที่พัง (โค้ชหยิบการ์ด 1 ใบ) พูด ก ข ค ง

   <img src="../../slides/img/steps/s14/s14-st-demo-05.webp" alt="จอที่บอกว่า offline (ภาพจาก Emulator) เลข 5" width="586">

   เห็น: ชี้ป้ายบนจอประกอบคำพูด

6. ที่จอเดิม กู้หรือข้ามภายใน 30 วินาที

   <img src="../../slides/img/steps/s14/s14-st-demo-06.webp" alt="จอที่ยังใช้ได้ตอนออฟไลน์ (ภาพจาก Emulator) เลข 6" width="640">

   เห็น: สาธิตต่อจนจบ (SIM หรือคลิปสำรอง)

**การ์ดแต่ละใบ จอควรเป็นแบบนี้**

  <img src="../../slides/img/steps/s14/s14-p28-gap.webp" alt="จอ aiot-s12-03 ออฟไลน์ เลข 1 สายตอนนี้ เลข 2 ป้าย MQTT ออฟไลน์ เลข 3 รออีก 60000 ms ลองมาแล้ว 5 ครั้ง" width="720">

  *① **สายตอนนี้** offline (บอกสิ่งที่เห็น) ② **MQTT: ออฟไลน์** (ระบบรู้ตัว) ③ รออีก 60000 ms ลองมาแล้ว 5 ครั้ง (ระบบทำอะไรต่อ)*

  <img src="../../slides/img/ex/hmi-security-scene-basic.webp" alt="จอป้อมยามขึ้น SIM จับคู่ BENTO IDE ใน Scene สีเหลือง" width="720">

  *การ์ดปิด Scene: จอที่เคย LIVE ขึ้น **LOST** สีแดง จอที่ยังไม่เคยต่อได้ขึ้น **SIM** สีเหลือง (ในภาพ) และ Eva ถอยห่างแล้วต่อกลับเอง*

  <img src="../../slides/img/steps/s14/s14-crop-eva-missing.webp" alt="จอ reTerminal ใน Emulator ขึ้น Eva: ข้อมูลขาด" width="420">

  *การ์ดถอดไฟ Eva: จอ reTerminal ขึ้น "Eva: ข้อมูลขาด" และแอปขึ้น "ขาดการติดต่อ"*

  <img src="../../slides/img/course/app-scene-noconn.webp" alt="แอปป้ายหลุด กำลังต่อใหม่ เกจเป็นขีด ยังไม่มีข้อมูล" width="360">

  *หลุดจาก broker: ป้าย "หลุด กำลังต่อใหม่..." ไม่โชว์ค่าเก่า (มือถือไม่มีเน็ตเลย ป้ายขึ้น "ไม่มีเน็ต") การ์ดเปล่าคือไม่มีอะไรพัง*

- **ควรเห็น:** ตอนของพัง จอของเรามีป้ายหรือข้อความที่บอกว่าข้อมูลขาด (เช่น ออฟไลน์ SIM หรือ ขาดการติดต่อ … (ค่าเก่า)) ไม่ใช่โชว์ค่าเก่าเหมือนค่าสด
- **บอร์ดมีปัญหา:** ซ้อมกับ BENTO Emulator (กด **Run on Emulator**) และใช้การ์ดปิด Scene เป็นเหตุขัดข้อง
- **ซ้อมคนเดียว:** ตั้งเวลาปลุกในมือถือไว้กลางการสาธิต เสียงดังเมื่อไรให้ปิด Scene เอง
- **ผ่านเมื่อ:** สาธิตจบภายใน 5:00 ตอนของพัง จอบอกได้เองว่าพังตรงไหน กู้หรือข้ามไปได้ภายใน 30 วินาที และเปิดคลิปสำรองได้โดยไม่ใช้เน็ต
- **ถ้าไม่เห็นแบบนี้:** ของพังแล้วจอไม่บอกอะไร กลับไปกิจกรรม 3 ให้จอขึ้นว่าค่าค้างก่อน แล้วซ้อมใหม่

  <img src="../../slides/img/steps/s14/s14-crop-poor-body.webp" alt="จอตอนเน็ตหลุดที่ไม่มีป้ายสถานะและไม่มีตัวนับ" width="640">

  *จอแบบที่ไม่บอกอะไร (สำเนาที่ตัดป้าย net ออก) จอของเราต้องไม่เป็นแบบนี้*

### ด่านของคาบ (โค้ชติ๊ก 3 ข้อ)
- **ด่าน 0** (ต้นงานลงมือ): Eva Kit รัน `aiot-s12-03-reconnect-backoff` (**Program to Device** บอร์ดมีปัญหา: **Run on Emulator**) แล้วป้าย **สายตอนนี้** ขึ้น offline และ **ครั้งถัดไปรออีก (ms)** ไต่จาก 2000 เป็น 4000 (ปูพื้นภาพ 1)

  <img src="../../slides/img/steps/s14/s14-crop-backoff-labels.webp" alt="ป้ายสายตอนนี้ ครั้งถัดไปรออีก และลองมาแล้ว" width="720">

  *โค้ชดูสามช่องนี้ (ภาพตอนไต่ถึง 32000 แล้ว)*

- [ ] **ด่าน 1** ตารางชื่อ 3 ชิ้นไม่ซ้ำ และชี้ในไฟล์ Eva ของเราได้ว่าคูณระยะที่ไหน รีเซ็ตที่ไหน เพดานเท่าไร (กิจกรรม 1 และ 2)
- [ ] **ด่าน 2** heartbeat กับ alert ใช้ timer คนละตัว และจอบอกได้ว่าค่าค้าง ไม่ใช่โชว์ค่าเก่าเหมือนค่าสด (กิจกรรม 3)
- [ ] **ด่าน 3** ผลตรวจ 13 ข้อ: ข้อที่ตัวอย่างเดิมผ่าน ไฟล์ของเราต้องยังผ่าน (ถ้าวางไฟล์ link ของคาบ 11 ไว้ ไม่นับข้อ 2 และ 5) ไม่มีรหัสผ่านในโค้ด และซ้อมสาธิตจบใน 5:00 โดยจอบอกเองว่าพังตรงไหน (กิจกรรม 4 และงานรวม)

ติดเกิน 5 นาที อ่านกล่อง "ถ้าไม่เห็นแบบนี้" ท้ายหน้าสไลด์ ถามเพื่อนข้าง ๆ แล้วค่อยเรียกโค้ช ข้อไหนยังไม่ผ่าน โค้ชเขียน "ไปต่อ 1 ข้อ" ให้หนึ่งบรรทัด **แฟ้มหลักฐานของคาบนี้ 3 ชิ้น:** ตารางชื่อ 3 ชิ้น ภาพจอตอนส่งไม่ออกหรือ "Eva: ข้อมูลขาด" และผลตรวจ 13 ข้อพร้อมคลิปสำรอง (ปิดชื่อบอร์ดและ IP ด้วยกล่องทึบ)

### ผสมจริง + จำลอง และโบรกเกอร์ห้องเรียน
- **เป้า:** เห็นว่าบอร์ดจริงที่เงียบไปไม่ทำให้ Scene กลับไปใช้ค่าจำลองเอง และรู้ว่าความปลอดภัยของ broker เป็นส่วนหนึ่งของงานทนทาน
- **ใช้จริงที่ไหน:** เซนเซอร์ที่เงียบแต่จอยังโชว์ค่าล่าสุดเหมือนปกติ ทำให้คนหน้างานเชื่อค่าที่เก่าไปแล้ว
- **ดูว่าค่ามาจากไหน:** แผงข้อความ MQTT ของ Scene คอลัมน์ **ที่มา** ขึ้น **บอร์ด** เมื่อค่ามาจากบอร์ดหรือโปรแกรมที่จับคู่ และขึ้น **Scene** พร้อมป้าย **จำลอง** เมื่อ Scene สร้างเอง แท็บกรองมี **ทั้งหมด** / **บอร์ด** / **Scene**

  <img src="../../slides/img/steps/s11/s11-live-4-mqtt-source-column.webp" alt="แผงข้อความ MQTT เลข 1 คอลัมน์ที่มา เลข 2 แถวบอร์ด เลข 3 แถว Scene จำลอง" width="720">

  *① คอลัมน์ **ที่มา** ② แถวจาก **บอร์ด** ③ แถวที่ **Scene** สร้างเอง (จำลอง) ภาพนี้ใช้ Emulator แทนบอร์ด และไม่มีป้าย รับจากบอร์ดแล้ว*

**ทำ (ผสมจริง + จำลอง):** เตรียม: ทำขั้น C ของหน้า [ผสมจริง + จำลอง](../../tracks/HYBRID_th.md) ให้ Eva Kit ส่งค่าแทนอุปกรณ์

1. ใน **BENTO Scene** แผง **บอร์ดจริงแทนอุปกรณ์** กด **ใช้ค่าจากบอร์ด** ที่แถวของเรา

   <img src="../../slides/img/steps/s14/s14-st-mix-01.webp" alt="ปุ่ม ใช้ค่าจากบอร์ด ที่แถว soil1 เลข 1" width="406">

   เห็น: **บอร์ดส่งค่าแล้ว 1 ค่า** ใต้ชื่อค่าที่สลับ (ภาพคือแถว soil1 ของฟาร์ม ก่อนกด)

2. ที่บอร์ด **Eva Kit** ดึงสาย USB ออก

   <img src="../../slides/img/steps/s14/s14-st-mix-02.webp" alt="สาย USB ที่ช่อง KITPROG3 ของบอร์ด Eva Kit เลข 2" width="490">

   เห็น: บอร์ดหยุดส่ง

3. ใน **BENTO Scene** รอ 1 นาที ดูตัวนับใต้ **บอร์ดจริงแทนอุปกรณ์**

   <img src="../../slides/img/steps/s14/s14-st-mix-03.webp" alt="ตัวนับ จำลอง รอบอร์ด รับจากบอร์ดแล้ว เลข 3" width="377">

   เห็น: ยังเป็น **รับจากบอร์ดแล้ว** เกจค้างค่าเดิม

4. ใน **BENTO Scene** แถวเดิม กด **กลับไปให้ Scene จำลอง**

   <img src="../../slides/img/steps/s14/s14-st-mix-04.webp" alt="ปุ่ม กลับไปให้ Scene จำลอง เลข 4" width="406">

   เห็น: ป้ายกลับเป็น **จำลอง**

**ตอบ:** จอยังดูเหมือนสด จะรู้ได้อย่างไรว่าบอร์ดหายไปแล้ว

- **บอร์ดมีปัญหา:** เทียบกับตัวนับ **ส่งไม่ออก** ของ `aiot-s12-05-hmi-survives-offline` ด้วย **Run on Emulator**
- **ผ่านเมื่อ:** มีบันทึก 1 บรรทัด: เวลาที่หยุด ป้ายที่เห็น และวิธีที่จะรู้ว่าบอร์ดหาย (เช่น ดูเวลาของข้อความล่าสุดในแผงข้อความ MQTT หรือให้บอร์ดส่ง heartbeat)
- **ทำ (โบรกเกอร์ห้องเรียน):** โบรกเกอร์ห้องเรียนไม่รับคนไม่ระบุตัว ต้องมีรหัสผ่าน และถ้าบัญชีเดียวมีเกิน 5 การเชื่อมต่อ จะถูกตัดตัวใหม่ ลองอ่านตารางอาการต่อไม่ได้ในลิงก์ด้านล่าง แล้วเลือก 2 อาการมาเขียนว่าจะเตือนผู้ใช้อย่างไร ทางหลักบนโบรกเกอร์ห้องเรียนคือ TLS พอร์ต `8886` (ใบรับรองสาธารณะ ไม่ต้องติดตั้งไฟล์) ใช้ได้กับ Eva Kit ส่วน reTerminal โมดูล MQTT ใช้พอร์ต `1884` (ไม่เข้ารหัส) โค้ชบอกค่าที่ใช้ Eva Kit ต้องเฟิร์มแวร์ 1.13.4 ขึ้นไป และต่อได้เฉพาะโบรกเกอร์ห้องเรียน โฮสต์อื่นยังขึ้น `no CA from pairing` เฟิร์มแวร์เก่ากว่านั้นและ reTerminal ใช้ทางสำรองพอร์ต `1884` (ไม่เข้ารหัส ใช้เฉพาะรหัสห้องเรียน) รูปแบบเต็มอยู่ในลิงก์ "ค่าที่ต้องใช้" ด้านล่าง

  <img src="../../slides/img/steps/s14/s14-crop-broker-mode.webp" alt="โหมดโบรกเกอร์ของ Scene ไม่รับผู้เชื่อมต่อที่ไม่มีรหัสจากเครือข่าย" width="720">

  *① โหมดโบรกเกอร์ของ Scene บอกว่ารับใคร (ใช้เป็นตัวอย่างเท่านั้น ไม่ใช่โบรกเกอร์ห้องเรียน)*

- **ผ่านเมื่อ (โบรกเกอร์):** มี 2 อาการพร้อมข้อความเตือนที่คนทั่วไปเข้าใจ
- **อ่านต่อ:** [ผสมจริง + จำลอง](../../tracks/HYBRID_th.md) และ [ค่าที่ต้องใช้ topic และเมื่อต่อไม่ได้](../../tracks/CLASS_BROKER_th.md)

### ทำภารกิจที่เริ่มด้วยของพัง (สนามของฉัน)
- **เป้า:** ภารกิจของกลุ่มที่เริ่มด้วยเหตุขัดข้องรันได้ และจอบอกได้เองว่าข้อมูลขาด
- **ใช้จริงที่ไหน:** เซนเซอร์ที่เงียบต้องขึ้นว่า "ไม่มีข้อมูล" หรือ "ไม่ทราบ" ไม่ใช่ 0 หรือ ปกติ ไม่อย่างนั้นถังน้ำล้นหรือตู้ยาเสียโดยไม่มีใครรู้
- **ตัวอย่างและภารกิจ:** เลือกแถวของสายเรา (ตัวอย่างที่ Eva ไม่ขึ้นในช่องค้นหา เปิดด้วยลิงก์)

| ระบบ | ตัวอย่าง | ภารกิจ | ผล |
|---|---|---|---|
| ฟาร์มผัก | [`hmi-farm-scene-basic`](https://ide.bentoedge.com/?example=hmi-farm-scene-basic) | `fail_safe_soil` เซนเซอร์ดินไม่ส่งข้อมูล ต้องหยุดรดน้ำ และ `plc_offline` PLC ไม่ตอบ ต้องเตือน | ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 |
| อาคาร | [`hmi-building-scene-basic`](https://ide.bentoedge.com/?example=hmi-building-scene-basic) | `meter_comm` จับมิเตอร์ ID ซ้ำบนสาย RS-485 | ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 |
| สายบรรจุขวด | [`hmi-industry-scene-basic`](https://ide.bentoedge.com/?example=hmi-industry-scene-basic) และ [`hmi-industry-scene-mid`](https://ide.bentoedge.com/?example=hmi-industry-scene-mid) (ของ Dev Kit อ่านใน Emulator เท่านั้น) | `oee_unknown` ข้อมูลเครื่องหาย ต้องแสดง OEE ว่าไม่ทราบ ห้ามแสดง 0 | ผ่านเมื่อรันตัวอย่างจาก Explorer ที่ความเร็ว x10 โดยตัวอย่างคือ `hmi-industry-scene-mid` ไม่ใช่ตัว basic |

**ทำ:** บรรทัดของฟังก์ชันในตัวอย่าง (ก่อนวาง 5 บรรทัด): ฟาร์ม `on_fail_safe_soil()` 1306 และ `on_plc_offline()` 1310, อาคาร `on_meter_comm()` 1032, สายบรรจุขวด `on_oee_unknown()` 944 (basic) และ 1127 (mid) ไม่มีแถวตรง: ใช้ภารกิจของตัวเองแล้วทำขั้น 15

1. ใน **BENTO IDE** เปิดลิงก์ตัวอย่างของสายเรา เช่น [`hmi-farm-scene-basic`](https://ide.bentoedge.com/?example=hmi-farm-scene-basic)

   <img src="../../slides/img/steps/s14/s14-st-mis-01.webp" alt="การ์ดตัวอย่างฟาร์ม เลข 1" width="640">

   เห็น: การ์ดตัวอย่าง

2. ใน **BENTO IDE** ท้ายการ์ด กด **Open in Python**

   <img src="../../slides/img/steps/s14/s14-st-mis-02.webp" alt="ปุ่ม Open in Python ท้ายการ์ด เลข 2" width="640">

   เห็น: โค้ดอยู่ในแท็บ **Python**

3. ใน **BENTO Scene** แถบบน กด **เปลี่ยนระบบ**

   <img src="../../slides/img/steps/s14/s14-st-mis-03.webp" alt="ปุ่ม เปลี่ยนระบบ เลข 3" width="640">

   เห็น: รายการระบบ

4. ใน **BENTO Scene** รายการระบบ คลิกระบบของสายเรา (ฟาร์มผัก อาคาร หรือสายบรรจุขวด ตามตัวอย่างในขั้น 1)

   <img src="../../slides/img/steps/s14/s14-st-mis-04.webp" alt="รายการระบบ (ในภาพเลือกถังน้ำเล็ก) เลข 4" width="624">

   เห็น: ฉากของระบบนั้น

5. ใน **BENTO Scene** จับคู่ BENTO IDE (BENTO IDE จำการจับคู่ครั้งล่าสุดเท่านั้น เปลี่ยนไปใช้อีกระบบ หรือกลับมาจากระบบอื่นที่จับคู่ไว้ ให้จับคู่ใหม่ · Scene ต้องเปิดระบบตรงกับตัวอย่าง): ถ้า Scene แชร์ให้บอร์ดอยู่แล้ว ไม่ต้องเปลี่ยนการเชื่อมต่อ จับคู่ได้เลย ถ้ายังไม่แชร์ ให้ตั้งเป็น **เครื่องนี้เท่านั้น** ก่อน › กด **จับคู่ BENTO IDE** › กด **คัดลอก** ที่แถว **IDE บนเครื่องนี้** แล้วใน **BENTO IDE** ปุ่ม **BENTO Scene** › วางในช่อง **ข้อความ QR** › **จับคู่ · Pair** (ขั้นเต็มอยู่ในคาบ 1 กิจกรรม 1)

   <img src="../../slides/img/course/s01-pair-scene.webp" alt="หน้าต่างจับคู่ BENTO IDE ของ Scene เลข 1 ช่องให้โปรแกรมใน BENTO IDE แทนอุปกรณ์ (ปล่อยตามเดิม) เลข 2 รหัส 9 ตัวกับเวลาที่ใช้ได้อีก เลข 3 รายการที่อยู่สำหรับคัดลอก แถวล่างสุดคือ IDE บนเครื่องนี้" width="420">

   เห็น: การ์ด **เชื่อมต่อ BENTO Scene** ขึ้น **จับคู่กับ … แล้ว**

6. ใน **BENTO IDE** ดูบรรทัด 1 ยังเป็น `SCENE_IP = ""` ไม่ต้องแก้

   <img src="../../slides/img/steps/s14/s14-st-mis-06.webp" alt="หกบรรทัดแรกของโค้ด เริ่มที่ SCENE_IP เลข 6 (ภาพถ่ายตอนลากเลือกไว้ ไม่ต้องเลือก)" width="640">

   เห็น: บรรทัด 1 คือ `SCENE_IP = ""`

7. ไม่ต้องวาง 5 บรรทัดจาก Scene IDE ใส่ที่อยู่และพอร์ตให้เองตอนกด **Run on Emulator**

   <img src="../../slides/img/course/s01-pair-ide.webp" alt="การ์ดเชื่อมต่อ BENTO Scene ใน IDE หลังจับคู่แล้ว เลข 1 ปุ่มตรวจการเชื่อมต่อ เลข 2 ชื่อ Scene ที่จับคู่และ PREFIX เลข 3 ปุ่มเปิดใน Scene" width="420">

   เห็น: ไม่ได้พิมพ์ IP หรือ `localhost` ลงในโค้ด

8. ใน **BENTO IDE** เหนือโค้ด กด **Run on Emulator** <!-- emu-ok: Scene mode-1 teaching -->

   <img src="../../slides/img/steps/s14/s14-st-mis-08.webp" alt="ปุ่มรันบน Emulator เหนือโค้ด เลข 8" width="640">

   เห็น: จอตัวอย่างขึ้นใน Emulator

9. ใน **BENTO IDE** แผง **OUTLINE** ขวา คลิก `on_fail_safe_soil()` (ภารกิจของแถวเรา)

   <img src="../../slides/img/steps/s14/s14-st-mis-09.webp" alt="on_fail_safe_soil ในแผง OUTLINE เลข 9" width="418">

   เห็น: โค้ดกระโดดไปฟังก์ชันนั้น

10. ใน **BENTO Scene** แถบบน กด **แผงช่าง**

    <img src="../../slides/img/steps/s14/s14-st-mis-10.webp" alt="ปุ่ม แผงช่าง เลข 10" width="480">

    เห็น: แผงขวาล่างเปิด

11. ใน **BENTO Scene** แผงขวาล่าง กดแท็บ **ภารกิจ**

    <img src="../../slides/img/steps/s14/s14-st-mis-11.webp" alt="แท็บ ภารกิจ เลข 11" width="504">

    เห็น: รายการภารกิจ

12. ใน **BENTO Scene** ที่ภารกิจของแถวเรา กด **เริ่ม**

    <img src="../../slides/img/steps/s14/s14-st-mis-12.webp" alt="ปุ่ม เริ่ม ท้ายแถวภารกิจ เลข 12" width="504">

    เห็น: เหตุขัดข้องเกิดในฉาก

13. ในจอ **Emulator** ดูตอนของพัง

    <img src="../../slides/img/steps/s14/s14-st-mis-13.webp" alt="ตัวอย่างจอที่บอกว่าข้อมูลขาด (ภาพจาก Emulator) เลข 13" width="470">

    เห็น: เห็นข้อความ ข้อมูลขาด หรือ ไม่ทราบ ค่าของอุปกรณ์ที่พังต้องไม่กลายเป็น 0 (เลข 0 ใหญ่ในภาพคือจำนวนเรียกที่ยังเปิด ไม่ใช่ค่าของอุปกรณ์)

14. ใน **BENTO Scene** การ์ดภารกิจ อ่านผล

    <img src="../../slides/img/steps/s14/s14-st-mis-14.webp" alt="การ์ดผลภารกิจ เลข 14" width="523">

    เห็น: **ผ่าน** **ไม่ผ่าน** หรือ **ยังตัดสินไม่ได้**

15. ใน **BENTO Scene** (ไม่มีแถวตรง) แท็บ **เหตุขัดข้อง** แถว **เซนเซอร์หยุดส่ง** กด **หยุดส่งข้อมูล**

    <img src="../../slides/img/steps/s14/s14-st-mis-15.webp" alt="ปุ่ม หยุดส่งข้อมูล เลข 15" width="540">

    เห็น: จอต้องบอกว่าข้อมูลขาด

<img src="../../slides/img/steps/s14/s14-crop-failsafe-code.webp" alt="โค้ด on_fail_safe_soil คืนค่า soil_stale ในกรอบเลข 2" width="640">

*กรอบ ② `on_fail_safe_soil()` คืนค่า `soil_stale()` (ภาพจาก Scene 0.6.9 รุ่นเก่า เลขบรรทัด 1014 ไม่ตรงกับปัจจุบัน ใช้เลขในข้อ 3)*

- **ควรเห็น:** การ์ดภารกิจสรุปผลอย่างใดอย่างหนึ่ง: **ผ่าน**, **ไม่ผ่าน** หรือ **ยังตัดสินไม่ได้** ผลของภารกิจกลุ่มนี้ โค้ชเฉลยบนจอ
- **บอร์ดมีปัญหา:** ไม่กระทบขั้นนี้ ภารกิจตัดสินบน Emulator อยู่แล้ว
- **ผ่านเมื่อ:** ภาพผลภารกิจ และภาพจอตอนข้อมูลขาด พร้อมบอกว่าจอรู้ได้อย่างไรว่าเซนเซอร์เงียบ
- **ถ้าไม่เห็นแบบนี้:** ภารกิจไม่ผ่านเพราะหมดเวลา อ่านบรรทัด **ค่าตอนตัดสิน** ดูว่าบอร์ดรายงานช้าไปหรือไม่รายงานเลย

### เพิ่มกุญแจที่อยู่ใน Secure Core (ความสามารถเพิ่มเติม ไม่บังคับ)
- **เป้า:** Eva Kit พิสูจน์ตัวเองกับ Scene ด้วยใบรับรองของบอร์ดเอง (mTLS) และกุญแจลับไม่ออกจาก Secure Core (`CM33_S`) ของชิป
- **ใช้จริงที่ไหน:** บอร์ดที่ไม่มีใบรับรองของตัวเองจะถูกปฏิเสธตั้งแต่ตอนต่อ ไม่ใช่แค่ถูกจับได้ทีหลัง

**ทำ:** ทำพร้อมผู้สอน `mqtt.enrol()` บันทึกใบรับรองลง Secure Core ของ Eva Kit

1. ใน **BENTO Scene** มุมขวาบน กด **ตั้งค่า**

   <img src="../../slides/img/steps/s14/s14-st-sec-01.webp" alt="ปุ่ม ตั้งค่า มุมขวาบนของ Scene เลข 1" width="540">

   เห็น: หน้าต่าง **ตั้งค่า**

2. ใน **BENTO Scene** เมนูซ้ายของหน้าต่าง กด **ความปลอดภัย**

   <img src="../../slides/img/steps/s14/s14-st-sec-02.webp" alt="เมนู ความปลอดภัย ใต้ การเชื่อมต่อ เลข 2" width="492">

   เห็น: หน้า **ความปลอดภัย**

3. ใน **BENTO Scene** ที่ **โหมด TLS ของโบรกเกอร์** เลือก **mTLS: อุปกรณ์ต้องมีใบรับรอง**

   <img src="../../slides/img/steps/s14/s14-st-sec-03.webp" alt="ตัวเลือก mTLS เลข 3" width="640">

   เห็น: ตัวเลือก mTLS ถูกเลือก

   หลังเปิด mTLS บอร์ดที่ยังไม่ enrol ถูกปฏิเสธ (`tls: this Scene needs a client certificate; run mqtt.enrol() first`) เป็นเรื่องปกติ ทำขั้น 5 ต่อ

4. ใน **BENTO Scene** กด **บันทึกและเริ่มโบรกเกอร์ใหม่**

   <img src="../../slides/img/steps/s14/s14-st-sec-04.webp" alt="ปุ่ม บันทึกและเริ่มโบรกเกอร์ใหม่ เลข 4" width="640">

   เห็น: บอร์ดหลุดครู่หนึ่งแล้วต่อกลับ

5. ใน **BENTO IDE** ช่อง TERMINAL พิมพ์ `mqtt.enrol()` แล้ว Enter (ทำพร้อมผู้สอน)

   <img src="../../slides/img/steps/s14/s14-st-sec-05.webp" alt="บรรทัดพิมพ์ใน TERMINAL เลข 5" width="640">

   เห็น: บอร์ดส่งคำขอใบรับรอง

6. ใน **BENTO Scene** เลื่อนลงถึง **การรับบอร์ดเข้าระบบ**

   <img src="../../slides/img/steps/s14/s14-st-sec-06.webp" alt="หัวข้อ การรับบอร์ดเข้าระบบ (ภาพจำลอง) เลข 6" width="500">

   เห็น: การ์ดใต้ **คำขอที่รออยู่** (รอ 10 นาที)

7. ที่จอ **Eva Kit** หน้าแรก แตะการ์ด **Secure Core Security** (อยู่ในแถวการ์ด ปัดจึงเห็น)

   <img src="../../slides/img/steps/s14/s14-st-sec-07.webp" alt="จอ Eva Kit จริง หน้าแรก: เลข 7 การ์ด Secure Core Security" width="500">

   เห็น: หน้า **Secure Core Security**

8. ที่จอ **Eva Kit** แตะแท็บ **Key**

   <img src="../../slides/img/steps/s14/s14-st-sec-08.webp" alt="จอ Eva Kit จริง หน้า Secure Core Security: เลข 8 แท็บ Key (เลขประจำเครื่องปิดทับไว้)" width="500">

   เห็น: ลายนิ้วมือกุญแจของบอร์ด (แท็บ **Cloud** มีลายนิ้วมือ CA)

9. ใน **BENTO Scene** การ์ดคำขอ เทียบลายนิ้วมือกับจอบอร์ดทีละกลุ่ม

   <img src="../../slides/img/steps/s14/s14-st-sec-09.webp" alt="ลายนิ้วมือกุญแจของบอร์ดในการ์ดคำขอ เลข 9" width="500">

   เห็น: ต่างกลุ่มไหน กด **ปฏิเสธ** · ภาพใช้คำขอจากบอร์ดจำลอง

10. ใน **BENTO Scene** การ์ดเดิม ที่ **ระดับกุญแจ** เลือกพร้อมผู้สอน

    <img src="../../slides/img/steps/s14/s14-st-sec-10.webp" alt="ช่อง ระดับกุญแจ เลข 10" width="500">

    เห็น: วงกลมหน้าระดับถูกเลือก

11. ใน **BENTO Scene** ตรงทุกกลุ่มแล้ว กด **รับบอร์ดนี้**

    <img src="../../slides/img/steps/s14/s14-st-sec-11.webp" alt="ปุ่ม รับบอร์ดนี้ เลข 11" width="500">

    เห็น: Scene ถามรหัสลับ

12. ใน **BENTO Scene** หน้าต่างยืนยัน พิมพ์รหัสลับของเจ้าของ

    <img src="../../slides/img/steps/s14/s14-st-sec-12.webp" alt="ช่อง รหัสลับของเจ้าของ ในหน้าต่าง ยืนยันว่าเป็นเจ้าของ เลข 12" width="372">

    เห็น: รหัสขึ้นเป็นจุด

13. ใน **BENTO Scene** หน้าต่างเดียวกัน กด **ยืนยันตัวตน**

    <img src="../../slides/img/steps/s14/s14-st-sec-13.webp" alt="ปุ่ม ยืนยันตัวตน ในหน้าต่าง ยืนยันว่าเป็นเจ้าของ เลข 13" width="372">

    เห็น: แถว Eva Kit ขึ้นว่ายืนยันแล้ว

14. ใน **BENTO IDE** แถบซ้ายบน กด **Program to Device**

    <img src="../../slides/img/steps/s14/s14-st-sec-14.webp" alt="ปุ่ม Program to Device เลข 14" width="640">

    เห็น: ไฟล์ทาง A ของคาบ 5 ต่อกลับได้

<img src="../../slides/img/guide/w50_enrol_card_073_th.webp" alt="หน้าการรับบอร์ดเข้าระบบ ลายนิ้วมือ CA คำขอที่รออยู่ และใบรับรองที่ออกแล้ว" width="420">

*หน้า **การรับบอร์ดเข้าระบบ** (ภาพจำลองของ Scene 0.7.3 บอร์ดสมมติ)*

- **ควรเห็น:** ขั้น 6 การ์ดคำขอของ Eva Kit ขึ้นใต้ **คำขอที่รออยู่** ขั้น 13 แถวของ Eva Kit ขึ้นว่ายืนยันแล้ว (ผลบนจอโค้ชเฉลย)
- **บอร์ดมีปัญหา:** ขั้น 5–14 ต้องใช้ Eva Kit กับผู้สอน ถ้าไม่มี ให้อ่านหน้า **การรับบอร์ดเข้าระบบ** จากภาพในสไลด์ (ภาพจำลองจากโค้ดหน้าจอของ Scene 0.7.3 บอร์ดในภาพเป็นบอร์ดสมมติ) แล้วตอบว่าลายนิ้วมือสองกลุ่มต้องตรงกันเพื่ออะไร
- **ผ่านเมื่อ:** แถวของ Eva Kit ใน Scene ขึ้นว่ายืนยันแล้ว และบอกโค้ชได้ว่าทำไมบอร์ดที่ไม่มีใบรับรองถูกปฏิเสธตั้งแต่ handshake
- **ระวัง:** บอร์ดของห้องเปิด debug port ไว้ ปิดแล้วย้อนกลับไม่ได้ ห้ามปิด

### การบ้าน
- **วิดีโอ 3 เรื่อง** (ลิงก์อยู่ในสไลด์หน้า "การบ้าน: ดูวิดีโอ 3 เรื่อง แล้วตอบเรื่องละ 1 ข้อ"): What is Mutual TLS (mTLS)? ดูแล้วตอบว่าถ้าใบรับรองของบอร์ดหมดอายุ broker จะทำอย่างไร และจอของเราควรบอกอะไร, Watchdog Timer - What is it, and how to use it in MicroPython ดูแล้วตอบว่าในลูปของเรา ควรบันทึกเวลารอบล่าสุดตรงไหน จึงจะจับอาการค้างได้จริง (Eva Kit รุ่นนี้ไม่มี watchdog ให้โปรแกรมใช้ เราจึงเฝ้าลูปเอง), MQTT Last Will and Testament (ช่อง HiveMQ) ดูแล้วตอบว่าจอของเราจะรู้ได้อย่างไรว่าบอร์ดเงียบเพราะหลุด ไม่ใช่เพราะค่าไม่เปลี่ยน
- **Design Thinking:** ตามหัวข้อ 5
- **คลิปความรู้ 1 เรื่อง:** ตามหัวข้อ 6

## 5. Design Thinking สัปดาห์นี้
ขั้น: **Test (รอบ 2)** ใช้ใบงาน [`design-thinking/dt-5-test_th.md`](../../design-thinking/dt-5-test_th.md)

ตอนซ้อมเหตุขัดข้อง ถามตัวเองว่า "ตอนเน็ตหลุด ผู้ใช้ของเรารู้ไหมว่าค่าบนจอยังเชื่อได้หรือเปล่า" ถ้ายังไม่รู้ ให้แก้ข้อนี้ก่อน Demo Day

## 6. คลิปประจำสัปดาห์ (ส่งก่อนคาบถัดไป)

**คลิปความรู้** คาบนี้ตั้งอยู่บนเทคนิคทำระบบให้ทน คือชื่อที่ไม่ชนกัน การต่อใหม่แบบถอยห่าง heartbeat และสิทธิ์ของแต่ละชิ้น ซึ่งหลายคนยังไม่เคยเรียน

โค้ชสุ่มหัวข้อให้คุณ 1 ข้อจากตารางนี้ แล้วประกาศผลให้ทั้งห้อง รวมคุณ 3–4 คนจะได้หัวข้อเดียวกัน แต่ละคนยกตัวอย่างจากหน้างานของตัวเอง คลิปจึงไม่ซ้ำกัน

| หัวข้อ | อธิบายอะไร | อ่านที่ |
|---|---|---|
| **a1** ชื่อซ้ำ broker เตะตัวเก่าออก | ทำไม client id ต้องไม่ซ้ำ สองบอร์ดที่ใช้ชื่อเดียวกันต่อติดแล้วหลุดสลับกันอย่างไร และกฎชื่อของ Scene มีอะไรบ้าง | สไลด์ "กิจกรรม 1 ตั้งชื่ออุปกรณ์ให้ไม่ชนกับใคร" (กล่องทำไมชื่อต้องไม่ซ้ำ) และ `aiot-s10-07-disconnect-frees-id` |
| **a2** ต่อใหม่แบบถอยห่าง | ทำไมรอนานขึ้นทีละเท่าแทนการต่อรัว ตั้งเพดานจากอะไร และทำไมต้องรีเซ็ตระยะห่างเมื่อต่อได้แล้ว | สไลด์ "ต่อใหม่แบบถอยห่าง: รอนานขึ้นทีละเท่า ต่อได้แล้วรีเซ็ต" และ `aiot-s12-03-reconnect-backoff` |
| **a3** heartbeat กับ alert และค่าที่ค้าง | heartbeat บอกว่ายังอยู่ alert บอกว่ามีอะไรเปลี่ยน ฝั่งรับรู้ได้อย่างไรว่าอีกฝั่งเงียบไป และจอต้องบอกอย่างไรว่าค่าค้าง | สไลด์ 'heartbeat บอกว่า "ยังอยู่" ส่วน alert บอกว่า "เปลี่ยน"' และ "จอรอดเน็ตหลุด: ลูปจอแยกจากลูปเน็ต", `aiot-s12-04-heartbeat-and-alert` และ `aiot-s12-05-hmi-survives-offline` |
| **a4** ใครอ่าน ใครสั่ง: MQTTs กับสิทธิ์ของแต่ละชิ้น | MQTTs ปิดท่อระหว่าง Eva Kit กับ Scene แต่ไม่ได้กำหนดว่าใครสั่งอะไรได้ ทำไมจอที่อ่านเป็นหลักควรสั่งได้แค่เรื่องเดียวที่จำเป็น | สไลด์ "① MQTTs บน Eva Kit เท่านั้น ② ใครอ่าน ใครสั่ง" และ "รับทราบ ไม่เท่ากับ แก้" |

เล่าหัวข้อที่ได้ให้เพื่อนฟัง 3 เรื่อง

1. **มันคืออะไร** อธิบายหัวข้อที่ได้ด้วยคำของคุณเอง
2. **มีประโยชน์อย่างไร** ใช้ทำอะไรในหน้างานหรือสายที่คุณสนใจ ยกตัวอย่างจริง 1 อย่าง
3. **เทคนิคง่าย ๆ ที่ช่วยให้เข้าใจ** เปรียบเทียบกับของใกล้ตัว วาดภาพ หรือวิธีจำที่คุณใช้เอง

- ยาวไม่เกิน 2:00 นาที · แนะนำแนวตั้ง 9:16 (แนวนอนก็ได้)
- ส่งที่ [space.bentoedge.com](https://space.bentoedge.com) ด้วยบัญชี @go.buu.ac.th (วิธีโพสต์: สไลด์คาบ 1 และ [clips/README_th.md](../../clips/README_th.md))
- สิ่งที่ห้ามมีในคลิปมีเท่านี้: รหัส Wi-Fi ความลับ (รหัสผ่าน PIN รหัสจับคู่ รหัสกลุ่ม โทเคน) และข้อมูลส่วนตัวของคนอื่น
- กติกาเต็มและวิธีสุ่ม: [clips/README_th.md](../../clips/README_th.md)

## 7. สรุปท้ายคาบ (5 นาที)
จดกิจกรรมที่ผ่าน (0–5), ความมั่นใจ (1–5), ตอนซ้อมเหตุขัดข้องมีอะไรพังแล้วรอด อะไรยังไม่รอด และ 3 อย่างที่ต้องแก้ก่อน Demo Day

**สถานะ 3 บรรทัด** ส่งให้ทีมและโค้ช อย่างละ 1 บรรทัด: **ทำแล้ว** **ติดอยู่** **ต่อไป**

```
s14 | กิจกรรม _/5 | มั่นใจ _/5 | ทำแล้ว: ________ | ติดอยู่: ________ | ต่อไป: ________
```

เขียนตามที่เกิดขึ้นจริง ถ้ายังไม่รอดก็เขียนว่ายังไม่รอด สามข้อนี้คือการบ้านของเราก่อน Demo Day

## 8. ติดขัด?
| อาการ | ลองทำ |
|---|---|
| ต่อติดแล้วหลุดสลับกัน | สาเหตุคือ client id ซ้ำกับเพื่อนหรือกับตัวเองรอบก่อน บอร์ดที่จับคู่แล้วต่อด้วย `client_id=None` (ใช้ชื่อที่จับคู่) ถ้าชื่อที่จับคู่ซ้ำเพื่อน ให้จับคู่ใหม่ด้วยเลขโต๊ะของตัวเอง และเรียก `mqtt.disconnect()` ตอนเลิกใช้ ([`aiot-s10-07-disconnect-frees-id`](https://ide.bentoedge.com/?example=aiot-s10-07-disconnect-frees-id)) |
| ปิด Scene แล้วบอร์ดค้างนาน | IP ผิดหรือต่อไม่ได้ทำให้ MQTT ค้างนาน ให้ทดสอบ IP ก่อน และใส่ backoff |
| ระยะห่างต่อใหม่ขึ้นไปค้างที่เพดาน | ลืมรีเซ็ตเมื่อต่อกลับได้ |
| alert ยิงรัวตอนค่าแกว่งแถวเกณฑ์ | ใส่ช่วงเว้นของ alert และกฎยืนยัน N รอบ (คาบ 13) |
| Eva Kit ต่อ TLS ไม่ติด | ทาง A: โหมด TLS ของ Scene ยังเปิดอยู่ไหม และจับคู่กับระบบที่เปิดอยู่ไหม<br>ทาง B: รันไฟล์ตั้งค่าของคาบ 5 ใหม่ แล้วรอ `is_connected` ก่อนส่ง<br>ระหว่างนี้ใช้ MQTT ธรรมดาในวง LAN ไปก่อน |
| ตรวจ 13 ข้อแล้วข้อ 2 FAIL | topic ต้องเขียนเป็น PREFIX ต่อด้วยชื่อ topic ที่ระบบมีในเครื่องหมายคำพูด และต้องเปิดชุดระบบที่ถูกก่อนกดตรวจ ถ้าต่อด้วยตัวแปร (เช่น `PREFIX + n`) ตัวตรวจอ่านชื่อไม่ออกและขึ้น FAIL ตัวอย่างหลายตัวที่ยังไม่แก้ก็เป็น จดเหตุผลไว้ |
| Modbus บน reTerminal ไม่ขึ้นค่า | เปิดเซิร์ฟเวอร์ Modbus ของระบบและเพิ่ม IP ของ reTerminal ใน Scene แล้วหรือยัง (เตรียมสนามข้อสุดท้าย) เปิดแล้วให้คัดลอก 5 บรรทัดใหม่ โดย `PLC_PORT` ต้องตรงกับแผงต่อบอร์ด (เช่น 5020) ไม่ใช่ 0 และไม่ใช่ 502 |
| กดรับทราบแล้ว แต่ปุ่มโล่ยังแดง | ปกติ การกดรับทราบไม่ได้แก้ปัญหา ปุ่มโล่จะหายแดงเมื่อแก้ต้นเหตุแล้วเท่านั้น |
| กล่อง 5 บรรทัดขึ้น `PLC_PORT = 0` | ยังไม่ได้เปิดเซิร์ฟเวอร์ Modbus ของระบบ ทำเตรียมสนามข้อสุดท้าย แล้วคัดลอก 5 บรรทัดใหม่ |
| IDE ให้เลือกบอร์ดครั้งแรก | คลิกการ์ด **PSoC Edge Eval Kit (Eva Kit)** อย่าเลือก TESAIoT Dev Kit ที่ถูกเน้นไว้เป็นค่าแรก |
| ตั้ง client id เป็น `<prefix>-<device>` แล้ว Scene ไม่ให้เข้า | บอร์ดที่จับคู่แล้วต่อด้วย `client_id=None` และใช้ชื่อที่จับคู่เป็น client id |
| ไม่แน่ใจว่าตารางชื่อชนกับใครไหม | ให้เพื่อนอ่านตารางชื่อ แล้วถามว่า "ถ้าสองคนใช้ชื่อนี้จะเกิดอะไร" |
| ป้าย **สายตอนนี้** ของตัวอย่าง backoff ขึ้น **offline** ตั้งแต่เริ่ม | ปกติ ถ้ายังไม่ได้ใส่ชื่อผู้ใช้กับรหัสผ่านบนบัตร (บรรทัด 26–27) broker ปฏิเสธ จึง offline และถอยห่างให้ดู ใส่บัญชีจริงแล้วต่อได้จะขึ้น online (ห้ามเก็บรหัสผ่านลงไฟล์) |
| จอ reTerminal ไม่รู้ว่าส่งไม่ออก | ดูตัวนับ "ส่งไม่ออก" ในตัวอย่าง `aiot-s12-05-hmi-survives-offline` |
| หา `machine.WDT` หรือ `machine.reset()` บน Eva Kit ไม่เจอ | เฟิร์มแวร์ Eva Kit 1.13.x ไม่มี watchdog ให้โปรแกรมใช้ ใช้ตัวเฝ้าระดับแอปในกิจกรรม 3 แทน |
| อยากเริ่มโปรแกรมใหม่จากโค้ด | ใช้ `machine.soft_reset()` บอร์ดขึ้น `- NORMAL BOOT -` และ REPL กลับมาภายในราว 6 วินาที ตัวแปรเดิมหายหมด (เริ่ม MicroPython ใหม่ ไม่ได้รีเซ็ตชิป) |
| อยากรู้ว่าบอร์ดรีเซ็ตครั้งล่าสุดเพราะอะไร | เรียก `psoc_edge.system_reset_cause()` |
| ไอคอนบนจอไม่ขึ้น (ตัวอย่าง `ui-image`) | ชื่อไอคอนสะกดผิด ใช้ได้เฉพาะชื่อที่อยู่ในหัวไฟล์ เช่น `check` `cross` `heart` |
| Eva Kit เคยจับคู่ตอน Scene เปิดโหมด TLS ด้วยเฟิร์มแวร์ก่อน 1.13.2 | อัปเดตเป็น Eva Kit 1.13.2 ขึ้นไป แล้วถอนสิทธิ์และจับคู่ใหม่เพื่อได้รหัสชุดใหม่ (คาบ 11 กิจกรรม 2) |
| ทาง A เพิ่งเปิดโหมด TLS หลังจับคู่ แล้ว Eva Kit ไม่ต่อ TLS | ถอนสิทธิ์แล้วจับคู่ใหม่ (คาบ 11 กิจกรรม 2) ไฟล์ Eva ของคาบ 11 ต่อ TLS ให้เองเมื่อจับคู่ตอน Scene เปิดโหมด TLS |
| reTerminal ต่อ Scene ที่เปิดโหมด TLS ไม่ได้ | reTerminal ก่อน 2.3.3 ใช้ MQTT ธรรมดา อัปเดตเป็น 2.3.3 ขึ้นไป ถ้าอัปเดตไม่ได้ ให้สาธิต MQTTs ของ Eva Kit แยกช่วง แล้วรัน MVP ทั้งชุดตอนโหมด TLS ปิด |
| กดรับทราบจากมือถือทางสะพานไม่ได้ | มือถือทางสะพานอ่านอย่างเดียว ส่งคำสั่งรับทราบจากแอปโหมด scene บนโน้ตบุ๊ก Scene หรือจากจอ reTerminal |
| หาปุ่ม **Download .py** ไม่เจอ | อยู่ในแถบเครื่องมือด้านบนของ BENTO IDE ทางขวาของ **Program to Device** ถ้าแถบแคบจะเหลือแต่ไอคอนลูกศรลง ชี้เมาส์แล้วขึ้น ดาวน์โหลดไฟล์ที่เปิดอยู่ |
| TLS ยังต่อไม่ได้จนใกล้หมดเวลา | ใช้ MQTT ธรรมดาไปก่อน แล้วอัดคลิปตอน TLS ใช้ได้เป็นหลักฐาน |
| ขึ้น `the secure core refused to store the certificate` | เฟิร์มแวร์ Eva Kit ก่อน 1.13.0 ไม่รับใบใหม่อีกหลังเปิดเครื่องใหม่ ใช้กับ Scene ได้ตัวเดียว |
| อยากขอใบรับรองใหม่บนกุญแจเดิม | ตั้งแต่เฟิร์มแวร์ Eva Kit 1.13.0 ใช้ `mqtt.enrol(renew=True)` ได้หนึ่งครั้งต่อการรีเซ็ตบอร์ด ครั้งที่สองจะบอกให้รีเซ็ตแล้วรันใหม่ ไฟดับระหว่างต่ออายุ ใบเดิมยังอยู่ |
| ต่ออายุแล้วขึ้น `the certificate could not be installed or does not match the key` | เฟิร์มแวร์ของบอร์ดเก่ากว่ารุ่นที่ต่ออายุได้ ให้ผู้สอนลงเฟิร์มแวร์ Eva Kit รุ่นล่าสุดก่อน แล้วสั่งใหม่ |
| เรียก `enrol` หรือ `renew` หลังรีเซ็ตบอร์ดแล้วการต่อ TLS ล้ม | เรียกเร็วเกินไป รอให้ Wi-Fi ต่อติดก่อน พิมพ์ `wifi.is_connected()` ที่ TERMINAL ต้องได้ `True` |
| กังวลว่า enrol แล้วจะจับคู่ใหม่ไม่ได้ | การจับคู่ (`mqtt.pair`) ไม่เกี่ยวกับข้อนี้ จับคู่ใหม่ได้เสมอ |
