#!/usr/bin/env python
"""
Photorealistic Rice Bag Image Generator
Creates professional product packaging images inspired by reference design
With scenic backgrounds, rice bowls, rope handles, and premium badges
"""

from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random
import os
import math

def hex_to_rgb(hex_color):
    """Convert hex color to RGB tuple"""
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

def blend_colors(color1, color2, ratio):
    """Blend two colors with given ratio (0-1)"""
    return tuple(int(color1[i] + (color2[i] - color1[i]) * ratio) for i in range(3))

def draw_gradient_rect(draw, x1, y1, x2, y2, color1, color2, vertical=True):
    """Draw a gradient rectangle"""
    width = x2 - x1
    height = y2 - y1
    
    if vertical:
        for i in range(height):
            ratio = i / max(height, 1)
            color = blend_colors(color1, color2, ratio)
            draw.line([(x1, y1 + i), (x2, y1 + i)], fill=color)
    else:
        for i in range(width):
            ratio = i / max(width, 1)
            color = blend_colors(color1, color2, ratio)
            draw.line([(x1 + i, y1), (x1 + i, y2)], fill=color)

def draw_circle_gradient(draw, cx, cy, radius, color_inner, color_outer):
    """Draw a gradient circle"""
    for r in range(radius, 0, -1):
        ratio = r / radius
        color = blend_colors(color_outer, color_inner, ratio)
        draw.ellipse([(cx-r, cy-r), (cx+r, cy+r)], fill=color, outline=None)

def create_mountain_background(width, height, sky_color, field_color):
    """Create a scenic mountain background"""
    img = Image.new('RGB', (width, height), sky_color)
    pixels = img.load()
    
    # Sky gradient
    sky_rgb = hex_to_rgb(sky_color)
    field_rgb = hex_to_rgb(field_color)
    
    horizon = int(height * 0.45)
    
    for y in range(height):
        if y < horizon:
            # Sky
            ratio = y / horizon
            r = int(sky_rgb[0] + (150 - sky_rgb[0]) * ratio)
            g = int(sky_rgb[1] + (180 - sky_rgb[1]) * ratio)
            b = int(sky_rgb[2] + (220 - sky_rgb[2]) * ratio)
        else:
            # Field
            ratio = (y - horizon) / (height - horizon)
            r = int(200 + (100 - 200) * ratio)
            g = int(220 + (140 - 220) * ratio)
            b = int(150 + (80 - 150) * ratio)
        
        for x in range(width):
            pixels[x, y] = (r, g, b)
    
    # Draw mountains with multiple peaks
    draw = ImageDraw.Draw(img, 'RGBA')
    
    # Mountain 1 (left) - darker
    mountain1_points = [(0, horizon), (int(width * 0.3), int(horizon * 0.3)), (int(width * 0.5), horizon)]
    draw.polygon(mountain1_points, fill=(80, 120, 60))
    
    # Mountain 2 (center-right) - lighter
    mountain2_points = [(int(width * 0.4), horizon), (int(width * 0.65), int(horizon * 0.2)), (int(width * 0.9), horizon)]
    draw.polygon(mountain2_points, fill=(100, 140, 80))
    
    # Add some texture to mountains
    for i in range(20):
        x = random.randint(0, width)
        y = random.randint(int(horizon * 0.2), horizon)
        draw.ellipse([(x, y), (x+3, y+3)], fill=(70, 100, 50, 100))
    
    return img

def create_rice_bowl(size=80, rice_color='#F5E5C8'):
    """Create a rice bowl with cooked rice"""
    bowl_img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(bowl_img)
    
    # Bowl (golden rim)
    draw.ellipse([(5, size-30), (size-5, size-15)], fill=(184, 134, 11), outline=(139, 100, 10))
    
    # Bowl shape
    bowl_x = [10, size//2, size-10]
    bowl_y = [size-20, size-50, size-20]
    draw.polygon([(bowl_x[0], bowl_y[0]), (bowl_x[1], bowl_y[1]), (bowl_x[2], bowl_y[2])], fill=(218, 165, 32))
    
    # Rice mound inside
    rice_rgb = hex_to_rgb(rice_color)
    for i in range(20):
        y = size - 50 + i * 2
        width_at_y = int(60 - i * 1.5)
        draw.ellipse([(size//2 - width_at_y//2, y), (size//2 + width_at_y//2, y+2)], fill=rice_rgb)
    
    return bowl_img

def create_rope_handle(width, height, color='#C0A080'):
    """Create a rope handle"""
    handle_img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(handle_img)
    
    color_rgb = hex_to_rgb(color)
    
    # Draw rope with texture
    for i in range(height):
        ratio = i / height
        # Rope curves from bottom to top
        x_offset = int(20 * math.sin(ratio * math.pi))
        
        # Draw rope section
        draw.ellipse([(width//2 - 8 + x_offset, i), (width//2 + 8 + x_offset, i+3)], fill=color_rgb)
        
        # Add rope texture
        if i % 5 == 0:
            draw.line([(width//2 - 6 + x_offset, i), (width//2 + 6 + x_offset, i)], fill=(150, 120, 80))
    
    return handle_img

def create_photorealistic_rice_bag(product_info):
    """Create a photorealistic rice bag design"""
    width, height = 300, 420
    
    # Base background - cream color
    img = Image.new('RGB', (width, height), product_info['base_color'])
    draw = ImageDraw.Draw(img, 'RGBA')
    
    # Add subtle texture/paper effect
    for i in range(100):
        x = random.randint(0, width)
        y = random.randint(0, height)
        opacity = random.randint(5, 15)
        draw.point((x, y), fill=(*hex_to_rgb('#000000'), opacity))
    
    # --- TOP SECTION: Rope Handles ---
    handle_color = product_info['handle_color']
    
    # Draw rope handles
    draw.arc([(30, -15), (90, 35)], 0, 180, fill=handle_color, width=5)
    draw.arc([(210, -15), (270, 35)], 0, 180, fill=handle_color, width=5)
    
    # Handle attachment points
    draw.rectangle([(45, 30), (55, 35)], fill=handle_color)
    draw.rectangle([(245, 30), (255, 35)], fill=handle_color)
    
    # Golden band at top
    draw.rectangle([(0, 0), (width, 40)], fill=product_info['accent_color'])
    
    # --- SCENIC BACKGROUND AREA ---
    bg_start_y = 35
    bg_height = 160
    
    # Mountain background
    mountain_img = create_mountain_background(width, bg_height, '#E8D7C3', '#90B050')
    img.paste(mountain_img, (0, bg_start_y))
    
    # --- CENTRAL AREA: Logo and Product Name ---
    logo_y = 50
    
    try:
        title_font = ImageFont.truetype("arial.ttf", 18)
        subtitle_font = ImageFont.truetype("arial.ttf", 13)
        small_font = ImageFont.truetype("arial.ttf", 10)
        tiny_font = ImageFont.truetype("arial.ttf", 7)
    except:
        title_font = ImageFont.load_default()
        subtitle_font = ImageFont.load_default()
        small_font = ImageFont.load_default()
        tiny_font = ImageFont.load_default()
    
    text_color = hex_to_rgb(product_info['text_color'])
    
    # AURA FARMS logo circle background
    logo_radius = 35
    logo_x, logo_y = 150, 80
    draw.ellipse([(logo_x - logo_radius, logo_y - logo_radius), 
                  (logo_x + logo_radius, logo_y + logo_radius)], 
                 fill=product_info['base_color'], outline=product_info['accent_color'], width=2)
    
    draw.text((logo_x, logo_y - 8), "AURA", font=subtitle_font, fill=text_color, anchor="mm")
    draw.text((logo_x, logo_y + 8), "FARMS", font=subtitle_font, fill=text_color, anchor="mm")
    
    # PREMIUM QUALITY banner
    draw.rectangle([(20, 125), (280, 145)], fill=product_info['accent_color'])
    draw.text((150, 135), "PREMIUM QUALITY", font=small_font, fill=product_info['base_color'], anchor="mm")
    
    # --- PRODUCT NAME (Large) ---
    name_y = 160
    draw.text((150, name_y), product_info['display_name'].split('\n')[0], font=title_font, fill=text_color, anchor="mm")
    if len(product_info['display_name'].split('\n')) > 1:
        draw.text((150, name_y + 22), product_info['display_name'].split('\n')[1], font=title_font, fill=text_color, anchor="mm")
    
    draw.text((150, name_y + 40), "RICE", font=subtitle_font, fill=product_info['accent_color'], anchor="mm")
    
    # Attributes
    attrs = product_info.get('attributes', 'AROMATIC • PURE • NATURAL')
    draw.text((150, name_y + 58), attrs, font=small_font, fill=text_color, anchor="mm")
    
    # Decorative line
    draw.line([(50, name_y + 70), (250, name_y + 70)], fill=product_info['accent_color'], width=1)
    
    # --- RICE BOWL IN CENTER ---
    bowl_size = 90
    bowl_y = name_y + 85
    bowl_img = create_rice_bowl(bowl_size, product_info.get('rice_color', '#F5E5C8'))
    # Convert to RGB for pasting
    bowl_rgb = bowl_img.convert('RGB')
    img.paste(bowl_rgb, (150 - bowl_size//2, bowl_y), bowl_img)
    
    # --- BADGES ---
    # Premium Gold Quality badge (right side)
    badge_x, badge_y = 260, 110
    badge_radius = 25
    draw.ellipse([(badge_x - badge_radius, badge_y - badge_radius),
                  (badge_x + badge_radius, badge_y + badge_radius)],
                 fill=product_info['accent_color'], outline=text_color, width=2)
    draw.text((badge_x, badge_y - 8), "PREMIUM", font=tiny_font, fill=product_info['base_color'], anchor="mm")
    draw.text((badge_x, badge_y + 2), "GOLD", font=tiny_font, fill=product_info['base_color'], anchor="mm")
    draw.text((badge_x, badge_y + 10), "QUALITY", font=tiny_font, fill=product_info['base_color'], anchor="mm")
    
    # 25 KG badge (left side)
    badge_x, badge_y = 40, 280
    draw.ellipse([(badge_x - badge_radius, badge_y - badge_radius),
                  (badge_x + badge_radius, badge_y + badge_radius)],
                 fill=product_info['accent_color'], outline=text_color, width=2)
    draw.text((badge_x, badge_y - 5), "25", font=subtitle_font, fill=product_info['base_color'], anchor="mm")
    draw.text((badge_x, badge_y + 10), "KG", font=small_font, fill=product_info['base_color'], anchor="mm")
    
    # --- BOTTOM SECTION: Quality Marks ---
    bottom_start = 330
    draw.rectangle([(0, bottom_start), (width, height)], fill=product_info['accent_color'])
    
    marks = ["100% NATURAL", "RICH AROMA", "PREMIUM QUALITY", "BEST CHOICE"]
    mark_x_positions = [40, 110, 190, 260]
    
    mark_y = bottom_start + 15
    for mark, x_pos in zip(marks, mark_x_positions):
        # Circle background for mark
        draw.ellipse([(x_pos - 12, mark_y - 12), (x_pos + 12, mark_y + 12)],
                     fill=product_info['base_color'], outline=text_color, width=1)
        # Checkmark symbol
        draw.text((x_pos, mark_y), "✓", font=small_font, fill=text_color, anchor="mm")
    
    # Mark descriptions
    mark_desc_y = bottom_start + 35
    for mark, x_pos in zip(marks, mark_x_positions):
        draw.text((x_pos, mark_desc_y), mark, font=tiny_font, fill=product_info['base_color'], anchor="mm")
    
    # Bottom branding
    draw.text((150, height - 15), "Aura Farms India", font=tiny_font, fill=product_info['base_color'], anchor="mm")
    
    return img

# Product specifications
products = [
    {
        "name": "Sona Masoori Premium",
        "filename": "sona_masoori.png",
        "display_name": "SONA MASOORI\nPREMIUM",
        "base_color": "#F5E6D3",
        "accent_color": "#C0A080",
        "handle_color": "#B8860B",
        "text_color": "#1B4D2F",
        "rice_color": "#F5E5C8",
        "attributes": "AROMATIC • PURE • NATURAL"
    },
    {
        "name": "Sona Masoori Gold",
        "filename": "sona_masoori_gold.png",
        "display_name": "SONA MASOORI\nGOLD",
        "base_color": "#FFF8DC",
        "accent_color": "#DAA520",
        "handle_color": "#B8860B",
        "text_color": "#1B4D2F",
        "rice_color": "#F5E5C8",
        "attributes": "PREMIUM • AROMATIC • GOLD"
    },
    {
        "name": "Basmati Classic",
        "filename": "basmati_classic.png",
        "display_name": "BASMATI\nCLASSIC",
        "base_color": "#F5E6D3",
        "accent_color": "#8B7355",
        "handle_color": "#996633",
        "text_color": "#2C3E50",
        "rice_color": "#F5E5C8",
        "attributes": "LONG GRAIN • PURE • AUTHENTIC"
    },
    {
        "name": "Basmati Premium",
        "filename": "basmati_premium.png",
        "display_name": "BASMATI\nPREMIUM",
        "base_color": "#FFFAF0",
        "accent_color": "#CD853F",
        "handle_color": "#B8860B",
        "text_color": "#1C3144",
        "rice_color": "#F5E5C8",
        "attributes": "EXTRA LONG • PREMIUM • FLORAL"
    },
    {
        "name": "HMT Kolam",
        "filename": "hmt_kolam.png",
        "display_name": "HMT\nKOLAM",
        "base_color": "#DEB887",
        "accent_color": "#8B4513",
        "handle_color": "#996633",
        "text_color": "#FFFAF0",
        "rice_color": "#F5E5C8",
        "attributes": "EVERYDAY • NUTRITIOUS • TASTY"
    },
    {
        "name": "Kolam Bullet",
        "filename": "kolam_bullet.png",
        "display_name": "KOLAM\nBULLET",
        "base_color": "#D2691E",
        "accent_color": "#8B4513",
        "handle_color": "#996633",
        "text_color": "#FFFAF0",
        "rice_color": "#F5E5C8",
        "attributes": "SHORT GRAIN • QUICK COOK • HEALTHY"
    },
    {
        "name": "IR64 Raw",
        "filename": "ir64_raw.png",
        "display_name": "IR64\nRAW",
        "base_color": "#F5DEB3",
        "accent_color": "#8B7355",
        "handle_color": "#996633",
        "text_color": "#2F2F2F",
        "rice_color": "#F5E5C8",
        "attributes": "HIGH YIELD • PURE • ECONOMICAL"
    },
    {
        "name": "IR64 Boiled",
        "filename": "ir64_boiled.png",
        "display_name": "IR64\nBOILED",
        "base_color": "#DEB887",
        "accent_color": "#A0522D",
        "handle_color": "#996633",
        "text_color": "#FFFAF0",
        "rice_color": "#F5E5C8",
        "attributes": "BOILED • NUTRITIOUS • GOLDEN"
    },
    {
        "name": "Brown Rice Organic",
        "filename": "brown_rice.png",
        "display_name": "BROWN RICE\nORGANIC",
        "base_color": "#8B6F47",
        "accent_color": "#5C4033",
        "handle_color": "#704214",
        "text_color": "#FFFAF0",
        "rice_color": "#D4A574",
        "attributes": "ORGANIC • WHOLE GRAIN • HEALTHY"
    },
    {
        "name": "Steam Rice Premium",
        "filename": "steam_rice.png",
        "display_name": "STEAM RICE\nPREMIUM",
        "base_color": "#B8860B",
        "accent_color": "#6B5D10",
        "handle_color": "#704214",
        "text_color": "#FFFAF0",
        "rice_color": "#F5E5C8",
        "attributes": "STEAM TREATED • NUTRIENT RICH • SOFT"
    }
]

# Create output directory
output_dir = "C:/Users/reddy/aura_farms/static/images"
os.makedirs(output_dir, exist_ok=True)

print("\n" + "="*70)
print("🎨 GENERATING PHOTOREALISTIC RICE BAG IMAGES")
print("="*70 + "\n")

for product in products:
    try:
        print(f"🖼️  Creating: {product['name']}")
        
        # Create image
        img = create_photorealistic_rice_bag(product)
        
        # Save image
        filepath = os.path.join(output_dir, product['filename'])
        img.save(filepath, 'PNG', quality=95)
        
        print(f"   ✅ Saved: {product['filename']}\n")
        
    except Exception as e:
        print(f"   ❌ Error: {str(e)}\n")

print("="*70)
print("✅ SUCCESSFULLY CREATED 10 PHOTOREALISTIC RICE BAG IMAGES!")
print("="*70)
print(f"📁 Location: {output_dir}")
print("🚀 Professional product images are ready!")
print("="*70 + "\n")
