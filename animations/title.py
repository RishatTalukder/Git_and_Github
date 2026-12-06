from manim import *

class UltraSmoothCurtain(Scene):
    def construct(self):
        # 1. Background curtain (slightly oversized by 0.1 to prevent edge flickering)
        curtain = Rectangle(
            width=config.frame_width + 0.1,
            height=config.frame_height + 0.1,
            color="#1E1E2E",
            fill_opacity=1.0,
            stroke_width=0
        )

        # 2. Title and subtitle
        title = Text("CHAPTER 1: THE BEGINNING", font_size=48, color=WHITE)
        subtitle = Text("Subtitle goes here", font_size=28, color=GRAY_B)
        subtitle.next_to(title, DOWN, buff=0.3)

        # 3. Group and position completely off-screen at the bottom
        slide_group = VGroup(curtain, title, subtitle)
        slide_group.shift(DOWN * config.frame_height)
        self.add(slide_group)

        # 4. Glide in and decelerate gently to a stop (ease_out_cubic)
        self.play(
            slide_group.animate.shift(UP * config.frame_height),
            run_time=1.8,
            rate_func=rate_functions.ease_out_cubic
        )

        # Pause to read
        self.wait(2.0)

        # 5. Accelerate gently from a standstill and glide off-screen (ease_in_cubic)
        self.play(
            slide_group.animate.shift(UP * config.frame_height),
            run_time=1.8,
            rate_func=rate_functions.ease_in_cubic
        )
