import os
import base64
import requests
from dotenv import load_dotenv
from openai import OpenAI
from PIL import Image

# Load environment variables
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("OPENAI_API_KEY not found in .env file")

client = OpenAI(api_key=api_key)

OUTPUT_FOLDER = "generated_images"
os.makedirs(OUTPUT_FOLDER, exist_ok=True)


def generate_image(prompt, size="1024x1024", n=1):
    """
    Generate image(s) from text prompt.
    """
    response = client.images.generate(
        model="gpt-image-1",
        prompt=prompt,
        size=size,
        n=n
    )
    return response


def save_image_from_url(image_url, filename):
    response = requests.get(image_url)
    response.raise_for_status()

    file_path = os.path.join(OUTPUT_FOLDER, filename)
    with open(file_path, "wb") as f:
        f.write(response.content)

    return file_path


def save_image_from_base64(b64_data, filename):
    image_bytes = base64.b64decode(b64_data)
    file_path = os.path.join(OUTPUT_FOLDER, filename)

    with open(file_path, "wb") as f:
        f.write(image_bytes)

    return file_path


def display_image(file_path):
    img = Image.open(file_path)
    img.show()


def main():
    print("=" * 70)
    print("        Multimodal Image Generation Studio")
    print("=" * 70)

    prompt = input("Enter image prompt: ").strip()
    size = input("Enter image size (1024x1024 / 1024x1536 / 1536x1024): ").strip() or "1024x1024"

    try:
        n = int(input("Enter number of images to generate: ").strip() or "1")
    except ValueError:
        print("Invalid input. Using default value 1.")
        n = 1

    print("\nGenerating image(s)...\n")

    try:
        result = generate_image(prompt, size=size, n=n)

        for i, item in enumerate(result.data, start=1):
            filename = f"generated_image_{i}.png"
            saved_path = None

            # Handle URL response
            if hasattr(item, "url") and item.url:
                saved_path = save_image_from_url(item.url, filename)

            # Handle base64 response
            elif hasattr(item, "b64_json") and item.b64_json:
                saved_path = save_image_from_base64(item.b64_json, filename)

            if saved_path:
                print(f"Image {i} saved successfully: {saved_path}")
                display_image(saved_path)
            else:
                print(f"Could not save image {i}. No URL/base64 data found.")

    except Exception as e:
        print("Error:", str(e))


if __name__ == "__main__":
    main()