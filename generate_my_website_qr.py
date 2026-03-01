"""Generate QR code for atharvmandlavdiya.me with circular profile image.

This script creates a QR code for your personal website with a circular
profile picture in the center. Replace the logo_path with your actual
profile picture for the final version.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import qrcode
from src import QRCodeGenerator, QRConfig

def main():
    print("=" * 70)
    print("Generating QR Code for atharvmandlavdiya.me")
    print("=" * 70)
    
    # Configuration with circular masking for modern look
    config = QRConfig(
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
        fill_color="black",
        back_color="white",
        logo_size_ratio=0.3,
        logo_border_width=10,
        logo_border_color="white",
        circular_mask=True  # Makes the image circular!
    )
    
    generator = QRCodeGenerator(config)
    
    # Use your actual profile picture
    logo_path = "/Users/atharvmandlavdiya/Desktop/Atharv/Github/Portfolio/Index/MY.png"
    output_path = "/Users/atharvmandlavdiya/Desktop/Atharv/imgs/atharvmandlavdiya_qr.png"
    
    print(f"\nGenerating QR code...")
    print(f"  Website: https://atharvmandlavdiya.me")
    print(f"  Logo: {logo_path}")
    print(f"  Output: {output_path}")
    print(f"  Circular mask: Enabled")
    
    # Generate the QR code
    result = generator.generate_qr(
        data="https://atharvmandlavdiya.me",
        output_path=output_path,
        logo_path=logo_path
    )
    
    if result.success:
        print(f"\n✓ SUCCESS!")
        print(f"  QR code saved to: {result.output_path}")
        print(f"  Size: {result.qr_size}")
        print(f"  Circular logo: {result.has_logo}")
        print(f"\nYour QR code is ready!")
        print(f"  ✓ Uses your profile picture from Portfolio")
        print(f"  ✓ Circular masking applied for modern look")
        print(f"  ✓ Saved to imgs folder")
        print(f"  ✓ Links to https://atharvmandlavdiya.me")
        print(f"\nNext steps:")
        print(f"  1. Scan the QR code with your phone to test it")
        print(f"  2. Use it on business cards, resume, portfolio, etc.")
        print(f"  3. Share it on social media or print materials")
    else:
        print(f"\n✗ FAILED: {result.error_message}")
    
    print("\n" + "=" * 70)

if __name__ == "__main__":
    main()
