import cv2


class VideoProcessor:

    def __init__(self, source):

        self.cap = cv2.VideoCapture(source)

    def read_frame(self):

        success, frame = self.cap.read()

        return success, frame

    def release(self):

        self.cap.release()