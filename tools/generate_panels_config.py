"""Write configuration/panels.yml for the pre-rendered full panels."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "configuration" / "panels.yml"
MIN_WIDTH = 40
MAX_WIDTH = 400
STEP = 2
BASE = 0xE200
BACKSLASH = chr(92)


def main():
    lines = [
        "# 整块预渲染面板字形：宽度 40..400，每 2px 一张。",
        "# 插件按面板宽度选 char；不要手工改 char，否则插件对不上。",
        "",
        "images:",
    ]
    for index, width in enumerate(range(MIN_WIDTH, MAX_WIDTH + 1, STEP)):
        code = BASE + index
        lines += [
            f"  hud:panel_{width:03d}:",
            "    height: 16",
            "    ascent: 11",
            "    font: hud:hud",
            f"    file: hud:font/hud/panel/panel_{width:03d}.png",
            f"    char: '{BACKSLASH}u{code:04x}'",
            "",
        ]
    OUT.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    count = (MAX_WIDTH - MIN_WIDTH) // STEP + 1
    print(f"wrote {OUT} ({count} entries)")

    # keep only icon entries in hud_icons.yml
    icons = ROOT / "configuration" / "hud_icons.yml"
    text = icons.read_text(encoding="utf-8")
    cut = text.find("  # ---- 圆角半透明面板")
    if cut != -1:
        text = text[:cut].rstrip() + "\n"
    icons.write_text(text, encoding="utf-8")
    print("trimmed hud_icons.yml to icons only")


if __name__ == "__main__":
    main()
