# 🖼️ Upload Your Own Images - Complete Guide

## **The 3 Easiest Methods:**

---

## **✅ METHOD 1: Drag & Drop (EASIEST)**

### **Step 1: Open File Explorer**
Press `Windows Key + E` to open File Explorer

### **Step 2: Navigate to Images Folder**
Copy this path and paste in File Explorer address bar:
```
C:\Users\reddy\aura_farms\static\images\
```

### **Step 3: Drop Your Images**
- **Find your rice images** on your computer
- **Drag them** into this folder
- **Rename them** to:
  - `sona_masoori.png`
  - `basmati_classic.png`
  - `hmt_kolam.png`
  - `kolam_bullet.png`
  - `ir64_raw.png`
  - `ir64_boiled.png`
  - `brown_rice.png`
  - `steam_rice.png`

### **Step 4: Refresh Website**
- Open: http://127.0.0.1:8000/products/
- Press `Ctrl + F5` (hard refresh)
- ✅ Images appear!

---

## **METHOD 2: Admin Panel**

### **Step 1: Create Admin Account**
Open PowerShell in your project folder and run:
```bash
python manage.py createsuperuser
```

Follow prompts:
- Username: `admin`
- Email: `admin@aura.com`
- Password: (create a password)

### **Step 2: Login to Admin**
- Go to: http://127.0.0.1:8000/admin/
- Login with username/password you just created

### **Step 3: Add Product**
1. Click **Products** → **Add Product**
2. Fill form:
   ```
   Name: Basmati Classic
   Price: 500
   Stock: 50
   Description: Premium basmati rice
   Image: [Click Choose File → Select your image]
   ```
3. Click **Save**

✅ Done! Product appears on website

---

## **METHOD 3: Run Upload Script**

### **Step 1: Place Images in Folder**
Put all your images here:
```
C:\Users\reddy\aura_farms\static\images\
```

With names:
- `sona_masoori.png`
- `basmati_classic.png`
- etc.

### **Step 2: Run Upload Script**
Open PowerShell and run:
```bash
python upload_my_images.py
```

You'll see:
```
✅ Added: Sona Masoori Premium
✅ Added: Basmati Classic
... (more products)
✅ Total products added: 10
```

✅ All products uploaded with images!

---

## **📋 Image Requirements**

| Requirement | Details |
|------------|---------|
| **Formats** | PNG, JPG, JPEG, WebP |
| **Size** | Recommended 300×200 pixels or larger |
| **File Size** | Keep under 5MB |
| **Names** | Must match exactly (case-sensitive on Linux/Mac) |

---

## **🚀 QUICKEST METHOD**

1. **Open:** `C:\Users\reddy\aura_farms\static\images\`
2. **Copy 8 rice images into this folder**
3. **Rename them** to the names above
4. **Refresh:** http://127.0.0.1:8000/products/
5. **Done!** ✅

---

## **❓ Troubleshooting**

**Images not showing?**
- ✅ Check folder: `C:\Users\reddy\aura_farms\static\images\`
- ✅ Verify image names match exactly
- ✅ Hard refresh page: `Ctrl + F5`
- ✅ Server running: `python manage.py runserver`

**Wrong image for product?**
- Go to Admin → Products → Edit → Change image → Save

**Multiple products same image?**
- Yes! You can use same image for similar products

---

## **Your Images Folder Location**

```
C:\Users\reddy\aura_farms\
├── static/
│   └── images/          ← PUT YOUR IMAGES HERE
│       ├── sona_masoori.png
│       ├── basmati_classic.png
│       └── (more images...)
```

---

## **Next Steps**

1. **Gather your 8 rice product images**
2. **Choose one method above** (Method 1 is easiest!)
3. **Upload images**
4. **Visit:** http://127.0.0.1:8000/products/
5. **See images appear!** 🎉

Happy uploading! 🖼️
