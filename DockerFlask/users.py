import threading
import requests
import random
import time

BASE_URL = "http://localhost:5000/button_click"

# ฟังก์ชันสำหรับจำลองการคลิกปุ่ม
def simulate_user(user_id):
    for _ in range(5):  # กดปุ่มครบ 5 ครั้ง (สุ่มปุ่ม)
        button = random.randint(1, 5)
        response = requests.post(BASE_URL, data={"button": button})
        print(f"User {user_id}: Button {button} -> {response.status_code}")
        time.sleep(random.uniform(0.5, 2))  # เวลาสุ่มระหว่างคลิก

# สร้าง User จำลองหลายตัวด้วย Multithreading
def main():
    threads = []
    num_users = 10  # จำนวน User จำลอง
    for user_id in range(1, num_users + 1):
        thread = threading.Thread(target=simulate_user, args=(user_id,))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

if __name__ == "__main__":
    main()
