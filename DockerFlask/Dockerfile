# ใช้ Python image
FROM python:3.9-slim

# กำหนดโฟลเดอร์ทำงาน
WORKDIR /app

# คัดลอกไฟล์ requirements.txt ไปยัง Container
COPY requirements.txt requirements.txt

# ติดตั้ง dependencies ที่ระบุใน requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# คัดลอกโค้ดทั้งหมดจากโฟลเดอร์ app ไปยัง Container
COPY app/ .

# กำหนดให้รัน Flask server เมื่อ container เริ่มทำงาน
CMD ["python", "app.py"]
