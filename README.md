# Four-gate audit of 22 selected notes from `anthropics/crypto-notes`

> Method & runnable diagnostic → [pangkeng123/four-gate-audit](https://github.com/pangkeng123/four-gate-audit)
> (`python -m vdiag examples/milksad_min.json --human`, `llms.txt`, `SKILL.md`, `docs/G4_CHECKLIST.md`).

This repository applies the four-gate audit of null-distribution misspecification from
[pangkeng123/four-gate-audit](https://github.com/pangkeng123/four-gate-audit)
to the 22 notes that a prior relevance pass shortlisted from
[anthropics/crypto-notes](https://github.com/anthropics/crypto-notes) (222 numbered research notes, 000001–000222).

> **Positioning — read this first.** This is a **self-audit of the author's own shortlist**, not an
> evaluation of the correctness of Anthropic's 222 research notes. All mathematical results in those
> notes stand untouched. The single question asked here is: *can any of these 22 notes be used as a
> component of the author's `V_diag` workflow?* Every rejection is a statement about scope and
> mechanism fit, not about whether a theorem is valid. The substantive corrections in this repository
> are retractions of the author's own earlier relevance matches and integration routes.

Scope: **22 notes only** (10 S-tier + 12 A-tier selected by relevance to the author's own method,
not a random sample from the 222; no conclusion here generalizes to the full repository). This is
not a review of all 222 notes, and not an endorsement or critique of Anthropic. It is a worked
example of using the fourth gate on material that is itself presented "as is", without peer review.

## Background: the four gates

From `manuscript/manuscript.tex` in `four-gate-audit`, ordered by increasing cost; failure at any gate
stops the screen.

| Gate | Name | Criterion | Yardstick |
|---|---|---|---|
| G1 | Statistical significance | BH-FDR ≤ q (q = 0.05); BY or max-T reported in parallel under dependence | internal: observed counts `c` and assumed null `q` |
| G2 | Split-half stability | Pearson correlation of residual vectors from two random halves, `r > 0.20` | internal: same sample split in two |
| G3 | Substantive magnitude | `V_norm = sqrt(chi^2 / (k-1)) >= V_norm*` (calibrated, not the fixed `V = sqrt(chi^2/n)`) | internal: monotone transform of the same chi-square |
| G4 | Mechanism validity | The null distribution is derived from the correct data-generating mechanism | **external**: mechanism facts |

The companion paper `manuscript/oracle_free_diagnostic.tex` defines the oracle-free pooled diagnostic
`V_diag`, with analytic level-alpha threshold `v_alpha = sqrt(chi^2_{k-1,1-alpha}/(k-1))`,
noncentrality `lambda = m n Delta(q', q)`, and a design-effect correction for equicorrelated tests.
Its real-data case is 57 public weak secp256k1 private keys (Milk Sad), `m = 32` byte positions,
`k = 256` cells.

G1–G3 are self-contained checks once a null `q` is given. G4 is not: verifying that `q` came from the
right generating mechanism requires information outside `q` itself. The source paper calls such
mechanism checks *oracle procedures* and states that locating and correcting the source of a `V_diag`
flag still requires subject-matter investigation. Hence "external yardstick" is a design feature,
not a missing criterion.

## Result summary

All 22 notes clear G1. **3 clear all four gates**; 19 are out of scope for integration into `V_diag`.

| Sequential stop | Count | Notes |
|---|---|---|
| Pass (all four) | 3 | 000037, 000011, 000131 |
| G2 | 1 | 000090 |
| G3 | 16 | 000133, 000188, 000093, 000210, 000130, 000140, 000128, 000208, 000187, 000141, 000059, 000060, 000095, 000082, 000211, 000199 |
| G4 | 2 | 000091, 000201 |

### The three that pass

None of the three adds a runnable diagnostic statistic or a sample-size formula to `V_diag`.
They pass in their role as **mechanism-level evidence and delivery format**:

- **000037** (*Neither dual distance nor expansion makes noisy 3-XOR hard*) — counterexample library.
  Two explicit systems satisfy dual-distance / expansion conditions yet remain easy to test; the
  rank ≤ flips global test is oracle-free. Its stated assumptions (canceling rank-1 matrices) and
  unresolved range (noise 3/16 to 1/2) are explicit, with Lean proofs and code. Supports the claim
  that FDR, stability and effect size are no substitute for a correct null.
- **000011** (*Notes on a design for a Bitcoin cryptography upgrade*) — delivery template for G4.
  Mechanism–assumption–validity-scope listing, 156 minimal breaking test vectors, `check.sh`, and an
  explicit statement that the analysis targets a specific proposal and is not valid for later revisions.
- **000131** (*The black-box hypothesis is false under standard assumptions*) — theoretical backing
  for G4: reading the circuit and querying it are not equivalent. Self-limited to a contrived property
  and a running-time saving only.

Together they form the skeleton of the fourth gate: motivation (000037), necessity (000131),
and engineering delivery (000011).

### Representative out-of-scope findings

- **000090** stops at G2. Its "57% vs 7%" break-count comparison classifies designs with language
  models that had seen the schemes and their outcomes; overruling trapdoor cases changes the rates to
  45% vs 10%, the 2026 blind check is inconclusive, and generic designs are not independent (over half
  are lattice-based). This is the batch / post-selection failure mode of G2 in real data.
- **000091** stops at G4. It has Lean proofs, a Rust implementation and simulations, but requires a
  monotone error / attacker process. A static distributional misspecification in a fixed weak-PRNG
  sample is not monotone. Passes G1–G3, killed only by the mechanism gate.
- **000201** passes as an argument ("all linear / moment constraints can be fooled") but its ripple
  test stops at G4: ripples are tied to distance histograms and inner-product structure, which byte
  categorizations do not provide.
- **16 notes stop at G3** in two ways: unusable constants or cost (000133: `2^54` combinations near
  alpha = 0.51, beta = 0.49; 000210: exponent > 10^13; 000211: `C = (2k)^(2k)`; 000141: `k` bound
  around 13 million for three-bit constraints; 000199: `log n` above ten million), or no isomorphic
  interface to `V_diag` (000128, 000208, 000059, 000082, 000095, 000060, 000188, 000130, 000199,
  000093). Three earlier relevance matches — 000128, 000208, 000059 — are overturned here as
  verbal associations rather than mathematical links. In particular, the noise threshold
  `rho = 1/(11 d^2)` in 000208 drives structure *to* the random distribution (Delta -> 0), the
  opposite direction from detecting misspecification.

## Why G4 is a human-adjustable external yardstick (and why that is not circular)

G4 is set by a person from domain facts, not computed from the data. Passing it means "not contradicted
by the mechanism record currently written down and checked", not "true". If the stated mechanism M is
wrong, G4 will still pass a wrong null. That is why the mechanism–assumption–validity-scope record
must be explicit, and why the chain has to terminate at raw evidence rather than at someone's claim:
the 57 raw Milk Sad keys, the weak PRNG implementation, and matched CSPRNG / hashed-address controls.

This also makes the audit recursive in a benign sense: the 22 notes are audited with the four gates;
once any of them is cited in the audit author's own paper, that note becomes audit material again and
must clear G4 on its own mechanism assumptions. Recursion stops at the raw data, not at a citation:
it is not circular reasoning, because there is an external termination point.

## G4 addendum (16 notes stopped at G3)

The main report stops at G3 for the 16 notes above, per the sequential rule ("failure at any gate stops
the screen"). `g4_addendum.html` answers a counterfactual question without changing those stop
positions: **if G3 were waved through, what would G4 say?**

G4 requires four external yardsticks, all from the Milk Sad data field rather than from the notes:

- **M1 mechanism facts** — the weak PRNG that produced the 57 raw secp256k1 keys (byte 0 occurs in
  77.2% of keys at positions 0–2, 78.9% at position 3, 50.9% at position 4, 8.8% at position 7).
- **M2 derived null `q_M`** — the deviation from uniform `q` is a systematic, aligned excess of zero
  bytes; `V_diag` = 5.92 / 6.10 / 5.74 against thresholds 1.07 / 1.29 / 1.39, `lambda = m n Delta(q', q)`,
  `m = 32`, `k = 256`.
- **M3 independent controls** — CSPRNG and hashed-address controls are not flagged.
- **M4 object type** — static distributional misspecification on a fixed finite sample (`n = 57`) of
  categorical counts; not an iterative attacker, not a black-box circuit/hash query, not a multiparty
  protocol, not a constraint-satisfaction problem.

Result: **16/16 are out of scope for `V_diag` integration; 0 re-enter the diagnostic chain.**
Fourteen have a randomness/null model that is not isomorphic to M1–M4 (e.g. 000133 decides the distance between two circuits
rather than evaluating one null against counts; 000208 drives structure *to* the random distribution;
000095 concerns collision search on a black-box hash while the 57 keys are already known; 000199 deals
with Byzantine coin-flip budgets while `V_diag` already has a design-effect correction and direct
AUC = 1.00 evidence under 30% interfering sparse tests). Two retain limited citing value outside the
diagnostic chain: 000093 as a template for proving a null expectation, and 000208 only as a parameter
for a reverse noise-injection stress test. No theorem in those 16 notes is claimed to be incorrect.

With this addendum, the G4 column of the main report has no blanks left across all 22 notes.

## Corrected integration plan

- **Keep** 000011's G4 checklist and minimal-breaking-vector format; use 000037 and 000131 as
  argumentation in the section on why mechanism checking cannot be replaced.
- **Hold** 000201's ripple test until a verifiable "true code constraint" and high-order structure
  are defined for byte counts.
- **Withdraw** the earlier plan to borrow 000133 / 000140 / 000210 for diagnostic enhancement,
  000091 for early warning, and 000188 / 000130 for sample sizing and contamination control.
  `V_diag`'s analytic threshold `v_alpha`, noncentrality `lambda = m n Delta`, and design-effect
  correction are self-sufficient.

## Files

- `audit_report.html` — full 22-row per-gate audit report with filter controls (English).
- `g4_addendum.html` — G4 addendum for the 16 notes stopped at G3, with per-note mechanism verdicts (English).
- `audit_report_zh.html`, `g4_addendum_zh.html` — Chinese archives of both reports.
- `build_audit.py` — generator script containing all 22 per-gate verdicts.
- `build_g4_addendum.py` — generator script containing the 16 G4 addendum verdicts.
- `cards.json` — structured reading cards for the 222 notes, used by both scripts for titles and URLs.

To regenerate both reports: `python build_audit.py && python build_g4_addendum.py` in this directory
(with `cards.json` alongside).

## Provenance and license

- Method: [pangkeng123/four-gate-audit](https://github.com/pangkeng123/four-gate-audit) (MIT).
- Audited material: [anthropics/crypto-notes](https://github.com/anthropics/crypto-notes),
  dual-licensed MIT / CC0 1.0, explicitly presented "as is" without warranty; that repository does
  not accept pull requests or issues.
- This audit is an independent methodological exercise. Code in this repository is MIT licensed.
