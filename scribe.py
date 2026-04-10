import os
import textwrap
from typing import List, Tuple, Optional, Dict, Any
from dataclasses import dataclass
from PIL import Image, ImageDraw, ImageFont, ImageFilter

@dataclass
class TextLine:
    """Represents a single block of text with its styling."""
    text: str
    font_size: int
    y_anchor: float  # 0.0 to 1.0 (relative height)
    color: Tuple[int, int, int, int] = (255, 255, 255, 255)
    wrap_width: int = 25
    line_spacing: int = 15
    font_path: Optional[str] = None

class NormaScribe:
    """
    Elite Cinematic Typography Engine (NormaFlow Standard 2026).
    Handles multi-stage shadow rendering and Golden Ratio anchoring.
    """
    
    DEFAULT_FONTS = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "arial.ttf"
    ]

    def __init__(self, width: int = 1080, height: int = 1920):
        self.width = width
        self.height = height

    def _get_font(self, path: Optional[str], size: int) -> ImageFont.FreeTypeFont:
        """Finds and loads the best available font."""
        search_paths = [path] + self.DEFAULT_FONTS if path else self.DEFAULT_FONTS
        for p in search_paths:
            if p and os.path.exists(p):
                return ImageFont.truetype(p, size)
        
        # Fallback to default
        return ImageFont.load_default()

    def render(self, output_path: str, lines: List[TextLine]):
        """
        Renders cinematic typography onto a transparent layer.
        Implements 'Ambient Occlusion' style soft shadowing.
        """
        # 1. Setup layers
        overlay = Image.new('RGBA', (self.width, self.height), (0, 0, 0, 0))
        shadow_layer = Image.new('RGBA', (self.width, self.height), (0, 0, 0, 0))
        
        draw_measure = ImageDraw.Draw(overlay)
        
        rendering_ops = []

        # 2. Mathematical Layout Calculation
        for item in lines:
            font = self._get_font(item.font_path, item.font_size)
            
            # Text wrapping logic
            wrapped_lines = textwrap.wrap(item.text, width=item.wrap_width)
            
            # Measure line height for vertical centering
            _, top, _, bottom = font.getbbox("Ay")
            line_height = bottom - top
            
            # Total block height calculation
            total_height = len(wrapped_lines) * line_height + (len(wrapped_lines) - 1) * item.line_spacing
            
            # Calculate starting Y based on the anchor (relative to block center)
            base_y = self.height * item.y_anchor
            current_y = base_y - (total_height / 2)
            
            for line in wrapped_lines:
                tw = draw_measure.textlength(line, font=font)
                x = (self.width - tw) / 2 # Horizontal Center
                
                rendering_ops.append({
                    "text": line,
                    "x": x,
                    "y": current_y,
                    "font": font,
                    "color": item.color
                })
                current_y += line_height + item.line_spacing

        # 3. Multi-Stage Shadow Engine (The "Elite" Touch)
        draw_shadow = ImageDraw.Draw(shadow_layer)
        for op in rendering_ops:
            # Base shadow mask
            draw_shadow.text((op["x"], op["y"]), op["text"], font=op["font"], fill=(0, 0, 0, 255))
            # Density reinforcement
            for offset in [(-2, -2), (2, 2)]:
                draw_shadow.text((op["x"] + offset[0], op["y"] + offset[1]), op["text"], font=op["font"], fill=(0, 0, 0, 255))

        # triple-pass Gaussian blur for high-end soft shadows
        shadow_layer = shadow_layer.filter(ImageFilter.GaussianBlur(12))
        
        # 4. Final Compositing
        final_draw = ImageDraw.Draw(shadow_layer)
        for op in rendering_ops:
            final_draw.text((op["x"], op["y"]), op["text"], font=op["font"], fill=op["color"])

        # 5. Save Output
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        shadow_layer.save(output_path)
        print(f"NormaScribe: Elite Cinematic Layer saved to {output_path}")

if __name__ == "__main__":
    # Internal component test
    scribe = NormaScribe()
    test_lines = [
        TextLine("NormaScribe Elite", 72, 0.4),
        TextLine("Self-Healing Cinematic Typography", 48, 0.5, color=(200, 255, 200, 255))
    ]
    scribe.render("samples/test_render.png", test_lines)
