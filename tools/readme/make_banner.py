"""Builds the README's art from the app's own icon and font.

docs/assets/banner.svg   animated CRT banner (boot lines type out once, then the title and a blinking cursor)
docs/assets/logo.svg     the launcher icon, flat, for anywhere else
worker/badge-assets.js   the font, its advance width and the icon, for the site's badge renderer

Run with fonttools installed:  python3 tools/readme/make_banner.py
"""
import base64
import pathlib
import re
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
ICON = ROOT / "app/src/main/res/drawable/ic_launcher_foreground.xml"
FONT = ROOT / "app/src/main/res/font/vt323_regular.ttf"
OUT = ROOT / "docs/assets"

BG = "#020e05"
FG = "#1aff80"
DIM = "#12b85c"
TEXT = "#b9f5cf"

BOOT = [
    ("[  OK  ] Started readout on tty1", 0.25),
    ("[  OK  ] Reached target always-on display", 0.55),
    ("[  OK  ] Reached target boot lock screen", 0.85),
    ("[  OK  ] Started droidtty.service", 1.15),
]
TITLE = "DroidTTY"
TAG = "boot your phone like it's 1985"
PROMPT = "user@phone:~$ "


def icon_paths(fg: str, dim: str) -> str:
    """The launcher icon's vector paths, recoloured; the tube's own glow and scanlines dropped."""
    xml = ICON.read_text()
    out = []
    for attrs in re.findall(r"<path(.*?)/>", xml, re.S):
        d = re.search(r'pathData="([^"]+)"', attrs).group(1)
        fill = re.search(r'fillColor="@color/([^"]+)"', attrs)
        stroke = re.search(r'strokeWidth="([^"]+)"', attrs)
        if fill and fill.group(1) == "icon_fg":
            out.append(f'<path fill="{fg}" d="{d}"/>')
        elif fill and fill.group(1) == "icon_dim":
            out.append(f'<path fill="{dim}" d="{d}"/>')
        elif stroke:
            out.append(f'<path fill="none" stroke="{fg}" stroke-width="{stroke.group(1)}" d="{d}"/>')
    return "".join(out)


def subset_font(text: str) -> str:
    """VT323 cut down to the characters drawn, as a base64 woff2."""
    with tempfile.TemporaryDirectory() as tmp:
        out = pathlib.Path(tmp) / "f.woff2"
        subprocess.run(
            [str(pathlib.Path(sys.executable).parent / "pyftsubset"), str(FONT), f"--text={text}",
             "--flavor=woff2", f"--output-file={out}", "--layout-features=*"],
            check=True,
        )
        return base64.b64encode(out.read_bytes()).decode()


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def banner() -> str:
    w, h = 1280, 420
    chars = "".join(t for t, _ in BOOT) + TITLE + TAG + PROMPT + "_"
    font = subset_font("".join(sorted(set(chars))))
    title_at = BOOT[-1][1] + 0.45
    boot = []
    for i, (line, t) in enumerate(BOOT):
        ok, rest = line[:8], line[8:]
        boot.append(
            f'<text class="boot" style="animation-delay:{t:.2f}s" x="470" y="{92 + i * 30}">'
            f'<tspan fill="{FG}">{esc(ok)}</tspan><tspan fill="{DIM}">{esc(rest)}</tspan></text>'
        )
    # The CRT icon, scaled into the left of the banner (viewport crop matches the tube).
    logo = f'<g transform="translate(84 92) scale(4.6) translate(-24 -29)" filter="url(#glow)">{icon_paths(FG, DIM)}</g>'
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">
<title id="t">DroidTTY</title>
<desc id="d">A green CRT terminal: the DroidTTY logo, a short boot sequence and the title, {esc(TAG)}.</desc>
<defs>
<style>
@font-face {{ font-family: "VT"; src: url(data:font/woff2;base64,{font}) format("woff2"); }}
text {{ font-family: "VT", ui-monospace, monospace; }}
.boot {{ font-size: 26px; opacity: 0; animation: in .2s steps(1) forwards; }}
.title {{ font-size: 138px; fill: {FG}; opacity: 0; animation: in .3s steps(1) {title_at:.2f}s forwards; }}
.tag {{ font-size: 38px; fill: {TEXT}; opacity: 0; animation: in .3s steps(1) {title_at + .25:.2f}s forwards; }}
.prompt {{ font-size: 30px; fill: {DIM}; }}
.cursor {{ fill: {FG}; animation: blink 1.06s steps(1) infinite; }}
@keyframes in {{ to {{ opacity: 1; }} }}
@keyframes blink {{ 50% {{ opacity: 0; }} }}
@media (prefers-reduced-motion: reduce) {{
  .boot, .title, .tag {{ animation: none; opacity: 1; }}
  .cursor {{ animation: none; }}
}}
</style>
<filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
  <feGaussianBlur stdDeviation="4" result="b"/>
  <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
</filter>
<pattern id="scan" width="4" height="3" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" opacity=".35"/></pattern>
<radialGradient id="vig" cx="50%" cy="50%" r="75%"><stop offset="60%" stop-color="#000" stop-opacity="0"/><stop offset="100%" stop-color="#000" stop-opacity=".7"/></radialGradient>
</defs>
<rect width="{w}" height="{h}" fill="{BG}"/>
{logo}
<text class="prompt" x="470" y="58">{esc(PROMPT)}droidtty --boot</text>
{"".join(boot)}
<text class="title" x="462" y="{h - 92}" filter="url(#glow)">{TITLE}</text>
<text class="tag" x="470" y="{h - 44}">{esc(TAG)}<tspan class="cursor"> _</tspan></text>
<rect width="{w}" height="{h}" fill="url(#scan)"/>
<rect width="{w}" height="{h}" fill="url(#vig)"/>
<rect x="1" y="1" width="{w - 2}" height="{h - 2}" fill="none" stroke="{DIM}" stroke-opacity=".5" stroke-width="2"/>
</svg>
"""


def logo_svg(fg: str, dim: str, bg: str | None) -> str:
    back = f'<rect x="23" y="29" width="62" height="50" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="23 29 62 50" width="124" height="100">'
            f"{back}{icon_paths(fg, dim)}</svg>")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "banner.svg").write_text(banner())
    (OUT / "logo.svg").write_text(logo_svg(FG, DIM, BG))
    for f in ("banner.svg", "logo.svg"):
        print(f, (OUT / f).stat().st_size, "bytes")
    write_badge_assets()


def write_badge_assets():
    """Printable ASCII of VT323 plus the icon, for worker/index.js to draw badges with."""
    from fontTools.ttLib import TTFont
    font = TTFont(FONT)
    adv = font["hmtx"]["M"][0] / font["head"].unitsPerEm
    ascii_text = "".join(chr(c) for c in range(32, 127))
    js = (
        "// Generated by tools/readme/make_banner.py. Do not edit.\n"
        f'export const FONT_WOFF2 = "{subset_font(ascii_text)}";\n'
        f"export const ADVANCE_EM = {adv:.4f};\n"
        f"export const ICON_PATHS = {icon_paths(FG, DIM)!r};\n"
    )
    out = ROOT / "worker" / "badge-assets.js"
    out.write_text(js)
    print(out.name, out.stat().st_size, "bytes, advance", round(adv, 4))


main()
