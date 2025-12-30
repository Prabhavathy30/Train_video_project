from ultralytics import YOLO
import os

# Load YOLOv8n model
model = YOLO("yolov8n.pt")

input_dir = "frames"
output_dir = "annotated_frames"
os.makedirs(output_dir, exist_ok=True)

# Detect and save annotated images
for img_name in os.listdir(input_dir):
    if img_name.endswith(".jpg"):
        img_path = os.path.join(input_dir, img_name)
        results = model.predict(source=img_path, save=True)
        # Move saved image to our folder
        for result in results:
            result_path = result.plot()  # get annotated image
            # Save it manually
            from cv2 import imwrite
            save_path = os.path.join(output_dir, img_name)
            imwrite(save_path, result_path)
