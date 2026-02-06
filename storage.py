import os
import cv2
from datetime import datetime
from config import SNAPSHOT_DIR, LOG_FILE

def ensure_folder(path):
    os.makedirs(path, exist_ok=True)

def save_snapshot(frame, count, label="intruder_face"):
    ensure_folder(SNAPSHOT_DIR)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{label}_{timestamp}_{count}.jpg"
    path = os.path.join(SNAPSHOT_DIR, filename)
    cv2.imwrite(path, frame)
    return path

def log_detection(message, snapshot_paths=None, faces=None, threat_level="UNKNOWN", alert_status="UNSPECIFIED"):
    ensure_folder(os.path.dirname(LOG_FILE))

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] {message}"

    if snapshot_paths:
        log_entry += f" | Snapshots: {', '.join(snapshot_paths)}"
    if faces:
        log_entry += f" | Faces: {', '.join(faces)}"
    
    log_entry += f" | Threat Level: {threat_level} | Alert Status: {alert_status}"

    with open(LOG_FILE, "a") as f:
        f.write(log_entry + "\n")