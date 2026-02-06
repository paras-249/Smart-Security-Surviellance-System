from datetime import datetime
import cv2

def get_timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def annotate_frame(frame, text, position=(10, 30), color=(0, 255, 0)):
    cv2.putText(frame, text, position, cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
    return frame