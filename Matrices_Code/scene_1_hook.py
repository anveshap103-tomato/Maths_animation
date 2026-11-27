"""Scene 1: Hook / Context — Campus Cafe sales & pricing scenario."""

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
    FONT_SANS,
    TEXT_MUTED,
    TEXT_PRIMARY,
    BaseMatrixScene,
    CleanMatrix,
    make_caption_box,
    make_header,
)


def _make_labeled_table(title_str: str, row_labels: list[str], col_labels: list[str], values, accent: str) -> VGroup:
    title = Text(title_str, font=FONT_SANS, font_size=22, weight=BOLD, color=accent)
    mat = CleanMatrix(values, h_buff=0.85, v_buff=0.60, font_size=28, bracket_color=accent)

    col_hdrs = VGroup()
    for c, label in enumerate(col_labels):
        lbl = Text(label, font=FONT_SANS, font_size=18, weight=BOLD, color=TEXT_MUTED)
        lbl.next_to(mat.get_entry(0, c), UP, buff=0.35)
        col_hdrs.add(lbl)

    row_hdrs = VGroup()
    for r, label in enumerate(row_labels):
        lbl = Text(label, font=FONT_SANS, font_size=18, weight=BOLD, color=TEXT_MUTED)
        lbl.next_to(mat.get_entry(r, 0), LEFT, buff=0.50)
        row_hdrs.add(lbl)

    table_body = VGroup(mat, col_hdrs, row_hdrs)
    title.next_to(table_body, UP, buff=0.28)
    full = VGroup(title, table_body)

    panel = RoundedRectangle(
        corner_radius=0.18,
        width=full.width + 0.65,
        height=full.height + 0.55,
        fill_color=CARD_BG,
        fill_opacity=0.92,
        stroke_color=CARD_BORDER,
        stroke_width=2.0,
    )
    full.move_to(panel.get_center())
    return VGroup(panel, full)


def run_scene_1(scene: BaseMatrixScene):
    header = make_header("SCENE 1", "Hook: Organizing Real-World Data")
    scene.play(FadeIn(header, run_time=0.6))

    d1_table = _make_labeled_table(
        "Day 1 Cups Sold",
        ["North", "South"],
        ["Coffee", "Tea", "Juice"],
        [[4, 2, 1], [3, 5, 2]],
        COLOR_ROW,
    )
    d2_table = _make_labeled_table(
        "Day 2 Cups Sold",
        ["North", "South"],
        ["Coffee", "Tea", "Juice"],
        [[1, 3, 2], [2, 1, 4]],
        COLOR_ROW,
    )
    p_table = _make_labeled_table(
        "Price & Profit ($)",
        ["Coffee", "Tea", "Juice"],
        ["Price", "Profit"],
        [[3, 1], [2, 1], [4, 2]],
        COLOR_COL,
    )

    row_top = VGroup(d1_table, d2_table, p_table).arrange(RIGHT, buff=0.45, aligned_edge=UP)
    if row_top.width > 12.6:
        row_top.scale_to_fit_width(12.6)
    row_top.move_to([0, 0.35, 0])

    cap1 = make_caption_box(
        f"A campus cafe tracks <span foreground='{COLOR_ROW}'><b>cups sold</b></span> across two branches (North &amp; South).",
        border_color=COLOR_ROW,
    )
    scene.play_and_wait(
        FadeIn(d1_table, shift=UP * 0.2, run_time=0.9),
        FadeIn(cap1, run_time=0.6),
    )

    cap2 = make_caption_box(
        f"Separate tables hold <span foreground='{COLOR_ROW}'><b>Day 2 sales</b></span> and "
        f"<span foreground='{COLOR_COL}'><b>item price &amp; profit</b></span>.",
        border_color=COLOR_COL,
    )
    scene.play_and_wait(
        FadeIn(d2_table, shift=UP * 0.2, run_time=0.8),
        FadeIn(p_table, shift=UP * 0.2, run_time=0.8),
        ReplacementTransform(cap1, cap2, run_time=0.5),
    )

    question_txt = MarkupText(
        f"<b>Question:</b> How can we <span foreground='{COLOR_RESULT}'><b>add</b></span>, "
        f"<span foreground='{COLOR_RESULT}'><b>scale</b></span>, and "
        f"<span foreground='{COLOR_RESULT}'><b>combine</b></span> entire tables in one step?",
        font=FONT_SANS,
        font_size=26,
        color=TEXT_PRIMARY,
    )
    cap3 = make_caption_box(
        f"<b>Matrices</b> turn tables of numbers into objects we can add, scale, and multiply!",
        border_color=COLOR_RESULT,
    )
    question_txt.move_to([0, -1.85, 0])
    scene.play_and_wait(
        FadeIn(question_txt, shift=UP * 0.15, run_time=0.8),
        ReplacementTransform(cap2, cap3, run_time=0.5),
    )

    scene.clear_stage()


class Scene1Hook(BaseMatrixScene):
    def construct(self):
        run_scene_1(self)
