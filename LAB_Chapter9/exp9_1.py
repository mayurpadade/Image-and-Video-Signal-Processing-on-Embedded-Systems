# Exercise 9.1
import cv2
from gpiozero import Button
from picamera2 import Picamera2
import select
import sys
import time

red_button = Button(6)


face_classifier = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
) 
#pencasc_hor = cv2.CascadeClassifier("pen_horizontal.xml") 

# None for live Picamera feed, or cv2.VideoCapture for recorded video
video_capture = None #cv2.VideoCapture("/home/pi/Lab/exp3/exp8/pens_video.avi") 

with Picamera2() as picam2:
    config = picam2.create_preview_configuration(
        main={"format": "XRGB8888", "size": (640, 480)}
    )
    if video_capture is None:
        picam2.configure(config)
        picam2.start()

    cv2.namedWindow("window", cv2.WINDOW_NORMAL)
    cv2.setWindowProperty("window", cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)
    time.sleep(1)

    while True:
        if video_capture is None:
            bgr_frame = picam2.capture_array()
        else:
            ret, bgr_frame = video_capture.read()
            if not ret:
                break

        gray = cv2.cvtColor(
            cv2.GaussianBlur(bgr_frame, (11, 11), 20), cv2.COLOR_BGR2GRAY
        )

        face = face_classifier .detectMultiScale(
            gray,
            scaleFactor=1.3,
            minNeighbors=25,
            minSize=(25, 80),
            flags=cv2.CASCADE_SCALE_IMAGE
        )
        
        # pens_hor = pencasc_hor.detectMultiScale(
        #     gray,
        #     scaleFactor=1.8,
        #     minNeighbors=30,
        #     minSize=(80, 35),
        #     flags=cv2.CASCADE_SCALE_IMAGE
        # )

        for x, y, w, h in face:
            cv2.rectangle(bgr_frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        cv2.imshow("window", bgr_frame)

        
        if cv2.waitKey(1) & 0xFF == ord("q") or red_button.is_pressed:
            break

        if select.select([sys.stdin], [], [], 0)[0]:
            if sys.stdin.readline().strip().lower() == "q":
                break

        time.sleep(1 / 10)
        
    if video_capture is None:
        picam2.stop()

cv2.destroyAllWindows()