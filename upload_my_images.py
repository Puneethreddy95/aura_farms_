#!/usr/bin/env python
"""
Upload multiple product images from a folder
Place your images in a folder and this script will add them to products
"""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'aura_farms.settings')
django.setup()

from products.models import product
from django.core.files.base import ContentFile

# Change this to your images folder path
IMAGES_FOLDER = r"C:\Users\reddy\aura_farms\static\images"

# Define your products with image filenames
rice_products = [
    {
        "name": "Sona Masoori Premium",
        "price": 300,
        "stock": 100,
        "description": "Premium quality Sona Masoori rice with excellent aroma and taste",
        "image_file": "sona_masoori.png"
    },
    {
        "name": "Sona Masoori Gold",
        "price": 350,
        "stock": 80,
        "description": "Gold grade Sona Masoori rice, premium select",
        "image_file": "sona_masoori.png"  # Can use same image for similar products
    },
    {
        "name": "Basmati Classic",
        "price": 500,
        "stock": 60,
        "description": "Classic Basmati rice with long grains and fragrance",
        "image_file": "basmati_classic.png"
    },
    {
        "name": "Basmati Premium",
        "price": 600,
        "stock": 50,
        "description": "Premium Basmati rice, finest quality available",
        "image_file": "basmati_classic.png"
    },
    {
        "name": "HMT Kolam",
        "price": 320,
        "stock": 90,
        "description": "High quality HMT Kolam rice for daily use",
        "image_file": "hmt_kolam.png"
    },
    {
        "name": "Kolam Bullet",
        "price": 340,
        "stock": 75,
        "description": "Premium Kolam Bullet variety rice",
        "image_file": "kolam_bullet.png"
    },
    {
        "name": "IR64 Raw",
        "price": 280,
        "stock": 110,
        "description": "Raw IR64 rice variety, economical choice",
        "image_file": "ir64_raw.png"
    },
    {
        "name": "IR64 Boiled",
        "price": 300,
        "stock": 95,
        "description": "Boiled IR64 rice, easy to cook",
        "image_file": "ir64_boiled.png"
    },
    {
        "name": "Brown Rice Organic",
        "price": 450,
        "stock": 40,
        "description": "100% organic brown rice, high in fiber",
        "image_file": "brown_rice.png"
    },
    {
        "name": "Steam Rice Premium",
        "price": 380,
        "stock": 70,
        "description": "Premium steam rice with nutritious properties",
        "image_file": "steam_rice.png"
    },
]

# Clear existing products
product.objects.all().delete()
print("🗑️  Cleared existing products")

# Add rice products with images
added = 0
for rice in rice_products:
    image_path = os.path.join(IMAGES_FOLDER, rice['image_file'])
    
    # Check if image exists
    if not os.path.exists(image_path):
        print(f"⚠️  Image not found: {image_path}")
        print(f"   Skipping: {rice['name']}")
        continue
    
    # Read image file
    with open(image_path, 'rb') as img_file:
        p = product(
            name=rice['name'],
            price=rice['price'],
            stock=rice['stock'],
            description=rice['description'],
        )
        # Save image to ImageField
        p.image.save(rice['image_file'], ContentFile(img_file.read()))
        p.save()
        print(f"✅ Added: {rice['name']}")
        added += 1

print(f"\n✅ Total products added: {added}")
print(f"📍 Visit: http://127.0.0.1:8000/products/")
