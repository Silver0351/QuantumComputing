import os
import shutil
from PIL import Image

# Make sure the target directory exists
os.makedirs("assets/images", exist_ok=True)

# List all attached assets
attached_assets_dir = "attached_assets"
attached_files = os.listdir(attached_assets_dir)

# Look for image files
image_files = [f for f in attached_files if f.endswith(('.png', '.jpg', '.jpeg', '.gif'))]

# If we have image files, process them
if image_files:
    theory_diagrams_image = None
    
    # First, look for specific matches
    for img_file in image_files:
        if "1745121747371" in img_file or "image_1745121747371.png" == img_file:
            theory_diagrams_image = os.path.join(attached_assets_dir, img_file)
            break
    
    # If no specific match, just use the first image
    if not theory_diagrams_image and image_files:
        theory_diagrams_image = os.path.join(attached_assets_dir, image_files[0])
    
    if theory_diagrams_image:
        # Copy the file to our assets directory with a standard name
        destination = "assets/images/theory_diagrams.png"
        shutil.copy(theory_diagrams_image, destination)
        print(f"Copied {theory_diagrams_image} to {destination}")
        
        # Create individual diagram images by splitting the original
        try:
            # Open the image
            img = Image.open(destination)
            width, height = img.size
            
            # Calculate dimensions for each diagram (assuming 3 equal parts horizontally)
            part_width = width // 3
            
            # Create the three individual diagram images
            harmonic_grid = img.crop((0, 0, part_width, height))
            tetrahelix = img.crop((part_width, 0, part_width*2, height))
            tone_system = img.crop((part_width*2, 0, width, height))
            
            # Save the individual images
            harmonic_grid.save("assets/images/harmonic_grid.png")
            tetrahelix.save("assets/images/tetrahelix.png")
            tone_system.save("assets/images/tone_system.png")
            
            print("Split image into three separate diagram images")
        except Exception as e:
            print(f"Error splitting image: {str(e)}")
            
            # If splitting fails, use the whole image for all diagrams
            shutil.copy(destination, "assets/images/harmonic_grid.png")
            shutil.copy(destination, "assets/images/tetrahelix.png")
            shutil.copy(destination, "assets/images/tone_system.png")
            print("Used full image for all three diagrams")
    else:
        print("No theory diagram image found")
else:
    print("No image files found in attached_assets directory")