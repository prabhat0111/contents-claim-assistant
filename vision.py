import sys

from dotenv import load_dotenv
from google import genai
from google.genai import types
from PIL import Image, ImageOps

from prompts import PROMPT_V1
from schemas import Item

load_dotenv()
# client = genai.Client(http_options={"api_version": "v1beta"})
client = genai.Client(
    http_options=types.HttpOptions(
        api_version="v1beta",
        timeout=60000,
        retry_options=types.HttpRetryOptions(attempts=3),
    )
)

def analyze(image, loss_type="unknown"):
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=[image, f"{PROMPT_V1}\nType of loss: {loss_type}"],
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=list[Item],
        ),
    )
    if response.parsed is None:
        raise ValueError("Gemini did not return a valid item list")
    return [item.model_dump() for item in response.parsed]


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python vision.py data/photo.jpeg")

    image = ImageOps.exif_transpose(Image.open(sys.argv[1]))
    for item in analyze(image):
        print(item)