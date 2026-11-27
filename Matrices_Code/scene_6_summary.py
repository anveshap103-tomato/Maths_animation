"""Scene 6: Closing Frame — takeaways, references, author details, and credits."""

from manim import BOLD, DOWN, LEFT, RIGHT, FadeIn, MarkupText, RoundedRectangle, Text, VGroup

from styles import (
    CARD_BG,
    CARD_BORDER,
    COLOR_COL,
    COLOR_GOLD,
    COLOR_RESULT,
    COLOR_ROW,
    COLOR_SCALAR,
    FONT_SANS,
    STUDENT_ID,
    STUDENT_NAME,
    TEXT_MUTED,
    TEXT_PRIMARY,
    BaseMatrixScene,
    make_header,
)


def _panel(title: str, body: str, width: float, height: float, accent: str, body_size: int):
    title_mob = Text(title, font=FONT_SANS, font_size=19, weight=BOLD, color=accent)
    body_mob = MarkupText(body, font=FONT_SANS, font_size=body_size, color=TEXT_MUTED, line_spacing=0.72)
    body_mob.scale_to_fit_width(width - 0.5)
    group = VGroup(title_mob, body_mob).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
    card = RoundedRectangle(
        corner_radius=0.16,
        width=width,
        height=height,
        fill_color=CARD_BG,
        fill_opacity=0.97,
        stroke_color=accent if accent else CARD_BORDER,
        stroke_width=1.8,
    )
    group.move_to(card.get_center())
    return VGroup(card, group)


def run_scene_6(scene: BaseMatrixScene):
    header = make_header("SCENE 6", "Summary, References & Credits")
    scene.play(FadeIn(header, run_time=0.6))

    title = Text("3 Core Takeaways", font=FONT_SANS, font_size=25, weight=BOLD, color=COLOR_RESULT)
    takeaways = MarkupText(
        f"<span foreground='{COLOR_ROW}'><b>1. Structure:</b></span> Dimensions m × n count rows, then columns; aᵢⱼ is in row i, column j.\n"
        f"<span foreground='{COLOR_SCALAR}'><b>2. Addition &amp; Scaling:</b></span> Add only same-size matrices; a scalar scales every entry.\n"
        f"<span foreground='{COLOR_COL}'><b>3. Multiplication:</b></span> Inner dimensions must match: (m × n)(n × p) → m × p; AB ≠ BA in general.",
        font=FONT_SANS,
        font_size=19,
        color=TEXT_PRIMARY,
        line_spacing=0.78,
    )
    takeaways.scale_to_fit_width(11.85)
    take_group = VGroup(title, takeaways).arrange(DOWN, buff=0.13, aligned_edge=LEFT)
    take_card = RoundedRectangle(
        corner_radius=0.18,
        width=12.35,
        height=2.45,
        fill_color=CARD_BG,
        fill_opacity=0.97,
        stroke_color=COLOR_RESULT,
        stroke_width=2.0,
    )
    take_group.move_to(take_card.get_center())
    takeaway_panel = VGroup(take_card, take_group).move_to([0, 1.00, 0])
    scene.play(FadeIn(takeaway_panel, run_time=0.7))

    references = _panel(
        "Sources & References",
        "• Strang, G. <i>Introduction to Linear Algebra</i> (5th ed.)\n"
        "• Lay, D. C. <i>Linear Algebra and Its Applications</i>\n"
        "• Linear Algebra &amp; Calculus (M3) Course Notes\n"
        "• Manim Community Edition Documentation",
        6.05,
        2.75,
        COLOR_ROW,
        15,
    ).move_to([-3.13, -1.82, 0])
    credits = _panel(
        "Credits & AI-Use Disclosure",
        f"<b>Author:</b> {STUDENT_NAME}  <b>ID:</b> {STUDENT_ID}\n"
        "<b>Music:</b> “Relaxing” — AtlasAudio; Pixabay Content License\n"
        "<b>Production:</b> Python, Manim CE &amp; FFmpeg\n"
        "<b>AI use:</b> Code and storyboard assistance.",
        6.05,
        2.75,
        COLOR_GOLD,
        15,
    ).move_to([3.13, -1.82, 0])
    scene.play(FadeIn(references, credits, run_time=0.7))
    scene.wait(12.0)
    scene.clear_stage()


class Scene6Summary(BaseMatrixScene):
    def construct(self):
        run_scene_6(self)
