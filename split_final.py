from moviepy.editor import VideoFileClip
import os

video_path = "raw_train_video.mp4"
clip = VideoFileClip(video_path)

# Cleaned connector times (seconds)
times = [
    0,
    12.9, 15.0, 20.0, 21.2, 27.2, 27.8, 39.7,
    55.0, 59.2, 61.1, 73.7, 74.5, 97.7,
    111.2, 121.9, 130.8, 142.5, 145.9,
    151.9, 161.4, 178.2, 187.4,
    clip.duration
]

os.makedirs("coaches", exist_ok=True)

for i in range(len(times) - 1):
    start = times[i]
    end = times[i + 1]

    filename = f"coach_{i+1}.mp4"
    clip.subclip(start, end).write_videofile(
        os.path.join("coaches", filename),
        codec="libx264",
        audio=False,
        verbose=False,
        logger=None
    )

print("Video splitting completed.")
