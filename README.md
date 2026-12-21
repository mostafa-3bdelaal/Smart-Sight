# Smart Sight: object detection with distance alerts

Runs YOLOv8 on a webcam feed, draws a box and an estimated distance on every object it finds, and warns you when something is closer than 150 cm. Built as an assistive-vision prototype for people with low vision.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![YOLOv8](https://img.shields.io/badge/YOLOv8-ultralytics-00FFFF)
![OpenCV](https://img.shields.io/badge/OpenCV-real--time-5C3EE8?logo=opencv&logoColor=white)

## What it does

- Detects every object YOLOv8n knows (80 COCO classes) in each frame, on CPU, in real time.
- Estimates how far each object is and prints it on the box: `person - 142 cm`.
- Colours the box by urgency: **red and thick** under 150 cm, **green** beyond it.
- Beeps when something crosses the 150 cm line: `winsound.Beep(1000, 200)` on Windows, an `alert.mp3` through `playsound` elsewhere. Audio failures are swallowed so a missing sound file never kills the video loop.
- Mirrors the frame so the view matches what you see in a mirror, which is easier to interpret when you are the one holding the camera.
- Press `q` to quit.

## The distance estimate

No depth sensor, so distance comes from apparent size:

```python
distance_cm = K / sqrt(box_area_px)      # K = 40000 by default
```

Box area shrinks with the square of distance, so the square root of the area is roughly proportional to distance, and `K` folds in focal length and average object size. It is a monocular approximation: accurate to a rough band, not a measurement. Calibrate `K` for your camera by standing at a known distance from a person and solving for `K`.

## Stack

| Layer | Choice |
|---|---|
| Detection | Ultralytics YOLOv8n |
| Video and drawing | OpenCV |
| Alerts | `winsound` (Windows) / `playsound` (macOS, Linux) |

## Run it

```bash
git clone https://github.com/mostafa-3bdelaal/Smart-Sight.git
cd Smart-Sight
pip install -r requirements.txt
python app.py
```

On macOS or Linux, put an `alert.mp3` (or wav) next to `app.py`, or the alert stays silent. On Windows nothing extra is needed.

## Tuning

| Setting | Line | Effect |
|---|---|---|
| `K = 40000` | calibration constant | Raise it if distances read too small, lower it if too large |
| `alert_distance = 150` | warning threshold in cm | Move it to match your use case |
| `YOLO("yolov8n.pt")` | model | Swap to `yolov8s` or `yolov8m` for better accuracy at a lower frame rate |

## Limitations

- Monocular distance is an estimate, and it drifts with object type: a small chair far away and a large chair close by can produce the same box area.
- `yolov8n` is the fastest and least accurate YOLOv8 size, chosen to keep CPU frame rate usable.
- The audio alert repeats every frame while an object stays close; a cooldown would be the next fix.

## Author

Mostafa Ahmed, AI engineer.
