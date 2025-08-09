import os
import subprocess
import sys

# Install required packages
subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "ultralytics", "opencv-python"])

# Now import YOLO
from ultralytics import YOLO

# Define paths
DATASET_PATH = "/kaggle/input/object-detection-data-yolov8"
DATA_YAML_PATH = os.path.join(DATASET_PATH, "data.yaml")
MODEL_OUTPUT_PATH = "/kaggle/working/models"

# Create output directory if it doesn't exist
os.makedirs(MODEL_OUTPUT_PATH, exist_ok=True)

# Load YOLOv8 model - will auto-download yolov8n.pt if not found
model = YOLO("yolov8n.pt")

# Train the model
model.train(
    data=DATA_YAML_PATH,
    epochs=50,
    imgsz=640,
    batch=16,
    project=MODEL_OUTPUT_PATH,
    name="custom_yolov8_model",
    exist_ok=True,
    save=True,
    val=True,
    device=0  # Use GPU if available
)
