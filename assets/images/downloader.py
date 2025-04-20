import requests
import os

# Create the directory if it doesn't exist
os.makedirs("assets/images", exist_ok=True)

def download_image(url, filename):
    """Download an image from URL and save it to assets/images directory"""
    try:
        response = requests.get(url, stream=True)
        response.raise_for_status()
        
        filepath = os.path.join("assets/images", filename)
        with open(filepath, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        
        print(f"Successfully downloaded {filename}")
        return True
    except Exception as e:
        print(f"Error downloading {filename}: {str(e)}")
        return False

# URLs for the theory diagrams
image_urls = {
    "harmonic_grid.png": "https://raw.githubusercontent.com/replit/attachments/main/1745099403980_image.png",
    "tetrahelix.png": "https://raw.githubusercontent.com/replit/attachments/main/1745099413368_image.png", 
    "tone_system.png": "https://raw.githubusercontent.com/replit/attachments/main/1745099421679_image.png"
}

# Download all images
for filename, url in image_urls.items():
    download_image(url, filename)

print("Image download process completed.")