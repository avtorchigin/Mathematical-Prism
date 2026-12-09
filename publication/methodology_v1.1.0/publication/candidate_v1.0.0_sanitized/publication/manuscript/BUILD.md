# Manuscript build and figure reproduction

The primary manuscript is [main.tex](main.tex); [ARTICLE.md](ARTICLE.md) is a readable companion. From this directory, with a working TeX distribution containing pdflatex, amsmath, booktabs, geometry, hyperref, TikZ and PGFPlots:

```text
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

The bibliography is embedded with visible URLs and DOIs; BibTeX is not required. The complete proof appendix is in appendix.tex. Seven native vector TikZ/PGFPlots figures are included directly from figures/figures.tex; separate SVGs are also provided. The compilation ZIP contains the generated figure source and needs no external data. To regenerate both figure formats from the recorded JSON in the full repository, from the project root run:

```text
python publication/manuscript/generate_figures.py
python publication/manuscript/generate_figures_tex.py
```

The generators use only the Python standard library. Lines connect recorded data points and are visual guides. Inspect the typeset PDF manually before submission. No TeX engine was available locally or on the checked project device during v1.0.0 preparation; PDF compilation and visual inspection remain necessary. The long figure-generator filename has discretionary line-break points, but the typeset fix has not been tested with a TeX engine. The source and figures require independent mathematical and editorial review.
