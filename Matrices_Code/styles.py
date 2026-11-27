"""Shared visual theme, placeholders, typography, and matrix helpers for Manim CE."""

from manim import (
    BOLD,
    DOWN,
    LEFT,
    RIGHT,
    UP,
    FadeOut,
    Line,
    MarkupText,
    RoundedRectangle,
    Scene,
    SurroundingRectangle,
    Text,
    VGroup,
)


# ---------------------------------------------------------------------------
# Student & Assignment Placeholders (Replace before final submission)
# ---------------------------------------------------------------------------
COURSE_NAME = "Linear Algebra and Calculus (M3) • Internal Assessment"
VIDEO_TITLE = "Matrices & Matrix Operations"
CONCEPT_SUBTITLE = "Dimensions, Entries, Addition, Scalar & Matrix Multiplication"
STUDENT_NAME = "Anvesha Patel"
STUDENT_ID = "E25B070702"
INSTRUCTOR_NAME = ""
GITHUB_REPO_TEMPLATE = "M3_AnimationVideo_Matrices_E25B070702"

# ---------------------------------------------------------------------------
# Color Palette (High-contrast 1080p dark slate theme)
# ---------------------------------------------------------------------------
BG_COLOR = "#0F172A"         # Deep slate navy
CARD_BG = "#1E293B"          # Panel fill
CARD_BORDER = "#334155"      # Subtle panel border
TEXT_PRIMARY = "#F8FAFC"     # Crisp white
TEXT_MUTED = "#CBD5E1"       # Light slate
TEXT_DIM = "#94A3B8"         # Muted caption text

COLOR_ROW = "#38BDF8"        # Sky blue (rows / Matrix A)
COLOR_COL = "#F59E0B"        # Warm amber (columns / Matrix B)
COLOR_RESULT = "#34D399"     # Emerald green (outputs / valid)
COLOR_SCALAR = "#C084FC"     # Soft violet (scalars)
COLOR_WARN = "#FB7185"       # Coral rose (undefined / mismatch / not equal)
COLOR_GOLD = "#FDE047"       # Bright yellow (emphasis)

FONT_SANS = "Helvetica Neue"
FONT_MONO = "Menlo"

# Safe frame margins inside 16:9 (14.22 x 8.0 Manim units)
SAFE_TOP = 3.45
SAFE_BOTTOM = -3.45
SAFE_LEFT = -6.4
SAFE_RIGHT = 6.4


def make_header(scene_tag: str, title: str) -> VGroup:
    """Create a consistent top header bar with scene badge and main title."""
    badge_text = Text(scene_tag, font=FONT_SANS, font_size=20, weight=BOLD, color=BG_COLOR)
    badge_bg = RoundedRectangle(
        corner_radius=0.12,
        width=badge_text.width + 0.36,
        height=badge_text.height + 0.20,
        fill_color=COLOR_ROW,
        fill_opacity=1.0,
        stroke_width=0,
    )
    badge = VGroup(badge_bg, badge_text)

    title_mob = Text(title, font=FONT_SANS, font_size=34, weight=BOLD, color=TEXT_PRIMARY)
    header_row = VGroup(badge, title_mob).arrange(RIGHT, buff=0.30, aligned_edge=UP)
    header_row.to_edge(UP, buff=0.35).to_edge(LEFT, buff=0.60)

    rule = Line(
        LEFT * 6.5,
        RIGHT * 6.5,
        color=CARD_BORDER,
        stroke_width=2,
    ).next_to(header_row, DOWN, buff=0.18).set_x(0)
    return VGroup(header_row, rule)


def make_caption_box(markup_str: str, border_color: str = CARD_BORDER, font_size: int = 26) -> VGroup:
    """Create a readable bottom callout bar for key definitions or steps."""
    txt = MarkupText(
        markup_str,
        font=FONT_SANS,
        font_size=font_size,
        color=TEXT_PRIMARY,
    )
    if txt.width > 12.2:
        txt.scale_to_fit_width(12.2)
    box = RoundedRectangle(
        corner_radius=0.16,
        width=max(txt.width + 0.7, 7.5),
        height=txt.height + 0.42,
        fill_color=CARD_BG,
        fill_opacity=0.95,
        stroke_color=border_color,
        stroke_width=2.2,
    )
    txt.move_to(box.get_center())
    grp = VGroup(box, txt)
    grp.to_edge(DOWN, buff=0.35).set_x(0)
    return grp


def make_card(
    content_mob,
    width: float = None,
    height: float = None,
    border_color: str = CARD_BORDER,
    fill_color: str = CARD_BG,
    pad_x: float = 0.45,
    pad_y: float = 0.35,
) -> VGroup:
    """Wrap a mobject in a clean rounded card."""
    w = width if width is not None else content_mob.width + 2 * pad_x
    h = height if height is not None else content_mob.height + 2 * pad_y
    rect = RoundedRectangle(
        corner_radius=0.18,
        width=w,
        height=h,
        fill_color=fill_color,
        fill_opacity=0.95,
        stroke_color=border_color,
        stroke_width=2.2,
    )
    content_mob.move_to(rect.get_center())
    return VGroup(rect, content_mob)


class CleanMatrix(VGroup):
    """A custom grid-aligned matrix mobject with square brackets and per-cell indexing.

    Avoids any LaTeX runtime dependency while supporting clean row, column,
    and single-entry highlighting in Manim CE.
    """

    def __init__(
        self,
        values,
        h_buff: float = 0.95,
        v_buff: float = 0.72,
        font_size: int = 34,
        text_color: str = TEXT_PRIMARY,
        bracket_color: str = TEXT_PRIMARY,
        entry_colors=None,
        use_markup: bool = False,
        **kwargs,
    ):
        super().__init__(**kwargs)
        self.rows_count = len(values)
        self.cols_count = len(values[0]) if self.rows_count > 0 else 0
        self.entry_mobs = []

        grid = VGroup()
        for r in range(self.rows_count):
            row_mobs = []
            for c in range(self.cols_count):
                val = str(values[r][c])
                col = text_color
                if entry_colors is not None and entry_colors[r][c] is not None:
                    col = entry_colors[r][c]
                if use_markup:
                    mob = MarkupText(val, font=FONT_SANS, font_size=font_size, color=col)
                else:
                    mob = Text(val, font=FONT_SANS, font_size=font_size, weight=BOLD, color=col)
                mob.move_to([c * h_buff, -r * v_buff, 0])
                row_mobs.append(mob)
                grid.add(mob)
            self.entry_mobs.append(row_mobs)

        grid.move_to([0, 0, 0])

        # Build crisp square brackets around the grid
        half_h = (self.rows_count - 1) * v_buff / 2.0 + 0.42
        half_w = (self.cols_count - 1) * h_buff / 2.0 + 0.46
        hook = 0.16

        left_bracket = VGroup(
            Line([-half_w + hook, half_h, 0], [-half_w, half_h, 0], color=bracket_color, stroke_width=3.5),
            Line([-half_w, half_h, 0], [-half_w, -half_h, 0], color=bracket_color, stroke_width=3.5),
            Line([-half_w, -half_h, 0], [-half_w + hook, -half_h, 0], color=bracket_color, stroke_width=3.5),
        )
        right_bracket = VGroup(
            Line([half_w - hook, half_h, 0], [half_w, half_h, 0], color=bracket_color, stroke_width=3.5),
            Line([half_w, half_h, 0], [half_w, -half_h, 0], color=bracket_color, stroke_width=3.5),
            Line([half_w, -half_h, 0], [half_w - hook, -half_h, 0], color=bracket_color, stroke_width=3.5),
        )

        self.grid = grid
        self.left_bracket = left_bracket
        self.right_bracket = right_bracket
        self.brackets = VGroup(left_bracket, right_bracket)
        self.add(self.brackets, self.grid)

    def get_entry(self, r: int, c: int):
        return self.entry_mobs[r][c]

    def get_row(self, r: int) -> VGroup:
        return VGroup(*self.entry_mobs[r])

    def get_col(self, c: int) -> VGroup:
        return VGroup(*[self.entry_mobs[r][c] for r in range(self.rows_count)])

    def highlight_row(self, r: int, color: str = COLOR_ROW, buff: float = 0.14) -> SurroundingRectangle:
        return SurroundingRectangle(
            self.get_row(r),
            color=color,
            fill_color=color,
            fill_opacity=0.16,
            buff=buff,
            corner_radius=0.10,
            stroke_width=2.5,
        )

    def highlight_col(self, c: int, color: str = COLOR_COL, buff: float = 0.14) -> SurroundingRectangle:
        return SurroundingRectangle(
            self.get_col(c),
            color=color,
            fill_color=color,
            fill_opacity=0.16,
            buff=buff,
            corner_radius=0.10,
            stroke_width=2.5,
        )

    def highlight_entry(self, r: int, c: int, color: str = COLOR_RESULT, buff: float = 0.12) -> SurroundingRectangle:
        return SurroundingRectangle(
            self.get_entry(r, c),
            color=color,
            fill_color=color,
            fill_opacity=0.22,
            buff=buff,
            corner_radius=0.08,
            stroke_width=2.8,
        )


def dim_badge(m: int, n: int, color: str = TEXT_MUTED, font_size: int = 24) -> MarkupText:
    """Create a dimension label like '2 × 3'."""
    return MarkupText(f"<b>{m} × {n}</b>", font=FONT_SANS, font_size=font_size, color=color)


def sub(text: str) -> str:
    """Return Pango markup for a clearly legible subscript."""
    return f"<span size='small' rise='-4500'><b>{text}</b></span>"


class BaseMatrixScene(Scene):
    """Base Scene with unified dark slate background and paced animation helpers."""

    def setup(self):
        self.camera.background_color = BG_COLOR
    def play_and_wait(
        self,
        *animations,
        min_pause: float = 10.5,
        run_time: float | None = None,
    ):
        """Play animations and leave a short beat for viewers to read."""
        if animations:
            kwargs = {"run_time": run_time} if run_time is not None else {}
            self.play(*animations, **kwargs)
        self.wait(min_pause)

    def clear_stage(self, run_time: float = 0.6):
        """Fade out all current mobjects cleanly between scenes."""
        if self.mobjects:
            self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=run_time)
            self.wait(0.25)

