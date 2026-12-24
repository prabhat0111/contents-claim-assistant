from PIL import Image, ImageOps
from rules import apply_rules
from vision import analyze
from preprocess import blur_score


def process_photo(file, loss_type="unknown"):
    image = ImageOps.exif_transpose(Image.open(file))
    image.thumbnail((1600, 1600))

    if blur_score(image) < 50:
        raise ValueError("Photo looks blurry. Please take another.")

    items = apply_rules(analyze(image, loss_type))
    for number, item in enumerate(items, start=1):
        item["id"] = number
    return items