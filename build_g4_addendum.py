# -*- coding: utf-8 -*-
"""G4 addendum: independent mechanism verdicts for the 16 notes stopped at G3 (English edition)."""
import html, json

_all = json.load(open("cards.json", encoding="utf-8"))
cards = {c["dir"][:6]: c["title"].split(": ", 1)[-1] for c in _all}
slug = {c["dir"][:6]: c["dir"].split("-", 1)[1] for c in _all}

# num, randomness/null model, conflict with M1-M4, verdict, re-entry / retained value, category
A = [
("000133","Decision problem on the output distributions of two random circuits C0/C1, whether statistical distance is at least alpha or at most beta; polarization hashes circuit inputs",
 "M4 conflict: the audit is not 'choose between two circuits' but 'evaluate observed counts c against a given null q'; M2's Delta(q',q) already has an analytic detection rate lambda = m n Delta in V_diag theorem 2, with no SZK reduction needed",
 "Out of scope — mechanism not isomorphic",
 "Would require formalizing M as two black-box samplable circuits needing a polynomial-time distance decision; the weak PRNG code is readable directly","model"),
("000188","Planted clique in a random graph / planted low-rank signal in a random tensor; requires planted clique to stay hard close to sqrt(N)",
 "M2+M4 conflict: M's deviation is an aligned excess of zero bytes shared by all 32 positions, one-dimensional and consistent, not a sparse planted clique; instances above 10^9 bits vs n=57 differ by ~7 orders of magnitude; also relies on an unproved hardness conjecture",
 "Out of scope — mechanism not isomorphic, unproved assumption",
 "Would require reducing weak-PRNG bias to planted clique / tensor PCA plus a finite-sample bound at n=57","model"),
("000093","Regularity and first degree fall in heavily overdetermined random quadratic systems over F2 (M >> n)",
 "M4 conflict: M observes 57 x 32 byte values (k=256 categorical counts), not a system of F2 polynomial equations; the 'null expectation' concerns different objects (degree-fall timing vs chi-square approximation validity)",
 "Out of scope — mechanism not isomorphic",
 "Retained only as a writing template for how to prove a null expectation, alongside 000011/000037/000131 at the argumentation layer; not an analysis component","template"),
("000210","Gowers U^4 norm bias of a bounded function f:{0,1}^n -> C versus cubic polynomial structure",
 "M4 conflict: M's deviation is a first-order bias in single-byte marginals (a shift in q_i), whereas U^4 targets higher-order parity / cubic phase correlations; the inverse theorem gives existence only with constant > 10^13",
 "Out of scope — mechanism not isomorphic, non-constructive",
 "Would require showing q_M's bias appears as cubic phase correlation rather than marginal zero excess","model"),
("000130","Linear hashes and memoryless circuits in obfuscation; random-share splitting makes errors die out along a chain (51% correctness gate)",
 "M4 conflict: the four gates are serial statistical decision gates passing residual vectors and chi-square / V_diag scalars, not 'a program to obfuscate plus an error flag'; chi-square is quadratic and gates share the same data, so memoryless splitting does not apply",
 "Out of scope — mechanism not isomorphic",
 "Would require rewriting G1-G4 as memoryless linear-hash circuits and proving additive decomposability of chi-square (currently false)","model"),
("000140","Influence weights of input bits of a Boolean function, total budget O(T^2), oracle query model",
 "M4 conflict: M's 'which cells are wrong' is estimation of distribution parameters q_i, not 'which input bit determines a Boolean output'; O(T^5) query simulation costs more than recomputing V_diag once at n=57",
 "Out of scope — mechanism not isomorphic",
 "Would require encoding q_i as Boolean input bits and relating influence weights to Delta","model"),
("000128","Perfectly correct iO + subexponential PRPs + OWF; worst-case SZK hardness if and only if secure lossy trapdoor functions exist",
 "M4 + evidence-level conflict: iO has no credible construction; M's audit constructs no trapdoor function and relies on no computational hardness assumption — V_diag is a statistical diagnostic, not a security reduction",
 "Out of scope — mechanism not isomorphic, unlanded assumption",
 "Earlier 'entropy-difference diagnostic' match was a verbal association and is overturned; no re-entry","model"),
("000208","Fourier growth of polynomials / circuits under noisy inputs; rho = 1/(11 d^2) makes a noisy polynomial distributed exactly like random XOR",
 "M2+M4 conflict: that threshold describes structure being smoothed to the random distribution, i.e. Delta -> 0, whereas M aims to detect Delta > 0; adding noise until indistinguishability only disables V_diag",
 "Out of scope — opposite direction",
 "Earlier forward-baseline use overturned; retained only as a parameter for a reverse stress test of whether V_diag decays as lambda = m n Delta under injected noise","template"),
("000187","Worst-case to average-case reduction for 3SUM, n^{2-eps/6}, relying on worst-case 3SUM staying near n^2",
 "M4 + unproved assumption conflict: M involves no integer triple sums; Alman and Vassilevska Williams announced a faster algorithm, so if the worst case falls to about n^1.83 the bound becomes trivial",
 "Out of scope — mechanism not isomorphic, unproved assumption",
 "No re-entry","model"),
("000141","Dichotomy algorithm for finite-domain CSP by repeatedly deleting partial solutions refuted by Gaussian elimination, time n^{O(k)} with k around 13 million",
 "M4 conflict: M is not a constraint-satisfaction problem but categorical count fitting; even if formalized as CSP, the bound on k makes the algorithm unusable",
 "Out of scope — mechanism not isomorphic, non-constructive",
 "No re-entry","model"),
("000059","LWE secrets as shuffles of one fixed list; shuffle, pad and mix reuses a single instance, 2^35/p reduction",
 "M4 conflict: shuffle-pad-mix disguises one instance to create indistinguishability in a reduction; V_diag pools aligned residuals to accumulate one shared misspecification and make it detectable. Opposite direction; 35-bit loss and 160 kB keys, no gain in Delta",
 "Out of scope — mechanism not isomorphic",
 "Earlier relevance rationale overturned; no re-entry","model"),
("000060","Quantum coherent execution of a reversible distinguisher, reducing search-to-decision from 1/eps^2 to 1/eps; requires a single reversible circuit and decoding hardness against arbitrary-width quantum circuits",
 "M4 conflict: M is a classical byte-count audit with no quantum circuit or reversible distinguisher; also needs about 2 log2(1/eps) spare checks, incompatible with a fixed n=57 sample",
 "Out of scope — mechanism not isomorphic",
 "No re-entry","model"),
("000095","Time-memory trade-off T^2 S >= N^{1-o(1)} for quantum collision finding against a random-function black box",
 "M1+M4 conflict: M's 57 private keys are already-known weak-PRNG outputs and the task is distribution fitting, not collision search; the authors note SHA-2/SHA-3 built from invertible parts fall outside the black-box theorem, and a weak PRNG further does",
 "Out of scope — mechanism not isomorphic",
 "No re-entry","model"),
("000082","Key agreement from a hash against an eavesdropper with memory below N^0.99 and a read-only transcript; advantage at most N^{-(log N)/6}",
 "M4 conflict: M involves no two-party protocol or adversary memory bound; no diagnostic statistic corresponds to a memory lower bound",
 "Out of scope — mechanism not isomorphic",
 "No re-entry","model"),
("000211","Bias q^{-r} of a multilinear form implies a sum of at most C r products, with C = (2k)^{2k}",
 "M4 conflict: M's deviation is a single-byte marginal vector q' - q, not the analytic rank of a k-linear form; C = (2k)^{2k} already reaches 17 million at k=4, and the authors state the theorem is about growth and not constants",
 "Out of scope — mechanism not isomorphic, non-constructive",
 "No re-entry","model"),
("000199","Optimality of the Ajtai-Linial coin flip: O(n/log^2 n) cheaters can force an outcome 99% of the time; influence weights and Fourier terms",
 "M4 + direct-evidence conflict: M's contamination question is how many aberrant tests can hijack pooled residuals, and V_diag already has a design-effect correction plus direct AUC = 1.00 evidence under 30% direction-balanced sparse interference; coin-flip budgets do not match m=32 batches, and the constant needs log n above ten million",
 "Out of scope — mechanism not isomorphic, stronger direct evidence exists",
 "No re-entry","model"),
]
assert len(A) == 16
n_model = sum(1 for x in A if x[5] == "model")
n_tpl = sum(1 for x in A if x[5] == "template")

rows = []
for num, model, conflict, verdict, reenter, kind in A:
    url = "https://github.com/anthropics/crypto-notes/tree/main/notes/" + num + "-" + slug[num]
    rows.append(f'''<tr class="{"tpl" if kind=="template" else ""}">
      <td class="num">{num}</td>
      <td><a href="{url}" target="_blank">{html.escape(cards[num])}</a></td>
      <td>{html.escape(model)}</td>
      <td>{html.escape(conflict)}</td>
      <td><span class="v">{html.escape(verdict)}</span></td>
      <td>{html.escape(reenter)}</td>
    </tr>''')

doc = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>G4 addendum · 16 notes stopped at G3</title>
<style>
:root{{--bg:#0d1117;--card:#161b22;--card2:#1c2129;--bd:#30363d;--tx:#e6edf3;--mu:#9198a1;--acc:#58a6ff;--no:#f78166;--warn:#d29922;--ok:#3fb950;}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--tx);font:14px/1.6 -apple-system,"Segoe UI",sans-serif}}
.wrap{{max-width:1500px;margin:0 auto;padding:32px 22px 80px}}
h1{{font-size:26px;margin:0 0 6px}}h2{{font-size:19px;margin:32px 0 12px;padding-bottom:8px;border-bottom:1px solid var(--bd)}}
.sub{{color:var(--mu);margin:0 0 18px}}.panel{{background:var(--card);border:1px solid var(--bd);border-radius:12px;padding:16px 20px;margin:12px 0}}
.scope{{background:var(--card);border:1px solid var(--bd);border-left:4px solid var(--acc);border-radius:10px;padding:14px 18px;margin:16px 0 22px}}
.scope b{{color:var(--tx)}}
.stats{{display:flex;gap:10px;flex-wrap:wrap;margin:16px 0 22px}}
.stat{{background:var(--card);border:1px solid var(--bd);border-radius:10px;padding:11px 16px;min-width:140px}}
.stat b{{display:block;font-size:22px;color:var(--acc)}}.stat span{{font-size:12px;color:var(--mu)}}
.stat.n b{{color:var(--no)}}.stat.w b{{color:var(--warn)}}
table{{width:100%;border-collapse:collapse;background:var(--card);border:1px solid var(--bd);border-radius:10px;overflow:hidden;table-layout:fixed}}
th,td{{padding:10px 10px;border-bottom:1px solid var(--bd);vertical-align:top;text-align:left}}
th{{background:var(--card2);font-size:12px;color:var(--mu);font-weight:600}}
col.c1{{width:66px}}col.c2{{width:19%}}col.c3{{width:20%}}col.c4{{width:25%}}col.c5{{width:16%}}col.c6{{width:20%}}
tr.tpl td{{background:rgba(210,153,34,.05)}}
.num{{font-family:Consolas,monospace;color:var(--acc);font-weight:700;font-size:12px}}
a{{color:var(--tx);text-decoration:none;font-weight:600}}a:hover{{color:var(--acc);text-decoration:underline}}
.v{{display:inline-block;font-size:11px;padding:2px 7px;border-radius:5px;background:rgba(247,129,102,.15);color:var(--no)}}
code{{font-family:Consolas,monospace;background:var(--card2);padding:1px 5px;border-radius:4px;font-size:12.5px;color:#a5d6ff}}
.btn{{display:inline-block;background:var(--card2);color:var(--acc);border:1px solid var(--bd);border-radius:7px;padding:6px 12px;font-size:13px;text-decoration:none;margin:6px 6px 0 0}}
ul{{margin:8px 0;padding-left:20px}}li{{margin:6px 0}}
</style></head><body><div class="wrap">
<h1>G4 addendum · independent mechanism verdicts for 16 notes stopped at G3</h1>
<p class="sub"><a class="btn" href="audit_report.html">← Main four-gate report</a> <a class="btn" href="g4_addendum_zh.html">Chinese archive</a> This addendum does <b>not</b> change the sequential stop positions in the main report (all 16 remain stopped at G3). It answers a counterfactual stress test: if G3 were waved through, what would G4 say?</p>

<div class="scope">
<b>Positioning.</b> These verdicts describe <b>scope and mechanism fit with the author's <code>V_diag</code> workflow</b>, not the correctness of any theorem in the audited notes. "Out of scope" means the note's randomness/null model cannot be derived from the Milk Sad mechanism facts; it does not mean the result is wrong. All 22 notes were shortlisted by relevance to the author's own method, not sampled from the 222, so no conclusion here generalizes to the full repository.
</div>

<div class="stats">
  <div class="stat n"><b>16/16</b><span>Out of scope for V_diag</span></div>
  <div class="stat"><b>{n_model}</b><span>Mechanism not isomorphic</span></div>
  <div class="stat w"><b>{n_tpl}</b><span>Limited citing value</span></div>
  <div class="stat"><b>0</b><span>Re-enter the diagnostic chain</span></div>
  <div class="stat"><b>22/22</b><span>G4 column has no blanks</span></div>
</div>

<h2>1. External yardstick: four inputs that must come from the data field</h2>
<div class="panel">
<ul>
<li><b>M1 mechanism facts</b>: the weak PRNG behind the 57 raw secp256k1 private keys of Milk Sad; byte zero occurs in 77.2% / 77.2% / 77.2% / 78.9% of keys at byte positions 0–3, 50.9% at position 4, 8.8% at position 7, and approaches uniform later.</li>
<li><b>M2 derived null</b>: the deviation of <code>q_M</code> from uniform <code>q</code> is a systematic, aligned excess of zero bytes; <code>V_diag</code> = 5.92 / 6.10 / 5.74 against analytic thresholds 1.07 / 1.29 / 1.39; <code>lambda = m n Delta(q', q)</code>, m=32, k=256.</li>
<li><b>M3 independent controls</b>: CSPRNG and hashed-address controls are not flagged.</li>
<li><b>M4 object type</b>: categorical counts on a fixed finite sample (n=57), i.e. <b>static distributional misspecification</b>; not an iterative attacker, not a black-box circuit/hash query, not a multiparty protocol, not a constraint-satisfaction problem.</li>
</ul>
<p style="margin-bottom:0">To be in scope for G4, a note's randomness/null model must be derivable from M1–M4, not merely similar in wording.</p>
</div>

<h2>2. Per-note G4 addendum verdicts</h2>
<table><colgroup><col class="c1"><col class="c2"><col class="c3"><col class="c4"><col class="c5"><col class="c6"></colgroup>
<thead><tr><th>ID</th><th>Note title</th><th>Its randomness / null model</th><th>Conflict with M1–M4</th><th>G4 verdict</th><th>Re-entry / retained value</th></tr></thead>
<tbody>{''.join(rows)}</tbody></table>

<h2>3. Combined view with the main report</h2>
<div class="panel">
<ul>
<li><b>Clear all four gates: 3</b> — 000037, 000011, 000131: argumentation and delivery format, no diagnostic algorithm.</li>
<li><b>Stopped at G2: 1</b> — 000090: post-selection classification and non-independent sample.</li>
<li><b>Stopped at G3: 16</b> — independent G4 verdicts supplied above; <b>all out of scope for V_diag</b>, final stop remains G3.</li>
<li><b>Stopped at G4: 2</b> — 000091 (monotonicity mismatch), 000201 (ripple detector lacks a real-code constraint; argument clears all four gates).</li>
</ul>
<p style="margin-bottom:0">Conclusion: none of the 22 notes supplies a new diagnostic component for <code>V_diag</code>; <code>v_alpha</code>, <code>lambda = m n Delta</code> and the design-effect correction are self-sufficient. Limited citing value outside the diagnostic chain: 000093 (template for proving a null expectation), 000208 (only as a reverse noise-injection parameter), plus the three full-pass notes and 000201's argument.</p>
</div>
</div></body></html>'''

open("g4_addendum.html", "w", encoding="utf-8").write(doc)
print("rows", len(rows), "model", n_model, "template", n_tpl, "KB", round(len(doc.encode('utf-8'))/1024))
