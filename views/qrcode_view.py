from components.animated_title import AnimatedTitle
from components.view_title import ViewTitle
import flet, os



class QrCodeView (flet.View):
    def __init__ (self, app_class):
        super().__init__()
        self.app_class = app_class
        self.route = "QR Code"

        # Title bar
        self.appbar = flet.AppBar(
            leading=flet.Container(
                content=ViewTitle(self.route, os.path.join("lotte_emojis", "ghost.json")),
                padding=10
            )
        )

        self.padding = 0
        self.vertical_alignment = flet.MainAxisAlignment.CENTER
        self.horizontal_alignment = flet.CrossAxisAlignment.CENTER

        # QR image
        self.qr_code_img = flet.Image(
            src_base64=self.app_class.host_qr_code
        )
        self.controls.append(self.qr_code_img)
    

    def presented (self):
        pass