# Assistive Vision

Real-time object detection and distance estimation using YOLOv8 and OpenCV. Highlights nearby objects with color alerts and optional audio warnings.

## Features
- Detects multiple objects from webcam feed in real-time.
- Estimates approximate distance of each object.
- Color-coded bounding boxes:
  - 🔴 Red: object too close
  - 🟢 Green: safe distance
- Optional audio alert for nearby objects.
- Cross-platform (Windows, Mac, Linux).

## Requirements
- Python 3.10+
- ultralytics
- opencv-python
- playsound (Linux/Mac)

## Installation
```bash
git clone https://github.com/yourusername/Assistive-Vision.git
cd Assistive-Vision
pip install -r requirements.txt
