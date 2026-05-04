#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'aura_farms.settings')
django.setup()

from products.models import product

# Rice products with static image paths
rice_products = [
    {
        "name": "Sona Masoori Premium",
        "price": 300,
        "stock": 100,
        "description": "Premium quality Sona Masoori rice with excellent aroma and taste",
        "image": "images/sona_masoori.png"
    },
    {
        "name": "Sona Masoori Gold",
        "price": 350,
        "stock": 80,
        "description": "Gold grade Sona Masoori rice, premium select",
        "image": "images/sona_masoori.png"
    },
    {
        "name": "Basmati Classic",
        "price": 500,
        "stock": 60,
        "description": "Classic Basmati rice with long grains and fragrance",
        "image": "images/basmati_classic.png"
    },
    {
        "name": "Basmati Premium",
        "price": 600,
        "stock": 50,
        "description": "Premium Basmati rice, finest quality available",
        "image": "images/basmati_classic.png"
    },
    {
        "name": "HMT Kolam",
        "price": 320,
        "stock": 90,
        "description": "High quality HMT Kolam rice for daily use",
        "image": "images/hmt_kolam.png"
    },
    {
        "name": "Kolam Bullet",
        "price": 340,
        "stock": 75,
        "description": "Premium Kolam Bullet variety rice",
        "image": "images/kolam_bullet.png"
    },
    {
        "name": "IR64 Raw",
        "price": 280,
        "stock": 110,
        "description": "Raw IR64 rice variety, economical choice",
        "image": "images/ir64_raw.png"
    },
    {
        "name": "IR64 Boiled",
        "price": 300,
        "stock": 95,
        "description": "Boiled IR64 rice, easy to cook",
        "image": "images/ir64_boiled.png"
    },
    {
        "name": "Brown Rice Organic",
        "price": 450,
        "stock": 40,
        "description": "100% organic brown rice, high in fiber",
        "image": "images/brown_rice.png"
    },
    {
        "name": "Steam Rice Premium",
        "price": 380,
        "stock": 70,
        "description": "Premium steam rice with nutritious properties",
        "image": "images/steam_rice.png"
    },
]

# Clear existing products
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
    print(f"✅ Added: {rice['name']} - Image: {rice['image']}")

print(f"\n✅ Total products added: {product.objects.count()}")
