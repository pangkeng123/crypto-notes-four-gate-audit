# -*- coding: utf-8 -*-
"""G4 补审附表：对主报告中止于 G3 的 16 篇，按外部机制标尺补出独立 G4 判词。"""
import html, json

_all = json.load(open("cards.json", encoding="utf-8"))
cards = {c["dir"][:6]: c["title"].split(": ", 1)[-1] for c in _all}
slug = {c["dir"][:6]: c["dir"].split("-", 1)[1] for c in _all}

# num, 该笔记的随机性/零分布模型, 与 M1-M4 的冲突, 判定, 重进条件/保留价值, 类别
A = [
("000133","两个随机电路 C0/C1 的输出分布，统计距离 ≥α 或 ≤β 的判定问题；极化靠哈希电路随机输入",
 "M4 冲突：胖坑不是「两电路二选一」，而是「给定零分布 q 与观测计数 c」；M2 的 Δ(q',q) 已由 V_diag 定理2 给出解析检出率 λ=mnΔ，无 SZK 归约需求",
 "机制不同构 · 不通过",
 "重进需把 M 形式化为两个黑箱可采样电路并需多项式距离判定；M 的弱 PRNG 代码直接可读，不满足","model"),
("000188","随机图植入团 / 随机张量植入低秩信号；要求 planted clique 在接近 √N 处仍难",
 "M2+M4 冲突：M 的偏离是 32 个字节位置共同对齐的「零过量」，一维方向一致，不是稀疏植入团；n>10^9 bit 与 n=57 样本相差约 7 个数量级；且依赖未证难度猜想",
 "机制不同构 + 未证猜想 · 不通过",
 "重进需证明弱 PRNG 偏置可归约到 planted clique / tensor PCA，并给出 n=57 有限样本界","model"),
("000093","F₂ 上超定随机二次系统（M≫n）的正则性与首次次数下降",
 "M4 冲突：M 的观测是 57×32 个字节值（k=256 分类计数），不是 F₂ 多项式方程组；「零分布预期」的对象不同（次数下降时点 vs χ² 分箱近似有效性）",
 "机制不同构 · 不通过",
 "仅保留为「如何证明一条零分布预期」的写法模板，与 000011/000037/000131 同属论证层，不入诊断链","template"),
("000210","有界函数 f:{0,1}^n→C 的 Gowers U⁴ 范数偏差 ⇔ 三次多项式结构",
 "M4 冲突：M 的偏差是单字节边际分布上的一阶偏置（q_i 偏移），U⁴ 处理高阶奇偶/三次相位相关；且反演只保证存在性、常数 >10^13",
 "机制不同构 + 不可计算 · 不通过",
 "重进需先证明 q_M 的偏差表现为三次相位相关而非边际零过量","model"),
("000130","可混淆电路中的线性哈希与无记忆电路，随机份额拆分使误差沿链消亡（51% 正确率门）",
 "M4 冲突：四道门是串联统计判定门，门间传递残差向量与 χ²/V_diag 标量，不是「待混淆程序 + 错误标记」；χ² 是二次型且各门共享同一份数据，无法无记忆拆分",
 "机制不同构 · 不通过",
 "重进需把 G1–G4 重写为无记忆线性哈希电路，并证明 χ² 可加性分解（目前不成立）","model"),
("000140","布尔函数 f 的输入位影响权重，总预算 O(T²)，oracle 查询模型",
 "M4 冲突：M 的「哪些分箱错」是分布参数 q_i 的估计问题，不是「哪个输入位决定布尔输出」；O(T^5) 查询模拟成本高于 n=57 下直接重算 V_diag",
 "机制不同构 · 不通过",
 "重进需把 q_i 编码为布尔输入位并给出影响权重与 Δ 的对应关系","model"),
("000128","完美正确 iO + 亚指数安全 PRP + OWF，SZK 最坏情形难 ⇔ 有损陷门函数安全",
 "M4 + 证据层级冲突：iO 目前无可信构造；M 的审计不构造陷门函数，不依赖任何计算困难性假设——V_diag 是统计诊断，非安全性归约",
 "机制不同构 + 未落地假设 · 不通过",
 "前次「熵差思路设计诊断量」属词语联想，直接推翻；无重进条件","model"),
("000208","噪声敏感输入下多项式/电路的傅里叶系数增长，ρ=1/(11d²) 时噪声多项式与随机 XOR 同分布",
 "M2+M4 冲突：该阈值描述「结构被抹平到与随机同分布」即 Δ→0，与 M 的目标「检出 Δ>0 的对齐偏置」方向相反；加噪到同分布只会令 V_diag 失效",
 "方向相反 · 不通过",
 "前次「噪声注入定量基准」用法推翻；仅可反向用作「注入噪声后 V_diag 是否按 λ=mnΔ 衰减」的压力测试参数","template"),
("000187","3SUM 最坏情形到平均情形的归约，n^{2−ε/6}，依赖 3SUM 接近 n² 的猜想",
 "M4 + 未证假设冲突：M 不涉及整数三元组求和；Alman–Vassilevska Williams 已给出更快算法，若最坏情形降至 n^1.83 结论即平凡",
 "机制不同构 + 未证猜想 · 不通过",
 "无重进条件","model"),
("000141","有限域 CSP 的二分工：反复用高斯消元删除可证伪偏解，时间 n^{O(k)}，k≈1300 万",
 "M4 冲突：M 不是约束可满足性问题，是计数分布拟合；即便形式化为 CSP，k 上界使算法不可运行",
 "机制不同构 + 不可计算 · 不通过",
 "无重进条件","model"),
("000059","LWE 秘密为同一列表的洗牌，洗牌+填充+混合复用单个实例，2^35/p 归约",
 "M4 冲突：洗牌复用是归约中「伪装同一实例」以制造不可区分，V_diag 池化是「对齐残差累积同一误设」以制造可检出，方向相反；原文自陈不适用于 FrodoKEM 与环上方案",
 "机制不同构 · 不通过",
 "前次匹配理由推翻；无重进条件","model"),
("000060","量子相干运行可逆判别器，搜索到判定从 1/ε² 降到 1/ε；要求单一可逆电路与任意宽度量子电路下解码仍难",
 "M4 冲突：M 是经典字节计数审计，无量子电路、无可逆判别器；还需约 2 log₂(1/ε) 备用校验，与 n=57 固定样本冲突",
 "机制不同构 · 不通过",
 "无重进条件","model"),
("000095","随机函数黑箱下量子碰撞搜索的 T²S ≥ N^{1−o(1)} 时间—内存权衡",
 "M1+M4 冲突：M 的 57 个私钥是已知的弱 PRNG 输出，审计任务是分布拟合而非找碰撞；原文自陈 SHA-2/SHA-3 含可逆部件，查询部件者落在黑箱定理外，弱 PRNG 更不在其内",
 "机制不同构 · 不通过",
 "无重进条件","model"),
("000082","只读 transcript + 对手内存 < N^{0.99} 的密钥协商，优势 ≤ N^{−(log N)/6}",
 "M4 冲突：M 不涉及双方协议或对手内存约束；诊断量不对应任何内存下界",
 "机制不同构 · 不通过",
 "无重进条件","model"),
("000211","多重线性型的偏差 q^{−r} ⇔ 至多 C·r 个乘积之和，C=(2k)^{2k}",
 "M4 冲突：M 的偏差是单字节边际分布向量 q'−q，不是 k 重线性型的解析秩；C=(2k)^{2k} 在 k=4 已达 1700 万，原文明言「about growth and not constants」",
 "机制不同构 + 不可计算 · 不通过",
 "无重进条件","model"),
("000199","n 方无密码掷币，O(n/log²n) 作弊者可 99% 强迫结果；影响权重与傅里叶项",
 "M4 + 直接证据冲突：M 的污染问题是「多少异常测试能绑架池化残差」，V_diag 已有设计效应 DE 校正与 30% 方向平衡稀疏干扰下 AUC=1.00 的直接实证；掷币预算与 m=32 批规模不匹配，常数需 log n>10^7 才生效",
 "机制不同构 + 已有更强直接证据 · 不通过",
 "无重进条件","model"),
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

doc = f'''<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>胖坑降噪 G4 补审附表 · 16 篇</title>
<style>
:root{{--bg:#0d1117;--card:#161b22;--card2:#1c2129;--bd:#30363d;--tx:#e6edf3;--mu:#9198a1;--acc:#58a6ff;--no:#f78166;--warn:#d29922;--ok:#3fb950;}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--tx);font:14px/1.6 -apple-system,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif}}
.wrap{{max-width:1500px;margin:0 auto;padding:32px 22px 80px}}
h1{{font-size:26px;margin:0 0 6px}}h2{{font-size:19px;margin:32px 0 12px;padding-bottom:8px;border-bottom:1px solid var(--bd)}}
.sub{{color:var(--mu);margin:0 0 18px}}.panel{{background:var(--card);border:1px solid var(--bd);border-radius:12px;padding:16px 20px;margin:12px 0}}
.stats{{display:flex;gap:10px;flex-wrap:wrap;margin:16px 0 22px}}
.stat{{background:var(--card);border:1px solid var(--bd);border-radius:10px;padding:11px 16px;min-width:140px}}
.stat b{{display:block;font-size:22px;color:var(--acc)}}.stat span{{font-size:12px;color:var(--mu)}}
.stat.n b{{color:var(--no)}}.stat.w b{{color:var(--warn)}}
table{{width:100%;border-collapse:collapse;background:var(--card);border:1px solid var(--bd);border-radius:10px;overflow:hidden;table-layout:fixed}}
th,td{{padding:10px 10px;border-bottom:1px solid var(--bd);vertical-align:top;text-align:left}}
th{{background:var(--card2);font-size:12px;color:var(--mu);font-weight:600}}
col.c1{{width:66px}}col.c2{{width:19%}}col.c3{{width:20%}}col.c4{{width:25%}}col.c5{{width:14%}}col.c6{{width:22%}}
tr.tpl td{{background:rgba(210,153,34,.05)}}
.num{{font-family:Consolas,monospace;color:var(--acc);font-weight:700;font-size:12px}}
a{{color:var(--tx);text-decoration:none;font-weight:600}}a:hover{{color:var(--acc);text-decoration:underline}}
.v{{display:inline-block;font-size:11px;padding:2px 7px;border-radius:5px;background:rgba(247,129,102,.15);color:var(--no)}}
code{{font-family:Consolas,monospace;background:var(--card2);padding:1px 5px;border-radius:4px;font-size:12.5px;color:#a5d6ff}}
.btn{{display:inline-block;background:var(--card2);color:var(--acc);border:1px solid var(--bd);border-radius:7px;padding:6px 12px;font-size:13px;text-decoration:none;margin:6px 6px 0 0}}
ul{{margin:8px 0;padding-left:20px}}li{{margin:6px 0}}
</style></head><body><div class="wrap">
<h1>G4 补审附表 · 16 篇止于 G3 的独立机制判词</h1>
<p class="sub">配套主报告：<a class="btn" href="audit_report.html">← 返回四关审计报告</a> 本附表不改变主报告的串行止门位置（仍止于 G3），补的是「假设 G3 放行后，G4 会怎么判」的反事实压力测试。</p>

<div class="stats">
  <div class="stat n"><b>16/16</b><span>G4 补审不通过</span></div>
  <div class="stat"><b>{n_model}</b><span>机制不同构 / 前提冲突</span></div>
  <div class="stat w"><b>{n_tpl}</b><span>保留有限引用价值</span></div>
  <div class="stat"><b>0</b><span>重新进入诊断链</span></div>
  <div class="stat"><b>22/22</b><span>主报告 G4 列已无空缺</span></div>
</div>

<h2>一、外部标尺：四件必须来自胖坑数据场的东西</h2>
<div class="panel">
<ul>
<li><b>M1 机制事实</b>：Milk Sad 57 个原始 secp256k1 私钥的弱 PRNG 实现；前 4 字节 0 值占比 77.2%/77.2%/77.2%/78.9%，第 5 字节 50.9%，第 8 字节 8.8%，后段接近均匀。</li>
<li><b>M2 导出零分布</b>：由 M 导出的 <code>q_M</code> 与均匀 <code>q</code> 的偏离方向是系统性、对齐的「字节零过量」；<code>V_diag</code> 三组分箱 5.92/6.10/5.74，对应解析阈值 1.07/1.29/1.39；<code>λ = m n Δ(q',q)</code>，m=32、k=256。</li>
<li><b>M3 独立对照</b>：CSPRNG 与 hashed-address 对照组均未被报警。</li>
<li><b>M4 审计对象类型</b>：固定有限样本（n=57）上的分类计数，属<b>静态分布误设</b>；不是迭代攻击者、不是黑箱电路/哈希查询、不是多方协议、不是约束可满足性问题。</li>
</ul>
<p style="margin-bottom:0">任何笔记想通过 G4，其「随机性/零分布模型」必须能由 M1–M4 导出，而非只在词语上相似。</p>
</div>

<h2>二、逐篇 G4 补审判词</h2>
<table><colgroup><col class="c1"><col class="c2"><col class="c3"><col class="c4"><col class="c5"><col class="c6"></colgroup>
<thead><tr><th>编号</th><th>笔记标题</th><th>该笔记的随机性 / 零分布模型</th><th>与 M1–M4 的冲突点</th><th>G4 补审判定</th><th>重进条件 / 保留价值</th></tr></thead>
<tbody>{''.join(rows)}</tbody></table>

<h2>三、与主报告合并后的完整视图</h2>
<div class="panel">
<ul>
<li><b>四关全过 3 篇</b>：000037、000011、000131 —— 论证与交付格式，非负 1 篇诊断算法。</li>
<li><b>止于 G2 1 篇</b>：000090 —— 事后分类 + 样本不独立。</li>
<li><b>止于 G3 16 篇</b>：本附表已逐篇补出 G4 判词，<b>全部不通过</b>，最终止门仍为 G3。</li>
<li><b>止于 G4 2 篇</b>：000091（单调性机制错配）、000201（波纹检验器缺真实码约束，论证引用过门）。</li>
</ul>
<p style="margin-bottom:0">结论：22 篇中没有任何一篇可作为 V_diag 的新诊断零件；<code>v_α</code>、<code>λ=mnΔ</code> 与设计效应校正自足。有限引用价值仅 000093（证明零分布预期的写法模板）与 000208（仅在反向噪声压力测试中作参数），以及已全过的 3 篇。</p>
</div>
</div></body></html>'''

open("g4_addendum.html", "w", encoding="utf-8").write(doc)
print("rows", len(rows), "model", n_model, "template", n_tpl, "KB", round(len(doc.encode('utf-8'))/1024))
