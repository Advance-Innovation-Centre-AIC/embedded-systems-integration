#!/usr/bin/env python3
"""Put a "this session at a glance" block at the top of every worksheet.

Usage: python3 tools/add_glance.py
The block sits between <!-- glance --> and <!-- /glance --> right after the
**สไลด์:** line. Rerunning replaces it, so edit the table below and rerun.
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent

# session: (image under slides/img, outcome, do-first, read-first)
GLANCE = {
    "01": ("ex/hmi-elder-care-scene-basic", "จอ Smart HMI ตัวแรกรันบนบอร์ดของเรา และแผนที่สี่ชิ้นของหน้างานที่เราสนใจ",
           "เปิด `blink-led` แล้วกด Run on Emulator", "หน้า \"สี่ชิ้นของระบบ\""),
    "02": ("ex/aiot-s05-03-pot-setpoint-deadband", "อุปกรณ์ภาคสนามตัวแรกบน Eva Kit ที่อ่านค่า ตัดสินใจ และเตือนเองได้",
           "เปิด `aiot-s01-07-ticks-and-beat` แล้วกด Run on Emulator", "หน้า \"ลูปเดียว หลายจังหวะ\""),
    "03": ("ex/hmi-ai-cough-monitor", "AI บนบอร์ดที่ตอบได้สามแบบ ใช่ ไม่แน่ใจ และไม่ใช่",
           "เปิด `hmi-ai-cough-monitor` แล้วกด Run on Emulator", "หน้า \"ประตูความมั่นใจ\""),
    "04": ("ex/aiot-s10-03-connect-and-publish", "Eva Kit ส่งค่าจริงขึ้น broker และส่งแบบเข้ารหัสเข้า BENTO Scene ได้",
           "เปิด `aiot-s10-03-connect-and-publish` แล้วกด Run on Emulator", "หน้า \"broker และ topic\""),
    "05": ("ex/hmi-ambient-dune", "จอ HMI ของเราเองบน reTerminal ที่ปรับหน้าตาใน HMI Studio",
           "เปิด `hmi-ambient-dune` แล้วกด Run on Emulator", "หน้า \"Python สั่ง LVGL วาด\""),
    "06": ("ex/modbus-tank-pump", "reTerminal อ่านและสั่ง PLC ด้วย Modbus TCP และแสดงค่าจาก Eva Kit",
           "เปิด `modbus-tank-pump` แล้วกด Run on Emulator", "หน้า \"รีจิสเตอร์สี่ชนิดของ Modbus\""),
    "07": ("ex/tiny-tank", "IoT App ตัวแรกของเรา Eva Kit กับ reTerminal ที่สาธิตจบได้ใน 3 นาที",
           "เปิดคู่ไฟล์ของคาบ 6 แล้วแก้ทีละจุด", "หน้า \"เครื่องสถานะ\""),
    "08": ("ex/hmi-industry-scene-basic", "reTerminal จับคู่กับ BENTO Scene ของเราจนป้ายขึ้น LIVE",
           "เปิด `hmi-industry-scene-basic` แล้วกด Run on Emulator", "หน้า \"ปุ่มและแผงของ Scene\""),
    "09": ("ex/hmi-machine-control-scene-mid", "จอหน้างานที่ผ่านภารกิจที่ Scene ตัดสินผลเอง",
           "เปิด `hmi-machine-control-scene-mid` แล้วกด Run on Emulator", "หน้า \"ภาษาสถานะ\""),
    "10": ("ex/hmi-datacenter-scene-mid", "ต้นแบบ v0 ที่ Eva Kit, reTerminal และ Scene ทำงานพร้อมกัน",
           "เปิด `examples/s10_eva_field_node.py` แล้วตั้ง `SCENE_IP`", "หน้า \"กติกาชื่อ topic\""),
    "11": ("course/app-template-demo", "แอปบนมือถือที่ดูค่าจริงจากหน้างานและสั่งงานได้ 1 คำสั่ง",
           "เปิดแม่แบบแอปในโหมดทดลอง (`?mode=demo`)", "หน้า \"คำสั่งต้องมีคำยืนยัน\""),
    "12": ("ex/hmi-logistics-scene-basic", "MVP ระดับ 1 ที่คนจริงได้ลองใช้แล้ว",
           "เปิด `aiot-s12-06-sense-decide-act-report` แล้วกด Run on Emulator", "หน้า \"ทดสอบกับผู้ใช้\""),
    "13": ("ex/aiot-s12-05-hmi-survives-offline", "MVP ที่หลุดแล้วต่อเองได้ และจอบอกได้เมื่อข้อมูลขาด",
           "เปิด `aiot-s12-03-reconnect-backoff` แล้วกด Run on Emulator", "หน้า \"heartbeat\""),
    "14": ("guide/m_tiny_01_open_scene_th_dark", "การสาธิต MVP 5 นาทีที่เราอธิบายได้ทุกชิ้น",
           "ซ้อมสาธิตกับเพื่อน 1 รอบ จับเวลา", "หน้า \"ลำดับสาธิต 5 นาที\""),
}

BLOCK = """<!-- glance -->
<img src="../../slides/img/{img}.webp" alt="ภาพหน้าจอของจริงที่เกี่ยวกับคาบนี้" width="560">

**ตอนจบคาบ เราจะได้:** {outcome}

| ชอบลงมือก่อน | ชอบอ่านหลักก่อน | ชอบดูตัวอย่างก่อน |
|---|---|---|
| {do} | อ่าน{read} ในสไลด์ก่อน แล้วค่อยเริ่มด่าน 1 | ดูภาพด้านบน แล้วบอกตัวเองว่าจอนี้ตอบคำถามอะไรให้คนหน้างาน |

ติดตรงไหนแล้วไม่อยากถามหน้าห้อง ส่งข้อความหาโค้ชได้เลย
<!-- /glance -->"""


def main():
    for nn, (img, outcome, do, read) in GLANCE.items():
        f = next((ROOT / "sessions").glob(f"s{nn}-*/README.md"))
        if not (ROOT / "slides" / "img" / f"{img}.webp").is_file():
            raise SystemExit(f"missing image for s{nn}: {img}")
        text = f.read_text(encoding="utf-8")
        text = re.sub(r"\n<!-- glance -->.*?<!-- /glance -->\n", "\n", text, flags=re.S)
        block = BLOCK.format(img=img, outcome=outcome, do=do, read=read)
        text, n = re.subn(r"(^\*\*สไลด์:\*\*[^\n]*\n)", lambda m: m.group(1) + "\n" + block + "\n", text, count=1, flags=re.M)
        if n != 1:
            raise SystemExit(f"no **สไลด์:** line in {f}")
        f.write_text(text, encoding="utf-8")
        print("glance", f.relative_to(ROOT))


if __name__ == "__main__":
    main()
