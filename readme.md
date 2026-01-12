# 🧱 STEP-BY-STEP INSTALLATION (FROM ZERO)

Perfect — below is a **clean, from-scratch command list** for a **new Raspberry Pi 5** to run the **browser camera stream** code.

**Assumptions:**
- Fresh **Raspberry Pi OS (64-bit, Bookworm)**
- Internet working
- Old **Raspberry Pi 5MP (OV5647)** camera connected

---

## 1️⃣ Update OS & firmware (mandatory)

```bash
sudo apt update
sudo apt full-upgrade -y
sudo reboot
```

After reboot, continue.

---

## 2️⃣ Verify Python installation

Raspberry Pi OS already includes Python, but confirm:

```bash
python3 --version
pip3 --version
```

Expected:

```
Python 3.11.x (or newer)
```

If **pip** is missing:

```bash
sudo apt install -y python3-pip
```

---

## 3️⃣ Install camera stack (Pi 5 uses rpicam)

```bash
sudo apt install -y rpicam-apps
```

Test camera:

```bash
rpicam-hello
```

👉 If preview appears → camera is OK

---

## 4️⃣ Install Python camera bindings (Picamera2)

```bash
sudo apt install -y python3-picamera2
```

Verify:

```bash
python3 -c "from picamera2 import Picamera2; print('Picamera2 OK')"
```

---

## 5️⃣ Install Flask (web server)

```bash
sudo apt install -y python3-flask
```

Verify:

```bash
python3 -c "import flask; print(flask.__version__)"
```

---

## 6️⃣ Install Pillow (JPEG encoding)

```bash
sudo apt install -y python3-pil
```

Verify:

```bash
python3 -c "from PIL import Image; print('Pillow OK')"
```

---

## 7️⃣ Create project folder

```bash
mkdir ~/camstream
cd ~/camstream
```

Create app file:

```bash
nano app.py
```

👉 Paste the **complete code** from app.py  
Save → `CTRL + O` → Enter → `CTRL + X`

---

## 8️⃣ Run the server

```bash
python3 app.py
```

You should see:

```
Running on http://0.0.0.0:8080
Running on http://<PI_IP>:8080
```

---

## 9️⃣ Open stream in browser 🎉

From **any device on same Wi-Fi**:

```
http://<PI_IP_ADDRESS>:8080
```

Example:

```
http://192.168.1.10:8080
```

---

# 🔧 OPTIONAL (but recommended)

### Reduce CPU usage

Edit `app.py`:

```python
"size": (480, 360)
```

### Auto-start on boot

Create systemd service (requires additional setup)

---

# 🧠 QUICK TROUBLESHOOTING

### Camera not detected?

```bash
rpicam-still --list-cameras
```

### Port blocked?

```bash
sudo ufw allow 8080
```

### Find Pi IP

```bash
hostname -I
```

---
