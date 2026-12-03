#!/usr/bin/env python3
"""THE WORLD TODAY - Thursday, 3 December 2026.

make.fun entry for competition news-image-20261203:
"Sum up 3 December's world news in one image".

Draws a newspaper front page entirely in code and writes a deterministic
1024x1024 PNG to $MAKEFUN_OUTPUT_DIR/entry.png (falling back to
./entry.png if that directory is unwritable).

Python 3.13, standard library only, no network at runtime, no clock,
no randomness. Every headline and date on the page comes from the verified
news list in PLAN.md - nothing invented, claims stated as claims.

Run:  python3 main.py
"""

import os
import struct
import sys
import zlib

WIDTH = 1024
HEIGHT = 1024

PAPER = (250, 244, 230)   # newsprint cream
INK = (24, 22, 18)        # near-black ink
RED = (158, 32, 24)       # masthead red
GREY = (96, 92, 82)       # secondary ink
SKY = (176, 204, 226)     # illustration sky
BUILDING = (148, 140, 126)
BUILDING_DARK = (110, 102, 88)
FLAG_RED = (222, 41, 16)
FLAG_BLUE = (36, 68, 160)
GOLD = (232, 190, 60)
SUIT_A = (52, 58, 74)
SUIT_B = (74, 52, 52)

# ---------------------------------------------------------------------------
# Hand-authored 5x7 bitmap font (uppercase + digits + punctuation).
# Each glyph is 7 rows of 5 bits, "1" = ink.
# ---------------------------------------------------------------------------

FONT = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    "C": ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    "D": ("11100", "10010", "10001", "10001", "10001", "10010", "11100"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    "G": ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "I": ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    "J": ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    "K": ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    "N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "Q": ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    "W": ("10001", "10001", "10001", "10101", "10101", "11011", "10001"),
    "X": ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    "Y": ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    "Z": ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    "0": ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    "1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    "2": ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    "3": ("11110", "00001", "00001", "01110", "00001", "00001", "11110"),
    "4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    "5": ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    "6": ("00110", "01000", "10000", "11110", "10001", "10001", "01110"),
    "7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    "8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    "9": ("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
    " ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    ".": ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ",": ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    "-": ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    "!": ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    "?": ("01110", "10001", "00001", "00010", "00100", "00000", "00100"),
    ":": ("00000", "01100", "00000", "00000", "00000", "01100", "00000"),
    ";": ("00000", "01100", "00000", "00000", "01100", "00100", "01000"),
    "(": ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ")": ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    "/": ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    "&": ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    "%": ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
    "+": ("00000", "00100", "00100", "11111", "00100", "00100", "00000"),
    "=": ("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
    '"': ("01010", "01010", "00000", "00000", "00000", "00000", "00000"),
}

# Characters the font lacks are normalised before drawing.
NORMALISE = {
    "\u2014": "-",  # em dash
    "\u2013": "-",  # en dash
    "\u2019": "'",  # right single quote
    "\u2018": "'",
    "\u201c": '"',
    "\u201d": '"',
    "\u00b7": "-",  # middle dot
    "\u2022": "-",
}


def normalise(text):
    return "".join(NORMALISE.get(ch, ch) for ch in text.upper())


def text_width(text, scale):
    """Pixel width of text drawn at the given scale."""
    return len(normalise(text)) * 6 * scale - scale


def wrap(text, max_width, scale):
    """Greedy word wrap; returns a list of lines fitting max_width px."""
    words = normalise(text).split(" ")
    lines = []
    current = ""
    for word in words:
        trial = word if not current else current + " " + word
        if text_width(trial, scale) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


# ---------------------------------------------------------------------------
# Canvas: an RGB pixel buffer with simple drawing primitives.
# ---------------------------------------------------------------------------

class Canvas:
    def __init__(self, width, height, colour):
        self.width = width
        self.height = height
        self.pixels = bytearray(colour * (width * height))

    def set_pixel(self, x, y, colour):
        if 0 <= x < self.width and 0 <= y < self.height:
            i = (y * self.width + x) * 3
            self.pixels[i:i + 3] = bytes(colour)

    def fill_rect(self, x, y, w, h, colour):
        x0 = max(0, x)
        y0 = max(0, y)
        x1 = min(self.width, x + w)
        y1 = min(self.height, y + h)
        for yy in range(y0, y1):
            base = (yy * self.width + x0) * 3
            row = bytes(colour) * (x1 - x0)
            self.pixels[base:base + len(row)] = row

    def hline(self, x, y, w, colour, thickness=1):
        self.fill_rect(x, y, w, thickness, colour)

    def vline(self, x, y, h, colour, thickness=1):
        self.fill_rect(x, y, thickness, h, colour)

    def rect_outline(self, x, y, w, h, colour, thickness=1):
        self.hline(x, y, w, colour, thickness)
        self.hline(x, y + h - thickness, w, colour, thickness)
        self.vline(x, y, h, colour, thickness)
        self.vline(x + w - thickness, y, h, colour, thickness)

    def fill_circle(self, cx, cy, r, colour):
        for dy in range(-r, r + 1):
            half = int((r * r - dy * dy) ** 0.5)
            self.fill_rect(cx - half, cy + dy, half * 2 + 1, 1, colour)

    def draw_char(self, ch, x, y, scale, colour):
        glyph = FONT.get(ch, FONT[" "])
        for row_i, row in enumerate(glyph):
            for col_i, bit in enumerate(row):
                if bit == "1":
                    self.fill_rect(x + col_i * scale, y + row_i * scale,
                                   scale, scale, colour)

    def draw_text(self, text, x, y, scale, colour):
        cx = x
        for ch in normalise(text):
            self.draw_char(ch, cx, y, scale, colour)
            cx += 6 * scale

    def draw_text_centred(self, text, cx, y, scale, colour):
        self.draw_text(text, cx - text_width(text, scale) // 2, y, scale, colour)

    def draw_block(self, text, x, y, max_width, scale, colour, line_h=None):
        """Draw wrapped text; returns the y just below the last line."""
        if line_h is None:
            line_h = 7 * scale + 4
        yy = y
        for line in wrap(text, max_width, scale):
            self.draw_text(line, x, yy, scale, colour)
            yy += line_h
        return yy


# ---------------------------------------------------------------------------
# Hand-rolled PNG encoder (RGB, 8-bit, no interlace). Deterministic.
# ---------------------------------------------------------------------------

def _chunk(kind, data):
    out = struct.pack(">I", len(data)) + kind + data
    out += struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    return out


def write_png(canvas, path):
    raw = bytearray()
    stride = canvas.width * 3
    for y in range(canvas.height):
        raw.append(0)  # filter: none
        start = y * stride
        raw += canvas.pixels[start:start + stride]
    png = b"\x89PNG\r\n\x1a\n"
    png += _chunk(b"IHDR", struct.pack(">IIBBBBB", canvas.width,
                                       canvas.height, 8, 2, 0, 0, 0))
    png += _chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += _chunk(b"IEND", b"")
    with open(path, "wb") as fh:
        fh.write(png)
    return len(png)


# ---------------------------------------------------------------------------
# Layout. Content width 28..996 (968 px). All facts from PLAN.md.
# ---------------------------------------------------------------------------

MARGIN = 28
RIGHT = 996
CONTENT_W = RIGHT - MARGIN


def draw_masthead(cv):
    cv.draw_text_centred("THE WORLD TODAY", WIDTH // 2, 30, 9, INK)
    cv.hline(MARGIN, 116, CONTENT_W, INK, 2)
    cv.hline(MARGIN, 122, CONTENT_W, INK, 5)
    cv.draw_text_centred("THURSDAY, 3 DECEMBER 2026", WIDTH // 2, 138, 4, RED)
    cv.draw_text_centred("ALL THE DAY'S NEWS ON ONE PAGE",
                         WIDTH // 2, 172, 2, GREY)
    cv.hline(MARGIN, 200, CONTENT_W, INK, 2)
    cv.hline(MARGIN, 205, CONTENT_W, INK, 1)


def draw_flag_china(cv, x, y, w, h):
    """Red flag with five gold stars, flown from a pole at (x, y)."""
    cv.fill_rect(x, y, w, h, FLAG_RED)
    cv.fill_circle(x + 8, y + 8, 4, GOLD)
    for sx, sy in ((x + 20, y + 4), (x + 24, y + 9),
                   (x + 24, y + 14), (x + 20, y + 18)):
        cv.fill_circle(sx, sy, 2, GOLD)


def draw_flag_nk(cv, x, y, w, h):
    """North Korean flag: blue-white-red-white-blue bands, white disc."""
    band = h // 5
    cv.fill_rect(x, y, w, band, FLAG_BLUE)
    cv.fill_rect(x, y + band, w, band, PAPER)
    cv.fill_rect(x, y + 2 * band, w, 3 * band, FLAG_RED)
    cv.fill_rect(x, y + 3 * band, w, band, PAPER)
    cv.fill_rect(x, y + 4 * band, w, band, FLAG_BLUE)
    cx = x + w // 3
    cy = y + h // 2
    cv.fill_circle(cx, cy, 11, PAPER)
    cv.fill_circle(cx, cy, 8, FLAG_RED)
    # five-point star, drawn as a small gold diamond cluster
    cv.fill_rect(cx - 1, cy - 6, 3, 13, GOLD)
    cv.fill_rect(cx - 6, cy - 1, 13, 3, GOLD)


def draw_figure(cv, x, y, suit, facing):
    """A suited figure, about 92 px tall, facing left (-1) or right (+1)."""
    # head
    cv.fill_circle(x, y + 12, 11, (232, 198, 166))
    # hair
    cv.fill_rect(x - 11, y + 1, 22, 6, INK)
    # torso (suit jacket)
    cv.fill_rect(x - 16, y + 24, 32, 46, suit)
    # shirt + tie
    cv.fill_rect(x - 4, y + 24, 8, 34, PAPER)
    cv.fill_rect(x - 2, y + 26, 4, 26, RED)
    # legs
    cv.fill_rect(x - 16, y + 70, 13, 22, INK)
    cv.fill_rect(x + 3, y + 70, 13, 22, INK)
    # arm reaching out to shake hands
    arm_x = x + 16 if facing > 0 else x - 34
    cv.fill_rect(arm_x, y + 34, 18, 8, suit)
    cv.fill_circle(arm_x + (18 if facing > 0 else 0), y + 38, 5,
                   (232, 198, 166))


def draw_illustration(cv, x, y, w, h):
    """Great Hall of the People in Beijing, two flags, two leaders shaking
    hands. Stylised line art inside a ruled panel."""
    cv.fill_rect(x, y, w, h, SKY)
    # sun
    cv.fill_circle(x + w - 52, y + 44, 22, GOLD)
    # Great Hall: stepped base, columned hall, roof
    base_y = y + h - 96
    cv.fill_rect(x + 18, base_y + 62, w - 36, 34, BUILDING_DARK)
    cv.fill_rect(x + 30, base_y, w - 60, 62, BUILDING)
    # roof: three stacked slabs, wider at the bottom
    cv.fill_rect(x + 14, base_y - 14, w - 28, 14, BUILDING_DARK)
    cv.fill_rect(x + 34, base_y - 26, w - 68, 12, BUILDING_DARK)
    cv.fill_rect(x + 60, base_y - 36, w - 120, 10, BUILDING_DARK)
    # columns
    for i in range(7):
        cx = x + 52 + i * 40
        cv.fill_rect(cx, base_y + 6, 12, 56, PAPER)
    # doorway
    cv.fill_rect(x + w // 2 - 16, base_y + 26, 32, 36, BUILDING_DARK)
    # flag poles in front of the hall
    pole_y = y + h - 118
    cv.vline(x + 52, y + 52, pole_y - y - 52, INK, 3)
    cv.vline(x + w - 56, y + 52, pole_y - y - 52, INK, 3)
    draw_flag_china(cv, x + 55, y + 56, 44, 28)
    draw_flag_nk(cv, x + w - 100, y + 56, 44, 28)
    # the two leaders shaking hands on the steps
    ground = y + h - 30
    draw_figure(cv, x + w // 2 - 52, ground - 92, SUIT_A, +1)
    draw_figure(cv, x + w // 2 + 52, ground - 92, SUIT_B, -1)
    cv.rect_outline(x, y, w, h, INK, 2)


def draw_lead(cv):
    y = 222
    cv.draw_text("LEAD STORY", MARGIN, y, 2, RED)
    cv.draw_text("BEIJING", MARGIN + 150, y, 2, GREY)
    y = 246
    # Headline, left column (x 28..600)
    cv.draw_text("KIM'S FIRST", MARGIN, y, 5, INK)
    cv.draw_text("STATE VISIT", MARGIN, y + 42, 5, INK)
    cv.draw_text("TO CHINA", MARGIN, y + 84, 5, INK)
    cv.hline(MARGIN, y + 128, 560, INK, 2)
    body_y = y + 146
    body = ("KIM JONG UN MADE HIS FIRST STATE VISIT TO CHINA, MEETING "
            "PRESIDENT XI JINPING IN BEIJING. THE TWO LEADERS PLEDGED "
            "CLOSER COOPERATION BETWEEN THEIR COUNTRIES.")
    end_y = cv.draw_block(body, MARGIN, body_y, 560, 2, INK, line_h=19)
    cv.draw_text("REPORTED THURSDAY, 3 DECEMBER 2026",
                 MARGIN, end_y + 16, 2, GREY)
    # Illustration panel, right (x 612..996, y 222..484)
    draw_illustration(cv, 612, 222, RIGHT - 612, 262)
    # Caption wrapped to the panel width (was one line overflowing the
    # right canvas edge).
    cv.draw_block("KIM JONG UN MEETS XI JINPING IN BEIJING",
                  612, 492, RIGHT - 612, 2, GREY, line_h=17)
    cv.hline(MARGIN, 532, CONTENT_W, INK, 2)
    cv.hline(MARGIN, 537, CONTENT_W, INK, 1)


def draw_secondary(cv):
    y = 556
    mid = WIDTH // 2
    # Column A: Michael Caine
    cv.draw_text("OBITUARY", MARGIN, y, 2, RED)
    cv.draw_text("MICHAEL CAINE", MARGIN, y + 26, 4, INK)
    cv.draw_text("DIES AT 93", MARGIN, y + 58, 4, INK)
    body_a = ("MICHAEL CAINE, THE TWO-TIME OSCAR WINNER, HAS DIED AT "
              "THE AGE OF 93.")
    cv.draw_block(body_a, MARGIN, y + 104, 452, 2, INK, line_h=19)
    # Column B: Kyiv strikes
    cv.draw_text("WAR IN UKRAINE", mid + 12, y, 2, RED)
    cv.draw_text("KYIV STRIKES HIT", mid + 12, y + 26, 4, INK)
    cv.draw_text("RESIDENCE, EMBASSY", mid + 12, y + 58, 4, INK)
    body_b = ("RUSSIAN STRIKES ON KYIV DAMAGED THE UK AMBASSADOR'S "
              "RESIDENCE AND THE GERMAN EMBASSY. CIVILIANS WERE "
              "KILLED, AND AN OPERA HOUSE WAS HIT.")
    cv.draw_block(body_b, mid + 12, y + 104, 452, 2, INK, line_h=19)
    cv.vline(mid, y, 184, GREY, 1)
    cv.hline(MARGIN, 748, CONTENT_W, INK, 2)


def draw_briefs(cv):
    y = 766
    cv.draw_text_centred("THE DAY IN BRIEF", WIDTH // 2, y, 3, INK)
    y = 804
    col_w = 242
    briefs = [
        ("TRUMP CALLS", "EISENKOT",
         "TRUMP'S FIRST REPORTED CALL WITH ISRAELI OPPOSITION LEADER "
         "EISENKOT WAS ON IRAN. EISENKOT IS POISED TO FORM A "
         "GOVERNMENT OUSTING NETANYAHU."),
        ("UN REPORT ON", "LEBANON",
         "A UN REPORT FINDS REASONABLE GROUNDS THAT ISRAEL COMMITTED "
         "WAR CRIMES IN LEBANON."),
        ("ALASKA QUAKE:", "MAGNITUDE 7.5",
         "A MAGNITUDE 7.5 QUAKE STRUCK NEAR ALASKA'S ALEUTIAN "
         "ISLANDS. A TSUNAMI WARNING WAS ISSUED."),
        ("BUFFETT DIES", "AT 96",
         "REPORTED: WARREN BUFFETT, BERKSHIRE HATHAWAY'S LONGTIME "
         "LEADER, DIED AT 96."),
    ]
    for i, (head1, head2, body) in enumerate(briefs):
        x = MARGIN + i * col_w
        if i > 0:
            cv.vline(x - 10, y, 162, GREY, 1)
        cv.draw_text(head1, x, y, 3, INK)
        cv.draw_text(head2, x, y + 22, 3, INK)
        cv.draw_block(body, x, y + 46, col_w - 14, 2, INK, line_h=15)


def draw_footer(cv):
    cv.hline(MARGIN, 972, CONTENT_W, INK, 2)
    cv.fill_rect(MARGIN, 978, CONTENT_W, 36, INK)
    # Ticker restored to full facts: LATE October, RUSSIAN shadow fleet,
    # Arabian Sea location, FIRST TIME boarding. wrap() verified:
    # 2 lines, 922 px / 910 px (max 944 px).
    footer = ("ALSO: MEXICO 6.8 QUAKE - PENTAGON: CHINA TESTED SPACE "
              "WEAPON IN ORBIT IN LATE OCTOBER - EU BOARDS RUSSIAN "
              "'SHADOW FLEET' VESSEL IN ARABIAN SEA, FIRST TIME")
    yy = 982
    for line in wrap(footer, CONTENT_W - 8, 2):
        cv.draw_text_centred(line, WIDTH // 2, yy, 2, PAPER)
        yy += 18


def draw_page():
    cv = Canvas(WIDTH, HEIGHT, PAPER)
    draw_masthead(cv)
    draw_lead(cv)
    draw_secondary(cv)
    draw_briefs(cv)
    draw_footer(cv)
    return cv


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    path = None
    if out_dir:
        try:
            os.makedirs(out_dir, exist_ok=True)
            candidate = os.path.join(out_dir, "entry.png")
            with open(candidate, "wb"):
                pass
            path = candidate
        except OSError:
            path = None
    if path is None:
        path = os.path.join(os.getcwd(), "entry.png")
    cv = draw_page()
    try:
        size = write_png(cv, path)
    except OSError as exc:
        fallback = os.path.join(os.getcwd(), "entry.png")
        if fallback == path:
            print("error: cannot write %s: %s" % (path, exc),
                  file=sys.stderr)
            sys.exit(1)
        print("warning: cannot write %s (%s); falling back to %s"
              % (path, exc, fallback), file=sys.stderr)
        try:
            size = write_png(cv, fallback)
        except OSError as exc2:
            print("error: cannot write %s: %s" % (fallback, exc2),
                  file=sys.stderr)
            sys.exit(1)
        path = fallback
    if size > 1048576:
        print("error: %s is %d bytes, over the 1 MiB limit"
              % (path, size), file=sys.stderr)
        sys.exit(1)
    print("wrote %s (%d bytes)" % (path, size))


if __name__ == "__main__":
    main()
