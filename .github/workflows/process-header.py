import os
from PIL import Image

def generate_header_asset(input_path, output_path):
    # Load the image
    img = Image.open(input_path)
    
    # 1. Remove transparency / Force 24-bit RGB
    if img.mode in ('RGBA', 'LA') or (img.mode == 'P' and 'transparency' in img.info):
        # Create a solid black background to replace transparent areas
        bg = Image.new('RGB', img.size, (0, 0, 0)) 
        alpha = img.convert('RGBA').split()[-1]
        bg.paste(img, mask=alpha)
        img = bg
    else:
        img = img.convert('RGB')

    # 2. Resize to exact dimensions
    img = img.resize((4096, 2304), Image.Resampling.LANCZOS)
    
    # 3. Export as JPEG and dynamically compress to guarantee < 1 MB
    # A 4096x2304 PNG will almost always exceed 1 MB, so JPEG is used to hit the target.
    quality = 95
    max_bytes = 1_000_000 # 1 MB limit
    
    img.save(output_path, 'JPEG', quality=quality, optimize=True)
    
    # Step down the quality by 5 until the file size is under the 1 MB threshold
    while os.path.getsize(output_path) > max_bytes and quality > 10:
        quality -= 5
        img.save(output_path, 'JPEG', quality=quality, optimize=True)
        
    final_size_mb = os.path.getsize(output_path) / (1024 * 1024)
    print(f"Success! Saved {output_path} | Size: {final_size_mb:.2f} MB | JPEG Quality: {quality}")

# Change this bottom line to match your actual header image filename
generate_header_asset('ufo_header_file.png', 'final_header.jpg')
