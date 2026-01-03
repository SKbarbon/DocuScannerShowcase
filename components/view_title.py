# import flet_lottie
import flet



class ViewTitle (flet.Row):
    def __init__ (self, title: str, lottie_path: str=None):
        super().__init__()

        self.title_text = flet.Text(
            value=title,
            size=28,
            weight=flet.FontWeight.W_600
        )

        self.controls.append(self.title_text)

        self.lottie_emj = flet.Lottie(
            src=lottie_path,
            repeat=True,
            
            width=40,
            height=40
        )
        self.controls.append(self.lottie_emj)