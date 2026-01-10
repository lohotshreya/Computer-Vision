import sys
import cv2


def main(image_path: str) -> None:
    img = cv2.imread(image_path)
    if img is None:
        raise FileNotFoundError(f"Could not load image: {image_path}")

    start_pt = None
    end_pt = None
    dragging = False
    cropped = None

    window_name = "Drag to crop | 's' to save | 'r' to reset | 'q'/ESC to quit"

    def on_mouse(event, x, y, flags, param):
        nonlocal start_pt, end_pt, dragging, cropped
        if event == cv2.EVENT_LBUTTONDOWN:
            dragging = True
            start_pt = (x, y)
            end_pt = (x, y)
        elif event == cv2.EVENT_MOUSEMOVE and dragging:
            end_pt = (x, y)
        elif event == cv2.EVENT_LBUTTONUP:
            dragging = False
            end_pt = (x, y)
            x1, y1 = min(start_pt[0], end_pt[0]), min(start_pt[1], end_pt[1])
            x2, y2 = max(start_pt[0], end_pt[0]), max(start_pt[1], end_pt[1])
            if x2 > x1 and y2 > y1:
                cropped = img[y1:y2, x1:x2].copy()
                cv2.imshow("Cropped Region", cropped)

    cv2.namedWindow(window_name)
    cv2.setMouseCallback(window_name, on_mouse)

    while True:
        display = img.copy()
        if start_pt and end_pt:
            cv2.rectangle(display, start_pt, end_pt, (0, 255, 0), 2)
        cv2.imshow(window_name, display)

        key = cv2.waitKey(20) & 0xFF
        if key == ord("s") and cropped is not None:
            cv2.imwrite("cropped_output.png", cropped)
            print(f"Saved cropped_output.png ({cropped.shape[1]}x{cropped.shape[0]})")
        elif key == ord("r"):
            start_pt = end_pt = cropped = None
        elif key in (ord("q"), 27):
            break

    cv2.destroyAllWindows()


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "sample.jpg"
    main(path)
