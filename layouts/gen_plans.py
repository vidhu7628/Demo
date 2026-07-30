#!/usr/bin/env python3
"""Generate scaled SVG floor-plan options for the office fit-out.

All coordinates in millimetres. Origin (0,0) = inside face of the top-left
corner of the alterable inner area. Shell is identical in every option;
only the partitions and furniture inside it change.
"""

import math

# ---------------------------------------------------------------- shell ----
W, D = 12100, 10150               # inner area, wall face to wall face
NOTCH_W, NOTCH_Y = 1000, 6950     # bottom-left step (balcony encroachment)

WALL = 115                        # external wall poche
PART = 90                         # internal partition

# Fixed services read off the survey drawing - present in every option.
SHAFT_LEFT   = (0, 560, 520, 1740)        # x, y, w, h  (left wall)
SHAFT_BOT_A  = (2570, 9670, 1360, 480)    # bottom wall
SHAFT_BOT_B  = (8770, 9670, 1050, 480)    # bottom wall
ENTRY        = (9150, 10150)              # main door, right wall (y range)
WC_ACCESS    = (5400, 6400)               # opening to washroom lobby, left wall


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# ------------------------------------------------------------- primitives --
def door(cx, cy, w, orient, hinge, swing):
    """Quarter-circle door symbol. orient 'h'|'v'; hinge 'a' (low) |'b' (high);
    swing +1 = down/right, -1 = up/left."""
    if orient == "h":
        hx = cx if hinge == "a" else cx + w
        hy = cy
        sx, sy = (cx + w, cy) if hinge == "a" else (cx, cy)
        ex, ey = hx, hy + swing * w
    else:
        hx = cx
        hy = cy if hinge == "a" else cy + w
        sx, sy = (cx, cy + w) if hinge == "a" else (cx, cy)
        ex, ey = hx + swing * w, hy

    a0 = math.degrees(math.atan2(sy - hy, sx - hx))
    a1 = math.degrees(math.atan2(ey - hy, ex - hx))
    sweep = 1 if (a1 - a0) % 360 < 180 else 0
    return (
        f'<path class="door" d="M {sx:.0f} {sy:.0f} A {w:.0f} {w:.0f} 0 0 {sweep} '
        f'{ex:.0f} {ey:.0f}"/>'
        f'<line class="leaf" x1="{hx:.0f}" y1="{hy:.0f}" x2="{ex:.0f}" y2="{ey:.0f}"/>'
    )


def wall(x1, y1, x2, y2, doors=(), cls="part", t=None):
    """Partition with openings. doors = [(offset_from_start, width, swing)];
    swing +1/-1 picks the side the leaf opens to, 0 = plain opening."""
    t = t or (PART if cls == "part" else WALL)
    horiz = y1 == y2
    length = (x2 - x1) if horiz else (y2 - y1)
    out, cursor = [], 0.0
    for off, dw, sw in sorted(doors):
        if off > cursor:
            out.append(_seg(x1, y1, cursor, off, horiz, t, cls))
        if sw:
            if horiz:
                out.append(door(x1 + off, y1, dw, "h", "a", sw))
            else:
                out.append(door(x1, y1 + off, dw, "v", "a", sw))
        cursor = off + dw
    if cursor < length:
        out.append(_seg(x1, y1, cursor, length, horiz, t, cls))
    return "".join(out)


def _seg(x1, y1, a, b, horiz, t, cls):
    if horiz:
        return (f'<rect class="{cls}" x="{x1 + a:.0f}" y="{y1 - t / 2:.0f}" '
                f'width="{b - a:.0f}" height="{t:.0f}"/>')
    return (f'<rect class="{cls}" x="{x1 - t / 2:.0f}" y="{y1 + a:.0f}" '
            f'width="{t:.0f}" height="{b - a:.0f}"/>')


def room(x, y, w, h, name, area=None, tone="room", sub=None, rot=0, at=None, fs=None):
    """Room fill + centred label block, type auto-fitted to the room."""
    cx, cy = at if at else (x + w / 2, y + h / 2)
    g = [f'<rect class="{tone}" x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}"/>']
    if not name:
        return "".join(g)

    # label runs across the room's short axis when rotated
    span = (h if rot else w) - 340
    # sized for the widest likely fallback face, not for Arial Narrow
    fs = fs or max(140, min(285, span / (max(len(name), 1) * 0.86)))
    tf = f' transform="rotate({rot} {cx:.0f} {cy:.0f})"' if rot else ""
    dy = -fs * 0.2 if (area or sub) else fs * 0.35
    g.append(f'<g{tf}><text class="rlabel" x="{cx:.0f}" y="{cy + dy:.0f}" '
             f'font-size="{fs:.0f}" letter-spacing="{fs * 0.12:.0f}">{esc(name)}</text>')
    if area:
        g.append(f'<text class="rarea" x="{cx:.0f}" y="{cy + fs * 0.2 + 210:.0f}">{esc(area)}</text>')
    if sub:
        g.append(f'<text class="rsub" x="{cx:.0f}" y="{cy + fs * 0.2 + 440:.0f}">{esc(sub)}</text>')
    g.append("</g>")
    return "".join(g)


def desks(x, y, cols, rows=2, dw=1200, dd=700):
    """Back-to-back bench, long axis vertical. cols = desks per side.
    Footprint is (rows*dd) wide by (cols*dw) deep; chairs sit left and right."""
    bw, bh = rows * dd, cols * dw
    g = [f'<rect class="furn" x="{x:.0f}" y="{y:.0f}" width="{bw:.0f}" height="{bh:.0f}"/>']
    for c in range(1, cols):
        g.append(f'<line class="furnl" x1="{x:.0f}" y1="{y + c * dw:.0f}" '
                 f'x2="{x + bw:.0f}" y2="{y + c * dw:.0f}"/>')
    if rows > 1:
        g.append(f'<line class="furnl" x1="{x + dd:.0f}" y1="{y:.0f}" '
                 f'x2="{x + dd:.0f}" y2="{y + bh:.0f}"/>')
    for c in range(cols):
        ccy = y + c * dw + dw / 2
        g.append(chair(x - 300, ccy, 90))
        if rows > 1:
            g.append(chair(x + bw + 300, ccy, 270))
    return "".join(g)


def chair(cx, cy, rot=0):
    return (f'<rect class="chair" x="{cx - 240:.0f}" y="{cy - 210:.0f}" width="480" '
            f'height="420" rx="90" transform="rotate({rot} {cx:.0f} {cy:.0f})"/>')


def table(x, y, w, h, per_long, ends=0):
    """Meeting table with chairs on both long sides (+ optional end chairs)."""
    g = [f'<rect class="furn" x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="60"/>']
    horiz = w >= h
    for i in range(per_long):
        if horiz:
            cx = x + w * (i + 0.5) / per_long
            g.append(chair(cx, y - 380, 0))
            g.append(chair(cx, y + h + 380, 180))
        else:
            cy = y + h * (i + 0.5) / per_long
            g.append(chair(x - 380, cy, 90))
            g.append(chair(x + w + 380, cy, 270))
    for i in range(ends):
        if horiz:
            g.append(chair(x - 380 if i == 0 else x + w + 380, y + h / 2, 90 if i == 0 else 270))
        else:
            g.append(chair(x + w / 2, y - 380 if i == 0 else y + h + 380, 0 if i == 0 else 180))
    return "".join(g)


def cabin_kit(x, y, w, h):
    """Single-person cabin: desk against the blind wall, occupant chair, and two
    visitor chairs tucked into the bottom corners clear of the room label."""
    dw, dd = min(1500, w - 500), 700
    dx, dy = x + (w - dw) / 2, y + 350
    return "".join([
        f'<rect class="furn" x="{dx:.0f}" y="{dy:.0f}" width="{dw:.0f}" height="{dd:.0f}"/>',
        chair(dx + dw / 2, dy - 270, 180),
        chair(x + 470, y + h - 450, 0),
        chair(x + w - 470, y + h - 450, 0),
    ])


def counter(x, y, w, h):
    return f'<rect class="furn" x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}"/>'


def shelves(x, y, w, h, along="h"):
    g = []
    if along == "h":
        g.append(counter(x, y, w, 450))
        g.append(counter(x, y + h - 450, w, 450))
    else:
        g.append(counter(x, y, 450, h))
        g.append(counter(x + w - 450, y, 450, h))
    return "".join(g)


def dim(x1, y1, x2, y2, text, off=0, flip=False):
    """Dimension line with architectural tick marks."""
    horiz = y1 == y2
    if horiz:
        y = y1 + off
        g = [f'<line class="dim" x1="{x1:.0f}" y1="{y:.0f}" x2="{x2:.0f}" y2="{y:.0f}"/>',
             f'<line class="ext" x1="{x1:.0f}" y1="{y1:.0f}" x2="{x1:.0f}" y2="{y + (90 if off > 0 else -90):.0f}"/>',
             f'<line class="ext" x1="{x2:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y + (90 if off > 0 else -90):.0f}"/>']
        for xt in (x1, x2):
            g.append(f'<line class="tick" x1="{xt - 90:.0f}" y1="{y + 90:.0f}" '
                     f'x2="{xt + 90:.0f}" y2="{y - 90:.0f}"/>')
        g.append(f'<text class="dtext" x="{(x1 + x2) / 2:.0f}" y="{y - 130:.0f}">{esc(text)}</text>')
    else:
        x = x1 + off
        g = [f'<line class="dim" x1="{x:.0f}" y1="{y1:.0f}" x2="{x:.0f}" y2="{y2:.0f}"/>',
             f'<line class="ext" x1="{x1:.0f}" y1="{y1:.0f}" x2="{x + (90 if off > 0 else -90):.0f}" y2="{y1:.0f}"/>',
             f'<line class="ext" x1="{x1:.0f}" y1="{y2:.0f}" x2="{x + (90 if off > 0 else -90):.0f}" y2="{y2:.0f}"/>']
        for yt in (y1, y2):
            g.append(f'<line class="tick" x1="{x - 90:.0f}" y1="{yt + 90:.0f}" '
                     f'x2="{x + 90:.0f}" y2="{yt - 90:.0f}"/>')
        cy = (y1 + y2) / 2
        g.append(f'<text class="dtext" x="{x - 130:.0f}" y="{cy:.0f}" '
                 f'transform="rotate(-90 {x - 130:.0f} {cy:.0f})">{esc(text)}</text>')
    return "".join(g)


# ------------------------------------------------------- fixed context -----
def shell():
    """Everything common: outer walls, retained services, balcony + WCs."""
    g = []

    # --- no-change zone: washrooms + balcony, drawn as retained context
    g.append('<g class="fixed">')
    g.append('<rect class="fixzone" x="-1900" y="300" width="1900" height="6700"/>')
    g.append('<path class="fixzone" d="M -1900 7150 L 1000 7150 L 1000 10150 '
             'L -400 10150 L -1900 8900 Z"/>')
    g.append(f'<rect class="fixwall" x="-1990" y="210" width="1990" height="90"/>')
    g.append(f'<rect class="fixwall" x="-1990" y="300" width="90" height="6700"/>')
    g.append(f'<rect class="fixwall" x="-1990" y="3150" width="1990" height="90"/>')
    g.append(f'<rect class="fixwall" x="-1990" y="6910" width="1990" height="90"/>')
    g.append('<text class="fixlabel" x="-950" y="1650" transform="rotate(-90 -950 1650)">WASHROOM</text>')
    g.append('<text class="fixlabel" x="-950" y="5150" transform="rotate(-90 -950 5150)">WASHROOM</text>')
    g.append('<text class="fixlabel" x="-500" y="9050" transform="rotate(-90 -500 9050)">BALCONY</text>')
    g.append('<text class="fixnote" x="-2480" y="3600" '
             'transform="rotate(-90 -2480 3600)">EXISTING — NO CHANGE</text>')
    g.append("</g>")

    # --- alterable floor plate
    g.append(f'<path class="plate" d="M 0 0 L {W} 0 L {W} {D} L {NOTCH_W} {D} '
             f'L {NOTCH_W} {NOTCH_Y} L 0 {NOTCH_Y} Z"/>')

    # --- external walls (poche), broken at entry + washroom access
    g.append(wall(0, 0, W, 0, cls="ext-wall", t=WALL))
    g.append(wall(W, 0, W, D, doors=[(ENTRY[0], ENTRY[1] - ENTRY[0], -1)],
                  cls="ext-wall", t=WALL))
    g.append(wall(NOTCH_W, D, W, D, cls="ext-wall", t=WALL))
    g.append(wall(NOTCH_W, NOTCH_Y, NOTCH_W, D, cls="ext-wall", t=WALL))
    g.append(wall(0, NOTCH_Y, NOTCH_W, NOTCH_Y, cls="ext-wall", t=WALL))
    g.append(wall(0, 0, 0, NOTCH_Y,
                  doors=[(WC_ACCESS[0], WC_ACCESS[1] - WC_ACCESS[0], 0)],
                  cls="ext-wall", t=WALL))

    # --- annotations that never move
    g.append(f'<text class="anno" x="{W + 420}" y="{(ENTRY[0] + ENTRY[1]) / 2:.0f}" '
             f'transform="rotate(90 {W + 420} {(ENTRY[0] + ENTRY[1]) / 2:.0f})">MAIN ENTRY</text>')
    wcy = (WC_ACCESS[0] + WC_ACCESS[1]) / 2
    g.append(f'<text class="anno" x="380" y="{wcy:.0f}" '
             f'transform="rotate(-90 380 {wcy:.0f})">TO WC</text>')

    # --- overall dimensions
    g.append(dim(0, 0, W, 0, "12100", off=-780))
    g.append(dim(W, 0, W, D, "10150", off=1180))
    return "".join(g)


def services():
    """Retained shafts and the duct - drawn late so room fills cannot bury them."""
    g = []
    for (sx, sy, sw, sh) in (SHAFT_LEFT, SHAFT_BOT_A, SHAFT_BOT_B):
        g.append(f'<rect class="shaft" x="{sx}" y="{sy}" width="{sw}" height="{sh}"/>')
        g.append(f'<line class="shaftx" x1="{sx}" y1="{sy}" x2="{sx + sw}" y2="{sy + sh}"/>')
        g.append(f'<line class="shaftx" x1="{sx + sw}" y1="{sy}" x2="{sx}" y2="{sy + sh}"/>')
    g.append('<rect class="shaft" x="0" y="-650" width="1250" height="650"/>')
    g.append('<line class="shaftx" x1="0" y1="-650" x2="1250" y2="0"/>')
    g.append('<line class="shaftx" x1="1250" y1="-650" x2="0" y2="0"/>')
    g.append('<text class="fixnote" x="625" y="-230">DUCT</text>')
    return "".join(g)


def glazing(faces):
    """Second line inboard of the wall marks an assumed glazed face."""
    g = []
    for (x1, y1, x2, y2) in faces:
        g.append(f'<line class="glaze" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>')
    return "".join(g)


# ------------------------------------------------------------- option A ----
def option_a():
    g = [shell()]
    glz = ([(1140, 9930, W - 60, 9930), (170, 2700, 170, NOTCH_Y - 60)])

    top = 2500
    cab = [1250, 3300, 5350, 7400, 9450]
    g.append(room(0, 0, 1250, top, "PRINT", "3.1", tone="serv", rot=-90,
                  at=(820, top / 2)))
    for i, x0 in enumerate(cab[:-1]):
        n = 4 - i
        g.append(room(x0, 0, cab[i + 1] - x0, top, f"CABIN {n}", "5.1",
                  at=((x0 + cab[i + 1]) / 2, top * 0.56)))
        g.append(cabin_kit(x0, 0, cab[i + 1] - x0, top))
    g.append(room(9450, 0, W - 9450, top, "STORE", "6.6", tone="serv"))
    g.append(shelves(9600, 200, W - 9600 - 150, top - 400, "h"))

    bot = 7150
    g.append(room(1000, bot, 7500, D - bot, "CONFERENCE", "22.5 m²", sub="14 SEATS"))
    g.append(table(2050, 7950, 5400, 1400, 6, 2))
    g.append(room(8500, bot, 1600, D - bot, "PANTRY", "4.8", tone="serv", rot=-90))
    g.append(counter(8650, 7350, 1300, 600))
    g.append(room(10100, bot, W - 10100, D - bot, "RECEPTION", "6.0", tone="serv"))
    g.append(counter(10300, 8250, 1600, 700))
    g.append(chair(11100, 7850, 180))

    g.append(room(0, top, W, bot - top, "", tone="open"))
    g.append(room(0, top, W, bot - top, "OPEN WORKSPACE · 18 DESKS",
                  tone="none", at=(5400, 2980), fs=230))
    for bx in (1200, 4400, 7600):
        g.append(desks(bx, 3350, 3))
    g.append(f'<rect class="furn" x="10250" y="4100" width="1600" height="2100" rx="120"/>')
    g.append('<text class="fnote" x="11050" y="5220">LOUNGE</text>')

    # partitions
    g.append(wall(0, top, W, top, doors=[(2100, 900, -1), (4150, 900, -1),
                                         (6200, 900, -1), (8250, 900, -1),
                                         (10300, 1000, -1)]))
    for x0 in cab[1:]:
        g.append(wall(x0, 0, x0, top))
    g.append(wall(1250, 0, 1250, top))
    g.append(wall(1000, bot, W, bot, doors=[(5900, 1000, -1), (7900, 900, -1), (9600, 1200, 0)]))
    g.append(wall(8500, bot, 8500, D))
    g.append(wall(10100, bot, 10100, D))

    g.append(services())
    g.append(glazing(glz))
    g.append(dim(1000, D, 8500, D, "7500", off=780))
    g.append(dim(1250, 0, 3300, 0, "2050", off=-330))
    return "".join(g)


# ------------------------------------------------------------- option B ----
def option_b():
    g = [shell()]
    glz = ([(1140, 9930, W - 60, 9930), (170, 2700, 170, NOTCH_Y - 60)])

    top = 2500
    cab = [1250, 3300, 5350, 7400, 9450]
    g.append(room(0, 0, 1250, top, "PRINT", "3.1", tone="serv", rot=-90,
                  at=(820, top / 2)))
    for i, x0 in enumerate(cab[:-1]):
        n = 4 - i
        g.append(room(x0, 0, cab[i + 1] - x0, top, f"CABIN {n}", "5.1",
                  at=((x0 + cab[i + 1]) / 2, top * 0.56)))
        g.append(cabin_kit(x0, 0, cab[i + 1] - x0, top))
    g.append(room(9450, 0, W - 9450, top, "STORE", "6.6", tone="serv"))
    g.append(shelves(9600, 200, W - 9600 - 150, top - 400, "h"))

    conf_x, conf_y = 8300, 2500
    g.append(room(conf_x, conf_y, W - conf_x, 7150 - conf_y, "CONFERENCE",
                  "17.7 m²", sub="12 SEATS"))
    g.append(table(9550, 3400, 1300, 3000, 5, 2))

    bot = 7150
    g.append(room(8300, bot, 1800, D - bot, "PANTRY", "5.4", tone="serv", rot=-90))
    g.append(counter(8450, 7350, 1500, 600))
    g.append(room(10100, bot, W - 10100, D - bot, "RECEPTION", "6.0", tone="serv"))
    g.append(counter(10300, 8250, 1600, 700))
    g.append(chair(11100, 7850, 180))

    g.append(room(0, top, conf_x, bot - top, "", tone="open"))
    g.append(room(0, top, conf_x, bot - top, "OPEN WORKSPACE · 20 DESKS",
                  tone="none", at=(4100, 2980), fs=230))
    g.append(room(1000, bot, 7300, D - bot, "", tone="open"))
    for bx in (1200, 4400):
        g.append(desks(bx, 3350, 3))
    for bx in (1600, 4800):
        g.append(desks(bx, 7500, 2))
    g.append(f'<rect class="furn" x="6700" y="7500" width="1400" height="2400" rx="120"/>')
    g.append('<text class="fnote" x="7400" y="8770">BREAKOUT</text>')

    g.append(wall(0, top, conf_x, top, doors=[(2100, 900, -1), (4150, 900, -1),
                                              (6200, 900, -1), (8250, 900, -1)]))
    g.append(wall(conf_x, top, W, top, doors=[(700, 1000, 0)]))
    for x0 in cab[1:]:
        g.append(wall(x0, 0, x0, top))
    g.append(wall(1250, 0, 1250, top))
    g.append(wall(conf_x, top, conf_x, bot, doors=[(3100, 1000, -1)]))
    g.append(wall(8300, bot, W, bot, doors=[(600, 900, -1), (2200, 1200, 0)]))
    g.append(wall(8300, bot, 8300, D))
    g.append(wall(10100, bot, 10100, D))

    g.append(services())
    g.append(glazing(glz))
    g.append(dim(conf_x, 0, W, 0, "3800", off=-330))
    g.append(dim(1000, D, conf_x, D, "7300", off=780))
    g.append(f'<text class="anno" x="4650" y="{D + 1500}">SOUTH GLAZED FACE &#8212; OPEN PLAN</text>')
    return "".join(g)


# ------------------------------------------------------------- option C ----
def option_c():
    g = [shell()]
    glz = ([(1140, 9930, W - 60, 9930), (170, 5150, 170, NOTCH_Y - 60)])

    ntop = 3200
    g.append(room(0, 0, 1250, ntop, "PRINT", "4.0", tone="serv", rot=-90,
                  at=(820, ntop / 2)))
    g.append(room(1250, 0, 5500, ntop, "CONFERENCE", "17.6 m²", sub="12 SEATS"))
    g.append(table(2550, 900, 2900, 1400, 5, 2))
    g.append(room(6750, 0, 2750, ntop, "CABIN 4", "8.8", sub="DIRECTOR",
                  at=(8125, ntop * 0.52)))
    g.append(cabin_kit(6750, 0, 2750, ntop))

    ex = 9500
    g.append(room(ex, 0, W - ex, 2500, "CABIN 1", "6.5",
                  at=((ex + W) / 2, 0 + 1400)))
    g.append(cabin_kit(ex, 0, W - ex, 2500))
    g.append(room(ex, 2500, W - ex, 2500, "CABIN 2", "6.5",
                  at=((ex + W) / 2, 2500 + 1400)))
    g.append(cabin_kit(ex, 2500, W - ex, 2500))
    g.append(room(ex, 5000, W - ex, 2500, "CABIN 3", "6.5",
                  at=((ex + W) / 2, 5000 + 1400)))
    g.append(cabin_kit(ex, 5000, W - ex, 2500))
    g.append(room(ex, 7500, W - ex, D - 7500, "RECEPTION", "6.9", tone="serv"))
    g.append(counter(9750, 8500, 1600, 700))
    g.append(chair(10550, 8100, 180))

    g.append(room(0, ntop, ex, D - ntop, "", tone="open"))
    g.append(room(0, ntop, 1900, 1800, "STORE", "3.4", tone="serv"))
    g.append(shelves(100, ntop + 150, 1700, 1500, "h"))
    g.append(room(7500, 8000, 2000, D - 8000, "PANTRY", "4.3", tone="serv"))
    g.append(counter(7650, 8150, 1700, 600))

    g.append(room(0, ntop, ex, D - ntop, "OPEN WORKSPACE · 20 DESKS",
                  tone="none", at=(4400, 3470), fs=210))
    for bx in (2200, 5300):
        g.append(desks(bx, 3600, 3))
    for bx in (1600, 4800):
        g.append(desks(bx, 7450, 2))
    g.append(table(7500, 5250, 1100, 900, 2))
    g.append('<text class="fnote" x="8050" y="6500">INFORMAL</text>')

    g.append(wall(0, ntop, ex, ntop, doors=[(2900, 1000, -1), (7300, 900, -1)]))
    g.append(wall(1250, 0, 1250, ntop))
    g.append(wall(6750, 0, 6750, ntop))
    g.append(wall(ex, 0, ex, D, doors=[(1300, 900, -1), (3800, 900, -1),
                                       (6300, 900, -1), (8000, 1300, 0)]))
    g.append(wall(ex, 2500, W, 2500))
    g.append(wall(ex, 5000, W, 5000))
    g.append(wall(ex, 7500, W, 7500))
    g.append(wall(1900, ntop, 1900, ntop + 1800, doors=[(700, 900, 1)]))
    g.append(wall(0, ntop + 1800, 1900, ntop + 1800))
    g.append(wall(7500, 8000, 7500, D, doors=[(500, 900, 1)]))
    g.append(wall(7500, 8000, ex, 8000))

    g.append(services())
    g.append(glazing(glz))
    g.append(dim(1250, 0, 6750, 0, "5500", off=-330))
    g.append(dim(ex, 0, W, 0, "2600", off=-330))
    return "".join(g)


# ------------------------------------------------------------------ page ---
VB = "-3100 -1450 16400 12900"


def svg(body, label):
    return (f'<svg class="plan" viewBox="{VB}" role="img" '
            f'aria-label="{esc(label)}" xmlns="http://www.w3.org/2000/svg">'
            f'{body}</svg>')


if __name__ == "__main__":
    import json
    out = {
        "a": svg(option_a(), "Option A floor plan: cabins along the north wall, "
                             "conference room on the south glazed face."),
        "b": svg(option_b(), "Option B floor plan: conference room moved to the "
                             "east internal wall, open plan on the glazed faces."),
        "c": svg(option_c(), "Option C floor plan: cabins stacked along the east "
                             "wall, conference room on the north wall."),
    }
    with open("/home/user/Demo/layouts/plans.json", "w") as f:
        json.dump(out, f)
    for k, v in out.items():
        print(k, len(v), "chars")
