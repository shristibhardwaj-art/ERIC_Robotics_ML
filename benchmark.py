import time
import torch
from ultralytics import YOLO

model = YOLO("yolo11n.pt")
image = "test.jpg"

devices = ["cpu"]
if torch.cuda.is_available():
    devices.append("cuda")

for device in devices:
    for _ in range(5):
        model.predict(image, device=device, verbose=False)

    iterations = 30
    start = time.time()

    for _ in range(iterations):
        model.predict(image, device=device, verbose=False)

    elapsed = time.time() - start
    print(device, "FPS:", round(iterations / elapsed, 2))
