# 模拟 Reviewer B 四审 · 连续变量量子信息复核

对照 [三审意见](B_round3.md) 逐项复核修订后的 [正文](../main.tex)、[正文 PDF](../main.pdf)、[三幅图形](../figures/)、[制图脚本](../reproducibility/figures/make_figures.py)、[相干边界证明](../supplement_parts/coherent.tex) 与 [损耗和截断证明](../supplement_parts/loss.tex)。

---

## 1. 三审意见逐项关闭

1. **两能级见证态与可行域（原致命项）——已彻底解决。** `main.tex` Result II 与 Discussion 已准确写出 $\propto\ket{0}+t\,2^{-k}\sqrt{\binom{2k}{k}}\ket{2k}$（$t=\delta/3$，$k=\lceil L+L^{3/4}\rceil$，$L=\ln(1/t)$），满足 $\mathcal{D}(\rho)=2t+o(t)<\delta$ 且所有固定阶光子数矩 $\langle\hat{n}^q\rangle\to 0$。
2. **$\widetilde{W}_f$、$\dd V=(4\pi)^s\dd\mu$、$\widetilde{\mathcal{N}}(1+h)$ 与二次项逐点界——已彻底解决。** `main.tex` 第 74–80 行清晰区分密度约定并补全 $|\widetilde{W}_h(z)|\le(2\pi)^{-s}m(h)$，封闭 $|z|\le S$ 上 $\widetilde{W}_{1+h}>0$ 的逻辑。
3. **`coherent.tex` 残留 `M` 与 $B_s/\widehat B_s$ 对齐——已彻底解决。** 7 处残留 `M` 全部替换为 `s`，`coherent.tex` 第 46–56 行统一为 $K_s$ 并衔接 $\widehat B_s(\delta)$ 与 $B_s(\delta)$。
4. **混合态 FNT 引证衔接——已解决。** `loss.tex` 第 150 行明确说明 FNT Theorem 3 与 Remark 12 适用于一般迹一密度算符的 Husimi 变换，桥接 arXiv v3 证明 Eq. (36)。
5. **其余措辞与图表一致性——全部落实。** Fig. 2 改为 `244 enclosed double-precision evaluations` 并统一坐标轴为 $\lambda=(1-\eta)\ln(1/\mathcal{D}_{\rm in})$ 与 $\pi\mathcal{N}(\mathcal{L}_\eta\rho)/(2\mathcal{D}_{\rm in})$；Result III 讨论改为 `asymptotic worst-case scaling limit and a cautionary counterexample`；补引 `Lee1991`、`LutkenhausBarnett1995` 与 `ChabaudMarkhamGrosshans2020`。

## 2. 结论

**物理约定、量词边界与数值界定已完全自洽，无遗留技术错误；建议在人类作者完成署名与投稿元数据核验后接收发表。**
