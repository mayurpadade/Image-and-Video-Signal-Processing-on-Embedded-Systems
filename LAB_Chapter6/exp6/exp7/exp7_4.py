import cv2


FEATURES = 400
MASK = None

img = cv2.imread("/home/pi/Lab/exp7/mandrill.png", cv2.IMREAD_GRAYSCALE)
sift = cv2.SIFT_create(FEATURES)


kp, des = sift.detectAndCompute(img, MASK)

if des is not None:
    print(f"Number of features detected: {len(des)}")
else:
    print("No features detected.")

feat_img = cv2.drawKeypoints(img, kp, None, (0, 0, 255), 4)
cv2.imwrite("mandrillKP.png", feat_img)