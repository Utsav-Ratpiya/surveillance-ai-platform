# config/config.py
import os

# Base directory (project root)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Model Path (yolov8s is small/accurate, yolov8n is fast/lightweight, yolov8m is medium/slower)
MODEL_PATH = os.path.join(BASE_DIR, "models", "yolov8s.pt")
# MODEL_PATH = os.path.join(BASE_DIR, "models", "yolov8n.pt")
# MODEL_PATH = os.path.join(BASE_DIR, "models", "yolov8m.pt")

# Video Source (0 for webcam, or path to video file)
VIDEO_SOURCE = 0

# Confidence Threshold (Adjusted to 0.45 for YOLOv8 Small CPU accuracy/speed balance)
CONFIDENCE_THRESHOLD = 0.45

# Outputs
OUTPUT_VIDEO = os.path.join(BASE_DIR, "outputs", "tracked_output.mp4")
DATABASE_PATH = os.path.join(BASE_DIR, "database", "tracking.db")

# Display
WINDOW_NAME = "Surveillance Analytics"