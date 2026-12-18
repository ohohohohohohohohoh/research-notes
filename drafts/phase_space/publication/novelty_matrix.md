# 原创性矩阵

本文件保留此前审计记录。2026 年 12 月 3 日终轮的无损混态锐系数、猫态损耗证明、条件制备推论、文献判读及待签事项见[最终修改报告](FINAL_REVISION_REPORT.md)和[作者确认清单](AUTHOR_CONFIRMATION.md)。


检索截止 2026 年 12 月 2 日。本文中的“独立候选”表示在可核实的一手文献中未找到同一泛函、同一量词和同一极限的已知定理。引用和检索证据见[文献综述](literature_review.md)与[检索记录](reproducibility/literature_search.md)。证明可靠性服从各项的独立审计。设 \(R\) 为 Wigner 负体积的两倍除以半阶 Husimi 缺陷。无损纯态用齐次版本。

## 主结果 I–III

| 结果与本地出处 | 已知输入或直接推论 | 可主张的新内容 | 适用边界 |
| --- | --- | --- | --- |
| **I. 固定有限模数的无损相干边界**。[单模 §§1–7](frozen_sources/coherent_uniform.tex)；[多模 §§1–7](frozen_sources/coherent_multimode.tex) | Gagatsos §VII(i) 已提出单模局部极大问题，§VI 已使用远距稀释猫态。Kenfack–Życzkowski 已给出两束干涉公式。Lieb–Solovej 给出相干最小值，Frank–Nicola–Tilli Thm. 3/Remark 12 给出距离稳定性。把锐下界序列张量真空可直接升到任意固定模数。 | 统一全 \(\mathcal F^1_M\) 纯态（含模间纠缠）的 \(2/\pi\) 锐上界、有限缺陷时的对数余项，以及锐化序列的中心化切向消失。比较 Wigner 外区负部与正的 Husimi 振幅增量是核心。由 \(2/\pi<1\) 推出严格纯态局部极大，单模直接覆盖原预印本的对应局部问题。 | 固定有限 \(M\)，常数可依赖 \(M\)。局部的量是半阶缺陷。混态局部界、模数变化的一致性、多模或单模全局猜想与全局极值取到性均需各自证明。 |
| **IIa. 输入缺陷归一的固定损耗（Q03）及联合交叉函数（Q04）**。[损耗笔记](frozen_sources/loss_cutoff.tex) | Cahill–Glauber 平滑、Ivan–Sabapathy–Simon Kraus 表示、Wigner \(L^1\) 压缩和真空–\(n\) 相干项的 \(\eta^{n/2}\) 是已有输入。半透射以下的零负性直接得到。He 研究的是 Wigner 熵恢复与光子阶资源。 | \(\eta\in(1/2,1)\) 固定时全体近相干纯态输入的效率一致趋零。随 \((1-\eta)\log(1/\delta)\to\lambda\) 时给出锐交叉函数 \((2/\pi)e^{-\lambda}\)，含 \(\lambda=0,\infty\) 与极限次序不交换。由高阶偶数数态叠加取得下界本身只是证明的一半，统一上界需调用 I。 | 单模真空环境、纯输入。分母为 **输入** 缺陷，分子为输出负体积。端点 \(\eta=1\) 联系无损主结果。该公式不能挪用为输出缺陷的交叉函数。 |
| **IIb. 输出缺陷的固定纯损耗（输出定理 1）**。[输出损耗 §§1–3](frozen_sources/loss_output.tex) | 半透射 Wigner–Husimi 恒等式和损耗半群是背景。混态式 \(1-T\lesssim d\) 沿用 Frank–Nicola–Tilli v3 Thm. 3 证明 Eq. (36)，从 \(T\) 拉回输入真空权重使用已知光子丢失概率。 | 对任意迹一输入（纯态或混态），同一输出上测量的 \(R\) 在固定 \(0<\eta<1\) 的相干边界一致趋零。Hilbert 值 Bargmann 纯化和远区干涉压低给出可用幂次。 | \(\eta>1/2\) 的幂律是上界，现有结果未给出最优指数或双参数字面替换。真空环境，单模，且 \(0<d<\infty\)。\(\eta=0\) 的正缺陷域为空。 |
| **III. 中心化 Fock 最高光子数的对数临界（Q06）**。[损耗与截断笔记](frozen_sources/loss_cutoff.tex) | Bargmann 多项式与 Fock 支撑的对应以及零点视角见 Chabaud–Markham–Grosshans。泊松/伽马尾、Stirling、Fock 截断与量子模拟中的能量截断为一般背景。He 的截断方向处理不同的误差量。 | 在按最大相干重叠点位移后的空间，最高光子数 \(M/\log(1/\delta)\to c\)。证明 \(c<1\) 时效率消失，\(c>1\) 时有正效率下界，\(c\ge2\) 时恢复 \(2/\pi\)。新处在于统一必要前系数、正效率构造与锐效率充足系数三个不同结论。 | 截断条件在**中心化后**施加。光子编号指支持上限。\(c=1\) 的行为和恢复 \(2/\pi\) 的最小前系数仍待确定，后者只定位于 \([1,2]\)。不推广为关于平均光子数或任意参考系截断的阈值。 |

## 长文可保留的独立候选

| 结果与本地出处 | 原创性归类 | 文献重叠与证据边界 |
| --- | --- | --- |
| [输出损耗定理 2](frozen_sources/loss_output.tex) 的全局 \(\eta_0>1/2\) 区间 | **独立候选**。输出态的半阶 Husimi 界在一个仍允许负性的透射率区间内成立，等号限相干输出。 | 真空–单光子负盘、半透射 Wigner 正性和已知非经典深度属于背景。He 的 Shannon 熵恢复阈值 \(1/2\) 作用于另一泛函。这里仅给一个存在区间，并需保留严格性及所有分母范围的桥接。 |
| [固定未中心化 \(N\) 的锐渐近](frozen_sources/coherent_uniform.tex) | **独立候选**。\(\log S_N(\delta)\) 的锐领项由 \(E_N=\sum_{k=0}^N w^k/k!\) 的最小模零点决定，规模 \(\delta^{-1/(N+1)}\)。 | \(E_N\) 的零点和大阶几何属 Carpenter–Varga–Waldvogel；Husimi 零点的非高斯意义属 stellar 文献。新处是 Gauss 权的指数代价及对截断球面的统一性。量词为 \(N\) 固定，不能直接换成 \(N\) 随 \(\delta\) 同时增长或中心化截断。 |
| [未中心化的增长截断、\(M_N\) 极值和系数证书](frozen_sources/coherent_uniform.tex) | **新估计与直接推论混合**。对数阶的未中心化构造/必要规模及可实现的误差证书可单独保留。有限维球面的最大值存在、嵌套单调，以及有稠密性时的极限等式是直接推论。 | 有限支撑的逐项严格逃逸只推出每阶之后存在较大值，不能声称相邻 \(M_N\) 必然严格增加。充分前系数 40 是构造常数，不能与中心化问题的 1、2 合并。 |
| [二维截断 \(M_1\) 及单光子 Gaussian 轨道](frozen_sources/coherent_uniform.tex)、[中点笔记](frozen_sources/midpoint.tex) | **特定族锐结论候选**。\(\mathcal P_1\) 全局商最大值 \(R_1\) 及单光子压缩方向的严格下降，可以归入精确可解族。 | 数态和高斯变换下 Wigner 负体积已有分析；候选贡献是把 Husimi 半阶缺陷并入比分和完成全参数比较。\(R_1\) 对全 Fock 空间并非极大。 |
| [全局弱常数改进 \(W\le4B/\pi+2(2\ln2-1)/\pi\)](frozen_sources/global_half.tex) | **独立全局估计候选**。近邻含 Gagatsos 的 \(W\le2B\)、位移宇称及角平均。 | 常数改进与大 \(B\) 的 \(4/\pi\) 上极限提供全局信息。\(4/\pi\) 是上界的渐近斜率，当前材料未证明全局锐性或 \(W\le B\)。 |
| [相干猫多束分离的充分条件](frozen_sources/global_half.tex) | **适用族界候选**。明确给出中心间距及权重条件，允许若干中点重合的相消情形。 | 两相干分量 Wigner 干涉及大间距几何属已知。条件覆盖有限类型并需保留具体距离与比例前提，不能对一般多相干态宣称全局证明。 |
| [中点余量与指定子类的系数 1 证书](frozen_sources/midpoint.tex) | **方法/独立族候选**。精确的一般中点余量表象及平方多项式公式是已知核结构与高斯正交的组合。二次多项式逐点反例、新族的积分控制和有限/高次证书可量化。 | V 节及附录 B 的 Wigner 中点结构归功 Gagatsos。Aptekarev–Tulyakov 只负责固定 Laguerre 参数的渐近。对偶数重根族保留 \(n\le40\) 与充分大 \(n\) 的范围，中间未证区间不能抹去。二次逐点反例不是积分猜想的反例。 |
| [单光子二阶型、远环见证与平方子类](frozen_sources/photon_variation.tex) | **独立变分候选**。固定次数方向的二阶型、位移核与 \(z+768^{-256}z^{513}\) 严格较优的见证共同揭示局部展开不能跨次数一致。 | 负体积定义和单光子负区属 Kenfack–Życzkowski 等既有背景。平方子类的零点限制应与 stellar 结果并列。见证只超过 \(R_1\)，仍低于猜想阈值 1。 |
| [任意有限 Fock 多项式的逃逸变分与尺度系数](frozen_sources/escape_variation.tex) | **独立候选**。高阶环带可以严格提高任何非恒定有限 Fock 多项式的商，包括给定非共振尺度的首项。 | 浓度紧性和中点逃逸存在先例 Stra–Svela–Trapasso，Wigner–Husimi 商的变分机制及其统一符号仍需本稿证明。不能由“没有有限多项式极大态”推出“没有极大态”。 |
| [压缩真空扰动的非解析首项](frozen_sources/escape_variation.tex) | **独立响应候选**。关于单光子基态，固定 \(1/2<\beta<1\) 时 \(R(z+\epsilon e^{\beta z^2/2})-R_1\) 的首项是正的 \(|\epsilon|^{1/\beta}\) 乘以对数因子，有显式系数及相位一致性。 | 已知的猫态干涉、非高斯负区、负部算子的非解析性，以及 He 的遥远负尾热修复是机制邻居。精确首项、比值的分母竞争与光滑性失效为这里的比较点。两端点 \(\beta=1/2,1\) 仍需各自处理。 |
| [两束分裂等式、驻点必要条件和紧性](frozen_sources/escape_variation.tex) | **精确公式候选和标准工具混合**。两固定束的全平面 \(R\) 极限、余弦平均导致 \(2/\pi\) 的交叉项及异形束的阈值判据可保留。给定规范和符号的驻点式是标准变分推论。 | Dörfler–Feichtinger–Gröchenig 早已给出 Bargmann–Fock 紧性准则。Stra–Svela–Trapasso 已处理有限区域中点不逃时的干涉并证明另一目标的极值存在。这里的总平面范数、归一及不同型分裂仍是独立问题。 |
| [任意远距压缩 Gaussian 束的锐界](frozen_sources/escape_variation.tex) | **独立限定族候选**。用单位圆盘参数和圆周能量估计得到多束极限的锐界，将 Gaussian 核与取极限顺序明确列出。 | 已知内容为 Gaussian 交叉 Wigner 核、场叠加和快速相位平均。只覆盖指定的远距与中点分离方案。一般异形或非 Gaussian 波包、强重叠与多尺度分裂未被排除。 |
| [有限反例传递与压缩/多项式搜索](frozen_sources/photon_variation.tex) | **论证工具与数值探索**。Fejér 逼近加交叉 Wigner 连续性将严格反例传给有限多项式。有限采样按证据强度报告。 | 多项式稠密为 Carlen 和 Bargmann–Fock 背景。搜索未发现反例只支持继续检验，不能据以归纳一条对任意输入的全局定理。 |

## 可用于主文的归属措辞

> For every fixed finite number of modes, the sharp pure-state coherent-boundary efficiency is \(2/\pi\). In the single-mode setting this answers the local question of Gagatsos for pure states. We also determine the input-defect crossover under vacuum loss and locate the logarithmic photon-cutoff threshold in the centered frame.

全局猜想目前在本项目中保持开放。优先引 Gagatsos 界定题目，Lieb–Solovej 与 Frank–Nicola–Tilli 说明可调用的 Husimi 理论，Cahill–Glauber 与 Ivan–Sabapathy–Simon 说明损耗恒等式，Kenfack–Życzkowski 归属已知双波包/数态负性。时频紧性与扩展结果按版面及定理范围引用相应先例。
