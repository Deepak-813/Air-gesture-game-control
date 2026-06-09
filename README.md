# 🖐️ Temple Run Hand Gesture Controller

Control **Temple Run** with your hand gestures using your webcam — no keyboard needed!  
Built with Python, OpenCV, and MediaPipe's hand landmark detection.

---

## 📸 Demo

> Hold your open hand in the center to **JUMP**, move it left/right to **TURN**, or make a fist to **SLIDE**.

---

## 🎮 Gesture Controls

| Gesture | Action | How To |
|--------|--------|--------|
| ✋ Open Hand (center) | JUMP | 3+ fingers raised in center zone |
| ✊ Fist (center) | SLIDE | Closed fist in center zone |
| 👈 Hand Left | TURN LEFT | Move hand to left 25% of frame |
| 👉 Hand Right | TURN RIGHT | Move hand to right 25% of frame |
| ⬇️ Hand Down | SLIDE | Move hand to bottom 30% of frame |
| `q` key | QUIT | Press Q to exit |

---

## 🧠 How It Works

1. Webcam captures live video feed
2. Each frame is processed by **MediaPipe Hand Landmarker** (ML model)
3. 21 hand landmarks are extracted — wrist, finger joints, fingertips
4. Hand position determines LEFT / RIGHT / SLIDE zones
5. Finger count in center zone determines JUMP or SLIDE
6. A 6-frame history buffer smooths out noisy detections
7. `pyautogui` presses the correct arrow key when gesture changes

```
Webcam Frame → MediaPipe Detection → Gesture Classification → Key Press
```

---

## 🗂️ Project Structure

```
prj/
├── pygame.py                # Main application
├── hand_landmarker.task     # ML model (auto-downloaded on first run)
├── requirements.txt         # Python dependencies
└── README.md                # This file
```

---

## ⚙️ Installation

### 1. Clone the repository
```bash
git clone https://github.com/your-username/temple-run-gesture-controller.git
cd temple-run-gesture-controller
```

### 2. Install dependencies
```bash
pip install opencv-python mediapipe pyautogui numpy
```

### 3. Run
```bash
python pygame.py
```

> ⚠️ On first run, the MediaPipe hand model (`hand_landmarker.task`, ~8MB) will be
> automatically downloaded. Make sure you have an internet connection.

---

## 📦 Requirements

| Package | Version |
|---------|---------|
| Python | 3.10+ |
| opencv-python | latest |
| mediapipe | 0.10+ |
| pyautogui | latest |
| numpy | latest |

Or install all at once:
```bash
pip install opencv-python mediapipe pyautogui numpy
```

---

## 🖥️ Zone Layout

```
+---------------------------+
|       |           |       |
| LEFT  |  CENTER   | RIGHT |
| <25%  |           | >75%  |
|       |  JUMP or  |       |
|       |  SLIDE    |       |
+-------+-----------+-------+
|         SLIDE ZONE        |
|          (y > 70%)        |
+---------------------------+
```

- Move hand to **left zone** → LEFT key
- Move hand to **right zone** → RIGHT key
- Move hand to **bottom zone** → SLIDE key
- Open hand in **center** → JUMP key
- Closed fist in **center** → SLIDE key

---

## 🔬 Tech Stack

- **[OpenCV](https://opencv.org/)** — Webcam capture & frame rendering
- **[MediaPipe](https://ai.google.dev/edge/mediapipe/solutions/vision/hand_landmarker)** — Hand landmark detection (Tasks API)
- **[PyAutoGUI](https://pyautogui.readthedocs.io/)** — Keyboard simulation
- **[NumPy](https://numpy.org/)** — Image array operations

---

## ✅ Features

- ✔️ Real-time hand detection using ML (not skin color)
- ✔️ Works across different skin tones and lighting conditions
- ✔️ Only detects hands — ignores face, arms, background
- ✔️ Gesture smoothing to prevent accidental key presses
- ✔️ Auto-downloads ML model on first run
- ✔️ Always-on-top camera window during gameplay
- ✔️ Visual zone guides drawn on screen

---

## ⚠️ Known Limitations

- Requires decent lighting for best detection accuracy
- Tracks only one hand at a time
- Game window must be in focus for key presses to register
- First run needs internet to download the model (~8MB)

---

## 🚀 Future Improvements

- [ ] Two-hand gesture support
- [ ] Custom key mapping via config file
- [ ] FPS counter on screen
- [ ] Calibration mode for custom zones
- [ ] Support for Subway Surfers, Sonic Dash, etc.
- [ ] Auto-focus game window on launch

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

## 🙌 Acknowledgements

- [Google MediaPipe](https://github.com/google/mediapipe) for the hand landmark model
- [PyAutoGUI](https://github.com/asweigart/pyautogui) for keyboard automation
- OpenCV community for computer vision tools

---

> Made with ❤️ using Python & MediaPipe
