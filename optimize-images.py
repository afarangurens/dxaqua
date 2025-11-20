#!/usr/bin/env python3
"""
Image Optimization Script for DxAqua Landing Page
Resizes and compresses images to optimal web sizes
"""

import os
import sys

try:
    from PIL import Image
    print("✓ PIL/Pillow is installed")
except ImportError:
    print("❌ PIL/Pillow is not installed")
    print("\nTo install, run:")
    print("  pip3 install Pillow")
    print("or")
    print("  python3 -m pip install Pillow")
    sys.exit(1)

# Configuration
MAX_WIDTH = 1920  # Maximum width in pixels
MAX_HEIGHT = 1080  # Maximum height in pixels
QUALITY = 85  # JPEG quality (1-100, 85 is good balance)
OUTPUT_DIR = "images/optimized"

def optimize_image(input_path, output_path):
    """Resize and optimize a single image"""
    try:
        # Open image
        img = Image.open(input_path)
        original_size = os.path.getsize(input_path)

        print(f"\nProcessing: {os.path.basename(input_path)}")
        print(f"  Original size: {original_size / (1024*1024):.2f} MB")
        print(f"  Original dimensions: {img.size[0]}x{img.size[1]}")

        # Convert to RGB if needed (removes alpha channel)
        if img.mode in ('RGBA', 'LA', 'P'):
            background = Image.new('RGB', img.size, (255, 255, 255))
            if img.mode == 'P':
                img = img.convert('RGBA')
            background.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
            img = background

        # Calculate new size maintaining aspect ratio
        ratio = min(MAX_WIDTH / img.size[0], MAX_HEIGHT / img.size[1])
        if ratio < 1:  # Only resize if image is larger than max
            new_size = (int(img.size[0] * ratio), int(img.size[1] * ratio))
            img = img.resize(new_size, Image.Resampling.LANCZOS)
            print(f"  Resized to: {new_size[0]}x{new_size[1]}")
        else:
            print(f"  No resize needed (already smaller than {MAX_WIDTH}x{MAX_HEIGHT})")

        # Save optimized image
        img.save(output_path, 'JPEG', quality=QUALITY, optimize=True)

        optimized_size = os.path.getsize(output_path)
        reduction = ((original_size - optimized_size) / original_size) * 100

        print(f"  Optimized size: {optimized_size / (1024*1024):.2f} MB")
        print(f"  Size reduction: {reduction:.1f}%")
        print(f"  ✓ Saved to: {output_path}")

        return True

    except Exception as e:
        print(f"  ❌ Error: {e}")
        return False

def main():
    """Main function"""
    print("=" * 60)
    print("DxAqua Image Optimization")
    print("=" * 60)

    # Create output directory
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Get all images in the images directory
    image_dir = "images"
    image_files = [
        f for f in os.listdir(image_dir)
        if f.lower().endswith(('.jpg', '.jpeg', '.png'))
        and not f.endswith(':Zone.Identifier')
    ]

    if not image_files:
        print("\n❌ No images found in the images directory")
        return

    print(f"\nFound {len(image_files)} image(s) to optimize")
    print(f"Target dimensions: {MAX_WIDTH}x{MAX_HEIGHT} (max)")
    print(f"Quality setting: {QUALITY}%")

    # Process each image
    success_count = 0
    for filename in image_files:
        input_path = os.path.join(image_dir, filename)
        output_filename = os.path.splitext(filename)[0] + '-optimized.jpg'
        output_path = os.path.join(OUTPUT_DIR, output_filename)

        if optimize_image(input_path, output_path):
            success_count += 1

    print("\n" + "=" * 60)
    print(f"✓ Optimization complete!")
    print(f"  {success_count}/{len(image_files)} images processed successfully")
    print(f"  Optimized images saved to: {OUTPUT_DIR}/")
    print("=" * 60)

    print("\nNext steps:")
    print("1. Review the optimized images in images/optimized/")
    print("2. If satisfied, replace original images:")
    print("   mv images/optimized/*.jpg images/")
    print("3. Update HTML if filenames changed")

if __name__ == "__main__":
    main()
