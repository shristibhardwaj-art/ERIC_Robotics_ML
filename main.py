import cv2
from ultralytics import YOLO
from distance import DistanceEstimator

MODEL_PATH = "yolov8s-world.pt"

model = YOLO(MODEL_PATH)

classes = ["traffic cone", "road barrier", "stop sign"]
model.set_classes(classes)

estimator = DistanceEstimator(focal_length=800)

image_path = input("Enter image path: ")

results = model.predict(
    image_path,
    conf=0.15,
    imgsz=640,
    verbose=False
)

frame = cv2.imread(image_path)

for result in results:
    for box in result.boxes:
        class_name = result.names[int(box.cls[0])]

        x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())
        box_height = y2 - y1

        distance = estimator.estimate(class_name, box_height)

        if distance is None:
            continue

        label = f"{class_name}: {distance:.2f}m"

        cv2.rectangle(frame, (x1, y1), (x2, y2), (0,255,0), 2)
        cv2.putText(
            frame, label, (x1, max(y1-10, 20)),
            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,255,0), 2
        )

cv2.imwrite("outputs/distance_output.jpg", frame)
print("Detection completed. Check outputs folder.")
