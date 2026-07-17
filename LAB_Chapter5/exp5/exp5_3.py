# Exercise 5.3
import matplotlib

matplotlib.use("agg")
import matplotlib.pyplot as plt
from PIL import Image
from pylab import *
import numpy as np
import cv2
import scipy.ndimage as ndim
from typing import Tuple,Union

def sobel_filter(
    np_img: np.ndarray,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    assert isinstance(np_img, np.ndarray)
    fm = ndim.sobel(np_img, axis=0)  # TODO
    fn = ndim.sobel(np_img, axis=1)  # TODO
    magnitude = np.hypot(fm, fn)   # TODO
    phase = np.arctan2(fm, fn)  # TODO
    return fm, fn, magnitude, phase


def edge_detector(
    np_img: np.ndarray, dm: np.ndarray, dn: np.ndarray
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    assert all(isinstance(arr, np.ndarray) for arr in (np_img, dm, dn))
    fm = ndim.correlate(np_img, dm)  # TODO
    fn = ndim.correlate(np_img, dn)  # TODO
    magnitude = np.hypot(fm, fn)  
    phase = np.arctan2(fm, fn)
    return fm, fn, magnitude, phase

# Standard Sobel (Horizontal & Vertical)
dm = np.array([[-1, -2, -1],
               [ 0,  0,  0],
               [ 1,  2,  1]])

dn = np.array([[-1,  0,  1],
               [-2,  0,  2],
               [-1,  0,  1]])

# Rotated (Diagonal) Sobel 
ddm = np.array([[ -2,  -1,  0],
                [-1,  0,  1],
                [0, 1,  2]])

ddn = np.array([[0, -1,  -2],
                [1,  0,  -1],
                [ 2,  1,  0]])

gray_img = np.array(Image.open("/home/pi/Lab/exp5/chessboard.pbm").convert("L"), "uint8").astype(np.float32)

fm1, fn1, magnitude1, phase1 = sobel_filter(gray_img)  # TODO
fm2, fn2, magnitude2, phase2 = edge_detector(gray_img, dm, dn)  # TODO
fm3, fn3, magnitude3, phase3 = edge_detector(gray_img, ddm, ddn)  # TODO

plt.subplot(5, 3, 1), plt.axis("off")
plt.imshow(gray_img, "gray"), plt.title("Sobel 1")
plt.subplot(5, 3, 2), plt.axis("off")
plt.imshow(gray_img, "gray"), plt.title("Sobel 2")
plt.subplot(5, 3, 3), plt.axis("off")
plt.imshow(gray_img, "gray"), plt.title("Sobel 3")

# TODO
plt.subplot(5, 3, 4), plt.axis("off")
plt.imshow(fm1, "gray")
plt.subplot(5, 3, 5), plt.axis("off")
plt.imshow(fm2, "gray"), plt.title("Fm horizontal edges")
plt.subplot(5, 3, 6), plt.axis("off")
plt.imshow(fm3, "gray")

plt.subplot(5, 3, 7), plt.axis("off")
plt.imshow(fn1, "gray")
plt.subplot(5, 3, 8), plt.axis("off")
plt.imshow(fn2, "gray"), plt.title("Fn vertical edges")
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
plt.savefig("sobel_filtered.png")
