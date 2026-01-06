import sys
import cv2


def adjust_contrast(img, alpha: float):
    return cv2.convertScaleAbs(img, alpha=alpha, beta=0)


def main(image_path: str) -> None:
    img = cv2.imread(image_path)
    if img is None:
        raise FileNotFoundError(f"Could not load image: {image_path}")

    window_name = "Contrast (q or ESC to quit)"
    cv2.namedWindow(window_name)
    cv2.createTrackbar("Contrast x0.01", window_name, 100, 300, lambda x: None)

    while True:
        alpha = cv2.getTrackbarPos("Contrast x0.01", window_name) / 100.0
        output = adjust_contrast(img, alpha)
        cv2.imshow(window_name, output)

        key = cv2.waitKey(20) & 0xFF
        if key in (ord("q"), 27):
            break

    cv2.destroyAllWindows()


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "sample.jpg"
    main(path)
