# สนามของฉัน: หน้างานเดียวตลอดเทอม

ทุกคาบตั้งแต่คาบ 2 มีกิจกรรม **สนามของฉัน** ท้ายคาบ เอาเรื่องที่เพิ่งเรียนไปใช้กับหน้างานใน BENTO Scene ที่ตรงกับปัญหาจริงของกลุ่ม คนในกลุ่มใช้ Scene เดียวกัน ช่วยกันอ่านภารกิจและไล่โค้ดได้ แต่แต่ละคนเลือกภารกิจและทำงานของตัวเอง งานที่ส่งจึงเป็นของแต่ละคน

## กลุ่มและหน้างาน

| กลุ่ม | ระบบใน Scene | ตัวอย่างบน Eva Kit | ตัวอย่างบน reTerminal และ BENTO Emulator | ภารกิจที่ใช้ได้ |
|---|---|---|---|---|
| A โรงงาน | ส่วนเครื่องจักรโรงงาน | [`hmi-machine-control-scene-basic`](https://ide.bentoedge.com/?example=hmi-machine-control-scene-basic) | [`hmi-machine-control-scene-mid`](https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid) | `curtain_stop` |
| B ฟาร์มและบ่อปลา | ฟาร์มผัก | [`hmi-farm-scene-basic`](https://ide.bentoedge.com/?example=hmi-farm-scene-basic) | [`hmi-farm-scene-mid`](https://ide.bentoedge.com/?example=hmi-farm-scene-mid) | `auto_fill`, `plc_offline` |
| C ดูแลผู้สูงอายุ | หอผู้ป่วย หรือเครื่องมือแพทย์ | [`hmi-healthcare-scene-mid`](https://ide.bentoedge.com/?example=hmi-healthcare-scene-mid) | [`hmi-healthcare-scene-mid`](https://ide.bentoedge.com/?example=hmi-healthcare-scene-mid) หรือ [`hmi-medical-devices-scene-mid`](https://ide.bentoedge.com/?example=hmi-medical-devices-scene-mid) | `fridge_excursion`, `pressor_handover` (ผ่านการทดสอบกับ Scene จำลอง) |
| D1 สแกนและ dashboard | ร้านค้า | [`hmi-pos-scene-mid`](https://ide.bentoedge.com/?example=hmi-pos-scene-mid) | [`hmi-pos-scene-mid`](https://ide.bentoedge.com/?example=hmi-pos-scene-mid) | `fridge_door` |
| D2 ส่งต่อกะและออเดอร์ | ปั๊มน้ำมัน หรือร้านค้า | [`hmi-fuel-station-scene-mid`](https://ide.bentoedge.com/?example=hmi-fuel-station-scene-mid) | [`hmi-fuel-station-scene-mid`](https://ide.bentoedge.com/?example=hmi-fuel-station-scene-mid) หรือ [`hmi-pos-scene-mid`](https://ide.bentoedge.com/?example=hmi-pos-scene-mid) | `order_fuel` (ผ่านการทดสอบกับ Scene จำลอง), `fridge_door` |

กลุ่ม A และ B ใช้ตัวอย่างระดับกลางบน Eva Kit ไม่ได้ จึงใช้ระดับพื้นฐานบน Eva Kit และระดับกลางบน reTerminal หรือ BENTO Emulator ภารกิจที่ไม่มีวงเล็บผ่านการทดสอบสดกับ Scene จริงแล้ว (Scene 0.6.9) ส่วนที่มีวงเล็บใช้ได้ แต่ให้จดผลที่ได้จริง

## สี่ขั้นของทุกคาบ

1. **ทาย:** ใน Scene เปิดระบบของกลุ่ม แท็บ **ภารกิจ** เลือกภารกิจของตัวเอง อ่านทุกข้อ แล้วเขียนว่าบอร์ดต้องเห็นอะไร และต้องส่งอะไรภายในกี่วินาที
2. **รันและสืบ:** เปิดตัวอย่างของกลุ่มใน IDE กด Ctrl+F (Mac ⌘F) ค้น `def on_` ไปที่ฟังก์ชัน `on_<id ของภารกิจ>()` อ่านว่ามันใช้ค่าอะไรตัดสิน แล้ววาง 5 บรรทัดจากแผง **ต่อบอร์ด** ทับหัวไฟล์ กด **Run on Emulator** แบบกิจกรรม 1 ของ [คาบ 1](../sessions/s01-foundation/README.md)
3. **แก้ให้เป็นของฉัน:** แก้หนึ่งอย่างตามเรื่องของคาบนั้น (หัวข้อ "วันนี้เน้น" ในใบงานแต่ละคาบ)
4. **ให้ภารกิจตัดสิน:** แท็บ **ภารกิจ** กด **เริ่ม** แล้วดูผล ไม่ผ่านก็ได้ ขอให้บอกได้ว่าไม่ผ่านเพราะอะไร

## ส่งอะไร

ภาพหน้าจอแท็บภารกิจ ภาพโค้ดฟังก์ชัน `on_<id ของภารกิจ>()` ที่แก้ และคำอธิบาย 2–3 ประโยคว่าแก้อะไร เพราะอะไร ใส่ในกล่องคำตอบ **สนามของฉัน** ของใบงานคาบนั้น
