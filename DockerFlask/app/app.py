import os
import threading
from flask import Flask, render_template, request

app = Flask(__name__)
log_lock = threading.Lock()  # ใช้ Lock ป้องกันการเขียน log พร้อมกัน

# เก็บ log ไว้ข้างไฟล์ app.py เสมอ
# - ใน Docker  -> /app/log.txt  (ตรงกับที่ mount ด้วย -v)
# - บนเครื่องเรา -> app/log.txt
LOG_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "log.txt")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/button_click", methods=["POST"])
def button_click():
    button = request.form.get("button")
    with log_lock:  # เขียน log แบบ thread-safe
        with open(LOG_PATH, "a") as log_file:
            log_file.write(f"Button {button} clicked\n")
    return "Logged", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)  # เปิดให้เซิร์ฟเวอร์สามารถเข้าถึงจากภายนอกได้
