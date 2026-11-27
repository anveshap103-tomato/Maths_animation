"""Opening Frame: Title, Concept, Student Name & ID."""

from manim import BOLD, DOWN, UP, FadeIn, Line, MarkupText, RoundedRectangle, Text, VGroup

from styles import (
    BG_COLOR,
    CARD_BG,
    COLOR_COL,
    COLOR_RESULT,
    COLOR_ROW,
    CONCEPT_SUBTITLE,
    COURSE_NAME,
    FONT_SANS,
    STUDENT_ID,
    STUDENT_NAME,
    TEXT_MUTED,
    TEXT_PRIMARY,
    VIDEO_TITLE,
    BaseMatrixScene,
)


def run_opening(scene: BaseMatrixScene):
    course = Text(COURSE_NAME, font=FONT_SANS, font_size=22, weight=BOLD, color=COLOR_ROW)
    title = Text(VIDEO_TITLE, font=FONT_SANS, font_size=54, weight=BOLD, color=TEXT_PRIMARY)
    subtitle = Text(CONCEPT_SUBTITLE, font=FONT_SANS, font_size=24, color=TEXT_MUTED)
    divider = Line([-4.5, 0, 0], [4.5, 0, 0], color=COLOR_COL, stroke_width=3)

    meta_text = MarkupText(
        f"<b>Student:</b> {STUDENT_NAME}     |     <b>ID:</b> {STUDENT_ID}",
        font=FONT_SANS,
        font_size=24,
        color=TEXT_PRIMARY,
    )
    meta_box = RoundedRectangle(
        corner_radius=0.16,
        width=meta_text.width + 0.9,
        height=meta_text.height + 0.45,
        fill_color=CARD_BG,
        fill_opacity=0.95,
        stroke_color=COLOR_RESULT,
        stroke_width=2.2,
    )
    meta_group = VGroup(meta_box, meta_text)
    meta_text.move_to(meta_box.get_center())

    content = VGroup(course, title, subtitle, divider, meta_group).arrange(DOWN, buff=0.38)
    content.move_to([0, 0, 0])

    bg_card = RoundedRectangle(
        corner_radius=0.28,
        width=12.4,
        height=6.2,
        fill_color=BG_COLOR,
        fill_opacity=0.9,
        stroke_color="#334155",
        stroke_width=2.5,
    )

    scene.play_and_wait(
        FadeIn(bg_card, run_time=0.6),
        FadeIn(course, shift=DOWN * 0.15, run_time=0.7),
        FadeIn(title, shift=DOWN * 0.15, run_time=0.8),
        FadeIn(subtitle, run_time=0.7),
        FadeIn(divider, run_time=0.5),
        FadeIn(meta_group, shift=UP * 0.15, run_time=0.8),
        min_pause=6.0,
    )
    scene.clear_stage()


class OpeningScene(BaseMatrixScene):
    def construct(self):
        run_opening(self)
