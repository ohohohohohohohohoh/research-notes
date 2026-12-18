# 两个可调标称频率的最优量程渐近式

取固定 \(0<a<b\) 与 \(h>0\)。标称角频率 \(k_1,k_2\in[a,b]\) 可随 \((\varepsilon,\delta)\) 重新选取。距离 \(s,x,R,h\) 同单位，\(k_j,\delta\) 为弧度每单位距离，\(\varepsilon\) 为弧度。取非负 \(\varepsilon,\delta\)，至少一项非零。以 \(R^*(\varepsilon,\delta;h)\) 表示满足下式的所有设计量程的上确界。

\[
\max_j d_{2\pi}(k_js,0)>2\varepsilon+\delta(2R-s),\qquad 2h<s\le R.
\]

定义
\[
M(c)=\begin{cases}
hc/\pi,&c=b,\ hc/\pi\in\mathbb N,\\
\lfloor hc/\pi\rfloor+1,&\text{其余 }c\in[a,b],
\end{cases}
\qquad
H=\sup_{a\le c\le b}\frac{M(c)}c,\qquad C_0=\frac{2\pi^2}{a},
\quad C_1=2\pi^2H.
\]
令 \(R_0,R_1\) 分别为两式的正根。
\[
2\varepsilon R_0+\tfrac32\delta R_0^2=C_0,\qquad
2\varepsilon R_1+2\delta R_1^2=C_1.
\]

则 \(R^*=(1+o(1))\max(R_0,R_1)\)，对非负象限内所有误差趋零方向成立。这里 \(h\) 固定。若 \(h=0\) 且至少一个误差参数为正，任意正量程均有 \(s\downarrow0\) 的局部碰撞。若两个误差均为零，取无理频率比即可使量程无上界。

## 平衡时刻与格点

记 \(S=k_1+k_2\)、\(\theta=k_1/S\)、\(A=2\varepsilon+2\delta R\)、\(Q=SR/(2\pi)\)、\(\lambda=\delta R/A\in[0,1/2]\)。给一组整数相位绕数 \(p,q-p\)，定义
\[
s_q=2\pi q/S,\qquad
f_{q,p}(s)=\max\{|k_1s-2\pi p|,|k_2s-2\pi(q-p)|\}.
\]

两残差在 \(s_q\) 互为相反数，故 \(f_{q,p}(s_q)=2\pi|q\theta-p|\)。从 \(s_q\) 向右移动时，选在平衡点非负的残差，其绝对值至少以 \(a\) 为斜率增长。向左移动时选非正的残差。因此 \(f_{q,p}(s)\ge f_{q,p}(s_q)+a|s-s_q|\)。一旦 \(\delta<a\)，潜在碰撞 \(f_{q,p}(s)\le A-\delta s\) 必须满足
\[
f_{q,p}(s_q)\le A-\delta s_q,\qquad |s-s_q|\le2A/S.
\]
第二个不等式来自两残差求和。若 \(s_q\in(2h,R]\)，第一个不等式反过来已经给出碰撞。

格
\[
\Lambda=\left\{\left(q/Q,\frac{2\pi}{A}(q\theta-p)\right):q,p\in\mathbb Z\right\},
\qquad \Delta=\det\Lambda=\frac{4\pi^2}{SRA}
\]
与关于原点对称的闭凸体 \(K_\lambda=\{(t,y):|t|\le1,\ |y|\le1-\lambda|t|\}\) 描述平衡时刻的碰撞。凸体面积为 \(4(1-\lambda/2)\)。第一坐标为正且物理时间超过 \(2h\) 的部分必须避开。

## 上界

先给出粗界以控制渐近序列。取 \(T=2\pi j/k_2\in(2h,2h+2\pi/a]\)，其中 \(j\) 为正整数。把 \(0,T,\ldots,\lfloor R/T\rfloor T\) 的第一通道相位排在圆上，取最短相邻弧对应的两点之差，得某 \(1\le q\le\lfloor R/T\rfloor\) 的第一通道相位距离不超过 \(2\pi/(\lfloor R/T\rfloor+1)\)。该点第二通道相位距离为零，阈值至少为 \(2\varepsilon+\delta R\)，故可行性给出 \(R(2\varepsilon+\delta R)=O(1)\)。特别地，凡 \(R\to\infty\) 的可行序列均有 \(A=O(1/R)\)。

沿子序列令 \(S,\lambda,\Delta\) 各有极限 \(S_*,\lambda_*,\Delta_*\)，并假定 \(RA\) 的极限正且有限。如果 \(\Delta_*\ge1-\lambda_*/2\)，便有普通分支的极限上界
\[
\lim RA(1-\lambda/2) \le 4\pi^2/S_*\le C_0.
\]

否则缩小 \(K_{\lambda_*}\) 一个固定比例，使其面积仍严格大于 \(4\Delta_*\)。由 Minkowski 凸体定理，每个足够靠后的 \(\Lambda\) 在该缩小体内均有非零格点，因而这些格点对当前 \(K_\lambda\) 的边界也有统一裕量。其整数 \(q\neq0\)，因为 \(q=0\) 的非零格向量第二坐标绝对值至少为 \(2\pi/A\to\infty\)。改取正号后，\(q>0\)。若 \(s_q>2h\)，此格点就给出碰撞，所以 \(q\) 必须有界，\(p\) 随之有界。取子序列固定整数对并约去公因子，其对应的原始整数对记作 \((d,p_0)\)，格向量记作 \(v\to(0,y)\)，其中 \(|y|<1\)。由 \(A\to0\)，极限频率满足
\[
(k_1^*,k_2^*)=c_*(p_0,d-p_0),\qquad c_*:=S_*/d>0,\qquad 1\le p_0\le d-1.
\]

取第一个极限时刻严格超过截止 \(2h\) 的倍数 \(m=\lfloor hc_*/\pi\rfloor+1\)，其时刻趋于 \(2\pi m/c_*\)，故可行性给出 \(m|y|\ge1\)。若 \(c_*=b\) 且 \(hb/\pi=r\in\mathbb N\)，则必有 \(p_0=d-p_0=1\) 和 \(S_* =2b\)。第 \(r\) 个平衡时刻对每个设计都满足 \(s_{rd}\ge2h\)。若 \(r|y|<1\)，在此时刻以严格裕量满足碰撞不等式。时刻等于 \(2h\) 时由连续性可向右移动一点。于是这一特例可取 \(m=r\)。

原始性允许用 Bézout 恒等式将 \(v\) 扩成格基 \((v,w)\)。把 \(w\) 加上适当的 \(v\) 的整数倍，使 \(|w_y|\le|v_y|/2\)。行列式公式给 \(|w_x|\to\Delta_*/|y|\)。如果这一极限小于 \(1\)，则改取正号后 \(w_x\) 远离 \(0,1\)，同时 \(|w_y|\) 极限上界小于 \(1/2\)，于是 \(w\) 给出长时间的碰撞。故 \(\Delta_*\ge|y|\ge1/m\)，进而
\[
\lim RA \le \frac{4\pi^2m}{S_*}\le C_1.
\]
最后一个不等式可逐个极限频率说明。若 \(c_*\ge a\)，同基频的等频极限对 \((c_*,c_*)\) 有总频率 \(2c_*\le S_*\)，可选同一 \(m=M(c_*)\)。若 \(c_*<a\)，等频对 \((a,a)\) 有总频率 \(2a\le S_*\) 且 \(M(a)\ge m\)。

若有一列设计可行且 \(R\ge(1+\rho)\max(R_0,R_1)\)，其中 \(\rho>0\) 固定，则两个正根对应的左侧分别至少为 \((1+\rho)C_0\) 和 \((1+\rho)C_1\)。由于 \(\max(R_0,R_1)\to\infty\)，粗界和后一个下界使 \(RA\) 沿适当子序列收敛到正有限值，与两种可能的极限上界均矛盾。

## 两个可构造的下界

**普通分支。** 对固定 \(\rho\in(0,1)\)，取 \(R=(1-\rho)R_0\) 并使 \(S\to2a\)，留出比 \(1/R\) 更宽的带边余量。由 \(RA(1-\lambda/2)\le(1-\rho)C_0\)，沿任意收敛子序列有 \(\Delta_*>1-\lambda_*/2\)。选略大于 \(1\) 的 \(X\)，使 \(2\Delta_*/X>1\) 且 \(\Delta_*/X>1-\lambda_*X/2\)。取 \(N\in4\mathbb N\) 满足 \(N/Q\to X\)，置 \(\theta=1/2+1/N\)。

若有碰撞，平衡时刻必有 \(1\le q\le Q+O(A)\)，因为 \(2h>0\)。偶数 \(q\) 有 \(d(q\theta,\mathbb Z)=d(q/N,\mathbb Z)\ge2/N\)，因为 \(N-Q\) 具有 \(Q\) 的量级。其归一化相位误差下界趋于 \(2\Delta_*/X>1\)。奇数 \(q\) 的潜在碰撞只可能在 \(q=N/2+O(1)\)，因为 \(AN=O(1)\)。\(N/2\) 为偶数，所以相位距离至少 \(1/N\)。其归一化误差下界趋于 \(\Delta_*/X\)，阈值趋于 \(1-\lambda_*X/2\)。两类均无碰撞。对每个极限方向选择 \(X\)，以反证取子序列，即得充分小误差下的统一下界。

**短周期分支。** 取实现 \(H\) 的 \(c\in[a,b]\)，令 \(M=M(c)\)，\(R=(1-\rho)R_1\)。近等频取平均频率 \(c_R\to c\)，\(S=2c_R\)。由 \(RA\le(1-\rho)C_1\)，有 \(\liminf\Delta\ge1/((1-\rho)M)\)。选固定 \(\eta\) 使 \(1/M<\eta<\liminf\Delta\)，置 \(\theta=1/2+\eta A/(4\pi)\)。若 \(c<b\)，将 \(c_R\) 相对 \(c\) 上移足够大的 \(O(A)\) 量，使所有 \(1\le j<M\) 的平衡时刻 \(2\pi j/c_R\) 都早于 \(2h-2A/S\)，并使两个标称频率都在带内。若 \(c=b\)，按 \(M(b)\) 定义所有 \(j<M\) 的时刻原本就与截止有严格时间差，可将 \(c_R\) 下移 \(O(A)\) 以容纳频率分裂。

对 \(1\le q\le Q+O(A)\)，有 \(q(\theta-1/2)\le \eta/(2\Delta)+o(1)<1/2\)，并且右端与 \(1/2\) 有固定间隙。于是奇数 \(q\) 与整数的距离有正下界，无法碰撞。偶数 \(q=2j\) 的归一化距离为 \(j\eta\)，真正可能超出截止的偶数只剩 \(j\ge M\)，其归一化距离大于 \(1\)。

## 交叉与端点

令 \(n=\lfloor ha/\pi\rfloor\)。\(H\) 是 \((n+1)/a\) 与 \((n+2)h/(\pi(n+1))\) 的最大值，第二项只在 \(\pi(n+1)/h<b\) 时使用。\(M(c)/c\) 在每个分支内递减，在后续跳点 \(c=\pi j/h\) 取值 \((j+1)h/(\pi j)\)，又随 \(j\) 递减。故 \(H\) 总可达到。

令 \(\kappa=aH\ge1\)。当 \(1<\kappa<4/3\) 且 \(\varepsilon>0\) 时，交叉在
\[
\frac{C_0\delta}{\varepsilon^2}=\frac{8(\kappa-1)}{(4-3\kappa)^2}.
\]
左侧低于临界时 \(R_1>R_0\)，高于临界时 \(R_0>R_1\)。在 \(R_0\) 处记 \(u=\delta R_0^2/C_0\)，则短周期分支的左侧是 \(C_0(1+u/2)\)，而 \(C_0\delta/\varepsilon^2=4u/(1-3u/2)^2\) 随 \(u\in[0,2/3)\) 递增。若 \(\kappa=1\)，相位噪声轴上两式相同，其余普通分支更大。若 \(\kappa\ge4/3\)，短周期分支至少与普通分支一样大，两者仅在 \(\kappa=4/3,\varepsilon=0\) 时相同。

纯相位时 \(R^*\sim\pi^2H/\varepsilon\)，纯校准时 \(R^*\sim\pi\sqrt{\max(4/(3a),H)/\delta}\)。

## 验证与参考

本机 WolframScript 15.0.1 执行了 sharp_verify.wl。平衡残差、归一化行列式、凸体面积、斜边不等式、两个构造的相位残差、交叉比、单调性和二次根均通过精确符号检查。脚本还对三个有限例子的全部相关整数区间作了精确枚举，分别确认普通构造越过短周期分支界、短周期构造越过普通分支界，以及带上端的截止点仍会向右产生碰撞。极限推理和构造证明见正文。

格点存在性使用 Minkowski 第一定理。[MIT 18.225 讲义 §7.9.7](https://live.ocw.mit.edu/courses/18-225-graph-theory-and-additive-combinatorics-fall-2023/mit18_225_f23_lec22-25.pdf)

