import qrcode
from PIL import Image, ImageDraw, ImageFont


def gen_qrcode(data, message, output="Generated_QR.png"):
    if not data.strip():
        raise ValueError("Enter a link or text to encode.")
    code = qrcode.QRCode(box_size=8, border=4)
    code.add_data(data)
    code.make(fit=True)
    qr = code.make_image(fill_color="black", back_color="white").convert("RGB")
    caption = " ".join(message.split())
    if not caption:
        qr.save(output)
        return True, data

    font = ImageFont.load_default(size=24)
    canvas = Image.new("RGB", (max(qr.width, 600), qr.height + 80), "white")
    canvas.paste(qr, ((canvas.width - qr.width) // 2, 65))
    draw = ImageDraw.Draw(canvas)
    while caption and draw.textlength(caption, font=font) > canvas.width - 32:
        caption = caption[:-1]
    draw.text((canvas.width / 2, 28), caption, fill="black", font=font, anchor="mm")
    canvas.save(output)
    return True, data


def main():
    data = input("Enter data for QR: ")
    caption = input("Enter an optional caption: ")
    try:
        gen_qrcode(data, caption)
    except (ValueError, qrcode.exceptions.DataOverflowError) as error:
        raise SystemExit(str(error) or "The text is too long for a QR code.")
    print("Saved Generated_QR.png")


if __name__ == "__main__":
    main()
