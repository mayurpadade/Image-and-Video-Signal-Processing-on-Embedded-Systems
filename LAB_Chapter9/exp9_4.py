import cv2
import numpy as np
import time

def grab_cut(frame: np.ndarray, x: int, y: int, w: int, h: int) -> np.ndarray:
    start_time = time.time()
    
    # (1) Create a mask of zeros with the frame's spatial dimensions
    mask = np.zeros(frame.shape[:2], np.uint8) 

    # (2) Create arrays for background and foreground models
    bgd_model = np.zeros((1, 65), np.float64) 
    fgd_model = np.zeros((1, 65), np.float64) 
    
    # (3) Define the coordinates of the rectangle
    rect = (x, y, w, h)
    
    # (4) Apply GrabCut with 5 iterations
    cv2.grabCut(frame, mask, rect, bgd_model, fgd_model, 5, cv2.GC_INIT_WITH_RECT)
    
    # (5) Set transparent areas to '0' and object areas to '1' using a bitwise OR operation
    mask2 = np.where((mask == 2) | (mask == 0), 0, 1).astype('uint8')
    
    # Apply the mask to the frame
    frame = frame * mask2[:, :, np.newaxis]
    
    print(f"grab_cut runtime: {time.time() - start_time:.4f} seconds")
    return frame




def add_alpha_channel(img: np.ndarray) -> np.ndarray:
    start_time = time.time()
    
    # (1) Transform to a format with an alpha channel
    img_bgra = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA)
    
    # (2) Find black pixels [0, 0, 0] and set them to fully transparent [0, 0, 0, 0]
    # Since alpha channel defaults to 255 (full opacity), we must override the transparent ones

    black_pixels = np.all(img_bgra[:, :, :3] == [0, 0, 0], axis=2)
    img_bgra[black_pixels] = [0, 0, 0, 0]
    
    print(f"add_alpha_channel runtime: {time.time() - start_time:.4f} seconds")
    return img_bgra


def paste_image(ag_img: np.ndarray, b_img: np.ndarray, x: int, y: int, w: int, h: int) -> np.ndarray:
    start_time = time.time()
    
    # Extract the ROI from the object image based on bounding box
    ag_roi = ag_img[y:y+h, x:x+w]
    
    # (1) Normalize the alpha values to obtain opacity for the foreground
    alpha_ag = ag_roi[:, :, 3] / 255.0 
    
    # The background opacity is complementary to the pasted image opacity
    alpha_b = 1.0 - alpha_ag 
    
    # (2) Override the color channels in the region of interest
    for c in range(3): 
        b_img[y:y+h, x:x+w, c] = (alpha_ag * ag_roi[:, :, c] + alpha_b * b_img[y:y+h, x:x+w, c]) 
        
    print(f"paste_image runtime: {time.time() - start_time:.4f} seconds")
    return b_img


def background_replacement(input_video_path: str, background_video_path: str, weightsfile: str):
    total_start_time = time.time()
    
    # (1) Load video streams
    cap = cv2.VideoCapture(input_video_path) 
    background_cap = cv2.VideoCapture(background_video_path)
    # (2) Initialize the classifier
    object_classifier = cv2.CascadeClassifier(weightsfile) # [cite: 381]
    
    frame_counter = 0
    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    
    # Determine dimensions from the input video
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    
    # (3) Initialize the VideoWriter
    out = cv2.VideoWriter("out.mp4", fourcc, 10.0, (width, height)) 
    
    # (4) Define the limit for frames processed
    max_frames = min(int(cap.get(cv2.CAP_PROP_FRAME_COUNT)), int(background_cap.get(cv2.CAP_PROP_FRAME_COUNT))) 
    
    print(f"Max Frames: {max_frames}")

    while frame_counter < max_frames:
        print(f"Frame counter: {frame_counter}")
        ret, frame = cap.read()
        success, background_frame = background_cap.read()
        
        if not ret or not success:
            break
            
        # Convert to Grayscale for Haar Cascade
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Detect objects
        detected_objects = object_classifier.detectMultiScale(gray, scaleFactor=1.05, minNeighbors=2) 
        
        # (5) Perform background replacement
        for x, y, w, h in detected_objects:

            # Step 1: GrabCut to isolate object
            isolated_frame = grab_cut(frame, x, y, w, h)
            
            # Step 2: Add alpha channel for transparency
            transparent_frame = add_alpha_channel(isolated_frame)
            
            # Step 3: Paste into the background
            background_frame = paste_image(transparent_frame, background_frame, x, y, w, h)
            #cv2.imwrite("single_img.png") 
            
        out.write(background_frame)
        frame_counter += 1

    # (6) Release all initialized resources
    cap.release() 
    background_cap.release()
    out.release()
    
    print(f"Total loop runtime: {time.time() - total_start_time:.4f} seconds")


ip_video = "/home/pi/Lab/exp6/exp9/face__video.mp4"
bg_video = "/home/pi/Lab/exp6/exp9/b1g_video.mp4"
face_classifier = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
#background_replacement(ip_video, bg_video, face_classifier)

ip_frame = cv2.imread("/home/pi/Lab/exp6/exp9/face_img.png")
object_classifier = cv2.CascadeClassifier(face_classifier)
gray = cv2.cvtColor(ip_frame, cv2.COLOR_BGR2GRAY)
detected_objects = object_classifier.detectMultiScale(gray, scaleFactor=1.05, minNeighbors=2) 

if len(detected_objects) > 0:
    x, y, w, h = detected_objects[0]
    print(f"Top-left: ({x}, {y}), Size: {w}x{h}")
    frame = grab_cut(ip_frame,x,y,w,h)
    cv2.imwrite("window.png", frame)

else:
    print("No objects detected!")
