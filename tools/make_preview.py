"""Build a visual preview of the HUD pack (text is illustrative)."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
TEX = ROOT / "resourcepack" / "assets" / "hud" / "textures" / "font" / "hud"
OUT = ROOT / "preview"

FONT_PATH = "C:/Windows/Fonts/simsun.ttc"
FONT_SIZE = 13


def load(name):
    return Image.open(TEX / f"{name}.png").convert("RGBA")


def text_mask(text):
    font = ImageFont.truetype(FONT_PATH, FONT_SIZE)
    bbox = font.getbbox(text)
    w = max(1, bbox[2] - bbox[0])
    h = max(1, bbox[3] - bbox[1])
    tmp = Image.new("L", (w + 2, h + 2), 0)
    d = ImageDraw.Draw(tmp)
    d.text((1 - bbox[0], 1 - bbox[1]), text, font=font, fill=255)
    # threshold the anti-aliasing away to mimic the bitmap font
    tmp = tmp.point(lambda v: 255 if v > 110 else 0)
    return tmp, tmp.size


def panel(width):
    width = max(40, min(400, width))
    if width % 2:
        width += 1
    return Image.open(TEX / "panel" / f"panel_{width:03d}.png").convert("RGBA")


def draw_label(canvas, x, y, icon, text):
    icon_im = load(icon)
    mask, (tw, th) = text_mask(text)
    width = 8 + icon_im.width + 4 + tw + 10
    if width % 2:
        width += 1
    canvas.alpha_composite(panel(width), (x, y))
    canvas.alpha_composite(icon_im, (x + 6, y + 1))
    tx, ty = x + 6 + icon_im.width + 4, y + (16 - th) // 2
    # shadow then white text
    shadow = Image.new("RGBA", (tw + 2, th + 2), (0, 0, 0, 0))
    shadow.paste((0, 0, 0, 255), (1, 1, 1 + tw, 1 + th), mask)
    canvas.alpha_composite(shadow, (tx, ty))
    white = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    white.paste((251, 251, 251, 255), (0, 0, tw, th), mask)
    canvas.alpha_composite(white, (tx, ty))
    return width


def main():
    labels = [
        ("clock", "时间: 6:00 AM"),
        ("location", "所在位置: 未知世界 (-14,51,10)"),
        ("weather", "天气: 雨天"),
    ]
    gap = 8
    pad = 8
    widths = []
    for icon, text in labels:
        mask, (tw, th) = text_mask(text)
        widths.append(max(60, 8 + 16 + 4 + tw + 10))
    total_w = sum(widths) + gap * (len(labels) - 1) + pad * 2
    total_h = 16 + pad * 2 + 22
    canvas = Image.new("RGBA", (total_w, total_h), (62, 44, 22, 255))
    d = ImageDraw.Draw(canvas)
    for y in range(0, total_h, 12):
        d.line([0, y, total_w, y], fill=(74, 53, 27, 255))

    x = pad
    for (icon, text), w in zip(labels, widths):
        draw_label(canvas, x, pad + 22, icon, text)
        x += w + gap

    canvas.resize((total_w * 4, total_h * 4), Image.NEAREST).save(OUT / "hud_preview_4x.png")
    canvas.save(OUT / "hud_preview_1x.png")
    print("saved", OUT / "hud_preview_4x.png")


if __name__ == "__main__":
    main()
