from pathlib import Path
import random, runpy
from PIL import Image
random.seed(2021)
runpy.run_path("draw_Es.py",run_name="__main__")
Path("render-output").mkdir(exist_ok=True)
Path("docs/generated").mkdir(parents=True,exist_ok=True)
im=Image.open("eye.png")
im.save("render-output/chart.png")
im.thumbnail((720,720))
im.save("docs/generated/preview.webp",quality=90)
