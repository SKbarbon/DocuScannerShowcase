from documentdatascannerAPI import DocumentDataScannerAPI, OCRConfig
from tools.generate_barcode import generate_qr_base64
from bridge_server.bridgeserver import BridgeServer

from views.process_document_view import ProcessDocumentView
from views.qrcode_view import QrCodeView
import flet, time


class Application:
    def __init__(self, page: flet.Page):
        self.page = page
        self.page.padding = 0
        self.page.window.full_screen = True
        self.page.theme_mode = flet.ThemeMode.LIGHT
        page.update()
        # Run the Bridge Server
        self.bridge_server = BridgeServer(app_class=self)
        self.bridge_server.run()

        # Generate the QR code for the host URL.
        self.host_qr_code = generate_qr_base64(data=str(self.bridge_server.public_url))

        # Open QR View
        self.qr_view = QrCodeView(app_class=self)
        self.navigate_to_view(self.qr_view)
    

    def navigate_to_view (self, new_view: flet.View):
        self.page.views.clear()
        self.page.views.append(new_view)
        self.page.route = new_view.route
        self.page.update()

        new_view.presented()

    def process_image (self, image_path: str):
        pd = ProcessDocumentView(image_path=image_path)
        self.navigate_to_view(new_view=pd)


flet.app(Application, assets_dir="assets")