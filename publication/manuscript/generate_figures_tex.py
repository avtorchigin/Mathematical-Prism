"""Generate native TikZ/PGFPlots figure source from recorded data."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RESULTS = ROOT / "hypotheses" / "MP-001" / "results"
OUT = Path(__file__).resolve().parent / "figures" / "figures.tex"


def load(name):
    return json.loads((RESULTS / name).read_text(encoding="utf-8"))


def coords(values):
    return " ".join(f"({float(x):.12g},{float(y):.12g})" for x, y in values)


def graph(title, label, xlabel, ylabel, series, options=""):
    lines = [r"\begin{figure}[htbp]\centering", r"\begin{tikzpicture}",
             r"\begin{axis}[width=0.9\textwidth,height=6cm,grid=major,"
             + f"title={{{title}}},xlabel={{{xlabel}}},ylabel={{{ylabel}}},"
             + r"legend style={font=\small},"
             + options + "]"]
    for name, points in series:
        lines.append(r"\addplot+[mark=*,mark size=1pt] coordinates {" + coords(points) + "};")
        lines.append(r"\addlegendentry{" + name + "}")
    lines += [r"\end{axis}\end{tikzpicture}",
              r"\caption{" + title + r" Lines connect recorded data points only.}",
              r"\label{fig:" + label + "}", r"\end{figure}"]
    return "\n".join(lines)


blocks = []
blocks.append(r"""\begin{figure}[htbp]\centering
\begin{tikzpicture}[>=stealth, every node/.style={font=\small}]
\node (a1) at (0,0) {$1$}; \node (a2) at (1.7,0) {$2$};
\draw[->,bend left=25] (a1) to (a2); \draw[->,bend left=25] (a2) to (a1);
\node (b1) at (4,0) {$5$}; \node (b2) at (5.7,0) {$7$}; \node (b3) at (7.4,0) {$10$};
\draw[->] (b1) -- (b2); \draw[->] (b2) -- (b3);
\draw[->,bend left=35] (b3) to (b1);
\end{tikzpicture}
\caption{The two known cycles. A representative verified trajectory is $103\to108\to54\to27\to31\to36\to18\to9\to11\to14\to7$.}\label{fig:cycles}
\end{figure}""")
d = load("experiment_004_134217728.json")["checkpoints"]
blocks.append(graph("Recorded dyadic basin proportions (EXP-004)", "density",
                    r"$k$ for $N=2^k$", "Proportion (percent)",
                    [("A1", [(x["power"], x["percentage_1"]) for x in d]),
                     ("A2", [(x["power"], x["percentage_2"]) for x in d])],
                    "ymin=0,ymax=100,"))
d = load("experiment_005_16777216.json")["checkpoints"]
blocks.append(graph("Recorded scale profiles (EXP-005)", "scale",
                    r"$x=N/2^k$", "A1 proportion (percent)",
                    [(f"$k={k}$", [(x["normalized_n"], x["percentage_1"])
                                  for x in d if x["power"] == k]) for k in (20, 21, 22)],
                    "xmin=1,xmax=2,ymin=0,ymax=40,"))
d = load("experiment_007.json")["results"]
blocks.append(graph("Sampled prefix-pair agreement (EXP-007)", "symmetry",
                    r"$k$", "Matching sampled pairs (percent)",
                    [("Matches", [(x["power"], x["match_percentage"]) for x in d])],
                    "ymin=0,ymax=100,"))
d = load("experiment_012.json")["summary"]
blocks.append(graph("Finite-test cylinder weight (EXP-012)", "coverage",
                    "Prefix length", "Accepted cylinder weight (percent)",
                    [("Finite test", [(x["prefix_bits"], x["coverage_percentage"]) for x in d])],
                    "ymin=0,ymax=100,"))
blocks.append(r"""\begin{figure}[htbp]\centering
\begin{tikzpicture}[>=stealth, every node/.style={font=\small}]
\node[draw,rounded corners] (a) at (0,0) {MP-005};
\node[draw,rounded corners] (b) at (3,0) {MP-003};
\node[draw,rounded corners] (c) at (6,0) {MP-002};
\draw[->,thick] (a) -- (b); \draw[->,thick] (b) -- (c);
\end{tikzpicture}
\caption{Proven implications; none of the five conjectures is thereby proved.}\label{fig:implications}
\end{figure}""")
blocks.append(r"""\begin{figure}[htbp]\centering
\begin{tikzpicture}[>=stealth, every node/.style={font=\small,align=center}]
\node[draw,rounded corners] (g) at (0,0) {Boundary hypotheses\\for all required $m$};
\node[draw,rounded corners] (e) at (-3,-1.7) {Even interior suffix\\reduce $m$};
\node[draw,rounded corners] (o) at (3,-1.7) {Odd interior suffix\\increase $r$, no carry};
\node[draw,rounded corners] (b) at (0,-3.4) {Basin invariance\\and induction};
\draw[->] (g) -- (e); \draw[->] (g) -- (o);
\draw[->] (e) -- (b); \draw[->] (o) -- (b);
\end{tikzpicture}
\caption{Finite boundary-reduction proof scheme.}\label{fig:boundary}
\end{figure}""")
OUT.write_text("\n\n".join(blocks) + "\n", encoding="utf-8")
print("Generated seven embedded native vector figures.")
