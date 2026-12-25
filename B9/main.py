from pathlib import Path

import cv2
import matplotlib.pyplot as plt
import numpy as np

BASE_DIR = Path(__file__).resolve().parent

image = np.zeros((120, 180, 3), dtype=np.uint8)
image[20:100, 40:150] = (20, 180, 245)  # BGR
image[45:75, 75:120] = (230, 75, 30)

# Bai 1: hien thi anh mau va anh xam
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

fig, axes = plt.subplots(1, 2, figsize=(10, 4))
axes[0].imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
axes[0].set_title("Anh mau")
axes[0].axis("off")

axes[1].imshow(gray, cmap="gray")
axes[1].set_title("Anh xam")
axes[1].axis("off")

fig.tight_layout()
fig.savefig(BASE_DIR / "anh_mau_va_xam.png", dpi=150, bbox_inches="tight")
plt.close(fig)


# Bai 2: resize va crop
resized = cv2.resize(image, (90, 60))
crop = image[30:90, 60:140]

print("Original shape:", image.shape)
print("Gray shape:", gray.shape)
print("Resized shape:", resized.shape)
print("Crop shape:", crop.shape)

crop_saved = cv2.imwrite(str(BASE_DIR / "crop.png"), crop)
print("Luu crop.png:", crop_saved)


# Bai 3: lam mo va luu anh
blurred = cv2.GaussianBlur(image, (5, 5), 0)

fig, axes = plt.subplots(1, 2, figsize=(10, 4))
axes[0].imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
axes[0].set_title("Anh goc")
axes[0].axis("off")

axes[1].imshow(cv2.cvtColor(blurred, cv2.COLOR_BGR2RGB))
axes[1].set_title("Gaussian Blur (5, 5)")
axes[1].axis("off")

fig.tight_layout()
fig.savefig(BASE_DIR / "anh_goc_va_blur.png", dpi=150, bbox_inches="tight")
plt.close(fig)

blur_saved = cv2.imwrite(str(BASE_DIR / "blur.png"), blurred)
print("Luu blur.png:", blur_saved)


# Thu them: threshold anh xam
_, thresholded = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
print("Gia tri unique sau threshold:", np.unique(thresholded).tolist())
