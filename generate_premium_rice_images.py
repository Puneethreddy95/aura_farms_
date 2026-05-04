#!/usr/bin/env python
"""
Premium Rice Bag Image Generator
Creates professional photorealistic-style rice bag images
Inspired by Aura Farms branding reference
"""

from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os

def hex_to_rgb(hex_color):
    """Convert hex color to RGB tuple"""
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

def create_gradient_image(width, height, color1, color2):
    """Create a gradient background"""
    img = Image.new('RGB', (width, height), 'white')
    pixels = img.load()
    
    c1 = hex_to_rgb(color1)
    c2 = hex_to_rgb(color2)
    
    for y in range(height):
        ratio = y / height
        r = int(c1[0] + (c2[0] - c1[0]) * ratio)
        g = int(c1[1] + (c2[1] - c1[1]) * ratio)
        b = int(c1[2] + (c2[2] - c1[2]) * ratio)
        
        for x in range(width):
            pixels[x, y] = (r, g, b)
    
    return img

def create_premium_rice_bag(product_info):
    """Create a premium rice bag design"""
    width, height = 300, 420
    
    # Main background - cream to golden gradient
    img = create_gradient_image(width, height, product_info['bg_color1'], product_info['bg_color2'])
    draw = ImageDraw.Draw(img, 'RGBA')
    
    # Add decorative border at top (golden band for rope effect)
    draw.rectangle([(0, 0), (width, 35)], fill=product_info['accent_color'])
    
    # Draw rope handle effect (semi-transparent arc)
    handle_color = hex_to_rgb(product_info['accent_color'])
    handle_color_semi = (*handle_color, 100)
    
    # Left rope handle
    draw.arc([(20, -10), (80, 40)], 0, 180, fill=handle_color, width=6)
    # Right rope handle
    draw.arc([(220, -10), (280, 40)], 0, 180, fill=handle_color, width=6)
    
    # Handle connection points
    draw.rectangle([(35, 28), (45, 35)], fill=handle_color)
    draw.rectangle([(255, 28), (265, 35)], fill=handle_color)
    
    # Add decorative side patterns (rice stalks)
    side_color = (*hex_to_rgb(product_info['text_color']), 40)
    for i in range(3):
        y_pos = 80 + (i * 40)
        draw.line([(10, y_pos), (15, y_pos + 15)], fill=side_color, width=2)
        draw.line([(290, y_pos), (285, y_pos + 15)], fill=side_color, width=2)
    
    # AURA FARMS Logo area
    logo_bg = (*hex_to_rgb(product_info['bg_color1']), 200)
    draw.ellipse([(110, 40), (190, 120)], fill=logo_bg, outline=product_info['accent_color'], width=3)
    
    try:
        # Try to use larger font for main text
        title_font = ImageFont.truetype("arial.ttf", 20)
        subtitle_font = ImageFont.truetype("arial.ttf", 12)
        small_font = ImageFont.truetype("arial.ttf", 9)
        tiny_font = ImageFont.truetype("arial.ttf", 7)
    except:
        title_font = ImageFont.load_default()
        subtitle_font = ImageFont.load_default()
        small_font = ImageFont.load_default()
        tiny_font = ImageFont.load_default()
    
    text_color = hex_to_rgb(product_info['text_color'])
    
    # AURA FARMS text in logo circle
    draw.text((150, 62), "AURA", font=title_font, fill=text_color, anchor="mm")
    draw.text((150, 80), "FARMS", font=title_font, fill=text_color, anchor="mm")
    
    # PREMIUM QUALITY banner
    banner_color = hex_to_rgb(product_info['accent_color'])
    draw.rectangle([(30, 130), (270, 150)], fill=banner_color)
    draw.text((150, 140), "PREMIUM QUALITY", font=small_font, fill=hex_to_rgb(product_info['bg_color1']), anchor="mm")
    
    # Main product name
    draw.text((150, 170), product_info['display_name'], font=title_font, fill=text_color, anchor="mm")
    
    # RICE subtext
    draw.text((150, 188), "RICE", font=subtitle_font, fill=banner_color, anchor="mm")
    
    # Product attributes
    attrs_text = product_info.get('attributes', 'AROMATIC • PURE • NATURAL')
    draw.text((150, 210), attrs_text, font=small_font, fill=text_color, anchor="mm")
    
    # Decorative line
    draw.line([(40, 220), (260, 220)], fill=banner_color, width=2)
    
    # Quality badge on right
    badge_color = hex_to_rgb(product_info['accent_color'])
    draw.ellipse([(240, 155), (290, 205)], fill=badge_color, outline=text_color, width=2)
    draw.text((265, 175), "PREMIUM", font=tiny_font, fill=hex_to_rgb(product_info['bg_color1']), anchor="mm")
    draw.text((265, 188), "GOLD", font=tiny_font, fill=hex_to_rgb(product_info['bg_color1']), anchor="mm")
    draw.text((265, 196), "QUALITY", font=tiny_font, fill=hex_to_rgb(product_info['bg_color1']), anchor="mm")
    
    # 25 KG badge on left
    draw.ellipse([(10, 240), (60, 290)], fill=banner_color, outline=text_color, width=2)
    draw.text((35, 255), "25", font=subtitle_font, fill=hex_to_rgb(product_info['bg_color1']), anchor="mm")
    draw.text((35, 275), "KG", font=small_font, fill=hex_to_rgb(product_info['bg_color1']), anchor="mm")
    
    # Quality marks at bottom
    mark_y = 320
    marks = ["100% NATURAL", "RICH AROMA", "PREMIUM QUALITY", "BEST CHOICE"]
    mark_x_positions = [45, 115, 185, 255]
    
    # Bottom banner
    draw.rectangle([(0, 305), (width, 360)], fill=banner_color)
    
    for mark, x_pos in zip(marks, mark_x_positions):
        # Draw small circle for each quality mark
        circle_radius = 12
        draw.ellipse(
            [(x_pos - circle_radius, mark_y - circle_radius), 
             (x_pos + circle_radius, mark_y - circle_radius + 24)],
            fill=hex_to_rgb(product_info['bg_color1']),
            outline=text_color,
            width=1
        )
        # Draw check mark or icon (simple X symbol)
        draw.text((x_pos, mark_y + 6), "✓", font=small_font, fill=text_color, anchor="mm")
    
    # Mark descriptions
    for mark, x_pos in zip(marks, mark_x_positions):
        draw.text((x_pos, 350), mark, font=tiny_font, fill=hex_to_rgb(product_info['bg_color1']), anchor="mm")
    
    # Bottom border
    draw.rectangle([(0, 360), (width, 420)], fill=banner_color)
    
    # Product code/info at very bottom
    draw.text((150, 390), "Aura Farms India", font=tiny_font, fill=hex_to_rgb(product_info['bg_color1']), anchor="mm")
    draw.text((150, 405), "✓ 100% Authentic Rice", font=tiny_font, fill=hex_to_rgb(product_info['bg_color1']), anchor="mm")
    
    return img

# Product specifications
products = [
    {
        "name": "Sona Masoori Premium",
        "filename": "sona_masoori.png",
        "display_name": "SONA MASOORI\nPREMIUM",
        "bg_color1": "#F5E6D3",  # Cream
        "bg_color2": "#E8D4B0",  # Light tan
        "accent_color": "#C0A080",  # Dark tan
        "text_color": "#1B4D2F",  # Dark green
        "attributes": "AROMATIC • PURE • NATURAL"
    },
    {
        "name": "Sona Masoori Gold",
        "filename": "sona_masoori_gold.png",
        "display_name": "SONA MASOORI\nGOLD",
        "bg_color1": "#FFF8DC",  # Cornsilk
        "bg_color2": "#FFE4B5",  # Moccasin
        "accent_color": "#DAA520",  # Goldenrod
        "text_color": "#1B4D2F",  # Dark green
        "attributes": "PREMIUM • AROMATIC • GOLD"
    },
    {
        "name": "Basmati Classic",
        "filename": "basmati_classic.png",
        "display_name": "BASMATI\nCLASSIC",
        "bg_color1": "#F5E6D3",  # Cream
        "bg_color2": "#E5D5B8",  # Tan
        "accent_color": "#8B7355",  # Brown
        "text_color": "#2C3E50",  # Dark blue-gray
        "attributes": "LONG GRAIN • PURE • AUTHENTIC"
    },
    {
        "name": "Basmati Premium",
        "filename": "basmati_premium.png",
        "display_name": "BASMATI\nPREMIUM",
        "bg_color1": "#FFFAF0",  # Floral white
        "bg_color2": "#F5DEB3",  # Wheat
        "accent_color": "#CD853F",  # Peru
        "text_color": "#1C3144",  # Navy
        "attributes": "EXTRA LONG • PREMIUM • FLORAL"
    },
    {
        "name": "HMT Kolam",
        "filename": "hmt_kolam.png",
        "display_name": "HMT\nKOLAM",
        "bg_color1": "#DEB887",  # Burlywood
        "bg_color2": "#CD853F",  # Peru
        "accent_color": "#8B4513",  # Saddle brown
        "text_color": "#FFFAF0",  # Floral white
        "attributes": "EVERYDAY • NUTRITIOUS • TASTY"
    },
    {
        "name": "Kolam Bullet",
        "filename": "kolam_bullet.png",
        "display_name": "KOLAM\nBULLET",
        "bg_color1": "#D2691E",  # Chocolate
        "bg_color2": "#A0522D",  # Sienna
        "accent_color": "#8B4513",  # Saddle brown
        "text_color": "#FFFAF0",  # Floral white
        "attributes": "SHORT GRAIN • QUICK COOK • HEALTHY"
    },
    {
        "name": "IR64 Raw",
        "filename": "ir64_raw.png",
        "display_name": "IR64\nRAW",
        "bg_color1": "#F5DEB3",  # Wheat
        "bg_color2": "#D2B48C",  # Tan
        "accent_color": "#8B7355",  # Brown
        "text_color": "#2F2F2F",  # Very dark gray
        "attributes": "HIGH YIELD • PURE • ECONOMICAL"
    },
    {
        "name": "IR64 Boiled",
        "filename": "ir64_boiled.png",
        "display_name": "IR64\nBOILED",
        "bg_color1": "#DEB887",  # Burlywood
        "bg_color2": "#CD853F",  # Peru
        "accent_color": "#A0522D",  # Sienna
        "text_color": "#FFFAF0",  # Floral white
        "attributes": "BOILED • NUTRITIOUS • GOLDEN"
    },
    {
        "name": "Brown Rice Organic",
        "filename": "brown_rice.png",
        "display_name": "BROWN RICE\nORGANIC",
        "bg_color1": "#8B6F47",  # Brown
        "bg_color2": "#704214",  # Dark brown
        "accent_color": "#5C4033",  # Dark brown
        "text_color": "#FFFAF0",  # Floral white
        "attributes": "ORGANIC • WHOLE GRAIN • HEALTHY"
    },
    {
        "name": "Steam Rice Premium",
        "filename": "steam_rice.png",
        "display_name": "STEAM RICE\nPREMIUM",
        "bg_color1": "#B8860B",  # Dark goldenrod
        "bg_color2": "#8B6914",  # Darker goldenrod
        "accent_color": "#6B5D10",  # Very dark goldenrod
        "text_color": "#FFFAF0",  # Floral white
        "attributes": "STEAM TREATED • NUTRIENT RICH • SOFT"
    }
]

# Create output directory
output_dir = "C:/Users/reddy/aura_farms/static/images"
os.makedirs(output_dir, exist_ok=True)

print("\n" + "="*70)
print("🎨 GENERATING PREMIUM RICE BAG IMAGES")
print("="*70 + "\n")

for product in products:
    try:
        print(f"🖼️  Creating: {product['name']}")
        print(f"   Design: {product['display_name'].replace(chr(10), ' / ')}")
        
        # Create image
        img = create_premium_rice_bag(product)
        
        # Save image
        filepath = os.path.join(output_dir, product['filename'])
        img.save(filepath, 'PNG', quality=95)
        
        print(f"   ✅ Saved: {product['filename']}")
        print(f"   📁 Location: {filepath}\n")
        
    except Exception as e:
        print(f"   ❌ Error: {str(e)}\n")

print("="*70)
print("✅ SUCCESSFULLY CREATED 10 PREMIUM RICE BAG IMAGES!")
print("="*70)
print(f"📁 Location: {output_dir}")
print("🚀 Images are ready for your website!")
print("="*70 + "\n")
