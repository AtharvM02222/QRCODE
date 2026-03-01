"""Data models for QR code generation configuration and results."""

from dataclasses import dataclass
from typing import Optional, Tuple
import qrcode


@dataclass
class QRConfig:
    """Configuration for QR code generation.
    
    Attributes:
        error_correction: QR code error correction level (L, M, Q, or H)
        box_size: Size of each box in pixels (must be positive)
        border: Border size in boxes (must be non-negative)
        fill_color: QR code foreground color (hex code or color name)
        back_color: QR code background color (hex code or color name)
        logo_size_ratio: Logo size as ratio of QR code (0.0-0.4)
        logo_border_width: White border around logo in pixels
        logo_border_color: Border color (usually white)
        circular_mask: Apply circular mask to logo (default: False)
    """
    
    error_correction: int
    box_size: int
    border: int
    fill_color: str
    back_color: str
    logo_size_ratio: float
    logo_border_width: int
    logo_border_color: str
    circular_mask: bool = False
    
    def __post_init__(self):
        """Validate configuration parameters after initialization."""
        self._validate_error_correction()
        self._validate_box_size()
        self._validate_border()
        self._validate_logo_size_ratio()
    
    def _validate_error_correction(self):
        """Validate error correction level is one of L, M, Q, or H."""
        valid_levels = {
            qrcode.constants.ERROR_CORRECT_L,
            qrcode.constants.ERROR_CORRECT_M,
            qrcode.constants.ERROR_CORRECT_Q,
            qrcode.constants.ERROR_CORRECT_H
        }
        
        if self.error_correction not in valid_levels:
            raise ValueError(
                f"error_correction must be one of ERROR_CORRECT_L (7%), "
                f"ERROR_CORRECT_M (15%), ERROR_CORRECT_Q (25%), or ERROR_CORRECT_H (30%). "
                f"Got: {self.error_correction}"
            )
    
    def _validate_box_size(self):
        """Validate box_size is a positive integer."""
        if not isinstance(self.box_size, int) or self.box_size <= 0:
            raise ValueError(
                f"box_size must be a positive integer. Got: {self.box_size}"
            )
    
    def _validate_border(self):
        """Validate border is a non-negative integer."""
        if not isinstance(self.border, int) or self.border < 0:
            raise ValueError(
                f"border must be a non-negative integer. Got: {self.border}"
            )
    
    def _validate_logo_size_ratio(self):
        """Validate logo_size_ratio is between 0.0 and 0.4."""
        if not isinstance(self.logo_size_ratio, (int, float)):
            raise ValueError(
                f"logo_size_ratio must be a number. Got: {type(self.logo_size_ratio)}"
            )
        
        if not (0.0 <= self.logo_size_ratio <= 0.4):
            raise ValueError(
                f"logo_size_ratio must be between 0.0 and 0.4 to maintain scannability. "
                f"Got: {self.logo_size_ratio}"
            )


@dataclass
class QRGenerationResult:
    """Result of QR code generation.
    
    Attributes:
        success: Whether generation was successful
        output_path: Path to generated QR code file (required if success is True)
        qr_size: Dimensions of generated QR code (width, height)
        data_length: Length of input data
        has_logo: Whether a logo was embedded
        error_message: Error description (required if success is False)
    """
    
    success: bool
    output_path: Optional[str]
    qr_size: Optional[Tuple[int, int]]
    data_length: int
    has_logo: bool
    error_message: Optional[str] = None
    
    def __post_init__(self):
        """Validate result fields after initialization."""
        self._validate_success_requires_output_path()
        self._validate_failure_requires_error_message()
    
    def _validate_success_requires_output_path(self):
        """Validate that output_path is present when success is True."""
        if self.success and not self.output_path:
            raise ValueError(
                "output_path is required when success is True"
            )
    
    def _validate_failure_requires_error_message(self):
        """Validate that error_message is present when success is False."""
        if not self.success and not self.error_message:
            raise ValueError(
                "error_message is required when success is False"
            )
