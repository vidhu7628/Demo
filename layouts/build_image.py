#!/usr/bin/env python3
"""Wrap the 30-workstation plan in a drawing sheet and write standalone HTML
for rendering to PNG."""

import gen_final

SVG = gen_final.plan()
VB = gen_final.VB

SCHEDULE = [
    ("Open workspace", "30 workstations", "65.5"),
    ("Cabin 1–4", "1950 × 2500 each", "19.5"),
    ("Store", "3050 × 2500", "7.6"),
    ("Conference — 12 seats", "3600 × 3800", "13.7"),
    ("Pantry", "1800 × 2850", "5.1"),
    ("Reception", "1800 × 2850", "5.1"),
    ("Print / utility", "1250 × 2500", "3.1"),
]

rows = "".join(
    f'<tr><td>{a}</td><td class="n">{b}</td><td class="n">{c}</td></tr>'
    for a, b, c in SCHEDULE)

HTML = f"""<!doctype html><html><head><meta charset="utf-8"><style>
:root{{
  --paper:#FFFFFF; --plate:#FAF9F6;
  --ink:#1A1D22; --ink-2:#4A5058; --ink-3:#7C838C;
  --rule:#DAD7D1; --rule-2:#EAE7E2;
  --poche:#23272E; --part:#3A4048;
  --retained:#A9AEB4; --retained-fill:#E4E2DE;
  --accent:#C4381F;
  --open:#F1F0EC; --serv:#ECEAE5; --furn:#8A9099;
  --sans:"Helvetica Neue",Arial,sans-serif;
  --cond:"Arial Narrow","Helvetica Neue",Arial,sans-serif;
  --mono:"DejaVu Sans Mono",Menlo,Consolas,monospace;
}}
*{{box-sizing:border-box;}}
body{{margin:0; background:var(--paper); color:var(--ink); font-family:var(--sans);}}
.sheet{{width:2000px; border:2px solid var(--poche); background:var(--paper);}}
header{{display:flex; align-items:flex-end; gap:28px; padding:26px 34px 22px;
  border-bottom:2px solid var(--poche);}}
.tt{{flex:1;}}
.eyebrow{{font-family:var(--mono); font-size:12px; letter-spacing:.18em;
  text-transform:uppercase; color:var(--accent); margin:0 0 8px;}}
h1{{font-family:var(--cond); text-transform:uppercase; font-weight:700;
  font-size:40px; letter-spacing:.01em; margin:0; line-height:1;}}
.sub{{margin:8px 0 0; color:var(--ink-2); font-size:15px;}}
.meta{{display:flex; gap:30px;}}
.m div:first-child{{font-family:var(--mono); font-size:10px; letter-spacing:.14em;
  text-transform:uppercase; color:var(--ink-3); margin-bottom:3px;}}
.m div:last-child{{font-family:var(--mono); font-size:17px; font-variant-numeric:tabular-nums;}}
.body{{display:grid; grid-template-columns:1fr 380px;}}
.frame{{padding:18px 10px; background:var(--plate); border-right:2px solid var(--poche);}}
aside{{padding:26px 30px; display:flex; flex-direction:column; gap:26px;}}
aside h2{{font-family:var(--mono); font-size:10.5px; letter-spacing:.16em;
  text-transform:uppercase; color:var(--ink-3); margin:0 0 12px; font-weight:700;}}
table{{width:100%; border-collapse:collapse; font-size:13.5px;}}
td{{padding:6px 0; border-bottom:1px solid var(--rule-2);}}
td.n{{text-align:right; font-family:var(--mono); font-variant-numeric:tabular-nums;
  white-space:nowrap; padding-left:10px;}}
tr.tot td{{border-bottom:none; border-top:1.5px solid var(--rule); font-weight:700;
  padding-top:9px;}}
.key{{display:flex; flex-direction:column; gap:9px;}}
.key div{{display:flex; align-items:center; gap:10px; font-family:var(--mono);
  font-size:10.5px; letter-spacing:.08em; text-transform:uppercase; color:var(--ink-3);}}
.sw{{width:24px; height:12px; border:1px solid var(--rule); flex:none;}}
.sw.w{{background:var(--poche); border-color:var(--poche);}}
.sw.r{{background:var(--retained-fill); border-color:var(--retained);}}
.sw.o{{background:var(--open);}}
.sw.s{{background:var(--serv);}}
.note{{font-size:13px; color:var(--ink-2); line-height:1.55; margin:0;}}
.note strong{{color:var(--ink);}}
footer{{border-top:1px solid var(--rule); padding:12px 34px; display:flex;
  justify-content:space-between; font-family:var(--mono); font-size:10.5px;
  letter-spacing:.1em; text-transform:uppercase; color:var(--ink-3);}}

svg.plan{{display:block; width:100%; height:auto;}}
svg.plan text{{font-family:var(--cond); fill:var(--ink); text-anchor:middle;}}
svg.plan .plate{{fill:var(--paper);}}
svg.plan .ext-wall{{fill:var(--poche);}}
svg.plan .part{{fill:var(--part);}}
svg.plan .room{{fill:none;}} svg.plan .none{{fill:none;}}
svg.plan .open{{fill:var(--open);}} svg.plan .serv{{fill:var(--serv);}}
svg.plan .rlabel{{font-weight:700; fill:var(--accent);}}
svg.plan .rarea{{font-size:205px; fill:var(--ink-2); font-family:var(--mono);}}
svg.plan .rsub{{font-size:180px; fill:var(--ink-3); font-family:var(--mono); letter-spacing:12px;}}
svg.plan .door{{fill:none; stroke:var(--ink-3); stroke-width:34; stroke-dasharray:90 70;}}
svg.plan .leaf{{stroke:var(--part); stroke-width:60;}}
svg.plan .shaft{{fill:var(--retained-fill); stroke:var(--retained); stroke-width:40;}}
svg.plan .shaftx{{stroke:var(--retained); stroke-width:34;}}
svg.plan .fixzone{{fill:var(--retained-fill);}}
svg.plan .fixwall{{fill:var(--retained);}}
svg.plan .fixlabel{{font-size:300px; font-weight:700; letter-spacing:30px; fill:var(--retained);}}
svg.plan .fixnote{{font-size:215px; fill:var(--retained); font-family:var(--mono); letter-spacing:14px;}}
svg.plan .anno{{font-size:200px; fill:var(--ink-3); font-family:var(--mono); letter-spacing:14px;}}
svg.plan .fnote{{font-size:195px; fill:var(--ink-3); font-family:var(--mono); letter-spacing:16px;}}
svg.plan .dim{{stroke:var(--ink-3); stroke-width:22;}}
svg.plan .ext{{stroke:var(--ink-3); stroke-width:16;}}
svg.plan .tick{{stroke:var(--ink-3); stroke-width:34;}}
svg.plan .dtext{{font-size:210px; fill:var(--ink-2); font-family:var(--mono); letter-spacing:8px;}}
svg.plan .furn{{fill:none; stroke:var(--furn); stroke-width:40;}}
svg.plan .furnl{{stroke:var(--furn); stroke-width:30;}}
svg.plan .chair{{fill:none; stroke:var(--furn); stroke-width:34;}}
svg.plan .glaze{{stroke:var(--accent); stroke-width:60; opacity:.55;}}
</style></head><body>
<div class="sheet">
  <header>
    <div class="tt">
      <p class="eyebrow">Office fit-out &middot; proposed layout</p>
      <h1>30-Workstation Plan</h1>
      <p class="sub">Washrooms, balcony, duct, service shafts and main entry unchanged.</p>
    </div>
    <div class="meta">
      <div class="m"><div>Workstations</div><div>30</div></div>
      <div class="m"><div>Cabins</div><div>4</div></div>
      <div class="m"><div>Floor area</div><div>119.6 m&sup2;</div></div>
      <div class="m"><div>Units</div><div>mm</div></div>
    </div>
  </header>
  <div class="body">
    <div class="frame"><svg class="plan" viewBox="{VB}"
      xmlns="http://www.w3.org/2000/svg">{SVG}</svg></div>
    <aside>
      <section>
        <h2>Area schedule</h2>
        <table><tbody>{rows}
          <tr class="tot"><td>Total</td><td class="n"></td><td class="n">119.6</td></tr>
        </tbody></table>
      </section>
      <section>
        <h2>Key</h2>
        <div class="key">
          <div><span class="sw w"></span>New / retained partition</div>
          <div><span class="sw r"></span>No change &mdash; WC, balcony, shafts</div>
          <div><span class="sw o"></span>Open workspace</div>
          <div><span class="sw s"></span>Service &amp; support</div>
        </div>
      </section>
      <section>
        <h2>Workstation module</h2>
        <p class="note">Benching is <strong>1100 &times; 600</strong>, back to back,
        with 700 mm of seat-and-pass either side. Two double-sided rows of 12 plus
        one single-sided row of 6 against the south glazing gives
        <strong>30 desks</strong> in 65.5 m&sup2; &mdash; about 2.2 m&sup2; each
        including local circulation.</p>
      </section>
      <section>
        <h2>Note</h2>
        <p class="note">Dimensions scaled from the survey JPEG, accurate to about
        &plusmn;3%. Getting to 30 desks means the conference room drops to 13.7 m&sup2;
        and the cabins to 4.9 m&sup2; &mdash; both workable, both tighter than the
        earlier options.</p>
      </section>
    </aside>
  </div>
  <footer><span>Scale ~1:75 @ A2</span><span>All dimensions in mm</span>
    <span>Balcony &amp; washrooms &mdash; existing, no change</span></footer>
</div>
</body></html>
"""

open("/home/user/Demo/layouts/final_image.html", "w").write(HTML)
print("wrote", len(HTML))
