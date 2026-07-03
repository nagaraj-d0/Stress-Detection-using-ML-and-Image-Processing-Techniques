import cv2
from fer import FER

class DetectFace:
    def __init__(self, device='cpu', gpu_id=0):
        self.detector = FER()

    def calculate_stress(self, emotions, frame):
        """
        Returns: Low, Medium, High stress level
        """
        if not emotions:
            return "Unknown"

        emo_dict = emotions[0]["emotions"]
        top_emotion = max(emo_dict, key=emo_dict.get)

        # Simple stress mapping
        stress_map = {
            "happy": "Low",
            "neutral": "Medium",
            "sad": "High",
            "angry": "High",
            "disgust": "High",
            "fear": "High",
            "surprise": "Medium"
        }

        return stress_map.get(top_emotion, "Medium")

    def predict_emotion(self, frame):
        """
        Returns: (processed_frame, top_emotion, stress_level)
        """
        try:
            emotions = self.detector.detect_emotions(frame)

            if emotions:
                top_emotion = max(emotions[0]["emotions"], key=emotions[0]["emotions"].get)
                stress_level = self.calculate_stress(emotions, frame)

                (x, y, w, h) = emotions[0]["box"]
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                cv2.putText(frame, f"{top_emotion} ({stress_level} Stress)",
                            (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX,
                            0.8, (0, 255, 0), 2)

                return frame, top_emotion, stress_level

            return frame, "neutral", "Medium"

        except Exception as e:
            print("Error:", e)
            return frame, "error", "Unknown"
