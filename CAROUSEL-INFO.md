# Hero Carousel Information

## Overview
The DxAqua landing page now features a professional auto-playing carousel in the hero section with your aquaculture images.

## Carousel Features

### 1. **Auto-Play**
- Automatically cycles through images every 5 seconds
- Smooth fade transitions between slides
- Continuous loop (goes back to first image after the last)

### 2. **Manual Controls**
- **Previous/Next Buttons**: Circular buttons on left and right sides
- **Indicator Dots**: Click any dot at the bottom to jump to that slide
- All manual interactions restart the auto-play timer

### 3. **User Experience**
- **Hover Pause**: Carousel pauses when user hovers over the hero section
- **Smooth Transitions**: 1.5-second fade effect between images
- **Overlay**: Semi-transparent dark blue overlay (70% opacity) ensures text readability
- **Responsive**: Works perfectly on all device sizes

## Images Used

1. **Shrimp Market** - First slide (default)
2. **Salt Ponds near Rio Lagartos, Yucatan, Mexico** - Second slide
3. **View of Fish Farms Scotland, United Kingdom** - Third slide

## Customization Options

### Change Transition Speed
In `script.js`, line 42:
```javascript
carouselInterval = setInterval(nextSlide, 5000); // 5000 = 5 seconds
```

### Change Fade Duration
In `styles.css`, line 141:
```css
transition: opacity 1.5s ease-in-out; /* 1.5s = 1.5 seconds */
```

### Change Overlay Color/Opacity
In `styles.css`, line 154:
```css
background: rgba(0, 51, 102, 0.7); /* Last value (0.7) is opacity */
```

### Add/Remove Images
1. Add images to the `images/` folder
2. In `index.html`, add new carousel slide:
```html
<div class="carousel-slide" style="background-image: url('images/your-new-image.jpg');"></div>
```
3. Add corresponding indicator:
```html
<span class="indicator" data-slide="3"></span>
```

## Browser Compatibility
- Chrome ✓
- Firefox ✓
- Safari ✓
- Edge ✓
- Mobile browsers ✓

## Performance Notes
- Images are loaded on page load
- Large images (yours are 9-16MB) may take time to load initially
- Consider optimizing images to 1-2MB for faster loading
- Recommended image size: 1920x1080px or 2560x1440px
- Format: JPG (current) is good for photos

## Tips for Best Results

### Image Optimization (Optional)
You can optimize your images for web to improve loading speed:
- Resize to max 2560px wide
- Compress to 80-90% quality
- Target file size: 500KB - 2MB per image

### Adding More Slides
The carousel supports unlimited slides - just follow the pattern in the HTML.

### Accessibility
- All carousel controls have ARIA labels
- Keyboard navigation supported (tab to buttons, click with Enter)
- Screen reader friendly
