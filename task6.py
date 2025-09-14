#Task 6: Try generating both text and image with two different tools (e.g., Any OpenSource Model and Gemini).
#pip install google-genai pillow 

from google import genai
from google.genai import types
from PIL import Image
from io import BytesIO
import base64

client = genai.Client(api_key="AIzaSyB0x37nUtoInT5ys6I3B9C4QKpUz9r99rM")

contents = "Robot holding a red rose"

response = client.models.generate_content(
    model="gemini-2.0-flash-preview-image-generation",
    contents=contents,
    config=types.GenerateContentConfig(
        response_modalities=["TEXT", "IMAGE"]
    )
)

for idx, part in enumerate(response.candidates[0].content.parts):
    if part.text is not None:
        print(part.text)
    elif part.inline_data is not None:
        # Decode base64 to bytes
        image_bytes = base64.b64decode(part.inline_data.data)

        # Open with PIL
        image = Image.open(BytesIO(image_bytes))
        image.save(f"gemini_image_{idx}.png")
        image.show()
