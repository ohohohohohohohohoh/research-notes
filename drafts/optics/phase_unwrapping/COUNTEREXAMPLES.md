# 固定频率设计的鲁棒范围与反例

## 唯一性的边界

在 $\lambda=0$ 的柱体中，令列基为 $(1,0,0),(\alpha,2,1),(\beta,1,2)$。每个 $(\alpha,\beta)\in(\mathbb R/\mathbb Z)^2$ 都给出行列式为 3 的一个临界格。商去有限体对称仍有不可数多个类。对于正参数，六个固定坐标格在完整线性体群下等价；若仅使用当前坐标的标准欧氏正交体群，它们分成含两个和四个格的两个轨道。[构造、度量约定及精确群核验](experiments/uniq_global.md)

## 混合噪声下，端点的全和包含关系失效

取 $r=2\lambda\in(0,1/2)$，选 $1<x\le2-2r$。以 $(1,x/2,(x-2)/2),\ (-1,x/2,(x-2)/2),\ (0,1,2)$ 为三列。三列与三对列和均在 $\partial K_\lambda$，三列总和的斜面支撑值却为 $x+1>2$。该格的行列式是 $x+2>3$。它推翻了把纯校准端点的几何包含关系直接推广到混合区的假设。对获胜六接触格另以 17 个参数、11,900 个数值起点搜索并用有界整数盒复核；全局证明来自参数化精确判定。[显式反例与阈值](experiments/mix_type2.md) · [数值反例搜索](experiments/mix_counter_notes.md)

关于三波长纯校准临界行列式的证伪搜索另有专项记录。6,000 个一般起点与差分进化未发现经完整短向量检查的更小格。有一个只检查小系数盒时出现的假候选，完整枚举后失效。不存在更小可容许格的结论由独立的全局计算机辅助证明给出。[反例搜索与检查](experiments/round2_counter_notes.md) · [全局证明](experiments/round2_global_proof.md)

设 $x\in[0,R]$，容许绝对估计误差 $h>0$，记 $H=2h$。名义频率 $k\in[a,b]^m$，其中 $0<a<b$，观测为

$$
y_j=\exp\bigl(i[(k_j+\delta_j)x+\varepsilon_j]\bigr),\qquad
|\delta_j|\le\delta,\quad |\varepsilon_j|\le\varepsilon.
$$

所有变量为实数，频率和校准误差以弧度每单位长度计，附加相位误差以弧度计。每个通道的误差可在各自区间内独立取值，比较两个可能的 $x$ 时也允许各取一组误差。$R_k^*(\varepsilon,\delta)$ 表示对该固定设计存在估计器的范围上确界。令

$$
E(s)=\max_j d_{2\pi}(k_js,0),\qquad d_{2\pi}(u,0)=\min_{n\in\mathbb Z}|u-2\pi n|.
$$

## 精确门槛与开端点

对给定观测 $y$，其可行位置集合是 $[0,R]$ 的紧子集。其最小、最大元素的中点给出估计，其最坏误差是集合直径的一半。两个位置 $x,x'$ 会产生相同观测，当且仅当每个通道名义相位中心间的圆周距离至多为 $2\varepsilon+\delta(x+x')$。这由实数提升后两个闭区间相交的条件给出，即使单个区间展开后覆盖整圆也成立。固定分离 $s=|x-x'|$ 后，$x+x'\le 2R-s$，并可在 $x'=R,x=R-s$ 取等。因此区间 $[0,R]$ 上可鲁棒估计当且仅当

$$
E(s)>2\varepsilon+\delta(2R-s)\quad(H<s\le R).
$$

等价地，取 $\inf\varnothing=+\infty$，

$$
\begin{aligned}
R_k^*(\varepsilon,0)&=\inf\{s>H:E(s)\le 2\varepsilon\},\\
R_k^*(\varepsilon,\delta)&=\inf_{s>H}\max\left\{s,\frac{s+(E(s)-2\varepsilon)/\delta}{2}\right\},\qquad \delta>0.
\end{aligned}
$$

临界值是否适用估计器，直接由点态判据决定。比如 $k_j=1$ 对所有 $j$ 成立时，取 $h=\pi/8,\varepsilon=\pi/8,\delta=0$。$E(H)=2\varepsilon=\pi/4$，而第一个严格大于 $H$ 且满足 $E(s)\le2\varepsilon$ 的分离是 $7\pi/4$。把 $(H,R]$ 换成 $[H,R]$ 会误得 $R^*=\pi/4$。

如果所有比值 $k_j/k_m$ 都有理，记最小正公共周期为 $T_0$。全部正的精确返回点是 $T_0\mathbb N$。因此

$$
R_k^*(0,0)=T_0\bigl(\lfloor H/T_0\rfloor+1\bigr),\qquad
\lim_{\substack{(\varepsilon,\delta)\to(0,0)\\ \varepsilon+\delta>0}} R_k^*(\varepsilon,\delta)=T_0\lceil H/T_0\rceil.
$$

第二个等式的下界来自任意固定 $R<T_0\lceil H/T_0\rceil$ 上的正相位间隔，若它等于 $H$ 则用普遍下界 $R_k^*\ge H$。上界来自精确返回点或其右邻域。当 $H\in T_0\mathbb N$ 时，任意正误差水平已有 $R_k^*=H$，而零误差时 $R_k^*=H+T_0$。$m=1$ 属于公共周期情形，且所有噪声水平下 $H\le R_k^*\le H+2\pi/a$。有无理频率比时 $R_k^*(0,0)=+\infty$。

## 两条误差轴的精确对照

现在设 $d=m-1\ge1$，至少有一个无理比值。令 $c=k_m/(2\pi)>0$，$\alpha=(k_1/k_m,\ldots,k_{m-1}/k_m)$，$\|u\|_{\mathbb Z}=\min_{n\in\mathbb Z}|u-n|$，并记

$$
e_\alpha(q)=\max_j\|q\alpha_j\|_{\mathbb Z},\qquad
\psi_\alpha(Q)=\min_{1\le q\le Q,\ q\in\mathbb Z} e_\alpha(q),\qquad
M(R)=\min_{H\le s\le R} E(s).
$$

对充分大的 $R$，令 $A=\max_j\alpha_j$，有夹持

$$
\frac{2\pi}{1+A}\,\psi_\alpha(\lfloor cR+1/2\rfloor)\le M(R)
\le 2\pi\,\psi_\alpha(\lfloor cR\rfloor).
$$

对右不等式，使用分离 $s=q/c$，选取给出记录小值的 $q$。Dirichlet 箱原理使记录值趋于零，每个固定 $q$ 的误差严格为正，所以对大 $R$ 此 $q$ 必大到使 $s>H$。对左不等式，取达到 $M(R)$ 的 $s$，选最接近 $cs$ 的整数 $q$。此时 $q\le\lfloor cR+1/2\rfloor$，且 $q\ne0$ 因为 $M(R)\to0$ 而 $cs\ge cH>0$。逐个坐标有

$$
\|q\alpha_j\|_{\mathbb Z}\le\|cs\alpha_j\|_{\mathbb Z}+\alpha_j |q-cs|
\le (1+\alpha_j)M(R)/(2\pi).
$$

记

$$
D(R)=\min_{H\le s\le R}\frac{E(s)}{2R-s},\qquad
\frac{M(R)}{2R}\le D(R)\le \frac{M(R)}R.
$$

当 $R$ 充分大时，$M(R)<E(H)/2$，所以 $M(R)$ 和 $D(R)$ 的极小点均避开 $H$。它们连续、正、递减至零，其中 $M$ 允许平段。对足够小的误差，$R_k^*(\varepsilon,0)$ 是 $M$ 在水平 $2\varepsilon$ 处的左广义逆，$R_k^*(0,\delta)$ 是 $D$ 在水平 $\delta$ 处的左广义逆。

定义通常与一致同时逼近指数

$$
w=\limsup_{Q\to\infty}\frac{-\log\psi_\alpha(Q)}{\log Q},\qquad
\widehat w=\liminf_{Q\to\infty}\frac{-\log\psi_\alpha(Q)}{\log Q}.
$$

Dirichlet 箱原理给 $w\ge\widehat w\ge1/d$。与任一无理坐标比较，并用无理数的一致指数为 1，可得 $widehat w\le1$，特别是 $d=1$ 时 $widehat w=1$。这些定义对应标准的齐次通常指数和一致指数。[Bugeaud 与 Laurent，§1](https://arxiv.org/pdf/math/0406065)

| 误差轴 | 范围的对数归一化 | 下极限 | 上极限 |
| --- | --- | ---: | ---: |
| $\delta=0,\varepsilon\downarrow0$ | $\log R_k^*(\varepsilon,0)/\log(1/\varepsilon)$ | $1/w$ | $1/\widehat w$ |
| $\varepsilon=0,\delta\downarrow0$ | $\log R_k^*(0,\delta)/\log(1/\delta)$ | $1/(1+w)$ | $1/(1+\widehat w)$ |

对数中的长度与误差取固定单位，$1/+\infty=0$。证明如下。夹持中的两个整数自变量都遍历充分大的整数，且其对数与 $\log R$ 的比趋于 1，故 $M$ 的衰减对数指数为 $w,\widehat w$，而 $D$ 的对应指数各加 1。对正、连续、非增且趋零的 $f$，令 $F(x)=-\log f(e^x)$，$A(y)=\inf\{x:F(x)\ge y\}$。对充分大的 $y$，$F(A(y))=y$。以 $y=F(x)$ 取 $A(y)\le x$，可反推 $y/A(y)$ 的上极限等于 $F(x)/x$ 的上极限。对下极限令 $y=F(x)+1$，于是 $A(y)>x$ 给出反向不等式。取倒数交换上下极限。

进一步，对任意 $\gamma>0$，设 $B(t)=\inf\{R:f(R)\le t\}$。则 $tB(t)^\gamma$ 在 $t\downarrow0$ 时的上下极限分别等于 $R^\gamma f(R)$ 在 $R\to\infty$ 时对应的上下极限。直接用 $f(B(t))=t$ 得一侧不等式。另一侧分别取 $t=f(R)$ 与 $t=(1-\eta)f(R)$，其中 $0<\eta<1$，再令 $\eta\downarrow0$。应用到 $M,D$，得到以下两条轴共同的常数级分类。

- $\varepsilon^d R_k^*(\varepsilon,0)$ 与 $\delta^{d/(d+1)} R_k^*(0,\delta)$ 的下极限为正，当且仅当 $\inf_{q\ge1} q^{1/d}e_\alpha(q)>0$，即 $\alpha$ 同时坏逼近。
- 上述两量的上极限为零，当且仅当 $Q^{1/d}\psi_\alpha(Q)\to0$，即 $\alpha$ 是同时奇异向量。

坏逼近的逆命题也可直接用冲突证实。若不是坏逼近且有无理比值，取 $q_n\to\infty$ 使 $q_n^{1/d}e_\alpha(q_n)\to0$，令 $s_n=q_n/c$。在 $R=s_n$ 上，$\varepsilon_n=E(s_n)/2$ 与 $\delta_n=E(s_n)/s_n$ 分别在两条噪声轴上造成冲突，所以归一化范围沿这两列误差都趋零。因此只要有任意一条误差轴在所有充分小的误差上达到设计最优幂律的正常数下界，就已经推出坏逼近。若把两个坐标轴排除在前提之外，同样可分别取 $\delta_n=\varepsilon_n/s_n$ 与 $\varepsilon_n=\delta_n s_n/2$ 使另一噪声分量为正而标度相同。

## 坏逼近的对偶与显式频率

三种充要条件等价，其中整数范数均为最大范数。

$$
\begin{aligned}
&\inf_{q\ge1}q^{1/d}e_\alpha(q)>0,\\
&\inf_{u\in\mathbb Z^d\setminus\{0\}}\|u\|_\infty^d\,\|u\cdot\alpha\|_{\mathbb Z}>0,\\
&\inf_{n\in\mathbb Z^m\setminus\{0\}}\|n\|_\infty^{m-1}|n\cdot k|>0.
\end{aligned}
$$

前两个条件可从标准格流对应得到。令 $L=\{(q,q\alpha-p):q\in\mathbb Z,p\in\mathbb Z^d\}$，$L^*=\{(n-u\cdot\alpha,u):n\in\mathbb Z,u\in\mathbb Z^d\}$，$g_t=\operatorname{diag}(e^{-t},e^{t/d},\ldots,e^{t/d})$，$t\ge0$。对 $q\ne0$，在 $p$ 取最近整数后平衡第一坐标与其余坐标即可看出，$g_tL$ 的第一极小值有统一正下界等价于 $|q|e_\alpha(|q|)^d$ 有正下界。若 $e_\alpha(|q|)=0$，相应格向量长度可随 $t\to\infty$ 趋零。对偶格 $(g_t L)^*=g_t^{-1}L^*$ 用相同平衡，得到 $\|u\|_\infty^d\|u\cdot\alpha\|_{\mathbb Z}$。零第一坐标的原格向量和 $u=0$ 的对偶格向量在各自轨道上长度至少为 1。[Dani，1985](https://geodesic.mathdoc.fr/item/JRAM_1985__359_152734/)

这两个第一极小值条件相互推出。对任一余体积为 1 的格，Minkowski 第二定理以维数常数控制第一到最后一个极小值的乘积。若第一极小值至少为 $c_0>0$，便能找到一组张成全空间的格向量，长度上界仅依赖维数与 $c_0$。每个非零对偶向量与其中至少一个格向量的内积为非零整数，故由内积的范数上界推出对偶第一极小值的正下界。用双重对偶即得反向。第二个条件与第三个条件互推时，写 $n=(u,n_m)$，并在需要时选 $n_m$ 为最接近 $-u\cdot\alpha$ 的整数，此时 $\|(u,n_m)\|_\infty\le C_\alpha\|u\|_\infty$。[Minkowski，《Geometrie der Zahlen》](https://archive.org/details/geometriederzahl00minkrich)

相同格流论证也给出奇异性的对偶。以 $Q=e^t$ 读原格第一极小值 $\lambda_1(g_tL)$，则 $\lambda_1(g_tL)\to0$ 等价于 $Q^{1/d}\psi_\alpha(Q)\to0$。反向可把分母上限从 $Q$ 缩成 $\eta Q$，让分母和残差两坐标都小于任意固定 $\eta>0$。以 $U=e^{t/d}$ 读对偶格，得到 $\lambda_1((g_tL)^*)\to0$ 等价于

$$
U^d\min_{0<\|u\|_\infty\le U,\ u\in\mathbb Z^d}\|u\cdot\alpha\|_{\mathbb Z}\to0.
$$

如果原格或对偶格的第一极小值沿无界序列有正下界，其对偶沿相同序列也有正下界。因此上式与同时奇异性等价。

任取 $k_m\in(a,b)$，并取充分小的有理数 $\eta>0$。设 $\theta=2^{1/m}$，选 $k_i=k_m(1+\eta\theta^i)$ 对 $1\le i\le d$。多项式 $X^m-2$ 由 Eisenstein 判据不可约。把线性形式 $n_m+\sum_i n_i(1+\eta\theta^i)$ 乘上 $\eta$ 的分母后，得到非零代数整数。它的数域范数为非零整数，其余 $d$ 个共轭因子各为 $O(\|n\|_\infty)$，于是线性形式本身至少为常数乘 $\|n\|_\infty^{-d}$。这在任意 $0<a<b$ 的箱子内给出显式坏逼近设计。

## 无整数关系仍可失去任意正幂律下界

改用 Liouville 数 $\theta=\sum_{j\ge1}10^{-j!}\in(0,1)$，保持上面的 $k_i=k_m(1+\eta\theta^i)$ 构造。截断 $r_n=P_n/Q_n$，$Q_n=10^{n!}$，满足

$$
0<\theta-r_n<2Q_n^{-(n+1)},\qquad
0<\theta^i-r_n^i\le i(\theta-r_n).
$$

若 $\theta$ 为代数数，其整系数最小多项式 $P$ 在充分大的 $n$ 满足 $|P(r_n)|\ge Q_n^{-\deg P}$，而中值定理给该值为 $O(|\theta-r_n|)$，矛盾。因此 $1,\theta,\ldots,\theta^d$ 线性无关，所选频率之间也无非平凡的整数关系。令 $L$ 为 $\eta$ 的分母，$q_n=LQ_n^d$。因 $q_n(1+\eta r_n^i)\in\mathbb Z$，

$$
e_\alpha(q_n)\le 2L\eta d\,Q_n^{d-n-1}.
$$

故 $w=+\infty$，两条误差轴的对数范围指数下极限都为零。换言之，对任何固定的正幂指数，均有任意小的噪声使该固定设计的鲁棒范围低于对应幂律下界。$m=2$ 时两轴仍分别有对数指数上极限 $1,1/2$，这清楚展示下极限与上极限会分开。

## 符号核验

在 Mathematica 15.0.1 中运行 [counter_verify.wl](experiments/counter_verify.wl)，13 项核验均返回真，详见 [运行输出](experiments/counter_verify.txt)。其中实数区间相交、固定分离的最大校准半径、中点判据、含校准误差的精确门槛、商的夹持及最近整数的误差传播，均用实数域量词消去核验。还精确核对了开端点反例、离散周期、对偶格基的六个有限维度、原格与对偶格坐标平衡的恒等式，以及 Liouville 估计所用的几何级数和代数恒等式。无限渐近论证和一般维度的几何数论步骤见上文的证明。
