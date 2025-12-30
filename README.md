# Train Video Inspection Project

## Overview
This project processes CCTV side-view videos of trains to:

1. Split the full train video into individual wagons (coaches)
2. Detect connectors between wagons
3. Identify door status (`door_closed` or `door_open`) using YOLO
4. Extract minimal frames to cover the full length of each wagon
5. Generate a professional **Train Inspection Report PDF**  

---

## Project Structure

```

C:\train_video_project
│
├── output/                   # Extracted frames for PDF (3 per wagon)
├── splitted_videos/          # Videos of individual wagons
├── train_video_project.py    # Main processing scripts
├── split_wagons.py           # Wagon splitting script
├── extract_images_for_report.py  # Extract frames for PDF
├── generate_train_report.py  # Generate PDF report
├── yolo_dataset/             # Labeled YOLO dataset
│   ├── images/
│   └── labels/
├── venv/                     # Virtual environment (not pushed to GitHub)
├── README.md                 # Project documentation
└── ...

````

---

## Requirements

- Python 3.11.9  
- Virtual environment recommended (`venv`)  

**Libraries**:

```bash
pip install opencv-python moviepy torch ultralytics reportlab
````

---

## Usage

### 1️⃣ Activate virtual environment

```bash
cd C:\train_video_project
venv\Scripts\activate
```

---

### 2️⃣ Split Train Video into Wagons

```bash
python split_wagons.py
```

* Detects connectors between wagons
* Generates individual wagon videos in `splitted_videos/`

---

### 3️⃣ Extract frames for PDF

```bash
python extract_images_for_report.py
```

* Extracts 3 frames per wagon (connector-to-connector)
* Saves frames in `output/wagon_<n>/`

---

### 4️⃣ Generate PDF Report

```bash
python generate_train_report.py
```

* Creates `Train_Inspection_Report_<timestamp>.pdf`
* Includes:

  * Summary page
  * One page per wagon with extracted frames

---

## YOLO Detection

* Trained on labeled images (`yolo_dataset/`)
* Detects:

  * `door_closed`
  * `connector`

---


## Author

Prabhavathy
[GitHub](https://github.com/Prabhavathy30)

```
