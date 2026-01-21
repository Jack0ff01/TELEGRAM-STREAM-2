import os
import subprocess
import time

TS_URL = os.environ.get("TS_URL")
RTMPS_URL = os.environ.get("RTMPS_URL")
STREAM_KEY = os.environ.get("STREAM_KEY")

if not TS_URL or not RTMPS_URL or not STREAM_KEY:
    raise ValueError("TS_URL, RTMPS_URL et STREAM_KEY sont obligatoires")

OUTPUT_URL = f"{RTMPS_URL}/{STREAM_KEY}"

def start_stream():
    cmd = [
        "ffmpeg",
        "-re",
        "-i", TS_URL,
        "-c:v", "copy",
        "-c:a", "aac",
        "-b:a", "128k",
        "-f", "flv",
        OUTPUT_URL
    ]
    print("🚀 Démarrage du stream vers Telegram...")
    return subprocess.Popen(cmd)

while True:
    process = start_stream()
    process.wait()
    print("⚠️ Stream interrompu, redémarrage dans 5 secondes...")
    time.sleep(5)
