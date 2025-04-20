from PIL import Image, ImageDraw, ImageFont
import os

def create_placeholder_image(filename, title, width=800, height=600, bg_color=(30, 30, 40), text_color=(240, 240, 240)):
    """Create a placeholder image with text"""
    img = Image.new('RGB', (width, height), color=bg_color)
    draw = ImageDraw.Draw(img)
    
    # Try to use a font, falling back to default if not available
    try:
        font = ImageFont.truetype("arial.ttf", 36)
    except IOError:
        font = ImageFont.load_default()
    
    # Calculate text position
    # In newer PIL versions, textsize is deprecated, using a fixed position instead
    text_x = width // 4
    text_y = height // 2 - 20
    
    # Draw the text
    draw.text((text_x, text_y), title, fill=text_color)
    
    # Save the image
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    img.save(filename)
    print(f"Created {filename}")
    
# Create placeholder images
create_placeholder_image("assets/images/harmonic_grid.png", "Harmonic Grid Analysis")
create_placeholder_image("assets/images/tetrahelix.png", "Tetrahelix Fractal Structure")
create_placeholder_image("assets/images/tone_system.png", "12-Tone Harmonic System")

print("Image creation completed.")