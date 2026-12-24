# -*- coding: utf-8 -*-
"""Four-gate audit of 22 selected notes from anthropics/crypto-notes (English edition)."""
import html, json

_all = json.load(open("cards.json", encoding="utf-8"))
cards = {c["dir"][:6]: c["title"].split(": ", 1)[-1] for c in _all}
slug = {c["dir"][:6]: c["dir"].split("-", 1)[1] for c in _all}

# num, tier, stop, g1, g2, g3, g4, disposition, correction
D = [
("000133","S","G3",
 "Theorem stated; 1170 sample combinations at 0.6/0.4, about 2^54 at 0.51/0.49; Lean proofs for all theorems plus exact-arithmetic verify.py; main theorem independently proved by Hu and Liu",
 "Consistent across 2, 12 and more noise levels and at 1/2 ± 1/log n; upper and lower bounds agree",
 "Decides whether the distance between two circuits is at least alpha or at most beta, not whether observed counts c depart from a given null q; V_diag already supplies an analytic detection rate via lambda = m n Delta. Net gain ~0, exponential cost",
 None,
 "Out of scope for V_diag; theoretical reference only",
 "Earlier landing path withdrawn: polarization solves an SZK reduction, not V_diag's low-SNR regime"),
("000091","S","G4",
 "Two monotonicity conditions plus a splitting early-warning theorem; 2^60-step test warns 16 bits ahead of a 2^178 attack; Lean proofs, Rust implementation and simulations",
 "Consistent across the test, key exchange and simulation; numerical bounds checked in Lean",
 "Splitting is runnable and offers a pre-threshold warning when its conditions hold",
 "Treats misspecification as an iterative attacker progressively reducing noise; Milk Sad is a static distributional misspecification on a fixed weak-PRNG sample, which is not monotone. Mechanism mismatch",
 "Out of scope; retain only the offline stress-test idea",
 "Earlier route B premise fails: monotone attacks are not static null misspecification"),
("000037","S","PASS",
 "Two explicit counterexamples plus an oracle-free rank <= flips global test; full Lean proofs and code on the addition table",
 "Dual-distance and expansion counterexamples point the same way and reinforce each other",
 "The rank test complements V_diag's blind spot (aligned low-rank structured misspecification vs aligned scalar drift) and is runnable; the counterexample library directly supports the fourth-gate argument",
 "Assumptions stated explicitly: canceling rank-1 matrices must be constructible; unresolved noise range 3/16 to 1/2 disclosed",
 "Clears all four gates: counterexample library + parallel rank diagnostic where algebraic structure exists", ""),
("000188","S","G3",
 "Two theorems with an explicit chain of reductions (exhaustive sqrt(n) vs efficient n^{3/4})",
 "Consistent across the graph and hypergraph settings",
 "Requires planted clique to stay hard close to sqrt(N), with instances above 10^9 bits; gives only conceptual language for separating detection and recovery, no computable m, Delta or sample size; V_diag already has lambda = m n Delta",
 None,
 "Out of scope",
 "Earlier landing path withdrawn: phase-transition language cannot replace an existing analytic detection rate"),
("000093","S","G3",
 "Rigorous lower bound: no early degree falls before n^2/(8M); full Lean proofs, code numerical checks and concrete-size bounds (1 - 2^-64)",
 "Consistent across concrete sizes and MinRank corollaries",
 "Concerns degree falls in heavily overdetermined random quadratic systems over F2, not chi-square approximation validity for binned counts; usable only as a writing template for how to prove a null expectation, no gain in Delta",
 None,
 "Writing template only, not a calibration tool",
 "Earlier claim of a portable k/n calibration bound does not hold"),
("000011","S","PASS",
 "Line-by-line mechanism audit of a specific proposal; 156 minimal breaking test vectors, check.sh and a SOUNDNESS.md-style assumption listing, reproducible",
 "cover condition, bypassable Tripwire, day-one spendable backup leaf, non-copyable Taproot rules: multiple independent checks converge",
 "Directly supplies the engineering deliverable format for gate 4 (mechanism-assumption-validity-scope list plus minimal breaking vectors), at controllable cost",
 "Scope and validity window stated explicitly: targets a specific proposal, changes with Waystone/Tripwire revisions, must not be cited as a current protocol conclusion; same Bitcoin ecosystem as Milk Sad",
 "Clears all four gates: delivery template for gate 4", ""),
("000201","S","G4",
 "Proves fake histograms satisfying all linear constraints exist and that real codes fall short of the LP bound; full proof and curve comparison",
 "Fake histogram vs drifting ripples consistent across parameters",
 "Concept gain holds for arguing that all moment/linear-constraint thresholds are insufficient; a working ripple detector needs definable real-code constraints",
 "Ripples are tied to distance histograms and inner-product structure; byte categorizations have no corresponding codeword inner-product constraint, so high-order structure is undefined. Mechanism mismatch as a detector",
 "Argument clears all four gates; ripple detector does not",
 "Earlier proposal to add a ripple test to V_diag is on hold pending a defined high-order constraint"),
("000210","S","G3",
 "Gowers U^4 polynomial inverse theorem with complete proof",
 "Consistent across the linear and cubic layers",
 "Exponent constant C > 10^13 and the authors state they provide no efficient method for finding the polynomial; existence only, not a runnable locator",
 None,
 "Out of scope",
 "Earlier use as a post-detection locator does not hold"),
("000130","S","G3",
 "51% correctness bound; 6->30->89->100 vs 6->2->0 simulations; random-share splitting construction with proof",
 "Consistent for any constant above 1/2 and varying batch sizes",
 "Share splitting requires linear hashes and memoryless circuits; the four gates are serial statistical decision gates whose residual/chi-square statistics are not linear hashes and cannot be split without changing the distribution. Transferable amount = 0",
 None,
 "Out of scope",
 "Earlier proposal to split flows into random shares does not hold"),
("000140","S","G3",
 "Influence-weight total budget O(T^2); Lean formalization plus a small code test of the key lemma",
 "Consistent across random-oracle and public-key encryption applications",
 "Root-cause localization needs O(T^5) query simulation and is stated only for 99% typical inputs; at m=32, k=256, recomputing V_diag once is far cheaper",
 None,
 "Out of scope",
 "Earlier ranked re-checking proposal does not hold"),
("000128","A","G3",
 "Clear theorem (iO + OWF if and only if worst-case SZK hardness), complete proof",
 "Consistent from the special case to the full SZK reduction",
 "Assumes perfect correct iO, subexponential PRPs and OWF; no computable interface with V_diag; the earlier entropy-difference match was a verbal association",
 None,
 "Out of scope",
 "Earlier relevance rationale overturned"),
("000208","A","G3",
 "d^2 constant, Lean formalization with the same constants, code computing the coil of arrows",
 "Consistent across polynomials and circuits",
 "rho = 1/(11 d^2) is the threshold at which structure is smoothed to the same distribution as random XOR, i.e. Delta -> 0; V_diag aims to detect Delta > 0, the opposite direction",
 None,
 "Out of scope; retain only as a reverse noise-injection stress-test parameter",
 "Earlier use as a forward quantitative baseline overturned"),
("000187","A","G3",
 "n^{2-eps/6} reduction with explicit eps/6 loss; full Lean proof",
 "Both parts of the reduction agree",
 "Explicitly depends on worst-case 3SUM staying near n^2; if the worst case falls to about n^1.83 the bound becomes trivial; no quantitative interface with V_diag",
 None,
 "Out of scope", ""),
("000141","A","G3",
 "14-page proof plus Lean correctness proof including the time bound",
 "Consistent with the independent proofs by Peng and Wu",
 "Authors state 'As a solver, our algorithm is not practical': the bound on k is about 13 million for three-bit constraints, time n^{O(k)}",
 None,
 "Out of scope", ""),
("000131","A","PASS",
 "Counterexample construction and theorem with complete proof, explicitly limited to a running-time saving",
 "Construction and property tests agree",
 "Provides theoretical backing for gate 4: reading the circuit and querying it are not equivalent; substantive for the fourth-gate argument",
 "Boundary stated explicitly: contrived property, decidable in polynomial queries with unlimited time; no overclaim",
 "Clears all four gates: theoretical backing for gate 4 (argumentation only)", ""),
("000059","A","G3",
 "2^35/p reduction, three parameter sets, full Lean proof plus code numerical checks",
 "Consistent across reduction steps",
 "Shuffle, pad and mix reuses one instance to disguise it in a cryptographic reduction; V_diag pools aligned residuals to accumulate one shared misspecification. Only surface similarity; 35-bit loss and 160 kB keys, no gain in Delta",
 None,
 "Out of scope",
 "Earlier relevance rationale overturned"),
("000060","A","G3",
 "1/eps instead of 1/eps^2; concrete 2^240/2^80 -> 2^145 bound; full Lean proof",
 "Reduction, example and black-box lower bound agree",
 "Requires a single reversible quantum circuit and decoding hardness against arbitrary-width quantum circuits; no interface with classical count auditing",
 None,
 "Out of scope", ""),
("000095","A","G3",
 "T^2 S >= N^{1-o(1)} for every quantum algorithm; all five trade-offs proved in Lean plus code for realistic sizes",
 "Optimal trade-offs consistent across related collision problems",
 "Time-memory trade-off matters for collision search, but V_diag audits the byte distribution of 57 already-known keys, not collision finding; no gain for denoising",
 None,
 "Out of scope", ""),
("000090","A","G2",
 "125 competition submissions plus 478 ePrint schemes; 57% vs 7%, 24% vs 6%; designs.csv and Lean recomputation of counts",
 "Classification was done by language models that had seen the schemes and their fates; overruling trapdoor cases changes the rates to 45% vs 10%; 2026 blind check inconclusive; generic designs are not independent (over half lattice-based). This is the batch/post-selection failure mode of gate 2 in real data",
 None, None,
 "Out of scope; borrow only the form of stepwise empirical counting",
 "Earlier claim that it could be cited directly as an empirical audit example is withdrawn"),
("000082","A","G3",
 "Rigorous proof of advantage at most N^{-(log N)/6} against eavesdroppers with memory below N^0.99",
 "Classical and quantum bounds agree",
 "No interface with V_diag; a memory lower bound does not correspond to any diagnostic statistic",
 None,
 "Out of scope", ""),
("000211","A","G3",
 "Bias q^{-r} implies a sum of at most C r products; complete proof; conjecture independently proved by Chen and Ye",
 "Consistent over general finite fields",
 "C = (2k)^{2k}, already 17 million at k=4; authors state the theorem is about growth and not constants; no efficient solver, cannot serve as a locator",
 None,
 "Out of scope", ""),
("000199","A","G3",
 "O(n/log^2 n) optimality; full Lean proof",
 "Consistent across one-round and multi-round settings",
 "Constants are enormous: log n must exceed ten million before the bound falls below n; mismatched with m=32 batches, and V_diag already has design-effect correction plus direct AUC=1.00 evidence under 30% interfering sparse tests",
 None,
 "Out of scope", ""),
]
assert len(D) == 22
pass_n = sum(1 for x in D if x[2] == "PASS")
g1_n = sum(1 for x in D if x[2] == "G1")
g2_n = sum(1 for x in D if x[2] == "G2")
g3_n = sum(1 for x in D if x[2] == "G3")
g4_n = sum(1 for x in D if x[2] == "G4")

def badge(g, stop):
    if g is None: return '<span class="b off">—</span>'
    if stop == g: return '<span class="b no">✗ stop</span>'
    return '<span class="b ok">✓</span>'

rows = []
for num, lvl, stop, g1, g2, g3, g4, disposition, overturn in D:
    url = "https://github.com/anthropics/crypto-notes/tree/main/notes/" + num + "-" + slug[num]
    cls = "pass" if stop == "PASS" else "stop"
    rows.append(f'''<tr class="{cls}" data-stop="{stop}" data-lvl="{lvl}">
      <td class="num">{num}<div class="lv {lvl}">{lvl}</div></td>
      <td><a href="{url}" target="_blank">{html.escape(cards[num])}</a>
        <div class="verdict">{html.escape(disposition)}</div>
        {f'<div class="over"><b>Correction</b>: {html.escape(overturn)}</div>' if overturn else ''}
      </td>
      <td>{badge(g1,stop)}<div class="ev">{html.escape(g1)}</div></td>
      <td>{badge(g2,stop)}<div class="ev">{html.escape(g2) if g2 else '<span class="muted">not reached</span>'}</div></td>
      <td>{badge(g3,stop)}<div class="ev">{html.escape(g3) if g3 else '<span class="muted">not reached</span>'}</div></td>
      <td>{badge(g4,stop)}<div class="ev">{html.escape(g4) if g4 else '<span class="muted">not reached</span>'}</div></td>
      <td><span class="stopped s{stop.replace('PASS','P')}">{stop if stop!="PASS" else "PASS"}</span></td>
    </tr>''')

doc = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Four-gate audit of 22 selected crypto-notes</title>
<style>
:root{{--bg:#0d1117;--card:#161b22;--card2:#1c2129;--bd:#30363d;--tx:#e6edf3;--mu:#9198a1;--acc:#58a6ff;--ok:#3fb950;--no:#f78166;--warn:#d29922;}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--tx);font:14px/1.6 -apple-system,"Segoe UI",sans-serif}}
.wrap{{max-width:1500px;margin:0 auto;padding:32px 22px 80px}}
h1{{font-size:27px;margin:0 0 6px;letter-spacing:-.02em}}h2{{font-size:19px;margin:34px 0 12px;padding-bottom:8px;border-bottom:1px solid var(--bd)}}
.sub{{color:var(--mu);margin:0 0 18px}}
.scope{{background:var(--card);border:1px solid var(--bd);border-left:4px solid var(--acc);border-radius:10px;padding:14px 18px;margin:16px 0 22px}}
.scope b{{color:var(--tx)}}
.stats{{display:flex;gap:10px;flex-wrap:wrap;margin:16px 0 24px}}
.stat{{background:var(--card);border:1px solid var(--bd);border-radius:10px;padding:11px 16px;min-width:136px}}
.stat b{{display:block;font-size:22px;color:var(--acc)}}.stat span{{font-size:12px;color:var(--mu)}}
.stat.p b{{color:var(--ok)}}.stat.n b{{color:var(--no)}}.stat.w b{{color:var(--warn)}}
.panel{{background:var(--card);border:1px solid var(--bd);border-radius:12px;padding:16px 20px;margin:12px 0}}
.g4{{border-left:4px solid var(--no)}}
table{{width:100%;border-collapse:collapse;background:var(--card);border:1px solid var(--bd);border-radius:10px;overflow:hidden;table-layout:fixed}}
th,td{{padding:11px 10px;border-bottom:1px solid var(--bd);vertical-align:top;text-align:left}}
th{{background:var(--card2);font-size:12px;color:var(--mu);font-weight:600;position:sticky;top:0;z-index:2}}
col.c1{{width:76px}}col.c2{{width:28%}}col.c3,col.c4,col.c5,col.c6{{width:15.6%}}col.c7{{width:60px}}
tr.pass td{{background:rgba(63,185,80,.06)}}tr:hover td{{background:rgba(88,166,255,.06)}}
.num{{font-family:Consolas,monospace;color:var(--acc);font-weight:700;font-size:12px}}
.lv{{display:inline-block;margin-top:4px;font-size:10px;padding:0 6px;border-radius:4px;border:1px solid var(--bd);color:var(--mu)}}
.lv.S{{color:var(--no);border-color:#5c3329}}.lv.A{{color:var(--warn);border-color:#5c4a22}}
a{{color:var(--tx);text-decoration:none;font-weight:600}}a:hover{{color:var(--acc);text-decoration:underline}}
.verdict{{font-size:12px;color:#c9d1d9;margin-top:4px}}
.over{{font-size:11px;color:var(--warn);margin-top:4px}}
.b{{display:inline-block;font-size:11px;padding:1px 6px;border-radius:4px;white-space:nowrap}}
.b.ok{{background:rgba(63,185,80,.15);color:var(--ok)}}.b.no{{background:rgba(247,129,102,.15);color:var(--no)}}
.b.off{{background:#21262d;color:var(--mu)}}
.ev{{font-size:11.5px;color:#b8c2cc;margin-top:5px;line-height:1.5}}
.muted{{color:#6e7681}}
.stopped{{display:inline-block;font-size:11px;padding:2px 7px;border-radius:5px;font-weight:700}}
.sG2{{background:rgba(210,153,34,.18);color:var(--warn)}}
.sG3{{background:rgba(88,166,255,.15);color:var(--acc)}}
.sG4{{background:rgba(247,129,102,.18);color:var(--no)}}
.sP{{background:rgba(63,185,80,.18);color:var(--ok)}}
.ctrl{{display:flex;gap:8px;flex-wrap:wrap;margin:12px 0}}
button{{background:var(--card2);color:var(--tx);border:1px solid var(--bd);border-radius:7px;padding:6px 13px;cursor:pointer;font-size:13px}}
button.on{{border-color:var(--acc);color:var(--acc);background:#132238}}
code{{font-family:Consolas,monospace;background:var(--card2);padding:1px 5px;border-radius:4px;font-size:12.5px;color:#a5d6ff}}
.passlist{{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:12px}}
.pc{{background:var(--card);border:1px solid var(--bd);border-left:4px solid var(--ok);border-radius:10px;padding:14px 18px}}
.pc h3{{margin:0 0 8px;font-size:15px}}.pc p{{margin:5px 0;font-size:13px;color:#c9d1d9}}
ul{{margin:8px 0;padding-left:20px}}li{{margin:6px 0}}
.formula{{background:var(--card2);border-left:3px solid var(--acc);padding:9px 13px;border-radius:6px;font-family:Consolas,monospace;font-size:12.5px;margin:8px 0;overflow-x:auto}}
</style></head><body><div class="wrap">
<h1>Four-gate audit of 22 selected notes from <code>anthropics/crypto-notes</code></h1>
<p class="sub">Scope: the 10 S-tier + 12 A-tier notes shortlisted in a prior relevance pass (no expansion to all 222). Criteria: G1–G4 from <code>four-gate-audit/manuscript/manuscript.tex</code> and the V_diag theorems in <code>oracle_free_diagnostic.tex</code>. <a href="audit_report_zh.html" style="color:var(--acc)">Chinese archive ↗</a> · <a href="g4_addendum.html" style="color:var(--acc)">G4 addendum →</a></p>

<div class="scope">
<b>Positioning — read this first.</b> This is a <b>self-audit of the author's own shortlist</b>, not an evaluation of the correctness of Anthropic's 222 research notes. All mathematical results in those notes stand untouched. What is assessed here is a single question: <b>can any of these 22 notes be used as a component of the author's <code>V_diag</code> workflow?</b> Every rejection is a statement about scope and mechanism fit, not about whether a theorem is valid. The substantive corrections in this repository are retractions of the author's own earlier relevance matches and integration routes.
</div>

<div class="stats">
  <div class="stat p"><b>{pass_n}</b><span>Clear all four gates</span></div>
  <div class="stat w"><b>{g2_n}</b><span>Stopped at G2</span></div>
  <div class="stat n"><b>{g3_n}</b><span>Stopped at G3</span></div>
  <div class="stat n"><b>{g4_n}</b><span>Stopped at G4</span></div>
  <div class="stat"><b>22</b><span>Audited (G1: 22/22)</span></div>
  <div class="stat n"><b>19/22</b><span>Earlier matches out of scope</span></div>
</div>

<h2>1. Operationalizing the four gates for research notes</h2>
<div class="panel">
<ul>
<li><b>G1 Statistical significance / evidence strength</b> (very low cost) → Is there an explicit testable quantitative claim backed by reproducible evidence (numbers, code, Lean proofs, exact counts)? Qualitative analogy fails here.</li>
<li><b>G2 Split-half stability / internal consistency</b> (low) → Does the conclusion hold across independent instances, parameters and noise levels, or does it depend on a single construction or post-selection? Mirrors <code>r_split &gt; 0.20</code>.</li>
<li><b>G3 Substantive magnitude</b> (low) → Does transferring the result to <code>V_diag</code> yield a real gain in <code>Delta(q',q)</code>, detection power or contamination resistance at an acceptable cost? Mirrors <code>V_norm = sqrt(chi^2/(k-1)) &gt;= V_norm*</code>; existence results with absurd constants fail here.</li>
<li><b>G4 Mechanism validity</b> (high; the only gate that stops a "perfect-looking" false signal) → Are the assumed null and generating mechanism stated explicitly, verifiable, and compatible with the Milk Sad data field (57 raw weak-PRNG secp256k1 keys, m=32 byte positions, k=256 cells, <code>lambda = m n Delta</code>, <code>v_alpha = sqrt(chi^2_(k-1,1-alpha)/(k-1))</code>)?</li>
</ul>
<div class="formula">Sequential: failure at any gate stops the screen. G4 is the only gate that fails a signal clearing G1–G3.</div>
</div>

<h2>2. Per-note verdicts (22 notes)</h2>
<div class="ctrl">
  <button class="on" data-f="">All 22</button>
  <button data-f="PASS">All four gates 3</button>
  <button data-f="G2">Stopped at G2 · 1</button>
  <button data-f="G3">Stopped at G3 · 16</button>
  <button data-f="G4">Stopped at G4 · 2</button>
  <button data-f="S">S-tier 10</button>
  <button data-f="A">A-tier 12</button>
</div>
<table><colgroup><col class="c1"><col class="c2"><col class="c3"><col class="c4"><col class="c5"><col class="c6"><col class="c7"></colgroup>
<thead><tr><th>ID</th><th>Title · disposition · correction</th><th>G1 evidence</th><th>G2 consistency</th><th>G3 magnitude</th><th>G4 mechanism</th><th>Stop</th></tr></thead>
<tbody>{''.join(rows)}</tbody></table>

<h2>3. The three that clear all four gates</h2>
<div class="passlist">
<div class="pc"><h3>000037 · Neither dual distance nor expansion makes noisy 3-XOR hard</h3>
<p><b>Role</b>: counterexample library + parallel rank diagnostic where canceling matrices exist.</p>
<p><b>Why G4</b>: states its algebraic precondition and unresolved noise range; "Expansion is no substitute for randomness" supports the central claim from inside cryptography.</p></div>
<div class="pc"><h3>000011 · Notes on a design for a Bitcoin cryptography upgrade</h3>
<p><b>Role</b>: engineering delivery format for gate 4.</p>
<p><b>Why G4</b>: mechanism-assumption-validity-scope listing, 156 minimal breaking vectors, check.sh, and an explicit statement that the analysis targets one specific proposal and is not valid for later revisions.</p></div>
<div class="pc"><h3>000131 · The black-box hypothesis is false under standard assumptions</h3>
<p><b>Role</b>: theoretical backing for gate 4 (argumentation, not an algorithm).</p>
<p><b>Why G4</b>: shows reading the circuit and querying it are not equivalent, and explicitly limits itself to a contrived property and a running-time saving.</p></div>
</div>
<p class="sub">None of the three adds a runnable statistic or sample-size formula to <code>V_diag</code>. Together they form the skeleton of gate 4: motivation (000037), necessity (000131), delivery (000011).</p>

<h2>4. Three typical out-of-scope patterns</h2>
<div class="panel g4">
<ul>
<li><b>G2 — 000090 ("57% vs 7%")</b>: classifications were produced by language models that knew the schemes and their outcomes; overruling trapdoor cases changes the rates to 45% vs 10%, the 2026 blind check is inconclusive, and generic designs are not independent. The gate-2 batch/post-selection failure mode in real data.</li>
<li><b>G4 — 000091 (early warning)</b>: Lean, Rust and simulations are all present, but the theorem requires a monotone attacker/noise process. Static misspecification in a fixed weak-PRNG sample is not monotone. Clears G1–G3, stopped only by the mechanism gate.</li>
<li><b>G3 — 16 notes</b>: two failure modes — unusable constants or cost (000133: 2^54; 000210: C &gt; 10^13; 000211: C = (2k)^(2k); 000141: k around 13 million; 000199: log n above ten million), or no isomorphic interface to <code>V_diag</code> (000128, 000208, 000059 and others). <b>000128, 000208 and 000059</b> are overturned earlier relevance matches based on verbal association. See the <a href="g4_addendum.html" style="color:var(--acc)">G4 addendum</a> for their independent mechanism verdicts.</li>
</ul>
</div>

<h2>5. Corrected integration plan</h2>
<div class="panel">
<ul>
<li><b>Keep (gate-4 closure)</b>: 000011's checklist and minimal-breaking-vector format; 000037 and 000131 as argumentation for why mechanism checking cannot be replaced.</li>
<li><b>Hold</b>: 000201's ripple test until a verifiable "true code constraint" and high-order structure are defined for byte counts.</li>
<li><b>Withdraw</b>: the earlier plan to borrow 000133 / 000140 / 000210 for diagnostic enhancement, 000091 for early warning, and 000188 / 000130 for sample sizing and contamination control. <code>V_diag</code>'s analytic threshold <code>v_alpha</code>, noncentrality <code>lambda = m n Delta</code> and design-effect correction are self-sufficient.</li>
</ul>
</div>

<script>
const btns=[...document.querySelectorAll('.ctrl button')], rows=[...document.querySelectorAll('tbody tr')];
btns.forEach(b=>b.onclick=()=>{{btns.forEach(x=>x.classList.remove('on'));b.classList.add('on');const f=b.dataset.f;
rows.forEach(r=>{{const ok = f==='' || (f==='S'||f==='A' ? r.dataset.lvl===f : r.dataset.stop===f);
r.style.display=ok?'':'none';}});}});
</script>
</div></body></html>'''

open("audit_report.html", "w", encoding="utf-8").write(doc)
print("PASS",pass_n,"G2",g2_n,"G3",g3_n,"G4",g4_n,"rows",len(rows),"KB",round(len(doc.encode('utf-8'))/1024))
