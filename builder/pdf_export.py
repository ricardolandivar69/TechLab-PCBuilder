"""PDF estilizado de cotizacion demostrativa, sin informacion personal."""
from io import BytesIO
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas


NAVY = colors.HexColor("#062E4F")
NAVY_DEEP = colors.HexColor("#041F35")
CYAN = colors.HexColor("#15D8F4")
CYAN_SOFT = colors.HexColor("#E8FBFF")
VIOLET = colors.HexColor("#6670FF")
TEXT = colors.HexColor("#102A43")
MUTED = colors.HexColor("#486581")
LINE = colors.HexColor("#D9E6F2")
ROW_ALT = colors.HexColor("#F7FBFF")
GREEN = colors.HexColor("#17B26A")
RED = colors.HexColor("#E25563")


def _draw_text(c, text, x, y, font="Helvetica", size=10, color=TEXT):
    c.setFont(font, size)
    c.setFillColor(color)
    c.drawString(x, y, text)


def _draw_right(c, text, x, y, font="Helvetica", size=10, color=TEXT):
    c.setFont(font, size)
    c.setFillColor(color)
    c.drawRightString(x, y, text)


def render_quote_pdf(summary):
    stream = BytesIO()
    c = canvas.Canvas(stream, pagesize=A4)
    width, height = A4
    c.setTitle("TechLab PCBuilder - Cotizacion demostrativa")

    margin = 34
    content_w = width - (margin * 2)

    # Background
    c.setFillColor(colors.white)
    c.rect(0, 0, width, height, fill=1, stroke=0)

    # Header card
    header_h = 124
    header_y = height - margin - header_h
    c.setFillColor(NAVY)
    c.roundRect(margin, header_y, content_w, header_h, 22, fill=1, stroke=0)

    # Decorative shapes
    c.setFillColor(colors.Color(1, 1, 1, alpha=0.06))
    c.circle(width - 72, header_y + 72, 54, fill=1, stroke=0)
    c.circle(width - 120, header_y + 34, 28, fill=1, stroke=0)

    # Logo block
    logo_candidates = [
        Path(__file__).resolve().parent / "static" / "builder" / "favicon-techlab.png",
        Path(__file__).resolve().parent / "static" / "builder" / "techlab-isotipo.png",
    ]
    logo_path = next((p for p in logo_candidates if p.exists()), None)
    logo_x = margin + 18
    logo_y = header_y + 24
    if logo_path:
        c.setFillColor(colors.white)
        c.roundRect(logo_x, logo_y, 84, 76, 18, fill=1, stroke=0)
        c.drawImage(ImageReader(str(logo_path)), logo_x + 8, logo_y + 8, width=68, height=60, preserveAspectRatio=True, mask='auto')

    text_x = logo_x + 102
    _draw_text(c, "TECHLAB PCBUILDER", text_x, header_y + 86, "Helvetica-Bold", 24, colors.white)
    _draw_text(c, "Cotizacion academica · valores referenciales en USD", text_x, header_y + 66, "Helvetica", 11, colors.HexColor("#C4E7FF"))
    _draw_text(c, "Servicio tecnico · Plataforma de ensamblaje", text_x, header_y + 48, "Helvetica", 10, colors.HexColor("#8DDFF1"))

    # Metrics cards
    card_y = header_y - 84
    small_w = (content_w - 16) / 2
    for i in range(2):
        x = margin + (small_w + 16) * i
        c.setFillColor(CYAN_SOFT if i == 0 else colors.white)
        c.roundRect(x, card_y, small_w, 68, 18, fill=1, stroke=0)
        c.setStrokeColor(colors.HexColor("#D9EDF8"))
        c.roundRect(x, card_y, small_w, 68, 18, fill=0, stroke=1)

    # Left metrics
    lx = margin + 20
    _draw_text(c, "TOTAL ESTIMADO", lx, card_y + 46, "Helvetica-Bold", 10, MUTED)
    _draw_text(c, f"${summary['total']:,}", lx, card_y + 19, "Helvetica-Bold", 26, NAVY)
    _draw_text(c, "USD", lx + 112, card_y + 24, "Helvetica-Bold", 11, CYAN)

    # Right metrics
    rx = margin + small_w + 36
    _draw_text(c, "CONSUMO / FUENTE", rx, card_y + 46, "Helvetica-Bold", 10, MUTED)
    _draw_text(c, f"{summary['expected_watts']} W", rx, card_y + 23, "Helvetica-Bold", 18, NAVY)
    _draw_text(c, f"Fuente sugerida: {summary['suggested_psu_watts']} W", rx + 108, card_y + 24, "Helvetica", 11, MUTED)

    # Table header
    table_top = card_y - 26
    c.setFillColor(NAVY_DEEP)
    c.roundRect(margin, table_top - 28, content_w, 28, 12, fill=1, stroke=0)
    _draw_text(c, "COMPONENTE", margin + 16, table_top - 18, "Helvetica-Bold", 11, colors.white)
    _draw_right(c, "PRECIO (USD)", width - margin - 16, table_top - 18, "Helvetica-Bold", 11, colors.white)

    # Table rows
    row_h = 38
    y = table_top - 28
    for index, item in enumerate(summary["lines"]):
        y -= row_h
        c.setFillColor(ROW_ALT if index % 2 == 0 else colors.white)
        c.roundRect(margin, y, content_w, row_h - 2, 10, fill=1, stroke=0)
        c.setStrokeColor(LINE)
        c.roundRect(margin, y, content_w, row_h - 2, 10, fill=0, stroke=1)

        category = str(item["category"])
        name = str(item["name"])
        line1 = f"{category}"
        line2 = name
        _draw_text(c, line1, margin + 16, y + 22, "Helvetica-Bold", 10.2, NAVY)
        _draw_text(c, line2, margin + 16, y + 9, "Helvetica", 9.6, TEXT)
        _draw_right(c, f"${item['price']:,}", width - margin - 16, y + 14, "Helvetica-Bold", 12, NAVY)

    # Compatibility / note panel
    panel_y = y - 84
    panel_h = 66
    c.setFillColor(colors.white)
    c.roundRect(margin, panel_y, content_w, panel_h, 18, fill=1, stroke=0)
    c.setStrokeColor(LINE)
    c.roundRect(margin, panel_y, content_w, panel_h, 18, fill=0, stroke=1)

    compatible = bool(summary.get("compatible", True))
    badge_color = GREEN if compatible else RED
    badge_text = "CONFIGURACION VERIFICADA" if compatible else "CONFIGURACION CON OBSERVACIONES"
    c.setFillColor(badge_color)
    c.roundRect(margin + 16, panel_y + 22, 182, 24, 12, fill=1, stroke=0)
    _draw_text(c, badge_text, margin + 28, panel_y + 30, "Helvetica-Bold", 9.5, colors.white)
    _draw_text(c, "Comprobaciones educativas; no reemplazan una validacion tecnica profesional.", margin + 215, panel_y + 31, "Helvetica", 9.5, MUTED)

    # Footer
    footer_y = 30
    c.setStrokeColor(CYAN)
    c.setLineWidth(1)
    c.line(margin, footer_y + 18, width - margin, footer_y + 18)
    _draw_text(c, "TechLab PCBuilder · Prototipo academico UNEMI", margin, footer_y, "Helvetica-Oblique", 8.8, MUTED)
    _draw_right(c, "No constituye una oferta comercial real.", width - margin, footer_y, "Helvetica-Oblique", 8.8, MUTED)

    c.showPage()
    c.save()
    return stream.getvalue()
