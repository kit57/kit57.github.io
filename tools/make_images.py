"""Generate the pixel-art avatar (SVG + PNG) and the social preview card.

No dependencies: run `python tools/make_images.py` from the repo root.
Edit AVATAR / PALETTE below to restyle the character, then re-run.
"""
import struct
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "images"

# One character per pixel. "." = transparent.
AVATAR = [
    "....PPPPPPPP....",
    "...P.KKKKKK.P...",
    "..PKHHHHHHHHKP..",
    "..PHHHHHHHHHHP..",
    ".PPRRRRRRRRRRPP.",
    "PPPHSSSSSSSSHPPP",
    "PPPHSWgSSWgSHPPP",
    "PPPHSgESSgESHPPP",
    ".PPHSSSSSSSSHPP.",
    "..HHSSSssSSSHH..",
    "..HHSMSSSSMSHH..",
    "..HH.SMMMMS.HH..",
    "..H...SSSS...H..",
    "..GGTTTSSTTTGG..",
    ".GGGRTTTTTTRGGG.",
    ".GGGTTTYYTTTGGG.",
]

PALETTE = {
    "K": (122, 84, 52),    # hair outline / shading
    "H": (176, 130, 86),   # light brown hair
    "S": (241, 194, 155),  # skin
    "s": (214, 160, 122),  # nose shadow
    "E": (27, 27, 47),     # pupils
    "g": (46, 160, 90),    # green irises
    "W": (255, 255, 255),  # eye highlight
    "M": (200, 90, 100),   # mouth
    "R": (230, 57, 70),    # mongkol headband / prajioud armbands
    "P": (124, 92, 255),   # headphones
    "T": (42, 42, 64),     # black tank top
    "Y": (255, 209, 102),  # top logo
    "G": (230, 57, 70),    # boxing gloves
}

# 12x12 pixel icons for side quests and project cards (same palette + extras).
ICON_COLORS = {
    **PALETTE,
    "C": (0, 229, 255),    # cyan
    "m": (120, 120, 155),  # grey / mountain
    "p": (255, 143, 171),  # petal pink
    "r": (160, 30, 45),    # dark red shading
}

ICONS = {
    # --- side quests ---
    "joystick": [
        "....RRRR....",
        "...RRRRRR...",
        "...RRRRRR...",
        "....RRRR....",
        ".....KK.....",
        ".....KK.....",
        ".....KK.....",
        "..PPPPPPPP..",
        ".PPPPPPPPPP.",
        ".PPYPPPPCPP.",
        ".PPPPPPPPPP.",
        "............",
    ],
    "dice": [
        "............",
        ".WWWWWWWWWW.",
        ".WWWWWWWWWW.",
        ".WEEWWWWEEW.",
        ".WEEWWWWEEW.",
        ".WWWWEEWWWW.",
        ".WWWWEEWWWW.",
        ".WEEWWWWEEW.",
        ".WEEWWWWEEW.",
        ".WWWWWWWWWW.",
        ".WWWWWWWWWW.",
        "............",
    ],
    "horns": [
        "..SS....SS..",
        "..SS....SS..",
        "..SS....SS..",
        "..SS....SS..",
        "..SSSSSSSS..",
        "..SSssssSS..",
        ".SSSSSSSSS..",
        ".SSSSSSSSS..",
        "..SSSSSSSS..",
        "...SSSSSS...",
        "...RRRRRR...",
        "...RRRRRR...",
    ],
    "mountain": [
        "............",
        "..........YY",
        ".....W....YY",
        "....WWW.....",
        "...mWmWm....",
        "...mmmmm..m.",
        "..mmmmmmmmmm",
        "..mmmmmmmmmm",
        ".mmmmmmmmmmm",
        "mmmmmmmmmmmm",
        "gggggggggggg",
        "gggggggggggg",
    ],
    "glove": [
        "............",
        "...RRRRR....",
        "..RRRRRRR...",
        ".RRRRRRRRR..",
        ".RRRRRRRRRR.",
        ".RRrRRRRRRR.",
        ".RRRrRRRRRR.",
        "..RRRRRRRR..",
        "..RRRRRRRR..",
        "..WWWWWWWW..",
        "..WWWWWWWW..",
        "............",
    ],
    # --- projects ---
    "robot": [
        ".....C......",
        ".....C......",
        "..PPPPPPPP..",
        ".PPPPPPPPPP.",
        ".PPWWPPWWPP.",
        ".PPWEPPWEPP.",
        ".PPPPPPPPPP.",
        ".PPPCCCCPPP.",
        ".PPPPPPPPPP.",
        "..PPPPPPPP..",
        "....PPPP....",
        "..PPPPPPPP..",
    ],
    "report": [
        "..WWWWWW....",
        "..WWWWWWW...",
        "..WWWWWWWW..",
        "..WWWRRWWW..",
        "..WWWRRWWW..",
        "..WRRRRRRW..",
        "..WRRRRRRW..",
        "..WWWRRWWW..",
        "..WWWRRWWW..",
        "..WmmmmmmW..",
        "..WmmmmWWW..",
        "..WWWWWWWW..",
    ],
    "graph": [
        "CC..........",
        "CCm.....YY..",
        "...m...mYY..",
        "....m.m.....",
        ".....PP.....",
        ".....PP.....",
        "....m..m....",
        "...m....m...",
        "..m......m..",
        ".gg.......CC",
        ".gg.......CC",
        "............",
    ],
    "heart": [
        "............",
        ".RRRR..RRRR.",
        "RRRRRRRRRRRR",
        "RRRRRWRRRRRR",
        "RRRRWRWRRRRR",
        "WWWWRRRWRWWW",
        ".RRRRRRRWRR.",
        "..RRRRRRRR..",
        "...RRRRRR...",
        "....RRRR....",
        ".....RR.....",
        "............",
    ],
    "flower": [
        "............",
        "....pppp....",
        "..pp.pp.pp..",
        "..pppppppp..",
        ".ppppYYpppp.",
        ".ppppYYpppp.",
        "..pppppppp..",
        "..pp.pp.pp..",
        "....pppp....",
        ".....gg.....",
        "...gggg.....",
        ".....gg.....",
    ],
}

BG = (13, 13, 26)
ACCENT = (0, 229, 255)
TEXT = (237, 237, 245)
MUTED = (160, 160, 190)

# Minimal 5x7 pixel font for the preview card.
FONT = {
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "C": ["01111", "10000", "10000", "10000", "10000", "10000", "01111"],
    "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "G": ["01111", "10000", "10000", "10011", "10001", "10001", "01111"],
    "I": ["11111", "00100", "00100", "00100", "00100", "00100", "11111"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
    "V": ["10001", "10001", "10001", "10001", "10001", "01010", "00100"],
    "Y": ["10001", "10001", "01010", "00100", "00100", "00100", "00100"],
    "1": ["00100", "01100", "00100", "00100", "00100", "00100", "01110"],
    "/": ["00001", "00010", "00010", "00100", "01000", "01000", "10000"],
    "&": ["01100", "10010", "10100", "01000", "10101", "10010", "01101"],
    "-": ["00000", "00000", "00000", "11111", "00000", "00000", "00000"],
    " ": ["00000"] * 7,
}


def write_png(path, width, height, pixels):
    """pixels: list of rows, each a list of (r, g, b, a)."""
    raw = b"".join(b"\x00" + b"".join(struct.pack("BBBB", *p) for p in row) for row in pixels)

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(raw, 9))
    png += chunk(b"IEND", b"")
    path.write_bytes(png)


def grid_svg(grid, colors, label=None):
    w, h = len(grid[0]), len(grid)
    assert all(len(r) == w for r in grid), f"ragged grid: {[len(r) for r in grid]}"
    rects = []
    for y, row in enumerate(grid):
        for x, ch in enumerate(row):
            if ch in colors:
                r, g, b = colors[ch]
                rects.append(f'<rect x="{x}" y="{y}" width="1" height="1" fill="#{r:02x}{g:02x}{b:02x}"/>')
    aria = f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" shape-rendering="crispEdges" {aria}>'
        + "".join(rects) + "</svg>\n"
    )


def avatar_svg():
    return grid_svg(AVATAR, PALETTE, "Pixel-art avatar of Laura")


def canvas(w, h, color):
    return [[(*color, 255) for _ in range(w)] for _ in range(h)]


def blit_avatar(img, ox, oy, scale):
    for y, row in enumerate(AVATAR):
        for x, ch in enumerate(row):
            if ch in PALETTE:
                for dy in range(scale):
                    for dx in range(scale):
                        img[oy + y * scale + dy][ox + x * scale + dx] = (*PALETTE[ch], 255)


def draw_text(img, text, ox, oy, scale, color):
    x = ox
    for ch in text.upper():
        glyph = FONT[ch]
        for gy, line in enumerate(glyph):
            for gx, bit in enumerate(line):
                if bit == "1":
                    for dy in range(scale):
                        for dx in range(scale):
                            img[oy + gy * scale + dy][x + gx * scale + dx] = (*color, 255)
        x += 6 * scale
    return x


def fill(img, x0, y0, w, h, color):
    for y in range(y0, y0 + h):
        for x in range(x0, x0 + w):
            img[y][x] = (*color, 255)


def main():
    OUT.mkdir(exist_ok=True)
    (OUT / "avatar.svg").write_text(avatar_svg(), encoding="utf-8")

    icons_dir = OUT / "icons"
    icons_dir.mkdir(exist_ok=True)
    for name, grid in ICONS.items():
        (icons_dir / f"{name}.svg").write_text(grid_svg(grid, ICON_COLORS), encoding="utf-8")

    # Favicon / small avatar PNG (transparent background).
    s = 8
    w, h = len(AVATAR[0]) * s, len(AVATAR) * s
    img = [[(0, 0, 0, 0) for _ in range(w)] for _ in range(h)]
    blit_avatar(img, 0, 0, s)
    write_png(OUT / "avatar.png", w, h, img)

    # 1200x630 social preview card.
    W, H = 1200, 630
    card = canvas(W, H, BG)
    fill(card, 0, 0, W, 12, ACCENT)
    fill(card, 0, H - 12, W, 12, PALETTE["P"])
    blit_avatar(card, 80, 155, 20)  # 320x320
    draw_text(card, "PLAYER 1", 470, 170, 4, ACCENT)
    draw_text(card, "LAURA", 470, 240, 10, TEXT)
    draw_text(card, "VALENCIA", 470, 330, 10, TEXT)
    draw_text(card, "DATA SCIENTIST - GENAI & NLP", 470, 440, 4, MUTED)
    write_png(OUT / "og-image.png", W, H, card)
    print("wrote images/avatar.svg, avatar.png, og-image.png and images/icons/*.svg")


if __name__ == "__main__":
    main()
