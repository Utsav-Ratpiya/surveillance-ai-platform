# core/reid.py
import cv2
import numpy as np


class AppearanceReID:

    def __init__(self):
        # Stores known objects: {known_id: {"class": class_name, "hist": hist_data}}
        self.memory = {}

    def get_hist(self, frame, box):
        """
        Extracts the object crop from the frame and computes a normalized 2D HSV color histogram.
        """
        bx1, by1, bx2, by2 = map(int, box)
        h, w = frame.shape[:2]
        bx1, by1 = max(0, bx1), max(0, by1)
        bx2, by2 = min(w, bx2), min(h, by2)

        if bx2 <= bx1 or by2 <= by1:
            return None

        crop = frame[by1:by2, bx1:bx2]
        # Convert crop to HSV to make color matching illumination-robust
        hsv = cv2.cvtColor(crop, cv2.COLOR_BGR2HSV)
        
        # Calculate histogram on Hue (H) and Saturation (S) channels
        hist = cv2.calcHist([hsv], [0, 1], None, [50, 60], [0, 180, 0, 256])
        cv2.normalize(hist, hist, 0, 1, cv2.NORM_MINMAX)
        return hist

    def match_or_register(self, frame, box, class_name, tracker_id):
        """
        Matches the object against Re-ID memory. If found, returns the remembered ID.
        Otherwise, registers the object and returns the assigned ID.
        """
        hist = self.get_hist(frame, box)
        if hist is None:
            return tracker_id

        best_match_id = None
        best_score = -1.0

        # Search memory for matches of the same object class
        for known_id, data in self.memory.items():
            if data["class"] == class_name:
                # Compare HSV histograms using Correlation metric (ranges from -1 to 1)
                score = cv2.compareHist(hist, data["hist"], cv2.HISTCMP_CORREL)
                if score > best_score:
                    best_score = score
                    best_match_id = known_id

        # If similarity score is high (threshold 0.70), we merge tracks
        if best_score > 0.70:
            # Update the stored color profile with a moving average to adapt to lighting changes
            self.memory[best_match_id]["hist"] = 0.9 * self.memory[best_match_id]["hist"] + 0.1 * hist
            return best_match_id
        else:
            # Register this target in Re-ID memory
            assigned_id = tracker_id
            
            # Avoid ID collisions in memory
            while assigned_id in self.memory:
                assigned_id += 100

            self.memory[assigned_id] = {
                "class": class_name,
                "hist": hist
            }
            return assigned_id
