# exp 7.1
import time
import cv2
from picamera2 import Picamera2
import numpy as np
import select
import sys
from gpiozero import Button
from picamera2 import Picamera2
import numpy as np
from typing import List, Tuple, Optional
import cv2
import psutil
import threading



def take_img(res: Tuple[int, int]) -> np.ndarray:
    picam2 = Picamera2()
    picam2.configure(
        picam2.create_preview_configuration(
            main={"format": "XRGB8888", "size": res},
        )
    )
    picam2.start()
    time.sleep(2)
    bgr_frame = picam2.capture_array()
    picam2.stop()
    return bgr_frame


res = (640, 480)
img = take_img(res)
cv2.imwrite(f"test_image_{res[0]}_{res[1]}.png", img)

#################################################################################################################

#Excercise 7.2
INFO = {
    "start": "Starting panorama program.",
    "init": "Initializing camera and buttons...",
    "init_ok": "Initialization succeeded.",
    "init_fail": "A critical error occurred. Restarting session...",
    "settings_ok": "Settings confirmed. Starting capture session.",
    "cam_error": "A camera error occurred. Restarting session...",
    "exit_ok": "Camera closed successfully.",
    "take_img": "Press the GREEN button to take a picture. Press RED or 'q' to exit.",
    "res_fail": "Invalid resolution format. Please use 'width,height' (e.g., 1920,1080).",
    "frame_count_fail": "Invalid number. Defaulting to 4 frames.",
}

USER_INPUT = {
    "res": "Enter resolution as 'width,height': ",
    "frame_count": "How many frames to capture (max 6)? ",
}


def get_user_settings() -> Tuple[Tuple[int, int], int]:
    while True:
        try:
            res_input = input(USER_INPUT["res"]) #
            width, height = res_input.split(",")
            resolution = (int(width), int(height))
            break
        except ValueError:
            print(INFO["res_fail"])  #

    try:
        frame_number = int(input(USER_INPUT["frame_count"]))  # 
        if not 0 < frame_number <= 6:
            raise ValueError
    except (ValueError, TypeError):
        print(INFO["frame_count_fail"])  # 
        frame_number = 4

    print(INFO["settings_ok"])  # 
    return resolution, frame_number


def capture_sequence(
    resolution: Tuple[int, int], frame_count: int
) -> Optional[List[np.ndarray]]:
    print(INFO["init"])  # 
    frames = []
    with Picamera2() as picam2:
        try:
            config = picam2.create_preview_configuration(
                main={"format": "XRGB8888", "size": resolution}
            )
            picam2.configure(config)

            green_button = Button(5)
            red_button = Button(6)

            picam2.start()
            print(INFO["init_ok"])  #

            cv2.namedWindow("panorama", cv2.WINDOW_NORMAL)
            cv2.setWindowProperty(
                "panorama", cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN
            )
            time.sleep(1)
        except Exception as e:
            print(f"\nERROR: {e}")
            print(INFO["init_fail"])  # 
            return None

        is_pressed = False  # 
        frames_remaining = frame_count
        try:
            print(INFO["take_img"])  # 
            while frames_remaining > 0:
                bgr_frame = picam2.capture_array()
                cv2.imshow("panorama", bgr_frame)

                #  Exit loop if 'q' key is pressed or red hardware button is hit
                if cv2.waitKey(1) & 0xFF == ord("q") or red_button.is_pressed:  
                    print("Capture cancelled by user.")
                    return []

                if select.select([sys.stdin], [], [], 0)[0]:
                    if sys.stdin.readline().strip().lower() == "q":
                        print("Capture cancelled by user.")
                        return []

                # Check if green button is freshly pressed 
                if green_button.is_pressed and not is_pressed:  
                    frames.append(bgr_frame[..., :3]) # Discards the Alpha channel
                    frames_remaining -= 1
                    print(f"Picture taken! {frames_remaining} remaining.")
                    is_pressed = True  #  Prevent multiple captures on single hold
                elif not green_button.is_pressed:  # Detect button release
                    is_pressed = False  #Reset flag state

            return frames

        except Exception as e:
            print(f"\nERROR: {e}")
            print(INFO["cam_error"])  #Log runtime hardware/camera error
            return None
        finally:
            cv2.destroyAllWindows()
            print(INFO["exit_ok"])  # Log successful cleanup


def interface() -> List[np.ndarray]:
    print(INFO["start"])  #  Print start message
    resolution, frame_number = get_user_settings()

    while True:
        # Call capture sequence within the retry loop
        captured_frames = capture_sequence(resolution, frame_number)

        if captured_frames is None:
            time.sleep(2)
            continue

        if captured_frames:
            print(f"\nSuccessfully captured {len(captured_frames)} frames. Exiting.")
        else:
            print("\nCapture session cancelled by user. Exiting.")

        return captured_frames
    


####################################################################################################################################
#Excercise 7.3


gray = cv2.imread("mandrill.png", 0)

scale_levels = 5
sigma = 1.6
k = math.sqrt(2)

scale_space_gauss = np.zeros(
    (gray.shape[0], gray.shape[1], scale_levels), dtype=np.uint8
)

# --- OCTAVE 1: Gaussian Space ---
for i in range(scale_levels):
    k_sigma = sigma * k**i
    scale_space_gauss[:, :, i] = cv2.GaussianBlur(
        gray, ksize=(0, 0), sigmaX=k_sigma, sigmaY=k_sigma
    )
    cv2.imwrite(
        "imgGauss_Oct1_" + str(i) + ".png",
        scale_space_gauss[:, :, i],
    )

# --- OCTAVE 1: Difference of Gaussians (DoG) Space ---
scale_space_dog = np.zeros(
    (gray.shape[0], gray.shape[1], scale_levels - 1), dtype=np.uint8
)

for i in range(scale_levels - 1):

    scale_space_dog[:, :, i] = cv2.absdiff(
        scale_space_gauss[:, :, i + 1], scale_space_gauss[:, :, i]
    )
    cv2.imwrite(
        "imgDoG_Oct1_" + str(i + 1) + ".png",
        scale_space_dog[:, :, i],
    )

# --- OCTAVE 2 ---
# Downsample the image for the next octave
next_oct_gray = cv2.pyrDown(gray)

scale_space_gauss_2 = np.zeros(
    (next_oct_gray.shape[0], next_oct_gray.shape[1], scale_levels), dtype=np.uint8
)

# --- OCTAVE 2: Gaussian Space ---
for i in range(scale_levels):
    k_sigma = sigma * k**i
    scale_space_gauss_2[:, :, i] = cv2.GaussianBlur(
        next_oct_gray, ksize=(0, 0), sigmaX=k_sigma, sigmaY=k_sigma
    )
    cv2.imwrite(
        "imgGauss_Oct2_" + str(i) + ".png",
        scale_space_gauss_2[:, :, i],
    )

# --- OCTAVE 2: Difference of Gauss
scale_space_dog_2 = np.zeros(
    (gray.shape[0], gray.shape[1], scale_levels - 1), dtype=np.uint8
)

for i in range(scale_levels - 1):
    scale_space_dog_2[:, :, i] = cv2.absdiff(
        scale_space_gauss_2[:, :, i + 1], scale_space_gauss[:, :, i]
    )
    cv2.imwrite(
        "imgDoG_Oct2_" + str(i + 1) + ".png",
        scale_space_dog_2[:, :, i],
    )


############################################################################################################################
#Excercise 7.4

FEATURES = 400
MASK = None

img = cv2.imread("mandrill.png", cv2.IMREAD_GRAYSCALE)
sift = cv2.SIFT_create(FEATURES)


kp, des = sift.detectAndCompute(img, MASK)

if des is not None:
    print(f"Number of features detected: {len(des)}")
else:
    print("No features detected.")

feat_img = cv2.drawKeypoints(img, kp, None, (0, 0, 255), 4)
cv2.imwrite("mandrillKP.png", feat_img)

###############################################################################################################################

#Excercise 7.5

def draw_matches(
    img1: np.ndarray,
    kp1: Tuple[cv2.KeyPoint, ...],
    img2: np.ndarray,
    kp2: Tuple[cv2.KeyPoint, ...],
    matches: List[cv2.DMatch],
) -> np.ndarray:
    assert (
        all(isinstance(arr, np.ndarray) for arr in (img1, img2))
        and all(
            isinstance(t, Tuple)
            and all(isinstance(element, cv2.KeyPoint) for element in t)
            for t in (kp1, kp2)
        )
        and isinstance(matches, List)
        and all(isinstance(element, cv2.DMatch) for element in matches)
    )
    h1, w1 = img1.shape[:2]
    h2, w2 = img2.shape[:2]
    matches_img = np.zeros((max([h1, h2]), w1 + w2, 3), dtype="uint8")
    matches_img[:h1, :w1] = np.dstack([img1, img1, img1])
    matches_img[:h2, w1:] = np.dstack([img2, img2, img2])
    for i in matches:
        img1_idx = i.queryIdx
        img2_idx = i.trainIdx
        (m1, n1) = kp1[img1_idx].pt
        (m2, n2) = kp2[img2_idx].pt
        cv2.circle(matches_img, (int(m1), int(n1)), 5, (0, 255, 0), 1)
        cv2.circle(matches_img, (int(m2) + w1, int(n2)), 5, (0, 255, 0), 1)
        cv2.line(
            matches_img, (int(m1), int(n1)), (int(m2) + w1, int(n2)), (0, 255, 0), 1
        )
    return matches_img


kp1, des1 = sift.detectAndCompute(img1, mask)  # TODO
kp2, des2 = sift.detectAndCompute(img2, mask)  # TODO

bf = cv2.BFMatcher(cv2.NORM_L2)
matches = bf.knnMatch(des1, des2, k=2)  # TODO

good_matches = []
for match1, match2 in matches:
    if match1.distance < 0.75 * match2.distance:
        good_matches.append(match1)
print(f"Good matches with Brute-Force found: {len(good_matches)}")

feat_img_a = cv2.drawKeypoints(img1, kp1, None, (0, 0, 255), 4)  # TODO
feat_img_b = cv2.drawKeypoints(img2, kp2, None, (0, 0, 255), 4)  # TODO
cv2.imwrite("featImgA.png", feat_img_a)
cv2.imwrite("featImgB.png", feat_img_b)

result_matches = draw_matches(img1, kp1, img2, kp2, good_matches)
cv2.imwrite("matches.png", result_matches)


#####################################################################################################################################################

# --- Exercise 7.6 ---
def stitch_2_images(img_a: np.ndarray, img_b: np.ndarray, h: np.ndarray) -> np.ndarray:
    assert all(isinstance(arr, np.ndarray) for arr in (img_a, img_b, h))
    
    # Retrieve heights and widths of both images
    h_a, w_a = img_a.shape[:2]
    h_b, w_b = img_b.shape[:2]

    pts_a = np.float32([[0, 0], [0, h_a], [w_a, h_a], [w_a, 0]]).reshape(-1, 1, 2)
    pts_b = np.float32([[0, 0], [0, h_b], [w_b, h_b], [w_b, 0]]).reshape(-1, 1, 2)
    
    # Project corners of image B into image A's coordinate space using the homography matrix
    pts_b_pt = cv2.perspectiveTransform(pts_b, h)
    pts = np.concatenate((pts_a, pts_b_pt), axis=0)

    [m_min, n_min] = np.int32(pts.min(axis=0).ravel() - 0.5)
    [m_max, n_max] = np.int32(pts.max(axis=0).ravel() + 0.5)

    # Translation matrix to shift the canvas so negative coordinates are not clipped
    ht = np.array([[1, 0, -m_min], [0, 1, -n_min], [0, 0, 1]])
    
    # Warp image B into the new canvas space
    result = cv2.warpPerspective(img_b, ht.dot(h), (m_max - m_min, n_max - n_min))
    
    # Overlay image A onto the warped frame
    result[-n_min : h_a - n_min, -m_min : w_a - m_min] = img_a
    return result


def create_panorama(
    img1: np.ndarray,
    img2: np.ndarray,
    features: int = 400,
    mask: Optional[np.ndarray] = None,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    assert (
        all(isinstance(arr, np.ndarray) for arr in (img1, img2))
        and isinstance(features, int)
        and (mask is None or isinstance(mask, np.ndarray))
    )
    sift = cv2.SIFT_create(features)
    kp1, des1 = sift.detectAndCompute(img1, mask)
    kp2, des2 = sift.detectAndCompute(img2, mask)

    bf = cv2.BFMatcher(cv2.NORM_L2)
    matches = bf.knnMatch(des1, des2, k=2)

    # Filter matches using Lowe's Ratio Test (NNDR)
    good_matches = []
    for match1, match2 in matches:
        if match1.distance < 0.75 * match2.distance:
            good_matches.append(match1)
            
    # Highlight keypoints on original images
    feat_img1 = cv2.drawKeypoints(img1, kp1, None, (0, 0, 255), 4)
    feat_img2 = cv2.drawKeypoints(img2, kp2, None, (0, 0, 255), 4)

    # Extract matched coordinate locations from both sets of keypoints
    dst_pts = np.float32([kp1[m.queryIdx].pt for m in good_matches]).reshape(-1, 1, 2)
    src_pts = np.float32([kp2[m.trainIdx].pt for m in good_matches]).reshape(-1, 1, 2)
    
    # Compute the Homography matrix using RANSAC to exclude remaining outlier points
    h, mask_outliers = cv2.findHomography(src_pts, dst_pts, cv2.RANSAC, 5.0)

    # Wrap the stitching process
    result12 = stitch_2_images(img1, img2, h)
    
    
    result_matches = draw_matches(img1, kp1, img2, kp2, good_matches)
    
    return feat_img1, feat_img2, result_matches, result12


# --- Main Driver Script Execution ---
# Assumed loading steps for target images:
img1 = cv2.imread("mandrill_left.png")
img2 = cv2.imread("mandrill_right.png")

if img1 is not None and img2 is not None:
    feat_img1, feat_img2, result_matches, result12 = create_panorama(img1, img2)
    cv2.imwrite("featImgA.png", feat_img1)
    cv2.imwrite("featImgB.png", feat_img2)
    cv2.imwrite("matches.png", result_matches)
    cv2.imwrite("ImgAB.png", result12)
else:
    print("Error: Could not read source target images. Verify local file paths.")

# ex 7.7
###############################################################################################

# Assuming interface() and create_panorama() are defined from previous exercises
# ... 

DEBUG = True

def show_free_memory(stop: threading.Event):
    """Prints the available system RAM every 0.5 seconds until stopped."""
    while not stop.is_set():
        mem = psutil.virtual_memory()
        print(f"DEBUG - Free memory: {mem.available / (1024**3):.2f} GB")
        time.sleep(0.5)

# --- Main Execution ---
if DEBUG:
    try:
        stop_event = threading.Event()
        thread_id = threading.Thread(target=show_free_memory, args=(stop_event,))
        print("DEBUG MODE ON: Memory tracking initialized.")
    except Exception as e:
        print(f"Thread creation failed! Error: {e}")
        sys.exit(0)

# Capture images via the interface
imgs = interface()
assert len(imgs) > 1, "Not enough images to create a panorama."

# Start the memory trSacking thread right before processing begins
if DEBUG:
    thread_id.start()

# Panorama Stitching Loop
print("\nStarting panorama creation...")
_, _, _, result = create_panorama(imgs[0], imgs[1])

for i, next_img in enumerate(imgs[2:], start=3):
    print(f"Stitching image {i} of {len(imgs)}...")
    _, _, _, result = create_panorama(result, next_img)

print("Panorama complete. Saving to disk...")
cv2.imwrite("panorama.png", result)

# Stop the debugging thread gracefully
if DEBUG:
    stop_event.set()
    thread_id.join()
    print("DEBUG MODE OFF: Memory tracking stopped.")