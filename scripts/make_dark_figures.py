"""Generate dark-theme variants of the hand-drawn SVG figures."""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE_DIR = ROOT / "docs" / "figures"
TARGET_DIR = SOURCE_DIR / "dark"
PUBLIC_TARGET_DIR = ROOT / "docs" / "public" / "figures" / "dark"

# The light figures use the shared palette from AGENTS.md. Keep the same
# visual hierarchy while raising contrast against the deep green page canvas.
COLORS = {
    "#17273b": "#edf4ef",
    "#475569": "#b4c5c0",
    "#526074": "#91aaa5",
    "#1d5674": "#8ccbc2",
    "#1d4e6c": "#8ccbc2",
    "#dae2e9": "#2b464c",
    "#eaf3f8": "#25434a",
    "#f8fafc": "#1a3339",
    "#cbd5e1": "#3f5a60",
    "#94431e": "#f09870",
    "#e3eff6": "#2a4b52",
    "#334155": "#d3e1dc",
    "#6492ac": "#86c7ca",
    "#f0f4f8": "#203b41",
    "#ffffff": "#1a3339",
    "#fff": "#1a3339",
    "#fdf0e7": "#4a3935",
    "#c4703f": "#e78f68",
}


def darken(svg: str) -> str:
    svg = svg.replace('fill="white"', 'fill="#1a3339"')
    svg = svg.replace("fill='white'", "fill='#1a3339'")
    for light, dark in COLORS.items():
        svg = svg.replace(light, dark).replace(light.upper(), dark)
    return svg


def main() -> None:
    for target_dir in (TARGET_DIR, PUBLIC_TARGET_DIR):
        target_dir.mkdir(parents=True, exist_ok=True)

    for source in sorted(SOURCE_DIR.glob("*.svg")):
        dark_svg = darken(source.read_text(encoding="utf-8"))
        for target_dir in (TARGET_DIR, PUBLIC_TARGET_DIR):
            target = target_dir / source.name
            target.write_text(dark_svg, encoding="utf-8")
            print(target.relative_to(ROOT))


if __name__ == "__main__":
    main()
