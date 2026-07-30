#!/usr/bin/env python3
"""Render each 30-workstation / big-meeting-room option as a drawing sheet."""

import gen_v2 as V

CSS = open("/home/user/Demo/layouts/sheet.css").read()

OPTS = [
    dict(key="a", tag="A", title="Boardroom South",
         svg=V.option_a,
         lede="Boardroom takes the long south glazed wall. Desks run in four "
              "north–south columns across a shallow 4400 hall.",
         sched=[("Meeting room — 14 seats", "7400 × 3250", "24.1"),
                ("Open workspace", "30 workstations", "—"),
                ("Cabin 1–4", "1950 × 2500 each", "19.5"),
                ("Store", "3050 × 2500", "7.6"),
                ("Reception", "1900 × 3250", "6.2"),
                ("Print / utility", "1250 × 2500", "3.1"),
                ("Pantry", "open kitchenette", "—")],
         notes=[("Biggest room of the three",
                 "24.1 m² and the only option where the meeting room gets "
                 "daylight and a 7400 mm wall for a screen."),
                ("What it costs",
                 "The hall drops to 4400 deep, so desks must run in columns and "
                 "the fourth column carries only 6. No enclosed pantry — just a "
                 "counter in the circulation strip by reception.")]),
    dict(key="b", tag="B", title="Boardroom East",
         svg=V.option_b,
         lede="Boardroom fills the north-east. Store, a galley pantry and "
              "reception stack beneath it; benching runs east–west.",
         sched=[("Meeting room — 14 seats", "3800 × 5600", "21.3"),
                ("Open workspace", "30 workstations", "—"),
                ("Cabin 1–4", "1750 × 2500 each", "17.5"),
                ("Store", "3800 × 2000", "7.6"),
                ("Reception", "2600 × 2550", "6.6"),
                ("Pantry — galley", "1200 × 2550", "3.1"),
                ("Print / utility", "1250 × 2500", "3.1")],
         notes=[("The balanced one",
                 "Only option that keeps a real enclosed pantry and a full-size "
                 "store alongside a 21 m² boardroom. Deep west hall takes the "
                 "proven 12 + 12 + 6 bench layout."),
                ("What it costs",
                 "Cabins shrink to 1750 wide (4.4 m²) — usable, but tight for a "
                 "desk plus two visitor chairs.")]),
    dict(key="c", tag="C", title="Boardroom East XL",
         svg=V.option_c,
         lede="Maximum boardroom. The east strip becomes one 26.6 m² room; the "
              "pantry disappears and the store halves to pay for it.",
         sched=[("Meeting room — 16 seats", "3800 × 7000", "26.6"),
                ("Open workspace", "30 workstations", "—"),
                ("Cabin 1–4", "1750 × 2500 each", "17.5"),
                ("Reception", "3800 × 1850", "7.0"),
                ("Store", "3800 × 1300", "4.9"),
                ("Print / utility", "1250 × 2500", "3.1"),
                ("Pantry", "counter only", "—")],
         notes=[("How big it can get",
                 "16 seats around a 5400 × 1600 table, with room for a credenza "
                 "and a screen wall. Nearly double the 13.7 m² room in the "
                 "earlier 30-desk plan."),
                ("What it costs",
                 "No pantry room at all — a 650 mm counter against the hall's "
                 "east wall. Store drops to 4.9 m² and reception has to double "
                 "as the waiting area.")]),
]


def sheet(o):
    rows = "".join(f'<tr><td>{a}</td><td class="n">{b}</td><td class="n">{c}</td></tr>'
                   for a, b, c in o["sched"])
    notes = "".join(f'<section><h2>{h}</h2><p class="note">{t}</p></section>'
                    for h, t in o["notes"])
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style>
</head><body><div class="sheet">
  <header>
    <div class="tt">
      <p class="eyebrow">30 workstations + large meeting room &middot; option {o['tag']}</p>
      <h1>{o['title']}</h1>
      <p class="sub">{o['lede']}</p>
    </div>
    <div class="meta">
      <div class="m"><div>Workstations</div><div>30</div></div>
      <div class="m"><div>Meeting</div><div>{o['sched'][0][2]} m&sup2;</div></div>
      <div class="m"><div>Cabins</div><div>4</div></div>
      <div class="m"><div>Floor</div><div>119.6 m&sup2;</div></div>
    </div>
  </header>
  <div class="body">
    <div class="frame"><svg class="plan" viewBox="{V.VB}"
      xmlns="http://www.w3.org/2000/svg">{o['svg']()}</svg></div>
    <aside>
      <section><h2>Area schedule</h2>
        <table><tbody>{rows}</tbody></table></section>
      <section><h2>Key</h2>
        <div class="key">
          <div><span class="sw w"></span>New / retained partition</div>
          <div><span class="sw r"></span>No change &mdash; WC, balcony, shafts</div>
          <div><span class="sw o"></span>Open workspace</div>
          <div><span class="sw s"></span>Service &amp; support</div>
        </div></section>
      {notes}
    </aside>
  </div>
  <footer><span>Option {o['tag']} &mdash; {o['title']}</span>
    <span>All dimensions in mm</span>
    <span>Balcony &amp; washrooms &mdash; existing, no change</span></footer>
</div></body></html>"""


if __name__ == "__main__":
    for o in OPTS:
        p = f"/home/user/Demo/layouts/opt_{o['key']}.html"
        open(p, "w").write(sheet(o))
        print("wrote", p)
