import qrcode


def generate(data, output="generatedqr.png"):
    if not data.strip():
        raise ValueError("Enter a link or text to encode.")
    qr = qrcode.QRCode(box_size=8, border=4)
    qr.add_data(data)
    qr.make(fit=True)
    image = qr.make_image(fill_color="black", back_color="white").convert("RGB")
    image.save(output)


def main():
    data = input("Enter the link or text to encode: ")
    try:
        generate(data)
    except (ValueError, qrcode.exceptions.DataOverflowError) as error:
        raise SystemExit(str(error) or "The text is too long for a QR code.")
    print("Saved generatedqr.png")


if __name__ == "__main__":
    main()
