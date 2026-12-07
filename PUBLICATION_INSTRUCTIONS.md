# Publication instructions — after separate authorization

No publication has been performed or authorized by this document. The author has approved the manuscript, its presentation, licensing policy, and open-science principles. Publication or upload still requires separate explicit authorization. Complete the remaining scientific, privacy, and third-party rights checks before release.

## 1. Review and compile

1. Independently review all definitions, proofs, numerical claims, bibliography, figure captions and disclosures. Resolve the incomplete prior-art search and confirm ORCID ownership.
2. Extract the manuscript ZIP into a clean directory, compile `main.tex` with a standard TeX installation including TikZ/PGFPlots, and inspect every page, figure, reference, DOI and URL. No PDF was compiled in the preparation environment.
3. Review the repository candidate, its internal SHA-256 manifest and the external archive hashes. Recheck all file contents for credentials, private paths, third-party rights, and personal data. The author has approved MIT for original software and CC BY 4.0 for original research material. Confirm the scope and third-party rights in LICENSING.md; no further license-selection approval is required.

## 2. GitHub

1. Only after explicit authorization, create a new repository from the reviewed candidate with no imported private Git history. Select the intended visibility and verify every file before changing visibility or pushing.
2. Retain the approved license files and metadata; confirm every link and checksum and create a reviewed version tag.
3. Draft the release, attach only approved assets, and publish the release only when authorized. See [GitHub: create a repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository) and [manage releases](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository).

## 3. Zenodo

1. Only after explicit authorization, connect the chosen account and enable the approved repository in Zenodo, or prepare a reviewed direct deposit. Enabling integration can cause subsequent releases to be ingested automatically; verify visibility and settings first. See [Zenodo: enable a repository](https://help.zenodo.org/docs/github/enable-repository/).
2. Review title, author, ORCID, release version, descriptions, resource type, licenses and uploaded files before making a record public. Zenodo supports multiple licenses: explicitly register both MIT and CC BY 4.0 and their respective material scopes; do not rely on a default CC BY license for the whole mixed-license package. The v1.0.0 .zenodo.json describes the split but deliberately omits its single-license field; confirm both licenses in the deposit interface and resolve any integration limitation before release. If both `.zenodo.json` and `CITATION.cff` are present, Zenodo's GitHub integration uses `.zenodo.json` metadata; see [Zenodo metadata guidance](https://help.zenodo.org/docs/github/describe-software/).
3. After an authorized release is archived, confirm the record and assigned version DOI against the actual files and metadata. No DOI is preassigned here; do not invent one.

## 4. ORCID

After a real work or DOI exists and the author has authorized the update, sign in to ORCID, open Works, select Add, and import the work by DOI or enter it manually. Verify the record and visibility; see [ORCID: add works](https://support.orcid.org/hc/en-us/articles/360006973133-Add-works-to-your-ORCID-record). The supplied ORCID passes a checksum but its owner has not been independently verified by this audit.
