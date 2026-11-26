#!/usr/bin/env python3
"""Draws the launcher icon: a bold "15" on the brand red.

Writes legacy and adaptive icon PNGs under android/app/src/main/res/.
Run: python3 tool/make_icons.py   (needs inkscape and the DejaVu Sans font)
"""
import json, os, subprocess, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, "android", "app", "src", "main", "res")
RED = "#C8372D"

def svg(kind, _unused=None):
    """Bold "15" on the brand red. Language-neutral: the app teaches several languages."""
    if kind == "legacy":        # launcher icon, rounded
        size, fs, bg, radius = 1024, 600, RED, 230
    elif kind == "play":        # Play Store icon: full-bleed square (Play applies the mask)
        size, fs, bg, radius = 1024, 600, RED, 0
    else:                       # adaptive foreground: inside the 66% safe zone
        size, fs, bg, radius = 1024, 420, None, 0
    rect = f'<rect width="{size}" height="{size}" rx="{radius}" fill="{bg}"/>' if bg else ""
    text = (f'<text x="{size/2}" y="{size/2 + fs*0.36}" text-anchor="middle" fill="#FFFFFF" '
            f'font-family="DejaVu Sans, Liberation Sans, sans-serif" font-weight="bold" '
            f'font-size="{fs}" letter-spacing="-20">15</text>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}">{rect}{text}</svg>'


def render(svg_text, out, px):
    with tempfile.NamedTemporaryFile("w", suffix=".svg", delete=False) as t:
        t.write(svg_text)
        name = t.name
    os.makedirs(os.path.dirname(out), exist_ok=True)
    subprocess.run(["inkscape", name, "--export-type=png", f"--export-filename={out}",
                    f"--export-width={px}", f"--export-height={px}"], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    os.unlink(name)

def bubble_from_cutout(path):
    """The approved speech-bubble cutout, with its digits recoloured to the exact brand red.
    White stays white; the transparency is kept, so the edges stay smooth."""
    from PIL import Image
    im = Image.open(path).convert("RGBA")
    red = tuple(int(RED[i:i + 2], 16) for i in (1, 3, 5))
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            t = min(1.0, max(0.0, ((g + b) / 2 - 20) / 215))   # 0 = digit red, 1 = bubble white
            px[x, y] = tuple(int(red[i] * (1 - t) + 255 * t) for i in range(3)) + (a,)
    box = im.getbbox()
    return im.crop(box)


def compose(bubble, size, scale, bg=None, radius=0):
    """A square image: optional red background (rounded by radius) and the bubble centred."""
    from PIL import Image, ImageDraw
    out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    if bg:
        mask = Image.new("L", (size, size), 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, size - 1, size - 1], radius=radius, fill=255)
        out.paste(Image.new("RGBA", (size, size), bg), (0, 0), mask)
    w = int(size * scale)
    h = int(bubble.height * w / bubble.width)
    if h > size * scale:
        h = int(size * scale)
        w = int(bubble.width * h / bubble.height)
    b = bubble.resize((w, h), Image.LANCZOS)
    out.paste(b, ((size - w) // 2, (size - h) // 2 - int(size * 0.01)), b)
    return out


def monochrome(fg):
    """Themed-icon layer: the bubble as a shape with the digits cut out."""
    from PIL import Image
    px = fg.load()
    out = fg.copy()
    po = out.load()
    for y in range(fg.height):
        for x in range(fg.width):
            r, g, b, a = px[x, y]
            t = ((g + b) / 2 - 20) / 215
            po[x, y] = (0, 0, 0, int(a * min(1.0, max(0.0, t))))
    return out


def from_cutout(path):
    from PIL import Image
    bubble = bubble_from_cutout(path)
    red = tuple(int(RED[i:i + 2], 16) for i in (1, 3, 5)) + (255,)
    dens = {"mdpi": 1, "hdpi": 1.5, "xhdpi": 2, "xxhdpi": 3, "xxxhdpi": 4}
    legacy = compose(bubble, 1024, 0.64, red, 230)
    fg = compose(bubble, 1024, 0.52)           # inside the 66% adaptive safe zone
    mono = monochrome(fg)
    play = compose(bubble, 1024, 0.66, red, 0)
    for d, k in dens.items():
        os.makedirs(f"{RES}/mipmap-{d}", exist_ok=True)
        legacy.resize((int(48 * k),) * 2, Image.LANCZOS).save(f"{RES}/mipmap-{d}/ic_launcher.png")
        fg.resize((int(108 * k),) * 2, Image.LANCZOS).save(f"{RES}/mipmap-{d}/ic_launcher_foreground.png")
        mono.resize((int(108 * k),) * 2, Image.LANCZOS).save(f"{RES}/mipmap-{d}/ic_launcher_monochrome.png")
    play.resize((512, 512), Image.LANCZOS).convert("RGB").save(os.path.join(ROOT, "store", "play_icon_512.png"))
    return legacy, fg, play


def write_xml():
    os.makedirs(f"{RES}/mipmap-anydpi-v26", exist_ok=True)
    with open(f"{RES}/mipmap-anydpi-v26/ic_launcher.xml", "w") as f:
        f.write('''<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@color/ic_launcher_background"/>
    <foreground android:drawable="@mipmap/ic_launcher_foreground"/>
    <monochrome android:drawable="@mipmap/ic_launcher_monochrome"/>
</adaptive-icon>
''')
    with open(f"{RES}/values/ic_launcher_background.xml", "w") as f:
        f.write(f'''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <color name="ic_launcher_background">{RED}</color>
</resources>
''')


def main():
    import sys
    if "--from" in sys.argv:
        # python3 tool/make_icons.py --from <approved bubble cutout.png>
        from_cutout(sys.argv[sys.argv.index("--from") + 1])
        write_xml()
        print("icons written from the cutout")
        return
    strokes = None
    dens = {"mdpi": 1, "hdpi": 1.5, "xhdpi": 2, "xxhdpi": 3, "xxxhdpi": 4}
    for d, k in dens.items():
        render(svg("legacy", strokes), f"{RES}/mipmap-{d}/ic_launcher.png", int(48 * k))
        render(svg("foreground", strokes), f"{RES}/mipmap-{d}/ic_launcher_foreground.png", int(108 * k))
    os.makedirs(f"{RES}/mipmap-anydpi-v26", exist_ok=True)
    with open(f"{RES}/mipmap-anydpi-v26/ic_launcher.xml", "w") as f:
        f.write('''<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@color/ic_launcher_background"/>
    <foreground android:drawable="@mipmap/ic_launcher_foreground"/>
    <monochrome android:drawable="@mipmap/ic_launcher_foreground"/>
</adaptive-icon>
''')
    os.makedirs(f"{RES}/values", exist_ok=True)
    with open(f"{RES}/values/ic_launcher_background.xml", "w") as f:
        f.write(f'''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <color name="ic_launcher_background">{RED}</color>
</resources>
''')
    # 512 px Play Store icon
    render(svg("play", strokes), os.path.join(ROOT, "store", "play_icon_512.png"), 512)
    print("icons written")

main()
