# Mathematical Prism: methodology article v1.1.0

This package includes the approved manuscript, LaTeX source, figures, references and selected reproducibility records. The earlier published v1.0.0 remains unchanged; v1.1.0 was also used as an earlier development identifier.

Read the [manuscript](publication/methodology_article_v3/ARTICLE_MANUSCRIPT.md), [LaTeX source](publication/methodology_article_v3/main.tex), [release notes](RELEASE_NOTES.md), [metadata](RELEASE_METADATA.md) and [privacy and rights review](PRIVACY_AND_RIGHTS_REVIEW.md). To compile, change to `publication/methodology_article_v3` and run `pdflatex main.tex` twice with the TeX packages listed in the reproducibility instructions. The author reports that the release PDF was compiled twice and visually inspected externally.

The source paths preserve the research workspace layout. `publication/methodology_article_v3/CLAIMS_AND_EVIDENCE.md` maps claims to the original records; the v3 `REPRODUCIBILITY_MANIFEST.csv` identifies frozen protocols, inputs, outputs, verification programs and mathematical proofs. Selected original task run results, including unsuccessful candidates and counterexamples, are retained.

The root `SHA256SUMS` inventories every file in this candidate except itself. See [REPRODUCIBILITY.md](REPRODUCIBILITY.md) for software, checks, execution precautions and missing dependencies; [LICENSING.md](LICENSING.md) explains the approved licenses and third-party limitations. The generic `bitcoin_research_v1/supervisor.py` and its `budget.py` dependency are included only as historical execution infrastructure; no Bitcoin prices or market data are included.

This package was assembled from an explicit allowlist. It excludes SSH files, credentials, personal configuration, internal task reports and unrelated private data. Pattern scans cannot prove absence of all private or third-party material. Independent scientific review remains outstanding.
