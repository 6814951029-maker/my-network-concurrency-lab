import asyncio
import aiohttp

# ฟังก์ชันสำหรับดาวน์โหลดข้อมูลจาก URL
async def fetch_url(session, url):
    print(f"Starting download: {url}")
    async with session.get(url) as response:
        data = await response.text()
        print(f"Finished download: {url}, Status Code: {response.status}")

# ฟังก์ชันหลักสำหรับจัดการการทำงานพร้อมกัน
async def main():
    urls = [
        "https://www.yahoo.com/",
        "https://www.rbru.ac.th",
        "https://www.ox.ac.uk/",
    ]
    async with aiohttp.ClientSession() as session:
        tasks = [fetch_url(session, url) for url in urls]
        await asyncio.gather(*tasks)

# เรียกใช้งานโปรแกรม
asyncio.run(main())
