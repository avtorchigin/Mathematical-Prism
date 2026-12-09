# Audit of EXP-001–EXP-012

## TASK-003 trajectory-verifier diagnostic

The independent boundary trajectory verifier, its schema and limitations are documented in [BOUNDARY_TRANSITIONS](BOUNDARY_TRANSITIONS.md). Its small [fixture](../verification/certificates/task003-smoke.json) verifies only the explicit m=0 trajectories of 103 and 117; the [machine-readable run](../verification/results/task003-smoke-20261208.json) records the code and input hashes, run ID, UTC time, parameters, Python, platform, duration, and outcomes. Six small diagnostic tests check valid and invalid certificates. This is a verifier diagnostic, not EXP-013 or an independent replay of EXP-010–012, and it establishes no universal rule.

## TASK-002: finite theorems and computational premises

The proofs of THM-005–THM-008 are in [THEOREMS](THEOREMS.md). Their hypotheses are actual basin memberships. EXP-008 was independently recomputed for all 9,019 recorded pairs using direct trajectories and binary-string popcount; all reached the same known cycle. For EXP-010–012, the deductions below are conditional on correctness and completion of the historical runs as represented by the current programs and stored results. Current code hashes cannot establish the code version used historically; the large runs were not independently replayed.

- **EXP-008:** the code checks r=max(0,2ᵐ−m−5),…,2ᵐ for m=0…128. Thus all required nonzero boundary suffixes are checked, and r=0 is checked at m=0 but is missing for most m. Independently, 103→108→54→27→31→36→18→9→11→14→7 and 117→122→61→66→33→35→38→19→22→11→14→7, so both reach A2; repeated doubling proves equality and known-cycle attainment for r=0 at every m. Both prefixes have popcount 5. THM-007 therefore proves symmetry and known-cycle attainment for 2¹²⁹−1 = 680564733841876926926749214863536422911 distinct pairs across 0≤m≤128. Different m give different bit lengths. The 129 checks r=2ᵐ lie outside their respective suffix domains and are excluded from this count. No assertion for m>128 follows.
- **EXP-010:** 27 distinct seven-bit prefixes, m=0…256, and 922,578 directly checked boundary numbers are recorded with zero mismatches; the reconstructed boundary-set cardinalities agree with each recorded count. Under the historical-run premise, THM-006 classifies exactly 27·(2²⁵⁷−1) = 6252772818815074552872833190469147024076579171944590458130709536427309000556517 distinct numbers. Their different suffix lengths give different total bit lengths and the seven-bit prefixes are distinct. These are deductions, not direct trajectory checks of that many numbers and not universal rules.
- **EXP-011:** under the recorded-run premise, THM-005 justifies all suffixes through m=64 for the 25 A2 prefixes 65, 66, 67, 68, 69, 99, 100, 102, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 119, 120, 121, 122, 123, and SPECIAL prefixes 64, 98, 104, 118. No A1 prefix is accepted. The remaining 35 are MIXED and were stopped early; they are not classified by these three rules. For every accepted prefix, its saved checked count matches the complete required G-set cardinality through m=64.
- **EXP-012:** the stored tree has 971 accepted, pairwise prefix-free nodes at lengths 7…16; the recorded level-16 count is 12,619 MIXED nodes. Each accepted rule is finite-valid for suffix lengths m≤32 under the recorded-run premise. Therefore all accepted nodes are simultaneously applicable for total bit lengths 16…39 inclusive; the MIXED nodes remain unclassified. The recorded 61.4898681640625% is finite-test cylinder weight, not a universal or natural density.

The EXP-010 boundary counts and EXP-011 accepted-prefix boundary counts were independently reconstructed; the saved EXP-012 accepted nodes were checked for uniqueness and prefix-freeness. These structural checks do not independently certify all EXP-010–012 trajectories. The carry identities were additionally checked for p=1…127, m=0…7, and all allowed d; the proofs do not depend on these tests.

Source snapshot: `[project-root]`, 2026-12-07; copied programs and results are linked below. All 12 programs and all 14 JSON files were reviewed. JSON parsing, the sums and percentages of final counts, and the sums and percentages at checkpoints were checked. The data do not establish which code version was used for a historical run: the hashes below identify the current copies. Verification did not repeat the large runs.

| ID | Program / result | Recorded result and limitations |
|---|---|---|
| EXP-001 | [code](../hypotheses/MP-001/experiments/experiment_001.py), [JSON](../hypotheses/MP-001/results/experiment_001.json) | Independent search for repetition in each new trajectory with memoization; 1–100,000: A1 23,828, A2 76,172. No step limit: an unbounded trajectory may not terminate. |
| EXP-002 | [code](../hypotheses/MP-001/experiments/experiment_002.py), [JSON](../hypotheses/MP-001/results/experiment_002.json) | As EXP-001, 1–1,000,000: 192,877 and 807,123. |
| EXP-003 | [code](../hypotheses/MP-001/experiments/experiment_003.py), JSON [10⁶](../hypotheses/MP-001/results/experiment_003_1000000.json), [10⁸](../hypotheses/MP-001/results/experiment_003_100000000.json), [10⁹](../hypotheses/MP-001/results/experiment_003_1000000000.json) | A1 and A2 are seeded; on a repeat in another trajectory or at 100,000 steps, the program writes an anomaly and stops. The 10⁹ record gives A1 197,805,604 and A2 802,194,396. This is not an independent search for all cycles. |
| EXP-004 | [code](../hypotheses/MP-001/experiments/experiment_004.py), [JSON](../hypotheses/MP-001/results/experiment_004_134217728.json) | Through 2²⁷ inclusive, 28 checkpoints 2⁰…2²⁷; D1(2²⁷)=18.62310916185379%. Seeded classification and finite sequence. |
| EXP-005 | [code](../hypotheses/MP-001/experiments/experiment_005.py), [JSON](../hypotheses/MP-001/results/experiment_005_16777216.json) | Through 2²⁴; 193 unique checkpoints at scale increments of 1/16; adjacent intervals share a boundary. |
| EXP-006 | [code](../hypotheses/MP-001/experiments/experiment_006.py), [JSON](../hypotheses/MP-001/results/experiment_006_16777216.json), [log](../logs/experiment_006.log) | Through 2²⁴; 1,025 unique checkpoints at increments of 1/256; totals A1 3,123,564 and A2 13,653,652 agree with EXP-005. At a power of two the normalized coordinate is 1 on the next scale. |
| EXP-007 | [code](../hypotheses/MP-001/experiments/experiment_007.py), [JSON](../hypotheses/MP-001/results/experiment_007.json) | k=12…23; 262,080 pairs, 100% matching; n in (103·2ᵏ/64,104·2ᵏ/64], shift 7·2ᵏ/32. This is a sample, not a general symmetry. |
| EXP-008 | [code](../hypotheses/MP-001/experiments/experiment_008.py), [JSON](../hypotheses/MP-001/results/experiment_008.json) | m=0…128, r from max(0,2ᵐ−m−5) through 2ᵐ inclusive; 9,019 distinct pairs, zero mismatches. r=2ᵐ is not an m-bit suffix. |
| EXP-009 | [code](../hypotheses/MP-001/experiments/experiment_009.py), [JSON](../hypotheses/MP-001/results/experiment_009.json) | All 64 prefixes 64…127 and all 1,024 suffixes: 65,536 numbers; seven groups have matching signatures and matching popcounts. Two groups have nonconstant signatures; other values of m were not tested. |
| EXP-010 | [code](../hypotheses/MP-001/experiments/experiment_010.py), [JSON](../hypotheses/MP-001/results/experiment_010.json) | 27 selected prefixes, m=0…256, only zero and boundary suffixes; 922,578 distinct numbers, zero disagreements with the selected rules. This is not an exhaustive enumeration of suffixes up to 256 bits. |
| EXP-011 | [code](../hypotheses/MP-001/experiments/experiment_011.py), [JSON](../hypotheses/MP-001/results/experiment_011.json) | 64 prefixes, m≤64, with early exit once all three rules are rejected; A2 25, SPECIAL 4, MIXED 35. Accepted boundary checks extend to all suffixes in this finite range by THM-005, subject to the computational premise. |
| EXP-012 | [code](../hypotheses/MP-001/experiments/experiment_012.py), [JSON](../hypotheses/MP-001/results/experiment_012.json) | Adaptive tree: prefix lengths 7…16, m≤32, boundary suffixes only. At 16 bits, MIXED 12,619, recorded coverage 61.4898681640625%; see [PREFIX_CLASSIFIER](PREFIX_CLASSIFIER.md) for interpretive limitations. |

## Correctness and reproducibility

EXP-001/002 actually discover cycles through repetition, unlike the seeded cycles in EXP-003–012. If the relevant program terminated with the displayed totals and executed correctly, memoization preserves classification: each recorded value follows the computed trajectory to a known cycle or a previously correctly classified value. This is a conditional assessment of the method, not verification that the run occurred or of every step in the billion-number computation. EXP-003–006 stop without writing a final JSON on an anomaly, but an older file with the same name may remain; other results are also overwritten on rerun. On an anomaly, EXP-007–012 raise an exception without a complete log of the original start and path. EXP-001/002 are not guaranteed to stop on an unbounded trajectory. No seed is required: the programs are deterministic.

An independent implementation without memoization, counting ones via the binary string, checked 1…100,000: 23,828 and 76,172, matching EXP-001. The five cycle transitions were checked directly. This is not an independent verification of 10⁹. All JSON files were parsed; the sums and percentages of totals and checkpoints were checked. The 9,019 unique pairs in EXP-008 and 922,578 unique numbers in EXP-010 were determined by recounting the sample parameters. Agreement between EXP-002 and EXP-003 at 10⁶ and between EXP-005 and EXP-006 at 2²⁴ is consistency of records, not independent reproduction.

The JSON files lack unique run IDs, dates, Python versions, code hashes, platform information, and most environment parameters; elapsed time and some parameters are present. Code-to-result attribution is based on names and contents, not a hash saved at run time. Historical scripts should not be rerun directly because they may overwrite existing results; first direct output to a new isolated directory and record metadata. Resource-intensive runs require separate approval.

## SHA-256 of current copies

The following identify current files, not proof that they match the versions used in historical runs.


- `experiment_001.py`: `9ccbf44cf959e0ea8bb36a2533d72e9f1d58ef53bd87eec8edf4c79370e75849`
- `experiment_002.py`: `5f1974a42df4465f4f81564de1bd10c8d38744dc75d84daaf6ee98d37daf872a`
- `experiment_003.py`: `79326cce421f76a260ec0cdc9b55c3cc122b7da7b8b2bdbde72ed97ce34e60ef`
- `experiment_004.py`: `a1bde135e24a0dcdd3b92cffab4b2b04a72bd883b3507105cab1ac613ea3282c`
- `experiment_005.py`: `a9137de6ac132427fb59cd0d3096f03066e980dfb5012e5ad4eb5eecac180e49`
- `experiment_006.py`: `3793c6e0e4fe7c62eab01b727c28335561580a93668f2c8cae3cd022db841351`
- `experiment_007.py`: `ba73a92d412685ebed274d5f63d1c5d035e32c0b29aa7552250948f79787aea4`
- `experiment_008.py`: `a2774e0005aee7bf26f91231a270af309582c9b2ec52754cc241ed15b1165f34`
- `experiment_009.py`: `5d0ebfab9203c76fbd0eca86a2a4e7dd8bc04d16160917f2cb5f7046cac454d0`
- `experiment_010.py`: `fff653b2344adef68c620d69dba7dcbbf4d245cd8b157874aaa09377fb0f29df`
- `experiment_011.py`: `96f43c8bf77d5bcfd4858c8810fd6b7be4b8516cfecba36fd14f41b880c2a1d5`
- `experiment_012.py`: `98bda4508ac3565bb1adb7ff24009a6543f28ad5775422e4eb8b1636e91994d0`
- `experiment_001.json`: `11b3012e41bd96d76d54bc114f367c5cef899d4131b008058096245829d703d5`
- `experiment_002.json`: `646f284a0d213e04906a66ac64463a5c4f4234b41f692805127bca742e472ecb`
- `experiment_003_1000000.json`: `1288325e06ada69b5cd024e4ec339de77e413b70e459330827cbf90d2eda117c`
- `experiment_003_100000000.json`: `18236d325ae8f15487fdaebd6a746cc7c080924e229e1e49791f7d79d2736fcf`
- `experiment_003_1000000000.json`: `18417079f926f615b5f7670f6a47db0077ac7cc616ce8b70358dcd4819f7f52e`
- `experiment_004_134217728.json`: `dbfbcf97f6c0f323af2d04d1fddd50b4024f224b0c3450f80c6a87c93e727015`
- `experiment_005_16777216.json`: `10f0bae581535ce942e413b797299a12d09e1e1383f8b95ea63b75ae2fa99b30`
- `experiment_006_16777216.json`: `ca5793bfc486dd7ba53e1fe1bb2b622b6647244cff2575ec7d147bd82f5c1cc1`
- `experiment_007.json`: `5a6d1dfabe83edeb60e428dbe217fdadf028bce1631cc69ad2aa0293435debf3`
- `experiment_008.json`: `b58e558ccffca57350e1ab88cef25f6ac04a54b9fd2f3cba2725277ef76c3b46`
- `experiment_009.json`: `0b4b32613892255c0101b222ab3dd0800f57f131fadcc114b49edd5c1ecdec8a`
- `experiment_010.json`: `72788f9c868dd47b9acb753bb06bb487dd157c3805576ea17af6f2cebd4f4a0f`
- `experiment_011.json`: `da2460bbb2f064182015ac6a00747cc9721c4bb8306aacb4b29effd19224f9fc`
- `experiment_012.json`: `643dbdd2c9466130329f15ee3b8ccacf464afa8b2274b1631f1fb7af9b68dc97`
