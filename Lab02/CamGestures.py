import numpy as np
import cv2
import time
import HandTrackingHelper as htm

pTime = 0
hCam, wCam = 640, 480

cap = cv2.VideoCapture(0)
cap.set(3, wCam)
cap.set(4, hCam)

detector = htm.handDetector(detectionCon=0.7)

# Load and RESIZE thumbs image (FIX)
thumbImg = cv2.imread("ThumpUp.png")
thumbImg = cv2.resize(thumbImg, (200, 200))

i, fps = 0, 0

while True:

    success, img2 = cap.read()
    if not success:
        break

    img = cv2.flip(img2, 1)
    backImage = img.copy()

    # -------- Detect Hands --------
    img = detector.findHands(img, backImage, draw=True)

    # -------- FPS --------
    if i == 5:
        cTime = time.time()
        fps = 5 / (cTime - pTime)
        pTime = cTime
        i = 1
    else:
        i += 1

    cv2.putText(backImage, f'FPS: {int(fps)}',
                (20, 30),
                cv2.FONT_HERSHEY_PLAIN,
                2,
                (255, 0, 0),
                3)

    # -------- Landmark Detection --------
    lmList = detector.findPosition(img, draw=False)

    if len(lmList) != 0:

        # Track index finger
        x1, y1 = lmList[8][1], lmList[8][2]
        cv2.circle(backImage, (x1, y1),
                   15, (255, 0, 255), cv2.FILLED)

        # -------- Finger Logic --------
        fingers = []

        # Thumb
        if lmList[4][1] > lmList[3][1]:
            fingers.append(1)
        else:
            fingers.append(0)

        tipIds = [8, 12, 16, 20]

        for tip in tipIds:
            if lmList[tip][2] < lmList[tip - 2][2]:
                fingers.append(1)
            else:
                fingers.append(0)

        # -------- THUMBS UP DETECTION --------
        if fingers == [1, 0, 0, 0, 0]:

            h, w, _ = thumbImg.shape
            backImage[50:50+h, 50:50+w] = thumbImg

            cv2.putText(backImage,
                        "THUMBS UP DETECTED",
                        (200, 70),
                        cv2.FONT_HERSHEY_PLAIN,
                        3,
                        (0, 255, 0),
                        3)

    cv2.imshow("Img", backImage)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()