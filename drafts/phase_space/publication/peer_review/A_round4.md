# 模拟 Reviewer A 四审 · 数学分析复核

对照 [三审意见](A_round3.md) 逐项复核修订后的 [正文](../main.tex)、[相干边界证明](../supplement_parts/coherent.tex)、[损耗和截断证明](../supplement_parts/loss.tex)、[正文 PDF](../main.pdf)（4 页）与 [补充 PDF](../supplement.pdf)（12 页）。

---

## 1. 三审意见逐项关闭

1. **`coherent.tex` 中 7 处残留 `M`（致命项 1）——已关闭。** 原第 74、484、485、507、509、515、518 行的所有模态数均已替换为 `s`（现行号第 75、483、484、506、508、514、517 行），全文已无任何残留 `M`。
2. **两能级 witness 系数与可行性（致命项 2）——已关闭。** `main.tex` Result II 与 Discussion 均已修正为 Bargmann 扰动 $h_t(z)=t\,z^{2k}/(2^k k!)$ 对应的归一化态 $\propto\ket{0}+t\,2^{-k}\sqrt{\binom{2k}{k}}\ket{2k}$（$t=\delta/3$，$k=\lceil L+L^{3/4}\rceil$，$L=\ln(1/t)$），满足 $\mathcal{D}(\rho)=2t+o(t)<\delta$ 且与 `loss.tex` 第 69 行完全一致。
3. **定义、归一化与量词对齐（主要项 1–4）——已关闭。** `coherent.tex` 第 46–56 行采用 $K_s$ 与射影归一化 $\widehat B_s(\delta)$ 并给出 $B_s(\delta)=\widehat B_s(\delta/(1+\delta))\le\widehat B_s(\delta)$；第 439–440 行显式写出 $D_0\le d\le 2D_0\le 2\delta$；`main.tex` 第 76–79 行严格定义相对 $\dd V=(4\pi)^s\dd\mu$ 的 $\widetilde W_f$ 与齐次 $\widetilde{\mathcal{N}}(1+h)=[1+m(h)]\mathcal{N}(\psi)$；`main.tex` 第 63 行与 `loss.tex` 第 84 行明确 $M=M(\delta)\in\mathbb{N}_0$。
4. **次要项——已关闭。** `coherent.tex` 第 30 行与 `main.tex` 第 76 行对齐 $\Pi_{z/2}$ 约定；`loss.tex` 第 222–225 行改用 `a`；`main.tex` 第 41 行精确化为 `as \mathcal{D}(\rho)\downarrow 0`。

## 2. 结论

**数学上无遗留错误，通过内部数学审稿。** 仅剩人类作者确认署名、单位、基金、公开数据链接与 AI 披露承担责任的非数学外部投稿阻塞项。
