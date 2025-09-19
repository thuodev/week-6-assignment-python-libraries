
import os
import requests
from urllib.parse import urlparse

# Ask user for image URL
image_url = input("Enter the image URL: ")

try:
    # Add headers so we look like a browser
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(image_url, headers=headers)
    response.raise_for_status()  # raise error if status != 200

    # Create folder if it doesn't exist
    os.makedirs("Fetched_Images", exist_ok=True)

    # Extract filename from URL
    parsed_url = urlparse(image_url)
    filename = os.path.basename(parsed_url.path)

    if not filename:
        filename = "downloaded_image.jpg"

    save_path = os.path.join("Fetched_Images", filename)

    # Save image in binary mode
    with open(save_path, "wb") as file:
        file.write(response.content)

    print(f"✅ Image saved successfully at {save_path}")

except requests.exceptions.HTTPError as http_err:
    print(f"❌ HTTP error: {http_err}")
except requests.exceptions.ConnectionError:
    print("❌ Could not connect to the server. Check your internet connection.")
except requests.exceptions.Timeout:
    print("❌ The request timed out.")
except Exception as e:
    print(f"❌ An unexpected error occurred: {e}")
