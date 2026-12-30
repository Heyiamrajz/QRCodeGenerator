# QR Code Generator

Create and download PNG QR codes — in your browser or from Python.

**[Open the browser app](https://heyiamrajz.github.io/QRCodeGenerator/)** —
everything runs on your device; nothing is uploaded.

## Features

- Encode any link or short text
- Optional caption printed above the code (Python version)
- Clean, printable PNG output with proper quiet-zone border
- Friendly errors for empty or over-long input

## Python version

```bash
python -m pip install -r requirements.txt
python qr_generator.py            # plain QR code -> generatedqr.png
python qr_generator_with_text.py  # QR code with caption -> Generated_QR.png
```

## Structure

- `site/` — browser app (HTML/CSS/JS), published with GitHub Pages
- `qr_generator.py`, `qr_generator_with_text.py` — Python CLI tools
- `requirements.txt` — `qrcode[pil]` and Pillow

By [Rajesh Dhakal](https://github.com/Heyiamrajz) · Instagram [@rajz_dkl](https://www.instagram.com/rajz_dkl)
