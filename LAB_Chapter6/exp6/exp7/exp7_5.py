
import cv2
import numpy as np
import numpy as np
from typing import List, Tuple, Optional



FEATURES = 400
MASK = None

img1 = cv2.imread("/home/pi/Lab/exp7/imgNBG1.png", cv2.IMREAD_GRAYSCALE)
img2 = cv2.imread("/home/pi/Lab/exp7/imgNBG2.png", cv2.IMREAD_GRAYSCALE)
sift = cv2.SIFT_create(FEATURES)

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


kp1, des1 = sift.detectAndCompute(img1, MASK)  # TODO
kp2, des2 = sift.detectAndCompute(img2, MASK)  # TODO

bf = cv2.BFMatcher(cv2.NORM_L2)
matches = bf.knnMatch(des1, des2, k=2)  # TODO

good_matches = []
for match1, match2 in matches:
    if match1.distance < 0.8 * match2.distance:
        good_matches.append(match1)
print(f"Good matches with Brute-Force found: {len(good_matches)}")

# feat_img_a = cv2.drawKeypoints(img1, kp1, None, (0, 0, 255), 4)  # TODO
# feat_img_b = cv2.drawKeypoints(img2, kp2, None, (0, 0, 255), 4)  # TODO
# cv2.imwrite("featImgA.png", feat_img_a)
# cv2.imwrite("featImgB.png", feat_img_b)

result_matches = draw_matches(img1, kp1, img2, kp2, good_matches)
cv2.imwrite("matches.png", result_matches)

if img1 is not None and img2 is not None:
    feat_img1, feat_img2, result_matches, result12 = create_panorama(img1, img2)
    cv2.imwrite("featImgA.png", feat_img1)
    cv2.imwrite("featImgB.png", feat_img2)
    cv2.imwrite("matches.png", result_matches)
    cv2.imwrite("ImgAB.png", result12)
else:
    print("Error: Could not read source target images. Verify local file paths.")