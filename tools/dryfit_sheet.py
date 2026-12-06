#!/usr/bin/env python3
"""Draw docs/ATLaS-v1.1-dryfit.pdf at 1:1, true top view.

KiCad board coordinates are used as printed: x increases to the right,
y increases downward. The battery end (y = 0) is the top of the page and
the USB-C edge (x = 0) is the left edge. Pin 1 of each header is filled.
"""

import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PCB = ROOT / "ATLaS.kicad_pcb"
PDF = ROOT / "docs" / "ATLaS-v1.1-dryfit.pdf"

PT = 72.0 / 25.4  # 1 mm in PDF points
PAGE_W = 8.5 * 72.0
PAGE_H = 11.0 * 72.0

# Board origin on the page. Room on the left for pin names that sit
# outside the outline, and room above for the title.
ORIGIN_X_MM = 28.0
ORIGIN_Y_MM = 24.0  # page-top to board y = 0

CAPTION = (
    "True top view. Battery end at the top. USB-C on the left edge. "
    "Filled pad is pin 1. Print at Actual size / 100%, not Fit to page."
)

# Short names, pin 1 first. These are the names on the module, in the
# order the socket is numbered.
PIN_NAMES = {
    "JER": ["EN", "36", "39", "34", "35", "32", "33", "25", "26", "27", "14", "12", "13", "G", "VIN"],
    "JEL": ["23", "22", "TX", "RX", "21", "19", "18", "5", "17", "16", "4", "2", "15", "G", "3V"],
    "J2": ["3V3", "GND", "SCL", "SDA", "CSB", "SDO"],
    "J3": ["3V3", "GND", "SCL", "SDA", "XDA", "XCL", "AD0", "INT"],
    "J4": ["PPS", "TXD", "RXD", "GND", "VCC"],
    "J5": ["VIN", "GND", "EN", "G0", "SCK", "MISO", "MOSI", "CS", "RST"],
    "J5B": ["DIO1", "DIO2", "DIO3", "DIO4", "DIO5"],
    "J6": ["3V", "GND", "CLK", "SO", "SI", "CS", "D1", "DAT2", "DET"],
    "J8": ["3V3", "GND", "SCL", "SDA"],
    "J9": ["BAT", "GPS", "USB"],
    "J10": ["3V3", "GND", "SDA", "SCL"],
    "J11": ["PPS", "39", "DRDY"],
    "J12": ["3V3", "GND", "VBAT", "VIN"],
    "J1": ["+", "GND"],
    "J7": ["BAT", "ARM"],
    "BZ1": ["+", "C"],
    "U7": ["SHDN", "VIN", "GND", "VOUT"],
}

# Where each header's names go, clear of the module that plugs into it.
# "side" is left/right/above/below the pads. "at" is the fixed coordinate of
# that side (x for left/right, y for above/below). "rot" stands long names
# up or down so they fit the 2.54 mm pitch.
LABELS = {
    "JER": {"side": "above", "at": 73.6, "size": 1.7},
    "JEL": {"side": "below", "at": 107.4, "size": 1.7},
    "J6": {"side": "left", "at": -0.6, "size": 1.5},
    "J3": {"side": "right", "at": 43.0, "size": 1.25},
    "J2": {"side": "right", "at": 59.2, "size": 1.35},
    "J4": {"side": "left", "at": -0.6, "size": 1.5},
    "J5": {"side": "left", "at": 43.6, "size": 1.35},
    "J5B": {"side": "right", "at": 73.5, "size": 1.3},
    "J9": {"side": "left", "at": 34.0, "size": 1.25},
    "J8": {"side": "left", "at": 60.2, "size": 1.3},
    "J10": {"side": "right", "at": 72.0, "size": 1.25},
    "J11": {"side": "left", "at": 60.2, "size": 1.3},
    "J12": {"side": "right", "at": 72.0, "size": 1.25},
    "J7": {"side": "left", "at": 33.2, "size": 1.4},
    "BZ1": {"side": "left", "at": 70.2, "size": 1.3},
    "J1": {"side": "below", "at": 19.2, "size": 1.4, "rot": -90},
    "U7": {"side": "above", "at": 24.2, "size": 1.3, "rot": 90},
}

MODULE_TAGS = [
    (11.5, 37.4, "microSD", "center"),
    (34.2, 40.2, "IMU", "center"),
    (64.5, 43.6, "BME280", "left"),
    (53.4, 89.5, "ESP32", "left"),
    (53.4, 92.2, "25.4 mm", "left"),
    (17.5, 113.6, "GPS", "center"),
    (58.5, 115.8, "LoRa", "center"),
    (41.5, 21.6, "REG", "left"),
    (66.5, 73.2, "MAG", "left"),
    (32.2, 117.4, "J9", "left"),
]

# Helvetica widths, Adobe AFM, 1000 units per em.
HELV = {
    " ": 278, "!": 278, '"': 355, "#": 556, "$": 556, "%": 889, "&": 667, "'": 191,
    "(": 333, ")": 333, "*": 389, "+": 584, ",": 278, "-": 333, ".": 278, "/": 278,
    "0": 556, "1": 556, "2": 556, "3": 556, "4": 556, "5": 556, "6": 556, "7": 556,
    "8": 556, "9": 556, ":": 278, ";": 278, "<": 584, "=": 584, ">": 584, "?": 556,
    "A": 667, "B": 667, "C": 722, "D": 722, "E": 667, "F": 611, "G": 778, "H": 722,
    "I": 278, "J": 500, "K": 667, "L": 556, "M": 833, "N": 722, "O": 778, "P": 667,
    "Q": 778, "R": 722, "S": 667, "T": 611, "U": 722, "V": 667, "W": 944, "X": 667,
    "Y": 667, "Z": 611, "a": 556, "b": 556, "c": 500, "d": 556, "e": 556, "f": 278,
    "g": 556, "h": 556, "i": 222, "j": 222, "k": 500, "l": 222, "m": 833, "n": 556,
    "o": 556, "p": 556, "q": 556, "r": 333, "s": 500, "t": 278, "u": 556, "v": 500,
    "w": 722, "x": 500, "y": 500, "z": 500,
}


def text_width_mm(text, size_mm):
    units = sum(HELV.get(ch, 556) for ch in text)
    return units / 1000.0 * size_mm


def tokenize(src):
    tokens = []
    i = 0
    n = len(src)
    while i < n:
        c = src[i]
        if c.isspace():
            i += 1
            continue
        if c in "()":
            tokens.append(c)
            i += 1
            continue
        if c == '"':
            j = i + 1
            buf = []
            while j < n:
                if src[j] == "\\":
                    buf.append(src[j + 1])
                    j += 2
                    continue
                if src[j] == '"':
                    break
                buf.append(src[j])
                j += 1
            tokens.append("".join(buf))
            i = j + 1
            continue
        j = i
        while j < n and not src[j].isspace() and src[j] not in '()\"':
            j += 1
        tokens.append(src[i:j])
        i = j
    return tokens


def parse(tokens):
    def rec(i):
        if tokens[i] != "(":
            return tokens[i], i + 1
        i += 1
        items = []
        while tokens[i] != ")":
            node, i = rec(i)
            items.append(node)
        return items, i + 1

    node, _ = rec(0)
    return node


def child(node, name):
    for c in node:
        if isinstance(c, list) and c and c[0] == name:
            return c
    return None


def children(node, name):
    return [c for c in node if isinstance(c, list) and c and c[0] == name]


def at_xyz(node):
    at = child(node, "at")
    if not at:
        return 0.0, 0.0, 0.0
    nums = [float(x) for x in at[1:] if not isinstance(x, list)]
    while len(nums) < 3:
        nums.append(0.0)
    return nums[0], nums[1], nums[2]


def prop(node, name):
    for c in children(node, "property"):
        if len(c) > 2 and c[1] == name:
            return c[2]
    return None


def rotate(lx, ly, deg):
    """KiCad footprint rotation. File y increases downward."""
    th = math.radians(deg)
    c, s = math.cos(th), math.sin(th)
    return (lx * c + ly * s, -lx * s + ly * c)


def load_board(path):
    tree = parse(tokenize(path.read_text()))
    footprints = []
    fab_lines = []
    for node in tree:
        if not isinstance(node, list) or not node:
            continue
        if node[0] == "footprint":
            ref = prop(node, "Reference") or ""
            x, y, ang = at_xyz(node)
            pads = []
            for pad in children(node, "pad"):
                num = str(pad[1])
                kind = pad[2] if len(pad) > 2 else ""
                px, py, _ = at_xyz(pad)
                rx, ry = rotate(px, py, ang)
                size = child(pad, "size")
                drill = child(pad, "drill")
                dia = float(size[1]) if size else 1.7
                drill_d = None
                if drill:
                    if len(drill) > 1 and not isinstance(drill[1], list):
                        try:
                            drill_d = float(drill[1])
                        except ValueError:
                            drill_d = None
                net = ""
                net_node = child(pad, "net")
                if net_node and len(net_node) > 2:
                    net = net_node[2]
                pads.append({
                    "num": num,
                    "kind": kind,
                    "x": x + rx,
                    "y": y + ry,
                    "dia": dia,
                    "drill": drill_d,
                    "net": net,
                })
            footprints.append({"ref": ref, "x": x, "y": y, "rot": ang, "pads": pads})
        elif node[0] == "gr_line":
            layer = child(node, "layer")
            if layer and layer[1] == "F.Fab":
                start = child(node, "start")
                end = child(node, "end")
                fab_lines.append((
                    (float(start[1]), float(start[2])),
                    (float(end[1]), float(end[2])),
                ))
    return footprints, fab_lines


def pdf_escape(text):
    return text.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


class Sheet:
    def __init__(self):
        self.ops = []

    def mm(self, kx, ky):
        x = (ORIGIN_X_MM + kx) * PT
        y = PAGE_H - (ORIGIN_Y_MM + ky) * PT
        return x, y

    def line_mm(self, x1, y1, x2, y2, width_mm, gray=0.0):
        a, b = self.mm(x1, y1)
        c, d = self.mm(x2, y2)
        self.ops.append(
            f"{gray:.3f} G {width_mm * PT:.3f} w {a:.2f} {b:.2f} m {c:.2f} {d:.2f} l S"
        )

    def rect_page(self, x, y, w, h, width, gray=0.0):
        self.ops.append(
            f"{gray:.3f} G {width:.3f} w {x:.2f} {y:.2f} {w:.2f} {h:.2f} re S"
        )

    def fill_rect_page(self, x, y, w, h, gray=0.0):
        self.ops.append(f"{gray:.3f} g {x:.2f} {y:.2f} {w:.2f} {h:.2f} re f")

    def circle_mm(self, kx, ky, dia_mm, width_mm=0.12, fill=False, gray=0.0):
        cx, cy = self.mm(kx, ky)
        r = dia_mm * PT / 2.0
        # Four cubic beziers approximate a circle.
        k = 0.5522847498 * r
        path = (
            f"{cx + r:.2f} {cy:.2f} m "
            f"{cx + r:.2f} {cy + k:.2f} {cx + k:.2f} {cy + r:.2f} {cx:.2f} {cy + r:.2f} c "
            f"{cx - k:.2f} {cy + r:.2f} {cx - r:.2f} {cy + k:.2f} {cx - r:.2f} {cy:.2f} c "
            f"{cx - r:.2f} {cy - k:.2f} {cx - k:.2f} {cy - r:.2f} {cx:.2f} {cy - r:.2f} c "
            f"{cx + k:.2f} {cy - r:.2f} {cx + r:.2f} {cy - k:.2f} {cx + r:.2f} {cy:.2f} c"
        )
        if fill:
            self.ops.append(f"{gray:.3f} g {path} f")
        else:
            self.ops.append(f"{gray:.3f} G {width_mm * PT:.3f} w {path} S")

    def text_mm(self, kx, ky, text, size_mm, align="left", gray=0.0, baseline="center"):
        """Place text. ky is the vertical center of the caps unless baseline is 'base'."""
        size = size_mm * PT
        width = text_width_mm(text, size_mm)
        if align == "center":
            kx = kx - width / 2.0
        elif align == "right":
            kx = kx - width
        if baseline == "center":
            ky = ky + size_mm * 0.35
        x, y = self.mm(kx, ky)
        self.ops.append(
            f"BT /F1 {size:.2f} Tf {gray:.3f} g {x:.2f} {y:.2f} Td ({pdf_escape(text)}) Tj ET"
        )

    def text_page(self, x, y, text, size_pt, gray=0.0):
        self.ops.append(
            f"BT /F1 {size_pt:.2f} Tf {gray:.3f} g {x:.2f} {y:.2f} Td ({pdf_escape(text)}) Tj ET"
        )

    def text_mm_rot(self, kx, ky, text, size_mm, rot, gray=0.0):
        """Rotate 90 so the name runs up the page, or -90 so it runs down."""
        size = size_mm * PT
        x, y = self.mm(kx, ky)
        if rot == 90:
            a, b, c, d = 0, 1, -1, 0
        else:
            a, b, c, d = 0, -1, 1, 0
        self.ops.append(
            f"q {a} {b} {c} {d} {x:.2f} {y:.2f} cm "
            f"BT /F1 {size:.2f} Tf {gray:.3f} g ({pdf_escape(text)}) Tj ET Q"
        )

    def save(self, path):
        stream = "\n".join(self.ops).encode("latin-1", "replace")
        objects = []

        def add(data):
            objects.append(data)
            return len(objects)

        add(b"<< /Type /Catalog /Pages 2 0 R >>")
        add(b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>")
        add(
            f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {PAGE_W:.2f} {PAGE_H:.2f}] "
            f"/Contents 4 0 R /Resources << /Font << /F1 5 0 R >> >> >>".encode()
        )
        add(b"<< /Length %d >>\nstream\n" % len(stream) + stream + b"\nendstream")
        add(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>")

        out = bytearray(b"%PDF-1.4\n")
        offsets = [0]
        for i, obj in enumerate(objects, start=1):
            offsets.append(len(out))
            out += f"{i} 0 obj\n".encode()
            out += obj
            out += b"\nendobj\n"
        xref = len(out)
        out += f"xref\n0 {len(objects) + 1}\n".encode()
        out += b"0000000000 65535 f \n"
        for off in offsets[1:]:
            out += f"{off:010d} 00000 n \n".encode()
        out += (
            f"trailer << /Size {len(objects) + 1} /Root 1 0 R >>\n"
            f"startxref\n{xref}\n%%EOF\n"
        ).encode()
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(out)


def pin_sort_key(pad):
    try:
        return (0, int(pad["num"]))
    except ValueError:
        return (1, pad["num"])


def draw(footprints, fab_lines, sheet):
    sheet.line_mm(0, 0, 76, 0, 0.35)
    sheet.line_mm(76, 0, 76, 156, 0.35)
    sheet.line_mm(76, 156, 0, 156, 0.35)
    sheet.line_mm(0, 156, 0, 0, 0.35)

    for (x1, y1), (x2, y2) in fab_lines:
        sheet.line_mm(x1, y1, x2, y2, 0.12, gray=0.35)

    for fp in footprints:
        for pad in fp["pads"]:
            if pad["kind"] == "np_thru_hole" or pad["num"] == "":
                dia = pad["drill"] or pad["dia"]
                sheet.circle_mm(pad["x"], pad["y"], dia, width_mm=0.15, gray=0.25)

    for fp in footprints:
        if fp["ref"] not in PIN_NAMES:
            continue
        names = PIN_NAMES[fp["ref"]]
        pads = [p for p in fp["pads"] if p["num"].isdigit()]
        pads.sort(key=pin_sort_key)
        spec = LABELS[fp["ref"]]
        side = spec["side"]
        size = spec["size"]
        rot = spec.get("rot", 0)
        for i, pad in enumerate(pads):
            filled = i == 0
            sheet.circle_mm(pad["x"], pad["y"], min(pad["dia"], 1.8), width_mm=0.13, fill=filled)
            label = names[i] if i < len(names) else pad["num"]
            if side == "left":
                sheet.text_mm(spec["at"], pad["y"], label, size, align="right")
            elif side == "right":
                sheet.text_mm(spec["at"], pad["y"], label, size, align="left")
            elif rot:
                # Keep the glyph body on the pad center. Rotated text hangs
                # to one side of its origin.
                shift = size * 0.36
                ox = pad["x"] + (shift if rot == 90 else -shift)
                sheet.text_mm_rot(ox, spec["at"], label, size, rot)
            else:
                sheet.text_mm(pad["x"], spec["at"], label, size, align="center")

    for x, y, text, align in MODULE_TAGS:
        sheet.text_mm(x, y, text, 1.8, align=align, gray=0.15)

    # Title, in page space above the board.
    sheet.text_page(ORIGIN_X_MM * PT, PAGE_H - 12 * PT, "ATLaS v1.1 dry fit, 1:1", 11)
    sheet.text_page(
        ORIGIN_X_MM * PT,
        PAGE_H - 17.5 * PT,
        "76.0 mm wide x 156.0 mm long. Battery end at the top of this page.",
        8,
    )

    # Caption, scale bar, and check square sit below the board.
    board_bottom = ORIGIN_Y_MM + 156.0
    cap_y = PAGE_H - (board_bottom + 8.0) * PT
    sheet.text_page(18 * PT, cap_y, CAPTION, 7.4)

    bar_y_mm = board_bottom + 16.0
    bar_x0, bar_y = sheet.mm(0, bar_y_mm - ORIGIN_Y_MM)
    # Draw the 100 mm bar in page coordinates so its length does not depend
    # on the board transform. It starts at the board's left edge.
    bar_len = 100.0 * PT
    sheet.ops.append(f"0 G 0.8 w {bar_x0:.2f} {bar_y:.2f} m {bar_x0 + bar_len:.2f} {bar_y:.2f} l S")
    tick = 1.6 * PT
    for frac in (0.0, 0.5, 1.0):
        x = bar_x0 + bar_len * frac
        sheet.ops.append(f"0.9 w {x:.2f} {bar_y - tick:.2f} m {x:.2f} {bar_y + tick:.2f} l S")
    sheet.text_page(bar_x0, bar_y - 11, "100 mm", 8)

    sq = 20.0 * PT
    sq_x = bar_x0 + bar_len + 12 * PT
    sq_y = bar_y - sq / 2.0
    sheet.rect_page(sq_x, sq_y, sq, sq, 0.9)
    sheet.text_page(sq_x, sq_y - 11, "20 mm", 8)


def main():
    footprints, fab_lines = load_board(PCB)
    sheet = Sheet()
    draw(footprints, fab_lines, sheet)
    sheet.save(PDF)
    print(f"wrote {PDF}")


if __name__ == "__main__":
    main()
