> **历史草稿，2026-12-02。** 本页记录当时的版本。快照未单独保存的通用说明链接到上层资料，当前稿件见[总览](../../README.md)。

# NOT READY FOR SUBMISSION

**可供研究负责人与导师开展最终科学审阅与人工核验；尚不可直接向期刊外投。** 截至 2026 年 12 月 2 日，主文全部核心结论均已追溯至英文补充证明、冻结源稿与独立数学审计；经四轮（Round 1–4）三方独立模拟同行评审及终稿结构/记号统一润色后，限定陈述范围内**无已知未披露的致命证明缺口**，PRL 4 页正文、10 页去重编号补充材料、三幅矢量图及复现包均已编译并通过校验（因外部 PDF 阅读器占用根目录 `main.pdf`/`supplement.pdf`，最新编译版同时保存在 [reproducibility/build/](.)）。因人类作者独立数学复核、真实署名与单位、基金资助、利益冲突及公开数据仓储链接尚待完成，本包保持内部审阅状态，未向任何期刊或外部机构提交。

---

## 一、核心材料速览

| 材料 | 定位与内容 |
|---|---|
| [中文导师简报](../../supervisor_brief.md) | 两页以内中文成果简介，逐一回答 8 个核心问题（科学问题、价值、前人工作、本研究结论、核心机制、创新区别、未解决问题、AI 与人类责任）。 |
| [负责人学习指南](../../human_learning_guide.md) | 从相干态与 Husimi/Wigner 基础概念循序渐进至 Green 核比较、损耗交叉与截断证明的完整教程，附带理解检验自测题。 |
| [预期问答清单](../../anticipated_questions.md) | 导师与审稿人最可能提出的 12 个尖锐问题及严格回答。 |
| [英文主文 PDF](main.pdf) · [最新构建](main.pdf) · [REVTeX 源稿](main.tex) | 4 页 PRL 稿件（摘要 594 字符 $\le 600$；总等价词数约 3034 $\le 3750$；0 浮动体卡滞、0 超宽框），含 `Introduction`、`Definitions and physical setting`、`Main results`（`Result I–III`）、`Proof mechanisms`、`Discussion`、`Conclusion` 及规范后记。 |
| [英文补充 PDF](supplement.pdf) · [最新构建](supplement.pdf) · [REVTeX 源稿](supplement.tex) | 10 页去重编号技术证明（`Secs. S1–S3`，`Theorems S1–S4`，`Lemmas S1–S4`，`Corollaries S1–S2`，式 `(S1)–(S28)`；[相干边界](supplement_parts/coherent.tex) + [损耗与截断](supplement_parts/loss.tex)），全篇统一 `\ln`、模态数 $s$、截断阶数 $M$、$B_{\rm in}/B^{[M]}$ 与 $\widehat B_s(\delta)/B_s(\delta)$ 换算。 |
| [数学审计](../../mathematical_audit.md) · [逐结果登记](../../theorem_registry.md) | 记录 113 个编号条目的假设、状态与复核详情。 |

---

## 二、主文三项成果与未解决问题

1. **Result I · 普适相干边界锐常数（无损）：** 对任意固定有限模数 $s\ge 1$，在含纠缠态在内的完整有限缺陷纯态空间 $\mathcal{F}^1_s$ 上，$\frac{2}{\pi}\le B_s(\delta)\le \frac{2}{\pi}+\frac{K_s}{\ln(1/\delta)}$（$0<\delta<\delta_s$），极限上确界为 $2/\pi<1$。回答了 Gagatsos 纯态局部问题；未宣称关于 $s$ 一致，且无损全局猜想 $\mathcal{N}\le\mathcal{D}$ 与无损混合态锐常数仍开放。
2. **Result II · 损耗诱导的奇异极限与超越半透射全局界（单模纯损耗 $\mathcal{L}_\eta$）：** 严格区分输入缺陷与输出缺陷。**输入缺陷协议**（纯输入，$\mathcal{D}(\rho)\le\delta$）在任意固定 $0\le\eta<1$ 下效率趋零，在 $\delta\downarrow 0,\ \eta\uparrow 1$ 且 $(1-\eta)\ln(1/\delta)\to\lambda\in[0,\infty]$ 下精确收敛至 $C(\lambda)=(2/\pi)e^{-\lambda}$（由两能级低光子矩见证态 $\propto\ket{0}+t\,2^{-k}\sqrt{\binom{2k}{k}}\ket{2k}$ 与图 2 有限猫态实现；不得未经证明套用于输出缺陷或任意混合态）。**输出缺陷协议**（允许任意混合输入，$\sigma=\mathcal{L}_\eta\rho$，$\mathcal{D}(\sigma)\le\delta$）在固定 $0<\eta<1$ 下同样趋零（$1/2<\eta<1$ 有 $\mathcal{N}(\sigma)\le C_\eta\mathcal{D}(\sigma)^{1+a_\eta}$，$\eta\le 1/2$ 恒非负，$\eta=0$ 定义域为空）；同时结合半群复合 $\mathcal{L}_\eta=\mathcal{L}_{3/4}\circ\mathcal{L}_{4\eta/3}$ 与全局 $L^1$ 界，证明存在阈值 $\eta_0>1/2$ 使所有（含混合）输出在 $0\le\eta\le\eta_0$ 上**全局满足 $\mathcal{N}(\sigma)\le\mathcal{D}(\sigma)$**（Corollary S2，严格超越 $\eta=1/2$ Wigner 非负临界点），而输出协议 $\eta\uparrow 1$ 交叉函数仍开放。
3. **Result III · 中心化 Fock 截断的对数临界尺度：** 在全局相干重叠最大点中心化后限制光子数 $\le M=M(\delta)$，令 $L_\delta=\ln(1/\delta)$。$\limsup M/L_\delta<1$ 时效率趋零；$M/L_\delta\to c\in(1,2)$ 时给出构造下界 $2^{2/c}/\mathrm{B}(1/2,1-1/c)$（非全空间最优值）；$\liminf M/L_\delta\ge 2$ 足以恢复 $2/\pi$。端点 $c=1$、$(1,2)$ 全空间最优值与最小恢复比例系数（位于 $[1,2]$ 内）仍开放。完整未解清单见 [未解决问题](../../unresolved_problems.md)。

---

## 三、复核状态与验收指标

- **源稿冻结与脚本复跑：** [冻结清单](../../source_manifest.json) 含 40 个 SHA-256 锁定原始文件，9 份历史 TeX 重编译文本与原 PDF 共 68 页逐页一致（[版本比较](../../source_versions.md)）。[源脚本复跑汇总](../../verification_logs/source_runs/SUMMARY.md) 22 次运行均正常退出，Wolfram 报告 243 组通过。
- **定理数据库：** [总表 JSON](../../theorem_registry.json) 收录 113 个唯一条目，状态分布为 **54 CHECKED、41 SOURCE_PROVED、8 NUMERIC_ONLY、3 CONJECTURE、7 REJECTED、0 GAP_FOUND**（[证明依赖](../../proof_dependencies.md) · [总依赖图](../../dependency_graph.md)）。储备结果按 [范围与伴随长文方案](../../limitations.md) 留作伴随数学物理长文候选，未混入 PRL 主文。
- **图表与可复现性：** [figures/](figures) 含 3 幅高清晰矢量图，由 [make_figures.py](figure_sources/make_figures.py) 确定性生成（[图表说明](figure_sources/README.md)），Wolfram [verify_figures.wl](figure_sources/verify_figures.wl) 通过 23/23 标量校验。图 1(b) 与图 3 明确标注 `schematic`；图 2 含 244 个真实计算的有限猫态数据点，垂直误差包络半径 $<7\times 10^{-6}$（双精度特殊函数含经验舍入余量，非有向舍入区间认证）。
- **版面与参考文献：** [版面与篇幅核查](../../reproducibility/layout_and_length.md) 锁定终版 PDF 哈希；正文 16 条引文与补充材料 1 条引文（[references.bib](references.bib)）全部真实可查、零缺失引用、零浮动体卡滞警告（公开检索局限见 [文献综述](../../literature_review.md) 与 [检索记录](../../reproducibility/literature_search.md)）。
- **四轮模拟同行评审：** 保留全部 Round 1–4 审稿与修改记录（[评审总表](../../peer_review/responses.md)），包括数学分析专家（[A1](../../peer_review/A_round1.md)·[A2](../../peer_review/A_round2.md)·[A3](../../peer_review/A_round3.md)·[A4](../../peer_review/A_round4.md)）、连续变量量子信息专家（[B1](../../peer_review/B_round1.md)·[B2](../../peer_review/B_round2.md)·[B3](../../peer_review/B_round3.md)·[B4](../../peer_review/B_round4.md)）与 PRL 编辑（[C1](../../peer_review/C_round1.md)·[C2](../../peer_review/C_round2.md)·[C3](../../peer_review/C_round3.md)·[C4](../../peer_review/C_round4.md)）。
- **投稿配套草件：** [投稿信草稿](../../cover_letter.md) · [约 100 词 PRL 重要性说明](../../prl_justification.md)（97 词）· [AI 使用与核验记录](AI_use_record.md) · [阻断事项](../../blocking_issues.md) · [复现总入口](../../reproducibility/README.md)。

---

## 四、下一步必须由人类负责人完成的工作

1. **逐条亲验数学证明：** 独立重推并确认 [supplement.pdf](supplement.pdf) 中的值平面 Green 核比较与 Fejér 逼近、损耗一致线性化与混合态纯化、以及中心化截断 $\mathrm{Gamma}$ 尾与 $c=2$ 端点极限。
2. **核实文献与优先权措辞：** 使用机构全文数据库复核 [literature_review.md](../../literature_review.md) 与 [novelty_matrix.md](../../novelty_matrix.md) 中的近邻文献定位。
3. **补全真实元数据与法律/伦理声明：** 替换 [main.tex](main.tex) 与 [supplement.tex](supplement.tex) 中的作者、单位、贡献分工、基金资助、利益冲突占位符。
4. **发布公开数据与更新 AI 披露：** 将代码与数据归档至永久公开仓储（如 Zenodo），更新 `Data availability` 链接，将 `AI Use Disclosure` 更新为人类已完成核验并全权负责的正式陈述，然后签署 [cover_letter.md](../../cover_letter.md) 外投。
