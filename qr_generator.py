#!/usr/bin/env python3

import qrcode
import sys
import os
from datetime import datetime
from urllib.parse import urlparse

def generate_qr_code(url, output_dir="qr_codes"):
    """
    Generate a QR code for the given URL and save it as a PNG file.
    
    Args:
        url (str): The URL to encode in the QR code
        output_dir (str): Directory to save the QR code images
    
    Returns:
        str: Path to the saved QR code image
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    
    qr.add_data(url)
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="black", back_color="white")
    
    parsed_url = urlparse(url)
    domain = parsed_url.netloc.replace(".", "_") if parsed_url.netloc else "unknown"
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{domain}_{timestamp}.png"
    filepath = os.path.join(output_dir, filename)
    
    img.save(filepath)
    
    return filepath

def main():
    if len(sys.argv) < 2:
        url = "https://www.youtube.com/@ramon-figueiredo"
        print(f"No URL provided, using default: {url}")
    else:
        url = sys.argv[1]
    
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
    
    try:
        filepath = generate_qr_code(url)
        print(f"QR code generated successfully!")
        print(f"URL: {url}")
        print(f"Saved to: {filepath}")
    except Exception as e:
        print(f"Error generating QR code: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()