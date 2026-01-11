import sys
import cv2


def main(image_path: str) -> None:
    img = cv2.imread(image_path)
    if img is None:
        raise FileNotFoundError(f"Could not load image: {image_path}")

    mode = "original"
    print("Controls: 'h' = horizontal, 'v' = vertical, 'b' = both, 'o' = original, 'q'/ESC = quit")

    while True:
        if mode == "horizontal":
            view = cv2.flip(img, 1)
        elif mode == "vertical":
            view = cv2.flip(img, 0)
        elif mode == "both":
            view = cv2.flip(img, -1)
        else:
            view = img

        cv2.imshow(f"Flip Tool [{mode}]", view)
        key = cv2.waitKey(20) & 0xFF
        if key == ord("h"):
            cv2.destroyAllWindows()
            mode = "horizontal"
        elif key == ord("v"):
            cv2.destroyAllWindows()
            mode = "vertical"
        elif key == ord("b"):
            cv2.destroyAllWindows()
            mode = "both"
        elif key == ord("o"):
            cv2.destroyAllWindows()
            mode = "original"
        elif key in (ord("q"), 27):
            break

    cv2.destroyAllWindows()


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "sample.jpg"
    main(path)
