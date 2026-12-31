# สนามของฉัน: หน้างานเดียวตลอดเทอม

ทุกคาบตั้งแต่คาบ 2 มีกิจกรรม **สนามของฉัน** ท้ายคาบ เอาเรื่องที่เพิ่งเรียนไปใช้กับหน้างานใน BENTO Scene ที่ตรงกับปัญหาจริงของกลุ่ม คนในกลุ่มใช้ Scene เดียวกัน ช่วยกันอ่านภารกิจและไล่โค้ดได้ แต่แต่ละคนเลือกภารกิจและทำงานของตัวเอง งานที่ส่งจึงเป็นของแต่ละคน

## กลุ่มและหน้างาน

| กลุ่ม | ระบบใน Scene | ตัวอย่างบน Eva Kit | ตัวอย่างบน reTerminal และ BENTO Emulator | ภารกิจที่ใช้ได้ |
|---|---|---|---|---|
| A โรงงาน | ส่วนเครื่องจักรโรงงาน | [`hmi-machine-control-scene-basic`](https://ide.bentoedge.com/?example=hmi-machine-control-scene-basic) | [`hmi-machine-control-scene-mid`](https://ide.bentoedge.com/?example=hmi-machine-control-scene-mid) | `curtain_stop` |
| B ฟาร์มและบ่อปลา | ฟาร์มผัก | [`hmi-farm-scene-basic`](https://ide.bentoedge.com/?example=hmi-farm-scene-basic) | [`hmi-farm-scene-mid`](https://ide.bentoedge.com/?example=hmi-farm-scene-mid) | `fail_safe_soil` (ผ่านบน Emulator), `auto_fill` และ `plc_offline` (ใช้ PLC ขั้น 4 จึงทำบน reTerminal ตั้งแต่คาบ 9) |
| C ดูแลผู้สูงอายุ | หอผู้ป่วย หรือเครื่องมือแพทย์ | [`hmi-healthcare-scene-mid`](https://ide.bentoedge.com/?example=hmi-healthcare-scene-mid) | [`hmi-healthcare-scene-mid`](https://ide.bentoedge.com/?example=hmi-healthcare-scene-mid) หรือ [`hmi-medical-devices-scene-mid`](https://ide.bentoedge.com/?example=hmi-medical-devices-scene-mid) | `fridge_excursion` (ตรวจนานราว 12 นาทีที่ ×1), `pressor_handover` |
| D1 สแกนและ dashboard | ร้านค้า | [`hmi-pos-scene-mid`](https://ide.bentoedge.com/?example=hmi-pos-scene-mid) | [`hmi-pos-scene-mid`](https://ide.bentoedge.com/?example=hmi-pos-scene-mid) | `fridge_door` |
| D2 ส่งต่อกะและออเดอร์ | ปั๊มน้ำมัน หรือร้านค้า | [`hmi-fuel-station-scene-mid`](https://ide.bentoedge.com/?example=hmi-fuel-station-scene-mid) | [`hmi-fuel-station-scene-mid`](https://ide.bentoedge.com/?example=hmi-fuel-station-scene-mid) หรือ [`hmi-pos-scene-mid`](https://ide.bentoedge.com/?example=hmi-pos-scene-mid) | `order_fuel`, `fridge_door` |

กลุ่ม A และ B ใช้ตัวอย่างระดับกลางบน Eva Kit ไม่ได้ จึงใช้ระดับพื้นฐานบน Eva Kit และระดับกลางบน reTerminal หรือ BENTO Emulator ภารกิจ `curtain_stop` ต้องเปิดสวิตช์ 0 และ 1 ของ PLC ก่อน ผลของแต่ละภารกิจดูจากการ์ดผลใน Scene ของกลุ่มเอง โค้ชช่วยอ่านตอนที่ผลไม่ตรงกับที่คาด

## สี่ขั้นของทุกคาบ

1. **ทาย:** ใน Scene เปิดระบบของกลุ่ม แผงล่างขวากดแท็บ **ภารกิจ** หาภารกิจของตัวเอง อ่านชื่อ บรรทัด **เริ่มด้วย … · N ข้อ** และหมายเหตุ **ก่อนเริ่ม:** ถ้ามี แล้วเขียนว่าบอร์ดต้องเห็นอะไรและต้องส่งอะไร (รายการข้อที่ตรวจจะขึ้นหลังกด **เริ่ม**)
2. **รันและสืบ:** เปิดตัวอย่างของกลุ่มใน IDE ในแผง **OUTLINE** ทางขวาของตัวแก้โค้ด คลิก `on_<id ของภารกิจ>()` ตัวแก้โค้ดจะไปที่ฟังก์ชันนั้น อ่านว่ามันใช้ค่าอะไรตัดสิน แล้วรันบน Emulator มี 2 ทาง
   - **Scene แชร์ในเครือข่ายแล้ว (ตั้งแต่คาบ 5):** จับคู่ BENTO IDE (BENTO IDE จำการจับคู่ครั้งล่าสุดเท่านั้น เปลี่ยนไปใช้อีกระบบ หรือกลับมาจากระบบอื่นที่จับคู่ไว้ ให้จับคู่ใหม่ · ถ้าการ์ดใน IDE ยังขึ้นว่าจับคู่แล้ว กด <b>เลิกจับคู่ · Forget</b> ก่อน · Scene ต้องเปิดระบบตรงกับตัวอย่าง) ใน Scene กดป้าย **แชร์แล้ว · เฉพาะที่จับคู่** หน้าต่าง **แชร์และจับคู่** กด **จับคู่ BENTO IDE** ได้รหัส 9 ตัว (ใช้ครั้งเดียว ภายใน 10 นาที) ใน IDE กดปุ่ม **BENTO Scene** บนแถบเครื่องมือ การ์ด **เชื่อมต่อ BENTO Scene** ขึ้น กด **ใช้ 127.0.0.1** พิมพ์รหัส 9 ตัว แล้วกด **จับคู่** จนการ์ดขึ้น **จับคู่กับ … แล้ว** (หรือกด **คัดลอก** ในแถว **127.0.0.1:8083 · IDE บนเครื่องนี้** แล้ววางลงช่อง **ข้อความ QR**) กด **ปิด** แล้วกด **Run on Emulator** โดย **ไม่ต้องแก้หรือวาง 5 บรรทัด** TERMINAL ขึ้น `[Scene] เติมค่าของ … ให้รอบนี้ โค้ดใน editor ไม่เปลี่ยน` จนแผง **ต่อบอร์ด** ขึ้นชื่อบอร์ด เช่น `bento-mc-mid`
   - **Scene ยังเป็น เครื่องนี้เท่านั้น:** ตั้ง **เครื่องนี้เท่านั้น** › กด **จับคู่ BENTO IDE** › ปล่อย `SCENE_IP` ว่าง แล้วกด **Run on Emulator** (ขั้นเต็มอยู่ในกิจกรรม 1 ของ [คาบ 1](../sessions/s01-foundation/README.md) ยังไม่มีปุ่มจับคู่: ตั้งรหัสลับแล้วกด **ยังไม่แชร์**) ไม่ต้องวาง 5 บรรทัด และอย่าพิมพ์ `127.0.0.1` หรือ `localhost` เอง เบราว์เซอร์ที่ยังไม่ได้จับคู่จะได้ `CONNACK refused rc=5`

   **บอร์ดจริง (ลองแล้วจริงบน Eva Kit และ reTerminal):** **จับคู่ BENTO IDE** ช่วยเฉพาะ Emulator บอร์ดต้องจับคู่ของมันเอง ภารกิจยังตัดสินบน Emulator ลำดับคือ

   1\. ใน **BENTO Scene** แชร์ในเครือข่าย และตั้งรหัสลับของเจ้าของ

   2\. ใน **BENTO Scene** กด **จับคู่บอร์ด** ชื่อบอร์ด = `CLIENT` ในโปรแกรม ช่อง **บอร์ดนี้จะทำอะไร** ปล่อย **ส่งค่าและสั่งงานในระบบนี้** (**ส่งค่าแทนอุปกรณ์ในฉาก** ใช้ไม่ได้) ระบบฝึกติ๊กทุกหัวข้อคำสั่งไว้แล้ว ดูว่าหัวข้อที่บอร์ดส่งติ๊กอยู่ และเอาติ๊กออกในหัวข้อที่บอร์ดไม่ควรสั่ง แล้วกด **สร้างรหัส**

   3\. ใน **BENTO IDE** ช่องใต้ TERMINAL สั่ง `import mqtt` แล้ว `mqtt.pair("รหัส", "IP เครื่อง Scene")`

   4\. ใน **BENTO Scene** กด **รับบอร์ดนี้**

   5\. ใน **BENTO IDE** วาง 5 บรรทัดจากแผง **ต่อบอร์ด** ทับบรรทัด 1–6 (บรรทัดแรกเป็น `BROKER =` มี `PREFIX` บรรทัดเดียว) แล้วกด **Program to Device** กด **Replace** (ถ้า IDE ถาม) และกด **OK** ที่ **Upload Successful**

   reTerminal: ชื่อ `bento-rt-board` ติ๊ก `esi/rt1/state` ขั้นใน BENTO IDE ของ reTerminal (รวม Program to Device) ยังไม่ได้ลอง ตอนลองส่งโปรแกรมทาง SSH

   ภาพการจับคู่ทีละคลิกอยู่ในสไลด์คาบ 6: [reTerminal](../slides/v2-s06.html#19) (หน้า 19–22) · [Eva Kit](../slides/v2-s06.html#23) (หน้า 23–25)

   <img src="../slides/img/course/s01-pair-scene.webp" alt="หน้าต่างจับคู่ BENTO IDE ของ Scene เลข 1 ช่องให้โปรแกรมใน BENTO IDE แทนอุปกรณ์ (ปล่อยตามเดิม) เลข 2 รหัส 9 ตัวกับเวลาที่ใช้ได้อีก เลข 3 รายการที่อยู่สำหรับคัดลอก แถวล่างสุดคือ IDE บนเครื่องนี้" width="420">
   <img src="../slides/img/course/s01-pair-ide.webp" alt="การ์ดเชื่อมต่อ BENTO Scene ใน IDE หลังจับคู่แล้ว เลข 1 ปุ่มตรวจการเชื่อมต่อ เลข 2 ชื่อ Scene ที่จับคู่และ PREFIX เลข 3 ปุ่มเปิดใน Scene" width="300">
3. **แก้ให้เป็นของฉัน:** แก้หนึ่งอย่างตามเรื่องของคาบนั้น (หัวข้อ "วันนี้เน้น" ในใบงานแต่ละคาบ)
4. **ให้ภารกิจตัดสิน:** แท็บ **ภารกิจ** กด **เริ่ม** ของภารกิจนั้น ทำตามหมายเหตุ **ก่อนเริ่ม:** ถ้ามี แล้วรอผล ผ่านแล้วจะขึ้น **ผ่าน ครบทุกข้อใน …** ถ้าไม่ผ่าน บรรทัด **ค่าตอนตัดสิน:** บอกค่าที่ทำให้ตก ไม่ผ่านก็ได้ ขอให้บอกได้ว่าไม่ผ่านเพราะอะไร

<img src="../slides/img/course/myscene-1.webp" alt="BENTO Scene 0.6.9 ส่วนเครื่องจักรโรงงาน แท็บภารกิจ การ์ดม่านแสงถูกบัง เครื่องอัดต้องหยุด กับปุ่มเริ่ม เลข 1" width="720">

<img src="../slides/img/course/myscene-2.webp" alt="หลังรัน แผงต่อบอร์ดขึ้นบอร์ด bento-mc-mid เลข 2 และแท็บภารกิจขึ้น ผ่าน ครบทุกข้อใน 1 นาที 0 วินาที เลข 3" width="720">

*เลขในภาพตรงกับขั้น ① การ์ดภารกิจกับปุ่มเริ่ม (ขั้น 1 และ 4) ② บอร์ดจาก Emulator ขึ้นในแผงต่อบอร์ด (ขั้น 2) ③ ผลของภารกิจ (ขั้น 4) ภาพจาก BENTO Scene 0.6.9 ระบบส่วนเครื่องจักรโรงงาน ภารกิจ curtain_stop IP ถูกปิดไว้*

## ส่งอะไร

ภาพหน้าจอแท็บภารกิจ ภาพโค้ดฟังก์ชัน `on_<id ของภารกิจ>()` ที่แก้ และคำอธิบาย 2–3 ประโยคว่าแก้อะไร เพราะอะไร ใส่ในกล่องคำตอบ **สนามของฉัน** ของใบงานคาบนั้น
