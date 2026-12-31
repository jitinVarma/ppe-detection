from pathlib import Path
import cv2

label = sorted(Path("data/hard-hats/train/labels").glob("*.txt"))[0]
img = cv2.imread(f"data/hard-hats/train/images/{label.stem}.jpg")
H, W = img.shape[:2]

for line in label.read_text().splitlines():
    c, x, y, w, h = map(float, line.split())
    x1, y1 = int((x - w/2) * W), int((y - h/2) * H)
    x2, y2 = int((x + w/2) * W), int((y + h/2) * H)
    color = (0, 255, 0) if c == 0 else (0, 0, 255)
    cv2.rectangle(img, (x1, y1), (x2, y2), color, 2)

cv2.imwrite("outputs/check.jpg", img)