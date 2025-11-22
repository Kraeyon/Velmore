# Image Management Guide

This directory contains all images used in the landing page. You can easily replace any image by following these instructions:

## How to Update Images

1. **Add your image file** to this `static/images/` folder
2. **Keep the same filename** as specified below, OR
3. **Update the filename** in the corresponding HTML file

## Required Images for Landing Page

### Hero Section
- `hero-shirt.png` - Main product showcase image (recommended size: 800x800px)

### Custom Design Steps
- `step1-palette.png` - Color palette icon/image (recommended size: 300x300px)
- `step2-design.png` - Design upload icon/image (recommended size: 300x300px)
- `step3-done.png` - Completion icon/image (recommended size: 300x300px)

### Store and Product Mockups
- `store-mockup.png` - Store interface mockup (recommended size: 800x600px)
- `product-mockup.png` - Product showcase mockup (recommended size: 800x600px)

### T-Shirt Product Gallery
- `tshirt1.png` through `tshirt5.png` - Product thumbnails (recommended size: 400x400px each)

### Gallery Section
- `gallery1.jpg` - Large gallery image (recommended size: 800x1200px)
- `gallery2.jpg` through `gallery4.jpg` - Gallery images (recommended size: 400x600px each)

### Testimonial Section
- `testimonial.jpg` - Customer photo (recommended size: 600x600px)

## File Format Recommendations

- **Photos**: Use `.jpg` for photographs (smaller file size)
- **Graphics/Logos**: Use `.png` for graphics with transparency
- **Icons**: Use `.svg` for scalable vector icons (best quality at any size)

## Optimization Tips

1. Compress images before uploading to improve page load speed
2. Use tools like TinyPNG or ImageOptim
3. Keep file sizes under 500KB when possible
4. Use appropriate dimensions (don't upload 4000x4000 images if you only need 800x800)

## Changing Image Paths

If you want to use different filenames, edit the file:
`chat/templates/chat/landing.html`

Look for comments like:
```html
<!-- Editable: Replace src with your image path -->
<img src="{% static 'images/hero-shirt.png' %}" alt="...">
```

Simply change the filename in the `src` attribute:
```html
<img src="{% static 'images/your-new-filename.png' %}" alt="...">
```

## Adding Placeholder Images

If you don't have images yet, the CSS includes gradient backgrounds as placeholders. The site will still look presentable while you gather your actual images.

## Need Help?

- Django static files documentation: https://docs.djangoproject.com/en/stable/howto/static-files/
- Remember to run `python manage.py collectstatic` in production
