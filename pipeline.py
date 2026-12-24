from PIL import Image, ImageOps
from rules import apply_rules
from vision import analyze


def process_photo(file, loss_type="unknown"):
    image = ImageOps.exif_transpose(Image.open(file))
    return apply_rules(analyze(image, loss_type))