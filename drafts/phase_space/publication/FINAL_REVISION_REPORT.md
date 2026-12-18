# PRL 投稿前实质性修订报告

2026 年 12 月 3 日。本轮以磁盘上的两份 PDF 及其对应 REVTeX 为起点。旧主文的 SHA-256 为 C09B48FA69FB4DD2683D20D7C66D506B499782C7782E2F515D7D7676BDB3EA85，旧补充为 870CC0060C3A1348B8B164A4443C6A4D5175A2EDB569D4A672150C0B3D95E733。[修订前版本](peer_review/pre_final_revision)｜[主文](main.pdf)｜[补充](supplement.pdf)｜[作者清单](AUTHOR_CONFIRMATION.md)

## 1　独立审计 Lemma S3、Theorems S1–S4

重新从归一化、推前公式和极限量词检查现有证明。下表列出最可能导致结论失效的环节、所用反例或压力检验及处理结果。这里的独立复核指重新推导加本地计算；尚待人类数学审阅。

| 命题 | 反例搜索和复核 | 结果及改动 |
|---|---|---|
| Lemma S3，值平面比较 | 取切圆中心处恰有临界值的多项式 $p(z)=z^2/(2R^2)+z/R$，$p(-R)=-1/2$，可使临界点处于任意远区。局部正部的通量随小圆半径平方趋零。另检验切圆碰到 $b=0$ 时对数误差的可积性。 | 面积公式含弧长因子 $\lvert b\rvert$。先在不碰零的截断圆环上磨光，再依次令内半径趋零、外半径趋 $1/2$，避免在切点直接调用分布不等式。小振幅、中区和大振幅分别估计，$52\cdot45/(2\pi)<373$；说明角相切区域中正部为何为零。保留引理。 |
| Theorem S1，无损纯态 | 挤压真空的 Wigner 函数非负，故不能对每个小缺陷态断言负性与缺陷成同一比例。单光子比值 $(4e^{-1/2}-2)/(\pi/2-1)>2/\pi$，排除全局锐系数的读法。检查 Fejér 逼近保留中心条件、$n\ge2$ 时内区导数能量吸收二次质量，以及纠缠见证的阶数。 | 原定理是固定有限模数下的上确界。物理与投影缺陷的帽值有精确变换 $\delta\mapsto\delta/(1+\delta)$，已去掉原句中“恒等（到 $O(\delta)$）”的歧义。 |
| Theorem S2，输入损耗 | 从真空端口高斯核验证线性化对 $\eta$ 一致；定盘上最终正，外部由二次项尾部控制。极端情形包括 $I_1=0$、$\eta=0$、$\lambda=0,\infty$、实际输入缺陷远低于帽值，以及 $\eta\uparrow1$ 在先的迭代极限。 | 改用 $I_\eta\le \eta^{-1}\exp[-(\eta^{-1}-1)b(\ell)]I_1$，不需除以可能为零的 $I_1$。比较 $\ell\ge\ln(1/\delta)-O(\delta)$ 时只替换单调的上界。固定帽值时由逐态连续、收缩和近极大序列夹逼。两种极限确实不交换。 |
| Theorem S3，输出损耗 | 检查混合输入的输出最大重叠、二项损耗律、环境变量平移的代价及 $l=2\eta/(1+\eta)$ 的优化。以真空加单光子在任意 $\eta>1/2$ 构造负盘；在 $\eta=1/2$ 由缩放 Husimi 分布得严格非负。 | 保留固定 $1/2<\eta<1$ 的充分指数，常数和邻域依赖 $\eta$；$\eta=0$ 的正输出缺陷集合为空。证明未提供 $\eta\uparrow1$ 的统一幂界。全局比较跨过半透射只给出某个 $\eta_0$ 存在。 |
| Theorem S4，中心化截断 | 检查反转多项式半径均值与 Gamma 尾的随机序；在负区只能使用必要下界。检验 $M=L_\delta-\sqrt{L_\delta}$，其比例趋 1，不落入已证消失区。重新检查 Mellin 积分的 $1<q<2$ 收敛域。 | 补充中写明先固定辅助斜率取缺陷极限，最后才逼近比例端点。$\limsup M/L_\delta<1$ 时消失，$\liminf M/L_\delta\ge2$ 时恢复，中间 beta 曲线仅为构造下界；未求得临界斜率。 |

独立运行本机 Wolfram Language 15.0.1。新脚本核查猫态平移、单调性、归一化、相位平均、秩二扰动、Green 核临界点和端点等式；另重跑相干边界 41/41、损耗 35/35、截断 35/35。通量的测度极限、主导收敛及纯化的尾部一致性见补充中的数学论证，CAS 日志只核对其中可形式化的步骤。[新恒等式脚本](verification_logs/final_revision/identities.wl)｜[输出](verification_logs/final_revision/identities.log)｜[边界压力检验](verification_logs/final_revision/edge_cases.wl)｜[输出](verification_logs/final_revision/edge_cases.log)

## 2　远区下界与足以达到极值的尺度

Lemma S4 给出一维负线性交叉项的必要条件 $u\ge\ell-\ln(1+\ell)-C$，其中 $u=|w|^2/2$、$\ell=\ln(1/d)$，$d$ 为中心化的齐次缺陷。全 Wigner 分布的二次项以积分余项 $o(d)$ 控制。原主文把必要下界写成了普适等价。现在补充 S4 给出反例：取 $\eta=1$，$L=-\ln t$，$a^2/2=L^2$，猫态仍达到 $2/\pi$，归一化负质量却集中于 $u/L^2\to1$。若 $a^2/2=\kappa L$、$\kappa>1$，无损仍最优，而在有限正 $\lambda$ 下额外衰减至 $(2/\pi)e^{-\kappa\lambda}$。

## 3　图 2 猫态的解析锐性

新增 Corollary S3。高斯平移得到实际输入缺陷 $\mathcal D_{\rm in}\sim 2t$。输出负体积按干涉包络加权后，恰等于对阈值化余弦的期望乘以 $4tq/m$，$q=\exp[-(1-\eta)a^2/2]$。对 $a^2/2=L+L^{3/4}$，有限 $\lambda$ 时对角背景阈值依概率趋零，包裹相位的非零傅里叶系数趋零，负半波均值为 $1/\pi$。$\lambda=\infty$ 单独用 $q\to0$。取 $t=\delta/3$ 保证实际输入落入约束域。有限曲线上任一点均为该态的值，绝非对所有态作过数值优化。

## 4　图 2 的可复现插图

两种对称标签振幅 $a/2=1.32,1.76$ 取自 Gerrits 等表 I 中重建态最接近的猫态振幅。扫描 11 个模型透射率 $\eta=0.50,0.55,\ldots,1.00$。不等幅振幅比约为 0.152658 和 0.027650，实际输入缺陷分别为 0.16828778、0.03830601。图中没有使用实验 Wigner 数据、拟合的损耗或虚构实验误差棒。[Gerrits 等原始表 I](https://arxiv.org/html/1004.2727)

| 数据 | 计算及误差核对 |
|---|---|
| 244 个小缺陷点 | 262144 个正态分位区间；相位均匀近似有显式傅里叶余项；精确角平均、半网格与 28 个自适应积分点交叉核对。归一化纵坐标最大包络半径 $6.727\times10^{-6}$，物理横坐标最大半径 $6.517\times10^{-7}$。极小缺陷以对数和十进制字符串存储。 |
| 22 个有限缺陷点 | 使用真实折叠高斯相位；1024 个轴向分位区间、512 个相位区间的单调上下和，显式计入高斯尾。绘图中心另用 96 节点角积分与轴向自适应积分；48/96 节点最大差 $6.68\times10^{-11}$，全部中心落在独立网格包络内。纵坐标距包络端点的最大距离 0.007343；两种输入在半透射均严格为零。 |

包络是解析离散化和尾部界加双精度裕量，尚未使用定向舍入作逐位认证。补充 S4.1 给出域、折叠、截断、节点、容差和比值误差传播；CSV 按点公布上下界。[小缺陷数据](reproducibility/figures/data/fig2_finite_cats.csv)｜[有限缺陷数据](reproducibility/figures/data/fig2_experimental_scale.csv)｜[积分代码](reproducibility/figures/finite_inset.py)

## 5　图 1 的二维相空间图

原图 (b) 将每个包络分别除以自身峰值，掩盖了相对强度。现用归一化解析 Wigner 密度计算二维有符号场，(b)、(c) 的单位都是 $2\pi W$，密度相对于 $\mathrm dX\,\mathrm dY$。同一只猫的真空对角峰、干涉包络峰、卫星对角峰之比为 $1:0.070:0.001225$，中线所采最小值约为 $-0.05863$。这些比例是三个加和分量的峰值，不等于三个位置的总密度。[图 1](figures/fig1.pdf)｜[801 × 331 数值网格](reproducibility/figures/data/fig1_wigner_map.npz)

## 6　量子信息处理推论

主文 Discussion 和补充 Corollary S5 给出单资源、条件成功分支的严格上界。对逐输入总质量不超过一的非负 Wigner 核，负部的 Jordan 分解给出 $p\mathcal N(\tau)\le\mathcal N(\sigma)$。若成功目标负性至少为固定 $\nu>0$，单模纯输入在真空损耗联合极限下满足 $p\le[(2/\pi)e^{-\lambda}+o(1)]\mathcal D_{\rm in}/\nu$。精确单光子目标可取 $\nu=4e^{-1/2}-2$。处理多个非经典输入、非正测量核或随缺陷趋零的目标阈值需要单独计算。这里的新增内容是缺陷与损耗给出的系数；选择性单调性已有文献。

## 7　无损混态锐常数

新增 Corollary S4。在最大 Husimi 重叠点把纯化写成 $fe+G$，其中 $G$ 与真空对应的辅助向量逐点正交。标量分量的齐次缺陷介于零与总缺陷之间。余项的 Wigner 总质量可为 $O(d)$，故仅用迹距离或凸性不能导出锐系数。固定球内最终正，球外负部差受 $A(G)A_{R/2}(G)$ 控制；先令 $d\to0$ 再令 $R\to\infty$ 得一致 $o(d)$，不需要无限维辅助球紧性。将无损见证猫与概率 $t^4$ 的真空混合，所得秩二态的缺陷改变 $O(t^2)$、负性改变 $O(t^4)$，仍达到同一极限。定理固定物理模数；文中只对纯态报告显式对数收敛率。

## 8　原创性、引文、APS 与 AI

Gagatsos v1 的单模全局猜想、弱常数、真空卫星构型及全局纯态约化都明确归属原作者。全局约化本身不能保证混合分解的各分量都在局部缺陷帽内。最近邻查找使用全题名及 “Wigner negativity / Husimi / coherent / sharp / loss crossover” 等组合，另核查 Wehrl 稳定性、连续变量选择性单调性及截断工作。此次读到的原文中未发现同一局部一致上界及联合极限的已有证明；不据此声明首创或排除同时工作。[Gagatsos](https://arxiv.org/html/2611.30969v1)｜[Frank–Nicola–Tilli](https://arxiv.org/html/2307.14089v3)｜[选择性资源单调性](https://arxiv.org/abs/1804.04669)

已逐条核查用户截图中的九篇文献，并按其实际适用范围写入主文。

| 文献 | 在稿中的具体作用 |
|---|---|
| [Mari–Eisert，PRL 2012](https://doi.org/10.1103/PhysRevLett.109.230503) | 明确正表示的状态、操作和测量均需满足可有效模拟条件。 |
| [Tan–Choi–Jeong，PRL 2020](https://doi.org/10.1103/PhysRevLett.124.110404) | 负体积作为线性光学单调量；不推导本文的锐系数。 |
| [Booth–Chabaud–Emeriau，PRL 2022](https://doi.org/10.1103/PhysRevLett.129.230401) | 完整正交分量测量情景、至少两个模式的非上下文性等价。 |
| [Biagi 等，PRL 2021](https://doi.org/10.1103/PhysRevLett.126.023605) | 有损实验中即使 Wigner 密度非负，其他相空间不等式仍可检出非经典性。 |
| [Zaw 等，PRL 2026](https://doi.org/10.1103/bftw-qnbf) | 特定切片负性或集体模非经典深度的充分判据；本文构造的纠缠用 Schmidt 秩证明。 |
| [Ourjoumtsev 等，Nature 2007](https://doi.org/10.1038/nature06054) | 自由传播光场猫态的制备背景。 |
| [Deléglise 等，Nature 2008](https://doi.org/10.1038/nature07288) | 腔场和退相干的测量背景。 |
| [Tong 等，Quantum 2022](https://doi.org/10.22331/q-2022-09-22-816) | 依赖初始占据和动力学的截断保证，与本文静态相对负性问题区分。 |
| [Hudson，Rep. Math. Phys. 1974](https://doi.org/10.1016/0034-4877%2874%2990007-X) | 单模纯态 Wigner 非负的高斯刻画，与相干态的熵极小性质区分。 |

对文库 36 个 DOI 重新获取 Crossref、DOI 注册元数据或 DataCite 记录。PRL 核心长度按正文、图注、展示数学和图形纵横比折算；主稿所有补充文献均列入主文参考文献。图注、方法段及利益冲突后方保留实质性 AI 使用披露；历史缺失的模型版本、人类审核和资金等不作推定。[元数据](verification_logs/final_revision/doi_metadata.json)｜[APS 作者指南](https://journals.aps.org/prl/authors)｜[APS 长度计算](https://journals.aps.org/authors/length-guide)｜[APS AI 政策](https://journals.aps.org/authors/appropriate-use-ai-tools)

## 验收与剩余事项

主文和补充均用 REVTeX 单独编译，逐页渲染核对；摘要、图、编号、交叉链接和交付哈希见[版面验收](reproducibility/layout_and_length.md)。随后二次润色进一步清理了三幅图注及 Proof mechanisms 中的冗余 AI 尾注（保留集中披露），补齐主文对值平面 $2/\pi$ 几何机制与 Corollary S2 局域-全局衔接的解释，统一了 $c_0$、$q_\rho$ 与 $U_0=a^2/2$ 记号，将图 2 升级为对齐双面板 (a)/(b)，并在图 3 叠加 34 个经 Lemma S1 严格包络与 35 位高精度 Wolfram 精确 Laguerre 校验通过的中心化单项式有限缺陷点（[数据](reproducibility/figures/data/fig3_finite_monomials.csv)）。本轮没有向外发送论文。人类对证明、署名、AI 记录及数据可用性的最终确认仍待完成。
