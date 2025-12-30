import cv2

video_path = "raw_train_video.mp4"
cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("❌ Video cannot be opened")
else:
    print("✅ Video opened successfully")

    frame_count = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        frame_count += 1

    print("Total frames:", frame_count)

cap.release()
