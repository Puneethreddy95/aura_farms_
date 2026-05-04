# 📸 How to Upload Product Images

Your Aura Farms website now supports image uploads! Here's how to do it:

## Method 1: Using Django Admin Panel (Easiest) ⭐

1. **Start the server:**
   ```bash
   python manage.py runserver
   ```

2. **Open Admin Panel:**
   - Go to: http://127.0.0.1:8000/admin/
   - Login with your admin credentials (default if not set: username: admin, password: admin)

3. **Add Product with Image:**
   - Click on "Products" → Click "Add Product"
   - Fill in the fields:
     - **Name:** (e.g., "Sona Masoori Premium")
     - **Price:** (e.g., 90)
     - **Stock:** (e.g., 100)
     - **Description:** (e.g., "Premium quality Sona Masoori rice")
     - **Image:** Click "Choose File" and select your image
   - Click "Save"

4. **View Your Product:**
   - Go to http://127.0.0.1:8000/products/
   - Your product will appear with the image!

## Method 2: Using Python Script

Create a file `upload_products.py` in your project folder with images:

```python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'aura_farms.settings')
django.setup()

from products.models import product
from django.core.files.base import ContentFile

rice_products = [
    {
        "name": "Basmati Premium",
        "price": 140,
        "stock": 50,
        "description": "Premium Basmati rice",
        "image_path": "path/to/your/basmati.jpg"
    },
    # Add more products...
]

for rice in rice_products:
    with open(rice['image_path'], 'rb') as img:
        p = product(
            name=rice['name'],
            price=rice['price'],
            stock=rice['stock'],
            description=rice['description'],
        )
        p.image.save(os.path.basename(rice['image_path']), ContentFile(img.read()))
        p.save()
        print(f"✅ Added: {rice['name']}")
```

Then run: `python upload_products.py`

## Where Are Uploaded Images Stored?

All uploaded images are saved in: `media/products/`

## Image Requirements

- **Format:** JPG, PNG, WebP (recommended)
- **Size:** Recommended 300x200px or larger
- **File Size:** Keep under 5MB for best performance

## View Uploaded Images

Once uploaded:
- Images appear on: http://127.0.0.1:8000/products/
- Images are served from: http://127.0.0.1:8000/media/products/

## Edit/Delete Products with Images

1. Go to Admin Panel: http://127.0.0.1:8000/admin/
2. Click Products
3. Select a product to edit
4. To change image: Click "Clear" then "Choose File"
5. To delete: Select product and click Delete

## Troubleshooting

**Images not showing?**
- Make sure server is running
- Check that image file exists in media/products/
- Try refreshing the page (Ctrl+F5)

**Admin panel not accessible?**
- Create superuser: `python manage.py createsuperuser`
- Enter username and password
- Then login at http://127.0.0.1:8000/admin/

## Quick Start - Add Your First Product

1. Navigate to `/media/products/` folder
2. Place your rice bag image there
3. Go to http://127.0.0.1:8000/admin/
4. Add product and upload the image
5. View at http://127.0.0.1:8000/products/ ✅

Happy uploading! 🚀
