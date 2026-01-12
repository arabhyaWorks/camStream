# app.py
# Raspberry Pi 5 camera → MJPEG stream to browser (http://<pi-ip>:8080)
# Works with OV5647 (5MP old camera) using Picamera2 + Flask.
#
# Install:
#   sudo apt update
#   sudo apt install -y python3-flask python3-picamera2 python3-pil
#
# Run:
#   python3 app.py

from flask import Flask, Response
from picamera2 import Picamera2
from io import BytesIO
from PIL import Image
import time

app = Flask(__name__)

# --- Camera setup ---
picam2 = Picamera2()

# Prefer RGB output to avoid RGBA->JPEG issues and reduce conversions.
# If your system doesn't accept "RGB888", comment this block and use the fallback below.
try:
    config = picam2.create_video_configuration(
        main={"size": (640, 480), "format": "RGB888"}
    )
except Exception:
    # Fallback: let Picamera2 choose format (may be XRGB/RGBA).
    config = picam2.create_video_configuration(
        main={"size": (640, 480)}
    )

picam2.configure(config)

# Optional: tune FPS (lower = less CPU, lower bandwidth)
try:
    picam2.set_controls({"FrameRate": 15})
except Exception:
    pass

picam2.start()
time.sleep(1)  # give sensor time to warm up


def mjpeg_generator():
    while True:
        frame = picam2.capture_array()  # numpy array

        img = Image.fromarray(frame)

        # JPEG can't save RGBA; convert if needed.
        if img.mode == "RGBA":
            img = img.convert("RGB")

        buf = BytesIO()
        img.save(buf, format="JPEG", quality=80, optimize=True)
        jpg = buf.getvalue()

        yield (b"--frame\r\n"
               b"Content-Type: image/jpeg\r\n\r\n" + jpg + b"\r\n")


@app.route("/")
def stream():
    return Response(
        mjpeg_generator(),
        mimetype="multipart/x-mixed-replace; boundary=frame"
    )


if __name__ == "__main__":
    # Access from any device on LAN: http://<pi-ip>:8080
    app.run(host="0.0.0.0", port=8080, threaded=True)
