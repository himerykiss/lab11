import os
from PIL import Image, ImageFilter

type = (".jpg", ".png")
file = os.listdir(".")

for filename in file:
    if filename.endswith(type):
        img = Image.open(filename)
        print(img.size, img.format, img.mode)

        img.show()
    else:
        continue