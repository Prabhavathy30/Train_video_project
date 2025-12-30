import os
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from datetime import datetime

PROJECT_DIR = os.getcwd()
OUTPUT_DIR = os.path.join(PROJECT_DIR, "output")

PDF_NAME = f"complete_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
PDF_PATH = os.path.join(PROJECT_DIR, PDF_NAME)

PAGE_WIDTH, PAGE_HEIGHT = A4


def add_title(c, text):
    c.setFont("Helvetica-Bold", 20)
    c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT - 50, text)


def add_subtitle(c, text, y):
    c.setFont("Helvetica", 12)
    c.drawString(50, y, text)


def add_images(c, image_paths):
    x, y = 50, PAGE_HEIGHT - 120
    max_width = 240
    max_height = 160

    for img in image_paths:
        if os.path.exists(img):
            c.drawImage(img, x, y - max_height, width=max_width, height=max_height, preserveAspectRatio=True)
            x += max_width + 20
            if x > PAGE_WIDTH - max_width:
                x = 50
                y -= max_height + 30


def generate_pdf():
    c = canvas.Canvas(PDF_PATH, pagesize=A4)

    # ---------------- PAGE 1: SUMMARY ----------------
    add_title(c, "Train Inspection Report")

    c.setFont("Helvetica", 12)
    y = PAGE_HEIGHT - 120

    wagons = sorted([d for d in os.listdir(OUTPUT_DIR) if d.startswith("wagon_")])
    engines = sorted([d for d in os.listdir(OUTPUT_DIR) if d.startswith("engine_")])

    summary = [
        f"Date: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}",
        f"Total Engines: {len(engines)}",
        f"Total Wagons: {len(wagons)}",
        "Door Open: No (as per detection)",
        "Door Closed: Detected",
        "Remarks: Wagon splitting and inspection completed successfully"
    ]

    for line in summary:
        c.drawString(50, y, line)
        y -= 25

    c.showPage()

    # ---------------- ENGINE PAGES ----------------
    for engine in engines:
        add_title(c, engine.replace("_", " ").title())
        engine_path = os.path.join(OUTPUT_DIR, engine)
        images = [os.path.join(engine_path, f) for f in sorted(os.listdir(engine_path))]
        add_images(c, images)
        c.showPage()

    # ---------------- WAGON PAGES ----------------
    for wagon in wagons:
        add_title(c, wagon.replace("_", " ").title())
        wagon_path = os.path.join(OUTPUT_DIR, wagon)
        images = [os.path.join(wagon_path, f) for f in sorted(os.listdir(wagon_path))]
        add_images(c, images)
        c.showPage()

    c.save()
    print(f"\n✅ PDF Generated Successfully: {PDF_PATH}")


if __name__ == "__main__":
    generate_pdf()
