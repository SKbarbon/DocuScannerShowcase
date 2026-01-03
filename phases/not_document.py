from .phase import Phase
import random, time, threading, flet


class NotDoc (Phase):
    def __init__ (self):
        super().__init__(
            phase_name="That was NOT a document.",
            phase_emoji_src="lotte_emojis/smirk.json"
        )
    
    def present(self):
        super().present()
        self.hide_content()