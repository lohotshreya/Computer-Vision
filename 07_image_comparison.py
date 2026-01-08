import sys
import cv2
import numpy as np


def main(path1: str, path2: str) -> None:
    img1 = cv2.imread(path1)
    img2 = cv2.imread(path2)
    if img1 is None or img2 is None:
        raise FileNotFoundError("Could not load one or both input images.")

    target_h = min(img1.shape[0], img2.shape[0], 600)

    def resize_keep_aspect(im, h):
        w = max(1, int(im.shape[1] * (h / im.shape[0])))
        return cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA)

    r1 = resize_keep_aspect(img1, target_h)
    r2 = resize_keep_aspect(img2, target_h)

    side_by_side = np.hstack((r1, r2))

    w_min = min(r1.shape[1], r2.shape[1])
    diff_gray = cv2.cvtColor(cv2.absdiff(r1[:, :w_min], r2[:, :w_min]), cv2.COLOR_BGR2GRAY)
    diff_heatmap = cv2.applyColorMap(diff_gray, cv2.COLORMAP_JET)

    mean_diff = float(np.mean(diff_gray))
    print(f"Image 1 shape: {img1.shape} | Image 2 shape: {img2.shape}")
    print(f"Mean pixel intensity difference (0-255): {mean_diff:.2f}")

    cv2.imshow("Side-by-Side (Left: Img1, Right: Img2)", side_by_side)
    cv2.imshow("Difference Heatmap", diff_heatmap)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    p1 = sys.argv[1] if len(sys.argv) > 1 else "img1.jpg"
    p2 = sys.argv[2] if len(sys.argv) > 2 else "img2.jpg"
    main(p1, p2)
