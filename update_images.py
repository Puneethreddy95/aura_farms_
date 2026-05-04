"""Update product image_url fields to point to generated static images."""
import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'aura_farms.settings')
django.setup()

from products.models import Product

IMAGE_MAP = {
    'sona-masoori-premium': '/static/images/sona_masoori_premium.png',
    'sona-masoori-gold': '/static/images/sona_masoori_gold.png',
    'basmati-classic': '/static/images/basmati_classic.png',
    'basmati-premium': '/static/images/basmati_premium.png',
    'hmt-kolam': '/static/images/hmt_kolam.png',
    'kolam-bullet': '/static/images/kolam_bullet.png',
    'ir64-raw': '/static/images/ir64_raw.png',
    'ir64-boiled': '/static/images/ir64_boiled.png',
    'brown-rice-organic': '/static/images/brown_rice_organic.png',
    'steam-rice-premium': '/static/images/steam_rice_premium.png',
    'organic-whole-wheat': '/static/images/organic_whole_wheat.png',
    'pearl-millet-bajra': '/static/images/pearl_millet_bajra.png',
}

updated = 0
for slug, image_url in IMAGE_MAP.items():
    try:
        product = Product.objects.get(slug=slug)
        product.image_url = image_url
        product.save()
        updated += 1
        print(f'  OK: {product.name} -> {image_url}')
    except Product.DoesNotExist:
        print(f'  MISSING: Product with slug "{slug}" not found')

print(f'\nUpdated {updated} products with images!')
