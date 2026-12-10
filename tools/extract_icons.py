"""Recover the three 16x16 icons from the reference screenshot.

The screenshot is 1:1 GUI pixels, so the icon body can be lifted directly.
Pixels are kept only when they are clearly brighter than the HUD panel; a
1px black outline is rebuilt around the resulting silhouette.
"""

from pathlib import Path

import numpy as np
from PIL import Image
from PIL import ImageFilter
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
    mask_img = Image.fromarray((mask * 255).astype("uint8"))
    outline = np.array(mask_img.filter(ImageFilter.MaxFilter(3))) > 0

    out = np.zeros((16, 16, 4), dtype=np.uint8)
    out[outline] = (18, 13, 6, 255)
    out[mask, :3] = crop[mask]
    out[mask, 3] = 255
    # dark glass / clock-hands interior: keep it opaque so it does not depend
    # on whatever background the HUD is drawn over
    out[holes] = (38, 38, 38, 255)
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
