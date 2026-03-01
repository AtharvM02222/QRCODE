"""Circular masking examples for the Custom QR Code Generator.

This script demonstrates the circular masking feature, which creates
QR codes with circular logos instead of rectangular ones. This is perfect for:
- Personal websites with profile pictures
- Social media QR codes
- Modern, polished branding
- Any scenario where a circular aesthetic is preferred

The circular mask feature:
- Creates a perfect circle from the logo
- Maintains the white border around the circle
- Makes corners transparent for a clean look
- Keeps the QR code fully scannable
"""

import sys
import os

# Add parent directory to path to import src modules
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import qrcode
from src import QRCodeGenerator, QRConfig


def example_1_circular_vs_rectangular():
    """Compare circular and rectangular logo embedding side by side.
    
    This generates two QR codes with the same data and logo:
    - One with circular masking enabled
    - One with rectangular (default) embedding
    
    This makes it easy to see the visual difference.
    """
    print("\n" + "=" * 70)
    print("Example 1: Circular vs Rectangular Comparison")
    print("=" * 70)
    
    # Check for logo
    logo_path = "output/demo_logo.png"
    if not os.path.exists(logo_path):
        print(f"⚠ Logo not found: {logo_path}")
        print("  Please run demo scripts first to create a logo.")
        return
    
    # Configuration for rectangular logo (default)
    rect_config = QRConfig(
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
        fill_color="black",
        back_color="white",
        logo_size_ratio=0.3,
        logo_border_width=10,
        logo_border_color="white",
        circular_mask=False  # Rectangular (default)
    )
    
    # Configuration for circular logo
    circular_config = QRConfig(
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
        fill_color="black",
        back_color="white",
        logo_size_ratio=0.3,
        logo_border_width=10,
        logo_border_color="white",
        circular_mask=True  # Enable circular masking
    )
    
    data = "https://robonexus.com"
    
    # Generate rectangular version
    print("\nGenerating rectangular logo version...")
    rect_generator = QRCodeGenerator(rect_config)
    rect_result = rect_generator.generate_qr(
        data=data,
        output_path="output/comparison_rectangular.png",
        logo_path=logo_path
    )
    
    if rect_result.success:
        print(f"✓ Rectangular: {rect_result.output_path}")
    else:
        print(f"✗ Failed: {rect_result.error_message}")
    
    # Generate circular version
    print("Generating circular logo version...")
    circular_generator = QRCodeGenerator(circular_config)
    circular_result = circular_generator.generate_qr(
        data=data,
        output_path="output/comparison_circular.png",
        logo_path=logo_path
    )
    
    if circular_result.success:
        print(f"✓ Circular: {circular_result.output_path}")
    else:
        print(f"✗ Failed: {circular_result.error_message}")
    
    print("\nComparison complete! Open both files to see the difference.")


def example_2_personal_website():
    """Create a QR code for a personal website with circular profile picture.
    
    This is a common use case - personal websites often use circular
    profile pictures, and this feature makes the QR code match that aesthetic.
    """
    print("\n" + "=" * 70)
    print("Example 2: Personal Website with Circular Profile")
    print("=" * 70)
    
    # Configuration with circular masking
    config = QRConfig(
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
        fill_color="black",
        back_color="white",
        logo_size_ratio=0.3,
        logo_border_width=10,
        logo_border_color="white",
        circular_mask=True  # Enable for profile picture effect
    )
    
    generator = QRCodeGenerator(config)
    
    # Check for logo
    logo_path = "output/demo_logo.png"
    if not os.path.exists(logo_path):
        print(f"⚠ Logo not found: {logo_path}")
        print("  Skipping this example.")
        return
    
    # Generate QR code for personal website
    result = generator.generate_qr(
        data="https://atharvmandlavdiya.me",
        output_path="output/personal_website_qr.png",
        logo_path=logo_path
    )
    
    if result.success:
        print(f"✓ Personal website QR code created!")
        print(f"  Output: {result.output_path}")
        print(f"  URL: https://atharvmandlavdiya.me")
        print(f"  Circular mask: Enabled")
        print(f"  Size: {result.qr_size}")
        print("\nPerfect for business cards, resumes, or portfolio materials!")
    else:
        print(f"✗ Failed: {result.error_message}")


def example_3_social_media_links():
    """Create circular QR codes for social media profiles.
    
    Social media platforms often use circular profile pictures,
    so circular QR codes are a natural fit for social media links.
    """
    print("\n" + "=" * 70)
    print("Example 3: Social Media Links with Circular Logos")
    print("=" * 70)
    
    config = QRConfig(
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
        fill_color="black",
        back_color="white",
        logo_size_ratio=0.3,
        logo_border_width=10,
        logo_border_color="white",
        circular_mask=True
    )
    
    generator = QRCodeGenerator(config)
    
    # Check for logo
    logo_path = "output/demo_logo.png"
    if not os.path.exists(logo_path):
        print(f"⚠ Logo not found: {logo_path}")
        print("  Skipping this example.")
        return
    
    # Social media links
    social_links = [
        ("LinkedIn", "https://linkedin.com/company/robonexus"),
        ("Twitter", "https://twitter.com/robonexus"),
        ("Instagram", "https://instagram.com/robonexus")
    ]
    
    print(f"Generating {len(social_links)} social media QR codes...")
    
    for platform, url in social_links:
        output_path = f"output/social_{platform.lower()}_qr.png"
        result = generator.generate_qr(
            data=url,
            output_path=output_path,
            logo_path=logo_path
        )
        
        if result.success:
            print(f"  ✓ {platform}: {os.path.basename(result.output_path)}")
        else:
            print(f"  ✗ {platform}: {result.error_message}")


def example_4_different_logo_sizes():
    """Demonstrate circular masking with different logo size ratios.
    
    This shows how the circular mask looks with different logo sizes.
    Smaller logos (0.2) are more subtle, larger logos (0.35) are more prominent.
    """
    print("\n" + "=" * 70)
    print("Example 4: Circular Masking with Different Logo Sizes")
    print("=" * 70)
    
    # Check for logo
    logo_path = "output/demo_logo.png"
    if not os.path.exists(logo_path):
        print(f"⚠ Logo not found: {logo_path}")
        print("  Skipping this example.")
        return
    
    # Different logo size ratios
    size_ratios = [0.2, 0.25, 0.3, 0.35]
    
    print(f"Generating QR codes with {len(size_ratios)} different logo sizes...")
    
    for ratio in size_ratios:
        config = QRConfig(
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=10,
            border=4,
            fill_color="black",
            back_color="white",
            logo_size_ratio=ratio,
            logo_border_width=10,
            logo_border_color="white",
            circular_mask=True
        )
        
        generator = QRCodeGenerator(config)
        
        output_path = f"output/circular_size_{int(ratio * 100)}.png"
        result = generator.generate_qr(
            data="https://robonexus.com",
            output_path=output_path,
            logo_path=logo_path
        )
        
        if result.success:
            print(f"  ✓ Logo ratio {ratio * 100}%: {os.path.basename(result.output_path)}")
        else:
            print(f"  ✗ Logo ratio {ratio * 100}%: {result.error_message}")
    
    print("\nCompare the files to see how logo size affects the appearance!")


def main():
    """Run all circular masking examples."""
    print("\n" + "=" * 70)
    print("Custom QR Code Generator - Circular Masking Examples")
    print("=" * 70)
    print("\nCircular masking creates modern, polished QR codes with circular logos.")
    print("Perfect for personal websites, social media, and contemporary branding.\n")
    
    # Run examples
    example_1_circular_vs_rectangular()
    example_2_personal_website()
    example_3_social_media_links()
    example_4_different_logo_sizes()
    
    # Summary
    print("\n" + "=" * 70)
    print("All Circular Masking Examples Completed!")
    print("=" * 70)
    print("\nGenerated Files:")
    print("  • output/comparison_rectangular.png - Rectangular logo")
    print("  • output/comparison_circular.png - Circular logo")
    print("  • output/personal_website_qr.png - Personal website example")
    print("  • output/social_*_qr.png - Social media examples")
    print("  • output/circular_size_*.png - Different logo sizes")
    print("\nKey Features of Circular Masking:")
    print("  ✓ Creates perfect circular logos")
    print("  ✓ Transparent corners for clean appearance")
    print("  ✓ White border maintained around circle")
    print("  ✓ QR code remains fully scannable")
    print("  ✓ Modern, polished aesthetic")
    print("\nWhen to Use Circular Masking:")
    print("  • Personal websites with profile pictures")
    print("  • Social media QR codes")
    print("  • Modern branding requirements")
    print("  • Any scenario preferring circular aesthetics")
    print("\nWhen to Use Rectangular (Default):")
    print("  • Corporate/traditional branding")
    print("  • Logos that are naturally rectangular")
    print("  • Maximum logo visibility needed")


if __name__ == "__main__":
    main()
