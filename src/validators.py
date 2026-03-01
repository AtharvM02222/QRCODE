"""
Input validation helper functions for QR code generation.

This module provides validation functions for user inputs including data strings,
file paths, and image formats. Each function returns a tuple of (is_valid, error_message).
"""

import os
from pathlib import Path
from typing import Tuple, Optional


# Supported image formats for logo embedding
SUPPORTED_IMAGE_FORMATS = {'.png', '.jpg', '.jpeg', '.bmp', '.gif', '.tiff', '.webp'}


def validate_data(data: str) -> Tuple[bool, Optional[str]]:
    """
    Validate that data is non-empty and not just whitespace.
    
    Args:
        data: The data string to encode in the QR code
        
    Returns:
        Tuple of (is_valid, error_message):
        - (True, None) if data is valid
        - (False, error_message) if data is invalid
        
    Validates: Requirements 3.1
    """
    if data is None:
        return False, "Data cannot be None"
    
    if not isinstance(data, str):
        return False, f"Data must be a string, got {type(data).__name__}"
    
    if len(data) == 0:
        return False, "Data cannot be empty"
    
    if len(data.strip()) == 0:
        return False, "Data cannot be only whitespace"
    
    # Check if data exceeds QR code capacity (approximately 4296 characters for alphanumeric)
    # Using a conservative limit of 3000 characters to ensure reliability
    if len(data) > 3000:
        return False, f"Data exceeds QR code capacity: {len(data)} characters (maximum: 3000)"
    
    return True, None


def validate_logo_path(logo_path: str) -> Tuple[bool, Optional[str]]:
    """
    Validate that logo file exists and is accessible.
    
    Args:
        logo_path: Path to the logo image file
        
    Returns:
        Tuple of (is_valid, error_message):
        - (True, None) if logo path is valid
        - (False, error_message) if logo path is invalid
        
    Validates: Requirements 3.2
    """
    if logo_path is None:
        return False, "Logo path cannot be None"
    
    if not isinstance(logo_path, str):
        return False, f"Logo path must be a string, got {type(logo_path).__name__}"
    
    if len(logo_path.strip()) == 0:
        return False, "Logo path cannot be empty"
    
    # Check if file exists
    if not os.path.exists(logo_path):
        return False, f"Logo file does not exist: {logo_path}"
    
    # Check if it's a file (not a directory)
    if not os.path.isfile(logo_path):
        return False, f"Logo path is not a file: {logo_path}"
    
    # Check if file is readable
    if not os.access(logo_path, os.R_OK):
        return False, f"Logo file is not readable: {logo_path}"
    
    return True, None


def validate_output_path(output_path: str) -> Tuple[bool, Optional[str]]:
    """
    Validate that output path is valid and directory is writable.
    
    Args:
        output_path: Path where the QR code will be saved
        
    Returns:
        Tuple of (is_valid, error_message):
        - (True, None) if output path is valid
        - (False, error_message) if output path is invalid
        
    Validates: Requirements 3.5
    """
    if output_path is None:
        return False, "Output path cannot be None"
    
    if not isinstance(output_path, str):
        return False, f"Output path must be a string, got {type(output_path).__name__}"
    
    if len(output_path.strip()) == 0:
        return False, "Output path cannot be empty"
    
    # Get the directory path
    output_dir = os.path.dirname(output_path)
    
    # If no directory specified, use current directory
    if not output_dir:
        output_dir = "."
    
    # Check if directory exists
    if not os.path.exists(output_dir):
        # Directory doesn't exist, but that's okay - we'll create it
        # Check if parent directory exists and is writable
        parent_dir = os.path.dirname(output_dir)
        if parent_dir and not os.path.exists(parent_dir):
            return False, f"Parent directory does not exist: {parent_dir}"
        
        # Check if we can write to parent directory
        check_dir = parent_dir if parent_dir else "."
        if not os.access(check_dir, os.W_OK):
            return False, f"Cannot create directory (no write permission): {output_dir}"
    else:
        # Directory exists, check if it's actually a directory
        if not os.path.isdir(output_dir):
            return False, f"Output directory path is not a directory: {output_dir}"
        
        # Check if directory is writable
        if not os.access(output_dir, os.W_OK):
            return False, f"Output directory is not writable: {output_dir}"
    
    # Validate filename has .png extension
    if not output_path.lower().endswith('.png'):
        return False, f"Output path must have .png extension: {output_path}"
    
    return True, None


def validate_image_format(image_path: str) -> Tuple[bool, Optional[str]]:
    """
    Validate that image file has a supported format.
    
    Args:
        image_path: Path to the image file
        
    Returns:
        Tuple of (is_valid, error_message):
        - (True, None) if image format is supported
        - (False, error_message) if image format is unsupported
        
    Validates: Requirements 3.4
    """
    if image_path is None:
        return False, "Image path cannot be None"
    
    if not isinstance(image_path, str):
        return False, f"Image path must be a string, got {type(image_path).__name__}"
    
    if len(image_path.strip()) == 0:
        return False, "Image path cannot be empty"
    
    # Get file extension
    file_ext = Path(image_path).suffix.lower()
    
    if not file_ext:
        return False, f"Image file has no extension: {image_path}"
    
    if file_ext not in SUPPORTED_IMAGE_FORMATS:
        supported_list = ', '.join(sorted(SUPPORTED_IMAGE_FORMATS))
        return False, f"Unsupported image format '{file_ext}'. Supported formats: {supported_list}"
    
    return True, None
