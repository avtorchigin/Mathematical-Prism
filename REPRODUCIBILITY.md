# Reproducibility — draft

Historical EXP-001–EXP-012 programs and JSON are preserved in separate experiment and result directories. Historical scripts may overwrite fixed result names: copy the code into an isolated working tree and redirect outputs to fresh paths before rerunning. Historical metadata do not consistently record dates, software versions, code hashes or unique run IDs, so a present code hash does not prove which version produced an old JSON.

The independent boundary verifier validates each explicitly supplied trajectory without assuming that all positive integers reach the known cycles. Run its small tests and fixture from the repository root:

```text
python -m unittest discover -s verification -p test_boundary_certificates.py -v
python verification/verify_boundary_certificates.py verification/certificates/task003-smoke.json --output NEW-UNIQUE-RESULT.json
python publication/manuscript/generate_figures.py
```

Use a new output file on every run. The verifier establishes only the listed boundary trajectories, not completeness or universal coverage. The historical billion-number and large boundary runs have not all been independently replayed. Record full provenance for any new run and obtain approval before resource-intensive work.
