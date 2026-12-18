# 模拟 Reviewer C 四审 · PRL 编辑复核

对照 [三审意见](C_round3.md) 逐项复核修订后的 [正文](../main.tex)、[正文 PDF](../main.pdf)、[AI 使用记录](../AI_use_record.md)、[三幅图形](../figures/) 与 [版面与词数报告](../verification_logs/final_revision/layout.json)。

---

## 1. 三审意见逐项关闭

1. **`Proof mechanisms` 可读性与归一化说明——实质关闭。** `main.tex` 第 74–84 行清晰交代齐次密度 $\widetilde{W}_f$、测度 $\dd V=(4\pi)^s\dd\mu$、$I_1(h)$ 与 $I_\eta(h)$，并直观阐明单方向实投影与全相位角平均比 $\langle|\cos\theta|\rangle=2/\pi$；`A-norm continuity` 亦进一步改为非专业读者更易理解的 `integrable-overlap ($\mathcal{F}^1_s$) continuity`。
2. **`ChabaudMarkhamGrosshans2020` 与固定原点对比——已关闭。** 第 63 行已引用 `[16]` 并对比固定实验室基底与中心化基底。
3. **图表一致、字号与 LaTeX 警告——已关闭。** 坐标轴统一使用 `\ln` 与 `\pi\mathcal{N}(\mathcal{L}_\eta\rho)/(2\mathcal{D}_{\rm in})`；图 1 图注补全 `(\varepsilon=0.06)`；图 2 图注说明 `1.00228` 正修正；`main.log` 中 `float is stuck` 与 `Deferred float stuck` 警告全部清零。
4. **PRL 篇幅规范——已通过。** 摘要 594 字符（$\le 600$），正文 4 页，总折算词数约 `3012 < 3750`，16 条引用与交叉标签零缺失。
5. **`AI_use_record.md` 与披露对齐——文本已对齐，保留外部投稿人类阻塞项。** 三阶段表格与 `main.tex` 第 98 行一致；真实作者、单位、基金、数据公开链接与人类已完成核验声明仍待人类负责人签署后才能外投。

## 2. 结论

**达到内部定稿与人类最终核验标准；外投须待人类作者完成全部证明复核并签署署名与声明后方可进行。**
