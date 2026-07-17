# Exercise 6.1
import cv2
from matplotlib import gridspec
import numpy as np
import matplotlib as mpl
mpl.use("agg")
import matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter
from typing import Union, Tuple

def create_test_img() -> np.ndarray:
    img = np.zeros((800, 800), dtype="uint8")
    img[:] = 255
    img[:400, :400] = 0
    return img

def add_noise(img: np.ndarray, mean: Union[int, float], dev: Union[int, float]) -> np.ndarray:
    assert isinstance(img, np.ndarray) and isinstance(dev, (int, float))
    n_img = img + np.random.normal(mean, dev, img.shape)
    return n_img

def compute_derivatives(
    img: np.ndarray, sigma: Union[int, float] = 3
) -> Tuple[np.ndarray, np.ndarray]:
    assert isinstance(img, np.ndarray) and isinstance(sigma, (int, float))
    fm = gaussian_filter(img, (sigma, sigma), order=(0, 1))
    fn = gaussian_filter(img, (sigma, sigma), order=(1, 0))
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
    frame_size = 20
    red = [255, 0, 0]
    m0, n0, m1, n1 = img_window[0], img_window[1], img_window[2], img_window[3]

    img_with_frame = cv2.cvtColor(np.uint8(img), cv2.COLOR_GRAY2RGB)
    
    img_with_frame[m0:m1, n1 - frame_size : n1] = red        # Right edge
    img_with_frame[m1 - frame_size : m1, n0 : n1] = red      # Bottom edge
    img_with_frame[m0:m0 + frame_size, n0:n1] = red          # Top edge
    img_with_frame[m0:m1, n0:n0 + frame_size] = red          # Left edge

    w_fm = fm[m0:m1, n0:n1]
    w_fn = fn[m0:m1, n0:n1]

    return w_fm, w_fn, img_with_frame

img = create_test_img()
n_img = add_noise(img, 0, 3)

fm, fn = compute_derivatives(img, 3)
fm_n, fn_n = compute_derivatives(n_img, 3)

flat, edge, corner = (600, 200, 700, 300), (350, 100, 450, 200), (350, 350, 450, 450)

# Noiseless windows
w_fm1, w_fn1, img1 = window_img(flat, img, fm, fn)
w_fm2, w_fn2, img2 = window_img(edge, img, fm, fn)
w_fm3, w_fn3, img3 = window_img(corner, img, fm, fn)

# Noisy windows
w_fm4, w_fn4, img4 = window_img(flat, n_img, fm_n, fn_n)
w_fm5, w_fn5, img5 = window_img(edge, n_img, fm_n, fn_n)
w_fm6, w_fn6, img6 = window_img(corner, n_img, fm_n, fn_n)

# Plot Noiseless Results
plt.figure(figsize=(8, 10))
plt.subplot(4, 3, 1), plt.title("noiseless"), plt.axis("off")
plt.gray(), plt.imshow(img)

plt.subplot(4, 3, 4), plt.title("flat"), plt.axis("off")
plt.imshow(img1)
plt.subplot(4, 3, 5), plt.title("Fm"), plt.axis("off")
plt.imshow(w_fm1)
plt.subplot(4, 3, 6), plt.title("Fn"), plt.axis("off")
plt.imshow(w_fn1)

plt.subplot(4, 3, 7), plt.title("edge"), plt.axis("off")
plt.imshow(img2)
plt.subplot(4, 3, 8), plt.title("Fm"), plt.axis("off")
plt.imshow(w_fm2)
plt.subplot(4, 3, 9), plt.title("Fn"), plt.axis("off")
plt.imshow(w_fn2)

plt.subplot(4, 3, 10), plt.title("Corner"), plt.axis("off")
plt.imshow(img3)
plt.subplot(4, 3, 11), plt.title("Fm"), plt.axis("off")
plt.imshow(w_fm3)
plt.subplot(4, 3, 12), plt.title("Fn"), plt.axis("off")
plt.imshow(w_fn3)

plt.tight_layout()
plt.savefig("noiseless_harris.png")

# Plot Noisy Results 
plt.figure(figsize=(8, 10))
plt.subplot(4, 3, 1), plt.title("noisy"), plt.axis("off")
plt.gray(), plt.imshow(n_img)

plt.subplot(4, 3, 4), plt.title("flat"), plt.axis("off")
plt.imshow(img4)
plt.subplot(4, 3, 5), plt.title("Fm"), plt.axis("off")
plt.imshow(w_fm4)
plt.subplot(4, 3, 6), plt.title("Fn"), plt.axis("off")
plt.imshow(w_fn4)

plt.subplot(4, 3, 7), plt.title("edge"), plt.axis("off")
plt.imshow(img5)
plt.subplot(4, 3, 8), plt.title("Fm"), plt.axis("off")
plt.imshow(w_fm5)
plt.subplot(4, 3, 9), plt.title("Fn"), plt.axis("off")
plt.imshow(w_fn5)

plt.subplot(4, 3, 10), plt.title("Corner"), plt.axis("off")
plt.imshow(img6)
plt.subplot(4, 3, 11), plt.title("Fm"), plt.axis("off")
plt.imshow(w_fm6)
plt.subplot(4, 3, 12), plt.title("Fn"), plt.axis("off")
plt.imshow(w_fn6)

plt.tight_layout()
plt.savefig("noisy_harris.png")


# Exercise 6.2
plt.figure(figsize=(8, 8))
plt.subplot(321), plt.title("flat")
plt.ylabel("Fn")
plt.axis([-10, 10, -10, 10])  # [Xmin, Xmax, Ymin, Ymax]
plt.grid(True)
plt.plot(w_fm1[:].flatten(), w_fn1[:].flatten(), "rx")

plt.subplot(322), plt.title("noisy flat")
plt.axis([-10, 10, -10, 10])  # [Xmin, Xmax, Ymin, Ymax]
plt.grid(True)
plt.plot(w_fm4[:], w_fn4[:], "rx")
compute_derivatives(img, 3)
plt.subplot(323), plt.title("edge")
plt.ylabel("Fn")
plt.axis([-40, 40, -40, 40])  # [Xmin, Xmax, Ymin, Ymax]
plt.grid(True)
plt.plot(w_fm2[:], w_fn2[:], "rx")

plt.subplot(324), plt.title("noisy edge")
plt.axis([-40, 40, -40, 40])  # [Xmin, Xmax, Ymin, Ymax]
plt.grid(True)
plt.plot(w_fm5[:], w_fn5[:], "rx")

plt.subplot(325), plt.title("corner")
plt.ylabel("Fn"), plt.xlabel("Fm")
plt.axis([-40, 40, -40, 40])  # [Xmin, Xmax, Ymin, Ymax]
plt.grid(True)
plt.plot(w_fm3[:], w_fn3[:], "rx")

plt.subplot(326), plt.title("noisy corner")
plt.xlabel("Fm")
plt.axis([-40, 40, -40, 40])  # [Xmin, Xmax, Ymin, Ymax]
plt.grid(True)
plt.plot(w_fm6[:], w_fn6[:], "rx")

plt.tight_layout()
plt.savefig("eigen.png")


#Excercise 6.3

def compute_harris_corners(
    fm: np.ndarray,
    fn: np.ndarray,
    k: Union[int, float] = 0.04,
    sigma: Union[int, float] = 3,
) -> Tuple[
    np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray
]:
    assert all(isinstance(arr, np.ndarray) for arr in (fm, fn)) and all(
        isinstance(num, int | float) for num in (k, sigma)
    )
    mmm = gaussian_filter(fm * fm, sigma)
    mmn = gaussian_filter(fm * fn, sigma)  # TODO
    mnm = gaussian_filter(fn * fm, sigma)  # TODO
    mnn = gaussian_filter(fn * fn, sigma)  # TODO

    det_m = (mmm*mnn) - (mmn*mnm)  # TODO
    tra_m = mmm + mnn  # TODO
    r = det_m - (k* (tra_m **2))  # TODO
    return mmm, mmn, mnm, mnn, det_m, tra_m, r


# Harris responses for noiseless and noisy images
mmm, mmn, mnm, mnn, det_m, tra_m, r = compute_harris_corners(fm, fn)
print(fm.shape)
print(np.min(r))
mmm_n, mmn_n, mnm_n, mnn_n, det_m_n, tra_m_n, r_n = compute_harris_corners(fm_n, fn_n)
print(np.min(r_n))
print(fm_n.shape)

# Figure 6.7
plt.figure(figsize=(8, 8))

# --- Noiseless
plt.subplot(2, 4, 1)
plt.title("image")
plt.imshow(img, cmap="gray")
plt.axis("off")

plt.subplot(2, 4, 2)
plt.title("corner response R")
plt.imshow(r, cmap="gray")
plt.axis("off")

plt.subplot(2, 4, 5)
plt.title("det(M)")
plt.imshow(det_m, cmap="gray")
plt.axis("off")

plt.subplot(2, 4, 6)
plt.title("trace(M)")
plt.imshow(tra_m, cmap="gray")
plt.axis("off")

# --- Noisy
plt.subplot(2, 4, 3)
plt.title("nosy image") 
plt.imshow(n_img, cmap="gray")
plt.axis("off")

plt.subplot(2, 4, 4)
plt.title("corner response R")
plt.imshow(r_n, cmap="gray")
plt.axis("off")

plt.subplot(2, 4, 7)
plt.title("det(M)")
plt.imshow(det_m_n, cmap="gray")
plt.axis("off")

plt.subplot(2, 4, 8)
plt.title("trace(M)")
plt.imshow(tra_m_n, cmap="gray")
plt.axis("off")

plt.tight_layout()
plt.savefig("harris_response.png")

##############################################################################################
from mpl_toolkits.mplot3d import Axes3D
from matplotlib import cm


# --- Noiseless Plot 3D ---
fig1 = plt.figure()
ax1 = fig1.add_subplot(projection="3d")

x = np.arange(r.shape[1])
y = np.arange(r.shape[0])
X, Y = np.meshgrid(x, y)
Z = r
#Z_n = r_n

ax1.plot_surface(X, Y, Z, rstride=20, cstride=20, alpha=0.3, cmap="viridis")
ax1.contour(X, Y, Z, zdir="z", offset=np.min(Z))
ax1.contour(X, Y, Z, zdir="x", offset=np.min(X))
ax1.contour(X, Y, Z, zdir="y", offset=np.max(Y))

ax1.set_xlabel("m")
ax1.set_ylabel("n")
ax1.set_zlabel("R(m,n)")
ax1.set_title("Plot for R")

plt.tight_layout()
plt.savefig("noiseless_harris_response.png")

# --- Noisy Plot 3D
fig2 = plt.figure()
ax2 = fig2.add_subplot(projection="3d")
Z_n = r_n

ax2.plot_surface(X, Y, Z_n, rstride=20, cstride=20, alpha=0.3, cmap="viridis")
ax2.contour(X, Y, Z_n, zdir="z", offset=np.min(Z_n))
ax2.contour(X, Y, Z_n, zdir="x", offset=np.min(X))
ax2.contour(X, Y, Z_n, zdir="y", offset=np.max(Y))

ax2.set_xlabel("m")
ax2.set_ylabel("n")
ax2.set_zlabel("R(m,n)")
ax2.set_title("Plot for R (Noisy)")

plt.tight_layout()
plt.savefig("noisy_harris_response.png")

print(np.max(r))




#################################################################################################################
def detect_corners(r: np.ndarray, threshold: Union[int, float] = 0.5) -> np.ndarray:
    assert isinstance(r, np.ndarray) and isinstance(threshold, (int, float))
    
    
    #threshold_val = threshold * np.max(r)
    corner_candidates= r > threshold * np.max(r)
    corner_pos = np.argwhere(corner_candidates)
    return corner_pos

corners = detect_corners(r, threshold=0.5)
corners_noisy = detect_corners(r_n, threshold=0.5)

fig = plt.figure ()
gs = gridspec.GridSpec(2,2, height_ratios =[8 , 1])
ax1 = fig.add_subplot(gs[0 , 0])
ax2 = fig.add_subplot(gs[0 , 1])
ax3 = fig.add_subplot(gs[1 , 0])
ax4 = fig.add_subplot(gs[1 , 1])

ax1.set_title("corners in image")
ax1.imshow(img , cmap = "gray")
ax1.plot(corners[:, 1], corners[:, 0], "rx", markersize=5) # TODO
ax1.set_xticks([])
ax1.set_yticks([])
for spine in ax1.spines.values() :
    spine.set_visible(True)
    spine.set_edgecolor("black")
    spine.set_linewidth(2)
ax2.set_title("corners in noisy image")
ax2.imshow(n_img , cmap = "gray" )
ax2.plot(corners_noisy[:, 1], corners_noisy[:, 0], "rx", markersize=5) # TODO
ax2.set_xticks([])
ax2.set_yticks([])
for spine in ax2 . spines . values () :
    spine.set_visible (True)
    spine.set_edgecolor ("black")
    spine.set_linewidth (2)
ax3.text(0.2 , 0.8 , f"{len(corners)}corners found" , fontsize =14) # TODO
ax3.axis( "off" )
ax4.text(0.2 , 0.8 , f"{len(corners_noisy)}corners found" , fontsize =14) # TODO
ax4.axis("off" )
plt.tight_layout ()
plt.savefig( "corner_detection.png")


def rotate_img(
    img: np.ndarray, deg: Union[int, float] = 45, scale: Union[int, float] = 1.0
) -> np.ndarray:
    assert isinstance(img, np.ndarray) and all(
        isinstance(num, int | float) for num in (deg, scale)
    )
    h, w = img.shape[:2]
    m = cv2.getRotationMatrix2D((w / 2, h / 2), deg, scale)
    return cv2.warpAffine(img, m, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=255)

def import_and_convert_img(img_path: str, img_size: int = 800) -> np.ndarray:
    assert isinstance(img_path, str) and isinstance(img_size, int)
    img = cv2.imread(img_path)
    h, w = img.shape[:2]
    if h != img_size:
        scale_factor = img_size/h  # TODO
        w = int(w * scale_factor)
        img = cv2.resize(
            img, dsize = (w, 800),
            interpolation=cv2.INTER_LINEAR,
        )
    return cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

rot_img = rotate_img(img,45)
fm_rot, fn_rot= compute_derivatives(rot_img, 1)
mmm, mmn, mnm, mnn, det_m, tra_m, r = compute_harris_corners(fm_rot, fn_rot)
corners_rot = detect_corners(r, threshold=0.05)

fig = plt.figure ()
gs = gridspec.GridSpec(1,1)
ax1 = fig.add_subplot(gs[0,0])


ax1.set_title("corners in image")
ax1.imshow(rot_img , cmap = "gray")
ax1.plot(corners_rot[:, 1], corners_rot[:, 0], "rx", markersize=5) # TODO
ax1.set_xticks([])
ax1.set_yticks([])
for spine in ax1.spines.values() :
    spine.set_visible(True)
    spine.set_edgecolor("black")
    spine.set_linewidth(2)

plt.tight_layout()
plt.savefig("corner_rot.png")


chess_img = import_and_convert_img("/home/pi/Lab/exp6/chess.png")
fm_chess, fn_chess= compute_derivatives(chess_img, 7)
mmm, mmn, mnm, mnn, det_m, tra_m, r = compute_harris_corners(fm_chess, fn_chess)
corners_chess = detect_corners(r, threshold=0.5)

# Figure 6.10
plt.figure(figsize=(8, 8))

# --- Chessboard
plt.subplot(2, 2, 1)
plt.title("image")
plt.imshow(chess_img)
plt.axis("off")

plt.subplot(2, 2, 2)
plt.title("corner response R")
plt.imshow(r)
plt.axis("off")

plt.subplot(2, 2, 3)
plt.title("det(M)")
plt.imshow(det_m)
plt.axis("off")

plt.subplot(2, 2, 4)
plt.title("trace(M)")
plt.imshow(tra_m)
plt.axis("off")

plt.tight_layout()
plt.savefig("chess_plots.png")


fig = plt.figure ()
gs = gridspec.GridSpec(1,1)
ax1 = fig.add_subplot(gs[0,0])


ax1.set_title("corners in image")
ax1.imshow(chess_img , cmap = "gray")
ax1.plot(corners_chess[:, 1], corners_chess[:, 0], "rx", markersize=5) # TODO
ax1.set_xticks([])
ax1.set_yticks([])
for spine in ax1.spines.values() :
    spine.set_visible(True)
    spine.set_edgecolor("black")
    spine.set_linewidth(2)

plt.tight_layout()
plt.savefig("corner_chess.png")