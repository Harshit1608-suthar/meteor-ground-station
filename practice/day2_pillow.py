from PIL import Image, ImageFilter
import matplotlib.pyplot as plt
import numpy as np
from PIL import ImageOps
from PIL import ImageDraw
from PIL import ImageFilter



im=Image.open(r"practice/Figure_1.png")
im2=im.convert("L")  # Convert to grayscale

fig, axes = plt.subplots(1, 2)
axes[0].imshow(im)
axes[0].set_title("Original Image")

axes[1].imshow(im2,cmap='gray')
axes[1].set_title("Grey Image")
plt.show()