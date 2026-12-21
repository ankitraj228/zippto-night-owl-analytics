"""Render a paginated executive brief with vector figures and auditable SQL."""

from html import escape
from itertools import groupby

from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (
    Flowable,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

ink = "#122D46"
green = "#007769"
orange = "#B94D2D"
light = "#EAF2F5"


class Trend(Flowable):
    def __init__(self, title, series):
        super().__init__()
        self.title = title
        self.series = series
        self.height = 188
        self.width = 640

    def draw(self):
        c = self.canv
        c.setFillColor(ink)
        c.setFont("Helvetica-Bold", 12)
        c.drawString(0, 169, self.title)
        all_y = [v for _, _, ys in self.series for v in ys]
        max_x = max(max(xs) for _, xs, _ in self.series)
        low, high = min(all_y), max(all_y)
        pad = max((high - low) * 0.12, 0.0001)
        low -= pad
        high += pad

        def x(i):
            return 59 + 555 * (i - 1) / (max_x - 1)

        def y(v):
            return 31 + 106 * (v - low) / (high - low)

        c.setFont("Helvetica", 9)
        for i in range(5):
            val = low + i * (high - low) / 4
            c.setStrokeColor(light)
            c.line(53, y(val), 626, y(val))
            c.setFillColor(ink)
            c.drawRightString(
                48, y(val) - 3, f"{val:,.0f}" if high > 100 else f"{val:.3f}"
            )
        for i in range(1, max_x + 1):
            c.drawCentredString(x(i), 15, f"W{i}")
        for j, (name, xs, ys) in enumerate(self.series):
            color = [green, orange][j]
            c.setFillColor(color)
            c.setStrokeColor(color)
            c.setLineWidth(2)
            c.drawString(395 + 120 * j, 169, name)
            for k, (week, val) in enumerate(zip(xs, ys)):
                if k:
                    c.line(x(xs[k - 1]), y(ys[k - 1]), x(week), y(val))
                c.circle(x(week), y(val), 3, stroke=0, fill=1)


def publish(path, text, weekly, forecast):
    def furniture(c, doc):
        c.saveState()
        c.setFillColor(ink)
        c.rect(0, 842, 740, 58, stroke=0, fill=1)
        c.setFillColor(colors.white)
        c.setFont("Helvetica-Bold", 12)
        c.drawString(
            46,
            864,
            "ZIPPTO    /    NIGHT OWL                                     FINANCE   +   GROWTH",
        )
        c.setFillColor(ink)
        c.setFont("Helvetica", 9)
        c.drawString(
            46,
            25,
            "Launch review     /     28 Sep - 22 Nov 2026     /     INR     /     IST",
        )
        c.drawRightString(694, 25, str(doc.page))
        c.restoreState()

    doc = SimpleDocTemplate(
        str(path),
        pagesize=(740, 900),
        leftMargin=40,
        rightMargin=40,
        topMargin=74,
        bottomMargin=42,
        title="Zippto | Night Owl decision and evidence",
    )
    body = ParagraphStyle(
        "body",
        fontName="Helvetica",
        fontSize=11,
        leading=15,
        textColor=ink,
        spaceAfter=8,
    )
    title = ParagraphStyle(
        "section",
        parent=body,
        fontName="Helvetica-Bold",
        fontSize=16,
        leading=19,
        textColor=green,
        spaceBefore=8,
        keepWithNext=True,
    )
    code = ParagraphStyle(
        "code",
        parent=body,
        fontName="Courier",
        fontSize=9,
        leading=12,
        backColor=light,
        borderPadding=5,
        spaceBefore=5,
        spaceAfter=12,
    )
    items = []
    is_sql = False
    for grid, lines in groupby(text.splitlines(), lambda s: s.startswith("|")):
        if grid:
            raw = [line.strip("|").split("|") for line in lines]
            rows = [raw[0], *raw[2:]]
            n = len(rows[0])

            def cell(value, header):
                v = value.strip().replace("_", " ") if header else value.strip()
                if "." in v and v.endswith("0000"):
                    try:
                        v = f"{float(v):,.2f}"
                    except ValueError:
                        pass
                style = ParagraphStyle(
                    "cell",
                    fontName="Helvetica-Bold" if header else "Helvetica",
                    fontSize=8 if n > 7 else 9,
                    leading=11,
                    textColor="white" if header else ink,
                )
                return Paragraph(escape(v), style)

            lengths = [
                max(len(row[j].strip()) for row in rows) ** 0.65 for j in range(n)
            ]
            widths = [42 + (644 - 42 * n) * v / sum(lengths) for v in lengths]
            t = Table(
                [[cell(v, i == 0) for v in row] for i, row in enumerate(rows)],
                colWidths=widths,
                repeatRows=1,
                hAlign="LEFT",
            )
            t.setStyle(
                TableStyle(
                    [
                        ("BACKGROUND", (0, 0), (-1, 0), ink),
                        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [light, "white"]),
                        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                        ("LEFTPADDING", (0, 0), (-1, -1), 4),
                        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                    ]
                )
            )
            items.extend([t, Spacer(1, 10)])
            continue
        for line in lines:
            if not line:
                continue
            if line.startswith("```"):
                is_sql = not is_sql
                continue
            if line.startswith(
                (
                    "# Appendix",
                    "## Hourly unit economics",
                    "## Randomization",
                    "## Reconciliation",
                    "## AI judgment",
                    "## Four weeks",
                    "## Does demand persist",
                    "## From basket",
                )
            ):
                items.append(PageBreak())
            items.append(
                Paragraph(
                    escape(line.lstrip("# ").replace("**", "")),
                    code if is_sql else title if line.startswith("#") else body,
                )
            )
            if line.startswith("## Does demand persist"):
                for metric, label in [
                    ("frequency", "Night orders per assigned customer"),
                    ("margin", "Allocated contribution per assigned customer (INR)"),
                ]:
                    items.append(
                        Trend(
                            label,
                            [
                                (arm, g.wk.tolist(), g[metric].tolist())
                                for arm, g in weekly.groupby("arm")
                            ],
                        )
                    )
            if line.startswith("## Four weeks"):
                history = weekly.groupby("wk").orders.sum()
                items.append(
                    Trend(
                        "Night deliveries across all four cities",
                        [
                            ("Observed", history.index.tolist(), history.tolist()),
                            (
                                "Forecast",
                                [8, *forecast.week],
                                [history.iloc[-1], *forecast.orders],
                            ),
                        ],
                    )
                )
    doc.build(items, onFirstPage=furniture, onLaterPages=furniture)
