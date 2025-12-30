from moviepy.editor import VideoFileClip

clip = VideoFileClip("raw_train_video.mp4")
print("FPS:", clip.fps)
print("Duration (seconds):", clip.duration)
