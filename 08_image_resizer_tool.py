import sys
import cv2


def resize_image(img, width: int, height: int, keep_aspect: bool = False):
    orig_h, orig_w = img.shape[:2]
    if keep_aspect:
        scale = min(width / orig_w, height / orig_h)
        width = max(1, int(orig_w * scale))
        height = max(1, int(orig_h * scale))

    interp = cv2.INTER_AREA if (width < orig_w or height < orig_h) else cv2.INTER_CUBIC
    return cv2.resize(img, (width, height), interpolation=interp)


def main(image_path: str, width: int, height: int, keep_aspect: bool = False) -> None:
    img = cv2.imread(image_path)
    if img is None:
        raise FileNotFoundError(f"Could not load image: {image_path}")

    resized = resize_image(img, width, height, keep_aspect=keep_aspect)
    out_path = "resized_output.png"
    cv2.imwrite(out_path, resized)
    print(f"Original: {img.shape[1]}x{img.shape[0]} -> Resized: {resized.shape[1]}x{resized.shape[0]} (saved to {out_path})")

    cv2.imshow("Resized Image", resized)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "sample.jpg"
    w = int(sys.argv[2]) if len(sys.argv) > 2 else 640
    h = int(sys.argv[3]) if len(sys.argv) > 3 else 480
    aspect = sys.argv[4].lower() == "true" if len(sys.argv) > 4 else False
    main(path, w, h, aspect)
