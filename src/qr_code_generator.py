"""Main orchestrator for QR code generation with optional logo embedding."""

import os
from typing import Optional
from PIL import Image

from .models import QRConfig, QRGenerationResult
from .qr_engine import QREngine
from .logo_embedder import LogoEmbedder
from .image_compositor import ImageCompositor
from .validators import (
    validate_data,
    validate_logo_path,
    validate_output_path,
    validate_image_format
)


class QRCodeGenerator:
    """Main orchestrator that coordinates QR code generation with logo embedding.
    
    This class is the primary user-facing interface for generating QR codes.
    It coordinates all components (QREngine, LogoEmbedder, ImageCompositor, validators)
    to generate QR codes with optional logo embedding and circular masking.
    
    Attributes:
        config: QRConfig object containing all configuration parameters
        qr_engine: QREngine instance for base QR code generation
        logo_embedder: LogoEmbedder instance for logo processing
    """
    
    def __init__(self, config: QRConfig):
        """Initialize generator with configuration.
        
        Args:
            config: QRConfig object with all configuration parameters
        """
        self.config = config
        
        # Initialize QREngine with config parameters
        self.qr_engine = QREngine(
            error_correction=config.error_correction,
            box_size=config.box_size,
            border=config.border
        )
        
        # Initialize LogoEmbedder with config parameters
        self.logo_embedder = LogoEmbedder(
            logo_size_ratio=config.logo_size_ratio,
            circular_mask=config.circular_mask
        )
    
    def generate_qr(
        self,
        data: str,
        output_path: str,
        logo_path: Optional[str] = None
    ) -> QRGenerationResult:
        """Generate QR code with optional logo embedding.
        
        This is the main method that orchestrates the entire QR code generation
        workflow including validation, QR generation, logo embedding, and file output.
        
        Args:
            data: String data to encode in the QR code
            output_path: Path where the QR code will be saved (must end with .png)
            logo_path: Optional path to logo image file for embedding
            
        Returns:
            QRGenerationResult object with success status and metadata
        """
        # Phase 1: Validation
        # Validate input data
        is_valid, error_msg = validate_data(data)
        if not is_valid:
            return QRGenerationResult(
                success=False,
                output_path=None,
                qr_size=None,
                data_length=len(data) if data else 0,
                has_logo=False,
                error_message=error_msg
            )
        
        # Validate logo path if provided
        if logo_path:
            is_valid, error_msg = validate_logo_path(logo_path)
            if not is_valid:
                return QRGenerationResult(
                    success=False,
                    output_path=None,
                    qr_size=None,
                    data_length=len(data),
                    has_logo=False,
                    error_message=error_msg
                )
            
            # Validate logo image format
            is_valid, error_msg = validate_image_format(logo_path)
            if not is_valid:
                return QRGenerationResult(
                    success=False,
                    output_path=None,
                    qr_size=None,
                    data_length=len(data),
                    has_logo=False,
                    error_message=error_msg
                )
        
        # Validate output path
        is_valid, error_msg = validate_output_path(output_path)
        if not is_valid:
            return QRGenerationResult(
                success=False,
                output_path=None,
                qr_size=None,
                data_length=len(data),
                has_logo=False,
                error_message=error_msg
            )
        
        # Phase 2: QR Generation
        try:
            base_qr = self.qr_engine.create_base_qr(data)
        except Exception as e:
            return QRGenerationResult(
                success=False,
                output_path=None,
                qr_size=None,
                data_length=len(data),
                has_logo=False,
                error_message=f"Failed to generate QR code: {str(e)}"
            )
        
        # Phase 3: Logo Embedding (if logo_path provided)
        final_qr = base_qr
        if logo_path:
            try:
                # Load and resize logo
                logo = self.logo_embedder.load_and_resize_logo(
                    logo_path,
                    base_qr.size
                )
                
                # Apply circular mask if enabled
                if self.config.circular_mask:
                    logo = self.logo_embedder.apply_circular_mask(logo)
                
                # Add border around logo
                logo = self.logo_embedder.add_border_to_logo(
                    logo,
                    self.config.logo_border_width,
                    self.config.logo_border_color
                )
                
                # Embed logo into QR code
                final_qr = ImageCompositor.embed_logo(base_qr, logo)
                
            except Exception as e:
                return QRGenerationResult(
                    success=False,
                    output_path=None,
                    qr_size=base_qr.size,
                    data_length=len(data),
                    has_logo=False,
                    error_message=f"Failed to embed logo: {str(e)}"
                )
        
        # Phase 4: File Output
        try:
            # Create output directory if it doesn't exist
            output_dir = os.path.dirname(output_path)
            if output_dir and not os.path.exists(output_dir):
                os.makedirs(output_dir, exist_ok=True)
            
            # Save final image to output path in PNG format
            final_qr.save(output_path, format='PNG')
            
            # Return success result with metadata
            return QRGenerationResult(
                success=True,
                output_path=os.path.abspath(output_path),
                qr_size=final_qr.size,
                data_length=len(data),
                has_logo=logo_path is not None,
                error_message=None
            )
            
        except Exception as e:
            return QRGenerationResult(
                success=False,
                output_path=None,
                qr_size=final_qr.size,
                data_length=len(data),
                has_logo=logo_path is not None,
                error_message=f"Failed to save QR code: {str(e)}"
            )

    def generate_batch(
        self,
        data_list: list[str],
        output_dir: str,
        logo_path: Optional[str] = None
    ) -> list[QRGenerationResult]:
        """Generate multiple QR codes in batch.

        This method processes a list of data items and generates one QR code for each.
        It continues processing even if individual items fail, ensuring all items are
        attempted. If a logo is provided, it will be applied to all generated QR codes.

        Args:
            data_list: List of string data items to encode in QR codes
            output_dir: Directory where QR codes will be saved
            logo_path: Optional path to logo image file for embedding in all QR codes

        Returns:
            List of QRGenerationResult objects (one per input item, in same order)
        """
        # Validate output directory exists or create it
        try:
            if not os.path.exists(output_dir):
                os.makedirs(output_dir, exist_ok=True)
        except Exception as e:
            # If we can't create the directory, return error results for all items
            error_msg = f"Failed to create output directory: {str(e)}"
            return [
                QRGenerationResult(
                    success=False,
                    output_path=None,
                    qr_size=None,
                    data_length=len(data) if data else 0,
                    has_logo=False,
                    error_message=error_msg
                )
                for data in data_list
            ]

        # Collect all results
        results = []

        # Iterate through data_list with enumerate for unique filenames
        for index, data in enumerate(data_list):
            # Generate unique filename (1-indexed for user-friendliness)
            output_path = os.path.join(output_dir, f"qr_code_{index + 1}.png")

            # Call generate_qr for each item
            result = self.generate_qr(data, output_path, logo_path)

            # Collect result (continue even if this one failed)
            results.append(result)

        # Return list of results in same order as inputs
        return results

