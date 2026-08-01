from ultralytics import YOLO


class ObjectTracker:

    def __init__(self, model_path):

        self.model = YOLO(model_path)

    def track(self, frame, conf=0.5):

        results = self.model.track(
            frame,
            persist=True,
            tracker="bytetrack.yaml",
            verbose=False,
            conf=conf
        )

        return results