import time, urllib.request

def load_url():
    with open(".env") as f:
        for line in f:
            if line.startswith("URL="):
                return line.split("=", 1)[1].strip().strip("\"'")
    raise SystemExit("ضع URL= داخل ملف .env")

DEVICES = {
    "Android": "Mozilla/5.0 (Linux; Android 14; Mobile)",
    "iPhone": "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X)",
    "iPad": "Mozilla/5.0 (iPad; CPU OS 17_0 like Mac OS X)",
    "Windows": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
}

url = load_url()
for name, agent in DEVICES.items():
    req = urllib.request.Request(url, headers={"User-Agent": agent + " SiteTest-Bot"})
    start = time.time()
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            size = len(r.read())
            print(f"{name} | {url} | {r.status} | {time.time()-start:.2f}s | {size} bytes")
    except Exception as e:
        print(f"{name} | {url} | خطأ: {e}")
    time.sleep(60)
