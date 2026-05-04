#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'aura_farms.settings')
django.setup()

from products.models import product

# Update products to use generated rice bag images
updates = [
    ("Sona Masoori Premium", "images/sona_masoori.png"),
    ("Sona Masoori Gold", "images/sona_masoori_gold.png"),
    ("Basmati Classic", "images/basmati_classic.png"),
    ("Basmati Premium", "images/basmati_premium.png"),
    ("HMT Kolam", "images/hmt_kolam.png"),
    ("Kolam Bullet", "images/kolam_bullet.png"),
    ("IR64 Raw", "images/ir64_raw.png"),
    ("IR64 Boiled", "images/ir64_boiled.png"),
    ("Brown Rice Organic", "images/brown_rice.png"),
    ("Steam Rice Premium", "images/steam_rice.png"),
]

print("📝 Updating products with generated rice bag images...")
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
print("✅ All products updated with professional rice bag images!")
print("🚀 Visit: http://127.0.0.1:8000/products/")
print("=" * 60)
