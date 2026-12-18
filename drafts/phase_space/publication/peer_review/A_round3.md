# 模拟 Reviewer A 三审 · 数学分析

审查修订后的 [正文](../main.tex)、[补充材料主文件](../supplement.tex)、[相干边界证明](../supplement_parts/coherent.tex)、[损耗和截断证明](../supplement_parts/loss.tex) 与 [参考文献](../references.bib)。此为独立内部模拟审稿，未向期刊提交。

---

## 1. 致命错误（Fatal errors）

在所审阅的逻辑主干（分布型 Green 比较、临界值论证、Fejér 逼近、均匀损耗线性化、混合态纯化与移动圆盘、中心化 Fock 截断上下界）中，**核心定理的证明链条是成立的**；但文件中存在**两处实质性的公式/陈述错误**（均属于必须立即修正的符号残留或定量不自洽，若按字面执行会导致结果不成立）：

1. **`coherent.tex` 中 `M -> s` 符号统一不彻底导致的未定义符号与符号冲突（7 处）**：
   在 [相干边界证明](../supplement_parts/coherent.tex) 中，`s \ge 1` 为模态数，而旧记号 `M` 残留在以下 6 行共 7 处：
   - 第 74 行：`-2^MA(f) for f and -2^s for the vacuum`（应为 `-2^s A(f)`）。
   - 第 484–485 行：`A(f_{t,L})\longrightarrow1+Mt,\qquad m(f_{t,L})\longrightarrow1+Mt^2`（应为 `1+st` 与 `1+st^2`）。
   - 第 507 行：`P_s(t)=Mt+\binom s2t^2`（应为 `P_s(t)=st+\binom s2 t^2`；第 510 行 `D(f_{t,L})\longrightarrow 2P_s(t)` 正依赖 $(1+st)^2-(1+st^2)=2(st+\binom s2 t^2)$）。
   - 第 509 行：`\|W_{f_{t,L}}\|_1\longrightarrow1+Mt^2+\frac4\pi P_s(t)`（应为 `1+st^2`）。
   - 第 515 行：`\widehat D(f_{t,L})\longrightarrow \frac{2P_s(t)}{(1+Mt)^2}>0`（应为 `(1+st)^2`）。
   - 第 518 行：`D_{\mathrm{phys}}\!\left(\frac{f_{t,L}}{\sqrt{m(f_{t,L})}}\right) \longrightarrow \frac{2P_s(t)}{1+Mt^2}>0`（应为 `1+st^2`）。
   这不仅在 `coherent.tex` 中引入了未定义符号 `M`，而且与 `main.tex`（第 63 行）及 `loss.tex`（第 84 行）中表示中心化 Fock 截断的 `M` 直接冲突。

2. **`main.tex` 第 54 行（及第 88 行）两能级 witness 的 Fock 系数与输入缺陷上界 $\delta$ 矛盾**：
   - `main.tex` 第 54 行声称：精确过渡 $C(\lambda)$ 由 `two-level vacuum--Fock witnesses \propto\ket{0}+t\ket{2k} with k/L_\delta\to 1 and t=\delta/3` 达到（第 88 行亦复述 `\propto\ket{0}+t\ket{2k}`）。
   - 然而 [loss.tex](../supplement_parts/loss.tex) 第 69 行实际构造的测试态为 $1 + h_t(z) = 1 + t z^{2k}/(2^k k!)$，其 Fock 展开系数在 $\ket{0}$ 上为 $1$，在 $\ket{2k}$ 上为 $t\sqrt{\binom{2k}{k}}/2^k \sim t/(\pi k)^{1/4}$，**而非 $t$**。
   - 若按 `main.tex` 字面取 Fock 叠加 $\propto \ket{0}+t\ket{2k}$ 且 $t=\delta/3$，则其 Bargmann $A$-范数扰动为 $A(t z^{2k}/\sqrt{(2k)!}) = t\cdot 2^k/\sqrt{\binom{2k}{k}} \sim \frac{\delta}{3}(\pi k)^{1/4}$，从而输入缺陷 $\mathcal{D} \sim \frac{2}{3}\delta(\pi L_\delta)^{1/4} > \delta$（当 $\delta\downarrow 0$ 时发散比大于 1），**不再属于容许集合 $0<\mathcal{D}(\rho)\le\delta$**。此外，$k/L_\delta\to 1$ 尚需像 $k=\lceil L+L^{3/4}\rceil$ 那样满足 $k-L\to+\infty$。

---

## 2. 主要修改意见（Major revisions）

1. **同一符号 $B_s(\delta)$ 在 `main.tex` 与 `coherent.tex` 中的定义域不匹配**：
   `main.tex` 第 37 行用物理缺陷球 $0<\mathcal{D}(\rho)\le\delta$ 定义 $B_s(\delta)$；`coherent.tex` 第 48–50 行用射影归一化 $A(f)=1$ 且 $0<D(f)\le\delta$ 定义同一符号 $B_s(\delta)$（对应物理缺陷 $\le\delta/(1-\delta)$）。建议在 `coherent.tex` 中将 $A=1$ 归一化下的上确界记为 $\widehat B_s(\delta)$，并显式写出 $B_s(\delta)=\widehat B_s(\delta/(1+\delta))$。
2. **`main.tex` Eq. `(5)` 中 $\mathcal{N}(1+h)$ 未在正文定义**：
   `main.tex` Eq. `(1)` 仅对迹一态定义 $\mathcal{N}(\rho)$，而第 78 行对未归一化的 $1+h$ 直接写出 $\mathcal{N}(1+h)$，应显式交代齐次定义或归一化后 $[1+m(h)]\mathcal{N}(\psi)$ 的对应关系，以及 $\dd V=(4\pi)^s\dd\mu$ 的参考测度。
3. **Result III 中截断参数 $M=M(\delta)\in\mathbb{N}_0$ 的量词与依赖关系需显式化**：
   `main.tex` 第 63–67 行与 `loss.tex` 第 84–95 行应明写极限针对随 $\delta\downarrow 0$ 变化的整数序列/函数族 $M=M(\delta)$。
4. **补充材料 `coherent.tex` 第 438–441 行一致误差细节**：
   明确写出对足够小的 $\delta_s$ 有 $T(f)\ge 1/2$，故 $D_0\le d\le 2D_0\le 2\delta$，使 $1/\log(1/d)=O_s(1/\log(1/\delta))$ 一致成立。

---

## 3. 次要修改意见（Minor revisions）

1. **跨文件置换算符角标约定差异**：在 `coherent.tex` 第 30、144 行加注说明 $\Pi_{z/2}$ 使用 Bargmann 核标签 $z/2=\bar\alpha$。
2. **`loss.tex` 第 222–225 行 `z` 符号局部复用**：改用与第 8 行一致的 Bargmann 变量 `a`。
3. **常数命名一致性**：`coherent.tex` 第 51 行直接写出对应主文的常数 $K_s$。
4. **“defect topology” 用语精确化**：`main.tex` 第 41 行精确指明按 $\mathcal{D}(\rho)\to 0$ 的缺陷邻域度量。
5. **参考文献核对**：检查 `references.bib` 中未被引用的冗余条目是否保留。

---

## 4. 结果的重要性（Significance）

本文在任意固定有限模数 $s\ge 1$ 的完整有限缺陷纯态空间 $\mathcal{F}^1_s$ 上将局部 Wigner 负性-Husimi 缺陷效率的尖锐极限确立为 $2/\pi<1$，肯定了 Gagatsos 猜想的纯态局部版本（含跨所有二分划具 Schmidt 秩 2 的多模纠缠态）；揭示了纯损耗下非对易交叉律 $C(\lambda)=(2/\pi)e^{-\lambda}$ 与固定损耗输出幂律衰减；证明了中心化 Fock 截断的对数临界尺度 $M\sim\ln(1/\delta)$。

---

## 5. 原创性风险（Originality risks）

均匀控距依托 Frank–Nicola–Tilli (2025) 定量 Wehrl 稳定性，$\eta=1/2$ 正性源于已知光学恒等式；但利用径向平滑 Jensen 势 $G_s$ 在复值平面作圆周均值比较、以中心化内能吸收二次 Hilbert 质量得出 $2/\pi$ 的上界证明具有实质方法论原创性。全局单模猜想、无损混态锐常数、输出交叉函数及 $1\le c<2$ 的截断最优曲线仍开放。

---

## 6. 是否适合 PRL（Suitability for PRL）

在**修正第 1 节所述两处致命错误及第 2 节的主要记号一致性问题**之后，**适合发表于 PRL**。

---

## 7. 可执行的修改建议（Actionable recommendations）

1. 立即将 `coherent.tex` 第 74、484、485、507、509、515、518 行的 7 处残留 `M` 替换为 `s`。
2. 立即修正 `main.tex` 第 54 与 88 行的两能级 witness 系数为 $\propto\ket{0}+t\,2^{-k}\sqrt{\binom{2k}{k}}\ket{2k}$（$t=\delta/3$，$k=\lceil L+L^{3/4}\rceil$，$L=\ln(1/t)$）。
3. 区分 `coherent.tex` 中的 $\widehat B_s(\delta)$ 与物理 $B_s(\delta)=\widehat B_s(\delta/(1+\delta))$，补充 $D_0\le d\le 2\delta$，并在 `main.tex` Eq. `(5)` 前定义齐次 Wigner 密度与负性记号。
4. 显式化 `M=M(\delta)` 量词并修改第 3 节的次要记号。
