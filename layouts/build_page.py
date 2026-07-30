#!/usr/bin/env python3
"""Assemble the layout-options sheet from the generated plans."""

import json

plans = json.load(open("/home/user/Demo/layouts/plans.json"))

CSS = """
:root{
  --paper:#F6F5F2; --sheet:#FFFFFF; --plate:#FAF9F6;
  --ink:#1A1D22; --ink-2:#4A5058; --ink-3:#7C838C;
  --rule:#DAD7D1; --rule-2:#EAE7E2;
  --poche:#23272E; --part:#3A4048;
  --retained:#A9AEB4; --retained-fill:#E4E2DE;
  --accent:#C4381F; --accent-soft:#F0DED9;
  --open:#F1F0EC; --serv:#ECEAE5;
  --furn:#8A9099;
  --good:#3F7A52; --warn:#A8722A;
}
@media (prefers-color-scheme:dark){
  :root{
    --paper:#131519; --sheet:#191C21; --plate:#1E2127;
    --ink:#E9E7E3; --ink-2:#A8AEB6; --ink-3:#767D86;
    --rule:#2C3139; --rule-2:#232830;
    --poche:#CDD2D8; --part:#AFB6BE;
    --retained:#5A616A; --retained-fill:#22262C;
    --accent:#F2694A; --accent-soft:#3A241E;
    --open:#1B1E24; --serv:#20242A;
    --furn:#6B727B;
    --good:#6FB287; --warn:#D3A15C;
  }
}
:root[data-theme="dark"]{
  --paper:#131519; --sheet:#191C21; --plate:#1E2127;
  --ink:#E9E7E3; --ink-2:#A8AEB6; --ink-3:#767D86;
  --rule:#2C3139; --rule-2:#232830;
  --poche:#CDD2D8; --part:#AFB6BE;
  --retained:#5A616A; --retained-fill:#22262C;
  --accent:#F2694A; --accent-soft:#3A241E;
  --open:#1B1E24; --serv:#20242A;
  --furn:#6B727B;
  --good:#6FB287; --warn:#D3A15C;
}
:root[data-theme="light"]{
  --paper:#F6F5F2; --sheet:#FFFFFF; --plate:#FAF9F6;
  --ink:#1A1D22; --ink-2:#4A5058; --ink-3:#7C838C;
  --rule:#DAD7D1; --rule-2:#EAE7E2;
  --poche:#23272E; --part:#3A4048;
  --retained:#A9AEB4; --retained-fill:#E4E2DE;
  --accent:#C4381F; --accent-soft:#F0DED9;
  --open:#F1F0EC; --serv:#ECEAE5;
  --furn:#8A9099;
  --good:#3F7A52; --warn:#A8722A;
}

*{box-sizing:border-box;}
body{margin:0;}
.wrap{
  --sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
  --cond:"Helvetica Neue Condensed","Arial Narrow","Roboto Condensed",
         "Helvetica Neue",Arial,sans-serif;
  --mono:ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,"Liberation Mono",monospace;
  background:var(--paper); color:var(--ink);
  font-family:var(--sans); font-size:16px; line-height:1.6;
  padding:clamp(16px,3vw,44px) clamp(14px,3vw,32px) 80px;
  -webkit-font-smoothing:antialiased;
}
.inner{max-width:1180px; margin:0 auto; display:flex; flex-direction:column; gap:clamp(28px,4vw,52px);}

/* ---------- title block ---------- */
.titleblock{
  border:1px solid var(--rule); background:var(--sheet);
  display:grid; grid-template-columns:1fr auto;
}
.tb-main{padding:clamp(20px,3vw,34px); border-right:1px solid var(--rule);}
.eyebrow{
  font-family:var(--mono); font-size:11px; letter-spacing:.16em;
  text-transform:uppercase; color:var(--accent); margin:0 0 14px;
}
h1{
  font-family:var(--cond); font-weight:700; font-size:clamp(30px,5.2vw,52px);
  line-height:1.02; letter-spacing:-.005em; margin:0 0 14px; text-wrap:balance;
  text-transform:uppercase;
}
.lede{margin:0; color:var(--ink-2); max-width:60ch; font-size:clamp(15px,1.6vw,17px);}
.tb-meta{
  padding:clamp(18px,2.4vw,26px); display:flex; flex-direction:column; gap:14px;
  min-width:190px; justify-content:center;
}
.meta-row{display:flex; flex-direction:column; gap:2px;}
.meta-k{
  font-family:var(--mono); font-size:10px; letter-spacing:.14em;
  text-transform:uppercase; color:var(--ink-3);
}
.meta-v{font-family:var(--mono); font-size:15px; font-variant-numeric:tabular-nums;}

/* ---------- brief ---------- */
.brief{display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:1px; background:var(--rule);
  border:1px solid var(--rule);}
.brief > div{background:var(--sheet); padding:20px 22px;}
.brief h2{
  font-family:var(--mono); font-size:11px; letter-spacing:.15em; text-transform:uppercase;
  margin:0 0 12px; color:var(--ink-3); font-weight:600;
}
.brief ul{margin:0; padding-left:18px; display:flex; flex-direction:column; gap:7px;
  font-size:14.5px; color:var(--ink-2);}
.brief li::marker{color:var(--accent);}
.brief strong{color:var(--ink); font-weight:600;}

/* ---------- sheets ---------- */
.sheet{border:1px solid var(--rule); background:var(--sheet);}
.sheet-head{
  display:flex; align-items:baseline; gap:16px; flex-wrap:wrap;
  padding:18px clamp(18px,2.4vw,26px); border-bottom:1px solid var(--rule);
}
.opt-tag{
  font-family:var(--cond); font-weight:700; font-size:34px; line-height:1;
  color:var(--accent); letter-spacing:.02em;
}
.sheet-title{
  font-family:var(--cond); font-weight:700; text-transform:uppercase;
  font-size:clamp(19px,2.4vw,25px); letter-spacing:.03em; margin:0; flex:1 1 240px;
}
.sheet-thesis{color:var(--ink-2); font-size:14.5px; margin:0; flex:1 1 100%; max-width:72ch;}
.plan-frame{padding:clamp(10px,2vw,22px); background:var(--plate); overflow-x:auto;}
svg.plan{display:block; width:100%; height:auto; min-width:620px;}

.sheet-foot{
  display:grid; grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);
  gap:1px; background:var(--rule); border-top:1px solid var(--rule);
}
.sheet-foot > section{background:var(--sheet); padding:20px clamp(18px,2.4vw,24px);}
.sheet-foot h3{
  font-family:var(--mono); font-size:10.5px; letter-spacing:.15em; text-transform:uppercase;
  color:var(--ink-3); margin:0 0 14px; font-weight:600;
}
table.sched{width:100%; border-collapse:collapse; font-size:14px;}
table.sched th, table.sched td{
  text-align:left; padding:6px 8px 6px 0; border-bottom:1px solid var(--rule-2);
}
table.sched th{
  font-family:var(--mono); font-size:10px; letter-spacing:.1em; text-transform:uppercase;
  color:var(--ink-3); font-weight:600;
}
table.sched td.n{
  text-align:right; font-family:var(--mono); font-variant-numeric:tabular-nums;
  padding-right:0; white-space:nowrap;
}
table.sched tr.total td{
  border-bottom:none; border-top:1.5px solid var(--rule); font-weight:600; padding-top:9px;
}
.tradeoffs{display:flex; flex-direction:column; gap:12px; font-size:14.5px;}
.to{display:grid; grid-template-columns:16px 1fr; gap:10px; color:var(--ink-2);}
.to .m{font-family:var(--mono); font-weight:700; line-height:1.5;}
.to.plus .m{color:var(--good);}
.to.minus .m{color:var(--warn);}
.to strong{color:var(--ink); font-weight:600;}

/* ---------- matrix ---------- */
.matrix-wrap{border:1px solid var(--rule); background:var(--sheet);}
.matrix-wrap > h2, .notes > h2{
  font-family:var(--cond); text-transform:uppercase; letter-spacing:.03em;
  font-size:clamp(18px,2.2vw,23px); margin:0; padding:18px clamp(18px,2.4vw,26px);
  border-bottom:1px solid var(--rule); font-weight:700;
}
.scroll{overflow-x:auto;}
table.matrix{width:100%; border-collapse:collapse; font-size:14.5px; min-width:600px;}
table.matrix th, table.matrix td{padding:11px clamp(12px,1.6vw,20px); text-align:left;
  border-bottom:1px solid var(--rule-2);}
table.matrix thead th{
  font-family:var(--mono); font-size:10.5px; letter-spacing:.12em; text-transform:uppercase;
  color:var(--ink-3); border-bottom:1px solid var(--rule); font-weight:600; vertical-align:bottom;
}
table.matrix thead th span{display:block; color:var(--accent); font-size:15px; letter-spacing:.02em;}
table.matrix tbody th{
  font-weight:500; color:var(--ink-2); font-size:13.5px; width:26%;
}
table.matrix td{font-family:var(--mono); font-variant-numeric:tabular-nums; font-size:13.5px;}
table.matrix tbody tr:last-child td, table.matrix tbody tr:last-child th{border-bottom:none;}
.best{color:var(--accent); font-weight:600;}

/* ---------- notes ---------- */
.notes{border:1px solid var(--rule); background:var(--sheet);}
.notes-body{padding:20px clamp(18px,2.4vw,26px); display:grid;
  grid-template-columns:repeat(auto-fit,minmax(260px,1fr)); gap:26px;}
.notes h3{font-family:var(--mono); font-size:10.5px; letter-spacing:.15em;
  text-transform:uppercase; color:var(--ink-3); margin:0 0 10px; font-weight:600;}
.notes p, .notes li{font-size:14px; color:var(--ink-2); margin:0;}
.notes ul{margin:0; padding-left:18px; display:flex; flex-direction:column; gap:7px;}
.notes li::marker{color:var(--accent);}

/* ---------- key ---------- */
.key{display:flex; flex-wrap:wrap; gap:18px 26px; padding:14px clamp(18px,2.4vw,26px);
  border-top:1px solid var(--rule); background:var(--sheet);}
.key div{display:flex; align-items:center; gap:8px; font-family:var(--mono);
  font-size:10.5px; letter-spacing:.09em; text-transform:uppercase; color:var(--ink-3);}
.sw{width:22px; height:11px; border:1px solid var(--rule); flex:none;}
.sw.w{background:var(--poche); border-color:var(--poche);}
.sw.r{background:var(--retained-fill); border-color:var(--retained);}
.sw.o{background:var(--open);}
.sw.s{background:var(--serv);}

/* ---------- SVG drawing conventions ---------- */
svg.plan text{font-family:var(--cond); fill:var(--ink); text-anchor:middle;}
svg.plan .plate{fill:var(--sheet); stroke:none;}
svg.plan .ext-wall{fill:var(--poche);}
svg.plan .part{fill:var(--part);}
svg.plan .room{fill:none;}
svg.plan .open{fill:var(--open);}
svg.plan .none{fill:none;}
svg.plan .serv{fill:var(--serv);}
svg.plan .rlabel{font-weight:700; fill:var(--accent);}
svg.plan .rarea{font-size:205px; fill:var(--ink-2); font-family:var(--mono); letter-spacing:0;}
svg.plan .rsub{font-size:180px; fill:var(--ink-3); font-family:var(--mono); letter-spacing:12px;}
svg.plan .door{fill:none; stroke:var(--ink-3); stroke-width:34; stroke-dasharray:90 70;}
svg.plan .leaf{stroke:var(--part); stroke-width:60;}
svg.plan .shaft{fill:var(--retained-fill); stroke:var(--retained); stroke-width:40;}
svg.plan .shaftx{stroke:var(--retained); stroke-width:34;}
svg.plan .fixzone{fill:var(--retained-fill); stroke:none;}
svg.plan .fixwall{fill:var(--retained);}
svg.plan .fixlabel{font-size:300px; font-weight:700; letter-spacing:30px; fill:var(--retained);}
svg.plan .fixnote{font-size:215px; fill:var(--retained); font-family:var(--mono); letter-spacing:14px;}
svg.plan .anno{font-size:205px; fill:var(--ink-3); font-family:var(--mono); letter-spacing:14px;}
svg.plan .fnote{font-size:195px; fill:var(--ink-3); font-family:var(--mono); letter-spacing:16px;}
svg.plan .dim{stroke:var(--ink-3); stroke-width:22;}
svg.plan .ext{stroke:var(--ink-3); stroke-width:16;}
svg.plan .tick{stroke:var(--ink-3); stroke-width:34;}
svg.plan .dtext{font-size:210px; fill:var(--ink-2); font-family:var(--mono); letter-spacing:8px;}
svg.plan .furn{fill:none; stroke:var(--furn); stroke-width:40;}
svg.plan .furnl{stroke:var(--furn); stroke-width:34;}
svg.plan .chair{fill:none; stroke:var(--furn); stroke-width:34;}
svg.plan .glaze{stroke:var(--accent); stroke-width:60; opacity:.55;}

@media (max-width:860px){
  .titleblock{grid-template-columns:1fr;}
  .tb-main{border-right:none; border-bottom:1px solid var(--rule);}
  .brief{grid-template-columns:1fr;}
  .sheet-foot{grid-template-columns:1fr;}
}
"""

SHEETS = [
    dict(
        tag="A", key="a",
        title="Boardroom South",
        thesis="Keeps your existing zoning and fixes the circulation. Cabins stay on the "
               "blind north wall, the boardroom keeps the long glazed south face, and the "
               "open plan gets one clean 1050&nbsp;mm spine instead of desks blocking cabin doors.",
        sched=[("Cabin 1&ndash;4", "4 &times; 5.1", "20.5"),
               ("Conference (14 seats)", "7500 &times; 3000", "22.5"),
               ("Store", "2650 &times; 2500", "6.6"),
               ("Reception", "2000 &times; 3000", "6.0"),
               ("Pantry", "1600 &times; 3000", "4.8"),
               ("Print / utility", "1250 &times; 2500", "3.1"),
               ("Open workspace &mdash; 18 desks", "&mdash;", "56.1")],
        total="119.6",
        tradeoffs=[
            ("plus", "Least demolition &mdash; the cabin line and boardroom stay put, so most "
                     "existing partitions and the electrical layout survive."),
            ("plus", "Boardroom seats <strong>14</strong>, the most of any option, and reads "
                     "well from the entry."),
            ("minus", "The best daylight on the plate is spent on a room used a few hours a "
                      "week."),
            ("minus", "Lowest desk count &mdash; <strong>18</strong>. The mid-band has to carry "
                      "all the workstations on its own."),
        ]),
    dict(
        tag="B", key="b",
        title="Boardroom East",
        thesis="Moves the conference room off the glazed wall and onto the internal east side, "
               "next to the entry. The open plan then takes the whole glazed south face and picks up two "
               "more desks without growing the floor plate.",
        sched=[("Cabin 1&ndash;4", "4 &times; 5.1", "20.5"),
               ("Conference (12 seats)", "3800 &times; 4650", "17.7"),
               ("Store", "2650 &times; 2500", "6.6"),
               ("Reception", "2000 &times; 3000", "6.0"),
               ("Pantry / breakout", "1800 &times; 3000", "5.4"),
               ("Print / utility", "1250 &times; 2500", "3.1"),
               ("Open workspace &mdash; 20 desks", "&mdash;", "60.3")],
        total="119.6",
        tradeoffs=[
            ("plus", "The whole south glazed wall goes to the open plan &mdash; the room "
                     "most people sit in all day gets the best light."),
            ("plus", "Visitors go entry &rarr; reception &rarr; boardroom without crossing the "
                     "studio floor &mdash; the cleanest client route of the three."),
            ("plus", "Shortest new partition run, roughly <strong>36&nbsp;m</strong>, so it is "
                     "also the cheapest to build."),
            ("minus", "Boardroom drops to 12 seats and has no window &mdash; it needs a glazed "
                      "partition to the workspace to avoid feeling like a box."),
        ]),
    dict(
        tag="C", key="c",
        title="Cabins East",
        thesis="Stacks the cabins down the east wall and puts the conference room on the north, "
               "which leaves one uninterrupted L-shaped studio floor. Cabin&nbsp;4 grows into a "
               "8.8&nbsp;m&sup2; director's room.",
        sched=[("Cabin 4 &mdash; director", "2750 &times; 3200", "8.8"),
               ("Cabin 1&ndash;3", "3 &times; 6.5", "19.5"),
               ("Conference (12 seats)", "5500 &times; 3200", "17.6"),
               ("Reception", "2600 &times; 2650", "6.9"),
               ("Pantry", "2000 &times; 2150", "4.3"),
               ("Print / utility", "1250 &times; 3200", "4.0"),
               ("Store", "1900 &times; 1800", "3.4"),
               ("Open workspace &mdash; 20 desks", "&mdash;", "55.1")],
        total="119.6",
        tradeoffs=[
            ("plus", "One continuous open floor instead of a band pinched between two room "
                     "rows &mdash; much easier to re-plan later."),
            ("plus", "Cabins 1&ndash;3 are <strong>6.5&nbsp;m&sup2;</strong>, roomier than the "
                     "5.1&nbsp;m&sup2; in A and B, and the director's cabin is genuinely a "
                     "different grade of room."),
            ("minus", "Store shrinks to <strong>3.4&nbsp;m&sup2;</strong>, half of what A and B "
                      "give you, and sits at the far corner from the entry."),
            ("minus", "Most demolition of the three. The whole east wall is new."),
        ]),
]

MATRIX = [
    ("Enclosed cabins", "4", "4", "4", None),
    ("Conference seats", "14", "12", "12", 0),
    ("Open-plan desks", "18", "20", "20", 1),
    ("Total seated", "22", "24", "24", 1),
    ("Store area", "6.6 m&sup2;", "6.6 m&sup2;", "3.4 m&sup2;", 0),
    ("Pantry area", "4.8 m&sup2;", "5.4 m&sup2;", "4.3 m&sup2;", 1),
    ("South glazed face given to", "Conference", "Open plan", "Open plan", 1),
    ("New partition run (approx.)", "44 m", "36 m", "42 m", 1),
    ("Demolition vs. existing", "Low", "Medium", "High", 0),
]


def sched_rows(rows):
    out = []
    for name, dims, area in rows:
        out.append(f'<tr><td>{name}</td><td class="n">{dims}</td>'
                   f'<td class="n">{area}</td></tr>')
    return "".join(out)


def trade_rows(items):
    out = []
    for kind, text in items:
        mark = "+" if kind == "plus" else "&minus;"
        out.append(f'<div class="to {kind}"><span class="m">{mark}</span><span>{text}</span></div>')
    return "".join(out)


sheets_html = []
for s in SHEETS:
    sheets_html.append(f"""
<section class="sheet">
  <header class="sheet-head">
    <span class="opt-tag">{s['tag']}</span>
    <h2 class="sheet-title">{s['title']}</h2>
    <p class="sheet-thesis">{s['thesis']}</p>
  </header>
  <div class="plan-frame">{plans[s['key']]}</div>
  <div class="sheet-foot">
    <section>
      <h3>Area schedule</h3>
      <table class="sched">
        <thead><tr><th>Space</th><th class="n">Size (mm)</th><th class="n">m&sup2;</th></tr></thead>
        <tbody>{sched_rows(s['sched'])}
          <tr class="total"><td>Alterable floor area</td><td class="n"></td>
          <td class="n">{s['total']}</td></tr>
        </tbody>
      </table>
    </section>
    <section>
      <h3>Trade-offs</h3>
      <div class="tradeoffs">{trade_rows(s['tradeoffs'])}</div>
    </section>
  </div>
  <div class="key">
    <div><span class="sw w"></span>New / retained partition</div>
    <div><span class="sw r"></span>No change &mdash; WC, balcony, shafts</div>
    <div><span class="sw o"></span>Open workspace</div>
    <div><span class="sw s"></span>Service &amp; support</div>
  </div>
</section>""")

matrix_rows = []
for label, a, b, c, best in MATRIX:
    cells = []
    for i, v in enumerate((a, b, c)):
        cls = ' class="best"' if best is not None and i == best else ""
        cells.append(f"<td{cls}>{v}</td>")
    matrix_rows.append(f"<tr><th>{label}</th>{''.join(cells)}</tr>")

HTML = f"""<title>Office Fit-Out &mdash; Three Layout Options</title>
<style>{CSS}</style>
<div class="wrap"><div class="inner">

<header class="titleblock">
  <div class="tb-main">
    <p class="eyebrow">Interior layout study &middot; three options</p>
    <h1>Same shell,<br>three ways to plan it</h1>
    <p class="lede">The washrooms, balcony, service shafts and main entry are fixed and appear
    identically on all three plans. Everything inside the line moves. Each option carries the
    full brief: four cabins, a conference room, a store and a pantry.</p>
  </div>
  <div class="tb-meta">
    <div class="meta-row"><span class="meta-k">Alterable area</span>
      <span class="meta-v">119.6 m&sup2;</span></div>
    <div class="meta-row"><span class="meta-k">Overall</span>
      <span class="meta-v">12100 &times; 10150</span></div>
    <div class="meta-row"><span class="meta-k">Scale</span>
      <span class="meta-v">~1:100 @ A3</span></div>
    <div class="meta-row"><span class="meta-k">Units</span>
      <span class="meta-v">mm</span></div>
  </div>
</header>

<div class="brief">
  <div>
    <h2>Fixed &mdash; not touched in any option</h2>
    <ul>
      <li>Both <strong>washrooms</strong> and the lobby serving them</li>
      <li>The <strong>balcony</strong> and the chamfered corner</li>
      <li>The <strong>duct</strong> at the north-west corner and three service shafts</li>
      <li><strong>Main entry</strong> on the east wall, and the washroom opening on the west</li>
    </ul>
  </div>
  <div>
    <h2>Required in every option</h2>
    <ul>
      <li><strong>4 cabins</strong> &mdash; 5.1 m&sup2; minimum, one desk and two visitor chairs</li>
      <li><strong>Conference room</strong> &mdash; 12 seats minimum</li>
      <li><strong>Store</strong> and <strong>pantry</strong> as separate enclosed rooms</li>
      <li><strong>Reception</strong> held at the entry, plus print and open workspace</li>
    </ul>
  </div>
</div>

{''.join(sheets_html)}

<section class="matrix-wrap">
  <h2>Side by side</h2>
  <div class="scroll">
    <table class="matrix">
      <thead><tr><th>Measure</th>
        <th><span>A</span>Boardroom South</th>
        <th><span>B</span>Boardroom East</th>
        <th><span>C</span>Cabins East</th></tr></thead>
      <tbody>{''.join(matrix_rows)}</tbody>
    </table>
  </div>
</section>

<section class="notes">
  <h2>Read this before you pick</h2>
  <div class="notes-body">
    <div>
      <h3>What I measured from</h3>
      <p>Dimensions are scaled off your JPEG using the printed strings on it &mdash; the 2000 mm
      cabin bays, 2500 mm cabin depth, 7500 &times; 3000 conference room and 2200 mm reception.
      Everything else is derived from those, so treat the overall 12100 &times; 10150 as
      <strong>&plusmn;2&ndash;3%</strong>. Send me the DWG or a dimensioned survey and I will
      redraw all three to exact sizes.</p>
    </div>
    <div>
      <h3>The one assumption that matters</h3>
      <p>I have assumed the <strong>south and lower-west faces are glazed</strong>, since the
      balcony and the chamfered corner sit on that side. That assumption is what drives Option B
      and C. If the windows are actually on the north or east, tell me &mdash; B and C flip, and
      A becomes the strong scheme.</p>
    </div>
    <div>
      <h3>Why the desks run this way</h3>
      <p>Benches run north&ndash;south, 1200 &times; 700 per desk, back to back, with 900 mm of
      seat-and-pass either side &mdash; the same arrangement as your current drawing, and the only
      one that fits the 4650 mm band between the cabin line and the south rooms. Two benches
      east&ndash;west would need 6400 mm and does not fit, which is what caps every option near
      20 desks.</p>
    </div>
    <div>
      <h3>Where I would go</h3>
      <p><strong>Option B.</strong> It is the cheapest to build, seats the most people, puts
      the open plan on the best light and keeps clients out of the studio &mdash; and the only
      thing it gives up is two boardroom seats. Take A if the boardroom is genuinely the room you sell from and
      you want a view in it.</p>
    </div>
  </div>
</section>

</div></div>
"""

with open("/home/user/Demo/layouts/layout-options.html", "w") as f:
    f.write(HTML)
print("wrote", len(HTML), "chars")
