"""Core QR code generation engine using qrcode library."""

from typing import Tuple
from PIL import Image
import qrcode


class QREngine:
    """Core QR code generation engine.
    
    This class handles the creation of base QR code images without logo embedding.
    It uses the qrcode library to generate QR codes with configurable error correction,
    box size, and border parameters.
    
    Attributes:
        error_correction: QR code error correction level (L, M, Q, or H)
        box_size: Size of each box in pixels
        border: Border size in boxes
    """
    
    def __init__(self, error_correction: int, box_size: int, border: int):
        """Initialize QR engine with configuration parameters.
        
        Args:
            error_correction: QR code error correction level constant
            box_size: Size of each box in pixels (must be positive)
            border: Border size in boxes (must be non-negative)
        """
        self.error_correction = error_correction
        self.box_size = box_size
        self.border = border
    
    def create_base_qr(self, data: str) -> Image.Image:
        """Create base QR code image without logo.
        
        Generates a QR code from the provided data using the configured parameters.
        The QR code version is automatically determined based on data length.
        
        Args:
            data: String data to encode in the QR code
            
        Returns:
            PIL Image object in RGB mode containing the QR code
            
        Raises:
            ValueError: If data is empty or exceeds QR code capacity
        """
        # Create QR code instance with configuration
        qr = qrcode.QRCode(
            version=None,  # Auto-determine version based on data length
            error_correction=self.error_correction,
            box_size=self.box_size,
            border=self.border
        )
        
        # Add data and generate QR code
        qr.add_data(data)
        qr.make(fit=True)
        
        # Create image and convert to RGB mode
        qr_image = qr.make_image(fill_color="black", back_color="white")
        return qr_image.convert('RGB')
    
    def calculate_optimal_size(self, data: str) -> Tuple[int, int]:
        """Calculate optimal QR code dimensions based on data length.
        
        Determines the appropriate QR code size for the given data while ensuring
        minimum dimensions of 200x200 pixels for readability.
        
        Args:
            data: String data to encode in the QR code
            
        Returns:
            Tuple of (width, height) in pixels
        """
        # Create a temporary QR code to determine optimal size
        qr = qrcode.QRCode(
            version=None,  # Auto-determine version
            error_correction=self.error_correction,
            box_size=self.box_size,
            border=self.border
        )
        
        qr.add_data(data)
        qr.make(fit=True)
        
        # Calculate dimensions
        # QR code size = (version * 4 + 17 + 2 * border) * box_size
        modules = qr.modules_count  # Number of modules (boxes) per side
        total_boxes = modules + 2 * self.border
        dimension = total_boxes * self.box_size
        
        # Ensure minimum dimensions of 200x200 pixels
        dimension = max(dimension, 200)
        
        return (dimension, dimension)
