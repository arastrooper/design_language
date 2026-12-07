"""Build the Shodh design-language reference PDF."""

import argparse
from pathlib import Path

from reportlab.pdfgen.canvas import Canvas

from deck import ASSETS, HEIGHT, ROOT, TOKENS, WIDTH, arrow, callout, headline, media, panel, scaffold, text

IMAGES = ASSETS / "images"


def cover(pdf):
    scaffold(pdf, 1, "DESIGN LANGUAGE", footer="SHODH AI  /  DECK STARTER")
    end = text(pdf, "A visual system for presenting industrial AI.", 57, 137, 655,
               role="cover", color="navy", max_height=192)
    text(pdf, "A reusable deck for sales conversations, technical reviews and company updates.",
         57, end + 45, 600, role="body", max_height=78)
    media(pdf, IMAGES / "cover-cleanroom-wide.jpg", *TOKENS["media"]["cover_frame"],
          radius=TOKENS["radii"]["cover_media"])


def narrative(pdf):
    scaffold(pdf, 2, "TEXT-LED NARRATIVE")
    end = headline(pdf, "Open with a problem the audience recognises.")
    end = text(pdf, "Set the context in one paragraph. Show where the work happens today and why it matters to the person across the table.",
               57, end + 67, 1030, role="narrative", max_height=117)
    text(pdf, "Use a second paragraph to name the bottleneck. Explain what changes if the team solves it.",
         57, end + 38, 1030, role="narrative", max_height=117)


def three_scales(pdf):
    scaffold(pdf, 3, "CONNECTED MODEL")
    headline(pdf, "One model across three physical scales.")
    text(pdf, "Show what the model connects. Give each scale a subject the audience can recognise.",
         57, 161, 1166, max_height=52)
    panel(pdf, 57, 233, 1166, 295, border=True)
    text(pdf, "ONE UNIFIED CROSS-SCALE WORLD MODEL", 76, 251, 1128, role="label",
         color="blue", max_height=19)
    for i, (scale, name, caption, asset) in enumerate((
        ("NANOMETRES", "Molecular physics", "Binding, charge and stability.", "molecular"),
        ("MICROMETRES", "Process physics", "Transport, separation and formulation.", "process"),
        ("METRES", "Equipment physics", "Fluid dynamics, skids and production systems.", "equipment"),
    )):
        x = 76 + 392 * i
        w, h = (TOKENS["media"][key] for key in ("scale_width", "scale_height"))
        text(pdf, scale, x, 288, w, role="label", color="blue", max_height=19)
        media(pdf, IMAGES / f"lucan-{asset}-physics.jpg", x, 321, w, h)
        text(pdf, name, x, 434, w, role="card_title", color="navy", max_height=28)
        text(pdf, caption, x, 466, w, role="card_body", max_height=44)
        if i < 2:
            arrow(pdf, x + 351, x + 385, 372, both=True)
    callout(pdf, "Close with what this connection enables.")


def product_grid(pdf):
    scaffold(pdf, 4, "PRODUCTS OR PROOF")
    headline(pdf, "Compare related capabilities in one grid.")
    for i, (title, label, body) in enumerate((
        ("Diagnose", "ROOT CAUSE", "Trace the physical conditions associated with an unexpected batch outcome."),
        ("Predict", "CONSEQUENCES", "Estimate how proposed changes affect the manufacturing process."),
        ("Design", "OPERATING CONDITIONS", "Explore candidate conditions against the desired outcome."),
        ("Scale", "PROCESS TRANSFER", "Evaluate how a process may behave on different equipment."),
    )):
        x, y = 57 + (i % 2) * (572 + TOKENS["grid"]["gutter"]), 179 + (i // 2) * 183
        panel(pdf, x, y, 572, 161, border=True)
        text(pdf, title, x + 19, y + 17, 530, role="card_title", color="navy", max_height=28)
        text(pdf, label, x + 19, y + 53, 530, role="label", color="blue", max_height=19)
        text(pdf, body, x + 19, y + 82, 530, max_height=78)
    callout(pdf, "Reserve the strongest emphasis for the next step.")


def roadmap(pdf):
    scaffold(pdf, 5, "SALES ROADMAP")
    headline(pdf, "Show the customer what happens next.")
    for i, (label, title, body) in enumerate((
        ("01  /  SCOPE", "Pick the process", "Agree on the decision to improve, the available data and the operating limits."),
        ("02  /  TEST", "Define success", "Choose a baseline, a measurable outcome and the evaluation method."),
        ("03  /  EXPAND", "Plan the rollout", "Use the result to decide where the capability can be reused."),
    )):
        x = 57 + i * 394
        panel(pdf, x, 205, 378, 260, border=True)
        text(pdf, label, x + 18, 225, 342, role="label", color="blue", max_height=19)
        text(pdf, title, x + 18, 264, 342, role="card_title", color="navy", max_height=56)
        text(pdf, body, x + 18, 332, 342, max_height=104)
    callout(pdf, "End on the decision you want the audience to make.")


def foundations(pdf):
    scaffold(pdf, 6, "VISUAL FOUNDATIONS")
    headline(pdf, "Colour, type and layout at a glance.")
    for i, (name, color) in enumerate(TOKENS["colors"].items()):
        x = 57 + i * 168
        panel(pdf, x, 185, 150, 51, fill=name, border=True)
        text(pdf, name.upper(), x, 247, 150, role="label", color="navy", max_height=19)
        text(pdf, color, x, 272, 150, role="card_body", max_height=22)
    panel(pdf, 57, 327, 1166, 228, border=True)
    text(pdf, "SYNE REGULAR + BOLD", 78, 346, 520, role="label", color="blue", max_height=19)
    text(pdf, "16:9 REFERENCE CANVAS", 665, 346, 520, role="label", color="blue", max_height=19)
    for index, line in enumerate((
        "Cover 43 pt · Slide title 39 pt",
        "Narrative 28 pt · Body 20 pt",
        "Card title 23 pt · Card body 17 pt",
        "Section label 15 pt · Footer 14 pt",
    )):
        text(pdf, line, 78, 382 + index * 34, 520, max_height=26)
    for index, line in enumerate((
        "1280 × 720 design coordinates",
        "57 pt left and right content margins",
        "22 pt gutter in a two-column layout",
        "2× or more effective pixels for photo crops",
    )):
        text(pdf, line, 665, 382 + index * 34, 520, max_height=26)


def build(output):
    output.parent.mkdir(parents=True, exist_ok=True)
    pdf = Canvas(str(output), pagesize=(WIDTH, HEIGHT), pageCompression=1, invariant=1)
    pdf.setTitle("Shodh AI | Deck Design Language")
    pdf.setAuthor("Shodh AI")
    for slide in (cover, narrative, three_scales, product_grid, roadmap, foundations):
        slide(pdf)
        pdf.showPage()
    pdf.save()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "build/example.pdf")
    build(parser.parse_args().output)
