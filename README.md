# ERIC Robotics - Object Detection and Distance Estimation

**Author:** Srishti Bhardwaj

**GitHub:** shristibhardwaj-art

**Email:** shristi.bhardwaj@adypu.edu.in

**Phone:** [Add your phone number before submission]

## Project Overview

This project explores object detection and monocular distance
estimation for robotics navigation.

The system targets:
- Traffic cones
- Road barriers
- Stop signs

## Technologies

- Python
- YOLO11n
- YOLOv8s-World
- OpenCV
- PyTorch
- Google Colab

## Object Detection

YOLO-World is used as a pretrained open-vocabulary detector.
The target classes are defined using text prompts.

## Distance Estimation

The approximate distance is calculated using:

D = (H * F) / h

Where:
- D = Estimated distance in metres
- H = Assumed real-world object height in metres
- F = Camera focal length in pixels
- h = Bounding-box height in pixels

The current implementation uses assumed object dimensions
and a focal length of 800 pixels.

These values require camera calibration for accurate results.

## Performance Benchmark

Measured baseline results using YOLO11n:

| Device | FPS |
|---|---:|
| CPU | 8.87 |
| GPU | 52.80 |

GPU achieved approximately 5.95 times the CPU throughput
in this particular test.

Results depend on hardware, image size and runtime settings.

## Model Optimization

The project uses a lightweight YOLO11n baseline.
Further experiments can include FP16, INT8 quantization,
ONNX export and pruning.

No quantization or pruning improvement is claimed yet.

## Dataset

BDD100K is the referenced dataset.

The supplied segmentation labels are not equivalent to
the YOLO bounding-box annotations required by train.py.

Prepare labelled cone, barrier and stop-sign examples
before running the fine-tuning script.

## Project Structure

- main.py: Object detection and distance annotation
- distance.py: Geometric distance estimation
- train.py: Transfer-learning training script
- benchmark.py: CPU/GPU benchmarking
- data.yaml: Dataset configuration
- outputs/: Detection results

## Limitations

- Monocular distance is approximate.
- Camera calibration is required for reliable measurements.
- Object dimensions are assumed.
- Pretrained detection does not guarantee detection of every target.
- Custom fine-tuning requires labelled training data.

## Contact

Name: Srishti Bhardwaj
Phone: 8756079796
Email: shristi.bhardwaj@adypu.edu.in
