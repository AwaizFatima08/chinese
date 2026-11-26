"""Compose store/feature_graphic.png (1024x500) from the approved panorama
and the launcher bubble. Run: python3 tool/make_store_graphic.py
Needs Pillow and the DejaVu Sans fonts."""
from PIL import Image, ImageDraw, ImageFont

RED = (200, 55, 45)
CREAM = (255, 251, 235)
PANO = "assets/images/20261126-1511-chinese-image-01_raw.png"
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def main():
    w, h = 1024, 500
    img = Image.new("RGB", (w, h), CREAM)
    d = ImageDraw.Draw(img)
    split = 500
    d.rectangle([0, 0, split, h], fill=RED)
    # Soft diagonal edge between the red panel and the cream side.
    d.polygon([(split, 0), (split + 60, 0), (split, h)], fill=RED)

    pano = Image.open(PANO).convert("RGB").crop((10, 150, 1024, 915))
    pano = pano.resize((int(pano.width * 0.50), int(pano.height * 0.50)), Image.LANCZOS)
    img.paste(pano, (w - pano.width - 8, h - pano.height - 14))
    # Re-draw the red panel's diagonal over any panorama overlap.
    d.rectangle([0, 0, split, h], fill=RED)
    d.polygon([(split, 0), (split + 60, 0), (split, h)], fill=RED)

    title = ImageFont.truetype(FONT_B, 92)
    sub = ImageFont.truetype(FONT_B, 31)
    small = ImageFont.truetype(FONT, 25)
    d.text((44, 80), "Lingo15", font=title, fill="white")
    d.text((46, 200), "Learn a language in", font=sub, fill="white")
    d.text((46, 238), "15 minutes a day", font=sub, fill="white")
    d.text((46, 322), "Chinese  ·  German", font=small, fill=(255, 226, 214))
    d.text((46, 356), "Korean  ·  French", font=small, fill=(255, 226, 214))
    d.text((46, 400), "plus Speak English", font=small, fill=(255, 226, 214))
    img.save("store/feature_graphic.png")
    print("store/feature_graphic.png", img.size)


if __name__ == "__main__":
    main()
