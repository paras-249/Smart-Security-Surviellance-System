# Email alert settings
EMAIL_SENDER = "doyeparas196@gmail.com"
EMAIL_PASSWORD = "bfff romc lysl astl"
EMAIL_RECEIVER = "parasdoye196@gmail.com"

# SMS alert settings via Twilio
TWILIO_SID = "ACafac75a9293ebbcbbcdac8b26254cfbd"
TWILIO_TOKEN = "f3ac1ff9d4cdbdf468e1e3559d398f33"
TWILIO_PHONE = "+19413890084"
OWNER_PHONE = "+918459536715"

TWILIO_WHATSAPP_FROM = "whatsapp:+14155238886"
OWNER_WHATSAPP = "whatsapp:+918459536715"



# Model and storage paths
YOLO_MODEL_PATH = "models/yolov8s.pt"
SNAPSHOT_DIR = "media/snapshots/"
LOG_FILE = "logs/detection_log.txt"

# YAML config loader
import yaml

def load_config(path="objects.yaml"):
    with open(path, "r") as f:
        config = yaml.safe_load(f)

    # Voice alert settings
    config["voice_alert_enabled"] = True  # Toggle voice alerts on/off
    config["preferred_language"] = "en"   # Options: "en", "hi", "mr"

    return config

def get_threat_lists(config):
    danger = config.get("danger_objects", [])
    low_risk = config.get("low_risk_objects", [])
    return danger, low_risk