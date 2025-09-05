import os
import requests
from urllib.parse import urlparse
import hashlib

def get_filename_from_url(url):
    """Extract filename from URL or generate a hash-based name to avoid duplicates."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)

    if not filename or '.' not in filename:
        filename = hashlib.md5(url.encode()).hexdigest() + ".jpg"
    return filename

def save_image(url, save_dir="Fetched_Images"):
    """Fetch and save an image, with error handling and duplicate prevention."""
    try:

        headers = {'User-Agent': 'Ubuntu Image Fetcher 1.0'}
        response = requests.get(url, headers=headers, timeout=10, stream=True)
        response.raise_for_status()  


        content_type = response.headers.get('Content-Type', '')
        if not content_type.startswith('image/'):
            print(f"✗ Skipping URL (not an image): {url}")
            return


        os.makedirs(save_dir, exist_ok=True)

        filename = get_filename_from_url(url)
        filepath = os.path.join(save_dir, filename)


        if os.path.exists(filepath):
            print(f"⚠ Image already exists: {filename}")
            return

   
        with open(filepath, 'wb') as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An unexpected error occurred: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    urls = input("Please enter image URLs (comma-separated for multiple): ").split(',')

    for url in urls:
        url = url.strip()
        if url: 
            save_image(url)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
