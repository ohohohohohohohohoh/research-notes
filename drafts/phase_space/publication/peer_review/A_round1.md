# 模拟 Reviewer A 一审 · 数学分析

审查固定稿的 [Letter](round1_snapshot/main.tex)、[相干边界证明](round1_snapshot/supplement_parts/coherent.tex)、[损耗和截断证明](round1_snapshot/supplement_parts/loss.tex)，与冻结的 [单模相干边界](../frozen_sources/coherent_uniform.tex)、[多模相干边界](../frozen_sources/coherent_multimode.tex)、[输入损耗及截断](../frozen_sources/loss_cutoff.tex)、[输出缺陷](../frozen_sources/loss_output.tex) 逐段对照。下文行号对应一审稿。此报告为内部模拟审稿。

## 建议大修后复审

核心数学结论经有针对性的检查可以成立。我未发现需要撤回锐边界、输入缺陷交叉极限或已声明截断结果的错误。投稿前应修正任意迹一态的积分陈述，准确对应已发表问题中的归一化商，并补清证明中相空间坐标及 Green 函数的约定。PRL 的最强论据是无需能量上界的统一锐估计，以及用同一尺度给出精确的损耗交叉函数。两者之间的推导值得在 Letter 中多占一两句。

## 致命项

- **A-F0**　未识别到推翻主结果的缺口。此判断依赖其原有量词，包括固定有限模数、无损主结果限纯态、交叉函数使用单模纯态输入缺陷，以及有限光子数条件在相干重叠最大点定义。

## 主要项

- **A-M1　Wigner 可积域。** `main.tex:21–26` 的 “Both densities have unit integral for a trace-one state” 在普通 Lebesgue 积分意义下超出适用域。取归一化位置波函数 \(\psi(x)=\mathbf1_{[0,1]}(x)\)。在 \(0<x<1\)、\(a=\min(x,1-x)\) 下，Cartesian Wigner 密度是 \(\sin(2ap)/(\pi p)\)。每个正半轴上的绝对正弦半周期有同样的未加权质量，乘 \(1/p\) 后由调和级数发散。因此绝对可积性需要假设。正文可写 “The Husimi density has unit mass. On the finite-defect domain used here the Wigner function is integrable and also has unit mass.” 补充材料可在 `coherent.tex:134–145` 一句给出矢量值版本 \(\|W_\rho\|_1\le 2^s A^2\)，其中 \(A=2^{-s}\int\sqrt{q_\rho}\,d\mu\)。用纯化的相干振幅范数重复同一双积分估计，再由光子数 Fejér 逼近得到 \(\int W_\rho=\operatorname{Tr}\rho\)。[精确傅里叶检查](A_round1_wolfram.txt)
- **A-M2　准确陈述 Gagatsos 猜想和纯态局部结论。** `main.tex:19,33,35` 将全局猜想称为由 “the excess Husimi entropy” 直接控制 Wigner negativity。原猜想在本文变量下是 \(\mathcal N\le\mathcal D\)，等价于 \(\log(1+\mathcal N)\le\log(1+\mathcal D)\)。原 §VII(i) 问的是与 \((1+\mathcal N)/(1+\mathcal D)\) 成比例的商，其在相干态取值明确。本文得到的是该商按半阶 Husimi 缺陷衡量的严格纯态局部不等式，并另求出增量商 \(\mathcal N/\mathcal D\) 的最优边界值。建议写出两个商及其角色。在 `main.tex:35` 介绍远距弱相干束时直接引用原稿 §VI。全局纯到混约化不能直接得到本稿的混态局部结论，因为一般纯态分解的分量缺陷没有统一小上界。[Gagatsos，§§II、III、VI、VII](https://arxiv.org/html/2611.30969v1)
- **A-M3　统一相空间和解析变量。** `main.tex:41`、`loss.tex:8` 采用 \(z=2\bar\alpha\)，而 `coherent.tex:21–22,126–130` 又称 \(z\) 是物理相干幅度的两倍，宇称符号直接写 \(\Pi_{z/2}\)。按通常 \(\langle\alpha|f\rangle=e^{-|\alpha|^2/2}f(\bar\alpha)\) 的物理约定，应在相干边界节将 \(\Pi_{z/2}\) 明确声明为以 Bargmann 标签标记的物理 \(\Pi_{\bar z/2}\)，或显式转写。`loss.tex:173–176` 可注明 \(u,v\) 在该段是物理相干幅度，约束来自 \(|z|=|u+v|\)。该处径向尾估计数值无需改变。此澄清还能固定相干对干涉相位公式的读法。
- **A-M4　写出 Green 比较的实际中间不等式。** `coherent.tex:257–333` 的截断核及比较方向核对通过。为便于复核，建议在 `coherent.tex:305–316` 写出 \(2\pi(\langle J_k\rangle_\varepsilon-\langle J_k\rangle_a)\le\int g_{\varepsilon,a}\,d\nu\)。这里 \(g_{\varepsilon,a}\) 是正文定义的非负截断对数。在 \(a<1/2\) 时其支撑与排除点 \(b=0\) 有正距离，可以用保持非负的紧支撑卷积测试。边界圆平均靠 \(0\le J_k\le\int|p|q_M\) 通过相切点，右边靠单调收敛和 \(I(p)\) 的可积上界。建议同时注明 \(\Delta k=q_M\) 在 \(r>2S\)，从而连续性的积分分部与以多项式增长控制无穷远边界直接可见。该步骤是锐系数的关键，Letter `main.tex:43` 可明确提到负投影是切圆中心值，Husimi 增量是边界角平均，内区能量从角平均中扣除。
- **A-M5　截断端点与主张强度。** `main.tex:64–71` 和 `loss.tex:77–124` 的严格两侧及 \(c=2\) 恢复论证可核对。证明依次固定 \(1<c'<2\)，先取 \(\delta\downarrow0\)，再取 \(c'\uparrow2\)，所以也覆盖 \(M/L_\delta\) 从下方趋近 2 的路径。在 \(c=1\)，Gamma 均值与阈值的间隔可能小于 \(\sqrt{L_\delta}\) 的波动，且边界层支配函数在 \(p=1/2\) 失去左侧可积性。构造曲线从右趋零也无法给上确界的上界。建议摘要用 “A centered photon-number cutoff must grow at least logarithmically in the inverse defect to retain positive asymptotic efficiency.” 保留 \(c=1\)、\(1<c<2\) 的最优效率和完全恢复的最小系数为开放问题。开问题不妨碍本稿结论。[端点数值的精确符号极限](A_round1_wolfram.txt)

## 次要项

- **A-m1　参数同名。** `coherent.tex:360–401` 的 \(\eta\) 是内区 \(|h|\) 的上界，在 Letter 中则是光学功率透射率。建议相干边界节将前者改作 \(\varepsilon_d\)。相干边界部分的模数 \(M\) 与后文最高光子数 \(M\) 也可沿 Letter 的 \(s,M\) 区分。
- **A-m2　精确的邻域换算。** `coherent.tex:23–26` 可明确 \(\widehat D=d_{\rm phys}/(1+d_{\rm phys})\)，因此物理上界 \(\delta\) 对应于 \(\delta/(1+\delta)\)。`loss.tex:59` 已有相同换算。此变化不影响对数余项。
- **A-m3　摘要的损耗范围。** `main.tex:14` 建议把 “any fixed pure loss” 换成 “any fixed transmissivity \(0\le\eta<1\)”；读者应在首段即可看出无损端点排除在固定损耗陈述之外。
- **A-m4　图 2 的理论线和有限状态。** `main.tex:57` 写明虚线是双参数极限中的最优值，有限曲线是显式猫态，横坐标用各自的输入缺陷。有限曲线偶尔在极限曲线上方属于允许的有限尺寸偏差。补全猫态与数态证明之间的关系，一句 “The plotted cats provide a second realization of the same limiting crossover” 即足够；其证明已在制图说明中给出。[图 2 数据与渐近说明](../reproducibility/figures/README.md#figure-2)
- **A-m5　能量含义。** `main.tex:53,78` 将 “Small mean photon number alone therefore cannot select the relevant basis size” 明确为对保留相对 Wigner 负性效率的中心化截断。该反例同时允许态矢量／迹范数由真空高度近似。
- **A-m6　稳定性引文的精度。** `coherent.tex:54–66` 所用定理能处理连续凸 \(-\sqrt{s}\) 和固定高维。`loss.tex:134–139` 对混态需线性的 \(1-T\) 界，已正确引用定理证明中的 (36)，建议给出 arXiv v3 或对应发表版位置，方便查阅。[Frank–Nicola–Tilli，定理 3 及备注 12](https://arxiv.org/html/2307.14089v3)

## 核心证明复核记录

- **A-C1　由定量稳定性到全空间。** 近相干时 \(T\) 一致接近 1。中心化条件和 \(m(h)\le C_s d\) 决定统一小邻域。Fejér 均值保留零线性项以及最大点处的界 \(|1+h(z)|\le e^{|z|^2/2}\)，而宇称双积分界使 Wigner \(L^1\) 和缺陷在 \(A\) 下连续。因此先在多项式证明再取极限不会引入固定次数假设。没有使用光子数矩约束。
- **A-C2　切片、临界值和无穷远。** 径向变量 \(u=|z|^2/2\) 为 Gamma 形状 \(s\)，角和球面均取概率平均。Jensen 势的原点通量为 \(-1\)，外区 \(\Delta\log G_s\) 下界能穿过径向截断。逆像换元只用于非零多项式切片，常值切片只能为零。临界点处的 level-set Laplacian 质量为 \(O(r^n)\)，无原子。\(J_k\) 连续、推前误差在远离零的紧集局部有限，Green 对数奇性由显式 \(t\) 积分处理。首个保留的齐次次数为 2，内区 Jensen 能量因此足以消掉分母展开中的二次 Hilbert 质量。球面方向间无需共同的最小有效切片系数。
- **A-C3　损耗的局部到上确界。** 反证序列中的 \(h/\sqrt d\) 有局部 Montel 子列及一致 \(A\) 尾控制。Markov 核的尾界对全部 \(\eta\in[0,1]\) 成立，固定盘的真空正性也对全部透射率成立。这足以得到统一 \(o(d)\)。替换 \(\ell=\log(1/d)\) 的下界前用到 \(b'(\ell)>0\)，所以对任意 \(0<d_{\rm in}\le\delta\) 都可用同一 \(L_\delta\)，包括缺陷远小于 \(\delta\) 的输入。数态下界采用 \(t=\delta/3\)，保证真实归一化缺陷进入上确界。固定输出缺陷估计则另经混态纯化和 \(1-T\) 界，没有借用纯态输入假设。
- **A-C4　严格截断区间。** 逆多项式内使用的 \(F\) 是 \(\psi(|h|)\) 圆平均。其相对 Gamma 密度单调可由反序协方差推出尾控制。中段 Beta 常数来自 \(1<q<2\) 下正部的 Mellin 积分与角平均。两个端点采用不同策略，见 A-M5。

## 重要性、原创性风险和 PRL 定位

最值得突出的是锐的统一上界。远距猫态的干涉机制、余弦相位均值和相干重叠的稳定性本身有明确先例。现稿的新贡献是用值平面的积分比较从任意合格纯态上构造上界，再证明该上界与远距机制相容。多模下界也可由单模态张量真空得到，因而真正需要多模新论证的是对固定模数、含纠缠方向的上界。原先的真空–数态相干衰减公式和半透射正性同样属于背景，损耗部分的新增内容是对全部允许输入优化后的精确交叉函数。半透射正性宜就近补其先例。截断只定位必要增长阶、正效率出现的两侧和两个充分区间，应以其具体证明范围表述。[Gagatsos](https://arxiv.org/html/2611.30969v1) · [Ivan、Sabapathy、Simon](https://arxiv.org/abs/1012.4266) · [Mogilevtsev、Tyc、Korolkova，式 (31)](https://www.physics.muni.cz/~tomtyc/papers-tom/pra79-053832-tom.pdf#page=7)

稿件有进入 PRL 审稿的理由，前提是 Letter 清楚展示为何统一上界排除了无界高光子分量带来的更高效率，并写清实验含义是理想异相概率分布中的可比缺陷。若编辑把缺陷量视为较窄的函数空间选择，最直接的回应是同时陈述小缺陷与可访问的理想异相分布的关系，以及固定损耗和无损极限的不可交换。中心化截断的工程结论以给定基点和相对精度衡量。公开优先权判断限于稿件所列及可核实的文献，建议保留定量定位，避免宣称远距构型或半透射阈值的首创性。

## 独立符号检查

本机 Wolfram Language 15.0.1 实际运行 [A_round1_verify.wl](A_round1_verify.wl)，[输出](A_round1_wolfram.txt) 给出 11 项检查全部通过。精确零残差包括 Green 径向对数拉普拉斯、Mellin 积分、输出缺陷指数的驻点值和盒形波函数的 Wigner 傅里叶积分。对曲率下界的违反条件求解返回 `False`，截断构造的两个单侧极限分别为 `0` 和 `2/Pi`。分布换元、尾部一致性及取极限的顺序由上面的人工证明检查覆盖。
