from components.view_title import ViewTitle
import flet, os



class ProcessDocumentView (flet.View):
    def __init__ (self, image_path: str):
        self.image_path = image_path
        super().__init__()
        self.route = "Process Document"
        self.appbar = flet.AppBar(
            leading=flet.Container(
                content=ViewTitle("Scanning Document", os.path.join("lotte_emojis", "eyes.json")),
                padding=15
            )
        )
    
    def presented(self):
        pass