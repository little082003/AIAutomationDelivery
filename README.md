# 🤖 AI Automation Delivery

> ระบบ Computer Vision สำหรับหุ่นยนต์ส่งของ (AI Module)

โปรเจกต์นี้เป็นส่วนระบบ **"สมองและดวงตา"** ของหุ่นยนต์ส่งของโดยใช้เทคโนโลยีด้าน Computer Vision เพื่อตรวจจับวัตถุและใบหน้า นำไปประยุกต์ใช้ในการขับเคลื่อนและประเมินสถานการณ์รอบตัวหุ่นยนต์ รวมถึงการส่งมอบของให้ถูกคน

---

## 🌟 ฟีเจอร์หลัก (Key Features)

- **👤 Face Detection (ระบบตรวจจับใบหน้า)**
  - ใช้ `OpenCV` และ pre-trained model แบบ `Haar Cascade` (`haarcascade_frontalface_default.xml`)
  - ตรวจจับใบหน้าของบุคคลแบบ Real-time ผ่านกล้อง
  - *จุดประสงค์*: สามารถประยุกต์ใช้เพื่อให้หุ่นยนต์ตรวจจับว่ามีมนุษย์อยู่ด้านหน้า เพื่อหยุดรถ หรือใช้สำหรับตรวจสอบใบหน้าผู้รับของ
- **🎯 Object Detection (ระบบตรวจจับวัตถุ - กำลังพัฒนา)**
  - มีการเตรียมโมเดล `YOLOv8` (`yolov8n.pt`) สำหรับการทำ Object Detection ขั้นสูง 
  - *จุดประสงค์*: เพื่อหลบหลีกสิ่งกีดขวางบนท้องถนน ตรวจจับสัญญาณไฟจราจร และแยกแยะวัตถุต่างๆ คืนความปลอดภัยในการนำทาง

---

## 🛠️ เทคโนโลยีที่ใช้ (Tech Stack)

- **Language**: Python 3
- **Libraries/Packages**:
  - `OpenCV` (cv2) - สำหรับการประมวลผลวิดีโอ (VideoCapture) ทรงประสิทธิภาพในงานโครงสร้างภาพพื้นฐาน
  - *`Ultralytics / YOLO`* - สำหรับรองรับโมเดล yolov8 (แผนพัฒนา)

### โครงสร้างไฟล์
- `camera.py`: สคริปต์หลักสำหรับการเปิดกล้อง อ่านเฟรมภาพ และใช้ Haar Cascade หาใบหน้า พร้อมตีกรอบ (Bounding Box) แสดงผลบนหน้าจอการทำงาน
- `Detect/haarcascade_frontalface_default.xml`: โมเดลสำหรับการตรวจจับใบหน้าด้านตรง 
- `yolov8n.pt`: Weights สำหรับโมเดล Object Detection สถาปัตยกรรม YOLO เวอร์ชัน 8 ขนาด Nano (เล็กและเร็ว)

---

## 🚀 วิธีการติดตั้งและการรัน (Getting Started)

### ความต้องการของระบบ (Prerequisites)
- ต้องมีกล้องเว็บแคมเชื่อมต่อกับคอมพิวเตอร์/บอร์ดหุ่นยนต์ (`cv2.VideoCapture(0)`)
- Python 3.7+

### 1. สร้างและเปิดใช้งาน Virtual Environment (ทางเลือก)
```bash
python -m venv .venv
# สำหรับ Windows
.venv\Scripts\activate
# สำหรับ macOS/Linux
source .venv/bin/activate
```

### 2. ติดตั้ง Dependencies
```bash
pip install opencv-python
```

*(หากต้องการใช้งาน YOLOv8 ด้วย ให้ลงไลบรารีเพิ่ม)*
```bash
pip install ultralytics
```

### 3. คำสั่งเริ่มใช้งาน
```bash
python camera.py
```
*(กดปุ่ม `q` บนคีย์บอร์ดเพื่อสั่งปิดหน้าต่างกล้องและจบการทำงาน)*

---

## 🔄 การทำงานร่วมกับระบบอื่น (System Integration)

ปัจจุบันโปรเจกต์นี้ตั้งเป้าหมายไว้ว่าจะใช้ทำงานเป็นคู่ขนานไปกับ **[App Automation Delivery](../AppAutomationDelivery/)** (ที่เป็น Mobile Application) โดยคอมพิวเตอร์ หรือ Single Board Computer (เช่น Raspberry Pi) ฝั่งหุ่นยนต์จะทำหน้าที่รัน AI ตัวนี้ และส่งข้อมูลความปลอดภัย/หรือส่งสัญญาณยืนยันตัวตนกลับไปที่ Server หรือ Application ให้ผู้ใช้งานทราบ
