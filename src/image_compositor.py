"""Image composition component for combining QR codes with logos."""

from typing import Optional, Tuple
from PIL import Image


class ImageCompositor:
    """Composite final QR code with embedded logo.
    
    This class provides static methods for compositing images together,
    specifically for embedding logos into QR codes at calculated positions.
    All methods are static as they don't require instance state.
    """
    
    @staticmethod
    def calculate_center_position(
        qr_size: Tuple[int, int],
        logo_size: Tuple[int, int]
    ) -> Tuple[int, int]:
        """Calculate center position for logo placement.
        
        Computes the (x, y) coordinates where the logo should be placed
        to center it within the QR code image.
        
        Args:
            qr_size: Tuple of (width, height) of the QR code in pixels
            logo_size: Tuple of (width, height) of the logo in pixels
            
        Returns:
            Tuple of (x, y) coordinates for top-left corner of logo placement
            
        Example:
            >>> ImageCompositor.calculate_center_position((400, 400), (100, 100))
            (150, 150)
        """
        qr_width, qr_height = qr_size
        logo_width, logo_height = logo_size
        
        # Calculate center position
        x = (qr_width - logo_width) // 2
        y = (qr_height - logo_height) // 2
        
        return (x, y)
    
    @staticmethod
    def embed_logo(
        base_qr: Image.Image,
        logo: Image.Image,
        position: Optional[Tuple[int, int]] = None
    ) -> Image.Image:
        """Embed logo into QR code at specified position.
        
        Creates a copy of the base QR code and pastes the logo onto it at the
        specified position. If no position is provided, the logo is centered.
        Supports both rectangular and circular (RGBA with transparency) logos.
        
        Args:
            base_qr: PIL Image object of the base QR code
            logo: PIL Image object of the logo to embed
            position: Optional tuple of (x, y) coordinates for logo placement.
                     If None, logo is centered automatically.
            
        Returns:
            New PIL Image object with logo embedded (base_qr is not mutated)
            
        Raises:
            ValueError: If logo dimensions exceed QR code dimensions
        """
        # Validate logo fits within QR code
        if logo.width > base_qr.width or logo.height > base_qr.height:
            raise ValueError(
                f"Logo dimensions ({logo.width}x{logo.height}) exceed "
                f"QR code dimensions ({base_qr.width}x{base_qr.height})"
            )
        
        # Create a copy of base QR to avoid mutation
        final_qr = base_qr.copy()
        
        # Calculate center position if not provided
        if position is None:
            position = ImageCompositor.calculate_center_position(
                (base_qr.width, base_qr.height),
                (logo.width, logo.height)
            )
        
        # Paste logo onto QR code
        # If logo has alpha channel (RGBA mode), use it as mask for transparency
        mask = logo if logo.mode == 'RGBA' else None
        final_qr.paste(logo, position, mask)
        
        return final_qr
