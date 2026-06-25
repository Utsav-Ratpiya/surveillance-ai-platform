from datetime import datetime


class TrackingLogger:

    def get_timestamp(self):

        return datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )