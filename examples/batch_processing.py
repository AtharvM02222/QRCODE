"""Batch processing examples for the Custom QR Code Generator.

This script demonstrates how to generate multiple QR codes efficiently:
1. Batch generation without logos (product catalog)
2. Batch generation with logos (marketing materials)
3. Error handling with mixed valid/invalid inputs
4. Large batch processing (performance demonstration)

Batch processing is ideal for:
- Product catalogs with many items
- Event materials (tickets, badges, etc.)
- Marketing campaigns with multiple URLs
- Any scenario requiring many QR codes at once
"""

import sys
import os

# Add parent directory to path to import src modules
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import qrcode
from src import QRCodeGenerator, QRConfig


def example_1_product_catalog():
    """Generate QR codes for a product catalog without logos.
    
    This is useful when you need simple QR codes for many products.
    Each QR code gets a unique filename (qr_code_1.png, qr_code_2.png, etc.)
    """
    print("\n" + "=" * 70)
    print("Example 1: Product Catalog (No Logo)")
    print("=" * 70)
    
    # Create configuration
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
    
    generator = QRCodeGenerator(config)
    
    # Product URLs to encode
    product_urls = [
        "https://robonexus.com/products/robot-arm-v1",
        "https://robonexus.com/products/robot-arm-v2",
        "https://robonexus.com/products/sensor-kit-pro",
        "https://robonexus.com/products/control-board-x1",
        "https://robonexus.com/products/power-supply-500w"
    ]
    
    print(f"Generating {len(product_urls)} QR codes for products...")
    
    # Generate batch
    results = generator.generate_batch(
        data_list=product_urls,
        output_dir="output/batch_products"
    )
    
    # Report results
    success_count = sum(1 for r in results if r.success)
    print(f"\n✓ Generated {success_count}/{len(results)} QR codes successfully")
    
    for i, result in enumerate(results, 1):
        if result.success:
            filename = os.path.basename(result.output_path)
            print(f"  {i}. {filename} - Size: {result.qr_size}")
        else:
            print(f"  {i}. Failed: {result.error_message}")


def example_2_marketing_with_logo():
    """Generate branded QR codes for marketing materials.
    
    This demonstrates batch generation with a logo embedded in all QR codes.
    Perfect for business cards, flyers, posters, etc.
    """
    print("\n" + "=" * 70)
    print("Example 2: Marketing Materials (With Logo)")
    print("=" * 70)
    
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
    
    generator = QRCodeGenerator(config)
    
    # Marketing URLs
    marketing_urls = [
        "https://robonexus.com/contact",
        "https://robonexus.com/about",
        "https://robonexus.com/careers",
        "https://robonexus.com/newsletter"
    ]
    
    # Check for logo
    logo_path = "output/demo_logo.png"
    if not os.path.exists(logo_path):
        print(f"⚠ Logo not found: {logo_path}")
        print("  Skipping this example. Run demo scripts first.")
        return
    
    print(f"Generating {len(marketing_urls)} branded QR codes...")
    
    # Generate batch with logo
    results = generator.generate_batch(
        data_list=marketing_urls,
        output_dir="output/batch_marketing",
        logo_path=logo_path
    )
    
    # Report results
    success_count = sum(1 for r in results if r.success)
    print(f"\n✓ Generated {success_count}/{len(results)} branded QR codes")
    
    for i, result in enumerate(results, 1):
        if result.success:
            filename = os.path.basename(result.output_path)
            print(f"  {i}. {filename} - Logo: {result.has_logo}, Size: {result.qr_size}")
        else:
            print(f"  {i}. Failed: {result.error_message}")


def example_3_error_handling():
    """Demonstrate error handling with mixed valid/invalid inputs.
    
    This shows that batch processing continues even when some items fail.
    Failed items don't stop the processing of valid items.
    """
    print("\n" + "=" * 70)
    print("Example 3: Error Handling (Mixed Valid/Invalid)")
    print("=" * 70)
    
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
    
    generator = QRCodeGenerator(config)
    
    # Mix of valid and invalid data
    mixed_data = [
        "https://robonexus.com/valid-url-1",
        "",  # Invalid: empty string
        "https://robonexus.com/valid-url-2",
        "   ",  # Invalid: whitespace only
        "https://robonexus.com/valid-url-3",
        "https://robonexus.com/valid-url-4"
    ]
    
    print(f"Processing {len(mixed_data)} items (some invalid)...")
    
    # Generate batch
    results = generator.generate_batch(
        data_list=mixed_data,
        output_dir="output/batch_mixed"
    )
    
    # Analyze results
    success_count = sum(1 for r in results if r.success)
    failure_count = sum(1 for r in results if not r.success)
    
    print(f"\nResults:")
    print(f"  ✓ Successes: {success_count}")
    print(f"  ✗ Failures: {failure_count}")
    print(f"  Total: {len(results)}")
    
    print("\nDetailed breakdown:")
    for i, result in enumerate(results, 1):
        if result.success:
            filename = os.path.basename(result.output_path)
            print(f"  {i}. ✓ {filename}")
        else:
            print(f"  {i}. ✗ {result.error_message}")
    
    print("\nKey Point: Valid items were processed despite failures!")


def example_4_large_batch():
    """Generate a large batch of QR codes to demonstrate performance.
    
    This shows that the system can handle many QR codes efficiently.
    Useful for large-scale operations like event ticketing.
    """
    print("\n" + "=" * 70)
    print("Example 4: Large Batch Processing (100 QR Codes)")
    print("=" * 70)
    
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
    
    generator = QRCodeGenerator(config)
    
    # Generate 100 unique URLs
    large_batch = [
        f"https://robonexus.com/event/ticket/{i:04d}"
        for i in range(1, 101)
    ]
    
    print(f"Generating {len(large_batch)} QR codes...")
    print("This may take a few seconds...")
    
    # Generate batch
    results = generator.generate_batch(
        data_list=large_batch,
        output_dir="output/batch_large"
    )
    
    # Report results
    success_count = sum(1 for r in results if r.success)
    failure_count = sum(1 for r in results if not r.success)
    
    print(f"\n✓ Completed!")
    print(f"  Generated: {success_count} QR codes")
    print(f"  Failed: {failure_count} QR codes")
    print(f"  Output: output/batch_large/")
    
    # Show sample of generated files
    print("\nSample of generated files:")
    for i in [0, 24, 49, 74, 99]:
        if i < len(results) and results[i].success:
            filename = os.path.basename(results[i].output_path)
            print(f"  • {filename}")


def main():
    """Run all batch processing examples."""
    print("\n" + "=" * 70)
    print("Custom QR Code Generator - Batch Processing Examples")
    print("=" * 70)
    print("\nBatch processing allows you to generate many QR codes efficiently.")
    print("Perfect for product catalogs, events, and marketing campaigns.\n")
    
    # Run examples
    example_1_product_catalog()
    example_2_marketing_with_logo()
    example_3_error_handling()
    example_4_large_batch()
    
    # Summary
    print("\n" + "=" * 70)
    print("All Batch Examples Completed!")
    print("=" * 70)
    print("\nGenerated Directories:")
    print("  • output/batch_products/ - Product catalog QR codes")
    print("  • output/batch_marketing/ - Branded marketing QR codes")
    print("  • output/batch_mixed/ - Mixed valid/invalid example")
    print("  • output/batch_large/ - 100 QR codes for performance demo")
    print("\nKey Features Demonstrated:")
    print("  ✓ Efficient batch processing")
    print("  ✓ Optional logo embedding for all QR codes")
    print("  ✓ Error isolation (failures don't stop processing)")
    print("  ✓ Unique filenames for each QR code")
    print("  ✓ Results returned in same order as inputs")
    print("  ✓ Scalable to hundreds of QR codes")
    print("\nSecurity Note:")
    print("  All QR codes generated locally - no data sent to external services.")


if __name__ == "__main__":
    main()
