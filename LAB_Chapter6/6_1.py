# Exercise 6.1
import numpy as np
import matplotlib as mpl

mpl.use("agg")
import matplotlib.pyplot as plt
import cv2
from scipy.ndimage import gaussian_filter
from mpl_toolkits.mplot3d import Axes3D
from matplotlib import cm
from typing import Union, Tuple


def create_test_img() -> np.ndarray:
    img = np.zeros((...), dtype=...)  # TODO
    img[:] = ...  # TODO
    img[...] = 0  # TODO
    return img


def add_noise(img: np.ndarray, dev: Union[int, float]) -> np.ndarray:
    assert isinstance(img, np.ndarray) and isinstance(dev, int | float)
    n_img = img + ...  # TODO
    return n_img


def compute_derivatives(
    img: np.ndarray, sigma: Union[int, float] = 3
) -> Tuple[np.ndarray, np.ndarray]:
    assert isinstance(img, np.ndarray) and isinstance(sigma, int | float)
    # TODO
    return fm, fn


def window_img(
    img_window: Tuple[int, int, int, int],
    img: np.ndarray,
    fm: np.ndarray,
    fn: np.ndarray,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    assert (
        isinstance(img_window, tuple)
        and all(isinstance(t, int) for t in img_window)
        and all(isinstance(arr, np.ndarray) for arr in (img, fm, fn))
    )
    frame_size = ...  # TODO
    red = ...  # TODO
    m0, n0, m1, n1 = img_window[0], ...  # TODO

    img_with_frame = cv2.cvtColor(img, cv2.COLOR_GRAY2RGB)
    img_with_frame[m0:m1, n1 - frame_size : n1] = red
    img_with_frame[...] = red  # TODO
    img_with_frame[...] = red  # TODO

    w_fm = fm[m0:m1, n0:n1]
    w_fn = fn[...]  # TODO

    return w_fm, w_fn, img_with_frame


img = create_test_img()
n_img = add_noise(img, 3)
fm, fn = compute_derivatives(img, 30)
fm_n, fn_n = compute_derivatives(n_img, 30)

flat, edge, corner = (600, 200, 700, 300), (350, 100, 450, 200), (350, 350, 450, 450)
w_fm1, w_fn1, img1 = window_img(flat, img, fm, fn)
w_fm2, w_fn2, img2 = window_img(edge, img, fm, fn)
w_fm3, w_fn3, img3 = window_img(corner, img, fm, fn)
w_fm4, w_fn4, img4 = window_img(flat, np.uint8(n_img), fm_n, fn_n)
w_fm5, w_fn5, img5 = window_img(edge, np.uint8(n_img), fm_n, fn_n)
w_fm6, w_fn6, img6 = window_img(corner, np.uint8(n_img), fm_n, fn_n)

plt.figure()
plt.subplot(4, 3, 1), plt.title("noiseless"), plt.axis("off")
plt.gray(), plt.imshow(img)
plt.subplot(4, 3, 4), plt.title("flat"), plt.axis("off")
# TODO

plt.tight_layout()
plt.savefig("noiseless_harris.png")

plt.figure()
plt.subplot(4, 3, 1), plt.title("noisy"), plt.axis("off")
plt.gray(), plt.imshow(n_img)
# TODO

plt.tight_layout()
plt.savefig("noisy_harris.png")
