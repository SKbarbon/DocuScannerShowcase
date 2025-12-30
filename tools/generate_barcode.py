import qrcode
import base64
from io import BytesIO
from qrcode.constants import ERROR_CORRECT_Q

def generate_qr_base64(data: str) -> str:
    qr = qrcode.QRCode(
        version=None,                 # auto size
        error_correction=ERROR_CORRECT_Q,
        box_size=10,
        border=4
    )

    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")

    buffer = BytesIO()
    img.save(buffer, format="PNG")
    buffer.seek(0)

    return base64.b64encode(buffer.read()).decode("utf-8")