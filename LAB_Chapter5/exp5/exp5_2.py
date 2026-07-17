# Exercise 5.1
import matplotlib

matplotlib.use("agg")
import matplotlib.pyplot as plt
from PIL import Image
from pylab import *
import numpy as np
import cv2
import scipy.ndimage as ndim
from typing import Tuple,Union

def edge_detector_1d(
    np_img: np.ndarray, dm: np.ndarray, dn: np.ndarray
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    assert all(isinstance(arr, np.ndarray) for arr in (np_img, dm, dn))
    
    # Calculate gradients
    fm = ndim.correlate1d(np_img, dm, axis=1)  #Vertical Edges
    fn = ndim.correlate1d(np_img, dn, axis=0)  #Horizontal Edges
    
    # Calculate magnitude and phase
    magnitude = np.hypot(fm, fn)  
    phase = np.arctan2(fm, fn)  
    
    return fm, fn, magnitude, phase


gray_img = np.array(
    Image.open("/home/pi/Lab/exp5/distored_chesboards.png").convert("L"),
).astype(np.float32)

# 1. Difference Operators (Backward Difference)
k_backward = np.array([-1, 1, 0])

# 2. Symmetrical Gradients (Central Difference)
k_central = np.array([-1, 0, 1])

# 3. Forward Gradients (Forward Difference)
k_forward = np.array([0, -1, 1])

# Run the edge detectors
fm1, fn1, magnitude1, phase1 = edge_detector_1d(gray_img, k_backward, k_backward)
fm2, fn2, magnitude2, phase2 = edge_detector_1d(gray_img, k_central, k_central)
fm3, fn3, magnitude3, phase3 = edge_detector_1d(gray_img, k_forward, k_forward)

# Plotting setup
#plt.figure(figsize=(12, 16))

plt.subplot(5, 3, 1), plt.axis("off")
plt.imshow(gray_img, "gray"), plt.title("Gradient 1")
plt.subplot(5, 3, 2), plt.axis("off")
plt.imshow(gray_img, "gray"), plt.title("Gradient 2")
plt.subplot(5, 3, 3), plt.axis("off")
plt.imshow(gray_img, "gray"), plt.title("Gradient 3")

# TODO
plt.subplot(5, 3, 4), plt.axis("off")
plt.imshow(fm1, "gray")
plt.subplot(5, 3, 5), plt.axis("off")
plt.imshow(fm2, "gray"), plt.title("Fm vertical edges")
plt.subplot(5, 3, 6), plt.axis("off")
plt.imshow(fm3, "gray")

plt.subplot(5, 3, 7), plt.axis("off")
plt.imshow(fn1, "gray")
plt.subplot(5, 3, 8), plt.axis("off")
plt.imshow(fn2, "gray"), plt.title("Fn horizontal edges")
plt.subplot(5, 3, 9), plt.axis("off")
plt.imshow(fn3, "gray")

plt.subplot(5, 3, 10), plt.axis("off")
plt.imshow(magnitude1, "gray")
plt.subplot(5, 3, 11), plt.axis("off")
plt.imshow(magnitude2, "gray"), plt.title("Absolute Value")
plt.subplot(5, 3, 12), plt.axis("off")
plt.imshow(magnitude3, "gray")

plt.subplot(5, 3, 13), plt.axis("off")
plt.imshow(phase1, "gray")
plt.subplot(5, 3, 14), plt.axis("off")
plt.imshow(phase2, "gray"), plt.title("Phase")
plt.subplot(5, 3, 15), plt.axis("off")
plt.imshow(phase3, "gray")

plt.tight_layout()
plt.savefig("distorted_filtered1.png")