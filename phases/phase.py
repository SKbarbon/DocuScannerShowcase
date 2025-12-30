import flet, flet_lottie, time


class Phase (flet.Stack):
    def __init__ (self, phase_name:str, phase_emoji_src: str):
        super().__init__()

        self._safe_topdown_margin = 100

        self.phase_name = phase_name
        self.phase_emoji_src = phase_emoji_src

        self.static_bar = flet.Row([
            flet.Container(
                content=flet.Text(phase_name, size=25, weight=flet.FontWeight.W_600),
                on_click=self.on_phase_name_clicked
            ),
            flet_lottie.Lottie(src=phase_emoji_src, width=50, height=50,
                                animate_scale=flet.Animation(800, flet.AnimationCurve.EASE_OUT_EXPO),
                                animate_opacity=flet.Animation(500, flet.AnimationCurve.EASE_OUT))
        ], top=5, left=5)
        self.controls.append(self.static_bar)
    
    # Main events
    def present (self):
        """Called when the phase is currently presented"""
        self.content_holder = flet.Container(
            width=self.width,
            height=self.height-self._safe_topdown_margin,
            padding=0,

            animate_scale=flet.Animation(800, flet.AnimationCurve.EASE_OUT_EXPO),
            animate_opacity=flet.Animation(500, flet.AnimationCurve.EASE_OUT)
        )
        self.content_holder.left = (self.width - self.content_holder.width) / 2
        self.content_holder.top = (self.height - self.content_holder.height) / 2
        self.controls.append(self.content_holder)


        self.emoji_viewer = flet_lottie.Lottie(
            src=self.phase_emoji_src,
            repeat=True,
            animate=True,
            reverse=False,
            enable_merge_paths=True,
            background_loading=True,

            width=150,
            height=150,
            fit=flet.BoxFit.FILL,

            on_animation_end=self.on_lottie_anim_end,

            animate_position=flet.Animation(1500, flet.AnimationCurve.EASE_IN_EXPO),
            animate_scale=flet.Animation(800, flet.AnimationCurve.EASE_OUT_EXPO),
            animate_opacity=flet.Animation(500, flet.AnimationCurve.EASE_OUT)
        )
        self.emoji_viewer.animate_position = flet.Animation(1500, flet.AnimationCurve.EASE_IN_EXPO)
        self.controls.append(self.emoji_viewer)

        self.update()
        self.update_emoji()
    
    
    def leave (self):
        """Called when the phase is no longer visible"""

    
    # utils
    def update_emoji (self, focus: bool=True, new_emoji_src: str=None):
        mini_lotie_static_bar = self.static_bar.controls[1]
        if focus:
            self.emoji_viewer.scale = 1
            self.emoji_viewer.left = (self.width - self.emoji_viewer.width) / 2
            self.emoji_viewer.top = (self.height - self.emoji_viewer.height) / 2
            self.emoji_viewer.opacity = 1.0
            
            mini_lotie_static_bar.opacity = 0
            mini_lotie_static_bar.scale = 0.5
            mini_lotie_static_bar.update()
        else:
            self.emoji_viewer.scale = 0.5
            self.emoji_viewer.left = (self.width - self.emoji_viewer.width) / 2
            self.emoji_viewer.top = (self.height - self.emoji_viewer.height) / 2
            self.emoji_viewer.opacity = 0.0

            mini_lotie_static_bar.opacity = 1.0
            mini_lotie_static_bar.scale = 1.0
            mini_lotie_static_bar.update()

        if new_emoji_src is not None:
            self.phase_emoji_src = new_emoji_src
            self.emoji_viewer.src = new_emoji_src
            mini_lotie_static_bar.src = new_emoji_src
        
        og_w = float(self.width)
        self.width = 40
        self.update()
        time.sleep(0.1)
        self.width = og_w
        self.page.update()
        

    def update_content (self, new_content: flet.Control):
        self.content_holder.content = new_content

        self.content_holder.left = (self.width - self.content_holder.width) / 2
        self.content_holder.top = (self.height - self.content_holder.height) / 2

        self.content_holder.update()
        self.show_content()

    def show_content (self):
        self.update_emoji(focus=False)

        self.content_holder.opacity = 1
        self.content_holder.scale = 1
        self.content_holder.update()

    def hide_content (self):
        self.update_emoji(focus=True)

        self.content_holder.opacity = 0
        self.content_holder.scale = 0.5
        self.content_holder.update()


    # Handlers
    def on_lottie_anim_end (self, e):
        pass

    def on_phase_name_clicked (self, e):
        pass