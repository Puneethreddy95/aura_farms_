#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'aura_farms.settings')
django.setup()

from products.models import product

# Rice products with images
rice_products = [
    {
        "name": "Sona Masoori Premium",
        "price": 300,
        "stock": 100,
        "description": "Premium quality Sona Masoori rice with excellent aroma and taste",
        "image": "https://images.unsplash.com/photo-1540189549336-e6e99c3679fe?w=300&h=200&fit=crop"
    },
    {
        "name": "Sona Masoori Gold",
        "price": 350,
        "stock": 80,
        "description": "Gold grade Sona Masoori rice, premium select",
        "image": "https://images.unsplash.com/photo-1596040241969-a82e5b70a630?w=300&h=200&fit=crop"
    },
    {
        "name": "Basmati Classic",
        "price": 500,
        "stock": 60,
        "description": "Classic Basmati rice with long grains and fragrance",
        "image": "https://images.unsplash.com/photo-1540189549336-e6e99c3679fe?w=300&h=200&fit=crop"
    },
    {
        "name": "Basmati Premium",
        "price": 600,
        "stock": 50,
        "description": "Premium Basmati rice, finest quality available",
        "image": "https://images.unsplash.com/photo-1596040241969-a82e5b70a630?w=300&h=200&fit=crop"
    },
    {
        "name": "HMT Kolam",
        "price": 320,
        "stock": 90,
        "description": "High quality HMT Kolam rice for daily use",
        "image": "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=300&h=200&fit=crop"
    },
    {
        "name": "Kolam Bullet",
        "price": 340,
        "stock": 75,
        "description": "Premium Kolam Bullet variety rice",
        "image": "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=300&h=200&fit=crop"
    },
    {
        "name": "IR64 Raw",
        "price": 280,
        "stock": 110,
        "description": "Raw IR64 rice variety, economical choice",
        "image": "https://images.unsplash.com/photo-1478749518022-6c76a6d2c3e1?w=300&h=200&fit=crop"
    },
    {
        "name": "IR64 Boiled",
        "price": 300,
        "stock": 95,
        "description": "Boiled IR64 rice, easy to cook",
        "image": "https://images.unsplash.com/photo-1478749518022-6c76a6d2c3e1?w=300&h=200&fit=crop"
    },
    {
        "name": "Brown Rice Organic",
        "price": 450,
        "stock": 40,
        "description": "100% organic brown rice, high in fiber",
        "image": "https://images.unsplash.com/photo-1546069901-ba9599a7e63c?w=300&h=200&fit=crop"
    },
    {
        "name": "Steam Rice Premium",
        "price": 380,
        "stock": 70,
        "description": "Premium steam rice with nutritious properties",
        "image": "https://images.unsplash.com/photo-1596040241969-a82e5b70a630?w=300&h=200&fit=crop"
    },
]

# Clear existing products to avoid duplicates
product.objects.all().delete()

# Add rice products
for rice in rice_products:
    p = product(
        name=rice['name'],
        price=rice['price'],
        stock=rice['stock'],
        description=rice['description'],
        image=rice['image']
    )
    p.save()
    print(f"✅ Added: {rice['name']}")

print(f"\n✅ Total products added: {product.objects.count()}")
