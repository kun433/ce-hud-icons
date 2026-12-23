"""Recover the three 16x16 icons from the reference screenshot.

The screenshot is 1:1 GUI pixels, so the icon body can be lifted directly.
Pixels are kept only when they are clearly brighter than the HUD panel.
No outline is rebuilt: the icon keeps exactly the pixels visible in the
reference (user request 2026-12-14: drop the black border around icons).
"""

from pathlib import Path

import numpy as np
from PIL import Image
from scipy.ndimage import binary_fill_holes

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "resourcepack" / "assets" / "hud" / "textures" / "font" / "hud"
REFERENCE = ROOT / "reference" / "hud.png"

# top-left corner of each 16x16 cell in the reference image
CROPS = {
    "clock": (14, 12),
    "location": (130, 12),
    "weather": (348, 12),
}


def extract(image: Image.Image, x0: int, y0: int, threshold: int = 55) -> Image.Image:
    crop = np.array(image.crop((x0, y0, x0 + 16, y0 + 16)).convert("RGB")).astype(int)
    mask = crop.max(axis=2) > threshold
    holes = binary_fill_holes(mask) & ~mask

    out = np.zeros((16, 16, 4), dtype=np.uint8)
    out[mask, :3] = crop[mask]
    out[mask, 3] = 255
    # dark glass / clock-hands interior: keep it opaque so it does not depend
    # on whatever background the HUD is drawn over
    out[holes] = (38, 38, 38, 255)
    # Advance sentinel: vanilla bitmap fonts take the advance from the
    # rightmost non-zero pixel column (+1). The transparent margins around the
    # icon art would otherwise shorten it to 13-14px instead of 16px+1. This
    # white alpha=1 pixel in the last column is invisible (1/255) and fixes the
    # advance at 17px, matching the plugin's icon-width assumption.
    assert out[15, 15, 3] == 0, "sentinel cell overlaps icon art"
    out[15, 15] = (255, 255, 255, 1)
    return Image.fromarray(out, "RGBA")


def main():
    image = Image.open(REFERENCE)
    OUT.mkdir(parents=True, exist_ok=True)
    for name, (x, y) in CROPS.items():
        icon = extract(image, x, y)
        icon.save(OUT / f"{name}.png")
        print("saved", OUT / f"{name}.png")


if __name__ == "__main__":
    main()
