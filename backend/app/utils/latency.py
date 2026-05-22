import time


class LatencyTracker:

    def __init__(self):

        self.start_time = None

    def start(self):

        self.start_time = time.time()

    def stop(self):

        if not self.start_time:
            return 0

        return round(
            (time.time() - self.start_time) * 1000,
            2
        )