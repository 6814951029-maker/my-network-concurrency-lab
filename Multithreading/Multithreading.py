import threading
import requests

# ฟังก์ชันสำหรับดาวน์โหลดข้อมูลจาก URL
def fetch_url(url):
    print(f"Starting download: {url}")
    headers = {"User-Agent": "MyUserAgent"}
    response = requests.get(url, headers=headers)
    print(f"Finished download: {url}, Status Code: {response.status_code}")

# รายการ URL ที่ต้องการดาวน์โหลด
urls = [
    "https://www.rbru.ac.th",
    "https://www.ox.ac.uk/",
    "https://upload.wikimedia.org/wikipedia/commons/4/44/Porto_Covo_July_2013-30.jpg",
]

# สร้าง Threads สำหรับแต่ละ URL
threads = []
for url in urls:
    thread = threading.Thread(target=fetch_url, args=(url,))
    threads.append(thread)
    thread.start()

# รอให้ Threads ทั้งหมดทำงานเสร็จ
for thread in threads:
    thread.join()

print("All downloads completed.")
