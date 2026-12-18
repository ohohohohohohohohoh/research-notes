# 模拟 Reviewer C 三审 · PRL 资深编辑视角

审查对象为 [正文](../main.tex)、[PRL 重要性说明](../prl_justification.md)、[投稿信草稿](../cover_letter.md)、[AI 使用记录](../AI_use_record.md)、[篇幅与版面报告](../verification_logs/final_revision/layout.json)、[文献综述](../literature_review.md) 与 [参考文献](../references.bib)。此为独立内部模拟审稿。

---

## 1. 致命错误

1. **署名、利益声明与人类责任尚未闭环（绝对阻断投稿）：**
   `main.tex` 第 13–14、92、94、96 行为占位文本；第 98 行 `AI Use Disclosure` 保留了 `"must independently verify all proofs, citations, and numerical outputs prior to submission"`，等于声明人类尚未完成核验，外投前必须由人类作者实际完成核验并改为正式承担责任的陈述。
2. **`Proof mechanisms` 后半段对非 Bargmann–Fock 专家不可读（违背 PRL 广谱可读性要求）：**
   `main.tex` 第 82–84 行密集使用未在正文定义的术语和记号（如 `radially smoothed Jensen potential G_s`、`circle tangent to the origin`、`center value b_0=-1/2`、`A-norm continuity`、`\psi(|h|)`、未定义即使用的 `I_\eta(h)/I_1(h)` 及 `reversing coefficients P(z)=z^M\overline{h(1/\bar z)}`），非专门研究者不先读 12 页补充材料无法理解其物理与几何机制。

---

## 2. 主要修改意见

1. **未定义记号与归一化跳跃（`main.tex` 第 74–78 行）：** 明确说明 $f=1+h$ 的齐次/归一化对应及 $\rho_s$ 相对于 $\dd V=(4\pi)^s\dd\mu$ 的参考测度。
2. **缺失与结果 III 直接相关的“恒星表示”核心文献：** `references.bib` 已收录 `ChabaudMarkhamGrosshans2020`（PRL 2020），正文结果 III 应当引用以界定有限 Fock 支撑/恒星秩背景。
3. **固定原点截断与中心化截断的物理对比留白：** 第 63 行应补充一句物理直观对比说明固定实验室基底与中心化基底的差异。
4. **AI 使用记录与正文披露口径不一致：** `AI_use_record.md` 第 7 行称 `"Two sequential AI stages"` 而后文表格实际列出 3 个阶段（含早期 `wigner_husimi` 归档）；`main.tex` 第 98 行亦应与内部记录对齐。
5. **排版告警清理：** 消除 `main.log` 中的 3 条 `float is stuck` / `Deferred float stuck` 警告，并确保图注/正文对齐。

---

## 3. 次要修改意见

1. 统一图 2、图 3 横轴 `\log` 与正文 `\ln`；图 2 纵轴明确 $\mathcal{N}_\eta$ 与 $\mathcal{N}(\mathcal{L}_\eta\rho)$ 的一致记号；适度增大坐标轴角标字号（原最小 `5.74–5.88 pt`）；图 1 图注补写 `(\varepsilon=0.06)`；图 2 图注说明 `1.00228` 反映有限缺陷正修正。
2. 引言第 24 行简要说明 $1+\mathcal{N}=\int|W_\rho|\dd\mu$（以及 Gagatsos 已证全局因子 2 界），第 30 行写出 $\Delta h_{1/2}$ 与真空值 $2s\ln 2$，第 35 行推迟或直观定义 $\mathcal{F}^1_s$，第 41 行说明 $e_j$ 为单位坐标基矢。
3. 监控摘要严格 $\le 600$ 字符（当前 594 字符）与总折算词数 $\le 3750$（当前 2840 词，仍有约 910 词空间用于提升 `Proof mechanisms` 可读性）。

---

## 4. 结果的重要性

回答了 Gagatsos 局部纯态猜想（$2/\pi<1$），并用同一远区相空间干涉尺标串联量子资源上限、纯损耗非对易交叉律与中心化 Fock 截断对数门槛，具备跨量子光学、量子信息与计算物理的 PRL 影响力。

---

## 5. 原创性风险

现有归属总体公允（Gagatsos 2026、Kenfack–Życzkowski 2004、Frank–Nicola–Tilli 2025、Cahill–Glauber 1969、Mogilevtsev 等 2009），需在结果 III 补引 `ChabaudMarkhamGrosshans2020` 并简要交代 Gagatsos 的全局因子 2 界以更准确呈现推进幅度。

---

## 6. 是否适合 PRL

**物理内容具备 PRL 潜力；当前版本需大修后复核（重写 `Proof mechanisms` 以保障非专业物理学家可读、修正技术错误、并保留人类最终核验与署名阻断项）。**

---

## 7. 可执行的修改建议

1. 利用现有 ~910 词空间彻底重写 `main.tex` 第 74–84 行 `Proof mechanisms`，清晰交代归一化/测度约定，并以几何与物理直觉阐明圆周角平均与单方向投影比 $2/\pi$、内能吸收、以及 $I_\eta(h)$ 抑制与反转多项式 $\mathrm{Gamma}(M+1,1)$ 尾部的物理含义。
2. 补引 `ChabaudMarkhamGrosshans2020` 并补充固定原点 vs 中心化截断的一句物理对比。
3. 重新生成 `fig1.pdf`–`fig3.pdf`（`\ln` 轴标、统一纵轴记号、略增字号），调整浮动体放置消除 `float is stuck` 警告。
4. 对齐 `AI_use_record.md` 的三阶段表格与 `main.tex` 第 98 行披露（保留人类核验待完成状态作为内部审阅阻断）。
