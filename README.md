# QR Code Generator

A Python script that generates QR codes from URLs and saves them as PNG images.

## Features
- Generate QR codes from any URL
- Automatic filename generation with domain and timestamp
- Default URL: https://www.youtube.com/@ramon-figueiredo

## Usage
```bash
# With custom URL
python qr_generator.py URL

# Using default URL
python qr_generator.py
```

## Requirements
- Python 3
- qrcode
- Pillow

## Output
QR codes are saved in the `qr_codes/` directory with format: `domain_YYYYMMDD_HHMMSS.png`