"""Logo processing and embedding component for QR codes."""

from typing import Tuple
from PIL import Image, ImageDraw


class LogoEmbedder:
    """Handle logo image processing and embedding.
    
    This class is responsible for loading, resizing, bordering, and applying
    circular masks to logo images before they are embedded into QR codes.
    
    Attributes:
        logo_size_ratio: Logo size as ratio of QR code (0.0-0.4)
        circular_mask: Whether to apply circular mask to logo
    """
    
    def __init__(self, logo_size_ratio: float = 0.3, circular_mask: bool = False):
        """Initialize LogoEmbedder with configuration.
        
        Args:
            logo_size_ratio: Logo size as ratio of QR code (must be 0.0-0.4)
            circular_mask: Whether to apply circular mask to logo (default: False)
            
        Raises:
            ValueError: If logo_size_ratio is not between 0.0 and 0.4
        """
        if not isinstance(logo_size_ratio, (int, float)):
            raise ValueError(
                f"logo_size_ratio must be a number. Got: {type(logo_size_ratio)}"
            )
        
        if not (0.0 <= logo_size_ratio <= 0.4):
            raise ValueError(
                f"logo_size_ratio must be between 0.0 and 0.4 to maintain scannability. "
                f"Got: {logo_size_ratio}"
            )
        
        self.logo_size_ratio = logo_size_ratio
        self.circular_mask = circular_mask

    def load_and_resize_logo(
        self,
        logo_path: str,
        qr_size: Tuple[int, int]
    ) -> Image.Image:
        """Load and resize logo to appropriate dimensions.
        
        Loads a logo image from the specified path and resizes it to fit within
        the QR code based on the configured logo_size_ratio. The aspect ratio
        is preserved during resizing, and LANCZOS resampling is used for high quality.
        
        Args:
            logo_path: Path to the logo image file
            qr_size: Tuple of (width, height) of the QR code in pixels
            
        Returns:
            PIL Image object containing the resized logo
            
        Raises:
            FileNotFoundError: If logo file doesn't exist
            IOError: If logo file cannot be read
        """
        # Load logo image
        logo = Image.open(logo_path)
        
        # Calculate target logo size based on QR code size and size_ratio
        # Use the smaller dimension of the QR code to ensure logo fits
        qr_width, qr_height = qr_size
        max_logo_size = int(min(qr_width, qr_height) * self.logo_size_ratio)
        
        # Resize logo maintaining aspect ratio using LANCZOS for high quality
        # thumbnail() preserves aspect ratio and resizes to fit within the box
        logo.thumbnail((max_logo_size, max_logo_size), Image.Resampling.LANCZOS)
        
        return logo

    def add_border_to_logo(
        self,
        logo: Image.Image,
        border_width: int,
        border_color: str
    ) -> Image.Image:
        """Add white border around logo for better contrast.
        
        Creates a new image with dimensions increased by 2 * border_width,
        fills it with the border color, and pastes the original logo at the center.
        
        Args:
            logo: PIL Image object to add border to
            border_width: Width of border in pixels
            border_color: Color of border (e.g., 'white', '#FFFFFF')
            
        Returns:
            PIL Image object with border added
        """
        # Calculate new dimensions with border
        new_width = logo.width + 2 * border_width
        new_height = logo.height + 2 * border_width
        
        # Determine image mode based on whether logo has transparency
        mode = 'RGBA' if logo.mode == 'RGBA' else 'RGB'
        
        # Create new image with border color background
        bordered_logo = Image.new(mode, (new_width, new_height), border_color)
        
        # Paste original logo at center
        # If logo has alpha channel, use it as mask for transparency
        mask = logo if logo.mode == 'RGBA' else None
        bordered_logo.paste(logo, (border_width, border_width), mask)
        
        return bordered_logo

    def apply_circular_mask(
        self,
        logo: Image.Image
    ) -> Image.Image:
        """Apply circular mask to logo image for modern appearance.
        
        Converts the logo to RGBA mode (if not already), creates a circular mask
        using the smaller dimension as the diameter, and applies the mask to make
        corners transparent.
        
        Args:
            logo: PIL Image object to apply circular mask to
            
        Returns:
            PIL Image object in RGBA mode with circular mask applied
        """
        # Convert to RGBA for transparency support
        logo = logo.convert('RGBA')
        
        # Create circular mask with same size as logo
        mask = Image.new('L', logo.size, 0)  # 'L' mode for grayscale mask
        draw = ImageDraw.Draw(mask)
        
        # Calculate circle diameter (use smaller dimension)
        diameter = min(logo.width, logo.height)
        
        # Draw filled circle (white = 255 = opaque, black = 0 = transparent)
        # Center the circle in the image
        left = (logo.width - diameter) // 2
        top = (logo.height - diameter) // 2
        right = left + diameter
        bottom = top + diameter
        draw.ellipse((left, top, right, bottom), fill=255)
        
        # Apply mask to logo's alpha channel
        logo.putalpha(mask)
        
        return logo
