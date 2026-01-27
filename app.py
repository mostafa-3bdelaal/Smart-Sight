from ultralytics import YOLO
import cv2
import math
import platform

# مكتبات الصوت حسب النظام
if platform.system() == "Windows":
    import winsound
else:
    from playsound import playsound

# تحميل موديل YOLO
model = YOLO("yolov8n.pt")

# تشغيل الكاميرا
cap = cv2.VideoCapture(0)
cv2.namedWindow("Assistive Vision - All Objects", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Assistive Vision - All Objects", 1280, 720)

# ثابت المعايرة (يتظبط حسب الكاميرا)
K = 40000
alert_distance = 150  # المسافة للتحذير بالسم

# مسار ملف صوت التحذير (لو مش ويندوز)
alert_sound_file = "alert.mp3"  # ضع هنا ملف mp3 أو wav مناسب

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    results = model(frame)[0]

    for box, cls in zip(results.boxes.xyxy, results.boxes.cls):
        x1, y1, x2, y2 = map(int, box)
        label = model.names[int(cls)]
        area = (x2 - x1) * (y2 - y1)

        # حساب المسافة التقديرية
        distance_cm = int(K / math.sqrt(area)) if area > 0 else 0

        # التحقق إذا الجسم قريب
        if distance_cm < alert_distance:
            color = (0, 0, 255)   # أحمر للصندوق
            thickness = 3
            # إصدار صوت التحذير
            try:
                if platform.system() == "Windows":
                    winsound.Beep(1000, 200)  # تردد 1000Hz لمدة 200ms
                else:
                    playsound(alert_sound_file)  # يحتاج ملف صوت
            except:
                pass  # لو الصوت غير متاح
        else:
            color = (0, 255, 0)   # أخضر للصندوق
            thickness = 2

        text = f"{label} - {distance_cm} cm"
        (text_width, text_height), _ = cv2.getTextSize(
            text, cv2.FONT_HERSHEY_SIMPLEX, 0.7, thickness
        )

        # رسم الصندوق
        cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)

        # خلفية النص
        cv2.rectangle(
            frame,
            (x1, y1 - text_height - 10),
            (x1 + text_width + 10, y1),
            (0, 0, 0),
            -1
        )

        # كتابة النص
        cv2.putText(
            frame,
            text,
            (x1 + 5, y1 - 5),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            color,
            thickness
        )

    cv2.imshow("Assistive Vision - All Objects", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
