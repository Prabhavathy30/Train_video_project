import os

labels_dir = "random_frames"
CONNECTOR_CLASS_ID = "1"   # from classes.txt

connector_frames = []

for file in os.listdir(labels_dir):
    if file.endswith(".txt") and file != "classes.txt":
        file_path = os.path.join(labels_dir, file)

        with open(file_path, "r") as f:
            lines = f.readlines()

        for line in lines:
            class_id = line.split()[0]
            if class_id == CONNECTOR_CLASS_ID:
                # extract frame number from filename
                frame_num = int(file.replace("frame_", "").replace(".txt", ""))
                connector_frames.append(frame_num)

connector_frames = sorted(connector_frames)

print("Connector frame numbers:")
for f in connector_frames:
    print(f)
