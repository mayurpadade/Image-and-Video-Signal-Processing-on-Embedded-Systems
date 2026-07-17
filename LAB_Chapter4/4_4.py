# Exercise 4.4

import matplotlib

matplotlib.use("agg")
import matplotlib.pyplot as plt
import os
from PIL import Image
from scipy.stats import norm
import numpy as np
from typing import Tuple


def normal_cdf() -> Tuple[np.ndarray, np.ndarray]:
    x = np.linspace(-4, 4, 50)
    y = [norm.cdf(x[i]) for i in range(x.size)]
    return x, y


def convert_rgb_to_gray(file_name: str) -> np.ndarray:
    assert isinstance(file_name, str)
    return np.array(Image.open(file_name).convert("L"))


def histogram_equalize(img_gray: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
    assert isinstance(img_gray, np.ndarray) and img_gray.ndim == 2
    # TODO
    return img_equal.astype(img_gray.dtype), cdf


mandrill_1 = convert_rgb_to_gray("mandrill.png")
mandrill_2, cdf = histogram_equalize(mandrill_1)

x, y = normal_cdf()

plt.figure(figsize=(10, 8))

plt.subplot(231), plt.title("Before"), plt.axis("off")
# TODO

plt.subplot(232), plt.title("Normal cdf"), plt.xlabel("x"), plt.ylabel("Probability")
# TODO

plt.subplot(233), plt.title("After"), plt.axis("off")
# TODO

plt.subplot(234), plt.title("Histogram 1"), plt.xlim(0, 255)
# TODO

plt.subplot(235), plt.title("Transformation")
# TODO

plt.subplot(236), plt.title("Histogram 2"), plt.xlim(0, 255)
# TODO

plt.tight_layout()
plt.savefig(...)  # TODO
