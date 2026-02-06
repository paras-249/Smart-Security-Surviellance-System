import cv2
import threading
import numpy as np
from datetime import datetime
from detector import detect_intruders
from config import load_config, get_threat_lists
from storage import save_snapshot, log_detection
from alert import send_email, send_sms
from voice_alert import speak_alert

# === Haar Face Detection Setup ===
def initialize_detector():
    cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    face_cascade = cv2.CascadeClassifier(cascade_path)
    if face_cascade.empty():
        raise IOError("Failed to load Haar cascade.")
    return face_cascade

def detect_faces(frame, face_cascade):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray = cv2.equalizeHist(gray)
    faces = face_cascade.detectMultiScale(gray, 1.1, 5, minSize=(30,30))
    print(f"[Debug] Haar detected faces: {len(faces)}")
    return faces

def draw_faces(frame, faces):
    for (x,y,w,h) in faces:
        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)
        cv2.putText(frame,"Unknown",(x,y-10),
                    cv2.FONT_HERSHEY_SIMPLEX,0.6,(0,255,0),2)

# === Config ===
config = load_config()
danger_objects, low_risk_objects = get_threat_lists(config)
preferred_lang = config.get("preferred_language","en")
cooldown_seconds = config.get("cooldown_seconds",10)

face_cascade = initialize_detector()
cap = cv2.VideoCapture(0)

cv2.namedWindow("Smart Security Feed", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Smart Security Feed",640,480)

frame_skip = 5
frame_count = 0
last_alert_time = None
last_intruders = []
last_objects = []
persist_frames = 11
persist_counter = 0

while True:

    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.resize(frame,(640,480))
    frame_count += 1

    intruders, objects = [], []

    # === YOLO Detection ===
    if frame_count % frame_skip == 0:
        intruders, objects = detect_intruders(frame)
        if intruders:
            last_intruders = intruders
            last_objects = objects
            persist_counter = persist_frames
        else:
            last_intruders = []
            last_objects = []
            persist_counter = 0

    elif persist_counter > 0:
        intruders = last_intruders
        objects = last_objects
        persist_counter -= 1

    print("Detected objects:", objects)

    # === Detection Flags ===
    person_detected = "person" in objects
    is_threat = any(obj in danger_objects for obj in objects)

    # === Draw Boxes ===
    for box, class_name, confidence in intruders:

        if confidence < 0.5:
            continue

        x1,y1,x2,y2 = map(int, box.xyxy[0])
        label = f"{class_name} ({round(confidence*100,1)}%)"

        if class_name in danger_objects:
            box_color = (0,0,255)
        else:
            box_color = (255,255,255)

        cv2.rectangle(frame,(x1,y1),(x2,y2),box_color,2)
        cv2.putText(frame,label,(x1,y1-10),
                    cv2.FONT_HERSHEY_SIMPLEX,0.6,box_color,2)

    # === Face Detection ===
    faces = []
    face_names = []
    is_unknown_face = False

    if frame_count % 5 == 0:
        try:
            faces = detect_faces(frame, face_cascade)
            draw_faces(frame, faces)
            face_names = ["Unknown"]*len(faces)

            # 🔥 Only treat as unknown face if person exists
            is_unknown_face = len(faces)>0 and person_detected

        except Exception as e:
            print("[Haar Error]", e)

    print(f"[Alert Check] threat={is_threat}, person={person_detected}, face={is_unknown_face}")

    # 🔥 NEW VALID LOGIC
    valid_detection = is_threat or person_detected or is_unknown_face

    # === ALERT SYSTEM ===
    if valid_detection:

        now = datetime.now()

        if not last_alert_time or (now-last_alert_time).total_seconds()>cooldown_seconds:

            reasons=[]
            if is_threat:
                reasons.append("Threat")
            elif person_detected:
                reasons.append("Unknown person")

            message = f"{' & '.join(reasons)} detected at {now.strftime('%Y-%m-%d %H:%M:%S')}. Objects: {objects}"

            snapshot_path = save_snapshot(frame, frame_count, label="alert")

            log_detection(message,[snapshot_path],faces=face_names,
                          threat_level="HIGH",alert_status="ALERT SENT")

            threading.Thread(target=send_email,args=([snapshot_path],message),daemon=True).start()
            threading.Thread(target=send_sms,args=(message,),daemon=True).start()

            # 🔥 VOICE PRIORITY FIXED
            if is_threat:
                print("[VOICE] Danger object")
                speak_alert("danger_object",lang=preferred_lang)

            elif person_detected:
                print("[VOICE] Unauthorized person")
                speak_alert("unknown_person",lang=preferred_lang)

            last_alert_time = now

    debug_text = f"Frame:{frame_count} Faces:{len(face_names)} Alert:{'YES' if valid_detection else 'NO'}"
    cv2.putText(frame,debug_text,(10,30),
                cv2.FONT_HERSHEY_SIMPLEX,0.7,(255,255,255),2)

    cv2.imshow("Smart Security Feed",frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord("q"):
        break

    if cv2.getWindowProperty("Smart Security Feed",cv2.WND_PROP_VISIBLE)<1:
        break

cap.release()
cv2.destroyAllWindows()
