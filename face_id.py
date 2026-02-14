import face_recognition
import cv2
import pickle
import os

known_encodings = []
known_names = []
known_who = []

def load_faces(folder="data"):
    known_encodings.clear()
    known_names.clear()
    known_who.clear()

    if not os.path.exists(folder):
        print("Data folder not found")
        return

    for file in os.listdir(folder):
        if file.endswith(".dat"):
            with open(os.path.join(folder, file), "rb") as f:
                data = pickle.load(f)
                known_encodings.append(data["encoding"])
                known_names.append(data["name"])
                known_who.append(data["who"])

    print(f"{len(known_names)} people loaded")

def recognize(frame, tolerance=0.5):
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    locations = face_recognition.face_locations(rgb)
    encodings = face_recognition.face_encodings(rgb, locations)

    results = []

    for face in encodings:
        matches = face_recognition.compare_faces(
            known_encodings, face, tolerance=tolerance
        )

        if True in matches:
            i = matches.index(True)
            results.append(
                f"This is {known_names[i]}. They are your {known_who[i]}"
            )
        else:
            results.append("Unknown person")

    return results