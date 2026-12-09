"""Generate deterministic SVG figures from recorded Mathematical Prism data."""
import json
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[2]
RESULTS = ROOT / "hypotheses" / "MP-001" / "results"
OUT = Path(__file__).resolve().parent / "figures"
OUT.mkdir(exist_ok=True)


def data(name):
    return json.loads((RESULTS / name).read_text(encoding="utf-8"))


def svg(name, title, elements):
    body = "".join(elements)
    text = ('<svg xmlns="http://www.w3.org/2000/svg" width="900" height="500" viewBox="0 0 900 500">'
            '<rect width="900" height="500" fill="white"/>'
            '<style>text{font-family:Arial,sans-serif;fill:#172b3a} .axis{stroke:#334e68;stroke-width:1.5} '
            '.grid{stroke:#dbe4ea;stroke-width:1} .curve{fill:none;stroke-width:3}</style>'
            f'<title>{escape(title)}</title>'
            f'<text x="450" y="34" text-anchor="middle" font-size="21">{escape(title)}</text>'
            f'{body}</svg>\n')
    (OUT / name).write_text(text, encoding="utf-8", newline="\n")


def plot(name, title, series, xmin, xmax, ymin, ymax, xlabel, ylabel):
    left, top, width, height = 88, 65, 740, 330
    def X(x): return left + (x-xmin)*width/(xmax-xmin)
    def Y(y): return top + height - (y-ymin)*height/(ymax-ymin)
    e = []
    for i in range(6):
        x=xmin+(xmax-xmin)*i/5
        y=ymin+(ymax-ymin)*i/5
        e += [f'<line class="grid" x1="{X(x):.2f}" y1="{top}" x2="{X(x):.2f}" y2="{top+height}"/>',
              f'<line class="grid" x1="{left}" y1="{Y(y):.2f}" x2="{left+width}" y2="{Y(y):.2f}"/>',
              f'<text x="{X(x):.2f}" y="{top+height+23}" text-anchor="middle" font-size="13">{x:.2g}</text>',
              f'<text x="{left-10}" y="{Y(y)+4:.2f}" text-anchor="end" font-size="13">{y:.3g}</text>']
    e += [f'<line class="axis" x1="{left}" y1="{top+height}" x2="{left+width}" y2="{top+height}"/>',
          f'<line class="axis" x1="{left}" y1="{top}" x2="{left}" y2="{top+height}"/>',
          f'<text x="458" y="459" text-anchor="middle" font-size="16">{escape(xlabel)}</text>',
          f'<text x="20" y="230" transform="rotate(-90 20 230)" text-anchor="middle" font-size="16">{escape(ylabel)}</text>']
    for j,(label,points,color) in enumerate(series):
        coords=" ".join(f"{X(x):.2f},{Y(y):.2f}" for x,y in points)
        e.append(f'<polyline class="curve" stroke="{color}" points="{coords}"/>')
        for x,y in points:
            e.append(f'<circle cx="{X(x):.2f}" cy="{Y(y):.2f}" r="2.5" fill="{color}"/>')
        e.append(f'<text x="{left+10+j*180}" y="426" font-size="13" fill="{color}">{escape(label)}</text>')
    svg(name,title,e)


d=data("experiment_004_134217728.json")["checkpoints"]
plot("binary_density.svg","Recorded dyadic basin proportions (EXP-004)",
     [("A1",[(x["power"],x["percentage_1"]) for x in d],"#126782"),
      ("A2",[(x["power"],x["percentage_2"]) for x in d],"#c8553d")],
     0,27,0,100,"k for N = 2^k","Basin proportion (%)")

d=data("experiment_005_16777216.json")["checkpoints"]
colors=["#126782","#c8553d","#728c32"]
series=[]
for k,c in zip((20,21,22),colors):
    points=[(x["normalized_n"],x["percentage_1"]) for x in d if x["power"]==k]
    series.append((f"k = {k}",points,c))
plot("scale_similarity.svg","Recorded scale profiles (EXP-005)",series,1,2,0,40,
     "Normalized x = N / 2^k","A1 proportion among 1...N (%)")

d=data("experiment_007.json")["results"]
plot("prefix_symmetry.svg","Recorded matches for a prefix-pair sample (EXP-007)",
     [("matches",[(x["power"],x["match_percentage"]) for x in d],"#126782")],
     12,23,0,100,"k","Matching sampled pairs (%)")

d=data("experiment_012.json")["summary"]
plot("finite_coverage.svg","Finite-test tree coverage (EXP-012)",
     [("accepted cylinder weight",[(x["prefix_bits"],x["coverage_percentage"]) for x in d],"#c8553d")],
     7,16,0,100,"Prefix length","Finite-test cylinder weight (%)")

def box(x,y,w,h,lines,color="#dcecf2"):
    out=[f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{color}" stroke="#126782" stroke-width="2"/>']
    for i,line in enumerate(lines):
        out.append(f'<text x="{x+w/2}" y="{y+30+24*i}" text-anchor="middle" font-size="17">{escape(line)}</text>')
    return out

e=[]
e+=box(70,95,300,90,["A1 cycle","1 -> 2 -> 1"])
e+=box(520,95,300,90,["A2 cycle","5 -> 7 -> 10 -> 5"])
e+=box(70,250,750,95,["Representative recorded-check trajectories:",
                       "103 -> 108 -> 54 -> 27 -> 31 -> 36 -> 18 -> 9 -> 11 -> 14 -> 7"])
e.append('<text x="450" y="410" text-anchor="middle" font-size="15">Every arrow is one exact application of T.</text>')
svg("cycles_trajectories.svg","Known cycles and a representative trajectory",e)

e=[]
e+=box(80,165,190,75,["MP-005"],"#dcecf2")
e+=box(355,165,190,75,["MP-003"],"#dcecf2")
e+=box(630,165,190,75,["MP-002"],"#dcecf2")
e += ['<text x="312" y="213" text-anchor="middle" font-size="35">→</text>',
      '<text x="587" y="213" text-anchor="middle" font-size="35">→</text>',
      '<text x="450" y="308" text-anchor="middle" font-size="16">Proven implications; all five conjectures remain open.</text>',
      '<text x="450" y="342" text-anchor="middle" font-size="16">No implication to or from MP-001 or MP-004 is asserted here.</text>']
svg("conjecture_implications.svg","Proven logical relationships",e)

e=[]
e+=box(70,100,760,68,["Check boundary G(p,m) for each required m"])
e+=box(70,215,350,90,["Even interior suffix","halve -> shorter suffix"])
e+=box(480,215,350,90,["Odd interior suffix","increase r without carry"])
e+=box(190,365,520,65,["Basin invariance -> finite classification"])
e += ['<text x="245" y="200" text-anchor="middle" font-size="25">↓</text>',
      '<text x="655" y="200" text-anchor="middle" font-size="25">↓</text>',
      '<text x="450" y="347" text-anchor="middle" font-size="25">↓</text>']
svg("boundary_reduction.svg","Boundary reduction: induction scheme",e)
print("Generated 7 SVG figures from recorded JSON and verified transitions.")
