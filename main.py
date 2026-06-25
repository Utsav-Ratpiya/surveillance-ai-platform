import cv2

from config.config import *

from core.tracker import ObjectTracker
from core.video_processor import VideoProcessor
from core.performance import FPSCounter

# Initialize components
tracker = ObjectTracker(MODEL_PATH)
video = VideoProcessor(VIDEO_SOURCE)
fps_counter = FPSCounter()

while True:

    # Read frame
    success, frame = video.read_frame()

    if not success:
        break

    # Perform object tracking
    results = tracker.track(frame)

    # Draw bounding boxes and IDs
    annotated_frame = results[0].plot()

    # Calculate FPS
    fps = fps_counter.get_fps()

    # Display FPS
    cv2.putText(
        annotated_frame,
        f"FPS: {fps}",
        (20, 35),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    # Show window
    cv2.imshow(
        WINDOW_NAME,
        annotated_frame
    )

    # Quit on 'q'
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

video.release()
cv2.destroyAllWindows()