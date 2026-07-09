from datetime import datetime
from decimal import Decimal
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

from formatting import money, shares


def generate_pdf_report(
    results,
    output_file
):
    """
    Generate a printable FIFO report in PDF format.
    """

    output_path = Path(output_file)
    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    styles = getSampleStyleSheet()

    title_style = styles["Heading1"]
    title_style.alignment = TA_CENTER

    heading_style = styles["Heading2"]

    normal_style = styles["BodyText"]
    table_style = styles["BodyText"]
    table_style.fontName = "Helvetica"
    table_style.fontSize = 8
    table_style.leading = 10

    story = []

    #
    # Title
    #

    story.append(
        Paragraph(
            "Trading212 Tax Report",
            title_style
        )
    )

    story.append(
        Paragraph(
            "Tax Year 2025",
            heading_style
        )
    )

    story.append(
        Paragraph(
            f"Generated: {datetime.now().strftime('%d %B %Y %H:%M')}",
            normal_style
        )
    )

    story.append(
        Spacer(
            1,
            0.75 * cm
        )
    )

    #
    # Summary calculations
    #

    total_gain = Decimal("0")
    total_loss = Decimal("0")

    for sale in results:

        gain = sale["gain"]

        if gain >= 0:
            total_gain += gain
        else:
            total_loss += gain

    summary_data = [

        [
            "Realised Gains",
            money(total_gain)
        ],

        [
            "Realised Losses",
            money(total_loss)
        ],

        [
            "Net Result",
            money(
                total_gain + total_loss
            )
        ],

        [
            "Disposals",
            str(len(results))
        ]

    ]

    summary_table = Table(
        summary_data,
        colWidths=[
            8 * cm,
            5 * cm
        ]
    )

    summary_table.setStyle(

        TableStyle(

            [

                (
                    "GRID",
                    (0, 0),
                    (-1, -1),
                    0.5,
                    colors.grey
                ),

                (
                    "BACKGROUND",
                    (0, 0),
                    (-1, 0),
                    colors.lightgrey
                ),

                (
                    "FONTNAME",
                    (0, 0),
                    (-1, -1),
                    "Helvetica"
                ),

                (
                    "BOTTOMPADDING",
                    (0, 0),
                    (-1, -1),
                    6
                )

            ]

        )

    )

    story.append(summary_table)

    story.append(
        Spacer(
            1,
            1 * cm
        )
    )

    #
    # Disposal table heading
    #

    story.append(
        Paragraph(
            "Realised Disposals",
            heading_style
        )
    )

    story.append(
        Spacer(
            1,
            0.4 * cm
        )
    )

    table_data = [

        [

            "Sale Date",
            "Security",
            "ISIN",
            "Shares",
            "Cost (€)",
            "Proceeds (€)",
            "Gain/Loss (€)"

        ]

    ]

    for sale in results:

        security = (
            sale["name"]
            or sale["ticker"]
            or sale["isin"]
        )

        table_data.append(

            [

                sale["date"].strftime(
                    "%Y-%m-%d"
                ),

                Paragraph(
                    security,
                    table_style
                ),

                Paragraph(
                    sale["isin"],
                    table_style
                ),

                shares(
                    sale["shares"]
                ),

                money(
                    sale["cost"]
                ),

                money(
                    sale["proceeds"]
                ),

                money(
                    sale["gain"]
                )

            ]

        )

    table = Table(
        table_data,
        colWidths=[
            2.5 * cm,  # Date
            5.8 * cm,  # Security
            3.2 * cm,  # ISIN
            2.0 * cm,  # Shares
            2.3 * cm,  # Cost
            2.3 * cm,  # Proceeds
            2.3 * cm  # Gain
        ]
    )

    table.setStyle(

        TableStyle(

            [

                (
                    "BACKGROUND",
                    (0, 0),
                    (-1, 0),
                    colors.lightgrey
                ),

                (
                    "TEXTCOLOR",
                    (0, 0),
                    (-1, 0),
                    colors.black
                ),

                (
                    "FONTNAME",
                    (0, 0),
                    (-1, 0),
                    "Helvetica-Bold"
                ),

                (
                    "FONTNAME",
                    (0, 1),
                    (-1, -1),
                    "Helvetica"
                ),

                (
                    "FONTSIZE",
                    (0, 0),
                    (-1, -1),
                    8
                ),

                (
                    "GRID",
                    (0, 0),
                    (-1, -1),
                    0.25,
                    colors.grey
                ),

                (
                    "BOTTOMPADDING",
                    (0, 0),
                    (-1, 0),
                    8
                ),

                (
                    "TOPPADDING",
                    (0, 1),
                    (-1, -1),
                    4
                ),

                (
                    "BOTTOMPADDING",
                    (0, 1),
                    (-1, -1),
                    4
                ),

                (
                    "VALIGN",
                    (0, 0),
                    (-1, -1),
                    "MIDDLE"
                )

            ]

        )

    )

    story.append(table)

    story.append(
        Spacer(
            1,
            0.75 * cm
        )
    )

    story.append(

        Paragraph(
            "<b>Methodology</b>",
            heading_style
        )

    )

    story.append(

        Paragraph(
            (
                "This report was generated automatically from a "
                "Trading212 transaction export. "
                "Realised capital gains and losses were calculated "
                "using the FIFO (First-In, First-Out) accounting "
                "method. This report is intended to support the "
                "preparation of a German tax return."
            ),
            normal_style
        )

    )

    doc = SimpleDocTemplate(

        str(output_path),

        pagesize=(21 * cm, 29.7 * cm),

        rightMargin=1.5 * cm,

        leftMargin=1.5 * cm,

        topMargin=1.5 * cm,

        bottomMargin=1.5 * cm

    )

    doc.build(story)

    print()

    print(
        f"PDF report written to {output_path}"
    )