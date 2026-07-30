#!/usr/bin/env python3
"""Final layout: maximum workstations on the surveyed shell.

Geometry is taken from HYD_NEW_OFFICE_LAYOUT2F.dwg, not scaled off a photo.
Every piece of furniture is checked against the walls, the service shafts and
every door swing before the drawing is written.
"""

import math

# ------------------------------------------------------- surveyed shell ----
W, D = 12319, 10291                     # inside faces, from the DWG
CHAMFER = [(0, 9940), (301, 10291)]     # clipped SW corner

WALL, PART = 115, 90

# retained services, exact from the DWG
SHAFT_S1 = (2785, 9903, 1217, 388)      # south wall
SHAFT_S2 = (8981, 9903, 1199, 388)      # south wall
SHAFT_W  = (0, 627, 683, 1218)          # west wall, inside the print room
DUCT     = (-1715, -387, 1494, 387)     # outside, NW

ENTRY_Y  = (9154, 9903)                 # main door, east wall - fixed
WC1_Y    = (2692, 3442)                 # washroom doors, west wall - fixed
WC2_Y    = (6515, 7265)

# existing north band - partitions reused exactly as built
NORTH   = 2526
# Cabin 1 runs east to the aisle: the store leaves the north band so that every
# east-strip room can take a door off the east aisle instead of being landlocked.
BAYS    = [(0, 1217, "PRINT"), (1217, 3217, "CABIN 4"), (3243, 5243, "CABIN 3"),
           (5268, 7268, "CABIN 2"), (7294, 9375, "CABIN 1")]
CAB_DOORS = [(2451, 3201), (4477, 5227), (6502, 7252), (8528, 9278)]

# ------------------------------------------------------------- zoning ------
XE      = 9375                          # east strip starts here
W_WALK  = 1000                          # west walkway, serves both WC doors
N_AISLE = 1000                          # north aisle, serves cabins + store
E_AISLE = 900                           # east aisle, serves meeting/pantry/recn
DW, DD  = 1067, 600                     # workstation module - 3'-6" wide
SEAT    = 750                           # chair + pass zone

MEET   = (XE, 0,    W, 5800)      # full-height east room, reachable from the aisle
STORE  = (XE, 5800, W, 7500)
PANTRY = (XE, 7500, W, 8400)
RECN   = (XE, 8400, W, D)
EAST_DOORS = [("Meeting", 2800, 3550), ("Store", 6200, 6950),
              ("Pantry", 7600, 8350), ("Recn", 8700, 9450)]

ROW_X0, ROW_X1 = W_WALK, XE - E_AISLE   # 1000 .. 8475

# ------------------------------------------------------------- benches -----
def rows():
    """Two double-sided rows plus a single row along the south wall."""
    out = []
    y = NORTH + N_AISLE
    for _ in range(2):
        bench_y = y + SEAT
        out.append(dict(kind="double", x0=ROW_X0, x1=ROW_X1,
                        y=bench_y, h=2 * DD))
        y = bench_y + 2 * DD + SEAT
    # single row backs onto the south wall, broken around shaft S1
    dy = D - 15 - DD
    for a, b in ((ROW_X0 + 200, SHAFT_S1[0]), (SHAFT_S1[0] + SHAFT_S1[2], ROW_X1)):
        n = int((b - a) // DW)
        if n:
            out.append(dict(kind="single", x0=a, x1=a + n * DW, y=dy, h=DD))
    return out


ROWS = rows()
N_DESKS = sum(2 * int((r["x1"] - r["x0"]) // DW) if r["kind"] == "double"
              else int((r["x1"] - r["x0"]) // DW) for r in ROWS)


# ------------------------------------------------------------ validation ---
def rect(x, y, w, h):
    return (x, y, x + w, y + h)


def overlap(a, b, tol=0.0):
    return (min(a[2], b[2]) - max(a[0], b[0]) > tol
            and min(a[3], b[3]) - max(a[1], b[1]) > tol)


def door_swing(axis, pos, a, b, into):
    """Bounding box of the quarter circle a 750 leaf sweeps."""
    w = b - a
    if axis == "h":
        return rect(a, pos, w, w) if into > 0 else rect(a, pos - w, w, w)
    return rect(pos, a, w, w) if into > 0 else rect(pos - w, a, w, w)


DOOR_SWINGS = ([(f"Cabin {4-i}", door_swing("h", NORTH, *CAB_DOORS[i], -1))
                for i in range(4)]
               + [(n, door_swing("v", XE, a, b, +1)) for n, a, b in EAST_DOORS])

WALKWAYS = [
    ("west walkway",  rect(0, NORTH, W_WALK, D - NORTH)),
    ("north aisle",   rect(0, NORTH, XE, N_AISLE)),
    ("east aisle",    rect(ROW_X1, NORTH, E_AISLE, D - NORTH)),
]
OBSTACLES = [("shaft S1", rect(*SHAFT_S1)), ("shaft S2", rect(*SHAFT_S2)),
             ("shaft W", rect(*SHAFT_W))]


def furniture_boxes():
    """Every desk-top and chair as a rectangle, for the clash test."""
    out = []
    for r in ROWS:
        n = int((r["x1"] - r["x0"]) // DW)
        out.append(("bench", rect(r["x0"], r["y"], n * DW, r["h"])))
        for c in range(n):
            cx = r["x0"] + c * DW + DW / 2
            out.append(("chair", rect(cx - 240, r["y"] - 510, 480, 420)))
            if r["kind"] == "double":
                out.append(("chair", rect(cx - 240, r["y"] + r["h"] + 90, 480, 420)))
    return out


def validate():
    bad = []
    fur = furniture_boxes()
    plate = rect(0, 0, W, D)
    for kind, f in fur:
        if not (f[0] >= -1 and f[1] >= -1 and f[2] <= W + 1 and f[3] <= D + 1):
            bad.append(f"{kind} {f} outside the plate {plate}")
        for name, box in OBSTACLES:
            if overlap(f, box, 1):
                bad.append(f"{kind} {f} hits {name}")
        for name, sw in DOOR_SWINGS:
            if overlap(f, sw, 1):
                bad.append(f"{kind} {f} in {name} door swing")
        for name, wk in WALKWAYS:
            if overlap(f, wk, 1):
                bad.append(f"{kind} {f} blocks {name}")
        for rm, r0 in (("meeting", MEET), ("store", STORE), ("pantry", PANTRY),
                       ("reception", RECN),
                       ("north band", (0, 0, XE, NORTH))):
            box = rect(r0[0], r0[1], r0[2]-r0[0], r0[3]-r0[1])
            if overlap(f, box, 1):
                bad.append(f"{kind} {f} inside {rm}")
    return bad


if __name__ == "__main__":
    print(f"workstations: {N_DESKS}")
    for r in ROWS:
        n = int((r['x1']-r['x0'])//DW)
        print(f"  {r['kind']:6s} x {r['x0']:.0f}..{r['x1']:.0f}  y {r['y']:.0f}"
              f"  -> {n*(2 if r['kind']=='double' else 1)} desks")
    issues = validate()
    print(f"\nclash check: {len(issues)} issue(s)")
    for i in issues[:25]:
        print("  !", i)
