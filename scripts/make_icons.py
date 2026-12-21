#!/usr/bin/env python3
"""Create the app icons and the social share image from docs/assets/sanzu.png.

Run once by hand (needs Pillow). The generated PNG files are committed.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "docs" / "assets"
FONT = ROOT / "docs" / "fonts" / "comic_sans_regular.ttf"
BLACK = (17, 17, 17)


def on_background(icon, size, inner):
    canvas = Image.new("RGBA", (size, size), BLACK + (255,))
    small = icon.resize((inner, inner), Image.LANCZOS)
    offset = (size - inner) // 2
    canvas.alpha_composite(small, (offset, offset))
    return canvas


def make_icons(source):
    source.resize((192, 192), Image.LANCZOS).save(ASSETS / "icon-192.png", optimize=True)
    source.resize((512, 512), Image.LANCZOS).save(ASSETS / "icon-512.png", optimize=True)
    source.resize((32, 32), Image.LANCZOS).save(ASSETS / "favicon-32.png", optimize=True)
    on_background(source, 512, 400).save(ASSETS / "icon-maskable-512.png", optimize=True)
    on_background(source, 180, 180).convert("RGB").save(ASSETS / "apple-touch-icon.png", optimize=True)


def make_share_image(source):
    width, height = 1200, 630
    image = Image.new("RGB", (width, height), (243, 243, 243))
    draw = ImageDraw.Draw(image)

    box = (70, 70, width - 90, height - 90)
    draw.rounded_rectangle((box[0] + 14, box[1] + 14, box[2] + 14, box[3] + 14), radius=26, fill=BLACK)
    draw.rounded_rectangle(box, radius=26, fill=(255, 255, 255), outline=BLACK, width=6)

    title = ImageFont.truetype(str(FONT), 92)
    subtitle = ImageFont.truetype(str(FONT), 50)
    body = ImageFont.truetype(str(FONT), 32)
    small = ImageFont.truetype(str(FONT), 28)

    icon = source.resize((190, 190), Image.LANCZOS)
    image.paste(icon, (box[0] + 60, box[1] + 60), icon)

    left = box[0] + 290
    draw.text((left, box[1] + 50), "Python Tutorial", font=title, fill=BLACK)
    draw.text((left, box[1] + 165), "Zero to Hero", font=subtitle, fill=(90, 90, 90))
    underline = left + draw.textlength("Zero to Hero", font=subtitle)
    draw.line((left, box[1] + 238, underline, box[1] + 238), fill=BLACK, width=5)

    lines = [
        "Basics to machine learning, one folder per topic",
        "Online IDE  |  Flowcharts  |  Interview and viva questions",
    ]
    for i, text in enumerate(lines):
        draw.text((box[0] + 60, box[1] + 290 + i * 50), text, font=body, fill=(60, 60, 60))

    draw.text((box[0] + 60, box[3] - 62), "heysanzu.github.io/pythonTutorial", font=small, fill=(110, 110, 110))
    handle = "@heysanzu"
    handle_width = draw.textlength(handle, font=subtitle)
    draw.text((box[2] - handle_width - 50, box[3] - 84), handle, font=subtitle, fill=BLACK)

    image.save(ASSETS / "og-image.png", optimize=True)


if __name__ == "__main__":
    logo = Image.open(ASSETS / "sanzu.png").convert("RGBA")
    make_icons(logo)
    make_share_image(logo)
    print("icons and share image written to", ASSETS)
