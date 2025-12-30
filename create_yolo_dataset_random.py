import os
import random
import shutil

# ---------- User Settings ----------
source_folder = r"C:\Users\Prabh\OneDrive\Desktop\train_video_project\random_frames"
yolo_dataset_folder = r"C:\Users\Prabh\OneDrive\Desktop\train_video_project\yolo_dataset"
# -----------------------------------

# Create YOLO folder structure
images_folder = os.path.join(yolo_dataset_folder, "images")
labels_folder = os.path.join(yolo_dataset_folder, "labels")
os.makedirs(images_folder, exist_ok=True)
os.makedirs(labels_folder, exist_ok=True)

# Get all image files (jpg, png)
all_images = [f for f in os.listdir(source_folder) if f.lower().endswith(('.jpg', '.png'))]

# Shuffle randomly
random.shuffle(all_images)

# Process each image
for i, img_name in enumerate(all_images, start=1):
    base_name = os.path.splitext(img_name)[0]
    
    # New filenames
    new_image_name = f"frame_{i}.jpg"
    new_label_name = f"frame_{i}.txt"

    # Source paths
    src_img_path = os.path.join(source_folder, img_name)
    src_label_path = os.path.join(source_folder, f"{base_name}.txt")

    # Destination paths
    dst_img_path = os.path.join(images_folder, new_image_name)
    dst_label_path = os.path.join(labels_folder, new_label_name)

    # Copy image
    shutil.copy(src_img_path, dst_img_path)

    # Copy label if it exists
    if os.path.exists(src_label_path):
        shutil.copy(src_label_path, dst_label_path)
    else:
        print(f"Warning: Label file not found for {img_name}")

print("✅ YOLO dataset created successfully!")
