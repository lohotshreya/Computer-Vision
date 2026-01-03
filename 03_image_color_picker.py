import sys
import cv2
import numpy as np


def main(image_path: str) -> None:
    img = cv2.imread(image_path)
    if img is None:
        raise FileNotFoundError(f"Could not load image: {image_path}")

    swatch = np.zeros((180, 320, 3), dtype=np.uint8)
    cv2.putText(
        swatch,
        "Click image to pick color",
        (20, 95),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.65,
        (255, 255, 255),
        2,
    )

    def on_mouse(event, x, y, flags, param):
        nonlocal swatch
        if event == cv2.EVENT_LBUTTONDOWN:
            b, g, r = [int(v) for v in img[y, x]]
            swatch = np.full((180, 320, 3), (b, g, r), dtype=np.uint8)
            luminance = 0.299 * r + 0.587 * g + 0.114 * b
            text_color = (0, 0, 0) if luminance > 128 else (255, 255, 255)
            hex_code = f"#{r:02X}{g:02X}{b:02X}"

            cv2.putText(swatch, f"HEX: {hex_code}", (16, 45), cv2.FONT_HERSHEY_SIMPLEX, 0.7, text_color, 2)
            cv2.putText(swatch, f"RGB: ({r}, {g}, {b})", (16, 85), cv2.FONT_HERSHEY_SIMPLEX, 0.65, text_color, 2)
            cv2.putText(swatch, f"BGR: ({b}, {g}, {r})", (16, 125), cv2.FONT_HERSHEY_SIMPLEX, 0.65, text_color, 2)
            cv2.putText(swatch, f"Pos: ({x}, {y})", (16, 160), cv2.FONT_HERSHEY_SIMPLEX, 0.6, text_color, 1)

    cv2.namedWindow("Image")
    cv2.namedWindow("Color Swatch")
    cv2.setMouseCallback("Image", on_mouse)

    while True:
        cv2.imshow("Image", img)
        cv2.imshow("Color Swatch", swatch)
        key = cv2.waitKey(20) & 0xFF
        if key in (ord("q"), 27):
            break

    cv2.destroyAllWindows()


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "sample.jpg"
    main(path)
