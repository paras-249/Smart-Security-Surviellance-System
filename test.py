import face_recognition
import cv2

image_path = "known_faces/paras.jpg"  # Replace with your actual image name
image = face_recognition.load_image_file(image_path)
locations = face_recognition.face_locations(image)

if len(locations) == 0:
    print("❌ No face detected in image")
else:
    print(f"✅ Detected {len(locations)} face(s) in image")

    # Optional: Show the image with bounding box
    for top, right, bottom, left in locations:
        cv2.rectangle(image, (left, top), (right, bottom), (0, 255, 0), 2)

    cv2.imshow("Face Detection Test", cv2.cvtColor(image, cv2.COLOR_RGB2BGR))
    cv2.waitKey(0)
    cv2.destroyAllWindows()