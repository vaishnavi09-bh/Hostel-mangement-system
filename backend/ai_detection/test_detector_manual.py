
import os
import sys
import django
from pathlib import Path
from PIL import Image

BACKEND_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND_DIR))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from ai_detection.detector import detect_image

image_path = input("Enter image path: ").strip().strip('"')

if not Path(image_path).is_file():
    print("Image file not found.")
else:
    with Image.open(image_path) as image:
        result = detect_image(image.convert("RGB"))

    print("Detection result:", result)
