import face_recognition
import os
import cv2
import numpy as np

# 🔐 Storage for known encodings and names
known_encodings = []
known_names = []

def get_known_faces():
    return known_names, known_encodings

# ✅ Helper: Load image in RGB format with correct dtype
def load_image_rgb(path):
    bgr_image = cv2.imread(path)
    if bgr_image is None:
        raise ValueError(f"Image not found at {path}")
    rgb_image = cv2.cvtColor(bgr_image, cv2.COLOR_BGR2RGB)
    return np.array(rgb_image, dtype=np.uint8)

# 📥 Load known faces from folder
def load_known_faces(folder="known_faces"):
    global known_encodings, known_names
    known_encodings = []
    known_names = []

    if not os.path.exists(folder):
        print(f"[ERROR] Folder '{folder}' does not exist.")
        return

    files = [f for f in os.listdir(folder) if f.lower().endswith((".jpg", ".jpeg", ".png"))]
    if not files:
        print(f"[WARNING] No image files found in '{folder}'.")

    for file in files:
        path = os.path.join(folder, file)
        try:
            image = load_image_rgb(path)
            encodings = face_recognition.face_encodings(image)
            print(f"[Encoding] {file} → {len(encodings)} face(s) found")

            if encodings:
                known_encodings.append(encodings[0])
                name = os.path.splitext(file)[0].replace("_", " ").title()
                known_names.append(name)
            else:
                print(f"⚠️ No face found in {file}, skipping.")
        except Exception as e:
            print(f"[ERROR] Failed to process {file}: {e}")

# 🧠 Recognize face from RGB frame and location
def recognize_face(rgb_frame, location, tolerance=0.4):
    rgb_frame = np.array(rgb_frame, dtype=np.uint8)
    encodings = face_recognition.face_encodings(rgb_frame, [location])

    if not encodings:
        print("[Face Recog] No encoding found for detected face — treating as unknown")
        return "Unknown"

    encoding = encodings[0]

    if not known_encodings:
        print("[Face Recog] No known encodings available — treating as unknown")
        return "Unknown"

    matches = face_recognition.compare_faces(known_encodings, encoding, tolerance=tolerance)
    print(f"[Match Check] Comparing to: {known_names}")
    print(f"[Match Result] {matches}")

    if True in matches:
        match_index = matches.index(True)
        return known_names[match_index]
    else:
        return "Unknown"