# 模拟 Reviewer B 三审 · 连续变量量子信息与量子光学

审查对象为 [正文](../main.tex)、[相干边界证明](../supplement_parts/coherent.tex)、[损耗和截断证明](../supplement_parts/loss.tex)、[范围与限制](../limitations.md)、[三幅图形](../figures/) 及 [制图脚本](../reproducibility/figures/make_figures.py)。此为独立内部模拟审稿。

---

## 1. 致命错误

1. **主文 Eq. `(3)` 下方的两能级见证态表达式在数学上不成立（违反可行域且缩放条件不充分）**
   - **位置**：`main.tex` 第 54 行（及第 88 行）；对比 `supplement_parts/loss.tex` 第 69–80 行。
   - **问题**：`main.tex` 第 54 行称 $C(\lambda)=(2/\pi)e^{-\lambda}$ 可由 $\propto \ket{0}+t\ket{2k}$（$k/L_\delta\to 1$，$t=\delta/3$）达到。但 `loss.tex` 第 69 行使用的 Bargmann 扰动 $h_t(z)=t\,z^{2k}/(2^k k!)$ 对应 Fock 系数为 $t\sqrt{\binom{2k}{k}}/2^k \sim t(\pi k)^{-1/4}$。若字面取 Fock 系数 $t=\delta/3$，则输入缺陷 $\mathcal{D}_{\rm in}\sim \frac{2}{3}(\pi k)^{1/4}\delta > \delta$，**超出可行域 $0<\mathcal{D}(\rho)\le\delta$**。且仅有 $k/L_\delta\to 1$ 不足以保证 $|h_t|\to\infty$ 于支撑壳层上（需 $k-L\to+\infty$，如 $k=\lceil L+L^{3/4}\rceil$）。

---

## 2. 主要修改意见

1. **证明机制段未声明即切换 Wigner 密度参考测度并混用齐次记号**（`main.tex` 第 28–35 行 vs 第 76–78 行）：需显式区分相对于 $\dd\mu$ 的 $W_\rho$ 与相对于 $\dd V=(4\pi)^s\dd\mu$ 的齐次密度 $\widetilde W_f$，补全 Eq. `(5)` 左端齐次定义，并补充二阶点态界 $|W_h|\le (2\pi)^{-s}m(h)$ 以封闭 $|z|\le S$ 正性逻辑。
2. **补充材料 `coherent.tex` 残留 7 处模态符号 `M`**（第 74、484、485、507、509、515、518 行）：需全部改为 `s`。
3. **主文与 `coherent.tex` 中 $B_s(\delta)$ 参数化归一化不一致**：需显式连接射影 $A=1$ 上确界与物理迹一上确界。
4. **输出缺陷界中对 Frank–Nicola–Tilli 混合态适用的引证链条偏松**（`loss.tex` 第 150 行）：需明确说明 Theorem 3 与 Remark 12 对一般密度算符 Husimi 变换同样给出线性 $1-\max q_\sigma\le C\mathcal{D}(\sigma)$。
5. **Fig. 2 的 `verified numerical evaluations` 措辞略过强**（`main.tex` 第 58 行）：`make_figures.py` 在双精度特殊函数上采用经验 `ROUNDING_MARGIN = 1e-9` 而非有向舍入区间算术，应改称 `enclosed double-precision numerical evaluations` 以与 `limitations.md` 一致。
6. **Result III 在数值模拟收敛诊断上的适用边界表述略偏乐观**（`main.tex` 第 88 行）：应明确其为渐近最坏情形下的必要尺度下界与低阶矩判据失灵的反例警示，而非一般态绝对误差的通用判据。

---

## 3. 次要修改意见

1. 统一 Fig. 2、Fig. 3 坐标轴与正文的自然对数记号（`\log` $\to$ `\ln`），在 Fig. 2 图注显式定义 $\mathcal{N}_\eta:=\mathcal{N}(\mathcal{L}_\eta\rho)$。
2. Fig. 3 标题的 `(schematic)` 建议改为更贴合精确解析下界与开放带叠加的 `(asymptotic regime diagram)`。
3. 第 41 行 `amplitude t` 改称 `relative weight t at coherent displacement Le_j`；第 84 行 $\lambda<\infty$ 误差项及 $c'<c$ 逼近细节微调。
4. 第 61 行半透射阈值处可酌情并引 `Lee1991` 与 `LutkenhausBarnett1995`。
5. 投稿前由人类替换署名、基金、利益冲突及公开数据仓库占位符。

---

## 4. 结果的重要性

完整解决了 Gagatsos (2026) 的纯态局部问题，在任意有限模数下建立 $2/\pi$ 锐常数，并用同一远区相空间干涉机制统一了损耗奇异极限与中心化 Fock 截断的对数尺度。由于所需缺陷极小（Fig. 2 达 $\mathcal{D}_{\rm in}\simeq 3.8\times 10^{-445}$），其意义在于基础资源边界与数值截断机制，而非直接实验方案。

---

## 5. 原创性风险

正确区分了定量 Wehrl 稳定性与半透射阈值等已有背景，独立贡献在于全空间锐上界证明、输入缺陷均匀交叉函数 $C(\lambda)$ 与中心化截断尺度。全局猜想与混态锐常数仍开放。

---

## 6. 是否适合 PRL

**Minor-to-Major Revision（修正上述致命公式与符号问题后适合 PRL）。**

---

## 7. 可执行的修改建议

1. 修正 `main.tex` 第 54 与 88 行两能级 witness 的二项式因子与 $k=\lceil L+L^{3/4}\rceil$ 条件。
2. 统一 `main.tex` 第 74–78 行的 $\widetilde{W}_f$、$\dd V$ 测度与二阶界 $|W_h|\le(2\pi)^{-s}m(h)$。
3. 清理 `coherent.tex` 7 处残留 `M` 并对齐 $\widehat B_s(\delta)$ 与 $B_s(\delta)$。
4. 加固 `loss.tex` 第 150 行混合态 FNT 引证。
5. 修改 `verified numerical evaluations`、`concrete convergence diagnostic`、图轴 `\ln` 与 Fig. 3 标题措辞。
