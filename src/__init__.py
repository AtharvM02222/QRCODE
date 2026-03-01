"""Custom QR Code Generator - A secure, local QR code generation system with logo embedding."""

__version__ = "1.0.0"

from .models import QRConfig, QRGenerationResult
from .qr_engine import QREngine
from .qr_code_generator import QRCodeGenerator

__all__ = [
    "QRConfig",
    "QRGenerationResult",
    "QREngine",
    "QRCodeGenerator",
]
