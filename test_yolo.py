

from ultralytics import YOLO

# Load the trained model
model = YOLO("C:/Users/Prabh/OneDrive/Desktop/train_video_project/runs/detect/train/weights/best.pt")

# Test on a single image
results = model("C:/Users/Prabh/OneDrive/Desktop/train_video_project/random_frames/frame_00399 - Copy (2).jpg",show=True)


