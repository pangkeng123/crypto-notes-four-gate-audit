# -*- coding: utf-8 -*-
"""用 four-gate-audit 的四道门，逐篇审计 crypto-notes 中筛出的 S10 + A12 共 22 篇。"""
import html, json

_all = json.load(open("cards.json", encoding="utf-8"))
cards = {c["dir"][:6]: c["title"].split(": ", 1)[-1] for c in _all}
slug = {c["dir"][:6]: c["dir"].split("-", 1)[1] for c in _all}

# gate: "PASS" | "G1" | "G2" | "G3" | "G4"
# g1..g4: 每门短判据；停门之后为 None
D = [
("000133","S","G3",
 "定理明确；0.6/0.4 需 1170 样本组合、0.51/0.49 需 ~2^54；Lean 全证 + verify.py 精确算术；Hu & Liu 独立证主定理",
 "多噪声水平 2/12 个、1/2±1/log n 方向一致；上下界同时成立",
 "判的是「两电路距离 ≥α 或 ≤β」的判定问题，非「给定 q 与 c 估计 Δ(q',q)」；V_diag 已有 λ=mnΔ 解析检出率，增益≈0，代价指数级",
 None,
 "不入流水线；仅作弱偏离理论参照",
 "前次落地路径需撤回：极化解决的是 SZK 归约，不是 V_diag 的弱信噪比"),
("000091","S","G4",
 "单调性两条件 + splitting 预警定理；2^60 步测试早于 2^178 攻击 16 bit；Lean + Rust + 模拟代码",
 "测试、密钥交换、模拟三处一致；数值界有 Lean 核验",
 "splitting 可运行，预警相对 V_diag 越阈前有事前增量（条件成立时）",
 "噪声误设被当成「迭代攻击者逐步减少噪声」；Milk Sad 弱 PRNG 是固定有限样本上的静态分布误设，不满足单调性。机制错配，等于给错零分布再套错生成过程",
 "不入流水线；仅留「离线压力测试」启发",
 "前次 B 路线前提不成立：单调类攻击 ≠ 静态零分布误设"),
("000037","S","PASS",
 "两个具体反例 + 秩 ≤ 翻转数的 oracle-free 全局检验；Lean 完整证明 + 加法表代码",
 "对偶距离与扩张性两个独立反例同向，互为印证",
 "秩检验与 V_diag 盲区互补（对齐低秩结构化误设 vs 对齐标量偏离），可运行；反例库直接支撑第 4 门论证",
 "机制假设明示：需能构造在变量上恰好抵消的秩 1 矩阵；原文自陈 3/16–1/2 噪声率未决，适用范围清楚",
 "过门：反例库 + 代数结构可构造时的并联第二诊断",
 ""),
("000188","S","G3",
 "两个定理 + 清晰约化链（穷举 √n vs 高效 n^{3/4}）",
 "图与超图两个设置结论一致",
 "需 planted clique 在接近 √N 仍难、实例 n>10^9 bit；只给「检测/恢复门槛分开」的概念语言，无 m、Δ 或样本量公式；V_diag 已有 λ=mnΔ",
 None,
 "不入流水线",
 "前次落地路径撤回：相变语言不能替代已有解析检出率"),
("000093","S","G3",
 "首次次数下降不早于 n²/(8M)；Lean 全证 + code 数值核验 + 具体尺寸界（1−2^{-64}）",
 "多个具体尺寸与 MinRank 推论一致",
 "对象是 F₂ 超定随机二次系统的次数下降，与 χ² 分箱计数近似有效性不是同一个零分布预期；只能当「如何证明零分布预期」的写法模板，对 Δ 无增益",
 None,
 "降为写作模板，不作校准工具",
 "前次「可移植成 k/n 组合校准界」不成立"),
("000011","S","PASS",
 "对 Poinsot 提案逐条机制核查；156 条最小破坏测试向量 + check.sh + SOUNDNESS.md 式假设清单，可复现",
 "cover condition / Tripwire 可绕过 / 备份叶首日可花 / Taproot 不可照搬，多条独立核查同向",
 "直接交付第 4 门的工程格式（机制—假设—有效范围清单 + 最小破坏向量），成本可控、增益明确",
 "分析对象与时效边界明示：随 Waystone/Tripwire 修订而变动，不得当现行协议结论；与 Milk Sad 同属比特币生态",
 "过门：第 4 门交付格式范本",
 ""),
("000201","S","G4",
 "证明满足全部线性约束的假直方图存在，真实码达不到该上界；完整证明 + 曲线对比",
 "假直方图与「波纹」漂移对照在多个参数上一致",
 "概念增益成立：论证「所有基于矩/线性约束的门槛都不够」；但工程检验器需可定义的真实码约束",
 "「波纹」绑定距离直方图与内积结构；胖坑字节分箱计数无对应码字内积约束，边际 χ² 正常时的高阶结构无从定义。作检验器移植即机制错配",
 "论证引用过门；波纹检验器未过门",
 "前次「给 V_diag 增加余数/波纹检验」需挂起，除非先定义真实数据的高阶约束"),
("000210","S","G3",
 "Gowers U⁴ 多项式反演定理，完整证明",
 "线性与三次两个层次一致",
 "常数指数 C>10^13，原文自陈「we do not provide an efficient method for finding the polynomial」，只保证存在性；胖坑要可运行的误设定位器",
 None,
 "不入流水线",
 "前次「检出后定位工具」不成立"),
("000130","S","G3",
 "51% 正确率界；6→30→89→100 vs 6→2→0 模拟；随机份额拆分构造有证明",
 ">1/2 任意常数与不同批量下结论一致",
 "份额拆分依赖线性哈希与无记忆电路；四道门是串联统计判定门，残差/χ² 非线性哈希，无法在不改变分布的前提下拆分；可迁移量=0，仅剩比喻",
 None,
 "不入流水线",
 "前次「多门流水线随机份额拆分」不成立"),
("000140","S","G3",
 "影响权重总预算 O(T²)；Lean 形式化 + code 关键引理小测",
 "随机预言机与 PKE 应用一致",
 "根因定位需 O(T^5) 查询模拟、只保证 99% 典型输入；m=32、k=256 下全量重算一次 V_diag 远便宜于该模拟",
 None,
 "不入流水线",
 "前次「按权重降序复核」不成立"),
("000128","A","G3",
 "定理清晰（iO+OWF ⇔ SZK 最坏情形难），完整证明",
 "特殊情形→全 SZK 归约一致",
 "依赖完美正确 iO + 亚指数安全 PRP，与 V_diag 无可计算接口；前次「熵差思路设计诊断量」属词语联想",
 None,
 "不入流水线",
 "推翻前次匹配理由"),
("000208","A","G3",
 "d² 常数、Lean 形式化（同常数）、code 计算 coil of arrows",
 "多项式与电路两个层次一致",
 "ρ=1/(11d²) 是「结构被噪声抹平、与随机 XOR 同分布」的阈值；胖坑要的是误设被检出，把噪声加到同分布等于 Δ→0，方向相反",
 None,
 "不入流水线；修正噪声注入基准的理解",
 "推翻前次「定量基准」用法"),
("000187","A","G3",
 "n^{2−ε/6} 归约，ε/6 损失明确；Lean 全证",
 "归约两部分一致",
 "明确依赖 3SUM 最坏情形接近 n²；若最坏情形降至 n^{1.83} 则结论平凡；与胖坑无定量接口",
 None,
 "不入流水线",
 ""),
("000141","A","G3",
 "14 页证明 + Lean 正确性证明（含时间界）",
 "与 Peng–Wu 独立证明方向一致",
 "原文自陈「As a solver, our algorithm is not practical」：三比特约束 k 上界约 1300 万，时间 n^{O(k)}；不是可用剪枝器",
 None,
 "不入流水线",
 ""),
("000131","A","PASS",
 "反例构造与定理完整，明示「只省运行时间」",
 "构造与性质测试一致",
 "为「机制检查门 G4 不能由纯黑箱测试替代」提供理论背书，对第四门论证有实质作用",
 "边界明示：性质人为、无限时间下多项式查询可判定；不夸大适用范围",
 "过门：第 4 门论证引用",
 ""),
("000059","A","G3",
 "2^35/p 归约、三组参数、Lean 全证 + code 数值核验",
 "归约各步一致",
 "「洗牌+填充+混合」复用同一实例是密码学归约伪装，与 V_diag 池化对齐残差累积仅表面相似；35-bit 损失、160 kB 密钥，无 Δ/检出率增益",
 None,
 "不入流水线",
 "推翻前次匹配理由"),
("000060","A","G3",
 "1/ε 而非 1/ε²；2^240/2^80→2^145 具体界；Lean 全证",
 " reduction、例子、黑箱下界一致",
 "要求可逆向运行的单一量子电路 + 解码器对任意宽度量子电路仍难；与经典计数审计无接口",
 None,
 "不入流水线",
 ""),
("000095","A","G3",
 "T²S ≥ N^{1−o(1)} 对所有量子算法成立；Lean 全证五项权衡 + code 算具体尺寸",
 "多个相关碰撞问题权衡一致",
 "时间—内存权衡对碰撞搜索有意义，但 V_diag 审计对象是 57 个已知密钥的字节分布，不是碰撞搜索；对降噪无增益",
 None,
 "不入流水线",
 ""),
("000090","A","G2",
 "125 个竞赛提交 + 478 个 ePrint 方案；57% vs 7%、24% vs 6%；designs.csv + Lean 复算计数",
 "分类由 LLM 在知道方案结局的情况下做出：改判有陷阱者后 57%/7%→45%/10%；2026 盲测 inconclusive；generic 过半为格、不独立。恰是四门论文 G2 的批次/事后效应失效模式",
 None, None,
 "不入流水线；仅借鉴「逐门实证计数」的形式",
 "前次「可直接引用为经验审计范例」撤回"),
("000082","A","G3",
 "N^{0.99} 内存下优势 ≤ N^{−(log N)/6} 的严格证明",
 "经典与量子存款界一致",
 "与胖坑无接口；内存下界不对应任何诊断量",
 None,
 "不入流水线",
 ""),
("000211","A","G3",
 "bias q^{−r} ⇒ 至多 C·r 个乘积之和；完整证明；Chen & Ye 独立证明同猜想",
 "一般有限域一致",
 "C=(2k)^{2k}，k=4 即 1700 万；原文明言「about growth and not constants」，无高效求解算法，不能作定位器",
 None,
 "不入流水线",
 ""),
("000199","A","G3",
 "O(n/log²n) 最优；Lean 全证",
 "单轮与多轮结论一致",
 "常数极大：log n 需超过一千万，下界才低于 n；与 m=32 批规模不匹配，且 V_diag 已有 DE 校正与 30% 干扰稀疏信号下 AUC=1.00 实证",
 None,
 "不入流水线",
 ""),
]

assert len(D) == 22
pass_n = sum(1 for x in D if x[2] == "PASS")
g1_n = sum(1 for x in D if x[2] == "G1")
g2_n = sum(1 for x in D if x[2] == "G2")
g3_n = sum(1 for x in D if x[2] == "G3")
g4_n = sum(1 for x in D if x[2] == "G4")

def badge(g, stop):
    if g is None: return '<span class="b off">—</span>'
    if stop == g: return '<span class="b no">✗ 止</span>'
    return '<span class="b ok">✓</span>'

rows = []
for num, lvl, stop, g1, g2, g3, g4, verdict, overturn in D:
    url = "https://github.com/anthropics/crypto-notes/tree/main/notes/" + num + "-" + slug[num]
    cls = "pass" if stop == "PASS" else "stop"
    rows.append(f'''<tr class="{cls}" data-stop="{stop}" data-lvl="{lvl}">
      <td class="num">{num}<div class="lv {lvl}">{lvl}</div></td>
      <td><a href="{url}" target="_blank">{html.escape(cards[num])}</a>
        <div class="verdict">{html.escape(verdict)}</div>
        {f'<div class="over"><b>修正</b>：{html.escape(overturn)}</div>' if overturn else ''}
      </td>
      <td>{badge(g1,stop)}<div class="ev">{html.escape(g1)}</div></td>
      <td>{badge(g2,stop)}<div class="ev">{html.escape(g2) if g2 else '<span class="muted">未进入</span>'}</div></td>
      <td>{badge(g3,stop)}<div class="ev">{html.escape(g3) if g3 else '<span class="muted">未进入</span>'}</div></td>
      <td>{badge(g4,stop)}<div class="ev">{html.escape(g4) if g4 else '<span class="muted">未进入</span>'}</div></td>
      <td><span class="stopped s{stop.replace('PASS','P')}">{stop if stop!="PASS" else "全过"}</span></td>
    </tr>''')

doc = f'''<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>胖坑降噪四关 × crypto-notes S10+A12 审计报告</title>
<style>
:root{{--bg:#0d1117;--card:#161b22;--card2:#1c2129;--bd:#30363d;--tx:#e6edf3;--mu:#9198a1;--acc:#58a6ff;--ok:#3fb950;--no:#f78166;--warn:#d29922;}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--tx);font:14px/1.6 -apple-system,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif}}
.wrap{{max-width:1500px;margin:0 auto;padding:32px 22px 80px}}
h1{{font-size:27px;margin:0 0 6px;letter-spacing:-.02em}}h2{{font-size:19px;margin:34px 0 12px;padding-bottom:8px;border-bottom:1px solid var(--bd)}}
.sub{{color:var(--mu);margin:0 0 20px}}
.stats{{display:flex;gap:10px;flex-wrap:wrap;margin:16px 0 24px}}
.stat{{background:var(--card);border:1px solid var(--bd);border-radius:10px;padding:11px 16px;min-width:128px}}
.stat b{{display:block;font-size:22px;color:var(--acc)}}.stat span{{font-size:12px;color:var(--mu)}}
.stat.p b{{color:var(--ok)}}.stat.n b{{color:var(--no)}}.stat.w b{{color:var(--warn)}}
.panel{{background:var(--card);border:1px solid var(--bd);border-radius:12px;padding:16px 20px;margin:12px 0}}
.g4{{border-left:4px solid var(--no)}}
table{{width:100%;border-collapse:collapse;background:var(--card);border:1px solid var(--bd);border-radius:10px;overflow:hidden;table-layout:fixed}}
th,td{{padding:11px 10px;border-bottom:1px solid var(--bd);vertical-align:top;text-align:left}}
th{{background:var(--card2);font-size:12px;color:var(--mu);font-weight:600;position:sticky;top:0;z-index:2}}
col.c1{{width:76px}}col.c2{{width:28%}}col.c3,col.c4,col.c5,col.c6{{width:15.6%}}col.c7{{width:60px}}
tr.pass td{{background:rgba(63,185,80,.06)}}
tr:hover td{{background:rgba(88,166,255,.06)}}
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
<h1>胖坑降噪四关 × crypto-notes（S10 + A12）审计报告</h1>
<p class="sub">审计对象：前次匹配报告筛出的 S 级 10 篇、A 级 12 篇，共 22 篇（不扩扫）。判据：<code>four-gate-audit/manuscript/manuscript.tex</code> 的 G1–G4 与 <code>oracle_free_diagnostic.tex</code> 的 V_diag 定理。</p>
<p class="sub">补充：<a href="g4_addendum.html" style="color:var(--acc)">G4 补审附表（16 篇止于 G3 的独立机制判词）→</a> 串行止门位置不变，G4 列已无空缺。</p>

<div class="stats">
  <div class="stat p"><b>{pass_n}</b><span>四关全过 · 可引用/落地</span></div>
  <div class="stat w"><b>{g2_n}</b><span>止于 G2 · 内部不一致</span></div>
  <div class="stat n"><b>{g3_n}</b><span>止于 G3 · 量级/增益不足</span></div>
  <div class="stat n"><b>{g4_n}</b><span>止于 G4 · 机制错配</span></div>
  <div class="stat"><b>22</b><span>受审总数（G1 全过）</span></div>
  <div class="stat n"><b>19/22</b><span>匹配阶段假信号被拦下</span></div>
</div>

<h2>一、四关的操作化判据（对 22 篇研究笔记怎么用）</h2>
<div class="panel">
<ul>
<li><b>G1 统计显著性 / 证据强度</b>（很低）→ 候选命题是否有明确可检验的定量陈述，并有可复验的证据（数值表、代码、Lean 形式化、精确计数）？仅定性类比即止。</li>
<li><b>G2 分半稳定性 / 内部一致性</b>（低）→ 结论在多个独立实例、参数、噪声水平下是否一致？是否依赖事后分类或单一构造？对应原文的 <code>r_split &gt; 0.20</code>。</li>
<li><b>G3 实质量级 / 效应量</b>（低）→ 迁移到 V_diag 后，对 <code>Δ(q',q)</code>、检出率、抗污染能力是否有实质增益，且代价可承受？对应 <code>V_norm = √(χ²/(k−1)) ≥ V_norm*</code>；存在性但常数荒谬即止。</li>
<li><b>G4 机制有效性</b>（高，唯一能拦「完美假信号」的门）→ 依赖的零分布/生成机制是否明确列出、可核验，且与胖坑真实数据机制（Milk Sad 弱 PRNG 密钥、m=32×k=256 分箱计数、<code>λ=mnΔ</code>、<code>v_α=√(χ²_(k−1,1−α)/(k−1))</code>）相容？对应原文「零分布由正确的数据生成机制导出」。</li>
</ul>
<div class="formula">四关串行：任一门失败即停止；仅 G4 能拦下前 3 门全过的「看起来完美」的假信号。</div>
</div>

<h2>二、逐篇过门结果（22 篇）</h2>
<div class="ctrl">
  <button class="on" data-f="">全部 22</button>
  <button data-f="PASS">四关全过 3</button>
  <button data-f="G2">止于 G2 · 1</button>
  <button data-f="G3">止于 G3 · 16</button>
  <button data-f="G4">止于 G4 · 2</button>
  <button data-f="S">仅 S 级 10</button>
  <button data-f="A">仅 A 级 12</button>
</div>
<table><colgroup><col class="c1"><col class="c2"><col class="c3"><col class="c4"><col class="c5"><col class="c6"><col class="c7"></colgroup>
<thead><tr><th>编号</th><th>标题 · 结论 · 对前次匹配的修正</th><th>G1 证据强度</th><th>G2 内部一致性</th><th>G3 实质增益</th><th>G4 机制有效性</th><th>止于</th></tr></thead>
<tbody>{''.join(rows)}</tbody></table>

<h2>三、四关全过：仅 3 篇可进入证据链</h2>
<div class="passlist">
<div class="pc"><h3>000037 · Neither dual distance nor expansion makes noisy 3-XOR hard</h3>
<p><b>角色</b>：反例库 + V_diag 并联第二诊断（需代数结构可构造）。</p>
<p><b>为什么过 G4</b>：自行明示适用条件（需抵消矩阵）与未决边界；「Expansion is no substitute for randomness」从密码学内部证明「FDR/稳定性/效应量都不是零分布正确的替代」。</p></div>
<div class="pc"><h3>000011 · Notes on a design for a Bitcoin cryptography upgrade</h3>
<p><b>角色</b>：第 4 道门的工程交付格式。</p>
<p><b>为什么过 G4</b>：机制—假设—有效范围清单 + 156 条最小破坏向量 + check.sh，且明说随提案修订而变动、不得当现行协议结论；与 Milk Sad 同属比特币生态。</p></div>
<div class="pc"><h3>000131 · The black-box hypothesis is false under standard assumptions</h3>
<p><b>角色</b>：第 4 道门的理论背书（论文论证引用，非算法）。</p>
<p><b>为什么过 G4</b>：证明「读结构」与「只查询」不等价，且自限边界（人为性质、只省运行时间），支撑「G4 不能由纯黑箱测试替代」。</p></div>
</div>

<h2>四、拦下的三类典型噪声（值得记住）</h2>
<div class="panel g4">
<ul>
<li><b>G2 拦下 000090（「57% vs 7%」实证计数）</b>：看似最可引用的经验数据，分类却由 LLM 在知道方案结局后做出；改判有陷阱者后 57%/7% 变 45%/10%，2026 盲测 inconclusive，generic 样本过半是格、彼此不独立。这正是四门论文 G2 的批次/事后效应在真实数据中的翻版——前次「可直接引用」必须撤回。</li>
<li><b>G4 拦下 000091（事前预警）</b>：Lean、模拟、Rust 一应俱全，但要求噪声过程满足单调性（「运气在噪声里、减少噪声永不吃亏」）；Milk Sad 弱 PRNG 是固定样本上的静态分布误设，不是迭代攻击者逐步减噪。机制错配比「证据不足」更隐蔽：前 3 门全过，只有 G4 能识别。</li>
<li><b>G3 拦下 16 篇的两种死法</b>：① 常数/代价不可用（000133 的 2^54、000210 的 C&gt;10^13、000211 的 C=(2k)^(2k)、000141 的 k≈1300 万、000199 的 log n&gt;10^7）；② 问题不同构、增益≈0（000188/000128/000059/000082/000095/000060 与 V_diag 无可计算接口，000208 的噪声阈值方向与目标相反）。其中 <b>000128、000208、000059</b> 的前次匹配理由属词语联想，本次直接推翻。</li>
</ul>
</div>

<h2>五、按审计结果修正落地顺序</h2>
<div class="panel">
<ul>
<li><b>保留（第 4 门闭环）</b>：以 <code>000011</code> 的清单格式写胖坑 SOUNDNESS / 机制—假设—有效范围表；以 <code>000037</code> 的反例库支撑「只有机制检查能拦完美假信号」；以 <code>000131</code> 支撑「黑箱测试不能替代机制检查」。</li>
<li><b>挂起（需先补机制定义）</b>：<code>000201</code> 的波纹检验——除非先为胖坑字节分箱定义出可核验的「真实码约束」与高阶结构，否则不构成检验器。</li>
<li><b>撤回</b>：前次路线 A 中 000133/000140/000210 的「诊断增强与根因定位」，路线 B 中 000091 的「事前预警」，路线 C 中 000188 的样本量相变与 000130 的份额拆分。V_diag 的解析阈值 <code>v_α</code>、非中心参数 <code>λ=mnΔ</code> 与设计效应校正本身已自足，无需从这批笔记借零件。</li>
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
