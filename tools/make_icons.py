"""Draws the MixeLabs logo (traced as polygons) into the icon / splash source images.
Run in CI before `npx capacitor-assets generate --android`."""
import os
from PIL import Image, ImageDraw

POLYS = [[[92, 258], [93, 444], [259, 352], [196, 316], [120, 401], [119, 398], [170, 301]], [[435, 253], [356, 207], [264, 349], [417, 265]], [[397, 125], [160, 257], [246, 306], [253, 308]], [[92, 57], [92, 254], [267, 157], [253, 147]]]
BOX = (91, 55, 438, 447)  # logo bounds in the 500x500 source
BG = (9, 9, 10, 255)


def logo(width):
    """White logo on transparent, `width` px wide, drawn at 4x then scaled down for clean edges."""
    bw, bh = BOX[2] - BOX[0], BOX[3] - BOX[1]
    s = width * 4 / bw
    big = Image.new("L", (width * 4, int(bh * s) + 1), 0)
    d = ImageDraw.Draw(big)
    for p in POLYS:
        d.polygon([((x - BOX[0]) * s, (y - BOX[1]) * s) for x, y in p], fill=255)
    a = big.resize((width, max(1, round(bh * width / bw))), Image.LANCZOS)
    out = Image.new("RGBA", a.size, (255, 255, 255, 0))
    out.putalpha(a)
    return out


def place(size, frac, bg, nudge=0.02):
    c = Image.new("RGBA", (size, size), bg)
    l = logo(int(size * frac))
    c.alpha_composite(l, ((size - l.width) // 2 + int(size * nudge), (size - l.height) // 2))
    return c


os.makedirs("assets", exist_ok=True)
place(1024, 0.56, BG).save("assets/icon-only.png")
place(1024, 0.56, (0, 0, 0, 0)).save("assets/icon-foreground.png")
Image.new("RGBA", (1024, 1024), BG).save("assets/icon-background.png")
place(2732, 0.16, BG).save("assets/splash.png")
place(2732, 0.16, BG).save("assets/splash-dark.png")

# Small white notification icon (Android shows it in the status bar)
for d, px in {"mdpi": 24, "hdpi": 36, "xhdpi": 48, "xxhdpi": 72, "xxxhdpi": 96}.items():
    os.makedirs(f"android/app/src/main/res/drawable-{d}", exist_ok=True)
    place(px, 0.8, (0, 0, 0, 0), nudge=0).save(f"android/app/src/main/res/drawable-{d}/ic_stat_mx.png")
print("icons ready")
