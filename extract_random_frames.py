import cv2
import os
import random

video_path = "raw_train_video.mp4"
output_dir = "random_frames"
os.makedirs(output_dir, exist_ok=True)

cap = cv2.VideoCapture(video_path)
total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

# Number of frames you want to extract
num_frames_to_extract = 30  # you can change this

# Randomly select frame numbers
frame_numbers = sorted(random.sample(range(total_frames), num_frames_to_extract))

frame_count = 0
saved_count = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    if frame_count in frame_numbers:
        img_name = f"frame_{frame_count:05d}.jpg"
        cv2.imwrite(os.path.join(output_dir, img_name), frame)
        saved_count += 1

    frame_count += 1

cap.release()
print(f"Total frames extracted: {saved_count}")
