import flet, threading, time



class AnimatedTitle (flet.Row):
    """
    Docstring for AnimatedTitle

    if `repeat_time` is None, there will be no repeat.
    """
    def __init__ (self, text: str, size:int=20, color: flet.Colors=flet.Colors.BLACK):
        super().__init__()
        self.text = text
        self.size = size
        self.color = color

        self.spacing = 1

    def animate (self):
        self.controls.clear()

        for t in self.text:
            c = flet.Container(
                content=flet.Text(
                    value=t,
                    size=self.size,
                    color=self.color
                ),
                animate_opacity = flet.Animation(5000, flet.AnimationCurve.EASE_OUT),
                opacity=0
            )
            self.controls.append(c)
            self.update()
            c.opacity = 1
            c.update()