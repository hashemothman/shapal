import os
import zipfile
import hashlib
import random
import shutil
import requests
from pathlib import Path
from PIL import Image

# ---------------- CONFIG ----------------
NUM_IMAGES = 100  # number of images to select
ZIP_URL = ""  # direct downloadable ZIP URL (if available)
LOCAL_SOURCE_FOLDER = r"C:\Users\YourUsername\Downloads\UTKFace"  # path to local folder
TARGET_FOLDER_NAME = "Real_Faces"
# ----------------------------------------

# Desktop path to save images
desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
SAVE_DIR = os.path.join(desktop_path, TARGET_FOLDER_NAME)
os.makedirs(SAVE_DIR, exist_ok=True)

# Download ZIP if URL is provided
if ZIP_URL:
    zip_path = os.path.join(desktop_path, "UTKFace.zip")
    if not os.path.exists(zip_path):
        print(f"Downloading ZIP from {ZIP_URL}...")
        response = requests.get(ZIP_URL)
        with open(zip_path, "wb") as f:
            f.write(response.content)
        print("Download completed.")
    print("Extracting ZIP...")
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(desktop_path)
    print("Extraction completed.")
    LOCAL_SOURCE_FOLDER = desktop_path  # update path after extraction

# Gather image paths
print("Scanning images in source folder...")
image_paths = []
for root, dirs, files in os.walk(LOCAL_SOURCE_FOLDER):
    for file in files:
        if file.endswith(('.jpg', '.jpeg', '.png')):
            image_paths.append(os.path.join(root, file))
print(f"Total images found: {len(image_paths)}")

# Remove duplicates using SHA256
print("Deduplicating images...")
unique_images = {}
for path in image_paths:
    sha256_hash = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(4096):
            sha256_hash.update(chunk)
    hash_digest = sha256_hash.hexdigest()
    if hash_digest not in unique_images:
        unique_images[hash_digest] = path

print(f"Unique images after deduplication: {len(unique_images)}")

# Select random images
selected_images = random.sample(list(unique_images.values()), min(NUM_IMAGES, len(unique_images)))
print(f"Selecting {len(selected_images)} images to save in {SAVE_DIR}...")

# Save selected images
for i, img_path in enumerate(selected_images, 1):
    try:
        img = Image.open(img_path)
        img = img.convert("RGB")  # ensure RGB
        img.save(os.path.join(SAVE_DIR, f"real_face_{i:03d}.jpg"))
        if i % 20 == 0 or i == len(selected_images):
            print(f"Saved {i}/{len(selected_images)} images")
    except Exception as e:
        print(f"Error processing {img_path}: {e}")

print(f"All selected images saved in: {SAVE_DIR}")

# kghdfgo'hg'fh'fg