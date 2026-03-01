"""Basic usage examples for the Custom QR Code Generator.

This script demonstrates the fundamental capabilities of the QR code generator:
1. Basic QR code generation without logo
2. QR code with embedded logo
3. Custom configuration options

Run this script to see the QR code generator in action.
"""

import sys
import os

# Add parent directory to path to import src modules
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import qrcode
from src import QRCodeGenerator, QRConfig


def example_1_basic_qr():
    """Generate a simple QR code without any logo.
    
    This is the most basic usage - just encode data into a QR code.
    Perfect for quick QR codes where branding isn't needed.
    """
    print("\n" + "=" * 70)
    print("Example 1: Basic QR Code (No Logo)")
    print("=" * 70)
    
    # Create a standard configuration
    config = QRConfig(
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
        fill_color="black",
        back_color="white",
        logo_size_ratio=0.3,
        logo_border_width=10,
        logo_border_color="white"
    )
    
    # Initialize the generator
    generator = QRCodeGenerator(config)
    
    # Generate QR code
    result = generator.generate_qr(
        data="https://robonexus.com",
        output_path="output/basic_qr_example.png"
    )
    
    # Check result
    if result.success:
        print(f"✓ Success! QR code saved to: {result.output_path}")
        print(f"  QR Code Size: {result.qr_size}")
        print(f"  Data Length: {result.data_length} characters")
        print(f"  Has Logo: {result.has_logo}")
    else:
        print(f"✗ Failed: {result.error_message}")


def example_2_qr_with_logo():
    """Generate a QR code with an embedded logo.
    
    This demonstrates logo embedding - the logo is automatically resized,
    centered, and given a white border for contrast. The QR code remains
    scannable thanks to high error correction.
    """
    print("\n" + "=" * 70)
    print("Example 2: QR Code with Embedded Logo")
    print("=" * 70)
    
    # Same configuration as before
    config = QRConfig(
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
        fill_color="black",
        back_color="white",
        logo_size_ratio=0.3,  # Logo will be 30% of QR code size
        logo_border_width=10,
        logo_border_color="white"
    )
    
    generator = QRCodeGenerator(config)
    
    # Check if a demo logo exists
    logo_path = "output/demo_logo.png"
    if not os.path.exists(logo_path):
        print(f"⚠ Logo file not found: {logo_path}")
        print("  Skipping this example. Run demo scripts first to create logos.")
        return
    
    # Generate QR code with logo
    result = generator.generate_qr(
        data="https://robonexus.com/products",
        output_path="output/logo_qr_example.png",
        logo_path=logo_path
    )
    
    if result.success:
        print(f"✓ Success! QR code with logo saved to: {result.output_path}")
        print(f"  QR Code Size: {result.qr_size}")
        print(f"  Data: https://robonexus.com/products")
        print(f"  Logo Embedded: {result.has_logo}")
        print(f"  Logo Size Ratio: {config.logo_size_ratio * 100}%")
    else:
        print(f"✗ Failed: {result.error_message}")


def example_3_custom_configuration():
    """Generate a QR code with custom styling.
    
    This shows how to customize the QR code appearance:
    - Larger box size for bigger QR codes
    - Smaller border for compact appearance
    - Custom colors (dark gray instead of black)
    - Smaller logo ratio
    - Thicker logo border
    """
    print("\n" + "=" * 70)
    print("Example 3: Custom Configuration")
    print("=" * 70)
    
    # Create custom configuration
    custom_config = QRConfig(
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=15,           # Larger boxes = bigger QR code
        border=2,              # Smaller border = more compact
        fill_color="#1a1a1a",  # Dark gray instead of black
        back_color="#ffffff",  # White background
        logo_size_ratio=0.25,  # Smaller logo (25% instead of 30%)
        logo_border_width=15,  # Thicker white border around logo
        logo_border_color="white"
    )
    
    generator = QRCodeGenerator(custom_config)
    
    # Check for logo
    logo_path = "output/demo_logo.png"
    if not os.path.exists(logo_path):
        logo_path = None
        print("⚠ Logo not found, generating without logo")
    
    # Generate with custom config
    result = generator.generate_qr(
        data="Contact: info@robonexus.com",
        output_path="output/custom_qr_example.png",
        logo_path=logo_path
    )
    
    if result.success:
        print(f"✓ Success! Custom QR code saved to: {result.output_path}")
        print(f"  QR Code Size: {result.qr_size}")
        print(f"  Custom Settings:")
        print(f"    - Box Size: {custom_config.box_size}px")
        print(f"    - Border: {custom_config.border} boxes")
        print(f"    - Fill Color: {custom_config.fill_color}")
        print(f"    - Logo Ratio: {custom_config.logo_size_ratio * 100}%")
        print(f"    - Logo Border: {custom_config.logo_border_width}px")
    else:
        print(f"✗ Failed: {result.error_message}")


def main():
    """Run all basic usage examples."""
    print("\n" + "=" * 70)
    print("Custom QR Code Generator - Basic Usage Examples")
    print("=" * 70)
    print("\nThis script demonstrates the fundamental features of the QR generator.")
    print("Each example shows a different aspect of the system.\n")
    
    # Run examples
    example_1_basic_qr()
    example_2_qr_with_logo()
    example_3_custom_configuration()
    
    # Summary
    print("\n" + "=" * 70)
    print("All Examples Completed!")
    print("=" * 70)
    print("\nGenerated Files:")
    print("  • output/basic_qr_example.png - Simple QR code")
    print("  • output/logo_qr_example.png - QR code with logo")
    print("  • output/custom_qr_example.png - Custom styled QR code")
    print("\nNext Steps:")
    print("  • Scan the QR codes with your phone to verify they work")
    print("  • Try batch_processing.py for generating multiple QR codes")
    print("  • Try circular_masking.py for circular logo effects")
    print("\nSecurity Note:")
    print("  All QR codes are generated locally without any network requests.")
    print("  Your data and logos never leave your computer.")


if __name__ == "__main__":
    main()
