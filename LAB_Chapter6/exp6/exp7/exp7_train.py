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
    
#imgs = interface()
#print("Finished")

import matplotlib as mpl
mpl.use("agg")
import matplotlib.pyplot as plt
import math



gray = cv2.imread("/home/pi/Lab/exp7/mandrill.png", 0)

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
    (next_oct_gray.shape[0], next_oct_gray.shape[1], scale_levels - 1), dtype=np.uint8
)

for i in range(scale_levels - 1):
    scale_space_dog_2[:, :, i] = cv2.absdiff(
        scale_space_gauss_2[:, :, i + 1], scale_space_gauss_2[:, :, i]
    )
    cv2.imwrite(
        "imgDoG_Oct2_" + str(i + 1) + ".png",
        scale_space_dog_2[:, :, i],
    )


def save_pyramid(data, title, filename):
    levels = data.shape[2]
    fig, axes = plt.subplots(1, levels, figsize=(15, 3))
    fig.suptitle(title)
    for i in range(levels):
        axes[i].imshow(data[:, :, i], cmap='gray')
        axes[i].axis('off')
    plt.tight_layout()
    plt.savefig(filename)
    plt.close()

save_pyramid(scale_space_gauss, "Octave 1 Gaussian Space", "oct1_gauss.png")
save_pyramid(scale_space_dog, "Octave 1 DoG Space", "oct1_dog.png")
save_pyramid(scale_space_gauss_2, "Octave 2 Gaussian Space", "oct2_gauss.png")
save_pyramid(scale_space_dog_2, "Octave 2 DoG Space", "oct2_dog.png")