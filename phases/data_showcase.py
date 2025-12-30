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

        self.show_content()
        self.main_col = flet.Column(spacing=20, auto_scroll=True, scroll=flet.ScrollMode.ADAPTIVE)
        self.content_holder.content = flet.Row([self.main_col], alignment=flet.MainAxisAlignment.CENTER)
        self.content_holder.update()

        for key, value in self.db.items():
            c = flet.Container(
                opacity=0,
                scale=0.5,
                animate_scale=flet.Animation(
                    1500, curve=flet.AnimationCurve.BOUNCE_OUT
                ),
                animate_opacity=flet.Animation(
                    2000, curve=flet.AnimationCurve.EASE_OUT_EXPO
                ),
                padding=10
            )

            self.main_col.controls.append(c)
            self.main_col.update()

            c.content = flet.Column(
                [
                    flet.Text(key, size=20, opacity=0.7),
                    flet.Text(str(value), size=28, weight=flet.FontWeight.BOLD),
                ],
                spacing=4,
            )

            c.opacity = 1
            c.scale = 1
            c.update()

    def leave(self):
        super().leave()
        self.is_presented = False
