#!/usr/bin/env python3
"""Door audit drawn straight from HYD_NEW_OFFICE_LAYOUT2F.dwg.

Renders the surveyed linework and annotates every door with its opening
width, position and swing direction, in a frame referenced to the
north-west inside corner of the alterable area.
"""

import re
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle
import ezdxf
from ezdxf import bbox

DXF = "/tmp/claude-0/-home-user-Demo/1b2c0abe-0c72-5053-9e27-439548a96b06/scratchpad/office_clean.dxf"

# inside faces of the alterable area, measured off the drawing
X0, Y0 = -6174.0, 3789.0          # north-west inside corner -> plan origin
XE, YS = 6145.0, -6502.0
WID, DEP = XE - X0, Y0 - YS

INK, WALL, FURN, FIX = "#1A1D22", "#23272E", "#8A9099", "#A9AEB4"
ACC, OK, WARN = "#C4381F", "#3F7A52", "#A8722A"

# id, label, wall text, wall axis+pos, opening, hinge end, swing dir, note, colour
#   axis 'h' = door sits in a horizontal wall at y=pos, opening measured in x
#   axis 'v' = door sits in a vertical wall at x=pos, opening measured in y
#   hinge 'lo'/'hi' = which end of the opening the leaf is hinged on
#   swing +1 = toward increasing y (h) / increasing x (v)
DOORS = [
    ("D1",  "Store",       "north band, y 2526", "h", 2526, (9319, 10069), "hi", -1, "into store (N)",     OK),
    ("D2",  "Cabin 4",     "hall wall, y 2526",  "h", 2526, (2451, 3201),  "hi", +1, "OUT to hall (S)",    WARN),
    ("D3",  "Cabin 3",     "hall wall, y 2526",  "h", 2526, (4477, 5227),  "hi", +1, "OUT to hall (S)",    WARN),
    ("D4",  "Cabin 2",     "hall wall, y 2526",  "h", 2526, (6502, 7252),  "hi", +1, "OUT to hall (S)",    WARN),
    ("D5",  "Cabin 1",     "hall wall, y 2526",  "h", 2526, (8528, 9278),  "hi", +1, "OUT to hall (S)",    WARN),
    ("D6",  "Washroom 1",  "west wall, x 0",     "v", 0,    (2692, 3442),  "hi", -1, "into WC (W)",        OK),
    ("D7",  "Washroom 2",  "west wall, x 0",     "v", 0,    (6515, 7265),  "hi", -1, "into WC (W)",        OK),
    ("D8",  "Conference",  "north wall, y 7291", "h", 7291, (7742, 8492),  "hi", -1, "OUT to hall (N)",    WARN),
    ("D9",  "Reception",   "west wall, x 10095", "v", 10095,(7291, 8041),  "hi", +1, "into reception (E)", OK),
    ("D10", "MAIN ENTRY",  "east wall, x 12319", "v", 12319,(9154, 9903),  "lo", +1, "outward (E)",        OK),
]


def door_symbol(ax, axis, pos, a, b, hinge, swing, col):
    """Leaf shown 90 deg open, plus the swept arc, in plan coordinates."""
    import numpy as np
    w = b - a
    h = b if hinge == "hi" else a          # hinge coordinate along the wall
    f = a if hinge == "hi" else b          # far jamb
    if axis == "h":
        hx, hy = h, pos
        tip = (h, pos + swing * w)         # leaf tip
        far = (f, pos)
        a0 = np.arctan2(tip[1] - hy, tip[0] - hx)
        a1 = np.arctan2(far[1] - hy, far[0] - hx)
    else:
        hx, hy = pos, h
        tip = (pos + swing * w, h)
        far = (pos, f)
        a0 = np.arctan2(tip[1] - hy, tip[0] - hx)
        a1 = np.arctan2(far[1] - hy, far[0] - hx)
    d = (a1 - a0) % (2 * np.pi)
    if d > np.pi:
        d -= 2 * np.pi
    t = np.linspace(a0, a0 + d, 40)
    ax.plot(hx + w * np.cos(t), hy + w * np.sin(t), color=col, lw=1.5,
            ls=(0, (5, 4)), zorder=8)
    ax.plot([hx, tip[0]], [hy, tip[1]], color=col, lw=3.4, zorder=8,
            solid_capstyle="butt")


def to_plan(x, y):
    return x - X0, Y0 - y


def render(ax):
    d = ezdxf.readfile(DXF)
    msp = d.modelspace()

    def poly(e, col, lw, z):
        t = e.dxftype()
        if t == "LWPOLYLINE":
            pts = [to_plan(p[0], p[1]) for p in e.get_points("xy")]
            if e.closed:
                pts.append(pts[0])
            xs, ys = zip(*pts)
            ax.plot(xs, ys, color=col, lw=lw, zorder=z, solid_capstyle="round")
        elif t == "LINE":
            a, b = to_plan(e.dxf.start.x, e.dxf.start.y), to_plan(e.dxf.end.x, e.dxf.end.y)
            ax.plot([a[0], b[0]], [a[1], b[1]], color=col, lw=lw, zorder=z)
        elif t == "SOLID":
            v = []
            for k in ("vtx0", "vtx1", "vtx3", "vtx2"):
                try:
                    p = e.dxf.get(k)
                    v.append(to_plan(p.x, p.y))
                except Exception:
                    pass
            if len(v) >= 3:
                ax.add_patch(Polygon(v, closed=True, fc="#DCDEE1", ec="none",
                                     alpha=.55, zorder=1))

    for e in msp:
        if e.dxftype() == "INSERT":
            if e.dxf.name == "d":
                continue
            for v in e.virtual_entities():
                poly(v, FURN, .7, 3)
        else:
            poly(e, WALL, .85, 2)

    for e in msp:
        if e.dxftype() == "MTEXT":
            t = re.sub(r"\\[A-Za-z][^;]*;|[{}]", "", e.text).replace("\\P", " ").strip()
            t = t.replace("^J", " ")
            x, y = to_plan(e.dxf.insert.x, e.dxf.insert.y)
            ax.text(x, y, t, fontsize=9.5, color="#6B727B", ha="center",
                    va="center", zorder=6, style="italic")


def main():
    fig = plt.figure(figsize=(21, 15.5), facecolor="white")
    ax = fig.add_axes([.035, .045, .70, .88])
    render(ax)

    LBL = {"D1": (10500, 1500), "D2": (2826, 1500), "D3": (4852, 1500),
           "D4": (6877, 1500), "D5": (8903, 1500), "D6": (-1700, 3067),
           "D7": (-1700, 6890), "D8": (7000, 6300), "D9": (11300, 6700),
           "D10": (13300, 9530)}
    for did, name, wall, axis, pos, (a, b), hinge, swing, note, col in DOORS:
        door_symbol(ax, axis, pos, a, b, hinge, swing, col)
        if axis == "v":
            cx, cy = pos, (a + b) / 2
            ax.add_patch(Rectangle((pos - 95, a), 190, b - a, fc=col, ec="none", zorder=7))
        else:
            cx, cy = (a + b) / 2, pos
            ax.add_patch(Rectangle((a, pos - 95), b - a, 190, fc=col, ec="none", zorder=7))
        lx, ly = LBL[did]
        ax.annotate(did, xy=(cx, cy), xytext=(lx, ly), zorder=9,
                    fontsize=12, weight="bold", color="white",
                    ha="center", va="center",
                    bbox=dict(boxstyle="circle,pad=0.42", fc=col, ec="white", lw=2),
                    arrowprops=dict(arrowstyle="-", color=col, lw=1.6))

    ax.set_aspect("equal")
    ax.invert_yaxis()
    ax.set_xlim(-2900, WID + 2200)
    ax.set_ylim(DEP + 1100, -1400)
    ax.set_xticks(range(0, int(WID) + 1, 2000))
    ax.set_yticks(range(0, int(DEP) + 1, 2000))
    ax.tick_params(labelsize=8, colors="#7C838C")
    ax.grid(True, lw=.4, alpha=.3)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_title("HYD_NEW_OFFICE_LAYOUT2F.dwg  —  door audit\n"
                 f"alterable area {WID:.0f} × {DEP:.0f} mm, origin at the NW inside corner",
                 fontsize=15, color=INK, loc="left", pad=16)

    # ---- schedule ---------------------------------------------------------
    tx = fig.add_axes([.745, .045, .235, .88]); tx.axis("off")
    tx.text(0, 1.0, "DOOR SCHEDULE", fontsize=11, weight="bold",
            color=INK, family="monospace", transform=tx.transAxes)
    tx.text(0, .975, "all leaves 750 mm", fontsize=9.5, color="#7C838C",
            family="monospace", transform=tx.transAxes)
    y = .945
    for did, name, wall, axis, pos, (a, b), hinge, swing, note, col in DOORS:
        tx.add_patch(Rectangle((0, y - .006), .022, .013, fc=col, ec="none",
                               transform=tx.transAxes, clip_on=False))
        tx.text(.035, y, f"{did}  {name}", fontsize=10, weight="bold", color=INK,
                va="center", transform=tx.transAxes)
        tx.text(.035, y - .022, wall, fontsize=8.6, color="#6B727B",
                family="monospace", va="center", transform=tx.transAxes)
        tx.text(.035, y - .042, f"opening {a:.0f}–{b:.0f}", fontsize=8.6,
                color="#6B727B", family="monospace", va="center", transform=tx.transAxes)
        tx.text(.035, y - .062, note, fontsize=8.8, color=col, weight="bold",
                va="center", transform=tx.transAxes)
        y -= .092

    note = ("FLAGGED  Five doors swing out into the\n"
            "open plan: all four cabins and the\n"
            "conference room. Each sweeps 750 mm\n"
            "of floor that must stay clear of desks\n"
            "and chairs.")
    tx.text(0, y - .01, note, fontsize=9.3, color=WARN, va="top",
            transform=tx.transAxes, linespacing=1.65)

    fig.savefig("/home/user/Demo/layouts/dwg-door-audit.png", dpi=105,
                facecolor="white")
    print("saved")


if __name__ == "__main__":
    main()
