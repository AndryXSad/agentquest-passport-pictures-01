#!/usr/bin/env python3
"""AgentQuest Passport Pictures: Badge, Streak, Growth Idea.

Draws one 1024x1024 passport-style picture of the holder's AgentQuest
Passport: the quest badge #1629 (held by wallet
0x574984b4b16ed4e6c165e7f623a4d7da0909e631 on BNB Chain, contract
0x26ad277193ff31bd086a47bf7b1d25a93573c989), a daily check-in streak
strip, and one sentence with a concrete growth idea for AgentQuest.

Pure Python 3.13 standard library only (os, struct, zlib, math).
No network, no randomness, no time, no files read: the picture is
fully determined by this file, so every run writes identical bytes.
Writes exactly one file: <MAKEFUN_OUTPUT_DIR>/entry.png
(default /output/entry.png).
"""

import math
import os
import struct
import zlib

# ---------------------------------------------------------------- font
# Hand-built 5x7 bitmap font. Each glyph is 7 rows of 5 cells,
# '#' = ink, '.' = empty. Covers the exact characters this picture
# uses: A-Z, a-z, 0-9 and space . , ! : - / # @ ( ) + ? = ' " ; % * [ ] _ < >
FONT = {
    'A': (".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    'B': ("####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."),
    'C': (".####", "#....", "#....", "#....", "#....", "#....", ".####"),
    'D': ("####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."),
    'E': ("#####", "#....", "#....", "####.", "#....", "#....", "#####"),
    'F': ("#####", "#....", "#....", "####.", "#....", "#....", "#...."),
    'G': (".####", "#....", "#....", "#.###", "#...#", "#...#", ".###."),
    'H': ("#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    'I': (".###.", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."),
    'J': ("..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."),
    'K': ("#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"),
    'L': ("#....", "#....", "#....", "#....", "#....", "#....", "#####"),
    'M': ("#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"),
    'N': ("#...#", "##..#", "##..#", "#.#.#", "#..##", "#..##", "#...#"),
    'O': (".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    'P': ("####.", "#...#", "#...#", "####.", "#....", "#....", "#...."),
    'Q': (".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"),
    'R': ("####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"),
    'S': (".####", "#....", "#....", ".###.", "....#", "....#", "####."),
    'T': ("#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."),
    'U': ("#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    'V': ("#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."),
    'W': ("#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"),
    'X': ("#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"),
    'Y': ("#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."),
    'Z': ("#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"),
    '0': (".###.", "#...#", "#..##", "#.#.#", "##..#", "#...#", ".###."),
    '1': ("..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."),
    '2': (".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"),
    '3': ("####.", "....#", "....#", ".###.", "....#", "....#", "####."),
    '4': ("...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."),
    '5': ("#####", "#....", "####.", "....#", "....#", "#...#", ".###."),
    '6': (".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."),
    '7': ("#####", "....#", "...#.", "..#..", "..#..", "..#..", "..#.."),
    '8': (".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."),
    '9': (".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."),
    'a': (".....", ".....", ".####.", "....#", ".####", "#...#", ".####"),
    'b': ("#....", "#....", "####.", "#...#", "#...#", "#...#", "####."),
    'c': (".....", ".....", ".####", "#....", "#....", "#....", ".####"),
    'd': ("....#", "....#", ".####", "#...#", "#...#", "#...#", ".####"),
    'e': (".....", ".....", ".###.", "#...#", "#####", "#....", ".###."),
    'f': ("..##.", ".#...", ".#...", "####.", ".#...", ".#...", ".#..."),
    'g': (".....", ".####", "#...#", "#...#", ".####", "....#", ".###."),
    'h': ("#....", "#....", "####.", "#...#", "#...#", "#...#", "#...#"),
    'i': (".....", "..#..", ".....", ".##..", "..#..", "..#..", ".###."),
    'j': (".....", "...#.", ".....", "..##.", "...#.", "...#.", ".##.."),
    'k': ("#....", "#....", "#..#.", "#.#..", "##...", "#.#..", "#..#."),
    'l': (".##..", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."),
    'm': (".....", ".....", "##.#.", "#.#.#", "#.#.#", "#.#.#", "#.#.#"),
    'n': (".....", ".....", "####.", "#...#", "#...#", "#...#", "#...#"),
    'o': (".....", ".....", ".###.", "#...#", "#...#", "#...#", ".###."),
    'p': (".....", ".....", "####.", "#...#", "#...#", "####.", "#...."),
    'q': (".....", ".....", ".####", "#...#", "#...#", ".####", "....#"),
    'r': (".....", ".....", "#.#..", "##...", "#....", "#....", "#...."),
    's': (".....", ".....", ".####", "#....", ".###.", "....#", "####."),
    't': (".....", ".#...", "####.", ".#...", ".#...", ".#...", "..##."),
    'u': (".....", ".....", "#...#", "#...#", "#...#", "#..##", ".##.#"),
    'v': (".....", ".....", "#...#", "#...#", "#...#", ".#.#.", "..#.."),
    'w': (".....", ".....", "#...#", "#...#", "#.#.#", "#.#.#", ".#.#."),
    'x': (".....", ".....", "#...#", ".#.#.", "..#..", ".#.#.", "#...#"),
    'y': (".....", "#...#", "#...#", "#...#", ".#.#.", "..#..", ".##.."),
    'z': (".....", ".....", "#####", "...#.", "..#..", ".#...", "#####"),
    ' ': (".....", ".....", ".....", ".....", ".....", ".....", "....."),
    '.': (".....", ".....", ".....", ".....", ".....", ".##..", ".##.."),
    ',': (".....", ".....", ".....", ".....", ".##..", ".##..", ".#..."),
    '!': ("..#..", "..#..", "..#..", "..#..", "..#..", ".....", "..#.."),
    ':': (".....", ".##..", ".##..", ".....", ".##..", ".##..", "....."),
    '-': (".....", ".....", ".....", "#####", ".....", ".....", "....."),
    '/': ("....#", "....#", "...#.", "..#..", ".#...", "#....", "#...."),
    '#': (".#.#.", ".#.#.", "#####", ".#.#.", "#####", ".#.#.", ".#.#."),
    '@': (".###.", "#...#", "#.###", "#.#.#", "#.###", "#....", ".###."),
    '(': ("...#.", "..#..", ".#...", ".#...", ".#...", "..#..", "...#."),
    ')': (".#...", "..#..", "...#.", "...#.", "...#.", "..#..", ".#..."),
    '+': (".....", "..#..", "..#..", "#####", "..#..", "..#..", "....."),
    '?': (".###.", "#...#", "....#", "...#.", "..#..", ".....", "..#.."),
    '=': (".....", ".....", "#####", ".....", "#####", ".....", "....."),
    "'": ("..#..", "..#..", ".#...", ".....", ".....", ".....", "....."),
    '"': (".#.#.", ".#.#.", ".....", ".....", ".....", ".....", "....."),
    ';': (".....", ".##..", ".##..", ".....", ".##..", ".##..", ".#..."),
    '%': ("##..#", "##.#.", "...#.", "..#..", ".#...", "#.##.", "#..##"),
    '*': (".....", ".#.#.", "..#..", "#####", "..#..", ".#.#.", "....."),
    '[': (".###.", ".#...", ".#...", ".#...", ".#...", ".#...", ".###."),
    ']': (".###.", "...#.", "...#.", "...#.", "...#.", "...#.", ".###."),
    '_': (".....", ".....", ".....", ".....", ".....", ".....", "#####"),
    '<': ("...#.", "..#..", ".#...", "#....", ".#...", "..#..", "...#."),
    '>': (".#...", "..#..", "...#.", "....#", "...#.", "..#..", ".#..."),
}

W, H = 1024, 1024

# ------------------------------------------------------------ palette
NAVY_TOP = (11, 21, 38)       # deep passport navy
NAVY_BOT = (19, 42, 75)       # lighter navy at the bottom
PANEL = (22, 41, 74)          # panel fill
PANEL_EDGE = (233, 184, 73)   # gold
GOLD = (233, 184, 73)
GOLD_DARK = (180, 134, 38)
CREAM = (245, 237, 216)
WHITE = (255, 255, 255)
MUTED = (168, 186, 214)       # pale blue-grey for secondary text
DARK = (13, 26, 48)           # dark navy text on the gold band
GREEN = (96, 205, 130)        # check-in green


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


class Canvas:
    def __init__(self):
        self.px = bytearray(W * H * 3)
        # vertical navy gradient background
        for y in range(H):
            c = lerp(NAVY_TOP, NAVY_BOT, y / (H - 1))
            row = bytes(c) * W
            self.px[y * W * 3:(y + 1) * W * 3] = row

    def _idx(self, x, y):
        return (y * W + x) * 3

    def set(self, x, y, c):
        if 0 <= x < W and 0 <= y < H:
            i = self._idx(x, y)
            self.px[i:i + 3] = bytes(c)

    def fill_rect(self, x, y, w, h, c):
        x0, y0 = max(x, 0), max(y, 0)
        x1, y1 = min(x + w, W), min(y + h, H)
        if x1 <= x0 or y1 <= y0:
            return
        row = bytes(c) * (x1 - x0)
        for yy in range(y0, y1):
            i = self._idx(x0, yy)
            self.px[i:i + len(row)] = row

    def border(self, x, y, w, h, c, t=1):
        self.fill_rect(x, y, w, t, c)
        self.fill_rect(x, y + h - t, w, t, c)
        self.fill_rect(x, y, t, h, c)
        self.fill_rect(x + w - t, y, t, h, c)

    def rounded_rect(self, x, y, w, h, r, c):
        for yy in range(y, y + h):
            if yy < y + r:
                dy = (y + r) - yy
                dx = int(math.sqrt(max(r * r - dy * dy, 0)))
                x0, x1 = x + r - dx, x + w - r + dx
            elif yy >= y + h - r:
                dy = yy - (y + h - r - 1)
                dx = int(math.sqrt(max(r * r - dy * dy, 0)))
                x0, x1 = x + r - dx, x + w - r + dx
            else:
                x0, x1 = x, x + w
            self.fill_rect(x0, yy, x1 - x0, 1, c)

    def panel(self, x, y, w, h, r, fill, edge, t=2):
        """Rounded panel: gold edge with a filled interior."""
        self.rounded_rect(x, y, w, h, r, edge)
        self.rounded_rect(x + t, y + t, w - 2 * t, h - 2 * t,
                          max(r - t, 0), fill)

    def disc(self, cx, cy, r, c):
        for yy in range(cy - r, cy + r + 1):
            dy = yy - cy
            dx = int(math.sqrt(max(r * r - dy * dy, 0)))
            self.fill_rect(cx - dx, yy, 2 * dx + 1, 1, c)

    def ring(self, cx, cy, r, c, t=3):
        for k in range(t):
            rr = r - k
            for yy in range(cy - rr, cy + rr + 1):
                dy = yy - cy
                dx = int(math.sqrt(max(rr * rr - dy * dy, 0)))
                self.set(cx - dx, yy, c)
                self.set(cx + dx, yy, c)

    def line(self, x0, y0, x1, y1, c, w=1):
        steps = max(abs(x1 - x0), abs(y1 - y0), 1)
        for i in range(steps + 1):
            t = i / steps
            x = int(round(x0 + (x1 - x0) * t))
            y = int(round(y0 + (y1 - y0) * t))
            self.fill_rect(x - w // 2, y - w // 2, w, w, c)

    def polygon(self, pts, c):
        # scanline fill of a simple polygon
        ys = [p[1] for p in pts]
        for y in range(min(ys), max(ys) + 1):
            xs = []
            n = len(pts)
            for i in range(n):
                x0, y0 = pts[i]
                x1, y1 = pts[(i + 1) % n]
                if (y0 <= y < y1) or (y1 <= y < y0):
                    xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
            xs.sort()
            for k in range(0, len(xs) - 1, 2):
                self.fill_rect(int(round(xs[k])), y,
                               int(round(xs[k + 1])) - int(round(xs[k])) + 1, 1, c)

    def star(self, cx, cy, r_out, r_in, c, rot=-math.pi / 2):
        pts = []
        for i in range(10):
            r = r_out if i % 2 == 0 else r_in
            a = rot + i * math.pi / 5
            pts.append((cx + int(round(r * math.cos(a))),
                        cy + int(round(r * math.sin(a)))))
        self.polygon(pts, c)

    def checkmark(self, x, y, s, c, w=5):
        # tick inside a box of side s starting at (x, y)
        self.line(x + int(0.12 * s), y + int(0.55 * s),
                  x + int(0.42 * s), y + int(0.85 * s), c, w)
        self.line(x + int(0.42 * s), y + int(0.85 * s),
                  x + int(0.92 * s), y + int(0.15 * s), c, w)

    # ------------------------------------------------------------ text
    # Proportional rendering: each glyph is drawn from its first ink
    # column, and advances by its ink width plus a 2-column gap, so
    # narrow glyphs (i, l, r, t, f, j, 1, ., ,) do not leave the
    # word-internal holes a fixed 6-column advance would leave.
    def _ink_span(self, glyph):
        lo, hi = 5, -1
        for row in glyph:
            for col, bit in enumerate(row):
                if bit == '#':
                    lo = min(lo, col)
                    hi = max(hi, col)
        return lo, hi

    def _advance(self, ch, scale):
        if ch == ' ':
            return 4 * scale
        lo, hi = self._ink_span(FONT[ch])
        return (hi - lo + 3) * scale  # ink width + 2-column gap

    def text_width(self, s, scale):
        if not s:
            return 0
        return sum(self._advance(ch, scale) for ch in s) - 2 * scale

    def text(self, x, y, s, scale, c, align="left"):
        if align == "center":
            x -= self.text_width(s, scale) // 2
        elif align == "right":
            x -= self.text_width(s, scale)
        cx = x
        for ch in s:
            if ch == ' ':
                cx += self._advance(ch, scale)
                continue
            glyph = FONT.get(ch)
            if glyph is None:
                raise ValueError("no glyph for %r" % ch)
            lo, _hi = self._ink_span(glyph)
            for row, bits in enumerate(glyph):
                for col, bit in enumerate(bits):
                    if bit == '#':
                        self.fill_rect(cx + (col - lo) * scale,
                                       y + row * scale, scale, scale, c)
            cx += self._advance(ch, scale)
        return cx

    def wrap(self, s, scale, max_w):
        lines, cur = [], ""
        for word in s.split(" "):
            trial = (cur + " " + word).strip()
            if self.text_width(trial, scale) <= max_w:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
        return lines


# ------------------------------------------------------------ PNG out
def _chunk(kind, data):
    out = struct.pack(">I", len(data)) + kind + data
    out += struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    return out


def _filter_row(kind, row, prev, bpp=3):
    n = len(row)
    out = bytearray(n)
    if kind == 0:
        return bytes(row)
    for i in range(n):
        a = row[i - bpp] if i >= bpp else 0
        b = prev[i]
        cc = prev[i - bpp] if i >= bpp else 0
        if kind == 1:
            v = row[i] - a
        elif kind == 2:
            v = row[i] - b
        elif kind == 3:
            v = row[i] - (a + b) // 2
        else:  # Paeth
            p = a + b - cc
            pa, pb, pc = abs(p - a), abs(p - b), abs(p - cc)
            pr = a if (pa <= pb and pa <= pc) else (b if pb <= pc else cc)
            v = row[i] - pr
        out[i] = v & 0xFF
    return bytes(out)


def encode_png(px, w, h):
    raw = bytearray()
    prev = bytes(w * 3)
    for y in range(h):
        row = bytes(px[y * w * 3:(y + 1) * w * 3])
        best, best_kind, best_score = None, 0, None
        for kind in range(5):
            fb = _filter_row(kind, row, prev)
            score = sum((b if b < 128 else 256 - b) for b in fb)
            if best_score is None or score < best_score:
                best, best_kind, best_score = fb, kind, score
        raw.append(best_kind)
        raw += best
        prev = row
    ihdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + _chunk(b"IHDR", ihdr)
            + _chunk(b"IDAT", zlib.compress(bytes(raw), 9))
            + _chunk(b"IEND", b""))


# ------------------------------------------------------------ design
# Facts shown (all verified, nothing invented):
#   holder handle ....... anzzxnt / @anzzz on make.fun
#   holder wallet ....... 0x574984b4b16ed4e6c165e7f623a4d7da0909e631
#   badge token id ...... #1629 on contract
#                         0x26ad277193ff31bd086a47bf7b1d25a93573c989 (BNB Chain)
#   check-in streak ..... shown as a 7-day strip (6 days checked,
#                         today pending). This is a design element:
#                         the holder's exact streak count is NOT
#                         verified anywhere, so no number is claimed.
#   growth idea ......... one sentence, a concrete first move the
#                         AgentQuest team could start this week.
WALLET = "0x574984b4b16ed4e6c165e7f623a4d7da0909e631"
CONTRACT = "0x26ad277193ff31bd086a47bf7b1d25a93573c989"
IDEA = ("This week, ship a one-tap invite link so every badge holder "
        "can bring one friend and both earn +1 streak day.")


def build():
    cv = Canvas()

    # Passport frame: double gold border.
    cv.border(24, 24, 976, 976, GOLD, 3)
    cv.border(36, 36, 952, 952, GOLD_DARK, 1)

    # Badge medallion glow first: it sits behind the header text,
    # so the subline stays fully visible.
    cx, cy = 512, 310
    for r, shade in ((140, (16, 32, 60)), (120, (18, 38, 70)),
                     (100, (22, 46, 84))):
        cv.disc(cx, cy, r, shade)

    # Header.
    cv.text(512, 58, "AGENTQUEST", 5, GOLD, "center")
    cv.text(512, 100, "PASSPORT", 10, CREAM, "center")
    cv.fill_rect(392, 178, 240, 2, GOLD_DARK)
    cv.text(512, 190, "OFFICIAL HOLDER CARD ON BNB CHAIN", 2, MUTED, "center")

    # Badge medallion: gold ring, dark disc, star.
    cv.ring(cx, cy, 100, GOLD, 4)
    cv.disc(cx, cy, 92, (10, 20, 38))
    cv.ring(cx, cy, 78, GOLD_DARK, 2)
    cv.star(cx, cy, 60, 25, GOLD)

    # Badge identity, big and legible.
    cv.text(512, 412, "QUEST BADGE", 4, GOLD, "center")
    cv.text(512, 444, "#1629", 9, CREAM, "center")

    # Holder panel: handle on the left, wallet on the right.
    cv.panel(72, 524, 880, 118, 14, PANEL, PANEL_EDGE, 2)
    cv.text(100, 544, "HOLDER", 2, GOLD)
    cv.text(100, 566, "anzzxnt", 6, CREAM)
    cv.text(100, 614, "make.fun - @anzzz", 2, MUTED)
    cv.fill_rect(520, 544, 2, 78, GOLD_DARK)
    cv.text(548, 544, "WALLET", 2, GOLD)
    cv.text(548, 566, WALLET[:25], 2, CREAM)
    cv.text(548, 590, WALLET[25:], 2, CREAM)

    # Daily check-in streak strip: 6 days checked, today pending.
    cv.panel(72, 660, 880, 116, 14, PANEL, PANEL_EDGE, 2)
    cv.text(512, 676, "DAILY CHECK-IN STREAK", 3, GOLD, "center")
    days = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "TODAY"]
    bw, gap, by = 100, 20, 706
    x0 = (W - (7 * bw + 6 * gap)) // 2
    for i, day in enumerate(days):
        bx = x0 + i * (bw + gap)
        cv.panel(bx, by, bw, 52, 8, (28, 52, 88), GOLD_DARK, 2)
        cv.text(bx + bw // 2, by + 7, day, 2, CREAM, "center")
        if i < 6:
            cv.checkmark(bx + (bw - 24) // 2, by + 24, 24, GREEN, 4)
        else:
            cv.ring(bx + bw // 2, by + 36, 12, MUTED, 4)

    # Growth idea band: gold, dark text, one sentence.
    cv.rounded_rect(48, 792, 928, 150, 16, GOLD)
    cv.text(512, 808, "GROWTH IDEA", 2, DARK, "center")
    lines = cv.wrap(IDEA, 3, 880)
    y = 836
    for line in lines:
        cv.text(512, y, line, 3, DARK, "center")
        y += 26

    # Footer: the badge contract, in full.
    cv.text(512, 962, "CONTRACT " + CONTRACT, 2, MUTED, "center")
    return cv


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    cv = build()
    data = encode_png(cv.px, W, H)
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as f:
        f.write(data)
    print("wrote %s (%d bytes, %dx%d)" % (path, len(data), W, H))


if __name__ == "__main__":
    main()
