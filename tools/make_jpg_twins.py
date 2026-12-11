import os, glob
from PIL import Image

for p in glob.glob("broservice-site/assets/images/topic-photos/webp/**/*.webp", recursive=True) + glob.glob("broservice-site/assets/images/topic-photos/webp/*.webp"):
    jpg_path = p.replace("/webp/", "/").replace(".webp", ".jpg")
    if not os.path.exists(jpg_path):
        try:
            im = Image.open(p).convert("RGB")
            im.save(jpg_path, "JPEG", quality=90)
            print("Created missing jpg:", jpg_path)
        except Exception as e:
            print("Failed for", p, e)
