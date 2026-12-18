# 有界相关校准误差下的多波数测距

## 测量模型和最坏误差

设 $m\ge1$、$0<a<b$、$k_j\in[a,b]$，实际波数为 $k_j+v_j$。位置 $x\in[0,R]$，$R\ge0$，校准向量 $v$ 取自非空紧凸集 $K\subset\mathbb R^m$，相位误差 $e_j\in[-\varepsilon,\varepsilon]$，其中 $\varepsilon\ge0$。波数单位为弧度每单位长度，$x,R,h$ 以及下文的 $d,z$ 都是长度。$h>0$ 是允许的绝对误差，令 $g=2h$。观测为

$$
y_j=\exp\!\bigl(i[(k_j+v_j)x+e_j]\bigr),\qquad j=1,\ldots,m.
$$

校准约束在同一组观测内部生效。单次观测的最坏情形需要比较所有可产生该观测的世界，因此两个候选位置可以带有不同的未知校准参数。包含额外已知位置、共享校准的多组观测或已知校准的测量属于不同模型。

令 $F(y)$ 为给定观测的相容位置集合。其最小值和最大值的中点达到最优最坏绝对误差，风险为最大相容直径的一半。这可以由三角不等式直接得到。紧性也保证最大相容位置差可以达到。因此，保证误差不超过 $h$ 的充要条件是所有产生相同观测的候选位置都满足 $d\le g$。当 $R\le g$ 时，常数估计 $R/2$ 已满足要求。

## 共同相对比例漂移

令 $v=u k$，$u\in[-\rho,\rho]$，其中 $\rho\ge0$ 是无量纲相对误差。先取 $0\le\rho<1$。将两个位置排序为 $0\le x\le x'\le R$，令 $d=x'-x$，$s=x+x'$。定义

$$
z=(1+u')x'-(1+u)x,
\qquad \mathcal Z_{\varepsilon}=\bigl\{z\in\mathbb R:\operatorname{dist}(k_jz,2\pi\mathbb Z)\le2\varepsilon\text{ 对每个 }j\bigr\}.
$$

当 $d$ 固定时，相对漂移可使 $z$ 取遍 $[d-\rho s,d+\rho s]$。这些区间在同一 $d$ 下随 $s$ 嵌套，取 $x'=R, x=R-d$ 即得到全部可达值

$$
[\ell(d),u(d)]
=\bigl[(1+\rho)d-2\rho R,\ (1-\rho)d+2\rho R\bigr].
$$

$z\in\mathcal Z_\varepsilon$ 恰好允许两个世界的相位误差补偿剩余的模 $2\pi$ 差值，因为每一通道的相位误差差值独立遍历 $[-2\varepsilon,2\varepsilon]$。当 $R>g$ 时，对 $d\in(g,R]$ 取并集有

$$
\bigcup_{g<d\le R}[\ell(d),u(d)]=(L,U],\qquad
L=(1+\rho)g-2\rho R,\qquad U=(1+\rho)R.
$$

必要性由两个端点关于 $d$ 的单调性给出。充分性可显式构造。对 $L<z\le u(g)$，取 $d$ 略大于 $g$，使得 $\ell(d)\le z\le u(d)$。对 $u(g)<z\le U$，取 $d=(z-2\rho R)/(1-\rho)$。因此保证误差不超过 $h$ 的条件为

$$
\boxed{\mathcal Z_\varepsilon\cap(L,U]=\varnothing\qquad(R>2h).}
$$

这给出精确的频率设计归约。若 $L\ge0$，所需的标称已校准设计在量程 $U$ 和允许误差 $L/2$ 下使用同样的波数区间与相位噪声。$L=0$ 对应精确反演有效坐标的边界。若 $L<0$，由于 $0\in\mathcal Z_\varepsilon$，所有设计都无法达到目标。

### 精确风险与量程

记 $z_*=\max(\mathcal Z_\varepsilon\cap[0,U])$。给定 $0\le z\le U$，与它相容的最大位置差为

$$
d_{\max}(z)=\min\left\{R,\frac{z+2\rho R}{1+\rho}\right\}.
$$

上界由 $\ell(d)\le z$ 得到。将该 $d_{\max}$ 回代，两侧条件同时成立。负的有效位移不提高上界，原因是 $\mathcal Z_\varepsilon$ 对称且任一可达 $|z|\le U$。于是最优最坏绝对误差为

$$
\boxed{\mathcal E^*(R)=\frac12\min\left\{R,\frac{z_*+2\rho R}{1+\rho}\right\}.}
$$

求 $z_*$ 只需取有限区间交。对每个通道，枚举整数 $0\le n\le\lfloor(k_j U+2\varepsilon)/(2\pi)\rfloor$，将 $[(2\pi n-2\varepsilon)/k_j,(2\pi n+2\varepsilon)/k_j]$ 与 $[0,U]$ 相交。每一通道先取并集，各通道之间再取交集。由端点排序可精确求得 $z_*$，闭区间端点按包含处理。

当 $\varepsilon=0$ 且至少一对波数之比为无理数时，$\mathcal Z_0=\{0\}$，风险为 $\rho R/(1+\rho)$。因为 $a<b$，两个波数可以做到这一点。结合任意设计均有 $z_*\ge0$，得到该无噪声模型的最佳设计结果

$$
\mathcal E^*(R)=\frac{\rho R}{1+\rho},\qquad
R\le\frac{(1+\rho)h}{\rho}\quad(0<\rho<1).
$$

量程等号可行。在无噪声且 $R>2h$ 的可行区间内，单个波数 $k$ 足够的充要条件是 $\lfloor kL/(2\pi)\rfloor=\lfloor kU/(2\pi)\rfloor$。因此只需在允许波数带内检查是否存在满足该条件的 $k$，即可判定最少需要一个还是两个通道。无漂移且无相位噪声时，非有理比的两个波数提供任意有限量程上的精确反演。若 $\rho\ge1$，在 $u=-1$ 时所有位置可生成同一个观测，最优风险为 $R/2$。

任意 $\varepsilon\ge0$ 都有 $[-c,c]\subseteq\mathcal Z_\varepsilon$，其中 $c=2\varepsilon/k_{\max}$，$k_{\max}=\max_j k_j$。因此对于 $R>2h$，当 $L<c$ 时中心附近会发生超出精度的混淆。必要量程条件为

$$
R\le\frac{(1+\rho)h-\varepsilon/k_{\max}}{\rho}
\le\frac{(1+\rho)h-\varepsilon/b}{\rho}\qquad(0<\rho<1).
$$

当 $\rho=0$ 时，对应的必要条件为 $k_{\max}h\ge\varepsilon$。中心附近的下界允许等号，实际判定还要检查非零周数的混淆。如果 $\mathcal Z_\varepsilon\cap[0,U]=[0,\min(c,U)]$，则可由风险公式直接得到精确风险 $\tfrac12\min\{R,(2\rho R+c)/(1+\rho)\}$。特别地，完全校准的有限窗口也必须同时检查由 $\varepsilon>0$ 引起的近零位移混淆和远处的折叠混淆。

### 共同比例与独立残差共存

令 $v_j=u k_j+w_j$，$|u|\le\rho<1$，$|w_j|\le\eta$。给定 $d$ 时仍可取 $x'=R$，有效位移 $z\in[\ell(d),u(d)]$ 与独立通道的剩余误差宽度 $2\varepsilon+\eta(2R-d)$ 可分别在各自区间内选择。对 $R>g$ 和 $z\in(L,U]$，可行间距下确界为

$$
d_{\inf}(z)=\max\left\{g,\frac{z-2\rho R}{1-\rho}\right\}.
$$

将 $D(z)=\max_j\operatorname{dist}(k_jz,2\pi\mathbb Z)$ 和 $2\varepsilon+\eta(2R-d_{\inf}(z))$ 比较。若 $z>u(g)$，下确界可取，$D(z)$ 小于或等于该阈值即可混淆。若 $L<z\le u(g)$ 且 $\eta>0$，只有严格小于阈值才可混淆，因为 $d=g$ 已排除。若 $\eta=0$，这一段也可取等号。存在任意这样的 $z$ 等价于存在 $d>g$ 的位置混淆。

## 一般紧凸校准集合

对任意非空紧凸集 $K$，相同观测对应 $kd + x'K-xK + [-2\varepsilon,2\varepsilon]^m$ 内某个向量等于 $2\pi n$，其中 $n\in\mathbb Z^m$。由于凸性和 $0\in K-K$，

$$
x'K-xK=dK+x(K-K)\subseteq dK+(R-d)(K-K).
$$

右端恰由 $x'=R, x=R-d$ 达到。故存在超出精度的混淆的充要条件为

$$
\boxed{\exists\,g<d\le R,\ n\in\mathbb Z^m\quad
2\pi n-kd\in dK+(R-d)(K-K)+[-2\varepsilon,2\varepsilon]^m.}
$$

若 $K=-K$，右端简化为 $(2R-d)K+[-2\varepsilon,2\varepsilon]^m$。逐通道幅度为 $|v_j|\le\delta_j$ 的独立误差盒给出 $\operatorname{dist}(k_j d,2\pi\mathbb Z)\le\delta_j(2R-d)+2\varepsilon$ 对每个 $j$ 成立的判据。比较校准集合时，集合包含关系给出最坏风险单调性，因为较大的集合保留了较小集合的所有混淆。共同乘性线段 $\{u k:|u|\le\rho\}$ 包含于带相同逐通道幅度的盒 $\prod_j[-\rho k_j,\rho k_j]$。对这两种模型，固定 $d$ 的零周数混淆都等价于 $d-\rho(2R-d)\le2\varepsilon/k_{\max}$。共同漂移可按所有通道同比例抵消，多出的部分由相位噪声抵消。两者在零周数上共用同一量程门槛，远处混淆可能有严格差异。

若 $K$ 是紧凸多面体 $\{v:Av\le b_K\}$，可有限枚举 $n$，并对每个 $n$ 做线性规划。使用变量 $q'$ 和 $q$ 分别表示 $Rv'$ 和 $(R-d)v$，求

$$
\max d,\quad 0\le d\le R,\quad Aq'\le R b_K,\quad Aq\le(R-d)b_K,\quad
-2\varepsilon\mathbf1\le2\pi n-kd-q'+q\le2\varepsilon\mathbf1.
$$

当 $R-d=0$ 时，紧性使 $Aq\le0$ 只能取 $q=0$。最大 $d$ 严格大于 $g$ 等价于失败。枚举界例如 $|2\pi n_j|\le R(k_j+2M_j)+2\varepsilon$，其中 $M_j=\max_{v\in K}|v_j|$。对稀疏或低秩校准，可以用较低维度的变量表示 $q,q'$。该枚举法给出有限精确问题，枚举数依波数、量程及通道数而变。

### 无相位噪声时的秩条件

令 $v_0\in K$，$H=\operatorname{span}(K-K)$，并记 $\pi_H$ 为到商空间 $\mathbb R^m/H$ 的投影。取 $\varepsilon=0$。固定 $K,k$，存在某个有限量程使最优风险大于任给的 $h>0$，当且仅当

$$
\exists d>0,\ n\in\mathbb Z^m\quad d\,\pi_H(k+v_0)=2\pi\pi_H(n).
$$

正向由投影消去校准差得到。反向先同时放大 $d,n$ 一个整数倍以满足 $d>g$。由于 $K-K$ 在 $H$ 内包含零点的相对邻域，只要 $R$ 充分大，$2\pi n-d(k+v_0)\in (R-d)(K-K)$，直接用前述判据即可。若 $K=-K$，可取 $v_0=0$。若 $k+v_0\in H$，取 $n=0$ 即有尺度退化。

当 $H$ 固定且余维至少为二时，发生精确混淆的标称波数向量位于可数个低维仿射子空间 $\bigcup_{n\in\mathbb Z^m}[-v_0+H+\operatorname{span}(n)]$ 中。因此在波数带内，几乎所有设计都对任意有限量程保持无相位噪声时的可辨识性。余维为一时，任一非零投影格点或其反向能落在给定的投影射线上，故每个设计最终都会混淆。这个结论假定 $K$ 固定，且不随 $k$ 更改校准方向。比例漂移的校准方向随 $k$ 同步变化，投影恒为零。

只要 $\varepsilon>0$，有限通道固定设计最终都会发生混淆。证明可固定两个世界的校准参数都取 $v_0$。若 $k+v_0=0$，结论立即成立。否则取一个非零实际波数通道，其周期为 $T>0$，并取 $T_0>g$ 为 $T$ 的整数倍。将其余 $m-1$ 个通道的每个相位圆切为 $q=\max(1,\lceil\pi/\varepsilon\rceil)$ 等份，对 $0,T_0,\ldots,q^{m-1}T_0$ 应用抽屉原理，必有同箱的两个位置。它们的相位差逐通道不超过 $2\varepsilon$，位置差至少为 $T_0$。

## 可以精确复现的对照例子

1. **共同相对比例与逐通道独立比例。** 取长度单位使 $k=2\pi(1,1+\sqrt2/20)$，$h=1/8$，$R=6/5$，$\rho=1/10$。有效窗口为 $(7/200,33/25]$。无噪声时 $\mathcal Z_0=\{0\}$，共同相对漂移可保证精度。即使增加相位噪声至 $\varepsilon=\pi/100$，通道一把混淆候选压缩到 $z\in[99/100,101/100]$，而通道二的归一化相位 $(1+\sqrt2/20)z$ 严格位于 $(101/100,199/100)$，排除了该区间。改用同幅度逐通道独立的盒约束，取 $d=1>2h$，$x'=6/5$、$x=1/5$。通道一恰转一周，通道二与一周的差量可由校准差补偿，因为 $2\pi\sqrt2/20\le \rho k_2(7/5)$。零相位噪声已足以造成失败。
2. **共同加性与逐通道独立加性。** 取 $k=(1,\sqrt2,2)$ 和 $\varepsilon=0$。共同加性误差沿 $\mathbf1$，任何精确混淆都要求 $d(\sqrt2-1)$ 和 $d$ 同时为 $2\pi$ 的整数倍。这只允许 $d=0$，所以任意加性校准界及任意有限量程都可精确反演。相同逐通道幅度 $\delta=1/10$ 的独立加性误差在 $h=1/2,R=12$ 时已经失败。取 $d=11/10>2h$，则每一通道的标称差 $k_jd$ 都小于 $\delta(2R-d)$，可以全部补偿到零周数。

## 文献定位和符号复核

- 多波长干涉中的无歧义量程、相位空间几何及相位误差容限已有直接前例。这里的约束对象是两个确定性有界世界所共有的观测。可将精确有效位移窗口、风险公式及相关误差集合判据作为后续与文献逐式对照的重点。 [Guo 等，Applied Optics 2020](https://doi.org/10.1364/AO.401876) · [Phase space analysis of two-wavelength interferometry](https://arxiv.org/abs/2309.10803)
- 波长基准误差与绝对长度的比例关系，以及借助射频基准校准合成波长，已有实验和计量研究。双线性逆问题也早有利用尺度等价类讨论可辨识性的统一框架。 [The NIST Length Scale Interferometer](https://pmc.ncbi.nlm.nih.gov/articles/PMC4878869/) · [Weimann 等，Applied Optics 2015](https://doi.org/10.1364/AO.54.006334) · [Li、Lee、Bresler 的双线性可辨识性框架](https://arxiv.org/abs/1501.06120)
- 本次核查覆盖上述直接相关资料。量程和相位空间论文的可访问范围包括单篇摘要及部分全文，尚无系统检索或逐篇优先权核验，暂无法作首创声明。适合继续发展的结果是带端点的最佳风险、相同通道误差幅度下可复现的严格分离，以及无噪声商空间余维的阈值。若面向计量应用，还需要给出同一仪器的校准集合辨识方法及对照数据。

本机 Wolfram Language 对有效位移端点与构造、风险推导的不等式、中心混淆阈值、凸集端点替换的代数恒等式及反例中的精确不等式进行了复核。紧性、凸集的 Minkowski 和、抽屉原理及可数并集的测度论步骤使用上文给出的人工证明。复现时在本目录执行

```powershell
& 'C:\Program Files\Wolfram Research\WolframScript\wolframscript.exe' -file '.\correlation_verify.wl'
```

脚本及软件原始结果见 [correlation_verify.wl](correlation_verify.wl) 和 [correlation_verify.txt](correlation_verify.txt)。
