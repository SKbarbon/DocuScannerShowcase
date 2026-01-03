from tools.generate_barcode import generate_qr_base64
from bridge_server.bridgeserver import BridgeServer

from phases.mimic_doc_proc import MimicDocProc
from phases.phase import Phase
from phases.qrcode_phase import BarcodePhase
from phases.data_showcase import DataShowcase
from phases.idle import IdlePhase
from phases.not_document import NotDoc

from documentdatascannerAPI import DocumentDataScannerAPI, OCRConfig
import flet, time, json, threading



class Application:
    def __init__(self, page: flet.Page):
        self.page = page
        
        self.page.on_keyboard_event = self.on_key_press
        self.page.padding = 0
        self.page.spacing = 0
        self.page.theme_mode = flet.ThemeMode.LIGHT
        self.bridge_server = BridgeServer(app_class=self)
        self.bridge_server.run()
        
        # Generate QR code image (Base64)
        self.host_qr_code = generate_qr_base64(data=str(self.bridge_server.public_url))

        # UI - Cont

        # UI - Small main menu
        self.dropdown_controls = flet.Dropdown(options=[
            flet.DropdownOption(key="qr", content=flet.Button("QR Code", on_click=lambda e: self.navigate_to_qr_code())),
            flet.DropdownOption(key="idle", content=flet.Button("Idle", on_click=lambda e: self.navigate_to_idle()))
        ], visible=False)

        self.page.add(self.dropdown_controls)

        # UI - Phase Holder
        self.phase_holder = flet.Container()
        page.add(self.phase_holder)
        
        page.update()

        self.current_phase = None

        b = BarcodePhase()
        self.show_new_phase(b)
    
    def show_new_phase (self, new_phase: Phase):
        if self.current_phase is not None:
            self.current_phase.leave()
        
        self.current_phase = new_phase
        self.phase_holder.content = new_phase
        self.phase_holder.update()

        new_phase.width = self.page.width
        new_phase.height = self.page.height
        new_phase.app_class = self
        new_phase.present()

        self.page.update()


    # Utils
    def process_image (self, image_path):
        mimicp = MimicDocProc(image_path=image_path)
        self.show_new_phase(mimicp)

        api = DocumentDataScannerAPI(OCRConfig(languages="eng", psm=6))
        result_json = api.scan_json(image_path)

        time.sleep(3)

        if self.all_keys_start_with_line(json.loads(result_json)):
            self.navigate_to_nice_try()
        else:
            self.navigate_to_db_showcase(db=result_json)

    
    def navigate_to_qr_code (self):
        self.bridge_server.data["busy"] = False
        self.show_new_phase(BarcodePhase())
    
    def navigate_to_idle (self):
        self.show_new_phase(IdlePhase())
    

    def navigate_to_nice_try (self):
        self.show_new_phase(NotDoc())
    

    def navigate_to_db_showcase (self, db: dict):
        ds = DataShowcase(db=db)
        self.show_new_phase(ds)

    # Handlers
    def on_key_press (self, e):
        if str(e.key).lower() == "i":
            self.dropdown_controls.visible = not self.dropdown_controls.visible
            self.dropdown_controls.update()
        
        if str(e.key).lower() == "q":
            self.navigate_to_qr_code()


        if self.current_phase is not None:
            self.current_phase.on_key_press(e)


    # Utils
    def all_keys_start_with_line(self, d: dict) -> bool:
        return all(key.startswith("Line_") for key in d)


flet.app(Application, assets_dir="assets")