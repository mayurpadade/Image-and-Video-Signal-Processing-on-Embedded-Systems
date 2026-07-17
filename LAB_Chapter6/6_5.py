def import_and_convert_img(img_path: str, img_size: int = 800) -> np.ndarray:
    assert isinstance(img_path, str) and isinstance(img_size, int)
    img = cv2.imread(img_path)
    h, w = img.shape[:2]
    if h != img_size:
        scale_factor = ...  # TODO
        img = cv2.resize(
            img,
            (...),  # TODO
            interpolation=cv2.INTER_LINEAR,
        )
    return cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
