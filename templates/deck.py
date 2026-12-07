"""Shodh slide primitives. Coordinates start at the top left."""

from io import BytesIO
import json
from pathlib import Path

from PIL import Image
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
TOKENS = json.loads((ROOT / "tokens/deck.json").read_text(encoding="utf-8"))
WIDTH = TOKENS["canvas"]["width"]
HEIGHT = TOKENS["canvas"]["height"]
GRID = TOKENS["grid"]
COLORS = {name: HexColor(value) for name, value in TOKENS["colors"].items()}
RADIUS = TOKENS["radii"]

for name, file in (("Syne", "Syne-Regular.ttf"), ("SyneBold", "Syne-Bold.ttf")):
    pdfmetrics.registerFont(TTFont(name, str(ASSETS / "fonts" / file)))
pdfmetrics.registerFontFamily("Syne", normal="Syne", bold="SyneBold")


def text(pdf, value, x, y, width, *, role="body", color="ink", max_height):
    style = TOKENS["type"][role]
    paragraph = Paragraph(value, ParagraphStyle(
        role,
        fontName="SyneBold" if style["bold"] else "Syne",
        fontSize=style["size"],
        leading=style["leading"],
        textColor=COLORS[color],
    ))
    _, height = paragraph.wrap(width, HEIGHT)
    if height > max_height or x < 0 or y < 0 or x + width > WIDTH or y + height > HEIGHT:
        raise ValueError(f"{role} exceeds its text box: {value!r} ({height:.0f} pt)")
    paragraph.drawOn(pdf, x, HEIGHT - y - height)
    return y + height


def panel(pdf, x, y, width, height, *, fill="panel", radius=RADIUS["card"], border=False):
    pdf.setFillColor(COLORS[fill])
    pdf.setStrokeColor(COLORS["rule"])
    pdf.setLineWidth(0.9)
    pdf.roundRect(x, HEIGHT - y - height, width, height, radius, fill=1, stroke=border)


def media(pdf, path, x, y, width, height, *, radius=RADIUS["media"], fit="cover", position=(0.5, 0.5)):
    """Crop photographs to cover or fit logos within an inner box."""
    if fit not in ("cover", "contain") or any(not 0 <= p <= 1 for p in position):
        raise ValueError("Use cover or contain and a crop position between 0 and 1.")
    with Image.open(path) as source:
        source_width, source_height = source.size
        if fit == "cover":
            scale = max(width / source_width, height / source_height)
            crop_width, crop_height = width / scale, height / scale
            left = (source_width - crop_width) * position[0]
            top = (source_height - crop_height) * position[1]
            if 1 / scale < TOKENS["media"]["min_pixel_ratio"]:
                raise ValueError(f"Need at least 2× effective pixels after cropping: {path}")
            cropped = source.crop(tuple(map(round, (
                left, top, left + crop_width, top + crop_height,
            ))))
            encoded = BytesIO()
            cropped.convert("RGB").save(encoded, "JPEG", quality=94, subsampling=0, optimize=True)
            encoded.seek(0)
            image = ImageReader(encoded)
        else:
            scale = min(width / source_width, height / source_height)
            image_width, image_height = source_width * scale, source_height * scale
            x += (width - image_width) / 2
            y += (height - image_height) / 2
            width, height = image_width, image_height
            image = ImageReader(source)
        pdf.saveState()
        if radius:
            clip = pdf.beginPath()
            clip.roundRect(x, HEIGHT - y - height, width, height, radius)
            pdf.clipPath(clip, stroke=0, fill=0)
        pdf.drawImage(image, x, HEIGHT - y - height, width, height, mask="auto")
        pdf.restoreState()


def scaffold(pdf, page, section, *, footer="www.shodh.ai"):
    pdf.drawImage(str(ASSETS / "images" / "deck-background.jpg"), 0, 0, WIDTH, HEIGHT)
    panel(pdf, *TOKENS["canvas"]["frame"], fill="paper", radius=TOKENS["canvas"]["frame_radius"])
    left, right = GRID["left"], GRID["right"]
    pdf.setStrokeColor(COLORS["rule"])
    pdf.setLineWidth(1)
    for y in (GRID["header_rule"], GRID["footer_rule"]):
        pdf.line(left, HEIGHT - y, right, HEIGHT - y)
    pdf.setFont("SyneBold", 22)
    pdf.setFillColor(COLORS["navy"])
    pdf.drawString(left, HEIGHT - 58, "Shodh AI")
    pdf.setFillColor(COLORS["blue"])
    pdf.setFont("SyneBold", TOKENS["type"]["label"]["size"])
    pdf.drawRightString(right, HEIGHT - 55, section)
    text(pdf, footer, left, 664, 900, role="footer", color="blue", max_height=17)
    pdf.setFont("Syne", TOKENS["type"]["footer"]["size"])
    pdf.setFillColor(COLORS["blue"])
    pdf.drawRightString(right, HEIGHT - 679, f"{page:02d}")


def headline(pdf, value):
    return text(pdf, value, GRID["left"], GRID["title_y"], GRID["right"] - GRID["left"],
                role="title", color="navy", max_height=86)


def arrow(pdf, left, right, y, *, both=False):
    y = HEIGHT - y
    pdf.setStrokeColor(COLORS["blue"])
    pdf.setLineWidth(1.6)
    pdf.line(left, y, right, y)
    for offset in (-5, 5):
        pdf.line(right - 6, y + offset, right, y)
        if both:
            pdf.line(left + 6, y + offset, left, y)


def callout(pdf, value):
    panel(pdf, 57, 579, 1166, 51, fill="navy", radius=10)
    text(pdf, value, 76, 590, 1128, role="card_title", color="white", max_height=28)
