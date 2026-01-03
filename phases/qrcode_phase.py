from .phase import Phase
import os, flet


class BarcodePhase (Phase):
    def __init__(self):
        super().__init__(
            phase_name="QRCode",
            phase_emoji_src=os.path.join("lotte_emojis", "eyes.json")
        )
    def present(self):
        super().present()


        self.qrcode_img = flet.Image(
            src=self.app_class.host_qr_code,
            width=250,
            height=250
        )
        self.update_content(new_content=self.qrcode_img)
        self.hide_content()
    

    def on_phase_name_clicked(self, e):
        super().on_phase_name_clicked(e)

        if self.content_holder.opacity == 0:
            self.show_content()
        else:
            self.hide_content()
    

    def on_key_press(self, e):
        super().on_key_press(e)

        if str(e.key).lower() == "s":
            self.show_content()
        
        if str(e.key).lower() == "h":
            self.hide_content()