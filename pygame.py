import cv2
import pyautogui
import numpy as np
from collections import Counter
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import os

# --- CONFIGURATION ---
JUMP_KEY = 'up'
SLIDE_KEY = 'down'
LEFT_KEY = 'left'
RIGHT_KEY = 'right'

cap = cv2.VideoCapture(0)
current_action = "IDLE"
history = []
history_length = 7

# Initialize MediaPipe HandLandmarker
model_path = os.path.join(os.path.dirname(__file__), 'hand_landmarker.task')
base_options = python.BaseOptions(model_asset_path=model_path)
options = vision.HandLandmarkerOptions(
    base_options=base_options,
    num_hands=1,
    min_hand_detection_confidence=0.5,
    min_hand_presence_confidence=0.5,
    min_tracking_confidence=0.5
)
detector = vision.HandLandmarker.create_from_options(options)

# Landmark connections for drawing skeleton
CONNECTIONS = [
    (0,1),(1,2),(2,3),(3,4),
    (0,5),(5,6),(6,7),(7,8),
    (0,9),(9,10),(10,11),(11,12),
    (0,13),(13,14),(14,15),(15,16),
    (0,17),(17,18),(18,19),(19,20),
    (5,9),(9,13),(13,17)
]

def count_fingers(landmarks):
    """Count extended fingers (excluding thumb)"""
    tips = [8, 12, 16, 20]
    pips = [6, 10, 14, 18]
    return sum(1 for tip, pip in zip(tips, pips) if landmarks[tip].y < landmarks[pip].y)

print("System Ready! Show your hand to the camera. Press 'q' to quit.")
print("Open fist=JUMP | Closed fist=SLIDE | 1 finger=RIGHT | 2 fingers=LEFT")

while cap.isOpened():
    success, image = cap.read()
    if not success:
        break

    image = cv2.flip(image, 1)
    height, width, _ = image.shape

    rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_image)
    result = detector.detect(mp_image)

    frame_gesture = "IDLE"

    if result.hand_landmarks:
        lm = result.hand_landmarks[0]

        # Draw skeleton
        for s, e in CONNECTIONS:
            p1 = (int(lm[s].x * width), int(lm[s].y * height))
            p2 = (int(lm[e].x * width), int(lm[e].y * height))
            cv2.line(image, p1, p2, (255, 255, 255), 2)

        # Draw landmark dots
        for landmark in lm:
            cx, cy = int(landmark.x * width), int(landmark.y * height)
            cv2.circle(image, (cx, cy), 4, (0, 255, 0), -1)

        # Wrist position for directional control
        wrist_x = int(lm[0].x * width)
        wrist_y = int(lm[0].y * height)
        cv2.circle(image, (wrist_x, wrist_y), 10, (255, 0, 0), -1)

        fingers = count_fingers(lm)
        cv2.putText(image, f"Fingers: {fingers}", (10, 80),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)

        if fingers >= 3:
            frame_gesture = "JUMP"   # Open fist
        elif fingers == 0:
            frame_gesture = "SLIDE"  # Closed fist
        elif fingers == 1:
            frame_gesture = "RIGHT"  # 1 finger
        elif fingers == 2:
            frame_gesture = "LEFT"   # 2 fingers

    # Stability buffer
    history.append(frame_gesture)
    if len(history) > history_length:
        history.pop(0)

    most_common = Counter(history).most_common(1)[0][0]

    if most_common != current_action:
        current_action = most_common
        if current_action == "LEFT":
            print("Turning Left")
            pyautogui.press(LEFT_KEY)
        elif current_action == "RIGHT":
            print("Turning Right")
            pyautogui.press(RIGHT_KEY)
        elif current_action == "JUMP":
            print("Jumping")
            pyautogui.press(JUMP_KEY)
        elif current_action == "SLIDE":
            print("Sliding")
            pyautogui.press(SLIDE_KEY)

    # UI
    cv2.putText(image, f"Action: {current_action}", (10, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.putText(image, "Open=JUMP | Fist=SLIDE | 1 finger=RIGHT | 2 fingers=LEFT",
                (10, height - 15), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (200, 200, 200), 1)

    cv2.imshow('Temple Run Controller', image)
    cv2.setWindowProperty('Temple Run Controller', cv2.WND_PROP_TOPMOST, 1)

    if cv2.waitKey(5) & 0xFF == ord('q'):
        break

detector.close()
cap.release()
cv2.destroyAllWindows()
