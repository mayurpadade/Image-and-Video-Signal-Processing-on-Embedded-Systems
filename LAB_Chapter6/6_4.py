def rotate_img(
    img: np.ndarray, deg: Union[int, float] = 45, scale: Union[int, float] = 1.0
) -> np.ndarray:
    assert isinstance(img, np.ndarray) and all(
        isinstance(num, int | float) for num in (deg, scale)
    )
    h, w = img.shape[:2]
    m = cv2.getRotationMatrix2D((w / 2, h / 2), deg, scale)
    return cv2.warpAffine(img, m, (w, h))
