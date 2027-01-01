# คาบที่ 5 Eva Kit ส่งข้อมูลออกเน็ต: Wi-Fi, MQTT และ MQTTs

> **ชุดเก่า ไม่ใช้อ้างอิง** · ชุดปัจจุบันของคาบ 5: [สไลด์](../../slides/v2-s05.html) · [ใบงาน](../../worksheets/v2-s05.md)

- **หลักสูตร:** Embedded Systems Integration
- **คาบที่:** 5 จาก 15 ใช้เวลา 3 ชั่วโมง
- **อุปกรณ์:** Eva Kit, BENTO IDE กับ BENTO Emulator บนโน้ตบุ๊ก, โบรกเกอร์ห้องเรียน `broker.bentoedge.com` (บัญชีของตัวเองจาก `/me`) และ BENTO Scene บนโน้ตบุ๊ก (งานรวม)
- **สไลด์:** [slides/esi-s05.html](../../slides/esi-s05.html)

<!-- glance -->
<img src="../../slides/img/ex/aiot-s10-01-topic-design.webp" alt="ภาพหน้าจอของจริงที่เกี่ยวกับคาบนี้" width="560">

**ตอนจบคาบ เราจะได้:** Eva Kit ส่งค่าจริงขึ้น `broker.bentoedge.com` ทางพอร์ตเข้ารหัส (TLS 8886) และส่งแบบเข้ารหัสเข้า BENTO Scene ได้

| ชอบลงมือก่อน | ชอบอ่านหลักก่อน | ชอบดูตัวอย่างก่อน |
|---|---|---|
| เปิด `aiot-s10-01-topic-design` กด Open in Python แล้วกด Program to Device (บอร์ดมีปัญหา: Run on Emulator) | อ่านหน้า "broker ส่งต่อตามชื่อ topic" ในสไลด์ก่อน แล้วค่อยเริ่มกิจกรรม 1 | ดูภาพด้านบน แล้วบอกตัวเองว่าจอนี้ตอบคำถามอะไรให้คนหน้างาน |

ติดตรงไหนแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย
<!-- /glance -->

### วันนี้เราจะได้ทำอะไร และใช้จริงที่ไหน

| งาน | ตัวอย่างที่เปิด | ใช้จริงที่ไหน |
|---|---|---|
| **กิจกรรม 1** ต่อ Wi-Fi ให้บอร์ดได้ IP | `aiot-s02-01-wifi-first-connect` | เครื่องวัดในห้องเย็นต้องออกเน็ตได้ก่อนจะส่งค่า |
| **กิจกรรม 2** ตั้งชื่อ topic และรูปข้อความ | `aiot-s10-01-topic-design` และ `aiot-s10-02-payload-shape` | ห้องเย็นหลายสาขา อ่านชื่อ topic ก็รู้ว่าค่ามาจากสาขาไหน |
| **กิจกรรม 3** ส่งค่าขึ้น broker | `aiot-s10-03-connect-and-publish` | เปิดดูอุณหภูมิห้องเย็นจากมือถือ |
| **กิจกรรม 4** รับคำสั่งกลับ และนับว่าถึงจริงกี่ใบ | `aiot-s10-04-subscribe-command` และ `aiot-s10-06-sent-is-not-delivered` | สั่งปั๊มจากไกล แล้วต้องรู้ว่าคำสั่งไปถึงจริง |
| **งานรวม** ล็อกสายด้วย MQTTs | Scene ถังน้ำเล็ก (`tiny/`) กับไฟล์ `s05_scene_tls_publish.py` | ข้อมูลถังน้ำในโรงงาน คนในวง Wi-Fi เดียวกันดักอ่านไม่ออก |

กิจกรรม 1, 3, 4 และงานรวมต้องมีบอร์ดที่ต่อ Wi-Fi ได้ และบัญชี broker ถ้าวันนี้ยังไม่พร้อม ทำหัวข้อ "ถ้าบอร์ดหรือ Wi-Fi ไม่พร้อม" ท้ายหมวดกิจกรรมแทน (Emulator กับ Scene ถังน้ำเล็ก) กิจกรรม 2 รันบน Emulator ได้เลย

> หลักของคาบนี้: **`publish()` คืน True ยังไม่แปลว่าถึง ต้องดูฝั่งรับด้วย**

## 1. เมื่อจบคาบ ทำอะไรได้

- **LO1** ต่อ Eva Kit เข้า Wi-Fi และอ่าน IP ได้ โดยรหัส Wi-Fi อยู่บนบอร์ดเท่านั้น ไม่อยู่ในไฟล์ที่แชร์หรือในคลิป
- **LO2** ออกแบบชื่อ topic แบบ ราก/อุปกรณ์/ชนิด และ payload JSON ที่เล็ก คงที่ มีหน่วย และมีตัวตนของอุปกรณ์
- **LO3** publish ค่าขึ้น broker และ subscribe รับคำสั่งกลับมาทำตามบน Eva Kit ได้
- **LO4** พิสูจน์ได้ด้วยตัวเลขว่า `publish()` คืน True ไม่ได้แปลว่าข้อความถึงปลายทาง
- **LO5** ส่งข้อมูลจาก Eva Kit ผ่าน MQTTs (TLS) เข้า BENTO Scene บนโน้ตบุ๊กของตัวเอง อธิบายได้ว่า MQTTs กันอะไรได้และกันอะไรไม่ได้ และบอกได้ว่า reTerminal ก่อนกับหลังรุ่น 2.3.3 ต่อ Scene ต่างกันอย่างไร (ก่อน 2.3.3 ใช้ MQTT ธรรมดาในวง LAN ปิด ส่วน 2.3.3 ขึ้นไปต่อ TLS ได้หลังจับคู่)
- **LO6** เขียนข้อความมุมมองผู้ใช้ (Point of View) และคำถาม "เราจะ...ได้อย่างไร" (How Might We) จากบทสัมภาษณ์ (Design Thinking ขั้น Define)

## 2. จังหวะ 3 ชั่วโมง (โค้ชกับนักกีฬา)

| เวลา | ช่วง | ใครทำอะไร |
|---|---|---|
| 0:00 | ดูคลิปเพื่อนและโค้ชสุ่มถามสด | เปิดคลิปความรู้ของคาบ 4 หัวข้อละ 1 คลิป ถามว่า "บอร์ดส่งอะไรออกไปบ้าง" |
| 0:20 | ปูพื้นก่อนลงมือ 2 ภาพ ภาพละราว 4 นาที (โค้ชทำ 1 นาที ผู้เรียนลอง 3 นาที) | ① broker ของห้องกับ topic ของเรา: โค้ชทวนว่าคาบ 1 อ่าน topic กับ JSON ของ `tiny/tank` ใน Scene แล้ว และถามว่าถ้า subscribe พื้นที่ของเพื่อนจะได้อะไร ผู้เรียนอ่านป้ายในภาพว่า topic ของเราขึ้นต้นด้วย `bento/<ผู้ใช้>/` ② ส่งเมื่อเปลี่ยน + ส่งว่ายังอยู่: ผู้เรียนเปิด `aiot-s12-04-heartbeat-and-alert` บน Emulator ดู beat กับ alert เรื่องท่อเปิดกับท่อปิดผนึก (TLS) ย้ายไปเปิดงานรวม |
| 0:40 | ลงมือ: กิจกรรม 1 และ 2 แล้วทดสอบบัญชี broker จากนั้นกิจกรรม 3 ลองเล่น LVGL ขั้น 4 และกิจกรรม 4 | ทำคนเดียว กิจกรรม 3–4 ต้องเห็นข้อความของตัวเองที่ตัวรับ และส่งสำเนาเข้าพื้นที่กลาง `class/<รหัสรุ่น>/` ให้โค้ชเห็นบนจอรวมของห้อง |
| 2:05 | พัก 10 นาที | |
| 2:15 | งานรวม: ล็อกสายด้วย MQTTs | Scene บนโน้ตบุ๊กเป็น server คู่กับ `s05_scene_tls_publish.py` (Eva Kit เท่านั้น) |
| 2:45 | ด่านของคาบ | โค้ชติ๊ก 3 ข้อ และเขียน "ไปต่อ 1 ข้อ" ให้ข้อที่ยังไม่ผ่าน |
| 2:50 | สรุปท้ายคาบ | บันทึก 1 บรรทัด การบ้านอยู่ในหัวข้อ "การบ้าน" |

## 3. เตรียมสนาม (ทำก่อนเริ่มกิจกรรม)

- [ ] เปิด BENTO IDE ที่ `https://ide.bentoedge.com/` ด้วย Chrome หรือ Edge คลิกการ์ด **PSoC Edge Eval Kit** ที่ **Welcome** เสียบ Eva Kit ด้วยสาย USB-C แล้ว **Connect** พอร์ต **KitProg3** ([คาบ 2](../s02-kickoff/README.md) ข้อ 3)
- [ ] **Wi-Fi ที่บอร์ดใช้ได้:** Hotspot มือถือของทีม (ไฟล์ตัวอย่างเขียนไว้ว่า `bento-teamXX` เพราะ Wi-Fi ที่ต้อง login บอร์ดใช้ไม่ได้) หรือวงที่โค้ชบอก รหัสโค้ชบอกปากเปล่า ต่อที่การ์ด **Wi-Fi Setting** บนบอร์ด (Scan เลือกวง Connect พิมพ์รหัส แตะเครื่องหมายถูก) จนเห็น **Connected** และ **IP Address**
- [ ] แตะการ์ด **Playground** บนหน้าหลักของบอร์ด
- [ ] **เปิดตัวอย่างทุกตัวของวันนี้แบบเดียวกัน:** กดลิงก์ แล้วกด **Open in Python** เลขบรรทัดนับจากบรรทัดแรกของแท็บ Python
- [ ] **broker วันนี้:** `broker.bentoedge.com` พอร์ต `8886` เข้ารหัส (TLS) ต้องมีบัญชี ทุกกิจกรรมของวันนี้ใช้ broker นี้
- [ ] **ชื่อผู้ใช้จาก `/me` รหัสผ่านจากบัตร:** เปิด <https://broker.bentoedge.com/me> เข้าสู่ระบบด้วยบัญชี Google ที่ผู้สอนลงทะเบียนไว้ ชื่อผู้ใช้คือ `<ชื่อผู้ใช้>` (พิมพ์เล็ก) รหัสผ่านใช้รหัสบนบัตรที่ผู้สอนแจก (ไม่ได้รับบัตร บัตรหาย หรือลืม กด **ขอรหัสผ่าน MQTT ใหม่** ที่หน้า `/me` รหัสเดิมจะใช้ไม่ได้ทันที และบอร์ดที่ต่ออยู่จะหลุด รหัสใหม่แสดงครั้งเดียว จดเก็บเอง) เข้าไม่ได้หรือต่อไม่ได้ ดู [ค่าที่ต้องใช้ topic และเมื่อต่อไม่ได้](../../tracks/CLASS_BROKER_th.md)
- [ ] **ทดสอบบัญชีก่อนเริ่ม:** ทำหัวข้อ "ใช้โบรกเกอร์ห้องเรียน broker.bentoedge.com" (อยู่ก่อนกิจกรรม 3) ด้วย MQTT Explorer ให้เห็นข้อความของตัวเองก่อนลงมือกิจกรรม 3
- [ ] **เฟิร์มแวร์ Eva Kit:** ต้อง 1.13.4 ขึ้นไป จึงต่อ TLS พอร์ต `8886` ได้ ถ้าเก่ากว่านั้นใช้ทางสำรองพอร์ต `1884` (ไม่เข้ารหัส ใช้เฉพาะรหัสห้องเรียน แก้ `port=1884` และเอา `tls=True` ออก) ตามคำเตือนใน [ค่าที่ต้องใช้](../../tracks/CLASS_BROKER_th.md) ข้อ 5
- [ ] **ทำไมไม่ใช้ broker สาธารณะที่ใครก็ใช้ได้:** ใครก็อ่านข้อความเราได้ ไม่มีบัญชี ห้องเราใช้ broker ที่มีบัญชีและพื้นที่ของแต่ละคนแทน แม้เป็นของห้อง ก็ **ห้ามส่งข้อมูลจริงหรือข้อมูลส่วนตัวของใคร**
- [ ] **ก่อนคาบ:** ติดตั้ง BENTO Scene บนโน้ตบุ๊กจากไฟล์ที่อาจารย์แจก (ใช้ในงานรวม)
- [ ] ชื่ออุปกรณ์ของฉัน: `eva-<เลขโต๊ะ>` เช่น `eva-07` ห้ามใช้ชื่อจริงหรือรหัสประจำตัว
- [ ] ตัวรับและส่งข้อความบนโน้ตบุ๊ก: MQTT Explorer (พอร์ต `8886` เปิด Encryption และตรวจใบรับรอง ถ้าต่อไม่ได้ใช้ `mosquitto`) หรือ `mosquitto_sub` กับ `mosquitto_pub` ใน Terminal ตั้งค่าเก็บในโฟลเดอร์แยกตาม [ค่าที่ต้องใช้](../../tracks/CLASS_BROKER_th.md) ข้อ 5 ไม่พิมพ์รหัสผ่านในบรรทัดคำสั่ง

### กติกาความลับ (ทุกกิจกรรมวันนี้)

- **รหัส Wi-Fi** ใส่ได้ที่การ์ด Wi-Fi Setting บนบอร์ด หรือพิมพ์ในสำเนาโปรแกรมใน IDE ก่อนกด Program to Device ห้ามอยู่ในไฟล์ที่ commit, คลิป, ภาพหน้าจอ และแชตกลุ่ม
- **รหัสผ่านของ broker (บนบัตร)** ใส่ได้ในสำเนาโปรแกรมบน IDE ก่อนกด Program to Device เท่านั้น ห้ามอยู่ในไฟล์ที่ commit, คลิป, ภาพหน้าจอ และแชตกลุ่ม ก่อนอัดคลิปหรือแชร์โค้ดต้องแก้กลับเป็นข้อความตัวยึดเดิมของไฟล์ (ตัวอย่างใน IDE ใช้ `PASSWORD = "รหัสผ่านบนบัตร"`) และก่อนคืนบอร์ด ส่งโปรแกรมที่ไม่มีรหัสผ่านลงบอร์ดทับ
- **รหัสลับของ Scene และรหัสจับคู่** ใส่ได้ที่หน้าต่าง Scene และ TERMINAL ของ IDE (`mqtt.pair`) ห้ามอยู่ที่เดียวกับข้างบน
- แก้ `WIFI_PASS = "<รหัสผ่านของห้องเรียน>"` ในสำเนาบน IDE ได้ แต่ก่อนอัดคลิปหรือแชร์โค้ด ต้องเปลี่ยนกลับเป็นตัวยึดเดิมทุกครั้ง

### ชื่อ topic ของห้องเรา

```
bento/<ชื่อผู้ใช้>/<device>/telemetry   ค่าที่วัดได้ ส่งเป็นจังหวะ
bento/<ชื่อผู้ใช้>/<device>/event       เหตุการณ์ เกิดเมื่อมีเรื่อง
bento/<ชื่อผู้ใช้>/<device>/status      ยังอยู่ไหม
bento/<ชื่อผู้ใช้>/<device>/command     ขาลง: คนอื่นสั่งอุปกรณ์นี้
```

- `<ชื่อผู้ใช้>` คือ `<ชื่อผู้ใช้>` ของฉัน broker ให้ส่งและฟังได้เฉพาะ topic ที่ขึ้นต้น `bento/<ชื่อผู้ใช้>/` ของตัวเอง ส่งนอกพื้นที่นี้ broker ทิ้งเงียบ ๆ ไม่มีข้อความผิดพลาด
- `<device>` คือชื่ออุปกรณ์ของฉัน เช่น `bento/<ชื่อผู้ใช้>/eva-07/telemetry`
- ไฟล์ตัวอย่างใน BENTO IDE ใช้แบบสั้นที่ไม่มีชั้น `<device>` เช่น `bento/<ชื่อผู้ใช้>/telemetry` (`aiot-s10-03-connect-and-publish`), `bento/<ชื่อผู้ใช้>/command` (`aiot-s10-04-subscribe-command`), `bento/<ชื่อผู้ใช้>/echo` (`aiot-s10-06-sent-is-not-delivered`) ส่งและรับให้ตรงกับที่ไฟล์เขียนไว้ ตารางกิจกรรม 2 ให้ฝึกออกแบบแบบเต็มที่มีชั้น `<device>`
- พื้นที่กลางของห้อง: ฟังได้ที่ `class/<รหัสรุ่น>/#` ส่งได้เฉพาะ `class/<รหัสรุ่น>/<ชื่อผู้ใช้>/...` (ใช้ให้โค้ชเห็นบนจอรวม)
- ใน Scene (คาบ 9) รากจะเปลี่ยนเป็น prefix ของหน้างาน เช่น `industry/` ส่วน `<prefix>sys/` เป็นของระบบ ห้ามใช้
- client id ยาวไม่เกิน 23 ไบต์ ใช้ได้เฉพาะตัวอักษร ตัวเลข `_` `-`

## 4. กิจกรรมของวันนี้ (ทำคนเดียวได้ทุกกิจกรรม)

กิจกรรมสูงสุดที่ผ่านคือระดับของวันนี้ (0–5) ติดเกิน 5 นาที ดูหัวข้อ "ติดขัด?" ท้ายใบงานฉบับเว็บ แล้วค่อยเรียกโค้ช

ทุกกิจกรรมมีบรรทัด **ควรเห็น** (สิ่งที่ปรากฏบนจอ) และ **ถ้าไม่มีบอร์ดหรือ Wi-Fi** (ทางที่ทำต่อได้) กิจกรรมที่ใช้บอร์ดทำเมื่อบอร์ดกับ Wi-Fi พร้อมเท่านั้น

### ลองเล่น: heartbeat กับ alert เดินคนละ timer (ใช้กับด่าน 0)

**ทำ:** (เปิด IDE ครั้งแรกมีหน้า EULA ให้กดยอมรับก่อน)

1) IDE: หน้า **Welcome** คลิกการ์ด **PSoC Edge Eval Kit**
2) Chrome: คลิกลิงก์สีน้ำเงินนี้ [`aiot-s12-04-heartbeat-and-alert`](https://ide.bentoedge.com/?example=aiot-s12-04-heartbeat-and-alert)
3) IDE: กด **Open in Python** มุมขวาล่างของหน้าต่างตัวอย่าง

   <img src="../../slides/img/steps/s05/open-heart.webp" alt="BENTO IDE: เลข 1 การ์ด PSoC Edge Eval Kit ในหน้า Welcome · เลข 2 ลิงก์ตัวอย่างบนหน้านี้ · เลข 3 ปุ่ม Open in Python" width="760">

   ในภาพ: เลข 1 การ์ด PSoC Edge Eval Kit ในหน้า Welcome · เลข 2 ลิงก์ตัวอย่างบนหน้านี้ · เลข 3 ปุ่ม Open in Python (ภาพจาก BENTO IDE · เลขในภาพ = เลขขั้น)

4) IDE: กด **Program to Device** แถบบนซ้าย (ไฟล์นี้ไม่ต่อเน็ต) · บอร์ดมีปัญหา: **▶ Run on Emulator**
5) จอ Eva Kit (ภาพ: Emulator): ดูเลข **beat** เดินตามรอบเวลา แม้ค่าไม่เปลี่ยน
6) จอ Eva Kit (ภาพ: Emulator): ดูเลข **alert** ขึ้นเฉพาะตอนค่าข้ามเส้นแดง ข้ามซ้ำเร็วเกินไปจะถูก **กลั้นไว้**
7) จอ Eva Kit (ภาพ: Emulator): แตะปุ่มเขียวมุมขวาล่าง เปิดลิ้นชัก Console ดูทุกใบที่ส่งออกจริง

   <img src="../../slides/img/steps/s05/h-run.webp" alt="BENTO IDE และจอจำลอง: เลข 4 ปุ่ม Program to Device · เลข 5 ช่อง beat · เลข 6 ช่อง alert · เลข 7 ปุ่มเปิด Console" width="760">

   ในภาพ: เลข 4 ปุ่ม Program to Device · เลข 5 ช่อง beat · เลข 6 ช่อง alert · เลข 7 ปุ่มเปิด Console (ภาพจาก BENTO IDE และ BENTO Emulator)

- **ควรเห็น:** beat มาเรื่อย ๆ ส่วน alert มาเป็นครั้งคราว ข้ามเส้นซ้ำเร็วเกินไปจะถูกกลั้นไว้

### กิจกรรม 1 ต่อ Wi-Fi ครั้งแรก (อุ่นเครื่อง)
- **เป้า:** บอร์ดได้ IP จาก Wi-Fi ของห้อง และรู้ว่า `wifi.connect()` บล็อกจอได้นาน

**ทำ:**

**ขั้น 1: เปิดไฟล์และใส่ Wi-Fi** (เปิด IDE ครั้งแรกมีหน้า EULA ให้กดยอมรับก่อน)

1) IDE: หน้า **Welcome** คลิกการ์ด **PSoC Edge Eval Kit**
2) Chrome: คลิกลิงก์สีน้ำเงินนี้ [`aiot-s02-01-wifi-first-connect`](https://ide.bentoedge.com/?example=aiot-s02-01-wifi-first-connect)
3) IDE: กด **Open in Python** มุมขวาล่างของหน้าต่างตัวอย่าง

   <img src="../../slides/img/steps/s05/open-wifi.webp" alt="BENTO IDE: เลข 1 การ์ด PSoC Edge Eval Kit ในหน้า Welcome · เลข 2 ลิงก์ตัวอย่างบนหน้านี้ · เลข 3 ปุ่ม Open in Python" width="760">

   ในภาพ: เลข 1 การ์ด PSoC Edge Eval Kit ในหน้า Welcome · เลข 2 ลิงก์ตัวอย่างบนหน้านี้ · เลข 3 ปุ่ม Open in Python (ภาพจาก BENTO IDE · เลขในภาพ = เลขขั้น)

4) บอร์ด: อ่านเลขเฟิร์มแวร์มุมซ้ายบน ต้อง **v1.13.4** ขึ้นไป (ต่ำกว่านั้นแจ้งโค้ชให้อัปเดตก่อน)
5) บอร์ด: ปัดแถวการ์ดล่างจอ จากขวาไปซ้าย
6) บอร์ด: แตะการ์ด **Wi-Fi Setting**
7) บอร์ด: แตะปุ่ม **Scan** ด้านล่างซ้าย

   <img src="../../slides/img/steps/s05/eva-wifi-4-5.webp" alt="จอ Eva Kit จริง: เลข 4 เลขเฟิร์มแวร์ข้างคำว่า Make Anything. · เลข 5 ลูกศรปัดแถวการ์ด · เลข 7 ปุ่ม Scan" width="760">

   ในภาพ: เลข 4 เลขเฟิร์มแวร์ข้างคำว่า Make Anything. · เลข 5 ลูกศรปัดแถวการ์ด · เลข 7 ปุ่ม Scan (ภาพจากจอ Eva Kit จริง (หน้าแรก v1.13.4 · หน้า Wi-Fi v1.13.3) · การ์ด Wi-Fi Setting อยู่ทางขวา ปัดจึงเห็น)

   <img src="../../slides/img/steps/s05/eva-wifi-6.webp" alt="จอ Eva Kit จริง: เลข 6 การ์ด Wi-Fi Setting ในแถวการ์ด" width="464">

   ในภาพ: เลข 6 การ์ด Wi-Fi Setting ในแถวการ์ด

8) บอร์ด: แตะชื่อวงที่จะใช้ในรายการ
9) บอร์ด: แตะปุ่ม **Connect** ใต้ตารางด้านขวา
10) บอร์ด: พิมพ์รหัสของวงในช่อง **Enter password**
11) บอร์ด: แตะปุ่มเครื่องหมายถูกสีเขียว

    <img src="../../slides/img/steps/s05/eva-wifi-6-9.webp" alt="จอ Eva Kit จริง: เลข 8 ชื่อวงในรายการ · เลข 9 ปุ่ม Connect · เลข 10 ช่องรหัสผ่าน · เลข 11 ปุ่มเครื่องหมายถูก" width="760">

    ในภาพ: เลข 8 ชื่อวงในรายการ · เลข 9 ปุ่ม Connect · เลข 10 ช่องรหัสผ่าน · เลข 11 ปุ่มเครื่องหมายถูก (ภาพจากจอ Eva Kit จริง · ซ้ายก่อนแตะ Connect ขวาหลังแตะ · ชื่อวงและ IP ถูกปิดไว้)

12) IDE: บรรทัด 17 พิมพ์ชื่อวงนั้นใน `WIFI_SSID`
13) IDE: บรรทัด 18 พิมพ์รหัสของวงนั้นใน `WIFI_PASS`

    <img src="../../slides/img/steps/s05/w-lines.webp" alt="ตัวแก้โค้ดของ BENTO IDE: เลข 12 บรรทัด 17 WIFI_SSID · เลข 13 บรรทัด 18 WIFI_PASS" width="760">

    ในภาพ: เลข 12 บรรทัด 17 WIFI_SSID · เลข 13 บรรทัด 18 WIFI_PASS (ภาพจาก BENTO IDE · บรรทัด 17 และ 18)

**ขั้น 2: รัน อ่านผล และเก็บกวาด** (เลขขั้นเริ่ม 1 ใหม่ · ต่อบอร์ดอยู่แล้วข้ามขั้น 2 ถึง 4 · อยู่แท็บ Blocks ปุ่ม **Program to Device** จะขึ้น "No code to program")

1) IDE: กดแท็บ **Python** แถบบน

> **เช็กก่อนต่อบอร์ด:** ที่จอบอร์ด หน้า Home › การ์ด **BENTO Playground** ถ้ายังมีโปรแกรมเก่ารันอยู่ ให้ลบก่อน
> - กดปุ่มถังขยะที่แถวบนของหน้า (ถ้าขึ้น **Tap again** ให้กดซ้ำ)
> - ถ้าโปรแกรมเต็มจอ ให้แตะมุมซ้ายบนของจอ › **Delete** › **Tap again**
>
> บอร์ดจะเริ่มใหม่เอง ถ้าข้ามขั้นนี้ TERMINAL จะขึ้น `[MQTT] Connecting to …` เองทั้งที่ยังไม่ได้รันอะไร

2) IDE: กดปุ่ม **Connect** มุมขวาบน

   <img src="../../slides/img/steps/s05/w-conn-1.webp" alt="BENTO IDE: เลข 1 แท็บ Python" width="700">

   ในภาพ: เลข 1 แท็บ Python (ภาพจาก BENTO IDE · มุมบนของหน้า)

   <img src="../../slides/img/steps/s05/w-conn-2.webp" alt="BENTO IDE: เลข 2 ปุ่ม Connect" width="700">

   ในภาพ: เลข 2 ปุ่ม Connect

3) Chrome: คลิกแถว **KitProg3** ในหน้าต่างเลือกพอร์ต
4) Chrome: กดปุ่ม **Connect** ของหน้าต่างนั้น

   <img src="../../slides/img/steps/s05/w-conn-34.webp" alt="หน้าต่างเลือกพอร์ตของ Chrome: เลข 3 แถว KitProg3 · เลข 4 ปุ่ม Connect" width="760">

   ในภาพ: เลข 3 แถว KitProg3 · เลข 4 ปุ่ม Connect (ภาพจาก Chrome · ชื่อเว็บถูกปิดไว้)

5) IDE: กด **Program to Device**
6) IDE: ถ้าขึ้นหน้าต่าง **Replace … on the board?** กด **Replace** (ไม่ขึ้นก็ข้าม · โปรแกรม C บนบอร์ด: ไฟล์โปรเจกต์นั้นถูกลบ)
7) Eva Kit: รอป้าย "กำลังต่อ" สีส้ม แล้วจอนิ่ง (บูตแรกราว 40 วินาที · OPTIGA TIMEOUT ไม่ใช่ error ของคุณ)
8) จอ Eva Kit: จดเวลาที่ใช้ต่อ (ms) และ IP (ต่ออยู่แล้วได้ 0 ms ปกติ)

   <img src="../../slides/img/steps/s05/w-replace.webp" alt="หน้าต่าง Replace ของ BENTO IDE: เลข 6 ปุ่ม Replace" width="760">

   ในภาพ: เลข 6 ปุ่ม Replace (ภาพจาก BENTO IDE และ BENTO Emulator · ชื่อโปรแกรมในหน้าต่าง Replace ของคุณจะต่างกัน)

   <img src="../../slides/img/steps/s05/w-run.webp" alt="BENTO IDE และจอตัวอย่าง: เลข 5 ปุ่ม Program to Device · เลข 7 แถวสถานะ · เลข 8 เวลาที่ใช้ต่อ ms และ IP" width="760">

   ในภาพ: เลข 5 ปุ่ม Program to Device · เลข 7 แถวสถานะ · เลข 8 เวลาที่ใช้ต่อ ms และ IP

9) IDE: บรรทัด 18 แก้รหัสกลับเป็นตัวยึดเดิมของไฟล์ทันที

   <img src="../../slides/img/steps/s05/w-revert.webp" alt="ตัวแก้โค้ดของ BENTO IDE: เลข 9 บรรทัด 18 WIFI_PASS" width="760">

   ในภาพ: เลข 9 บรรทัด 18 WIFI_PASS (ภาพจาก BENTO IDE)

**ดูจอให้ละเอียด** (ภาพชุดนี้ไม่มีเลขขั้น)

<img src="../../slides/img/dots/s05/wifi-title.webp" alt="หัวจอ ต่อ WiFi ครั้งแรกของคาบนี้" width="460">

โหลดถูกไฟล์แล้ว หัวจอขึ้น "ต่อ WiFi ครั้งแรกของคาบนี้"

<img src="../../slides/img/ex/aiot-s02-01-wifi-first-connect.webp" alt="จอตัวอย่างต่อ Wi-Fi" width="640">

<img src="../../slides/img/dots/s05/wifi-status.webp" alt="สถานะต่อสำเร็จ เวลาที่ใช้ และ IP ที่ถูกปิดไว้" width="460">

<img src="../../slides/img/dots/s05/wifi-returned.webp" alt="บรรทัด connect คืนค่า True" width="460">

ภาพบน: เวลาที่ใช้ต่อ (ms) และ IP (ปิดไว้) ภาพล่าง: `connect()` คืน True และ `is_connected()` ตอบ True

- **ควรเห็น:** ป้าย "กำลังต่อ" สีส้มก่อน แล้วจอนิ่ง จากนั้นเวลาที่ใช้ต่อ (ms) กับ IP ขึ้นตัวใหญ่ (หัวไฟล์เขียนไว้เช่นนี้)
- **ผ่านเมื่อ:** จอบอร์ดแสดง IP ของวงห้องที่ไม่ใช่ `0.0.0.0` และเวลาที่ใช้ต่อ และโค้ดบน IDE ไม่มีรหัสจริงค้าง
- **ถ้าไม่มีบอร์ดหรือ Wi-Fi:** ทำขั้น 1 ถึง 3 ของขั้น 1 ได้ที่ IDE ดูภาพจอในสไลด์ แล้วทำหัวข้อ "ถ้าบอร์ดหรือ Wi-Fi ไม่พร้อม"
- **ติดขัด:** ระหว่างต่อ จอนิ่งได้นานถึงราว 85 วินาที ยังไม่ได้ค้าง รอก่อน

### กิจกรรม 2 ตั้งชื่อ topic และรูปข้อความ (payload) ก่อนส่ง
- **เป้า:** ออกแบบที่อยู่และรูปแบบของข้อความก่อนเขียนโค้ดส่ง

**ทำ:**

**ขั้น 1: ตั้งชื่อ topic ก่อนส่ง**

1) IDE: หน้า **Welcome** คลิกการ์ด **PSoC Edge Eval Kit**
2) Chrome: คลิกลิงก์สีน้ำเงินนี้ [`aiot-s10-01-topic-design`](https://ide.bentoedge.com/?example=aiot-s10-01-topic-design)
3) IDE: กด **Open in Python** มุมขวาล่างของหน้าต่างตัวอย่าง

   <img src="../../slides/img/steps/s05/open-topic.webp" alt="BENTO IDE: เลข 1 การ์ด PSoC Edge Eval Kit ในหน้า Welcome · เลข 2 ลิงก์ตัวอย่างบนหน้านี้ · เลข 3 ปุ่ม Open in Python" width="760">

   ในภาพ: เลข 1 การ์ด PSoC Edge Eval Kit ในหน้า Welcome · เลข 2 ลิงก์ตัวอย่างบนหน้านี้ · เลข 3 ปุ่ม Open in Python (ภาพจาก BENTO IDE · เลขในภาพ = เลขขั้น)

4) IDE: บรรทัด 16 พิมพ์ชื่อผู้ใช้ของฉันใน `USERNAME` (`ROOT = "bento"` ตั้งให้แล้ว)
5) IDE: กด **Program to Device** · บอร์ดมีปัญหา: **▶ Run on Emulator**

   <img src="../../slides/img/steps/s05/t-edit.webp" alt="BENTO IDE: เลข 4 บรรทัด 16 USERNAME · เลข 5 ปุ่ม Program to Device" width="760">

   ในภาพ: เลข 4 บรรทัด 16 USERNAME · เลข 5 ปุ่ม Program to Device (ภาพจาก BENTO IDE)

6) จอ Eva Kit (ภาพ: Emulator): ดูการ์ดเขียว topic ที่ publish ได้
7) จอ Eva Kit (ภาพ: Emulator): ดูการ์ดส้ม แล้วเขียน topic 4 ตัวของหน้างาน และ wildcard 2 ตัวลงใบงาน

   <img src="../../slides/img/steps/s05/t-screen.webp" alt="จอต้นไม้ของ topic: เลข 6 การ์ดเขียว publish ได้ · เลข 7 การ์ดส้ม wildcard" width="760">

   ในภาพ: เลข 6 การ์ดเขียว publish ได้ · เลข 7 การ์ดส้ม wildcard (ภาพจาก BENTO Emulator)

ถ้ามีหลายบอร์ด ต่อชื่ออุปกรณ์ `eva-<เลขโต๊ะ>` ท้ายชื่อผู้ใช้ได้ wildcard สองแบบ: `+` หนึ่งชั้น, `#` ทุกชั้นที่เหลือ

<img src="../../slides/img/ex/aiot-s10-01-topic-design.webp" alt="จอต้นไม้ของ topic" width="640">

<img src="../../slides/img/dots/s05/topic-publish-own.webp" alt="topic ที่ publish ได้ สีเขียว" width="420">

<img src="../../slides/img/dots/s05/topic-subscribe-only.webp" alt="wildcard สีส้ม ใช้ตอน subscribe" width="420">

เขียว: publish ได้จริง ส้ม: wildcard ใช้ตอน subscribe เท่านั้น (แถบดำคือชื่อผู้ใช้)

**ขั้น 2: ตั้งรูปข้อความ (payload)** (เลขขั้นเริ่ม 1 ใหม่)

1) IDE: หน้า **Welcome** คลิกการ์ด **PSoC Edge Eval Kit**
2) Chrome: คลิกลิงก์สีน้ำเงินนี้ [`aiot-s10-02-payload-shape`](https://ide.bentoedge.com/?example=aiot-s10-02-payload-shape)
3) IDE: กด **Open in Python** มุมขวาล่างของหน้าต่างตัวอย่าง

   <img src="../../slides/img/steps/s05/open-payload.webp" alt="BENTO IDE: เลข 1 การ์ด PSoC Edge Eval Kit ในหน้า Welcome · เลข 2 ลิงก์ตัวอย่างบนหน้านี้ · เลข 3 ปุ่ม Open in Python" width="760">

   ในภาพ: เลข 1 การ์ด PSoC Edge Eval Kit ในหน้า Welcome · เลข 2 ลิงก์ตัวอย่างบนหน้านี้ · เลข 3 ปุ่ม Open in Python (ภาพจาก BENTO IDE · เลขในภาพ = เลขขั้น)

4) IDE: บรรทัด 22 พิมพ์ชื่อผู้ใช้ใน `USERNAME` (อังกฤษสั้น ๆ)
5) IDE: กด **Program to Device** · บอร์ดมีปัญหา: **▶ Run on Emulator**
6) จอ Eva Kit (ภาพ: Emulator): จดขนาดไบต์ของแท่งทั้งสาม

   <img src="../../slides/img/steps/s05/p-edit.webp" alt="BENTO IDE และจอ payload: เลข 4 บรรทัด 22 USERNAME · เลข 5 ปุ่ม Program to Device · เลข 6 แท่งขนาดไบต์สามแบบ" width="760">

   ในภาพ: เลข 4 บรรทัด 22 USERNAME · เลข 5 ปุ่ม Program to Device · เลข 6 แท่งขนาดไบต์สามแบบ (ภาพจาก BENTO IDE และ BENTO Emulator · จอในภาพถ่ายตอน `USERNAME` = `myta`: ใบพอดี 54 ไบต์ ใบหลวม 70 ไบต์ ของเราต่างได้ตามความยาวชื่อ)

7) IDE: บรรทัด 49 พิมพ์ต่อท้าย `"temp_c": 25.5,` (ห้ามลบ `count` บรรทัดล่าง ๆ ยังอ่าน)
8) IDE: บรรทัด 51 แก้ `"s"` เป็น `"C"`
9) IDE: กด **Program to Device** อีกครั้ง
10) จอ Eva Kit (ภาพ: Emulator): จดขนาดใหม่ลงตาราง 4 แถวของใบงาน

    <img src="../../slides/img/steps/s05/p-edit2.webp" alt="BENTO IDE และจอ payload: เลข 7 บรรทัด 49 · เลข 8 บรรทัด 51 · เลข 9 ปุ่ม Program to Device · เลข 10 ขนาดใบพอดี" width="760">

    ในภาพ: เลข 7 บรรทัด 49 · เลข 8 บรรทัด 51 · เลข 9 ปุ่ม Program to Device · เลข 10 ขนาดใบพอดี (ภาพจาก BENTO IDE และ BENTO Emulator · โค้ดหลังแก้แล้ว)

    หลังเติมอุณหภูมิ ใบพอดีหนัก 70 ไบต์ เท่าใบหลวม แต่บอกได้ 5 อย่าง (ชื่อ ตัวนับ อุณหภูมิ เวลา หน่วย) ใบหลวมบอกแค่ 2 อย่าง

<img src="../../slides/img/ex/aiot-s10-02-payload-shape.webp" alt="จอเทียบขนาดไบต์ของ payload สามแบบ" width="640">

| topic ของฉัน | ชนิด | payload ตัวอย่าง | ขนาด (ไบต์ จากจอบอร์ด) |
|---|---|---|---|
| `bento/<ชื่อผู้ใช้>/eva-__/telemetry` | ค่าที่วัด | | |
| `bento/<ชื่อผู้ใช้>/eva-__/event` | เหตุการณ์ | | |
| `bento/<ชื่อผู้ใช้>/eva-__/status` | ยังอยู่ไหม | | |
| `bento/<ชื่อผู้ใช้>/eva-__/command` | คำสั่งขาลง | | |

- **ควรเห็น:** การ์ดเขียว 4 แถว `bento / ชื่อผู้ใช้ / telemetry · event · status · command` และการ์ดส้ม 2 แถว wildcard (`bento/+/telemetry` กับ `bento/<ชื่อผู้ใช้>/#`) จาก `aiot-s10-01-topic-design` และแท่งสามแท่ง หลวมเกินไป แน่นเกินไป และพอดี พร้อมขนาดไบต์ จาก `aiot-s10-02-payload-shape`
- **ผ่านเมื่อ:** ตารางครบ 4 แถว พร้อมขนาดไบต์ที่อ่านจากจอ
- **บอร์ดมีปัญหา:** กด **Run on Emulator** แทน **Program to Device** ทั้งสองไฟล์ไม่ต่อเน็ต อ่านจากจอ Emulator ได้เหมือนกัน
- **ติดขัด:** ใส่ wildcard ตอน publish แล้วไม่มีใครได้รับ wildcard ใช้ได้ตอน subscribe เท่านั้น topic ยาวจนจอตัดท้าย ให้อ่านจากตารางที่เขียนเอง ไม่ต้องย่อรหัสผู้เรียน เพราะ broker รับเฉพาะชื่อเต็ม

### สายโซ่ของวันนี้: Eva Kit ขึ้นโบรกเกอร์กลาง แบบการ์ด "ห้องร่วม" ของ Scene
- **เป้า:** บอกได้ว่าวันนี้ทำช่วงไหนของสายโซ่ I/O → Eva Kit → โบรกเกอร์ → ตัวรับหรือ Scene และโบรกเกอร์ห้องเรียนเป็นแบบเดียวกับการ์ดไหนในตัวช่วยตั้งค่าของ Scene
- **ดู:** ใน Scene กด **ตั้งค่า** › **การเชื่อมต่อ** › **เครือข่าย** › **เปิดตัวช่วยตั้งค่า** หน้าต่าง **ตัวช่วยตั้งค่า** ถาม **จะใช้แบบไหน?** มีการ์ดสามใบ **Emulator บนเครื่องเดียวกัน**, **บอร์ดจริงใน Wi-Fi เดียวกัน** และ **ห้องร่วม** คาบ 1 เราใช้ใบแรก วันนี้บอร์ดกับตัวรับพบกันที่ `broker.bentoedge.com` ซึ่งเป็นแบบเดียวกับ **ห้องร่วม** คือหลายเครื่องพบกันที่โบรกเกอร์กลางบนอินเทอร์เน็ต ใช้เมื่อ Wi-Fi ไม่ให้เครื่องเห็นกัน พอร์ตของห้องเราคือ `8886` (การ์ดเขียนค่าปกติไว้ 8883) คาบ 9 จะกดการ์ดทั้งสามใบเอง

  <img src="../../slides/img/steps/s09/s09-modes-3-room.webp" alt="ตัวช่วยตั้งค่าของ BENTO Scene การ์ดห้องร่วมถูกเลือก" width="640">

- **ระดับจอที่ใช้ทั้งคอร์ส:** Scene ภาพรวมหน้างาน (L1), จอของ Eva Kit (L2), หน้าเซนเซอร์ตัวเดียว (L3), TERMINAL หรือหน้าวินิจฉัย (L4)

### ใช้โบรกเกอร์ห้องเรียน broker.bentoedge.com
- **เป้า:** ส่งและรับข้อความบน broker ที่มีรหัสผ่านและพื้นที่ของตัวเอง (ต่างจาก broker สาธารณะที่ใครก็อ่านได้) ทำหัวข้อนี้ก่อนกิจกรรม 3 เพื่อรู้ว่าบัญชีของเราใช้ได้ คาบอื่นชี้กลับมาที่หัวข้อนี้

**ทำ:** เตรียมชื่อผู้ใช้ (จาก `/me`) กับรหัสผ่านบนบัตรก่อน (ดูหมวด "เตรียมสนาม") ต้องเพิ่ม topic ใน **ADVANCED** ก่อนกด **CONNECT** เพราะหน้าหลักของ MQTT Explorer ไม่มีช่อง subscribe

1) MQTT Explorer: กด **+** ข้าง **Connections**
2) MQTT Explorer: ช่อง **Host** พิมพ์ `broker.bentoedge.com`
3) MQTT Explorer: เปิดสวิตช์ **Encryption (tls)**
4) MQTT Explorer: ดู **Validate certificate** ว่าเปิดอยู่
5) MQTT Explorer: ช่อง **Port** พิมพ์ `8886`
6) MQTT Explorer: ช่อง **Username** พิมพ์ชื่อผู้ใช้ของฉัน
7) MQTT Explorer: ช่อง **Password** พิมพ์รหัสผ่านของฉัน
8) MQTT Explorer: กด **ADVANCED**

   <img src="../../slides/img/steps/s05/me-conn-1-8.webp" alt="MQTT Explorer หน้าต่าง MQTT Connection: เลข 1 ปุ่ม + · เลข 2 ช่อง Host · เลข 3 สวิตช์ Encryption (tls) · เลข 4 สวิตช์ Validate certificate · เลข 5 ช่อง Port · เลข 6 ช่อง Username · เลข 7 ช่อง Password · เลข 8 ปุ่ม ADVANCED" width="760">

   ในภาพ: เลข 1 ปุ่ม + · เลข 2 ช่อง Host · เลข 3 สวิตช์ Encryption (tls) · เลข 4 สวิตช์ Validate certificate · เลข 5 ช่อง Port · เลข 6 ช่อง Username · เลข 7 ช่อง Password · เลข 8 ปุ่ม ADVANCED (ภาพจาก MQTT Explorer บน Linux · ที่อยู่ ชื่อผู้ใช้ และรหัสผ่านถูกปิดไว้)

9) MQTT Explorer: ช่อง **Topic** พิมพ์ `bento/<ชื่อผู้ใช้>/#`
10) MQTT Explorer: กด **ADD**
11) MQTT Explorer: ช่อง **Topic** พิมพ์ `class/<รหัสรุ่น>/#`
12) MQTT Explorer: กด **ADD**
13) MQTT Explorer: กด **BACK**
14) MQTT Explorer: กด **CONNECT** แล้วเปิดค้างไว้ (ใช้ต่อในกิจกรรม 3 และ 4)

    <img src="../../slides/img/steps/s05/me-sub-9-14.webp" alt="MQTT Explorer: เลข 9 ช่อง Topic ที่ใส่ bento · เลข 10 ปุ่ม ADD · เลข 11 ช่อง Topic ที่ใส่ class · เลข 12 ปุ่ม ADD อีกครั้ง · เลข 13 ปุ่ม BACK · เลข 14 ปุ่ม CONNECT" width="760">

    ในภาพ: เลข 9 ช่อง Topic ที่ใส่ bento · เลข 10 ปุ่ม ADD · เลข 11 ช่อง Topic ที่ใส่ class · เลข 12 ปุ่ม ADD อีกครั้ง · เลข 13 ปุ่ม BACK · เลข 14 ปุ่ม CONNECT (ภาพจาก MQTT Explorer บน Linux · ที่อยู่ ชื่อผู้ใช้ และรหัสผ่านถูกปิดไว้ · c00 คือรหัสรุ่นตัวอย่าง)

15) MQTT Explorer: ส่วน **Publish** ช่อง **Topic** พิมพ์ `bento/<ชื่อผู้ใช้>/test`
16) MQTT Explorer: กล่องข้อความพิมพ์ `hello`
17) MQTT Explorer: กด **PUBLISH**
18) MQTT Explorer: **Topic** แก้เป็น `class/<รหัสรุ่น>/<ชื่อผู้ใช้>/x`
19) MQTT Explorer: กด **PUBLISH**
20) MQTT Explorer: **Topic** แก้เป็น `class/<รหัสรุ่น>/x` (ไม่มีชื่อผู้ใช้ของเรา)
21) MQTT Explorer: กด **PUBLISH**

    <img src="../../slides/img/steps/s05/me-pub-15-21.webp" alt="MQTT Explorer ส่วน Publish: เลข 15 ช่อง Topic · เลข 16 กล่องข้อความ · เลข 17 ปุ่ม PUBLISH · เลข 18 ช่อง Topic · เลข 19 ปุ่ม PUBLISH · เลข 20 ช่อง Topic · เลข 21 ปุ่ม PUBLISH" width="760">

    ในภาพ: เลข 15 ช่อง Topic · เลข 16 กล่องข้อความ · เลข 17 ปุ่ม PUBLISH · เลข 18 ช่อง Topic · เลข 19 ปุ่ม PUBLISH · เลข 20 ช่อง Topic · เลข 21 ปุ่ม PUBLISH (ภาพจาก MQTT Explorer บน Linux · ที่อยู่ ชื่อผู้ใช้ และรหัสผ่านถูกปิดไว้ · c00 คือรหัสรุ่นตัวอย่าง · ✕ สีแดงหน้า hello แค่บอกว่าไม่ใช่ JSON (ช่องตั้ง json ไว้แต่แรก) กด PUBLISH ส่งได้)

22) MQTT Explorer: ต้นไม้ด้านซ้าย กด ▶ หน้า `bento` (แถวไหนเป็น ▼ อยู่แล้ว ข้ามได้ จนถึงขั้น 26)
23) MQTT Explorer: กด ▶ หน้าชื่อผู้ใช้ของเรา ใต้ `bento`
24) MQTT Explorer: กด ▶ หน้า `class`
25) MQTT Explorer: กด ▶ หน้ารหัสรุ่น
26) MQTT Explorer: กด ▶ หน้าชื่อผู้ใช้ของเรา ใต้รหัสรุ่น
27) MQTT Explorer: ดูต้นไม้ด้านซ้าย มี `test` และ `x` ของเรา แต่ไม่มี `class/<รหัสรุ่น>/x`

    <img src="../../slides/img/steps/s05/me-tree-22.webp" alt="MQTT Explorer ต้นไม้ด้านซ้าย: เลข 22 แถว bento · เลข 23 แถวชื่อผู้ใช้ใต้ bento · เลข 24 แถว class · เลข 25 แถวรหัสรุ่น · เลข 26 แถวชื่อผู้ใช้ใต้รหัสรุ่น · เลข 27 แถว x" width="620">

    ในภาพ: เลข 22 แถว bento · เลข 23–26 แถวที่กดตามลำดับ · เลข 27 แถว x (ภาพจาก MQTT Explorer บน Linux · ที่อยู่ ชื่อผู้ใช้ และรหัสผ่านถูกปิดไว้ · ภาพขั้น 23–26 ถ่ายหลังกดครบ ลูกศรจึงเป็น ▼ · ข้อความของ x ในภาพคือ hello class ของเราเป็น hello)

กิจกรรม 3 และ 4 ใช้ broker และบัญชีเดียวกันนี้ ทางหลักบนโบรกเกอร์ห้องเรียนคือ TLS พอร์ต `8886` (ใบรับรองสาธารณะ ไม่ต้องติดตั้งไฟล์) Eva Kit ต้องเฟิร์มแวร์ 1.13.4 ขึ้นไป และต่อได้เฉพาะ `broker.bentoedge.com` โฮสต์อื่นยังขึ้น `no CA from pairing` เฟิร์มแวร์เก่ากว่านั้นและ reTerminal ใช้ทางสำรองพอร์ต `1884` (ไม่เข้ารหัส ใช้เฉพาะรหัสห้องเรียน) รูปแบบเต็มอยู่ในลิงก์ "ค่าที่ต้องใช้" ด้านล่าง

<img src="../../slides/img/dots/s05/ladder-mqtt.webp" alt="บันไดสามขั้น ต่อ broker ห้องแล้ว" width="480">

เมื่อบอร์ดต่อสำเร็จ (กิจกรรม 3) จอบอร์ดจะขึ้น "ต่อแล้ว broker.bentoedge.com"

- **ผ่านเมื่อ:** เห็นข้อความของตัวเองใน `bento/<ชื่อผู้ใช้>/test` และ `class/<รหัสรุ่น>/<ชื่อผู้ใช้>/x` แต่ไม่เห็น `class/<รหัสรุ่น>/x` และอธิบายได้ว่าเพราะอะไร
- **อ่านต่อ:** [ค่าที่ต้องใช้ topic และเมื่อต่อไม่ได้](../../tracks/CLASS_BROKER_th.md)

### กิจกรรม 3 ส่งค่าขึ้น broker.bentoedge.com (publish)
- **เป้า:** ค่าจากบอร์ดตัวเองไปขึ้นที่ตัวรับของเรา ผ่านพอร์ตเข้ารหัส ด้วย topic ที่ออกแบบไว้ แล้วส่งสำเนาให้โค้ชเห็นบนจอรวม

**ทำ:** ใช้ MQTT Explorer จากหัวข้อ "ใช้โบรกเกอร์ห้องเรียน" ที่ต่อค้างไว้ (ยังไม่ต่อ: ทำขั้น 1 ถึง 14 ของหัวข้อนั้น) **ก่อน** ส่งลงบอร์ด ใช้ Terminal แทนได้ ตั้งไฟล์ค่าต่อตาม [ค่าที่ต้องใช้](../../tracks/CLASS_BROKER_th.md) ข้อ 5 ก่อน (รหัสผ่านอยู่ในไฟล์นั้น ไม่อยู่ในบรรทัดคำสั่ง)

```
XDG_CONFIG_HOME=~/.config/bento-class mosquitto_sub -t "bento/<ชื่อผู้ใช้>/#" -v
```

1) IDE: หน้า **Welcome** คลิกการ์ด **PSoC Edge Eval Kit**
2) Chrome: คลิกลิงก์สีน้ำเงินนี้ [`aiot-s10-03-connect-and-publish`](https://ide.bentoedge.com/?example=aiot-s10-03-connect-and-publish)
3) IDE: กด **Open in Python** มุมขวาล่างของหน้าต่างตัวอย่าง

   <img src="../../slides/img/steps/s05/open-pub.webp" alt="BENTO IDE: เลข 1 การ์ด PSoC Edge Eval Kit ในหน้า Welcome · เลข 2 ลิงก์ตัวอย่างบนหน้านี้ · เลข 3 ปุ่ม Open in Python" width="760">

   ในภาพ: เลข 1 การ์ด PSoC Edge Eval Kit ในหน้า Welcome · เลข 2 ลิงก์ตัวอย่างบนหน้านี้ · เลข 3 ปุ่ม Open in Python (ภาพจาก BENTO IDE · เลขในภาพ = เลขขั้น)

4) IDE: บรรทัด 18 ใส่ชื่อผู้ใช้ใน `USERNAME`
5) IDE: บรรทัด 19 ใส่รหัสผ่านใน `PASSWORD`
6) IDE: บรรทัด 22 ใส่ชื่อ Wi-Fi ใน `WIFI_SSID`
7) IDE: บรรทัด 23 ใส่รหัส Wi-Fi ใน `WIFI_PASS`

   <img src="../../slides/img/steps/s05/pub-lines.webp" alt="ตัวแก้โค้ดของ BENTO IDE: เลข 4 บรรทัด 18 USERNAME · เลข 5 บรรทัด 19 PASSWORD · เลข 6 บรรทัด 22 WIFI_SSID · เลข 7 บรรทัด 23 WIFI_PASS" width="760">

   ในภาพ: เลข 4 บรรทัด 18 USERNAME · เลข 5 บรรทัด 19 PASSWORD · เลข 6 บรรทัด 22 WIFI_SSID · เลข 7 บรรทัด 23 WIFI_PASS (ภาพจาก BENTO IDE · กรอบส้มคือค่าที่ต้องแก้)

8) IDE: กด **Program to Device**
9) จอ Eva Kit (ภาพ: Emulator): ดูตัวนับ **ส่งไปแล้วกี่ใบ** เดินถึง 10

   <img src="../../slides/img/steps/s05/pub-run.webp" alt="BENTO IDE และจอบันไดสามขั้น: เลข 8 ปุ่ม Program to Device · เลข 9 ตัวนับ ส่งไปแล้วกี่ใบ" width="760">

   ในภาพ: เลข 8 ปุ่ม Program to Device · เลข 9 ตัวนับ ส่งไปแล้วกี่ใบ (ภาพจาก BENTO IDE และ BENTO Emulator)

10) MQTT Explorer: ต้นไม้ซ้าย คลิกแถว `telemetry`
11) MQTT Explorer: ใต้ **Value** ดูแถบ **History** นับให้ครบ 10 ใบ

    <img src="../../slides/img/steps/s05/me-count-10.webp" alt="MQTT Explorer: เลข 10 แถว telemetry ในต้นไม้ · เลข 11 แถบ History ใต้ Value" width="760">

    ในภาพ: เลข 10 แถว telemetry ในต้นไม้ · เลข 11 แถบ History ใต้ Value (ภาพจาก MQTT Explorer ของอีกการทดลอง: ต้นไม้ของคุณคือ bento › ชื่อผู้ใช้ › telemetry และแถวที่เลือกคือแถวของคุณ)

12) IDE: บรรทัด 26 แก้เป็น `TOPIC = "class/<รหัสรุ่น>/" + USERNAME + "/telemetry"` เพื่อส่งสำเนาให้โค้ช (`<รหัสรุ่น>` ดูที่ /me)
13) IDE: กด **Program to Device** อีกรอบเมื่อโค้ชบอก
14) IDE: บรรทัด 19 แก้รหัสผ่านกลับเป็นตัวยึดเดิมของไฟล์ทันที
15) IDE: บรรทัด 23 แก้รหัส Wi-Fi กลับเป็นตัวยึดเดิมของไฟล์

    <img src="../../slides/img/steps/s05/pub-copy.webp" alt="BENTO IDE: เลข 12 บรรทัด 26 TOPIC · เลข 13 ปุ่ม Program to Device · เลข 14 บรรทัด 19 PASSWORD · เลข 15 บรรทัด 23 WIFI_PASS" width="760">

    ในภาพ: เลข 12 บรรทัด 26 TOPIC · เลข 13 ปุ่ม Program to Device · เลข 14 บรรทัด 19 PASSWORD · เลข 15 บรรทัด 23 WIFI_PASS (ภาพจาก BENTO IDE · กรอบส้มคือค่าที่ต้องแก้)

ลืมรหัสผ่าน: กด **ขอรหัสผ่าน MQTT ใหม่** ที่หน้า `/me` รหัสเดิมใช้ไม่ได้ทันที ส่วน broker บรรทัด 24 พอร์ต 8886 บรรทัด 25 และ client id ตั้งให้แล้ว `<รหัสรุ่น>` ผิดหรือไม่ใส่ ข้อความจะถูกทิ้งเงียบ ๆ ไม่มีข้อความผิดพลาด

ไฟล์ต่อด้วยพอร์ต `8886` และ `tls=True` (บรรทัด 100) อยู่แล้ว **TLS** คือการใส่กุญแจให้ข้อมูลระหว่างบอร์ดกับ broker ใครดักสายก็อ่านไม่ออก ไม่ต้องแก้อะไรเพิ่ม

<img src="../../slides/img/ex/aiot-s10-03-connect-and-publish.webp" alt="จอ connect and publish" width="640">

<img src="../../slides/img/steps/s05/code-ladder.webp" alt="จอบันไดสามขั้น มีตัวอักษร A B C" width="640">

ตัวอักษรในภาพนี้อธิบายโค้ด: A `st_wifi.text(...)` แถว WiFi ขึ้นเมื่อต่อ Wi-Fi จบ B `st_broker.text(...)` ขึ้นหลัง connect สำเร็จ C `seg.text(str(done))` เลขส่งไปแล้ว นับ True ของ publish ยังไม่ใช่ใบที่ถึง

<img src="../../slides/img/dots/s05/sent-counter.webp" alt="ตัวนับส่งไปแล้วกี่ใบ" width="460">

เลขนี้นับฝั่งบอร์ด ถ้าเลขเดินแต่ตัวรับเงียบ ให้ดู topic

- **ควรเห็น:** ป้าย `1) WiFi` `2) broker` `3) publish` เขียวตามลำดับ และตัวรับขึ้น JSON ที่มี `id` `count` `uptime_s` ใบละ 2 วินาที (ตามโค้ดบรรทัด 123–152)
- **ผ่านเมื่อ:** ตัวรับของเราเห็นครบ 10 ข้อความใน topic ของตัวเอง ค่า `count` เรียง 1 ถึง 10 ไม่ข้าม และ `id` ตรงกับชื่อผู้ใช้ของเรา จากนั้นโค้ชเห็นข้อความของเราบนจอรวมใต้ `class/<รหัสรุ่น>/<ชื่อผู้ใช้>/`
- **ถ้าไม่มีบอร์ด Wi-Fi หรือบัญชี broker:** โค้ชสาธิตกิจกรรมนี้บนโปรเจกเตอร์ (ช่วง 0:20) แล้วทำหัวข้อ "ถ้าบอร์ดหรือ Wi-Fi ไม่พร้อม"
- **ติดขัด:** ป้าย broker เป็นสีแดงและจอขึ้น "ปฏิเสธ" กับ "ตรวจชื่อผู้ใช้ที่หน้า /me และรหัสผ่านบนบัตร" แปลว่าชื่อผู้ใช้หรือรหัสผ่านผิด (หรือยังเป็นตัวยึดเดิม) หรือ Wi-Fi ของห้องปิดพอร์ต `8886` ถามโค้ช อย่ากดต่อซ้ำถี่ ๆ ต่อได้แต่ตัวรับเงียบ แปลว่า topic อยู่นอกพื้นที่ broker ทิ้งเงียบ ๆ ให้เทียบ topic ทีละชั้นกับชื่อผู้ใช้ของเรา

### ลองเล่น LVGL ขั้น 4: จอไม่ค้างระหว่างส่งเน็ต
- **เป้า:** เห็นกับตาว่าลูปที่หลับยาวทำให้บอร์ดไม่รู้ว่ามีคนกดปุ่มหรือมีข้อความเข้า และรู้ว่าใครเป็นคนวาดจอ
- **ทายก่อนรัน:** ถ้าโปรแกรมหลับรอ 5 วินาทีระหว่างส่งแต่ละใบ กดปุ่มระหว่างนั้น บอร์ดจะรู้ไหม

**ทำ:**

1) IDE: หน้า **Welcome** คลิกการ์ด **PSoC Edge Eval Kit**
2) Chrome: คลิกลิงก์สีน้ำเงินนี้ [`aiot-s10-05-send-every-5s-still-listen`](https://ide.bentoedge.com/?example=aiot-s10-05-send-every-5s-still-listen)
3) IDE: กด **Open in Python** มุมขวาล่างของหน้าต่างตัวอย่าง

   <img src="../../slides/img/steps/s05/open-listen.webp" alt="BENTO IDE: เลข 1 การ์ด PSoC Edge Eval Kit ในหน้า Welcome · เลข 2 ลิงก์ตัวอย่างบนหน้านี้ · เลข 3 ปุ่ม Open in Python" width="760">

   ในภาพ: เลข 1 การ์ด PSoC Edge Eval Kit ในหน้า Welcome · เลข 2 ลิงก์ตัวอย่างบนหน้านี้ · เลข 3 ปุ่ม Open in Python (ภาพจาก BENTO IDE · เลขในภาพ = เลขขั้น)

4) IDE: กด **Program to Device** (ไม่ต่อเน็ต) · บอร์ดมีปัญหา: **▶ Run on Emulator**
5) จอ Eva Kit (ภาพ: Emulator): ดูเลข **รอบลูป** วิ่งทุก 100 ms
6) จอ Eva Kit (ภาพ: Emulator): ดูเลข **ส่งแล้ว** ขยับทุก 5 วินาที

   <img src="../../slides/img/steps/s05/l-run.webp" alt="BENTO IDE และจอจำลอง: เลข 4 ปุ่ม Program to Device · เลข 5 เลขรอบลูป · เลข 6 เลขส่งแล้ว" width="760">

   ในภาพ: เลข 4 ปุ่ม Program to Device · เลข 5 เลขรอบลูป · เลข 6 เลขส่งแล้ว (ภาพจาก BENTO IDE และ BENTO Emulator)

7) Emulator: กด **HW** แถบบน (ใช้บอร์ดจริงข้ามขั้นนี้)
8) บอร์ด: กดปุ่ม **SW2** ระหว่างแท่งยังไม่เต็ม (Emulator: **USER BTN 1**)
9) จอ Eva Kit (ภาพ: Emulator): ดูบรรทัด **รับได้** ขึ้นทันที

   <img src="../../slides/img/steps/s05/l-hw.webp" alt="BENTO Emulator ที่เปิดแผง HW: เลข 7 ปุ่ม HW · เลข 8 ปุ่ม USER BTN 1 · เลข 9 บรรทัด รับได้" width="760">

   ในภาพ: เลข 7 ปุ่ม HW · เลข 8 ปุ่ม USER BTN 1 · เลข 9 บรรทัด รับได้ (ภาพจาก BENTO Emulator · บน Eva Kit จริง ปุ่มนี้พิมพ์ว่า SW2)

10) IDE: บรรทัด 38 แก้ `LOOP_MS = 100` เป็น `2000`
11) IDE: กด **Program to Device** ใหม่
12) Eva Kit: กดปุ่ม **SW2** สั้น ๆ หลายครั้ง แล้วอ่านบรรทัด **รับได้**

    <img src="../../slides/img/steps/s05/l-edit.webp" alt="BENTO IDE และจอจำลอง: เลข 10 บรรทัด 38 LOOP_MS · เลข 11 ปุ่ม Program to Device · เลข 12 บรรทัด รับได้" width="760">

    ในภาพ: เลข 10 บรรทัด 38 LOOP_MS · เลข 11 ปุ่ม Program to Device · เลข 12 บรรทัด รับได้ (ภาพจาก BENTO IDE และ BENTO Emulator · กรอบส้มคือเลขที่ต้องแก้)

<img src="../../slides/img/steps/s05/listen-now.webp" alt="แถบเวลาตั้งแต่ใบล่าสุด และบรรทัดกดปุ่มระหว่างรอ รับได้ 0 ครั้ง" width="640">

ดูบรรทัด รับได้: _ ครั้ง

- **ควรเห็น:** กด SW2 แล้วเลขรับได้ขึ้นทันที หลังแก้เป็น 2000 กดสั้น ๆ หลายครั้งไม่ติด เพราะลูปหลับอยู่
- **ทำไม:** LVGL ไม่ปลอดภัยเมื่อหลายงานเรียกพร้อมกัน บอร์ดจึงให้ GFX task บน CM55 แตะ LVGL คนเดียว Python บน CM33 แค่ฝากคำสั่งวาดผ่านคิว (IPC) ทีม BENTO เคยเจอบอร์ดล้ม (HardFault) เพราะเรียกวาดจากนอก GFX task ลูปของเราจึงต้องสั้น เรียก `ui.poll()` ทุกรอบ และถามว่าถึงเวลาส่งหรือยังด้วย `ticks_diff` แทนการหลับยาว

**ลองบน Eva Kit (ทำเพิ่ม):** แผงบนจอคุยกับ broker บอร์ดมีปัญหา: **Run on Emulator**

1) IDE: หน้า **Welcome** คลิกการ์ด **PSoC Edge Eval Kit**
2) Chrome: คลิกลิงก์สีน้ำเงินนี้ [`aiot-s04-17-panel-to-broker`](https://ide.bentoedge.com/?example=aiot-s04-17-panel-to-broker)
3) IDE: กด **Open in Python**

   <img src="../../slides/img/steps/s05/open-panel.webp" alt="BENTO IDE: เลข 1 การ์ด PSoC Edge Eval Kit ในหน้า Welcome · เลข 2 ลิงก์ตัวอย่างบนหน้านี้ · เลข 3 ปุ่ม Open in Python" width="760">

   ในภาพ: เลข 1 การ์ด PSoC Edge Eval Kit ในหน้า Welcome · เลข 2 ลิงก์ตัวอย่างบนหน้านี้ · เลข 3 ปุ่ม Open in Python (ภาพจาก BENTO IDE · เลขในภาพ = เลขขั้น)

4) IDE: บรรทัด 22 ใส่ชื่อผู้ใช้ใน `USERNAME`
5) IDE: บรรทัด 23 ใส่รหัสผ่านใน `PASSWORD`
6) IDE: บรรทัด 26 ใส่ชื่อ Wi-Fi ใน `WIFI_SSID`
7) IDE: บรรทัด 27 ใส่รหัส Wi-Fi ใน `WIFI_PASS`
8) IDE: กด **Program to Device** · บอร์ดมีปัญหา: **Run on Emulator**

   <img src="../../slides/img/steps/s05/panel-lines.webp" alt="BENTO IDE: เลข 4 บรรทัด 22 USERNAME · เลข 5 บรรทัด 23 PASSWORD · เลข 6 บรรทัด 26 WIFI_SSID · เลข 7 บรรทัด 27 WIFI_PASS · เลข 8 ปุ่ม Program to Device" width="760">

   ในภาพ: เลข 4 บรรทัด 22 USERNAME · เลข 5 บรรทัด 23 PASSWORD · เลข 6 บรรทัด 26 WIFI_SSID · เลข 7 บรรทัด 27 WIFI_PASS · เลข 8 ปุ่ม Program to Device (ภาพจาก BENTO IDE · กรอบส้มคือค่าที่ต้องแก้)

9) บอร์ด: ลากแถบ **ค่าที่ตั้ง** บนจอ ระหว่างบอร์ดส่งขึ้น broker ทุก 2 วินาที
10) MQTT Explorer: ช่อง **Topic** พิมพ์ `bento/<ชื่อผู้ใช้>/cmd`
11) MQTT Explorer: กล่องข้อความพิมพ์ `{"cmd":"set","v":80}`
12) MQTT Explorer: กด **PUBLISH**

   <img src="../../slides/img/steps/s05/panel-cmd.webp" alt="จอจำลองและ MQTT Explorer: เลข 9 แถบค่าที่ตั้ง · เลข 10 ช่อง Topic · เลข 11 กล่องข้อความ · เลข 12 ปุ่ม PUBLISH" width="760">

   ในภาพ: เลข 9 แถบค่าที่ตั้ง · เลข 10 ช่อง Topic · เลข 11 กล่องข้อความ · เลข 12 ปุ่ม PUBLISH (ภาพจาก BENTO Emulator และ MQTT Explorer (ข้อความในช่องของภาพมาจากกิจกรรมอื่น พิมพ์ตามขั้น))

13) จอ Eva Kit (ภาพ: Emulator): ดูแถบขยับเองไปที่ **80**
14) IDE: บรรทัด 23 แก้รหัสผ่านกลับเป็นตัวยึดเดิมของไฟล์ทันที
15) IDE: บรรทัด 27 แก้รหัส Wi-Fi กลับเป็นตัวยึดเดิมของไฟล์

   <img src="../../slides/img/steps/s05/panel-result.webp" alt="จอจำลองและ BENTO IDE: เลข 13 เลข 80 บนจอ · เลข 14 บรรทัด 23 PASSWORD · เลข 15 บรรทัด 27 WIFI_PASS" width="760">

   ในภาพ: เลข 13 เลข 80 บนจอ · เลข 14 บรรทัด 23 PASSWORD · เลข 15 บรรทัด 27 WIFI_PASS (ภาพจาก BENTO Emulator และ BENTO IDE)

- **ติดขัด:** กด SW2 แล้วเลขไม่ขึ้น ตรวจว่าโปรแกรมยังรันอยู่ โปรแกรมจบเองเมื่อครบ 600 รอบ กด **Program to Device** ใหม่ บอร์ดมีปัญหา: **Run on Emulator**

### กิจกรรม 4 รับคำสั่งกลับ และนับว่าส่งแล้วถึงจริงกี่ใบ
- **เป้า:** subscribe รับคำสั่งจากข้างนอกมาทำตาม และนับให้เห็นว่า `publish()` คืน True แต่ข้อความอาจไม่ถึง

**ทำ:**

**ขั้น 1: รับคำสั่งกลับจากโน้ตบุ๊ก**

1) IDE: หน้า **Welcome** คลิกการ์ด **PSoC Edge Eval Kit**
2) Chrome: คลิกลิงก์สีน้ำเงินนี้ [`aiot-s10-04-subscribe-command`](https://ide.bentoedge.com/?example=aiot-s10-04-subscribe-command)
3) IDE: กด **Open in Python** มุมขวาล่างของหน้าต่างตัวอย่าง

   <img src="../../slides/img/steps/s05/open-sub.webp" alt="BENTO IDE: เลข 1 การ์ด PSoC Edge Eval Kit ในหน้า Welcome · เลข 2 ลิงก์ตัวอย่างบนหน้านี้ · เลข 3 ปุ่ม Open in Python" width="760">

   ในภาพ: เลข 1 การ์ด PSoC Edge Eval Kit ในหน้า Welcome · เลข 2 ลิงก์ตัวอย่างบนหน้านี้ · เลข 3 ปุ่ม Open in Python (ภาพจาก BENTO IDE · เลขในภาพ = เลขขั้น)

4) IDE: บรรทัด 21 ใส่ชื่อผู้ใช้ใน `USERNAME`
5) IDE: บรรทัด 22 ใส่รหัสผ่านใน `PASSWORD`
6) IDE: บรรทัด 24 ใส่ชื่อ Wi-Fi ใน `WIFI_SSID`
7) IDE: บรรทัด 25 ใส่รหัส Wi-Fi ใน `WIFI_PASS`

   <img src="../../slides/img/steps/s05/sub-lines.webp" alt="ตัวแก้โค้ดของ BENTO IDE: เลข 4 บรรทัด 21 USERNAME · เลข 5 บรรทัด 22 PASSWORD · เลข 6 บรรทัด 24 WIFI_SSID · เลข 7 บรรทัด 25 WIFI_PASS" width="760">

   ในภาพ: เลข 4 บรรทัด 21 USERNAME · เลข 5 บรรทัด 22 PASSWORD · เลข 6 บรรทัด 24 WIFI_SSID · เลข 7 บรรทัด 25 WIFI_PASS (ภาพจาก BENTO IDE)

8) IDE: กด **Program to Device**
9) จอ Eva Kit (ภาพ: Emulator): รอไฟ MQTT มุมขวาบนเขียว และ "กำลังรอคำสั่ง" (ส่งก่อนนี้บอร์ดไม่ได้รับ)
10) จอ Eva Kit (ภาพ: Emulator): อ่าน topic บรรทัดเขียว `bento/<ชื่อผู้ใช้>/command`

    <img src="../../slides/img/steps/s05/sub-run.webp" alt="BENTO IDE และจอรอคำสั่ง: เลข 8 ปุ่ม Program to Device · เลข 9 ไฟ MQTT · เลข 10 topic ที่เฝ้าอยู่" width="760">

    ในภาพ: เลข 8 ปุ่ม Program to Device · เลข 9 ไฟ MQTT · เลข 10 topic ที่เฝ้าอยู่ (ภาพจาก BENTO IDE และ BENTO Emulator · แถบดำคือชื่อผู้ใช้)

11) MQTT Explorer: ส่วน **Publish** ช่อง **Topic** พิมพ์ topic จากขั้น 10
12) MQTT Explorer: เลือก **json**
13) MQTT Explorer: กล่องข้อความพิมพ์ `{"cmd":"count"}`
14) MQTT Explorer: กด **PUBLISH** ทีละครั้งรวม 3 ครั้ง ทุกครั้งเลขใหญ่บนจอบอร์ด +1
15) MQTT Explorer: กล่องข้อความแก้เป็น `{"cmd":"beep"}`
16) MQTT Explorer: กด **PUBLISH** 1 ครั้ง

    <img src="../../slides/img/steps/s05/me-cmd.webp" alt="MQTT Explorer ส่วน Publish: เลข 11 ช่อง Topic · เลข 12 ตัวเลือก json · เลข 13 กล่องข้อความ · เลข 14 ปุ่ม PUBLISH · เลข 15 กล่องข้อความ · เลข 16 ปุ่ม PUBLISH · เลข 18 กล่องข้อความ · เลข 19 ปุ่ม PUBLISH" width="760">

    ในภาพ: เลข 11 ช่อง Topic · เลข 12 ตัวเลือก json · เลข 13 กล่องข้อความ · เลข 14 ปุ่ม PUBLISH · เลข 15 กล่องข้อความ · เลข 16 ปุ่ม PUBLISH · เลข 18 กล่องข้อความ · เลข 19 ปุ่ม PUBLISH (ภาพจาก MQTT Explorer บน Linux · ชื่อผู้ใช้ถูกปิดไว้)

17) จอ Eva Kit (ภาพ: Emulator): ดูเลขใหญ่เป็น 4 และป้ายเป็น beep
18) MQTT Explorer: กล่องข้อความแก้เป็น `hello`
19) MQTT Explorer: กด **PUBLISH** 1 ครั้ง

    <img src="../../slides/img/steps/s05/sub-result.webp" alt="จอรอคำสั่ง: เลข 17 เลขใหญ่ 4 และป้าย beep" width="760">

    ในภาพ: เลข 17 เลขใหญ่ 4 และป้าย beep (ภาพจาก BENTO Emulator (โบรกเกอร์จำลองในเครื่องทดสอบ))

20) IDE: บรรทัด 22 แก้รหัสผ่านกลับเป็นตัวยึดเดิมของไฟล์ทันที
21) IDE: บรรทัด 25 แก้รหัส Wi-Fi กลับเป็นตัวยึดเดิมของไฟล์

    <img src="../../slides/img/steps/s05/sub-revert.webp" alt="ตัวแก้โค้ดของ BENTO IDE: เลข 20 บรรทัด 22 PASSWORD · เลข 21 บรรทัด 25 WIFI_PASS" width="760">

    ในภาพ: เลข 20 บรรทัด 22 PASSWORD · เลข 21 บรรทัด 25 WIFI_PASS (ภาพจาก BENTO IDE)

broker พอร์ต 8886 (TLS) และ client id ตั้งให้แล้ว (client id มีตัวท้ายสุ่มทุกรอบที่รัน ที่ `SESSION_ID` บรรทัด 30) topic รับคำสั่งคือ `TOPIC_CMD` บรรทัด 31 Windows ใช้ MQTT Explorer ตามด้านบน · บน Mac หรือ Linux ส่งจาก Terminal แทนได้:

```
XDG_CONFIG_HOME=~/.config/bento-class mosquitto_pub \
  -t "bento/<ชื่อผู้ใช้>/command" -m '{"cmd":"count"}'
XDG_CONFIG_HOME=~/.config/bento-class mosquitto_pub \
  -t "bento/<ชื่อผู้ใช้>/command" -m '{"cmd":"beep"}'
XDG_CONFIG_HOME=~/.config/bento-class mosquitto_pub \
  -t "bento/<ชื่อผู้ใช้>/command" -m 'hello'
```

<img src="../../slides/img/dots/s05/cmd-topic.webp" alt="topic ที่เฝ้าอยู่" width="464">

<img src="../../slides/img/steps/s05/code-cmd.webp" alt="ช่องคำสั่งล่าสุดขึ้น count" width="480">

topic ที่ส่งต้องตรงบรรทัดเขียวทุกชั้น A `l_last.text("count")` ช่องคำสั่งล่าสุดขึ้นเมื่อ `get_message` ได้ข้อความ ถามไม่ทัน ใบใหม่ทับใบเก่า (ตัวอักษร A ในภาพอธิบายโค้ด)

**ขั้น 2: นับว่าถึงจริงกี่ใบ รอบปกติ** (เลขขั้นเริ่ม 1 ใหม่)

1) IDE: หน้า **Welcome** คลิกการ์ด **PSoC Edge Eval Kit**
2) Chrome: คลิกลิงก์สีน้ำเงินนี้ [`aiot-s10-06-sent-is-not-delivered`](https://ide.bentoedge.com/?example=aiot-s10-06-sent-is-not-delivered)
3) IDE: กด **Open in Python** มุมขวาล่างของหน้าต่างตัวอย่าง

   <img src="../../slides/img/steps/s05/open-sent.webp" alt="BENTO IDE: เลข 1 การ์ด PSoC Edge Eval Kit ในหน้า Welcome · เลข 2 ลิงก์ตัวอย่างบนหน้านี้ · เลข 3 ปุ่ม Open in Python" width="760">

   ในภาพ: เลข 1 การ์ด PSoC Edge Eval Kit ในหน้า Welcome · เลข 2 ลิงก์ตัวอย่างบนหน้านี้ · เลข 3 ปุ่ม Open in Python (ภาพจาก BENTO IDE · เลขในภาพ = เลขขั้น)

4) IDE: บรรทัด 21 ใส่ชื่อ Wi-Fi ใน `WIFI_SSID`
5) IDE: บรรทัด 22 ใส่รหัส Wi-Fi ใน `WIFI_PASS`
6) IDE: บรรทัด 25 ใส่ชื่อผู้ใช้ใน `USERNAME`
7) IDE: บรรทัด 26 ใส่รหัสผ่านใน `PASSWORD`

   <img src="../../slides/img/steps/s05/s-lines.webp" alt="ตัวแก้โค้ดของ BENTO IDE: เลข 4 บรรทัด 21 WIFI_SSID · เลข 5 บรรทัด 22 WIFI_PASS · เลข 6 บรรทัด 25 USERNAME · เลข 7 บรรทัด 26 PASSWORD" width="760">

   ในภาพ: เลข 4 บรรทัด 21 WIFI_SSID · เลข 5 บรรทัด 22 WIFI_PASS · เลข 6 บรรทัด 25 USERNAME · เลข 7 บรรทัด 26 PASSWORD (ภาพจาก BENTO IDE)

8) IDE: กด **Program to Device**
9) จอ Eva Kit (ภาพ: Emulator): รอจนขึ้น "ต่างกัน … ใบ"
10) จอ Eva Kit (ภาพ: Emulator): จดเลขซ้าย (บอกว่าส่งแล้ว) ลงตาราง
11) จอ Eva Kit (ภาพ: Emulator): จดเลขขวา (กลับมาจริง) ลงตาราง

    <img src="../../slides/img/steps/s05/s-run.webp" alt="BENTO IDE และจอเทียบสองเลข: เลข 8 ปุ่ม Program to Device · เลข 9 บรรทัด ต่างกัน · เลข 10 เลขซ้าย · เลข 11 เลขขวา" width="760">

    ในภาพ: เลข 8 ปุ่ม Program to Device · เลข 9 บรรทัด ต่างกัน · เลข 10 เลขซ้าย · เลข 11 เลขขวา (ภาพจาก BENTO IDE และ BENTO Emulator)

topic คือ `TOPIC_ECHO` บรรทัด 33 เป็น `bento/<ชื่อผู้ใช้>/echo` ตั้งให้แล้ว ไฟล์รอ 1 วินาทีหลัง subscribe ก่อนส่งใบแรก

<img src="../../slides/img/steps/s05/code-claimed.webp" alt="เลขส่งสำเร็จเทียบเลขที่กลับมา" width="480">

ตัวอักษรในภาพอธิบายโค้ด: B `seg_claim.text(str(claimed))` เลขซ้าย `publish()` บอกว่าสำเร็จ C `seg_seen.text(str(seen))` เลขขวา กลับมาถึงจริง ไม่เท่ากันเมื่อไร ผลต่างเป็นสีแดง

**ขั้น 3: รอบถูกรบกวน** (เลขขั้นเริ่ม 1 ใหม่)

1) IDE: บรรทัด 34 แก้เป็น `N = 60`
2) IDE: บรรทัด 21 ใส่ชื่อ Hotspot มือถือตัวเอง
3) IDE: บรรทัด 22 ใส่รหัส Hotspot
4) IDE: กด **Program to Device**

   <img src="../../slides/img/steps/s05/s3-edit.webp" alt="BENTO IDE: เลข 1 บรรทัด 34 N · เลข 2 บรรทัด 21 WIFI_SSID · เลข 3 บรรทัด 22 WIFI_PASS · เลข 4 ปุ่ม Program to Device" width="760">

   ในภาพ: เลข 1 บรรทัด 34 N · เลข 2 บรรทัด 21 WIFI_SSID · เลข 3 บรรทัด 22 WIFI_PASS · เลข 4 ปุ่ม Program to Device (ภาพจาก BENTO IDE)

5) มือถือ: พอเลขซ้ายบนจอบอร์ดถึงราว 10 ให้ปิด Hotspot
6) จอ Eva Kit (ภาพ: Emulator): รอบรรทัดสรุป "ต่างกัน … ใบ" แล้วจดลงตาราง

   <img src="../../slides/img/steps/s05/s3-run.webp" alt="จอเทียบสองเลข: เลข 5 เลขซ้ายที่ใช้เป็นจังหวะปิด Hotspot · เลข 6 บรรทัดสรุป ต่างกัน" width="760">

   ในภาพ: เลข 5 เลขซ้ายที่ใช้เป็นจังหวะปิด Hotspot · เลข 6 บรรทัดสรุป ต่างกัน (ภาพจาก BENTO Emulator กับโบรกเกอร์จำลองที่หยุดตอบกลางรอบ (N = 30) เลขของคุณจะต่างออกไป)

7) IDE: บรรทัด 21 และ 22 ใส่ Wi-Fi เดิมกลับ
8) IDE: กด **Program to Device**
9) IDE: บรรทัด 22 แก้รหัส Wi-Fi กลับเป็นตัวยึดเดิมทันที
10) IDE: บรรทัด 26 แก้รหัสผ่านกลับเป็นตัวยึดเดิม

    <img src="../../slides/img/steps/s05/s3-clean.webp" alt="BENTO IDE: เลข 7 บรรทัด 21 WIFI_SSID · เลข 8 ปุ่ม Program to Device · เลข 9 บรรทัด 22 WIFI_PASS · เลข 10 บรรทัด 26 PASSWORD" width="760">

    ในภาพ: เลข 7 บรรทัด 21 WIFI_SSID · เลข 8 ปุ่ม Program to Device · เลข 9 บรรทัด 22 WIFI_PASS · เลข 10 บรรทัด 26 PASSWORD (ภาพจาก BENTO IDE)

ปุ่มเปิดปิด Hotspot ของมือถือแต่ละรุ่นอยู่ต่างกัน จึงไม่มีภาพ

<img src="../../slides/img/ex/aiot-s10-06-sent-is-not-delivered.webp" alt="จอรอบถูกรบกวน" width="640">

จบขั้น 3 แล้ว ตรวจว่าไฟล์ `aiot-s10-04-subscribe-command` ไม่มีรหัสจริงค้าง (ขั้น 20 และ 21 ของขั้น 1)

| รอบ | บอกว่าส่งแล้ว | กลับมาจริง | ผลต่าง |
|---|---|---|---|
| ปกติ | | | |
| ถูกรบกวน | | | |

- **ควรเห็น:** `{"cmd":"count"}` ป้ายเป็น count เลขใหญ่ +1 ทุกครั้ง, `{"cmd":"beep"}` ป้ายเป็น beep, `hello` ป้ายแดง "ไม่รู้จัก:" และ Console ขึ้น "ได้ข้อความที่ไม่ใช่ JSON" โปรแกรมไม่ตาย ส่วน `aiot-s10-06-sent-is-not-delivered` ขึ้นเลขซ้าย (บอกว่าส่งแล้ว) เลขขวา (กลับมาจริง) และ "ต่างกัน … ใบ" (เขียวถ้าครบ แดงถ้าไม่ครบ)
- **ผ่านเมื่อ:** โค้ชเห็นบอร์ดเปลี่ยน "คำสั่งล่าสุด" ตามข้อความที่ส่งจากโน้ตบุ๊ก ข้อความที่ไม่ใช่ JSON ไม่ทำให้โปรแกรมตาย และตารางมีเลขจริงสองรอบ (ถ้ารอบถูกรบกวนได้ผลต่าง 0 ปิด Hotspot ช้าไป ทำรอบนั้นใหม่)
- **ถ้าไม่มีบอร์ด Wi-Fi หรือบัญชี broker:** โค้ชสาธิตรอบปกติกับรอบถูกรบกวนบนโปรเจกเตอร์ ให้จดเลขจากจอโค้ช แล้วทำหัวข้อ "ถ้าบอร์ดหรือ Wi-Fi ไม่พร้อม"
- **ติดขัด:** ได้คำสั่งแต่ `json.loads` พัง แปลว่า payload ยังเป็น `bytes` ต้อง `.decode()` ก่อน ส่งคำสั่งแล้วบอร์ดเงียบ ให้เช็กว่า topic ที่ส่งตรงกับ `TOPIC_CMD` ทุกชั้น และเป็นบัญชีเดียวกัน (topic นอกพื้นที่ถูกทิ้งเงียบ ๆ) ถ้าต่อ Hotspot มือถือไม่ได้ ให้ถามโค้ช เพราะบาง Hotspot ปิดพอร์ต `8886`

### จอแย่ vs จอดี: "ส่งแล้ว" กับ "ถึงจริงกี่ใบ"
- **ดู:** จอแย่คือจอที่ขึ้นแค่ "ส่งแล้ว" (ฉากของ `aiot-s10-03-connect-and-publish`) ส่งแล้วแปลว่าถึงหรือเปล่า จอดีคือ `aiot-s10-06-sent-is-not-delivered` ที่วางเลขบอกว่าส่งกับเลขกลับมาจริงเทียบกัน
- **คุยกับเพื่อน:** อันไหนที่โรงงาน/SME ยอมจ่าย เพราะอะไร
- **ลองคิดต่อ (ข้อสันนิษฐาน ไม่ใช่ข้อเท็จจริง):** ข้อมูลไม่หายเงียบ ๆ ใบเสร็จและรายงานตรงกับของจริง. เห็นด้วยไหม เพราะอะไร
- **ลองต่อเอง:** คิดว่าจะแก้จอดีอีก 1 จุดอย่างไร ให้ตอนปกติจอเงียบเป็นสีเทา และใช้สีเฉพาะตอนเลขไม่ตรงกัน

<img src="../../slides/img/steps/s05/s05-pvg-poor.webp" alt="จอแย่ บอกแค่ว่าส่งแล้ว" width="640">

<img src="../../slides/img/steps/s05/s05-pvg-good.webp" alt="จอดี เทียบส่งสำเร็จกับกลับมาจริง" width="640">

<img src="../../slides/img/dots/s05/pvg-good-numbers.webp" alt="สองเลขวางเทียบกัน" width="480">

### ถ้าบอร์ดหรือ Wi-Fi ไม่พร้อม: ทำแทนบน Emulator กับ Scene ถังน้ำเล็ก
- **เป้า:** เห็น topic, publish, subscribe และคู่คำสั่งกับคำตอบของจริง โดยไม่ใช้ Wi-Fi ห้องและบัญชี broker (ใช้แทนกิจกรรม 3–4 และงานรวมเมื่อบอร์ดไม่พร้อม)

**ทำ:** ตัวอย่าง [`tiny-tank`](https://ide.bentoedge.com/?example=tiny-tank) กับ Scene บนเครื่องเดียวกัน (ขั้นละเอียดพร้อมภาพอยู่ใน[คาบ 1](../s01-foundation/README.md) กิจกรรม 1)

1) Scene: กด **เปลี่ยนระบบ** มุมบน
2) Scene: เลือก **ถังน้ำเล็ก**
3) Scene: กด **×10**
4) Scene: เปิดสวิตช์ **แผงช่าง**

   <img src="../../slides/img/steps/s05/sc-fb-1-4.webp" alt="BENTO Scene: เลข 1 ปุ่มเปลี่ยนระบบ · เลข 2 ถังน้ำเล็ก · เลข 3 ความเร็ว x10 · เลข 4 สวิตช์แผงช่าง" width="760">

   ในภาพ: เลข 1 ปุ่มเปลี่ยนระบบ · เลข 2 ถังน้ำเล็ก · เลข 3 ความเร็ว x10 · เลข 4 สวิตช์แผงช่าง (ภาพจาก BENTO Scene 0.7.4)

5) Scene: ถ้า Scene แชร์ให้บอร์ดอยู่แล้ว ไม่ต้องเปลี่ยนการเชื่อมต่อ จับคู่ได้เลย ถ้ายังไม่แชร์ ให้ตั้งเป็น **เครื่องนี้เท่านั้น** ก่อน › กด **จับคู่ BENTO IDE** (ขั้นเต็มอยู่ในคาบ 1 กิจกรรม 1 · Scene ต้องเปิดระบบตรงกับตัวอย่าง)
6) IDE: ปุ่ม **BENTO Scene** › วางในช่อง **ข้อความ QR** › **จับคู่ · Pair**

   <img src="../../slides/img/course/s01-pair-scene.webp" alt="หน้าต่าง จับคู่ BENTO IDE ของ Scene: รหัส (ปิดไว้) และปุ่มคัดลอก" width="760">

   ในภาพ: หน้า **แชร์และจับคู่** ของ Scene ปุ่ม **จับคู่ BENTO IDE** และปุ่ม **คัดลอก** (ภาพจาก BENTO Scene)

7) IDE: หน้า **Welcome** คลิกการ์ด **PSoC Edge Eval Kit**
8) Chrome: คลิกลิงก์สีน้ำเงินนี้ [`tiny-tank`](https://ide.bentoedge.com/?example=tiny-tank)
9) IDE: กด **Open in Python**

   <img src="../../slides/img/steps/s05/open-tiny.webp" alt="BENTO IDE: เลข 7 การ์ด PSoC Edge Eval Kit ในหน้า Welcome · เลข 8 ลิงก์ tiny-tank บนหน้านี้ · เลข 9 ปุ่ม Open in Python" width="760">

   ในภาพ: เลข 7 การ์ด PSoC Edge Eval Kit ในหน้า Welcome · เลข 8 ลิงก์ tiny-tank บนหน้านี้ · เลข 9 ปุ่ม Open in Python (ภาพจาก BENTO IDE)

10) IDE: ดูบรรทัด 1 ยังเป็น `SCENE_IP = ""` ไม่ต้องแก้
11) IDE: ไม่ต้องวาง 5 บรรทัด IDE ใส่ที่อยู่และพอร์ตให้เองตอนกด **Run on Emulator**
    **ตรวจ:** บรรทัด 1 ยังเป็น `SCENE_IP = ""`

    <img src="../../slides/img/steps/s05/fb-ide-9-10.webp" alt="ตัวแก้โค้ดของ BENTO IDE (ภาพนี้ถ่ายตอนยังวาง 5 บรรทัด ตอนนี้ปล่อย SCENE_IP ว่างไว้)" width="760">

    ในภาพ: บรรทัดบนสุดของโค้ด (ภาพนี้ถ่ายตอนยังวาง 5 บรรทัด ตอนนี้ปล่อย `SCENE_IP` ว่างไว้ · ภาพจาก BENTO IDE)

12) IDE: บอร์ดมีปัญหา: กด **▶ Run on Emulator**
13) Chrome: ถาม **Access other apps and services on this device** ให้กด **Allow**

    <img src="../../slides/img/steps/s05/fb-run-11.webp" alt="BENTO IDE: เลข 12 ปุ่มรันบน Emulator" width="760">

    ในภาพ: เลข 12 ปุ่มรันบน Emulator (ภาพจาก BENTO IDE ใน Chrome · ชื่อเว็บถูกปิดไว้)

    <img src="../../slides/img/steps/s05/allow-12.webp" alt="กล่องขออนุญาตของ Chrome: เลข 13 ปุ่ม Allow" width="700">

    ในภาพ: เลข 13 ปุ่ม Allow

14) Emulator: รอป้ายมุมขวาบนของจอจำลองเป็น **LIVE**
15) Emulator: แตะ **เปิด/ปิดปั๊ม** (ก่อน Stop แตะปิดปั๊มก่อน)

    <img src="../../slides/img/steps/s05/fb-emu-13-14.webp" alt="จอจำลอง: เลข 14 ป้าย LIVE · เลข 15 ปุ่มเปิด/ปิดปั๊ม" width="760">

    ในภาพ: เลข 14 ป้าย LIVE · เลข 15 ปุ่มเปิด/ปิดปั๊ม (ภาพจาก BENTO Emulator)

16) Scene: ดูแผง **ข้อความ MQTT**

    <img src="../../slides/img/steps/s05/fb-scene-log-15.webp" alt="BENTO Scene: เลข 16 แผงข้อความ MQTT" width="760">

    ในภาพ: เลข 16 แผงข้อความ MQTT (ภาพจาก BENTO Scene · แถวในภาพมีของระบบอื่นปนอยู่ ดูแถว tiny/)

<img src="../../slides/img/dots/s05/mission-first-fill.webp" alt="แท็บภารกิจของ Scene ถังน้ำเล็ก" width="480">

แท็บภารกิจ: Scene ตรวจตามกติกาในแถวเหล่านี้

- **ควรเห็น:** `tiny/tank` Scene ส่ง `{"level":…,"pump":…}`, `tiny/pump/cmd` บอร์ดส่ง `{"on":…}` และ `tiny/pump/state` Scene ตอบกลับ คำสั่งกับคำตอบมาเป็นคู่
- **ผ่านเมื่อ:** ชี้ได้ว่าแถวไหนใครส่ง และบอกได้ว่าทำไมคำสั่งที่ไม่มีคำตอบกลับ คือคำสั่งที่ยังไม่สำเร็จ
- **ภารกิจ Scene:** **เติมน้ำให้ถัง แล้วปิดปั๊มก่อนน้ำล้น** (`first_fill`) ตัวอย่างที่ยังไม่แก้และไม่มีใครแตะปุ่มปั๊ม Scene ตัดสิน **ไม่ผ่าน** (ปั๊มไม่เปิดภายใน 30 วินาทีหลังระดับ ≤ 20) วิธีทำให้ผ่านอยู่ในคาบ 1

### งานรวม (ระดับ 5): ล็อกสายด้วย MQTTs (Eva Kit เท่านั้น)
- **เป้า:** ข้อความจาก Eva Kit วิ่งบนพอร์ตที่เข้ารหัส เข้า BENTO Scene บนโน้ตบุ๊กของตัวเอง และรู้ว่า TLS กันอะไรไม่ได้

  <img src="../../slides/img/guide/tls_wire_th.svg" alt="ท่อ MQTT ซองเปิดเทียบ MQTTS ท่อปิดผนึก" width="640">

  พอร์ตธรรมดาอ่านออกทุกตัว พอร์ต TLS อ่านไม่ออกเลย

**ทำ:** ใช้ Eva Kit 1.13.2 กับ BENTO Scene 0.9.5 ขึ้นไป และจับคู่บนเครือข่ายของห้องเท่านั้น (ขั้นจับคู่เองยังไม่เข้ารหัส)

**ขั้น 1: แชร์ Scene ในเครือข่ายของห้อง**

1) Scene: เปิดโปรแกรม **BENTO Scene** บนโน้ตบุ๊ก
2) Scene: กด **เปลี่ยนระบบ**
3) Scene: เลือก **ถังน้ำเล็ก**
4) Scene: เปิดสวิตช์ **แผงช่าง**
5) Scene: กดป้าย **เครื่องนี้เท่านั้น**

   <img src="../../slides/img/steps/s05/sc-share-1-4.webp" alt="BENTO Scene: เลข 1 ชื่อโปรแกรม BENTO Scene · เลข 2 ปุ่มเปลี่ยนระบบ · เลข 3 ถังน้ำเล็ก · เลข 4 สวิตช์แผงช่าง · เลข 5 ป้าย เครื่องนี้เท่านั้น" width="760">

   ในภาพ: เลข 1 ชื่อโปรแกรม BENTO Scene · เลข 2 ปุ่มเปลี่ยนระบบ · เลข 3 ถังน้ำเล็ก · เลข 4 สวิตช์แผงช่าง · เลข 5 ป้าย เครื่องนี้เท่านั้น (ภาพจาก BENTO Scene 0.7.4)

6) Scene: หน้าต่าง **แชร์และจับคู่** กด **ตั้งรหัสลับแล้วแชร์ในเครือข่ายนี้**
7) Scene: ช่อง **รหัสลับ** พิมพ์รหัสเอง 12 ตัวอักษรขึ้นไป
8) Scene: ช่อง **พิมพ์ซ้ำ** ใส่รหัสเดิม (จำไว้เอง ห้ามจดลงไฟล์ที่ส่งงาน)
9) Scene: กด **ตั้งรหัสลับและล็อกเลย**

   <img src="../../slides/img/steps/s05/sc-share-5-8.webp" alt="หน้าต่างแชร์และจับคู่ของ BENTO Scene: เลข 6 ปุ่มตั้งรหัสลับแล้วแชร์ในเครือข่ายนี้ · เลข 7 ช่องรหัสลับ · เลข 8 ช่องพิมพ์ซ้ำ · เลข 9 ปุ่มตั้งรหัสลับและล็อกเลย" width="760">

   ในภาพ: เลข 6 ปุ่มตั้งรหัสลับแล้วแชร์ในเครือข่ายนี้ · เลข 7 ช่องรหัสลับ · เลข 8 ช่องพิมพ์ซ้ำ · เลข 9 ปุ่มตั้งรหัสลับและล็อกเลย (ภาพจาก BENTO Scene 0.7.4)

> **จากนี้ Emulator ต้องจับคู่ BENTO IDE ก่อน** · BENTO IDE จำการจับคู่ครั้งล่าสุดเท่านั้น เปลี่ยนไปใช้อีกระบบ หรือกลับมาจากระบบอื่นที่จับคู่ไว้ ให้จับคู่ใหม่ (ขั้นพร้อมภาพ: [คาบ 2](../../slides/esi-s02.html#45))

10) Scene: หน้าต่าง **แชร์ในเครือข่ายนี้เลยไหม** กด **แชร์ตอนนี้** (ไม่ใช่ **ไว้ทีหลัง**)
11) Scene: รอโบรกเกอร์เริ่มใหม่ จนป้ายเป็น **แชร์แล้ว · เฉพาะที่จับคู่**

    <img src="../../slides/img/steps/s05/sc-share-9-10.webp" alt="BENTO Scene: เลข 10 ปุ่มแชร์ตอนนี้ · เลข 11 ป้าย แชร์แล้ว เฉพาะที่จับคู่" width="760">

    ในภาพ: เลข 10 ปุ่มแชร์ตอนนี้ · เลข 11 ป้าย แชร์แล้ว เฉพาะที่จับคู่ (ภาพจาก BENTO Scene 0.7.4 · ที่อยู่เครื่องถูกปิดไว้)

**ขั้น 2: เปิด TLS ก่อนจับคู่** (เลขขั้นเริ่ม 1 ใหม่)

1) Scene: กด **ตั้งค่า** มุมขวาบน

   <img src="../../slides/img/steps/s05/tls-click-1.webp" alt="BENTO Scene: เลข 1 ปุ่มตั้งค่า" width="760">

   ในภาพ: เลข 1 ปุ่มตั้งค่า (ภาพจาก BENTO Scene 0.7.4)

2) Scene: เมนูซ้ายใต้ **การเชื่อมต่อ** กด **ความปลอดภัย**

   <img src="../../slides/img/steps/s05/tls-click-2.webp" alt="BENTO Scene: เลข 2 เมนูความปลอดภัย ใต้การเชื่อมต่อ" width="760">

   ในภาพ: เลข 2 เมนูความปลอดภัย ใต้การเชื่อมต่อ (ภาพจาก BENTO Scene 0.7.4)

3) Scene: ที่หัวข้อ **โหมด TLS ของโบรกเกอร์** (ยังไม่เห็นให้เลื่อนลง) เลือก **TLS ฝั่งโบรกเกอร์**

   <img src="../../slides/img/steps/s05/tls-click-3.webp" alt="BENTO Scene: เลข 3 ตัวเลือก TLS ฝั่งโบรกเกอร์" width="760">

   ในภาพ: เลข 3 ตัวเลือก TLS ฝั่งโบรกเกอร์ (ภาพจาก BENTO Scene 0.7.3 · เลือกแล้วจุดเป็นสีส้ม)

4) Scene: กด **บันทึกและเริ่มโบรกเกอร์ใหม่**

   <img src="../../slides/img/steps/s05/tls-click-4.webp" alt="BENTO Scene: เลข 4 ปุ่มบันทึกและเริ่มโบรกเกอร์ใหม่" width="760">

   ในภาพ: เลข 4 ปุ่มบันทึกและเริ่มโบรกเกอร์ใหม่ (ภาพจาก BENTO Scene 0.7.3)

5) Scene: ดูหัวข้อ **สถานะ TLS** แถว **ตอนนี้** ต้องขึ้น **เปิด TLS ฝั่งโบรกเกอร์** (พอร์ตต่างกันทุกเครื่อง ในไฟล์ไม่ต้องใส่เลขพอร์ต)

   <img src="../../slides/img/steps/s05/tls-now-5.webp" alt="BENTO Scene: เลข 5 แถวตอนนี้ เปิด TLS ฝั่งโบรกเกอร์" width="760">

   ในภาพ: เลข 5 แถวตอนนี้ เปิด TLS ฝั่งโบรกเกอร์ (ภาพจาก BENTO Scene)

6) Scene: กด **✕** ปิดหน้าตั้งค่า

   <img src="../../slides/img/steps/s05/tls-close-6.webp" alt="BENTO Scene: เลข 6 ปุ่ม ✕" width="760">

   ในภาพ: เลข 6 ปุ่ม ✕ (ภาพจาก BENTO Scene)

**ขั้น 3: จับคู่ Eva Kit** (เลขขั้นเริ่ม 1 ใหม่ · รหัสใช้ได้ครั้งเดียว ภายใน 10 นาที · ช่อง **เครือข่ายนี้เป็นของฉัน** ไม่ต้องติ๊ก)

1) Scene: กดป้าย **แชร์แล้ว · เฉพาะที่จับคู่**
2) Scene: หน้าต่าง **แชร์และจับคู่** กด **จับคู่บอร์ด**

   <img src="../../slides/img/steps/s05/sc-pair-1-2.webp" alt="BENTO Scene: เลข 1 ป้าย แชร์แล้ว เฉพาะที่จับคู่ · เลข 2 ปุ่มจับคู่บอร์ด" width="760">

   ในภาพ: เลข 1 ป้าย แชร์แล้ว เฉพาะที่จับคู่ · เลข 2 ปุ่มจับคู่บอร์ด (ภาพจาก BENTO Scene 0.7.4)

3) Scene: ช่อง **ชื่อบอร์ด** แก้ `dk-01` เป็น `eva-<เลขโต๊ะ>` (เช่น `eva-07`)
4) Scene: ดู **ชนิดอุปกรณ์** เป็น **บอร์ด BENTO** และ **บทบาท** เป็น **เซนเซอร์ (ส่งค่าอย่างเดียว)**
5) Scene: กด **สร้างรหัส**

   <img src="../../slides/img/steps/s05/sc-pair-3-5.webp" alt="ฟอร์มจับคู่บอร์ดของ BENTO Scene: เลข 3 ช่องชื่อบอร์ด · เลข 4 ชนิดอุปกรณ์และบทบาท · เลข 5 ปุ่มสร้างรหัส" width="760">

   ในภาพ: เลข 3 ช่องชื่อบอร์ด · เลข 4 ชนิดอุปกรณ์และบทบาท · เลข 5 ปุ่มสร้างรหัส (ภาพจาก BENTO Scene 0.7.4)

6) Scene: อ่านรหัสบนแผ่นรหัส
7) Scene: อ่านที่อยู่ `IP:พอร์ต` บรรทัด **… สำหรับบอร์ดบน Wi-Fi นี้**

   <img src="../../slides/img/steps/s05/sc-pair-sheet-6-7.webp" alt="แผ่นรหัสจับคู่ของ BENTO Scene: เลข 6 รหัสจับคู่ · เลข 7 ที่อยู่สำหรับบอร์ดบน Wi-Fi นี้" width="760">

   ในภาพ: เลข 6 รหัสจับคู่ · เลข 7 ที่อยู่สำหรับบอร์ดบน Wi-Fi นี้ (ภาพจาก BENTO Scene 0.9.4 กับบอร์ดจำลอง · รหัสและที่อยู่ถูกปิดไว้)

8) IDE: (ต่อ Eva Kit อยู่) ถ้ายังไม่เห็นแถบ TERMINAL ด้านล่าง กดปุ่ม **Terminal**
9) TERMINAL: พิมพ์ `import mqtt` แล้วกด Enter
10) Scene: กดปุ่ม **คัดลอกบรรทัด** (ได้ 2 บรรทัด) › TERMINAL: วาง กด Home (Mac: ⌘+←) ถ้าเห็น `import mqtt mqtt.pair` ติดกัน พิมพ์ `;` หลัง `import mqtt` แล้วกด Enter ให้เหมือนบรรทัดล่างนี้
    ```python
    import mqtt
    mqtt.pair("<รหัสจาก Scene>", "<IP จากแผ่นรหัส>")
    ```
    ต้องกด "รับบอร์ดนี้" ภายใน 90 วินาที · Scene ใส่พอร์ตมาให้ในบรรทัดแล้ว

    <img src="../../slides/img/steps/s05/term-8-10.webp" alt="BENTO IDE: เลข 8 ปุ่ม Terminal · เลข 9 บรรทัด import mqtt · เลข 10 บรรทัด mqtt.pair" width="760">

    ในภาพ: เลข 8 ปุ่ม Terminal · เลข 9 บรรทัด import mqtt · เลข 10 บรรทัด mqtt.pair (ภาพจาก BENTO IDE (ต่อบอร์ดอยู่))

11) Scene: ตรวจ **ชื่ออุปกรณ์** และ **ที่อยู่ IP** บนการ์ด **บอร์ดขอเข้าร่วม** ว่าเป็นบอร์ดของเรา
12) Scene: กด **รับบอร์ดนี้**

    <img src="../../slides/img/steps/s05/sc-pair-card-11-12.webp" alt="การ์ดบอร์ดขอเข้าร่วม: เลข 11 ชื่ออุปกรณ์ · เลข 12 ปุ่มรับบอร์ดนี้" width="760">

    ในภาพ: เลข 11 ชื่ออุปกรณ์ · เลข 12 ปุ่มรับบอร์ดนี้ (ภาพการ์ดถ่ายจาก BENTO Scene 0.9.4 กับบอร์ดจำลอง · ที่อยู่ถูกปิดไว้)

13) Scene: เมื่อการ์ดปิด กด **เสร็จ** บนแผ่นรหัส

    <img src="../../slides/img/steps/s05/sc-pair-done-13.webp" alt="แผ่นรหัส: เลข 13 ปุ่มเสร็จ" width="700">

    ในภาพ: เลข 13 ปุ่มเสร็จ (ภาพจากบอร์ดจริงกับ BENTO Scene 0.7.4 · ที่อยู่ถูกปิดไว้)

ภาพการ์ดมาจากการทดลองอีกชุด การ์ดของเราต้องขึ้นชื่อ `eva-<เลขโต๊ะ>` และบทบาท **เซนเซอร์**

**ขั้น 4: คัดลอกไฟล์ของคอร์สไปวางใน IDE** (เลขขั้นเริ่ม 1 ใหม่)

1) Chrome: เปิดลิงก์ [`s05_scene_tls_publish.py`](examples/s05_scene_tls_publish.py)
2) Chrome: กดไอคอน **Copy raw file** ข้างปุ่ม **Raw** มุมขวาบนของกรอบโค้ด

   <img src="../../slides/img/steps/s05/gh-1-2.webp" alt="หน้าไฟล์บน GitHub: เลข 1 ลิงก์ s05_scene_tls_publish.py บนหน้านี้ · เลข 2 ไอคอน Copy raw file" width="760">

   ในภาพ: เลข 1 ลิงก์ s05_scene_tls_publish.py บนหน้านี้ · เลข 2 ไอคอน Copy raw file (ภาพจาก GitHub)

3) IDE: กดแท็บ **Python** (ป้าย MICROPYTHON ขึ้น Editable)
4) IDE: คลิกในตัวแก้โค้ด
5) IDE: กด Ctrl+A (Mac ⌘A) เลือกทั้งไฟล์
6) IDE: กด Ctrl+V (Mac ⌘V) วางทับ

   <img src="../../slides/img/steps/s05/gh-paste-3-6.webp" alt="BENTO IDE: เลข 3 แท็บ Python · เลข 4 ตัวแก้โค้ด · เลข 5 โค้ดที่เลือกทั้งไฟล์ · เลข 6 ไฟล์หลังวาง" width="760">

   ในภาพ: เลข 3 แท็บ Python · เลข 4 ตัวแก้โค้ด · เลข 5 โค้ดที่เลือกทั้งไฟล์ · เลข 6 ไฟล์หลังวาง (ภาพจาก BENTO IDE)

**ขั้น 4–6: ส่งจริงผ่านพอร์ต TLS** (เลขขั้นนับต่อจาก 6)

7) Scene: แผง **ต่อบอร์ด** กด **▸ วิธีต่อบอร์ดใหม่** (ถ้ายังพับอยู่)
8) Scene: กดไอคอนคัดลอกข้าง **IP**

   <img src="../../slides/img/steps/s05/sc-tls-ip-7-8.webp" alt="BENTO Scene แผงต่อบอร์ด: เลข 7 บรรทัด วิธีต่อบอร์ดใหม่ · เลข 8 ไอคอนคัดลอก IP" width="760">

   ในภาพ: เลข 7 บรรทัด วิธีต่อบอร์ดใหม่ · เลข 8 ไอคอนคัดลอก IP (ภาพจาก BENTO Scene 0.7.4 · IP ถูกปิดไว้)

9) IDE: บรรทัด 37 วาง IP จากขั้น 8 ระหว่าง `""` (ตรวจ: เป็น `SCENE_IP = "<ตัวเลข>"` ไม่มีช่องว่าง)
10) IDE: บรรทัด 40 แก้ `DESK` เป็นเลขโต๊ะ
11) IDE: กด **Program to Device** (ถ้าบอร์ดมีโปรแกรม C อยู่ จะถาม Replace และไฟล์โปรเจกต์นั้นถูกลบ)

    <img src="../../slides/img/steps/s05/t-ip.webp" alt="BENTO IDE: เลข 9 บรรทัด 37 SCENE_IP · เลข 10 บรรทัด 40 DESK · เลข 11 ปุ่ม Program to Device" width="760">

    ในภาพ: เลข 9 บรรทัด 37 SCENE_IP · เลข 10 บรรทัด 40 DESK · เลข 11 ปุ่ม Program to Device (ภาพจาก BENTO IDE)

บรรทัด 39 `PREFIX = "tiny/"` ไม่ต้องแก้ หลังขั้น 11 จอขึ้นพอร์ต TLS ที่ได้จากการจับคู่

<img src="../../slides/img/steps/s05/code-tls.webp" alt="ป้าย TLS ข้างชื่อบอร์ดและค่า PREFIX" width="300">

ตัวอักษรในภาพอธิบายโค้ด: A `ok = mqtt.connect(tls=True)` ป้าย TLS ข้างชื่อบอร์ด B `PREFIX = "tiny/"` ตรงกับบรรทัด PREFIX ในกล่องคัดลอกของ Scene

<img src="../../slides/img/dots/s05/tls-port-rows.webp" alt="ตารางพอร์ต TLS" width="520">

<img src="../../slides/img/dots/s05/tls-on-status.webp" alt="สถานะ TLS เปิดอยู่ พอร์ต 8883" width="520">

พอร์ต TLS = พอร์ต MQTT + 7000 (สองเครื่องได้เลขต่างกัน ดูที่ Scene ของคุณ)

> **เฉพาะ reTerminal เฟิร์มแวร์ก่อน 2.3.3** (Eva Kit ข้ามกล่องนี้ และห้ามปิด TLS เพราะบอร์ดจะต่อไม่ได้): จบงานแล้ว ใน Scene ตั้ง **โหมด TLS ของโบรกเกอร์** กลับเป็น **ปิด** แล้วกด **บันทึกและเริ่มโบรกเกอร์ใหม่** · 2.3.3 ขึ้นไปเปิดค้างได้

- **ควรเห็น:** จบขั้น 2 ที่ Scene แถว **ตอนนี้** ขึ้น **เปิด TLS ฝั่งโบรกเกอร์** และมีแถว **พอร์ต MQTT ผ่าน TLS**
- **ผ่านเมื่อ (ถ้าบอร์ดพร้อม):** จอ Eva Kit ขึ้น **LIVE** แถว "พอร์ต … - TLS" และเลขส่งสำเร็จเดินขึ้นอย่างน้อย 5 ครั้ง แผงข้อความ MQTT ของ Scene เห็น `tiny/dev/eva-<เลขโต๊ะ>/telemetry` แผงต่อบอร์ดมีป้าย **TLS** ข้างชื่อ `eva-<เลขโต๊ะ>` และตอบครบสามข้อ
- **ถ้าไม่มีบอร์ด:** ขั้น 1 และ 2 ทำที่ Scene ได้เลย (ดูสถานะ TLS ที่หน้าตั้งค่า) ขั้น 3 ถึง 6 โค้ชสาธิตบนโปรเจกเตอร์ แล้วตอบสามข้อจากสไลด์ "ท่อสองแบบ" กับ "งานรวม ขั้น 5: ตอบสามข้อจากแผนที่พอร์ตของวันนี้"

**สามข้อที่ต้องตอบ:**
- (ก) MQTT กับ MQTTs ต่างกันอย่างไร 3 ข้อ
- (ข) MQTTs **กันไม่ได้** อะไร
- (ค) reTerminal รุ่นก่อน 2.3.3 กับรุ่น 2.3.3 ขึ้นไป ต่อ Scene ต่างกันอย่างไรเรื่อง TLS

- **ติดขัด:** `mqtt.pair` ไม่ผ่าน ตรวจว่า IP และพอร์ตตรงกับแผ่นรหัส Eva Kit อยู่ Wi-Fi วงเดียวกับโน้ตบุ๊ก และรหัสยังไม่หมดอายุ (หมดแล้วกด **สร้างรหัสใหม่** บนแผ่นรหัส)

### แยกค่าจริงจาก Eva ออกจากค่าจำลองของ Scene (ผสมจริง + จำลอง ขั้น A)
- **เป้า:** แยกแถวที่ Eva ส่งจริงออกจากแถวที่ Scene จำลอง

**ทำ:** ตอนงานรวมส่งค่าเข้า Scene อยู่

1) Scene: แผง **ข้อความ MQTT** กดปุ่ม **บอร์ด**
2) Scene: ดูคอลัมน์ **ที่มา** แถวที่เหลือคือค่าที่ Eva ส่งจริง
3) Scene: กดปุ่ม **Scene** แถวที่เหลือคือค่าที่ Scene จำลอง
4) Scene: กดปุ่ม **ทั้งหมด** ให้กลับมาเห็นครบ

<img src="../../slides/img/steps/s05/src-filter.webp" alt="BENTO Scene แผงข้อความ MQTT: เลข 1 ปุ่มบอร์ด · เลข 2 คอลัมน์ที่มา · เลข 3 ปุ่ม Scene · เลข 4 ปุ่มทั้งหมด" width="760">

ในภาพ: เลข 1 ปุ่มบอร์ด · เลข 2 คอลัมน์ที่มา · เลข 3 ปุ่ม Scene · เลข 4 ปุ่มทั้งหมด (ภาพจาก BENTO Scene ของระบบอื่น ปุ่มอยู่ที่เดียวกันทุกระบบ)

- **ผ่านเมื่อ:** บอกได้ว่าแถวไหนค่าจริงจาก Eva และแถวไหน Scene จำลอง
- **อ่านต่อ:** [ผสมจริง + จำลอง](../../tracks/HYBRID_th.md)
- **คาบอื่น:** แถว "ผสมจริง + จำลอง" ในตารางสนามของฉันของทุกคาบชี้กลับมาที่หัวข้อนี้ ดูป้าย **จริง** / **จำลอง** และคอลัมน์ **ที่มา** ก่อนเชื่อค่าบนจอ

### ความสามารถเพิ่มเติม (ไม่บังคับ): ทำเพิ่มถ้าเสร็จเร็ว

<img src="../../slides/img/ex/aiot-s12-03-reconnect-backoff.webp" alt="จอต่อใหม่แบบเว้นช่วง" width="640">

- **เพิ่มเติม A: ต่อใหม่แบบเว้นระยะเมื่อสายหลุด** เปิด [`aiot-s12-03-reconnect-backoff`](https://ide.bentoedge.com/?example=aiot-s12-03-reconnect-backoff) แก้บรรทัด 22–23 `WIFI_SSID` `WIFI_PASS` เป็น Hotspot มือถือของตัวเอง, บรรทัด 26 `USERNAME` เป็น `<ชื่อผู้ใช้>` และบรรทัด 27 `PASSWORD` เป็นรหัสผ่านบนบัตร (ส่วน broker พอร์ต `8886` TLS และ client id ตั้งให้แล้ว) กด **Program to Device** รอป้ายบนซ้ายขึ้น online ปิด Hotspot ราว 30 วินาทีแล้วเปิดใหม่ จบแล้วแก้บรรทัด 23 และบรรทัด 27 กลับเป็นตัวยึดเดิม **ผ่านเมื่อ:** จอแสดงระยะรอ 2000, 4000 แล้ว 8000 ms และกลับเป็นค่าเริ่มต้นทันทีที่ต่อได้

**เพิ่มเติม B: ส่งค่าจากอุปกรณ์ภาคสนามคาบ 3** เปิดลิงก์ [`s03_field_watch.py`](../s03-eva-sense/examples/s03_field_watch.py) กด **Copy raw file** ข้างปุ่ม **Raw** แล้ววางทับทั้งไฟล์ในแท็บ **Python** (Ctrl+A แล้ว Ctrl+V)

1) แก้บรรทัด 21 เป็น `DEVICE_ID = "eva-<เลขโต๊ะ>"`
2) เติมโค้ดนี้ (5 บรรทัด) ใต้บรรทัด 18 `import time, json, ui, lcd, gpio, sensors, mic` (เปลี่ยน `<เลขโต๊ะ>` เป็นของตัวเอง ห้ามซ้ำโต๊ะอื่น):
   ```python
   import mqtt
   mqtt.connect("broker.bentoedge.com", port=8886,
                client_id="bento-esi-eva-<เลขโต๊ะ>",
                username="<ชื่อผู้ใช้>", password="<รหัสผ่านของฉัน>",
                tls=True, keepalive=60)
   ```

3) บรรทัด 175 (ใต้ `# timer 4` หลังเติมโค้ดแล้ว) ลากเลือกเฉพาะข้อความ `print(report_line(level, warn_at, state, acked))` ไม่รวมช่องว่างหน้าบรรทัด แล้ววางทับด้วย:
   ```python
   mqtt.publish("bento/<ชื่อผู้ใช้>/eva-<เลขโต๊ะ>/telemetry",
                report_line(level, warn_at, state, acked))
   ```

4) กด **Program to Device** แล้วดูตัวรับที่ subscribe `bento/<ชื่อผู้ใช้>/#` ไว้ (กิจกรรม 3) จบแล้วแก้รหัสผ่านในบรรทัด `mqtt.connect` กลับเป็น `"<รหัสผ่านของฉัน>"` ทันที

   <img src="../../slides/img/dots/s05/field-watch-state.webp" alt="จอเฝ้าเสียง ช่องสถานะ" width="460">

   ช่อง สถานะ คือค่า state ที่จะส่งขึ้น broker

**ผ่านเมื่อ:** ตัวรับเห็นข้อความทุก 3 วินาที และค่า `state` เปลี่ยนตามเสียง

### ด่านของคาบ (โค้ชติ๊ก)
- [ ] **ด่าน 0** รัน `aiot-s12-04-heartbeat-and-alert` บน Emulator แล้วชี้ได้ว่า beat กับ alert ต่างกันอย่างไร
- [ ] **ด่าน 1** ตัวรับเห็น 10 ข้อความ `count` 1 ถึง 10 จากบอร์ดของตัวเอง และโค้ชเห็นสำเนาบนจอรวม (ไม่มีบอร์ด: ชี้คู่คำสั่งกับคำตอบในแผง **ข้อความ MQTT** ของ Scene ได้)
- [ ] **ด่าน 2** ตารางนับมีเลขสองรอบ และพูดได้ใน 1 ประโยคว่าทำไม `publish()` คืน True แต่ข้อความไม่ถึง

ข้อไหนยังไม่ผ่าน โค้ชเขียน "ไปต่อ 1 ข้อ" ให้หนึ่งบรรทัด แฟ้มหลักฐานของคาบนี้มี 3 ชิ้น: ภาพจอบอร์ด (ปิดชื่อผู้ใช้ด้วยกล่องทึบ) บรรทัดที่แก้ และคำอธิบาย 2 บรรทัดว่าแก้แล้วจอเปลี่ยนอย่างไร

<img src="../../slides/img/dots/s05/gate-beat.webp" alt="จอ heartbeat กับ alert" width="460">

ด่าน 0: ชี้ว่า beat กับ alert นับแยกกัน

### คำศัพท์ 5 คำ
| คำ | ความหมาย |
|---|---|
| broker | ไปรษณีย์กลาง รับข้อความแล้วส่งสำเนาให้ทุกเครื่องที่แจ้งรับ topic นั้นไว้ |
| topic | ที่อยู่ของข้อความ เขียนเป็นชั้น เช่น `bento/<ชื่อผู้ใช้>/telemetry` |
| payload | เนื้อข้อความ ในคอร์สเป็น JSON เล็ก คงที่ มีหน่วย |
| TLS | ท่อปิดผนึก เข้ารหัสทางเดินและตรวจว่าปลายทางเป็นตัวจริง |
| IPC | ทางส่งคำสั่งข้ามแกน Python บน CM33 ฝากคำสั่งวาดให้ CM55 |

### การบ้าน
- **วิดีโอ 3 เรื่อง** (ลิงก์และคำถามอยู่ในสไลด์หน้า "การบ้าน"): MQTT Retained messages ดูแล้วตอบว่าหัวข้อไหนในระบบเราควรตั้ง retain และหัวข้อไหนไม่ควร, MQTT QoS ดูแล้วตอบว่าคำสั่งหยุดปั๊มกับค่าอุณหภูมิทุกวินาทีควรใช้ QoS ระดับไหน, SSL, TLS, HTTPS Explained ดูแล้วตอบว่าบอร์ดเช็กอะไรก่อนเชื่อว่าเป็น broker ตัวจริง
- **วาดต้นไม้ topic ของหน้างานฉัน (สนามของฉัน 10 นาที):** เปิด Scene ระบบของกลุ่ม ทำขั้น 2 ของ [สนามของฉัน](../../tracks/MY_SCENE_th.md) แล้วกดหยุดแผงข้อความ MQTT จด topic วาดเป็นต้นไม้ ชี้ว่า `on_<id ของภารกิจ>()` ใช้ค่าจาก topic ไหน และบอร์ดส่งผลไปที่ `<คำนำหน้า>gateway/status` **ผ่านเมื่อ:** ภาพต้นไม้ topic ที่วงจุดที่ภารกิจใช้ และภาพแท็บภารกิจ

- **คลิปความรู้ 1 เรื่อง:** ตามหัวข้อ 6
- **เลือกทักษะหลัก 1 สาย** (UI/LVGL, Edge AI, เครือข่าย, Modbus) ไว้ลงลึกในสนามของฉันตั้งแต่คาบนี้

## 5. Design Thinking สัปดาห์นี้

ขั้น **Define** ทำเป็นการบ้านในใบงาน `design-thinking/dt-2-define_th.md`: จาก empathy map คาบ 4 เขียน **Point of View** หนึ่งประโยค "[ผู้ใช้] ต้องการ [กริยา] เพราะ [สิ่งที่ได้ยินจากเขาเอง]" และ **How Might We** 3 ข้อ วงกลม 1 ข้อที่จะพาไปคาบ 8 พร้อมเขียนว่าข้อความ MQTT ตัวแรกของระบบนี้จะเป็น topic อะไร payload อะไร ห้ามใส่ชื่อจริงของคนที่สัมภาษณ์ ใช้ตำแหน่งงานแทน

## 6. คลิปประจำสัปดาห์ (ส่งก่อนคาบถัดไป)

**คลิปความรู้** คาบนี้ตั้งอยู่บนหลักของ MQTT คือ topic, publish, subscribe, retained, การยืนยันว่าถึง และ TLS ซึ่งทุกคาบหลังจากนี้ใช้ต่อ

โค้ชสุ่มหัวข้อให้คุณ 1 ข้อจากตารางนี้ แล้วประกาศผลให้ทั้งห้อง รวมคุณ 3–4 คนจะได้หัวข้อเดียวกัน แต่ละคนยกตัวอย่างจากหน้างานของตัวเอง คลิปจึงไม่ซ้ำกัน

| หัวข้อ | อธิบายอะไร | อ่านที่ |
|---|---|---|
| **a1** ตั้งชื่อ topic และ payload JSON | broker ส่งต่อตามชื่อ topic อย่างไร ชื่อแบบ ราก/อุปกรณ์/ชนิด ช่วยอะไร และทำไม payload ควรเล็ก คงที่ มีหน่วย และมีชื่ออุปกรณ์ | สไลด์ "broker ส่งต่อตามชื่อ topic", `aiot-s10-01-topic-design` และ `aiot-s10-02-payload-shape` |
| **a2** publish, subscribe และ retained | ผู้รับได้ข้อความเมื่อไร ทำไมคนที่ subscribe ทีหลังไม่เห็นข้อความเก่า และทำไม retained ใช้กับสถานะได้ แต่ห้ามใช้กับคำสั่ง | พื้นฐานที่ 2 ในใบงานคาบ 1 และแถบทวนคาบ 1 ในสไลด์ "broker ส่งต่อตามชื่อ topic" |
| **a3** ส่งแล้วไม่ได้แปลว่าถึง | ทำไม publish() คืน True แต่ข้อความอาจไม่ถึง QoS 0 สัญญาอะไรกับเรา และทำไมคำสั่งต้องรอคำตอบกลับก่อนเชื่อว่าสำเร็จ | สไลด์ "หัวใจของโค้ด กิจกรรม 4: คำสั่งที่ไม่มีคำตอบ คือคำสั่งที่ยังไม่สำเร็จ" และ `aiot-s10-06-sent-is-not-delivered` |
| **a4** MQTT ซองเปิด กับ MQTTs ท่อปิดผนึก | TLS กันอะไรได้และกันอะไรไม่ได้ และ reTerminal ก่อนกับหลังรุ่น 2.3.3 ต่างกันอย่างไรเรื่อง TLS | สไลด์ "ท่อสองแบบ" กับ "งานรวม ขั้น 5: ตอบสามข้อจากแผนที่พอร์ตของวันนี้" และงานรวมในใบงาน |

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
s05 | กิจกรรม _ | มั่นใจ _/5 | ติด: ____________ | ต่อไป: ____________
```

## 8. ติดขัด?

| อาการ | ลองทำ |
|---|---|
| ต่อ Wi-Fi ไม่ได้ | วงที่ต้อง login ผ่านหน้าเว็บใช้ไม่ได้ ดูกล่องข้อความบนการ์ด Wi-Fi Setting (Authentication Failed คือรหัสผิด) |
| จอนิ่งนานตอนต่อ | `wifi.connect()` บล็อกได้ถึงราว 85 วินาที ป้ายต้องขึ้นก่อนบรรทัดนั้น |
| ต่อ broker ไม่ได้ (ป้ายแดง หรือ `Connection Refused: not authorised`) | สะกด `broker.bentoedge.com` ให้ถูก ชื่อผู้ใช้พิมพ์เล็กมีขีดกลาง (`<ชื่อผู้ใช้>`) รหัสผ่านตรงกับบนบัตร (ถ้ากดขอใหม่ที่ `/me` รหัสบนบัตรใช้ไม่ได้ทันที) ใช้พอร์ต `8886` พร้อม `tls=True` ไม่ใช่ `1883` และ Wi-Fi ต้องออกเน็ตได้ ดูตารางข้อ 7 ใน [ค่าที่ต้องใช้](../../tracks/CLASS_BROKER_th.md) อย่าลองรหัสวนซ้ำ ๆ |
| ต่อได้แต่ข้อความไม่ถึงใคร (ไม่มีข้อผิดพลาด) | topic อยู่นอกพื้นที่ของเรา broker ทิ้งเงียบ ๆ topic ต้องขึ้นต้น `bento/<ชื่อผู้ใช้>/` หรือ `class/<รหัสรุ่น>/<ชื่อผู้ใช้>/` ตรงตัว และห้ามติ๊ก retain |
| ต่อ TLS ไม่ได้ (`TypeError` หรือ `no CA from pairing`) | TLS บนบอร์ดต่อได้เฉพาะ `broker.bentoedge.com` เช็กการสะกดโฮสต์ และเฟิร์มแวร์ Eva Kit ต้อง 1.13.4 ขึ้นไป ถ้าเก่ากว่านั้นอัปเดตเฟิร์มแวร์ หรือใช้ทางสำรองพอร์ต `1884` ตามคำเตือนใน [ค่าที่ต้องใช้](../../tracks/CLASS_BROKER_th.md) |
| `TypeError` ที่ `mqtt.connect` | ใช้ `username=` และ `password=` ไม่ใช่ `user=` |
| เพื่อนกับเราหลุดสลับกันไปมา | `client_id` ซ้ำกัน ตัวอย่างใน IDE ใช้ `<ชื่อผู้ใช้>-board` เมื่อรันสองบอร์ดด้วยบัญชีเดียวกันพร้อมกันต้องให้ client id ต่างกัน ใช้ตัวท้ายสุ่มแบบ [`aiot-s10-04-subscribe-command`](https://ide.bentoedge.com/?example=aiot-s10-04-subscribe-command) หรือใส่เลขโต๊ะ |
| publish แล้วฝั่งรับไม่เห็น | ใส่ `+` หรือ `#` ใน topic ตอน publish หรือ subscribe ผิดชั้น เทียบตัวสะกดทีละชั้น |
| `OSError` ตอน publish | บนบอร์ด ถ้ายังไม่ได้ต่อ publish จะโยน `OSError` ไม่ได้คืน False ให้ดักด้วย `try` |
| ได้คำสั่งแต่ `json.loads` พัง | payload เป็น `bytes` ต้อง `.decode()` ก่อน ข้อความที่ไม่ใช่ JSON ต้องดัก `ValueError` |
| งานรวม: ป้าย "ยังไม่จับคู่กับ Scene" | ทำขั้นจับคู่ก่อน แล้วรันไฟล์ใหม่ · Scene ต้องเปิดระบบตรงกับไฟล์ที่รัน |
| ต่อ TLS ไม่ได้ และ TERMINAL ขึ้น `tls: this Scene needs a client certificate; run mqtt.enrol() first` | Scene เปิดโหมด mTLS อยู่ บอร์ดต้องมีใบรับรองของตัวเองก่อน ทำขั้น `mqtt.enrol()` ในความสามารถเพิ่มเติมของคาบ 14 พร้อมผู้สอน หรือเปลี่ยนโหมดกลับเป็น TLS ฝั่งโบรกเกอร์ (ไฟล์ของคอร์สจับ error นี้ไว้และขึ้นแค่ "ต่อ TLS ไม่ได้" จึงต้องดูข้อความเต็มที่ TERMINAL) |
| งานรวม: ต่อ TLS ได้แต่หลุดทุกครั้งที่ส่ง | หัวข้ออยู่นอกพื้นที่ของบอร์ด ต้องขึ้นต้นด้วย `<คำนำหน้า>dev/<ชื่อที่จับคู่>/` และ `DESK` ต้องตรงกับชื่อที่จับคู่ |
| งานรวม: "ต่อ TLS ไม่ได้" | ดูว่าโหมด TLS ของ Scene ยังเปิดอยู่ไหม และจับคู่หลังเปิด TLS หรือเปล่า (ถ้าจอขึ้น "จับคู่ตอน TLS ปิด" แปลว่าต้องจับคู่ใหม่) ถ้าเฟิร์มแวร์รุ่นเก่าไม่รับ `tls=` ให้แจ้งโค้ช |
| อยากใช้ TLS บน reTerminal | reTerminal ก่อน 2.3.3 ทำไม่ได้ ใช้ MQTT ธรรมดาในวง LAN ปิดของ Scene ส่วน 2.3.3 ขึ้นไปให้จับคู่กับ Scene ก่อน แล้ว `mqtt.connect()` ต่อพอร์ต TLS ด้วย CA ที่ได้ตอนจับคู่เอง (ใช้ IP ตามที่ Scene ให้ ตรงตัว) |
| การ์ด Wi-Fi ขึ้น Authentication Failed หรือ Network Not Found | Authentication Failed คือรหัสผิด Network Not Found คืออยู่นอกระยะของวง |
| เช็กด้วย `wifi.ip()` แล้วได้ผลว่าต่อแล้วทั้งที่ยังไม่ต่อ | ตอนยังไม่ต่อ `wifi.ip()` คืน `"0.0.0.0"` ซึ่ง `if` ถือว่าจริง ต้องเทียบค่าเอง |
| ใช้จอรวมของโค้ชเป็นตัวรับ | จอรวมดูข้อความใต้ `class/<รหัสรุ่น>/` ได้อย่างเดียว กิจกรรม 4 ต้องส่งคำสั่งเองไปที่ `bento/<ชื่อผู้ใช้>/command` (topic ที่ `aiot-s10-04-subscribe-command` ฟังอยู่) ด้วย MQTT Explorer หรือ `mosquitto_pub` |
| dashboard วาดกราฟจาก payload ไม่ได้ | ตัวเลขต้องเป็นตัวเลข ถ้าส่ง `"25.5"` เป็นสตริง dashboard จะวาดกราฟไม่ได้ |
| ตัวรับเห็นไม่ครบ 10 ข้อความ ขาดช่วงแรก | ไฟล์ส่ง 10 ข้อความ ห่างกัน 2 วินาทีแล้วจบ เปิดตัวรับค้างไว้ก่อน แล้วกด Program to Device ใหม่ |
| บอร์ดไม่เห็นบางคำสั่ง | บัฟเฟอร์มีช่องเดียว ต้องเรียก `get_message()` ถี่ ๆ อย่า sleep นาน |
| รอบถูกรบกวนได้ผลต่างเป็น 0 | ปิด Hotspot ช้าเกินไป ทำรอบนี้ใหม่ แล้วปิดตอนเลขซ้ายถึงราว 10 |
| งานรวม: Eva Kit เฟิร์มแวร์เก่ากว่า 1.13.2 หรือแผ่นรหัสมีกรอบเตือนเรื่องเฟิร์มแวร์ | รุ่นเก่ากว่า 1.13.2 ต่อ MQTT ไม่ได้ตอนโหมด TLS ของโบรกเกอร์เปิดอยู่ อัปเดตเฟิร์มแวร์ก่อนแล้วจึงจับคู่ กรอบเตือนบนแผ่นรหัสบอกว่าบอร์ดที่เก่ากว่า Eva 1.13.2, Dev Kit 2.8.5 หรือ reTerminal 2.3.3 ต้องอัปเดตก่อนจับคู่ |
| งานรวม: บอร์ดเคยจับคู่ตอน Scene เปิดโหมด TLS ด้วยเฟิร์มแวร์ก่อน 1.13.2 | บอร์ดที่จับคู่ไว้แล้วใช้ต่อได้ แต่รหัสของบอร์ดอาจเคยวิ่งทางพอร์ตที่ไม่เข้ารหัส หลังอัปเดตเป็น 1.13.2 ให้ถอนสิทธิ์บอร์ดนั้นแล้วจับคู่ใหม่เพื่อได้รหัสชุดใหม่ (ขั้นตอนในคาบ 11 กิจกรรม 2) |
| งานรวม: บอร์ดที่ยังไม่จับคู่ต่อพอร์ต TLS ไม่ได้ | CA มากับการจับคู่ ทำขั้นจับคู่ก่อน |
| งานรวม: จอขึ้น "จับคู่ตอน TLS ปิด" | จับคู่ก่อนเปิด TLS ให้เปิดโหมด TLS ก่อน แล้วถอนสิทธิ์และจับคู่ใหม่ |
| งานรวม: ไม่แน่ใจว่าคัดลอกอะไรมาใส่บรรทัด 37 | ไฟล์นี้ใช้แค่ IP กดไอคอนคัดลอกข้าง IP ไม่ใช่กล่องโค้ด 5 บรรทัด |
| งานรวม: ลองทุกข้อแล้วบอร์ดยังต่อ TLS ไม่ได้ | จดข้อความบนจอ Eva Kit และที่ TERMINAL แล้วเรียกโค้ช |
