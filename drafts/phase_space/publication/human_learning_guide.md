> **早期草稿说明。** 页码、版本状态与待办事项保留当时记录。请以[当前稿件导读](README.md)和[修订报告](FINAL_REVISION_REPORT.md)为准。

# 研究负责人深度学习指南：从基础概念到核心证明

本指南专为研究负责人（PI）设计，无需事先熟悉 Bargmann–Fock 空间即可从零顺畅读通 [英文主文](main.pdf)（[最新构建](main.pdf)）与 [10 页补充证明（Secs. S1–S3）](supplement.pdf)（[最新构建](supplement.pdf)）。建议准备草稿纸，每读完一模块即完成文末自测题以核对掌握程度。

---

## 第一模块：基本概念与物理直觉（对应正文 Definitions）

### 1.1 相干态、外差探测与 Wigner 函数
考虑 $s$ 个玻色光学模式（取 $\hbar=1$），正交分量满足 $[x_j,p_j]=i$，无量纲相干振幅为 $\alpha_j=(x_j+ip_j)/\sqrt{2}$，相空间测度 $\mathrm{d}\mu(\alpha)=\pi^{-s}\mathrm{d}^{2s}\alpha$。对任意迹一量子态 $\rho$：
- **Husimi $Q$ 分布：** $q_\rho(\alpha)=\langle\alpha|\rho|\alpha\rangle \ge 0$（理想外差探测采样得到的概率密度，满足 $\int q_\rho\,\mathrm{d}\mu=1$）。
- **Wigner 函数：** $W_\rho(\alpha)=2^s\operatorname{Tr}(\rho\Pi_\alpha)$，其中 $\Pi_\alpha$ 是位移到 $\alpha$ 的总光子数宇称算符。Wigner 函数可正可负，总积分 $\int W_\rho\,\mathrm{d}\mu=1$（在有限缺陷域上由纯化宇称界严格保证绝对可积）。

### 1.2 两个核心观测量：$\mathcal{D}(\rho)$ 与 $\mathcal{N}(\rho)$
1. **半阶 Husimi 熵缺陷 $\mathcal{D}(\rho)$：**  
   半阶 Rényi 熵为 $h_{1/2}(q_\rho)=2\ln\int\sqrt{q_\rho}\,\mathrm{d}\mu$（用自然对数）。真空态（以及任何相干态）使之取极小值 $h_{1/2}(q_0)=2\ln(2^s)$。定义超越指数缺陷：
   $$\mathcal{D}(\rho)=\left(2^{-s}\int\sqrt{q_\rho}\,\mathrm{d}\mu\right)^2-1 = e^{\Delta h_{1/2}(\rho)}-1 \ge 0.$$
2. **Wigner 负性 $\mathcal{N}(\rho)$：**  
   $$\mathcal{N}(\rho)=\int |W_\rho|\,\mathrm{d}\mu-1 = 2\int W_\rho^-\,\mathrm{d}\mu \ge 0,$$
   即 Wigner 负体积的两倍（因为 $\int(W_+ - W_-)=1$ 且 $\int(W_+ + W_-)=1+2\int W_-$）。
- **直观校准（真空 $|0\rangle$）：** 单模下 $q_0(\alpha)=e^{-|\alpha|^2}$，$W_0(\alpha)=2e^{-2|\alpha|^2}$。手算高斯积分立得 $\frac{1}{2}\int\sqrt{q_0}\,\mathrm{d}\mu=1$，故 $\mathcal{D}(|0\rangle)=\mathcal{N}(|0\rangle)=0$。

> **模块一自测：**  
> 1. 为什么相干态上的 $\mathcal{N}/\mathcal{D}$ 没有定义，文章却能研究“相干边界效率”？  
> *核对点：* 相干态上分子分母均为 $0$；边界值是在穿孔邻域 $0<\mathcal{D}(\rho)\le\delta$ 上先取上确界 $B_s(\delta)=\sup\mathcal{N}/\mathcal{D}$，再令 $\delta\downarrow 0$。  
> 2. Gagatsos 原猜想 $\mathcal{N}\le\mathcal{D}$ 与本文证明的 $B_s(\delta)\to 2/\pi$ 是什么关系？  
> *核对点：* 因为 $2/\pi\approx 0.6366 < 1$，Result I 证明了所有**纯态**在充分小的正缺陷穿孔邻域内严格满足 $\mathcal{N}<\mathcal{D}$（即局部极大化 $(1+\mathcal{N})/(1+\mathcal{D})$），大缺陷处的全局猜想仍开放。补充 S5 先投影纯化的真空辅助向量，再界定正交分量在负区的尾积分，证明任意秩混态的同一极限。

---

## 第二模块：Bargmann 语言翻译与远区干涉直觉

### 2.1 把抽象的 Bargmann 整函数翻译为相干态重叠
不必畏惧 $\mathcal{F}^1_s$ 符号！对任何纯态 $|\psi\rangle$，考察其与相干态的内积（相干重叠振幅）$c_\psi(\alpha)=\langle\alpha|\psi\rangle$。因为 $\langle\alpha|\psi\rangle e^{|\alpha|^2/2}$ 只依赖 $\bar\alpha$ 且解析，写成 $f(\bar\alpha)=e^{|\alpha|^2/2}\langle\alpha|\psi\rangle$ 即为 Bargmann 整函数：
- Hilbert 范数平方 $m(f)=\int |c_\psi(\alpha)|^2\,\mathrm{d}\mu(\alpha)=\langle\psi|\psi\rangle$；
- 平方根 Husimi 积分 $A(f)=2^{-s}\int |c_\psi(\alpha)|\,\mathrm{d}\mu(\alpha)$。  
因此，$\mathcal{F}^1_s$ 空间在物理上就是**所有相干态重叠振幅绝对可积（$\int|\langle\alpha|\psi\rangle|\,\mathrm{d}\mu<\infty$）的纯态**——没有任何平均光子数或截断限制！

### 2.2 为什么“局部微扰”与“远区卫星”天差地别？（对应图 1）
- **局部低光子微扰：** 取 $|\psi\rangle\propto |0\rangle-\epsilon|2\rangle$（图 1a）。Wigner 负性只在中心附近微弱变动（实际上随 $\epsilon$ 高阶增长或需较大 $\epsilon$ 才在中心出现负值），$\mathcal{N}/\mathcal{D}$ 远低于极限。
- **远区弱相干卫星：** 取 $|\psi_{t,a}\rangle\propto |0\rangle+t|a\rangle$（$t>0$ 极小，$a\gg 1$ 为实相干振幅，图 1b–c）。两个对角包分别位于 $z=0$ 和 $z=2a$，权重为 $1$ 和 $t^2$；而干涉包位于中点 $z=a$，振幅却高达 **$2t$**（线性于 $t$！），并乘以高速振荡因子 $\cos(ay)$。
  - 先固定 $t$ 令 $a\to\infty$，三团高斯包彻底分离。此时 $|\cos(ay)|$ 的圆周平均为 $\langle|\cos\theta|\rangle=2/\pi$，于是 $\mathcal{N}\to 4t/[\pi(1+t^2)]$，而 $\mathcal{D}\to 2t/(1+t^2)$。
  - 再令 $t\downarrow 0$，比值恰好趋于 **$2/\pi$**！
- **多模纠缠实现：** 在 $s$ 个模式各自的坐标轴上放置振幅 $t$ 的远距相干包：$|0\rangle+\sum_{j=1}^s t|Le_j\rangle$。当 $L\to\infty$ 时，$\binom{s+1}{2}$ 个中点两两分离，总比值仍收敛至 $2/\pi$，且对任意非平凡模式二分均具有 **Schmidt 秩 2**。

> **模块二自测：**  
> 1. 为什么实现 $2/\pi$ 时必须“先令 $a\to\infty$ 分离波包，再令 $t\downarrow 0$”？  
> *核对点：* 若先固定 $a$ 再令 $t\downarrow 0$，由于 $e^{-a^2/2}$ 与中点对角压制（需要 $e^{-a^2/2}\ll t$）在 $t<e^{-a^2/2}$ 时失效，真空高斯尾会淹没中点条纹使效率塌缩。  
> 2. 为什么仅有猫态构造还不能算证明了 Result I？  
> *核对点：* 构造只给下界；证明难点在于排除无穷维 Hilbert 空间里存在比 $2/\pi$ 更高效的未知态（例如无限多个高光子态或复杂纠缠叠加）。

---

## 第三模块：Result I 核心证明链（从任意纯态到 $2/\pi$ 上界）

完整证明见 [supplement_parts/coherent.tex](supplement_parts/coherent.tex)，共分五步：

1. **最大重叠中心化与定量 Wehrl 稳定性：**  
   先证明 $q_\psi(\alpha)$ 的全局最大值必在某点达到（多项式逼近在无穷远衰减）。将该最大点平移到原点并除以 $f(0)$，得到 $f(z)=1+h(z)$。极大性一阶导数为零强制 $h(0)=0,\ \nabla h(0)=0$，即 **$h$ 从 2 次项开始**！由 Frank–Nicola–Tilli 定量 Wehrl 不等式，中心化后 Hilbert 范数满足 $m(h)\le \kappa_s^{-1}d$（其中 $d=D(1+h)$ 是齐次缺陷，且在物理归一化下 $\widehat{D}=D_{\rm phys}/(1+D_{\rm phys})$）。
2. **一致线性化（正文 Eq. (5)）：**  
   利用位移宇称恒等式，在坐标 $z=2\bar\alpha$ 下将 Wigner 密度精确拆为三项：
   $$\frac{W_{1+h}(z)}{\rho_s(z)} = 1 + 2\operatorname{Re}h(z) + \frac{W_h(z)}{\rho_s(z)}.$$
   再生核界 $|h(z)|\le\sqrt{m(h)}e^{|z|^2/2}$ 保证在增长球 $|z|\le S$（$S^2=\frac{1}{8}\ln(1/d)$）内总密度 $W_{1+h}>0$ 绝对无负值；而球外用相干态恒等式控制二次项尾部 $\int_{|z|>S}|W_h|\,\mathrm{d}V=o(d)$。于是得到一致的**相对于 $d$ 的加法线性化**：
   $$\mathcal{N}(1+h)=2\int \bigl[-1-2\operatorname{Re}h(z)\bigr]_+\,\mathrm{d}\gamma_s(z)+o(d).$$
3. **复直线切片与值平面 Green 核比较（最精妙一步）：**  
   把 $\mathbb{C}^s$ 切成复直线 $\zeta\mapsto \zeta\omega$（$\omega$ 在单位球面上均匀平均），径向变量 $u=|\zeta|^2/2\sim\mathrm{Gamma}(s,1)$，径向概率密度为 $q_s(\zeta)$。在每条直线上，构造带径向截断的 Jensen 势 $G_s(r)=\frac{1}{2\pi}\mathbb{E}_\varrho\log^+(\varrho/r)$（满足 $\Delta G_s=q_s-\delta_0$）及光滑截断版本 $k=G_s\sigma(r/S)^2$。  
   在 $h$ 的复值平面上：
   - 负性被积函数对应测试函数在圆心 $b_0=-1/2$ 的值 $J_k(b_0)$；
   - Husimi 增量 $|1+h|-1$ 对全方向投影积分，对应沿过原点的相切圆周 $b_\theta=-(1+e^{2i\theta})/2$ 的角平均 $\frac{1}{\pi}\int_0^\pi J_k(b_\theta)\,\mathrm{d}\theta$！  
   虽然全纯函数映射 $B_t=p/(1+it)$ 在临界值处分支导数奇异，但面积公式与水平集弧长积分在分布意义下无原子项；再通过截断对数核 $\mathcal{G}_{\rho,a}$（远离奇点 $b=0$ 磨光后令 $\rho\downarrow 0, a\uparrow 1/2$），得到：
   $$J_k(b_0)\le \frac{1}{\pi}\int_0^\pi J_k(b_\theta)\,\mathrm{d}\theta + O\!\left(\frac{1}{S^2}\int_{|\zeta|>S}\min(|p|^2,|p|)q_s\,\mathrm{d}^2\zeta\right).$$
4. **内区二次能量吸收 $m(h)$：**  
   注意 Husimi 缺陷展开满足 $2x+x^2=d+m(h)$（$x=A(1+h)-1$），也就是说多出来的 $m(h)$ 正好会被圆周均值内区（$|\zeta|\le S$）未被 $k$ 计入的 Jensen 导数能量 $E_S(h)=\iint_{|\zeta|\le S}G_s|\partial_\zeta p_\omega|^2$ 抵消！之所以系数足够大（$2^{n-2}\ge 1$），**完全依赖步骤 1 中心化消去了 $n=0,1$ 次项（$\deg h\ge 2$）**。最终得 $R(1+h)\le \frac{2}{\pi}(1-m(h)/d)+O_s(1/\ln(1/d))$。
5. **从多项式到无穷维全空间 $\mathcal{F}^1_s$：**  
   用公共相位 Fejér 平均逼近一般整函数 $f\in\mathcal{F}^1_s$。Fejér 平均保持 $A$-范数收敛（极化 Wigner 界保证 $\mathcal{N},\mathcal{D}$ 关于 $A$-范数连续），且保持 $h(0)=0,\nabla h(0)=0$ 与 $|1+h(z)|\le e^{|z|^2/2}$（即中心化不变！）。于是整个 $\mathcal{F}^1_s$ 成立。

> **模块三自测：**  
> 1. 如果不做中心化（仅令 $h(0)=0$ 但允许 $\nabla h(0)\neq 0$），哪一步证明会崩溃？  
> *核对点：* 若有 $n=1$ 一次项，式 `(S15)` 中一次项的系数将是 $2^{1-2}=1/2<1$，内区能量将无法吸收 Hilbert 质量 $m(h)$！  
> 2. 多模维度 $s$ 在证明哪两处真正起作用？  
> *核对点：* 切片密度 $q_s$ 服从 $\mathrm{Gamma}(s,1)$（影响 $S_s=\max(2,2\sqrt{s-1})$ 及尾估计常数），以及高斯指数矩 $\int e^{|z|^2/4}\mathrm{d}\gamma_s=2^s$。

---

## 第四模块：Result II 与 III 的统一机制（损耗与截断）

完整证明见 [supplement_parts/loss.tex](supplement_parts/loss.tex)。

### 4.1 负区空间定位引理（Result II & III 的共同钥匙）
若某点 $w$ 处出现线性干涉负值 $\operatorname{Re}h(w)<-1/2$，必有 $|h(w)|>1/2$。在以 $w$ 为中心、半径 $(1+|w|)^{-1}$ 的小圆盘上对次调和函数 $\psi(|h|)=\sqrt{1+|h|^2}-1$ 使用圆盘均值不等式（该小圆盘上高斯权重变动不超过常数 $e^{3/2}$），立得：
$$C d \ge \frac{1}{(1+|w|)^2}e^{-|w|^2/2} \quad \Longrightarrow \quad \frac{|w|^2}{2} \ge \ln\frac{1}{d}-\ln\!\left(1+\ln\frac{1}{d}\right)-C'.$$
**物理含义：** 一切能把线性干涉压低至负值的点，必须逃逸到相空间径向坐标 $u=|w|^2/2 \gtrsim \ln(1/\delta)$ 之外！

### 4.2 纯损耗通道（Result II）
- **输入缺陷联合极限 $B_{\rm in}(\delta,\eta)$：** 真空分束器在相空间作用为高斯 Markov 核 $K_\eta$，将干涉项变成 $h(\sqrt{\eta}\,z)$。令 $w=\sqrt{\eta}\,z$ 换元后，高斯权重多出因子 $\eta^{-1}e^{-(\eta^{-1}-1)|w|^2/2}$。结合上述定位下界 $b(\ell)$，即得一致上界 $I_\eta(h)\le \eta^{-1}e^{-(\eta^{-1}-1)b(\ell)}I_1(h) \le (2/\pi)e^{-\lambda}+o(1)$。下界用两能级态 $\propto |0\rangle+t|2k\rangle$（$k/L_\delta\to 1$，$t=\delta/3$）：$A(h_t)=t$ 且 $|h_t|$ 在相空间集中于壳层 $u\approx k\approx L_\delta$ 处实现 $2/\pi$，而损耗使 $|2k\rangle\langle 0|$ 恰好衰减 $\eta^k\to e^{-\lambda}$。
- **低光子矩陷阱：** 在上述两能级见证态中，$m(h_t)\le t^2$，任意固定阶光子数矩 $\langle \hat{n}^q\rangle \le t^2(2k)^q \to 0$，迹距离趋于真空，但相对负性效率却保持 $(2/\pi)e^{-\lambda}$！
- **输出缺陷协议 $B_{\rm out}(\delta,\eta)$ 与超越 $\eta=1/2$ 全局界：** 已知输出中心极大重叠 $T=\max q_\sigma$ 满足 $1-T\le C\mathcal{D}(\sigma)$（引自 FNT v3 定理 3 证明 Eq. (36)），且二项损耗给出 $\eta(1-p_0)\le 1-T$（迫使输入真空布居 $p_0$ 接近 1）。对任意混合输入做辅助空间纯化 $e+h$，环境损耗变为 $E_0+H$，选择最优参数移位 $l=2\eta/(1+\eta)$ 控尾部，在 $1/2<\eta<1$ 给出 $\mathcal{N}(\sigma)\le C_\eta \mathcal{D}(\sigma)^{1+a_\eta}$（`Theorem S3`）。当 $\eta=1/2$ 时 $W_{\mathcal{L}_{1/2}\rho}(\alpha)=2q_\rho(\sqrt{2}\alpha)\ge 0$；进一步利用半群复合 $\mathcal{L}_\eta=\mathcal{L}_{3/4}\circ\mathcal{L}_{4\eta/3}$、由 `Theorem S3`（取 $\eta=3/4$）得到的对 $0<\eta\le 3/4$ 一致的局域界 $\mathcal{N}/d\le C_\ast d^{1/16}$ 与全局上界 $\|W_{\mathcal{L}_\eta\rho}\|_1\le\eta/(1-\eta)$，即得 `Corollary S2`：存在 $\eta_0>1/2$ 使 $0\le\eta\le\eta_0$ 上所有混合输出全局满足 $\mathcal{N}(\sigma)\le\mathcal{D}(\sigma)$。

### 4.3 中心化 Fock 截断（Result III）
- **为什么在最大重叠点中心化？** 相干位移改变 Fock 支撑；本定理刻画的是存在一个**全局**最大重叠点、移到原点后次数至多 $M$ 的纯态类 $B^{[M]}(\delta)$。
- **次临界消失（$\limsup M/L_\delta<1$）：** 构造反转多项式 $P(z)=z^M\overline{h(1/\bar z)}$。因 $\psi(r_1^M|P|)$ 次调和，圆周均值 $F(r)/r^{2M}$ 单调递减，从而径向 $\psi$-密度与 $\mathrm{Gamma}(M+1,1)$ 之比递减；由负协方差不等式，超出阈值 $b(\ell)\sim L_\delta$ 的质量被 $\Pr(\mathrm{Gamma}(M+1,1)\ge b(\ell))\to 0$ 压死。
- **中间构造下界（$1<c<2$）与恢复（$c\ge 2$）：** 取单项式 $h(z)=(z/\sqrt{2U})^{2k}$（$U=L_\delta+O(1),\ 2k/U\to c$），径向密度在边界层 $u=U+y$ 上满足 $|h|\to e^{cy/2}$，Mellin/Beta 积分精确给出 $2^{2/c}/\mathrm{B}(1/2,1-1/c)$。当 $c'\uparrow 2$ 时该下界单调趋于 $2/\pi$，从而只要 $\liminf M/L_\delta\ge 2$ 即完整恢复 $2/\pi$。

---

## 第五模块：负责人综合验算题（检查是否真正理解）

| # | 检验问题 | 应当能自主说出的核心答案与核对路径 |
|---|---|---|
| 1 | 为什么定义中“纯态属于 $\mathcal{F}^1_s$”不需要额外假设平均光子数有限？ | 因 $\mathcal{F}^1_s$ 仅要求 $\int|\langle\alpha|\psi\rangle|\,\mathrm{d}\mu<\infty$（即 $\mathcal{D}<\infty$），定量 Wehrl 稳定性直接给出 $m(h)\le\kappa_s^{-1}d$，而多项式逼近依靠公共相位 Fejér 平均与极化 Wigner 界，全程未用光子矩上界。 |
| 2 | 为什么图 2 有限猫态曲线在 $\lambda=0, L=16$ 处纵坐标等于 $1.00228>1$ 并不违背定理？ | 图 2 纵坐标是 $\pi\mathcal{N}_\eta/(2\mathcal{D}_{\rm in})$，即相对于极限值 $2/\pi$ 归一化；极限上确界是 $\delta\downarrow 0$ 的渐近性质，有限非零 $\mathcal{D}_{\rm in}$ 处的个别态允许略高于渐近极限。 |
| 3 | 为什么不能直接把 Result II 的 $C(\lambda)=(2/\pi)e^{-\lambda}$ 用到输出缺陷或混合态上？ | 证明下界的两能级叠加是纯输入，上界的 $b(\ell)$ 定位用到了纯输入自由度与输入缺陷 $\delta$；若输入与输出缺陷混用或允许混合态，分母与输入真空泄漏结构改变（输出缺陷仅证明了固定 $\eta$ 下趋零）。 |
| 4 | 如果把“最大相干重叠点中心化”换成“一阶导数为零的驻点”或“固定实验室原点”，定理还成立吗？ | 不一定。一阶导数为零只保证驻点非全局极大（无法套用 FNT 的 $T=\max q$）；固定实验室原点允许通过大位移把低次态移出有限区域或产生不同幂次抑制，属另一状态类。 |
| 5 | 哪几步可以交给 Mathematica 辅助验证，哪几步必须由人类学者逐行审核分析细节？ | 高斯配方法、Mellin/Beta 标量积分、$\Delta\log F_{j,v}$ 曲率代数、图 2 解析误差界可交脚本验证（见 [verify_figures.wl](reproducibility/figures/verify_figures.wl) 与 [source_runs/SUMMARY.md](verification_logs/source_runs/SUMMARY.md)）；关于全空间一致性、临界值无原子性及极限交换量词的分析论证必须由人类亲自审核。 |

建议按此顺序开展最后的人工复核：先读 [数学审计](mathematical_audit.md) 定位三段最敏感推理，再核对 [补充材料](supplement.pdf) 第 1–6 页（`Sec. S1`：相干边界、Green 比较与 Fejér 逼近）与第 6–10 页（`Secs. S2–S3`：输入输出损耗、$\eta_0>1/2$ 全局推论 `Corollary S2` 与截断端点），最后任选一条 [源脚本](verification_logs/source_runs/SUMMARY.md) 亲自复跑验证。
