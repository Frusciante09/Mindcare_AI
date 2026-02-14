import cv2
import os
import pickle
import threading
import asyncio
import websockets
import face_recognition
import time
import sys
import subprocess

from camera import get_camera
from recognize import load_faces, recognize
from voice import speak
from audio_player import play_audio, stop_audio

# ==================================================
# GLOBAL STATE
# ==================================================

recognition_running = False
last_spoken = None
TASK_FILE = "tasks.txt"

# ==================================================
# MENU
# ==================================================

def show_menu():
    print("\n===== MindCare =====")
    print("1 - Add a person")
    print("2 - Start recognition")
    print("3 - Add reminder task")
    print("0 - Exit")

# ==================================================
# ADD PERSON (SPACE CAPTURE VERSION)
# ==================================================

def add_person():
    name = input("Enter person's name: ").strip()
    who = input("Who is this person to you: ").strip()
    result = add_person_device(name, who)
    print("Result:", result)


def add_person_device(name, who):
    if not name or not who:
        return "ERROR"

    os.makedirs("face", exist_ok=True)
    os.makedirs("data", exist_ok=True)

    cam = get_camera()
    if cam is None:
        return "ERROR:CAMERA"

    speak("Look at the camera and press space to capture")

    while True:
        ret, frame = cam.read()
        if not ret:
            continue

        cv2.putText(frame,
                    "SPACE - Capture | ESC - Cancel",
                    (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (255, 255, 255),
                    2)

        cv2.imshow("Add Person", frame)
        key = cv2.waitKey(1) & 0xFF

        if key == 27:  # ESC
            cam.release()
            cv2.destroyAllWindows()
            return "CANCELLED"

        if key == 32:  # SPACE
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            faces = face_recognition.face_locations(rgb)

            if len(faces) == 0:
                speak("No face detected. Try again.")
                continue

            if len(faces) > 1:
                speak("Multiple faces detected. Only one allowed.")
                continue

            image_path = f"face/{name}.jpg"
            cv2.imwrite(image_path, frame)
            break

    cam.release()
    cv2.destroyAllWindows()

    image = face_recognition.load_image_file(image_path)
    encodings = face_recognition.face_encodings(image)

    if not encodings:
        return "ERROR:NO_FACE"

    data = {
        "name": name,
        "who": who,
        "encoding": encodings[0]
    }

    with open(f"data/{name}.dat", "wb") as f:
        pickle.dump(data, f)

    speak("Person saved successfully")
    return "OK"

# ==================================================
# FACE RECOGNITION LOOP
# ==================================================

def recognition_loop():
    global recognition_running, last_spoken

    cap = get_camera()
    if cap is None:
        print("Camera error")
        return

    load_faces()
    last_spoken = None

    print("Recognition started. Press ESC to stop.")

    while recognition_running:
        ret, frame = cap.read()
        if not ret:
            continue

        result = recognize(frame)
        print("DEBUG RESULT:", result)

        if result:
            name, who = result

            if name != "Unknown":
                if name != last_spoken:
                    threading.Thread(
                        target=speak,
                        args=(f"This is {name}, your {who}.",),
                        daemon=True
                    ).start()

                    last_spoken = name
            else:
                last_spoken = None
        else:
            last_spoken = None

        cv2.imshow("Face Recognition", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            recognition_running = False
            break

        time.sleep(0.3)

    cap.release()
    cv2.destroyAllWindows()
    print("Recognition stopped")


def start_recognition():
    global recognition_running

    recognition_running = True
    cap = get_camera()
    if cap is None:
        return

    load_faces()
    last_spoken = None

    while recognition_running:
        ret, frame = cap.read()
        if not ret:
            continue

        result = recognize(frame)

        if result:
            name, who = result

            if name != "Unknown":
                if name != last_spoken:
                    speak(f"This is {name}. They are your {who}.")
                    last_spoken = name
            else:
                last_spoken = None
        else:
            last_spoken = None

        cv2.imshow("Recognition", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            recognition_running = False
            break

        time.sleep(0.3)

    cap.release()
    cv2.destroyAllWindows()

# ==================================================
# REMINDER
# ==================================================

def add_reminder_task():
    subprocess.run([sys.executable, "add_task.py"])

# ==================================================
# WEBSOCKET
# ==================================================

def handle_command(command):
    global recognition_running

    command = command.strip()
    print("WS:", command)

    if command == "START_RECOGNITION":
        start_recognition()
        return "OK"

    elif command == "STOP_RECOGNITION":
        recognition_running = False
        return "OK"

    elif command.startswith("PLAY_AUDIO:"):
        payload = command.split(":", 1)[1]
        category, filename = payload.split("|")
        return play_audio(category, filename)

    elif command == "STOP_AUDIO":
        stop_audio()
        return "OK"

    elif command.startswith("SPEAK:"):
        speak(command.split(":", 1)[1])
        return "OK"

    elif command == "PING":
        return "STATUS:CONNECTED"

    return "ERROR"


async def websocket_handler(websocket):
    await websocket.send("STATUS:CONNECTED")
    async for message in websocket:
        response = handle_command(message)
        if response:
            await websocket.send(response)


async def start_ws_server():
    async with websockets.serve(websocket_handler, "0.0.0.0", 8765):
        await asyncio.Future()

# ==================================================
# MENU LOOP
# ==================================================

def menu_loop():
    while True:
        show_menu()
        choice = input("Select option: ").strip()

        if choice == "1":
            add_person()

        elif choice == "2":
            start_recognition()

        elif choice == "3":
            add_reminder_task()

        elif choice == "0":
            os._exit(0)

# ==================================================
# ENTRY POINT
# ==================================================

if __name__ == "__main__":
    threading.Thread(
        target=lambda: asyncio.run(start_ws_server()),
        daemon=True
    ).start()

    menu_loop()