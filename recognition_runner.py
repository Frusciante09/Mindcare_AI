import cv2
import time
from camera import get_camera
from recognize import load_faces, recognize
from voice import speak

cap = get_camera()
if cap is None:
    exit()

load_faces()
last_spoken = None

while True:
    ret, frame = cap.read()
    if not ret:
        continue

    result = recognize(frame)

    if result:
        name, who = result
        if name != "Unknown":
            if name != last_spoken:
                speak(f"This is {name}, your {who}.")
                last_spoken = name
        else:
            last_spoken = None
    else:
        last_spoken = None

    cv2.imshow("Face Recognition - ESC to exit", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

    time.sleep(0.3)

cap.release()
cv2.destroyAllWindows()