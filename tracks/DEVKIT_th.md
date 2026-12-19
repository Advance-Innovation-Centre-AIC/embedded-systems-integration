# เส้นทาง TESAIoT Dev Kit

คอร์สนี้เขียนโดยใช้ Eva Kit เป็นอุปกรณ์ภาคสนาม ถ้าบอร์ดในมือเราเป็น **TESAIoT Dev Kit** ก็เรียนตามได้ครบ 15 คาบ Dev Kit อยู่ตำแหน่งเดียวกับ Eva Kit ในภาพใหญ่ 4 ชิ้น ส่วน reTerminal, BENTO Scene และ Mobile App ใช้เหมือนเดิมทุกอย่าง

หน้านี้บอกสามเรื่อง อะไรบน Dev Kit เหมือนและต่างจาก Eva Kit คาบไหนต้องเปิดตัวอย่างตัวอื่นแทน และ Dev Kit ให้อะไรเพิ่มในแต่ละคาบ ตัวอย่างที่ใบงานอ้างถึงมี 90 ตัว ในจำนวนนี้ 79 ตัวเปิดบน Dev Kit ได้เลย ตัวที่เหลือสลับเป็นตัวอย่างของ Dev Kit ตามตารางข้อ 4 ทุกตัวที่ต้องสลับบอกไว้หมดแล้ว ถ้าลองแล้วยังติด บอกโค้ชได้เลย เดี๋ยวเราค่อย ๆ แกะด้วยกัน

> ทุก id ในหน้านี้เป็นลิงก์ กดแล้ว BENTO IDE ขึ้นหน้าต่างตัวอย่าง ให้กด **Open in Python** (ครั้งแรกในเบราว์เซอร์นี้ IDE ให้เลือกบอร์ด ให้คลิกการ์ด **TESAIoT Dev Kit**)

## 1. อะไรเหมือนเดิม อะไรต่าง

**เหมือนเดิม:** ชิป PSoC Edge E84 ตระกูลเดียวกัน จอสัมผัส 800x480 โมดูล `ui` `lcd` `wifi` `mqtt` `edge_ai` `mic` `json` `time` ใช้ได้เหมือนกัน แถว Smart HMI และ Ambient ทุกแถวที่คาบ 2 ถึง 15 รันบน Eva Kit ก็รันบน Dev Kit ได้ หัวโปรแกรม `SCENE_IP` `PREFIX` เหมือนเดิม และกด **Program to Device** กับ **Run on Emulator** แบบเดิม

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

## 3. แก้ไฟล์ของคอร์สให้รันบน Dev Kit

เอาไฟล์ตัวอย่างจาก GitHub: เปิดไฟล์ กด **Download raw file** แล้วเปิดใน BENTO IDE ก่อนกด **Program to Device**

ไฟล์ตัวอย่างของคอร์สในโฟลเดอร์ `sessions/*/examples/` อ่านลูกบิดด้วย `sensors.snapshot()["pot"]` ซึ่งเป็นคำสั่งของ Eva Kit บน Dev Kit ให้แก้ฟังก์ชันอ่านค่าฟังก์ชันเดียว ส่วนอื่นของไฟล์ใช้ได้เหมือนเดิม

| ไฟล์ | ฟังก์ชันที่แก้ | แก้เป็น |
|---|---|---|
| [`s03_field_watch.py`](../sessions/s03-eva-sense/examples/s03_field_watch.py) | `read_setpoint()` และบรรทัด `LED_OK, LED_WARN, LED_ALERT` | ลูกบิด VR1 และ `LED_OK, LED_WARN, LED_ALERT = 4, 3, 2` เพราะดวง 0 กับ 1 มองไม่เห็นบน Dev Kit |
| [`s05_scene_tls_publish.py`](../sessions/s05-mqtt-mqtts/examples/s05_scene_tls_publish.py) | `read_level()` | ลูกบิด VR1 หรืออุณหภูมิจริง |
| [`eva_field_node.py`](../sessions/s07-modbus-link/examples/eva_field_node.py) | `read_field()` | ลูกบิด VR1 กับปุ่มสัมผัสจาก `sensors.capsense.read()` |
| [`s11_eva_field_node.py`](../sessions/s11-scene-integration/examples/s11_eva_field_node.py) | `read_value()` | ลูกบิด VR1 หรืออุณหภูมิจริง |

ไฟล์ `s04_confidence_gate.py` ใช้แค่ `edge_ai` จึงรันบน Dev Kit ได้เลย และไฟล์ `reterminal_panel.py` รันบน reTerminal เหมือนเดิม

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

ตัวอย่างในใบงานที่ใช้บน Eva Kit เปิดบน Dev Kit ได้ทุกตัว ยกเว้นตัวในคอลัมน์ "สลับ" ให้เปิดตัวของ Dev Kit แทน ตัวที่ใบงานให้ใช้บน reTerminal ก็ยังใช้บน reTerminal เหมือนเดิม 3 คาบ (คาบ 6, 9, 10) ไม่ต้องสลับอะไรเลย ตัวอย่างที่ต้องสลับมีทั้งหมด 8 ตัว

| คาบ | เปิดบน Dev Kit ได้เลย | สลับ | Dev Kit เพิ่มให้ |
|---|---|---|---|
| [1](../sessions/s02-kickoff/README.md) เปิดสนาม | 16 จาก 20 ตัว | [`ui-sensor-dashboard`](https://ide.bentoedge.com/?example=ui-sensor-dashboard) แทน [`aiot-s01-12-every-sense-at-once`](https://ide.bentoedge.com/?example=aiot-s01-12-every-sense-at-once&board=ifx.psoc_edge_e84.eval_epc2) (ทุกเซนเซอร์ของ Dev Kit บนจอเดียว)<br>[`aiot-lvgl-sec2-devkit-ex11-capsense-hardware`](https://ide.bentoedge.com/?example=aiot-lvgl-sec2-devkit-ex11-capsense-hardware) แทน [`aiot-s05-01-capsense-dimmer`](https://ide.bentoedge.com/?example=aiot-s05-01-capsense-dimmer&board=ifx.psoc_edge_e84.eval_epc2) (แถบเลื่อนสัมผัสหรี่ไฟจริง)<br>[`aiot-lvgl-sec2-devkit-ex08-hw-adc-display`](https://ide.bentoedge.com/?example=aiot-lvgl-sec2-devkit-ex08-hw-adc-display) แทน [`aiot-s05-03-pot-setpoint-deadband`](https://ide.bentoedge.com/?example=aiot-s05-03-pot-setpoint-deadband&board=ifx.psoc_edge_e84.eval_epc2) (อ่านลูกบิด VR1 แล้วเติม deadband เอง)<br>[`aiot-s03-01-board-info`](https://ide.bentoedge.com/?example=aiot-s03-01-board-info) แทน [`aiot-s01-10-board-knows-itself`](https://ide.bentoedge.com/?example=aiot-s01-10-board-knows-itself&board=ifx.psoc_edge_e84.eval_epc2) (ถามบอร์ดว่ามีหลอดและปุ่มอะไร) | อุณหภูมิและความชื้นจริงจาก SHT40: [`heat-humidity-alarm`](https://ide.bentoedge.com/?example=heat-humidity-alarm) · หลอด RGB ของ [`blink-led`](https://ide.bentoedge.com/?example=blink-led) เป็นสีแดง |
| [2](../sessions/s03-eva-sense/README.md) อ่าน ตัดสิน ลงมือ | 9 จาก 14 ตัว | [`aiot-lvgl-sec2-devkit-ex08-hw-adc-display`](https://ide.bentoedge.com/?example=aiot-lvgl-sec2-devkit-ex08-hw-adc-display) แทน [`aiot-s05-03-pot-setpoint-deadband`](https://ide.bentoedge.com/?example=aiot-s05-03-pot-setpoint-deadband&board=ifx.psoc_edge_e84.eval_epc2) (อ่านลูกบิด VR1 แล้วเติม deadband เอง)<br>[`aiot-lvgl-sec2-devkit-ex11-capsense-hardware`](https://ide.bentoedge.com/?example=aiot-lvgl-sec2-devkit-ex11-capsense-hardware) แทน [`aiot-s05-01-capsense-dimmer`](https://ide.bentoedge.com/?example=aiot-s05-01-capsense-dimmer&board=ifx.psoc_edge_e84.eval_epc2) (แถบเลื่อนสัมผัสหรี่ไฟจริง)<br>[`ui-seismic-station`](https://ide.bentoedge.com/?example=ui-seismic-station) แทน [`aiot-s07-01-imu-vibration-monitor`](https://ide.bentoedge.com/?example=aiot-s07-01-imu-vibration-monitor&board=ifx.psoc_edge_e84.eval_epc2) (วัดการสั่นจาก BMI270)<br>[`discomfort-hysteresis-alarm`](https://ide.bentoedge.com/?example=discomfort-hysteresis-alarm) แทน [`aiot-s12-06-sense-decide-act-report`](https://ide.bentoedge.com/?example=aiot-s12-06-sense-decide-act-report&board=ifx.psoc_edge_e84.eval_epc2) (วัด SHT40 จริง ตัดสินสองเกณฑ์ สั่งไฟ แล้วต่อขั้นรายงานด้วย [`aiot-s10-03-connect-and-publish`](https://ide.bentoedge.com/?example=aiot-s10-03-connect-and-publish))<br>[`ui-sensor-dashboard`](https://ide.bentoedge.com/?example=ui-sensor-dashboard) แทน [`aiot-s01-12-every-sense-at-once`](https://ide.bentoedge.com/?example=aiot-s01-12-every-sense-at-once&board=ifx.psoc_edge_e84.eval_epc2) (ทุกเซนเซอร์ของ Dev Kit บนจอเดียว)<br>ไฟล์ `s03_field_watch.py` แก้ตามข้อ 3 | เกณฑ์จากอากาศจริงแทนลูกบิด: [`discomfort-hysteresis-alarm`](https://ide.bentoedge.com/?example=discomfort-hysteresis-alarm) (สองเกณฑ์กับตัวแปรสถานะ แบบเดียวกับเครื่องสถานะของกิจกรรม 4) · ไฟสถานะบนจอไฟ RGB: [`aiot-lvgl-sec2-devkit-ex05-gpio-dashboard`](https://ide.bentoedge.com/?example=aiot-lvgl-sec2-devkit-ex05-gpio-dashboard) |
| [3](../sessions/s04-eva-edge-ai/README.md) Edge AI บนบอร์ด | 10 จาก 12 ตัว | [`discomfort-hysteresis-alarm`](https://ide.bentoedge.com/?example=discomfort-hysteresis-alarm) แทน [`aiot-s12-06-sense-decide-act-report`](https://ide.bentoedge.com/?example=aiot-s12-06-sense-decide-act-report&board=ifx.psoc_edge_e84.eval_epc2) (วัด SHT40 จริง ตัดสินสองเกณฑ์ สั่งไฟ แล้วต่อขั้นรายงานด้วย [`aiot-s10-03-connect-and-publish`](https://ide.bentoedge.com/?example=aiot-s10-03-connect-and-publish))<br>[`ui-seismic-station`](https://ide.bentoedge.com/?example=ui-seismic-station) แทน [`aiot-s07-01-imu-vibration-monitor`](https://ide.bentoedge.com/?example=aiot-s07-01-imu-vibration-monitor&board=ifx.psoc_edge_e84.eval_epc2) (วัดการสั่นจาก BMI270)<br>ไฟล์ `s03_field_watch.py` แก้ตามข้อ 3 | เรดาร์ 60 GHz: [`devkit-04-radar-presence`](https://ide.bentoedge.com/?example=devkit-04-radar-presence) และจอ [`hmi-ai-room-presence`](https://ide.bentoedge.com/?example=hmi-ai-room-presence) (ไม่ใช้โมเดล) · เสียงไอ สัญญาณเตือน ไซเรน: [`devkit-16-edge-ai-sound-events`](https://ide.bentoedge.com/?example=devkit-16-edge-ai-sound-events) |
| [4](../sessions/s05-mqtt-mqtts/README.md) MQTT และ MQTTs | 11 จาก 12 ตัว | [`aiot-s11-06-secure-publish-loop`](https://ide.bentoedge.com/?example=aiot-s11-06-secure-publish-loop) แทน [`aiot-s11-07-real-reading-over-tls`](https://ide.bentoedge.com/?example=aiot-s11-07-real-reading-over-tls&board=ifx.psoc_edge_e84.eval_epc2) (ส่งผ่าน TLS แล้วใส่ `sensors.sht40.temperature()` ลง payload)<br>ไฟล์ `s03_field_watch.py` แก้ตามข้อ 3<br>ไฟล์ `s05_scene_tls_publish.py` แก้ตามข้อ 3 | ส่งอุณหภูมิจริงขึ้น broker · MQTTs ทาง B (`tesaiot`) ใช้บน Dev Kit ได้: [`aiot-s11-05-wait-for-connected`](https://ide.bentoedge.com/?example=aiot-s11-05-wait-for-connected) |
| [5](../sessions/s06-reterminal-hmi/README.md) reTerminal และ Smart HMI | 18 จาก 20 ตัว · อีก 2 ตัวใช้บน reTerminal เหมือนเดิม | ไม่ต้องสลับ | ความสามารถเพิ่มเติม B ใช้ Dev Kit แทน Eva Kit และเลือก [`hmi-farm-scene-basic`](https://ide.bentoedge.com/?example=hmi-farm-scene-basic) ได้ด้วย · จอฟาร์ม 3 ระดับรุ่น Dev Kit: [`hmi-farm-3level-devkit`](https://ide.bentoedge.com/?example=hmi-farm-3level-devkit) |
| [6](../sessions/s07-modbus-link/README.md) Modbus TCP และสายสนาม | 7 จาก 8 ตัว | [`aiot-s10-03-connect-and-publish`](https://ide.bentoedge.com/?example=aiot-s10-03-connect-and-publish) แทน [`aiot-s10-08-real-sensor-leaves-the-board`](https://ide.bentoedge.com/?example=aiot-s10-08-real-sensor-leaves-the-board&board=ifx.psoc_edge_e84.eval_epc2) (ส่งขึ้น broker แล้วใส่ `sensors.sht40.temperature()` แทนเลขที่แต่ง)<br>ไฟล์ `eva_field_node.py` แก้ตามข้อ 3 | Modbus TCP บน Dev Kit เอง: [`modbus-tank-pump`](https://ide.bentoedge.com/?example=modbus-tank-pump), [`modbus-register-browser`](https://ide.bentoedge.com/?example=modbus-register-browser) ต่อพอร์ต Modbus ที่แผงต่อบอร์ดแสดง (บรรทัด `PLC_PORT`) แบบเดียวกับ reTerminal |
| [7](../sessions/s08-boss-first-iot-app/README.md) งานรวมใหญ่: IoT App ตัวแรก | 9 จาก 15 ตัว · อีก 1 ตัวใช้บน reTerminal เหมือนเดิม | [`aiot-s10-03-connect-and-publish`](https://ide.bentoedge.com/?example=aiot-s10-03-connect-and-publish) แทน [`aiot-s10-08-real-sensor-leaves-the-board`](https://ide.bentoedge.com/?example=aiot-s10-08-real-sensor-leaves-the-board&board=ifx.psoc_edge_e84.eval_epc2) (ส่งขึ้น broker แล้วใส่ `sensors.sht40.temperature()` แทนเลขที่แต่ง)<br>[`aiot-s11-06-secure-publish-loop`](https://ide.bentoedge.com/?example=aiot-s11-06-secure-publish-loop) แทน [`aiot-s11-07-real-reading-over-tls`](https://ide.bentoedge.com/?example=aiot-s11-07-real-reading-over-tls&board=ifx.psoc_edge_e84.eval_epc2) (ส่งผ่าน TLS แล้วใส่ `sensors.sht40.temperature()` ลง payload)<br>[`ui-sensor-dashboard`](https://ide.bentoedge.com/?example=ui-sensor-dashboard) แทน [`aiot-s01-12-every-sense-at-once`](https://ide.bentoedge.com/?example=aiot-s01-12-every-sense-at-once&board=ifx.psoc_edge_e84.eval_epc2) (ทุกเซนเซอร์ของ Dev Kit บนจอเดียว)<br>[`aiot-lvgl-sec2-devkit-ex08-hw-adc-display`](https://ide.bentoedge.com/?example=aiot-lvgl-sec2-devkit-ex08-hw-adc-display) แทน [`aiot-s05-03-pot-setpoint-deadband`](https://ide.bentoedge.com/?example=aiot-s05-03-pot-setpoint-deadband&board=ifx.psoc_edge_e84.eval_epc2) (อ่านลูกบิด VR1 แล้วเติม deadband เอง)<br>[`aiot-lvgl-sec2-devkit-ex11-capsense-hardware`](https://ide.bentoedge.com/?example=aiot-lvgl-sec2-devkit-ex11-capsense-hardware) แทน [`aiot-s05-01-capsense-dimmer`](https://ide.bentoedge.com/?example=aiot-s05-01-capsense-dimmer&board=ifx.psoc_edge_e84.eval_epc2) (แถบเลื่อนสัมผัสหรี่ไฟจริง)<br>ไฟล์ `eva_field_node.py` แก้ตามข้อ 3 | อุปกรณ์ภาคสนามส่งอุณหภูมิจริง · Dev Kit อ่าน PLC เองได้ด้วย [`modbus-tank-pump`](https://ide.bentoedge.com/?example=modbus-tank-pump) |
| [8](../sessions/s09-scene-user/README.md) เป็นผู้ใช้ BENTO Scene | 20 จาก 20 ตัว | ไม่ต้องสลับ | จับคู่ Dev Kit ด้วย `mqtt.pair(...)` แบบ Eva Kit · แถวที่ Eva Kit เปิดไม่ได้แต่ Dev Kit เปิดได้: [`hmi-healthcare-scene-basic`](https://ide.bentoedge.com/?example=hmi-healthcare-scene-basic), [`hmi-farm-scene-basic`](https://ide.bentoedge.com/?example=hmi-farm-scene-basic) |
| [9](../sessions/s10-scene-missions/README.md) ภารกิจของหน้างาน | 22 จาก 22 ตัว | ไม่ต้องสลับ | แถวระดับกลางที่ใช้ Modbus รันบน Dev Kit ได้: [`hmi-machine-control-scene-mid`](https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid), [`hmi-farm-scene-mid`](https://ide.bentoedge.com/?example=hmi-farm-scene-mid), [`modbus-register-browser`](https://ide.bentoedge.com/?example=modbus-register-browser) |
| [10](../sessions/s11-scene-integration/README.md) เอา IoT App เข้า Scene | 27 จาก 29 ตัว | [`ui-seismic-station`](https://ide.bentoedge.com/?example=ui-seismic-station) แทน [`aiot-s07-01-imu-vibration-monitor`](https://ide.bentoedge.com/?example=aiot-s07-01-imu-vibration-monitor&board=ifx.psoc_edge_e84.eval_epc2) (วัดการสั่นจาก BMI270)<br>[`aiot-s10-03-connect-and-publish`](https://ide.bentoedge.com/?example=aiot-s10-03-connect-and-publish) แทน [`aiot-s10-08-real-sensor-leaves-the-board`](https://ide.bentoedge.com/?example=aiot-s10-08-real-sensor-leaves-the-board&board=ifx.psoc_edge_e84.eval_epc2) (ส่งขึ้น broker แล้วใส่ `sensors.sht40.temperature()` แทนเลขที่แต่ง)<br>ไฟล์ `s11_eva_field_node.py` แก้ตามข้อ 3 | ส่งค่า SHT40 จริงเข้า Scene · Dev Kit อ่าน PLC ของ Scene เองได้ด้วย [`modbus-line-overview`](https://ide.bentoedge.com/?example=modbus-line-overview) |
| [11](../sessions/s12-mobile-app/README.md) Mobile App ฝั่งผู้จัดการ | 4 จาก 4 ตัว | ไฟล์ `s11_eva_field_node.py` แก้ตามข้อ 3 | ถ้าแก้ไฟล์คาบ 11 ให้ส่งอุณหภูมิ มือถือจะเห็นค่าจริงของห้อง |
| [12](../sessions/s13-mvp-sprint/README.md) สปรินต์ MVP | 13 จาก 14 ตัว | [`discomfort-hysteresis-alarm`](https://ide.bentoedge.com/?example=discomfort-hysteresis-alarm) แทน [`aiot-s12-06-sense-decide-act-report`](https://ide.bentoedge.com/?example=aiot-s12-06-sense-decide-act-report&board=ifx.psoc_edge_e84.eval_epc2) (วัด SHT40 จริง ตัดสินสองเกณฑ์ สั่งไฟ แล้วต่อขั้นรายงานด้วย [`aiot-s10-03-connect-and-publish`](https://ide.bentoedge.com/?example=aiot-s10-03-connect-and-publish)) | ทดสอบกิจกรรม 2 (ยืนยัน N รอบ) กับค่าจริงที่แกว่งเองได้ด้วย [`discomfort-hysteresis-alarm`](https://ide.bentoedge.com/?example=discomfort-hysteresis-alarm) |
| [13](../sessions/s14-hardening/README.md) เสถียรและปลอดภัย | 10 จาก 11 ตัว | [`aiot-s11-06-secure-publish-loop`](https://ide.bentoedge.com/?example=aiot-s11-06-secure-publish-loop) แทน [`aiot-s11-07-real-reading-over-tls`](https://ide.bentoedge.com/?example=aiot-s11-07-real-reading-over-tls&board=ifx.psoc_edge_e84.eval_epc2) (ส่งผ่าน TLS แล้วใส่ `sensors.sht40.temperature()` ลง payload)<br>ไฟล์ `s05_scene_tls_publish.py` แก้ตามข้อ 3 | ชิป OPTIGA Trust M ของจริง อ่านอย่างเดียว: [`optiga-chip-info`](https://ide.bentoedge.com/?example=optiga-chip-info), [`optiga-certificate`](https://ide.bentoedge.com/?example=optiga-certificate), [`optiga-random`](https://ide.bentoedge.com/?example=optiga-random) (ข้อ 5) |
| [14](../sessions/s15-demo-day/README.md) Demo Day | 7 จาก 9 ตัว | [`discomfort-hysteresis-alarm`](https://ide.bentoedge.com/?example=discomfort-hysteresis-alarm) แทน [`aiot-s12-06-sense-decide-act-report`](https://ide.bentoedge.com/?example=aiot-s12-06-sense-decide-act-report&board=ifx.psoc_edge_e84.eval_epc2) (วัด SHT40 จริง ตัดสินสองเกณฑ์ สั่งไฟ แล้วต่อขั้นรายงานด้วย [`aiot-s10-03-connect-and-publish`](https://ide.bentoedge.com/?example=aiot-s10-03-connect-and-publish))<br>[`ui-sensor-dashboard`](https://ide.bentoedge.com/?example=ui-sensor-dashboard) แทน [`aiot-s01-12-every-sense-at-once`](https://ide.bentoedge.com/?example=aiot-s01-12-every-sense-at-once&board=ifx.psoc_edge_e84.eval_epc2) (ทุกเซนเซอร์ของ Dev Kit บนจอเดียว) | สาธิตด้วยค่าจริงของห้อง และ Modbus บนบอร์ด: [`modbus-tank-pump`](https://ide.bentoedge.com/?example=modbus-tank-pump) |

### เรื่องที่ต้องรู้เพิ่มบางคาบ

- **คาบ 4:** โมเดลบน Dev Kit อาจไม่ตรงกับ Eva Kit ให้รัน `s04_confidence_gate.py` ก่อน จอจะบอกชื่อโมเดลที่บอร์ดเรามีจริง ถ้าอยากรู้รุ่นของโมเดลที่ติดตั้งไว้ เปิด [`devkit-20-edge-ai-deployed-models`](https://ide.bentoedge.com/?example=devkit-20-edge-ai-deployed-models)
- **คาบ 5 งานรวม:** ทาง B ใช้โมดูล `tesaiot` ซึ่ง Dev Kit มี ส่วนทาง A ใช้ `mqtt.connect(tls=True)` ไม่ใส่ที่อยู่หรือพอร์ต (จับคู่ตอน Scene เปิด TLS) ถ้าจอขึ้นว่า "ต่อ TLS ไม่ได้" ซ้ำทุก 10 วินาทีทั้งที่จับคู่แล้ว ให้ไปทาง B
- **คาบ 7 ถึง 11 ใช้ Modbus บน Dev Kit:** บน Scene ที่ติดตั้งใหม่ เซิร์ฟเวอร์ Modbus ของแต่ละระบบปิดอยู่ ที่ Scene กด **ตั้งค่า** › **การเชื่อมต่อ** › **ความปลอดภัย** › เลื่อนลงถึง **การเข้าถึง Modbus** › ช่อง **ระบบ** เลือกระบบของเรา › เปิดสวิตช์ **เปิดเซิร์ฟเวอร์ Modbus ของระบบนี้** › ช่อง **เพิ่มที่อยู่** ใส่ IP ของ Dev Kit แบบเดียวกับ IP ของ reTerminal › กด ✕ แล้วคัดลอก 5 บรรทัดจากแผงต่อบอร์ดใหม่ (ก่อนเปิด กล่องให้ `PLC_PORT = 0`) ขั้นเต็มอยู่ใน [คาบ 10](../sessions/s10-scene-missions/README.md) เตรียมสนาม (ภาพทีละขั้น: [เปิดเซิร์ฟเวอร์ Modbus ทีละคลิก](../sessions/s10-scene-missions/README.md#modbus-on))
- **คาบ 9 และ 11 จับคู่:** Dev Kit ใช้ `timeout_ms=` เป็นมิลลิวินาทีแบบ Eva Kit ส่วน reTerminal ใช้ `timeout=` เป็นวินาที อย่าสลับกัน
- **จับคู่บอร์ดแล้วย้ายระบบ (ลองบน Dev Kit จริงแล้ว):** บอร์ดจำการจับคู่ได้ครั้งละหนึ่งระบบ ย้ายไปจับคู่กับระบบอื่นแล้วกลับมา ต้องจับคู่ใหม่ · แค่เปิดระบบอื่นที่ยังไม่จับคู่แล้วกลับมา ไม่ต้องจับคู่ใหม่ แต่โปรแกรมหลุด ต้องกด Run อีกครั้ง (โปรแกรมที่สั่ง connect ครั้งเดียวไม่ต่อกลับเอง) · ติดขัด: Scene ขึ้น **เชื่อมต่อไม่ได้: ชื่อผู้ใช้หรือรหัสผ่านไม่ถูกต้อง หรือ Scene ไม่รับการเชื่อมต่อแบบไม่มีรหัสจากเครือข่าย** (โปรแกรมพิมพ์ `connect False`) หลังย้ายระบบ = จับคู่ใหม่
- **โบรกเกอร์ห้องเรียน (broker.bentoedge.com):** ใช้ได้กับ Dev Kit เฟิร์มแวร์ 2.8.6 ที่พอร์ต `1884` ดูโค้ดและค่าใน [กล่องโบรกเกอร์ห้องเรียน](CLASS_BROKER_th.md)
- **คาบ 5, 11, 14 เมื่อเปิด TLS:** ใช้เฟิร์มแวร์ Dev Kit 2.8.5 ขึ้นไป Scene 0.6.7 ขึ้นไปไม่รับ Dev Kit รุ่นเก่ากว่าที่จับคู่ตอนโหมด TLS ของโบรกเกอร์เปิด อัปเดตก่อนแล้วจึงจับคู่ บอร์ดที่จับคู่ไว้แล้วใช้ต่อได้ (ขั้นจับคู่เองยังไม่เข้ารหัส)
- **คาบ 14 ความสามารถเพิ่มเติม:** กุญแจของ Dev Kit อยู่ในชิป OPTIGA ไม่ใช่หน้า Secure Core ของ Eva Kit ให้เปิด [`optiga-chip-info`](https://ide.bentoedge.com/?example=optiga-chip-info) กับ [`optiga-certificate`](https://ide.bentoedge.com/?example=optiga-certificate) ดูเลขประจำชิปและใบรับรองจากโรงงาน แล้วอธิบายว่าใบนี้ต่างจากใบรับรองที่ Scene ออกให้ตอนใช้ mTLS อย่างไร ทั้งสองตัวอย่างอ่านอย่างเดียว ขั้นที่ใช้ `mqtt.enrol()` ในคาบ 14 ทำบน Eva Kit เท่านั้น **ห้ามเรียก `mqtt.enrol()` บน Dev Kit** ในคอร์สนี้

**ยังไม่มี reTerminal?** ตัวอย่างในใบงานที่รันบน reTerminal ได้มี 74 ตัว Dev Kit เปิดได้ 70 ตัว อีก 1 ตัวมีตัวสลับในตารางข้างบนแล้ว ตัวที่ทำมาเฉพาะ reTerminal คือ [`hmi-farm-3level-reterminal`](https://ide.bentoedge.com/?example=hmi-farm-3level-reterminal), [`hmi-industry-3level-reterminal`](https://ide.bentoedge.com/?example=hmi-industry-3level-reterminal), [`rt-keys-was-pressed`](https://ide.bentoedge.com/?example=rt-keys-was-pressed) จอฟาร์ม 3 ระดับมีรุ่น Dev Kit คือ [`hmi-farm-3level-devkit`](https://ide.bentoedge.com/?example=hmi-farm-3level-devkit) ส่วนตัวอื่นใช้แถว Smart HMI ของสายเดียวกันที่ Dev Kit เปิดได้แทน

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
