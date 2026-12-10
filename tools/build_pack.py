"""Build the CE self-host folder and the distribution zip."""

import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
CE = DIST / "ce-resources" / "hud-icons"
VERSION = "2.5.0"
ZIP = DIST / f"hud-icons-CE-{VERSION}.zip"


def main():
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
