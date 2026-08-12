import cv2
import numpy as np

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Cannot access camera")
    exit()

print("Press SPACE to capture")

while True:
    ret, frame = cap.read()
    cv2.imshow("Camera", frame)

    key = cv2.waitKey(1)

    if key == 32:
        img = frame
        break
    elif key == 27:
        cap.release()
        cv2.destroyAllWindows()
        exit()

cap.release()
cv2.destroyAllWindows()

# Sketch process
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
inv = 255 - gray
blur = cv2.GaussianBlur(inv, (25,25), 0)
inv_blur = 255 - blur
sketch = cv2.divide(gray, inv_blur, scale=256.0)

# Dark effect
sketch = cv2.multiply(sketch, 0.6)
sketch = cv2.convertScaleAbs(sketch, alpha=2.2, beta=-50)

# Sharpen (FIXED)
kernel = np.array([[0, -1, 0],
                   [-1, 5, -1],
                   [0, -1, 0]])
sketch = cv2.filter2D(sketch, -1, kernel)

# Save + show
cv2.imwrite("dark_pencil_sketch.png", sketch)

cv2.imshow("Dark Pencil Sketch", sketch)
cv2.waitKey(0)
cv2.destroyAllWindows()
