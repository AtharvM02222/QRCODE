# Custom QR Code Generator

Generate secure, branded QR codes locally with logo embedding and circular masking. No external services required.

## Features

- **Local Generation**: All QR codes generated on your computer (no external APIs)
- **Logo Embedding**: Automatically embed and resize logos
- **Circular Masking**: Modern circular logo effect for profile pictures
- **Batch Processing**: Generate multiple QR codes at once
- **Secure**: Your data and logos never leave your system

## Quick Start

```python
import qrcode
from src import QRCodeGenerator, QRConfig

# Configure
config = QRConfig(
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

# Generate
generator = QRCodeGenerator(config)
result = generator.generate_qr(
    data="https://yourwebsite.com",
    output_path="output/my_qr.png",
    logo_path="assets/logo.png"
)
```

## Installation

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

### Generate Your Website QR Code

```bash
python generate_my_website_qr.py
```

### Run Examples

```bash
python examples/basic_usage.py
python examples/circular_masking.py
python examples/batch_processing.py
```

## Project Structure

```
QRCODE/
├── src/                    # Core library
├── examples/               # Usage examples
├── assets/                 # Your logos/images
├── output/                 # Generated QR codes
└── generate_my_website_qr.py  # Quick generator script
```

## Why Local Generation?

- **Privacy**: No data sent to external services
- **Security**: Complete control over generation process
- **No Tracking**: Your information stays private
- **Offline**: Works without internet connection

## Requirements

- Python 3.8+
- qrcode[pil] >= 7.4.0
- Pillow >= 10.0.0

## License

For personal and commercial use.

