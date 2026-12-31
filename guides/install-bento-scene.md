# ติดตั้ง BENTO Scene (ทำครั้งเดียว)

ก่อนคาบ 1 · รับไฟล์ติดตั้งและ `SHA256SUMS` จากโค้ชใน [Creative & Sharing Space](https://space.bentoedge.com) · Windows ใช้ตัวติดตั้งชนิด `setup.exe` ไม่ใช้ `.msi` · [กลับหน้าหลักคอร์ส](../index.html)

**ผู้เรียนต้องใช้ BENTO Scene 0.9.8 ขึ้นไป** (ดูเลขรุ่นที่ **ตั้งค่า** › **เกี่ยวกับ** ถ้าเก่ากว่านี้ กด **ตรวจหาอัปเดต** ในหน้าเดียวกัน แล้วทำตามจอ หรือติดตั้งไฟล์รุ่นใหม่จากโค้ช)

ตรวจลายนิ้วมือไฟล์ก่อน ตัวเลขสองชุดต้องตรงกันทุกหลัก แล้วติดตั้ง

- Windows:
  - เปิด **File Explorer** ไปที่โฟลเดอร์ของไฟล์ติดตั้ง
  - เปิด **PowerShell** ที่โฟลเดอร์นั้น (คลิกขวาที่ว่าง แล้วเลือก **Open in Terminal**)
  - พิมพ์ `Get-FileHash <ชื่อไฟล์ติดตั้งที่แจก> -Algorithm SHA256` แล้ว Enter
  - เทียบกับบรรทัดของไฟล์เดียวกันใน `SHA256SUMS` ไม่ตรง อย่าเปิดไฟล์
  - ดับเบิลคลิกไฟล์ติดตั้ง
  - ทำตามหน้าต่างติดตั้งจนจบ ถ้า Windows เตือนหรือถามสิทธิ์ อย่าเดา เรียกโค้ช
- macOS ก่อนข้อ 1:
  - ให้ไฟล์ `.dmg` และ `SHA256SUMS` อยู่ในโฟลเดอร์ **Downloads**
  - กด Cmd+Space พิมพ์ `Terminal` แล้ว Enter
  - พิมพ์ `cd ~/Downloads` แล้ว Enter

1) เทอร์มินัล: พิมพ์ `shasum -a 256 BENTO-Scene_*_macos-aarch64.dmg` แล้ว Enter
2) เทอร์มินัล: พิมพ์ `grep dmg SHA256SUMS` แล้ว Enter
3) เทอร์มินัล: เทียบ 2 บรรทัด ต้องตรงกันทุกหลัก ไม่ตรง อย่าเปิดไฟล์

<img src="../slides/img/steps/s09/s09-r-i1.webp" alt="หน้าต่าง Terminal บน macOS คำสั่ง shasum เลข 1 คำสั่ง grep เลข 2 ลายนิ้วมือสองบรรทัดตรงกันในกรอบ เลข 3" width="720">

ภาพจาก macOS (ไฟล์ติดตั้งรุ่น 0.7.4) เลขในภาพตรงกับขั้น กล่องทึบปิดชื่อเครื่อง

4) Finder: ดับเบิลคลิกไฟล์ `.dmg` ใน Downloads ในหน้าต่างที่เปิดขึ้น ลาก **BENTO Scene** ไปวางบน **Applications**

<img src="../slides/img/steps/s09/s09-r-i2.webp" alt="หน้าต่าง BENTO Scene จากไฟล์ dmg บน macOS ไอคอน BENTO Scene เลข 4" width="520">

ภาพจาก macOS เลขในภาพตรงกับขั้น

ควรเห็น **BENTO Scene** อยู่ในโฟลเดอร์ **Applications** ถ้า macOS ไม่ยอมเปิด:

  - เปิด **System Settings**
  - กด **Privacy & Security**
  - กด **Open Anyway**

**เปิดแอป:** Windows จากเมนู Start · macOS จาก Applications · ดูเลขรุ่นที่ **ตั้งค่า** › **เกี่ยวกับ**
