import cv2
from ultralytics import YOLO
import os

# ================= USER SETTINGS =================
VIDEO_PATH = "raw_train_video.mp4"
MODEL_PATH = "runs/detect/train/weights/best.pt"
OUTPUT_DIR = "wagons_output"

CONF_THRESHOLD = 0.5
CENTER_LEFT = 0.25    # ignore extreme left
CENTER_RIGHT = 0.75   # ignore extreme right

CONNECTOR_MISSING_FRAMES = 15   # frames connector must be absent (kills flicker)
MIN_WAGON_FRAMES = 40           # minimum wagon length (≈2 sec @20fps)

# =================================================

os.makedirs(OUTPUT_DIR, exist_ok=True)

model = YOLO(MODEL_PATH)
cap = cv2.VideoCapture(VIDEO_PATH)

fps = cap.get(cv2.CAP_PROP_FPS)
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

fourcc = cv2.VideoWriter_fourcc(*'mp4v')

frame_idx = 0
wagon_id = 1
wagon_writer = None
wagon_start_frame = None

state = "WAIT_FIRST_CONNECTOR"
missing_counter = 0
last_split_frame = -9999

print("\n--- SPLITTING WAGONS (FLICKER-RESISTANT) STARTED ---\n")

def connector_in_center(results):
    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            conf = float(box.conf[0])
            if conf < CONF_THRESHOLD:
                continue

            label = model.names[cls]
            if label != "connector":
                continue

            x1, y1, x2, y2 = box.xyxy[0]
            cx = (x1 + x2) / 2 / width

            if CENTER_LEFT <= cx <= CENTER_RIGHT:
                return True
    return False

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame_idx += 1
    results = model(frame, verbose=False)

    connector_detected = connector_in_center(results)

    # ---------------- STATE MACHINE ----------------

    if state == "WAIT_FIRST_CONNECTOR":
        if connector_detected:
            wagon_start_frame = frame_idx
            wagon_path = os.path.join(OUTPUT_DIR, f"wagon_{wagon_id}.mp4")
            wagon_writer = cv2.VideoWriter(wagon_path, fourcc, fps, (width, height))
            state = "WAIT_CONNECTOR_EXIT"
            missing_counter = 0
            print(f"▶ START Wagon {wagon_id} at frame {frame_idx}")

    elif state == "WAIT_CONNECTOR_EXIT":
        if connector_detected:
            missing_counter = 0
        else:
            missing_counter += 1
            if missing_counter >= CONNECTOR_MISSING_FRAMES:
                state = "WAIT_NEXT_CONNECTOR"

    elif state == "WAIT_NEXT_CONNECTOR":
        if connector_detected:
            if frame_idx - wagon_start_frame >= MIN_WAGON_FRAMES:
                wagon_writer.release()
                print(f"✂ END Wagon {wagon_id} at frame {frame_idx}")

                wagon_id += 1
                wagon_start_frame = frame_idx
                wagon_path = os.path.join(OUTPUT_DIR, f"wagon_{wagon_id}.mp4")
                wagon_writer = cv2.VideoWriter(wagon_path, fourcc, fps, (width, height))
                print(f"▶ START Wagon {wagon_id} at frame {frame_idx}")

                state = "WAIT_CONNECTOR_EXIT"
                missing_counter = 0

    # Write frame if wagon is active
    if wagon_writer is not None:
        wagon_writer.write(frame)

    if frame_idx % 300 == 0:
        print(f"-- processed frame {frame_idx} --")

# Cleanup
if wagon_writer is not None:
    wagon_writer.release()

cap.release()

print("\n✅ DONE. Wagons saved in:", OUTPUT_DIR)
