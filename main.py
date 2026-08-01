# main.py
import cv2
import os
import numpy as np
from config.config import *

from core.tracker import ObjectTracker
from core.video_processor import VideoProcessor
from core.performance import FPSCounter
from core.counter import ObjectCounter
from core.logger import TrackingLogger
from core.reid import AppearanceReID
from database.database import DatabaseManager

# Get dynamic project root directory from config
PROJECT_ROOT = BASE_DIR

# Initialize core components
tracker = ObjectTracker(MODEL_PATH)
video = VideoProcessor(VIDEO_SOURCE)
fps_counter = FPSCounter()
db_manager = DatabaseManager(DATABASE_PATH)
counter = ObjectCounter()
reid_handler = AppearanceReID()

# Initialize file logger targeting reports/event_log.txt
log_file = os.path.join(PROJECT_ROOT, "reports", "event_log.txt")
logger = TrackingLogger(log_file_path=log_file)

logger.info("Initializing Surveillance AI Platform...")
logger.info(f"Loaded YOLOv8 model from: {MODEL_PATH}")
logger.info(f"Database path set to: {DATABASE_PATH}")

# Setup video writer (always output at 640x480 for standardized CPU-resized files)
width, height = 640, 480
fps_val = video.cap.get(cv2.CAP_PROP_FPS)

# Fallback for webcam or unreadable video properties
if fps_val <= 0 or fps_val > 100:
    fps_val = 20.0

os.makedirs(os.path.dirname(OUTPUT_VIDEO), exist_ok=True)
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
out_writer = cv2.VideoWriter(OUTPUT_VIDEO, fourcc, fps_val, (width, height))
logger.info(f"Saving tracked output video to: {OUTPUT_VIDEO}")

def get_color(obj_id):
    """
    Generates a deterministic color based on the object ID to keep box colors consistent.
    """
    np.random.seed(obj_id & 0xFFFF)
    color = tuple(int(x) for x in np.random.randint(40, 230, size=3))
    return color

# Tracking event memory to avoid duplicate logs in rapid frames for same ID
logged_ids = set()
frame_count = 0
skip_frames = 3  # 3 = run YOLO tracking on every 4th frame (quadruples CPU performance for yolov8m)
last_annotated_frame = None

while True:
    # Read frame
    success, frame = video.read_frame()

    if not success:
        logger.info("Finished processing video stream or source disconnected.")
        break

    # Resize frame to standard 640x480 to significantly boost CPU tracking FPS
    frame = cv2.resize(frame, (640, 480))

    # Perform tracking only on non-skipped frames
    if frame_count % (skip_frames + 1) == 0 or last_annotated_frame is None:
        results = tracker.track(frame, conf=CONFIDENCE_THRESHOLD, classes=CLASSES_OF_INTEREST)
        
        # We start drawing on a copy of the current resized frame
        annotated_frame = frame.copy()

        # Check if we have tracking boxes and IDs
        if results[0].boxes is not None:
            if results[0].boxes.id is not None:
                boxes = results[0].boxes.xyxy.cpu().numpy()
                ids = results[0].boxes.id.int().cpu().tolist()
                clss = results[0].boxes.cls.int().cpu().tolist()

                # Keep track of assigned IDs in the current frame to prevent collision
                assigned_ids = set()

                # Process and draw detections
                for box, tracker_id, cls_id in zip(boxes, ids, clss):
                    class_name = tracker.model.names[cls_id]

                    # Match or Register with our custom Re-ID module using assigned_ids filter
                    persistent_id = reid_handler.match_or_register(frame, box, class_name, tracker_id, assigned_ids)
                    assigned_ids.add(persistent_id)

                    # Update unique object counter
                    counter.update(persistent_id)

                    # Insert raw logging data into database for analytics dashboard
                    db_manager.insert_log(
                        timestamp=logger.get_timestamp(),
                        object_id=persistent_id,
                        object_class=class_name,
                        is_intrusion=0
                    )

                    # File/Console logger updates (log once per ID to prevent log bloat)
                    if persistent_id not in logged_ids:
                        logger.info(f"New object detected - ID: {persistent_id}, Class: {class_name}")
                        logged_ids.add(persistent_id)

                    # Draw Bounding Box
                    x1, y1, x2, y2 = map(int, box)
                    color = get_color(persistent_id)
                    cv2.rectangle(annotated_frame, (x1, y1), (x2, y2), color, 2)

                    # Draw Custom Premium Label Tag
                    label_text = f"ID {persistent_id}: {class_name}"
                    (lbl_w, lbl_h), _ = cv2.getTextSize(label_text, cv2.FONT_HERSHEY_SIMPLEX, 0.45, 1)
                    cv2.rectangle(annotated_frame, (x1, y1 - lbl_h - 10), (x1 + lbl_w + 5, y1), color, -1)
                    cv2.putText(
                        annotated_frame,
                        label_text,
                        (x1 + 3, y1 - 5),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.45,
                        (255, 255, 255),
                        1,
                        cv2.LINE_AA
                    )
            else:
                # YOLO detected objects but ByteTrack has not assigned IDs yet
                # Draw simple grey boxes
                boxes = results[0].boxes.xyxy.cpu().numpy()
                clss = results[0].boxes.cls.int().cpu().tolist()
                for box, cls_id in zip(boxes, clss):
                    class_name = tracker.model.names[cls_id]
                    x1, y1, x2, y2 = map(int, box)
                    cv2.rectangle(annotated_frame, (x1, y1), (x2, y2), (180, 180, 180), 1)
                    cv2.putText(
                        annotated_frame,
                        class_name,
                        (x1, y1 - 5),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.4,
                        (180, 180, 180),
                        1,
                        cv2.LINE_AA
                    )

        # Cache the annotated frame for skipped frames
        last_annotated_frame = annotated_frame.copy()
    else:
        # Use previous frame's annotated cache to bypass heavy inference
        annotated_frame = last_annotated_frame.copy()

    frame_count += 1

    # Calculate FPS
    fps = fps_counter.get_fps()

    # Create semi-transparent overlay for telemetry HUD
    hud_overlay = annotated_frame.copy()
    cv2.rectangle(hud_overlay, (10, 10), (330, 90), (0, 0, 0), -1)
    cv2.addWeighted(hud_overlay, 0.6, annotated_frame, 0.4, 0, annotated_frame)

    # Render telemetry text on HUD
    cv2.putText(
        annotated_frame,
        f"FPS: {fps}",
        (20, 35),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.55,
        (0, 255, 0),
        2,
        cv2.LINE_AA
    )
    cv2.putText(
        annotated_frame,
        f"Total Unique Objects: {counter.get_count()}",
        (20, 65),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.55,
        (255, 255, 0),
        2,
        cv2.LINE_AA
    )

    # Write frame to output video file
    out_writer.write(annotated_frame)

    # Show live window output (will skip if running in headless environment)
    try:
        cv2.imshow(WINDOW_NAME, annotated_frame)
    except cv2.error:
        pass

    # Quit on 'q' (waitKey(10) caps maximum FPS at 100 to ensure smooth, natural video display)
    if cv2.waitKey(10) & 0xFF == ord("q"):
        logger.info("Application manual exit triggered.")
        break

# Cleanup
video.release()
out_writer.release()
cv2.destroyAllWindows()
logger.info("Surveillance components shut down successfully.")