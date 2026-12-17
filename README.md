# แบบฝึกหัด: การประมวลผลพร้อมกันในโปรแกรมเครือข่าย (Concurrent Network Programming)


จัดทำโดย: Sureerat Yencham รหัสนักศึกษา [6814951029]

---

## 📌 สรุปแบบฝึกหัด
Repository นี้จัดทำขึ้นเพื่อส่งแบบฝึกหัดบทที่ 5 เรื่อง Concurrency ในเครือข่ายคอมพิวเตอร์ ประกอบด้วย 3 ส่วน:
1. **Multithreading** - ดาวน์โหลดข้อมูลจากหลาย URL พร้อมกันด้วย `threading`
2. **Asynchronous Programming** - ใช้ `asyncio` + `aiohttp` ดึงข้อมูลแบบ Non-blocking I/O
3. **Docker Flask Server** - เซิร์ฟเวอร์ Flask ใน Docker บันทึกการคลิกปุ่ม และจำลองผู้ใช้หลายคนด้วย Multithreading

---

## 📁 โครงสร้างโปรเจกต์
- [📂 Multithreading](./Multithreading) : แบบฝึกหัดที่ 1
- [📂 Asynchronous](./Asynchronous) : แบบฝึกหัดที่ 2
- [📂 DockerFlask](./DockerFlask) : ตัวอย่างที่ 3 (Flask + Docker + `users.py`)

---

## ⚙️ วิธีติดตั้งและรัน

### 0. สร้าง Virtual Environment (ครั้งเดียว)
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

python -m pip install --upgrade pip
pip install requests aiohttp
```

### 1. แบบฝึกหัดที่ 1 (Multithreading)
```bash
python Multithreading/Multithreading.py
```

### 2. แบบฝึกหัดที่ 2 (Asynchronous)
```bash
python Asynchronous/Asynchronous.py
```

### 3. ตัวอย่างที่ 3 (Docker Flask)
```bash
cd DockerFlask
docker build -t button-click-logger .
```
รัน container (เลือกตาม Terminal ที่ใช้):
```bash
# PowerShell (Windows)
docker run -p 5000:5000 -v ${PWD}/app/log.txt:/app/log.txt button-click-logger

# macOS / Linux / Git Bash
docker run -p 5000:5000 -v $(pwd)/app/log.txt:/app/log.txt button-click-logger
```
เปิด Terminal อีกอัน แล้วจำลองผู้ใช้ 10 คน:
```bash
cd DockerFlask
pip install requests
python users.py
```
จากนั้นเปิดไฟล์ `DockerFlask/app/log.txt` เพื่อดู log การคลิกปุ่ม

---

## 📸 ผลการทำงานและคำอธิบาย

### 🔴 แบบฝึกหัดที่ 1: Multithreading
ใช้ `threading.Thread` สร้าง 1 Thread ต่อ 1 URL แล้วเริ่มดาวน์โหลดพร้อมกัน จากนั้น `join()` เพื่อรอให้ครบทุก Thread

**ภาพผลลัพธ์การรัน:**
![ผลลัพธ์ Multithreading](./Multithreading/images/result_mt.png)

*คำอธิบายภาพ: ข้อความ `Starting download` ของทุก URL ขึ้นต่อเนื่องกันทันทีโดยไม่ต้องรอตัวแรกเสร็จ และตัวที่ `Finished` ก่อนไม่จำเป็นต้องเป็นตัวที่เริ่มก่อน แสดงว่าแต่ละ Thread ทำงานขนานกัน*

---

### 🔵 แบบฝึกหัดที่ 2: Asynchronous Programming (Asyncio)
ใช้ `asyncio.gather()` รันหลาย coroutine บน Event Loop เดียว โดย `aiohttp` ไม่บล็อกระหว่างรอข้อมูลเครือข่าย

**ภาพผลลัพธ์การรัน:**
![ผลลัพธ์ Asynchronous](./Asynchronous/images/result_async.png)

*คำอธิบายภาพ: ทุก URL เริ่มดาวน์โหลดพร้อมกันภายใน Thread เดียว งานที่ตอบกลับเร็วจะเสร็จก่อน ใช้ทรัพยากรน้อยกว่าการสร้าง Thread จำนวนมาก*

---

### 🟢 ตัวอย่างที่ 3: Docker Flask Server + จำลองผู้ใช้
Flask รับ `POST /button_click` และเขียน log ด้วย `threading.Lock()` เพื่อกันการเขียนไฟล์ชนกัน ส่วน `users.py` สร้าง 10 Thread แทนผู้ใช้ 10 คน แต่ละคนคลิกปุ่มสุ่ม 5 ครั้ง (รวม 50 request)

**ภาพผลลัพธ์ (Terminal ของ users.py และไฟล์ log.txt):**
![ผลลัพธ์ users.py](./DockerFlask/images/result_users.png)
![ผลลัพธ์ log.txt](./DockerFlask/images/result_log.png)

*คำอธิบายภาพ: users.py แสดง status 200 ครบทุก request และ log.txt มีบรรทัด `Button N clicked` รวม 50 บรรทัด ตรงกับจำนวนคลิกทั้งหมด*

---

## 🆚 สรุปเปรียบเทียบ
| หัวข้อ | Multithreading | Asynchronous (asyncio) |
| :--- | :--- | :--- |
| รูปแบบ | หลาย Thread | Event Loop เดียว |
| ทรัพยากร | ใช้มากกว่า | ใช้น้อยกว่า |
| ความเสี่ยง | Race Condition / Deadlock | ไม่มี Deadlock แบบ Thread |
| เหมาะกับ | งานที่ใช้ CPU หนัก (ตามเนื้อหาบทเรียน) | งาน I/O เช่น เครือข่าย |
