#!/usr/bin/env python3
"""Single fit-out plan sized for 30 workstations.

Same shell as the survey: washrooms, balcony, duct, shafts and main entry are
untouched. Benching is 1100 x 600 back-to-back - the compact module is what
lets 30 desks land on this plate alongside 4 cabins, conference, store, pantry.
"""

import gen_plans as G
from gen_plans import (W, D, NOTCH_W, NOTCH_Y, WALL, shell, services, glazing,
                       wall, room, chair, table, cabin_kit, counter, shelves, dim)

# ------------------------------------------------------------- zoning ------
NORTH = 2500          # depth of the cabin band
HALL_E = 8500         # east edge of the open hall
CONF_N, CONF_S = 3500, 7300
CABS = [1250, 3200, 5150, 7100, 9050]   # print | c4 | c3 | c2 | c1 | store

DESK_W, DESK_D = 1100, 600


def bench_h(x, y, cols, rows=2):
    """Horizontal bench run. rows=1 gives a single-sided row against a wall."""
    bw, bh = cols * DESK_W, rows * DESK_D
    g = [f'<rect class="furn" x="{x}" y="{y}" width="{bw}" height="{bh}"/>']
    for c in range(1, cols):
        g.append(f'<line class="furnl" x1="{x + c * DESK_W}" y1="{y}" '
                 f'x2="{x + c * DESK_W}" y2="{y + bh}"/>')
    if rows > 1:
        g.append(f'<line class="furnl" x1="{x}" y1="{y + DESK_D}" '
                 f'x2="{x + bw}" y2="{y + DESK_D}"/>')
    for c in range(cols):
        cx = x + c * DESK_W + DESK_W / 2
        g.append(chair(cx, y - 300, 0))
        if rows > 1:
            g.append(chair(cx, y + bh + 300, 180))
    return "".join(g)


def plan():
    g = [shell()]

    # ---- north band: print, four cabins, store -----------------------------
    g.append(room(0, 0, CABS[0], NORTH, "PRINT", "3.1", tone="serv", rot=-90,
                  at=(820, NORTH / 2)))
    for i in range(4):
        x0, x1 = CABS[i], CABS[i + 1]
        g.append(room(x0, 0, x1 - x0, NORTH, f"CABIN {4 - i}", "4.9",
                      at=((x0 + x1) / 2, NORTH * 0.56)))
        g.append(cabin_kit(x0, 0, x1 - x0, NORTH))
    g.append(room(CABS[4], 0, W - CABS[4], NORTH, "STORE", "7.6", tone="serv"))
    g.append(shelves(CABS[4] + 150, 200, W - CABS[4] - 300, NORTH - 400, "h"))

    # ---- east zone: conference over pantry + reception ---------------------
    g.append(room(HALL_E, CONF_N, W - HALL_E, CONF_S - CONF_N, "CONFERENCE",
                  "13.7 m²", sub="12 SEATS"))
    g.append(table(9700, 4200, 1200, 2700, 5, 2))
    g.append(room(HALL_E, CONF_S, 1800, D - CONF_S, "PANTRY", "5.1", tone="serv"))
    g.append(counter(8650, CONF_S + 150, 1500, 600))
    g.append(room(10300, CONF_S, W - 10300, D - CONF_S, "RECEPTION", "5.1", tone="serv"))
    g.append(counter(10500, 8300, 1400, 700))
    g.append(chair(11200, 7950, 180))

    # ---- open hall ---------------------------------------------------------
    g.append(room(0, NORTH, HALL_E, D - NORTH, "", tone="open"))
    g.append(room(HALL_E, NORTH, W - HALL_E, CONF_N - NORTH, "", tone="open"))
    g.append(room(0, NORTH, HALL_E, D - NORTH, "OPEN WORKSPACE · 30 WORKSTATIONS",
                  tone="none", at=(4350, 2850), fs=200))

    g.append(bench_h(1050, 3450, 6))        # row 1  - 12 desks
    g.append(bench_h(1050, 6000, 6))        # row 2  - 12 desks
    g.append(bench_h(1050, 9050, 6, rows=1))  # row 3 - 6 desks, 500 services margin

    # ---- partitions --------------------------------------------------------
    g.append(wall(0, NORTH, W, NORTH,
                  doors=[(2050, 900, -1), (4000, 900, -1), (5950, 900, -1),
                         (7900, 900, -1), (9900, 1000, -1)]))
    for x0 in CABS:
        g.append(wall(x0, 0, x0, NORTH))
    g.append(wall(HALL_E, CONF_N, W, CONF_N))
    g.append(wall(HALL_E, CONF_N, HALL_E, D,
                  doors=[(2900, 1000, 1), (4000, 900, 1)]))
    g.append(wall(HALL_E, CONF_S, W, CONF_S))
    g.append(wall(10300, CONF_S, 10300, D))

    g.append(services())
    g.append(glazing([(1140, 9930, W - 60, 9930), (170, 2700, 170, NOTCH_Y - 60)]))

    # ---- dimensions --------------------------------------------------------
    g.append(dim(HALL_E, 0, W, 0, "3600", off=-330))
    g.append(dim(1050, D, 7650, D, "6600 BENCH RUN", off=780))

    # ---- annotation --------------------------------------------------------
    g.append(f'<text class="anno" x="8075" y="5400" '
             f'transform="rotate(-90 8075 5400)">850 AISLE</text>')
    g.append(f'<text class="anno" x="10300" y="3120">CORRIDOR TO STORE</text>')
    return "".join(g)


VB = "-3100 -1450 16400 13100"

if __name__ == "__main__":
    svg = (f'<svg class="plan" viewBox="{VB}" xmlns="http://www.w3.org/2000/svg">'
           f'{plan()}</svg>')
    open("/home/user/Demo/layouts/final_plan.svg.frag", "w").write(svg)
    print(len(svg), "chars")
