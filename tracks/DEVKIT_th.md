# เส้นทาง TESAIoT Dev Kit

คอร์สนี้เขียนโดยใช้ Eva Kit เป็นอุปกรณ์ภาคสนาม ถ้าบอร์ดในมือเราเป็น **TESAIoT Dev Kit** หน้านี้บอกว่าต่างจาก Eva Kit ตรงไหน Dev Kit อยู่ตำแหน่งเดียวกับ Eva Kit ในภาพใหญ่ 4 ชิ้น ส่วน reTerminal และ BENTO Scene ใช้เหมือนกัน

**สไลด์และใบงานชุดปัจจุบันของคาบ 3–15 เขียนสำหรับ Eva Kit และ reTerminal ยังไม่ได้ลองตามบน Dev Kit** ติดตรงไหนให้บอกโค้ช

> ทุก id ในหน้านี้เป็นลิงก์ กดแล้ว BENTO IDE ขึ้นหน้าต่างตัวอย่าง ให้กด **Open in Python** (ครั้งแรกในเบราว์เซอร์นี้ IDE ให้เลือกบอร์ด ให้คลิกการ์ด **TESAIoT Dev Kit**)

## 1. อะไรเหมือนเดิม อะไรต่าง

**เหมือนเดิม:** ชิป PSoC Edge E84 ตระกูลเดียวกัน จอสัมผัส 800x480 โมดูล `ui` `lcd` `wifi` `mqtt` `edge_ai` `mic` `json` `time` ใช้ชื่อเดียวกัน

**ต่างไป:** เซนเซอร์และอินพุตบนบอร์ดอ่านด้วยคำสั่งคนละชุด Eva Kit ขอค่าทั้งหมดทีเดียวด้วย `sensors.snapshot()` ส่วน Dev Kit ถามเซนเซอร์ทีละตัว

| เรื่อง | Eva Kit | TESAIoT Dev Kit | ในโค้ดบน Dev Kit |
|---|---|---|---|
| การ์ดในหน้า Welcome | PSoC Edge Eval Kit (Eva Kit) | **TESAIoT Dev Kit** | |
| จอ | จอสัมผัส 800x480 | จอสัมผัส 4.3 นิ้ว 800x480 | `ui.*` เหมือนเดิม |
| ไฟ LED | 3 ดวง | 5 ดวงในเฟิร์มแวร์ แต่มองเห็นบนบอร์ดแค่หลอด RGB ดวงเดียว ดวง 0 และ 1 อยู่ใต้โมดูล | `gpio.led(2)` แดง · `gpio.led(3)` น้ำเงิน · `gpio.led(4)` เขียว |
| ปุ่ม | ปุ่มผู้ใช้ 1 ปุ่ม (SW2) | `gpio.button(0)` ใช้ได้เหมือนเดิม และมีปุ่ม SW5 SW6 บนฐานบอร์ด | `gpio.button(0)` · `buttons.pressed(1)` คือ SW5 |
| ลูกบิด | 1 ตัว | 4 ตัว VR1 ถึง VR4 | `pots.norm(0)` คืน 0.0 ถึง 1.0 · `pots.read(0)` คืน 0 ถึง 4095 |
| แผ่นสัมผัส CapSense | `sensors.snapshot()["capsense"]` | มี ปุ่ม 2 ปุ่มกับแถบเลื่อน | `sensors.capsense.read()` คืน `btn0` `btn1` `slider` |
| IMU BMI270 | `sensors.snapshot()["bmi270"]` | มี | `sensors.bmi270.motion()` · `sensors.bmi270.acceleration()` |
| อุณหภูมิและความชื้น | ไม่มีตัวที่ Python อ่านได้ ตัวอย่างใช้ค่าจำลอง | SHT40 ของจริง | `sensors.sht40.temperature()` · `sensors.sht40.humidity()` |
| ความกดอากาศ | ไม่มี | DPS368 | `sensors.dps368.pressure()` |
| เรดาร์ 60 GHz | ไม่มี | มี จับคนและระยะ | [`devkit-04-radar-presence`](https://ide.bentoedge.com/?example=devkit-04-radar-presence) |
| จอไฟ RGB 16x8 จุด | ไม่มี | มี | `rgbmatrix` |
| `sensors.init()` | ปฏิเสธด้วย `OSError` | ใช้ได้ | |
| ชิป OPTIGA Trust M | ปิดไว้ คอร์สใช้กุญแจใน Secure Core | ชิปจริง อ่านได้อย่างเดียว ดูข้อ 5 | [`optiga-chip-info`](https://ide.bentoedge.com/?example=optiga-chip-info) |
| MQTT | ได้ | ได้ เหมือนกัน | `mqtt` |
| MQTTs ผ่าน `tesaiot` | ได้ | ได้ `tesaiot.publish` ต้องใช้เฟิร์มแวร์ Dev Kit 2.7.7 ขึ้นไป | [`aiot-s11-06-secure-publish-loop`](https://ide.bentoedge.com/?example=aiot-s11-06-secure-publish-loop) |
| Modbus TCP | มี (`modbus` แบบผู้ถาม) คอร์สนี้ให้ reTerminal อ่าน PLC | มี | `modbus.TCP(PLC_HOST, port=PLC_PORT, unit=...)` |
| จับคู่กับ BENTO Scene | `mqtt.pair(...)` | เหมือนกัน ลองกับ Dev Kit จริงและ BENTO Scene 0.6.3 แล้ว | `mqtt.pair("<รหัส>", "<IP>", 8090, timeout_ms=120000)` |
| ต่อพ่วง | | CAN, RS485, mikroBUS 3 ช่อง (คอร์สนี้ยังไม่ใช้) | |

> **ระวังสวิตช์ SW2 บนฐานของ Dev Kit:** บน Eva Kit SW2 คือปุ่มผู้ใช้ แต่บนฐาน Dev Kit SW2 คือสวิตช์ตัดไฟ กดแล้วบอร์ดดับ

## 2. เตรียม Dev Kit ครั้งแรก

ทำตาม "เตรียมสนาม" ของ [คาบ 2](../sessions/s02-kickoff/README.md) ทุกข้อ ต่างกันแค่สามจุด

> **ช่อง KitProg3 ของ Dev Kit:** วงจร KitProg3 อยู่บนโมดูล AI Kit ที่เสียบบนฐาน ไม่ได้อยู่บนฐาน (คู่มือ Infineon เรียกช่อง **J1**) ภาพในคาบ 2 เป็น Eva Kit ซึ่งใช้ช่อง J8 ถ้า BENTO IDE ไม่เห็นพอร์ต ให้ย้ายสายไปช่อง USB-C อีกช่อง

1. หน้า Welcome ของ BENTO IDE (ขึ้นเองครั้งแรก หรือกดปุ่ม **Welcome** ขวาบน) คลิกการ์ด **TESAIoT Dev Kit** แล้วกด ✕ มุมขวาบนของหน้าต่าง
2. ถ้าโค้ชบอกให้ลงเฟิร์มแวร์ใหม่ ให้เลือก **BENTO Firmware — TESAIoT Dev Kit** แล้วใช้ TESAIoT Programmer ตาม[ขั้นลงเฟิร์มแวร์ใหม่ในคาบ 2](../sessions/s02-kickoff/README.md#ลงเฟิร์มแวร์ใหม่-เฉพาะเมื่อโค้ชบอก) เสียบสาย USB-C ที่พอร์ต **KitProg3**
3. ตั้งชื่อบอร์ดด้วยเลขโต๊ะ เช่น `dk-07` (client id รวมคำนำหน้าแล้วต้องไม่เกิน 23 ตัวอักษร และห้ามใช้ชื่อจริงหรือรหัสประจำตัว)

ใน BENTO Emulator ให้เลือกบอร์ด TESAIoT Dev Kit ด้วย แผง **Virtual Hardware Console** (เปิด/ปิดด้วยปุ่ม **HW** ของแผง BENTO Emulator) มี TEMP และ HUMIDITY ในหมวด ENVIRONMENT และ VR1 ถึง VR4 ในหมวด POTEN · VR1–VR4 ให้ลากแทนของจริง

## 3. โปรแกรมบอร์ดบน Dev Kit

คาบที่ให้บอร์ดส่งค่าจริง สไลด์ใช้ [`esi-eva-board-to-scene`](https://ide.bentoedge.com/?example=esi-eva-board-to-scene) บน Eva Kit ฝั่ง Dev Kit มี [`esi-devkit-board-to-scene`](https://ide.bentoedge.com/?example=esi-devkit-board-to-scene) ใน BENTO IDE (เปิดขึ้นได้ ยังไม่ได้ลองตามทั้งคาบบนบอร์ดจริง)

ถ้าจะแก้โปรแกรมของ Eva Kit เอง ส่วนที่ต่างคือคำสั่งอ่านเซนเซอร์ `sensors.snapshot()` ดูตัวอย่างคำสั่งของ Dev Kit ข้างล่าง

ลูกบิด VR1 เป็นเปอร์เซ็นต์ (แบบเดียวกับ [`motor-pot-speed`](https://ide.bentoedge.com/?example=motor-pot-speed))

```python
import pots

def read_level():
    # ลูกบิด VR1 เป็น 0-100 % · pots.norm คืน 0.0-1.0
    return int(pots.norm(0) * 100)
```

อุณหภูมิจริงจาก SHT40 (แบบเดียวกับ [`heat-humidity-alarm`](https://ide.bentoedge.com/?example=heat-humidity-alarm)) ค่าเป็นองศาเซลเซียส อย่าลืมแก้เกณฑ์ในส่วนตั้งค่าเป็นองศาด้วย

```python
import sense
import sensors

sense.ready()   # เรียกครั้งเดียวก่อนลูป

def read_temp():
    # องศาเซลเซียสจากเซนเซอร์จริง หรือ None ถ้ารอบนี้อ่านไม่ได้
    try:
        return sensors.sht40.temperature()
    except OSError:
        return None
```

ปุ่มสัมผัสสำหรับ `read_field()`

```python
d = sensors.capsense.read()   # dict ที่มี btn0 btn1 slider
call = 1 if (d["btn0"] or d["btn1"]) else 0
```

## 4. ทีละคาบ

คาบ 1–2 ใช้ใบงานตามปกติ เลือกบอร์ด TESAIoT Dev Kit ใน BENTO IDE ([คาบ 1](../sessions/s01-foundation/README.md) · [คาบ 2](../sessions/s02-kickoff/README.md))

| คาบ | เรื่องของคาบ | สไลด์ | ใบงาน |
|---|---|---|---|
| 3 | ร้านกาแฟสาขา: ใครลืมปิดตู้แช่ | [v2-s03](../slides/v2-s03.html) | [v2-s03](../worksheets/v2-s03.md) |
| 4 | ร้านกาแฟสาขา: ต่อปุ่มจริง แล้วปรับจอให้เป็นของคุณ | [v2-s04](../slides/v2-s04.html) | [v2-s04](../worksheets/v2-s04.md) |
| 5 | ร้านกาแฟสาขา: ส่งงาน MVP 1 | [v2-s05](../slides/v2-s05.html) | [v2-s05](../worksheets/v2-s05.md) |
| 6 | MVP 2: บ้านพักผู้สูงอายุ 20 เตียง ตอนกลางคืน | [v2-s06](../slides/v2-s06.html) | [v2-s06](../worksheets/v2-s06.md) |
| 7 | ปิด MVP 2: จอเคาน์เตอร์ที่ผู้ดูแลใช้ได้ตอนรอบ 21:00 | [v2-s07](../slides/v2-s07.html) | [v2-s07](../worksheets/v2-s07.md) |
| 8 | ส่วนเครื่องจักรของโรงงาน: เครื่องอัด 100 ตันกับจอสองบอร์ด | [v2-s08](../slides/v2-s08.html) | [v2-s08](../worksheets/v2-s08.md) |
| 9 | Modbus TCP บน reTerminal: PLC เครื่องอัดและภารกิจล็อกนิรภัย | [v2-s09](../slides/v2-s09.html) | [v2-s09](../worksheets/v2-s09.md) |
| 10 | ส่งมอบส่วนเครื่องจักร: 4 ข้อที่เจ้าของเซ็นรับได้ | [v2-s10](../slides/v2-s10.html) | [v2-s10](../worksheets/v2-s10.md) |
| 11 | ศูนย์ข้อมูล: พัดลมแอร์หยุดตอนตีสอง | [v2-s11](../slides/v2-s11.html) | [v2-s11](../worksheets/v2-s11.md) |
| 12 | ศูนย์ข้อมูล: AI ปลุกเวรได้ แต่ไม่ได้ตัดสิน | [v2-s12](../slides/v2-s12.html) | [v2-s12](../worksheets/v2-s12.md) |
| 13 | ศูนย์ข้อมูล: ส่งงาน MVP 4 | [v2-s13](../slides/v2-s13.html) | [v2-s13](../worksheets/v2-s13.md) |
| 14 | ไซต์ของฉัน: ปิดงานให้พร้อมสาธิต | [v2-s14](../slides/v2-s14.html) | [v2-s14](../worksheets/v2-s14.md) |
| 15 | Demo Day: ไซต์ของฉัน | [v2-s15](../slides/v2-s15.html) | [v2-s15](../worksheets/v2-s15.md) |

### เรื่องที่ต้องรู้เพิ่ม

- **Modbus บน Dev Kit:** บน Scene ที่ติดตั้งใหม่ เซิร์ฟเวอร์ Modbus ของแต่ละระบบปิดอยู่ ที่ Scene กด **ตั้งค่า** › **การเชื่อมต่อ** › **ความปลอดภัย** › เลื่อนลงถึง **การเข้าถึง Modbus** › ช่อง **ระบบ** เลือกระบบของเรา › เปิดสวิตช์ **เปิดเซิร์ฟเวอร์ Modbus ของระบบนี้** › ช่อง **เพิ่มที่อยู่** ใส่ IP ของ Dev Kit แบบเดียวกับ IP ของ reTerminal › กด ✕ แล้วคัดลอก 5 บรรทัดจากแผงต่อบอร์ดใหม่ (ก่อนเปิด กล่องให้ `PLC_PORT = 0`) ภาพทีละขั้น: [สไลด์คาบ 9 ขั้น 1](../slides/v2-s09.html#14)
- **จับคู่:** Dev Kit ใช้ `timeout_ms=` เป็นมิลลิวินาทีแบบ Eva Kit ส่วน reTerminal ใช้ `timeout=` เป็นวินาที อย่าสลับกัน
- **จับคู่บอร์ดแล้วย้ายระบบ (ลองบน Dev Kit จริงแล้ว):** บอร์ดจำการจับคู่ได้ครั้งละหนึ่งระบบ ย้ายไปจับคู่กับระบบอื่นแล้วกลับมา ต้องจับคู่ใหม่ · แค่เปิดระบบอื่นที่ยังไม่จับคู่แล้วกลับมา ไม่ต้องจับคู่ใหม่ แต่โปรแกรมหลุด ต้องกด Run อีกครั้ง (โปรแกรมที่สั่ง connect ครั้งเดียวไม่ต่อกลับเอง) · ติดขัด: Scene ขึ้น **เชื่อมต่อไม่ได้: ชื่อผู้ใช้หรือรหัสผ่านไม่ถูกต้อง หรือ Scene ไม่รับการเชื่อมต่อแบบไม่มีรหัสจากเครือข่าย** (โปรแกรมพิมพ์ `connect False`) หลังย้ายระบบ = จับคู่ใหม่
- **โบรกเกอร์ห้องเรียน (broker.bentoedge.com):** ใช้ได้กับ Dev Kit เฟิร์มแวร์ 2.8.6 ที่พอร์ต `1884` ดูโค้ดและค่าใน [กล่องโบรกเกอร์ห้องเรียน](CLASS_BROKER_th.md)
- **เมื่อเปิด TLS:** ใช้เฟิร์มแวร์ Dev Kit 2.8.5 ขึ้นไป Scene 0.6.7 ขึ้นไปไม่รับ Dev Kit รุ่นเก่ากว่าที่จับคู่ตอนโหมด TLS ของโบรกเกอร์เปิด อัปเดตก่อนแล้วจึงจับคู่ บอร์ดที่จับคู่ไว้แล้วใช้ต่อได้ (ขั้นจับคู่เองยังไม่เข้ารหัส)
- **กุญแจของ Dev Kit** อยู่ในชิป OPTIGA ไม่ใช่หน้า Secure Core ของ Eva Kit อ่านข้อ 5 ก่อนแตะชิป

## 5. ความปลอดภัยของชิป OPTIGA

> **อ่านอย่างเดียว ห้ามเขียนลงชิปทุกกรณี**
>
> - **รันได้เฉพาะห้าตัวนี้** [`optiga-chip-info`](https://ide.bentoedge.com/?example=optiga-chip-info), [`optiga-random`](https://ide.bentoedge.com/?example=optiga-random), [`optiga-hash`](https://ide.bentoedge.com/?example=optiga-hash), [`optiga-certificate`](https://ide.bentoedge.com/?example=optiga-certificate), [`optiga-data-objects`](https://ide.bentoedge.com/?example=optiga-data-objects) ทั้งห้าตัวแค่อ่านเลขประจำชิป สุ่มเลข คำนวณ hash และอ่านใบรับรองกับข้อมูลในชิป
> - **ตัวอย่าง OPTIGA ตัวอื่นห้ามรันทุกตัว** และห้ามเขียนโค้ดที่สั่งชิปเอง บางตัวเขียนลงชิปแบบย้อนกลับไม่ได้ กุญแจที่ถูกเขียนทับเอาคืนไม่ได้
>
> ไม่อยู่ในห้าตัวนี้ ไม่ต้องลอง ชิปตัวนี้เป็นตัวตนของบอร์ด พังแล้วซ่อมในห้องไม่ได้

## ติดตรงไหน?

- **ไฟไม่ติดทั้งที่โค้ดสั่ง:** ดวง 0 และ 1 อยู่ใต้โมดูล มองไม่เห็น ใช้ดวง 2 3 4
- **`ImportError` ที่ `pots` `buttons` หรือ `rgbmatrix`:** โปรแกรมกำลังรันบน Eva Kit โมดูลสามตัวนี้มีบน Dev Kit เท่านั้น ถ้าใช้ BENTO Emulator ให้ดูว่าเลือกบอร์ด Dev Kit อยู่
- **บอร์ดดับเอง:** มือไปโดน SW2 บนฐานบอร์ด ซึ่งเป็นสวิตช์ตัดไฟ

ข้อมูลบอร์ดเพิ่มเติมดูได้จาก [AIoT Development for Smart Farm](https://advance-innovation-centre-aic.github.io/aiot-development-for-smart-farm/) ซึ่งเป็นคอร์สพี่น้องที่ใช้ Dev Kit ทั้งคอร์ส
