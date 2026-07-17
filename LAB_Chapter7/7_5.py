...


# Exercise 7.5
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


# TODO
kp1, des1 = ...  # TODO
kp2, des2 = ...  # TODO

bf = cv2.BFMatcher(cv2.NORM_L2)
matches = bf.knnMatch(...)  # TODO

good_matches = []
for match1, match2 in matches:
    if ...:  # TODO
        good_matches.append(match1)
print(f"Good matches with Brute-Force found: {len(good_matches)}")

feat_img_a = cv2.drawKeypoints(...)  # TODO
feat_img_b = cv2.drawKeypoints(...)  # TODO
cv2.imwrite("featImgA.png", feat_img_a)
cv2.imwrite("featImgB.png", feat_img_b)

result_matches = draw_matches(img1, kp1, img2, kp2, good_matches)
cv2.imwrite("matches.png", result_matches)
