"""Scene 5: Interpretation & Rules Recap — Connecting algebra back to the Cafe problem."""

from manim import (
    BOLD,
    DOWN,
    LEFT,
    RIGHT,
    UP,
    FadeIn,
    FadeOut,
    MarkupText,
    ReplacementTransform,
    RoundedRectangle,
    Text,
    VGroup,
)

from styles import (
    CARD_BG,
    CARD_BORDER,
    COLOR_COL,
    COLOR_RESULT,
    COLOR_ROW,
    COLOR_SCALAR,
    FONT_SANS,
    TEXT_MUTED,
    TEXT_PRIMARY,
    BaseMatrixScene,
    CleanMatrix,
    make_caption_box,
    make_header,
)


def run_scene_5(scene: BaseMatrixScene):
    header = make_header("SCENE 5", "Interpretation: Meaning & Validity Rules")
    scene.play(FadeIn(header, run_time=0.6))

    # Show A * B = AB with real-world labels
    A_m = CleanMatrix([[4, 2, 1], [3, 5, 2]], h_buff=0.72, v_buff=0.62, font_size=28, bracket_color=COLOR_ROW)
    A_t = MarkupText(f"<span foreground='{COLOR_ROW}'><b>A: Cups Sold (2×3)</b></span>\nNorth / South × Drinks", font=FONT_SANS, font_size=18, color=TEXT_MUTED)
    A_g = VGroup(A_t, A_m).arrange(DOWN, buff=0.22)

    times_s = Text("×", font=FONT_SANS, font_size=32, weight=BOLD, color=TEXT_PRIMARY)

    B_m = CleanMatrix([[3, 1], [2, 1], [4, 2]], h_buff=0.72, v_buff=0.56, font_size=28, bracket_color=COLOR_COL)
    B_t = MarkupText(f"<span foreground='{COLOR_COL}'><b>B: Price &amp; Profit (3×2)</b></span>\nDrinks × ($Price, $Profit)", font=FONT_SANS, font_size=18, color=TEXT_MUTED)
    B_g = VGroup(B_t, B_m).arrange(DOWN, buff=0.22)

    eq_s = Text("=", font=FONT_SANS, font_size=32, weight=BOLD, color=TEXT_PRIMARY)

    R_m = CleanMatrix([[20, 8], [27, 12]], h_buff=0.88, v_buff=0.66, font_size=32, bracket_color=COLOR_RESULT, text_color=COLOR_RESULT)
    R_t = MarkupText(f"<span foreground='{COLOR_RESULT}'><b>AB: Branch Totals (2×2)</b></span>\nNorth / South × (Rev, Profit)", font=FONT_SANS, font_size=18, color=TEXT_MUTED)
    R_g = VGroup(R_t, R_m).arrange(DOWN, buff=0.22)

    interp_row = VGroup(A_g, times_s, B_g, eq_s, R_g).arrange(RIGHT, buff=0.45).move_to([0, 0.85, 0])
    if interp_row.width > 12.6:
        interp_row.scale_to_fit_width(12.6)

    cap1 = make_caption_box(
        "Every number in <b>A</b> and <b>B</b> had a concrete meaning — and so does every number in <b>AB</b>.",
        border_color=COLOR_ROW,
    )
    scene.play_and_wait(
        FadeIn(interp_row, run_time=0.9),
        FadeIn(cap1, run_time=0.4),
    )

    # Highlight Branch North and Branch South interpretations
    meaning_card_txt = MarkupText(
        f"• <b>North Branch (Row 1):</b>  <span foreground='{COLOR_RESULT}'><b>$20</b></span> Revenue,  "
        f"<span foreground='{COLOR_RESULT}'><b>$8</b></span> Profit\n"
        f"• <b>South Branch (Row 2):</b>  <span foreground='{COLOR_RESULT}'><b>$27</b></span> Revenue,  "
        f"<span foreground='{COLOR_RESULT}'><b>$12</b></span> Profit",
        font=FONT_SANS,
        font_size=24,
        color=TEXT_PRIMARY,
    )
    meaning_bg = RoundedRectangle(
        corner_radius=0.16,
        width=10.8,
        height=1.25,
        fill_color=CARD_BG,
        fill_opacity=0.96,
        stroke_color=COLOR_RESULT,
        stroke_width=2.2,
    )
    meaning_card_txt.move_to(meaning_bg.get_center())
    meaning_card = VGroup(meaning_bg, meaning_card_txt).move_to([0, -1.25, 0])

    cap2 = make_caption_box(
        "Matrix multiplication automatically summed quantities × prices across all three drinks!",
        border_color=COLOR_RESULT,
    )
    scene.play_and_wait(
        FadeIn(meaning_card, shift=UP * 0.15, run_time=0.8),
        ReplacementTransform(cap1, cap2, run_time=0.4),
    )

    # Transition to Validity Rules Summary Table
    scene.play(FadeOut(interp_row, meaning_card, run_time=0.5))

    rules_title = Text("When Is Each Operation Valid?", font=FONT_SANS, font_size=28, weight=BOLD, color=TEXT_PRIMARY)
    rules_body = MarkupText(
        f"<span foreground='{COLOR_ROW}'><b>1. Matrix Addition (A + B)</b></span>\n"
        "    Valid only if A and B have the <b>exact same dimensions</b> (m × n and m × n).\n\n"
        f"<span foreground='{COLOR_SCALAR}'><b>2. Scalar Multiplication (c · A)</b></span>\n"
        "    <b>Always valid</b> for any m × n matrix; multiplies every entry by c.\n\n"
        f"<span foreground='{COLOR_COL}'><b>3. Matrix Multiplication (A · B)</b></span>\n"
        "    Valid only when <b>inner dimensions match</b>: (m × n) · (n × p) → (m × p).\n"
        "    In general, <b>AB ≠ BA</b> (order matters!).",
        font=FONT_SANS,
        font_size=23,
        color=TEXT_PRIMARY,
    )
    rules_content = VGroup(rules_title, rules_body).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
    rules_box = RoundedRectangle(
        corner_radius=0.20,
        width=11.8,
        height=rules_content.height + 0.75,
        fill_color=CARD_BG,
        fill_opacity=0.96,
        stroke_color=CARD_BORDER,
        stroke_width=2.2,
    )
    rules_content.move_to(rules_box.get_center())
    rules_panel = VGroup(rules_box, rules_content).move_to([0, 0.20, 0])

    cap3 = make_caption_box(
        "Always check dimensions first before adding or multiplying matrices.",
        border_color=COLOR_COL,
    )
    scene.play_and_wait(
        FadeIn(rules_panel, run_time=0.8),
        ReplacementTransform(cap2, cap3, run_time=0.4),
    )

    scene.clear_stage()


class Scene5Interpretation(BaseMatrixScene):
    def construct(self):
        run_scene_5(self)
