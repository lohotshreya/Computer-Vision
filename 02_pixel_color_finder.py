import sys
import cv2


def main(image_path: str) -> None:
    img = cv2.imread(image_path)
    if img is None:
        raise FileNotFoundError(f"Could not load image: {image_path}")

    window_name = "Click a pixel (q or ESC to quit)"

    def on_mouse(event, x, y, flags, param):
        if event == cv2.EVENT_LBUTTONDOWN:
            b, g, r = [int(v) for v in img[y, x]]
            print(f"Pixel (x={x}, y={y}) -> BGR: ({b}, {g}, {r}) | RGB: ({r}, {g}, {b})")

    cv2.namedWindow(window_name)
    cv2.setMouseCallback(window_name, on_mouse)

    while True:
        cv2.imshow(window_name, img)
        key = cv2.waitKey(20) & 0xFF
        if key in (ord("q"), 27):
            break

    cv2.destroyAllWindows()


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "sample.jpg"
    main(path)
