# config/config.py
import os

# Base directory (project root)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Model Path (yolov8m is medium/highly accurate, yolov8s is standard, yolov8n is fast/lightweight)
MODEL_PATH = os.path.join(BASE_DIR, "models", "yolov8m.pt")
# MODEL_PATH = os.path.join(BASE_DIR, "models", "yolov8s.pt")
# MODEL_PATH = os.path.join(BASE_DIR, "models", "yolov8n.pt")

# Video Source (0 for webcam, or path to video file)
VIDEO_SOURCE = 0

# Confidence Threshold (Balanced at 0.50 for the Medium model accuracy)
CONFIDENCE_THRESHOLD = 0.50

# Classes of Interest to detect (excluding irrelevant classes like remote [65] and train [6] to prevent errors)
# 0: person, 24: backpack, 26: handbag, 56: chair, 57: couch, 59: bed, 60: dining table, 62: tv, 63: laptop, 64: mouse, 66: keyboard, 67: cell phone, 73: book
CLASSES_OF_INTEREST = [0, 24, 26, 56, 57, 59, 60, 62, 63, 64, 66, 67, 73]

# Outputs
OUTPUT_VIDEO = os.path.join(BASE_DIR, "outputs", "tracked_output.mp4")
DATABASE_PATH = os.path.join(BASE_DIR, "database", "tracking.db")

# Display
WINDOW_NAME = "Surveillance Analytics"