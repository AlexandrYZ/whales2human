"""The months at each place, heard and on the map, each as a multiple of its yearly mean -> months.svg. After when.py months and maps

    python3 picture.py"""

import numpy as np

import when

W, H, X, Y = 214, 118, 34, 26  # a panel, its left and upper margin
LETTERS = "JFMAMJJASOND"


def panel(place, region, years, chart, top, x0, y0):
    """Thin lines the years of the recorder, thick line their mean, broken line the map"""
    at = lambda v: [(x0 + X + i * (W - X - 12) / 11, y0 + Y + (H - Y - 18) * (1 - min(u, top) / top)) for i, u in enumerate(v)]
    path = lambda v: "M" + "L".join(f"{a:.1f} {b:.1f}" for a, b in at(v))
    rel = [a / a.mean() for a in years.values()]
    out = [f'<text x="{x0 + X}" y="{y0 + 16}" class="t">{place}</text>']
    for g in (0, 1, 2):
        if g <= top:
            y = at([g])[0][1]
            out.append(f'<path d="M{x0 + X} {y:.1f}H{x0 + W - 12}" class="g"/><text x="{x0 + X - 6}" y="{y + 4:.1f}" class="n" text-anchor="end">{g}</text>')
    out += [f'<path d="{path(a)}" class="y"/>' for a in rel]
    out += [f'<path d="{path(np.mean(rel, 0))}" class="h"/>', f'<path d="{path(chart / chart.mean())}" class="m"/>']
    out += [f'<text x="{a:.1f}" y="{y0 + H - 2}" class="n" text-anchor="middle">{LETTERS[i]}</text>' for i, (a, _) in enumerate(at(np.zeros(12)))]
    return "".join(out)


def draw(heard, density, region, path, columns=4):
    top = float(np.ceil(2 * max(a.max() / a.mean() for y in heard.values() for a in y.values())) / 2)
    rows = -(-len(heard) // columns)
    w, h = columns * W, rows * (H + 14) + 34
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="Helvetica, Arial, sans-serif" role="img"><title>Sperm whales by month at {len(heard)} recorders, heard and on the density map</title>',
           "<style>.t{font-size:13px;font-weight:600;fill:#1f2933}.n{font-size:10px;fill:#52606d}.g{stroke:#d9e2ec;stroke-width:1}.y{stroke:#7b9fc4;stroke-width:1;fill:none;opacity:.7}.h{stroke:#1f5fa8;stroke-width:2.6;fill:none}.m{stroke:#c2410c;stroke-width:2.2;fill:none;stroke-dasharray:6 4}</style>",
           f'<rect width="{w}" height="{h}" fill="#fff"/>']
    out += [panel(p, region[p], y, density[p], top, (i % columns) * W, 28 + (i // columns) * (H + 14)) for i, (p, y) in enumerate(heard.items())]
    out.append(f'<path d="M{X} 14h26" class="h"/><text x="{X + 32}" y="18" class="n">heard, mean of the years</text><path d="M{X + 180} 14h26" class="y"/><text x="{X + 212}" y="18" class="n">heard, each year</text><path d="M{X + 320} 14h26" class="m"/><text x="{X + 352}" y="18" class="n">density map. 1 = mean of the year at that place</text></svg>')
    path.write_text("".join(out) + "\n")


if __name__ == "__main__":
    draw(*when.load(), when.HERE / "months.svg")
