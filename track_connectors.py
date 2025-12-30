import cv2
from ultralytics import YOLO

# -------- PATHS --------
VIDEO_PATH = "raw_train_video.mp4"
MODEL_PATH = "runs/detect/train/weights/best.pt"

# -------- LOAD MODEL --------
model = YOLO(MODEL_PATH)

# -------- VIDEO --------
cap = cv2.VideoCapture(VIDEO_PATH)
fps = int(cap.get(cv2.CAP_PROP_FPS))
frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))

RIGHT_EDGE_X = 0.9 * frame_width
QUARTER_X = 0.25 * frame_width
WAIT_FRAMES = 3 * fps  # 3 seconds

frame_num = 0
first_connector_seen = False
first_connector_exit_frame = None
waiting_for_next_connector = False

print("\n--- CONNECTOR TRACKING STARTED ---\n")

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    frame_num += 1

    results = model(frame, conf=0.4, verbose=False)

    for r in results:
        for box in r.boxes:
            cls_id = int(box.cls[0])
            cls_name = model.names[cls_id]

            if cls_name != "connector":
                continue

            x1, y1, x2, y2 = box.xyxy[0]
            center_x = int((x1 + x2) / 2)

            print(f"Frame {frame_num} | connector at X={center_x}")

            # FIRST CONNECTOR
            if not first_connector_seen:
                first_connector_seen = True
                print("  → First connector detected")

            # FIRST CONNECTOR MOVING TO RIGHT EDGE
            if first_connector_seen and not waiting_for_next_connector:
                if center_x >= RIGHT_EDGE_X:
                    first_connector_exit_frame = frame_num
                    print("  → Connector near RIGHT EDGE")

                if first_connector_exit_frame:
                    if frame_num - first_connector_exit_frame >= WAIT_FRAMES:
                        waiting_for_next_connector = True
                        print("  → 3 seconds passed, waiting for NEXT connector")

            # NEXT CONNECTOR CUT POINT
            if waiting_for_next_connector:
                if center_x >= QUARTER_X:
                    print("  >>> CUT POINT FOUND (1/4th width reached) <<<")

    if frame_num % 200 == 0:
        print(f"-- processed frame {frame_num} --")

cap.release()
print("\n--- TRACKING COMPLETE ---")
