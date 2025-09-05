import requests
import os
import hashlib
from urllib.parse import urlparse

MAX_FILE_SIZE = 20 * 1024 * 1024  # 20 MB limit
SAVE_DIR = "Fetched_Images"


def download_image(url: str):
    try:
        response = requests.get(url, timeout=10, stream=True)
        response.raise_for_status()

        # Check headers
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipping {url} (not an image)")
            return

        content_length = response.headers.get("Content-Length")
        if content_length and int(content_length) > MAX_FILE_SIZE:
            print(f"✗ Skipping {url} (file too large)")
            return

        # Extract filename
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename:
            filename = "downloaded_image.jpg"

        filepath = os.path.join(SAVE_DIR, filename)

        # Avoid duplicate by content hash
        file_bytes = response.content
        file_hash = hashlib.sha256(file_bytes).hexdigest()
        for existing_file in os.listdir(SAVE_DIR):
            existing_path = os.path.join(SAVE_DIR, existing_file)
            with open(existing_path, "rb") as f:
                existing_hash = hashlib.sha256(f.read()).hexdigest()
                if existing_hash == file_hash:
                    print(f"✗ Duplicate found, skipping {filename}")
                    return

        with open(filepath, "wb") as f:
            f.write(file_bytes)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for {url}: {e}")
    except Exception as e:
        print(f"✗ An error occurred for {url}: {e}")


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    urls = input("Please enter image URLs (comma-separated): ").strip()
    if not urls:
        print("No URLs provided. Exiting.")
        return

    os.makedirs(SAVE_DIR, exist_ok=True)

    for url in [u.strip() for u in urls.split(",") if u.strip()]:
        download_image(url)

    print("\nConnection strengthened. Community enriched.")


if __name__ == "__main__":
    main()
