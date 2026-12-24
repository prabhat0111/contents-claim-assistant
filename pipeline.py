from PIL import Image, ImageOps
from vision import analyze


def process_photo(file, loss_type="unknown"):
    image = ImageOps.exif_transpose(Image.open(file))
    return analyze(image, loss_type)