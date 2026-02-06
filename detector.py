from ultralytics import YOLO

# 🔹 Use better model (recommended)
model = YOLO("yolov8s.pt")   # yolov8n is weak, s is stable

# 🔹 Classes we care about (YOLO names)
ALLOWED_CLASSES = {
    "person",
    "knife",
    "scissors",
    "cell phone",
    "backpack"
}

# 🔹 Confidence thresholds
PERSON_CONF = 0.60
OBJECT_CONF = 0.40

def detect_intruders(frame):
    results = model.predict(frame, conf=0.4, verbose=False)

    intruders = []
    objects = []

    for r in results:
        for box in r.boxes:
            class_id = int(box.cls[0])
            class_name = model.names[class_id]
            confidence = float(box.conf[0])

            # ❌ Ignore unwanted objects
            if class_name not in ALLOWED_CLASSES:
                continue

            # 🔹 Confidence filter
            if class_name == "person" and confidence < PERSON_CONF:
                continue
            if class_name != "person" and confidence < OBJECT_CONF:
                continue

            intruders.append((box, class_name, confidence))
            objects.append(class_name)

    return intruders, objects
