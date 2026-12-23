"""Build the CE self-host folder and the distribution zip."""

import shutil
import zipfile
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
CE = DIST / "ce-resources" / "hud-icons"
VERSION = "2.5.1"
ZIP = DIST / f"hud-icons-CE-{VERSION}.zip"

TEX = ROOT / "resourcepack" / "assets" / "hud" / "textures" / "font" / "hud"
ICONS = ("clock", "location", "weather")
PANEL_MIN, PANEL_MAX, PANEL_STEP = 40, 400, 2


def vanilla_advance(path: Path) -> int:
    """Replicates vanilla BitmapProvider: rightmost non-zero column + 1."""
    image = Image.open(path).convert("RGBA")
    pixels = image.load()
    width, height = image.size
    for x in range(width - 1, -1, -1):
        for y in range(height):
            if pixels[x, y][3] != 0:
                return x + 1 + 1
    return 1


def check_advances() -> None:
    """Every glyph must advance exactly as the InfoHud layout expects.

    Vanilla derives a bitmap glyph's advance from the rightmost column that has
    a non-zero pixel. The alpha=1 sentinel pixels keep transparent panels at
    width+1 and icons at 17px; without them the HUD collapses (2.5.0).
    """
    for name in ICONS:
        advance = vanilla_advance(TEX / f"{name}.png")
        if advance != 17:
            raise SystemExit(f"{name}.png advances {advance}px, expected 17px")
    for width in range(PANEL_MIN, PANEL_MAX + 1, PANEL_STEP):
        path = TEX / "panel" / f"panel_{width:03d}.png"
        advance = vanilla_advance(path)
        if advance != width + 1:
            raise SystemExit(f"{path.name} advances {advance}px, expected {width + 1}px")
    print("advance check: icons 17px, panels width+1 (all OK)")


def main():
    check_advances()

    if CE.exists():
        shutil.rmtree(CE)
    CE.mkdir(parents=True)

    shutil.copy2(ROOT / "pack.yml", CE / "pack.yml")
    shutil.copy2(ROOT / "README.md", CE / "README.md")
    shutil.copy2(ROOT / "CREDITS.md", CE / "CREDITS.md")
    shutil.copytree(ROOT / "configuration", CE / "configuration")
    shutil.copytree(ROOT / "resourcepack", CE / "resourcepack")

    if ZIP.exists():
        ZIP.unlink()
    files = sorted(p for p in CE.rglob("*") if p.is_file())
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in files:
            arc = "hud-icons/" + path.relative_to(CE).as_posix()
            zf.write(path, arc)

    print(f"CE folder : {CE}")
    print(f"ZIP        : {ZIP}")
    print(f"files      : {len(files)}")
    with zipfile.ZipFile(ZIP) as zf:
        for info in zf.infolist():
            print(f"  {info.filename}  {info.file_size}B")


if __name__ == "__main__":
    main()
