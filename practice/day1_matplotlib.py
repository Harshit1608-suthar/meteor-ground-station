import numpy as np
import matplotlib.pyplot as plt

# Fake a grayscale satellite image — 100x100 random pixels
image = np.random.randint(0, 255, (100, 100), dtype=np.uint8)

fig, axes = plt.subplots(1, 3, figsize=(12, 4))

axes[0].imshow(image, cmap='gray')
axes[0].set_title("Grayscale")
axes[0].axis('off')
plt.colorbar(axes[0].imshow(image, cmap='gray'), ax=axes[0])

axes[1].imshow(image, cmap='inferno')
axes[1].set_title("Inferno")
axes[1].axis('off')
plt.colorbar(axes[1].imshow(image, cmap='inferno'), ax=axes[1])

im = axes[2].imshow(image, cmap='RdYlBu')
axes[2].set_title("RdYlBu")
axes[2].axis('off')
plt.colorbar(im, ax=axes[2])

plt.tight_layout()
plt.show()
