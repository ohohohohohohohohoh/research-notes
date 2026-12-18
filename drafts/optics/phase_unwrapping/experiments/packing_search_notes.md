# 纯校准三通道禁体的可行格

以坐标 \(v=(t,z_1,z_2)\in\mathbb R^3\) 写禁体 \(K\) 的规范

\[
g(v)=\max\left\{|t|,\frac{|t|+\max(|z_1|,|z_2|,|z_1-z_2|)}2\right\}.
\]

判定格 \(B\mathbb Z^3\) 可行的条件是 \(g(Bn)\ge1\) 对每个 \(n\in\mathbb Z^3\setminus\{0\}\) 成立。等号允许格向量落在禁体边界。

可行的有理列基为

\[
B=\frac1{30}\begin{pmatrix}
30&17&13\\
-4&43&15\\
4&19&47
\end{pmatrix},\qquad \det B=\frac{6634}{3375}<2.
\]

若 \(Bn\in K\)，则逐坐标有 \(|Bn|\le (1,2,2)^\mathsf{T}\)，从而

\[
|n|\le |B^{-1}|(1,2,2)^\mathsf{T},
\]

矩阵绝对值按元素取。精确结果 \(\lfloor |B^{-1}|(1,2,2)^\mathsf{T}\rfloor=(1,2,2)^\mathsf{T}\) 将检验缩至 74 个非零整数向量。Mathematica 对这 74 个向量取到的最小 \(g(Bn)=1\)。

这个格属于一参数子族

\[
B(p)=\begin{pmatrix}
1&1/2+p&1/2-p\\
-2p&3/2-p&1/2\\
2p&1/2+2p&3/2+p
\end{pmatrix},\qquad
\det B(p)=(2+p)(1-p+4p^2).
\]

Mathematica 用实数域量词消去确认，在 \(0\le p\le1/8\) 整个区间内系数盒 \(|n_i|\le2\) 适用。随后对盒内 124 个非零系数向量分别消去含 \(p\) 的条件 \(g(B(p)n)<1\)，结果均无解。在这个区间上，子族的最小行列式为

\[
\min_{0\le p\le1/8}\det B(p)
=\frac{901-61\sqrt{61}}{216}
=1.965623934118954\ldots,\qquad
p_{\min}=\frac{\sqrt{61}-7}{12}.
\]

因此此禁体的临界行列式以该值为上界。数值搜索从行列式 2 的基开始，通过随机扰动选择各待检格向量的支撑面，再用 SLSQP 最小化行列式。固定随机种子的 1,200 次试验所得最佳值与上述子族最小值吻合至 \(3\times10^{-11}\)。全局最优值仍待证明。

复现文件为 [Mathematica 核验证书](packing_search_verify.wl)、[精确输出](packing_search_verify.txt)、[SciPy 搜索脚本](packing_search_numeric.py)和[搜索输出](packing_search_numeric.txt)。Mathematica 版本为 15.0.1。
