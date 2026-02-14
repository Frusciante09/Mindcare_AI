import cv2
import face_recognition
import pickle
import os

os.makedirs("face", exist_ok=True)
os.makedirs("data", exist_ok=True)

name = input("Enter person's name: ")
who = input("Who is this person to you (friend, mother, teacher): ")

camera = cv2.VideoCapture(0)
print("Look at the camera and press SPACE")

frame = None
while True:
    ret, frame = camera.read()
    if not ret:
        print("Camera error")
        break

    cv2.imshow("Camera", frame)
    if cv2.waitKey(1) == 32:
        break

camera.release()
cv2.destroyAllWindows()

if frame is None:
    print("No image captured")
    exit()

image_path = f"face/{name}.jpg"
cv2.imwrite(image_path, frame)

image = face_recognition.load_image_file(image_path)
encodings = face_recognition.face_encodings(image)

if not encodings:
    print("Face not detected")
    exit()

data = {
    "name": name,
    "who": who,
    "encoding": encodings[0]
}

with open(f"data/{name}.dat", "wb") as f:
    pickle.dump(data, f)

print("Person saved successfully")
