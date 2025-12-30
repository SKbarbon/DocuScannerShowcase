from .phase import Phase
import random, time, threading


class IdlePhase (Phase):
    def __init__ (self):
        super().__init__(
            phase_name="Idle",
            phase_emoji_src="lotte_emojis/ghost.json"
        )

        self.is_presented = True
        self.emojies_sources = [
            "lotte_emojis/ghost.json",
            "lotte_emojis/shh.json",
            "lotte_emojis/want_sleep.json",
            "lotte_emojis/cute_sad.json"
        ]
    
    def present(self):
        super().present()
        threading.Thread(target=self.background_worker, daemon=True).start()


    def leave(self):
        super().leave()

        self.is_presented = False
    

    # BG worker
    def background_worker (self):
        while self.is_presented:
            time.sleep(2)
            choose_emoji = random.choice(self.emojies_sources)
            self.update_emoji(new_emoji_src=choose_emoji, focus=True)
            print(choose_emoji)