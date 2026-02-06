import cv2
import time

cap = cv2.VideoCapture(0)
cv2.namedWindow("Test Feed", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Test Feed", 640, 480)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    cv2.imshow("Test Feed", frame)
    time.sleep(0.01)
    if cv2.waitKey(10) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()