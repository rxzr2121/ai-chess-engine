"""Generate the chess piece images in assets/pieces/.

Every piece is drawn from simple shapes on a 100x100 grid, rendered at 4x
and scaled down for smooth edges. Run it again to recreate the images:

    python tools/make_pieces.py
"""

from pathlib import Path

from PIL import Image, ImageDraw

OUT_DIR = Path(__file__).resolve().parent.parent / "assets" / "pieces"
SIZE = 100      # final image size in pixels
SCALE = 4       # supersampling factor
LINE = 3        # outline width (grid units)

COLORS = {
    "White": {"fill": (245, 245, 240, 255), "line": (30, 30, 30, 255)},
    "Black": {"fill": (45, 45, 48, 255), "line": (10, 10, 10, 255)},
}


class Pen:
    """Draws shapes on a 100x100 grid, scaled up for supersampling."""

    def __init__(self, draw, fill, line):
        self.d, self.fill, self.line = draw, fill, line

    def _pts(self, pts):
        return [(x * SCALE, y * SCALE) for x, y in pts]

    def poly(self, *pts):
        self.d.polygon(self._pts(pts), fill=self.fill, outline=self.line, width=LINE * SCALE)

    def rect(self, x0, y0, x1, y1, r=3):
        self.d.rounded_rectangle([x0 * SCALE, y0 * SCALE, x1 * SCALE, y1 * SCALE], radius=r * SCALE,
                                 fill=self.fill, outline=self.line, width=LINE * SCALE)

    def ellipse(self, x0, y0, x1, y1):
        self.d.ellipse([x0 * SCALE, y0 * SCALE, x1 * SCALE, y1 * SCALE],
                       fill=self.fill, outline=self.line, width=LINE * SCALE)

    def circle(self, cx, cy, r):
        self.ellipse(cx - r, cy - r, cx + r, cy + r)

    def dot(self, cx, cy, r):
        self.d.ellipse([(cx - r) * SCALE, (cy - r) * SCALE, (cx + r) * SCALE, (cy + r) * SCALE], fill=self.line)

    def stroke(self, *pts):
        self.d.line(self._pts(pts), fill=self.line, width=LINE * SCALE, joint="curve")

    def base(self):
        self.rect(24, 78, 76, 86, r=2)
        self.rect(18, 84, 82, 94, r=3)


def pawn(p):
    p.poly((38, 50), (62, 50), (70, 80), (30, 80))
    p.ellipse(34, 42, 66, 54)
    p.circle(50, 30, 13)
    p.base()


def rook(p):
    p.poly((33, 38), (67, 38), (70, 80), (30, 80))
    p.poly((24, 14), (35, 14), (35, 22), (44, 22), (44, 14), (56, 14), (56, 22),
           (65, 22), (65, 14), (76, 14), (76, 34), (68, 40), (32, 40), (24, 34))
    p.base()


def knight(p):
    p.poly((30, 80), (38, 64), (47, 54), (41, 50), (29, 57), (21, 53), (19, 44),
           (29, 33), (37, 24), (40, 10), (48, 19), (59, 19), (69, 27), (76, 43),
           (77, 63), (72, 80))
    p.dot(41, 32, 3)
    p.stroke((60, 26), (68, 40), (70, 56))
    p.base()


def bishop(p):
    p.poly((40, 58), (60, 58), (68, 80), (32, 80))
    p.ellipse(33, 18, 67, 62)
    p.rect(34, 56, 66, 64, r=2)
    p.circle(50, 13, 6)
    p.stroke((56, 28), (46, 44))
    p.base()


def queen(p):
    tips = [(18, 28), (34, 20), (50, 15), (66, 20), (82, 28)]
    p.poly((18, 28), (32, 52), (34, 20), (44, 48), (50, 15), (56, 48), (66, 20),
           (68, 52), (82, 28), (70, 72), (30, 72))
    p.ellipse(27, 66, 73, 80)
    for x, y in tips:
        p.circle(x, y, 5)
    p.base()


def king(p):
    p.rect(46, 5, 54, 28, r=1)
    p.rect(38, 11, 62, 19, r=1)
    p.poly((26, 44), (74, 44), (67, 74), (33, 74))
    p.ellipse(32, 26, 68, 50)
    p.ellipse(28, 66, 72, 80)
    p.base()


PIECES = {"Pawn": pawn, "Rook": rook, "Knight": knight,
          "Bishop": bishop, "Queen": queen, "King": king}


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for side, colors in COLORS.items():
        for name, draw_piece in PIECES.items():
            big = Image.new("RGBA", (SIZE * SCALE, SIZE * SCALE), (0, 0, 0, 0))
            draw_piece(Pen(ImageDraw.Draw(big), colors["fill"], colors["line"]))
            img = big.resize((SIZE, SIZE), Image.LANCZOS)
            path = OUT_DIR / f"{side}_{name}.png"
            img.save(path)
            print("wrote", path.relative_to(OUT_DIR.parent.parent))


if __name__ == "__main__":
    main()
