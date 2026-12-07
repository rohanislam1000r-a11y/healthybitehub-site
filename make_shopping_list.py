#!/usr/bin/env python3
"""Build the FREE 1-page A4 High-Protein Grocery Shopping List PDF.

Durable asset: writes to ~/workspace/healthybitehub-site/assets/downloads/
build.py copies it into site/ on every build, so it never gets wiped.
"""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(ROOT, "assets", "downloads")
OUT = os.path.join(OUT_DIR, "high-protein-grocery-shopping-list.pdf")

SECTIONS = [
    ("1. Protein", ["Chicken breast", "Salmon fillet", "Eggs (dozen)", "Greek yogurt",
                    "Cottage cheese", "Firm tofu", "Canned beans (kidney / black)",
                    "Whey protein powder"]),
    ("2. Carbs & Grains", ["Quinoa", "Rice", "Rolled oats", "Sweet potato",
                            "Wholemeal bread / wraps", "Chia seeds"]),
    ("3. Vegetables & Fruit", ["Baby spinach", "Kale", "Broccoli", "Cherry tomatoes",
                               "Avocado", "Banana", "Blueberries", "Onion & garlic"]),
    ("4. Pantry & Spices", ["Olive oil", "Smoked paprika", "Garlic powder", "Cumin",
                             "Soy sauce", "Honey", "Lemon & lime"]),
    ("5. Nuts, Seeds & Extras", ["Pumpkin seeds", "Sesame seeds", "Almonds",
                                  "Peanut butter", "Tahini", "Hot sauce"]),
]

def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    w, h = A4
    c = canvas.Canvas(OUT, pagesize=A4)
    c.setTitle("High-Protein Grocery Shopping List — HealthyBiteHub")
    c.setAuthor("HealthyBiteHub")

    # Header band
    c.setFillColorRGB(0.12, 0.26, 0.14)  # deep green #1f4224
    c.rect(0, h - 30 * mm, w, 30 * mm, stroke=0, fill=1)
    c.setFillColorRGB(0.97, 0.95, 0.89)
    c.setFont("Helvetica-Bold", 20)
    c.drawString(15 * mm, h - 15 * mm, "High-Protein Grocery Shopping List")
    c.setFont("Helvetica", 10)
    c.drawString(15 * mm, h - 22 * mm, "HealthyBiteHub  •  FREE  •  Tick the boxes, shop once, eat protein all week")
    c.setFillColorRGB(0.78, 0.35, 0.12)  # terracotta
    c.setFont("Helvetica-Bold", 10)
    c.drawRightString(w - 15 * mm, h - 15 * mm, "healthybitehub.pages.dev")

    # Two-column layout: 3 sections left, 2 right
    left_x, right_x = 15 * mm, 110 * mm
    col_w = 85 * mm
    y = h - 42 * mm
    c.setFillColorRGB(0.14, 0.19, 0.13)
    for i, (title, items) in enumerate(SECTIONS):
        x = left_x if i < 3 else right_x
        yy = y if i < 3 else y
        if i == 3:
            yy = y  # restart at top of right column
        if i < 3:
            yy = y - i * 62 * mm
        else:
            yy = y - (i - 3) * 62 * mm
        # section title
        c.setFillColorRGB(0.18, 0.36, 0.20)
        c.setFont("Helvetica-Bold", 12)
        c.drawString(x, yy, title)
        c.setStrokeColorRGB(0.78, 0.35, 0.12)
        c.setLineWidth(1)
        c.line(x, yy - 2 * mm, x + col_w, yy - 2 * mm)
        # items with tick boxes
        c.setFillColorRGB(0.14, 0.19, 0.13)
        c.setFont("Helvetica", 10.5)
        iy = yy - 8 * mm
        for item in items:
            c.setStrokeColorRGB(0.18, 0.36, 0.20)
            c.setLineWidth(0.8)
            c.rect(x, iy - 1 * mm, 3.5 * mm, 3.5 * mm, stroke=1, fill=0)
            c.drawString(x + 6 * mm, iy, item)
            iy -= 6.2 * mm

    # Footer note
    c.setFillColorRGB(0.35, 0.35, 0.32)
    c.setFont("Helvetica-Oblique", 9)
    c.drawCentredString(w / 2, 14 * mm,
        "Tip: buy the protein first, then build the week around it. Full recipes at healthybitehub.pages.dev")
    c.setFont("Helvetica", 9)
    c.drawCentredString(w / 2, 9 * mm, "HealthyBiteHub — High protein recipes for gym guys")
    c.showPage()
    c.save()
    print("PDF built:", OUT, os.path.getsize(OUT), "bytes")

if __name__ == "__main__":
    main()
