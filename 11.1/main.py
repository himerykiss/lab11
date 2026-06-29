import os
from PIL import Image, ImageFilter

os.chdir(os.path.dirname(os.path.abspath(__file__)))

output_folder = "Output"
os.makedirs(output_folder, exist_ok = True)

for i in range(1, 6):
    name = f"{i}.jpg"
    img = Image.open(name)
    save_path = os.path.join(output_folder, f"Filter{i}.jpg")
    img.filter(ImageFilter.CONTOUR).save(save_path)
