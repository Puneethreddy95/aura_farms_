# 🖼️ How to Use Static Images

Your Aura Farms website now uses **static images** from your project folder. Here's how to set it up:

## 📁 Image Directory Structure

```
aura_farms/
├── static/
│   └── images/
│       ├── sona_masoori.png
│       ├── basmati_classic.png
│       ├── hmt_kolam.png
│       ├── kolam_bullet.png
│       ├── ir64_raw.png
│       ├── ir64_boiled.png
│       ├── brown_rice.png
│       ├── steam_rice.png
│       └── rice-default.png (fallback)
```

## ✅ Step-by-Step Setup

### **Step 1: Place Your Images**

Copy your rice product images to: `static/images/`

Your image files should be named exactly as:
- `sona_masoori.png`
- `basmati_classic.png`
- `hmt_kolam.png`
- `kolam_bullet.png`
- `ir64_raw.png`
- `ir64_boiled.png`
- `brown_rice.png`
- `steam_rice.png`

### **Step 2: Add a Default Image (Optional)**

Create or add a default rice image as: `static/images/rice-default.png`  
(Used if product image is missing)

### **Step 3: Load Products into Database**

Run this command to add all 10 rice products with images:

```bash
python manage.py runserver
```

In another terminal:

```bash
python add_static_products.py
```

Output should show:
```
✅ Added: Sona Masoori Premium - Image: images/sona_masoori.png
✅ Added: Basmati Classic - Image: images/basmati_classic.png
... (and more)
✅ Total products added: 10
```

### **Step 4: View Your Products**

Open your browser and go to:
- **Products Page:** http://127.0.0.1:8000/products/
- **Admin Panel:** http://127.0.0.1:8000/admin/

Your products will display with their images! 🎉

## 📋 Image Requirements

- **Format:** PNG, JPG, or WebP
- **Recommended Size:** 300×200 pixels (or larger)
- **File Size:** Keep under 2MB for best performance
- **Location:** `static/images/` folder

## 🔧 Edit Products

To change an image for a product:

1. Go to **Admin Panel:** http://127.0.0.1:8000/admin/
2. Click **Products**
3. Select the product
4. Change the image name in the `image` field (e.g., `images/new_image.png`)
5. Click **Save**

The product will now show the new image!

## ✨ How It Works

1. Your images are stored in `static/images/` (part of your project)
2. Products in the database reference these images by path
3. Django serves static files automatically
4. Images load faster than uploaded files
5. Easy to manage and version control

## 📝 Example Product with Image

In the database, a product looks like:

```
Name: Basmati Classic
Price: ₹500
Stock: 60
Description: Classic Basmati rice with long grains...
Image: images/basmati_classic.png  ← References static image
```

When displayed on the website:
```html
<img src="/static/images/basmati.jpg" width="200">
```

## 🚀 Quick Start

1. **Place images** in `static/images/` folder
2. **Run:** `python add_static_products.py`
3. **Visit:** http://127.0.0.1:8000/products/
4. **Done!** 🎉

## 📞 Need Help?

- Check that all image files are in `static/images/`
- Verify file names match exactly (case-sensitive on Linux/Mac)
- Make sure Django development server is running
- Clear browser cache (Ctrl+Shift+Delete) if images don't update
- Check admin panel to see product image field values
