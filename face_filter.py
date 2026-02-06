import cv2
import os

# Load Haar cascade model
cascade_path = os.path.join("models", "haarcascade_frontalface_default.xml")
face_cascade = cv2.CascadeClassifier(cascade_path)

# Minimum face size threshold (in pixels)
MIN_FACE_WIDTH = 50
MIN_FACE_HEIGHT = 50

def load_known_faces(folder_path):
    # Placeholder to keep main.py unchanged
    return [], []

def match_faces(frame, known_encodings=None, known_names=None, tolerance=0.6):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(MIN_FACE_WIDTH, MIN_FACE_HEIGHT)
    )

    matches = []
    for (x, y, w, h) in faces:
        if w < MIN_FACE_WIDTH or h < MIN_FACE_HEIGHT:
            continue  # Skip small/partial detections

        name = "Unknown"
        location = (x, y, x + w, y + h)

        # Simulate confidence based on face size (optional)
        face_area = w * h
        confidence = min(1.0, face_area / (frame.shape[0] * frame.shape[1]))  # normalized

        matches.append((name, location, round(confidence, 2)))
    return matches