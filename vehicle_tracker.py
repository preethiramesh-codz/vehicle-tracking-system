from ultralytics import YOLO
import cv2

# Load YOLOv8 Model
model = YOLO("yolov8n.pt")

# Load Video
cap = cv2.VideoCapture("videos/traffic.mp4")

# Vehicle Classes
vehicle_classes = [2, 3, 5, 7]

cv2.namedWindow("Vehicle Tracking System", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Vehicle Tracking System", 1280, 720)

while True:

    success, frame = cap.read()

    if not success:
        break

    frame = cv2.resize(frame, (1280, 720))

    results = model(frame)

    vehicle_count = 0

    for result in results:

        for box in result.boxes:

            cls = int(box.cls[0])

            if cls in vehicle_classes:

                vehicle_count += 1

                x1, y1, x2, y2 = map(int, box.xyxy[0])

                confidence = float(box.conf[0])

                label = f"{model.names[cls]} {confidence:.2f}"

                cv2.rectangle(
                    frame,
                    (x1, y1),
                    (x2, y2),
                    (0, 255, 0),
                    2
                )

                cv2.putText(
                    frame,
                    label,
                    (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0, 255, 0),
                    2
                )

    cv2.putText(
        frame,
        f"Vehicles Detected: {vehicle_count}",
        (20, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 0, 255),
        3
    )

    cv2.imshow("Vehicle Tracking System", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()