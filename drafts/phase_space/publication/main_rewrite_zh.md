# 相干态附近 Wigner 负性的普适标度律与奇异极限

> 本文为重写版 PRL 文稿 [main_rewrite.tex](main_rewrite.tex)（[main_rewrite.pdf](main_rewrite.pdf)）的完整中文对应稿，结构、公式、图表与引用编号与英文新稿逐段一致，便于中文审阅与讨论。

**作者：** 内部审阅稿（作者名单与单位待人类作者确认）

---

## 摘要

当玻色量子态的外差分布逼近相干态的熵极小值时，它最多还能携带多少 Wigner 负性？我们证明：对任意固定有限模式数，两倍 Wigner 负体积与半阶 Husimi 缺陷（上限为 $\delta\to 0$）之比的上确界趋于普适常数 $2/\pi$，且对纯态与混合态均成立。在单模情形下，主导阶 Wigner 负性必须退居平方相空间半径 $\ln(1/\delta)$ 之外的远区干涉中：因此，真空光学损耗（透射率 $\eta\to 1$）会沿联合标度 $(1-\eta)\ln(1/\delta)\to\lambda$ 将纯输入极限指数压制为 $(2/\pi)e^{-\lambda}$；而中心化 Fock 截断只要低于 $\ln(1/\delta)$，就会彻底抹去主导阶效率。

---

## 引言（Introduction）

Wigner 准概率分布的负性是划分经典光场与量子光场的一道清晰操作界线。若一个连续变量量子线路的初态、演化操作与测量响应函数均具备可高效采样的非负 Wigner 表示，则该线路可被经典高效模拟 [1]；负相空间体积也是光学资源理论中的单调量 [2–4]；而在两个及以上模式的完整正交分量测量情景中，可积 Wigner 函数的非负性与非上下文性严格等价 [5]。相干态则处于经典一端的极致：它们的 Wigner 函数是正的高斯分布——对单模纯态而言，这由 Hudson 定理严格刻画 [6]——同时，其理想外差探测（Husimi $Q$）分布使 Wehrl 熵及广义 Rényi 熵同时达到极小值 [7, 8]。

这种鲜明对照引出一个清晰的定量问题：如果一个玻色量子态的外差分布仅比相干态的熵极小值略微展宽，它最多还能提供多少负 Wigner 体积？用半阶 Rényi Husimi 熵超越极小值的指数化增量（即 Husimi 缺陷 $\mathcal{D}$）来衡量相空间展宽，用两倍负体积（$\mathcal{N}$）来衡量 Wigner 负性，Gagatsos 近期提出了全局不等式猜想 $\mathcal{N}\le\mathcal{D}$（直观含义为“Wigner 负性消耗相空间面积”），证明了带额外因子 $2$ 的弱全局界，指出在真空态旁叠加远区弱相干卫星包可产生线性标度，并提出问题：相干态是否局部极大化比值 $(1+\mathcal{N})/(1+\mathcal{D})$ [9]？要回答这一局部问题，必须对任意高光子数、混合态与多模纠缠给出一致控制：定量 Wehrl 稳定性虽可约束态到相干流形的距离 [10]，却无法直接控制正负交错的 Wigner 积分。

本文对任意固定有限模式数下的全部纯态与混合态解决了这一局部问题，并揭示了一个同时支配理想效率、光学损耗与 Fock 空间截断的统一相空间机制。在相干态附近，局域低光子微扰会被正的真空主峰完全淹没；主导阶 Wigner 负性只能源于被推至对数壁垒——平方相空间半径 $\ln(1/\delta)$（$\delta$ 为缺陷上限）——之外的微弱量子干涉。由这一共同几何机制直接导出三条尖锐规律：(i) 无损极限下的普适效率上确界为 $2/\pi$；(ii) 在单模情形下，真空损耗（透射率 $\eta\to 1$）沿非对易奇异极限 $(1-\eta)\ln(1/\delta)\to\lambda$ 将远区干涉条纹指数衰减，同时使所有损耗输出在严格超过半透射的区间内全局满足 $\mathcal{N}\le\mathcal{D}$；(iii) 中心化 Fock 截断只要低于 $\ln(1/\delta)$ 就会抹去主导阶效率。这些规律不仅为单资源预报式态制备给出成功率上限，也揭示了玻色数值模拟中的一类隐蔽截断陷阱。

---

## 观测量与物理设定（Observables and physical setting）

考虑 $s\ge 1$ 个玻色模式（取 $\hbar=1$），正则正交分量为 $(x_j,p_j)$，无量纲相干振幅为 $\alpha_j=(x_j+ip_j)/\sqrt{2}$，相空间测度为 $\mathrm{d}\mu(\alpha)=\pi^{-s}\mathrm{d}^{2s}\alpha$。对迹一密度算符 $\rho$，理想外差探测（Husimi $Q$）概率密度为 $q_\rho(\alpha)=\langle\alpha|\rho|\alpha\rangle\ge 0$，Wigner 密度为 $W_\rho(\alpha)=2^s\operatorname{Tr}(\rho\Pi_\alpha)$，其中 $\Pi_\alpha$ 是位移至 $\alpha$ 处的总光子数宇称算符 [11]。在重标度坐标 $z=2\bar\alpha$（单模写作 $z=X+iY$）下，真空 Wigner 测度 $W_{|0\rangle}(\alpha)\,\mathrm{d}\mu(\alpha)$ 化为标准高斯测度 $\mathrm{d}\gamma_s(z)=(2\pi)^{-s}e^{-|z|^2/2}\,\mathrm{d}^{2s}z$。

我们用如下两量分别刻画 Husimi 熵超越量与 Wigner 负性 [12]：

$$\begin{aligned}
\mathcal{D}(\rho) &= \left(2^{-s}\int \sqrt{q_\rho}\,\mathrm{d}\mu\right)^2 - 1, \\
\mathcal{N}(\rho) &= \int |W_\rho|\,\mathrm{d}\mu - 1 = 2\int W_\rho^-\,\mathrm{d}\mu.
\end{aligned} \tag{1}$$

全文均采用自然对数。由于半阶 Rényi 熵 $h_{1/2}(q_\rho)=2\ln\int\sqrt{q_\rho}\,\mathrm{d}\mu$ 在相干态处取极小值 $2s\ln 2$，故 $\ln[1+\mathcal{D}(\rho)]=h_{1/2}(q_\rho)-2s\ln 2\ge 0$ 即为外差熵超额，从而 $\mathcal{D}(\rho)$ 直接度量了 $q_\rho$ 相对于相干态的有效相空间面积相对增量。$\mathcal{D}$ 与 $\mathcal{N}$ 均具有相空间位移不变性，且在相干态处为零。尤为关键的是，本文不作任何有限能量或光子数截断假设：只要 $\mathcal{D}(\rho)$ 有限，即使密度矩阵具有无穷秩，也足以保证 $W_\rho\in L^1(\mathrm{d}\mu)$ 且 $\int W_\rho\,\mathrm{d}\mu=1$（引理 S1 [13]）。下文所有比值 $\mathcal{N}/\mathcal{D}$ 均在严格正的有限缺陷处取值。

---

## 结果 I：无损相干边界的普适 $2/\pi$ 极限（Result I: Lossless $2/\pi$ boundary）

先通过真空态的两种微弱微扰建立物理直觉（见图 1）。若仅施加局域低光子微扰，例如 $\propto|0\rangle-\varepsilon|2\rangle$，它只会轻微压低中心高斯峰，在绘图的中心窗口内 $W$ 仍保持严格为正 [图 1(a)]。要获得主导阶 Wigner 负性，则需在远距位移 $a\gg 1$ 处叠加一个极微弱的实振幅相干卫星包（振幅 $t>0$），构成不等幅猫态 $\propto|0\rangle+t|a\rangle$ [图 1(b)]。在 $z=X+iY$ 坐标下，真空对角峰（$X=0$）与卫星对角峰（$X=2a$）的峰值标度分别为 $1$ 和 $t^2$，而两者在中点（$X=a$）形成的量子干涉包络却与 $t$ 呈线性关系（峰值 $2t$），并叠加上高频振荡条纹 $\cos(aY)$ [图 1(c)]。当 $a$ 很大时，两支外差分布彼此分离，使 $\mathcal{D}\approx 2t$；与此同时，中点条纹负半周的相位平均为 $\langle[-\cos\theta]_+\rangle=1/\pi$（绝对值平均 $\langle|\cos\theta|\rangle=2/\pi$），给出 $\mathcal{N}\approx(4/\pi)t$。先令 $a\to\infty$ 再令 $t\downarrow 0$，即得转换效率 $\mathcal{N}/\mathcal{D}\to 2/\pi$。

> **图 1 说明：** 重标度坐标 $z=X+iY=2\bar\alpha$ 下的局域微扰与远区干涉对比（密度按 $\mathrm{d}X\,\mathrm{d}Y$ 计为 $2\pi W$，真空峰值为 $1$）。(a) $Y=0$ 截面对比真空 $|0\rangle$ 与 $\propto|0\rangle-\varepsilon|2\rangle$（$\varepsilon=0.06$），后者在所绘中心窗口内严格为正。(b) $\propto|0\rangle+t|a\rangle$（$a=5.2,t=0.035$）的有符号 Wigner 分布；真空、中点干涉包络与卫星对角峰的峰值比为 $1:2t:t^2=1:0.070:0.001225$。(c) 中点截面（$X=a$），阴影标出负干涉条纹。

我们的第一项主要结果证明：在相干态流形附近，无穷维 Hilbert 空间中的任何态——无论光子数多高、如何纠缠或混合——都无法超越这一简单远区干涉的效率。记 $B_s(\delta)$ 与 $B_s^{\rm all}(\delta)$ 分别为所有满足 $0<\mathcal{D}(\rho)\le\delta$ 的 $s$ 模纯态及全体迹一态上 $\mathcal{N}(\rho)/\mathcal{D}(\rho)$ 的上确界。对每个固定的有限模式数 $s\ge 1$ 及充分小的 $\delta$，定理 S1 与推论 S4 [13] 给出：

$$\begin{aligned}
\frac{2}{\pi} \le B_s(\delta) &\le \frac{2}{\pi} + \frac{K_s}{\ln(1/\delta)}, \\
\lim_{\delta\downarrow 0} B_s^{\rm all}(\delta) &= \frac{2}{\pi}.
\end{aligned} \tag{2}$$

其中常数 $K_s$ 与允许邻域半径均可依赖于 $s$（不宣称对 $s\to\infty$ 一致），且显式对数收敛率系对纯态证明。由于 $2/\pi\approx 0.637<1$，在相干流形充分小的穿孔缺陷邻域内所有态均严格满足 $\mathcal{N}<\mathcal{D}$，从而证明相干态在固定 $s$ 下严格局部极大化 $(1+\mathcal{N})/(1+\mathcal{D})$。与之对比，单光子态即已达到 $\mathcal{N}/\mathcal{D}=(4e^{-1/2}-2)/(\pi/2-1)\approx 0.747>2/\pi$（推论 S1），说明 $2/\pi$ 严格属于局部边界斜率，而任意有限缺陷下的全局无损猜想 $\mathcal{N}\le\mathcal{D}$ 仍保持开放。

纠缠态与严格混合态同样可以饱和 $2/\pi$ 上界。在 $s$ 个独立模式坐标轴上放置弱相干卫星包 $\propto|0\rangle+t\sum_{j=1}^s|a e_j\rangle$，可直接由其显式分支看出该纯态对任意非平凡模式二分均具有 Schmidt 秩 $2$（不同于基于阈值化 Wigner 切片的多体纠缠判据 [14]），且同样趋近 $2/\pi$。类似地，将单模弱卫星猫态（其余模式直积真空）与真空以概率 $t^4$ 混合，仅使 $\mathcal{D}$ 改变 $O(t^2)$、$\mathcal{N}$ 改变 $O(t^4)$，从而给出达到同一极限的秩 $2$ 严格混合态见证。尤为重要的是，下文将证明：在单模情形下，负的线性真空干涉在缺陷上限 $\delta$ 下**只能**出现在平方半径 $u=|z|^2/2\gtrsim\ln(1/\delta)$ 之外——正是这一被迫退居远区的几何壁垒，使相干态附近的负性对光学损耗和光子截断极为敏感。

---

## 结果 II：光学损耗、奇异极限与超越半透射的全局界（Result II: Optical loss and singular limits）

将单模光场与真空在功率透射率为 $\eta\in[0,1]$ 的分束器上耦合，即得纯损耗通道 $\mathcal{L}_\eta$ [15]。由于损耗会把位于 $u\gtrsim\ln(1/\delta)$ 处的远距分支与环境纠缠，从而将其相干性按 $\sim e^{-(1-\eta)u}$ 衰减，相干边界行为会随“在何处测量缺陷”而显著分化。

首先考虑**输入缺陷协议**：令 $B_{\rm in}(\delta,\eta)=\sup\{\mathcal{N}(\mathcal{L}_\eta\rho)/\mathcal{D}(\rho)\}$，上确界取遍满足 $0<\mathcal{D}(\rho)\le\delta$ 的单模纯输入态。对任意固定的 $0\le\eta<1$，远区条纹的指数衰减会迫使 $B_{\rm in}(\delta,\eta)\to 0$（$\delta\downarrow 0$）。反之，若先固定 $\delta>0$ 再令 $\eta\uparrow 1$，则对每个允许输入态，$\mathcal{L}_\eta$ 在 Wigner $L^1$ 范数下均趋于恒等通道；结合近极大态测试与 $L^1$ 收缩性可得 $\lim_{\eta\uparrow 1}B_{\rm in}(\delta,\eta)=B_1(\delta)$，进而随 $\delta\downarrow 0$ 趋于 $2/\pi$。因此，两种累次极限互不对易（$0$ 与 $2/\pi$）。欲消解这一奇异性，必须沿对数联合标度 $(1-\eta)\ln(1/\delta)\to\lambda\in[0,\infty]$ 同时取 $\eta\uparrow 1$ 与 $\delta\downarrow 0$，由此得到精确的指数交叉律（定理 S2 [13]）：

$$B_{\rm in}(\delta,\eta)\longrightarrow \frac{2}{\pi}e^{-\lambda},\qquad e^{-\infty}:=0. \tag{3}$$

两类显式态族只需把干涉恰好放在径向壁垒外侧即可渐近饱和式 (3)。其一是图 2 中的不等幅猫态：取 $t=e^{-L}=\delta/3$（保证落入缺陷约束域）与 $a^2/2=L+L^{3/4}$，其环境重叠为 $e^{-(1-\eta)a^2/2}\to e^{-\lambda}$；对有限 $\lambda$，输出中点处对角背景与干涉包络之比依高斯概率趋零、折叠相位趋于均匀分布，给出 $\mathcal{N}(\mathcal{L}_\eta\rho)\sim(4/\pi)te^{-\lambda}$ 与 $\mathcal{D}(\rho)\sim 2t$（$\lambda=\infty$ 时仅凭环境重叠即可得零；推论 S3）。其二是二能级真空–Fock 叠加态 $\propto|0\rangle+t\,2^{-k}\sqrt{\binom{2k}{k}}|2k\rangle$（$k=\lceil L+L^{3/4}\rceil$），其相干衰减恰好为 $\eta^k\to e^{-\lambda}$。图 2(a) 验证了 $L$ 从 $16$ 增至 $1024$ 时各曲线向 $e^{-\lambda}$ 的收敛；图 2(b) 则在实验已报道的猫态振幅标度下 [16] 展示了个体态随透射率的衰减（图 2 中全部数据点均为个体态的数值计算结果）。值得注意的是，在有损情形（$\lambda>0$）下，若把猫态放得更远（$a^2/2=\kappa L,\ \kappa>1$）会招致额外衰减 $(2/\pi)e^{-\kappa\lambda}$；但在无损情形（$\eta=1$）下并不存在半径上界惩罚，因此即使是最优序列（例如 $a^2/2=L^2$）也可以把负体积推到任意更远处（$u/L^2\to 1$）而仍达到 $2/\pi$（补充材料 S4 节 [13]）。

> **图 2 说明：** 纯不等幅猫态 $\propto|0\rangle+e^{-L}|a\rangle$（$a^2/2=L+L^{3/4}$）的输入缺陷损耗交叉。(a) 归一化效率 $\pi\mathcal{N}(\mathcal{L}_\eta\rho)/(2\mathcal{D}_{\rm in})$ 对 $\lambda=(1-\eta)\ln(1/\mathcal{D}_{\rm in})$ 与理论极限 $e^{-\lambda}$（虚线）的对比；有限 $L$ 曲线在大 $\lambda$ 处的滞后源于 $L^{3/4}$ 余量带来的 $\exp(-\lambda L^{-1/4})$ 因子。(b) 对应已报道猫态振幅 $a/2=1.32,1.76$ [16]（$\mathcal{D}_{\rm in}=0.1683,0.03831$）的线性透射率扫描。最大积分误差包络半径分别为 (a) $6.8\times 10^{-6}$ 与 (b) $0.0074$（S4 节 [13]）。

其次考虑**输出缺陷协议**：记 $B_{\rm out}(\delta,\eta)=\sup\{\mathcal{N}(\sigma)/\mathcal{D}(\sigma)\}$，取遍任意（允许混合的）迹一输入经损耗后的输出态 $\sigma=\mathcal{L}_\eta\rho$ 且满足 $0<\mathcal{D}(\sigma)\le\delta$。对任意固定的 $1/2<\eta<1$ 及充分小的 $d=\mathcal{D}(\sigma)>0$，定理 S3 给出超线性压制 $\mathcal{N}(\sigma)\le C_\eta d^{1+a_\eta}$，其中 $a_\eta=\min\{1/16,(1-\eta)/[2(1+\eta)]\}$（常数与邻域依赖 $\eta$），故 $B_{\rm out}(\delta,\eta)\to 0$。当 $\eta\le 1/2$ 时，所有输出态的 Wigner 函数均非负，且有 $W_{\mathcal{L}_{1/2}\rho}(\alpha)=2q_\rho(\sqrt{2}\alpha)\ge 0$ [17–19]（$\eta=0$ 时输出恒为真空）。尽管 $\eta=1/2$ 是精确的普适正性阈值——对任意 $\eta>1/2$，输入 $\propto|0\rangle+\varepsilon|1\rangle$ 仍保留负 Wigner 区域——但 Gagatsos 全局不等式却能严格跨越这一阈值。利用通道分解 $\mathcal{L}_\eta=\mathcal{L}_{3/4}\circ\mathcal{L}_{4\eta/3}$（$0<\eta\le 3/4$），由定理 S3（取 $\eta=3/4$）得到一致局部界 $\mathcal{N}/\mathcal{D}\le C_*\mathcal{D}^{1/16}$；再与全局范数界 $\|W_{\mathcal{L}_\eta\rho}\|_1\le\eta/(1-\eta)$ 结合，即可证明存在阈值 $\eta_0>1/2$，使得 $0\le\eta\le\eta_0$ 上的全部输出态均全局满足 $\mathcal{N}(\sigma)\le\mathcal{D}(\sigma)$，且有限缺陷处取等当且仅当 $\sigma$ 为相干态（推论 S2）。输出缺陷协议在 $\eta\uparrow 1$ 时的联合标度交叉律仍属开放问题。

---

## 结果 III：中心化 Fock 截断的对数阈值（Result III: Centered Fock cutoff）

若在固定的实验室原点做光子数截断，会人为惩罚平凡的相空间位移。为剥离位移、刻画内禀非高斯复杂度 [20]，我们对无损单模纯态先将其 Husimi 分布 $q_\rho$ 的一个全局极大值点平移至原点，再限制中心化后的态只含不超过 $M$ 个光子。记 $B^{[M]}(\delta)$ 为此类中心化纯态在 $0<\mathcal{D}(\rho)\le\delta$ 上 $\mathcal{N}/\mathcal{D}$ 的上确界（集合为空时记为零，如 $M\le 1$）。记 $L_\delta=\ln(1/\delta)$，定理 S4 [13] 将渐近行为划分为三个区域（图 3）：

1. **次临界塌缩（$\limsup M/L_\delta<1$）：** $B^{[M]}(\delta)\to 0$，因为次数不超过 $M$ 的中心化态无法将足够振幅送达 $u\gtrsim L_\delta$ 之外；
2. **中间过渡区（$M/L_\delta\to c\in(1,2)$）：** 显式真空–Fock 态给出解析下界
   $$\liminf_{\delta\downarrow 0} B^{[M]}(\delta) \ge \frac{2^{2/c}}{\mathrm{B}(1/2,\,1-1/c)}, \tag{4}$$
   其中 $\mathrm{B}$ 为欧拉 Beta 函数；
3. **完全恢复区（$\liminf M/L_\delta\ge 2$）：** $B^{[M]}(\delta)\to 2/\pi$。

图 3 在渐近区域示意图上叠加了 34 个经严格误差包络计算的有限缺陷中心化单项式 $h(z)=(z/\sqrt{2U})^{2k}$（$M=2k$），随 $U$ 增大它们紧密逼近式 (4)。由于这些数据点仅代表该显式态族而非次数 $\le M$ 的全局最优值，临界端点 $c=1$、区间 $1<c<2$ 内的真实最优曲线以及 $[1,2]$ 内的最小完全恢复斜率仍未解决。

> **图 3 说明：** 中心化截断渐近区域（示意图）及 34 个有限缺陷中心化单项式 $h(z)=(z/\sqrt{2U})^{2k}$（$M=2k$，$U=30,80,240$；实际横坐标 $c=M/\ln(1/\mathcal{D})$）的包络计算值。蓝色实线为已证极限（$c<1$ 为 $0$，$c\ge 2$ 为 $2/\pi$），青色曲线为下界式 (4)，阴影带与 $c=1$ 端点仍开放。标记点为态族取值（非 $M$ 次最优），含引理 S1 二次项修正的误差半径均 $<0.0014$（S4 节 [13]）。

---

## 背后的相空间机制（Underlying phase-space mechanism）

结果 I–III 均源自 Bargmann 空间中的同一套解析图景 [13]。

**中心化与一致线性化。** 将纯态的一个全局相干重叠极大值点平移至原点，并除以真空振幅系数，其 Bargmann 整函数表示写作 $1+h(z)$（$z=2\bar\alpha$）。极大性条件同时消除了常数项与一次项：$h(0)=0$ 且 $\nabla h(0)=0$。定量 Wehrl 稳定性 [10] 给出 Hilbert 范数平方界 $m(h)=O_s(d)$，其中 $d=[1+m(h)]\mathcal{D}(\rho)$ 为齐次缺陷。在 $z$ 坐标下，精确 Wigner 测度分解为真空加线性干涉项 $(1+2\operatorname{Re}h)\,\mathrm{d}\gamma_s$ 与二次项 $W_h$。在一个随小缺陷增大的中心球内，真空主峰保持精确密度严格为正；球外则通过相干态宇称恒等式把 $W_h$ 对负体积的积分贡献一致控制在 $o(d)$。于是对所有中心化纯态一致成立：

$$\mathcal{N}(\rho) = 2\int [-1-2\operatorname{Re}h]_+\,\mathrm{d}\gamma_s + o(d). \tag{5}$$

**$2/\pi$ 的几何起源。** 将 $\mathbb{C}^s$ 切分为过原点的复直线。在每条复直线上，复 $h$ 值平面中呈现出一个简洁的几何不对称性：Wigner 负性被积函数 $[-1-2\operatorname{Re}h]_+$ 只探测**单一**实投影方向（对应于与原点相切的圆盘的圆心 $b_0=-1/2$），而 Husimi 超额 $|1+h|-1$ 则借助恒等式 $|w|=\frac{1}{2}\int_0^\pi|\operatorname{Re}(e^{-i\theta}w)|\,\mathrm{d}\theta$ 对**全部**相位 $\theta\in[0,\pi)$ 的绝对投影取平均（对应同一相切圆盘的圆周均值），从而自然产生投影因子 $\langle|\cos\theta|\rangle=2/\pi$。在每条复直线上用径向光滑截断的 Jensen 势加权后，引理 S3 将圆心值减去圆周均值控制在 $O_s(d/\ln(1/d))$。由于中心化消去了 $0$ 次与 $1$ 次项，$h$ 剩下的全部项次数均 $\ge 2$，使得内区径向导数能量足以吸收展开式 $2(\int|1+h|\,\mathrm{d}\gamma_s-1)=d+m(h)-O(d^2)$ 中多出的二次质量 $m(h)$。公共相位 Fejér 多项式逼近保持中心化条件不变，从而将式 (2) 从多项式延拓至全部有限缺陷纯态。

**任意秩混合态的延拓。** 对一般密度算符 $\rho$，先中心化再做纯化，将其向量值 Bargmann 函数分解为 $fe+G$，其中 $e$ 是沿真空分量方向的单位辅助空间向量，$f=1+h$ 满足 $h(0)=0$，且 $G$ 逐点正交于 $e$。对辅助空间求偏迹即得 $W_f+W_G$。尽管 $W_G$ 的总 $L^1$ 质量可达 $O(d)$，高斯振幅尾估计表明它在大球外对负体积的影响一致为 $o(d)$，且完全不依赖 $\rho$ 的秩。同时，积分振幅的三角不等式保证标量齐次缺陷 $D(f)=[1+m(h)]\mathcal{D}(f)\le d$，对 $f$ 套用纯态上界即证明式 (2) 的第二行（推论 S4）。

**径向逃逸壁垒、损耗与截断。** 在单模（$s=1$）下，凡线性干涉取负的点（$\operatorname{Re}h(w)<-1/2$）必满足 $|h(w)|>1/2$；在 $w$ 附近的小圆盘上对次调和函数 $\sqrt{1+|h|^2}-1$ 应用圆盘均值不等式，强制给出必要半径下界 $u=|w|^2/2\ge b(\ell)=\ell-\ln(1+\ell)-c_0$，其中 $\ell=\ln(1/d)$（引理 S4）。在纯损耗 $\mathcal{L}_\eta$ 下，式 (5) 中的干涉项变为 $h(\sqrt{\eta}\,z)$；记该积分为 $I_\eta$ 并作换元 $w=\sqrt{\eta}\,z$，高斯权重立即析出衰减因子，得到对所有 $\eta>0$（包括 $I_1=0$）均成立的 $I_\eta\le\eta^{-1}e^{-(\eta^{-1}-1)b(\ell)}I_1$，从而证得式 (3) 的上界。对于次数为 $M$ 的中心化多项式，反转多项式 $h$ 可将 $\sqrt{1+|h|^2}-1$ 的径向振幅尾界定为均值为 $M+1$ 的 Gamma 分布尾；只要 $\limsup M/L_\delta<1$，该 Gamma 尾就无法触及必要负区 $u\ge b(\ell)$，效率随之趋零。完整解析估计与极限次序详见补充材料 [13]。

---

## 操作意义与讨论（Operational implications and discussion）

上述标度律直接约束了基于单份资源态 $\sigma$ 的预报式非高斯态制备。假设某光学协议的成功分支——例如由 Wigner 非负辅助态、高斯操作与正交分量测量条件化组成（当整个成功分支具备该表示时）——通过一个逐输入总输出质量不超过 $1$ 的非负 Wigner 核作用。将该正核作用于 $W_\sigma^-$ 可知：若以概率 $p$ 预报制备出负性满足 $\mathcal{N}(\tau)\ge\nu>0$ 的目标态 $\tau$，必满足选择性资源界 $p\nu\le\mathcal{N}(\sigma)$ [3, 4]（推论 S5）。将其与式 (3) 结合，便给出单份纯近相干资源经真空损耗后在联合极限下的制备成功率上限：

$$p \le \big[(2/\pi)e^{-\lambda}+o(1)\big]\,\mathcal{D}_{\rm in}/\nu. \tag{6}$$

对任意固定 $\eta<1$ 与固定 $\nu$，该上界进一步收紧为 $p=o(\mathcal{D}_{\rm in})$；若目标为精确单光子态，可取 $\nu=4e^{-1/2}-2\approx 0.426$（推论 S1）。需要指出，式 (6) 给出的仅是成功概率的必要上界，具体目标态能否以该速率实现则是独立问题。

光学猫态制备与腔场层析实验早已分辨出非经典干涉条纹及其退相干过程 [21, 22]，且相空间不等式在损耗导致 Wigner 函数转为非负后仍能认证非经典性 [23]。本文曲线描述的是底层理想相空间密度；若要从有限次实验采样中估计式 (1) 中极微小的 Husimi 缺陷，则需专门的统计不确定度分析。

最后，结果 III 揭示了玻色系统 Fock 基数值模拟中的一个微妙陷阱。与针对特定哈密顿量和初始占据数的动力学截断误差界 [24] 不同，沿我们的静态二能级见证态族，**每一阶**固定的正光子数矩 $\langle\hat{n}^q\rangle$ 均趋于零且态在迹距离下收敛到真空，但相对负性却保持完整。即便经过最优中心化，阈值 $\ln(1/\delta)$ 在 $\delta=10^{-4}$ 时即达 $\approx 9.2$（$\delta=10^{-8}$ 时达 $\approx 18.4$），而带位移的态在实验室原点下需要更高的截断维数。因此，对真空的高保真度与低阶光子矩的收敛，完全可能与截断下相对 Wigner 负性的彻底丢失并存。

---

## 结论（Conclusion）

在相干态附近，外差熵以普适无损斜率 $2/\pi$ 尖锐约束了负 Wigner 体积，且对固定有限模式数下的纯态与混合态均成立。在单模情形下，主导阶负性被迫退居平方半径 $\ln(1/\delta)$ 之外：这使得真空损耗沿 $(1-\eta)\ln(1/\delta)$ 将纯输入效率指数压制，同时使所有损耗输出在直达 $\eta_0>1/2$ 的区间内全局满足 $\mathcal{N}\le\mathcal{D}$；中心化 Fock 截断则在斜率低于 $1$ 时抹去主导阶效率，并在斜率达到 $2$ 时恢复 $2/\pi$。无损全局不等式 $\mathcal{N}\le\mathcal{D}$、输出缺陷协议的联合损耗交叉律，以及 $1\le c<2$ 区间内的最优中心化截断曲线，仍是有待解决的开放问题。

---

**致谢：** 基金资助与个人致谢待作者确认。  
**数据可用性：** 绘图脚本、相空间网格、266 组猫态与 34 组单项式数据、误差界及符号校验均包含于审阅包内，公开仓储地址待确认。  
**利益冲突：** 待作者声明。  
**AI 使用披露：** 项目记录表明，OpenAI Codex（GPT-6 系列）参与了历史探索（原始日志不全）、证明发展、数值积分、核验与早期起草；Google Antigravity（Gemini 模型）参与了文稿重写、图表设计、单项式积分、记号统一与模拟审稿；Mathematica 核验了文中约化恒等式与样例积分。人类作者署名、独立核验与科学责任仍待确认。
