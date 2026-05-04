#!/usr/bin/env python
"""
Generate professional rice bag images for Aura Farms
Creates beautiful product labels similar to the uploaded image
"""

from PIL import Image, ImageDraw, ImageFont
import os

# Create images directory if not exists
IMAGES_DIR = r"C:\Users\reddy\aura_farms\static\images"
os.makedirs(IMAGES_DIR, exist_ok=True)

# Rice products with their specifications
rice_products = [
    {
        "name": "Sona Masoori Premium",
        "filename": "sona_masoori.png",
        "color_main": "#D4AF37",  # Gold
        "color_accent": "#8B7500",  # Dark gold
        "color_text": "#1a5f1a",  # Dark green
        "description": "Premium Quality",
        "subtitle": "AROMATIC • PURE • NATURAL"
    },
    {
        "name": "Sona Masoori Gold",
        "filename": "sona_masoori_gold.png",
        "color_main": "#FFD700",  # Bright gold
        "color_accent": "#DAA520",  # Goldenrod
        "color_text": "#1a5f1a",  # Dark green
        "description": "Gold Grade",
        "subtitle": "AROMATIC • PURE • NATURAL"
    },
    {
        "name": "Basmati Classic",
        "filename": "basmati_classic.png",
        "color_main": "#C0A080",  # Tan
        "color_accent": "#8B6914",  # Dark tan
        "color_text": "#1a3a1a",  # Deep green
        "description": "Classic Selection",
        "subtitle": "LONG GRAIN • FRAGRANT • PREMIUM"
    },
    {
        "name": "Basmati Premium",
        "filename": "basmati_premium.png",
        "color_main": "#E8D4B0",  # Light tan
        "color_accent": "#A0826D",  # Medium tan
        "color_text": "#1a1a4a",  # Navy
        "description": "Premium Select",
        "subtitle": "LONG GRAIN • FRAGRANT • FINEST"
    },
    {
        "name": "HMT Kolam",
        "filename": "hmt_kolam.png",
        "color_main": "#8B6914",  # Brown
        "color_accent": "#654321",  # Dark brown
        "color_text": "#FFFFFF",  # White
        "description": "Premium Quality",
        "subtitle": "PURE • NUTRITIOUS • NATURAL"
    },
    {
        "name": "Kolam Bullet",
        "filename": "kolam_bullet.png",
        "color_main": "#A0522D",  # Sienna
        "color_accent": "#8B4513",  # Saddle brown
        "color_text": "#FFFFFF",  # White
        "description": "Bullet Variety",
        "subtitle": "PURE • PREMIUM • NATURAL"
    },
    {
        "name": "IR64 Raw",
        "filename": "ir64_raw.png",
        "color_main": "#D2B48C",  # Tan
        "color_accent": "#8B7355",  # Brown
        "color_text": "#1a1a1a",  # Black
        "description": "Raw Rice",
        "subtitle": "ECONOMICAL • PURE • QUALITY"
    },
    {
        "name": "IR64 Boiled",
        "filename": "ir64_boiled.png",
        "color_main": "#CD853F",  # Peru
        "color_accent": "#8B4513",  # Brown
        "color_text": "#FFFFFF",  # White
        "description": "Boiled Rice",
        "subtitle": "EASY TO COOK • NUTRITIOUS • PURE"
    },
    {
        "name": "Brown Rice Organic",
        "filename": "brown_rice.png",
        "color_main": "#8B5A2B",  # Brown
        "color_accent": "#654321",  # Dark brown
        "color_text": "#FFFFFF",  # White
        "description": "Organic Brown",
        "subtitle": "100% ORGANIC • HIGH FIBER • NATURAL"
    },
    {
        "name": "Steam Rice Premium",
        "filename": "steam_rice.png",
        "color_main": "#B8860B",  # Dark goldenrod
        "color_accent": "#8B6914",  # Darker
        "color_text": "#FFFFFF",  # White
        "description": "Steam Premium",
        "subtitle": "STEAMED • NUTRITIOUS • PREMIUM"
    }
]

def hex_to_rgb(hex_color):
    """Convert hex color to RGB tuple"""
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

def create_rice_bag_image(product_info):
    """Create a professional rice bag image"""
    
    # Image dimensions (300x400 pixels - typical product image)
    width, height = 300, 400
    
    # Create new image with white background
    img = Image.new('RGB', (width, height), 'white')
    draw = ImageDraw.Draw(img)
    
    # Convert hex colors to RGB
    main_color = hex_to_rgb(product_info['color_main'])
    accent_color = hex_to_rgb(product_info['color_accent'])
    text_color = hex_to_rgb(product_info['color_text'])
    
    # Draw gradient-like top section (main color)
    for i in range(height // 3):
        color = tuple(int(c * (1 - i * 0.15 / (height // 3))) for c in main_color)
        draw.line([(0, i), (width, i)], fill=color)
    
    # Draw middle section (accent color)
    for i in range(height // 3, 2 * height // 3):
        draw.rectangle([(0, i), (width, i)], fill=accent_color)
    
    # Draw bottom section (light color)
    for i in range(2 * height // 3, height):
        color = tuple(int(c * 0.9) for c in main_color)
        draw.line([(0, i), (width, i)], fill=color)
    
    # Draw decorative borders
    draw.rectangle([(10, 10), (width-10, height-10)], outline=accent_color, width=3)
    draw.rectangle([(5, 5), (width-5, height-5)], outline=text_color, width=1)
    
    # Try to use a nice font, fallback to default
    try:
        title_font = ImageFont.truetype("arial.ttf", 24)
        brand_font = ImageFont.truetype("arial.ttf", 28)
        small_font = ImageFont.truetype("arial.ttf", 12)
        tiny_font = ImageFont.truetype("arial.ttf", 10)
    except:
        title_font = ImageFont.load_default()
        brand_font = ImageFont.load_default()
        small_font = ImageFont.load_default()
        tiny_font = ImageFont.load_default()
    
    # Draw brand name "AURA FARMS"
    brand_text = "AURA"
    bbox = draw.textbbox((0, 0), brand_text, font=brand_font)
    brand_width = bbox[2] - bbox[0]
    draw.text(((width - brand_width) // 2, 20), brand_text, fill='white', font=brand_font)
    
    farms_text = "FARMS"
    bbox = draw.textbbox((0, 0), farms_text, font=brand_font)
    farms_width = bbox[2] - bbox[0]
    draw.text(((width - farms_width) // 2, 50), farms_text, fill='white', font=brand_font)
    
    # Draw quality badge
    draw.text((20, 90), "PREMIUM", fill='gold' if 'gold' in product_info['color_main'].lower() else 'white', font=small_font)
    
    # Draw product name
    product_name = product_info['name'].split()[0:2]
    product_name_str = ' '.join(product_name)
    
    bbox = draw.textbbox((0, 0), product_name_str, font=title_font)
    name_width = bbox[2] - bbox[0]
    draw.text(((width - name_width) // 2, 130), product_name_str, fill=text_color, font=title_font)
    
    # Draw rice type
    rice_type = ' '.join(product_info['name'].split()[2:]) if len(product_info['name'].split()) > 2 else "RICE"
    bbox = draw.textbbox((0, 0), rice_type, font=small_font)
    rice_width = bbox[2] - bbox[0]
    draw.text(((width - rice_width) // 2, 160), rice_type, fill=accent_color, font=small_font)
    
    # Draw separator line
    draw.line([(30, 180), (width-30, 180)], fill=accent_color, width=2)
    
    # Draw subtitle
    subtitle = product_info['subtitle']
    bbox = draw.textbbox((0, 0), subtitle, font=tiny_font)
    subtitle_width = bbox[2] - bbox[0]
    draw.text(((width - subtitle_width) // 2, 195), subtitle, fill=text_color, font=tiny_font)
    
    # Draw size
    draw.text((20, height - 60), "25 KG", fill=accent_color, font=brand_font)
    
    # Draw quality marks
    quality_marks = ["100% NATURAL", "PURE", "QUALITY", "BEST CHOICE"]
    mark_y = height - 40
    mark_x = 25
    for mark in quality_marks:
        draw.text((mark_x, mark_y), "✓", fill='green', font=small_font)
        draw.text((mark_x + 20, mark_y), mark, fill=text_color, font=tiny_font)
        mark_x += 70
    
    return img

print("🎨 Generating Professional Rice Bag Images...")
print("=" * 70)

# Generate images for all products
for product in rice_products:
    try:
        print(f"🖼️  Creating: {product['name']}")
        
        # Create image
        img = create_rice_bag_image(product)
        
        # Save image
        filepath = os.path.join(IMAGES_DIR, product['filename'])
        img.save(filepath, 'PNG')
        print(f"   ✅ Saved: {product['filename']}")
        
    except Exception as e:
        print(f"   ❌ Error: {str(e)}")

print("\n" + "=" * 70)
print(f"✅ Successfully created {len(rice_products)} professional rice bag images!")
print(f"📁 Location: {IMAGES_DIR}")
print("🚀 Images are ready to display on your website!")
print("=" * 70)
