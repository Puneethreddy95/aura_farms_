"""SEO utilities — sitemap and robots.txt."""
from django.http import HttpResponse
from django.urls import reverse
from products.models import Product, Category


def robots_txt(request):
    """Generate robots.txt for search engine crawlers."""
    domain = request.build_absolute_uri('/')[:-1]
    content = f"""User-agent: *
Allow: /
Disallow: /admin/
Disallow: /cart/
Disallow: /checkout/
Disallow: /place-order/

Sitemap: {domain}/sitemap.xml
"""
    return HttpResponse(content, content_type='text/plain')


def sitemap_xml(request):
    """Generate XML sitemap for Google indexing."""
    domain = request.build_absolute_uri('/')[:-1]

    urls = [
        {'loc': '/', 'priority': '1.0', 'changefreq': 'daily'},
        {'loc': '/products/', 'priority': '0.9', 'changefreq': 'daily'},
        {'loc': '/about/', 'priority': '0.7', 'changefreq': 'monthly'},
        {'loc': '/contact/', 'priority': '0.7', 'changefreq': 'monthly'},
        {'loc': '/register/', 'priority': '0.5', 'changefreq': 'monthly'},
        {'loc': '/login/', 'priority': '0.5', 'changefreq': 'monthly'},
    ]

    # Add category pages
    for cat in Category.objects.filter(is_active=True):
        urls.append({
            'loc': f'/category/{cat.slug}/',
            'priority': '0.8',
            'changefreq': 'weekly',
        })

    # Add product pages
    for product in Product.objects.filter(is_active=True):
        urls.append({
            'loc': f'/products/{product.slug}/',
            'priority': '0.8',
            'changefreq': 'weekly',
        })

    xml = '<?xml version="1.0" encoding="UTF-8"?>\n'
    xml += '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'

    for url in urls:
        xml += '  <url>\n'
        xml += f'    <loc>{domain}{url["loc"]}</loc>\n'
        xml += f'    <priority>{url["priority"]}</priority>\n'
        xml += f'    <changefreq>{url["changefreq"]}</changefreq>\n'
        xml += '  </url>\n'

    xml += '</urlset>'

    return HttpResponse(xml, content_type='application/xml')
