"""Scene 2: Concept Introduction — Definition, Rows, Columns, Dimensions & Entries."""

from manim import (
    BOLD,
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Brace,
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
    COLOR_GOLD,
    COLOR_RESULT,
    COLOR_ROW,
    FONT_SANS,
    TEXT_MUTED,
    TEXT_PRIMARY,
    BaseMatrixScene,
    CleanMatrix,
    make_caption_box,
    make_header,
    sub,
)


def run_scene_2(scene: BaseMatrixScene):
    header = make_header("SCENE 2", "Concept Introduction: What Is a Matrix?")
    scene.play(FadeIn(header, run_time=0.6))

    # Step 1: Learning objective card
    obj_title = Text("Learning Objective", font=FONT_SANS, font_size=26, weight=BOLD, color=COLOR_GOLD)
    obj_body = MarkupText(
        "By the end of this video, you will be able to:\n"
        f"• Explain matrix <span foreground='{COLOR_ROW}'><b>dimensions</b></span> and "
        f"<span foreground='{COLOR_COL}'><b>entries</b></span>\n"
        f"• <span foreground='{COLOR_RESULT}'><b>Add</b></span> compatible matrices &amp; multiply by a <b>scalar</b>\n"
        f"• <span foreground='{COLOR_RESULT}'><b>Multiply</b></span> compatible matrices step by step",
        font=FONT_SANS,
        font_size=26,
        color=TEXT_PRIMARY,
    )
    obj_group = VGroup(obj_title, obj_body).arrange(DOWN, buff=0.32, aligned_edge=LEFT)
    obj_card = RoundedRectangle(
        corner_radius=0.20,
        width=obj_group.width + 1.0,
        height=obj_group.height + 0.8,
        fill_color=CARD_BG,
        fill_opacity=0.96,
        stroke_color=COLOR_GOLD,
        stroke_width=2.4,
    )
    obj_group.move_to(obj_card.get_center())
    obj_full = VGroup(obj_card, obj_group).move_to([0, 0.25, 0])

    cap1 = make_caption_box("Let us establish our learning goal before defining notation.", border_color=COLOR_GOLD)
    scene.play_and_wait(FadeIn(obj_full, run_time=0.8), FadeIn(cap1, run_time=0.5))

    # Transition to formal definition + Matrix A
    scene.play(FadeOut(obj_full, run_time=0.5))

    def_box_text = MarkupText(
        "<b>Definition:</b> A <b>matrix</b> is a rectangular array of numbers\n"
        "arranged into horizontal <b>rows</b> and vertical <b>columns</b>.",
        font=FONT_SANS,
        font_size=24,
        color=TEXT_PRIMARY,
    )
    def_card = RoundedRectangle(
        corner_radius=0.16,
        width=11.6,
        height=1.15,
        fill_color=CARD_BG,
        fill_opacity=0.95,
        stroke_color=CARD_BORDER,
        stroke_width=2.0,
    )
    def_box_text.move_to(def_card.get_center())
    def_panel = VGroup(def_card, def_box_text).move_to([0, 2.05, 0])

    A_label = MarkupText("<b>A  =</b>", font=FONT_SANS, font_size=40, color=TEXT_PRIMARY)
    mat_A = CleanMatrix([[4, 2, 1], [3, 5, 2]], h_buff=1.15, v_buff=0.88, font_size=38)
    mat_group = VGroup(A_label, mat_A).arrange(RIGHT, buff=0.35).move_to([-1.8, -0.15, 0])

    r0_hl = mat_A.highlight_row(0, color=COLOR_ROW)
    r1_hl = mat_A.highlight_row(1, color=COLOR_ROW)
    c0_hl = mat_A.highlight_col(0, color=COLOR_COL)
    c1_hl = mat_A.highlight_col(1, color=COLOR_COL)
    c2_hl = mat_A.highlight_col(2, color=COLOR_COL)

    cap2 = make_caption_box(
        f"A matrix has <span foreground='{COLOR_ROW}'><b>horizontal rows</b></span> and "
        f"<span foreground='{COLOR_COL}'><b>vertical columns</b></span>.",
        border_color=COLOR_ROW,
    )
    scene.play_and_wait(
        FadeIn(def_panel, run_time=0.7),
        FadeIn(mat_group, run_time=0.8),
        FadeIn(r0_hl, run_time=0.5),
        FadeIn(r1_hl, run_time=0.5),
        ReplacementTransform(cap1, cap2, run_time=0.4),
    )

    # Step 3: Dimensions m x n
    row_brace = Brace(mat_A, LEFT, buff=0.18, color=COLOR_ROW)
    row_txt = MarkupText(
        f"<span foreground='{COLOR_ROW}'><b>2 rows</b>\n(m = 2)</span>",
        font=FONT_SANS,
        font_size=21,
    )
    row_txt.next_to(row_brace, LEFT, buff=0.16)
    target_a_pos = row_txt.get_left() + LEFT * (A_label.width / 2.0 + 0.35)
    target_a_pos[1] = mat_A.get_center()[1]

    col_brace = Brace(mat_A, UP, buff=0.18, color=COLOR_COL)
    col_txt = MarkupText(f"<span foreground='{COLOR_COL}'><b>3 columns (n = 3)</b></span>", font=FONT_SANS, font_size=22)
    col_txt.next_to(col_brace, UP, buff=0.12)

    dim_card_txt = MarkupText(
        f"<b>Dimensions:</b>  <span foreground='{COLOR_ROW}'><b>m</b></span> × "
        f"<span foreground='{COLOR_COL}'><b>n</b></span>\n"
        f"Matrix A is  <span foreground='{COLOR_ROW}'><b>2</b></span> × "
        f"<span foreground='{COLOR_COL}'><b>3</b></span>\n"
        "(rows first, columns second)",
        font=FONT_SANS,
        font_size=23,
        color=TEXT_PRIMARY,
    )
    dim_card_bg = RoundedRectangle(
        corner_radius=0.16,
        width=5.1,
        height=1.70,
        fill_color=CARD_BG,
        fill_opacity=0.95,
        stroke_color=COLOR_ROW,
        stroke_width=2.2,
    )
    dim_card_txt.move_to(dim_card_bg.get_center())
    dim_card = VGroup(dim_card_bg, dim_card_txt).move_to([3.4, 0.45, 0])

    cap3 = make_caption_box(
        f"Dimensions are written <span foreground='{COLOR_ROW}'><b>rows</b></span> × "
        f"<span foreground='{COLOR_COL}'><b>columns</b></span>: A is <b>2 × 3</b>.",
        border_color=COLOR_COL,
    )
    scene.play_and_wait(
        FadeOut(r0_hl, run_time=0.3),
        FadeOut(r1_hl, run_time=0.3),
        A_label.animate.move_to(target_a_pos),
        FadeIn(row_brace, row_txt, run_time=0.6),
        FadeIn(col_brace, col_txt, run_time=0.6),
        FadeIn(c0_hl, c1_hl, c2_hl, run_time=0.5),
        FadeIn(dim_card, run_time=0.7),
        ReplacementTransform(cap2, cap3, run_time=0.4),
    )

    # Step 4: Entry notation a_ij
    entry_hl = mat_A.highlight_entry(0, 1, color=COLOR_RESULT)
    entry_card_txt = MarkupText(
        f"<b>Entry Notation:</b>  <span foreground='{COLOR_RESULT}'><b>a{sub('ij')}</b></span>\n"
        f"• <span foreground='{COLOR_ROW}'><b>i</b></span> = row index (1 to m)\n"
        f"• <span foreground='{COLOR_COL}'><b>j</b></span> = column index (1 to n)\n"
        f"Example:  <span foreground='{COLOR_RESULT}'><b>a{sub('12')} = 2</b></span> (row 1, col 2)",
        font=FONT_SANS,
        font_size=21,
        color=TEXT_PRIMARY,
    )
    entry_card_bg = RoundedRectangle(
        corner_radius=0.16,
        width=5.1,
        height=1.95,
        fill_color=CARD_BG,
        fill_opacity=0.95,
        stroke_color=COLOR_RESULT,
        stroke_width=2.2,
    )
    entry_card_txt.move_to(entry_card_bg.get_center())
    entry_card = VGroup(entry_card_bg, entry_card_txt).move_to([3.4, -1.25, 0])

    cap4 = make_caption_box(
        f"Entry <span foreground='{COLOR_RESULT}'><b>a{sub('ij')}</b></span> means the number in "
        f"<span foreground='{COLOR_ROW}'><b>row i</b></span> and <span foreground='{COLOR_COL}'><b>column j</b></span>.",
        border_color=COLOR_RESULT,
    )
    scene.play_and_wait(
        FadeOut(c0_hl, c1_hl, c2_hl, run_time=0.3),
        dim_card.animate.move_to([3.4, 0.80, 0]),
        FadeIn(entry_hl, run_time=0.6),
        FadeIn(entry_card, run_time=0.7),
        ReplacementTransform(cap3, cap4, run_time=0.4),
    )

    scene.clear_stage()


class Scene2Concept(BaseMatrixScene):
    def construct(self):
        run_scene_2(self)
