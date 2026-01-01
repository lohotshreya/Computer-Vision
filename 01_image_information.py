import sys
import cv2


def main(image_path: str) -> None:
    img = cv2.imread(image_path, cv2.IMREAD_UNCHANGED)
    if img is None:
        raise FileNotFoundError(f"Could not load image: {image_path}")

    if img.ndim == 2:
        height, width = img.shape
        channels = 1
    else:
        height, width, channels = img.shape

    print(f"File:       {image_path}")
    print(f"Dimensions: {width} x {height} (W x H)")
    print(f"Shape:      {img.shape}")
    print(f"Channels:   {channels}")
    print(f"Data type:  {img.dtype}")
    print(f"Total px:   {img.size}")


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "sample.jpg"
    main(path)
