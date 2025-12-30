import cv2
import os

VIDEO_DIR = "wagons_output"   # your split wagon videos
OUTPUT_DIR = "output"
FRAMES_PER_WAGON = 3

os.makedirs(OUTPUT_DIR, exist_ok=True)


def extract_wagon_frames(video_path, save_dir):
    cap = cv2.VideoCapture(video_path)
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    if total_frames <= 0:
        print("⚠ Skipping empty video:", video_path)
        cap.release()
        return

    # Ignore connector regions (first & last 5%)
    start = int(total_frames * 0.05)
    end = int(total_frames * 0.95)

    usable_frames = end - start
    if usable_frames <= FRAMES_PER_WAGON:
        print("⚠ Video too short:", video_path)
        cap.release()
        return

    step = usable_frames // FRAMES_PER_WAGON

    os.makedirs(save_dir, exist_ok=True)

    for i in range(FRAMES_PER_WAGON):
        frame_no = start + i * step + step // 2
        cap.set(cv2.CAP_PROP_POS_FRAMES, frame_no)

        ret, frame = cap.read()
        if ret:
            img_path = os.path.join(save_dir, f"frame_{i+1}.jpg")
            cv2.imwrite(img_path, frame)

    cap.release()
    print("✅ Extracted 3 frames from", os.path.basename(video_path))


def main():
    for video_file in os.listdir(VIDEO_DIR):
        if not video_file.lower().endswith(".mp4"):
            continue

        video_path = os.path.join(VIDEO_DIR, video_file)
        name = os.path.splitext(video_file)[0]
        save_folder = os.path.join(OUTPUT_DIR, name)

        extract_wagon_frames(video_path, save_folder)


if __name__ == "__main__":
    main()
