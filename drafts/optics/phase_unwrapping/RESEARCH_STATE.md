# 相位解包裹研究状态

更新日期　2026-11-27。固定精度、一次观测、有限正波数带、确定性最坏情况。项目文件位于独立目录，研究未使用实验或光学硬件。

## 本轮结论

**G7 已证明：全部三波长正校准占比临界格只有一个体对称轨道。** 对每个 $0<\lambda\le1/2$，任意临界基都写成 $SB_{2\lambda}U$，其中 $S$ 保持归一化禁体，$U$ 为整数幺模矩阵。固定坐标有六个实际格，体群与稳定子的阶分别为 24 与 4。证明既可沿 Minkowski 原刊的连续变形使用严格局部孤立性，也可直接从任意临界格的六或七对接触进行完备整数分类。已在 $\lambda=1/4,1/2$ 分别复核等号与七接触间隙。零校准端则有二维连续剪切族。[全体唯一性与复现](experiments/uniq_global.md) · [直接整数证明](experiments/uniq_deform.md)

**三波长混合区间已解决（G6，计算机辅助证明）。** 令 $r=2\lambda$，$d=2(2-r)/(12-5r+\sqrt{144-96r+13r^2})$，则 $G(\lambda)=(6-2r+rd)(2-rd+2rd^2)/4$。同一六接触格族在 $0\le\lambda\le1/2$ 始终达到全局最优。七接触类在 $\lambda=1/4$ 处改变可行性，其最小行列式高于获胜分支。光学首项已对任意相对趋零速率写成无量纲噪声比的一元函数。[全域定理、量程和复现](experiments/mix_global.md) · [全 4,916 个面域独立审计](experiments/mix_audit.md)

1. **两个候选等价判据均已证明。** 给定读数可行光程集合的直径决定最优误差。比较两种可能的仪器校准时，阈值是 $2\varepsilon+\delta(x+x')$。量程上最容易混淆的一对可取 $R-s,R$，截断条件严格为 $s>2h$。[T1](PROOFS.md)
2. **初始标度猜想已证明。** 上界覆盖所有频率和估计器，一个固定的坏逼近设计达到两轴及其中间全部尺度。该指数有直接光学先例。固定设计的全尺度最优性等价于同时坏逼近；无理独立的 Liouville 设计给出反例。[T2](PROOFS.md) · [固定设计](COUNTEREXAMPLES.md)
3. **得到尖锐首项的格问题。** 对短精度窗 $0<h<\pi/b$，得到了每个归一化联合噪声方向的极限方程。纯测相误差时所有维度达到体积界；当校准误差在归一化中占正比例，两波长达到面积界，三波长起存在严格损失。[G1–G3](experiments/limit_geometry.md)
4. **三波长纯校准的精确首项已求出。** 在上述短精度窗内，最优频率序列须同时趋于 $a$。已证明候选格全局最优，$G=\Delta(K_{(1,1),1/2})=(901-61\sqrt{61})/216$。因此 $aR_3^*(0,\delta)(\delta/a)^{2/3}\to3.159800964889754\ldots$。全部 9,719 个接触面指派代表已筛查，余下七个低行列式问题均由实量词消去精确排除。[光学归约](experiments/limit_geometry.md) · [全局证明与复现](experiments/round2_global_proof.md) · [等号核验](experiments/round2_equality_notes.md)
5. **模型变体。** 任意固定 $h>0$ 的两波长完整交叉式含短周期分支。名义波数的量化网格增加 $\Delta^{-1}$ 上限。共同相对校准有精确尺度退化，共加性漂移可通过差相位消除；这两种相关结构产生不同的量程规律。[双波长](experiments/sharp_notes.md) · [制造网格](experiments/grid_notes.md) · [凸校准集](experiments/correlation_notes.md) · [共加性校准](experiments/common_additive.md)

## 研究记录入口

| 文件 | 内容 |
|---|---|
| [MANUSCRIPT.md](MANUSCRIPT.md) | 面向光学与数学读者的研究稿，主线是最坏情况量程、维数分界与三波长定量界。 |
| [PROOFS.md](PROOFS.md) | 模型、精确风险和主标度的自足证明，各后续定理的证明入口。 |
| [PROBLEM_GRAPH.md](PROBLEM_GRAPH.md) | 命题节点、等价/必要/充分/反例关系、六轮演化及组合优先级。 |
| [CONJECTURES.md](CONJECTURES.md) | 逐项列出已证明、已证伪、数值支持和待解决命题。 |
| [COUNTEREXAMPLES.md](COUNTEREXAMPLES.md) | 开闭端点、有理周期、无理但不稳健的波数、两轴的逼近指数。 |
| [LITERATURE.md](LITERATURE.md) | 光学、计量、雷达、鲁棒 CRT 和数论的原始文献与引用链。 |
| [CROSS_DOMAIN.md](CROSS_DOMAIN.md) | 零错误通信、凸几何、环面编码和齐性动力学的数学映射；另见 [几何与材料科学先例](experiments/geometry_prior_art.md)。 |
| [FAILURES.md](FAILURES.md) | 失效假设、被证伪的外推、已放弃的证明路线。 |
| [experiments](experiments) | Wolfram 脚本与实测输出、严格计算证书、参数构造、审稿记录、发现性搜索与示意图。 |

## 计算可重复性

本机 Wolfram Language 15.0.1 运行全部所用的主要符号脚本。关键验证包括实数量词消去、凸集代数、投影坐标、代数数恒等式、格行列式、整数范围和临界子族的精确最小化。数值优化仅生成候选。紧性、端点极限、等分布与铺砌定理的应用由人工论证支持。以下命令在项目根目录运行。

```powershell
$wl = 'C:\Program Files\Wolfram Research\WolframScript\wolframscript.exe'
& $wl -file '.\experiments\core_verify.wl'
& $wl -file '.\experiments\packing_search_verify.wl'
```

第一份脚本检查 15 项，包括物理波长误差向波数区间的精确换算。第二份输出包括整个格族统一可行、参数区间内的精确极小值和三个有理特例。完整输出见 [核心验证](experiments/core_verify.txt) 和 [三波长证书](experiments/packing_search_verify.txt)。其余脚本和输出按主题配对。图 1 可运行 [Python 脚本](experiments/plot_forbidden_bodies.py) 重建。两波长的两分支证明另经[独立复核](experiments/sharp_review.md)。

## 续研的精确起点

**P3 与纯校准端的唯一性已完成。** 纯校准端点有独立的闭面指派及等号证书，G7 现已将其覆盖到每个临界格。[端点最优值](experiments/round2_global_proof.md) · [全体格覆盖](experiments/uniq_global.md)

**当前断点。** G6 给出量程交叉函数，G7 给出正校准占比下全部等号格。短窗三波长的这两项已结题。仍待解决的是三个通道允许短回归的第一个大精度窗，以及更多波长的频带优化。若研究接近等号的格，G7 已给出离散的目标集合；精度统一到 $\lambda=0$ 时须计入柱体的连续等号族。[量程](experiments/mix_global.md) · [等号与零端反例](experiments/uniq_global.md)

**优先二，核实优先权。** 2009 年原文已明确双波长两个指数；2012 年 Falaggis 等的出版社摘要及其 2014 年后续论文均证明有光程依赖的联合误差分析。2012 年全文及 Leeds 学位论文仍未取得。相同双棱台形状族见于 Lyu 等的粒子堆积研究，未能从现有材料核实其六边形样本截断比。数学证明与论文优先权是两个独立判断；目前可以据证据撰写研究稿，不能作“首次”或期刊录用判断。[光学证据及访问限制](LITERATURE.md) · [几何证据及访问限制](experiments/geometry_prior_art.md)

**优先三，模型边界。** 对 $m\ge4$ 求 G4 类似的方向优化；对 $m\ge3,\ 2h\ge2\pi/b$ 分析许可的短整数回归。两者都有明确的 T4/G4 反例检查。保留制造网格和共模约束作为物理变体，不将非自适应单参数模型的结论推广到二维波前或具有外部标定信息的仪器。
