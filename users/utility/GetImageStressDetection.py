from django.conf import settings
from StressDetection.PyEmotion.main import DetectFace
import cv2 as cv
import os
import threading

class ImageExpressionDetect:

    def getExpression(self, imagepath):
        filepath = os.path.join(settings.MEDIA_ROOT, imagepath)

        er = DetectFace(device='cpu', gpu_id=0)
        frame = cv.imread(filepath)

        result = er.predict_emotion(frame)
        processed_frame = result[0]
        emotion = result[-1]

        print("Emotion:", emotion)
        return emotion

    # ----------------------------
    # LIVE CAMERA STREAMING FIXED
    # ----------------------------
    def generate_frames(self):
        er = DetectFace(device='cpu', gpu_id=0)
        cap = cv.VideoCapture(0)

        while True:
            ret, frame = cap.read()
            if not ret:
                break

            # Predict emotion
            result = er.predict_emotion(frame)
            processed_frame = result[0]
            emotion = result[-1]

            # Encode frame as JPEG
            ret2, buffer = cv.imencode('.jpg', processed_frame)
            frame_bytes = buffer.tobytes()

            # Stream as MJPEG
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

        cap.release()

    # Wrapper for Django view to call
    def getLiveDetect(self):
        return self.generate_frames()
