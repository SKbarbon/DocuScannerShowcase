from components.animated_title import AnimatedTitle
from .phase import Phase
import time, json
import flet, threading


class DataShowcase(Phase):
    def __init__(self, db):
        super().__init__(
            phase_name="Database Showcase!",
            phase_emoji_src="lotte_emojis/drums.json"
        )

        # Normalize db ONCE
        if isinstance(db, str):
            try:
                db = json.loads(db)
            except json.JSONDecodeError as e:
                raise ValueError(f"Invalid JSON passed to DataShowcase: {e}")

        if not isinstance(db, dict):
            raise TypeError(f"db must be dict, got {type(db)}")

        self.db = db

    def present(self):
        super().present()
        self.hide_content()

        self.update()

        time.sleep(1.5)

        self.show_content()
        self.main_col = flet.Column(spacing=20, auto_scroll=False, scroll=flet.ScrollMode.HIDDEN)
        self.content_holder.content = flet.Row([self.main_col], alignment=flet.MainAxisAlignment.CENTER)
        self.content_holder.update()

        for key, value in self.move_line_keys_to_bottom(self.db).items():
            c = flet.Container(
                opacity=0,
                scale=0.5,
                animate_scale=flet.Animation(
                    1500, curve=flet.AnimationCurve.BOUNCE_OUT
                ),
                animate_opacity=flet.Animation(
                    1500, curve=flet.AnimationCurve.EASE_OUT_EXPO
                ),
                padding=10
            )

            self.main_col.controls.append(c)
            self.main_col.update()

            time.sleep(0.3)

            anim_t = AnimatedTitle(text=value, size=28)
            if str(key).startswith("Line_"):
                continue
            c.content = flet.Column(
                [
                    flet.Text(key, size=20, opacity=0.7),
                    # flet.Text(str(value), size=28, weight=flet.FontWeight.BOLD),
                    anim_t
                ],
                spacing=4,
            )

            c.opacity = 1
            c.scale = 1
            c.update()
            anim_t.animate()

    def leave(self):
        super().leave()
        self.is_presented = False


    def move_line_keys_to_bottom(self, d: dict) -> dict:
        normal = {}
        lines = {}

        for k, v in d.items():
            if k.startswith("Line_"):
                lines[k] = v
            else:
                normal[k] = v

        return {**normal, **lines}
