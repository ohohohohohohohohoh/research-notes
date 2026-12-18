# 区间相位测距的确定性标度证明

## 模型和归一化

设 \(m\ge 2\) 为通道数，\(d=m-1\)，波数 \(k_j\in[a,b]\) 且 \(0<a<b\)。位置 \(x\in[0,R]\)，观测 \(y_j=\exp(i[(k_j+\delta_j)x+\epsilon_j])\)。各通道的实扰动可独立取遍 \(|\delta_j|\le\delta\) 与 \(|\epsilon_j|\le\varepsilon\)，其中 \(\delta,\varepsilon\ge0\)。要求最坏情形的绝对误差不超过 \(h\ge0\)。相位以弧度计，波数和校准误差的量纲是相位除以距离。

记 \(\rho=b/a>1\)，\(\gamma_j=k_j/a\)，\(\nu=\delta/a\)，\(H=ah\)，\(r=aR\)。用 \(u\) 表示归一化的位置差，定义 \(D_\gamma(u)=\max_j d_{2\pi}(\gamma_j u,0)\)，其中 \(d_{2\pi}(v,0)=\min_{n\in\mathbb Z}|v-2\pi n|\)。记 \(r_*\) 为所有设计和估计器能够达到的范围上确界，物理范围为 \(R_*=r_*/a\)。

给定归一化位置 \(z=ax\)，每个通道的相位扰动可取遍半径 \(\varepsilon+\nu z\) 的区间，再映射到圆周。对于两个位置，单通道可行相位集合相交当且仅当其理想相位的圆周距离不超过两个扰动半径之和。独立通道使相交条件逐通道同时成立即可。间隔 \(u\) 的位置对中，扰动半径之和在 \((r-u,r)\) 处最大。故范围 \(r\) 对设计 \(\gamma\) 可行当且仅当

\[
D_\gamma(u)>2\varepsilon+\nu(2r-u)\qquad(2H<u\le r).
\tag{1}
\]

这个判据也给出了估计器。每个可行观测的相容位置集合是非空紧集，集合两端点的中点达到该观测对应的最小最坏误差，其值为集合直径的一半。没有相容观测时估计器可取任意区间内的值。因此 \(r\le 2H\) 总是可行。

## 定理

设

\[
M=\min\{\varepsilon^{-d},\nu^{-d/(d+1)}\},
\qquad
\Lambda=
\begin{cases}
H+(\rho H-\varepsilon)/\nu,&\nu>0,\\
+\infty,&\nu=0,\ \varepsilon\le \rho H,\\
2H,&\nu=0,\ \varepsilon>\rho H .
\end{cases}
\]

零噪声的负幂取 \(+\infty\)。当 \(H\) 也随噪声改变时，有如下统一比较，正常数只依赖 \(m,\rho\)。

\[
r_*\asymp_{m,\rho}
\begin{cases}
\max\{2H,\min\{M,\Lambda\}\},&0\le H\le1,\\[2mm]
\max\!\left\{2H,\min\{H\varepsilon^{-d},
H^{1/(d+1)}\nu^{-d/(d+1)}\}\right\},&H\ge1 .
\end{cases}
\tag{2}
\]

公式中 \(\asymp\) 表示上下均可乘仅依赖所列参数的正常数，值为零或无穷时按相同值理解。精确的边界情形是 \(r_*=+\infty\) 当 \(\varepsilon=\nu=0\)，以及 \(r_*=0\) 当 \(H=0\) 且至少一种噪声为正。

特别地，对每个固定 \(h>0\)，两种噪声同时趋于零时（允许一项恒为零），同一个固定波数设计可达到

\[
aR_*\asymp_{m,b/a,ah}
\min\bigl\{\varepsilon^{-(m-1)},(\delta/a)^{-(m-1)/m}\bigr\}.
\tag{3}
\]

单独的相位噪声轴给指数 \(m-1\)，单独的波数校准噪声轴给指数 \((m-1)/m\)。

## 所有设计的上界

若 \(r>2H\)，由 \(D_\gamma(u)\le\rho u\) 并从 (1) 取 \(u\downarrow2H\)，得到必要条件

\[
\varepsilon+\nu(r-H)\le\rho H .
\tag{4}
\]

因此 \(r>2H\) 的可行范围必须满足 \(r\le\Lambda\)，且当 \(\varepsilon>\rho H\) 时 \(r_*=2H\)。取 \(H=0\) 即得正噪声时的零测程结论。

令 \(T=2\pi/\gamma_1\)，并取 \(T_H=(\lfloor 2H/T\rfloor+1)T\)。于是 \(2H<T_H\le U:=2H+2\pi\)。若 \(r\ge U\)，令 \(Q=\lfloor(r/T_H)^{1/d}\rfloor\ge1\)。对 \(\ell=0,\dots,Q^d\)，考虑向量

\[
\left(\left\{\frac{\ell T_H\gamma_j}{2\pi}\right\}\right)_{j=2}^{m}\in[0,1)^d .
\]

把单位立方体划分为 \(Q^d\) 个边长 \(1/Q\) 的半开格。有两点同格，其正下标差 \(n\) 满足 \(1\le n\le Q^d\)。令 \(u=nT_H\)，则 \(2H<u\le r\)，第一通道的相位恰为 \(2\pi\) 的整数倍，其余通道对整周的距离小于 \(2\pi/Q\)。由于 \(Q\ge(r/T_H)^{1/d}/2\)，可行性要求

\[
2\varepsilon+\nu r<4\pi(U/r)^{1/d}.
\]

正噪声项分别给出范围限制。包括 \(r<U\) 的情况，可写成

\[
r_*\le \max\!\left\{U,\min\!\left\{
U(2\pi/\varepsilon)^d,\ 
\left(\frac{4\pi U^{1/d}}{\nu}\right)^{d/(d+1)}
\right\}\right\}.
\tag{5}
\]

当 \(H\le1\) 且有可行 \(r>2H\) 时，(4) 给出 \(\varepsilon\le \rho\) 与 \(\nu\le\rho\)。这使 \(M\ge\rho^{-d}\)，故 (5) 中的 \(U\le2+2\pi\) 可吸收到常数倍 \(M\)，结合 (4) 即为 (2) 的小 \(H\) 上界。当 \(H\ge1\)，用 \(U\le(2+2\pi)H\) 代入 (5) 得另一段上界。

## 固定设计的下界

取 \(\theta=2^{1/m}\)，整数 \(L\ge\rho\theta^d/(\rho-1)\)，设计

\[
\gamma_1=\rho,\qquad
\gamma_{j+1}=\rho(1-\theta^j/L),\quad 1\le j\le d.
\tag{6}
\]

这些波数属于 \([1,\rho]\)。记 \(\alpha_j=\gamma_{j+1}/\rho\)，以及
\(B=\sum_{j=1}^d\theta^{d-j}\)、\(A=m\theta^d+LB/2\)。
对整数 \(q\ge1\)，令 \(p_j\) 为距 \(q\alpha_j\) 最近的整数，并设
\(\eta=\max_j|q\alpha_j-p_j|\le1/2\)。构造整系数多项式

\[
P(t)=q t^d+\sum_{j=1}^d L(q-p_j)t^{d-j}.
\]

多项式 \(t^m-2\) 由素数 \(2\) 的 Eisenstein 判据不可约，\(P\) 非零且次数 \(d<m\)。所以其在 \(t^m-2\) 的各根均非零，这些取值的乘积是非零整数，等于首一多项式 \(t^m-2\) 与 \(P\) 的结式。

对任一不同于 \(\theta\) 的根 \(\zeta\)，有
\(\sum_{j=0}^d\theta^j\zeta^{d-j}=0\)。又
\(L(q-p_j)-q\theta^j=L(q\alpha_j-p_j)\)，所有根的模均为 \(\theta\)，故 \(|P(\zeta)|\le LB\eta\)。在实根 \(\theta\) 处，上述幂和等于 \(m\theta^d\)，故 \(|P(\theta)|\le Aq\)。由整值乘积的下界，

\[
1\le Aq(LB\eta)^d,
\qquad
\eta\ge c_0 q^{-1/d},\qquad
c_0=\frac{A^{-1/d}}{LB}.
\tag{7}
\]

若 \(0<u\le\pi/\rho\)，第一通道给出 \(D_\gamma(u)=\rho u\)。若 \(u>\pi/\rho\)，取 \(q\) 为距 \(\rho u/(2\pi)\) 最近的整数，则 \(1\le q\le \rho u/\pi\)。对每个 \(j\)，把 \(\gamma_{j+1}u/(2\pi)\) 舍入至最近整数，并用三角不等式得到 \(\|q\alpha_j\|_{\mathbb R/\mathbb Z}\le (1+\alpha_j)D_\gamma(u)/(2\pi)\le D_\gamma(u)/\pi\)。因此

\[
D_\gamma(u)\ge C u^{-1/d}\quad(u>\pi/\rho),\qquad
C=\pi c_0(\pi/\rho)^{1/d}.
\tag{8}
\]

令 \(c=\min\{1,(C/8)^d,(C/8)^{d/(d+1)}\}\)。若 \(2H<r\le\min\{cM,\Lambda\}\)，则在 \(u\le \pi/\rho\) 的区间内，(1) 两边的差为

\[
(\rho+\nu)(u-2H)+2\bigl[\rho H-\varepsilon-\nu(r-H)\bigr]>0 .
\]

在 \(u>\pi/\rho\) 的区间内，\(r\le cM\) 给出 \(2\varepsilon+2\nu r\le (C/2)r^{-1/d}<D_\gamma(u)\)。由此固定设计达到

\[
r_*\ge \max\{2H,\min\{cM,\Lambda\}\}.
\tag{9}
\]

当两项噪声均为零时，(8) 和低 \(u\) 的精确公式表明任意有限 \(r\) 都可行。对于固定 \(H>0\) 且正噪声趋零，\(\min\{cM,\Lambda\}=cM\) 最终成立。若 \(\nu>0\)，这是因为一旦 \(\varepsilon\le \rho H/2\)，\(\Lambda\ge\rho H/(2\nu)\)，而 \(M\le\nu^{-d/(d+1)}\)。若 \(\nu=0\)，\(\Lambda\) 最终为无穷。联立 (5) 得 (3)，包括两条轴。

## 大误差容限下的下界

设 \(H\ge1\)，且两项噪声至少一项为正。令

\[
M_H=\min\{H\varepsilon^{-d},H^{1/(d+1)}\nu^{-d/(d+1)}\},
\qquad
c_H=\bigl(\min\{1/24,(\rho-1)/6\}\bigr)^d.
\]

只需处理 \(r=c_H M_H>2H\) 的情况。令 \(\tau=2\varepsilon+2\nu r>0\)。由 \(r\) 的取法，

\[
\tau(r/H)^{1/d}\le
2c_H^{1/d}+2c_H^{(d+1)/d}\le4c_H^{1/d}.
\]

于是 \(0<3\tau\le 1/2\)。设计 \(\gamma_1=1\)，\(\gamma_{j+1}=1+w_j\)，其中
\(w_1=3\tau/(2H)\)、\(w_{j+1}=3\tau w_j\)。由 \(H\ge1\) 和 \(\tau\le4c_H^{1/d}\)，有 \(w_1\le6c_H^{1/d}\le\rho-1\)，故设计在规定范围内。

当 \(u\in[3\tau/w_j,1/w_j]\)，第 \(j+1\) 个通道与第一通道的理想相位差随 \(u\) 介于 \(3\tau\) 和 \(1\) 弧度之间。圆周三角不等式给出 \(2D_\gamma(u)\ge d_{2\pi}(w_j u,0)\ge3\tau\)，故 (1) 成立。上述区间首尾相接，合并为

\[
\left[2H,\frac{2H}{(3\tau)^d}\right].
\]

由 \(3\tau(r/H)^{1/d}\le12c_H^{1/d}\le1/2\)，其右端超过 \(r\)。所以 \(r_*\ge\max\{2H,c_HM_H\}\)。联立 (5) 得 (2) 的大 \(H\) 下界及相应标度。

大 \(H\) 分支允许设计随 \(H\) 和噪声改变。若要求在任意 \(H,\varepsilon\) 上使用一个波数设计和统一的比较常数，纯相位噪声轴已给出限制。固定 \(\gamma\) 和 \(\varepsilon>0\)，相位轨道 \(F(t)=(\gamma_j t\bmod 2\pi)_{j=1}^m\) 的闭包为紧集。用有限个轨道点 \(F(t_i)\) 组成半径 \(2\varepsilon\) 的开球覆盖，度量取各通道圆周距离的最大值。令 \(L_0=\max_i|t_i|\)。对每个 \(H\)，点 \(F(2H+L_0+1)\) 落入某个开球，故存在

\[
u=2H+L_0+1-t_i\in[2H+1,2H+2L_0+1],\qquad
D_\gamma(u)<2\varepsilon.
\]

由 (1)，该固定设计的可行范围上确界介于 \(2H\) 和 \(2H+2L_0+1\) 之间。对每个固定 \(\varepsilon>0\)，范围除以 \(H\) 当 \(H\to\infty\) 时趋于 \(2\)。与 (2) 中优化后的大 \(H\) 下界联立，令 \(\varepsilon\downarrow0\) 可知两者的统一比较常数无法独立于噪声。

## 单通道

若 \(m=1\)，对每个设计，\(2H\) 之后的第一个完整周期点离 \(2H\) 至多 \(2\pi\)。该点不满足 (1)，故 \(2H\le r_*\le 2H+2\pi\)。固定 \(H>0\) 时这给出常数阶测程。对于 \(H=0\)，只要有正噪声，(4) 给出 \(r_*=0\)。两项噪声均为零且 \(H=0\) 时，用 \(\gamma_1=1\) 可达任意 \(r<2\pi\)，所以 \(r_*=2\pi\)。

## 符号核验

符号运算使用 Wolfram Language 15.0.1。可从项目目录运行以下命令。

~~~powershell
& 'C:/Program Files/Wolfram Research/WolframScript/wolframscript.exe' -file 'experiments/scaling_check.wl'
~~~

脚本核验了局部间隙的因式分解、任意整数 \(d\ge1\) 的共轭幂和恒等式、两轴的正数幂反解、频差区间衔接及归一化，以及有局部上限时的尺度比较，输出均为 \(\mathtt{True}\)。另对 \(m=2,\ldots,8\) 逐一以精确整数算术计算了结式样本。鸽巢原理、不可约性、任意 \(q\) 的整值乘积下界及判据 (1) 的证明见上文。
