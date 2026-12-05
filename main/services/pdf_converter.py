import pymupdf
import os
from django.utils.html import escape
from django.conf import settings


def pdf_to_html(pdf_path):
    doc = pymupdf.open(pdf_path)

    output_dir = os.path.join(os.path.dirname(pdf_path), "images")
    os.makedirs(output_dir, exist_ok=True)

    html = """
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <style>
            body {
                background: #eee;
                font-family: "Times New Roman", serif;
            }

            .page {
                position: relative;
                background: white;
                margin: 20px auto;
                overflow: hidden;
                box-shadow: 0 0 5px #999;
            }

            .text, .image {
                position: absolute;
                transform-origin: left top;
            }

            .text {
                white-space: pre;
            }

            .image img {
                width: 100%;
                height: 100%;
                display: block;
            }
        </style>
    </head>
    <body>
    """

    for page_number, page in enumerate(doc):
        width = page.rect.width
        height = page.rect.height

        html += f'<div class="page" style="width:{width}pt;height:{height}pt;">'

        data = page.get_text("dict")

        for block in data["blocks"]:
            if block["type"] == 0:
                for line in block["lines"]:
                    for span in line["spans"]:
                        x, y, _, _ = span["bbox"]

                        font = span["font"].lower()
                        size = span["size"]

                        weight = "bold" if "bold" in font else "normal"
                        style = "italic" if "italic" in font else "normal"

                        html += f"""
                        <div class="text" style="
                            left:{x}pt;
                            top:{y}pt;
                            font-size:{size}pt;
                            font-weight:{weight};
                            font-style:{style};
                        ">{escape(span["text"])}</div>
                        """

            elif block["type"] == 1:
                image_name = f"page_{page_number + 1}_image_{block['number']}.png"
                image_path = os.path.join(output_dir, image_name)

                with open(image_path, "wb") as image_file:
                    image_file.write(block["image"])

                x0, y0, x1, y1 = block["bbox"]

                relative_path = f"{settings.MEDIA_URL}pdfs/images/{image_name}"

                html += f"""
                <div class="image" style="
                    left:{x0}pt;
                    top:{y0}pt;
                    width:{x1 - x0}pt;
                    height:{y1 - y0}pt;
                ">
                    <img src="{relative_path}">
                </div>
                """

        html += "</div>"

    html += "</body></html>"

    doc.close()

    return html