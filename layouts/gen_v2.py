#!/usr/bin/env python3
"""Three fit-out layouts: 30 workstations + a large meeting room.

Pantry is deliberately compromised in all three - galley or open counter -
to buy the meeting room its area. Shell (washrooms, balcony, duct, shafts,
main entry) is identical to the survey and untouched in every option.
"""

from gen_plans import (W, D, NOTCH_Y, shell, services, glazing, wall, room,
                       chair, table, cabin_kit, counter, dim, desks)

DW, DD = 1100, 600          # workstation module
VB = "-3100 -1450 16400 13100"


def bench_h(x, y, cols, rows=2):
    """Horizontal bench run; rows=1 = single-sided against a wall."""
    bw, bh = cols * DW, rows * DD
    g = [f'<rect class="furn" x="{x}" y="{y}" width="{bw}" height="{bh}"/>']
    for c in range(1, cols):
        g.append(f'<line class="furnl" x1="{x + c * DW}" y1="{y}" '
                 f'x2="{x + c * DW}" y2="{y + bh}"/>')
    if rows > 1:
        g.append(f'<line class="furnl" x1="{x}" y1="{y + DD}" '
                 f'x2="{x + bw}" y2="{y + DD}"/>')
    for c in range(cols):
        cx = x + c * DW + DW / 2
        g.append(chair(cx, y - 300, 0))
        if rows > 1:
            g.append(chair(cx, y + bh + 300, 180))
    return "".join(g)


def bench_v(x, y, cols):
    """Vertical back-to-back bench; cols = desks per side."""
    return desks(x, y, cols, rows=2, dw=DW, dd=DD)


def north_cabins(edges, depth=2500, store=None):
    """Print room, four cabins, optional store along the north wall."""
    g = [room(0, 0, edges[0], depth, "PRINT", "3.1", tone="serv", rot=-90,
              at=(820, depth / 2))]
    for i in range(4):
        x0, x1 = edges[i], edges[i + 1]
        g.append(room(x0, 0, x1 - x0, depth, f"CABIN {4 - i}",
                      f"{(x1 - x0) * depth / 1e6:.1f}",
                      at=((x0 + x1) / 2, depth * 0.56)))
        g.append(cabin_kit(x0, 0, x1 - x0, depth))
    if store:
        g.append(room(edges[4], 0, W - edges[4], depth, "STORE",
                      f"{(W - edges[4]) * depth / 1e6:.1f}", tone="serv"))
        g.append(counter(edges[4] + 150, 200, W - edges[4] - 300, 450))
    return "".join(g)


# ============================================================== OPTION A ====
# Boardroom on the long south glazed wall; four vertical bench columns fill
# the whole width of a shallow central hall.
def option_a():
    CAB = [1250, 3200, 5150, 7100, 9050]
    HALL_S, MEET_N = 6900, 6900
    g = [shell(), north_cabins(CAB, 2500, store=True)]

    g.append(room(0, 2500, W, HALL_S - 2500, "", tone="open"))
    g.append(room(8400, MEET_N, 1800, D - MEET_N, "", tone="open"))
    for bx, n in ((950, 4), (3650, 4), (6350, 4), (9050, 3)):
        g.append(bench_v(bx, 2500, n))
    g.append('<text class="anno" x="11450" y="4700" '
             'transform="rotate(-90 11450 4700)">30 WORKSTATIONS</text>')

    g.append(room(1000, MEET_N, 7400, D - MEET_N, "MEETING ROOM",
                  "24.1 m² · 14 SEATS", rot=-90, at=(1620, 8520), fs=205))
    g.append(table(2700, 7800, 5000, 1200, 6, 2))

    g.append(room(10200, MEET_N, W - 10200, D - MEET_N, "RECEPTION", "6.2",
                  tone="serv"))
    g.append(counter(10400, 8300, 1500, 700))
    g.append(chair(11150, 7950, 180))
    g.append(counter(8550, 7050, 1500, 650))
    g.append('<text class="fnote" x="9300" y="8150">KITCHEN</text>')
    g.append('<text class="fnote" x="9300" y="8550">COUNTER</text>')

    g.append(wall(0, 2500, W, 2500,
                  doors=[(2050, 900, -1), (4000, 900, -1), (5950, 900, -1),
                         (7900, 900, -1), (9900, 1000, -1)]))
    for x0 in CAB:
        g.append(wall(x0, 0, x0, 2500))
    g.append(wall(1000, MEET_N, W, MEET_N, doors=[(3900, 1100, 1), (8500, 1200, 0)]))
    g.append(wall(1000, MEET_N, 1000, D))
    g.append(wall(8400, MEET_N, 8400, D))
    g.append(wall(10200, MEET_N, 10200, D))

    g.append(services())
    g.append(glazing([(1140, 9930, W - 60, 9930), (170, 2700, 170, NOTCH_Y - 60)]))
    g.append(dim(1000, D, 8400, D, "7400", off=780))
    return "".join(g)


# ============================================================== OPTION B ====
# Boardroom fills the north-east; store, galley pantry and reception stack
# below it. Horizontal benching in a deep west hall.
def option_b():
    CAB = [1250, 3000, 4750, 6500, 8250]
    HE = 8300
    g = [shell(), north_cabins(CAB, 2500)]

    g.append(room(0, 2500, HE, D - 2500, "", tone="open"))
    g.append(room(0, 2500, HE, D - 2500, "OPEN WORKSPACE · 30 WORKSTATIONS",
                  tone="none", at=(4250, 2850), fs=195))
    g.append(bench_h(850, 3450, 6))
    g.append(bench_h(850, 6000, 6))
    g.append(bench_h(1050, 9050, 6, rows=1))

    g.append(room(HE, 0, W - HE, 5600, "MEETING ROOM", "21.3 m²", sub="14 SEATS"))
    g.append(table(9500, 700, 1400, 4500, 6, 2))
    g.append(room(HE, 5600, W - HE, 2000, "STORE", "7.6", tone="serv"))
    g.append(counter(HE + 150, 5750, W - HE - 300, 450))
    g.append(room(HE, 7600, 1200, D - 7600, "PANTRY", "3.1", tone="serv", rot=-90,
                  at=(8790, 8875), fs=250))
    g.append(counter(8450, 7750, 900, 600))
    g.append(room(9500, 7600, W - 9500, D - 7600, "RECEPTION", "6.6", tone="serv"))
    g.append(counter(9800, 8400, 1600, 700))
    g.append(chair(10600, 8050, 180))

    g.append(wall(0, 2500, HE, 2500,
                  doors=[(1900, 900, -1), (3650, 900, -1), (5400, 900, -1),
                         (7150, 900, -1)]))
    for x0 in CAB[:4]:
        g.append(wall(x0, 0, x0, 2500))
    g.append(wall(HE, 0, HE, D, doors=[(3400, 1000, 1), (6100, 900, 1),
                                       (8300, 900, 1)]))
    g.append(wall(HE, 5600, W, 5600))
    g.append(wall(HE, 7600, W, 7600))
    g.append(wall(9500, 7600, 9500, D))

    g.append(services())
    g.append(glazing([(1140, 9930, W - 60, 9930), (170, 2700, 170, NOTCH_Y - 60)]))
    g.append(dim(HE, 0, W, 0, "3800", off=-330))
    g.append(dim(850, D, 7450, D, "6600 BENCH RUN", off=780))
    g.append('<text class="anno" x="7880" y="5200" '
             'transform="rotate(-90 7880 5200)">850 AISLE</text>')
    return "".join(g)


# ============================================================== OPTION C ====
# Maximum boardroom: the east strip is given over to a 26.6 m2 room, the
# pantry disappears entirely and the store halves.
def option_c():
    CAB = [1250, 3000, 4750, 6500, 8250]
    HE = 8300
    g = [shell(), north_cabins(CAB, 2500)]

    g.append(room(0, 2500, HE, D - 2500, "", tone="open"))
    g.append(room(0, 2500, HE, D - 2500, "OPEN WORKSPACE · 30 WORKSTATIONS",
                  tone="none", at=(4250, 2850), fs=195))
    g.append(bench_h(850, 3450, 6))
    g.append(bench_h(850, 6000, 6))
    g.append(bench_h(1050, 9050, 6, rows=1))

    g.append(room(HE, 0, W - HE, 7000, "MEETING ROOM", "26.6 m²", sub="16 SEATS"))
    g.append(table(9400, 900, 1600, 5400, 7, 2))
    g.append(room(HE, 7000, W - HE, 1300, "STORE", "4.9", tone="serv"))
    g.append(counter(HE + 150, 7150, W - HE - 300, 420))
    g.append(room(HE, 8300, W - HE, D - 8300, "RECEPTION", "7.0", tone="serv"))
    g.append(counter(9600, 9100, 1800, 700))
    g.append(chair(10500, 8750, 180))

    g.append(counter(7700, 8500, 550, 1500))
    g.append('<text class="fnote" x="6500" y="8300">KITCHEN COUNTER</text>')

    g.append(wall(0, 2500, HE, 2500,
                  doors=[(1900, 900, -1), (3650, 900, -1), (5400, 900, -1),
                         (7150, 900, -1)]))
    for x0 in CAB[:4]:
        g.append(wall(x0, 0, x0, 2500))
    g.append(wall(HE, 0, HE, D, doors=[(4200, 1000, 1), (7350, 900, 1)]))
    g.append(wall(HE, 7000, W, 7000))
    g.append(wall(HE, 8300, W, 8300))

    g.append(services())
    g.append(glazing([(1140, 9930, W - 60, 9930), (170, 2700, 170, NOTCH_Y - 60)]))
    g.append(dim(HE, 0, W, 0, "3800", off=-330))
    g.append(dim(850, D, 7450, D, "6600 BENCH RUN", off=780))
    return "".join(g)
