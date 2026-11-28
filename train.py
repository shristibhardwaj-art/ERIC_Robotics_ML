from ultralytics import YOLO

# Requires a prepared and labelled three-class YOLO dataset.
model = YOLO("yolo11n.pt")

model.train(
    data="data.yaml",
    epochs=30,
    imgsz=640,
    batch=8,
    workers=2,
    project="runs/detect",
    name="eric_robotics"
)

print("Training completed.")
