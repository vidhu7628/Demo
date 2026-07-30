#!/usr/bin/env python3
"""Draw the final maximum-capacity layout as a print-ready sheet."""

import math
import final_max as F

W, D, NORTH, XE = F.W, F.D, F.NORTH, F.XE
DW, DD, SEAT = F.DW, F.DD, F.SEAT
WALLT, PARTT = 115, 90


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# ----------------------------------------------------------- primitives ----
def rect(x, y, w, h, cls):
    return f'<rect class="{cls}" x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}"/>'


def seg(x1, y1, x2, y2, cls="part", t=None):
    t = t or (WALLT if cls == "ext-wall" else PARTT)
    if y1 == y2:
        return rect(min(x1, x2), y1 - t / 2, abs(x2 - x1), t, cls)
    return rect(x1 - t / 2, min(y1, y2), t, abs(y2 - y1), cls)


def wall(x1, y1, x2, y2, doors=(), cls="part"):
    """Wall broken at each opening. doors = [(a, b, swing)] along the wall."""
    out, cur = [], None
    horiz = y1 == y2
    lo, hi = (min(x1, x2), max(x1, x2)) if horiz else (min(y1, y2), max(y1, y2))
    cur = lo
    for a, b, sw in sorted(doors):
        if a > cur:
            out.append(seg(cur, y1, a, y2, cls) if horiz else seg(x1, cur, x2, a, cls))
        if sw:
            out.append(door(a, b, y1 if horiz else x1, "h" if horiz else "v", sw))
        cur = b
    if cur < hi:
        out.append(seg(cur, y1, hi, y2, cls) if horiz else seg(x1, cur, x2, hi, cls))
    return "".join(out)


def door(a, b, pos, axis, swing, hinge="hi"):
    """750 leaf shown 90 deg open plus its arc. swing +1 = toward +y / +x."""
    w = b - a
    h = b if hinge == "hi" else a
    f = a if hinge == "hi" else b
    if axis == "h":
        hx, hy = h, pos
        tx, ty = h, pos + swing * w
        fx, fy = f, pos
    else:
        hx, hy = pos, h
        tx, ty = pos + swing * w, h
        fx, fy = pos, f
    a0 = math.degrees(math.atan2(ty - hy, tx - hx))
    a1 = math.degrees(math.atan2(fy - hy, fx - hx))
    sweep = 1 if (a1 - a0) % 360 < 180 else 0
    return (f'<path class="door" d="M {tx:.0f} {ty:.0f} A {w:.0f} {w:.0f} 0 0 {sweep} '
            f'{fx:.0f} {fy:.0f}"/>'
            f'<line class="leaf" x1="{hx:.0f}" y1="{hy:.0f}" x2="{tx:.0f}" y2="{ty:.0f}"/>')


def chair(cx, cy, rot=0):
    return (f'<rect class="chair" x="{cx-240:.0f}" y="{cy-210:.0f}" width="480" '
            f'height="420" rx="90" transform="rotate({rot} {cx:.0f} {cy:.0f})"/>')


def label(cx, cy, name, area=None, sub=None, rot=0, fs=None, span=None):
    span = span or 3000
    fs = fs or max(150, min(280, (span - 340) / (max(len(name), 1) * 0.86)))
    tf = f' transform="rotate({rot} {cx:.0f} {cy:.0f})"' if rot else ""
    g = [f'<g{tf}><text class="rlabel" x="{cx:.0f}" y="{cy - fs*0.2:.0f}" '
         f'font-size="{fs:.0f}" letter-spacing="{fs*0.11:.0f}">{esc(name)}</text>']
    if area:
        g.append(f'<text class="rarea" x="{cx:.0f}" y="{cy + fs*0.2 + 210:.0f}">{esc(area)}</text>')
    if sub:
        g.append(f'<text class="rsub" x="{cx:.0f}" y="{cy + fs*0.2 + 440:.0f}">{esc(sub)}</text>')
    return "".join(g) + "</g>"


def dim(x1, y1, x2, y2, text, off=0):
    horiz = y1 == y2
    g = []
    if horiz:
        y = y1 + off
        g.append(f'<line class="dim" x1="{x1}" y1="{y}" x2="{x2}" y2="{y}"/>')
        for xt in (x1, x2):
            g.append(f'<line class="ext" x1="{xt}" y1="{y1}" x2="{xt}" y2="{y+(80 if off>0 else -80)}"/>')
            g.append(f'<line class="tick" x1="{xt-85}" y1="{y+85}" x2="{xt+85}" y2="{y-85}"/>')
        g.append(f'<text class="dtext" x="{(x1+x2)/2:.0f}" y="{y-125:.0f}">{esc(text)}</text>')
    else:
        x = x1 + off
        g.append(f'<line class="dim" x1="{x}" y1="{y1}" x2="{x}" y2="{y2}"/>')
        for yt in (y1, y2):
            g.append(f'<line class="ext" x1="{x1}" y1="{yt}" x2="{x+(80 if off>0 else -80)}" y2="{yt}"/>')
            g.append(f'<line class="tick" x1="{x-85}" y1="{yt+85}" x2="{x+85}" y2="{yt-85}"/>')
        cy = (y1 + y2) / 2
        g.append(f'<text class="dtext" x="{x-125:.0f}" y="{cy:.0f}" '
                 f'transform="rotate(-90 {x-125:.0f} {cy:.0f})">{esc(text)}</text>')
    return "".join(g)


# ------------------------------------------------------------- the plan ----
def plan():
    g = []

    # ---- retained context: washrooms, balcony, duct
    g.append('<g class="fixed">')
    g.append(rect(-1790, 0, 1790, 7856, "fixzone"))
    g.append('<path class="fixzone" d="M -1790 7856 L 491 10512 L -1790 10512 Z"/>')
    g.append(rect(-1880, -90, 1880, 90, "fixwall"))
    g.append(rect(-1880, 0, 90, 7900, "fixwall"))
    g.append(rect(-1880, 3860, 1880, 90, "fixwall"))
    g.append('<text class="fixlabel" x="-950" y="1900" transform="rotate(-90 -950 1900)">WASHROOM</text>')
    g.append('<text class="fixlabel" x="-950" y="5900" transform="rotate(-90 -950 5900)">WASHROOM</text>')
    g.append('<text class="fixlabel" x="-1000" y="9450" transform="rotate(-90 -1000 9450)">BALCONY</text>')
    g.append('<text class="fixnote" x="-2560" y="4000" transform="rotate(-90 -2560 4000)">EXISTING — NO CHANGE</text>')
    g.append("</g>")

    # ---- floor plate
    g.append(f'<path class="plate" d="M 0 0 L {W} 0 L {W} {D} L 301 {D} L 0 9940 Z"/>')

    # ---- walkways, shaded
    g.append(rect(0, NORTH, F.W_WALK, D - NORTH - 351, "walk"))
    g.append(rect(0, NORTH, XE, F.N_AISLE, "walk"))
    g.append(rect(F.ROW_X1, NORTH, F.E_AISLE, D - NORTH, "walk"))

    # ---- north band: existing partitions reused
    for x0, x1, name in F.BAYS:
        tone = "serv" if name in ("PRINT", "STORE") else "room"
        g.append(rect(x0, 0, x1 - x0, NORTH, tone))
    g.append(label(660, NORTH * 0.52, "PRINT", "3.1", rot=-90, span=NORTH))
    for x0, x1, name in F.BAYS[1:]:
        dx, dy = x0 + (x1 - x0 - 1400) / 2, 300
        g.append(rect(dx, dy, 1400, 700, "furn"))
        g.append(chair(dx + 700, dy + 960, 0))
        g.append(chair(x0 + 430, NORTH - 430, 180))
        g.append(chair(x1 - 430, NORTH - 430, 180))
        g.append(label((x0 + x1) / 2, 1750, name, span=x1 - x0))
    # ---- east strip
    g.append(rect(XE, 0, W - XE, 5800, "room"))
    g.append(label((XE + W) / 2, 5330, "MEETING", "17.1 m² · 12 SEATS", span=W - XE))
    g.append(rect(XE + 872, 700, 1200, 4200, "furn"))
    for i in range(6):            # 6 a side at 700 centres = 12 places
        cy = 700 + 4200 * (i + .5) / 6
        g.append(chair(XE + 492, cy, 90)); g.append(chair(XE + 2452, cy, 270))

    g.append(rect(XE, 5800, W - XE, 1700, "serv"))
    g.append(label((XE + W) / 2, 6900, "STORE", "5.0", span=W - XE))
    g.append(rect(XE + 170, 5950, 2280, 420, "furn"))

    g.append(rect(XE, 7500, W - XE, 900, "serv"))
    g.append(rect(XE + 170, 7590, 2280, 260, "furn"))
    g.append(label((XE + W) / 2, 8150, "PANTRY", span=W - XE, fs=195))

    g.append(rect(XE, 8400, W - XE, D - 8400, "serv"))
    g.append(label((XE + W) / 2, 8990, "RECEPTION", "5.6", span=W - XE, fs=225))
    g.append(rect(XE + 420, 9520, 2100, 620, "furn"))
    g.append(chair(XE + 1470, 9270, 180))

    # ---- open plan
    for r in F.ROWS:
        n = int((r["x1"] - r["x0"]) // DW)
        g.append(rect(r["x0"], r["y"], n * DW, r["h"], "furn"))
        for c in range(1, n):
            x = r["x0"] + c * DW
            g.append(f'<line class="furnl" x1="{x}" y1="{r["y"]}" x2="{x}" y2="{r["y"]+r["h"]}"/>')
        if r["kind"] == "double":
            g.append(f'<line class="furnl" x1="{r["x0"]}" y1="{r["y"]+DD}" '
                     f'x2="{r["x0"]+n*DW}" y2="{r["y"]+DD}"/>')
        for c in range(n):
            cx = r["x0"] + c * DW + DW / 2
            g.append(chair(cx, r["y"] - 300, 0))
            if r["kind"] == "double":
                g.append(chair(cx, r["y"] + r["h"] + 300, 180))

    # ---- partitions and doors
    g.append(wall(0, NORTH, XE, NORTH, doors=[(a, b, -1) for a, b in F.CAB_DOORS]))
    for x0, x1, _ in F.BAYS[1:]:
        g.append(seg(x0, 0, x0, NORTH))
    g.append(wall(XE, 0, XE, D, doors=[(a, b, +1) for _, a, b in F.EAST_DOORS]))
    for yy in (5800, 7500, 8400):
        g.append(seg(XE, yy, W, yy))

    # ---- shell walls, with the fixed openings
    g.append(seg(0, 0, W, 0, "ext-wall"))
    g.append(wall(W, 0, W, D, doors=[(F.ENTRY_Y[0], F.ENTRY_Y[1], +1)], cls="ext-wall"))
    g.append(seg(301, D, W, D, "ext-wall"))
    g.append(wall(0, 0, 0, 9940,
                  doors=[(F.WC1_Y[0], F.WC1_Y[1], -1), (F.WC2_Y[0], F.WC2_Y[1], -1)],
                  cls="ext-wall"))
    g.append(f'<line class="ext-chamfer" x1="0" y1="9940" x2="301" y2="{D}"/>')

    # ---- retained services
    for (sx, sy, sw, sh) in (F.SHAFT_S1, F.SHAFT_S2, F.SHAFT_W):
        sh2 = min(sh, D - sy) if sy + sh > D else sh
        g.append(rect(sx, sy, sw, sh2, "shaft"))
        g.append(f'<line class="shaftx" x1="{sx}" y1="{sy}" x2="{sx+sw}" y2="{sy+sh2}"/>')
        g.append(f'<line class="shaftx" x1="{sx+sw}" y1="{sy}" x2="{sx}" y2="{sy+sh2}"/>')
    g.append(rect(-1715, -700, 1494, 700, "shaft"))
    g.append('<line class="shaftx" x1="-1715" y1="-700" x2="-221" y2="0"/>')
    g.append('<line class="shaftx" x1="-221" y1="-700" x2="-1715" y2="0"/>')
    g.append('<text class="fixnote" x="-968" y="-280">DUCT</text>')

    # ---- walkway callouts
    g.append(f'<text class="walk-t" x="550" y="5600" transform="rotate(-90 550 5600)">WEST WALKWAY 1000</text>')
    g.append(f'<text class="walk-t" x="4300" y="3110">NORTH AISLE 1000 — SERVES ALL FOUR CABINS</text>')
    g.append(f'<text class="walk-t" x="9250" y="5600" transform="rotate(-90 9250 5600)">EAST AISLE 900</text>')
    g.append(f'<text class="anno" x="{W+430}" y="9530" transform="rotate(90 {W+430} 9530)">MAIN ENTRY</text>')
    g.append('<text class="anno" x="-330" y="3067" transform="rotate(-90 -330 3067)">WC</text>')
    g.append('<text class="anno" x="-330" y="6890" transform="rotate(-90 -330 6890)">WC</text>')

    # ---- dimensions
    g.append(dim(0, 0, W, 0, str(W), off=-900))
    g.append(dim(W, 0, W, D, str(D), off=1250))
    g.append(dim(F.ROW_X0, D, F.ROW_X1, D, "7475 BENCH RUN — 7 DESKS PER SIDE", off=800))
    g.append(dim(XE, 0, W, 0, str(W - XE), off=-380))
    return "".join(g)


VB = "-3600 -2000 17600 14000"

if __name__ == "__main__":
    issues = F.validate()
    assert not issues, issues
    open("/home/user/Demo/layouts/final_plan.svg", "w").write(
        f'<svg viewBox="{VB}" xmlns="http://www.w3.org/2000/svg">{plan()}</svg>')
    print(f"{F.N_DESKS} workstations, {len(issues)} clashes")
