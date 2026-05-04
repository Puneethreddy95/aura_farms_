from django.core.management.base import BaseCommand
from products.models import Category, Product


class Command(BaseCommand):
    help = 'Seed database with initial categories and rice products'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding categories...')

        rice_cat, _ = Category.objects.get_or_create(
            slug='rice',
            defaults={
                'name': 'Rice',
                'description': 'Premium quality rice varieties direct from our farms.',
            }
        )

        grains_cat, _ = Category.objects.get_or_create(
            slug='grains-cereals',
            defaults={
                'name': 'Grains & Cereals',
                'description': 'Fresh organic grains and cereals.',
            }
        )

        vegetables_cat, _ = Category.objects.get_or_create(
            slug='vegetables',
            defaults={
                'name': 'Fresh Vegetables',
                'description': 'Seasonal farm-fresh vegetables.',
            }
        )

        self.stdout.write('Seeding rice products...')

        rice_products = [
            {
                'name': 'Sona Masoori Premium',
                'slug': 'sona-masoori-premium',
                'price': 150,
                'stock': 500,
                'description': 'Premium quality Sona Masoori rice. Light, aromatic and perfect for everyday cooking. Sourced directly from Telangana farms.',
                'is_featured': True,
            },
            {
                'name': 'Sona Masoori Gold',
                'slug': 'sona-masoori-gold',
                'price': 350,
                'stock': 300,
                'description': 'Gold grade Sona Masoori rice with superior aroma and taste. Ideal for special occasions and biryanis.',
                'is_featured': True,
            },
            {
                'name': 'Basmati Classic',
                'slug': 'basmati-classic',
                'price': 500,
                'stock': 200,
                'description': 'Long-grain classic Basmati rice with exceptional fragrance. Perfect for biryanis, pilafs, and special dishes.',
                'is_featured': True,
            },
            {
                'name': 'Basmati Premium',
                'slug': 'basmati-premium',
                'price': 140,
                'stock': 400,
                'description': 'Affordable premium Basmati rice. Great aroma and elongation after cooking.',
                'is_featured': False,
            },
            {
                'name': 'HMT Kolam',
                'slug': 'hmt-kolam',
                'price': 320,
                'stock': 250,
                'description': 'Traditional HMT Kolam variety. Perfect for making curd rice, pulao, and daily meals.',
                'is_featured': False,
            },
            {
                'name': 'Kolam Bullet',
                'slug': 'kolam-bullet',
                'price': 340,
                'stock': 300,
                'description': 'Short grain Kolam Bullet rice. Excellent for south Indian dishes and everyday cooking.',
                'is_featured': False,
            },
            {
                'name': 'IR64 Raw',
                'slug': 'ir64-raw',
                'price': 280,
                'stock': 400,
                'description': 'IR64 raw rice variety. Economical and nutritious choice for daily consumption.',
                'is_featured': False,
            },
            {
                'name': 'IR64 Boiled',
                'slug': 'ir64-boiled',
                'price': 300,
                'stock': 350,
                'description': 'Parboiled IR64 rice. Pre-processed for better nutrition retention and easy cooking.',
                'is_featured': False,
            },
            {
                'name': 'Brown Rice Organic',
                'slug': 'brown-rice-organic',
                'price': 450,
                'stock': 150,
                'description': 'Organic brown rice with all the bran intact. High in fiber, vitamins, and minerals. Perfect for health-conscious consumers.',
                'is_featured': True,
            },
            {
                'name': 'Steam Rice Premium',
                'slug': 'steam-rice-premium',
                'price': 380,
                'stock': 200,
                'description': 'Premium steamed rice. Processed using traditional methods for authentic taste and texture.',
                'is_featured': False,
            },
        ]

        for data in rice_products:
            Product.objects.get_or_create(
                slug=data['slug'],
                defaults={
                    'name': data['name'],
                    'category': rice_cat,
                    'price': data['price'],
                    'stock': data['stock'],
                    'description': data['description'],
                    'is_featured': data['is_featured'],
                    'is_active': True,
                }
            )

        # Add a couple grains products
        Product.objects.get_or_create(
            slug='organic-whole-wheat',
            defaults={
                'name': 'Organic Whole Wheat',
                'category': grains_cat,
                'price': 400,
                'stock': 200,
                'description': 'Fresh organic wheat grains. Ideal for flour and cooking. Sourced from certified organic farms.',
                'is_featured': True,
                'is_active': True,
            }
        )

        Product.objects.get_or_create(
            slug='pearl-millet-bajra',
            defaults={
                'name': 'Pearl Millet (Bajra)',
                'category': grains_cat,
                'price': 250,
                'stock': 150,
                'description': 'Nutritious pearl millet grains. Rich in iron and protein. Perfect for rotis and porridge.',
                'is_featured': False,
                'is_active': True,
            }
        )

        total_products = Product.objects.count()
        total_categories = Category.objects.count()
        self.stdout.write(self.style.SUCCESS(
            f'Successfully seeded {total_categories} categories and {total_products} products!'
        ))
