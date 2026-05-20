# Nada-Sanchara (AI Urban Command Hub)  
**Traffic / Emergency Preemption + Live Noise & Safety HUD**  
Author: **Darshan Shirahatti** (darshanshirahatti)  

---

## Overview
This repository contains a **Tkinter + OpenCV** desktop dashboard that simulates a smart city traffic control loop:

- **Live lane density visualization** (4 lanes)
- **Emergency vehicle preemption simulation** (Ambulance, Fire Engine, Police Van)
- **Live acoustic monitoring simulation** (noise level in dB with safe/warning/critical states)
- **ANPR / safety scan UI overlay (simulated)** and e-challan style logging
- **Tri-lingual UI (English / Kannada / Hindi)**

> Note: The ML dataset script downloads example lane assets using FiftyOne + Open Images V7, but the dashboard itself uses simulated logic and webcam frames.

---

## Project Structure
```
Traffic_Dashboard/
├─ AI_Traffic_Dashboard.py
├─ download_traffic_data.py
└─ lane_images/
   ├─ city traffic road ambulance/
   └─ highway traffic cars top view/
```

- `AI_Traffic_Dashboard.py` → Main desktop dashboard application
- `download_traffic_data.py` → Downloads sample images and stores them into `lane_images/`
- `lane_images/` → Example image assets (committed samples)

---

## Features (What you can demo)
### 1) Live Dashboard UI
- Real-time camera feed from **webcam index 0** (`cv2.VideoCapture(0)`)
- Lane occupancy counters + progress bars
- Top ribbon: active signal and elapsed timer
- Bottom-right: **SOUND LEVEL HUD** and status

### 2) Emergency Preemption Simulation
Use the buttons on the right panel:
- 🚑 Ambulance → priority green lane override (clears lane 3)
- 🚒 Fire Engine → priority green lane override (clears lane 4)
- 🚓 Police Van → priority bypass mode (activates lane 1)

### 3) Acoustic Safety States (Simulated)
Noise dB is simulated in a background thread and mapped to:
- **< 65 dB**: safe (cyan)
- **65–80 dB**: elevated (orange)
- **≥ 80 dB**: critical threshold breach (red)

### 4) System Cognition Log Feed
A live “log feed” displays key events (camera status, signal switching, emergency triggers, noise breaches).

### 5) Tri-lingual Localized UI
Language selection supports:
- English
- Kannada
- Hindi

---

## Requirements
### Runtime (Dashboard)
- Python 3.x
- `opencv-python`
- `numpy`
- `Pillow`
- Tkinter (usually included with Python on Windows)

### Optional (Dataset Downloader)
- `fiftyone`
- `fiftyone-brain` (may be pulled automatically depending on FiftyOne setup)

---

## Setup & Run
### 1) Install dependencies
Example (Windows):
```bash
pip install opencv-python numpy pillow
```

If you want to run the dataset downloader:
```bash
pip install fiftyone
```

### 2) Run the dashboard
```bash
python AI_Traffic_Dashboard.py
```

- If webcam is not accessible, you will see a camera error log.
- On first run it opens a window titled **Nada-Sanchara | Advanced Live Systems Suite**.

---

## Dataset Downloader (`download_traffic_data.py`)
This script uses FiftyOne to download a subset of **Open Images V7** images and store them into `lane_images/` for use as project assets.

Run:
```bash
python download_traffic_data.py
```

It downloads images for these classes:
- `Car`
- `Ambulance`
- `Motorcycle`

---

## Notes / Limitations
- The traffic control, emergency detection, ANPR scan, and e-challan are **simulated UI/logic** (not a real-trained detector).
- `lane_images/` contains example assets; the dashboard currently focuses on simulated lane metrics + webcam HUD overlays.

---

## License
MIT (add/adjust based on your preference).  

---

## Contact
**Darshan Shirahatti**  
GitHub: `github.com/darshanshirahatti`

