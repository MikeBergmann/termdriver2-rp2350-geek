# Draws the RP2350-GEEK pinout guide shown on the splash screen.
# Run from the repo root: python3 art/mkpinout.py [out.png]  (default art/pinout.png, gitignored)
#
#   H3 (UART): TX  GND RX
#   H1 (I2C):  3V3 DTR RTS   (DTR = GP28, RTS = GP29)
import sys
from PIL import Image, ImageDraw, ImageFont

WIDTH, HEIGHT = 240, 40
CELL_W = 40
LABEL_H = 11  # strip at the top for the header names

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

# (label, background colour), in physical pin order
H3_CELLS = [
    ("TX", (218, 218, 218)),
    ("GND", BLACK),
    ("RX", (0, 128, 7)),
]
H1_CELLS = [
    ("3.3V", (203, 0, 0)),
    ("DTR", (178, 186, 0)),
    ("RTS", (0, 3, 168)),
]

FONT = "upstream/buildgraphics/IBMPlexMono-SemiBold.otf"
cell_font = ImageFont.truetype(FONT, 15)
header_font = ImageFont.truetype(FONT, 10)

im = Image.new("RGB", (WIDTH, HEIGHT), BLACK)
draw = ImageDraw.Draw(im)

for i, (label, colour) in enumerate(H3_CELLS + H1_CELLS):
    x = i * CELL_W
    draw.rectangle((x + 1, LABEL_H, x + CELL_W - 2, HEIGHT - 1), fill=colour, outline=WHITE)
    text_colour = BLACK if sum(colour) > 400 else WHITE
    draw.text((x + CELL_W // 2, 25), label, font=cell_font, fill=text_colour, anchor="mm")

for name, cells in (("H3", H3_CELLS), ("H1", H1_CELLS)):
    first = (H3_CELLS + H1_CELLS).index(cells[0])
    centre = (first + len(cells) / 2) * CELL_W
    draw.text((centre, 5), name, font=header_font, fill=WHITE, anchor="mm")

im.save(sys.argv[1] if len(sys.argv) > 1 else "art/pinout.png")
