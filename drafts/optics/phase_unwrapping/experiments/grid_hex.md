# 三波长纯校准误差的渐近常数界

取连续选频 $k_j\in[a,b]$，$0<a<b$，通道 $j=0,1,2$，相位观测为 $y_j=(k_j+u_j)x\bmod 2\pi$，$x\in[0,R]$，$|u_j|\le\delta$，各通道误差可独立取值。设绝对估计误差半径 $0<h<\pi/b$，令 $H=2h$。位置差 $s\in(H,R]$ 造成混叠的充要条件为

$$\max_j\|k_js/(2\pi)\|_{\mathbb Z}\le\frac{\delta(2R-s)}{2\pi}.$$

在此模型下，最优量程满足

$$\frac{(2\pi)^3}{8a}\ \le\ \liminf_{\delta\downarrow0}\delta^2R_\star^3\ \le\ \limsup_{\delta\downarrow0}\delta^2R_\star^3\ <\ \frac{(2\pi)^3}{7a}.$$

## 归一化与有限误差

记 $\kappa=k_0$，$\alpha=(k_1,k_2)/\kappa$，$Q=\kappa R/(2\pi)$，$\rho=\delta R/\pi$。考虑三维格

$$\Lambda_{\alpha,Q,\rho}=\left\{\left(\frac{q}{Q},\frac{q\alpha-p}{\rho}\right):q\in\mathbb Z,\ p\in\mathbb Z^2\right\},\qquad
\det\Lambda=\frac1{Q\rho^2}=\frac{(2\pi)^3}{4\kappa\delta^2R^3}.$$

令 $P_\alpha=[-1,1]^2+[-\alpha,\alpha]$，其规范记作 $p_\alpha$。取 $q$ 为参考绕数，令 $\theta=\kappa s/(2\pi)-q$，格点坐标记作 $(t,z)$。混叠条件等价于存在这些整数和 $\theta$ 使

$$\frac{s}{R}=t+\theta/Q,\qquad
\max\{|\theta|/\rho,\|z+\alpha\theta/\rho\|_\infty\}\le 1-\frac{s}{2R},\qquad H<s\le R.$$

因此极限碰撞体为

$$K_\alpha=\{(t,z):|t|\le1,\quad p_\alpha(z)\le1-|t|/2\}.$$

当 $R\asymp\delta^{-2/3}$ 时，$Q\to\infty$、$\rho\to0$。一方面，有限参数的混叠格点落于有界区域内，任意聚点属于极限 $K_{\alpha_\infty}$，因为 $|s/R-t|\le\rho/Q$。混叠格点不能为零，因为 $q=0$ 时 $s\le 2\pi\rho/\kappa<H$。另一方面，若收敛格点的非零极限落在 $K_{\alpha_\infty}$ 的内部，则通过中心对称性取 $q\ge1$。这是可行的，因为 $q=0$ 且 $p\ne0$ 时 $z$ 发散。由内点条件可选固定 $w$ 与 $u$，使

$$\max(|u|,\|z_\infty+\alpha_\infty u\|_\infty)\le w<1-|t_\infty|/2,\qquad |t_\infty|<1.$$

取 $\theta=\rho u$，不等式的严格裕量在有限参数下成立。物理位置差 $s=2\pi(q+\theta)/\kappa$ 最终严格大于 $H$，因为 $H<2\pi/b$ 且 $\theta\to0$，并且 $s<R$ 由纵坐标裕量保证。

## 面积、侧面与严格上界

由平面带状和的面积公式，$|P_\alpha|=4(1+\alpha_1+\alpha_2)$。因此

$$|K_\alpha|=2|P_\alpha|\int_0^1(1-t/2)^2\,dt=\frac{14}3(1+\alpha_1+\alpha_2).$$

若取安全设计序列，使 $\delta^2R^3$ 收敛到一个至少为 $(2\pi)^3/(7a)$ 的常数 $C$，则由一般阶数上界知 $C$ 有限，且归一化后的格行列式有一致的正下界和上界。归一化格的非零向量长度也有一致下界。例如若 $|q/Q|,\|(q\alpha-p)/\rho\|_\infty\le1/4$，经必要的符号翻转可取 $q\ge1$ 并置 $\theta=0$，足以使有限参数发生混叠。对 $q=0,p\ne0$，第二个界在小 $\delta$ 下不能成立。由 Mahler 紧性可提取格收敛子列，同时让三个波数在闭区间内分别收敛到 $k_{j,\infty}$。由有限误差论证，极限格的非零向量避开 $K_{\alpha_\infty}$ 的内部。 [Mahler 1946](https://doi.org/10.1098/rspa.1946.0072)

Minkowski 凸体定理遂要求 $\det\Lambda_\infty\ge |K_{\alpha_\infty}|/8$，等价于

$$C\le\frac{3(2\pi)^3}{7\,(k_{0,\infty}+k_{1,\infty}+k_{2,\infty})}\le \frac{(2\pi)^3}{7a}.$$

等号迫使三个波数的极限均为 $a$，于是 $\alpha_\infty=(1,1)$，$|P|=12$，$|K|=14$，且 $\det\Lambda_\infty=7/4$。此时 $p(z)=\max(|z_1|,|z_2|,|z_1-z_2|)/2$。平面 $t+z_1=2$ 截出的侧面在 $(t,z_2)$ 坐标中有顶点 $(0,0),(1,0),(1,1),(0,2)$，对角线中点不同。等号同时意味着 $K/2$ 的格平移内部互不相交，且积满一个基本域的体积。由于平移族局部有限，补集若非空就含开集并有正体积，故必须构成平移铺砌。该侧面缺少中心对称性，与 Venkov–McMullen 的平移铺砌必要条件矛盾。 [McMullen 1980](https://doi.org/10.1112/S0025579300010007)

## 临界行列式关于波数比的最优方向

记 $\mathfrak d(K)$ 为避开 $K$ 内部的格的行列式下确界。把最大波数选作参考 $\kappa$，则 $\alpha_i=k_i/\kappa\le1$。令 $c_i=(1+\alpha_i)/2$，把立方体内的 $v=(v_0,v_1,v_2)$ 变换成 $v'_0=v_0$、$v'_i=c_iv_i-(1-c_i)v_0$。仍有 $v'\in[-1,1]^3$，且 $v'_i-\alpha_i v'_0=c_i(v_i-v_0)$。因此 $\operatorname{diag}(c_1,c_2)P_{(1,1)}\subset P_\alpha$，同样的横向缩放也给出两个三维碰撞体的包含关系。临界行列式对包含关系单调并按线性变换的行列式缩放，故

$$\kappa\mathfrak d(K_\alpha)\ge\kappa c_1c_2\mathfrak d(K_{(1,1)})\ge\left(a+\frac{(\kappa-a)^2}{4\kappa}\right)\mathfrak d(K_{(1,1)}).$$

这个量与参考通道无关。例如由 $k_0$ 改用 $k_1=\alpha_1k_0$ 时，横向坐标变成 $Cz=(-z_1/\alpha_1,z_2-\alpha_2z_1/\alpha_1)$，其行列式绝对值为 $k_0/k_1$，并将旧横截面映成新横截面。有限尺度的纵向坐标变成 $t-\rho z_1/(\alpha_1Q)$，极限体沿纵向保持原尺度。这说明三个波数都趋近 $a$ 时给出临界行列式上界的最优方向。两种显式构造也选择这一方向。

## 允许格与显式波数构造

令 $M=\begin{pmatrix}2&1\\1&2\end{pmatrix}$。在 $\alpha=(1,1)$ 的极限体中，以下格的行列式是 $25/12$，且非零向量均避开 $K$ 的内部

$$\Lambda_0=\left\{\left(j+\frac{n_1+2n_2}{3},\frac56 M n\right):j\in\mathbb Z,\ n\in\mathbb Z^2\right\}.$$

若 $n=0$，非零格点有 $|t|\ge1$。若 $n\ne0$，$2p(Mn)=\max(|2n_1+n_2|,|n_1+2n_2|,|n_1-n_2|)$ 是正整数。若它至多为 2，则用 $M^{-1}$ 见 $|n_i|\le2$，枚举得恰有 $\pm(1,0),\pm(0,1),\pm(1,-1)$ 六个向量，并均取 2。这六个向量的 $n_1+2n_2$ 模 3 皆非零，故 $|t|\ge1/3$，而 $p(5Mn/6)=5/6\ge1-|t|/2$。其余横截向量满足 $p(5Mn/6)\ge5/4$。

为在光学波数模型中实现该格，取正整数 $\ell$，令

$$B_\ell=\begin{pmatrix}2\ell+1&1-\ell\\-\ell&2\ell-1\end{pmatrix},\quad D_\ell=3\ell^2+\ell-1,\quad r_\ell=(0,\ell),\quad n_0=(1,1)^T.$$

直接计算 $D_\ell=\det B_\ell$、$D_\ell r_\ell B_\ell^{-1}n_0=D_\ell+1$。因此

$$\psi(n)=D_\ell r_\ell B_\ell^{-1}n\pmod{D_\ell}$$

为 $\mathbb Z^2/B_\ell\mathbb Z^2$ 到 $\mathbb Z/D_\ell\mathbb Z$ 的同构。它在 $B_\ell\mathbb Z^2$ 上为零，而 $\psi(n_0)=1$，故满射。两群均有 $D_\ell$ 个元素，故为同构。置 $\kappa=a$，$\alpha=(1,1)^T+B_\ell^{-1}n_0$，此时 $q\alpha-p=B_\ell^{-1}n$ 当且仅当 $q\equiv\psi(n)\pmod{D_\ell}$。于是实际格可写为

$$\Lambda_{\alpha,Q,\rho}=\left\{\left(\frac{D_\ell}{Q}(j+r_\ell B_\ell^{-1}n),\frac{B_\ell^{-1}n}{\rho}\right):j\in\mathbb Z,\ n\in\mathbb Z^2\right\}.$$

固定任意 $\eta\in(0,1)$，对每个 $\delta>0$ 定义参考量程

$$R_0=\left(\frac{3(2\pi)^3}{25a\delta^2}\right)^{1/3},\quad Q_0=aR_0/(2\pi),\quad\rho_0=\delta R_0/\pi.$$

取 $\ell$ 为离 $2/(5\rho_0)$ 最近的正整数。由 $Q_0\rho_0^2=12/25$，有 $D_\ell/Q_0\to1$、$\ell\rho_0\to2/5$，以及

$$r_\ell B_\ell^{-1}\to(1,2)/3,\qquad B_\ell^{-1}/\rho_0\to (5/6)M.$$

因为 $B_\ell^{-1}n_0=D_\ell^{-1}(3\ell-2,3\ell+1)^T$，波数 $a,a\alpha_1,a\alpha_2$ 不同且最终均在 $[a,b]$。取实际量程 $R=(1-\eta)R_0$，使 $Q=(1-\eta)Q_0$、$\rho=(1-\eta)\rho_0$。实际格基收敛至 $(1-\eta)^{-1}\Lambda_0$ 的一组格基。此伸张格的非零向量避开闭凸体 $K$，因为原格非零向量避开 $K$ 内部，且 $K$ 包含原点邻域。有限参数如果出现混叠，格点落于一致有界集。收敛格基的逆有界，故格点的整数系数只能落在有限集合内，并可选固定非零系数的子列。其极限既在伸张格内又在 $K$ 内，矛盾。故该 $R$ 最终安全。先令 $\delta\downarrow0$，再令 $\eta\downarrow0$，得所述下界。该构造适用于连续选频，未在本附录中要求任意固定间距的量化网格保持同一常数。

## 行列式为 2 的改进构造

令 $M'=\begin{pmatrix}3&1\\1&3\end{pmatrix}$，用其构造允许格

$$\Lambda'_0=\left\{\left(j+\frac{n_1+n_2}{2},\frac{1}{2}M'n\right):j\in\mathbb Z,\ n\in\mathbb Z^2\right\},\qquad\det\Lambda'_0=2.$$

非零横截向量若 $p(M'n/2)<1$，其整数表达式 $4p(M'n/2)=\max(|3n_1+n_2|,|n_1+3n_2|,2|n_1-n_2|)$ 至多为 3。用 $(M')^{-1}$ 得 $|n_i|\le 3/2$，枚举恰为 $\pm(1,0)$、$\pm(0,1)$。对于这四个向量，横截规范为 $3/4$ 且 $|t|\ge1/2$。其余横截向量规范达到至少 1，纯纵向的非零向量满足 $|t|\ge1$。因此 $\Lambda'_0$ 的非零向量避开 $K$ 的内部。

取

$$B'_{\ell}=\begin{pmatrix}3\ell+1&-\ell\\-\ell&3\ell-1\end{pmatrix},\quad D'_{\ell}=8\ell^2-1,\quad r'_{\ell}=(\ell,\ell).$$

同样有 $D'_\ell r'_\ell (B'_\ell)^{-1}n_0=D'_\ell+1$ 以及 $(B'_\ell)^{-1}n_0=(4\ell-1,4\ell+1)^T/D'_\ell$。沿用前述循环商同构及 $\alpha=(1,1)^T+(B'_\ell)^{-1}n_0$。这次取 $R_0=[(2\pi)^3/(8a\delta^2)]^{1/3}$，使 $Q_0\rho_0^2=1/2$，并令 $\ell$ 为离 $1/(4\rho_0)$ 最近的正整数。随 $\delta\downarrow0$，$D'_{\ell}/Q_0\to1$、$r'_{\ell}(B'_\ell)^{-1}\to(1/2,1/2)$、$(B'_\ell)^{-1}/\rho_0\to M'/2$。用相同的固定裕量 $R=(1-\eta)R_0$ 即得改进下界。

## Mathematica 核验

本机 WolframScript 15.0.1 实际执行 `grid_hex_verify.wl`。检查覆盖光学尺度与各量程常数、等波数比的六边形规范、面积积分、梯形侧面、两个候选格的行列式、短向量及余数、整矩阵构造等式、格基极限，以及有限正裕量实例的精确区间碰撞检查。运行结果见 `grid_hex_verify.out.txt`。
