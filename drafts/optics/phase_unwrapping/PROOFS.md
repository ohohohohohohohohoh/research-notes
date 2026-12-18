# 证明与定理索引

## T1　确定性观测模型与最佳风险　已证明

固定 $m\ge2,\ 0<a<b<\infty,\ h>0$，允许 $k=(k_1,\ldots,k_m)\in[a,b]^m$。$x,R,h$ 以长度计；$k_j,\delta$ 以弧度每单位长度计，$\varepsilon$ 以弧度计。所有参数是实数。$\mathbb T=\mathbb R/(2\pi\mathbb Z)$，复指数只表示圆坐标。每次只观测一个未知标量 $x\in[0,R]$，各通道独立有界意指误差集合是完整的直积。校准偏差在一个可能世界中是仪器参数；另一个与数据相容的世界可以有不同的校准参数。没有额外的标定靶、已知参考长度、噪声分布或重复观测。

$$
 r_k(R)=\inf_{\widehat x:\mathbb T^m\to[0,R]}\ 
 \sup_{\substack{0\le x\le R\\ |v_j|\le\delta,\ |e_j|\le\varepsilon}}
 \left|\widehat x\big(((k_j+v_j)x+e_j)_{j=1}^m\bmod 2\pi\big)-x\right|,
 \qquad R_m^*=\sup\{R:\exists k,\ r_k(R)\le h\}.
$$

对给定 $x$，观测集 $Y(x)=\prod_j B_{\mathbb T}(k_jx,\varepsilon+\delta x)$。这来自闭区间 $x[-\delta,\delta]+[-\varepsilon,\varepsilon]$ 取模，已含跨割线与覆盖整圆的情形。两个实提升闭区间相交当且仅当中心差绝对值不超过半径和；允许任一整数圈平移，得到

$$
 Y(x)\cap Y(x')\ne\varnothing
 \iff \forall j,\quad d_{2\pi}(k_jx,k_jx')\le2\varepsilon+\delta(x+x').
$$

每个通道可独立选相同观测，因此逐项相交足够。定义非空纤维 $X(y)=\{x:y\in Y(x)\}$。误差参数和光程范围紧，观测映射连续，故 $X(y)$ 紧。其首尾点各须在估计量半径 $h$ 内。以两端中点输出便在该纤维上达到最佳误差 $\operatorname{diam}X(y)/2$，即便 $X(y)$ 不连通也成立。若 $y$ 不可实现，任选输出即可。这也是最坏误差下的稳定恢复定义；无误差模型的单射性只控制严格相等的返回。

令 $D_k(s)=\max_j d_{2\pi}(k_js,0)$。固定差 $s\ge0$ 后，最大 $x+x'=2R-s$，由 $(R-s,R)$ 实现。紧性还保证最大可混淆间隔取得。得到可计算的精确风险

$$
 \boxed{\ r_k(R)=\tfrac12\max\{0\le s\le R:D_k(s)\le2\varepsilon+\delta(2R-s)\}\ } .
$$

所以有估计器满足目标，当且仅当

$$
 \boxed{\ \forall\,2h<s\le R,\quad D_k(s)>2\varepsilon+\delta(2R-s).\ }
$$

坏间隔严格大于 $2h$。闭误差盒与禁区边界接触已经产生相同观测。$R\le2h$ 时常数估计 $R/2$ 即可。对 $R>2h$，从 $s\downarrow2h$ 及 $D_k(s)\le bs$ 得局部必要条件 $\varepsilon+\delta(R-h)\le bh$。远端的整数周数混淆还须另行排除。

**与实际光学量的对应。** 若 $k=2\pi/\ell$ 是真空角波数，$x$ 表示光程差，则模型相位为 $kx$。反射往返测量中，在真空内镜子的几何位移 $z$ 对应 $x=2z$，故换报为镜面位移时量程与误差半径都应除以二。如果仪器报告的是波长容差 $|\Delta\ell|\le\eta<\ell$，从正实轴上的倒数单调性得到真实波数偏差区间
$$
 \left[-\frac{2\pi\eta}{\ell(\ell+\eta)},\
        \frac{2\pi\eta}{\ell(\ell-\eta)}\right].
$$
它一般不对称，不同波长也未必给出相同的绝对 $\delta$。可以用较大的对称盒给保守保证，或用 T6 的校准集保留其实际形状。色散若使各波长对应不同的未知光程，就不能用同一个标量 $x$ 表示所有通道。共用频率参考也会约束各通道误差可取的组合。本文的最坏情况定理适用于校准集合和光程参数化都已确定的仪器模型。[原始双波长计量分析](https://doi.org/10.1364/JOSAA.26.002503) · [带折射率与合成波长的测量分析](https://pmc.ncbi.nlm.nih.gov/articles/PMC5847515/)

## T2　固定精度的一般波长数标度　已证明

记 $d=m-1$。固定 $a,b,h,m$，存在只依赖这些参数的 $c,C>0$，使同时充分小的非负 $(\varepsilon,\delta)\ne(0,0)$ 满足

$$
 c\,\min\{\varepsilon^{-d},\delta^{-d/(d+1)}\}
 \le R_m^*(\varepsilon,\delta)
 \le C\,\min\{\varepsilon^{-d},\delta^{-d/(d+1)}\}.
$$

这里选择一个长度单位，常数带有必要的量纲。也可令 $r=aR,\ H_0=ah,\ \nu=\delta/a$，则对 $r$ 和 $(\varepsilon,\nu)$ 的常数只依赖 $m,b/a,H_0$。零参数的负幂按 $+\infty$ 处理。相位与校准竞争发生在无量纲尺度 $\nu\asymp\varepsilon^{m}$。若两者均为零，任取含无理比的设计即可对任意有限量程精确反演。

**上界。** 取 $T$ 是 $2\pi/k_1$ 的严格超过 $2h$ 的最小整数倍，$T\le U=2h+2\pi/a$。将其余 $d$ 个相位圆各分成 $Q$ 个等宽半开区间，取 $0,T,\ldots,Q^d T$ 的相位。两点同箱，故有某个 $s\in[T,Q^dT]$ 使 $D_k(s)\le2\pi/Q$。取 $Q=\lfloor(R/T)^{1/d}\rfloor$。若 $R\ge U$，则可靠恢复必须有
$$
 2\varepsilon+\delta R < 4\pi(U/R)^{1/d}.
$$
分别保留左端两项给出两个上界；小 $R$ 被渐近常数吸收。该论证覆盖所有波数设计和所有估计器。

**下界。** 选一组使比值 $\alpha=k'/k_1$ 同时坏逼近的固定设计，即 $\max_i\|q\alpha_i\|_{\mathbb Z}\ge c_0 q^{-1/d}$。这类设计可在任意非退化正频带中显式选取；[数域范数证明](experiments/scaling_notes.md) 和 [对偶构造](COUNTEREXAMPLES.md) 各给一种推导。给连续 $s$ 取 $q$ 为距 $k_1s/(2\pi)$ 最近的整数。若 $q\ge1$，三角不等式给 $\|q\alpha_i\|_{\mathbb Z}\le(1+\alpha_i)D_k(s)/(2\pi)$，且 $q\le bR/(2\pi)+1$。若 $q=0$，由第一通道 $D_k(s)\ge k_1s>2ah$。于是足够大的 $R$ 上整个坏间隔区间均满足 $D_k(s)\ge c_1 R^{-1/d}$。取 $R$ 为两项标度最小值的足够小倍数，就有 $2\varepsilon+2\delta R<c_1R^{-1/d}$，下界成立。此设计与 $\varepsilon,\delta$ 无关。量程定义允许重选设计，故也享有此保证。

## 更精细结果的证明位置

**G7　已证明。** 在 $0<\lambda\le1/2$ 上，每个三波长临界格都由获胜六接触格施加体对称得到，全部基再右乘幺模矩阵。固定坐标中的六个格恰成一个轨道。两份覆盖证明分别依靠原刊连续变形和可容许格接触的完整整数分类。[主证明及特殊参数](experiments/uniq_global.md) · [整数证书](experiments/uniq_deform_verify.out.txt)

**G6　已证明。** 三波长混合噪声的临界行列式由一个代数分支给出；任意趋零路径的最优量程首项由一个唯一正根给出。I 类用有理极化与参数驻点筛查，II 类用体外不等式和有理对偶证书，III/IV 类用全部七接触域的精确投影独立排除。前提与精确公式见[全域证明](experiments/mix_global.md)及[覆盖性审计](experiments/mix_audit.md)。

| 编号与状态 | 表述与证明 |
|---|---|
| T3　已证明 | 哪些固定波数组能对所有足够小噪声达到上述指数与正常数。任一噪声轴达到都等价于同时坏逼近；通常与一致逼近指数给出两轴量程对数的上下极限。[证明和反例](COUNTEREXAMPLES.md) |
| G1–G4　已证明 | 在 $0<h<\pi/b$ 下的临界行列式极限、纯相位首项、校准正占比时的维数分界、三波长唯一最优极限方向和显式界。[完整证明](experiments/limit_geometry.md) |
| G5　已证明 | 在 $0<h<\pi/b$ 的三波长纯校准模型下，$aR_3^*(0,\delta)(\delta/a)^{2/3}\to 2\pi/(4G_0)^{1/3}$，其中 $G_0=(901-61\sqrt{61})/216$ 是相应禁体的全局临界行列式。[计算机辅助证明](experiments/round2_global_proof.md) |
| T4　已证明 | 两波长任意固定 $h>0$ 的精确渐近式取两个二次方程正根中较大者；长容差可能放过短周期的混淆。[证明](experiments/sharp_notes.md) · [独立审阅](experiments/sharp_review.md) |
| T5　已证明 | 波数限制于 $[a,b]\cap\Delta\mathbb Z$ 时，在 $\varepsilon,\delta,\Delta\to0$ 的任意相对速率下，T2 的最小量额外与 $\Delta^{-1}$ 取小。整数构造给出上界匹配和逐级译码。[证明](experiments/grid_notes.md) |
| T6　已证明 | 一般紧凸校准集的精确混淆条件、共同相对比例的有限量程精确风险、无相位误差时的商空间余维分类。[证明](experiments/correlation_notes.md) |
| T7　已证明 | 任意共加性波数偏置下的设计标度、两通道饱和共模的精确量程、固定设计失去一个逆噪声幂。[证明](experiments/common_additive.md) |

以上状态指文内数学推导。证明中的抽屉原理、Minkowski 定理、等分布、铺砌必要条件和代数坏逼近构造为已有文献结果。优先权与可访问范围见 [文献核查](LITERATURE.md) 和 [跨学科对照](CROSS_DOMAIN.md)。有限维代数、实量词消去与整数构造核验见 [根脚本](experiments/core_verify.wl) 及各证明所列脚本。一般维度证明、紧性与文献定理的调用由文内论证负责。
