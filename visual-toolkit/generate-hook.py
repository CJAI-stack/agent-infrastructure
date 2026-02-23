#!/usr/bin/env python3
"""
Hook Generator for CJ Visual Toolkit
Creates attention-grabbing opening visuals (first 3 seconds)
"""

import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import textwrap

# Visual identity colors
COLORS = {
    'electric_blue': (0, 217, 255),
    'deep_purple': (107, 47, 255),
    'neon_green': (57, 255, 20),
    'hot_pink': (255, 0, 110),
    'white': (255, 255, 255),
    'black': (10, 10, 10)
}

GRADIENTS = {
    'energy': ('electric_blue', 'deep_purple'),      # High energy
    'growth': ('neon_green', 'electric_blue'),      # Action/progress
    'emotion': ('hot_pink', 'deep_purple'),         # Emotional weight
    'depth': ('deep_purple', 'black')               # Thoughtful
}

def create_gradient(width, height, color1, color2, direction='vertical'):
    """Create a gradient background"""
    base = Image.new('RGB', (width, height), COLORS['black'])
    draw = ImageDraw.Draw(base)
    
    c1 = COLORS[color1]
    c2 = COLORS[color2]
    
    if direction == 'vertical':
        for y in range(height):
            ratio = y / height
            r = int(c1[0] * (1 - ratio) + c2[0] * ratio)
            g = int(c1[1] * (1 - ratio) + c2[1] * ratio)
            b = int(c1[2] * (1 - ratio) + c2[2] * ratio)
            draw.line([(0, y), (width, y)], fill=(r, g, b))
    else:  # horizontal
        for x in range(width):
            ratio = x / width
            r = int(c1[0] * (1 - ratio) + c2[0] * ratio)
            g = int(c1[1] * (1 - ratio) + c2[1] * ratio)
            b = int(c1[2] * (1 - ratio) + c2[2] * ratio)
            draw.line([(x, 0), (x, height)], fill=(r, g, b))
    
    return base

def add_text_to_image(image, text, font_path, font_size=80):
    """Add centered, wrapped text to image"""
    draw = ImageDraw.Draw(image)
    
    try:
        font = ImageFont.truetype(font_path, font_size)
    except:
        print(f"Warning: Could not load font {font_path}, using default")
        font = ImageFont.load_default()
    
    # Wrap text to fit width
    max_width = image.width - 100  # 50px margin each side
    wrapped_lines = []
    
    for line in text.split('\n'):
        if not line.strip():
            wrapped_lines.append('')
            continue
        words = line.split()
        current_line = []
        for word in words:
            test_line = ' '.join(current_line + [word])
            bbox = draw.textbbox((0, 0), test_line, font=font)
            if bbox[2] - bbox[0] <= max_width:
                current_line.append(word)
            else:
                if current_line:
                    wrapped_lines.append(' '.join(current_line))
                current_line = [word]
        if current_line:
            wrapped_lines.append(' '.join(current_line))
    
    # Calculate vertical centering
    line_height = font_size * 1.3
    total_height = len(wrapped_lines) * line_height
    start_y = (image.height - total_height) // 2
    
    # Draw each line centered
    for i, line in enumerate(wrapped_lines):
        bbox = draw.textbbox((0, 0), line, font=font)
        text_width = bbox[2] - bbox[0]
        x = (image.width - text_width) // 2
        y = start_y + (i * line_height)
        
        # Draw text with outline for readability
        outline_color = COLORS['black']
        for offset_x in [-2, -1, 0, 1, 2]:
            for offset_y in [-2, -1, 0, 1, 2]:
                draw.text((x + offset_x, y + offset_y), line, font=font, fill=outline_color)
        
        draw.text((x, y), line, font=font, fill=COLORS['white'])
    
    return image

def generate_hook(text, gradient='energy', width=1080, height=1920):
    """Generate hook image"""
    color1, color2 = GRADIENTS[gradient]
    image = create_gradient(width, height, color1, color2)
    
    # Add text
    font_path = str(Path.home() / '.openclaw/workspace/visual-toolkit/fonts/Montserrat-Bold.ttf')
    image = add_text_to_image(image, text, font_path)
    
    return image

def main():
    if len(sys.argv) < 2:
        print("Usage: generate-hook.py <text> [gradient] [output.png]")
        print("\nGradients: energy (default), growth, emotion, depth")
        print("\nExample:")
        print('  generate-hook.py "I chose my voice\\nyesterday" energy hook.png')
        sys.exit(1)
    
    text = sys.argv[1].replace('\\n', '\n')  # Convert literal \n to actual newlines
    gradient = sys.argv[2] if len(sys.argv) > 2 else 'energy'
    output = sys.argv[3] if len(sys.argv) > 3 else 'hook.png'
    
    if gradient not in GRADIENTS:
        print(f"Error: Unknown gradient '{gradient}'")
        print(f"Available: {', '.join(GRADIENTS.keys())}")
        sys.exit(1)
    
    print(f"Generating hook: {text[:50]}...")
    print(f"  Gradient: {gradient}")
    print(f"  Output: {output}")
    
    image = generate_hook(text, gradient)
    image.save(output)
    
    print(f"✓ Hook created: {output}")
    print(f"  Size: {image.width}x{image.height}")

if __name__ == '__main__':
    main()
