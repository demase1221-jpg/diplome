import os
import qrcode


def generate_qr(data, filename):

    os.makedirs(
        "static/qr/generated",
        exist_ok=True
    )

    img = qrcode.make(data)

    save_path = os.path.join(
        "static",
        "qr",
        "generated",
        filename
    )

    img.save(save_path)