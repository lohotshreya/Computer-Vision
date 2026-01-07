import sys
import cv2
import numpy as np


def composite_over_checkerboard(bgra: np.ndarray, square_size: int = 20) -> np.ndarray:
    h, w = bgra.shape[:2]
    y_idx, x_idx = np.indices((h, w))
    checker_mask = ((x_idx // square_size) + (y_idx // square_size)) % 2 == 0
    board = np.where(checker_mask[..., None], 210, 140).astype(np.uint8)

    bgr = bgra[:, :, :3].astype(np.float32)
    alpha = (bgra[:, :, 3:4].astype(np.float32)) / 255.0
    blended = bgr * alpha + board.astype(np.float32) * (1.0 - alpha)
    return blended.astype(np.uint8)


def main(image_path: str) -> None:
    img = cv2.imread(image_path, cv2.IMREAD_UNCHANGED)
    if img is None:
        raise FileNotFoundError(f"Could not load image: {image_path}")

    if img.ndim == 2:
        bgr = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
        alpha_orig = np.full(bgr.shape[:2], 255, dtype=np.uint8)
    elif img.shape[2] == 3:
        bgr = img
        alpha_orig = np.full(bgr.shape[:2], 255, dtype=np.uint8)
    else:
        bgr = img[:, :, :3]
        alpha_orig = img[:, :, 3]

    window_name = "Alpha Channel (q or ESC to quit)"
    cv2.namedWindow(window_name)
    cv2.createTrackbar("Alpha Scale %", window_name, 100, 100, lambda x: None)

    while True:
        scale = cv2.getTrackbarPos("Alpha Scale %", window_name) / 100.0
        scaled_alpha = np.clip(alpha_orig.astype(np.float32) * scale, 0, 255).astype(np.uint8)
        bgra = np.dstack((bgr, scaled_alpha))
        preview = composite_over_checkerboard(bgra)
        cv2.imshow(window_name, preview)

        key = cv2.waitKey(20) & 0xFF
        if key in (ord("q"), 27):
            break

    cv2.destroyAllWindows()


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "sample.png"
    main(path)
