# 相干态附近 Wigner 负性的普适标度律与奇异极限（完整长文中文版）

> 本文与英文完整长稿 [manuscript_long.tex](manuscript_long.tex)（[manuscript_long.pdf](manuscript_long.pdf)）及中文排版 PDF [manuscript_long_zh.pdf](manuscript_long_zh.pdf) 逐节严格对应，不受 PRL 3750 词篇幅限制，旨在把物理动机、具体算例、核心定理、Bargmann 几何证明脉络、应用边界与开放问题从头到尾讲清讲透。

**作者：** 内部审阅稿（作者名单、单位与声明待人类作者确认）

---

## 摘要

相干态是玻色量子光学的经典基准：它们的 Wigner 函数处处非负且为高斯分布，同时其理想外差探测（Husimi $Q$）分布使 Wehrl 熵及广义 Rényi 熵达到极小值。由此产生一个基本的定量科学问题：当一个量子态的外差分布仅比相干态的熵极小值略微展宽时，它最多还能隐藏多少负 Wigner 体积？我们以半阶 Rényi Husimi 熵相对相干态极小值的指数化超越量（即有效相空间面积相对增量，称为 Husimi 缺陷 $\mathcal{D}$）刻画偏离程度，以两倍负 Wigner 体积（$\mathcal{N}$）刻画 Wigner 负性，在无穷维全状态空间上确定了相干态附近的尖锐转换效率 $\mathcal{N}/\mathcal{D}$，并揭示了一个同时支配理想效率、光学退相干与有限维截断的统一相空间机制。

首先，对任意固定的有限模式数 $s\ge 1$，满足 $0<\mathcal{D}\le\delta$ 的全部态上 $\mathcal{N}/\mathcal{D}$ 的上确界随 $\delta\downarrow 0$ 收敛到普适常数 $2/\pi$——不仅对纯态成立（并具有显式对数收敛率 $O_s(1/\ln(1/\delta))$），而且对多模真纠缠态和任意秩混合态同样成立。由于 $2/\pi<1$，相干态在固定 $s$ 下严格局部极大化 $(1+\mathcal{N})/(1+\mathcal{D})$，完整回答了 Gagatsos 提出的局部问题，而任意大缺陷下的全局无损猜想 $\mathcal{N}\le\mathcal{D}$ 仍保持开放。

其次，在单模情形下，局域低光子微扰会被正的真空主峰完全淹没，主导阶 Wigner 负性只能源于被推至对数径向壁垒 $u=|z|^2/2\gtrsim\ln(1/\delta)$ 之外的微弱线性真空干涉。这一被迫退居远区的几何机制在纯光学损耗（功率透射率 $\eta\in[0,1]$）下诱导出显著奇异性：在纯输入按输入缺陷约束的协议中，极限 $\delta\downarrow 0$ 与 $\eta\uparrow 1$ 互不对易（$0$ 与 $2/\pi$），沿联合标度 $(1-\eta)\ln(1/\delta)\to\lambda\in[0,\infty]$ 解析地过渡为指数交叉律 $(2/\pi)e^{-\lambda}$，并由显式不等幅薛定谔猫态和二能级真空–Fock 叠加态饱和；若改为在损耗输出 $\sigma=\mathcal{L}_\eta\rho$ 上测量缺陷（允许任意混合输入），则在每个固定 $1/2<\eta<1$ 下负性按超线性幂律消失，且进一步证明存在严格超过 Wigner 正性阈值（$\eta=1/2$）的透射率阈值 $\eta_0>1/2$，使得 $0\le\eta\le\eta_0$ 上的全部损耗输出全局满足 $\mathcal{N}(\sigma)\le\mathcal{D}(\sigma)$。

第三，同一径向壁垒支配着中心化 Fock 空间截断（最大光子数 $M$）：只要 $\limsup M/\ln(1/\delta)<1$，相对负性效率就彻底塌缩至零；当 $\liminf M/\ln(1/\delta)\ge 2$ 时完全恢复 $2/\pi$；中间区间则满足显式欧拉 Beta 函数下界。最后，这些标度律给出了单份近相干资源在预报式光学协议中制备 Wigner 负性目标态的严格成功率上限，并揭示了一类隐蔽的数值模拟陷阱——即使态的所有固定阶光子数矩全部趋零且迹距离收敛到真空，只要截断维数低于 $\ln(1/\delta)$，相对 Wigner 负性仍会被完全抹除。

---

## 1. 引言

### 1.1 “看起来像经典”的测量与真正的量子负性

连续变量量子物理的一个核心议题，是识别究竟哪些相空间特征将量子光场与经典概率论真正区分开来。在这条分界线的中心矗立着两个准概率分布：Wigner 函数 $W_\rho$ 与 Husimi $Q$ 函数 $q_\rho$。尽管 $q_\rho$ 仅仅是 $W_\rho$ 经过高斯平滑后的结果——因而恒为良定义的非负概率密度，且可由实验室中的理想外差探测直接采样——未经平滑的 Wigner 函数却能够取负值。这种负性绝非形式上的数学奇观，而是划定经典与量子能力的实质操作边界：凡初态、演化与测量响应函数均具备可高效采样的非负 Wigner 表示的连续变量线路，都可以被经典算法高效模拟 [Mari–Eisert 2012, Pashayan–Wallman–Bartlett 2015]；在非高斯光学资源理论中，负相空间体积构成真正的资源单调量 [Tan 等 2020, Albarelli 等 2018, Takagi–Zhuang 2018]；而在两个及以上模式的完整正交分量测量情景中，可积 Wigner 函数的非负性与非上下文性严格等价 [Booth 等 2022]。

相干态则以两种相互独立的方式占据相空间中最经典的一端。第一，它们的 Wigner 函数是处处为正的高斯分布；事实上，对单个纯玻色模式而言，Hudson 定理证明高斯纯态是**唯一**具有非负 Wigner 函数的纯态 [Hudson 1974]。第二，相干态在外差相空间中具有极致的局域化程度：Lieb 对 Wehrl 猜想的证明 [Lieb 1978] 以及 Lieb 与 Solovej 的广义化定理 [Lieb–Solovej 2014] 表明，相干态同时使 Husimi $Q$ 分布的所有凹相空间熵（包括整族 Rényi 熵）达到极小值。

这种双重极值性引出了一个自然却极为微妙的定量问题：**假设一个玻色量子态在理想外差探测下几乎与相干态无法区分——也就是说，它的 Husimi 熵仅比相干态极小值高出一丁点——那么这个态最多还能藏匿多少 Wigner 负性？** 朴素的直觉可能会猜测：既然 $q_\rho$ 只是 $W_\rho$ 的高斯平滑，那么把 $q_\rho$ 的相空间展宽几乎压到相干态极限，应该会迫使 Wigner 负性比相空间面积增量更快地趋零。令人意外的是，这一朴素直觉并不正确：极其微弱的高频量子干涉可以在 $q_\rho$ 仅产生微小展宽的同时，贡献出与之同阶的负 Wigner 体积。因此，真正深刻的问题是定量的：在相干态流形附近，Wigner 负性与 Husimi 熵增量之比最高能达到多少？哪些物理态能够饱和这一极限？它在光学损耗与有限维数值截断下又有多脆弱？

### 1.2 Gagatsos 猜想与无穷维空间的数学挑战

Gagatsos 近期为这一比较建立了清晰的定量框架 [Gagatsos 2026]。用半阶 Rényi Husimi 熵超越相干态极小值的指数化增量 $\mathcal{D}(\rho)$（它直接度量 $q_\rho$ 相对相干态的有效相空间面积相对增量）衡量“相空间展宽”，用两倍负 Wigner 体积 $\mathcal{N}(\rho)$ 衡量“Wigner 负性”，Gagatsos 提出了如下引人入胜的全局猜想：

$$\mathcal{N}(\rho) \le \mathcal{D}(\rho) \qquad \left(\text{等价于 } \int |W_\rho|\,\mathrm{d}\mu \le 1 + \mathcal{D}(\rho)\right), \tag{1}$$

其物理意涵可概括为“Wigner 负性必然消耗相空间面积”。在同一工作中，Gagatsos 证明了带额外因子 $2$ 的弱全局界 $1+\mathcal{N}(\rho)\le 2[1+\mathcal{D}(\rho)]$，并通过“真空态叠加远距弱相干包”的不等幅猫态说明 $\mathcal{N}(\rho)$ 确实可以随 $\mathcal{D}(\rho)$ 线性增长，同时明确提出问题：相干态是否局部极大化范数比 $(1+\mathcal{N})/(1+\mathcal{D})$？

回答这一局部问题，远不是算几个解析波函数就能解决的。构造一只远距不等幅猫态，立即可得 $\mathcal{D}\downarrow 0$ 时比值 $\mathcal{N}/\mathcal{D}$ 的一个下界（$2/\pi\approx 0.637$）；然而，要证明与之匹配的**一致上界**，必须排除整个无穷维玻色 Hilbert 空间中一切可能的竞争者——包括任意高光子数态、平均能量发散态、多模真纠缠态以及无穷秩混合态。Frank、Nicola 与 Tilli 近期建立的定量 Wehrl 稳定性定理 [Frank–Nicola–Tilli 2025] 证明，微小的 Husimi 熵缺陷确实能迫使量子态在迹范数（及最大相干重叠）意义下紧靠相干态流形。然而，在无穷维空间中，迹范数接近并不能控制 Wigner $L^1$ 范数：高光子数处极微弱的波函数涟漪可以制造剧烈变号的 Wigner 振荡，甚至存在归一化的 $L^2$ 波函数，其 Wigner 函数连绝对可积性都不具备。要填补这一鸿沟，必须在相空间中直接控制 $W_\rho$ 的符号结构。

### 1.3 统一的物理故事与主要结果总览

整篇论文的核心物理故事可以用一句话概括：**在相干态附近，局域低光子微扰完全被正的真空主峰压制；主导阶 Wigner 负性只能源于被迫退居对数径向壁垒 $u=|z|^2/2\gtrsim\ln(1/\delta)$ 之外的微弱量子干涉**（其中 $\delta$ 为 Husimi 缺陷上限）。由此自然导出全部主要结果：

| 物理情景 | 态类与约束条件 | 已证核心结论 | 开放边界 |
|---|---|---|---|
| **结果 I**<br>无损边界<br>(Thm. S1, Cor. S4) | 固定有限模数 $s\ge 1$；纯态 ($B_s$) 或任意迹一混合态 ($B_s^{\rm all}$)，$0<\mathcal{D}(\rho)\le\delta$；无能量截断 | $\frac{2}{\pi}\le B_s(\delta)\le\frac{2}{\pi}+\frac{K_s}{L_\delta}$ ($\delta<\delta_s$)；$\lim_{\delta\downarrow 0} B_s^{\rm all}(\delta)=\frac{2}{\pi}<1$；猫态、Schmidt 秩 2 纠缠态与秩 2 混态均可饱和 | 大缺陷全局猜想 $\mathcal{N}\le\mathcal{D}$；$s\to\infty$ 一致性；混态有限缺陷收敛率 |
| **结果 IIa**<br>损耗·输入缺陷<br>(Thm. S2, Cor. S3) | 单模 ($s=1$)；纯输入 $\rho$，$0<\mathcal{D}(\rho)\le\delta$；比值 $\mathcal{N}(\mathcal{L}_\eta\rho)/\mathcal{D}(\rho)$ ($B_{\rm in}$) | 固定 $\eta<1$：$B_{\rm in}\to 0$；联合极限 $(1-\eta)L_\delta\to\lambda\in[0,\infty]$：$B_{\rm in}(\delta,\eta)\to\frac{2}{\pi}e^{-\lambda}$；累次极限不对易（$0$ vs. $2/\pi$） | 推广至混合输入、多模损耗，或热态/压缩态等非真空环境 |
| **结果 IIb**<br>损耗·输出缺陷<br>(Thm. S3, Cor. S2) | 单模 ($s=1$)；任意（纯或混）迹一输入 $\rho$，输出 $\sigma=\mathcal{L}_\eta\rho$，$0<\mathcal{D}(\sigma)\le\delta$ ($B_{\rm out}$) | 固定 $1/2<\eta<1$：$\mathcal{N}(\sigma)\le C_\eta\mathcal{D}(\sigma)^{1+a_\eta}$，$a_\eta=\min\{\frac{1}{16},\frac{1-\eta}{2(1+\eta)}\}$，故 $B_{\rm out}\to 0$；全局界：$\exists\,\eta_0>1/2$ 使 $0\le\eta\le\eta_0$ 上所有输出全局满足 $\mathcal{N}(\sigma)\le\mathcal{D}(\sigma)$ | $\eta\uparrow 1$ 时的输出缺陷联合交叉律；最优指数 $a_\eta$；$\eta_0$ 的精确数值 |
| **结果 III**<br>中心化截断<br>(Thm. S4) | 单模 ($s=1$) 无损纯态；将 $q_\rho$ 全局极大点移至原点后限制光子数 $\le M$ ($B^{[M]}$) | $\limsup M/L_\delta<1 \Rightarrow B^{[M]}\to 0$；$M/L_\delta\to c\in(1,2) \Rightarrow \liminf B^{[M]}\ge\frac{2^{2/c}}{\mathrm{B}(1/2,1-1/c)}$；$\liminf M/L_\delta\ge 2 \Rightarrow B^{[M]}\to\frac{2}{\pi}$ | 临界端点 $c=1$；$1<c<2$ 真实最优曲线；$[1,2]$ 内最小恢复斜率 |
| **操作应用**<br>预报态制备<br>(Cor. S5) | 单份资源 $\sigma$；次随机非负 Wigner 核；目标负性 $\mathcal{N}(\tau)\ge\nu>0$ | $p\nu\le\mathcal{N}(\sigma)$；对联合极限下的纯损耗输入，$p\le[(2/\pi)e^{-\lambda}+o(1)]\mathcal{D}_{\rm in}/\nu$（固定 $\eta<1$ 时 $p=o(\mathcal{D}_{\rm in})$） | 具体目标态的可达协议；多拷贝资源或非正测量核 |

---

## 2. 相空间框架、核心观测量与定义域

### 2.1 玻色模式、Husimi $Q$ 分布与 Wigner 函数

考虑 $s\ge 1$ 个玻色光学模式（取 $\hbar=1$），正则正交分量 $(x_j,p_j)$ 满足 $[x_j,p_k]=i\delta_{jk}$。令无量纲复相干振幅为 $\alpha_j=(x_j+ip_j)/\sqrt{2}$，相空间测度为 $\mathrm{d}\mu(\alpha)=\pi^{-s}\mathrm{d}^{2s}\alpha$。对迹一密度算符 $\rho$：
- **Husimi $Q$ 分布（理想外差概率密度）：** $q_\rho(\alpha)=\langle\alpha|\rho|\alpha\rangle\ge 0$，$\int q_\rho\,\mathrm{d}\mu=1$；
- **Wigner 准概率密度（Royer 位移宇称公式）：** $W_\rho(\alpha)=2^s\operatorname{Tr}(\rho\Pi_\alpha)$，$\Pi_\alpha=D(\alpha)(-1)^{\hat N}D(\alpha)^\dagger$。

引入重标度无量纲 Wigner 坐标 $z=2\bar\alpha\in\mathbb{C}^s$（单模写作 $z=X+iY$）。因 $\mathrm{d}^{2s}\alpha=4^{-s}\mathrm{d}^{2s}z$，真空 Wigner 测度恰好化为 $\mathbb{R}^{2s}$ 上的标准高斯概率测度：

$$W_{|0\rangle}(\alpha)\,\mathrm{d}\mu(\alpha) = \rho_s(z)\,\mathrm{d}^{2s}z = \mathrm{d}\gamma_s(z), \qquad \rho_s(z)=(2\pi)^{-s}e^{-|z|^2/2}.$$

在单模情形下，按 $\mathrm{d}X\,\mathrm{d}Y$ 计的 Wigner 密度 $W(X,Y)$ 在真空处满足 $2\pi W(0,0)=1$。

### 2.2 Husimi 熵缺陷 $\mathcal{D}$ 与 Wigner 负性 $\mathcal{N}$

全文采用自然对数（$\ln$）。半阶 Rényi 熵 $h_{1/2}(q_\rho)=2\ln\int\sqrt{q_\rho}\,\mathrm{d}\mu$ 在相干态处达到极小值 $2s\ln 2$。定义**半阶 Husimi 缺陷**（有效相空间面积相对增量）与**两倍负 Wigner 体积**：

$$\begin{aligned}
\mathcal{D}(\rho) &= \left(2^{-s}\int\sqrt{q_\rho}\,\mathrm{d}\mu\right)^2 - 1 = e^{h_{1/2}(q_\rho)-2s\ln 2}-1 \ge 0, \\
\mathcal{N}(\rho) &= \int|W_\rho|\,\mathrm{d}\mu - 1 = 2\int W_\rho^-\,\mathrm{d}\mu \ge 0.
\end{aligned}$$

二者均具有相空间位移不变性，且在相干态处均为零（故比值 $\mathcal{N}/\mathcal{D}$ 需在穿孔邻域 $0<\mathcal{D}(\rho)\le\delta$ 上先取上确界再令 $\delta\downarrow 0$）。任意高斯态（如压缩真空）均满足 $\mathcal{N}=0$ 即使 $\mathcal{D}>0$，因此本文求的是该邻域内的**最大**转换效率。

### 2.3 为什么仅需有限 $\mathcal{D}$ 就无需任何能量截断

并非所有归一化态的 Wigner 函数都绝对可积（例如 $\psi(x)=\mathbf{1}_{[0,1]}(x)$ 的 Wigner 函数沿动量呈 $\sin(2ap)/(\pi p)$ 长尾，$L^1$ 积分发散）。然而，补充材料引理 S1 对任意混合态 $\rho$ 取纯化并插入相干态完备性，直接证得普适界：

$$\|W_\rho\|_1 = \int|W_\rho|\,\mathrm{d}\mu \le 2^s\bigl[1+\mathcal{D}(\rho)\bigr] < \infty,$$

从而只要 $\mathcal{D}(\rho)<\infty$，无论秩多高、平均光子数是否有限，都自动保证 $W_\rho\in L^1(\mathrm{d}\mu)$ 且 $\int W_\rho\,\mathrm{d}\mu=1$。对纯态而言，$\mathcal{D}<\infty$ 即 Bargmann 空间 $\mathcal{F}^1_s$（相干重叠振幅绝对可积的全体纯态）。

---

## 3. 结果 I：无损相干边界的普适 $2/\pi$ 极限

### 3.1 物理直觉：为什么局域微扰失效，而远区干涉胜出（图 1）

1. **局域低光子微扰失效 [图 1(a)]：** 取 $\propto|0\rangle-\varepsilon|2\rangle$（$\varepsilon=0.06$）。沿 $Y=0$ 的 Wigner 密度与真空高斯之比为 $1-\sqrt{2}\varepsilon X^2+\varepsilon^2(1-2X^2+\frac{1}{2}X^4)$，在整个中心窗口 $|X|\le 3$ 内真空常数项 $1$ 占据压倒优势，保持 $W(X,0)>0$（直到很远的 $|X|\approx 5$ 处才微弱转负，且被 $e^{-X^2/2}\sim 10^{-6}$ 压低至远低于 $\mathcal{D}$ 的线性阶）。
2. **远区弱相干卫星胜出 [图 1(b)–(c)]：** 构造不等幅猫态 $|\psi_{t,a}\rangle=(|0\rangle+t|a\rangle)/\sqrt{m}$（$m=1+t^2+2te^{-a^2/2}$，$t>0$ 极小，$a\gg 1$）。在 $z=X+iY$ 坐标下，其精确 Wigner 密度为：
   $$m W(X,Y) = g(Y)\Bigl\{ g(X) + t^2 g(X-2a) + 2t\,g(X-a)\cos(aY) \Bigr\}.$$
   真空（$X=0$）与卫星（$X=2a$）对角峰分别为 $1$ 和 $t^2$，而中点（$X=a$）的量子干涉包络高达 **$2t$**（线性于 $t$，比卫星高 $2/t\gg 1$ 倍！）并带高频条纹 $\cos(aY)$。先令 $a\to\infty$ 使两支 Husimi 分布分离，得 $\mathcal{D}\to 2t/(1+t^2)\approx 2t$；中点条纹负半周相位平均为 $\langle[-\cos\theta]_+\rangle=1/\pi$（绝对值均值 $2/\pi$），得 $\mathcal{N}\to 4t/[\pi(1+t^2)]\approx(4/\pi)t$。再令 $t\downarrow 0$，即得 $\mathcal{N}/\mathcal{D}\to 2/\pi\approx 0.6366$。（若反过来固定 $a$ 再令 $t\downarrow 0$，当 $t<e^{-a^2/2}$ 时真空尾会淹没中点条纹导致效率归零。）

### 3.2 纯态与混合态的普适 $2/\pi$ 锐上界

记 $B_s(\delta)$ 与 $B_s^{\rm all}(\delta)$ 为固定有限模式数 $s\ge 1$ 下 $0<\mathcal{D}(\rho)\le\delta$ 的纯态及全体迹一态上 $\mathcal{N}/\mathcal{D}$ 的上确界。定理 S1 与推论 S4 给出：

$$\frac{2}{\pi} \le B_s(\delta) \le \frac{2}{\pi} + \frac{K_s}{\ln(1/\delta)} \quad (0<\delta<\delta_s), \qquad \lim_{\delta\downarrow 0} B_s^{\rm all}(\delta) = \frac{2}{\pi}.$$

三项直接推论：
- **回答 Gagatsos 局部猜想：** 因 $2/\pi<1$，在相干流形充分小的穿孔缺陷邻域内一切纯态与混态严格满足 $\mathcal{N}<\mathcal{D}$，相干态严格局部极大化 $(1+\mathcal{N})/(1+\mathcal{D})$。
- **仅是局部边界斜率，而非全局天花板：** 单光子态 $|1\rangle$ 已有 $\mathcal{N}=4e^{-1/2}-2\approx 0.4261$、$\mathcal{D}=\pi/2-1\approx 0.5708$，比值 $\mathcal{N}/\mathcal{D}\approx 0.7465 > 2/\pi$（推论 S1），说明任何全局极大化序列都不会逃向相干流形（$\liminf\mathcal{D}>0$）；大缺陷处的全局猜想 $\mathcal{N}\le\mathcal{D}$ 仍开放。
- **纠缠态与严格混合态均可饱和 $2/\pi$：** 沿 $s$ 个正交模式放置弱卫星 $|\Psi_{t,a}^{(s)}\rangle\propto|0\rangle+t\sum_{j=1}^s|a e_j\rangle$，对任意非平凡模式二分均具 Schmidt 秩 $2$ 且趋近 $2/\pi$；将单模弱卫星猫态（其余模式直积真空）与真空以概率 $t^4$ 混合，所得秩 $2$ 混合态仅使 $\mathcal{D}$ 变动 $O(t^2)$、$\mathcal{N}$ 变动 $O(t^4)$，同样精确趋近 $2/\pi$。

---

## 4. 结果 II：纯光学损耗 —— 奇异极限与超越 $\eta=1/2$ 的全局界

### 4.1 真空损耗如何打击远区干涉

单模纯损耗通道 $\mathcal{L}_\eta$（分束器功率透射率 $\eta\in[0,1]$，真空环境）把 $(|0\rangle+t|a\rangle)|0\rangle_E$ 映为 $|0\rangle|0\rangle_E+t|\sqrt{\eta}\,a\rangle|\sqrt{1-\eta}\,a\rangle_E$。对环境求偏迹后，干涉项乘上环境重叠 $q=e^{-(1-\eta)a^2/2}$。因负线性干涉必须退居 $u=a^2/2\gtrsim\ln(1/\delta)$ 之外，这就必然引出 $e^{-(1-\eta)\ln(1/\delta)}$ 的指数衰减。同时必须严格区分“输入缺陷协议”与“输出缺陷协议”。

### 4.2 输入缺陷协议：不对易极限与交叉律 $(2/\pi)e^{-\lambda}$

对纯单模输入 $0<\mathcal{D}(\rho)\le\delta$，定义 $B_{\rm in}(\delta,\eta)=\sup\{\mathcal{N}(\mathcal{L}_\eta\rho)/\mathcal{D}(\rho)\}$。定理 S2 证明：
- 任意固定 $\eta<1$ 时，$\lim_{\delta\downarrow 0} B_{\rm in}(\delta,\eta)=0$；
- 任意固定 $\delta>0$ 时，由 $\mathcal{L}_\eta$ 逐态 $L^1$ 连续性与收缩性得 $\lim_{\eta\uparrow 1} B_{\rm in}(\delta,\eta)=B_1(\delta)\to 2/\pi$；
- **两种累次极限不对易（$0\neq 2/\pi$）**，沿联合标度 $(1-\eta)\ln(1/\delta)\to\lambda\in[0,\infty]$ 解析过渡为：
  $$B_{\rm in}(\delta,\eta) \longrightarrow \frac{2}{\pi}e^{-\lambda} \qquad (e^{-\infty}:=0).$$

两类显式饱和态族：
1. **不等幅猫态（推论 S3，图 2）：** 取 $t=e^{-L}=\delta/3$，$U_0=a^2/2=L+L^{3/4}$。输出负性满足精确高斯期望 $\frac{m\mathcal{N}}{4tq}=\mathbb{E}[-r(S)-\cos(bY)]_+$，其中 $r(S)=\frac{e^{-b^2/2}}{q}\cosh(bS-L)$。$L^{3/4}$ 安全余量既足够杀灭对角背景 $r(S)\to 0$，又足够小（$o(L)$）以保持 $q\to e^{-\lambda}$，且精确解释了图 2(a) 中有限 $L$ 曲线的 $\exp(-\lambda L^{-1/4})$ 滞后（图 2(a) 在 $L=16,\lambda=0$ 处等于 $1.00228>1$ 则对应式 (2) 的有限缺陷正余量；图 2(b) 在 Gerrits 等报道的猫态振幅 $a/2=1.32,1.76$ 处给出个体模型态的线性透射扫描，不含实验密度矩阵数据）。
2. **二能级真空–Fock 态（定理 S2）：** $\propto|0\rangle+t\,2^{-k}\sqrt{\binom{2k}{k}}|2k\rangle$（$k=\lceil L+L^{3/4}\rceil$），其相干项精确衰减 $\eta^k\to e^{-\lambda}$。

**无损与有损的径向差异（S4 节）：** 有损（$\lambda>0$）下把猫态推得更远（$U_0=\kappa L,\ \kappa>1$）会遭受额外衰减 $(2/\pi)e^{-\kappa\lambda}$；但无损（$\eta=1$）下无上界惩罚，取 $U_0=L^2$ 仍可达 $2/\pi$，且负体积集中在 $u/L^2\to 1$。故 $u\gtrsim\ln(1/\delta)$ 是下壁垒而非无损上界。

### 4.3 输出缺陷协议：超线性消失与超越 $\eta=1/2$ 的全局界

对任意（含混合）迹一输入 $\rho$ 及输出 $\sigma=\mathcal{L}_\eta\rho$（$0<\mathcal{D}(\sigma)\le\delta$），定义 $B_{\rm out}(\delta,\eta)=\sup\{\mathcal{N}(\sigma)/\mathcal{D}(\sigma)\}$。定理 S3 证明对任意固定 $1/2<\eta<1$ 及小 $d=\mathcal{D}(\sigma)>0$，

$$\mathcal{N}(\sigma) \le C_\eta d^{1+a_\eta}, \qquad a_\eta = \min\!\left\{\frac{1}{16},\,\frac{1-\eta}{2(1+\eta)}\right\},$$

故 $B_{\rm out}(\delta,\eta)\to 0$（注意 $C(\lambda)$ 不可直接套用于 $B_{\rm out}$）。在 $\eta\le 1/2$ 时 $W_{\mathcal{L}_{1/2}\rho}(\alpha)=2q_\rho(\sqrt{2}\alpha)\ge 0$，但对任意 $\eta>1/2$，输入 $\propto|0\rangle+\varepsilon|1\rangle$ 均产生负圆盘（$\eta=1/2$ 为精确正性阈值）。尽管如此，推论 S2 仅凭三步便证明 Gagatsos 全局界能**严格越过 $\eta=1/2$**：
1. 位移 Fock 宇称展开给出全局界 $\mathcal{N}(\sigma)\le B_\eta:=(2\eta-1)/(1-\eta)\to 0$（$\eta\downarrow 1/2$）；
2. 半群分解 $\mathcal{L}_\eta=\mathcal{L}_{3/4}\circ\mathcal{L}_{4\eta/3}$（$0<\eta\le 3/4$）结合定理 S3（取 $\eta=3/4$）给出一致局部界 $\mathcal{N}/\mathcal{D}\le C_*\mathcal{D}^{1/16}$；
3. 以 $d=B_\eta^{16/17}$ 切分即得 $\mathcal{N}/d\le\max\{C_*,1\}B_\eta^{1/17}\to 0$，从而存在 $\eta_0>1/2$ 使 $0\le\eta\le\eta_0$ 上的全部输出态全局满足 $\mathcal{N}(\sigma)\le\mathcal{D}(\sigma)$（有限缺陷处取等当且仅当 $\sigma$ 为相干态）。

---

## 5. 结果 III：中心化 Fock 空间截断的对数阈值

直接按固定实验室原点截断会人为惩罚经典大位移相干态。为隔离内禀非高斯复杂度，先将无损单模纯态的 $q_\rho$ **全局**极大值点平移至原点，再限制光子数 $\le M$，定义受限上确界 $B^{[M]}(\delta)$（$M\le 1$ 时允许集为空，记零）。记 $L_\delta=\ln(1/\delta)$，定理 S4（图 3）给出三区：
1. **次临界塌缩（$\limsup M/L_\delta<1$）：** $B^{[M]}(\delta)\to 0$；
2. **中间过渡区（$M/L_\delta\to c\in(1,2)$）：** 中心化单项式给出构造下界 $\liminf B^{[M]}(\delta)\ge 2^{2/c}/\mathrm{B}(1/2,1-1/c)$；
3. **完全恢复区（$\liminf M/L_\delta\ge 2$）：** $B^{[M]}(\delta)\to 2/\pi$。

图 3 叠加了 34 个严格包络计算的有限缺陷中心化单项式 $h(z)=(z/\sqrt{2U})^{2k}$（$U=30,80,240$；误差半径 $<0.0014$，经 Wolfram 35 位精确 Laguerre 校验）。端点 $c=1$（此处 $\mathrm{Gamma}(M+1,1)$ 标准差 $\sqrt{M+1}$ 与 $\ln(1+\ell)$ 竞争使 Chebyshev 失效且 Mellin 积分发散）、$1<c<2$ 阴影带的真实最优值以及 $[1,2]$ 内最小恢复斜率均保持开放。

---

## 6. 统一相空间机制：深入 Bargmann 证明脉络

1. **Bargmann 中心化与 $\deg h\ge 2$：** 将全局相干重叠极大值点移至原点并归一化真空系数得 $f(z)=1+h(z)$，极大性条件强制 $h(0)=0$ 且 $\nabla h(0)=0$（消去 $0,1$ 次项）。定量 Wehrl 稳定性给 $m(h)\le\kappa_s^{-1}d$（$d=[1+m(h)]\mathcal{D}(\rho)$），Orlicz 次调和比较（$\psi(r)=\sqrt{1+r^2}-1$）给 $2x+x^2=d+m(h)$、$J_h=\int\psi(|h|)\,\mathrm{d}\gamma_s=O_s(d)$ 及高斯振幅尾估计 $A_L(h)\le C_s\sqrt{d}(\sqrt{d}+e^{-L^2/8})$（引理 S2）。
2. **精确分解与一致线性化：** $W_{1+h}=\rho_s(1+2\operatorname{Re}h)+W_h$。在增长球 $|z|\le S$（$S^2=\frac{1}{8}\ln(1/d)$）内再生核界保正；球外用相干态宇称界控二次尾 $\int_{|z|>S}|W_h|=o(d)$，一致得 $\mathcal{N}(\rho)=2\int[-1-2\operatorname{Re}h]_+\,\mathrm{d}\gamma_s+o(d)$。
3. **$2/\pi$ 的几何起源（复直线切片 + 相切圆盘 + 内区能量）：** 沿复直线 $\zeta\mapsto\zeta\omega$，在复 $h$ 值平面中，$[-1-2\operatorname{Re}w]_+$ 探测过原点相切圆盘的圆心 $b_0=-1/2$，而 $|1+w|-1-\operatorname{Re}w$ 通过 $|v|=\frac{1}{2}\int_0^\pi|\operatorname{Re}(e^{-i\theta}v)|\,\mathrm{d}\theta$ 恰好是该圆盘边界圆周 $b_\theta=-(1+e^{2i\theta})/2$ 上的角平均，自然析出因子 $4/(2\pi)=2/\pi$！用光滑截断 Jensen 势 $k=G_s\sigma(r/S)^2$ 推前比较得圆心减圆周均值误差 $O(S^{-2})=O(1/\ln(1/d))$（引理 S3）。同时，内区让出的导数能量满足 $E_S(h)\ge\sum_{n\ge 2}2^{n-2}m(H_n;|z|\le S/\sqrt{2})\ge m(h;|z|\le S/\sqrt{2})$——正因中心化消去 $n=1$（否则 $2^{1-2}=1/2<1$ 会崩盘！），内区能量彻底吸收了 $2x\le d+m(h)$ 中多出的 $m(h)$，甚至给出余量 $\mathcal{N}/d\le\frac{2}{\pi}(1-m(h)/d)+O_s(1/\ln(1/d))$。公共相位 Fejér 多项式逼近保持中心化并延拓至全 $\mathcal{F}^1_s$。
4. **任意秩混合态（推论 S4）：** 利用 FNT arXiv v3 定理 3 式 (36) 的线性最大重叠界 $1-T=O_s(\mathcal{D})$，将中心化纯化写为 $F=fe+G$（$G\perp e$），偏迹得 $W_F=W_f+W_G$。尽管 $\|W_G\|_1$ 可达 $O(d)$，固定球外向量宇称尾界 $|N(F)-N(f)|\le C_s d(\sqrt{d}+\sqrt{\gamma_s(|z|>R/2)})$ 在先令 $d\downarrow 0$ 再令 $R\to\infty$ 后对秩一致为 $o_s(d)$（无需辅助球紧性）；三角不等式给 $0\le D(f)\le d$，调用纯态定理即毕。
5. **单模径向逃逸壁垒（引理 S4）驱动损耗与截断：** 若 $\operatorname{Re}h(w)<-1/2$，则 $|h(w)|>1/2$；在半径 $(1+|w|)^{-1}$ 小圆盘上对次调和函数 $\psi(|h|)$ 用均值不等式立得 $u=|w|^2/2\ge b(\ell)=\ell-\ln(1+\ell)-c_0$（$\ell=\ln(1/d)$）。
   - **损耗上界：** 换元 $w=\sqrt{\eta}\,z$ 析出高斯衰减权重，立得 $I_\eta\le\eta^{-1}e^{-(\eta^{-1}-1)b(\ell)}I_1$（对 $I_1=0$ 也成立）。
   - **输出损耗幂律：** 二项丢失律把输出大重叠拉回输入真空布居，辅助环境宗量最优移位 $l=2\eta/(1+\eta)$ 给出衰减指数 $b_\eta=(1-\eta)/[2(1+\eta)]$。
   - **截断塌缩与 Beta 下界：** 反转 $M$ 次多项式 $P(z)=z^M\overline{h(1/\bar z)}$ 使径向 $\psi$-分布被 $\mathrm{Gamma}(M+1,1)$ 随机占优，当 $\limsup M/L_\delta<1$ 时 Chebyshev 压死 $u\ge b(\ell)$ 尾概率；而在 $1<c<2$ 处，单项式 $h(z)=(z/\sqrt{2U})^{2k}$ 在边界层 $u=U+y$ 化为精确 Mellin 积分，角因子对消后恰得 $2^{2/c}/\mathrm{B}(1/2,1-1/c)$。

---

## 7. 操作意义：预报式态制备、实验语境与数值模拟警示

1. **预报式非高斯态制备上限（推论 S5）：** 对任何由次随机非负 Wigner 核描述的成功分支（含 Wigner 非负辅助态、高斯操作与正交分量测量条件化），Jordan 分解给出选择性资源界 $p\nu\le\mathcal{N}(\sigma)$（$\mathcal{N}(\tau)\ge\nu>0$）。代入结果 II 即得联合极限下的成功率上限 $p\le[(2/\pi)e^{-\lambda}+o(1)]\mathcal{D}_{\rm in}/\nu$（对精确单光子 $\nu\approx 0.426$ 约为 $1.49\,e^{-\lambda}\mathcal{D}_{\rm in}$；固定 $\eta<1$ 时 $p=o(\mathcal{D}_{\rm in})$；固定 $1/2<\eta<1$ 按输出缺陷约束时 $p\le C_\eta\mathcal{D}(\sigma)^{1+a_\eta}/\nu$）。
2. **实验语境：** 光猫与腔场层析已观测负条纹及退相干，相空间不等式亦可在 $W\ge 0$ 后认证非经典性；本文渐近曲线（含 $\mathcal{D}_{\rm in}\sim 10^{-445}$）描述理想密度，有限样本实验估计需另作统计误差分析。
3. **Fock 基数值模拟警示：** 沿二能级见证态族，每一阶固定正光子数矩 $\langle\hat n^q\rangle\le t^2(2k)^q=O(\delta^2[\ln(1/\delta)]^q)\to 0$ 且迹距离收敛到真空，但相对负性完整保留。即使最优中心化，$\ln(1/\delta)$ 在 $\delta=10^{-4},10^{-6},10^{-8}$ 时已达 $9.2,13.8,18.4$（完全恢复需两倍），未中心化位移态更甚——高真空保真度与低阶矩收敛完全可能与相对负性的彻底蒸发并存。

---

## 8. 开放问题与结论

五大清晰开放问题：(1) 任意有限缺陷下的无损全局猜想 $\mathcal{N}\le\mathcal{D}$ 及极值态刻画；(2) $s\to\infty$ 模式数标度与混合态有限缺陷收敛率；(3) 输出缺陷协议在 $\eta\uparrow 1$ 的联合交叉函数、最优指数 $a_\eta$ 与全局阈值 $\eta_0$ 的精确值；(4) 中心化截断端点 $c=1$、$1<c<2$ 真实最优曲线与 $[1,2]$ 内最小恢复斜率；(5) 热态/压缩环境、多模损耗与有限样本外差统计估计。

综上所述，理想外差熵在相干态附近以普适斜率 $2/\pi$ 尖锐约束了负 Wigner 体积，而负线性干涉被迫退居平方半径 $\ln(1/\delta)$ 之外的单一相空间机制，统一支配着理想无损效率、光学损耗奇异交叉、跨半透射全局不等式、中心化 Fock 截断阈值以及单资源预报制备的速度极限。

---

**致谢：** 基金资助与个人致谢待人类作者确认。  
**数据可用性：** 绘图脚本、二维相空间网格、266 组猫态与 34 组单项式数据、解析误差界与 Wolfram 符号校验日志均包含于审阅包内；公开仓储地址待确认。  
**利益冲突：** 待作者声明。  
**AI 使用披露：** 项目记录表明，OpenAI Codex（GPT-6 系列）参与了历史探索（原始日志不全）、证明发展、数值积分、核验与早期起草；Google Antigravity（Gemini 模型）参与了完整长文重写、图表设计、单项式积分、记号统一与模拟审稿；Mathematica 核验了文中约化恒等式与样例积分。独立人类数学核验、署名确认与科学责任仍待完成。
