import cv2


class ZoneMonitor:

    def __init__(self):

        self.zone = (
            100,
            100,
            400,
            400
        )

    def draw_zone(
            self,
            frame):

        x1, y1, x2, y2 = self.zone

        cv2.rectangle(
            frame,
            (x1, y1),
            (x2, y2),
            (0, 0, 255),
            2
        )

        return frame