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
    mmn = ...  # TODO
    mnm = ...  # TODO
    mnn = ...  # TODO

    det_m = ...  # TODO
    tra_m = ...  # TODO
    r = ...  # TODO
    return mmm, mmn, mnm, mnn, det_m, tra_m, r
