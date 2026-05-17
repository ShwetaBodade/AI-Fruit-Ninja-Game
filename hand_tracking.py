import cv2
import mediapipe as mp

class HandTracker:

    def __init__(self):

        self.mpHands = mp.solutions.hands

        self.hands = self.mpHands.Hands(
            static_image_mode=False,
            max_num_hands=1,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7
        )

        self.mpDraw = mp.solutions.drawing_utils

    def detect_hands(self, img):

        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

        results = self.hands.process(imgRGB)
        finger_pos = None

        if results.multi_hand_landmarks:

            for handLms in results.multi_hand_landmarks:

                self.mpDraw.draw_landmarks(
                    img,
                    handLms,
                    self.mpHands.HAND_CONNECTIONS
                )

                h, w, c = img.shape

                for id, lm in enumerate(handLms.landmark):

                    cx = int(lm.x * w)
                    cy = int(lm.y * h)

                    if id == 8:

                        finger_pos = (cx, cy)

                        cv2.circle(
                            img,
                            (cx, cy),
                            15,
                            (255, 0, 255),
                            cv2.FILLED
                        )

        return img, finger_pos