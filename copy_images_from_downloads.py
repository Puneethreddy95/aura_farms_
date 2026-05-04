#!/usr/bin/env python
"""
Copy and organize images from Downloads to Aura Farms project
"""

import os
import shutil
from pathlib import Path

# Paths
DOWNLOADS = r"C:\Users\reddy\Downloads"
STATIC_IMAGES = r"C:\Users\reddy\aura_farms\static\images"

# Image extensions to look for
IMAGE_EXTENSIONS = ('.png', '.jpg', '.jpeg', '.webp', '.gif')

print("🔍 Finding images in Downloads folder...")
print("=" * 60)

# Find all image files
images = []
for file in os.listdir(DOWNLOADS):
    if file.lower().endswith(IMAGE_EXTENSIONS):
        full_path = os.path.join(DOWNLOADS, file)
        if os.path.isfile(full_path):
            images.append((file, full_path))

if not images:
    print("❌ No image files found in Downloads!")
    print(f"   Checked: {DOWNLOADS}")
    print(f"   Looking for: {IMAGE_EXTENSIONS}")
    exit()

print(f"✅ Found {len(images)} image files:\n")

# Display found images
for i, (filename, path) in enumerate(images, 1):
    file_size = os.path.getsize(path) / (1024 * 1024)  # Size in MB
    print(f"{i}. {filename} ({file_size:.2f} MB)")

print("\n" + "=" * 60)
print("\n📋 RICE BRANDS THAT NEED IMAGES:")
print("=" * 60)

rice_brands = {
    1: "sona_masoori.png",
    2: "basmati_classic.png",
    3: "hmt_kolam.png",
    4: "kolam_bullet.png",
    5: "ir64_raw.png",
    6: "ir64_boiled.png",
    7: "brown_rice.png",
    8: "steam_rice.png",
}

for num, name in rice_brands.items():
    print(f"{num}. {name}")

print("\n" + "=" * 60)
print("\n📝 INSTRUCTIONS:")
print("=" * 60)
print("""
1. Note the number of your rice images from the list above
2. Edit this script and map them to rice brands
3. For example:
   - Image #5 (my_rice1.jpg) → sona_masoori.png
   - Image #7 (my_rice2.jpg) → basmati_classic.png

Example mapping (uncomment and edit):
""")

print("""
# Mapping: {image_index: rice_brand_name}
image_mapping = {
    # 5: 'sona_masoori.png',      # my_rice1.jpg → sona_masoori
    # 7: 'basmati_classic.png',   # my_rice2.jpg → basmati_classic
}
""")

print("\n" + "=" * 60)
print("Or use simple copy method below:")
print("=" * 60)

# Simple copy - just copy first 8 images with new names
print("\n🚀 Would you like to copy the first images automatically? (y/n)")
print("   This will copy images to:", STATIC_IMAGES)
print("\n   Available images to copy:", len(images))
print("   Rice brands to fill:", len(rice_brands))

# Auto-copy if user confirms
response = input("\nAutomatically copy images? (y/n): ").lower()

if response == 'y' and len(images) >= len(rice_brands):
    print("\n📂 Copying images...")
    for i, (rice_brand) in enumerate(rice_brands.values()):
        if i < len(images):
            original_file, original_path = images[i]
            # Get extension from original
            ext = os.path.splitext(original_file)[1]
            
            # Create new filename with same extension
            new_filename = rice_brand.replace('.png', ext)
            new_path = os.path.join(STATIC_IMAGES, new_filename)
            
            # Copy file
            shutil.copy2(original_path, new_path)
            print(f"   ✅ {original_file} → {new_filename}")
    
    print(f"\n✅ Success! Images copied to: {STATIC_IMAGES}")
    print("🚀 Your website will now show rice product images!")
    
elif response == 'n':
    print("\n📝 Manual copy instructions:")
    print(f"   1. Open: {DOWNLOADS}")
    print(f"   2. Select your rice images")
    print(f"   3. Copy them to: {STATIC_IMAGES}")
    print(f"   4. Rename them to match rice brands")
    
else:
    print(f"\n⚠️  Not enough images! Found: {len(images)}, Need: {len(rice_brands)}")
    print("   Please add more rice images to Downloads folder")

print("\n" + "=" * 60)
