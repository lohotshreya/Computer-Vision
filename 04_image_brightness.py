import sys
import cv2


def adjust_brightness(img, beta: int):
    return cv2.convertScaleAbs(img, alpha=1.0, beta=beta)


def main(image_path: str) -> None:
    img = cv2.imread(image_path)
    if img is None:
        raise FileNotFoundError(f"Could not load image: {image_path}")

    window_name = "Brightness (q or ESC to quit)"
    cv2.namedWindow(window_name)
    cv2.createTrackbar("Brightness (-100..100)", window_name, 100, 200, lambda x: None)

    while True:
        track_val = cv2.getTrackbarPos("Brightness (-100..100)", window_name)
        beta = track_val - 100
        output = adjust_brightness(img, beta)
        cv2.imshow(window_name, output)

        key = cv2.waitKey(20) & 0xFF
        if key in (ord("q"), 27):
            break

    cv2.destroyAllWindows()


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "sample.jpg"
    main(path)
