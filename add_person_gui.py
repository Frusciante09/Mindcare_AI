import customtkinter as ctk
import cv2
import os
import pickle
import face_recognition
from camera import get_camera
from voice import speak

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Add Person")
app.geometry("400x350")

ctk.CTkLabel(app, text="Add New Person", font=("Arial", 24, "bold")).pack(pady=20)

name_entry = ctk.CTkEntry(app, placeholder_text="Name")
name_entry.pack(pady=10)

who_entry = ctk.CTkEntry(app, placeholder_text="Who is this person?")
who_entry.pack(pady=10)


def capture_face():
    name = name_entry.get().strip()
    who = who_entry.get().strip()

    if not name or not who:
        return

    os.makedirs("face", exist_ok=True)
    os.makedirs("data", exist_ok=True)

    cam = get_camera()
    if cam is None:
        return

    speak("Look at the camera and press space")

    while True:
        ret, frame = cam.read()
        if not ret:
            continue

        cv2.putText(frame, "SPACE - Capture | ESC - Cancel",
                    (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (255, 255, 255),
                    2)

        cv2.imshow("Capture Face", frame)
        key = cv2.waitKey(1) & 0xFF

        if key == 27:
            cam.release()
            cv2.destroyAllWindows()
            return

        if key == 32:
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            faces = face_recognition.face_locations(rgb)

            if len(faces) != 1:
                speak("One face required")
                continue

            image_path = f"face/{name}.jpg"
            cv2.imwrite(image_path, frame)
            break

    cam.release()
    cv2.destroyAllWindows()

    image = face_recognition.load_image_file(image_path)
    encoding = face_recognition.face_encodings(image)[0]

    data = {
        "name": name,
        "who": who,
        "encoding": encoding
    }

    with open(f"data/{name}.dat", "wb") as f:
        pickle.dump(data, f)

    speak("Person saved")
    app.destroy()


ctk.CTkButton(app,
              text="Capture Face",
              command=capture_face,
              width=200,
              height=50,
              corner_radius=15).pack(pady=30)

app.mainloop()