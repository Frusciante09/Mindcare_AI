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

    print(f"{len(known_names)} faces loaded")

def recognize(frame, tolerance=0.5):
    """
    Returns:
        None                    -> no face
        (name, who)             -> known person
        ("Unknown", None)       -> unknown person
    """

    if not known_encodings:
        return None

    # frame resize (IMPORTANT)
    small_frame = cv2.resize(frame, (0, 0), fx=0.5, fy=0.5)
    rgb = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

    locations = face_recognition.face_locations(rgb)
    if not locations:
        return None

    encodings = face_recognition.face_encodings(rgb, locations)
    face_encoding = encodings[0]  # first face only

    matches = face_recognition.compare_faces(
        known_encodings, face_encoding, tolerance=tolerance
    )

    if True in matches:
        index = matches.index(True)
        return known_names[index], known_who[index]

    return "Unknown", None
