"""Generate one full panel image per width (40..400, step 2).

Composing a panel from a repeated 2px mid glyph is fragile: a 1px advance
mismatch is multiplied hundreds of times and shows up as gaps/overlaps. A
single glyph per panel width has an exact advance and no tiling at all.
"""

from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "resourcepack" / "assets" / "hud" / "textures" / "font" / "hud" / "panel"

MIN_WIDTH = 40
MAX_WIDTH = 400
STEP = 2
HEIGHT = 16


def panel(width: int) -> Image.Image:
    # 2.5.0: panels are fully transparent now. The old 60% black fill read as an
    # ugly solid block with a hard edge on some screens; the layout (glyph
    # widths, spacing) is unchanged so the plugin needs no update.
    return Image.new("RGBA", (width, HEIGHT), (0, 0, 0, 0))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.glob("panel_*.png"):
        old.unlink()
    for width in range(MIN_WIDTH, MAX_WIDTH + 1, STEP):
        panel(width).save(OUT / f"panel_{width:03d}.png")
    print(f"generated {(MAX_WIDTH - MIN_WIDTH) // STEP + 1} panels in {OUT}")


if __name__ == "__main__":
    main()
