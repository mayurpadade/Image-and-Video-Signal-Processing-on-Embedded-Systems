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
    fm = ndim.sobel(np_img, axis=1)  # TODO
    fn = ndim.sobel(np_img, axis=0)  # TODO
    magnitude = np.hypot(fm, fn)   # TODO
    phase = np.arctan2(fn, fm)  # TODO
    return fm, fn, magnitude, phase


def gauss_filter(
    np_img: np.ndarray, sigma: Union[int, float]
) -> Tuple[np.ndarray, np.ndarray]:
    assert isinstance(np_img, np.ndarray) and isinstance(sigma, int | float)
    fm = ndim.gaussian_filter(np_img, (sigma, sigma), (0, 1))
    fn = ndim.gaussian_filter(np_img, (sigma, sigma), (1, 0))
    return fm, fn


def laplace_filter(np_img: np.ndarray) -> np.ndarray:
    assert isinstance(np_img, np.ndarray)
    fmn = ndim.laplace(np_img)  # TODO
    return fmn


def laplace_gauss_filter(np_img: np.ndarray, sigma: Union[int, float]) -> np.ndarray:
    assert isinstance(np_img, np.ndarray) and isinstance(sigma, int | float)
    fmn = ndim.gaussian_laplace(np_img, sigma=sigma)  # TODO
    return fmn


gray_img = np.array(Image.open("/home/pi/Lab/exp5/distored_chesboards.png").convert("L"), "uint8")
sigma = 2

fm1, fn1, _, _ = sobel_filter(gray_img)
fm2, fn2 = gauss_filter(gray_img, sigma)
fmn1 = laplace_filter(gray_img)
fmn2 = laplace_gauss_filter(gray_img, sigma)

plt.figure(figsize=(10, 12))

plt.subplot(3, 2, 1), plt.axis("off")
plt.imshow(fm1, "gray"), plt.title("Sobel m")
plt.subplot(3, 2, 2), plt.axis("off")
plt.imshow(fn1, "gray"), plt.title("Sobel n")
plt.subplot(3, 2, 3), plt.axis("off")
plt.imshow(fm2, "gray"), plt.title("Gauss m")
plt.subplot(3, 2, 4), plt.axis("off")
plt.imshow(fn2, "gray"), plt.title("Gauss n")
plt.subplot(3, 2, 5), plt.axis("off")
plt.imshow(fmn1, "gray"), plt.title("Laplace mn")
plt.subplot(3, 2, 6), plt.axis("off")
plt.imshow(fmn2, "gray"), plt.title("Laplace Gauss mn")

plt.tight_layout()
plt.savefig("laplace_filtered.png")