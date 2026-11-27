"""Scene 4: Worked Examples — Addition, Scalar Multiplication, Matrix Multiplication, Non-Commutativity."""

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
    COLOR_GOLD,
    COLOR_RESULT,
    COLOR_ROW,
    COLOR_SCALAR,
    COLOR_WARN,
    FONT_SANS,
    TEXT_MUTED,
    TEXT_PRIMARY,
    BaseMatrixScene,
    CleanMatrix,
    make_caption_box,
    make_header,
)


def _step_panel(markup_str: str, border_color: str = COLOR_RESULT, width: float = 11.4, height: float = 1.05) -> VGroup:
    txt = MarkupText(markup_str, font=FONT_SANS, font_size=26, color=TEXT_PRIMARY)
    if txt.width > width - 0.6:
        txt.scale_to_fit_width(width - 0.6)
    box = RoundedRectangle(
        corner_radius=0.14,
        width=width,
        height=height,
        fill_color=CARD_BG,
        fill_opacity=0.96,
        stroke_color=border_color,
        stroke_width=2.2,
    )
    txt.move_to(box.get_center())
    return VGroup(box, txt)


def run_scene_4(scene: BaseMatrixScene):
    header = make_header("SCENE 4", "Worked Examples: Matrix Operations Step by Step")
    scene.play(FadeIn(header, run_time=0.6))

    # =========================================================================
    # 4A. MATRIX ADDITION
    # =========================================================================
    sub_add = Text("Part A: Matrix Addition", font=FONT_SANS, font_size=26, weight=BOLD, color=COLOR_ROW)
    sub_add.move_to([0, 2.35, 0])

    M1 = CleanMatrix([[2, 5], [1, 4]], h_buff=0.90, v_buff=0.75, font_size=34, bracket_color=COLOR_ROW)
    d1 = MarkupText(f"<span foreground='{COLOR_ROW}'><b>2 × 2</b></span>", font=FONT_SANS, font_size=20)
    g1 = VGroup(M1, d1).arrange(DOWN, buff=0.18)

    plus_s = Text("+", font=FONT_SANS, font_size=36, weight=BOLD, color=TEXT_PRIMARY)

    M2 = CleanMatrix([[3, -1], [6, 2]], h_buff=0.90, v_buff=0.75, font_size=34, bracket_color=COLOR_COL)
    d2 = MarkupText(f"<span foreground='{COLOR_COL}'><b>2 × 2</b></span>", font=FONT_SANS, font_size=20)
    g2 = VGroup(M2, d2).arrange(DOWN, buff=0.18)

    eq_s = Text("=", font=FONT_SANS, font_size=36, weight=BOLD, color=TEXT_PRIMARY)

    M_sum = CleanMatrix([["?", "?"], ["?", "?"]], h_buff=0.90, v_buff=0.75, font_size=34, bracket_color=COLOR_RESULT, text_color=TEXT_MUTED)
    d_sum = MarkupText(f"<span foreground='{COLOR_RESULT}'><b>2 × 2</b></span>", font=FONT_SANS, font_size=20)
    g_sum = VGroup(M_sum, d_sum).arrange(DOWN, buff=0.18)

    add_row = VGroup(g1, plus_s, g2, eq_s, g_sum).arrange(RIGHT, buff=0.45).move_to([0, 0.75, 0])

    cap = make_caption_box(
        f"Rule: Matrices can be <span foreground='{COLOR_RESULT}'><b>added</b></span> only when they have the <b>exact same dimensions</b>.",
        border_color=COLOR_ROW,
    )
    scene.play_and_wait(
        FadeIn(sub_add, add_row, run_time=0.8),
        FadeIn(cap, run_time=0.4),
    )

    # Animate all 4 entries of M1 + M2
    steps_add = [
        (0, 0, "2", "3", "5", "Position (1,1):  2 + 3 = 5"),
        (0, 1, "5", "-1", "4", "Position (1,2):  5 + (−1) = 4"),
        (1, 0, "1", "6", "7", "Position (2,1):  1 + 6 = 7"),
        (1, 1, "4", "2", "6", "Position (2,2):  4 + 2 = 6"),
    ]
    cap2 = make_caption_box(
        "Add corresponding entries position by position.",
        border_color=COLOR_RESULT,
    )
    scene.play(ReplacementTransform(cap, cap2, run_time=0.35))
    cap = cap2

    calc_box = None
    for r, c, v1, v2, res, label in steps_add:
        h1 = M1.highlight_entry(r, c, color=COLOR_ROW)
        h2 = M2.highlight_entry(r, c, color=COLOR_COL)
        hs = M_sum.highlight_entry(r, c, color=COLOR_RESULT)
        new_val = Text(res, font=FONT_SANS, font_size=34, weight=BOLD, color=COLOR_RESULT).move_to(M_sum.get_entry(r, c).get_center())
        new_box = _step_panel(f"<b>{label}</b>", border_color=COLOR_RESULT).move_to([0, -1.25, 0])
        anims = [
            FadeIn(h1, h2, hs, run_time=0.35),
            ReplacementTransform(M_sum.get_entry(r, c), new_val, run_time=0.45),
        ]
        if calc_box is None:
            anims.append(FadeIn(new_box, run_time=0.35))
        else:
            anims.append(ReplacementTransform(calc_box, new_box, run_time=0.35))
        scene.play(*anims)
        M_sum.entry_mobs[r][c] = new_val
        calc_box = new_box
        scene.wait(4.5)
        scene.play(FadeOut(h1, h2, hs, run_time=0.25))

    scene.wait(2.0)

    # Incompatible addition
    scene.play(FadeOut(g2, eq_s, g_sum, calc_box, run_time=0.45))
    M_bad = CleanMatrix([[1, 0, 2], [3, 1, 4]], h_buff=0.82, v_buff=0.75, font_size=32, bracket_color=COLOR_WARN)
    d_bad = MarkupText(f"<span foreground='{COLOR_WARN}'><b>2 × 3</b></span>", font=FONT_SANS, font_size=20)
    g_bad = VGroup(M_bad, d_bad).arrange(DOWN, buff=0.18)
    eq_bad = Text("=", font=FONT_SANS, font_size=36, weight=BOLD, color=TEXT_PRIMARY)
    undef_txt = MarkupText(
        f"<span foreground='{COLOR_WARN}'><b>Undefined!</b></span>\n<span foreground='{TEXT_MUTED}'>(2 × 2  ≠  2 × 3)</span>",
        font=FONT_SANS,
        font_size=28,
    )
    bad_row = VGroup(g1.copy(), plus_s.copy(), g_bad, eq_bad, undef_txt).arrange(RIGHT, buff=0.45).move_to([0, 0.75, 0])
    scene.remove(g1, plus_s)
    cap3 = make_caption_box(
        f"<span foreground='{COLOR_WARN}'><b>Incompatible dimensions (2 × 2 vs 2 × 3):</b></span> addition is <b>undefined</b>.",
        border_color=COLOR_WARN,
    )
    scene.play_and_wait(
        FadeIn(bad_row, run_time=0.7),
        ReplacementTransform(cap, cap3, run_time=0.4),
    )
    cap = cap3

    # Clear Part A
    scene.play(FadeOut(sub_add, bad_row, run_time=0.5))

    # =========================================================================
    # 4B. SCALAR MULTIPLICATION
    # =========================================================================
    sub_scal = Text("Part B: Scalar Multiplication", font=FONT_SANS, font_size=26, weight=BOLD, color=COLOR_SCALAR)
    sub_scal.move_to([0, 2.35, 0])

    scalar_mob = Text("3", font=FONT_SANS, font_size=46, weight=BOLD, color=COLOR_SCALAR)
    dot_mob = Text("·", font=FONT_SANS, font_size=44, weight=BOLD, color=TEXT_PRIMARY)
    S_in = CleanMatrix([[2, -1], [4, 5]], h_buff=0.95, v_buff=0.78, font_size=34, bracket_color=COLOR_ROW)
    ds_in = MarkupText(f"<span foreground='{COLOR_ROW}'><b>2 × 2</b></span>", font=FONT_SANS, font_size=20)
    gs_in = VGroup(S_in, ds_in).arrange(DOWN, buff=0.18)

    eq_sc = Text("=", font=FONT_SANS, font_size=36, weight=BOLD, color=TEXT_PRIMARY)
    S_out = CleanMatrix([["?", "?"], ["?", "?"]], h_buff=0.95, v_buff=0.78, font_size=34, bracket_color=COLOR_RESULT, text_color=TEXT_MUTED)
    ds_out = MarkupText(f"<span foreground='{COLOR_RESULT}'><b>2 × 2</b></span>", font=FONT_SANS, font_size=20)
    gs_out = VGroup(S_out, ds_out).arrange(DOWN, buff=0.18)

    scal_row = VGroup(scalar_mob, dot_mob, gs_in, eq_sc, gs_out).arrange(RIGHT, buff=0.45).move_to([0, 0.75, 0])

    cap4 = make_caption_box(
        f"A <span foreground='{COLOR_SCALAR}'><b>scalar</b></span> multiplies <b>every entry</b> of the matrix.",
        border_color=COLOR_SCALAR,
    )
    scene.play_and_wait(
        FadeIn(sub_scal, scal_row, run_time=0.8),
        ReplacementTransform(cap, cap4, run_time=0.4),
    )
    cap = cap4

    steps_scal = [
        (0, 0, "6", "3 × 2 = 6"),
        (0, 1, "-3", "3 × (−1) = −3"),
        (1, 0, "12", "3 × 4 = 12"),
        (1, 1, "15", "3 × 5 = 15"),
    ]
    calc_box = None
    for r, c, res, label in steps_scal:
        hs1 = S_in.highlight_entry(r, c, color=COLOR_SCALAR)
        hs2 = S_out.highlight_entry(r, c, color=COLOR_RESULT)
        new_val = Text(res, font=FONT_SANS, font_size=34, weight=BOLD, color=COLOR_RESULT).move_to(S_out.get_entry(r, c).get_center())
        new_box = _step_panel(f"<b>{label}</b>", border_color=COLOR_SCALAR).move_to([0, -1.25, 0])
        anims = [
            FadeIn(hs1, hs2, run_time=0.35),
            ReplacementTransform(S_out.get_entry(r, c), new_val, run_time=0.45),
        ]
        if calc_box is None:
            anims.append(FadeIn(new_box, run_time=0.35))
        else:
            anims.append(ReplacementTransform(calc_box, new_box, run_time=0.35))
        scene.play(*anims)
        S_out.entry_mobs[r][c] = new_val
        calc_box = new_box
        scene.wait(4.5)
        scene.play(FadeOut(hs1, hs2, run_time=0.25))

    scene.wait(2.0)

    # Clear Part B
    scene.play(FadeOut(sub_scal, scal_row, calc_box, run_time=0.5))

    # =========================================================================
    # 4C. MATRIX MULTIPLICATION (2x3 * 3x2 = 2x2)
    # =========================================================================
    sub_mul = Text("Part C: Matrix Multiplication", font=FONT_SANS, font_size=26, weight=BOLD, color=COLOR_COL)
    sub_mul.move_to([0, 2.35, 0])

    A_mat = CleanMatrix([[4, 2, 1], [3, 5, 2]], h_buff=0.82, v_buff=0.70, font_size=32, bracket_color=COLOR_ROW)
    A_dim = MarkupText(f"A: <span foreground='{COLOR_ROW}'><b>2 × 3</b></span>", font=FONT_SANS, font_size=22)
    A_grp = VGroup(A_mat, A_dim).arrange(DOWN, buff=0.18)

    times_s = Text("×", font=FONT_SANS, font_size=34, weight=BOLD, color=TEXT_PRIMARY)

    B_mat = CleanMatrix([[3, 1], [2, 1], [4, 2]], h_buff=0.82, v_buff=0.62, font_size=32, bracket_color=COLOR_COL)
    B_dim = MarkupText(f"B: <span foreground='{COLOR_COL}'><b>3 × 2</b></span>", font=FONT_SANS, font_size=22)
    B_grp = VGroup(B_mat, B_dim).arrange(DOWN, buff=0.18)

    eq_m = Text("=", font=FONT_SANS, font_size=34, weight=BOLD, color=TEXT_PRIMARY)

    AB_mat = CleanMatrix([["?", "?"], ["?", "?"]], h_buff=0.95, v_buff=0.72, font_size=34, bracket_color=COLOR_RESULT, text_color=TEXT_MUTED)
    AB_dim = MarkupText(f"AB: <span foreground='{COLOR_RESULT}'><b>2 × 2</b></span>", font=FONT_SANS, font_size=22)
    AB_grp = VGroup(AB_mat, AB_dim).arrange(DOWN, buff=0.18)

    mul_row = VGroup(A_grp, times_s, B_grp, eq_m, AB_grp).arrange(RIGHT, buff=0.45).move_to([0, 0.72, 0])

    dim_check = _step_panel(
        f"Dimension Check:  (<span foreground='{COLOR_ROW}'><b>2</b></span> × "
        f"<span foreground='{COLOR_GOLD}'><b>3</b></span>) · "
        f"(<span foreground='{COLOR_GOLD}'><b>3</b></span> × "
        f"<span foreground='{COLOR_COL}'><b>2</b></span>)   →   "
        f"Inner <span foreground='{COLOR_GOLD}'><b>3 = 3 ✓</b></span>   |   "
        f"Result = <span foreground='{COLOR_RESULT}'><b>2 × 2</b></span>",
        border_color=COLOR_GOLD,
    ).move_to([0, -1.30, 0])

    cap5 = make_caption_box(
        f"Inner dimensions must match (<span foreground='{COLOR_GOLD}'><b>3 = 3</b></span>); outer numbers give the output size.",
        border_color=COLOR_GOLD,
    )
    scene.play_and_wait(
        FadeIn(sub_mul, A_grp, times_s, B_grp, dim_check, run_time=0.9),
        ReplacementTransform(cap, cap5, run_time=0.4),
    )
    cap = cap5

    why_box = _step_panel(
        f"Why <span foreground='{COLOR_RESULT}'><b>2 × 2</b></span>?  "
        f"<span foreground='{COLOR_ROW}'><b>2 rows</b></span> of A × "
        f"<span foreground='{COLOR_COL}'><b>2 cols</b></span> of B, each taking a length-3 dot product.",
        border_color=COLOR_RESULT,
    ).move_to([0, -1.30, 0])
    cap6 = make_caption_box(
        "Each row of A pairs with each column of B to produce one output entry.",
        border_color=COLOR_RESULT,
    )
    scene.play_and_wait(
        FadeIn(eq_m, AB_grp, run_time=0.7),
        ReplacementTransform(dim_check, why_box, run_time=0.5),
        ReplacementTransform(cap, cap6, run_time=0.4),
    )
    cap = cap6

    # Compute each of the four output entries in turn.
    dot_steps = [
        (
            0,
            0,
            "20",
            "Entry (1,1):  (4×3) + (2×2) + (1×4)  =  12 + 4 + 4  =  20",
            "Row 1 · Col 1 gives entry (1,1) = 20.",
        ),
        (
            0,
            1,
            "8",
            "Entry (1,2):  (4×1) + (2×1) + (1×2)  =  4 + 2 + 2  =  8",
            "Row 1 · Col 2 gives entry (1,2) = 8.",
        ),
        (
            1,
            0,
            "27",
            "Entry (2,1):  (3×3) + (5×2) + (2×4)  =  9 + 10 + 8  =  27",
            "Row 2 · Col 1 gives entry (2,1) = 27.",
        ),
        (
            1,
            1,
            "12",
            "Entry (2,2):  (3×1) + (5×1) + (2×2)  =  3 + 5 + 4  =  12",
            "Row 2 · Col 2 gives entry (2,2) = 12.",
        ),
    ]

    active_panel = why_box
    prev_hls = None
    for r, c, val_str, eq_str, cap_str in dot_steps:
        r_hl = A_mat.highlight_row(r, color=COLOR_ROW, buff=0.14)
        c_hl = B_mat.highlight_col(c, color=COLOR_COL, buff=0.14)
        e_hl = AB_mat.highlight_entry(r, c, color=COLOR_RESULT, buff=0.12)
        new_panel = _step_panel(f"<b>{eq_str}</b>", border_color=COLOR_RESULT).move_to([0, -1.30, 0])
        new_cap = make_caption_box(cap_str, border_color=COLOR_RESULT)
        new_entry = Text(val_str, font=FONT_SANS, font_size=34, weight=BOLD, color=COLOR_RESULT).move_to(
            AB_mat.get_entry(r, c).get_center()
        )

        anims = [
            FadeIn(r_hl, c_hl, e_hl, run_time=0.45),
            ReplacementTransform(active_panel, new_panel, run_time=0.45),
            ReplacementTransform(AB_mat.get_entry(r, c), new_entry, run_time=0.55),
            ReplacementTransform(cap, new_cap, run_time=0.35),
        ]
        if prev_hls is not None:
            anims.append(FadeOut(*prev_hls, run_time=0.25))

        scene.play_and_wait(*anims)
        AB_mat.entry_mobs[r][c] = new_entry
        active_panel = new_panel
        cap = new_cap
        prev_hls = (r_hl, c_hl, e_hl)

    scene.play(FadeOut(*prev_hls, sub_mul, mul_row, active_panel, run_time=0.55))

    # =========================================================================
    # 4D. DIMENSION MISMATCH & NON-COMMUTATIVITY
    # =========================================================================
    sub_warn = Text("Part D: Undefined Products & Order Matters", font=FONT_SANS, font_size=26, weight=BOLD, color=COLOR_WARN)
    sub_warn.move_to([0, 2.35, 0])

    A2 = CleanMatrix([[4, 2, 1], [3, 5, 2]], h_buff=0.80, v_buff=0.68, font_size=30, bracket_color=COLOR_ROW)
    A2_d = MarkupText(f"<span foreground='{COLOR_ROW}'><b>2 × 3</b></span>", font=FONT_SANS, font_size=20)
    A2_g = VGroup(A2, A2_d).arrange(DOWN, buff=0.16)

    t2 = Text("×", font=FONT_SANS, font_size=34, weight=BOLD, color=TEXT_PRIMARY)

    C2 = CleanMatrix([[1, 2], [0, 3]], h_buff=0.80, v_buff=0.68, font_size=30, bracket_color=COLOR_WARN)
    C2_d = MarkupText(f"<span foreground='{COLOR_WARN}'><b>2 × 2</b></span>", font=FONT_SANS, font_size=20)
    C2_g = VGroup(C2, C2_d).arrange(DOWN, buff=0.16)

    eq_w = Text("=", font=FONT_SANS, font_size=34, weight=BOLD, color=TEXT_PRIMARY)
    u_w = MarkupText(
        f"<span foreground='{COLOR_WARN}'><b>Undefined!</b></span>\nInner 3 ≠ 2",
        font=FONT_SANS,
        font_size=28,
    )
    mismatch_row = VGroup(A2_g, t2, C2_g, eq_w, u_w).arrange(RIGHT, buff=0.50).move_to([0, 0.55, 0])

    cap_w = make_caption_box(
        f"If inner dimensions differ (<span foreground='{COLOR_WARN}'><b>3 ≠ 2</b></span>), multiplication is <b>undefined</b>.",
        border_color=COLOR_WARN,
    )
    scene.play_and_wait(
        FadeIn(sub_warn, mismatch_row, run_time=0.8),
        ReplacementTransform(cap, cap_w, run_time=0.4),
    )
    cap = cap_w

    scene.play(FadeOut(mismatch_row, run_time=0.45))

    # Non-commutativity: X and Y
    X_mat = CleanMatrix([[1, 2], [0, 3]], h_buff=0.80, v_buff=0.65, font_size=30, bracket_color=COLOR_ROW)
    X_lbl = MarkupText(f"<b>X</b> = ", font=FONT_SANS, font_size=28, color=COLOR_ROW)
    X_full = VGroup(X_lbl, X_mat).arrange(RIGHT, buff=0.20)

    Y_mat = CleanMatrix([[2, 1], [4, 0]], h_buff=0.80, v_buff=0.65, font_size=30, bracket_color=COLOR_COL)
    Y_lbl = MarkupText(f"<b>Y</b> = ", font=FONT_SANS, font_size=28, color=COLOR_COL)
    Y_full = VGroup(Y_lbl, Y_mat).arrange(RIGHT, buff=0.20)

    xy_top = VGroup(X_full, Y_full).arrange(RIGHT, buff=1.3).move_to([0, 1.35, 0])

    cap_nc1 = make_caption_box(
        "Even when both products exist, <b>matrix multiplication is generally NOT commutative</b>.",
        border_color=COLOR_GOLD,
    )
    scene.play_and_wait(
        FadeIn(xy_top, run_time=0.8),
        ReplacementTransform(cap, cap_nc1, run_time=0.4),
    )
    cap = cap_nc1

    XY_res = CleanMatrix([[10, 1], [12, 0]], h_buff=0.85, v_buff=0.65, font_size=30, bracket_color=COLOR_RESULT, text_color=COLOR_RESULT)
    XY_lbl = MarkupText(f"<span foreground='{COLOR_RESULT}'><b>XY</b> =</span>", font=FONT_SANS, font_size=28)
    XY_g = VGroup(XY_lbl, XY_res).arrange(RIGHT, buff=0.22)

    neq_res = MarkupText(f"<span foreground='{COLOR_WARN}'><b>≠</b></span>", font=FONT_SANS, font_size=44)

    YX_res = CleanMatrix([[2, 7], [4, 8]], h_buff=0.85, v_buff=0.65, font_size=30, bracket_color=COLOR_WARN, text_color=COLOR_WARN)
    YX_lbl = MarkupText(f"<span foreground='{COLOR_WARN}'><b>YX</b> =</span>", font=FONT_SANS, font_size=28)
    YX_g = VGroup(YX_lbl, YX_res).arrange(RIGHT, buff=0.22)

    prod_cmp = VGroup(XY_g, neq_res, YX_g).arrange(RIGHT, buff=0.70).move_to([0, -0.55, 0])

    cap_nc2 = make_caption_box(
        f"<span foreground='{COLOR_RESULT}'><b>XY</b></span> ≠ <span foreground='{COLOR_WARN}'><b>YX</b></span> — always preserve multiplication order!",
        border_color=COLOR_WARN,
    )
    scene.play_and_wait(
        FadeIn(prod_cmp, run_time=0.9),
        ReplacementTransform(cap, cap_nc2, run_time=0.4),
    )

    scene.clear_stage()


class Scene4WorkedExamples(BaseMatrixScene):
    def construct(self):
        run_scene_4(self)
