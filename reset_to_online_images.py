#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'aura_farms.settings')
django.setup()

from products.models import product

# Reset products to use online images from Unsplash
updates = [
    ("Sona Masoori Premium", "https://images.unsplash.com/photo-1540189549336-e6e99c3679fe?w=300&h=200&fit=crop"),
    ("Sona Masoori Gold", "https://images.unsplash.com/photo-1596040241969-a82e5b70a630?w=300&h=200&fit=crop"),
    ("Basmati Classic", "https://images.unsplash.com/photo-1540189549336-e6e99c3679fe?w=300&h=200&fit=crop"),
    ("Basmati Premium", "https://images.unsplash.com/photo-1596040241969-a82e5b70a630?w=300&h=200&fit=crop"),
    ("HMT Kolam", "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=300&h=200&fit=crop"),
    ("Kolam Bullet", "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=300&h=200&fit=crop"),
    ("IR64 Raw", "https://images.unsplash.com/photo-1478749518022-6c76a6d2c3e1?w=300&h=200&fit=crop"),
    ("IR64 Boiled", "https://images.unsplash.com/photo-1478749518022-6c76a6d2c3e1?w=300&h=200&fit=crop"),
    ("Brown Rice Organic", "https://images.unsplash.com/photo-1546069901-ba9599a7e63c?w=300&h=200&fit=crop"),
    ("Steam Rice Premium", "https://images.unsplash.com/photo-1596040241969-a82e5b70a630?w=300&h=200&fit=crop"),
]

print("🔄 Resetting products to use online images...")
print("=" * 60)

for name, image_url in updates:
    try:
        p = product.objects.get(name=name)
        p.image = image_url
        p.save()
        print(f"✅ {name}")
    except product.DoesNotExist:
        print(f"❌ Product not found: {name}")

print("\n" + "=" * 60)
print("✅ All products reset to use online images!")
print("🌐 Images from Unsplash - High quality rice photos")
print("🚀 Visit: http://127.0.0.1:8000/products/")
print("=" * 60)
