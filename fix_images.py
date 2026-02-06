from PIL import Image
import os

def resave_images(folder="known_faces"):
    for filename in os.listdir(folder):
        if not filename.lower().endswith((".jpg", ".jpeg", ".png")):
            continue
        path = os.path.join(folder, filename)
        try:
            img = Image.open(path).convert("RGB")
            clean_path = os.path.join(folder, f"cleaned_{filename}")
            img.save(clean_path, format="JPEG", quality=95)
            print(f"[CLEANED] Saved: {clean_path}")
        except Exception as e:
            print(f"[ERROR] Could not process {filename}: {e}")

resave_images()
