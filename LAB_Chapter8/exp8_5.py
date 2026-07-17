# Exercise 8.5
import cv2
from gpiozero import Button
from picamera2 import Picamera2
import select
import sys
import time
import numpy as np

red_button = Button(6)
pencasc_vert = cv2.CascadeClassifier("pen_vertical_classifier.xml")

def hough_transform(x: int, y: int, w: int, h: int, image: np.ndarray): 
    # (1) Apply Canny edge detection and Hough transform.
    height, width = image.shape[:2]
    
    # (2) Crop the image. Try to enlarge by 200/100 (100/50 per side).
    # If out of bounds, fall back to 40/20 (20/10 per side).
    pad_x, pad_y = 100, 40
    if (x - pad_x < 0) or (y - pad_y < 0) or (x + w + pad_x > width) or (y + h + pad_y > height):
        pad_x, pad_y = 20, 10
        
    x_start = max(0, x - pad_x)
    y_start = max(0, y - pad_y)
    x_end = min(width, x + w + pad_x)
    y_end = min(height, y + h + pad_y)
    
    cropped_image = image[y_start:y_end, x_start:x_end]

    gray = cv2.cvtColor(cropped_image, cv2.COLOR_BGR2GRAY)
    
    # (3) Canny edge detection
    edge_image = cv2.Canny(gray, 50, 120, apertureSize=3) 
    
    # (4) Hough transform (using threshold=50 as a starting point)
    lines = cv2.HoughLines(edge_image, 1, np.pi / 180, 50) 

    if lines is not None:
        print("Line found!")
        # Take the most prominent line
        for rho, theta in lines[0]:
            a = np.cos(theta)
            b = np.sin(theta)
            x0 = a * rho
            y0 = b * rho
            
            # Re-add x_start and y_start to draw coordinates correctly on the original un-cropped image
            x1 = int(x0 + 1000 * (-b)) + x_start
            y1 = int(y0 + 1000 * (a)) + y_start
            x2 = int(x0 - 1000 * (-b)) + x_start
            y2 = int(y0 - 1000 * (a)) + y_start
            
            # (5) Draw the line on the original image (red, thickness 2)
            cv2.line(image, (x1, y1), (x2, y2), (0, 0, 255), 2) 
            
            # (6) Ensure angles are between 0 and 180 degrees
            angle_deg = theta * 180 / np.pi
            if angle_deg >= 180: 
                angle = angle_deg - 180
            else:
                angle = angle_deg
                
            # (7) Display the angle
            print()
            cv2.putText(
                image, str(round(angle, 2)), (x_start, y_start), cv2.FONT_HERSHEY_PLAIN, 2, (0, 0, 255), 2
            ) 


with Picamera2() as picam2:
    config = picam2.create_preview_configuration(
        main={"format": "XRGB8888", "size": (640, 480)}
    )
    picam2.configure(config)
    picam2.start()

    cv2.namedWindow("window", cv2.WINDOW_NORMAL)
    cv2.setWindowProperty("window", cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)
    time.sleep(1)

    while True:
        bgr_frame = picam2.capture_array()
        gray = cv2.cvtColor(
            cv2.GaussianBlur(bgr_frame, (11, 11), 20), cv2.COLOR_BGR2GRAY
        )

        pens_vert = pencasc_vert.detectMultiScale(
            gray,
            scaleFactor=2,
            minNeighbors=25,
            minSize=(25, 80),
            flags=cv2.CASCADE_SCALE_IMAGE,
        )

        for x, y, w, h in pens_vert:
            cv2.rectangle(bgr_frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            hough_transform(x, y, w, h, bgr_frame)

        cv2.imshow("window", bgr_frame)

        if cv2.waitKey(1) & 0xFF == ord("q") or red_button.is_pressed:
            break

        if select.select([sys.stdin], [], [], 0)[0]:
            if sys.stdin.readline().strip().lower() == "q":
                break

        time.sleep(1 / 10)
        
    picam2.stop()

cv2.destroyAllWindows()