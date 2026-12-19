# แผนที่สายอุตสาหกรรม (Industry Tracks)

ช่วงที่ 2 ของคอร์ส (คาบ 9–15) ทุกคนเลือก **สายอุตสาหกรรม 1 สาย** แล้วสร้าง MVP ของสายนั้น ไม่ต้องกังวลว่าจะเลือกผิด ให้เริ่มจากหน้างานที่เราอยากรู้จักจริง ๆ ส่วนเรื่องว่าใช้ตัวอย่างไหนบนบอร์ดไหน ตารางข้างล่างช่วยบอกไว้แล้ว

หน้านี้บอกว่าแต่ละสายใช้ชุดระบบ (pack) ไหนใน BENTO Scene ใช้ตัวอย่าง Smart HMI ตัวไหนบนบอร์ดไหน มี Edge AI และ Modbus ให้ใช้ไหม และมีหลุมอะไรที่ต้องเลี่ยง

> ทุก id เป็นลิงก์ กดแล้ว BENTO IDE ขึ้นหน้าต่างตัวอย่าง ให้กด **Open in Python** (บางตัวค้นในช่องค้นหาไม่เจอ แต่เปิดผ่านลิงก์ได้เสมอ)

## 1. เลือกสายอย่างไร

| ถ้าอยากทำงานเป็น… | สายที่เหมาะ |
|---|---|
| วิศวกรระบบอัตโนมัติ, วิศวกรซ่อมบำรุง, วิศวกร OT ในนิคมอุตสาหกรรม | [สาย 1 · โรงงานและเครื่องจักร](#สาย-1--โรงงานและเครื่องจักร) |
| วิศวกร AgriTech, ผู้ทำระบบฟาร์มอัจฉริยะ, ธุรกิจเกษตรของครอบครัว | [สาย 2 · ฟาร์มและเพาะเลี้ยงสัตว์น้ำ](#สาย-2--ฟาร์มและเพาะเลี้ยงสัตว์น้ำ) |
| วิศวกรอุปกรณ์การแพทย์, HealthTech, ระบบดูแลผู้สูงอายุ | [สาย 3 · ดูแลผู้สูงอายุและสุขภาพ](#สาย-3--ดูแลผู้สูงอายุและสุขภาพ) |
| วิศวกรอาคาร, พลังงาน, Smart City, ผู้ดูแลศูนย์ข้อมูล | [สาย 4 · อาคาร พลังงาน เมือง สิ่งแวดล้อม ศูนย์ข้อมูล](#สาย-4--อาคาร-พลังงาน-เมือง-สิ่งแวดล้อม-ศูนย์ข้อมูล) |
| วิศวกรระบบคลังสินค้า, ระบบรักษาความปลอดภัย, ระบบหน้าร้านและตู้สั่งงาน | [สาย 5 · โลจิสติกส์ ความปลอดภัย หน้าร้าน ปั๊มน้ำมัน](#สาย-5--โลจิสติกส์-ความปลอดภัย-หน้าร้าน-ปั๊มน้ำมัน) |
| ยังไม่แน่ใจ หรืออยากได้หน้างานอื่น | ดู [ชุดระบบอื่น](#6-ชุดระบบอื่น-other-packs) แล้วคุยกับโค้ช |

**กติกาการเลือก**

- ยังไม่แน่ใจเรื่องอาชีพก็ไม่เป็นไร ให้เลือกหน้างานที่ **อยากคุยกับคนทำงานจริง** มากที่สุด เพราะ Design Thinking ต้องไปฟังคนหน้างาน
- **เปลี่ยนสายได้จนจบคาบ 9** หลังจากนั้นอยู่สายเดิม เพราะคาบ 10–11 ต้องทำภารกิจและต่อ IoT App ของตัวเองเข้าชุดระบบนั้น
- นั่งรวมเป็น "กลุ่มสาย" กับเพื่อนสายเดียวกันได้ แต่ MVP และการอธิบายเป็นงานรายคน คนสายเดียวกันต้องแก้ปัญหาคนละเรื่อง เพราะวันสาธิตแต่ละคนต้องอธิบายงานของตัวเองได้ทุกชิ้น
- ทุกสายใช้อุปกรณ์ 4 ชิ้นเหมือนกัน: <span>BENTO Scene บนโน้ตบุ๊ก</span> เป็นหน้างานจำลอง, <span>reTerminal</span> เป็นจอ HMI / gateway, <span>Eva Kit</span> เป็นอุปกรณ์หน้างาน และ <span>Mobile App</span> เป็นฝั่งผู้จัดการ

## 2. วิธีอ่านตาราง

- **PREFIX** คือคำนำหน้าของ topic ของชุดระบบ เช่น `industry/` บรรทัด `PREFIX = "industry/"` ที่หัวโปรแกรม Smart HMI ต้องตรงกับชุดระบบที่เปิดใน Scene
- **id เต็ม** ของ Smart HMI ที่ต่อ Scene คือ `hmi-<ชื่อ>-scene-basic` / `-mid` / `-pro` เช่น [`hmi-industry-scene-basic`](https://ide.bentoedge.com/?example=hmi-industry-scene-basic)
- คอลัมน์ **Eva**: "ได้" คือเปิดบน Eva Kit ได้ "ไม่ได้" คือ IDE ไม่ให้เปิดบน Eva Kit ให้ใช้บน reTerminal แทน
- คอลัมน์ **reT**: "ได้" คือรันบน reTerminal ได้ (ทุกแถวของ Scene ระบุว่ารองรับ reTerminal 853x480) แถว Edge AI (`hmi-ai-*`) ไม่มีบน reTerminal
- แถวระดับ "reTerminal" ทำมาสำหรับ reTerminal อย่างเดียว คอลัมน์ Eva จึงเขียนว่า "เฉพาะ reTerminal"
- คำว่า **"มีปัญหา"** ในตาราง คือมีปัญหาที่รู้แล้วในรุ่นนี้ อย่าใช้เป็นกิจกรรมบังคับ ให้ใช้ทางเลือกที่บอกไว้แทน
- **คอร์สนี้ให้ reTerminal เป็นผู้อ่าน PLC ทาง Modbus TCP** ต้องต่อพอร์ต Modbus ที่แผงต่อบอร์ดของ Scene แสดง (บรรทัด `PLC_PORT` ในกล่อง 5 บรรทัด เช่น 5020 ไม่ใช่ 502) และทั้งสองบอร์ดเป็น server ไม่ได้ (Eva Kit ก็มี `modbus` แบบผู้ถาม แต่คอร์สนี้ให้ reTerminal อ่าน)
- Edge AI แทบทุกแถว **ทดสอบใน Emulator เท่านั้น ยังไม่ได้ทดสอบบนบอร์ดจริง** (เขียนไว้ที่หัวไฟล์) ให้ถือว่า "ต้องลองบนบอร์ดก่อนใช้ใน MVP"

> **ก่อนใช้ Modbus กับ reTerminal:** บน Scene ที่ติดตั้งใหม่ เซิร์ฟเวอร์ Modbus ของแต่ละระบบปิดอยู่ และแผงรีจิสเตอร์ PLC ว่าง
> เปิดที่ **ตั้งค่า** › **การเชื่อมต่อ** › **ความปลอดภัย** › เลื่อนลงถึง **การเข้าถึง Modbus** › ช่อง **ระบบ** เลือกระบบของเรา › เปิดสวิตช์ **เปิดเซิร์ฟเวอร์ Modbus ของระบบนี้** › ช่อง **เพิ่มที่อยู่** ใส่ IP ของ reTerminal → **เพิ่ม** → ใส่รหัสลับของเจ้าของ → **ยืนยัน** › กด ✕
> ภาพทีละขั้น: [เปิดเซิร์ฟเวอร์ Modbus ทีละคลิก](../sessions/s10-scene-missions/README.md#modbus-on)
> เปิดแล้วต้องคัดลอก 5 บรรทัดจากแผงต่อบอร์ดใหม่ (ก่อนเปิด กล่องให้ `PLC_PORT = 0`) ขั้นเต็มอยู่ใน [คาบ 10](../sessions/s10-scene-missions/README.md) เตรียมสนาม

---

## สาย 1 · โรงงานและเครื่องจักร

**หน้างาน:** สายบรรจุขวด PET, ส่วนเครื่องจักร (เครื่องอัดไฮดรอลิก 100 ตัน, CNC), ห้องเก็บเครื่องมือช่าง

| ชุดระบบ (PREFIX) | ระดับ | id | Eva | reT | หมายเหตุ |
|---|---|---|---|---|---|
| สายบรรจุขวด PET (`industry/`) | พื้นฐาน | [`hmi-industry-scene-basic`](https://ide.bentoedge.com/?example=hmi-industry-scene-basic) | ตัวกรองบอร์ด Eva ไม่แสดงตัวนี้ ใช้ Dev Kit หรือ reTerminal | ได้ | MQTT อย่างเดียว เริ่มที่นี่ |
| | กลาง | [`hmi-industry-scene-mid`](https://ide.bentoedge.com/?example=hmi-industry-scene-mid) | ไม่ได้ | ได้ (มีปัญหา) | ไม่ส่งอะไรเลยจนกว่าทุก topic จะมาครบ (รวม `industry/ai/last`) |
| | ขั้นสูง | [`hmi-industry-scene-pro`](https://ide.bentoedge.com/?example=hmi-industry-scene-pro) | ไม่ได้ | ได้ | Modbus, จอห้องควบคุม ISA-101 |
| | reTerminal | [`hmi-industry-3level-reterminal`](https://ide.bentoedge.com/?example=hmi-industry-3level-reterminal) | เฉพาะ reTerminal | ได้ | Modbus, จอ 3 ระดับ เต็มจอ 853x480 |
| ส่วนเครื่องจักร (`machine_control/`) | พื้นฐาน | [`hmi-machine-control-scene-basic`](https://ide.bentoedge.com/?example=hmi-machine-control-scene-basic) | ได้ | ได้ | จอเครื่องอัด |
| | กลาง | [`hmi-machine-control-scene-mid`](https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid) | ไม่ได้ | ได้ | Modbus อ่านอย่างเดียว, ใบสั่งผลิต |
| | ขั้นสูง | [`hmi-machine-control-scene-pro`](https://ide.bentoedge.com/?example=hmi-machine-control-scene-pro) | ไม่ได้ | ได้ | Modbus |
| ห้องเครื่องมือช่าง (`power_tools/`) | พื้นฐาน / กลาง / ขั้นสูง | [`hmi-power-tools-scene-basic`](https://ide.bentoedge.com/?example=hmi-power-tools-scene-basic) · `-mid` · `-pro` | ได้ | ได้ | ทุกระดับใช้บน Eva ได้ |

- **Smart HMI อื่นของสายนี้:** [`hmi-industry-predictive`](https://ide.bentoedge.com/?example=hmi-industry-predictive), [`hmi-machine-control-cnc`](https://ide.bentoedge.com/?example=hmi-machine-control-cnc) (Eva ได้), [`hmi-industry-line`](https://ide.bentoedge.com/?example=hmi-industry-line), [`hmi-industry-automation`](https://ide.bentoedge.com/?example=hmi-industry-automation), [`hmi-industry-oee`](https://ide.bentoedge.com/?example=hmi-industry-oee), [`hmi-machine-control-press`](https://ide.bentoedge.com/?example=hmi-machine-control-press) (ใช้ Modbus · คอร์สนี้รันบน reTerminal)
- **Edge AI บน Eva:** [`hmi-ai-machine-vibration`](https://ide.bentoedge.com/?example=hmi-ai-machine-vibration) ใช้โมเดล Anomalous Vibration จาก Local Edge AI Store (https://edgeai-store.tesaiot.dev) ต้องติดตั้งลงบอร์ดก่อน (PREFIX `industry/`)
  - ถ้าจะใช้กฎธรรมดาแทน: [`aiot-s07-01-imu-vibration-monitor`](https://ide.bentoedge.com/?example=aiot-s07-01-imu-vibration-monitor&board=ifx.psoc_edge_e84.eval_epc2), [`aiot-s07-02-fft64-two-tones`](https://ide.bentoedge.com/?example=aiot-s07-02-fft64-two-tones)
- **Modbus บน reTerminal:** มี ใช้ได้กับ [`hmi-machine-control-scene-mid`](https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid), [`hmi-machine-control-scene-pro`](https://ide.bentoedge.com/?example=hmi-machine-control-scene-pro), [`hmi-industry-scene-pro`](https://ide.bentoedge.com/?example=hmi-industry-scene-pro), [`hmi-industry-3level-reterminal`](https://ide.bentoedge.com/?example=hmi-industry-3level-reterminal)
  - ฝึกพื้นฐานก่อนด้วย [`modbus-motor-faceplate`](https://ide.bentoedge.com/?example=modbus-motor-faceplate), [`modbus-line-overview`](https://ide.bentoedge.com/?example=modbus-line-overview), [`modbus-register-browser`](https://ide.bentoedge.com/?example=modbus-register-browser)
- **หลุมที่ต้องเลี่ยง:**
  - [`hmi-industry-scene-mid`](https://ide.bentoedge.com/?example=hmi-industry-scene-mid) เงียบจนกว่าทุก topic จะมา ให้ใช้ [`hmi-industry-scene-basic`](https://ide.bentoedge.com/?example=hmi-industry-scene-basic) หรือ [`hmi-machine-control-scene-mid`](https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid) (ภารกิจ "ม่านแสงถูกบัง เครื่องอัดต้องหยุด") แทน
  - **ปุ่มหยุดฉุกเฉินต้องเป็นปุ่มจริงที่เครื่อง ห้ามย้ายมาเป็นปุ่มบนจอ** และข้อความจากเครือข่ายต้องไม่ทำให้เครื่องเคลื่อนที่เอง (เขียนไว้ในหัวไฟล์ของตัวอย่าง)

**เมล็ดไอเดีย MVP**

1. **โรงงานฉีดพลาสติก SME ในนิคม:** เครื่องหยุดบ่อยแต่ไม่มีใครจดว่าหยุดเพราะอะไร หัวหน้ากะรู้ตอนส่งยอดไม่ครบ
   - แนวทาง: Eva ติดตัวเครื่องวัดการสั่น, reTerminal หน้าเครื่องให้คนคุมกดเลือกเหตุหยุด, มือถือหัวหน้ากะเห็นเวลาหยุดรวมต่อกะ
2. **โรงบรรจุน้ำดื่มชุมชน:** ฉลากขาดและฝาไม่แน่นเจอตอนลูกค้าคืนของ
   - แนวทาง: reTerminal นับขวดเสียต่อชั่วโมงจาก Scene, Eva ที่สายพานจับการสั่นผิดปกติของมอเตอร์, มือถือเจ้าของโรงเห็น OEE แบบ "ไม่ทราบ" เมื่อข้อมูลหาย ไม่ใช่ 0
3. **อู่ซ่อมรถหรือไซต์ก่อสร้าง:** เครื่องมือหายตอนเลิกงาน แบตร้อนตอนชาร์จ
   - แนวทาง: ชุด `power_tools/` ตรวจคืนเครื่องมือ, Eva วัดอุณหภูมิที่ผนังชาร์จ, มือถือหัวหน้าช่างได้รายการที่ยังไม่คืน

---

## สาย 2 · ฟาร์มและเพาะเลี้ยงสัตว์น้ำ

**หน้างาน:** ฟาร์มผัก (ดิน ถังน้ำ ปั๊ม PLC), โรงผลิตน้ำประปา, บ่อปลา โรงเรือน ไฮโดรโปนิกส์

| ชุดระบบ (PREFIX) | ระดับ | id | Eva | reT | หมายเหตุ |
|---|---|---|---|---|---|
| ฟาร์มผัก (`farm/`) | พื้นฐาน | [`hmi-farm-scene-basic`](https://ide.bentoedge.com/?example=hmi-farm-scene-basic) | ไม่ได้ | ได้ | จอเดียว ดูดิน ถังน้ำ อากาศ สั่งรดน้ำ |
| | กลาง | [`hmi-farm-scene-mid`](https://ide.bentoedge.com/?example=hmi-farm-scene-mid) | ไม่ได้ | ได้ | Modbus, กฎรดน้ำ |
| | ขั้นสูง | [`hmi-farm-scene-pro`](https://ide.bentoedge.com/?example=hmi-farm-scene-pro) | ไม่ได้ | ได้ | Modbus, ห้องควบคุมฟาร์ม ISA-101 |
| | reTerminal | [`hmi-farm-3level-reterminal`](https://ide.bentoedge.com/?example=hmi-farm-3level-reterminal) | เฉพาะ reTerminal | ได้ | Modbus, จอ 3 ระดับ |
| โรงผลิตน้ำประปา (`water/`) | พื้นฐาน / กลาง | [`hmi-water-supply-scene-basic`](https://ide.bentoedge.com/?example=hmi-water-supply-scene-basic) · `-mid` | ได้ | ได้ | จอผู้ควบคุมกะกลางคืน |

- **Smart HMI ของ `farm/` ไม่มีบน Eva ทุกระดับ** ให้ reTerminal รันจอฟาร์ม ส่วน Eva เป็นอุปกรณ์หน้างานที่ส่งค่าเข้ามาทาง MQTT
- **Smart HMI อื่นของสายนี้ (Eva ได้):** [`hmi-farm-soil`](https://ide.bentoedge.com/?example=hmi-farm-soil), [`hmi-farm-greenhouse`](https://ide.bentoedge.com/?example=hmi-farm-greenhouse), [`hmi-farm-hydroponics`](https://ide.bentoedge.com/?example=hmi-farm-hydroponics), [`hmi-farm-fish-pond`](https://ide.bentoedge.com/?example=hmi-farm-fish-pond)
- **Edge AI บน Eva:** ไม่มีแถว AI ของฟาร์มโดยตรง ถ้าจะฟังเสียงปั๊มหรือเครื่องตีน้ำ ใช้ [`hmi-ai-machine-vibration`](https://ide.bentoedge.com/?example=hmi-ai-machine-vibration) (ต้นไฟล์มีบรรทัด `PREFIX = "industry/"` แก้เป็น `"farm/"` หรือวางกล่อง 5 บรรทัดจาก Scene ของระบบฟาร์ม ซึ่งมี PREFIX มาให้)
  - ถ้าจะใช้กฎแทน: [`aiot-s07-01-imu-vibration-monitor`](https://ide.bentoedge.com/?example=aiot-s07-01-imu-vibration-monitor&board=ifx.psoc_edge_e84.eval_epc2), [`aiot-s08-02-mic-sound-level-meter`](https://ide.bentoedge.com/?example=aiot-s08-02-mic-sound-level-meter)
  - ตัวอย่างที่ครบวง วัด-ตัดสิน-สั่ง-รายงาน: [`aiot-s12-06-sense-decide-act-report`](https://ide.bentoedge.com/?example=aiot-s12-06-sense-decide-act-report&board=ifx.psoc_edge_e84.eval_epc2)
- **Modbus บน reTerminal:** มี ใช้ได้กับ [`hmi-farm-scene-mid`](https://ide.bentoedge.com/?example=hmi-farm-scene-mid), [`hmi-farm-scene-pro`](https://ide.bentoedge.com/?example=hmi-farm-scene-pro), [`hmi-farm-3level-reterminal`](https://ide.bentoedge.com/?example=hmi-farm-3level-reterminal) ฝึกพื้นฐานก่อนด้วย [`modbus-tank-pump`](https://ide.bentoedge.com/?example=modbus-tank-pump)
- **หลุมที่ต้องเลี่ยง:**
  - ภารกิจ `fail_safe_soil` (เซนเซอร์ดินเงียบต้องหยุดรดน้ำ) ยังไม่ยืนยันบนบอร์ดจริง ใช้เป็นความสามารถเพิ่มเติมได้ ห้ามใช้เป็นกิจกรรมบังคับ กิจกรรมบังคับให้ใช้ภารกิจ "PLC ไม่ตอบ ต้องเตือน" ของ [`hmi-farm-scene-pro`](https://ide.bentoedge.com/?example=hmi-farm-scene-pro)
  - Eva ไม่มีเซนเซอร์ออกซิเจนละลายน้ำหรือ pH ใช้ลูกบิดหรือค่าจำลองแทนได้ **แต่ต้องบอกผู้ชมว่าเป็นค่าจำลอง**

**เมล็ดไอเดีย MVP**

1. **บ่อกุ้งขาวภาคตะวันออก:** ออกซิเจนในบ่อตกตอนตีสาม เครื่องตีน้ำดับไม่มีใครรู้ กุ้งตายทั้งบ่อ
   - แนวทาง: Eva ฟังการสั่นของเครื่องตีน้ำ, reTerminal ที่โรงเก็บของโชว์สถานะทุกบ่อ, มือถือเจ้าของบ่อปลุกเมื่อเครื่องเงียบเกิน 2 นาที
2. **โรงเรือนเมล่อนหรือผักสลัด:** ปั๊มน้ำหมุนเวียนค้าง หรือรดน้ำตอนเซนเซอร์ดินเสีย
   - แนวทาง: reTerminal อ่านปั๊มจาก PLC ทาง Modbus และไม่ยอมรดถ้าข้อมูลดินหาย, Eva วัดอากาศในโรงเรือน, มือถือเห็นความชื้นดินและเวลาที่รดล่าสุด (สั่งรดที่ reTerminal หน้างาน แอปส่งแค่คำสั่งรับทราบ)
3. **โรงสูบน้ำประปาหมู่บ้าน:** คนเวรกลางคืนคนเดียวดูหลายจุด
   - แนวทาง: ชุด `water/` แสดงถังและปั๊ม, Eva ที่ปั๊มวัดการสั่น, มือถือผู้ใหญ่บ้านเห็นว่าน้ำพอถึงเช้าไหม

---

## สาย 3 · ดูแลผู้สูงอายุและสุขภาพ

**หน้างาน:** บ้านพักผู้สูงอายุ, หอผู้ป่วย, ICU 8 เตียง, คลินิก CPAP

| ชุดระบบ (PREFIX) | ระดับ | id | Eva | reT | หมายเหตุ |
|---|---|---|---|---|---|
| บ้านพักผู้สูงอายุ (`elder/`) | พื้นฐาน / กลาง | [`hmi-elder-care-scene-basic`](https://ide.bentoedge.com/?example=hmi-elder-care-scene-basic) · `-mid` | ได้ | ได้ | จอเคาน์เตอร์ผู้ดูแล เริ่มที่นี่ |
| หอผู้ป่วย (`healthcare/`) | พื้นฐาน | [`hmi-healthcare-scene-basic`](https://ide.bentoedge.com/?example=hmi-healthcare-scene-basic) | ไม่ได้ | ได้ | |
| | กลาง | [`hmi-healthcare-scene-mid`](https://ide.bentoedge.com/?example=hmi-healthcare-scene-mid) | ได้ | ได้ | เกจตู้เย็นยา, เตือน SpO2 สองระดับ |
| | ขั้นสูง | [`hmi-healthcare-scene-pro`](https://ide.bentoedge.com/?example=hmi-healthcare-scene-pro) | ไม่ได้ | ได้ | จอสถานีพยาบาล ISA-101 |
| ICU 8 เตียง (`medical_devices/`) | พื้นฐาน / กลาง | [`hmi-medical-devices-scene-basic`](https://ide.bentoedge.com/?example=hmi-medical-devices-scene-basic) · `-mid` | ได้ | ได้ | |
| | ขั้นสูง | [`hmi-medical-devices-scene-pro`](https://ide.bentoedge.com/?example=hmi-medical-devices-scene-pro) | ไม่ได้ | ได้ | |
| คลินิก CPAP (`cpap/`) | พื้นฐาน / กลาง / ขั้นสูง | [`hmi-cpap-scene-basic`](https://ide.bentoedge.com/?example=hmi-cpap-scene-basic) · `-mid` · `-pro` | ได้ | ได้ | |

- **Smart HMI อื่นของสายนี้ (Eva ได้):** [`hmi-healthcare-vitals`](https://ide.bentoedge.com/?example=hmi-healthcare-vitals), [`hmi-healthcare-infusion`](https://ide.bentoedge.com/?example=hmi-healthcare-infusion), [`hmi-healthcare-medication`](https://ide.bentoedge.com/?example=hmi-healthcare-medication), [`hmi-healthcare-nurse-call`](https://ide.bentoedge.com/?example=hmi-healthcare-nurse-call)
- **Edge AI บน Eva (PREFIX `healthcare/`):** [`hmi-ai-cough-monitor`](https://ide.bentoedge.com/?example=hmi-ai-cough-monitor) (โมเดล Cough Detection จากไมค์), [`hmi-ai-activity-timeline`](https://ide.bentoedge.com/?example=hmi-ai-activity-timeline) (โมเดล HumanActivity จาก IMU), [`hmi-ai-fall-watch`](https://ide.bentoedge.com/?example=hmi-ai-fall-watch) (มีปัญหา ดูหลุมด้านล่าง) และจากชุด `living/` คือ [`hmi-ai-baby-cry-watch`](https://ide.bentoedge.com/?example=hmi-ai-baby-cry-watch)
- **Modbus บน reTerminal:** ไม่มีแถว Scene ของสายนี้ที่ใช้ Modbus สายนี้ใช้ MQTT และการเตือนที่ต้องกดรับทราบ
- **หลุมที่ต้องเลี่ยง:**
  - [`hmi-ai-fall-watch`](https://ide.bentoedge.com/?example=hmi-ai-fall-watch) ยังไม่ยืนยันโมเดล และหัวไฟล์บอกเองว่า Emulator ยังไม่มีโมเดลนี้ **ใช้เป็นจออย่างเดียว** ส่วนการจับล้มให้ใช้ [`aiot-s06-02-imu-fall-detection`](https://ide.bentoedge.com/?example=aiot-s06-02-imu-fall-detection) (กฎธรรมดาจาก IMU) แทน
  - ทุกตัวอย่างของสายนี้ **เป็นงานสาธิต ไม่ใช่อุปกรณ์การแพทย์ ไม่วินิจฉัยโรค** ต้องพูดประโยคนี้ในวันสาธิต
  - เสียงดิบจากไมค์ต้องไม่ออกจากบอร์ด ส่งเฉพาะชื่อคลาสกับคะแนน

**เมล็ดไอเดีย MVP**

1. **บ้านพักผู้สูงอายุเวรดึก:** ผู้ดูแลหนึ่งคนดูหลายห้อง ผู้สูงอายุลุกเดินเข้าห้องน้ำแล้วล้มโดยไม่มีใครเห็น
   - แนวทาง: Eva ติดตัวหรือข้างเตียงจับการล้มแบบกฎ, reTerminal ที่เคาน์เตอร์เรียงเตือนตามความเร่งด่วนและต้องกดรับทราบ, มือถือพยาบาลหัวหน้าเวรเห็นว่าใครรับเรื่องแล้ว
2. **ตู้เย็นวัคซีนของ รพ.สต.:** ไฟดับกลางคืนแล้วอุณหภูมิเกิน 8 °C ไม่มีใครรู้ วัคซีนเสียทั้งตู้
   - แนวทาง: Eva วัดอุณหภูมิในตู้, reTerminal แสดงกราฟและเวลาที่เกิน, มือถือเจ้าหน้าที่ได้เตือนพร้อมระยะเวลา
3. **ผู้ป่วยใช้เครื่อง CPAP ที่บ้าน:** ใช้ไม่ครบชั่วโมงหรือหน้ากากรั่วโดยไม่รู้ตัว
   - แนวทาง: ชุด `cpap/` นับชั่วโมงต่อคืน, Eva ฟังเสียงไอตอนกลางคืน (ไม่ส่งเสียงออก), มือถือญาติเห็นสรุปตอนเช้า

---

## สาย 4 · อาคาร พลังงาน เมือง สิ่งแวดล้อม ศูนย์ข้อมูล

**หน้างาน:** สำนักงานชั้น 7, บ้านโซลาร์, ศูนย์ปฏิบัติการเมือง, คลองแสนแสบ (น้ำและฝุ่น), ศูนย์ข้อมูล, อากาศกรุงเทพฯ

| ชุดระบบ (PREFIX) | ระดับ | id | Eva | reT | หมายเหตุ |
|---|---|---|---|---|---|
| อาคาร (`building/`) | พื้นฐาน | [`hmi-building-scene-basic`](https://ide.bentoedge.com/?example=hmi-building-scene-basic) | ได้ | ได้ | |
| | กลาง | [`hmi-building-scene-mid`](https://ide.bentoedge.com/?example=hmi-building-scene-mid) | ได้ | ได้ (มีปัญหา) | ภารกิจ `co2_dcv` ผ่านไม่ได้ตามที่เขียน |
| | ขั้นสูง | [`hmi-building-scene-pro`](https://ide.bentoedge.com/?example=hmi-building-scene-pro) | ได้ | ได้ | |
| | reTerminal | [`hmi-building-3level-reterminal`](https://ide.bentoedge.com/?example=hmi-building-3level-reterminal) | เฉพาะ reTerminal | ได้ | จอ 3 ระดับ เต็มจอ |
| บ้านโซลาร์ (`energy/`) | พื้นฐาน | [`hmi-energy-scene-basic`](https://ide.bentoedge.com/?example=hmi-energy-scene-basic) | ได้ | ได้ | |
| | กลาง | [`hmi-energy-scene-mid`](https://ide.bentoedge.com/?example=hmi-energy-scene-mid) | ได้ | ได้ (มีปัญหา) | ภารกิจ `tou_dispatch` ผ่านไม่ได้ตามที่เขียน |
| | ขั้นสูง | [`hmi-energy-scene-pro`](https://ide.bentoedge.com/?example=hmi-energy-scene-pro) | ได้ | ได้ | |
| ศูนย์ปฏิบัติการเมือง (`city/`) | พื้นฐาน / กลาง | [`hmi-city-ops-scene-basic`](https://ide.bentoedge.com/?example=hmi-city-ops-scene-basic) · `-mid` | ได้ | ได้ | |
| คลองแสนแสบ (`environment/`) | พื้นฐาน / กลาง | [`hmi-environment-scene-basic`](https://ide.bentoedge.com/?example=hmi-environment-scene-basic) · `-mid` | ได้ | ได้ | |
| | ขั้นสูง | [`hmi-environment-scene-pro`](https://ide.bentoedge.com/?example=hmi-environment-scene-pro) | ไม่ได้ | ได้ | ภารกิจเตือนน้ำท่วม |
| ศูนย์ข้อมูล (`dc/`) | พื้นฐาน / กลาง | [`hmi-datacenter-scene-basic`](https://ide.bentoedge.com/?example=hmi-datacenter-scene-basic) · `-mid` | ได้ | ได้ | |
| อากาศกรุงเทพฯ (`weather/`) | พื้นฐาน | [`hmi-weather-scene-basic`](https://ide.bentoedge.com/?example=hmi-weather-scene-basic) | ได้ | ได้ (มีปัญหา) | รายงานชื่อบอร์ดตายตัว |
| | กลาง | [`hmi-weather-scene-mid`](https://ide.bentoedge.com/?example=hmi-weather-scene-mid) | ได้ | ได้ | |
| | ขั้นสูง | [`hmi-weather-scene-pro`](https://ide.bentoedge.com/?example=hmi-weather-scene-pro) | ไม่ได้ | ได้ | |

- **Smart HMI อื่นของสายนี้ (Eva ได้):**
  - อาคาร: [`hmi-building-elevator`](https://ide.bentoedge.com/?example=hmi-building-elevator), [`hmi-building-hvac-zones`](https://ide.bentoedge.com/?example=hmi-building-hvac-zones), [`hmi-building-lighting`](https://ide.bentoedge.com/?example=hmi-building-lighting), [`hmi-building-meeting-room`](https://ide.bentoedge.com/?example=hmi-building-meeting-room)
  - พลังงาน: [`hmi-energy-home-meter`](https://ide.bentoedge.com/?example=hmi-energy-home-meter), [`hmi-energy-solar-battery`](https://ide.bentoedge.com/?example=hmi-energy-solar-battery), [`hmi-energy-smart-plugs`](https://ide.bentoedge.com/?example=hmi-energy-smart-plugs), [`hmi-energy-peak-tariff`](https://ide.bentoedge.com/?example=hmi-energy-peak-tariff)
  - สิ่งแวดล้อม: [`hmi-environment-air-quality`](https://ide.bentoedge.com/?example=hmi-environment-air-quality), [`hmi-environment-water-quality`](https://ide.bentoedge.com/?example=hmi-environment-water-quality), [`hmi-environment-flood-noise`](https://ide.bentoedge.com/?example=hmi-environment-flood-noise)
- **Edge AI บน Eva:** [`hmi-ai-room-presence`](https://ide.bentoedge.com/?example=hmi-ai-room-presence) ใช้เรดาร์ของ Dev Kit **ไม่มีบน Eva** ใช้ตัวอย่างอื่นแทนได้:
  - วัดเสียงในห้อง: [`aiot-s08-02-mic-sound-level-meter`](https://ide.bentoedge.com/?example=aiot-s08-02-mic-sound-level-meter), [`aiot-s08-07-mic-window-stats`](https://ide.bentoedge.com/?example=aiot-s08-07-mic-window-stats)
  - สั่งไฟด้วยท่าทาง: [`hmi-ai-gesture-lamp`](https://ide.bentoedge.com/?example=hmi-ai-gesture-lamp) (ต้นไฟล์มีบรรทัด `PREFIX = "homeui/"` แก้เป็น PREFIX ของระบบที่คุณเปิด หรือวางกล่อง 5 บรรทัดจาก Scene)
- **Modbus บน reTerminal:** ไม่มีแถว Scene ของสายนี้ที่ใช้ Modbus ถ้าอยากฝึก ใช้ [`modbus-register-browser`](https://ide.bentoedge.com/?example=modbus-register-browser)
- **หลุมที่ต้องเลี่ยง:**
  - [`hmi-building-scene-mid`](https://ide.bentoedge.com/?example=hmi-building-scene-mid) ให้ใช้ภารกิจ "คอมเพรสเซอร์ VRF ตัดจนห้องร้อน" แทน `co2_dcv`
  - [`hmi-energy-scene-mid`](https://ide.bentoedge.com/?example=hmi-energy-scene-mid) ให้ใช้ภารกิจ "อินเวอร์เตอร์ตัดเพราะแรงดันสูง" แทน `tou_dispatch`
  - [`hmi-weather-scene-basic`](https://ide.bentoedge.com/?example=hmi-weather-scene-basic) และ `-mid` ใช้ชื่อบอร์ดตายตัว ถ้าหลายคนใช้ Scene เดียวกันจะชนกัน ให้แก้บรรทัด `CLIENT = "bento-weather-basic"` (หรือ `"bento-weather-mid"`) เป็นชื่อที่ไม่ซ้ำ
  - ภารกิจ `storm_alert` ของฝั่ง Scene ยาก อย่าใช้เป็นกิจกรรมบังคับ

**เมล็ดไอเดีย MVP**

1. **ห้องเรียนหรือห้องประชุมของคณะ:** บ่ายแล้วง่วงเพราะ CO2 สูง แอร์และไฟเปิดทิ้งหลังเลิกเรียน
   - แนวทาง: Eva วัดอากาศและเสียงในห้อง, reTerminal หน้าห้องบอกว่าควรเปิดประตูหรือปิดแอร์, มือถือแม่บ้านอาคารเห็นห้องที่ลืมปิด
2. **ร้านค้าหรือ SME ที่ติดโซลาร์รูฟท็อป:** ค่าไฟช่วงพีคแพงแต่ไม่รู้ว่าใช้ไฟตอนไหน
   - แนวทาง: ชุด `energy/` แสดงไฟจากแผง แบต และการไฟฟ้า, Eva ฟังเสียงเครื่องที่กินไฟมาก, มือถือเจ้าของร้านเห็นว่าวันนี้ซื้อไฟเกินเท่าไร
3. **ชุมชนริมคลอง หรือห้อง Server ของคณะ:** น้ำขึ้นเร็วตอนฝนหนัก หรือแอร์ห้อง Server ดับตอนกลางคืน
   - แนวทาง: ชุด `environment/` หรือ `dc/` เตือนตามระดับ, Eva วัดอุณหภูมิจริงจุดที่ร้อนที่สุด, มือถือเจ้าหน้าที่เวรเห็นเหตุทีละอย่างตามลำดับความสำคัญ

---

## สาย 5 · โลจิสติกส์ ความปลอดภัย หน้าร้าน ปั๊มน้ำมัน

**หน้างาน:** ศูนย์กระจายสินค้าห้องเย็น, ความปลอดภัยโรงงาน (ป้อมยาม ไฟไหม้ ประตู), ร้านกาแฟสาขา (POS คิว), ปั๊มน้ำมันริมทางหลวง, ท่อส่งก๊าซ

| ชุดระบบ (PREFIX) | ระดับ | id | Eva | reT | หมายเหตุ |
|---|---|---|---|---|---|
| ห้องเย็น (`logistics/`) | พื้นฐาน / กลาง | [`hmi-logistics-scene-basic`](https://ide.bentoedge.com/?example=hmi-logistics-scene-basic) · `-mid` | ได้ | ได้ | ระดับกลางคือห้องแช่แข็ง HACCP |
| | ขั้นสูง | [`hmi-logistics-scene-pro`](https://ide.bentoedge.com/?example=hmi-logistics-scene-pro) | ไม่ได้ | ได้ | |
| ความปลอดภัยโรงงาน (`security/`) | พื้นฐาน / กลาง / ขั้นสูง | [`hmi-security-scene-basic`](https://ide.bentoedge.com/?example=hmi-security-scene-basic) · `-mid` · `-pro` | ได้ | ได้ | ขั้นสูงผ่านภารกิจไฟไหม้ |
| ร้านกาแฟสาขา (`pos/`) | พื้นฐาน / กลาง / ขั้นสูง | [`hmi-pos-scene-basic`](https://ide.bentoedge.com/?example=hmi-pos-scene-basic) · `-mid` · `-pro` | ได้ | ได้ | |
| ปั๊มน้ำมัน (`fuelstation/`) | พื้นฐาน / กลาง | [`hmi-fuel-station-scene-basic`](https://ide.bentoedge.com/?example=hmi-fuel-station-scene-basic) · `-mid` | ได้ | ได้ | จอแคชเชียร์ |
| ท่อส่งก๊าซ (`gaspipe/`) | พื้นฐาน | [`hmi-gas-pipeline-scene-basic`](https://ide.bentoedge.com/?example=hmi-gas-pipeline-scene-basic) | ได้ | ได้ | |
| | กลาง | [`hmi-gas-pipeline-scene-mid`](https://ide.bentoedge.com/?example=hmi-gas-pipeline-scene-mid) | ไม่ได้ | ได้ | |

- **Smart HMI อื่นของสายนี้ (Eva ได้):**
  - คลังและขนส่ง: [`hmi-logistics-warehouse`](https://ide.bentoedge.com/?example=hmi-logistics-warehouse), [`hmi-logistics-cold-chain`](https://ide.bentoedge.com/?example=hmi-logistics-cold-chain), [`hmi-logistics-parcel-locker`](https://ide.bentoedge.com/?example=hmi-logistics-parcel-locker), [`hmi-logistics-fleet`](https://ide.bentoedge.com/?example=hmi-logistics-fleet)
  - ความปลอดภัย: [`hmi-security-access`](https://ide.bentoedge.com/?example=hmi-security-access), [`hmi-security-alarm-keypad`](https://ide.bentoedge.com/?example=hmi-security-alarm-keypad), [`hmi-security-cameras`](https://ide.bentoedge.com/?example=hmi-security-cameras), [`hmi-security-fire-panel`](https://ide.bentoedge.com/?example=hmi-security-fire-panel)
  - หน้าร้าน: [`hmi-pos-cafe`](https://ide.bentoedge.com/?example=hmi-pos-cafe), [`hmi-pos-checkout`](https://ide.bentoedge.com/?example=hmi-pos-checkout), [`hmi-pos-queue`](https://ide.bentoedge.com/?example=hmi-pos-queue)
  - ปั๊มน้ำมันเล็กสำหรับเริ่มต้น: [`tiny-fuel`](https://ide.bentoedge.com/?example=tiny-fuel) (PREFIX `fuel/`)
- **Edge AI บน Eva:** ไม่มีแถว AI ของสายนี้โดยตรง ใช้เซนเซอร์บน Eva แบบกฎแทน:
  - กล่องพัสดุถูกกระแทกหรือตก: [`aiot-s07-01-imu-vibration-monitor`](https://ide.bentoedge.com/?example=aiot-s07-01-imu-vibration-monitor&board=ifx.psoc_edge_e84.eval_epc2), [`aiot-s06-02-imu-fall-detection`](https://ide.bentoedge.com/?example=aiot-s06-02-imu-fall-detection)
  - เสียงดังผิดปกติในโกดังกลางคืน: [`aiot-s08-02-mic-sound-level-meter`](https://ide.bentoedge.com/?example=aiot-s08-02-mic-sound-level-meter)
- **Modbus บน reTerminal:** ไม่มีแถว Scene ของสายนี้ที่ใช้ Modbus
- **หลุมที่ต้องเลี่ยง:**
  - รุ่นนี้ยังไม่มีปัญหาที่รู้แล้วของสายนี้ แต่ [`hmi-logistics-scene-pro`](https://ide.bentoedge.com/?example=hmi-logistics-scene-pro) และ [`hmi-gas-pipeline-scene-mid`](https://ide.bentoedge.com/?example=hmi-gas-pipeline-scene-mid) ไม่มีบน Eva ให้ใช้บน reTerminal
  - จอ รปภ. **ห้ามส่งคำสั่งรีเซ็ตแผงไฟไหม้จากบอร์ด**
  - ห้ามเก็บข้อมูลบัตรหรือข้อมูลส่วนตัวของลูกค้าในระบบสาธิต

**เมล็ดไอเดีย MVP**

1. **ร้านกาแฟสาขาหรือตู้สั่งอาหารในโรงอาหาร:** คิวยาวช่วงเช้า นมในตู้ไม่เย็นพอ พนักงานกะใหม่ไม่รู้สถานะ
   - แนวทาง: ชุด `pos/` แสดงคิวและตู้แช่, Eva วัดอุณหภูมิตู้นม, มือถือผู้จัดการสาขาเห็นคิวและเตือนตู้แช่
2. **ศูนย์กระจายสินค้าห้องเย็น:** ประตูห้องแช่แข็งเปิดค้างตอนขนของ ทำให้เกิน -18 °C แต่ตอนละลายน้ำแข็งก็ร้อนขึ้นเหมือนกัน เตือนผิดบ่อยจนคนเลิกดู
   - แนวทาง: reTerminal แยกการละลายน้ำแข็งออกจากตู้เสีย, Eva ติดกล่องสินค้าจับการกระแทก, มือถือหัวหน้าคลังเห็นเหตุที่ต้องทำจริง
3. **ป้อมยามโรงงานหรือหมู่บ้าน:** ยามเดินตรวจไม่ครบรอบ และกล้องหลุดโดยไม่มีใครรู้
   - แนวทาง: ชุด `security/` เรียงเหตุไฟไหม้ไว้บนสุด, Eva เป็นจุดเช็กอินรอบเดินตรวจ (แตะ capsense), มือถือหัวหน้า รปภ. เห็นรอบที่ขาด

---

## 6. ชุดระบบอื่น (Other packs)

ใช้ได้ถ้าหน้างานของเราตรงกับชุดเหล่านี้มากกว่า ให้คุยกับโค้ชก่อนจบคาบ 9

| ชุดระบบ (PREFIX) | หน้างาน | Smart HMI ("Eva ไม่ได้" ให้ใช้บน reTerminal) | Edge AI บน Eva | ระวัง |
|---|---|---|---|---|
| `appliances/` | หอพักนักศึกษา ห้องซักผ้า | [`hmi-appliances-scene-basic`](https://ide.bentoedge.com/?example=hmi-appliances-scene-basic) · `-mid` · `-pro` (Eva ไม่ได้) | ไม่มี | |
| `build/` | ไซต์ก่อสร้างคอนโด | [`hmi-construction-site-scene-basic`](https://ide.bentoedge.com/?example=hmi-construction-site-scene-basic) · `-mid` | ไม่มี | |
| `clock/` | ล็อบบี้อาคารเรียน (ซิงก์เวลา) | [`hmi-clock-scene-basic`](https://ide.bentoedge.com/?example=hmi-clock-scene-basic) · `-mid` · `-pro` (Eva ไม่ได้) | ไม่มี | |
| `estate/` | หมู่บ้านจัดสรร ป้อมยาม | [`hmi-housing-estate-scene-basic`](https://ide.bentoedge.com/?example=hmi-housing-estate-scene-basic) · `-mid` | ไม่มี | |
| `ev/` | สถานีชาร์จลานจอดห้าง | [`hmi-ev-scene-basic`](https://ide.bentoedge.com/?example=hmi-ev-scene-basic) · `-mid` · `-pro` | ไม่มี | จับคู่กับ Scene 0.8.3 ได้ตามปกติ · ผลทดสอบ: ชุด `ev/` ครบ `-basic` `-mid` `-pro` บน BENTO Emulator บน Mac (IDE rc.169) และ Linux (IDE rc.170) · Windows ยังไม่ได้ทดสอบ |
| `homeui/` | แผงควบคุมบ้านติดผนัง | [`hmi-home-ui-scene-basic`](https://ide.bentoedge.com/?example=hmi-home-ui-scene-basic) · `-mid` · `-pro` (Eva ไม่ได้) | [`hmi-ai-gesture-lamp`](https://ide.bentoedge.com/?example=hmi-ai-gesture-lamp) | `-pro` ภารกิจ `away_check` ผ่านไม่ได้ |
| `hotel/` | ชั้นห้องพักโรงแรม | [`hmi-hotel-scene-basic`](https://ide.bentoedge.com/?example=hmi-hotel-scene-basic) · `-mid` · `-pro` (Eva ไม่ได้) | [`hmi-ai-touchless-call`](https://ide.bentoedge.com/?example=hmi-ai-touchless-call) ใช้เรดาร์ Dev Kit ไม่มีบน Eva | `-mid` และ `-pro` จับคู่ตามปกติด้วย Scene 0.8.3 (ดูผลทดสอบที่แถว `ev/`) |
| `living/` | คอนโด 2 ห้องนอน | [`hmi-living-scene-basic`](https://ide.bentoedge.com/?example=hmi-living-scene-basic) · `-mid` · `-pro` (Eva ไม่ได้) | [`hmi-ai-baby-cry-watch`](https://ide.bentoedge.com/?example=hmi-ai-baby-cry-watch) | ทุกระดับจับคู่ตามปกติด้วย Scene 0.8.3 (ดูผลทดสอบที่แถว `ev/`) |
| `media/` | ลำโพงหลายห้อง | [`hmi-music-player-scene-basic`](https://ide.bentoedge.com/?example=hmi-music-player-scene-basic) · `-mid` · `-pro` (Eva ไม่ได้) | ไม่มี | บอร์ดจับคู่ตามปกติด้วย Scene 0.8.3 (ดูผลทดสอบที่แถว `ev/`) · บน BENTO Emulator กับ Scene บน macOS หรือ Linux (Linux ใช้ Scene 0.8.4) ใช้ได้ด้วยการจับคู่เบราว์เซอร์ (Scene บน Windows ยังไม่รับลิงก์ เปิดใน Scene): ใน Scene เปิดระบบ **ลำโพงหลายห้อง** ก่อน → แชร์ในเครือข่าย → **จับคู่ BENTO IDE** แล้ววางรหัสที่ปุ่ม **BENTO Scene** ของ IDE (Chrome ถามให้กด Allow) → เปิดตัวอย่าง → ปุ่ม BENTO Scene → **เปิดใน Scene** → Run on Emulator ต้องขึ้น LIVE · ปิดเปิด Scene ใหม่ให้กด เปิดใน Scene อีกครั้ง |
| `pet/` | โรงแรมสัตว์เลี้ยง | [`hmi-pet-scene-basic`](https://ide.bentoedge.com/?example=hmi-pet-scene-basic) · `-mid` · `-pro` | ไม่มี | `-basic` ภารกิจ `room_too_hot` ผ่านไม่ได้ ใช้ภารกิจ "สุนัขหลุดจากห้อง" แทน |
| `school/` | โรงเรียนมัธยม | [`hmi-school-scene-basic`](https://ide.bentoedge.com/?example=hmi-school-scene-basic) · `-mid` | ไม่มี | |
| `temple/` | วัดประจำหมู่บ้าน | [`hmi-community-temple-scene-basic`](https://ide.bentoedge.com/?example=hmi-community-temple-scene-basic) · `-mid` | ไม่มี | |
| `myroom/` (Ambient) | ห้องของฉัน จอสงบ | `hmi-ambient-*` เช่น [`hmi-ambient-nature-lake`](https://ide.bentoedge.com/?example=hmi-ambient-nature-lake) · [`hmi-ambient-monolith`](https://ide.bentoedge.com/?example=hmi-ambient-monolith) ([`hmi-ambient-kinder-clock`](https://ide.bentoedge.com/?example=hmi-ambient-kinder-clock) และ [`hmi-ambient-nursing-clock`](https://ide.bentoedge.com/?example=hmi-ambient-nursing-clock) ไม่มีบน Eva) | ไม่มี | Ambient ไม่มีแบบใน HMI Studio |

## 7. ทุกสายต้องจำ

- `SCENE_IP = ""` คือโหมด SIM (ป้ายเหลือง) ใช้ทดสอบได้เสมอเมื่อ Scene หรือเน็ตยังไม่พร้อม **ทดสอบ IP ก่อน แล้วค่อยใส่** เพราะ IP ผิดทำให้ MQTT บนบอร์ดค้างนาน
- client id: บอร์ดที่จับคู่แล้วต่อด้วย `client_id=None` และใช้ชื่อที่จับคู่เป็น client id (กติกาข้อ 4 ในตาราง 4.0 ของ[ใบงานคาบ 11](../sessions/s11-scene-integration/README.md)) · ตัวที่ไม่จับคู่ใช้ `<prefix>-<device>` · ทุกชื่อ **ต้องไม่ซ้ำกับเพื่อน** ยาวไม่เกิน 23 ไบต์ ใช้ได้แค่ตัวอักษร ตัวเลข `_` `-`
- `<prefix>sys/` เป็นของระบบ ห้ามส่งเข้าไปเอง
- MQTTs (TLS) สอนบน Eva Kit · reTerminal ก่อน 2.3.3 ใช้ MQTT ธรรมดาในวง LAN ปิดของ Scene เท่านั้น ส่วน 2.3.3 ขึ้นไปต่อ TLS ได้หลังจับคู่กับ Scene
- ก่อนส่งจอให้คนอื่นใช้ ตรวจด้วยเมนู **ไฟล์ › ตรวจ BENTO App ตามมาตรฐาน…** ของ Scene (มาตรฐาน 13 ข้อ ทำแบบ[คาบ 10](../sessions/s10-scene-missions/README.md) กิจกรรม 3)

ต่อไป: [โจทย์ MVP](../project/MVP_BRIEF_th.md) · [ใบงาน Design Thinking](../design-thinking/README_th.md)
