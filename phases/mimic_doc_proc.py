from .phase import Phase
import random, time, threading, flet


class MimicDocProc (Phase):
    def __init__ (self, image_path: str):
        self.image_path = image_path
        super().__init__(
            phase_name="",
            phase_emoji_src="lotte_emojis/capture.json"
        )
    
    def present(self):
        super().present()
        
        self.image_doc = flet.Image(
            src=self.image_path,
            width=250,
            height=250,
            fit=flet.BoxFit.COVER,
            opacity=0.5,

            border_radius=20
        )
        self.content_holder.content = self.image_doc