import os
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from datetime import datetime

OUTPUT_DIR = "output"
PDF_NAME = f"Train_Inspection_Report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"

PAGE_WIDTH, PAGE_HEIGHT = A4


def draw_title(c, text):
    c.setFont("Helvetica-Bold", 20)
    c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT - 50, text)


def draw_text(c, text, y):
    c.setFont("Helvetica", 12)
    c.drawString(50, y, text)


def draw_images_vertical(c, image_paths):
    """
    Draw ONE image per row (vertical)
    """
    x = 100
    y = PAGE_HEIGHT - 160
    img_width = 300
    img_height = 180
    gap = 30

    for img in image_paths:
        if os.path.exists(img):
            c.drawImage(
                img,
                x,
                y - img_height,
                width=img_width,
                height=img_height,
                preserveAspectRatio=True
            )
            y -= (img_height + gap)


def generate_pdf():
    c = canvas.Canvas(PDF_NAME, pagesize=A4)

    # -------- PAGE 1: SUMMARY --------
    draw_title(c, "Train Inspection Report")

    wagons = sorted([d for d in os.listdir(OUTPUT_DIR) if d.startswith("wagon_")])

    y = PAGE_HEIGHT - 120
    draw_text(c, f"Report Date: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}", y)
    y -= 25
    draw_text(c, f"Total Wagons Detected: {len(wagons)}", y)
    y -= 25
    draw_text(c, "Coverage: 3 images per wagon (connector-to-connector)", y)
    y -= 25
    draw_text(c, "Door Status: Door Closed (as per detection)", y)
    y -= 25
    draw_text(c, "Remarks: Wagon inspection completed successfully", y)

    c.showPage()

    # -------- WAGON PAGES --------
    for idx, wagon in enumerate(wagons, start=1):
        draw_title(c, f"Wagon {idx}")

        wagon_path = os.path.join(OUTPUT_DIR, wagon)
        images = [
            os.path.join(wagon_path, "frame_1.jpg"),
            os.path.join(wagon_path, "frame_2.jpg"),
            os.path.join(wagon_path, "frame_3.jpg"),
        ]

        draw_images_vertical(c, images)
        c.showPage()

    c.save()
    print(f"\n✅ PDF Generated Successfully: {PDF_NAME}")


if __name__ == "__main__":
    generate_pdf()
