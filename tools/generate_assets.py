"""Generate one full panel image per width (40..400, step 2).

Composing a panel from a repeated 2px mid glyph is fragile: a 1px advance
mismatch is multiplied hundreds of times and shows up as gaps/overlaps. A
single glyph per panel width has an exact advance and no tiling at all.

Vanilla bitmap fonts derive a glyph's advance from the rightmost column that
has any non-zero pixel: advance = floor(0.5 + rightmost * scale) + 1. A fully
transparent panel therefore advances only 1px no matter how wide its PNG is
(2.5.0 bug: the plugin subtracted W via negative space and the whole HUD
collapsed on itself). Each panel keeps a single alpha=1 pixel in its last
column so the client still counts the full width; it is invisible (1/255)
but makes the glyph advance exactly width + 1.
"""

from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "resourcepack" / "assets" / "hud" / "textures" / "font" / "hud" / "panel"

MIN_WIDTH = 40
MAX_WIDTH = 400
STEP = 2
HEIGHT = 16

# Invisible advance sentinel: white with alpha 1. It must be in the last
# column; the row does not matter to the client's right-to-left scan.
SENTINEL = (255, 255, 255, 1)


def panel(width: int) -> Image.Image:
    # 2.5.0: panels are fully transparent (the old 60% black fill read as an
    # ugly solid block); the sentinel pixel keeps the layout placeholder width.
    image = Image.new("RGBA", (width, HEIGHT), (0, 0, 0, 0))
    image.putpixel((width - 1, HEIGHT - 1), SENTINEL)
    return image


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.glob("panel_*.png"):
        old.unlink()
    for width in range(MIN_WIDTH, MAX_WIDTH + 1, STEP):
        panel(width).save(OUT / f"panel_{width:03d}.png")
    print(f"generated {(MAX_WIDTH - MIN_WIDTH) // STEP + 1} panels in {OUT}")


if __name__ == "__main__":
    main()
