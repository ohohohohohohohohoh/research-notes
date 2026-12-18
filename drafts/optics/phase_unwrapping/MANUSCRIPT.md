# 波数校准误差下多波长测距的确定性信息极限

### 摘要

多波长读数即使没有随机噪声，也可能与多个光程和多组仪器校准参数同时相容。本文在有限正波数带内优化名义波数和估计器，以给定绝对精度下可保证的光程范围衡量信息量。对 $m$ 个通道、相位误差界 $\varepsilon$ 和独立波数误差界 $\delta$，最优量程与 $\min\{\varepsilon^{-(m-1)},\delta^{-(m-1)/m}\}$ 同阶。当精度小于频带最短半周期，首项由一个变截面凸体的格临界行列式决定。两通道达到面积上界；三通道及以上在正校准占比下有严格的堆积损失。对于三个通道，我们求出从纯相位噪声到纯校准噪声的完整解析交叉函数。在每个正校准占比，全部临界格具有六对接触，在禁体线性对称下等价；在零校准端则存在连续的等号族。纯校准端的无量纲量程首项为 $3.15980096489\ldots$，是体积上界的 $96.2009\%$。

## 1　从失配的仪器世界定义无歧义范围

令 $0<a<b,\ k_j\in[a,b],\ x\in[0,R]$。我们只观测一个光程的相位向量
$$
y_j=\exp\{i[(k_j+v_j)x+e_j]\},\qquad |v_j|\le\delta,\quad |e_j|\le\varepsilon .
$$
长度和光程采用同一单位，波数按弧度每单位长度计。无任何外部校准读数。误差盒包含其所有端点，各通道可独立取值。对给定容差 $h>0$，定义 $R_m^*$ 为存在波数与估计器、对所有允许光程与误差都满足绝对误差不超过 $h$ 的量程上确界。

两套物理解释可有不同的校准参数。真实光程 $x$ 在通道 $j$ 允许的观测为半径 $\varepsilon+\delta x$ 的闭圆周球，半径达到 $\pi$ 时覆盖整圆。两个光程能产生完全相同的读数，当且仅当各通道的球相交。设 $D_k(s)=\max_j\operatorname{dist}(k_js,2\pi\mathbb Z)$。对于固定间隔 $s$，最容易混淆的一对可以取为 $R-s,R$，因为两球半径之和随两光程之和增长。对每种观测，以所有可行光程的首尾中点为估计，得到精确的最坏误差
$$
 r_k(R)=\frac12\max\{0\le s\le R:D_k(s)\le2\varepsilon+\delta(2R-s)\}.
$$
噪声为零时无理波数比可以区分任意两个不同光程。噪声为正时决定量程的是距离整数相位圈有多近。容差 $h$ 又允许小于或等于 $2h$ 的歧义；这解释了为什么仅验证注入性或计算一个公共周期都不足以回答问题。[严格判据与端点](PROOFS.md)

已有光学研究已用有界候选区间求交确定捕获范围，也分析过多波长几何链和校准误差随光程增长的效应。Houairi 与 Cassaing 的双波长分析明确给出相位误差和波长比误差主导时的逆一次方与逆平方根。本文所要决定的量是规定频带、确定性误差盒与任意译码器下的最优首项。[Löfdahl–Eriksson 2001](https://doi.org/10.1117/1.1365936) · [Towers 等 2003](https://opg.optica.org/ol/abstract.cfm?uri=ol-28-11-887) · [Houairi–Cassaing 2009](https://doi.org/10.1364/JOSAA.26.002503) · [Falaggis 等 2014](https://wrap.warwick.ac.uk/id/eprint/97977/7/WRAP-algebraic-solution-multi-wavelength-interferometry-Towers-2014.pdf)

## 2　主标度与设计量词

**定理 1（已证明）。** 固定 $m\ge2,\ 0<a<b,\ h>0$，令 $d=m-1$。对任意相对趋零速率及两坐标轴，
$$
 R_m^*(\varepsilon,\delta)\asymp_{a,b,h,m}
 \min\{\varepsilon^{-d},\delta^{-d/(d+1)}\}.
$$
选定单位后，零参数所对应项取无穷大。等价地，用 $aR,\delta/a,ah,b/a$ 可将陈述全部无量纲化。证明的上界将一个通道锁在整圈，以其余 $d$ 个相位的同时逼近产生一个坏间隔，得到 $R^{1/d}(2\varepsilon+\delta R)\le C$。下界选取同时坏逼近的波数比，让所有 $2h<s\le R$ 的相位距离均至少为 $c R^{-1/d}$。同一组固定名义波数就能实现该阶。反过来，任一噪声轴上对所有小误差都达到这一量级的固定设计必须同时坏逼近。[定理 1 证明](PROOFS.md) · [固定设计分类](COUNTEREXAMPLES.md)

## 3　校准误差把柱体变成斜缩凸体

此节假设 $0<h<\pi/b$，使整个允许频带在小噪声时都能排除短间隔 $s\le2h$ 内的非零整周格点。取无量纲 $\sigma\downarrow0$，令 $\varepsilon/\sigma\to E,\ \delta/\sigma^m\to D$，其中 $E,D\ge0$ 不同时为零。对试验量程 $R=L\sigma^{-d}$，定义 $U=2E+2DL,\ \lambda=DL/U$。以 $k=(\kappa,\kappa\alpha)$ 表示波数。定义
$$
 P_\alpha=[-1,1]^d+[-\alpha,\alpha],\quad
 K_{\alpha,\lambda}=\{(u,z):|u|\le1,\ z\in(1-\lambda|u|)P_\alpha\}.
$$
$\Delta(K)$ 为避开 $K$ 内部所有非零格点的格中，最小的基本胞腔体积。

**定理 2（已证明）。** $\sigma^d R_m^*$ 收敛到下面方程的唯一正根 $L$：
$$
 \frac{L(2E+2DL)^d}{(2\pi)^m}
 \min_{k\in[a,b]^m}\kappa\,\Delta(K_{\alpha,\lambda})=1.
$$

为看清连续光程的作用，置 $r=2\varepsilon+2\delta R,\ Q=\kappa R/(2\pi)$。整周数 $(q,p)$ 映到 $(q/Q,(2\pi/r)(p-q\alpha))$，所得格的行列式为 $(2\pi)^m/(\kappa R r^d)$。允许第一通道在误差内偏离整周数，会在横截面中生成整条线段 $[-\alpha,\alpha]$。从完整的连续时间碰撞区域到极限凸体的 Hausdorff 误差至多为 $r/(\kappa R)$，在同一 $\lambda=\delta R/r$ 下对整个频带一致。若行列式低于临界值，必有碰撞。若高于临界值，有一组具正余量的可行格；对频带内部任意小波数比邻域使用膨胀图格的等分布，可以在每个充分小的误差预算中选出实现该余量的实际设计。此步决定了定理 2 的量词，允许名义频率随预算重选。[完整极限证明](experiments/limit_geometry.md) · [Marklof–Strömbergsson，定理 5.8](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n3-p12-p.pdf)

## 4　体积上界在哪一维失效

**定理 3（已证明）。** 无校准误差时
$$
 \lim_{\varepsilon\downarrow0}(2\varepsilon)^d R_m^*(\varepsilon,0)=\frac{(2\pi)^m}{ma}.
$$
二通道在联合极限中满足 $2aL(2E+\frac32DL)=(2\pi)^2$。当 $m\ge3,\lambda>0$ 时
$$
 \Delta(K_{\alpha,\lambda})>
 \left(1+\sum_i\alpha_i\right)\int_0^1(1-\lambda u)^d\,du .
$$
右端是凸体体积除以 $2^m$ 的普适下界。给定正的 $\lambda$ 与紧频带，严格余量对设计方向一致。

证明的区分来自几何。等截面的横向体有显式铺砌格。对于两通道，斜缩体是中心对称六边形，半体依然平移铺满平面。对于三通道及以上，若达到体积界，临界格平移的半体必铺满整个空间。任选一个斜侧面，它在中截面与端面上的边界分别是 $A$ 和 $(1-\lambda)A$。它们具有不同的正维测度，故该侧面无法中心对称。平移铺砌多面体的所有余维一面都须中心对称，矛盾。[McMullen 1980](https://doi.org/10.1112/S0025579300010007)

![归一禁体的维数差异。左图为两通道的斜缩六边形，右图为三通道的六边形双棱台，标出的侧面两端边长为 1 和 2。](experiments/forbidden_bodies.png)

图 1　正校准占比下的有限量程几何，$\lambda=1/2$。右图取 $\alpha=(1,1)$。图形由解析顶点生成。[绘图脚本](experiments/plot_forbidden_bodies.py)

## 5　三通道的最优频带位置与精确量程常数

**定理 4（已证明）。** 对 $m=3$ 和每个 $0\le\lambda\le1/2$，定理 2 的外层最小值等于 $a\Delta(K_{(1,1),\lambda})$。把通道排序令 $\kappa=\max k_j$。设 $t_i=(1+\alpha_i)/2$，对误差立方体逐行施加 $v'_i=t_i v_i-(1-t_i)v_0,\ v'_0=v_0$，其像仍在立方体中。投影到横截面后即有 $\operatorname{diag}(t_i)P_{(1,1)}\subseteq P_\alpha$。行列式因子满足 $\kappa t_1t_2\ge(\kappa+a)^2/(4\kappa)\ge a$，在 $\kappa>a$ 时严格。于是任何达到最优首项的波数序列都必须向 $(a,a,a)$ 聚集。直接取三个完全相等的固定波数会丢失两个通道的独立相位信息。

**定理 5（计算机辅助证明）。** 纯校准时，令 $G=\Delta(K_{(1,1),1/2})$。则
$$
 \lim_{\delta\downarrow0}\delta^2[R_3^*(0,\delta)]^3=\frac{(2\pi)^3}{4aG},
 \qquad
 G=G_0=\frac{901-61\sqrt{61}}{216}.
$$
达到 $G_0$ 的基矩阵来自一参数格族的精确极小值；逆基把可能进入禁体的非零整数系数限制为 124 个，逐一排除即可验证可容许性。为证明所有格的下界，采用三维临界格的接触分类。对体的 14 个闭面，三类接触分别归并为 921、5,186、3,612 个面指派代表。按同一基矩阵的全部接触约束做有理多面体交，再施加必要的整点避让条件，把行列式在凸分块上的取值写成顶点混合行列式的凸组合。仍可能低于 $G_0$ 的只剩 7 个三维闭多面体，全部属于第一类。对它们直接做实量词消去，七次结果均无解。可行格和全局下界相合；该六边形双棱台半体的最密格平移密度为 $7/(4G_0)=0.8903025495\ldots$。[光学归约](experiments/limit_geometry.md) · [全局证明、代码与数据](experiments/round2_global_proof.md) · [七个精确查询](experiments/round2_final_cells.wl)

**定理 6（三波长混合区，已证明）。** 令 $r=2\lambda$，$d=2(2-r)/(12-5r+\sqrt{144-96r+13r^2})$。则在整个 $0\le\lambda\le1/2$ 上，
$$
G(\lambda)=\frac{(6-2r+rd)(2-rd+2rd^2)}4 .
$$
作为 $\lambda$ 的函数，临界行列式严格递减、严格凸。对 $q=(2\pi)^3\delta/(4a\varepsilon^3)>0$，由 $rG(r/2)/(1-r)^3=q$ 唯一确定 $r$。任意正预算趋零时，$R_3^*(\varepsilon,\delta)\sim(\varepsilon/\delta)r/(1-r)$。证明将时间坐标换成 $rt$，使三维接触面的法向不再依赖参数，随后对 4,916 个面指派直接追踪可行域。最优基在联合接触面上的行列式经过配方仅剩一个一元三次式。七接触格可行到 $\lambda=1/4$，其最小值 3 与该处的最优值 $2.47086925748\ldots$ 有严格间隙。弱校准端的体积估计损失为 $G-\mathrm{vol}(K_\lambda)/8=5\lambda/6+O(\lambda^2)$。[定理证明与光学换算](experiments/mix_global.md) · [独立覆盖审计](experiments/mix_audit.md)

![三波长混合区的最优行列式、七接触格和归一化格堆积率。](experiments/mix_crossover.svg)

图 2　左图实线为 $G(\lambda)$，虚线为体积下界。七接触最小值的水平段只延续到 $\lambda=1/4$，在纯校准端还存在一个孤立的七接触值 2。右图给出与同一禁体对应的最密格平移堆积率。[按解析公式生成图 2 的脚本](experiments/mix_plot.py)

**定理 7（全部临界格，已证明）。** 对每个 $0<\lambda\le1/2$，将定理 6 的获胜格基记为 $B_{2\lambda}$。任意可容许临界基均为 $SB_{2\lambda}U$，其中 $S K_\lambda=K_\lambda$，$U\in{\rm GL}_3(\mathbb Z)$。固定坐标里恰有六个格，商去体对称恰有一个轨道。

从任意临界格出发，Minkowski 1904 年的连续变形保持可容许且不增共体积，直到格具有测试基。临界性迫使整条路径等号成立。测试基的等号证书将终点限定在六个格中，每个格在全体可容许格中严格局部最优。因此终点是临界格集合的孤立点，连续路径只能恒等于终点。另一个证明从接触对数和整数子格指数直接分类每个临界格。在 $\lambda=1/4$ 和 $\lambda=1/2$，七接触格与全局最优值分别相差 $0.5291307425\ldots$ 和 $0.0343760659\ldots$，均未产生额外等号轨道。这个唯一性结论属于归一化极限格；有限噪声仪器的波数设计仍可有不同实现。[全体格证明与等号基](experiments/uniq_global.md) · [独立整数分类](experiments/uniq_deform.md)

## 6　适用边界与可检验的后续命题

精度窗扩大时，短的非零格向量能够落入容许混淆区。两通道的完整首项此时出现一个依赖 $h$ 和频带上端是否恰为整周期的分支。量化在网格 $\Delta\mathbb Z$ 上的名义波数另有共周期，最优量级必须再与 $\Delta^{-1}$ 取小。若波数误差完全由共同的加性偏移产生，通道相位差可以将其消除；共同的相对比例误差则可与未知光程互相补偿。这些结果分别描述仪器制造、频率参考源和外部标定的不同约束。[短周期分支](experiments/sharp_notes.md) · [量化设计](experiments/grid_notes.md) · [相关校准](experiments/correlation_notes.md) · [共加性偏移](experiments/common_additive.md)

三波长在更大 $h$ 下会放过额外短回归，其精确首项尚待研究。相同双棱台形状族已见于纳米晶自组装研究，比较数值需核实截断比、取向和允许原胞。光学方面，Falaggis 等 2012 年的正文及相关 Leeds 博士论文尚未取得。[Betke–Henk](https://arxiv.org/abs/math/9909172) · [Lyu 等 2022](https://doi.org/10.1002/adma.202200883) · [光学核查](LITERATURE.md) · [同形体原文核查](experiments/mix_structure.md)
