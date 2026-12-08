import requests
import random
import time
import datetime
import uuid
import threading
from concurrent.futures import ThreadPoolExecutor
from flask import Flask

# ================= CẤU HÌNH API =================
URL_TRACK_CLICK = "https://weluvunited.com/api/track-click"
URL_ACTIONS = "https://weluvunited.com/api/actions"
URL_TRACK_REF = "https://weluvunited.com/api/track-ref"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "application/json, text/plain, */*",
    "Content-Type": "application/json",
    "Origin": "https://weluvunited.com",
    "Referer": "https://weluvunited.com/ads?ref=trongtai&lang=vi"
}

# Biến đếm toàn cục và Khóa bảo vệ đa luồng
total_clicks = 0
counter_lock = threading.Lock()

app = Flask(__name__)


@app.route('/')
def keep_alive():
    return f"Cỗ máy API Combo đang chạy! Tổng lượt vã: {total_clicks}"


def perform_api_combo():
    global total_clicks

    session = requests.Session()
    session.headers.update(HEADERS)
    fake_token = uuid.uuid4().hex

    try:
        # Bước 1
        payload_1 = {"eventKey": "btn_yes_i_will", "ref": "trongtai"}
        session.post(URL_TRACK_CLICK, json=payload_1, timeout=10)

        # Bước 2
        payload_2 = {
            "visitorToken": fake_token,
            "actionNumber": 2,
            "choice": "yes"
        }
        res_action = session.post(URL_ACTIONS, json=payload_2, timeout=10)

        # Bước 3
        payload_3 = {"ref": "trongtai", "event": "yes"}
        session.post(URL_TRACK_REF, json=payload_3, timeout=10)

        # Nếu bắn thành công, khóa biến đếm lại, cộng 1, in ra, rồi mở khóa
        if res_action.status_code in [200, 201]:
            with counter_lock:
                total_clicks += 1
                current_total = total_clicks

            print(f"[+] Húp 1 Combo! (Token: {fake_token[:6]}...) | TỔNG ĐÃ CÀY: {current_total} LƯỢT")

    except Exception as e:
        pass


def spam_burst():
    burst_size = random.randint(1, 5)
    print(f"\n🚀 Khai hỏa: Bắn {burst_size} combo requests cùng lúc...")

    with ThreadPoolExecutor(max_workers=burst_size) as executor:
        for _ in range(burst_size):
            executor.submit(perform_api_combo)


def get_dynamic_delay():
    utc_now = datetime.datetime.now(datetime.timezone.utc)
    vn_time = utc_now + datetime.timedelta(hours=7)
    hour = vn_time.hour

    if 0 <= hour < 6:
        return random.uniform(1500, 2400)
    elif (6 <= hour < 11) or (14 <= hour < 19):
        return random.uniform(240, 450)
    elif 11 <= hour < 14:
        return random.uniform(100, 300)
    else:
        return random.uniform(120, 360)


def run_bot_forever():
    print("🔥 HỆ THỐNG ĐUA TOP CHÍNH THỨC KÍCH HOẠT 🔥")
    while True:
        spam_burst()

        delay = random.uniform(30, 360)

        utc_now = datetime.datetime.now(datetime.timezone.utc)
        vn_time = utc_now + datetime.timedelta(hours=7)
        print(f"[*] [Khung giờ: {vn_time.strftime('%H:%M')}] Chờ {delay:.1f}s cho đợt bắn tiếp theo.")
        time.sleep(delay)


if __name__ == "__main__":
    threading.Thread(target=run_bot_forever, daemon=True).start()
    app.run(host='0.0.0.0', port=10000)