"""Generate the Six-Scene Storyboard PDF required for the GitHub repository."""

from __future__ import annotations

from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

from styles import CONCEPT_SUBTITLE, COURSE_NAME, STUDENT_ID, STUDENT_NAME, VIDEO_TITLE

REPO_ROOT = Path(__file__).resolve().parent.parent
OUT_PDF = REPO_ROOT / "Matrices_Storyboard.pdf"


def generate_pdf(output_path: Path = OUT_PDF):
    doc = SimpleDocTemplate(
        str(output_path),
        pagesize=A4,
        leftMargin=1.6 * cm,
        rightMargin=1.6 * cm,
        topMargin=1.6 * cm,
        bottomMargin=1.6 * cm,
        title=f"{VIDEO_TITLE} - Six-Scene Storyboard",
    )

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "TitleCustom",
        parent=styles["Heading1"],
        fontSize=19,
        leading=23,
        textColor=colors.HexColor("#0F172A"),
        spaceAfter=4,
    )
    sub_style = ParagraphStyle(
        "SubCustom",
        parent=styles["Normal"],
        fontSize=10.5,
        leading=14,
        textColor=colors.HexColor("#334155"),
        spaceAfter=10,
    )
    h2_style = ParagraphStyle(
        "H2Custom",
        parent=styles["Heading2"],
        fontSize=12.5,
        leading=16,
        textColor=colors.HexColor("#0F172A"),
        spaceBefore=8,
        spaceAfter=6,
    )
    cell_style = ParagraphStyle(
        "CellCustom",
        parent=styles["Normal"],
        fontSize=9,
        leading=12.5,
        textColor=colors.HexColor("#1E293B"),
    )
    cell_bold = ParagraphStyle(
        "CellBold",
        parent=cell_style,
        fontName="Helvetica-Bold",
        textColor=colors.HexColor("#0F172A"),
    )
    hdr_style = ParagraphStyle(
        "HdrCustom",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=9.5,
        leading=12,
        textColor=colors.white,
    )

    story = []
    story.append(Paragraph(f"{VIDEO_TITLE} — 6-Scene Storyboard", title_style))
    story.append(Paragraph(f"{COURSE_NAME} | {CONCEPT_SUBTITLE}", sub_style))

    meta_data = [
        [
            Paragraph("<b>Student Name:</b>", cell_bold),
            Paragraph(STUDENT_NAME, cell_style),
            Paragraph("<b>Student ID:</b>", cell_bold),
            Paragraph(STUDENT_ID, cell_style),
        ],
        [
            Paragraph("<b>Topic Bank Item:</b>", cell_bold),
            Paragraph("Matrices &amp; matrix operations (Linear Algebra)", cell_style),
            Paragraph("<b>Target Format:</b>", cell_bold),
            Paragraph("16:9 Landscape, 1080p MP4, ~5 min (≤ 7 min max)", cell_style),
        ],
    ]
    meta_table = Table(meta_data, colWidths=[3.3 * cm, 5.5 * cm, 3.0 * cm, 6.0 * cm])
    meta_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F1F5F9")),
                ("BOX", (0, 0), (-1, -1), 0.75, colors.HexColor("#94A3B8")),
                ("INNERGRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )
    story.append(meta_table)
    story.append(Spacer(1, 10))

    story.append(Paragraph("One-Sentence Learning Objective", h2_style))
    obj_table = Table(
        [
            [
                Paragraph(
                    "<i>“By the end of this video, the viewer will be able to explain what matrix dimensions "
                    "and entries mean, add compatible matrices, multiply a matrix by a scalar, and multiply "
                    "compatible matrices step by step.”</i>",
                    cell_style,
                )
            ]
        ],
        colWidths=[17.8 * cm],
    )
    obj_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#E0F2FE")),
                ("BOX", (0, 0), (-1, -1), 1.0, colors.HexColor("#0284C7")),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
                ("LEFTPADDING", (0, 0), (-1, -1), 10),
                ("RIGHTPADDING", (0, 0), (-1, -1), 10),
            ]
        )
    )
    story.append(obj_table)
    story.append(Spacer(1, 10))

    story.append(Paragraph("Six-Scene Storyboard Plan (with Opening Frame)", h2_style))

    rows = [
        [
            Paragraph("Scene", hdr_style),
            Paragraph("Purpose", hdr_style),
            Paragraph("Visual &amp; Math Plan", hdr_style),
        ],
        [
            Paragraph("<b>Opening Frame</b><br/>(~9s)", cell_bold),
            Paragraph("Identify title, concept, student name, and ID.", cell_style),
            Paragraph(
                "Clean dark-slate title card showing Course Name, Video Title, Concept Subtitle, and student name/ID.",
                cell_style,
            ),
        ],
        [
            Paragraph("<b>1. Hook / Context</b><br/>(~35s)", cell_bold),
            Paragraph("Spark curiosity and motivate why matrices exist.", cell_style),
            Paragraph(
                "<b>Visuals:</b> Campus cafe scenario with 3 labeled data tables: Day 1 Cups Sold (2×3), Day 2 Cups Sold (2×3), and Price &amp; Profit ($) (3×2).<br/>"
                "<b>Math:</b> D1 = [[4,2,1],[3,5,2]], D2 = [[1,3,2],[2,1,4]], P = [[3,1],[2,1],[4,2]].",
                cell_style,
            ),
        ],
        [
            Paragraph("<b>2. Concept Introduction</b><br/>(~45s)", cell_bold),
            Paragraph("State the learning goal, formal definition, and key notation.", cell_style),
            Paragraph(
                "<b>Visuals:</b> Learning Objective card followed by formal matrix definition, Matrix A = [[4,2,1],[3,5,2]] with animated row highlights (sky blue), column highlights (amber), braces for m=2 rows and n=3 columns, and entry card a<sub>ij</sub>.<br/>",
                cell_style,
            ),
        ],
        [
            Paragraph("<b>3. Visual Intuition</b><br/>(~45s)", cell_bold),
            Paragraph("Build grid &amp; index-order intuition before algebraic operations.", cell_style),
            Paragraph(
                "<b>Visuals:</b> Intersect Row 1 &amp; Col 2 to locate a<sub>12</sub> = 2, then swap to Row 2 &amp; Col 1 to show a<sub>21</sub> = 3 (a<sub>12</sub> ≠ a<sub>21</sub>). Next, compare a 2×3 grid vs a 3×2 grid (mismatch) vs another 2×3 grid (one-to-one alignment).",
                cell_style,
            ),
        ],
        [
            Paragraph("<b>4. Worked Examples</b><br/>(~140s)", cell_bold),
            Paragraph("Teach addition, scalar multiplication, and matrix multiplication step by step.", cell_style),
            Paragraph(
                "<b>4A Addition:</b> [[2,5],[1,4]] + [[3,-1],[6,2]] = [[5,4],[7,6]] entry-by-entry; show 2×2 + 2×3 = Undefined.<br/>"
                "<b>4B Scalar:</b> 3 · [[2,-1],[4,5]] = [[6,-3],[12,15]] (dimensions preserved).<br/>"
                "<b>4C Multiplication:</b> A(2×3)·B(3×2) → inner 3=3 matches → 2×2 result. Highlight each row of A and column of B, animate dot products: (1,1)=20, (1,2)=8, (2,1)=27, (2,2)=12.<br/>"
                "<b>4D Mismatch &amp; Order:</b> (2×3)·(2×2) = Undefined (3≠2). Show X=[[1,2],[0,3]], Y=[[2,1],[4,0]] gives XY=[[10,1],[12,0]] ≠ YX=[[2,7],[4,8]].",
                cell_style,
            ),
        ],
        [
            Paragraph("<b>5. Interpretation</b><br/>(~40s)", cell_bold),
            Paragraph("Connect algebra back to real-world meaning &amp; summarize rules.", cell_style),
            Paragraph(
                "<b>Visuals:</b> Label A (Cups Sold), B (Price &amp; Profit), and AB = [[20,8],[27,12]] showing North Branch ($20 revenue, $8 profit) and South Branch ($27 revenue, $12 profit). Display a clean 3-rule validity summary panel.",
                cell_style,
            ),
        ],
        [
            Paragraph("<b>6. Summary &amp; Credits</b><br/>(~30s)", cell_bold),
            Paragraph("Reinforce 3 takeaways and show sources, credits, and AI disclosure.", cell_style),
            Paragraph(
                "<b>Visuals:</b> Closing frame with 3 Core Takeaways, textbook/tool references, author name/ID, licensed music credit, and AI-use disclosure.",
                cell_style,
            ),
        ],
    ]

    sb_table = Table(rows, colWidths=[3.2 * cm, 4.1 * cm, 10.5 * cm], repeatRows=1)
    sb_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0F172A")),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
                ("BOX", (0, 0), (-1, -1), 0.9, colors.HexColor("#334155")),
                ("INNERGRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                ("LEFTPADDING", (0, 0), (-1, -1), 6),
                ("RIGHTPADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )
    story.append(sb_table)

    doc.build(story)
    print(f"Generated storyboard PDF: {output_path}")


if __name__ == "__main__":
    generate_pdf()
