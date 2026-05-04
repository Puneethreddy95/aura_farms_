#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'aura_farms.settings')
django.setup()

from products.models import product

# Update products to use local images instead of online URLs
updates = [
    ("Sona Masoori Premium", "images/sona_masoori.jpg"),
    ("Sona Masoori Gold", "images/sona_masoori.jpg"),
    ("Basmati Classic", "images/basmati_classic.jpg"),
    ("Basmati Premium", "images/basmati_classic.jpg"),
    ("HMT Kolam", "images/hmt_kolam.jpg"),
    ("Kolam Bullet", "images/kolam_bullet.jpg"),
    ("IR64 Raw", "images/ir64_raw.jpeg"),
    ("IR64 Boiled", "images/ir64_boiled.png"),
    ("Brown Rice Organic", "images/brown_rice.png"),
    ("Steam Rice Premium", "images/steam_rice.jpeg"),
]

print("📝 Updating products with local images...")
print("=" * 60)

for name, image_path in updates:
    try:
        p = product.objects.get(name=name)
        p.image = image_path
        p.save()
        print(f"✅ {name}")
        print(f"   → {image_path}")
    except product.DoesNotExist:
        print(f"❌ Product not found: {name}")

print("\n" + "=" * 60)
print("✅ All products updated with local images!")
print("🚀 Visit: http://127.0.0.1:8000/products/")
print("=" * 60)
