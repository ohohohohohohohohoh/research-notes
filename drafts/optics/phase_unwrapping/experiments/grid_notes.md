# 量化波数网格上的最优稳健量程

固定整数 $m\ge 2$，令 $d=m-1$，固定 $0<a<b$ 和估计误差半径 $h>0$，记 $H=2h$。名义波数 $k_j\in[a,b]\cap\Delta\mathbb Z$，$\Delta>0$ 为任意实数网格间距。位置 $x\in[0,R]$，观测 $y_j=(k_jx+u_jx+e_j)\bmod 2\pi$，其中位置单位为长度，$k_j,\Delta,u_j,\delta$ 的单位为弧度每长度，$e_j,\varepsilon$ 的单位为弧度。各通道未知误差分别满足 $|e_j|\le\varepsilon$、$|u_j|\le\delta$，范围内任意误差组合均可发生。定义 $R_\star$ 为所有可选名义波数下，存在估计器保证 $|\widehat x-x|\le h$ 的量程上确界。某个观测的可行位置集合可由半径 $h$ 的闭区间覆盖，当且仅当集合直径至多 $H$，此时可取可行集合上下确界的中点。因此只需排除间距严格大于 $H$ 的不可分位置对。

令 $0^{-p}=+\infty$。当 $\varepsilon,\delta,\Delta\to0$ 时，有与三者相对收敛速率无关的常数界

$$R_\star\asymp_{a,b,m,h}\min\left\{\varepsilon^{-d},\;\delta^{-d/(d+1)},\;\Delta^{-1}\right\}.$$

$\Delta=0$ 可约定为连续选频，此时删除网格上限。误差均为零且连续选频时量程无上界。量程最优设计允许随误差预算和网格更新波数。

## 判据

记 $\|z\|_{\mathbb Z}=\min_{n\in\mathbb Z}|z-n|$。位置 $x$ 的第 $j$ 通道可观测集合是中心 $k_jx$、半径 $\varepsilon+\delta x$ 的闭圆弧，半径达到 $\pi$ 时覆盖整圆。两圆弧有交集，当且仅当两中心沿最短圆弧的距离不超过两半径之和。各通道互相独立，故 $x,x+t$ 不可分，当且仅当

$$2\pi\max_j\left\|\frac{k_j t}{2\pi}\right\|_{\mathbb Z}\le 2\varepsilon+\delta(2x+t).$$

在固定 $t\in(H,R]$ 下，右侧在 $x=R-t$ 最大。因而该差值在量程中产生破坏估计误差保证的不可分位置对，当且仅当

$$D(t):=2\pi\max_j\left\|\frac{k_j t}{2\pi}\right\|_{\mathbb Z}\le 2\varepsilon+\delta(2R-t).$$

若改成约束两个候选位置下的波数扰动必须相同，差分误差才按 $\delta t$ 计。名义波数彼此接近时，两种问题的量程可以不同。本文的未知波数在两个可行解释中可取不同值，因此校准项至少是 $\delta R$。

## 上界

任取可选的 $k_0,\ldots,k_d$，令 $q_h=\lfloor bH/(2\pi)\rfloor+1$、$C_h=2\pi q_h/a$。对向量 $(q_hk_1/k_0,\ldots,q_hk_d/k_0)$ 作 Dirichlet 鸽笼论证。将 $Q^d+1$ 个整数倍的分数部分置于 $Q^d$ 个边长 $1/Q$ 的盒，得某个 $1\le q\le Q^d$，使其第 $q$ 倍到整数格的最大距离至多 $1/Q$。此时

$$t=2\pi q_hq/k_0\in(H,C_hQ^d],\qquad D(t)\le 2\pi/Q.$$

取 $Q=\lfloor(R/C_h)^{1/d}\rfloor$。当 $R\ge 2^dC_h$ 时，$t\le R$ 且 $D(t)\le 4\pi C_h^{1/d}R^{-1/d}$。该位置对的误差阈值至少为 $2\varepsilon+\delta R$，故稳健区分要求 $2\varepsilon+\delta R<4\pi C_h^{1/d}R^{-1/d}$。分别取其中两项即得到相位上界与校准上界。

若 $\Delta>0$，所有名义通道共享周期 $T_\Delta=2\pi/\Delta$。其严格大于 $H$ 的最小正倍数为 $t_\Delta=(\lfloor H/T_\Delta\rfloor+1)T_\Delta\le H+T_\Delta$，是精确碰撞。网格足够细时 $H<T_\Delta$，因此 $t_\Delta=T_\Delta$。若 $\varepsilon=\delta=0$ 且频带含至少 $m$ 个网格点，选含相邻整数下标的设计，联合相位仅在 $T_\Delta$ 的整数倍发生精确碰撞，于是 $R_\star=t_\Delta$。特别地，$H=T_\Delta$ 时有 $R_\star=2T_\Delta$。

## 显式下界

令 $A=(a+b)/2$、$G=b-A$，选择基数、分母与目标量程

$$L=\left\lfloor\min\left\{\frac{\pi}{8\varepsilon},\left(\frac{b}{8\delta}\right)^{1/(d+1)},\left(\frac{G}{2\Delta}\right)^{1/d}\right\}\right\rfloor,\qquad N=L^d,\qquad R=\frac{\pi N}{b}.$$

所有预算趋零时，最终有 $L\ge2$、$L\ge2b/G$、$L>\pi/(2AH)$，且 $R>H$。当最小值无穷大时直接取任意够大的整数 $L$。对于网格选频，设 $s=\lceil A/(\Delta N)\rceil$，选择

$$k_0=s\Delta N,\qquad k_j=s\Delta(N+L^{j-1})=k_0\left(1+\frac{L^{j-1}}{N}\right),\quad 1\le j\le d.$$

整数下标使设计精确落于网格，$\Delta$ 可为无理数。连续选频时设 $k_0=A$，沿用相同比率。因 $A\le k_0\le A+G/2$，且 $k_j-k_0\le k_0/L\le G/2$，各 $k_j\in[a,b]$。这些构造给出彼此不同的名义波数。

若存在不可分差值 $t\in(H,R]$，写 $z=k_0t/(2\pi)$，并记 $q$ 为离 $z$ 最近的整数。所有通道的周期距离均至多

$$\tau=\frac{\varepsilon+\delta R}{\pi}\le\frac{1}{4L}.$$

由于 $AH/(2\pi)<z\le N/2$，以及 $\tau<AH/(2\pi)$，有 $1\le q<N$。令 $v\in\{0,\ldots,d-1\}$ 为满足 $L^v\mid q$ 的最大整数。写 $q=L^v w$，则 $w$ 不被 $L$ 整除。选择 $j=d-v$，得到

$$\left\|q\frac{k_j}{k_0}\right\|_{\mathbb Z}=\left\|\frac{qL^{j-1}}{N}\right\|_{\mathbb Z}=\left\|\frac{w}{L}\right\|_{\mathbb Z}\ge\frac1L.$$

另一方面，整数距离满足三角不等式，因而

$$\left\|q\frac{k_j}{k_0}\right\|_{\mathbb Z}\le\left\|z\frac{k_j}{k_0}\right\|_{\mathbb Z}+\frac{k_j}{k_0}|q-z|\le (2+1/L)\tau<\frac1L.$$

矛盾。相应 $R=\pi L^d/b$ 比三项上限中的最小值仅差依赖固定参数的常数。$h$ 若随误差预算缩小，则应重新检查 $\tau<AH/(2\pi)$。例如若 $R>H$ 且 $bH<2\varepsilon+\delta(2R-H)$，取略大于 $H$ 的差值即可产生碰撞。若 $a=b$、强制固定最小相邻波数间隔、或共享校准偏差，适用条件需要另外分析。

## 逐级解包裹

将相位除以 $2\pi$，对第 $j$ 通道与第 $0$ 通道取差，所得模 1 观测中心为 $zL^{j-1}/N$，合计误差至多 $\tau$。第一个中心属于 $[0,1/2]$，因此从第一个差相位的所有整数提升中选离 $1/4$ 最近的一个。它与真中心至多差 $\tau$。随后逐层将上一层提升值乘 $L$ 作为预测，从当前差相位的整数提升中选最接近预测的一项。条件 $(L+1)\tau<1/2$ 保证各层均得到正确提升。末层乘 $L$ 得 $z$ 的预测，误差至多 $L\tau$。用该预测提升第 $0$ 通道的原始相位，因 $(L+1/2)\tau<1/2$ 而无整数歧义。估计转换回实际长度后，最坏绝对误差至多 $(\varepsilon+\delta R)/k_0$。将估计投影至 $[0,R]$ 仍保留此误差界。

## Mathematica 核验

用本机 WolframScript 15.0.1 实际执行 `grid_verify.wl`。在实数非负误差与整数基数假设下，确认了端点误差恒等式、阈值夹界、指定数位化简、非零余数分离、频带包含、阈值裕量、逐级提升条件及指数换算。对基数 2 到 7 和维数 1 到 4 精确枚举所有非零余数，实测最小最大通道距离为 $1/L$。还以精确代数数执行了有理网格、无理网格及连续选频实例的区间交集检查。程序输出见 `grid_verify.out.txt`。范围的通用界由前文数学证明给出。

## 近期相关工作与可区分的结论

- Leonard 和 Olson（2024）用二波长相空间分析相位噪声鲁棒性，并考察波长误差。其工作可用于比较二波长结论和三条上界的观测条件。 [Applied Optics, 63, 42–48](https://doi.org/10.1364/AO.506520)
- Park 等（2025）用不确定度设计逐级合成波长比例，并以稳频平台实现四波长测量，其式 (8) 和式 (10) 与几何比例设计尤其接近。本文补充了独立有界误差下的最优量程上界，以及任意波数网格上的同阶整数构造。 [Nanophotonics, DOI 10.1515/nanoph-2024-0578](https://doi.org/10.1515/nanoph-2024-0578)
- Fang 等（2026）演示三波长合成波长链、逐级确定相位整数和动态解调补偿。其实验验证与本文的确定性最坏情况极限属于不同目标。 [Sensors, 26(9), 2677](https://doi.org/10.3390/s26092677)
