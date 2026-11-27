"""Scene 3: Visual Intuition — Locating entries a_ij and comparing matrix grid shapes."""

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
    COLOR_COL,
    COLOR_RESULT,
    COLOR_ROW,
    COLOR_WARN,
    FONT_SANS,
    TEXT_MUTED,
    TEXT_PRIMARY,
    BaseMatrixScene,
    CleanMatrix,
    make_caption_box,
    make_header,
    sub,
)


def run_scene_3(scene: BaseMatrixScene):
    header = make_header("SCENE 3", "Visual Intuition: Locating Entries & Grid Shapes")
    scene.play(FadeIn(header, run_time=0.6))

    # Left side: Matrix A with explicit row/col index labels
    mat_A = CleanMatrix([[4, 2, 1], [3, 5, 2]], h_buff=1.25, v_buff=0.95, font_size=40)
    mat_A.move_to([-2.4, 0.25, 0])

    r1_lbl = Text("Row 1", font=FONT_SANS, font_size=20, weight=BOLD, color=COLOR_ROW).next_to(mat_A.get_row(0), LEFT, buff=0.65)
    r2_lbl = Text("Row 2", font=FONT_SANS, font_size=20, weight=BOLD, color=COLOR_ROW).next_to(mat_A.get_row(1), LEFT, buff=0.65)
    c1_lbl = Text("Col 1", font=FONT_SANS, font_size=20, weight=BOLD, color=COLOR_COL).next_to(mat_A.get_col(0), UP, buff=0.65)
    c2_lbl = Text("Col 2", font=FONT_SANS, font_size=20, weight=BOLD, color=COLOR_COL).next_to(mat_A.get_col(1), UP, buff=0.65)
    c3_lbl = Text("Col 3", font=FONT_SANS, font_size=20, weight=BOLD, color=COLOR_COL).next_to(mat_A.get_col(2), UP, buff=0.65)
    labels_grp = VGroup(r1_lbl, r2_lbl, c1_lbl, c2_lbl, c3_lbl)

    # Step 1: Locate a_12
    row1_hl = mat_A.highlight_row(0, color=COLOR_ROW, buff=0.18)
    col2_hl = mat_A.highlight_col(1, color=COLOR_COL, buff=0.18)
    e12_hl = mat_A.highlight_entry(0, 1, color=COLOR_RESULT, buff=0.15)

    info_12 = MarkupText(
        f"<span foreground='{COLOR_RESULT}'><b>a{sub('12')}</b></span> = "
        f"<span foreground='{COLOR_ROW}'><b>Row 1</b></span> ∩ "
        f"<span foreground='{COLOR_COL}'><b>Col 2</b></span> = <b>2</b>",
        font=FONT_SANS,
        font_size=28,
        color=TEXT_PRIMARY,
    )
    info_box = RoundedRectangle(
        corner_radius=0.16,
        width=5.6,
        height=1.25,
        fill_color=CARD_BG,
        fill_opacity=0.95,
        stroke_color=COLOR_RESULT,
        stroke_width=2.2,
    )
    info_12.move_to(info_box.get_center())
    info_panel = VGroup(info_box, info_12).move_to([3.2, 0.5, 0])

    cap1 = make_caption_box(
        f"To locate <span foreground='{COLOR_RESULT}'><b>a{sub('12')}</b></span>, intersect "
        f"<span foreground='{COLOR_ROW}'><b>Row 1</b></span> and <span foreground='{COLOR_COL}'><b>Column 2</b></span>.",
        border_color=COLOR_RESULT,
    )
    scene.play_and_wait(
        FadeIn(mat_A, labels_grp, run_time=0.8),
        FadeIn(row1_hl, col2_hl, run_time=0.7),
        FadeIn(e12_hl, info_panel, run_time=0.7),
        FadeIn(cap1, run_time=0.4),
    )

    # Step 2: Swap indices -> a_21 != a_12
    row2_hl = mat_A.highlight_row(1, color=COLOR_ROW, buff=0.18)
    col1_hl = mat_A.highlight_col(0, color=COLOR_COL, buff=0.18)
    e21_hl = mat_A.highlight_entry(1, 0, color=COLOR_WARN, buff=0.15)

    info_21 = MarkupText(
        f"<span foreground='{COLOR_WARN}'><b>a{sub('21')}</b></span> = "
        f"<span foreground='{COLOR_ROW}'><b>Row 2</b></span> ∩ "
        f"<span foreground='{COLOR_COL}'><b>Col 1</b></span> = <b>3</b>\n"
        f"<span foreground='{COLOR_WARN}'><b>a{sub('12')} ≠ a{sub('21')}</b></span>  (2 ≠ 3)",
        font=FONT_SANS,
        font_size=26,
        color=TEXT_PRIMARY,
    )
    info_box2 = RoundedRectangle(
        corner_radius=0.16,
        width=5.6,
        height=1.55,
        fill_color=CARD_BG,
        fill_opacity=0.95,
        stroke_color=COLOR_WARN,
        stroke_width=2.2,
    )
    info_21.move_to(info_box2.get_center())
    info_panel2 = VGroup(info_box2, info_21).move_to([3.2, -1.1, 0])

    cap2 = make_caption_box(
        f"Index order matters! <span foreground='{COLOR_RESULT}'><b>a{sub('12')} = 2</b></span>, while "
        f"<span foreground='{COLOR_WARN}'><b>a{sub('21')} = 3</b></span>.",
        border_color=COLOR_WARN,
    )
    scene.play_and_wait(
        ReplacementTransform(row1_hl, row2_hl, run_time=0.6),
        ReplacementTransform(col2_hl, col1_hl, run_time=0.6),
        FadeIn(e21_hl, info_panel2, run_time=0.7),
        ReplacementTransform(cap1, cap2, run_time=0.4),
    )

    # Clear Stage 1 of Scene 3, show grid shape comparison
    scene.play(
        FadeOut(mat_A, labels_grp, row2_hl, col1_hl, e12_hl, e21_hl, info_panel, info_panel2, run_time=0.6)
    )

    # Step 3: Compare 2x3 vs 3x2 grid shapes
    g23 = CleanMatrix([[4, 2, 1], [3, 5, 2]], h_buff=0.85, v_buff=0.72, font_size=32, bracket_color=COLOR_ROW)
    l23 = MarkupText(f"<span foreground='{COLOR_ROW}'><b>2 × 3</b></span>  (2 rows, 3 cols)", font=FONT_SANS, font_size=24)
    box23 = VGroup(g23, l23).arrange(DOWN, buff=0.30)

    neq_sym = MarkupText(f"<span foreground='{COLOR_WARN}'><b>≠</b></span>", font=FONT_SANS, font_size=48)

    g32 = CleanMatrix([[3, 1], [2, 1], [4, 2]], h_buff=0.85, v_buff=0.65, font_size=32, bracket_color=COLOR_COL)
    l32 = MarkupText(f"<span foreground='{COLOR_COL}'><b>3 × 2</b></span>  (3 rows, 2 cols)", font=FONT_SANS, font_size=24)
    box32 = VGroup(g32, l32).arrange(DOWN, buff=0.30)

    shapes_row = VGroup(box23, neq_sym, box32).arrange(RIGHT, buff=0.95).move_to([0, 0.35, 0])

    cap3 = make_caption_box(
        f"A <span foreground='{COLOR_ROW}'><b>2 × 3</b></span> grid and a "
        f"<span foreground='{COLOR_COL}'><b>3 × 2</b></span> grid have different shapes — entries cannot pair one-to-one.",
        border_color=COLOR_WARN,
    )
    scene.play_and_wait(
        FadeIn(shapes_row, run_time=0.9),
        ReplacementTransform(cap2, cap3, run_time=0.4),
    )

    # Step 4: Matching grids align one-to-one
    g23_b = CleanMatrix([[1, 3, 2], [2, 1, 4]], h_buff=0.85, v_buff=0.72, font_size=32, bracket_color=COLOR_RESULT)
    l23_b = MarkupText(f"<span foreground='{COLOR_RESULT}'><b>2 × 3</b></span>  (same shape!)", font=FONT_SANS, font_size=24)
    box23_b = VGroup(g23_b, l23_b).arrange(DOWN, buff=0.30).move_to(box32.get_center())

    eq_sym = MarkupText(f"<span foreground='{COLOR_RESULT}'><b>✓ Match</b></span>", font=FONT_SANS, font_size=32).move_to(neq_sym.get_center())

    cap4 = make_caption_box(
        f"Matching dimensions (<span foreground='{COLOR_RESULT}'><b>2 × 3</b></span> and "
        f"<span foreground='{COLOR_RESULT}'><b>2 × 3</b></span>) align every entry cleanly.",
        border_color=COLOR_RESULT,
    )
    scene.play_and_wait(
        ReplacementTransform(box32, box23_b, run_time=0.8),
        ReplacementTransform(neq_sym, eq_sym, run_time=0.6),
        ReplacementTransform(cap3, cap4, run_time=0.4),
    )

    scene.clear_stage()


class Scene3Intuition(BaseMatrixScene):
    def construct(self):
        run_scene_3(self)
